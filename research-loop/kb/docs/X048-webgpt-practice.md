---
id: X048-webgpt-practice
question_id: X048
domain: quality-metrology-maintenance
source: webgpt-practice
title: 측정 불확도와 합격 가드밴드
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #25 — 계측 오차가 있는 경계 제품의 합격 판정을 수율과 고객 위험 관점에서 일관되게 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X048 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X048 추가 연구 보고서 — 현장 검사·교정·정비에서 규격 경계의 적합성 판정을 운영하는 방법

- 조사 기준일: 2026-11-28
- 대상: TAKT 제조 시뮬레이터, 특히 공정 후 계측과 최종 전기검사 및 이에 연결되는 AMS 분석·정비 개입 검증 라이브러리.
- 질문: 제품 자체의 변동과 검사 시스템/검사 계획 때문에 발생하는 잘못된 판정을 분리하여, 불확도가 있는 규격 경계에서 합격(A), 불합격(R), 판정 유보(H)를 어떻게 운용하는가?
- 조사 방식: GitHub master의 기존 research-loop/results/X048/webgpt.md 원문을 열어 목차, 수식, 실험 및 인용 URL을 확인했다. 기존 보고서가 이미 JCGM/VIM/GUM, Eurachem, ILAC G8, ISO 14253-1, NIST 계측 데이터, Suncal 및 정규 사전분포 합성 검증을 상세히 다루므로 이를 다시 일반론으로 설명하지 않는다. 이번에는 인정기관의 판정 사례, 자동차/반도체 산업의 검사 시스템 관리 기준, 실제 계측기 교정 서비스 정책 및 제조사 매뉴얼의 수치, 정비 전후 증빙을 추가했다. Deep Research는 사용하지 않았다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X048/webgpt.md (읽은 blob SHA: 8b83dce948e470abf7d0f881d755991da1666bed).
- 구분: **확립**은 정의·수학 또는 해당 문서가 실제로 명시한 사항, **관행/기관 지침**은 특정 업종·인정기관·벤더 정책, **조건부/논쟁**은 계약·분포·측정 목적에 따라 달라지는 선택, **제안**은 TAKT용 설계, **자체 계산/실행**은 공개 수치를 입력값으로 사용한 합성 예제이지 실물 측정 결과가 아니다.
- 가정: 단일 스칼라 특성의 비파괴 개별검사를 우선한다. 양측 규격과 단측 규격을 구분하고, 표본검사는 별도 처분 계층으로 둔다. 실제 TAKT 장비의 교정자료, 고객 위험 계약, 검사시간, 정비시간 및 비용은 제공되지 않았으므로 임의 숫자를 실제 공장 값으로 채택하지 않는다. 아래 2%는 실무 비교용 시험 계약의 예시다. 표준 전문이 유료이면 공식 공개 범위와 벤더 공개 사례를 구분한다.

## 0. 결론 — 현장은 하나의 확률식을 채택하는 것이 아니라 판정 계약을 운용한다

**채택 권고:** 검사 장비의 적격성(예: Gage R&R, TUR, VDA 5)과 제품의 개별 적합성, 최종 출하 권한을 각각 별도의 검문으로 구현한다. 장비의 TUR가 4:1 이상이거나 MSA가 적합하다고 해서 규격 경계의 개별 오합격 위험이 자동으로 제한되지는 않는다. 같은 측정값이라도 단순 합격, 불확도만큼 안으로 이동한 합격한계, 특정 위험 기반 합격한계는 다른 결과를 낸다. 근거: UKAS LAB 48 (2024) Example 13, https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf ; Mitutoyo 교육자료(2018), https://www.mitutoyo.com/educational-resource/decision-rules-tar-and-tur/ .

실무에서 중요한 차이는 다음과 같다.

| 현장 근거 | 기존 일반론에서 더 구체화할 TAKT 동작 |
|---|---|
| Tektronix는 판정 없음, 단순 판정, 불확도 가드밴드, 목표 위험 가드밴드를 별개 서비스 옵션으로 제공한다. https://download.tek.com/document/Tektronix%20-%20Decision%20Rule%20Guide_2024_01252024.pdf | 하나의 전역 pass/fail 함수가 아니라 버전이 있는 판정 프로필. DATA ONLY 및 Pass*/Fail*를 보존. |
| NI는 교정성적서에 조건부 통과/실패를 구분하고 제품·공정 영향 검토를 고객에게 요청한다. https://www.ni.com/en/shop/services/hardware/calibration-services/calibration-services-guard-band-implementation.html | 검사기 교정 실패를 제품의 불량과 혼동하지 않고 영향 기간에 생산된 제품을 추적. |
| Fluke 매뉴얼은 동일 시험점에 서로 다른 가드밴드를 계산한다. https://media.fluke.com/76402298-7fe5-44a9-b539-b2ce0001cc80_original%20file.pdf | 벤더 식을 구현하되, 위험 계약 검증 없이 그대로 합격시키지 않는다. |
| VDA 5와 SEMI E89는 측정 시스템의 적격성을 별도로 다룬다. https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa | 검사 모형 파라미터를 제품 변동과 분리해 MSA로 보정. |
| SEMI E10은 설비 시간 상태 및 정비 지표를 구분한다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization | 교정·정비·재검사 때문에 소비한 시간을 생산 용량 및 비용 장부와 연결. |

본 보고서의 추가 실행 결과(§6): Fluke의 시험점 숫자 S=350 nA, U=55 nA를 가져와 정규 측정오차를 별도로 가정했다. TUR=6.36인 동일 검사기에서 중심 모집단은 단순 판정의 합격품 중 부적합이 0.071%였지만 경계 집중 모집단에서는 10.963%였다. RDS 규칙은 각각 0.060%, 9.357%, 2% 특정 위험을 목표로 설정한 가드밴드는 각각 0.0018%, 0.470%였다. 명목 모델의 표준편차보다 실제 오차가 50% 증가하면 경계 모집단의 마지막 규칙도 3.504%로 상승했다. 이러한 값은 자체 합성 실험이지 Fluke의 실측 성능이 아니다. 실무 비율은 좋은 선별 기준일 수 있으나 위험 보증으로 대체할 수 없다는 반례다.

## 1. 표준의 역할과 적용 경계

### 1.1 표준·인정기관·벤더의 규칙은 계층이 다르다

| 문서 / 발행기관 / 연도 | 확인한 내용 및 실무 적용 범위 | 출처 URL |
|---|---|---|
| JCGM 106:2012, JCGM/BIPM, 가이드 | 측정불확도를 적합성 판정에 반영하는 공통 확률/위험의 정의. 기존 보고서의 기준 좌표계. | https://doi.org/10.59161/JCGM106-2012 ; https://www.bipm.org/en/web/guest/publications/guides |
| ISO/IEC 17025:2017, ISO/IEC | 시험·교정실의 능력과 운영 요구. 판정 규칙의 계약·보고 요건과 해당 시험의 제품 규격은 동일 문서가 아니다. | https://www.iso.org/standard/17025 ; https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf |
| ISO 14253-1:2017, ISO/TC 213, 3판 | GPS의 측정에 의한 적합/부적합 검증, 수치화된 제품 특성 및 계측장비 최대허용오차. ISO 공식 페이지에서 2023년 확인된 현행판임을 확인. | https://www.iso.org/standard/70137.html |
| UKAS LAB 48, 5판, 2024년 7월 | 시험소가 적용할 판정 규칙과 14개 사례. 양측·단측·이산 등급·불확도 상한이 있는 단순 합격 등 구체적 절차. | https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf |
| ASME B89.7.3.1-2001 (R2024), ASME | 치수 계측의 합격/불합격 판정 규칙을 거래 당사자가 명확히 문서화할 때 필요한 용어와 내용. 정해진 하나의 위험 한도를 모든 검사에 부과하는 표준으로 취급하지 않는다. | https://www.asme.org/codes-standards/find-codes-standards/guideline-for-decision-rules-considering-measurement-uncertainty-in-determining-conformance-to-specifications |
| ANSI/NCSL Z540.3-2006 (R2013), NCSL International | 교정 시스템의 역사적 요구. NCSLI 공식 검색 색인에는 2020년 10월 active standard에서 철회 및 ISO/IEC 17025:2017로 대체되었다고 표시된다. 2024 Tektronix 서비스는 여전히 해당 명칭으로 계약 옵션을 안내한다. 현행 보편 의무로 하드코딩 금지. | https://ncsli.org/page/z5403 ; https://download.tek.com/document/Tektronix%20-%20Decision%20Rule%20Guide_2024_01252024.pdf |
| ASTM E29-22, ASTM International | 규격이 참조하는 경우 측정/계산 결과의 유효숫자, 전체 자릿수 사용 또는 반올림 방식 지정. 측정불확도 보증과 별개의 규칙. | https://store.astm.org/e0029-22.html |
| ISO 15530-3:2011, ISO/TC 213 | CMM 실제 측정과 유사한 방법으로 교정된 형상/치수의 기준품을 측정하는 대체법, 불확도 평가 및 중간 확인. | https://www.iso.org/standard/53627.html |
| AIAG MSA, 4판, 2010 | 자동차 측정시스템 품질 평가. AIAG 공식 판매 페이지와 Minitab의 실무 해석을 함께 확인. | https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/using-the-number-of-distinct-categories-in-a-gage-r-r-study/ |
| VDA Volume 5, 3판, 2021년 7월, VDA QMC | 측정·검사 공정의 적격성, 계획, 관리. AIAG MSA와의 정합, 부적격 시스템, 작은 표본과 미세 공차, 안정성에 대한 지속 적격성 등. | https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 |
| SEMI E89-0707 (Reapproved 0313), SEMI | 자동 웨이퍼 계측을 중심으로 MSA 실험·ANOVA·bias·linearity·stability·matching 등을 다룸. 공식 상점의 상태는 Inactive, 사용 가능하다고 명시. 현행 의무 규격이라고 기술하지 않는다. | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa |
| SEMI E10-0422, SEMI | 반도체 제조설비의 RAM(신뢰성·가용성·정비성), 이용률 및 6개 상호배타적인 상태. 공식 상점에서 Current로 표시. 2026-09-23 E10/E79 개정 활동 보고서는 제안 단계이지 새 발효판이 아님. | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument |
| ILAC G24:2022 / OIML D 10:2022, ILAC/OIML 공동 지침 | 위험 평가를 통한 재교정주기 설정 및 이력에 따른 조정. OIML 공식 목록에서 D10:2022가 표시된다. | https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; https://www.oiml.org/en/publications/documents/publication_view?p_type=2 |
| ISO 2859-1:2026, ISO/TC 69/SC 5 | 속성 기반 로트 표본검사 계획, AQL, 검사 강도 전환, skip-lot을 포함하는 2026년 1월 3판. 개별 측정기의 위험과 로트 합격 위험은 별개다. | https://www.iso.org/standard/2859-1 |

**해석(제안):** 규격(Specification)은 허용되는 제품 상태를 정의하고, 검사 방법(Measurement method)은 그 상태에 대한 관측을 정의하며, 판정 규칙(Decision rule)은 관측에서 보고 등급을 만들고, 출하 규칙(Disposition policy)은 그 등급을 이용하여 출하/보류/폐기 여부를 정한다. 인정기관의 교정실 요구와 제조품 검사규격의 적용 범위가 다르므로 모든 프로필에 똑같은 수치를 넣지 않는다. 특히 Z540.3의 철회 사실에도 불구하고 기존 고객 계약과 벤더 상품명에 등장하는 사례는 규격 ID, 판, 계약 및 적용 기간을 보존할 이유가 된다. 근거: 위 ASME, UKAS, NI, Tektronix 및 NCSLI URL.

**미확인:** VDI 및 SAE 문서 중 본 질문에 직접 적용되는 공개 전문에서 공통적인 특정 소비자위험 한도를 지정하는 근거는 not found. SEMI E89 또는 E10의 원문 전체에 규정된 특정 허용 위험 수치·실측 정비시간 역시 not found. ISO/ASME/VDA/AIAG/SEMI의 유료 전문 전체는 읽지 못했으므로 공식 서지/초록 및 명시된 공개 사례를 근거 범위로 제한했다.

### 1.2 판정 전 정보와 판정 후 증거를 구분한다

다음은 현장 데이터 계약의 제안이다. JCGM VIM의 결과·교정·추적성 정의와 ISO 15530-3의 교정된 기준품 방법을 근거로 하되 필드명은 자체 설계다. 출처: https://jcgm.bipm.org/vim/en/2.9.html ; https://jcgm.bipm.org/vim/en/2.39.html ; https://jcgm.bipm.org/vim/en/2.41.html ; https://www.iso.org/standard/53627.html .

| 대상 | 정의/단위 | 판정에 쓰이는가 | 저장할 추가 정보 |
|---|---|---|---|
| x_true | 제품의 정의된 물리적 특성 참값 (예: nm, µm, V, Ω) | 시뮬레이터 평가자만 사용 | 생산 시각, 실제 제품 변동, lot/site/die ID, 실제 공정 원인 |
| m_raw, m | 원시 지시 및 보정된 측정 결과, 해당 물리 단위 | 예 | 측정 범위, 분해능, 검사 레시피, 교정 버전, 환경, 지시/보정 분리 |
| L,H 또는 S | 규격 하한·상한, 혹은 0을 중심으로 한 허용오차 반폭, m과 같은 단위 | 예 | 단위, 개정, 등호 및 반올림, 개별품/로트/장비 규격 |
| u,U,k | 표준불확도, 확장불확도(동일 단위), 포함계수(무차원) | 예 | 분포, 자유도, 커버리지, 상관, 불확도 예산의 적용 조건 |
| prior_id, I | 승인된 판정 시점 이전 정보 집합 및 분포의 식별자 | 계약에서 허용된 때만 | 시간 경계, 모집단, 학습/검증 분리, 만료/변경 조건 |
| x_ref,u_ref | 외부 기준 계측 결과와 그 표준불확도 | 최초 판정에서는 금지. 실제로 수행한 상위 검사 결과는 그 이후에만 허용 | 기준품/장비 ID, 추적성, 상관, 시각, 원자료 |
| D | 시험점 또는 제품의 판정 A/R/H/자료만 제공 | 출력 | 위험 정의, 룰 버전, 세부 상태, 사유 |
| S_ship | 실제 출하의 지시변수 0/1 | 최종 처분의 출력 | 권한자, 예외 승인, 재검사/격리, 영향 범위 |
| intervention | 교정·청소·조정·부품 교체 등의 개입 | 이미 일어난 개입 기록만 | 개입 전/후 기준값, 중단 시간, 자원과 비용, 변경된 장비 상태 |

이 구분은 **교정 중인 장비 자체의 오차**를 평가하는 시험점과 **그 장비가 생산 중 검사하는 제품의 특성**을 같은 변수로 쓰지 않는다는 뜻이다. 예를 들어 Fluke 5560A에서 ±350 nA는 특정 조건에서 교정되는 기기의 허용오차이며 제품 검사 공차가 아니다. 그 수치를 다른 공정의 불확도로 전용해서는 안 된다. 출처: Fluke Calibration, Service Manual, September 2023, Rev.2 9/2025, pp.10–12, https://media.fluke.com/76402298-7fe5-44a9-b539-b2ce0001cc80_original%20file.pdf .

## 2. 현장에서 쓰는 적격성 숫자와 적합성 위험의 차이

### 2.1 자동차 MSA와 VDA 5: 무엇을 측정하고 무엇을 보장하지 않는가

AIAG (2010), Measurement Systems Analysis Reference Manual, 4th ed., Chrysler/Ford/General Motors Supplier Quality Requirements Task Force. Minitab의 공식 지원 문서가 제시하는 AIAG 기준은 측정시스템 변동 비율 10% 미만은 적합, 10–30%는 용도·비용 등에 따라 판단, 30% 초과는 개선 필요라는 것이다. 분산 성분 비율로 표시하면 각각 1%, 1–9%, 9% 경계와 대응하며 ndc(구분 가능한 범주의 수)는 5 이상을 권고한다. 이는 MSA의 지침값으로 특정 제품의 사후 오합격 확률과 동일하지 않다. 출처: https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ .

**확립(분산 모델과 정의):** 부품 i, 작업자 j, 반복 l에 대해 단순 교차 설계를 다음처럼 둔다. 실제 요인(예: 장비, 로딩, 날짜)이 추가되면 확장 ANOVA로 분리한다.

$$
m_{ijl}=\mu+P_i+O_j+(PO)_{ij}+\epsilon_{ijl},
\qquad \sigma_g^2=\sigma_O^2+\sigma_{PO}^2+\sigma_\epsilon^2,
\qquad \sigma_{tot}^2=\sigma_P^2+\sigma_g^2 .
$$

여기서 P는 부품 간 변동, O는 작업자 효과, PO는 교호작용, ε는 반복오차다. 각 효과는 측정값 단위, 분산은 그 제곱 단위. 단순식은 독립 랜덤효과, 동일분산 조건에서의 예이며 편향·선형성·시간 드리프트를 별도로 확인한다. 확장 모델의 문서: Minitab, Expanded Gage R&R methods, https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/methods-and-formulas/methods-and-formulas/ .

| 지표 | 식 (해당 단순 모델) | 실무 해석/한계 |
|---|---|---|
| %StudyVar | 100 σ_g/σ_tot | 전체 관측 변동의 표준편차 대비 계측 변동 |
| %Contribution | 100 σ_g²/σ_tot² | 전체 분산 대비 계측 분산. %StudyVar와 수치가 다르다. |
| %Tolerance | 100 (6 σ_g)/(H-L) | 6은 Minitab 기본 study multiplier. 양측 공차 전체폭을 분모로 사용. |
| ndc | max(1, floor(1.41 σ_P/σ_g)) | 공정에서 구분 가능한 범주 수; 부품을 어떤 범위에서 골랐는지에 의존. |
| Q_MS | 100 (2 U_MS)/(H-L) | 측정 시스템의 확장불확도 대 양측 공차폭(대칭 커버리지). |
| Q_MP | 100 (2 U_MP)/(H-L) | 실제 측정 공정의 확장불확도 대 공차폭. |

앞의 4개 지표 및 6배 기본값: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/interpret-the-results/all-statistics-and-graphs/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/using-the-number-of-distinct-categories-in-a-gage-r-r-study/ . Q_MS/Q_MP는 VDA 방식의 대칭 불확도 폭/공차폭 표기로 제시했다. Minitab의 Type 1 및 Expanded Gage 문서는 각각 일부 응용에서 15% 이하, 30% 이하를 만족 기준으로 설명한다. 최신 VDA 2021 전문에서 예외·세부 한도까지 검증하지 못했으므로 일반적 실무 참고치로만 기록한다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/type-1-gage-study/interpret-the-results/all-statistics-and-graphs/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/interpret-the-results/all-statistics-and-graphs/ .

**주의(조건부):** Q_MP에는 기준기의 교정 불확도, 분해능, 반복, 작업자, 환경, 편향·선형성 등 해당되는 성분을 고려한다. Minitab의 VDA 5 계산은 일부 중첩되는 성분(uEVR, uRE, uEVO) 중 최대값을 사용한다. 이는 중복 합산 금지라는 실용적 사례이지 모든 상관 성분을 항상 max로 처리하라는 규칙이 아니다. 출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/interpret-the-results/all-statistics-and-graphs/ .

**자체 계산 예:** 공차폭 20 µm, σ_g=0.3 µm, σ_P=2 µm, U_MP=1.2 µm(독립적으로 평가된 가상의 확장불확도)라면 %StudyVar=14.83%, %Contribution=2.20%, %Tolerance=9%, ndc=9, Q_MP=12%다. 같은 장비인데 지표에 따라 조건부 또는 적합이다. 여기에는 제품이 어디에 모여 있는지, 개별 제품의 측정 결과가 한계에서 얼마나 떨어졌는지, 실제 사후분포가 무엇인지가 빠져 있다. 측정 시스템 적격성 게이트는 적합확률 게이트를 대신하지 못한다. 수식 근거는 위 Minitab 문서, 숫자는 자체 가정/계산.

**자동차 현장 운영 추가점:** IATF(2017), IATF 16949:2016 Frequently Asked Questions, FAQ 6(7.1.5.1.1)은 동일한 특성을 갖는 장비를 계열로 묶고 대표 장비로 MSA를 수행할 수 있다고 설명한다. 출처: https://go.aiag.org/hubfs/IATF-16949-Frequently-Asked-Questions_October-2017.pdf?_hsmi=57838835 . 제안: 라이브러리에는 gauge_family_id와 대표 MSA의 증거를 보존하되, 개별 장비의 교정 상태 및 편향을 대표 장비 값으로 덮어쓰지 않는다.

### 2.2 반도체: SEMI E89 및 기준 웨이퍼의 적용

SEMI E89의 공식 초록은 자동 계측 시스템에서 반복성, 로드/언로드, 시간, bias, 선형성, 안정성, matching tolerance 및 P/T, SNR 등의 평가를 다루고, 랜덤 변동 원인을 분리하는 요인 실험·ANOVA를 안내한다. 본래 자동 웨이퍼 계측에 초점이 있지만 다이 및 패키지 등에도 확장할 수 있다고 설명한다. 상태는 Inactive이다. 출처: https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa .

**제안:** TAKT의 post-etch metrology에서 아래처럼 시뮬레이터 변동원을 따로 주입하고 기준 웨이퍼 측정으로 보정한다.

$$
m_{ijlt}=x_i+b_j(t)+a_{jl}+\epsilon_{ijlt}
$$

j는 tool/chamber/recipe의 조합, l은 로딩 조건, t는 시각. b는 공통 drift/offset, a는 로드·언로드 조건에 따른 오차, ε는 반복 오차. 모든 항 단위는 x와 동일하다. 서로 다른 장비의 matching 편차를 측정하지 않으면 공정 중심의 이동과 장비 변경의 영향을 혼동할 수 있다. 후술하는 NIST RM 8111 및 ISO 15530-3와 함께 이 구조를 실험 설계에 활용한다. 근거: https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://www.nist.gov/publications/report-investigation-rm-8111-single-crystal-critical-dimension-prototype-reference ; https://www.iso.org/standard/53627.html .

반도체 라인 전체에 공통적으로 적용 가능한 CD-SEM의 표준편차, matching 허용값, 최종 전기 검사기의 오합격 위험, 정비 소요시간을 정한 공개 산업 표: **not found**. 제품/시험점/장비/측정 조건별로 별도 값을 확보해야 한다.

### 2.3 TAR·TUR은 적격성 비율이지 사후 확률이 아니다

Mitutoyo Institute of Metrology (2018), Decision Rules, TAR, and TUR, EDU-15005A는 치수 검사에서 오래 쓰여 온 gagemaker 비율 및 현대의 4:1 관행을 소개하고, 예로 직경 20 mm 축의 공차 ±0.015 mm, 마이크로미터의 지정 정확도 ±0.001 mm를 사용한다. 출처: https://www.mitutoyo.com/webfoo/wp-content/uploads/15005A.pdf .

$$
TAR=\frac{0.015\ {\rm mm}}{0.001\ {\rm mm}}=15.
$$

TAR의 분모는 여기서 제조사 정확도 허용치이지 독립적으로 평가된 확장불확도 U가 아니다. 대칭 양측 규격에서 확장불확도를 사용한 비율은

$$
TUR=\frac{H-L}{2U}=\frac{S}{U}\quad (S=(H-L)/2).
$$

분자·분모는 같은 단위이며 TUR는 무차원. 4:1은 U가 규격 반폭의 1/4이라는 뜻이다. 규격 전체폭으로 계산할 때는 분모도 2U를 사용해야 한다. 비대칭·단측에는 계약 정의를 별도로 보관한다. 근거: Mitutoyo 2018 위 문서, NI https://www.ni.com/en/shop/services/hardware/calibration-services/calibration-services-guard-band-implementation.html .

**반려할 오해:** TUR가 높더라도 단순 합격에서 측정 결과가 단측 한계와 같고, 사후분포가 중심 대칭 정규이며 다른 꼬리가 무시 가능하면 그 특정 결과의 부적합 확률은 50%이다. 분포의 폭이 작아지면 이런 경계 사례의 모집단 비중은 줄 수 있으나, 그 사례 자체의 확률은 50%에서 바뀌지 않는다. 양측에서는 반대쪽 꼬리까지 더해 위험이 더 높을 수 있다. UKAS 2024 p.8 및 Example 13, https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf .

## 3. 벤더별 판정 계약: 실제 문서와 수치

### 3.1 Tektronix, NI, Keysight, Mitutoyo

아래는 제공자가 스스로 공개한 정책/교육자료다. 업계 전체의 통계적 채택률이나 실측 위험 보증이 아니다.

| 발행자 / 문서 / 연도 | 실제 공개 정책 및 분기 | TAKT 프로필 제안 |
|---|---|---|
| Tektronix, ISO/IEC 17025 Decision Rule Guide, Rev Jan 2024, pp.1–3 | Rule 0: 측정값과 불확도만 보고. Rule 1: 기본 단순 합격. Rule 2: 불확도 가드밴드와 비이진 보고. Rule 3: 계약 예외가 없으면 PFA≤2% 목표, 가능한 TUR>4:1, 최소 1:1. Pass* 또는 Fail* 등 고객 평가를 위한 중간 상태를 사용하고 Rule 3에서는 추가 위험 평가로 Pass*를 승격할 수 있다. | DATA_ONLY 별도, A/R/H, H의 안쪽/바깥쪽 사유, 예외 승인 및 위험 재계산 기록. 문서의 PFA 명칭을 그대로 단일 JCGM 위험 분모로 추정하지 말 것. 출처 https://download.tek.com/document/Tektronix%20-%20Decision%20Rule%20Guide_2024_01252024.pdf |
| NI, Calibration Services Guard Band Implementation, 웹 문서 | 일반적으로 단순 이진 판정을 안내하되 양측 시험점은 TUR<4:1이면 가드밴드, 단측은 항상 적용한다고 명시. 가드밴드가 적용되는 인정 교정에서 Passedǂ/Failedǂ, 적용 시험점 표시 및 조건부 결과 영향 평가를 안내. 적용 가능 모델의 as-found 데이터에 자동 가드밴드. | 장비별 서비스 수준 및 시험점 조건, guardband_applied, as_found; 조건부 등급을 무조건 출하하지 않음. 출처 https://www.ni.com/en/shop/services/hardware/calibration-services/calibration-services-guard-band-implementation.html |
| Michael Dobbert, Robert Stern, Keysight 공개 재인쇄(Agilent 교정 조직 사례) | 서로 다른 지역/고객의 교정 요구에 맞추기 위해 한 가지 보고서 형식에 유연한 수용한계와 판정 주석을 도입한 조직 경험을 기술. 연구적 확률 모델보다 보고 체계의 일관성을 강조한다. | 기기·시험점·규격별 규칙은 다르게 하되 결과/주석/근거 필드는 공통화. 출처 https://www.keysight.com/us/en/assets/7018-06969/article-reprints/5992-3999.pdf |
| Mitutoyo, EDU-15005A, 2018 | 단순 판정과 적격성 비율의 관행을 설명하되 가장 적합한 규칙 하나를 정하지 않는다. | 단순 판정은 legacy/계약 프로필로 제공. 경계 위험 제한을 따로 검증. 출처 https://www.mitutoyo.com/educational-resource/decision-rules-tar-and-tur/ |
| James G. Salsbury, Test Uncertainty, 2판, Mitutoyo America, 2022년 5월 20일, §4 | 계측기 허용오차 시험과 보정값을 얻는 측정의 대상/불확도가 다름을 높이 게이지 교육 사례로 설명. | 제품검사용 u와 교정 시험의 u_test를 따로 기록. 출처 https://www.mitutoyo.com/webfoo/wp-content/uploads/Test-Uncertainty-2nd-ed-Salsbury.pdf |

Keysight 사례와 관련된 학술행사 서지: Michael C. Dobbert, Robert M. Stern, Rui Villela Ferreira (2011), “A Pragmatic Method for Pass/Fail Conformance Reporting that Complies with ANSI/NCSL Z540.3, ISO/IEC 17025, and ILAC-G8”, IMEKO TC4 Symposium, Natal, Brazil, 27–30 September 2011. https://imeko.org/proceedings/4724-a-pragmatic-method-for-pass-fail-conformance-reporting-that-complies-with-ansi-ncsl-z540-3-iso-iec-17025-and-ilac-g8 . 여기서는 회사의 재인쇄와 행사 서지/초록을 확인했으며 논문 전체 PDF는 미확인. 당시 사용된 ISO/IEC 17025:2005, ILAC G8:1996을 현행 규범으로 해석하지 않는다.

Tektronix가 Rule 3의 주석 예로 드는 1.71% PFA는 보고 형식의 예이며 실측 생산 불량률이라고 주장할 수 없다. NI의 4:1과 약 2% 관계도 해당 서비스 설명이다. 제조사가 적용한 구체적 PFA 분포·적분식·평가 모집단과 모든 시험점의 기준 측정 원자료는 **not found**. 따라서 이들 규칙은 계약적 벤더 프로필의 실재 근거이지만 TAKT 위험 인증의 대체물은 아니다. 출처: 위 Tektronix 및 NI 원문.

### 3.2 Fluke: 동일 시험점에 두 가드밴드가 존재한다

Fluke Calibration (2023, Rev.2 September 2025), 5560A/5550A/5540A/5530A Calibrator Service Manual, pp.10–12, https://media.fluke.com/76402298-7fe5-44a9-b539-b2ce0001cc80_original%20file.pdf .

문서의 실제 예는 5560A, 1 mA, 1 kHz, 1년 조정 간격, 제조사 99% specification에서 상대 허용치 0.025% + 100 nA이다. 이 값으로 다음을 계산한다.

$$
S=1\,{\rm mA}\times0.00025+100\,{\rm nA}=350\,{\rm nA}.
$$

제조사 허용 구간은 0.999650–1.000350 mA. 매뉴얼은 **가정한** 확장불확도 U=55 nA를 예로 사용한다. 이 U는 모든 교정실에서 통용되는 측정불확도가 아니며, 각 교정실이 표준기·환경·케이블 등 자신의 조건에서 평가해야 한다. 제조사 99% specification과 교정 불확도의 커버리지는 별개의 숫자다.

Fluke 문서에서 소개한 두 방식은 다음과 같다. 편차 y=m−1 mA, 규격 |y|≤S, A는 합격 반폭이다.

$$
A_{U}=S-U=295\,{\rm nA},\qquad
A_{RDS}=\sqrt{S^2-U^2}=345.6515587\,{\rm nA}.
$$

U 방식은 0.999705–1.000295 mA를 합격 구간으로 둔다. y의 절댓값 295–350 nA 사이를 조건부 합격으로, 350–405 nA 사이를 조건부 실패로 취급할 수 있음을 설명한다. RDS(root difference of squares)는 더 작은 가드밴드다. RDS 수치 345.6516 nA는 위 문서 식에 대한 자체 계산이다. U>S이면 RDS의 제곱근이 실수로 정의되지 않으므로 계산 실패를 합격으로 대체하지 않는다.

매뉴얼이 U 빼기 방법을 ILAC G8/ISO 14253-1과 연관 지어 설명하더라도, 그것을 ISO 14253-1:2017의 모든 상황에서 요구되는 정확한 확률 규칙이라고 바꾸어 인용하지 않는다. ISO GPS의 적용 범위 및 확률 정의는 기존 보고서와 공식 규격에서 별도 확인한다. https://www.iso.org/standard/70137.html ; https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-14253-1-2017-en.html .

**자체 위험 환산(조건부):** 이 시험점에 정규 사후분포, 국소 평탄 prior, U=2u, u=27.5 nA를 추가 가정하면 합격 구간의 오른쪽 끝에서

$$
q(A)=\Phi((-S-A)/u)+1-\Phi((S-A)/u).
$$

Φ는 표준정규 CDF. A_U 경계의 q=2.2750%, A_RDS 경계의 q=43.7179%, 단순 합격 경계의 q=50%이다. TUR=350/55=6.3636인데도 특정 위험 2%를 보장하지 않는다. 2%를 계약으로 요구할 경우 평탄 단측 근사에서 A≈350−2.053749×27.5=293.5219 nA이고, 두 번째 꼬리가 유의하면 양측 합산으로 정확히 풀어야 한다. 여기서 먼 꼬리는 수치적으로 무시 가능한 크기지만 엄밀한 2% 상한은 양측 식 자체로 검증한다. 이 비교는 Fluke RDS 정책이 실제 해당 교정 서비스에서 43.7%의 전체 오합격을 낸다는 뜻이 아니다. 분포와 위험 정의를 고정한 자체 반례다. 수식 근거: https://doi.org/10.59161/JCGM106-2012 ; https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf ; RDS 및 입력값은 Fluke 매뉴얼 위 URL.

### 3.3 ASTM E29와 정수화·분해능의 결합

ASTM E29-22 공식 요약은 제품 표준에서 참조할 때 절대 방식(관측/계산값의 모든 유효 자릿수 고려)과 반올림 방식(지정 자릿수)을 선택하도록 한다. 적용 규격이 방법을 명시해야 한다. 출처: https://store.astm.org/e0029-22.html .

**제안:** 규격 상한 10.00(가정 단위), 원시 결과 10.004라면 0.01 단위로 먼저 반올림하는 정책에서는 10.00, 절대 방식에서는 10.004로 판정 입력이 달라진다. 이는 자체 예제로 ASTM의 특정 제품 규격 요구를 인용한 것이 아니다. 실제 구현에서는 센서 양자화와 보고서 표시용 반올림, 판정용 반올림을 별도 함수로 두고, 이미 반올림된 값만 남겨 다시 정밀도를 복원하지 않는다. 특히 guard band를 반올림해 좁히지 않도록 보수적 경계 처리와 테스트를 둔다. 출처: ASTM E29-22 위 URL; JCGM 적합성의 확률 정의 https://doi.org/10.59161/JCGM106-2012 .

## 4. 계산 규칙과 검증 가능한 계약

기존 보고서의 JCGM 기본식을 다시 전개하지 않고, 실무에서 각기 다른 명칭을 같은 확률 사건으로 바인딩하는 최소식만 제시한다. 출처: JCGM 106:2012 §§7–9, https://doi.org/10.59161/JCGM106-2012 ; UKAS LAB 48 Appendix B/C, https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf .

### 4.1 측정 결과에 대한 적합성 판정

$$
p_c(I)=P(L\le X\le H\mid I)=\int_L^H g(x\mid I)\,dx,\quad
q(I)=1-p_c(I).
$$

g는 판정 시각까지 승인된 정보 I에 근거한 참값의 조건부 PDF(측정 단위의 역수), X는 실제 측정대상 특성이다. 이산 값은 해당 확률질량의 합을 쓴다. 유효한 교정/불확도 모델이 있고 위험 한도가 각각 α_C, α_P라면 제안하는 확정 상태는 다음과 같다.

$$
D(I)=
\begin{cases}
 A & q(I)\le\alpha_C,\\
 R & p_c(I)\le\alpha_P,\\
 H & \text{otherwise}.
\end{cases}
$$

α_C+α_P<1일 때 확정 상태가 겹치지 않는다. 계약이 양측의 부적합 방향별 증명을 요구한다면 총 부적합 확률이 아니라 해당 꼬리 조건으로 R을 판정하는 별도 프로필을 사용한다. 입력 누락/교정 무효/장비 범위 초과/모델 적용 외 상태는 정책상 H 또는 INVALID로 처리하여 출하를 막는다. 정규 단측·평탄 prior·일정 u에서 A_U=H−z_(1−α_C)u, 확정 R의 경계 H+z_(1−α_P)u. 양측 정규는 두 꼬리 합산 후 수치적 해를 사용한다. 위험 한도 2%, 5% 등은 계약 선택이지 JCGM이 전 업종에 강제하는 숫자가 아니다.

### 4.2 위험을 비교할 때 분모를 고정한다

C=실제 적합, B=실제 부적합, A=초기 또는 명시된 합격 사건, R=확정 불합격, H=유보, S_ship=최종 출하 사건. N은 해당 모집단 전체, n_A는 합격수, n_B는 실제 부적합수, n_C는 실제 적합수, FA=|A∩B|, FR=|R∩C|이다.

| 지표 | 식 | 분모/목적 |
|---|---|---|
| JCGM 특정 소비자위험 | P(B\|I)=q(I) (합격 판정에 대하여) | 해당 결과의 사후분포 |
| JCGM 특정 생산자위험 | P(C\|I)=p_c(I) (불합격 판정에 대하여) | 해당 결과의 사후분포 |
| JCGM 전체 소비자위험 | P(A∩B)=FA/N | 전체 평가품 |
| JCGM 전체 생산자위험 | P(R∩C)=FR/N | 전체 평가품(3상태 확장) |
| 합격품 중 부적합률 | P(B\|A)=FA/n_A | 실제 출하 평가에서는 A 대신 S_ship |
| 불량품 통과율 | P(A\|B)=FA/n_B | 실제 부적합품 |
| 양품 오불합격률 | P(R\|C)=FR/n_C | 실제 적합품 |
| 초기 합격률/유보율 | n_A/N, n_H/N | 전체 평가품 |
| 양품 합격률 | (n_A−FA)/N | 전체 평가품 대비 제대로 합격한 양품 |

근거: https://doi.org/10.59161/JCGM106-2012 . 실제 벤더가 제공하는 Minitab Expanded Gage R&R 문서는 joint misclassification과 conditional misclassification(참 부적합/적합 집단을 분모로 함)을 구별한다. 제품 10개를 작업자 3명이 각각 3회 측정하는 설명 예에서 공동 오합격 0.037, 공동 오불합격 0.055, 실제 불량품 조건부 통과 0.151, 실제 양품 조건부 오불합격 0.073을 보여준다. 이는 벤더 교육 예시이지 실제 공장 비율이 아니다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/interpret-the-results/all-statistics-and-graphs/ .

위 Minitab 예의 0.151을 JCGM 특정 위험 15.1% 또는 합격품 중 불량 15.1%로 읽으면 잘못된다. 제안: PFA 문자열만 가진 데이터는 위험 분모를 확인할 때까지 승인 증거에서 제외한다. N=0 또는 조건부 분모가 0이면 undefined(판정 불가)로 기록하며, 출하가 없어서 오합격이 0이라는 이유로 검사 개선을 승인하지 않는다.

### 4.3 산업 표본검사와 개별 계측을 혼합하면 안 된다

ISO 2859-1:2026은 로트 검사 스킴을 다루며 AQL, 표본 및 강화/완화/skip-lot 조건을 사용한다. 공식 공개 설명: https://www.iso.org/standard/2859-1 . 개별품 전수검사와 로트 표본검사는 서로 다른 처리 단위다.

**자체 유도(단순 IID 이항 예, ISO의 특정 표를 복제한 것이 아님):** 로트 불량률 p, 실제 부적합품을 검사에서 불량으로 표시할 확률 d_B, 실제 적합품을 검사에서 불량으로 표시할 확률 d_C라면

$$
\theta=p\,d_B+(1-p)d_C,\quad
P_{\rm lot\,accept}(p)=\sum_{j=0}^{c}{n\choose j}\theta^j(1-\theta)^{n-j}.
$$

n은 독립 표본 수(개), c는 허용 관측 불량수(개), θ는 관측 불량률. 유보를 보류로 두면 이진식만으로 처분할 수 없으므로 유보 후 처리까지 정의해야 한다. 유한 로트에서 비복원 표본·공유 장비 드리프트가 있으면 단순 IID 이항식을 그대로 쓰지 않는다. **예:** p=2%, 완벽한 검사 d_B=1, d_C=0, n=50, c=0인 가상 계획에서 로트 합격확률은 0.98^50≈36.42%. 이것은 개별 측정의 2% 소비자위험 계약과 전혀 다른 값이다. 표본계획의 실제 채택 표와 특성별 AQL은 not found(대상 공장 계약 없음). ISO 범위 근거 위 URL, 수학과 수치는 자체 유도.

### 4.4 비용 및 처분 정책의 최소식

현장에서 단순 합격과 가드밴드 선택이 달라지는 이유로 UKAS LAB 48 Example 13은 오합격 위험과 불합격 증가의 상충을 제시하며, ASME B89.7.3.1은 판정 규칙의 사전 명확화를 강조한다. JCGM 106은 비용을 포함한 위험 분석을 다룬다. https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf ; https://www.asme.org/codes-standards/find-codes-standards/guideline-for-decision-rules-considering-measurement-uncertainty-in-determining-conformance-to-specifications ; https://doi.org/10.59161/JCGM106-2012 .

**제안 모델(비용 단위는 원/개 또는 시뮬레이터 cost unit/개):**

$$
L_A(I)=c_{FA}q(I),\qquad L_R(I)=c_{FR}p_c(I),
$$

$$
L_H(I)=c_{\rm extra}+c_{\rm queue}+c_{\rm delay}
+E[\min_{d\in{\cal F}(I,I')} L_d(I,I')\mid I].
$$

c_FA는 잘못 출하한 부적합품의 추가 기대 손실, c_FR은 확정 불합격한 양품의 추가 손실, c_extra는 추가 검사비, c_queue/delay는 자원 점유·납기의 추가 비용이며 I'는 향후 실제 얻는 추가 측정 정보다. F는 위험 제약을 만족하는 행동 집합이다. 반복 H가 가능하면 유한 순차정책의 가치함수와 종료조건으로 해석한다. 두 행동 A/R만 있고 다른 비용이 없으면 A가 경제적으로 우세한 조건은 q≤c_FR/(c_FA+c_FR). 그러나 안전·고객 계약의 α_C가 더 작으면 그 임계값으로 계약을 완화할 수 없다.

공장 단위 목적함수의 예:

$$
J(\pi)=E[C_{\rm inspection}+C_{\rm maintenance}+C_{\rm waiting}
 +C_{\rm scrap/rework}+C_{\rm escaped}+C_{\rm delay}],
$$

$$
\min_\pi J(\pi),\quad
\sup_{I:\,D=A}q(I)\le\alpha_C,\quad
P(B\cap S_{\rm ship})\le\alpha_G,\quad
P(B\mid S_{\rm ship})\le\alpha_{\rm ship}.
$$

비용 항목 및 계약 조합은 자체 설계이며 실제 고객 계약이 요구하는 위험 종류만을 정확히 지정한다. 단일 비용 또는 겉보기 합격률만 개선한 정책을 승인하지 않는다. 해당 반도체/자동차 제조품의 실제 c_FA, c_FR, c_delay 및 재검사·정비 단가는 **not found**.

## 5. 공개 worked example과 독립 기준·정비 개입 자료

### 5.1 UKAS의 실무 예제 — 정규·이산·적격성 비율

UKAS, LAB 48, Edition 5, July 2024, 공식 공개 가이드 pp.23–24,31–33 및 Appendix B/C. https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf . JCGM 예제를 재수록하는 부분은 제외하고, 실무 계약 관점에서 추가 가치가 있는 예제를 골랐다.

| 사례 | 문서가 설정한 조건 | 결과/회귀 기대값 |
|---|---|---|
| Example 8: Zener breakdown voltage | 상한 -5.40 V, u=0.05 V 일정, PFA≤0.5%, 정규식. | z=2.575829, 정확 A_U=-5.52879 V, 문서 표시 -5.53 V. 전압의 음수 부호 때문에 더 작은 값이 합격 영역이다. 이진 FAIL은 확정 물리 부적합과 구별. |
| Example 13: 표면 거칠기 | 1.5–1.9, u=0.05(동일 거칠기 단위), DR1 양측 w=2u, DR2 단순 판정+u≤0.05(C95≥2). 예의 원문은 이 숫자의 물리 단위를 특정하지 않으므로 임의로 µm를 부여하지 않는다. | DR1 수용 구간 1.6–1.8. 결과 1.8에서 PFA 약 2.3%, 1.85에서 약 16%, 1.9에서 50%. DR2는 1.85 및 1.9도 합격하므로 불확도 적격성 제약만으로 개별 위험이 제한되지 않는다. |
| Example 14a: 이산 등급 | 적합 색상 견뢰도 등급 1.5, 2.0, 2.5. 관측 등급과 인접 두 등급을 각각 동일 확률로 가정. | 관측 1.5에서 PFA=1/3, 2.0에서 0, 2.5에서 1/3. 가운데의 0은 가능한 참 등급이 해당 세 값으로 제한된다는 가정에서만 성립. |
| Example 14b: 이산 확률 변경 | 인접 등급 0.25씩, 관측 등급 0.5의 조건부 질량. | 경계 등급 PFA 25%, 중앙 0. |

위 표는 출처 문서 예제를 자체적으로 요약/재계산한 것이다. 정규 기반 판정의 반올림된 임계값은 방향을 검산하고, 이산 등급에는 연속형 정규 CDF를 강제로 적용하지 않는다. 예 14의 여러 관측값 평균은 각 관측값의 실제 빈도에 의해 결정된다. 예제의 단순 평균을 실제 생산 모집단 전체 위험으로 사용하지 않는다.

### 5.2 실제 기준 계측의 구조 — NIST CD 및 ISO 15530-3

Michael W. Cresswell, Richard A. Allen, Ronald G. Dixson, William F. Guthrie, Christine E. Murabito, Brandon Park, Joaquin Martinez (2005), Report of Investigation of RM 8111: Single-Crystal Critical Dimension Prototype Reference Materials, NIST, Gaithersburg. NIST와 VLSI Standards, Inc.의 협업으로 반도체 CD 계측 교정용 기준 구조를 제작했으며 공식 초록은 9×11 mm 실리콘 시험구조 칩을 200 mm 캐리어 웨이퍼에 장착한 형태와 AFM-CD, 고해상도 TEM 격자면 계수의 SI 길이 추적성을 설명한다. https://www.nist.gov/publications/report-investigation-rm-8111-single-crystal-critical-dimension-prototype-reference .

**제안:** post-etch CD 모델의 기준값은 시뮬레이터 참값, 생산 CD 측정, 독립 AFM/TEM 등 참조 결과를 구별한다. 기준 웨이퍼를 가지고 있다는 이유만으로 실제 생산 웨이퍼의 모든 참값을 안다고 가정하지 않는다. 다른 형상·재료·recipe·측정 조건의 전이성을 별도 검증한다. ISO 15530-3:2011의 CMM 대체법은 자동차 치수 검사에서 실제 부품과 비슷한 교정 기준품으로 동일한 방식의 검사 불확도를 평가하는 설계 근거다. https://www.iso.org/standard/53627.html .

RM 8111 공식 조사 보고서의 공개 서지/초록은 확인했지만, 이번 추가 조사에서 생산품별 측정값, 독립 참값, 최종 판정·정비 이력 및 원자료를 연결한 다운로드 자료는 **not found**. RM 8111의 실제 측정 불확도 수치도 확인한 초록에 없으므로 **not found**. 기준물질의 존재 근거와 실제 제품 오합격률의 검증 데이터는 구분한다.

### 5.3 Mitutoyo의 정비 전후 교정 교육 사례 — 기준 측정과 조정의 분리

James G. Salsbury (2022), Test Uncertainty: Guide to the evaluation of measurement uncertainty in the conformity assessment of measuring instruments, 2nd ed., Mitutoyo America Corporation, Chapter 4 pp.29–38. https://www.mitutoyo.com/webfoo/wp-content/uploads/Test-Uncertainty-2nd-ed-Salsbury.pdf .

이 자료는 LH-600 높이 게이지를 대상으로 Check Master 기준 게이지와 비교하는 과정을 설명한다. 저자가 일부 세부를 변경·생략한 교육 사례이므로 실제 고객 장비의 원시 이력으로 표시하지 않는다. 다음은 설명 중 세 시험점을 골라 재구성한 값이다.

| 명목 높이(mm) | 기준 길이(mm) | 정비 전 오차(µm) | 정비 후 오차(µm) | 장비 허용오차(µm) |
|---:|---:|---:|---:|---:|
| 200 | 199.9996 | +1.0 | +0.5 | ±1.3 |
| 300 | 299.9998 | +1.6 | −0.5 | ±1.4 |
| 400 | 399.9993 | +1.9 | +0.7 | ±1.5 |

출처: Salsbury 2022, §4 pp.30–32, 위 URL. 오차 e=1000(m_mm−x_ref,mm) µm. 300/400 mm의 정비 전 예는 단순 판정에서 실패하고 정비 후에는 통과한다. 저자는 200 mm 시험점의 test uncertainty ±0.7 µm와 최대허용오차 ±1.3 µm를 사용해 TUR≈1.9로 설명하고, 예의 단순 1:1 규칙에서는 적격성 비율을 충족한다고 설명한다. 1:1과 4:1은 서로 다른 계약이다. 이 예로 제품별 특정 위험을 보장하지 않는다.

개입 순서는 **as-found(청소 전 최초 측정) → 청소/정비 → 조정값 획득용 측정 및 필요시 조정 → as-left(최종 검증)** 이다. 조정용 측정값은 자체 보정의 입력이며 마지막 적합성 시험과 목적이 다르다. 제안: 조정용 측정과 성능 검증용 측정을 별도 이벤트 및 데이터셋으로 저장하고 가능하면 독립 기준기/다른 관측으로 검증한다. 이 교육 사례에서 정비시간, 작업자 공수, 실제 독립 생산품 품질 변화 및 정비의 경제적 효과는 **not found**. 출처 동일.

### 5.4 공개 가이드와 실행 가능 도구

| 자료 | 공개 수준과 이용 계획 |
|---|---|
| JCGM/BIPM | 공식 가이드 목록에서 JCGM 106:2012와 101:2008, GUM-6:2020 원문 링크 확인. 이번 목록에는 GUM-5:2026(Examples)도 포함된다. https://www.bipm.org/en/web/guest/publications/guides ; https://www.bipm.org/en/committees/jc/jcgm/publications/ ; https://doi.org/10.59161/YNLY8209 . 106의 DOI 직접 페이지는 접속 오류였으나 공식 목록을 통해 PDF 텍스트에 접근했다: https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1775224174499&version=1.19 . |
| UKAS LAB 48 | 공개 예제 및 Appendix C 계산. Excel NORM.S.INV를 사용한 정규 단측 가드밴드가 Example 8에 명시되어 있으므로 동일 숫자를 골든 케이스로 변환 가능. https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf |
| Minitab | 확장 Gage R&R, misclassification 및 VDA 5의 방법/해석 공개. 제품 구현 전체가 오픈소스라는 근거는 not found. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/methods-and-formulas/methods-and-formulas/ |
| Suncal | 기존 보고서가 확인한 공개 구현 후보. 이번에는 동일 오픈소스 검색을 반복하지 않고 기존 후보를 연결한다. https://github.com/sandialabs/suncal ; https://sandialabs.github.io/suncal/ . 별도 실행이나 개별 벤더 알고리즘과 동등성 인증은 하지 않았다. |
| 아래 Python 코드 | 이번 조사에서 실제 실행한 독립 합성 검증. 코드와 원수, 분포, seed를 모두 공개한다. vendor PFA 엔진의 오픈소스 구현 또는 원시 교정자료 제공은 not found. |

## 6. 실무 규칙을 실제로 비교한 추가 합성 시험

### 6.1 설계 및 합격 계약

기존 보고서의 단측 정규 prior 실험을 복제하지 않고, Fluke 양측 시험점 숫자와 RDS라는 별도 현장 규칙을 비교한다. 입력 근거: https://media.fluke.com/76402298-7fe5-44a9-b539-b2ce0001cc80_original%20file.pdf . 표준편차, 모집단, 계약, 교정 이탈은 자체 설정이다.

- 편차 단위 nA, 규격 [-350,350], 매뉴얼 예의 U=55 nA. 추가 가정 k=2, u=27.5 nA. 단회 측정 M=X+uE, E~N(0,1), X와 독립.
- 모집단 중심형: X~N(0,120²) nA. 경계형: X=sign×(350+V) nA, sign은 독립 ±1 동확률, V~Uniform(-100,100) nA. 경계형은 부적합과 적합이 비슷하게 혼합되도록 만든 가상의 도전 시험이다. 실제 Fluke 기기/반도체 공정 분포가 아니다.
- 각 N=1,000,000, NumPy RNG seed=4802026, 동일 모집단의 모든 규칙에 동일 참값과 측정 오차를 사용했다. 재측정 시 별도 E2를 사용.
- 네 규칙의 **합격** 반폭만 비교한다. 단순 A=350, RDS A≈345.65156, U 방식 A=295, 2% 특정 위험 목표 A≈293.52190 nA. 모두 확정 R은 공통으로 |M|>405 nA, 나머지 H. 이는 합격선의 효과를 분리하기 위해 설정한 자체 3상태 시험이며 벤더의 실제 기본 이진 처분이나 Rule 3 전체를 그대로 구현한 것이 아니다.
- 예시 계약: 특정 합격위험 2% 이하(승인된 조건부 모델), 실제 최종 합격품 중 불량 2% 이하, 별도의 생산성 최소 요구. 실제 계약 미제공이므로 승인값으로 간주하지 않는다. 확정 R의 공통 경계는 이 비교 목적의 2u 가드이지 생산자위험 2%를 주장하지 않는다.
- 승인 시에는 명목 사후 위험, 독립 라벨 검증, 교정 변경 스트레스 및 출하 조건을 함께 확인한다.

### 6.2 명목 결과 (실제 실행)

| 모집단 | 규칙 | A 개수 | R 개수 | H 개수 | FA 개수 | FR 개수 |
|---|---|---:|---:|---:|---:|---:|
| 중심형 | 단순 | 995525 | 1006 | 3469 | 703 | 30 |
| 중심형 | RDS | 995004 | 1006 | 3990 | 595 | 30 |
| 중심형 | w=U | 983402 | 1006 | 15592 | 22 | 30 |
| 중심형 | 2% 목표 | 982855 | 1006 | 16139 | 18 | 30 |
| 경계형 | 단순 | 500411 | 227652 | 271937 | 54861 | 1220 |
| 경계형 | RDS | 478893 | 227652 | 293455 | 44808 | 1220 |
| 경계형 | w=U | 228060 | 227652 | 544288 | 1221 | 1220 |
| 경계형 | 2% 목표 | 221072 | 227652 | 551276 | 1039 | 1220 |

중심형 실제 적합 N_C=996431, 경계형 N_C=500246. 공통 R로 비교했으므로 동일 모집단에서 FR가 같은 것은 설계대로다.

| 모집단 | 규칙 | 겉보기 합격률(%) | 전체 FA/N(%) | FA/A(%) | FA/A 단측 95% 상한(%) | 양품 합격률(%) |
|---|---|---:|---:|---:|---:|---:|
| 중심형 | 단순 | 99.5525 | 0.0703 | 0.070616 | 0.075155 | 99.4822 |
| 중심형 | RDS | 99.5004 | 0.0595 | 0.059799 | 0.063990 | 99.4409 |
| 중심형 | w=U | 98.3402 | 0.0022 | 0.002237 | 0.003194 | 98.3380 |
| 중심형 | 2% 목표 | 98.2855 | 0.0018 | 0.001831 | 0.002716 | 98.2837 |
| 경계형 | 단순 | 50.0411 | 5.4861 | 10.963188 | 11.036102 | 44.5550 |
| 경계형 | RDS | 47.8893 | 4.4808 | 9.356579 | 9.426085 | 43.4085 |
| 경계형 | w=U | 22.8060 | 0.1221 | 0.535385 | 0.561210 | 22.6839 |
| 경계형 | 2% 목표 | 22.1072 | 0.1039 | 0.469983 | 0.494623 | 22.0033 |

출처: 본 절 자체 실행(§6.5 코드). 확률/위험 정의의 원천 https://doi.org/10.59161/JCGM106-2012 ; 이항 신뢰구간 정의 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

**판정:** 중심형에서 2% 전체 또는 합격품 조건부 한도만 보면 단순/RDS도 좋게 보인다. 그러나 경계형에서 합격품 조건부 한도를 크게 초과하며, §3.2의 평탄 사후 가정에서는 개별 경계 위험 계약도 만족하지 못한다. w=U는 경계형 합격품 오염률 0.54%지만 그 가정에서 특정 위험 상한 2%는 초과(2.275%)한다. 2% 목표 규칙은 명목 평탄 근사의 특정 위험 기준에 맞고 두 합성 모집단의 조건부 위험도 낮으나, 실제 사후분포의 유효성과 교정 상태가 별도로 확인되어야 한다. 또한 경계형에서는 55.1276%가 유보이므로 처리 자원과 수율 제약 없이 채택할 수 없다.

IID 조건에서 단측 신뢰상한은 BetaQuantile(0.95; FA+1,n_A−FA)(FA<n_A)이고 모든 합격이 실패이면 1이다. n_A=0이면 판정 불가. 표의 신뢰구간은 합성 IID 검사 대상 조건에서의 결과이며, 로트·시간 공유 오차가 있는 실장비의 통계 보증이 아니다.

### 6.3 교정 이탈과 재검사 정책

같은 X와 E1에 대해 실제 오차 모델만 변경하고 명목 2% 가드밴드를 그대로 사용했다. b=-15 sign(X) nA는 양 경계에서 관측을 중심 방향으로 당기는 가상의 비선형 잔류 편향(실제 현장 파라미터는 아님), u'=1.5u는 측정 산포 증가다. 유보품만 추가 독립 측정을 한 번 받고 동일 합격 한계를 통과하면 합격시키는 정책도 시험했다. 초기에 합격한 품목은 유지하고 초기 확정 R은 재검사하지 않는다.

| 모집단 | 변형 | 최종/해당 A 개수 | FA 개수 | FA/A(%) |
|---|---|---:|---:|---:|
| 중심형 | 명목 단회 | 982855 | 18 | 0.001831 |
| 중심형 | 유보품 추가 1회 통과 선택 | 988646 | 30 | 0.003034 |
| 중심형 | 중심방향 15 nA 편향 | 987664 | 66 | 0.006682 |
| 중심형 | 오차 표준편차 50% 증가 | 979198 | 108 | 0.011029 |
| 경계형 | 명목 단회 | 221072 | 1039 | 0.469983 |
| 경계형 | 유보품 추가 1회 통과 선택 | 295423 | 2018 | 0.683088 |
| 경계형 | 중심방향 15 nA 편향 | 293854 | 4057 | 1.380618 |
| 경계형 | 오차 표준편차 50% 증가 | 233627 | 8187 | 3.504304 |

출처: §6.5 실제 자체 실행. 결론은 오차 산포 증가에서 합격품 중 부적합 위험 2% 계약을 명백히 넘었다는 것이다. 다른 변형이 전체 평균에서 아직 2%를 넘지 않았다고 해서 특정 위험도 만족한다고 볼 수 없다.

**고정된 경계 부적합품의 반례(자체 유도):** x가 상한을 아주 조금 초과하는 경우, 먼 하한 꼬리를 무시하고 명목 단회 통과확률 p≈0.02, 확정 R 확률 r≈0.02275이다. 초기 H의 확률은 1−p−r이고 독립적으로 재측정한 뒤 통과를 채택할 때 최종 통과율은 p+(1−p−r)p≈0.03915(3.915%). 이는 참값 조건부 반복시험 위험으로, 합격품 중 불량과는 다른 분모다. 재측정 허용 규칙을 전체 정책으로 검증해야 한다. 단순 선택 정책이 아닌 두 측정의 공동 likelihood 및 의도된 중단 규칙을 저장하는 것을 권고한다. 위험의 개념적 근거: https://doi.org/10.59161/JCGM106-2012 ; 반복 및 보고 규칙의 실무적 근거 https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf .

### 6.4 명목 위험과 출하 수율 검증 계약의 구현

제안 검증 레이어:

| 테스트 | 수용 기준 |
|---|---|
| 골든 케이스 | UKAS Zener -5.53 V 표시값, roughness 양측 1.6–1.8, discrete 1/3 및 1/4 경계 확률; Fluke U 방식 295 nA 및 RDS 식을 독립 수식으로 대조. |
| 모집단별 위험 | 정상·경계 집중·편향/산포 이탈 각각에 대해 FA/N, FA/A, FA/N_B, FR/N, FR/N_C와 A/R/H를 기록; 적용 계약별 분모 확인. |
| 특정 위험 | 모든 합격 영역의 최악 조건부 위험을 승인된 분포로 계산. 유한 격자만으로 연속 공간의 상한을 보장할 수 없으면 해석적/수치 상한 또는 보수 여유가 필요. |
| 최종 출하 | 재검사, 우회 및 예외 승인을 포함한 최종 출하 사건에 대해 같은 계약 검증. |
| 교정 유효성 | 정비/교정 이력의 검증 기간이 만료되거나 운전 조건이 증거 범위를 벗어나면 출하 차단. |
| 생산성 | 양품 출하량, 유보 대기, 검사/정비 시간, 지연을 함께 비교. 전부 유보하는 정책은 승인되지 않음. |
| 독립 검증 | 확률모형 fit에 사용하지 않은 기준 측정이나 알려진 합성 참값에서 검증. 실제 장비 검증은 별도. |

근거: https://doi.org/10.59161/JCGM106-2012 ; https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; 위 Fluke URL. 모든 승인 절차는 자체 제안이다.

### 6.5 실행 코드 (Python/NumPy/SciPy)

다음은 실제 실행한 핵심 코드다. 표의 단측 상한까지 재현할 수 있다. RNG 호출 순서를 바꾸면 원수는 달라진다. scipy의 정규 CDF 및 beta quantile 사용법: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.beta.html . 난수 도구: https://numpy.org/doc/stable/reference/random/generator.html .

~~~python
import numpy as np
from scipy.stats import norm, beta
from math import sqrt

rng = np.random.default_rng(4802026)
n = 1_000_000
sign = rng.choice([-1, 1], n)
pop = {
    "center": rng.normal(0, 120, n),
    "edge": sign * (350 + rng.uniform(-100, 100, n))
}
e1 = rng.normal(size=n)
e2 = rng.normal(size=n)
S, U, u = 350., 55., 27.5
aR = sqrt(S*S-U*U)
a2 = S - norm.isf(.02)*u
rules = {"simple":S, "RDS":aR, "w=U":S-U, "2%":a2}

def upper95(f, a):
    if a == 0:
        return np.nan
    if f == a:
        return 1.
    return beta.ppf(.95, f+1, a-f)

print("aR", aR, "a2", a2, "TUR", S/U)
for name, a in rules.items():
    q = norm.sf((S-a)/u) + norm.cdf((-S-a)/u)
    print(name, "nominal edge q", q)

for pn, x in pop.items():
    c = np.abs(x) <= S
    m = x + u*e1
    print(pn, "N_C", c.sum())
    for name, a in rules.items():
        A = np.abs(m) <= a
        R = np.abs(m) > S+U
        H = ~(A|R)
        fa = (A&~c).sum()
        fr = (R&c).sum()
        print(name, A.sum(), R.sum(), H.sum(), fa, fr,
              100*fa/A.sum(), 100*fa/n,
              100*(A&c).sum()/n, 100*upper95(fa,A.sum()))
    a = a2
    A = np.abs(m) <= a
    R = np.abs(m) > S+U
    H = ~(A|R)
    Ar = A | (H & (np.abs(x+u*e2)<=a))
    print("retry", Ar.sum(), (Ar&~c).sum(),
          100*(Ar&~c).sum()/Ar.sum())

    for label, mm in [
        ("bias towards zero", x-15*np.sign(x)+u*e1),
        ("u inflates", x+1.5*u*e1)
    ]:
        A = np.abs(mm) <= a2
        R = np.abs(mm) > S+U
        print(label, A.sum(), R.sum(), (A&~c).sum(),
              100*(A&~c).sum()/A.sum())
~~~

유의: a2는 단측 정규 양자수의 수치 계산이다. 이 예에서는 반대 꼬리가 극히 작아 표시 정밀도에서는 차이가 없지만, 다른 폭/불확도에서는 양측 적합확률 자체를 풀어야 한다. 코드의 참값 x는 평가 단계에서만 사용된다. 편향 주입에서 x를 이용한 sign은 가상의 장비 오차 생성 함수이지 판정 알고리즘 입력이 아니다. 이 코드는 실물 데이터 적합이나 운영 장비 검증, DES 시간/용량 통합 테스트를 수행한 것이 아니다.

## 7. 정비가 소비하는 용량: 위험과 결합하는 실무 방법

### 7.1 정비 주기를 고정 상수 대신 이력 기반으로

ILAC/OIML (2022), ILAC G24:2022 / OIML D 10:2022, Guidelines for the determination of recalibration intervals of measuring equipment, §§4–6. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

공개 지침은 필요한 불확도, 장비 위험과 과거 교정 결과 등을 기반으로 최초 주기를 설정하고, 교정 사이의 중간 확인과 교정 이력을 유지하도록 한다. 특정 분야 규정이 정하지 않는 한 모든 장비의 보편 최적 주기를 하나로 제시하지 않는다. 다음은 §6에 제시되는 방법을 TAKT 상태 변수와 연결한 것이다.

| 방법 | 실무 입력 | TAKT 레버/검증 |
|---|---|---|
| 자동 조정(staircase), 달력 시간 | 교정에서 관찰된 허용범위 대비 편차 | 다음 주기의 연장/유지/단축, 과도한 연장은 영향 제품수/재검사 부담으로 검증 |
| 관리도, 달력 시간 | 주요 교정점의 시간 경과 편차·산포 | 장비 drift 상태와 중간확인 트리거 |
| 실제 사용시간 | 사용시간·마모량 | 달력 시간과 동작 누적시간을 분리 |
| 사용 중 확인/black box | 주요 기능의 중간 확인값 | 기준품 확인 실패 시 검사 중단 및 정밀 교정 예약 |
| 기타 통계적 방법 | 충분한 이력, 개별/계열 데이터 | 후보 정책의 모형 유효성 및 불확도 검증 |

출처: ILAC G24 / OIML D10:2022 §6.2–6.7, 위 URL. 예를 들어

$$
T_{next}=
\begin{cases}
\min(T_{max},k_+ T)& |e|/MPE\le h_1,\\
T&h_1<|e|/MPE\le h_2,\\
\max(T_{min},k_- T)& |e|/MPE>h_2 .
\end{cases}
$$

이는 staircase를 구현하기 위한 자체 제안식. T는 기존 교정주기(일 또는 사용시간), k_+>1, 0<k_-<1, h_1,h_2는 무차원 편차 비율 임계값, e와 MPE는 동일 물리 단위. 정확한 k/h/최대 주기는 장비/고객 계약에 따르며 보편 수치는 **not found**. U를 포함한 장비 상태 판정과 마지막 유효 확인일을 함께 사용한다.

### 7.2 반도체 정비시간과 검사 용량의 원장

SEMI E10-0422는 설비 RAM/이용률 및 MTBF, MCBF, MWBF, MTTR, MTTPM, MTOL 등을 정의하는 범위가 공개되어 있다. SEMI의 Thomas Pomorski (2009 개정 소개, SEMI 웹 기술 글) 및 공개 Equipment RAMP 교육 자료는 E10과 E79 생산성 지표의 연결을 설명한다. 출처: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics .

**제안 원장:** 생산(productive), 대기(standby), 엔지니어링(engineering), 예정 비가동(scheduled downtime), 비예정 비가동(unscheduled downtime), 비계획 시간(non-scheduled)을 서로소 상태로 기록한다. 이 6개 상태는 SEMI 공개 산업 보고서의 도식/설명에 나온다. 출처: SEMI, 2024 공개 산업 보고서, Chapter 10 p.7, https://www.semi.org/sites/semi.org/files/2024-02/MRHIEP-Final-report-for-publication.pdf ; 위 E10 공식 초록. 내부 AMS의 off/idle/full-power/ramp-up 운전상태와 이 장비시간 분류는 1:1 대응한다고 가정하지 않는다.

$$
T_{obs}=T_{prod}+T_{standby}+T_{eng}+T_{SDT}+T_{UDT}+T_{NS}.
$$

각 T는 설비 한 대의 관측기간 초 또는 분. 클러스터 장비/병렬 설비에는 단위 및 시간 합산을 별도로 지정. 예정된 검사기 교정과 보전 때문에 실제 장비가 사용 불가하면 해당 기간을 적합한 downtime 하위 상태로 기록한다(매핑은 현장 정의와 E10 전문 확인 필요). 엔지니어링 확인으로 쓰인 시간과 비가동을 같은 기간에 중복 부과하지 않는다.

자체 내부 지표(공식 E10 식을 인용하는 것이 아님):

$$
A_{plan}=\frac{T_{plan}-T_{unavailable,plan}}{T_{plan}},\qquad
T_{free}^{inspect}=T_{plan}^{inspect}-T_{unavailable,plan}^{inspect}-T_{other}^{inspect},
$$

$$
N_1t_1+N_2t_2+\sum_k t_{{check},k}\le T_{free}^{inspect}.
$$

T_plan은 사전에 지정된 계획 가동시간, T_unavailable,plan은 그 안에서의 사용불가 기간 합집합 길이, T_other는 계획시간 중 별도 점유시간(중복 없음), t_1/t_2는 초기/추가 검사 단위 서비스시간, N_1/N_2는 검사 횟수, t_check는 검사 사이 기준 확인의 서비스시간. 시간 단위는 초 또는 분, 개수는 횟수. 검사기 한 대의 시간 예산식으로 작업자/상위 검사 장비도 자원별 제약을 둔다. 공식 E10/E79의 세부 계산식을 확인하기 전에는 내부 지표의 이름을 공식 E10 가용률/OEE로 내보내지 않는다.

**자체 산술 예:** 검사기 한 대, 계획 480 min, 교정 및 정비 45 min, 기타 자원점유 없음, 단회 검사 1 min/개, 상위 재검사도 같은 장비에서 3 min/개라는 가정이라면 435 min이 남는다. 최초 검사 300개 중 60개 유보라면 300+180=480 min이 필요해 45 min의 미처리 작업이 남는다. 교정 전후 오합격 감소로 비용이 낮아질 수 있어도 이 미처리·납기 손실을 누락해서는 안 된다. 숫자는 실제 장비 데이터가 아니며 본 절에서는 시간 큐의 DES 실행을 하지 않았다. 실제 서비스시간과 정비시간은 **not found**.

### 7.3 정비 개입의 독립 검증과 제품 영향 평가

NI는 조건부 교정 결과가 나올 때 고객이 제품/공정 영향 평가를 수행하도록 안내한다. Mitutoyo는 정비·조정 전후 비교와 조정값 측정을 구별한다. ILAC G24/OIML D10은 교정 이력을 모으고 중간 확인을 운영한다. https://www.ni.com/en/shop/services/hardware/calibration-services/calibration-services-guard-band-implementation.html ; https://www.mitutoyo.com/webfoo/wp-content/uploads/Test-Uncertainty-2nd-ed-Salsbury.pdf ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

이 근거를 TAKT 실험 설계에 연결한다.

| 개입 레이블(제안) | 직접 바꿀 상태 | 독립 평가 |
|---|---|---|
| decision_rule_change | 판정 함수 및 처리 경로 | 동일 원시 측정, 동일 참값으로 A/R/H/출하 변화만 비교 |
| calibration_only | 보정관계, 보정값/불확도 추정, 유효기간 | 장비 물리 오차가 자동으로 0이 되지 않음; 기준값으로 새 보정 검증 |
| inspect_instrument_adjustment / repair | 검사기 오차 b, 산포, 상태 및 다운타임 | 고정 기준품의 as-found/as-left, 독립 검증. 실제 제품 상태 불변이어야 함 |
| production_machine_maintenance | 제품 물리 모델, 공정 산포/결함, 다운타임 | 검사기 고정 또는 그 영향을 조정한 독립 기준 측정으로 참 적합률 확인 |
| inspection_sampling_change | 검사 대상 및 표본계획, 검사시간 | 개별 오분류율과 로트 위험을 분리; 미검사품의 참 품질 추정 |
| referee_retest | 더 나은 측정, 추가 정보·점유시간 | 최초 측정과 상위 검사를 구분; 실제 최종 출하 검증 |

권장 이벤트 시간 순서: last_known_good_check → 제조·검사 제품/로트/시험점 링크 → as_found → 영향 구간/제품 격리 → 청소·조정·수리 → as_left → 승인 및 재가동. as-found가 부적격/조건부일 때 무조건 그 이전 모든 품목을 불량으로 간주하지 않고, 마지막 확인부터의 영향 범위를 먼저 만들고 재검사/추적/출하 위험을 평가한다. 이 이벤트 순서는 위 지침/사례로부터 도출한 제안이지 모든 사업장의 법정 강제 절차를 의미하지 않는다.

### 7.4 실제 기준값도 불확실하다

시험용 기준기의 측정값 r과 생산 측정값 m을 비교할 때

$$
d=m-r,\qquad
u_d^2=u_m^2+u_r^2-2\,\mathrm{Cov}(m,r).
$$

d와 각 u는 물리량 단위. 동일 기준 계통/환경을 공유하면 공분산 항을 무시하지 않는다. 기준 측정의 적합확률도 경계에 걸쳐 확정 라벨이 없을 수 있다. 그런 경우 불확실 라벨을 확정 참값으로 바꾸지 않고, 충분한 정밀 참조나 사전에 합의한 확률 라벨 평가를 적용한다. 근거: JCGM GUM https://doi.org/10.59161/JCGM100-2008E ; VIM 참조값/추적성 https://jcgm.bipm.org/vim/en/5.18.html ; ISO 15530-3 https://www.iso.org/standard/53627.html .

독립 검증 샘플은 단순히 현재 불합격품만 뽑지 않고 A/R/H 각각 및 미검사품에서 계약에 따른 확률표본을 얻는다. 경계 도전 시험을 의도적으로 과대표집하면 실제 양산 위험 추정에는 모집단 가중치를 별도로 사용한다. 이는 위험 정의를 제대로 적용하기 위한 자체 실험 제안이다. JCGM 106의 모집단과 특정 결과 위험 구분: https://doi.org/10.59161/JCGM106-2012 .

## 8. 현장과 학술적 방법 사이의 간극 및 채택 판정

| 쟁점 | 현장 근거 | 판정 |
|---|---|---|
| 고정 TUR와 단순 판정 | 실제 서비스 옵션, 치수 계측 교육 자료에서 사용. UKAS의 적격성 비율 제한 사례도 경계에서 50% 위험. https://www.ni.com/en/shop/services/hardware/calibration-services/calibration-services-guard-band-implementation.html ; https://www.mitutoyo.com/educational-resource/decision-rules-tar-and-tur/ ; https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf | 관행으로 등록; 개별 위험 계약을 자동 만족한다는 일반화는 반려. |
| 확장불확도 가드밴드/RDS | Fluke 서비스 매뉴얼의 선택 가능한 계산법. https://media.fluke.com/76402298-7fe5-44a9-b539-b2ce0001cc80_original%20file.pdf | 위험 검증용 후보로 채택. 분포 불명 상태에서 2% 보증 주장 반려. |
| 개별 posterior vs 공정 prior | GPS 공개 미리보기는 해당 규칙이 측정대상에 대한 사전 지식의 영향을 고려하는 목적이 아님을 설명한다. JCGM은 모집단 모델을 포함할 수 있다. https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-14253-1-2017-en.html ; https://doi.org/10.59161/JCGM106-2012 | GPS 프로필과 공정 prior 최적화 프로필을 분리. 계약에 따라 적용. |
| 사내 MSA 적격성 = 제품 위험 보증 | AIAG/VDA 5는 측정시스템/공정 적격성, Minitab은 오분류를 별도 산출. https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/interpret-the-results/all-statistics-and-graphs/ | 적격성 게이트와 판정 게이트를 각각 채택. |
| 유보=양품 또는 유보=불량 | NI/Tektronix의 조건부 보고 관행. https://download.tek.com/document/Tektronix%20-%20Decision%20Rule%20Guide_2024_01252024.pdf ; https://www.ni.com/en/shop/services/hardware/calibration-services/calibration-services-guard-band-implementation.html | A/R과 분리; 계약에 따른 재검사·승인 경로 없으면 미출하. |
| 정비 직후 양품률 개선 = 공정 개선 | 정비 전후 교정은 장비 오차를 대상으로 하는 별도의 증거. https://www.mitutoyo.com/webfoo/wp-content/uploads/Test-Uncertainty-2nd-ed-Salsbury.pdf | 실제 생산품의 독립 참조가 개선되었는지 확인하지 않으면 공정 효과 주장 보류. |
| 개별 예외의 위험보다 평균 수율을 우선 | 가드밴드 선택에 수율/위험 상충이 존재. https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf | 위험 계약 하드 제약 후 비용/용량 최적화. |

### 증거의 한계 및 공개되지 않은 항목

- **확인:** 기존 X048 원문과 JCGM 공식 목록/106 PDF 텍스트, UKAS LAB 48 전문 텍스트의 관련 절, Fluke 매뉴얼 관련 본문/페이지 이미지, Tektronix 문서 본문/페이지 이미지, NI 웹 정책, VDA/AIAG/SEMI 공식 공개 설명, ASTM/ISO/ASME 공개 서지, Minitab 통계 방법, OIML 교정주기 지침 관련 페이지, Mitutoyo 교육 사례 및 NIST 기준품 공식 조사 서지.
- **접근 한계:** 사용자 seed의 BIPM DOI 직접 페이지는 캐시 오류였으나 BIPM 가이드 목록 및 그 목록의 106 PDF 링크로 내용을 확인했다. 일부 UKAS, JCGM, Mitutoyo 및 IATF PDF 화면 조회는 실패해 읽을 수 있는 본문 텍스트를 사용했다. NCSLI 직접 열기는 403이어서 공식 검색 색인의 공개 설명을 사용했다. Keysight 관련 IMEKO 직접 원문은 캐시 오류로 서지 및 벤더 재인쇄 설명 범위만 사용. SEMI 보고서의 해당 도식은 검색에서 노출된 공개 페이지 설명으로만 확인했다. 유료 표준 전문 및 최신 고객별 요구조항은 미확인.
- 실제 자동차/반도체 생산품 ID별 원시 측정, 독립 기준값과 불확도, 규격, 판정, 출하 및 정비 이벤트가 모두 결합된 공개 데이터: **not found**. 기존 NIST 웨이퍼 MSA 자료 및 이번 RM 8111 기준물질, Mitutoyo 교육 사례를 서로 다른 부분 검증으로 활용할 수는 있으나 통합 실물 검증을 대신하지 못한다.
- 글로벌 현장에서 각 벤더 판정 규칙의 실제 적용 비중, 부적합 유출률 및 실측 양품 손실, 계측기별 drift 분포, 실제 검사/정비 시간과 비용, 특정 반도체 고객 위험 한도: **not found**.
- 오픈소스 Suncal과 벤더 내부 상용 PFA 도구의 계산 일치 여부: **not found / 미실행**.
- §6의 두 모집단 각각 백만 표본 합성 실행은 수행했으나 실제 TAKT 코드 연결, 실제 기준품 계측, DES 정비/검사 큐 실행 및 실제 공장 위험 인증은 수행하지 않았다. 정규분포, 오차 규모 및 위험 계약 2%, 용량 예시는 연구자가 선택한 시험 가정이다. 실제 운영 값의 확정이 아니다.

## 9. 이 관점에서 우리 사례에 바뀌는 것 → 근거 URL

| 권고 ID | TAKT에 새로 반영할 변경 | 출처 URL |
|---|---|---|
| X048-P01 | 검사 시스템 적격성(MSA/TUR/Q_MP)과 개별 적합성 판정, 실제 출하 권한을 세 개 게이트로 분리 | https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf |
| X048-P02 | 교정/제품별 판정 프로필과 Pass*/Fail*/DATA ONLY 보존. 조건부를 합격으로 자동 변환 금지 | https://download.tek.com/document/Tektronix%20-%20Decision%20Rule%20Guide_2024_01252024.pdf ; https://www.ni.com/en/shop/services/hardware/calibration-services/calibration-services-guard-band-implementation.html |
| X048-P03 | U 방식, RDS, 단순 판정을 후보로 저장하되 위험 정의/분포/가드밴드가 합의된 한도를 충족하지 못하면 반려 | https://media.fluke.com/76402298-7fe5-44a9-b539-b2ce0001cc80_original%20file.pdf ; https://doi.org/10.59161/JCGM106-2012 ; 본 보고서 §6 |
| X048-P04 | UKAS 전압·거칠기·이산 등급 사례 및 Fluke 시험점을 회귀 테스트에 추가. 음수 규격·반올림·양측 위험 합산 검산 | https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf ; https://store.astm.org/e0029-22.html ; https://media.fluke.com/76402298-7fe5-44a9-b539-b2ce0001cc80_original%20file.pdf |
| X048-P05 | 웨이퍼 계측의 load/unload, 반복, drift, tool matching을 분리. 기준품 비교·상관·적용 조건 기록 | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://www.nist.gov/publications/report-investigation-rm-8111-single-crystal-critical-dimension-prototype-reference ; https://www.iso.org/standard/53627.html |
| X048-P06 | as-found/조정용 측정/as-left 및 제품 영향 범위 레이블과 교정 주기 레버 추가 | https://www.mitutoyo.com/webfoo/wp-content/uploads/Test-Uncertainty-2nd-ed-Salsbury.pdf ; https://www.ni.com/en/shop/services/hardware/calibration-services/calibration-services-guard-band-implementation.html ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |
| X048-P07 | 검사와 정비의 시간상태·작업자/검사기 점유·미처리 WIP를 원장에 남기고 비용 및 위험 하드 제약으로 평가 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://doi.org/10.59161/JCGM106-2012 |
| X048-P08 | 로트 표본 계획을 개별 검사 판정과 별개로 버전 관리하고, 재검사 및 최종 출하까지 분모를 추적 | https://www.iso.org/standard/2859-1 ; https://doi.org/10.59161/JCGM106-2012 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/interpret-the-results/all-statistics-and-graphs/ |
| X048-P09 | 중심/경계 모집단·교정 이탈·유보품 재검사 스트레스로 명목 위험의 실패를 재현하고 모든 유보 정책의 처리량도 검증 | https://doi.org/10.59161/JCGM106-2012 ; https://www.ukas.com/wp-content/uploads/2023/05/LAB-48-Decision-rules-and-statements-of-conformity.pdf ; 본 보고서 §6 실제 합성 실행 |
