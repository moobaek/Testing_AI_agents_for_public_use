---
id: S109-webgpt-data
question_id: S109
domain: semiconductor-processes
source: webgpt-data
title: 이온 주입의 누적 선량과 깊이 분포
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ION_IMPLANT 행의 공정 모델·실측 연결 한계
---
# S109 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S109 후속 연구 보고서 — 도펀트 이온 주입의 재사용 가능한 측정 증거와 계산 벤치마크

- 조사일: 2026-11-29
- 대상: Si 웨이퍼 주입 직후의 화학적 도펀트 선량 및 표면 법선 방향 깊이 분포. 후속 확산·활성화·전기적 특성은 별도 공정.
- 관점: 공개 데이터, 원시 자료 위치, 반복 가능한 비교 사례, 코드·재현 패키지, 이용 조건과 데이터 계보. 일반 이론의 반복이 아니라 실제로 어떤 증거를 TAKT 공통 물리 엔진에 연결할 수 있는지를 판정한다.
- 기존 보고서: GitHub 플러그인으로 master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S109/webgpt.md (blob 491576e808184772e0d838e7d68f7a10875d66a7) 를 읽었다. 기존의 NIST SRM 2133/2134/2137, Oosterhoff, Hobler, LSS, SIMS 표준과 SRIM 계수는 기준 참조로만 유지한다. 추가 발굴한 자료를 우선한다.
- 방법: 일반 채팅의 웹 검색, 논문 원문/공식 저장소/공개 코드 문서 확인. Deep Research 미사용. 여기서 실제 데이터 파일을 다운로드·전처리하거나 외부 솔버를 실행한 것은 아니다.
- 판정: **[확립]** 정의 또는 출처가 직접 뒷받침하는 사실, **[관행]** 해당 도구·실험의 방법, **[조건부]** 모델 가정·적용 한계·논쟁, **[제안]** 프로젝트용 설계(승인된 요구사항이나 실험 성적 아님), **not found** 이번 조사에서 확인하지 못함. 공개 열람과 재배포 권한은 별도다.

## 0. 결론: 데이터 계보를 먼저 분리하라

[제안] 기존 보고서의 전하량 적산 + 깊이 커널 모델을 유지하되, **입사 선량·잔류 선량·깊이 형상 각각의 증거를 독립 관리**한다. 실험 표에서 도출한 계수, 정지력 측정값, BCA 계산값, 계산 결과를 근사한 조회표, 구현 검사용 합성 데이터를 동일한 정답지로 섞으면 안 된다.

| 우선순위 | 새로 확보할 자료 | 가능한 검증 | 아직 불가능한 검증 |
|---|---|---|---|
| 1 | Rubin et al. MeV B/P SIMS 표 I/II와 그림 1–7 | 종·에너지·각도·선량별 깊이 모멘트, 다가 이온 계측 계약, 채널링 반례 | 실제 전류 적산 및 점별 불확도 검증 |
| 1 | Eswara et al. 190 keV B 실측, Fig. 1(b) | 조사량 정확도 명시, 깊이 피크 및 형상, 계측-계산 차이 | 동일 fluence로 정규화한 SIMS의 독립 선량 적분 검증 |
| 2 | Lee et al. 0.5/1/2 keV B/P | 초저에너지 꼬리·잔류 선량·SIMS 한계, anneal 분리 | 모든 점의 원시 깊이 농도·독립 잔류 선량 |
| 2 | Crystal-TRIM 1.0.0 (2026년 공개 패키지) | 단결정 채널링 및 손상 상태 계산 비교 | 실험 정확도 자체 인증 |
| 2 | IAEA 전자 정지력 DB | 전자 정지력 계수와 원문별 관측 범위, hold-out stopping 테스트 | 단독으로 깊이 straggle·채널링·입사 전류 검증 |
| 3 | RustBCA / OpenTRIM / iradina | 비정질 표적 BCA 교차검증, 분포 및 손실 장부 | 결정 채널링, SIMS 실측 정확도 보장 |
| 보완 | Jung B/BF₂, IMEC 2026 B 표준, Clegg round-robin | 분자종 경계, SIMS 교정·기관 간 재현성 | 보편 공정 모델 검증 |

출처: Rubin https://doi.org/10.1109/IIT.1996.586451 ; Eswara https://doi.org/10.1557/mrc.2019.89 ; Lee https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf ; Crystal-TRIM https://doi.org/10.14278/rodare.5102 ; IAEA https://nds.iaea.org/stopping ; RustBCA https://doi.org/10.21105/joss.03298 ; OpenTRIM https://github.com/ir2-lab/OpenTRIM ; iradina https://doi.org/10.1016/j.nimb.2011.07.004 ; Jung https://doi.org/10.4313/TEEM.2010.11.3.120 ; IMEC https://doi.org/10.1116/6.0005611 ; Clegg https://doi.org/10.1002/sia.740060403 .

**가장 중요한 신규 발견:** 2026-10-19 공개된 Crystal-TRIM 버전 고정 패키지는 채널링 계산의 재현 후보이며, 공개 SIMS 실험 중 Rubin 자료는 전하 상태·particle current·각도·깊이 모멘트를 함께 제시한다. 그러나 두 자료를 연결해도 완전한 장비 원시 시계열 및 독립 잔류 선량 측정은 확보되지 않았다. 따라서 본 연구의 판정은 '검증 준비 가능'이지 '물리 정확도 검증 완료'가 아니다. https://rodare.hzdr.de/record/5102/export/csl ; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 .

## 1. (a) 입력 계측 및 데이터 계약 — 공개 자료에서 실제로 복원할 수 있는 것

### 1.1 공정 경계

[제안] 입력은 웨이퍼 표면 도달 직전의 종·전하 상태·운동에너지 분포·입사 전류·스캔·층 구조·결정 방향·온도·이전 손상이다. 출력은 종료 시각의 화학 농도, 입사/잔류/반사/투과 원자수, 투영 깊이 모멘트 및 적용 영역 플래그다. SIMS 분석 빔은 주입 빔이 아니며, 주입 공정 종료 이후의 측정 연산자로 분리한다. 실제 열처리 곡선도 별개 실험으로 분류한다. Eswara의 두 종류 SIMS 분석과 Lee의 주입 전후 열처리 비교가 이 구분을 뒷받침한다. https://doi.org/10.1557/mrc.2019.89 ; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf .

| 필드 | 단위 | 실제로 확인·보존할 값 | 공개 실험에서의 빈칸 |
|---|---|---|---|
| species, isotope | 원소·동위원소 ID | 분석된 빔 종과 전하 상태, 분자 이온이면 관심 원자 수 | 일부 자료의 동위원소·분자 해리 분율 |
| charge state z | 정수 | 분석자 설정 및 웨이퍼 도달 종별 전하 진단 | 모든 표본의 중성화 분율 |
| current_kind, I(t) | A 또는 particle-equivalent A | Faraday 계측 전류인지 particle current인지 구별, 전류계 교정, 이차 전하 억제, off 시각 | Rubin은 대표 particle current만; Eswara의 실시간 전류는 not found |
| A_scan, w_j(t) | cm², 무차원 | 웨이퍼 실제 조사 면적, 배제 영역, overscan, 스캔 위치와 도달 분율 | Rubin 면적·스캔 로그 not found; Eswara는 기하 정보만 |
| E(t) | keV/ion | 가속·감속 이후 웨이퍼 도달 에너지, 에너지 spread 및 교정 | 실험별 교정된 분포·시계열 not found |
| tilt, twist, miscut | deg | 표면 법선·결정축·회전 기준, 빔 방향 분포 | 실측 miscut 및 각도 공분산 |
| sample/material state | nm, K, 조성 | 결정 상태, 산화막, 손상/PAI 이력, 온도·주입 순서 | 실제 손상 지도 및 온도 로그 |
| D_inc, D_ret, C(x) | ions/cm², atoms/cm², atoms/cm³ | 입사량은 독립 빔 계측, 잔류는 독립 원자수 측정, 농도는 별도 RSF/깊이 교정 | 완전한 세 관측량의 공동 원시 파일 not found |

근거: Rubin §II https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 ; Eswara Experimental methods https://doi.org/10.1557/mrc.2019.89 ; Jung https://doi.org/10.4313/TEEM.2010.11.3.120 ; 기존 보고서의 Faraday cup 근거 https://doi.org/10.1039/C4AN02316A ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-39.pdf .

### 1.2 중요한 신규 계측 사례: 다가 이온의 particle current

[확립/정의] 양의 단원자 이온의 전하 상태 z에 대하여 기본전하 e=1.602176634×10⁻¹⁹ C. 전기 전류 I_el[A]와 입자수율 Ndot[ions/s]는 I_el=|z|e Ndot. particle-equivalent current I_p=e Ndot이므로 I_el=|z|I_p. 출처: https://physics.nist.gov/cuu/Constants/Value/e.html ; Rubin의 pμA 표기와 전하 상태 https://doi.org/10.1109/IIT.1996.586451 .

$$
\Delta D_{s,j,k}^{inc}={1\over A_j}\int_{t_k}^{t_{k+1}} w_{s,j}(t)\dot N_s(t)\,dt,\qquad
\dot N_s=
\begin{cases}
I_{el,s}/(|z_s|e)&\text{electrical current}\\
I_{p,s}/e&\text{particle-equivalent current}
\end{cases}
$$

