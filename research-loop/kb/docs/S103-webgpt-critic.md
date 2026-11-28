---
id: S103-webgpt-critic
question_id: S103
domain: semiconductor-processes
source: webgpt-critic
title: 노광량과 초점 오차에 따른 선폭 허용창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DUV_LITHOGRAPHY 행의 공정 모델·실측 연결 한계
---
# S103 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S103 비판 연구 보고서 — 초점–노광량 행렬(FEM) 선폭 축약 모델이 성립하지 않는 조건

조사일: 2026-11-29 (한국 시간). 대상: 광학 투영 DUV 노광, 특히 현상·린스·건조 이후 식각 전 레지스트 CD(ADI CD). 일반적인 해설 대신 반증, 부정적 결과, 교정 실패, 관측 편향, 외삽 실패 및 검증 계약에 집중한다.

기존 보고서 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S103/webgpt.md (master, 읽은 blob SHA 3da6527123c333be776482ad813c0aa57f56df97). 기존 보고서는 역dose 기반 6계수 Bossung 응답면을 후보로 추천했고, Rayleigh 식과 실제 공정창을 구분했으며, 독립 실험 정확도는 승인하지 않았다. 이번에는 그 판단을 공격하는 새로운 원문을 우선하고, 비교에 필요한 식 및 판정 원칙만 재인용한다. Deep Research는 사용하지 않았다.

## 0. 반대 측 결론과 증거의 수준

**선폭 축약 모델은 특정 레시피의 보간기로는 사용할 수 있지만, 노광기 물리의 독립적으로 식별된 모델이나 인쇄 성공 판정기로 곧바로 승인하면 안 된다.** 이유는 다음과 같다.

| 반증 | 관측된 실패 또는 제한 | 직접 근거 |
|---|---|---|
| 단일 FEM에서 잘 맞는 모델이 새 패턴에서는 틀린다 | isolated line에 맞춘 KrF 레지스트 모델이 dense line, 특히 저dose에서 큰 오차를 보임 | Byers, Mack, Huang, Jug (2002), Microelectronic Engineering 61–62, 89–95, Fig. 1–2, https://www.lithoguru.com/scientist/litho_papers/2001_118_Auto%20Calibration_Litho%20Simulation%20Parameters_Using%20Multi_Data%20Sets.pdf |
| 선폭 합격과 패턴 합격이 서로 다르다 | ArF에서 line CD는 목표에 맞지만 space에 scum(잔류막)과 bridging(연결 결함) 발생; OPC가 이를 놓침 | Cheng, Neureuther, K. Kim, Ma, W. Kim, Hanratty (2002), Proc. SPIE 4691, Fig. 1–4, https://cden.ucsd.edu/internal/Publications/Archive/SFR/Lithography/MC_spie_02_ti.pdf |
| 기계적 붕괴가 광학 해상도보다 먼저 나타난다 | 193 nm 실험에서 CD와 남아 있는 라인 수를 각각 기록해야 했고, 최대 응력 근사식은 FEM 붕괴 분포와 잘 맞지 않았음 | Tanaka et al. (2004), J. Photopolym. Sci. Technol. 17(4), 527–534, Fig. 7, 10, https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf |
| 계측이 측정 대상을 변화시킨다 | 특정 ArF 레지스트에서 CD-SEM 최초 전자빔 조사에 따른 선폭 감소가 후속 반복 조사보다 큼 | Sullivan et al. (2003), Proc. SPIE 5038, https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage |
| 마스크 두께만으로 tilt를 설명할 수 없다 | 특정 OMOG 시뮬레이션에서 두께 변화에 따라 bulk phase가 바뀌어도 Bossung tilt는 거의 불변 | Shanker et al. (2015), Proc. SPIE 9635, 96350G, https://escholarship.org/content/qt9789n99x/qt9789n99x.pdf?t=ogbhck |

증거 등급을 다음과 같이 사용한다. [확립]은 정의·수학적 귀결 또는 해당 원문이 실제로 관측한 결과(해당 조건에 한정), [실무]는 일반적인 교정·계측 절차, [논쟁/미검증]은 제안된 메커니즘이나 보편화 주장, [설계 제안]은 TAKT를 위한 신규 판정 규칙이다. 관측된 반례가 있다고 모든 Bossung 모델이 실패한다는 뜻은 아니다. 반례의 범위를 벗어난 성능은 not found로 남긴다.

동일 DUV 레시피에서 독립적으로 측정한 6계수 전체와 완전한 FEM, 점별 추적 가능 불확도, 별도 눈가림 웨이퍼를 모두 갖춘 공개 자료: **not found**. 아래의 문헌 내 전이 실패, 수치표, 반증 설계는 정확도 승인과 구별된다.

## 1. (a) 공정 경계에서 생기는 오판: 실제 입력과 관측값은 다르다

### 1.1 물리 상태와 계측 상태의 경계

[설계 제안] 코팅 완료 → 노광(잠상) → PEB → 현상 → 린스/건조 → ADI 형상 → SEM/OCD 측정 → 식각의 시간 순서를 지킨다. 노광 직후에는 인쇄된 선폭을 확정하지 않는다. 관측 CD가 달라졌을 때 노광기 고장으로 단정하지 않고, 현상/건조의 형상 변화와 계측 편향을 먼저 분리한다. 이유는 Cheng의 현상 잔류물 반례, Tanaka의 린스 붕괴·팽윤 반례, Sullivan의 계측에 의한 선폭 감소 반례이다. 원문: https://cden.ucsd.edu/internal/Publications/Archive/SFR/Lithography/MC_spie_02_ti.pdf ; https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf ; https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage

측정값의 모형을 다음과 같이 분리한다.

$$
C^{obs}_{ijk}=C^{true}_{ij}+b_{tool}+b_{edge}(H,SWA)+b_{beam}(k,\mathcal H_{SEM})+\epsilon_{ijk}.
$$

C는 nm 단위 CD, i는 웨이퍼/필드, j는 패턴 위치 및 형상, k는 측정 회차, b_tool은 장비 교정 편향, b_edge는 에지 알고리즘·높이 정의에 의한 편향, H는 레지스트 높이(nm), SWA는 측벽각(°), b_beam은 SEM 조사 이력에 따른 편향(nm), ε는 나머지 측정오차(nm). 이 식은 설계용 관측 분해이며 편향들이 독립이거나 상수라는 뜻이 아니다. 편향별 실측 분리에는 별도 비교 계측이 필요하다. 근거: Villarrubia, Vladár, Postek (2004), NISTIR 7089, §2–4, https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7089.pdf

### 1.2 입력 계측의 숨은 가정과 기록 계약

