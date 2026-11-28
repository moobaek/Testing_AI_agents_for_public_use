---
id: P04-webgpt-practice
question_id: P04
domain: common-engine
source: webgpt-practice
title: 좁은 통로의 표면 반응 · 흡착 — 노출 시간 모델과 독립 물성
origin: 공통 엔진 남은 작업 — 임의 표면 위상 · 반응열 · 반응기 공급 결합 · 독립 물성 검증
---
# P04 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 막힌 미세 채널의 확산·흡착·표면 반응: 현장 레시피, 계측 표준, 벤더 솔버와 독립 검증 계약

조사일: 2026-11-29. **관점: 현장 실무·표준·벤더.**

## 0. 조사 범위 및 결론

기존 일반 조사인 research-loop/results/P04/webgpt.md를 GitHub에서 읽고, 해당 보고서가 이미 정리한 Gordon, Ylilammi, Elam, Arts, PillarHall, SiC-CVI 및 열·수분·멸균 유사 모델을 전부 재서술하지 않는 방향으로 조사하였다. 기본 모델은 실제 계측 및 장비 제약을 설명하는 데 필요한 부분만 재사용했다. 기존 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P04/webgpt.md

프로젝트 전제: 일정 단면의 막힌 채널에서 확산·흡착을 실행할 수 있으나, 임의 형상, 공급 파형, 반응열 및 독립 물성 검증은 아직 열린 문제다. 자체 성숙도 65/100, 불확도 및 실측 피드백 4/10, 승인된 독립 실험 정확도 사례 없음은 내부 현황이며 외부 실측 결과가 아니다. 이 조사 자체로 점수를 변경하지 않는다.

**핵심 결론:** 현장의 노출·퍼지 시간 결정은 단순한 종횡비 공식으로 완료되지 않는다. 공정 장비의 밸브 명령, 입구 부분압력 파형, 표면의 반응 용량 및 상태, 웨이퍼 내 침투 분포, 잔류물 검출한계를 서로 구분해야 한다. 가장 실용적인 확장은 3차원 해석기부터 만드는 것이 아니라 **측정 가능한 종별 공급 경계 + 보존적인 채널 네트워크 + 독립 물성 출처 + 실험 사전 판정 계약**을 먼저 확립하는 것이다. 이를 뒷받침하는 새로운 현장 근거는 Larrabee 등의 정량 주입 장치, Chipmetrics의 LHAR 웨이퍼 계측, NIST 기체 확산계수, ISO 진공 계측 및 ASME V&V 규격이다. https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1117/12.2609643 ; https://doi.org/10.6028/NIST.TN.2279 ; https://www.iso.org/standard/85890.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

이하 증거를 다음과 같이 분류한다.

| 표시 | 의미 | 우리 엔진에서의 사용 |
|---|---|---|
| 표준 | 적용 범위가 확인된 공인 시험·계측·검증 규격 | 계측 방법과 기록 계약; ALD 합격 판정 규격으로 확대하지 않음 |
| 실측 | 특정 장비·재료·조건에서 얻은 측정값 | 조건과 불확도 함께 저장 |
| 역추정 | 측정값과 물리 모델을 결합한 유효 물성 | 적합에 사용한 데이터와 독립 시험을 분리 |
| 벤더 | 장비 문서, 시설 SOP, 제품 데이터시트, 데모 | 구현·운영 범위 참고; 일반 정확도 보증 아님 |
| 수학/제안 | 보존식에서 도출한 식 또는 우리 엔진 설계안 | 수치 검증 가능; 실험 검증과 구분 |
| not found | 이번 조사에서 신뢰할 만한 수치·원문·원자료를 확인하지 못함 | 추측값 금지, 미확인 상태 유지 |

표준은 공개 카탈로그의 제목·판·적용 범위와 공개 미리보기를 중심으로 확인했으며 유료 본문의 모든 세부 조항을 확인한 것은 아니다. 아래 숫자는 출처의 단위로부터 환산한 값을 제외하고 새로 추정하지 않는다. 공개 데이터셋을 실제 다운로드하여 우리 솔버에 실행한 것은 아니다.

## 1. 현장에서 시간을 정하는 방법: 장비 명령과 물리량을 분리

### 1.1 실무 레시피의 계층

열 ALD의 두 반쪽 반응을 기준으로, 장비는 전구체 A 주입 → 퍼지/배기 → 공반응물 B 주입 → 퍼지/배기의 명령을 수행한다. 유량식과 정지 노출식은 같은 밸브 열린 시간을 주더라도 다른 압력 이력을 만든다. 플라스마 공반응물에는 라디칼 소멸, 표면 재결합, 이온 등 추가 물리가 필요하므로 열 ALD의 물 분자 모델을 그대로 적용하지 않는다. 장비 근거: Cambridge NanoTech, Savannah ALD User Manual (2007), §2; Oxford Instruments, Atomic Layer Deposition 기술 문서. https://tanglab.hku.hk/wp-content/uploads/2023/09/Savannah_ALD_User_Manual_2007.pdf ; https://plasma.oxinst.com/technologies/atomic-layer-deposition

| 실무 자료 | 공개된 조건/수치 | 한계 |
|---|---|---|
| Cambridge NanoTech Savannah 100/200 매뉴얼, 2007, §2 | 연속 유동과 stop-valve exposure 운전 구별; Al₂O₃의 조건 의존적 성장량 예시 약 1.1 Å/cycle | 입구의 종별 압력 파형, 보편적 포화 dose, 물성 불확도 not found. https://tanglab.hku.hk/wp-content/uploads/2023/09/Savannah_ALD_User_Manual_2007.pdf |
| Tufts University Microfabrication Facility 장비 설명 | 통상 펄스 1 s 미만, 퍼지 5 s 초과라는 장비 설명 | 개별 고종횡비 형상에 대한 충분조건 아님. https://engineering.tufts.edu/microfab/equipment-capabilities/capabilities |
| Harvard CNS 시설 장비 페이지 | 100–250 °C, 3–6 Å/min, 20:1 피복 능력이라는 시설 설명 | 치수·화학·측정 정의의 상세 불확도 not found. https://cns1.rc.fas.harvard.edu/tool-details?id=2244 |
| Stanford SNF 저온 Al₂O₃/HfO₂ SOP, §2.4 | 60 °C Al₂O₃ 두 퍼지 각각 60 s; 85 °C HfO₂ 사례 노출 5 s 및 퍼지 40 s | 저온·특정 장비 사례. 부분압력과 잔류량의 검증 파형 not found. https://snfguide.stanford.edu/sites/default/files/sections/diplayfiles/sop_for_thin_low_temperature_ald_of_al2o3_and_hfo2_with_seed_layer.pdf |
| Aria 등, 2016, ACS Applied Materials & Interfaces 8, 30564–30575 | Savannah S100의 그래핀 위 Al₂O₃ 실험에서 80/120/150/180/200 °C에 대응하는 퍼지 60/45/30/20/12 s, N₂ 20 sccm; 기저압력 약 0.45 Torr | 실험별 기판과 장비에 한정. 챔버 압력 피크×반치폭은 dose 근사이며 종별 부분압력의 정확한 적분은 아님. https://doi.org/10.1021/acsami.6b09596 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5257172/ |
| Schweizer, Vogl, Maeder, Utke, Michler, 2024, Advanced Materials Interfaces 11, 2301064 | 특정 장비의 TMA 0.5 s, 물 0.25 s 펄스와 1 s 및 6 s 퍼지 비교; 5 nm 증착 시간 31분 39초→6분 44초 사례 | 생산성 실험이지 임의 HAR 기판에서 동일한 포화·불순물을 보증하는 규격 아님. https://doi.org/10.1002/admi.202301064 |
| Oxford Instruments 장비 기술 설명 | 최대 200 mm 웨이퍼에서 평탄막 균일도 통상 ±2% 이내라는 벤더 설명 | 평탄막 공간 균일도와 고종횡비 피복률은 별도 지표. https://plasma.oxinst.com/technologies/atomic-layer-deposition |

위 숫자는 레시피를 복제하여 현장 운전하라는 권고가 아니라 시뮬레이터가 수초·수십초 및 상이한 공급 이력을 표현해야 한다는 사례다. 서로 다른 장비의 숫자를 평균 내어 기본 펄스/퍼지 값으로 설정할 근거는 not found.

### 1.2 세 가지 dose의 차이

수학/제안: 종 $i$의 입구 부분압력 $p_i(t)$ [Pa], 온도 $T$ [K], 분자량 $M_i$ [kg/mol], 기체상수 $R$ [J/(mol K)]를 사용하면

$$
E_i=\int_{t_0}^{t_1}p_i(t)\,dt\quad [\mathrm{Pa\,s}],
$$

$$
n_{\mathrm{inj},i}=\int_{t_0}^{t_1}\dot n_{\mathrm{in},i}(t)\,dt\quad [\mathrm{mol}],
$$

$$
J_i(t)=\frac{p_i(t)}{\sqrt{2\pi M_iRT}}\quad [\mathrm{mol\,m^{-2}s^{-1}}],
\qquad
I_i=\int J_i(t)\,dt\quad [\mathrm{mol\,m^{-2}}].
$$

밸브 시간 [s], 총 주입량 [mol], 위치별 노출 [Pa s], 입사 분자량 [mol/m²]을 서로 대체하지 않는다. 1 Langmuir = $10^{-6}$ Torr s = 약 $1.33322\times10^{-4}$ Pa s. 충돌 유속 관계의 근거는 Gordon 등, Chemical Vapor Deposition 9 (2003) 73–78 및 Larrabee 등, Review of Scientific Instruments 84 (2013) 014102. https://doi.org/10.1002/cvde.200390005 ; https://doi.org/10.1063/1.4774042

고종횡비 피복 목표는 별도로 정의한다.

$$
SC_L=\frac{h(L)}{h(0)},\qquad
PD_{50}=\{x:h(x)/h(0)=0.5\}
$$

