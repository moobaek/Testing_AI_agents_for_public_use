# S103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S103 · Focus–Exposure Matrix에서 printed linewidth의 축약 모델
## 현장 실무 · 표준 · 벤더 관점

- 조사 기준일: 2026-11-29
- 범위: 제조 현장에서 실제로 쓰이는 FEM, CD 계측, scanner dose/focus 보정, 공정창 확인, 표준·가이드, 벤더 공개 사례
- 중심 질문: 이산시간 제조 시뮬레이터가 focus–exposure matrix(FEM) 조건에서 인쇄 선폭(CD)을 어떤 축약 모델로 예측하고, 어떤 측정·검증 절차로 신뢰성을 부여할 것인가?

---

## 0. 결론 요약

**권고 모델은 공정·장비·패턴별로 보정하는 2차 Bossung 응답면이다.** 노광량 \(E\)와 초점 오프셋 \(F\)를 입력으로 받아 현상 후 resist critical dimension(CD)을 예측한다. 권장 기본식은 다음과 같다.

\[
u=\ln(E/E_0),\qquad v=(F-F_0)/F_s
\]

\[
\widehat{CD}_{ADI}
=\beta_0+\beta_Eu+\beta_{EE}u^2
+\beta_Fv+\beta_{FF}v^2+\beta_{EF}uv
\]

여기서 \(E_0,F_0\)는 해당 FEM의 기준 조건, \(F_s\)는 focus 정규화 척도(예: FEM focus step), \(\beta\)는 CD-SEM 또는 검증된 optical metrology로 얻은 공정별 계수다. 이 계수는 보편 상수가 아니다. **같은 wavelength·NA·illumination·reticle pattern·resist stack·track recipe·scanner family에 대해 별도로 식별**해야 한다. Nikon의 공개 CDU Master 설명은 실제로 FEM wafer에서 through-focus/through-dose CD 특성을 먼저 보정하고, 그 후 일반 wafer의 CD-SEM 또는 scatterometry 결과로 field별 고차 dose/focus 보정을 계산한다고 설명한다. [R6]

이 모델은 Rayleigh 식으로 CD를 직접 계산하는 모델이 아니다. Rayleigh resolution/DOF 식은 FEM 범위를 설계하고 결과의 물리적 규모를 확인하는 근사식이다. 실제 usable process window는 CD 허용범위뿐 아니라 패턴 결함, bridge/open, line profile, LWR, post-etch 결과를 함께 확인해 정한다. 22 nm 개발 사례에서 FEM의 소수 CD 측정만으로 얻은 process window는 PWC/PWQ 후 실제 창보다 일반적으로 넓었고, 최적 CD dose와 최소 defect dose가 달랐다. [R7]

**실제 제조에서는 CD 하나만 측정해 dose와 focus를 동시에 역산하지 않는 방향도 중요하다.** Hitachi의 공개 LithoVision 2011 사례는 CD-SEM profile에서 9개 MPPC 지표를 뽑아 각 지표의 focus-dose 모델을 만들고, 여러 추정 곡선의 교점을 dose/focus로 정했다. 단일 CD 관측값만으로 dose와 focus를 구분하기 어렵다는 현장 문제에 대한 사례다. [R4]

시뮬레이터 구현 권고는 다음과 같다.

1. 노광 단계의 입력은 wafer-plane dose, signed focus offset, wafer-side pitch, NA, pattern class, resist/underlayer recipe로 고정한다.
2. 출력은 우선 현상 후 resist CD(\(CD_{ADI}\))로 한정한다. Etch 후 CD(\(CD_{AEI}\))는 별도 etch-bias adapter로 연결한다.
3. 계수는 FEM CD 측정으로 식별하고, 별도 wafer/lot의 held-out CD 측정으로 검증한다.
4. FEM에서 실제 측정한 dose-focus 범위 밖에서는 외삽하지 않는다.
5. CD-only window와 defectivity-qualified window를 분리한다. CD가 맞아도 bridge/open, pattern collapse, resist flopover가 생길 수 있다. [R7]
6. 공정창·계수의 유효성은 recipe key로 관리한다. resist 두께, BARC, PEB, illumination, reticle, pitch, pattern density 또는 scanner mode가 바뀌면 기존 계수를 자동 재사용하지 않는다. [R5][R6][R8]

**공개자료의 한계:** 현장 벤더 사례는 FEM 그림, 평균 CD 표, 3σ 결과, 보정 전후 지표를 제공하지만, 49개 셀 전체의 raw CD 값과 완전한 metrology uncertainty budget을 함께 공개하는 경우는 드물다. Hitachi 자료에는 7개 slot의 평균 CD 표와 7×7 dose-focus 조건이 있지만, 7×7 각 셀의 raw CD 표는 not found. [R4]

## 1. 범위와 전제

### 1.1 모델 경계

이 보고서는 193 nm ArF projection lithography를 구체 사례로 사용한다. 모델 경계는 다음과 같이 둔다.

- 입력 wafer state: substrate/underlayer, BARC, resist 종류·두께, pre-apply bake(PAB), wafer topography.
- 노광: wavelength, numerical aperture(NA), illumination mode, reticle pattern, dose, focus offset, wafer/field position.
- 노광 후 처리: post-exposure bake(PEB), develop chemistry·농도·시간·온도.
- 출력: 현상 후 resist pattern의 linewidth, 즉 \(CD_{ADI}\).

이 경계가 필요한 이유는 resist 두께와 하부막의 반사 특성이 DOF와 printed CD에 영향을 주며, 동일 NA에서도 resist thickness에 따라 DOF가 달라질 수 있기 때문이다. Song, Kim, Lee의 2022년 ArF immersion 실험은 900 Å resist와 별도 2400 Å resist 조건을 구분해 사용했고, BARC의 굴절률이 다른 두 종류를 사용했다. [R8]

본 모델은 **현상 후 resist CD**를 예측한다. Etch 후 최종 선폭은 다음처럼 별도 공정으로 둔다.

\[
CD_{AEI}=CD_{ADI}+\Delta CD_{etch}
\]

\(\Delta CD_{etch}\)는 etch bias, mask erosion, sidewall profile, loading 등 etch adapter가 계산할 값이다. IRDS 2024는 process level에 따라 CD 측정 precision이 달라지고, etch bias는 pre-etch와 post-etch CD의 차이이므로 단순 CD 하나로 합치기 어렵다고 설명한다. ASML도 after-etch metrology를 실제 device structure를 확인하는 별도 계측 흐름으로 설명한다. [R1][R2]

### 1.2 이산시간 시뮬레이터 가정

30초 tick 기반 시뮬레이터라면 laser pulse 하나하나를 30초 timestep으로 풀 필요는 없다. 노광 이벤트 안에서 wafer-plane irradiance를 적분해 dose를 계산하고, 해당 field의 실제 focus map을 입력하면 된다.

\[
E(x,y)=\int_{t_0}^{t_1}I(x,y,t)\,dt
\]

출력 CD는 exposure event 직후가 아니라 PEB와 develop가 끝난 시점의 material state에 기록한다. PEB/develop를 모델에 포함하지 않는다면 이들의 조건을 고정된 recipe key로 관리해야 한다. TOK의 ArF resist 공개 process example도 PAB·PEB·developer 조건을 함께 제시하며, dose와 focus만으로 recipe를 정의하지 않는다. [R5]

### 1.3 가정과 적용 범위

- 기본 모델은 한 번의 projection exposure, 한 resist layer, 한 pattern family를 가정한다.
- 193 nm ArF dry와 ArF immersion은 같은 수식 형태를 사용할 수 있지만 계수는 공유하지 않는다.
- EUV, high-NA EUV, multi-patterning, phase-shift mask, OPC가 크게 다른 mask family는 별도 calibration key를 사용한다.
- line-space, isolated line, isolated space, contact/hole은 서로 다른 pattern class로 취급한다.
- 출력은 평균 CD다. LER/LWR, sidewall angle, top rounding, footing, bridge/open 확률은 필요하면 별도 observable 또는 defectivity adapter로 둔다. [R1][R4][R8]

## 2. 현장에서 실제로 하는 일

### 2.1 FEM은 resist vendor 조건을 출발점으로 만들고 CD를 측정한다

FEM에서는 wafer 또는 die/field마다 dose와 focus를 바꾸고, 현상된 pattern의 CD를 측정해 Bossung curve와 dose-focus process window를 만든다. KLA·GlobalFoundries·IBM의 22 nm 개발 논문은 FEM wafer를 만들 때 resist vendor recommendation을 바탕으로 dose/focus 조건을 정하고, wafer 한 축은 focus step, 다른 축은 dose step으로 노광한다고 기술한다. CD 측정 recipe는 process-limiting structure를 대상으로 하며, semi-isolated structure는 best focus, minimum-pitch structure는 best dose를 결정하는 데 사용한다. [R7]

이는 FEM grid를 임의의 균일 격자로만 만들면 안 된다는 뜻이다. grid의 중심과 step은 기존 recipe nominal과 공정 민감도를 기준으로 두고, critical pattern의 CD 변화가 충분히 관측될 범위를 포함해야 한다. 공개 사례의 grid는 서로 다르다. TOK의 dry ArF 예는 focus를 -0.15~+0.15 µm까지 0.03 µm 간격으로 보여주며, Hitachi/Nikon 사례는 dose 0.5 mJ/cm² 및 focus 20 nm 단위의 FEM 조건을 공개한다. 이 값들은 특정 장비·resist·pattern의 사례이지 표준 grid가 아니다. [R4][R5]