s: 종·전하 상태, j: 조사면 셀, k: 틱, A_j[cm²], w[0,1]: 해당 면에 도달하는 비율, ΔD_inc[ions/cm²]. w의 총합은 overscan 등 손실을 반영한다. 이산식은 전하 보존으로부터의 구현 제안이다. 단원자 아닌 경우 관심 원자 수 ν_s를 곱하며, 잔류율은 독립 결정한다. 중성 입자는 전류만으로 식별할 수 없다. 기준 계측: https://doi.org/10.1039/C4AN02316A .

[제안/합성 단위 테스트] 100 cm², 150 pμA, B²⁺, 전량 도달, 10¹⁴ ions/cm² 목표. I_p=150×10⁻⁶ A, I_el=300×10⁻⁶ A, 필요한 particle-equivalent charge=1.602176634×10⁻³ C, 시간=10.68117756 s. 이 값을 실제 장비 측정으로 오해하지 말 것. pμA 값을 전기 전류로 해석하여 z=2로 다시 나누면 입사량을 절반으로 예측한다. 이 케이스의 종·전류 설정의 선례는 Rubin 논문의 B²⁺이나 면적·시간은 본 보고서가 선정한 가상값이다. https://doi.org/10.1109/IIT.1996.586451 ; https://physics.nist.gov/cuu/Constants/Value/e.html .

[제안] tick 중 beam-off, 종·에너지 변화, 면적/스캔 이벤트를 보존하여 적분한다. 에너지는 단순한 단일 전위 가속이면 E_keV=|z|V_eff/1000 (V_eff[V])이나 다단 가속기에서 레시피의 최종 MeV 값과 전압값을 혼동하지 않는다. 전류 종류와 전하 상태가 불명확하면 실제 beam dose PASS 금지. 자료의 관측량과 장비 스키마는 동일하지 않다.

### 1.3 실제 면적의 부분 검증 자료

Eswara et al. (2019), MRS Communications 9, 916–923, Experimental methods: 4 inch (100) Si 웨이퍼, 가장자리 약 3 mm 배제, 190 keV B, 10¹⁶ ions/cm². 공칭 지름과 배제 폭을 사용한 원형 면적 근사는 A=π(5.08−0.30)²≈71.8 cm²이다(본 보고서 유도, 실제 스캔 유효면적의 직접 계측값 아님). 이를 4 inch 전체 원 면적과 혼동하지 말고 실제 마운트·scan map을 확인해야 한다. 원 논문은 웨이퍼 조사 균일도·절대 선량 정확도가 각각 1%보다 좋다고 명시하지만 전류계 원시값·정의된 coverage factor와 실제 유효 면적 측정 표는 not found. https://doi.org/10.1557/mrc.2019.89 .

## 2. (b) compact model과 데이터/코드의 연결 방식

### 2.1 깊이 분포 커널의 공통 인터페이스

[제안] 기존 보고서의 Gaussian/Pearson/dual-Pearson을 다른 솔버가 만든 CDF 또는 관측 CDF로 교체 가능하게 한다. 이렇게 하면 물리 엔진에 BCA 충돌 적분기를 직접 넣지 않아도 된다. 기준: Hobler et al. (1987), Solid-State Electronics 30, 445–455, https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf ; Rubin et al. (1996), Pearson IV 실험 피팅, https://doi.org/10.1109/IIT.1996.586451 ; Crystal-TRIM https://doi.org/10.14278/rodare.5102 .

깊이 bin i 경계 x_i,x_{i+1}[cm], 층 내 농도 C_i[atoms/cm³], 잔류선량 D_ret[atoms/cm²], 두께 h_i=x_{i+1}−x_i. K(x|s,E,θ,φ,m,d,T,D)[cm⁻¹]는 잔류 원자의 조건부 깊이 확률밀도, F(x)=∫₀ˣK(u)du는 CDF. m: 재료·층, d: 손상 상태, T[K], D: 이전 누적 선량. η: 해당 물질에 잔류하는 원자의 분율.

$$
\Delta D^{ret}_k=\eta_k \nu_s\Delta D^{inc}_k,\qquad
C_i^{k+1}=C_i^k+{\Delta D^{ret}_k\over h_i}[F_k(x_{i+1})-F_k(x_i)].
$$

잔류 범위 전체를 포괄하는 bin이면 Σ_i h_i(C_i^{k+1}−C_i^k)=ΔD_ret. η로 이미 손실을 계산했다면 커널에서 손실을 다시 차감하지 않는다. 반사, 투과, 기판 밖 도달, 재스퍼터링으로 인한 기존 원자 제거는 별도 장부로 기록하며, 손실 원자를 잔류 커널 정규화로 되살리지 않는다.

Gaussian 후보:

$$
g(x;\mu,\sigma)={\exp[-(x-\mu)^2/(2\sigma^2)]\over \sqrt{2\pi}\sigma},\quad
F(x)={\Phi((x-\mu)/\sigma)-\Phi(-\mu/\sigma)\over
\Phi((L-\mu)/\sigma)-\Phi(-\mu/\sigma)}\quad(0\le x\le L).
$$

L[cm]: 잔류 영역 끝, Φ: 표준정규 CDF, μ·σ[cm]: 비절단 모수. 절단하면 실제 모멘트와 달라지므로 그대로 실측 R_p/straggle이라고 부르지 않는다. 비대칭 또는 채널링이 있으면 F_mix=(1−f_ch)F_random+f_ch F_channel, f_ch는 잔류 원자수 기준 혼합 분율. 각도·손상·에너지 및 선량 의존성을 보존한다. 혼합분율의 독립 공개 범용 표: not found.

[확립/정의] W=[a,b]라는 공통 관측창에서

$$
D_W=\int_a^b C(x)dx,\quad
R_{p,W}={\int_a^b xC(x)dx\over D_W},\quad
\sigma_W=\sqrt{{\int_a^b (x-R_{p,W})^2 C(x)dx\over D_W}}.
$$

D_W[atoms/cm²], R_p 및 σ[cm 또는 nm], x_peak=argmax C(x)와 R_p는 다른 관측량이다. Rubin의 모멘트는 Pearson IV 피팅에서 얻었으므로 전 깊이 적분 모멘트로 치환 금지. 근거: https://doi.org/10.1109/IIT.1996.586451 ; https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf .

### 2.2 정지력 데이터는 어디에 사용하나

[확립/정의] 전자·핵 정지력을 S_e,S_n[keV/cm]로 두면 연속 감속 경로 길이 근사는

$$
R_{\rm path}=\int_0^{E_0}{dE\over S_e(E)+S_n(E)}.
$$

이는 충돌에 따른 방향 변화가 포함된 투영 깊이 R_p와 같지 않으며, straggle은 평균 정지력만으로 결정할 수 없다. IAEA DB가 전자 정지력만을 대상으로 한다는 점을 적용 계약에 넣는다. https://nds.iaea.org/stopping ; Lindhard et al. 1963 https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-33-14.pdf .

[제안/단위 유도] 표에 정지 단면적 s_e가 eV/(10¹⁵ atoms/cm²) 단위의 수치로 제공된다면 S_e[keV/cm]=s_e n/(10¹⁵×10³), n[atoms/cm³]: 표적 원자수 밀도. 실제 데이터 파일의 단위·에너지가 keV/ion인지 keV/u인지 먼저 확인한다. 주입 에너지를 질량으로 나눈 값과 혼동하지 않는다. SRIM의 단위 목록 참고: https://www.srim.org/SRIM-Module.htm .

## 3. (c) 새로 확보한 계수·데이터 범위 및 유효 영역

### 3.1 Rubin, Shaw, Jones, Wilson — MeV 영역 모멘트 표

Leonard Rubin, Winfred Shaw, Mary A. Jones, Robert G. Wilson, 1996, Proceedings of the 11th International Conference on Ion Implantation Technology, 567–570 (저작권 표기 1997), “Ranges and moments of depth distributions of boron and phosphorus implanted into silicon in the energy range 1.7–5.0 MeV with an Eaton NV-GSD/VHE implanter”. DOI https://doi.org/10.1109/IIT.1996.586451 . 공개 열람 원문은 미국 특허 심판 증거문서 Intel Ex. 1041의 4쪽 사본 https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 이다. 공개 열람 가능한 IEEE 논문 사본이지 CC 라이선스 데이터셋은 아니다.

[확립, 해당 실험] §II에는 bare Si, 기계식 스캔, 냉각으로 50°C 미만, B 1.7/2.3/3.0 MeV의 B²⁺(저에너지 두 조건 150 pμA, 최고 에너지 115 pμA), P 3/3.5 MeV의 P²⁺ 500 pμA, P 4/4.5/5 MeV의 P³⁺ 90 pμA가 기재된다. 일반 dose matrix는 10¹³–2×10¹⁴ cm⁻²이고 선택 조건은 10¹⁵–10¹⁶ cm⁻²까지 확장한다. 방향은 0°/0°, 5.2°/16.7°, 7°/27°. B는 산소 SIMS primary 및 양의 secondary, P는 Cs primary 및 음의 secondary를 사용했다. 출처: 위 원문 §II.

[확립, 해당 표] Table I/II의 선택된 실험 모멘트. 원문의 μm를 nm로 환산하였다. 아래 여섯 B 값과 P 세 값은 각각 표에서 선택한 관측/피팅 레코드이며, 전체 원표를 대신하지 않는다. R_m(모드 깊이)와 R_p(평균), ΔR_p(폭)를 별도 보존한다.

| 이온 | E (MeV) | D (cm⁻²) | tilt/twist (deg) | R_m (nm) | R_p (nm) | σ (nm) | 왜도 |
|---|---:|---:|---|---:|---:|---:|---:|
| B | 1.7 | 1e14 | 7/27 | 2610 | 2579 | 178 | −1.40 |
| B | 2.3 | 1e14 | 7/27 | 3285 | 3242 | 181 | −1.47 |
| B | 3.0 | 1e14 | 7/27 | 3862 | 3830 | 186 | −1.29 |
| B | 1.7 | 1e14 | 0/0 | 2600 | 2619 | 201 | +0.84 |
| B | 2.3 | 1e14 | 0/0 | 3298 | 3356 | 262 | +1.81 |
| B | 3.0 | 1e14 | 0/0 | 3904 | 4030 | 324 | +2.58 |
| P | 3.0 | 1e13 | 5/17 | 2323 | 2250 | 265 | −1.44 |
| P | 4.0 | 1e14 | 7/27 | 2908 | 2839 | 285 | −1.83 |
| P | 5.0 | 1e14 | 7/27 | 3248 | 3177 | 289 | −1.45 |

출처: p.570 Tables I, II, https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 . 표의 숫자는 SIMS-Pearson IV 적합치이지 정지력 자체 측정치가 아니다. 원문에는 B의 실험 행에서 첨도를 ∞라고 표시한다. 이를 유한한 숫자로 바꾸거나 수치 최적화의 4차 모멘트 타깃으로 넣지 않는다. 원문 전체 표에는 계산 행을 포함해 Table I 12행, Table II 12행으로 추출되며, 실험 행과 TRIM92 행을 구분한다(웹 추출 표의 행 수, 원본 PDF의 스크린샷 재대조 실패).

[유도] 선택한 같은 fluence의 B 세 에너지에서 7/27° 조건의 R_p는 2579–3830 nm, σ는 178–186 nm, 0/0°에서 각각 2619–4030 nm 및 201–324 nm이다. 예를 들어 3 MeV에서 σ(0°)/σ(7°)=324/186≈1.74, 평균 깊이 차이는 200 nm. 즉 고정된 E·D에 대해서도 각도에 따라 폭·왜도가 바뀌며 대칭 Gaussian 하나로 두 조건을 표현할 수 없다.

[조건부/자료 결함] 저자들이 제시한 본문 일부의 백분율과 표시 표에서 직접 계산한 값이 일치하지 않는 항목이 있다. 예: Table I의 1.7 MeV, 1e14 행의 폭 증가율은 (201−178)/178=12.9%인데 본문은 비교 폭 증가를 49%로도 기술한다. Table II의 TRIM92 R_p는 실험값보다 작은 행들이나 본문의 차이 부호 설명은 명확하지 않다. 비교 집합/분모가 다른지, 원문 오탈자 또는 웹 추출 오류인지는 not found. 수치 검증은 원본 표 재확인 뒤 row-wise 오차 정의로 계산한다. B range 비교에서 저자는 약 5% 실험 오차를 언급하지만 이는 현대 k=1 또는 k=2 표준불확도와 같지 않다. 점별 농도·모멘트 공분산, 절대 fluence 추적성, 시료별 실측 miscut/scan 로그, 원시 CSV 모두 not found. 출처: 동일 원문 §IV 및 표.

[제안] 이 표의 정당한 사용 범위는 해당 장비·종·조건별 **피팅 모멘트 벤치마크**이다. 0.5–10 keV에 외삽하지 말고, B/P 전하·입사 각도 비교를 separate case로 저장한다. Fig.1–7의 공개 그래프는 digitization 후보이고 저작권을 확인하기 전 전체 이미지/표를 제품에 포함하지 않는다.

### 3.2 초저에너지 데이터 — 한국 실험에서 모델의 적용범위 밖을 시험

Youn-Seoung Lee, Won-Jun Lee, Myeung Hee Lee, Sa-Kyun Rha, 2008, Journal of Surface Analysis 14(4), 420–423, “Study of Implanted B⁺ and P⁺ Ions into Si (100) for Ultra Shallow Junction by SIMS”. 공개 PDF https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf .

[확립, 해당 실험] HF로 자연 산화막 제거, (100) Si에 단일 양전하 B/P 0.5, 1, 2 keV, 각 10¹⁵ atoms/cm², tilt 7°. SIMS Cameca IMS-6f, O₂⁺ 2 keV, 250×250 μm² 분석 raster, crater 깊이 profilometer Tencor P-2, 별도 KRISS B 및 CEA P 표준 사용. 깊이축 accuracy ±5%, precision 2%를 보고했다. anneal 조건(950/1000/1050°C, 10 s)은 제외하고 as-implanted만 선택한다. §2 및 p.421.

- Fig.1(a,b), p.421: 1 keV B/P의 주입 직후 및 RTA별 곡선. 두 개의 주입 직후 농도 곡선을 얻을 수 있다.
- Fig.2(a), p.421: 2종×3 에너지의 문턱 농도 10¹⁸ atoms/cm³ 깊이 X_j (주입 직후 6개 조건). X_j는 평균 깊이/전기적 접합이 아니다.
- Fig.3, p.422: 동일 에너지별 SIMS 잔류량. 그림 y축에 atoms/cm³로 표기되어 있으나 면적 적분 dose의 차원은 atoms/cm²이다. 원시값 확인 없이 단위 오류를 자동 정정하지 말고 데이터 플래그로 둔다.
- 파일: 4쪽 PDF, 저작권 Surface Analysis Society of Japan(2008), 별도 CC/원시 데이터 라이선스 not found. 원시 농도 CSV와 농도 절대 불확도, 독립 입사량 측정의 교정·전류 로그, 독립 잔류량 not found.

[제안] 과거 10–300 keV MC 계수표의 외삽 실패 테스트로 사용하고, 정확한 R_p/σ를 공개된 X_j에 맞춰 학습하지 않는다. 계수 범위와 관측 에너지 범위를 구별한다. 출처: 위 논문 Fig.1–3; 기존 보고서 계수의 범위 https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf .

### 3.3 분자종 및 이력 의존성 — 별도 스트레스 테스트

Won-Chae Jung, 2010, Transactions on Electrical and Electronic Materials 11(3), 120 이하, “A Study on Distributions of Boron Ions Implanted by Using B and BF₂ Dual Implantations in Silicon”, https://doi.org/10.4313/TEEM.2010.11.3.120 ; HTML 원문 https://oak.go.kr/central/journallist/journaldetail.do?article_seq=10157 . OAK에 CC BY-NC 표시.

[확립, 해당 실험] (100) As-doped n-type Si, nominal 7° tilt, 15 keV ¹¹B와 67 keV ⁴⁹BF₂ 단독 각 3×10¹⁵ cm⁻², 이중 주입은 각각 1.5×10¹⁵ cm⁻². Fig.2에 세 SIMS B 프로파일, Table 1 분석 조건. §2에 후속 RTA 1050°C 30 s도 기재된다. Fig.2의 시료별 전체 열 이력을 원본으로 확정하기 전 주입 직후 데이터로 승격하지 않는다. SIMS 장비 CAMECA IMS 7f. 입력 입자종, 에너지/선량을 구별하는 데이터이지 BF₂ 결과를 단원자 B의 독립 검증에 넣는 자료가 아니다. 출처: 위 원문.

[제안] 분자 이온의 단순 등속 해리 근사에서 각 구성 원자의 초기 운동에너지는 E_a≈(m_a/M_molecule)E_molecule(해리 에너지, 상관 충돌, 손상 등 무시). 67 keV×11/49≈15.0 keV B라는 산술 예시는 두 실험을 비교하는 시작점일 뿐, 동일 깊이 분포 보장을 뜻하지 않는다. Crystal-TRIM의 분자 모델 논문 M. Posselt (1995), NIM B 102, 167–172, https://doi.org/10.1016/0168-583X(95)80136-A 는 BF₂ 35/65 keV의 방향·선량 의존 계산을 보고한다. 라이선스 별개; 원시 CSV·독립 fluence와 불확도 not found. OAK 자료는 비영리 이용 조건을 고려하여 상용 엔진 탑재 전 별도 권한 확인.

### 3.4 계수의 데이터 분류와 허용 범위

| 계수/관측 | 확보된 범위 | 상태와 조건 |
|---|---|---|
| R_p,σ,왜도(B MeV) | 위 표 수치 | 실측 프로파일의 피팅, 7/27° 및 0/0° 분리 |
| R_p,σ(P MeV) | 선택 행 2250–3177 nm, 265–289 nm | 실측 피팅, 같은 선량/각도 전역 범위가 아님 |
| 저에너지 X_j | E=0.5–2 keV, D=1e15 cm⁻² | SIMS 문턱 깊이, R_p와 별개 |
| 중에너지 피크 | E=190 keV B, D=1e16 cm⁻², nominal 7°/22° | Eswara Fig.1(b), 형상 및 피크 확인용 |
| S_e(E) | IAEA 종/표적별 측정 범위 | 다운로드 후 B→Si, P→Si, As→Si의 실제 최소/최대와 점수 산출 필요. 이번 조사 수치 not found |
| f_ch, η, 손상 진화 계수 | 범용 표 not found | 개별 조건/별도 측정 필요 |
| 전류 보정계수, scan 효율, beam neutral fraction | not found | 장비별 교정 필요 |

출처: https://doi.org/10.1109/IIT.1996.586451 ; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf ; https://doi.org/10.1557/mrc.2019.89 ; https://nds.iaea.org/stopping . 저·중·고에너지 자료가 있다고 그 사이 전 구간의 보간이 독립적으로 검증됐다고 판단하지 않는다.