| 입력 | 정의/단위 및 독립 측정 방법 | 실패/거부 조건 및 출처 |
|---|---|---|
| E_cmd, E_actual | 설정과 실제 웨이퍼 면 입사 노광량(mJ/cm²), 교정된 에너지 밀도계 및 펄스/스캔 로그. E=∫q(t)dt, q=mW/cm², t=s | 다른 면의 투과 에너지나 레지스트 내부 흡수량과 같지 않음. 실제 장비의 교정·균일성·불확도 필요. Laabs, Jones, Dowell (2002), NEWRAD, https://www.nist.gov/publications/dose-meter-calibration-system-193-nm |
| F_cmd, F_actual | 설정과 실제 초점 변위(nm 또는 µm), 장비 leveling/height 센서와 독립 초점 monitor; 참조면·부호·시각 기록 | 마스크/패턴별 best focus를 스테이지 위치의 참값으로 오인하지 말 것. Shanker et al. (2015), https://doi.org/10.1117/12.2197861 ; 독립 monitor 비교 Kritsun et al. (2007), https://doi.org/10.1117/12.715971 |
| p, w_m | 웨이퍼 스케일 피치(인접 동일 특징 중심 간격, nm), 실제 환산 마스크 선폭(nm); CD-SEM/독립 pitch 표준과 축소배율 확인 | nominal CD 및 피치만 같아도 주변 형상과 방향이 다른 패턴에 계수 공유 금지. Cheng et al. (2002), https://cden.ucsd.edu/internal/Publications/Archive/SFR/Lithography/MC_spie_02_ti.pdf |
| NA | 무차원, NA=n sinθ, n은 이미지측 굴절률, θ는 최대 광선 반각. 독립 pupil/광학 교정 및 매질 기록 | NA만으로 pupil 조명 형상, 편광, 수차, 마스크 위상 정보를 대체할 수 없음. Shanker et al. (2015), https://escholarship.org/content/qt9789n99x/qt9789n99x.pdf?t=ogbhck ; 실제 대상 장비의 NA 교정 원자료 not found |
| PAB/PEB/develop/rinse | 온도(°C 또는 K), 시간(s), 현상액 농도 및 린스 종류, 막두께(nm), 배치 키를 로그/실측 | 동일 E,F에서조차 CD·붕괴가 바뀜. Tanaka et al. (2004), Fig. 6–8, https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf |
| CD, validity | 사전 정의한 높이에서 좌우 에지 거리(nm), 패턴 존재 여부, 막 잔류, collapse 및 연결 결함; CD-SEM/단면 SEM/독립 계측 | SEM 반복성만으로 절대 정확도를 보증하지 않음. ISO 21466:2019 공개 범위 https://www.iso.org/standard/70944.html ; NISTIR 7089 https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7089.pdf |

여기서 표준/장비 자료는 일반 보고서와 일부 겹치지만, 반례의 독립 측정 계약에 필요한 최소 인용이다. 독립 광량계와 독립 초점 monitor의 동시 로그, 위의 모든 항목과 ADI CD를 연결한 동일 웨이퍼 공개 측정 이력: not found.

### 1.3 역문제: CD 한 값으로 dose와 focus를 동시에 찾을 수 없다

[수학적 반증] 기존 보고서의 후보에서 d=1−E0/E, f=(F−F0)/Fs라 하고 a01=0인 대칭 경우를 취하면 다음 식이다.

$$
\hat C=a_{00}+a_{10}d+a_{20}d^2+(a_{02}+a_{12}d)f^2.
$$

E,E0: mJ/cm², F,F0,Fs: nm, Fs>0, d,f: 무차원, a: nm. E>0에서 정의된다. 이때 C(E,F0+ΔF)=C(E,F0−ΔF)이다. 또 국소적으로 dC=C_E dE+C_F dF=0이면 C_E≠0일 때 dE=−(C_F/C_E)dF인 입력 변화가 같은 CD를 낸다. 따라서 측정 CD 하나로 두 입력을 역추정하는 문제는 원칙적으로 부족한 정보이다. 중심 f=0에서는 C_F=0일 수 있어 부호뿐 아니라 작은 초점 드리프트에 대한 민감도도 사라진다.

[설계 제안] 서로 다른 민감도를 갖는 두 관측 C1,C2를 쓰더라도 2×2 Jacobian J의 det(J)=C1_E C2_F−C1_F C2_E가 0에 가깝다면 분리할 수 없다. 측정 단위와 허용 오차로 스케일링한 뒤 특이값과 추정 불확도를 검사한다. C_E의 단위는 nm/(mJ/cm²), C_F는 nm/nm이다. 이 수학적 귀결은 원문의 역dose 전개와 독립 초점 monitor 연구를 적용한 것이며, 특정 장비의 조건수 수치 및 판정 임계값: not found. 근거: Mack & Byers (2003), Proc. SPIE 5038, https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf ; Kritsun et al. (2007), https://doi.org/10.1117/12.715971

## 2. (b) Rayleigh 근사, Bossung 곡선 및 공정창이 실패하는 조건

### 2.1 광학 스케일이 실측 선폭이 되는 것은 아니다

$$
R=k_1\lambda/NA,\qquad DOF_{\rm approx}=k_2\lambda/NA^2.
$$

λ: 진공 파장(nm), NA: 무차원, R: 해당 해상도 기준 길이(nm), DOF: 여기서는 전체 허용 초점 폭(nm), k1,k2: 정의·패턴·조건에 의존하는 무차원 계수. 절반 폭인지 전체 폭인지 먼저 맞춘다. 표준적 스케일 근거: https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion ; 고NA 근사 및 광경로차의 제한: https://www.lithoguru.com/scientist/litho_tutor/Tutor44%20%28Feb%2004%29.pdf

[수학적 반증] Rayleigh R에는 dose가 없으므로 ∂R/∂E=0이고, 실제 FEM에서 선폭의 dose 민감도가 0이 아닌 관측값을 표현하지 못한다. 또 동일 장비에서 k1=CD·NA/λ를 각 점마다 역산하면 어떤 CD든 설명할 수 있지만 이는 정의의 항등식일 뿐 예측이 아니다. DOF에도 CD 규격, 인쇄 실패 조건, EL이 명시되어 있지 않다. 2차원 공정창에서 추정한 유효 k2=DOF·NA²/λ는 선택한 CD 규격과 EL에서의 사후 요약이지 독립 물성 상수가 아니다.

[반대 결론이 성립하는 조건] Shanker, Sczyrba, Connolly, Waller, Neureuther (2015), Photomask Technology, Proc. SPIE 9635, 96350G, §3/Fig. 5의 193 nm, NA 1.4, σ=0.3의 OMOG 계산 실험에서는 흡수체 높이를 10% 범위에서 바꾸어 bulk phase와 Bossung 위치가 바뀌는데도 tilt는 크게 변하지 않았다. 모서리의 EM 회절 위상이 더 중요한 경우라는 저자 해석이다. 측벽각 변화는 CD에 영향을 주지만 위상과 tilt에 같은 효과를 주지 않는 사례도 제시한다. Fig. 10의 AIMS 측정은 위상 변화에 대한 검증이지 현상 후 CD의 직접 독립 검증이 아니다. 따라서 마스크 두께 하나를 변화시키면 tilt가 반드시 단조 증가한다는 레버는 기각한다. 이 결과의 보편성은 미검증. 원문 https://escholarship.org/content/qt9789n99x/qt9789n99x.pdf?t=ogbhck ; DOI https://doi.org/10.1117/12.2197861

### 2.2 저차 응답면의 구조적 제한: a01 하나로 충분한가?

기존 6항 모델은

$$
\hat C=a_{00}+a_{10}d+a_{20}d^2+a_{01}f+a_{02}f^2+a_{12}df^2.
$$

이 모델의 기하학적 제약은 다음과 같다.

$$
\left.\partial \hat C/\partial F\right|_{F=F_0}=a_{01}/F_s,\qquad
f_*(d)=-a_{01}/[2(a_{02}+a_{12}d)].
$$

f*는 ∂C/∂f=0인 정류점이며 분모가 0이 아닌 경우만 정의된다. 최적 공정창 focus와 반드시 같지는 않다. 즉 참조 focus에서의 기울기는 모든 dose에서 일정하도록 강제되며, 곡률이 0에 접근하면 정류점이 발산한다. 측정된 Bossung tilt가 dose에 따라 달라지거나, 서로 다른 패턴에서 다른 기울기를 갖는다면 잔차 구조가 생긴다. 필요하면 a11 df를 추가하되, 단순히 차수를 계속 늘리는 대신 그룹 홀드아웃에서 이득을 확인한다. 이는 원문에 대한 수학적 감사이며, Shanker의 연구가 이 6항 자체를 적합해 실패를 증명했다는 뜻은 아니다. 근거: 기존 보고서 및 https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf ; 마스크 위상/tilt의 기전 사례 https://doi.org/10.1117/12.2197861

[모델 우월성의 약화] Mack & Byers (2003), §V, Fig. 2–5의 기존 보고서 인용 수치를 다시 비교하면, 합성 4.1 nm RMS 잡음이 있는 시뮬레이션 생성 FEM에서 일반식과 물리 기반식의 적합 오차는 각각 4.53와 4.24 nm였다. 차이는 0.29 nm, 상대 감소 약 6.4%이다(계산: 0.29/4.53). 이는 실제 계측 홀드아웃 성능이 아니며 통계적으로 동등하다는 검정도 아니다. 실제 새 웨이퍼에서 6항의 우월성을 증명한 독립 반복 실험, 귀무가설 검정과 검정력: not found. 따라서 잡음이 존재할 때 더 복잡한 식의 우월성을 자동 채택하지 않는다. 원문 https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf

### 2.3 동일한 누적 노광량과 평균 focus가 다른 잠상을 만들 수 있다

[수학적 반증/설계 제안] 정규화 공간 세기 I(x,F)와 입사 조도 q(t)에 대해, 선형 에너지 축적 근사에서 위치 x의 국소 노광량 D(x)는

$$
D(x)=\int q(t)I(x,F(t))dt \approx \sum_k q_k\Delta t_k I(x,F_k).
$$

I는 무차원, x,F는 nm, D는 mJ/cm². 초점 고정이면 E I(x,F)로 축약되지만, 변동하면 일반적으로 E I(x,F_mean)과 같지 않다. 예컨대 I를 가상으로 I0−bF²(b 단위 nm⁻²)라 하면 dose 가중 평균 초점이 0이어도 초점 분산 v_F>0이면 D=E(I0−b v_F), 고정 F=0에서는 D=EI0이다. 두 이력이 같은 총 dose와 평균 F를 갖더라도 차이는 −Eb v_F이다. 이것은 합성 반례이며 실제 resist kinetics의 검증 결과가 아니다. Cheng 등의 threshold 산 생성 근사 및 현상 실패를 보라: https://cden.ucsd.edu/internal/Publications/Archive/SFR/Lithography/MC_spie_02_ti.pdf

따라서 축약 모델은 정적 FEM의 일정 초점 가정을 지키는 경우에만 평가하고, 변동 focus를 지원한다고 주장하려면 실제 스캔 위치별 focus/dose 시간 이력과 독립 CD 데이터가 필요하다. 그런 공개 동적 데이터와 모델 오차 경계: not found. 엔진의 시간 틱을 더 작게 나누거나 저장 복원이 정확하더라도 이 구조 오차는 제거되지 않는다.

### 2.4 공정창의 분모에 실패 셀을 포함해야 한다

[설계 제안] 다음은 관측된 결함을 공정창 정의에 포함하기 위한 계약이다. CD가 정의되는 영역을 D_print, 입력 교정 영역을 D_cal, 독립 검증 영역을 D_val이라 둔다.

$$
W_{safe}=\{(E,F)\in D_{cal}\cap D_{val}\cap D_{print}:L\le C\le U,\ G=1,\ H\ge H_{min},\ldots\}.
$$

L,U,C,H,H_min: nm, G는 사전 정의된 패턴 건전성(예: 공간 개방·라인 존재·붕괴 없음) 통과 플래그. 측벽각·거칠기 및 형상별 공정창의 교집합이 필요하면 추가한다. 직사각형 [F_L,F_H]×[E_L,E_H] 전체가 이 집합 안에 있을 때만 DOF=F_H−F_L(nm), EL=100(E_H−E_L)/[(E_H+E_L)/2](%)로 계산한다. 전체 폭 정의는 설계 선택이다. 실제로 공간 결함이 있는 창과 CD만의 창이 다를 수 있다는 직접 근거: https://doi.org/10.1117/12.474512 ; 붕괴 조건 근거 https://doi.org/10.2494/photopolymer.17.527 ; EL–DOF 방식 참조 Mack (1995), https://www.lithoguru.com/scientist/litho_papers/1995_45_Focus%20Effects%20in%20Submicron%20Optical%20Lithography_Part%204.pdf

[논쟁/미검증] 선폭 평균의 규격 충족 확률을 생산 수율로 바꾸거나 여러 결함 확률을 독립 곱으로 결합하는 것은 추가 가정이다. 수학적으로 평균 CD가 목표여도 모든 라인이 목표라는 결론은 성립하지 않는다. 결함과 CD가 같은 공정 원인에 의존할 때 독립 곱을 쓰지 않는다. 확률 공정창 방법의 출처는 기존 보고서 Mack et al. (2022), https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf ; 이 방법을 TAKT의 모든 DUV 레시피·결함에 적용할 수 있다는 독립 검증: not found.

## 3. (c) 발표 계수와 범위: 적합값을 독립 물성으로 오인하지 말 것

### 3.1 단일 FEM 교정의 실험적 전이 실패

Jeffrey Byers, Chris Mack, Richard Huang, Sven Jug, 2002, Microelectronic Engineering 61–62, 89–95, Automatic calibration of lithography simulation parameters using multiple data sets, §2–3, Fig. 1–6. DOI https://doi.org/10.1016/S0167-9317(02)00438-0 ; 공개 저자 PDF https://www.lithoguru.com/scientist/litho_papers/2001_118_Auto%20Calibration_Litho%20Simulation%20Parameters_Using%20Multi_Data%20Sets.pdf