$h$는 막 두께 [m 또는 nm], $SC_L$는 막힌 끝/입구 두께 비, $PD_{50}$은 침투 깊이 [m]. 침투 전면이 비단조이면 첫 교차점 등 정의를 사전에 고정한다. PD50은 포화된 끝단을 보장하지 않는다. 실무 계측 근거: Utriainen 등 (2022), Proc. SPIE 12008, 120080D. https://doi.org/10.1117/12.2609643

### 1.3 정량 주입과 센서의 독립 교정

Larrabee, Mallouk, Allara (2013), Review of Scientific Instruments 84, 014102는 ALD 주입량을 보정된 체적·압력으로 계측하고 두 QCM으로 상대 반응성을 비교하는 장치 사례를 제시한다. 금속 전구체 측 체적 $73.9\pm0.5$ cm³, 물 측 $66.7\pm0.2$ cm³로 보정한 사례이며 표기된 산포는 해당 보정 실험에 국한된다. 이상기체·등온 근사에서

$$
n_{\mathrm{fill}}=\frac{V_{\mathrm{dose}}\Delta p}{RT}.
$$

실제 dose의 시간분포에는 충전/방출, 밸브 및 반응기 체류가 포함된다. 논문의 두 시간상수 모형을 정규화된 주입 분포로 쓰면

$$
f(t)=\frac{k_1 k_2}{k_2-k_1}
[e^{-k_1t}-e^{-k_2t}],\quad
\int_0^\infty f(t)dt=1,
$$

$k_j$ [s⁻¹], $f$ [s⁻¹]. 예를 들어 $\dot n(t)=n_{\rm fill}f(t)$로 경계를 준다. 이는 모든 장비의 고정 전달함수가 아니라 장비 응답을 식별하는 한 후보이며 $k_1=k_2$일 때는 극한 $k^2te^{-kt}$를 사용한다. 절대 sticking probability에 대한 이 장치 논문의 직접 측정값은 not found; 두 표면의 상대 QCM 응답과 절대 확률을 구별한다. 논문 및 원문: https://doi.org/10.1063/1.4774042 ; https://bpb-us-w2.wpmucdn.com/web.sas.upenn.edu/dist/2/579/files/2019/11/RevSciInstrum_84_014102.pdf

## 2. 노출과 퍼지 물리: 실무에서 적용할 모델의 선택 조건

### 2.1 Gordon을 정확한 적용 범위의 하한 검사로 사용

Gordon, Hausmann, Kim, Shepard (2003), Chemical Vapor Deposition 9, 73–78, 원문 §이론 모델/식 (8) 이후. 일정 단면, 벽 충돌 지배, 확산적 벽 재방출, 포화 전 표면에서 즉시 반응하는 이상화 조건을 기준으로 한다. 길이 $L$, 단면적 $A$ [m²], 벽 둘레 $P_w$ [m], 반응 용량 $N_s$ [분자/m²], 분자 질량 $m$ [kg], 볼츠만 상수 $k_B$에서

$$
d_h=\frac{4A}{P_w},\quad a=\frac{L}{d_h},\qquad
E_{\min}=N_s\sqrt{2\pi mk_BT}
\left(1+\frac{19a}{4}+\frac{3a^2}{2}\right).
$$

길이 $\ell$인 단면 일정 구간의 Clausing 전달 근사는

$$
CF\simeq [1+3\ell P_w/(16A)]^{-1}.
$$

긴 채널에서는 $E_{\min}\propto a^2$이다. 이것은 **단위 반응 확률에 기초한 이상적인 노출 하한**이지 실제 장비의 평탄면 포화 dose를 임의로 곱하거나, 전체 식을 sticking probability로 나누면 보편적으로 성립하는 관계가 아니다. 느린 표면 반응에서는 전면 형성 및 고갈이 달라진다. 원문: https://doi.org/10.1002/cvde.200390005 ; https://gordon.faculty.chemistry.harvard.edu/sites/g/files/omnuum7801/files/gordon/files/model.pdf

Gordon의 Hf 아미드/H₂O 사례에서 표면 용량 $2.5\times10^{18}$ 분자/m²를 사용한 평탄면 이론 하한은 약 3 L(Langmuir); QCM에 기초한 추정으로 반응 확률 하한 약 0.07, 평탄면 노출 범위 약 3–43 L. 물 반쪽 반응의 이론 하한 약 1.3 L. 이 값들은 동일한 통계 신뢰구간이 아니며 개별 불확도는 not found. 길이 7.3 µm의 타원형 구멍에서 초기 가로·세로 약 0.30/0.17 µm, 25 nm 증착 후 약 0.25/0.12 µm라는 기하 변화도 고려했다. 마지막 형상의 AR 약 43에 대한 노출 하한 약 9,000 L (=약 1.2 Pa s)은 보고된 실험과 대조할 수 있다. 입구의 실제 파형·측정 불확도 원자료는 not found. 따라서 실제 적합 판정 대신 해석식 규모와 기하 업데이트의 회귀 시험에 적합하다. 같은 원문: https://gordon.faculty.chemistry.harvard.edu/sites/g/files/omnuum7801/files/gordon/files/model.pdf

### 2.2 실무 기본 모형: 몰 보존과 반응 면적을 별도 상태로

일반 보고서의 Ylilammi, Ylivaara, Puurunen (2018), Journal of Applied Physics 123, 205301의 일정 단면 모델을, 우리 CAD/네트워크의 보존형 상태로 다음과 같이 재표현한다. https://doi.org/10.1063/1.5028178

수학/제안(아래 식은 일반화한 모델 계약이지 표준 규격에 정해진 유일한 모델이 아님):

$$
\partial_t(Ac_i)+\partial_x(Qc_i-AD_i\partial_xc_i)
=-P_r r_i,
$$

$$
\bar v_i=\sqrt{\frac{8RT}{\pi M_i}},\quad
r_i=s_i(1-\theta)\frac{\bar v_i c_i}{4}
-k_{\rm des}\Gamma_{\max}\theta,\quad
\partial_t\theta=r_i/\Gamma_{\max}.
$$

$c_i$ [mol/m³], $Q$ [m³/s, 국소 체적 유량], $D_i$ [m²/s], $P_r$ [m, 반응 둘레], $r_i$ [mol/(m² s)], $\theta$ [0–1], $s_i$ [무차원], $\Gamma_{\max}$ [mol/m²], $k_{\rm des}$ [s⁻¹]. 실제 두 반쪽 반응에는 표면 종, 화학량론, 가역 물리흡착과 비가역 화학반응을 구별한 상태식을 사용한다. 하나의 점유율로 모든 부산물 및 열을 처리할 근거는 없다.

막힌 끝이 비반응성이거나 포화되었다면 $c_x(L)=0$. 반응하는 끝면의 경우는 무조건 무유속으로 만들지 않는다. $Q(L)=0$이고 끝면 반응량이 $A_{\rm end} r_{\rm end}$라면

$$
-AD_i\,c_{i,x}(L)=A_{\rm end}r_{\rm end}.
$$

이 경계조건은 기체가 고체를 통과한다는 뜻이 아니라 종의 표면 소비를 나타낸다. 일반적으로 표면 반응이 존재하는 모든 면에 일관된 몰 보존을 적용하는 것이 타당하다. 근거 모형: https://doi.org/10.1063/1.5028178

### 2.3 전이 영역과 독립 확산계수

$$
Kn=\lambda/d_h,\quad
D_{K,i}\simeq \frac{d_h}{3}\bar v_i,\qquad
D_i^{-1}\simeq D_{m,i}^{-1}+D_{K,i}^{-1}.
$$

$\lambda$ [m]는 해당 혼합물에서 충돌 평균자유행로. 동일 직경의 희박한 hard-sphere 기체 근사에서는 $\lambda=k_BT/(\sqrt{2}\pi d_m^2p_{\rm tot})$; 서로 다른 분자량·충돌 직경의 혼합기체에 동일한 $d_m$을 임의로 적용하지 않는다. $D_K$ 식은 길고 일정한 단면, 확산적 벽 충돌에 대한 유효 수송 근사다. 넓은 슬릿 높이 $H$에서 $d_h\simeq2H$이므로 $L/H$로 표기한 상용 칩 AR과 $L/d_h$를 동일시하지 않는다. 실제 벽 산란과 형상 특성에 따라 더 정교한 계수가 필요하다. Bosanquet 합성은 희박 종의 스칼라 근사이며 다성분 압력 구동, 큰 조성 변화, 표면 확산·응축에 대한 검증은 별개다. COMSOL Molecular Flow Module 문서는 $Kn>10$인 자유분자 유동과 전이 영역을 별도 해석 대상으로 구분한다. 이 값은 모델 선택 관례이지 오차 보증 경계가 아니다. https://doi.org/10.1063/1.5028178 ; https://doc.comsol.com/6.3/doc/com.comsol.help.molec/molec_introduction.2.01.html ; https://www.comsol.com/molecular-flow-module

### 2.4 Thiele 수로 초기 반응/확산 지배 구분

초기 비포화 표면의 선형 반응 $r_i=k_s c_i$, $k_s=s_i\bar v_i/4$ [m/s]와 일정 $A,P_r,D$를 가정하면

$$
k_v=(P_r/A)k_s\;[\mathrm{s^{-1}}],\qquad
\Phi=L\sqrt{k_v/D},\qquad
c(L)/c(0)=\operatorname{sech}\Phi.
$$

마지막 관계는 일정 입구·끝 비반응·정상상태의 1차원 해이다. 구간 평균 반응률/전구간 입구 농도를 가정한 최대 반응률 비인 효과계수는 $\eta=\tanh\Phi/\Phi$. 작은 $\Phi$에서는 균일 농도, 큰 $\Phi$에서는 입구 고갈이 지배한다. ALD 포화가 진행될 때는 $s(1-\theta)$의 변화가 있어 고정 $\Phi$로 최종 피복률을 예측하지 않는다. CVI에서 지속 반응하는 경우에도 $A$와 반응률이 시간에 따라 변화한다. 물리 근거: https://doi.org/10.1063/1.5028178 ; https://doi.org/10.1021/acsaenm.5c00519

실무 판정 제안: 임의의 고정 $\Phi$ 수치를 '통과' 기준으로 삼기보다 위 해에서 사용 목적에 맞는 농도 저하 허용량을 역산한다. 예를 들어 끝 농도 허용비 $\gamma$를 입력받으면 $\Phi\le\operatorname{arcosh}(1/\gamma)$를 선형 정상 모델의 선별 조건으로 쓰고, 포화 해석은 별도로 한다. 보편적 허용비 $\gamma$의 산업 표준값: not found.

### 2.5 퍼지 시간: 배기, 채널 확산, 벽 탈착을 분리

수학/제안: 균일 초기 농도, 입구 농도 즉시 0, 막힌 비반응 끝, 일정 확산계수, 무대류인 단순 확산 방정식에서 가장 느린 모드는

$$
\tau_D=4L^2/(\pi^2D),\qquad
c(L,t)/c_0\sim(4/\pi)e^{-t/\tau_D},
$$

$$
\bar c(t)/c_0\sim(8/\pi^2)e^{-t/\tau_D}.
$$

위 계수는 긴 시간의 첫 번째 고유모드 근사로 초기 순간에 사용하지 않는다. 챔버의 이상 혼합, 일정 유효 배기속도 $S_{\rm eff}$ [m³/s], 체적 $V$ [m³]에서 공급·벽 방출이 없으면

$$
p_i(t)=p_{i0}e^{-tS_{\rm eff}/V},\qquad
t_{\rm chamber}=(V/S_{\rm eff})\ln(p_{i0}/p_{\rm tol}).
$$

분자류에서 동일 기체 및 선형 conductance를 전제로 $S_{\rm eff}^{-1}=S_p^{-1}+C^{-1}$ (펌프 속도 $S_p$, 연결부 conductance $C$, 모두 m³/s). 진공 펌프 특성의 표준적 계측 범위는 ISO 21360-1:2020; 표면 방출이 있는 분자류 해석은 COMSOL Molecular Flow 문서 참조. https://www.iso.org/standard/79940.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.molec/molec_ug_fluidflow_rarefied.6.28.html

퍼지 판정은 모델에 따라 서로 다른 물리량을 요구한다.

- 기상 종별 잔류: $\max_{\Omega}p_A\le p_{A,\rm tol}$ 또는 전체 잔류 몰수 비 $\int c_A dV/\int c_{A,0}dV$.
- 가역 물리흡착 및 벽 방출: $n_{\rm ads,rev}$ 또는 배기 측 꼬리의 적분. 실제로 비가역 반응하여 다음 반쪽 반응에 필요한 화학흡착 상태는 제거 대상으로 취급하지 않는다.
- 두 반응물의 잔류 겹침: $\int p_Ap_B\,dt$ [Pa² s]를 이상적 비교용 대리지표로 쓸 수 있으나 실제 CVD 교차반응률에는 반응 속도·공간 분포가 필요하다.

장비별 퍼지가 크게 다른 실험적 근거는 §1.1의 Aria 2016 및 Stanford SOP. https://doi.org/10.1021/acsami.6b09596 ; https://snfguide.stanford.edu/sites/default/files/sections/diplayfiles/sop_for_thin_low_temperature_ald_of_al2o3_and_hfo2_with_seed_layer.pdf . 모든 공정에 통하는 $p_{\rm tol}$, 검출한계, 잔류량 허용비, $k_{\rm des}$, 보편적 퍼지 시간: not found. 단순 확산 하한은 회귀 시험으로만 사용하고 챔버-벽-채널을 연결한 종료 조건을 권고한다.

## 3. 독립 물성 라이브러리: NIST 및 계측 실험에서 확보할 값

### 3.1 기체 수송에 사용할 수 있는 권고값

D. R. Burgess Jr. (2024), NIST Technical Note 2279, *Self-Diffusion and Binary-Diffusion Coefficients in Gases*, Table 1a 및 해당 평가식. 표는 일반 ALD 역추정과 독립적인 기체 수송 평가값이다. 순수 표면 반응이나 개별 공정의 실제 농도와는 별개다. 출처 https://doi.org/10.6028/NIST.TN.2279 ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2279.pdf

| 기체 쌍 | 권고값, 원문 기준 온도·압력 | 평가 범위/불확도 |
|---|---|---|
| H₂O–N₂ | 298 K, 101.325 kPa에서 0.254 cm²/s = 2.54×10⁻⁵ m²/s | 온도 평가 범위 150–2000 K; 확장 불확도 2–3% |
| H₂O–CO₂ | 298 K, 101.325 kPa에서 0.166 cm²/s = 1.66×10⁻⁵ m²/s | 250–2000 K; 2–3% |
| CH₄–N₂ | 298 K, 101.325 kPa에서 0.232 cm²/s = 2.32×10⁻⁵ m²/s | 70–1200 K; 2–3% |
| He–N₂ | 기준 298 K, 101.325 kPa에서 0.703 cm²/s = 7.03×10⁻⁵ m²/s | 평가 구간 300–723 K, 7.6%; 기준값과 구간 시작이 다름에 유의 |
| CO₂–N₂ | 298 K, 101.325 kPa에서 0.224 cm²/s = 2.24×10⁻⁵ m²/s | 253–473 K, 1–3% |
| NH₃–N₂ | 298 K, 101.325 kPa에서 0.227 cm²/s = 2.27×10⁻⁵ m²/s | 293–523 K, 불확도 not found |
| H₂O₂–air | 296 K에서 0.153 cm²/s, 333 K에서 0.188 cm²/s | 각 1.53×10⁻⁵ 및 1.88×10⁻⁵ m²/s; 불확도 not found |
| TMA–N₂, TDMAHf–N₂ | 직접 측정된 $D_m(T,p)$ not found | 불확도 not found; 다른 분자의 수치로 대체 금지 |

이 표 전체 출처: NIST TN 2279 (2024), https://doi.org/10.6028/NIST.TN.2279 . H₂O–N₂ 평가에는 독립적인 분자간 상호작용 기반 수송 계산도 포함된다. Hellmann (2019), Journal of Chemical & Engineering Data 64, 5959–5973. https://doi.org/10.1021/acs.jced.9b00822 . 즉 NIST 평가값 전부를 직접 확산 셀 측정이라고 표현해서는 안 된다.

H₂O–N₂에 대해 NIST의 온도 상관식을 사용할 경우

$$
\ln[D_m/(\mathrm{cm^2\,s^{-1}})]
=-10.324-\frac{84.181}{T/\mathrm K}+1.620\ln(T/\mathrm K).
$$

이는 기준 압력에서의 관계다. 다른 압력에는 희박 이성분 이상기체 근사인 $D_m(T,p)\simeq D_m(T,p_{\rm ref})p_{\rm ref}/p$를 사용하되, 범위 밖의 압력·혼합물, 표면 응축 및 Knudsen 지배를 포함하는 측정값으로 간주하지 않는다. 촉매 펠릿 사례처럼 압력 역비례가 깨지는 조건도 있으므로 최종 $D_{\rm eff}$를 무조건 이 법칙으로 확장하지 않는다. 출처: https://doi.org/10.6028/NIST.TN.2279 ; https://doi.org/10.1205/026387699525873

### 3.2 벤더 물성표는 공급원 물성이지 입구 경계가 아니다

| 물질·물성 | 수치·식 | 조건 및 한계 |
|---|---|---|
| Trimethylaluminum, TMA 증기압 | $\log_{10}(p_{\rm sat}/\mathrm{bar})=4.67984-1724.231/(T/\mathrm K-31.398)$ | NIST Chemistry WebBook Antoine 계수, McCullough 등 (1963) 자료 기반, 336.96–400.27 K. 계수 공분산 not found. 실온으로 외삽하거나 실제 반응기 부분압력으로 대입 금지. https://webbook.nist.gov/cgi/cbook.cgi?ID=C75241&Mask=E |
| Tetrakis(dimethylamido)hafnium, TDMAHf | 공급업체 자료의 $\log_{10}(p/\mathrm{Torr})=9.99-3377/(T/\mathrm K)$; 분자량 354.79 g/mol, 융점 26–29 °C | Dockweiler 제품 데이터시트; 증기압 상관식 유효 온도 범위, 독립 불확도 not found. 표지와 내부 표의 끓는점 일관성도 확인 필요하므로 끓는점을 사용하지 않음. https://dockchemicals.com/wp-content/uploads/2020/11/DOCK-C_Product_Datasheet_TDMAHf.pdf |

전구체의 증기압, 분자 상태(단량체/회합체), 운반 기체, 공급 용기 온도, 계측 위치를 메타데이터로 남겨야 한다. 공급원 평형 증기압과 채널 입구 $p_i(t)$를 동일시하지 말라는 근거는 위 NIST·벤더의 공급원 물성 정의와 Larrabee 등의 독립 주입 측정이다. https://doi.org/10.1063/1.4774042

### 3.3 sticking probability: 같은 물질명이라도 측정법과 표면이 다르다

아래 값은 확률이므로 무차원이다. 직접 분자 충돌 계수와 표면 종 신호·QCM·HAR 두께 프로파일의 역추정을 구별한다. 특히 SFG도 표면 그룹 밀도 및 입사 유속을 사용하여 확률을 환산하므로 문자 그대로 개별 충돌을 계수한 측정은 아니다.

