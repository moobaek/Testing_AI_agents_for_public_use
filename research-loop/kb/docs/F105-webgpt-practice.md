---
id: F105-webgpt-practice
question_id: F105
domain: factory-sim
source: webgpt-practice
title: 관리값 권고의 비용과 공정 편차
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 최적값 단계에서 에너지·비용과 대안을 함께 평가
---
# F105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F105 연구 보고서 — 생산라인의 조절 가능한 공정 목표값 선택: 현장의 실행 계약, 표준 인터페이스, 에너지 계측과 실증

조사일: 2026-11-29. 일반 채팅에서 웹 검색 및 원문·공식 카탈로그·벤더 문서·데이터 저장소를 확인했다. Deep Research는 사용하지 않았다.

## 0. 범위와 결론

선행 총괄 보고서(직접 GitHub로 읽음): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F105/webgpt.md (읽은 blob SHA: c3966d0697040e4b281e18e58b1aaf0bb46d94aa). 해당 보고서의 DOE, EWMA/R2R, 경제적 MPC, 공정능력, 최적화 알고리즘의 이론 비교를 반복하지 않고, 이번에는 실제 장비에 무엇을 내려보낼 수 있는지, 누가 승인하는지, 어떤 계량 경계로 경제성을 입증하는지, 실제 생산에서 예측 효과가 재현되는지를 조사한다.

**핵심 권고: AMS의 최적값 기능을 단순한 목표값 추천기가 아니라 '승인된 레시피 변경 후보 → 실행 가능성 검사 → 품질 위험 검사 → 에너지/양품 비교 → 승인 및 적용 → 지연 결과 확인 → 유지·복귀'를 연결하는 실행 계약으로 설계한다.**

근거의 종류를 혼동하지 않는다.

| 근거 종류 | 이번 조사에서 확인한 내용 | 의미 |
|---|---|---|
| 표준의 공식 적용 범위 | SEMI E133의 공정제어 인터페이스, E40의 처리 작업, E167/E175의 절전 모드 통신 | 구현 인터페이스 및 상태 분리의 근거. 최적 레시피 값과 효과의 보증은 아님. https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; https://store-us.semi.org/products/e04000-semi-e40-specification-for-processing-management ; https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm ; https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc |
| 계측 및 검증 지침 | ISO 50015, ISO 22400-2, JCGM 106 | 에너지와 품질의 계측·판정 경계를 정하는 근거. 현장별 허용위험 수치는 별도 승인. https://www.iso.org/standard/60043.html ; https://www.iso.org/standard/54497.html ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| 실제 제품의 지원 기능 | ASML 계측 피드백, Critical Manufacturing MES, MathWorks MPC Toolbox, Edwards 펌프/저감장치 절전 | 기능이 존재한다는 증거이지 공통적인 효과 크기나 독립 시험 결과는 아님. https://www.asml.com/en/technology/lithography-principles/measuring-accuracy ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf ; https://www.mathworks.com/help/mpc/ug/specifying-constraints.html ; https://www.edwardsvacuum.com/en-us/semiconductor/knowledge/innovation-hub/fab-mitigates-carbon-footprint-with-new-energy-efficiency-initiatives |
| 현장 실험·사례 | 사출 공정의 실제 목표값 변경, 사이클 단축, 그러나 실생산 에너지 절감은 확인되지 않음 | 예측 최적값과 실제 실적을 별도로 판정해야 한다는 직접 사례. Roy, Krug, Hutschenreuther(2026), AI 7(2), 49. https://doi.org/10.3390/ai7020049 |
| 공개 원자료 | Chemnitz 플라즈마 식각, 산업 사출 생산, CNC 에너지 계측 데이터 | 각각 부분 검증 가능. 독립 데이터끼리 임의 결합하여 전체 공장 실측으로 주장하지 않음. https://zenodo.org/records/17122442 ; https://data.mendeley.com/datasets/gtnb4j7bfx/1 ; https://data.mendeley.com/datasets/gtvvwmz7r7/1 |

**not found:** 제품·설비·레시피별로 승인된 실제 허용 설정값, 변경 전후 동일한 조건의 12단계 전체 에너지, 최종 양품 수, 규격 이탈 수, 계측 도착시각, 미변경 대조군을 동시에 담은 완전 공개 반도체 생산자료. 특정 제조사의 양품당 에너지 개선율과 AMS에서의 기대 개선율도 not found. 유료 표준은 공개 카탈로그의 범위만 확인했고 전체 조항의 검증이나 준수 인증을 주장하지 않는다.

### 0.1 우리 상황과 적용 범위

사용자가 제공한 내부 자료(공개 실측 논문이 아님): 62개 고정 시점, 81개 채점 가능 사건, 검출 59/65 → 설비 정답 14/71(복수 허용 42/71) → 원인 정답 8/71 → 레버 연결 7/71 → 실제 해결 0/81. 직접 정답 설비 정비 5/5, 최상위 의심 설비 정답 16/92, 정밀 what-if 약 79초/회, 의사결정 예산 120초. 소모품의 추가 조치 불가, 단기 사건의 자연 종료도 알려져 있다. 내부 자료 출처: 사용자 F105 질문과 프로젝트 01-FACTORY-SIM-BRIEF.md(외부 공개 URL not found); 총괄 보고서 URL은 위와 같다. 분모가 다른 퍼널을 하나의 사건 집합으로 간주해 곱하지 않는다.

본 보고서는 **조절 가능한 공정 목표**에 한정한다. 이미 승인된 정비, 교체, 작업 중지 및 환경 사고 대응은 별도 행동군이다. 품질 규격과 안전 인터록은 AMS가 임의 변경하지 않는다는 전제를 둔다. 현장별 승인 권한, 경제성 한계 및 실제 장비 레시피는 사용자 미제공이므로 not found. 이하 계약 필드와 판정식은 출처의 취지를 바탕으로 작성한 설계 제안이며, 표준이 해당 필드를 그대로 강제한다고 주장하지 않는다.

## A. 실제 공장에서는 무엇을 조절하며 무엇을 관측하는가

### A1. MES/APC/장비 제어의 분업

SEMI E133-0524는 공정제어 시스템의 인터페이스와 기능 그룹을 다룬다. 공식 카탈로그에는 run-to-run, 고장 검출·분류·예측, SPC 등의 공정제어 기능과 관련 인터페이스·적합성 시험이 제시된다. 이는 모델 하나의 정답을 표준화하는 것과 다르다. 출처: SEMI, E133-0524, Specification for Automated Process Control Systems Interface, https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface .

SEMI E40-0226은 개별 처리 작업(process job)과 소재 처리, 레시피 실행을 다루고 제한적인 레시피 변수 조절에 의한 feedforward/feedback도 범위에 둔다. GEM300의 개별 표준은 공정 작업(E40), 캐리어(E87), 기판 추적(E90), 제어 작업(E94)을 구분한다. 출처: SEMI E40, https://store-us.semi.org/products/e04000-semi-e40-specification-for-processing-management ; SEMI(2022), Introduction to SEMI Communication Standards, https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards .

실제 MES 벤더의 문서도 이 분업을 보여 준다. Critical Manufacturing의 반도체 MES 백서는 CMP의 전후 막두께 계측을 이용한 연마 시간 조절, lot/wafer 수준의 공정 문맥과 레시피 관리, 샘플링 및 장비 적격성 관리 등의 적용 예를 설명한다. 이는 공급사 제품 설명이고 무작위 대조시험은 아니다. 출처: João Cortez, Advanced MES Capabilities for Semiconductor, 발행연도 not found(공개 파일 경로 2024/09), Critical Manufacturing, https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf .

| 현장 계층 | AMS에 필요한 대응(제안) | 실행 책임 및 기록 |
|---|---|---|
| MES/생산관리 | 소재 ID, 제품·공정·챔버·레시피 버전 및 적격성 | 허용된 조합과 작업 순서, 승인 및 제품 추적 |
| APC | 측정 결과와 입력 설정의 관계 및 레시피 조정 | 후보·예측·적용값·사용한 이전 계측의 기록 |
| 설비 제어 | 로컬 제어기, 물리 인터록, 실제 적용된 조절값 | 요청값/실제값/응답/알람을 분리 |
| 검사·품질 | 제품 규격, 실제 시험값, 합격·불합격·보류 | 목표값과 독립된 판정 및 추적 |
| 에너지 관리 | 설비와 유틸리티 계량 경계, 생산량·환경 조건 | 에너지 기준선, 실제 소비량, 배분 방법 |

위 계층도는 본 보고서의 설계이고 표준의 원문 도식이 아니다. 참고: SEMI 정보·제어 표준 목록(예: E116 성능 추적, E125 자기 기술, E126 품질 파라미터, E134 데이터 수집, E157 모듈 공정 추적), https://www.semi.org/en/products-services/standards/information_and_control ; ISO 22400-2, https://www.iso.org/standard/54497.html .

### A2. 결정 단위와 정보의 시간적 경계

한 결정 k를 다음과 같이 정의한다(AMS 제안).

$$D_k=(t_k,\mathrm{tool},\mathrm{chamber},\mathrm{product},\mathrm{recipe\_rev},\mathrm{run\_id},u_k^0,\mathcal U_k).$$

$t_k$: 결정시각(s 또는 timestamp); $u_k^0$: 현재 승인된 레시피 입력 벡터(성분별 물리 단위); $\mathcal U_k$: 현 시점 승인·실행 가능한 후보 집합. 대상은 wafer/lot/batch/패키지의 공정 실행이다. 검사 결과는 소재 단위, 센서는 시간 샘플, 에너지는 계량 시간구간에 귀속되며 이들을 구별한다.

$$\mathcal I_k=\{z_k,\text{approved versions},u_{<k}^{applied},s(t\le t_k),\,(i,y_i):t^{available}_i\le t_k\}.$$

$z_k$는 당시 알고 있는 제품·설비·운전상태·원재료 문맥, $s(t)$는 센서 값, $y_i$는 소재 i의 결과, $t^{available}_i$는 그 결과가 실제로 시스템에 도착한 시간이다. 실제 가해진 입력 $u^{applied}$과 요청 입력을 다르게 기록한다. 계측이 끝난 시각과 결과가 사용 가능해진 시각도 분리한다. 장비·제어 계층 간 추적의 근거: SEMI E40/E90, https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards ; E133, https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface .

행동은 {유지, 승인된 설정 변경, 승인 요청/보류, 별도 행동군으로 이관}이다. 숨겨진 고장 원인·실제 잔여 수명·미래 계측·미래 사건 종료는 추천에 사용하지 않는다. 측정값이 없다고 추정치를 품질 합격으로 승격시키지 않는다. 이는 AMS 검증 계약이다.

실행 기록의 최소 스키마 제안:

| 필드군 | 최소 필드 | 빠졌을 때의 실패 |
|---|---|---|
| 식별 | decision_id, run_id, material_id, tool_id, chamber_id, product_id | 다른 소재/챔버 결과로 모델을 갱신 |
| 시간 | decision_time, requested_apply_time, actual_apply_time, metrology_time, available_time, energy_interval | 미래 결과 사용, 지연 오판 |
| 설정 | recipe_rev, current_value, proposed_value, applied_value, unit, resolution, approved_bounds_rev | 실행 불가 후보 또는 다른 단위의 혼동 |
| 제약 | spec_rev, safety/interlock, tool_qualification, permitted_change_state, slew, conflict | 품질 규격 변경을 개선으로 오인 |
| 결과 | required_tests, observed_values, disposition, rework, scrap, pending, final_quality_time | 불량·대기품 은폐 |
| 에너지 | meter_id, calibration_rev, scope_rev, kWh, utility flow/pressure/temp, allocation_rule | 장비와 유틸리티 중복 합산 |
| 책임 | recommendation_rev, model_rev, uncertainty, approval, fallback, operator_override, reason | 재현·감사 불가능 |

필드 설계는 SEMI E133/E40, 정보제어 표준, ISO 50015의 계측·검증 범위에서 도출한 제안이다. https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; https://store-us.semi.org/products/e04000-semi-e40-specification-for-processing-management ; https://www.semi.org/en/products-services/standards/information_and_control ; https://www.iso.org/standard/60043.html .

### A3. 반도체 12단계 적용: 실무에서 반드시 확인할 승인 경계

아래 표는 우리 공정에 대한 레버 등록 계획이지 실제 장비의 검증된 recipe 목록이 아니다. 실제 min/max, 계수, 승인 수치, 전기검사 합격규격은 모두 not found.

| 단계 | 등록 후보와 검증 자료의 종류(설계 제안) | 근거 또는 한계 |
|---|---|---|
| 세정 | 린스/유량·시간 조정; 물질·웨이퍼 및 청정도 검사; UPW 경계 | 해당 설비의 동시 실측 not found. SEMI E40/E133의 처리·제어 구분 적용 |
| 레지스트 도포 | 회전·분사·온도 레시피의 조절 권한과 막두께 결과 연결 | 승인된 범위 not found |
| DUV 노광 | 초점·오버레이 제어와 계측 결과 연결; 스캐너가 실제 허용하는 입력만 | ASML YieldStar의 계측 피드백 기능 https://www.asml.com/en/technology/lithography-principles/measuring-accuracy |
| 현상 | 온도·시간 변경과 잔류막/CD 결과; 전후 공정 문맥 | 범위 및 양품당 에너지 not found |
| 플라즈마 식각 | RF, 가스, 시간과 챔버 conditioning, OES/전후 두께 | 공개 식각 자료 https://zenodo.org/records/17122442 ; 허용값 직접 전이 금지 |
| 식각 후 계측 | 결과 도착시간·계측 누락·샘플링 변경을 독립 기록 | ASML 계측 사례 및 SEMI E133. 검사를 생략해 불량률 개선 금지 |
| 다이싱 | 이송·회전 설정 및 치핑/크랙; 장비·소재 조합 적격성 | 실측 설정-에너지-불량 자료 not found |
| 다이 접착 | 온도·압력·시간과 접착층 및 후속 검사 | 해당 장비별 승인 자료 not found |
| 와이어 본딩 | 하중·초음파·시간과 pull/shear 및 실제 제품 검사 | 해당 제품별 승인 자료 not found |
| 몰딩 | 압력·온도·시간·재료별 조건; 실제 패키지 검사 | 일반 사출 사례는 방법만 참고, 반도체 몰딩 설정 수치 전이 금지. https://doi.org/10.3390/ai7020049 |
| 최종 전기 검사 | 승인된 검사 순서·부하 등만; 합불 규격 자체는 고정 | 실제 DUT별 테스트 제한과 에너지 not found |
| 마크·포장 | 속도·위치 및 승인된 검수; 최종 양품 귀속 | 설정-결과 검증 자료 not found |

공통 인터페이스 근거: https://store-us.semi.org/products/e04000-semi-e40-specification-for-processing-management ; https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface . 정확한 장비 매뉴얼, 제품 도면, 안전 사양, 변경 관리 규칙은 추후 별도 확보가 필요하다.

## B. 허용대역·에너지·지연을 현장에서는 어떻게 처리하는가

### B1. 허용 입력, 출력 목표 대역, 출하 판정을 서로 다르게 다룬다

JCGM 106:2012는 측정불확도와 적합성 평가에서 허용구간(tolerance interval), 수락구간(acceptance interval), 의사결정 규칙과 위험을 구별한다. 공정제어의 목표 대역과 품질 측정의 수락구간까지 하나로 합치는 것은 이 구별을 훼손한다. 출처: Joint Committee for Guides in Metrology, JCGM 106:2012, Evaluation of measurement data — The role of measurement uncertainty in conformity assessment, BIPM, https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

| 구분 | 제안 기호 | 단위 및 책임 |
|---|---|---|
| 장비 승인 입력 | $u\in\mathcal U$ | W, Pa, °C, s 등; 설비/공정 승인, 인터록 |
| 출력 목표 대역 | $r^-\le y^{pred}\le r^+$ | 출력 단위; 조절용 내부 목표 |
| 제품 규격 | $L\le Y\le U$ | 실제 특성 $Y$의 허용구간; 품질 승인 |
| 검사 수락구간 | $L+g_L\le y^{meas}\le U-g_U$ | 측정불확도·판정 규칙에 근거; 출하 판정 |
| 최적화의 완화 변수 | $\epsilon\ge0$ | 모델 예측 제약의 무차원 완화량; 품질 규격 완화와 무관 |

예를 들어 표준불확도 $s_m$인 편향 보정된 정규 측정모델을 가정한 단일 상한의 설명용 가드밴드는

$$g_U=\Phi^{-1}(1-\alpha)s_m,\quad y^{meas}\le U-g_U.$$

$\Phi$는 표준정규 CDF, $\alpha$는 예시의 단측 위험 수준, $s_m$ 및 $g_U$는 특성의 단위. 가정한 조건부 정규 불확도 분포에서 상한 초과확률을 제한하는 예시이며 실제 공정의 무조건 소비자 위험이나 복수 특성의 동시 위험 보증은 아니다. 일반적으로 측정에 따른 적합성 확률은

$$p_c=\int_L^U f_{Y\mid y^{meas}}(v)\,dv.$$

$f$의 단위는 특성 단위의 역수. 제품·분포·교정·불확도 정보가 없으면 계산 불가다. 2σ나 특정 Cpk를 모든 제품의 승인 경계로 삼을 근거는 not found. 근거: JCGM 106 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . ISO 22514-2:2026은 시간 의존적 공정 모델의 공정능력/성능, ISO 22514-7:2026은 측정공정 능력의 범위를 제공한다. 공식 공개 카탈로그만 확인했으며 특정 한계값의 규범적 적용은 확인하지 않았다. https://www.iso.org/standard/88883.html ; https://www.iso.org/standard/89276.html .

### B2. 벤더의 제약 처리: 모델의 소프트 제약과 품질의 하드 게이트

MathWorks MPC Toolbox 문서는 입력·출력·입력 변화율 및 제약 위반에 대한 항을 갖는 최적화 문제를 명시한다. 변수별 engineering scale을 적용하며, 출력 제약 완화를 통해 수치적 실현 불가능성을 다룬다. 공식 문서: https://www.mathworks.com/help/mpc/ug/optimization-problem.html ; https://www.mathworks.com/help/mpc/ug/specifying-constraints.html .

공급사 구조를 단순화한 식(기호 및 색인은 AMS용으로 재표기):

$$J=J_y+J_u+J_{\Delta u}+J_\epsilon,$$
$$J_\epsilon=\rho_\epsilon\epsilon^2,\quad \epsilon\ge0,$$
$$\frac{L_j}{s_j}-V^-_j\epsilon\le\frac{\hat y_j}{s_j}\le\frac{U_j}{s_j}+V^+_j\epsilon.$$

$L_j,U_j$는 해당 모델에서 다루는 제약 경계(출력 단위), $s_j>0$은 engineering scale(출력 단위), $V^\pm_j$는 제약 완화의 상대 크기를 나타내는 무차원 계수, $\rho_\epsilon$은 페널티 가중치, $\epsilon$은 무차원이다. $V=0$은 해당 제약에 완화를 허용하지 않는 설정이다. $J_y,J_u,J_{\Delta u}$는 각각 출력 추종, 입력 목표, 입력 변화 비용. MathWorks는 모델 출력의 하드 제약을 무리하게 지정할 때 solver infeasibility가 발생할 수 있고, 입력 한계·입력 변화율이 충돌할 수 있음을 설명한다. 5샘플의 지연 예에서는 현재 조작으로 초기 예측 출력 제약을 즉시 만족시킬 수 없는 문제를 제시한다. 출처: https://www.mathworks.com/help/mpc/ug/specifying-constraints.html .

**실무 적용 차이:** 공장 출하 규격을 solver의 slack 변수로 완화해서는 안 된다. 최적화에는 소프트 목표 대역을 허용해도, 승인된 입력·안전·실측 품질의 판정은 solver 외부에서 고정한다. 예측 품질에 위험 초과가 있거나 solver가 실패하면 추천을 보류하고 현재 승인 정책 또는 승인된 복귀 절차를 사용한다. fallback의 안전성이 검증되지 않았다면 유지 자체도 자동 승인하지 않는다. 이는 위 벤더 문서와 JCGM의 품질 판정 구별에 기초한 AMS 설계 제안이다. https://www.mathworks.com/help/mpc/ug/optimization-problem.html ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

에너지·변경량·불필요한 목표 추종을 함께 다루는 첫 후보 식(제안):

$$\min_{u\in\mathcal U_k}\left[
\frac{\hat E(u)}{\hat N_{\rm good}(u)}
+\lambda_{\Delta}\sum_m\frac{|u_m-u^0_m|}{s_{u,m}}
\right]$$

단 $\hat N_{\rm good}>0$, 위험과 생산성 게이트 통과, 입력의 이산 설정 간격과 적용 상태를 만족해야 한다. $E$는 kWh, $N_{\rm good}$은 양품 개수, $s_{u,m}$은 각 입력의 단위, $\lambda_\Delta$는 kWh/양품에 상당하는 변경 페널티. 페널티 수치는 not found. 경제성이 대역 내 동일하지 않다는 실측 자료가 없으면 에너지 예측 모형의 도입부터 검증한다. 이 식은 표준의 정식 목적함수가 아니라 구현 제안이다. 계량 근거: ISO 50015 https://www.iso.org/standard/60043.html ; MPC 입력 변화 항: https://www.mathworks.com/help/mpc/ug/optimization-problem.html .

### B3. 지연 피드백의 실제 운영

ASML 공식 기술 문서는 노광의 정확도를 계측하고, 계측을 통해 스캐너 제어를 조절하는 시스템(YieldStar 등)을 설명한다. 노광과 계측이 연결되더라도 계측 시점·적용 시점은 구분해야 한다. ASML/KLA-Tencor의 2001년 발표는 계측 데이터 인터페이스 공동 개발과 생산 적용 시험을 설명한다. 공급사 발표이며 OOS·양품당 kWh의 독립적인 비교값은 not found. https://www.asml.com/en/technology/lithography-principles/measuring-accuracy ; https://www.asml.com/news/press-releases/2001/kla-tencor-and-asml-jointly-develop-metrology-data-interfaces .

현장 적용의 직접 사례: Bode, Ko, Edgar(2002), IFAC Proceedings Volumes 35(1), 393–398; 확장 논문(2004), Control Engineering Practice 12(7), 893–900, Run-to-run control and performance monitoring of overlay in semiconductor manufacturing. AMD Fab 25의 overlay 제어에서 8개 입력/출력의 선형 모델 기반 제어와 기존 EWMA 비교를 다룬다. 초록의 개선 방향은 분산 감소이나 이 조사에서 검증 가능한 정확한 분산 감소율, 에너지/양품, 전체 폐기율은 not found. 원문 전문 접근 제한. https://doi.org/10.3182/20020721-6-ES-1901.01619 ; https://doi.org/10.1016/S0967-0661(03)00154-0 .

예를 들어 같은 좌표계에서 두 패턴 위치 벡터의 차이를 overlay $\mathbf o=\mathbf p_1-\mathbf p_2$로 정의할 수 있다(각 성분 nm, 좌표 및 측정 기준은 사전 고정). 중요한 것은 현 시점 센서 변동이 아니라 실제 적용된 이전 보정과 소재별 결과를 연결하는 것이다. 위 ASML 및 Bode 사례의 적용 방향을 표현한 단순 정의다.

Siemens의 Calibre Fab Insights 관련 기술자료는 high-mix 제조의 ML 기반 virtual metrology 및 CVD 제어 사례를 다룬다. 보고된 모의실험 결과를 현장 계측 결과로 바꿔 읽지 않는다. 가상계측은 피드백 지연을 줄이는 후보이지 고객 합격검사를 대체했다는 증거가 아니다. https://resources.sw.siemens.com/ko-KR/technical-paper-improve-process-control-for-high-mix-manufacturing-with-ml-based-virtual/ .

AMS의 시간 계약:

$$\ell_i=t_i^{available}-t_i^{apply},\qquad
a_i(k)=t_k-t_i^{available}.$$

$\ell_i$는 적용 후 결과 사용 가능까지의 지연(s), $a_i(k)$는 현재의 계측 나이(s). 사건의 결과를 관측한 시점과 사용 가능한 시점을 구별한다. 오래된 계측의 폐기 기준, 처리 순서, 재학습 조건을 장비/제품별 등록한다. 기한 이후 도착한 결과는 평가에는 쓸 수 있으나 과거 추천을 재작성하지 않는다. 지연의 실제 p50/p95/p99, 허용 age, 특정 반도체 공정의 목표 변경 후 안정화 시간은 not found.

### B4. 에너지 관리에서는 가공 목표 외에 별도의 설비 상태도 다룬다

SEMI E167-1213은 호스트와 제조장비 간 절전 모드 통신을, E175-1116은 장비와 하위 시스템 간 절전 통신을 설명한다(공식 공개 카탈로그). 두 표준이 장비의 실제 공정 목표값을 낮추라고 요구하는 것은 아니다. https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm ; https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc .

SEMI Korea 2021년 웨비나 자료에서는 펌프 및 저감장치의 협조 절전과 복귀가 논의된다. 2022년 SEMI 표준 활동 자료의 챔버 수준 세분화는 당시 제안 활동으로 구별하며 채택된 규범으로 단정하지 않는다. https://www.semi.org/en/standards-watch-2021June/esec-webinar-in-korea ; https://downloads.semi.org/web/wstdsbal.nsf/b8865fa87d9e7b57882579fb005c3cd7/7ea6e03ddf2ac5868825882b0064dfab%21OpenDocument .

Edwards 공급사 사례에는 일부 장비에서 Green Mode 신호가 없는 문제와 진공/저감 계통의 에너지 효율 조치, 약 20% 절감이라는 사례 수치가 제시된다. 공장 전체 또는 모든 공정의 보편적 절약률이 아니다. 실제 양품 분모와 전 제품 규격 이탈률 not found. https://www.edwardsvacuum.com/en-us/semiconductor/knowledge/innovation-hub/fab-mitigates-carbon-footprint-with-new-energy-efficiency-initiatives .

별도의 절전 후보 계약(본 보고서 유도):

