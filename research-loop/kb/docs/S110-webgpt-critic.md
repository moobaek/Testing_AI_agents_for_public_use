---
id: S110-webgpt-critic
question_id: S110
domain: semiconductor-processes
source: webgpt-critic
title: 열처리 이력에 따른 불순물 확산 깊이
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIFFUSION 행의 공정 모델·실측 연결 한계
---
# S110 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S110 · 반대 증거 · 실패 사례
## 열처리 후 도펀트 접합 깊이: Fick 확산식의 실패 조건, 음성 결과와 계측 한계

## 0. 요약 판정

**회의적 결론:** 도펀트 접합 깊이를 하나의 보편적 Arrhenius 계수와 erfc/Gaussian 해로 계산하는 것은 안전하지 않다. Fick의 법칙 자체가 틀렸다는 뜻은 아니다. 문제는 실제 열처리 공정에서 확산계수와 경계조건이 온도만의 함수가 아니며, 이온주입 손상·과잉 자기침입형 결함·클러스터·전기적 활성화·표면 산화/분리 현상이 같은 시간축에서 변한다는 점이다. 동일한 최고온도와 유지시간이라도 램프 속도, 주입량, 주입 에너지, 기판 도핑, 산화막 및 초기 결함 상태가 달라지면 최종 프로파일이 달라진다. [R04][R05][R06][R09][R10][R12]

따라서 제조 시뮬레이터의 기본값으로 추천하는 것은 “상수 D를 넣은 erfc 또는 Gaussian 한 번 계산”이 아니다. 권장 최소 구조는 다음과 같다.

1. **기본 물질 이동:** 실측한 초기 화학 농도 프로파일을 초기조건으로 넣는 1차원 보존형 Fick 확산 PDE.
2. **온도 의존성:** \(D_{\mathrm{eq}}(T,C,n,p)\)를 사용하되, \(D_0,E_a\)를 보편 상수로 취급하지 않고 도펀트·농도·전하상태·기판 조건별로 관리.
3. **열처리 이력 기억:** 이온주입 또는 산화로 생성된 비평형 점결함의 과잉도를 별도 상태변수로 유지하고, 열처리 중 생성·소멸·포획을 적분.
4. **활성화·클러스터:** SIMS가 보는 총 화학 농도와 전기적으로 활성인 농도를 분리.
5. **표면 경계:** 무조건 고정 표면농도 또는 무조건 무유속으로 두지 않고, 공급원 고갈·표면 손실·산화막 분배를 나타내는 유한 공급/Robin 경계조건을 명시.
6. **접합 깊이 산출:** SIMS 총 농도의 임의 임계값이 아니라 전기적 활성 도너와 억셉터의 순농도가 0이 되는 위치를 우선 정의. 논문에서 SIMS 임계농도를 접합 깊이 대용으로 썼다면 그 값은 화학적 대용 지표라고 표시.

이 구성도 모든 공정을 자동으로 맞히는 만능 모델은 아니다. 결함 생성·소멸과 클러스터 계수의 독립 측정이 없으면 파라미터 식별이 불가능하거나 여러 조합이 동일한 최종 프로파일을 만들 수 있다. 붕소 확산의 pair diffusion과 kick-out 중 어느 경로가 지배적인지도 문헌에서 오랫동안 논쟁되었고, 관련 자기침입형 실리콘 확산계수 추정은 공정 온도에서 10자릿수 이상 차이가 났다. [R06]

### 근거의 지위

| 분류 | 이 보고서에서의 의미 | 판단 |
|---|---|---|
| 확립된 결과 | 질량보존, Fick 법칙, 주어진 경계조건 아래의 해석해, SIMS와 전기적 활성 농도가 서로 다른 관측량이라는 점 | 확립 |
| 일반적 실무 | SIMS로 화학 프로파일, SRP/ECV/홀 측정 등으로 활성화 정보를 별도 확보하고, 실제 웨이퍼 온도 이력을 기록하는 방식 | 일반적 실무 |
| 조건부 결과 | 일정 표면농도 erfc 해, 유한 dose Gaussian 해, \(D(T)\)만 적분하는 열예산 | 조건이 맞을 때만 유효 |
| 논쟁/미확정 | TED의 세부 원자 경로, 결함 전하상태와 이동도, 클러스터 생성·해리 계수의 보편성, 서로 다른 계측법 간 초얕은 접합 깊이의 일치 | 논쟁/미확정 |
| 근거 미발견 | 공개된 특정 프로파일 데이터셋의 샘플별 SIMS 불확도, 일부 논문의 전체 웨이퍼 \(T(t)\) 원시 로그, 몇몇 논문의 숫자 원시표 | not found |

---

## 1. 공정 경계와 필요한 입력·측정

### 1.1 모델 경계: 무엇을 계산하는가

여기서는 단결정 실리콘의 깊이 방향 \(x\)를 표면에서 기판 안쪽으로 잡는 1차원 모델을 기본 가정으로 둔다. 대상은 B, P, As 등의 주입 또는 확산 도핑 후 열처리이며, 결과는 최종 도펀트 프로파일과 전기적 접합 깊이다. 측면 방향 농도 편차, 패턴 가장자리, 게이트/스페이서 형상, 3차원 응력장 및 국소 열장 효과는 기본 모델의 범위 밖이다. 이들을 무시해도 되는지는 실제 소자 구조와 열처리 조건으로 따로 검증해야 한다. [R01][R04]

다음 두 양을 반드시 구분한다.

- \(C_{\mathrm{chem}}(x,t)\): SIMS 등이 측정하는 도펀트 원자의 총 화학 농도, 단위 \(\mathrm{cm^{-3}}\).
- \(C_{\mathrm{act}}(x,t)\): 전기적으로 활성인 도펀트 농도, 단위 \(\mathrm{cm^{-3}}\).

총 화학 농도에는 치환형 활성 도펀트뿐 아니라 비활성 클러스터, 석출상, 결함 복합체에 들어간 원자도 포함될 수 있다. Collart 등의 1 keV 붕소 주입 실험에서는 SIMS 화학 프로파일과 SRP 캐리어 프로파일이 크게 달랐고, 고농도 피크는 클러스터에 묶여 전기적으로 비활성인 것으로 해석됐다. [R10]

순 도핑 농도를 사용한 접합 깊이 정의는 다음과 같다.

\[
N_{\mathrm{net}}(x,t)
=
N_D^{+}(x,t)-N_A^{-}(x,t)
\]

\[
x_j(t)=\inf\{x>0:N_{\mathrm{net}}(x,t)=0\}
\]

여기서 \(N_D^{+}\), \(N_A^{-}\)는 각각 이온화된 활성 도너·억셉터 농도이며 단위는 \(\mathrm{cm^{-3}}\)이다. 단일 도펀트가 균일한 반대형 기판에 주입된 단순 사례라면 \(C_{\mathrm{act}}(x_j,t)=N_{\mathrm{bg}}\)로 줄일 수 있다. 단, 논문에서 SIMS 농도 \(10^{18}\,\mathrm{cm^{-3}}\)를 접합 깊이로 부르는 경우가 있다. Fiory 등의 논문이 그런 예이며, 이는 논문 내 비교를 위한 화학 농도 임계값이지 모든 소자에서 전기적 접합과 동일하다는 보장은 아니다. [R12]

### 1.2 초기 프로파일: 평균 dose나 주입 에너지로 대체하지 말 것

열처리 직전의 \(C_{\mathrm{chem}}(x,0)\)를 직접 확보한다.

- SIMS: 깊이별 총 화학 농도와 적분 dose를 측정.
- SRP, ECV, SSRM/SCM 또는 홀·시트저항 측정: 활성화 및 전기적 프로파일을 별도 측정.
- 가능하면 주입 전후의 기판 배경농도, 산소·탄소 함량, 결정 방향, 웨이퍼 종류(CZ/FZ/에피층), 표면 산화막과 비정질화 깊이를 기록.
- 이온주입이면 종, 에너지(keV), dose(\(\mathrm{cm^{-2}}\)), tilt/twist(도), 주입 온도, 프리어모파이징(PAI) 종·에너지·dose를 보존한다.

초기 프로파일을 Pearson/Gaussian 분포로 생성해 대체하면 주입 손상과 표면 근처의 실제 비대칭을 초기부터 잃을 수 있다. Suzuki의 B/As/P 모델은 주입량과 에너지별 SIMS 프로파일을 사용하고, Collart는 1 keV B 주입의 실제 as-implanted SIMS 프로파일을 열처리 전후 비교에 사용했다. [R04][R10]

**측정 주의:** SIMS는 화학 프로파일을 측정한다. 활성화된 접합 깊이를 SIMS 하나로 확정하지 않는다. Collart는 SRP가 SIMS보다 얕은 프로파일을 보이는 경향과 carrier spilling에 의한 접합 깊이 과소평가 가능성, 표면 산화막을 bevel 전에 증착했을 때 생기는 SRP 표면 인공물을 보고했다. 따라서 SIMS와 SRP의 차이를 단순히 모델 오차로 처리해서는 안 된다. [R10]

### 1.3 표면 공급량과 경계조건

확산원은 적어도 다음 네 유형으로 분리한다.

| 유형 | 물리적 의미 | 모델 경계 |
|---|---|---|
| 충분히 큰 고체/기체 공급원 | 표면 농도를 열처리 동안 거의 일정하게 유지 | 일정 \(C_s\)의 Dirichlet 조건을 검증 후 사용 |
| 유한 고체 공급원 또는 유한 dose | 공급원이 소모되며 표면 농도가 시간에 따라 감소 | 공급원 질량수지 + 유한 플럭스 |
| 이온주입된 유한 dose | 주입 직후 실측 프로파일이 초기조건 | 기본적으로 표면 무유속이 아니라 실제 표면 손실/포획 여부를 확인 |
| 산화막/캡/표면 반응이 있는 경우 | Si/SiO₂ 분배, 산화에 의한 점결함 주입, 표면 포획·증발 가능 | 분배계수와 표면 반응을 포함한 Robin/반응 경계 |

표면 공급은 최소한 다음 값을 측정한다.

1. 공급원 필름 두께(nm), 조성, 밀도, 상(phase).
2. 열처리 전후 공급원 내 도펀트의 면적당 양 \(Q_s\) (\(\mathrm{cm^{-2}}\)).
3. Si 표면의 native oxide/cap 두께(nm), 열처리 분위기와 산소분압.
4. 열처리 후 산화막/캡과 Si 내부에 남은 도펀트의 분배.
5. 표면에서 사라진 양(증발·세정·산화막 이동·측정 깊이 밖으로 이동)을 구분할 수 있는 질량수지.

상수 표면농도 조건이 가능한 사례도 있다. Yanagisawa 등의 P 확산 실험은 단체 적린의 증기 공급원을 사용해 Si(111)에 P를 확산시켰고, 저표면농도 조건에서 \(D=0.12\exp[-68.3\,\mathrm{kcal}/(RT)]\ \mathrm{cm^2/s}\)를 보고했다. 반면 같은 논문은 P₂O₅ 공급원으로 확산한 과거 결과와 단체 P 공급원의 결과가 다를 수 있다고 지적했다. 즉, “P 확산계수”만으로 경계조건과 공급원 화학을 생략할 수 없다. [R02][R03]

고농도 As/P의 경우 Solmi와 Nobili는 주입으로 과포화된 시료를 900/1050°C(As), 900/1000°C(P)에서 열처리하고, 석출상에서 도펀트가 확산되어 나오는 조건으로 일정 As 공급을 확보했다. 이 연구는 공급원 자체가 석출상인 경우와 단순한 일정 표면농도 모델이 같은 것이 아님을 보여준다. [R07]

### 1.4 온도 이력과 시간: 장비 설정온도는 웨이퍼 온도가 아니다

모델 입력은 챔버 setpoint가 아니라 웨이퍼의 실제 \(T_{\mathrm{wafer}}(t)\)여야 한다. 다음을 기록한다.

- 램프업, 최고온도, 유지, 램프다운의 전체 온도 이력.
- 측정 위치(웨이퍼 중앙/가장자리), 센서 종류, 방사율 보정, 교정 이력.
- 분위기(N₂, Ar, O₂, 혼합가스), 압력, 유량, 수분/산소 농도.
- 공정 시작·종료 시각과 시간 동기화, 샘플별 실제 유지시간.

NIST의 RTP 온도계측 결과는 온도 측정 오차가 확산 예측에 직접 영향을 줄 수 있음을 보여준다. Tsai와 DeWitt는 700–900°C 범위에서 보정된 박막 열전대 웨이퍼의 온도 불확도를 0.4°C 미만으로 보고했고, 방사온도계(LPRT)의 웨이퍼 온도 불확도는 보정 모델에 따라 3.5°C 또는 열전대 웨이퍼 보조 시 2.1°C였다. Kreider 등은 저방사율 금속 박막 영역을 관측할 때 900°C에서 LPRT 온도 표시가 최대 36°C 달라질 수 있음을 보고했다. 이 36°C는 일반적인 표준불확도가 아니라 표면 방사율이 달라질 때 관측된 편차다. [R14][R15]

예를 들어 \(D=D_0\exp[-E_a/(k_BT)]\)이면

\[
\frac{\partial \ln D}{\partial T}=\frac{E_a}{k_BT^2}
\]

이므로 온도 오차는 D 오차로 증폭된다. \(E_a=3\ \mathrm{eV}\), \(T=1173\ \mathrm{K}\)를 가정하면 민감도는 약 \(0.025\ \mathrm{K^{-1}}\)이다. 따라서 3.5 K의 온도 오차만으로도 D의 1차 상대 오차가 약 9%가 될 수 있다. 이는 위 식에 따른 계산 예이며, 실제 \(E_a\)는 도펀트·메커니즘에 따라 다르다. [R04][R14]

### 1.5 권장 측정 항목과 단위

| 입력/출력 | 기호 | 단위 | 측정/기록 방법 | 주요 함정 |
|---|---|---|---|---|
| 초기 총 화학 프로파일 | \(C_{\mathrm{chem}}(x,0)\) | \(\mathrm{cm^{-3}}\) | 열처리 전 SIMS | SIMS matrix effect, 표면 transient, 깊이축 교정 |
| 초기 면적 dose | \(Q_0=\int C\,dx\) | \(\mathrm{cm^{-2}}\) | SIMS 적분 + NRA/RNAA 등 독립법 | 표면/산화막/측정 범위 밖 손실 |
| 공급원 면적량 | \(Q_s\) | \(\mathrm{cm^{-2}}\) | 필름 두께·조성·밀도, NRA/RBS/SIMS | 공급원 고갈 및 계면 분배 |
| 웨이퍼 온도 이력 | \(T(t)\) | K 또는 °C | 보정된 LPRT + 열전대 웨이퍼 | 방사율, 위치별 온도차 |
| 시간 | \(t,\Delta t\) | s | 장비 로그와 동기화 | 램프업/다운 누락 |
| 확산계수 | \(D\) | \(\mathrm{cm^2/s}\) | 독립 프로파일에서 추정 | TED/농도/전하상태 의존 |
| 활성 농도 | \(C_{\mathrm{act}}\) | \(\mathrm{cm^{-3}}\) | SRP/ECV/SSRM/홀 측정 | 표면 산화막, carrier spilling |
| 접합 깊이 | \(x_j\) | nm 또는 cm | 활성 순농도 0 교차 | SIMS 임계농도와 동일하지 않음 |

NIST의 SRM 2133(P), SRM 2134(As), SRM 2137(B)는 SIMS 감도 교정에 쓰이는 실리콘 내 도펀트 reference material이다. SRM 2134의 As 잔류 dose는 \(7.330\times10^{14}\ \mathrm{atoms/cm^2}\pm0.028\times10^{14}\), 확장불확도 \(k=2.04\), 약 95% 신뢰수준으로 인증되어 있다. 이 수치는 As dose의 예이며 B/P의 모든 프로파일 불확도로 일반화하면 안 된다. [R16]

---

## 2. 표준 방정식: 어디까지가 해석해의 전제인가

### 2.1 Fick 방정식

깊이 방향 플럭스를

\[
J(x,t)=-D(x,t,C,\ldots)\frac{\partial C}{\partial x}
\]

로 두면, 반응항이 없는 질량보존식은

\[
\frac{\partial C}{\partial t}
=
-\frac{\partial J}{\partial x}
=
\frac{\partial}{\partial x}
\left(D\frac{\partial C}{\partial x}\right)
\]

이다. \(C\)는 \(\mathrm{cm^{-3}}\), \(J\)는 \(\mathrm{cm^{-2}s^{-1}}\), \(D\)는 \(\mathrm{cm^2s^{-1}}\), \(x\)는 cm, \(t\)는 s이다. 이 식은 Fick 확산의 표준 수학적 출발점이다. [R01][R05]

상수 \(D\), 반무한 고체, 균일한 초기 배경농도, 단순 경계라는 조건을 더하면 다음 두 해석해가 나온다. 이 해들은 공정의 모든 복잡성을 포함하는 물리 모델이 아니라 특정 경계조건에 대한 해다. [R01]

### 2.2 일정 표면농도: constant-source erfc 해

초기 내부 농도가 0이고, 표면 \(x=0\)에서 \(C_s\)가 계속 유지되며, \(D\)가 상수인 반무한 고체에서는

\[
C(x,t)=C_s\operatorname{erfc}
\left(\frac{x}{2\sqrt{Dt}}\right)
\]

이다.

- \(C_s\): 표면농도, \(\mathrm{cm^{-3}}\).
- \(D\): 확산계수, \(\mathrm{cm^2/s}\).
- \(t\): 시간, s.
- \(x\): 표면에서의 깊이, cm.
- \(\operatorname{erfc}\): complementary error function.

**숨은 전제:** 표면 공급원이 열처리 내내 충분히 남아 있어 \(C_s\)를 고정할 수 있어야 한다. 표면에서 공급원이 고갈되거나, 산화막으로 분배되거나, 증발·포획·석출이 일어나면 이 해를 그대로 쓸 수 없다. Yanagisawa의 단체 P 증기 공급 실험은 특정 공급조건에서 일정 표면 공급 근사가 성립할 수 있음을 보여주지만, P₂O₅ 공급과 단체 P 공급의 결과가 다를 수 있다는 점도 함께 보여준다. [R02][R03]

### 2.3 유한 공급량: limited-source Gaussian 해

초기 면적 dose가 \(Q\)이고, 표면에서 외부로 빠져나가는 플럭스가 없으며, 도펀트가 반무한 Si 안에 보존되는 제한된 공급원 문제의 대표 해는

\[
C(x,t)=\frac{Q}{\sqrt{\pi Dt}}
\exp\left(-\frac{x^2}{4Dt}\right)
\]

이다.

여기서

\[
Q=\int_0^\infty C(x,t)\,dx
\]

이고 단위는 \(\mathrm{cm^{-2}}\)이다. 이 식은 전체 dose가 보존되고, 표면이 반사/무유속 경계이며, 상수 \(D\)라는 조건에 묶여 있다. 이온주입 직후 실제 프로파일은 대개 정확한 Gaussian이 아니므로, 실측 \(C(x,0)\)를 초기조건으로 쓰는 수치 PDE가 해석 Gaussian보다 안전하다. [R01][R05][R10]

### 2.4 Arrhenius 열예산의 제한

평형 확산계수가 온도만의 함수이고, 그 외 상태가 열처리 중 변하지 않는다면

\[
D(T)=D_0\exp\left(-\frac{E_a}{k_BT}\right)
\]

\[
\Theta=\int_0^{t_f}D(T(t))\,dt
\]

로 정의한 확산 열예산 \(\Theta\)를 사용할 수 있다. \(\Theta\)의 단위는 \(\mathrm{cm^2}\)이다. 이때 상수 D 해의 \(Dt\)를 \(\Theta\)로 대체하는 근사가 가능하다. 이산시간 시뮬레이터에서는

\[
\Theta\approx\sum_k D(T_k)\Delta t_k
\]

로 계산한다. 그러나 \(D\)가 과잉 점결함, 농도, 전하상태, 클러스터 또는 표면 반응의 시간 이력에 의존하면 \(\Theta\) 하나로 상태를 축약할 수 없다. Suzuki의 모델과 Fiory의 램프 속도 실험은 주입 손상과 램프업 이력이 최종 프로파일에 영향을 줄 수 있음을 보여준다. [R04][R12]

### 2.5 표면 경계의 일반화

공급원이 유한하거나 표면 반응이 있으면 표면 플럭스를

\[
J_s(t)=k_s\left(C_{\mathrm{src}}/K-C(0,t)\right)
\]

로 두는 Robin 경계조건을 검토할 수 있다. \(k_s\)는 표면 전달계수(\(\mathrm{cm/s}\)), \(C_{\mathrm{src}}\)는 공급원 농도(\(\mathrm{cm^{-3}}\)), \(K\)는 계면 분배계수(무차원)다. 유한 공급원은

\[
\frac{dQ_s}{dt}=-J_s-J_{\mathrm{loss}}
\]

로 함께 추적한다. \(J_{\mathrm{loss}}\)는 증발, 표면 포획, 세정/산화막으로의 이동 등 Si 내부 확산만으로 설명되지 않는 손실 플럭스(\(\mathrm{cm^{-2}s^{-1}}\))다. 이 식은 엔진 구현을 위한 경계 모델의 한 형태이며, \(k_s,K,J_{\mathrm{loss}}\)의 값은 공정별로 측정해야 한다.

산화 중 점결함 주입은 도펀트 자체의 단순 표면농도 조건과 다르다. John과 Law는 산화로 인한 실리콘 자기침입형 결함의 표면 생성·재결합 항을 포함해 P 확산을 모델링했다. 그 모델에서 \(g_i\)와 \(k_i\)는 표면 주입/재결합을 나타내지만, 저자들은 그 값의 도핑농도 의존성을 직접 뒷받침할 근거가 없어서 산화속도에만 의존한다고 가정했다. 이 가정은 다른 산화막·도핑·장비로 옮길 때 재검증해야 한다. [R09]

### 2.6 화학 프로파일과 활성 프로파일을 분리하는 최소 상태식

실제 공정용 축약 모델은 최소한 아래 상태를 별도로 관리하는 편이 안전하다.

\[
\frac{\partial C_{\mathrm{chem}}}{\partial t}
=
\frac{\partial}{\partial x}
\left(D_{\mathrm{eff}}\frac{\partial C_{\mathrm{chem}}}{\partial x}\right)
\]

\[
\frac{dS_I}{dt}
=
G_I(x,t)-\frac{S_I-S_{I,\mathrm{eq}}(T)}{\tau_I(T)}
\]

\[
\frac{df_{\mathrm{cl}}}{dt}
=
k_{\mathrm{form}}(T)\,C_{\mathrm{chem}}^m(1-f_{\mathrm{cl}})
-
k_{\mathrm{diss}}(T)f_{\mathrm{cl}}
\]

\[
C_{\mathrm{act}}=C_{\mathrm{chem}}\,[1-f_{\mathrm{cl}}]\,f_{\mathrm{ion}}
\]

여기서 \(S_I\)는 과잉 자기침입형 결함의 정규화 상태, \(G_I\)는 주입/산화에 의한 생성항, \(\tau_I\)는 결함 완화 시간, \(f_{\mathrm{cl}}\)은 비활성 클러스터에 묶인 분율, \(m\)은 반응 차수, \(f_{\mathrm{ion}}\)은 활성 도펀트 중 이온화된 분율이다. \(D_{\mathrm{eff}}\)는 예를 들어 \(D_{\mathrm{eq}}(T,C,n,p)\)에 \(S_I\)에 의한 보정항을 곱한 형태로 둘 수 있다.

이 식들은 **엔진에 넣을 최소 상태변수의 제안**이지, 모든 도펀트에 공통으로 검증된 보편 방정식은 아니다. \(G_I,\tau_I,k_{\mathrm{form}},k_{\mathrm{diss}},m\)은 공정별 독립 데이터가 없으면 식별되지 않는다. Suzuki의 모델도 주입으로 생성되는 잔류 I의 양과 클러스터 계수를 도입하지만, 저자는 vacancy를 모델에 직접 포함하지 않고 I의 잔류량으로 흡수했다고 명시한다. [R04]

---

## 3. 계수 범위와 반대 증거

### 3.1 단일 Arrhenius 계수는 문헌 안에서도 조건 의존적이다

| 자료 | 도펀트/조건 | 보고값 | 해석과 한계 |
|---|---|---|---|
| Yanagisawa, Hashimoto, Anzai (1962) [R02] | P, Si(111), 1180–1330°C, 저표면농도, 방사화 적린 추적자와 전해연마 | \(D=0.12\exp[-68.3\,\mathrm{kcal}/(RT)]\ \mathrm{cm^2/s}\) | 특정 단체 P 공급·저표면농도 조건의 계수 |
| Anzai et al. (1966) [R03] | P, 단체 적린 추적자, Si(111), 전해연마 | \(D=0.12\exp[-2.9\,\mathrm{eV}/(k_BT)]\ \mathrm{cm^2/s}\) | 같은 계열의 실험. 논문 Table 1에 과거 보고 \(E_a=2.5,3.6,3.4,4.4\ \mathrm{eV}\)와 본 연구 2.9 eV가 함께 제시됨 |
| Christensen (2004) [R05] | 고순도 Si 에피층의 intrinsic 확산 측정 | P: \(D_0=(8\pm5)\times10^{-4}\ \mathrm{cm^2/s}\), \(E_a=2.74\pm0.07\ \mathrm{eV}\), 810–1100°C; B: \(D_0=0.06\pm0.02\ \mathrm{cm^2/s}\), \(E_a=3.12\pm0.04\ \mathrm{eV}\), 810–1050°C | 이 계수는 해당 기판·측정 범위의 값. 다른 배경 도핑·결함 상태로 무비판 전용 금지 |
| Suzuki (2003) [R04] | B, As, P, 저 dose 주입 프로파일과 넓은 열처리 조건을 이용한 모델 | B/As/P 각각에 대해 여러 Arrhenius 항과 \(n/n_i\), \(p/n_i\) 의존항 사용 | 단일 \(D_0,E_a\)보다 전하상태·캐리어 농도 의존성을 나타냄. 고농도에서 각 성분의 분리 해석은 추가 연구가 필요하다고 저자가 명시 |

Anzai의 1966년 논문 Table 1은 같은 P 확산에서 과거 문헌의 활성화에너지가 2.5–4.4 eV로 흩어져 있음을 보여준다. 표의 실험 방법은 p-n 접합, sheet conductivity, tracer/grinding 등으로 서로 다르다. 이는 한 숫자를 “실리콘 내 P 확산의 표준 상수”로 취급할 수 없다는 직접적인 반대 증거다. [R03]

Suzuki의 저농도/평형 확산식은 다음과 같이 다항 Arrhenius 항을 사용한다.

\[
D_B=
4.33\times10^{-11}e^{-1.2/(k_BT)}
+
(p/n_i)\,5.73e^{-3.42/(k_BT)}
\]

\[
D_{As}=
5.00\times10^{-9}e^{-2.00/(k_BT)}
+
(n/n_i)\,5.12e^{-3.93/(k_BT)}
\]

\[
D_P=
1.40\times10^{-7}e^{-2.00/(k_BT)}
+
(n/n_i)\,5.77e^{-3.67/(k_BT)}
\]

