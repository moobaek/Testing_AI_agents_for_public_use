---
id: X049-webgpt
question_id: X049
domain: quality-metrology-maintenance
source: webgpt
title: 측정기·작업자 간 반복재현성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #26 — 측정기의 차이를 공정 이상으로 잘못 진단하면 AMS가 불필요한 정비와 조정을 추천할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X049 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X049 연구 보고서 — 실제 공정 변동과 검사 측정시스템의 반복성·재현성 분리

- 작성일: 2026-11-28
- 범위: 제조 시뮬레이터의 연속형 품질특성, 측정시스템 분석(MSA), Gauge Repeatability & Reproducibility(GR&R), 불확도, 독립 기준계측, 검사·정비 개입의 평가.
- 방법: 일반 웹 검색으로 NIST/SEMATECH, ASQ, AIAG, JCGM, 학술 논문, 통계 소프트웨어의 원문·공개 데이터를 조사했다. 공개 실험 데이터의 숫자 재계산과 별도의 합성 Monte Carlo 검증을 실시했다. Deep Research는 사용하지 않았다.
- 근거 구분: **확립** = 명시된 가정 하의 계측·통계 원리 또는 공식 기관 자료; **관행** = 널리 쓰이는 산업 지침 또는 소프트웨어 기본값; **논쟁/제약** = 적용 가정, 대안, 문헌 간 차이; **제안** = TAKT 구현을 위해 이 보고서에서 새로 정한 설계·판정 계약. 제안의 수치는 산업 규격값이 아니다.
- 가정: 우선 연속형 한 가지 측정량(예: 두께 µm, 선폭 nm, 저항률 Ω·cm)을 대상으로 한다. 비파괴 표준 모형에서는 반복 동안 물리적 측정량이 안정적이고 검사 자체가 측정량을 바꾸지 않는다고 가정한다. 작업자 모집단·계측기 모집단의 범위를 미리 지정한다. 불량/양품만 반환되는 검사에는 별도의 속성형 오분류 모형이 필요하다. 시뮬레이터 자체의 원시 로그와 실제 공장의 검증용 데이터는 이번 조사에 제공되지 않았다.

## 0. 결론 및 적용 우선순위

**결론: 물리적 제품 상태와 관측값을 서로 다른 상태로 관리하고, 교차형 random-effects ANOVA로 부품·작업자·부품×작업자·잔차 분산을 분해하는 것을 첫 구현으로 채택한다.** 계측기나 일자도 바뀌면 확장형 혼합모형을 적용한다. 파괴검사는 같은 로트에서 나온 서로 다른 시편을 동일 물체라고 무조건 가정하면 안 된다. 독립적으로 시편 균질성을 확인하거나, 비파괴 참조계측을 함께 사용하며, 식별 불가능한 성분은 추정하지 않는다.

이 결론은 ASQ의 설계 분류, NIST의 측정시스템 특성화, De Mast & Trip(2005)의 파괴검사 연구, Burdick et al.(2003)의 분산성분 연구에 근거한 구현 제안이다.
- https://asq.org/quality-resources/gage-repeatability
- https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
- https://doi.org/10.1080/00224065.2005.11980299
- https://doi.org/10.1080/00224065.2003.11980232

| 우선순위 | 구현 제안 | 독립적으로 검증할 항목 |
|---|---|---|
| P0 | 제품의 실제 특성과 계측기 관측값을 분리 | 검사 정책만 바꿔도 검사 전 물리값은 불변 |
| P0 | 부품×작업자 교차형 ANOVA 및 설계 검사 | 합성 분산성분, 데이터 행 순서 불변성, 교락 거부 |
| P0 | 기준값·교정·체크표준 데이터 관리 | 공통 편향 및 드리프트를 제품 이상으로 잘못 분류하지 않음 |
| P1 | 파괴검사·내포형 및 다계측기/일자 혼합모형 | 로트 내 변동과 계측 잔차의 분리 가능성 확인 |
| P1 | 불확도 및 규격 경계 오분류 위험 | 독립 참조측정과 대조한 오수락·오거부 |
| P2 | 검사·교정·정비 정책의 용량 및 비용 장부 | 실제 품질, 검출 품질, 가용 생산시간, 비용을 별도 비교 |

검증 근거와 한계: 아래 1–8절 및 마지막 권고-출처 표. 위 우선순위는 본 보고서의 결정이다.

## 1. 질문 (1): 검사 전 데이터 계약과 측정시스템의 경계

### 1.1 무엇을 분리해야 하는가

**확립.** ASQ의 제조 GR&R에서 반복성(repeatability)은 동일 작업자가 동일 계측기로 동일 부품의 같은 특성을 반복 측정할 때의 산포이며, 재현성(reproducibility)은 동일한 계측기와 특성에 대해 작업자가 달라졌을 때의 측정 평균 차이에서 생기는 산포다. NIST의 더 넓은 계측 정의는 작업자뿐 아니라 측정 방법, 장치, 장소, 시간 등의 변경을 명시하도록 한다. JCGM VIM의 중간정밀도(intermediate precision)와 재현성 조건은 ASQ의 공장 내 작업자 비교와 범위가 다를 수 있다. 따라서 NIST 사례의 day-to-day 성분을 작업자 성분으로 읽으면 안 된다. 정밀도(precision)가 높아도 편향(bias)이 있으면 참조값과 일치하지 않을 수 있다.
출처: https://asq.org/quality-resources/gage-repeatability ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-d1-terminology ; https://jcgm.bipm.org/vim/en/2.15.html ; https://jcgm.bipm.org/vim/en/2.23.html

**제안.** 제조 시뮬레이터의 인과 경계는 다음과 같다.

```text
재료·공정·설비상태 ──> 제품 실제 특성 X ──> 측정시스템 ──> 관측값 Y ──> 검사판정 ──> 후속 처리
                            │                    ▲
                            │                    │
                            └── 독립 참조측정 R    계측기 상태·작업자·교정·검사방법
                                   │
                                   └── 별도 검증 원장 (정책에는 숨김)
검사/정비 자원예약 ──> 가용시간·대기·처리량
공정설비 정비 ──> 공정설비 상태 ──> 이후 생산품 X
계측기 정비/교정/조정 ──> 계측기 상태 ──> 이후 관측값 Y
```

검사 결과를 제품의 참값으로 덮어쓰지 않는다. 파괴검사의 소모나 비파괴검사로 가정했지만 실제로 표면이 변한 경우에는 명시적인 물리 상태 전이와 자원 소모 이벤트를 기록한다. 이 분리는 위 계측 정의 및 De Mast & Trip의 측정으로 인한 물체 변화 논의를 구현한 제안이다.
출처: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.1080/00224065.2005.11980299

### 1.2 검사 전 가용 정보와 사후 검증 정보의 구별

**제안: 다음 필드를 데이터 계약으로 동결한다.** NIST의 실험 설계는 시편, 작업자, 계측기, 측정 수준, 구성 선택을 요구하며, 교정 체크표준 기록의 예에는 날짜, 계측기, 작업자, 자유도, 환경 등이 포함된다. 그 원칙을 시뮬레이터 데이터로 옮긴 표다. 각 필드는 관측값의 사용 가능 시각과 함께 기록한다.
출처: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc42.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/before-you-start/data-considerations/

| 데이터 묶음 | 검사 요청 시점에 가용한 값 | 측정 후에만 가용한 값 또는 검증 전용 |
|---|---|---|
| Part / specimen | part_id, lot_id, wafer_id, die_id, location_id, product_type, recipe_id, 생산시각, 명목값, LSL/USL, 단위, 표본선정확률 | latent_true_value(시뮬레이터 전용), independent_reference_value 및 참조 불확도, 파괴 여부 결과 |
| Operator | operator_id, 자격/훈련 버전, 예정 교대, 절차 버전, 배정시각 | 실제 작업자, 실제 시작·종료, 절차 이탈, 재측정 이유 |
| Instrument | instrument_id, serial, fixture_id, model, resolution_step, 측정 범위, sensor_channel, 상태/가용 여부 | 실제 사용된 장치·치구·설정, 오류코드, 관측값, 상태로그 |
| Replicate | study_id, cell_id, planned_replicate_id, 독립 재장착 여부, 파괴검사 시 coupon_id | 실제 반복 번호, raw_reading, corrected_reading, 재장착 결과, missing_reason |
| Order / time | planned_order, randomization_seed, block_id, scheduled_time, 예정 환경 | actual_order, timestamp, temperature, humidity, shift, elapsed_since_calibration, 지연 |
| Calibration | calibration_id, 유효한 교정곡선/보정량, uncertainty_budget_id, traceability_id, 기준기의 값·불확도, 교정 날짜와 유효기간 | 검사 후 교정·체크표준 결과, as-found/as-left, 조정·수리 여부 |
| Policy / resource | inspection_plan_version, 검사 비율, 배정 규칙, 정비 일정, 예상 자원점유 | queue_wait, actual_duration, lost_capacity, 처리량, 비용, 재작업/폐기 결과 |
| Reference / intervention | 블라인드 표본 ID, 예정 참조계측·개입 방법만 가용 | 참조값, 독립 참조장치 및 교정 이력, 개입 종류/시점/실제 수행, fault_truth, 평가용 라벨 |

하나의 측정 행은 최소한 (study_id, part_id 또는 lot_id+coupon_id, operator_id, instrument_id, replicate_id, actual_order, timestamp, unit, raw_reading, correction_version, corrected_reading)으로 유일하게 식별한다. 결측은 0으로 대체하지 않는다. 작업자는 참조값·직전 반복값·다른 작업자의 결과를 보지 않도록 하고, 분석 모듈도 검사 전에는 미래의 교정 결과나 실제 불량 라벨을 읽지 못하게 한다. 블라인드의 실현 방법은 프로젝트 설계 제안이며, 측정 순서의 무작위화는 아래 공식 자료에 근거한다.
출처: https://support.minitab.com/en-us/workspace/help-and-how-to/forms/types-of-forms/statistical-analysis/gage-r-r-study/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/before-you-start/data-considerations/ ; https://github.com/cran/qualityTools/blob/master/vignettes/qualityTools.rnw

### 1.3 실제 검사 설계

**관행.** Minitab의 교차형 예제는 공정 변동 범위를 대표하는 10개 부품을 3명의 작업자가 각각 3회 무작위 순서로 측정한다(총 90회). 이를 최초 소형 회귀검증용 설계로 쓰되 충분한 신뢰구간을 보장하는 표준 샘플수로 오해하지 않는다. NIST는 가용 작업자가 적으면 모두 포함하고, 큰 모집단을 대표시키려면 무작위로 L>2명, 계측기 모집단을 대표시키려면 I>3개, 시편은 Q>2개를 택하는 설계를 설명한다. 서로 다른 계측 수준이나 구성은 먼저 제한된 조건에서 조사한다. 두 문헌의 권고는 대상과 목적이 다르다.
출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/before-you-start/example/ ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc42.htm

**제안.** 공정 대표 표본과 규격 경계 스트레스 표본은 구별한다. 여러 로트·교대·설비에 걸쳐 실제 공정에서 추출한 표본으로 part-to-part 모집단 분산을 추정하고, 별도로 규격 한계 인근 및 측정 범위 끝점에서 오분류·편향을 시험한다. 후자를 과대표집했다면 총 GR&R 비율의 분모로 무비판 사용하지 말고 생산 분포에 맞는 가중치나 독립 공정 표준편차를 사용한다. 계측기 한 대에 작업자 한 명이 고정되는 설계에서는 작업자와 계측기를 별도 성분으로 보고하지 않는다.
근거: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/before-you-start/data-considerations/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc42.htm

## 2. 질문 (2): 지배 방정식 — 교차형, 내포형, 확장형 ANOVA

### 2.1 제품 생성과 관측 모델

**확립(가정 조건부).** 두 요인 교차형 random-effects 모형은 다음과 같다. (i=1,...,a) 부품, (j=1,...,b) 작업자, (k=1,...,r) 반복이다.

$$
X_i=\mu+P_i,\qquad Y_{ijk}=X_i+O_j+I_{ij}+e_{ijk}.
$$

$$
P_i\sim N(0,\sigma_P^2),\quad O_j\sim N(0,\sigma_O^2),\quad I_{ij}\sim N(0,\sigma_{PO}^2),\quad e_{ijk}\sim N(0,\sigma_e^2).
$$

여기서 (X_i)는 안정된 부품 실제값(잠재변수), (Y_{ijk})는 보정된 관측값, (mu)는 평균, (P_i)는 부품 효과, (O_j)는 작업자 효과, (I_{ij})는 부품×작업자 상호작용, (e_{ijk})는 반복 잔차다. 모든 효과는 독립이고 평균 0, 분산이 일정하다고 가정한다. 각 효과와 표준편차의 단위는 측정량의 단위 U(예: µm), 분산의 단위는 U². 정규성은 전통적 F 검정/정규 우도 기반 추론 가정이며, 독립성·2차 모멘트만으로 아래 기대 평균제곱 유도가 가능하다. 동일 부품을 다시 측정할 때 부품 효과를 새로 뽑지 않고, 동일 작업자·부품 조합의 상호작용도 유지한다.
출처: https://itl.nist.gov/div898/handbook/ppc/section2/ppc232.htm ; https://doi.org/10.1080/00401706.1999.10485669 ; https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf (De Mast & Trip, 2005, Table 1).

### 2.2 교차형 균형 ANOVA: 계산식과 자유도

(\bar y_{i..}), (\bar y_{.j.}), (\bar y_{ij.}), (\bar y_{...})는 각각 부품 평균, 작업자 평균, 셀 평균, 전체 평균이다. 점은 해당 첨자 평균을 뜻한다. 완전 균형 설계의 관측수 (N=abr).

| 변동원 | 제곱합 SS | 자유도 df | 기대 평균제곱 E[MS] |
|---|---|---|---|
| 부품 P | $br\sum_i(\bar y_{i..}-\bar y_{...})^2$ | a−1 | $\sigma_e^2+r\sigma_{PO}^2+br\sigma_P^2$ |
| 작업자 O | $ar\sum_j(\bar y_{.j.}-\bar y_{...})^2$ | b−1 | $\sigma_e^2+r\sigma_{PO}^2+ar\sigma_O^2$ |
| P×O | $r\sum_{ij}(\bar y_{ij.}-\bar y_{i..}-\bar y_{.j.}+\bar y_{...})^2$ | (a−1)(b−1) | $\sigma_e^2+r\sigma_{PO}^2$ |
| 반복 잔차 e | $\sum_{ijk}(y_{ijk}-\bar y_{ij.})^2$ | ab(r−1) | $\sigma_e^2$ |
| 전체 | $\sum_{ijk}(y_{ijk}-\bar y_{...})^2$ | abr−1 | 해당 없음 |

MS=SS/df, SS와 MS의 단위는 U²이다. 기대 MS를 관측 MS로 치환하는 모멘트 추정량:

$$
\widehat\sigma_e^2=MS_e,\quad
\widehat\sigma_{PO}^2=(MS_{PO}-MS_e)/r,
$$
$$
\widehat\sigma_O^2=(MS_O-MS_{PO})/(ar),\quad
\widehat\sigma_P^2=(MS_P-MS_{PO})/(br).
$$

두 random 요인의 F 검정에서 (F_P=MS_P/MS_{PO}), (F_O=MS_O/MS_{PO}), (F_{PO}=MS_{PO}/MS_e)이다. 전체 모형의 주효과에 잔차 MS를 일률적으로 분모로 쓰면 안 된다. (a,b,r\ge 2)이고 모든 셀이 관측되어야 이 균형식으로 상호작용까지 분리 가능하다.

출처: De Mast, J. & Trip, A. (2005), Journal of Quality Technology 37(1), 40–49, Table 1, https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ ; https://itl.nist.gov/div898/handbook/ppc/section2/ppc232.htm

**관행과 제약.** Minitab은 음수 분산성분을 출력상 0으로 놓으며 기본적으로 상호작용의 p값이 0.05 이상인 경우 축약 모형을 제시한다. 축약을 선택하면 잔차와 상호작용 SS/df를 각각 합친 뒤 (MS_{e,*}=(SS_e+SS_{PO})/(df_e+df_{PO}))로 다시 계산한다. 그 후 (widehat\sigma_O^2=(MS_O-MS_{e,*})/(ar)), (widehat\sigma_P^2=(MS_P-MS_{e,*})/(br)), (widehat\sigma_e^2=MS_{e,*})를 사용한다. 음수 모멘트 추정값은 유한 표본에서 가능하며 분산 자체가 음수라는 뜻이 아니다. p값 비유의성도 상호작용 부재를 증명하지 않는다.
출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/perform-the-analysis/enter-your-data/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ ; https://doi.org/10.1080/00401706.1999.10485669

**제안.** 원시 음수 추정값, 비음수 제약 적용값, 모형 선택 사유, 신뢰구간을 모두 저장한다. 완전 모형을 기본 진단으로 유지하고, 축약 모형은 사전에 정한 규칙에 따라 비교한다. (r=1)이면 상호작용과 반복 잔차의 분리가 불가능하므로 별도 분산성분으로 보고하지 않는다.

### 2.3 내포형(nested) ANOVA: 부품이 작업자 안에 내포

각 작업자 (j)가 독자적인 (a)개 부품(총 ab개)을 (r)회 반복 측정하는 균형 설계:

$$
Y_{jik}=\mu+O_j+P_{i(j)}+e_{jik}.
$$

(P_{i(j)})는 작업자 j에 배정된 부품의 효과다. 서로 다른 작업자에게 배정된 부품이 동일 모집단에서 무작위 추출되었다는 조건이 중요하다. (\bar y_{j..})는 작업자 평균, (\bar y_{ji.})는 해당 부품 평균이다.

| 변동원 | SS | df | E[MS] |
|---|---|---|---|
| 작업자 | $ar\sum_j(\bar y_{j..}-\bar y_{...})^2$ | b−1 | $\sigma_e^2+r\sigma_{P(O)}^2+ar\sigma_O^2$ |
| 부품(작업자) | $r\sum_{ji}(\bar y_{ji.}-\bar y_{j..})^2$ | b(a−1) | $\sigma_e^2+r\sigma_{P(O)}^2$ |
| 잔차 | $\sum_{jik}(y_{jik}-\bar y_{ji.})^2$ | ab(r−1) | $\sigma_e^2$ |

$$
\widehat\sigma_e^2=MS_e,\quad
\widehat\sigma_{P(O)}^2=(MS_{P(O)}-MS_e)/r,\quad
\widehat\sigma_O^2=(MS_O-MS_{P(O)})/(ar).
$$

(F_O=MS_O/MS_{P(O)}), (F_{P(O)}=MS_{P(O)}/MS_e). 각 작업자가 여러 부품을 무작위 배정받고 각 부품 효과를 구분할 반복이 있는 경우, 위 모형에서는 부품과 작업자의 **분산성분**을 식별할 수 있다. 그러나 동일 부품에 대해 작업자를 바꾸지 않으므로 부품×작업자 상호작용은 별도로 식별하지 못하며, 서로 다른 작업자의 부품 분포가 다를 때 작업자 효과를 인과적으로 해석할 수 없다.
출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/methods-and-formulas/anova-table/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/methods-and-formulas/gage-r-r-table/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/before-you-start/data-considerations/

### 2.4 계측기·시간을 포함한 확장형 혼합모형