$$S(T)=(P_{\rm idle}-P_{\rm sleep})T-E_{\rm extra},$$
$$T_{\rm break}=\frac{E_{\rm extra}}{P_{\rm idle}-P_{\rm sleep}}\quad(P_{\rm idle}>P_{\rm sleep}).$$

$P$: 해당 경계에서의 평균 kW, $T$: 절전으로 전환해 머물 수 있는 유효 시간(h), $E_{\rm extra}$: 전환·복귀 및 필요한 추가 준비에서 발생하는 순추가 kWh(동일 기준 대비, 중복 제거). $S$: 순절감 kWh. 위 식은 일정한 평균 전력 및 전환 비용을 가정한 에너지 장부 항등식이며 실제 동적 설비의 보편 모델이 아니다. 복귀 시간, 장비 준비상태, 잔류 가스·안전, 대기 소재의 납기와 생산성도 별도 게이트다. $T_{\rm break}$ 수치, 장비별 wake time, 추가 에너지의 공개 검증값 not found. 근거 범위: SEMI E167/E175 위 URL; ISO 50015 https://www.iso.org/standard/60043.html .

즉, 절전 모드, 정상 레시피 입력 변경, 유지보수 행동을 다른 행동군으로 등록한다. 동일 장비의 저전력 상태라고 해서 처리 도중 RF 전력 또는 품질 목표를 마음대로 낮출 수 있다는 뜻은 아니다.

### B5. 실무 계량 경계: 설비 전력과 공장 유틸리티

ISO 22400-2:2014 및 에너지 관리 관련 개정(Amd 1:2017)은 제조운영 관리 KPI의 정의 및 작업 단위와 관련된 공식 참조다. ISO 50015:2014는 조직의 에너지 성과 측정·검증 원칙을 제공한다. 공개 카탈로그에서 범위를 확인했으며 수식은 아래의 AMS 계량 장부로 정의한다. https://www.iso.org/standard/54497.html ; https://www.iso.org/standard/60043.html .

플라스틱 제조업의 EUROMAP은 60.1(기계 관련 에너지 효율), 60.2(제품 관련 에너지 소비), EUROMAP 77(사출기와 MES 데이터 교환)을 구분한다. EUROMAP 77은 OPC 40077/VDMA 40077의 대응 사양으로 연결된다. 특정 제품을 만들 때의 에너지와 기계 분류의 시험이 서로 다른 종류의 측정임을 보여 준다. 출처: EUROMAP 기술 권고 목록 https://www.euromap.org/en/technical-issues/technical-recommendations ; EUROMAP 77 https://euromap.org/en/euromap77/ ; OPC Foundation https://opcfoundation.org/markets-collaboration/plastics-and-rubber-machinery/ . EUROMAP의 플라스틱 장비 규격을 반도체에 그대로 적용한다는 뜻은 아니다.

$$E_{\rm boundary}=\sum_m \int_{t_0}^{t_1}P_m(t)\,dt+
\sum_b a_b E_{\rm utility,b}.$$

시간이 h일 때 $P$는 kW이고 적분 결과는 kWh; $a_b$는 공용 유틸리티의 사전 확정된 무차원 배분계수(해당 시설의 배분 합이 1이 되도록 별도 정의), $E_{\rm utility,b}$는 이미 다른 항에 포함되지 않은 전력 kWh. 전력계에 잡힌 펌프·냉각을 별도 환산해 다시 더하지 않는다. 에너지 경계에 UPW, 압축공기, 진공, 배기, 냉각, HVAC 중 어디까지 포함하는지 표시하고 환산 근거가 없다면 물량과 단위를 별도 보고한다. 전기 kWh와 연료 열량 kWh를 합산하려면 사이트/1차 에너지 등 지표 정의를 먼저 승인한다. 이는 ISO 50015의 M&V 취지를 반영한 계량 설계다. https://www.iso.org/standard/60043.html .

미국 DOE eGuide는 기준선 비교에서 생산량·운전 조건 같은 관련 변수를 고려하도록 안내한다. https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_8.html . 기준 정책 A의 모델 $\widehat E_A(z)$가 해당 조건 $z$에서의 소비량을 나타낼 때,

$$S_E=\widehat E_A(z_B)-E_B.$$

두 항 모두 동일 경계의 kWh이고, $z_B$는 후보 시행 기간 B의 실제 제품 구성·가동시간·환경 등이다. 이는 제안한 정규화 절감량이다. 외삽 조건에서는 기준선 예측의 타당성을 새로 확인해야 한다. 기준선 적합도와 계량 오차·불확도는 절감량보다 충분히 작아야 해석 가능하다. 해당 우리 공장의 기준선 계수와 검교정 정보: not found.

## C. 실무에서 실제 사용된 수치와 전이 한계

### C1. 산업 생산라인의 직접 설정 변경: 사출 성형 사례

Roy, Krug, Hutschenreuther(2026), AI 7(2), 49, https://doi.org/10.3390/ai7020049 ; 전체 공개 논문 https://www.mdpi.com/2673-2688/7/2/49 .

논문은 KHW의 사출 성형 생산라인에서 EUROMAP 77/OPC UA 기반 shot 단위 자료를 사용하고, 유지압과 유지시간 설정을 변경하는 사례다. 현장 전문가의 압력 프로파일 순서 및 시간 제약을 반영하고, 품질 이상 시 직전 수락된 설정으로 돌아가는 절차를 둔다. 아래 값은 논문 표 5의 특정 사례(압력 5개, 각 유지시간 5개)이며 우리 반도체 몰딩의 승인 설정값이 아니다.

| 설정 | 유지압 1–5 (bar) | 유지시간 1–5 (s) |
|---|---|---|
| 기존 | 65, 58, 55, 46, 43 | 1, 1, 1, 1, 6 |
| 후보 A | 81, 59, 57, 49, 46 | 0.31, 1.15, 0.08, 2.60, 4.18 |
| 후보 B | 81, 62, 59, 49, 40 | 0.31, 1.15, 0.08, 3.44, 4.99 |
| 후보 C | 76, 62, 59, 47, 39 | 1.82, 4.19, 0.08, 3.48, 4.99 |

출처: https://www.mdpi.com/2673-2688/7/2/49 .

| 논문의 보고값 | 분모 및 해석 |
|---|---|
| 5,545 shot(4,436 학습, 1,109 시험) | 모델 자료 분할. 시험 부분을 조기 종료에도 사용한 점 때문에 완전 독립 외부 홀드아웃으로 해석하지 않는다. |
| 약 95% | 생성한 해결안 중 예측상 품질 제약 충족 비율. 실측 최종 양품률 아님. |
| 2/200 | 실제 평가한 설정 조합 중 불량을 일으킨 조합 수. 생산된 불량 제품 수/전체 제품 수가 아님. |
| 56 s → 53.5 s | 기존 대비 후보 A 실제 사이클 시간. 약 4.46% 감소(본 보고서 산술). |
| 에너지 | 예측 개선이 실제 생산 시험에서는 확인되지 않았다고 저자 결론에 명시. 실측 kWh/양품 절감률은 not found. |

출처: Roy et al.(2026), https://doi.org/10.3390/ai7020049 . 에너지 단위의 표현과 모델 오차 수치가 논문의 표/본문 간 일관되지 않은 부분은 본 보고서에서 절약 계수로 변환하지 않았다. 압력·시간·검사 방식·재료가 반도체 패키지의 것과 다르고 데이터 접근도 생산자 승인에 종속된다. 원자료 접근은 KHW 승인에 따른 저자 요청 조건; 완전 공개 다운로드 not found.

사이클 시간만으로 에너지 절약을 단정할 수 없는 이유(산술 유도):

$$e_{\rm good}=\frac{\bar P\,t_{\rm cycle}/3600+E_{\rm other}}{n_{\rm good/cycle}}.$$

$\bar P$는 가공 평균 kW, $t_{\rm cycle}$은 s/cycle, $E_{\rm other}$는 해당 cycle 배분 kWh, $n_{\rm good/cycle}$은 실제 양품 수/cycle. 다른 조건이 모두 같다면 53.5/56=0.95536은 시간 비율이다. 평균 전력, 부대 에너지 또는 수율이 바뀌면 에너지/양품의 비율은 이 값과 다르다. 실제 논문에서 그 절감이 입증되지 않았다는 점을 반영한다. https://doi.org/10.3390/ai7020049 .

### C2. 공장 유틸리티 사례: 압축공기·건조/경화·클린룸

| 사례/출처 | 보고된 숫자 및 단위 | 전이 제한 |
|---|---|---|
| 미국 DOE, Improving Compressed Air System Performance: A Sourcebook for Industry | 약 100 psig 부근에서 정격 유량 조건, 압력 +2 psi마다 압축기 에너지 약 +1%. 비조절 수요 30–50% 가정의 추가 소비 약 +0.6–1%, 합계 약 +1.6–2%/2 psi. | 가이드의 조건부 경험칙. 실제 기계 성능곡선·운전제어·말단 필요 압력·누설·유량에 의존. 플라즈마 공정 압력이나 진공 시스템에 전용 금지. https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/compressed_air_sourcebook.pdf |
| DOE Better Buildings, Detroit Diesel의 에너지관리 사례 | 고압 증기 목표 95 psi(연중) → 여름 75, 겨울 90 psi; 연간 비용 절약 약 4,000달러 추정. | 실제 제품 OOS·양품수와 독립된 단일 조치 효과 not found. 공식 사례의 검색 공개 내용 확인, 상세 페이지 재접근 제한. https://betterbuildingssolutioncenter.energy.gov/showcase-projects/detroit-diesel-corporation-using-strategic-energy-management-sem-improve-energy |
| DOE Better Buildings, Thyssenkrupp Elevator 경화 오븐 | 열 투입률 5.2→4.2 MMBtu/h, 운전시간 20→17 h, 전년 동기 대비 6개월 가스 사용 35% 감소 보고. | 여러 조치가 포함된 사례. 제품을 따라가는 열전대의 경화 프로파일 확인을 설명하지만 불량 분모 not found. 세트포인트 단독 인과효과 아님. 공식 사례 검색 공개 내용 확인, 상세 페이지 재접근 제한. https://betterbuildingssolutioncenter.energy.gov/showcase-projects/thyssenkrupp-elevator-reducing-energy-use-curing-oven |
| Jung, Kim, Choi, Kim(2026), Energy Conversion and Management, article 121478, 반도체 클린룸 HVAC 겨울 실증 | 외기 최저 -17.5°C 조건, chiller COP 8.1→7.2, 펌프 전류 158→183 A, 전체 에너지 16.8% 감소, 배출 8.6% 감소 보고. | 공급 공기의 온·습도·압력 조건을 유지한 보일러 대체/열회수 계통 사례. 시스템 수준의 변경이지 가공 recipe의 단일 목표값 효과가 아님. 최종 반도체 양품수 및 OOS not found. 기관 초록 확인. https://doi.org/10.1016/j.enconman.2026.121478 ; https://pure.seoultech.ac.kr/en/publications/boiler-free-winter-operation-of-semiconductor-cleanroom-hvac-syst/ |
| Edwards, 반도체 fab 절전 사례 | 진공 및 저감 계통 에너지 약 20% 절감 사례 | 공급사 발표, 전후 생산분모·품질·계량 원자료 not found. https://www.edwardsvacuum.com/en-us/semiconductor/knowledge/innovation-hub/fab-mitigates-carbon-footprint-with-new-energy-efficiency-initiatives |

DOE 압축공기 수치의 단위를 주의한다. psig는 게이지 압력으로, 절대 압력 psia와 같지 않다. 제조 장비 요구 압력/유량, 제어 방식, 말단 압력 강하가 변하면 같은 경험칙을 보장할 수 없다. DOE 원문은 범용 에너지 개선 가이드이고 우리 장비의 안전 최소압력 표가 아니다. 출처: https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/compressed_air_sourcebook.pdf .

HVAC 사례는 구성요소 효율 저하와 전체 에너지 개선이 동시에 일어날 수 있음을 보여 주는 사례다. COP의 정의는 $Q_{\rm cooling}/W_{\rm input}$, 동일한 에너지 또는 동력 단위를 사용한 무차원 비율이다. 논문이 보고한 chiller COP 감소만을 이유로 전체 변경을 실패로 판정하는 것은 논문의 전체 에너지 결과와 맞지 않는다. 반대로 해당 전체 에너지 절감률을 제조제품 수율 절감률로 부를 수도 없다. https://doi.org/10.1016/j.enconman.2026.121478 .

### C3. 숫자의 실무 전이 판정표

| 확인 항목 | 전이 허용 판단(제안) | 이번 조사 결과 |
|---|---|---|
| 같은 장비·재료·제품·recipe | 동일 또는 별도 교정 확인 | 우리 12단계별 대응 관계 not found |
| 입출력 단위·압력 기준·샘플링·계량 경계 | 변환과 시간 동기 검증 | 공개 자료별 일부 확인; 전체 fab 대응 not found |
| 입력 설정 가능 범위 및 양자화 | 제조사/공정 승인 문서, 실제 적용값 확인 | 사례별 설정 예만 있음; 안전 범위 not found |
| 측정 지연 및 품질 판정 | 같은 검사항목·규격·검사 분모 | 일부 시험 결과, 전체 제품 판정 not found |
| 운전 조건 | 기준선 모델의 검증 영역 내 | 압축공기 경험칙, 겨울 HVAC, 특정 사출 제품 등 제한 |
| 에너지 절감 인과성 | 고정된 대조 조건 또는 신뢰할 수 있는 정규화, 변경 로그 | 일부 전후 보고. 동시 개선 조치·제품 구성 효과 분리 제한 |

관련 공식 근거: ISO 50015 https://www.iso.org/standard/60043.html ; DOE eGuide https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_8.html ; JCGM 106 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; MathWorks https://www.mathworks.com/help/mpc/ug/specifying-constraints.html ; 사출 실제 사례 https://doi.org/10.3390/ai7020049 .

## D. 공개 검증 자료: 실험, 공개 계측, 접근 조건

여기서는 선행 보고서가 이미 수록한 PHM, TCLab, CMP 및 식각 원저, 사출/가공 데이터 등을 반복하지 않고 다음 공개 자료를 추가한다.

### D1. 반도체 식각의 실제 공정 전후 계측 자료

Sayyed, Seifert, Zieger, Schwarzenberg, Deshmukh, Haase, Langer(2025), 공개 연구 데이터, Zenodo v1. 출처: https://zenodo.org/records/17122442 ; TU Chemnitz 기관 레코드 https://www.archiv.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040 .

기록 설명에는 산소 및 O₂/SF₆ 챔버 conditioning을 한 번·세 번·아홉 번 수행하는 조건, Si/SiO₂ 관련 식각 전후 계측, 공정 파라미터 및 광학방출분광(OES) 자료가 포함된다. conditioning 효과의 해석은 확정적인 것으로 제시하지 않는다.

| 공개 기록에 제시된 내용 | 값 및 단위 | AMS 검증用途 |
|---|---|---|
| 기계 파라미터 | 31개, 5 Hz | 다채널 시간 정렬·운전 조건 인식 |
| OES | 185–884 nm, 3,648 채널, 25 Hz | 대표 센서 선택 및 시간 창의 자료 |
| 전후 측정 | 9 및 89 측정 위치 | 소재/공정 단위 변화량과 공간 불균일 |
| 자료 규모 | OES 등 수 GB(약 7.9 GB 규모), 별도 공정/계측 파일 및 lot 상태 | 실험 단위별 추적 파이프라인 설계 |
| 이용 조건 | 데이터 레코드 CC BY 4.0 | 출처 표시 및 라이선스 조건 준수 |

출처: https://zenodo.org/records/17122442 ; https://www.archiv.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040 . Zenodo의 상세 레코드 재접근에서 요청 제한이 발생했으므로 기관 레코드와 공개 메타데이터에 근거한다. 이 채팅에서는 전체 GB급 파일을 내려받거나 각 CSV 열/측정값을 분석하지 않았다.

권고 검증: lot/날짜/conditioning 묶음 전체를 나눠 개발 및 미사용 사례를 설정한다. pre/post 두께 변화 $\Delta h=h_{\rm pre}-h_{\rm post}$ (nm, 원자료 단위 확인 후 통일)를 예측 대상으로 삼을 수 있다. 날짜와 conditioning, 챔버 상태가 동시에 변하는 경우 해당 효과를 인과적으로 분리했다고 주장하지 않는다. 에너지/양품 및 고객 합격규격과 최종 전기검사 결과는 not found. 따라서 품질 변화 예측 및 지연·문맥 추적의 검증에 제한한다.

### D2. 다른 산업의 실제 생산 및 에너지 자료

| 자료 | 관측 내용 및 변경 증거 | 접근/한계 |
|---|---|---|
| Moreno(2025), Mendeley Data v1, 산업 사출 성형 생산 자료 | 생산지시/날짜/설비/교대/제품, 설정 압력(bar)·온도(°C), shot/냉각 시간, 양품·불량 수 등 메타데이터 | CC BY 4.0. 관측자료이며 의도적으로 통제된 목표 변경 실험인지 not found. 계량 kWh not found. https://data.mendeley.com/datasets/gtnb4j7bfx/1 |
| Brillinger(2025), Mendeley Data v1, CNC 가공 에너지 자료 | NC 프로그램/형상 및 고주파 에너지 계측의 공개 기록 | CC BY 4.0. 제품별 실제 양품/OOS 분모 not found. 동일 생산물의 품질 데이터와 무관한 자료를 조인할 수 없음. https://data.mendeley.com/datasets/gtvvwmz7r7/1 |
| Roy, Krug, Hutschenreuther(2026), AI 7(2),49 | 실제 변경 전후 설정값과 사이클 시간 공개 표; 품질 감시와 모델 평가 | 논문 공개. 생산 원자료는 승인에 따른 요청; 완전 공개 데이터 not found. 최종 에너지/양품 동시 비교 불가. https://doi.org/10.3390/ai7020049 |
| Jung et al.(2026), Energy Conversion and Management 121478 | 실제 겨울 운전의 열원/계통 변경 전후 결과 | 공개 기관 초록, 원시 시계열 및 최종 양품 원자료 not found. https://pure.seoultech.ac.kr/en/publications/boiler-free-winter-operation-of-semiconductor-cleanroom-hvac-syst/ |

이 표의 Mendeley 자료는 공개 설명과 라이선스 기준으로 판별했고, 전체 원자료 다운로드 및 열별 검산은 실시하지 않았다. 관측 자료에 설정값과 결과가 같이 있다고 무조건 인과효과를 입증하는 것은 아니다. 실측 자료를 확보하면 실제 레시피 변경 로그, 동일 제품 및 장비 문맥, 측정 장비 교정 정보, 계량 경계, 비교 조건을 별도 검사해야 한다.

### D3. 어떤 검증을 실제로 할 수 있는가

| 검증 목표 | 사용 가능 자료 | 아직 할 수 없는 주장 |
|---|---|---|
| 센서·lot·계측 결합 및 지연 기록 | Chemnitz 식각 | 에너지/양품의 절감 |
| 품질 예측 및 조건별 불량 집계 | Moreno 사출 | kWh/양품 변화의 실측 |
| 입력/프로그램별 에너지 모델 | Brillinger CNC | 실제 OOS 비율 |
| 레시피 변경 기록과 실제 cycle 개선 | Roy et al. 논문 공개 표 | 에너지 절감 입증, 전체 제품의 OOS |
| 유틸리티 변경 시 시스템 에너지 | Jung et al. | 최종 반도체 양품률 |

각 출처: https://zenodo.org/records/17122442 ; https://data.mendeley.com/datasets/gtnb4j7bfx/1 ; https://data.mendeley.com/datasets/gtvvwmz7r7/1 ; https://doi.org/10.3390/ai7020049 ; https://doi.org/10.1016/j.enconman.2026.121478 .

**완전 공개된 단일 실측 데이터셋으로 요구 지표를 모두 재현할 수 있는가? not found.** 여러 데이터셋의 일부 신호를 서로 결합해 가상의 실측 결과를 만들지 않는다. AMS에서 요구하는 paired trace를 직접 생성·보관하는 것이 우선이다.

## E. 재현 가능한 비교: 실제 에너지/양품과 규격 이탈을 어떻게 판정할 것인가

### E1. 현장 계량 장부 및 검사의 분모

다음은 프로젝트의 판정 계약 제안이다. 계량의 출처: ISO 50015 https://www.iso.org/standard/60043.html ; 제조 KPI 범위 ISO 22400-2 https://www.iso.org/standard/54497.html ; 적합성 판정 JCGM 106 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

같은 시작 소재 코호트와 평가기간에 대해 에너지를 합산한다. 고유 제품 i에 대한 판정 $g_i=1$은 모든 필수 검사 완료 및 합격일 때만 성립한다. 검사 중 하나라도 실제 규격을 벗어나면 $b_i=1$이다. 재작업은 처음 실패와 최종 합격을 별도로 기록한다. 제품 ID의 중복 계수 금지.

$$e=\frac{E_{\rm boundary}}{N_{\rm good}}\ [\mathrm{kWh/양품}],\qquad
q_{\rm OOS}=\frac{N_{\rm OOS}}{N_{\rm tested}}\ [1].$$
$$N_{\rm good}=\sum_i g_i,\quad N_{\rm OOS}=\sum_i b_i,\quad
q_{\rm pending}=\frac{N_{\rm pending}}{N_{\rm eligible}},\quad
G=\frac{N_{\rm good}}{T_{\rm obs}}\ [\mathrm{양품/h}].$$

$N_{\rm tested}$는 사전에 고정된 필수 품질검사를 완료한 제품 수, $N_{\rm eligible}$은 시작 코호트의 적격 평가 대상 수, $N_{\rm pending}$은 그중 품질 최종 판정이 미완료인 수, $T_{\rm obs}$는 평가 시간(h). 첫 검사 OOS와 최종 OOS는 같은 제품 ID로 연결하지만 별도 지표로 기록한다. 채점 시 폐기 및 미완료를 숨기지 않는다. 완제품 기준 에너지에 이전 공정 에너지와 scrap/rework 소비를 포함할 경우 중복 계산하지 않는다. 분모가 0이면 지표 undefined/실패이며 0으로 치환 금지.

검사 결과가 지연되는 상황에서 관측된 OOS와 미판정 물량만 사용해 시작 코호트의 잠정 위험 경계를 계산할 수 있다. 사전에 정한 품질 평가 대상에서 이미 불량 확정된 수 $B$, 결과 미확정 수 $M$, 전체 수 $N$이면,

$$B/N \le q_{\rm cohort}\le (B+M)/N.$$

이는 미확정 제품의 결과가 모두 양품/불량인 두 극단을 놓은 산술 경계이며 통계적 신뢰구간이 아니다. 생산되지 않았거나 폐기된 물량을 평가 범위 밖으로 빼지 않고 별도 실패 및 생산성 지표를 둔다. 예측 가상계측은 최종 판정을 대신하지 않는다.

정책 A/B 비교에서

$$\frac{e_B}{e_A}=\frac{E_B/E_A}{N_{\rm good,B}/N_{\rm good,A}}.$$

양품수가 모두 양수일 때 $E_B<E_A$만으로 개선을 단정할 수 없다. $N_{\rm good,B}/N_{\rm good,A}>E_B/E_A$일 때만 $e_B<e_A$다. 사출 실제 사례에서 에너지 실현 여부가 별도였다는 점과도 일치하는 장부상의 이유다. https://doi.org/10.3390/ai7020049 .

### E2. 실제로 실행한 합성 검산: 유틸리티 압력 목표와 지연

기존 총괄 보고서의 RF 전력/두께 예제와 다른 실무 관점의 작은 반증 시험을 작성하여 이 채팅의 Python 실행 환경에서 실제 계산했다. 압축공기 경험칙을 적용하는 것이 위험할 수 있다는 설명을 위해 선택한 **완전 합성 fixture**다. 다음 숫자는 실제 압축공기 시스템의 필요 압력·고장 모델·안전범위·에너지 계수가 아니다. DOI나 외부 실험 출처는 not found(코드 자체가 원본). 물리적 전이는 금지한다.

한 run에 시험용 제품 하나, 입력 압력 $u_k\in\{94,98,100\}$ psig, 기준 100 psig. 합성 말단 품질 대리값 $y_k=u_k-\ell_k$ (psig), 합성 통과조건 $y_k\ge85$ psig. $\ell_k$는 숨겨진 압력 손실, 두 run 뒤에만 측정 가능하다. 입력별 합성 에너지 $E_k=1+0.005(u_k-100)$ kWh/run. 0.005는 임의 fixture 계수(kWh/psi per run), DOE 가이드로 적합한 계수가 아니다. 품질 대리값을 최종 실제 제품 검사로 해석하지 않는다.

기준 A: 현재 설정 100 유지. 후보 B: 이전 계측에서 추정한 압력 손실 + 1 psi의 가드밴드를 만족하는 최저 승인 후보. 가용 계측이 없거나 후보가 없을 때 합성 기준 100 사용. 실제 공장은 기준 설정의 안전성이 확인된 경우에만 이러한 fallback을 허용한다.

$$\hat \ell_k=u_{k-2}-y_{k-2},\quad
u_k=\min\{u\in\mathcal U:u-\hat\ell_k-1\ge85\}.$$

개발 사례와 별도의 지연·급변 스트레스 사례를 정의했고, 두 사례의 정책 파라미터는 동일하게 고정했다. 이 스트레스 사례는 연구자가 만든 합성 홀드아웃으로 외부 독립·블라인드 실측 시험은 아니다.

~~~python
for name, losses in [
    ('development', [8,8,9,9,10,10,9,9]),
    ('heldout',     [8,8,15,15,15,8,8,8])
]:
    for policy in ['fixed', 'gated']:
        history, P, bad = [], [], []
        energy, good = 0.0, 0
        for k, loss in enumerate(losses):
            p = 100
            if policy == 'gated' and k >= 2:
                lastloss = history[k-2][0] - history[k-2][1]
                cand = [v for v in [94,98,100] if v-lastloss-1 >= 85]
                p = min(cand) if cand else 100
            y = p-loss
            history.append((p,y))
            P.append(p)
            energy += 1 + .005*(p-100)
            good += int(y >= 85)
            if y < 85:
                bad.append(k)
        print(name, policy, P, round(energy,6),
              good, len(bad),
              round(energy/good,6) if good else None, bad)
~~~

실행 결과(각 팔 8제품, k는 0부터, 소수 반올림):

| 사례 | 정책 | 적용 목표 열(psig) | 총 kWh | 양품/전체 | OOS/검사 | kWh/양품 | 이탈 k |
|---|---|---|---:|---:|---:|---:|---|
| 개발 | fixed | 100,100,100,100,100,100,100,100 | 8.00 | 8/8 | 0/8 | 1.000000 | 없음 |
| 개발 | gated | 100,100,94,94,98,98,98,98 | 7.90 | 8/8 | 0/8 | 0.987500 | 없음 |
| 홀드아웃 | fixed | 100,100,100,100,100,100,100,100 | 8.00 | 8/8 | 0/8 | 1.000000 | 없음 |
| 홀드아웃 | gated | 100,100,94,94,100,100,100,94 | 7.91 | 6/8 | 2/8 | 1.318333 | 2,3 |

개발에서는 총 에너지와 양품당 에너지 모두 1.25% 감소하고 OOS는 동일하다. 홀드아웃에서는 총 에너지 1.125% 감소에도 양품당 에너지는 31.83% 증가, OOS 0→25%로 악화한다. 실제 산출량 감소를 숨기는 지표의 문제가 드러난다. 이 고정 지연 가드밴드 정책은 **반증 실패가 아니라 반증에 의해 기각된 후보**다. 8개 샘플로 산업 불량률이나 신뢰도를 추정하지 않는다. 다음 개발에서 보수적 가드밴드, 상태 전환 검출, 압력/생산 상태 측정 및 보류를 검토할 수 있지만 이미 본 이 홀드아웃을 다시 독립 검증으로 사용해서는 안 된다.

이 시험은 DOE의 압축공기 경험칙과 별개이며 수치적 모사일 뿐이다. 실무 근거의 연결: DOE 압축공기 자료 https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/compressed_air_sourcebook.pdf ; 지연·제약 처리 MathWorks https://www.mathworks.com/help/mpc/ug/specifying-constraints.html ; 실측 에너지 실패 사례 https://doi.org/10.3390/ai7020049 .

### E3. 실제 TAKT/AMS 비교를 실행할 수 있도록 하는 계약

아직 저장소 시뮬레이터를 실행하여 이 비교를 수행한 것은 아니다. 다음은 그대로 실험 사양으로 옮길 수 있는 설계다. 구체적인 유의수준, 허용 OOS 비열등성 한계, 표본 수, 계량 오차·보정치는 현장 승인 및 pilot 분산 추정이 필요하며 not found.

**실험 단위 및 팔.** 독립 소재 코호트·제품/챔버/날짜·시드를 블록으로 고정한다. A는 현재 활성화된 레시피 및 AMS/정비 정책을 그대로 사용한다. B는 같은 진단 정보로 제약·지연·에너지 게이트를 적용한 후보를 평가한다. C를 추가한다면 동일한 가용 레버를 쓰되 중앙점 추종만 사용하여 목표대역 효과를 분리한다. 정답 설비 oracle은 제품 채택 경쟁에 포함하지 않고 별도 aiming 진단 실험에만 사용한다. 시드 기반 시뮬레이션의 paired 비교는 선행 총괄 보고서의 계약을 그대로 적용하고 초기 상태와 실제 난수 대응이 동일한지도 검사한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F105/webgpt.md .

**개발/홀드아웃.** 사전에 장비/제품/운전상태별 데이터를 구분한다. 동일 lot의 서로 다른 센서 row를 두 집합에 나누지 않는다. 현재 모델 적용범위 내 시간 블록을 개발에 사용하고, 다른 날짜/원재료 lot, 실제 가용성이 감소하는 상태, 지연이 커진 조건 및 적격한 새로운 챔버 조건을 별도의 평가 집합으로 둔다. 모델 버전과 가드밴드, 평가기간, 판정규격, 에너지 경계를 잠근 뒤 비교한다. M&V의 조건별 기준선 원칙: https://www.iso.org/standard/60043.html ; https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_8.html .

**실행/검사.** 실제 제조라인이라면 승인된 안전 범위에서만 후보를 시행한다. 적용 전 문맥 적합성 확인 → 승인 → 적용 응답 및 실제값 기록 → 안정화 및 필수 검사 → 소재 코호트 추적 → 이상 시 승인된 복귀. 사이클 단축·품질 이상 시 복귀를 사용한 산업 사례: https://doi.org/10.3390/ai7020049 . AMS에서 먼저 독립 물리모델의 예측 검증, 지연과 도착시각 검증, shadow recommendation, 승인된 실행을 차례로 진행하는 것은 본 보고서 제안이다.

**평가지표와 경제성.** 각 독립 블록 s에서

$$D_{e,s}=e_{B,s}-e_{A,s},\quad
D_{q,s}=q_{B,s}-q_{A,s},\quad D_{G,s}=G_{B,s}-G_{A,s}.$$

단위는 각각 kWh/양품, 무차원(×100하면 %p), 양품/h. 가드밴드 위반, 미판정, scrap, 재작업 에너지, 설비 준비상태, 안전 위반, 목표 변경 수, 응답시간·시간초과도 기록한다. 비율의 블록별 단순 평균과 전체 에너지/전체 양품의 비율은 다를 수 있으므로 둘 중 어느 쪽이 주 지표인지 사전 고정한다. 선행 총괄 보고서의 쌍 차이 신뢰구간 및 비열등성 계약을 재사용한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F105/webgpt.md . 기준선·측정 원칙: https://www.iso.org/standard/60043.html .

채택 규칙의 예(새 제안): $UCB(D_e)<-\delta_e$, $UCB(D_q)\le\delta_q$, $LCB(D_G)\ge-\delta_G$, 안전 제약 위반 0, 미판정/폐기 및 지연 경계 충족, 기존 경제 판정 계약도 통과. $\delta_e,\delta_q,\delta_G$는 사전에 승인한 최소 개선 및 비열등성 한계이며 현장 숫자는 not found. 신뢰구간은 독립 블록 수준에서 계산하고 단순 센서 row 수를 표본 수로 쓰지 않는다. 각 지표의 개선 방향을 불확실성 때문에 구분할 수 없다면 미확정이다.

### E4. 79초 평가의 제약과 현장 대응

사용자 제공 측정에 의하면 120초 예산에 79초짜리 full what-if는 $\lfloor120/79\rfloor=1$회만 들어간다(나머지 41초는 최대 산술 여유이며 실제 overhead 차감 전). 병렬·캐시·부분 실행의 정확성 및 속도 검증값은 not found.

따라서 다음 순서를 제안한다. 특정 상위 N개 설비를 하드코딩하지 않고 현재 실제 실행 가능 상태에 따라 후보를 생성한다.

1. 실행 가능한 입력·레시피 및 조절 상태가 없으면 no feasible lever로 종료한다. 기존 승인 정비가 있다면 중복 유지보수 후보를 제거한다.
2. 후보의 물리 단위, 한계, 적용시점, 요구 시간 및 충돌 여부를 저렴하게 검사한다. 현재 정보에 없는 결과는 추정치와 실측을 구분한다.
3. 검증된 공정별 저비용 예측기로 품질 위험·에너지·생산성·변경 비용을 평가한다. 대리모델 불확실성이 큰 경우 저비용 점수로 안전을 보증하지 않는다.
4. 현재 가동 정책 A의 동일 상태 기준 결과가 검증되어 있고 시간 예산을 만족할 때만 가장 유망한 실행 가능 후보 B를 full what-if로 평가한다. 기준 결과 재사용 불가이면 양쪽 정밀 비교를 이 예산에서 완료했다고 주장하지 않는다.
5. 추천에는 현재값, 제안값, 승인 범위, 대안, 계측의 나이, 예상 효과 및 불확실성, 위험, 보류·복귀 사유를 표시한다.
6. 실제 적용·결과·회복 및 경제 판정을 연결한다. 자연 종료한 사건을 조치의 공으로 기록하지 않는다. 확인 결과가 오지 않으면 unresolved/pending으로 남긴다.

실행 가능성·제어 인터페이스 근거: https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; https://store-us.semi.org/products/e04000-semi-e40-specification-for-processing-management ; solver 제약 근거 https://www.mathworks.com/help/mpc/ug/specifying-constraints.html . 이 순서는 프로젝트의 계산 예산을 반영한 새 설계이며 현장 적용 성능이 검증된 것은 아니다.

**중요:** 지금의 실제 해결 0/81에서 목표 최적화만 개선해서 얻을 수 있는 해결률의 상승폭은 not found. 정답 설비 정비 5/5는 개입의 물리적 가능성과 조준 실패를 구분하는 내부 실험이지, 모든 공정 목표에 효과가 있다는 증거는 아니다. 해결률, 경제 판정, 조절 후보 존재 여부, 실제 적용 성공 여부는 서로 다른 분모로 계측한다.

### E5. 무엇이 방법을 무효화하는가

| 관측 | 판정(사전 계약 제안) |
|---|---|
| 홀드아웃에서 E 감소, e 증가 또는 OOS 증가 | 총에너지 개선으로 채택 금지. 위 합성 시험의 후보는 기각 |
| 적용 요청이 실제 설비에 반영되지 않음 | 최적화 성능이 아니라 실행 인터페이스 실패 |
| 품질 예측이 합격이지만 실측 결과가 불합격 또는 필수 검사 미완료 | 검증 실패, 자동 적용 정지/재검토 |
| 기존과 다른 검사 기준 또는 검사 분모를 사용 | 비교 무효 |
| 유틸리티 또는 재작업을 누락해 에너지 감소 | 경계 불일치로 비교 무효 |
| 다른 제품/챔버에서 승인 범위 밖 추천 | 전이 무효 |
| 변경과 미변경에서 자연 종료 시간이 같음 | 물리 해결 효과 미입증 |
| 후보 없음, 기한 초과 또는 기준선 부재 | 보류; 물리적 효과와 경제성 비교 미완료 |
| 신규 안전 위반 또는 제품 손실 | 채택 금지 |
| 신뢰구간이 사전 등록 한계를 명확히 통과하지 못함 | 미확정. 추가 실험 또는 기각 조건 검토 |

근거 연결: 실제 적용 후 에너지 예측 미재현 https://doi.org/10.3390/ai7020049 ; 품질 판정 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; 계량 검증 https://www.iso.org/standard/60043.html ; 제약과 지연 https://www.mathworks.com/help/mpc/ug/specifying-constraints.html .

## F. 학술 방법과 현장의 격차: 이번 시각으로 바뀌는 설계

| 학술 모델에서 놓치기 쉬운 점 | 현장에서 확인되는 것 | AMS의 변경 |
|---|---|---|
| 입력 벡터를 계산하면 실행된다고 가정 | MES/장비의 승인·작업·소재 추적 인터페이스가 별도 | 요청·실행·확인 단계 분리. SEMI E40/E133 https://store-us.semi.org/products/e04000-semi-e40-specification-for-processing-management ; https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface |
| 허용대역은 한 개의 수학 제약 | 측정불확도에 따른 수락 판정과 출력의 모델 제약은 다름 | 규격, 가드밴드, 목표, solver slack을 서로 다른 필드로 관리. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.mathworks.com/help/mpc/ug/specifying-constraints.html |
| 센서 샘플이 많으면 검증도 충분 | 소재·작업·설정 단위가 다르고 실제 검사 결과는 별개 | lot/shot/run ID 연결, 분모 분리. https://euromap.org/en/euromap77/ ; https://doi.org/10.3390/ai7020049 |
| 에너지 최적화 결과는 에너지 절감 | 실제 생산 시험에서 절감 불확인 사례 존재 | 예측/실측 절감 및 양품 수를 모두 분리. https://doi.org/10.3390/ai7020049 |
| 모든 장비는 절전 제어 가능 | 호스트/하위 시스템 상태 인터페이스 및 공급사 사례의 신호 부재 | 절전 모드 후보의 가용성·복귀 시간 명시. https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm ; https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc ; https://www.edwardsvacuum.com/en-us/semiconductor/knowledge/innovation-hub/fab-mitigates-carbon-footprint-with-new-energy-efficiency-initiatives |
| 장비 하나의 에너지 최소화가 전체 최소화 | 클린룸 계통에서 구성요소 COP 감소와 전체 절감 동시 보고 | 공용 유틸리티 경계 포함 및 제품량/환경 정규화. https://doi.org/10.1016/j.enconman.2026.121478 ; https://www.iso.org/standard/60043.html |
| 실험 데이터의 공개면 충분 | 실제 설정과 품질, 에너지, 최종 양품이 한 데이터에 모이지 않음 | 부분 검증의 종류를 명시하고 자체 paired trace 수집. https://zenodo.org/records/17122442 ; https://data.mendeley.com/datasets/gtnb4j7bfx/1 ; https://data.mendeley.com/datasets/gtvvwmz7r7/1 |

우선 구현 순서(설계 판단): 첫째, 레버의 승인·가용성·실제 적용 추적. 둘째, 품질과 에너지 장부의 기준선 및 독립 분모. 셋째, 지연 결과의 귀속 및 계측 도착시간. 넷째, 현재 정책과 저비용 제약 후보의 대조 검증. 다섯째, 실측 검증을 통과한 경우에만 더 복잡한 MPC 또는 다변수 조절 확대. 이 순서는 고장 조준 및 가용 레버 문제가 선행하는 사용자 내부 결과를 고려한 것으로, 업계 전체의 통계적 우선순위라고 주장하지 않는다.

## G. 조사 한계 및 최종 매핑

- 표준 전문 다수가 유료이다. SEMI/ISO 카탈로그로 명칭과 범위를 확인했지만 특정 SHALL 조항, 허용 수치, 적합성 테스트 세부까지 읽었다고 주장하지 않는다.
- 업체 웹페이지 및 자료는 해당 기능/공급사 주장에 관한 직접 출처이지 독립 실험의 증명은 아니다. 일부 PDF 스크린샷 및 원문 접근 제한이 있었으며, Bode·Jung 논문은 공개 초록·기관 레코드 수준, DOE 개별 사례는 공식 검색 공개 내용 수준에 한정했다. DOE 압축공기 sourcebook은 원문 페이지도 확인했다.
- 공개 자료의 원시 GB급 파일과 일부 CSV는 내려받아 분석하지 않았다. 메타데이터, 라이선스, 문헌 공개 표에 한정한다. 정확한 열 구성·결측·교정 품질 검증 not found.
- 실측된 12단계 전체 라인 A/B의 동시 kWh/양품 및 OOS 비교는 not found. 위 E2는 실제로 실행한 합성 반증 시험이며 산업 실측이나 외부 홀드아웃이 아니다.
- 제품별 승인 설정 범위, 안전 수치, 경제 가중치, 품질 허용위험, 독립 물리모델의 검증 정밀도와 AMS의 개선폭은 not found. 본 보고서가 새로 결정한 것은 후보 실행 계약·합성 시험·판정 게이트이며 실제 정책 채택은 하지 않았다.
- 선행 보고서를 읽어 이론 재설명과 기존 공개 벤치마크 반복을 피했다. 필수 지표·판정의 공통 부분은 현장 계량, 신규 자료 및 검증 계약에 필요한 정도로만 재정의했다.

| 우리 사례에 대한 변경 권고 | 뒷받침하는 출처 URL |
|---|---|
| 장비/제품/run/레시피 버전별 승인 범위와 요청·실제 적용값을 먼저 등록 | https://store-us.semi.org/products/e04000-semi-e40-specification-for-processing-management ; https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf |
| 품질 규격·수락구간·출력 목표대역·solver 완화 변수를 분리하고 허용 위험을 사전 승인 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.mathworks.com/help/mpc/ug/optimization-problem.html ; https://www.mathworks.com/help/mpc/ug/specifying-constraints.html |
| 지연 계측의 소재 ID/도착시각과 실제 적용값을 연결, 예측은 실측 합격으로 세지 않음 | https://www.asml.com/en/technology/lithography-principles/measuring-accuracy ; https://doi.org/10.1016/S0967-0661(03)00154-0 ; https://zenodo.org/records/17122442 |
| 양품당 kWh·OOS를 동일 경계·코호트에서 검증하고, 예측 절감만으로 채택 금지 | https://www.iso.org/standard/60043.html ; https://www.iso.org/standard/54497.html ; https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_8.html ; https://doi.org/10.3390/ai7020049 |
| 절전 상태와 가공 레시피를 별도 행동군으로, 복귀 준비 및 유틸리티 경계 포함 | https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm ; https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc ; https://doi.org/10.1016/j.enconman.2026.121478 |
| 공개 부분 데이터로 각각 검증, 실제 전체 라인은 별도 미사용 코호트와 기준 정책 비교로 입증 | https://zenodo.org/records/17122442 ; https://data.mendeley.com/datasets/gtnb4j7bfx/1 ; https://data.mendeley.com/datasets/gtvvwmz7r7/1 ; https://doi.org/10.3390/ai7020049 |
| 120초 예산에서 실행 불가·위험·비교 미완료는 보류하고 최종 실측으로 판정 | https://www.mathworks.com/help/mpc/ug/specifying-constraints.html ; https://doi.org/10.3390/ai7020049 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F105/webgpt.md |
