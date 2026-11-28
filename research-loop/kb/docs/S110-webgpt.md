---
id: S110-webgpt
question_id: S110
domain: semiconductor-processes
source: webgpt
title: 열처리 이력에 따른 불순물 확산 깊이
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIFFUSION 행의 공정 모델·실측 연결 한계
---
# S110 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S110 연구 보고서 — 열 이력에 따른 실리콘 도펀트 접합 깊이의 축약 물리 모델

조사일: 2026-11-28. 범위: 전공정의 열 확산 및 주입 후 열처리. 목적: 제조 시뮬레이터의 개별 재료 상태 변환을 독립 실험으로 검증할 수 있도록 입출력, 계수, 적용 범위, 공개 실험자료와 판정 계약을 정의한다.

## 0. 요약 및 채택 판정

**권고: 열 예산(thermal budget)을 누적하는 1차원 Fick 확산 모델을 1단계 축약 모델로 채택하고, 표면 공급 경계조건에 따라 erfc 해, 유한량 Gaussian 해, 초기 실측 프로파일의 확산 또는 보존형 1차원 수치해를 선택한다.** 단결정 Si, 농도 의존성이 작은 평형 확산, 공간적으로 균일한 온도, 명시된 표면 경계에서만 적용한다. 이는 구현 권고이지 모든 이온주입·활성화 공정의 정확도가 보증됐다는 뜻이 아니다.

- **확립:** Fick의 법칙과 경계조건별 해. 출처: C. F. Gibbon (1970), “Diffusion in Silicon: Properties and Techniques”, C. P. Marsden 편, NBS Special Publication 337, Silicon Device Processing, §1.1 식 (1)–(4). https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf
- **확립:** 실제 B/P/As 확산에는 점결함, 산화, 비평형 결함과 농도에 의한 영향이 있다. P. M. Fahey, P. B. Griffin, J. D. Plummer (1989), Reviews of Modern Physics 61, 289–384. https://doi.org/10.1103/RevModPhys.61.289 ; P. A. Stolk et al. (1997), Journal of Applied Physics 81, 6031–6050. https://doi.org/10.1063/1.364452
- **관행/권고:** SIMS의 총 원자 농도와 전기적 활성 농도를 별개로 취급한다. 농도 임계값 깊이와 실제 p-n 접합 깊이는 별도 지표로 저장한다. 근거: ISO 17560:2014, https://www.iso.org/standard/65114.html ; Stolk et al. (1997), https://www.ele.uva.es/~simulacion/StolkJAP97.pdf ; Lee et al. (2008), https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf
- **문헌 간 차이/논쟁:** 평형이라고 보고된 확산계수조차 표면 산화 방지 여부와 선행 열처리 등 실험 조건에 따라 차이가 있다. 하나의 보편적인 B/P/As 계수표를 모든 공정에 강제하지 않는다. Naganawa et al. (2008), Japanese Journal of Applied Physics 47, 6205–6207, https://doi.org/10.1143/JJAP.47.6205 ; Haddara et al. (2000), Applied Physics Letters 77, 1976–1978, https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf
- **검증 판정:** 공개 전후 프로파일은 확보했지만, 동일 실험의 원시 숫자 배열, 전체 웨이퍼 온도 시간 이력, 점별 계측 불확도 및 활성 농도가 모두 갖추어진 공개 hold-out 세트는 이번 조사에서 not found. 검증 후보와 독립 계수는 확보했으나 실측 정확도 합격은 아직 판정할 수 없다.

### 조사 방법과 증거 구분

일반 웹 검색으로 NBS/NIST, ISO, JCGM, ASME, APS/AIP, 일본 대학의 저자 공개 원문 및 Surface Analysis Society of Japan의 논문을 조사했다. PDF 원문 텍스트를 열고 주요 그림(Naganawa Fig.1–4, Lee Fig.1–2, NIST SRM 2137 인증서)을 페이지 이미지로 대조했다. 일부 PDF 이미지 요청은 실패했으며 해당 자료는 열람 가능한 원문 텍스트와 그림 캡션으로 확인한 범위만 사용한다. Christensen et al. (2003)은 원출판 DOI 직접 열람 실패로 공개 초록에 한정한다. 표준은 공개 범위·요약을 사용했으며 유료 전문은 검토하지 않았다. not found는 이번 검색에서 확보하지 못했다는 뜻이지 자료가 세계 어디에도 존재하지 않는다는 뜻은 아니다. 수치 재계산, 수학적 유도, 구현 및 검증 규칙은 논문의 직접 보고값과 구분한다.

## 1. (a) 공정 경계와 계측 계약

### 1.1 공정의 시작과 종료

[권고] 제조 시뮬레이터에서는 “도펀트가 들어간 Si 재료 상태 + 표면 공급원 상태 + 실제 웨이퍼 온도 경계”를 받아 열처리 후 농도 상태를 내놓는 단위 공정을 별도로 둔다. 이온주입 자체, 산화막 성장, 활성화, 후속 식각 및 이동을 동일한 경험적 접합 깊이 식에 숨기지 않는다. 주입 에너지·선량으로부터 초기 분포를 만드는 단계와 열 확산 단계는 분리한다. 근거: Haddara et al. (2000), https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; Naganawa et al. (2008), https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf

가정: 평면 벌크 단결정 Si, 한 표면에서 깊이 방향으로 1차원, 물질좌표 x=0은 Si 표면, x>0은 Si 내부, 열처리 중 표면 이동 없음, 각 종의 희박·평형 확산을 독립적으로 취급할 수 있다고 가정한다. 표면막이 있으면 좌표 원점을 별도로 관리한다. 이 가정을 벗어나는 경우는 4절에서 다룬다. 공통 물리 엔진의 재료 상태 저장·복원과 열 경계 입력에 연결하는 것은 프로젝트에 대한 설계 제안이며 외부 실험 결과가 아니다.

| 항목 | 필요한 입출력 및 단위 | 계측 방법 및 주의 | 근거 URL |
|---|---|---|---|
| 초기 총 농도 | 각 종 C_i(x,0), atoms/cm³; x, cm 또는 nm | 열처리 전 동일 웨이퍼의 대표 조각 또는 동일 로트의 대응 시편 SIMS. 주입기 명목 선량만으로 대신하지 않는다. 파괴 계측이므로 동일 위치의 전후 비파괴 반복 측정으로 취급하지 않는다. | https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://www.iso.org/standard/65114.html |
| 배경 도핑 | N_D(x), N_A(x), atoms/cm³, 활성 여부 | 별도 기판 성적서 및 농도 계측, 저항률을 사용할 때에는 변환식과 불확도를 함께 기록. 저항률만으로 전기적 접합 깊이 확정 금지. | https://advanced.onlinelibrary.wiley.com/doi/10.1002/aenm.201401745 |
| 표면 공급 | C_s(t) [atoms/cm³], J_s(t) [atoms/(cm²·s)], 또는 초기 공급량 Q [atoms/cm²]; 막의 두께·조성·계면 위치 | 지속 공급인지, 유한 저장고인지, 주입 후 공급원 제거인지 명시. Si/막 각각의 농도 프로파일 적분, 표면 농도·잔류 공급량 계측, 공급 및 제거 시각 기록. 기체 유량을 Si 경계 농도로 직접 대체하지 않는다. | https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; https://doi.org/10.1002/pssa.201900306 |
| 열 이력 | T_wafer(t) [K], 시간 t [s], 온도 상승·유지·하강 구간, 위치별 온도 및 오차 | 교정된 열전대 부착 웨이퍼 또는 방사 온도계의 방사율 보정, 계측 시각과 공정 이벤트 동기화. 히터 설정온도와 웨이퍼 실온도를 구분. | https://www.nist.gov/publications/calibration-radiation-thermometers-rapid-thermal-processing-tools-using-si-wafers-thin ; https://www.nist.gov/publications/traceable-temperature-calibrations-radiation-thermometers-rapid-thermal-processing-0 |
| 분위기·막·결함 상태 | Ar/N₂/O₂ 등, 압력 [Pa], 유량 [m³/s], 산화막 두께 [nm], 선행 열처리, 주입·비정질화 상태 | 장비 로그와 전후 막 두께, 재료·결함 상태 기록. 명목 불활성 분위기만으로 평형 판정하지 않는다. | https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://doi.org/10.1063/1.364452 |
| 종료 상태 | C_i(x,t_f), 잔류 선량 Q_i, 접합 또는 임계농도 깊이, 활성농도와 면저항(가능할 때) | SIMS로 화학 프로파일, 별도의 전기적 깊이 계측 및 4-point probe로 면저항. 면저항은 깊이 프로파일 자체의 대체 관측값이 아니다. | https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf ; https://doi.org/10.1063/1.364452 |

온도 계측의 구체적 기준 사례: K. G. Kreider, W. A. Kimes, C. W. Meyer, D. C. Ripple, B. K. Tsai, D. H. Chen, D. P. DeWitt (2003), Eighth International Temperature Symposium, AIP Conference Proceedings. NIST RTP 시험 장치의 650–850 °C에서 표면 온도 표준불확도 1.3 K(k=1)를 보고했다. B. K. Tsai (2005), NIST 공개 연구 발표에서는 방사온도계 교정, 유효 방사율 모델 적용 웨이퍼 온도 불확도 3.5 °C, 박막 열전대 웨이퍼 이용 시 2.1 °C를 보고한다. 이것은 해당 장치의 실험 조건이며 임의 장비의 보증 오차가 아니다. https://www.nist.gov/publications/calibration-radiation-thermometers-rapid-thermal-processing-tools-using-si-wafers-thin ; https://www.nist.gov/publications/traceable-temperature-calibrations-radiation-thermometers-rapid-thermal-processing-0

