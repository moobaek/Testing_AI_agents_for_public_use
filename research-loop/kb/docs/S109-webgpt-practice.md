---
id: S109-webgpt-practice
question_id: S109
domain: semiconductor-processes
source: webgpt-practice
title: 이온 주입의 누적 선량과 깊이 분포
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ION_IMPLANT 행의 공정 모델·실측 연결 한계
---
# S109 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 이온 주입 선량·투영 깊이의 축약 모델: 양산 장비 계측, 표준물질 및 상용 TCAD 관점

- 조사일: 2026-11-29
- 시각: 현장 실무 · 표준 · 벤더. 이온 주입 일반 이론의 재조사가 아니라 실제 장비가 무엇을 제어하고 어떤 측정값으로 모델을 승인하는지에 집중한다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S109/webgpt.md (master, 읽은 blob SHA 491576e808184772e0d838e7d68f7a10875d66a7). LSS, SRIM, Hobler, Oosterhoff, NIST SRM 2133/2134/2137, 기존 Gaussian/Pearson 수식 및 3종 검증 예시는 이 문서에서 반복하지 않는다. 이번 조사에서 새로운 표준·벤더 문헌을 우선했다. 단, 물리량 정의 및 표준물질 교정의 연결을 위해 필요한 최소 공통식을 포함한다.
- [확립] 정의, 직접 확인한 수치 또는 명시된 규격의 적용 범위. [관행] 공개된 특정 장비·시험실 운영 방법. [벤더] 공급자 자체 시험/사양/주장(독립 인증 아님). [조건부] 다른 장비·조건으로 이전할 수 없는 내용 또는 불일치. [제안] TAKT/공통 엔진의 설계·시험 계약이며 보편 표준이나 실측 합격을 의미하지 않는다. **not found**는 이번 공개 조사에서 확인하지 못했다는 뜻이다.
- 가정: 우선 평탄한 단결정 Si의 B, P, As 단원자 주입, 주입 종료 직후(as-implanted) 화학 농도를 다룬다. BF₂, 다가 이온 및 마스크는 입력과 실패 조건을 설명하기 위한 확장 항목이다. 활성화, 열처리, 전기적 특성은 별도 물리 변환이다. 장비 선택 및 검증 허용치는 아직 프로젝트에서 승인되지 않았다.

## 0. 현장 시각의 핵심 결론

**채택 권고: 장비의 폐루프 선량 적산기 + 조건별로 실측 검증된 깊이 분포 라이브러리 + 독립 계측 모형**을 서로 다른 구성 요소로 둔다. 단순 Gaussian은 저위험 시험용 시작점이지 제품의 모든 도핑 레시피에 통용되는 기본 정확도 보증이 아니다. 실제 상용 TCAD의 사례에서는 dual-Pearson 표를 사용하면서도 실험 구간, 계산으로 연장한 구간, 다른 표로 전환하는 구간을 명시한다. 이 구분을 엔진의 자동 모델 선택 규칙에 가져오는 것이 기존 보고서에서 달라지는 가장 중요한 부분이다. 근거: Silvaco ATHENA User's Manual (2008), §3.5, Table 3-7, https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf.

| 역할 | 현장 증거 | 우리 엔진에서 바뀌는 것 |
|---|---|---|
| 실제 선량 제어 | Axcelis H200의 PR outgassing 보상 on/off | 단순 전류×시간 대신 보정 위치, 스캔 패스, 중성화/빔 손실 상태 분리 |
| 선량의 의미 | ISO/TR 16268:2009 §3 | 명목·입사·포획·잔류 선량을 서로 다른 필드로 저장 |
| 깊이 계수 선택 | ATHENA SVDP 조건표 | 보간, 외삽, 미지원 상태를 구분; 장비가 가능한 레시피와 모델 유효 범위의 교집합만 사용 |
| 생산 계측 | Nova 인라인 SIMS와 SEMI 4점 탐침 | 직접 화학 농도, 전기적 대리 지표, 장비 제어 신호를 구별 |
| 독립 기준 | NMIJ CRM 5603-a의 ICP-MS/INAA 인증 | 얕은 As의 별도 잔류 선량 교정 경로 추가 |
| 합격 판정 | ISO/IEC 17025와 ILAC G8 | 먼저 사용 목적·불확도·판정 규칙을 고정하고 데이터 취득 |

근거 URL: https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://www.iso.org/standard/41628.html; https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://www.novami.com/wp-content/uploads/2023/05/whitepaper-ion-implantation-applications-for-in-line-sims-metrology.pdf; https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure; https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://www.iso.org/standard/17025; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/.

## 1. (a) 공정 경계: 장비가 표시하는 dose를 물질 상태로 직접 복사하지 말 것

### 1.1 ISO/TR 16268의 네 가지 선량

[확립/표준 정의] ISO/TR 16268:2009, Surface chemical analysis — Proposed procedure for certifying the retained areic dose in a working reference material produced by ion implantation, §3.5, §3.7–3.9, §3.11–3.16. 이 기술보고서는 균질 조성의 매끈한 지름 50 mm 이상 웨이퍼, Si보다 원자번호가 큰 분석원소, 명목상 단일 동위원소, 통상 10¹³–10¹⁶ atoms/cm²인 작업표준물질(WoRM)의 잔류 선량 인증을 대상으로 한다. Si보다 가벼운 B나 Si와 다른 모든 공정에 인증 절차를 자동 확장하면 안 된다. P/As는 원자번호 조건을 충족하더라도 다른 적용 조건까지 확인해야 한다. 용어의 물리적 구분은 그 밖의 주입 모델에도 유용하다. 공식 범위 https://www.iso.org/standard/41628.html; 공개 샘플 §3 https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf.

| 기호 | 정의 및 단위(단원자 이온 기준) | 데이터 소유자 |
|---|---|---|
| D_nom | 장비가 전류 적산과 스캔 면적으로 산출한 명목 선량, ions/cm² | 장비/레시피 |
| D_rec | 표면에 실제 입사한 이온·동일 종 중성입자의 개수/기하학적 표면 면적 | 물리 입력 |
| D_imp | 입사한 입자 중 재료 안에 포획된 개수/면적 | 재료 변화 |
| D_ret | 이후 재방출을 제외하고 종료 시점에 남은 주입 원자의 개수/면적 | 화학 물질 상태 |
| D_act | 전기적으로 활성인 도펀트의 깊이 적분(우리의 별도 상태), atoms/cm² | 후속 열처리/전기 모델 |

앞 네 개는 ISO의 areic-dose 용어를 엔진 명명 규칙으로 옮긴 것이다. 마지막은 자체 추가 상태이며 표준의 네 가지 선량 정의에 속하지 않는다. 면적은 미세 요철의 전개면적이 아닌 기준 평면상의 기하 면적이라는 점도 중요하다. 근거 https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf; 전기적 대리 계측의 적용 범위 https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure.

[제안/유도] 시작은 웨이퍼의 배경 농도, 물질 층, 결정 방향, 사전 손상 및 온도, 장비 교정 상태를 인계받는 이벤트이다. 빔 도달과 스캔을 처리하는 동안 다음 장부를 병행한다.

$$
D^{rec}_{s,j}=\sum_k \Delta N^{rec}_{s,j,k}/A_j,\quad
D^{imp}_{s,j}=D^{rec}_{s,j}-D^{back}_{s,j}-D^{trans}_{s,j}
$$

$$
D^{ret}_{s,j}(t_{k+1})=D^{ret}_{s,j}(t_k)+
\Delta D^{imp}_{s,j,k}-\Delta D^{reem}_{s,j,k}.
$$

s: 원소/동위원소, j: 웨이퍼 평면 셀, k: 시간 구간, A_j: cm², N: 입자수, D: ions/cm² 또는 단원자에 대해 atoms/cm², back: 후방산란, trans: 관심 재료를 통과한 양, reem: 이전 또는 현재 주입된 도펀트의 재방출/제거. 위 손실 항은 상호 중복되지 않도록 경계에서 정의한다. 다층에서는 한 층의 trans가 다음 층의 입력이 될 수 있으며 웨이퍼 전체 손실로 중복 기록하지 않는다. 화학 배경 농도는 별도 상태로 유지한다. 이 수지는 ISO 정의에서 구성한 엔진 장부이며, 각 손실의 보편 계수는 **not found**. 근거 https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf.

### 1.2 현장 계측의 최소 계약

[관행/벤더] Axcelis의 A. Gupta, A. Ray, M. Ameen, R. Rzeszut (2022 온라인 공개), MRS Advances, Introducing the Purion H200 single wafer high current implanter, Fig.1 및 본문. 빔 경로에 종 선택, 집속, 자기 스캔, 각도 교정, 가감속 및 에너지 필터가 분리되어 있으며, 각도 계측과 선량 피드백을 사용한다. 다음 표는 이를 기반으로 한 장비 입력 계약이다. https://doi.org/10.1557/s43580-022-00412-1; https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf.

| 입력 | 기호, 단위 | 계측/기록(설계 권고) | 근거 |
|---|---|---|---|
| 선택한 종·전하 | s, z (정수); B⁺, P²⁺ 등 | 분석 자석의 m/q 및 분해능, 레시피 설정, 가감속 후 전하교환 여부. 전류 표기 eμA와 pμA 구별 | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041; https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf |
| 원시 전류 | I_raw(t), A | cup 식별자/위치, bias·이차전자 억제, 영점 및 증폭기 교정, 전하 적산, beam blank 기록 | https://patents.google.com/patent/US20070278427A1/en; https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf |
| 보정된 입사 전류 | I_ch(t), A | post-filter 기준인지 source 기준인지, 장비 내부 손실 및 중성화 보상 알고리즘·버전, 유효 플래그 | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://patents.google.com/patent/US20070278427A1/en |
| 면적과 스캔 | A_scan, cm²; w_j(t), 무차원 | 컵 개구·평면 위치, wafer/beam scan 궤적, pass ID, 속도(cm/s), overscan, edge exclusion, 노출 mask map | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf |
| 에너지 | E, keV/ion | 교정된 추출 전위·터미널 전위 및 가감속 단계, 분석기, 후단 에너지 순도. 레시피 E_cmd와 입사 E_meas 분리 | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 |
| 방향 | θ tilt, φ twist, deg | 웨이퍼 법선과 결정축 기준 각각 기록, beam angular distribution, miscut, 각도 센서 상태 | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 |
| 온도·표면 | T, °C 또는 K, oxide/resist 두께 nm | 냉각/척 상태, 기판/레지스트, PR outgassing와 진공 계측, 사전 주입/손상 및 표면 준비 시각 | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf |
| 결과 | C(x) atoms/cm³, x cm, D_ret atoms/cm² | 독립 표준물질로 교정한 SIMS 및 적합한 별도 절대량 시험. 전기적 시트 저항은 별도 결과 | https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://www.iso.org/standard/51418.html; https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure |

[확립/유도] 단일 전하 상태의 전기 전류를 입자 유량으로 환산한다. e=1.602176634×10⁻¹⁹ C (정확한 기본 전하값, https://physics.nist.gov/cuu/Constants/Value/e.html). eA(전기 암페어)와 particle A(1가 전하 기준으로 환산한 입자 유량)를 구분한다.

$$
I_{particle}=\frac{I_{electrical}}{|z|},\qquad
\dot N_{ch}=\frac{I_{electrical}}{|z|e},\qquad
E[\mathrm{keV/ion}]=|z|V_{eff}[\mathrm{kV}].
$$

마지막 식은 초기 운동에너지를 무시하고 모든 가감속 전위를 V_eff로 반영한 경우이다. E는 이온 1개당 에너지이다. 예를 들어 2가 B의 150 pμA는 전기 전류 300 μA에 해당한다(단일 z=2, 입자 전류 정의를 전제로 계산). E와 전류의 전하 보정은 독립적이다. 150 μA라는 숫자만 저장하면 선량에서 두 배 오차가 가능하다. 근거 https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041; https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://physics.nist.gov/cuu/Constants/Value/e.html.

[제안] 복수 전하·중성화·스캔을 포함하는 수치 적산 계약:

$$
\Delta D^{rec}_{s,j,k}=\frac{\nu_s}{A_j}\int_{t_k}^{t_{k+1}}
\left[\sum_{z\ne0}\frac{I^{hit}_{s,z}(t)w_{s,z,j}(t)}{|z|e}
+\dot N^{hit}_{s,0}(t)w_{s,0,j}(t)\right]dt .
$$

I^hit는 웨이퍼 면으로 전달되는 보정된 해당 종의 전기전류(A), w는 공간 배분율(총합 ≤1; 아직 셀에 배분되지 않은 빔에만 적용), Ṅ_0은 해당 중성 입자수/s, ν_s는 이온 1개당 해당 도펀트 원자수, A_j cm², 시간 s. BF₂에서 B 원자수 ν_B=1이지만 동일 총에너지의 단원자 B와 다른 정지/해리 커널을 사용해야 한다. 여기서는 분자 커널의 실측 계수 **not found**. 장비가 이미 중성 보정 완료한 particle-equivalent current를 제공한다면 중성 항을 두 번 더하지 않는다. 근거 https://patents.google.com/patent/US20070278427A1/en; https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf; https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf.

[조건부] 실측 전류가 단일 컵만 존재할 경우 중성화와 전달 손실을 각각 식별할 수 없을 수 있다. 이때 계수 임의 대입 대신 dose_estimated 상태로 둔다. Axcelis의 Huang, Freer, Ye, Godfrey, Graf, Splinter (2007), 미국 공개특허 US20070278427A1, Closed loop dose control for ion implantation, Fig.4 및 설명은 상류·후단 전류와 중성화/전송 손실을 구분하는 장비 설계 사례이다. 특허는 모든 제품에 구현되었다는 증거가 아니다. https://patents.google.com/patent/US20070278427A1/en.

### 1.3 표준물질 제작 수준의 장비 조건은 양산 전체의 보증값이 아니다

[관행/기술보고서] ISO/TR 16268 §6.2.1에 관한 공개 검색 발췌에는 WoRM/TrRM 제작 장비에 대한 300 keV급 이상, 질량 분해능 M/ΔM 이상적 목표 500 이상, 전류·조성·에너지의 불확도 각각 ±1% 이내(95% 수준), 중성 성분 분리 또는 target-station 저 10⁻⁵ Pa 수준, Si(100) 기준 7° tilt와 30° twist 권고, 주변 Faraday cup overscan 배치가 나온다. 공식 초록 및 공개 샘플에서는 전체 절차와 선량 정의를 확인했다. §6.2.1의 완전한 유료 본문은 미확인(수치는 검색 색인으로 확인한 제한적 근거); 표준 준수를 주장하기 전 정식 판본 재확인 필요. 특히 각도 권고는 해당 표준물질의 목적이지 최적의 모든 소자 레시피라는 뜻이 아니다. 근거 https://www.iso.org/standard/41628.html; https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf; https://standards.theiteh.com/catalog/standards/iso/8a9f1af3-6c07-4acf-a71d-b03d42d2751a/iso-tr-16268-2009.

§3.12에 나온 100회의 동일 스캔 패턴 완료 시간이라는 하한 개념은 특정 정량 주입/기준물질 제작 절차의 정의다. 이를 모든 장비의 최소 pass 수라고 해석하지 않는다. 실제 장비 시험에는 두 번의 패스로 선량 제어를 확인한 사례도 있다(다음 절). https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf; https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf.

현재 사용자의 실제 장비 종류, 측정된 전류 영점/offset, 에너지 spread, 각도 분포, 중성화 계수, pass별 전하량 원시 로그: **not found**.

## 2. 양산 운전 수치: 전류·스캔·각도가 깊이 커널의 사전 조건

### 2.1 고전류 장비에서의 에너지·전력 제약

[벤더] Gupta et al. (2022), MRS Advances, 위 논문의 Fig.1b, 식(1), Fig.2, Fig.3 및 Applications space. H200의 제시된 운전 예(장비/옵션 한정):

| 조건 | 공개 수치 | 해석 |
|---|---|---|
| B⁺, P⁺, As⁺ 등 1가 종 | 대표 최대 230 keV; 2가 460 keV까지 응용 범위 | 입사 에너지 상한 예시, 모델 정확도 상한 아님 |
| 대표 spot beam, 40 keV 초과 영역 | B⁺/BF₂⁺ ≥20 mA, P⁺/As⁺ ≥35 mA | 스캔 유효 전류가 항상 이 값이라는 뜻 아님 |
| 통상 응용 | 10¹³–10¹⁶ atoms/cm², 확장 10¹⁷ atoms/cm² | 최대 전류와 에너지·선량 동시 달성 보장 아님 |
| 300 mm 웨이퍼 냉각 옵션 | 2 kW: 100 keV×20 mA 또는 200 keV×10 mA(1가); 2.3 kW 옵션 | 열적 제약이 전류를 제한 |
| PR 손상 시험 | B⁺ 200 keV, As⁺ 120/140 keV, 10¹⁶ atoms/cm², 여러 scan 설정 | Fig.2b: 2400 W의 As에서 scan 설정에 따라 blister 여부가 달라짐 |

출처 및 위치: https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf pp.2–5(PDF 페이지 기준); https://doi.org/10.1557/s43580-022-00412-1. Fig.1b, 2, 3은 화면으로 직접 대조했다. 논문은 여러 실제 전력 디바이스 fab에서 qualification되었다고 공급자가 보고하나 고객별 독립 원시 시험 성적표 **not found**.

[확립/유도] 단일 종이 가진 운동에너지의 전달률은 전력으로 환산할 수 있다.

$$
P_{beam}[\mathrm W]=E[\mathrm{keV/ion}]\frac{I_{electrical}[\mathrm{mA}]}{|z|}
=E[\mathrm{keV/ion}]I_{particle}[\mathrm{mA}].
$$

입사 입자 운동에너지의 최대 전달률이며 실제 웨이퍼/레지스트에 흡수된 열은 손실 및 분배를 별도 고려한다. 따라서 P_beam과 온도는 같지 않다. 스캔으로 공간·시간별 입열이 달라질 때 단순 온도 상한만으로 물질 손상 이력을 재현할 수 없다. 근거 https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf, https://physics.nist.gov/cuu/Constants/Value/e.html.

[제안] 균일 스캔에서 공급자 식(1)을 사용할 수 있다.

$$
t_{beam}=\frac{|z|e\,D_{target}A_{scan}}{\nu_s I_{scan}}
$$

D_target: 명목 도펀트 atoms/cm², A_scan: 그 전류 정의와 일치하는 스캔 면적 cm², I_scan: 해당 영역의 전기전류 A, t_beam: beam-on s. 중성화·공간 손실·잔류율을 무시하거나 해당 보정에 포함한 경우의 식이다. 장비 takt time은 별도 load/unload, 펌프, 안정화, 설정 시간 및 interruption을 더한다. 실제 장비별 overhead: **not found**. https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf 식(1).

### 2.2 실제 PR 보상 시험 수치: 단일 보정 계수가 불충분함을 보여주는 증거

[벤더/실측] 위 Axcelis 논문 Fig.3, PDF p.5. PR 세로 띠 웨이퍼, 20 cm/s 명목 scan 속도, 두 pass, B⁺/As⁺의 세 에너지. 아래 수치는 보상 ON의 원 그림 우측 작은 표에서 직접 읽었다. dose shift는 bare-wafer 대비 상대 선량 차이의 평균, vertical uniformity는 위아래 방향 line scan의 1σ 지표(%). 제조사가 사용한 관측 신호의 독립 절대 불확도, 전체 2D 원시 배열 및 각 pass 전류 시계열은 **not found**.

| 종 | E (keV) | 명목 dose (atoms/cm²) | shift (%) | vertical uniformity (1σ, %) |
|---|---:|---:|---:|---:|
| B⁺ | 80 | 2.63×10¹⁴ | +0.35 | 0.27 |
| B⁺ | 120 | 2.63×10¹⁴ | +1.09 | 0.36 |
| B⁺ | 180 | 2.15×10¹⁴ | −0.10 | 0.64 |
| As⁺ | 80 | 4.29×10¹⁴ | −1.02 | 0.79 |
| As⁺ | 120 | 3.22×10¹⁴ | −1.15 | 1.28 |
| As⁺ | 180 | 2.15×10¹⁴ | +0.93 | 0.95 |

출처 https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf Fig.3; https://doi.org/10.1557/s43580-022-00412-1. 이 수치는 특정 보상 결과에 한정되며 표준의 보편 허용치도, 주입 깊이 정확도도 아니다. 보상 OFF의 정확한 수치 표와 원시 좌표 데이터는 **not found**; 곡선은 그림에 있다. 엔진에서 보상 on/off의 effect direction을 검증할 수는 있지만 6개 숫자를 잔류율 η로 사용하면 안 된다.

[제안/정의] 지도 기반 선량 제어 지표를 다음과 같이 통일한다.

$$
\bar D_A=\frac{\sum_j A_j D_j}{\sum_j A_j},\qquad
U_{A,1\sigma}=100\frac{\sqrt{\sum_j A_j(D_j-\bar D_A)^2/\sum_j A_j}}{\bar D_A}.
$$

D_j: 해당 지표 종류(rec 또는 ret)를 명시한 선량 atoms/cm², A_j cm², U: %. 기준값 D_ref와 비교한 평균 shift=100(\bar D_A−D_ref)/D_ref [%]. 유효 영역/edge exclusion, map 샘플링, 표본/모집단 분산, 면적 가중치를 반드시 기록한다. 1D line scan 지표, 2D 면적 지표, 웨이퍼 간 repeatability는 각각 다른 분모와 표본이다. 균일도가 낮아도 평균 dose는 목표값에서 벗어날 수 있다. 이 정의는 자체 구현용이며 Fig.3의 정확한 데이터 처리 알고리즘이나 SEMI 강제식이라고 주장하지 않는다. 근거 https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure; https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers.

[제안] 제어 모형의 최소 형태는 목표 선량과 누적 추정 선량의 차이로 pass 종료 및 다음 pass 속도를 조정하고, 장비 로그의 scan profile을 추종하는 것이다. 진공 변화→전류 감소→스캔 속도 조정은 가능한 원인 사슬이지만, 실제 감도 dI/dp, 중성화 cross-section, 제어기의 PID 이득·응답 지연, PR 방출량: **not found**. 이를 모델 검증 완료 값으로 두지 않는다.

### 2.3 각도는 장비의 설정 정확도와 결정의 실제 상대각도를 구분

[벤더] Applied Materials VIISta 900 3D 공개 제품 설명은 수평·수직 각도 정확도 0.1°, 선택 옵션의 최대 tilt 60° 및 closed-loop 균일도/각도 제어를 소개한다. 웹 검색 색인에서 읽었으며 제품 페이지 직접 열기는 403이었다. 해당 숫자의 시험 방법, 분포의 정의(최대오차/1σ), 고객 측 독립 시험 보고서 **not found**. https://www.appliedmaterials.com/kr/ko/semiconductor/products/processes/implant/viista-900-3d.html.

[제안] 각도 정확도 사양을 곧 채널링 분율 오차로 변환하지 않는다. 결정 miscut와 beam divergence, tilt/twist의 합성 분포가 실제 입사 방향을 결정하는 입력이므로 좌표계와 각도 교정 이력까지 갖춰야 한다. 예시: 목표 tilt=0°와 tilt=7°를 같은 '정상 장비' 플래그로 처리하지 말 것. 실제 Eaton 사례의 조건별 차이 §4.2. 근거 https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041; https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf.

## 3. (b)(c) 현장에서 쓰는 축약 깊이 모델과 공개 유효 범위

### 3.1 상용 TCAD가 모델을 선택하는 방식

[관행] Silvaco, ATHENA User's Manual, 2008-04-14, SSUPREM4 analytic implant models, §3.5.1, Table 3-7 및 pp.3-68~3-69. 공개 대학 미러로 접근한 옛 버전 매뉴얼이다. 2026년 최신 Silvaco 제품의 동작 보장과 동일시하지 않는다. 이 판에서는 University of Texas at Austin의 실험 기반 SVDP(SIMS-Verified Dual Pearson) 모멘트 표가 기본으로 쓰이며, 범위 밖에서는 표준 표를 이용한다. https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf.

| 종 | 소프트웨어 지원 E (keV) | 실험 확인 E (keV) | 표의 명목 dose (/cm²) | 각도 범위 |
|---|---:|---:|---:|---|
| B | 1–100 | 5–80 | 10¹³–8×10¹⁵ | tilt 0–10°, 회전 0–360° |
| BF₂ | 1–80 | 5–65 | 동일 | 동일 |
| P | 12–200 | 15–80 | 동일 | 동일 |
| As | 1–200 | 5–180 | 동일 | 동일 |

출처 https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf, Table 3-7 및 각주. 실험 에너지 범위를 모든 dose×각도×막 조합의 독립 검증으로 읽으면 안 된다. B는 15–80 keV에서 screen oxide 1.5–40 nm 실험 확인, 50 nm까지 연장; 나머지 표는 native-oxide 조건. 5 keV 미만 B/BF₂/As는 UT-MARLOWE 0.5 keV 계산과 5 keV 실험계수 사이 보간이며 10–15 keV에서도 표면 조건을 걸친 보간이 존재한다. 소프트웨어가 숫자를 출력하는 것과 실측 정확도 검증이 다르다. 실제 원래 SIMS 점 배열, 모든 모멘트의 공분산, 독립 실험별 오차 및 상용 표의 재배포 라이선스: **not found**. 해당 표를 복제해 우리 제품에 내장하지 않고 계약된 외부 solver 또는 공개/자체 계측표 사용을 권고한다.

[벤더/조건부] 같은 매뉴얼은 약 0.5–1.5 nm의 얇은 native oxide나 표면 무질서층이 저에너지 주입에서 중요하다고 경고하며, 표의 저농도 끝부분에 측정 감도 이하의 연장도 포함한다. 검색 원문 추출에서 감도 수치의 단위가 깨져 있으므로 정확한 수치/단위 재확인 **not found**. 표면층이 작다고 무조건 제거하거나, 수치 출력 꼬리 전체를 관측된 사실로 취급해서는 안 된다. https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf p.3-69.

### 3.2 엔진용 최소 수식(벤더 구현을 그대로 베끼는 것이 아님)

[제안/정의] 깊이 x는 표면 법선 방향 cm, C_s는 배경을 뺀 화학 농도 atoms/cm³. 공정에서 얻고자 하는 세 종류의 양:

$$
D=\int_0^L C_s(x)dx,\quad R_p=\int_0^L xC_s(x)dx/D,\quad
\sigma=\sqrt{\int_0^L(x-R_p)^2C_s(x)dx/D}.
$$

D는 잔류 선량 atoms/cm², R_p는 평균 투영 깊이 cm, σ=ΔR_p는 깊이 분포의 straggle cm, L은 선언한 측정/재료 경계 cm. 피크 깊이 R_m=argmax C_s(x)는 별도 출력. SIMS 곡선에 대한 Pearson 피팅이 네 모멘트를 제공하는 실제 사례는 Eaton Table I/II https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041이다.

[제안] 선택된 커널 K(x;E,s,θ,φ,T,D_history,stack)≥0, 적분=1(cm⁻¹)을 두고 시간 구간의 잔류 원자 분포를 더한다. 깊이 bin i의 폭 Δx_i[cm]에 대해

$$
p_{i,k}=\int_{x_i}^{x_{i+1}}K(x;\xi_k)dx,\qquad
C_{i,k+1}=C_{i,k}+\frac{\Delta D^{imp}_k p_{i,k}-\Delta D^{reem}_{i,k}}{\Delta x_i}.
$$

여기서 ξ_k는 그 구간의 실제 물질/빔 상태; p_i는 무차원 분율; ΔD_imp는 해당 영역에 포획된 atoms/cm², ΔD_reem_i는 그 bin의 원자 제거량/면적. Σ_i p_i=1인 경계 내에서만 성립한다. 반사·층간 투과를 정규화로 숨기지 않는다. 기존 농도 변화가 생기면 loss 항의 원자수가 음수가 되지 않게 제한한다. 근거 https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf; https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf.

낮은 채널링의 후보 Gaussian:

$$
K_G(x)=Z^{-1}\frac{\exp[-(x-\mu)^2/(2s_g^2)]}{\sqrt{2\pi}s_g},
\quad Z=\int_0^L\frac{\exp[-(x-\mu)^2/(2s_g^2)]}{\sqrt{2\pi}s_g}dx .
$$

μ, s_g 단위 cm; s_g>0; Z 무차원. 절단 후의 실제 R_p, σ는 μ, s_g와 달라질 수 있으므로 계산한 모멘트로 검증한다. R_m, R_p, σ를 모두 동일시하지 않는다. 비대칭이나 채널링에 대한 혼합 커널의 자체 표현:

$$
K(x)=(1-f)K_{core}(x)+fK_{tail}(x),\quad 0\le f\le 1 .
$$

K_core 및 K_tail은 각각 정규화된 Pearson 계열 또는 실측 분포; f는 꼬리 성분에 배분된 잔류 원자 분율(무차원)이다. 실제 채널링으로 이동한 입자의 물리 분율과 통계적으로 적합한 f는 같은 것으로 단정하지 않는다. 각 성분 평균 m_1,m_2 및 분산 v_1,v_2에 대해

$$
R_p=(1-f)m_1+fm_2,\quad
\sigma^2=(1-f)v_1+fv_2+f(1-f)(m_2-m_1)^2.
$$

위 식은 확률 혼합의 모멘트에서 유도한 것으로, 작은 깊은 꼬리도 평균 및 분산에 영향을 줄 수 있음을 보여준다. SVDP의 존재와 실제 모멘트 실험 근거 https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041. 공개된 공통 f, 계수별 불확도·온도/beam-current-density 민감도는 **not found**. 이들은 레시피별 검증을 통해 채워야 한다.

### 3.3 채널링, 마스크 및 모델 전환

[벤더] Silvaco, Simulation Standard, Investigating Two Dimensional Implantation Effects Using The BCA Model (웹 게시물은 1999년 기사에 연결), 공개 설명은 결정 격자의 충돌을 계산하는 BCA를 분석식이 정확히 다루지 못하는 2차원 효과와 특정 강한 채널 방향의 대안으로 설명한다. https://silvaco.com/ko/simulation-standard-ko/investigating-two-dimensional-implantation-effects-using-the-bca-model/. 정확한 상용 solver 실행 비용 및 독립 정확도 수치 **not found**.

[제안] 실제 선택 정책은 장비 범위, 재료 조건, 계측 범위, 라이브러리의 검증 범위의 교집합을 검사한다.

| 판정 | 조건 | 동작 |
|---|---|---|
| VERIFIED_CANDIDATE | 독립 계측으로 승인된 종/에너지/각도/표면/선량/이력 조합 | 계수표 내부 보간 및 검증 기록을 표시 |
| INTERPOLATED | 각 축의 인접 실측이 존재하고 해당 보간 자체 검증이 아직 없음 | 예측 가능, 독립 정확도 합격 금지 |
| EXTRAPOLATED | 계산으로 연장된 구간/감도 이하 꼬리 | 경고, 연구 용도로만 실행 |
| FALLBACK | 분석 모델로 표현할 수 없는 채널링/층 구조/마스크 측벽 | 검증된 결정 BCA 또는 실측 커널 요청 |
| OUT_OF_DOMAIN | 필요한 입력·계수·외부 모델 없음 | 계산 승인 거부, not found 표시 |

근거 https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://silvaco.com/ko/simulation-standard-ko/investigating-two-dimensional-implantation-effects-using-the-bca-model/; https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf. '실험 확인'이라는 벤더 표기만으로 VERIFIED_CANDIDATE 이후의 독립 합격을 부여하지 않는다. 다층/3D CAD에서는 표면 방향, mask 입사 노출, 실제 깊이 원점 및 각 재료 경계를 넘겨주고 평탄 1D 커널을 임의의 3D 표면에 붙이지 않는다. 공정 누적 dose에 따라 손상 상태가 변하는 경우 최종 dose에 맞춘 표를 모든 시간 틱의 미분 커널처럼 적용하지 않는다. 이런 누적 이력 모형과 미분 커널의 직접 식별은 **not found**. 가변 이력에 대한 첫 단계는 최종 레시피가 고정된 단일 공정만 지원하고 중간 상태는 입사 선량까지만 검증하는 것이 안전하다.

## 4. (c)(d) 기존 조사에 없던 장비 실측 계수와 공개 농도 분포

### 4.1 데이터의 독립성 등급

[제안] 공개 그림이 있는 것과 절대량이 독립적으로 검증된 것을 구별한다. 등급은 보고서 자체 분류이다.

| 등급 | 데이터 요건 | 용도 |
|---|---|---|
| A | 입사 계측 이력, 독립 잔류 선량, 농도/깊이 불확도, 원자료 | end-to-end |
| B | 다른 분석법으로 인증된 잔류량 + 깊이 그림/표, 입력 일부 미확인 | 잔류량 교정, 형상 제한 검증 |
| C | 명목 레시피 선량 + 공개 SIMS 곡선/모멘트, 독립 선량 인증 없음 | 조건별 형상/상대 변화, 계산 대조 |
| D | 공급자 공정 제어 지표/계측 반복성만 존재 | 제어/계측 모형 테스트 |

A에 해당하는 양산 장비 공개 데이터는 이번 조사에서 **not found**. 기존 일반 보고서의 NIST 자료에 더하여 아래 새 사례를 조사했다. 정의 근거 https://www.iso.org/standard/41628.html; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://www.novami.com/wp-content/uploads/2023/05/whitepaper-ion-implantation-applications-for-in-line-sims-metrology.pdf; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041.

### 4.2 Eaton 장비 + Charles Evans and Associates SIMS (C 등급)

L. Rubin, W. Shaw, M. A. Jones (Eaton Semiconductor Equipment Operations), R. G. Wilson (Hughes Research Laboratories), 1997 IEEE 발행, Proceedings of the 11th International Conference on Ion Implantation Technology, pp.567–570, Ranges and Moments of Depth Distributions of Boron and Phosphorus Implanted into Silicon in the Energy Range 1.7–5.0 MeV with an Eaton NV-GSD/VHE Implanter. 공개 사본은 특허심판 증거 Intel Ex.1041에 첨부된 당시 논문이다. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041.

[확립/해당 실험] bare Si에 B²⁺ 1.7/2.3/3.0 MeV(150/150/115 pμA), P²⁺ 3.0/3.5 MeV(500 pμA) 및 P³⁺ 4.0–5.0 MeV(90 pμA), 냉각 50°C 미만. nominal dose 10¹³–2×10¹⁴ cm⁻² 및 일부 10¹⁵–10¹⁶ cm⁻². CAMECA sector SIMS, B에는 산소 primary/양 secondary, P에는 Cs primary/음 secondary. Table I/II의 값은 SIMS에 적합한 Pearson IV 모멘트이다. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 §II, Tables I/II.

아래는 원문 중 방향 효과를 비교할 수 있는 일부 실측값이다(μm 단위; 원래 전체 표는 p.570). 단위와 선량 조건을 함께 기록했다.

| 종 | E (MeV) | D_nom (cm⁻²) | tilt/twist (deg) | R_m (μm) | R_p (μm) | σ (μm) | 왜도 |
|---|---:|---:|---|---:|---:|---:|---:|
| B | 1.7 | 10¹⁴ | 7/27 | 2.610 | 2.579 | 0.178 | −1.40 |
| B | 2.3 | 10¹⁴ | 7/27 | 3.285 | 3.242 | 0.181 | −1.47 |
| B | 3.0 | 10¹⁴ | 7/27 | 3.862 | 3.830 | 0.186 | −1.29 |
| B | 1.7 | 10¹⁴ | 0/0 | 2.600 | 2.619 | 0.201 | +0.84 |
| B | 2.3 | 10¹⁴ | 0/0 | 3.298 | 3.356 | 0.262 | +1.81 |
| B | 3.0 | 10¹⁴ | 0/0 | 3.904 | 4.030 | 0.324 | +2.58 |
| P | 4.0 | 10¹⁴ | 7/27 | 2.908 | 2.839 | 0.285 | −1.83 |
| P | 5.0 | 10¹⁴ | 7/27 | 3.248 | 3.177 | 0.289 | −1.45 |

출처: https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 Table I, II. 저자 표의 일부 수치에 대한 재구성. 독립 입사 fluence 계측 교정 및 실제 retained fluence, 점별 신뢰구간/원시 CSV는 **not found**. 저자는 B R_p 비교에서 실험오차 약 5%를 언급하지만 이것을 모든 값의 확장불확도로 적용하지 않는다.

[유도/비교] 3 MeV B에서 0°/0°와 7°/27°의 차이는 R_p=+0.200 μm(+5.22%), σ=+0.138 μm(+74.19%), 왜도 부호 반전이다. 분모는 7/27의 값. R_p만 합격하면 심한 폭/꼬리 오류가 누락될 수 있다. 1.7 MeV B의 Table I로부터 계산한 σ 증가는 12.9%인데 논문 본문의 일반 요약 수치(49%를 포함)와 직접 대응하지 않는다. 다른 기준 비교 가능성을 배제할 수 없으므로 **표 행의 동일 dose·각도 조건 계산값을 우선**하며 요약 수치를 전체 범위로 쓰지 않는다. 또한 P TRIM 비교의 부호 서술과 표의 값에 불일치가 있어 4 MeV P의 행을 직접 비교한다. TRIM92 R_p 2.523 μm vs SIMS 피팅 2.839 μm → (2.523−2.839)/2.839=−11.1%; σ 0.232 vs 0.285 μm → −18.6%. 이는 당시 코드 및 해당 조건에 한정되고 최신 SRIM의 일반 오차라고 할 수 없다. 근거 https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 Table I/II 및 Discussion.

[관행/조건부] Fig.1–3은 B, Fig.4–7은 P의 농도-깊이 실측 그림이다. Fig.3은 1.7 MeV B 0° tilt에서 조건 민감성을 보여주고, Fig.7은 4.5 MeV P, 10¹⁴ cm⁻²의 tilt 비교다. 실제 농도 좌표는 그림 digitization이 필요하고 Table I/II의 각도와 그림의 nominal angle이 다른 경우 혼합해서는 안 된다. 저자들이 Fig.3 차이를 결정 절단 방향 변동(전형적 ±0.5°)으로 해석한 것은 해당 실험의 조건부 원인 해석이며 독립 miscut 원자료는 **not found**. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 pp.568–570.

### 4.3 NMIJ CRM 5603-a: 얕은 As의 독립 인증 선량 (B 등급)

National Metrology Institute of Japan/AIST, Reference Material Certificate, NMIJ CRM 5603-a, Low Energy Arsenic Implanted Silicon, 공개 sample certificate 2020-04-01, pp.1–3. https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf.

| 항목 | 원문 값/조건 |
|---|---|
| 물질 | 300 mm p-type 단결정 Si(100)에서 절단한 15 mm 사각, 두께 0.8 mm |
| 주입 | ⁷⁵As, 명목 10 keV, dose level 3×10¹⁵ atoms/cm² |
| 독립 인증 | ICP-MS 및 INAA 질량 결과와 광학적 면적 측정, 381.7±9.0 ng/cm² |
| 확장불확도 | k=2, 약 95%; 9.0/381.7=2.36% (계산) |
| 잔류량 환산 | 원문 3.07×10¹⁵ atoms/cm², 평균 주입 깊이 약 10 nm라는 참고 설명 |
| SIMS | Fig.1, p.2: 1 keV Cs⁺ 분석 빔, 표면 법선에 60°; quadrupole로 ⁷⁵As²⁸Si⁻ 검출 |
| 제한 | 잔류 선량만 인증; 에칭 금지, 작은 측정 spot은 복수 위치 평균 권고; 인증 유효기간은 출하 후 1년 |

출처 https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf. 위 60°는 **SIMS 분석 이온의 각도**이며 As 주입 장비의 tilt가 아니다. 전류, 스캔 면적 및 입사 선량 교정값, As charge state/tilt/twist, 독립 계측된 R_p/σ 및 그 불확도: **not found**. Fig.1의 공개 위치는 확인했으나 그림 스크린샷의 서버 렌더링이 실패하여 곡선의 수치 digitization을 하지 않았다. 인증서의 표는 질량 면밀도 표이지 깊이 농도 raw table이 아니다.

[유도] 질량 면밀도 ρ_A [ng/cm²]를 원자 면밀도로 환산:

$$
D_{cert}=\rho_A \,10^{-9}\frac{N_A}{M},\qquad U_D=U_{\rho_A}\,10^{-9}\frac{N_A}{M}.
$$

M=74.9216 g/mol(인증서 사용값), N_A=6.02214076×10²³ mol⁻¹(정확한 정의값). 계산 D_cert≈3.068×10¹⁵ atoms/cm², U_D≈7.23×10¹³ atoms/cm². 분자량 표준불확도를 무시한 환산이며 인증값 자체를 바꾸는 작업이 아니다. https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf. 명목 3×10¹⁵ 대비 인증값이 약 2.3% 높다고 물리적 잔류율 η>1이라고 판단하지 않는다. 명목량은 독립 입사량이 아니기 때문이다.

### 4.4 Nova 인라인 SIMS: 제품 웨이퍼의 공간 분포 (C/D 등급)

B. Hickey, W. T. Li, S. Okada, L. Rooney, F. Zhang, 2023-01-26, Nova 기술 백서 Ion Implantation Applications for In-Line SIMS Metrology, pp.1–3. https://www.novami.com/publications/ion-implantation-applications-for-in-line-sims-metrology/; https://www.novami.com/wp-content/uploads/2023/05/whitepaper-ion-implantation-applications-for-in-line-sims-metrology.pdf.

| 공개 위치 | 관측 및 조건 | 사용 가능성/제약 |
|---|---|---|
| p.2 Fig.3 | Si B, 명목 10¹⁵ atoms/cm², 5/10/20/30 keV, 인라인과 lab SIMS 곡선 | 에너지별 형상 비교. 절대 선량의 독립 인증 및 각 곡선 점별 불확도 not found |
| p.3 Fig.4 | 10 keV B의 peak concentration wafer map | 위치별 차이. 전 영역 raw map 및 보정 면적 not found |
| p.3 Fig.5 | 인접 위치 5개 프로파일의 비교 | 측정 반복성의 proxy, 같은 지점 반복 측정이나 절대 정확도 아님 |
| p.2–3 | 300 mm 자동 계측, 50×50 μm 제품 metrology pad, 공급자 주장 일반 RSD <2% | 장비 자체 사례. 모든 원소/레시피의 보증치와 혼동 금지 |

출처 https://www.novami.com/wp-content/uploads/2023/05/whitepaper-ion-implantation-applications-for-in-line-sims-metrology.pdf. 이 자료는 별도 lab SIMS와 비교하므로 인라인 운영 검증에 의미가 있지만 양쪽이 공통 RSF에 의존하면 절대량의 독립 검증이 아닐 수 있다. 농도/깊이별 상관 오차와 독립 fluence, 주입 beam history는 **not found**. Nova의 SIMS가 세 관측치를 동시에 측정하는 사실과 SIMS만이 유일한 가능한 물리 측정법이라는 공급자 표현은 분리한다. 타 분석법과의 절대 비교는 NMIJ 인증과 같은 별도 경로가 필요하다. https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://www.novami.com/wp-content/uploads/2023/05/whitepaper-ion-implantation-applications-for-in-line-sims-metrology.pdf.

### 4.5 국내 실험실·양산 장비의 초저에너지 검증 경계

Youn-Seoung Lee, Won-Jun Lee, Myeung Hee Lee, Sa-Kyun Rha (2008), Journal of Surface Analysis 14(4), 420–423, Study of Implanted B⁺ and P⁺ Ions into Si (100) for Ultra Shallow Junction by SIMS. https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf.

[확립/해당 시험] Varian VIISta 80에서 0.5/1/2 keV B⁺·P⁺, 명목 10¹⁵ atoms/cm², HF 제거 표면, 7° tilt; 별도 950/1000/1050°C 10 s RTA 조건. KBSI CAMECA IMS-6f, 2 keV O₂⁺ primary, 250×250 μm raster, Tencor P-2 crater profilometry; B 농도 KRISS CRM 03-04-300, P CEA implant standard 교정. 깊이 척도 정확도 ±5%, 정밀도 2%라고 논문에 명시한다. Fig.1 등 깊이 그림(p.421 이하)과 주입/열처리 조건을 구별한다. 이 수치로 미지의 다른 장비 SIMS의 불확도를 설정하지 않는다. 해당 시료의 절대 입사 fluence 독립 계측, 점별 U_C, 독립 원시 표: **not found**. 출처 https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf §2 및 결과.

이 저에너지 사례는 5 keV 미만이 실험적으로 존재하더라도 ATHENA 2008 SVDP의 실험 검증 범위와 다른 조건이라는 점을 보여 준다. 또한 열처리 데이터를 as-implanted 검증 대상으로 섞지 않아야 한다. 근거 https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf.

### 4.6 공개 자료 종합 및 not found

| 데이터 | 명목 dose | 독립 dose | 깊이 관측 | 불확도/한계 | 권고 |
|---|---|---|---|---|---|
| Eaton 1997 | 있음 | not found | Fig.1–7, Table I/II | R_p 관련 저자 약 5% 언급; 점별 not found | MeV 모델 형상·각도 검증 후보 |
| NMIJ 5603-a | 있음 | ICP-MS/INAA 인증 | p.2 Fig.1 | dose 2.36% 확장; 깊이는 not found | 얕은 As 교정 및 제한 형상 평가 |
| Nova 2023 | 있음 | not found | Fig.3–5 | RSD <2% 공급자 주장 | 인라인 계측 모형 검증 |
| Lee et al. 2008 | 있음 | CRM에 의한 농도 교정; 해당 시료의 독립 입사량 not found | Fig.1 등 | depth ±5%, precision 2%; 농도 점별 not found | 저에너지 경계, 후속 열처리 분리 |
| Axcelis 2022 | 있음 | not found | Fig.3 선량 shift/균일도(깊이 아님) | 독립 dose/깊이 불확도 not found | 제어 상태 시험 |

출처 https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://www.novami.com/wp-content/uploads/2023/05/whitepaper-ion-implantation-applications-for-in-line-sims-metrology.pdf; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf; https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf.

독립 입사 fluence와 독립 잔류 fluence, beam-current history, charge state, 실제 스캔 및 깊이-농도 raw point table 및 불확도 전부를 한 번에 제공하는 산업 사례: **not found**. 숫자 원표가 없는 그림을 CSV로 만들 때는 좌표 추출 도구 버전, 축 보정, digitization 불확도, 논문 단위 및 sample ID를 남긴다. 이번에는 그림을 임의 데이터로 재구성하지 않았다.

## 5. 현장 표준·검사 규격: 계수표의 유효 영역과 측정기의 유효 영역을 각각 검사

### 5.1 SIMS 농도/깊이 교정

ISO 공개 카탈로그/초록의 확인 결과. 아래는 시험법 범위이며 이온 주입 모델의 정확도 허용치가 아니다.

| 기관·문서(연도) | 공개 범위/의미 | 엔진 적용 |
|---|---|---|
| ISO 17560:2014 | Si 중 B 10¹⁶–10²⁰ atoms/cm³, crater ≥50 nm, magnetic sector 또는 quadrupole SIMS | B depth assay 유효 플래그 |
| ISO 14237:2010 | 단결정 Si의 균일 B 농도 10¹⁶–10²⁰ atoms/cm³, implanted CRM으로 교정된 균일 물질 | 주입 시료와 별도의 농도 scale 기준 |
| ISO 12406:2010 | Si 중 As 10¹⁶–2.5×10²¹ atoms/cm³, crater ≥50 nm | As depth assay 유효 플래그 |
| ISO 18114:2021 | 균일 조성 matrix, 주입 종 peak ≤1 at.%에서 ion-implanted RM의 RSF 결정 | 고농도에서 외삽 경고 |
| ISO 20341:2003 | multiple delta layer로 leading/trailing decay length 및 Gaussian broadening 평가, 표면 비정상 구간 제외 | 독립 계측응답 함수 교정 |
| ISO/TR 16268:2009 | 표준물질 retained dose의 전달·비교 인증 | 절대량 교정 lineage |

원문 URL(행 순서): https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/06/51/65114.html?browse=ics; https://www.iso.org/standard/44882.html; https://www.iso.org/standard/51418.html; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/01/80189.html; https://www.iso.org/standard/34162.html; https://www.iso.org/standard/41628.html. ISO 17560/12406의 50 nm는 crater 전체 깊이 조건이지 얕은 주입 피크가 50 nm보다 커야 한다는 뜻이 아니다. 단, 표면 천이 구간 및 분해능을 독립 평가해야 한다. P에 대해 B/As와 동등한 적용 범위의 ISO 원문 시험법은 **not found**. ISO 18114의 1 at.% 한계와 ISO 12406의 높은 농도 범위를 같은 절차의 동일 상한이라고 혼동하지 않는다(방법별 적용 조건 다름). 해당 고농도 조건에서 실제 RSF 보정법의 상세 계수와 유료 본문 **not found**.

[제안/정의] SIMS의 raw secondary intensity를 농도로 변환할 때 공통 matrix signal로 정규화한 비 r(x)=I_s(x)/I_m(x), I_s,I_m counts/s, RSF R [atoms/cm³]를 둔다.

$$
C_{obs}(x)=Rr(x),\qquad
R=\frac{D_{ref}}{\int r_{ref}(x)dx}.
$$

두 번째 식은 배경 제거와 일정 RSF, 해당 깊이 창이 인증 dose 전체를 포괄한다는 전제에서 정의로 유도된다. C_obs는 농도, D_ref는 별도 인증 표준시료의 원자 면밀도, 적분 cm. 검증할 웨이퍼 자체의 명목 선량으로 R을 맞추고 같은 곡선 적분을 선량 검증에 쓰는 순환을 금지한다. 계측 출력은 다음과 같은 독립 calibration 층을 갖는다.

$$
y_i=\int H(x_i,x')C(x')dx'+b_i+\epsilon_i.
$$

H는 깊이응답(cm⁻¹), b와 ε는 농도 단위의 배경과 오차. H의 실제 형태는 reference delta layers로 검증하며, 표면 transient가 크면 위치 불변 convolution을 강제하지 않는다. 원시 x는 sputter time→crater depth 교정으로 얻고 비균일 sputter rate는 별도 처리한다. 근거 https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/01/80189.html; https://www.iso.org/standard/34162.html; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/06/51/65114.html?browse=ics; https://www.iso.org/standard/51418.html; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf.

[관행/실측] P. Chi, D. S. Simons, J. M. McKinley, F. A. Stevie, C. N. Granger (2001), AIP Conference Proceedings 550, High Precision Measurements of Arsenic Implantation Dose in Silicon by Secondary Ion Mass Spectrometry; 같은 저자(2002), Journal of Vacuum Science and Technology A 20(3), As/P 연구. 분석 ion/matrix ion 선택, 에너지 bandpass, sample holder 조건을 최적화해 5% 다른 dose를 분별한 결과를 보고한다. 이 분별능은 5% 이내 절대 정확도 보증이 아니다. https://www.nist.gov/publications/high-precision-measurements-arsenic-implantation-dose-silicon-secondary-ion-mass; https://www.nist.gov/publications/high-precision-measurements-arsenic-and-phosphorous-implantation-dose-silicon-secondary. 이미 일반 조사에서 사용한 2002 근거는 2001 산업 metrology 절차와 비교하기 위해 필요한 부분만 연결했다.

### 5.2 생산 관리 대리 지표: SEMI 4점 탐침의 정확한 용도

[표준] SEMI MF374-0312 (Reapproved 1023), Test Method for Sheet Resistance of Silicon Epitaxial, Diffused, Polysilicon, and Ion-Implanted Layers Using an In-Line Four-Point Probe with the Single-Configuration Procedure. 공식 초록: 원형 시료 지름 >15.9 mm, 적용이 알려진 막 두께 ≥0.2 μm, 저항 10–5000 Ω 범위, 웨이퍼 중앙 single-configuration. https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure.

[표준] SEMI MF1529-0923, Test Method for Sheet Resistance Uniformity Evaluation by In-Line Four-Point Probe with the Dual-Configuration Procedure. 두 배선 구성의 비교로 면저항 균일도를 측정하고 주변 probe 간격 세 배 영역은 제외한다. 이전 2022 재승인판의 공개 초록은 0.05 μm 박막까지 가능하되 0.2 μm 미만은 특별 주의가 필요하다고 기술했다. 현행판의 이 세부 두께 조건 완전 원문은 **not found**; 현장 적용 전에 현행 정식판 확인. https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure; https://store-dev2.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure. SEMI MF1618의 공개 소개도 균일도 관련 참고문헌이다: https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers.

[확립/유도] 단순 평행 전도층 근사에서

$$
G_\square=q_e\int_0^L[\mu_n(x)n(x)+\mu_p(x)p(x)]dx,\qquad R_\square=1/G_\square .
$$

q_e=e[C], n,p는 자유 전자·정공 수밀도 cm⁻³, μ_n,μ_p는 이동도 cm²/(V·s), L 및 x는 cm, G_square S/□, R_square Ω/□. 이 식은 국소 전도도의 깊이 적분이며 SEMI 시험법 전체의 계산 절차를 재현한 것은 아니다. 실제 측정은 표준의 기하/시료/온도 조건을 따라야 한다. 근거(전기적 측정 범위 및 실제 주입 후 면저항·이동도 비교) https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf; e 값 https://physics.nist.gov/cuu/Constants/Value/e.html.

[제안] R_sheet를 일정한 이동도와 100% 활성화를 가정하여 화학 dose로 바로 역산하지 않는다. 면저항은 열처리와 활성화 상태의 별도 관측값으로만 연결한다. SEMI 시험법은 'implant layer'를 대상으로 한다고 해서 화학 깊이 또는 as-implanted 도펀트 수를 직접 인증하는 것이 아니다. 근거 https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure; https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf. 생산 센서는 도즈 적산·각도·압력, 검사 센서는 SIMS 및 sheet-resistance를 별개 변수로 인계한다.

### 5.3 표준의 공백

ISO/SEMI의 위 문서들은 측정량 정의, 표준물질과 전기·화학 측정 방법을 제공한다. 그러나 범용 B/P/As의 R_p/σ/f 채널링 계수를 강제하거나 장비 종류에 무관한 합격 허용오차를 정하는 ISO/IEC/SEMI/ASTM/VDI/VDA/SAE 문서: **not found**. 관련 없는 표준을 수집하는 대신 위 직접 관계된 표준을 채택한다. ASTM 이전 번호에서 전환된 SEMI 규격과 ISO의 유료 정식 본문을 계약 문서로 확보하는 것은 추후 현장 도입 업무이며 이번 웹 검색에서는 대부분 공식 범위 및 공개 미리보기만 검토했다.

## 6. (e) held-out 검증을 양산 qualification 방식으로 설계

### 6.1 공개 재현 H-P1: 다른 에너지의 실측 모멘트(후향적)

[제안] Eaton Table I에서 동일 10¹⁴ cm⁻², 7°/27° B의 1.7 MeV, 3.0 MeV 행만 학습에 사용하고, 2.3 MeV 행은 검증으로 격리한다. 실제 측정 행은 공개되어 본 조사에서 이미 열람했다. 따라서 아래 계산은 분리 방법을 설명하는 **후향적 재현**이지 결과를 보지 않은 블라인드 검증을 수행했다는 뜻이 아니다.

입력 이력: bare Si, B²⁺, 2.3 MeV, 150 pμA, 명목 10¹⁴ cm⁻², 7°/27°, 냉각으로 <50°C 유지, 주입 직후 SIMS. 실제 current(t), scan coverage, dwell, charge calibration, 독립 D_rec/ret는 **not found**. 따라서 time integration의 검증이 아니라 명목 입력에서 형상을 예측하는 시험이다. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 §II, Table I.

고정 모델: R_p 및 σ를 1.7, 3.0 MeV 두 점으로 선형 보간한다. E는 MeV이며 λ=(2.3−1.7)/(3.0−1.7)=6/13.

$$
\widehat R_p=2.579+(3.830-2.579)\lambda=3.15638\ \mathrm{\mu m}
$$

$$
\widehat\sigma=0.178+(0.186-0.178)\lambda=0.18169\ \mathrm{\mu m}.
$$

공개 비교값(2.3 MeV 행): R_p=3.242 μm, σ=0.181 μm, 오차는 각각 약 −85.6 nm, +0.69 nm. 상대 오차 −2.64%, +0.38%(실측값 분모). 이는 표의 피팅 모멘트로부터 유도한 산술 비교다. 깊이 허용오차·표준불확도 및 원시 곡선이 없으므로 PASS/FAIL을 선언하지 않는다. 0°/0° 행은 별도 방향 hold-out으로 분리해야 한다. 에너지별 같은 표에서 개별 depth bin을 무작위로 나누어 시험하면 누설이 발생하므로 행/시료 단위로 분리한다. 출처 https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 Table I.

### 6.2 신규 시료 H-P2: 절대량과 깊이를 독립적으로 판정할 수 있는 계획

[제안/가정] 공개된 NMIJ 얕은 As CRM을 **교정용**으로 활용하고, 동일 웨이퍼를 다시 검증용이라고 부르지 않는다. 신규 lot의 평탄 Si(100) As⁺ 10 keV를 대상으로 아래 예시 프로토콜을 제안한다. 시료는 unmasked, 알려진 표면 산화막과 손상 상태로 준비한다. actual oxide thickness, implant tilt/twist, wafer miscut와 온도는 독립 측정. 10 keV에서 SVDP 계수의 표면 준비 조건을 확인한다. https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf. 다음 숫자는 현장 장비 사양이 아니라 실험 설계 가정이다.

| 구분 | 동결 입력/독립 관측 계획 |
|---|---|
| 기본 레시피 | As⁺, E=10 keV, 목표 명목 5×10¹⁴ atoms/cm², 평탄 150 mm wafer, 예시 유효 스캔 영역 A_scan=200 cm²(overscan 포함한 균일 조사 면적; wafer 면적과 구별), 7°/27° 설정, actual angle/miscut 측정 |
| 입력 이력 예시 | 보정된 uniform scanned current 100 μA, 80.1088317 s; 2 s off; 50 μA, 160.2176634 s. 각 on 구간 동일 명목 전하, off 적산 없음. 실제 장비 로그에서는 pass 및 scan 면적, 빔 안정화 구간 포함 |
| 독립 입사량 검증 | 교정된 전하 적분 계측, 독립 전달/중성 성분 진단과 공간 dose map. 전류 합계와 분모 면적 동시 확인 |
| 독립 잔류량 | 웨이퍼 companion coupon 또는 분리 영역의 검증된 INAA/ICP-MS, 또는 해당 깊이/매질에서 교정된 RBS. NMIJ 인증서를 교정 계통에만 사용 |
| 깊이 농도 | 신규 웨이퍼 SIMS, 독립 CRM으로 RSF 교정, 별도 깊이 표준·crater 측정, 표면 transient 평가, 배경·검출한계 기록 |
| 반복/분리 | 먼저 교정용 웨이퍼, 이후 별도 lot의 validation wafer를 지정; 공정 순서를 기록하고 코드/계수 및 tolerance hash를 예측 전에 등록 |

위 레시피는 시뮬레이터를 검증하기 위한 가상 입력이지 실측이 아니다. 실제 장비가 A_scan=200 cm²를 해당 전류 정의로 스캔할 수 있는지, 제안 각도에서 채널링을 충분히 억제하는지, 검증 시험실의 불확도: **not found**. 확인 후 독립 시험 담당자가 결과를 열람하기 전에 프로토콜을 동결해야 한다. NMIJ sample certificate에 명시된 10 keV는 nominal energy이며 인증 깊이/에너지 절대 정확도 기준이 아니다. 근거 https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf; https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://www.iso.org/standard/51418.html.

예시 입력의 해석: 두 on 구간의 전하는 각각 0.00801088317 C, 합 0.01602176634 C. 200 cm²와 +1가를 가정하면

$$
\widehat D_{nom}=\frac{0.01602176634}{200\cdot1.602176634\times10^{-19}}
=5.0\times10^{14}\ \mathrm{ions/cm^2}.
$$

출처 e의 정의 https://physics.nist.gov/cuu/Constants/Value/e.html; 식의 근거 https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf Eq.(1), https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf. 150 mm wafer의 기하학 면적을 대신 분모로 넣으면 overscan을 이중 반영할 수 있다. 실제 투과/중성화/재방출을 모르는 상태에서는 D_ret 및 R_p/σ의 수치 예측은 **not found**; 계수표와 retention calibration을 확보한 뒤 실측 결과를 열기 전에 예측값을 생성해야 한다. 이 시험은 아직 실행하지 않았다.

### 6.3 측정창, 예측 관측량 및 오차 단위

[제안] 다음은 판정 계약의 자체 정의이며 SEMI/ISO가 제시한 모델 허용치가 아니다. 사전에 화학 농도의 배경을 빼는 방법, 측정 깊이 창 W=[x_a,x_b], 검출한계 LOD, 깊이 응답, wafer 공간 sampling을 고정한다. W는 분석법의 유효 범위와 사용 목적에 맞추어 선정한다. 특히 초표면·감도 이하 구간을 제거했으면 whole-wafer/whole-profile absolute dose와 동일시하지 않는다. https://www.iso.org/standard/51418.html; https://www.iso.org/standard/34162.html; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf.

| 지표 | 오차 정의 | 단위/분모 |
|---|---|---|
| 입사 선량 | e_rec = D̂_rec−D_rec | atoms/cm²; 상대 e/D_rec×100 |
| 잔류 선량 | e_ret = D̂_ret−D_ret | atoms/cm²; 상대 e/D_ret×100 |
| 평균 깊이 | e_R=10⁷(R̂_p−R_p), cm 입력 기준 | nm |
| straggle | e_σ=10⁷(σ̂−σ) | nm |
| 피크 깊이 | e_m=10⁷(R̂_m−R_m) | nm |
| 로그 농도 | sqrt(Σ_i Δx_i[log10(Ĉ_i/C_i)]² / Σ_i Δx_i) | dex, 고정 W의 LOD 이상 적격 bin |
| tail | 100(F̂_tail−F_tail), F_tail=∫_{x_*}^{x_b} C dx / ∫_{x_a}^{x_b} C dx | percentage points, x_*는 사전 고정 |
| 공간 균일도 | U_A,1σ 및 목표 dose shift | %, 면적 및 기준값 분모는 §2.2 |

D가 0인 경우 상대 오차는 정의하지 않는다. log 지표의 Ĉ≤0은 실패 또는 사전 정의한 censored 규칙을 적용하며 결과에 맞춰 작은 값을 대입하지 않는다. 기준은 depth bins의 폭을 가중한 값으로 불균일 sampling에서도 같은 측정창을 비교하도록 한다. 소자 공정 목적에 따라 tail과 peak를 필수로 둘 수 있다. 근거 https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041; https://www.novami.com/wp-content/uploads/2023/05/whitepaper-ion-implantation-applications-for-in-line-sims-metrology.pdf; https://www.iso.org/standard/34162.html; https://www.iso.org/standard/41628.html. 계산형 shape validation에는 독립 선량을 조건으로 사용할 수 있지만 그 시험은 end-to-end dose validation과 별도로 표시한다.

### 6.4 사전에 허용오차를 결정하는 현장 규칙

[표준/지침] ISO/IEC 17025:2017은 시험·교정기관의 역량/공정성/일관된 운영에 대한 규격이다. ILAC G8:09/2019은 적합성 진술 시 decision rule 사용 지침이며, ILAC G17:01/2021은 시험 불확도 평가/보고 지침이다. https://www.iso.org/standard/17025; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/; https://ilac.org/publications-and-resources/ilac-guidance-series/. 이러한 지침은 특정 반도체 공정의 모델 오차 상한을 정해주지 않는다.

[제안] 합격 한계를 정하는 절차:
1. 용도(교육 시각화/경향 판단/실제 setpoint 후보)를 먼저 승인하고 하류 공정의 허용 편차에서 깊이/농도/dose 허용 오차를 유도한다. 예: 원하는 잔류량 공차가 제품의 농도/전기 요구로부터 도출되는지 확인. 사용자 실제 공정 공차 **not found**.
2. 검증에 쓸 측정기의 calibration, repeatability, reproducibility, 샘플 균일성, crater-depth scale, peak/LOD 및 시료 간 변동으로 u_meas를 산정한다. 예측 측 입력 및 계수 불확도 u_pred를 별도 추정한다. 독립이면 u_Δ²=u_pred²+u_meas², 공통 CRM이면 covariance 반영.
3. 측정결과를 열기 전 T_D,T_R,T_σ,T_m,T_log,T_tail 및 허용 위험, coverage factor를 기록하고 해시를 만든다. 기기 사양을 제품 허용오차로 복사하지 않는다.
4. 예시로 제품 목적상 T_D=5%, T_R=5 nm, T_σ=5 nm, T_log=0.20 dex를 임시 가정할 수 있으나 이는 **사용자 승인 없는 단순 예시**이며 어떤 표준/벤더의 요구도 아니다. 특히 얕은 As에서 5 nm가 용도에 충분한지 확인되지 않았으므로 이 값을 합격용으로 사용하지 않는다. 실제 프로젝트의 허용오차와 깊이 계측 불확도 **not found**.
5. 허용오차가 측정 불확도에 비해 작으면 시험 방법 개선/더 많은 반복/별도 목적 정의가 필요하다. 판정 불능을 PASS로 승격하지 않는다.

자체 보수 판정 예시(양측 절대오차 e, 공차 T, 확장불확도 U_Δ는 같은 단위):
$$
\mathrm{PASS}:\ |e|+U_\Delta\le T;\quad
\mathrm{FAIL}:\ |e|-U_\Delta>T;\quad
\mathrm{INDETERMINATE}:\ \mathrm{otherwise}.
$$

위 식은 guard band 예시이지 ILAC의 모든 상황에 강제되는 유일한 규칙이 아니다. U_Δ=k u_Δ, k 및 커버리지 확률은 사전 선택. 집계 지표·다중 위치 판정은 적절한 공분산/재표본/반복시험을 사용한다. 예를 들어 NMIJ 2.36% 확장불확도는 면밀도의 값이고 R_p의 nm 오차에 적용할 수 없다. 근거 https://ilac.org/latest_ilac_news/revised-ilac-g8-published/; https://ilac.org/publications-and-resources/ilac-guidance-series/; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf.

## 7. 학술 모델과 현장 운용의 차이: 이번 관점에서 변경할 구현안

[제안] 실시간 이산시간 실행기는 아래 세 가지 층을 분리한다.

| 층 | 상태/입력 | 검증과 실패 처리 |
|---|---|---|
| ImplantEquipment | beam actual/command, I/eA 또는 pA, energy, z, scan, pressure, cup position, compensation, alarms, wafer temperature | 전하량·각도·에너지 계측 및 장비 열/전류 제약; 장비 지원 범위 밖 거절 |
| ImplantMaterial | D_nom/rec/imp/ret, bin별 원자수, wafer region, layer geometry, damage, kernel provenance, valid window | 원자 보존 및 독립 농도/깊이 비교; 계수 미확인 시 provisional |
| ImplantMetrology | SIMS signal/reference/RSF/depth calibration, matrix, resolution, repeatability, sample mapping, measurement time | 측정 모델 유효성 검사; 인증값/참고값/계산값 분리; sheet resistance 별도 후공정 |

근거 https://www.iso.org/standard/41628.html; https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure. 상태 저장/복원에서 current integral, pass index, 물질 원자 장부, 커널 버전, 측정기 교정 ID, 좌표 기준을 저장한다. 단일 단계가 실제 2초라도 전체 공장 시뮬레이터의 한 tick을 강제로 그만큼 세분할 필요는 없다. 단, 틱 내 beam on/off, 에너지/scan 변경 이벤트 경계에서는 적분을 분할한다. 실제 장비의 로그 집계 간격과 엔진의 적절한 substep의 실측 요구 **not found**.

계수 라이브러리의 권장 레코드(자체 설계):

| 필드 | 의미 |
|---|---|
| source_url, document_year, source_location | 원문 출처 및 표/그림 위치 |
| value_kind | nominal / independently_measured / SIMS_fitted / vendor_simulated / interpolated / extrapolated |
| species, isotope, z, energy_keV, angle_reference | 입사 이온과 좌표 기준 |
| wafer_material, orientation, oxide_nm, damage_history, temperature, dose_window | 실험조건·운전 창 |
| Rp_nm, straggle_nm, Rm_nm, skew, tail_fraction, retention | 단위와 정의 명시, missing이면 null |
| measurement_method, CRM_ID, calibration_version, U, coverage, raw_data | 측정기와 데이터 계보 |
| domain, fallback, usage_approval | 학습 실측 범위, 외삽 범위, 허용 목적/검증 판정 분리 |

[제안] 구현 순서: 첫째 D_nom과 D_ret을 분리한 장부 및 charge-state 단위 테스트. 둘째 실제 조건이 확보된 단일 레시피에 대해 CDF bin 기반 Gaussian/실측 커널과 표준물질 교정. 셋째 장비의 PR 보상 on/off, 지도 및 열 상태를 별개 제어 신호로 표현. 넷째 결정 방향의 꼬리 시험과 외부 BCA 경로. 다섯째 독립 신규 lot으로 held-out qualification을 수행. 계수값은 공개 표 또는 독립 측정이 없으면 **not found**로 남기고 false precision을 만들지 않는다. 근거 https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://silvaco.com/ko/simulation-standard-ko/investigating-two-dimensional-implantation-effects-using-the-bca-model/; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/.

## 8. 조사 한계 및 판정

- 일반 보고서는 GitHub에서 직접 읽고 기존의 NIST SRM/학술 원문에 대한 장문의 재조사를 제외했다. ISO/TR 16268, ISO 17560/14237/12406, SEMI MF374/MF1529, NMIJ CRM, Axcelis 및 Silvaco/Nova/Eaton 실무 자료를 새 중심 자료로 선정했다.
- 공개 원문: Axcelis 저자 PDF의 Fig.1–3은 PDF 스크린샷과 원문을 대조했다. Eaton, Silvaco, Nova, NMIJ, Lee 및 ISO/TR 공개 샘플의 PDF 화면 확인 요청은 일부 cache miss 등으로 실패했다. 해당 자료의 수치는 웹에서 추출된 본문, 표와 캡션을 근거로 했고 픽셀 판독이 필요한 NMIJ 곡선 값은 만들지 않았다. Applied 공식 페이지는 직접 열기 403으로 검색 색인까지만 확인했다. 유료 표준 정식 전문, 상용 TCAD 계수 전체 원표와 라이선스, 고객별 FAT/SAT 승인서, 장비 raw logs는 **not found**.
- 벤더 시험/특허는 장비의 실제 접근법을 보여주는 사례이지 다른 fab의 독립 재현 성적은 아니다. 장비 범위, 모델 검증 범위, 계측 범위, 제품 공차의 네 구분을 유지한다.
- 신규 웨이퍼 실험, 외부 solver 실행, 독립 실측 정확도 검증은 수행하지 않았다. H-P1은 공개 결과를 이미 열람한 후향적 예시이며 H-P2는 미실행 전향적 계획이다. 최종 합격 공차·실제 장비·운전 레시피는 사용자가 승인하지 않았으므로 설계 가정이다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| ID | 변경 권고 | 근거 URL |
|---|---|---|
| P01 | D_nom, D_rec, D_imp, D_ret 장부를 별도 상태로 등록 | https://www.iso.org/standard/41628.html; https://cdn.standards.iteh.ai/samples/41628/61ca8a01057b459e8f4262e652e73119/ISO-TR-16268-2009.pdf |
| P02 | 전기전류/입자전류 및 z, 실제 입사 에너지와 장비의 scan 기준을 분리 | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041; https://physics.nist.gov/cuu/Constants/Value/e.html |
| P03 | PR outgassing/중성화·scan-pass·보상 상태와 선량 shift/균일도 검증을 추가 | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf; https://patents.google.com/patent/US20070278427A1/en |
| P04 | 전력과 냉각/scan 제약을 레시피 허용 범위에 연결 | https://www.axcelis.com/wp-content/uploads/2024/04/Introducing_the_PurionH200_Single_Wafer_High_Current_Implanter.pdf |
| P05 | Gaussian을 한정하고 실측 SVDP/실측 CDF/결정 BCA 전환, 실험 범위·외삽 구별 | https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://silvaco.com/ko/simulation-standard-ko/investigating-two-dimensional-implantation-effects-using-the-bca-model/ |
| P06 | R_p뿐 아니라 σ·R_m·비대칭·꼬리를 비교하고 각도 hold-out 유지 | https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 |
| P07 | 얕은 As의 독립 잔류량 기준 NMIJ 5603-a를 교정 후보로 추가 | https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf |
| P08 | 농도 RSF, crater-depth, 표면 transient 및 깊이응답 범위를 독립 교정 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/06/51/65114.html?browse=ics; https://www.iso.org/standard/44882.html; https://www.iso.org/standard/51418.html; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/01/80189.html; https://www.iso.org/standard/34162.html |
| P09 | 인라인 SIMS wafer map과 lab SIMS 비교를 제어/관측 별도 시험으로 | https://www.novami.com/wp-content/uploads/2023/05/whitepaper-ion-implantation-applications-for-in-line-sims-metrology.pdf; https://www.novami.com/publications/ion-implantation-applications-for-in-line-sims-metrology/ |
| P10 | SEMI 면저항을 전기적 상태용 별도 관측값으로 연결 | https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure; https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure; https://www.sasj.jp/JSA/CONTENTS/vol.14_4/Vol.14%20No.4/Vol.14%20No.4%20420-423.pdf |
| P11 | 전체 시료/조건 hold-out 및 제품 공차·불확도·decision rule 사전 동결 | https://www.iso.org/standard/17025; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2023-00548%2F1041 |
| P12 | 자료 부족 시 not found 및 provisional/out-of-domain 표시, 독립 검증 없이는 정확도 합격 금지 | https://hawk.cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf; https://unit.aist.go.jp/nmij/english/refmate/crm/cert/5603a_en.pdf; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
