---
id: P04-webgpt-critic
question_id: P04
domain: common-engine
source: webgpt-critic
title: 좁은 통로의 표면 반응 · 흡착 — 노출 시간 모델과 독립 물성
origin: 공통 엔진 남은 작업 — 임의 표면 위상 · 반응열 · 반응기 공급 결합 · 독립 물성 검증
---
# P04 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 막힌 채널 확산·흡착/표면반응 모델의 실패 경계와 반증 검증 계획

조사 기준일: 2026-11-29. 관점: 회의론자(critic). 일반론이 아니라 표준 모델이 틀리는 경우, 가정 위반, 음성 결과, 모델 간 불일치, 물성의 독립성 및 검증 실패 가능성을 조사한다.

## 0. 결론 및 범위

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P04/webgpt.md 를 GitHub 플러그인으로 읽었다(읽은 blob SHA: f41fb602f5c843f94ed44dcaa7a678308aa40ca5). 기존의 Gordon, Ylilammi, Elam, Arts, Yim, Shima, 촉매·석고·EO 및 열량계 사례를 재요약하지 않고, 그것을 반증하거나 적용 범위를 좁히는 문헌을 우선했다. 기존 보고서의 출처는 반례의 비교 기준으로 필요한 경우만 재사용했다.

프로젝트 전제: 일정 단면의 blind channel 확산-흡착 모델은 실행되지만 독립 실험 정확도 승인 사례는 아직 없다. 65/100 및 불확실성·측정 피드백 4/10은 자체 감사 수치이지 문헌에 의해 인증된 성능이 아니다. 이번 조사에서 코드·FMI 실행·실험 데이터의 실제 수치 재현은 수행하지 않았다. 가정: 먼저 기체 열 ALD와 CVI를 다루고, 플라즈마 ALD·촉매·건조·멸균은 일반화 실패를 발견하기 위한 별도 어댑터 시험으로 다룬다.

**핵심 결론:** 범용 엔진이 공유할 것은 질량·에너지 보존, 경계조건 및 상태 인터페이스다. sticking 계수 하나, 확산계수 하나, 노출량 하나, 퍼지 완료 조건 하나를 모든 공정에 공유하면 안 된다.

| 반례 | 확인된 결과 | 증거 수준 |
|---|---|---|
| 노출을 늘려도 반응 완료 안 됨 | 150°C에서 H₂O 추가 400, 800 ms에도 잔류 메틸 신호 추가 감소 없음 | 직접 표면 분광 실험, Vandalon & Kessels 2016, https://doi.org/10.1063/1.4939654 |
| 동일한 입력인데도 다른 프로파일 | 탄도 수송 모델의 반포화 침투 깊이 평균 약 48% 증가, 경계 폭 최대 약 19배 | 모델 간 비교이지 실험 오차가 아님, Järvilehto et al. 2023, https://doi.org/10.1039/D3CP01829F |
| 같은 Pa·s가 같은 결과라는 가정 | 일정 10 Pa·s에서도 Kn에 따라 침투 깊이 및 기울기가 변화 | 수치 실험, Gonsalves et al. 2024, https://doi.org/10.1039/D4CP00131A |
| Bosanquet의 일반적 적용 | 강흡착 분자의 mesopore MD 자기확산이 Bosanquet보다 작음 | 분자동역학 반례, Krishna & van Baten 2012, https://doi.org/10.1016/j.ces.2011.11.026 |
| 열효과 무시 | 평균 입경 8 nm 분말에서 약 20°C의 표면 온도 상승 관측 | 직접 pyrometry, Greenberg et al. 2020, https://doi.org/10.1021/acs.chemmater.0c03644 |
| 표준 방법이면 물성이 재현된다는 가정 | 14개 실험실 석고 투습 실험에서 큰 편차, 특히 투습 저항이 큰 시료 | 실험실 간 비교, https://www.sciencedirect.com/science/article/pii/S0017931010003893 |
| 긴 퍼지·노출로 모든 lumen 해결 | 동일 장치에서 가장 불리한 PCD는 시험한 모든 조건에서 가장 낮은 멸균 성능 | 직접 종말점 시험, Noh et al. 2020, https://doi.org/10.1021/acsomega.0c04208 |

이하 [확립]은 보존 법칙·조건부 해석해·직접 관측, [수치 반례]는 계산 모델에서의 불일치, [관행]은 실무상 쓰이는 근사, [미확립]은 일반화/실험 검증 부족, [제안]은 우리 엔진을 위한 도출 또는 검증 규칙이다. 논문의 결과를 우리 엔진의 측정 결과로 간주하지 않는다.

## 1. 노출시간과 conformality: Gordon 식이 맞더라도 공정 종료 판단이 틀릴 수 있다

### 1.1 두 필요조건을 하나로 축소하는 오류

Gordon, Hausmann, Kim, Shepard (2003), *Chemical Vapor Deposition* 9(2), 73–78, 원 논문 https://doi.org/10.1002/cvde.200390005 ; 저자 연구실 원문 안내 https://gordon.faculty.chemistry.harvard.edu/publications/kinetic-model-step-coverage-atomic-layer-deposition-narrow-holes-or-trenches . 이 논문의 조건은 충분한 공급량과 입구에서의 충분한 압력×시간이라는 별개의 필요조건이다. HfO₂ AR≈43 사례의 합치가 모든 화학종, 모든 표면에 대한 증명은 아니다.

[제안/보존에 따른 도출] 기체 몰농도 C [mol/m³], 반응 표면적 S [m²], 목표 흡착량 q [mol/m²], 최종 점유율 θ* [무차원], 공급 몰유량 F_in [mol/s]라 하면, 초기 빈 표면에서 순 흡착만 있는 닫힌 수지의 필요조건은

$$\int_0^{t_e}F_{\rm in}(t)\,dt+N_{g,0}\ge S q\theta_*.$$

실제 배기, 챔버 벽 소모, 부산물, 비가역 부반응이 있으면 이 조건만으로 충분하지 않다. 분자의 입구 플럭스 J=p_A/\sqrt{2\pi M_A RT} [mol/(m²·s)](이상 기체, M_A kg/mol, R J/(mol·K), T K)를 이용해 입구 면적 A_0 [m²]에서 들어오는 최대량을 별도로 추적한다. 단순히 p_0 t가 크다고 장비가 공급한 물질 몰수가 충분한 것은 아니다.

[제안/극한 반례] 단일 사이트의 비가역 반응, 균일 농도, 등온, 일정 sticking s_0 및 q에서

$$\frac{d\theta}{dt}=\frac{s_0(1-\theta)}{q}\frac{p_A(t)}{\sqrt{2\pi M_A RT}},\qquad E=\int_0^t p_A(t')dt'$$
$$E_*=\frac{-q\sqrt{2\pi M_A RT}}{s_0}\ln(1-\theta_*).$$

E 단위 Pa·s, q mol/m², s_0 무차원. 반응 지배 극한에서는 AR²가 아니라 위 로그형 국소 반응 시간이 지배한다. 정확히 θ*=1은 이 모델에서 무한 노출을 요구한다. s_0로 단순히 모든 Gordon 항을 나누는 것은 도출된 보편식이 아니다. 반응 지배 극한과 날카로운 포화 전선이 있는 수송 지배 극한은 서로 다른 해다. Gordon 논문 및 Gonsalves et al. (2024), PCCP 26, 28431–28448, https://doi.org/10.1039/D4CP00131A 의 Thiele 조건 참고.

공정상 '완료'는 정확한 100% 점유율이 아니라 사전 정의된 두께, 전환율, 불순물, 잔류물 등으로 판정해야 한다. 사용처별 허용량: not found(우리 장비/제품의 사양이 없음).

### 1.2 노출 시간을 더 주면 된다는 가설에 대한 직접 음성 결과

Vandalon & Kessels (2016), *Applied Physics Letters* 108, 011607, https://doi.org/10.1063/1.4939654 ; 저자 기관 https://research.tue.nl/p/en/research-outputs/what-is-limiting-low-temperature-atomic-layer-deposition-of-alsub . BB-SFG로 TMA/H₂O ALD 표면 메틸종을 100–300°C에서 추적했다. 저온에서 물 반주기 후 메틸기가 남았다. 150°C의 추가 장시간 물 노출 400 및 800 ms에도 신호가 더 감소하지 않았다(논문 본문). 따라서 낮은 온도에서 단순 체류시간 부족만을 원인으로 해석하는 것은 틀린다.

Vandalon & Kessels (2017), *JVST A* 35, 05C313, https://doi.org/10.1116/1.4993597 ; 기관 상세 수치 https://research.tue.nl/en/publications/revisiting-the-growth-mechanism-of-atomic-layer-deposition-of-al-/ . 물 반주기 반응 단면적은 300°C에서 3×10⁻¹⁹ cm², 100°C 초기 메틸 피복 상태에서 1×10⁻²⁰ cm², 메틸 피복율 60%에서 3×10⁻²¹ cm²로 감소한다. 같은 온도에서도 반응률이 피복에 따라 변한다. XPS로 잔류 메틸이 막 내 불순물로 그대로 들어간다는 가설을 지지하지 않음을 확인했다. TMA 반주기의 단순 입체장애 설명도 해당 관측으로 배제했다. 이는 저온 메틸 신호 잔류가 곧바로 막 탄소 오염이라는 뜻이 아니라는 또 하나의 음성 결과다.

Sperling (2020), *Journal of Physical Chemistry C* 124(5), 3410–3420, https://doi.org/10.1021/acs.jpcc.9b11291 . 105–300°C 흐름 반응기 in situ IR에서 저온 메틸 소모가 겉보기 이중 지수형이었다. 두 반응종으로 단순 설명하는 모형은 비현실적 활성화에너지를 요구했다. 피복율에 선형 의존하는 유효 활성화에너지 모형은 실험에 더 합치했다. 이것은 특정 메커니즘의 확정이라기보다 동일한 관측을 단순 두 사이트로 해석하는 위험이다.

[제안] 최소 대안은 상태 의존 반응 단면적을 도입하는 것이다. 메틸 피복율 θ_m, 분자 충돌 플럭스 J_N [molecules/(m²·s)], σ [m²/molecule의 충돌 단면적 관례, 면적 m²], 다음은 이론적 예:

$$\frac{d\theta_m}{dt}=-J_N\sigma(\theta_m,T)\theta_m,\qquad \sigma=\sigma_0\exp[-E_{\rm eff}(\theta_m)/(RT)].$$

σ_0 [m²], E_eff [J/mol]. 위 식은 직접 분광의 유효 반응 단면적을 재현하기 위한 대안이며 독립 검증을 거쳐야 한다. 2017 수치의 SI 변환은 각각 3×10⁻²³, 1×10⁻²⁴, 3×10⁻²⁵ m². 표면 반응 단면적을 무차원 s로 바로 넣는 것은 단위 오류다. 반응 사이트 밀도 n_s [sites/m²]와 피복율 정의가 맞을 때 단순 독립 사이트 모델에서 s_eff=n_s θ_m σ와 같이 연결된다. 이 변환에 필요한 동일 표면 n_s 및 결합 오차: not found. 실험값의 정확한 신뢰구간도 이번에 확인한 원문 서지·초록에서 not found.

우리 엔진의 반증 시험: 100/150/200/300°C, 짧은 물 반주기 및 추가 노출, 두께와 메틸 잔류 신호를 별도 목적값으로 비교. 장시간으로도 목표 전환율을 얻지 못하면 '불가능 또는 모델 적용범위 밖'을 반환하고 시간 상한에서 임의로 성공 처리하지 말 것.

## 2. 수송 모델의 구조적 편향: Knudsen, Bosanquet, Thiele

### 2.1 같은 입력에서 두 정당한 모델의 답이 다르다

Järvilehto, Velasco, Yim, Gonsalves, Puurunen (2023), *Physical Chemistry Chemical Physics* 25, 22952–22964, https://doi.org/10.1039/D3CP01829F ; 공개 본문 https://pubs.rsc.org/en/content/articlehtml/2023/cp/d3cp01829f ; 기관 서지 https://research.aalto.fi/en/publications/simulation-of-conformality-of-ald-growth-inside-lateral-channels--2/ .

[수치 반례] Ylilammi 계열 확산-반응(DR, Model A)과 탄도 수송-반응(BTR, Model B)을 같은 파라미터로 비교했다. 자유분자 조건에 국한했으며, 입구 부분압력 기준값 10 Pa, sticking c=10⁻⁵–1, 노출 0.01–100 s 등의 스윕이다. 논문의 결론을 수치로 정리하면:

| 비교량 | BTR 대 DR | 해석 |
|---|---|---|
| 반포화 위치 x_50 | 평균 약 +48% | 엔진 간 불일치이지 실험 기준 오차 아님 |
| 반포화 지점 기울기의 절댓값 | DR이 BTR의 약 1.6–4.2배 | 기울기 역산 sticking이 모델 의존 |
| 전선 폭 | BTR이 평균 약 2.8배, c 스윕 제외 평균 약 2배 | 단일 x_50만 맞춰도 형상은 다를 수 있음 |
| c=1 전선 폭 | BTR이 약 19배 | 고반응성 극단에서 편향이 매우 큼 |
| 채널 종단 | BTR의 coverage 상승(trunk), DR에는 없음 | 비교된 DR에는 종단벽 명시적 취급이 없음 |

출처 위 원 논문 결과와 결론. 해당 수치의 실험 반복 CI: not found(수치 실험). 이 결과로 BTR이 모든 경우의 참값이라고 말할 수 없다. 두 모델 모두 표면 반응과 수송의 가정을 갖는다.

[제안/해석] 기울기 기반 역산 s∝|dθ/d(x/H)|²가 성립하는 한, 동일한 기울기에 대해 모델 기울기 계수 비가 1.6–4.2라면 역산 s 차이는 제곱 규모(2.56–17.64배)가 될 수 있다. 이는 위 비율을 가정한 민감도 계산이지 저자들이 측정한 물성 차이 또는 전 구간 보정계수가 아니다. 한 프로파일에서 맞춘 sticking으로 그 프로파일의 침투 길이를 맞춘 것은 독립 정확도가 아니다.

DR 계열은 반드시 틀린다는 결론도 아니다. 목표가 질량평균 피복이며 종단으로부터 충분히 떨어진 긴 채널, 낮은 반응성 등에서 요구 오차 내 일치 여부를 실험해야 한다. BTR의 고정 48% 보정 도입은 금지. 별도 모델로 비교한다.

### 2.2 같은 노출량이라도 압력과 시간은 교환 가능하지 않다

Gonsalves, Velasco, Yim, Järvilehto, Vuorinen, Puurunen (2024), *PCCP* 26, 28431–28448, https://doi.org/10.1039/D4CP00131A ; 본문 https://pubs.rsc.org/en/content/articlehtml/2024/cp/d4cp00131a . 채널 높이 10⁻⁸–10⁻² m, 반응 기체 부분압 10⁻²–10⁴ Pa, Kn≈10⁻⁶–10⁶을 스윕했다. 일정 10 Pa·s, 523 K의 계산에서도 연속/전이/자유분자 영역별 프로파일이 달라졌다. 해당 조건에서 Kn≳10²일 때 겹친 프로파일은 이 계산의 결과일 뿐 보편적 허용 경계가 아니다. 저자들은 노출을 비교할 때 부분압력 변경보다는 시간 변경을 권고한다. 제안된 extended slope method 역시 DR 모델의 경험적 맞춤식이지 독립 측정 법칙이 아니다. 데이터 공개 계획 DOI https://doi.org/10.5281/zenodo.14016587 (논문 data availability; 이번 조사에서 실제 다운로드·파일 내용 확인은 not found).

[확립/조건부 수송식] Kn=λ/ℓ_c, 동일 경질구 이상기체 근사에서 λ=k_B T/(\sqrt2πd_m² p_tot) [m], d_m [m], p_tot [Pa]. 혼합가스에서는 충돌 상대/혼합 조성이 필요하다. 희석 이성분 연속 기체에서 D_m∝1/p_tot, 원형 장관과 확산반사 벽의 자유분자 근사 D_K=(d/3)\sqrt{8RT/(πM)} [m²/s]. 따라서

$$D_B=(D_m^{-1}+D_K^{-1})^{-1},\qquad \tau_D=L^2/D_B.$$

동일 E=p_A t를 갖는 두 펄스의 p_tot, D_B, 외부 유동 및 가역 반응 시간이 다르면 동일한 θ(x,t)일 필요가 없다. 특히 p_A/p_tot가 일정한 연속 확산 극한에서 p_tot를 두 배, t를 절반으로 바꾸면 D_m t가 1/4이 되는 것이 이 가정에서의 직접 계산이다. 이것은 실험 수치가 아니다.

Poodt, Mameli, Schulpen, Kessels, Roozeboom (2017), *JVST A* 35, 021502, https://doi.org/10.1116/1.4973350 ; TNO 원 저자 초록 https://repository.tno.nl/SingleDoc?docId=44511 . 큰 기공에서 대기압일 때 필요한 포화 dose가 더 높을 수 있지만 더 높은 반응물 부분압·몰 공급량으로 인해 실제 포화 시간은 더 짧을 수 있다. 대기압 공간 ALD에서 높은 step coverage 실험도 보고한다. 즉 저압이 무조건 빠르다는 결론도, 고압이 무조건 나쁘다는 결론도 성립하지 않는다. 독립 최적 압력 수치: not found(우리 장비 공급능력/형상 미정).

### 2.3 Bosanquet: 큰 Kn만으로 안전하지 않다

Krishna & van Baten (2012), *Chemical Engineering Science* 69, 684–688, https://doi.org/10.1016/j.ces.2011.11.026 ; https://repository.ias.ac.in/93745/ . 2, 3, 3.4, 4, 5.8, 7.6, 10 nm의 1-D mesopore에서 H₂, CO₂, Ar, Kr, CH₄ 및 C₂–C₄ 알케인의 자기확산을 MD와 Bosanquet로 비교했다. 약하게 흡착하는 H₂는 잘 맞았으나 강흡착 기체에서 벽과의 상호작용이 지배할 때 MD 결과가 더 낮았다. 벽 충돌의 이상적 확산반사와 독립적인 충돌 간격 가정이 깨질 수 있다. 기공이 커질수록 합치가 개선되는 경향. 이는 자기확산에 대한 계산 사례로, TMA 기체 반응의 직접 실험은 아니다. TMA에서 동일 비율 오차를 부여할 근거: not found.

[제안] 비반응 tracer를 먼저 사용해 기체 D_m 및 벽 산란을 검증. 체류시간을 별도 저장하는 벽 흡착/탈착, 표면확산이 필요한 영역은 Bosanquet 수치만으로 통과하지 못하게 한다. 자기확산, tracer 확산, Maxwell–Stefan 확산, 유효 확산(다공성/굴곡도 포함)을 서로 다른 물성 타입으로 관리한다. D_B를 상호변환 없는 보편 단일 값으로 저장하지 않는다.

### 2.4 Thiele modulus는 순간 상태와 관측 기준에 의존한다

[도출] 1차 비가역 반응, 등온, 일정 D, 단면 A [m²], 반응 둘레 P_w [m], 기상 C [mol/m³]에 대해 k_s=s\bar v/4 [m/s], k_v=(P_w/A)k_s [s⁻¹], Φ=L\sqrt{k_v/D} [무차원]. 끝단 무반응·무플럭스, 입구 고정농도의 slab 해에서 η=tanh Φ/Φ. 반응 지배는 Φ≪1, 확산 지배는 Φ≫1인 조건부 설명이다. Gonsalves et al. 2024 https://doi.org/10.1039/D4CP00131A 에서도 임계값에 문헌 차이가 있음을 언급한다.

ALD의 가용 사이트가 감소하면 k_v(θ)=k_v(0)(1-θ), 따라서 초기 Φ가 커도 포화된 구간의 국소 sink는 0에 접근한다. 비가역 steady sink의 해를 전체 ALD cycle에 적용하면 이미 포화된 입구에서 물질을 계속 소비하게 된다. 고농도, 가역흡착, 종단 반응, 다종 경쟁, 이동 경계에서 동일 η를 쓸 근거가 없다.

촉매 측정에서도 외부 전달과 열 전달 오염을 배제해야 한다. Mears (1971), *Ind. Eng. Chem. Process Des. Dev.* 10, 541–547, https://doi.org/10.1021/i260040a020 ; 같은 해 열전달 제한 진단 https://doi.org/10.1016/0021-9517(71)90073-X . 외부 전달 판정의 예(실험 반응률 r_obs를 촉매 질량 기준 mol/(kg·s), ρ_p kg/m³, 입자 반경 R_p m, k_c m/s, C_b mol/m³, 반응차수 n으로 정의):

$$M=\frac{|r_{\rm obs}|\rho_p R_p n}{k_c C_b},\quad C_{\rm WP}=\frac{|r_{\rm obs}|\rho_p R_p^2}{D_e C_s}.$$

M≪1 및 C_WP≪1은 각 효과의 무시 가능성에 대한 선별 지표(표준 실무 임계값의 한 예 M<0.15는 https://pubs.acs.org/iecred/article-supplement/862580/pdf/ie4c01486_si_001/ 참고). 이 값들은 구체적인 입자/반응률 기준 및 근사에서 유효하며 ALD 전용 인증 조건이 아니다. C_s는 외부 표면 농도이지 반드시 C_b와 같지 않다. k_c와 온도 분포가 미측정이면 저 Φ만으로 내재 반응률임을 선언할 수 없다.

## 3. 독립 물성: 측정과 역산의 구분 및 실제 수치

### 3.1 기존 sticking 숫자를 반증하는 실험

| 물성/쌍 | 수치와 조건 | 증거, 오차 및 금지되는 해석 | URL |
|---|---|---|---|
| H₂O/메틸화 Al₂O₃ | σ=3×10⁻²³ m² at 300°C; 100°C 완전 메틸 피복에서 1×10⁻²⁴, 60% 피복에서 3×10⁻²⁵ m² | 분광 기반 반응 단면적. 무차원 s 아님. CI not found | https://doi.org/10.1116/1.4993597 |
| H₂O/메틸화 Al₂O₃ | 150°C 추가 400 및 800 ms에서 메틸 신호 추가 감소 없음 | 직접 음성 결과; 검출한계 수치 not found | https://doi.org/10.1063/1.4939654 |
| O radical/SiO₂, TiO₂ | 각각 (6±2)×10⁻⁵, (7±4)×10⁻⁵; AR 약 900까지 | 플라즈마 ALD 재결합 확률 r(무차원), 침투에서 역산; 직접 s와 다름 | https://doi.org/10.1021/acs.jpcc.9b08176 |
| O radical/Al₂O₃, HfO₂ | 각각 (1–10)×10⁻³, (0.1–10)×10⁻²; AR 약 80, 40 | 위와 같은 역산. 화학종·표면별 차이; 범위는 CI 아님 | https://doi.org/10.1021/acs.jpcc.9b08176 |
| TMA/N₂, TiCl₄/N₂, MTS/H₂ | 온도/압력별 직접 실험 확산계수 및 불확실성 | not found. 문헌의 계산/모델 입력을 직접 측정으로 등록하지 말 것 | https://doi.org/10.1039/D4CP00131A ; https://doi.org/10.1021/acsaenm.5c00519 |
| TMA/Al₂O₃, TiCl₄/TiO₂, MTS/SiC | 동일한 온도·표면 종결·피복별 독립 sticking 및 saturation dose의 결합 CI | not found. 기존 보고서에 있는 HAR 역산 값은 교정치 | https://doi.org/10.1039/D3CP01829F |

Arts et al. (2019), *J. Phys. Chem. C*, https://doi.org/10.1021/acs.jpcc.9b08176 : radical이 막 형성에 기여하지 않고 벽 재결합으로 소모되는 별도 경로를 분리할 필요가 있다. 더 많은 radical 공급이 반드시 원하는 두께·조성을 비례 개선하는 것이 아니다. 반응 확률을 s_dep, 재결합 확률을 s_loss로 분리하고 양자의 경쟁 조건을 정의한다. 각 종의 충돌확률 합이 1을 넘지 않아야 한다.

### 3.2 NIST의 독립적인 기준 물성과 그 한계

Burgess Jr. (2024), NIST Technical Note 2279, §2.1–2.2, §3 Table 1a, https://doi.org/10.6028/NIST.TN.2279 ; PDF https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2279.pdf (표 1a, 인쇄 p.8을 직접 확인). 이 자료는 실험 및 독립 계산의 비판적 평가·추천값 집합이며 모두 직접 측정이라는 의미는 아니다. 예를 들어 H₂O/N₂는 Hellmann (2019), *J. Chem. Eng. Data* 64, 5959–5973, https://doi.org/10.1021/acs.jced.9b00822 의 first-principles 결과를 참조한다. 따라서 HAR 피팅과 독립된 수송 기준은 될 수 있으나 해당 값 자체를 실험 측정으로 분류하면 안 된다.

| 이성분 | 기준 T | D_ref [m²/s] (101.325 kPa) | 표의 U | 식 온도 범위 |
|---|---:|---:|---|---|
| H₂O/N₂ | 298 K 표기 | 2.54×10⁻⁵ | 2–3% | 150–2000 K |
| H₂O/CO₂ | 298 K | 1.66×10⁻⁵ | 2–3% | 250–2000 K |
| He/N₂ | 298 K | 7.03×10⁻⁵ | 7.6% | 300–723 K(기준값과 식 범위를 구분) |
| NH₃/N₂ | 298 K | 2.27×10⁻⁵ | not found(표 공란) | 293–523 K |
| H₂O₂/공기 | 296 K | 1.53×10⁻⁵ | not found | 온도 상관식 not found |
| H₂O₂/공기 | 333 K | 1.88×10⁻⁵ | not found | 온도 상관식 not found |

모든 수치 출처: NIST TN 2279 Table 1a 위 PDF. 단위 변환 1 cm²/s=10⁻⁴ m²/s. H₂O/N₂ 식은 NIST의 D를 cm²/s로 쓸 때 ln D = -10.324 -84.181/T +1.620 ln T; T는 K. 저밀도에서 압력 환산은 D(T,p)≈D(T,p_ref)p_ref/p이며 고밀도·농축·응축에서는 이 식을 강제하지 않는다. 해당 보고서의 일반적 15–20% 수준 확대불확실성 추정은 개별 물성 CI가 아니며 일부 소분자 제외가 명시되어 있다. blank U에 임의 10%를 입력하는 것을 금지한다. 역사적 실험 비교는 Marrero & Mason (1972), *J. Phys. Chem. Ref. Data*, https://doi.org/10.1063/1.3253094 를 별도로 참고한다.

[제안] H₂O/N₂는 상관식 및 단위 검증, He/N₂ 비반응 tracer는 독립적인 수송 검증, H₂O₂/공기는 멸균 어댑터의 기상 수송 기준 후보. 이 값만으로 벽 흡착 및 기공 유효확산은 검증되지 않는다.

### 3.3 LHAR 계측 자체가 틀릴 수 있다

Yim et al. (2020), *PCCP* 22, 23107–23120, https://doi.org/10.1039/D0CP03358H ; 본문 https://pubs.rsc.org/en/content/articlehtml/2020/cp/d0cp03358h . 기존 보고서가 사용한 자료에서 새롭게 반증 조건만 추출한다. 저자들은 실제 높이-설계 높이 차이, 지지 기둥, 막 휨, 입구의 약 2–5 nm 단차, 표면 거칠기, 계측 및 공정 입력 불확실성을 기술했다. 설계 CAD를 실제 시편 형상으로 간주하지 말 것. 추가로 purge 증가에 따라 채널 외부 GPC가 입구 내부보다 더 빠르게 줄어드는 관측을 보고했고, 탈착한 물의 재흡착을 가능한 설명으로 제시했다(직접 확인된 메커니즘은 아님).

실험 자료: 기존 보고서의 https://doi.org/10.5281/zenodo.3974438 (기존 보고서에 기록된 raw 후보, 이번에는 원 파일 수치 추출하지 않음). 적대적 데이터 분할은 같은 chip의 여러 x 점을 무작위로 나누는 대신 다른 chip/다른 pulse 또는 다른 압력의 전체 곡선을 보류한다. 표면 coverage, 막 두께, GPC를 직접 동일시하는 경우 초기 nucleation delay 및 각 half-cycle의 병목을 구분할 수 없으므로 관측함수 h=f(θ_A,θ_B,N_cycle,ρ,stoich,geometry)를 명시한다. [미확립] 모든 화학종에서 별도 검증된 시편별 실제 기하·압력 파형·막 두께·불확실성 동시 raw 세트: not found.

## 4. 임의 CAD 형상으로 확장할 때 모델이 실패하는 구조적 조건

### 4.1 가변 단면의 보존식은 1-D 충분조건이 아니다

[도출] 단면 평균 C를 쓰는 정지벽 1-D 보존식:
$$\partial_t(AC)=\partial_x(AD_x\partial_x C)-P_w r_s,\quad r_s\ [mol/(m^2s)].$$
여기서 A [m²], P_w [m], D_x [m²/s], C [mol/m³]. A가 줄면 저장과 수송 저항이 변한다. 등가 평균 직경으로 대체하면 좁은 throat를 잃는다. 반응 없는 정상 1-D 확산의 conductance는
$$G_C=\left(\int_0^L\frac{dx}{A(x)D_x(x)}\right)^{-1}\ [m^3/s],\quad \dot n=G_C(C_a-C_b).$$
압력을 사용할 때는 등온 이상기체에서 G_p=G_C/(RT) [mol/(s·Pa)]. 단순 산술 평균 A 사용은 일반적으로 이 직렬저항을 재현하지 않는다.

Berezhkovskii, Pustovoit, Bezrukov (2007), *J. Chem. Phys.* 126, 134706, https://doi.org/10.1063/1.2719193 ; https://pubmed.ncbi.nlm.nih.gov/17430055/ . 긴 원추형 관의 비반응 Brownian dynamics 연구에서
$$D_x(x)=D_0/\sqrt{1+[R'(x)]^2}$$
형태의 Fick–Jacobs 근사는 |R'|≤1 영역에서 유효했고, 그보다 급경사면 고차 공간미분을 무시할 수 없었다. R(x)는 관 반경 [m], R'=dR/dx 무차원. 이 조건은 해당 Brownian/긴 원추관 연구 결과로 희박 기체·강흡착·급격한 junction의 정확도 보장이 아니다. Kalinay & Percus (2008), *Phys. Rev. E* 78, 021103, https://doi.org/10.1103/PhysRevE.78.021103 는 끝 경계와 비매끄러운 단면의 영향을 논의했고, Bradley (2009), *Phys. Rev. E* 80, 061142, https://doi.org/10.1103/PhysRevE.80.061142 는 곡선 중심축에서도 기울기 보정이 필요함을 도출했다.

[제안] CAD 추출기는 local A와 P_w 외에 throat·급확대·junction·dead volume·곡률·막 성장으로 바뀌는 최소 간격을 식별한다. 횡단 확산 시간 τ_perp≈ℓ_perp²/D, 축 방향 변화 시간 τ_ax≈ℓ_ax²/D, 벽 소모 시간 1/k_v의 비를 계산한다. τ_perp≪min(τ_ax,1/k_v) 조건이 실패하면 단면 평균 모델을 기본 채택하지 않는다. 정확한 수치 cutoff: not found; 오차 허용량과 비교 검증으로 선택한다.

### 4.2 종단벽과 탄도 네트워크

종단 고체 표면을 반응시킬 경우 일정 단면, 끝단 면적 A_end=A(L)에서
$$-A D\partial_x C|_{x=L}=A_{\rm end}r_{\rm end}(C,\theta,T).$$
무반응일 때만 ∂C/∂x=0이다. 끝단에 흡착 상태가 없으면 종단 전환율을 예측했다는 주장을 하지 말아야 한다. 2023 Järvilehto 논문에서 실제로 비교된 DR과 BTR의 차이가 이 문제를 드러낸다: https://doi.org/10.1039/D3CP01829F .

BTR의 축약 모델(해당 논문의 view-factor 수지):
$$S_i j_i=S_0 j_0 F_{0i}+\sum_j S_j j_j(1-\beta_j)F_{ji}.$$
j_i 입사 입자 플럭스 [molecules/(m²·s)], S_i 면적 [m²], F_ji 전이확률 무차원, β_j 국소 반응 확률 무차원. 기하 계산으로 F의 합(탈출 포함) 및 비음수 조건을 검증한다. 확산반사, 자유분자·독립 분자, quasi-steady 전이 사용 시 시간 의존 기체 저장을 충분히 표현하는지 별도로 확인해야 한다. 막다른 짧은 펄스/비행시간이 중요한 경우 정적 view-factor만으로 purge 동역학까지 검증되지는 않는다. 임의 3-D 비등온 반응 채널의 직접 time-resolved 검증: not found. 비교용 코드 https://github.com/Aalto-Puurunen/dream-ald 및 https://doi.org/10.5281/zenodo.7759194 는 수치 비교 도구이지 독립 실험은 아니다.

### 4.3 CVI에서는 벽이 이동하고 공급로가 막힌다

Ramanuj, Sankaran, Jolly, Schumacher, Mitchell (2022), *Journal of the American Ceramic Society* 105, 2421–2441, https://doi.org/10.1111/jace.18226 ; ORNL 기관 https://impact.ornl.gov/en/publications/chemical-vapor-infiltration-of-additively-manufactured-preforms-p/ . 3D 프린팅 SiC preform에 MTS-CVI를 수행하고 단면 광학 영상 잔류 공극 분포 및 총밀도와 pore-resolved level-set 계산을 비교했다. 합성 입자 배열로 초기화했으므로 각 실제 기공의 국소 형상을 독립적으로 재현했다는 근거는 아니다. 원문 초록에서 고정-이동 기하 간 오차량 및 모든 원시 영상/독립 물성 CI: not found.

[제안/기하 도출] 원형 pore의 반경 R_0에서 균일 막 두께 h가 양쪽 벽을 잠식하면 R=R_0-h, A=π(R_0-h)². Knudsen D_K∝R이므로 같은 길이의 확산 conductance G_C∝R³. h/R_0=0.5면 고정 기하의 1/8이 된다(이상 장관의 계산 예, 실측 아님). 잔류 총 공극률이 같아도 입구 throat가 닫힌 경우와 연결된 경우의 내부 접근성은 다르다. CVI 막 형성 sink는 단일 ALD 포화 사이트처럼 자동으로 멈추지 않는다. 막 성장과 pore closure 후 기체 영역 분리, 포획 재고 및 반응 면적 변경을 상태 이벤트로 구현한다. 단면 갱신 시 사라지는 셀의 기체/표면종을 보존적으로 처리한다. 실험에 근거한 모든 기하 공통 갱신 임계값 not found.

## 5. 반응기 공급, 퍼지, 열: 최적화가 잘못된 레시피를 고르는 경로

### 5.1 챔버 공급이 한계면 입구 경계는 독립 입력이 아니다

Strempel, Knemeyer, Naumann d'Alnoncourt, Driess, Rosowski (2018), *Nanomaterials* 8, 365, https://doi.org/10.3390/nano8060365 ; 공개 본문 https://www.mdpi.com/2079-4991/8/6/365 . Mesoporous silica의 TMA/H₂O 공정을 중량 및 온라인 질량분석으로 추적했다. 75/120/200°C에서 반주기가 시료 질량에 따라 시간(hour) 규모까지 걸렸다. 끝점은 질량평형 및 MS 안정 상태였다. 평탄 웨이퍼 펄스 시간과 동일하다는 가정이 실패할 수 있는 실제 실험 사례다. 표면 반응, 공급률, 기공 수송의 분리는 추가 실험이 필요하며 모든 지연을 D 하나로 피팅하면 안 된다.

[도출] 체적 V [m³] 고정, 등온에서 챔버 및 feature의 몰수:
$$\frac{d(Vp_A/(RT))}{dt}=\dot n_{\rm in}-\frac{S_{\rm pump}p_A}{RT}-\dot n_{\rm wall}-\sum_e\dot n_e.$$
S_pump [m³/s], 모든 \dot n [mol/s]. 외부 챔버 벽도 표면 상태 소유자가 되어야 한다. 출구 총압 하나만으로 p_A(t)를 재구성할 수 없음. \dot n_e는 채널로 유입되는 signed flux이며 채널 내부 sink를 다시 챔버에 차감하면 이중 계상이다. 각 링크는 유입/유출로 동일한 몰수를 양쪽에 반대 부호로 기록한다.

공급 부족 선별량:
$$\Pi_{\rm supply}=\frac{S q\theta_*}{N_{g,0}+\int_0^{t_e}\dot n_{\rm in}\,dt}.$$
Π>1이면 위 가정에서 물질 부족, Π≤1이면 필요조건만 충족. p(t) 파형 왜곡 여부는 측정/결합 모델이 결정. 실험적 근거: Poodt et al. 2017 https://doi.org/10.1116/1.4973350 ; Strempel et al. 2018 위 논문. 정압을 강제한 상태에서 공급량은 무제한으로 숨기지 않는다. 실제 장비 공급 p_A(t) 불확실성: not found.

### 5.2 purge 시간: 단순 diffusion-only 산출값은 하한 성격이며 항상 보수적이지 않다

[확립/조건부 해석해] 일정 D, 초기 균일 C_0, 입구 C=0, 끝 무플럭스, 무반응의 평균 재고 비:
$$\frac{\bar C(t)}{C_0}=\frac8{\pi^2}\sum_{n=0}^{\infty}\frac{\exp[-(2n+1)^2t/\tau_D]}{(2n+1)^2},\qquad \tau_D=\frac{4L^2}{\pi^2D}.$$
끝단 C(L,t)/C_0의 계수는 4/π × (-1)^n/(2n+1)로 다르다. 잔류 평균과 worst point가 같지 않다. 저 ε에서 장시간 근사 t≈τ_D ln[(8/π²)/ε](평균)와 t≈τ_D ln[(4/π)/ε](끝단). 이 식은 기존 보고서의 diffusion eigenmode를 실제로 반증하기 위한 기준 해로 확장한 것이다. 공급 경계가 0이 아니거나 초기 프로파일이 달라지면 계수와 해가 바뀐다.

[도출/가역흡착 극한] Γ [mol/m²]가 벽 평형 Γ=K_s C에 즉시 도달하고 선형이라고 가정하면 K_s [m], 저장량은 AC+P_w Γ, 따라서
$$D_{\rm app}=D/(1+P_w K_s/A),\quad \tau_{\rm app}=\tau_D(1+P_w K_s/A).$$
이 식은 adsorption storage의 지연 효과를 표현하며 독립적인 물성 D와 흡착 K_s의 혼동을 막는다. 느린 탈착이 별도 제한이라면 Γ(t)=Γ_0 e^{-k_dt}, k_d [s⁻¹], 탈착 재고가 ε_Γ 이하가 되는 시간 k_d^{-1}ln(Γ_0/ε_Γ)도 고려한다. 재흡착·비선형 평형·경쟁 흡착이면 이 단순 지수식은 성립하지 않을 수 있다. 반응성으로 기상 농도만 낮아지는 경우에는 diffusion-only 해보다 빠를 수도 있으므로 이를 보편적 하한으로 보증하지 않는다. 출처의 실험 반례: Yim et al. 2020 https://doi.org/10.1039/D0CP03358H (퍼지에 따른 GPC 차이 및 재흡착 해석).

[제안] purge가 유리하다는 단조성 가정도 검증한다. 가역적으로 저장된 반응물 제거와 다음 반주기 활성 사이트 손실을 분리한다. 합격 기준: 기체 A 잔류 몰수, 가역흡착 A 재고, 부산물, 다음 반응물과의 겹침 및 요구 표면종의 유지. 안정한 화학흡착 종까지 제거하라고 해석하지 말 것. 종별 잔류 허용량, 보편 k_d: not found. 시간 연장만으로 최적해를 찾지 말고 제품 사양에 맞는 다목적 제약으로 둔다.

### 5.3 등온 가정의 직접 반례

Greenberg, Anderson, Wolak, Jacobs, Wollmershauser, Feigelson (2020), *Chemistry of Materials* 32, 10155–10164, https://doi.org/10.1021/acs.chemmater.0c03644 . 평균 직경 8 nm YSZ nanopowder에서 TMA/H₂O Al₂O₃ ALD 중 pyrometry로 약 20°C의 표면 온도 상승을 관측했다. 고립 나노입자에서 더 큰 상승 가능성은 논문의 계산 추정이며 직접 측정 온도가 아니다. SI에 QMS, 열 피크 적분 등의 자료가 있다(https://pubs.acs.org/doi/10.1021/acs.chemmater.0c03644?goto=supporting-info). 20°C 값의 정식 CI 및 개별 pore 국소 T(x,t) 동시 측정: not found. 평면 wafer에 이 온도 상승을 대입하지 말아야 한다.

[도출/제안] 등온 선별은 단지 ΔT가 크다는 말이 아니라 열용량과 반응 민감도:
$$C_{\rm th}\dot T=(-\Delta H_r)\dot n_r-G_{\rm th}(T-T_{\rm bath}),\quad \Delta T_{\rm ad}=|\Delta H_r|\Delta n_r/C_{\rm th},\quad \tau_{\rm th}=C_{\rm th}/G_{\rm th}.$$
C_th [J/K], G_th [W/K], ΔH_r [J/mol of specified reaction extent], \dot n_r [mol/s]. 표면 열원은 같은 반응 진척량으로 물질수지와 연결. |E_a ΔT/(RT²)|는 Arrhenius ln k의 1차 민감도(등온 기준 T K, E_a J/mol; 작은 ΔT, 상수 E_a 근사)다. 이 값과 허용 반응률 오차를 비교해 열결합 여부를 결정한다. 반응열을 무조건 무시하거나 항상 풀어야 한다는 두 극단 모두 피한다.

기존 보고서의 Lownsbury et al. 열량계 https://doi.org/10.1021/acs.chemmater.7b01491 는 반주기 엔탈피 물성 후보이며, 여기 Greenberg 온도는 열전달까지 포함된 검증값 후보이다. 몰 Al당, 몰 TMA당, 몰 H₂O당, 몰 반응 진척당 엔탈피를 혼용하지 않는다. 별도 ΔH 피팅 없이 분말의 열시간곡선 및 wafer의 낮은 열상승을 비교해야 한다. 양쪽의 통일된 공개 paired raw 데이터는 not found.

## 6. 타 공정에서의 반증 — 공유해야 할 것과 공유하면 안 될 것

### 6.1 촉매 및 다공체

촉매의 Thiele 해를 재현하는 것은 수치 verification이지 화학 validation이 아니다. Mears의 수송 제한 진단(1971, https://doi.org/10.1021/i260040a020) 및 열 제한 진단(https://doi.org/10.1016/0021-9517(71)90073-X)을 사용해 입자 크기, 유속, 온도를 바꿔 내재 반응률과 외부 전달을 분리해야 한다. 권장 역검증은 비반응 tracer에서 D를 결정하고 낮은 전환율 조건의 반응률을 별도 측정한 후 pellet 크기 변경을 보류 시험으로 둔다. 원자료와 모든 독립 k, D, 열·물질 전달계수, 상관 불확실성을 동시에 제공하는 공개 촉매 pellet benchmark: not found. Krishna & van Baten (2012) 수치 사례는 반증 테스트로만 등록한다.

### 6.2 석고: 물성 측정 표준조차 재현성의 충분조건이 아니다

*Reliability of material data measurements for hygroscopic buffering*, *International Journal of Heat and Mass Transfer* (2010), 원 논문 https://www.sciencedirect.com/science/article/pii/S0017931010003893 . 14개 실험실의 round robin에서 흡착 등온선은 건조 기준의 offset을 제외하면 비교적 합치했지만 표준 투습 시험의 결과 산포가 컸고 특히 투습 저항이 높은 시편에서 두드러졌다. 상세 저자·실험실별 정량 범위/불확실성: 이번 접근 가능한 초록에서 not found. 이는 석고의 기존 37점 sorption 적합이 실제 동적 drying 예측을 자동 보증하지 않는 독립 근거다.

Roels, Janssen, Carmeliet, de Wit, Diepens (2005), Montreal Conference, https://research.tue.nl/p/en/research-outputs/hygric-buffering-capacities-of-uncoated-and-coated-gypsum-board . 주기적 습도를 부여하고 시료 질량 변화를 측정했다. 별도 층의 투습도와 등온선을 사용한 모델 비교에서 코팅 석고의 hysteresis가 중요했다. 따라서 동일 RH에서도 흡착·탈착 경로에 따라 저장 상태가 달라질 수 있다. ALD에 석고 물성값을 옮기는 것은 금지하되 저장량 모델의 경로 의존성 및 상태복원에 사용한다.

[제안] w=w(RH,T,z_history) [kg water/kg dry solid]에서 z_history를 상태에 포함한다. 가습 후 제습 및 중간 반전 스텝을 독립 검증. 저장량 단위와 건조 기준 질량은 고정한다. 보류 자료에서 특정 시료 허용오차 미정이면 점수 승인 대신 residual 및 미확립 표시.

### 6.3 멸균 lumen: 기체 농도와 생물학적 합격은 다르다

Noh, Jung, Kwon, Lee, Yang, Hahm, Jun (2020), *ACS Omega* 5, 29382–29387, https://doi.org/10.1021/acsomega.0c04208 ; 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC7676334/ . VHP 장치에서 여러 PCD와 주입량, 확산시간, 압력, 온도 등을 비교했다. PTFE 단일 채널 2 mm×4000 mm PCD A는 조사 조건들에서 가장 불리한 성능을 보였으며, 2 mm×1500 mm PCD B는 공정조건 변경으로 성능이 개선되었다. 이것은 물질 침투가 중요하다는 증거지만 동일한 농도곡선의 직접 측정은 아니다. CDC 지침 https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/hydrogen-peroxide-gas-plasma-file-name.html 역시 길이, 직경, 무기염·유기물의 영향을 명시한다.

[제안/식] 예를 들어 생물학적 종말점을 별도 단순 모델로 표현할 때
$$\ln(N_0/N(t))=\int_0^t k_{\rm kill}(C_{\rm sterilant},T,\ldots)dt'.$$
N 생존 개체수, k_kill [s⁻¹]이다(1차 사멸을 가정한 예일 뿐 멸균 레시피가 아니다). 한 개 pass/fail은 D, 벽 소모, 초기 오염, 사멸 동역학의 여러 조합으로 설명될 수 있어 D를 식별하지 못한다. lumen 원거리 농도-시간, 실제 벽 상태, 독립적인 사멸 kinetics와 불확실성의 결합 공개 데이터: not found. 이 데이터는 검증 설계용이며 의료기기 멸균 안전성/적합성 승인에 사용하지 않는다.

## 7. 실험과 수치 검증의 사전 계약(프로젝트 제안)

### 7.1 모델 성공을 증명하는 데 유리한 자료가 아니라 틀릴 수 있는 실험을 고른다

| ID | 독립 자료/비교 | 일부러 깨려는 가정 | 사전에 고정할 관측량 | 현재 상태 |
|---|---|---|---|---|
| C01 | Gordon 원 논문 https://doi.org/10.1002/cvde.200390005 | AR² 외삽, dose와 물질량 혼동 | 두 필요조건 및 국소 전환율 | 논문, raw not found |
| C02 | Vandalon 2016/2017 https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.4993597 | 단일 사이트/노출 연장으로 완료 | 온도별 메틸 피복, 추가 노출 후 변화 | 직접 분광, 독립 n_s/CI not found |
| C03 | Järvilehto 2023 https://doi.org/10.1039/D3CP01829F | 1-D DR과 BTR 동등성, 종단벽 생략 | x_50, 기울기, 전선 폭, 종단 상태 | 수치 교차 검증, 실험 아님 |
| C04 | Gonsalves 2024 https://doi.org/10.1039/D4CP00131A ; 데이터 안내 https://doi.org/10.5281/zenodo.14016587 | 일정 Pa·s 등가, Kn 무시 | 압력-시간 조합별 x_50, 폭 | 수치 재현 후보 |
| C05 | Krishna & van Baten https://doi.org/10.1016/j.ces.2011.11.026 ; NIST https://doi.org/10.6028/NIST.TN.2279 | 보편 Bosanquet, 단위·확산 종류 혼동 | 비반응 확산 D, 강/약 흡착 대비 | MD 반례/기준물성 분리 |
| C06 | Yim 2020 https://doi.org/10.1039/D0CP03358H ; https://doi.org/10.5281/zenodo.3974438 | nominal CAD, 동일 profile 교정/검증, purge 단조성 | 반복 chip 전체 곡선, 외부·입구·종단 GPC | raw 후보, 실제 파일 미검증 |
| C07 | Berezhkovskii et al. https://doi.org/10.1063/1.2719193 | 급단면 변화에서도 평균화 가능 | flux, mean first passage time | 비반응 수치 시험 |
| C08 | Ramanuj et al. https://doi.org/10.1111/jace.18226 | 고정 기하 CVI | 총밀도와 국소 잔류 공극률 | 영상/논문, raw not found |
| C09 | Strempel et al. https://doi.org/10.3390/nano8060365 | 무한 공급·rectangular pulse | 독립 중량과 QMS 시간 응답 | 직접 계측 논문 |
| C10 | Greenberg et al. https://doi.org/10.1021/acs.chemmater.0c03644 | 등온 보편 적용 | ΔT(t), QMS; 몰당 반응열 별도 고정 | 직접 pyrometry, CI not found |
| C11 | 석고 round robin https://www.sciencedirect.com/science/article/pii/S0017931010003893 ; Roels et al. https://research.tue.nl/p/en/research-outputs/hygric-buffering-capacities-of-uncoated-and-coated-gypsum-board | 물성 실험실 재현성, 단일 등온선 | 가습/제습 질량 및 온습도 | 실험실 간/동적 실험 |
| C12 | Noh et al. https://doi.org/10.1021/acsomega.0c04208 | 긴 lumen도 공정시간만으로 해결 | 종단 pass/fail, 추후 농도 독립 측정 | 시스템 종말점만 |

### 7.2 검증의 판정식 및 미확립값 취급

[제안] 물리 검증 결과를 numerical verification, code-to-code discrepancy, calibration, held-out experimental prediction, operational acceptance로 분리 저장한다. 독립 실험 전에 θ_goal, x_50 또는 바닥 막 두께, gas residual, 허용 불순물, purge 종료 관측, geometry and temperature windows 및 관측 정렬법을 등록한다.

질량수지 residual:
$$R_M(t)=N_g(t)+N_{\rm ads}(t)+N_{\rm reacted,eq}(t)+N_{\rm out}(t)-N_{\rm in}(t)-N_0.$$
모두 같은 종 또는 보존 원소의 mol equivalent. 부산물 및 반응 화학양론 포함, 반응량과 흡착량을 이중 계상하지 않음. |R_M|/N_scale(양의 기준 몰수)은 수치 오차 검사이며 실험 정확도 아님.

곡선 비교:
$$e_i=y_i^{\rm pred}-y_i^{\rm obs},\qquad \chi^2=e^T\Sigma^{-1}e.$$
y의 단위가 nm, mol, K이면 Σ는 각 단위의 공분산을 갖고, χ²는 무차원. 시편 내 인접 점, 공통 압력 계측오차, 기하 오차의 상관을 고려한다. 독립 및 정규 가정이 타당한 경우에만 χ² 분포를 사용한다. 합격 기준은 intended use로 미리 결정하고 결과를 본 뒤 오차를 키우지 않는다. 실측 불확실성·공분산 또는 제품 허용차가 없는 경우: not found 및 '비교만 수행, 정확도 미승인'. 오차 임계값을 임의 숫자로 채우지 않는다.

파라미터 식별성: 감도행렬 H_ij=∂y_i/∂α_j, α_j=log 양의 파라미터 등의 선택. H^TΣ⁻¹H가 rank deficient 또는 심하게 ill-conditioned이면 개별 D, s, q, p_A를 정밀 식별했다고 주장하지 않는다. 관측 채널을 추가하거나 보정 대상 수를 줄인다. 2023 DR/BTR 차이 및 2020 Yim의 기하 불확실성이 이 실무 규칙의 근거다: https://doi.org/10.1039/D3CP01829F ; https://doi.org/10.1039/D0CP03358H . 위 선형대수 식은 보고서의 검증 설계 도출이다.

### 7.3 모델 선정·FMI 상태 저장·최적화 판정

[제안] 다음 정보를 필수 상태/메타데이터로 관리한다: 가스 종별 재고 및 압력, 표면 face별 종결/점유·가역 저장량, 종단벽 상태, 고체 온도, 반응 진척량, 시간 의존 공급·배기 상태, geometry revision/닫힌 영역, solver 상태. 물성 provenance에는 pair, phase, T/p/coverage, measurement method, fitted model version, uncertainty, range, split ID를 저장한다. 재현성 판정은 중간 상태의 연속 재개와 동일 입력 이력 재실행의 차이를 비교하되, 동일 출력은 물리 모델의 정답을 의미하지 않는다.

각 후보에 적용범위 상태를 부여: valid-in-scope / model-discrepancy-unresolved / property-missing / geometry-out-of-scope / unattainable-target / validation-not-accepted. 노출/퍼지 시간 최적화는 검증된 입력 범위 내에서만 feasible 후보를 반환하고 미확립 물성은 민감도 구간 또는 명시적인 불가능 판정으로 처리한다. 수치 솔버가 계산을 끝냈다는 이유로 실제 레시피라고 승격하지 않는다.

## 8. 조사에서 남은 한계

- 모델 간 DR/BTR 비교는 실패 가능성을 수치로 보여 주지만 독립 실험에서 어느 모델이 더 정확한지는 별도 검증해야 한다.
- 정식 다기관 ALD conformality 재현 실패율, 동일 precursor/surface의 interlaboratory sticking 신뢰구간: not found. 석고 실험실 간 비교를 ALD의 실측 재현 실패로 인용하지 않았다.
- TMA/N₂·TiCl₄/N₂·MTS/H₂의 직접 실험 확산계수 및 uncertainty, 범용 포화 dose·desorption coefficient: not found.
- 임의 3-D geometry의 실측 국소 압력·표면종·열시간곡선과 실험 허용오차가 모두 공개된 raw 자료: not found.
- 일부 RSC/Wiley/Elsevier/PMC 본문 재접속은 403 또는 접근 제한이 있었다. 검색에서 제공된 원 논문 본문/초록과 기관 저장소를 교차 확인하였으며, 접근 불가한 상세 원자료·통계는 추정하지 않았다. NIST TN 표는 PDF 표 이미지까지 확인했다. Zenodo 등 raw 후보의 파일 다운로드, 직접 fitting 및 engine run은 미수행.
- 범용 엔진의 구체적인 허용오차, 실제 장비 압력 파형, 제품 승인 사양은 주어지지 않아 고정 수치를 만들지 않았다. 이 보고서는 문헌 기반 반증 설계이며 현장 공정 보증이 아니다.

## 9. 이 관점으로 우리 사례에서 바뀌는 것 → 근거

| 우리 사례 권고 | 출처 |
|---|---|
| Gordon의 AR²은 제한된 선별용; 공급 몰수와 반응 완료 조건을 별도 검사 | https://doi.org/10.1002/cvde.200390005 ; https://doi.org/10.1116/1.4973350 |
| 저온 메틸 잔류 반례를 먼저 통과; 상태 의존 반응률 및 도달 불가능 판정 | https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.4993597 ; https://doi.org/10.1021/acs.jpcc.9b11291 |
| DR–BTR 비교와 종단벽 상태, 침투 위치뿐 아니라 폭/기울기 검증 | https://doi.org/10.1039/D3CP01829F |
| 동일 dose라도 압력·시간을 별도 입력; Kn과 확산 종류의 기록 강제 | https://doi.org/10.1039/D4CP00131A ; https://doi.org/10.1016/j.ces.2011.11.026 ; https://doi.org/10.6028/NIST.TN.2279 |
| LHAR 실제 높이와 표면 상태를 계측; 다른 chip/조건 통째로 holdout | https://doi.org/10.1039/D0CP03358H ; https://doi.org/10.1039/D3CP01829F |
| 급확대/분기/closure에 1-D 자동 채택 금지, moving geometry 반증 실험 | https://doi.org/10.1063/1.2719193 ; https://doi.org/10.1103/PhysRevE.78.021103 ; https://doi.org/10.1111/jace.18226 |
| 공급 파형 및 가역 wall storage를 실제 purge 조건과 결합 | https://doi.org/10.3390/nano8060365 ; https://doi.org/10.1039/D0CP03358H |
| 열 결합은 측정된 온도 응답으로 반증, planar 물성을 분말에 무비판 전용 금지 | https://doi.org/10.1021/acs.chemmater.0c03644 |
| 타 공정 물성값을 그대로 공유하지 않고 실험 구조만 공유; 실험실 간 물성 산포와 경로 이력 기록 | https://doi.org/10.1021/i260040a020 ; https://www.sciencedirect.com/science/article/pii/S0017931010003893 ; https://research.tue.nl/p/en/research-outputs/hygric-buffering-capacities-of-uncoated-and-coated-gypsum-board |
| 멸균 pass/fail을 수송계수의 독립 검증으로 과장하지 말 것 | https://doi.org/10.1021/acsomega.0c04208 ; https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/hydrogen-peroxide-gas-plasma-file-name.html |
