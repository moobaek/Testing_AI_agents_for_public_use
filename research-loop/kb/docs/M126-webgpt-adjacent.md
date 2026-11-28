---
id: M126-webgpt-adjacent
question_id: M126
domain: manufacturing-processes
source: webgpt-adjacent
title: 부품 표면 세정 후 잔류 오염과 부착력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_CLEAN 행의 공정 모델·실측 연결 한계
---
# M126 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M126 연구 보고서 — 코팅 전 표면 잔류 오염: 이웃 산업의 세정 동역학, 표면 활성화, 계측·제어 및 검증

조사 기준일: 2026-11-29. 관점: 이웃 분야 · 최근 동향(2021–2026). 대상: 배터리·금속가공·코팅·조립·취급을 포함하는 이산시간 제조 시뮬레이터 및 공통 물리 엔진.

## 0. 요약 및 기존 보고서와의 차이

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M126/webgpt.md 를 master에서 읽었다(조회 blob SHA 9c57be8784e04c6fc455285286c244f3182c06fd). 이 원문은 유막 질량수지, 1차 제거·잔류 평형, 이상 혼합 헹굼, 원관 유막의 전단 모델, 접촉각·OWRK, 접착의 분리, 공시료·회수율, 쿠폰 검증을 이미 상당히 상세하게 다뤘다. 이번 보고서는 그 식들을 다시 총정리하지 않고 새로운 근거와 변경안을 집중 조사했다. 아래 외부 문헌은 기존 원문에 기재된 URL 목록과 대조했으며, 신규 출처를 우선했다.

**핵심 변경 제안: 단순한 잔류 오염 질량 외에 오염층의 제거 준비도(수화·연화 등), 표면 활성도 및 표면 손상을 필요한 공정에서만 별도 상태로 둔다. 계측기 응답을 물리적 오염량 자체로 저장하지 않는다. 세정 시간·화학·유량의 조합은 상태 추정과 실험 설계로 찾되, 제품별 품질 제약을 먼저 고정한다.**

- 식품 CIP(clean-in-place)는 오염층의 수화 이력과 유동 전단을 함께 고려하는 모델을 제공한다. 2024년 Fan 등의 논문에는 12개 조건에 대한 유도시간, 속도, 최대 제거율의 회귀 추정치가 공개되어 있다. https://doi.org/10.1111/ijfs.17472
- 제약 세정 검증은 세정의 실제 제거량과 분석 과정의 회수율을 분리하고, 불용성 잔류가 헹굼수에서 잘 검출되지 않을 가능성을 다룬다. https://doi.org/10.1007/s40199-025-00566-x ; https://www.fda.gov/drugs/guidances-drugs/questions-and-answers-current-good-manufacturing-practice-requirements-equipment
- 초경합금 접합과 전자부품 금속화는 활성화가 꼭 오염 제거를 의미하지 않으며, 젖음성이 비슷해도 표면 구조·계면 결합·열화 때문에 접착강도가 달라질 수 있음을 보여준다. https://doi.org/10.3390/ma17235999 ; https://doi.org/10.1021/acsomega.5c04758
- 최근 CIP 연구는 센서와 베이지안 최적화 또는 ML을 결합한다. 이는 물리식의 대체라기보다 제한된 시험 예산의 배분, 상태 추정 및 종료 판단에 유용한 전이 후보이다. https://doi.org/10.1016/j.fbp.2023.06.010 ; https://doi.org/10.1016/j.jwpe.2026.111025

| 판정 | 의미 |
|---|---|
| 확립 | 질량수지 등 명시된 가정 안의 수학적 결과, 공식 시험 범위, 개별 실험에서 직접 보고된 결과 |
| 통상 실무/공식 지침 | 해당 산업의 계측·공정 검증 관행 또는 표준의 범위. 우리 제품에 법적으로 그대로 적용한다는 뜻 아님 |
| 조건부·논쟁적 | 연구별 차이, 저자의 해석, 제한된 실험에서 나온 상관관계 또는 이웃 산업으로의 전이 미확인 |
| 제안/유도 | 본 보고서의 모델·실험·판정 설계. 별도 표기가 없는 한 실험 결과가 아님 |
| not found | 이번 탐색에서 요구 수준의 공개 증거를 확인하지 못함. 문헌의 존재 자체를 부정하지 않음 |

가정: 면적과 기재/오염물 ID, 시간별 세정 레시피, 물과 에너지 공급량, 코팅과 경화 이력을 기록할 수 있다고 놓는다. 먼저 접근 가능한 금속/고분자 쿠폰에 적용한다. 물리 시간은 초(s), 온도는 K(표시 °C), 면밀도는 kg/m²(표시 mg/m²)로 통일한다. 반응성 산화막·입자·염·오일·흡습성 고형 잔류·표면 활성화를 하나의 수치로 치환하지 않는다. 기존 공통 엔진의 상태 저장·복원 기능과 모듈 구성을 그대로 활용하는 설계 제안이다. 아래 수치 실험의 조건은 실제 공장 승인 레시피가 아니다.

방법: Deep Research 미사용. 일반 웹 검색으로 출판사, 대학 저장소, PMC, PubMed, FDA, EMA, NASA, BIPM, ASTM의 자료를 조사했다. 접근 가능한 HTML 본문과 표를 우선 확인했다. 일부 출판사 및 PMC 직접 열람이 403/429/재인증으로 실패해 검색에 노출된 원문 발췌·서지·표를 이용했다. 실제 그림 픽셀 좌표는 디지타이즈하지 않았다. 2026년 연구는 공개 초록/본문 발췌 수준인 경우 그렇게 표시했다. 체계적 문헌고찰의 전수 검색을 주장하지 않는다.

## 1. (a) 공정 경계 — 이웃 산업에서 차용할 계측 계약

### 1.1 무엇을 깨끗하다고 부르는가

| 분야 | 해당 분야의 관측 목표 | 우리에게 전이할 것 | 전이하면 안 되는 것 | 근거 |
|---|---|---|---|---|
| 식품 CIP | 장치에 부착된 오염의 제거; 세정 종료와 소비량 | 수화·전단·온도·화학의 상호작용, 국소 잔류, 센서 종료 | 식품 단백질 계수를 금속 유막에 복사; 식품 위생판정을 코팅 접착판정으로 대체 | https://doi.org/10.1111/ijfs.17472 ; https://doi.org/10.1016/j.fbp.2023.06.010 |
| 제약 QC 세정 | 이전 물질 및 세정제의 잔류와 분석적 회수 | 공시료, 회수율, 분석법 정량한계, 최악 조건 시편 | 의약품 허용 carryover를 코팅 합격 기준으로 사용 | https://doi.org/10.1007/s40199-025-00566-x ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures |
| 공구 및 구조 접합 | 기재 표면 준비와 접합부 강도·파괴 위치 | 거칠기와 활성도의 독립 기록, 파괴모드 | 접촉각 또는 표면에너지 하나로 겹침전단·박리·도막 pull-off를 통합 | https://doi.org/10.3390/ma17235999 ; https://store.astm.org/products-services/standards-and-publications/standards/adhesive-standards.html |
| 전자기판 금속화 | Cu–고분자 계면의 강도와 열 안정성 | 활성화·커플링제·과처리 손상·열노화의 상태 분리 | 플라스마 전력/시간을 수계 유막 제거계수로 환산 | https://doi.org/10.1021/acsomega.5c04758 |
| 배터리 전극 | 집전체-전극층 접착, 전극 균일성과 전기화학 성능 | 후속 전극 상태·전기적 성능을 별도 모형으로 연결 | 전기용량 증가를 오염 제거율로 간주 | https://doi.org/10.1021/acsami.3c15971 |

공정 경계(제안): 마지막 가공/취급 → 세정 전 직접 오염량 계측 → 습윤·세정 → 헹굼 → 배액 및 건조 → 대기·운반 → 코팅 직전 검사. 활성화·프라이머가 있다면 별도 공정 이벤트이며, 코팅 도포·경화·접합 파괴 시험은 후속 단계다. 특히 플라스마 처리 직후의 젖음성 향상은 청정도 향상이라는 관측 하나로 해석할 수 없다. 근거: Sang 등(2025), https://doi.org/10.1021/acsomega.5c04758 ; Che 등(2024), https://doi.org/10.3390/ma17061402 .

### 1.2 제약의 회수 시험 — 측정 오류를 공정 물리계수에 흡수하지 말 것

Moura, Pereira, Santos, Silva, Paiva, Duarte(2025), DARU Journal of Pharmaceutical Sciences 33, 20, “Cleaning validation in pharmaceutical quality control laboratories: a structured protocol for contamination risk mitigation”, https://doi.org/10.1007/s40199-025-00566-x ; 공개 본문 https://link.springer.com/article/10.1007/s40199-025-00566-x .

이 연구는 oxcarbazepine의 알려진 부착량을 유리·스테인리스에서 swab과 rinse로 회수하고, 아세토니트릴과 아세톤을 비교했다. 조합별 4회 반복. 본문 Tables 2–3, Appendix Table 9에 회수율 자료가 있다. 첫 swab에서 두 용매 모두 회수율 70% 초과; 유리 rinse는 50% 미만, 스테인리스 rinse는 연구의 요약에서 65% 초과였다. 첫 채취의 변동계수는 10% 미만이었으나 두 번째 채취의 재현성은 저하됐다. 분석 조건의 수치와 원자료 위치는 아래 표 참조.

| 항목 | 보고 값 | 원문 위치/출처 |
|---|---|---|
| 분석 | Waters Alliance e2695 HPLC, 215 nm, 25 °C, 유량 1.3 mL/min | Chemical analysis techniques, https://link.springer.com/article/10.1007/s40199-025-00566-x |
| LQ(정량한계), LD(검출한계) | 각각 0.005, 0.002 µg/mL | 같은 절, https://doi.org/10.1007/s40199-025-00566-x |
| 분석 정밀도, 반복성 | 각각 RSD 0.93%, 1.24% | 같은 절. 전체 추출 불확도와는 다름, https://doi.org/10.1007/s40199-025-00566-x |
| 검증 시료 | 오염액 0.5 mL 부착, 60 °C 건조, 실제 장비별 세정 | Testing the validation protocol…, https://doi.org/10.1007/s40199-025-00566-x |
| 세정제 분석용 rinse | 전도도용 5 mL, TOC용 75 mL 정제수 | 같은 절. 공정 헹굼 신수량이 아닌 분석 채취량, https://doi.org/10.1007/s40199-025-00566-x |

제안하는 두 개의 분리된 모델:

$$M_0=C_{\rm spike} V_{\rm spike},\quad r_{\rm rec}=\frac{M_{\rm measured}-M_{\rm blank}}{M_{\rm spike}},\quad \hat m=\frac{M_{\rm measured}-M_{\rm blank}}{A r_{\rm rec}}.$$

$M$: kg, $C$: kg/m³, $V$: m³, $A$: 실제 샘플링 면적 m², $r_{\rm rec}$: 무차원 회수율. 분모의 spike는 세정 시험과 독립된 분석 회수 시험의 알려진 부착량이다. 세정 제거율 $\eta=1-m_{\rm after}/m_{\rm before}$는 별개다. 회수율을 실제 제거율 $\eta$ 또는 제거 동역학 $k$로 사용해서는 안 된다. 질량수지 및 회수율 정의의 수학적 유도이며 연구 근거는 위 Moura 논문이다.

예시(설명용): 실제 잔류량 10 mg/m², 회수율 0.65, 공시료 0이면 관측은 6.5 mg/m²이다. 회수 보정 없이 6.5를 실제로 판정하면 3.5 mg/m² 과소평가한다. 위 제약의 특정 회수율을 우리 오일에 쓰라는 뜻이 아니다.

정량한계의 면적 환산도 별도 계약으로 둔다:

$$m_{\rm LQ}=\frac{C_{\rm LQ}V_{\rm extract}}{A r_{\rm rec}}.$$

$C_{\rm LQ}$는 농도 단위, 나머지는 위와 같다. 미검출을 0으로 대입하지 않고 검출/정량한계 미만이라는 구간 관측으로 보존한다(제안). 이 방법은 FDA/ICH Q2(R2)(2024)의 분석법 검증 틀과 일치하는 방향이다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures ; EMA 시행 2024-06-14, 페이지 갱신 2026-02-20: https://www.ema.europa.eu/en/scientific-guidelines/ich-q2r2-validation-analytical-procedures .

FDA의 제약 장비 Q&A는 rinse 단독에 의존하지 않고 가능한 직접 표면 측정과 결합하도록 권고한다. 1993 검사 가이드도 불용성 또는 가려진 잔류에 대한 rinse의 한계, 간접 센서 상관 검증을 명시한다. 이러한 원칙은 산업 간 전이 후보이나 제약 규제 의무는 우리 제조 시뮬레이터에 그대로 부과되는 것이 아니다. https://www.fda.gov/drugs/guidances-drugs/questions-and-answers-current-good-manufacturing-practice-requirements-equipment ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/validation-cleaning-processes-793 .

주의(통계): Moura 논문의 일부 p값 해석(큰 p값을 귀무가설 지지로 분류)은 우리가 사전 정의한 실무적 동등성 입증으로 전용하지 않는다. 차이가 검출되지 않은 것과 규정된 오차 이내임을 입증한 것은 다른 판정으로 처리한다. 이는 논문의 통계 분석 절을 읽고 내린 적용 정책이다. https://link.springer.com/article/10.1007/s40199-025-00566-x .

### 1.3 계측할 실제 운전 변수와 분모(제안)

| 변수 | 단위 | 정의/계측 | 근거 |
|---|---|---|---|
| $m_o,m_s$ | mg/m² | 초기 및 단계 종료 유기/용해성 면밀도, 독립 회수율·공시료 보정 | https://doi.org/10.1007/s40199-025-00566-x |
| $w_0$ | kg/kg | 흡습성 오염층 초기 수분, 건량/습량 기준 반드시 구분 | https://doi.org/10.1111/ijfs.17472 |
| $L_d$ | m | 오염층 두께, 실제 초기 부착량/형상과 별개 | https://doi.org/10.1016/j.fbp.2021.12.006 |
| $t_{\rm wet},t_{\rm wait}$ | s | 액체 접촉 실시간 및 표면처리 후 대기 | https://doi.org/10.1111/ijfs.17472 ; https://doi.org/10.3390/ma17061402 |
| $T,C,\mathrm{pH}$ | K, kg/m³ 또는 명시한 질량분율, 무차원 | 실제 액온 및 활성 성분, 레시피·농도·욕조 이력 | https://doi.org/10.1007/s11947-024-03330-2 ; https://doi.org/10.1016/j.fbp.2026.05.015 |
| $Q_f,Q_c,\tau_w$ | m³/s, m³/s, Pa | 신수와 순환수 분리; 전단은 형상/유동에 대해 별도 교정 | https://doi.org/10.1111/ijfs.17472 ; https://doi.org/10.1016/j.lwt.2026.119936 |
| $V_f,V_c,E$ | L/part, L/part, J/part | 각각 실제 유량/전력 적분 및 배치 배분 규칙 기록 | https://doi.org/10.1016/j.fbp.2023.06.010 |
| $D_p$ | J/m² | 플라스마에 대한 입력 에너지의 면적 정규화 대용량; 유효 표면 전달량과 구분 | https://doi.org/10.1021/acsomega.5c04758 |
| $\gamma^p,\gamma^d,R_a$ | mJ/m², mJ/m², µm | 극성/분산 성분과 평균 거칠기 별도 관측 | https://doi.org/10.3390/ma17235999 |

$V_f=\int Q_fdt$, $E=\int Pdt$는 정의에서 나오는 계산이다. $D_p=\int P_{\rm input}dt/A$는 장비 입력을 기준으로 한 대용량일 뿐 실제 라디칼 플럭스나 표면 반응 에너지를 뜻하지 않는다. 표면에 도달한 종별 유효 dose로 변환하는 범용 계수: not found. 유량으로부터 모든 구역의 전단을 구하는 범용 관계 역시 not found. 제안: CAD 면별 유효 전단 또는 별도 CFD/유동 보정 결과를 입력으로 저장한다.

## 2. (b) 식품 세정에서 전이: 시간만이 아닌 제거 가능 상태

### 2.1 2024년 확산-전단 연구

Fan, M., Kim, W.-J., Heldman, D. R. (2024), International Journal of Food Science and Technology 59(10), 7381–7390, “A diffusion-driven model for deposit removal during water rinse”. https://doi.org/10.1111/ijfs.17472 . 공개 본문의 Model development, Material and method, Tables 1–2, Figs. 1–5, Data S1을 조사했다.

실험은 유제품 단백질 잔류의 물 헹굼이다. 저자 모델의 개념은 (1) 물이 오염층으로 확산, (2) 수분이 임계값에 이르면 주어진 전단에서 제거 시작, (3) 물만으로 제거 가능한 부분의 최대 제거량에 도달하는 것이다. 이웃 분야의 핵심은 같은 유량·시간이라도 오염의 물성/이전 습윤 상태에 따라 결과가 달라진다는 점이다. 해당 논문은 금속가공 오일의 일반 모델이 아니다.

확산 방정식(논문의 1차원 가정과 연결되는 표준 수학적 표현; 표기 재정의):

$$\partial_t w=D_{\rm eff}\partial^2_z w.$$

$w$: 기준을 명시한 수분 농도 또는 수분분율, $z$: 표면에서 층 내부 방향 거리(m), $D_{\rm eff}$: 유효 확산계수(m²/s). 균질한 반무한 영역의 고정 경계 $w(0,t)=w_b$, 초기 $w(z,0)=w_0$라면

$$w(z,t)=w_0+(w_b-w_0)\operatorname{erfc}\left(\frac{z}{2\sqrt{D_{\rm eff}t}}\right).$$

이는 고정 경계에 대한 해를 나타낸 것으로, 움직이는 계면 또는 팽윤의 전체 해는 아니다. 논문은 일정 유효확산·고정 계면 등의 가정을 사용한다. $D_{\rm eff}$의 우리 오염물별 독립 계측값: not found. 검색된 HTML의 식 일부는 수식 렌더링이 소실되어 논문의 logistic 식을 그대로 옮기지 않는다. 원 논문의 회귀 $k$는 아래 제안식의 1차 제거 $k_r$와 다른 계수이다.

### 2.2 엔진용 최소 확장 모델 — 수화 준비도와 문턱

기존 M126 1차 제거 모델을 대체하지 않고 흡습성/경화형 잔류에 선택적으로 확장한다. 제안 상태 $a$는 수화 또는 연화 준비도(0–1)이며 실제 물 함량으로 해석할 경우 별도 교정이 필수다.

$$\dot a=(a_\infty(u)-a)/t_h(u),\qquad t_h>0.$$

$$a_{n+1}=a_\infty+(a_n-a_\infty)e^{-\Delta t/t_h}.$$

$u=(T,C,\tau_w,\ldots)$, $t_h$: s, $a_\infty$: 무차원. 확산 지배일 때 $t_h\propto L_d^2/D_{\rm eff}$를 보정 초기 가설로 둔다. 비례상수는 형상·경계조건·평균 연산자에 의존하므로 보편적 수치 not found. 기존 물리 엔진의 수분 확산 모듈을 직접 쓰는 대안과 비교한다.

전단에 의한 제거 활성도:

$$g(a,\tau_w,C,T)=\left[\frac{\max(0,\tau_w-\tau_c(a,C,T))}{\tau_{\rm ref}}\right]^p,\quad p>0,\ \tau_{\rm ref}>0.$$

$$k_{\rm eff}=k_r(C,T)g,\quad \dot m=-k_{\rm eff}(m-m_*)+j_{\rm dep}.$$

$\tau_c,\tau_w,\tau_{\rm ref}$: Pa, $p$: 무차원, $k_r$: s⁻¹, $m,m_*$: kg/m², $j_{\rm dep}$: kg/(m²·s). $m_*$는 유효 잔류 바닥으로서 현재 레시피에서의 접근 한계를 나타내며 영구적인 오염을 뜻하지 않는다. $m<m_*$에서 재부착 항이 이중 계산되는 것을 피하기 위해, 순 제거 모델이라면 제거량에 $\max(0,m-m_*)$를 쓰고 $j_{\rm dep}$만 침착으로 둔다. 기존 원문의 평형식과 이 선택형 순 제거식은 동일하지 않다. 구현에서는 어느 경계조건을 사용했는지 명시한다.

$k_{\rm eff}$를 시간 구간별 상수로 놓고 $j_{\rm dep}=0$, $m\ge m_*$이면 정확한 갱신은

$$m_{n+1}=m_*+(m_n-m_*)e^{-k_{\rm eff}\Delta t}.$$

조건 변경 및 $a$가 문턱을 횡단하는 시각에서 세부 구간을 분할하거나 $\int k_{\rm eff}dt$를 적분한다. $a$가 같고 $k_r=0$이면 유량이 아무리 커도 그 모형에서 제거가 없다. 실제 유막이 그런 물성을 가진다는 뜻은 아니다. 수화 문턱은 Fan 논문의 물리적 아이디어에서 차용했으며, 이 1상태 준비도·전단 게이트 모델과 위 계수의 직접 실험 검증은 not found. 근거: https://doi.org/10.1111/ijfs.17472 .

혼합 오염은 성분별 $m_j$로 분리하고, 습윤이 제거를 지배한다는 증거가 있는 성분에만 $a_j$를 붙인다. 표면 활성화 상태는 $a$와 다른 변수로 유지한다(3장). 모델 선택을 재료 태그만으로 자동 확정하지 않고 직접 계측 증거 및 유효영역을 요구한다.

### 2.3 2022–2024년 다성분 잔류와 팽윤 — 두께를 질량으로 오인하지 말 것

Cuckston, Suleiman, Goodwin, Groombridge, Wilson(2022), Food and Bioproducts Processing 132, 52–67, https://doi.org/10.1016/j.fbp.2021.12.006 . 이 연구의 실시간 관측은 팽윤과 강도 저하, 탄소 용출, 오일 방울 분리를 구분했다. 팽윤 이후 지방 방울 방출이 일어났으며 해당 방출이 제거력의 병목이라는 증거는 없었다. 보고된 데이터는 요청 제공 방식이다.

Sáenz-Espinar, Arroyo-Camarena, Vicaria, Luzón, Ávila-Sierra(2024), Food and Bioprocess Technology 17, 3588–3602, https://doi.org/10.1007/s11947-024-03330-2 . 전분·유청·라드를 스테인리스/알루미늄/PTFE에서 비교. 50 °C, 30 min 물 처리 또는 NaOH 4 g/L 처리에 대한 세정 결과는 기재·오염 조성별로 달랐다. 알칼리가 스테인리스의 라드/전분에는 유리했지만 유청은 시험 조건상 온수에서 더 잘 제거되는 경향을 보였다. 기재 및 조성 간 물리계수 이동을 제한하는 근거다.

제안하는 관측식:

$$h_{\rm obs}=\frac{m_{\rm dry}}{\rho_d(1-\phi_w)}$$

$m_{\rm dry}$: kg/m², $\rho_d$: 건조 물질의 고유 밀도 kg/m³, $\phi_w$: 층 내 물의 체적분율(0–1), $h_{\rm obs}$: m. 건조 고체와 물이 체적을 채우고 빈 공간이 없다는 제한적 가정의 유도이다. 기공이 있으면 추가 항 필요. $m_{\rm dry}$가 감소 중이라도 $\phi_w$ 증가로 측정 두께가 증가할 수 있다. 세정 중 형상 두께·TOC·잔류 건조질량을 각각 별도 관측 연산자로 둔다. 근거: 위 Cuckston 연구의 팽윤 계측. 고형 오염 전체에 적용 가능한 $\phi_w,\rho_d$ 범위: not found.

## 3. (b) 접합·전자·배터리에서 전이: 활성화·젖음·손상·접착의 분리

### 3.1 표면 활성화와 대기 중 노화

Che, Dashtbozorg, Qi, North, Li, Dong, Jenkins(2024), Materials 17(6), 1402, https://doi.org/10.3390/ma17061402 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10971969/ . HDPE, PA12, PA6의 마이크로플라스마 처리 후 접촉각이 대기 중 증가하여 초기 젖음성이 유지되지 않았으며, Fig. 9에 시간 변화가 제시된다. 극성 작용기 감소도 관찰했다. 해당 연구에서의 장기 거동을 우리 특정 코팅 접착의 시간 상수로 전용하지 않는다.

제안: 활성도 $s\in[0,1]$, 손상 $d\in[0,1]$를 구별한다.

$$\dot s=k_{\rm act}(u)(1-s)-k_{\rm age}(T,RH)s,\qquad
\dot d=k_{\rm dam}(u)(1-d).$$

$k_{\rm act},k_{\rm age},k_{\rm dam}$: s⁻¹, $RH$: 상대습도 무차원. $s$와 $d$는 직접 물질량이 아니라 지정된 계면 특성의 보정된 상태 변수다. 처리 중 활성화 포화와 대기 중 회복(aging)을 표현하며, $d$는 해당 공정 시간 동안 비가역 손상을 가정한 선택형 상태다. 손상의 회복·새로운 표면의 노출을 다루려면 전이식을 새로 정의한다.

대기에서 $k_{\rm act}=0$이면 $s(t)=s_0e^{-k_{\rm age}t}$. 처리 중 일정 계수이면 $s_\infty=k_{\rm act}/(k_{\rm act}+k_{\rm age})$, 합이 0이 아닌 경우 지수 완화. 식은 수학적 유도이며 Che와 Sang 연구가 이 식의 계수를 발표하거나 통합 검증한 것은 아니다. 적용 가능한 산업별 $k_{\rm act},k_{\rm age},k_{\rm dam}$의 독립 수치: not found. 코팅 전 실제 대기시간의 기록 근거: https://doi.org/10.3390/ma17061402 ; 과처리 손상 근거: https://doi.org/10.1021/acsomega.5c04758 .

### 3.2 서로 다른 젖음 관측과 접착 시험