[확립/실험적 반례] Fig. 1의 단일 isolated FEM에 잘 맞는 계수로 동일 M91Y 레지스트의 dense FEM을 계산한 Fig. 2에서는 특히 저dose에서 실험과 큰 차이가 난다. 두 데이터 세트를 함께 적합한 Fig. 3–4는 개선된다. 개선된 두 그림은 공동 교정 결과이지 제3의 웨이퍼에 대한 홀드아웃 결과가 아니다. UV210 사례에서는 초기 네 파라미터 교정으로 두 데이터에 맞추지 못하여 흡수 계수 B도 조정해야 했다. 이 연구는 독립적인 여러 연구실 재현시험이 아니라 저자들의 명시적 전이 실패 실험이다.

원문의 조정 조건과 수치(독립 계측 범위 아님):

| 항목 | M91Y KrF | UV210 KrF |
|---|---|---|
| 광학 및 패턴 | NA 0.63, annular 0.8/0.4, 300 nm isolated line 및 180 nm line/360 nm pitch | NA 0.7, σ=0.85, 160 nm isolated/dense trench, dense pitch 320 nm |
| PAB/PEB | 각각 130°C, 90 s | 각각 130°C, 90 s |
| 막 두께 | 415 nm | 393 nm |
| acid yield C (cm²/mJ) 초기 → 공동 적합 | 0.070 → 0.043 | 0.063 → 0.0375 |
| develop contrast R_n (무차원) | 8.0 → 15.65 | 23.0 → 34.4 |
| B (µm⁻¹) | 0.9, 별도 swing-curve 교정에서 고정 | 0.5(유사 resist 초기값) → 0.38(추가 적합) |
| R_max, R_min (nm/s) | 1090, 0.11, 고정 모델 입력 | 4050, 0.4, 유사 resist에 근거한 고정 모델 입력 |

출처: 위 PDF §3, 원 논문 DOI https://doi.org/10.1016/S0167-9317(02)00438-0. 범위 C=0.0375–0.043 및 R_n=15.65–34.4는 두 최적화 사례의 최종 값 범위일 뿐 산업 전체의 통계적 허용 범위나 독립 계측 범위가 아니다. 모델 구조 자체의 6항 a와도 다르다. 원문 로그 pre-exponential의 기저 단위·정의 및 독립 불확도까지 확인하지 못했으므로 범용값으로 전사하지 않는다.

[설계 제안] weighted residual objective:

$$
\chi^2=\sum_{i=1}^{N}\frac{[C_i^{obs}-\hat C(x_i;a)]^2}{u_i^2}.
$$

N: 유효한 관측점 수, C와 u_i: nm, χ² 무차원. 독립 오차 및 적정 가중치일 때 의미가 있다. 공분산 Σ가 있으면 r^TΣ^{-1}r로 바꾼다. 선형 계수 모델의 행은 φ_i=(1,d_i,d_i²,f_i,f_i²,d_i f_i²), 설계행렬 X의 크기는 N×6이다. E가 하나뿐이면 d가 일정해 열들이 종속된다. f=0만 사용하면 초점 항을 식별할 수 없다. 가중 행렬의 rank와 특이값으로 식별 가능성을 먼저 본다. 전체 CD 모델의 적합값에 물리적 의미를 주려면 별도 측정 및 민감도 확인이 필요하다. 원문 §2의 χ² 및 교정 부족 문제 근거: https://www.lithoguru.com/scientist/litho_papers/2001_118_Auto%20Calibration_Litho%20Simulation%20Parameters_Using%20Multi_Data%20Sets.pdf

### 3.2 고정 threshold가 공간의 현상 실패를 놓친 ArF 반례

Mosong Cheng, Andrew Neureuther, Keeho Kim, Mark Ma, Won Kim, Maureen Hanratty, 2002, OPC rectification of random space patterns in 193-nm lithography, Proc. SPIE 4691, DOI https://doi.org/10.1117/12.474512 ; 원문 https://cden.ucsd.edu/internal/Publications/Archive/SFR/Lithography/MC_spie_02_ti.pdf

원문의 실험 조건은 193 nm, NA 0.6, σ=0.75, PAR710(350 nm), AZ-20 BARC(82 nm)이다. Fig. 1–4에서는 −0.1∼−0.3 µm defocus에서 line CD가 목표에 맞아도 공간에 잔류막·브리지가 관측된다. line CD의 모델 RMS 오차는 5 nm로 보고되었으나 이러한 결함은 예측하지 못했다. 저자들의 현상 근사:

$$
A_c=1-\exp(-C_D E I),\qquad A_c>A_{th}\quad\Rightarrow\quad\text{현상되는 영역(근사)}.
$$

A_c: 정규화된 산 생성량, A_th: 무차원 임계치, C_D: Dill C(cm²/mJ), E: mJ/cm², I: 대면적 노광 기준 정규화 세기(무차원). I는 해당 연구에서 막 하부의 계산 세기이다. 선과 공간에서 같은 유효 threshold로 충분하다는 가정이 깨질 수 있으며, 저자는 용해 경로 차이를 근거로 가변 threshold를 제안한다. Fig. 6–8의 국소 테스트에서 15.5–17 mJ/cm²의 150/165 nm 공간은 scum, 170 nm 공간은 깨끗했다. 그 조건에서 정규화 peak I≈0.6이 분리 지표였으나 다른 레시피의 상수로 사용할 수 없다. 동일 조건의 독립적인 threshold 값·오차막대·다기관 재현: not found. (관련 원문 저자의 후속/병행 연구: Cheng & Neureuther, 2002, Proc. SPIE 4691, https://doi.org/10.1117/12.474526.)

[설계 제안] CD 회귀와 별개로 printability classifier 또는 측정된 결함 지도를 둔다. line과 space, line-end gap을 독립 feature type으로 관리한다. 임계 광량을 계산할 solver나 별도 계측이 없으면 0.6을 하드코딩하지 않고 UNKNOWN을 반환한다.

### 3.3 붕괴의 기계적 모델 자체도 검증에 실패한 사례

Keiichi Tanaka, Yoshiaki Yamada, Seiya Masuda, Masakazu Kobayashi, Woo-Kyu Kim, Clement Anyadiegwu, Munirathna Padamanaban, Ralph R. Dammel, 2004, 193 nm Resist Line Collapse Study by Modifying the Resist Polymer and Process Conditions with Utilizing FIRM Process, J. Photopolym. Sci. Technol. 17(4), 527–534. https://doi.org/10.2494/photopolymer.17.527 ; 원문 https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf

$$
\Delta P=2\gamma\cos\theta/S,\qquad
\sigma_{max}=6\gamma AR^2\cos\theta/p,\quad AR=H/C.
$$

원문 Eq. 1–2(기호 D를 여기서는 pitch p로 변경). γ: 표면장력 N/m, θ: 접촉각(rad; 계측 °는 변환), S: 공간폭 m, p: pitch m, AR: 높이 H와 선폭 C의 무차원 비, ΔP와 σ_max: Pa. 식은 해당 이상화된 모세관 및 응력 근사이다. ΔP의 단위는 압력 차이고 공간 좌표에 대한 압력 미분(Pa/m)이 아니다.

[확립/부정적 결과] 원문 §3.7–3.8/Fig. 10에서 σ_max 근사는 실제 FEM collapse 분포와 잘 일치하지 않았고, ΔP 근사는 상대적으로 더 잘 대응했다. 후자는 완전한 독립 붕괴 확률 예측기의 증명은 아니다. 같은 연구에서 surfactant 농도 증가가 resist A의 CD를 증가시키고 C의 CD를 감소시키며 B에서는 변화가 작았다(Fig. 6). 즉 린스 농도라는 하나의 레버의 효과 부호 자체가 수지에 따라 반대로 나타난다. 표면장력 감소가 항상 CD 개선이라는 주장은 기각한다. 특정 90 nm line, 막 330 nm, AR≈3.67에서 DI-water rinse 붕괴가 문제가 되었다. 이를 모든 레지스트 AR>3의 확정 붕괴 경계로 사용하지 않는다. 이 자료는 원문 자체의 부정적/조건부 결과이며 별도 독립 재현 연구는 not found.

[설계 제안] CD를 맞추더라도 형상 높이, 린스 상태 및 collapse flag가 독립적으로 필요하다. FEM에 관측 결함이 표시되어 있을 때만 그 교정 범위에서 결함 규칙을 학습한다. σ_max와 ΔP는 후보 특징량으로 기록할 수 있지만 임계값이나 탄성률을 CD 적합에서 역산해 독립 물성으로 승격시키지 않는다.

## 4. (d) 새로운 공개 FEM 근거 — 실측 그림과 수치표의 한계

### 4.1 최우선 추가 자료: CD와 남은 라인 수의 동시 FEM

Tanaka et al. (2004), §2 및 §3.5, **p. 530 Fig. 7 (PDF 4번째 페이지)**. URL https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf ; DOI https://doi.org/10.2494/photopolymer.17.527

기존 보고서에 없던 자료이다. Fig. 7에는 5개 PAB/PEB 설정별로 FEM CD 숫자와 standing line 수를 명암으로 함께 표시한다. 실제 실험은 Nikon NRS 305B, NA=0.68, 2/3 annular, binary reticle, 330 nm 막, AZ ArF 1C5D BARC, 2.38% aqueous TMAH, Hitachi S-9300 CD-SEM, Resist A(+5%), FIRM NC=7.5(정규화 농도) 조건이다. 기본 bake는 각각 130°C/90 s이다. 논문 §3.7에서 200 nm fixed pitch를 사용한다. 90 nm target, nine-line pattern이며 두 바깥 라인이 proximity effect 때문에 붕괴할 수 있어 저자는 일곱 라인이 서 있으면 좋은 결과로 본다. 이는 해당 테스트 패턴의 합격 기준이지 제품 전체의 yield 기준이 아니다.

PDF 스크린샷에서 직접 확인한 대표 셀은 아래와 같다. 숫자는 표에서 읽은 값이며 µm로 보이는 CD를 nm로 환산하였다. Fig. 7 자체의 축 단위 표기가 생략되어 있으므로 행의 dose는 mJ/cm², 열의 focus는 µm로 해석하는 가정이다(원 데이터 제공자 확인 전에는 단위 확정 상태로 등록하지 않는다). 작은 스캔 글씨 및 명암 때문에 전체 테이블을 정확히 전사하지 않았다. 아래는 읽기 쉬운 셀만의 예이며, 빈칸·붕괴 셀의 전체 레이블과 측정 장비 불확도는 not found/미확정이다.

| PAB / PEB (°C) | 행 dose 표기 | 열 focus 표기 | 원 CD 셀 | 환산 CD (nm) |
|---|---:|---:|---:|---:|
| 130 / 130 | 17.5 | −0.2 | 0.1247 | 124.7 |
| 130 / 130 | 17.5 | −0.1 | 0.1246 | 124.6 |
| 130 / 130 | 17.5 | 0.0 | 0.1283 | 128.3 |
| 130 / 130 | 17.5 | +0.1 | 0.1296 | 129.6 |
| 140 / 130 | 17.5 | −0.4 | 0.1210 | 121.0 |
| 140 / 130 | 17.5 | −0.3 | 0.1105 | 110.5 |

출처: Fig. 7, https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf . 숫자의 마지막 자리까지 검증용 정확도로 보장하지 않으며 별도 2인 전사와 교정된 원본 확인을 권한다. 색상/명암 범례의 standing line 수는 5–9개이며 빈 셀을 0 nm로 치환해서는 안 된다. 각 셀의 반복수, 절대 CD 불확도, 명암의 전체 디지털 레이블, 실제 시간별 dose/focus 로그 및 raw CSV: not found.

이 자료의 중요성은 큰 FEM을 찾았다는 데 그치지 않는다. 같은 그림에서 열 이력과 기하학적 생존 여부를 연결할 수 있으므로 CD 보간 성공과 붕괴 분류 성공을 분리해 검증할 수 있다.

### 4.2 공개 그림: 겉보기 적합 오차와 pitch 전이 오차를 직접 비교

Byers et al. (2002), Fig. 1–2 (저자 공개 PDF 4번째 페이지), Fig. 3–4 (5번째 페이지), Fig. 5–6. https://www.lithoguru.com/scientist/litho_papers/2001_118_Auto%20Calibration_Litho%20Simulation%20Parameters_Using%20Multi_Data%20Sets.pdf

Fig. 2의 실험 마커와 모델선을 구별해야 한다. 스크린샷으로 확인한 21.00 dose 계열의 focus 0.1 부근에서는 dense line 실험 마커가 약 200 nm인 데 비해 isolated-only 교정 모델선이 약 250 nm 이상이다. 약 50 nm 규모 차이는 그림 육안 판독(정밀 수치 아님)으로, 단일 pitch 외삽의 위험을 보여 준다. Fig. 4의 공동 교정으로 같은 dense 데이터에 훨씬 잘 맞는다. 정확한 CD 배열, dose/focus 축의 단위 표기를 포함한 기계 판독 원본, 각 마커의 기기 불확도, 새 독립 데이터에서의 RMSE: not found. 그림 판독 오차를 별도 기록한다. 원문의 실제 수치계수가 앞 절에 있는 반면, 이를 그대로 6항 계수로 변환할 수는 없다.

### 4.3 공개 그림: 필드 중심 FEM은 필드 전체를 대표하지 못한다

Haolin Zhang, 2002, Causal Analysis of Systematic Spatial Variation in Optical Lithography, UC Berkeley 박사학위 논문, UCB/ERL M02/27, §4.3 및 Fig. 4-16(p.61). https://www2.eecs.berkeley.edu/Pubs/TechRpts/2002/Archive/ERL-02-27.pdf

248 nm ASML/300, NA 0.57, σ=0.6, UV110 5400 Å(540 nm), nominal 220 nm line, 두 FEM 웨이퍼. 설정 초점 0∼−0.4 µm(0.1 µm 간격), dose 표기 21∼27 mJ(1 간격, 뒤 절은 mJ/cm²로 표기), Fig. 4-16은 die 중심의 resist CD-SEM 관측이다. 축은 약 0.18–0.24 µm CD. 필드 중심 이외 위치에서의 CD 변동 및 mask/광학계의 체계적 변동을 논문에서 분석한다. 목표 feature pitch를 Fig. 4-16의 각 곡선에 정확히 매핑하는 라벨, 개별 원시값 및 그 관측점의 계측 불확도: not found. 논문 다른 절의 electrical poly CD는 ADI resist CD로 사용하지 않는다. 이 문헌의 스크린샷 요청은 실패했으므로 실제 수치를 그림에서 직접 전사하지 않았다.

### 4.4 공개 그림: 측벽 거칠기/붕괴에 의해 광학 한계에 못 미친 사례

James V. Beach, Vivek Bakshi, Siew Dorris, Spencer Pearson, Kyle Spurlock, Patrick Holland, Chris Morris, 2001, International SEMATECH, INTERFACE 2001 Conference, Current Performance of 193 nm Resists. Are They Ready for Production? 원문 https://www.euvlitho.com/Publications/Current%20Performance%20of%20193%20nm%20Resists_%20Are%20They%20Ready%20for%20Production.pdf

Phase Shift Masks 절 및 Fig. 6A/B: 193 nm, NA 0.6, alternating PSM, target 100 nm dense lines. 390 nm 두께는 pattern collapse를 피하기 어려워 270 nm로 줄였으며, 두 line/space resist의 DOF는 약 0.4 µm라고 보고한다. 초점 이탈 시 측벽 거칠기가 나빠지는 단면 예가 함께 있다. Fig. 6A의 dose 계열은 LA1 13.5–15, LA2 32–36 mJ/cm²(범례). Fig. 7에는 반복 SEM 측정 시의 slimming 변화를 기록한다. 이 자료의 정확한 pitch 라벨, 개별 CD 수치/불확도, 동일 실험의 현상 이력 raw table: not found. PDF 텍스트와 그림 설명을 확인했으나 스크린샷은 접근 실패로 수치 전사하지 않았다. 이 자료를 현대 ArF 레지스트 전체의 성능 평가로 외삽하지 않는다.

### 4.5 계측 불확도의 실제 부정 사례와 반대 결과

| 원문 | 실제 측정 결과 | 잘못된 결론/적용 금지 |
|---|---|---|
| N. Sullivan, R.G. Dixson, B. Bunday, M. Mastovich, P. Knutruda, P. Fabre, R. Brandoma (2003), Proc. SPIE 5038, Metrology, Inspection, and Process Control for Microlithography XVII, https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage ; https://doi.org/10.1117/12.487598 | 특정 193 nm resist 및 500 eV 최초 측정에서 5 nm 넘는 선폭 감소; offset 보정 관련 CD 불확도가 최대 약 10 nm 수준까지 가능. 95 eV까지 낮춘 CD-AFM 전후 비교에서는 감소를 1 nm 이하로 줄인 결과 보고 | 10 nm를 모든 SEM의 표준불확도로 입력하거나 반복 측정 평균으로 첫 조사 편향이 제거된다고 가정하지 말 것. 반대로 모든 resist에서 큰 shrinkage가 필연적이라는 주장도 기각 |
| J.S. Villarrubia, A. Vladár, M.T. Postek (2004), NISTIR 7089, §2–4, https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7089.pdf ; https://doi.org/10.6028/NIST.IR.7089 | PAR-810의 48개 target, nominal 100/200/350 nm. Model-based top-down과 단면 SEM의 CD 차이 평균 3.5 nm, 표준편차 약 5 nm, 그 중 거칠기의 표준편차 기여 약 3 nm | 단면 SEM도 참값 오차가 있다. 차이 평균을 전부 charging/shrinkage로 돌리지 말 것. 이 자료에서 그 효과는 몇 nm 정도 이하로 제한된다는 저자 판단은 다른 resist로 일반화 금지 |

계측 수치들이 서로 모순된다는 뜻이 아니다. 레지스트, 조사 조건과 관측 정의가 서로 다르다. 이 자료는 해당 FEM의 동일 CD-SEM에 대한 불확도 성적서가 아니다. Tanaka Fig.7, Byers Fig.2, Zhang Fig.4-16의 점별 동일 계측 불확도와 공분산은 **not found**.

[수학적 예] 동일 측정 위치의 평균이 가진 표준불확도는 독립 반복의 무작위 성분만 1/√n로 감소한다. b의 불확도가 공통이면 u_mean²=u_b²+s_repeat²/n이다. 여기서 n=반복 측정 횟수, u_b,s_repeat는 nm. 상관되거나 측정 자체가 레지스트를 변형할 경우 단순 반복 독립성 가정도 깨진다. 위 NISTIR과 Sullivan 연구가 그 가정의 제한을 뒷받침한다.

## 5. (e) 홀드아웃: 결과를 보기 전에 실패할 수 있도록 설계할 것

### 5.1 기존 논문 반례를 정답으로 숨기지 않는다

[설계 제안] 두 종류의 공개 반증과 한 종류의 신규 독립 실험을 사용한다. 문헌 그림을 이미 읽었으므로 공개 데이터는 엄밀한 blind holdout이 아니다. 데이터 분할 및 점수 계산을 제시하지만 본 조사에서 실제 회귀를 실행하거나 독립 웨이퍼를 생산하지 않았다.

| 검증 팔 | 훈련/동결 | 시험 입력 이력 및 관측 | 반증 목적 |
|---|---|---|---|
| C1 pitch 전이 | Byers Fig. 1의 300 nm isolated; 원문 초기 계수 또는 우리 6항을 각자 별도 동결 | 같은 M91Y, NA 0.63, annular 0.8/0.4, 180/360 nm dense FEM의 Fig. 2 실측점만 비교; 각 점 일정 focus, nominal dose, 같은 PAB/PEB 130°C 90 s. 실제 조도 시간 로그 not found | 이미 전이 실패가 보고된 테스트. 기존 모델이 실패를 예견하거나 OOD 거부하는지 확인. Fig. 3–4로 재교정한 모델을 동일 Fig. 2에서 독립 승인하지 않음 |
| C2 PAB/PEB 전이 | Tanaka Fig. 7 가운데 PAB130/PEB130 표 중 valid cells와 명암 레이블을 전사하고 계수/분류기 동결 | PAB140/PEB130 표 전체를 별도 조건으로 보류. 193 nm, NA 0.68, 동일 Resist A/NC7.5; CD nm 및 standing line count 0–9. dose/focus 축 단위와 실제 시간 이력은 원 데이터 소유자 확인 전 미확정 | 열 이력이 다르면 OOD가 기본. 전이 기능을 명시적으로 주장한 후보만 정량 채점 |
| C3 신규 동일 레시피 웨이퍼 | 별도 웨이퍼 A의 FEM과 계측 교정만 이용, 모든 파라미터·결함 규칙·허용치 동결 | 아래 구체적 입력 설계의 새 웨이퍼 B, 별도 측정자 및 원시 CD/결함 데이터 블라인드 | 실제 정확도 승인용. 현재 독립 결과 not found |

원문 C1: https://www.lithoguru.com/scientist/litho_papers/2001_118_Auto%20Calibration_Litho%20Simulation%20Parameters_Using%20Multi_Data%20Sets.pdf ; C2: https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf . C3는 신규 실험 제안, 출판된 측정값이 아니다.

### 5.2 C3의 입력 이력, 관측량 및 공정창

구체적 시험 설계(모든 신규 설정값은 예시이며 장비 승인 및 안전한 공정창이 우선, 해당 실제 장비 레시피는 not found):

- 193 nm, NA 0.68, 200 nm pitch, 90 nm nominal resist line, 막 330 nm, annular 2/3, 동일 reticle·resist·BARC·rinse. 문헌 조건의 근거는 Tanaka §2–3. https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf
- E_i∈{17.5,18.0,18.5,19.0,19.5} mJ/cm² 및 F_j∈{−200,−100,0,100,200} nm의 25점 신규 FEM을 제안한다. 이 격자는 제안값으로 원문 전체 격자와 동일하다는 주장이 아니다. 장비에 허용된 조건 확인 후 측정 전에 고정한다.
- 고정 focus 팔: E_acc=0에서 시작하여 실제 q_k, Δt_k로 적산, 각 필드 노광 종료 E_i 도달 기록. 수치 검산에만 일정 q=10 mW/cm²를 가정하면 노광시간 E_i/10초(1.75–1.95 s)이다. 실제 scanner 이력은 not found.
- 추가 challenge 팔: 동일 E에서 F=−100,+100 nm를 각각 절반 dose로 적용한 것과 F=0 고정 비교. 이 팔은 모델의 static-FEM 범위 밖임을 미리 표시하고, 장비가 해당 노광을 지원할 때에만 별도 시행한다. 동일 CD가 나올 것이라고 사전에 가정하지 않는다. 실제 독립 동적 실험 결과: not found.
- PAB/PEB 각 130°C/90 s, 동일 현상 및 린스, 건조 완료 시점에서 ADI CD와 standing line 수·scum·bridge·collapse를 기록한다. 현상액 농도 등은 원문 참고, 정확한 운영 이력은 실제 장비 로그로 대체한다. 원문 근거 https://doi.org/10.2494/photopolymer.17.527 ; space 실패 근거 https://doi.org/10.1117/12.474512
- 필드 위치를 무작위화하거나 균형 배치하고, 별도 웨이퍼/로트/날짜 그룹을 분리한다. 실제 dose 및 focus monitor를 따로 저장한다. 동결 모델의 hash, 측정 순서, 최초 SEM scan 정보, 사전 계측 교정 성적서를 함께 보관한다. 별도의 측정자를 두고 원시 응답을 동결 예측 전에는 공개하지 않는다. 이는 프로젝트 설계 규칙이다.

### 5.3 오차의 분모와 사전 허용치

$$
e_i=\hat C_i-C_i^{ref},\quad
Bias=N^{-1}\sum_i e_i,\quad RMSE=\sqrt{N^{-1}\sum_i e_i^2},\quad
MAE=N^{-1}\sum_i |e_i|,\quad M=\max_i |e_i|.
$$

각 오차 단위 nm, N은 사전 지정한 계획 중 CD가 물리적으로 정의되고 계측 가능한 점 수이다. 계획점 N_plan, 측정 실패/누락 N_missing, 물리적으로 CD 미정의 N_noPrint, 모델 거부 N_abstain를 각각 보고한다. CD는 남은 라인의 조건부 응답이며 무너진 라인에 0 nm를 채우지 않는다. 별도 분류의 false-pass rate=FP/(FP+TN) (실제 불합격 중 예측 합격), 분모가 0이면 not found/undefined. coverage=N_pred/N_plan으로 모델이 유효한 숫자 또는 명시적 상태를 예측한 비율을 기록하되, 보수적 abstain을 별도 집계하여 성능 부풀리기를 방지한다. 제품에 적용한 운영창에서 false-pass가 특히 중요하다. 이러한 지표는 본 보고서의 판정 계약이다.

비교 불확도는

$$
u_{cmp,i}^2=u_{pred,i}^2+u_{ref,i}^2-2\,Cov(\hat C_i,C_i^{ref})
$$

로 표현한다. 모든 u는 nm, 공분산 nm². 공통 SEM 교정을 쓰면 독립이 아닐 수 있고 상관 오차 때문에 좋은 상대 일치가 절대 치수 정확도를 증명하지 않는다. 그림 추출 u_digit을 u_ref와 별도로 기록한다. JCGM 106:2012 의사결정 규칙 근거 https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf ; 계측 기전 근거 https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7089.pdf

사전 허용치 선정 예(프로젝트 결정이며 산업 표준이 아님): 90 nm target에 ±10% 규격을 가정하면 제품 half-budget B=9 nm, 그 중 모델 몫을 1/3로 합의하면 T=3 nm. 검증 전에 RMSE≤3 nm 및 각 지정점에서 |e_i|+2u_cmp,i≤3 nm, 승인 운영창 false-pass=0, 계획점 누락 0을 잠정 계약으로 정한다. 포함계수 2는 보수적인 예일 뿐 분포에 무관한 정확한 95% 보장은 아니다. 계측 또는 digitization 불확도가 이 예산보다 크면 불합격/판정불능이지 T를 사후 확대하는 사유가 아니다. 개별 제조 제품의 실제 허용 CD 및 모델 예산: not found. 3 nm는 계산된 예시이며 위 NIST 결과의 불확도를 해당 FEM에 대입하지 않았다.

그룹 분리: 행·열 일부만 홀드아웃하면 같은 웨이퍼 공간 편향과 공통 측정 오류를 공유할 수 있다. 전이는 pitch/recipe/wafer/tool group 전체를 보류해야 한다. 정적 보간이 주장이라면 같은 레시피 새 웨이퍼 내부 격자에 집중하고, 새 pitch까지의 물리 일반화를 주장할 때에만 C1을 정량 합격 요건으로 추가한다. 수학적으로 모델이 약속하지 않은 영역을 거부하는 것은 전이 오차 0이라는 의미가 아니다.

비교 후보: (1) valid-cell bilinear interpolation, (2) 단순 저차 다항식, (3) 역dose 6항, (4) a11을 포함한 후보. 측정 전에 동일 평가 조건을 고정한다. 모든 후보의 동결 이후에만 시험 값을 공개하고, 불합격 뒤 조정한 후보는 새 독립 웨이퍼로 다시 평가한다. 문헌의 같은 두 데이터에 공동 적합해 개선된 사례를 holdout으로 착각하지 않는 것이 핵심이다. 근거 https://doi.org/10.1016/S0167-9317(02)00438-0

## 6. 공통 물리 엔진 및 AMS의 판정 변경안

[설계 제안] 기존 보고서의 응답면을 폐기하지 않고 계약을 강화한다. 기본 구조는 CD regressor + printability/defect guard + observation model이다. 특정 레시피의 경험적 보간에서는 충분할 수 있으나 레시피 변경, 결함 및 원인 추정은 독립 검증 전 지원하지 않는다.

| 검증 게이트 | 추가 데이터/동작 | 실패 상태 |
|---|---|---|
| G1 관측 정의 | ADI/AEI 구분, top/mid/bottom, 최초 scan, SEM recipe, bias/uncertainty 및 pitch/mask 측정 ID | MEASURAND_UNVERIFIED |
| G2 입력 식별 | dose_cmd/actual, focus_cmd/actual/ref plane/sign, pupil/NA, 시간 이력, PAB/PEB/rinse recipe hash, feature geometry | INPUT_UNVERIFIED 또는 NONIDENTIFIABLE |
| G3 계수 출처 | independent_measured / calibrated / derived / synthetic 구분, train-group hash, 조건수 및 covariance | CALIBRATED_NOT_VALIDATED |
| G4 유효 영역 | 실제 표본 지원 영역, 결함 셀 mask, 독립 검증 영역을 따로 관리. OOD에서 숫자 clipping 금지 | OUTSIDE_MODEL_DOMAIN |
| G5 결함 및 형상 | scum/bridge/collapse/line-end와 CD를 별개 결과로 반환, 원인이 불명확하면 UNKNOWN | NO_PRINT / DEFECT_UNKNOWN |
| G6 검증 계약 | 시험 모델·허용치 동결, group holdout, coverage와 false-pass 보고, 계측 오차 불충분 시 보류 | VALIDATION_INCONCLUSIVE 또는 FAILED |
| G7 운영/AMS | CD 한 값으로 dose/focus 고장 레버를 자동 지목하지 않음. 독립 monitor/관측 상태 및 원인 식별 가능성 점검 | CAUSE_NOT_IDENTIFIABLE |

도메인/결함 거부는 제안된 엔진 동작이다. 현재 구현이나 AMS 코드는 수정하지 않았다. 다음 단계는 Tanaka의 Fig. 7 숫자·명암 표의 이중 전사, Byers Fig. 1–2의 마커 디지털화, 해당 측정 불확도 확보, 동일 레시피 새 웨이퍼 홀드아웃 순이다. 실제 그림의 단위/명암을 확인할 수 없으면 해당 검증을 판정불능으로 기록한다.

## 7. 조사 한계 및 반증의 해석

- 기존 webgpt.md 전문을 읽고 URL 목록을 별도로 비교했다. 주요 신규 1차 문헌은 Byers 2002, Cheng 2002, Tanaka 2004, Sullivan 2003, Villarrubia 2004, Shanker 2015, Zhang 2002, Beach 2001이다. 표준 정의 및 기존 모델 공격에 필요한 원문만 반복했다.
- Byers의 Fig. 1–4, Tanaka p.527 및 p.530 Fig.7, NISTIR 7089 p.3은 PDF 페이지 이미지를 확인했다. Cheng, Shanker, Zhang, Beach의 스크린샷은 캐시 접근 오류로 텍스트 또는 도표 설명만 확인했다. Sullivan은 NIST 저자 공식 초록과 서지 확인이며 전문 상세 계측 테이블은 not found. RIT Burkholder (2000) FEM은 공개 초록(https://repository.rit.edu/ritamec/vol10/iss1/2/)만 확인했고 PDF는 403이어서 수치 근거로 쓰지 않았다.
- 다기관 재현 실패 보고서 및 공식 철회 논문, 6항 compact Bossung의 보편적 우월성에 대한 독립 귀무 결과: not found. 대신 동일 논문 내 명시적 전이 실패, null/작은 효과(마스크 두께에 따른 tilt 불변, 특정 resist B의 작은 rinse-CD 효과), 실제 결함 누락, 불일치하는 기계적 근사식을 구분하여 제시했다.
- Tanaka 숫자표는 CD/standing count를 동시 제공하지만 전체 셀 전사와 절대 단위·계측 불확도의 확인이 완료되지 않았다. Byers의 수치는 그림 육안 판독과 저자의 적합값이며 신규 예측 계산 결과가 아니다. 동일 장비의 raw FEM CSV, 독립 6항 계수, 실제 시각별 입력 이력, 실제 홀드아웃 결과는 not found.
- 본 연구가 임의로 선택한 것은 정적 모델의 OOD 계약, 비교 후보, 홀드아웃 그룹, 시험 격자·가상 조도, 3 nm의 가상 판정 예산, 결함 분모 및 게이트 명칭이다. 이것들은 문헌에 보증된 숫자나 사용자 승인값이 아니다.
- 결론: **국소 CD 보간기 후보는 유지하되, 독립 정확도 및 인쇄 성공 판정의 승인 기준을 강화한다.** 성공한 패턴의 CD만 맞춘 결과를 전체 FEM이나 실제 수율의 검증으로 기록하지 않는다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 근거(전체 URL) |
|---|---|
| Rayleigh k1/k2를 실제 CD 계산 상수로 취급하지 않고, 실제 공정창 및 조명/마스크 조건을 요구 | https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion ; https://doi.org/10.1117/12.2197861 |
| 단일 FEM 적합을 독립 계수 검증으로 승격 금지, pitch/recipe 전체 홀드아웃 | https://doi.org/10.1016/S0167-9317(02)00438-0 ; https://www.lithoguru.com/scientist/litho_papers/2001_118_Auto%20Calibration_Litho%20Simulation%20Parameters_Using%20Multi_Data%20Sets.pdf |
| 선폭 회귀와 공간 개방/브리지/잔류막 판정 분리 | https://doi.org/10.1117/12.474512 ; https://cden.ucsd.edu/internal/Publications/Archive/SFR/Lithography/MC_spie_02_ti.pdf |
| 현상·린스의 CD/붕괴, 가변 레지스트 효과 및 응력 근사의 실패를 별도로 관리 | https://doi.org/10.2494/photopolymer.17.527 ; https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf |
| CD 수치와 라인 생존 상태를 함께 가진 실제 FEM을 추가, 빈칸을 0으로 채우지 않음 | https://www.jstage.jst.go.jp/article/photopolymer/17/4/17_4_527/_pdf (p.530 Fig.7) |
| SEM 최초 scan과 독립 CD 교정을 보존, 계측과 공정의 편향 분리 | https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage ; https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7089.pdf |
| CD만으로 dose/focus 원인 및 레버를 확정하지 않음, focus/dose monitor 및 시간 이력 확보 | https://doi.org/10.1117/12.715971 ; https://cden.ucsd.edu/internal/Publications/Archive/SFR/Lithography/MC_spie_02_ti.pdf |
| 국소 6항의 단순 후보 대비 우월성 및 실제 공정창 false-pass를 별도 검증 | https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf ; https://doi.org/10.1117/12.474512 |
| 독립 웨이퍼와 사전 허용치·불확도·결측 분모 동결, 근거 부족 시 승인 보류 | https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf ; https://doi.org/10.1016/S0167-9317(02)00438-0 |