**제안.** 동일 작업자와 여러 장치의 차이를 평가하려면 장치 요인을 별도로 교차시키거나 연결 설계를 사용한다. 예:

$$
Y_{ijgkt}=X_i+\beta_0+\beta_1(X_i-x_0)+O_j+G_g+I_{ij}+J_{ig}+K_{jg}+D_t+e_{ijgkt}.
$$

- (g): 계측기 ID; (t): 일/교대/교정 epoch; (G_g): 계측기 효과; (I,J,K): 부품×작업자, 부품×계측기, 작업자×계측기 상호작용; (D_t): 시간 효과.
- (eta_0): 가산 편향(U), (eta_1): 선형 감도 오차(무차원), (x_0): 중심 참조값(U). 편향 계수는 독립 참조값을 이용해 식별한다. 모든 상호작용을 자동으로 넣기보다 실험 목적·자유도와 식별 가능성에 따라 동결한다. 일별 드리프트가 구조적이면 시간함수 또는 상태공간 모형으로 교체한다.
- 작업자와 계측기 등이 실제 사용 모집단에서 무작위로 추출되었다면 random effect, 비교할 특정 고정 계측기 세 대만 관심이면 fixed effect를 사용할 수 있다. 고정 효과의 계수를 임의로 모집단 분산으로 해석하지 않는다.

일반 선형 혼합모형:
$$
\mathbf y=\mathbf X\boldsymbol\beta+\sum_h\mathbf Z_h\mathbf u_h+\mathbf e,
\quad \operatorname{Cov}(\mathbf y)=\sum_h\sigma_h^2\mathbf Z_h\mathbf Z_h^T+\mathbf R.
$$
여기서 (mathbf X)는 고정효과 설계행렬, (mathbf Z_h)는 요인 h의 지시행렬, (mathbf R)은 잔차 공분산(등분산 독립이면 (sigma_e^2\mathbf I)). 불균형이나 결측의 경우 REML(제한최대우도) 등 혼합모형으로 적합한다. 결측 메커니즘을 기록하고 결과와 연관된 결측은 별도 민감도 분석을 한다.
출처: https://asq.org/quality-resources/gage-repeatability ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/methods-and-formulas/methods-and-formulas/ ; https://www.statsmodels.org/stable/mixed_linear.html ; https://www.statsmodels.org/v0.13.5/examples/notebooks/generated/variance_components.html

### 2.5 GR&R 지표: 분모를 반드시 명시

교차형 기본 모형:

$$
\sigma_{rep}^2=\sigma_e^2,\quad
\sigma_{reprod}^2=\sigma_O^2+\sigma_{PO}^2,
$$
$$
\sigma_{GRR}^2=\sigma_{rep}^2+\sigma_{reprod}^2,
\quad \sigma_{TV}^2=\sigma_P^2+\sigma_{GRR}^2.
$$

모든 분산은 U², 표준편차는 U, 비율은 %. 아래 지표는 동일 범위와 모집단을 사용했을 때의 정의이며, 각 기호는 추정값으로 계산한다. (k_s)는 study variation 배수(일반 기본 6), (W=USL-LSL>0)는 양측 공차폭(U), (sigma_{hist})는 독립 역사적 총 공정 표준편차(U)로 어떤 변동을 포함하는지 명시해야 한다.

| 명칭 | 정의 | 분모 / 해석 |
|---|---|---|
| %Contribution | $100\sigma_{GRR}^2/\sigma_{TV}^2$ | 총 분산. 서로 배타적인 성분의 기여율 합은 100% |
| %StudyVar (%SV) | $100\sigma_{GRR}/\sigma_{TV}$ | 총 표준편차(또는 동일 배수의 폭). 분산 기여율과 다름 |
| Study Variation | $k_s\sigma_{GRR}$ | 분모 없음, U |
| %Tolerance (P/T) | $100k_s\sigma_{GRR}/W$ | 양측 규격 공차폭, 공차 없는 경우 not applicable |
| %Process | $100\sigma_{GRR}/\sigma_{hist}$ | 독립 역사적 총 표준편차. 표본과 모집단을 구분 |
| ndc | $\max(1,\lfloor 1.41\sigma_P/\sigma_{GRR}\rfloor)$ | 구별 가능한 범주의 근사 개수. GRR=0이면 이상적 극한/분모 0 별도 처리 |
| ICC(여기서 제품 공유 상관) | $\sigma_P^2/\sigma_{TV}^2$ | 서로 다른 독립 작업자·오차로 같은 제품을 측정하는 모형에서 제품 성분 비율; 공통 계측기 등 추가 공유효과가 있으면 상관 정의 변경 |

%SV와 %Contribution의 변환: 같은 총분산을 분모로 쓰면 (%Contribution=(%SV)^2/100). 10% SV는 1% 분산 기여율이고, 30% SV는 9% 분산 기여율이다. %Tolerance는 공차폭이 분모라서 이 변환의 대상이 아니다.
출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/using-the-number-of-distinct-categories-in-a-gage-r-r-study/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/

**예(보고서 자체 계산, 실제 공정 수치 아님).** 제품 SD=3, 작업자 SD=1, 상호작용 SD=0.5, 반복 SD=0.8 (모두 U). 분산 9,1,0.25,0.64(U²). GRR 분산=1.89, 총분산=10.89, GRR SD=1.3748, 총 SD=3.3, %Contribution=17.36%, %SV=41.66%, ndc=3. 공차폭을 20 U로 가정하면 %Tolerance=41.24%. 동일 계측 성능에서 공정이 더 균일해지면 %SV는 악화할 수 있으므로 제품 실제 품질 개선과 GR&R 상대비율은 구별한다(위 식의 직접적인 결과).

## 3. 질문 (2) 추가: 교정, 편향, 불확도

### 3.1 독립 참조측정

**확립.** VIM 2.39에서 교정은 지정된 조건에서 표준의 값과 불확도, 기기 지시값과 불확도의 관계를 세우고 이를 측정결과 산출에 사용하는 절차다. 교정(calibration), 조정(adjustment), 검증(verification)은 같은 행동이 아니다. NIST의 체크표준은 장기 편향과 변동을 감시하기 위한 반복 가능한 참조 데이터이며, 실제 작업 시편과 재질·기하가 유사하고 안정적이어야 한다.
출처: https://jcgm.bipm.org/vim/en/2.39.html ; https://itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm

**제안.** 독립 기준 측정값 (R_i=X_i+b_R+e_{Ri})를 기록하되 참값과 동일하다고 하지 않는다. 참조 측정의 보정 후 불확도 (u_R)와 검사기 불확도 (u_Y)가 독립이라면 비교차 (Delta_i=Y_i-R_i)의 표준불확도는 (sqrt{u_Y^2+u_R^2}). 공유 교정 기준에 의해 상관이 있으면 분산은 (u_Y^2+u_R^2-2\operatorname{Cov}(Y,R))가 된다. 물리량의 정의나 측정 위치가 다르면 동일한 측정량 비교가 아니므로 별도 방법차 모형이 필요하다. 공통 편향은 반복 측정만으로는 제품 평균과 분리할 수 없다.
출처: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-d4-measurand-defined-measurement-method ; https://www.nist.gov/publications/careful-consideration-calibration-concept-0

교정 곡선의 예: (Y_{raw}=\alpha+\gamma X+e), (\widehat X=(Y_{raw}-\widehat\alpha)/\widehat\gamma). (alpha)의 단위 U, (gamma)는 무차원(동일 단위일 때). 여러 참조 수준과 반복으로 절편·기울기·잔차를 추정하고, 보정계수 공분산과 참조 불확도를 전파한다. 하나의 참조 수준으로 선형성까지 검증하지 않는다. 편향·히스테리시스·드리프트·분해능을 GR&R 산포와 별개로 보관한다.
근거: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

### 3.2 합성 표준불확도 및 확장불확도

Taylor & Kuyatt, NIST Technical Note 1297(1994), NIST의 가이드에 따른 1차 전파식. (q=f(z_1,...,z_m)), (c_i=\partial f/\partial z_i)는 감도계수, (u(z_i))는 입력 표준불확도, (u(z_i,z_j))는 공분산:

$$
u_c^2(q)=\sum_{i=1}^{m}c_i^2u^2(z_i)+2\sum_{i<j}c_ic_j u(z_i,z_j),\qquad U_{exp}=k u_c(q).
$$

결과의 단위를 U라고 하면 (u_c,U_{exp})는 U, 분산은 U², k는 무차원 포함인자. Type A는 통계적 데이터 평가, Type B는 교정성적서·제조사 정보 등 다른 정보에 의한 평가를 뜻한다(단순히 랜덤/계통 오차 구분과 같지 않음). 편향의 유효한 보정과 그 보정 불확도를 반영한다. 서로 독립인 균일한 반올림 오차가 ([-\Delta/2,\Delta/2])이고 (Delta)가 표시 최소 간격이라면 적분으로 (u_{resolution}=\Delta/\sqrt{12})이다. 최대 절대오차 한계가 (d)라면 (d/\sqrt{3}). NIST §2.4.6의 resolution 식 (delta/\sqrt3)는 해당 문헌 정의에 따라 사용하며 표시 간격과 반폭을 혼동하지 않는다. 이미 반복성에 같은 효과가 포함되면 중복 합산하지 않는다.
출처: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm

독립인 각 성분의 자유도 (
u_i)가 알려진 경우 Welch–Satterthwaite 근사:
$$
\nu_{eff}=\frac{u_c^4}{\sum_i c_i^4 u_i^4/\nu_i},\qquad k=t_{1-\alpha/2,\nu_{eff}}.
$$
이는 일정 조건에서의 근사이며 작은 자유도에서는 k=2를 무조건 채택하지 않는다. 제품 간 분산 (sigma_P^2)는 고정된 단일 제품의 측정 불확도에 통째로 넣지 않는다. 불확도와 제품 분포는 서로 다른 질문에 답한다.
출처: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-b-coverage-factors ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm

동일 작업자·계측기·부품의 r회 평균에 대해, 해당 효과들을 모집단에서 임의 추출된 것으로 보는 경우 (\operatorname{Var}(\bar Y-X)=\sigma_O^2+\sigma_{PO}^2+\sigma_e^2/r) (추가 편향·교정 항 제외). 작업자 및 상호작용은 반복 횟수만으로 감소하지 않는다. 한 부품을 여러 독립 작업자 b명이 r회씩 측정하면 모형상 (sigma_O^2/b+sigma_{PO}^2/b+sigma_e^2/(br)). 이 식은 독립 효과와 균형 설계에서 직접 유도한 것이다.
근거: https://doi.org/10.1080/00401706.1999.10485669 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm

## 4. 질문 (3): 허용 관행, 파괴검사 및 비일정 오차

### 4.1 산업계 GR&R 허용 관행

AIAG, Measurement Systems Analysis Reference Manual, 4th edition, 2010(Chrysler, Ford, General Motors Supplier Quality Requirements Task Force), 공식 판매 페이지:
https://www.aiag.org/training-and-resources/manuals/details/MSA-4
공식 배포 정보의 발행월(2010-06): https://www.aiag.org/international/korea

**관행(원문 유료 제한 명시).** 다음 수치는 AIAG 지침을 명시적으로 인용하는 Minitab 공식 공개 문서에서 확인했다. AIAG 4판 본문 해당 페이지의 직접 대조는 **not found**(판매 페이지 공개, 본문 미확보). 따라서 AIAG 원문 직접 인용이 아니라 Minitab의 지침 설명이다.

| %StudyVar / 적절히 정의한 %Tolerance·%Process | 같은 총분산 분모 기준 %Contribution | 보고된 평가 |
|---|---:|---|
| 10% 미만 | 1% 미만 | 허용 |
| 10–30% | 1–9% | 사용목적, 장치·수리 비용 등에 따라 조건부 |
| 30% 초과 | 9% 초과 | 개선 필요 |
| ndc ≥ 5 | — | 분류능력에 대한 별도 관행 |

정확한 10%, 30% 경계는 위 표의 중간 범위로 처리하는 구현 제안을 사용한다. 분산기여율 열은 %SV의 동일 분모 변환에 한한다. 공차 대비 비율과 공정 대비 비율은 목적별로 판단한다.
출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/using-the-number-of-distinct-categories-in-a-gage-r-r-study/

**논쟁/제약.** 이 지침은 자연법칙도 보편적 허용 불확도도 아니다. Vardeman & VanValkenburg(1999), Technometrics 41(3), 202–211은 전통적 GR&R 일부 관행을 이원 random-effects 모형과 비교해 개선 필요성을 지적했다. Burdick, Borror & Montgomery(2003), Journal of Quality Technology 35(4), 342–354는 분산성분과 점·구간 추정을 다룬다. Minitab은 Wheeler의 EMP도 별도 방법으로 설명한다. 이번 보고서는 해당 두 논문의 공개 초록·서지 범위에서 근거를 취하며 유료 본문 세부 비교는 not found. 비정규·비등분산·편향·규격경계 불량의 실제 판정 위험은 한 개의 %GRR 값만으로 보장되지 않는다.
출처: https://doi.org/10.1080/00401706.1999.10485669 ; https://doi.org/10.1080/00224065.2003.11980232 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/

### 4.2 파괴검사: 같은 로트와 같은 물체는 다르다

**확립 및 제약.** De Mast, Jeroen & Trip, Albert (2005), *Gauge R&R Studies for Destructive Measurements*, Journal of Quality Technology 37(1), 40–49. 측정 과정이 물체를 바꾸거나 참값이 시간에 따라 바뀌면 통상적인 반복 측정은 불가능하거나 측정 산포를 과대추정할 수 있다. 논문의 공개 저자 PDF 본문은 균질한 물체, 패턴화된 물체 변동의 보정, 다른 비파괴 측정법, 참값을 아는 기준 물체 등 식별을 개선할 조건을 제시하며, 균질성 등의 가정이 전혀 정당화되지 않는 경우 교락을 해결하는 통계적 묘책은 없다고 결론짓는다. ASQ도 파괴시험에 내포형 설계를 사용할 때 로트 균질성을 핵심 전제로 설명한다.
출처: https://doi.org/10.1080/00224065.2005.11980299 ; https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf ; https://asq.org/quality-resources/gage-repeatability ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/interpret-the-results/key-results/

같은 lot (ell)의 서로 다른 coupon (k)를 작업자 (j)가 하나씩 파괴 측정하는 예:
$$
X_{\ell jk}=\mu+L_\ell+C_{\ell jk},\quad
Y_{\ell jk}=X_{\ell jk}+O_j+I_{\ell j}+e_{\ell jk}.
$$
(L_\ell) 로트효과, (C_{\ell jk}) 실제 시편 간 변동. 독립이고 한 시편당 1회라면 셀 내 잔차의 분산은 (sigma_C^2+sigma_e^2). 관측된 합만으로 두 분산을 유일하게 식별할 수 없다. 이때 각 성분을 별도로 반환하는 구현은 잘못이다. (sigma_C^2)에 대해 독립 자료가 없다면 'combined within-lot + measurement residual', 'not identifiable'을 반환한다. 시편 균질성을 가정하면 상한/혼합 추정이라는 제한을 명시한다.

| 상황 | 권장 설계(제안) | 식별 한계 |
|---|---|---|
| 동일 부품을 실제로 반복할 수 있음 | 부품×작업자 교차형 | 상호작용과 잔차를 분리 |
| 한 작업자가 여러 부품을 각각 반복할 수 있음 | 내포형 | 부품×작업자 상호작용 분리 불가 |
| 파괴시험, 로트 내 시편 균질성 검증됨 | lot×operator 교차, 셀마다 다른 coupon, 또는 조건부 내포형 | 로트 내 남은 이질성은 잔차에 포함 |
| 파괴시험, 로트 내 변동이 알려져 있지 않음 | 독립 비파괴 참조 또는 알려진 표준 시편과 병행 | 순수 gauge 잔차 not identifiable |
| 동적 사건이라 재측정 불가 | 동시 다중 계측, 동기화된 독립 참조 | 공유 오차와 장치의 상호의존은 추가 확인 |

Awad, M., Erdmann, T. P., Shanshal, Y., & Barth, B. (2009), *A Measurement System Analysis Approach for Hard-to-Repeat Events*, Quality Engineering 21(3), 300–305: 공개 초록은 시간적으로 변하는 사건을 여러 계측기로 동시에 관측하는 대안을 설명한다. 본문 접속 403으로 세부 추정식은 not found. 이 대안은 시뮬레이터의 동시 참조관측 설계에 대한 근거이며 모든 파괴검사에 일반화하지 않는다.
출처: https://doi.org/10.1080/08982110902852344 ; https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf

### 4.3 비일정 오차(heteroscedasticity), 시간상관, 분해능

**확립.** NIST는 반복성 표준편차를 시편·장치·일자별로 그래프로 검토하고, 장치별 정밀도가 다르면 별도의 표준편차를 사용할 것을 권한다. 체크표준을 시간에 따라 관찰하면 짧은 반복으로 알 수 없는 변화도 조사할 수 있다.
출처: https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc43.htm ; https://itl.nist.gov/div898/handbook/mpc/section4/mpc442.htm

**제안.** 오차가 측정량이나 계측 조건에 따라 변하면 다음 중 하나를 사전 지정하고 검증한다.
$$
e_{ijgkt}\mid X_i,z_{g,t}\sim N(0,\sigma_e^2(X_i,z_{g,t})),\qquad
\sigma_e^2(x,z)=a_0(z)^2+a_1(z)^2(x-x_0)^2.
$$
(a_0)는 U, (a_1)은 무차원, (z)는 계측기 상태·환경·측정 범위 조건. 이 분산함수는 본 보고서의 후보이며 문헌에서 해당 공장에 보편적으로 검증된 계수라는 뜻이 아니다. 로그 변환은 양수 측정량에 대한 비례 오차가 타당한 경우의 대안이다. 물리 원래 단위와 변환 후 단위의 지표를 섞지 않는다. 분해능에 의해 값이 양자화되면 (Y_{display}=\Delta\operatorname{round}(Y_{analog}/\Delta))를 적용할 수 있다. drift는 체크표준으로 별도 추정하고, 잔차가 자기상관하면 독립 반복수 r로 취급하지 않는다. 장치별/범위별 잔차·잔차 대 적합값·순서 그래프, 분산함수의 외부 검증을 요구한다.

**논쟁/제약.** 단일 pooled GR&R은 혼합 모집단의 한 요약일 뿐 모든 측정 범위의 성능을 보장하지 않는다. 시뮬레이터용 공정별 (a_0,a_1), 드리프트 계수, 자기상관 계수, 계측기별 보편 허용값은 **not found**. 반드시 실제 교정 및 반복시험으로 보정한다. 이 설계의 근거: https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://www.statsmodels.org/stable/mixed_linear.html (일반 혼합모형; 이 자료가 모든 비등분산 구조 구현을 보장하지는 않음).

### 4.4 규격 경계에서의 검사 오류

**확립(조건부) 및 제안.** (Y|X=x\sim N(x+b(x),s^2(x)))이고 검사에서 (L\le Y\le H)이면 양품이라 한다. (Phi)는 표준정규 CDF, (L,H)는 LSL/USL(U), (b(x))와 (s(x)>0)는 편향과 조건부 SD(U). 그러면
$$
p_A(x)=\Phi((H-x-b(x))/s(x))-\Phi((L-x-b(x))/s(x)).
$$
실제 양품 비율을 (pi=P(L\le X\le H))라 하고 (f_X(x))를 제품 특성 밀도라 하면,
$$
P(\text{오수락})=\int_{x\notin[L,H]}p_A(x)f_X(x)dx,
$$
$$
P(\text{오거부})=\int_{L}^{H}(1-p_A(x))f_X(x)dx.
$$
위 두 식은 전체 생산품 또는 평가 표본을 분모로 한 공동확률이다. 실제 불량 중 오수락률은 첫 식을 (1-\pi)로, 실제 양품 중 오거부율은 둘째 식을 (pi)로 나눈다(분모가 0이면 정의 불가). 검사 대상으로 선택된 모집단과 전체 생산 모집단을 별도 기록한다. 규격 경계에 가까운 부품에 대해 참조 재측정 또는 guard band를 사용할 수 있으나 공차·사용자 위험·생산자 위험에 따라 판정 규칙을 사전 지정한다.
근거: Burdick, R. K., Park, Y.-J., Montgomery, D. C., & Borror, C. M. (2005), *Confidence Intervals for Misclassification Rates in a Gauge R&R Study*, Journal of Quality Technology 37(4), 294–303, https://doi.org/10.1080/00224065.2005.11980332 (공개 초록 확인; 위 적분은 정규 조건부 모형에서 본 보고서가 직접 유도). https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/methods-and-formulas/methods-and-formulas/

## 5. 질문 (4): 공개 NIST·ASQ·AIAG 데이터와 코드

### 5.1 NIST/SEMATECH 공식 웨이퍼 저항률 사례

Croarkin, Carroll M. (2003), NIST/SEMATECH Engineering Statistics Handbook, Chapter 2: Measurement Process Characterization. 공식 서지: https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process
원문 §2.4: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
사례 §2.6.1: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm

**실제 계측 데이터(반복 원측정값이 아닌 일별 요약값).** 실리콘 웨이퍼 저항률(Ω·cm)을 4-point probe로 측정. 대상은 wafer 138–142, probe 1, 281, 283, 2062, 2362. 각 조합에서 중심부 6회 측정, 6회 측정 occasion, 두 run(약 한 달 간격). 총 5×5×6×2=300 요약행, 명목상 1,800 개별 읽기를 요약한다. 공개 파일은 각 6개 값의 평균과 표준편차, run, wafer, probe, 월, 일, 작업자 코드, 온도를 제공한다. 같은 날짜에 여러 occasion이 있는 경우가 있어 날짜만으로 합치면 안 된다. NIST는 이 연구에서 작업자 효과를 주요 요인으로 다루지 않았다. 원측정 1,800개 각각의 값, 무작위 순서의 원장, 절대 참값 및 개별 작업자 분산의 독립 검증은 **not found**.
출처: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm ; https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT

| 파일 및 사례 | 공개 내용 / 사용법 | 직접 URL |
|---|---|---|
| MPC61.DAT | 300개 일별/occasion 평균 및 반복 SD. 계측기, 시간 변동 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT |
| MPC61A.DAT | 웨이퍼 평균 대비 probe 차이 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61A.DAT |
| MPC61B.DAT | probe 평균 차이의 분석용 자료 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61B.DAT |
| MPC536.DAT | wiring 구성 차이 분석 | https://www.itl.nist.gov/div898/handbook/datasets/MPC536.DAT |
| MPC62.DAT | check standard 137, probe 2362의 반복요약, 시각·환경·작업자 등; 장기 감시 | https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT |
| Dataplot macros | 원본 재분석 명령 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc617.htm |
| 전체 공개 데이터 목록 | ASCII 파일 및 ZIP 다운로드 | https://www.itl.nist.gov/div898/handbook/datasets.htm |

파일 목록·의미의 근거는 NIST 데이터 카탈로그와 해당 데이터 헤더. MPC61과 MPC62의 본문을 열어 확인했다. 나머지 파일의 모든 행을 검산하지 않았다. Dataplot 매크로의 열 이름 hum과 MPC61 데이터 헤더의 Temperature가 상이하므로 헤더 기준 온도로 관리하고, 습도로 확정하지 않는다.
출처: https://www.itl.nist.gov/div898/handbook/datasets.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc617.htm

### 5.2 NIST의 시간 내포형 모형과 불확도 공식

NIST는 run (ell=1,...,L), day/occasion (k=1,...,K), short repeat (j=1,...,J)의 3층 설계에서 짧은 반복·일별·장기 변동을 구분한다. 고정된 체크표준 q에 대한 모형:

$$
Y_{q\ell kj}=\mu_q+A_{q\ell}+B_{q\ell k}+e_{q\ell kj}.
$$
(A,B,e)는 각각 run, day, 반복 효과. NIST의 pooling처럼 각 체크표준 내에서 분산을 추정하고 공통 분산으로 풀링한다고 가정한다(실제 모든 웨이퍼에 공유되는 run 효과가 있으면 별도 상관 모형이 필요).

(s_1^2): 반복 그룹 내 표본분산의 자유도 가중 평균(동일 J이면 단순 평균). (s_2^2): 각 run·wafer 내 일별 평균의 표본분산을 pooling. (s_3^2): 각 wafer 내 run 평균의 표본분산을 pooling. 각 표준편차 단위 Ω·cm, 분산 단위 (Ω·cm)².
$$
\widehat\sigma_e^2=s_1^2,\quad
\widehat\sigma_{day}^2=s_2^2-s_1^2/J,\quad
\widehat\sigma_{run}^2=s_3^2-s_2^2/K.
$$
단일 측정의 시간 성분 SD:
$$
s_R=\sqrt{s_3^2+(K-1)s_2^2/K+(J-1)s_1^2/J}.
$$
하루·한 run 안에서 N회 독립 반복의 평균이면 (s=\sqrt{\sigma_{run}^2+\sigma_{day}^2+\sigma_e^2/N}). 이 사례는 N=J=6이므로 (s^2=s_3^2+5s_2^2/6). 반복을 평균해도 일·run 변동이 사라지지 않는다.
출처: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc44.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc631.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm

### 5.3 NIST 실제 공개 데이터 재계산 결과와 문헌 불일치

이번 채팅에서 NIST 원문 MPC61.DAT 중 probe 2362의 2×5×6=60개 평균·표준편차 쌍을 웹에 표시된 값에서 전사하고 NumPy로 재계산했다. 파일의 직접 컨테이너 다운로드는 실패했으므로 다운로드 파일 전체에 대한 자동 파싱을 실행했다는 주장은 하지 않는다. 아래 결과는 웹에서 읽은 공개 수치의 독립 계산이다. 표준편차의 소수점 오차 가능성은 아래 코드로 다시 확인할 수 있다.
출처: https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm

| 값 (SD, Ω·cm) | 본 보고서 계산 | NIST §2.6.1.2 | NIST §2.6.3.2 |
|---|---:|---:|---:|
| run 1 pooled s1 | 0.067509 | 0.0658 | — |
| run 2 pooled s1 | 0.077857 | 0.0758 | — |
| s1 전체, df=300 | 0.072867 | 0.0710 | 0.0729 |
| s2, df=50 | 0.036168 | 0.0362 | 0.0362 |
| s3, df=5 | 0.019645 | 0.0197 | 0.0197 |
| day 순수 성분 SD | 0.020572 | — | 0.0217 |
| run 순수 성분 SD | 0.012958 | — | 0.0130 |

재계산된 분산성분: 반복 0.00530956, day 0.000423215, run 0.000167912 (Ω·cm)². 단일 측정의 시간 성분 표준편차=0.076816 Ω·cm. 하루 6회 평균의 시간 성분=0.038419 Ω·cm. NIST의 probe #2362 상대 편향 보정 불확도 항 (0.0162^2/10)을 더하면 (u=0.0387595) Ω·cm로 NIST 보고 0.0388과 반올림 일치한다. NIST는 유효 자유도 42, 포함인자 2.018, 확장불확도 0.078 Ω·cm를 보고한다. 이 수치는 해당 연구의 저항률·probe·절차에 국한된다.

**중요한 품질 점검:**
1. NIST 두 페이지의 s1(0.0710 vs 0.0729)은 서로 일치하지 않는다. 공개 데이터의 동일 60행을 계산한 0.072867은 §2.6.3.2의 0.0729와 일치한다. §2.6.1.2의 차이가 생긴 이유는 **not found**.
2. §2.6.3.2는 (s_{days}=\sqrt{s_2^2-s_1^2/6}=0.0217)라고 기재하지만, 같은 페이지의 0.0729와 0.0362를 대입하면 약 0.0206이다. 0.0710을 쓰면 약 0.0216으로 가까워진다. 이는 본 보고서의 산술 점검이며 원저자가 어떤 값을 썼는지는 not found.
3. 같은 페이지의 평균 측정 표준편차 중간식에는 반복항 앞에 음수 부호가 나타나지만, 위 독립 분산의 유도 및 페이지 다음 줄의 (\sqrt{5s_2^2/6+s_3^2})와 일치하려면 양수여야 한다. 검증 기준은 모형의 유도 및 원자료로 정한다.
4. NIST의 probe 상대편향은 여러 probe 평균을 기준으로 한 차이이지 참값 대비 절대편향의 독립 검증은 아니다. 또한 작업자 분산의 진짜 값은 이 공개 자료에서 알려지지 않았다.

원문: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc44.htm

### 5.4 AIAG 교차형 예제와 공개 코드

| 자료 | 내용 및 한계 | 원본 URL |
|---|---|---|
| ASQ 정의 | 교차·내포·확장, 반복성·재현성, range 방식 | https://asq.org/quality-resources/gage-repeatability |
| AIAG MSA-4, 2010 | 공식 매뉴얼 판매 정보, 유료 본문 not found | https://www.aiag.org/training-and-resources/manuals/details/MSA-4 |
| Minitab GageData.MWX | 10 parts×3 operators×3 replicates, AIAG 4판에서 가져온 예제, 다운로드 링크 제공 | https://support.minitab.com/en-us/datasets/measurement-systems-analysis-data-sets/gage-data/ |
| Minitab 결과 | full/reduced ANOVA, %Contribution, %StudyVar, %Tolerance, ndc | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/before-you-start/example/ |
| Unistat 계산 예제 | AIAG 2002 3판 Figure 12 p.101을 출처로 한 90개 측정값 표, 이번 재계산에 사용 | https://www.unistat.com/guide/quality-control-gauge-r-and-r-analysis/ |
| R SixSigma | ss.rr 함수의 공개 소스, 모형별 성분 계산 | https://github.com/cran/SixSigma/blob/master/R/ss.rr.R |
| R SixSigma 데이터 | ss.data.rr, 27 관측, 3 prototypes×3 operators×3 runs, time1/time2 | https://rdrr.io/cran/SixSigma/man/ss.data.rr.html |
| R qualityTools | 교차형 설계·블라인드 예제와 원자료 벡터 및 코드 | https://github.com/cran/qualityTools/blob/master/vignettes/qualityTools.rnw |
| R gageRR | 균형 설계용 ANOVA와 average-range 사용법 | https://cloud.r-project.org/web/packages/gageRR/vignettes/gageRR_vignette.html |
| Python statsmodels | 혼합효과 모형, nested/crossed variance component 예제 | https://www.statsmodels.org/v0.13.5/examples/notebooks/generated/variance_components.html |

SixSigma 자료의 저자 서지: Cano, Emilio L., Moguerza, Javier M., Redchuk, Andrés (2012), *Six Sigma with R: Statistical Engineering for Process Improvement*, Springer, Use R! 36. https://link.springer.com/book/10.1007/978-1-4614-3652-2

이 자료들은 계산식의 교차검증에 적합하다. Minitab 예제의 현장 원시 교정·독립 참값·실제 불량·정비 전후 이벤트 라벨은 **not found**. 예제 데이터가 실제 공장 측정인지 합성인지를 독립적으로 확인할 수 있는 메타데이터도 not found. 따라서 실제 NIST 반복실험과 달리 AIAG 예제는 계산 벤치마크라고 분류한다.

## 6. 질문 (5): 분산 복원, 교락 검출 및 검증 코드

### 6.1 합성 블라인드 시험 — 실제 수행 결과

**제안/자체 실험.** 생성부와 추정부를 분리했다. 생성부는 정규 random effect로 부품, 작업자, 상호작용, 반복 잔차를 생성하고, 추정부에는 관측 배열만 전달한다. 이는 알고리즘의 정답 비입력 시험이며, 외부 독립 시험자가 시행한 완전한 블라인드 인증은 아니다. seed=49049, 각 설계 1,000회 반복, 평균과 경험적 2.5%,97.5% 분위수 및 음수 모멘트 추정 비율을 계산했다. 각 시뮬레이션에서 random effects를 새로 추출하고, 동일 part/operator/cell 효과는 반복 동안 유지했다. 이 절의 수치는 모두 본 보고서의 실행 결과이며 문헌에 보고된 공정 계수가 아니다. 모형 및 공식 출처: https://doi.org/10.1080/00401706.1999.10485669 ; https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf

| 설계 | 부품 분산 9 | 작업자 분산 1 | 상호작용 분산 0.25 | 반복 분산 0.64 |
|---|---|---|---|---|
| 교차 10×3×3 (90행) | 9.1063 [2.3666,19.5470] | 1.0310 [−0.0225,4.0829] | 0.2482 [−0.0160,0.5659] | 0.6412 [0.4369,0.8879] |
| 교차 30×12×5 (1800행) | 8.9381 [4.9853,14.2101] | 1.0109 [0.3454,2.0333] | 0.2495 [0.1916,0.3106] | 0.6410 [0.5922,0.6870] |
| 내포 12작업자×10부품/작업자×5회 (600행) | 9.0372 [6.7650,11.4634] | 0.9647 [−0.2811,2.7119] | 해당 없음 | 0.6412 [0.5666,0.7217] |

단위 U². 대괄호는 1,000개 추정량 분포의 경험적 분위수 범위로 **개별 연구의 95% 신뢰구간이 아니다**. 교차 90행에서 작업자·상호작용 음수 비율은 각각 4.6%, 3.7%; 교차 1800행에서는 모두 0%; 내포에서는 작업자 8.3%. 평균은 입력 분산에 가깝지만 작은 작업자 수의 단일 연구는 큰 오차가 가능하다. 절대·상대 정확도와 구간의 목표값은 실험 계획에서 미리 정한다.

### 6.2 교차형 AIAG 예제 — 두 공개 출처 대조

Unistat의 90개 원측정값 표(2002 AIAG 예제 인용)를 전사하여 균형 ANOVA를 직접 실행했다. 동일한 수치의 Minitab AIAG 4판 예제 결과와 비교했다.
출처: https://www.unistat.com/guide/quality-control-gauge-r-and-r-analysis/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/before-you-start/example/

| SS | 본 보고서 재계산 | Minitab 공개 결과 |
|---|---:|---:|
| 부품 | 88.3619344 | 88.3619 |
| 작업자 | 3.1672622 | 3.1673 |
| 상호작용 | 0.3589822 | 0.3590 |
| 반복 잔차 | 2.7589333 | 2.7589 |

완전 모형의 모멘트 성분(부품, 작업자, 상호작용, 반복)=(1.088672,0.052123,−0.008680,0.045982). Minitab의 공개 예제는 상호작용 p=0.974로 축약 모형을 사용한다. 동일 규칙을 적용한 결과:
| 지표 | 본 보고서 재계산 | Minitab |
|---|---:|---:|
| part variance | 1.0864466 | 1.08645 |
| operator variance | 0.0514553 | 0.05146 |
| repeatability variance | 0.0399733 | 0.03997 |
| GRR %Contribution | 7.76216% | 7.76% |
| GRR %StudyVar | 27.86065% | 27.86% |
| GRR %Tolerance (W=8) | 22.67786% | 22.68% |
| ndc | 4 | 4 |

이 결과는 수치 알고리즘의 교차검증 성공이지 원본 공정의 실제 분산이 알려졌음을 뜻하지 않는다. NIST의 실제 반복시험은 5.3절에서 검증한 대로 시간분산과 반복분산의 재계산에 성공했다. 실제 공장 데이터에서 독립적으로 알려진 참 분산성분과의 대조는 **not found**.

### 6.3 교락을 수학적으로 거부하는 설계 판정

**제안(일반 혼합모형 공분산에서 직접 유도).** random component의 식별 여부를 단순히 part_id와 operator_id의 존재로 판정하면 안 된다. 각 요인 h에 대해 (K_h=Z_hZ_h^T)를 구하고 잔차 (K_e=I)를 포함한다. 행렬 상삼각 부분을 벡터화한 열들을 모아 (M=[\operatorname{vech}(K_1),...,\operatorname{vech}(K_e)])로 정의한다. rank(M)이 요구 성분 수보다 작으면 어떤 분산성분의 선형결합만 식별된다. 이는 관측 공분산의 선형 구조에 대한 필요 검사다. 고정효과·REML에서는 고정효과가 제거된 공간에서도 (Q^TK_hQ)의 rank를 확인해야 하며, full rank라 해도 정밀도·대표성·무작위 배정은 별도 평가한다.
근거: https://www.statsmodels.org/stable/mixed_linear.html ; https://www.statsmodels.org/v0.13.5/examples/notebooks/generated/variance_components.html ; https://doi.org/10.1080/00224065.2005.11980299

실제로 Python에서 다음 설계에 대해 covariance kernel rank를 계산했다.

| 설계 | 요구 성분 수 | 계산 rank | 판정 |
|---|---:|---:|---|
| 완전 교차 10×3×3 | 4 (P,O,PO,e) | 4 | 기본 분산성분 구조 식별 |
| 부품 3개, 작업자 3명, 한 작업자에 한 부품 고정, 각 3회 | 4 | 2 | 거부, P=O=PO kernel |
| 동일 일대일 설계에서 상호작용 제외 | 3 | 2 | 거부, P=O kernel |
| 3 작업자 각각 4개 고유 부품, 각 3회 | 3 (P(O),O,e) | 3 | 내포형에 한해 구조 식별; 무작위 배정 가정 별도 |
| 위 내포형에 PO를 별도 추가 | 4 | 3 | 거부, PO와 P(O) 동일 |

작업자가 서로 다른 부품을 전혀 공유하지 않는 설계도 여러 무작위 배정 부품을 반복한다면 내포형 분산성분은 가능한 경우가 있다. 반면 특정 작업자는 오직 고불량 로트, 다른 작업자는 저불량 로트만 측정한다면 부품/로트와 작업자의 인과효과가 교락된다. 따라서 `randomization_verified` 또는 독립 참조·공유 anchor로 뒷받침되지 않는 내포형의 작업자 추정은 'assumption_unverified'로 표시한다. 부분 교차형에서는 part–operator 이분 그래프의 연결성, 관측 셀별 반복, 계측기 배정 및 고정효과 rank를 검사한다. 연결성만으로 모든 random component 식별이 보장되지는 않는다.

### 6.4 재현용 Python 참조 코드

다음은 합성 실험 및 교락 검사의 핵심 NumPy 코드다. 표의 합성 결과를 생성한 실행 흐름을 재현한다. 실제 서비스에서는 입력 행을 ID로 그룹핑하여 완전 교차 셀을 검증하고, 결측·중복은 이 함수 호출 전에 검사해야 한다. 음수 원시 결과를 먼저 반환한다.

```python
import numpy as np

rng = np.random.default_rng(49049)

def fit_cross(y):
    y = np.asarray(y, float)
    a, b, r = y.shape  # part, operator, replicate
    if min(a, b, r) < 2 or not np.isfinite(y).all():
        raise ValueError("crossed full model not identifiable")
    mu = y.mean()
    pm = y.mean(axis=(1, 2))
    om = y.mean(axis=(0, 2))
    cm = y.mean(axis=2)
    msp = b*r*np.sum((pm-mu)**2)/(a-1)
    mso = a*r*np.sum((om-mu)**2)/(b-1)
    msi = r*np.sum((cm-pm[:, None]-om[None, :]+mu)**2)/((a-1)*(b-1))
    mse = np.sum((y-cm[:, :, None])**2)/(a*b*(r-1))
    return np.array([(msp-msi)/(b*r),
                     (mso-msi)/(a*r), (msi-mse)/r, mse])

def draw_cross(a, b, r):
    # Truth is known here, not passed to fit_cross.
    return (50 + rng.normal(0, 3, (a,1,1))
               + rng.normal(0, 1, (1,b,1))
               + rng.normal(0, .5, (a,b,1))
               + rng.normal(0, .8, (a,b,r)))

def fit_nested(y):
    y = np.asarray(y, float)
    b, a, r = y.shape  # operator, part within operator, replicate
    if min(a, b, r) < 2 or not np.isfinite(y).all():
        raise ValueError("nested model not identifiable")
    m = y.mean(axis=2)
    o = m.mean(axis=1)
    g = o.mean()
    mo = a*r*np.sum((o-g)**2)/(b-1)
    mp = r*np.sum((m-o[:, None])**2)/(b*(a-1))
    me = np.sum((y-m[:, :, None])**2)/(a*b*(r-1))
    return np.array([(mp-me)/r, (mo-mp)/(a*r), me])

def report(arr):
    print(arr.mean(0), np.quantile(arr,[.025,.975],axis=0),
          np.mean(arr < 0,axis=0))

for shape in [(10,3,3),(30,12,5)]:
    report(np.array([fit_cross(draw_cross(*shape)) for _ in range(1000)]))
report(np.array([
    fit_nested(50+rng.normal(0,1,(12,1,1))
                  +rng.normal(0,3,(12,10,1))
                  +rng.normal(0,.8,(12,10,5)))
    for _ in range(1000)
]))

def cov_rank(part, op, interaction=True):
    part = np.asarray(part)
    op = np.asarray(op)
    p = part[:,None] == part
    o = op[:,None] == op
    ks = [p,o] + ([p&o] if interaction else []) + [np.eye(len(part))]
    ind = np.triu_indices(len(part))
    return np.linalg.matrix_rank(np.stack([k[ind] for k in ks], axis=1))

assert cov_rank(np.repeat(np.arange(10),9),
                np.tile(np.repeat(np.arange(3),3),10)) == 4
p = np.repeat(np.arange(3),3)
assert cov_rank(p,p) == 2
assert cov_rank(p,p,False) == 2
p = np.repeat(np.arange(12),3)
o = np.repeat(np.arange(3),12)
assert cov_rank(p,o,False) == 3
assert cov_rank(p,o,True) == 3
```

추가로 불균형 교차형에는 statsmodels MixedLM의 전체 단일 group + vc_formula 구성을 독립 구현 후보로 평가할 수 있다. 예: `vc_formula={"part":"0+C(part)", "operator":"0+C(operator)", "interaction":"0+C(part):C(operator)"}` 또는 사전에 만든 cell_id 사용. REML 수렴 및 식별성 진단 필요. 이 코드는 이번 실험에서 실행한 REML 결과가 아니며 예시이다.
출처: https://www.statsmodels.org/v0.13.5/examples/notebooks/generated/variance_components.html ; https://www.statsmodels.org/stable/mixed_linear.html

NIST 데이터 재현용 다운로드 후 로컬 파서(제안 코드, 이번 실행은 해당 값 전사 배열로 수행):

```python
import numpy as np
import pandas as pd
# Save https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT
# NIST Dataplot macro uses SKIP 50; header lengths can vary by copy.
cols = ["run","wafer","probe","month","day","operator",
        "temperature","mean_y","sd_y"]
d = pd.read_csv("MPC61.DAT", sep=r"\s+", skiprows=50, header=None,
                names=cols)
# Check data type, counts, and header against NIST raw file.
d = d.apply(pd.to_numeric, errors="raise")
assert len(d) == 300
w = d[d.probe == 2362].copy()
assert len(w) == 60
assert (w.groupby(["run","wafer"]).size() == 6).all()
J = K = 6
s1_sq = (w.sd_y**2).mean()
s2_sq = w.groupby(["run","wafer"]).mean_y.var(ddof=1).mean()
s3_sq = (w.groupby(["run","wafer"]).mean_y.mean()
          .groupby("wafer").var(ddof=1).mean())
comp = np.array([s1_sq, s2_sq-s1_sq/J, s3_sq-s2_sq/K])
print(np.sqrt([s1_sq,s2_sq,s3_sq]), comp, np.sqrt(comp))
u = np.sqrt(s3_sq + (K-1)/K*s2_sq + .0162**2/10)
print("u",u)
```

NIST raw file and official macro: https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc617.htm. 파일이 다른 형식으로 저장되면 50행 건너뛰기 대신 구분선 이후 실제 9개 수치열을 읽는다. 0.0162는 NIST 사례의 편향 SD이고 범용 상수가 아니다.
출처: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm

### 6.5 향후 독립 블라인드 시험 계약

**제안.** 위 자체 계산을 실제 엔진의 회귀·검증 계약으로 발전시킨다.

| 시험 ID | 시험 설계 | 제안 합격/거부 조건 |
|---|---|---|
| V01 | 합성 완전 교차, 0·소·대 분산과 양의 상호작용, 생성부와 분석부 분리 | 충분한 Monte Carlo 반복에서 양의 분산성분 평균 상대오차 ≤10% 또는 사전 설정한 절대오차; 0 성분은 절대오차 사용. 95% 구간 포함률 목표는 Monte Carlo SE와 함께 사전 지정 |
| V02 | 행 무작위 순열, part/operator 익명 ID 재매핑 | ID를 정확히 복원한 분산 추정량은 수치 허용오차 내 동일. 동일 seed로 리플레이 |
| V03 | r=1, one-to-one, operator=instrument 고정, 일부 셀 누락 | 분산성분 rank 결손 및 설계 부족을 검출. 가능한 모형만 명시하거나 거부 |
| V04 | 정당한 무작위 내포형 vs 로트·작업자 고의 교락 | 구조 식별 여부 및 모집단/배정 가정 상태를 구별. 교락 모형은 개별 원인 확정 금지 |
| V05 | 파괴검사에서 실제 coupon 분산 추가 | 단회 시편의 잔차 합만 식별; 순수 측정오차로 잘못 출력하면 실패 |
| V06 | 비등분산, 시간 드리프트, 공통 편향, 양자화 주입 | 등분산·무편향 가정에 대한 진단 발동, 참조측정 대비 오차와 불확도 평가 |
| V07 | NIST MPC61 probe 2362 | 공식 데이터 계산치와 표 5.3 수치 재현; 공식 사례의 문헌 불일치 경고 유지 |
| V08 | AIAG 90행 예제 | full/reduced SS·MS·성분·%SV·%Tolerance·ndc를 공개 벤치마크 정밀도 내 재현 |
| V09 | 실제 생산 대표 표본, 독립 교정기/검사실 기준, 블라인드 후 해제 | 참조 불확도 포함 편향·산포·오수락·오거부 및 구간 포함률 평가 |
| V10 | 검사기 정비, 공정 정비, 가짜 개입/무개입 | 관측 오차와 물리 상태 분리, 자원점유 및 처리량 장부 일관성 |

V01의 10%는 엔진 회귀시험을 위한 초기 제안이며 AIAG 10% 기준과 무관하다. 실제 외부 검증은 holdout lot과 사전에 동결한 알고리즘으로 수행한다. 모집단 분산은 유한 표본에서도 불확실하므로 point estimate의 정확도만 요구하지 않는다.
방법론 근거: https://doi.org/10.1080/00224065.2003.11980232 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://doi.org/10.1080/00224065.2005.11980332

## 7. 검사·정비 정책과 생산 능력 평가: 시뮬레이터 통합

이 절은 질문의 연구 맥락을 TAKT에 연결하는 **구현 제안**이다. 계측시스템을 수리하면 관측값의 품질은 좋아질 수 있지만 이미 생산된 제품의 물리적 품질을 소급 개선하는 것은 아니다. 공정설비 정비는 이후 제품의 분포를 바꿀 수 있고, 계측기 정비/조정은 이후 관측의 편향·분산을 바꿀 수 있다. 검사 과정에서 제품을 물리적으로 변화시키거나 불량품 선별이 후속 공정으로 이어지는 경우는 명시적 예외다. ASQ는 GR&R을 수리 전후 계측 성능 비교, 장치 비교, 훈련 필요성 판단에 활용할 수 있다고 설명한다.
출처: https://asq.org/quality-resources/gage-repeatability ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://jcgm.bipm.org/vim/en/2.39.html

### 7.1 정비와 검사 개입 레이블