### 2.2 FEM 후에는 일반 wafer에서 CD uniformity correction을 한다

Nikon의 CDU Master 공개 설명은 다음 현장 흐름을 보여준다.

1. FEM wafer 한 장을 측정해 through-focus/through-dose CD 동작을 calibration한다.
2. 일반 wafer를 scanner에 노광한다.
3. CD-SEM 또는 scatterometry로 wafer CD uniformity를 측정한다.
4. CD error를 분석해 dose/focus 보정값을 만든다.
5. field별 고차 보정값을 sub-recipe로 scanner에 전달한다.

Nikon은 이 보정이 resist thickness, PEB temperature, wafer flatness, reticle components 등에서 생기는 CDU error를 보정한다고 설명한다. 또한 correction은 tool-specific tolerance와 limit에 맞춰 계산한다고 밝힌다. [R6]

Nikon 공개 사례의 수치는 현장 적용 폭을 보여준다. NSR-S620D의 50 nm isolated line 사례에서 초기 correction은 dose 3%, focus 50 nm였고, 보정 후 dose correction은 약 0.15%, focus correction은 20 nm로 줄었다. 회사가 제시한 CD variation은 약 0.2 nm였다. Intra-shot CD error는 60% 이상 감소했고 inter-shot error는 절반으로 줄었다. 실제 logic device gate 사례에서는 isolated line CDU가 inter-field와 intra-field 모두 40% 감소했고, dense feature는 10~25% 감소했다고 보고했다. 이 수치는 2011년 Nikon 사례이며 현재 모든 node·tool의 보장 성능으로 해석하면 안 된다. [R6]

### 2.3 CD-SEM의 profile 정보를 이용해 dose와 focus를 함께 추정하기도 한다

Hitachi High-Technologies의 LithoVision 2011 자료는 CD-SEM의 9개 MPPC(Multiple Parameters Profile Characterization) 지표를 사용한다. 공개된 지표는 LTR, RTR, LBF, RBF, PCD, TCD, LWB, RWB, BCD다. FEM wafer에서 각 지표별 focus-dose 모델을 만들고, production CDU wafer에서 얻은 여러 지표를 각각의 모델에 넣은 뒤, 추정된 focus-dose 결과를 합쳐 교점을 찾는다. [R4]

이 사례의 실무적 의미는 다음과 같다.

- 하나의 CD 수치만으로 dose와 focus를 각각 역산하려고 하면 두 영향이 겹쳐 해가 모호해질 수 있다.
- profile shape가 달라지는 지표를 함께 쓰면 두 원인을 구분하는 데 도움이 된다.
- forward prediction(주어진 dose/focus에서 CD 예측)과 inverse metrology(CD-SEM profile에서 dose/focus 추정)는 별도 문제다.
- 시뮬레이터가 linewidth만 필요하면 2차 CD surface부터 시작해도 되지만, scanner correction이나 fault diagnosis까지 하려면 profile vector 모델이 더 적절하다. [R4]

### 2.4 CD-only FEM 다음에 PWC/PWQ로 defectivity를 확인한다

Buengener et al.의 2010 ASMC 논문은 FEM, PWC(Process Window Centering), PWQ(Process Window Qualification)를 구분한다. FEM은 몇 개 구조의 CD 측정과 Bossung plot을 사용한다. PWC는 focus variation wafer와 dose variation wafer를 각각 만들고, 전체 die를 brightfield defect inspection해 systematic/random defect를 확인한다. PWQ는 더 민감한 inspection recipe로 더 상세히 defectivity를 확인한다. [R7]

해당 22 nm 사례에서 FEM은 1 wafer, 약 4시간; PWC는 focus/dose wafer 2장, 약 4시간; PWQ는 1 wafer, 약 1~2일로 보고됐다. FEOL 22 nm PWC에서는 4~10 SEM events per die를 sampling했다. 이 수치는 2010년 개발시설 사례의 작업량이며 현재 모든 fab의 공통 sampling rate는 아니다. [R7]

특히 이 논문은 CD 최적 dose와 defectivity 최적 dose가 다를 수 있음을 실제 사례로 보여준다. CA/CB dose PWC 결과에서 lowest-defect dose가 FEM의 optimal-CD dose와 달랐다. 따라서 simulator에서 다음 두 창을 분리하는 것이 안전하다.

\[
W_{CD}=\{(E,F): CD_L\le CD(E,F)\le CD_U\}
\]

\[
W_{fab}=W_{CD}\cap W_{defect}\cap W_{profile}
\]

CD window는 linewidth 예측으로 계산할 수 있지만, fab-qualified window는 결함 검사와 profile/line-shape 관측이 추가되어야 한다. [R7]

### 2.5 고용량 생산에서는 CD만이 아니라 process monitor를 직접 측정하는 방향이 있다

IRDS 2024 Metrology는 on-product effective dose/focus monitor가 기존 microscopy-based CD metrology를 process control에 보완한다고 기술한다. 해당 보고서는 공정 제어용 process monitor에서 dose metrology error가 1%(3σ), focus가 약 10 nm(3σ)까지 낮아진 사례 수준을 제시한다. 같은 문단은 process monitor의 P/T=0.1, dose 15%, focus 200 nm라는 수치도 함께 제시하지만, 이 값의 상세 denominator/적용 recipe가 해당 문단에서 충분히 정의되지 않으므로 simulator의 보편 허용오차로 바꾸면 안 된다. [R1]

ASML은 YieldStar diffraction-based optical metrology가 반복 패턴을 wafer의 지정 위치에서 측정하고, production line에서 lithography system으로 feedback해 real-time correction을 수행한다고 설명한다. 최신 YieldStar는 wafer batch당 수천 개 data point를 측정하며 after-etch metrology에도 사용된다고 한다. ASML은 e-beam이 더 높은 resolution을 제공하지만 상대적으로 느려 hotspot이나 post-pattern/etch 분석에 사용된다고 설명한다. 이는 HVM에서 CD-SEM 전체 측정만으로 공정을 제어하는 것이 아니라 optical process monitor, scanner sensor, e-beam hotspot review를 조합하는 실무를 보여준다. [R2]

## 3. 입력량의 정의와 계측 방법

### 3.1 Dose: setpoint가 아니라 wafer-plane integrated energy density

노광량은 wafer에 도달한 광 에너지의 면적당 적분값이다.

\[
E(x,y)=\int_{t_0}^{t_1}I(x,y,t)\,dt
\]

- \(E\): exposure dose, J/m² 또는 mJ/cm²
- \(I\): wafer-plane irradiance, W/m²
- \(t\): exposure time, s
- \(x,y\): wafer/field 위치

펄스 광원에서는 pulse energy를 합산하고 유효 노광 면적으로 나눠 dose를 구할 수 있다.

\[
E(x,y)\approx \frac{1}{A}\sum_{j=1}^{N_p}Q_j(x,y)
\]

여기서 \(Q_j\)는 j번째 pulse의 wafer-plane energy(J), \(A\)는 면적(m²), \(N_p\)는 pulse 수다. 1 mJ/cm²는 10 J/m²다.

**현장 데이터에서는 최소한 세 값을 분리해야 한다.**

- commanded dose: recipe에 입력한 dose
- source pulse energy: laser source의 pulse energy monitor 값
- wafer-plane dose: projection optics·illumination·field uniformity를 반영한 실제 wafer-plane dose

Zhao et al.은 2024년 193 nm ArF excimer laser에서 main optical path의 5%를 beam splitter로 분기해 pulse energy를 온라인 측정했다. 6 kHz에서 표준 energy meter 대비 평균 상대오차 0.22%, 최대 상대오차 0.56%, linearity 99.83%를 보고했다. 이 값은 **laser source pulse monitor**의 결과이며, wafer-plane dose의 정확도와 동일하지 않다. scanner optical transmission, field uniformity, wafer-plane calibration을 별도로 반영해야 한다. [R10]

Laabs, Keenan, Yang, Dowell의 2005 Applied Optics 논문은 193 nm excimer laser detector의 비선형성을 측정했다. 측정 범위는 detector에서 약 300 nJ~50 mJ였고, detector nonlinearity가 전체 범위에서 10% 이상인 경우도 관찰했다. 비선형성 측정의 typical expanded uncertainty는 k=2에서 0.6%였다. 따라서 dose meter는 단일 calibration factor만 적용하지 말고 pulse energy range, detector linearity, range switching, background response를 확인해야 한다. [R9]

실무 계측 record에는 wavelength, pulse width, repetition rate, sensor calibration date, detector range, beam splitter ratio, wafer-plane transmission/field correction, source pulse energy, recipe dose를 별도 필드로 저장하는 것이 좋다. Source monitor의 숫자를 wafer dose로 바로 복사하지 않는다. [R9][R10]

### 3.2 Focus offset: wafer surface와 best-focus plane의 signed distance

모델 입력은 scanner의 absolute Z가 아니라 pattern-specific best-focus 기준의 signed focus offset으로 정의한다.

\[
F(x,y)=z_{wafer}(x,y)-z_{best}
\]

- \(F\): focus offset, nm
- \(z_{wafer}\): 해당 위치의 wafer surface height, nm
- \(z_{best}\): FEM/monitor로 확인한 best-focus plane, nm

부호 convention은 장비마다 다를 수 있으므로 simulator 내부에서는 하나로 고정하고, 장비 data adapter에서 변환한다. \(F=0\)은 그 pattern·recipe의 best focus다. wafer leveling/height sensor의 값과 FEM에서 측정한 best focus를 함께 기록해야 한다.

Nikon은 NSR scanner의 focus correction에서 wafer leveling과 height adjustment를 scan 중 수행하고, field별 dynamic image-plane offset을 적용한다고 설명한다. Nikon의 2010 eReview는 phase-shift focus monitor(PSFM)와 contrast focus를 이용한 focus control 사례를 보고했다. 해당 사례에서 wafer 내 focus control은 3σ 15 nm 미만, 3일간 maximum-to-minimum focus variation은 5.5 nm 미만이었다. 이는 특정 Nikon tool·monitor·recipe 사례이지 일반 scanner specification은 아니다. [R8]

IRDS 2024가 보고한 on-product focus monitor error 약 10 nm(3σ)도 process monitor의 성능 사례로 볼 수 있다. 이 값과 Hitachi의 2011 dose/focus model accuracy(<20 nm focus)는 서로 다른 방법·조건의 결과이므로 단순 평균해서는 안 된다. [R1][R4]

### 3.3 Feature pitch: linewidth와 구분해서 저장한다

Pitch는 같은 방향으로 반복되는 feature의 동일 위치 간 거리다. line-space 구조라면 한 line과 다음 line까지의 주기다.

\[
p_{wafer}=\frac{p_{reticle}}{M}
\]

- \(p_{wafer}\): wafer-side pitch, nm
- \(p_{reticle}\): reticle-side pitch, nm
- \(M\): reduction factor(예: 4× reduction이면 \(M=4\))

Pitch와 linewidth는 같은 값이 아니다. 예를 들어 50 nm line / 250 nm pitch라면 단순 duty ratio는 \(50/250=0.20\)이다. Hitachi/Nikon 사례가 이 50 nm line, 250 nm pitch target을 사용했다. [R4]

Pitch는 reticle/design database에서 nominal을 가져오고, wafer에서는 CD-SEM 또는 scatterometry로 반복 주기를 확인하는 것이 실무적으로 적절하다. simulator에는 pitch뿐 아니라 pattern class를 함께 넣는다.

- dense line-space
- semi-isolated line
- isolated line
- isolated space
- contact/hole
- 2D pattern

TOK 자료에서 같은 193 nm dry ArF process라도 line-space, isolated line, isolated space의 DOF가 달랐다. Song et al.은 mask open area ratio가 달라지면 LWR와 필요한 exposure energy가 달라짐을 실험으로 보였다. 따라서 pitch만으로 모든 pattern dependence를 대체할 수 없다. [R5][R8]

### 3.4 Numerical aperture(NA): wafer마다 측정하는 값이 아니라 scanner optical configuration

\[
NA=n\sin\theta
\]

- \(n\): focus region medium의 refractive index, dimensionless
- \(\theta\): maximum incidence angle
- \(NA\): dimensionless

NA는 scanner lens/immersion mode의 optical property다. wafer마다 CD에서 추정하는 입력이 아니다. tool model, lens mode, wavelength, immersion/dry, illumination mode와 함께 recipe metadata로 고정한다.

Nikon NSR-S620D의 공개 specification은 193 nm ArF immersion, NA 1.35, 1:4 reduction을 제시한다. TOK의 193 nm dry ArF resist example은 NA 0.85, sigma 0.60 조건을 사용한다. 이처럼 장비·mode에 따라 NA가 달라지므로 NA를 누락한 채 dose/focus 계수를 다른 tool로 옮기면 안 된다. [R3][R5]

### 3.5 CD와 profile 계측

- CD-SEM: line/space CD와 profile waveform을 직접 확인하는 대표 계측. Hitachi의 MPPC 사례처럼 profile indices를 함께 추출할 수 있다. [R4]
- Scatterometry/OCD: 반복 패턴에서 회절 신호를 이용해 CD, profile, sidewall 등의 정보를 추정한다. ASML YieldStar는 diffraction-based metrology로 production line에 feedback하는 사례를 공개한다. [R2]
- E-beam defect inspection: 특정 hotspot 또는 defect를 고해상도로 확인하는 데 사용한다. CD-SEM/optical metrology와 동일한 역할이 아니다. [R2]
- CD-AFM/TEM 등 reference metrology: in-line CD tool의 calibration/verification을 위한 reference 측정에 사용할 수 있다. IRDS는 reference metrology의 precision이 in-line CD tool과 같거나 더 좋아야 하고, reference material이 실제 process level과 structure를 대표해야 한다고 강조한다. [R1]

CD-SEM 결과에는 stack material, surface condition, line shape, layout 주변 패턴이 waveform과 추출 CD에 영향을 줄 수 있다. IRDS는 193 nm resist의 e-beam damage 문제와 CD-SEM waveform 영향요인을 지적한다. 따라서 simulator calibration dataset에는 단순 CD 숫자뿐 아니라 tool ID, measurement recipe, edge extraction method, repeat count, reference calibration, site coordinates, uncertainty를 저장해야 한다. [R1]

## 4. 표준·가이드라인: 무엇을 근거로 삼을 수 있는가

### 4.1 표준 문서 목록과 조사 한계

아래 표는 이번 조사에서 식별한 표준·가이드의 **bibliographic pointer**다. ISO와 SEMI의 표준 catalog/license 조건 때문에 해당 규격의 normative text를 이 보고서에서 재현하거나 조항별 요구사항으로 해석하지 않았다. 따라서 아래 표의 title/version은 참조 경로이며, 조항별 acceptance criteria는 not found다.

| 기관 | 문서 | 이 보고서에서의 취급 |
|---|---|---|
| SEMI | SEMI P25, Specification for Measuring Depth of Focus and Best Focus | photolithography DOF/best-focus 관련 표준 문서 pointer. catalog status/현재 대체판의 조항별 내용은 not found |
| SEMI | SEMI P24, CD Metrology Procedures | CD metrology 관련 표준 문서 pointer. normative procedure·허용오차는 not found |
| SEMI | SEMI P19, Specification for Metrology Pattern Cells for Integrated Circuit Manufacture | metrology pattern cell 관련 문서 pointer. 실제 FEM pattern 선택 요구사항은 not found |
| ISO | ISO 21466:2019 | CD-SEM measurement 관련 문서 pointer. normative text 미검토 |
| ISO | ISO/TS 21383:2021 | SEM quantitative measurement 관련 문서 pointer. normative text 미검토 |
| ISO | ISO 16700:2016 | SEM image magnification calibration 관련 문서 pointer. dedicated CD-SEM에 적용되는 조항은 not found |
| VDA QMC | VDA Volume 5.3, Capability of Optical Sensors and Image Processing, 1st edition, May 2024 | optical metrology/scatterometry 계측 프로세스의 capability 검토에 참고. semiconductor lithography 전용 표준은 아님 |
| VDI/VDE | VDI/VDE 2600-1, VDI/VDE 2600-2 | VDA 5.3 bibliography에 measurement uncertainty/capability 관련 참조로 등장. lithography FEM 전용 규정은 not found |
| IEC/ISO | ISO/IEC 17025, ISO/IEC Guide 98-3(GUM) | calibration laboratory competence와 uncertainty 표현의 일반 참조. lithography-specific FEM acceptance criteria는 not found |
| ISO | ISO 22514-7 | measurement system/process capability 관련 일반 참조. lithography-specific FEM coefficient range는 not found |
| ASTM / SAE | lithography FEM dose-focus grid, CD response coefficient 또는 process window를 직접 규정하는 공개 표준 | not found |

SEMI 표준 catalog: https://store-us.semi.org/collections/standards  
SEMI Standards license agreement: https://www.semi.org/en/products-services/standards/license-agreement  
ISO 21466:2019: https://www.iso.org/standard/70944.html  
ISO/TS 21383:2021: https://www.iso.org/standard/70832.html  
ISO 16700:2016: https://www.iso.org/standard/65375.html  
VDA 5.3 PDF: https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf

SEMI/ISO 문서가 있다는 사실과, 그 문서가 특정 FEM grid, coefficient, tolerance를 요구한다는 주장은 구분해야 한다. 이번 공개 조사에서 모든 fab에 공통으로 적용할 수 있는 FEM grid size, dose/focus step, polynomial coefficient, CD tolerance를 정하는 현행 공개 규격은 not found다.

### 4.2 VDA 5.3을 어떻게 제한적으로 활용할 것인가

VDA Volume 5.3은 2024년 5월 1판으로 발행된 non-binding VDA recommendation이며, optical sensor와 image processing system의 measurement/inspection process capability를 다룬다. 이 문서는 optical system의 measuring system 자체와 production measurement process를 분리하고, combined uncertainty를 검토하는 구조를 제공한다. Scatterometry/OCD와 optical inspection을 simulator의 reference metrology로 연결할 때는 유용하지만, 전자빔 기반 CD-SEM의 lithography-specific standard로 대체해서는 안 된다. [R11]

VDA 5.3은 optical measurement 결과에 영향을 주는 요소로 scene/object, image-processing algorithm, training/reference dataset, environment, sensor, calibration, sampling arrangement 등을 분리해 다룬다. 또한 capability를 입증한 후 계속 self-learning하는 시스템은 behavior가 바뀌어 기존 capability proof의 유효성이 사라질 수 있다고 설명한다. 따라서 simulator의 held-out validation에서는 model version과 coefficients를 freeze해야 한다. [R11]

VDA 5.3의 bibliography에는 DIN EN ISO/IEC 17025, ISO/IEC Guide 98-3(GUM), DIN ISO 22514-7, VDI/VDE 2600-1/-2, AIAG MSA 등이 measurement uncertainty/capability 관련 문서로 나열된다. 이는 계측 검증 체계의 참고 목록이지, 이들이 모두 lithography FEM을 직접 규정한다는 뜻은 아니다. [R11]

## 5. 지배식과 축약 모델

### 5.1 Rayleigh resolution과 DOF 근사

전통적인 lithography scaling은 다음과 같이 쓴다.

\[
R=k_1\frac{\lambda}{NA}
\]

\[
DOF\approx k_2\frac{\lambda}{NA^2}
\]

- \(R\): resolution 또는 최소 인쇄 가능한 feature scale, nm
- \(DOF\): depth of focus, nm
- \(\lambda\): exposure wavelength, nm
- \(NA\): numerical aperture, dimensionless
- \(k_1,k_2\): 공정·mask·illumination·resist 조건에 의존하는 dimensionless factor

여기서 \(DOF\)는 보통 허용 focus 범위의 폭으로 다루지만, source별 정의와 best-focus 기준이 다를 수 있으므로 simulator 내부에서 full-width인지 ±half-range인지 명시해야 한다. 이 식은 resolution과 focus tolerance의 규모를 보는 first-order approximation이지, CD(E,F)의 실제 값을 계산하는 방정식은 아니다. Song et al.은 193 nm ArF immersion 실험에서 이 식을 사용해 \(k_1,k_2\)를 실험적으로 추출했다. [R8]

### 5.2 실제 process window는 측정된 CD·결함·profile의 교집합

CD만 보는 window는 다음과 같다.

\[
W_{CD}=\{(E,F)\mid CD_L\le CD(E,F)\le CD_U\}
\]

실제 fab-qualified window는 다음과 같이 확장한다.

\[
W_{fab}=W_{CD}\cap W_{defect}\cap W_{profile}
\]

여기서 \(W_{defect}\)는 bridge/open/printability 등 결함 조건을 만족하는 dose-focus 영역이고, \(W_{profile}\)은 sidewall/profile/LWR 조건을 만족하는 영역이다. KLA/IBM/GlobalFoundries의 22 nm 사례에서 FEM optimal-CD dose와 PWC optimal-defect dose가 서로 달랐고, FEM만으로 예측한 window가 PWC/PWQ 후 실제 window보다 넓었다. [R7]

### 5.3 시뮬레이터용 compact response surface

권장하는 최소 모델은 local second-order polynomial이다.

\[
u=\ln(E/E_0),\qquad v=(F-F_0)/F_s
\]

\[
\widehat{CD}_{ADI}
=\beta_0+\beta_Eu+\beta_{EE}u^2
+\beta_Fv+\beta_{FF}v^2+\beta_{EF}uv
\]

- \(E\): actual wafer-plane dose, mJ/cm²
- \(E_0\): FEM nominal dose, mJ/cm²
- \(F\): actual signed focus offset, nm
- \(F_0\): FEM best-focus reference, nm
- \(F_s\): normalization scale, nm. 처음에는 FEM focus step 또는 20 nm 같은 실험 척도로 둔다.
- \(\beta_0,\beta_E,\beta_{EE},\beta_F,\beta_{FF},\beta_{EF}\): CD 단위인 nm

이 식은 pattern family·recipe key마다 별도로 fitting한다. Dense line-space와 isolated line, isolated space의 계수를 하나로 묶지 않는다. 필요하면 \(u v^2\), \(v^3\) 항을 추가할 수 있지만, residual plot과 독립 holdout에서 비대칭/고차 효과가 확인될 때만 추가한다. 적은 FEM data에 고차항을 무조건 넣으면 overfit 위험이 있다. 현장 벤더가 공개한 고차 field correction은 scanner correction surface이지, 모든 layer에 공유 가능한 보편 CD 계수가 아니다. [R4][R6]

모델의 유효영역은 반드시 FEM 측정범위로 저장한다.

\[
E_{min}\le E\le E_{max},\qquad F_{min}\le F\le F_{max}
\]

측정범위 밖의 prediction은 extrapolation으로 표시하고, production-quality result로 간주하지 않는다.

### 5.4 dose/focus 역산이 필요한 경우: multi-index model

CD-SEM profile index를 여러 개 사용하는 경우에는 다음 형태를 쓸 수 있다.

\[
m_j=g_j(E,F)+\epsilon_j,\qquad j=1,\ldots,J
\]

\[
(\widehat E,\widehat F)
=\arg\min_{E,F}\sum_{j=1}^{J}w_j
\left[m_j-g_j(E,F)\right]^2
\]

- \(m_j\): wafer에서 측정한 profile index
- \(g_j(E,F)\): FEM으로 보정한 index별 dose-focus surface
- \(w_j\): index별 uncertainty/신뢰도 가중치
- \(\epsilon_j\): measurement/model residual

Hitachi 사례는 \(J=9\) MPPC indices를 사용했고, 개별 추정 곡선의 교점을 focus-dose로 정했다. 이 방법은 forward CD prediction을 위한 필수요소는 아니지만, simulator가 sensor diagnosis나 dose/focus fault inference까지 수행하려면 참고할 수 있다. [R4]

### 5.5 계측 불확도와 model error를 분리한다

독립적인 uncertainty source를 가정하면 CD prediction의 표준불확도 근사식은 다음과 같다.

\[
u_{CD}^2\approx u_{met}^2+
\left(\frac{\partial CD}{\partial E}\right)^2u_E^2+
\left(\frac{\partial CD}{\partial F}\right)^2u_F^2+
u_{model}^2
\]

- \(u_{met}\): CD reference metrology standard uncertainty, nm
- \(u_E\): dose measurement standard uncertainty, mJ/cm²
- \(u_F\): focus measurement standard uncertainty, nm
- \(u_{model}\): response surface residual/model uncertainty, nm

상관이 있으면 covariance term을 포함해야 한다. IRDS 2024는 dimensional metrology uncertainty를 precision, tool matching, sample variation, 기타 오차 성분으로 분리하고, reference metrology가 in-line tool과 동등 이상 precision을 갖도록 해야 한다고 권고한다. [R1]

## 6. 공개된 계수·수치·운영범위

### 6.1 공개 수치 비교

| 출처·장비/공정 | 공개된 조건·수치 | 실무적으로 의미하는 것 | 적용 제한 |
|---|---|---|---|
| Song, Kim, Lee (2022), ArF immersion | \(\lambda=193\) nm, NA 0.85~1.35, \(k_1\approx0.288\), \(k_2\approx0.745\). 1:1 L/S 38 nm CD at NA 1.35; DOF under 50 nm. DOF 측정은 2400 Å PR. | 실제 ArF immersion 실험에서 얻은 Rayleigh factor의 한 사례. NA가 커질수록 resolution이 좋아지지만 DOF는 줄어듦. | 특정 ASML XT-1900Gi/TEL Lithius Pro-I, p-type Si, BARC, Dipole Y35, sigma 0.98–0.82 조건. 다른 resist·mask·illumination으로 이전 불가. [R8] |
| TOK ArF resist product example | 193 nm dry ArF, NA 0.85, sigma 0.60, PR 250 nm, PAB/PEB 130°C 60 s, 2.38% TMAH 30 s. 130 nm L/S dose 19.6 mJ/cm². Focus images -0.15~+0.15 µm, 0.03 µm 간격. DOF@5% EL, ±10% CD: L/S 0.39 µm, iso-L 0.33 µm, iso-S 0.17 µm. | pattern class별 DOF가 다르고, 공급업체가 실제 resist recipe와 함께 process window를 제시하는 예. | product·stack·track·developer 조건에 종속. 페이지는 focus별 SEM image를 공개하지만 셀별 numeric CD table과 CD instrument uncertainty는 not found. [R5] |
| Hitachi/Nikon LithoVision 2011, NSR-S620D | Target 50 nm line / 250 nm pitch; CG4100 CD-SEM; FEM dose 11.1 mJ/cm² (0.5 step), focus 60 nm (20 nm step); sampling 25 points/chip, wafer edge 포함. | 실제 tool·track·pattern·sampling·dose/focus 조건을 가진 공개 사례. | resist chemistry/thickness, BARC, PAB/PEB, developer, full raw FEM matrix, CD-SEM uncertainty는 not found. [R4] |
| Hitachi/Nikon LithoVision 2011, 7×7 example | Dose 20.8, 21.3, 21.8, 22.3, 22.8, 23.3, 23.8 mJ/cm²; focus -60, -40, -20, 0, +20, +40, +60 nm. | 7×7 FEM-style dose-focus condition map의 공개 사례. | 49개 각 cell의 raw CD 숫자는 not found. [R4] |
| Nikon CDU Master, 50 nm isolated line | 초기 correction 3% dose, 50 nm focus; 보정 후 약 0.15% dose, 20 nm focus, 약 0.2 nm CD variation; intrashot error 60% 이상 감소, intershot error 절반. | FEM 기반 calibration을 일반 wafer의 CD metrology와 연결해 field별 scanner correction으로 적용하는 현장 예. | 2011년 vendor-reported result. 현재 장비·node의 보장치로 해석하면 안 됨. [R6] |
| Nikon/Hitachi logic device gate | CD-SEM CG4000; isolated line CDU inter-field/intra-field 1.1 nm/1.1 nm (3σ)에서 0.7 nm/0.7 nm; dense feature intra-field 1.6 nm에서 1.2 nm. | isolated와 dense pattern의 CDU response가 다르며 같은 보정률을 가정하면 안 됨. | 특정 STI logic device 사례. [R6] |
| IRDS 2024 lithography metrology | on-product effective dose/focus monitor의 metrology error 사례: dose 1%(3σ), focus 약 10 nm(3σ). 같은 문단의 P/T=0.1, dose 15%, focus 200 nm 수치는 별도 process monitor performance 문맥. | CD를 매번 직접 측정하는 대신 process parameter monitor를 함께 쓰는 HVM 방향. | 모든 fab/tool의 guarantee가 아니며, P/T 수치의 세부 denominator는 해당 문단만으로 확정할 수 없음. [R1] |
| KLA/IBM/GlobalFoundries 22 nm PWC | FEM 1 wafer/약 4 h, PWC 2 wafers/약 4 h, PWQ 1 wafer/약 1–2 days; FEOL 22 nm에서 4–10 SEM events/die. | CD-only FEM 이후 defectivity qualification을 별도 수행하는 실무. | ASMC 2010 development-facility case; 현행 모든 fab의 sampling/time 표준 아님. [R7] |

### 6.2 \(k_1,k_2\)와 CD surface 계수를 혼동하면 안 된다

Song et al.의 \(k_1=0.288\), \(k_2=0.745\)는 resolution/DOF scaling factor다. 이것은 특정 layer의 \(\beta_E,\beta_F,\beta_{EF}\) 등 printed-CD response coefficient가 아니다. 이 논문은 ASML XT-1900Gi ArF immersion scanner, TEL Lithius Pro-I track, p-type silicon, 두 종류 BARC, 900 Å positive immersion PR, Dipole Y35, sigma 0.98–0.82 조건을 사용했다. 38 nm CD는 NA 1.35에서, 44 nm CD는 NA 1.2에서 관찰됐고, DOF 측정을 위해 PR thickness를 2400 Å로 높인 실험도 별도로 수행했다. [R8]

같은 논문은 38 nm CD/NA 1.35에서 DOF가 50 nm 미만이라고 보고했고, 100 nm CD layer에서는 NA 1.35에서도 PR thickness를 약 75 nm까지 늘릴 수 있는 조건을 보여준다. 즉 DOF와 resist thickness의 관계가 단순한 \(k_2\lambda/NA^2\) 하나로 닫히지 않는다. 반사광과 하부막의 optical response가 resist 내부 간섭을 바꾸기 때문이다. [R8]

### 6.3 현장 공개 자료에서 찾지 못한 값

- 서로 다른 fab/tool/layer에 공통으로 적용할 수 있는 CD(E,F) polynomial coefficient range: **not found**.
- Nikon, ASML, KLA가 공개한 production scanner correction surface의 전체 numeric coefficient table: **not found**.
- Hitachi 2011 Experiment 2의 49개 FEM cell별 raw CD table: **not found**.
- Hitachi CG4100의 해당 실험에서 사용한 CD measurement expanded uncertainty 또는 gauge R&R: **not found**.
- TOK 공개 process example의 focus별 numeric CD table과 CD metrology uncertainty: **not found**.
- KLA PWC 22 nm case의 전체 die-level raw defect count와 per-cell numeric CD table: **not found**.
- 현재 2026년 HVM 특정 layer의 recipe별 dose/focus process window와 CD-SEM uncertainty를 함께 공개한 complete dataset: **not found**.

## 7. 공개 FEM/계측 자료와 raw table·figure 위치

### 7.1 Hitachi High-Technologies, LithoVision 2011

- 저자: Kyoungmo Yang, Yutaka-Hojyo, Norio Hasegawa, Hideo Sakai, Lorena Ferry
- 기관: Hitachi High-Technologies
- 행사/연도: LithoVision 2011
- 제목: “A Technique to Measure Dose and Focus Based on CD-SEM”
- URL: https://www.nikonprecision.com/ereview/spring_2011/pdf/Msr_DoseFocusBasedon_CDSEM_Yang_Hitachi.pdf

원문에서 확인할 위치:

| PDF slide/page | 자료 | 공개된 값 |
|---|---|---|
| Slide 4 / PDF page 5 | MPPC profile diagram | 9개 profile index 이름과 정의 |
| Slide 5 / PDF page 6 | FD model workflow | FEM wafer의 index별 focus-dose surface 생성, CDU wafer에서 index 측정 후 교점으로 dose/focus 추정 |
| Slide 6 / PDF page 7 | Experimental 1 model generation/validation | CD-vs-focus curves, dose/focus fit plots; \(R^2=0.9996\) dose, \(R^2=0.9969\) focus |
| Slide 6 / PDF page 7 | Experimental 1 setup | Nikon NSR-S620D, Lithius ProVi, 50 nm line/250 nm pitch, CG4100 CD-SEM, FEM dose 11.1 mJ/cm²(0.5 step), focus 60 nm(20 step), 25 points/chip |
| Slide 7 / PDF page 8 | **Measurement Result (Average) table** | 7 slot별 setpoint dose/focus, measured dose/focus, CD raw average |
| Slide 7 / PDF page 8 | 3σ plots | dose 0.34–0.43 mJ/cm², focus 10–11 nm, CD 5.0–5.2 nm로 표시 |
| Slide 11 / PDF page 12 | Experiment 2 dose/focus condition map | 7×7 dose 20.8~23.8 mJ/cm², focus -60~+60 nm |
| Slide 12 / PDF page 13 | Before/after correction CD map and CD result | 3σ CD 2.572 nm → 1.954 nm, 32% improvement |

Slide 7의 평균 결과 table은 다음과 같다. 이 값은 setpoint와 실제 측정값을 함께 공개한다.

| Slot | Setpoint dose (mJ/cm²) | Setpoint focus (µm) | Measured dose (mJ/cm²) | Measured focus (µm) | CD (nm) |
|---:|---:|---:|---:|---:|---:|
| 1 | 10.60 | 0.060 | 10.47 | 0.058 | 71.60 |
| 2 | 11.60 | 0.060 | 11.39 | 0.057 | 61.50 |
| 3 | 10.85 | 0.060 | 10.67 | 0.061 | 69.20 |
| 4 | 11.35 | 0.060 | 11.12 | 0.059 | 64.20 |
| 5 | 11.10 | 0.060 | 10.91 | 0.069 | 66.60 |
| 6 | 11.10 | 0.060 | 10.92 | 0.066 | 66.50 |
| 7 | 11.10 | 0.060 | 10.92 | 0.069 | 66.50 |

주의할 점:

- 표의 CD는 50 nm target pattern의 측정값이며, target label 50 nm를 실제 measured CD 50 nm로 바꾸면 안 된다.
- 자료는 litho tool variation과 offset이 측정 결과에 포함된다고 명시한다.
- 세 wafer가 같은 litho condition으로 인쇄됐고, dose variation <0.1 mJ/cm² 및 defocus variation <20 nm라는 결론을 제시한다. 자료는 이를 process variation과 measurement uncertainty가 포함된 값으로 설명한다. 따라서 이 수치를 순수한 계측기 표준불확도라고 해석하면 안 된다.
- 저자는 dose/focus 측정의 estimated accuracy를 각각 <0.1 mJ/cm², <20 nm로 제시한다. CD-SEM CD measurement uncertainty 자체는 not found.
- Slide 7의 dose/focus fit \(R^2\)는 해당 모델의 setpoint-measurement 관계 확인값이지, CD prediction RMSE나 독립 wafer CD validation score가 아니다. [R4]

### 7.2 TOK ArF resist manufacturer example

- 제조사: Tokyo Ohka Kogyo(TOK)
- 문서: ArF photoresist product/process example
- URL: https://www.tok.co.jp/eng/products/semiconductor/technology/arf

원문 위치는 product page의 ArF process example 및 focus별 SEM image 영역이다. 130 nm L/S 예의 조건은 193 nm dry ArF, NA 0.85, sigma 0.60, PR 250 nm, PAB/PEB 130°C 60 s, developer 2.38% TMAH 30 s, dose 19.6 mJ/cm²다. Focus image는 -0.15~+0.15 µm까지 0.03 µm step으로 공개되어 있다. DOF@5% EL, ±10% CD는 L/S 0.39 µm, iso-L 0.33 µm, iso-S 0.17 µm다. [R5]

이 자료는 공급업체가 recipe와 함께 process window 정보를 제공하는 실무 예다. 다만 각 focus image의 numeric CD table, CD-SEM model, repeatability, uncertainty budget은 not found.

### 7.3 Song, Kim, Lee (2022) ArF immersion experiment

- Jungchul Song, Chae-Hwan Kim, Ga-Won Lee
- 2022, *Micromachines*, 13(11), 1971
- DOI: https://doi.org/10.3390/mi13111971
- Open PDF: https://mdpi-res.com/d_attachment/micromachines/micromachines-13-01971/article_deploy/micromachines-13-01971-with-cover.pdf?version=1690756897

원문 위치:

- Figure 1: 38 nm 1:1 line-space CD-SEM image 및 NA에 따른 resolution.
- Figure 2: NA별 DOF 및 2400 Å PR cross-section.
- Figure 3: 100 nm CD pattern의 NA별 DOF와 약 75 nm PR 두께 사례.
- Figure 4: mask open area ratio에 따른 LWR 및 exposure energy.
- Figure 5: PR thickness 1100, 2100, 2300, 3300 Å 조건의 DOF 변화.

이 논문은 실제 CD-SEM/FE-SEM image와 process condition, \(k_1,k_2\)를 공개하지만, 모든 FEM cell의 machine-readable raw CD table과 metrology uncertainty budget은 not found. [R8]

### 7.4 KLA/IBM/GlobalFoundries 22 nm PWC case

- Ralf Buengener, Carol Boye, Bryan N. Rhoads, Sang Y. Chong, Charu Tejwani, Sean D. Burns, Andrew D. Stamper, Kourosh Nafisi, Colin J. Brodsky, Susan S. Fan, Sumanth Kini, Roland Hahn
- “Process Window Centering for 22 nm Lithography”
- IEEE/SEMI Advanced Semiconductor Manufacturing Conference(ASMC), 2010, pp. 174–178
- 공개 PDF: https://datasheet.datasheetarchive.com/originals/crawler/kla-tencor.com/27f0be8e2126a197aceea41a7fd1a292.pdf

원문 위치:

- Table I: FEM/PWC/PWQ 비교 및 time-to-result, wafer count
- Figure 1: focus/dose modulation wafer layout
- Figures 2–4: systematic bridge defect map, CD-optimal과 defect-optimal dose 차이
- Figures 5–7: resist별 dose/focus defectivity 결과

이 자료는 raw numeric CD matrix보다는 inspection map과 defectivity plot을 제공한다. 전체 die raw defect count는 공개되지 않아 not found. [R7]

## 8. Held-out validation case

### 8.1 공개자료를 이용한 validation design

공개 수치 중 validation design에 가장 구체적인 사례는 Hitachi/Nikon LithoVision 2011 Experimental 1이다. 아래는 실제 source에 있는 값과 validation 설계를 위해 추가로 고정해야 할 가정을 구분한 것이다.

**Calibration set**

- FEM wafer의 target: 50 nm line / 250 nm pitch
- Scanner: Nikon NSR-S620D
- Track: Lithius ProVi
- CD metrology: Hitachi CG4100 CD-SEM
- FEM dose center: 11.1 mJ/cm², 0.5 mJ/cm² step
- FEM focus center: 60 nm, 20 nm step
- Sampling: 25 points/chip, wafer edge 포함
- Fit: FEM wafer에서 CD/profile response surface를 fit한다. [R4]

**Held-out wafer set**

슬롯 5–7은 같은 nominal litho condition으로 인쇄된 3개 wafer로 보고돼 있다. 이 세 wafer를 fit에 사용하지 않고 held-out validation으로 둔다.

| Held-out wafer | Dose setpoint (mJ/cm²) | Focus setpoint (nm) | Measured dose (mJ/cm²) | Measured focus (nm) | Reference CD (nm) |
|---:|---:|---:|---:|---:|---:|
| Slot 5 | 11.10 | 60 | 10.91 | 69 | 66.60 |
| Slot 6 | 11.10 | 60 | 10.92 | 66 | 66.50 |
| Slot 7 | 11.10 | 60 | 10.92 | 69 | 66.50 |

실제 dose와 focus는 setpoint가 아니라 measured value를 model input으로 사용한다. source는 이 표의 measured values에 litho tool variation과 offset이 포함된다고 밝힌다. [R4]

### 8.2 예측 observable과 error 정의

예측 observable은 현상 후 wafer의 mean \(CD_{ADI}\), 단위 nm로 둔다. 원문에서 CD measurement가 post-develop인지 post-etch인지 완전히 명시하지 않으므로, 여기서는 **post-develop resist CD라는 가정**을 둔다. 실제 stage가 다르면 해당 stage를 명시하고 etch bias를 분리해야 한다.

각 held-out wafer i의 error:

\[
e_i=\widehat{CD}_{i}-CD^{ref}_{i}
\]

단위는 nm다. N=3 wafer-level observations를 사용한다.

\[
Bias=\frac{1}{N}\sum_{i=1}^{N}e_i
\]

\[
MAE=\frac{1}{N}\sum_{i=1}^{N}|e_i|
\]

\[
RMSE=\sqrt{\frac{1}{N}\sum_{i=1}^{N}e_i^2}
\]

- Bias: signed systematic error, nm
- MAE: mean absolute error, nm
- RMSE: root mean square error, nm
- N: held-out wafer 수. 여기서는 3.

25 points/chip의 site measurement를 wafer-level independent sample 25개로 부풀려 계산하지 않는다. wafer 안의 sites는 nested observations이므로 wafer mean과 within-wafer spread를 따로 보고한다.

**공개자료로 실제 계산 가능한 범위:** reference CD는 66.60, 66.50, 66.50 nm이고 mean은 약 66.53 nm다. 그러나 Hitachi FEM wafer의 full raw CD grid와 fitted response coefficients는 공개되지 않았다. 따라서 \(\widehat{CD}_i\), \(e_i\), MAE, RMSE의 실제 값은 not found이며, 이 보고서는 해당 공개 결과에 대해 validation pass를 주장하지 않는다. [R4]

### 8.3 tolerance를 결과를 보기 전에 정하는 방법

Acceptance tolerance를 공개 결과의 scatter나 model residual을 보고 나서 정하면 안 된다. 다음 순서로 사전 등록한다.

1. 제품/레이어의 CD lower/upper specification \(CD_L,CD_U\)와 nominal target \(CD_T\)를 확정한다.
2. 모델에 배정할 CD error budget을 product/process owner가 정한다. 예를 들어 nominal에서 spec boundary까지의 여유를 \(B=\min(CD_T-CD_L,CD_U-CD_T)\)로 두고, 그중 model에 배정할 비율 \(\alpha\)를 결과를 열기 전에 결정한다.
3. CD-SEM reference measurement의 expanded uncertainty \(U_{ref}\)를 별도 gauge study/reference calibration으로 산출한다. Hitachi 공개 자료의 <0.1 mJ/cm² dose, <20 nm focus accuracy는 CD-SEM uncertainty가 아니다.
4. 독립 uncertainty budget을 가정할 경우, model prediction에 남는 허용오차를 다음과 같이 정할 수 있다.

\[
T_{model}=\alpha B
\]

\[
T_{prediction}=\sqrt{T_{model}^2-U_{ref}^2}
\]

단, \(U_{ref}<T_{model}\)이어야 한다. 이 식은 uncertainty budget을 위한 제안이며, 특정 표준이 강제하는 lithography formula는 아니다. 상관된 uncertainty source가 있으면 covariance를 포함해야 한다.

5. holdout set을 unblind하기 전에 \(\alpha\), \(CD_L\), \(CD_U\), \(U_{ref}\), pass metric, model version, coefficients, pattern/recipe key를 기록한다.
6. 사전 합의된 기준에 따라 RMSE와 maximum absolute error를 모두 보고한다. 3-wafer sample은 tail probability를 인증하기에 작으므로, full validation에서는 독립 wafer/lot과 process-window edge condition을 추가한다.

Hitachi 사례에는 제품 CD LSL/USL와 CD-SEM expanded uncertainty가 공개되지 않았다. 따라서 이 공개 사례의 **numeric acceptance tolerance는 not found**다. 50 nm target label이나 66.5 nm measured mean에서 tolerance를 임의로 추정하지 않는다. [R4][R11]

### 8.4 full-window holdout은 별도로 필요하다

슬롯 5–7은 nominal 근처의 repeatability/center prediction 검증이지 dose-focus window 전체를 검증하는 test가 아니다. 전체 window 검증을 하려면 calibration wafer와 다른 wafer 또는 lot를 held-out으로 두고 dose-focus edge를 포함해 CD를 측정해야 한다.

Hitachi Experimental 2가 공개한 7×7 condition grid를 재현 test plan의 예로 쓸 수 있다.

- Dose: 20.8, 21.3, 21.8, 22.3, 22.8, 23.3, 23.8 mJ/cm²
- Focus: -60, -40, -20, 0, +20, +40, +60 nm
- Pattern: 50 nm line / 250 nm pitch
- Metrology: CG4100 CD-SEM, 25 points/chip, wafer edge 포함

이 49개 조건의 CD를 새 wafer에서 측정하고, 그 wafer를 model fit에 사용하지 않은 상태로 prediction error를 계산한다. 원래 Hitachi 자료는 dose-focus map과 correction 전후 CD map을 공개하지만 49개 셀의 raw CD values는 not found다. 따라서 위는 재현 가능한 **prospective held-out protocol**이며 공개자료로 이미 수행된 numeric validation이라고 주장하지 않는다. [R4]

VDA 5.3의 optical measurement capability framework를 적용할 때도 verification(측정 시스템 자체)과 validation(실제 production measurement process)을 분리하고, training/reference dataset과 capability proof dataset을 분리하는 것이 적절하다. 다만 VDA 5.3은 optical sensor/image-processing 문서이므로 CD-SEM 전용 규격으로 대체하지 않는다. [R11]

## 9. 모델이 실패하거나 재보정되어야 하는 운영 경계

| 경계/변화 | 단순 2차 CD(E,F) surface의 위험 | 필요한 대응 | 근거 |
|---|---|---|---|
| FEM 측정범위 밖 dose/focus | polynomial extrapolation이 실제 Bossung curve와 달라질 수 있음 | outside-domain flag, extrapolation 금지, FEM 확장 | [R4][R7] |
| Dense ↔ isolated pattern, line ↔ space | DOF, dose sensitivity, profile response가 다름 | pattern family별 coefficient set | [R5][R8] |
| Pitch 또는 mask open area ratio 변경 | LWR와 필요한 exposure energy가 달라질 수 있음 | pitch/density key 추가, 필요 시 새 FEM | [R8] |
| NA, wavelength, dry/immersion, illumination 변경 | resolution/DOF scale과 optical response가 바뀜 | 별도 recipe/tool calibration | [R3][R5][R8] |
| Resist chemistry/thickness, BARC, underlayer 변경 | 반사광·standing wave·profile·DOF 변화 | stack별 FEM 재보정 | [R5][R8] |
| PAB/PEB/develop 조건 변경 | resist reaction/diffusion/development 결과가 달라짐 | track recipe key 분리, 필요 시 추가 input | [R5][R6] |
| Wafer flatness, reticle component, field/shot correction 변경 | wafer/field-specific CD error가 생김 | field map 또는 high-order correction 추가 | [R6] |
| CD가 spec 내라도 systematic bridge/open/printability defect 존재 | CD-only window가 fab window를 과대평가 | PWC/PWQ 또는 defectivity adapter | [R7] |
| Post-etch CD를 예측하려는 경우 | resist CD와 final etched CD가 다름 | etch bias를 별도 process model로 연결 | [R1][R2] |
| High-NA EUV/stochastic regime | LER/LWR, local CD variability, stochastic printing failure가 단일 mean-CD surface로 표현되지 않음 | stochastic/defect model과 profile/roughness metric 추가 | [R1] |
| CD-SEM recipe·beam dose·edge extraction 변경 | waveform과 extracted CD가 바뀌어 calibration target 자체가 이동 | metrology recipe versioning, reference calibration | [R1][R9] |

### 9.1 Single-CD inverse problem의 한계

Forward model은 dose/focus가 주어졌을 때 CD를 예측하므로 2차 surface로 시작할 수 있다. 그러나 측정 CD 하나에서 dose와 focus 두 값을 동시에 역산하는 문제는 일반적으로 식별성이 부족할 수 있다. Hitachi의 9-index MPPC 방식처럼 profile feature를 추가하거나 independent focus/dose monitor를 사용해야 한다. [R4][R1]

### 9.2 CD-only process window의 한계

KLA 22 nm 사례에서 FEM의 optimal-CD dose와 PWC의 lowest-defect dose가 달랐다. 따라서 simulator의 process verdict를 “CD가 target 범위 안이면 pass”로 끝내면 안 된다. 최소한 CD pass와 defectivity unknown을 분리하고, defect inspection evidence가 없으면 fab-qualified로 승격하지 않는다. [R7]

### 9.3 High-NA/EUV의 한계

IRDS 2024는 high-NA EUV에서 DOF가 줄고, stochastic LER/LWR/local CD variability/printing failure가 metrology challenge가 된다고 설명한다. 또한 high-NA EUV에서 thinner resist가 요구되면 e-beam signal과 sensitivity 문제도 발생할 수 있다. 따라서 DUV ArF에서 맞춘 \(\beta\)를 EUV/high-NA에 재사용하면 안 된다. 같은 수식 구조를 쓰더라도 새 calibration, roughness/defect observable, metrology uncertainty가 필요하다. [R1]

## 10. 우리 제조 시뮬레이터에 대한 구현 권고

### 10.1 최소 입력 schema

| 필드 | 단위/형식 | 비고 |
|---|---|---|
| wavelength_nm | nm | 예: 193 nm |
| scanner_model / lens_mode | 문자열 | 장비와 optical configuration |
| NA | dimensionless | tool specification에서 가져옴 |
| illumination_mode / sigma | 문자열·수치 | annular/dipole 등 recipe key |
| reticle_reduction | ratio | 예: 4 |
| pitch_nm | nm | wafer-side pitch |
| target_cd_nm | nm | 설계/목표 CD, measured CD와 분리 |
| pattern_class | enum | dense L/S, iso-L, iso-S, contact 등 |
| dose_setpoint_mJ_cm2 | mJ/cm² | commanded dose |
| dose_measured_mJ_cm2 | mJ/cm² | wafer-plane calibrated/estimated dose |
| focus_setpoint_nm | nm | commanded focus |
| focus_measured_nm | nm | best-focus reference에 대한 signed offset |
| resist_id / resist_thickness_nm | 문자열/nm | chemistry와 두께 |
| BARC_id / underlayer_id | 문자열 | optical stack |
| PAB/PEB/develop recipe | 문자열+조건 | temperature/time/chemistry |
| wafer_id / lot_id / field_xy | 식별자·좌표 | calibration/holdout 분리 |
| metrology_tool / recipe_version | 문자열 | CD-SEM/OCD configuration |
| CD_reference_nm / repeat_count | nm/정수 | measurement result |
| CD_uncertainty_nm | nm | standard 또는 expanded uncertainty 명시 |

### 10.2 모델 출력 schema

- predicted_cd_adi_nm
- predicted_cd_uncertainty_nm
- process_window_cd_margin_nm
- dose_focus_domain_status: in-domain / edge / out-of-domain
- pattern_class_key
- calibration_dataset_id
- model_version / coefficient_version
- defectivity_status: pass / fail / unknown
- post_etch_cd_status: not modeled / modeled by etch adapter

**defectivity evidence가 없는 상태는 pass가 아니라 unknown**으로 둔다. CD model은 CD를 예측할 뿐, inspection이 수행되지 않은 systematic bridge/open을 없다고 증명하지 않는다. [R7]

### 10.3 Calibration·validation data 관리

1. FEM calibration wafer와 held-out validation wafer/lot을 분리한다.
2. 같은 wafer의 25 sites를 무작위로 나눠 train/test로 쓰는 것만으로는 독립 lot validation이 되지 않는다.
3. calibration data는 tool, layer, pattern, resist, BARC, PAB/PEB/develop, illumination, NA를 포함한 recipe key로 묶는다.
4. model coefficients와 measurement recipe를 freeze한 뒤 held-out wafer를 측정한다.
5. prediction error와 metrology uncertainty를 따로 저장한다.
6. recipe change나 tool matching change가 발생하면 validity state를 재검토한다.
7. calibration 범위 밖이면 numeric prediction 대신 unsupported/out-of-domain 상태를 출력한다.

VDA 5.3은 optical measurement system의 verification과 실제 measurement process의 validation을 구분하고, 환경·object·image processing·training/reference dataset·sampling plan을 uncertainty source로 다룬다. 이 구분을 simulator의 data lineage와 validation workflow에 반영하는 것이 적절하다. [R11]

### 10.4 이산시간 engine adapter

Exposure event에서 각 field/shot에 대해 dose integral과 focus map을 계산한다. 30초 tick은 wafer/lot process scheduling과 state transition에 사용하고, optical pulse physics는 exposure event 내부에서 aggregate한다. 현상 완료 시 \(CD_{ADI}\)를 material state에 기록한다. 이후 etch operation이 \(CD_{AEI}\)를 계산한다. 이는 exposure 이후 resist CD와 post-etch CD를 같은 output으로 섞지 않도록 한다. [R1][R2][R4]

## 11. 최종 권고: 무엇을 구현할 것인가

1. **기본 예측기:** recipe/pattern별 6계수 second-order response surface \(CD(E,F)\).
2. **계수 획득:** FEM wafer에서 CD-SEM 또는 calibrated scatterometry로 측정. Dose/focus setpoint가 아닌 실제 measured inputs를 저장.
3. **pattern split:** dense L/S, isolated line, isolated space, contact/hole별로 분리.
4. **공정창:** CD window와 defect/profile-qualified window를 분리. PWC/PWQ evidence가 없으면 fab-qualified flag를 주지 않음.
5. **역추정 확장:** dose/focus diagnosis가 필요할 때만 MPPC 같은 multi-index profile model을 추가.
6. **계측 검증:** CD reference uncertainty, dose meter nonlinearity, focus monitor error, sampling plan을 model residual과 분리.
7. **검증:** held-out wafer/lot에서 nm 단위 MAE/RMSE/bias를 보고하고, tolerance는 product CD spec과 metrology uncertainty로 결과를 보기 전에 결정.
8. **유효범위:** FEM domain 밖, NA/wavelength/resist/stack/pattern 변경 시 자동 재보정 요구.
9. **최종 선폭:** post-develop \(CD_{ADI}\)와 post-etch \(CD_{AEI}\)를 별도 상태로 관리.

## 12. 추천 항목 → 근거 URL

| 추천 | 우리 사례에 바뀌는 점 | 근거 |
|---|---|---|
| 2차 dose-focus response surface를 기본 CD model로 사용 | physics engine에 작은 계수 세트와 명시적 domain을 추가 | https://doi.org/10.3390/mi13111971 ; https://www.nikonprecision.com/ereview/spring_2011/pdf/Msr_DoseFocusBasedon_CDSEM_Yang_Hitachi.pdf |
| FEM에서 actual dose/focus를 저장 | commanded setpoint와 measured process input을 분리 | https://www.nikonprecision.com/ereview/spring_2011/pdf/Msr_DoseFocusBasedon_CDSEM_Yang_Hitachi.pdf ; https://www.spacejournal.cn/hwyjggc/article/doi/10.3788/IRLA20240124 |
| NA를 tool/lens configuration으로 저장 | NA를 wafer별 추정치로 취급하지 않음 | https://www.jp.nikon.com/business/products-and-services/semiconductor-lithography/systems/arf-immersion-scanners/lineup/product-specification.nsr-s620d/ ; https://www.tok.co.jp/eng/products/semiconductor/technology/arf |
| pattern family별 coefficient set | isolated/dense/line/space의 DOF·LWR 차이를 반영 | https://www.tok.co.jp/eng/products/semiconductor/technology/arf ; https://doi.org/10.3390/mi13111971 |
| FEM 후 PWC/PWQ defectivity gate | CD pass를 fab-qualified pass로 오인하지 않음 | https://datasheet.datasheetarchive.com/originals/crawler/kla-tencor.com/27f0be8e2126a197aceea41a7fd1a292.pdf |
| CD-SEM profile multi-index 확장 | dose/focus 역추정과 단순 forward CD prediction을 분리 | https://www.nikonprecision.com/ereview/spring_2011/pdf/Msr_DoseFocusBasedon_CDSEM_Yang_Hitachi.pdf |
| production monitor를 CD metrology와 함께 사용 | in-line dose/focus monitor와 CD reference metrology를 역할별로 분리 | https://irds.ieee.org/images/files/pdf/2024/2024IRDS_MET.pdf ; https://www.asml.com/en/technology/lithography-principles/measuring-accuracy |
| held-out wafer/lot validation | same-wafer random split을 피하고 model version을 freeze | https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf |
| metrology uncertainty를 model residual과 분리 | CD prediction tolerance를 사전 배정하고 계측 오차를 포함 | https://irds.ieee.org/images/files/pdf/2024/2024IRDS_MET.pdf ; https://www.nist.gov/publications/measurements-detector-nonlinearity-193-nm |
| post-etch CD를 별도 adapter로 모델링 | resist linewidth와 final etched linewidth를 혼동하지 않음 | https://irds.ieee.org/images/files/pdf/2024/2024IRDS_MET.pdf ; https://www.asml.com/en/technology/lithography-principles/measuring-accuracy |

## 13. 참고문헌·원문 URL

**[R1]** IEEE, *International Roadmap for Devices and Systems (IRDS) 2024, Metrology*. 2024. Lithography metrology, process monitor, CD-SEM uncertainty, line-shape measurement.  
https://irds.ieee.org/images/files/pdf/2024/2024IRDS_MET.pdf

**[R2]** ASML, “Measuring accuracy – Lithography principles.” Vendor technical overview, current webpage accessed 2026-11-29. YieldStar diffraction metrology, in-line feedback, after-etch metrology, e-beam inspection.  
https://www.asml.com/en/technology/lithography-principles/measuring-accuracy

**[R3]** Nikon, “NSR-S620D Product Specification.” Vendor equipment specification. 193 nm ArF immersion, NA 1.35, 1:4 reduction.  
https://www.jp.nikon.com/business/products-and-services/semiconductor-lithography/systems/arf-immersion-scanners/lineup/product-specification.nsr-s620d/

**[R4]** Kyoungmo Yang, Yutaka-Hojyo, Norio Hasegawa, Hideo Sakai, Lorena Ferry, Hitachi High-Technologies. “A Technique to Measure Dose and Focus Based on CD-SEM.” LithoVision 2011. Public presentation PDF.  
https://www.nikonprecision.com/ereview/spring_2011/pdf/Msr_DoseFocusBasedon_CDSEM_Yang_Hitachi.pdf

**[R5]** Tokyo Ohka Kogyo (TOK), “ArF Photoresist” product/process example. Vendor product data.  
https://www.tok.co.jp/eng/products/semiconductor/technology/arf

**[R6]** Tomoharu Fujiwara, Nikon System Engineer. “Extending ArFi to 22 nm and Beyond with Advanced CDU Control.” Nikon eReview, Spring 2011. Vendor case description of CDU Master.  
https://www.nikonprecision.com/ereview/spring_2011/article06.html

**[R7]** Ralf Buengener, Carol Boye, Bryan N. Rhoads, Sang Y. Chong, Charu Tejwani, Sean D. Burns, Andrew D. Stamper, Kourosh Nafisi, Colin J. Brodsky, Susan S. Fan, Sumanth Kini, Roland Hahn. “Process Window Centering for 22 nm Lithography.” IEEE/SEMI Advanced Semiconductor Manufacturing Conference (ASMC), 2010, pp. 174–178.  
https://datasheet.datasheetarchive.com/originals/crawler/kla-tencor.com/27f0be8e2126a197aceea41a7fd1a292.pdf

**[R8]** Jungchul Song, Chae-Hwan Kim, Ga-Won Lee. “A Study on the Resolution and Depth of Focus of ArF Immersion Photolithography.” *Micromachines*, 2022, 13(11), 1971. DOI: 10.3390/mi13111971.  
https://doi.org/10.3390/mi13111971  
https://mdpi-res.com/d_attachment/micromachines/micromachines-13-01971/article_deploy/micromachines-13-01971-with-cover.pdf?version=1690756897

**[R9]** Holger Laabs, Darryl A. Keenan, Shao Yang, Marla L. Dowell. “Measurements of detector nonlinearity at 193 nm.” *Applied Optics*, 2005, 44(6), 841–848. DOI: 10.1364/AO.44.000841.  
https://doi.org/10.1364/AO.44.000841  
https://www.nist.gov/publications/measurements-detector-nonlinearity-193-nm

**[R10]** Zhao Wanqi, Jiang Rui, Feng Zebin, Xu Ze, Guo Ning, Jiang Yan, Zhu Jingguo. “Design and implementation of high precision on-line measurement system for pulse parameters of ArF Excimer laser.” *Infrared and Laser Engineering*, 2024, 53(7), 20240124. DOI: 10.3788/IRLA20240124.  
https://doi.org/10.3788/IRLA20240124  
https://www.spacejournal.cn/hwyjggc/article/doi/10.3788/IRLA20240124

**[R11]** VDA QMC. *VDA Volume 5.3: Capability of Optical Sensors and Image Processing*. 1st edition, May 2024. Non-binding VDA recommendation.  
https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf

**[R12]** SEMI Standards catalog. Bibliographic lookup only; normative standard text was not reproduced or interpreted in this report.  
https://store-us.semi.org/collections/standards  
SEMI Standards copyright/license terms: https://www.semi.org/en/products-services/standards/license-agreement

**[R13]** ISO standard catalog pointers. Bibliographic lookup only; normative standard text was not reproduced or interpreted in this report.  
ISO 21466:2019: https://www.iso.org/standard/70944.html  
ISO/TS 21383:2021: https://www.iso.org/standard/70832.html  
ISO 16700:2016: https://www.iso.org/standard/65375.html

---

## 14. 핵심 판단

현장 관점에서 printed linewidth를 예측하는 가장 실용적인 축약 모델은 **recipe/pattern별 local second-order CD(E,F) response surface**다. 그러나 그 surface는 FEM CD 측정으로 보정한 시작점일 뿐이다. 실제 생산에서는 CD-SEM/scatterometry, scanner dose/focus correction, in-line process monitors, PWC/PWQ defect inspection이 함께 사용된다. 따라서 simulator도 CD prediction, metrology uncertainty, defectivity qualification, post-etch bias를 서로 다른 상태와 모델로 관리해야 한다. [R1][R2][R4][R6][R7]

공개 근거가 없는 universal coefficient나 tolerance를 임의로 채우지 않는다. 이번 조사에서 공개 raw table로 확인할 수 있는 수치는 Hitachi의 7-slot CD average와 TOK의 focus별 process images/DOF summary이며, complete 49-cell raw CD matrix와 해당 CD-SEM uncertainty budget은 not found다. 이 공백은 시뮬레이터 자체 FEM 실험과 held-out wafer validation으로 채워야 한다.