계수 단위는 \(D\)가 \(\mathrm{cm^2/s}\)가 되도록 한 저자 표기이며, \(k_B\)와 \(E_a\)는 eV 단위로 쓸 때 \(k_B=8.617333262\times10^{-5}\ \mathrm{eV/K}\)를 사용한다. 이 식은 저자의 모델 매개변수화이지 모든 기판·농도에서 독립적으로 검증된 보편식이 아니다. [R04]

### 3.2 고농도에서 D(C)는 상수가 아니다

Solmi와 Nobili는 주입으로 고농도 도핑된 시료를 furnace anneal한 뒤 SNMS 프로파일로 As/P의 농도 의존 확산계수를 Boltzmann–Matano 방식으로 구했다. As는 900°C와 1050°C, P는 900°C와 1000°C에서 측정했고, As는 \(3\times10^{21}\ \mathrm{cm^{-3}}\)까지 조사했다. As와 P의 확산계수는 도펀트 농도와 함께 증가하다가 캐리어 농도 포화값 부근에서 최대가 됐다. 저자들은 이 값이 고온에서 클러스터되지 않은 도펀트의 한계 농도를 나타낸다고 해석했다. 반면 B와 Sb는 클러스터링하지 않는 조건에서 용해도 한계까지 확산계수가 단조 증가했다고 보고했다. [R07]

이 결과의 핵심은 고농도 도펀트에서 \(D=D(T)\)가 아니라 \(D=D(T,C,n,p)\)가 될 수 있다는 점이다. 접근 가능한 초록/색인 텍스트에서 각 농도별 숫자 D(C) 원시표는 **not found**. 원문 DOI와 페이지는 제공하지만, 수치 계수 전체를 이 보고서에서 임의로 디지타이즈하지 않는다. [R07]

### 3.3 TED: 열처리 온도만으로는 초기 결함 상태를 알 수 없다

이온주입은 도펀트 원자만 넣지 않는다. 실리콘 자기침입형 원자와 vacancy, 결함 클러스터도 만든다. 이 과잉 결함이 열처리 중 소멸·방출되는 동안 도펀트 확산이 평형값보다 빨라질 수 있다. Jain 등의 리뷰는 붕소 TED가 약 800°C에서 평형 열확산보다 100배 이상 빠를 수 있고, 결함이 충분히 완화된 후 두 번째 열처리에서는 같은 TED가 재현되지 않는 실험들을 정리한다. 이는 \(T(t)\)와 유지시간만 같으면 결과가 같다는 가정을 반박한다. [R17]

Suzuki는 주입으로 생성된 과잉 자기침입형 Si의 초기 분포를 dose와 에너지에 연계했다. 임계 dose 아래에서는 \(I(x,0)=f_D\Phi g(x)\) 형태로, 임계 dose 위에서는 포화시키는 식을 사용했다. B, As, P의 \(f_D\)는 각각 2, 2, 1.8이고 임계 dose \(\Phi_c\)는 각각 \(1.13\times10^{14}\), \(1.50\times10^{14}\), \(1.34\times10^{14}\ \mathrm{cm^{-2}}\)로 제시됐다. 다만 저자는 실제 주입에서 I와 함께 높은 농도의 vacancy도 생기지만, 모델에서는 vacancy를 직접 계산하지 않고 재결합 후 남은 I만 다룬다고 명시했다. 또한 클러스터 반응의 \(d_c,k_c,m\)은 반응이 충분히 알려지지 않아 fitting parameter라고 밝혔다. [R04]

같은 연구는 TED가 최고온도 유지시간에만 생기는 것이 아니라 램프업 중에도 생길 수 있음을 보인다. 특히 900°C보다 높은 열처리에서 TED가 램프업 기간에 대부분 일어나, 서로 다른 최고온도 조건의 일부 프로파일이 비슷해지는 사례를 제시한다. 따라서 최고온도와 dwell만으로 모델 입력을 구성하면 초기 ramp를 놓칠 수 있다. [R04]

Christensen의 학위논문은 결함 매개 확산을 intermittent diffusion으로 설명한다. 이동 가능한 중간종의 생성률을 \(g\), 소멸률을 \(r\), 이동거리 척도를 \(\lambda\)라 할 때 장시간 정상상태의 유효 확산계수는 \(D_A=D_{AI}g/r=\lambda^2g\)로 표현될 수 있지만, 관측시간이 중간종의 생성/소멸 시간보다 짧으면 확산이 연속적인 Fick 과정과 다르게 나타난다. 논문은 \(t\ll1/g\)에서 intermittent 특성이 두드러지고, \(t\gg1/g\)에서는 Fickian 근사가 좋아진다고 설명한다. 이 시간척도는 모든 B/P/As 공정에 공통인 숫자가 아니라 해당 결함 반응의 속도다. [R05]

### 3.4 TED 메커니즘 자체도 하나로 확정되지 않았다

Jung, Gunawan, Braatz, Seebauer(2004)는 B 확산의 pair diffusion과 kick-out 메커니즘을 함께 포함한 반응 네트워크를 만들고, 문헌의 상충하는 elementary rate parameter를 최대우도 추정과 Monte Carlo로 비교했다. 저자들은 공정 예측용 TED 모델링이 아직 만족스럽지 않으며, 주요 메커니즘도 논쟁 중이라고 서술한다. 자기침입형 Si의 이동 장벽 추정은 전하상태·실험법·계산법에 따라 매우 넓게 분산됐고, 일부 문헌값은 공정온도에서 10자릿수 이상 차이가 난다. [R06]

저자들의 추정 예시로 B-Si_i pair 이동 장벽은 \(65\pm3\ \mathrm{kJ/mol}\) (\(0.67\pm0.03\ \mathrm{eV}\)), B_i 이동은 \(36\pm4\ \mathrm{kJ/mol}\) (\(0.37\pm0.04\ \mathrm{eV}\))로 제시됐다. 그러나 이 값들은 elementary reaction parameter이지, 공정 전체의 유효 B 확산계수와 동일하지 않다. 같은 논문은 추정된 표준편차가 입력 문헌의 bias error를 포함하지 않는다고 명시한다. 따라서 이 숫자를 그대로 시뮬레이터의 단일 D로 쓰면 안 된다. [R06]

### 3.5 반대 결과: TED가 항상 크게 나타나는 것도 아니다

Solmi와 Bersani는 10–20 keV B를 P 또는 As로 미리 도핑한 Si에 주입하고 700–1000°C에서 열처리했다. P 배경농도가 \(1.2\times10^{20}\ \mathrm{cm^{-3}}\)인 시료에서는 검출 가능한 B TED가 관찰되지 않았으며, 저자들은 TED가 10배 미만이라고 보고했다. 즉, “이온주입이면 항상 100배 TED”도 틀린 일반화다. 기판의 donor 농도와 결함 전하상태가 결과를 바꿀 수 있다. [R08]

Collart의 1 keV B 실험에서도 dose가 \(1\times10^{15}\)와 \(5\times10^{15}\ \mathrm{cm^{-2}}\)일 때 결과가 달랐다. 낮은 dose에서는 800–900°C에서 tail 확산이 나타났지만, 높은 dose에서는 900°C까지 눈에 띄는 tail 확산이 없었다. 저자들은 더 안정한 B-rich cluster가 형성된 것으로 해석했다. 같은 온도·시간이라도 dose에 따라 확산/활성화 경로가 바뀐다. [R10]

### 3.6 산화는 확산을 증강시키거나 표면 분배를 바꾼다

John과 Law는 900°C와 1100°C에서 산화 분위기와 고농도 B/As 배경 조건을 달리해 P 확산을 연구했다. 산화는 Si 자기침입형 결함을 표면에서 주입할 수 있고, 이 결함이 P 확산을 변화시킨다. 저자들의 모델은 특정 조건에서 junction-depth 결과를 약 10% 범위로 맞췄지만, 900°C의 가장 높은 배경농도에서는 계산과 측정이 잘 맞지 않는 경우가 있었고, 표면 생성/재결합 항의 도핑 의존성은 직접 확인되지 않았다고 적었다. [R09]

Christensen의 자료는 810°C에서 장시간 산화가 B/P 확산에 영향을 줄 수 있음을 보여준다. 특히 산화/불활성 분위기 차이를 무시하고 “온도와 시간만 같으면 같은 D”로 처리하면 표면에서 들어오는 점결함 플럭스를 놓친다. [R05]

NIST의 SIMS 사례에서는 P가 SiO₂/Si 계면에서 분배되는 프로파일을 관측했다. Grasserbauer는 30 nm 산화막과 Si 계면을 포함한 P 프로파일에서 분배계수 \(M=31.00\)을 보고했고, 표면 산화막을 통한 분배가 최종 농도 프로파일을 바꿀 수 있음을 보여준다. 이 데이터는 순수한 무유속 경계나 고정 표면농도 경계만으로는 설명하기 어렵다. [R13]

---

## 4. 모델이 실패하는 조건과 반대 결론이 성립하는 조건

| 모델/가정 | 적용 가능한 좁은 조건 | 실패하거나 반대 결론이 나오는 조건 | 근거 |
|---|---|---|---|
| constant-source erfc | 표면 공급원이 충분히 크고 \(C_s\)가 유지됨, 단순 표면, 상수 D 근사 가능 | 공급원 고갈, P₂O₅와 단체 P 등 공급원 화학 차이, 산화막 분배, 표면 손실, 고농도 클러스터 | [R02][R03][R07][R13] |
| limited-source Gaussian | 초기 유한 dose가 알려져 있고 Si 내부에서 dose 보존, 표면 무유속, D 상수 | 표면 포획/증발, 산화막 이동, dose 손실, 클러스터 형성·해리, TED | [R04][R10][R11] |
| \(D(T)\)만 쓰는 thermal budget | 점결함이 평형이고 \(D\)가 온도만의 함수이며 경계조건 불변 | 주입 손상, 램프업 TED, 산화 주입, dose/농도 의존성, 비평형 결함의 기억 | [R04][R05][R09][R12] |
| 하나의 \(D_0,E_a\) | 같은 도펀트·기판·농도·전하상태·온도 범위 | 문헌 계수의 큰 분산, 농도 의존 D, Fermi-level/charge-state 변화 | [R03][R04][R06][R07] |
| SIMS 총 농도 = 활성 농도 | 충분히 낮은 농도에서 활성화가 완전하다는 독립 확인이 있을 때만 | 고농도 B/As/P의 cluster/precipitate, 미완전 활성화, SRP의 표면·carrier-spilling artifact | [R10][R11][R13] |
| 접합 깊이 = SIMS의 고정 농도 교차 | 해당 공정에서 전기적 접합과 SIMS 임계농도의 상관관계가 검증된 경우 | 기판 배경농도 변화, 보상 도핑, 활성화율 변화, 비활성 cluster | [R10][R12] |

### 4.1 상수 D 근사가 상대적으로 잘 맞는 경우

다음 조건이면 Fickian 해석해 또는 \(D(T)\) 열예산이 유용한 저비용 근사가 될 수 있다.

- 이온주입 손상으로 인한 과잉 점결함이 충분히 완화된 뒤의 열처리.
- 저농도, 고순도, 균일 기판에서 농도 의존성이 작음.
- 표면 공급원이 안정하거나, 반대로 유한 dose가 보존된다는 것을 독립적으로 확인.
- 산화막 성장/분배, 표면 증발, 클러스터·석출이 무시 가능.
- 웨이퍼 실제 온도 이력과 램프가 계측됨.

이런 조건에서 Anzai의 단체 P 증기 공급 실험처럼 일정 공급원 경계와 tracer 기반 D를 얻을 수 있다. Christensen의 intermittent diffusion 설명도 충분히 긴 관측시간에서 중간종이 정상상태에 도달하면 Fickian 근사가 가능하다고 본다. [R02][R03][R05]

### 4.2 상수 D 모델이 특히 위험한 경우

- 초저에너지/고농도 이온주입 후 짧은 RTA 또는 spike anneal.
- 1 keV B처럼 표면 수 nm에 매우 높은 농도가 만들어지는 경우.
- 주입량이 고농도 클러스터/석출의 임계값 근처를 통과하는 경우.
- 산화 분위기, 얇은 산화막, 표면 캡, 산화막 제거·세정 단계가 열처리 앞뒤에 있는 경우.
- 램프업 속도가 50°C/s 수준까지 느려져 TED가 ramp 중 누적될 수 있는 경우.
- Si와 SiGe, CZ와 FZ, 산소/탄소 농도가 다른 기판 간 계수 전용.

Fiory 등의 0.5 keV B 결과에서 50°C/s 램프의 SIMS 접합 깊이는 100–400°C/s 조건보다 12% 깊었다. 최고온도만으로 모델을 구성하면 이 차이를 예측할 수 없다. [R12]

---

## 5. 공개된 pre/post 프로파일과 계측 한계

아래 자료들은 공개 논문에 실린 그림을 통해 열처리 전후 프로파일을 확인할 수 있다. 다만 이들 논문에서 샘플별 원시 수치표나 계측 불확도를 찾지 못한 경우에는 명시적으로 not found라고 적었다. 그림에서 디지타이즈한 값을 원시 측정값처럼 취급하지 않는다.

| 자료 | 열처리 전후 프로파일과 입력 조건 | 원시 그림/표 위치 | 계측·불확도 | 평가 |
|---|---|---|---|---|
| Collart et al., 2000 [R10] | 1 keV B, \(1\times10^{15}\) 및 \(5\times10^{15}\ \mathrm{cm^{-2}}\), 700–1100°C, 10 s RTP. SIMS as-implanted와 annealed 비교. SRP carrier profile, 4-point sheet resistance, MEIS damage 추가 | Fig. 1: \(1\times10^{15}\) B SIMS; Fig. 2: \(5\times10^{15}\) B SIMS; Fig. 3: SRP와 SIMS; Fig. 4: sheet resistance/active dose; Fig. 5: MEIS | SIMS: PHI 6600, 1.5 keV O₂⁺, 65° 입사, positive secondary ion. SIMS 농도/깊이의 샘플별 불확도 **not found**. SRP 수직 환산 해상도 10–20 Å, MEIS 깊이 해상도 8.5 Å 보고 | 낮은 dose에서는 tail TED, 높은 dose에서는 900°C까지 뚜렷한 TED 억제. 고농도 클러스터와 활성화가 확산과 별개임을 보여주는 강한 반례 |
| Duffy et al., 2005 [R11] | 1.5 keV P, \(1\times10^{15}\ \mathrm{cm^{-2}}\) 또는 \(4\times10^{14}\ \mathrm{cm^{-2}}\); 700°C N₂에서 10 s, 15 min, 2 h; PAI 유무 비교 | Fig. 1: 1.5 keV P, \(1\times10^{15}\) profile; Fig. 2: TEM; Fig. 3: \(4\times10^{14}\) profile; Fig. 4: PAI profile | TOF-SIMS, 0.5 keV Cs⁺ sputter와 15 keV Ga⁺ 분석으로 기술. 해당 profile의 깊이·농도 불확도 **not found**. 원시 CSV/table **not found**. 웨이퍼의 전체 ramp/cool \(T(t)\) **not found** | 저온 열처리 후 P가 깊은 쪽이 아니라 표면 쪽으로 이동하는 반례. 평형 Fick의 단순 확산 길이만으로 설명 불가 |
| Suzuki, 2003 [R04] | B/As/P의 저 dose 평형 프로파일과 주입 TED 프로파일, 주입 dose/에너지/온도 비교 | Fig. 1–6: 평형 확산/온도 의존성; Fig. 7–13: B/As TED; Fig. 14: P의 \(5\times10^{13}\), \(5\times10^{14}\), \(5\times10^{15}\ \mathrm{cm^{-2}}\) dose 비교 | SIMS profile 사용. 프로파일별 깊이·농도 불확도와 원시 CSV **not found** | 모델과 데이터가 같은 논문에 있으므로 독립 검증 데이터로 간주하지 말 것. 모델의 가정·피팅계수 검토에 사용 |
| Fiory et al., 2002 [R12] | 0.5 keV B, \(1\times10^{15}\ \mathrm{cm^{-2}}\), spike RTA. 램프업 50–400°C/s 비교, 냉각 약 100°C/s. 시트저항 \(550\ \Omega/\square\)를 맞추도록 최고온도 조정 | Fig. 1: 0.5–5 keV B의 as-implanted/1050°C 10 s profile; Fig. 3: 유효 확산·활성화 Arrhenius; Fig. 4: ramp rate별 SIMS \(X_J\); Fig. 5: 활성화율 | SIMS \(X_J\)는 \(C_B=10^{18}\ \mathrm{cm^{-3}}\) 깊이로 정의. 샘플별 SIMS 불확도와 원시 표 **not found**. Figure 4에 최고온도가 표시되나 전체 \(T(t)\) 원시 trace **not found** | ramp rate에 따른 접합 깊이 차이를 정량적으로 비교할 수 있는 외부 challenge |
| Grasserbauer, 1988 [R13] | P 주입 후 SiO₂/Si 계면의 최종 분배 프로파일. 30 nm 산화막, 50 keV P, \(5\times10^{14}\ \mathrm{cm^{-2}}\), 다단 산화/질화/산화막 공정 | Fig. 3: SiO₂/Si 계면 P 농도 프로파일과 분배계수 \(M=31.00\) | 저자는 계면 프로파일의 point uncertainty를 약 30%로 추정. 샘플별 pre-anneal 프로파일과 원시 table **not found** | pre/post 짝 데이터는 아니지만 표면 분배를 무시한 경계조건이 왜 위험한지 보여주는 공개 계측 사례 |

### 5.1 Collart: dose가 커지면 TED가 오히려 약해지는 사례

Collart의 1 keV B \(1\times10^{15}\ \mathrm{cm^{-2}}\) 시료는 700°C 10 s에서 as-implanted와 거의 같은 프로파일이었다. 800°C에서 \(10^{19}\ \mathrm{cm^{-3}}\) 아래 tail에 변화가 보이고, 850–900°C에서 tail 이동이 커졌지만 20–150 Å의 피크는 거의 움직이지 않았다. 900°C 후 immobile peak dose가 \(1.1\times10^{14}\ \mathrm{cm^{-2}}\) 줄었지만 tail 증가는 \(2\times10^{13}\ \mathrm{cm^{-2}}\)에 불과했다. 저자들은 나머지가 표면으로 이동해 갇히거나 증발했을 가능성을 제시했다. 1000°C에서는 피크 감소와 tail 증가가 더 커지고, 1100°C에서 immobile peak가 거의 사라졌다. [R10]

반면 \(5\times10^{15}\ \mathrm{cm^{-2}}\)의 고 dose 시료는 피크 농도가 약 \(5\times10^{21}\ \mathrm{cm^{-3}}\), 즉 Si 원자 밀도의 약 10%였다. 900°C까지 눈에 띄는 tail 확산이 없었고, 1000°C에서도 피크 감소와 tail 증가가 1:1로 대응하지 않았다. 고농도 B-rich cluster가 더 안정하게 형성됐다는 해석이 제시됐다. [R10]

SRP carrier profile은 SIMS 화학 프로파일과 일치하지 않았다. 논문은 SRP의 carrier spilling이 접합 깊이를 과소평가할 수 있고, 표면 산화막을 bevel 전에 증착한 일부 샘플은 SRP 표면에서 인공적인 step을 만들었다고 보고한다. 이 데이터에서 SIMS 농도 프로파일과 활성 농도 프로파일을 같은 출력으로 취급하면 안 된다. [R10]

### 5.2 Duffy: 저온에서 P가 표면 방향으로 이동하는 반례

Duffy 등은 1.5 keV P, \(1\times10^{15}\ \mathrm{cm^{-2}}\)를 주입한 뒤 700°C N₂에서 10 s, 15 min, 2 h 열처리했다. 비정질화된 층의 재결정 이후 P 프로파일은 깊은 쪽으로 단순히 퍼지는 것이 아니라 표면 쪽으로 이동했고, \(10^{20}\ \mathrm{cm^{-3}}\) 등농도 위치가 10 s 후 약 0.7 nm, 15 min 후 약 2.4 nm 표면 쪽으로 이동했다. 2 h 프로파일은 15 min과 거의 비슷했다. 논문은 이 현상을 실리콘 interstitial 결함의 존재와 소멸에 연결한다. [R11]

이 데이터는 다음 두 점에서 단순 열예산 모델의 반례다.

1. profile이 단순히 넓어지는 것만이 아니라 표면 쪽으로 이동할 수 있다.
2. 15 min 이후 2 h까지의 변화가 작아, 일정 D로 계속 확산하는 모델의 시간 의존성과 다르다.

그러나 보고된 0.7–2.4 nm 이동은 초얕은 프로파일에서 작은 길이다. 해당 TOF-SIMS의 샘플별 깊이 불확도는 **not found**이므로, 이 이동량을 불확도 없는 정확한 절대값으로 취급하면 안 된다. [R11]

### 5.3 계측 불확도를 데이터셋에 그대로 적용하지 말 것

Grasserbauer의 NIST SIMS metrology 논문은 최적화된 조건에서 B 농도 약 5%, P 농도 약 20%, 깊이 축 약 5% 수준의 일반적 정확도 추정을 제시한다. 그러나 이는 특정 장비·매트릭스·교정 조건의 값이며 Duffy의 TOF-SIMS, Collart의 PHI 6600 또는 Suzuki의 SIMS 데이터셋에 그대로 대입할 수 있는 불확도가 아니다. 특히 SiO₂/Si 계면 P 프로파일에서는 약 30% point uncertainty가 추정됐다. [R13]

따라서 공개 프로파일 표에는 “계측법”과 “샘플별 불확도”를 분리해야 한다. 불확도가 공개되지 않은 데이터는 원시 그림을 디지타이즈한 뒤 측정 불확도를 0으로 두는 것이 아니라, **불확도 미보고 데이터**로 표시한다.

---

## 6. Held-out 검증 설계: Fiory 2002 ramp-rate 사례

### 6.1 검증 목적

검증 질문은 “최고온도와 dwell만 입력한 Fick 모델이 ramp-rate에 따른 TED 차이를 예측하는가?”이다. Fiory 등의 0.5 keV B 실험을 held-out challenge로 사용한다. 이 사례는 논문에서 SIMS \(X_J\)를 \(10^{18}\ \mathrm{cm^{-3}}\) B 농도 깊이로 정의하고, 50–400°C/s ramp-up 조건을 비교한다. [R12]

### 6.2 입력 이력과 홀드아웃 규칙

| 항목 | 검증 입력 |
|---|---|
| 도펀트 | B |
| 주입 에너지 | 0.5 keV |
| 주입 dose | \(1\times10^{15}\ \mathrm{cm^{-2}}\) |
| 열처리 | Arc-lamp spike RTA |
| 램프업 | 50, 100, 200, 400°C/s 비교 |
| 냉각 | 약 100°C/s로 보고 |
| 최고온도 | Figure 4의 기호 옆에 표시된 값. 숫자 원시표는 not found |
| 제어 조건 | 램프 속도에 따른 열예산 차이를 보정하기 위해 최고온도를 조절, \(R_s=550\ \Omega/\square\) |
| 분위기/산화막 | 이 ramp-rate 비교 케이스의 상세 분위기·산화막 조건은 접근 가능한 본문에서 완전하게 특정되지 않음: not found |
| 전체 웨이퍼 \(T(t)\) | 원시 trace not found |

이 사례를 수치 검증으로 쓰려면 Figure 4에서 최고온도와 \(X_J\)를 사전에 디지타이즈하고, 원본 figure 해상도·축 보정 오차를 함께 기록해야 한다. 디지타이즈를 마치기 전에 모델 파라미터를 고정하고, Fiory Figure 4의 ramp-rate 결과는 파라미터 추정에 사용하지 않는다. Collart의 1 keV B profile과 별도 평형 B 계수로 학습/보정하고 Fiory Figure 4를 외부 holdout으로 남기는 구성을 권한다. [R05][R10][R12]

### 6.3 예측 관측량과 오차 단위

주 예측량은 논문과 같은 SIMS 화학 프로파일 기준 접합 깊이다.

\[
X_J^{\mathrm{SIMS}}
=
x\ \mathrm{such\ that}\ 
C_B^{\mathrm{SIMS}}(x)=10^{18}\ \mathrm{cm^{-3}}
\]

모델 예측과 관측의 오차는

\[
e_x=X_{J,\mathrm{pred}}-X_{J,\mathrm{obs}}
\]

로 정의하고 단위는 nm로 둔다. 상대오차는

\[
e_{\mathrm{rel}}=
100\frac{X_{J,\mathrm{pred}}-X_{J,\mathrm{obs}}}
{X_{J,\mathrm{obs}}}\ \%
\]

로 기록한다. 램프 속도 효과는 다음과 같이 추가 비교한다.

\[
R_{\mathrm{ramp}}=
\frac{X_J(50^\circ\mathrm{C/s})}
{\operatorname{mean}[X_J(100),X_J(200),X_J(400)]}
\]

논문은 50°C/s의 \(X_J\)가 100–400°C/s 범위보다 12% 깊었다고 보고한다. 이 12%는 관측된 결과이지 사전에 허용오차로 선택할 값이 아니다. [R12]

이 \(X_J^{\mathrm{SIMS}}\)는 논문 정의를 재현하는 화학적 지표다. 실제 전기적 접합 깊이 검증을 위해서는 활성 농도 프로파일을 추가로 측정해야 한다. [R10][R12]

### 6.4 허용오차는 결과를 보기 전에 정한다

숫자 허용오차를 12% 관측 결과에 맞춰 사후 설정하면 검증이 아니다. 허용오차는 제품/공정의 접합 깊이 예산에서 먼저 정한다.

1. 소자 설계 또는 공정 통합에서 허용하는 최대 접합 깊이 오차 \(\tau_{\mathrm{use}}\) (nm)를 정한다. 해당 제품 사양이 없으면 수치 허용오차는 **not found**이며 임의의 5%/10%를 만들어내지 않는다.
2. SIMS 깊이축 교정, 농도 임계값 보간, 웨이퍼 온도 교정, 시간 동기화에서 오는 불확도를 독립 교정 데이터로 계산한다.
3. 예측오차의 결합 표준불확도를 \(u_e\)라 하고, 적용한 분포/자유도에 맞는 확장불확도 \(U_{95}\)를 계산한다.
4. 보수적인 guard-band 판정은 다음으로 고정한다.

\[
|e_x|+U_{95}\le \tau_{\mathrm{use}}
\]

5. 결과를 열기 전에 \(\tau_{\mathrm{use}}\), \(U_{95}\) 산출법, 제외 조건, 파라미터 파일 hash를 등록한다.

NIST는 SIMS 일반 정확도와 RTP 온도 교정 불확도를 제공하지만, Fiory 데이터셋 자체의 샘플별 SIMS 불확도와 전체 \(T(t)\)는 **not found**다. 그러므로 공개 그림만으로는 엄밀한 수치 pass/fail을 내릴 수 없다. 이 사례는 ramp-rate 민감도에 대한 강한 반증/도전 사례이며, 정식 수치 승인에는 동일 조건의 재실험과 계측 불확도 공개가 필요하다. [R12][R13][R14][R15]

---

## 7. 시뮬레이터에 대한 권고

### 7.1 기본 구현

1. **초기조건 우선:** 가능한 경우 실측 \(C_{\mathrm{chem}}(x,0)\)를 저장한다. 초기 Gaussian 추정은 데이터가 없을 때만 대체값으로 사용하고, 그 provenance를 남긴다.
2. **1D 보존형 수치해:** 깊이 방향 finite-volume 또는 보존형 finite-difference로 \(\partial_t C=\partial_x(D\partial_x C)\)를 푼다. 닫힌 형태의 erfc/Gaussian은 검증용 기준해로만 유지한다.
3. **D 라이브러리 분리:** 도펀트(B/P/As), 기판(CZ/FZ/epi), 배경 도핑, 농도 범위, 산화 분위기, 온도 범위를 key로 계수를 저장한다. 한 계수를 다른 조건에 적용할 때 경고한다.
4. **최소 기억상태:** TED가 가능한 주입 후 공정에는 \(S_I\) 같은 과잉 결함 상태를 둔다. 클러스터가 관측되는 고농도 영역에는 \(f_{\mathrm{cl}}\)과 활성화율을 분리한다.
5. **표면 경계 분기:** constant-source, finite-source, no-flux, Robin/segregation을 명시적으로 선택한다. 선택 근거가 없으면 default로 숨기지 말고 “경계조건 미확정” 상태로 출력한다.
6. **두 종류의 결과:** 총 화학 프로파일과 활성 프로파일을 별도 출력하고, 접합 깊이는 활성 순농도에서 산출한다.
7. **검증 상태:** 계수 출처, 온도 범위, 농도 범위, 계측 불확도, 독립 검증 여부를 함께 저장한다. 근거가 없는 extrapolation은 “미검증”으로 표시한다.

### 7.2 이산시간 업데이트

시간 간격 \(\Delta t\)에서 \(T_k\)와 상태변수를 갱신한다. 단순 열예산만 쓰면

\[
\Theta_{k+1}=\Theta_k+D(T_k)\Delta t
\]

이지만, defect memory가 있으면

\[
S_{I,k+1}
=
S_{I,\mathrm{eq}}+
(S_{I,k}-S_{I,\mathrm{eq}})
e^{-\Delta t/\tau_I}
+\Delta S_{I,\mathrm{gen}}
\]

와 같이 별도 상태를 적분한다. \(\Delta S_{I,\mathrm{gen}}\)은 해당 시간 구간에서의 주입/산화 생성량이며, 실측 또는 검증된 생성 모델이 필요하다. \(\Delta t\)가 \(\tau_I\)보다 지나치게 크면 생성과 소멸의 순서를 잃으므로 내부 substep 또는 해석적 업데이트를 사용한다. 이 업데이트는 모델 구현 제안이며, \(\tau_I\)의 보편 숫자는 **not found**. [R04][R05]

### 7.3 실패를 검출하는 자동 경고

- 초기/최종 dose 적분이 측정 불확도 범위 안에서 보존되지 않으면 surface loss/source exchange 경고.
- SIMS 총 농도와 활성 농도 차이가 크면 cluster/deactivation 경고.
- 주입 직후 또는 산화 공정이면 TED/OED 모델이 비활성인 경우 경고.
- 농도가 고용도/캐리어 포화 영역에 접근하면 \(D(C)\) 및 cluster 모델 필요 경고.
- 실제 웨이퍼 \(T(t)\)가 없고 setpoint만 있으면 thermal-history confidence를 낮춤.
- 보정 범위 밖의 온도·dose·배경농도·산화막으로 외삽하면 “미검증” 태그.
- 접합 깊이가 SIMS 임계농도에서만 산출됐으면 “전기적 접합 깊이 미검증” 태그.

---

## 8. 최종 판단: 어떤 compact model을 선택할 것인가

**권장 기본 모델:** 실측 초기 프로파일 + 보존형 1D Fick PDE + 실제 웨이퍼 \(T(t)\) + 농도/캐리어 의존 \(D_{\mathrm{eq}}(T,C,n,p)\) + 명시적 표면 경계.

**이온주입 후 짧은 열처리 또는 초얕은 접합:** 여기에 최소 1개의 비평형 점결함 기억 상태 \(S_I\)를 추가하고, 고농도에서는 클러스터/활성화 상태 \(f_{\mathrm{cl}}\)를 별도 추가한다. 파라미터를 독립적으로 측정할 수 없으면 이 상태변수를 “가정된 모델”로 표시하고, 임의의 숫자로 자동 보정하지 않는다. [R04][R05][R06][R10][R12]

**erfc/Gaussian을 허용할 조건:** 공정이 평형 확산에 가깝고, 표면 공급 또는 유한 dose 보존이 확인되며, 농도 의존성·산화·클러스터·TED가 작다는 증거가 있을 때만. 반대 조건에서는 두 해석해를 기준해/회귀 테스트로만 사용한다. [R01][R02][R03][R07]

---

## 9. 권고 → 근거 URL 매핑

| 권고 | 이 사례에서 바꾸는 점 | 근거 |
|---|---|---|
| 초기 프로파일을 SIMS로 입력하고 dose를 독립 교정 | 주입 에너지로 초기 profile을 추정하는 대신 측정 profile을 사용. dose 보존 여부도 별도 확인 | [R10][R11][R16] |
| SIMS 화학 농도와 활성 농도를 분리 | SIMS 피크를 곧바로 전기적 접합으로 해석하지 않음 | [R10][R12][R13] |
| constant-source/limited-source를 명시적 경계 유형으로 분리 | erfc/Gaussian 선택을 숨은 기본값이 아닌 공정 경계조건으로 바꿈 | [R01][R02][R03][R07] |
| 실제 웨이퍼 \(T(t)\)를 사용 | setpoint·peak·dwell만으로 ramp/TED를 무시하지 않음 | [R04][R12][R14][R15] |
| TED 기억 상태를 추가 | 같은 온도라도 초기 주입 손상/결함 이력에 따라 다른 결과를 허용 | [R04][R05][R06][R17] |
| 고농도 D(C)와 cluster/activation을 분리 | As/P의 carrier saturation과 B cluster의 비활성 피크를 반영 | [R07][R08][R10] |
| 산화/표면 분배 경계조건을 별도 모델링 | 산화로 인한 점결함 주입 및 SiO₂/Si 분배를 표면 고정농도로 축약하지 않음 | [R09][R13] |
| 불확도 기반 사전 허용오차 | 공개 그림의 디지타이즈 값에 허위 정밀도를 부여하지 않음 | [R12][R13][R14][R15] |
| Fiory ramp-rate case를 held-out으로 보존 | ramp 속도 민감도를 모델의 외부 검증으로 사용하고, 12% 결과에 맞춰 허용오차를 사후 설정하지 않음 | [R12] |

---

## 10. 출처 목록

모든 URL은 보고서의 주장에 연결되는 공개 논문·기관 자료다. 논문 저자·연도·학술지/학회와 공개된 원문 또는 DOI를 함께 적었다.

**[R01]** J. Crank, *The Mathematics of Diffusion*, 2nd ed., Clarendon Press, 1975. Fick 확산 방정식과 경계조건별 해석해의 표준 수학 참고서.  
URL: https://people.bath.ac.uk/ensdasr/PAPERS/Crank-The-Mathematics-of-Diffusion.pdf

**[R02]** Saburo Yanagisawa, Yoshikazu Hashimoto, Shuichiro Anzai, “Diffusion of Phosphorus into Metallic Silicon,” *Journal of the Japan Institute of Metals*, 26(5), 334–338 (1962). P(111) 확산, 방사화 적린 추적자, 전해연마, 1180–1330°C, 저표면농도 D 식.  
URL: https://doi.org/10.2320/jinstmet1952.26.5_334

**[R03]** Shuichiro Anzai, Saburo Matsumoto, Chosei Shimoshige, Saburo Yanagisawa, “Diffusion of Phosphorus in Silicon,” *Keio Engineering Reports*, 19(74), 39–45 (1966). 과거 P 확산 활성화에너지의 2.5–4.4 eV 분산과 단체 P tracer 결과 2.9 eV 비교.  
URL: https://koara.lib.keio.ac.jp/xoonips/modules/xoonips/download.php/KO50001004-00190074-0039.pdf?file_id=93567

**[R04]** K. Suzuki, “Model for Transient Enhanced Diffusion of Ion-Implanted Boron, Arsenic, and Phosphorous over Wide Range of Process Conditions,” *Fujitsu Scientific & Technical Journal*, 39(1), 138–149 (2003). B/As/P TED, dose/energy 의존 결함, 클러스터 피팅계수, 램프업 이력.  
URL: https://www.fujitsu.com/global/documents/about/resources/publications/fstj/archives/vol39-1/paper16.pdf

**[R05]** B. Christensen, *Dopant Diffusion in Si and SiGe*, PhD thesis, KTH Royal Institute of Technology (2004). intrinsic 확산계수, intermittent diffusion, 산화·결함·SIMS 측정의 한계.  
URL: https://www.diva-portal.org/smash/get/diva2:9552/FULLTEXT01.pdf

**[R06]** M. Y. L. Jung, R. Gunawan, R. D. Braatz, E. G. Seebauer, “Pair Diffusion and Kick-out: Contributions to Diffusion of Boron in Silicon,” *AIChE Journal*, 50(12), 3248–3256 (2004). B 확산 메커니즘 논쟁, elementary parameter 불확도와 모델의 예측 한계. DOI: 10.1002/aic.10220.  
URL: https://doi.org/10.1002/aic.10220  
공개 PDF: https://web.mit.edu/braatzgroup/81_Pair-diffusion_and_kick-out_contributions_to_diffusion_of_boron_in_silicon.pdf

**[R07]** S. Solmi, D. Nobili, “High Concentration Diffusivity and Clustering of Arsenic and Phosphorus in Silicon,” *Journal of Applied Physics*, 83(5), 2484–2490 (1998). 고농도 As/P의 \(D(C)\), carrier saturation, cluster/precipitate. DOI: 10.1063/1.367008.  
URL: https://doi.org/10.1063/1.367008  
공개 PDF: https://pubs.aip.org/aip/jap/article-pdf/83/5/2484/18698872/2484_1_online.pdf

**[R08]** S. Solmi, M. Bersani, “Effects of Donor Concentration on Transient Enhanced Diffusion of Boron in Silicon,” *Journal of Applied Physics*, 87(8), 3696–3699 (2000). \(1.2\times10^{20}\ \mathrm{cm^{-3}}\) P 배경에서 검출 가능한 B TED가 없었던 음성 결과. DOI: 10.1063/1.372402.  
URL: https://doi.org/10.1063/1.372402

**[R09]** H. C. John, M. E. Law, “Oxidation Enhanced Diffusion of Phosphorus in Silicon in Heavily Doped Background Concentrations,” *Journal of The Electrochemical Society*, 140(5), 1488–1492 (1993). 산화로 인한 자기침입형 결함 주입과 P 확산, 모델 가정·불일치. DOI: 10.1149/1.2221584.  
URL: https://doi.org/10.1149/1.2221584  
공개 PDF: https://citeseerx.ist.psu.edu/document?doi=4f7749004629ab632ec51f495d066ff00858c226&repid=rep1&type=pdf

**[R10]** E. J. H. Collart, A. J. Murrell, M. A. Foad, J. A. van den Berg, S. Zhang, D. G. Armour, R. D. Goldberg, T.-S. Wang, A. G. Cullis, T. Clarysse, W. Vandervorst, “Cluster Formation During Annealing of Ultra-Low-Energy Boron-Implanted Silicon,” *Journal of Vacuum Science & Technology B*, 18(1), 435–439 (2000). 1 keV B, dose 의존 TED/cluster, SIMS/SRP/MEIS 비교. DOI: 10.1116/1.591207.  
URL: https://doi.org/10.1116/1.591207

**[R11]** Ray Duffy, V. C. Venezia, Josine Loo, M. J. P. Hopstaken, Marcel A. Verheijen, J. G. M. van Berkum, G. C. J. Maas, Y. Tamminga, T. Dao, C. Demeurisse et al., “Low-temperature Diffusion of High-concentration Phosphorus in Silicon, a Preferential Movement toward the Surface,” *Applied Physics Letters*, 86, 081917 (2005). 700°C 후 P의 표면 방향 이동, TOF-SIMS/TEM. DOI: 10.1063/1.1869540.  
URL: https://doi.org/10.1063/1.1869540  
공개 전문/그림: https://www.researchgate.net/publication/7897780_Low-temperature_diffusion_of_high-concentration_phosphorus_in_silicon_a_preferential_movement_toward_the_surface

**[R12]** A. T. Fiory, S. Chawda, S. Madishetty, S. Mehta, S. Ravindra, S. McCoy, M. Lefrançois, K. Bourdelle, J. McKinley, H.-J. Gossmann, A. Agarwal, “Transient-Enhanced Diffusion in Shallow-Junction Formation,” *Journal of Electronic Materials*, 31(10), 999–1003 (2002). 0.5 keV B, 50–400°C/s ramp, SIMS 접합 깊이의 ramp-rate 효과.  
URL: https://web.njit.edu/~sirenko/PapersNJIT/Ravi_JEM_2002.pdf

**[R13]** M. Grasserbauer, “Quantitative Secondary Ion Mass Spectrometry,” *Journal of Research of the National Bureau of Standards*, 93(3), 510–518 (1988). SIMS 정량 정확도, SiO₂/Si 계면 P 분배 프로파일, point uncertainty. DOI: 10.6028/jres.093.140.  
URL: https://nvlpubs.nist.gov/nistpubs/jres/093/jresv93n3p510_A1b.pdf

**[R14]** B. K. Tsai, D. P. DeWitt, “ITS-90 Calibration of Radiometers Using Wire/Thin-film Thermocouples in the NIST RTP Tool: Effective Emissivity Modeling,” *7th International Conference on Advanced Thermal Processing of Semiconductors* (1999). RTP 웨이퍼 온도 불확도 및 방사율 보정.  
URL: https://www.nist.gov/publications/its-90-calibration-radiometers-using-wirethin-film-thermocouples-nist-rtp-tool-2

**[R15]** K. G. Kreider, D. W. Allen, D. H. Chen, D. P. DeWitt, C. W. Meyer, B. K. Tsai, “Effects of Wafer Emissivity on Light-Pipe Radiometry in RTP Tools,” *IEEE International Conference on Advanced Thermal Processing of Semiconductors* (2001). 900°C에서 저방사율 박막으로 인한 LPRT 표시 편차 최대 36°C.  
URL: https://www.nist.gov/publications/effects-wafer-emissivity-light-pipe-rediometry-rtp-tools

**[R16]** D. S. Simons, R. G. Downing, G. P. Lamaze, R. M. Lindstrom, R. R. Greenberg, R. L. Paul, S. Schiller, W. F. Guthrie, “Development of Certified Reference Materials of Ion-Implanted Dopants in Silicon for Calibration of Secondary Ion Mass Spectrometers,” *Journal of Vacuum Science & Technology B* (2007). B/P/As implanted dose reference materials와 독립 핵분석 인증. DOI: 10.1116/1.2759937.  
URL: https://doi.org/10.1116/1.2759937  
NIST SRM 2134 certificate: https://tsapps.nist.gov/srmext/certificates/2134.pdf

**[R17]** S. C. Jain, W. Schoenmaker, R. Lindsay, P. A. Stolk, S. Decoutere, M. Willander, H. E. Maes, “Transient Enhanced Diffusion of Boron in Si,” *Journal of Applied Physics*, 91(11), 8919–8941 (2002). TED에 관한 문헌 리뷰와 실험 정리. DOI: 10.1063/1.1471941.  
URL: https://doi.org/10.1063/1.1471941

---

## 11. 이 관점이 바꾸는 것

이 반대 증거 관점은 “도펀트 확산을 계산할 수 있는가?”보다 먼저 “어떤 초기 상태·표면 경계·온도 이력·활성화 관측량을 실제로 알고 있는가?”를 묻게 한다. 따라서 시뮬레이터는 하나의 junction-depth 숫자만 반환하지 말고, 화학 프로파일, 활성 프로파일, 표면/산화막 분배, dose 질량수지, 접합 깊이, 적용 계수의 유효 범위와 불확도를 함께 반환해야 한다. 측정되지 않은 조건은 모델이 알아서 메우는 대신 “not found / 미검증”으로 남겨야 한다.

| 추천 | 우리 제조 시뮬레이터에 바뀌는 점 | 근거 URL |
|---|---|---|
| Fick 해석해는 기준해로, 기본 공정 계산은 실측 초기조건을 넣은 PDE로 | erfc/Gaussian이 모든 공정의 기본값이 되는 것을 막음 | https://people.bath.ac.uk/ensdasr/PAPERS/Crank-The-Mathematics-of-Diffusion.pdf |
| 실제 웨이퍼 \(T(t)\)를 입력 | ramp-up과 emissivity bias가 결과에 들어감 | https://www.nist.gov/publications/its-90-calibration-radiometers-using-wirethin-film-thermocouples-nist-rtp-tool-2 ; https://www.nist.gov/publications/effects-wafer-emissivity-light-pipe-rediometry-rtp-tools |
| TED 기억 상태와 cluster/activation 상태를 분리 | 주입 손상과 비활성화가 최종 junction에 미치는 영향을 반영 | https://www.fujitsu.com/global/documents/about/resources/publications/fstj/archives/vol39-1/paper16.pdf ; https://doi.org/10.1116/1.591207 |
| 표면 공급원·산화막 분배를 별도 경계로 모델링 | 고정 표면농도와 무유속이라는 숨은 가정을 제거 | https://doi.org/10.1149/1.2221584 ; https://nvlpubs.nist.gov/nistpubs/jres/093/jresv93n3p510_A1b.pdf |
| 화학 농도와 활성 농도 모두 측정·검증 | SIMS 농도를 곧바로 전기적 접합 깊이로 취급하지 않음 | https://doi.org/10.1116/1.591207 ; https://web.njit.edu/~sirenko/PapersNJIT/Ravi_JEM_2002.pdf |
| 허용오차는 제품 사양과 독립 계측 불확도로 사전 등록 | 공개 논문의 불확도 미보고 데이터를 허위 정밀도 pass/fail로 바꾸지 않음 | https://doi.org/10.1063/1.1869540 ; https://nvlpubs.nist.gov/nistpubs/jres/093/jresv93n3p510_A1b.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf |

