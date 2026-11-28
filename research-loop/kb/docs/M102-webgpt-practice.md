---
id: M102-webgpt-practice
question_id: M102
domain: manufacturing-processes
source: webgpt-practice
title: 최종 조립의 체결 작업량과 재작업
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_FINAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M102 보완 연구 보고서 — 최종 조립 불완전 체결 재작업 시간: 현장 실무 · 표준 · 벤더

조사 기준일: 2026-11-29. 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M102/webgpt.md, 읽은 blob SHA 32bfe043c417a80a540e148aa7a5084b72320cf2b)를 GitHub 플러그인으로 확인하였다. 기존 자료의 일반 확률모형, 토크-축력 식, PyScrew 수치, 재작업 30초/90초 불일치 및 일반적인 시뮬레이션 V&V 논의를 반복하는 대신, 현장 제어기의 실제 설정·데이터 구조, 위험별 승인 절차, 능력 조사, 산업 사례, 별도의 공개 로봇 체결 자료를 중심으로 조사하였다. Deep Research는 사용하지 않았다.

## 0. 결론: 확률 하나가 아니라 체결 제어기의 완료 계약을 모사하라

권고 모델은 **위치별 합격 상태 + 제어기 배치 카운터 + 승인된 재작업 경로 + 원인별 자원시간**을 갖는 이산시간 사건 모델이다. 기존 보고서의 준마르코프/조건부 성공 모형은 유지하되, 실제 공구와 PLC의 신호 의미를 명시하는 실행 어댑터를 추가한다.

현장에서 결정적인 반례는 제어기가 NOK를 배치 카운터에 넣도록 설정할 수도 있다는 것이다. 또한 풀림 후 카운터가 감소하는지, 실패 누적 시 잠기는지, 작업 중단 시 어떤 완료 상태가 나오는지 설정에 따라 달라진다. 제품의 모든 필수 위치가 실제로 적합한지, 공구 프로그램이 끝났는지, 제어기가 전송한 결과가 모두 저장됐는지는 별개이다. 근거: Atlas Copco, Power Focus 8 (3.9) User Manual, Batch Sequence Settings 및 Virtual Station 설정, https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all ; Desoutter, CVI3 Tightening Controllers Configuration Manual, 6159924940_EN, issue 02, 2020-07, pp. 61–62, https://files.desouttertools.com/documentation-files/6159924940_EN.pdf .

| 증거 수준 | 이번 시각에서 추가로 얻은 결과 |
|---|---|
| 확립: 표준·가이드의 공개 적용 범위 | VDI/VDE 2645-2, -3의 기계 능력과 생산조건 공정 능력 구분; 위험 분류에 따른 2862-1, -2; 수공구 교정 ISO 6789-2. https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-2-capability-test-for-fastening-technology-machine-capability-test-mct ; https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-3-capability-test-for-bolting-technology-machines-process-capability-test-pfu ; https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-2862-blatt-1-minimum-requirements-for-application-of-fastening-systems-and-tools-applications-in-the-vehicle-and-parts-industry ; https://www.iso.org/standard/62550.html |
| 현장 구현 근거 | Atlas Copco와 Desoutter의 배치·파형·잠금·중단 이벤트 및 Open Protocol 전송 규약. https://files.desouttertools.com/documentation-files/6159924940_EN.pdf ; https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile |
| 산업 실무 사례 | 데이터에 의한 NOK 추세 대응, 위치/순서 오류 방지, 체결 자동화 및 별도 확인작업의 변화. 벤더 홍보 수치의 일반화는 금지. https://www.atlascopco.com/content/dam/atlas-copco/industrial-technique/general/documents/case-studies/EN_Brochure-Customer-success-story-CNH-Industrial.pdf ; https://powertools.ingersollrand.com/en/knowledge-base/case-studies/motorcycle-manufacturer-increased-productivity-with-smart-tools/ |
| 추가 공개 관측자료 | 항공용 collar 체결 로봇 시험의 개별 파형, 시험시간과 수동 완료 상태. https://data.mendeley.com/datasets/26674p3hvg/1 ; https://doi.org/10.1016/j.dib.2023.109674 |
| 양산 완제품 ID별 모든 체결 파형 + 스테이션 출구 + 승인 재작업 시작/종료 + 교정 불확도의 동시 공개 | not found |
| 보편적인 최초 실패율, 재작업별 초/회, 재체결 성공확률, 전력·공압→성공확률의 독립 전달계수 | not found |
| 실제 TAKT 제품에서의 보류 종단 간 검증 결과 | not found. 검증 계약은 아래에 제안한다. |

이 보고서에서 '확립'은 표준의 확인된 범위 또는 수학적 정의, '관행'은 구체적인 공구·공장 사례에서 확인된 구현 방식, '조건부/미확정'은 독립적인 현장 검증 없이 전용할 수 없는 주장이다. 관행이라는 말은 업계 보급률을 뜻하지 않는다. 모델식과 테스트 수치는 별도 표시한 설계/합성 예시이며 표준이 규정한 불량률은 아니다.

### 0.1 조사 방법, 가정 및 접근 한계

검색: tightening controller batch NOK increment, decrement on loosening, max retries, repair codes, Open Protocol MID 0900/1201, VDI VDE 2645 MFU PFU, ISO 6789 uncertainty, SAE torque tension, assembly error proofing case study, industrial screw rework cycle time, public torque traces station completion 등의 검색어로 제조사 매뉴얼, 표준 발행기관, 공장 사례와 데이터 저장소를 찾았다. 공식 HTML 매뉴얼 및 PDF 텍스트, 공식 표준 초록, 논문과 데이터 설명을 열어 확인했다. 일부 PDF 스크린샷은 캐시 오류로 확인하지 못했다(항공 collar 논문, MT Focus 6000 문서, Atlas Copco 2019 백서, FORVIA 사례); Desoutter 매뉴얼 p.4 및 CNH 사례 p.2는 이미지도 확인했다. SAE 일부 페이지 및 ASSEMBLY 기사 본문은 접속 제한으로 검색 색인의 원문 초록/발췌를 사용했다. 표준의 유료 본문 전체, 원시 ZIP/CSV의 개별 행, 공장 PLC/MES 원본, 교정성적서 및 실제 보류 결과는 확인하지 못했다. not found는 검색 범위 내 미확인이지 존재하지 않음의 증명이 아니다.

가정: 체결 대상은 나사·볼트·너트의 기계적 체결이며 접착, 리벳, 용접은 제외한다. 제품군별 BOM, 필수 위치 ID, 프로그램 버전, 공구 및 자원을 추적할 수 있다고 가정한다. 현장 승인 레시피와 실제 공장 데이터는 제공되지 않았다. 이 모델은 생산시간/품질위험의 시뮬레이션이지 실제 안전 중요 부품의 출하 승인 장치가 아니다. 공장 모델의 시간 간격은 알려지지 않았으므로 초 단위 사건을 틱 내부에 보존하는 방식을 택한다.

## 1. (a) 현장 공정 경계와 측정: 공구·PLC·MES·품질의 네 장부

### 1.1 입출력과 완료의 의미

Desoutter CVI3의 프로그램(Pset)은 단계들의 조합이며, 조립 프로그램(AP)은 이를 정해진 횟수 또는 제한 없이 수행할 수 있다. Atlas Copco Power Focus 역시 정해진 순서 또는 자유 순서로 배치를 구성한다. 출처: Desoutter (2020), Configuration Manual p.4, https://files.desouttertools.com/documentation-files/6159924940_EN.pdf ; Atlas Copco, Power Focus 8 (3.9) User Manual, https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all .

이 구조를 TAKT에 옮길 때 정상 프로그램 종료만을 시뮬레이션 공정 경계로 설정하지 않는다. 다음은 제안하는 경계다.

- 입력: 작업물 ID, 변형 및 BOM 개정, 조인트 위치 목록, 지정된 체결 순서/단계, 설정 토크·각도·회전속도, 허용범위, 공급전력/공압, 공구 및 작업자 가용성, 승인된 오류별 처리 정책.
- 정상 경로: 작업물 인수 → 식별/고정 → 공구 준비 → 위치별 체결 → 결과 확인 → 스테이션 완료 및 합격 출구.
- 이상 경로: 미체결·NOK·중단·오위치·반복 체결 의심 → 잠금 또는 이동 → 진단/재작업 승인 → 풀림·교체·재체결·재검사 → 합격, 격리, 폐기 중 하나. 이 경로는 현장 정책을 입력으로 받으며 자동 재체결을 강제하지 않는다.
- 출력: 제품별 현재 합격 위치, 최초 실패 위치 및 종류, 재작업 상태, 제품 처분, 품질판정과 스테이션 완료 시각, 작업자 및 공구의 점유시간과 유틸리티 소비량.

근거가 되는 구현 예: Atlas Copco, *Error-Proofing the Production Process* (2019), pp.7–10, https://www.atlascopco.com.cn/content/dam/atlas-copco/industrial-technique/products/error-proofing/documents/Errorproofing_Whitepaper%20EN%20Web.pdf ; Desoutter 매뉴얼 p.61–62, https://files.desouttertools.com/documentation-files/6159924940_EN.pdf . 위 경로는 매뉴얼을 기반으로 한 연구용 상태 설계이며 특정 고객의 실제 작업표준은 not found.

### 1.2 필요한 로그 및 시계

| 장부 | 기본 키와 기록 | 단위/의미 | 출처·성격 |
|---|---|---|---|
| BOM/작업 지시 | unit_id, joint_id, variant, expected_joint, order, program_rev | n_i = 필수 위치 수 [개/제품]; 시도 횟수와 다름 | 자체 스키마 제안; 배치와 프로그램 참조 https://files.desouttertools.com/documentation-files/6159924940_EN.pdf |
| 공구 결과 | controller_id, tool_id, result_id, program, batch, part identifier, result timestamp, status, torque, angle, reason | 토크 [N·m], 각 [° 또는 rad], 시각 [s]; 풀림 및 실패도 보존 | CVI3 pp.27–28, https://files.desouttertools.com/documentation-files/6159924940_EN.pdf |
| 공구 추적곡선 | result_id, type, sample_index, sampling interval, conversion factor, raw sample, step | 샘플 [정수], 간격 [s], 환산 토크 [N·m], 각도 [°] | MT Focus 6000 Open Protocol supplement p.18, https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile |
| PLC/스테이션 | unit_id, station_id, visit_id, task_start, batch_finished, AP_finished, AP_OK/NOK/aborted, tool lock/unlock, exit | 이벤트 [s], Boolean 또는 상태; 완료와 합격 분리 | CVI3 pp.61–62, https://files.desouttertools.com/documentation-files/6159924940_EN.pdf |
| 품질/수리 | unit_id, joint_id, rework_id, reason, authorization, action, repair_start, repair_end, check_end, disposition, independent measurement | 초 [s], 교체수 [개], 검사값/한계/불확도 [해당 단위] | 위험별 정책을 구현하는 자체 스키마 제안; https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-2862-blatt-1-minimum-requirements-zum-einsatz-von-schraubsystemen-und-werkzeugen-anwendungen-in-der-fahrzeugindustrie-und-deren-anbauteileindustrien |
| 유틸리티 | resource_id, timestamp, electric power or voltage/current, air pressure/flow, state, battery SOC, alarm | W, V, A, Pa, m³/s, %, s | 자체 계측 제안; MT Focus 전원 관련 alarm 예시는 pp.12–15, https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile |

위 표는 논리 스키마이고 실제 제조사 필드명과 동일하다고 가정하지 않는다. 특히 제어기의 결과 일련번호는 장비별로 충돌할 수 있으므로 controller_id와 세션/재부팅 epoch를 함께 기록한다. 공구와 PLC, MES의 시각 오프셋을 검증하고, 조인트 위치를 확인할 수 없는 레코드는 UNKNOWN으로 분리한다. 바코드나 외부 식별자의 수신 성공 자체도 별도 이벤트로 기록한다. 이는 수집 계측 계약 제안이며 공장 실측 스키마는 not found.

### 1.3 공구 파형: 전송 포맷 자체가 현장 근거다

Atlas Copco Industrial Technique AB, *Open Protocol MT Focus 6000*, Printed Matter 9839 0732 01, 2026-04-22, pp.11,18–19. https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile .

이 문서에서 MID 0900은 토크와 각도별로 분리된 파형, MID 0901은 파형 관련 파라미터, MID 1201/1202는 운전 결과의 전체/객체 데이터를 다룬다. 샘플은 little-endian signed 16-bit이며 환산 계수 PID 및 시간 간격 필드가 따로 있다. 컨트롤러에 저장된 결과/그래프만 전송되도록 설정의 영향을 받는다. 따라서 전송 건수와 실제 모든 작업 시도 횟수가 동일하다고 전제할 수 없다.

실장 권고: 프로토콜 개정별 decoder를 두고 아래 구조로 복원한다. c_T 및 c_θ는 문서의 환산 규칙과 메타데이터를 적용한 계수이다(단순히 상수 1을 두지 않는다).

$$
t_k=t_0+k\delta t,\qquad T_k=c_T z_{T,k}/1000,\qquad \theta_k=c_\theta z_{\theta,k}.
$$

여기서 z는 원시 부호 정수, δt는 샘플 간격 [s], T_k [N·m]는 mN·m 값을 환산한 값, θ_k [°]이다. 이 식은 해당 모델의 스케일을 구현하기 위한 표기이며 실제 PID 값과 배율 적용 방향은 매뉴얼/시험벡터로 확인한다. 각도와 토크 스트림의 시작점/간격이 같다고 추정하지 않고 각각 복원한다. 같은 시도 두 파형의 join, 재전송 중복 제거, 샘플 누락과 센서 포화 검출을 테스트한다. 자료 근거: 위 제조사 문서 pp.11,18. 다른 벤더나 firmware에 동일한 binary 포맷을 일반화하지 않는다.

Desoutter CVI3에는 결과 이력의 최근 100개 조회 및 CSV 저장 기능이 문서화되어 있다(매뉴얼 pp.27–28). 이 100은 해당 화면의 조회 범위이지 공장 장기 저장 한도나 데이터 표본수 기준이 아니다. 출처: https://files.desouttertools.com/documentation-files/6159924940_EN.pdf . 결과별 파형 저장률, NOK 누락률과 장기 보존기간의 보편 실측은 not found.

다음 수집 감사 지표는 시뮬레이터용 정의이다.

$$
c_{result}=N_{unique\ results}/N_{triggered\ attempts},\qquad
c_{trace}=N_{attempts\ with\ required\ traces}/N_{triggered\ attempts}.
$$

두 값은 무차원, 0–1을 목표로 정의한다. 분모는 PLC 트리거, 시도 종료 또는 독립 계수 중 신뢰할 수 있는 방법으로 얻는다. 중단된 시도, 누락·중복 원인을 조사하고 분모가 0이면 NA. 실제 c 값은 not found. 근거: 저장 조건에 의존하는 Open Protocol 송신 명세와 CVI3 결과 이력(위 두 URL).

### 1.4 시간 측정: 능동시간과 경과시간을 분리

제품 i의 station arrival a_i, first work start b_i, station exit e_i는 PLC/MES에서 동기화하여 측정한다. 재작업 활동 집합 A_i의 활동 구간 시작/종료 s_h,f_h, 작업자/공구 r(h)를 함께 기록한다. 제안 지표:

$$
C_i=e_i-a_i,\quad W_{initial,i}=b_i-a_i,\quad
R_{ir}=\sum_{h\in A_i:r(h)=r}(f_h-s_h).
$$

C_i [s/제품]는 체류시간, W_initial [s/제품]은 최초 자원 대기, R_ir [자원·s/제품]은 자원별 능동 재작업 시간이다. 동일 자원에 중복 구간이 있으면 합집합 시간으로 정정한다. 여러 자원이 동시에 일하면 사람 초·공구 초는 합산할 수 있지만 제품 체류시간은 중첩을 제거해야 한다. 정상 공구 시도시간, 진단·해체·교체·재체결·재검사, 수리 대기, 재방문 이동을 구분한다. 처리 실패를 이유로 최초 작업시간을 다시 재작업에 계상하지 않는다. 산식은 관측 계약이며 작업 구분의 근거는 CVI3 운전/완료 신호, https://files.desouttertools.com/documentation-files/6159924940_EN.pdf ; 순서 및 재확인 작업이 생산 시간을 바꾸는 실무 예: https://powertools.ingersollrand.com/en/knowledge-base/case-studies/motorcycle-manufacturer-increased-productivity-with-smart-tools/ .

## 2. (b) 적용 표준·가이드: 허용 규격과 실패 분기를 별도로 정한다