### 1.2 출력 지표: 물리량과 분모

[정의 및 수학적 유도] 아래에서 N_D^+ 및 N_A^-는 각각 정해진 판정 온도에서 이온화된 도너와 억셉터 농도이며, 이온화·활성화 가정을 명시한다. 완전 이온화 근사에서는 전기적 활성 도너·억셉터 농도로 대체 가능하다. 화학 농도만으로는 이를 보장할 수 없다. 참고: Fahey et al. (1989), https://doi.org/10.1103/RevModPhys.61.289 ; Stolk et al. (1997), https://www.ele.uva.es/~simulacion/StolkJAP97.pdf ; NIST SIMS 기술 자료, https://nvlpubs.nist.gov/nistpubs/jres/093/jresv93n3p390_A1b.pdf

| 지표 | 정의 | 단위 및 분모 |
|---|---|---|
| 잔류 선량 | $Q_i(t)=\int_0^L [C_i(x,t)-C_{i,b}(x)]\,dx$ | atoms/cm², 웨이퍼 해당 면적 1 cm²당 원자 수. 배경을 차감하는 것은 주입 초과량을 계산할 때에만 적용. 배경 포함 여부 명시. |
| 잔류율 | $r_Q=Q_i(t_f)/Q_i(0)$ | 무차원, 분모는 초기 실측 초과 선량. 외부 공급이 있는 경우 일반적인 보존 검사가 아님. 분모 0이면 미정의. |
| 화학적 임계농도 깊이 | $x_{C^*}=\max\{x:C_i(x,t_f)=C^*,\ \text{깊은 쪽 하강 교차}\}$ | cm 또는 nm, $C^*$는 사전에 고정한 atoms/cm³. 검출한계·분석 구간 안의 교차만 유효. |
| 전기적 접합 깊이 | $x_j:\ N_D^+(x_j,t_f)-N_A^-(x_j,t_f)=0$ 이고 순 도핑 부호 변화 | nm. 기준은 반대형 배경 활성 농도. 다중 교차는 목록으로 기록하며 어느 접합을 평가할지 사전 지정. |
| 접합 깊이 변화 | $\Delta x_j=x_j(t_f)-x_j(0)$ 또는 $\Delta x_{C^*}$ | nm. 동일 정의의 전후 값만 빼며, 확산 길이 $\sqrt{2\Theta}$와 다른 지표. |
| 프로파일 폭 | $\bar x=\int xC_{\rm excess}dx/Q$, $\sigma^2=\int (x-\bar x)^2 C_{\rm excess}dx/Q$ | cm, cm². 분모 Q는 해당 프로파일의 초과 선량; 도메인과 검출한계 처리 고정. |

Lee et al. (2008)은 B 및 P의 SIMS 농도 $10^{18}$ atoms/cm³에서 깊이를 정의했다. 이것은 실제 기판 도핑 농도와 동일하다고 확인되지 않는 한 화학 임계농도 지표로 비교해야 한다. 출처: Y. S. Lee, W.-J. Lee, M. H. Lee, S.-K. Rha (2008), Journal of Surface Analysis 14(4), 420–423, §2–3, Fig.2. https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf

[권고] 임계값 교차 없음, 검출한계보다 낮은 교차, 경계 밖 교차, 복수 교차 및 활성농도 미계측은 별도의 상태코드로 반환한다. 접합 없음과 측정 불가능을 숫자 0으로 합치지 않는다. 완전 활성화 가정 없이는 SIMS로부터 직접 전기적 x_j를 산출하지 않는다. 진정한 전기적 접합의 공개 전후 활성농도 수치쌍: not found.

## 2. (b) 지배방정식과 축약 해

수학의 기준 문헌: J. Crank (1975), The Mathematics of Diffusion, 2nd ed., Clarendon Press, Oxford, 제2–3장. 공개 사본: https://staff.bath.ac.uk/ensdasr/PAPERS/Crank-The-Mathematics-of-Diffusion.pdf ; C. F. Gibbon (1970), NBS SP 337, §1.1 식 (1)–(4), https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf . 전자는 해석해의 일반 참고문헌이며 본 조사에서는 후자의 공개 본문 식을 직접 확인했다.

### 2.1 보존식, Arrhenius 계수, 온도 시간 적분

[확립]

$$
J_i=-D_i\frac{\partial C_i}{\partial x},\qquad
\frac{\partial C_i}{\partial t}=-\frac{\partial J_i}{\partial x}
=\frac{\partial}{\partial x}\left(D_i\frac{\partial C_i}{\partial x}\right).
$$

희박·균질·등방성 단결정, 결함 평형, D가 공간과 농도에 무관한 경우:

$$
D_i(T)=D_{0,i}\exp\left(-\frac{E_{a,i}}{k_BT}\right),
\qquad
\Theta_i(t)=\int_0^tD_i(T(s))\,ds.
$$

$$
\frac{\partial C_i}{\partial\Theta_i}=\frac{\partial^2 C_i}{\partial x^2}.
$$

마지막 식은 위의 가정하에서 연쇄법칙으로 직접 유도한 것으로, 시간에 따라 T가 변해도 경계조건이 해당 해에 맞으면 일정온도 식의 Dt를 누적 확산시간 $\Theta$로 정확히 바꿀 수 있다. 단순한 평균 온도의 Arrhenius 값으로 대체하지 않는다.

| 기호 | 의미 | 단위 |
|---|---|---|
| $C_i$ | Si 속 i종 총 원자 농도 또는 배경차감 농도(해의 정의에 따라) | atoms/cm³ |
| $x,t$ | Si 표면 기준 깊이, 실제 물리시간 | cm, s |
| $J_i$ | +x 방향 도펀트 플럭스 | atoms/(cm²·s) |
| $D_i,D_{0,i}$ | 확산계수 및 Arrhenius 전지수 | cm²/s |
| $E_{a,i}$ | 확산 활성화에너지 | eV |
| $k_B$ | 볼츠만 상수 | $8.617333262\times10^{-5}$ eV/K (반올림) |
| $T$ | 절대온도, $T[K]=T[°C]+273.15$ | K |
| $\Theta_i$ | 누적 확산 열 예산 | cm² |
| $\sqrt{2\Theta_i}$ | 무한 매질 Gaussian 분포의 추가 표준편차에 해당하는 길이 척도 | cm |

상수 출처: NIST CODATA 2022, https://physics.nist.gov/cuu/Constants/Value/k.html ; eV 변환 https://pml.nist.gov/cuu/pdf/wallet_2022.pdf . Arrhenius의 계수 측정은 Naganawa et al. (2008), https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf . Fick식은 Gibbon (1970), 위 NBS SP 337 §1.1.

### 2.2 일정 표면 공급 (constant-source, Dirichlet)

[확립된 이상화 해 및 접합 식 유도] 반무한 Si ($x\ge0$), 공급 종의 초기 초과농도 0, $C(0,t)=C_s$ 일정, $C(\infty,t)=0$, $D=D(T)$이면

$$
C(x,t)=C_s\operatorname{erfc}\left(\frac{x}{2\sqrt{\Theta}}\right),
\qquad
\operatorname{erfc}(z)=\frac{2}{\sqrt{\pi}}\int_z^\infty e^{-u^2}du.
$$

$$
Q(t)=\int_0^\infty C(x,t)dx=2C_s\sqrt{\frac{\Theta}{\pi}},
\quad
J_s(t)=\frac{C_sD(T(t))}{\sqrt{\pi\Theta(t)}}\quad(t>0).
$$

여기서 $C_s$는 atoms/cm³, Q는 atoms/cm², $J_s$는 Si로 유입되는 atoms/(cm²·s). 초기 순간의 플럭스 특이점은 이상적인 표면농도 순간 변화의 결과로 장비의 실제 무한 플럭스를 뜻하지 않는다. 표면 농도가 시간에 따라 변하면 이 단일 erfc 식을 매 틱 새 초기조건 없이 적용할 수 없다.

반대형 배경 농도 $N_b$가 일정하고 주입 종이 완전히 활성·이온화되어 있으며 배경은 움직이지 않는 경우, $C^*=N_b$로 놓아

$$
x_j=2\sqrt{\Theta}\operatorname{erfc}^{-1}(N_b/C_s),
\qquad 0<N_b<C_s.
$$

일반 화학 임계깊이는 $N_b$ 대신 $C^*$를 대입한다. $C^*\ge C_s$이면 양의 깊이에 하강 교차가 없다. 동일 종의 균일 초기농도 $C_b$를 포함할 때는 $C=C_b+(C_s-C_b)\operatorname{erfc}(\cdot)$로 바꾸고 교차 인자는 $(C^*-C_b)/(C_s-C_b)$이다.

주의: 공급원이 고체 용해도까지 농도를 유지한다고 자동으로 가정하면 희박 확산 가정과 충돌할 수 있다. $C_s$의 실제 계측 및 농도 의존성 확인이 필요하다. 기준: Gibbon (1970), §1.1, §1.2, https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; Fahey et al. (1989), https://doi.org/10.1103/RevModPhys.61.289 . 일반 공급원의 $C_s(T,\text{분위기, 막})$ 및 표면 전달계수의 보편 수치 범위: not found.

### 2.3 유한량 표면 공급 (limited-source / drive-in, Neumann)

[확립된 이상화 해 및 접합 식 유도] $t=0$에 매우 얇은 Si 표면층에 면적당 선량 Q가 들어가고 이후 공급/손실이 없으며, 반무한 영역에서 $J(0,t)=0$인 경우:

$$
C(x,t)=\frac{Q}{\sqrt{\pi\Theta}}\exp\left(-\frac{x^2}{4\Theta}\right),
\qquad \int_0^\infty C(x,t)dx=Q.
$$

$$
C_{\rm pk}(t)=\frac{Q}{\sqrt{\pi\Theta}},
\qquad
x_{C^*}=2\sqrt{\Theta}\sqrt{\ln\left(\frac{Q}{C^*\sqrt{\pi\Theta}}\right)}.
$$

접합 깊이 해로 사용할 경우 2.2와 동일한 배경·활성화 조건이 필요하다. 양의 깊이에 교차가 있으려면 $0<C^*<C_{\rm pk}$여야 한다. Q는 atoms/cm²; 로그 인자는 무차원이다. 면적이 아니라 면적당 선량을 사용해야 한다. $C_{\rm pk}$가 낮아지면 고정 임계농도에서 깊이가 항상 증가하는 것은 아니다. Gaussian 해에서 임계농도 교차가 사라지는 것도 가능하다(수학적 귀결).

[권고] 유한 공급원이라는 말과 처음부터 Si 안에 모든 도펀트가 존재한다는 가정은 동일하지 않다. 공급원 막 내부 확산이 느리거나 계면 분배가 존재하면 이 해는 사용할 수 없다. 실제 유한 막을 일정농도 erfc에서 Gaussian으로 단순 전환하는 근사는 막내 확산과 고갈을 별도로 확인해야 한다. 출처: Gibbon (1970), 식 (4) 및 유한 두께 공급막의 논의, https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf

### 2.4 실제 이온주입 초기 프로파일: 깊이 방향 Gaussian 또는 실측 배열

[수학적 유도/권고] 깊은 주입 피크가 표면·후면에서 충분히 멀며 총량 보존 조건이면 무한 매질의 Gaussian 모멘트 모델:

$$
C(x,0)=\frac{Q}{\sqrt{2\pi}\sigma_0}
\exp\left[-\frac{(x-R_p)^2}{2\sigma_0^2}\right],
$$

$$
\sigma_f^2=\sigma_0^2+2\Theta,\quad
C(x,t_f)=\frac{Q}{\sqrt{2\pi}\sigma_f}
\exp\left[-\frac{(x-R_p)^2}{2\sigma_f^2}\right],
$$

$$
x_{C^*,\mathrm{deep}}=R_p+\sigma_f\sqrt{2\ln\left(\frac{Q}{\sqrt{2\pi}\sigma_f C^*}\right)}.
$$

$R_p$는 초기 평균 침투 깊이, $\sigma_0$는 초기 폭(둘 다 cm). 정규화는 무한 매질 전체에 대한 것이므로 x=0 근처의 프로파일에 그대로 쓰면 선량 손실 및 경계 오류가 생긴다. $Q/(\sqrt{2\pi}\sigma_f)>C^*$일 때만 마지막 식이 유효하다. 모멘트는 SIMS 배경 제거 후 수치 적분으로 얻는다. 이 식은 선행 손상이 해소된 매립 프로파일의 Gaussian 적합 사례와 연결된다: Haddara et al. (2000), Fig.1, https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf .

실측 초기 배열을 보존할 수 있다면, 공급·손실 없는 반무한 Si에서는 다음 반사 Green 함수가 더 일반적이다. (Fick 방정식의 이미지법 유도; Crank 제3장 및 NBS의 확산 방정식 참조.)

$$
G(z;\Theta)=\frac{1}{\sqrt{4\pi\Theta}}
\exp\left(-\frac{z^2}{4\Theta}\right),
$$

$$
C(x,t)=\int_0^\infty [G(x-\xi;\Theta)+G(x+\xi;\Theta)]C(\xi,0)d\xi.
$$

G의 단위 cm⁻¹, $\xi$의 단위 cm. 이 식은 반사 경계로 $J(0,t)=0$을 만족하며 초기 배열이 Gaussian일 필요가 없다. 반대로 기존 erfc 프로파일에서 공급을 제거하고 drive-in 할 때 초기 erfc를 이 식의 입력으로 넘긴다. 이미 받은 열 예산을 다시 적용하지 않는다. 참고: https://staff.bath.ac.uk/ensdasr/PAPERS/Crank-The-Mathematics-of-Diffusion.pdf ; https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf

### 2.5 경계가 바뀌는 공정: 1차원 보존형 유한체적

[구현 제안, Fick 식의 수치 이산화] 반응, 표면 손실, 지속/중단 공급, 농도 의존 확산으로 확장하려면 1차원 유한체적법을 공통 대체 계산기로 사용한다. 균일 셀 폭 $\Delta x$인 단순 사례:

$$
J_{j+1/2}=-D_{j+1/2}\frac{C_{j+1}-C_j}{\Delta x},
\quad
C_j^{n+1}=C_j^n+\frac{\Delta t}{\Delta x}
(J_{j-1/2}^n-J_{j+1/2}^n).
$$

j는 깊이 셀, n은 물리 시간 단계, 면 플럭스 J 단위는 atoms/(cm²·s)이다. 왼쪽 면 $J_{1/2}=J_s$를 유입 양수로, 오른쪽 면 $J_{M+1/2}$를 유출 양수로 둔다. 예시적인 Robin 경계는 $J_s=h(C_{\rm ext,eq}-C_{\rm surf})$이며 h[cm/s]는 별도 실험으로 구할 전달계수, $C_{\rm ext,eq}$는 Si 쪽과 일치하는 농도 단위로 환산한 외부 평형농도다. 막에서 실제 농도가 다르면 분배계수/막 저장량을 별도로 연결해야 한다. 유한 저장고를 둘 때 면적당 잔량 S는 $dS/dt=-J_s$ (외부 공급 및 외부 손실 없는 경우). 농도 의존성이나 이동계면의 추가 모델은 계수와 경계를 확보한 경우에만 등록한다. Robin h 보편 독립 측정값: not found.

셀을 모두 합하면

$$
Q^{n+1}-Q^n=\Delta t(J_s-J_{\rm rear}).
$$

등간격, 상수 D, 전방 Euler의 내부 셀 갱신은 $r=D\Delta t/\Delta x^2$에 대해 가중치 $(r,1-2r,r)$를 가지므로 $0\le r\le 1/2$에서 비음수 내부 가중치를 갖는다. 경계 셀과 변동 D에서는 해당 경계의 제약도 확인한다. 이 조건은 수학적 유도이며 장비의 물리적 운전범위가 아니다. 큰 제조 틱에서는 해석해 또는 내부 substep/후방 Euler를 쓰고 시간·공간 수렴을 검사한다. Fick 기반: Gibbon (1970), https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; 결함과 도펀트 연립 수치모델의 참고: Fahey et al. (1989), https://doi.org/10.1103/RevModPhys.61.289 .

## 3. (c) 독립 계수와 실험 조건

### 3.1 제안하는 1차 계수 세트: Naganawa et al. (2008)

M. Naganawa, Y. Kawamura, Y. Shimizu, M. Uematsu, K. M. Itoh, H. Ito, M. Nakamura, H. Ishikawa, Y. Ohji (2008), “Accurate Determination of the Intrinsic Diffusivities of Boron, Phosphorus, and Arsenic in Silicon: The Influence of SiO2 Films”, Japanese Journal of Applied Physics 47(8), 6205–6207. DOI https://doi.org/10.1143/JJAP.47.6205 ; 저자 대학 공개 원문 https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf .

원문 §2: 12-inch p형 (100) Si, 약 20 nm 열산화막. B/P/As 주입 에너지와 선량 각각 40 keV, $2.0\times10^{13}$ cm⁻²; 120 keV, $2.1\times10^{13}$ cm⁻²; 180 keV, $1.5\times10^{13}$ cm⁻². 950 °C 30 min 선행 열처리 후 산화막 유지 또는 제거군. 실험 프로그램 800–1050 °C, 0.25–84 h, 99.999% Ar 1.2 L/min. 농도를 열처리 온도의 진성 캐리어 농도 이하로 유지했다. SIMS로 초기 및 최종 농도 분포를 측정하고 초기 분포를 단일 D로 확산시켜 최종과 비교해 계수를 추출했다. 이 계수는 현 시뮬레이터의 목표 x_j에 맞춘 값이 아니라 외부 실험에서 추정한 값이다. 다만 직접 원자 이동률 측정이 아니라 확산 프로파일을 역추정한 실험계수임을 명시한다.

산화막 유지군의 원문 식 (1)–(3):

| 종 | D0 (cm²/s), 논문 보고 불확도/범위 | Ea (eV), 논문 보고 | 출처 |
|---|---:|---:|---|
| B | $(9.07^{+28.9}_{-7.07})\times10^{-2}$ | 3.23 ± 0.15 | Naganawa et al. (2008), p.6206 Eq.1, https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |
| P | $(3.86^{+12.1}_{-2.74})\times10^{-3}$ | 2.88 ± 0.15 | Naganawa et al. (2008), p.6206 Eq.2, https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |
| As | $44.0^{+656}_{-41.4}$ | 4.15 ± 0.30 | Naganawa et al. (2008), p.6207 Eq.3, https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |

공분산, 상세 신뢰수준/표준불확도 여부: not found. 따라서 D0와 Ea의 각 극단을 독립 신뢰구간처럼 조합하지 않는다. 실험 프로그램 범위와 종별 측정 온도점을 구별한다. Fig.2–3에는 B/P의 여러 온도점, Fig.4에는 As 약 900–1050 °C의 측정점이 보인다. 축의 연장선까지 측정한 것으로 간주하지 않는다. As는 초기 보수적 운용 범위를 900–1050 °C로 제한한다(권고, 그림 판독 기반). B/P도 데이터 점 범위 내에서만 보간을 허용하고 최초 검증은 850–1000 °C부터 한다(프로젝트 권고이지 인증 운전범위가 아니다).

중심 계수를 식 2.1에 대입한 재계산값(실측값 자체가 아니며 3자리 반올림):

| 온도 °C | B D, cm²/s | P D, cm²/s | As D, cm²/s |
|---:|---:|---:|---:|
| 850 | 2.91e-16 | 4.61e-16 | not found (As 권고 범위 밖이므로 미사용) |
| 900 | 1.21e-15 | 1.64e-15 | 6.54e-17 |
| 950 | 4.46e-15 | 5.25e-15 | 3.50e-16 |
| 1000 | 1.49e-14 | 1.53e-14 | 1.64e-15 |
| 1050 | 4.52e-14 | 4.14e-14 | 6.86e-15 |

표 전체 출처 및 재계산 근거: https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://pml.nist.gov/cuu/pdf/wallet_2022.pdf . 위 표의 not found는 850 °C에서 독립 측정점을 확인하지 못한 것이며 식에 숫자를 대입할 수 없다는 의미는 아니다.

### 3.2 독립 문헌과 비교: 출처를 섞지 않는다

| 문헌·조건 | 종 | D0 (cm²/s) | Ea (eV) | 측정/보고 범위 |
|---|---|---:|---:|---|
| Haddara, Folmer, Law, Buyuklimanli (2000), Applied Physics Letters 77, 1976–1978; 깊은 주입, 선행 산화 열처리, CZ SIMS | B | 7.87 | 3.75 | 850, 900, 1000 °C 실험, Eq.4 |
| 동일 | P | 1.71e-3 | 2.81 | 동일 실험, 저온 관계식 Eq.3 |
| Christensen, Radamson, Kuznetsov, Svensson (2003), Applied Physics Letters 82, 2254–2256; 고순도 에피 Si | B | 0.06 ± 0.02 | 3.12 ± 0.04 | 810–1050 °C |
| 동일 | P | $(8\pm5)\times10^{-4}$ | 2.74 ± 0.07 | 810–1100 °C |

Haddara 출처(원문 열람): https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf . Christensen 출처: https://doi.org/10.1063/1.1566464 ; 공개 저자 초록 https://www.researchgate.net/publication/224426816_Phosphorus_and_boron_diffusion_in_silicon_under_equilibrium_conditions . 후자는 실험 세부·그림·계수 공분산 원문 전문 not found, 따라서 초록에 명시된 값만 사용한다.

Haddara 논문에서 주입 선량 $4\times10^{13}$ cm⁻², 깊은 주입 평균 깊이 약 0.4 µm, CZ에 대한 결과를 보고한다. FZ 데이터는 신호 이상으로 제외되었고 As/Sb는 이동량 분해능 부족으로 신뢰할 만한 결과를 제시하지 못했다. 선행 1000 °C 건식 O₂ 열처리 시간은 논문 초록에 30 min, 본문에 15 min으로 상충한다. 따라서 선행 열처리를 재현하려면 원자료/저자 확인이 필요하며, 실측 선행처리 후 분포를 모델 입력으로 사용할 때에는 그 프로파일을 초기 상태로 둔다. 출처: 위 Haddara 원문 pp.1976–1978.

중심값의 차이를 보여주는 재계산(단위 cm²/s):

| 종·온도 | Haddara 2000 | Christensen 2003 | Naganawa 2008 산화막 유지 |
|---|---:|---:|---:|
| B 850 °C | 1.17e-16 | 6.00e-16 | 2.91e-16 |
| B 900 °C | 6.11e-16 | 2.37e-15 | 1.21e-15 |
| B 1000 °C | 1.13e-14 | 2.68e-14 | 1.49e-14 |
| P 850 °C | 4.21e-16 | 4.06e-16 | 4.61e-16 |
| P 900 °C | 1.45e-15 | 1.36e-15 | 1.64e-15 |
| P 1000 °C | 1.29e-14 | 1.14e-14 | 1.53e-14 |

재계산 출처: https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://doi.org/10.1063/1.1566464 ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf . 900 °C의 B 중심값은 최솟값과 최댓값 간 약 3.88배 차이(계산값)이다. 이는 통계적 95% 구간이 아니라 연구별 중심 추정값의 산포다. 특히 산화막 없는 에피 실험의 조건을 정확히 알지 못한 상태에서 모든 값의 평균을 평형 상수라고 간주하면 안 된다.

### 3.3 독립 실험의 직접 표 값과 점결함 민감도

A. Ural, P. B. Griffin, J. D. Plummer (1999), “Fractional Contributions of Microscopic Diffusion Mechanisms for Common Dopants and Self-Diffusion in Silicon”, Journal of Applied Physics 85(9), 6440–6446, Table I–II 및 Fig.1. 저자 공개 원문: https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf .

원문의 실험: 피크 농도를 수×10¹⁸ cm⁻³ 정도로 유지한 구조, 각각 1000 °C 5 h 및 1100 °C 1 h, Ar(불활성), O₂(산화), NH₃(질화). SIMS 전후 분포와 램프 효과를 포함한 수치 적합으로 D를 산출했다. 다음은 해당 표에서 옮긴 선택값이다.

| 종 | 1000 °C Ar D (cm²/s) | 1100 °C Ar D (cm²/s) | 1000 °C 산화 D/D_Ar | 1000 °C 질화 D/D_Ar |
|---|---:|---:|---:|---:|
| As | 1.45e-15 | 2.33e-14 | 2.20 | 1.83 |
| B | 1.28e-14 | 1.46e-13 | 4.70 | 0.341 |
| P | 1.32e-14 | 1.38e-13 | 3.84 | 0.350 |
| Sb | 1.28e-15 | 2.21e-14 | 0.266 | 3.78 |

표 출처: 위 Ural et al. (1999) Table I–II, p.6444. 증강/억제율은 분자가 해당 분위기 추출 D, 분모가 같은 종·같은 온도의 Ar 추출 D이다. 실험에 특유한 시공간 평균값으로 모든 RTA에 적용할 상수가 아니다. 저자들은 Table II 비율의 해석에 ±10% 허용오차를 사용했고, 주요 오차 기여를 SIMS crater 깊이 측정으로 설명했다. 이 값은 논문 해석상 허용오차이지 접합 깊이 표준불확도가 아니다.

[확립] 점결함의 역할과 표면 조건 의존성은 실험적으로 지지된다. Ural 등의 일반화된 평형 대비 근사식(원문 Eq.15):

$$
D_A/D_A^{eq}
=f_{AI}C_I/C_I^{eq}+f_{AV}C_V/C_V^{eq}+f_{ACE},
\qquad f_{AI}+f_{AV}+f_{ACE}=1.
$$

A는 도펀트 종, I는 자기격자간 원자, V는 공공, CE는 협동 교환 기여, $f$는 무차원 평형 분율, C_I/C_I^eq와 C_V/C_V^eq도 무차원이다. 관련 도펀트-결함 복합체의 국소 평형 등 원문 가정이 필요하다. 확립된 현상과 구체적인 결함 분율·동역학 모델의 불확실성을 구분한다. 개별 장비의 결함 주입량과 수명 등 독립 계수: not found. 근거: https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf ; https://doi.org/10.1103/RevModPhys.61.289 .

### 3.4 논쟁과 해석

Haddara 등은 선행 열처리 없는 기존 데이터가 TED 영향으로 과대평가될 수 있음을 논의했다. Naganawa 등은 nominally inert Ar에서조차 산화막 제거군에 약 3 nm 산화막이 자라고 사전 약 20 nm 산화막 유지군에서는 두께 변화가 없었던 실험을 통해 OED가 문헌 간 차이의 주요 원인이라고 해석했다. 이것은 해당 실험에서 검증한 설명이며 모든 연구의 차이를 완전히 해결했다고 확대 해석하지 않는다. 출처: https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf

**계수 등록 원칙:** D0/Ea를 쌍으로 버전 관리하고 결정상, 농도조건, 산화막, 분위기, 선행 처리, 측정 온도, 적합법, 불확도 유형, 원문 식·그림, 독립 검증 사용 여부를 함께 저장한다. 조건이 맞는 세트만 자동 선택하고, 둘 이상 남으면 출처별 민감도를 보고한다. 데이터에서 독립적으로 확보하지 못한 표면 전달계수, 활성화율, 결함 계수는 not found 또는 별도 미보정 상태로 남긴다. 이는 구현 권고다.

## 4. 적용 가능 영역과 실패 경계

| 현상 | 단순 D(T) 모델의 적용 여부 및 이유 | 판정/근거 |
|---|---|---|
| 평면 단결정, 낮은 도핑, 선행 결함 제거, 표면 상태 안정 | 1단계 후보. 위 논문의 실제 측정 조건에서 시작 | 확립된 제한적 모델; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |
| 도핑 농도 또는 배경 캐리어가 열처리 온도의 진성 캐리어 농도에 비해 커짐 | Fermi 준위/하전 결함/내부장 영향. D(C,T) 및 결함 수송으로 전환 | 확립된 현상; 종별 보편 최대 농도 not found. https://doi.org/10.1103/RevModPhys.61.289 |
| 주입 직후의 비평형 손상, TED | 점결함 과잉과 시간 의존성, 단일 열 예산으로 분포를 결정할 수 없음 | Stolk et al. (1997), Journal of Applied Physics 81, 6031–6050; https://www.ele.uva.es/~simulacion/StolkJAP97.pdf |
| 활성화, 클러스터, 침전 | 총농도와 활성농도가 다르며 단일 Fick 모델에서 전기적 접합을 예측할 수 없음 | 확립된 제한; https://doi.org/10.1063/1.364452 |
| 산화·질화 중 확산, 산화막 제거·막 손실 | 결함 주입 및 막/Si 계면의 이동·분배, 공급량 변화 | 실측 영향: https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |
| 비정질 Si, 다결정 Si, SiGe 또는 다른 재료 | 단결정 Si 계수를 재사용하지 않음 | S. Mirabella et al. (2008), Physical Review Letters 100, 155901, https://doi.org/10.1103/PhysRevLett.100.155901 ; M. Arienzo, Y. Komem, A. E. Michel (1984), Journal of Applied Physics, https://d3ccyth396mz21.cloudfront.net/publications/diffusion-of-arsenic-in-bilayer-polycrystalline-silicon-films |
| 초박막·SOI·FinFET·마스크 모서리 | 후면 경계, 측면 및 2D/3D 확산이 중요하면 반무한 1D 해 대신 유한영역 또는 전문 솔버 | 모델의 수학적 가정 위반; https://doi.org/10.1103/RevModPhys.61.289 |
| 짧은 spike/laser 처리 및 공간 온도 비균일 | 실제 T(t,x), 물질상, 결함 조건 없으면 등온/평형 계수 전이 금지. 용융 시 고상 모델 적용 금지 | 모델 경계에서 도출한 권고; https://www.nist.gov/publications/determining-wafer-temperature-spectral-radiance-temperature-nist-rtp-test-bed ; https://doi.org/10.1103/RevModPhys.61.289 |

Stolk et al. (1997)의 예에서는 800 °C 35 min의 주입 B 프로파일 꼬리가 약 700 Å 이동하고, 논문이 제시한 평형 확산 길이는 약 25 Å였다. 논문은 결함 및 비활성 B 피크도 논의한다. 이는 단순 평형 모델의 반례이지 700/25를 모든 B 실험의 증강계수로 사용할 근거가 아니다. 출처: https://www.ele.uva.es/~simulacion/StolkJAP97.pdf , Fig.1 및 서론.

실무적인 적용 게이트(본 보고서의 설계 제안):

1. 계수 출처의 온도·재료 조건을 벗어나는 구간은 외삽 플래그를 세운다. 가열·냉각의 저온 구간이 범위 밖이면 열 예산 기여의 상한 또는 별도 근거를 확보한다. 단지 낮은 온도라는 이유로 0을 넣고 정확한 결과라고 보고하지 않는다.
2. $C_{\rm peak}$와 배경 농도가 $n_i(T)$에 비해 충분히 낮은지 확인한다. $n_i$는 해당 물질·온도의 진성 캐리어 농도, 단위 cm⁻³. 이 보고서에서는 특정 상수비를 보편 경계로 정하지 않는다. 별도 검증된 고온 $n_i(T)$ 데이터 세트 및 허용 농도비: not found.
3. 선행 주입 손상이 확인되지 않았거나 산화막의 성장·도펀트 손실이 발생하면 평형 단순 모델의 적용 판정을 보류한다.
4. 유효 계산 깊이 L을 늘렸을 때 접합과 선량이 사전 수치 허용오차 내에서 수렴하도록 한다. 무한 반공간 꼬리 허용오차는 계산 예산·정확도 목표로 정하며 실험적 장비 수치로 오인하지 않는다.
5. 위반 시 플래그와 원인을 제공하고 추가 모형 또는 전문 TCAD로 연결한다. 보편적인 최대 RTA ramp rate, TED가 끝나는 보편 시간, 모든 재료의 활성화율: not found.

## 5. (d) 공개 전후 실측 데이터와 계측 불확도

### 5.1 데이터 목록(공개 위치와 독립성)

아래 자료는 공개 그림/표를 이용한 검증 후보이다. 각 실험의 계수와 관측값을 같은 데이터로 맞추고 검증이라고 부르면 안 된다. 표의 공개 위치는 페이지 번호와 그림 번호로 명시한다.

| ID | 원문, 전후 프로파일 위치 | 측정 조건 | 불확도 및 원시 자료 |
|---|---|---|---|
| DS1 | Naganawa et al. (2008), JJAP 47, 6205–6207. p.6206 Fig.1 (PDF 2쪽): B 초기(950 °C 30 min 선행 열처리 이후), 900 °C 12 h 산화막 유지/제거 두 후속 곡선. Fig.2–4는 D. https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf | B 40 keV, $2.0\times10^{13}$ cm⁻², Ar, O₂⁺ 5.5 keV SIMS. 산화막 유지 후속 곡선의 깊이축은 저자가 −20 nm 보정. 그림에서 이 보정을 중복 적용하지 않음. | 점별 농도/깊이 불확도, 온도 램프 실측 로그, 원시 CSV: not found. Arrhenius 계수 오차는 위 3.1 참조. 이 그림을 Naganawa 계수의 독립 검증으로 사용 금지. |
| DS2 | Ural, Griffin, Plummer (1999), JAP 85, 6440–6446, p.6443 Fig.1(a)–(e): as-grown 및 1000 °C 5 h Ar/O₂/NH₃. Table I–II p.6444에 계수 표. https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf | As/P/Sb CAMECA-3f, Cs⁺ 14.5 keV; B CAMECA-4f, O₂⁺ 8 keV. 실제 SIMS 실선과 모사 심벌을 구분해야 함. | 계수 비율 해석의 ±10% 허용오차(원문), 주요 영향 crater 깊이 측정. 농도·깊이별 교정 불확도, 전체 초기 및 최종 배열, 원시 ramp: not found. |
| DS3 | Haddara, Folmer, Law, Buyuklimanli (2000), APL 77, 1976–1978, p.1977 Fig.1: P 선행 열처리 후 및 850 °C 5일 후, Gaussian 적합도 표시. Fig.2–3 D 비교. https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf | CZ Si, 깊은 주입, 선량 $4\times10^{13}$ cm⁻². 선행 열처리 시간의 초록/본문 불일치. | D 그림 오차막대는 저자의 SIMS 깊이/농도 오류를 전파한 worst-case 추정. 실제 프로파일 점별 불확도 수치 및 원시 배열: not found. |
| DS4 | Lee, Lee, Lee, Rha (2008), Journal of Surface Analysis 14(4), 420–423, p.421 Fig.1(a,b) B/P 전후 농도(1 keV), Fig.2(a,b) 임계깊이와 증가량, p.422 Fig.3 잔류량 및 Fig.4 면저항. https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf | n형 또는 p형 Si(100), 주입 0.5/1/2 keV, $10^{15}$ atoms/cm², 950/1000/1050 °C 10 s, N₂ 760 Torr. KBSI CAMECA IMS-6f, O₂⁺ 2 keV, raster 250×250 µm², Tencor P-2. | 깊이축 정확도 ±5%, 정밀도 2%(§2); B는 KRISS CRM 03-04-300, P는 CEA 표준을 이용. 농도축 점별 불확도 및 전체 온도 이력/원시 CSV: not found. 고농도 주입 직후 사례로 적용범위 반례에 적합. |
| DS5 | Stolk et al. (1997), Journal of Applied Physics 81, 6031–6050, Fig.1 및 본문: 초기 B와 800 °C 35 min 후 TED, TEM/marker 실험. https://www.ele.uva.es/~simulacion/StolkJAP97.pdf | 주입 결함 비평형 사례. 평형 모델만으로 TED를 설명할 수 없음을 점검. | 개별 점의 오차 및 원시 배열 not found. |

DS1·DS4는 공개 PDF 페이지 이미지를 실제 확인했다. DS2·DS3·DS5는 원문 텍스트와 그림 캡션을 열람했으나 페이지 이미지 재조회 일부 실패로 곡선을 숫자로 디지타이즈하지 않았다. DS1 Fig.1의 초기 곡선은 연속적인 실측 분포로 볼 수 있지만 900 °C 12 h 후 결과를 같은 논문의 계수에 맞춰 검증하는 것은 순환이다. DS4에서는 1 keV B 및 P의 여러 온도별 후속 곡선을 한 그림에서 비교할 수 있다. 예를 들어 Fig.2(a)의 1 keV B 점은 as-implanted 약 40 nm, 1050 °C 후 약 150 nm로 그림에서 읽히는 근사치이다(원시 측정값 아님; 정량 채점에는 다시 디지타이즈 필요). 깊이 정의가 $10^{18}$ atoms/cm³임을 반드시 유지한다. 출처: DS1 및 DS4 원문 위 URL.

추가 접합 계측 비교 문헌: “Controlled Doping Methods for Radial p/n Junctions in Silicon” (Advanced Energy Materials, 2015, DOI https://doi.org/10.1002/aenm.201401745 ; 공개 검색 추출 https://advanced.onlinelibrary.wiley.com/doi/10.1002/aenm.201401745 ), Fig.4와 Table 1. 검색에서 SIMS와 staining의 접합 깊이 비교 및 기판 농도를 저항률에서 추정한 한계를 확인했다. 원문 직접 접속 제한으로 저자 전원·원시 프로파일·오차 산정 전문은 이번 조사에서 not found. 주 검증 데이터로는 채택하지 않는다.

### 5.2 표준 계측법 및 기준물질

| 표준/문헌 | 공개 확인 범위 및 용도 | URL |
|---|---|---|
| ISO 17560:2014 | Si 내 B SIMS 깊이 프로파일, $10^{16}$–$10^{20}$ atoms/cm³, crater 깊이 ≥50 nm. stylus 또는 optical interferometry 깊이 교정. 농도와 깊이 교정 모두 필요. | https://www.iso.org/standard/65114.html |
| ISO 14237:2010 | 균일 도핑 Si B 원자농도, $10^{16}$–$10^{20}$ atoms/cm³; 인증 주입 기준물질 사용. | https://www.iso.org/standard/44882.html |
| ISO 23812:2009 | Si의 50 nm 미만 얕은 영역 깊이축 교정, 다중 delta layer 기준물질; sputter 속도 비정상 표면 천이 영역 제외. | https://www.iso.org/standard/41867.html |
| ISO 20341:2003 | 다중 delta layer로 SIMS 깊이 분해능 평가(선단/후단 감쇠 길이, Gaussian broadening); 표면 천이의 비정상 상태 제외. | https://www.iso.org/standard/34162.html |
| NIST SRM 2137 인증서 (2010-08-05 판) | ¹⁰B 잔류 선량 인증, SIMS 농도 응답 교정용. 깊이별 SIMS 프로파일은 비인증 정보. | https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf |
| D. S. Simons, R. G. Downing, G. P. Lamaze, R. M. Lindstrom, R. R. Greenberg, R. L. Paul, S. Schiller, W. F. Guthrie (2007), Journal of Vacuum Science & Technology, DOI 10.1116/1.2759937 | B, P, As 주입 기준물질의 인증 선량과 실험실 간 비교. | https://www.nist.gov/publications/development-certified-reference-materials-ion-implanted-dopants-silicon-calibration-0 ; https://doi.org/10.1116/1.2759937 |

NIST의 보고 인증값: 2137(¹⁰B) $(1.018\pm0.035)\times10^{15}$ atoms/cm²; 2134(⁷⁵As) $(7.330\pm0.028)\times10^{14}$ atoms/cm²; 2133(³¹P) $(9.58\pm0.16)\times10^{14}$ atoms/cm². 2137의 약 3.44% 상대 인증 선량 불확도(0.035/1.018)는 95% coverage 및 95% confidence tolerance interval이며 개별 프로파일 점의 1σ나 깊이축 오차가 아니다. As/P의 정확한 인증서별 구간 해석은 위 연구 요약만으로 일괄 단정하지 않는다. 2137 인증서의 ¹⁰B와 공정 ¹¹B 계측의 동위원소 감도 전환도 확인해야 한다. 출처: https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf ; https://www.nist.gov/publications/development-certified-reference-materials-ion-implanted-dopants-silicon-calibration-0 .

ISO 17560의 적용 농도 범위는 측정 표준의 범위이며 확산 방정식의 희박농도 범위가 아니다. 반대로 50 nm 미만이면 SIMS 전부가 불가능하다는 뜻도 아니다. ISO 23812 및 ISO 20341의 적용 범위를 보고 분해능과 교정 여부를 따로 판정한다. 출처: 위 ISO 공식 공개 범위.

### 5.3 계측 불확도 처리와 데이터 추출 절차

[관행/권고] SIMS 깊이축은 crater 깊이를 측정하여 sputter 시간에서 깊이로 환산한다. 단일 평균 sputter 속도 가정은 표면·막 경계에서 특히 검토해야 한다. 농도축은 표준 시편 및 상대 감도계수로 교정한다. 매우 얇은 프로파일의 경우 계측 응답에 의한 broadening을 고려한다. 출처: ISO 17560, https://www.iso.org/standard/65114.html ; ISO 20341, https://www.iso.org/standard/34162.html ; “SIMS depth profile correction for the study of the first step of the diffusion of boron in silicon”, Nuclear Instruments and Methods in Physics Research B 142 (1998), 361–376, https://doi.org/10.1016/S0168-583X(98)00238-9 . 해당 논문은 공개 초록과 소개에서 계측 convolution에 의한 프로파일 왜곡을 다루며, 전문과 저자 정보는 이번 조사에서 완전 확인하지 못했다.

실측이 $C_{\rm meas}=K_{\rm SIMS}*C_{\rm true}+\epsilon$로 근사 가능할 때 예측 프로파일에도 동일 계측 응답을 적용한 뒤 비교하거나, 검증된 역보정을 사용한다. $K_{\rm SIMS}$는 정규화된 깊이 응답 함수(cm⁻¹), 별표는 convolution, $\epsilon$은 계측 오차(atoms/cm³)다. 응답 커널 계수가 없는 자료는 원시 농도 형상을 임의로 선명화하지 않는다. 특정 DS의 보정 커널: not found.

임계농도 깊이의 불확도에 관한 1차 근사(본 보고서의 수학적 유도, JCGM GUM의 전파법 적용):

$$
u_{x^*}^2\simeq u_{\rm depth}^2+
\frac{u_{\log_{10} C}^2+u_{\log_{10} C^*}^2}
{\left[d\log_{10} C/dx\right]_{x^*}^2}
+u_{\rm digit}^2,
$$

여기서 x는 nm로 통일, $u_{\rm depth},u_{\rm digit}$은 nm, 농도 로그 오차는 decade, 분모 기울기는 decade/nm이다. 항들이 독립이고 국소 기울기가 충분히 크다는 가정이며 실제 상관관계가 있으면 공분산항을 포함한다. 깊이 교정 오류와 농도 오류가 중복 포함되지 않도록 한다. 공식 근거: JCGM 100:2008, Evaluation of measurement data — Guide to the expression of uncertainty in measurement, §5.1–5.2, https://doi.org/10.59161/JCGM100-2008E ; 공개 전문 https://www.bipm.org/documents/20126/2071204/JCGM1002008E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6 .

원시자료 대신 그림을 쓸 때의 사전 규약:

- 출처 DOI, URL, 페이지, 그림 패널, 곡선 구분, 원본 파일 해시, 축 단위와 log/linear 여부를 저장한다.
- 초기/최종 곡선은 분리 저장하고 선행처리 후 초기인지 as-implanted인지 명시한다. Ural 논문의 simulation symbol을 실측으로 추출하지 않는다.
- 두 작업자가 축을 독립 보정하고 그림 선 두께와 판독자 차이를 u_digit에 반영한다. 원시 숫자 배열을 얻지 못한 경우 digitized 데이터임을 표시한다.
- 검출한계 아래를 0으로 채우거나 임계농도 교차를 보이지 않는 구간까지 외삽하지 않는다. 깊이 단위 변환: 1 Å=0.1 nm, 1 µm=1000 nm, 1 cm=10⁷ nm.
- 반복 측정·표준물질·온도 이력·측정 응답·공정 배경이 빠지면 해당 불확도를 not found로 표시하고 실제 정확도 합격을 보류한다.

## 6. (e) 홀드아웃 검증 계약: 실제 재현 후보와 합격 기준

### 6.1 주 검증 후보 H1 — 독립 논문 교차 검증, B 900 °C

선정 이유: DS1의 산화막 유지 실험은 사전 손상 제거 및 표면 산화 영향 제한을 의도했고, 초기/최종 SIMS 그림이 공개되어 있다. 다만 같은 DS1에서 산출한 D는 이 검증에 사용할 수 없다. **H1에서는 Haddara (2000)의 B 계수를 독립 공급원으로 고정한다.** DS1은 이 교차검증을 위한 평가 자료로만 취급한다. 제품에서 Naganawa 계수를 채택한다면 H1을 그 계수의 독립 검증으로 재활용하지 않고 별도 H2를 운영한다. 근거: https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf .

| 항목 | 사전에 고정하는 내용 |
|---|---|
| case_id | S110-H1-NAGANAWA-B-CAPPED-900C |
| 입력 시편 | B 40 keV, $2.0\times10^{13}$ cm⁻², Si(100), 약 20 nm SiO₂ 유지, Ar. 출처 DS1 §2. |
| 시작 상태 | DS1 Fig.1의 initial SIMS 실측 곡선을 디지타이즈. 950 °C 30 min 선행처리는 이미 포함돼 있으므로 재적용 금지. 깊이 좌표는 Si 기준. 명목 주입 선량을 실측 초기 적분값에 강제로 맞추지 않음. |
| 열 이력 | 실험 공개 유지부 900 °C=1173.15 K, 12 h=43200 s. 분위기 99.999% Ar 1.2 L/min. 원시 상승·하강 온도 로그 not found. 실제 이력을 확보할 때까지 명목 직사각형 열 이력으로만 탐색 계산 가능. |
| 경계 | 일차 후보 $J(0,t)=0$, 먼 쪽 반사/반무한 경계. 산화막 안정이 곧 도펀트 플럭스 0을 의미하지 않으므로 전후 Si 잔류 선량과 막 교환량을 확인. 손실 자료 not found이면 경계 가정 표시. |
| 모델 | 2.4의 반사 Green 함수 또는 보존형 1D. 독립 D0=7.87 cm²/s, Ea=3.75 eV(Haddara 2000, Eq.4). 계수 변경 금지. |
| 목표 관측값 | B 깊은 쪽 하강 교차 $x_{10^{17}}$ [nm]를 주지표로, $x_{10^{16}}$ [nm]를 계측 범위가 허용할 때 보조지표로 사용. 임계농도 선택은 본 보고서의 사전 설계이며 실제 p-n 접합이라고 표기하지 않는다. |
| 평가 자료 | DS1 Fig.1 dashed(산화막 유지) 곡선. 저자가 막 두께를 이미 −20 nm 이동한 축을 그대로 사용. 무막 dotted 곡선은 OED challenge로 분리. |
| 수치 지표 | 서명 깊이 오차, 절대 깊이 오차, 선량 오차, 동일 깊이격자의 log-RMSE, 후면/도메인 및 시간격자 수렴. |
| 정보 격리 | 모형 담당자는 initial과 입력 조건만 받고 독립 평가 담당자는 최종 곡선을 보관한다. 계수 파일, 입력, 허용오차, 예측 배열 해시를 고정한 후 공개. 본 보고서 작성자는 공개 그림 자체를 이미 열람했으므로 현재 보고서는 엄밀한 블라인드 검증 결과가 아니라 이후 실행을 위한 계약 제안이다. |

명목 유지부에서 독립 Haddara 계수로 계산되는 값(본 조사에서 계산한 값, 실측 아님):

$$
D_B(1173.15\ {\rm K})=6.1124\times10^{-16}\ {\rm cm^2/s},
$$
$$
\Theta_{\rm dwell}=43200D_B=2.6406\times10^{-11}\ {\rm cm^2},
\quad
\sqrt{2\Theta_{\rm dwell}}=72.67\ {\rm nm}.
$$

이 길이는 접합 깊이 증가량이 아니다. 실제 예측 $x_{10^{17}}$는 초기 배열과 위 커널을 이용하여 계산해야 한다. 동일 계수로 램프까지 적분한 실제 값은 온도 이력 미확보로 not found. 초기 배열 숫자 추출, 최종 점별 계측 불확도 및 실제 held-out 점수: not found. 지금 확인된 것은 명목 열 예산에 대한 산술 결과뿐이다. 계산 출처: https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://pml.nist.gov/cuu/pdf/wallet_2022.pdf .

### 6.2 H2, H3 — 별도 독립 검증과 범위 외 시험

| 사례 | 입력 | 평가 | 제한과 판정 |
|---|---|---|---|
| H2: Ural DS2 B 1000 °C, Ar 5 h | as-grown B 농도 실선, 18000 s 유지, 온도 램프와 경계 확보. Naganawa 2008 B 계수를 고정한다. | Fig.1(b)의 Ar 실측 실선, $x_{10^{17}}$ nm, 선량 및 log-RMSE. Ural의 해당 D는 평가 자료로만 보관. | 초기 표면 부근 그림이 잘리지 않았는지 확인. 결측 경계 및 원시 온도 이력 not found. 독립 validation pending. https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |
| H3: Lee DS4 B 1 keV, 1000 °C 10 s | Fig.1(a) as-implant 초기, 고선량 $10^{15}$ cm⁻², N₂ RTA | Fig.2(a) 및 Fig.1에서 $x_{10^{18}}$ nm; 표면 손실과 면저항도 관찰 | 평형 희박 모델의 범위 밖이라고 분류하는 것이 주목적. 무리하게 D를 맞추어 범위 안의 검증으로 바꾸지 않는다. https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf |
| H4: 실제 전기적 p-n 접합 검증 | 반대형 배경 활성 농도 프로파일, 양쪽 도펀트의 활성 상태, 실제 열 이력 | net-active doping의 부호 변화 깊이 nm, 별도 전기적 프로파일과 비교 | 동시 충족하는 공개 원시 데이터 not found. 신규 대응 시편 시험 제안. |

### 6.3 오차 정의 및 불확도

ASME V&V 20-2009 (R2021)은 특정 검증 변수와 특정 검증점의 모사-실험 비교에 불확도를 결합하는 접근을 제시한다. 이 표준은 CFD/열전달용으로 여기서는 일반 검증 원칙을 차용한 것이며 반도체 공정 인증 규격으로 주장하지 않는다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 측정불확도 전파 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E .

| 지표 | 식 | 단위·분모 |
|---|---|---|
| 깊이 서명 오차 | $e_x=x_{\rm pred}-x_{\rm obs}$ | nm; 양수는 과대, 음수는 과소 |
| 깊이 절대오차 | $|e_x|$ | nm |
| 깊이 상대오차 | $100 e_x/x_{\rm obs}$ | %; 분모는 관측 깊이, 0 또는 검출 불가이면 미정의 |
| 다수 독립 시편 RMSE | $\sqrt{\sum_{k=1}^{m} e_{x,k}^2/m}$ | nm; m은 평가 가능한 독립 검증 시편/케이스 수, 프로파일 점 수와 다름 |
| 농도 형상 RMSE | $\sqrt{\sum_{j=1}^{N}[\log_{10}(C_{p,j}/C_{o,j})]^2/N}$ | decade; N은 사전 고정한 격자 내 양쪽 유효 측정점 수, 결측 제외 규칙 고정 |
| 선량 상대오차 | $100(Q_p-Q_o)/Q_o$ | %; 분모는 관측된 초과 선량, 동일 측정 구간 |
| 수치 선량 잔차 | $Q_f-Q_0-\int_0^{t_f}(J_s-J_{\rm rear})dt$ | atoms/cm²; 물리적 공급/손실까지 반영한 보존 오류 |

예측과 관측이 독립이고 상관이 무시 가능한 경우 검증 표준불확도는

$$
u_{\rm val}=\sqrt{u_{\rm exp}^2+u_{\rm input}^2+u_{\rm num}^2},
\qquad U_{\rm val}=k_{\rm cov}\,u_{\rm val}.
$$

각 항 단위 nm; u_exp는 계측·그림 판독, u_input은 초기 농도·온도·계수 및 경계의 불확도 전파, u_num은 공간/시간/교차 계산의 수치불확도. 입력과 실험의 공통 깊이 교정 등 상관이 존재하면 공분산을 포함한 차이의 불확도를 계산한다. $k_{\rm cov}$는 커버리지 계수이며 2는 충분한 분포 근거와 자유도에서 사용하는 계획값일 뿐 자동으로 정확히 95%를 보장하지 않는다. 모델 형태 오차를 관측 결과에 맞춰 u_val에 추가하여 판정을 완화하지 않는다.

Arrhenius 열 입력 민감도는

$$
\frac{\partial\ln D}{\partial T}=\frac{E_a}{k_BT^2}.
$$

예: Naganawa B 중심값, 900 °C에서 약 0.0272 K⁻¹(재계산), 작은 온도 오차 1 K는 D에 약 2.7%의 1차 상대 변화를 준다. 고정 dwell 시간 및 일정농도 경계에서 $x\propto\sqrt{\Theta}$이면 깊이 상대 민감도는 그 절반이다. 유한량 및 임의 프로파일 교차에서는 그 단순 절반 규칙을 사용할 수 없다. 출처 계수: https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; 미분은 본 보고서 유도. 실제 온도 불확도는 해당 실험에서 직접 확보한다(NIST 다른 장치의 1.3 K를 그대로 쓰지 않는다).

### 6.4 결과를 보기 전에 허용오차를 정하는 방법

[본 프로젝트 제안] 검증 계약은 공정 의사결정이 요구하는 깊이 오차 상한 $\tau_{\rm app}$ [nm]에서 시작한다. 예를 들어 이후 공정의 품질 판정 경계에서 필요한 최소 분해능, 레시피 후보 간 구분해야 할 최소 깊이 차이, 제품 설계 여유를 근거로 선정한다. 허용오차는 측정 결과에 맞춰 넓히지 않는다. 실제 제품의 요구 허용치: not found.

사전 예시(정량 근거가 아니라 구현 계약 예시): $\tau_{\rm app}=20$ nm인 사용 목적을 가정한다. 수치 수렴 예산 $\tau_{\rm num}=2$ nm를 배정하고(허용오차의 10%라는 제안), 독립 검증점에서 보수적인 guard-band 규칙으로

$$
|e_x|+U_{\rm val}\le\tau_{\rm app}
$$

이면 pass, $|e_x|-U_{\rm val}>\tau_{\rm app}$이면 fail, 그 외에는 inconclusive. 수치 수렴 실패 또는 필요한 오차 항 미확보도 inconclusive/insufficient evidence로 기록한다. 예를 들어 Lee 논문 ±5% 깊이축 accuracy는 100 nm에서 ±5 nm에 해당하지만(단순 산술), 이를 곧바로 1σ라고 쓰거나 H1에 옮겨 쓰지 않는다. 선량·프로파일 형상의 허용오차 역시 각 사용 목적에서 정하고 주지표만 맞았다는 이유로 통과시키지 않는다. $\tau_{\rm app}=20$ nm 자체가 산업표준이라는 근거는 not found. 실제 판정 전에 요구치와 coverage를 확정해야 한다. 절차 근거(차용): https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://doi.org/10.59161/JCGM100-2008E ; Lee 장비 데이터: https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf .

판정 단계는 다음처럼 분리한다.

1. 해석해로 코드 검증(정답이 수학적으로 주어짐).
2. 독립 논문 계수 고정. 계수 획득에 사용된 원자료를 검증 자료로 쓰지 않음.
3. hold-out 입력 초기화·코드 버전·계수 버전·오차 계약을 봉인.
4. 측정 후속곡선 공개 전 계산·예측 해시 저장.
5. 독립 평가자가 사전 정의 교차와 오차를 계산, 유효 영역과 계측 불확도에 따라 pass/fail/inconclusive 판정.
6. 실패 후 개선한 모형은 같은 자료에 대해서는 보정된 결과로만 표시하고 새로운 hold-out 확보.

## 7. 이산시간 엔진 적용 명세

이 절은 위 방정식을 엔진에 옮기는 본 보고서의 구현 제안이며 외부 연구의 성능 실측이 아니다. 물리 참조는 Gibbon (1970), https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; Naganawa et al. (2008), https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf .

### 7.1 상태와 업데이트

| 인터페이스 | 필드 |
|---|---|
| material | material_id, crystal_phase, species, depth_origin, depth_grid_cm, total_concentration_cm3[], active_concentration_cm3[] 또는 null, background, oxide/cap, damage_state |
| thermal boundary | wafer_temperature_K(t), physical_time_s, atmosphere, thermal_history_source, temperature_uncertainty |
| source boundary | mode=constant_concentration / closed / finite_reservoir / prescribed_flux / coupled_interface; 공급 상태, 단위, 적용 근거 |
| coefficient | source_id, D0_cm2_s, Ea_eV, valid_temperature, concentration_regime, ambient, cap, uncertainties, covariance_or_null |
| runtime state | simulation_time_s, accumulated_theta_cm2 per species, current profile, remaining source dose, boundary mode, integrator state, last update time |
| output | depth_threshold_nm, chemical_or_electrical, junction_depth_nm_or_null, retained_dose_cm2, net_active_profile_or_null, evidence_id, validity_flags, uncertainty, numerical_error, status |

한 외부 틱의 물리시간 길이가 $\Delta t_n$일 때

$$
\Theta_i^{n+1}=\Theta_i^n+\int_{t_n}^{t_{n+1}}D_i(T(s))\,ds.
$$

온도를 틱 내 일정하다고 근사하면 $\Delta\Theta=D(T_n)\Delta t_n$, 선형 변화라면 온도 이력을 보간한 뒤 D를 적분한다. 끝점 사다리꼴/중점/적응 적분 중 하나를 선택하고 수렴을 확인한다. 해석해는 안정한 경계에서 누적 $\Theta$로 재평가하고, 경계가 변경되면 현재 프로파일을 다음 구간의 초기조건으로 넘긴다. 유한체적은 내부 시간격자와 이벤트 분할을 이용한다. 재료 상태를 복원하면 동일 온도/경계 이력에서 동일 결과가 나오는지 검사한다.

[권고] 공장 이벤트의 틱과 물리 솔버의 시간격자는 분리한다. 공정이 틱보다 짧을 때도 시작·종료 시각의 실제 초를 사용한다. 특히 DS4의 명목 10 s RTA(위 Lee 원문)처럼 짧은 물리 구간을 한 거친 틱으로 반올림하면 안 된다. 이산시간 제조 엔진의 실행 속도·메모리 사용량은 현재 실제 측정하지 않았으므로 not found.

### 7.2 검증 가능한 수학적 단위시험(합성 사례)

아래 수치는 실험값이 아닌 의도적으로 구성한 코드 검증 입력이다. Fick 해와 보존식의 직접 유도 결과를 검사한다.

| 시험 | 입력 및 기대값 |
|---|---|
| constant-source 정확해 | D=1e-14 cm²/s, t=3600 s(합성), $\Theta=3.6\times10^{-11}$ cm², $C^*=C_s\operatorname{erfc}(1)$. 기대 깊이 $2\sqrt{\Theta}=120$ nm. |
| limited-source 정확해 | 동일 $\Theta$, $C^*=[Q/\sqrt{\pi\Theta}]\exp(-1)$. 기대 깊이 120 nm, 적분 선량 Q 불변. |
| 비등온 적분 | 두 상수온도 구간의 $D_1t_1+D_2t_2$와 시간 적분 결과 일치; 동일 폐쇄/상수 경계에서 구간 순서를 바꿔도 최종 분포 일치해야 함. |
| Gaussian 폭 | $\sigma_f^2-\sigma_0^2=2\Theta$, 중심 Rp 일정(무한 매질 한정). |
| 경계 전환 | constant-source 뒤 closed로 변경, 전환시 농도 연속 및 이후 선량 보존. |
| 보존과 복원 | $Q_f-Q_0=\int(J_s-J_{\rm rear})dt$, 중간 상태 저장/복원 결과와 일괄 실행 결과 일치(수치오차 계약 이내). |
| 부적합 분류 | 비정질, 결함 비평형, 표면 공급 정보 없음, 열이력 없음, 임계교차 없음 등을 각각 별도 코드 반환. |

수학적 시험은 코드가 방정식을 제대로 푸는지 검증한다. 실제 장비를 잘 재현하는지 확인하는 것은 6절의 별도 실측 검증이다. 물리 근거: https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; 검증 원칙: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

## 8. 채택 단계와 남은 증거 공백

**채택 상태 권고:** analytical model = adopt for code verification; independent coefficient registry = adopt conditionally; experimental process accuracy = pending; direct high-dose activation prediction = unsupported by this model.

| 증거 항목 | 확보 상태 |
|---|---|
| 지배식과 해석해, 단위 | 확보: NBS §1.1 식 (1)–(4), 본 보고서 유도 |
| B/P/As 외부 평형 계수, 조건 | 확보: Naganawa 2008 식 (1)–(3), Ural 1999 표, Haddara 2000 B/P 식; Christensen 초록 |
| 모든 계수의 공분산과 신뢰수준 | not found |
| 실제 공급원 농도 및 flux/계면 전달계수의 보편 수치 | not found |
| 공개 전후 농도 프로파일 그림 | 확보: DS1–DS5 |
| 동일 실험의 원시 CSV와 실측 전체 온도·시간·불확도 | not found |
| 개별 DS의 모든 점에 대한 농도·깊이 교정 불확도 | not found; DS4의 깊이축 accuracy/precision 확인 |
| 전기적 활성농도 전후 배열과 정확한 반대형 배경, 열 이력 동시 제공 | not found |
| H1/H2 실제 맹검 실행·합격 결과 | not found. 계약과 명목 열예산 계산만 제시 |
| 목표 제품 허용오차와 실측 실행시간 | not found |
| 확산 일반식이 아닌 특정 모든 레시피의 보증 운영창 | not found |

이 보고서에서 임의로 정한 것은 1D 희박 모델의 초기 채택 범위, 홀드아웃의 화학 임계농도 $10^{17}$ cm⁻³, 사전 예시 허용오차 20 nm 및 수치오차 예산 2 nm 등이다. 이 값들은 문헌 실측/보증이 아니며 실제 용도와 계측 능력으로 대체해야 한다. 계수·프로파일을 같은 실험에서 추출한 경우 독립성에 실패하므로 별도 자료로 비교한다. 수치 정확도와 물리적 유효성을 각각 판정하며 현재 제품 엔진의 실측 정확도 향상을 선언하지 않는다.

## 9. 권고–근거 URL 대응표 (최종)

| ID | 권고 | 근거 구분 | 출처 URL (원문/공식) |
|---|---|---|---|
| R01 | 공정 입력을 초기 깊이 프로파일·표면 공급·실제 온도 이력으로 정의 | 물리 법칙/실험/온도계측 | https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://www.nist.gov/publications/calibration-radiation-thermometers-rapid-thermal-processing-tools-using-si-wafers-thin |
| R02 | Fick 1D + Arrhenius 열 예산을 핵심으로 사용 | 확립된 식, 온도적분은 수학적 유도 | https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |
| R03 | 지속 공급 erfc / 초기 유한 선량 Gaussian / 임의 초기 프로파일 확산을 분리 | 확립된 해와 경계 가정 | https://staff.bath.ac.uk/ensdasr/PAPERS/Crank-The-Mathematics-of-Diffusion.pdf ; https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf |
| R04 | B/P/As 계수에 실험 조건과 버전 부착; Naganawa 산화막 유지군 우선 후보 | 독립 실험, 문헌 간 차이 | https://doi.org/10.1143/JJAP.47.6205 ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://doi.org/10.1063/1.1566464 |
| R05 | OED/TED·농도·점결함·클러스터를 적용범위 게이트로 사용 | 실험 및 권위 있는 리뷰 | https://doi.org/10.1103/RevModPhys.61.289 ; https://doi.org/10.1063/1.364452 ; https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf |
| R06 | 화학 임계깊이와 실제 전기적 접합을 분리하고 활성농도 미확인 시 보류 | 실측의 정의 및 활성화 차이 | https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf ; https://www.ele.uva.es/~simulacion/StolkJAP97.pdf ; https://nvlpubs.nist.gov/nistpubs/jres/093/jresv93n3p390_A1b.pdf |
| R07 | SIMS 농도·깊이 교정, 표면 천이 및 depth response 확인 | 계측 표준 | https://www.iso.org/standard/65114.html ; https://www.iso.org/standard/44882.html ; https://www.iso.org/standard/41867.html ; https://www.iso.org/standard/34162.html |
| R08 | 인증 선량으로 농도축 교정, 인증값과 개별 점 불확도를 구분 | NIST 인증서/독립 계측 논문 | https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf ; https://www.nist.gov/publications/development-certified-reference-materials-ion-implanted-dopants-silicon-calibration-0 |
| R09 | DS1 Fig.1, DS2 Fig.1, DS3 Fig.1, DS4 Fig.1–2를 전후 데이터 후보로 등록하고 그림 원자료의 출처를 남김 | 실험 원문 | https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf ; https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf |
| R10 | H1에는 Haddara 계수만 고정하고 Naganawa 자료로 교차 평가; Naganawa 계수 검증에는 Ural 별도 사례 사용 | 독립성 확보 설계 제안, 실험 후보 | https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf |
| R11 | Lee 고선량 RTA는 범위 외 시험으로 분리 | 실제 주입·RTA 실험 및 깊이축 정확도 | https://sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf ; https://doi.org/10.1063/1.364452 |
| R12 | 사용 목적 허용오차, 불확도, 수치 수렴을 사전 봉인; 결측 시 보류 | 검증 원칙 차용/불확도 표준 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://doi.org/10.59161/JCGM100-2008E |
| R13 | 물리 초 단위 내부 적분, 프로파일·공급원 상태 저장/복원, 보존형 1D fallback | 방정식 기반 구현 제안 | https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; https://doi.org/10.1103/RevModPhys.61.289 |