| 이벤트 | 물리제품 X | 측정기 파라미터 | 자원점유 |
|---|---|---|---|
| 변경 없는 기준팔 | 기존 공정 생성 | 기존 상태 | 기존 정책 |
| 검사 비율/표본계획 변경 | 이미 만들어진 X 불변 | 동일 장치 특성 | 검사 대기 및 부하 변경 |
| 검사 반복수 변경 | 비파괴 전제에서 X 불변 | 단일 측정 분산 불변, 평균오차 변화 | 검사 시간 증가 가능 |
| 교정(조정 없음) | X 불변 | 관측값 보정·불확도 갱신 | 교정 장치/인력 점유 |
| 검사기 조정·수리 | X 불변 | bias, repeatability, drift 등의 상태 전이 | 검사기 정지·부품·정비 인력 |
| 공정설비 정비 | 기존 생산품 불변, 이후 생성 분포 변경 가능 | 별도 측정기 상태 유지 | 공정설비 정지·정비 인력 |
| 파괴 검사 | 시편 소모 또는 특성 변화 | 계측기 상태 별도 | 검사시간, 시편 비용 |

각 개입에는 intervention_id, arm, target_asset, action_type, planned/actual_start, end, as_found/as_left, reason, control_version, reference_measurement_ids, affected_lots, actual_work_time, downstream_impact를 저장한다. 물리 엔진과 계측 엔진의 랜덤 스트림을 분리하고, 비교팔에서 제품 생성 조건이 같은 시점에는 공통 외생 난수를 사용한다. 정비로 실제 경로가 달라지는 경우 공통 난수는 대응되는 외생 사건에만 공유하며 전체 경로가 동일하다고 강제하지 않는다.

### 7.2 용량·품질 원장과 판정 지표

다음 식은 엔진용 제안 정의다. 자원 j의 평가기간 (H_j)초(예정 생산 가능 구간), 그 안의 정비 점유 구간 합집합 길이 (D_{m,j})초, 검사로 생산 자원을 직접 점유하거나 차단하는 구간 (D_{i,j})초. 중첩은 합집합으로 처리:

$$
A_j=1-\frac{|\mathcal D_{m,j}\cup\mathcal D_{i,j}|}{H_j},
\quad
Q_{true}=\frac{N_{true\ good}}{N_{produced}},
\quad
Q_{obs}=\frac{N_{accepted}}{N_{inspected}}.
$$

(A_j)는 정비·검사 때문에 발생한 가용시간만의 부분 지표로 OEE 전체가 아니다. 별도 계측기가 검사를 수행하면서 생산 설비가 동작할 수 있으면 생산설비의 점유로 계산하지 않는다. 검사기 대기 때문에 실제로 흐름이 차단된 시간을 별도 추적한다. 분모 0은 NA. (N_{produced})는 동일 평가기간에 생산된 고유 제품수, (N_{inspected})는 검사한 고유 제품수(반복 읽기 수와 다름). (N_{true\ good})은 잠재 참값 또는 독립 참조의 사전 정의된 판정으로 결정한다. 실제 참조가 불확실할 때 'uncertain'을 별도로 기록하고 억지로 진실 라벨을 부여하지 않는다.

비용의 예:
$$
C=C_{inspection}+C_{maintenance}+C_{capacity\ loss}
 +C_{scrap/rework}+C_{escaped\ defects}.
$$
항들은 동일 화폐 단위. 이미 매출·처리량 손실에 포함된 정지 비용을 별도로 중복 산정하지 않는 비용 계약이 필요하다. 비교는 동일 외생 조건의 paired baseline vs intervention으로 (\Delta C=C_{new}-C_{base}), 실제 품질차, 관측 품질차, 가용시간차를 각각 기록한다. 비용과 품질은 단일 점수로 먼저 합치지 않는다. 반복이 늘어 측정오차는 줄었지만 생산시간을 많이 잃은 경우를 검출한다.

**정책 검증에 필요한 실측:** (a) 기준계측기로 얻은 독립 품질값 및 불확도, (b) 검사별 시간·비용, (c) 정비 전후 as-found/as-left와 실제 개입 시점, (d) 생산 처리량 및 재작업·불량 비용. 이러한 항목을 동시에 포함하고 개입 라벨까지 있는 공개 제조 GR&R 데이터셋은 이번 조사에서 **not found**. 그러므로 이 비용식에 실측 단가나 효과 크기를 외삽하지 않는다. 독립적으로 평가된 개입 데이터가 수집될 때까지 합성 개입 검증과 실측 데이터 검증 상태를 구별한다.
측정시스템 전후 평가 근거: https://asq.org/quality-resources/gage-repeatability ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; 오분류 평가 근거: https://doi.org/10.1080/00224065.2005.11980332 . 용량 및 비용식은 프로젝트 목적의 자체 정의이고 외부 문헌에서 보편 규격으로 인용한 것이 아니다.

## 8. 근거 수준 및 남은 불확실성

| 판단 | 수준 | 근거/제약 |
|---|---|---|
| 균형 교차 random-effects ANOVA로 제품·작업자·상호작용·반복 분산 분해 | 확립(가정 조건부) | https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf ; https://doi.org/10.1080/00401706.1999.10485669 |
| 불균형·다요인에서는 혼합모형이 후보 | 확립/실무 | https://www.statsmodels.org/stable/mixed_linear.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/methods-and-formulas/methods-and-formulas/ |
| 10/30%, ndc≥5 | 산업 관행, 보편 합격 기준 아님 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ |
| 파괴검사에서 순수 측정오차 추정 | 조건부, 교락 가능 | https://doi.org/10.1080/00224065.2005.11980299 |
| 계측기·범위·시간별 반복 산포 분리 | 공식 권고에 근거한 제안 | https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm |
| NIST 사례 수치 | 실제 계측 요약 데이터 재계산; 일부 원문 불일치 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm |
| 실제 작업자 모집단 분산 참값 및 독립 정비 개입 효과의 공개 검증 | not found | NIST 데이터는 해당 작업자 효과를 주요 요인으로 다루지 않음; AIAG 예제에는 참값·개입 라벨 없음 |
| 공정별 범용 계측 분산·정비 단가·실측 용량효과 | not found | 실제 장치·공정 데이터로 보정 필요 |

조사 제한: ASQ와 NIST 시드 원문은 확인했다. De Mast & Trip의 공개 저자 PDF는 텍스트 원문과 Table 1 및 결론을 확인했으나 페이지 이미지 조회는 캐시 오류였다. 일부 학술 논문은 출판사 공개 초록만 확인했고 AIAG 유료 본문은 열람하지 못했다. NIST 데이터 파일의 직접 다운로드는 실패하여 브라우저에 표시된 probe 2362의 수치를 전사해 계산했다. NIST 사례의 불일치 원인은 확인하지 못했다. 합성시험은 채팅에서 실행했으나 실제 TAKT 엔진 또는 공장 장비에서 외부 검증을 수행한 것은 아니다. 위 제안에는 초기 모형, 우선순위 및 자체 판정 계약 등 사용자가 명시적으로 정하지 않은 결정이 포함되어 있다.

## 9. 최종 권고와 출처 매핑

| ID | 권고 / 채택 조건 | 근거 출처 URL (전체 주소) |
|---|---|---|
| X049-R01 | 제품 실제값 X와 검사값 Y, 독립 참조값 R을 별도 상태·원장에 저장 | https://asq.org/quality-resources/gage-repeatability ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://jcgm.bipm.org/vim/en/2.39.html |
| X049-R02 | part, operator, instrument, replicate, order, calibration 및 데이터 가용 시각을 기록 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc42.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/before-you-start/data-considerations/ |
| X049-R03 | 비파괴 연속형 검사에는 완전 교차형 random-effects ANOVA, 원시 분산성분 및 축약 선택 사유 저장 | https://doi.org/10.1080/00401706.1999.10485669 ; https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ |
| X049-R04 | 내포형은 정당한 무작위 부품 배정 및 반복이 있을 때만 작업자와 내포부품 분산 보고, 파괴검사 균질성 검증 | https://doi.org/10.1080/00224065.2005.11980299 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/before-you-start/data-considerations/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/methods-and-formulas/gage-r-r-table/ |
| X049-R05 | %Contribution, %SV, %Tolerance, %Process, ndc를 분모와 함께 별도 출력; 10/30%는 조건부 관행 | https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/using-the-number-of-distinct-categories-in-a-gage-r-r-study/ |
| X049-R06 | 참조 교정·편향·감도계수·공분산·Type A/B 및 포함인자를 반영해 측정 불확도 계산 | https://jcgm.bipm.org/vim/en/2.39.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| X049-R07 | 장치·시간·조건별 산포와 드리프트 검사, 등분산 실패 시 분산함수/확장형 모형 검증 | https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc44.htm ; https://www.statsmodels.org/stable/mixed_linear.html |
| X049-R08 | NIST MPC61·MPC62, Dataplot를 고정 데이터로 등록하고 데이터/문헌 불일치 보존 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc617.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm |
| X049-R09 | AIAG 교차 예제와 R 코드로 독립 계산 결과 회귀검증 | https://www.unistat.com/guide/quality-control-gauge-r-and-r-analysis/ ; https://support.minitab.com/en-us/datasets/measurement-systems-analysis-data-sets/gage-data/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/before-you-start/example/ ; https://github.com/cran/SixSigma/blob/master/R/ss.rr.R |
| X049-R10 | covariance kernel rank 및 배정 무작위성·교차 연결성을 검사하고 교락된 효과의 개별 추정 거부 | https://www.statsmodels.org/v0.13.5/examples/notebooks/generated/variance_components.html ; https://doi.org/10.1080/00224065.2005.11980299 |
| X049-R11 | 합성 블라인드, real repeat 데이터, 독립 참조 holdout에서 분산 추정 및 불확도 검증 | https://doi.org/10.1080/00224065.2003.11980232 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT |
| X049-R12 | 검사·계측기 조정·공정설비 정비의 효과를 별도로 모델링하고 용량·비용·실제/관측 품질·오분류를 독립 비교 | https://asq.org/quality-resources/gage-repeatability ; https://jcgm.bipm.org/vim/en/2.39.html ; https://doi.org/10.1080/00224065.2005.11980332 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm (용량·비용 장부는 자체 설계, 실제 통합 개입 데이터 not found) |