| 발행기관, 연도·문서 | 무엇을 정하는가 | TAKT에서의 적용과 한계 | 원문 URL |
|---|---|---|---|
| VDI/VDE 2862 Blatt 1, 2026-09 | 도로주행 차량 및 부품에서 토크/각도 지정 체결의 위험평가에 따른 공구·시스템 선택 | 위험군과 적용판을 레시피 속성으로 둔다. 상세 등급별 최소 기능 및 허용 재체결 횟수는 유료 본문 미열람으로 not found | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-2862-blatt-1-minimum-requirements-for-application-of-fastening-systems-and-tools-applications-in-the-vehicle-and-parts-industry |
| VDI/VDE 2862 Blatt 2, 2015-02 | 플랜트·기계·장치 및 압력경계 플랜지의 조인트 등급과 공구·검출 최소 조건 | 자동차 외 생산품에 별도 적용 검토. 2029-04 발간 예정 프로젝트는 현행판으로 취급하지 않음 | https://www.vdi.de/en/home/vdi-standards/details/vdivde-2862-blatt-2-minimum-requirements-for-application-of-fastening-systems-and-tools-applications-in-plant-construction-mechanical-engineering-equipment-manufacturing-and-for-flange-connections-in-components-under-pressure-boundary-1 ; https://www.vdi.de/en/home/vdi-standards/details/vdivde-2862-blatt-2-minimum-requirements-for-application-of-fastening-systems-and-tools-applications-in-plant-construction-mechanical-engineering-equipment-manufacturing-and-for-flange-connections-in-components-under-pressure-boundary |
| VDI/VDE 2645 Blatt 2, 2014-09 | 제어 목표량이 있는 체결 기계의 단기 기계 능력(MFU/MCT) | 공구 편차를 공정 전체 불량률과 구별. 2025-07 초안은 확인했으나 발행 규격으로 간주하지 않음 | https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-2-capability-test-for-fastening-technology-machine-capability-test-mct ; https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-2-capability-test-for-fastening-technology-machine-capability-test-mct-1 |
| VDI/VDE 2645 Blatt 3, 2019-02 | 축력 있는 체결의 생산조건 공정 능력(PFU/PCT), 기계 외 사람·재료·방법·환경 영향 | 현장 레시피별 분포/공정 능력을 수집. 규격 자체에서 재작업 초나 성공확률이 주어진다는 근거는 not found | https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-3-capability-test-for-bolting-technology-machines-process-capability-test-pfu |
| ISO 6789-2:2017, ISO/TC 29/SC 10 | 수동 토크 공구의 교정 및 불확도 산정, 정적/준정적 조건 | 독립 검사 또는 수공구용. 동력공구의 동적 체결 정확도와 혼용 금지 | https://www.iso.org/standard/62550.html |
| SAE International Fasteners Committee J174_201908, 2019, stabilized | 비 prevailing-torque형 강제 나사 체결품, inch series 공칭 1/4–1 in의 토크-장력 검사; 실제 조인트 조건은 실부품 시험 필요 | 시험범위 안에서도 대상품 계수는 측정. metric J174M_201701은 취소 상태(6–24 mm의 역사적 범위)로 현행 요구사항이라고 인용하지 않음 | https://doi.org/10.4271/J174_201908 ; https://saemobilus.sae.org/standards/j174m_201701-torque-tension-test-procedure-steel-threaded-fasteners-metric-series |
| IATF, OEM Customer Specific Requirements 포털 | 고객별 적용 QMS 요구사항의 배포 | OEM별 버전과 제품 프로그램을 기록한다. Ford 등의 갱신도 별도 공지됨. 공개 포털만으로 특정 고객의 체결 수리 시간 및 승인 정책을 추정하지 않음 | https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/ ; https://www.iatfglobaloversight.org/news/11-november-2026-ford-iatf-and-ppap-csrs-have-been-updated/ |

기존 일반 조사에 이미 포함된 ISO 5393, ISO 16047, ISO 22400 및 OPC UA Joining Systems는 여기서 다시 설명하지 않는다. 다만 모델 검증에 필요한 공구 시험과 축력 시험, 결과 의미 연결의 기본 근거로 유지한다. https://www.iso.org/standard/63133.html ; https://www.iso.org/standard/27788.html ; https://www.iso.org/standard/71283.html ; https://reference.opcfoundation.org/specs/OPC-40450-1/11.1 .

IEC·SEMI·ASTM·VDA 문헌 중 이 모델에 그대로 입력할 수 있는 **불완전 체결 재작업 시간과 조건부 재시도 확률의 공인 범위**는 not found. 이는 해당 기관에 관련 규격이 전혀 없다는 결론이 아니다. 실제 작업표준서와 승인된 수리절차가 우선이다.

### 2.1 공구 능력 수치와 공정 능력 수치를 확률로 바꾸는 조건

NIST/SEMATECH, *e-Handbook of Statistical Methods*, §6.1.6, https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm 에 따른 통상적인 양측 규격 능력 지표:

$$
C_p=(U-L)/(6\sigma),\qquad
C_{pk}=\min((U-\mu)/(3\sigma),(\mu-L)/(3\sigma)).
$$

U,L은 규격 상·하한, μ는 안정 공정의 평균, σ는 표준편차(토크라면 모두 N·m), C_p와 C_pk는 무차원이다. 표본에서는 μ,σ 대신 표본 평균 및 적합한 표준편차 추정량을 사용한다. 여기서는 NIST의 통상 지표를 설명하는 것이며, VDI의 유료 문서 세부 계산 규칙을 재현한다고 주장하지 않는다.

측정 토크 X가 안정적인 단일 정규분포이고 누락 없이 수집되며, 오직 토크 한 변수의 한계만으로 합부를 판정한다면 수학적 유도로

$$
p_T=\Phi((U-\mu)/\sigma)-\Phi((L-\mu)/\sigma),\qquad q_T=1-p_T.
$$

Φ는 표준정규 누적분포함수, p_T는 해당 토크 창 내부 확률이다. 중심이 정확히 가운데이면 q_T=2[1−Φ(3C_p)]. NIST의 중심 정규 예에서는 C_p=1.00, 1.33, 1.66, 2.00에 대응하는 대략적인 규격외 비율이 각각 0.27%, 64 ppm, 0.6 ppm, 2 ppb이다. ppm은 측정 모집단 백만 건당, ppb는 십억 건당. 위 URL의 예시이며 실제 조립 불량률이나 표준 의무 C_pk 값이 아니다. 독립 표본 약 50개라는 NIST의 일반적인 추정 가이드도 희귀 실패 입증 표본수와 동일하지 않다.

현장 모형에서 필요한 것은 조인트가 시도됐는가(A), 올바른 위치/부품인가(J), 공구가 통과했는가(D), 독립 적합 검사를 통과했는가(Y)의 결합이다. 예를 들어

$$
\Pr(Y=1)=\Pr(A=1)\Pr(J=1\mid A=1)\Pr(Y=1\mid A=1,J=1)
$$

은 해당 사건들 모두가 성공에 필수인 경우의 연쇄법칙이다. 위치별 독립성이나 정규성을 요구하지 않는다. 누락, 잘못된 위치, 공구 트레이스 미저장, 오체결 후 높은 최종 토크는 C_pk가 높아도 이 항들을 나쁘게 만들 수 있다. 근거가 되는 실무상의 구별: 위험별 체결 분류 및 2019 백서의 angle monitoring, re-hit, reject management(https://www.atlascopco.com.cn/content/dam/atlas-copco/industrial-technique/products/error-proofing/documents/Errorproofing_Whitepaper%20EN%20Web.pdf), VDI 공정능력 공개 범위(https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-3-capability-test-for-bolting-technology-machines-process-capability-test-pfu). 제품 수준 실제 전이확률은 not found.

### 2.2 현장형 지배식 1 — 카운터와 실제 위치 상태 분리

제품 i, 필수 위치 집합 J_i, n_i=|J_i| [개/제품]. 위치 상태 S_ij ∈ {UNTOUCHED, OK, NOK, UNKNOWN, LOOSENED, HOLD}, 체결시도 결과 D_a ∈ {OK,NOK,ABORT,UNKNOWN}. 제어기의 batch counter B와 실제 합격 위치 수 G_i는 다음처럼 별도 유지한다.

$$
G_i(t)=\sum_{j\in J_i}{\bf1}[S_{ij}(t)=OK],\qquad
B(t^+)=B(t^-)+I_{inc}(D_a,\gamma)-I_{dec}(a,\gamma).
$$

γ는 프로그램 개정, increment-on-NOK, loosening 카운터 정책, 최대 실패 횟수, sequence abort 시간, batch reset/skip, 위치 식별 방법을 포함한다. I_inc, I_dec는 해당 배치가 활성이고 승인된 이벤트일 때만 0/1을 반환하는 제어기 어댑터이다. 완료 배치의 리셋/재선택 및 skip은 별도 이벤트로 처리한다. 이 식은 제어기 규칙을 나타내는 자체 모델이며 매뉴얼 문구 그대로의 공식이 아니다. 근거: Atlas Copco Power Focus 8 (3.9), Batch Sequence Settings, https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all .

권고 출구 논리는

$$
Release_i={\bf1}[G_i=n_i]\,{\bf1}[H_i=0]\,{\bf1}[Q_i=\mathrm{approved}].
$$

H_i는 미해결 hold 수 [개], Q_i는 해당 제품군에서 요구한 검사/승인 상태이다. 공구 OK만 관측되면 G_i는 '공구상 합격 위치 수'라고 명명하고 물리적 적합성이 보증됐다고 표기하지 않는다. B=n_i는 단독 출구 조건이 아니다. Desoutter AP finished 및 AP OK/NOK/aborted를 독립 신호로 정의하는 매뉴얼 pp.61–62, https://files.desouttertools.com/documentation-files/6159924940_EN.pdf 에 근거한 설계.

### 2.3 현장형 지배식 2 — 최초 합격, 원인별 재작업과 제한 횟수

최초 정상 경로에서 각 위치를 최초 평가한 결과가 Z_ij ∈ {0,1}이고, 재작업이나 승인되지 않은 반복/override가 없었음을 A_i^0=1로 표현하면 제품 최초합격 지표는

$$
F_i^1=A_i^0\prod_{j\in J_i}Z_{ij},\quad FPY=\frac{\sum_{i\in I} F_i^1}{|I|}.
$$

I는 최초 평가가 종료된 제품 코호트이다. 미체결이 확인된 필수 위치는 Z=0, 확인 전 미완료는 코호트에 넣지 않고 따로 보고한다. FPY는 무차원, ×100하면 %. 같은 제품의 재작업 후 합격은 최종 합격률에만 반영한다. 이 분모는 기존 보고서와 일치시키는 연구용 정의이며, ISO/TR 22400-10:2018 https://www.iso.org/standard/71283.html 을 참조했다.

실패/미체결의 원인군 g는 누락, under-torque, over-torque, 각도 이상, 이미 체결된 위치 재타격, 부품/나사 손상 의심, 장비 중단, 식별불명 등을 포함하도록 현장 quality code와 매핑한다. 동일한 NOK를 동일한 수리행동으로 변환하지 않는다. 승인된 경로 집합에 대해 g에서 action a를 선택하는 정책 π(a|g,x), 다음 상태 h로 가는 전이확률 P(h|g,a,x), 평균 능동시간 d(g,a,x) [s/회]를 각각 계측한다. x는 사전에 관측된 제품/공구/레시피/공급/실패 이력이다.

재작업 상태 집합 G, 남은 승인 횟수 m에 대해 다음의 유한 재귀를 제안한다.

$$
V_m(g,x)=\sum_a \pi(a|g,x)
\left[d(g,a,x)+\sum_{h\in G}P(h|g,a,x)V_{m-1}(h,x')\right].
$$

V_m [s/재작업 진입], x'는 조치 후 갱신된 이력, V_0은 추가 반복 금지 후 격리/처분에 드는 명시적 시간(그 시간까지 범위에 포함할 경우), 성공 및 폐기 등 흡수 상태의 추가시간은 0으로 둔다. 정상 제품의 공통 준비시간 h_i [s/진입품]을 사용한다면 제품별로 한 번만 더한다. 경로별 대기시간은 자원 큐에서 생성한다. 안전 관련 또는 손상 의심 상태는 승인 정책이 없는 한 HOLD로 보낸다. 유한 재시도, 잠금 및 풀림 허용 조건에 대한 구현 근거: Desoutter CVI3 p.39의 I015/I017/I021 및 p.62, https://files.desouttertools.com/documentation-files/6159924940_EN.pdf ; Power Focus 8 가상 스테이션의 잠금/해제 조건, https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all . 수학적 재귀 자체는 연구 설계이다.

균질하고 동일한 재작업 성공확률 p_r, 고정 시간 d_r의 단순 반복 경로가 현장에서 승인되었을 때만, 최대 M회 시도에 대해

$$
E[A_R]=\sum_{k=1}^{M}(1-p_r)^{k-1}
=\frac{1-(1-p_r)^M}{p_r},\quad
\Pr(\text{복구})=1-(1-p_r)^M,\quad
E[R\mid entry]=h+d_r E[A_R].
$$

p_r=0이면 E[A_R]=M이다. A_R는 재작업 시도 횟수 [회/진입품], h [s/진입품], d_r [s/회]. 모든 실패가 같은 방법으로 계속 복구 시도된다는 제한적 모형이며 원인별 다른 처분, 공구 잠금, 교체, 시간 초과에서는 적용하지 않는다. 이 식은 위 유한 재귀의 특수한 수학적 결과이지 벤더 기본 파라미터가 아니다.

### 2.4 유틸리티 → 시간/품질: 설비 입력은 조건이지 직접 품질 보증이 아니다

기존 물리식 T≈KFd의 K는 현장 실부품 시험으로 식별한다. SAE J174의 공개 범위도 실제 체결 조합의 시험 필요성을 명시한다. https://doi.org/10.4271/J174_201908 . 전동 체결의 실제 측정 입력 전력 P_el [W], 압축공기 공급 유량 Q_air [m³/s, 기준 온도/압력 명시]로 각 활동의 유틸리티를 별도 적산한다(정의):

$$
E_i=\sum_{r,k}P_{el,r,k}\Delta t_k \ [J/제품],\qquad
V_i=\sum_{r,k}Q_{air,r,k}\Delta t_k\ [m^3/제품].
$$

해당 제품에 귀속된 자원 구간만 합산하고 idle/공유 부하 배분법을 사전 정의한다. 각도 제어 단계의 이상적 시간은 Δθ [°], v [rpm]에 대해 τ=|Δθ|/(6|v|) [s] (v≠0); 실제 가감속·탐색·정지·부품공급 시간을 직접 추정한다. 현장 전원 경고 코드와 프로그램/운전 결과 전송의 존재는 MT Focus 6000 매뉴얼(https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile)에서 확인되지만 전압 또는 압력에 따른 불합격률 함수는 not found. 따라서 운전 한계를 넘어선 공급 상태는 장비 모델의 interlock/abort 이벤트로 연결하고 확률은 승인된 조건별 시험에서 교정한다. 공구의 실제 기계적 일, 잔류토크, 축력과 전기 입력은 서로 다른 관측값이다.

## 3. (c) 현장에서 공개하는 수치와 실제 계수의 구분

### 3.1 벤더 설정과 표준 적용 범위: 수치가 있어도 통계계수가 아니다

| 수치 | 조건·분모 및 위치 | 모델에 넣을 수 있는 것 | 출처 |
|---|---|---|---|
| 최대 99 batches, batch당 최대 250 tightenings; size=0이면 무한 batch | Power Focus 8 (3.9) 매뉴얼, Batch Sequence Settings / Batch Configuration | 해당 제품의 설정 가능 범위. 물리적 조인트 개수나 허용 반복횟수 범위 아님 | https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all |
| 최대 99 batches, batch당 최대 99 tightenings; abort time 10–600 s, timer 기본 off | Power Focus 6000 User Manual의 해당 버전, Batch Sequence Settings | 제어기 버전별 정책. 기본 off라는 설정을 실제 공장 운용값으로 가정하지 않음 | https://picontent.atlascopco.com/cont/external/dir/f8/16261047819__html5_external/en-US/print-section.html?section=885073012316261222923 |
| sequence abort time 1–1600 s | ToolsTalk 2 (2.16), Batch Sequence 메뉴 설명 | 다른 버전·구성의 설정 범위; 앞 수치와 섞지 않음 | https://picontent.atlascopco.com/cont/external/short/html/ToolsTalk-2-Power-Focus-6000-2-16/en-US/print-section.html?section=885072705118203904139 |
| 최근 100개 결과 조회, 최대 10개의 identifier | CVI3 configuration manual pp.27–28, 2020 | 수집 및 식별 방식 설계용. 전수 원시 곡선 저장 보장 아님 | https://files.desouttertools.com/documentation-files/6159924940_EN.pdf |
| 1/4–1 in (6.35–25.4 mm 환산) | SAE J174_201908, 비 prevailing torque 강제 나사, inch series | 토크-축력 시험의 적용 범위. 이 범위에서의 보편 성공률 not found | https://doi.org/10.4271/J174_201908 |
| 60 N·m의 축별 토크 측정 범위 및 0.0075 N·m의 명목 해상도 | ATI Delta SI-660-60 교정 구성, 제조사 Calibration 표 | 아래 항공용 데이터 센서 타입의 명목 사양. 실제 시험 교정 불확도가 아님 | https://novanta.com/robotics-automation/product/delta-force-torque-sensor/ ; https://www.ati-ia.com/pt-BR/products/ft/ft_models.aspx?id=Delta |

특히 세 가지 배치 설정 범위는 서로 다른 제품·프로그램 버전의 문서 사례이며 보편 공정 조건이 아니다. 설정 화면의 타임아웃 값은 실제 작업시간 분포의 평균·상한을 검증한 값이 아니다. 제품 모델의 M, π, p_1, p_r, d_r는 각 현장의 승인 문서와 원시 데이터에서 취득한다.

### 3.2 생산 사례: 실무에서는 시간과 오류의 구조를 함께 바꾼다

| 사례/저자·발행처·연도 | 공개 관측/주장 | 모형 해석과 한계 |
|---|---|---|
| Ingersoll Rand, *Motorcycle Manufacturer Increased Productivity with Smart Tools*, 벤더 웹 사례, 연도 not found | 사이클 16→9 s, 공구 변경과 별도 토크 렌치 확인 제거; 생산성 약 67% 증가를 벤더가 별도로 주장. https://powertools.ingersollrand.com/en/knowledge-base/case-studies/motorcycle-manufacturer-increased-productivity-with-smart-tools/ | 정상 작업 및 확인 경로가 동시에 달라진 사례. 16/9−1≈77.8%라는 단순 역수 비교와 광고의 67%는 같지 않으며 실제 생산량/분모를 확인할 자료 not found. 개별 조인트의 수리시간·실패율·검증 오차 not found. |
| Atlas Copco USA, *Smart automation, big results*, 벤더 사례, 연도 not found | 자동화 후 30 s 사이클 요구 충족, 연간 예상 절감 $210,000. https://www.atlascopco.com/en-us/itba/expert-hub/case-studies/smart-automation | 30 s는 제품/응용 사이클 요구조건이며 재작업 초/건이 아니다. 실측 전후 표본, 분산, 재작업률 not found. |
| Atlas Copco, CNH Industrial St. Valentin tractor final assembly 사례, 발행연도 명시 not found | 기존 수동 체결 데이터 분석에서 ToolsNet 8 및 ALTURE의 추세·원인 대응으로 변경. PDF p.2, https://www.atlascopco.com/content/dam/atlas-copco/industrial-technique/general/documents/case-studies/EN_Brochure-Customer-success-story-CNH-Industrial.pdf | 공정 drift → 사전 개입 정책을 모델링할 근거. 조인트별 재작업 시간 및 전후 통계 not found. |
| Desoutter, FORVIA Faurecia seat assembly 사례, 발행연도 명시 not found | 고객 비교 계산으로 CAPEX 10% 절감, 설치시간 절반, 공구당 리밸런싱 1 h 예상; CONNECT에서 순서 및 추적 지원. PDF 'Ecosystem in action', https://multimedia.desouttertools.com/content/dam/brands/Desoutter/litterature/case-studies/HO_Case-Study-Forvia-Faurecia_EN.pdf | 계획·투자 지표이며 제품 재작업 실측이 아니다. 생산 사이클 및 수리 원시 로그 not found. |
| Atlas Copco USA, *Error proofing assembly process offers thousands in cost savings*, 벤더 사례, 연도 not found | 누락/오위치와 재작업 문제가 있는 수동 조립에서 작업 안내와 추적 기능 적용, 연간 절감 $250,000 주장. https://www.atlascopco.com/en-us/itba/case-studies/automotive-tiers/error-proofing-assembly-process-offers-thousands-in-cost-savings | 누락/오위치의 별도 원인군에 근거. 비용의 구성, 표본, 건당 시간, 사후 실제 불량률 not found. |
| ASSEMBLY magazine, *2021 Assembly Plant of the Year: GKN Drives Transformation With New Culture, Processes and Tools*, 2021-10-13, 산업매체 기사 (접근 제한으로 검색 원문 발췌) | 조립 전 예비 안착 문제로 일부 체결의 클램프 하중이 줄어 추가 확인이 필요했으며, 개선 후 전체 사이클 45 s 미만이라고 보도. https://www.assemblymag.com/articles/96656-assembly-plant-of-the-year-gkn-drives-transformation-with-new-culture-processes-and-tools | 조인트 간 상호작용·체결 순서·추가 확인을 묶는 모델의 근거. 실제 파형, 원인별 시간 및 분산 not found. |

위 수치를 평균하여 9–45초/재작업 같은 범위를 만들면 관측 경계를 혼합하는 오류가 된다. 벤더 사례는 고객·프로그램이 바뀐 비교이고 독립 무작위 검증 결과가 아니다. 특정 공장의 최초 성공률, 수리 지속시간, 반복 성공률을 추정하는 데 사용하지 않는다. 기존 보고서가 지적한 30/90초의 불일치 또한 해결되지 않았다(기존 근거 https://doi.org/10.3390/eng7100541 ).

### 3.3 교정에 필요한 독립 계수와 실제 모집단

| 계수 | 정의·측정 조건 | 이번 조사에서 확인된 값 |
|---|---|---|
| p_1(g,x) | 레시피/위치별 최초 평가 통과 건수 ÷ 최초 평가 대상 필수 위치 수. 누락은 실패로 포함하고 미평가 별도 | 산업 공통 범위 not found |
| π(a|g,x) | 승인된 action a의 실행 건수 ÷ 원인군 g의 처분 결정 건수 | 벤더 기능 존재 확인, 실제 분포 not found. https://files.desouttertools.com/documentation-files/6159924940_EN.pdf |
| P(h|g,a,x) | 동일 action을 실행한 후 다음 상태 h 건수 ÷ 동일 action의 결과 관측 건수. 미완료 별도 | not found |
| d(g,a,x) | 재작업 활동의 능동자원 시간, 초/회; 시작·종료 및 교대/공구 조건 기록 | 보편값 및 분산 not found. 사례의 총 사이클을 전용하지 않음 |
| M 또는 timeout | 제품·위험군별 실제 승인된 반복/중단 한계 | 제어기 설정 가능 범위는 §3.1. 승인 현장값 not found |
| σ_tool, σ_process | 같은 시험 조건의 공구 편차와 양산 조건 편차 [N·m 등] | VDI 구분 근거 있음. 현장 공통값 not found. https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-2-capability-test-for-fastening-technology-machine-capability-test-mct ; https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-3-capability-test-for-bolting-technology-machines-process-capability-test-pfu |
| η, 에너지/공압 상태의 효과 | 공구와 운전 조건별 에너지, 공급 상태와 성공률/시간의 별도 교차 계측 | not found |
| 시간 계측 오차 U_t | 공구·PLC·MES의 동기화/해상도/트리거 지연 및 기준 타이머 대비 확장 불확도 [s] | 공장별 not found |

교정안: 정상 생산품 전수를 모집단으로 수집하고 원인군 및 제품군·공구·교대별로 층화한다. 안전한 승인 시험에서만 의도적 오류/수리 데이터 보완; 그 표본의 원인 비율을 양산 빈도로 사용하지 않는다. 실패 유형별 d의 표본평균만이 아니라 분포 및 우측 검열 여부를 보존한다. 초기 모형은 경험적 전이표와 시간분포를 사용하고, 표본이 적으면 미확정/구간 파라미터로 유지한다. 이는 위 표준 구분과 실제 기록 기능에 기반한 연구 제안이며 충분한 표본 수는 목표 정밀도/희귀율 미제공으로 not found.

### 3.4 운전 영역 밖에서는 무엇을 꺼야 하는가

| 조건 | 모형 실패 이유 | 권고 |
|---|---|---|
| 위험 등급·제품 변경 | 승인 수리 절차와 검사 요건이 달라질 수 있음 | 위험군별 profile; 승인 없는 반복 금지. https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-2862-blatt-1-minimum-requirements-for-application-of-fastening-systems-and-tools-applications-in-the-vehicle-and-parts-industry |
| 공구·프로그램·제어기 버전 변경 | 카운터 및 타임아웃 규칙 차이 | firmware/program hash 및 설정 재수집; 시험벡터 재실행. https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all ; https://picontent.atlascopco.com/cont/external/dir/f8/16261047819__html5_external/en-US/print-section.html?section=885073012316261222923 |
| 공정 드리프트·사람/재료 변화 | 단기 기계 능력만으로 생산조건 분포 설명 불가 | 공정 능력과 원인별 데이터 재교정. https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-3-capability-test-for-bolting-technology-machines-process-capability-test-pfu |
| 조인트 간 순서/하중 상호작용 | 한 번 합격했던 위치도 뒤 조인트 체결 후 상태가 달라질 수 있음 | 의존 그래프와 재검사 이벤트. GKN 사례 https://www.assemblymag.com/articles/96656-assembly-plant-of-the-year-gkn-drives-transformation-with-new-culture-processes-and-tools |
| 불완전 수집/결과 필터링 | OK/NOK의 분모가 바뀜 | 데이터 커버리지 점검, 누락 unknown 처리. https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile |
| 토크 계수의 재료·표면·조인트 변경 | 실부품 토크-축력 관계가 달라짐 | 실제 조인트 시험, 기존 K 재사용 금지. https://doi.org/10.4271/J174_201908 |
| 전력·공압 조건 이탈, 센서 포화 | 정상 파형·분포 모형의 전제가 깨짐 | 장비 알람/unknown 및 별도 시험. https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile ; https://www.ati-ia.com/pt-BR/products/ft/ft_models.aspx?id=Delta |

위 조건은 판정 가능한 범위 밖 표시를 위한 설계이다. 보편적인 토크·온도·속도·공압·마모의 수치 경계와 모델 오차의 곡선은 not found.

## 4. (d) 추가 공개 데이터: 로봇 시험의 완료 판정까지 연결

### 4.1 신규 자료 — 항공용 collar 로봇 체결

Gustavo Jose Giardini Lahr, Thiago Henrique Segreto Silva, Guilherme Ribeiro Moreira, Thiago Boaventura, Glauco Augusto de Paula Caurin, Arash Ajoudani (2023), *Kinematic and dynamic data from a robotic assembly of aeronautical threaded fasteners*, Data in Brief 51, 109674, https://doi.org/10.1016/j.dib.2023.109674 ; PubMed https://pubmed.ncbi.nlm.nih.gov/38020438/ ; 공개 논문 PDF https://repositorio.usp.br/directbitstream/414b1e46-2883-45b1-ac56-7e9c69d02c42/1-s2.0-S235234092300759X-main%20%281%29.pdf .

원자료: 같은 연구진의 *Robotic assembly data of threaded fasteners: aeronautical collars*, Mendeley Data v1, 2023-08-31, DOI 10.17632/26674p3hvg.1, https://data.mendeley.com/datasets/26674p3hvg/1 . 공개 CC BY 4.0 기록. 이번 보고서는 논문과 데이터 설명을 직접 읽었으나 개별 CSV 바이너리를 다운로드·재분석하지 않았다.

| 요구 데이터 | 논문 및 저장소의 실제 위치와 의미 |
|---|---|
| 시험 결과와 분모 | 논문 p.3, Fig.1 및 §2: 479 trials 중 mounted 306(63.9%), not mounted 112(23.4%), jammed 61(12.7%). 양산 최초 실패율 아님 |
| 개별 조인트/시험 연결 | meta.csv의 idx(볼트 위치), experiment_id(파형 파일 대응), individual_time(시험 완료시간), label(상태). 저장소 Description 및 논문 §2.1 |
| 원시 파형 위치 | data/의 experiment_id 대응 파일. time, 위치 x/y/z, 자세 rotx/roty/rotz, 힘 fx/fy/fz, 모멘트 mx/my/mz 및 속도 등의 필드. 단위/좌표계는 데이터 정의 및 장비 문서대로 검증 |
| 실험 조건 | 논문 pp.4–5, 실험실 Kuka KR16, wrist F/T sensor ATI-IA Delta SI-660-60, SMC MHS3-50D 3-finger gripper. 시간 간격 12 ms, 최대 약 31 s/시험, 2,560 time steps, 18채널과 시간 |
| 완료 독립 관측 | 논문 p.5, 작업자가 시험 후 너트의 상태를 확인하고 디지털 기록. Fig.1은 상태 예, Fig.2는 첫 접촉에 정렬한 결과군별 평균과 표준편차 곡선. 축력/안전 승인 참값으로 검증된 것은 아님 |
| 재작업 시간 | jammed 이후 실제 승인 수리 시작/종료 및 반복 복구 이력 not found |
| 제품 출구/스테이션 연계 | 단일 로봇 시험의 완료시간과 레이블은 존재. 여러 조인트를 가진 완제품 ID, 양산 PLC/MES 출구 및 재작업 연계는 not found |
| 실제 교정 불확도 | 개별 센서의 교정성적서 및 timestamp 불확도 not found |

표의 모든 실험 사실은 위 논문 pp.3–5 및 Mendeley Description에 근거한다. 논문이 밝힌 적용 한계에는 다른 자세·강성 조건의 부재 및 클래스 불균형이 포함된다. 조립품의 모든 조인트를 동일한 조건으로 체결한 양산 분모라고 간주하지 않는다. 위치 idx는 볼트의 위치 식별자로, 동일 너트의 연속 재작업 ID가 아니다. mounted/not mounted/jammed를 공구 OK/NOK와 자동 동일시하지 않는다.

### 4.2 계측기의 명목 사양을 불확도로 오인하지 않는 방법

Novanta/ATI Industrial Automation, Delta Force/Torque Sensor 제품 페이지, SI-660-60 표, 연도 not found: https://novanta.com/robotics-automation/product/delta-force-torque-sensor/ ; ATI 공식 Delta 표 https://www.ati-ia.com/pt-BR/products/ft/ft_models.aspx?id=Delta .

이 모델의 명목 Fx/Fy range 660 N, Fz range 1980 N, 모멘트 range 60 N·m, Fx/Fy resolution 0.125 N, Fz 0.25 N, 모멘트 0.0075 N·m로 공개된다. ATI는 필터에 따라 해상도가 달라질 수 있으며 정확도는 별도 문의하도록 안내한다. 이는 해당 시험 장비의 실제 캘리브레이션 성적서가 아니다. 단지 해상도만을 균일 양자화 간격이라고 가정한 조건부 계산에서는

$$
u_{quant}=0.0075/\sqrt{12}\approx0.00217\ {\rm N\cdot m}.
$$

다만 벤더가 설명하는 유효 해상도는 잡음 처리를 반영할 수 있으므로 이 값을 실제 ADC 양자화 표준불확도라고 채택하지 않는다. 보정 편향, 반복성, 교차축 간섭, 온도, 장착 및 좌표 변환, 동적 효과, 필터 및 시간동기화의 영향과 상관을 계측해야 한다. 실제 복합 불확도 U_T 및 U_t는 not found. 불확도 산정 일반 원리: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; 수공구 별도 교정 범위 https://www.iso.org/standard/62550.html .

wrist sensor의 토크 벡터 m=[mx,my,mz] [N·m]에서 볼트축 단위벡터 e와 동일 좌표/기준점을 확보한 경우 축 방향 모멘트를

$$
T_{axis}=\mathbf e^T\mathbf m
$$

으로 정의할 수 있다. 힘 작용 기준점이 다르면 적절한 모멘트 이동항을 포함해야 한다. 이는 역학 정의에 따른 처리 제안이며 raw mx 하나를 일반적인 너트러너 스핀들 토크로 간주하지 않는다. 원자료의 센서 좌표계는 저장소 설명 https://data.mendeley.com/datasets/26674p3hvg/1 을 참조. 절대적인 축력 및 원시 교정 정확도 검증은 not found.

### 4.3 양산 자료 후보와 증거의 구멍

- 기존 보고서의 PyScrew는 파형과 공구 운전결과를 연결할 수 있는 자료이므로 그대로 사용 가능하다. 기존 자료를 다시 독립 사례로 세지 않는다. https://zenodo.org/records/16031381 ; https://arxiv.org/html/2505.11925v1 .
- 실제 자동차 엔진 H4 라인의 공정·품질·성능 기록을 Engine ID로 연계한 연구가 추가 검색에서 확인되었다. *Predicting Car-Engine Manufacturing Quality with Multi-Sensor Data of Manufacturing Assembly Process*, Sensors 26(5), 1651 (2026), https://www.mdpi.com/1424-8220/26/5/1651 . 출판사 페이지 직접 열기는 429로 제한되어 검색 발췌의 §4.1에서 ID 연계 및 체결 스테이션 토크/각도 기록 구조만 확인했다. 저자명과 원시 공개 파일 및 재작업 시간 매칭 not found(직접 확인 불가로 이 보고서의 수치 근거로 사용하지 않는다).
- MT Focus Open Protocol 문서와 CVI3 CSV 추출 절차는 실장 가능성을 보여주는 규격이지 원시 현장 데이터가 아니다. https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile ; https://files.desouttertools.com/documentation-files/6159924940_EN.pdf .
- 완제품별 위치, 모든 시도·파형, 독립 검사, 수리 시작/종료, 최종 출구, 교정 불확도를 동시에 가진 다운로드 가능한 전수 양산 자료: not found. 벤더 사례의 사이클 시간을 위 공개 시험의 각 제품에 붙이거나, 원자료의 시험 실패율을 양산 불량률로 전용하지 않는다.

## 5. (e) 현장 검증: 공개 자료 부분 검증과 실제 고객 인수 시험을 분리

아래는 시행 결과가 아닌 사전 등록 가능한 검증 설계다. 요구사항별 tolerance는 결과를 열기 전에 작업목적, 계측 불확도와 손실 예산을 기준으로 정한다. 검증 일반 원칙의 기존 근거: R. G. Sargent (2013), *Verification and validation of simulation models*, Journal of Simulation, https://doi.org/10.1057/jos.2012.20 .

### 5.1 P0 — 제어기 규칙 회귀 시험(합성 입력, 실측 아님)

현장 매뉴얼에서 실제 존재하는 설정의 조합을 가져오되 숫자와 시간은 검증용으로 인공 지정한다. 동일 제품 U1, 필수 위치 A/B 두 개, 배치 크기 2, 위치 식별 정상, 공구 프로그램 종료를 4 s와 8 s로 가정. B 위치는 최초 NOK, 승인된 별도 해체/교체/재체결 경로가 있다고 가정한다.

| 시험 | 입력 역사 | 기대 관측값/오류 단위 |
|---|---|---|
| P0-1 | t=4 A OK, t=8 B NOK; increment-on-NOK=true | t=8에서 B_counter=2, G=1, release=0, FPY=0. 카운터 및 위치 수 오류 [개], 완료 판정 불일치 [건] |
| P0-2 | 동일 사건, increment-on-NOK=false; 재작업 시작 t=12, 풀림/교체/재체결 순차 완료 및 확인 t=22, B OK, 승인 | 정상 카운터는 최초 NOK 뒤 1, 복구 후 2; 최초 합격률 0%, 최종 합격 1. 능동 재작업 10 s, 재작업 관련 대기 4 s (8→12가 전부 대기라는 가정). 오차 [s/제품], [개] |
| P0-3 | A OK 뒤 해당 위치 풀림; counter-decrement 설정 off | G=0, B는 감소하지 않을 수 있음; 출구 불가. 다시 체결하기 전에는 물리적 위치 상태가 OK이면 실패 |
| P0-4 | 최대 승인 반복횟수 1회; 그 수리가 다시 NOK | 두 번째 추가 수리를 자동 실행하지 않고 HOLD/격리로 전이. 불일치 [건] |
| P0-5 | 동일 result_id 재전송, torque 파형 하나 누락 | 카운터 중복 증가 0, 실제 결과/파형 누락 표지 분리. 누락 파형을 자동 합격으로 처리하지 않음 |

P0의 설정 가능성과 잠금/완료 신호 근거: https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all ; https://files.desouttertools.com/documentation-files/6159924940_EN.pdf ; https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile . 실제 장비 결과와 정확히 일치하는지에는 해당 firmware의 시험용 벤치가 필요하다. 여기서 P0는 논리 구현 시험이고 실제 벤치 실행은 not found.

합성 입력의 판정: 상태와 횟수는 정확 일치, 정수 시각 사건의 시간 오차는 부동소수점 표현 오차를 제외하고 0 s. 시간 간격을 바꾸거나 중간에 상태를 저장/복원해도 이벤트 순서와 집계값을 보존한다. coarse tick에서 각 4 s 이벤트를 별도 틱으로 올림하면 정상 시간 및 큐가 달라지는 것을 검출한다. 이는 모형 검증 기준 제안이다.

### 5.2 P1 — 공개 항공 collar 자료의 보류 사례

대상 자료: Lahr et al. (2023), Data in Brief 51, 109674, https://doi.org/10.1016/j.dib.2023.109674 ; Mendeley Data v1 https://data.mendeley.com/datasets/26674p3hvg/1 .

| 항목 | 사전 계약 |
|---|---|
| 고정 입력 데이터 | 데이터 DOI, version 1, 다운로드 파일 SHA256 manifest를 확보하고 meta.csv 및 data/를 join한다. 실제 다운로드 hash는 not found |
| 그룹 분할 | idx(볼트 위치)를 통째로 학습/보류로 분리. 사전 고정 해시 순서로 약 20%의 고유 그룹을 holdout으로 지정(설계 선택, 표준 아님); 중복 파형 제거. 시험별 시각 이력의 존재/단위는 먼저 메타 스키마만 점검 |
| 사전 예측 모드 | 허용 입력은 실험 설정 및 위치 그룹, 현재 시도 시작 전 알려진 이력, 로봇의 고정 프로그램. 현재 시도 완료 label, individual_time, 전체 파형은 가림. 관측된 재료/개별 너트 ID가 없으면 없는 변수를 만들지 않음 |
| 예측 관측량 | mounted / not mounted / jammed의 확률, 개별 시험 완료시간 [s/시도], 원인별 평균 시간 [s/시도]. 제품 재작업 시간은 이 데이터로 검증할 수 없음 |
| 파형 기반 보조 모드 | 별도 사전 규칙으로 초기 관측창의 force/torque 및 로봇 위치를 입력하여 종료상태와 남은 시간 추정. 관측창은 학습세트에서만 선택; 종료까지의 전체 파형 사용은 사전 예측으로 인정하지 않음 |
| 비교 자료 | meta.csv label 및 individual_time. 실험당 sample count·시간 간격을 비교하고 fixed-length padding 가능성 검사. 파일 길이 × 12 ms를 자동 실측 종료시간으로 대체하지 않음 |
| 오차 | 분류 확률 Brier 및 클래스별 recall, 완료시간 bias/MAE [s/시도], 군별 시간 및 mounted 비율 차이 [pp]. 장비 센서 해상도는 §4.2, 실제 측정 불확도 not found |
| 가림 | 공개 논문의 전수 집계가 이미 알려져 있으므로 독립 실행자가 보류 레이블을 봉인. 코드·계수·split·오차 한계 고정 후 공개 |
| 한계 | 실제 승인 수리 후 종료 이력과 다조인트 제품 출구를 예측할 근거 not found. 그룹별 충분한 표본 및 held-out 실제 결과 not found |

P1은 기존 PyScrew 시험과 다른 종류의 독립 완료 관측을 제공한다. 그러나 재작업 시간의 종단 간 증명으로 승격하지 않는다.

오차 정의(제안):

$$
BS=\frac{1}{N}\sum_{i=1}^N\sum_{c\in\{mounted,jammed,not\ mounted\}}(\hat p_{ic}-y_{ic})^2,\qquad
MAE_t=\frac1N\sum_{i=1}^{N}|\hat t_i-t_i|.
$$

y_ic는 해당 클래스 참이면 1인 표시, p_hat은 사전 예측 확률, N은 보류 시도 수, t_i는 meta.csv 시험 종료시간 [s/시도]. BS 무차원(여기서는 클래스합을 사용), MAE_t는 초/시도. 임계값이 있는 검출 모형의 원인군별 recall은 TP_c/(TP_c+FN_c), 분모가 0이면 NA. 대조군은 학습 전체의 클래스 빈도 및 평균 시간만 쓰는 단순 모형이다. 실제 산출값 not found.

### 5.3 P2 — 공장 인수 시험: 불완전 체결 재작업 시간

필요한 신규 자료: 공장 통제하에 승인된 정상 작업과 재작업의 공구·PLC·MES·품질 장부. 현장 승인 레시피와 위험군별 조치의 근거는 VDI 2862 및 OEM별 규격이고, 수집 신호의 근거는 Desoutter/Atlas Copco 매뉴얼이다. https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-2862-blatt-1-minimum-requirements-for-application-of-fastening-systems-and-tools-applications-in-the-vehicle-and-parts-industry ; https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/ ; https://files.desouttertools.com/documentation-files/6159924940_EN.pdf ; https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile .

1. 대상: 한 스테이션, 한 제품 변형, 승인된 위치 BOM, 프로그램 개정, 공구 교정 ID, 정상/재작업 절차, 위험 등급, 전력/공압 계측을 고정한다. 실부품 시험으로 토크 및 필요시 독립 축력/위치 검사 조건을 확보한다.
2. 교정: 연속 생산 교대 전수를 사용하여 최초 실패·누락·원인·수리경로와 작업 시간을 추정한다. 안전하게 수행한 승인 오류 시험은 원인별 수리 시간을 보충하는 별도 층으로 표기하며 양산 빈도 분모에 섞지 않는다.
3. 보류: 이후 교대/배치의 연속 투입품 전수를 제품 단위로 봉인한다. 동일 제품의 반복 체결을 train/test에 나누지 않는다. 공구 결과·수리·출구 레이블은 숨기되 시작 전의 작업 할당, 레시피, 공급 상태, 자원 일정, 이전에 알려진 이력을 입력으로 제공한다.
4. 예측: FPY, 원인별 재작업 진입 수, 재작업 능동시간/전체 제품, 능동시간/수리품, 자원별 총시간, 대기시간, 제품 체류시간, 최종 합격/격리/미완료, 유틸리티 [J, m³]를 산출한다. 확률·시간 분포와 난수 시드·반복수를 고정한다.
5. 관측: PLC 및 MES의 실제 제품 시작/출구, 공구 전체 시도, 독립 품질 결과, 수리 타이머를 매칭한다. 결과 필터 및 파형 보존 정책, 타임스탬프 오프셋/드리프트, 교정 ID, missing 및 duplicate를 감사한다. 미완료 제품을 제외하여 수리시간을 과소평가하지 않도록 종료 규칙을 고정한다.
6. 평가: 동일 최초 평가 코호트에 대한 FPY·재작업 진입률 차이 [pp], 원인별 건수 오류 [개/교대], 시간 편향 및 MAE [s/전체 제품, s/수리품], 총 자원시간 [s/교대], 에너지 [J/제품], 압축공기 [m³/제품]. 물리 적합성과 controller status는 각각 비교한다.

허용오차 사전 선정 예시(합성 계획값, 실제 공장 승인치 not found): 사용자 계획 기준 교대 800개, 허용 재작업 인력 부하 예측 편차 400 s/교대, 허용 진입 수 편차 4개/교대, 단일 수리 이벤트 시간 MAE 예산 4 s/수리품을 지정한다고 가정한다. 그러면

$$
\delta_R=B_{shift}/N_{shift}=400/800=0.5\ {\rm s/제품},
\quad
\delta_F=100K_{shift}/N_{shift}=100(4/800)=0.5\ {\rm pp}.
$$

B_shift [s/교대], N_shift [제품/교대], K_shift [제품/교대]. δ_F는 해당 비율 지표의 허용 건수 예산에서 유도한 값이며 실제 FPY의 허용 손실도 별도 승인한다. 안전 관련 미검출 제품의 허용수와 시험 규모는 고객 위험계약에 따라 별도로 정하고 이 예시 예산에서 추정하지 않는다. 동기화 및 재작업 시작/종료 불확도가 시간 예산에 비해 커서 판정에 충분하지 않으면 계측 개선 또는 미판정한다. 기존 V&V 근거: https://doi.org/10.1057/jos.2012.20 ; 측정 판정 근거 https://doi.org/10.59161/JCGM106-2012 .

사전 판정 제안: 정해진 신뢰수준에서 편향 구간 전체가 ±δ 범위 내에 들고, 수리시간 MAE의 일측 상한이 승인 예산 이하일 때 통과. 반복/군집은 제품 또는 교대를 보존한 재표집으로 처리하고 계측 불확도와 몬테카를로 오차를 구별한다. 표본이 적어 구간을 좁힐 수 없으면 '미판정'이지 성공이 아니다. 다중 지표의 동시 판정 규칙도 결과 공개 전에 고정한다. 실제 P2 데이터, 예측오차, 통과 여부 not found.

## 6. 현장과 학술 모델의 차이 및 공통 엔진 등록

| 학술적 축약이 자주 전제하는 것 | 이번에 확인한 현장 구현의 차이 | 라이브러리 설계 |
|---|---|---|
| 각 체결 시도가 독립이고 성공확률 일정 | 오류별 잠금, 풀림/재선택, 배치 증분 설정 등 정책 존재. https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all | 이력과 정책 입력을 유지; geometric 모델은 제한적 특수경로 |
| 체결 결과가 바로 제품 완료 | AP finished와 합격 신호는 별도. https://files.desouttertools.com/documentation-files/6159924940_EN.pdf | batch counter, 위치 상태, 실제 출구 세 분리 |
| 공구 수치가 품질 자체 | 실부품 시험 및 양산 능력의 별도 필요성. https://doi.org/10.4271/J174_201908 ; https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-3-capability-test-for-bolting-technology-machines-process-capability-test-pfu | controller status와 독립 품질 상태 분리 |
| 기록된 시도는 모두 관측되었다 | 컨트롤러 저장 조건의 송신 영향. https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile | 커버리지·중복·UNKNOWN 정책 |
| 재작업 시간을 하나의 상수로 | 산업 사례는 정상 사이클·작업단계·도구·품질관리 절차 자체를 바꿈. https://powertools.ingersollrand.com/en/knowledge-base/case-studies/motorcycle-manufacturer-increased-productivity-with-smart-tools/ | 원인/조치/자원별 시간분포, 큐 분리 |
| 공개 파형의 검증은 제품 복구 검증 | 추가 공개 collar 자료는 단일 시험의 수동 판정과 시간만 연결. https://data.mendeley.com/datasets/26674p3hvg/1 | public joint validation과 field rework validation 별도 |

제안 프로파일: 기존 final_assembly.threaded_fastening_rework.v0을 대체하지 않고 controller_policy adapter를 붙인다. 상태 소유자는 workpiece 및 resource model이다. 공구 recipe의 실제 설정이 없는 상태에서 controller 기본값을 추정하지 않는다. CAD geometry에서 체결 위치를 제안할 수는 있어도 BOM/작업순서/위험등급/허용 수리 방법은 승인된 메타데이터를 요구한다. 전력·공압 및 물리적 축력은 공통 엔진의 별도 물리 모듈과 연결할 수 있지만 시간/품질 재작업 정책은 공정 어댑터에 두어야 한다(프로젝트 설계 제안).

최소 등록 항목: part_id, joint_id, attempt_id, station visit, program version, firmware, risk class, quality gate, approved repair graph, outcome probabilities, duration distributions, utility state, calibration reference, data coverage, validation manifest. 저장/복원에는 배치 카운터, 위치 상태, 최근 결과, 잠금, 승인 횟수, 남은 활동 시간, 이벤트 큐 및 난수 상태를 포함한다. P0 통과 전에는 구현 검증도 미완료, P1 통과 시 공개 단일 시험의 제한 검증, P2 통과 시 해당 생산 레시피 범위에 한해 현장 보정 완료로 표시한다. 이 조사 시점의 정직한 상태는 **구조 채택 후보 / 부분 검증 자료 있음 / 현장 정확도 미검증**이다.

## 7. 최종 권고 대응표 — 이번 시각이 우리 사례에서 바꾸는 것

| 우리 사례에서 바꿀 것 | 직접 출처 URL | 판정 |
|---|---|---|
| 배치 완료·합격·제품 출구를 독립 상태로 관리 | https://picontent.atlascopco.com/cont/external/dir/8b/22830570891__html5_external/en-us/print-section.html?section=all ; https://files.desouttertools.com/documentation-files/6159924940_EN.pdf | 현장 구현 근거 있음 |
| 반복 횟수·풀림·잠금·중단·승인 수리를 설정 가능한 원인별 그래프로 | https://files.desouttertools.com/documentation-files/6159924940_EN.pdf ; https://picontent.atlascopco.com/cont/external/short/html/ToolsTalk-2-Power-Focus-6000-2-16/en-US/print-section.html?section=885072705118203904139 | 제어기 기능 확인, 실제 계수 not found |
| 위험별 체결 프로파일 및 OEM/판본을 고정 | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-2862-blatt-1-minimum-requirements-for-application-of-fastening-systems-and-tools-applications-in-the-vehicle-and-parts-industry ; https://www.vdi.de/en/home/vdi-standards/details/vdivde-2862-blatt-2-minimum-requirements-for-application-of-fastening-systems-and-tools-applications-in-plant-construction-mechanical-engineering-equipment-manufacturing-and-for-flange-connections-in-components-under-pressure-boundary-1 ; https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/ | 공개 범위 확인; 고객 세부 승인 not found |
| 공구 단기 능력과 양산 공정 능력을 분리, Cpk를 전체 실패율로 쓰지 않음 | https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-2-capability-test-for-fastening-technology-machine-capability-test-mct ; https://www.vdi.de/en/home/vdi-standards/details/vdivde-2645-blatt-3-capability-test-for-bolting-technology-machines-process-capability-test-pfu ; https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm | 표준/수학 근거; 공장 계수 not found |
| 실제 공구 결과와 파형의 join 및 수집 커버리지 측정 | https://servaid.atlascopco.com/AssertWeb/cs/AtlasCopco/Document/28551388/GetFile ; https://files.desouttertools.com/documentation-files/6159924940_EN.pdf | 구체적 인터페이스 있음 |
| 실물 조인트 토크-축력 시험과 수공구 독립 교정 적용 | https://doi.org/10.4271/J174_201908 ; https://www.iso.org/standard/62550.html | 시험 범위 확립, 실부품 계수 not found |
| 산업 사례 정상 사이클/투자성과를 재작업 초로 사용하지 않음 | https://powertools.ingersollrand.com/en/knowledge-base/case-studies/motorcycle-manufacturer-increased-productivity-with-smart-tools/ ; https://www.atlascopco.com/en-us/itba/expert-hub/case-studies/smart-automation ; https://multimedia.desouttertools.com/content/dam/brands/Desoutter/litterature/case-studies/HO_Case-Study-Forvia-Faurecia_EN.pdf | 벤더 사례; 종단 간 원시 자료 not found |
| 신규 collar 데이터의 시험 시간/수동 상태로 부분 검증, 센서 해상도와 불확도를 분리 | https://doi.org/10.1016/j.dib.2023.109674 ; https://data.mendeley.com/datasets/26674p3hvg/1 ; https://novanta.com/robotics-automation/product/delta-force-torque-sensor/ | 원자료 위치 확인, 실제 보류 결과·교정 불확도 not found |
| 공장 P2의 연속 제품 코호트와 수리 이벤트를 새로 수집, 허용오차 사전 승인 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.59161/JCGM106-2012 ; https://files.desouttertools.com/documentation-files/6159924940_EN.pdf | 검증 설계 제안, 실제 데이터·통과 not found |
