---
id: S109-webgpt
question_id: S109
domain: semiconductor-processes
source: webgpt
title: 이온 주입의 누적 선량과 깊이 분포
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ION_IMPLANT 행의 공정 모델·실측 연결 한계
---
# S109 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S109 연구 보고서 — 이온 주입의 도펀트 선량과 투영 깊이 축약 물리 모델

- 조사일: 2026-11-28
- 대상: 반도체 전공정 이온 주입(ion implantation), 주입 직후(as-implanted) 화학적 도펀트 분포
- 목적: 이산시간 제조 시뮬레이터에서 계측 가능한 입력을 물질 상태 변화로 변환하고, 독립 실측으로 검증할 수 있는 최소 모델을 선정한다.
- 방법: 일반 웹 검색으로 원 논문, 대학 공개 원문, NIST/NBS 인증서와 기술 보고서, ISO 공식 공개 초록을 조사했다. 본문 접근 제한이 있는 논문은 공개 초록 수준으로 명시했다. Deep Research는 사용하지 않았다.
- 판정 표기: **[확립]** 물리 법칙·정의 또는 직접 확인된 실측 사실 / **[관행]** 공정·계측·시뮬레이션의 일반적인 방법(해당 출처의 적용 조건 내) / **[조건부·논쟁]** 모델 선택, 측정 편향, 외삽 등 불확실하거나 조건에 따라 달라지는 주장 / **[제안]** TAKT 구현·검증 설계이며 문헌 표준이나 검증 성적이 아님. 요청된 근거를 확보하지 못한 항목은 **not found**로 표시한다.

## 0. 결론 및 채택 판정

**추천: 전하량 보존 기반 선량 적산기 + 종별·에너지별 투영 깊이 및 straggle 조회표 + 정규화된 1차원 깊이 분포 커널.** 낮은 채널링과 변화가 작은 재료 상태에서는 Gaussian을 최소 구현으로 두고, 비대칭 깊이 분포에는 Pearson 계열, 결정 채널링과 손상 이력에는 dual-Pearson 또는 검증된 실측/결정 BCA(binary collision approximation) 커널을 사용한다. Gaussian은 범용 정답이 아니라 계산이 간단한 후보이다. 실제 Si 고에너지 주입에서는 평균 깊이가 맞아도 straggle과 꼬리가 틀릴 수 있다. 근거: Lindhard, Scharff, Schiøtt(1963), https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-33-14.pdf ; Oosterhoff(1988), https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf ; Tasch, Shin, Park(1989), https://doi.org/10.1149/1.2096748 ; Ziegler, Ziegler, Biersack(2010), https://doi.org/10.1016/j.nimb.2010.02.091 .

| 구성 | 판정 | 적용 |
|---|---|---|
| 전하→입사 선량 | 채택 권고 | 단일 전하 상태별 보정된 입사 이온 전류 적분 |
| 입사→잔류 선량 | 조건부 채택 | 독립 측정된 잔류율 또는 검증된 공정별 계산, 미확인 시 불확실 상태 |
| 1D Gaussian | 제한 채택 | 대칭 근사, 무작위 산란 지배, 평탄 단일층; 꼬리 예측 보장 금지 |
| Pearson/실측 커널 | 우선 확장 | 화학 농도 비대칭·고차 모멘트 표현 |
| dual-Pearson | 조건부 확장 | 결정 방향·선량·손상에 따른 채널링 분율이 실측으로 확보된 조건 |
| 결정 BCA/MC | 오프라인 고정밀 경로 | 채널링, 재료 경계, 마스크 에지, 손상 변화 등 |
| 전기적 활성 농도·접합 깊이 | 별도 공정 | 활성화/확산/클러스터링을 주입 직후 모델과 분리 |

표는 설계 권고이다. 근거: https://doi.org/10.1039/C4AN02316A ; https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://doi.org/10.1149/1.2096748 ; https://doi.org/10.1016/0168-583X(87)90875-5 ; https://ris.utwente.nl/ws/files/6562688/Vos86defect.pdf .

### 0.1 조사 범위와 가정

우선 평탄한 Si 웨이퍼의 B, P, As 단원자 이온을 대상으로 한다. 웨이퍼 표면 법선 방향 깊이 x를 기준으로 하고, 실제 계측된 에너지·전하 상태·온도·tilt/twist가 존재한다는 것을 구현상의 전제로 삼는다. 반사·스퍼터링·마스크 투과·잔류 도펀트 손실을 무시하는 선택은 명시적으로 검증된 경우에만 허용한다. 후공정 열처리, 활성화, 소자 전기적 특성 예측은 범위 밖이다. NIST는 주입된 화학 원자의 잔류 선량과 SIMS 깊이 정보를 별도로 제공하며, Vos 등의 실험은 열처리 전후 분포가 달라질 수 있음을 보여준다. https://tsapps.nist.gov/srmext/certificates/2134.pdf ; https://ris.utwente.nl/ws/files/6562688/Vos86defect.pdf .

본 보고서의 제안값, 예시 수치, 코드 구조는 새로 선정한 설계 가정이며 실제 장비 사양이나 프로젝트에서 승인된 판정 계약이 아니다. 특히 공정 라이브러리에 등록하는 것과 독립 정확도 합격은 구분한다.

## 1. (a) 공정 경계와 입력·출력 계측

### 1.1 물질 경계

[제안] 시작 상태는 준비된 웨이퍼의 층 구조, 기존 도펀트 농도, 결정 방향, 기존 손상 상태이다. 종료 상태는 빔 차단 직후의 화학 도펀트 깊이 농도, 잔류 선량, 깊이 모멘트, 손상 상태 및 유효 영역 플래그이다. 장비 내 가속·분석·스캔은 입력 계측으로 표현한다. 전기적 활성화는 후속 열처리 모델의 책임으로 둔다. 근거: https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf ; https://ris.utwente.nl/ws/files/6562688/Vos86defect.pdf .

### 1.2 입력 및 계측 계약

| 물리량 | 기호·단위 | 계측 또는 저장 방법 | 근거 URL |
|---|---|---|---|
| 이온 빔 전류 | I_s(t), A=C/s | 웨이퍼 입사량과 대응시킨 Faraday cup, 전류계 및 전하 적분기. 빔 펄스와 스캔 구간 적분, 영점·누설·이차전하 억제 확인 | https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf ; https://doi.org/10.1039/C4AN02316A |
| 전하 상태 | z_s, 무차원 정수 | 질량/전하 분석자와 종별 빔 선택 기록, 가속 후 전하 교환 여부 확인. 단순히 B라서 +1이라고 가정하지 않음 | https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf |
| 종/동위원소 | s, m_s (u 또는 kg) | 분석 자석의 교정된 m/q 선택과 레시피, 동위원소 분리 및 후단 확인 | https://doi.org/10.1039/C4AN02316A ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf |
| 이온 운동에너지 | E_s, keV/ion | 교정된 가속 전압, 전하 상태, 추출/가속/감속 단계, 표면 도달 에너지. 설정값과 실제값 분리 | https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-71.pdf ; https://tsapps.nist.gov/srmext/certificates/2133.pdf |
| 스캔 면적 | A_scan, cm² | 웨이퍼 면상 실제 빔 조사 영역, overscan/빔 밖 손실 구분; cup 위치·개구 치수 및 스캔 위치/시간, 위치별 fluence map | https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf ; https://doi.org/10.1039/C4AN02316A |
| 입사 방향 | θ, φ, deg | 표면 법선 대비 tilt, 결정 기준축 대비 twist 및 웨이퍼 miscut·빔 각도 분포 기록 | https://doi.org/10.1080/10420159608212927 ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf |
| 초기 재료 | 층 두께 cm, 결정/비정질, 조성·밀도, 온도 K | 공정 이력, 기판 종류, 층별 두께, 기존 주입 이력, 열 조건, 필요시 손상 계측 | https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf ; https://ris.utwente.nl/ws/files/6562688/Vos86defect.pdf |
| 종료 선량·화학 농도 | D_ret atoms/cm², C(x) atoms/cm³ | SIMS, 독립 선량 인증은 NDP/RNAA/INAA 또는 적합한 RBS | https://www.nist.gov/publications/development-certified-reference-materials-ion-implanted-dopants-silicon-calibration-0 ; https://doi.org/10.1039/C3AY41398E |

[확립] 기본 전하량 e = 1.602176634 × 10⁻¹⁹ C는 정확한 SI 정의값이다. https://physics.nist.gov/cuu/Constants/Value/e.html .

[확립/관행] Faraday cup의 단순 전류 표시값이 반드시 웨이퍼에 도달한 이온만의 전류는 아니다. Jamba(1977), NBS SP 400-39는 이차입자 억제, 스캔, 펄스 적분기를 다뤘고, Colaux et al.(2015), Analyst 140, 3251–3261은 스캔 빔의 간헐적 신호와 이차전류를 보정한 4-cup 시스템을 다뤘다. 해당 200 kV 장비의 검증 결과는 절대 fluence 정확도 약 1%, 4점 탐침 맵 정확도 2%, RBS 분석계 이득 교정 약 0.1%, RBS 분석 빔 에너지 교정 0.06%였다. 후자의 0.06%는 주입 장비 자체 에너지 정확도가 아니다. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf ; https://pubs.rsc.org/en/content/articlehtml/2015/an/c4an02316a ; https://doi.org/10.1039/C4AN02316A .