## 4. (d) 공개 실측 자료, 원본 위치와 재사용 조건

### 4.1 신규 최우선 실측 자료: Eswara et al., 190 keV B

Santhana Eswara, Alisa Pshenova, Esther Lentzen, Gizem Nogay, Mario Lehmann, Andrea Ingenito, Quentin Jeangros, Franz-Josef Haug 등, 2019, MRS Communications 9, 916–923, “A method for quantitative nanoscale imaging of dopant distributions using secondary ion mass spectrometry: an application example in silicon photovoltaics”. DOI https://doi.org/10.1557/mrc.2019.89 ; 공개 원문 https://www.cambridge.org/core/services/aop-cambridge-core/content/view/21A02844E85FB24B49FECC2D24550980/S2159685919000892a.pdf/a-method-for-quantitative-nanoscale-imaging-of-dopant-distributions-using-secondary-ion-mass-spectrometry-an-application-example-in-silicon-photovoltaics.pdf .

| 항목 | 확인한 내용 |
|---|---|
| input | Si (100), 4 inch, edge exclusion 약 3 mm; B 190 keV, nominal fluence 10¹⁶ ions/cm², 7° tilt/22° twist |
| 조사량 불확도 | 실험에서 명시한 dose 절대값 및 균일도 accuracy 각각 1%보다 좋음; coverage factor 및 독립 측정 원시 trace not found |
| 1D SIMS | Cameca SC-Ultra, O₂⁺ primary 7 keV, 85 nA; 추정 depth resolution 약 10 nm 및 약 20 nm/decade의 slope; crater 깊이 profilometer |
| 위치 | p.918 Fig.1(b) 실측 1D 깊이 곡선, 2D 단면 신호 및 SDTRIMSP 계산 곡선; Experimental methods p.917 |
| 관측 규모 | 한 개의 이온주입 reference 시료 프로파일, 그림의 cross-sectional SIMS 및 별도 PV 시료; 논문 8쪽 |
| 피크 | 실측 약 4.8×10²⁰ atoms/cm³ 및 약 500 nm; 저자 보고 계산-실측 피크 위치 차이 약 100 nm |
| 권리 | 논문 CC BY 4.0; 인용·라이선스 표시·변경 표시를 준수해 그림 추출 가능. 보충 데이터 별도 권리·원시 파일 not found |
| 보충 자료 | 논문 말미는 DOI에서 Supplementary Material 제공을 안내; 이번 조사에서 해당 파일 내용/크기 확인 not found |

출처: 위 논문 Experimental methods 및 Fig.1과 Results; CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ .

[조건부] SIMS 농도는 알려진 주입 dose로 신호 적분을 정규화하였다. 따라서 dose accuracy가 별도로 제시되어도 Fig.1(b) 곡선의 면적이 입력 dose와 일치하는 것은 독립 잔류량 검증이 아니다. 깊이 형상과 농도 교정의 분리를 요구한다. 계산과 계측 trailing-edge 차이는 저자들이 sputter 중 혼합과 조사 유도 확산 가능성을 함께 언급한다. 1D 깊이 분해능은 피크 위치의 표준불확도가 아니며, 그림 digitization 오차도 별도. 실제 시료의 beam current, z, 독립 잔류 fluence, 점별 공분산, 원시 CSV not found.

[제안] 이 사례를 MC/LUT 후보와 독립적인 **형상 시험용**으로 채택한다. 이미 해당 연구의 계산값을 학습에 포함한다면 SIMS 형상 데이터와 계산값의 계보를 구분한다.

### 4.2 메트롤로지 독립성 — 공동 기준과 round-robin

| 자료 및 출처 | 규모/확보 방법/권리 | 검증 가치·한계 |
|---|---|---|
| Morris, Bai, Merkulov, Meersschaut, 2026, JVST A 44(5), 053206, https://doi.org/10.1116/6.0005611 | IMEC 기관 레코드 https://imec-publications.be/entities/publication/df28afdd-9874-4f38-8ba6-ff694e4e8cac/full 에 6쪽 published PDF 1.17 MB. 라이선스, 파일 전문 및 수치 원표 not found | 두 동위원소 표준(기존 NIST ¹⁰B와 IMEC ¹¹B), 두 SIMS 플랫폼 및 O₂⁺/Cs⁺ 350 eV 분석 조건에서 RSF 비교. 초저에너지 분석에서 새 표준의 불확도 감소를 보고(공개 초록 수준); 실제 도펀트 주입 에너지 350 eV라는 뜻이 아니다. 새 기준물질의 입사 fluence·농도 원표·구입 방법 not found |
| Clegg, Morgan, de Grefte, Simondet, Huber, Blackmore, Dowsett, Sykes, Magee, Deline, 1984, Surface and Interface Analysis, https://doi.org/10.1002/sia.740060403 | IBM 공개 초록 https://research.ibm.com/publications/a-comparative-study-of-sims-depth-profiling-of-boron-in-silicon ; 9대 SIMS, 6가지 장비 유형, 동일 Si(B) 시료. 저작권 Wiley, 개별 곡선 원시 데이터·입사량 not found | 10¹⁵–10²¹ cm⁻³ 범위에서 폭 지표 약 10% 이내 일치, memory effect 및 primary beam 특성 차이. 기관 간 재현성 단서이지 신규 SIMS 정확도 허용오차 아님. IBM 페이지 게시 2004년, 원저작권/논문은 1984년 |
| Simons, Chi, Kim, 2005, Surface and Interface Analysis, https://www.nist.gov/publications/quantitative-measurement-arsenic-implant-dose-sims | NIST 공개 연구 초록; ISO TC201/SC6 round-robin 진행 소개. 개별 참여 실험 파일, 완료 성적 및 데이터 라이선스 not found | As SIMS matrix reference, normalization, detector count losses를 계측 위험으로 추가. 이 자료는 챌린지 데이터셋이 아님 |

[제안] 여러 실험실 곡선의 폭 재현성을 평가하는 독립 시험과 동일 시료의 reference dose로 RSF를 정규화하는 교정 시험을 분리한다. 검사 장비의 관측 연산자 M(C_true)와 물리 커널 K는 별개 버전으로 관리한다. 위 자료들이 지원하는 것은 검증 설계이지 모든 조합의 계측오차 수치가 아니다.

### 4.3 기존 보고서 자료의 역할 보존 (중복 설명 생략)

기존의 SRM 2137은 수치화된 참조표(Table 1, p.3)와 독립 NDP 잔류량을 제공하는 우선 자료이다. SRM 2133/2134는 각각 RNAA/INAA 인증 선량 및 비인증 SIMS 그림으로 역할이 다르다. 기존 조사에서 2137의 61개 점(20–320 nm)이 확인되었으나 그것은 가공 평균표이며 raw traces가 아니다. 세 표준의 사용 권리·시료 구입 상태는 소유 단위의 인증서 및 NIST 조건을 확인한다. https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf ; https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf ; 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S109/webgpt.md .

[제안] 새 실험에서 부족한 절대 잔류 선량 참조를 NIST로 보완할 수는 있으나 서로 다른 시료의 D_ret을 서로 대입할 수는 없다. SRM 2137은 PAI ¹⁰B, 신규 Eswara는 190 keV B, Rubin은 MeV 다가 이온이므로 하나의 실험으로 합치지 않는다.

### 4.4 데이터 재사용성 요약

| ID | 접근/자료 크기 | 공개 원시 위치 | 독립 fluence 수준 | 라이선스/결함 |
|---|---|---|---|---|
| EXP-RUBIN | 공개 사본 4쪽 | pp.568–569 Fig.1–7, p.570 Tables I/II | 레시피 및 particle current 명시; 추적성 not found | IEEE copyright; 피팅값과 계산 행 혼재, 일부 본문-표 차이 |
| EXP-ESWARA | OA 논문 8쪽 | p.918 Fig.1(b) | 외부 조사 기관 accuracy 보고; SIMS 농도 축에 동일 dose 사용 | CC BY 4.0; 원시 CSV not found |
| EXP-LEE | 공개 PDF 4쪽 | p.421 Fig.1/2, p.422 Fig.3 | nominal 1e15; 독립 전류 기록 not found | 저작권, Fig.3 단위 의문, 초저에너지 표면계측 |
| EXP-JUNG | OAK 공개 HTML/PDF, Fig.2 3곡선 | §2/3, Table 1, Fig.2 | 설정 dose; 독립 교정 not found | CC BY-NC, 열 이력 확인 필요 |
| MET-IMEC | 기관 PDF 1.17 MB | 기관 메타데이터/DOI; 그림 번호 not found | 표준 RSF 비교, 독립 주입 fluence not found | 라이선스·원시 파일 not found |
| MET-CLEGG | 공개 초록 | 원시 데이터 not found | 동일 표준 시료 round-robin, 입사량 not found | 저작권, 전체 표 미확인 |
| EXP-SRM2137 | NIST 인증서 | Table 1, Fig.1 | 독립 잔류량 인증; 실제 입사 전류 이력 not found | 비인증 깊이 자료; 절대 선량과 형상 구분 |

전체 URL: https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 ; https://doi.org/10.1557/mrc.2019.89 ; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf ; https://oak.go.kr/central/journallist/journaldetail.do?article_seq=10157 ; https://imec-publications.be/entities/publication/df28afdd-9874-4f38-8ba6-ff694e4e8cac/full ; https://doi.org/10.1002/sia.740060403 ; https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf .

## 5. 데이터베이스 — 실험 정지력과 계산 기반 보간 계수

### 5.1 IAEA Electronic Stopping Power Database (SPDB)

C. C. Montanari, P. Dimitriou, L. Marian, A. M. P. Mendez, J. P. Peralta, F. Bivort-Haiek, 2024, NIM B 551, 165336, https://doi.org/10.1016/j.nimb.2024.165336 . 공식 사이트 https://nds.iaea.org/stopping ; API 안내 https://nds.iaea.org/stopping/api ; 버전 https://nds.iaea.org/stopping/versions .

[확립] 열람된 공식 스냅샷 2026-01 (2026-01-28 공개)은 약 1 MB 압축 자료, 4,440 experiments, 64,612 datapoints, 745 references, 3,126 authors를 표기한다. 전체 수치이며 B/P/As→Si만의 규모가 아니다. 공식 뉴스에는 2026-09-25 신규 릴리스 알림도 있었으므로 위 스냅샷을 현재 최신이라고 단정하지 않는다. 신규 버전의 정확한 파일 크기/행 수와 세 대상 조합의 통계는 not found. https://nds.iaea.org/stopping ; https://nds4.northeurope.cloudapp.azure.com/ .

[관행] 공식 사이트 Search by Ion or Target에서 B/Si, P/Si, As/Si를 따로 선택하고 data/references를 내려받는다. API에서 쌍별 결과와 참고문헌별 결과를 얻을 수 있도록 안내한다. 직접 API 접속과 버전 페이지가 이번 웹 도구에서 실패하였으므로 특정 pair의 레코드 ID, 행 수, 최소·최대 에너지, 오차 컬럼 완전성은 not found. API 명세의 source: IAEA 현대화 발표 https://conferences.iaea.org/event/366/contributions/29491/attachments/15782/26525/StoppingPowerDatabase.pdf ; 공식 페이지 링크 https://nds.iaea.org/stopping/api . 파일 수신 후 단위·원 논문·계측 조건·원시/보정값을 확인한다.

[조건부/데이터 결함] 2024 분석은 1,526 ion-target systems 중 913개(약 60%)가 데이터셋 하나뿐이고 233개가 두 개이며 에너지 범위가 겹치지 않을 수도 있다고 보고했다. SRIM-2013에 사용된 과거 실험과의 일치는 독립 확인이 아니라고 명시한다. 연구의 2013년 이후 데이터 비교에서 평균 차이가 11.4%였다는 수치 역시 전체 시스템에 대한 통계이지 Si 도펀트의 깊이 허용오차가 아니다. 저속 중이온의 자료 부족도 지적한다. https://doi.org/10.1016/j.nimb.2024.165336 (이번 조사에서 출판사 검색 색인 본문/초록 확인, 직접 페이지 재열람은 403).

[권리] IAEA 일반 이용 약관은 출처 명시·기관 보증 암시 금지와 특정 자료 제한을 규정한다. 데이터베이스의 교육/정보 목적 무상 제공 및 제3자 권리를 별도로 명시한다. 개별 DB의 명시적 CC0/CC BY/SPDX 라이선스와 원 논문 재배포 권리는 not found. 제품 내부 저장·재배포에 대한 조건을 확인하기 전 원본 전체를 게임에 동봉하지 않는다. https://www.iaea.org/about/terms-of-use .

[제안] stopping fit은 동일 논문/실험군 전체를 train 또는 test로 분리한다. E 범위 중첩을 확인하고 저속/고속, 표적 종류를 분리한다. 각 데이터 파일에는 source publication, experiment ID, year, energy unit, target density, measurement method, measured_or_inferred, uncertainty, license, source hash를 둔다. 데이터가 없으면 계산값을 별도의 simulated label로 유지한다.

### 5.2 정지력 자료와 깊이 자료 사이에 생기는 독립성 문제

[제안] S_e fit → BCA trajectory → depth histogram → compact kernel 순서를 기록한다. 같은 SIMS 프로파일로 S_e를 조정하고 같은 프로파일에서 Rp를 비교하면 fit consistency에 불과하다. 동일 정지력 라이브러리를 쓰는 두 BCA 코드의 결과도 독립 실험이 아니다. SPDB의 후속 출판 데이터는 후보 test set이나 그 데이터가 새 코드의 학습에 이미 포함됐는지 확인한다. 근거: https://doi.org/10.1016/j.nimb.2024.165336 ; OpenTRIM의 SRIM 데이터 계보 https://github.com/ir2-lab/OpenTRIM .

[제안/지표] 실험별 에너지 E_i의 양의 정지력 y_i 및 예측 ŷ_i[동일 단위], w_i>0:

$$
\mathrm{RMSE}_{rel}=\sqrt{{\sum_i w_i[(\hat y_i-y_i)/y_i]^2\over\sum_i w_i}},\qquad
\mathrm{bias}_{rel}={\sum_i w_i(\hat y_i-y_i)/y_i\over\sum_i w_i}.
$$

무차원, ×100하면 %. 같은 논문의 많은 점이 한 실험을 지배하지 않도록 experiment-level 요약을 병기한다. 불확도 기반 weight는 공분산이 알려졌을 때만 사용한다. 이 지표는 프로젝트 제안이지 IAEA 논문의 집계 정의를 복제한 것이 아니다.

## 6. 오픈소스와 재현 패키지

### 6.1 Crystal-TRIM — 단결정 채널링 오프라인 기준 계산기

Bruno Schmidt, Matthias Posselt, 2026, RODARE software, version 1.0.0, 2026-10-19, https://doi.org/10.14278/rodare.5102 . Version-independent DOI https://doi.org/10.14278/rodare.5101 . 패키지 https://rodare.hzdr.de/record/5102/files/crystal-trim-standard-v1.0.0.zip ; 메타데이터 https://rodare.hzdr.de/record/5102/export/csl ; https://rodare.hzdr.de/record/5102/export/xm .

- 크기: 7,944,648 bytes(약 7.9 MB), MD5 a06b8c03b9ce336808b70074d3db146f. 8 worked examples, 매뉴얼·튜토리얼 및 Linux/Windows precompiled binaries를 메타데이터에서 확인했다. Fortran 77의 입력 대화/계산/후처리 3단계가 텍스트 파일로 교환한다. 실제 ZIP 내부의 파일 목록과 source build 가능성은 아직 not found.
- 라이선스: 레코드 문자 표시는 European Union Public License 1.2이나 기계 판독 URL에는 EUPL-1.1 링크가 들어가 있다. 배포 파일 내부의 LICENSE 및 원권리자에게 확인하기 전 정확한 버전/소스 재배포 권한을 확정하지 않는다. https://rodare.hzdr.de/record/5102/export/xm ; https://rodare.hzdr.de/record/5102/export/schemaorg_jsonld .
- 물리 범위: 단결정 Si/Ge/diamond, 비정질 상층(최대 10개), 손상 누적, 채널링 꼬리의 분할 표본기법. 입력과 결과를 텍스트 어댑터로 연결할 수 있다. 결정 방향과 손상 상태를 모형의 매개변수로 고정한다. 메타데이터 출처 https://rodare.hzdr.de/record/5102 .
- 검증 선례: Posselt & Biersack, 1992, NIM B 64, 706–710, https://doi.org/10.1016/0168-583X(92)95562-6 (35/200 keV B⁺, (100) Si, 채널 및 random 방향). Posselt, 1994, Radiation Effects and Defects in Solids 130/131, 87–119, https://doi.org/10.1080/10420159408219774 (0.5–1 MeV B/P, 10¹³–10¹⁴ cm⁻², 표면층·손상 고려). Posselt, 1995, NIM B 96, 163–167, https://doi.org/10.1016/0168-583X(94)00477-3 (200 keV P, 3e13/3e14/3e15 cm⁻²에서 손상 누적). 해당 논문들은 공개 초록을 확인했으며 원시 입력/측정 파일 not found.
- 알려진 모델 한계: 80 keV B 채널링 조건에서 농도형상의 dose 의존성은 설명했지만 고선량 손상 분포는 비현실적일 수 있었다고 저자들이 명시한다. https://doi.org/10.1016/0168-583X(94)95574-3 . 코드가 나온다는 이유로 손상 상태까지 검증 완료로 취급하지 않는다.

[제안] 8 예제를 재현하고 release hash를 동결, 입력 방향·재료 상태·각도 분해능을 기록한다. 고정 에너지/선량의 최종 농도만 사용하는 커널인지 시간 구간별 손상 누적 커널인지 구분한다. 이번 조사에서 패키지를 실행하지 않았으므로 실제 성능/정확도/호환성 점수는 not found.

### 6.2 RustBCA — 정적·비정질 BCA 및 원자 장부 검증

Jon T. Drobny, Davide Curreli, 2021, Journal of Open Source Software 6(64), 3298, https://doi.org/10.21105/joss.03298 . 저장소 https://github.com/lcpp-org/RustBCA ; 라이선스 https://github.com/lcpp-org/RustBCA/blob/main/LICENSE ; 동결 아카이브 https://zenodo.org/records/5337083 (v1.1.1-joss, 2021-08-30, zip/tar.gz 각각 약 7.7 MB, 두 파일 합계 15.4 MB). zip MD5 19598320e99e0c32571c0def2e16dabd, tar.gz MD5 3a560f96b35b35ebc4f927ac5e4d2c7e. 최신 코드의 기능과 2021 고정 버전이 동일하다고 가정하지 않는다.

[확립] 저장소의 코드 GPLv3 (GitHub 플러그인으로 LICENSE 본문 확인), JOSS 논문 CC BY 4.0. 두 라이선스는 다르다. README는 입사·반사·투과·변위 및 이온 최종위치 CSV, TOML 입력, Rust CLI 및 Python/C/C++/Fortran 연결, seeded PRNG, 여러 기하 및 비정질 재료 모델을 설명한다. https://github.com/lcpp-org/RustBCA ; https://joss.theoj.org/papers/10.21105/joss.03298 .

[관행] git clone 후 cargo build --release, 제공 예제의 input TOML로 실행하는 경로를 권장한다. 코드는 외부 프로세스로 연결하되 배포·링크 및 변경사항 공개 의무는 별도 라이선스 검토를 거친다. README의 재료 예제 값은 사용자가 검증해야 한다고 명시하며, 해당 코드의 광범위한 에너지 범위 설명은 B/P/As Si 깊이 모델의 독립 실측 운전 범위가 아니다. 결정 채널링 지원·해당 도펀트 raw 실측 fixture·정량 오류 예산 not found. https://github.com/lcpp-org/RustBCA .

[제안] 출력된 incident 및 implanted/reflected/transmitted counts와 잔류 깊이 histogram을 변환해 커널/손실 단위 테스트에 사용한다. 결정 채널링 검증 기준은 Crystal-TRIM이나 각도별 실험으로 따로 둔다.

### 6.3 OpenTRIM — MIT 코드와 SRIM 데이터 권리를 분리

https://github.com/ir2-lab/OpenTRIM ; 문서 https://ir2-lab.gitlab.io/opentrim ; 릴리스 https://github.com/ir2-lab/OpenTRIM/releases ; https://github.com/ir2-lab/OpenTRIM/blob/main/validation/README.md .

[확립] C++ Monte Carlo, GUI/CLI, libopentrim, Python 및 Octave binding, JSON 입력, HDF5 출력, seed/history/thread 설정. MIT 라이선스. 프로젝트 고정 릴리스 크기, 주요 논문 저자/연도/학술지, 현재 릴리스 번호: 이번 조사 not found. GitHub 플러그인으로 validation/README.md (blob bbf1551c1ca565a8df1c0495c55365267a31e763) 확인. 검증 문서는 주요 비교가 실험보다 다른 코드와 이론이라는 점과 damage generation, damage profiles, multiple scattering, defect recombination 네 종류의 비교 폴더를 명시한다.

[조건부] 저장소 README는 SRIM-2013 SRmodule.exe에서 얻은 전자 정지력 데이터를 이용한다고 밝힌다. SRIM 측은 해당 프로그램의 비상업 사용은 허용하지만 상업 소프트웨어에 포함하려면 라이선스가 필요하다고 명시한다. MIT라는 표시만으로 파생 데이터까지 모든 이용이 허가된다고 단정하지 않는다. 코드 및 개별 데이터 자산의 법적 권리 확인 전 별도 adapter 및 실험실 비교용으로 유지한다. https://www.srim.org/SRIM-Module.htm ; https://github.com/ir2-lab/OpenTRIM .

[제안] 동일 E/종/비정질 표적에 대한 RustBCA·OpenTRIM 간 Rp/σ 및 CDF 교차비교를 실행하되, shared-source 의존성을 데이터 계보에 남긴다. 반도체 결정 채널링·독립 raw SIMS 정답과 비교한 합격 시험은 not found. HDF5는 내부 공통 포맷으로 변환하고 version 및 units metadata를 유지한다.

### 6.4 iradina — 형상 기하 및 비정질 영역 후보

C. Borschel, C. Ronning, 2011, NIM B 269(19), 2133–2138, https://doi.org/10.1016/j.nimb.2011.07.004 . 공식 https://www.physik.uni-jena.de/en/40425/iradina ; 배포 https://sourceforge.net/projects/iradina/ .

[확립] GPLv3 배포 C 코드. Corteo 데이터 파일과 실행파일 필요. SourceForge에서 파일 확보 가능. 3D voxel 기하 및 비정질 표적의 이온/결함 분포를 계산할 수 있다. 공식 문서가 명시하는 한계: 결정 채널링, 동적 annealing, 온도 의존 효과 및 동적 조성 변화의 미지원. 별도 iraUI GUI는 freeware이나 오픈소스가 아니며 공식 페이지에 497 kb 압축으로 표시된다. core executable 및 data 파일 정확한 크기/고정 버전 not found. https://www.physik.uni-jena.de/en/40425/iradina ; https://sourceforge.net/projects/iradina/ .

[제안] CAD에서 추출한 격자 표면/마스크 경계의 개념 검증용이지 본 범위의 평탄 결정 Si 주입에 최우선 채택할 필요는 없다. 코드 개발자의 주의사항에 따라 결과 자체를 실측으로 승격하지 않는다.

### 6.5 다른 계산 도구와 교육용 기준선

| 자원 | 확보·권리·규모 | 검증할 수 있는 것 / 결함 |
|---|---|---|
| BYU Cleanroom Range & Straggle / Implant Profile calculators | https://cleanroom.groups.et.byu.net/rangestraggle.phtml ; https://cleanroom.groups.et.byu.net/implantcal.phtml ; 웹 입력, CSV 출력 안내(프로파일), 범위 계산 B/P/As 0–200 keV. 재배포 라이선스 및 전체 계수 파일 크기 not found | Selberherr (1984) 교재 다항식 기반의 교육용 비교. Profile calculator 자체가 검증 진행 중이라고 경고; 실험 데이터가 아님 |
| SRIM SR Module | https://www.srim.org/SRIM-Module.htm ; SR.IN 설정과 전자/핵 stopping 출력, 비상업 이용 조건. 설치 파일 크기 not found | 기존 보고서의 계산 계수 원천, 단위 변환 및 외부 LUT 비교. 독립 측정이 아니며 상용 포함 라이선스 필요 |
| MMonCa | https://github.com/MMonCa/MMonCa ; Apache-2.0, 고정 배포 크기 not found | 결정 물질 내 dopant diffusion·epitaxy KMC 후보. 주입 빔→깊이 직접 검증 fixture, 실제 사용 버전 및 저자·학술지 not found; 후속 확산 어댑터 후보로만 분류 |

[제안] BYU의 0 keV UI 허용 표기가 물리적 유효범위의 증거가 아니며 MC fit 범위를 넘어선 숫자가 나온다는 이유로 외삽 승인 금지.

### 6.6 재현 패키지·경진대회 조사 판정

공개된 version DOI 및 examples를 제공하는 Crystal-TRIM·RustBCA는 재현 가능한 계산 패키지이다. OpenTRIM validation 폴더는 코드 비교 시험이다. Clegg의 round-robin은 분석 장비 비교 실험이며 경쟁형 벤치마크가 아니다. 이온 주입의 전류 시계열 + 정답 깊이 곡선 + 독립 fluence + 공개 채점 규칙을 모두 제공하는 전용 공개 경진대회, leaderboard, 공식 blind benchmark: **not found**. 검색 대상: Zenodo/Figshare, 학술 논문·기관 저장소, GitHub, IAEA 자료. 이는 존재하지 않는다는 단정이 아니다. 근거로 확인한 후보 https://doi.org/10.14278/rodare.5102 ; https://zenodo.org/records/5337083 ; https://github.com/ir2-lab/OpenTRIM/blob/main/validation/README.md ; https://doi.org/10.1002/sia.740060403 .

## 7. (e) held-out 판정 계약

### 7.1 H-DATA-01: Rubin B 2.3 MeV 행을 떼어 놓는 후향적 재현

[제안] 기존 S109 보고서의 500 keV P hold-out을 반복하는 대신 신규 MeV 표의 B 2.3 MeV 조건을 통째로 hold-out으로 정한다. 문헌 표를 이미 읽은 상태이므로 본 보고서에서 수행한 계산은 블라인드가 아니다. 다만 새 구현의 학습·평가 파이프라인에서 전 시료 단위 격리를 강제할 수 있다.

| 구분 | 입력 및 규칙 |
|---|---|
| 학습 행 | Table I: B 1.7 및 3.0 MeV, 동일 1e14 cm⁻², 7/27° |
| hold-out | B 2.3 MeV, B²⁺, particle current 150 pμA, nominal 1e14 cm⁻², 7/27°, bare Si, 실험 냉각 <50°C |
| 입력 이력 | 단일 명목 레시피 구간으로 모델링; 실제 스캔·전류 시간·면적·입사 에너지 분포·잔류율 not found. D_inc는 명시 레시피값을 조건으로 부여 |
| 관측 | Table I의 Pearson IV 피팅 Rp,σ 및 왜도; 동일 convention 적용 |
| 동결할 모델 | Rp/σ 에너지별 선형 보간(단지 기준선). 선량·각도 외삽 금지 |
| 판정 단위 | Rp와 σ 오차 nm; 상대 오차 %, shape는 digitize 가능할 경우 dex 및 꼬리 분율 pp |
| 배제 조건 | 동일 시료의 Fig.1–3 혹은 다른 각도 모멘트를 학습에 섞지 않음. 실제 beam dose 정확도·잔류량 검증 아님 |

출처: https://doi.org/10.1109/IIT.1996.586451 ; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 .

[유도, 예시] λ=(2.3−1.7)/(3.0−1.7)=6/13. Rp_hat=(1−λ)2579+λ·3830=3156.38 nm, σ_hat=(1−λ)178+λ·186=181.69 nm. 공개된 hold-out 행 Rp=3242 nm, σ=181 nm과 비교하면 e_R=−85.62 nm(−2.64%), e_σ=+0.69 nm(+0.38%). 이 값은 표의 산술 재현 예시이며, 측정값을 모르는 상태에서 모델을 동결한 전향 검증이 아니다. 단일 사례를 보고 tolerance를 86 nm 이상으로 선택하지 않는다. 계측 불확도와 하류 요구에서 도출한 판정 계약이 없으므로 PASS/FAIL 보류.

### 7.2 H-DATA-02: 채널링 반례 및 중에너지 독립 형상

[제안] H-DATA-01과 별도로 Table I의 동일 3 MeV/1e14 B에서 0° 및 7/27° 두 곡선/모멘트의 차이를 비교하는 case를 유지한다. 대상은 Δσ=324−186=138 nm 및 ΔRp=4030−3830=200 nm, 왜도 부호 전환. Gaussian with no angle state는 두 레시피를 동일하게 예측하므로 차이 예측 오류가 발생한다. 절대 공정 합격 기준은 사전 계약에 따르며 이 수치를 보편 threshold로 쓰지 않는다. https://doi.org/10.1109/IIT.1996.586451 .

[제안] H-DATA-03는 Eswara 190 keV B 전체 실측 곡선. 학습에는 해당 논문의 결과·SRIM/SDTRIMSP curve를 사용하지 않고, 독립 입력 조건(190 keV, nominal 1e16, 7°/22°, (100) Si)만 제공한다. 시료의 D_inc 명목값과 계측 정확도는 주어졌으나 실제 전류 이력은 not found. 피크 깊이·농도 및 형상은 평가하고, 입력 dose를 사용해 SIMS를 정규화한 D_W는 independent dose validation에서 제외한다. SIMS response를 사전 교정하거나 불확도를 제시한 뒤 비교한다. https://doi.org/10.1557/mrc.2019.89 .

### 7.3 실제 전향적 hold-out — 측정 획득 계약

[제안] 프로젝트 신규 시료가 있는 경우에만 진정한 held-out 검증으로 기록한다. H-DATA-01–03의 공개값을 읽은 팀은 측정 결과에 접근할 수 없는 독립 test 담당자가 필요하다. 다음은 설계 예시이며 장비 레시피 승인값이 아니다.

- 시료: (100) 평탄 Si, 산화막·miscut·초기 손상 상태 독립 측정. 단원자 종 및 전하가 확인된 입력 조건을 선정(예시 B²⁺, 2.3 MeV, 7/27°, nominal D_inc=1e14 cm⁻²; 선례 Rubin §II). 실제 장비 위험성·설비 조건은 이 보고서에서 판단하지 않는다.
- 가상 입력 전류 이력(재현 소프트웨어 시험용): A=100 cm², 150 pμA 5.34058878 s on, 2 s off, 75 pμA 10.68117756 s on. 두 on 구간의 총 particle-equivalent charge=1.602176634e-3 C. z=2일 때 전기 전류는 각각 300, 150 μA. e에 따른 산술 결과 D_inc=1e14 cm⁻². 실제 실험에서는 측정한 on/off, E, z, scan map, temperature, time를 사용하고 이 가상값으로 대체하지 않는다. https://physics.nist.gov/cuu/Constants/Value/e.html ; https://doi.org/10.1109/IIT.1996.586451 .
- 별도 계측 담당자: 입사 fluence 추적성, 독립 잔류 원자수(적절한 핵분석법 등), SIMS depth/RSF 교정과 원시 trace를 제공. 전류 적산 측정과 SIMS 농도 축 교정을 동일 시료로 강제 일치시키지 않는다. 기존 NIST 인증 선례 https://www.nist.gov/publications/development-certified-reference-materials-ion-implanted-dopants-silicon-calibration-0 ; 빔 계측 https://doi.org/10.1039/C4AN02316A .
- 결과 공개 전에 input hash, training/holdout 목록, solver 및 coefficient hash, 예상 Rp/σ/D_ret 및 profile, 불확도, 계측창과 metric/tolerance를 등록. 신규 측정 자체와 완전한 input history·판정값은 not found.

### 7.4 오차 정의 및 사전 허용오차 선택

[제안/정의] D_W는 같은 창의 면적 적분이며 e_D= D_hat−D_ref [atoms/cm²], e_D%=100 e_D/D_ref. 독립 참조 D_ref>0인 경우만 %. e_R=10⁷(Rp_hat−Rp_meas), e_σ=10⁷(σ_hat−σ_meas) [nm], 입력 cm 기준. 피팅 모멘트와 직접 적분 모멘트를 혼합하지 않는다.

$$
\mathrm{RMSE}_{\log}=\sqrt{{\sum_{i\in\mathcal I} h_i
[\log_{10}(\hat C_i/C_i)]^2\over\sum_{i\in\mathcal I}h_i}},
\qquad
F_{\rm tail}={\int_{x_*}^{b}C(x)dx\over\int_a^b C(x)dx}.
$$

RMSE_log[dex], h_i[cm], 적격 집합 I는 사전 정의한 depth window 내 검출한계 이상이며 양의 농도인 bin, x_*는 미리 선언한 tail threshold. tail error=100(F_hat−F) [percentage points]. 예측이 0이면 사전 규칙으로 실패/검출한계 조건 처리; 임의 epsilon으로 성적 개선 금지. 피크 깊이 오차는 별도 nm로 보고한다. 출처(정의 기반): https://doi.org/10.1109/IIT.1996.586451 ; https://doi.org/10.1557/mrc.2019.89 ; https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf .

[제안] 허용오차 T_D(%),T_R(nm),T_σ(nm),T_log(dex),T_tail(pp)는 프로젝트의 하류 물질/소자 모델이 허용하는 오차로부터 역산한 사전 요구값이어야 한다. 실제 요구 수치 not found. 예시(사용자 승인 전 임의 계약 예시): T_D=5%, T_R=100 nm, T_σ=25 nm, T_log=0.25 dex, T_tail=1 pp. 이것은 Rubin 후향 결과로 합격 판정을 부여하는 기준이 아니다. 초저에너지 조건에는 이 MeV 예시 허용오차를 전용하지 않는다. 실제 전향 시험을 시작하기 전에 담당자가 용도별 T를 동결한다.

불확도 방법의 근거: JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; Rubin의 5% 서술 https://doi.org/10.1109/IIT.1996.586451 ; Lee의 depth scale ±5% https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf ; Eswara의 resolution https://doi.org/10.1557/mrc.2019.89 .

$$
u_\Delta^2=u_{\hat y}^2+u_y^2-2\,\mathrm{Cov}(\hat y,y),\quad
U_\Delta=k u_\Delta .
$$

u는 해당 지표와 동일 단위의 표준불확도, Cov는 공분산(제곱 단위), k는 사전에 선정하는 coverage factor. 가능한 보수적 판정 설계: |e|+U_Δ≤T이면 PASS, |e|−U_Δ>T이면 FAIL, 나머지 INDETERMINATE. 필수 지표 불확도 not found 또는 데이터 모델 적용 범위 밖이면 각각 INDETERMINATE/OOD. 이 식은 본 보고서의 보수적 판단 규칙이지 GUM 자체의 강제 합격식이 아니다.

### 7.5 MC 통계 불확도와 실험 오차 분리

[제안/유도] BCA가 동일한 초기조건에서 독립적으로 추적한 잔류 이온 N개의 깊이 X_l[cm]이면 Rp_hat=ΣX_l/N, s²=Σ(X_l−Rp_hat)²/(N−1), 평균의 Monte Carlo 표준오차 s/√N. 꼬리 표본 비율 p_hat=n_tail/N에 대한 독립 동가중 표본 근사 u_p=√[p_hat(1−p_hat)/N]. splitting·weighted trajectories 또는 상관된 손상 이력에서는 이 독립 표본식을 그대로 적용하지 말고 independent batch replicate/weight-aware 방법을 사용한다. 원자 수 N은 잔류 원자수이고 입사 N_in과 다르다. 계산의 MC 오차를 실험 정확도나 모델 오차로 취급하지 않는다. 근거(표본기법/출력 구조): https://rodare.hzdr.de/record/5102 ; https://github.com/lcpp-org/RustBCA .

## 8. 공통 엔진에 적재할 증거 규격 및 실행 순서

[제안] 자료 원본·추출 데이터·계수·커널·실행 결과를 분리 저장한다. 다음은 실제 파일을 작성하거나 기존 프로젝트 스키마를 변경한 결과가 아니라 후속 구현용 논리 스키마이다.

| 자료 그룹 | 필수 필드 |
|---|---|
| 원본 증거 | source_url, DOI, authors, year, venue, page/table/figure, retrieved_at, original_sha256, license_text, rights_verified, access_status |
| 입력 이력 | case_id, wafer_lot, isotope, charge_state, current_kind, current_trace, scan_area_cm2, scan_fraction, energy_keV, orientation, oxide_nm, temp_K, damage_state, input_uncertainty |
| 실측 | observed_quantity, unit, depth_reference, raw_or_digitized_or_fitted, calibration_source, instrument, detection_limit, observation_window, independent_fluence_kind, uncertainty/covariance |
| 계수 | value, units, fit_model, train_case_ids, origin=measured/fitted/simulated, valid_domain, source_hash, shared_ancestor_id, uncertainty |
| 커널 | depth_edges_cm, retained_cdf, retention_eta, species/energy/angles/damage, solver_commit/release, MC_history_count/seed/weights, assumptions |
| 검증 | holdout_ids, frozen_prediction_hash, tolerance_contract_hash, comparison_window, metrics, uncertainty, status, independent_of_training |

[제안] 공개 PDF의 digitization은 원시 파일이라고 이름 붙이지 않는다. 원본 페이지, x축 nm/μm/Å, 선형·로그 y축, 픽셀 위치 및 축 교정점, 추출자, 반복 추출 편차, 겹침/검출한계 마스크를 기록한다. 두 명 또는 독립 방법으로 추출하여 차이를 기록하고, 점별 오차가 없으면 정확도 PASS 금지. SIMS measurement response와 source scale normalization을 보존한다. 근거: https://doi.org/10.1557/mrc.2019.89 ; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf .

검증 단계별 제안:

1. V0 (verification): 전하상태·particle current·면적·단위, beam-off, 저장/복원과 bin 보존 합성 테스트. 실제 실험 정확도 점수로 계산하지 않는다.
2. V1 (solver comparison): 고정 BCA 버전과 input, seed로 비정질/단결정 케이스 각각 비교. OpenTRIM validation 종류와 RustBCA release를 재현.
3. V2 (parameter evidence): IAEA stopping 실측을 원 논문별 분할, Rubin 모멘트/조건과 기존 Oosterhoff 계수를 measured-fit으로 등록. 서로 다른 energy/angle domain 분리.
4. V3 (retrospective): H-DATA-01–03, 기존 SRM 형상/인증량의 별도 비교. 데이터 공개 범위, uncertainty를 보고.
5. V4 (prospective): 독립 담당자가 시료와 full input/output를 얻어 사전 판정 계약으로 비교. 측정 데이터 확보 후에만 실제 PASS를 허용.

관련 근거: https://github.com/ir2-lab/OpenTRIM/blob/main/validation/README.md ; https://zenodo.org/records/5337083 ; https://doi.org/10.14278/rodare.5102 ; https://nds.iaea.org/stopping ; https://doi.org/10.1109/IIT.1996.586451 ; https://doi.org/10.1557/mrc.2019.89 ; https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf .

## 9. 조사 한계 및 확립/관행/논쟁의 구분

- **확립**: 전류를 입자수로 환산하려면 전하상태와 전류 종류를 구별해야 한다. MeV B의 각도에 따른 깊이·폭·비대칭 차이, SIMS 자료의 특정 교정법과 관측된 깊이축 정확도가 보고되었다. https://physics.nist.gov/cuu/Constants/Value/e.html ; https://doi.org/10.1109/IIT.1996.586451 ; https://doi.org/10.1557/mrc.2019.89 .
- **관행**: BCA와 Gaussian/Pearson 계산을 나누고 SIMS로 비교한다. 정지력 DB와 공개 코드는 계수 및 커널 공급 경로로 쓰되 관측 종류/적합 여부를 분리한다. https://nds.iaea.org/stopping ; https://doi.org/10.21105/joss.03298 ; https://doi.org/10.14278/rodare.5102 .
- **조건부/논쟁**: BCA와 SIMS가 일치해도 profile tail, high-dose damage, 계측 mixing, 데이터 계보에 의한 비독립성이 남을 수 있다. 범용 정확도, 채널링 fraction, 깊이 acceptance threshold를 정당화하는 자료는 확인하지 못했다. https://doi.org/10.1016/0168-583X(94)95574-3 ; https://doi.org/10.1557/mrc.2019.89 ; https://doi.org/10.1016/j.nimb.2024.165336 .
- **not found**: 동일 시료에서 교정된 electrical/particle current time series, 실제 scanned area 및 scan map, E(t), z(t), 각도/온도/손상, 독립 입사 fluence와 잔류 fluence, raw SIMS 농도·깊이 및 불확도 전체를 공개한 B/P/As 공통 CSV. 표나 그림만 있는 자료를 raw dataset이라 부르지 않는다.
- **not found**: SPDB B/P/As→Si 쌍별 전체 원표·개수·개별 실험 계수 범위(직접 API 접근 실패), 2026-09 이후 릴리스의 상세 수치, IMEC 자료 전체 수치 및 라이선스, Crystal-TRIM ZIP 내부 파일·라이선스 버전 대조, 모든 코드의 고정 릴리스 빌드 성공 및 실행 성능, 완전 공개 blind competition.
- 공개 PDF는 Rubin, Lee, Eswara 원문의 웹 추출 본문·표·그림 설명을 대조했으나 PDF screenshot 요청이 cache miss로 실패하였다. 따라서 숫자 전수 전사 및 실제 픽셀 digitization은 하지 않았다. Rubin 표의 일부 본문과 부호·백분율 불일치는 원본 확인 대상으로 남겼다. 직접 열람이 제한된 논문은 초록 및 메타데이터 수준으로 표기했다.
- DOI/라이선스·데이터 파일 규모는 확인된 버전의 메타데이터를 기록했다. 코드의 실제 실행·신규 웨이퍼 실험·독립 합격 판정은 수행하지 않았다. 이번 작성에서 평탄 Si, 주입 직후 화학 농도, 제안 hold-out 및 우선순위, 예시 허용오차를 선택했으며 이는 프로젝트 소유자의 명시 승인값이 아니다. 자료 확보 이후 원본 해시와 라이선스 확인이 선행돼야 한다.

## 10. 최종 권고–근거 URL 매핑: 이 관점이 우리 사례에 바꾸는 것

| 권고 ID | 우리 사례에 바꾸는 것 | 출처 URL |
|---|---|---|
| D01 | 전류 스키마에 electrical/particle 종류와 charge state를 추가; 다가 이온 이중 나눗셈 단위 테스트 | https://doi.org/10.1109/IIT.1996.586451 ; https://physics.nist.gov/cuu/Constants/Value/e.html |
| D02 | 면적·edge exclusion·scan coverage 및 fluence 교정 기록을 독립 필드로 유지 | https://doi.org/10.1557/mrc.2019.89 ; https://doi.org/10.1039/C4AN02316A |
| D03 | MeV 영역 실측 피팅 LUT에 Rubin Tables I/II의 E/D/각도/폭/왜도 추가, 0° 반례 분리 | https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 ; https://doi.org/10.1109/IIT.1996.586451 |
| D04 | 저에너지 0.5–2 keV는 전용 검증창과 문턱 깊이 지표로 분리하고 MC 계수 외삽 금지 | https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf ; https://www.iue.tuwien.ac.at/pdf/ib_1987/JB1987_Hobler_1.pdf |
| D05 | Eswara CC BY 그림을 190 keV 형상 시험으로 확보, SIMS dose normalization 때문에 절대 잔류량의 독립 정답지로 쓰지 않음 | https://doi.org/10.1557/mrc.2019.89 ; https://creativecommons.org/licenses/by/4.0/ |
| D06 | 분자 이온 BF₂와 단원자 B, 주입 순서·RTA를 다른 profile type으로 관리 | https://doi.org/10.4313/TEEM.2010.11.3.120 ; https://doi.org/10.1016/0168-583X(95)80136-A |
| D07 | IAEA 정지력 자료와 reference DOI를 version 고정, 실험군별 hold-out, 라이선스 확인 | https://nds.iaea.org/stopping ; https://doi.org/10.1016/j.nimb.2024.165336 ; https://www.iaea.org/about/terms-of-use |
| D08 | 결정 채널링 solver 후보 Crystal-TRIM을 DOI 고정 패키지·8 예제로 시험, license 버전 불일치와 손상 한계 보류 | https://doi.org/10.14278/rodare.5102 ; https://rodare.hzdr.de/record/5102/export/xm ; https://doi.org/10.1016/0168-583X(94)95574-3 |
| D09 | RustBCA의 동결 JOSS 아카이브로 비정질 보존/손실/CDF 벤치마크 | https://zenodo.org/records/5337083 ; https://github.com/lcpp-org/RustBCA ; https://doi.org/10.21105/joss.03298 |
| D10 | OpenTRIM 비교 결과는 코드 간 일치로만 분류, SRIM 데이터 권리 별도 확인 | https://github.com/ir2-lab/OpenTRIM/blob/main/validation/README.md ; https://www.srim.org/SRIM-Module.htm |
| D11 | iradina는 CAD 복잡 형상 후보에만 두고 결정 채널링 통과로 세지 않음 | https://www.physik.uni-jena.de/en/40425/iradina ; https://doi.org/10.1016/j.nimb.2011.07.004 |
| D12 | SIMS instrument response와 RSF를 독립 교정하고 round-robin 성능을 보편 허용오차로 사용하지 않음 | https://doi.org/10.1116/6.0005611 ; https://doi.org/10.1002/sia.740060403 ; https://www.nist.gov/publications/quantitative-measurement-arsenic-implant-dose-sims |
| D13 | SRM 독립 잔류량 검증은 기존 자료에 맡기고 형상 적분과 구분 | https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf ; https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf |
| D14 | hold-out 전체 시료, 각도·에너지·계측창 분리, 결과 열람 전 tolerance/불확도 판정 계약 고정 | https://doi.org/10.1109/IIT.1996.586451 ; https://doi.org/10.1557/mrc.2019.89 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| D15 | 증거에 raw/digitized/fitted/simulated, rights, provenance, solver hash를 추가하고 불완전 데이터는 INDETERMINATE로 유지 | https://doi.org/10.1016/j.nimb.2024.165336 ; https://doi.org/10.1557/mrc.2019.89 ; https://github.com/ir2-lab/OpenTRIM/blob/main/validation/README.md |
