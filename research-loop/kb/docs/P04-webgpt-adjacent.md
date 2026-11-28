---
id: P04-webgpt-adjacent
question_id: P04
domain: common-engine
source: webgpt-adjacent
title: 좁은 통로의 표면 반응 · 흡착 — 노출 시간 모델과 독립 물성
origin: 공통 엔진 남은 작업 — 임의 표면 위상 · 반응열 · 반응기 공급 결합 · 독립 물성 검증
---
# P04 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

## P04 · 이웃 분야 · 최근 동향

# 1. 조사 범위와 핵심 결론

이 문서는 저장소의 기존 일반 조사인 [research-loop/results/P04/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P04/webgpt.md)를 먼저 읽고 작성했다. 따라서 Gordon 모델과 고전 ALD conformality 모델의 일반적인 설명을 반복하기보다는, **2021–2026년에 인접 분야와 다른 산업에서 실제로 진전된 모델 구조·측정 방법·데이터·검증 전략**에 초점을 둔다.

대상 문제는 일정 단면의 blind channel 안에서 기체 전구체가 확산하고 표면에 흡착·반응하며, 공급 중단 후 purge되는 과정을 계산해 노출 시간과 purge 시간을 제안하는 것이다. 이 문제를 인접 분야의 관점에서 보면, 최근의 중요한 변화는 단순히 더 복잡한 확산식을 쓰는 것이 아니다.

1. **경계조건을 상수 농도로 두지 않는다.** 반응기·밸브·공급 라인의 시간에 따른 부분압력과 기공 내부의 전구체 소비를 연결한다.
2. **기하를 하나의 직선 채널로 가정하지 않는다.** micro-CT에서 추출한 기공 그래프, 가변 단면 finite-volume 모델, ballistic view-factor 모델을 문제에 따라 선택한다.
3. **반응 속도와 공급·열을 양방향으로 연결한다.** 국소 표면 반응률이 기체 농도를 소비하고 반응열이 온도·확산·흡착 속도를 바꾸는 구조가 늘고 있다.
4. **계수를 단일 숫자로 고정하지 않는다.** Bayesian calibration, 모델 불확실성, measurement noise, robust experimental design을 함께 다루는 접근이 발전했다.
5. **실험 데이터의 관측량을 구분한다.** 압력, 전구체 부분압력, QMS 신호, 질량 증가, 국소 두께, BI 생존율은 서로 다른 관측량이다. 하나를 다른 하나의 대리변수로 무비판적으로 취급하면 잘못된 계수 추정으로 이어진다.

현재 엔진의 자기평가에서 독립 실험 정확도와 측정 피드백이 가장 약하다는 점을 고려하면, 우선순위는 고급 3-D solver를 바로 붙이는 것이 아니라 **시간변화 공급 경계조건, 공개 LHAR 프로파일, 계수의 불확실성 기록, 독립 검증 분리**를 먼저 갖추는 것이다.

## 1.1 증거 등급

| 구분 | 이 보고서에서의 의미 | 해석 규칙 |
|---|---|---|
| 확립된 결과 | 독립 실험 관측과 모델 비교가 있고 조건·측정량이 공개된 결과 | 같은 관측량과 유사한 물리 영역에서 검증 기준으로 사용 |
| 일반적 공학 관행 | 널리 쓰이는 수지식, 무차원수, 수치 방법, 계측 절차 | 구현 후보로 사용하되 적용 영역을 별도로 확인 |
| 모델 적합값 | 실험 프로파일에 맞춰 추정한 sticking·desorption·diffusion 등 | 직접 측정한 물성으로 표기하지 않음 |
| 수치 시연·전산 비교 | CFD·DSMC·kMC·LBM 사이의 비교 또는 합성 기하 테스트 | 코드 검증에는 유용하지만 독립 실험 검증과 구분 |
| 초기·논쟁적 결과 | preprint, 단일 장치·단일 화학계, 공개 원자료 부재 | 탐색 방향으로만 사용하고 기본 계수로 채택하지 않음 |

# 2. 엔진 확장을 위한 공통 수식

아래 수식은 기존 조사에서 다룬 기본 Gordon 모델을 다시 설명하려는 것이 아니라, 최근의 반응기 공급·기공 네트워크·열 모델을 엔진의 공통 상태식으로 연결하기 위한 최소 표현이다.

## 2.1 가변 단면 blind channel의 질량수지

채널 축을 \(x\), 단면적을 \(A(x)\), 젖은 둘레를 \(P(x)\), 기체 전구체 농도를 \(c_A(x,t)\), 기체 속도를 \(u(x,t)\), 유효 확산계수를 \(D_{\mathrm{eff}}(x,t)\)라 둔다. 기공률을 \(\epsilon\)으로 두면, 단일 성분에 대한 1-D 수지는 다음처럼 쓸 수 있다.

\[
\frac{\partial}{\partial t}\left[\epsilon A(x)c_A\right]
+\frac{\partial}{\partial x}\left[uA(x)c_A
-D_{\mathrm{eff}}A(x)\frac{\partial c_A}{\partial x}\right]
=-P(x)r_s
\]

여기서 \(c_A\)는 mol m\(^{-3}\), \(A\)는 m\(^2\), \(P\)는 m, \(u\)는 m s\(^{-1}\), \(D_{\mathrm{eff}}\)는 m\(^2\) s\(^{-1}\), \(r_s\)는 mol m\(^{-2}\) s\(^{-1}\)이다. 일정 단면 blind channel은 \(A,P,D_{\mathrm{eff}}\)가 상수인 특수한 경우다. 가변 단면에서는 단면 변화가 단순한 길이 보정이 아니라 저장량, 확산 conductance, 벽 반응 면적을 동시에 바꾼다.

단일 Langmuir형 표면 상태의 최소식은

\[
\frac{\partial \theta}{\partial t}
=\frac{r_s}{\Gamma_{\max}}-k_d\theta
\]

\[
r_s=k_s c_A(1-\theta)
\quad\text{또는}\quad
r_s=\frac{s\bar v}{4}c_A(1-\theta)
\]

이다. \(\theta\)는 무차원 표면 점유율, \(\Gamma_{\max}\)는 mol m\(^{-2}\), \(k_s\)는 m s\(^{-1}\), \(k_d\)는 s\(^{-1}\), \(s\)는 무차원 sticking probability, \(\bar v=\sqrt{8RT/(\pi M)}\)는 m s\(^{-1}\)이다. 두 번째 식의 \(c_A\)는 molar concentration으로 정의했으므로 \(r_s\)도 molar flux가 된다. 실제 ALD 반응은 두 half-cycle의 site chemistry, ligand removal, nucleation, 다중 site 반응을 포함할 수 있으므로 이 식은 단일 반응 단계의 축약 모델이다. [Yook & Cho, 2026, JVST A](https://doi.org/10.1116/6.0005424), [Razdan & Bhan, 2021, PNAS](https://doi.org/10.1073/pnas.2019055118).

## 2.2 Knudsen·전이 영역

평균자유행로 \(\lambda\)와 대표 길이 \(d_h\)로

\[
Kn=\frac{\lambda}{d_h},\qquad
\lambda=\frac{k_BT}{\sqrt{2}\pi d_m^2p}
\]

를 정의한다. \(d_m\)은 분자 충돌 직경, \(p\)는 **혼합 기체의 총압력**이다. 전구체 부분압력만으로 Kn을 계산하면 carrier gas와 부산물의 충돌 기여를 놓칠 수 있다.

원형 pore의 Knudsen diffusivity 근사는

\[
D_K=\frac{2}{3}r_p\sqrt{\frac{8RT}{\pi M}}
\]

이며, 분자 확산과 Knudsen 확산을 직렬 저항처럼 묶는 Bosanquet 근사는

\[
\frac{1}{D_B}=\frac{1}{D_{AB}}+\frac{1}{D_K}
\]

이다. 기공률과 tortuosity를 포함할 때 \(D_{\mathrm{eff}}=\epsilon D_B/\tau^2\)로 쓰는 관행이 있지만, 문헌마다 \(\tau\)를 실제 경로비로 정의하는지 \(\tau^2\)에 해당하는 tortuosity factor로 정의하는지가 다르다. 엔진 내부에는 정의를 고정하고 데이터 가져오기 단계에서 변환해야 한다. [Joshi et al., 2022, Microporous and Mesoporous Materials](https://doi.org/10.1016/j.micromeso.2021.111627), [Yook & Cho, 2026](https://doi.org/10.1116/6.0005424).

연속체·slip·transition·free-molecular 영역의 통상적 경계는 각각 대략 \(Kn<0.01\), \(0.01\)–\(0.1\), \(0.1\)–\(10\), \(Kn>10\)으로 분류한다. 이 구분은 점근적인 모델 선택 지침이지 모든 형상·경계조건에서 정확히 끊기는 물리적 상전이는 아니다. \(Kn\)이 0.1 이상이거나 벽 충돌·재방출·방향성이 중요하면 Fick/Bosanquet만으로 충분하다고 가정하지 말고 DVM·DSMC 또는 ballistic transport를 비교해야 한다. [Wang et al., 2021, Computers & Fluids](https://doi.org/10.1016/j.compfluid.2021.104932), [Lauterbach et al., 2025, Computer Physics Communications](https://doi.org/10.1016/j.cpc.2025.109560).

## 2.3 Thiele 계수와 제한 영역

가변 단면 채널의 벽 반응이 1차 반응 \(r_s=k_sc_A\)라고 할 때, 대표 길이 \(L\)에 대한 Thiele 계수는

\[
\Phi=L\sqrt{\frac{k_s(P/A)}{D_{\mathrm{eff}}}}
\]

로 정의할 수 있다. \(k_sP/A\)는 s\(^{-1}\) 단위의 체적 기준 반응률 상수다. \(\Phi\ll1\)이면 확산이 반응보다 빠른 reaction-limited 영역, \(\Phi\gg1\)이면 내부 확산 제한이 강한 diffusion-limited 영역이다. 단면이 일정하지 않으면 \(P/A\), \(D_{\mathrm{eff}}\)가 위치에 따라 바뀌므로 하나의 \(\Phi\)는 전체 형상의 대표 지표일 뿐이다. 구간별 \(\Phi(x)\) 또는 전체 수치해의 effectiveness factor를 함께 기록하는 편이 안전하다.

2026년 메조다공성 알루미나 구형 입자 위 Pt ALD 연구는 모델의 Knudsen 수를 1.4, Thiele 계수를 12로 보고해 transition regime이면서 강한 내부 확산 제한인 사례를 제시한다. 이 값은 해당 입자·전구체·모델의 계산값이지 모든 ALD pore의 보편 상수가 아니다. [Gonsalves et al., 2026, RSC Applied Interfaces](https://doi.org/10.1039/D5LF00395D).

## 2.4 Purge 시간

완전혼합 chamber의 농도가 1차적으로 감소한다고 가정하면

\[
c(t)=c_0e^{-t/\tau_r},\qquad
t_{\mathrm{purge}}=\tau_r\ln\left(\frac{c_0}{c_{\mathrm{lim}}}\right)
\]

이다. 이상적인 일정 단면 채널에서 입구가 완전 sink이고 벽 저장·탈착이 없으면 가장 느린 확산 모드의 시간상수는 대략

\[
\tau_1\simeq \frac{L^2}{\pi^2D_{\mathrm{eff}}}
\]

이다. 그러나 표면이 전구체를 흡착했다가 purge 중 재방출하거나, blind end·dead volume이 있거나, reactor 공급 라인의 tail이 남아 있으면 이 두 식을 단순히 더하는 것으로 충분하지 않다. 실제 purge 종료는 **반응기 입구의 잔류 부분압력, 채널 내부의 잔류 기체, 표면에서의 탈착 flux**를 모두 기준으로 정의해야 한다. 2026년 MoCl\(_5\) 반응기 transient 연구와 2026년 QMS 기반 Ga\(_2\)O\(_3\) ALD 연구는 반응기 공급의 tail과 잔류 oxidant가 실제 공정에서 별도 관측 대상임을 보여준다. [Alghamdi et al., 2026, Digital Chemical Engineering](https://doi.org/10.1016/j.dche.2026.100304), [Choi et al., 2026, Applied Surface Science 724, 165604](https://www.sciencedirect.com/science/article/pii/S0169433226004565).

## 2.5 반응기 공급과 열을 결합한 경계

반응기 chamber의 전구체 농도를 \(c_r(t)\), 유효 chamber volume을 \(V_r\), 유입 molar flow를 \(\dot n_{\mathrm{in}}\), 배출량을 \(\dot n_{\mathrm{out}}\), chamber와 연결된 표면 반응량을 \(\int r_s\,dA\)라 하면

\[
V_r\frac{dc_r}{dt}
=\dot n_{\mathrm{in}}(t)-\dot n_{\mathrm{out}}(t)
-\int_{S_{\mathrm{reactor}}}r_s\,dA
-\sum_j\dot n_{\mathrm{feature},j}
\]

가 최소 결합식이다. valve가 닫힌 static/stop-flow 구간에서는 \(\dot n_{\mathrm{in}}\)과 \(\dot n_{\mathrm{out}}\)이 거의 0이 되므로 표면 소비가 chamber 농도를 낮춘다. 이때 feature 입구 농도는 고정값이 아니라 \(c_A(0,t)=c_r(t)\)로 변한다. 2026년 static ALD 연구와 MoCl\(_5\) transient digital twin은 이 결합을 공정 모델에 넣을 근거를 제공한다. [Kang et al., 2026, Chemistry of Materials](https://doi.org/10.1021/acs.chemmater.6c01186), [Alghamdi et al., 2026](https://doi.org/10.1016/j.dche.2026.100304).

반응열을 포함하면 고체·기체 에너지 수지는 예를 들어

\[
\rho_sc_{p,s}\frac{\partial T_s}{\partial t}
=\nabla\cdot(k_s\nabla T_s)+a_s(-\Delta H_r)r_s
\]

로 쓸 수 있다. \(a_s\)는 단위 체적당 반응 표면적(m\(^2\) m\(^{-3}\)), \(\Delta H_r\)는 J mol\(^{-1}\), \(r_s\)는 mol m\(^{-2}\) s\(^{-1}\)이다. 열 발생이 표면 경계로 처리되는 모델에서는 \(q''=(-\Delta H_r)r_s\) W m\(^{-2}\)를 사용한다. 이 항은 \(D(T)\), \(s(T)\), \(k_d(T)\), 반응 속도에 영향을 주므로 고체 열용량과 열전달 경계를 무시할 수 있는지 별도로 판단해야 한다. [Ping et al., 2024, Chemical Engineering Journal](https://doi.org/10.1016/j.cej.2023.147486), [Isitman et al., 2026, Chemical Engineering Science](https://doi.org/10.1016/j.ces.2025.122683).

# 3. 2021–2026년 ALD·CVI 분야의 직접적인 새 접근

## 3.1 Static ALD: 유한 전구체 공급량을 직접 모델링

Kang 등(2026)은 다공성 소재에 전구체를 더 깊게 침투시키기 위한 static ALD를 연구했다. 실험은 10 g 알루미나 monolith, DEZ 및 TEOS 전구체, 15 s 주입, 10 s의 closed-valve duration 등을 다룬다. 공급 밸브를 닫은 뒤 전구체가 표면에서 소모되는 동안 체류시키는 방식이므로, 단순히 일정한 inlet concentration을 주는 모델과 경계조건이 다르다. 논문은 TEOS처럼 반응성이 낮은 전구체에서 static 방식의 침투 개선이 특히 유용할 수 있음을 보인다. [Kang et al., 2026, Chemistry of Materials](https://doi.org/10.1021/acs.chemmater.6c01186).

중요한 관측상의 주의점도 있다. chamber에서 측정한 total pressure와 모델에서 계산한 precursor partial pressure는 동일하지 않다. 전구체가 반응해 ethane 또는 ethanol 등 부산물을 만들면 총압력만으로 남은 전구체 농도를 알 수 없다. 이 결과는 우리 엔진에서 **총압력 신호를 전구체 부분압력으로 바로 치환하면 안 된다**는 직접적인 근거다. QMS, 광흡수, species mass balance 중 하나로 성분별 경계조건을 추정해야 한다. 논문은 SI에 pressure history와 cross-section 결과를 포함하지만, 독립적으로 측정된 모든 전구체별 내부 농도 시계열이 공개되었는지는 not found.

엔진으로 옮길 구조는 다음과 같다.

- reactor supply state: \(p_A(t), p_B(t), p_{\mathrm{carrier}}(t)\), valve state, temperature
- chamber inventory: \(n_A(t),n_B(t)\)
- feature mouth boundary: \(p_A(0,t)=p_{A,\mathrm{chamber}}(t)\)
- feature sink: \(\int P(x)r_s(x,t)\,dx\)
- 부산물: 별도 species로 추가해 total pressure와 precursor partial pressure를 분리

이 구조는 현재의 일정 공급량 blind channel 모델을 크게 바꾸지 않고도 붙일 수 있는 우선 확장이다.

## 3.2 시간변화 공급을 실제 reactor 측정과 연결한 MoCl\(_5\) digital twin

Alghamdi 등(2026)은 실험 ALD reactor의 MoCl\(_5\) 공급을 고속 흡광 영상과 3-D CFD로 연결했다. NIST의 고속 영상은 약 93 frame s\(^{-1}\), 0.13 mm pixel\(^{-1}\)이며, reactor 조건은 393 K, 100 및 500 SCCM, 317.6 및 872.5 Pa, 0.2 s pulse를 포함한다. inlet의 시간 변화는 상수 step이 아니라 측정 기반 waveform으로 모델에 넣었다. [Alghamdi et al., 2026, Digital Chemical Engineering](https://doi.org/10.1016/j.dche.2026.100304).

보고된 residence-time 비교는 100 SCCM 조건에서 계산 0.75 s와 측정 약 0.8 s, 500 SCCM 조건에서 계산 1.2 s와 측정 약 1.4 s로, 각각 약 6%, 14% 차이다. 모델은 MoCl\(_5\) 확산계수 \(10^{-4}\) m\(^2\) s\(^{-1}\)를 사용하고 \(10^{-4}\)–\(10^{-2}\) m\(^2\) s\(^{-1}\)의 sensitivity도 조사했다. 이 수치는 해당 논문의 모델 입력·민감도 범위이지 독립적으로 측정된 MoCl\(_5\) diffusivity가 아니다. 또한 흡광 신호는 정규화된 상대량으로 비교되었고 절대 농도 calibration은 없으며, 표면 반응도 포함하지 않았다. 따라서 이 연구는 **reactor-side transient supply와 체류시간 검증**에는 강하지만, sticking coefficient나 channel 내부 반응률의 독립 검증은 아니다.

우리 엔진에는 reactor adapter가 제공하는 \(p_A(t)\) 또는 molar flux waveform을 feature solver의 경계로 전달하는 방식이 적절하다. 전체 reactor CFD를 모든 setpoint 후보마다 다시 돌리기보다는, 검증된 reactor solver에서 impulse response 또는 reduced-order boundary model을 만들어 feature solver와 연결하는 편이 계산량 면에서 유리하다.

## 3.3 3-D ballistic feature-scale 모델과 coverage-dependent sticking

Yook과 Cho(2026)는 3-D contact-hole feature 안에서 ballistic transport와 표면 반응을 결합했다. 300 nm 직경, aspect ratio 10인 hole에서 TMA precursor pulse 0.2–3.0 s, 0.01 및 0.04 Torr 조건을 다루며, diffuse cosine-law wall collision과 view-factor 형태의 기하학적 전달을 사용한다. 상부에서 반응하지 않은 분자가 재방출되어 하부에 도달하는 경로를 명시적으로 계산한다. 논문은 실험 GPC trend와 비교해 exposure time 증가에 따라 막 두께 gradient가 약 50%에서 10% 수준으로 감소하는 경향을 재현했다. [Yook & Cho, 2026, Journal of Vacuum Science & Technology A](https://doi.org/10.1116/6.0005424).

표면 coverage가 증가하면 sticking probability가 감소하는 extended Kisliuk 형태를 사용한다. 이 계열 모델의 일반적인 형태는

\[
S(\theta)=\frac{S_0}{1+K_c(\theta)\theta/(1-\theta)}
\]

처럼 coverage 의존성을 갖는다. \(S_0\)는 초기 sticking probability이고 \(K_c\)는 coverage와 incident flux에 의존하는 effective factor다. 이 구조는 모든 분자가 같은 확률로 영구 흡착한다고 보는 단순 모델보다 재방출과 상부 포화의 영향을 더 잘 표현한다. 논문에서 사용한 정확한 parameterization은 해당 논문의 식과 supplementary information을 그대로 보존해야 하며, 이 보고서의 일반식은 특정 parameter set을 대신하지 않는다.

한계는 분명하다. 해당 모델은 collisionless/free-molecular 가정이 적합한 조건을 대상으로 하고, precursor half-cycle 중심이며, multi-cycle film evolution·oxidant half-cycle·복잡한 ligand 제거·다중 site chemistry를 모두 포함하는 범용 ALD solver는 아니다. 또한 비교는 기존 실험 GPC trend에 대한 것이지, 새로 측정한 모든 깊이별 3-D profile에 대한 독립 검증은 아니다. 따라서 우리 엔진에서는 transition regime 전체의 기본 solver로 채택하기보다, 높은 Kn과 강한 방향성·재방출이 있는 형상의 고충실도 비교 모델로 쓰는 것이 맞다.

## 3.4 2026년 lateral high-aspect-ratio ZnO 데이터: 공개된 가장 유용한 feature-scale 검증 후보

Haimi 등(2026)은 ZnO ALD를 500 nm 높이, 약 5 mm 길이의 lateral high-aspect-ratio channel에서 연구했다. 명목 aspect ratio는 약 10,000:1이다. DEZ/H\(_2\)O chemistry, 150 sccm N\(_2\), 약 14 hPa, DEZ 1 s pulse와 15 s purge를 사용하고, 보고된 DEZ exposure는 약 160 Pa s다. [Haimi et al., 2026, Journal of Vacuum Science & Technology A](https://doi.org/10.1116/6.0004982).

주요 관찰은 온도에 따라 달라진다.

- 200 °C에서는 channel 내부의 ZnO saturation profile이 비교적 이상적인 포화형에 가까웠다.
- 125 °C에서는 0.5 s와 1 s pulse 사이에서 \(PD_{50\%}\)가 약 255 µm에서 355 µm로 증가했다. 노출시간 증가에 따른 침투 깊이의 대략적인 \(\sqrt{t}\) scaling이 관찰됐다.
- 250 °C에서는 irregular film profile이 나타나 해당 모델의 가정 범위 밖으로 취급됐다.
- 모델이 맞춘 초기 sticking parameter는 125 °C에서 약 \(5\times10^{-4}\), 200 °C에서 약 \(2\times10^{-3}\)이다. desorption parameter는 각각 약 27 s\(^{-1}\), \(10^{-5}\) s\(^{-1}\)로 보고됐다. 이 값들은 깊이별 profile에 대한 **모델 적합값**이며 직접 측정한 sticking/desorption 상수가 아니다.

모델 적합에 사용된 포화 성장량은 125 °C에서 약 0.23 nm cycle\(^{-1}\), 200 °C에서 약 0.18 nm cycle\(^{-1}\)이고, 대응하는 saturation site density parameter는 각각 약 9.27 및 7.46 nm\(^{-2}\)로 제시됐다. 이 값에도 별도의 독립 측정 uncertainty interval은 not found. 200 °C 결과가 비교적 잘 맞는다고 해서 125 °C나 250 °C 조건까지 같은 계수 모델이 검증된 것은 아니다.

이 연구의 가장 큰 장점은 공개된 lateral profile data다. 논문은 Zenodo의 ALD saturation-profile open-data community를 데이터 위치로 제시한다. [Zenodo record DOI](https://doi.org/10.5281/zenodo.15056673). 이 자료는 현재 엔진의 constant-cross-section blind-channel solver를 검증할 우선 후보이며, calibration에 쓴 profile과 validation에 남길 profile을 분리해야 한다.

## 3.5 Stop-flow ALD와 깊은 macroporous silicon

2026년 stop-flow TiO\(_2\) 연구는 15–30 µm급 pore를 가진 deep macroporous silicon에서 dose-controlled와 exposure-controlled 조건을 비교한다. pore의 aspect ratio는 약 300 수준이며, continuous-flow, single-injection, double-injection, stop-flow 변형을 비교한다. 이 결과는 동일한 총 주입량과 동일한 시간 노출이 같은 내부 농도 이력을 뜻하지 않는다는 점을 보여준다. [Dose- and exposure-controlled stop-flow ALD of TiO\(_2\) in deep macroporous silicon, 2026, JVST A](https://doi.org/10.1116/6.0005762).

엔진으로 옮길 핵심은 dose \(\int \dot n_{\mathrm{in}}dt\)와 exposure \(\int p_A(t)dt\)를 서로 다른 변수로 기록하는 것이다. 단순히 pulse duration만 저장하면 reactor volume, carrier flow, injection pressure, valve timing에 따른 차이를 잃는다. 공개 raw profile 및 parameter uncertainty는 not found.

## 3.6 메조다공성 알루미나 구형 입자 위 Pt ALD

Gonsalves 등(2026)은 1.0, 1.8, 2.5 mm 크기의 mesoporous alumina sphere에서 MeCpPtMe\(_3\)/O\(_2\) ALD를 수행했다. 평균 pore 직경은 약 9.9–11.7 nm, porosity 약 0.64–0.67, tortuosity 약 1.47–1.49이고, 110 °C, 1 atm에서 다섯 cycle을 수행했다. 전구체 exposure는 180–1440 s, purge는 약 600 s 범위로 제시됐다. Pt loading은 최대 약 4.05 wt%에 이르렀고, LEIS 및 ICP-OES로 입자 내 Pt 분포와 loading을 분석했다. [Gonsalves et al., 2026, RSC Applied Interfaces](https://doi.org/10.1039/D5LF00395D).

해당 연구의 모델은 \(Kn\simeq1.4\), \(\Phi\simeq12\)를 보고하며, 실험 분포를 재현하기 위해 effective sticking probability 약 \(10^{-9}\)를 사용했다. 이 \(10^{-9}\)는 분자 충돌 실험으로 독립 측정한 sticking coefficient가 아니라 **입자 전체 profile에 맞춘 모델 파라미터**다. 불확실성 구간은 not found. 또한 논문 본문·결론의 exposure-time 표기가 다르게 읽힐 수 있어, cycle 전체 누적 시간과 precursor half-cycle 시간을 구분해 원문 표를 다시 확인해야 한다.

이 사례는 blind channel과 다른 spherical porous particle이지만, transition regime의 확산·반응 결합과 다공성 입자에서의 깊이별 분포를 검증하는 데 유용하다. 단, pore diameter·tortuosity·sphere size가 주어진 입자 모델의 계수를 일반 3-D CAD surface에 그대로 이식하면 안 된다.

## 3.7 초고 aspect ratio aerogel과 porous battery electrode

Vogt 등(2025)은 aspect ratio \(10^5\)를 넘는 silica aerogel monolith의 ALD infiltration을 모델링해 precursor diffusion·depletion과 reactor throughput을 함께 다룬다. 핵심은 pore 내부의 포화 시간만 최소화하지 않고 source temperature, monolith 개수, reactor volume, precursor utilization, cycle throughput을 동시에 고려하는 것이다. [Vogt et al., 2025, JVST A](https://doi.org/10.1116/6.0004702).

2023년 porous lithium-ion battery electrode의 spatial ALD 연구는 reactor-scale CFD와 pore-scale diffusion-reaction을 결합했다. 균질 porous-medium 근사와 electrode 이동을 포함한 2-D process model을 사용하고, 약 0.1 atm 조건 및 porosity 0.4 등에서 precursor utilization과 deposition depth를 비교했다. 보고된 약 38 µm 침투와 78% precursor utilization은 해당 전극·공정 조건의 결과다. [Multiscale CFD modelling of spatial ALD on porous lithium-ion battery electrodes, 2023, Chemical Engineering Journal](https://doi.org/10.1016/j.cej.2023.145240).

이 두 사례는 공정 최적화의 목적함수가 단순한 conformality가 아니라는 점을 보여준다. 노출 시간을 늘리면 깊이 균일도는 좋아질 수 있지만 cycle time, precursor waste, reactor utilization은 악화할 수 있다. 우리 엔진의 추천은 최소 exposure time만 찾지 말고, 목표 conformality와 잔류량 제약 아래 precursor consumption과 cycle throughput을 함께 계산해야 한다.

## 3.8 2026년 reactor–DFT–kMC–CFD 양방향 digital twin

2026년 SiN ALD digital twin 연구는 CFD가 국소 기체 조건을 제공하고, DFT 기반 kinetics와 kMC가 wafer 위치별 표면 반응률을 계산한 뒤, 그 반응률을 다시 CFD로 되돌리는 양방향 구조를 사용한다. 109개 wafer zone을 구분하고 wafer rotation과 carrier gas 조건을 비교했다. wafer rotation에 따른 GPC coefficient of variation을 약 106%에서 2.4%로 줄이는 결과를 보고한다. [Digital Twin for Silicon Nitride Atomic Layer Deposition, 2026, Chemical Engineering Journal](https://doi.org/10.1016/j.cej.2026.177940).

전달할 것은 SiN chemistry의 수치가 아니라 **solver coupling 계약**이다.

- CFD → local \(p_A,p_B,T,u\)
- kMC/microkinetic model → local \(r_s,\theta,\dot q\)
- surface model → species sink와 heat source를 CFD에 반환
- wafer/feature zones → 위치별 coverage와 GPC를 집계

이 구조는 우리 common engine의 Modelica/FMI connector와 잘 맞는다. 다만 이 연구는 wafer-scale process model이지 임의 blind-channel topology의 feature solver는 아니다.

## 3.9 2026년 kMC–FVM multiscale ALD

2026년 Coatings 논문은 ZnO ALD의 DEZ/H\(_2\)O 반응을 1-D finite-volume channel model과 kMC surface model로 연결한다. 예시 channel은 길이 5 µm, 직경 50 nm이고, 398.15 K 조건을 사용한다. kMC 격자는 8 × 41.7 × 58 Å 규모이며 5,120 surface sites를 사용한다. OH site density 7.8 sites nm\(^{-2}\)를 사용하고, 계산 GPC를 기존 문헌과 비교해 5% 이내의 차이를 보고한다. [Li et al., 2026, Coatings 16(8), 898](https://doi.org/10.3390/coatings16080898).

이 결과는 표면 반응을 단일 평균 coverage 식에서 kMC로 바꾸는 방법을 보여주지만, 검증은 기존 GPC 문헌값과의 비교다. 새로 측정한 깊이별 coverage profile이나 독립적인 diffusivity measurement가 아니다. 논문이 사용하는 hydroxyl density도 해당 모델의 입력 가정으로 취급해야 한다. 공개 원자료와 parameter uncertainty는 not found.

# 4. Sticking probability·dose·diffusion data: 새 근거와 공백

## 4.1 최근 값은 직접 측정값과 모델 적합값을 분리해야 한다

| precursor / surface 또는 측정계 | 최근 보고값 | 측정·모델 조건 | 증거 등급 및 uncertainty |
|---|---|---|---|
| TMA / hydroxylated Al\(_2\)O\(_3\) | 초기 sticking \(S_0=4.257\times10^{-3}\) | 573 K molecular-dynamics simulation | 실험 측정값 아님. MD potential·표면 모델의 uncertainty interval은 not found. [Kunene et al., 2022, DOI](https://doi.org/10.1016/j.apsusc.2022.153184) |
| DEZ / ZnO LHAR channel | \(S_0\approx5\times10^{-4}\) at 125 °C, \(2\times10^{-3}\) at 200 °C | 500 nm × 5 mm lateral channel, profile fitting | model-fit 값. 125 °C fit은 불완전, 250 °C는 모델 적용 범위 밖. CI/SD not found. [Haimi et al., 2026](https://doi.org/10.1116/6.0004982) |
| DEZ / ZnO LHAR channel | desorption parameter 약 27 s\(^{-1}\) at 125 °C, \(10^{-5}\) s\(^{-1}\) at 200 °C | 동일한 profile model | 직접 탈착 실험이 아닌 fit parameter. 불확실성 not found. [Haimi et al., 2026](https://doi.org/10.1116/6.0004982) |
| DEZ / ZnO LHAR channel | \(GPC_{\mathrm{sat}}\approx0.23\) nm cycle\(^{-1}\) at 125 °C, 0.18 nm cycle\(^{-1}\) at 200 °C; fitted site-density parameter 약 9.27 및 7.46 nm\(^{-2}\) | profile calibration | saturation growth와 site density는 모델의 derived/fitted quantity. 독립 site-count 측정 uncertainty not found. [Haimi et al., 2026](https://doi.org/10.1116/6.0004982) |
| DEZ / ZnO LHAR channel | exposure 약 160 Pa s | 1 s pulse, 15 s purge, 150 sccm N\(_2\), 약 14 hPa | process exposure 기록. 200 °C에서 비교적 이상적인 profile, 다른 온도에서는 같은 결과가 보장되지 않음. [Haimi et al., 2026](https://doi.org/10.1116/6.0004982) |
| MeCpPtMe\(_3\) / mesoporous alumina | \(S_{\mathrm{eff}}\approx10^{-9}\), model site parameter 약 0.12 Pt nm\(^{-2}\) | 110 °C, 1 atm, 9.9–11.7 nm pore, 1–2.5 mm spheres, 5 cycles | 입자 profile에 맞춘 effective parameter. 직접 분자-beam 측정 아님. uncertainty not found. [Gonsalves et al., 2026](https://doi.org/10.1039/D5LF00395D) |
| N\(_2\) / mesoporous silica | \(D_\tau\approx0.038\pm0.002\) s\(^{-1}\) for disordered silica; nonporous Stöber control 약 0.549 s\(^{-1}\) | 77.4 K, 시작 압력 1 kPa, 약 50 cm\(^3\) g\(^{-1}\) dose, 50 mg sample | 직접 transient uptake에서 얻은 empirical ensemble parameter. \(D_\tau\)는 실제 분자 확산계수 \(D\)와 동일하지 않음. 반복 측정 SD 약 0.002 s\(^{-1}\); 10% 차이를 통계적 유의 변화 기준으로 사용. [Joshi et al., 2022](https://doi.org/10.1016/j.micromeso.2021.111627) |
| MoCl\(_5\) / reactor gas | \(D=10^{-4}\) m\(^2\) s\(^{-1}\) 사용, \(10^{-4}\)–\(10^{-2}\) m\(^2\) s\(^{-1}\) sensitivity | 393 K, 100/500 SCCM transient reactor | 독립 측정값이 아니라 모델 입력과 sensitivity 범위. [Alghamdi et al., 2026](https://doi.org/10.1016/j.dche.2026.100304) |
| DEZ·TEOS / porous alumina monolith | 15 s injection, 10 s closed-valve duration 등 process timing | 10 g alumina monolith, static ALD | infiltration·질량 변화 데이터는 있으나 독립 \(S_0,D_{\mathrm{eff}}\) 수치는 not found. [Kang et al., 2026](https://doi.org/10.1021/acs.chemmater.6c01186) |

## 4.2 수치 범위를 한 개의 prior로 합치면 안 되는 이유

위 표에서 \(S_0\) 또는 effective sticking이 \(10^{-9}\)에서 \(4.257\times10^{-3}\)까지 넓게 나타난다. 이 값들을 같은 분포에서 뽑힌 물성처럼 pooling하면 안 된다.

- TMA molecular dynamics는 특정 hydroxylated alumina 표면과 특정 온도의 atomistic initial sticking을 계산한다.
- DEZ/ZnO LHAR 값은 깊이별 두께 프로파일을 맞추기 위해 추정한 effective parameter다.
- Pt/alumina의 \(10^{-9}\)는 다공성 입자 전체의 침투 분포에 맞춘 모델 파라미터다.
- 서로 다른 표면 termination, 전구체 분자 크기, 온도, carrier gas, Knudsen regime, 부산물, nucleation state가 섞여 있다.

따라서 이 숫자들은 범용 prior 범위를 만들기보다 **parameter provenance와 measurement class를 구분하는 사례**로 쓰는 것이 맞다. 특히 직접 측정된 precursor-specific \(D_{\mathrm{eff}}\)와 sticking coefficient의 2021–2026 공개 데이터는 매우 제한적이다. DEZ, TMA, MoCl\(_5\), MeCpPtMe\(_3\)에 대해 동일한 기하·온도·압력에서 독립적으로 측정한 sticking과 diffusivity의 paired dataset은 not found.

## 4.3 독립 diffusion measurement의 인접 사례

Joshi 등(2022)은 Micromeritics 3Flex physisorption 장비의 transient uptake를 활용해 N\(_2\)가 mesoporous silica에 들어가는 시간 응답을 기록했다. 77.4 K, 시작 압력 1 kPa, 50 cm\(^3\) g\(^{-1}\) dose에서 disordered silica의 평균 \(D_\tau\)는 약 0.038 s\(^{-1}\), SD 0.002 s\(^{-1}\)였다. pore size를 4 nm에서 7 nm로 바꾼 시료는 \(D_\tau\)가 약 60% 증가했다. [Joshi et al., 2022, Microporous and Mesoporous Materials 330, 111627](https://doi.org/10.1016/j.micromeso.2021.111627).

논문은 \(D_\tau\)를 transient uptake 중 여러 확산 현상을 묶은 ensemble parameter로 정의한다. adsorbed phase의 표면 확산은 단순화 모델에서 생략했고, 실제 porous solid의 모든 현상을 동시에 식별하는 것은 overfitting을 유발할 수 있다고 논의한다. 따라서 이 값은 ALD precursor의 실제 \(D\)로 가져오면 안 된다. 다만 표준 physisorption 장비의 pressure·uptake transient로 **반복 가능한 확산 trend와 측정 반복성**을 얻을 수 있다는 방법론은 유용하다.

# 5. 임의 표면 topology와 가변 단면: 네트워크·ballistic·feature-scale 모델

## 5.1 Pore network graph로 바꾸는 방법

복잡한 porous geometry를 모든 곳에서 3-D CFD로 계산하지 않고, pore body와 throat를 node·edge로 줄이는 pore network model(PNM)이 발전했다. 각 node \(i\)의 기체 농도 \(c_i\), 저장 부피 \(V_i\), 표면적 \(A_{s,i}\), edge conductance \(G_{ij}\)에 대해

\[
V_i\frac{dc_i}{dt}
=\sum_{j\in N(i)}G_{ij}(c_j-c_i)
-A_{s,i}k_{s,i}c_i(1-\theta_i)
\]

\[
\frac{d\theta_i}{dt}
=\frac{k_{s,i}c_i}{\Gamma_{\max,i}}(1-\theta_i)-k_{d,i}\theta_i
\]

를 풀 수 있다. continuum edge라면 \(G_{ij}=D_{ij}A_{ij}/L_{ij}\) (m\(^3\) s\(^{-1}\))로 둘 수 있다. 이 식은 node별 물질수지를 보존하면서 variable throat diameter와 branch topology를 반영한다. transition regime에서는 \(D_{ij}\)를 단순 Bosanquet 값으로 넣는 것이 타당한지 확인하고, 필요한 edge에 kinetic conductance 또는 DSMC-derived lookup을 사용한다.

이 구조는 현재의 constant-cross-section blind channel을 여러 segment로 나눈 뒤, branch·dead-end·constriction을 edge로 연결하는 자연스러운 확장이다. 단, PNM은 기하를 graph로 축약하면서 local curvature, line-of-sight, 좁은 throat에서의 비평형 wall collision 정보를 잃을 수 있다.

## 5.2 MAGNET: micro-CT에서 medial-axis graph 추출

McKague 등(2025)의 MAGNET(Medial Axis Guided Network Extraction Tool)은 3-D porous image에서 medial axis를 이용해 pore network를 추출하는 방법이다. 기존 watershed 기반 추출에서 pore-body·throat 경계가 불안정해질 수 있는 문제를 다루며, medial-axis junction과 throat geometry를 기반으로 network를 만든다. Berea sandstone 등에서 다른 extraction 방법과 비교한다. [McKague et al., 2025, InterPore Journal](https://doi.org/10.69631/g47x8w91).

우리 엔진에서 가져올 점은 다음과 같다.

- STEP geometry로 직접 모델링한 단순 channel은 CAD face/edge 기반으로 network를 만든다.
- 실제 porous solid는 micro-CT/voxel image에서 MAGNET 또는 PoreSpy 계열로 network를 추출한다.
- extracted network의 node·edge·pore radius·throat radius·surface area·connectivity를 원본 voxel과 함께 보존한다.
- 추출 결과가 물리적 관측인지 image segmentation에 따른 추정인지 metadata로 구분한다.

코드·도구: [PoreSpy GitHub](https://github.com/PMEAL/porespy), [OpenPNM GitHub](https://github.com/PMEAL/OpenPNM), [MAGNET article DOI](https://doi.org/10.69631/g47x8w91).

## 5.3 Differentiable pore network: 기공 형상 추정과 calibration을 gradient로 연결

McKague, Mehrnia, Sadeghi와 Gostick(2026)은 differentiable pore network를 사용해 porosimetry 및 permeability 자료에 맞춰 network parameter를 gradient 기반으로 최적화하는 접근을 제시했다. 논문은 약 1,000 pore 규모의 regular network와 13개 porous sample을 다루며, mercury intrusion porosimetry와 permeability 등의 유효 물성을 맞춘다. 보고된 계산은 GPU에서 약 21.5 min 수준이다. [McKague et al., 2026, Digital Discovery](https://doi.org/10.1039/D5DD00455A).

전달할 점은 geometry parameter와 transport parameter를 함께 추정하는 differentiable pipeline이다. CAD 또는 micro-CT가 없는 경우 porosity·permeability·MIP 곡선에 맞는 equivalent network를 만들 수 있다. 그러나 논문의 regular cubic topology는 arbitrary topology를 자동으로 알아낸 것이 아니다. 반응성 surface chemistry와 ALD conformality를 직접 검증한 것도 아니다. 따라서 이 방법은 **측정된 유효 물성에 맞는 equivalent network 생성**에 사용하고, topology가 관측된 사실인 것처럼 저장하지 않아야 한다.

## 5.4 실제 기공 형상을 쓰는 catalyst·biomass 모델

Fathiganjehlou 등(2024)은 catalyst microsphere 안에서 diffusion, chemical reaction, heat transfer를 결합한 pore network model을 연구했다. 10,000개 정도의 non-overlapping microsphere로 synthetic packed structure를 만들고, pore·throat transport와 반응을 계산했다. 모델은 analytic effectiveness factor와 비교해 calibration한다. synthetic geometry라는 점 때문에 실제 micro-CT topology에 대한 독립 검증과는 구분해야 한다. [Fathiganjehlou et al., 2024, Industrial & Engineering Chemistry Research](https://doi.org/10.1021/acs.iecr.4c00973).

2024년 Ni/Al\(_2\)O\(_3\) methane-synthesis catalyst의 pore-level 3-D lattice Boltzmann 연구는 약 200 µm 입자, 약 1 µm voxel-scale X-ray tomography geometry를 사용해 H\(_2\)/CO 반응과 mass transport를 계산했다. 600 K, 1 bar 등 조건에서 16 GPU로 약 23 h 계산이 필요할 정도로 고비용이다. 이 연구는 pore-resolved model을 검증·비교하는 고충실도 기준으로는 가치가 있지만, 실시간 setpoint search에 직접 넣기에는 비싸다. 내부 species concentration에 대한 독립 실험 profile은 not found. [A pore-level 3-D lattice Boltzmann simulation of mass transport and reaction in catalytic particles used for methane synthesis, 2024, International Journal of Heat and Mass Transfer](https://doi.org/10.1016/j.ijheatmasstransfer.2023.125025).

Sheehan, Trawicki와 Singer(2026)는 biomass char의 micro-CT 기하에서 internal pore, dead-end pore, surface pore를 구분하는 geometrically faithful pore network를 자동 생성하고 diffusion-reaction을 계산했다. 3-D pore-resolved CFD와 비교해 평균 concentration relative error 10% 미만, 실행시간은 수 초 수준 대 고비용 3-D CFD의 수 시간 수준을 보고했다. 다만 이 비교는 CFD를 reference로 한 수치 비교이지, 내부 반응물 농도의 독립 실험 검증은 아니다. [Sheehan, Trawicki & Singer, 2026, Fuel 407, 137294](https://doi.org/10.1016/j.fuel.2025.137294).

이 세 연구는 다음의 tiered solver 구조를 지지한다.

- Tier 1: 1-D variable-area finite-volume channel.
- Tier 2: extracted pore-network graph.
- Tier 3: 선택된 sub-volume에 대한 3-D LBM/CFD.
- Tier 4: 실험이 어려운 rarefied·surface-chemistry 기준 문제에 DSMC/kMC.

## 5.5 Ballistic view-factor와 DSMC surface chemistry

collisionless feature에서는 diffuse cosine-law wall emission을 사용해 surface-to-surface view factor를 계산할 수 있다. 표면 \(i\)에서 \(j\)로 가는 분자 flux의 기하학적 전달계수는

\[
F_{ij}=\frac{1}{A_i}\int_{A_i}\int_{A_j}
\frac{\cos\alpha_i\cos\alpha_j}{\pi r^2}
V_{ij}\,dA_j\,dA_i
\]

로 쓸 수 있다. \(V_{ij}\)는 두 표면 사이 line-of-sight visibility, \(r\)은 거리, \(\alpha_i,\alpha_j\)는 surface normal과 연결선 사이 각이다. 이는 diffuse molecular transport에서의 radiation view-factor와 유사한 구조다. 벽에서 반사된 분자 중 일부가 sticking하고 나머지는 재방출한다고 보면, 다중 반사와 coverage-dependent sticking을 연결할 수 있다. [Yook & Cho, 2026](https://doi.org/10.1116/6.0005424).

CVI의 fiber bundle에서도 유사한 gas-surface flux 문제가 발생한다. 2026년 forced-flow CVI 연구는 drift Maxwellian의 벽 입사 flux를 kinetic theory로 계산하고 DSMC와 비교했다. 표면 방향을 향하는 평균 기체 속도 \(u_n\), 분자 열속도 표준편차 \(\sigma=\sqrt{k_BT/m}\), 수밀도 \(n\)에 대해

\[
\Gamma_{\mathrm{wall}}
=n\left[
\sigma\phi\left(\frac{u_n}{\sigma}\right)
+u_n\Phi_N\left(\frac{u_n}{\sigma}\right)
\right]
\]

로 쓸 수 있다. \(\phi\)는 표준정규분포 density, \(\Phi_N\)은 표준정규 CDF다. \(u_n=0\)이면 \(\Gamma=n\sqrt{k_BT/(2\pi m)}\)가 된다. sticking flux는 \(\Gamma_{\mathrm{react}}=s\Gamma_{\mathrm{wall}}\)로 표현할 수 있다. [Spatial Surface Mass Flux on Confined Fibers: DSMC Validation of a Kinetic-Theory Model for Forced-Flow CVI Deposition, 2026, Journal of the American Ceramic Society](https://doi.org/10.1111/jace.70896).

이 연구는 local density·temperature·drift가 surface flux에 주는 영향을 보여준다. 대칭 형상에서는 표면 평균 flux가 단순 확산 모델처럼 보일 수 있어도 국소 위치별 deposition flux는 달라질 수 있다. 즉, 전체 평균 질량 증가만 맞는다고 local conformality가 검증된 것은 아니다.

Surface chemistry가 필요한 DSMC에는 Lauterbach, Fasoulas와 Pfeiffer(2025)의 PICLas 기반 framework가 있다. adsorption/desorption과 heterogeneous catalytic reaction을 DSMC 표면 chemistry로 연결하고, catalytic benchmark를 통해 확인한다. [Lauterbach et al., 2025, Computer Physics Communications 311, 109560](https://doi.org/10.1016/j.cpc.2025.109560). 관련 공개 solver는 [PICLas](https://github.com/piclas-framework/piclas), [SPARTA](https://github.com/sparta/sparta)다.

## 5.6 DVM·DUGKS·DSMC 중 무엇을 기준 solver로 쓸 것인가

Wang 등(2021)은 pore-scale rarefied gas flow에 대해 DVM, DUGKS, DSMC 계열 계산을 비교했다. Knudsen 수 약 0.0231–4.62의 범위에서 kinetic solver가 continuum Navier–Stokes만으로 놓칠 수 있는 효과를 계산한다. DVM과 DUGKS는 낮은 Reynolds 수의 rarefied pore flow에서 DSMC와 비교할 수 있는 deterministic reference를 제공한다. [Wang et al., 2021, Computers & Fluids](https://doi.org/10.1016/j.compfluid.2021.104932).

실용적인 선택은 다음과 같다.

- \(Kn\ll0.1\): FVM/FEM continuum diffusion 또는 convection-diffusion.
- transition regime, 낮은 속도, parameter sweep: DVM/DUGKS를 high-fidelity reference로 평가.
- free-molecular, 복잡한 wall collision, stochastic surface reaction: DSMC/ballistic Monte Carlo.
- ALD의 coverage-dependent chemistry: 별도 kMC 또는 microkinetic adapter.

DSMC는 고충실도 기준 모델로 유용하지만 statistical noise와 계산비용이 있고, 일반 생산 setpoint 탐색의 기본 solver로는 과할 수 있다.

# 6. Reactor supply coupling과 purge

## 6.1 Partial pressure waveform이 필요한 이유

MoCl\(_5\) CFD digital twin은 측정된 upstream absorbance를 inlet boundary waveform으로 변환했다. Static ALD 연구는 total pressure와 precursor partial pressure가 다를 수 있음을 보여줬다. 두 결과를 합치면, reactor adapter는 최소한 다음을 구분해야 한다.

- chamber total pressure \(p_{\mathrm{tot}}(t)\)
- precursor partial pressure \(p_A(t)\)
- co-reactant partial pressure \(p_B(t)\)
- carrier gas와 byproduct partial pressure
- valve state와 mass-flow controller command
- 실제 측정값인지, mass balance에서 계산한 값인지

QMS는 species-specific signal을 제공하지만 ion fragmentation, mass overlap, sampling-line delay, pressure dependence가 있다. 2026년 Ga\(_2\)O\(_3\) ALD QMS 연구는 residual oxidant와 incomplete purge, Ga desorption을 분석하고 multi-shot precursor injection으로 겹치는 신호를 분리하는 접근을 다룬다. [Choi et al., 2026, Applied Surface Science 724, 165604](https://www.sciencedirect.com/science/article/pii/S0169433226004565).

따라서 QMS signal을 곧바로 molar concentration으로 쓰지 말고 calibration, fragmentation matrix, line delay, sampling volume을 포함하는 observation model로 처리해야 한다. QMS를 쓰지 못하는 경우에도 chamber mass balance와 압력·유량 측정으로 posterior interval을 만들 수 있다.

## 6.2 Purge를 단일 residence time으로 축약할 때 생기는 실패

2025년 ethylene oxide sterilization의 100 routine-cycle 분석은 chamber gas analyzer와 pressure increment 기반 계산의 차이를 보여준다. gas analyzer probe의 EO concentration 평균은 약 390.9 mg L\(^{-1}\), pressure increment로 계산한 값은 약 292.7 mg L\(^{-1}\)였다. gas analyzer의 측정 불확실성은 약 63 mg L\(^{-1}\), pressure sensor는 약 2.7 mbar, temperature probe는 약 0.09 K, RH 측정은 약 3.83%로 보고됐다. pressure-derived concentration과 pressure increment의 상관은 \(R^2=0.832\)였다. [McEvoy et al., 2025, Biomedical Instrumentation & Technology 59(1), 99–107](https://doi.org/10.2345/0899-8205-59.1.99).

이 결과는 압력으로 계산한 concentration과 probe가 측정한 gas concentration이 서로 다른 관측량임을 분명히 한다. 전자는 주입된 sterilant inventory를 나타내고, 후자는 load uptake와 probe 위치에 따라 달라지는 chamber의 local gas 상태를 반영한다. probe 두 개의 상관도 약 0.35로 낮았으며, 실제 load·probe 위치에 따른 편차가 컸다.

우리 엔진의 purge validation에서는 다음 세 가지를 분리해야 한다.

1. reactor outlet 또는 chamber에서 측정한 residual precursor.
2. blind channel mouth와 내부의 residual gas.
3. 표면에서 재방출되는 adsorbed precursor 및 부산물.

한 개의 chamber pressure decay curve만 맞추고 channel 내부 purge가 검증됐다고 결론내리면 안 된다.

# 7. Reaction heat: 언제 별도 coupling이 필요한가

## 7.1 ALD porous substrate에서 측정·모델된 온도 excursion

Ping 등(2024)은 porous substrate ALD에서 반응열과 온도 변화를 계산했다. planar wafer의 한 cycle에서는 작은 온도 변화가 나타나지만, 표면적이 큰 porous substrate에서는 반응열이 중요해질 수 있음을 보여준다. NU-1000 등 높은 surface-area substrate에서는 TMA/H\(_2\)O half-cycle에 수십 °C 수준의 온도 변화가 관측·계산되는 사례를 다룬다. 논문은 열 측정의 시간해상도와 thermopile response가 실제 peak temperature를 놓칠 수 있다는 점도 논의한다. [Ping et al., 2024, Chemical Engineering Journal](https://doi.org/10.1016/j.cej.2023.147486).

Isitman 등(2026)은 trench-shaped ALD 구조에서 반응열을 포함한 thermal effect를 계산했다. thin-wall 조건에서 큰 국소 온도 상승과 coating-time 변화가 가능하다는 결과를 보고하지만, 이 모델은 convective flow 및 완전한 conjugate heat transfer를 생략한 수치 연구다. 실제 trench 내부 온도 profile로 독립 검증된 결과는 not found. [Isitman et al., 2026, Chemical Engineering Science](https://doi.org/10.1016/j.ces.2025.122683).

## 7.2 열 coupling을 켜야 하는 판정

열을 모든 surface reaction에 무조건 추가할 필요는 없다. 다음 중 하나라도 해당하면 coupled energy model을 검토한다.

- 반응 면적/고체 질량 비 \(a_s\)가 크고 substrate의 유효 열용량이 작다.
- 반응 엔탈피와 cycle당 site conversion으로 계산한 adiabatic temperature rise가 무시할 수 없다.
- 온도 변화가 Arrhenius rate \(k=Ae^{-E_a/(RT)}\), desorption, precursor decomposition을 유의하게 바꾼다.
- 국소 온도가 ALD window의 경계 또는 재료 허용온도에 접근한다.
- 실제 장비에서 wafer·powder·porous monolith의 온도 센서가 pulse에 동기화된 excursion을 관측한다.

간단한 screening 값은

\[
\Delta T_{\mathrm{ad}}\simeq
\frac{n_{\mathrm{reacted}}|\Delta H_r|}{m_sc_{p,s}}
\]

이다. 이것은 열손실이 없는 상한 추정이며 실제 온도 예측값이 아니다. 열전달이 빠른 두꺼운 wafer와 열용량이 작은 nanoparticle/porous monolith는 같은 반응열에서도 다른 결과를 낸다.

반응 속도의 온도 민감도는

\[
\frac{\partial\ln k}{\partial T}=\frac{E_a}{RT^2}
\]

로 평가할 수 있다. 예를 들어 \((E_a/RT^2)\Delta T\)가 충분히 커서 반응률을 수 % 이상 바꿀 수 있으면 열을 무시하기 어렵다. 10% 등 특정 문턱은 보편 표준이 아니라 엔진의 context-of-use에 맞춰 정해야 한다. pair-specific \(\Delta H_r\), \(E_a\), substrate thermal contact의 독립 uncertainty는 현재 조사에서 충분히 확보되지 않았으므로 not found로 기록한다.

# 8. 다른 산업의 독립 검증 사례

## 8.1 촉매 기공: adsorption·diffusion·surface reaction

촉매 분야는 porous particle 내부의 gas diffusion, adsorption, surface reaction, heat transfer를 오래 다뤄 왔다. 우리 엔진에 가장 유용한 것은 계수 자체보다 **독립 관측량과 모델 구조**다.

- Joshi 등(2022)은 mesoporous silica의 N\(_2\) transient uptake로 확산 trend를 얻었다. \(D_\tau\)를 실제 \(D\)와 구분해야 한다. [https://doi.org/10.1016/j.micromeso.2021.111627](https://doi.org/10.1016/j.micromeso.2021.111627)
- Fathiganjehlou 등(2024)은 pore network에서 intraparticle transport, reaction, heat를 함께 계산했다. [https://doi.org/10.1021/acs.iecr.4c00973](https://doi.org/10.1021/acs.iecr.4c00973)
- Ni/Al\(_2\)O\(_3\) 3-D LBM 연구는 실제 tomography geometry를 사용하지만 내부 species profile의 independent measurement는 not found. [https://doi.org/10.1016/j.ijheatmasstransfer.2023.125025](https://doi.org/10.1016/j.ijheatmasstransfer.2023.125025)
- PICLas catalytic surface chemistry 연구는 CO/O\(_2\)–Pd(111) 계열 반응을 TPD와 molecular-beam 실험 등과 비교해 surface chemistry/DSMC 연결을 검증한다. [Lauterbach et al., 2025](https://doi.org/10.1016/j.cpc.2025.109560).

촉매 분야의 중요한 경고는 single-site Langmuir–Hinshelwood 모델이 항상 충분하지 않다는 것이다. Razdan과 Bhan(2021)은 A + A → A\(_2\)처럼 단순한 반응에서도 adsorbate pair의 clustering/isolation을 무시하면 반응률과 rate-determining step을 잘못 예측할 수 있음을 보였다. 그들의 first-order site-ensemble model은 kMC와 비교해 이러한 현상을 설명한다. [Razdan & Bhan, 2021, PNAS 118(8), e2019055118](https://doi.org/10.1073/pnas.2019055118).

이 결과를 모든 ALD chemistry에 그대로 적용할 수는 없다. self-limiting ALD half-reaction은 특정 surface termination에 대해 단순 평균 coverage 모델로 충분할 수 있다. 그러나 두 개 이상의 인접 site를 요구하는 반응, lateral adsorbate interaction, surface diffusion, nucleation island가 중요한 경우에는 single-site 평균장 가정이 실패할 수 있다. 따라서 engine adapter는 single-site model을 기본값으로 하더라도 multi-site/kMC 모델을 선택할 수 있는 capability flag를 가져야 한다.

## 8.2 건조·흡습 재료: dynamic sorption과 내부 농도 profile

Frandsen 등(2025)은 mineral 및 bio-based building material 12종에 대해 Dynamic Dewpoint Isotherm(DDI)으로 비평형 adsorption/desorption을 측정했다. 14개 cycle의 adsorption–desorption isotherm을 만들고, 10–90% RH, 23 °C, 150 mL min\(^{-1}\) 조건에서 반복성을 확인했다. 장비 RH 정확도는 약 ±0.5% RH, 정밀도 ±0.3% RH다. [Frandsen et al., 2025, Materials and Structures 58, 180](https://doi.org/10.1617/s11527-024-02500-0).

이 연구에서 DDI와 equilibrium DVS는 apparent equilibrium에서는 유사한 storage capacity를 보였지만, 90% RH 이상에서 capillary effect가 나타나는 영역은 비평형 DDI가 equilibrium DVS보다 9–12% 낮은 moisture content를 보였다. 일부 hydrophobic material과 권장 sample mass보다 작은 sample은 DDI measurement가 불안정했다. 즉, sorption isotherm 하나로 모든 시간 의존 저장량을 대체하면 안 된다.

우리 엔진에 이전할 점은 다음과 같다.

- adsorption/desorption history를 하나의 equilibrium curve로 없애지 않는다.
- state variable에 이전 cycle과 내부 수분 저장 상태를 보존한다.
- measurement method와 sample mass, RH range, temperature를 물성 데이터와 함께 저장한다.
- equilibrium과 non-equilibrium data를 같은 target으로 취급하지 않는다.

2026년 Chaudhry와 Huisman의 \(^{23}\)Na-MRI porous evaporation 연구는 더 직접적인 spatial validation 후보를 제공한다. F36 sand의 intrinsic permeability는 \(7.83\times10^{-12}\) m\(^2\), W3는 \(3.2\times10^{-14}\) m\(^2\)로 약 두 자릿수 차이가 난다. F36에서는 surface enrichment 뒤 downward-moving concentration plume이 나타났고, W3에서는 얕은 표면 부근에 6 mol L\(^{-1}\)을 넘는 NaCl 농축이 나타났다. MRI는 약 1 mm spatial resolution을 사용하고, F36의 Na concentration uncertainty는 대략 10% 수준으로 추정됐다. [Chaudhry & Huisman, 2026, Water Resources Research](https://doi.org/10.1029/2025WR041207).

이 데이터는 18.5 MB 공개 dataset으로 제공되며, sand properties, Na calibration, MRI images, mass-balance data와 processing file을 포함한다. [DaRUS dataset DOI 10.18419/DARUS-6478](https://doi.org/10.18419/DARUS-6478). 이는 ALD gas adsorption의 물성 검증 자료는 아니지만, **시간변화 경계 flux·내부 농도 profile·질량수지·영상 calibration**을 독립 검증하는 좋은 cross-domain 사례다.

## 8.3 의료기기 멸균 lumen: penetration과 purge 검증

EO sterilization은 길고 좁은 lumen의 gas penetration, load uptake, humidity, purge를 다루므로 geometry와 time-varying supply 측면에서 유사하다. McEvoy 등(2025)은 100 routine cycle의 EO concentration, temperature, RH를 추적하고 gas analyzer와 pressure-increment 계산을 비교했다. 측정 probe는 chamber 내 위치와 load uptake에 따라 달라지는 local gas concentration을 보고, pressure-derived value는 주입량에 가까운 값을 보고했다. [McEvoy et al., 2025, Biomedical Instrumentation & Technology](https://doi.org/10.2345/0899-8205-59.1.99).

이 사례에서 이전할 것은 EO의 화학 계수가 아니라 다음 검증 설계다.

- lumen 입구와 원위부를 별도 관측 위치로 둔다.
- chamber total pressure와 실제 sterilant concentration을 분리한다.
- process challenge device(PCD) 또는 biological indicator(BI)를 geometry의 worst-case 위치에 배치한다.
- purge를 chamber에서의 gas clearance와 lumen 내부 잔류량으로 나눠 검증한다.
- routine cycle의 SPC를 이용해 drift와 batch variability를 감시한다.

2021–2026년 공개 문헌에서 긴 lumen 내부의 time-resolved EO 또는 VHP concentration profile을 3-D CFD와 함께 제공하는 독립 raw dataset은 not found. BI endpoint 결과만으로 내부 concentration-time history나 ALD sticking coefficient를 추정하면 안 된다. ISO 11135:2014는 EO sterilization process의 development, validation, routine control을 다루며, process parameters와 BI/PCD의 사용을 구분한다. [ISO 11135:2014 official page](https://www.iso.org/standard/56137.html).

# 9. Operations research·control·statistics·machine learning의 최근 접근

## 9.1 Bayesian optimization: setpoint search는 physics model 위에 얹는다

Kim 등(2024)은 TiO\(_2\) ALD 공정에서 Bayesian optimization software를 사용해 single objective process optimization을 수행했다. 초기 Latin-hypercube design과 BO iteration을 통해 공정 parameter를 탐색했다. 보고된 optimum이 일부 parameter의 search boundary에 놓이는 결과는 탐색범위를 넓히거나 objective와 제약을 다시 정의해야 할 수 있음을 보여준다. [Kim et al., 2024, Materials 17(20), 5019](https://doi.org/10.3390/ma17205019).

우리 엔진의 BO objective는 예를 들어

\[
\min_{\mathbf u}
\;w_t(t_{\mathrm{dose}}+t_{\mathrm{purge}})
+w_pN_{\mathrm{precursor}}
+w_eE_{\mathrm{energy}}
+w_rP(\mathrm{residual}>c_{\mathrm{lim}})
\]

subject to

\[
P\left(\theta_{\min}(x)\ge\theta_{\mathrm{target}}\right)\ge1-\alpha,
\qquad
P\left(c_{\mathrm{residual}}(x)\le c_{\mathrm{lim}}\right)\ge1-\alpha
\]

로 둘 수 있다. 여기서 \(\mathbf u\)는 pulse, purge, flow, pressure, temperature 등 조작변수다. 이는 이 보고서에서 제안하는 엔진 objective이며 특정 논문이 그대로 사용한 식은 아니다.

중요한 설계 원칙은 **BO가 physics feasibility를 대신하지 않게 하는 것**이다. 표면 passivation이나 평균 GPC 하나만 최적화하면 깊이별 conformality, 잔류 부산물, 비의도 CVD, purge 불충분을 놓칠 수 있다. 먼저 물리 모델로 불가능한 조건을 제외하고, BO는 남은 feasible region에서 계산비용이 큰 후보를 고르는 데 쓴다.

## 9.2 Cyclic adsorption의 differentiable programming

Glover, Papathanasiou와 Pini(2026)는 cyclic adsorption process에 differentiable programming을 적용해 반복 cycle의 steady-state 계산과 최적화를 가속하는 접근을 제시했다. PSA는 ALD와 화학계가 다르지만, pulse·purge·regeneration을 반복하고 cycle history가 다음 cycle의 초기조건을 바꾸는 구조가 유사하다. [Glover et al., 2026, ESCAPE 36](https://doi.org/10.1016/B978-0-443-28824-1.50312-4).

전달할 점은 cycle map

\[
\mathbf x_{k+1}=\mathcal F(\mathbf x_k,\mathbf u_k,\boldsymbol\theta)
\]

의 gradient를 이용해 반복 공정의 setpoint를 최적화하는 것이다. ALD는 첫 cycle만 계산하는 것이 아니라 표면 termination·nucleation·residual state가 cycle마다 바뀔 수 있으므로, exact state restore와 differentiable cycle map이 유용할 수 있다. 다만 PSA의 1-D cyclic model을 ALD chemistry에 그대로 적용하는 것은 불가하다.

## 9.3 Bayesian calibration과 model discrepancy

Schenk와 Romero(2026)의 ACBICI framework는 복잡하고 data-scarce한 모델의 Bayesian calibration을 다룬다. Arcones와 Weiser(2026)는 measurement noise와 model-form uncertainty를 calibration에 포함하는 방법을 다룬다. [Schenk & Romero, 2026, ACBICI framework](https://doi.org/10.5281/zenodo.22811354), [Arcones & Weiser, 2026, Reliability Engineering & System Safety](https://doi.org/10.1016/j.ress.2026.112832).

기본 관측 모델은

\[
y_{\mathrm{obs}}(x,t)
=f(x,t;\boldsymbol\theta,\mathbf u)
+\delta(x,t)+\epsilon
\]

로 쓸 수 있다. \(\boldsymbol\theta\)는 물리 parameter, \(\delta\)는 model discrepancy, \(\epsilon\)은 measurement noise다. 이 셋을 구분하지 않으면 모델이 틀린 부분을 sticking coefficient나 diffusivity를 조정해 억지로 맞추게 된다.

예를 들어 하나의 terminal film thickness만으로 \(S_0\), \(D_{\mathrm{eff}}\), site density, desorption을 동시에 추정하면 parameter confounding이 발생한다. 반면 다음 관측량을 함께 사용하면 식별성이 좋아질 수 있다.

- inlet/outlet precursor partial-pressure transient
- depth-resolved film thickness 또는 coverage
- total mass uptake / QCM
- purge tail / QMS signal
- wafer 또는 porous solid temperature
- 여러 온도·압력·pulse duration에서의 profile

이때 calibration data와 validation data는 geometry·temperature·dose 조건별로 사전에 분리해야 한다.

## 9.4 Robust optimal experimental design

Denis 등(2026)의 robust optimal experimental design은 parameter identifiability를 위해 overall mean squared estimation error를 기준으로 실험 조건을 고르는 방법을 제시한다. [Denis et al., 2026, Reliability Engineering & System Safety](https://doi.org/10.1016/j.ress.2026.112804).

전통적인 local Fisher information matrix는

\[
F(\boldsymbol\theta;\mathbf d)
=J(\boldsymbol\theta;\mathbf d)^T
\Sigma_y^{-1}
J(\boldsymbol\theta;\mathbf d)
\]

로 쓸 수 있다. \(J=\partial f/\partial\boldsymbol\theta\), \(\Sigma_y\)는 측정 noise covariance, \(\mathbf d\)는 실험 설계다. D-optimal design은 \(\log\det(F+\Sigma_{\theta,0}^{-1})\)를 크게 만드는 방향으로 parameter uncertainty를 줄인다. 하지만 local linearization과 prior point에 민감할 수 있다. Robust OMSE 계열은 parameter uncertainty와 measurement noise를 고려해 실험 조건을 선택하는 대안이다.

우리 실험에서는 다음 조건을 일부러 분리해서 설계하는 편이 좋다.

- sticking: 온도·초기 dose를 바꾸고 초기 uptake와 초기 depth profile을 측정
- diffusion: channel length·width·pressure·carrier gas를 바꾸고 깊이별 profile을 측정
- desorption/purge: pulse 종료 후 QMS/optical residual trace를 높은 시간해상도로 측정
- heat: surface area/solid mass ratio와 pulse rate를 바꾸고 시간분해 온도 측정

## 9.5 Operator learning과 surrogate model

Li 등(2021)의 Fourier Neural Operator(FNO)는 parameterized PDE solution operator를 학습하는 방법을 제시했다. Lu 등(2021)의 physics-informed DeepONet은 parametric PDE solution operator를 branch/trunk network로 표현한다. [Li et al., 2021, ICLR](https://openreview.net/forum?id=c8P9NQVtmnO), [Lu et al., 2021, Science Advances](https://doi.org/10.1126/sciadv.abi8605).

이 방법들은 같은 geometry family에서 많은 setpoint 후보를 계산할 때 surrogate로 유용하다. 그러나 arbitrary topology, 새로운 precursor chemistry, transition-to-ballistic regime, 강한 surface reaction처럼 training distribution 밖으로 나가면 오차가 커질 수 있다. 따라서 surrogate는 validated solver의 대체물이 아니라 **검증된 범위 안에서 candidate search를 가속하는 계층**으로 둔다.

## 9.6 과학 문헌에서 process parameter를 추출하는 데이터 인프라

Kim, Kim과 Park(2026)은 ALD 문헌 1,050편에서 deposited material, precursor, co-reactant, deposition temperature, GPC, chamber pressure, pulse time, purge time의 8개 field를 LLM으로 추출한 공개 데이터베이스를 배포했다. 597편에서 최소 하나의 값을 얻어 3,884 article-field rows, 5,565 atomic values를 만들었다. provenance span은 93.9%가 source article에서 다시 찾아졌고, 75.5%는 verbatim 또는 숫자+단위 형태로 일치했다. [ALD process parameter database v2.9, Zenodo, 2026](https://doi.org/10.5281/zenodo.23027494).

이 데이터셋은 process time, pressure, GPC 등의 literature prior를 만드는 데 유용하지만, sticking coefficient, site density, precursor-specific diffusion coefficient, reaction enthalpy를 포함하는 완전한 물성 DB는 아니다. 또한 extraction pipeline은 Kelvin-to-Celsius conversion, chemical alias, chemical formula 숫자 parsing 등의 오류를 수정해야 했고, 초기 gold-standard DOI pairing에도 23개 article의 off-by-one 문제가 있었다. 재실행한 open-weight model의 micro-F1은 62.2%로 보고됐다. 이 결과는 LLM-extracted values를 그대로 ground truth로 쓰면 안 된다는 실제 사례다. [Pipeline v2.9](https://doi.org/10.5281/zenodo.23027495).

Sadruddin 등(2026)은 ZnO/IGZO ALD 문헌에 대해 agentic AI workflow를 사용해 structured information extraction을 연구했다. [Sadruddin et al., 2026, JVST A](https://doi.org/10.1116/6.0005366). 우리 research library는 다음 필드를 함께 저장해야 한다.

- value, unit, temperature, pressure, precursor, co-reactant, surface termination
- measurement method와 instrument
- geometry, aspect ratio, pore diameter, tortuosity
- measured / derived / fitted / assumed 분류
- uncertainty interval, replicate count, calibration data
- exact source DOI, page/table/figure, text span, dataset DOI
- extraction model과 manual verification state

# 10. 우리 엔진에 이전할 것과 이전하지 말아야 할 것

| 인접 분야의 방법 | 이전할 가치가 있는 부분 | 그대로 이전하면 안 되는 부분 |
|---|---|---|
| ALD static/stop-flow | finite precursor inventory, time-varying partial-pressure boundary, dose와 exposure 구분 | 특정 DEZ·TEOS 조건의 pulse time을 다른 reactor에 직접 복사 |
| ALD ballistic feature model | view-factor transport, diffuse cosine wall collision, coverage-dependent sticking | collisionless 가정을 모든 \(Kn\)에 사용 |
| Catalyst PNM | pore-body/throat graph, node mass balance, reaction sink, heat coupling | catalyst pellet의 effective diffusivity와 Thiele 계수를 ALD precursor에 그대로 사용 |
| Catalyst kMC/site ensemble | multi-site reaction, coverage correlation, lateral interaction을 별도 model로 표현 | 모든 ALD surface에 kMC가 필요하다고 가정 |
| CVI/DSMC | rarefied gas-wall flux, non-equilibrium molecular transport | CVI의 deposition chemistry와 coefficient를 ALD에 직접 이식 |
| Porous drying | time-varying storage, hysteresis, 내부 profile·mass balance 동시 검증 | liquid capillary flow·moisture diffusivity를 gas-phase ALD에 대입 |
| EO sterilization | long-lumen penetration, local residual concentration, PCD/BI endpoint, process SPC | EO lethality·humidity parameter를 ALD surface reaction으로 변환 |
| Bayesian optimization | expensive candidate search, multi-objective cost/quality trade-off | single objective만 최적화해 conformality·purge·byproduct를 무시 |
| Operator learning | validated PDE family 안에서 빠른 surrogate | training domain 밖의 geometry·chemistry·Kn 영역에 무검증 extrapolation |

# 11. 권장 검증 세트

현재 엔진의 검증은 **독립 물성 측정, 독립 geometry profile, 독립 process boundary, cross-industry transport**를 분리해 설계해야 한다. 한 데이터셋으로 모든 것을 calibration한 뒤 같은 데이터를 validation이라고 부르면 안 된다.

## 11.1 Tier A: 기존 blind-channel 모델의 직접 검증

| 검증 대상 | 권장 공개 사례 | 측정·관측량 | 엔진에서 확인할 것 |
|---|---|---|---|
| 일정 단면·매우 높은 AR | Haimi et al. 2026 ZnO LHAR | 500 nm × 5 mm, 125/200/250 °C, depth-resolved thickness profile, DEZ dose | profile shape, \(PD_{50\%}\), saturation depth, 온도별 model validity |
| 입자형 porous substrate | Gonsalves et al. 2026 Pt/alumina spheres | 1–2.5 mm sphere, 9.9–11.7 nm pore, ICP-OES loading, LEIS distribution | transition Kn, high Thiele, spherical diffusion geometry |
| finite supply / stop-flow | Kang et al. 2026 static ALD; 2026 TiO\(_2\) stop-flow macroporous Si | pressure history, dose, hold time, mass gain, infiltration depth | chamber inventory와 feature depletion coupling |
| reactor inlet transient | Alghamdi et al. 2026 MoCl\(_5\) | high-speed absorbance, residence time, flow/pressure waveform | time-varying inlet boundary와 reactor washout |

## 11.2 Tier B: 임의 topology와 solver 선택 검증

| 검증 대상 | 권장 사례 | 검증 방식 | 주의 |
|---|---|---|---|
| pore graph extraction | MAGNET + micro-CT | extracted network의 porosity, throat distribution, connectivity를 voxel geometry와 비교 | segmentation uncertainty 기록 |
| graph diffusion-reaction | Sheehan et al. 2026 biomass char | graph prediction과 3-D pore-resolved CFD 비교 | numerical cross-validation이지 실험 validation 아님 |
| pore-resolved reference | Ni/Al\(_2\)O\(_3\) LBM 2024 | 3-D LBM과 network solver의 local concentration/flux 비교 | 계산비용 큼, 공개 raw voxel data not found |
| rarefied flow | Wang et al. 2021 DVM/DUGKS/DSMC | Kn 0.0231–4.62에서 solver 비교 | 표면 반응 계수는 별도 필요 |
| ballistic feature | Yook & Cho 2026 | view-factor model과 실험 GPC trend 비교 | free-molecular domain 중심 |

## 11.3 Tier C: 열·공급·purge 검증

1. reactor inlet waveform: MoCl\(_5\) high-speed absorption을 사용해 \(p_A(t)\) boundary의 time constant와 delay를 검증한다.
2. finite supply: static ALD의 DEZ/TEOS pressure history와 mass gain으로 chamber inventory와 feature consumption을 검증한다.
3. purge tail: QMS 또는 species-specific optical measurement로 residual precursor·oxidant·byproduct를 검증한다.
4. heat: porous substrate pulse-synchronous temperature measurement를 별도 실험으로 확보한다. 2024 porous substrate model과 2026 trench thermal model은 solver structure reference이지 우리 geometry의 independent temperature validation은 아니다.
5. uncertainty: 각 실험의 sensor calibration, time response, spatial resolution, sample-to-sample variability를 likelihood에 반영한다.

## 11.4 Tier D: cross-industry validation

- porous drying: Frandsen et al. 2025 DDI의 12-material cyclic sorption response surface를 저장·hysteresis state model에 사용한다.
- porous evaporation: Chaudhry & Huisman 2026 \(^{23}\)Na-MRI와 DaRUS raw dataset으로 mass balance와 depth profile을 검증한다.
- sterilization: McEvoy et al. 2025의 100 EO cycle process data로 chamber supply·probe variability·SPC를 검증한다. long-lumen internal time-resolved concentration dataset은 not found이므로 별도 실험이 필요하다.
- catalyst: PICLas/Pd(111)와 catalyst pore network 자료로 surface kinetics 및 graph transport adapter를 각각 검증한다.

## 11.5 Calibration과 validation 분리

권장 분리 규칙은 다음과 같다.

- Calibration: 하나의 geometry와 일부 온도·dose 조건으로 \(S_0,D,k_d,\Gamma_{\max}\)를 추정.
- Internal validation: calibration과 같은 geometry에서 다른 pulse duration·pressure·purge.
- Geometry holdout: channel length, width, taper, branch topology를 바꾼 profile.
- Chemistry holdout: 다른 precursor/co-reactant pair.
- Regime holdout: continuum에서 transition으로 이동하는 압력 조건.
- External validation: catalyst/drying/sterilization dataset은 같은 parameter를 공유하지 않고 transport architecture의 외부 검증에 사용.

사전 tolerance는 intended use에 따라 정해야 한다. ASME V&V 20은 CFD·heat-transfer simulation의 verification/validation과 experimental uncertainty를 다루고, ASME V&V 40은 computational model의 credibility를 context-of-use와 risk에 맞춰 판단하는 원칙을 제공한다. 모든 ALD conformality model에 적용되는 보편적인 ±x% 허용오차는 not found. [ASME V&V 20](https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer), [ASME V&V 40](https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices).

# 12. 구현 우선순위

현재 엔진의 범위와 검증 공백을 기준으로 권장 순서는 다음과 같다.

1. **Species-resolved reactor boundary**: total pressure와 precursor partial pressure를 분리하고 \(p_A(t)\), \(p_B(t)\), carrier/byproduct를 저장한다.
2. **Variable-area 1-D FVM**: \(A(x)\), \(P(x)\), \(D_{\mathrm{eff}}(x)\)를 허용해 taper·constriction·blind-end를 처리한다.
3. **Surface-state model with provenance**: measured/fitted/assumed parameter를 구분하고 posterior interval을 저장한다.
4. **Graph PNM adapter**: branching·dead-end·pore network를 graph로 표현하고 node mass balance를 보존한다.
5. **Knudsen/transition solver selector**: \(Kn\), \(\Phi\), geometry를 기준으로 FVM·DVM·ballistic/DSMC reference를 선택한다.
6. **Purge state**: chamber washout, channel diffusion, surface desorption을 분리해 잔류량 기준으로 종료시간을 제안한다.
7. **Optional reaction heat**: \(\Delta H_r\), solid heat capacity, thermal contact가 확보된 process에서만 활성화한다.
8. **Bayesian calibration + robust OED**: 계수 posterior와 model discrepancy를 함께 추정하고 다음 실험의 정보량을 계산한다.
9. **Surrogate / BO**: 검증된 solver 범위에서만 candidate search를 가속한다.
10. **Independent validation ledger**: 각 dataset의 calibration/validation 사용 여부, geometry, measurement uncertainty, prior tolerance를 기록한다.

가장 먼저 해야 할 일은 3-D arbitrary surface solver를 추가하는 것이 아니라 Haimi 2026 LHAR profile을 독립 holdout으로 삼아 기존 constant-cross-section 모델이 어디까지 맞고 어디서 실패하는지 정량화하는 것이다. 그 다음 static ALD와 MoCl\(_5\) transient data로 supply coupling을 검증하고, 그 이후 graph·ballistic 모델을 추가하는 편이 위험이 적다.

# 13. 최종 요약: 이 관점이 우리 사례를 어떻게 바꾸는가

| 우리 사례에 대한 변경 | 근거 자료 |
|---|---|
| 고정 inlet 농도 대신 reactor inventory와 \(p_A(t)\) waveform을 feature solver에 전달 | Kang et al. 2026 static ALD https://doi.org/10.1021/acs.chemmater.6c01186 ; Alghamdi et al. 2026 https://doi.org/10.1016/j.dche.2026.100304 |
| exposure dose와 pulse duration을 분리해 저장 | 2026 stop-flow TiO\(_2\) macroporous silicon https://doi.org/10.1116/6.0005762 ; Vogt et al. 2025 https://doi.org/10.1116/6.0004702 |
| blind channel profile의 독립 검증에 2026 ZnO LHAR data를 우선 사용 | Haimi et al. 2026 https://doi.org/10.1116/6.0004982 ; Zenodo https://doi.org/10.5281/zenodo.15056673 |
| \(S_0\)와 \(D\)를 보편 상수로 취급하지 않고 measured/fitted/assumed 및 uncertainty로 구분 | Haimi et al. 2026 https://doi.org/10.1116/6.0004982 ; Gonsalves et al. 2026 https://doi.org/10.1039/D5LF00395D ; Joshi et al. 2022 https://doi.org/10.1016/j.micromeso.2021.111627 |
| arbitrary topology를 micro-CT→MAGNET/PNM graph로 확장 | McKague et al. 2025 https://doi.org/10.69631/g47x8w91 ; Sheehan et al. 2026 https://doi.org/10.1016/j.fuel.2025.137294 |
| 높은 Kn·방향성에서는 ballistic/DVM/DSMC를 기준 solver로 사용 | Yook & Cho 2026 https://doi.org/10.1116/6.0005424 ; Wang et al. 2021 https://doi.org/10.1016/j.compfluid.2021.104932 ; Lauterbach et al. 2025 https://doi.org/10.1016/j.cpc.2025.109560 |
| heat coupling은 모든 process에 강제하지 않고 surface area·열용량·Arrhenius sensitivity로 활성화 | Ping et al. 2024 https://doi.org/10.1016/j.cej.2023.147486 ; Isitman et al. 2026 https://doi.org/10.1016/j.ces.2025.122683 |
| drying·sterilization 데이터를 chemistry coefficient가 아니라 transport·history·measurement validation에 사용 | Frandsen et al. 2025 https://doi.org/10.1617/s11527-024-02500-0 ; Chaudhry & Huisman 2026 https://doi.org/10.1029/2025WR041207 ; DaRUS https://doi.org/10.18419/DARUS-6478 ; McEvoy et al. 2025 https://doi.org/10.2345/0899-8205-59.1.99 |
| 모델 적합값과 측정오차를 분리해 Bayesian calibration 및 robust experiment design 수행 | Schenk & Romero 2026 https://doi.org/10.5281/zenodo.22811354 ; Arcones & Weiser 2026 https://doi.org/10.1016/j.ress.2026.112832 ; Denis et al. 2026 https://doi.org/10.1016/j.ress.2026.112804 |
| literature extraction은 provenance span과 human gold benchmark를 함께 저장 | Kim et al. 2026 ALD DB https://doi.org/10.5281/zenodo.23027494 ; extraction pipeline https://doi.org/10.5281/zenodo.23027495 |

# 14. 참고문헌 및 원문 URL

아래 URL은 보고서에서 사용한 주요 1차 논문, 데이터셋, 표준 및 공개 코드다. 각 연구의 모델 범위와 관측량은 본문에서 설명한 것처럼 구분해야 한다.

1. Kang et al. (2026), “Static Atomic Layer Deposition for Enhanced Precursor Infiltration in Porous Materials,” Chemistry of Materials. https://doi.org/10.1021/acs.chemmater.6c01186
2. Alghamdi et al. (2026), “A CFD-based digital twin framework for transient MoCl5 transport in an experimental atomic layer deposition process,” Digital Chemical Engineering. https://doi.org/10.1016/j.dche.2026.100304
3. Yook & Cho (2026), “Integrated feature-scale simulation framework for atomic layer deposition incorporating transient transport and kinetics,” Journal of Vacuum Science & Technology A. https://doi.org/10.1116/6.0005424
4. Haimi et al. (2026), “Saturation profile based conformality analysis for atomic layer deposition: ZnO in lateral high-aspect-ratio channels,” Journal of Vacuum Science & Technology A. https://doi.org/10.1116/6.0004982
5. Haimi et al. (2025/2026), ALD saturation profile open data. https://doi.org/10.5281/zenodo.15056673
6. “Dose- and exposure-controlled stop-flow atomic layer deposition of TiO2 in deep macroporous silicon” (2026), Journal of Vacuum Science & Technology A. https://doi.org/10.1116/6.0005762
7. Gonsalves et al. (2026), “From egg-shell to uniform distribution of platinum by atomic layer deposition on mesoporous alumina spheres: experiments and modeling,” RSC Applied Interfaces. https://doi.org/10.1039/D5LF00395D
8. Vogt et al. (2025), “Modeling diffusion and depletion in high-aspect-ratio atomic layer deposition processes: Process parameters and manufacturing impacts,” Journal of Vacuum Science & Technology A. https://doi.org/10.1116/6.0004702
9. “Multiscale computational fluid dynamics modelling of spatial atomic layer deposition on porous lithium-ion battery electrodes” (2023), Chemical Engineering Journal. https://doi.org/10.1016/j.cej.2023.145240
10. Li et al. (2026), “Kinetic Monte Carlo Multiscale Simulation of Atomic Layer Deposition in High-Aspect-Ratio Nanochannels,” Coatings 16(8), 898. https://doi.org/10.3390/coatings16080898
11. Ping et al. (2024), “Numerical simulation of the temperature excursions of porous substrates during atomic layer deposition,” Chemical Engineering Journal. https://doi.org/10.1016/j.cej.2023.147486
12. Isitman et al. (2026), “Modeling thermal effects in atomic layer deposition for trench-shaped structures,” Chemical Engineering Science. https://doi.org/10.1016/j.ces.2025.122683
13. “Spatial Surface Mass Flux on Confined Fibers: DSMC Validation of a Kinetic-Theory Model for Forced-Flow CVI Deposition” (2026), Journal of the American Ceramic Society. https://doi.org/10.1111/jace.70896
14. Wang et al. (2021), “Computational methods for pore-scale simulation of rarefied gas flow,” Computers & Fluids. https://doi.org/10.1016/j.compfluid.2021.104932
15. Lauterbach, Fasoulas & Pfeiffer (2025), “Modeling of heterogeneous catalytic reactions with the simulation tool PICLas,” Computer Physics Communications 311, 109560. https://doi.org/10.1016/j.cpc.2025.109560
16. Razdan & Bhan (2021), “Kinetic description of site ensembles on catalytic surfaces,” Proceedings of the National Academy of Sciences 118(8), e2019055118. https://doi.org/10.1073/pnas.2019055118
17. Fathiganjehlou et al. (2024), “Pore Network Modeling of Intraparticle Transport Phenomena Accompanied by Chemical Reactions,” Industrial & Engineering Chemistry Research. https://doi.org/10.1021/acs.iecr.4c00973
18. “A pore-level 3-D lattice Boltzmann simulation of mass transport and reaction in catalytic particles used for methane synthesis” (2024), International Journal of Heat and Mass Transfer. https://doi.org/10.1016/j.ijheatmasstransfer.2023.125025
19. Sheehan, Trawicki & Singer (2026), “An Automated, geometrically faithful pore network model for diffusion and reaction in biomass char,” Fuel 407, 137294. https://doi.org/10.1016/j.fuel.2025.137294
20. McKague et al. (2025), “MAGNET: Medial Axis Guided Network Extraction Tool,” InterPore Journal. https://doi.org/10.69631/g47x8w91
21. McKague et al. (2026), “A fully differentiable pore network for digital reconstruction of porous media,” Digital Discovery. https://doi.org/10.1039/D5DD00455A
22. Joshi et al. (2022), “Transient uptake measurements with a physisorption instrument: Trends in gas-phase diffusivities within mesoporous materials,” Microporous and Mesoporous Materials 330, 111627. https://doi.org/10.1016/j.micromeso.2021.111627
23. Frandsen et al. (2025), “Water vapour sorption in twelve mineral and bio-based building materials measured by the Dynamic Dewpoint Isotherm (DDI) method,” Materials and Structures 58, 180. https://doi.org/10.1617/s11527-024-02500-0
24. Chaudhry & Huisman (2026), “Non-Invasive Imaging of Solute Redistribution Below Evaporating Surfaces Using 23Na-MRI,” Water Resources Research. https://doi.org/10.1029/2025WR041207
25. Chaudhry & Huisman (2026), experimental data for saline water evaporation in heterogeneous porous media and 23Na-MRI. https://doi.org/10.18419/DARUS-6478
26. McEvoy, Cooke, Maksimovic & Howell (2025), “Parametric Process Control for Ethylene Oxide Sterilization: Data-Driven Release,” Biomedical Instrumentation & Technology 59(1), 99–107. https://doi.org/10.2345/0899-8205-59.1.99
27. Choi et al. (2026), in-situ quadrupole mass spectrometry study of Ga2O3 ALD, Applied Surface Science 724, 165604. https://www.sciencedirect.com/science/article/pii/S0169433226004565
28. Kim et al. (2024), “Leveraging Bayesian Optimization Software for Atomic Layer Deposition: Single-Objective Optimization of TiO2 Layers,” Materials 17(20), 5019. https://doi.org/10.3390/ma17205019
29. Glover, Papathanasiou & Pini (2026), “Differentiable Programming for Cyclic Adsorption Processes,” ESCAPE 36. https://doi.org/10.1016/B978-0-443-28824-1.50312-4
30. Li et al. (2021), “Fourier Neural Operator for Parametric Partial Differential Equations,” ICLR. https://openreview.net/forum?id=c8P9NQVtmnO
31. Lu et al. (2021), “Learning the solution operator of parametric partial differential equations with physics-informed DeepONets,” Science Advances. https://doi.org/10.1126/sciadv.abi8605
32. Schenk & Romero (2026), “A Framework for the Bayesian Calibration of Complex and Data-Scarce Models in Applied Sciences,” ACBICI. https://doi.org/10.5281/zenodo.22811354
33. Arcones & Weiser (2026), “Embedded model form uncertainty quantification with measurement noise for Bayesian model calibration,” Reliability Engineering & System Safety. https://doi.org/10.1016/j.ress.2026.112832
34. Denis et al. (2026), “Robust optimal experimental design for identifiability using the overall mean squared estimation error,” Reliability Engineering & System Safety. https://doi.org/10.1016/j.ress.2026.112804
35. Kim, Kim & Park (2026), ALD process parameter database v2.9. https://doi.org/10.5281/zenodo.23027494
36. Kim, Kim & Park (2026), full-text extraction pipeline for ALD process parameters v2.9. https://doi.org/10.5281/zenodo.23027495
37. Sadruddin et al. (2026), “Designing an agentic AI workflow for structured information extraction from scientific text: A case study on atomic layer deposition of ZnO and IGZO,” Journal of Vacuum Science & Technology A. https://doi.org/10.1116/6.0005366
38. ASME V&V 20, Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer
39. ASME V&V 40, Assessing Credibility of Computational Modeling through Verification and Validation: Application to Medical Devices. https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices
40. ISO 11135:2014, Sterilization of health-care products — Ethylene oxide — Requirements for the development, validation and routine control of a sterilization process for medical devices. https://www.iso.org/standard/56137.html
41. PoreSpy source code. https://github.com/PMEAL/porespy
42. OpenPNM source code. https://github.com/PMEAL/OpenPNM
43. PICLas source code. https://github.com/piclas-framework/piclas
44. SPARTA source code. https://github.com/sparta/sparta

---

## 최종 판단

인접 분야에서 이전할 가장 가치가 큰 것은 **시간변화 부분압력 경계조건 + 가변 단면/기공 graph + measurement-aware Bayesian calibration**의 조합이다. 열과 ballistic/DSMC는 모든 모델에 기본 적용하기보다, 실험 또는 무차원수로 필요성이 확인된 경우에 선택적으로 활성화해야 한다.

2021–2026년의 공개 근거는 모델 구조가 빠르게 발전하고 있음을 보여주지만, common ALD precursor/surface pair에 대한 직접 측정 sticking probability·diffusion coefficient·reaction enthalpy와 내부 concentration의 독립 공개 데이터는 여전히 부족하다. 따라서 현재 엔진의 가장 큰 진척은 새로운 solver를 많이 추가하는 것이 아니라, 측정값·모델 적합값·가정값을 구분하고, 공개 LHAR 및 cross-industry 데이터로 단계별 독립 검증을 통과시키는 것이다.