[확립] 다가 이온은 개수와 전하량을 구분해야 한다. Oosterhoff(1988)는 가속관에서 다가 이온이 전자를 포획하는 문제 때문에 후단에 추가 질량 분리기를 설치했다. https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf .

[제안/유도] 비상대론적 단일 전하 상태, 단일 유효 가속 전위 V_eff[V]에서는 E[J]=|z|eV_eff, E[keV]=|z|V_eff/1000. 초기 운동에너지나 다단 가감속이 있으면 단계별 에너지 수지를 적용한다. 분석 자석에서는 B_mag r=p/|z e|, p=√(2mE) (B_mag: T, r: m, p: kg·m/s, m: kg, E: J). 동일 가속전압에서 m/q 분리와 교정된 전압값을 함께 사용하며, 이 관계만으로 전하 혼합을 유일하게 식별할 수 없으므로 후단 빔 진단을 요구한다. Wilson과 Jamba(1982)는 1% 등급 300 kV 전압계로 정기 교정하여 주입 에너지 정확도 약 2%를 보고했다(이 연구의 수치만 해당). https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-71.pdf ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf ; https://physics.nist.gov/cuu/Constants/Value/e.html .

실제 양산 장비 공통의 전류 오차, 전하 상태별 중성화율, 스캔 유효 면적 보정 계수, tilt/twist 정확도, 에너지 spread의 보편적 수치: **not found**. 장비별 교정 이력을 사용해야 한다.

### 1.3 선량 보존 방정식

[확립/유도] 이온 한 개의 전하량과 측정 전하량의 관계를 이용한다. 일정 종·전하 상태, 균일 스캔, 총전류가 해당 조사 영역으로 들어간 경우:

$$
Q_s(t)=\int_0^t I_s^{\mathrm{hit}}(\tau)\,d\tau,\qquad
D_{\mathrm{inc},s}(t)=\frac{Q_s(t)}{|z_s|e A_{\mathrm{scan}}}.
$$

- Q_s: 쿨롱(C), I_s^hit: 입사 이온에 해당하는 보정된 양의 전류(A), t: s.
- D_inc,s: 입사 이온수/실제 웨이퍼 면적(ions/cm²), A_scan: cm². 단원자 이온의 경우 입사 원자수와 동일.
- 전류가 μA라면 10⁻⁶ A를 곱하고, mm² 면적은 cm²로 변환한다. 부호는 전류계 극성에 맞춰 물리적 입사 개수로 변환한다.

근거: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf ; https://doi.org/10.1039/C4AN02316A ; https://physics.nist.gov/cuu/Constants/Value/e.html .

[제안] 이산시간·부분 면적별 보존형 식:

$$
\Delta D^{\rm inc}_{s,j,k} =
\frac{\nu_s}{|z_s|e A_j}
\int_{t_k}^{t_{k+1}} I_s^{\rm cal}(t)w_{s,j}(t)\,dt,\qquad
\Delta D^{\rm ret}_{s,j,k}=\eta_{s,j,k}\Delta D^{\rm inc}_{s,j,k}.
$$

j: 면 셀, k: 시간 구간, A_j: 면 셀의 면적(cm²), I_s^cal: 교정 전류(A), w_s,j: 해당 셀에 도달한 전류 비율(무차원), Σ_j w_s,j ≤ 1(overscan 포함), ν_s: 이온 1개당 관심 도펀트 원자 수(단원자=1), η: 관심 영역에 남는 원자 비율(0–1, 재료 손실이 없다고 가정한 단순 모델). 복수 전하 상태는 분리된 I_s를 각각 계산해 합산한다. 중성 입자는 전류에 나타나지 않으므로 별도 입사 항과 진단이 필요하다. η는 결과에 맞춰 몰래 조정하지 말고 독립 측정한다. 재스퍼터링 등으로 이전 주입 원자가 제거되면 별도 손실항을 둔다. 이 식은 전하 보존 및 공정별 잔류량 측정에 근거한 설계 확장이지 문헌의 보편 보정식이 아니다. https://doi.org/10.1039/C4AN02316A ; https://tsapps.nist.gov/srmext/certificates/2134.pdf .

균일 빔 조건에서 시간 구간 평균 전류를 정확히 적산하면 ΔD=ν_s Ī_s Δt/(|z_s|e A). 틱 중 빔 off, 레시피 변경, 에너지 변경, scan coverage 변화가 있으면 하위 이벤트로 분할한다. 웨이퍼 노출 면적은 빔에 수직인 투영면적이 아니라 해당 물질 표면의 실제 면적으로 정의한다. w 또는 면적에 이미 들어간 cosθ를 중복 보정하지 않는다. 이산화 및 좌표 정의는 구현 제안이며 스캔 계측 근거는 https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf 이다.

[제안 예제, 문헌 실측 아님] 100 cm² 면적, 단일 +1 상태, 1 mA가 16.02176634 s 동안 모두 도달할 경우 Q=0.01602176634 C, D_inc=1.000×10¹⁵ ions/cm². 같은 전류와 시간에서 +2 상태이면 입사 이온수는 절반. e 출처 https://physics.nist.gov/cuu/Constants/Value/e.html .

### 1.4 불확도

[제안/유도] D=η ν Q/(|z|e A)에서, 동일 종·전하이고 서로 독립인 연속 입력인 경우 상대 표준불확도 근사는

$$
(u_D/D)^2=(u_\eta/\eta)^2+(u_Q/Q)^2+(u_A/A)^2
$$

이다. 상관이 있으면 Jacobian J와 공분산 Σ로 u_D²=JΣJᵀ, 필요하면 비선형 전파를 사용한다. z가 잘못 선택되거나 중성화가 미확인된 상황은 단순 가우시안 오차가 아니라 모델/입력 무효 조건으로 분리한다. 표준불확도 u와 확장불확도 U=k u를 구별한다. 근거: JCGM 100:2008, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1039/C4AN02316A .

## 2. (b) 지배 방정식 및 깊이 분포

### 2.1 stopping 및 range의 물리적 의미

[확립] LSS 이론: J. Lindhard, M. Scharff, H. E. Schiøtt, 1963, Matematisk-fysiske Meddelelser 33(14), 1–42, Range Concepts and Heavy Ion Ranges. §2–4는 전자·핵 충돌과 경로 및 투영 범위를 다룬다. https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-33-14.pdf .

$$
-\frac{dE}{ds}=S_n(E)+S_e(E),\qquad
R_{\rm path}^{\rm CSDA}(E_0)=\int_0^{E_0}\frac{dE}{S_n(E)+S_e(E)}.
$$

E: keV, s: 실제 이동 경로 길이 cm, S_n, S_e: 핵 및 전자 stopping power(keV/cm), R_path^CSDA: 연속감속근사의 경로 길이 cm. 단면적 형태의 stopping을 사용하면 원자 밀도를 곱해 길이당 손실로 환산한다. 경로 길이는 산란을 고려한 표면 법선 투영 깊이와 같지 않다. 충돌로 생기는 경로/에너지 손실 확률 분포 때문에 straggle은 평균 stopping 적분만으로 결정할 수 없다. 따라서 SRIM/BCA 또는 실측 모멘트에서 R_p와 ΔR_p를 공급한다. https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-33-14.pdf ; https://doi.org/10.1016/j.nimb.2010.02.091 .

[관행] J. F. Ziegler, M. D. Ziegler, J. P. Biersack, 2010, Nuclear Instruments and Methods in Physics Research B 268, 1818–1823, SRIM — The stopping and range of ions in matter. SRIM의 stopping 자료와 BCA는 외부 계산으로 커널을 생성하는 좋은 후보이나, 표적 결정 방향별 채널링 실측을 대체하지 않는다. 문헌의 SRIM-2010은 28,000개 초과 stopping 값 데이터베이스를 보고했다. 이는 시뮬레이터의 개별 Si 도펀트 깊이 정확도를 보증하는 수치가 아니다. https://doi.org/10.1016/j.nimb.2010.02.091 ; https://doi.org/10.1080/10420159608212927 .

J. F. Gibbons, W. S. Johnson, S. W. Mylroie, 1975, Projected Range Statistics: Semiconductors and Related Materials, 2nd ed., Dowden, Hutchinson & Ross는 전통적인 표 참고문헌이다. 이번 조사에서 전체 표 원문: **not found** (서지와 목차 확인). https://books.google.com/books/about/Projected_Range_Statistics.html?hl=en&id=-dDvAAAAMAAJ&output=html_text .

### 2.2 깊이 모멘트와 Gaussian

[확립/정의] 표면 법선 방향 x≥0[cm], 배경을 제외한 주입 원자 농도 C(x)[atoms/cm³]로 다음과 같이 정의한다.

$$
D=\int_0^\infty C(x)\,dx,\qquad
R_p=\frac{1}{D}\int_0^\infty xC(x)\,dx,\qquad
\sigma^2=(\Delta R_p)^2=\frac{1}{D}\int_0^\infty(x-R_p)^2 C(x)\,dx .
$$

$$
\gamma=\frac{\int(x-R_p)^3C(x)\,dx}{D\sigma^3},\qquad
\beta=\frac{\int(x-R_p)^4C(x)\,dx}{D\sigma^4}.
$$

γ: 왜도, β: 초과 첨도가 아닌 일반 첨도(무차원), σ: 표준편차(cm). 피크 깊이 x_peak=argmax C(x)는 평균 R_p와 달라질 수 있다. 위 적분의 범위는 0~∞ 또는 선언된 잔류 영역이며, 유한 측정 창으로 계산한 모멘트는 windowed라고 명시한다. ΔR_p는 FWHM이나 평균의 불확도와 동일하지 않다. 근거: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf .

[관행] Gaussian 근사(실수 전체에 대해 정규화):

$$
g(x;\mu,\sigma)=\frac{1}{\sqrt{2\pi}\sigma}
\exp\left[-\frac{(x-\mu)^2}{2\sigma^2}\right],\qquad
C(x)=D_{\rm ret}g(x).
$$

μ는 비절단 분포 중심으로 통상 R_p를 대입, σ=ΔR_p; Gaussian에서 γ=0, β=3, C_peak=D_ret/(√(2π)σ), FWHM=2√(2ln2)σ. 위 식의 피크/폭은 수학적 유도. https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://doi.org/10.1016/0168-583X(87)90875-5 .

[제안] 표면과 유한 깊이 L에 대해 음의 깊이로 원자가 사라지는 수치 문제를 막으려면 정규화 절단 Gaussian:

$$
Z=\Phi((L-\mu)/\sigma)-\Phi(-\mu/\sigma),\qquad
K_G(x)=\mathbf1_{0\le x\le L}\frac{g(x;\mu,\sigma)}{Z}.
$$

Φ: 표준정규 누적분포함수(무차원), Z: 포함 확률, K_G: cm⁻¹, L: 대상 물질의 두께 또는 충분한 계산 영역(cm). D_ret가 이미 해당 영역의 실제 잔류 선량인 경우만 이렇게 정규화한다. 실제 투과/반사/다층 손실을 절단 후 강제 재정규화해서 없애지 않는다. 절단 후의 평균·표준편차는 원래 μ, σ와 일반적으로 다르므로 실측 모멘트를 맞추려면 절단 후 모멘트를 다시 풀거나 실측 커널을 쓴다. 이는 확률 보존을 위한 설계 선택이다. 근거가 되는 모멘트 접근: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf .

### 2.3 Pearson IV와 channeling 혼합

[관행/조건부] 비대칭 분포는 네 개의 모멘트를 쓰는 Pearson 계열로 개선한다. Oosterhoff(1988)는 실측에 Pearson IV를 피팅했고, Hobler et al.(1987)은 MC로 얻은 왜도·첨도가 Pearson IV의 가능 조건을 위배할 수 있음을 지적했다. 따라서 모든 모멘트에 무조건 IV형을 강제해서는 안 된다. https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf ; https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf .

[제안/수학적 매개변수화] Pearson IV 후보는 다음 형태로 저장할 수 있다.

$$
y=(x-\lambda)/a,\quad
K_{\rm IV}(x)=\frac{1}{aZ_{\rm IV}}(1+y^2)^{-m}\exp(-v\arctan y).
$$

λ: 위치(cm), a>0: 척도(cm), m,v: 형상(무차원), Z_IV: 대상 범위에 대한 무차원 적분 정규화 상수. 절단 없는 IV형에서 4차 모멘트가 존재하려면 m>2.5(꼬리 멱법칙에서 유도). λ를 R_p, a를 σ로 직접 등치시키지 말고 적분 모멘트 또는 데이터 적합으로 변환한다. 허용 모멘트 조합이 아니거나 분포가 음수/비정규화라면 실측 분포 테이블로 대체한다. 방법의 근거: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf .

[확립] 결정 Si의 채널링은 입사 방향에 따라 핵과 가까운 충돌이 줄고 깊은 침투 성분이 나타나는 현상이다. 축·면 채널별 임계 조건이 다르며 이온 종과 에너지에 의존한다. G. Hobler(1996), Radiation Effects and Defects in Solids 139, 21–85는 B/P/As의 임계각·최소 에너지 모델을 비교했다. 특히 planar channeling의 critical approach distance 모델 사이 차이를 보고했다. 원문 전체 접근: **not found**(공개 초록 확인). https://doi.org/10.1080/10420159608212927 .

[조건부/유도] continuum potential 근사에서 횡방향 에너지

$$
E_\perp=E\sin^2\psi+U(r_\perp),\qquad
\psi_c\simeq\sqrt{(U_{\rm crit}-U_{\rm min})/E}
$$

는 진입 조건의 개념적 근사이다. E, E_perp, U: 동일 에너지 단위, ψ: 관심 결정축/면과의 각(rad), r_perp: 횡방향 위치(cm), U_crit: 유효 임계 접근 거리에서 정한 퍼텐셜 장벽, U_min: 채널 내부 기준 최소 퍼텐셜. 단순 임계각은 실제 포획분율이 아니다. 빔 각도 분포, 열진동, 표면 산란, 결정 결함에 따른 dechanneling이 있어 7° tilt 하나만으로 모든 채널링을 제거했다고 가정하면 안 된다. https://doi.org/10.1080/10420159608212927 ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf .

[관행] A. F. Tasch, H. Shin, C. Park(1989), Journal of the Electrochemical Society 136(3), 810–814는 B⁺/BF₂⁺의 무작위 및 채널링 성분을 두 Pearson 분포로 나타내고 선량에 따라 비율을 바꾸는 방법을 실측 SIMS와 비교했다. 논문 전체 표는 **not found**(대학 서지·초록 확인). https://doi.org/10.1149/1.2096748 ; https://pure.ewha.ac.kr/en/publications/an-improved-approach-to-accurately-model-shallow-b-and-bfsub2sub-/ .

$$
K(x|s,E,\theta,\phi,h)=
(1-f_{\rm ch})K_{\rm rnd}(x)+f_{\rm ch}K_{\rm ch}(x),
\quad 0\le f_{\rm ch}\le1.
$$

두 커널은 각각 cm⁻¹로 정규화; f_ch: 잔류 원자 중 채널링 성분의 비율(무차원), h: 과거 누적 주입·손상 상태. [제안] D_acc에 따른 감소함수 등을 후보로 두더라도 계수는 독립 선량·각도·손상 스윕에서 얻어야 한다. f_ch의 범용 수치, 손상 상태의 범용 감소율 및 활성화 에너지: **not found**. 임의의 채널링 계수나 무조건 f_ch=0을 생산용 검증 값으로 사용하지 않는다. https://doi.org/10.1149/1.2096748 ; https://doi.org/10.1016/0168-583X(95)80137-B .

### 2.4 이산시간 물질 상태 업데이트

[제안] 깊이 bin [x_l,x_{l+1}], Δx_l=x_{l+1}−x_l(cm), N_{s,j,l}: 단위 표면적당 bin 내 도펀트 원자수(atoms/cm²)로 저장한다.

$$
N_{s,j,l}^{k+1}=N_{s,j,l}^{k}+
\Delta D^{\rm ret}_{s,j,k}\int_{x_l}^{x_{l+1}}K_{s,j,k}(x)\,dx
-L_{s,j,l,k},\qquad
C_{s,j,l}=N_{s,j,l}/\Delta x_l.
$$

L_s,j,l,k: 이전 잔류 원자의 해당 틱 손실(atoms/cm²), 별도 모델이 없으면 0은 명시적 가정. 초기 배경 농도 C_bg는 별도 배열로 보존. Σ_l N 증가량이 잔류 선량 증가량과 일치해야 한다(영역 밖 유출은 별도 장부). Gaussian은 CDF 차로 bin 적분, Pearson/실측은 누적 적분 LUT를 사용한다. E가 시간에 따라 바뀌면 각각의 커널을 더한다. 단순 평균 에너지의 단일 Gaussian으로 바꾸면 다중 주입의 분포를 잃는다. 선형 중첩은 커널이 주입 이력에 따라 바뀌지 않을 때만 순서 불변이다. 근거: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://doi.org/10.1149/1.2096748 .

메모리·계산량 절감이 필요한 경우 깊이 bin 대신 모멘트 M_n=∫x^n C(x)dx를 저장할 수 있다(n=0,1,2; 단위 atoms·cm^(n−2)). ΔM_0=D, ΔM_1=D R_p, ΔM_2=D(R_p²+σ²)이며 R_p=M_1/M_0, σ²=M_2/M_0−R_p²이다. 단, 꼬리·다봉성·마스크 에지를 검증할 때는 bin/커널 이력까지 보존한다. 이는 모멘트 정의에서 유도한 구현 방식이며 문헌의 검증 수치가 아니다. https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf .

## 3. (c) 계수, 실측 범위 및 적용 한계

### 3.1 독립 실측 기반 B/P 깊이 계수

S. Oosterhoff, 1988, “Distributions of boron and phosphorus implanted in silicon in the energy range 0.1–1.5 MeV,” Nuclear Instruments and Methods in Physics Research B 30, 1–12, DOI 10.1016/0168-583X(88)90070-5. 공개 원문 https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf .

[확립된 해당 실험 조건] (100) 단결정 Si, 500 kV HVEE 가속기 및 다가 이온, 7° tilt와 약 27° twist. B는 100–1000 keV, P는 100–1500 keV. SIMS/NRA용으로 2×10¹⁴와 10¹⁵ ions/cm², P 1500 keV SIMS는 약 1.3×10¹⁴ ions/cm²; 일부 100–500 keV 샘플에 10¹⁶ ions/cm². CV는 10¹² ions/cm² 및 별도 얕은 주입·활성화 열처리를 사용했으므로 주입 직후 화학 농도 검증용 SIMS와 혼합하지 않는다. SIMS 장비는 CAMECA IMS-3f, B는 산소 분자 양이온 빔과 ³⁰Si 모니터링, P는 Cs⁺와 질량분해능 약 3900, Talystep으로 crater 깊이 계측. §2, Fig. 2·9, Table 1 참조.

Table 1의 SIMS 피팅 결과 중 선택한 수치(원문 단위 μm를 nm로 변환, γ는 무차원):

| E (keV) | B R_p (nm) | B σ (nm) | B γ | P R_p (nm) | P σ (nm) | P γ |
|---:|---:|---:|---:|---:|---:|---:|
| 100 | 311 | 99 | -1.32 | 137 | 57 | -0.09 |
| 200 | 594 | 131 | -0.40 | 248 | 87 | -0.48 |
| 300 | 688 | 129 | -2.43 | 363 | 117 | -0.72 |
| 500 | 1015 | 139 | -1.80 | 556 | 156 | -0.98 |
| 700 | 1331 | 152 | -2.60 | 740 | 172 | -1.31 |
| 900 | 1540 | 152 | -2.19 | 937 | 205 | -1.81 |
| 1000 | 1678 | 169 | -1.32 | 995 | 195 | -1.53 |
| 1500 | not found | not found | not found | 1390 | 233 | -1.65 |

출처: 논문 p.11 Table 1, https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf . Table 1 캡션의 kurtosis 표현과 달리 열 표기는 γ이며 본문의 정의 및 Fig. 6/12에 맞춰 왜도로 해석했다. β 수치는 Table 1에 제공되지 않으므로 개별 에너지별 정확한 β 및 모멘트 공분산: **not found**. 특히 200 keV B SIMS는 저자가 웨이퍼 방향 오차에 의한 채널링 가능성을 제시한 이상점이므로 정상 커널 보간에 자동 포함하지 않는다. 해당 범위 내 SIMS 피팅 계수의 관측 최솟값~최댓값은 B R_p 311–1678 nm, σ 99–169 nm; P R_p 137–1390 nm, σ 57–233 nm이다. 이는 서로 다른 에너지·일부 선량에서의 계수 범위이지 동일 레시피 허용오차가 아니다.

[조건부·논쟁] Oosterhoff는 기존 이론/표와 평균 깊이는 대체로 일치하나 straggle에는 유의한 차이가 있고, CV의 꼬리가 측정법 때문에 과장될 수 있다고 논의했다. 저자의 설명대로 채널링 꼬리를 일부 제외하고 피팅한 모멘트는 전체 원시 농도분포의 직접 적분 모멘트가 아니다. 따라서 LUT에는 fitted core 또는 full-profile 여부를 표시한다. Fig. 4의 B range 피팅은 전자 stopping의 LSS 계수 보정 k/k_L=1.57 및 지수 0.49를, Fig. 10의 P range 피팅은 1.57 및 0.463을 썼으나, 다른 straggle 피팅에서는 다른 계수를 요구했다. 이는 해당 오래된 DIMUS 모형에 맞춘 경험계수이며 보편적인 stopping 보정이 아니다. 지수 사용시 에너지 단위에 따른 계수 단위가 달라지므로 그대로 현대 SRIM에 곱하지 않는다. https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf .

### 3.2 저·중에너지용 공개 계산 계수 — 실측과 구분

G. Hobler, E. Langer, S. Selberherr, 1987, Solid-State Electronics 30(4), 445–455, “Two-dimensional modeling of ion implantation with spatial moments”, https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf . 원문 §3.1 식(9a,b), Tables 1,2의 MC 기반 피팅을 참고한다.

$$
R_p(E)=a_R E^{b_R}+c_R,\qquad
\sigma(E)=a_\sigma E^{b_\sigma}+c_\sigma .
$$

E는 keV 단위 수치, 두 출력은 μm; 물리 단위를 명시하면 a는 μm·keV^(−b), b는 무차원, c는 μm이다. 동일 식에 eV 값을 그대로 넣으면 안 된다.

| 종 | a_R | b_R | c_R | a_σ | b_σ | c_σ |
|---|---:|---:|---:|---:|---:|---:|
| B | 0.00969 | 0.767 | -0.01815 | 0.0521 | 0.216 | -0.0684 |
| P | 0.001555 | 0.958 | 0.000828 | 0.002242 | 0.659 | -0.003435 |
| As | 0.000688 | 0.983 | 0.003962 | 0.000402 | 0.874 | 0.000582 |
| Sb | 0.000668 | 0.921 | 0.005072 | 0.000241 | 0.884 | 0.000923 |

원문 유효 피팅 에너지 **10–300 keV**. 계수는 실측 SIMS로 직접 식별한 것이 아니라 MC 결과를 근사한 것이다. 원문에 피팅 MSE 수치가 제시되지만 이는 독립 실험 오차가 아니다. 원문 Tables 3,4에는 왜도·첨도에 대한 추가 식(9c,d) 계수가 있다. 저자도 E→0에서 R_p와 σ가 0으로 수렴하지 않는다는 제한을 명시했다. 그러므로 10 keV 미만이나 300 keV 초과로 검증 없이 외삽하지 않는다. https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf .

Coherent의 공개 projected-range 자료는 B/P/As/Sb와 Si/SiO₂/Si₃N₄/resist에 대한 SRIM 2013 그래프를 제공한다. 이는 실험값이 아닌 시드용 계산자료이다. https://www.coherent.com/resources/datasheet/materials/ion-implantation-projected-range-statistics-ds.pdf . 그래프 전체 수치 원표와 해당 시료에서 독립 측정된 As 10–300 keV의 straggle 계수표: **not found**. NIST As 100 keV SIMS 그림은 존재하나 깊이 계수 인증서는 아니다.

### 3.3 채널링 계수와 충돌하는 근거

| 근거 | 측정/조건 | 확인된 결과와 한계 |
|---|---|---|
| A. La Ferla, G. Galvagno, V. Raineri, R. Setola, E. Rimini, A. Carnera, A. Gasparotto (1992), NIM B 66, 339–344 | B⁺, (100)/(110) Si, 80–700 keV, 3.5×10¹¹–10¹⁵ atoms/cm², SIMS·spreading resistance | 축 채널 전자 stopping을 S_c=K E^p로 추정. [100] p=0.469±0.010; [110] p=0.554±0.004. K의 값·단위·불확도 전체 및 원표 **not found**. 지수만 복사해 깊이를 계산할 수 없음. https://doi.org/10.1016/0168-583X(92)95994-3 ; https://www.research.unipd.it/handle/11577/2497312 |
| K. Ellmer, A. Mertens, A. Rockoff, J. Röhrich, W.-M. Vysek (1992), NIM B 62, 431–437 | B 250–1000 keV, P 250–1500 keV, SIMS/pulsed CV | 해당 스캔 방향에서 B planar channeling 억제에 약 22.5° twist를 보고. 20% 높은 electronic stopping을 사용한 해당 계산과 range 일치. 보편 twist나 보정값 아님. 원표 **not found**. https://doi.org/10.1016/0168-583X(92)95374-Z |
| H. Wong, E. Deng, N. W. Cheung, P. K. Chu, E. M. Strathman, M. D. Strathman (1987), NIM B 21, 447–451 | SIMS; As 3–11 MeV, P 1–7 MeV, B 1–4 MeV | Pearson IV와 모멘트 다항식으로 모델화, Gaussian의 꼬리 오차 지적. 다항식 원계수 **not found**. https://doi.org/10.1016/0168-583X(87)90875-5 |
| M. Vos, D. O. Boerma, P. J. M. Smulders, S. Oosterhoff (1986), NIM B 17, 234–241 | 실온, 1 MeV B²⁺, 10¹⁵ ions/cm², (100) Si, tilt 7°, twist 27°, 약 50 nA/cm² | NRA에서 R_p=1640 nm, FWHM 상한 200 nm. FWHM 상한은 실제 σ가 아님; 계측 분해능 영향. https://ris.utwente.nl/ws/files/6562688/Vos86defect.pdf |

[조건부·논쟁] 채널링이 존재한다는 점과 결정 방향/손상 의존성 자체는 확립되어 있으나, 하나의 critical-angle 식이나 보편 stopping 계수로 실제 꼬리를 예측할 수 있는지는 모델·조건에 의존한다. Oosterhoff(1988)의 B/P 결과와 La Ferla et al.(1992)의 채널 방향별 지수는 서로 다른 측정 조건에 해당한다. 일반적인 고정 f_ch와 모든 종에 적용 가능한 θ 임계값: **not found**. https://doi.org/10.1080/10420159608212927 ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf ; https://doi.org/10.1016/0168-583X(92)95994-3 .

### 3.4 운전 가능 영역 (운영 범위)

[제안] 아래는 문헌의 데이터 범위와 모델 구조에 근거한 엔진의 방어적인 적용 규칙이다. 데이터 범위 안에 있다고 정확도가 검증되는 것은 아니다.

| 조건 | 허용 수준 | 범위를 벗어나는 이유/조치 |
|---|---|---|
| 단원자 이온, 평탄 Si, 알려진 E·선량·손상, 낮은 채널링 | Gaussian 또는 Pearson 후보 | Gaussian은 꼬리 기준 별도 검증, 10–300 keV MC 계수는 계산용으로만 사용 |
| B/P, 결정 Si, 7°/약 27°, Oosterhoff 실험 선량과 에너지 | 실측 피팅 LUT 후보 | B 100–1000 keV, P 100–1500 keV; 조건 동일성과 채널링 잔여 확인. B 200 keV 이상점 플래그 |
| PAI(pre-amorphization) Si, ^10B, 50 keV | SRM 2137의 특정 공정 참고 | 다른 동위원소·선량·손상 깊이·층 구조로 일반화 금지 |
| 강한 채널링, tilt/twist 미확인, 높은 선량으로 손상 변화 | dual-Pearson/결정 BCA | 실측 기반 분율이나 손상 이력 커널 없으면 out-of-domain |
| 얕은 산화막·마스크·다층·마스크 가장자리 | 층별/2D 모델 | 단일 균질 1D Gaussian이 잔류량·측면 분포를 보장하지 않음 |
| 초저에너지, 재료 표면 천이·실제 잔류율 미확인 | 별도 커널 또는 사용 보류 | NIST SRM의 깊이 측정조차 표면 천이 구간에서 제한; 전하로 잔류량을 단정 금지 |
| 고온·열처리·활성화, 전기적 접합 | 후속 물리 모델 | 화학 농도와 전기적 활성 농도는 별개 |

근거: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf ; https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf ; https://doi.org/10.1149/1.2096748 ; https://doi.org/10.1016/0168-583X(93)95435-8 ; https://doi.org/10.1016/j.nimb.2005.04.080 ; https://ris.utwente.nl/ws/files/6562688/Vos86defect.pdf .

범용 선량 상한(비정질화 onset), 표면 온도 상한, 층 두께 허용 오차, 허용 가능한 채널링 분율, beam-current-density 상한, 실측된 η의 종별 보편 범위: **not found**. 각각의 레시피와 시료 상태에 맞춰 교정해야 한다.

## 4. (d) 공개 깊이–농도 자료와 독립 선량

### 4.1 최우선 공개 자료: NIST 표준물질 3종

D. S. Simons, R. G. Downing, G. P. Lamaze, R. M. Lindstrom, R. R. Greenberg, R. L. Paul, S. B. Schiller, W. F. Guthrie, 2007, Journal of Vacuum Science & Technology B 25, 1365–1375, “Development of certified reference materials of ion-implanted dopants in silicon for calibration of secondary ion mass spectrometers.” https://www.nist.gov/publications/development-certified-reference-materials-ion-implanted-dopants-silicon-calibration-0 .

이 자료의 중요한 장점은 SIMS 농도 신호와 다른 핵분석법으로 잔류 선량을 인증했다는 점이다. 다만 입사 fluence와 잔류 dose는 같다고 단정할 수 없다. 인증 선량으로 SIMS 농도 축을 맞췄다면 SIMS 적분과 인증 선량의 일치는 독립 검증이 아니다. 깊이 형상 검증과 절대 선량 검증을 분리한다.

| 자료 | 주입 정보 | 독립 잔류 선량 및 불확도 | 공개 깊이 자료 위치 |
|---|---|---|---|
| SRM 2137, NIST 2010-08-05 보관본 sample certificate | ^10B, 명목 50 keV, 명목 입사 10¹⁵ atoms/cm², Si PAI | NDP: (1.018±0.035)×10¹⁵ atoms/cm²; 95% coverage / 95% confidence tolerance interval, 상대 약 3.44% | p.3 Table 1 숫자, p.4 Fig.1 8개 SIMS 프로파일; 비인증 https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf |
| SRM 2133, NIST 2010-08-05 | ^31P, 명목 100 keV, 200 mm p-type (100) Si, 명목 실온 | RNAA: (9.58±0.16)×10¹⁴ atoms/cm², k=2 약 95%, 상대 약 1.67% | p.3 Fig.1, 비인증, 수치 원표 **not found**. https://tsapps.nist.gov/srmext/certificates/2133.pdf |
| SRM 2134, NIST 2010-08-05 | ^75As, 명목 100 keV, 200 mm p-type (100) Si, 명목 실온 | INAA: (7.330±0.028)×10¹⁴ atoms/cm², k=2.04 약 95%, 상대 약 0.382% | p.3 Fig.1, 비인증, 수치 원표 **not found**. https://tsapps.nist.gov/srmext/certificates/2134.pdf |

상대 불확도는 인증서의 원래 ±값/인증값에서 계산한 수치이다. P/As의 명목 입사 fluence, 종별 주입 전류·스캔 시계열·전하 상태·각도 기록: **not found**. 세 인증서 모두 이온 주입기의 에너지가 교정되지 않았다고 경고한다. 따라서 정확한 E→R_p의 절대 검증에는 제약이 있다. SRM 2137은 보관본 sample certificate이므로 실제 소유 단위의 개별 인증서를 우선 사용한다. NIST 요약표와 인증서 수치에 차이가 있으면 인증서 원문을 우선한다. https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf ; https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf ; https://tsapps.nist.gov/srmext/tables/207.3.pdf .

### 4.2 SRM 2137: 실제 숫자까지 공개된 독립 참조

[확립, 해당 시료] 76 mm n-type (100) Si에 ^28Si⁺ PAI를 세 단계로 실시했다: 360, 140, 50 keV에서 각각 2×10¹⁵ atoms/cm². 이어 ^10B를 명목 50 keV, 명목 10¹⁵ atoms/cm²로 주입했다. SIMS는 3 keV O₂⁺, 표면 법선 기준 52° 조건. 주입 빔의 각도와 SIMS 분석 빔의 각도를 혼동하지 않는다. 인증서에는 표면으로부터 15 nm 이내의 SIMS 수치와 10¹⁶ atoms/cm³ 미만의 농도를 신뢰하기 어렵다는 제한이 있다. Table 1은 Fig.1의 여덟 프로파일을 보간·평균하고 표면 20 nm 미만 및 저농도값을 제외한 참조 수치이다. https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf , pp.2–4.

Table 1 중 확인된 일부(전체 공개 수치표는 p.3; 깊이는 μm):

| 깊이 (μm) | ^10B 농도 (atoms/cm³) |
|---:|---:|
| 0.020 | 3.90×10¹⁸ |
| 0.050 | 8.49×10¹⁸ |
| 0.100 | 2.65×10¹⁹ |
| 0.150 | 6.32×10¹⁹ |
| 0.180 | 8.23×10¹⁹ |
| 0.190 | 8.36×10¹⁹ |
| 0.200 | 8.11×10¹⁹ |
| 0.230 | 4.98×10¹⁹ |
| 0.250 | 2.29×10¹⁹ |
| 0.280 | 2.65×10¹⁸ |
| 0.300 | 2.70×10¹⁷ |
| 0.320 | 1.69×10¹⁶ |

출처 https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf , Table 1. Fig.1/본문에 기재된 피크는 0.188 μm 및 8.37×10¹⁹ atoms/cm³. 이는 평균 깊이 R_p가 아니다. 표의 0.020–0.320 μm, 0.005 μm 간격을 61개 점으로 이용할 수 있다(끝점 포함 계산). 8개 개별 원시 SIMS 파일, 점별 농도/깊이 불확도, 실제 주입 ^10B charge state·전류·시간·빔 각도·에너지 교정값: **not found**. 독립 NDP의 선량 불확도만 별도로 존재한다.

[제안] 이 데이터는 독립 참조의 형상·피크 검증에 특히 유용하다. 농도 축의 공통 교정 오차와 depth scale 오차를 고려한다. 적분 창 밖의 미측정 농도를 0으로 간주해 인증 선량을 억지로 맞추지 않는다.

### 4.3 P·As 공개 그림

[확립, 해당 실험] NIST SRM 2133: 3 keV Cs⁺, 60° from normal, ^31P⁻ 검출; SRM 2134: 3 keV Cs⁺, 60°, ^75As^28Si⁻ 검출. 두 인증서 p.3 Fig.1은 농도-깊이 그래프이다. 2134의 표면 첫 10 nm의 성분은 잔류 선량의 2% 미만으로 추정되어 인증 선량에 포함된다. 2133의 companion wafer sheet resistance mapping은 81점 RSD 0.43%, 2134는 49점 RSD 0.17%를 보고했다. 이 값은 깊이 오차나 SIMS 농도 정확도가 아니다. https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf .

그림에서 digitize할 수 있으나 벡터/픽셀 축 교정, 로그 농도축, 마커 중복, 해상도 불확도, 추출 코드 버전 및 원본 해시가 필요하다. 측정기 점별 불확도 및 실제 원시 계측 파일: **not found**. 독립 잔류 선량과 명목 주입 에너지를 입력 대신 결과로 이중 사용하는 오류를 방지한다.

### 4.4 에너지 스윕 실험과 계측 불확도

| 자료 | 입력 fluence와 조건 | 관측 및 위치 | 계측 불확도/제한 |
|---|---|---|---|
| Oosterhoff (1988), NIM B 30, 1–12 | (100) Si, 7°/약 27°; B 100/300/500/700/900 keV와 P 100/300/500/700/900 keV의 SIMS 그림은 10¹⁵ cm⁻²; P 1500 keV는 1.3×10¹⁴ cm⁻² | B Fig.2 p.3, P Fig.9 p.7, 모멘트 Table 1 p.11; NRA 비교 Fig.7/14 | 독립 명목 주입량은 그림에 명시; 추적 가능한 fluence 교정 및 점별 SIMS uncertainty **not found**. CV 열처리와 측정 꼬리 주의. https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf |
| Vos et al. (1986), NIM B 17, 234–241 | 1 MeV B²⁺, 10¹⁵ ions/cm², 약 50 nA/cm², 실온 7°/27° | Fig.4 p.237 NRA count와 깊이 분포(상대 농도), Fig.8 p.239 열처리 비교 | R_p 1640 nm, 폭 상한 FWHM 200 nm. 농도 절대 수치표·입사 fluence 표준불확도 **not found**. https://ris.utwente.nl/ws/files/6562688/Vos86defect.pdf |
| Wilson & Jamba (1982), NBS SP 400-71 | 주입 fluence 별도 전류 적분, Fig.18 300 keV B/Si, 열처리 전후 SIMS/CV 비교 | §6.1.1 pp.42–43, Fig.18 p.46 | 아래에 제시한 당시 계측 정확도. 현재 장비나 SRM의 불확도로 이전 불가. Fig.18 원시 데이터 파일 **not found**. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-71.pdf |
| Colaux & Jeynes (2014), Analytical Methods 6, 120–129 | As 150 keV Si, 명목 5×10¹⁵ As/cm², 1.5 MeV He⁺ RBS | 독립 잔류량 정밀 검증용, 2년 반복 분석 | RBS 합성 표준불확도 평균 0.9±0.3%, k=1. SIMS와 동일 깊이 점별 데이터로 확인된 원표 **not found**. https://doi.org/10.1039/C3AY41398E |

Wilson과 Jamba(1982)의 당시 SIMS 깊이 정확도는 ±7%와 ±30 nm 중 큰 값, 계수통계에 따른 상대 농도 오차는 50,000 counts에서 ±2%, 50 counts에서 ±30% 정도, 절대 농도 오차는 fluence 교정에 기초한 ±2.5%였다. 해당 주입 fluence 절대 정확도 2–3%, 재현성 1% 미만, 에너지 약 2%도 보고했다. 이것은 오래된 특정 측정계의 성능이며 NIST SRM의 불확도나 현대 장비의 성능으로 가정하지 않는다. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-71.pdf (§6.1.1, pp.42–43).

[관행] P. Chi, D. S. Simons, J. M. McKinley, F. A. Stevie, C. N. Granger (2002), JVST A 20(3)는 SIMS 측정조건을 최적화하여 As/P 주입량 5% 차이를 구분하는 결과를 보고했다. 이는 개별 깊이 점의 절대 정확도 5%라는 의미가 아니다. https://www.nist.gov/publications/high-precision-measurements-arsenic-and-phosphorous-implantation-dose-silicon-secondary .

### 4.5 계측 표준과 측정 방정식

| 표준 | 적용 | 공식 URL |
|---|---|---|
| ISO 18114:2021 | 이온 주입 표준물질로 SIMS 상대감도계수(RSF)를 결정. 균일 조성 매트릭스 및 주입종 최대 농도 1 atomic % 이하라는 범위 조건 | https://committee.iso.org/standard/80189.html |
| ISO 20341:2003 | 다중 delta-layer로 SIMS 깊이 분해능 매개변수(선행/후행 감쇠 및 Gaussian broadening)를 추정. 표면 천이 비정상 구역 제외 | https://www.iso.org/standard/34162.html |
| ISO 23812:2009 | Si 얕은 영역 50 nm 미만의 SIMS 깊이 교정; sputtering 비정상 표면 천이 제외 | https://www.iso.org/standard/41867.html |
| JCGM 100:2008 | 측정 불확도 계산의 일반 지침 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |

ISO의 공개 공식 초록으로 적용 범위를 확인했다. 유료 표준 전문의 절차별 요구사항 및 허용오차는 **not found**. ISO 18114의 1 atomic % 범위는 SIMS RSF 방법의 적용조건이지 모든 이온 주입의 물리적 허용 농도 상한이 아니다.

[제안/측정 모델] SIMS의 dopant/matrix 신호비 r(x)와 보정 RSF S[atoms/cm³]를 사용해 C_est=S·r로 나타낼 수 있다(비선형, background 및 matrix effect는 별도). 농도 기준물질과 검증 대상 시료를 분리한다.

$$
S=\frac{D_{\rm ref}}{\int r(x)\,dx},\quad
x(t)=\int_0^t v_{\rm sput}(\tau)\,d\tau,\quad
C_{\rm meas}(x_i)=b(x_i)+\int H(x_i,x')C_{\rm true}(x')\,dx'+\epsilon_i.
$$

D_ref: 독립 인증 선량(atoms/cm²), r: 신호비(무차원), v_sput: sputter 속도(cm/s), t: 분석 시간(s), H: 계측 깊이응답(cm⁻¹), b: 배경 농도, ε: 측정오차(atoms/cm³). 균일한 속도에서는 x=t·d_crater/t_end로 근사할 수 있다. 상대감도·깊이응답은 별도의 표준물질로 교정하며, 테스트 프로파일을 맞추기 위해 H를 조정하지 않는다. 근거: https://committee.iso.org/standard/80189.html ; https://www.iso.org/standard/34162.html ; https://www.iso.org/standard/41867.html ; https://www.nist.gov/programs-projects/magnetic-sector-secondary-ion-mass-spectrometry ; https://www.nist.gov/publications/development-b-doped-si-multiple-d-layer-reference-materials-sims-profiling .

[조건부] 저농도 꼬리의 배경 및 검출한계, 표면 transient, crater-depth scale, mixing, isotope interference, 같은 RSF에서 발생하는 상관된 농도 오차를 분리한다. SRM 2137은 ^10B와 ^30Si³⁺ 간섭 가능성을 명시한다. https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf .

## 5. (e) 검증 사례 및 사전 판정 계약

### 5.1 공개 데이터 재현 후보 H1 — P 500 keV energy hold-out

[제안] Oosterhoff(1988) p.7 Fig.9에서 500 keV P SIMS 곡선을 통째로 검증 대상으로 떼어 놓는다. 300/700 keV 곡선 및 Table 1에서 해당 학습 행만 사용한다. 데이터 파일 분할은 에너지/시료 단위로 하고 같은 곡선의 개별 점을 임의 분할하지 않는다. 단순 보간이면 R_p(500)=(R_p(300)+R_p(700))/2, σ(500)=(σ(300)+σ(700))/2; 모멘트 피팅값 기반 계산으로 551.5 nm와 144.5 nm가 예측 후보이다. 이 수치는 공개 학습행으로부터 계산한 예시이다. 출처: https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf .

| 입력 계약 | 값 |
|---|---|
| 종·기판 | P, (100) Si, 500 keV |
| 각도 | 7° tilt, 약 27° twist |
| 입사 fluence | 10¹⁵ ions/cm²(그림에 명시) |
| 이력 | 일정 종/명목 에너지의 단일 주입으로 간주; SIMS 화학 농도 |
| 주입 전류, charge state, 시간별 스캔/온도, 독립 잔류율 | not found |
| 관측 | Fig.9의 C(x), Table 1의 피팅 R_p·σ·γ; 전체 분포와 core 모멘트를 별도 평가 |
| 오차 단위 | ΔR_p·Δσ: nm; dose: atoms/cm² 및 %; 프로파일: atoms/cm³ 또는 log₁₀ 오차(dex) |
| 판정 | 불확도가 없는 깊이 값에 절대 정확도 합격을 선언하지 않음 |

공개 결과인 Table 1을 본 조사에서 이미 읽었으므로 이 경우는 새 구현에서 데이터 분리를 강제하는 **후향적 홀드아웃 재현 사례**일 뿐 본 보고서가 진정한 블라인드 검증을 수행했다는 주장은 하지 않는다. 결과에 맞춰 계수나 허용오차를 고르는 것을 금지한다. H1의 독립 장비 원시 시계열·점별 불확도: **not found**.

### 5.2 공개 데이터 재현 후보 H2 — NIST SRM 2137

[제안] PAI와 ^10B 50 keV 공정에 대해 외부 커널/정지력 데이터로 예측하고, SRM 2137 Table 1과 Fig.1을 비교한다. 입력 기록은 §4.2의 3단계 Si 주입과 최종 B 주입 순서를 따르며, 정확한 시간 이력·에너지 교정은 **not found**. 독립 NDP 잔류 선량을 조건으로 사용하는 형상 검증과, 명목 입사 선량을 사용하는 end-to-end 잔류 선량 검증을 별도 실험으로 정의한다. 두 실험을 섞지 않는다. 실제 레시피의 charge state와 beam-current history가 없어 전하량 적산의 실제 검증은 불가능하다. https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf .

검증 창은 인증서 Table 1의 20–320 nm, 농도 10¹⁶ atoms/cm³ 이상에 한정한다. 피크 깊이와 농도를 따로 비교하고, 동일 창에서 적분된 선량 및 windowed moments를 비교한다. 표가 이미 공개되어 본 조사에서 읽었으므로 신규 시료가 아닌 경우 진정한 블라인드로 부르지 않는다.

### 5.3 진정한 전향적 held-out 검증 사례 H3 — 미측정 신규 웨이퍼

[제안/가정] 실측을 아직 하지 않은 새 웨이퍼를 시험 대상으로 정의한다. 아래 수치는 검증 프로토콜 설계 예시이며 장비에서 확보한 실측값이 아니다. 데이터 도출·검증을 위한 제안이며 양산 공정 사양으로 확정하지 않는다. H1/H2와 분리된 시료/lot으로 실행한다.

- 시료: 평탄한 Si (100), 미리 정한 PAI 상태 및 표면층 조건. 예시로 SRM 2137과 동일한 Si PAI 3단계(360/140/50 keV, 각각 2×10¹⁵ atoms/cm²)를 사용하고 실제 손상 상태를 독립 측정한다. 근거: https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf .
- 최종 주입: ^10B⁺, 교정된 50 keV, 100 cm² 유효 조사 면적, 실온 명목, tilt 7°/twist 27°를 제안 설정으로 고정(각도 선례는 Oosterhoff의 다른 에너지 조건이며 동등성 주장 아님). 실제 값과 오차 기록. https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf .
- 예시 전류 이력: t=0~8.01088317 s, I_hit=1 mA; 이어 2 s beam-off; 이어 16.02176634 s 동안 0.5 mA; 종료 후 무열처리 상태에서 분석. 각 on 구간 전하 0.00801088317 C, 합 0.01602176634 C; 입사 fluence 10¹⁵ ions/cm². 이 값은 e의 정의를 이용한 계산 예시이다. https://physics.nist.gov/cuu/Constants/Value/e.html .
- 실제 빔 전류와 면적, 종/전하 분율, 에너지 분포, 온도, 각도, beam-off/scan 이력은 검증 독립 담당자가 측정한다. 입력을 고정한 후 모델 예측 및 불확도, 코드 hash, 계수 버전, 모델 경계를 기록한다. Faraday 교정 근거: https://doi.org/10.1039/C4AN02316A .
- 독립 결과: ^10B NDP 잔류 선량; SIMS 원시 신호/깊이/농도, 별도 농도 기준 및 crater/delta-layer calibration. 동일 실측 시료를 RSF 조정용으로 쓰지 않는다. https://www.nist.gov/publications/development-certified-reference-materials-ion-implanted-dopants-silicon-calibration-0 ; https://www.iso.org/standard/34162.html .

측정 전 고정할 예측 관측량: D_inc, D_ret, 20–320 nm 공통 창의 R_p와 σ, 피크 깊이, 피크 농도, C(x) 전체 곡선, 꼬리분율(예: 사전에 지정한 깊이 x* 이후의 잔류 원자 분율). 실제 H3 관측값·판정 결과·불확도: **not found**(전향 검증을 실행하지 않음).

### 5.4 오차 정의

[제안/정의] 측정값 y와 사전에 동결한 예측값 ŷ를 동일 단위·공간 창·측정응답 기준에서 비교한다.

$$
e_D=\hat D-D\ [\mathrm{atoms/cm^2}],\qquad
e_{D,\%}=100(\hat D-D)/D.
$$
$$
e_R=10^7(\hat R_p-R_p)\ [\mathrm{nm}],\qquad
e_\sigma=10^7(\hat\sigma-\sigma)\ [\mathrm{nm}].
$$

R_p와 σ가 cm로 입력되는 경우의 변환이다. 농도 오차는 동일 depth bin에서

$$
{\rm RMSE}_C=\sqrt{\frac{\sum_i w_i(\hat C_i-C_i)^2}{\sum_i w_i}},
\quad
{\rm RMSE}_{\log}=\sqrt{\frac{\sum_i w_i[\log_{10}(\hat C_i/C_i)]^2}{\sum_i w_i}}.
$$

w_i: 사전 지정한 깊이 구간 폭 또는 양의 가중치, RMSE_C: atoms/cm³, RMSE_log: dex. 측정 농도가 검출한계 이상인 점만 로그 지표의 적격 집합으로 지정한다. 예측 0은 임의로 작은 양수로 바꿔 합격시키지 말고 사전 명시한 검출한계 처리/실패 규칙을 적용한다. 저농도 censored 관측은 상한 비교로 별도 평가한다. 표본간격이 일정하지 않을 경우 깊이 폭을 가중치로 쓰며 분모는 총 가중치이다.

$$
F_{\rm tail}(x_*)=\frac{\int_{x_*}^{L} C(x)\,dx}{\int_0^L C(x)\,dx},\qquad
e_F=100(\hat F_{\rm tail}-F_{\rm tail})\ [\text{percentage points}].
$$

x_*: 사전 지정한 깊이(cm), L: 측정 창 끝. 관측 창이 잘린 경우 분자와 분모를 같은 창으로 정의하고 windowed임을 명시한다. 예측/실측 모두 같은 유효 구간에서 적분하고 배경 제거는 동일 규칙을 쓴다. 위 지표는 모멘트 정의에서 유도한 검증 지표이며 문헌의 합격 기준은 아니다. 물리 근거 https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; 계측 근거 https://www.iso.org/standard/34162.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

### 5.5 결과 열람 전 허용오차 선택

[제안] 장비의 계측 불확도를 허용오차와 혼동하지 않는다. 사전에 의도한 사용(교육/경향 비교/공정 결정)을 정하고 하류 모델의 요구조건을 도펀트 농도, 깊이, 꼬리 허용편차로 환산한다. 예를 들어 가상 사용 요구가 잔류 선량 5%, 깊이 10 nm, σ 15 nm, 로그농도 RMSE 0.25 dex, 꼬리 분율 1 percentage point라고 가정하면, 이것을 사용자 승인 전의 **예시** T_D, T_R, T_σ, T_log, T_F로 등록한다. 이는 권위 있는 보편 허용치가 아니다. 실제 프로젝트 제품 사양에서 유도한 합격 허용오차: **not found**.

JCGM GUM에 따라 입력, 측정, 계수의 불확도를 평가한다. 독립이면 u_Δ=√(u_pred²+u_meas²); 공통 교정원이 있으면 covariance를 반영한다. u_Δ를 확장하는 k는 판정의 신뢰 요구에 따라 사전 고정한다. 다음은 보수적 guard-band의 예시 설계이며 GUM의 강제 합격식이 아니다.

$$
\text{PASS}: |e|+U_\Delta\le T,\qquad
\text{FAIL}: |e|-U_\Delta>T,\qquad
\text{INDETERMINATE}: \text{그 외}.
$$

불확도를 정량화하지 못하면 PASS 금지, out-of-domain은 별도 상태로 한다. RMSE 등 비선형 집계는 적절한 공분산/반복 실험 기반 불확도를 사용한다. 동시에 여러 지표를 판단하면 모든 필수 기준을 통과하도록 정하거나 다중성 처리 규칙을 사전 명시한다. 근거(불확도 방법): https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1039/C4AN02316A .

예를 들어 P/As/B SRM의 인증 선량 불확도를 무조건 깊이 허용오차에 대입하지 않는다. 요구 허용치보다 계측 불확도가 크면 더 나은 측정법을 선정하거나 검증 목적을 낮추는 별도 결정을 기록한다.

## 6. 공통 물리 엔진 반영안

[제안] 공정 어댑터를 'IonImplantation'으로 등록하고 물질의 화학 농도 배열, 잔류 원자수, 손상 상태, 영역 ID를 소유하게 한다. 상태 저장·복구에는 누적 보정 전하량, 현재 레시피, 선량/에너지 bin별 누적량, 손상 이력, 깊이 커널 provenance, 모델 버전 및 경고를 포함한다. 동일 입력 이벤트의 재생은 동일 출력을 내도록 한다. 물리 근거: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://doi.org/10.1149/1.2096748 .

| 필드 그룹 | 최소 저장 항목 |
|---|---|
| 입력 | species/isotope, charge_state, energy_keV 및 교정, beam_current_A 이력, scan geometry, angle, surface stack, T, prior damage |
| 계수 레코드 | kernel_kind, Rp_cm, sigma_cm, skewness, kurtosis, channel_fraction, retention, source_url, source_location, measured/fitted/simulated, valid_domain, uncertainty, version |
| 상태 | incident_atoms_per_cm2, retained_atoms_per_cm2, concentration_by_depth, damage_state, lost_atoms, beam_off_intervals |
| 결과 | projected_range_nm, straggle_nm, peak_depth_nm, peak_concentration, tail_fraction, uncertainty, model_validity, comparison_status |
| 검증 증거 | input history hash, coefficient hash, prediction frozen_at, raw dataset source, metrology calibration, acceptance-contract hash, metric results |

모델 단계 권고:
1. M0: charge/dose ledger 구현 및 단위·전하 상태 테스트.
2. M1: Gaussian bin 적분과 실측/MC 조회표를 분리. 1D 무작위 산란 조건에서만 후보 예측.
3. M2: Pearson·실측 CDF 커널과 PAI/비대칭의 형상 검증.
4. M3: 독립 각도·에너지·선량 sweep으로 dual-Pearson의 분율 식별. 조건 밖에서 결정 BCA로 전환.
5. M4: 고정된 전향 H3 데이터로 검증 후에만 실측 정확도 합격 상태를 부여.

수치 단위 테스트 예: beam-off에서 선량 불변, 같은 총전하의 시간 분할에서 동일 입사 선량, +1/+2 비교, 모든 bin 합산과 잔류 선량 보존, 비정상 전류/전하·음의 σ 차단, 에너지 변경 시 분포 혼합 및 저장/복원 재현. 예시 요구는 구현 권고이다. 근거: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf ; https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://doi.org/10.1149/1.2096748 .

## 7. 근거 수준, 미해결 사항 및 조사 한계

- **확립:** 전하 적산의 개수 보존, 에너지/종 의존적 range·straggle, 결정 채널링, SIMS의 독립 선량 교정 필요성. 근거 https://physics.nist.gov/cuu/Constants/Value/e.html ; https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-33-14.pdf ; https://doi.org/10.1080/10420159608212927 ; https://www.nist.gov/publications/development-certified-reference-materials-ion-implanted-dopants-silicon-calibration-0 .
- **관행:** Gaussian/Pearson/dual-Pearson, SRIM·BCA 계산표, SIMS와 표준물질. 이러한 도구가 사용된다는 사실과 프로젝트에서 정확도가 검증됐다는 판단을 구분한다. https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://doi.org/10.1149/1.2096748 ; https://doi.org/10.1016/j.nimb.2010.02.091 .
- **조건부·논쟁:** CV 꼬리의 물리적 존재 여부/측정 편향, 채널별 임계 조건의 모델 차이, 에너지/선량별 stopping 및 straggle 보정. https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf ; https://doi.org/10.1080/10420159608212927 .
- **not found:** 같은 B/P/As 주입 실험에서 교정된 이온 전류 시계열, 실 조사 면적, charge state, 빔 에너지 및 각도, 독립 입사 fluence와 잔류 fluence, 점별 깊이·농도 불확도, 원시 데이터 파일을 모두 함께 공개한 완전한 검증 세트. SRM 2137은 숫자 표와 독립 잔류 선량을 제공하지만 원시 trace와 주입 에너지 교정이 없다. 해당 논문/인증서들의 측정창별 전체 covariance도 확보하지 못했다.
- **not found:** 모든 종·결정 방향·온도에 대한 실측 기반 통합 f_ch/η/손상 진화 계수와 보편적 유효 범위, 10–300 keV As의 독립 실측 계수 원표. MC 기반 수치는 이 빈칸을 실험값으로 채울 수 없다.
- 조사 접근 제한: NIST 인증서와 Oosterhoff/Vos/Hobler/LSS 공개 PDF 본문 및 NBS 기술보고서를 열어 확인했다. PDF 그림 스크린샷은 NIST SRM 2134 Fig.1 등 성공한 경우 확인했으나 일부(Oosterhoff Table 1, NIST 2133/2137, Hobler/LSS 등) 렌더링 요청이 실패하여 웹에서 추출된 원문 표·텍스트·캡션으로 대조했다. SRIM, Tasch, Hobler critical-angle, Ellmer, La Ferla, Wong 등의 일부 논문은 공개 초록·서지 수준만 확보했다. 유료 전문·원본 CSV가 없는 항목은 명시했으며, 임의의 실측 값을 만들지 않았다.
- 실제 TAKT 코드 수정, SRIM 실행, 신규 웨이퍼 실험, 진정한 held-out 합격 판정은 하지 않았다. 위 모델 및 허용오차 예시는 연구 권고로만 등록한다.

## 8. 권고–근거 URL 매핑 (최종)

| 권고 ID | 권고 | 근거 수준 및 출처 URL |
|---|---|---|
| R01 | 전하 상태별 전하 적산으로 입사 선량 산출 | 확립/계측: https://physics.nist.gov/cuu/Constants/Value/e.html ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf ; https://doi.org/10.1039/C4AN02316A |
| R02 | 실제 조사 면적·scan coverage·overscan을 별도 저장 | 계측 관행/구현: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf ; https://pubs.rsc.org/en/content/articlehtml/2015/an/c4an02316a |
| R03 | 교정된 에너지와 다가 이온, 후단 전하 교환을 확인 | 실험: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-71.pdf ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf |
| R04 | 입사 fluence와 잔류 dose를 분리하고 잔류율 독립 검증 | 인증/계측: https://tsapps.nist.gov/srmext/certificates/2134.pdf ; https://doi.org/10.1039/C3AY41398E |
| R05 | 핵/전자 stopping 이론 및 SRIM 계산값으로 깊이 LUT 후보 생성 | 이론/계산: https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-33-14.pdf ; https://doi.org/10.1016/j.nimb.2010.02.091 ; https://www.coherent.com/resources/datasheet/materials/ion-implantation-projected-range-statistics-ds.pdf |
| R06 | Gaussian은 평균·straggle 중심의 최소 근사로 제한 | 모델/실험: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://doi.org/10.1016/0168-583X(87)90875-5 |
| R07 | B/P 독립 SIMS 피팅 모멘트와 실제 실험 조건을 함께 저장 | 실측: https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf |
| R08 | 저·중에너지 MC 계수를 계산자료로 분리하고 외삽 금지 | 계산 피팅: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf |
| R09 | 비대칭·꼬리는 Pearson/실측 커널, 채널링은 dual-Pearson | 모델/실측 근거: https://doi.org/10.1149/1.2096748 ; https://pure.ewha.ac.kr/en/publications/an-improved-approach-to-accurately-model-shallow-b-and-bfsub2sub-/ ; https://doi.org/10.1080/10420159608212927 |
| R10 | 결정 방향/각도/손상/선량 의존성을 검증하고 보편 f_ch를 가정하지 않음 | 실험/조건부: https://doi.org/10.1016/0168-583X(92)95994-3 ; https://doi.org/10.1016/0168-583X(92)95374-Z ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf |
| R11 | PAI ^10B의 공개 수치형 참조로 SRM 2137 사용 | 독립 잔류 선량·비인증 깊이 자료: https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf |
| R12 | P/As 인증 선량과 공개 SIMS 그림을 구분해서 검증 | 인증/형상: https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf |
| R13 | SIMS RSF·depth scale·응답 폭을 독립 교정 | 표준: https://committee.iso.org/standard/80189.html ; https://www.iso.org/standard/34162.html ; https://www.iso.org/standard/41867.html ; https://www.nist.gov/publications/development-b-doped-si-multiple-d-layer-reference-materials-sims-profiling |
| R14 | 화학 깊이 분포와 전기적 활성·후속 열처리를 분리 | 실험: https://ris.utwente.nl/ws/files/6562688/Vos86defect.pdf ; https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf |
| R15 | 전체 에너지/시료 단위 hold-out, 선량·깊이·꼬리의 사전 지표 | 본 보고서 검증 제안, 데이터/정의 근거: https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf ; https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf ; https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf |
| R16 | 용도 기반 허용오차와 계측 불확도를 별도 등록, 미확인 시 합격 금지 | 본 보고서 판정 제안, 불확도 지침: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-71.pdf |
| R17 | bin 보존 및 단계별 상태 저장·복원, 범위 밖 고정밀 모델 전환 | 구현 제안, 물리 근거: https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; https://doi.org/10.1149/1.2096748 ; https://doi.org/10.1016/0168-583X(93)95435-8 |