기존 M126의 OWRK 식은 유지하되 입력을 별도 상태와 연결한다. 예를 들어 보정용 관측 함수:

$$\cos\theta_\ell=H_\ell(m_o,m_s,s,R_a,\ldots),\quad
\gamma_S=\gamma_S^p+\gamma_S^d.$$

$\theta_\ell$: 지정 액체의 접촉각(° 또는 rad 명시), $\gamma$: mJ/m². $H_\ell$은 [-1,1] 범위를 가진 보정 함수이며 각 시험액·측정시점·조건별 정의가 필요하다. 이웃 산업에서 이 보정 함수의 범용 형태는 not found. OWRK의 두 성분을 계산하는 실험 근거: Wojdat 및 Piwowarczyk(2024), https://doi.org/10.3390/ma17235999 . 기존 원문의 표준을 그대로 유지한다.

후속 접착 출력의 구분(정의 및 제안):

$$\sigma_{\rm app}=F_{\max}/A_{\rm bond},\qquad B_{\rm peel}=\bar F/b.$$

$F_{\max},\bar F$: N(최대 하중 및 지정 박리 구간 평균 하중), $A_{\rm bond}$: 명목 접합면적 m², $b$: 시편 폭 m, $\sigma_{\rm app}$: Pa 또는 MPa, $B_{\rm peel}$: N/m 또는 kN/m. 겹침전단의 명목 응력과 pull-off의 명목 응력이 모두 MPa라고 해서 같은 시험은 아니다. 폭으로 나눈 박리 하중은 면적으로 나눈 응력으로 임의 환산하지 않는다. 공식 시험 범위: ASTM D1002-26 및 D4896-01(2024), D903-98(2025), D2651-01(2024) 목록 https://store.astm.org/products-services/standards-and-publications/standards/adhesive-standards.html ; D903 범위 https://store.astm.org/standards/d903 . 표준 유료 전문은 읽지 않았으므로 구체적인 합격값을 인용하지 않는다.

접착에 대한 선택형 보정 모형:

$$y_{\rm bond}=f_{\rm bond}(m_o,m_s,s,d,R_a,h_{\rm coat},\text{cure history},\text{environment},\text{geometry})+\epsilon.$$

$y_{\rm bond}$는 하나의 특정 시험 출력, $h_{\rm coat}$: m, $\epsilon$: 해당 출력 단위의 오차. $f$는 시험 종류별 보정 함수이지 열역학적 접착 일과 동일하지 않다. 계면 파괴/응집 파괴/기재 파괴는 별도 범주 관측으로 보존한다. 이 모형의 동기는 https://doi.org/10.3390/ma17235999 ; https://doi.org/10.1021/acsomega.5c04758 이며, 통합식의 보편적 실증 결과는 not found.

## 4. (c) 공개 계수·운전 범위와 전이 한계

### 4.1 수분-전단-제거의 실제 계수표

Fan, Kim, Heldman(2024)의 Table 1을 필요한 조건만 발췌 정리(회귀 계수의 실험 원문 위치 https://doi.org/10.1111/ijfs.17472 ). 물 25 °C; 20% 재구성 탈지유 용액 0.6 mL를 쿠폰에 도포하고 75 °C, 60 min 열처리. 초기 단백질 면밀도 18,599 ± 277 µg/cm²(63 반복; ±의 정확한 불확도 유형을 별도 확인해야 함). 단위 환산하면 185,990 ± 2,770 mg/m²(1 µg/cm²=10 mg/m²), 이 값은 유막 부착량이 아니라 단백질의 보고량이다. 초기 수분 조건 6.7%, 13.4%, 39.3% 및 전단 0.013, 0.39, 0.84, 2.42 Pa. 원문의 수분 기준 설명을 실제 엔진에서는 건량/습량 구분 필드로 기록해야 한다.

| 전단 Pa | 초기 수분 % | 유도시간 min | logistic 속도 계수 min⁻¹ | 최대 제거 % | 출처 |
|---:|---:|---:|---:|---:|---|
|0.013|6.70|2.85|5.86|50.05| Table 1 https://doi.org/10.1111/ijfs.17472 |
|0.013|39.30|2.23|6.68|49.13| 같은 표 |
|0.39|6.70|3.10|5.31|57.24| 같은 표 |
|0.39|39.30|0.07|6.82|61.04| 같은 표 |
|0.84|13.40|0.19|9.55|68.38| 같은 표 |
|2.42|6.70|0.28|9.66|67.70| 같은 표 |
|2.42|39.30|0.03|9.66|78.35| 같은 표 |

12조건 전체의 표 값으로 범위: 유도시간 0.03–3.10 min(1.8–186 s), 속도 계수 5.31–9.66 min⁻¹(단위만 환산하면 0.0885–0.161 s⁻¹), 최대 제거 48.94–78.35%(잔류 21.65–51.06%). 이들은 Table 1의 최소·최대 계산이지 95% 신뢰구간이나 산업 공통 허용범위가 아니다. 본문에서 39.3%/0.013 Pa 유도시간을 2.33 min이라고 기술한 부분과 표의 2.23 min이 일치하지 않으므로 표 값을 채택했다. 실험별 원시 측정 시점은 1, 5, 10, 30 min, 각 시점 3 반복 및 반복당 4개 하위 시편이다. 특히 1.8 s 유도시간은 관측 최소 시각보다 짧아 독립 시간 계측값으로 오인하면 안 된다. 속도 계수도 회귀 추정값이지 별도 물성 측정값이 아니다. 출처: https://doi.org/10.1111/ijfs.17472 (Material and method, Table 1, Results).

Table 2에는 해당 모델의 제거율 RMSE 0.07–0.87가 보고된다. 출력은 제거율의 0–100% 표현이므로 논문 문맥상 percentage point로 해석한다. 독립적인 새 기재/레시피의 블라인드 시험 성능이라는 근거: not found. Table 2가 Table 1 보정용 조건과 동일한 조합을 다룬다는 점에서 별도 외부 검증으로 승인하지 않는다. 같은 출처.

한계: 고형 단백질/물 25 °C/특정 쿠폰 유동 장치의 자료다. 얇은 오일, 용제, 고압 스프레이, 다공체, 강산/강알칼리 세정, 플라스마에 대한 수치 전이는 승인하지 않는다. 회귀 모델에서 추정한 건조 상태의 약 1.2 Pa 즉시 제거 시작 조건 및 수분 34.2%의 무시 가능한 전단 조건(Fig. 3)은 특정 시스템의 모델 추론이지 실측 보편 문턱이 아니다. 출처: https://doi.org/10.1111/ijfs.17472 .

### 4.2 공간 불균일과 유효영역

Xue, Li, Yang, Cui, Hall, Wang, Watson(2026), LWT 257, 119936, https://doi.org/10.1016/j.lwt.2026.119936 . 케첩 오염 관로에서 4엽 swirl 관과 둘레 방향 6개 초음파 측정 위치를 사용했다. 출구 후 0.15 m에서 유속 1.0–2.0 m/s의 비교상 평균 세정시간 단축 18.3–23.8%를 보고했다. 이는 평균시간이고 최악 위치 잔류의 보증이 아니다. 공개 원자료는 요청 제공 방식이다. 확인 범위: 초록/출판사 발췌.

제안: CAD 구역 i별 $m_i,a_i,\tau_i$를 기록하고 평균과 최악 지표를 분리한다.

$$\bar m=\frac{\sum_i A_i m_i}{\sum_i A_i},\quad
m_{\max}=\max_i m_i,\quad
f_{\rm fail}=\frac{\sum_i A_i\,1(m_i>m_{\lim,i})}{\sum_i A_i}.$$

$A_i$: m², $m_i,m_{\lim,i}$: mg/m², $f_{\rm fail}$: 대상 면적 대비 비율. 위 식은 정의이며 $m_{\lim,i}$는 제품 계약에서 정한다. 배터리 탭, 용접·접착 면 등 기능상 중요한 국소 구역은 평균만으로 승인하지 않도록 하는 설계 제안이다. 필요한 국소 허용량과 공간 계수: not found. 근거: 위 Xue 연구의 공간 전단 및 세정시간 관측.

### 4.3 최근 실험설계의 운전창 사례 — 2026년 식품 공정

Fareed, Khalid, Ab Aziz, Abd Rahim, Asyrul-Izhar, Ismail-Fitry(2026), Food and Bioproducts Processing 158, 322–331, https://doi.org/10.1016/j.fbp.2026.05.015 ; https://www.sciencedirect.com/science/article/pii/S0960308526001367 . Box–Behnken 반응표면법으로 사과 퓌레 잔류의 세정 종료시간을 탐색했다. 보고한 설계 수준은 30/50/70 °C, 세정제 0/0.625/1.25 wt%, 속도 0.6/0.9/1.5 m/s. 가장 짧은 관측 시간은 70 °C, 1.25%, 0.9 m/s에서 17.84 min이다. 결과는 영상에서 보이는 오염 면적의 제거가 종료 기준이다. 분자막 질량의 완전 제거는 확인되지 않았다. 초록의 검증 예측오차 0.96%와 Highlights의 1.91%가 불일치한다. 전문 세부 결과/분모로 차이를 해소하지 못했으므로 정확도 수치를 우리 기준으로 채택하지 않는다.

반응표면 형태(일반적인 2차 회귀의 제안 표기):

$$\hat y=\beta_0+\sum_i\beta_i z_i+\sum_i\beta_{ii}z_i^2+\sum_{i<j}\beta_{ij}z_iz_j.$$

$z_i=(u_i-u_{i,0})/h_i$는 중심 및 척도로 정규화한 입력, 무차원. $\hat y$가 종료시간 min이면 모든 $\beta$의 단위는 min이다. 오염 면밀도를 출력으로 바꾸면 계수 단위와 회귀 데이터가 새로 필요하다. 시험영역 밖의 외삽은 보류한다. 해당 연구 회귀계수의 상세 수치와 공분산, 우리 금속·오일에 대응하는 계수: not found. 자료의 범위와 단위는 위 논문의 공개 초록/발췌 근거이다.

### 4.4 기타 산업에서의 수치 — 물리 계수와 성능값 혼동 금지

| 문헌 | 공개 조건 및 측정값 | 전이 판정 |
|---|---|---|
| Tian, Liu, Pan, Yang, Chen, Bai(2024), Laser Technology 48(4), 565–571, https://doi.org/10.7510/jgjs.issn.1001-3806.2024.04.015 ; https://www.jgjs.net.cn/en/article/Y2024/I4/565 | Q235 유막 펄스 레이저 시험에서 저자가 제시한 최적 평균전력 4 W, defocus 5 mm. | 광학·형상 및 기재 손상 별도 모형의 근거. 잔류 mg/m² 또는 수계 제거 k 변환 not found. |
| Kandemir, Tavşanoğlu, Seydibeyoğlu(2025), Int. J. Adhesion and Adhesives 139, 103964, https://doi.org/10.1016/j.ijadhadh.2025.103964 | 알루미늄/PA 접합에서 거칠기 변화와 플라스마 처리의 효과를 비교. PA만 플라스마 처리 시 보고 LSS 2.95→6.06 MPa. | 양면 처리 효과를 독립 배수로 곱하지 않음. 상세 쿠폰 원자료·계측불확도 not found(공개 초록 확인). |
| Kim, Kennedy, Phiri, Ryou(2024), ACS Applied Materials & Interfaces 16(9), 11400–11407, https://doi.org/10.1021/acsami.3c15971 ; https://pubmed.ncbi.nlm.nih.gov/38409749/ | Cu 집전체 산소 플라스마 처리; 300 cycle 후 Si 전극 비용량 1545 대 bare Cu 930 mAh/g. | 젖음/코팅 형상/접착/전기화학 성능을 별도 상태로 연결하는 근거. 비용량의 g 분모는 논문 측정 정의에 따르며 상세 활성물질 질량 정의 및 직접 오염량 계수는 전문 미확인/not found. |

위 수치는 원문에서 관측된 특정 레시피 성능 또는 입력이며 $k_r$, $D_{\rm eff}$, $k_{\rm dam}$ 등의 독립 물성 계수가 아니다. 공통 산업 계수로 등록하지 않는다.

## 5. (d) 공개 표면에너지-접착 대응 쿠폰 연구와 계측 한계

### 5.1 초경합금-강재 접합: 표면에너지와 기계적 맞물림의 비교

Wojdat, T. K., Piwowarczyk, T.(2024), Materials 17(23), 5999, “Influence of Laser Micro-Texturing and Plasma Treatment on Adhesive Bonding Properties of WC-Co Carbides with Steel”. https://doi.org/10.3390/ma17235999 ; 공개 HTML https://www.mdpi.com/1996-1944/17/23/5999 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11643448/ .

Table 2, Table 3, Fig. 4, Fig. 7 및 Fig. 9가 주요 데이터 위치다. WC-Co B2와 C45의 접착접합 시험이며, 도막 pull-off의 범용 데이터가 아니다. 아래는 대응 처리군 수준의 자료이다. 각 행의 접촉각 시편과 접착 시편을 1:1 매칭할 개별 ID 및 원시 측정값은 not found.

| WC-Co 처리 | SFE 총량 mJ/m² | 분산/극성 mJ/m² | Ra µm | 명목 전단강도 MPa |
|---|---:|---:|---:|---:|
| 무처리 |41.7|36.8 / 4.9|1.27 ± 0.23|not found(동일 무처리군의 명시 수치)|
| Ar 플라스마 |58.8|42.5 / 16.3|1.25 ± 0.15|30|
| He 플라스마 |66.9|43.1 / 23.8|1.27 ± 0.18|32|
| 레이저 미세텍스처 |63.3|42.8 / 20.5|3.25 ± 0.22|34.5|

출처(표 전체 및 본문 수치): https://doi.org/10.3390/ma17235999 . 거칠기의 ±는 원문 표기를 유지했으며 여기서 별도 장비 교정 불확도를 뜻한다고 가정하지 않는다. 플라스마 조건은 18 kV, 기체 20 L/min, 60 s; 레이저 20 W, 1064 ± 5 nm. Fig. 7 전단강도는 5회 평균, 에러바는 표준편차, 명목 면적 240 mm². 일부 기존 기계적 처리 대조값은 저자 이전 연구로부터 왔으므로 모두 동시 무작위 대응 시편이라고 보지 않는다. SFE는 Krüss DSA-HT12, 물/디아이오도메탄 접촉각과 OW 방식으로 계산. 레이저군 접촉각은 디아이오도메탄 34.6 ± 3.8°, 물 41.2 ± 5.1°로 보고되었다. 장비 각도/하중 교정 성적서, SFE의 합성불확도, Fig. 7 개별 측정 원표: not found.

계측 단위 일관성: 명목 응력이 $\mathrm{N/mm^2}=\mathrm{MPa}$일 때 He군 평균 강도 32 MPa × 240 mm² = 7680 N의 평균 최대하중 대응값(보고 응력으로부터의 유도값이지 저자가 공개한 개별 하중 아님). 레이저군의 SFE는 He군보다 낮지만 평균 전단강도는 더 높다. 이는 이 처리군에서 SFE만의 단조 모델을 경계할 이유이며 두 평균의 차이가 통계적으로 유의하다는 별도 판정은 하지 않는다. 레이저의 맞물림 기여는 저자의 해석으로 표시한다. 출처: 위 논문.

문서 검토 주의: 웹에 표현된 해당 논문 Eq. (2)의 OW 수식은 통상식과 달리 표시되어 있다. 이 문헌은 관측 데이터와 실험 비교에 사용하되 수식 전사의 원전으로 사용하지 않는다. 기존 M126에서 확인한 OWRK 원식은 유지한다. 원 PDF와 기기 계산 알고리즘의 일치 여부: not found.

### 5.2 Cu/COP 금속화: 활성화가 포화돼도 손상으로 접착이 나빠질 수 있음

Sang, Aisawa, Chida, Chen, Wang, Hirahara(2025), ACS Omega 10(35), 40076–40088, “Plasma-Assisted Surface Functionalization for High-Strength, Thermally Stable Copper Plating on Cycloolefin Polymer Films”. https://doi.org/10.1021/acsomega.5c04758 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12423972/ ; 서지 https://pubmed.ncbi.nlm.nih.gov/40949195/ .

공개 본문의 Contact Angle and Surface Free Energy, Effect of Plasma Treatment Duration and TES Modification..., 접착강도 및 열노화 결과 절, Table S1(접촉각), Fig. 1/2 부근의 표면 특성 및 접착 곡선(정확한 패널 번호는 재열람 필요)을 데이터 위치로 삼는다. 보고된 COP의 SFE는 처리시간 30 s–10 min에서 포화 경향을 보였지만, Cu의 박리강도는 TES 커플링제의 유무와 과처리에 따라 달라졌다.

| 처리군 | 보고된 박리 결과 kN/m | 해석 |
|---|---:|---|
| 플라스마 단독 | <0.2 | 젖음 활성화만으로 높은 강도 미확보 |
| 플라스마 30 s + TES | 약 1.2 | 해당 계면화학 조건에서 개선 |
| 5 min + TES | >1.0 | 처리시간 변화에 대한 조건부 영역 |
| 10 min + TES |0.69| 과처리 손상 가능성 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC12423972/ ; https://doi.org/10.1021/acsomega.5c04758 . 연구는 박리 강도 5회, 접촉각 5–8회 반복을 보고했다. 접촉각 기기는 Kyowa DMo-702, 물 2 µL, 물/디아이오도메탄으로 SFE 계산. 개별 시편 매칭 ID 및 각도·하중 교정 불확도: not found. 검색 원문 발췌의 SFE 단위가 mJ/cm²로 표시된 부분은 통상 mJ/m²와 차이가 크므로 수치 환산을 하지 않고 보류했다. 원 그림 축 및 보충 원자료를 직접 검증한 뒤 등록해야 한다. 열노화 조건에서의 강도는 본 보고서가 사용하는 실온 초기 강도와 별도 응답이다.

여기서 변경할 모델 정책: 질량이 같은 경우에도 $s,d$가 다르면 접착 출력이 달라질 수 있게 둔다. 그러나 실제 오염 제거량을 이 연구가 직접 측정했다는 증거는 not found. Cu 금속화의 계면 화학 결합과 일반 도막 접착의 등가성도 not found.

### 5.3 데이터 채택 및 불확도 예산

| 데이터 계열 | 공개 접근 수준 | 채택할 수 있는 검증 | 부족한 자료 |
|---|---|---|---|
| Fan 2024, https://doi.org/10.1111/ijfs.17472 | 본문 Table 1,2; Fig. 4,5 및 Data S1 위치 | 수화·전단을 사용하는 모델 구조/회귀 계수 벤치마크 | 직접 D_eff, 시편별 잔류량 raw, 독립 외부검증: not found |
| Moura 2025, https://doi.org/10.1007/s40199-025-00566-x | Tables 2,3, Appendix Table 9 및 분석 성능 | 분석 회수/정량한계의 관측 계층 검증 | 우리 오일 추출 회수율/접착: not found |
| Wojdat 2024, https://doi.org/10.3390/ma17235999 | Tables 2,3, Fig. 4,7,9 및 평균·일부 변동 | 동일 처리군의 SFE/기계 강도/거칠기 비교 | 개별 시편 pair 및 교정 불확도: not found |
| Sang 2025, https://doi.org/10.1021/acsomega.5c04758 | HTML 발췌, Table S1 및 접착곡선 위치 | 표면 활성화·손상 분리의 반례 | SFE 단위 검증, 정확한 패널, 개별 raw 및 불확도: not found |

**요청한 완전한 공개 데이터**(동일 시편군에 대해 초기 오염 질량·시간/화학/헹굼량·잔류 질량·SFE·경화 후 접착 및 각 기기의 교정 불확도를 개별 raw ID까지 제공): not found. 위의 처리군 비교를 같은 개별 쿠폰의 대응 회귀로 학습시키지 않는다.

제안 불확도 계층:

$$u_{\rm pred}^2 \simeq J_x\Sigma_xJ_x^\top+J_\beta\Sigma_\beta J_\beta^\top+u_{\rm discrepancy}^2$$

$J_x,J_\beta$는 입력 및 계수에 대한 국소 민감도, $\Sigma$는 각 공분산, $u_{\rm discrepancy}$는 독립 검증으로 추정한 모형 오차이다. 이 표현은 입력과 계수 오차의 교차 공분산이 없는 경우의 1차 근사이며, 상관이 있다면 교차항 추가. 오차 단위는 관측 물리량의 제곱이다. 실제 계기 불확도는 독립된 측정 모델에서 계산한다. 기기 교정 불확도, 동일 지점 반복성, 시편간 편차, 분석 회수율, 영상 디지타이즈 오차를 분리한다. 표준편차와 계측 교정 불확도를 동일시하지 않는다. 기준: JCGM 106:2012 공식 페이지 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; ICH Q2(R2) https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures . 구체적 계산식은 위 계층에 대한 본 보고서의 유도/제안이다.

## 6. 2021–2026 제어·통계·운영과학의 전이: 센서와 제한된 실험 예산

### 6.1 센서가 보는 값은 상태의 일부

2023년 Food and Bioproducts Processing 137, 56–63의 “A fiber-optical fluorescence sensor for in-line determination of cleanliness during CIP processes”는 닫힌 장치 내부 오염 관측을 위한 광섬유 형광 센서를 보고했다(저자 전체 목록은 공개 검색 발췌에서 미확인: not found; DOI https://doi.org/10.1016/j.fbp.2022.10.007 ). 장점은 장치 상태를 간접 관측하는 방식이며, 비형광 오일·색소·광학 산란 등으로 보정이 바뀌는 우리 경우의 계수는 not found. 형광값을 질량으로 바로 치환하지 않는다.

Ji, Lee, Heldman, Kim(2026), Journal of Water Process Engineering, article 111025, https://doi.org/10.1016/j.jwpe.2026.111025 ; https://www.sciencedirect.com/science/article/pii/S2214714426015837 . 초음파 파형 특징과 CatBoost를 활용한 CIP 잔류량 예측 연구이며 출판사 Highlights에 R² 0.882가 보고된다. 전체 연구의 실험별 holdout 분리, 새 오염 종류 외삽 오차, 우리 공정 센서의 성능은 not found. R²는 검증 오차의 mg/m² 단위를 대체하지 않는다.

제안 상태공간 구조:

$$x_{n+1}=F(x_n,u_n;\beta)+w_n,\quad y_n=H(x_n,u_n;\alpha)+v_n.$$

$x$는 질량·준비도·활성화·손상 상태, $u$는 실제 운전 이력, $\beta$는 물리계수, $\alpha$는 센서 보정계수. $w,v$는 각각 상태 및 센서 오차로 단위는 대응 성분과 같다. 물리식에 대한 보정 잔차를 ML로 학습할 수 있으나 비음수, 질량수지, 유효영역을 깨는 보정은 승인하지 않는다. 센서별 $H$를 고정하고 직접 표면량 측정으로 교정한다. 직접 잔류의 근거와 간접 센서 한계: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/validation-cleaning-processes-793 ; 센서 기반 최적화 사례 https://doi.org/10.1016/j.fbp.2023.06.010 ; https://doi.org/10.1016/j.jwpe.2026.111025 .

제안하는 지표 정의:

$$R^2=1-\frac{\sum_{i=1}^N(y_i-\hat y_i)^2}{\sum_{i=1}^N(y_i-\bar y)^2}.$$

$N$은 독립 평가 단위 수, $\bar y$는 평가 관측 평균이며 분모가 0이면 정의하지 않는다. $R^2$가 높아도 제품 합격선 부근의 오차가 작은지는 알 수 없으므로 절대오차·편향·미검출 실패율을 별도로 측정한다. 동일 세정 run의 시간 인접 센서 레코드를 학습/시험에 무작위로 분산시키는 대신 배치·일자·기재 lot 전체 단위로 분할한다(우리 데이터 누수 방지 제안). 근거로 삼은 ML 연구가 이 분할 정책의 우리 공정 성능을 보장하는 것은 아니다.

### 6.2 베이지안 실험설계와 경제적 종료 판단

Bowler, Rodgers, Cook, Watson(2023), Food and Bioproducts Processing 141, 23–35, “Bayesian and ultrasonic sensor aided multi-objective optimisation for sustainable clean-in-place processes”. https://doi.org/10.1016/j.fbp.2023.06.010 ; 대학 공개 저장소 https://nottingham-repository.worktribe.com/output/25393236/bayesian-and-ultrasonic-sensor-aided-multi-objective-optimisation-for-sustainable-clean-in-place-processes .

연구는 경제·탄소·물 소비의 목적을 함께 고려하며 9개 조건 조합 시험 후 목표함수의 98.7–100% 최적화(저자가 비교한 전역 최적 기준)를 보고했다. 기존 방법 대비 목적함수 감소는 0–4.7%, 센서 실시간 적응으로 추가 0–4.8%였다. 이는 해당 비교 및 범위의 결과이며 모든 생산 라인에서 9회면 충분하거나 실물 전역 최적을 보장한다는 뜻은 아니다. 원자료는 요청 제공 방식. 후속 연구의 관련 센서·소비량 결과를 독립적으로 검증한 우리 시스템 자료: not found.

우리의 적용 제안(최적화 계층; 물리 모델과 분리):

$$J(u)=c_V V_f+c_E E+c_C M_{\rm chem}+c_t t+c_{\rm reject}\Pr(\text{reject}\mid u).$$

$c_V$: 원/m³, $V_f$: m³/part, $c_E$: 원/J, $E$: J/part, $c_C$: 원/kg, $M_{\rm chem}$: kg/part의 실제 새 소비량, $c_t$: 원/s, $t$: 장비 점유 s/part, $c_{\rm reject}$: 원/불합격 부품, 확률 무차원. $J$는 원/part. 실제 원가율과 불합격 손실은 해당 공장 장부에서 확보해야 하며 문헌 수치의 전이: not found. CO₂e를 최적화한다면 질량 단위의 별도 목적 또는 명시한 환산가격을 사용한다.

$$\min_{u\in\mathcal U_{\rm validated}}J(u)\quad
\text{s.t. }\Pr(m_{\rm end}>m_{\rm lim}\ \text{or}\ y_{\rm bond}<y_{\min})\le\alpha_{\rm risk}.$$

$m_{\rm lim}$: mg/m², $y_{\min}$: 지정 접착시험 단위, $\alpha_{\rm risk}$: 허용 불량위험. 이것은 제안하는 chance constraint이며 검증된 공동 예측분포가 없으면 확률 보증을 발표하지 않는다. 초기 구현에서는 보수적 구간 제약을 사용하거나 시험 요청을 반환한다. 경제 목표와 제품 요구를 구분하는 근거는 위 Bowler 연구 및 JCGM의 적합성 결정 원칙 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

베이지안 최적화는 검증된 범위에서 다음 실험 후보를 제안하는 역할로 둔다. 시작 DoE로 조성과 기재, 온도, 전단, 시간, 대기시간의 구분이 가능하게 설계하고, 구조/계수 식별을 위한 반복과 독립 검증 몫을 남긴다. 수화 문턱과 실제 제거율이 혼동되면 수화량의 독립 관측을 추가한다. 최대 세정강도만 탐색하지 말고 낮은 세정량에서 센서가 실제 더러운 상태를 검출하는지 시험한다. BO의 목적은 테스트 비용 절감이고, 관측하지 않은 계면 강도나 위험을 보증하는 데 사용하지 않는다. 근거: https://doi.org/10.1016/j.fbp.2023.06.010 ; https://doi.org/10.1016/j.fbp.2026.05.015 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/validation-cleaning-processes-793 .

## 7. (e) 홀드아웃 검증 — 이웃 분야가 추가하는 순서/기재 외삽 검증

### 7.1 공개 재현 후보와 독립 검증의 차이

공개 벤치마크 P1(Fan 2024): 물 25 °C, 스테인리스, 원문의 동일 단백질 부착·열처리 및 평형 수분 조정, 전단 0.84 Pa, 수분 13.4%, 관측 1/5/10/30 min 조건 전체를 하나의 그룹으로 보류하는 교차검증을 제안한다. 관측 출력은 초기 단백질 면밀도 대비 제거율(%), 오차는 pp. 보정은 다른 11조건의 개별 시계열 또는 실측 데이터만 사용한다. Table 1은 회귀 추정치이고 Table 2도 원시 데이터가 아니므로 표의 공개 계수만으로 검증했다고 주장할 수 없다. 세정기에서 전단을 만드는 rpm은 논문의 벤치 장치 조건이며 실제 유량/신수 이력은 공개 확인 not found. 필요한 원시 데이터와 운전 로그를 먼저 확보해야 한다. https://doi.org/10.1111/ijfs.17472 .

이 표의 보류 조건 결과도 이미 공개되어 있다. 따라서 평가자가 독립 신규 데이터를 봉인하지 않는 이상 진정한 블라인드 시험이 아니다. 본 조사에서 실제 P1 회귀·검증은 실행하지 않았다. 예측 숫자, 관측별 오차, 판정: not found. 기존 보고서의 V1 관 유막 시험과는 별개의 흡습성 잔류 모델 검증이다.

### 7.2 신규 검증 P2 — 같은 물·시간을 쓰되 순서가 다른 세정

목표: 총 물량이나 세정시간만 쓰는 모델이 충분한지, 수화 준비도 상태가 실제로 예측력을 추가하는지 판정. Fan의 수화/전단 상호작용(https://doi.org/10.1111/ijfs.17472)과 Cuckston의 팽윤(https://doi.org/10.1016/j.fbp.2021.12.006)에서 동기를 얻은 완전히 새로운 제안이며, 아래 값은 물리계수 실측치 또는 공장 승인 레시피가 아니다.

| 항목 | 고정할 시험 계약(예시) |
|---|---|
| 대상 | SS304 평면, 코팅 대상 면적 0.0100 m², 지정된 물 흡습성 가공 잔류물 한 종류/로트 |
| 초기 부하 | 건조 대상물 100 mg/m² 목표, 실제 초기량은 자매 쿠폰으로 독립 측정, 초기 수화 상태 기록 |
| 물/화학 | 25 °C 신수, 추가 세정제 0, 물 조성 고정 |
| A 이력 | 0–60 s 저전단(0.5 L/min), 60–90 s 고전단(2.0 L/min) |
| B 이력 | 0–30 s 고전단(2.0 L/min), 30–90 s 저전단(0.5 L/min) |
| 종료 | 두 팔 90 s 후 동일 배액·건조; 150 s 시점 동일 분석 |
| 유량 장부 | 각 팔 저전단 0.5 L, 고전단 1.0 L, 총 신수 1.5 L/part(150 L/m²), 액량 계산값 |
| 전단 보정 | 별도 유동 교정으로 각 조건의 실제 $\tau$ 및 공간 분포 확인; 유량 숫자 자체를 Pa로 보지 않음 |
| 검증 출력 | 잔류 건조면밀도 mg/m²; 중간 수화/두께를 별도 관측; 같은 처리군 자매 쿠폰의 물/비극성액 접촉각, SFE, 고정 코팅/경화 후 접착 및 파괴모드 |
| 데이터 봉인 | 시편 및 lot ID 무작위 배정, 날짜/lot 단위 독립 검증, 개별 계측 결과는 평가자 보관 |
| 실측 반복 | 예비 반복으로 측정 분산을 얻고 목표 검정력에 따라 독립 쿠폰 수를 사전 정함. 최소 시편 수의 산업 공통 근거: not found |

예시로 보정용 가상 계수 $a_0=0,\ a_\infty=1,\ t_h=60$ s, $a_c=0.5$로 두고 저전단에서는 제거 없음, 고전단에서도 $a<a_c$이면 제거 없음, 그 이후 $k_{\rm eff}=0.02$ s⁻¹, $m_*=20$ mg/m², 재부착 0이라고 가정한다. $a_c$의 도달시간은 $-60\ln(1-0.5)=41.59$ s이다. A는 고전단 시작 전에 문턱을 넘으므로 30 s 제거; B는 고전단 30 s 동안 문턱에 못 미치므로 제거 없음.

$$\hat m_A=20+80 e^{-0.02\cdot 30}=63.90\ {\rm mg/m^2},\qquad
\hat m_B=100.00\ {\rm mg/m^2}.$$

$$\hat\Delta_{AB}=\hat m_B-\hat m_A=36.10\ {\rm mg/m^2}.$$

동일 $m_*$, $k$와 유량구간만 기억하는 이력 비의존 대조 모델(저전단 $k=0$, 고전단 $k=0.02$ s⁻¹)이라면 A와 B 모두 63.90 mg/m², 차이는 0이다. 이 차이는 위 가상 파라미터의 계산으로서 실험 증거가 아니다. 실제 검증에서는 별도 실험에서 얻은 $a_c,t_h,k,m_*$, 계수 불확도 및 관측모델을 먼저 동결하고 예측을 새로 산출한다. 잔류·접촉각·접착의 실제 독립 시편 결과: not found. 만일 B에서 실제 큰 제거가 나오면 게이트 가정 수정 또는 폐기 대상이다. 오일처럼 수화가 중요하지 않은 경우 차이가 없을 수 있고, 그때는 단순 원문 모델을 유지한다.

### 7.3 판정 계약: 허용오차를 결과보다 먼저 고정

NASA-STD-7009B(2024) 공식 범위는 모델·시뮬레이션 수용 기준을 프로젝트에서 정의하고 적절한 권한으로 승인하는 것을 요구한다. 2026년 NASA-HDBK-7009B는 구현 안내서다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 . 이를 코팅 공정에 대한 법적 표준으로 쓰지 않고 검증 계약의 방법론으로 차용한다. JCGM 106:2012의 적합성 평가도 측정 불확도와 허용범위의 관계를 구분한다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

정의(검증 관측 $y_i$, 예측 $\hat y_i$, 평가 단위 N):

$$e_i=\hat y_i-y_i,\quad {\rm MAE}=\frac{\sum|e_i|}{N},\quad
{\rm RMSE}=\sqrt{\frac{\sum e_i^2}{N}},\quad
{\rm bias}=\frac{\sum e_i}{N}.$$

$$e_\Delta=(\hat m_B-\hat m_A)-(\bar m_B-\bar m_A).$$

$e_\Delta$는 각 팔 독립 쿠폰 평균의 차이에 대한 예측 오차 mg/m². 평균의 공분산을 포함하면 $u_\Delta^2=u_A^2+u_B^2-2\operatorname{cov}(A,B)$이다. 여기에 예측 계수·입력의 불확도를 적절히 결합한다. 접촉각 오차는 °, SFE mJ/m², 실제 접착은 MPa 또는 N/m이며 혼합 총점으로 판정하지 않는다. 이 식들은 지표 정의/분산의 유도이다.

사전 허용오차를 정하는 구체적 방법(제안): 제품 불량을 예방할 필요 최소 잔류/접착 품질 margin을 제품 책임자가 먼저 고정한다. 모델 오차에 배분하는 예산을 margin의 일부로 정하며, 계측 불확도 때문에 margin을 무단 확장하지 않는다. 예를 들어 양산 판단에서 10 mg/m²의 의사결정 여유 중 5 mg/m²를 예측 오차에 허용하기로 사전 합의했다면 $T_m=5$ mg/m², 순서 효과 차이에 대해 별도 $T_\Delta=5$ mg/m²를 정할 수 있다. 이는 예시일 뿐 사용자 제품의 합격 수치 근거는 not found. 독립 반복의 설계는 검증 전에 수행하고, 관측값을 본 뒤 $T$를 정하지 않는다.

판정 제안: 차이의 확장불확도 $U_e$가 확보되어 있을 때 $|e|+U_e\le T$ 합격, $|e|-U_e>T$ 불합격, 나머지는 불확정. 위험에 따른 guard band의 정확한 폭과 포함확률은 사전 정의한다. 이 규칙의 적용이 곧바로 정해진 전역 불량확률을 보장하는 것은 아니다. 한 팔의 결과가 좋아도 차이 예측 및 개별 잔류 허용오차를 모두 통과해야 순서 모형의 추가 가치를 인정한다. 실제 제품의 적합성 승인과 시뮬레이터 예측 오차 검증은 서로 다른 계약이다. 근거: 위 NASA 및 JCGM 공식 범위.

보류 검증 데이터로 재보정한 모델은 새로운 버전을 만들고 신규 외부 검증이 필요하다. 측정 한계 아래 값을 0으로 채우거나 시험 중 누락을 제외해 합격시키지 않는다. 계측기·시편·조건·버전의 누락은 불확정으로 처리한다.

## 8. 우리 엔진에 적용할 최소 구현과 도입 순서

모듈 설계(본 보고서 제안; 문헌 수치 자동 적용이 아님):

| 레벨 | 필요한 상태 및 동작 | 승격 기준 |
|---|---|---|
| L0 직접 제거 | 기존 M126의 오염 성분별 질량수지/헹굼, utility 장부 | 분석 회수 및 직접 잔류 측정, 적합/검증 데이터 분리 |
| L1 준비도 | 수화 $a$, 유효 전단 문턱, 필요할 때 확산 모듈 | P2와 같은 동일 누적 입력·다른 순서의 독립 실험에서 L0 대비 사전 오차 계약 개선 |
| L2 표면 상태 | 활성도 $s$, 손상 $d$, 대기/열노화, 거칠기 등 | 서로 다른 처리량 및 대기시간의 접촉각/SFE 및 실제 접착시험 모두 검증 |
| L3 센서 및 제어 | $H$ 계측 함수, 잔류 추정, DOE/BO, 위험제약 | 새 lot/기재/운전창 홀드아웃, 위험 판정·센서 실패시 보류 확인 |

근거(레벨별 설계 동기): L0 제약 https://doi.org/10.1007/s40199-025-00566-x ; L1 식품 https://doi.org/10.1111/ijfs.17472 ; L2 표면 공학 https://doi.org/10.3390/ma17061402 ; https://doi.org/10.1021/acsomega.5c04758 ; L3 제어 https://doi.org/10.1016/j.fbp.2023.06.010 ; https://doi.org/10.1016/j.jwpe.2026.111025 .

구현 필드: material/soil/chemistry/recipe/face-region ID; oil/soluble/dry-deposit mass; optional hydration state and surface activation/damage; calibrated local shear; fresh/recirculated volume; hold time; observation method and recovery/LOQ; coupon/batch/lot ID; parameter provenance and covariance; validated envelope; downstream coating/cure and failure mode; separate model verification/validation verdict. 각 값의 단위, 출처, measured/fitted/assumed/not found 상태를 보존한다. 공통 상태 포맷을 공유하는 것은 가능하지만 계수 공유는 승인하지 않는다.

수치 검증: 초기와 시간 0 상태 일치, 비음수 질량·유효 상태 범위, 동일 조건에서 시간분할 일치, 문턱 교차 시각 검출, 유량·에너지 장부 보존, 동일 시작 상태에서 저장-복원-재실행 일치, 구역 질량 합과 관측 분모 일치. 이는 수치 구현에 대한 시험이며 실물 정확도 검증이 아니다. 조건 변경 시 기존 물리 모델의 유효영역을 확인하고, 새로운 재료·오염·기기에는 보정 필요 또는 not found를 반환한다.

우선순위: L0 계측 계약을 구현한 뒤 흡습성 잔류에 L1만 선택 활성화한다. 활성화 공정이 있는 라인에서는 L2를 분리 구현한다. L3는 센서 학습자료 및 독립 실측이 생긴 뒤 제한된 실험 후보 탐색에 사용한다. 기존 원문 모델을 모든 케이스에서 복잡한 모델로 교체하지 않는 것이 이번 조사에서 내린 설계 결정이다.

## 9. 최종 판정 및 이번 관점이 바꾸는 것 → 출처

확립된 것은 개별 문헌의 특정 재료·장치·조건에서의 관측과 명시 가정하의 수학적 관계이다. 이웃 분야에서 가져온 결합 상태식은 아직 우리 실물로 검증되지 않았다. 범산업 공통 제거계수, 모든 재료에 대한 접촉각-접착 변환식, 초기 오염부터 후속 접착까지의 개별 쿠폰 공개 통합 자료 및 독립 홀드아웃 실측 결과는 not found. 일부 전문 접근 차단 및 단위/보고 수치 불일치는 위 각 절에 명시했다. 따라서 구현은 조건부 채택, 실물 정확도 승인과 범산업 계수 전이는 보류한다.

| ID | 이번 관점이 우리 경우에 바꾸는 것 | 출처 URL |
|---|---|---|
| AD01 | 분석 회수율과 공정 제거율을 별도 변수로; 미검출을 0으로 저장하지 않음 | https://doi.org/10.1007/s40199-025-00566-x ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures |
| AD02 | rinse 단독 판정 대신 독립 직접 표면 검증을 연결 | https://www.fda.gov/drugs/guidances-drugs/questions-and-answers-current-good-manufacturing-practice-requirements-equipment |
| AD03 | 흡습성 오염에 선택적으로 수화 준비도·전단 문턱·유도시간 추가; logistic 계수 복사 금지 | https://doi.org/10.1111/ijfs.17472 |
| AD04 | 팽윤 두께와 건조 오염질량 분리, 조성·기재별 반응 선택 | https://doi.org/10.1016/j.fbp.2021.12.006 ; https://doi.org/10.1007/s11947-024-03330-2 |
| AD05 | CAD 국소 전단 및 최악 면 잔류 판정, 평균 세정시간만으로 합격 금지 | https://doi.org/10.1016/j.lwt.2026.119936 |
| AD06 | 플라스마 활성화·대기 노화·과처리 손상을 분리; 코팅 전 실제 대기시간 상태 저장 | https://doi.org/10.3390/ma17061402 ; https://doi.org/10.1021/acsomega.5c04758 |
| AD07 | SFE 두 성분, 거칠기, 파괴모드, 접착시험 분모를 별도 저장 | https://doi.org/10.3390/ma17235999 ; https://store.astm.org/standards/d903 ; https://store.astm.org/products-services/standards-and-publications/standards/adhesive-standards.html |
| AD08 | 배터리·전자부품의 접착과 최종 기능을 후속 공정으로 따로 검증 | https://doi.org/10.1021/acsami.3c15971 ; https://doi.org/10.1021/acsomega.5c04758 |
| AD09 | 검증된 운전창 안에서 DoE/BO로 비용·물·시간의 실험 후보 탐색; 영상 완전 제거와 분자막 청정을 구별 | https://doi.org/10.1016/j.fbp.2023.06.010 ; https://doi.org/10.1016/j.fbp.2026.05.015 |
| AD10 | 센서는 물리상태 관측 모델로만 사용; 새 배치·기재에서 재교정 및 독립 검증 | https://doi.org/10.1016/j.jwpe.2026.111025 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/validation-cleaning-processes-793 |
| AD11 | 같은 누적 신수·시간, 다른 순서의 신규 P2 블라인드 시험으로 상태 추가 필요성 판정(제안) | https://doi.org/10.1111/ijfs.17472 ; https://doi.org/10.1016/j.fbp.2021.12.006 |
| AD12 | 제품 허용오차, 측정불확도 및 모델 오차 계약 사전 동결, 영역별 승격 및 보류 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
