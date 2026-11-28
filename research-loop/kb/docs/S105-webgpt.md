---
id: S105-webgpt
question_id: S105
domain: semiconductor-processes
source: webgpt
title: 식각 깊이와 패턴 밀도에 따른 속도 변화
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PLASMA_ETCH 행의 공정 모델·실측 연결 한계
---
# S105 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S105 연구 보고서 — 개구 면적률이 다른 웨이퍼 영역의 플라즈마 식각 깊이 축약 모델

조사일: 2026-11-28. 연구 범위: 건식 플라즈마 식각, 영역별 수직 식각 깊이, 반응종 고갈(macroloading/microloading) 및 종횡비 의존 식각(ARDE). 일반 웹 검색으로 원 논문, 저자 원고, 학술기관 저장소, 계측기관·표준기관 자료를 조사했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 채택 판정

**권고 모델: 반응종 공급–소비 물질수지 + 공간적 유효 개구율 + Coburn–Winters형 전달률 + 깊이 상태 적분.** 정상적인 중성 반응종 제한 식각에 대해서는 이 조합으로 시작하고, 이온 제한이나 보호막 제거 제한을 확인하면 이온–중성종 결합 항과 Bosch 주기별 보호막 상태를 추가한다. 전 영역에 동일한 식각률을 부여하거나, 개구율에만 비례하는 깊이 손실을 가정하는 것은 기본 모델로 채택하지 않는다.

이 선택의 직접적인 근거는 다음과 같다.

- Gottscho, Jurgensen, Vitkavage(1992)는 패턴 밀도에 따른 반응종 공급 부족과 형상 종횡비에 따른 식각률 변화의 구별을 정리했다. Journal of Vacuum Science & Technology B 10(5), 2133–2147. https://doi.org/10.1116/1.586180 ; 공개 초록: https://cir.nii.ac.jp/crid/1363951793902745728
- Coburn, Winters(1989)는 좁고 깊은 구조에서 반응 중성종이 바닥에 도달하는 전달 문제를 분자류 전도도 관점에서 정식화했다. Applied Physics Letters 55, 2730–2732. https://doi.org/10.1063/1.101937
- Abrokwah, Chidambaram, Boning(2007)은 90 nm급 IC 배선 트렌치의 밀도 및 형상 의존 모델을 실제 결합했다. IEEE Transactions on Semiconductor Manufacturing 20(2), 77–86. https://doi.org/10.1109/TSM.2007.896638 ; 원문 공개본: https://www.academia.edu/59576190/Pattern_Based_Prediction_for_Plasma_Etch
- Díaz(2010)는 깊이 변화가 다시 웨이퍼 상부 F 농도에 영향을 주는 시간 적분형 모델을 연구했으며 측벽 소비를 무시했을 때 깊이 과대예측이 발생함을 보고했다. MIT M.Eng. 학위논문. https://dspace.mit.edu/entities/publication/f293eab8-f333-46bb-96e8-78900f78fec6 ; 연구실 보고: https://mtlsites.mit.edu/annual_reports/2010/a-computationally-simple-wafer-to-feature-scale-model-of-etch-rate-variation-in-deep-reactive-ion-etching/

**현재 연구 라이브러리 판정:** 수식 구조 채택 권고; 장비별 수치 검증은 미완료. 공개된 깊이 그림과 밀도 실험은 확인했으나, 동일 장비에서 독립 측정한 모든 계수·원시 깊이 배열·가스/RF 실측 시계열·계측 불확도가 함께 제공된 검증 데이터는 **not found**. 따라서 해당 자료 없이 정확도 인증, 생산용 최적 레시피 인증 또는 범용 계수 채택을 해서는 안 된다.

### 0.1 가정 및 근거의 종류

사용자가 대상 물질, 장비, 패턴 CD, 공정 레시피를 지정하지 않았으므로 실리콘 SF6 기반 RIE/ICP-DRIE를 정량 예시로 선택했다. IC 미세 배선 트렌치 연구를 별도 참조하되, 그 계수를 실리콘 DRIE에 옮기지 않는다. 반대로 DRIE의 μm급 깊이·전력·유량을 DUV 후 산화막, 금속, 폴리실리콘, 나노미터급 게이트 식각의 보편 범위로 사용하지 않는다.

이 보고서의 표시:
- **확립:** 물질수지, 기하 정의, 문헌에서 직접 보고한 특정 실험 결과. 특정 장비에서의 관측과 모든 장비에서의 보편 법칙은 구분한다.
- **일반 관행:** 계측, 레시피 및 마스크 기록, 식각 전후 측정, 공정별 교정.
- **논쟁/조건부:** 우세 반응기구, 반응 확률의 이식 가능성, 역로딩, 보호막 재증착의 정확한 기여.
- **제안/유도:** 본 보고서가 시뮬레이터용으로 선택·유도한 수식 및 테스트 설계. 출판된 장비 계수 또는 표준 합격 기준이라는 뜻이 아니다.
- **not found:** 본 조사에서 요구되는 형태의 근거를 찾지 못함. 존재하지 않는다는 의미는 아니다.

---

## 1. (a) 공정 경계 및 입력·출력의 계측

### 1.1 물질 변환 경계

공정의 시작을 현상 후 식각 가능한 표면을 가진 웨이퍼가 챔버 레시피를 시작하는 시점으로 정의한다. 종료는 지정된 RF/식각 단계의 종료이며, 후속 마스크·보호막 제거 및 깊이 계측은 별도 이벤트로 기록한다. 모델의 물리적 경계는 기체 공급부, 반응기 내부 유효 반응 부피, 웨이퍼 상부 영역, 개구 내부, 식각 바닥, 배출부이다. 출하 수율 또는 다음 공정의 전기적 특성은 본 깊이 모델의 직접 출력이 아니다. 이는 구현상의 경계 선택이며, Bosch의 SF6 식각/C4F8 보호막 단계 및 식각 후 프로파일 측정은 Sun et al.(2004)의 실험에 근거한다. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf

영역 i 안에 서로 다른 개구폭이 있으면 i,j(영역, 형상군)로 분리한다. 챔버의 반응종 상태는 영역 사이에 공유하고, 각 형상군은 깊이·폭·보호막 상태를 소유한다. 하나의 영역 평균 폭만 사용하여 서로 다른 좁은 구조와 넓은 구조를 합치지 않는 것을 권고한다. 근거: https://doi.org/10.1116/1.586180 ; https://doi.org/10.1109/TSM.2007.896638

### 1.2 입력 변수 및 측정 계약

| 변수 | 정의·단위·분모 | 실제 측정/기록 방법(권고) | 근거 URL |
|---|---|---|---|
| $Q_s(t)$ | 기체종 s의 표준체적 유량, sccm = 표준상태 cm³/min | 기체별 교정된 MFC의 명령값과 실제 readback, 표준 온도·압력 및 보정 이력 | https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards |
| $p(t)$ | 챔버 압력, Pa 또는 mTorr | 압력계 및 APC 위치를 타임스탬프와 함께 기록; 압력 상한과 운전 압력 구별 | https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf |
| $P_{\rm src},P_{\rm bias}$ | ICP 소스 및 기판 바이어스 RF 전력, W | 독립 채널 설정값·forward/reflected 실측값·정합 상태·RF 주파수·DC self-bias | https://doi.org/10.3390/coatings11091025 ; https://doi.org/10.1116/1.2101678 |
| $T_s,T_g$ | 기판 및 기체 온도, K | 척 온도, 가능하면 실측 기판 온도와 중성 기체 온도 분리 | https://doi.org/10.1016/j.vacuum.2022.111326 |
| $A_i,A_{o,i}$ | 영역의 기준 투영 면적 및 열린 목표 재료 투영 면적, m² | GDS/OASIS 또는 CAD 마스크와 활성 웨이퍼 영역 교차·합집합; 현상 후 CD 검사로 보정 | https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf |
| $w_{ij}$ | 트렌치의 개구 폭 또는 원형 홀의 직경, m | 현상 후 실제 개구 CD를 계측; 설계값, 마스크 상부·바닥 CD 구분 | https://doi.org/10.1116/1.2101678 |
| $t,\Delta t$ | 물리 경과 시간 및 계산 간격, s | 공정 컨트롤러의 단계 시작/종료, RF on/off, 가스 전환 시간 기록; 누적 식각 시간과 전체 주기 시간 분리 | https://doi.org/10.1116/1.2101678 |
| $h_{ij,0},H_{ij}$ | 초기 깊이, 식각 가능한 목표층 두께, m | 단면 또는 적합한 두께/깊이 계측, 목표층·하부 stop layer·마스크 재질 및 두께 기록 | https://doi.org/10.3390/mi12050542 |
| $c_{\rm F},\Gamma_i,E_i$ | F 밀도(입자/m³), 이온 플럭스(입자/m²/s), 이온 에너지(eV) | 계수 독립 식별용: actinometry/OES 및 Langmuir probe, 이온 질량·에너지 분석; 원시 OES intensity와 절대 밀도를 동일시하지 않음 | https://doi.org/10.1016/j.vacuum.2022.111326 ; https://doi.org/10.3390/coatings11091025 |

NIST의 반도체 가스 유량 연구는 기준상태를 $p_{\rm ref}=101.325$ kPa, $T_{\rm ref}=273.15$ K로 사용하는 사례를 명시한다. 실제 MFC가 다른 기준을 사용하면 반드시 그 기기의 정의를 적용한다. https://www.nist.gov/pml/sensor-science/fluid-metrology/research-updates-gas-flow-semiconductor-manufacturing

이상기체 근사에서 기체종 s의 공급 몰유량과 누적 사용량은 다음과 같이 정의한다.

$$
\dot n_s(t)=\frac{p_{\rm ref}}{RT_{\rm ref}}Q_s(t)\frac{10^{-6}}{60},
\qquad n_{s,\rm used}=\int_{t_0}^{t_f}\dot n_s(t)dt.
$$

$R$은 보편 기체상수[J/(mol·K)], $\dot n_s$는 mol/s, $n_{s,\rm used}$는 mol/wafer(한 번에 웨이퍼 한 장을 처리할 때)이다. 실제 기체 상태방정식이 필요한 경우 $\dot m_s=\rho_{s,\rm ref} Q_s10^{-6}/60$ [kg/s]로 계산한다. 공급 SF6 분자 수를 그대로 F 라디칼 플럭스로 사용하는 것은 금지한다. 해리 및 손실은 별도 모형/계측이 필요하다. 근거: https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://www.nist.gov/pml/sensor-science/fluid-metrology/research-updates-gas-flow-semiconductor-manufacturing ; https://doi.org/10.1016/j.vacuum.2022.111326

RF 기록에서는 동일 측정 기준면의 순전력 $P_{\rm net}=P_{\rm forward}-P_{\rm reflected}$ [W]와 적산 에너지 $E_{\rm RF}=\int P_{\rm net}\,dt$ [J]를 구별한다. 케이블·정합망 등의 손실을 교정하지 않았다면 이것을 플라즈마에 흡수된 전력이라고 부르지 않는다. 소스 W와 기판 W를 별개 입력으로 유지한다. 측정 구성의 공개 사례: Yong-Hyun Kim, Ji-Ho Cho, Jong-Sik Kim, Jong-Bae Park, Dae-Chul Kim, Young-Woo Kim(2021), Coatings 11(9), 1025. https://www.mdpi.com/2079-6412/11/9/1025

