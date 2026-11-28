---
id: X042-webgpt-practice
question_id: X042
domain: semiconductor-processes
source: webgpt-practice
title: 플라즈마 챔버 시즈닝과 첫 장 효과
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #19 — 식각 레시피가 같아도 직전 챔버 이력에 따라 결과가 달라지는 현상을 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X042 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X042 보완 연구 보고서 — 플라즈마 식각 챔버의 이력을 현장 운용·장비 인터페이스·생산 복귀 판정으로 구현하는 방법

조사일: 2026-11-28  
대상: 제조 시뮬레이터 TAKT의 전공정 플라즈마 식각 단위 공정 및 공통 물리 엔진.  
관점: 현장 실무, 표준, 장비/계측 벤더, 생산업체 공개 특허 및 실제 장비 운용 문서. Deep Research 미사용.

## 0. 결론과 기존 보고서와의 차별점

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X042/webgpt.md (읽은 blob SHA: 1312f65cb483e0d2f5d146dd3da08920e67cbd56)를 GitHub 플러그인으로 먼저 확인했다. 그 보고서는 M0~M3의 축약 물리 모델, 벽면 재결합·피복·잔류·열 상태, 학술 실험, BOSCH 공개 데이터 및 반증법을 이미 다룬다. 여기서는 동일 논문의 수치를 반복하지 않고, **실제 장비에서 어떤 로그를 얻으며, 어떻게 시즈닝을 종료하고, 누가 생산 복귀를 승인하고, 그 과정이 물리적 상태 추정과 어떻게 다른가**에 집중한다.

권고는 **상태를 기억하는 물리 모델 + 장비 사건 원장 + 상태 진단 + 독립 생산 복귀 판정**의 네 층이다. 특히 clean 완료, seasoning 완료, qualification 통과를 별개 사건으로 취급한다. Applied Materials의 공개 특허에서 시즈닝 뒤 별도 qualification을 수행하고 실패 시 재시즈닝하는 운영 흐름을 확인할 수 있다. 출처: https://patents.google.com/patent/US20200176233A1/en .

| 현장 질문 | 답과 프로젝트 판정 | 근거 URL |
|---|---|---|
| 몇 장을 시즈닝해야 하나? | 공정별 다르다. TSMC 공개 특허의 종래 12장과 개선 1장, TEL 공개 사례의 약 15~20장 완료 판단은 서로 다른 장비/조건이다. 공통 장수 상수 채택 금지. | https://patents.google.com/patent/US6267121B1/en ; https://patents.google.com/patent/US20040008336A1/en |
| 세정 후 벽은 모두 같아지는가? | 교체한 신품과 세정한 기존 부품에서 OH 안정값이 다르다는 벤더 공개 사례가 있다. 정비 종류 및 부품 세대를 추적한다. | https://patents.google.com/patent/US20200176233A1/en |
| 레시피 스위치의 실제 관측 근거는? | Applied Materials 특허 Fig. 2의 HBr/Ar 진단은 SiOₓ 피복, 세정, fluorocarbon ARC 처리 뒤 다른 상대 Br 신호를 보인다. 이력 순서와 화학별 관측 함수를 검증하는 좋은 별도 사례다. | https://patents.google.com/patent/US7067432B2/en |
| 표준이 벽면 계수를 정해 주는가? | 조사한 SEMI 표준은 장비/모듈/기판/레시피 실행 이력과 데이터 품질의 인터페이스를 다룬다. 보편 seasoning 계수나 완료 허용차는 not found. | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality |
| OES 안정이면 양산 승인 가능한가? | 진단 신호와 제품 품질을 독립적으로 확인한다. 센서 안정 및 qualification은 별개. | https://patents.google.com/patent/US20200176233A1/en ; https://plasma.oxinst.com/service-support/upgrades/endpoint-detectors |
| 정량 검증을 완료했는가? | 아니다. 신규 공개 사례의 그림 및 본문 수치 확인까지다. 원시 데이터 피팅과 독립 레시피 스위치 예측은 미실행. | 아래 §6~§8 |

### 0.1 증거 등급과 가정

- **[표준]** 표준 발행기관의 공개 범위/초록에서 확인한 기능. 표준 전문을 구매해 적합성 시험을 실시한 의미는 아니다.
- **[운용]** 특정 시설의 실제 운영 규칙 또는 장비 매뉴얼. 전체 양산 팹의 관행을 대표하지 않는다.
- **[벤더]** 공급사가 공개한 계측 기능 및 사양. 정확도/수율 개선에 대한 독립 평가와 구분한다.
- **[특허-관측]** 공개 특허에 수치/그래프를 동반해 보고한 실험. 독립 재현 실험이나 판매 중인 장비의 보증 사양이 아니다.
- **[특허-제안]** 실시예, 청구항, 기대 효과 및 설명. 실제 채택률이나 현장 성능으로 계산하지 않는다.
- **[제안]** 이번 프로젝트용 설계/식/시험 계약. 숫자가 있으면 근거 있는 실측값, 산술 도출, 예시 또는 가정으로 구분한다.
- **[미확정]** 경쟁 원인, 데이터 결손, 챔버 간 이전이 아직 검증되지 않은 주장. not found는 이번 검색에서 확인되지 않았다는 뜻이다.

가정: 장비는 순차적으로 웨이퍼를 처리하는 챔버이며 식각 대상 막의 사전/사후 두께, 패턴 정보, 장비 로그의 일부를 취득할 수 있다고 본다. 구체 양산 장비 ID, 벽 재질, 승인된 실제 레시피, 허용차, 계측 체계는 제공되지 않았다. 따라서 이하 사례의 레시피는 실행 지시가 아니라 공개 문헌의 운전점으로 취급한다. 실제 가스 취급/정비는 해당 장비의 승인 절차가 우선한다. Oxford Instruments 매뉴얼은 세정 조건을 장비 이용 상태에 맞추고 과도한 식각 세정을 피하라고 명시한다: https://www3.nd.edu/~dheemstr/equipment/etch_oxford/operation_manual.pdf .

## 1. 검색 경로 및 시드 문헌 재확인

기존 보고서의 참고 URL을 추출해 비교한 뒤 SEMI E157/EDA/E160/E148, chamber seasoning OES endpoint, post-PM qualification, recipe switch, waferless clean, chamber conditioning vendor patent, Lam/AMAT/TEL/TSMC, Oxford/HORIBA, cleanroom SOP, ISO measurement capability, NIST control charts 등의 키워드로 공개 웹을 검색했다. 발행기관 페이지, 제조업체 특허 원문, 벤더 자료, 시설 공식 문서의 확인 가능한 부분을 읽었다.

| 시드 | 서지 및 확인 범위 | 이번 보고서의 이용 |
|---|---|---|
| A. Agarwal, M. J. Kushner (2008), Journal of Vacuum Science & Technology A 26(3), 498–512, *Seasoning of plasma etching reactors: Ion energy distributions to walls and real-time and run-to-run control strategies*. https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf ; https://doi.org/10.1116/1.2909966 | 검색 색인에서 저자·연도·초록·본문 첫 부분 확인. 원 PDF 직접 열기 타임아웃. | 벽 상태의 물리적 타당성에 한정. 계산 연구를 새로운 산업 실측으로 세지 않는다. |
| R. Ramos, G. Cunge, O. Joubert, N. Sadeghi, M. Mori, L. Vallier (2007), Thin Solid Films 515(12), 4846–4852, *Plasma/reactor walls interactions in advanced gate etching processes*. https://www.sciencedirect.com/science/article/abs/pii/S0040609006011965 ; https://doi.org/10.1016/j.tsf.2006.10.025 | 직접 열기는 403; 검색 색인에서 초록·서론·Fig. 3 관련 일부·결론 확인. | F계 WAC 잔류와 탄소 보호막, 기준 Cl₂ 진단의 배경만 사용. 기존 보고서에 있는 정량 학술 결과는 반복하지 않는다. |

PDF 페이지 스크린샷 기능을 Oxford 매뉴얼 및 UCSB 규칙 문서에 요청했으나 캐시 오류로 실패했다. 해당 문서의 추출 텍스트 및 섹션 번호를 근거로 사용했으며 그림 축을 직접 디지타이징하지 않았다. 특허 그림 역시 본문에 명시된 수치를 중심으로 기록했다. SEMI/ISO 유료 규격 전문, 벤더 고객 전용 로그, 독립적 현장 운용률 조사: not found/미열람. 아래 표의 새로운 자료 대부분은 기존 일반 보고서의 URL 목록에 없었다.

## 2. 실제 운용: 세정부터 양산 복귀까지

### 2.1 장비의 운용 상태를 구분하는 이유

[특허-제안/운용] 동일 장비에서 양산 처리 후 잔사가 생기고, 건식 세정이 잔사를 제거하며, 시즈닝과 모니터 웨이퍼로 생산 복귀 상태를 확인하는 절차가 공개되어 있다. 장비 개방과 부품 교체, 대기 후 재기동도 서로 다른 과정을 요구할 수 있다. 출처: Applied Materials https://patents.google.com/patent/US20200176233A1/en ; https://patents.google.com/patent/US20240379343A1/en ; Lam Research https://patents.google.com/patent/US20030005943A1/en .

[제안] TAKT에서 chamber phase와 wall state를 분리한다. phase는 이산 운영 상태, wall state는 연속 상태다. 장비가 생산 준비 상태라도 벽 상태가 정확히 동일하다는 뜻은 아니며, 공정이 끝나도 벽 상태는 계속 이어진다.

| 사건/단계 | 실제 업무 의미 | 시뮬레이터에서 남겨야 할 사건 및 상태 | 근거 URL |
|---|---|---|---|
| PM 시작/vent | 장비 개방, 정비 유형과 교체 부품 확인 | maintenance_id, vent 시간, 이전/신규 component_id, serial 또는 generation | https://patents.google.com/patent/US20200176233A1/en |
| wet clean | 접근 가능한 표면 잔사 제거 | 세정 종류·적용 부품·완료시각, 제거 후 상태의 불확도 | https://patents.google.com/patent/US20240379343A1/en |
| dry clean / WAC | 플라즈마로 잔사 제거, 웨이퍼 없는 세정 또는 보호용 웨이퍼 | gas chemistry, wafer present, source/bias, step time, endpoint reason; 부품 손상/잔류 상태 유지 | https://patents.google.com/patent/US20030005943A1/en ; https://www3.nd.edu/~dheemstr/equipment/etch_oxford/operation_manual.pdf |
| seasoning/burn-in | 벽에 안정된 상태를 형성하는 처리 | dummy 소재, 개수, 실제 노출시간, recipe revision, 진단 추세 | https://patents.google.com/patent/US6267121B1/en ; https://patents.google.com/patent/US20040008336A1/en |
| conditioning diagnostic | 벽 상태를 대표하는 기준 가스/센서 반응 확인 | probe recipe, 기준 신호와 변동, 측정 시각, 진단 과정의 벽 상태 전이 | https://patents.google.com/patent/US7067432B2/en |
| qualification | 모니터/시험 웨이퍼의 실제 품질을 검사 | 검사 결과·승인/불승인·검사법·승인 규격 버전 | https://patents.google.com/patent/US20200176233A1/en |
| release / hold | 승인된 챔버에 생산을 배정하거나 추가 시즈닝/검사를 실시 | ready 상태, 이유 코드, 운영 규칙 및 승인 시점 | https://patents.google.com/patent/US20200176233A1/en |
| production 및 recipe change | 생산 소재·가스·공정 단계 변경 | wafer별 chamber route, previous recipe, substrate material, step event; 물리적 wall state는 유지 | https://patents.google.com/patent/US7067432B2/en ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| idle / restart | 처리 없이 기다리고 재가동 | 실제 대기시간, 온도, 진공/vent 상태, 재준비 처리 여부 | https://patents.google.com/patent/US7313451B2/en ; https://patents.google.com/patent/US20240379343A1/en |

현장 승인 흐름의 제안은 아래와 같다. 이 흐름은 공개 사례를 해석해 설계한 것으로 모든 팹의 의무 절차는 아니다.

~~~text
PM / CLEAN
   ↓
SEASONING ── (진단 불충분) ──→ SEASONING
   ↓ 진단 안정
QUALIFICATION ── (불합격) ──→ HOLD → 조사/추가 seasoning
   ↓ 적격 판정
RELEASE → PRODUCTION → CLEAN / RECIPE SWITCH / IDLE
             └── wall_state는 chamber에 남음 ──┘
~~~

출처: https://patents.google.com/patent/US20200176233A1/en ; https://patents.google.com/patent/US7067432B2/en .

### 2.2 실제 SOP의 수치: 청소 정책은 기기와 소재에 묶어야 한다

| 공개 문서, 발행 주체·연도 | 명시된 운영값 | 해석 및 이전 한계 | URL |
|---|---|---|---|
| Oxford Instruments Plasma Technology, *Plasmalab System100, Volume 1 Operation and Maintenance Manual*, Issue 1, 2010, §6.4.6, Notre Dame 장비용 | 정기 식각 세정, 과도한 세정으로 챔버/전극 손상 가능; 더미 또는 보호판 사용 가능 | 관리 및 안전상의 제약. 해당 매뉴얼의 PECVD용 0.2–0.5 µm conditioning deposition 권고는 증착 설비 조건이며 플라즈마 식각 벽의 실제 두께/목표로 사용하지 않는다. | https://www3.nd.edu/~dheemstr/equipment/etch_oxford/operation_manual.pdf |
| University of California Santa Barbara Nanofab, *ICP #1 Rules & Important Notes*, 게시 날짜 정확값 not found | CHF₃/CF₄/SF₆ 식각에는 식각 1분당 O₂ clean 1분, 최소 5분; Cl₂/BCl₃ 식각에는 식각 2분당 CF₄ clean 1분, 최소 5분; 척 chiller 기준 10°C, 모든 run/error 기록 | 운영 규칙이지 벽 반응속도 상수가 아니다. 소재/가스별 세정 비용과 시간 정책을 따로 저장할 근거. | https://wiki.nanofab.ucsb.edu/w/images/3/3a/ICP_-1_Rules_%26_Important_Notes.pdf |
| University of Utah Nanofab, *Oxford ICP 2-step DRIE SOP*, Rev. 1-060110, 2010, §10.1 | 누적 식각 3~5시간마다 또는 필요 시 세정. 공개 세정점: SF₆ 10 sccm, O₂ 40 sccm, ICP 1000 W, RF 100 W, 압력 20 mT(문서 표기) | 특정 연구시설 Oxford DRIE의 관리점. UCSB와 다른 운영 주기이며 장비 간 시간당 퇴적량/제거량은 추론 불가. | https://www.nanofab.utah.edu/assets/svn/__svn__/public/documents/Microfab-Etching/Oxford%20100%20ICP%20DRIE/Oxford%20ICP%202-step%20DRIE%20SOP.pdf |
| NIST NanoFab, *Reactive Ion Etcher Unaxis 790 Right*, 2025-03-04 갱신 | RF 최대 500 W, 13.56 MHz; 전극 온도 0~70°C; Ar/O₂/CF₄/CHF₃/SF₆; 최대 200 mm 웨이퍼 | 장비 능력 범위이지 검증된 시즈닝 모델의 적용 범위가 아니다. | https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-reactive-ion-etcher-unaxis-790-right |

예를 들어 [제안/산술] UCSB 규칙을 그대로 읽으면 해당 장비의 세정 계획시간은 분 단위에서 fluorine family에 대해 $t_{\rm clean}=\max(5,t_{\rm etch})$, chlorine family에 대해 $t_{\rm clean}=\max(5,t_{\rm etch}/2)$이다. $t_{\rm etch}$는 해당 운영 규칙에서 지정한 이전 식각 시간[min]이다. 이 식은 예약·장비 점유시간 모델이지 $b$[s⁻¹] 같은 물리적 제거계수 모델이 아니다. 다른 장비에 복사하지 않는다. 출처: https://wiki.nanofab.ucsb.edu/w/images/3/3a/ICP_-1_Rules_%26_Important_Notes.pdf .

핵심 차이: 벽 상태 추정이 아직 없더라도 **현장 SOP에 따른 운영 비용과 사건의 시간 순서**는 독립적으로 모델링할 수 있다. 다만 실험 검증되지 않은 벽 물리 계수로 품질 예측을 승인하지 않는다.

## 3. 산업 표준으로 구현할 수 있는 것과 구현할 수 없는 것

### 3.1 SEMI: 시간과 공정 문맥을 연결한다

| 표준/공개 발행 정보 | 확인한 범위 | 프로젝트 적용 제안 | 원문 URL |
|---|---|---|---|
| SEMI E157-1125 (2025), *Specification for Module and Substrate Process Tracking* | 모듈/기판의 레시피 단계 실행 보고 및 시작/종료, trace와 process job/recipe/substrate 문맥 연결 | wall_state의 사건 원장을 chamber 단위로 구성. 동일 장비의 여러 챔버를 합치지 않음 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| SEMI E40, E87, E90, E94, SEMI GEM300 설명 (2021, 2022) | 처리 관리, carrier 관리, substrate 추적, control job 관리 | 작업지시/lot/wafer 식별과 실제 장비 처리 경로 연결 | https://www.semi.org/en/standards-watch-2021Dec/gem300-tutorial-overview ; https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards |
| SEMI E120/E125/E132/E134/E164, EDA (Interface A) | 장비 구조/자기 기술, 접근 제어, 데이터 수집 및 공통 메타데이터 | 모듈별 센서 태그, 단위, trace 수집계획. GEM/SECS와 EDA를 물리적으로 하나의 데이터 버스로 동일시하지 않음 | https://www.semi.org/en/about/SEMI_Standards ; https://www.semi.org/en/event/everything-you-need-to-know-about-semi-equipment-data-acquisition-eda-standards-suite |
| SEMI E148-0222 (2022), *Time Synchronization and Definition of the TS-Clock Object* | 장비/공장 시계 시간 동기와 동기 상태 | 센서 샘플/recipe step/wafer 이동 사건을 공통 시간축에서 조인. 시계 오차/동기 상태도 저장 | https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object |
| SEMI E151-1211 (2017 재승인), *Guide for Understanding Data Quality* | 장비 데이터 품질 용어 및 정의 | 누락/센서 불량/단위 불명확 등 데이터 품질 표기 | https://store-us.semi.org/products/e15100-semi-e151-guide-for-understanding-data-quality |
| SEMI E160-1211 (2024 재승인), *Communication of Data Quality* | 전자 인터페이스 장비 데이터 품질 지표 및 보고 | trace의 품질 정보를 예측 불확도 및 사용 가능 여부와 연결 | https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality |
| SEMI E133-0524 (2024), *Automated Process Control Systems Interface* | APC 시스템 인터페이스 | 물리 예측/FDC/공정 제어 제안을 장비 제어 명령과 분리 | https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface |
| SEMI E10/E79/E116, SEMI 공식 설명 | 장비 신뢰성·가용성·유지보수·이용, 생산성/효율, 장비 성능 추적 | 세정·더미·qualification·정비 시간을 별도 집계하여 생산성 분석 | https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://www.semi.org/en/products-services/standards/information_and_control |

표의 프로젝트 필드는 해당 표준의 exact message name 또는 mandatory field라고 주장하지 않는다. 구매한 정식 규격과 장비사의 실제 SVID/ECID/EDA metadata mapping 문서를 확보해 적합성 검증을 따로 해야 한다. 상세 필드의 지원 범위, 장비 로그 기본 수집 주기, 기기별 OES 채널과 recipe step context의 완전한 매핑: not found.

Cimetrix의 상용 Interface A 설명은 장비 metadata 조회 뒤 DCP(Data Collection Plan)를 정의/활성화해 보고를 받는 구현 흐름을 보여 준다. 이를 모델 학습 시 수집계획 버전까지 기록할 근거로 사용한다. 출처: https://www.cimetrix.com/InterfaceA .

### 3.2 ISO·IEC·기타 표준: 계측 신뢰도와 수용 기준

| 발행기관/문서 | 활용할 사항 | 적용하지 않을 사항 | URL |
|---|---|---|---|
| ISO 5725-1:2023, *Accuracy (trueness and precision) of measurement methods and results — Part 1* | 진도(trueness)와 정밀도 구분, 측정 방법 평가 | 식각률의 제품 목표치 또는 시즈닝 장수로 사용 불가 | https://www.iso.org/standard/69418.html |
| ISO 5725-2:2025, Part 2 | 반복성/재현성의 추정 계획 | 본 조사에서는 규격 전문 계산법을 재현하지 않음 | https://www.iso.org/standard/90054.html |
| ISO 22514-7:2026, *Capability of measurement processes* | 특정 측정 과제에 적합한 측정 프로세스 능력/불확도 판정; ISO/IEC Guide 98-3 접근에 기반 | 웨이퍼별 벽 조성 측정이 충분히 가능하다고 가정하지 않음 | https://www.iso.org/standard/89276.html |
| ISO 22514-1:2014 (2024 확인), *Capability and performance — General principles and concepts* | 공정 능력과 생산 승인/문제 진단의 일반 틀 | 과도응답 중 전체 wafer들을 단일 안정 분포로 합쳐 능력 평가하지 않음(프로젝트 제안) | https://www.iso.org/standard/64135.html |
| NIST/SEMATECH, *e-Handbook of Statistical Methods*, EWMA control charts | 작은 변동/드리프트의 시계열 감시 및 안정 baseline 조건 | EWMA를 실제 벽면 피복률 또는 물리 이완 시간으로 해석 금지 | https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm |

ISO/IEC/SEMI/ASTM/VDI/VDA/SAE가 공통으로 정한 플라즈마 식각 챔버의 시즈닝 완료 장수, 고정 벽면 피복 계수, first-wafer 허용 오차, 레시피 간 wall history 검증 절차: **not found**. 이번 검색은 위의 실제 관련성이 확인된 표준에 한정한다. 특히 VDA/VDI/SAE 자동차 관련 규격을 반도체 챔버 물리 계수의 출처로 억지로 연결하지 않는다.

## 4. 실제 장비 데이터와 사전 관측 설계

[제안] 관측량을 세 시점으로 나눈다. (a) 다음 lot 시작 전에 이미 알고 있는 정보, (b) 사전 진단/더미를 실행해야 얻는 정보, (c) 다음 생산 wafer를 처리한 뒤에만 알 수 있는 품질 정답. (c)를 (a)의 입력으로 넣으면 예측 검증이 성립하지 않는다.

| 시점/입력 | 단위/타입 | 사용 및 결측 처리 | 현장 근거 URL |
|---|---|---|---|
| 장비/챔버/부품 세대, PM/clean 종류 및 기록, wafer/lot/recipe/step | ID, UTC/offset 시각, version | 반드시 원장으로 연결; recipe name만 같은 다른 revision 구별 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://patents.google.com/patent/US20200176233A1/en |
| 직전까지 누적 RF-on time, gas별 유량, pressure, RF power, idle | s, sccm(표준 상태 명시), Pa, W | 실제 기록을 사용하고 setpoint와 measured 값을 분리; missing은 0으로 대체하지 않음 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://patents.google.com/patent/US6267121B1/en |
| wafer support/벽 온도, 새 부품 및 기존 세정 부품 여부 | K, ID/범주 | 온도 센서 위치와 부품 세대를 별도 키로; 실제 벽 온도 미계측 시 unknown | https://patents.google.com/patent/US7313451B2/en ; https://patents.google.com/patent/US20240379343A1/en ; https://patents.google.com/patent/US20200176233A1/en |
| OES 기준 신호, OH/F, Br/Ar, SiClₓ 등 | 기기 상대 단위, nm, 무차원 비 | 직전 공정이나 승인된 probe에서 측정; baseline/window/gain/광학창 상태 포함 | https://patents.google.com/patent/US7067432B2/en ; https://patents.google.com/patent/US20200176233A1/en ; https://patents.google.com/patent/US6267121B1/en |
| interferometry, 사전/사후 막 두께 및 깊이, CD | nm, nm/s | 실제 검증 정답. 모니터 결과의 측정 종료시각과 데이터 가용시각을 분리 | https://www.horiba.com/int/semiconductor/products/plasma-monitor-and-controller/ ; https://patents.google.com/patent/US6274500B1/en |
| 파티클 검사 | counts/wafer, 검출크기 및 검사영역 명시 | 제품/모니터별 검출한계와 기준 명시; 파티클과 R을 서로 대체 금지 | https://patents.google.com/patent/US20030008517A1/en |

### 4.1 벤더가 실제 판매하는 센서 기능

[벤더] Oxford Instruments의 Automatic Endpoint Detectors 페이지는 OES 옵션의 구성 가능 파장 범위(예: Ocean Optics SR4 190–900 nm, Verity SD 1024GH/G 200–800 nm), 챔버 condition analysis와 식각 모니터 기능을 제시한다. 또한 OES endpoint의 검출 신호가 식각 면적과 반응률에 의존하며 보통 수 cm² 정도의 식각 면적을 요구할 수 있다고 설명한다. 해당 값은 공급사의 일반 설명으로 모든 미세 패턴에서의 검출 보증이 아니다. 출처: https://plasma.oxinst.com/service-support/upgrades/endpoint-detectors .

[벤더] HORIBA는 OES endpoint/챔버 health monitoring과 실시간 interferometric 깊이·두께·속도 계측 기능을 제공한다. 공개 제품표에는 EV2.0 200–1050 nm 및 EV-140C 200–800 nm가 제시된다. 해당 파장 범위는 coverage accuracy, 반응종 밀도의 불확도, 현장 기록 sampling frequency와 다르다. 출처: https://www.horiba.com/int/semiconductor/products/plasma-monitor-and-controller/ ; https://www.horiba.com/usa/semiconductor/process/deposition/optical-sensors/ .

[제안] 센서 상태를 벽 상태와 분리한다. 광학창 교환·오염·gain 조정·교정일을 별도 기록한다. 측정값이 일정한 것이 곧 벽이 안정되었다는 의미는 아니다. 입력 스펙트럼의 동등한 가시성 및 신호 품질을 먼저 검사한다. 근거: Oxford의 면적 의존 설명 및 HORIBA의 chamber matching 기능, SEMI E160 데이터 품질 범위: https://plasma.oxinst.com/service-support/upgrades/endpoint-detectors ; https://www.horiba.com/usa/semiconductor/process/deposition/optical-sensors/ ; https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality .

## 5. 현장용 축약 모델: 물리 상태와 운영 대리 지표를 결합하되 혼동하지 않는다

### 5.1 최소 실행 모형: 사건 단계별 선형 수지

[제안] 기존 보고서 M1/M2의 물리 구조는 유지하되, 장비 trace에서 얻는 실제 step 구간을 적분 단위로 사용한다. $\theta$를 한 종류의 유효 벽 피복 분율[1], $h$를 지속 퇴적 막 두께[nm], $T$를 해당 부품 온도[K], $w$를 개방·정비 후의 유효 수분 잔류 지표[1]로 둔다. $w$는 OH 발광량 자체가 아니며 독립적 교정이 없을 때에는 무차원 잠재 상태에 불과하다.

$$
\dot\theta=k^+_r(1-\theta)-k^-_r\theta,\qquad
\dot h=v^+_r-v^-_r,\quad h\geq0,
$$
$$
C_T\dot T=P_{\rm eff}-G_T(T-T_{\rm coolant}),\qquad
\dot w=-k_{w,r}(w-w_{\infty,r}).
$$

$r$는 실제 recipe step/mode. $k^+,k^-,k_w$[s⁻¹], $v^+,v^-$[nm/s], $C_T$[J/K], $P_{\rm eff}$[W], $G_T$[W/K]이다. $v^-$는 잔류량을 초과하여 음의 재고를 만들지 않는 유효 제거율로 제한하며 $h=0$에서의 기반재 침식은 별도 상태로 계산한다. 두께 수지에서 측정하지 않은 제거량을 사후 clipping으로 버리면 물질 수지가 깨질 수 있으므로 실제 제거량을 가용량 이하로 제한한다. 이 식은 신규 제안으로 특허 문헌의 공개 수치모델이 아니다. 벽의 증착/세정, 부품별 OH, 열적 구분의 설계 근거: https://patents.google.com/patent/US7067432B2/en ; https://patents.google.com/patent/US20200176233A1/en ; https://patents.google.com/patent/US7313451B2/en ; https://doi.org/10.1116/1.2909966 .

상수 조건의 한 구간 $\Delta t$[s]에서는

$$
\theta'=\theta_\infty+(\theta-\theta_\infty)e^{-(k^++k^-)\Delta t},\qquad
\theta_\infty={k^+\over k^++k^-}.
$$

$k^++k^-=0$일 때 $\theta'=\theta$로 둔다. 시간상수 $\tau_r=1/(k^++k^-)$[s]. 이 해는 1차 수지에서 유도된다. recipe 변경은 $\theta$를 리셋하지 않고 계수와 정상값을 바꾼다.

공정 단계마다 $\Phi_r=\exp(-\Delta t_r/\tau_r)$, $\eta_r=(1-\Phi_r)\theta_{\infty,r}$로 놓으면 $\theta'=\Phi_r\theta+\eta_r$. A 다음 B와 B 다음 A의 상태 차이는

$$
\theta_{AB}-\theta_{BA}
=(1-\Phi_A)(1-\Phi_B)(\theta_{\infty,B}-\theta_{\infty,A}).
$$

이는 순서 보존이 필요한 이유의 수학적 예시다. 동일 총 RF 시간 또는 동일 wafer 수라도 처리 순서가 달라지면 이 모델의 끝 상태가 달라질 수 있다. SiOₓ/CF polymer/clean의 서로 다른 probe 반응 관측이 이 가설의 실험 설계 근거다: https://patents.google.com/patent/US7067432B2/en .

### 5.2 현장 데이터로 식별 가능한 축약 관측식

[제안] 단일 화학 내부에서 기준 probe $p$에 대한 관측 함수는 다음처럼 시작한다.

$$
z_{p,n}={\overline{I_{s,n}-I_{s,bg}}\over \overline{I_{\rm ref,n}-I_{\rm ref,bg}}},\qquad
\hat z_{p,n}=\alpha_{p,c}+\beta_{p,c}\theta_n+\gamma_{p,c}h_n+\xi_{p,c}(T_n-T_*)+\zeta_{p,c}w_n.
$$

$n$은 처리 순번, $c$는 chamber/부품 세대, $I$는 동일 시간창의 측정 발광 강도[counts/s 또는 교정 단위], ref는 같은 진단의 기준종이다. $z$는 무차원, $\alpha,\beta,\zeta$는 무차원, $\gamma$[nm⁻¹], $\xi$[K⁻¹]. 분모가 노이즈 수준 이하일 때는 invalid로 표시한다. 각 강도는 동일 시간창에서 평균하며, 장비가 제공하는 ratio-of-means와 mean-of-ratios는 구별한다. OES reference 방식의 공개 사례: https://patents.google.com/patent/US7067432B2/en . 광학 계측 범위: https://plasma.oxinst.com/service-support/upgrades/endpoint-detectors .

이때 $z$는 **벽의 직접 피복 측정이 아니다**. 기준종의 유량, RF, 압력, 광학 전달, 신호 처리의 변화에 민감할 수 있어 프로브를 고정하고 교정해야 한다. 물리적 단일 $\theta$로 SiOₓ와 fluorocarbon과 clean을 충분히 구별할 수 없으면 두 가지 조성 피복과 기판 노출 상태를 사용하고, 직접 계측 없이는 각 조성의 절대량을 추정했다고 표시하지 않는다.

실제 품질 출력은 예를 들어 다음과 같이 연결한다.

$$
\bar R_n={d_{{\rm in},n}-d_{{\rm out},n}\over t_{{\rm etch},n}},\qquad
\hat R_n=R_{\rm POR}(r,c,u_n)+\mathbf b_{r,c}^{T}(\mathbf x_n-\mathbf x_{{\rm POR},r,c}).
$$

$\bar R$[nm/s]는 막 두께 감소[nm]를 지정된 실제 식각 시간[s]으로 나눈 값이며, POR는 승인된 정상 기준 공정이다. $\mathbf b$ 각 성분 단위는 nm/s를 각 상태 단위로 나눈 값. 긴 처리의 경우 구간 평균 출력 대신 $D_n=\int R(t)dt$[nm]를 사용한다. 식은 프로젝트의 국소 응답 모델이며 벤더의 비공개 알고리즘을 추출한 것이 아니다. 품질 계측 기능 근거: https://www.horiba.com/int/semiconductor/products/plasma-monitor-and-controller/ ; OES와 식각 반응 연결의 사례: https://patents.google.com/patent/US7067432B2/en .

### 5.3 레시피 노출 시간 원장과 정비 정책: 낮은 비용의 비교 기준

[제안] 현장에 가까운 기준으로 다음 누적량을 기록한다.

$$
E_{r,n}=\sum_{j<n:r_j=r}\int_{\rm plasma\ on}dt,\qquad
G_{g,n}=\sum_{j<n}\int Q_g(t)\,dt .
$$

$E_r$는 recipe별 플라즈마 노출시간[s], $Q_g$[standard cm³/min]와 $dt$[min]를 쓰면 $G_g$는 기준 상태의 기체 체적[standard cm³]이다. $G_g$는 챔버 벽면에 도달한 라디칼 플럭스가 아니다. $N_{\rm wafer}$는 이력이 초기화된 마지막 지정 사건부터의 처리 웨이퍼 개수, $t_{\rm idle}$[s]는 직전 플라즈마 OFF 이후 시간이다. dry clean은 $E_r$와 physical wall state 전이를 기록하며, maintenance cycle counter는 별도 규칙으로 reset한다.

물리 상태가 아직 교정되지 않은 경우 M-count (wafer count), M-dose (RF-on time와 gas volume), M-wall (연속 상태)를 구분한다. 개수나 RF 시간 기준 운용은 공개 SOP에서 확인되지만 이들이 벽의 절대 물성을 측정하는 것은 아니다. 근거: https://www.nanofab.utah.edu/assets/svn/__svn__/public/documents/Microfab-Etching/Oxford%20100%20ICP%20DRIE/Oxford%20ICP%202-step%20DRIE%20SOP.pdf ; https://patents.google.com/patent/US6267121B1/en .

### 5.4 독립 계수 측정 및 현장 대리량의 한계

| 계수 | 독립 측정 계획(제안) 및 단위 | 공개 현장 수치의 상태 |
|---|---|---|
| $v_r^+$, $v_r^-$ | 대표 위치별 벽 쿠폰의 식각/증착 전후 막 두께와 실제 노출시간; $v=\Delta h/\Delta t$[nm/s]. 제거와 증착을 별도 실험 | 해당 장비·표면·레시피에 사용할 직접 독립 계수: not found. 벽 재질/잔류 확인의 시드 근거 https://doi.org/10.1016/j.tsf.2006.10.025 |
| $k_r^++k_r^-$ | 직접 피복 관측을 시간별로 취득하여 $\ln |(\theta(t)-\theta_\infty)/(\theta(0)-\theta_\infty)|=-t/\tau$ 기울기 측정 | 상용 챔버의 직접 피복 시계열과 $\tau$ 수치: not found. OES plateau는 간접 관측 https://patents.google.com/patent/US20040008336A1/en |
| $k_r^+,k_r^-$ 각각 | 직접 $\theta_\infty$와 $\tau$가 있으면 $k^+=\theta_\infty/\tau$, $k^-=(1-\theta_\infty)/\tau$[s⁻¹] | OES만으로 분리 식별 불가. 표준 공통 범위 not found |
| $C_T,G_T$ | 승인된 가열/냉각 시험에서 입력 및 실제 부품 온도 시간응답; $\tau_T=C_T/G_T$[s] | 특정 온도 설정과 재기동 실험은 있으나 독립 $C_T,G_T$ 수치 not found. https://patents.google.com/patent/US7313451B2/en ; https://patents.google.com/patent/US20240379343A1/en |
| $k_w,w_\infty$ | 정비 유형별 표준 probe와 독립 수분 계측을 연계해 이완을 보정 | OH의 순차 추세 및 부품별 안정값 차이 공개, 원시 OH 및 절대 벽 수분 계수 not found. https://patents.google.com/patent/US20200176233A1/en |
| $\mathbf b_{r,c}$ | 독립적으로 준비한 벽 상태와 동일 웨이퍼 stack/recipe에서 pre/post 두께·CD 측정 | 특정 Br 상대 신호, SiClₓ OES 추세는 실험 근거이나 출력 계수의 공통 범위 not found. https://patents.google.com/patent/US7067432B2/en ; https://patents.google.com/patent/US6267121B1/en |

계수의 측정용 교정 데이터와 적합에 사용한 생산 시퀀스를 구분한다. 직접 관측이 없는 모델에서는 추정된 시간상수를 'effective OES relaxation'처럼 정의하고 wall coverage coefficient로 승격하지 않는다. 불확도 판정의 일반 근거: https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/90054.html .

## 6. 신규 산업 사례: 공개 수치 및 시퀀스 실험

아래는 기존 보고서가 사용하지 않은 특허/벤더 운영 사례를 중심으로 정리했다. 특허는 산업 기술의 1차 공개 설명이지만, 청구된 성능과 실측된 결과, 전 업계 채택 여부를 각각 구분한다.

### 6.1 TSMC: 고밀도 식각기의 기존 12장 vs 개선 1장

C.-H. Huang, M.-S. Yen, S.-F. Chen, W.-H. Tang, P.-H. Chen (2001), TSMC, US6267121B1, *Process to season and determine condition of a high density plasma etcher*, 미국 특허, Table I, Figs. 2–4. https://patents.google.com/patent/US6267121B1/en .

[특허-관측/제안] 기존 Cl₂/HBr/He–O₂ 조합 3단계의 처리시간 40+40+60=140 s/wafer, 12장으로 최소 28 min을 보고한다. 시즈닝 중 SiClₓ 280.4/282 nm 및 Si 288 nm 부근 강도가 증가하여 12번째 무렵 안정된다고 기술한다. 개선 방식은 blank Si 1장에 다른 RF 조건을 사용하여 종래 방식의 포화 스펙트럼에 접근했다고 보고한다. 제시된 개선 시즈닝 시간은 60~140 s이다. 출처: 위 특허 본문 및 Figs. 2–4.

[산술/제안] 해당 비교를 운영 시뮬레이션 예제로 변환하면 기존 플라즈마 처리시간은 $12\times140=1680$ s, 개선 실시예의 제시 시간은 60~140 s이다. 이 차이는 로딩, 대기, 진공 안정화, 세정 및 qualification을 제외한 비교이며 실제 총 다운타임의 절감 보증치가 아니다. OES 정상값이 같은 것이 모든 제품 CD/균일도와 동일하다는 실증 원자료: not found.

### 6.2 Applied Materials: 화학 종류에 따라 동일한 진단의 응답이 달라진다

S. Xu, T. Lill (2006), Applied Materials, US7067432B2, *Methodology for in-situ and real-time chamber condition monitoring and process recovery during plasma processing*, 미국 특허, Fig. 2. https://patents.google.com/patent/US7067432B2/en .

[특허-관측] HBr 기반 진단 플라즈마에 Ar 7%를 넣어 상대 Br 라디칼 신호를 비교한 그림이다. 특허 본문에 명시된 순서를 숫자로 전사한다. 값은 약값이며 절대 number density[m⁻³]가 아니다.

| 순서 | 벽 상태를 바꾼 사건 | 상대 Br 지표(특허의 임의 단위) | 그림 위치 |
|---|---|---:|---|
| 1 | SiOₓ 피복 | 11 | bar 210 |
| 2 | CF₄/O₂ 세정 | 2 | bar 220 |
| 3 | fluorocarbon ARC 식각으로 polymer 축적 | 1 | bar 230 |
| 4 | O₂ 세정 | 2 | bar 240 |
| 5 | 다시 시즈닝 | 10 | bar 250 |
| 6 | 다시 fluorocarbon ARC 식각 | 1 | bar 260 |

전체 표 출처: https://patents.google.com/patent/US7067432B2/en .

[산술] 동일 그림 기준 11/2=5.5, 10/1=10이다. 두 숫자는 같은 probe의 상대 신호 차이를 나타내며 식각률이 각각 5.5배 또는 10배 변했다는 뜻이 아니다. Fig. 2의 값은 steady state의 종류별 상대값을 구별하는 구조 검증에 이용할 수 있으나 각 구간 실제 처리시간과 wafer별 동역학 원자료는 not found. 이 값으로 $k^\pm$나 $\tau$를 숫자로 채우지 않는다.

[제안] 이 그림은 독립 recipe-switch의 정성적 테스트로 매우 유용하다. 동일 probe 조건 아래 clean과 fluorocarbon 피복을 구별하고, SiOₓ 관련 시즈닝 후 큰 신호의 재현을 예측할 수 있는지 본다. 여섯 값 전부로 모델을 fitting하고 같은 여섯 값의 RMSE를 검증값이라고 보고하는 것은 금지한다.

### 6.3 Tokyo Electron: OES를 시즈닝 종료 신호로 사용

H. Yue, J. Shriner, H. A. Lam (2004), Tokyo Electron, US20040008336A1 및 US6825920B2, *Method and system of determining chamber seasoning condition by optical emission*, 미국 특허 공개/등록, Figs. 6–7. https://patents.google.com/patent/US20040008336A1/en ; https://patents.google.com/patent/US6825920B2/en .

[특허-관측] clean 직후 25 substrate run을 대상으로 한 OES 실험이다. 1분 식각 동안 3 s 간격으로 20개 스펙트럼을 평균했다. 254.21, 389.88, 519.17 nm 신호는 감소 후 약 15~25번째에 평탄화하며, 발명자는 특정 신호 기준에서 약 15~20 run에 시즈닝 완료를 판단한다. 다변량 예의 행렬은 25×1024이다. 출처: 위 공개 특허 [0045]~[0049], Figs. 6–7.

[제안] 이 자료는 단일 파장 기준 또는 PCA 기반 종료 판정의 검증 후보이며, 피복률의 절대 측정이나 모든 recipe에서 15~20장 완료 보증이 아니다. 실제 intensity CSV, wafer material/chemistry 전체 실행 기록, 독립 recipe-switch output data 및 proprietary PCA code: not found.

### 6.4 시즈닝과 열 효과를 분리한 산업 특허

N. Takayama, B. Wang, S. Harada (2007), US7313451B2, *Plasma processing method, detecting method of completion of seasoning, plasma processing apparatus and storage medium*, 미국 특허, Figs. 2A–6B. https://patents.google.com/patent/US7313451B2/en ; 일본 대응 공개본 https://patents.google.com/patent/JP4173311B2/en .

[특허-관측] 첫날 dummy bare Si 130장을 처리하고 정지/냉각 뒤 다음날 다시 30장을 처리하는 예가 있다. 300 mm CCP, C₅F₈/Ar/O₂ 29/750/47 sccm, 압력 25 mTorr, 하부 2 MHz 3800 W, 상부 60 MHz 3300 W의 특정 운전점이다. 하루 구분과 웨이퍼 내 반복 측정(18회, 총 160장 기준 축 2880)을 이용해 온도에 의한 신호 변동과 seasoning 신호를 분리하는 PCA 방법을 제안한다. 출처: 위 특허 processing conditions 및 Figs. 2–6 설명.

[제안] AMS에서 첫 주성분이 크다고 해서 wall chemistry 원인으로 확정하지 않는다. 반드시 냉각/재기동을 독립 시험하고, 온도 예측 잔차와 표면 기억을 별도로 평가한다. 독립 온도 센서 원시 CSV 및 PCA 학습 행렬: not found. 160장이라는 숫자를 일반 시즈닝 요구 장수로 등록하지 않는다.

### 6.5 Applied Materials: PM 이후 OH 및 F, 신품과 재사용 부품

T.-Y. Hsieh, S. R. Kurakula (2020), Applied Materials, US20200176233A1, *In-situ real-time plasma chamber condition monitoring*, 미국 공개 특허(등록 US10854433B2), Fig. 3. https://patents.google.com/patent/US20200176233A1/en .

[특허-관측/제안] 25장의 시즈닝 과정에서 신품과 세정 후 기존 부품의 OH 추세와 안정 상태가 다르다고 설명한다. F 관련 신호도 부품 조건에 따라 달라질 수 있으며, OH/F를 확인하고 나서 qualification을 실시하는 흐름을 제안한다. 출처: 위 특허 Fig. 3 및 block 208.

[제안] 습식 세정, 부품 재사용, 부품 교환의 initial_state_distribution을 나눈다. 새 부품을 clean old 부품의 상태로 초기화하지 않는다. OH 절대 농도, 표면 수분량, 반복 수율 통계, qualification 시간 절감의 원자료: not found.

### 6.6 Applied Materials: 최근 공개 사례의 첫 웨이퍼 효과

Y. Gao, M. S. Jackson, D. T. Or, C.-C. Wang, L. Zhang (2024), Applied Materials, US20240379343A1, *Mitigation of first wafer effect*, 미국 공개 특허, operation 150. https://patents.google.com/patent/US20240379343A1/en .

[특허-관측/제안] NF₃/NH₃를 사용하는 native oxide 제거 공정의 사례를 포함하며, 세정 중 wafer support 온도가 약 30°C인 경우 다음 wafer의 식각량 감소가 나타나고 더 높은 온도에서 첫 웨이퍼 효과가 나타나지 않는다고 기술한다. 제안 온도 범위 40~100°C와 90°C 실시예를 명시한다. 출처: 위 특허 description, operation 150. 해당 범위는 다른 ICP/CCP/DRIE 장비의 유효 운전범위나 실제 적용 권장값이 아니다.

[제안] 벽 피복률만으로 설명하는 모델과 support temperature/잔류 상태를 추가한 모델을 비교해야 한다. 온도 상승의 성공 주장에 대한 wafer별 etch amount nm, 표준편차, 별도의 장기 검증 데이터: not found.

### 6.7 Applied Materials: particle qualification은 식각률과 독립이다

Y. D. Ko, S. J. Oh, C. O. Jung, J. Hwang (2003), Applied Materials, US20030008517A1, *Method of reducing particulates in a plasma etch chamber during a metal etch process*, 미국 공개 특허, Fig. 6, [0055]–[0061]. https://patents.google.com/patent/US20030008517A1/en .

[특허-관측] Ir 금속 식각 DPS 챔버에서 모니터 파티클 20개/wafer를 관리 기준으로 둔 사례다. 첫 시즈닝 뒤 10개 미만, 추가 처리 중 26 및 43개, 다시 시즈닝 후 20개 미만, 뒤의 wet clean 및 시즈닝 뒤 15개라고 보고한다. 출처: 위 특허 Fig. 6 본문. 측정기 입자 크기/검출 효율을 포함한 독립 원자료와 해당 기준이 다른 금속/제품에도 적용되는지: not found.

[제안] 벽의 입자 부착·박리 위험과 정상 식각률을 별도 출력으로 유지한다. threshold 20을 모든 설비의 defect spec으로 쓰지 않는다. 해당 실험의 가스 조합은 BCl₃/HBr/CF₄/Ar이므로 fluorocarbon dielectric 식각으로 직접 이전하지 않는다.

### 6.8 Lam Research: WAC 자체가 잔류와 부품 수명에 영향을 준다는 공개 사례

H. Singh, J. E. Daugherty, S. J. Ullal (2003), Lam Research, US20030005943A1, *High pressure wafer-less auto clean for etch applications*, 미국 특허 출원공개. https://patents.google.com/patent/US20030005943A1/en .

[특허-제안] 반복 세정에서 생기는 잔류 및 CD/etch-rate/profile drift 문제에 대해 세정 조건과 이온 에너지를 조절하는 방법을 제시한다. 공개 기록상 미국 출원은 abandoned로 표시된다. 이 상태는 기술의 참/거짓이나 다른 국가 권리 상태의 판정 근거가 아니고, 현재 제품 채택의 증거도 아니다. 시드 논문의 F계 잔류 문제와 연결하되 독립 공개 성능 수치로 세지 않는다. 출처: 위 특허 및 https://doi.org/10.1016/j.tsf.2006.10.025 .

### 6.9 사례별 적용 범위 요약

| 공개 사례 | 직접 확인되는 적용 범위 | 전이 금지 |
|---|---|---|
| TSMC 2001 | 고밀도 etcher의 Cl계/Si 더미 및 SiClₓ 진단 | 다른 화학의 dummy count, 물리 $\tau$ | 
| AMAT 2006 | HBr/Ar 기준 probe 및 SiOₓ/CF polymer 상태 비교 | 상대 Br 숫자를 절대 밀도나 etch rate 배수로 전환 |
| TEL 2004 | 특정 OES 신호와 25-run 실험 | 파장/장수의 모든 chamber 공통 적용 |
| Takayama 등 2007 | 지정 CCP 300 mm C₅F₈/Ar/O₂ 냉각 재기동 실험 | 온도와 화학의 보편 PCA score |
| AMAT 2020 | 신품/세정 부품, OH/F 상태 비교 | PM 초기값 단일화 |
| AMAT 2024 | native oxide 관련 NF₃/NH₃ 및 support thermal 조건 | 모든 식각의 40~100°C 유효 범위 가정 |
| AMAT 2003 | Ir 금속 식각 particle monitor | 20 counts/wafer를 공통 결함 사양으로 채택 |

각 행의 원문 URL, 순서대로: https://patents.google.com/patent/US6267121B1/en ; https://patents.google.com/patent/US7067432B2/en ; https://patents.google.com/patent/US20040008336A1/en ; https://patents.google.com/patent/US7313451B2/en ; https://patents.google.com/patent/US20200176233A1/en ; https://patents.google.com/patent/US20240379343A1/en ; https://patents.google.com/patent/US20030008517A1/en .

## 7. 공개 데이터·그림·소스 코드의 재사용 판정

| 후보 | 공개로 확보 가능한 것 | raw data/code/검증 가능성 | 출처 URL |
|---|---|---|---|
| AMAT 2006 Fig. 2 | 본문에서 읽을 수 있는 6개의 상대 Br 근사값 및 상태 순서 | 상태별 관측회귀 구조 시험 가능. 시간당 rate, raw OES, 실행 코드 not found | https://patents.google.com/patent/US7067432B2/en |
| TSMC 2001 Table I, Figs. 2–4 | 종래·제안 공정 흐름, 종료시간/wafer 수 비교, 스펙트럼 그림 | wafer별 raw spectrum 및 CD 파일 not found | https://patents.google.com/patent/US6267121B1/en |
| TEL 2004 Figs. 6–7 | 25-run, 파장 및 평탄화 추세, PCA 절차 설명 | 25×1024 원 배열 및 재현 코드 not found | https://patents.google.com/patent/US20040008336A1/en |
| Takayama 등 2007 Figs. 2–6 | 2일 냉각/재기동 사례와 PCA score 그림 | raw 297 wavelength/18 measurement 배열, 정확한 온도 데이터 및 코드 not found | https://patents.google.com/patent/US7313451B2/en |
| AMAT 2020 Fig. 3 | 신품/재사용 부품에 따른 OH 추세 | 실제 chamber timestamp, OH intensity 및 F paired 원자료 not found | https://patents.google.com/patent/US20200176233A1/en |
| AMAT 2003 Fig. 6 | 이벤트 순서, 입자 개수 일부 | 검출 원시 파일, wafer ID별 전체 시계열 not found | https://patents.google.com/patent/US20030008517A1/en |
| BOSCH plasma etch dataset (기존 조사 참조) | Sayyed, Seifert, Zieger, Schwarzenberg, Deshmukh, Haase, Langer (2025), Zenodo, 공개 conditioning DOE 및 공정/계측 데이터 후보 | 기존 보고서가 이미 등록했으므로 새 데이터로 세지 않음. 이번 조사에서 실제 파일 다운로드/피팅하지 않음 | https://zenodo.org/records/17122442 ; https://doi.org/10.5281/zenodo.17122442 |

추가 산업 벤더의 완전한 clean-to-steady + 독립 A→B/B→A recipe-switch + 벽 피복 직접 측정 + wafer 품질 정답 + 운영 로그/코드의 공개 묶음: **not found**. 특허 문서의 공개는 그 내부 실험 원자료와 알고리즘의 오픈소스 라이선스를 뜻하지 않는다. 정확한 좌표가 없는 그래프는 본문 수치 외에 가상의 숫자를 만들지 않는다.

[제안] 연구 라이브러리에 figure_only, text_transcribed, raw_downloaded, raw_validated, independently_reproduced 등 검증 상태를 두고 각각의 근거를 저장한다. 본문 근사값은 측정 원자료와 분리하며 그래프 디지타이징을 별도로 하게 되면 그림 번호, 축, 픽셀 변환, 판독 오차, 원본 URL을 남긴다.

## 8. 실제 검증 및 AMS 활용 계약

### 8.1 종료 판정: plateau, 정상대역, 독립 제품 판정

[특허-제안] TEL은 광신호의 크기나 run-to-run 기울기를 사용해 시즈닝 완료를 판정하는 방법을 공개했다. Applied Materials는 OH/F 적정 신호 뒤 별도 qualification을 실시한다. 출처: https://patents.google.com/patent/US20040008336A1/en ; https://patents.google.com/patent/US20200176233A1/en .