| 전구체/표면 및 조건 | 보고된 값 | 증거 및 불확도 |
|---|---|---|
| TMA, 정상 Al₂O₃ 열 ALD, 300 °C | 초기 $s_0=(4\pm1)\times10^{-3}$ | SFG 기반, Arts 등 (2019) Table I에 Vandalon과 Kessels의 독립 방법 비교로 수록. https://doi.org/10.1116/1.5093620 ; https://doi.org/10.1063/1.4939654 |
| H₂O, 메틸화 Al₂O₃, 300 °C | 초기 $s_0=(4\pm1)\times10^{-4}$ | 같은 SFG 비교; 보고된 ±의 통계 정의를 별도로 확인하기 전 95% CI로 사용하지 않음. https://doi.org/10.1116/1.5093620 ; https://doi.org/10.1063/1.4939654 |
| H₂O 반쪽 반응, 100–300 °C | 2017 후속 SFG 연구는 반응 단면적을 보고: 300 °C 약 $3\times10^{-19}$ cm²; 100 °C에서 완전 CH₃ 피복 약 $10^{-20}$ cm², 60% 피복에서 약 $3\times10^{-21}$ cm² | Vandalon & Kessels, JVST A 35, 05C313 (2017). 단면적은 확률과 다른 물리량; 면적 기준·표면 밀도를 사용해야 함. 불확도 상세 not found. https://doi.org/10.1116/1.4993597 ; https://research.tue.nl/nl/publications/revisiting-the-growth-mechanism-of-atomic-layer-deposition-of-al-/ |
| TMA/H₂O, Al₂O₃ LHAR, 장비 설정 275 °C | TMA $(0.5–2)\times10^{-3}$, 물 $(0.8–2)\times10^{-4}$ | Arts 등 (2019), JVST A 37, 030908. 두께 전면 기울기 역추정 범위로 직접 측정 CI 아님. https://doi.org/10.1116/1.5093620 |
| Hf(NMe₂)₄/물 포화 표면 | 약 0.07 이상이라는 추정 | Gordon 등 (2003)의 QCM/노출 분석, 실험 조건에 한정; 절대 충돌 측정 및 CI not found. https://gordon.faculty.chemistry.harvard.edu/sites/g/files/omnuum7801/files/gordon/files/model.pdf |
| TMA/표면 SAM 및 Al₂O₃, 70 °C | 두 QCM 상대 반응성 비교 | Larrabee 등 (2013), 절대 $s$ not found. https://doi.org/10.1063/1.4774042 |
| Ti 계열 전구체/O₃ 등의 원통형 HAR 구조 | 반응 확률 평가 방법 문헌 있음 | Rose & Bartha (2009), Applied Surface Science 255, 6620–6623. 이번에 접근한 자료에서 조건별 수치와 불확도를 확정하지 못함: not found. https://doi.org/10.1016/j.apsusc.2009.02.055 |
| MTS/H₂, SiC CVI, 900–1000 °C, 2.7 kPa | Cl-rich 표면 MTS $10^{-7}$–$10^{-6}$, Cl-lean 약 $10^{-4}$, CH₂SiCl₃ 약 $10^{-2}$ | Shima 등 (2025), ACS Applied Engineering Materials, 3. 기상 반응 및 피복 프로파일을 함께 적합한 유효값; 독립 CI not found. https://doi.org/10.1021/acsaenm.5c00519 |

2016 SFG 논문(Vandalon & Kessels, Applied Physics Letters 108, 011607)에서 낮은 온도의 잔류 CH₃가 물 반쪽 반응의 병목임을 확인하였다. 이는 일정 $s$와 완전 재생 표면을 전제로 하는 모델을 온도·coverage 의존으로 확장할 독립적 근거다. 2017 연구의 반응 단면적 및 2019 LHAR 비교값을 서로 다른 실험/환산법의 값으로 유지한다. https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.4993597 ; https://doi.org/10.1116/1.5093620

**포화 dose:** 상기 Gordon의 특정 Hf 사례 외에, TMA/Al₂O₃, TiCl₄/H₂O, TDMAT/O₃ 등의 보편적으로 전이 가능한 독립 포화 dose+불확도는 not found. Elam 등의 125 °C QCM dose-response (2009, J. Phys. Chem. C, https://doi.org/10.1021/jp9049268)는 조건별 질량 증가의 독립 자료로 사용할 수 있다. 실제 QCM 관측값을 이용할 경우 반쪽 반응의 질량 변화가 들어오고 나가는 리간드·부산물의 순량이라는 점을 화학량론에 반영한다. GPC만으로 절대 반응 자리 밀도를 자동 확정하지 않는다.

## 4. LHAR 계측 및 표준: 실제 제품, 장비 차이, 공개 데이터

### 4.1 산업적으로 사용 가능한 테스트 칩

Chipmetrics PillarHall LHAR5 Datasheet, V6 (2024-07-05) 및 제품 설명에 따르면 높이 100/500 nm 계열, 칩 15×15 mm, 길이 5–5000 µm 및 폭 2–7000 µm 계열을 제공하며, 500 nm 높이에서 명목 AR 10–10,000이다. 800 °C까지 및 고진공에서 대기압까지의 적용 가능성은 해당 제품 사양 주장이다. 모든 압력·화학종·온도의 형상 및 막 계측 정확도를 보증하는 뜻은 아니다. 기하 공차의 완전한 통계 분포 not found. https://chipmetrics.com/wp-content/uploads/2024/10/LHAR5-Datasheet-V6-05-07-2024.pdf ; https://chipmetrics.com/ald-process-control-lhar5/

PillarHall LHAR4 제품 및 VTT의 Prototype 3B 기술 자료는 상부 구조를 제거한 후 내부에 남은 막을 평탄하게 접근하여 계측하는 방법을 제공한다. 칩 내부 표면을 직접 접근한다는 장점이 있지만 상부 구조를 제거하는 절차까지 포함하면 완전 비파괴 검사라고 부르지 않는다. https://chipmetrics.com/products/pillarhall-lhar4/ ; https://cris.vtt.fi/en/publications/pillarhall-lhar-structure-for-thin-film-conformality-measurements/

### 4.2 웨이퍼 내 침투 깊이와 평탄막 균일도는 따로 판정해야 한다

Utriainen 등 (2022), *Optical metrology of thin film conformality in lateral high aspect ratio structures*, Proc. SPIE 12008, 120080D, 특히 §3.3–3.4. https://doi.org/10.1117/12.2609643 ; https://acris.aalto.fi/ws/portalfiles/portal/84468163/CHEM_Utriainen_et_al_Optical_metrology_2022_Proc_SPIE_12008.pdf

| 실측 사례 | 공개된 관측량 | 우리 엔진에 주는 의미 |
|---|---|---|
| Reactor 1, 300 °C, 500 cycles, 7개 칩 | 평탄 두께 평균 46.9 nm, 표준편차 약 0.2 nm; PD50 약 103±8 µm | 평탄막 산포 약 0.5% 수준이어도 침투는 별도 공간 산포를 가짐 |
| 장비 1/2 중심 부근 | PD50 약 108/148 µm | 공급 경계·장비 변경 시 교정 또는 검증 필요. 장비 외 변수가 동일하게 통제된 인과 실험으로 과해석하지 않음 |
| Al₂O₃ 500/250 cycles | 64.2/33.5 nm, PD50 148±2/149±2 µm | 성장량과 침투 깊이의 각기 다른 민감도 |
| TiO₂ 500/250/125 cycles | 32.2/15.8/7.7 nm, PD50 82±2/82±3/72±4 µm | 매우 얇은 막에서는 광학 판독 신뢰도 하락 가능; 마지막 수치의 해석 주의 |

표 전체는 위 SPIE 논문에 국한된다. ± 표기의 신뢰 수준 및 상관관계는 해당 실험 정의를 다시 확인해야 하며 보편적 측정 불확도로 이전하지 않는다. 논문의 웨이퍼 위치별 원시 스캔 및 각 위치의 종별 압력 파형 파일: not found. 따라서 논문의 표/그림을 수치화한 비교와 원시 계측 검증을 구별한다.

PD50와 EAR 등 업체별 지표 정의를 혼동하지 않기 위해 보고서에서는 $\mathrm{EAR}_{50}=PD_{50}/d_h$를 별도로 저장하도록 제안한다. 예를 들어 $H=500$ nm인 충분히 넓은 슬릿에서는 $d_h\simeq1$ µm라서 PD50의 µm 숫자와 이 정의의 EAR 숫자가 같지만 $PD_{50}/H$는 두 배다. 기하학적 계산이며 공급업체가 모든 제품에 동일 지표를 쓴다는 주장이 아니다. 근거: https://doi.org/10.1117/12.2609643 ; https://chipmetrics.com/wp-content/uploads/2024/10/LHAR5-Datasheet-V6-05-07-2024.pdf

### 4.3 표준의 실제 범위

| 문서 | 적용 범위 | 확인되지 않은 것 |
|---|---|---|
| SEMI MF576-0812 (reapproved 1023), Test Method for Measurement of Insulator Thickness and Refractive Index on Silicon Substrates by Ellipsometry | Si 위 절연막 두께·굴절률 계측 | HAR 깊이 프로파일, sticking probability, purge 종료 기준에 대한 표준은 아님. https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry |
| ASTM F576-01 (withdrawn 2003) | 위 계측의 옛 ASTM 번호; SEMI 이관 | 폐지된 번호를 현재 합격 규격으로 인용하지 않음. https://store.astm.org/f0576-01.html |
| Chipmetrics LHAR 계측 문서 | 내부 피복률을 위한 상용 테스트 구조 및 optical metrology | 제조사 자체 측정 방법과 국제 표준 구분. ALD HAR dose/purge의 보편적 ISO/SEMI 합격 규격 not found. https://chipmetrics.com/ald-process-control-lhar5/ |

SEMI, ISO, IEC, VDI, VDA, ASTM, SAE 중 본 과제의 화학종별 HAR sticking probability 표 또는 범용 ALD/CVI 노출·퍼지 합격치를 정하는 유효 표준: not found. 관련 없는 표준을 형식적으로 나열하지 않는다.

### 4.4 공개 자료의 취득 등급

| 자료 | 공개 근거 | 용도와 남은 문제 |
|---|---|---|
| Yim 등 (2020), PCCP 22, 23107–23120, LHAR TMA/H₂O Al₂O₃ | 논문 https://doi.org/10.1039/D0CP03358H ; 데이터 레코드 https://zenodo.org/records/3974438 및 https://doi.org/10.5281/zenodo.3974438 | 기존 보고서도 선정한 첫 실험 후보; raw 파일의 직접 다운로드·스키마·해시 재검증은 이번에 수행하지 못함. |
| Utriainen 등 (2022), SPIE | 공개 논문 표와 그림 https://doi.org/10.1117/12.2609643 | 새로 추가할 장비/위치 외삽 테스트. 원본 스캔과 공급 이력 not found. |
| Larrabee 등 (2013), RSI | 주입 장치 및 그림, 압력-노출 응답 https://doi.org/10.1063/1.4774042 | 기상 공급 모형의 독립 보정·검증 계획. 센서 raw CSV not found. |
| Gordon 등 (2003) | 공개 원문, 기하 및 노출 사례 https://gordon.faculty.chemistry.harvard.edu/sites/g/files/omnuum7801/files/gordon/files/model.pdf | 기하 변화와 이론 노출 하한. 정량 원시 불확도 not found. |

실무 제안: LHAR 칩은 기하를 직접 측정한 샘플 ID, 위치, 입구 두께/깊이별 두께, 유량·기저압력·온도 및 각각의 검출한계가 연결된 레코드로 저장한다. $\mathrm{SC}=h_b/h_e$의 선형 불확도 전파는

$$
u_{\mathrm{SC}}^2\simeq
\frac{u_b^2}{h_e^2}
+\frac{h_b^2u_e^2}{h_e^4}
-\frac{2h_b}{h_e^3}\operatorname{Cov}(h_b,h_e).
$$

공통 광학 보정 오차가 있을 수 있으므로 독립 가정은 계측 기록으로 확인한다. 식은 비율의 일반적 1차 전파이며 허용 오차는 표준에서 자동 제공되지 않는다. SEMI 계측 적용 범위: https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry

## 5. 임의 CAD 형상: 네트워크 → 표면 적분/입자 → 고비용 특화 솔버

### 5.1 벤더가 제공하는 기능과 검증 증거

| 도구 | 실제 접근 | 이번 과제에서 인정할 범위 |
|---|---|---|
| COMSOL Molecular Flow Module 6.3/6.4 | 자유분자 영역의 표면 각도계수/직접 표면 간 전달; 벽 방출, 흡착, 펌프 경계. 전이 영역에 별도 kinetic 해석 기능 | CAD 가시성, 자유분자 플럭스, 정압 분포 비교에 유용. 준정상 분자류 모델에서 채널의 유한 이동시간/탈착 꼬리가 자동 검증되는 것은 아님. https://doc.comsol.com/6.4/doc/com.comsol.help.molec/molec_ug_modeling.5.08.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.molec/molec_ug_fluidflow_rarefied.6.28.html ; https://www.comsol.com/molecular-flow-module |
| ViennaPS | level-set 기반 형상 진행 및 ray tracing; SingleParticleALD 공개 구현/예제 | stickingProbability, gasMeanFreePath, growthPerCycle, pulseTime 등의 입력으로 피복 형상/전면 비교 가능. 공급 파형·퍼지 잔류 정확도, 임의 CAD에 대한 독립 실측 오차, FMI 연결 보증 not found. Reiter & Filipovic, SoftwareX 32 (2025), 102453. https://doi.org/10.1016/j.softx.2025.102453 ; https://viennatools.github.io/ViennaPS/ ; https://github.com/ViennaTools/ViennaPS/blob/master/examples/atomicLayerDeposition/atomicLayerDeposition.py |
| Synopsys Sentaurus Topography | feature-scale 공정, 증착·식각·void 등 복잡한 형상 변화 지원 | 벤더 기능 설명. 우리 ALD/CVI 반응계의 독립 측정 데이터·절대 오차 not found. https://www.synopsys.com/manufacturing/tcad/process-simulation/sentaurus-topography.html |
| Silvaco Victory Process | 기하/물리 기반 공정 형상 모델링 및 레이아웃 활용 | TCAD 통합 사례 후보. 동일 precursor/surface의 절대 $s,D$ 검증 및 정확도 자료 not found. https://silvaco.com/products/manufacturing/tcad/victory-process/ |

COMSOL 문서의 load-lock 수분 방출 사례도 벽 상태와 배기를 나눠 모델링할 좋은 데모지만, 우리 장비의 독립 실험 검증이 아니다. https://doc.comsol.com/6.4/doc/com.comsol.help.molec/molec_introduction.2.02.html

### 5.2 첫 번째 확장: 단면 변화가 있는 보존적 1D 네트워크

수학/제안: 종별 확산 저항을 길이 $x$ 방향으로 적분한다.

$$
\mathcal R_{ij}=\int_i^j\frac{dx}{A(x)D_i(x)},\quad
F_{ij}=\frac{c_i-c_j}{\mathcal R_{ij}},
$$

$\mathcal R$ [s/m³], $F$ [mol/s]. 아래 첨자 $i,j$는 노드이며 필요하면 종 첨자를 추가한다. 비반응 정상 구간 및 국소 단면 혼합 가정에서 성립한다. 반응 구간은 유한체적 셀마다 벽 반응 및 기체 저장을 추가한다. 노드 $j$에서는

$$
\frac{dn_{j,\alpha}}{dt}=
\sum_k F_{kj,\alpha}-\sum_k F_{jk,\alpha}
-A_{r,j}r_{j,\alpha}+\dot n_{j,\alpha}^{\rm source}.
$$

정지 체적/혼합, 좁은 목, 곡관, 가지, 외부 연결, 막힌 끝을 그래프로 나타내고 $P_r$과 $P_w$를 구별한다. 반응 면적에 고체 표면적을 모두 포함하지 않는다. 근거 수송식: https://doi.org/10.1063/1.5028178 ; https://doc.comsol.com/6.4/doc/com.comsol.help.molec/molec_ug_modeling.5.08.html

단면 급변, 입구 효과 및 가지에서 횡단 농도 혼합이 성립하지 않거나 자유분자 비국소 이동이 큰 경우는 네트워크 유효 conductance를 특화 솔버로 비교하거나 3D로 올린다. 임의 3D를 1D hydraulic diameter 하나로 줄여도 된다는 검증 근거는 not found.

### 5.3 두 번째 확장: ballistic surface transport

고 Kn, 정적 기하, 확산적 반사 및 무기체 충돌의 표면 전달을 위한 수학/제안:

$$
\sum_j F_{ij}+F_{i,\rm escape}=1,\quad
G_j=\frac{\sum_i A_i J_i F_{ij}}{A_j}.
$$

$F_{ij}$는 면 $i$에서 방출된 분자가 면 $j$에 도달할 확률, $J_i$ 방출 유속, $G_j$ 입사 유속 [mol/(m² s)], $A_i$ [m²]. 확산적 상호가시성의 이상 조건에서 $A_iF_{ij}=A_jF_{ji}$를 수치 검사로 이용한다. 표면별 sticking, 반사, 탈착, 개방 경계를 합쳐 몰수 보존을 검증한다. 자유분자 벤더 해석의 표면 접근: https://doc.comsol.com/6.4/doc/com.comsol.help.molec/molec_ug_modeling.5.08.html

독립 표본 $N$개인 단순 Monte Carlo 전달 확률의 샘플링 표준편차 추정은 $\sqrt{\hat F(1-\hat F)/N}$. 이는 표본 오차일 뿐 형상·반응 가정의 실험 오차가 아니다. 전달 경로의 실제 이동시간이 목적에 중요하면 준정상 전달행렬만으로 purge를 풀지 않고 시간 지연/기체 저장을 추가한다. 전이 영역은 COMSOL의 분자류/전이 유동 구분과 같이 별도 검증한다. https://www.comsol.com/molecular-flow-module

증착이 진행하면 평행 벽 간 틈은 균일 막 성장에 한해 $H_{\rm new}=H_{\rm old}-2\delta$이며, 목이 폐색되면 그래프 연결 상태를 변경한다. 임의 곡면·동시 반응·막 밀도의 실제 변화는 level-set 등 특화 형상 실행으로 올릴 수 있다. ViennaPS의 형상 진행 근거: https://doi.org/10.1016/j.softx.2025.102453

## 6. 반응기 공급과 열: 언제 연결해야 하는가

### 6.1 시간에 따른 부분압력 경계를 계측하는 표준

| 표준 | 판과 적용 범위 | P04에 적용 |
|---|---|---|
| ISO 3567:2026, 2판, Vacuum gauges — Calibration by direct comparison with a reference gauge | 기준 진공계와 비교 교정; 공개 범위 약 10⁻⁶ Pa–133 kPa, 적용 가능한 장비에 의존 | 기준압력 및 진공계 교정 기록을 입구/챔버 경계에 연결. https://www.iso.org/standard/85890.html |
| ISO 27893:2026, Vacuum technology — Vacuum gauges — Evaluation of the uncertainties of results of calibrations by direct comparison with a reference gauge | 비교 교정 불확도 평가 | 압력 오차 예산을 따로 보존. https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/58/85889.html |
| ISO 21360-1:2020, Vacuum technology — Standard methods for measuring vacuum-pump performance — Part 1 | 펌프 성능 측정 일반 방법, throughput/orifice/pump-down 계열 | $S_{\rm eff}$ 및 배기 특성 계측의 근거. https://www.iso.org/standard/79940.html |

이 규격은 총압 진공계 교정, 펌프 성능에 대한 근거이며 순간 종별 부분압력, 고속 펄스 센서 응답 또는 허용 불순물의 완전한 기준을 대신하지 않는다. 각 계측의 고주파 동적 교정 방법 및 각 전구체의 종별 감도·불확도 표준 데이터는 not found.

### 6.2 공급량 제한의 모델

혼합 챔버 노드로 시작할 때의 보존식(수학/제안):

$$
\frac{d(Vc_\alpha)}{dt}
=\dot n_{{\rm in},\alpha}-S_\alpha c_\alpha
-\sum_jF_{\alpha,j}
-A_w r_{\alpha,w}+\dot n_{\alpha,\rm gen}.
$$

$S_\alpha$는 해당 종의 유효 배기속도 [m³/s], $F$는 부품 채널로 유입되는 몰 유량, $A_w$는 반응기 벽면적, $\dot n_{\alpha,\rm gen}$은 생성 몰 유량이다. 온도가 변하는 이상기체에서는 $p_\alpha=c_\alpha RT$와 에너지 보존을 함께 쓴다. 장비 벽 흡착이 있는 경우 벽의 누적 상태도 추가한다. 주입 및 압력 이력의 근거: https://doi.org/10.1063/1.4774042 ; https://doc.comsol.com/6.4/doc/com.comsol.help.molec/molec_ug_fluidflow_rarefied.6.28.html

공급 제한의 초기 선별용 무차원수로

$$
\Xi=\frac{\sum_j A_{r,j}\Gamma_{\max,j}\nu_{\alpha,j}}
{n_{\alpha,\rm gas}(0)+\int\dot n_{{\rm in},\alpha}dt}
$$

를 제안한다. $\nu$는 종의 반응 자리당 몰 화학량론. $\Xi$는 전체 초기 용량/공급량의 비이며 배기로 사라지는 양은 분모에서 자동 차감되지 않는다. 1에 가까워지거나 큰 경우에는 공급 무한 가정을 신뢰할 수 없다. 작더라도 국소 고갈·응답 지연이 가능하다. 산업적으로 합의된 $\Xi$ 허용값은 not found. 실제 관측 $p_\alpha(t)$를 경계에 사용할 수 있으면 먼저 그것을 활용하고, 측정 위치와 부품 입구 간 전달함수 및 불확도를 기록한다.

현장 사례: Nguyen 등 (2025), Chemistry of Materials 37, 9633–9645, Forge Nano 등이 참여한 NMC811 분말 유동층 ALD의 residual gas analysis 연구에서는 반쪽 반응별 CO₂ 생성 및 종 응답을 정량적으로 분석한다. https://doi.org/10.1021/acs.chemmater.5c02268 . 센서가 배기 측에 있으면 입구 파형과 동일하지 않다. RGA의 선형 감도 구간에 대해 $I_m(t)=\sum_iK_{mi}p_i(t)+b_m$ (측정 질량채널 $m$, 종별 보정 감도 $K$, 기저 신호 $b$)를 후보 계측모델로 사용하고 이송·응답지연을 별도 고려한다. 원 데이터 전체의 native 시간열 파일과 현재 공장 장비에 전이할 감도 값 not found. 산업 참여 저자의 이해관계가 있는 실증 사례이므로 독립 기관의 범용 인증으로 취급하지 않는다.

### 6.3 반응열의 실측 사례

Lownsbury 등 (2017), Chemistry of Materials 29, 8566–8577의 TMA/H₂O 반쪽 반응 직접 열량측정은 기존 일반 보고서에 이미 포함되었다. 약 400 K에서 TMA와 물 반쪽 반응 각각 −342±39, −252±11 kJ/mol이라는 보고값은 논문의 몰 기준을 보존해야 한다. https://doi.org/10.1021/acs.chemmater.7b01491

이번에 추가할 현장 관련 사례: Greenberg 등 (2020), Chemistry of Materials 32, 10155–10164, 8 nm YSZ 나노분말 위 TMA/H₂O ALD에서 광학 pyrometry로 기준 온도 대비 약 20 °C의 상승을 관측하였다. https://doi.org/10.1021/acs.chemmater.0c03644 . 이는 분말의 높은 표면적에서 반응 발열을 무시할 수 없는 실제 사례이지 평탄 웨이퍼가 항상 20 °C 상승한다는 의미가 아니다. 내부 각 기공의 최고 온도, 해당 상승치의 신뢰구간 및 압력-온도 동시 원시 자료: not found.

수학/제안: 첫 단계는 lumped 열 상태이다.

$$
C_{\rm th}\dot T=
\sum_i(-\Delta H_i)r_iA_i
-\frac{T-T_w}{R_{\rm th}},\qquad
\Delta T_{\rm ad}=\frac{\sum_i n_i|\Delta H_i|}{C_{\rm th}},
\quad \tau_T=R_{\rm th}C_{\rm th}.
$$

$C_{\rm th}$ [J/K], $R_{\rm th}$ [K/W], $T_w$ [K], $\Delta H_i$ [J/mol], $n_i$ [mol, 열량측정과 동일 반응 기준]. Arrhenius 반응 속도에서 작은 온도 변화에 따른 $\Delta\ln k\simeq E_a\Delta T/(RT^2)$를 선별용으로 사용한다. $\Delta T_{\rm ad}$ 및 $\tau_T$를 허용 온도 변화·반응 시간에 비교하고, 열구배가 중요한 경우 고체 열전도와 국소 반응 열유속 $q_s''=(-\Delta H_i)r_i$ [W/m²]를 연결한다. 흡착열, 반응열, 응축·증발열의 정의를 분리하여 동일 열을 두 번 넣지 않는다. 근거: https://doi.org/10.1021/acs.chemmater.7b01491 ; https://doi.org/10.1021/acs.chemmater.0c03644

일정 온도로 보아도 되는 보편적 $\Delta T$ 한계, 임의 HAR 위의 동시 온도·농도·막 두께 실험 데이터: not found. 따라서 실제 온도 공차와 반응 민감도를 먼저 지정한다.

## 7. CVI 및 반도체 외 영역의 실무 검증

### 7.1 Chemical vapor infiltration: 반응이 꺼지지 않으며 형상이 변한다

ALD와 달리 지속 반응·증착을 하는 CVI의 모델 계약은 표면 포화로 소비가 자동 종료되지 않는 조건을 포함해야 한다. Shima 등 (2025)의 화학별 유효 sticking probability가 §3.3의 실제 예이며, 기존 일반 조사에서도 사용되었다. https://doi.org/10.1021/acsaenm.5c00519

새로운 산업 사례: Shinde, Kamal, Rajasekhar, Devasia, Sharma (2025), Journal of the American Ceramic Society 108, e20591, C/SiC preform의 산업적 CVI에 대한 모델 및 실험 비교. 내부/외부 반응기 유동 및 preform의 기공/밀도 변화에 대한 비교를 제공하는 후보이며, 이번 접근 범위에서는 원문 세부 운전 조건·오차와 원시 데이터까지 확정하지 못했다: not found. https://doi.org/10.1111/jace.20591 . Reuge & Vignoles (2005), Journal of Materials Processing Technology 166, 15–29의 CVI 모델은 반응기 크기 및 공급·유동 조건의 중요성을 다루는 추가 후보이다. https://doi.org/10.1016/j.jmatprotec.2004.07.064

수학/제안: 고체 preform의 대표체적 모델

$$
\partial_t(\varepsilon c)+\nabla\cdot(\mathbf u c-D_{\rm eff}\nabla c)
=-a_s r,\quad
D_{\rm eff}=\varepsilon D/\tau,
$$

$$
\partial_t\varepsilon=-a_s(M_s/\rho_s)r_s.
$$

$\varepsilon$ 기공률 [무차원], $\mathbf u$ superficial velocity [m/s], $a_s$ 반응면적/전체 체적 [m⁻¹], $M_s$ 고체의 몰 질량 [kg/mol], $\rho_s$ [kg/m³], $r_s$ 고체 생성 몰속도 [mol/(m² s)]. $\tau$는 확산 저항에 쓰는 tortuosity factor로 정의하며 경로 길이 비의 제곱 등을 사용하는 다른 정의와 혼용하지 않는다. $D_{\rm eff}$는 전체 체적 기준이며 기상 체적 기준 계수와 다르다. 모형은 등가 균질화 및 기공률 진화 근사이고 실제 $a_s(\varepsilon)$와 $\tau(\varepsilon)$는 실측 또는 독립 형상 자료가 필요하다. 산업 CVI 자료의 세부 계수 및 불확도 not found. 근거: https://doi.org/10.1111/jace.20591 ; https://doi.org/10.1021/acsaenm.5c00519

CVI 검증은 총 질량 증가만으로 끝내지 않고 단면 위치별 밀도/공극률·막 두께 및 입구 고갈을 관측해야 한다는 제안이다. 기공 폐색 및 공급 제약을 검증하는 테스트로 쓰되, ALD 사이트 포화 모델과 동일한 물성을 공유하지 않는다.

### 7.2 촉매: 흡착 면적과 확산을 분리해 측정

ISO 9277:2022, 3판, *Determination of the specific surface area of solids by gas adsorption — BET method*. 특정 기체가 접근할 수 있는 비표면적을 계측하는 규격이며 반응 활성 자리 밀도, 활성 표면의 sticking probability 또는 유효 확산계수 시험 자체는 아니다. https://www.iso.org/standard/71014.html

BET 면적 $S_{\rm BET}$ [m²/kg]과 건조 벌크 밀도 $\rho_b$ [kg/m³]로 $a_{\rm BET}=S_{\rm BET}\rho_b$ [m⁻¹]를 환산할 수 있지만, 이를 $a_s$ 반응면적으로 사용하려면 활성 면적 비율 또는 화학흡착 데이터가 별도로 필요하다.

촉매 펠릿의 독립 수송 검증 후보: *Effective Diffusivity Measurements on Porous Catalyst Pellets at Elevated Temperature and Pressure*, Chemical Engineering Research and Design 77 (1999), 55–61. 수정 Wicke–Kallenbach 셀에서 steam-reforming 관련 기체, 293–873 K, 1–10 bar를 조사하고 압력의 역비례 관계가 항상 성립하지 않음을 관찰하였다. 원문 전부에 접근하지 못해 저자 전체 목록 및 각 쌍의 확산계수·불확도·raw curve는 not found. https://doi.org/10.1205/026387699525873 . 이 자료는 무조건적인 $1/p$ 보정의 위험 및 독립 투과/확산 셀의 필요성을 뒷받침하되 아직 수치 합격 사례로 등록하지 않는다.

제안: 반응 없는 펠릿의 steady diffusion 셀에서 양단 농도차 $\Delta c$, 단면 $A$, 두께 $L$ 및 정상 몰 유량 $\dot n$을 얻으면 $D_{\rm eff}=\dot n L/(A\Delta c)$ [m²/s]를 추정한다. 반응 조건에서는 동일 펠릿의 외부 전달 저항 및 속도 계수를 별도 측정한 후 Thiele/효과계수 해로 비교한다. 관련 계측 사례와 전제: https://doi.org/10.1205/026387699525873 ; https://www.iso.org/standard/71014.html . 완전한 독립 촉매 원시 데이터 세트는 not found.

### 7.3 다공성 수분·건조: 물성 계측 표준으로 모델을 분해

| 표준 | 판/절 | 관측량 |
|---|---|---|
| ISO 12571:2021, 3판, Hygrothermal performance of building materials and products — Determination of hygroscopic sorption properties | 공개 목차 §4, 7–10 및 적용 범위 | 온도·상대습도를 제어한 흡습/탈습 수분량 및 이력. https://www.iso.org/standard/79595.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A12571%3Aed-3%3Av1%3Aen |
| ISO 12572:2016, 2판 및 amendment | Water vapour transmission properties — Cup method | 일정 수증기 압력차에서 질량 전달/투습 계수. https://www.iso.org/standard/64988.html ; https://www.iso.org/standard/87869.html |

수학/제안: 일정 조건의 cup 실험에서 투습도 계수 $\delta$는

$$
\delta=\frac{\dot m\,l}{A\Delta p_v}
\quad[\mathrm{kg/(m\,s\,Pa)}].
$$

$\dot m$ [kg/s], $l$ [m], $\Delta p_v$ [Pa]. 수분 저장 밀도 $w$ [kg/m³], 등온 국소 평형의 저장 용량 $C_w=\partial w/\partial p_v$ [kg/(m³ Pa)]를 별도 등온선에서 얻으면 선형화한 유효 수분 확산계수는 $D_w=\delta/C_w$ [m²/s]. 실제 고습 영역의 모세관 이동, 비평형 및 흡·탈습 히스테리시스는 이 단순식을 벗어날 수 있다. 위 표준은 계측량의 독립성을 뒷받침하며 이 단순 관계 자체는 보존식에서 도출한 제한적 모델이다. https://www.iso.org/standard/64988.html ; https://www.iso.org/standard/79595.html

기존 일반 조사에 수록된 다층 gypsum hygroscopic buffering benchmark, International Journal of Heat and Mass Transfer 53 (2010), 3638–3654, https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 를 다시 후보로 삼되, 이번 관점에서는 위 두 표준을 적용한 독립 sorption·permeability 계측 및 시간변화 입력을 우선한다. 내부 프로젝트의 37점 석고 자료를 이미 독립 정확도 승인으로 간주하지 않는다. ALD 기상 수송이나 표면 물성에 석고 숫자를 대입하지 않는다. 완전 공개 raw 계측 및 재현 메타데이터: not found.

### 7.4 멸균 lumen: 가장 어려운 끝단의 조건별 판정

ISO 22441:2022, 1판, *Sterilization of health care products — Low temperature vaporized hydrogen peroxide — Requirements for the development, validation and routine control of a sterilization process for medical devices*. 실제 의료기기용 기화 과산화수소 공정의 개발·검증·일상 관리 범위를 정하는 표준으로, FDA 인정 표준 번호 14-586도 확인했다. 이 문서는 ALD용 물성 표준이 아니며 임의 형상 멸균 성공의 일반 보증도 아니다. https://www.iso.org/standard/73214.html ; https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=44295

FDA 510(k) K222093 (2022), STERIS V-PRO maX 관련 제품 문서의 공개 lumen labeling 예:

| 제품의 검증된 lumen 범위 예 | 공개 수치 |
|---|---|
| 특정 dead-end lumen | 내경 ≥1.3 mm, 길이 ≤73 mm |
| 특정 stainless steel single/dual/triple-channel lumen | 내경 ≥0.77 mm, 길이 ≤527 mm |
| 해당 lumen cycle의 부하 제한 사례 | 최대 20 lumens, 최대 부하 8.9 kg |

출처: FDA 공개 심사 요약 https://www.accessdata.fda.gov/cdrh_docs/pdf22/K222093.pdf . 각 수치는 해당 문서의 장비·재료·cycle·load 조건을 함께 읽어야 한다. 범위를 벗어나는 기기 멸균 레시피로 사용하지 않으며 실제 현장 사용 설명서/인증을 대체하지 않는다.

독립 기상 H₂O₂–air 확산계수는 §3.1 NIST 자료를 이용할 수 있지만 액막 응축, 벽 반응과 미생물 생존은 별도 물리이다. 끝단 생물학적 지표 합격/불합격은 기체 농도나 sticking probability의 직접 측정값이 아니다. 단순 1차 사멸을 가정한 비교용 adapter라면

$$
\log_{10}(N_0/N(t))=\frac{1}{\ln 10}\int_0^t k_{\rm kill}(c,T,\ldots)dt.
$$

$k_{\rm kill}$ [s⁻¹], $N$ 생존 수. 이는 가정한 수학적 정의일 뿐 규격 준수 판정식이 아니다. 부하별 종 농도 시간열, 독립 벽면 반응계수, 사멸 속도·불확도 전체 raw set은 not found. 의료기기 적합성이나 멸균 효력을 우리 시뮬레이터가 인증했다고 표기하지 않는다. 근거: https://www.iso.org/standard/73214.html ; https://doi.org/10.6028/NIST.TN.2279 ; https://www.accessdata.fda.gov/cdrh_docs/pdf22/K222093.pdf

## 8. 실무 검증 계약: 정확도 승인과 후보 제안 분리

### 8.1 ASME V&V 관점

ASME V&V 20-2009 (R2021), *Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer*, 공개 적용 범위는 지정 검증점과 특정 관심 변수에 대한 실험 및 수치 해의 불확도 고려이다. 모든 시뮬레이션에 적용되는 5% 합격 허용오차를 정한 표준이라는 근거는 not found. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty

우리 엔진의 제안(ASME 원문 조항의 직접 인용이 아님): 실험 $D$와 예측 $S$의 비교 오차 $E=S-D$, 수치오차 $u_{\rm num}$, 계측 $u_{\rm exp}$, 입력 물성·경계의 공분산 $\Sigma$와 민감도 $J$를 분리 기록한다.

$$
u_{\rm val}^2=u_{\rm num}^2+u_{\rm exp}^2+J\Sigma J^T
$$

서로 독립인 그룹을 전제로 한 근사이며 공유 오차 또는 데이터 적합에 따른 상관이 있으면 교차항을 포함한다. 용도별 허용오차 $T_{\rm use}$와 선택한 신뢰수준의 확장 불확도 $U$를 먼저 정한다. 보수적인 승인 규칙 후보는 $|E|+U\le T_{\rm use}$. 이는 제안한 guard band이지 ASME에서 요구하는 유일 판정식이 아니다. $U$ 또는 $T_{\rm use}$가 근거 없이 비어 있으면 **비교만 완료, 실험 정확도 승인 보류**로 남긴다.

### 8.2 실행 가능한 검증 묶음

| 단계 | 독립 입력 및 관측 | 고정할 판정량과 출처 |
|---|---|---|
| V0 수치 검증 | 균일 단면, 비반응 끝 및 확산만; 선형 1차 반응; 형상별 보존 | 질량 수지, $\tau_D$, Thiele의 정확해, 시간/공간격자 수렴. https://doi.org/10.1063/1.5028178 |
| V1 공급원/경계 | 독립 주입 체적·압력, 실제 센서 파형 및 배기특성 | dose 적분, 응답 및 꼬리. https://doi.org/10.1063/1.4774042 ; https://www.iso.org/standard/85890.html ; https://www.iso.org/standard/79940.html |
| V2 독립 기체 물성 | H₂O–N₂의 NIST 기준값 및 유효 온도 구간, 별도 Kn 모델 | $D_m$ 및 단위·압력 스케일; TMA 등 미확인 물성을 자동 채우지 않음. https://doi.org/10.6028/NIST.TN.2279 |
| V3 표면 반응 독립 교정 | SFG, QCM; 표면 상태·온도 및 입사 유속; calorimetry | $s_0$, site storage, 반응열 각각의 측정 및 추정 플래그. https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.4993597 ; https://doi.org/10.1021/jp9049268 ; https://doi.org/10.1021/acs.chemmater.7b01491 |
| V4 일정 단면 실험 | 공개 LHAR thickness profile의 sample/조건 분리 | SC, PD50, GPC, 위치별 오차. https://doi.org/10.1039/D0CP03358H ; https://doi.org/10.5281/zenodo.3974438 |
| V5 장비/위치 외삽 | 별도 LHAR 웨이퍼 위치와 장비의 표/그림 | 평탄막과 PD50을 각각 검증. https://doi.org/10.1117/12.2609643 |
| V6 단면/형상 확장 | Gordon 홀, 가상 수축/분기 및 타 솔버와 같은 입력 비교 | 기하, 몰 보존, 국소/전역 플럭스, 좁은 목 및 형상 진행. https://gordon.faculty.chemistry.harvard.edu/sites/g/files/omnuum7801/files/gordon/files/model.pdf ; https://doi.org/10.1016/j.softx.2025.102453 ; https://www.comsol.com/molecular-flow-module |
| V7 공급 고갈/반응열 | RGA 기반 분말 공정, 분말 온도 변화 실험 | 종별 배출/생성량, 온도 상승, 열수지. https://doi.org/10.1021/acs.chemmater.5c02268 ; https://doi.org/10.1021/acs.chemmater.0c03644 |
| V8 비포화 CVI | 독립 preform 기하, 공급 및 단면 밀도/기공률 | 진화하는 pore area 및 폐색, 열 ALD와 분리. https://doi.org/10.1111/jace.20591 ; https://doi.org/10.1021/acsaenm.5c00519 |
| V9 타 산업 독립성 | BET·확산 셀, ISO sorption/cup, 규제 문서의 lumen 끝단 | 각각 면적, 확산/저장, 시스템 endpoint 분리. https://www.iso.org/standard/71014.html ; https://doi.org/10.1205/026387699525873 ; https://www.iso.org/standard/79595.html ; https://www.iso.org/standard/64988.html ; https://www.accessdata.fda.gov/cdrh_docs/pdf22/K222093.pdf |

V6의 교차 솔버 비교는 실험 승인과 구분한다. V7–V9 중 원자료 미확보 건은 비교 계획에만 포함하며 현재 검증을 완료한 것으로 등록하지 않는다. V4는 가능하면 raw 파일 확인 및 해시 고정 후, 같은 프로파일에서 물성을 맞추고 다시 동일 프로파일로 합격 선언하지 않는다. 온도·노출·형상·장비 단위로 holdout을 사전에 지정하고 보정 데이터와 겹치는지 검사한다.

### 8.3 모델과 표본 등록 계약

다음은 조사에서 도출한 구현 제안이다. 근거는 NIST 물성 평가, Larrabee 주입 계측, SPIE 공간 계측, ASME 검증 및 ISO 진공계 교정의 역할 분리이다. https://doi.org/10.6028/NIST.TN.2279 ; https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1117/12.2609643 ; https://www.iso.org/standard/85890.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

| 기록 | 최소 필드 |
|---|---|
| Property | species, carrier gas, surface composition/termination, coverage range, phase, unit, reference T/p, validity bounds, independent/fit/vendor flag, measurement method, uncertainty definition, citation URL, version |
| Geometry | CAD face ID/role, open/blind, $A(x)$, $P_w(x)$, $P_r(x)$, reactive end face, $d_h$, AR convention, geometry uncertainty, update revision |
| Boundary | command waveform, measured $p_i(t)$, total pressure, T, sensor location, timebase/latency, source inventory, MFC/valve/pump calibration, detection limit |
| Physics state | gas moles per cell, adsorbed/reversibly stored state, surface termination, deposited solid, wall state, heat state, reactor inventory, clock, integrator internal state where needed, RNG state where applicable |
| Validation | raw hash, source ID, calibration/holdout partition, unit conversions, metric definition, acceptance tolerance and justification, numerical/measurement/input uncertainty, failure reason |

상태 복원 후 정확한 연속 실행 검사는 자체 코드 검증이다. 형상 또는 표면 변경으로 물성이 재선택되면 provenance와 이전 상태 변환을 기록하며, 공급 제어기의 이벤트 시점과 적분기 상태까지 복원 가능한 범위인지 별도로 검증한다.

후보 검색은 다음과 같이 목적/제약을 사용한다(수학/제안).

$$
\min (t_A+t_{p,A}+t_B+t_{p,B})
$$

$$
\text{s.t.}\quad
\min_{\Omega_r}\theta_{\rm end}\ge\theta_{\rm req},\quad
SC_L\ge SC_{\rm req},\quad
n_{A,\rm residual}\le n_{\rm req},\quad
T\in[T_{\min},T_{\max}].
$$

$\Omega_r$는 실제 반응 면 집합. 목표 막 두께 및 균일성, 잔류 기준, 비용·소모량 등은 사용 목적에 따라 추가한다. 물성·계측 불확도가 있다면 보수적인 예측 경계 또는 확률 제약을 사용하고 그 정의를 노출한다. 미확인 물성 또는 허용치로 인해 판정할 수 없는 경우, 후보를 확정된 최적 레시피가 아닌 **조건부 후보/판정 보류**로 표시한다. 현장 장비별 목표 수치의 보편적 규격은 not found. 근거: https://doi.org/10.1117/12.2609643 ; https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1021/acs.chemmater.0c03644

## 9. 조사 한계와 실무·학술 간 차이

- 학술의 prescribed inlet exposure는 실장비 밸브 열림 시간과 일치한다고 가정할 수 없다. 독립 공급계 교정은 Larrabee 2013 사례와 ISO 진공계 규격으로 설계 가능하다. https://doi.org/10.1063/1.4774042 ; https://www.iso.org/standard/85890.html
- 벤더의 평탄막 균일도, 장비 SOP, 제품 최대 AR는 실제 HAR 포화 및 purge의 독립 증명으로 사용할 수 없다. SPIE의 PD50 산포가 이를 보여 주며, 모든 업체가 동일 conformality 기준을 사용한다는 근거는 not found. https://doi.org/10.1117/12.2609643 ; https://plasma.oxinst.com/technologies/atomic-layer-deposition
- 실제 전구체/표면의 직접 충돌 확률, desorption/coverage 의존 계수의 공분산, 종별 입구 파형과 불확도를 함께 제공하는 범용 데이터 라이브러리는 not found. SFG·QCM·HAR 역추정 값을 동일 등급으로 취급하지 않는다. https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.4993597 ; https://doi.org/10.1116/1.5093620
- 일부 유료 표준 본문·논문 전문과 PDF의 일부 화면 확인에 제한이 있었고, 공개 카탈로그 및 저자/기관 공개본에서 확인한 범위만 인용하였다. raw 실험 파일의 직접 다운로드, 정합화, 재실행, 독립 합격 판정은 수행하지 않았다. 표준 적용 가능성과 실제 표준 준수는 별도 문제다.
- 임의 3D 위의 표면별 물성, 주입·퍼지·반응열을 함께 검증하는 공개 완전 데이터 세트 및 보편적 실험 정확도 허용치: not found. 상용 또는 공개 코드의 기능 비교는 실제 정확도 승인과 다르다. https://www.comsol.com/molecular-flow-module ; https://doi.org/10.1016/j.softx.2025.102453 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

**결론:** 모델 확장의 성공 기준을 단순히 더 복잡한 형상에서 계산된다는 것으로 정하지 말고, 먼저 독립 수송 물성과 장비 경계, 정량 표면 상태, 측정 불확도를 연결하여 고정된 실험에서 예측을 비교할 수 있는지로 정한다. 이후 복잡한 topology와 reaction heat를 각각 분리 승인한다. 현재 조사만으로 프로젝트의 65/100이나 독립 실험 정확도 승인 상태를 변경할 근거는 없다.

## 10. 우리 사례에서 바뀌는 점 → 근거

| 변경 권고 | 근거 URL |
|---|---|
| 밸브 시간·주입 몰수·부분압력 적분·입사 dose를 별개로 저장; 공급 파형을 먼저 연결 | https://doi.org/10.1063/1.4774042 ; https://tanglab.hku.hk/wp-content/uploads/2023/09/Savannah_ALD_User_Manual_2007.pdf |
| Gordon은 단위반응확률 하한 검사; 실제 노출 후보는 점유율·수송·공급 연성 | https://gordon.faculty.chemistry.harvard.edu/sites/g/files/omnuum7801/files/gordon/files/model.pdf ; https://doi.org/10.1063/1.5028178 |
| H₂O–N₂ 등 NIST 권고 물성과 불확도를 라이브러리에 추가; TMA 등 미확인 $D_m$은 보류 | https://doi.org/10.6028/NIST.TN.2279 |
| SFG·QCM·HAR 역추정 분리, 표면 termination·coverage·온도를 물성 키에 포함 | https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.4993597 ; https://doi.org/10.1116/1.5093620 |
| LHAR 깊이 프로파일과 평탄막 균일도를 별도 검증; 장비 및 웨이퍼 위치 holdout 추가 | https://doi.org/10.1117/12.2609643 ; https://doi.org/10.5281/zenodo.3974438 ; https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry |
| CAD의 가변 단면·반응 둘레·끝면 상태를 보존형 네트워크에 연결하고 자유분자 형상은 ballistic 비교 | https://doc.comsol.com/6.4/doc/com.comsol.help.molec/molec_ug_modeling.5.08.html ; https://doi.org/10.1016/j.softx.2025.102453 |
| 챔버-채널-벽의 퍼지를 구별하고 진공계·펌프 교정 및 잔류 endpoint를 계약에 포함 | https://www.iso.org/standard/85890.html ; https://www.iso.org/standard/79940.html ; https://doi.org/10.1063/1.4774042 |
| RGA로 공급 고갈/생성종 확인; 반응열은 calorimetry와 분말 온도 실측을 따로 연결 | https://doi.org/10.1021/acs.chemmater.5c02268 ; https://doi.org/10.1021/acs.chemmater.7b01491 ; https://doi.org/10.1021/acs.chemmater.0c03644 |
| CVI의 공극률 진화, 촉매의 독립 확산, 건조의 독립 sorption/permeability, lumen 끝단을 서로 다른 검증 adapter로 추가 | https://doi.org/10.1111/jace.20591 ; https://www.iso.org/standard/71014.html ; https://doi.org/10.1205/026387699525873 ; https://www.iso.org/standard/79595.html ; https://www.iso.org/standard/64988.html ; https://www.iso.org/standard/73214.html ; https://www.accessdata.fda.gov/cdrh_docs/pdf22/K222093.pdf |
| 용도별 사전 허용치·불확도·독립 데이터 분할이 없으면 검증 완료/정확도 승인 표시 금지 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.iso.org/standard/85890.html |