### 1.3 개구율 분모 및 형상

정의(본 엔진의 계약):

$$
f_i=\frac{A_{o,i}}{A_i},\qquad
F_{\rm W}=\frac{\sum_i A_{o,i}}{\sum_i A_i},\qquad
a_{ij}(t)=\frac{h_{ij}(t)}{w_{ij}}.
$$

$f_i,F_{\rm W},a_{ij}$는 무차원이다. $A_i$는 마스크가 덮인 영역도 포함한 유효 기준 면적이다. 모든 영역을 겹치지 않게 나누고 mask polarity, exclusion zone, dummy open area, wafer edge를 명시한다. 서로 다른 면적의 개구율 단순 산술평균을 전체 웨이퍼 개구율로 사용하지 않는다. 길고 규칙적인 평행 트렌치라면 폭 $w$, 피치 $p_{\rm pitch}$, 막힌 간격 $s=p_{\rm pitch}-w$로 두고 $f=w/p_{\rm pitch}$를 사용할 수 있다. 원형 홀의 정사각 격자라면 $f=\pi w^2/(4p_{\rm pitch}^2)$이다. 마지막 두 식은 기하학적 면적비에서 직접 유도한 것으로 논문에서 보고한 경험 계수가 아니다.

Hill et al.(2004)에서는 개구율을 마스크로 막히지 않은 면적의 분율로 정의한다. Sun et al.(2004) 원문은 loading을 etched/un-etched area ratio라고 서술하기 때문에 논문 숫자의 분모를 무조건 동일하게 간주하지 않고 절대 노출 면적(cm²)을 우선 사용한다. 두 정의가 문자 그대로 다른 경우 $r=A_o/A_{\rm masked}$이면 $f=r/(1+r)$이다. 측벽 실제 면적은 투영 개구 면적과 구별한다. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf ; https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf

### 1.4 출력 및 평가 관측량

| 관측량 | 정의·단위 | 계측 권고 및 근거 |
|---|---|---|
| $h_{ij}(t_f)$ | 최초 기준면에 대한 최종 바닥 깊이, nm 또는 μm | 단면 SEM, 폭이 충분한 경우 stylus/광학 프로파일러; 위치와 기준면 동일. https://doi.org/10.1116/1.2101678 ; https://www.nist.gov/laboratories/tools-instruments/stylus-profilometer |
| $\bar R_{ij}$ | $(h(t_f)-h(t_0))/(t_f-t_0)$, μm/min 또는 m/s | Bosch라면 분모가 전체 경과 시간인지 etch-on 시간인지 명시. https://doi.org/10.1116/1.2101678 |
| $R_{\rm inst}$ | $dh/dt$, m/s | 독립적으로 시간을 달리한 희생 시편 또는 단계적 depth 측정; 최종 평균률과 구별. https://doi.org/10.1149/2.006405ssl |
| $\Delta h_{ij}$ | 동일 폭·초기 깊이·레시피에서 기준 영역과의 깊이 차이, μm | 밀도 차이 효과를 분리하기 위한 짝비교. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf |
| $L_{\rm AR}$ | $100(h_{\rm wide}-h_{\rm narrow})/h_{\rm wide}$, % | 동일 공정 시간과 밀도에서 기준 넓은 구조에 대한 lag; 넓은 구조 깊이가 0이면 정의하지 않음. https://doi.org/10.3390/mi12050542 |
| $U_{\rm pp}$ | $100(h_{\max}-h_{\min})/\bar h$, % | 본 엔진의 peak-to-peak 정의; 논문별 최대값 분모와 혼용 금지. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf |
| $V_{\rm removed}$ | $\sum_{ij} A_{o,ij}(h_{ij}-h_{ij,0})$, m³ | 수직·일정 단면 가정에 따른 물질 제거량; taper/undercut이 크면 실제 체적 적분 필요. https://doi.org/10.1116/1.2101678 |
| 잔막·마스크·형상 | 남은 목표층 및 마스크 두께, 바닥 개방 여부, 측벽 각도 | 보조 실패 감시값; 1차원 깊이만으로 CD/측벽/전기적 적합성 인증 금지. https://doi.org/10.3390/mi12050542 |

측정 후에는 원본 이미지나 프로파일, 위치, 측정 알고리즘, mask strip 전후, calibration ID, 반복 횟수, 표준 불확도 $u$와 확장 불확도 $U$를 보존한다. 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; ISO 12179:2026, https://www.iso.org/standard/86679.html

---

## 2. (b) 표준 참고문헌과 지배 방정식

### 2.1 물리기구를 세 층으로 분리

| 층 | 변수 | 직접적인 식별 실험 | 핵심 근거 |
|---|---|---|---|
| 웨이퍼/챔버 macroloading | 총 노출 면적, 기체 생성·배출·벽 손실, wafer 위치 | 폭이 동일하고 AR이 낮은 구멍의 간격만 바꾼 웨이퍼들을 비교 | Mogab(1977), https://doi.org/10.1149/1.2133542 ; Sun et al.(2004), https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf |
| 다이/영역 microloading | 주변 개구율·공간 거리·국소 농도 | 고정 폭의 모니터 구조 주변의 dummy 면적과 밀도 배치 변경 | Hill et al.(2004), https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf |
| 개별 형상 ARDE | $h/w$, 입구에서 바닥까지 중성종 및 이온 전달 | 동일 유효 밀도·위치에서 폭과 깊이를 독립적으로 변화 | Coburn & Winters(1989), https://doi.org/10.1063/1.101937 ; Yeom et al.(2005), https://doi.org/10.1116/1.2101678 |

이 세 층의 효과가 독립적인 곱이라는 가정은 일반적으로 입증된 법칙이 아니다. 초기 모델에서 분리해 식별하고, 이후 공유 농도 및 형상별 소비를 연결하는 방식을 권고한다. 근거: Díaz(2010), https://dspace.mit.edu/entities/publication/f293eab8-f333-46bb-96e8-78900f78fec6

### 2.2 모델 M0: 반응종 고갈에 대한 Mogab형 축약 물질수지

Mogab, C. J.(1977), The Loading Effect in Plasma Etching, Journal of the Electrochemical Society 124(8), 1262–1268. https://doi.org/10.1149/1.2133542 ; 서지 확인 https://jglobal.jst.go.jp/en/detail?JGLOBAL_ID=201002016572130238 ; 발명자의 후속 공개 특허 https://uspto.report/patent/grant/4226665. 원 논문 본문 접근에 실패했으므로 아래 식은 논문의 원문을 전재한 것이 아니라, 단일 반응종 수지를 SI 단위로 재유도한 것이다. 역식각률–노출면적 직선 관계는 Sun의 독립 실험에서도 보고됐다.

$$
V\frac{dc}{dt}=G(t)-\frac{Vc}{\tau_0(t)}
-\sum_{ij} k_{s,ij}(t)A_{o,ij}^{\rm active}(t)c_{b,ij}(t).
\tag{1}
$$

| 기호 | 의미 | 단위 |
|---|---|---|
| $V$ | 챔버의 유효 반응 부피 | m³ |
| $c$ | 챔버 기준 중성 반응종 수밀도 | 입자/m³ |
| $G$ | 해당 반응종의 생성률(해리 포함, feed 유량과 구분) | 입자/s |
| $\tau_0$ | 목표 웨이퍼 소비가 없을 때의 유효 손실 수명(펌프 및 벽) | s |
| $k_s$ | 표면 반응종 제거 속도계수 | m/s |
| $A_o^{\rm active}$ | 아직 해당 목표층을 식각하는 투영 바닥 면적 | m² |
| $c_b$ | 형상 바닥의 반응종 밀도 | 입자/m³ |

먼저 낮은 AR, 국소 농도와 챔버 농도가 같고 동일한 $k_s$인 경우를 가정한다. $A=\sum A_o^{\rm active}$라 놓으면 $\lambda=\tau_0^{-1}+k_s A/V$ [s⁻¹], $g=G/V$ [입자/m³/s]이다. 입력이 한 시간구간에서 일정하면 정확한 선형 업데이트는 다음과 같다.

$$
c_{n+1}=c_\infty+(c_n-c_\infty)e^{-\lambda\Delta t},
\qquad c_\infty=\frac{g}{\lambda}.
\tag{2}
$$

기준 생성률 및 수명이 일정하고 $R_{\rm top}=\chi c$라면

$$
R_{\rm top}(A)=\frac{R_0}{1+B_A A},\qquad
R_0=\frac{\chi G\tau_0}{V},\quad
B_A=\frac{k_s\tau_0}{V}.
\tag{3}
$$

$\chi$의 단위는 (m/s)/(입자/m³)=m⁴/(입자·s), $B_A$는 m⁻²이다. 동일 단위로 면적을 cm²로 쓸 경우 $B_A$는 cm⁻²로 변환해야 한다. $R_0$는 동일 레시피의 무부하 외삽률이며, 식각할 면적 자체가 0일 때 실제 웨이퍼 깊이가 증가한다는 뜻이 아니다.

$$
\frac{1}{R_{\rm top}}=\frac{1}{R_0}+\frac{B_A}{R_0}A,\qquad
B_F=B_A A_{\rm ref}.
\tag{4}
$$

$B_F$는 무차원이며, $A_{\rm ref}$를 고정한 경우 $R_{\rm top}(F)=R_0/(1+B_F F)$로 표현할 수 있다. 식 (3)–(4)는 단일 고갈 제한을 가정한 결과이고 양의 $B_A$에서 단조 감소한다. 이온 제한, 역로딩, 보호막 제거 제한을 포함하지 않는다. 근거: https://doi.org/10.1149/1.2133542 ; https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf ; 반례 https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf

### 2.3 모델 M1: 국소 반응종 고갈과 공간 유효 개구율

원리: Hill, Sun, Taylor, Schmidt, Boning(2004), Pattern Density Based Prediction for Deep Reactive Ion Etch (DRIE), Hilton Head 2004 학술대회 논문. 논문의 Eq. (6)–(9)는 반응종 농도 변화에 공간적 convolution을 사용한다. 확산에 기반한 반구형 점 흡수 모델은 $2\pi r^2D\,\partial C/\partial r=q_{\rm sink}$와 $\Delta C=-q_{\rm sink}/(2\pi Dr)$ 형태를 제공한다. $r$ [m], $D$ [m²/s], $q_{\rm sink}$ [입자/s], $\Delta C$ [입자/m³]. 해당 논문의 진폭은 장비 레시피에 맞춰 적합되며 반구형 형태가 유일한 공간 모형이라는 주장은 아니다. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf

권고하는 계산용 표현(본 보고서의 설계):

$$
W_{ij}=\frac{A_j K_\ell(d_{ij})}{\sum_k A_k K_\ell(d_{ik})},
\qquad
f_{{\rm eff},i}=\sum_j W_{ij} f_j.
\tag{5}
$$

$W_{ij}\ge0$, $\sum_jW_{ij}=1$; $d_{ij}$는 영역 중심 거리[m]; $K_\ell$은 양의 감소 커널이다. 예를 들어 $K_\ell(d)=\exp(-d/\ell)$를 첫 구현에서 사용할 수 있다. $\ell$ [m]은 밀도 경계·거리 실험으로 추정하는 유효 공간 길이이지, F 원자의 자유행로 그 자체가 아니다. 지수 커널은 계산 편의를 위한 후보이며 Hill의 원래 $1/r$ 커널과 동일한 실험 법칙이라고 주장하지 않는다. $1/r$을 쓸 때 자기 셀의 특이점은 셀 면적 적분 또는 유한 $r_0$로 처리하고 격자 면적을 반영한다.

하나의 간단한 양의 농도 근사:

$$
c_{{\rm top},i}=
c_{\rm chamber}\frac{1+B_L F_{\rm W}}{1+B_L f_{{\rm eff},i}},\qquad B_L\ge0.
\tag{6}
$$

$B_L$은 무차원 국소 민감도. 균일한 밀도에서 $f_{{\rm eff},i}=F_{\rm W}$가 되어 국소 보정이 1로 돌아가므로 macroloading을 두 번 곱하는 오류를 피한다. 식 (6)은 본 연구의 휴리스틱 폐쇄식으로 반응기 내 공간적 보존을 단독으로 보장하지 않는다. 농도 및 플럭스의 절대 수지가 중요하면 다음 유한체적 형태를 사용한다.

$$
V_i\dot c_i=G_i-V_i c_i/\tau_{0,i}
+\sum_j g_{ij}(c_j-c_i)-\sum_q A_{o,iq} k_{s,iq}c_{b,iq}.
\tag{7}
$$

$V_i$ [m³], $g_{ij}$ [m³/s], $G_i$ [입자/s], $g_{ij}=g_{ji}\ge0$로 설정하면 내부 교환항은 전체 합에서 상쇄된다. 모든 $c_i\ge0$가 되도록 암시적 또는 정확 적분을 선택한다. 확산 전달이라면 $g_{ij}\approx D A_{ij,\rm interface}/d_{ij}$를 쓸 수 있으며 $A_{ij,\rm interface}$는 교환 단면적[m²]이다. 실제 개방 챔버의 유동·경계에 필요한 독립 $g_{ij}$ 값은 **not found**. 근거 및 유도 출발점: https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf ; https://mtlsites.mit.edu/annual_reports/2010/a-computationally-simple-wafer-to-feature-scale-model-of-etch-rate-variation-in-deep-reactive-ion-etching/

### 2.4 모델 M2: 종횡비 의존 중성종 전달 (Coburn–Winters)

Coburn, J. W.; Winters, H. F.(1989), Conductance considerations in the reactive ion etching of high aspect ratio features, Applied Physics Letters 55(26), 2730–2732. https://doi.org/10.1063/1.101937 ; 저자 기관 초록 https://d3ccyth396mz21.cloudfront.net/publications/conductance-considerations-in-the-reactive-ion-etching-of-high-aspect-ratio-features

식의 직접 재사용 근거: Lingkuan Meng, Junfeng Li, Chao Zhao, Jiang Yan(2014), ECS Solid State Letters 3(5), Q25–Q27, Eq. (1). https://doi.org/10.1149/2.006405ssl ; 공개본 https://www.researchgate.net/publication/274542481_Aspect_Ratio_Dependent_Analytic_Model_and_Application_in_Deep_Silicon_Etch

$$
\Gamma_b S = K\Gamma_t-K(1-S)\Gamma_b,
$$

따라서

$$
T_N(a)=\frac{\Gamma_b}{\Gamma_t}
=\frac{K(a)}{K(a)+S-K(a)S},
\qquad R_{\rm bot}=R_{\rm top}\,T_N(a).
\tag{8}
$$

- $\Gamma_t,\Gamma_b$: 형상 입구·바닥에 입사하는 반응 중성종 플럭스 [입자/(m²·s)].
- $a=h/w$: 무차원 종횡비. 원형 hole이면 $w$는 직경, 긴 slit이면 폭.
- $K(a)$: 입구에서 바닥까지의 기하학적 전달확률, 무차원, $0<K\le1$, $K(0)=1$.
- $S$: 바닥에서 반응종이 제거되는 유효 확률, 무차원, $0\le S\le1$.
- $T_N$: 입구 대비 바닥 플럭스 비, 무차원.
- $R_{\rm top}$, $R_{\rm bot}$: 동일 레시피에서 전달 제한 전과 후의 순간 식각 깊이 증가율 [m/s].

전제는 벽에서 반응종이 유의하게 소비되지 않고 확산 반사하며, 바닥 반응 확률이 일정하고 이온 에너지·플럭스가 반응을 충분히 유도하며, 중성종 전달이 병목이라는 것이다. 이 때문에 $S$를 이온이 없는 순수 F 화학 반응의 Si 제거 수율과 기계적으로 동일시하지 않는다. 가정 및 한계: https://doi.org/10.1149/2.006405ssl ; https://doi.org/10.1109/TSM.2007.896638

엔진 구현에서 원형 홀, 슬릿에 대한 형상별 전달확률 테이블을 사전 계산하는 것이 우선이다. 간략한 대체 후보로 $K(a)\approx1/(1+b a)$를 둔다. $b>0$는 형상별 무차원 전달저항 매개변수로, 별도 계산이나 계측으로 정하며 임의의 만능 상수로 고정하지 않는다. 이 근사를 식 (8)에 대입하면

$$
T_N(a)=\frac{1}{1+\gamma a},\qquad \gamma=bS.
\tag{9}
$$

$\gamma$는 무차원. 단순 깊이 시계열만으로 $b,S$를 각각 식별할 수 없다. 원형 홀에 대한 역평균 식각률 선형 모델을 제시한 Meng et al.(2014)와 구조가 부합하지만, 식 (9)의 $b$ 및 $\gamma$는 본 보고서의 재매개변수화이다. 임의의 hole/slit에 공통으로 유효한 $b$ 범위: **not found**. https://doi.org/10.1149/2.006405ssl

### 2.5 모델 M3: 이온–중성종 결합 및 Bosch 보호막 상태

순수 반응종 고갈과 중성 전달만으로 불충분한 경우 다음 확장을 검토한다. Yeom, Wu, Selby, Shannon(2005), Maximum achievable aspect ratio in deep reactive ion etching of silicon due to aspect ratio dependent transport and the microloading effect, Journal of Vacuum Science & Technology B 23(6), 2319 이후, Eq. (1)–(12), Appendix. https://doi.org/10.1116/1.2101678 ; 원문 텍스트 https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect

이 논문에서 보호막 제거를 위한 중성종 반응과 이온 에너지 플럭스의 상호작용을 조합한다. 아래는 이를 엔진 단위로 표현한 일반화된 저항 합성식이다.

$$
R_N=\nu S_N\Gamma_N,\qquad R_I=\kappa E_I\Gamma_I,\qquad
R_{\rm syn}=\frac{R_NR_I}{R_N+R_I}.
\tag{10}
$$

$\nu$ [m³/reacting neutral]은 반응 중성종당 제거 체적, $S_N$은 중성종 유효 반응확률, $\Gamma_N,\Gamma_I$ [입자/m²/s]는 해당 바닥 플럭스, $E_I$ [eV/ion]은 이온 평균 에너지, $\kappa$ [m³/eV]는 에너지당 제거 체적이다. 결과 $R_N,R_I,R_{\rm syn}$ [m/s]. 분모가 0이면 $R_{\rm syn}=0$으로 정의한다. 한 경로가 부족하면 전체 반응이 제한되는 현상을 표현한다. 이는 선택 가능한 유효 반응률 폐쇄식이지 모든 식각 재료의 보편 반응속도식이 아니다.

Bosch 공정에서는 실리콘 바닥의 보호막 두께 $z_p$ [m]를 추가한다. 한 주기에 대해 증착 시간 $t_D$, 식각 단계 시간 $t_E$ [s], 증착률 $D_p(a)$, 폴리머 제거률 $E_p(a)$, 노출 실리콘 순간 식각률 $R_{\rm Si}(a)$ [m/s]를 두면, 각 단계의 입력을 상수로 보는 간단한 재귀식은

$$
z_p^+=z_p+D_p(a)t_D,
\qquad t_{\rm clear}=\frac{z_p^+}{E_p(a)},
$$

$$
\Delta h=R_{\rm Si}(a)\max(0,t_E-t_{\rm clear}),\qquad
z_{p,\rm next}=\max(0,z_p^+-E_p(a)t_E).
\tag{11}
$$

$E_p=0,z_p^+>0$이면 $t_{\rm clear}=\infty$; $z_p^+=0$이면 $t_{\rm clear}=0$. 직전 주기의 잔류막이 0인 경우 임계 조건은

$$
E_p(a_*)=D_p(a_*)\frac{t_D}{t_E}.
\tag{12}
$$

이 관계는 보호막에 식각 단계 전체가 소모되어 기판이 더 이상 노출되지 않는 상태를 표현한다. 다만 기존 연구는 좁은 구조에서 taper/redeposition 항을 경험적으로 추가했고, 측벽 형상을 직접 예측하지 못했다. 따라서 보호막 제거율·이온 전달계수·taper 관련 계수를 따로 식별해야 한다. 근거: https://doi.org/10.1116/1.2101678 ; https://doi.org/10.3390/mi12050542

### 2.6 시간 이산화 및 상태 저장

M1+M2를 사용하는 경우 가장 작은 실행 모델은

$$
\frac{dh_{ij}}{dt}=\chi(u(t))c_{{\rm top},i}(t)\,
T_N\left(\frac{h_{ij}}{w_{ij}}\right)I_{\rm active}(t),
\tag{13}
$$

여기서 $u(t)$는 가스·압력·소스/바이어스·온도·공정 모드 입력 이력, $I_{\rm active}\in\{0,1\}$은 실리콘 바닥이 실제 노출되어 식각 가능한 상태임을 나타낸다. 정규화된 레시피 함수 $R_0(u)$를 직접 교정하는 경우 $\chi c_{\rm top}$ 대신 식 (3) 및 국소 보정으로 계산한다. 동시에 둘을 적용해 고갈을 중복 계산하지 않는다.

명시적 초기 구현:

$$
h_{ij}^{n+1}=\min(H_{ij},h_{ij}^n+R_{ij}^n\Delta t).
\tag{14}
$$

$H_{ij}$는 유한 목표층의 깊이 제한이며, 깊은 벌크 식각이면 해당 제한을 적절히 정의한다. 목표층 제거 완료 시 해당 소비 면적을 다음 수지에서 제거하거나 하부층 재료와 별도 반응계수로 전환한다. 단순 clamp를 하부층까지의 식각 모델이라고 간주하지 않는다.

식 (9)에서 한 구간의 $R_{\rm top}$가 일정하다면 깊이 상태는 아래 적분으로 더 안정적으로 계산할 수 있다(본 보고서의 해석 유도).

$$
h_{n+1}+\frac{\gamma}{2w}h_{n+1}^2
=h_n+\frac{\gamma}{2w}h_n^2+R_{\rm top}\Delta t.
$$

$$
h_{n+1}=
\frac{w}{\gamma}\left[\sqrt{(1+\gamma h_n/w)^2+2\gamma R_{\rm top}\Delta t/w}-1\right],
\quad \gamma>0.
\tag{15}
$$

$\gamma=0$이면 $h_{n+1}=h_n+R_{\rm top}\Delta t$. 단위 일치 확인: $h,w$ [m], $R_{\rm top}$ [m/s], $\Delta t$ [s]. 반응종 농도가 구간 내 크게 변하면 $R_{\rm top}\Delta t$ 대신 구간 적분량 또는 하위 시간구간 계산을 사용한다. $\gamma$가 아주 작으면 소거오차를 피하도록 안정한 대수식 또는 선형 한계를 사용한다.

공장 DES의 큰 이벤트 간격을 물리 적분 간격과 동일하게 고정하지 않는다. 가스/RF 단계 전환, 보호막 제거 완료, 식각 종료, stop layer 도달 시점을 하위 이벤트로 쪼개고 시간간격 절반 시험으로 오차를 점검한다. 상태 저장에는 $t,c_i,h_{ij},w_{ij},z_{p,ij}$, 재료 ID, active 면적, 레시피 phase, 교정 ID, 커널/격자 버전이 필요하다. 이산화와 저장은 본 보고서의 구현 권고이며 시간 단계별 깊이–농도 결합의 선행 근거는 다음과 같다. https://mtlsites.mit.edu/annual_reports/2010/a-computationally-simple-wafer-to-feature-scale-model-of-etch-rate-variation-in-deep-reactive-ion-etching/ ; https://doi.org/10.1116/1.2101678

---

## 3. (c) 출판된 계수·조건·독립성·적용 범위

### 3.1 수치 근거를 그대로 가져와도 되는가?

아래 범위에는 실험으로 추정한 반응 확률, 문헌에서 가져온 파라미터, 모델 적합 파라미터 및 본 조사에서 그림으로부터 근사 계산한 값이 섞여 있다. 반드시 마지막 열의 증거 종류를 읽어야 한다.

| 계수/관측량 | 수치 및 단위 | 측정 조건 및 출판 근거 | 독립성 판정 |
|---|---|---|---|
| 웨이퍼 저부하 식각률 | 약 2.5 μm/min(논문에서 제시한 해당 레시피 최대율) | Sun, Hill, Schmidt, Boning(2004), MRS Symposium Proceedings 782, A10.2, STS Bosch, 6-inch 웨이퍼, 낮은 AR(1 미만), loading 0.06–17.6%. Fig.2. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf | 해당 깊이 실험에서 얻은 레시피 결과; 다른 장비의 독립 계수 아님 |
| $B_A$ | 약 0.012 cm⁻²(약 120 m⁻²) | 동일 Sun Fig.2에서 역식각률 절편 약 0.42 min/μm, 기울기 약 (0.58−0.42)/32 = 0.005 min/(μm·cm²). 식 (4)로 계산. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf | 그림 판독 기반 유효 추정치. 논문 출판 계수나 독립 물성은 아님 |
| 국소 영향 거리 | 5–10 mm | Jensen & Hansen(2002), ECS International Symposium on Plasma Processing XIV, SF6/O2 RIE, 80 mTorr, RF 30 W, 15 μm 트렌치, 10 mm 및 3 mm 시험 셀, 약 2.5 μm 식각. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf | 원 저자의 영향 거리 추정. 지수 커널 $\ell$의 직접 독립 계측값은 아님 |
| 공간 진폭 보정 $\alpha$ | 2.34(논문 정의의 경험 보정값) | Hill et al.(2004), Fig.8 및 본문, turbopump 자료를 사용해 다시 적합. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf | 적합 계수, 단위·격자 정의 그대로 사용해야 함. 본 보고서 $B_L$과 동일하지 않음 |
| ARDE 유효 반응확률 $S$ | 0.397 | Abrokwah et al.(2007), 90 nm급 IC 배선 트렌치의 feature-only 모형 적합. https://doi.org/10.1109/TSM.2007.896638 ; https://www.academia.edu/59576190/Pattern_Based_Prediction_for_Plasma_Etch | 깊이에 맞춘 유효값. 독립 화학 수율 아님 |
| DRIE 실리콘 바닥 $S$, $E_S(0)$ | 0.40; 5.9–6.1 μm/min | Yeom et al.(2005), Table I, 저/고 bias 두 모형, 기존 문헌 값 사용. https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect | Table I의 타 문헌 채택 입력. 해당 챔버에서 독립 측정한 값 아님 |
| 폴리머 평탄 증착률 $D(0)$ | 0.09 μm/min | Yeom et al.(2005), Table I, 기존 증착 연구에서 채택. https://doi.org/10.1116/1.2101678 | 해당 레시피 독립 측정 아님 |
| 이온 각분포 표준편차 $\sigma$ | 0.087–0.174 rad | Yeom et al.(2005), Table I의 두 bias 모델, 문헌에서 채택한 Gaussian 각분포 폭. https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect | 장비별 직접 IADF 측정값 아님 |
| 중성/이온 유효 반응률 비 $\eta$ | 3–4.5, 무차원; $R_N(0)=1.02$ μm/min | Yeom et al.(2005), Table I, 폴리머 제거 모델에 적합된 값. https://doi.org/10.1116/1.2101678 | 적합 계수 |
| taper 경험값 $A_{\rm taper}$ 및 loading factor $L$ | $A_{\rm taper}=12$ 또는 14, $L=0.94$ 또는 1, 무차원 | Yeom et al.(2005), Table I, 설정별 관측/적합값. https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect | 적용 범위 제한; 본 보고서 $B_L$에 직접 대입 금지 |
| 화학 반응의 활성화 및 rate law | $E_a=0.108$ eV; 아래 식 참조 | Flamm, Donnelly, Mucha(1981), Journal of Applied Physics 52, 3633–3639. F 원자에 의한 실리콘 화학 식각. https://doi.org/10.1063/1.329098 ; https://pubs.aip.org/aip/jap/article-abstract/52/5/3633/503234/The-reaction-of-fluorine-atoms-with-silicon | F 농도와 식각률로 반응 kinetics를 구한 별개 실험. 이온 보조 Bosch 계수 아님 |
| Si 제거 수율의 플럭스 의존성 | 약 0.03→0.001 Si/F, F flux $10^{12}$→$10^{20}$ cm⁻²s⁻¹ | V. M. Donnelly(2017), JVST A 35, 05C202, 여러 beam/plasma/MD 연구의 재검토. 비-SF6 경향. https://doi.org/10.1116/1.4983922 ; https://pubs.aip.org/avs/jva/article/35/5/05C202/244863/Review-Article-Reactions-of-fluorine-atoms-with | 서로 다른 연구 통합 경향. 조건별로 다르고 논쟁 존재 |
| SF6 등방성 Si 제거 반응확률 | 0.162→0.07, F flux $5.93\times10^{17}$→$7.07\times10^{18}$ cm⁻²s⁻¹ | Rudenko, Kuzmenko, Miakonkikh, Lukichev(2022), Vacuum 204, 111326, Plasmalab 100 ICP; source power 750–2750 W, 척 설정 −120°C 및 20°C, Si/Al carrier; 플라즈마 진단과 식각 깊이를 이용해 계산. https://doi.org/10.1016/j.vacuum.2022.111326 ; https://www.sciencedirect.com/science/article/abs/pii/S0042207X22004493 | 독립적인 F 진단 자료가 포함된 실험; 반응확률 자체는 깊이와 진단에서 계산. 방향성 식각의 $S$와 같지 않음 |
| 장비별 $G(Q,P,p,T)$, $\tau_0$, $k_s$, $D$, $g_{ij}$, $B_L(Q,P)$ | **not found** | 동일 장비·동일 레시피·동일 마스크에서 각각 독립 계측한 완전한 계수집을 확인하지 못함. 관련 연구: https://doi.org/10.1016/j.vacuum.2022.111326 ; https://dspace.mit.edu/entities/publication/f293eab8-f333-46bb-96e8-78900f78fec6 | 미검증 |
| 임의 RF/유량 변화에 대한 지수 $R_0\propto P^mQ^n$ 및 독립 범위 | **not found** | 해당 범용 법칙의 장비 이식 가능한 검증 자료 없음. https://doi.org/10.1116/1.586180 ; https://doi.org/10.1016/j.vacuum.2022.111326 | 채택 금지 |

주의: $0.012$ cm⁻²를 m⁻²로 환산할 때 $1$ cm⁻² = $10^4$ m⁻²이다. 이 숫자는 대략적인 그림 좌표와 해당 STS 레시피의 등가 모델에서만 의미가 있다.

Flamm et al.(1981)의 원 초록에서 확인한 식은

$$
R_{\rm F(Si)}=(2.91\pm0.20)\times10^{-12}
T^{1/2}n_F\exp[-0.108\,{\rm eV}/(k_BT)]
\quad [{\rm \mathring A/min}].
\tag{16}
$$

여기서 $n_F$ [cm⁻³], $T$ [K], $k_B$ [eV/K]이고 앞의 수치 계수 단위는 (Å/min)·cm³·K⁻¹/²이다. 원 초록의 반응확률 0.00168은 후대 논문들의 Si/F 수율과 정의가 다를 수 있어 그대로 비교하지 않는다. Donnelly(2017)의 재검토에 등장하는 유사 식의 활성화 에너지 표기는 0.101 eV이다. 이 보고서는 원 초록의 0.108 eV를 표시하고 두 수치 차이를 독립 재검증하지 못했으므로 임의로 정정하지 않는다. https://doi.org/10.1063/1.329098 ; https://doi.org/10.1116/1.4983922

반응종의 입사 플럭스가 열평형·등방성이라는 조건의 속도론적 정의:

$$
\Gamma_F=\frac{1}{4}n_F\sqrt{\frac{8k_BT_g}{\pi m_F}},\qquad
Y_{\rm Si/F}=\frac{N_{\rm Si}R_{\rm Si}}{\Gamma_F}.
\tag{17}
$$

$n_F$ [입자/m³], $m_F$ [kg/입자], 여기서 $k_B$ [J/K], $T_g$ [K], $N_{\rm Si}$ [Si 원자/m³], $R_{\rm Si}$ [m/s], $Y_{\rm Si/F}$ [제거 Si 원자/입사 F 원자]. F 제거확률, F 흡착확률, Si 제거수율은 서로 다른 분자·분모를 가지므로 원 출처 정의를 보존한다. 특히 SF6에서는 단일 상수의 사용을 주의한다. https://doi.org/10.1116/1.4983922 ; https://doi.org/10.1016/j.vacuum.2022.111326

### 3.2 계수 식별 순서(제안)

| 계수 | 독립 계측/실험 설계 | 채택 조건 |
|---|---|---|
| $R_0(u)$ | 낮은 AR과 낮은 부하의 reference coupon, 여러 짧은 시간 | 시작 지연을 분리하고 깊이/시간 기울기로 결정. 0시간 근처의 측정만으로 불안정하면 역평균률 방식도 검토 |
| $G,\tau_0$ | 목표층 소비를 최소화한 챔버에서 절대 반응종 농도, 소스 step on/off 응답; wall/pump 이력 고정 | 절대 농도 또는 추적 가능한 보정값과 실제 입력 로그 필요 |
| $k_s,B_A$ | 동일 폭·AR의 웨이퍼에서 총 노출 면적을 바꾸고 농도 및 식각률을 측정 | 농도 관측 없이 $B_A$만 구할 경우 유효 적합 계수라고 저장 |
| $\ell,B_L$ | 동일 global open area에서 일정 폭 모니터의 주변 dummy 패턴을 변화, 거리별 밀도 step 응답 측정 | 위치 효과와 분리; 3 mm/10 mm 셀 등 여러 크기 사용 |
| $K,S,\gamma$ | 입구 플럭스와 형상별 전달 또는 독립 분자 수송 계산, 고정 밀도에서 폭·깊이 시계열 | 깊이만 사용하면 유효 $\gamma$만 식별; $S$ 독립 측정 주장 금지 |
| 이온/폴리머 계수 | 별도 평탄막 증착·제거 실험, 바이어스 변화, 이온 에너지/플럭스, 단계별 두께 | 제거율과 증착률 및 깊이 검증 자료를 분리 |

설계의 근거: https://doi.org/10.1149/2.006405ssl ; https://doi.org/10.1116/1.2101678 ; https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf ; https://doi.org/10.1016/j.vacuum.2022.111326 ; https://doi.org/10.3390/coatings11091025

예를 들어 식 (3)의 깊이 데이터만 사용하면 $k_s,\tau_0,V$를 각각 식별하는 것이 아니라 결합값 $B_A$만 식별한다. 식 (9)의 경우도 동일한 문제가 있다. 이는 수식에서 직접 도출되는 구조적 식별성 문제이다. 독립 파라미터를 요구하는 연구 라이브러리에서는 유효 계수와 실제 물성 계수의 유형을 구분해야 한다.

### 3.3 운전 창: 실제 출판 조건과 실패 경계

| 사례 | 출판된 조건/관측 | 본 모델 적용 시 해석 |
|---|---|---|
| 낮은 AR Si Bosch, Sun et al.(2004) | AR<1, wafer loading 0.06–17.6%, 동일한 홀 크기, 간격 변경. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf | M0의 저부하–중부하 기준 사례. 동일 레시피 외삽 금지 |
| 공간 DRIE, Hill et al.(2004) | 밀도 보정 마스크 10–90%; SF6 식각 105 sccm, platen 100 W, coil 750 W; C4F8 passivation 40 sccm, platen 60 W, coil 600 W; 94 mTorr pressure trip, APC 75°. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf | 94 mTorr는 실제 일정 압력값이 아니라 상한. 주기 시간/실측 압력/유량 응답은 not found |
| 역 microloading, Jensen & Hansen(2002) | SF6/O2 16/4 또는 32/8 sccm, 80 mTorr, 30 W, 15 μm 폭, 5–35% 국소 개구율. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf | 높은 유량에서 단조 고갈형 M0/M1의 구조적 실패가 가능 |
| 깊은 Si Bosch, Yeom et al.(2005) | 3–1000 μm 폭, 10–80% 국소 개구율, 180분, 5 s 증착/7 s 식각의 명목 단계, Table II. AR 10–15를 넘어 taper가 관찰된 해당 장비. https://doi.org/10.1116/1.2101678 ; https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect | 높은 AR에서 M2만으로는 실제 stop 예측 불가. M3 또는 프로파일 모델 검토 |
| 개선 Bosch, Gerlt et al.(2021) | 개선 두 단계 공정에서 lag 1.5% 미만 보고, 세 단계 공정에서 6 μm 폭/180 μm 깊이 사례. https://doi.org/10.3390/mi12050542 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8150727/ | 높은 AR이 무조건 특정 값에서 실패한다는 보편 기준은 없음. 보호막·이온·장비 응답이 다름 |
| IC 미세 트렌치, Abrokwah et al.(2007) | 90 nm급 공정, 폭/간격 0.1–50 μm 설계, 개구율 0–100% 설계. https://doi.org/10.1109/TSM.2007.896638 ; https://www.academia.edu/59576190/Pattern_Based_Prediction_for_Plasma_Etch | 별도 IC 레시피의 유효 계수로 재보정 필요. 실제 recipe history는 not found |

추가 실패 조건과 판정:

1. 자유행로 $\lambda_{\rm mfp}$와 대표 개구폭 $w$로 $Kn=\lambda_{\rm mfp}/w$를 정의한다. 분자류 근사에는 형상 내부 기체 충돌이 지배적이지 않아야 한다. $Kn$이 충분히 크지 않거나 표면 반사가 달라지면 $K(a)$를 그대로 쓰지 않는다. 동일 가스 혼합·온도·압력에서의 정량적인 보편 $Kn$ 합격 경계는 **not found**. 근거: https://doi.org/10.1063/1.101937 ; https://doi.org/10.1149/2.006405ssl
2. 측벽 소비·보호막·taper·mask erosion·charging·notching·하부층 노출이 크면 상수 폭의 깊이 상태만으로는 부족하다. Díaz의 깊이 과대예측 및 Yeom의 1차원 모형 한계가 이를 뒷받침한다. https://dspace.mit.edu/entities/publication/f293eab8-f333-46bb-96e8-78900f78fec6 ; https://doi.org/10.1116/1.2101678
3. 단순 중성 반응종 모델이 언제나 우세하다는 주장은 논쟁적이다. Jansen, de Boer, Wieg­erink, Tas, Smulders, Neagu, Elwenspoek(1997), Microelectronic Engineering 35, 45–50은 SF6/O2 수평 트렌치 대조 실험에서 이온 전달을 주요 후보로 해석했다. https://ris.utwente.nl/ws/files/6512468/rie_lag.pdf
4. 고밀도 영역이 항상 느리다는 명제는 실험적으로 거짓이다. 정상/역 microloading의 부호 전환은 관측됐지만 역전의 상세 기구(저자들이 제안한 Si 이온 sputtering 등)는 조건부 해석이다. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf

모델 운영 창의 저장 방법(제안): 장비·가스 혼합·재료·마스크·압력·온도·RF 두 채널·recipe phase·유효 개구율·폭·AR·wall conditioning을 교정 데이터의 범위와 함께 저장한다. 검증 범위 밖이면 OUT_OF_DOMAIN으로 출력하고, 단순 상수값으로 계속 진행하더라도 이를 예측 검증 결과로 보고하지 않는다.

---

## 4. (d) 공개 측정 자료: 패턴 밀도를 독립 변화한 깊이 프로파일

### 4.1 공개 데이터 목록 및 실제 파일·그림 위치

| ID/자료 | 밀도와 폭의 실험 분리 | 측정 및 원시 위치 | 불확도·누락 정보 | 용도 |
|---|---|---|---|---|
| D1 Jensen & Hansen(2002), Inverse Micro-loading Effect in Reactive Ion Etching of Silicon, ECS Plasma Processing XIV, proceedings pp.218–226 (공개 학회 초록) | 15 μm 폭의 측정 트렌치, 국소 부하 5,15,25,35%, 셀 크기 3×3 및 10×10 mm, 유량 두 조건 | Tencor profilometer; 공개 PDF 1쪽 Fig.1–3. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf ; 출판 목차 https://www.electrochem.org/dl/pv/published/2002/PV_2002-17_TOC.pdf | 그래프 error bar는 있음; Fig.2 설명은 웨이퍼 공간 변화가 큰 원인이라고 설명. profiler 모델·교정·표준불확도·정규화 분모의 정확한 정의·식각 시간·point CSV **not found** | 최우선 정상/역 microloading 부호 검증 |
| D2 Sun, Hill, Schmidt, Boning(2004), Characterization and Modeling of Wafer and Die Level Uniformity in DRIE, MRS Symp. Proc. 782, A10.2 | 균일 홀 크기 유지, 홀 간격 변경. wafer loading 0.06,1.1,4.4,17.6%; 동심원 local 10,50,90% | WYKO profilometer; PDF p.3 Fig.2 역식각률, p.4 Fig.3–4 공간 맵, Fig.5–6 다이별 비교. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf | 개별 위치의 원시 절대 깊이표와 WYKO 기기 불확도 **not found**; Fig.6에는 관측 error bar 존재하나 계측기 독립 불확도로 간주 불가 | macroloading, 공간 효과, wafer 위치 구분 |
| D3 Hill et al.(2004), Pattern Density Based Prediction for DRIE, Hilton Head | 별도 밀도 특성화 마스크와 turbopump 레이아웃, 고정 반경 측정 | WYKO; PDF p.3 Fig.3–6(절대 깊이 맵 및 마스크 맵), p.4 Fig.7–8(고정 반경의 위치별 정규화 깊이/률) https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf | 측정 좌표 원본 배열·정확한 장비 불확도·전체 recipe 로그 **not found**; Fig.8은 일부 재적합 | 별도 레이아웃 검증 후보; Fig.8을 순수 holdout으로 쓰지 않음 |
| D4 Yeom et al.(2005), JVST B 23(6), DOI 10.1116/1.2101678 | 국소 10,30,50,80% 구역, 25–200 μm line spacing 및 dummy 영역; 각 구역에 폭 3–1000 μm 트렌치 | Hitachi S-4700 HR-SEM; 원 논문 Fig.4 단면, Fig.7(b) 밀도별 AR–겉보기 식각률, Fig.8(b) bias별 곡선, Table II recipe. https://doi.org/10.1116/1.2101678 ; https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect | SEM scale calibration·깊이 반복 오차·raw CSV·각 주기의 실제 유량/RF 로그 **not found** | AR×밀도 결합·식각 정지의 정성/부분 정량 검증 |
| D5 Abrokwah et al.(2007), Pattern Based Prediction for Plasma Etch, IEEE TSM 20(2), 77–86 | 다양한 line/space 조합; Fig.8은 폭 0.1 μm 고정, Fig.14는 형상/밀도 결합 | Fig.2–3 test layout 및 위치, Fig.8 깊이 대 밀도, Fig.10 크기 효과, Fig.14 측정·예측 비교, Fig.17 여러 die와 pitch. https://doi.org/10.1109/TSM.2007.896638 ; https://www.academia.edu/59576190/Pattern_Based_Prediction_for_Plasma_Etch | 각 구조에서 3점 측정, Fig.14에 평균·범위; 별도 계측기 표준불확도·원시 point table·가스/RF/time 완전 로그 **not found** | 실제 IC에 밀도+AR 구조 적용 가능성; 재현 불완전 |
| D6 Gerlt et al.(2021), Micromachines 12, 542 | 폭에 따른 RIE lag의 비교; 국소 밀도를 독립 변수로 스윕한 전체 depth table은 아님 | Fig.2, Fig.3, supplementary figures. https://www.mdpi.com/2072-666x/12/5/542 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8150727/ | 예시 깊이·각도 및 산포 보고, instrument calibration uncertainty·독립 밀도 raw table **not found** | 보호막 단계 최적화로 ARDE가 바뀐다는 교차 확인 |

### 4.2 D1 그림 판독: 밀도와 폭을 혼동하면 안 되는 사례

Jensen & Hansen의 공개 PDF 1쪽 Fig.2–3은 실제로 열어 그림을 확인했다. 다음 수치는 그래프의 눈금과 마커를 근사 판독한 것으로, 원 저자의 기계 판독 가능한 원시 수치가 아니다. normalized depth를 $d_{\rm norm}$으로 보존하고 원 정규화 분모는 **not found**로 기록한다. 원 데이터 없이 이를 2.5 μm로 곱해 각 위치의 절대 깊이로 확정하지 않는다.

| local load | 고유량 32/8 sccm Fig.2 $d_{\rm norm}$ | 저유량 16/4 sccm Fig.3 center | 저유량 Fig.3 edge |
|---:|---:|---:|---:|
| 0.05 | ≈0.98 | ≈1.05 | ≈1.06 |
| 0.15 | ≈1.005 | ≈1.02 | ≈1.04 |
| 0.25 | ≈1.022 | ≈1.01 | ≈0.99 |
| 0.35 | ≈1.030 | ≈0.974 | ≈0.968 |

출처: Søren Jensen, Ole Hansen(2002), ECS conference abstract Fig.2–3. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf

저자의 본문은 5%→35%에서 대략 5% 규모의 효과를 요약했지만 그림에서는 위치별 차이가 더 크게 보이는 경우도 있다. 따라서 저자 요약과 눈금 근사 수치를 동일한 정밀도로 취급하지 않는다. 그래프의 막대는 실제 표시된 산포이며 Fig.2에서 위치에 따른 재현성 있는 변화가 중요한 원인으로 언급된다. 독립적인 기기 불확도는 **not found**.

이 자료의 의미: 같은 15 μm 개구폭에서 두 유량 조건을 별개로 비교할 수 있어, 패턴 밀도가 깊이에 미치는 부호가 반전될 수 있음을 테스트할 수 있다. 두 레시피의 elapsed time과 절대 깊이가 개별로 공개되지 않아 완전한 단위 시간당 식각률 검증으로 승격하지 않는다. 단조 고갈 모델은 저유량 조건에서 적합 후보이며 고유량 조건에 그대로 적용하면 부호 시험에서 실패한다. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf

### 4.3 D2 그림 판독: 노출 면적의 독립 변화

Sun et al. Fig.2(p. A10.2.3)의 실제 공개 그림을 확인했다. 그래프 가로축은 etchable silicon 면적[cm²], 세로축은 식각률 역수[min/μm]이다.

| mask | 논문 loading | 노출 면적 눈금 근사 (cm²) | 역식각률 근사 (min/μm) | 역수 계산한 평균률(μm/min) |
|---|---:|---:|---:|---:|
| A | 0.06% | 약 0.1(그림 원점 근처; 정확 면적 not found) | 0.42 | 약 2.38 |
| B | 1.1% | 약 2.2 | 0.43 | 약 2.33 |
| C | 4.4% | 약 8 | 0.45 | 약 2.22 |
| D | 17.6% | 약 32 | 0.58 | 약 1.72 |

출처: https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf

이 표는 독립 폭(동일 홀 크기) 및 변화하는 spacing의 저 AR 자료라는 점이 강점이다. 역수 변환과 기울기 계산은 이 보고서에서 수행한 것으로 표준불확도 또는 출판된 수치 테이블을 의미하지 않는다. Fig.3의 정규화는 각 wafer map의 최대 식각률을 분모로 하므로 서로 다른 wafer 사이의 절대 식각률 차이는 Fig.2에서 평가한다.

### 4.4 D3/D4/D5: 실제 형상·공간 자료의 상세 이용법

**D3:** Hill의 turbopump는 Fig.4 절대 깊이 지도에서 약 250–268 μm 범위를 보였고, 저자는 6.7% 변화로 보고했다. 이 값의 분모를 본 보고서 평균값 분모 $U_{\rm pp}$와 동일하다고 가정하지 않는다. Fig.5는 마스크 밀도 맵, Fig.6은 예측 결과다. Fig.8은 실제 위치별 정규화 자료와 예측을 비교하지만 $\alpha$를 해당 자료에 적합했으므로 0.087% 정규화 RMS를 독립 검증 오차로 인용하지 않는다. Fig.4–6의 별도 레이아웃 결과가 더 적절한 검증 후보이다. 출처: https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf

**D4:** Yeom 논문의 고정 180분 실험은 여러 폭을 한 웨이퍼에서 식각하고 단면 SEM으로 종횡비를 얻었다. Fig.7(b)의 점은 동일 트렌치의 연속 시간 기록이 아니라 여러 초기 폭에서 얻은 점이다. 따라서 AR 곡선을 동일 폭의 $h(t)$ 시계열로 변환하여 사용하면 안 된다. 개별 폭과 AR을 대응할 수 있는 Fig.4, Fig.9의 표기를 우선 이용하고, 폭 대응이 확인되는 점만 $h=a w$로 복원한다. 절대 깊이 point table은 **not found**. https://doi.org/10.1116/1.2101678 ; https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect

**D5:** Abrokwah 논문에서 feature-only 적합은 7.3% RMS, 밀도-only의 0.1 μm 구조 부분 적합은 4.5% RMS, 통합 적합은 3점 평균에 대해 2% RMS, 개별 자료점 전체에 대해 4.4% RMS로 보고되었다. 서로 다른 분모·대상으로 계산한 점에 주의한다. 이는 모델이 사용한 자료의 적합 결과이며 새로운 레이아웃·레시피에 대한 독립 합격률이 아니다. Fig.14의 3개 측정점 범위도 계측 불확도를 독립적으로 산정한 값과 다르다. https://doi.org/10.1109/TSM.2007.896638 ; https://www.academia.edu/59576190/Pattern_Based_Prediction_for_Plasma_Etch

### 4.5 계측 불확도: 원 논문에 없으면 어떻게 처리하는가

ISO 12179:2026(2026년 5월 제3판)은 접촉식 표면 프로파일 측정기 교정에 관한 국제표준이다. 2021판이 대체되었으므로 신규 계측 계약은 현재 판의 적용 가능성을 확인한다. https://www.iso.org/standard/86679.html ; https://www.iso.org/standard/72758.html

NIST의 stylus profilometer 안내는 traceable step height 표준 및 tip geometry의 중요성을 보여 준다. https://www.nist.gov/laboratories/tools-instruments/stylus-profilometer

NIST SP 260-249(2024)는 SRM 2323 step-height 표준의 인증에서 반복성·재현성과 높이 비선형성 등을 분리한다. 그 인증값의 불확도는 연구에 쓰인 Tencor, WYKO 또는 SEM의 불확도가 아니다. https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-249.pdf

본 엔진용 깊이 관측의 불확도 예산(제안; 독립 항일 때):

$$
u_h^2=u_{\rm scale}^2+u_{\rm ref}^2+u_{\rm rep}^2+
u_{\rm position}^2+u_{\rm geometry}^2+u_{\rm processing}^2,
\qquad U_h=k_{\rm cov}u_h.
\tag{18}
$$

모든 $u$의 단위는 깊이와 동일한 μm 또는 nm. $u_{\rm scale}$은 수직 스케일 교정, $u_{\rm ref}$는 기준면, $u_{\rm rep}$는 반복 측정, $u_{\rm position}$은 위치 재현성, $u_{\rm geometry}$는 tip 접근/SEM tilt/형상 보정, $u_{\rm processing}$은 이미지 처리/평균화 영향이다. $k_{\rm cov}$는 무차원 포함인자. 공분산이 있으면 추가하고, 여러 위치의 물리적 편차와 같은 위치를 반복 계측한 오차를 구별한다.

공개 그림만 쓸 때는 $u_{\rm digit}$라는 추가 판독 불확도를 따로 계산한다. 예를 들어 축 위치를 보정한 뒤 두 작업자가 반복 판독하고 그 차이 및 해상도를 기록한다. 원 계측기 불확도가 없는 상태에서 그림 판독 불확도만으로 총 계측 불확도를 완성하지 않는다. 절대 측정 불확도 **not found**인 D1–D5는 조건부 검증 자료로 유지한다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012

---

## 5. (e) 보류(held-out) 검증 사례 및 사전 합격 기준

### 5.1 공개 논문을 이용하는 후향적 검증 H-PUBLIC

H-PUBLIC-1은 Sun Fig.2의 일부 density 수준에서 M0 계수를 고정하고 남겨 둔 mask에서 역식각률 또는 평균 깊이 증가율을 예측하는 회귀 검증이다. 동일 홀 폭·낮은 AR을 이용할 수 있다. 다만 본 조사에서는 Fig.2의 모든 결과를 이미 읽었으므로 이 보고서 자체의 진정한 blind 검증이 아니다. 추후 구현자가 원문 결과를 보지 않고 독립적으로 코드를 동결한 다음 평가하거나, 별도 실험 데이터를 확보해야 한다. 정확한 gas/RF/time 이력과 원본 깊이 배열도 **not found**다. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf

H-PUBLIC-2는 Hill의 별도 turbopump 레이아웃을 사용한다. 공개 입력은 아래와 같다.

| 항목 | 논문 공개 입력 |
|---|---|
| 장비 | STS ICP |
| SF6 식각 단계 | 105 sccm, platen 100 W, coil 750 W |
| C4F8 보호막 단계 | 40 sccm, platen 60 W, coil 600 W |
| APC / trip | 75° / 94 mTorr 상한 |
| 총 경과 및 회전 | 90 min, 90°씩 4회 회전 보고. 정확한 회전 시점/phase duration **not found** |
| 레이아웃 | Fig.5, global loading 4.4%, 다이 측정 위치 Fig.7 |
| 예측 관측량 | Fig.4의 깊이 맵[μm], 또는 Fig.6과 동일 정의의 정규화률 |
| 독립성 제한 | 보정 마스크와 별도 레이아웃이지만 Fig.8의 진폭 재적합은 보류 평가에서 제외. 원시 좌표 배열·실측 입력 이력·instrument uncertainty **not found** |

출처: https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf

H-PUBLIC-3은 Jensen의 정상 microloading으로 교정한 M1에 대해 다른 유량의 역 microloading 부호를 진단하는 모델 형태의 스트레스 시험이다. 이는 일부 조건에서 모델이 실패하는지를 드러내는 것이 목적이며, 서로 다른 레시피에서 정상 고갈 계수를 그대로 쓰는 정확도 보증 시험이 아니다. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf

### 5.2 실제 사전등록 검증 H-NEW-1 (새 실험, 아직 실행하지 않음)

완전한 공개 입력 이력이 부족하므로 독립적인 신규 검증을 제안한다. Yeom et al.(2005)의 공개 Table II를 참조하여 입력을 구체화하되, 새 장비에서 그대로 안전하거나 최적이라고 주장하지 않는다. 장비 담당자가 승인한 실험 범위 안에서만 실행한다. 설계 숫자는 문헌의 검증된 합격값이 아니라 새 실험의 명시적 선택이다.

| 입력 | deposition D | etch E |
|---|---:|---:|
| 단계 명목 시간(s) | 5 | 7 |
| SF6 (sccm) | 1 | 100 |
| C4F8 (sccm) | 70 | 4 |
| Ar (sccm) | 40 | 40 |
| 기판 electrode RF(W) | 0 | 6 |
| coil RF(W) | 850 | 850 |
| 챔버 pressure(mTorr) | 22 | 24 |

원 레시피 근거: Yeom, Wu, Selby, Shannon(2005), Table II, https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect ; https://doi.org/10.1116/1.2101678

원문의 Table I 시뮬레이션 주기 설정은 16.7 s를 보고하는 반면 Table II의 명목 phase는 5 s와 7 s이다. 두 값을 억지로 동일하게 처리하지 않는다. H-NEW-1에서는 아래 명목 입력을 제안하되 실측 timestamp로 모든 dwell·switch·pause를 포함해 실제 입력 이력을 새로 확보한다.

| 요소 | 사전 등록할 값 또는 절차 |
|---|---|
| material | Si, 동일 lot 및 동일 mask 재료/두께; 실제 값은 실험 계획서 및 초기 측정에 고정 |
| 형상 | 긴 트렌치. calibration: 폭 15, 30, 100 μm; holdout: 20 μm의 새로운 폭. 이 값들은 시험 설계이며 문헌 계수 범위 아님 |
| 밀도 | calibration local f=0.10,0.30,0.50,0.80; holdout f=0.20,0.40,0.60. dummy 면적과 주변 셀 크기를 바꿔 독립적인 고정 폭 모니터 확보 |
| global load | calibration과 holdout 모두 동일한 $F_{\rm W}$가 되도록 dummy mask 면적을 계산하고 기록; 설계 예시 0.10, 실제 값 사전 확정 |
| 위치 | 동일 위치 비교 및 위치 swap/mirror; 동일 run의 교차 영역 간 공유 농도 고려; 웨이퍼/lot 단위로 보류 분할 |
| 명목 시간 이력 | $t=0$ 초기 depth 및 상태 기록. 5 s D와 7 s E의 순서로 300개의 명목 주기(3600 s); 전환 시간이 있으면 wall-clock와 active time을 함께 보존. 초기 pump/purge/conditioning은 별도 로그 |
| 추가 이력 | 매 단계 실제 MFC, source/bias forward/reflected, pressure, 척 온도, 가능하면 self-bias 및 반응종 진단. 가스 표준상태·센서 교정 ID 포함 |
| 예측값 | 세 holdout 밀도의 20 μm 트렌치 최종 절대 깊이 $h^{\rm pred}_i$ [μm]와 동일 폭의 $\Delta h^{\rm pred}_{ij}$ [μm]; 보조로 잔막 여부와 평균 etch rate |
| 참값 | 봉인된 holdout wafer의 독립 측정자가 좌표별 SEM/적합한 광학·접촉 프로파일 측정. 마스크 제거/보호막 처리 조건 고정. 독립 교정과 반복측정 포함 |
| 데이터 분할 | 계수 보정용 wafer와 validation wafer를 물리적으로 분리; holdout의 일부 깊이·요약값도 동결 전 열람 금지. 파일 해시·모델 버전·입력 해시·metric 및 tolerance 등록 |
| 상태 | 사전 계획 제안, 실행·합격 판정 **not found**. 실제 장비/사용 목적 및 공정 규격에 따른 승인 필요 |

밀도 독립 실험과 전환 조건에 대한 근거: https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf ; https://doi.org/10.1116/1.2101678 ; https://doi.org/10.1109/TSM.2007.896638 ; https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards

참고: 이 계획에서 local f는 고정 모니터 폭을 기준으로 주변의 추가 dummy 개구를 조정하는 변수이다. 단순히 pitch만 고정하고 폭을 바꾸어 밀도와 AR을 함께 바꾸지 않는다. 웨이퍼 전체 밀도를 맞추더라도 주변 배치가 달라질 수 있으므로 전체 mask map을 입력으로 보존한다.

### 5.3 오차 지표 및 분모

측정이 완료된 보류 관측 위치 또는 사전 정의한 구조 평균의 수를 $N$이라 하고, 위치 $i$의 모델 깊이 $\hat h_i$와 측정 깊이 $h_i$를 모두 μm 단위로 맞춘다.

$$
e_i=\hat h_i-h_i,\quad
{\rm Bias}=\frac1N\sum_i e_i,\quad
{\rm MAE}=\frac1N\sum_i|e_i|,
$$

$$
{\rm RMSE}=\sqrt{\frac1N\sum_i e_i^2},\quad
E_{\max}=\max_i|e_i|.
\tag{19}
$$

모두 μm. $N$은 사전 지정된 유효 독립 구조 수(반복 판독 수가 아님). 결측 및 식각 중지점은 따로 보고한다. 예측 오류 때문에 제외할 수 없으며, 제외 규칙은 검증 전 동결한다.

$$
{\rm NRMSE}_{h_{\rm target}}=100\frac{{\rm RMSE}}{h_{\rm target}},\qquad
e_{\Delta,ij}=(\hat h_i-\hat h_j)-(h_i-h_j).
\tag{20}
$$

NRMSE의 분모는 사전 지정한 양의 목표 깊이 $h_{\rm target}$ [μm]이며 단위는 %. 실험에서 관측된 최대/평균 깊이를 사후에 골라 분모로 사용하지 않는다. $e_{\Delta,ij}$는 μm이며, 공통 오프셋 때문에 밀도별 차이가 가려지는 것을 방지한다. 짝비교는 동일 폭, 동일 run 및 사전 지정한 지역 조합에 대해서 수행한다.

밀도 효과 부호 검사에서는 차이가 측정 불확도와 판별 한계보다 작으면 방향성 미확정으로 분류한다. 관측 차이가 명확한데 예측 부호가 반대이면 해당 운전 창의 단조 고갈 가정을 기각한다. 지표와 규칙은 본 보고서의 제안이다. 비교 오류와 검증 불확도의 구별에 관한 일반 기준: NIST IR 8298(2020), https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf ; https://doi.org/10.59161/JCGM106-2012

### 5.4 합격 허용오차를 결과 열람 전에 선택하는 절차

사용 목적이 게임의 상대 변화 표시인지, 현장 recipe setpoint 추천인지, 다음 공정의 품질 규격에 연결되는지 지정되지 않았다. 제조 제품의 실제 깊이 허용차 및 위험 수준은 **not found**. 그러므로 범용 1%, 5% 등의 합격치를 주장할 근거는 없다. 문헌의 적합 RMS를 허용차로 복사하지 않는다.

권고하는 결정 순서:

1. 다음 공정이 허용하는 depth budget $\delta_{\rm product}$ [μm]를 공정 책임자에게서 정한다. 모델 오차에 배정할 공차 $\delta_{\rm model}$ 및 밀도 간 차이 허용오차 $\delta_\Delta$를 결과와 무관하게 고정한다.
2. 교정 기록, 독립 반복측정, calibration 파라미터의 공분산, 입력 불확도, 시간·공간 이산화 오차로 $u_{\rm exp},u_{\rm input},u_{\rm num}$ [μm]를 산정한다. 검증 오차를 불확도 안에 다시 포함해 이중 계산하지 않는다.
3. 독립 항이라는 가정에서는 $u_{\rm val}=\sqrt{u_{\rm exp}^2+u_{\rm input}^2+u_{\rm num}^2}$, $U_{\rm val}=k_{\rm cov}u_{\rm val}$. 상관이 있으면 공분산 사용. coverage rule과 동시 비교 방식은 사전 확정.
4. 보수적인 영역별 승인 예: $|e_i|+U_{{\rm val},i}\le\delta_{\rm model}$ 그리고 $|e_{\Delta,ij}|+U_{\Delta,ij}\le\delta_\Delta$. 모두 충족하면 정의된 범위에 한해 pass. $|e_i|-U_{{\rm val},i}>\delta_{\rm model}$이면 fail; 그 사이면 inconclusive.
5. 사전 확정한 RMSE, bias 및 최대 오차 기준도 동시에 평가한다. 모델 구분에 필요한 밀도 효과가 불확도보다 작으면 정확도 부족 또는 계측력 부족을 구별하며 무조건 pass하지 않는다.

출처: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 ; NIST IR 8298 https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf. 위 pass/fail 수식은 이 자료들의 불확도 및 의사결정 원칙에서 착안한 프로젝트 계약 제안이지 ASME/ISO가 식각에 대해 지정한 합격식은 아니다.

가상의 계약 예: 제품 요구 허용차가 ±5 μm이고 그중 모델에 2 μm를 배정했다면 $\delta_{\rm model}=2$ μm, 검증 확장 불확도를 0.5 μm 이하로 확보하도록 먼저 실험을 설계할 수 있다. 이 숫자들은 설명을 위한 가정일 뿐, 실제 프로젝트나 문헌의 공정 기준이 아니다. 예측값을 이미 확인한 후 tolerance를 넓혀 통과시키는 것은 금지한다.

### 5.5 소프트웨어 수치 검증(물리 검증과 별도)

| 테스트 | 기대 결과 |
|---|---|
| V-01 균일 개구율 | 모든 영역의 $f_{\rm eff}=F_{\rm W}$, 같은 폭·같은 위치 조건에서 동일 깊이 |
| V-02 고정 AR, 증가한 개구율 | 중성 제한 M0/M1에서 깊이 비증가, 역로딩 데이터를 이 모델로 설명하지 못하면 구조적 실패 표시 |
| V-03 고정 밀도, 다른 폭 | 식 (9) 및 동일 초기 깊이에서는 좁은 폭이 깊이 증가에 따라 전달 제한을 더 받음 |
| V-04 영 반응종 생성/식각 비활성 | 농도가 물질수지에 맞게 감소하고 inactive phase의 목표층 깊이 불변 |
| V-05 물질수지 | 생성량−벽/배출 손실−표면 소비량−재고 변화 잔차를 집계; 농도·깊이 음수 금지 |
| V-06 시간 수렴 | 시간간격 절반 시험에서 사전 배정한 수치 오차 budget 만족; 식 (15)의 해석해와 비교 |
| V-07 보호막 차단 | 식 (11)에서 $t_{\rm clear}\ge t_E$이면 Si 깊이 증가 0 |
| V-08 상태 복원 | 동일 입력 이력에서 중간 snapshot 이후 재실행한 깊이, 농도, phase 일치 |
| V-09 종점 | 목표층 소진 시 해당 반응종 소비면적 갱신 또는 하부층 전환 |
| V-10 단위 변환 | nm↔μm↔m, sccm↔mol/s, Pa↔mTorr, s↔min 변환 전후 물리 결과 일치 |

이 표의 기대 결과는 제안 수식의 내부 검증 계약이다. 실제 wafer 측정과의 검증이 아니다. 설계 근거: https://doi.org/10.1116/1.2101678 ; https://doi.org/10.1063/1.101937 ; https://mtlsites.mit.edu/annual_reports/2010/a-computationally-simple-wafer-to-feature-scale-model-of-etch-rate-variation-in-deep-reactive-ion-etching/

---

## 6. 근거의 확립 정도와 연구 라이브러리 등록 방안

| 분류 | 판정 | 근거 |
|---|---|---|
| 확립 | 패턴 밀도와 종횡비를 분리하는 개념; 두 요인의 영향을 실험적으로 관측 | https://doi.org/10.1116/1.586180 ; https://doi.org/10.1109/TSM.2007.896638 |
| 확립(조건부) | 저 AR·특정 장비에서 노출 면적 증가에 따른 역식각률 증가 | https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf |
| 일반 관행 | 기체별 유량 교정, forward/reflected RF·레시피 로그, depth 계측 추적성 | https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://doi.org/10.3390/coatings11091025 ; https://www.iso.org/standard/86679.html |
| 조건부 모형 | 중성 전달 확률을 etch rate에 곱하는 모형; 측벽 무반응 등 전제 필요 | https://doi.org/10.1063/1.101937 ; https://doi.org/10.1149/2.006405ssl |
| 논쟁/조건부 | 어떤 기구가 지배적인지, SF6의 반응 수율, 역 microloading의 원인 | https://ris.utwente.nl/ws/files/6512468/rie_lag.pdf ; https://doi.org/10.1116/1.4983922 ; https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf |
| 미확립 | 임의 공정에 적용하는 보편적 $B_A,B_L,S$ 및 RF/유량 지수, 고정된 최대 AR | **not found**; 관련 한계 https://doi.org/10.1116/1.2101678 ; https://doi.org/10.1016/j.vacuum.2022.111326 |

### 6.1 모델 등록 구조(제안)

모델 ID 예시: S105-ETCH-DEPTH-DEPLETION-ARDE-v1. 공통 물리 연산은 공급-소비 수지, 공간 전달, 형상 전달, 표면 반응, 물리 시간 적분으로 분리하고, 재료별 어댑터가 식각 chemistry 및 교정 자료를 공급한다.

저장 필드:
- inputs: material stack, mask map, open fraction denominator, feature geometry, tool ID, recipe history, initial states, calibration set.
- parameters: symbol, numeric value, SI unit, source URL, figure/table locator, source measurement condition, evidence type (independent/derived/fitted/assumed), uncertainty, validity envelope.
- states: radical number density, feature depth, active area, optional polymer thickness and mask state, phase/event time.
- outputs: absolute depth map, average/instantaneous etch rate, density contrast, residual thickness, stopped/inactive status, numerical residual, out-of-domain flags.
- validation: train/holdout run IDs, raw measurement file hash, frozen prediction hash, input history hash, uncertainty, error units/denominators, tolerance contract, pass/fail/inconclusive.

근거: https://mtlsites.mit.edu/annual_reports/2010/a-computationally-simple-wafer-to-feature-scale-model-of-etch-rate-variation-in-deep-reactive-ion-etching/ ; https://doi.org/10.1109/TSM.2007.896638 ; https://doi.org/10.59161/JCGM100-2008E

### 6.2 관련 문헌 및 열람 한계

| 참고문헌 | URL 및 열람 범위 |
|---|---|
| C. J. Mogab, 1977, J. Electrochem. Soc. 124, 1262–1268, The Loading Effect in Plasma Etching | https://doi.org/10.1149/1.2133542 ; https://jglobal.jst.go.jp/en/detail?JGLOBAL_ID=201002016572130238 — 원 논문 전문 접근 실패; 서지 및 후속 실험에서 확인, 독립 SI 수식 유도 |
| J. W. Coburn, H. F. Winters, 1989, Applied Physics Letters 55, 2730–2732 | https://doi.org/10.1063/1.101937 — 저자 기관 초록 및 후속 원문에서 방정식 확인 |
| R. A. Gottscho, C. W. Jurgensen, D. J. Vitkavage, 1992, JVST B 10, 2133–2147 | https://doi.org/10.1116/1.586180 ; https://cir.nii.ac.jp/crid/1363951793902745728 — 초록·서지 확인 |
| H. Jansen et al., 1997, Microelectronic Engineering 35, 45–50 | https://ris.utwente.nl/ws/files/6512468/rie_lag.pdf — 공개 원문 확인 |
| S. Jensen, O. Hansen, 2002, ECS Plasma Processing XIV, 218–226 | https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf — 공개 학회 초록 및 Fig.1–3 원 화면 확인; proceedings 전체 본문 not found |
| H. Sun, T. Hill, M. Schmidt, D. Boning, 2004, MRS Symposium Proceedings 782 A10.2 | https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf — 공개 원문 및 Fig.2 화면 확인 |
| T. F. Hill, H. Sun, H. K. Taylor, M. A. Schmidt, D. S. Boning, 2004, Hilton Head conference | https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf — 공개 원문 및 Fig.3–6 화면 확인 |
| J. Yeom, Y. Wu, J. C. Selby, M. A. Shannon, 2005, JVST B 23(6) | https://doi.org/10.1116/1.2101678 ; https://www.academia.edu/15179396/Maximum_achievable_aspect_ratio_in_deep_reactive_ion_etching_of_silicon_due_to_aspect_ratio_dependent_transport_and_the_microloading_effect — 공개 원문 텍스트의 Eq., Table I–II, figure captions 확인; 원 SEM 좌표 수치표 not found |
| H. K. Taylor, H. Sun, T. F. Hill, A. Farahanchi, D. S. Boning, 2006, J. Electrochem. Soc. 153, C575–C585 | https://doi.org/10.1149/1.2209570 — 서지 확인; 별도의 공개 선행 원문을 주요 증거로 사용 |
| K. O. Abrokwah, P. R. Chidambaram, D. S. Boning, 2007, IEEE TSM 20(2), 77–86 | https://doi.org/10.1109/TSM.2007.896638 ; https://www.academia.edu/59576190/Pattern_Based_Prediction_for_Plasma_Etch ; https://www.researchgate.net/publication/3284298_Pattern_Based_Prediction_for_Plasma_Etch — 공개 원고·원문 텍스트 확인 |
| A. Farahanchi, 2009, MIT M.Eng. thesis | https://dspace.mit.edu/entities/publication/ecb1c26c-fec0-44ff-ace1-3e9336f15d98 — 저장소 서지·초록 확인, 본문 직접 열람 실패 |
| J. O. Díaz, 2010, MIT M.Eng. thesis | https://dspace.mit.edu/entities/publication/f293eab8-f333-46bb-96e8-78900f78fec6 ; https://mtlsites.mit.edu/annual_reports/2010/a-computationally-simple-wafer-to-feature-scale-model-of-etch-rate-variation-in-deep-reactive-ion-etching/ — 기관 초록·연구실 보고 확인 |
| L. Meng, J. Li, C. Zhao, J. Yan, 2014, ECS Solid State Letters 3, Q25–Q27 | https://doi.org/10.1149/2.006405ssl ; https://www.researchgate.net/publication/274542481_Aspect_Ratio_Dependent_Analytic_Model_and_Application_in_Deep_Silicon_Etch — 공개 검색 본문 및 Eq.(1) 확인, 페이지 직접 열람 실패 |
| D. L. Flamm, V. M. Donnelly, J. A. Mucha, 1981, J. Appl. Phys. 52, 3633–3639 | https://doi.org/10.1063/1.329098 — 출판사 초록의 rate law 확인 |
| V. M. Donnelly, 2017, JVST A 35, 05C202 | https://doi.org/10.1116/1.4983922 — 출판사 본문 발췌 확인, 서로 다른 반응확률 정의 및 연구 간 논쟁 |
| M. S. Gerlt, N. F. Läubli, M. Manser, B. J. Nelson, J. Dual, 2021, Micromachines 12, 542 | https://doi.org/10.3390/mi12050542 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8150727/ — 공개 논문 본문 검색 및 figure 설명 확인 |
| Y.-H. Kim, J.-H. Cho, J.-S. Kim, J.-B. Park, D.-C. Kim, Y.-W. Kim, 2021, Coatings 11, 1025 | https://doi.org/10.3390/coatings11091025 — 출판사 초록·계측 구성 발췌 확인 |
| M. Rudenko, V. Kuzmenko, A. Miakonkikh, V. Lukichev, 2022, Vacuum 204, 111326 | https://doi.org/10.1016/j.vacuum.2022.111326 ; https://www.sciencedirect.com/science/article/abs/pii/S0042207X22004493 — 출판사 초록·결과·수치 발췌, 전문 열람 제한 |
| NIST, gas flow standards 및 semiconductor RoR 연구 | https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://www.nist.gov/pml/sensor-science/fluid-metrology/research-updates-gas-flow-semiconductor-manufacturing |
| ISO 12179:2026; JCGM 100:2008 및 106:2012; NIST IR 8298 | https://www.iso.org/standard/86679.html ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf |

공개 연구 그림의 원시 CSV를 확보한 것은 아니다. 그림 판독치에는 '~', '약', '≈'를 표시했으며 원 저자의 error bar를 기기 calibration uncertainty로 재해석하지 않았다. 일부 전문·원 PDF 화면 접근 오류 때문에 확인 가능한 초록, 공개 학술기관 보고서, 저자 원고를 구분해 사용하였다. 독립 holdout은 실험 계획으로 명시했고 수행하지 않았다.

## 7. 최종 권고–근거 URL 대응표

| ID | 추천 사항 | 판정 | 지원하는 원 출처 URL |
|---|---|---|---|
| S105-R01 | global open area, local density, AR을 별도 변수로 저장 | 구조 채택 | https://doi.org/10.1116/1.586180 ; https://doi.org/10.1109/TSM.2007.896638 |
| S105-R02 | MFC 실측, 기준상태, gas identity, 소스/바이어스 전력 및 stage timestamp 계측 | 계측 계약 채택 | https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://www.nist.gov/pml/sensor-science/fluid-metrology/research-updates-gas-flow-semiconductor-manufacturing ; https://doi.org/10.3390/coatings11091025 |
| S105-R03 | 저 AR 정상 고갈에서 Mogab형 공급–소비 물질수지 및 역식각률 검증 | 조건부 채택 | https://doi.org/10.1149/1.2133542 ; https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf |
| S105-R04 | 영역 주변의 공간적 유효 개구율 커널 또는 보존형 유한체적 교환 적용 | 조건부 채택, 커널 독립 보정 필요 | https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf ; https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf |
| S105-R05 | Coburn–Winters형 전달확률과 깊이의 매 시간 재계산 | 조건부 채택 | https://doi.org/10.1063/1.101937 ; https://doi.org/10.1149/2.006405ssl ; https://doi.org/10.1109/TSM.2007.896638 |
| S105-R06 | 고 AR/Bosch에서 잔류 폴리머 및 이온–중성종 결합 상태 추가 | 확장 모델 후보 | https://doi.org/10.1116/1.2101678 ; https://doi.org/10.3390/mi12050542 |
| S105-R07 | 중성 반응률과 Si/F 수율의 정의를 구분하고 장비별 독립 계측 | 필수, 범용 계수 채택 보류 | https://doi.org/10.1063/1.329098 ; https://doi.org/10.1116/1.4983922 ; https://doi.org/10.1016/j.vacuum.2022.111326 |
| S105-R08 | 저유량 정상 로딩과 고유량 역로딩을 독립 스트레스 테스트로 등록 | 필수 실패 검증 | https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf ; https://ris.utwente.nl/ws/files/6512468/rie_lag.pdf |
| S105-R09 | Sun Fig.2, Hill Fig.4–6, Yeom Fig.4/7/8, Abrokwah Fig.8/14의 공개 데이터를 각각 증거 유형에 맞게 사용 | 그림 기반 부분 검증, 완전 raw data not found | https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf ; https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf ; https://doi.org/10.1116/1.2101678 ; https://doi.org/10.1109/TSM.2007.896638 |
| S105-R10 | 계측기의 step-height 교정과 관측 불확도 예산을 보존 | 필수 | https://www.iso.org/standard/86679.html ; https://www.nist.gov/laboratories/tools-instruments/stylus-profilometer ; https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-249.pdf ; https://doi.org/10.59161/JCGM100-2008E |
| S105-R11 | 공유 반응종 상태와 형상별 깊이를 시간적으로 결합, 분할 적분 및 상태 복원 | 엔진 구현 권고 | https://mtlsites.mit.edu/annual_reports/2010/a-computationally-simple-wafer-to-feature-scale-model-of-etch-rate-variation-in-deep-reactive-ion-etching/ ; https://dspace.mit.edu/entities/publication/f293eab8-f333-46bb-96e8-78900f78fec6 |
| S105-R12 | 미열람 신규 wafer를 보류하고 μm 절대 오차 및 밀도 대비 오차, 사용 목적에서 사전 선택한 tolerance로 합격 판정 | 검증 계약 채택; 실제 결과 not found | https://doi.org/10.59161/JCGM106-2012 ; https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf ; https://doi.org/10.59161/JCGM100-2008E |
