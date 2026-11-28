---
id: T109-webgpt-practice
question_id: T109
domain: quality-metrology-maintenance
source: webgpt-practice
title: 배치 간 피드백의 지연과 과보정
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — R2R 관련 두 핀 후속
---
# T109 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T109 연구보고서 — 지연 계측 기반 로트 간 제어의 안정성: 양산 운영, 표준, 장비 및 소프트웨어 벤더 관점

- 조사일: 2026-11-29
- 범위: 반도체 전공정의 R2R(run-to-run), 계측기 적격성, MES/APC 연계, 검사 계획, 정비 후 재자격 및 양산 성능 판정.
- 조사 방법: 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt.md 를 GitHub 플러그인으로 읽은 뒤, 표준 발행기관·팹 실무자의 산업 적용 보고·벤더 공식 제품 문서·산업 특허·국가 계측기관 자료를 직접 검색하였다. Deep Research 미사용. 기존 보고서의 이론 증명 및 Kalman 비교를 반복하지 않고 실제 운영에 추가해야 할 계약과 별도 재현 시험에 집중한다.
- 증거 등급: **[표준]** 발행기관의 규격 또는 지침에서 확인된 범위, **[현장]** 제조업체 실무자의 보고, **[벤더]** 제품 설명 및 성능 주장, **[특허]** 공개된 기술 제안/사례(양산 독립 검증과 다름), **[조건부]** 전제가 필요한 주장, **[제안/자체 계산]** TAKT 적용 설계와 합성 실험. not found는 이 조사에서 요청된 수준의 증거를 발견하지 못했다는 의미이다.
- 가정: TAKT의 DUV–식각–후계측 경로 또는 CMP와 유사한 단일 품질/단일 레시피 변수 공정을 우선 대상으로 삼는다. 양산의 제품·챔버·레시피 혼합은 다음 단계에서 추가한다. 실제 현재 구현의 R2R 소스, 고객 팹의 제품 규격 및 실측 계수는 이번 조사에서 확인하지 않았다.

## 0. 결론: 현장이 제공하는 안정성 근거와 한계

**현장 근거는 지연이 존재하는 R2R의 운영 가능성, 그리고 지연·품질 위험을 줄이기 위한 시스템 구성의 실재를 뒷받침한다. 하지만 SEMI 표준을 충족하거나 상용 APC를 설치했다는 사실은 어떤 지연에서도 폐루프가 안정하다는 증명이 아니다.**

- [표준] SEMI E133-0524는 R2R, FDC, SPC 등의 공정제어 시스템 인터페이스와 기능군을 다룬다. 특정 EWMA 가중치나 지연 허용량을 인증하는 표준으로 확인되지 않았다. https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface
- [현장] AMD Fab30/36은 로트·웨이퍼·사건을 함께 고려하는 온라인 검사 선택을 구축했다. 정비 등의 사건에 의해 검사 필요량을 변경하고 장비 챔버와 슬롯의 관측 범위를 관리한다. 이 사례가 단일 고정 샘플링 주기보다 운영 계약이 중요하다는 직접적인 산업 근거이다. Holfeld, Barlovic, Good(2007), IEEE Transactions on Semiconductor Manufacturing 20(4), 393–399. https://doi.org/10.1109/TSM.2007.907613 ; 공개 저자 논문 사본 검색: https://www.researchgate.net/publication/3284358_A_Fab-Wide_APC_Sampling_Application
- [벤더] 상용 MES/APC는 레시피 컨텍스트 해석, 버전 관리, 승인, 피드포워드/피드백, 정비 후 적격성 및 선행시험 웨이퍼의 제어를 제공하거나 요구 사항으로 설명한다. 따라서 시뮬레이터에서는 계산된 보정과 실제 적용된 보정을 분리해야 한다. https://ontoinnovation.com/software_for/advanced-substrate-panel-manufacturing/ ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf
- [벤더] ASML의 트랙 통합 계측과 후식각 광학 계측은 관측을 공정에 가까이 붙이고 관측 밀도를 높이는 산업적 선택지이다. 지연 분포와 외란 후 OOS 로트의 원자료는 공개 제품 문서에서 확인되지 않았다. https://www.asml.com/en/products/metrology-and-inspection-systems/yieldstar-375f ; https://www.asml.com/en/products/metrology-and-inspection-systems/yieldstar-1385
- [자체 계산] 본 보고서의 별도 합성 시험에서 기존 EWMA를 유지하고 오래된 결과만 차단한 팔은 규격 이탈 감소가 확인되지 않았다. 독립 기준계측으로 정비 후 두 차례 시험하고 생산을 재개한 팔은 개발 및 홀드아웃의 정비 후 OOS가 0이었으나 과도응답과 생산 슬롯 손실이 존재했다. 후속 계측기 편향 반례에서 같은 팔도 평균 21.2개/54개 로트가 OOS였다. 실제 양산 실측이 아닌 6절의 합성 결과이다.
- [결론/제안] 우선 표준 지향 이벤트 기록과 계측 신뢰 검문, 정비 후 재자격을 구현하고 EWMA 안정성 분석은 기존 일반 보고서를 참조한다. 모든 개입을 합쳐 무조건 자동 보정하는 기능은 보류. 실제 로트 레시피·보정 명령·결과 공개 시각·독립 기준품질·정비 이력이 연결된 공개 데이터셋: **not found**.

## 1. (a) 현장 의사결정의 조작적 정의

### 1.1 제어기와 실행 시스템의 책임

[표준] SEMI E133은 공정제어 기능군 사이에 교환되는 데이터·서비스·인터페이스 동작의 공통화를 대상으로 한다. E133.1은 XML 메시징을 다룬다. 표준 소개에서 적합성 검증 접근도 언급한다. 출처: SEMI E133-0524, 2024, Equipment Automation Software, https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface

[벤더] Onto Innovation의 Discover Run-to-Run은 두께 목표에 맞춘 증착 시간·압력 등의 감독제어 및 high-mix 적용을 소개한다. Discover RMS는 중앙 레시피 저장소, 레시피 버전, 자동 배포 및 주요 변경 승인과 보정 이력 추적을 설명한다. 이는 제품 기능의 공개 설명이지 구체 제어기 내부 알고리즘 또는 특정 고객의 성능 시험이 아니다. https://ontoinnovation.com/products/discover-run-to-run/ ; https://ontoinnovation.com/software_for/advanced-substrate-panel-manufacturing/

[제안] 따라서 TAKT에 다음 경계를 둔다.

| 구성 요소 | 결정/관측 단위 | 맡아야 할 책임 | 실무 근거 |
|---|---|---|---|
| MES/스케줄러 | 로트, 웨이퍼, 공정 job | 작업 허용, 공정/챔버/제품 매핑, 보류 및 샘플링 | https://www.semi.org/en/products-services/standards/information_and_control |
| RMS(레시피 관리) | 레시피 버전, job별 instance | 승인된 기준값, 동적 파라미터 결합, 실제 다운로드 및 적용 기록 | https://ontoinnovation.com/software_for/advanced-substrate-panel-manufacturing/ |
| APC/R2R | 하나의 control thread에서 다음 run | 목표와 가용한 검사 이력에 따라 보정 제안 | https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface |
| 계측 서비스 | 웨이퍼/측정 위치/반복 측정 | 샘플 선택, 측정, 결과 공개, 품질 상태 | https://doi.org/10.1109/TSM.2007.907613 |
| 품질·정비 | 장비/계측기/챔버 및 자격 epoch | 고장·정비·교정·시험·재개 승인 기록 | https://www.iso.org/standard/10012 ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf |
| 독립 판정자 | 생산 로트 및 고정 평가기간 | 참값/기준측정 기반 OOS·과도응답·자원 손실 산정 | https://doi.org/10.59161/JCGM106-2012 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics |

### 1.2 원장에 남겨야 하는 레시피와 사건 시계

[제안] 하나의 로트 k에 대해 공정 step, product, layer, tool, chamber, recipe family, physical epoch를 control thread 식별에 사용할 수 있다. 처음부터 모든 조합을 개별 모델로 분리해 데이터가 희박해지는 것도 피한다. 제어 상태 공유는 명시된 실험 후 승인한다.

| 사건 또는 필드 | 단위와 의미 |
|---|---|
| lot_id, wafer_id, slot_id, process_job_id, chamber_id | 식별자, split/merge 전후 genealogy |
| recipe_definition_version, recipe_instance_id | 승인된 정의와 특정 실행에서 해석된 값 |
| u_proposed, u_approved, u_downloaded, u_applied | s, W, Pa 등 변수 원래 단위; 서로 같다고 가정하지 않음 |
| t_decision, t_start, t_end | s 또는 UTC 시각; 결정, 실행 시작, 완료 |
| t_sample_requested, t_met_start, t_acquired, t_released | s; 요청, 계측 시작, 취득, 결과가 제어기에 공개된 시각 |
| measurement_id, revision, validity | 측정 고유 키, 재측정·정정 버전 및 승인 상태 |
| measurement_plan_id, sampling_reason | 정기, 사건 후, 위험 증가, 재측정, 기준검증 등 |
| process_epoch, gauge_epoch | 공정 정비/계측 교정 전후를 구분하는 버전 |
| maintenance_id, qualification_id, intervention_reason | 개입 식별자, 실제 작업 구간과 시험·승인 |
| model_version, input_event_ids, decision_status | 모델·입력 lineage 및 승인/거절/실패/보류 상태 |
| reference_id, y_ref, U_ref, reference_method | 판정 전용 기준 품질과 불확도, nm 등 |

이 스키마는 본 보고서의 구현안이며 SEMI의 공식 메시지 필드명을 그대로 복제한 것이 아니다. 근거는 E40/E90/E94의 job·substrate 구분, E133의 PCS 연동, E148의 시간 동기화, E164의 공통 메타데이터 및 ISO 계측 관리이다. https://www.semi.org/en/products-services/standards/information_and_control ; https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object ; https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata ; https://www.iso.org/standard/10012

[제안] 의사결정 시점 t에서 사용 가능한 관측은 다음으로 정의한다.

$$
\mathcal I(t)=\{(j,m_j,u^{applied}_j,c_j,t^{released}_j):t^{released}_j\le t,\ valid_j=1\}\cup\{\text{그 시점까지 공개된 정비/교정/승인 사건}\}.
$$

j는 과거 run의 식별자, m은 품질 관측(nm), u는 실제 입력(s 등), c는 컨텍스트. 입력은 이 정보집합으로만 계산한다. 다음의 두 지연을 동시에 보관한다.

$$
L_j=t^{released}_j-t^{end}_j,\qquad
d_j=N_c(t^{released}_j)-N_c(t^{end}_j).
$$

L은 s 또는 min의 물리시간, d는 해당 제어 thread에서 공정 완료 후 결과 공개 전까지 시작한 run 수로 정의한다(경계 시각은 결과 공개→결정→새 작업 시작 순서). 다른 문헌의 metrology delay 정의와 다를 수 있으므로 이 식을 계약에 고정한다. 레시피 결정 시 측정의 추가 나이 A_j(t)=t-t^{end}_j[s]도 기록한다. 기계 내 실제 가공시간과 큐 대기, 측정, 승인 지연을 합계 하나로만 저장하지 않는다. 시간 동기화 관련 표준 근거: https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object

## 2. 실무 표준 지도: 무엇을 보증하고 무엇을 보증하지 않는가

아래 표준은 공식 공개 초록/소개에서 범위를 확인했다. 일부 표준의 전문은 유료이고 구매하지 않았으므로 조항 단위 적합성 인증 또는 규격의 모든 수식을 검증했다고 주장하지 않는다.

| 발행기관·표준·판 | 확인한 범위 | 우리 시스템의 적용 제안 | 확인하지 못한 사항 | URL |
|---|---|---|---|---|
| SEMI E133-0524 (2024), E133.1 | PCS와 기능군의 인터페이스, 메시징 | 모델 선택 및 결정 요청/응답 계약 | 보편 EWMA 튜닝값 not found | https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface |
| SEMI E40, E90, E94 | Processing Management, Substrate Tracking, Control Job Management | 로트/웨이퍼와 실제 작업 연결 | 상세 메시지 적합성 미검증 | https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI E125, E134, E157, E164 | 장비 자기기술, 데이터 수집, 모듈 공정 추적, 공통 메타데이터 | 입력/장비/실행 컨텍스트와 추적 | 전용 APC 상태 변수의 세부 요구 not found | https://www.semi.org/en/products-services/standards/information_and_control ; https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata |
| SEMI E148-0222 (2022) | 시간 동기화, TS-Clock Object; NTPv4 | 다중 장비의 시각 및 원천 시계 식별 | 특정 제어기가 요구하는 시계 오차 한계 not found | https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object |
| SEMI E151/E160 | 데이터 품질 이해 및 통신 | 무효·누락·정정 사유 전파 | 특정 규격의 데이터 품질 임계치 not found | https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI E10/E79/E116 | RAM 및 활용, 생산성/OEE, 장비 성능 추적 | 정비/시험/대기/생산 시간을 분리 | 장비별 정비 시간, 회복률 not found | https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |
| ISO 7870-6:2024, 2판 | EWMA 관리도, 평균의 작은 변화 검출 | 계측기 및 공정 감시용 필터와 레시피 조정 필터 구분 | R2R 폐루프 안정성 보증 not found | https://www.iso.org/standard/83852.html |
| ISO 10012:2026, 2판 | 측정 관리 시스템, 목적에 적합한 측정 결과 | 교정·검사계획·측정기 상태의 변경 및 추적 | 반도체 특화 계측기 교정 주기 not found | https://www.iso.org/standard/10012 |
| ISO 22514-7:2026, 3판 | 측정 과정 능력 및 적합성 평가; CMS/CMP, QMS/QMP | 제품 판정용 계측과 제어용 계측의 목적별 적격성 | 최신 전문 및 개별 수치 기준 미확보 | https://www.iso.org/standard/89276.html |
| ISO 5725-2:2025, 3판 | 표준 측정 방법의 반복성·재현성을 구하는 시험 | 교차 계측 및 반복 시험 설계 참고 | 특정 팹/챔버 R&R 값 not found | https://www.iso.org/standard/90054.html |
| JCGM 100:2008 및 106:2012, BIPM | 불확도 표현과 적합성 판정에 불확도의 역할 | 기준측정 U 및 판정 규칙 | 개별 제품의 허용 불확도 not found | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
| ILAC G8:09/2019, G24:2022 | 적합성 판정 규칙, 교정 간격 결정 지침 | 기준측정의 판정 위험 및 교정 주기 설정 | 모든 장비에 공통인 교정일수 not found | https://ilac.org/publications-and-resources/ilac-guidance-series/ |

ISO 22514-7:2026에 관해서는 최신 ISO 검색 색인이 2026년 9월 발행 및 2021판 폐기를 표시했으나 직접 재열람한 페이지의 이전 캐시에는 발행 준비 상태가 남아 있었다. 최신 발행 표시는 다음 공식 목록에서도 확인된다: https://committee.iso.org/ics/03.120.30/x/ . 이번에는 적용 범위만 사용했다. 구판의 공개 도입부는 제품 규격 판정과 공정제어 목적에 따라 측정 불확도의 비교 대상을 구분한다. 이는 구판 확인이며 최신판의 세부 기준값을 대신하지 않는다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A22514%3A-7%3Aed-2%3Av1%3Aen

[한계] IEC, VDA, VDI, ASTM, SAE의 공개 자료에서도 이 문제에 직접 적용 가능한 반도체 R2R 지연별 공통 가중치·overshoot·OOS 합격 숫자를 특정하지 못했다: **not found**. 관련성이 명확한 SEMI, ISO, JCGM, ILAC 및 자동차 MSA의 적용 범위를 중심으로 판단하며 다른 산업 규격의 번호나 기준을 추측하지 않는다.

## 3. (b) 현장에서 사용하는 제어·드리프트·지연 대응의 수학적 계약

### 3.1 관리도와 보정기는 다르다

[표준/제안] ISO 7870-6의 EWMA 관리도와 레시피를 바꾸는 R2R EWMA를 분리한다. 전자는 관측 시계열에 대한 탐지 통계량이다. 예를 들어 독립·정상·동분산 관측 e_i에 대해 본 보고서가 명시하는 전형적인 EWMA 관리도는 다음과 같다.

$$
Z_i=(1-\alpha)Z_{i-1}+\alpha e_i,\quad
\sigma_{Z_i}^2=\sigma_e^2\frac{\alpha}{2-\alpha}[1-(1-\alpha)^{2i}].
$$

Z 및 e는 nm, 분산은 nm², alpha는 0보다 크고 1 이하인 무차원 가중치, i는 실제 승인된 새 관측 수, 초기값 Z_0=0. 식의 분산은 독립 관측을 가정하여 기하급수 가중치 제곱합으로 유도했다. 관리 한계를 정할 때 관측 상관과 재측정의 영향을 검증한다. 출처(관리도 범위): https://www.iso.org/standard/83852.html

[특허/관행] 반면 IBM의 공개 출원은 실제 및 가상 계측을 결합하는 R2R, dEWMA와 predictor-corrector 등을 기술한다. Baseman, He, Yashchin, Zhu(2014), US20140031968A1, 2014-01-30, International Business Machines Corp. https://patents.google.com/patent/US20140031968A1 . 특허의 기술 제안은 운용 실적의 독립 증명이 아니다.

[제안] 기본 레시피 보정기는 아래처럼 유지한다.

$$
m_j=y_j^*+b_g(t_j^m)+v_j,\quad y_j^*=B u_j+a_j+\epsilon_j^p,
$$
$$
z_j=m_j-\hat B u_j^{applied},\quad \hat a\leftarrow(1-\lambda)\hat a+\lambda z_j,\quad
u_k^{proposed}=(r_k-\hat a)/\hat B.
$$

y*는 잠재 실제 품질(nm), m은 관측(nm), b_g는 계측기 편향(nm), v는 측정 반복오차(nm), a는 공정 편차(nm), epsilon^p는 실제 제품 산포(nm), B와 Bhat은 실제 및 모델 감도(nm/s), u는 보정 시간(s), r은 목표(nm), lambda는 보정기 무차원 가중치이다. 과거 결과는 해당 결과를 만든 실제 레시피로 잔차를 계산한다. RMS의 실행 제약(상하한, 변경율, 승인)을 적용한 후 u_applied를 기록한다. Bhat=0 또는 감도 부호가 확인되지 않은 경우 보정 금지. 식의 이론 및 안정성 전제는 기존 보고서 및 Good, Qin(2006), IEEE TSM 19(1), 78–86, https://doi.org/10.1109/TSM.2005.863211 에 상세하다. 현장형 실행·승인 설계의 근거는 https://ontoinnovation.com/software_for/advanced-substrate-panel-manufacturing/ 이다.

고정 지연별 특성근, 감도 불일치 및 확률 지연의 안정성 검문은 기존 일반 조사에서 계산했다. 이번 관점에서 바뀌는 것은 그 검문의 입력을 실제 로그와 적격 계측으로 제공하고, 실패하는 조건에서 생산 정책을 명시하는 것이다.

### 3.2 시간/사용량 드리프트와 개입으로 인한 단계 변화 구분

[제안] 동일 레시피와 공정 epoch 내에서 공정 편차를 다음과 같이 모델링한다.

$$
a(t+\Delta t)=a(t)+\beta_t\Delta t+\beta_n\Delta N+w,\qquad
a(t_{PM}^+)=a(t_{PM}^-)+J_{PM}.
$$

beta_t[nm/h]는 시간 의존 추세, beta_n[nm/wafer]는 사용량 의존 추세, Delta t[h]와 Delta N[wafer]는 경과 시간과 누적 처리량, w[nm]는 잔여 외란, J_PM[nm]은 정비에 따른 변화량이다. 동일한 생산 속도만 관측하면 두 드리프트 항의 분리가 어려우므로 시간과 처리량을 독립적으로 변화시키는 시험이 필요하다. 정비의 효과 방향을 강제하지 않는다.

IBM의 공개 출원 식 (1)은 처리량/막 두께 y_n을 평균 처리율 r_n과 가공 시간 t_n의 곱으로 표현한다. 이와 같은 공정에서 y가 nm, t가 s라면 r은 nm/s이다. 단, 제거율이 시간이나 레시피에 따라 비선형으로 변하는 경우 상수율 근사를 별도 검증해야 한다. 해당 특허는 실제 및 예측 품질을 이용한 여러 보정법을 공개하나, 실제 지연별 보증된 안정 영역과 각 챔버의 양산 계수는 **not found**. https://patents.google.com/patent/US20140031968A1

[제안] 드리프트 후보의 가장 단순한 구현은 관측 간격 h_i를 사용한 level/trend 갱신이다.

$$
a_i^-=a_{i-1}+h_i D_{i-1},\quad e_i=z_i-a_i^-,\quad
a_i=a_i^-+\lambda_1e_i,\quad D_i=D_{i-1}+\frac{\lambda_2}{h_i}e_i.
$$

a와 e는 nm, h_i는 h 또는 run(동일 단위를 고정), D는 nm/h 또는 nm/run, 두 lambda는 무차원. h_i>0이고 같은 epoch의 사건시간 순으로만 갱신한다. 동일 시간의 반복 측정은 사전 정의한 집계로 처리하며 역순 자료를 직접 이 식에 넣지 않는다. 미래 시점으로 외삽한 a_i+(t-t_i)D_i를 레시피 계산에 사용한다. 이는 본 보고서의 level/trend 후보식이지 특정 벤더가 사용하는 공식이 아니다. dEWMA와 지연을 갖는 산업 식각 연구의 근거: Wang, He, Qin, Bode, Purdy(2005), IEEE TSM 18(2), 309–319, https://doi.org/10.1109/TSM.2005.846819 (기존 보고서와 공통). 벤더 제품별 실제 lambda_1, lambda_2, trend cap의 값은 **not found**.

### 3.3 불규칙 지연: 검사 운영과 제어 입력 관리

[현장] Holfeld 등의 AMD 사례는 검사 결정에 과거 컨텍스트, APC/R2R/FDC 요청 및 정비 같은 사건을 결합하였다. 생산 중 항상 균일한 관측 간격을 가정할 수 없음을 보여 준다. https://doi.org/10.1109/TSM.2007.907613

[제안] 제어기에 들어오는 결과를 다음 규칙으로 분기한다.

| 조건 | 처리 |
|---|---|
| 결과 미도착 | 새 관측 없는 상태를 유지 또는 승인된 추세만 예측; 같은 m을 반복 적용하지 않음 |
| 오래된 측정 | 사전 등록한 age limit 초과 시 observe-only; 별도 OOS 경보는 유지 |
| 역순 도착 | thread별 마지막 사용 사건과 비교, 단순 버전은 보정 입력에서 제외; 향후 사건시간 재추정과 비교 |
| 새 계측이 여러 개 | 고유 measurement_id/revision 및 고정된 처리 순서, 중복 갱신 방지 |
| 정비 epoch 불일치 | 이전 측정은 물리 분석/감사에는 보존, 새 상태의 직접 업데이트에서는 제외 |
| 계측기 상태 미확인 | 레시피 보정을 동결하고 교차 측정/교정 확인을 요청 |
| 추세 외삽 위험 | 범위와 uncertainty 제한; 선행 시험 또는 hold 여부는 별도의 생산 결정 |
| 입력 승인 거절/장비 반영 실패 | 해당 명령을 실행한 것으로 간주하지 않으며 실제 입력을 다음 잔차 계산에 사용 |

이 표는 SEMI의 규범 조항이 아니라 본 보고서의 운영 규칙이다. 인터페이스, 시간, 측정 품질 관리의 근거는 https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object ; https://www.iso.org/standard/10012 . 모든 팹에서 사용되는 공통 age limit 또는 timeout 값은 **not found**.

[벤더/조건부] 실측 지연을 줄이는 방법으로 통합 광학 계측, 기존 공정 센서를 이용한 virtual/computational metrology, 검사 계획 변경을 고려할 수 있다. ASML은 375F에서 사전 wafer mapping과 광학 계측을 결합한 고밀도 추정 지도를 설명하고, 1385에서 후식각 실구조 계측과 고밀도 샘플링 가능성을 설명한다. https://www.asml.com/en/products/metrology-and-inspection-systems/yieldstar-375f ; https://www.asml.com/en/products/metrology-and-inspection-systems/yieldstar-1385 . 375F의 계산 지도를 전량 독립 실측이라고 표시하지 않는다.

[제안] VM을 도입할 때 실제 결과 m과 추정 결과 v_hat을 다른 이벤트 타입으로 기록한다. 물리 측정과 VM의 두 예측 잔차가 동일 계측기로 학습되어 상관되면 독립 관측으로 합산하지 않는다. 독립·불편향·동일 측정대상이라는 제한된 조건에서만

$$
\hat y=\frac{m/R_m+\hat v/R_v}{1/R_m+1/R_v},\quad
R_{combined}=(1/R_m+1/R_v)^{-1}
$$

을 사용할 수 있다(역분산 가중 최소제곱의 직접 유도). m과 v_hat은 nm, R은 nm². 가상계측의 분산은 홀드아웃 물리 기준으로 추정하고, 편향·상관·모델 변경은 별도 검증한다. 이 결합식은 특정 상용 제품의 내부 식이 아니다. 실측/가상 계측의 결합에 대한 산업 기술 근거: https://patents.google.com/patent/US20140031968A1 . 특정 팹의 VM 오차 공분산과 보정 가중치: **not found**.

## 4. (c) 현장에서 실제 사용하는 수치, 단위, 전이 조건

### 4.1 로트/웨이퍼 검사 계획, 계측 및 성능 수치

| 출처 및 증거 | 보고 수치 | 단위·분모·조건 | TAKT로 옮길 수 있는 것 / 옮길 수 없는 것 |
|---|---|---|---|
| Holfeld, Barlovic, Good (2007), IEEE TSM 20(4), 393–399 [현장]. https://doi.org/10.1109/TSM.2007.907613 ; https://www.researchgate.net/publication/3284358_A_Fab-Wide_APC_Sampling_Application | 규칙 예시: 장비 entity 20%, 제품 30% 이상, 레시피×제품 15% 이상, 특정 사건 후 3로트; 웨이퍼 예시에서는 로트당 최대 4개 및 슬롯 커버리지 관리 | 각각 해당 context의 로트 비율, 사건 후 로트 개수, wafers/lot. AMD Fab30/36의 동적 검사 사례 | 검사 정책을 단일 비율이 아닌 다중 제약으로 설계. 이 숫자들을 전 공정의 권장 검사율로 이식 금지. 전체 실제 검사율·지연 분포 not found |
| 같은 AMD 사례 [현장] | 한 챔버에서 마지막 웨이퍼 1개, 두 챔버면 각 마지막 웨이퍼 1개를 선택하는 예 | 웨이퍼/chamber; Fig.12의 설명 | 챔버별 대표성 및 공정 순서 보존. 모든 공정에서 마지막 웨이퍼가 대표적이라는 보증 없음 |
| Cortez, Critical Manufacturing, Advanced MES Capabilities for Semiconductor Front-End Manufacturing, 백서 p.14, 정확한 발행 연도 not found (공개 업로드 경로 2024/09). [벤더] https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf | 예시 제품 P1 10로트 중 1로트, 장비 Litho-01 4시간에 1로트; 챔버당 1웨이퍼 | 10%, lot/4h, wafer/chamber; 제품 문서의 시나리오 | 시간·카운터·이전 챔버에 따른 검사 규칙 표현. 실측 분포나 권장값 아님 |
| Baseman et al. (2014), IBM US20140031968A1 [특허]. https://patents.google.com/patent/US20140031968A1 | plasma etch 계측 지연이 최대 3일일 수 있다는 예시 | 일, 공정 및 배치 상황에 한정. 표본 수/분위수/가동률 not found | 장시간 지연 stress scenario의 근거로 사용 가능, 현대 팹의 3일 SLA 또는 지연 상한으로 채택 금지 |
| IBM 같은 특허, plasma deposition 예측 사례, Fig.3 [특허] | 488개 목표 측정, 12개 변수, 8개 챔버, train/test 80/20% 무작위 분할 50회; PLS RMSE 약 0.6–0.95, GM 약 0.2–0.3 | 측정 개수, 정규화된 출력 RMSE(평균 0, 표준편차 1), 챔버별 비교 | 교차 챔버 모델의 예측 평가 참고. nm 환산 불가, 시간 홀드아웃/실제 폐루프 OOS 효과 아님, 원자료 not found |
| ASML YieldStar 375F 제품 문서 [벤더]. https://www.asml.com/en/products/metrology-and-inspection-systems/yieldstar-375f | 425–885 nm 연속 선택 파장, 로트당 수천 측정점; computational metrology 옵션의 overlay 성능 10–20% 개선 가능 주장 | 광학 파장 nm(측정 정확도와 다름), points/lot, 성능 개선 상대비. 상대비의 정확한 metric/분모 및 기준 조건 not found | 트랙 통합과 별도 검사, 관측 밀도와 서비스시간을 각각 모델링. 10–20%를 OOS 감소율이나 실제 정밀도 nm로 사용 금지 |
| ASML YieldStar 1385 [벤더]. https://www.asml.com/en/products/metrology-and-inspection-systems/yieldstar-1385 | nanometer 수준의 후식각 overlay 측정 정확도 주장 | 품질 길이 단위, 정확한 불확도/wafer per hour 값 not found | 별도 계측 경로, 층별·사이트별 측정 가능성. 고정 서비스시간 상수는 not found |
| Applied Materials (2008-07-10), E3 제품 출시 자료 [벤더]. https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-launches-breakthrough-e3-equipment-and-process | process capability 30% 초과 향상 가능, OEE 최대 20% 향상 가능 | 벤더 상대 개선 주장, 기초 Cpk/OEE, 기간, 표본 수, 개별 R2R 기여분 not found | FDC·R2R·장비 성능 추적을 통합하는 이유. 이 개선율을 우리 판의 기대값으로 사용 금지 |
| Onto Innovation RF BAW 적용 소개 [벤더]. https://ontoinnovation.com/market_segment/silicon-wafer-manufacturing/ | 웨이퍼 내 비균일성을 한 자릿수 규모(order of magnitude) 줄였다는 주장 | 비균일성의 상대 감소, 절대 nm·표본 수·독립 검증 not found | 웨이퍼별 두께 지도→후속 trim의 공간 제어 사례, 단일 로트 피드백과 구분 |
| Onto Discover R2R 제품 소개 [벤더]. https://ontoinnovation.com/products/discover-run-to-run/ | 수천 장비, 수백 공정에서 동작한다는 소개 | 설치/적용 규모의 대략적 주장, 고객별 데이터·적용 조건 not found | high-mix 소프트웨어의 구현 가능성, 폐루프 안정성 수치 아님 |

AMD 논문은 제조사 실무자의 공개 산업 보고라 증거 수준이 높지만 외란 후 overshoot, OOS의 쌍별 대조 실험은 아니다. 나머지 공급사 자료는 기능과 일부 예시 수치를 뒷받침할 뿐 정확한 비교 조건이 없으므로 공정 계수로 채택하지 않는다.

### 4.2 계측 능력: 자동차 MSA의 실무 수치와 반도체 적용 한계

AIAG(2010), Measurement Systems Analysis, 4th ed., Chrysler/Ford/GM Supplier Quality Requirements Task Force를 인용한 Minitab 공식 기술지원 문서에 따르면 %StudyVar 기준은 10% 미만 수용, 10–30% 적용·비용 조건부, 30% 초과 개선 필요이며, 분산 기여율은 각각 1%, 9% 경계이다. 구분 범주 수(ndc)는 5 이상을 제시한다. 이 자료는 AIAG 원본 전문이 아니라 산업 통계 SW 벤더의 인용 지침이다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/

[제안/정의] 독립 분산 성분으로 모델링되는 경우의 단순 MSA 식을 명시한다.

$$
\sigma_{GRR}^2=\sigma_{repeat}^2+\sigma_{reprod}^2,\quad
\sigma_{total}^2=\sigma_{part}^2+\sigma_{GRR}^2.
$$
$$
\%StudyVar=100\frac{\sigma_{GRR}}{\sigma_{total}},\quad
\%Contribution=100\frac{\sigma_{GRR}^2}{\sigma_{total}^2},\quad
\%Tolerance=100\frac{6\sigma_{GRR}}{USL-LSL}.
$$

sigma는 nm 등의 측정 단위의 표준편차, 제곱은 nm². USL과 LSL은 제품 규격 상·하한(nm). %StudyVar와 %Contribution을 혼동하지 않으며 %Tolerance의 6은 여기서 택한 study variation의 관례적 배수이다. 표본의 실제 부품 산포가 과도하게 넓거나 좁으면 %StudyVar가 바뀐다. 반복성·재현성의 기본 시험 참고: https://www.iso.org/standard/90054.html ; 6 sigma 및 %Tolerance 설명: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/expanded-gage-r-r-study/interpret-the-results/key-results/

예를 들어 sigma_GRR=0.1 nm, sigma_part=0.5 nm, 규격폭 2 nm인 합성 사례에서는 StudyVar 약 19.6%, Contribution 약 3.85%, Tolerance 30%이다. 앞의 두 지표는 조건부 영역이지만, 제품 판정용 허용 여부는 별도다. 이 값은 식을 이용한 자체 계산이며 특정 반도체 장비 측정치가 아니다.

[조건부] AIAG의 자동차 공급망 지침을 SEMI 또는 반도체 고객 사양의 의무 기준으로 사용하지 않는다. 특히 광학 측정의 표본 위치, target 구조와 실제 소자의 차이 및 공간 공분산을 단순 scalar R&R로 흡수하지 않는다. ISO 22514-7:2026의 공개 범위도 주로 단순 1차원 측정에 맞춰져 있다. https://www.iso.org/standard/89276.html

### 4.3 독립 기준 측정과 오분류의 수치 계약

[표준/제안] 기준측정도 불확도가 있다. JCGM 100:2008의 불확도 표현과 JCGM 106:2012의 적합성 평가 지침을 참조하여, 독립이고 선형화가 유효한 입력 X_i의 표준불확도 u_i를 사용하면

$$
u_c^2(y)=\sum_i (\partial f/\partial X_i)^2 u_i^2,\qquad U=k u_c(y)
$$

로 계산한다. 상관이 있으면 공분산 항이 추가된다. y=f(X)는 측정량(nm), u_c와 U는 nm, k는 무차원 coverage factor이다. 해당 공정/분포에 맞는 k 및 coverage를 따로 결정한다. https://doi.org/10.59161/JCGM100-2008E

[제안] 예시로 기준 측정 y_ref의 확장 불확도 U_ref를 이용한 보수적 3분류를 적용할 수 있다.

- 명백한 적합: y_ref-U_ref >= LSL 및 y_ref+U_ref <= USL.
- 명백한 부적합: y_ref+U_ref < LSL 또는 y_ref-U_ref > USL.
- 나머지: 경계/불확실. 재측정 여부 또는 손실 기반 판정 규칙을 사전에 결정한다.

이는 프로젝트용 interval decision rule로, 모든 상황에서 동일 소비자 위험을 보증하지 않는다. 출처: JCGM 106:2012, https://doi.org/10.59161/JCGM106-2012 ; ILAC G8, https://ilac.org/publications-and-resources/ilac-guidance-series/ . 실제 TAKT 제품별 U_ref, 허용 guard band, 고객 위험 목표: **not found**.

동일 로트의 생산 계측 분류와 독립 기준 분류가 모두 존재할 때 false accept = (기준 OOS인데 생산 계측이 pass인 수)/(기준 OOS 수), false reject = (기준 적합인데 생산 계측이 fail인 수)/(기준 적합 수)로 정의한다. 기준 불확실 수 및 전체 기준 미측정 수를 별도 표기한다. 분모가 0이면 0%가 아니라 미정. 동일한 모형의 추정값을 참값으로 사용하는 경우 독립 평가로 인정하지 않는다.

### 4.4 안정성과 생산 능력은 다른 성과

[표준] SEMI E10은 관측 기간의 장비 RAM·활용 상태 정의를 제공하고 E79는 생산성 지표를 다룬다. SEMI의 공식 교육 자료는 둘을 현장 지표 적용과 연결한다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics

[제안] TAKT 내부 장부는 우선 다음의 명시적 분모를 사용한다. 이는 E10/E79의 정식 OEE 공식을 복제한 것이 아니다.

$$
H_{loss}=\sum_{\ell\in tools}\operatorname{duration}(\bigcup I_{\ell,unavailable}),
\quad R_{good}=\frac{N_{good}}{T_{horizon}},
\quad f_{qual}=\frac{H_{qualification}}{H_{scheduled}}.
$$

H_loss는 tool-hour, T_horizon은 h, R_good은 good lots/h, f_qual은 무차원, H_scheduled는 같은 평가 기간의 예정 tool-hour. 정비·자격시험·hold의 중첩 구간을 중복 합산하지 않는다. 정비 전후에는 공정용 장비의 정상복귀, 계측기의 정상복귀, 생산 승인, 다음 제품의 실제 품질을 각각 기록한다.

장비 가용시간 감소가 곧 동일 규모의 라인 throughput 손실이라는 일반 규칙은 채택하지 않는다. 실제 생산 손실은 병목 및 WIP와 함께 이산사건 시뮬레이션으로 산정한다. 실제 장비별 정비 소요시간, 자격시험 비용 및 APC 보정량 변화당 비용: **not found**.

## 5. (d) 공개 검증 자료: 새로 확보할 수 있는 기준계측과 불완전한 폐루프 자료

### 5.1 검증 목적별 후보 및 접근 조건

| 자료/저자·기관·연도 | 공개 내용 | 접근 조건 및 제약 | 사용 가능한 검증 / 불가능한 검증 | URL |
|---|---|---|---|---|
| NIST METIS, ALD hafnia/silicon 웨이퍼 평탄화 데이터(mds2-3930), 정확한 저자/발행연도 not found | 200 mm ALD 웨이퍼의 XRR 및 가변 파장 분광 타원계(SE) 데이터가 카탈로그에 등재 | 공식 카탈로그 공개; DOI 직접 재열기 실패. 원시 파일·라이선스·조건별 샘플 수 미확인, not found | 서로 다른 물리 계측법의 비교 후보. 동일 위치 대응과 독립 불확도는 파일에서 확인 필요. lot별 recipe/correction history/지연 not found | https://www.nist.gov/metis/products ; https://doi.org/10.18434/mds2-3930 |
| Belzer, Chandler-Horowitz, Novotny, Candela, Croarkin(1988), NBS SP 260-109 | Si 기판 SiO2 막의 타원계 파라미터 및 유도 두께/굴절률 SRM-2530 인증 연구 | 무료 공개 출판물. 자료 검색에서 첫 배치 약 52 웨이퍼, nominal 50/100/200 nm 확인. 현재 실물 구입 가능 여부 및 재사용 라이선스 not found | 기준시편의 두께 계측/교정 시험 설계. 현재 팹 레시피·APC 개입 로그가 아님 | https://www.nist.gov/publications/standard-reference-materialspreparation-and-certification-srm-2530-ellipsometric ; https://doi.org/10.6028/NBS.SP.260-109 |
| NIST Nanometer-Scale Planar Reference Materials (2024 시작, 2025 갱신) | 박막 기준물질 개발 계획, 시험 wafer 또는 diced piece와 물리 특성 제공 목표 | 공식 설명 무료. 물질 제공은 기관 문의 필요; 현재 공정별 인증 목록은 not found | 팹 고유 기준시편의 전이성 문제와 independent reference 구축 방향. 실제 R2R 로그 없음 | https://www.nist.gov/programs-projects/nanometer-scale-planar-reference-materials |
| AMD Fab30/Fab36, Holfeld et al. (2007), IEEE TSM | 동적 검사 규칙 및 사례 그래프 | 출판사 DOI 및 검색된 저자 사본 일부. 원시 lot/wafer/recipe/승인 correction/event log, 데이터 라이선스 not found | 검사 선택 로직의 사례 재현. 폐루프 실측 성능 재계산 불가 | https://doi.org/10.1109/TSM.2007.907613 ; https://www.researchgate.net/publication/3284358_A_Fab-Wide_APC_Sampling_Application |
| IBM US20140031968A1 (2014), 특허 | 실제 측정과 VM 결합 구조 및 정규화된 예측 성능 사례 | 특허 설명 공개 열람. 개별 데이터 파일, 보정 이력, 데이터 재사용 허가 및 타 팹 적용 조건 not found | 계측 지연과 VM 설계 참고, 폐루프 검증 원자료 아님 | https://patents.google.com/patent/US20140031968A1 |
| 기존 조사에서 발견한 PHM Society CMP(2016), BOSCH plasma etch (Sayyed et al., 2025), SECOM (McCann, Johnston, 2008) | 공정·센서·측정 또는 결함 분류 자료 | 구체 범위와 기존 출처는 일반 조사에 이미 기술. 이번에는 원자료 다운로드 및 이용 약관 추가 확인을 하지 않았다 | 부분 공정 검증을 계속 사용하되 실제 연속 correction ledger가 있다고 가정 금지 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt.md ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://zenodo.org/records/17122442 ; https://archive.ics.uci.edu/dataset/179/secom |

공개 데이터의 장점은 파일의 관측값을 검증에 활용할 수 있다는 점이지 데이터가 공개되어 있다는 이유로 다른 정책의 반사실 결과가 직접 관측되는 것은 아니다. 특히 공개된 센서 trace에서 실제 APC 보정 명령을 역추정하고 그것을 정답 correction history로 확정하지 않는다. **요구된 완전한 실제 팹의 시간순 lot-level recipe, correction history, metrology acquisition/publication, independent reference, maintenance intervention 및 생산량 결합 데이터: not found.** 위 자료는 접근·용도별 부분 자료일 뿐이다.

### 5.2 최소 내부 데이터 수집 계획

[제안] 제조 업체 또는 연구용 장비에서 별도의 승인된 시험을 수행할 때 다음 다섯 종류의 행을 immutable 원장으로 구성한다.

| 데이터 묶음 | 핵심 변수 | 검증에서의 역할 |
|---|---|---|
| process_run | run/lot/wafer ID, 장비/챔버, start/end, 실제 recipe instance, 제품 목표 및 규격 | 제어량과 결과의 인과적 연결 |
| measurement | plan ID, request/acquisition/release, wafer/site, raw/corrected 값, gauge ID, calibration version, uncertainty | 지연 및 측정기 변동 식별 |
| reference_measurement | 블라인드 고정 계획, 기준시편/기준 방법, 기준값과 U, 판정 | 제어 입력과 다른 독립 결과 |
| correction | 의사결정 시점, 가용 관측 ID, 원래 제안, 승인/거부, 실제 반영, 이유 및 버전 | 재생/비교 및 누출 검출 |
| intervention | 공정 정비, 계측 교정, 레시피 변경, 검사 계획 변경의 시작/종료, before/after 자격 시험과 승인 | 원인 라벨 및 용량 비용 |

현장 계측 신뢰성 원칙: https://www.iso.org/standard/10012 ; https://doi.org/10.59161/JCGM100-2008E . 실행 컨텍스트/측정 전략/작업 이력의 근거: https://www.semi.org/en/products-services/standards/information_and_control ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf

시험은 허용된 공정창에서 설계된 소규모 레시피 변화, 일정 레시피 반복, 공정 정비와 계측 교정의 분리, 같은 기준시편 반복 측정을 포함한다. 생산상 안전하지 않은 고장을 실제로 주입하라는 권고가 아니다. 승인된 시험과 시뮬레이터 외란 주입을 구분한다. 판정자가 사용한 audit sample은 모든 정책에 동일한 계획을 적용하고, 별도의 연구 관측치가 실제 운영에서도 필요하다면 시험 소요 자원을 비용에 포함한다. 데이터 소유기관 승인, 익명화 후 보존 기간, 외부 재배포 여부는 아직 미확정이다.

## 6. (e) 별도 재현 비교 — 정비 후 재자격과 지연 결과의 방호

기존 보고서가 EWMA와 사건시간 Kalman을 비교했으므로 이번에는 동일 EWMA를 유지하고 현장 운영 정책만 바꾼다. 동기는 AMD 사건 후 검사, MES의 정비 후 장비 자격 확인 및 선행 시험의 구현 사례이다. https://doi.org/10.1109/TSM.2007.907613 ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf . 합성 수치·알고리즘은 아래 자체 실험이며 위 출처의 실측 수치를 재현한 것이 아니다.

### 6.1 시나리오 및 사전 설계

모든 팔은 생산 대상 작업이 계속 대기하는 하나의 공정 장비와 별도 생산 계측 큐를 갖는다. 80개의 가상 시간 슬롯, 한 슬롯에 생산 로트 1개를 처리할 수 있다고 가정한다. 슬롯은 실제 초/분으로 식별하지 않은 단위이며 실제 TAKT의 공정시간이 아니다. 목표는 0 nm(기준 대비 편차), 규격은 [-1,+1] nm. 정상 시 공정 오프셋은 시간 슬롯당 +0.06 nm, t=20,21의 공정 정비 뒤에는 step 및 0.025 nm/slot 드리프트를 준다. 실제 레시피 감도 B는 개발 1, 홀드아웃 1.2 nm/s, 모델 감도 1 nm/s. 레시피 제한 ±5 s. 모든 팔 lambda=0.35.

| 항목 | 개발(dev) | 홀드아웃(heldout) | 계측 이상 반례(gauge) |
|---|---|---|---|
| 독립 seed | 0..49 | 100..149 | 100..149(홀드아웃과 공통 외생 난수) |
| 정비 후 offset | +[2.4+0.025(t-22)] nm | -[2.4+0.025(t-22)] nm | 홀드아웃과 동일 |
| 공정 산포 | sigma 0.12 nm | 동일 | 동일 |
| 생산 계측 잡음 | sigma 0.08 nm | 동일 | 동일 |
| 계측 서비스 | FIFO, 2 slots | 동일 | 동일 |
| 취득 후 공개 추가 지연 | 균등 정수 1..2 slots | 1..8 slots, 순서 역전 가능 | 동일 |
| 계측기 편향 | 0 | 0 | 취득 시각 t=40..54에 +2.5 nm, 미고지 |
| 독립 시험 계측 잡음 | sigma 0.04 nm | 동일 | 동일 |

숫자는 실험 목적상 임의 설정이다. 지연이 큐 상태에 따라 발생하며 추가 지연은 처리 슬롯별로 고정한 난수이다. 동일 seed를 세 팔에 사용하여 시각 기준 외생 환경을 맞췄다. 정책에 의해 생산 슬롯이 달라질 수 있으므로 로트 ID를 동일하다고 주장하지 않으며, 결과는 고정 시간 창의 정책 비교이다.

| 팔 | 규칙 |
|---|---|
| B: 합성 기준 | t=22에서 추정치 초기화. t가 3의 배수인 생산 슬롯에 검사 요청, 결과 공개 순서대로 EWMA. 유지보수 후 곧 생산 재개. 실제 승인된 팹 또는 TAKT의 기준 정책이 아님 |
| C: guard | B의 검사 계획·생산 일정·EWMA와 동일, 추가로 정비 이전 run, age>10 slots, 이미 반영한 최근 run보다 오래된 결과를 보정 입력에서 차단 |
| D: 재자격+guard+강화 검사 | C의 guard 사용. t=22..25 생산 보류. t=22 시험 웨이퍼를 기준 레시피로 처리, 별도 reference 자원으로 t=24 결과 확보 후 보정. t=24 두 번째 시험, t=26 결과가 ±1 nm 안이면 생산 재개, 불합격이면 평가 종료까지 보류. t=26..28의 생산분을 추가 검사 |

D의 두 자격시험은 생산 장비를 소비한다. 독립 기준 시험자원의 고정 응답 2슬롯을 가정하며 생산 계측 큐와 별도이다. 반복 자격시험 정책, 기준기 고장, 여러 공정 장비 병목 및 검사비는 포함하지 않았다. D는 세 가지 운영 변경을 동시에 포함하므로 개별 효과 귀속은 불가하다. C와 B는 guard만 다른 통제 비교이다. D는 가상 기준 측정의 잡음만 포함하는 간단한 monitor wafer 시험(생산 로트 산포와는 다름)으로 모델링했다.

### 6.2 결과 지표와 분모

정비 후 t>=22에서 생산 완료한 로트 집합 P에 대해

$$
N_{OOS}=\sum_{i\in P}1[|y_i^*|>1\,nm],\quad
f_{OOS}=\frac{N_{OOS}}{|P|},\quad
O_{opp}=\max(0,\max_{i\in P}[-s(y_i^*-r)]).
$$

s는 외란의 방향(dev +1, 그 외 -1), O_opp는 nm의 최대 반대 방향 편차(overshoot). y*는 시뮬레이터 평가자만 접근하며 생산 제어기는 y*를 읽지 않는다. 생산 장부는 전체 80슬롯의 good lots 수, 처리 로트 수, 자격시험으로 생산하지 못한 슬롯 수, 요청 검사 수 및 미도착 결과를 별도로 기록한다. 반대 방향 overshoot만 낮은 팔이 계속 같은 방향으로 목표를 놓칠 수 있으므로 OOS와 함께 판단한다. 실제 현장은 독립 reference 기반 OOS와 미판정 건수를 병기할 필요가 있다.

### 6.3 실행 가능한 코드(표준 Python 3)

아래 코드는 이번 채팅에서 실제로 실행하였다. 별도 외부 데이터나 패키지가 필요 없다. 코드와 수치는 본 보고서의 독립 합성 회귀 시험이며 참조 URL은 본 파일이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt-practice.md

~~~python
import random, statistics as st

def run(seed, case, arm):
    rng = random.Random(seed)
    p = [rng.gauss(0, .12) for _ in range(80)]
    m = [rng.gauss(0, .08) for _ in range(80)]
    ref = [rng.gauss(0, .04) for _ in range(80)]
    lag = [rng.randint(1, 2 if case == 'dev' else 8)
           for _ in range(80)]
    sign = 1 if case == 'dev' else -1
    B = 1 if case == 'dev' else 1.2

    def offset(t):
        return .06*t if t < 20 else sign*(2.4 + .025*(t-22))

    def gauge(t):
        return 2.5 if case == 'gauge' and 40 <= t < 55 else 0

    a = 0.; last = -1; free = 0
    events = []; rows = []
    rejected = 0; requests = 0; qok = True
    q1 = 0.; q2 = 0.; qual_hold = 0

    for t in range(80):
        if t == 22:
            a = 0.; last = -1
        for release, j, measurement, u in sorted(events):
            if release != t:
                continue
            if arm != 'B' and (
                (t >= 22 and j < 20) or t-j > 10 or j <= last
            ):
                rejected += 1
                continue
            a = .65*a + .35*(measurement-u)
            last = j
        if t in (20, 21):
            continue
        if arm == 'D' and 22 <= t < 26:
            qual_hold += 1
            if t == 22:
                q1 = offset(t) + ref[t]  # queued, used at t=24
            if t == 24:
                a = q1
                q2 = offset(t) - B*a + ref[t]  # used at t=26
            continue
        if arm == 'D' and t == 26:
            qok = abs(q2) <= 1
        if not qok:
            qual_hold += 1
            continue
        u = max(-5, min(5, -a))
        y = B*u + offset(t) + p[t]
        rows.append((t, y))
        if t % 3 == 0 or (arm == 'D' and 26 <= t < 29):
            acq = max(t+1, free) + 2
            free = acq
            events.append((acq+lag[t], t, y+gauge(acq)+m[t], u))
            requests += 1
    post = [y for t, y in rows if t >= 22]
    return (
        sum(abs(y) > 1 for y in post),
        len(post),
        max([0] + [-sign*y for y in post]),
        sum(abs(y) <= 1 for _, y in rows),
        len(rows), requests, rejected, qual_hold,
        sum(e[0] >= 80 for e in events)
    )

cases = [('dev', range(50)), ('heldout', range(100,150)),
         ('gauge', range(100,150))]
for case, seeds in cases:
    for arm in 'BCD':
        r = [run(s, case, arm) for s in seeds]
        print(case, arm, tuple(round(st.mean(c), 3)
                               for c in zip(*r)))

# Paired mean and approximate 95% t interval: n=50, df=49.
import math
for case, seeds in cases:
    for arm in 'CD':
        diffs = [tuple(x-y for x,y in
                       zip(run(s,case,arm),run(s,case,'B')))
                 for s in seeds]
        for i, v in enumerate(zip(*diffs)):
            if i in (0,2,3):  # OOS, overshoot, good lots
                mu = st.mean(v)
                h = 2.0096 * st.stdev(v) / math.sqrt(len(v))
                print(case, arm, i, round(mu,3),
                      round(mu-h,3), round(mu+h,3))
~~~

### 6.4 실제 실행 결과

50개 paired seeds의 평균값. OOS의 분모는 정비 후 생산 로트이며 good과 생산 수는 전체 시간창이다. D에서 추가 기준 측정 두 번은 생산 계측 요청 수에 포함하지 않으므로 총 측정 자원비는 별도로 더한다.

| 조건 | 팔 | 정비 후 OOS 수/생산 수(평균) | 반대방향 overshoot nm | good lots/80 slots | 전체 생산 lots | 생산 계측 요청 | guard 제외 | 자격시험/보류 slots | 결과 미도착 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dev | B | 11.34 / 58 | 0.027 | 66.60 | 78 | 26 | 0 | 0 | 1.62 |
| dev | C | 12.82 / 58 | 0.026 | 65.12 | 78 | 26 | 1.00 | 0 | 1.62 |
| dev | D | 0 / 54 | 0.076 | 73.94 | 74 | 27 | 1.00 | 4 | 1.62 |
| heldout | B | 15.00 / 58 | 0.037 | 62.84 | 78 | 26 | 0 | 0 | 2.40 |
| heldout | C | 15.34 / 58 | 0.023 | 62.36 | 78 | 26 | 5.96 | 0 | 2.40 |
| heldout | D | 0 / 54 | 0.495 | 73.70 | 74 | 27 | 6.74 | 4 | 2.40 |
| gauge | B | 35.22 / 58 | 0.006 | 42.62 | 78 | 26 | 0 | 0 | 2.40 |
| gauge | C | 36.64 / 58 | 0.000 | 41.06 | 78 | 26 | 5.96 | 0 | 2.40 |
| gauge | D | 21.20 / 54 | 0.495 | 52.50 | 74 | 27 | 6.74 | 4 | 2.40 |

paired 차이(C 또는 D - B)와 근사 95% t 구간(50쌍, 자유도 49, 임계값 2.0096 근사). 이 구간은 합성 난수에 대한 기술적 비교이며 실제 팹 모집단을 추론하지 않는다. 여러 지표에 대한 동시 구간도 아니다.

| 조건 | 팔 | OOS 수 차이 [구간], lots | overshoot 차이 [구간], nm | good lots 차이 [구간] |
|---|---|---|---|---|
| dev | C | +1.48 [1.17,1.79] | -0.001 [-0.002,-0.000] | -1.48 [-1.79,-1.17] |
| dev | D | -11.34 [-11.636,-11.044] | +0.049 [0.034,0.063] | +7.34 [7.044,7.636] |
| heldout | C | +0.34 [-0.522,1.202] | -0.014 [-0.024,-0.005] | -0.48 [-1.346,0.386] |
| heldout | D | -15.00 [-15.557,-14.443] | +0.458 [0.426,0.490] | +10.86 [10.292,11.428] |
| gauge | C | +1.42 [0.221,2.619] | -0.006 [-0.013,0.001] | -1.56 [-2.748,-0.372] |
| gauge | D | -14.02 [-15.025,-13.015] | +0.489 [0.462,0.516] | +9.88 [8.886,10.874] |

[자체 계산 및 판정]

1. guard만 추가한 C는 개발에서 OOS가 증가했다. 오래된 결과가 섞여 발생하는 위험을 피하는 운영상 장점이 있어도 보정 성능 우위가 자동으로 따라오지 않는 사례이다.
2. D는 홀드아웃에서 OOS 0/2,700 생산 로트(50×54)이며 B의 750/2,900에 비해 줄었다. 그러나 전체 생산은 시드당 78→74, 반대 방향 과도응답 평균은 0.037→0.495 nm가 됐다. good lots는 평균 10.86개 늘었다. 규격을 넘지 않는 overshoot라도 승인된 허용 마진을 만족하는지 별도 판정해야 한다.
3. gauge 조건에서 D도 1,060/2,700=39.26%의 정비 후 생산 로트가 실제 OOS였다. 정비 시점에 독립 기준 계측을 썼다고 해서 나중에 발생한 계측기 편향에 면역이 되는 것은 아니다. 추가적인 교정 상태 검문과 기준시편 검사가 필요하다.
4. D의 효과는 생산하지 않은 초기 외란 로트, 재자격에 따른 보정 초기화, 추가 검사 모두의 결합이다. 이 셋을 분리한 factorial 비교는 수행하지 않았다. 현재 결과는 D의 비용효과 또는 실제 안정성의 확증이 아니다.
5. 실험 설계와 수치·홀드아웃 조건은 본 조사자가 선택하였다. 홀드아웃은 개발과 다른 gain, step 방향, 지연 설정 및 seed를 갖지만 독립 연구자가 은닉한 실제 공정 시험은 아니다. 현재 코드는 큐가 한 개이며 계측기의 정비 자체 비용 및 최종 재작업/납기 비용을 모형화하지 않는다.

### 6.5 실제 팹/TAKT에서의 반증 조건

[제안] 다음 판정 계약은 실제 실험 전에 동결해야 한다. 숫자 마진은 고객 제품 규격과 기준 불확도, 비용을 바탕으로 승인받아야 하며 **not found**이다. 평가 순서:

- **기준:** 현재 적용된 승인 정책의 controller/recipe/sampling/maintenance 버전을 고정한다. 실제 현행 코드의 값은 이번에 확인하지 않았다. B는 회귀 시험용 합성 기준이다.
- **시험:** 같은 공정 상태 snapshot, 같은 외생 이벤트, 같은 참조 계측 계획. 실제 팹에서는 안전한 시험 웨이퍼 및 승인된 DOE로 제한한다. 실험 대상을 직접 측정하고 제어기가 보는 검사 표본과 독립 판정 표본을 분리한다.
- **홀드아웃:** 미학습 장비/제품군/정비 epoch, 장시간 지연, 감도 불일치, 계측 편향 및 계획 변경. 개발 조건에서만 기준을 선택하고 홀드아웃 후 변경 시 새 시험을 등록한다.
- **기각:** 고정/가변 지연 안정 검문 실패, 미래 정보 사용, 입력의 실제 적용을 잘못 연결, 불확실한 기준 측정만으로 개선 주장, OOS 악화 또는 기준보다 큰 overshoot가 허용 마진 초과, 재자격 실패에도 생산 재개, 계측기 이상을 정상 공정 변화로 보정해 품질 악화, 정비/검사 비용을 포함한 good lots 또는 경제성 조건 실패 중 하나라도 발생하면 승격하지 않는다.
- **유효성 제한:** 실험에서 모델 파라미터를 추정한 동일 기준 측정을 다시 검증 정답으로 사용하지 않는다. 실제 제품의 평가 측정이 누락되면 별도 분모와 누락 사유를 보고한다.

최종 후보는 위 D의 조건부 채택이 아니라 자격시험 실패 처리와 계측 이상 검문을 추가하여 재시험할 운영 설계이다. 방호·자격시험의 실무 근거: https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf ; https://www.iso.org/standard/10012 ; 안정성 이론은 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt.md 참조.

## 7. 실무와 학계 사이의 차이 및 남은 결정

| 일반적인 연구 모델의 초점 | 이번 조사에서 확인한 현장 관점 | 구현상 결정 |
|---|---|---|
| 고정 gain, 동일 run 간격 | 실제 APC가 recipe context와 계측/장비 이력을 주고받는 구조 | 레시피 정의/실행 instance 분리; 모델 버전과 실제 실행값 고정 |
| 지연을 d라는 정수 하나로 표현 | 로트/웨이퍼 선정, 사건, 챔버 커버리지 및 계측 경로 | 검사 큐를 자원으로 구현하고 wall clock 및 thread run 지연 병행 |
| 외란을 하나의 offset으로 취급 | 장비 정비, 계측기 교정, 레시피 승인, 시험용 wafer 및 생산 재개가 구별됨 | 공정 epoch 및 gauge epoch 독립; 참조 측정과 결과 공개 별도 |
| 전체 관측값 RMSE 최소화 | 제품 판정 신뢰성과 측정 적격성, throughput 및 생산성 필요 | OOS/overshoot/불확실 수/좋은 로트 처리량을 함께 기록 |
| 알고리즘 비교 | 벤더의 자동화·버전·적용 사례에는 알고리즘과 공정 계수가 대부분 공개되지 않음 | 기능 실재와 성능 보증 구분; 자체 calibration/검증을 필수화 |

출처: SEMI E133 https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; AMD https://doi.org/10.1109/TSM.2007.907613 ; Onto RMS https://ontoinnovation.com/software_for/advanced-substrate-panel-manufacturing/ ; ISO 10012 https://www.iso.org/standard/10012 ; SEMI E10/E79 https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics . 왼쪽/오른쪽 대비의 판단은 본 보고서의 종합이며 모든 연구자와 모든 팹을 대표하는 통계가 아니다.

특히 연구에서 쓰이는 지연 보상 추세 필터나 확률 지연 모델의 적합성을 상용 시스템에서 실제 어떤 기준으로 승인하는지, 고객별 EWMA 가중치 및 drift 모델, 평균·최대 지연, 양산 OOS·overshoot 원장, 정비 자격시험 표준 소요시간은 **not found**. 제품 문서만으로 안정성 증명과 검증을 생략하지 않는다.

### 7.1 조사 및 검증 한계

- 기존 일반 보고서를 읽고 그 출처 목록과 이론·합성 실험을 확인했다. 새롭게 SEMI E133/E148/E164, ISO 10012/22514-7/7870-6/5725-2, ILAC/JCGM, AMD 동적 검사, IBM 특허, ASML 및 Onto/Applied/Critical Manufacturing 자료를 중점 사용했다.
- E133, ASML, Applied Materials, IBM 특허, ISO 10012 및 NIST 프로젝트/출판물 페이지는 직접 열람했다. Onto와 AMD 저자 사본의 재열기는 403/cache miss 등으로 실패하여 검색에서 확인된 공식 문서 및 원 논문 부분 본문으로 범위를 제한했다. Critical Manufacturing PDF는 텍스트를 열어 p.7/10/12/14를 확인했으나 페이지 이미지 요청은 실패했다. NIST SRM의 명목 두께/개수는 원문 검색 발췌 범위로만 기록했다. ALD 데이터 DOI 재열기는 실패했다.
- 유료 표준 전문, 벤더 고객 문서·설치 로그, 원시 데이터 ZIP은 확보하지 않았다. 따라서 공식 표준의 개별 규범 조항 준수 판정, 실제 양산 coefficients 재식별, 자료의 전체 재사용 조건 확인 및 실제 R2R 안정성 검증 완료는 모두 주장하지 않는다.
- 별도 합성 Python을 실행해 6절 표의 숫자를 계산했다. 합성 규격, 시간 슬롯, 모델 감도, 지연, 자원 구성과 가중치는 조사자의 결정이다. 다른 데이터/장비에서 동일 개선율을 보장하지 않는다.
- 참고 자료의 저자·연도·발행처는 공개 확인된 경우를 적었으며 기업 문서에 없는 발행 연도는 not found로 처리했다.

## 8. 이 관점이 우리 경우에 바꾸는 것 — 최종 권고와 근거 매핑

| ID | TAKT/AMS에서 바꿀 사항 | 권고 판정 | 근거 URL |
|---|---|---|---|
| T109-P01 | APC의 계산, RMS 승인/다운로드, 실제 적용 레시피를 별개 사건으로 연결 | 우선 구현 | https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; https://ontoinnovation.com/software_for/advanced-substrate-panel-manufacturing/ |
| T109-P02 | job/wafer/chamber와 원래 실행·취득·공개 시각, clock/measurement revision을 보존 | 우선 구현 | https://www.semi.org/en/products-services/standards/information_and_control ; https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object ; https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata |
| T109-P03 | 고정 검사율 대신 시간/카운터/챔버 및 정비 사건의 샘플링 규칙, 측정 큐/지연 분포 구축 | 우선 구현, 수치 자체는 현장 보정 | https://doi.org/10.1109/TSM.2007.907613 ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf |
| T109-P04 | EWMA 관리도와 레시피 EWMA를 분리하고 drift/지연 후보는 기존 이론 검문과 실측 검증을 통과시키기 | 우선 구현/후보 검증 | https://www.iso.org/standard/83852.html ; https://doi.org/10.1109/TSM.2005.863211 ; https://patents.google.com/patent/US20140031968A1 |
| T109-P05 | 계측기와 공정의 epoch 분리, 교차 기준 측정/R&R/불확도 및 제품 판정 규칙 구축 | 우선 구현 | https://www.iso.org/standard/10012 ; https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/90054.html ; https://doi.org/10.59161/JCGM106-2012 |
| T109-P06 | send-ahead, 정비 후 재자격, 불합격 시 hold 및 시험 소요시간을 모델링 | 운영 후보, 양산 개선율 미확정 | https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf ; https://doi.org/10.1109/TSM.2007.907613 |
| T109-P07 | 통합/가상/후식각 계측은 서로 다른 관측·자원으로 모델링, 물리 reference와 혼동 금지 | 검증 후 적용 | https://www.asml.com/en/products/metrology-and-inspection-systems/yieldstar-375f ; https://www.asml.com/en/products/metrology-and-inspection-systems/yieldstar-1385 ; https://patents.google.com/patent/US20140031968A1 |
| T109-P08 | NIST의 박막 기준 및 다중 측정법 데이터 확보, 실제 lot correction ledger는 내부 승인 수집 | 부분 증거 확보, 전체 공개 ledger not found | https://doi.org/10.6028/NBS.SP.260-109 ; https://www.nist.gov/metis/products ; https://www.nist.gov/programs-projects/nanometer-scale-planar-reference-materials |
| T109-P09 | 정비·교정·재자격의 자원시간, good lots/고정시간, OOS·overshoot를 paired 실험에서 함께 판정 | 우선 구현, D 자동 승격 보류 | https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://doi.org/10.59161/JCGM106-2012 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt-practice.md |
