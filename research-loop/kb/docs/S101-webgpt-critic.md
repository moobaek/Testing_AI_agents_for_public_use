---
id: S101-webgpt-critic
question_id: S101
domain: semiconductor-processes
source: webgpt-critic
title: 웨이퍼 세정에서 입자 제거율과 초순수 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_CLEAN 행의 공정 모델·실측 연결 한계
---
# S101 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 린스 입자 제거 축약모형의 반증 조건과 실패 사례

조사일: 2026-11-29. 기존 S101 일반 조사 원문(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S101/webgpt.md)을 먼저 읽었다. 본 보고서는 그 결론을 다시 소개하는 것이 아니라, 순수 DIW 린스에서 입자 수가 단조 감소한다는 가정, 물 사용량만으로 제거를 설명한다는 가정, 계측상 입자 수 감소를 물리적 탈착과 동일시하는 가정을 공격한다. 기존 조사와 중복되는 Kinoshita 논문은 원래 해석을 교정할 때만 사용한다. 나머지는 가능한 한 신규 출처이다. Deep Research를 사용하지 않았다.

## 0. 결론 및 근거 등급

**결론: 물 사용량에 비례하는 1차 제거 모형은 특정 레시피의 축약된 순변화 보간식으로는 가능하지만, 공통 물리 엔진의 독립적으로 검증된 입자 제거 법칙으로 채택하면 안 된다.** 적어도 표면 부착 입자와 액막 내 부유 입자의 두 상태, 공급수 오염, 배출, 건조 전환을 구분해야 한다. 이 권고는 실제 spin rinse의 재부착 연구, 오염 입자가 포함된 초순수에서의 흡착 실험 및 건조 액막의 입자 침착 연구에 근거한 설계 제안이다. https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1109/TSM.2017.2759323 ; https://doi.org/10.1006/jcis.1993.1258

판정의 범위를 다음처럼 구분한다.

- **확립(해당 조건에서 실험 확인 또는 규격상 명시):** 잔류수가 건조 시 입자를 남길 수 있음, 특정 조건에서 린스 시간에 대한 무효과, 계측기의 광학 등가 직경과 실제 크기 차이, 세정 후 순증가 사례.
- **연구자 해석/제한적 근거:** 경계층·확산 재부착 모형, 저속 회전에서의 모세관 침투 가설, 건조 시 잔류 경계층과 흡착 평형의 가산 근사. 연구별 관측 조건을 넘어서는 보편성은 확인되지 않았다.
- **우리 설계 제안:** 두 구획 수지, 선택적 부착강도 분포, 양수 보존 적분, 블라인드 대비 실험 및 판정 계약. 출판된 통합 모형을 그대로 구현한 것이 아니다.
- **not found:** 순수 DIW 단일 웨이퍼 린스 전체에 공통인 독립 실측 탈착·재부착 계수, 다른 장비에 대한 계수 전이의 정량 검증, 완전한 기계판독 전후 좌표 맵+레시피 시계열+유량·농도+계측 불확도 세트, 외부 독립 연구실이 동일 레시피를 재현하고 실패했다는 정식 복제 연구. 무효과·반례가 있다는 것과 정식 재현 실패를 혼동하지 않는다.

가정: 시작 대상은 비패턴 Si/SiO₂ 웨이퍼의 단일 웨이퍼 순수 DIW 스핀 린스, 필요 시 별도 스핀 건조. 화학 세정, 브러시, 메가소닉, 스프레이 충격, 패턴 손상 및 CMP 잔류 화학물은 동일 계수로 합치지 않는다. TAKT의 공정 간 재료 변화와 공통 엔진 상태 복원에 맞춘 후보 모델이다. 공정의 실제 시간 간격은 내부 물리 솔버에서 결정하며 물류판 틱을 이식하지 않는다.

## 1. 기존 일반 조사의 취약한 해석

기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S101/webgpt.md

| 원문의 접근 | 비판 및 수정 | 근거 |
|---|---|---|
| 물 부피 V에 대한 dN/dV = -k_d N + k_r C | V가 L/wafer, N이 #/wafer, C가 #/L라면 k_d는 L⁻¹(단일 웨이퍼 기준), k_r는 무차원이어야 한다. 두 계수를 모두 L⁻¹로 두면 재부착항의 차원이 맞지 않는다. 시간과 부피의 혼용을 금지한다. | 차원 분석(본 보고서 유도); 물리적 재부착 근거 https://doi.org/10.1149/2162-8777/ab9fe9 |
| PRE로부터 0.7~3.9의 제거 계수 추정 | -ln(1-PRE)는 무차원 누적 순효과이다. 탈착 속도나 부피당 독립 물성 계수가 아니다. 건조가 포함되고 재부착이 있으면 탈착률로 해석할 수 없다. | 아래 §3의 식; https://doi.org/10.1149/2.0081411jss |
| 유량과 회전수가 커지면 제거 성능이 변한다 | 크고 작은 흐름의 우열은 공정 구간·재질·입자와 기전에 의존한다. 저속 린스 후 고속 건조의 조합을 하나의 평균 유량으로 치환하지 않는다. | https://doi.org/10.1149/2.0081411jss ; https://doi.org/10.1109/TSM.2017.2759323 |
| 스캐너 감도 및 수 개 수준의 오차, ±5% PRE | 감도, 검출 효율, 계측 불확도 및 허용오차는 별개다. 원문에서 제시된 일반적인 ±수 개/±5%를 이 장비의 실측 오차로 뒷받침하는 자료는 not found. | https://www.nist.gov/publications/measurement-100-nm-nist-srm-1963-laser-surface-light-scattering ; https://doi.org/10.59161/JCGM100-2008E |
| SC1과 다른 후처리까지 수행한 전후 그림을 린스 검증에 사용 | 개별 공정의 입출력 분리가 없으면 전체 세정 레시피의 순변화일 뿐이다. 순수 린스의 탈착 계수 검증에 사용하지 않는다. | 기존 원문이 인용한 그림 https://pubs.aip.org/aip/acp/article-pdf/788/1/33/11467275/33_1_online.pdf ; 원문 그림의 서지·세부조건 독립 재확인 not found |
| 0.2 L를 투입하는 가상 케이스 | 0.2 L/min은 유량이고 0.2 L는 사용량이다. 동일하지 않다. 원문 예제를 모의 입력으로 사용할 수는 있으나 출판된 실측 블라인드 시험은 아니다. | https://doi.org/10.1149/2.0081411jss |

## 2. 반대 증거: 어떤 조건에서 표준 접근이 실패하는가

### 2.1 린스 시간을 늘려도 입자 흡착량이 감소하지 않는 사례 — 직접 관련 무효과

Koji Nakata, Takeo Fukui, Tatsuo Nagai (2017), *Particle Adsorption Onto Si-Based Wafers in Ultrapure Water; Its Mechanism and Effect of Carbon Dioxide*, IEEE Transactions on Semiconductor Manufacturing 30(4), 371–376. DOI: https://doi.org/10.1109/TSM.2017.2759323 ; 저자 공개 본문 https://www.researchgate.net/publication/320220890_Particle_Adsorption_Onto_Si-Based_Wafers_in_Ultrapure_Water_Its_Mechanism_and_Effect_of_Carbon_Dioxide

Experiment 1은 150 mm Si(100), 약 100 nm SiO₂ 입자를 첨가한 UPW, TOPCON WM-1500, IPA 및 질소 가스 없는 건조 조건이다. 공급수 비저항 >18 MΩ·cm, 용존 산소 <10 ppb. Fig. 2(a–c)에서 저자들은 린스 시간·린스 회전수·건조 시간 변화가 흡착 개수에 뚜렷한 영향을 주지 않았다고 보고하며, Fig. 2(d)의 건조 회전수 효과와 대비한다. 20 s 이상에서 흡착 증가가 뚜렷하지 않음을 평형으로 해석했다. 해당 결과는 입자가 들어 있는 물을 사용한 **흡착 시험**으로서, 이미 붙어 있던 PSL의 탈착 시험은 아니다. Fig. 6의 모형 적합은 외부 검증이 아니다.

**반대 해석:** Q와 t를 증가시키면 N이 무조건 줄어야 하는 모델은 이 시험의 측정 대상에 맞지 않는다. 린스의 포화 또는 정상상태와 건조에 의한 추가 침착을 허용해야 한다. 무효과는 해당 시험 조건에서의 관측으로, 통계적 등가성이나 모든 조건에서의 무효과가 증명된 것은 아니다. 동일 시험의 독립 반복·효과크기 CI: not found.

### 2.2 탈착과 배출이 같은 사건이 아니다 — 직접 관련 재부착

N. Handa, H. Hiyama, K. Amagai, A. Yano (2020), *Experimental and Modelling Investigation of Re-Adhesion Mechanism of Detached Nanoparticles to Wafer Surface in Spin Rinse Process*, ECS Journal of Solid State Science and Technology 9, 064001. https://doi.org/10.1149/2162-8777/ab9fe9

저자들은 DIW 스핀 린스 후 잔류 입자 수와 경계층·이류 확산 모형을 비교했다. 모형은 이미 떨어진 입자가 저속 표면 인접층으로 확산하여 재부착하며, 재부착 수가 Sherwood 수에 의존함을 설명한다. 해당 논문 공개 초록의 유속 규모는 수백 µm/s이다. 초록과 출판사 메타데이터를 확인했으나 상세 원문은 열람 제한으로 독립 계수표·원시 맵·정확한 유량/회전 조건을 확보하지 못했다(not found). 따라서 그 수백 µm/s를 보편 임계 유속 또는 제거 계수로 삼지 않는다.

반증: 단일 변수 N에 탈착만큼 제거를 반영하면, 액막에 남은 입자의 상태를 삭제한다. 그 다음 회전 전환 시 다시 붙을 물질이 없어져 실제 잔류 오염을 과소평가할 수 있다. 이는 후속 공정에 연결하는 재료 변화 엔진에서 특히 문제다.

### 2.3 순수한 물이라도 입자가 공급되며, 표면 상태에 따라 반대 결과가 나타난다

Deborah J. Riley, Ruben G. Carbonell (1993), *Mechanisms of Particle Deposition from Ultrapure Chemicals onto Semiconductor Wafers: Deposition from Bulk Liquid during Wafer Submersion*, Journal of Colloid and Interface Science 158(2), 259–273. https://doi.org/10.1006/jcis.1993.1257 ; https://www.sciencedirect.com/science/article/pii/S0021979783712579

원 논문의 공개 초록에서는 native oxide Si를 교반 수용액에 노출한 실험에서 정전기적 반발이 있는 경우 벌크 DIW 침착이 억제되는 반면 인력 조건에서 오염이 크게 생길 수 있었다고 보고한다. 이온강도·입경도 영향 변수였다. DLVO와 경계층 저항 모형을 사용하였다. 침지 실험이므로 스핀 장비 계수로 전이하지 않는다.

같은 연구진 (1993), *Mechanisms of Particle Deposition from Ultrapure Chemicals onto Semiconductor Wafers: Deposition from a Thin Film of Drying Rinse Water*, Journal of Colloid and Interface Science 158(2), 274–288. https://doi.org/10.1006/jcis.1993.1258 ; https://www.sciencedirect.com/science/article/pii/S0021979783712580

친수성 웨이퍼에 붙어 남은 액막에서 건조 시 입자가 침착되는 기전을 실험으로 제시했다. 공개 초록에서 이론적 최대 침착량과 관측값의 일치는 **크기 차수 수준**이다. 이를 정밀한 계수 검증이나 실제 입자 수의 상대오차가 몇 % 이내였다는 주장으로 확대하지 않는다. 두 논문의 상세 표 열람은 제한되었으므로 독립 수치 계수는 not found.

즉 같은 DIW라 해도 유입 입자 농도, 표면 및 입자의 전하·젖음성, 건조 전환에 따라 순침착이 우세할 수 있다. 반발은 젖은 상태의 침착을 억제할 수 있으나 건조 침착까지 항상 방지한다는 증거는 아니다.

### 2.4 기존 원문에 이미 인용된 실험의 결정적 누락 — 저속 린스와 고속 건조를 분리

Kei Kinoshita, Philipp Engesser, Harald Okorn-Schmidt (2014), *Using Deionized Water to Remove Polystyrene Latex Particles from Oxide Layer by Single-Wafer Spin Processing*, ECS Journal of Solid State Science and Technology 3(11), P357–P362. https://doi.org/10.1149/2.0081411jss ; 출판사 미리보기 https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing

본 논문의 초록에서 강한 흐름만으로 500 nm PSL 제거가 50%에 못 미친 과거 결과를 보고하고, 10 rpm, 200 mL/min을 조합한 레시피에서는 98%를 넘는 PRE를 보고한다. 중요한 점은 실험 절차에서 **모든 시험 종료에 2000 rpm, 30 s 스핀 건조**가 있었다는 것이다. 저자 해석은 물이 PSL과 산화막 사이로 침투하여 입자를 액막에 띄운 후 고속 건조로 배출하는 것이다. 모세관수의 공간 분포와 PRE 분포의 대응은 해석을 지지하지만 해당 기전이 다른 입자/표면에도 유일한 원인임을 입증하지 않는다.

따라서 저속·저유량의 효과를 그 구간만의 k_det로 역산하는 것은 부적절하다. 시간별 젖은 표면 잔존량과 액막 부유 입자 수: not found. Fig. 2는 초기 균일 오염 맵의 위치이며 공개 미리보기에서 전체 전후 좌표 원자료까지 확인할 수 없었다.

### 2.5 공정 종류가 달라지면 같은 PRE여도 다른 물리이다 — 간접 반례

Woniung Kim, Tae-Hong Kim, Jaehyuck Choi, Ho-Young Kim (2009), *Mechanism of particle removal by megasonic waves*, Applied Physics Letters 94, 081908. https://doi.org/10.1063/1.3089820 ; https://fluids.snu.ac.kr/Publication/megasonic.pdf

공개 초록의 직접 시각화 연구에서는 진동 미세기포의 계면력 및 압력구배가 입자 탈착에 중요했고 다른 압력·스트리밍 효과만으로는 부족했다고 보고한다. 음향 작동이 없는 일반 린스와 기전이 다르므로 메가소닉 PRE를 DIW 린스 k_det로 전용하지 않는다. 반대로 메가소닉 조건에 일반 유량 기반 모형을 적용하지 않는다.

### 2.6 계측·오염 관리의 사각지대 — 산업 로드맵

IEEE IRDS UPW Team, *Proactive Particle Control in Ultrapure Water (UPW) in Silicon Wafer Cleaning Process*, 2023 Update. https://irds.ieee.org/images/files/pdf/2023/WP_Proactive_Particle_Control_in_Ultrapure_Water_2023.pdf

이 문서는 실제 문제 입자와 계측 가능한 입자의 크기 차이, 건조 액막의 침착 중요성, 입경 분포를 이용한 예측의 가정을 다룬다. 특히 §Methodology, Fig. 4–5와 Table 3의 침착 실험 및 로드맵 목표를 구별해야 한다. 여과되지 않은 물의 입경분포에 대한 멱법칙 가정이 여과 후에도 그대로 성립한다는 보장은 없다. 로드맵 목표 농도는 실측 탈착 계수가 아니다. 그림 PDF 텍스트는 열람했으나 스크린샷 요청이 캐시 오류로 실패하여 그림의 세부 수치 판독은 하지 않았다.

## 3. (a) 공정 경계와 관측량: 제거율에 숨는 오류

### 3.1 린스·건조·이송을 분리하는 경계

설계 제안: 시작 시점은 직전 화학 세정·브러시 종료 직후의 젖은 웨이퍼, 종료는 DIW 공급 종료 직후의 젖은 웨이퍼로 정의한다. 별도 dry transition에서 스핀·배액·증발을 수행하고, 건조 후 검사 및 이송을 관측모형으로 따로 둔다. 건조 전 검사를 실제로 할 수 없다면 린스 단독 제거율이 식별되지 않는다는 표시를 남긴다. 근거: https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1109/TSM.2017.2759323 ; https://doi.org/10.1006/jcis.1993.1258

| 항목 | 정의 및 단위(설계 제안) | 측정/주의점 |
|---|---|---|
| N_i(t) | 크기 구간 i의 표면 부착 입자 [개/wafer] | 실제 입자 상태와 광산란 관측 개수는 분리 |
| M_i(t) | 웨이퍼를 덮는 유효 액막 내 부유 입자 [개/wafer] | 초기 젖은 상태·배출 시료로 제약; 직접 실측 방법/불확도 not found |
| V_f(t) | 유효 액막 또는 혼합 구획 액체 부피 [L/wafer] | 공급한 물 전체 부피와 다름; 독립 액막 계측 필요 |
| Q_in, Q_out | 구획 입·출 유량 [L/s/wafer] | POU 유량의 실제 시간 이력; 노즐 우회수와 실제 접촉수 분리 |
| C_in,i, C_out,i | 입경 구간별 액중 농도 [개/L] | POU/배출 분리 채취, 채취 지연·샘플 손실 보정 |
| W_in, W_fresh | 사용량, 신선수 순사용량 [L/wafer] | 순환 유량과 신선수 비용을 혼동하지 않음 |
| ω, T, pH, I | 회전수 [rad/s], 온도 [K], pH [무차원], 이온강도 [mol/L] | 원래 rpm은 2π/60을 곱해 rad/s로 변환 |
| A, A_scan | 물리적 웨이퍼 전면적·실제 검사 유효면적 [m²] | 검사 제외 가장자리·패턴·앞/뒷면을 명시 |

공급수 계측의 근거: ISO 21501-2:2019, https://www.iso.org/standard/75048.html ; 표면 계측: SEMI M53-0220 (Reapproved 0125), https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces ; SEMI M52-0525의 발행 기록 https://downloads.semi.org/web/wstdsbal.nsf/890bac27e9c14cac882575e50057fde7/1bebaf3d9841a74b88258ba80061fd6a%21OpenDocument%26TableRow%3D2.3

물 사용량(정의, 단일 웨이퍼):

$$W_{\rm in}=\int_{t_0}^{t_R}Q_{\rm in}(t)\,dt,\qquad W_{\rm fresh}=\int_{t_0}^{t_R}Q_{\rm fresh}(t)\,dt.$$

배치 공동 급수는 총량/처리 wafer 수를 회계 지표로 쓸 수 있지만 각 웨이퍼가 동일한 농도·유동 노출을 받았다는 물리적 가정은 별도로 검증해야 한다. 우회수와 접촉수를 나누지 못하면 물량 회계와 제거 모델의 입력을 같은 것으로 취급하지 않는다.

### 3.2 순제거율과 위치 매칭 제거율

같은 검사 구간에서 전후 관측 개수 B_i, A_i를 얻었을 때(여기서 A_i는 §3.1의 면적 A와 다른 전후 count 표기):

$$\mathrm{PRE}_{net,i}=100(1-A_i/B_i)\ [\%],\quad B_i>0.$$

$$\Delta_i=A_i-B_i\ [\#/wafer],\quad
\mathrm{PRE}_{match,i}=100R_i/B_i.$$

R_i는 좌표 매칭으로 확인된 전 검사 입자 중 사라진 것, D_i는 새로 나타난 결함 검출 수이다. 매칭이 일대일이고 검출 상태가 일정하며 구간 이동이 없을 때 A_i=B_i-R_i+D_i, 따라서 net PRE는 100(R_i-D_i)/B_i이다. 위치 이동이나 크기 구간 이동은 별도 이벤트로 취급한다. B_i=0이면 PRE는 정의 불가이며 새 입자 수만 보고한다. 음의 순 PRE는 버그가 아니다. 동일 총량(B=A)에서도 R=D>0인 경우와 R=D=0인 경우가 구별되지 않는다. 이상의 식은 정의와 대수 유도이다. 실제 전후 맵과 수량 비교의 근거: Fournel et al. (2010) Fig. 2, Table 1–2, https://prosysmeg.com/wp-content/uploads/2021/04/Innovative-megasonic-cleaning-technology-evaluated-through-direct_ECS_2010-1.pdf

크기 임계치 이상 누적 개수는 중복 합산하지 않는다. 예컨대 N_[d1,d2)=N_≥d1-N_≥d2. 동일 검사 면적을 사용하고, 면적 밀도는 n_i=N_i/A_scan [개/m²]로 정의한다. 패턴 구조에 숨거나 측정 한계보다 작은 입자는 미관측 상태이며 0으로 대체하지 않는다.

### 3.3 실제 관측은 물리 입자 수가 아니다

계측모형 제안(기대값):

$$E[Y_j]=\sum_i H_{ji}N_i+b_j.$$

Y_j는 스캐너의 광학 등가 크기 구간 j 관측 수 [개/wafer], H_ji는 물리 크기·재질 i에서 j로 분류·검출될 확률(무차원, 열합 ≤1), b_j는 비입자 결함·오검출 기대수 [개/wafer]. 좌표 매칭 오차는 별도 추정한다.

SEMI M53의 공개 범위는 무패턴 표면의 PSL 기준 LSE(light scattering equivalent) 보정이며, 다른 입자의 실제 크기로 변환하는 규칙 자체를 규정하지 않는다. DUV 노출에 따른 PSL 광산란 응답 변화도 명시한다. ISO 21501-2의 일반적 액중 광산란 계측 범위는 0.1–10 µm이고, 굴절률의 영향을 받는다. 액중 계측의 교정 항목에는 검출 효율, 거짓 계수, 농도 상한, 샘플 유량·시간·부피 오차가 포함된다. 따라서 액중 5 nm 계측까지 된다고 가정하지 않는다. 출처: 위 SEMI M53, https://www.iso.org/standard/75048.html

Katsumi Takami, Toshiaki Yachi, Izuo Hourai, Yasuo Yatsugake (1989), *Performance criteria and evaluation of surface scanners*, Journal of Aerosol Science 20(4), 457–469, https://doi.org/10.1016/0021-8502(89)90079-7. 공개 초록에서 해당 구형 무패턴 스캐너의 실용 검출 크기는 약 0.16 µm(PSL), 낮은 입자 밀도에서 스캔 간 재현율은 97–98%였다. 이 수치는 현행 스캐너 절대 개수 정확도가 아니다. 원문 상세 계측표는 열람 제한.

Thomas A. Germer, George W. Mulholland, Jae Hyun Kim, S. H. Ehrman (2002), *Measurement of the 100 nm NIST SRM 1963 by Laser Surface Light Scattering*, SPIE Proceedings 4779, https://www.nist.gov/publications/measurement-100-nm-nist-srm-1963-laser-surface-light-scattering. 특정 Si 웨이퍼 위 표준물질, 441.6 nm p-polarized 광 측정에서 직경 99.7 nm와 95% 확장불확도 1.7 nm를 보고했다. 개수 오차가 ±1.7개라는 뜻이 아니며, 세정 장비로 이전할 수 없다.

## 4. (b) 축약 방정식의 반증 및 최소 대안

### 4.1 왜 단일 지수식의 계수는 식별되지 않는가

기존 식에서 부피당 상수 k>0이고 공급 오염이 없으며 제거되는 입자는 즉시 완전 배출된다고 가정하면 N(W)=N₀ exp(-kW). 시간 좌표에서는 dN/dt=-kQ(t)N이다. 따라서 동일 누적 물량을 투입한 모든 이력이 같은 N을 예측한다. 이는 수학적 귀결이지 물리 실측 사실이 아니다.

시간당 탈착 k_d [s⁻¹], 일정 순침착 flux J [개/s/wafer]를 도입하면:

$$\dot N=-k_dN+J,\quad
N(t)=N_0e^{-k_dt}+\frac{J}{k_d}(1-e^{-k_dt}).$$

t가 일정하고 N(t)와 N₀만 알면,

$$J=k_d\frac{N(t)-N_0e^{-k_dt}}{1-e^{-k_dt}}.$$

즉 동일 끝점에 여러 k_d, J 조합이 존재한다. 예를 들어 N₀=100, N(1 s)=50인 가상 관측에서 (k_d,J)=(ln2,0)과 (ln4, (100/3)ln4) 모두 동일한 끝점을 준다. 실험 계수가 아니라 식별성 반례이다. 더구나 k_d N<J이면 입자 수는 증가하며, N=J/k_d이면 시간이 늘어도 개수가 변하지 않는다. 독립 측정 없이 제거율 하나로 k_d와 재부착을 분리할 수 없다. 현상 근거: https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1109/TSM.2017.2759323

### 4.2 물질 수지가 있는 두 구획 모델 — 채택 후보이지 검증 완료 아님

각 입경 i, 필요하면 반경 구획 z에 대하여 (표기 간결화를 위해 z 생략):

$$
\begin{aligned}
\dot V_f &= Q_{\rm in}-Q_{\rm out}-Q_{\rm ev},\\
\dot N_i &= -k_{d,i}N_i+k_{a,i}M_i+g_{s,i},\\
\dot M_i &= k_{d,i}N_i-k_{a,i}M_i+Q_{\rm in}C_{{\rm in},i}
          -Q_{\rm out}\frac{M_i}{V_f}+g_{f,i},\\
\dot E_i &=Q_{\rm out}M_i/V_f .
\end{aligned}
$$

여기서 V_f [L/wafer]는 양수인 유효 액막 부피, Q_ev [L/s/wafer]는 입자 비휘발성을 전제로 한 물의 증발량, E_i [개/wafer]는 누적 배출 입자, k_d,i, k_a,i [s⁻¹]는 각각 탈착·재부착 유효율, g_s,i, g_f,i [개/s/wafer]는 별도 확인된 표면/유체 신규 오염원이다. 농도는 C_f,i=M_i/V_f [개/L]. k_a를 표면 침착속도 v_dep [m/s]로 표현할 경우 k_a=v_dep A_w/V_f,SI, V_f,SI는 m³ 단위, A_w는 젖은 면적 [m²]. 서로 다른 단위를 그대로 곱하지 않는다.

본 식은 Handa의 경계층 연구와 Riley·Carbonell, Nakata의 젖은 표면/건조 분리를 반영해 작성한 **자체 구획 수지**이다. 이 논문들의 원 방정식·실측 계수라고 주장하지 않는다. https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1006/jcis.1993.1257 ; https://doi.org/10.1006/jcis.1993.1258 ; https://doi.org/10.1109/TSM.2017.2759323

입경 변화·응집·파쇄·용해가 없고 배출 경계를 단일 통과로 잡았다면 다음 보존식이 성립한다(식의 합으로 검증 가능).

$$\frac{d}{dt}(N_i+M_i+E_i)=Q_{\rm in}C_{{\rm in},i}+g_{s,i}+g_{f,i}.$$

k_d,k_a,Q_out≥0이고 외부 오염이 없을 때 N_i,M_i는 비음수가 유지되어야 한다. 입자가 증발수와 함께 사라지는 식을 금지한다. 미스트로 입자가 손실된다면 별도 유출 항과 관측 근거가 필요하다. 순환 계통이면 E는 구획 외 이동이지 계통 밖 소실이 아니므로 순환조·필터 상태를 추가해야 한다.

건조 종료 전 V_f→0 특이점을 피하기 위해 별도 건조 사건을 정의한다. 잔존 부유 입자 M^-에 대하여

$$N^+=N^-+p_{\rm dry}M^-,\quad E^+=E^-+(1-p_{\rm dry})M^-,\quad M^+=0.$$

0≤p_dry≤1, 입자 재부착/외부 배출 비율. 이 사건은 남은 M을 실제 건조 구간에서 모두 침착 또는 배출로 분류할 수 있을 때의 축약 closure이다. 남은 액체량 및 잔류막이 있을 경우 M을 0으로 초기화하지 않는다. p_dry의 독립 범위: not found. 침착 가설의 근거: https://doi.org/10.1006/jcis.1993.1258 ; https://doi.org/10.1109/TSM.2017.2759323

### 4.3 유량이 바뀔 때의 물리적 조건과 실패 표시

현상에 맞춰 k_d=f(d,material,surface,age,Q,ω,T,chemistry), k_a=g(d,material,surface,chemistry,hydrodynamics)로 둔다. 이 함수의 형태와 범위를 사전 계측으로 확정하지 못하면 단일 상수로 일반화하지 않는다. 새로운 회전·젖음성·용액 조건은 외삽 경고를 발생시킨다.

참고할 물리량(정의 및 축약 closure 설계, 수치 보편식 아님):

$$Ca=\frac{\mu U}{\gamma},\qquad Sh=\frac{k_m L_c}{D},\qquad Pe=\frac{UL_c}{D}.$$

μ [Pa·s] 점도, U [m/s] 국소 속도, γ [N/m] 계면장력, k_m [m/s] 물질전달계수, L_c [m] 선언된 특성길이, D [m²/s] 확산계수; 모두 무차원수. Ca는 Kinoshita 논문의 모세관 해석, Sh는 Handa의 전달 해석과 연결된다. 동일 Sh 또는 Ca만으로 재부착 또는 탈착이 결정된다고 단정하지 않는다. k_m은 계면 도달과 관련된 전달 계수이지 반드시 부착 성공률을 의미하지 않는다. 예시로 v_dep=αk_m, 0≤α≤1을 사용할 수 있지만 이는 독립적으로 보정해야 할 단순 저항/부착 모형이다. https://doi.org/10.1149/2.0081411jss ; https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1006/jcis.1993.1257

분포 가정에 대한 추가 반증(수학적): 탈착 상수 k_1,k_2가 다른 두 부착 집단이 비율 f,1-f로 존재하면, 재부착이 없어도 N(t)/N₀=f exp(-k_1t)+(1-f)exp(-k_2t). 단일 지수식은 일반적으로 맞지 않는다. 강부착 집단에서 k_2≈0이면 실용 시간에서 제거가 포화한다. 부착 강도 분포의 실제 수치 및 이 모형의 DIW 독립 검증: not found. Kinoshita의 전처리·입자 부착 이력 의존 관찰이 이 상태 분리 필요성을 시사한다(https://doi.org/10.1149/2.0081411jss). 필요성이 확인되지 않으면 변수만 늘리지 않는다.

### 4.4 이산시간 구현과 반례 단위시험

한 구간 내 V_f, Q, k_d, k_a, C_in이 일정하다고 가정하고 g=0이면 x=(N,M)^T에 대한 선형계:

$$A=\begin{pmatrix}-k_d & k_a\\ k_d & -k_a-Q_{\rm out}/V_f\end{pmatrix},\qquad b=\binom{0}{Q_{\rm in}C_{\rm in}}.$$

$$x_{n+1}=\exp(A\Delta t)x_n+\int_0^{\Delta t}\exp(A(\Delta t-s))b\,ds.$$

행렬 A가 특이할 수 있으므로 무조건 A⁻¹을 사용하지 말고 증강 행렬 지수 또는 양수 보존 적분을 이용한다. V_f가 변할 때는 해당 구간의 근사 오차를 분할 적분으로 평가하며 유량·회전 전환 시각과 건조 사건에서 스텝을 나눈다. explicit Euler는 큰 Δt에서 N,M이 음수가 될 수 있다. 충분조건으로 Δt·k_d≤1, Δt·(k_a+Q_out/V_f)≤1이면 이 상수계의 동차 전진 Euler 갱신 계수는 비음수이다. 음수값 clip은 보존 오류를 숨길 수 있으므로 실패를 기록한다. 이 항목은 제안 식의 수학적 결과이다.

| 구현 시험 | 사전 기대 결과 |
|---|---|
| k_d=k_a=Q_in=Q_out=0 | N,M 보존 |
| 외부 유입 없는 닫힌 액막, k_d,k_a>0 | N+M 보존, 양방향 교환 |
| k_a=0, clean inflow, Q_out>0 | N 지수 감소, M의 일부가 E로 이동 |
| 초기 N=0, M>0 또는 C_in>0, k_a>0 | 표면 입자 증가 가능 |
| 동일 W, 다른 순서의 Q·회전·건조 | 1상태 부피모형은 동일 결과; 2상태 모델은 차이를 낼 수 있어야 함(차이 크기는 실험으로 확인) |
| 건조 사건 p_dry=1 또는 0 | 모든 잔류 입자가 각각 표면 또는 배출로 이동 |
| 저장·복원 및 내부 시간 스텝 축소 | 상태·입출량·건조 이벤트·난수 상태 재현, 수치 오차 예산 내 변화 |

이것은 코드 검증(verification)이지 실제 공정 검증(validation)이 아니다. Eça, Dowding, Roache (2020), ASME Verification & Validation Symposium, *On the Interpretation and Scope of the V&V 20 Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer*, https://doi.org/10.1115/VVS2020-8826 ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

## 5. (c) 실제 확인된 수치·조건과 계수 전이 실패

다음 수치는 논문이 보고한 관측 또는 측정 조건이다. 축약 모형의 자유계수로 혼합하지 않는다.

| 근거·논문 | 보고된 수치/조건 | 이것으로 얻지 못하는 것 |
|---|---|---|
| Kinoshita et al. 2014 | 300 mm Si, 열산화막 100 nm, 500 nm PSL. 실험 범위 0.2–1.0 L/min, 10–2000 rpm. 저속 10 rpm·0.2 L/min에서 PRE>98%, 과거 고유량/회전 시도 PRE<50%. 종료 2000 rpm·30 s 건조. | 린스 단독 k_d, k_a; 전체 범위 유효한 공통 계수. https://doi.org/10.1149/2.0081411jss ; https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing |
| Nakata et al. 2017 | 150 mm Si, 약 100 nm SiO₂, POU 비저항 >18 MΩ·cm, DO<10 ppb. 20 s 이상 뚜렷한 증가가 없다는 해석. | 이 시간 자체를 1/k_d로 환산할 근거; 타 재질·다른 농도의 흡착 평형 및 속도 상수. https://doi.org/10.1109/TSM.2017.2759323 |
| Handa et al. 2020 | 모형에 나타난 표면 인접층 유속 수백 µm/s. | 임계 속도 분포 및 독립 계수 범위. https://doi.org/10.1149/2162-8777/ab9fe9 |
| Riley & Carbonell 1993 | 건조 액막 모형과 입자 수가 크기 차수 수준으로 일치(공개 초록). | 정량 허용오차가 작은 모델, 특정 스핀 레시피의 p_dry. https://doi.org/10.1006/jcis.1993.1258 |
| Fournel et al. 2010 | 200 mm, SP2 90 nm threshold, clean wafer 중립성 시험은 DIW 3 W/cm² 2 min 후 NH₄OH 용액 1 W/cm² 2 min. | 순수 DIW/무음향 조건 k_d 또는 기기 불확도. https://prosysmeg.com/wp-content/uploads/2021/04/Innovative-megasonic-cleaning-technology-evaluated-through-direct_ECS_2010-1.pdf |

단일 제거 모형의 조건부 누적 노출량 H=-ln(1-PRE/100)는 PRE<50%일 때 H<0.6931, PRE>98%일 때 H>3.9120이다(0≤PRE<100%인 경우). 이들은 기존 Kinoshita 수치로부터의 계산이며 무차원이다. 시간에 대해 k_eff=H/t [s⁻¹] 또는 물량에 대해 k_eff,V=H/W [L⁻¹]라고 정해도, 그 값은 해당 통합 레시피의 순변화에 해당하며 탈착·재부착을 분리한 물성값이 아니다. 데이터가 음의 PRE 또는 100% 관측이라면 이 역산 자체가 각각 음의 제거율 또는 무한대 문제를 낳는다. 0 검출은 검출한계 아래라는 정보로 다루고 실제 N=0을 강제하지 않는다.

| 필요한 계수 | 독립 실측 공개 범위(이번 조사) | 별도 계측 제안 |
|---|---|---|
| k_d [s⁻¹] | not found | 표준 오염 웨이퍼의 시간 분할 실험, 재부착 억제 및 유출 입자 측정 |
| k_a [s⁻¹] 또는 v_dep [m/s] | not found | clean wafer에 알려진 크기별 농도의 물을 공급; 린스 단계의 흡착과 건조 성분 분리 |
| V_f [L/wafer]의 장비별 이력, 혼합/유출 계수 | not found | 액막 두께 및 젖은 면적, 추적자 체류 시간과 배출 유량 측정 |
| p_dry | not found | 동일 젖은 상태로 분기한 건조 시험; 건조 배출 입자와 최종 표면 수지 |
| H_ji, b_j, 맵 좌표 등록 오차 | not found(대상 장비별) | 재질별 교정 입자, 반복 스캔, 무세정 이송 대조, 오검출/누락 표본 재검사 |
| g_s,g_f | not found(대상 장비별) | clean wafer·blank UPW·이송 대조; 펌프/노즐 오염원 분리 |

근거와 측정 설계의 연결: https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1109/TSM.2017.2759323 ; https://doi.org/10.1006/jcis.1993.1258 ; https://www.iso.org/standard/75048.html ; SEMI M53 공개 범위(§3.1 URL).

실패 범위는 다음처럼 관리한다.

- **확인된 반례:** 린스가 충분히 길어져 흡착 순변화가 둔화되는 조건, 건조 액막 및 저속 경계층 재부착, 서로 다른 전하의 표면·입자. 이 경우 단조 감소/부피만의 함수 가정을 기각한다. https://doi.org/10.1109/TSM.2017.2759323 ; https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1006/jcis.1993.1257
- **외삽 금지(보수적 설계 정책):** 문헌의 PSL-산화막 조합을 SiO₂/CeO₂/금속 및 패턴·트렌치에 이전하지 않는다. 메가소닉·브러시·화학 반응이 있는 경우 별도 adapter. 정확한 수치 경계 및 보편 임계값은 not found.
- **혼합가정 의심:** 국소 노즐, 웨이퍼 중심/가장자리 유동 차, 부분 건조, 잔류 액적 등이 중요하면 단일 M/V는 위치별 관측에 불충분할 수 있다. Kinoshita의 위치별 효과 및 Handa의 경계층 모형에 근거하여 반경 구획 추가를 고려하되, 구획 개수는 임의 확정하지 않는다. https://doi.org/10.1149/2.0081411jss ; https://doi.org/10.1149/2162-8777/ab9fe9
- **입자 수 보존 실패:** 응집·분해·용해가 검증된 조건에서는 입경 전이 및 물질 질량 수지가 필요하다(본 수지식의 가정 위반). 그 전이율의 린스 독립 실측은 not found.

## 6. (d) 전후 맵과 계측 오차: 겉보기 성공·실패가 뒤집히는 사례

### 6.1 새로 발견한 공개 paired map / count 자료

F. Fournel, L. Bally, D. Dussault, V. Dragoi (2010), *Innovative Megasonic Cleaning Technology Evaluated Through Direct Wafer Bonding*, ECS Transactions 33(4), 495–500. DOI: https://doi.org/10.1149/1.3483540 ; 공개 저자측 문서 https://prosysmeg.com/wp-content/uploads/2021/04/Innovative-megasonic-cleaning-technology-evaluated-through-direct_ECS_2010-1.pdf

Table 1(clean-wafer neutrality test), Fig. 2(세정 전후 웨이퍼 맵 5쌍), Table 2(초기 clean, 질화물 오염 후, 세정 후 세 번의 개수), Fig. 3(입경별 전후 분포 그림)이 있다. 이 원문의 텍스트와 그림의 인덱싱 설명을 확인했다. PDF 스크린샷은 요청했으나 캐시 오류로 직접 이미지의 좌표를 판독하지 못했다. 따라서 원 좌표 CSV, 그림 디지타이징 불확도, SP2 장비별 count 불확도 및 실제 유량 시계열은 not found.

아래는 Table 1의 일부 수치만을 사용한 독립 계산이다. 동일한 순 PRE 정의를 적용하면 음수가 가능하고 무세정 대조군에서도 증가가 나타난다.

| 시험 | 전 [개/wafer] | 후 [개/wafer] | 후-전 [개/wafer] | 순 PRE(계산) |
|---|---:|---:|---:|---:|
| #4 MegPie | 3 | 4 | +1 | -33.33% |
| #17 MegPie | 8 | 13 | +5 | -62.50% |
| #11 무세정 Ref | 23 | 33 | +10 | -43.48% |
| #25 무세정 Ref | 7 | 12 | +5 | -71.43% |

출처: 위 공개 논문 Table 1, https://prosysmeg.com/wp-content/uploads/2021/04/Innovative-megasonic-cleaning-technology-evaluated-through-direct_ECS_2010-1.pdf . 대조군 증가는 저자들이 이송 오염 가능성으로 해석했다. 관측된 증가를 전부 스캐너 잡음 또는 전부 린스 재부착으로 분해할 수 없다.

Table 2의 #1에서 clean 초기 274, 오염 후 5709, 세정 후 237이다. 논문의 배경차감 지표는

$$\mathrm{PRE}_{bg}=100\frac{N_{\rm contaminated}-N_{\rm cleaned}}{N_{\rm contaminated}-N_{\rm start}}=100\frac{5709-237}{5709-274}\approx100.68\%.$$

반면 배경을 차감하지 않는 순 PRE는 약 95.85%이다. 100%를 초과하는 배경차감 지표는 초기 배경도 감소했을 가능성을 반영하는 계산값이지 물리적으로 투입 입자보다 더 많은 오염 입자를 제거했다는 증거가 아니다. 단일 k>0 지수식에 이 지표를 넣을 수 없다. 출처: 위 논문 Table 2. 표의 분모를 반드시 데이터 스키마에 저장한다.

주의: 이 자료는 음향·화학 작동이 있는 세정으로서 **순수 린스 계수 검증용이 아니다**. 공개 표와 전후 그림의 존재만으로 정밀 좌표 매칭이 가능한 것은 아니다.

### 6.2 기타 직접 자료와 검증 가능성

| 자료 | 실제 위치/접근 | 누락 및 사용 가능 범위 |
|---|---|---|
| Nakata 2017 | 저자 공개 본문 Experiment 1, Fig. 1–2, Fig. 6, https://www.researchgate.net/publication/320220890_Particle_Adsorption_Onto_Si-Based_Wafers_in_Ultrapure_Water_Its_Mechanism_and_Effect_of_Carbon_Dioxide | 최종 흡착 수 및 모형 적합의 조건별 그림. 전후 동일 wafer 원좌표와 완전한 불확도 not found. |
| Handa 2020 | 출판사 공개 초록 https://doi.org/10.1149/2162-8777/ab9fe9 | 재부착 가설 지지. 상세 전후 그림·실험 데이터·정확한 레시피 not found. |
| IRDS 2023 UPW | PDF pp. 5–6, Fig. 4 시험 절차, Fig. 5 결과, Table 3 목표치 https://irds.ieee.org/images/files/pdf/2023/WP_Proactive_Particle_Control_in_Ultrapure_Water_2023.pdf | 입경 농도-침착 연계. 동일 웨이퍼 전후 원좌표, 장비 불확도, 독립 탈착 수지 not found. |
| Kinoshita 2014 | Experimental, Fig. 2 초기 오염, 출판사 미리보기 https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing | 실제 시험 전처리·회전·유량 범위 제공. 완전한 paired map 원시표, 각 시간 단계별 N/M 관측과 불확도 not found. |
| Fournel 2010 | Fig. 2, Table 1–2, Fig. 3, 위 공개 PDF | 공개 paired map 그림/수량 표 있음. 순수 린스 아님. 맵 원좌표와 계측 불확도 not found. |

공개 자료의 적합도를 다음처럼 구별하는 것을 제안한다: (A) 완전한 동일 웨이퍼 원좌표·유량/농도 이력·불확도·분리된 린스/건조 입력; (B) 그림 또는 전후 집계값은 있으나 일부 입력 부족; (C) 최종 PRE 또는 연구자 해석만. 이번 조사에서 A급은 not found. Fournel은 세정/계측 반례 B급, Nakata 및 IRDS는 흡착/침착 거동 B급, Handa는 이번에 접근 가능한 범위에서 C급이다. 자료 접근 등급은 논문의 과학적 가치에 대한 순위가 아니다.

### 6.3 불확도 산출과 오용 방지

예를 들어 B,A를 전후 계수 관측으로 두고 충분히 큰 양의 B에서 선형 오차 전파가 타당하다면,

$$u^2(\mathrm{PRE}_{net})\simeq 100^2\left(\frac{u_A^2}{B^2}+\frac{A^2u_B^2}{B^4}-\frac{2A\,\mathrm{Cov}(A,B)}{B^3}\right).$$

u_A,u_B [개/wafer]는 각각 표준불확도, covariance는 [개²/wafer²], PRE의 표준불확도는 percentage point(pp)이다. 순추가 입자 수에 대해서는 u²(Δ)=u_A²+u_B²-2Cov(A,B). 작은 분모와 검출 0, 공간 매칭의 이산 문제에서는 이 선형 근사를 무조건 사용하지 말고 반복측정으로 관측 분포를 추정하거나 Monte Carlo로 전파한다. 근거: JCGM 100:2008, *Guide to the expression of uncertainty in measurement*, https://doi.org/10.59161/JCGM100-2008E ; JCGM 101:2008, https://doi.org/10.59161/JCGM101-2008

중요: 물리적 wafer 간 편차, 동일 wafer 반복 스캔 편차, 이송 오염은 구분한다. 검출 개수를 단순 포아송으로 놓는 것은 독립 계수 가정일 뿐이며 동일 wafer paired 자료의 실제 분포라고 단정하지 않는다. 건조 전후 직접 맵이 불가능하다면 추가 대조군 및 배출계수 관측으로만 제한적으로 귀속한다. 그 자체로 기전별 불확도가 사라지지 않는다.

## 7. (e) 반증을 우선하는 held-out 검증 계획

### 7.1 사전등록할 반례 케이스 H01–H04

아래 표의 수치는 연구에서 관측된 결과가 아니라 **신규 시험을 위한 제안 설정값**이다. Kinoshita의 실험 조건 범위와 건조 절차를 참고하여 선택했지만 동일 실험이라고 주장하지 않는다(https://doi.org/10.1149/2.0081411jss). 실제 레시피의 안전성·물리적 안정성은 장비 담당자가 확인해야 한다. 새로운 실험을 실행한 것이 아니며 실제 y와 tolerance 실측값은 not found. 목적은 누적 물량만으로 예측하는 기준 모델과 최소 2구획 모델을 정면 비교하는 것이다.

공통 조건: 300 mm, 무패턴 열산화막 Si, 500 nm PSL 단일 크기군. 100 nm 열산화막과 초기 약 25,000개를 목표로 하되 각 wafer별 실제 B와 좌표를 검사한다. 초기 오염 방식 및 aging은 기록/고정한다. 온도, pH, 이온강도, POU 농도 및 노즐 위치, 실제 가속 램프와 밸브 전환 시각은 독립 계측하여 입력 파일에 넣는다. 같은 wafer를 서로 다른 레시피에 순차 투입하지 말고 독립 wafer의 매칭 블록 및 무작위 배정을 사용한다. H01–H02는 서로 독립인 최종 검증 팔이 되도록 설계한다.

| ID | 0–30 s | 30–60 s | 60–90 s | 측정 목적 |
|---|---|---|---|---|
| H01 | 0.2 L/min, 10 rpm | 1.0 L/min, 1000 rpm | 공급 0, 건조 2000 rpm | 저속→고속 순서의 최종 count·배출 count |
| H02 | 1.0 L/min, 1000 rpm | 0.2 L/min, 10 rpm | 공급 0, 건조 2000 rpm | 같은 물량·같은 개별 노출, 역순 |
| H03a | 깨끗한 wafer, 독립 측정한 청정 공급수, 0.2 L/min, 10 rpm | 동일 조건 | 동일 건조 | clean control, 새로운 adders |
| H03b | 깨끗한 wafer, 별도 보정 시험에서 정한 비영(非零) 입자 농도, 0.2 L/min, 10 rpm | 동일 조건 | 동일 건조 | 오염 공급수에 의한 순증가 가능성 |
| H04 | 무세정, 동일 시간의 이송/검사 대조 | 무세정 | 동일 검사 환경 | 기기·이송 adders와 공정 효과 분리 |

H01/H02의 이상적 접촉수 W=0.2×0.5+1.0×0.5=0.6 L/wafer. 실제 적분 유량을 검증에 사용한다. H03의 목표 물량은 0.2 L/wafer. H03b의 구체 농도 수치 및 허용 농도는 장비·계측 검증 전 확정할 수 없어 not found. 실제 POU C_i(t)를 동일 크기 구간으로 기록하며, H03b 농도 설정값은 관측 결과를 보기 전에 봉인한다. wet stop 시 관측 불가인 N/M은 별도 동등 wafer 중단 실험 또는 배출 시계열로 제약하며 직접 관측이라고 허위 표기하지 않는다.

1차 기준 모형 M0: N=N₀exp(-kW), k를 훈련 조건에서만 추정하고 음의 PRE를 강제로 0으로 바꾸지 않는다. 이 모형은 H01/H02의 물량 차이가 0일 때 같은 초기 N에 대하여 같은 순결과를 예측한다. M1: §4.2 두 상태 모형, 별도 보정 실험으로 k_d,k_a,V_f,p_dry 및 계측 H를 추정하고 고정한다. H01/H02에서 차이가 반드시 관측되리라는 보장은 없다. 관측 차이가 불확도 이내라면 단일 모델의 부적합이 입증되지 않은 것이다. 다만 이것은 모든 입력 조건에서 두 모형이 등가라는 증명도 아니다.

출판 근거와 시험 설계의 연결: https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1109/TSM.2017.2759323 ; https://doi.org/10.1149/2.0081411jss ; https://doi.org/10.1006/jcis.1993.1258

### 7.2 예측 변수·오차 단위·대조

| 예측량 | 단위와 평가식 | 반증 의도 |
|---|---|---|
| Y_after,i | 개/wafer, E_i^val=Ŷ_after,i-Y_after,i | 모델 출력에 관측 연산 H 적용 후 비교 |
| Δ_i | 개/wafer, Δ=Y_after-Y_before | clean wafer에서 양의 adders 검증 |
| PRE_net,i | pp 오차, 100(1-Y_after/Y_before) | B>0일 때만 계산; 분모 고정 |
| 순서 대비 D_i | 개/wafer, 두 팔의 초기 count 차이를 보정한 순변화 평균의 차 H01-H02 | 같은 W에 따른 M0 예측의 불변성 반증 |
| 누적 배출 E_i(t_R/t_D) | 개/wafer, 배출 농도×유량의 시간 적분 | 탈착·재부착·배출 혼동 방지 |
| 구획별 밀도 및 map | 개/m² 또는 구획별 count 오차, 좌표 매칭 신규/소실 수 | 총량 적합만으로 공간적 오류를 숨기지 않음 |
| 물량 | L/wafer, W_pred-W_meas | 물리 제거 성능과 자원 원장을 별도 검증 |

훈련에 쓰는 wafer·조건·측정 반복과 held-out의 전체 run ID를 분리한다. 같은 wafer의 구역이나 시간 행을 무작위로 나눠 누출을 발생시키지 않는다. 파라미터 잠금 후 입력과 예측 파일의 해시·모델 버전·기기 교정 버전·판정 계약을 기록하고, 관측값은 제3자가 보관한다. 이미 공개 결과를 읽은 위 논문은 블라인드가 아니라 공개 재현 벤치마크/반례이다. 공개 자료를 블라인드라 부르지 않는다.

### 7.3 허용오차를 사전 결정하는 방법 — 불확도를 키워 통과시키지 않기

Eça, L., Dowding, K., Roache, P. J. (2020), ASME Verification & Validation Symposium, https://doi.org/10.1115/VVS2020-8826 ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . V&V20 해석에서 실험-모델 차이는 특정 검증 변수와 조건에 대한 모형오차 추정의 출발점이며, 그 자체가 합격 기준은 아니다.

제안하는 프로젝트 판정 계약은 다음과 같다. 비교 오차 E=S-D는 계수 [개/wafer] 또는 PRE [pp], u_exp,u_num,u_input은 같은 단위의 표준불확도이다. 모델 구조 오차는 여기에 임의의 불확도로 넣어 숨기지 않는다. 상호 독립인 성분에 대해서:

$$u_{\rm val}=\sqrt{u_{\rm exp}^2+u_{\rm num}^2+u_{\rm input}^2},\qquad U_{\rm val}=k_{\rm cov}u_{\rm val}.$$

상관이 있으면 공분산 또는 공동 샘플링을 이용한다. k_cov는 목표 coverage와 분포를 사전 명시해 결정한다. k_cov=2가 항상 정확한 95%를 의미하지 않는다. 불확도 표현 근거: https://doi.org/10.59161/JCGM100-2008E

허용 모델오차 τ_i는 센서 오차를 보고 사후 정하는 값이 아니라 사용 목적에서 역산한다. 예를 들어 다음 공정이 허용하는 크기별 입자 예산에서 타 공정·초기조건·계측 오차 예산을 제외한 나머지를 모델오차에 할당한다. 실제 TAKT 공정별 허용 입자 수와 예산은 not found. 숫자를 임의로 공인 기준처럼 제공하지 않는다. 계측 능력과 검증 표본 수는 사전에 평가한다.

보수적 삼분 판정(우리 제안, V&V20 자체의 합격 조항이 아님; JCGM 106의 불확도 기반 적합성 판정 개념 참고 https://doi.org/10.59161/JCGM106-2012):

$$
\begin{cases}
\mathrm{PASS} & |E|+U_{\rm val}\leq\tau_i\\
\mathrm{FAIL} & |E|-U_{\rm val}>\tau_i\\
\mathrm{INCONCLUSIVE} & \text{그 외}.
\end{cases}
$$

U가 큰 상태에서 |E|≤U라는 이유만으로 통과시키지 않는다. 구간별/복수 팔의 동시 판정 방식을 봉인한다. 예시(가상 산술, 문헌/실측 tolerance 아님): τ=10 개, U=4 개라면 |E|=6 이하는 합격, |E|>14는 실패, 중간은 불확정이다. 입경별 n이 작으면 절대 개수 오차가 더 적합할 수 있으며 PRE 비율만으로 판정하지 않는다. 반복수는 보정/대조에서 추정한 분산과 사전 지정한 허용오차에 따라 설계하며 held-out 결과를 본 후 늘려 성공처럼 보이게 하지 않는다.

실제 독립 검증 결과: **not found / NOT RUN**. 현재로서는 H01–H04를 입증된 검증 자료로 등록할 수 없다. M1도 M0보다 예측 우위가 실측된 것이 아니다.

## 8. 구현 판정과 다음 연구의 중단 조건

TAKT/공통 엔진에 필요한 것은 모델 라이브러리의 이름 수가 아니라 조건별 검증 상태의 분리이다. 다음은 본 보고서의 제안이다.

| 상태 | 조건 |
|---|---|
| algebra_verified | 수지, 단위, 양수 보존, 입력 전환, 저장·복원 시험 통과 |
| calibrated_in_domain | 장비·표면·입자·레시피별 독립 계측으로 제한된 계수 식별 |
| validated_in_domain | 봉인된 held-out에서 용도별 계약 충족 |
| inconclusive | 입력 누락, 식별 불충분, 관측 불확도 과대, 실패도 합격도 단정 불가 |
| out_of_domain | 조건 외삽, 다른 세정 기전, 젖음/구조 변형 또는 계측 범위 이탈 |
| rejected | 사전 판정 계약 실패; 모델 개정 후 새 홀드아웃 필요 |

상태 구분은 V&V의 검증 변수 및 검증 조건 제한을 공정 엔진에 적용한 자체 설계이다. 근거 https://doi.org/10.1115/VVS2020-8826 ; https://doi.org/10.59161/JCGM106-2012

한 줄로 정리하면, **rinse → dry → inspection의 물질·관측 경계를 구별하지 않고 PRE만 맞추는 모델은 수치가 그럴듯해도 물리 검증에는 실패할 수 있다.** 반대로 위 조건을 충족하는 제한적 도메인에서 M0가 held-out을 통과하고 복잡한 M1이 예측 개선을 입증하지 못한다면, 그 좁은 도메인에서는 더 단순한 모델을 유지하는 것이 가능하다.

조사 한계: 기존 원문은 GitHub에서 읽었고, 새로 확인한 출판사 초록, 공개 저자 원문, SEMI/ISO 공개 범위 및 공식 메트롤로지 자료를 구분했다. Handa와 Riley의 상세 본문, 일부 PDF 시각 판독(스크린샷 실패), 장비별 불확도와 기계판독 원자료는 확보하지 못했다. 실제 린스·건조 독립 측정 없이 수치를 채우거나 검증을 완료했다고 표시하지 않았다. 독립 재현 실패 자체의 출판 사례 및 정량적 보편 계수 범위는 not found. 제안 시험의 시간·설정값과 모델 상태명·판정 방식은 프로젝트 요구에서 선택한 설계안이지 문헌 공인 규격이 아니다.

## 9. 이 반대 증거 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 직접 지원 출처 |
|---|---|
| 단일 PRE/물량 지수식은 비교 기준으로만 유지; 탈착과 배출 사이 액막 상태 추가 | https://doi.org/10.1149/2162-8777/ab9fe9 |
| 린스와 건조를 별도 상태 전환으로 분리, 잔류 액막 침착 허용 | https://doi.org/10.1006/jcis.1993.1258 ; https://doi.org/10.1109/TSM.2017.2759323 |
| 입자·표면 전하, 이온강도 및 회전/유량 이력별 모델 도메인 기록 | https://doi.org/10.1006/jcis.1993.1257 ; https://doi.org/10.1149/2.0081411jss |
| 저속 린스 성공을 린스 단독 계수로 역산하지 말고 동일 사용량 역순 시험 도입 | https://doi.org/10.1149/2.0081411jss ; https://doi.org/10.1149/2162-8777/ab9fe9 |
| POU 액중 농도 및 표면 스캐너를 별도 교정, LSE/실제 직경 구분 | https://www.iso.org/standard/75048.html ; https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces ; https://www.nist.gov/publications/measurement-100-nm-nist-srm-1963-laser-surface-light-scattering |
| 전후 위치 매칭·무세정 대조, 음의 PRE와 배경차감 >100% 보존; 메가소닉 자료는 일반 린스 검증에서 배제 | https://prosysmeg.com/wp-content/uploads/2021/04/Innovative-megasonic-cleaning-technology-evaluated-through-direct_ECS_2010-1.pdf ; https://doi.org/10.1063/1.3089820 |
| 작은 입자 계측 한계와 로드맵 목표를 실측 제거율로 취급하지 않음 | https://irds.ieee.org/images/files/pdf/2023/WP_Proactive_Particle_Control_in_Ultrapure_Water_2023.pdf |
| 독립 계수와 원시 데이터 미확보를 not found로 등록하고 검증 완료 판정 보류 | https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1115/VVS2020-8826 |
| 블라인드 전 용도별 허용오차·불확도·실패/불확정 기준을 봉인 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1115/VVS2020-8826 |