[제안] 동일 recipe의 기준 probe에서 wafer별 $z_n$을 얻고 최근 $L$장에 대해 회귀 기울기

$$
s_n={\sum_{i=n-L+1}^n(i-\bar i)(z_i-\bar z)\over \sum_{i=n-L+1}^n(i-\bar i)^2}
$$

를 구한다. $\bar i,\bar z$는 해당 창의 평균, $L$은 사전 선언된 유효 관측 장수, $s_n$의 단위는 z 단위/wafer. 비정상 누락 창은 단순 압축하여 새 시간 간격을 만들지 않는다. 시간이 다른 공정에서는 순번 대신 누적 RF-on 시간[s]을 써서 기울기를 z/s로 정의한다.

$$
{\rm DiagnosticStable}_n=
\mathbf 1\{|s_n|\leq s_{\max},\quad
z_{\min}\leq z_n\leq z_{\max},\quad {\rm DataOK}_n\}.
$$

$z_{\min},z_{\max},s_{\max},L$은 해당 chamber/recipe/probe/PM 종류에서 독립적으로 정한다. 안정된 잘못된 상태도 있으므로 plateau 조건만으로는 통과하지 않는다. 공통 임계값: not found.

공정 품질 모니터의 EWMA는 NIST 방식과 같이

$$
m_n=\lambda e_n+(1-\lambda)m_{n-1},\quad
s_m^2\approx s_e^2{\lambda\over 2-\lambda},\quad
UCL/LCL=\mu_e\pm k s_m
$$

로 설정할 수 있다. $e_n$는 독립 안정 기준 잔차(예: nm), $m_n$은 EWMA, $\lambda\in(0,1]$은 무차원 가중치, $s_e$는 안정 기준 표준편차, $k$는 관리 한계 배수. 분산식은 독립 정상 기준의 장기 근사이며 초기구간·자기상관·비정상 분포에는 별도 교정이 필요하다. NIST: https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm . $\lambda$는 통계적 smoothing factor이지 벽 피복 물리 이완계수가 아니다.

최종 생산 투입 가능 조건의 프로젝트 제안:

$$
{\rm Release}={\rm DiagnosticStable}\land{\rm QualificationPass}
\land{\rm EquipmentReady}\land{\rm InDomain}.
$$

QualificationPass는 승인된 규격의 모니터 검사 결과다. 예측 자체로 qualification을 생략하려면 그 별도 운영 변경을 승인해야 한다. 식과 규칙은 신규 설계이며 보편적인 SEMI 규정으로 제시하는 것이 아니다.

### 8.2 clean→steady 학습 및 독립 레시피 전환 시험

| 단계 | 기록/실험 | 합격 또는 보류 조건 |
|---|---|---|
| T0 계측 능력 | 동일 monitor wafer 반복 측정, 두께/CD/파티클 계측기 교정, sensor data quality, 시계 동기 | 불확도가 품질 목표에 비해 너무 크면 학습 전 보류. https://www.iso.org/standard/89276.html ; https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object |
| T1 독립 계수 | 쿠폰/정비 기록/표준 probe, 온도 ON/OFF, A 및 B의 안정 POR 반응 | 독립 확인된 계수/추정값 분리. https://doi.org/10.1016/j.tsf.2006.10.025 ; https://patents.google.com/patent/US7313451B2/en |
| T2 훈련 | clean→A→…→steady, 실제 recipe step과 wafer 순번, prior probe, 제품 계측 | 한 clean cycle 전체를 훈련에 사용하고 $\mathbf x$ 초기화/계수/허용 범위를 동결. https://patents.google.com/patent/US20040008336A1/en |
| V1 재현 | 독립 PM→A→steady, 같은 chamber와 부품 구성 | 훈련에 없던 cycle 재현 |
| V2 전환 | 안정 A→B, 다른 날 별도 실행; B의 독립 계수와 POR는 사전 확보 | 전환 뒤 첫 제품들의 사전 예측, 재시즈닝 없는 비교는 승인 범위 내에서만. https://patents.google.com/patent/US7067432B2/en |
| V3 역전환 | 안정 B→A, 별도 cycle; 다른 switch 순서 | 조성별 기억의 방향 및 회복 확인 |
| V4 열/idle | 안정 A→냉각/idle→A, 정상 화학 상태와 비교 | 화학 상태만의 모델과 열 포함 모델 비교. https://patents.google.com/patent/US7313451B2/en |
| V5 부품 변화 | 승인된 별도 wet clean, new kit vs cleaned kit | 별도 parameter family 또는 OOD, 자동 계수 공유 금지. https://patents.google.com/patent/US20200176233A1/en |

T0–V5는 제안한 실험이며 실제 실행 결과가 아니다. 한 번의 A 시퀀스만으로 관측하지 않은 B의 신규 동역학 계수를 고유하게 결정할 수 없다. B 계수 또는 B의 기준 응답이 독립적으로 없으면 V2/V3의 정량 예측은 not found/미검증으로 남긴다. 공개 AMAT Fig. 2의 6점은 전환의 순서/관측 방향 점검에 적합하지만 시간계수 독립 예측에는 불충분하다.

### 8.3 무기억 모델 반증 및 현장 기준 비교

[제안] 비교군:
- M0: 동일 현재 recipe/material/사전에 확보된 현재 온도 및 공통 입력. 벽 이력 없음.
- M-count: 현재 입력 + wafer count/누적 노출/idle 등 운영 이력.
- M-VM: 과거 가용 센서와 통계적 지표, latent physical wall state 없음.
- M-wall: 지속 피복/잔류/열 및 필요한 관측 모델.
- M-wall+observer: 직전 센서로 상태를 보정한 팔. 순수 사전 예측과 별도 채점.

M0와 M-wall을 비교할 때 M-wall만 다음 생산 wafer의 OES 또는 이후 metrology를 사용하지 못하게 한다. 같은 시점에서 이용 가능한 입력과 예측 목표를 고정하고, 시간순서가 있는 독립 clean/recipe transition cycle을 통째로 분리한다. 이 설계의 현장 근거는 단계/trace 문맥 표준 및 실제 전환 관측이다: https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://patents.google.com/patent/US7067432B2/en .

지표:

$$
e_{j,n}=y_{j,n}-\hat y_{j,n},\quad
{\rm RMSE}=\sqrt{{1\over N}\sum_{j,n}e_{j,n}^2},\quad
B_n={1\over J_n}\sum_{j}e_{j,n}.
$$

$j$는 독립 전환 cycle, $n$은 해당 전환 후 실제 처리된 생산 웨이퍼 순번(더미와 구별), $N$은 해당 지표의 실측·예측이 모두 있는 전체 평가 wafer 수, $J_n$은 n번째 생산 wafer에 대한 평가 가능한 독립 cycle 수. 모든 모델의 동일 대상에서 비교하고 결측 사유를 기록한다.

$$
F_j=\bar y_{j,\text{first }K}-\bar y_{j,\text{steady}},\quad
E_{{\rm FW},j}=F_j-\hat F_j,\quad
D_j={1\over N_j}\sum_{n\in j}(e_{0,j,n}^2-e_{wall,j,n}^2).
$$

$K$는 사전 선언한 초기 생산 wafer 수, $\hat F$는 동일 두 구간의 예측 차, $D_j$는 cycle 내 제곱오차 개선량(예: nm²), $N_j$는 해당 cycle의 공통 평가 wafer 수이다. 첫 웨이퍼 자체 효과와 최초 K장의 누적 효과를 모두 기록한다. 허용차, 신뢰구간, 시험 cycle 수는 제품 위험과 측정 반복성에 맞춰 사전 합의한다(보편 값 not found).

M0 반증: 동일 현재 입력에도 반복 독립 cycle에서 초기 $B_n$ 또는 $E_{\rm FW}$의 체계적 편향이 의미 있는 품질 허용차를 초과하고, cycle 단위 불확도 구간이 영편향 가설과 양립하지 않을 때 해당 적용 범위에서 M0를 기각한다. 단순 연속 wafer를 독립 표본으로 보지 않는다. M-wall 채택은 별개로, 독립 시험에서 초기 오차가 작아지고 정상 구간 성능도 유지되며 측정/운용 불확도가 교정돼야 한다. 열, 부품 차이, wafer 종류와 센서 오류를 통제하지 못하면 wall chemistry의 인과 기여 판정을 유보한다. 출처가 뒷받침하는 경쟁 원인: https://patents.google.com/patent/US7313451B2/en ; https://patents.google.com/patent/US20200176233A1/en ; https://patents.google.com/patent/US20240379343A1/en . 이 통계적 반증식은 프로젝트 제안이다.

### 8.4 제조 시뮬레이터의 운영 지표와 비용

[제안] SEMI E10/E79의 장비 성과 측정 방향을 참고하되 다음은 TAKT 자체 지표이며 정식 E10/E79 산식으로 주장하지 않는다. 근거: https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics .

$$
t_{\rm return}=t_{\rm release}-t_{\rm PM\ start},\quad
U_{\rm qual}={N_{\rm qual,pass}\over N_{\rm qual,attempt}},\quad
TH_{\rm good}={N_{\rm good}\over t_{\rm observed}/3600}.
$$

$t_{\rm return}$[s]는 해당 PM 시작에서 승인까지 경과 시간(관측 종료까지 미승인은 open/censored 처리), $U_{\rm qual}$은 qualification 시도 수를 분모로 한 성공 비율, $TH_{\rm good}$[wafer/h]는 관측시간 내 적합 생산 wafer 수를 해당 전체 관측시간[h]으로 나눈 값이다. 분모가 0인 경우 undefined. 더미, monitor wafer, 생산 wafer는 서로 다른 수량으로 집계한다.

$$
C_{\rm conditioning}=c_t t_{\rm occupied}+c_dN_{\rm dummy}
+c_qN_{\rm qual}+\sum_g c_gG_g+C_{\rm scrap}.
$$

$c_t$[cost/s]는 지정 장비 점유시간 단가, $c_d,c_q$[cost/wafer]는 더미/검증 wafer 단가, $c_g$[cost/standard cm³]는 가스 단가, $C_{\rm scrap}$은 사전에 정의한 해당 episode 내 불합격 생산품 비용. 중복된 시간/재료비를 계상하지 않는다. 현장 장비별 단가 및 실제 기회비용 not found. 동일 공정 품질 범위에서 fixed dummy count와 adaptive endpoint 정책을 비교할 때, 미승인 상태에서 조기에 생산하는 정책을 저비용 성공으로 계산하지 않는다. 시즈닝/qualification 시간의 운영 부담에 대한 사례: https://patents.google.com/patent/US6267121B1/en ; https://patents.google.com/patent/US20200176233A1/en .

## 9. 공통 엔진 연결 및 운영 승인 단계

기존 일반 보고서가 정의한 상태 저장/복원 구조는 재사용하고 이번에는 실제 장비 이력 인터페이스와 데이터의 가용 시점을 강화한다. 아래는 내부 구현 제안이다.

~~~yaml
chamber_state:
  chamber_id: required
  hardware_generation: required
  maintenance_episode_id: required
  model_version: required
  wall_state: [coverage, film_inventory, moisture_proxy]
  thermal_state: component_specific
  observability_status: measured_or_inferred_or_unknown
  calibration_domain: chamber_recipe_material_version
  last_event_time: required
  readiness:
    diagnostic_status: unknown
    qualification_status: pending
    production_release: false
    release_reason: null
event:
  event_id: required
  chamber_id: required
  process_job_id: nullable
  wafer_id: nullable
  wafer_role: production_or_dummy_or_monitor_or_none
  mode: recipe_step_or_clean_or_pm_or_idle_or_probe
  recipe_revision: nullable
  step_id: nullable
  start_time: required
  end_time: required
  acquired_time: required_for_observations
  clock_sync_status: recorded
  actual_vs_setpoint: separate
  trace_reference: nullable
  quality_flags: recorded
~~~

위 필드명은 SEMI의 실제 규격 메시지 필드명이 아니다. 모듈 단위 step tracking과 trace context, time sync, data quality의 근거는 각각 https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object ; https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality .

구현 시험(제안):

| 시험 | 통과 조건 |
|---|---|
| 모듈 경계 | 같은 장비라도 chamber ID가 다르면 벽 상태 공유 금지 |
| 이력 순서 | A→B와 B→A, clean과 dummy 순서, idle의 실제 시간을 재생 |
| 정비 | 교체한 부품만 generation 변경; 잔류 및 관측 불확도는 이유 기록 |
| 동일 입력 분할 | 일정 계수에서 step을 나눠도 적분 결과 일치 |
| snapshot | 벽/열/관측 상태와 사건 순번·계수 버전을 복원하면 같은 미래 사건에 같은 결과 |
| 누락 | 실제 센서가 없을 경우 unknown 또는 OOD; 장비 종류 평균으로 암묵 치환하지 않음 |
| 관측 가용시간 | forecast 시점 이후 도착하는 데이터 차단 |
| 생산 복귀 | 진단 안정만으로 qualification 자동 통과하지 않음 |
| 운영 비용 | dummy/qualification/clean 점유시간 및 wafer 역할 별도 기록 |
| 반증 | 독립 전환 cycle의 M0·M-count·M-VM·M-wall을 같은 예측 목표로 비교 |

AMS에는 suspected wall conditioning, thermal recovery, new kit/cleaned kit, sensor quality 등을 경쟁 원인으로 제공하되 관측 불가능한 잠재 상태를 실측 센서처럼 표시하지 않는다. 시즈닝·정비·레시피 변경 제안은 해당 승인된 레시피 범위에서만 what-if로 평가하며, 실제 설비 제어 명령을 발행하는 것이 아니다. 설계 근거: https://patents.google.com/patent/US7313451B2/en ; https://patents.google.com/patent/US20200176233A1/en ; https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface .

### 9.1 공개 근거와 실제 승인 사이의 간격

| 항목 | 증거 수준 | 라이브러리 상태 |
|---|---|---|
| 표준에 따른 recipe-step/wafer/module context | 표준 발행기관 공개 초록 | 근거 확보, 실제 장비 준수 시험 미실행 |
| 사례별 seasoning 장수, 노출시간 및 OES plateau | 산업 특허/시설 SOP | 특정 운영점 evidence; 공통 계수 불가 |
| SiOₓ/CF polymer/clean 상대 Br 변화 | 특허 Fig. 2 본문 값 | 6점 관측 사례 등록 가능, raw 및 시간계수 not found |
| 장비별 독립 물리 $k^+,k^-,v^+,v^-,C_T,G_T$ 및 오차 | not found | 측정 계획 및 prior-only로 제한 |
| 센서 신호와 실제 품질의 완전한 동시 관측 | not found | paired data 필요 |
| 산업 공개 데이터의 완전한 cross-recipe 홀드아웃 | not found | 신규 시험 필요 |
| OES/qualification의 보편 threshold 또는 승인된 표준 장수 | not found | 장비/제품별 설정 필요 |
| 실제 RMSE, first-wafer residual rejection, 파라미터 적합 및 소프트웨어 회귀 통과 | 미실행 | 검증 완료 주장 금지 |

현장 자료에 나타나는 fixed-time/wafer count, OES threshold, PCA, qualification은 모두 설명/관리/제어에 유용하지만 각각 물리 계수·관측량·품질 기준의 역할이 다르다. 이번 관점에서 가장 큰 성과는 **단일 상태 변수의 타당성 주장보다, 실제 현장 로그에 맞는 관측 가능한 사건과 독립 승인 계약을 설계하는 것**이다. 전체 report의 판정은 '현장 근거를 반영한 구현 및 검증 후보'이며, 실공정 정확도 승인으로 보지 않는다.

## 10. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것

| 변경 권고 | 근거 URL |
|---|---|
| 레시피 단계·모듈·wafer 이력을 별도 원장으로 확보하고 시계 동기/데이터 품질 기록 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object ; https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality |
| clean, seasoning, qualification, release 상태를 분리; 신품·세정 부품의 초기 상태 별도 관리 | https://patents.google.com/patent/US20200176233A1/en |
| 장수/노출시간 SOP와 물리 계수 분리, 장비별 준비 정책 설정 | https://patents.google.com/patent/US6267121B1/en ; https://wiki.nanofab.ucsb.edu/w/images/3/3a/ICP_-1_Rules_%26_Important_Notes.pdf ; https://www3.nd.edu/~dheemstr/equipment/etch_oxford/operation_manual.pdf |
| 화학별 벽 상태를 구별하는 기준 probe를 사용하고 6점 Br 순서 사례를 구조 회귀로 등록 | https://patents.google.com/patent/US7067432B2/en |
| OES 신호의 크기/기울기, 센서 품질, 독립 모니터 결과를 함께 판정 | https://patents.google.com/patent/US20040008336A1/en ; https://plasma.oxinst.com/service-support/upgrades/endpoint-detectors ; https://patents.google.com/patent/US20200176233A1/en |
| idle/온도 효과를 따로 모델링하여 화학 기억과 분리 | https://patents.google.com/patent/US7313451B2/en ; https://patents.google.com/patent/US20240379343A1/en |
| clean 자체의 잔류 및 particle 위험, 제품 식각률과 독립 평가 | https://patents.google.com/patent/US20030005943A1/en ; https://patents.google.com/patent/US20030008517A1/en ; https://doi.org/10.1016/j.tsf.2006.10.025 |
| 계측 능력·반복성·불확도를 먼저 확인하고 전환 시퀀스 단위 반증 및 M0 기각 시험 | https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/90054.html ; https://patents.google.com/patent/US7067432B2/en |
| 정비/시즈닝/qualification 생산성 비용을 별도 집계하고 미승인 생산을 성공 처리하지 않음 | https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://patents.google.com/patent/US20200176233A1/en |
