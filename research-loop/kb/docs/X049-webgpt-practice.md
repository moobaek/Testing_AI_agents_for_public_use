---
id: X049-webgpt-practice
question_id: X049
domain: quality-metrology-maintenance
source: webgpt-practice
title: 측정기·작업자 간 반복재현성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #26 — 측정기의 차이를 공정 이상으로 잘못 진단하면 AMS가 불필요한 정비와 조정을 추천할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X049 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X049 현장 실무 보고서 — 측정시스템 능력 입증, 공정변동 분리 및 검사·정비 정책의 검증

- 조사일: 2026-11-28.
- 관점: 제조 현장의 품질관리 절차, 자동차·반도체 산업 지침, 교정기관, 측정 및 통계 소프트웨어의 실행 계약. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X049/webgpt.md (master에서 읽음, blob e468e892ea8c59d05f5d61a5572bc104c94b6319). 이미 다룬 일반 ANOVA, AIAG 90행 예제, NIST 저항률 데이터의 상세 재계산과 학술 논쟁은 되풀이하지 않는다. 다만 질문의 필수 식과 시드 출처는 간략히 연결한다. 신규 중심 자료는 SEMI E89/E10/E79, Bosch Booklet 10, VDA 5.3, ISO의 개정판, IATF FAQ, ILAC, SAS/JMP, NIST SRM 2323이다.
- 판정 용어: **확립** = 표준의 공개 범위 또는 명시적 모형 가정 하의 계산, **관행** = 특정 산업·고객·벤더의 공개 절차 및 수치, **조건부/논쟁** = 적용범위 또는 방법에 따라 달라지는 해석, **제안** = TAKT의 구현·실험 계약으로 새로 정한 사항. 수치가 있는 자체 예시는 산업 실측값이나 규격값이 아니다.
- 가정: 한 번의 검사에 연속형 측정량 하나(예: 선폭 nm, 막 두께 µm, 저항률 Ω·cm)가 나온다. 비파괴 기준에서는 반복 동안 같은 위치의 실제 측정량이 안정적이다. 양측 규격은 LSL, USL로 주어진다. 자동 웨이퍼 검사와 수동 후공정 검사를 별도 유형으로 다룬다. 실제 TAKT 소스·계측기 로그·공장의 고객별 계약·정비시간 원시 데이터는 이번 조사에서 제공받지 않았으므로 직접 엔진 검증 또는 현장 인증을 주장하지 않는다.

## 0. 결론: ANOVA를 계산하는 것과 현장에서 계측능력을 입증하는 것은 다르다

이 시각의 핵심 변경은 **GR&R을 단일 알고리즘 또는 단일 합격 점수로 구현하지 말고, 검사 대상 특성별로 측정시스템의 능력을 입증하는 절차·판정 계약·지속 감시를 모델링하는 것**이다. 일반 조사에서 정립한 제품의 잠재 실제값 X와 관측값 Y의 분리는 그대로 유지한다.

1. 수동 검사: Bosch의 Type 1(교정된 기준물), Type 2(생산품과 작업자), Type 4(선형성), Type 5(안정성)처럼 순차적 증거를 얻는다.
2. 자동 웨이퍼 검사: 작업자 분산보다 재장착, 측정시각, 위치, 장비 간 매칭, 알고리즘 설정을 우선 요인으로 둔다. SEMI E89의 공개 설명은 이 목적에 직접 부합한다.
3. 출하검사와 공정제어를 구분한다. 동일한 GR&R이라도 공차 대비 비율, 공정 산포 대비 비율, 불확도 기반 능력비가 다르다. %GRR 하나로 세 목적을 판정하지 않는다.
4. 정비·교정의 비용은 검사 신뢰성 개선과 분리해 측정한다. SEMI E10의 장비 상태 시간 원장과 E79의 생산성 평가를 연결한다.
5. 검증에는 독립 참조값과 불확도, 반복 설계, 시점별 교정 정보, 실제 개입 라벨이 필요하다. 벤더 예제 재현은 알고리즘 검산이며 실제 생산 품질 개선에 대한 외부 검증은 아니다.

근거: Robert Bosch GmbH (2019), Booklet 10, §§2, 4.1–4.5, https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf ; SEMI E89, https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; ISO 22514-7, https://www.iso.org/standard/89276.html ; SEMI E10/E79, https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics .

## 1. 현장 표준 지형: 무엇을 어디에 적용하는가

| 발행기관·연도·문헌 | 검증한 공개 범위와 실무 의미 | TAKT 적용 / 제한 | 원문 URL |
|---|---|---|---|
| ISO/TC 176/SC 3, ISO 10012:2026, 2판 | 측정 결과의 신뢰성을 확보하는 측정관리시스템 요구사항. 2003판 대체 | 계측기·검사계획·교정·변경관리의 상위 계약. GR&R 수치표 자체는 아님 | https://www.iso.org/standard/10012 |
| ISO/TC 69/SC 4, ISO 22514-7:2026, 3판 | 측정시스템/측정공정의 작업 적합성을 능력지수 또는 능력비로 평가; GUM 기반; 주로 단순 1차원 측정 | Q_MS, Q_MP 체계 추가. 방법·규격 불확도가 무시 못 할 복합 계측에는 단순 적용 금지 | https://www.iso.org/standard/89276.html ; https://knowledge.bsigroup.com/products/statistical-methods-in-process-management-capability-and-performance-capability-of-measurement-processes-4 |
| ISO/TC 69/SC 6, ISO 5725-2:2025, 3판 | 실험실 간 공동시험으로 표준 시험방법의 반복성/재현성 평가; 균형 동일 수준 설계, 연속형 결과 | 서로 다른 검사실의 참조방법 일치도 검증. 공장 내 작업자 ANOVA와 동일한 요인 정의는 아님 | https://www.iso.org/standard/90054.html |
| ISO/CASCO, ISO/IEC 17025:2017 | 시험·교정기관 역량, 공평성, 일관된 운영 | 기준검사실/교정기관 증거와 측정 불확도 확보. 공장 GR&R 합격으로 해당 인정 자격을 대신하지 않음 | https://www.iso.org/standard/17025 |
| ISO/TC 213, ISO 14253-1:2017 | GPS 규격의 적합/부적합 입증 시 측정불확도 고려 | 규격 경계의 보류·재측정 및 고객 합의 판정 규칙 | https://www.iso.org/standard/70137.html |
| ASTM International, ASTM E2782-24, 2024, Standard Guide for Measurement Systems Analysis | 공개 서지 및 범위상 비파괴 물성 MSA 지침 | 비파괴 검사 참고. 파괴검사에 자동 적용하지 않음. 상세 조항 및 수치는 열람하지 않음 | https://store.astm.org/e2782-24.html |
| IATF, IATF 16949:2016 FAQ 6, 2017 발행·2021 편집본 | 특성이 동등한 계측기군을 정의하여 대표 계측기로 통계 연구 가능 | 군 단위 MSA 승인과 개별 계측기 교정·상태는 구별 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2021/04/IATF-16949-FAQs_April-2021.pdf |
| VDA QMC, Volume 5, 3판 2021-07; Volume 5 Part 3, 1판 2024-05 | 검사 프로세스 능력과 광학·영상 계측의 별도 불확도 평가 | 광학 검사에 조명·이미지 처리·환경을 추가 | https://vda-qmc.de/en/publikationen-und-apps/ ; https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf |
| Robert Bosch GmbH, Booklet 10, 2019-11, Technical Statistics | 기준물, 생산품, 작업자, 선형성, 안정성 연구를 단계적으로 실행 | 실제 시험 계획·자원 예약·검사 능력 검증에 사용할 공개 절차 | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf |
| SEMI E89-0707 (Reapproved 0313), Guide for MSA | 자동 웨이퍼 계측의 반복성, load/unload, 시간, bias, 선형성, 안정성, 장비 매칭; 요인 실험 및 ANOVA | 반도체 맞춤 요인 목록. **Inactive** 표시이므로 현행 의무 표준으로 주장하지 않음 | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa |
| SEMI E10-0422, E79-0422, 2022 | RAM/활용률 및 장비 생산성/OEE | 검사·교정·예방정비·고장수리의 시간 원장. 2026-09-23 개정 제안과 현행판 구별 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument |
| ILAC, G8:09/2019, G24:2022 | 적합성 판정 규칙 및 재교정 주기 결정·재검토 지침 | 검사 판정 규칙 버전 및 위험/이력 기반 교정주기 | https://ilac.org/publications-and-resources/ilac-guidance-series/ |

판본 확인 주의: ISO 22514-7 검색 인덱스에는 2026-09 출판 및 2021판 철회가 표시되나, 같은 ISO URL을 직접 열었을 때 캐시된 2026-08 출판 진행 중 화면도 반환되었다. BSI의 2026-09-30 출판 정보가 3판 발행을 뒷받침한다. 계약 시 원문 판본을 재확인한다. ISO 22514-7:2026의 상세 합격 수치·조항은 공개 미리보기 외 **not found**; 2021판 내용을 2026판의 동일 조항이라고 단정하지 않는다. ISO 10012:2003이 철회되었다는 사실은 https://www.iso.org/standard/26033.html 에서도 확인된다. VDA 5.3은 공개 문서 자체에서 권고임을 밝힌다. Bosch 2019 기준은 당시의 CDQ 0301을 따르며 최신 내부 CDQ 0301 본문은 **not found**. AIAG 유료 MSA 본문, 고객별 최신 승인 계약, 별도 SAE/VDI의 직접 적용 가능한 최신 수치표 원문도 **not found**. 따라서 표의 공개 범위 이상으로 인증 적합성을 주장하지 않는다.

## 2. 질문 (1): 검사 전에 가용한 정보와 현장 MSA 입증 순서

### 2.1 ASQ 및 NIST의 공통 언어를 산업별로 매핑

ASQ의 공개 정의에서 반복성은 같은 사람이 같은 계측기로 같은 부품 특성을 반복 측정할 때의 산포이고, 재현성은 다른 작업자들의 측정 결과 차이에서 오는 변동이다. NIST의 생산계측 지침은 여기에 측정 구성, 분해능, 선형성, 히스테리시스, 드리프트, 계측기 차이 및 안정성을 별도로 둔다. 따라서 반복성/재현성은 측정 조건을 명시한 지표이지 공통 편향과 모든 장기 오차를 포함한 하나의 양이 아니다. (ASQ, Quality Resources, 연도 미표기, https://asq.org/quality-resources/gage-repeatability ; C. M. Croarkin, 2003, NIST/SEMATECH Engineering Statistics Handbook Ch. 2, https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm .)

**관행: 자동 검사에서 사람 효과를 강제하지 않는다.** SEMI E89는 자동화된 웨이퍼 계측을 주 대상으로 하며 재장착과 시간 및 매칭을 포함해 실사용 조건을 조사한다. 작업자 간 변동이 작을 것으로 보는 것이 이 문헌의 기본 전제이지만 TAKT의 각 검사기에 작업자 효과가 정확히 0이라고 가정할 근거는 아니다. 광학 영상의 경우 조명, 광학계, 센서 및 분석 소프트웨어도 계측계의 일부이다. (SEMI E89 공개 초록; VDA QMC 2024, VDA 5.3 §§2,5; https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf .)

**제안:** 현장별 요인 매핑을 정적 프로파일로 선언하되 추정 전 실험 설계로 확인한다.

| 검사 유형 | 제품 변동 요인 | 측정 요인 | 검사 대상의 정확한 식별 |
|---|---|---|---|
| 수동 치수 측정 | 부품/로트 | 작업자, 장치, 치구, 재장착, 읽기 | 동일 부품·동일 특성·동일 위치 |
| 자동 post-etch 계측 | wafer/die/site, 막/패턴 | tool/chamber, load/unload, recipe/algorithm, 날·온도, 위치 등록오차 | wafer_id + die/site 좌표 + target_id + feature 정의 |
| 다장비 자동 전기검사 | die/패키지, 제품군 | tester, handler, socket, 접촉 및 시험조건 | die_id, pin/channel, test_program_version |
| 파괴 접합강도 시험 | lot/coupon, 로트 내 재료 차이 | tester, operator, fixture, load rate | 물리 coupon_id 및 파괴 여부; 동일 lot는 동일 시편 아님 |

이 표는 TAKT 설계 예시이며 각 장치의 실제 분산 크기·검사 프로파일은 not found. 자동 웨이퍼와 가공 다이·패키지에 적용 가능하다는 근거는 SEMI E89이고, 파괴 검사에 대한 근거는 Minitab의 destructive testing 지침이다. https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/gage-studies-with-destructive-testing/ .

### 2.2 현장 시험 계획과 데이터 계약

Bosch Booklet 10의 문서화 요구에는 시험계획 식별자/버전, 측정 위치·방법, 시작과 종료시각, 환경, 기준물 교정 성적서와 불확도, 작업자, 모든 분석 입력값, 규격, 분석법, 결과, 특별사건이 포함된다. IATF FAQ 6은 동등한 계측기군에서 대표 장치로 MSA 연구를 수행하는 것을 허용한다. 이를 다음 사전 정보 계약으로 변환한다(필드 이름과 저장 방식은 자체 제안). 출처: Bosch (2019), Booklet 10 §2, 위 원문 https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf ; IATF (2021 편집본), FAQ 6 p.4, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2021/04/IATF-16949-FAQs_April-2021.pdf .

| 레코드 | 검사 요청 전 정책이 읽을 수 있는 정보 | 검사 이후 사실·독립 평가 자료 |
|---|---|---|
| characteristic | characteristic_id, unit, LSL, USL, nominal, target/site, customer_spec_version, intended_use=process_control/conformity | 실제 판정과 적용된 규격 버전 |
| part | part_id, lot_id, wafer_id, die/site_id, 제품·공정 이력, 예정 표본추출 규칙 | 관측 Y, 독립 기준값 R과 u_R, 잠재 X(합성에서만), 파괴/폐기 결과 |
| person | 예정 operator_id, 훈련·자격 버전, 교대, 표준작업서 | 실제 작업자, 실제 측정 순서, 재작업/절차 일탈 |
| device | instrument_id, gauge_family_id, 모델·범위·분해능·치구·측정 프로그램·소프트웨어 버전, 가용 상태 | 실제 사용 ID, 오류 및 보정량, 환경, 장치 상태 |
| study design | study_id, design=crossed/nested/expanded/type1/type3, planned_cell, replicate_id, load_cycle_id, read_id, randomized_order, block_id, seed | actual_order, actual_timestamp, 실제 누락/순서 변경/재장착 |
| calibration | calibration_epoch, certificate_id, standard_id/serial, certified_value/unit/u 또는 U와 k, 교정일/기한, 보정곡선, 참조 실험실, 추적성 | as_found/as_left, 조정/수리 여부, 교정 이후 잔차, 영향 받은 lot |
| resource | 예정 검사시간, 작업자·장비·기준물 예약, 검사율, 정비 계획 | 실제 시작/종료, 대기, 정지/차단, 검사·정비 인력 점유, 처리량 |
| judgement contract | 지표명·분모·배수·버전·고객 승인·판정 규칙, 해당 값의 가용시점 | 승인/조건부/거부, 근거 링크, 실제 라벨·개입 결과 |

특히 계측기군을 정의했다는 이유로 개별 기기의 편향과 드리프트를 하나의 파라미터로 강제 공유하지 않는다. family_id는 모집단/샘플 설계용, instrument_id는 개별 상태 및 교정 원장용이다. 계획에 없는 사후 참조값, 미래 정비 결과는 정책 입력에서 차단한다. 재현 가능한 순서 무작위화와 작업자에게 이전 수치·기준값을 숨기는 블라인드 방식은 연구 설계 제안이며 모든 고객의 강제 조항이라고 주장하지 않는다.

### 2.3 실무 절차와 실제로 필요한 측정 횟수

Bosch (2019), Booklet 10 §§4.1–4.5의 역사적 공개 기준을 표로 변환했다. 근거 URL: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf .

| 절차 | 공개 절차의 최소/권고 조건 | 엔진에서 얻을 증거 |
|---|---|---|
| Type 1, Procedure 1 | 교정 기준물 50회 권고, 적어도 25회; 가능하면 공차 중앙의 기준값; 재장착 등 실제 작업 단계 재현 | 단기 반복성, 편향, Cg/Cgk, 교정 참조 불확도 |
| Type 2, Procedure 2 | 생산품 10개 이상 × 작업자 3명 이상 × 측정 시리즈 2회 이상, 매 시리즈 무작위 순서: 최소 60측정; 해당 지침은 AIAG의 3회 반복 권고도 소개 | 작업자 영향을 포함한 생산품 GR&R |
| Type 3, Procedure 3 | 작업자 영향이 없다고 판단한 경우 무작위 생산품 25개 이상 × 2시리즈 이상: 최소 50측정 | 자동 또는 작업자 비개입 검사, 제품/계측 혼합 산포 분해 |
| Procedure 4 | 요구되는 범위의 선형성 별도 시험 | 기준값 수준에 따른 편향·감도 차이 |
| Procedure 5 | 지속적 체크표준 측정·관리도 | 시간 드리프트, 단기 연구 이후 능력 유지 여부 |

최소 60/50은 표의 설계 수를 곱한 값이다. 표본수가 고객 승인, 충분한 통계 검정력 또는 넓은 장치 모집단의 대표성을 보장하지 않는다. 기준물이 없거나 반복 측정할 생산품이 없으면 해당 절차를 무리하게 실행하지 않고 사유를 기록하여 다른 설계를 승인받는 경로를 둔다. 역사적 Bosch 지침에서 허용하는 한계 및 고객 승인 요건은 그 회사의 최신 고객 계약과 구별한다. 동일 자료 §4.1은 기준물 교정의 확장불확도 U_cal이 이상적으로 공차의 1% 미만, 적어도 10% 미만일 것을 경험칙으로 제시한다. 이는 모든 교정기관의 보편 요구사항이 아니다.

## 3. 질문 (2): 현장 소프트웨어에 필요한 방정식

### 3.1 분산성분의 공통 수식 (선행 보고서와 연결)

가정: a개 부품, b명 작업자, 셀당 r회 측정, 하나의 장치·안정적인 조건, 독립·평균 0·등분산의 랜덤효과. 모든 관측·효과는 단위 D (nm, µm 등), 분산은 D².

$$
Y_{ijk}=\mu+P_i+O_j+(PO)_{ij}+e_{ijk}.
$$

균형 교차 ANOVA의 SS는 각 요인 효과의 제곱합, MS=SS/df이다. 실무 소프트웨어의 variance components와 대응하는 기대 평균제곱 및 추정식:

| 변동원 | df | E[MS] | 모멘트 추정량 |
|---|---|---|---|
| P | a-1 | $\sigma_e^2+r\sigma_{PO}^2+br\sigma_P^2$ | $(MS_P-MS_{PO})/(br)$ |
| O | b-1 | $\sigma_e^2+r\sigma_{PO}^2+ar\sigma_O^2$ | $(MS_O-MS_{PO})/(ar)$ |
| PO | (a-1)(b-1) | $\sigma_e^2+r\sigma_{PO}^2$ | $(MS_{PO}-MS_e)/r$ |
| e | ab(r-1) | $\sigma_e^2$ | $MS_e$ |

$$
\sigma_{GRR}^2=\sigma_e^2+\sigma_O^2+\sigma_{PO}^2,\qquad
\sigma_{TV}^2=\sigma_P^2+\sigma_{GRR}^2 .
$$

부품을 작업자 안에 내포시키고 각 작업자에게 동일 모집단에서 a개 부품을 무작위 배정하며 r회 안정적으로 반복할 수 있을 때는

$$
Y_{jik}=\mu+O_j+P_{i(j)}+e_{jik},
$$

$$
\widehat{\sigma}_e^2=MS_e,\quad
\widehat{\sigma}_{P(O)}^2=(MS_{P(O)}-MS_e)/r,\quad
\widehat{\sigma}_O^2=(MS_O-MS_{P(O)})/(ar).
$$

해당 자유도는 b(a-1), b-1, ab(r-1)의 변동원별 대응에 주의한다: 작업자 b-1, 부품(작업자) b(a-1), 잔차 ab(r-1). 내포형에서는 동일 부품×작업자 상호작용이 따로 식별되지 않는다. 비정상적으로 특정 로트와 작업자가 함께 배정되면 작업자 효과로 인과 해석하지 않는다.

실무 계산 근거: JMP 19.2, 2026, About the Gauge R&R Method, https://www.jmp.com/support/help/en/19.2/jmp/about-the-gauge-rr-method.shtml ; Minitab, Crossed/Nested Gage R&R Methods and Formulas, https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/methods-and-formulas/gage-r-r-table/ . 위 식은 균형 랜덤효과의 기대 MS에서 직접 유도한 것이며 세부 유도는 선행 보고서 참조.

**벤더 간 실행 계약 차이.** JMP의 EMP MSA 설명에는 균형 자료 EMS, 불균형 자료 REML, 음수 분산성분을 0으로 설정하는 결과, EMP 재현성에서 기본 상호작용 제외 설정과 AIAG 출력에서 상호작용 포함 설정이 나온다. 소프트웨어 이름이 같아도 출력 메뉴와 설정을 구별해야 한다. 해당 옵션의 공개 도움말은 검색 결과에서 확인했으며 직접 열기는 캐시 오류였다. 출처: JMP, 2026, https://www.jmp.com/support/help/en/19.2/jmp/measurement-systems-analysis-report-options.shtml ; https://jsl.jmp.com/All%20Categories/Objects/EMP%20Measurement%20Systems%20Analysis.html . **제안:** estimator, fixed_random_spec, interaction_in_reprod, negative_component_policy, software_version, convergence, CI_method를 결과에 저장한다. 소프트웨어 기본값을 통계적 진리로 고정하지 않는다.

### 3.2 자동 계측의 신규 확장: 재장착과 연속 읽기 분리

SEMI E89가 별도로 언급하는 load/unload와 시간 영향을 실제 시뮬레이터의 시험 계약에 반영한다. 아래는 E89 본문을 전사한 공식이 아니라, 공개 지침에 맞춰 설계한 균형 내포-교차 혼합모형이다. https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa .

$$
Y_{ijlk}=\mu+P_i+O_j+(PO)_{ij}+L_{l(ij)}+e_{ijlk}.
$$

j는 작업자 또는 랜덤 추출된 계측장치/조건 중 하나(동시에 둘을 의미하지 않음), l=1,...,m은 각 part×j 셀 안의 독립 load cycle, k=1,...,r은 재장착 없이 반복하는 read이다. L은 독립 재장착/위치 설정에 의해 생기는 효과, e는 한 번 장착한 상태에서의 읽기 잔차다. 자동 계측에서 같은 웨이퍼 위치를 반복 촬영하는 것만으로 load variation을 추정할 수 없다.

| 변동원 | df | E[MS] |
|---|---|---|
| read 잔차 | abm(r-1) | $\sigma_e^2$ |
| load(PO) | ab(m-1) | $\sigma_e^2+r\sigma_L^2$ |
| PO | (a-1)(b-1) | $\sigma_e^2+r\sigma_L^2+mr\sigma_{PO}^2$ |
| O | b-1 | $\sigma_e^2+r\sigma_L^2+mr\sigma_{PO}^2+amr\sigma_O^2$ |
| P | a-1 | $\sigma_e^2+r\sigma_L^2+mr\sigma_{PO}^2+bmr\sigma_P^2$ |

$$
\widehat{\sigma}_L^2=(MS_L-MS_e)/r,\quad
\widehat{\sigma}_{PO}^2=(MS_{PO}-MS_L)/(mr),
$$
$$
\widehat{\sigma}_O^2=(MS_O-MS_{PO})/(amr),\quad
\widehat{\sigma}_P^2=(MS_P-MS_{PO})/(bmr).
$$

검사 정책이 r번 읽기 평균과 m번 독립 재장착 평균 중 무엇을 요구하는지 구별한다. 동일 작업자 및 동일 part×operator 효과 아래

$$
\operatorname{Var}(\bar Y-X)=
\sigma_O^2+\sigma_{PO}^2+\sigma_L^2/m+\sigma_e^2/(mr).
$$

이는 교정 편향을 제외한 조건부 설계에서 랜덤 작업자/상호작용에 대해 주변화한 식이다. 특정 작업자와 상호작용을 이미 조건으로 고정했다면 첫 두 항은 해당 조건에서 분산이 아니라 고정 오프셋이다. 한 번 장착에서 read만 10배 늘리더라도 재장착·작업자 효과는 줄지 않는다. 실제 생산 정책은 독립 반복의 추가 시간/비용까지 포함해야 한다. 장치 간 매칭은 동일 기준물 또는 동일 site를 교차 측정하여 장치별 평균 차와 분산을 구한다; 장치가 서로 다른 물체만 측정하면 해당 매칭 결론을 내리지 않는다. SEMI E89의 공개 장비 매칭 허용치 숫자는 **not found**; 고객/계측 recipe별 계약으로 둔다.

### 3.3 서로 다른 %GRR 분모를 구분해야 한다

$$
T=USL-LSL,\qquad
\%SV=100\,\sigma_{GRR}/\sigma_{TV},\qquad
\%Contribution=100\,\sigma_{GRR}^2/\sigma_{TV}^2,
$$
$$
P/T=k_s\sigma_{GRR}/T,\qquad
\%Tolerance=100(P/T),\qquad
ndc=\lfloor\sqrt{2}\sigma_P/\sigma_{GRR}\rfloor .
$$

T는 전체 공차 폭(D), k_s는 산포 배수(예: 6), 모든 백분율은 무차원, ndc는 구분 가능한 범주수의 관행 지표다. ndc는 계측기 디지털 분해능의 단계수와 다르다. 분모가 0이거나 T 미정의이면 해당 지표 NA로 반환한다. 공정제어용 역사적 sigma가 별도 주어지면 $\%Process=100\sigma_{GRR}/\sigma_{historical}$ 도 표시하고 역사적 sigma의 정의가 측정 포함인지 실제 제품 sigma인지 남긴다. JMP (2025/2026), Quality and Process Methods, Ch.6 및 학습자료, https://www.jmp.com/content/dam/jmp/documents/en/support/jmp19/quality-and-process-methods.pdf ; https://www.jmp.com/content/dam/jmp/documents/en/academic/learning-library/09-msa-continuous-data-gauge-rr.pdf ; Bosch Booklet 10 §4.2, https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf .

**관행의 중요한 차이:** Bosch의 2019 Type 2/3는 주로 T를 분모로 사용하며, 동일 문서에서는 AIAG가 일반적으로 전체 산포 TV를 기준으로 한다고 설명한다. 다음 값은 직접 계산한 예시이며 현장 실측이 아니다: $\sigma_P=4D,\sigma_{GRR}=1D,T=20D$일 때 %SV=24.25%, %Contribution=5.88%, %Tolerance=30%, ndc=5. 같은 데이터인데 선택한 지표에 따라 의사결정이 달라진다. 공정 분포를 넓게 선정하면 %SV 분모가 커지므로 표본 선정 정책 역시 측정능력 보고서의 일부다.

### 3.4 Type 1: 기준물로 편향과 반복성을 먼저 검사

Robert Bosch GmbH (2019) §4.1, 공개 예시 기준:

$$
\bar y={1\over n}\sum y_i,\quad s=\sqrt{{\sum (y_i-\bar y)^2\over n-1}},
\quad B=\bar y-x_m ,
$$
$$
C_g={0.2T\over6s},\qquad
C_{gk}={0.1T-|B|\over3s}.
$$

n은 기준물 측정 횟수, x_m은 교정된 기준값, s는 표본 표준편차, B는 부호 있는 bias(D); Cg, Cgk는 무차원. 해당 판본의 관행 기준은 두 지수 모두 1.33 이상이다. Cg가 합격해도 Cgk가 불합격할 수 있다. 두 지수는 공차가 정의되어 있을 때만 계산한다. 출처: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf .

자체 수치 예시: T=20 nm, s=0.45 nm, bias=1 nm라면 Cg=1.4815, Cgk=0.7407로 반복성만 통과하고 편향을 포함하면 실패한다. 장치 정밀도가 높아 보인다는 이유로 실제 공정 중심이 치우쳤다고 판단하면 안 된다. **조건부:** Bosch Appendix C.1은 통계적 bias 유의성만 검사하면 s의 크기에 따라 실무적으로 중요하지 않은 편향을 과대평가하거나 중요한 편향을 과소평가할 수 있다는 경험을 설명한다. p-value, 절대 bias, 공차 대비 bias, 보정 후 잔차 및 참조 불확도를 함께 보고해야 한다.

### 3.5 VDA/GUM 기반 측정공정 불확도: 분산 합과는 구별

VDA 5.3 (2024) §§5.2–5.3은 광학계 측정시스템과 실제 측정공정의 불확도를 나누고, 서로 중복되는 반복/분해능 및 조명 항을 단순 합산하지 않는 접근을 공개한다. 아래 일반식은 GUM의 1차 선형 전파이고, 뒤의 max는 VDA 광학계의 특정 중복 처리 구조를 요약한 것이다.

$$
u_c^2(y)=\sum_i c_i^2 u_i^2 + 2\sum_{i<j}c_i c_j\operatorname{Cov}(z_i,z_j),\quad c_i=\partial f/\partial z_i ,
$$
$$
U=k u_c,\qquad
Q_{MS}=100{2U_{MS}\over T},\qquad Q_{MP}=100{2U_{MP}\over T}.
$$

z_i는 입력 영향량, u_i는 표준불확도(각 입력 단위), c_i는 결과 단위 D로 변환하는 감도계수, u_c 및 확장불확도 U는 D, k는 포함인자. Q는 백분율 표현이다. VDA 원문은 Q를 비율식으로 표기하며 한계는 %로 표시한다.

광학 측정공정의 예산 구조(공분산이 무시 가능하다는 해당 합성식 전제):

$$
u_{MP}^2=u_{CAL}^2+
\max(u_{EVR}^2,u_{RE}^2,u_{EVO}^2)+u_{BI}^2+u_{LIN}^2+
\max(u_{LIGHT.MS}^2,u_{LIGHT.MP}^2)+u_{UMS.REST}^2+
u_{AV}^2+u_{GV}^2+u_{STAB}^2+u_{OBJ}^2+u_{TEMP}^2+
u_{MP.REST}^2+\sum_i u_{IA.i}^2 .
$$

각 항은 결과 단위로 환산한 표준불확도이다. CAL=교정, EVR/EVO=기준물/측정물 반복, RE=분해능, BI=편향 관련, LIN=선형성, LIGHT.MS/MP=계측계/공정 조명, UMS.REST=기타 시스템 성분, AV=작업자 영향, GV=장치 영향, STAB=안정성, OBJ=측정 대상 영향, TEMP=온도, MP.REST=기타 공정 성분, IA=상호작용. 이 중 max는 동일 원인 중복계상을 피하기 위한 특정 구조이며 독립적인 오차원 모두에 일률 적용할 규칙이 아니다. 정확한 항목 선정은 실제 계측 방식과 해당 표준의 정의를 확인한다. 근거: VDA QMC, 2024, VDA 5 Part 3, pp.61–62, https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf ; NIST TN 1297 uncertainty propagation, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

**제안:** 관측 오차 모델의 $\sigma_{GRR}$, 보정값의 uncertainty budget, 출하 판정용 U를 각각 저장한다. 이미 반복시험에 포함된 양자화 또는 환경을 독립 오차로 다시 발생시키지 않는다. 공통 교정 오차는 모든 읽기에 공유되는 상태로 관리하며, 반복수 증가에 따라 무조건 $1/\sqrt n$로 줄이지 않는다.

## 4. 질문 (3): 합격 관행과 적용한계

### 4.1 숫자는 판본·고객·분모·목적까지 붙여 기록

| 공개 관행/출처 | 판정 수치 | 적용 조건/해석 |
|---|---|---|
| Bosch 2019 Type 1 | Cg≥1.33 및 Cgk≥1.33 | 기준물, 공차 T가 정의됨; 최신 내부 CDQ 조건은 not found |
| Bosch 2019 Type 2/3 | %GRR≤10% 능력 있음, 10% 초과~30% 이하 조건부, 30% 초과 능력 없음 | 기본 분모 T, 6σ; 조건부이면 위험분석/개선 및 승인 |
| AIAG 관행, Bosch 2019 및 Minitab 설명으로 확인 | 10% / 30% 경계, ndc≥5 | %StudyVar 또는 %Tolerance 등 어떤 비율을 사용했는지 명시; 정확한 고객 계약 별도 |
| VDA 5.3, 2024, 광학 측정시스템 | Q_MS≤15%, Q_MP≤30%를 초기 기준으로 고려 | GUM/확장불확도 기반이며 6σ GR&R과 동일하지 않음; 특히 접촉식 대체 광학계 예 |
| Q-DAS 교육 보고서, 2018 전후 공개본 | Q_MS 17%, Q_MP 24% 사례 논의 | 시스템 배정 예산 실패와 전체 공정 충족이 양립할 수 있음을 설명; 보편적 승인 예외 아님 |

출처: Bosch 2019 §§4.1–4.3, https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf ; Minitab, https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ ; VDA 2024 p.62, https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf ; Q-DAS Training, Measurement Process Capability application report (공개 검색본에서 해당 수치 확인, 발행일 정확한 표기 not found), https://training.q-das.de/fileadmin/mediamanager/PIQ-Artikel/Q-DAS_Training_MeasurementProcessCapability1.pdf .

**조건부/논쟁:** 10% 또는 30%를 넘는다는 사실만으로 정비하라는 명령은 적절하지 않다. 예를 들어 T가 아주 좁고 기준물 교정 불확도가 큰 경우, 개선 가능한 repeatability와 기준값 불확도를 구분하지 못하면 수리로 해결할 수 없는 문제를 반복하게 된다. Q-DAS는 이처럼 시스템 부분과 전체 공정 예산의 해석 문제를 제시한다. Bosch의 지침도 부품 불균질성이 실패의 원인일 수 있다고 설명한다. 공장 전체 또는 시뮬레이터 전역의 하드코딩된 10% 기준은 사용하지 않는다.

### 4.2 파괴 시험: 실제 현장은 로트 균질성 가정으로 우회하지만 물리적 검증 필요

Minitab 공식 지침은 파괴 시험에서 개별 시편의 반복이 불가능하므로 같은 batch의 시편들이 충분히 동일하다는 전제 아래 batch를 공유하는 교차형 또는 batch가 작업자에 내포되는 설계를 택하도록 한다. 그렇지 않으면 로트 내 개체차가 측정 변동을 가린다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/gage-studies-with-destructive-testing/ . ISO 5725-2:2025의 공개 범위 역시 시료가 균질하거나 이질성 효과가 정밀도에 포함될 수 있는 경우를 명시한다. https://www.iso.org/standard/90054.html .

제안식: 동일 로트 h의 시편 k가 한 번만 소비되고

$$
Y_{hjk}=\mu+B_h+O_j+(BO)_{hj}+W_{k(hj)}+e_{hjk},
$$

W는 로트 내 실제 시편 변동(D), e는 기기 읽기 오차(D)라면, 독립이며 시편당 관측 하나인 경우 잔차는 $\sigma_W^2+\sigma_e^2$이다. 이 둘을 데이터만으로 별도 추정할 수 없다. 실제 배치에서 샘플당 두 번 파괴할 수 없으므로 r을 늘린다고 자동 식별되지 않는다.

현장 적용 경로(제안): ① 같은 원재료에서 독립 coupon 추출·무작위 배정 ② 가능한 비파괴 참조값 또는 독립 균질성 연구 확보 ③ 실제 시험에서 한 번의 파괴로 얻는 여러 채널이 같은 물리량인지 별도 판정 ④ 분리 못 한 성분은 residual_combined로 표시 ⑤ 시편·비용·시험시간 원장 차감. 반도체 die shear/wire pull의 제품별 균질성 수치, 실제 분산성분과 독립 비교 가능한 공개 반복 데이터는 **not found**. 이 물리계수는 합성 사례를 외삽하지 않고 공정별 확보한다.

### 4.3 비일정 오차와 지속 감시: 검사 범위 하나당 sigma 하나가 항상 맞지 않는다

NIST repeatability 분석 지침은 check standard·장치·날짜별 표준편차의 차이를 시각화한다. JMP EMP에서는 그룹별 test-retest error 비교 도구를 제공한다. Bosch Procedure 5는 불안정·경계 능력·중요 특성·새 측정 방법 등에서 더 짧은 감시 주기를 검토하며 보편적인 샘플링 간격은 제시하지 않는다. 출처: https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://jsl.jmp.com/All%20Categories/Objects/EMP%20Measurement%20Systems%20Analysis.html ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf .

제안: 범위 및 상태별 $\sigma_e(x,g,t)$를 별도로 추정하고, 데이터가 충분하면 다음 compact variance function을 시험한다.

$$
\sigma_e^2(x)=s_0^2+(s_1 x)^2
$$

s_0는 D 단위의 절대 산포, s_1은 무차원 상대 산포; 이는 모델 후보이지 보편 물리 법칙이 아니다. 분산함수와 편향곡선 $b(x)$는 여러 교정 수준에 대한 잔차로 검증한다. 이력이 드리프트를 보이면 $b_t$를 교정 epoch별 상태로 두고 기준물 측정 후 갱신한다. 측정 특성이 바뀌거나 소프트웨어 버전이 바뀌면 이전 승인값 자동 이월 금지.

Bosch 2019 §4.5에는 체크표준 평균관리도의 형태 $LCL=x_m-zs/\sqrt n$, $UCL=x_m+zs/\sqrt n$와 예시 z=2.58 (99% 수준)가 제시된다. 이는 평균 통계량용이고 개별 읽기의 제품 공차와 다르다. 실제 판정용 z 및 s 기준은 계획에서 선택한다. 교정 주기는 ILAC G24:2022의 주기 검토 원칙과 함께 이전 as-found, drift, 사용 빈도 및 위험을 기록해 갱신한다. 산업별 공통 주기(예: 항상 30일 또는 1년)는 **not found**. https://ilac.org/publications-and-resources/ilac-guidance-series/ .

### 4.4 규격 근처의 판단은 검사능력 %와 별도의 문제

ISO 14253-1:2017은 규격 경계에서 불확도를 고려하는 적합/부적합 판정 규칙을 대상으로 한다. ILAC G8:2019는 ISO/IEC 17025의 적합성 진술에 필요한 decision rule의 적용 지침이다. https://www.iso.org/standard/70137.html ; https://ilac.org/publications-and-resources/ilac-guidance-series/ .

다음은 단순 대칭 guard-band를 선택하는 TAKT 예시 계약(표준의 특정 기본 규칙을 그대로 전사한 것은 아님):

$$
Accept:\ LSL+w\le y\le USL-w,\qquad
Reject:\ y<LSL-w\ \text{or}\ y>USL+w .
$$

그 외는 hold/retest. w는 D 단위의 합의된 guard-band 폭이며 예를 들어 w=U를 후보로 둘 수 있다. $2w>T$이면 수락 구간이 비어 있으므로 사용 불가 표시한다. 참조 판정도 U_R을 고려하여 ambiguous를 남긴다.

검증 시 $FAR=N(\text{accepted and reference bad})/N(\text{reference bad})$, $FRR=N(\text{rejected and reference good})/N(\text{reference good})$는 독립 참조 라벨을 확보한 검사 모집단에 대한 조건부 오류율이다. hold 비율, 참조 불확정률과 검사율을 별도 공개한다. 생산품의 전체 위험과 검사된 부분집합의 오류율은 구별한다. VDA 5.3 §6은 영상 분류 검사에 대한 생산/검사 과정의 오류 위험을 따로 논의한다. https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf . 정책의 허용 FAR/FRR, guard-band 값은 고객 및 위험 비용에 따라 다르므로 공통 제조 수치 **not found**.

## 5. 질문 (4): 공개 예제 및 독립 참조측정 자료 — 기존과 다른 검증 자산

### 5.1 필수 시드 NIST/ASQ의 재검증

| 자료 | 내용/내려받기 | 검증 가능 범위 |
|---|---|---|
| Croarkin (2003), NIST/SEMATECH Handbook Ch.2 §2.4 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm | 측정 설계·산포·bias·장기 안정성 |
| NIST silicon wafer resistivity case §2.6.1 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm | 웨이퍼 체크표준, 프로브 간 차이 및 시간 효과 |
| NIST 공개 DAT | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT | run, wafer, probe, month/day, operator, temperature, 평균과 반복 SD. 원문 파일 표시 확인; 요약행이며 개별 raw repeat는 아님 |
| NIST Dataplot macro | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc617.htm | 프로브/시간별 산포와 bias 분석을 재실행하는 공식 스크립트 |
| ASQ, Quality Resources, GR&R | https://asq.org/quality-resources/gage-repeatability | 작업자 관점 정의·연구 분류·적용 용도; 자체 공개 원시 데이터 not found |

선행 보고서의 MPC61 계산과 수치 불일치 논의는 반복하지 않는다. 특히 day-to-day 또는 probe 차이를 작업자 분산으로 이름만 바꾸어 사용하지 않는다. 실제 공정 제품의 독립 참값이 제공되지 않는다는 한계는 남는다.

### 5.2 신규 벤더 예제 A: SAS/QC 12.1 gasket, 60측정

SAS Institute, SAS/QC 12.1 User's Guide, GAGE Application, Getting Started, Table A.1 (2012 전후 버전; 매뉴얼의 공식 발행 연도 정확한 표기 not found). 3명의 작업자가 같은 gasket 10개를 각각 2회 무작위 순서로 측정하는 설명 예제이며 ASQC Automotive Division/AIAG (1990) 예제를 본뜬 자료이다. 원시 측정표는 HTML에 직접 공개되어 있다: https://support.sas.com/documentation/cdl/en/qcug/65562/HTML/default/qcug_grr_sect003.htm . 다른 버전의 분산성분 분석 안내: https://support.sas.com/documentation/cdl/en/qcug/63922/HTML/default/qcug_grr_sect010.htm . Table A.1 검색 결과의 수치 60개를 전사해 이번 채팅에서 NumPy로 계산했다. 직접 페이지 열기는 캐시 오류였으므로 벤더 GUI 출력과의 완전 수치 대조는 수행하지 못했다. 예제의 관측값이 실제 현장 수집 원본이라는 증거는 not found.

균형 교차 모형, 전체 상호작용 포함, 음수 절단 없이 계산한 결과(측정값 단위 D; SAS 자료의 해당 표에서 단위를 명시적으로 재확인하지 못해 여기서는 D 사용):

| 성분 | df | SS (D²) | MS (D²) | 분산 추정 (D²) |
|---|---:|---:|---:|---:|
| 부품 | 9 | 2.05870833 | 0.22874537 | 0.03716435 |
| 작업자 | 2 | 0.04800000 | 0.02400000 | 0.00091204 |
| P×O | 18 | 0.10366667 | 0.00575926 | 0.00223380 |
| 반복 | 30 | 0.03875000 | 0.00129167 | 0.00129167 |

자체 계산: 전체 평균 0.8075 D; $\sigma^2_{GRR}=0.00443750D^2$, $\sigma_{GRR}=0.06661456D$, %SV=32.65975%, %Contribution=10.66659%, ndc=4(절단 전 4.09269), 6σ=0.39968738D. 예시로 공차 폭 T=0.4D를 선택하면 P/T=0.99921844, %Tolerance=99.92184%이다. 공차 폭은 이 계산의 가정으로 명시한다. 이는 벤더가 발표한 정답표 인용이 아니라 Table A.1을 동일 공식으로 독립 계산한 golden fixture이며 출처의 원래 데이터 규모와 표를 유지한다.

### 5.3 신규 벤더 예제 B: JMP Gasket.jmp

JMP, MSA Continuous Data – Gauge R&R (학습자료 Version 07/2018, JMP Learning Library), 공개 PDF의 결과 그림은 다음을 보여준다. https://www.jmp.com/content/dam/jmp/documents/en/academic/learning-library/09-msa-continuous-data-gauge-rr.pdf . 2025년경의 JMP 커뮤니티 학습자료도 23.86%와 P/T 0.3396을 설명한다. https://community.jmp.com/t5/JMP-Library/MSA-Continuous-Data-Gauge-R-amp-R/ta-p/896188 .

| 보고 항목 | JMP 그림의 수치 | 분모/해석 |
|---|---:|---|
| 반복 분산 | 12.20000 | D² |
| 재현 분산 | 19.83333 | D², 상호작용 포함 |
| 총 GR&R 분산 | 32.03333 | D² |
| 부품 분산 | 530.81250 | D² |
| GR&R 비율 | 23.8565% | SD/전체 SD |
| Contribution | 5.69% | 분산/전체 분산 |
| P/T | 0.33959 | 6σ_GRR/100, T=100D |
| %Tolerance | 33.9588% | P/T×100 |
| ndc | 5 | 1.41×PV/RR 절단 |

PDF의 설명 문장에는 %Gauge R&R을 공차 대비 33.96%로 지칭하는 부분이 있고 그림에서는 전체 SD 대비 23.8565%가 별도로 표시된다. 후속 커뮤니티 설명은 후자를 %Gauge R&R로 구분한다. 이 명칭 차이를 라이브러리의 분모 검사에 활용한다. JMP 설치의 sample data Gasket.jmp를 여는 JSL 공식 코드: https://jsl.jmp.com/All%20Categories/Objects/EMP%20Measurement%20Systems%20Analysis.html . 독립 다운로드 가능한 해당 원시 JMP 파일 URL과 실제 현장 수집 여부는 **not found**. PDF 페이지 스크린샷 요청은 캐시 오류로 실패했으므로 공개 텍스트/그림의 설명에서 확인한 수치이며 JMP 실행 결과는 아니다.

### 5.4 신규 실측 기준물 사례: NIST SRM 2323, 불확도 예산을 수치로 검산

Stocker, M. T.; Renegar, T. B.; Soons, J. A.; Griesmann, U.; Young, S. W.; Stoudt, M. R. (2024), Certification of Standard Reference Material 2323: Step Height Standard for Areal Surface Topography Measurement, NIST SP 260-249, September 2024. 원문: https://doi.org/10.6028/NIST.SP.260-249 ; https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-249.pdf . NIST의 2025-05-28 샘플 성적서: https://tsapps.nist.gov/srmext/certificates/2323.pdf .

실제 교정 사례에서 nominal 10, 50, 100 µm 단차를 갖는 기준물 하나의 7일 GR&R을 통해 측정 변동을 평가했다. 각 인증 대상 단차의 인증값은 10회 반복값 평균으로 정하되, 인증 불확도에는 별도 GR&R의 통계 산포와 z축 교정, 비선형성 등의 기여분을 사용했다. 다음은 SP §5 Table 2의 수치 및 샘플 성적서의 U를 정리한 것이다.

| 기준 단차 µm | GR&R 통계 SD nm | z축 비선형성 표준불확도 nm | 합성 표준불확도 u_c nm | 확장불확도 U, k=2, nm |
|---:|---:|---:|---:|---:|
| 10 | 3.1 | 0.79 | 4.2 | 8.4 |
| 50 | 12.9 | 1.19 | 19 | 38 |
| 100 | 15.3 | 3.69 | 31 | 62 |

**이번 조사에서 독립 계산 실행:** Table 2의 공통 상대 표준불확도 벡터를 $c=[1.01\times10^{-5},1.01\times10^{-6},2.01\times10^{-6},1.75\times10^{-4},1.0\times10^{-5},2.01\times10^{-4},1.0\times10^{-5}]$로 전사했다(파장, 교정 반복성, 광학 보정 및 열팽창 등; 원문 항목 순서에 따름). h는 nominal step의 nm값, n_h는 비선형성 불확도(nm), s_h는 GR&R SD(nm).

$$
u_{\mathrm{calc}}(h)=\sqrt{\sum_i(hc_i)^2+n_h^2+s_h^2}.
$$

| h (nm) | 재계산 u (nm) | 2u (nm) | NIST 공개 u / U (nm) |
|---:|---:|---:|---:|
| 10000 | 4.167422 | 8.334844 | 4.2 / 8.4 |
| 50000 | 18.605343 | 37.210685 | 19 / 38 |
| 100000 | 31.000594 | 62.001187 | 31 / 62 |

공개 표에서 u를 제시된 자릿수로 반올림하면 4.2/19/31이 되어 제시된 U=2u와 일치한다. 이는 **공개 성분 예산의 계산 재현**이며 실제 raw 반복에서 분산을 다시 추정한 것이 아니다. 이 사례는 원래 표면 형상 교정 목적이며 웨이퍼 막두께, CD-SEM 정확도 또는 생산라인 전반의 GR&R 계수로 직접 옮겨서는 안 된다. 7일 원시 반복의 작업자별/재장착별 값 및 별도 유지보수 개입 로그는 **not found**. 샘플 성적서는 실제 serial별 인증값 대신 SAMPLE이라고 표시하므로 시뮬레이터의 독립 참조값으로 nominal을 넣지 않는다. 실제로는 개별 인증서의 값·불확도·조건이 필요하다. 원문 SP 페이지 이미지 요청은 캐시 오류였지만 성적서 1쪽 이미지는 확인했다.

### 5.5 반도체 현장 참조측정과 실제 현장 사례의 한계

- Ronald G. Dixson, Ndubuisi G. Orji, B. Bunday, J. Allgair (2008), Accuracy Considerations for Critical Dimension Semiconductor Metrology, Proceedings of SPIE 7042, Instrumentation, Metrology, and Standards for Nanomanufacturing II. NIST와 SEMATECH의 CD-AFM 참조측정시스템을 인라인 계측기의 정확성 평가에 이용하는 접근을 설명한다. 실제 공정의 빠른 상대 계측과 독립 기준의 정확도를 구분하는 좋은 현장-국가계측기관 사례다. 공개 초록 확인: https://www.nist.gov/publications/accuracy-considerations-critical-dimension-semiconductor-metrology ; 원문 안내 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=824699 . 정비 개입과 생산 용량까지 결합한 raw 데이터는 not found.
- Louis Johnson, Maureen Deaner (2014), Necessary Measures, ASQ Quality Progress 47(7), 34–38. Minitab 및 Renewable NRG Systems의 산업 사례 공개 초록은 기존 두 요인 검사에 제3 요인(예: 장치)을 추가하는 확장 GR&R과 실험 규모 절감을 다룬다. https://asq.org/quality-progress/articles/case-studies/necessary-measures?id=6cb1d25bd43e40fda099f1d40247ce4f . 원문 수치, 원시 데이터, 개선 전후 정량 결과는 not found; 공개 초록 이상을 주장하지 않는다.
- ASQ Grand Rapids의 2025-05 행사 설명, A Gauge R&R Case Study: What to do if your GRR fails. 수동 게이지 평가 후 고정 치구·작업지시 개선 및 상위 계측기로 변경하는 실제 데이터 기반 사례를 예고한다. 공개 행사 안내: https://my.asq.org/events/event-description?CalendarEventKey=435fd1fd-0577-45f2-82d7-019675433070&CommunityKey=83bd30bf-291b-4490-bc78-01865c3474a8&Home=%2Fevents%2Fcalendar . 실제 개선율 및 다운로드 가능한 반복표·개입 기록은 not found. 효과크기를 가정으로 채우지 않는다.

## 6. 질문 (5): 검증 실행 및 설계 거부 계약

### 6.1 추가 합성 시험: SEMI형 재장착 요인 복원

선행 보고서는 이미 교차/내포 모형의 Monte Carlo 복원을 실행했다. 여기서는 새로 §3.2의 load/read 분리를 검산했다. 합성 truth는 (부품, 작업자, PO, load, read) 분산 = (16, 0.49, 0.36, 0.81, 0.25) D². 20부품×8작업자×3독립 재장착×2읽기, 연구당 960관측, seed=4903, 1000개 연구. 표본은 독립 정규효과로 발생시키고 분석 함수는 Y의 배열만 받도록 했다. 실제 실행 결과:

| 성분 | 설정 truth D² | 추정량 평균 D² | Monte Carlo SE D² |
|---|---:|---:|---:|
| P | 16 | 15.78384053 | 0.16080693 |
| O | 0.49 | 0.50217192 | 0.00906233 |
| PO | 0.36 | 0.35930356 | 0.00285268 |
| L | 0.81 | 0.81177580 | 0.00233459 |
| e | 0.25 | 0.24988289 | 0.00050814 |

모든 성분의 평균 차이는 Monte Carlo SE의 2배 이내였고 해당 실험에서 음수 추정 비율은 모두 0이었다. 이는 선택한 모형/분산/표본수 아래의 자체 실험 결과이며 음수 추정값이 일반적으로 발생하지 않는다는 뜻은 아니다. MCSE=1000개 추정치의 표준편차/$\sqrt{1000}$; 개별 연구의 신뢰구간과 다르다. 생성부가 truth를 알고 분석부는 수치 배열만 사용하는 모의 블라인드이고 별도 연구자가 봉인한 외부 블라인드는 아니다. 설계 근거: SEMI E89의 load/unload, factorial ANOVA, https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa .

재현 코드(이 채팅에서 위와 같은 NumPy 계산을 실행했으며 아래는 독립 함수로 정리):

~~~python
import numpy as np

def fit_load(y):
    a,b,m,r = y.shape
    if min(a,b,m,r) < 2 or not np.isfinite(y).all():
        raise ValueError("insufficient balanced repeated design")
    load_mean = y.mean(3)
    cell = load_mean.mean(2)
    p = cell.mean(1)
    o = cell.mean(0)
    g = cell.mean()
    mse = ((y-load_mean[:,:,:,None])**2).sum()/(a*b*m*(r-1))
    msl = r*((load_mean-cell[:,:,None])**2).sum()/(a*b*(m-1))
    msi = m*r*((cell-p[:,None]-o+g)**2).sum()/((a-1)*(b-1))
    mso = a*m*r*((o-g)**2).sum()/(b-1)
    msp = b*m*r*((p-g)**2).sum()/(a-1)
    return np.array([(msp-msi)/(b*m*r), (mso-msi)/(a*m*r),
                     (msi-msl)/(m*r), (msl-mse)/r, mse])

rng = np.random.default_rng(4903)
a,b,m,r = 20,8,3,2
def generate():
    return (100+rng.normal(0,4,(a,1,1,1))
               +rng.normal(0,.7,(1,b,1,1))
               +rng.normal(0,.6,(a,b,1,1))
               +rng.normal(0,.9,(a,b,m,1))
               +rng.normal(0,.5,(a,b,m,r)))
est = np.array([fit_load(generate()) for _ in range(1000)])
print(est.mean(0), est.std(0,ddof=1)/np.sqrt(len(est)))
print((est<0).mean(0))
~~~

이 수식 검증과 별도로 actual engine에서 ① 순서/ID를 섞은 표, ② 결측 반복, ③ 비등분산, ④ 동일 load에서만 측정, ⑤ 드리프트나 편향 주입의 fixture를 봉인한다. 부품 X의 truth를 추정 모듈이 보게 하지 않는다.

### 6.2 교락과 불완전 설계를 분석 전에 거부

제안: 전처리 단계에서 실험계획·실제 ID를 비교해 어떤 오차 성분이 식별 가능한지 확인한다. 랜덤효과 모델은 $V=\sum_q\sigma_q^2 K_q$ 형태이며 $K_q=Z_q Z_q^\top$, $Z_q$는 각 효과 그룹의 설계행렬이다. $K_q$ 벡터화 열의 rank가 q의 수보다 작으면 해당 분산성분의 모든 개별 식별을 보장할 수 없다. 이는 선행 보고서의 수학 원리를 실무 판정 상태로 변환한 것이다. 고정효과에는 별도 X 행렬 rank와 estimable contrast 확인이 필요하다. 구조적 rank가 충분해도 표본이 작거나 REML 경계 추정 등 수치적 불안정이 남는다.

| 데이터 실제 구조 | 실무 판정 | 수정 방안 |
|---|---|---|
| 동일 part를 여러 작업자가 각자 반복 | 교차형 검토 | 랜덤화·안정성 확인 |
| 부품마다 작업자가 고유 일대일 배정 | part/operator 개별 성분 거부, $K_P=K_O$ | 공통 기준물/부품을 여러 작업자에 배정 |
| 작업자마다 장치 하나 고정 | operator/instrument 개별 성분 거부 | 장치와 작업자 교차 또는 연결 시험 |
| 각 작업자가 여러 독립 부품, 동일 모집단 무작위 배정, 부품당 반복 가능 | 정당한 nested 가능, PO 상호작용 없음 | 배정 과정 증거 요구 |
| 작업자별 로트/제품종류가 완전히 고정 | operator vs lot/product 인과효과 거부 | 동일 로트 분할 및 무작위 배정 |
| part×operator 셀당 읽기 1회 | PO와 읽기 잔차 개별 식별 거부 | 독립 반복 추가 |
| load cycle당 읽기 1회 | L과 read 잔차 분리 거부 | load당 2읽기 이상 |
| 파괴 coupon당 1관측 | coupon 물리 산포와 읽기 오차 분리 거부 | 별도 균질성/참조 연구 |
| 조건마다 측정시각 고정 | 조건 효과와 시간 드리프트 분리 주의/거부 | 순서 무작위화 또는 블록 교차 |

현장 근거: SAS/QC variance components 지침 https://support.sas.com/documentation/cdl/en/qcug/66114/HTML/default/qcug_grr_sect001.htm ; JMP expanded model 및 그룹별 산포 그래프 https://www.jmp.com/support/help/en/19.2/jmp/variability-gauge-analysis-report-options.shtml ; Minitab destructive study https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/gage-studies-with-destructive-testing/ . 표의 수학적 거부 규칙과 자동화는 자체 구현 제안이다.

### 6.3 검증 라이브러리의 승격 단계

| 등급 | 증거 | 통과가 의미하는 것 |
|---|---|---|
| V0 formula | 합성 truth, 행 순서·ID 순열, 교락 반례 | 방정식 및 구조 검증 |
| V1 vendor example | SAS Table A.1 / JMP 공개 수치 | 독립 소프트웨어 산출 형식·계산 재현 |
| V2 measured calibration | NIST MPC61 및 SRM 2323 | 실제 측정 요약·불확도 예산에 대한 모델 검산 |
| V3 blind external | 독립 기준기/참조검사실, 생산 대표품의 raw repeats, 고정 알고리즘 | 실제 검사 시스템에서 편향·정밀도·불확도의 적합성 |
| V4 intervention | baseline 및 정비/검사 개입 후 raw 결과, 실제 생산 용량·비용 | 해당 정책의 품질/경제 개선 효과 검증 |

V0의 위 추가 수치시험, V1의 SAS 전사 계산, V2의 SRM 불확도 재계산은 수행했다. JMP 자체 실행, 생산품 실제 기준값을 숨긴 외부 평가, V4 실제 공장의 개입 결과 검증은 **not found/미실행**. V1/V2 자료의 공개 결과가 개별 랜덤효과의 모집단 참분산은 아니므로 실측에서 truth recovery라는 표현은 제한한다. V3의 비교 기준은 독립 참조값 및 불확도, 반복연구 추정치의 CI, holdout lot으로 둔다.

제안 검증 코드 계약: 생성 파라미터 파일은 별도 봉인, 분석에는 blind ID·관측·설계 메타만 전달, 예상 결과는 실행 후 해제; 고정 golden test는 1e-6 상대/절대 허용오차 등 단위·수치정밀도에 맞춘 계약, 확률시험은 Monte Carlo SE와 표본 불확도를 기준으로 판정. 이는 표준의 합격 수치가 아니라 엔진 테스트의 예시 계약이다.

## 7. 정비와 검사가 생산 능력을 소비하는 경우의 산업적 원장

### 7.1 SEMI의 상태 원장과 TAKT에 맞춘 지표

SEMI E10의 공식 안내는 여섯 기본 장비 상태, RAM과 활용률, 장비 의존/비의존 등의 시간 분류 및 수리/예방정비 관련 지표를 소개한다. E79는 해당 시간기록과 장비 생산성/OEE에 연결된다. E10의 상세 하위 상태와 각 지표 공식의 유료 본문 전체는 **not found**; 아래 계산은 SEMI 인증 공식을 전사한 것이 아닌 프로젝트의 비교 원장 정의이다. https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity .

장비별 상태를 최소한 productive, standby, engineering, scheduled_down, unscheduled_down, nonscheduled의 상위 개념에 연결하되 실제 표준 매핑은 본문 확보 후 확인한다. 프로젝트 하위 이유코드: inspect_sample, calibration, qualification, preventive_maintenance, corrective_maintenance, waiting_for_operator, waiting_for_reference, blocked_by_inspection, released. 실제 상태 구간은 배타적이고, 원인 태그는 여러 개일 수 있다. 분모는 사전에 동결한 계획시간 또는 달력시간으로 구별한다.

$$
A_{plan}=1-\frac{|\mathcal D_{scheduled}\cup\mathcal D_{unscheduled}|}{H_{plan}},
\quad
Throughput=\frac{N_{completed}}{H_{calendar}},
$$
$$
\overline t_{repair}={\sum t_{repair,i}\over N_{completed\ repairs}},\qquad
\overline t_{PM}={\sum t_{PM,i}\over N_{completed\ PM}}.
$$

H_plan은 예정 생산 가능 시간, H_calendar는 비교기간 달력시간, t는 초 또는 시간(통일), 분모의 N은 고유 완료 사건 수. 정비가 끝나지 않은 건은 개별 소요시간의 완료 평균에 바로 넣지 않고 censoring과 현재 경과시간을 함께 보고한다. 평가기간 안의 다운타임은 미완료라도 시간 원장에 포함한다. 별도 검사기에서 검사하는 시간과 생산장비가 실제 차단된 시간을 같은 것으로 계산하지 않는다. 병렬 모듈 또는 다른 자원의 상태 합산을 장비 전체 다운타임으로 중복 계산하지 않는다. E10의 모듈/클러스터 장비 처리 취지는 공식 표준 소개 페이지에서 확인했다.

### 7.2 라벨과 독립 결과가 필요한 개입 비교

| 개입 | 기대하는 상태 전이 (모델 가설) | 반드시 별도로 관측할 결과 |
|---|---|---|
| read 1→2 | 읽기 평균 분산 감소 가능; load/공통편향 그대로 | 참조오차, 추가 검사시간 |
| 재장착 추가 | load 효과 평균화 가능; 치구 마모 가능성은 별도 모형 | 독립 반복과 실제 처리량 |
| 검사 작업표준/훈련 변경 | 작업자 편향 또는 상호작용 변화 가능 | 같은 참조부품/작업자 교차, 교육시간 |
| 계측기 교정만 | 참조/보정정보 갱신; 실제 제품 X 불변 | as-found, 보정 적용 시점, as-left, 교정 자원 |
| 계측기 조정/정비 | bias·repeatability·drift 변화 가능 | 독립 기준물 전후 재시험, 실제 정비 정지 |
| 공정장비 정비 | 이후 실제 제품 분포 변화 가능 | 독립 측정으로 실제 품질변화, 생산 정지 및 비용 |
| 검사계획 변경 | 관측 표본 및 검출/보류율 변화 | 전체 생산품 참조 holdout, 선별 비용, escape |
| 무개입/위약 비교 | 자연 drift와 시점 차이 | 동일 참조방법·대응 외생 조건 |

개입 효과는 가설이며 실제 데이터 없이 효과가 있다고 주장하지 않는다. ASQ 정의/응용, Bosch의 안정성 검사와 VDA의 지속 능력 및 개선, SEMI 상태 원장이 근거다. https://asq.org/quality-resources/gage-repeatability ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf ; https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics .

제안 지표: true_yield=N_true_good/N_produced, measured_acceptance=N_accepted/N_inspected, reference_coverage=N_reference_labeled/N_produced, inspection_coverage=N_inspected/N_produced, inspection_cost, maintenance_cost, real_blocked_time, scrap/rework 및 escape. 모든 분모는 고유 생산품 또는 고유 검사품 수(읽기 횟수 아님), 동일 기간과 모집단을 명시한다. 실제 기준 판정이 불확정이면 제외한 건수와 분모를 별도 표시. 공정 전체의 실제 양품률은 표본 참조일 때 대표 추출/가중 추정이 필요하다.

동일 외생 시나리오에서 paired simulation으로 정책을 비교한다. 비용차·참조 품질차·가용시간차를 별도 결과로 보고하고, 검사나 정비가 좋아 보이는 관측값만 만들어내면 실패로 판단한다. 정비 단가, 계측기별 cycle-time, 실제 공장에서 모든 품질·개입·생산용량을 결합한 공개 MSA 자료는 **not found**. 고객/공장 계약 없이 보편적인 금액·정비효과·기간을 삽입하지 않는다.

## 8. 실무와 학술 접근의 차이 및 증거 한계

| 쟁점 | 현장 지침/벤더에서 확인된 접근 | 이론·검증 측면의 부족 또는 주의 |
|---|---|---|
| 통과 기준 | Bosch의 단계별 capability, VDA 불확도 예산, 고객별 조건 | 점추정과 임계값만으로 CI, tail 위험, 외부 타당성 보장 못 함 |
| 실험 규모 | Type 2 10×3×2 이상, Type 3 25×2 이상 등 실용적 표본수 | 요인 수준이 적으면 해당 랜덤효과 분산 불확도 큼; 검정력 사전 확인 |
| 자동 계측 | SEMI E89는 load/time/matching을 명시 | 일반적인 작업자만 포함한 두 요인 모형의 과소 사양 |
| 파괴 시험 | batch 균질 가정으로 유사 반복 구성 | 실제 시편 변동과 순수 측정오차의 식별 한계 |
| 소프트웨어 | EMS/REML, 평균범위 방식, 기본값과 출력 형식 | 음수 처리·상호작용 포함·불균형 처리에 따라 결과 다름 |
| 유지 관리 | 기준물 관리도, 주기 검토, SEMI 상태 지표 | 특정 정비가 실제 제품분포를 바꿨다는 인과 입증에는 별도 비교/참조 필요 |

근거: Bosch Booklet 10 (2019), 위 공개 PDF §§2,4.1–4.5 및 Appendix C, https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf ; VDA 5.3 (2024), https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf ; SEMI E89, https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; Minitab destructive study, https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/gage-studies-with-destructive-testing/ ; JMP, https://www.jmp.com/support/help/en/19.2/jmp/measurement-systems-analysis-report-options.shtml .

**조사 한계 / 작성자가 선택한 사항:** 공개 표준 개요, 기업 지침, 학습자료, 국가계측기관의 공개 자료 중심이다. ISO/ASTM/SEMI/AIAG 및 VDA 본권의 유료 조항 전체, 고객별 최신 승인 조건, 공정별 실제 coefficient와 장비 유지비, 생산 라인의 교정·개입 원시 데이터는 확보하지 못했다. SEMI E89는 Inactive 상태이며 2026년 ISO 22514-7의 상세 수치를 과거 판본에서 옮기지 않았다. IATF FAQ 및 VDA 5.3 핵심 페이지, Bosch Type 2 흐름도, SRM 샘플 성적서의 페이지 이미지를 확인했고, 일부 Bosch/JMP/NIST SP PDF 스크린샷 또는 벤더 HTML 직접 열기는 오류였으므로 접근 가능한 공개 텍스트·검색 결과로 확인한 범위를 명시했다. SAS 예제와 NIST 표는 독립 계산을 수행했으나 벤더 소프트웨어나 TAKT 실제 코드의 동작을 확인한 것은 아니다. 다른 국가/산업에 해당 수치의 보편적 채택률을 보여주는 조사 보고서는 **not found**. 필드명, load/read 확장모형, 시험 수치·seed, guard-band 예시, 비교 원장·승격등급은 이번 보고서의 자체 제안이며 사용자가 정한 강제 설계나 외부 표준 조항으로 해석하지 않는다.

## 9. 최종 표: 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 실무 적용 / 승인 조건 | 직접 근거 URL |
|---|---|---|
| P01. 검사능력 입증을 특성·용도·고객별 프로파일로 | Type 1 이후 Type 2/3, 선형성/안정성, 표준판본과 계약 기록 | https://www.iso.org/standard/10012 ; https://www.iso.org/standard/89276.html ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf |
| P02. gauge family와 개별 기기를 분리 | 대표 연구 허용 여부와 개별 교정/상태 이력 구별 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2021/04/IATF-16949-FAQs_April-2021.pdf |
| P03. 자동 웨이퍼에 load/read·시간·장비 매칭 추가 | 작업자 요인 강제하지 않고 site/recipe/장치·재장착을 교차 또는 내포 | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa |
| P04. %SV, %Contribution, %Tolerance, Q_MS/Q_MP 별개 | 분모, 산포배수, 포함인자, 고객판정 버전 저장; 10/30을 단일 게이트로 사용 금지 | https://www.jmp.com/content/dam/jmp/documents/en/academic/learning-library/09-msa-continuous-data-gauge-rr.pdf ; https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf |
| P05. 교정 기준 및 비일정 불확도 | 실제 인증값, 불확도, 공통편향, 중복 항목 검사, 안정성 관리 | https://tsapps.nist.gov/srmext/certificates/2323.pdf ; https://doi.org/10.6028/NIST.SP.260-249 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| P06. 규격 경계 판정과 참조 오류율 분리 | guard-band 및 hold 규칙 합의, 참조 라벨 불확정 포함 | https://www.iso.org/standard/70137.html ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| P07. 파괴검사와 교락 거부 | 균질성 독립 증거, 미식별 성분 별도 표시, 고유 part/load/read ID | https://www.iso.org/standard/90054.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/gage-studies-with-destructive-testing/ |
| P08. 공개 fixture 확장 | SAS 60행 재계산, JMP 지표 대조, NIST DAT/Dataplot, SRM 불확도 예산, 실제 참조 외부 검증은 별도 | https://support.sas.com/documentation/cdl/en/qcug/65562/HTML/default/qcug_grr_sect003.htm ; https://www.jmp.com/content/dam/jmp/documents/en/academic/learning-library/09-msa-continuous-data-gauge-rr.pdf ; https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc617.htm ; https://doi.org/10.6028/NIST.SP.260-249 |
| P09. 인라인 계측과 독립 참조 체계 | 기준검사실·교정 이력·참조의 불확도와 품질 라벨을 분리 | https://www.iso.org/standard/17025 ; https://www.nist.gov/publications/accuracy-considerations-critical-dimension-semiconductor-metrology |
| P10. 검사·정비의 실제 용량 원장 | SEMI 상태 매핑, 시간 및 처리량/실제 품질/관측 품질/비용 독립 비교 | https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |

