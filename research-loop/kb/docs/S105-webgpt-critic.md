---
id: S105-webgpt-critic
question_id: S105
domain: semiconductor-processes
source: webgpt-critic
title: 식각 깊이와 패턴 밀도에 따른 속도 변화
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PLASMA_ETCH 행의 공정 모델·실측 연결 한계
---
# S105 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S105 비판 연구 보고서 — 개구 면적률별 플라즈마 식각 깊이: 단조 고갈·ARDE 축약 모델의 반증 조건

조사일: 2026-11-29. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S105/webgpt.md (master, blob 7a7f713a9891930f3e75538c02cd4cd96a6f7dac). GitHub에서 내용을 읽고 문헌 목록을 대조했다. 기존 보고서의 설명을 반복하기보다 새 자료를 우선하고, 이미 사용된 Jensen–Hansen 및 Coburn–Winters는 반증의 기준 모델을 특정하는 데만 다시 인용한다. Deep Research 미사용.

## 0. 결론: 모델을 택하기보다 틀렸다고 판정할 조건부터 등록한다

**권고: 기존의 공급–소비 및 형상 전달 모델은 '조건부 정상 로딩 모델'로 유지하되, 모든 공정에서 사용 가능한 식각 깊이 모델이라는 지위를 부여하지 않는다.** 특히 개구율이 높으면 깊이가 낮아진다는 방향, 폭이 좁으면 항상 느려진다는 방향, 동일한 RF·유량이면 동일한 깊이를 얻는다는 가정, 그리고 보정된 반응확률이 물질 자체의 독립 계수라는 해석을 각각 반증 대상으로 등록한다.

| 반증 질문 | 새로 확인한 증거 | TAKT/공통 물리에서 바뀌는 결정 |
|---|---|---|
| 밀도 증가에 따른 깊이 감소가 중간 밀도에서도 분해능 있게 관측되는가? | Gilgunn(2010), CMU 박사논문 §4.5, Fig. 4.27: 중간 밀도에서 차이가 유의하지 않았고, 후속 변경 시험에는 장비 이상이 개입했다. https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf | 단조 모델의 중간 밀도 순위까지 맞는다고 인정하지 않는다. |
| 챔버의 농도·벽 손실이 레시피에 대해 불변인가? | Kim & Aydil(2003), J. Electrochem. Soc. 150(7): 벽 상태 변화로 중심과 가장자리 식각률의 상대 순위가 뒤집혔다. https://doi.org/10.1149/1.1578481 | 챔버 상태를 웨이퍼 외부의 공유 상태로 남긴다. |
| 적합 반응확률을 타 레시피에 이식할 수 있는가? | Shi et al.(2020), Micromachines 11(9), 864, Tables 1–2: 레시피별로 크게 달랐다. https://doi.org/10.3390/mi11090864 | 적합 계수와 독립 물성의 저장 타입을 구분한다. |
| 깊이를 측정하는 구조는 원래 공정을 교란하지 않는가? | Baklykov et al.(2021), Micromachines 12(5), 534, Figs. 11–16: 단면 절단 보조선이 식각 형상을 바꾸거나 정지를 유발했다. https://doi.org/10.3390/mi12050534 | 계측용 개구도 마스크 입력에 포함하고 비파괴성/교란 여부를 검증한다. |
| 공정 조건을 바꿔 로딩을 약화시키면 다른 품질이 유지되는가? | Yang et al.(2018), IEEE IITC: RF duty, 바이어스, 유량 변경으로 밀도 및 CD 관련 깊이 편차 감소 보고. https://doi.org/10.1109/IITC.2018.8430443 | 계수 하나의 튜닝이 아니라 별도 운전 창으로 검증한다. |

이 자료들은 물질수지나 전달 제한 자체를 부정하지 않는다. 부정하는 것은 그러한 메커니즘 하나가 항상 지배적이며 양의 고정 계수 하나로 모든 장비·패턴을 예측할 수 있다는 과잉 일반화다. 위 결과 중 null은 차이가 검출되지 않았다는 뜻이지 정확히 0임을 증명한 것이 아니다. 반대 방향의 결과도 해당 재료·장비·조건의 관측이지 다른 재료에 그대로 전이되는 법칙이 아니다.

### 0.1 조사 범위, 증거 등급, 가정

대상 물질·장비가 특정되지 않았으므로 기존 일반 보고서와 비교 가능한 Si RIE/DRIE를 주된 반례로 삼고, 실제 전공정에서 중요한 SiO2 및 poly-Si 식각은 별도 사례로 사용한다. 전공정 DUV 이후 나노 구조의 정량 예측에 MEMS Si DRIE 수치를 전용하는 것은 금지한다. 내부 프로젝트 설명상 공통 엔진은 균일 표면 반응 및 일정 단면 확산-흡착을 실행할 수 있으나 독립 실험 정확도 인정이 아직 없다는 점을 고려하여, 아래 판정은 구현 승인과 물리 정확도 승인을 구별한다.

- **확립(관측/수학)**: 원 출처에서 실제 측정했거나 가정이 명시된 수학적 결과. 다른 공정으로의 일반화는 포함하지 않는다.
- **일반 관행**: 기록, 교정, 반복, 분리 검증에 관한 계측·검증 원칙.
- **조건부/논쟁**: 기구 해석, 계수의 이식 가능성, 원인과 상관의 구별.
- **제안/유도**: 이 보고서가 만드는 검증 계약, 수학적 반증, 모형 후보. 출판된 계수나 실험 결과가 아니다.
- **not found**: 이번 검색과 열람에서 해당 증거를 얻지 못했다. 문헌 자체가 존재하지 않는다는 주장이 아니다.

검색어: inverse microloading, reverse RIE lag, no microloading, independent pattern density, chamber seasoning, first wafer effect, etch depth validation, modified Coburn Winters, cross-section metrology artifacts, fluorocarbon etch stop, pitch walking. 원 논문·기관 원고와 학위논문 중심. 일부 출판사 원문은 403/429, 일부 PDF 그림 화면은 cache miss였다. 공개 텍스트·표와 그림 캡션을 확인한 경우에는 그 범위로만 주장하고, 그림을 직접 판독하지 못한 점은 표시했다. 전체 문헌의 체계적 메타분석 또는 모든 부정적 결과의 전수조사는 아니다.

---

## 1. (a) 공정 경계와 계측: 입력이 같다는 주장이 먼저 실패할 수 있다

### 1.1 모델 경계를 너무 좁게 자르면 나타나는 반증

독립 공정 모듈의 시작/종료를 RF on/off로만 정하면, 이전 웨이퍼와 벽 상태, 마스크 개구 실패, 식각 전 잔류층, 플라즈마 점화·안정화 시간을 놓친다. 이는 단순 데이터 관리 문제가 아니라 서로 다른 실제 입력을 같은 입력으로 취급하는 문제다.

**챔버 벽의 반례.** Kim, T. W.; Aydil, E. S. (2003), Effects of chamber wall conditions on Cl concentration and Si etch rate uniformity in plasma etching reactors, Journal of the Electrochemical Society 150(7). 연구진은 이온 플럭스와 식각률 분포를 측정하고 모델링했다. 벽의 silicon oxychloride 막 형성에 따라 Cl 농도 및 공간 평균률이 변했고, clean wall에서 중심이 빠르던 분포가 coated wall에서 가장자리가 빠른 분포로 바뀌었다. 연구진의 해석은 벽과 웨이퍼에서의 Cl 재결합 경쟁이다. 이는 특정 Cl/poly-Si 실험이며 SF6 레시피의 변화량을 제공하지 않는다. 원 출처(기관 초록): https://experts.umn.edu/en/publications/effects-of-chamber-wall-conditions-on-cl-concentration-and-si-etc/ ; https://doi.org/10.1149/1.1578481

Klimecky, P. I.; Grizzle, J. W.; Terry, F. L. Jr. (2003), Journal of Vacuum Science & Technology A 21(3), 706, 원문 첫 페이지 및 본문: Lam 9400의 Cl2 poly-Si 식각에서 벽 불소화 후 전자밀도가 명목값보다 약 39% 감소하고 60 s 식각 중 일부 회복했다. 실시간 플라즈마 밀도 피드백은 first-wafer effect를 약 3분의 1로 낮추고, 기존 제조 관행 대비 run-to-run 깊이 편차를 추가로 33% 낮췄다고 보고했다. 같은 논문에서 산화막 하드마스크의 패턴 식각 CD/형상에는 관측 가능한 변화가 없었다. 깊이 개선이 항상 CD 개선을 의미하지 않는 null 결과이기도 하다. 39%는 깊이 감소량이 아니라 전자밀도의 변화량이다. 원문(첫 페이지 실제 화면 확인): https://web.eecs.umich.edu/~fredty/My%20Papers/Process%20Control%20and%20Etch/JVST_May_June_2003_Cl2_Etching.pdf ; https://doi.org/10.1116/1.1569921

**제안 경계**: 입력 wafer, 가스/RF/압력, 챔버 상태, 척/웨이퍼 열 상태, 마스크 및 표면 상태를 포함하고, 출력은 목표 재료 깊이 + 잔막 + 마스크·보호막 상태 + 유효성 플래그로 한다. 이전 wafer의 벽 상태는 장비 상태 소유자가 유지하고 다음 wafer 이벤트에 넘긴다. 아직 벽 상태를 측정하지 못했다면 해당 모듈은 wall-conditioned regime에서만 유효하다고 명시한다. 위 두 연구가 직접적인 근거다.

### 1.2 계측의 함정과 반드시 필요한 추가 기록

| 입력/출력 | 계측 및 단위·분모 | 실패 가능성 및 판정 근거 |
|---|---|---|
| 공급 유량 Q_s(t) | 기체별 MFC actual readback, sccm(기기 정의의 표준 cm³/min); 기준 T,p, 교정 정보 및 시간축 | 혼합 가스 합계, setpoint 및 실제 유량은 다른 입력이다. 유량 자체는 바닥 라디칼 플럭스가 아니다. https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://doi.org/10.1116/1.1569921 |
| 압력 p(t) | 실제 공정 압력 Pa 또는 mTorr, APC/밸브 및 펌프 상태; 점화 압력과 정상 압력 분리 | 같은 설정 압력도 유량 변경 후 유지되지 않을 수 있다. Sainiemi(2006) Table 10의 압력 상승 사례. https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content |
| RF | ICP/TCP source와 platen/CCP bias의 전력(W), forward/reflected, 기준면, 주파수 및 duty, DC bias(V), 정합 상태 | source W, bias W, 이온 에너지(eV) 및 플럭스는 같은 변수가 아니다. Yang et al. 및 Shi et al.의 조작 변수 구별. https://doi.org/10.1109/IITC.2018.8430443 ; https://doi.org/10.3390/mi11090864 |
| 개구율 | f_i=A_open,i/A_region,i, F=ΣA_open/ΣA_region; 0–1 무차원. 마스크 설계와 현상 후 CD 및 실제 노출 재료 지도 저장 | 동일 f라도 개구 형태, 크기, 주변 배치, 교차부, 마스크 재료가 다르면 다르게 식각될 수 있다. https://doi.org/10.3390/mi12050534 ; https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf |
| 기판/벽 상태 | 척 T[K], backside He 압력 및 유량, wafer 열 접촉, PM/clean 시각, 직전 처리 이력, seasoning 모니터 및 plasma diagnostics | 설정 T는 wafer 실측 T가 아니며, 가스/RF가 같아도 상태가 바뀐다. https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1569921 |
| 시간 | t_wall [s], 각 phase 시간, RF on time, 실제 목표재료 식각 시간 t_Si [s] 별도 | 보호막 제거·잔류층 개방 및 전환 동안 nominal etch 시간이 증가해도 목표재료 깊이는 증가하지 않을 수 있다. Gilgunn §4.4.2 Fig. 4.16; Sainiemi Fig. 27. https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf ; https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content |
| 깊이 및 폭 | 초기 기준면–목표 재료 바닥 깊이 h [nm 또는 μm], 실제 개구폭 w [동일 길이 단위], 형상 및 잔막 | 식각된 보조 절단선 자체가 형상을 바꿀 수 있고 높은 AR에서 광학적으로 바닥 측정 불가할 수 있다. https://doi.org/10.3390/mi12050534 ; https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf |

위 계측 항목은 이 보고서의 추가 계약이다. 개별 계측기의 실시간 로그, 교정 성적서, covariance를 제공하는 동일 웨이퍼의 공개 데이터: **not found**.

표준 체적 유량의 환산(정의 및 이상기체 근사, 기존 일반 보고서의 변수와 호환):

$$
\dot n_s=\frac{p_{\rm std}}{R_gT_{\rm std}}\frac{10^{-6}}{60} Q_s,\qquad
\dot N_s=N_A\dot n_s.
$$

여기서 Q_s [sccm], p_std [Pa], T_std [K], R_g [J mol⁻¹ K⁻¹], N_A [입자/mol], dot n_s [mol/s], dot N_s [분자/s]. 반응종 생성률 G_F [F 원자/s]는 해리, 재결합, 공급 기체종을 반영해야 하며 dot N_s와 같지 않다. 실제 MFC 표준 상태를 사용한다. 유량 표준 출처: https://www.nist.gov/pml/sensor-science/fluid-metrology/research-updates-gas-flow-semiconductor-manufacturing

RF net power P_net=P_forward−P_reflected [W]는 같은 기준면에서 계산하고, 흡수 전력으로 부르려면 별도의 손실 모델/교정이 필요하다. 실제 바이어스 및 플럭스에 관한 독립 반증 실험은 Gilgunn Fig. 4.17–18 및 Klimecky et al.에 있다. https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf ; https://doi.org/10.1116/1.1569921

### 1.3 계측용 레이아웃이 참값을 바꾸는 사례

D. A. Baklykov, M. Andronic, O. S. Sorokina, S. S. Avdeev, K. A. Buzaverov, I. A. Ryzhikov, I. A. Rodionov (2021), Self-Controlled Cleaving Method for Silicon DRIE Process Cross-Section Characterization, Micromachines 12(5), 534. Bosch 식각에서 폭 2–50 μm, AR>10의 dense/isolated target 구조와 5–100 μm의 보조 절단선을 실험했다. 교차형 보조선은 교차점의 Si build-up, 좁아짐 및 경우에 따라 식각 정지를 일으켰다. S=100 μm인 교차선과 W<20 μm인 목표 구조에서 정지 사례가 있었다. 비접촉식 점선 보조구조를 대조군으로 두었다. Fig. 11은 보조선별 식각률, Fig. 12–16은 단면 형상 및 결함 비교. 공개 논문 및 그림 위치: https://www.mdpi.com/2072-666X/12/5/534 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8151951/ ; https://doi.org/10.3390/mi12050534

이 결과는 측정기의 스케일 오차와 다른 **측정 설계로 인한 물리적 교란**이다. 모델이 원래의 무교차 구조를 정확히 예측해도 교차 구조의 SEM을 참값으로 사용하면 틀렸다고 판정될 수 있다. 반대로 그 교차 구조에 피팅한 모델을 원래 구조에 쓰면 결과를 잘못 보정하게 된다. 따라서 측정 준비용 식각 패턴과 제품 패턴을 구분하고, 원래 구조와 같은 경계에 있는 witness structure인지 확인한다. 원 논문의 SEM traceable 절대 깊이 불확도 및 개별 측정치 원시 배열: **not found**.

---

## 2. (b) 반증을 위한 방정식: 표준 축약식의 필연적 예측을 드러내기

### 2.1 정상 로딩 모델이 반드시 예측하는 것

일반 보고서의 Mogab 및 Coburn–Winters 계열을 아래처럼 가장 단순한 고갈 모델 M_D로 대표한다. 이는 원 논문 방정식 전체를 재현한 것이 아닌 비판용 수학적 대조군이다. 근거 문헌: C. J. Mogab(1977), J. Electrochem. Soc. 124, 1262–1268, https://doi.org/10.1149/1.2133542 ; J. W. Coburn, H. F. Winters(1989), Appl. Phys. Lett. 55, 2730–2732, https://doi.org/10.1063/1.101937 ; I. W. Rangelow(2003), J. Vac. Sci. Technol. A 21, 1550–1562, https://doi.org/10.1116/1.1580488 .

$$
\frac{dc}{dt}=\frac{G}{V}-\left(\frac1{\tau_w}+\frac{k_s A_{\rm act}}{V}\right)c,
\quad R_D(f,a)=\frac{R_*}{1+B f}\,T(a),\quad \dot h=R_D.
$$

- c: 유효 중성 반응종 수밀도 [입자/m³]; G [입자/s]; V [m³]; τ_w [s]는 펌핑·벽 손실을 합친 유효 수명; k_s [m/s]; A_act [m²] 실제 활성 소비면적.
- R_* [m/s]는 정해진 레시피의 무부하·저 AR 외삽 식각률; B≥0은 개구율 f [무차원]에 대한 유효 로딩 계수. local f를 쓰는 경우 전체 F, 위치 및 다른 조건을 통제한다.
- a=h/w [무차원], h와 w [m], T(a) [무차원]는 전달률/전달 제약 함수로 0≤T≤1, T(0)=1, T'(a)≤0을 가정한다.

고정 a에서 도함수:

$$
\frac{\partial R_D}{\partial f}=-\frac{R_*BT(a)}{(1+Bf)^2}\le0,\qquad
\frac{\partial R_D}{\partial a}=\frac{R_*T'(a)}{1+Bf}\le0.
$$

이 식은 정상 로딩 가정을 만족시킨 결과이지 자연의 보편적 부등식은 아니다. 동일한 초기 깊이, 폭, 입력 이력에서 f_A<f_B이고 각 h에 대한 동일한 T를 사용하면, 두 스칼라 ODE 궤적이 처음 만나는 순간 B 영역의 기울기가 A보다 크지 않다. 따라서 비교 원리로 h_A(t)≥h_B(t)가 유지된다(유일해·연속 계수, 레시피와 활성 면적 고정 가정). 반대 방향의 명확한 측정이 나오면 B를 더 큰 양수로 바꾸거나 시간 간격을 줄여도 구조적으로 고칠 수 없다. B=0일 때만 밀도 무감도이다.

또한 R_D는 f=0인 가상의 모니터 식각률 외삽을 의미할 수 있지만, 실제 활성 면적이 전혀 없으면 깊이 관측 대상이 없으므로 0% 전체 영역에 임의 깊이를 생성하지 않는다. 0% 배경에 별도의 모니터가 있는 경우와 구별한다.

### 2.2 정상 ARDE의 숨은 전제와 거짓 확장

Coburn–Winters형 normalized rate의 대표식:

$$
T_{\rm CW}(a)=\frac{K(a)}{K(a)+S[1-K(a)]},
\qquad 0<K\le1,\quad 0\le S\le1.
$$

K는 해당 형상에서 중성 입자의 분자류 전달 확률, S는 그 모델 정의의 표면 반응 확률(무차원), T_CW는 동일 레시피의 초기율 대비 상대율이다. S>0이면 K 감소에 따라 T_CW 감소. K가 양수인 모든 유한 a에 대해 T_CW>0이므로, 다른 항이 없다면 모델 자체는 유한 AR에서 완전 정지를 만들지 못한다. finite target-layer endpoint를 clamp하는 수치 처리와 수송/보호막에 의한 식각 정지를 혼동하지 않는다.

Rangelow의 문헌과 Gilgunn §4.1.1이 제시하는 적용 조건에는 중성 표면 반응 지배, 이온 플럭스의 AR 효과가 비지배적, 측벽 소비가 무시 가능, 측벽 반사가 diffuse인 경우가 포함된다. 기하적 전달률을 계산할 수 있다는 사실만으로 이 네 조건이 성립하지 않는다. https://doi.org/10.1116/1.1580488 ; https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf

Shi et al.(2020)은 slit형 grating에 대해 K≈ln(a)/a를 사용했다. 원문 Fig. 3에서는 a>10의 비교에서 차이가 4.4% 미만이라고 보고했다. 이 4.4%는 전달 확률 근사 비교이지 식각 깊이 오차나 측정 불확도가 아니다. 수학적으로 a=1에서 K=0이고 0<a<1에서는 음수이므로 이 근사를 a=0 초기 식각부터 그대로 적용할 수 없다. 동일 식을 hole, 교차부, necking에 무조건 적용하는 근거도 없다. Z. Shi, K. Jefimovs, L. Romano, M. Stampanoni, 2020, Micromachines 11, 864, Eq. (3), Fig. 3: https://doi.org/10.3390/mi11090864 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7570153/

제안: 전달 모델 선택은 h/w만이 아니라 opening shape, 실제 단면의 변화, 충돌 모델의 적합 여부에 의존하게 한다. 분자류 가정 검토용 Kn=λ_mfp/w_eff [무차원], 평균자유행로 λ_mfp [m] 및 대표 개구폭 w_eff [m]를 구분한다. 이 값만으로 반응확률, 이온 각분포, 표면 charging까지 검증되지는 않는다. Rangelow: https://doi.org/10.1116/1.1580488

### 2.3 반대 방향이 가능해지는 최소 모형

V. A. Yunkin et al. (1996), Experimental study and computer simulation of aspect ratio dependent effects observed in silicon reactive ion etching, Microelectronic Engineering 30, 345–348: SF6/C2Cl3F3의 중합 성분을 바꾸면서 정상 및 역 RIE lag를 관측하고, 이온 활성 식각과 보호막 증착이 동시에 작용하는 모델을 비교했다. 원 논문 초록 수준(전문 접근 제한); 상세 숫자 및 저자 전체의 일관된 표기 확인은 not found. https://doi.org/10.1016/0167-9317(95)00260-X

D. Zhang & M. J. Kushner (2001), Investigations of surface reactions during C2F6 plasma etching of SiO2 with equipment and feature scale models, J. Vac. Sci. Technol. A 19, 524–538: SiO2 표면의 fluorocarbon film이 반응종과 활성 에너지 전달을 조절하고, 산소 제거에 필요한 탄소도 제공하는 모델을 제시했다. Fig. 13은 passivating neutral/ion flux ratio를 변화시킨 형상 계산, Fig. 15는 하부 Si에 도달하는 과정의 형상/시간 계산이다. 이를 밀도별 독립 측정으로 취급하지 않는다. https://cpseg.eecs.umich.edu/pub/articles/jvsta_19_524_2001.pdf

Chang, W. S., Yook, Y. G. et al. (2020), A unified semi-global surface reaction model of polymer deposition and SiO2 etching in fluorocarbon plasma, Applied Surface Science 515, 145975: 플라즈마 진단과 사전 설계한 표면 실험으로 계수를 제약하고 증착–식각 전환을 설명하는 모델을 보고했다. 이번에는 출판사 초록만 확인했으며 독립 계수 표·불확도는 not found. https://doi.org/10.1016/j.apsusc.2020.145975

비판용 최소 상태식 M_C(아래는 우리 엔진의 후보이며 위 논문 원식을 그대로 전재한 것이 아님):

$$
\Gamma_{F,b}=\Gamma_{F,0}T_F(a),\quad
\Gamma_{p,b}=\Gamma_{p,0}T_p(a),\quad
\Gamma_{I,b}=\Gamma_{I,0}T_I(a,\theta,E).
$$

$$
\dot z=v_{\rm dep}-v_{\rm clr},\quad
v_{\rm dep}=\Omega_pY_p\Gamma_{p,b},\quad
v_{\rm clr}=\Omega_pY_{\rm clr}(E)\Gamma_{I,b},
\quad z\ge0.
$$

$$
\dot h=R_{\rm chem}(\Gamma_{F,b},T_s)\,g_I(\Gamma_{I,b},E)\,
g_z(z),\quad g_z(z)=e^{-z/z_*}.
$$

| 기호 | 의미·단위 |
|---|---|
| Γ_F, Γ_p, Γ_I | 반응종, 보호막 전구체, 이온 플럭스 [입자 m⁻² s⁻¹]; 0은 입구, b는 바닥 |
| T_F,T_p,T_I | 각 입자종 전달 비율 [무차원]; 하나의 공통 K로 강제하지 않는다 |
| θ,E | 이온 각분포를 표현하는 파라미터 [rad 또는 분포 자체], 에너지 [eV] |
| z,z_* | 바닥 보호막 두께 및 유효 차폐 두께 [m] |
| Ω_p | 보호막 한 구성단위의 유효 체적 [m³/구성단위] |
| Y_p,Y_clr | 입사 입자당 생성/제거되는 보호막 구성단위 [구성단위/입자] |
| R_chem | 보호막이 없는 기준 화학 식각률 [m/s] |
| g_I,g_z | 이온 활성 및 차폐 배율 [무차원]; g_I≥0, 0≤g_z≤1 |

z=0이고 v_clr>v_dep이면 z의 시간 변화는 0으로 제한한다. 원래 목표 재료 깊이는 비감소 상태로 유지하고 별도 보호막 표면 높이는 증착으로 올라갈 수 있게 한다. 완전한 보호막 차단을 주장하려면 별도의 threshold 또는 측정 분해능 이하의 정지 판정이 필요하다. 지수 감쇠는 유한 z에서 0이 아니기 때문이다. SiO2에서는 보호막이 단순 억제만 하는 것이 아니라 반응의 일부일 수 있으므로 위 단조 차폐 항은 반증용이며 모든 산화막에 대한 최종 모델이 아니다. 근거: https://cpseg.eecs.umich.edu/pub/articles/jvsta_19_524_2001.pdf ; https://doi.org/10.1016/j.apsusc.2020.145975

다음 로그 미분은 반대 결론이 성립할 조건을 정량화하는 자체 유도다. 특정 레시피에서 R>0일 때,

$$
\frac{d\ln R}{da}=
\frac{d\ln R_{\rm chem}}{da}+\frac{d\ln g_I}{da}
-\frac1{z_*}\frac{dz}{da}.
$$

전달 제한으로 앞 두 항의 합이 음수라도, 좁고 깊은 형상에서 억제막 공급이 더 급격하게 줄어 dz/da<0이고 양의 마지막 항이 앞선 감소를 능가하면 dR/da>0이 가능하다. 같은 논리로 a 대신 f를 변화시켜 반응종 고갈과 passivation·이온 관련 항의 경쟁을 시험할 수 있다. 이는 역 ARDE가 발생할 수 있는 수학적 충분조건의 예시이지 실제 모든 역 microloading의 원인이 보호막이라는 주장과 다르다.

별개의 반례: Jensen & Hansen(2002), ECS Plasma Processing XIV, 공개 학회 초록 Fig. 2–3은 유량을 변경해 local loading 부호가 바뀐 실험이다. 기존 보고서와 중복이므로 새 수치를 재인용하지 않는다. 저자들의 Si 이온 sputtering 원인 해석은 가설이며, 역효과 자체의 관측과 분리한다. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf

### 2.4 벽 상태·국소 소비 및 단조 커널의 실패

공유 챔버 상태에 대해서는 다음 보존형 축약식을 후보로 둔다(자체 유도):

$$
V_i\dot c_i=G_i-L_i(s_w)c_i-A_i^{\rm act}k_i c_i
+\sum_j C_{ij}(c_j-c_i),\quad C_{ij}=C_{ji}\ge0.
$$

V_i [m³]는 공간 셀 유효 기체 부피, G_i [입자/s], L_i [m³/s]는 벽/배출 유효 손실 컨덕턴스, A_i^act [m²], k_i [m/s], C_ij [m³/s]는 셀 간 교환, c_i [입자/m³], s_w [무차원 또는 실측 막 두께]는 장비 상태. 셀 간 항을 모든 셀에 합하면 0이므로 내부 교환에 의한 인위적인 생성·손실이 없다. 서로 다른 기체종에는 같은 수지의 종별 버전을 사용한다.

벽 상태가 불명이라면 L_i를 무조건 상수로 고정해 농도 예측에 정확도 인증을 주는 것이 아니라, 상태별 교정 또는 유효성 보류를 한다. 이유는 Kim & Aydil 및 Klimecky et al.의 벽 상태 실험이다. https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1569921

단일 양의 등방 커널로 f_eff를 계산하는 것은 빠르지만, 장비의 방위각/중심 경계나 주변 material 종류 및 loading의 비선형성이 있으면 모델 오차가 남는다. Gilgunn의 donut 주변 거리 실험과 복합 패턴에서 그러한 구조적 잔차를 발견했다. 이는 공간 커널 자체를 폐기해야 한다는 주장이 아니라 커널 길이·형태를 보정 조건에 묶어야 한다는 결론이다. https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf

### 2.5 식각 깊이 하나만으로 반응계수를 식별할 수 없는 이유

M_D의 정상 수지를 단순화하면,

$$
c_\infty=\frac{G\tau_w/V}{1+k_s\tau_w A/V},\quad
R=\chi c_\infty.
$$

깊이 또는 정상 R(A)만 관측하면 식별 가능한 것은 조합

$$
R_*=\chi G\tau_w/V,\quad B_A=k_s\tau_w/V
$$

일 수 있다. χ [(m/s)/(입자/m³)], B_A [m⁻²], A [m²]. 임의 q>0에 대해 τ_w'=qτ_w, k_s'=k_s/q, G'=G/q로 바꾸고 χ,V를 그대로 두면 R(A)는 동일하다. 즉 무한히 많은 서로 다른 독립 계수가 같은 정상 식각률을 설명한다. 동적 c(t), 독립 벽 손실 또는 공급종 진단 등 추가 관측이 없으면 G,τ_w,k_s 각각을 식별했다고 말할 수 없다. 이는 수학적 구조 식별 불가능성의 예시다.

비슷하게 M_C에서 z를 직접 측정하지 않고 최종 h만 보정하면 Y_p, Y_clr, z_* 등이 서로 보상할 수 있다. 실측 Jacobian J_mk=∂y_m/∂θ_k [관측량 단위/계수 단위]의 rank와 특이값, profile likelihood/독립 관측 검사를 권고한다. 파라미터 스케일을 정규화한 뒤 수치 조건수를 보고한다. 근거가 되는 실험의 진단·계수 보정 접근: https://doi.org/10.1016/j.apsusc.2020.145975 ; https://doi.org/10.1116/1.1569921

---

## 3. (c) 출판 계수와 운전 창: 정량 자료가 있어도 독립성은 별개다

### 3.1 새 수치 근거: 보정 계수의 변동

Shi, Jefimovs, Romano, Stampanoni(2020), Micromachines 11(9), 864, Table 1·2. Oxford PlasmaLab100 ICP, C4F8/SF6, 척 설정 0 °C, grating 단면 SEM 기반. S는 Eq. (5)의 깊이 곡선 적합치, R0는 초기 scallop 5개 높이에서 얻은 식각률이다. 아래 일부 행만 발췌하여 서로 다른 조건의 차이를 보여 준다. 모든 행의 출처: https://doi.org/10.3390/mi11090864 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7570153/

| Recipe | grating pitch (μm) | 압력 (mTorr) | RF etch/dep (W) | ICP etch/dep (W) | R0 (nm/s) | S (무차원 적합값) |
|---|---:|---:|---|---|---:|---:|
| 1 | 1.2 | 15 | 50/50 | 800/800 | 52.4 | 0.0143 |
| 2 | 1.2 | 25 | 50/50 | 800/800 | 65.3 | 0.0315 |
| 3 | 1.2 | 25 | 40/40 | 700/700 | 19.3 | 0.0040 |
| 5 | 3 | 20 | 50/50 | 800/800 | 54.0 | 0.0091 |
| 6 | 3 | 20 | 30/20 | 600/600 | 18.0 | 0.0047 |

해당 논문의 Table 2 전체에 있는 S 범위는 0.0040–0.0315로, 이 두 극값의 비는 7.875(본 보고서 계산). Table 1 R0 범위는 18.0–73.3 nm/s. 이 범위는 추천 공정 범위가 아니라 논문의 레시피별 실험·적합값의 범위다. 같은 1.2 μm pitch, 같은 25 mTorr에서 recipe 2→3의 S와 R0가 함께 변한다. 따라서 RF 영향을 R0에만 적용하고 S는 보편 상수로 고정하는 모델을 시험해야 한다. F 원자 독립 빔 측정 반응확률의 범위로 인용하면 안 된다. SEM calibration uncertainty, S 적합 공분산 및 각 단계 실제 MFC/RF 이력: **not found**.

### 3.2 적합 방법이 달라지면 계수의 뜻도 달라진다

Gilgunn(2010), §4.5 Fig. 4.23–25에서는 동일 데이터에 Dushman 근사를 적합해 S'_D=0.24, Clausing 수치 적분을 적합해 S'_C=0.22를 보고했다. 최대 적합 오차는 모두 ±10%이며 hole과 trench의 오차 방향이 달랐다. (단위 없음, 논문의 primed effective parameter 정의.) 원문: https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf

Shi의 S와 Gilgunn의 S'은 모델 정의와 실험 조건이 달라 동일한 모집단의 범위를 만들지 않는다. 0.004–0.24를 범용 Si 반응계수 범위라고 등록하는 행위는 금지한다. 독립 측정값과 적합계수는 다음처럼 저장한다.

| 항목 | 증거의 타입 | 수치/상태와 조건 | 채택 |
|---|---|---|---|
| S 또는 S' | depth-fit, 모델 정의 의존 | 위 두 연구. 별도 훈련/시험 및 독립 표면 계측 필요 | 레시피/모델별 후보 |
| R0 | 초기 scallop에서 산출 | Shi Table 1, 해당 측정법의 초기 AR 무시 가정 | 초기율 관측치로 등록, 불확도 not found |
| φ_wall, τ_wall | 벽 상태에 따른 유효 계수 | Cl/poly-Si의 벽 상태 영향은 관측되었으나 우리 장비의 수치 not found. https://doi.org/10.1149/1.1578481 | 상태 분리 전 보류 |
| 이온 반응·폴리머 계수 | 별도 표면 진단/beam 시험 필요 | Chang et al.의 방법론 근거, 상세 공개 범위 not found. https://doi.org/10.1016/j.apsusc.2020.145975 | 미식별 |
| 공간 길이/커널 | 밀도 경계·거리 실험으로 적합 | 하나의 범용 길이 not found; Gilgunn §4.4.5, Jensen & Hansen 조건의 차이. https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf ; https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf | 장비 조건부 |
| 실제 오차의 확장 불확도 | 별도 교정 및 반복 | 모든 계수를 독립 계측한 동일 밀도 depth dataset not found | 물리 검증 보류 |

### 3.3 알려진 운전 창과 실패 경계

| 조건/실패 | 관측 및 한계 | 적용 범위에 대한 판정 |
|---|---|---|
| 좁은 slit 및 작은 AR | Shi(2020), ln(a)/a 근사의 비교 근거가 a>10. https://doi.org/10.3390/mi11090864 | a≤10에서는 해당 근사의 검증 근거 부족. a≤1에서 수식 자체의 물리 제약 위반 |
| 고 AR 마스크 수명 | Shi(2020), AR>100은 hardmask 및 duty control 한계로 논의했지 실측 범위를 연장한 것이 아니다. https://doi.org/10.3390/mi11090864 | projected depth를 관측값으로 저장 금지 |
| 식각/증착 전환 | Si의 reverse RIE lag 및 oxide의 polymer-controlled etch. https://doi.org/10.1016/0167-9317(95)00260-X ; https://doi.org/10.1016/j.apsusc.2020.145975 | 정상 감소식 단독 부적합 |
| wall conditioning 변경 | Cl/poly-Si에서 분포 및 first-wafer 효과 변화. https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1569921 | clean/post-clean/seasoned 상태를 교차 적용하지 않음 |
| 개구 교차부 | Baklykov(2021) Fig.12–16의 metrology-induced build-up. https://doi.org/10.3390/mi12050534 | 일정 단면 1D 모델에서 제외 또는 별도 형상 모델 |
| 압력 제어 포화 | Sainiemi(2006), Table 10: nominal 10 mTorr 목표에 대해 유량 증가시 실제 13.8–17.4 mTorr, 식각률 및 측벽 형상 변화. https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content | setpoint만 사용하는 모델은 실측 운전 창을 벗어남 |
| 나노 패턴과 CD/pitch walking | Y. M. Yang, S. W. Lim, J. Hong, M. Park, Y. Yang, W. K. Cho, C. Adams, M. Aminpur, C. H. Maeng(2018), IEEE IITC 79–81: 조건 조작으로 CD 관련 깊이 편차 50%, dense-isolated 차이 75% 감소 보고(초록). https://doi.org/10.1109/IITC.2018.8430443 ; https://ieeexplore.ieee.org/abstract/document/8430443 | 현행 레시피 감도와 새 레시피 감도 분리. 절대 깊이·불확도 및 원 그래프 not found |

보편적 최소/최대 유량, RF, 압력, AR을 하나의 사각형 허용 영역으로 명시하는 검증 논문: **not found**. 파라미터 각 범위의 최소–최대값을 조합한 모든 모서리에서 모델이 유효하다는 근거도 not found. 조건을 한꺼번에 바꾼 실험은 기구별 인과 추정을 독립적으로 제공하지 않는다.

---

## 4. (d) 반증용 공개 데이터: 무엇을 진짜 관측값이라고 할 수 있는가

### 4.1 D-C1 — 복합 밀도에서 중간 구간 null, 그리고 후속 실험 실패

Peter J. Gilgunn (2010), SOI-CMOS-MEMS Electrothermal Micromirror Arrays, Carnegie Mellon University, Ph.D. dissertation, Chapter 4, pp. 148–150, Fig. 4.26–27. 공개 원문: https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf

- 실험: 배경을 0%, 33%, 66%, 100%의 네 quadrant로 조성하고, 각 quadrant에 폭 10–1000 μm의 trench 모니터를 두었다(길이/폭=10, 배경 pitch=10 μm). 배경 0%는 모니터 부재를 뜻하지 않는다.
- 3개 wafer, 명목 60 min, 동일 Bosch 계열 조건, 단면 SEM 깊이. Fig. 4.27에 측정점과 모델 곡선을 함께 제시.
- 양 끝 밀도 간 깊이 차이의 크기는 예측 4.3 μm, 측정 5.2 μm. 그러나 저자는 0/33/66% 사이에서 유의한 깊이 차이를 확인하지 못했다.
- pitch 100 μm의 후속 시험에서 중간 밀도 분리가 나타났지만 장비 식각률이 기존보다 20% 낮아져 비교의 타당성이 불확실했다.

숫자는 원문 서술에 있는 값이며 전체 깊이점의 원시 좌표, wafer별 분산, p-value, Fig. 4.27의 SEM 확장 불확도는 **not found**. §4.4.1에서 AR>6이면 해당 white-light interferometer가 signal loss로 측정할 수 없다고 명시한다. §4.4.3의 interferometer 깊이 accuracy ±0.1 μm 및 광학 수평 undercut accuracy ±0.25 μm는 별도 시험의 값이므로 Fig. 4.27 SEM에 전용하지 않는다. 원문 텍스트·그림 캡션/도식 정보 확인, PDF 페이지 screenshot 요청은 cache miss; 그래프의 개별 점을 디지타이즈했다고 주장하지 않는다.

**비판 판정:** 전체 밀도 극값의 차이를 잘 맞춰도 중간 구간의 예측 분해능이 검증된 것은 아니다. 후속 pitch 변경 시험은 그 가설의 확증으로 사용할 수 없고 별도 장비 drift 요인을 통제해야 한다. 이 사례는 모델의 일부 성공과 null/교란을 동시에 보고한 연구이지 독립 연구진의 정식 재현 실패 연구는 아니다.

### 4.2 D-C2 — 정확한 수치표가 있어도 반례와 교란이 남는다

Lauri Sainiemi (2006), Deep Reactive Ion Etching for Microfluidic Structures, Helsinki University of Technology, M.Sc. thesis, Chapter 5, Table 3 (p. 38 부근), Fig. 30, Table 5, Fig. 31; baseline Table 1과 Table 9. 원문 URL: https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content

전체 wafer 노출률을 다르게 하되 동일 기본 마스크에 추가 차광 마스크를 사용한 실험. 명목 조건: SF6 40 sccm, O2 6 sccm, ICP/CCP 500/3 W, 10 mTorr 공정 압력, -110 °C, 7 min. backside He는 장비 문제로 명목과 달랐으며 개별 wafer actual 이력은 not found. 아래는 Table 3의 strip 후 평균 깊이이며 원시 반복값이 아니다.

| 전체 loading (%) | 중심 h (μm) | 가장자리 h (μm) | 중심−가장자리 (μm, 본 계산) |
|---:|---:|---:|---:|
| 2 | 17.9 | 17.7 | +0.2 |
| 11 | 15.6 | 15.1 | +0.5 |
| 32 | 12.3 | 12.4 | -0.1 |
| 50 | 11.1 | 11.5 | -0.4 |

출처: 위 논문 Table 3, 평균은 3회 측정, 50%의 데이터는 선행 실험 Table 2에서 가져왔다. 추가 차광 때문에 일부 미세 개구의 노광이 불완전했고 PR crack도 관측됐다. 따라서 실제 open fraction의 정확성 및 독립 반복 wafer가 확보된 정밀한 인과 실험은 아니다. 계측기 확장 불확도와 원시 반복값 **not found**. 차이의 부호는 표의 숫자에서 계산한 것이며 통계적으로 확정된 공간 반전이라고 주장하지 않는다.

이 숫자에서 중요한 것은 평균 깊이가 단조 감소해도 wafer의 공간 보정 계수가 loading과 독립적이지 않을 수 있다는 점이다. 식각률을 전체 loading 함수와 위치 고정 배율의 곱으로 쓰면 h_center/h_edge의 순서는 고정되는데, Table 3의 관측 숫자는 그 가정을 의심하게 한다. Kim & Aydil의 별도 벽 상태 실험도 공간 분포 불변성에 대한 반례다. https://doi.org/10.1149/1.1578481

동일 논문 Table 5의 local contrast (wafer nominal loading 50%, trench chip 25%, pillar chip 75%)를 다시 정리한다.

| 시간 (min) | 위치 | trench h (μm) | pillar h (μm) | trench−pillar (μm, 본 계산) |
|---:|---|---:|---:|---:|
| 2 | 중심 | 3.12 | 3.01 | 0.11 |
| 2 | 가장자리 | 3.18 | 2.97 | 0.21 |
| 7 | 중심 | 11.1 | 10.6 | 0.50 |
| 7 | 가장자리 | 11.5 | 11.0 | 0.50 |

이 비교는 밀도와 trench/pillar 기하가 함께 달라져 밀도 단독 계수의 독립 추정 자료가 아니다. Table 5 캡션의 퍼센트보다 원 깊이 숫자와 자체 명시 분모를 우선한다. 저자는 Fig. 31의 배열 내 trenches에서는 microloading 차이를 보지 못했다고 보고한다. 동시에 profile loading도 관측하지 못했다(§5). 이 null은 계측능력을 고려해 판정 보류한다. 원본 그림 화면 접근 실패, 본문 및 표 텍스트 확인. 출처: 동일 학위논문 URL.

### 4.3 D-C3 — 독립 측정에 관한 직접 반례: 단면 SEM의 형상 교란

Baklykov et al.(2021) Figs. 7–8은 test topology, Figs. 9–11은 etch rate/profile 비교, Figs. 12–16은 교차선별 결함 위치를 제공한다. Dense 및 isolated의 폭을 비교할 수 있지만 독립적으로 변화한 local open-area fraction의 수치 맵은 **not found**. 원 데이터는 공개 그림이며 원시 depth CSV, 각 structure 좌표와 확대 불확도는 not found. 참고 링크: https://doi.org/10.3390/mi12050534 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8151951/

이 자료는 모델의 계수 식별용이 아니라 측정 절차를 실패시킬 수 있는 반증 자료로 등록한다. 교차 패턴을 입력에 포함시키지 않고 비교하면 불공정한 검증이 된다.

### 4.4 D-C4 — 동일 형상, 레시피 변경과 계수 변동

Shi et al.(2020), Tables 1–2와 Fig. 4의 시간–깊이 측정점, Fig. 5의 적합 순간율. Fig. 4의 점은 측정값이며 Fig. 5의 곡선은 모델 산출값이다. Fig. 5의 normalized R/R0를 독립 측정 곡선으로 다시 사용하면 데이터 누출이다. Grating pitch는 형상 변수이므로 동일 개구폭에서 독립 변화한 density 데이터라고 표기하지 않는다. 원시 점 배열 및 instrument uncertainty not found. https://doi.org/10.3390/mi11090864

### 4.5 데이터의 등급과 파일 등록

| 증거 ID | 직접 depth 자료 | density 독립성 | 계측 불확도 | 사용 목적 |
|---|---|---|---|---|
| C1 Gilgunn Fig. 4.27 | 실제 점 + 모델 곡선 | 배경 밀도를 바꾸며 monitor 폭군 반복; 전체 layout 파일 not found | 해당 SEM U not found | 중간 밀도 null, 비선형성 반증 |
| C2 Sainiemi Table 3/5 | 공개 평균 수치표 | Table 3 전체 loading 조작; Table 5는 기하 교란 | U, 반복 원시값 not found | 위치×loading 상호작용 의심, 계산 검산 |
| C3 Baklykov Figs. 11–16 | 공개 형상 및 상대 식각률 | density 수치 맵 not found | U not found | 관측 절차 반증 |
| C4 Shi Fig.4 / Tables1–2 | 실제 시간–깊이 점/적합치 | 밀도 독립 조작 자료 아님 | U not found | 계수 전이 및 AR 근사 반증 |
| C5 Klimecky(2003) | 공개 시간응답/공정 결과 | 독립 밀도 프로파일 자료 아님 | density별 depth U not found | 장비 history 교란 |

출처 순서: https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf ; https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content ; https://doi.org/10.3390/mi12050534 ; https://doi.org/10.3390/mi11090864 ; https://doi.org/10.1116/1.1569921 .

완전한 원시 좌표 데이터와 독립 측정한 계수, 시간별 실제 RF·MFC·압력, 동일 구조 밀도 변화, 계측기 교정 불확도 및 사전등록 held-out 결과까지 동시에 갖춘 공개 묶음: **not found**. 정식 독립 연구팀이 동일 mask/tool/recipe로 반증 실험을 재현한 논문, 철회·정정된 특정 표준 로딩 모델 논문도 **not found**. 따라서 위 결과를 formal replication failure라고 부르지 않고, 조건부 기구 반례·null·후속 실험 교란·계측 실패로 각각 분류한다.

---

## 5. (e) 보류 검증: 모델이 실패할 기회를 만드는 시험 계약

### 5.1 공개 수치표로 하는 후향적 반증 계산(독립 holdout 아님)

D-C2의 Table 3 중심 깊이 중 f=0.02,0.11 두 숫자로 h(f)=h*/(1+Bf)를 적합한다. 두 데이터만으로 적합이 가능한 축약식이며 반응물리 계수 독립 측정이 아니다. 1/h=a0+a1f [μm⁻¹]으로 변환하면,

$$
a_1=\frac{1/15.6-1/17.9}{0.11-0.02}\approx0.09152\ {\rm \mu m^{-1}},
\quad a_0\approx0.05404\ {\rm \mu m^{-1}},
$$

$$
h_*=1/a_0\approx18.51\ {\rm \mu m},\qquad B=a_1/a_0\approx1.69.
$$

32%와 50%의 예측은 각각 약 12.00 μm, 10.02 μm이다. 원문 관측 12.3 μm, 11.1 μm와의 signed error(예측−관측)는 약 -0.30 μm, -1.08 μm. 이 수치는 Table 3에서 본 보고서가 계산한 값이며 사전 봉인한 결과가 아니다. 특히 50% 자료는 다른 실험에서 온 것이다. 미리 관측을 보았고 uncertainty도 없으므로 pass/fail의 독립 정확도 인증에 쓰지 않는다. 다만 평균 단조 적합의 성공만으로 local density나 중심/가장자리 순위 예측의 정당성이 생기지 않음을 확인하는 소프트웨어 회귀 예시로 사용할 수 있다. 원자료: https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content

### 5.2 진짜 미열람 시험 H-CRIT-01 — 유량×밀도×위치 교차 검증

목적: 표준 M_D, density 무감도 M_N, 보호막/벽 상태를 포함한 후보 M_C를 구분한다. 다음은 **신규 실험 설계 제안**이며 실행되지 않았고 실제 장비의 안전·운전 승인 또는 문헌 합격 규격이 아니다. 명목값은 공개 근거의 출발점이며 장비 담당자의 승인 및 사전 교정 없이 실행하지 않는다.

| 항목 | 사전 고정 제안 |
|---|---|
| 적용 대상 | Si SF6/O2 연속 RIE/cryogenic 계열에 한정; 다른 장비/재료에 복제 시 별도 보정 |
| 기준 조건 | Sainiemi Table 1 기반 후보: SF6/O2=40/6 sccm, ICP/CCP=500/3 W, 공정 10 mTorr, 척 -110 °C. 시간 120 s 및 420 s 두 별도 wafer군. 실제 He 및 pressure/RF 등을 기록. |
| 대안 조건 | 유량 변화에 대한 독립 스트레스. 예를 들어 SF6=70 sccm, O2=6 sccm의 명목 후보(Sainiemi Table 9에 해당하는 변화). 압력 제어 가능 영역 및 형상 적합성은 별도 사전 파일럿으로 확인. 두 조건은 장비 운전 허가 범위 내에서만 사용하며 실제 pressure history를 입력한다. |
| 레이아웃 | 제안: 배경 local f=0.05,0.25,0.50,0.75; 같은 모니터 trench 폭 w=20 μm와 같은 초기 깊이 h0를 유지. 배경의 dummy opening 간격/분포로 f만 변경. 각 배경 f와 모니터 포함 실측 f를 따로 기록. 비교 폭 w=10,40 μm도 동일 배경에 두어 AR와 밀도 분리. |
| 공간/전역 통제 | 모든 wafer의 전체 F가 일치하도록 보상 dummy를 둔다. 중심/가장자리 위치를 바꾼 두 마스크 배치 또는 회전 배치를 별도 wafer에 배정. 같은 f의 큰/작은 patch를 추가하여 공간 커널 의존성 확인. 분할 맵, 경계 길이, 실제 CD를 저장한다. |
| 장비 상태 | 사전 표준 clean 및 conditioning 이력, 다음 wafer의 상태를 센서 또는 witness로 확인. clean 직후와 안정 상태를 별도 block으로 하고 run 순서를 무작위 배정. warm-up 이력 및 PM ID 저장. |
| 시간 이력 | 각 run 시작 전 t<0에 펌프다운, 냉각, 점화, 표면 개방 이력 기록. t=0은 RF/recipe 시작으로 통일. t∈[0,120] 또는 [0,420] s 동안 gas readback, pressure, source/bias forward/reflected 및 duty, DC bias, 척/He 기록. 단계가 바뀌면 시각을 기록한다. 명목 수치 사이의 실제 입력은 실행 전 임의로 만들어 채우지 않는다. |
| 계수 보정 | 별도 훈련 wafer로 초기율, 조건별 반응종/이온 진단, 벽 상태, 보호막 두께 등을 확보. 파라미터와 공분산, 코드, geometry map, 시간 적분 알고리즘을 버전/해시로 봉인한다. |
| 보류 조건 | 420 s, local f=0.25/0.50의 중간 밀도 대비 및 위치 교환 wafer를 전부 보류. 별도 유량 조건의 보류 wafer 전체, 서로 다른 배경 patch 크기도 따로 봉인. 훈련 wafer 또는 파일럿의 입력 이력만 사용해 운전 창을 정한다. |
| 반복 | 사전 설계 제안: 조건별 최소 3 독립 wafer를 시작점으로 삼되 파일럿 분산 및 목표 contrast의 검출력에 맞춰 검증 이전에 n을 확대. 동일 wafer 여러 위치는 독립 wafer 수로 세지 않는다. |
| 예측 관측량 | 사전 정의 좌표의 h(t_end) [μm], f 간 contrast [μm], 두 폭의 ARDE contrast [μm], center-edge contrast [μm], mask residual 및 profile invalid 여부. |
| 측정 | 충분한 폭의 profiler와 독립 SEM 교차 확인; SEM은 교차 보조선 없는 동일 위치. 반복, calibration ID, blinded image analysis. high AR의 바닥 signal loss를 missing 유형으로 저장. |
| 검증 전 동결 | recipe IDs, actual input 로그 형식, 좌표, measurement uncertainty budget, 허용오차, 유효성 및 탈락 규칙을 봉인. 입력 로그는 모델에 제공하되 target h는 예측 파일 해시 생성 후 공개. |
| 결과 | 예측값/실측값/통과 결과 모두 not found (미실행). |

설계 근거: https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content ; https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf ; https://doi.org/10.1116/1.1569921 ; https://doi.org/10.3390/mi12050534 ; https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf .

대안 유량 70/6에서의 방향을 사전에 단정하지 않는다. 실제 pressure, mask damage, chamber state가 통제되지 않으면 부호 변화가 모델 기구 반전인지 실험 교란인지 판정할 수 없기 때문이다. 이 시험은 유량만 바꿔 역로딩을 반드시 재현한다는 레시피가 아니라 그 가능성을 관측 가능한 형태로 반증하는 계획이다.

### 5.3 H-CRIT-02 — 독립 공정 상태의 재시작 검증

동일 마스크, 동일 가스/RF/시간 명목 이력에서 post-clean 첫 wafer와 seasoned wafer의 실제 깊이·플라즈마 관측량을 비교하는 별도 시험을 수행한다. 장비 상태를 input으로 받는 모델과 무시하는 모델의 frozen prediction을 저장한다. 온도, plasma density, 이전 공정 후 경과 시간의 차이는 실제 입력에 넣는다. 상태를 구별하지 않는 M_D가 동일 h를 예측했는데 관측 contrast가 사전 tolerance와 검증 불확도를 넘어선다면 해당 운전 창에서 M_D를 기각한다. Cl/poly-Si에서 실험 근거가 있으나 우리 장비에서의 크기·부호는 not found. https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1569921

### 5.4 오차 단위, 분모 및 null 판정

N은 사전 지정한 독립 wafer–조건 단위의 평가 수, h_i는 각 단위에 속한 사전 지정 구조 깊이의 대표값 [μm], hhat_i는 예측 [μm]. 독립 wafer가 같은 chamber block에서 상관되면 block-level 통계 또는 계층 모형 사용을 제안한다. 반복 판독·픽셀 수를 N에 넣지 않는다.

$$
e_i=\hat h_i-h_i,\quad
{\rm MAE}=\frac1N\sum_i|e_i|,\quad
{\rm RMSE}=\sqrt{\frac1N\sum_i e_i^2},\quad
{\rm bias}=\frac1N\sum_i e_i.
$$

모두 μm. 가중치가 있다면 목표 사용 목적을 기준으로 사전 고정하며 전체 wafer 평균과 local failure를 따로 보고한다.

동일 폭·시간·조건의 f_H>f_L 대비:

$$
D_f=h(f_H)-h(f_L),\qquad
e_D=\hat D_f-D_f,\quad
b_f=\frac{D_f}{f_H-f_L}.
$$

D_f,e_D [μm], b_f [μm/개구율 1.0]. %p로 표현할 경우 b_f/100 [μm/%p]. D_f>0은 inverse loading, <0은 정상 loading이다. ARDE의 대비는 동일 f에서 D_a=h(w_narrow)−h(w_wide) [μm]. global F와 local f의 대비는 서로 분리한다. 상대 대비가 필요하면 100D_f/h_ref [%], h_ref>0은 사전 지정한 기준 깊이이며, 결과에 따라 분모를 교체하지 않는다.

밀도 변화가 분해능 이하일 때에는 '효과 없음'이 아니라 동등성 한계 δ_equiv [μm]에 대한 판정을 한다. 사전 확정 coverage의 구간 I_D가
- 전부 δ_equiv보다 큰 경우: 실제 역효과;
- 전부 -δ_equiv보다 작은 경우: 실제 정상 효과;
- 전체가 [-δ_equiv,+δ_equiv] 내부인 경우: 해당 용도에서 실질적 동등;
- 나머지: inconclusive.

이는 자체 판정 계약이며 실제 p-value 유무나 효과 크기의 보편 규격이 아니다. 검증 불확도 및 conformity 개념의 권위 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012, https://doi.org/10.59161/JCGM106-2012 ; NIST IR 8298(2020), https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf .

짝차이 표준 불확도:

$$
u^2(D_f)=u_H^2+u_L^2-2\,\mathrm{Cov}(h_H,h_L),
\qquad U_D=k_{\rm cov}\sqrt{u^2(D_f)+u_{\rm pred,D}^2}.
$$

u_H,u_L,u_pred,D [μm], covariance [μm²], coverage factor k_cov [무차원]. 측정과 예측의 불확도가 독립이라는 경우의 식이며 그렇지 않으면 교차 공분산을 포함한다. 공통 스케일 calibration의 영향과 위치별 측정 오차를 구별한다. 반복성, 기기 교정, sample prep, wafer/run 변동을 각각 기록한다. 단면 준비로 물리적 형상이 변한 경우는 단순 Gaussian noise 확대가 아니라 측정 프로토콜 실패 처리한다(Baklykov et al., https://doi.org/10.3390/mi12050534).

### 5.5 결과 공개 전 합격 허용오차를 고르는 순서

1. 다음 공정의 허용 깊이 범위와 밀도 대비 허용오차를 소유자가 정한다. 실제 제품 규격과 공정 오차 예산은 not found. 따라서 본 보고서가 범용 ±1%, ±5%를 설정하지 않는다.
2. 훈련·파일럿의 반복성과 기기 교정, 모델 파라미터 불확도, 이산화 오차로 사전에 U_i,U_D를 산정한다. holdout 오차를 보고 허용치를 확대하지 않는다.
3. δ_h,δ_D,δ_equiv [μm]를 정의한다. 제품 허용차에서 다른 공정의 불확도 및 품질 위험을 고려한 모델 할당량으로 정한다. 허용치보다 uncertainty가 커 판별할 수 없다면 실험/계측을 먼저 개선한다.
4. 사전 제안 pass 기준: 모든 필수 위치의 |e_i|+U_i≤δ_h, 모든 사전 지정 대비의 |e_D|+U_D≤δ_D. 명확한 sign 반증 또는 |e|−U>δ는 fail; 나머지는 inconclusive. 다수 비교의 동시 coverage 또는 multiplicity rule도 동결한다.
5. M_D와 M_N/M_C의 비교에서는 보류 자료에서의 오차 감소, 불확도, 모델 복잡도 및 실제 적용 가능성을 함께 고려한다. 추가 파라미터가 많은 모델의 training RMSE 개선을 모델 채택 증거로 인정하지 않는다.
6. 레시피 외삽, 교란된 metrology, 값 없는 독립 입력, 시뮬레이션 보존식 위반은 별도의 invalid 판정이며 숫자 RMSE를 보고 합격시키지 않는다.

근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf . 위 조건은 프로젝트를 위해 선택한 보수적 검증 계약이며 공식 식각 합격식이 아니다.

### 5.6 이산시간 엔진 내부의 실패 테스트

우리 엔진용 수치 및 상태 테스트(제안, 실제 wafer 검증과 분리). Δt [s]는 물리 시간 내부 적분 간격이며 게임 tick과 같을 필요는 없다.

| ID | 반증 입력 | 기대되는 판정/수학적 불변량 |
|---|---|---|
| C-V01 | f 증가에 대해 반대 방향의 확정된 관측 입력 | 양의 B만 가진 M_D는 구조 실패; 음의 B를 무작정 넣지 않는다. |
| C-V02 | a→0에서 slit K=ln(a)/a 사용 시도 | 정의역 실패; 실제 저 AR geometry 모델로 대체하거나 계산 보류 |
| C-V03 | 보호막 생성률 > 제거율; 목표층 미개방 | 보호막 상태 증가, 실제 목표재료 깊이는 차단 검증. 단순 누적 etch time에 비례해 진행 금지 |
| C-V04 | 챔버 셀 간 교환만 있고 생성·손실 없음 | ΣV_i c_i 일정. 내부 교환 수지 잔차 [입자]가 허용 수치 예산 내 |
| C-V05 | 같은 RF/gas nominal, 다른 wall state | 명목 입력만 같은 두 run을 cache에서 동일한 결과로 처리하지 않음 |
| C-V06 | mask crack/stop layer/교차 구조 포함 | active area 및 geometry 갱신, 검증 밖이면 경고 또는 별도 모델 |
| C-V07 | phase 경계 바로 전 snapshot, restore 후 진행 | h,c,z,wall state 및 phase history 동일; clock 단위 변환 일치 |
| C-V08 | 시간 간격 절반 및 이벤트 경계 정렬 | 깊이 오차 [μm], 반응종 수지 잔차가 사전 수치 tolerance 내 |
| C-V09 | SEM 교차 보조선이 포함된 관측값 | geometry match를 검증하고 불일치 관측값은 invalid. 조용히 모델을 그 값에 피팅하지 않음 |
| C-V10 | 동일 표면에서 순 제거와 증착 혼재 | 목표층 소비와 보호막 증가를 별도 재료 상태로 저장. 음의 Si 제거 또는 깊이 이중 계상 방지 |

이 테스트들은 식 (M_D), (M_C), 공간 수지의 정의에서 도출한 기대 결과와 문헌의 실패 사례를 연결한 것이다. 참고: https://doi.org/10.1116/1.1569921 ; https://doi.org/10.3390/mi11090864 ; https://doi.org/10.3390/mi12050534 ; https://doi.org/10.1016/j.apsusc.2020.145975 .

---

## 6. 증거 해석 및 연구 라이브러리 등록

### 6.1 무엇이 확립되고 무엇은 아닌가

| 분류 | 비판적 판정 | 근거 URL |
|---|---|---|
| 확립(수학) | 양의 고갈 계수/감소 전달률 모델은 고정 조건에서 역효과를 표현하지 못한다. | 본 보고서의 도함수 유도; 기준 문헌 https://doi.org/10.1063/1.101937 |
| 확립(특정 실험) | 벽 상태가 Cl/poly-Si 식각 분포 및 시간 응답을 변경할 수 있다. | https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1569921 |
| 확립(특정 실험) | 교차 보조선이 깊은 Si 식각의 형상/계측을 교란할 수 있다. | https://doi.org/10.3390/mi12050534 |
| 조건부 관측 | 중간 밀도에 대한 유의한 차이 미관측 및 후속 시험 교란. | https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf |
| 일반 관행 | 실제 측정과 적합 결과의 분리, uncertainty budget 및 사전 검증 tolerance. | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
| 조건부/논쟁 | 정상/역 로딩의 우세 반응기구; 보호막의 정확한 역할; 서로 다른 tool에 대한 계수 이식. | https://doi.org/10.1016/0167-9317(95)00260-X ; https://doi.org/10.1016/j.apsusc.2020.145975 ; https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf |
| 미확립 | 우리 장비의 독립 계수, 생산용 universal maximum AR, 사전등록 blind holdout 합격, 완전 공개 density×width raw dataset. | not found |

### 6.2 라이브러리의 모델 상태 및 증거 카드

제안하는 model-status:

- **M-N (null baseline)**: 밀도 무감도, 형상과 레시피는 별도. 실험이 밀도 효과를 판별하지 못하면 단순 baseline과 비교.
- **M-D (depletion)**: 정상 고갈 및 검증된 형상 전달 구간에 한정. 기존 모델의 상태를 '조건부 구현 가능, 물리 검증 대기'로 둔다.
- **M-C (competing mechanisms)**: 반응종별 전달, 이온 및 보호막 상태를 포함한 연구 후보. 독립 측정 없이는 각 계수의 정확도 승인 금지.
- **M-W (wall state)**: 공유 챔버 이력/벽 손실을 추가할 후보. recipe-only 모델이 반복성 실패하는 경우 장비 상태 필요성을 판정.
- **invalid/out-of-domain**: 미확인 chemistry, geometry, 계측 교란, wall state, 부족한 보류 검증. 임의 깊이 또는 보정 수치의 자동 생성을 금지.

각 증거 카드에 source URL, 논문/학위논문/초록 구별, 연도·venue, figure/table locator, 실험 장비 및 공정 조건, density의 분모, width·mask 및 위치, coefficient kind(independent/derived/fitted/assumed), uncertainty type, 측정치/적합치 구분, calibration/held-out split, negative/null/confounded 여부, 적용 창, 반증 ID와 재판정 조건을 저장한다. 파일의 원문을 확보하지 못한 때에는 원본 artifact status=not found, 화면 열람 실패=unverified로 표기한다.

깊이가 실제 다음 공정의 재료 변화에 연결되는 경우, 상류에서 전달되는 값은 예측 깊이 하나가 아니라 h, residual layer, material removed, validity 및 uncertainty이다. 승인되지 않은 모듈의 값을 AMS가 최적 레버의 실제 개선량으로 간주하지 않게 한다. 이는 현재 프로젝트의 상태 저장/공통 물리 아키텍처에 대한 제안이며 출판된 AMS 성능 측정이 아니다.

### 6.3 새 문헌 목록 및 열람 한계

| 저자·연도·학술지/기관 | URL 및 확인 범위 |
|---|---|
| Peter J. Gilgunn, 2010, Carnegie Mellon University Ph.D. dissertation, SOI-CMOS-MEMS Electrothermal Micromirror Arrays | https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf — Chapter 4 공개 텍스트, Fig. 4.23–27 캡션/본문. screenshot cache miss; Appendix C.2 전체 recipe table 및 raw SEM 불확도 not found |
| Lauri Sainiemi, 2006, Helsinki University of Technology M.Sc. thesis, Deep Reactive Ion Etching for Microfluidic Structures | https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content — Tables 1,3,5,9,10 공개 텍스트. screenshot cache miss; 원 반복 배열 not found |
| Tae Won Kim, Eray S. Aydil, 2003, J. Electrochem. Soc. 150(7) | https://doi.org/10.1149/1.1578481 ; https://experts.umn.edu/en/publications/effects-of-chamber-wall-conditions-on-cl-concentration-and-si-etc/ — 기관 초록, 원문 수치표 not found |
| Pete I. Klimecky, J. W. Grizzle, Fred L. Terry Jr., 2003, JVST A 21(3), 706 | https://doi.org/10.1116/1.1569921 ; https://web.eecs.umich.edu/~fredty/My%20Papers/Process%20Control%20and%20Etch/JVST_May_June_2003_Cl2_Etching.pdf — 공개 원문 첫 페이지 화면 및 텍스트 확인 |
| Ivo W. Rangelow, 2003, JVST A 21, 1550–1562 | https://doi.org/10.1116/1.1580488 — 서지 및 초록, 적용 조건은 Gilgunn §4.1.1에서 교차 확인 |
| Zhitian Shi, Konstantins Jefimovs, Lucia Romano, Marco Stampanoni, 2020, Micromachines 11(9), 864 | https://doi.org/10.3390/mi11090864 ; https://www.mdpi.com/2072-666X/11/9/864 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7570153/ — 공개 초록/본문 검색, Eq.3, Tables 1–2, figure captions |
| Dmitry A. Baklykov et al., 2021, Micromachines 12(5), 534 | https://doi.org/10.3390/mi12050534 ; https://www.mdpi.com/2072-666X/12/5/534 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8151951/ — 공개 원문 검색 및 그림 설명, 직접 페이지 접근 429/reCAPTCHA |
| V. A. Yunkin et al., 1996, Microelectronic Engineering 30, 345–348 | https://doi.org/10.1016/0167-9317(95)00260-X ; https://www.sciencedirect.com/science/article/pii/016793179500260X — 원 초록, 전문 403; 저자 기관 목록과 일부 서지 표기가 일치하지 않아 첫 저자 et al.로 표시 |
| Da Zhang, Mark J. Kushner, 2001, JVST A 19, 524 | https://cpseg.eecs.umich.edu/pub/articles/jvsta_19_524_2001.pdf — 공개 원문 텍스트 및 figure captions, screenshot cache miss |
| Won Seok Chang, Yeong Geun Yook et al., 2020, Applied Surface Science 515, 145975 | https://doi.org/10.1016/j.apsusc.2020.145975 ; https://www.sciencedirect.com/science/article/pii/S0169433220307315 — 원 초록, 전문 403 |
| Y. M. Yang et al., 2018, IEEE International Interconnect Technology Conference, 79–81 | https://doi.org/10.1109/IITC.2018.8430443 ; https://ieeexplore.ieee.org/abstract/document/8430443 — 검색 색인의 출판사 초록과 서지, 직접 페이지는 구매 안내; 절대 깊이, 원 그래프 not found |
| 기존 일반 보고서에서 재사용한 기준 연구 | https://doi.org/10.1149/1.2133542 ; https://doi.org/10.1063/1.101937 ; https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf — 정상 모델 정의와 역로딩 대조 |
| 계측·검증의 권위 자료 | https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf — 기존 일반 보고서의 검증 원칙 재사용 |

---

## 7. 최종 대응표 — 이 시각이 우리 사례에서 바꾸는 것

| ID | 변경 및 채택 판정 | 근거 URL |
|---|---|---|
| S105-C01 | 밀도 증가→깊이 감소를 범용 법칙에서 정상 고갈 모델의 반증 가능 가정으로 격하. 역효과 및 null 시험 필수 | https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf ; https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf |
| S105-C02 | 밀도·폭·위치·배경 재료를 독립 조작하는 test mask 사용. 평균 오차만으로 중간 밀도 순위 승인 금지 | https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf ; https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content |
| S105-C03 | 동일 recipe라도 장비 벽 상태 및 실제 입력 history를 공유 상태로 저장 | https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1569921 |
| S105-C04 | AR 전달 확률의 정의역·geometry·중성종 지배 여부를 검사; 증착/이온 제한은 별도 후보 모형 | https://doi.org/10.1116/1.1580488 ; https://doi.org/10.3390/mi11090864 ; https://doi.org/10.1016/j.apsusc.2020.145975 |
| S105-C05 | 독립 물성과 depth-fit 계수를 분리; 계수 범위 합치기 및 보편화 금지 | https://doi.org/10.3390/mi11090864 ; https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf |
| S105-C06 | 계측용 보조선이 교란한 구조는 검증 데이터로 승인하지 않고 별도 geometry로 분류 | https://doi.org/10.3390/mi12050534 |
| S105-C07 | 공개 Table 3 및 Fig. 4.27을 후향적 반증 자료로 사용, raw data/SEM uncertainty가 없는 상태에서는 독립 정확도 보류 | https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content ; https://users.ece.cmu.edu/~gilgunn/files/gilgunn_PhD_Dissertation_2010.pdf |
| S105-C08 | 조건별 실측 이력, 미열람 신규 wafer, 사전 공차, μm 절대·대비 오차 및 동등성 판정을 계약으로 저장 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf |
| S105-C09 | 압력·유량·RF·duty 조작으로 새로운 운전 창이 만들어질 때 기존 파라미터의 자동 이식을 보류 | https://doi.org/10.1109/IITC.2018.8430443 ; https://aaltodoc.aalto.fi/server/api/core/bitstreams/fac565a5-c99e-411d-8981-e7f3fef25172/content |

최종 판정: 기존 정상 고갈–ARDE 모델을 폐기할 근거는 없지만, 그 모델을 범용 물리 검증 완료로 승격할 근거도 없다. 독립 계수의 완전한 공개 자료 및 새 보류 시험 결과는 not found. 이번 조사의 결과물은 실험 반례·null·숨은 상태·측정 교란에 기반한 반증 계약과 운전 창 제한이다.
