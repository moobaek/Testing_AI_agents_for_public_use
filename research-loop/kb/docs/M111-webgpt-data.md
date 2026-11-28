---
id: M111-webgpt-data
question_id: M111
domain: manufacturing-processes
source: webgpt-data
title: 부품 키트 누락과 조립 완료 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GENERAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M111 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M111 심화 연구 보고서 — 불완전 키트 조립 완료시간: 공개 데이터·벤치마크·오픈소스

조사일: 2026-11-29. 대상: TAKT의 배터리, 금속가공, 코팅 후 조립, 기계 조립 및 취급 공정. 관점: 재사용 가능 증거와 독립 검증. 기존 총론은 GitHub master의 research-loop/results/M111/webgpt.md (blob 7f895b3679eaa170647ffb651aab5dea945d70af)를 읽었다. 기존 총론의 이론·현장 수치 재서술 대신 신규 데이터 레코드, 라이선스, 원시 필드, 시험 인스턴스, 재현 코드를 중심으로 조사했다. 기존 문헌은 직접 완전/불완전 관측자료의 공개 여부 및 측정 검증 방법 확인에만 제한적으로 재사용했다.
원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M111/webgpt.md

## 0. 핵심 결과와 증거 등급

**추천: 단계별 자재 AND 게이트 + 선행공정 동기화 + 조건부 보충시간. 그러나 공개 자료만으로 누락 보충시간의 확률분포 및 실제 조립 완료시간의 정확도를 승인할 수 없다.**

이번 신규 발견 중 실용적인 우선순위는 (1) 산업 현장의 작업 시각 CSV, (2) 피킹시간·오류와 센서 및 실험 코드, (3) 부품 누락·오장착이 라벨링된 조립 영상과 공개 CAD, (4) NIST ARIAC 부족 부품 시험, (5) TU/e FAJSP 원시 문제 인스턴스와 최적화 코드다. 각 자료가 다른 출력에 대한 증거라는 점이 핵심이다. 부품이 빠진 최종 조립품의 영상, 피킹 실수, 부품 공급 자체의 부족은 동일한 사건이 아니다.

| 등급 | 정의 | 이번 자료에서 확인한 것 |
|---|---|---|
| E3 | 실제 동일 과업의 완전/불완전 키트별 주문·BOM·자원·보충 이력, 완료시각, 불확도까지 갖춘 독립 검증 자료 | not found |
| E2 | 실제 공장 또는 물리 실험의 일부 원시 관측량 | Lago Alvarez 2025의 작업시간 CSV, Knigge 2020의 피킹 데이터, IndustReal의 조립 영상 및 라벨 |
| E1 | 실제 공장 관측에 기초한 집계·변환 자료 | Schmid 2024의 생성 선행관계, 기존 보고서 Koudinova의 그림과 Ramamoorthy의 부족품 조사 |
| V0 | 합성/시뮬레이션/정해진 스케줄링 입력을 이용한 구현 확인 | ARIAC, TU/e FAJSP, SimPy, Stockpyl |
| P | 아직 측정하지 않은 제안 | 현장 독립 holdout 및 판정 계약 |

위 등급은 본 보고서의 분류이며 국제 표준이 아니다. 공개된 E2 자료의 일부 필드가 연구자의 정의에 따라 가공된 것이므로 완전한 원시 측정과 구별한다. 출처: https://zenodo.org/records/15340717 ; https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2477.4 ; https://doi.org/10.4121/b008dd74-020d-4ea4-a8ba-7bb60769d224.v2 ; https://data.mendeley.com/datasets/tsp5gfd559/1 ; https://pages.nist.gov/ARIAC_docs/en/2023.5.0/competition/challenges.html ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://simpy.readthedocs.io/en/stable/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

[확립]은 수학적 항등식 또는 명시 조건에서 실제 관측된 사실을, [관행]은 일반적 모델링 절차를, [조건부/미확립]은 현장·과업 전이가 입증되지 않은 내용을, [제안]은 새 구현 또는 시험 설계를 의미한다. not found는 이번 조사에서 확인하지 못한 것이며 전 세계에 자료가 존재하지 않는다는 뜻이 아니다. 파일 크기는 저장소 표기 기준이며 관측 개수와 다르다. 라이선스 표기가 확인되지 않는 경우 공개 열람을 자유로운 재배포로 해석하지 않았다.

## 1. (a) 재사용할 자료가 만족해야 하는 공정 경계

[제안] 관측 단위는 하나의 양품 완성 대상(job/unit)이다. 작업 요청 시점 t0부터 최종 필수 단계와 합격 확인 종료 tF까지 T=tF−t0 [s/unit]을 주 출력으로 한다. 작업자 투입부터 종료까지의 active time, 키트 준비, 주문 대기, 조립품 점유, 노동량은 독립 출력이다. 키트 준비가 완료된 시점부터만 시간을 재면 완전 키트 정책의 공정 밖 대기시간을 누락할 수 있다. 실제 산업 CSV가 어떤 구간을 재는지 확인해야 하는 이유: https://doi.org/10.12688/openreseurope.20530.1 ; https://zenodo.org/records/15340717 ; https://www.nature.com/articles/s41597-024-04165-4

| 필드군 | 최소 필드와 단위 | 측정 또는 교차 확인 |
|---|---|---|
| 주문 | job_id, BOM revision, kit_id, release_time [s], product_type | 작업지시, ERP/MES |
| 부품 수량 | SKU, stage_id, required, delivered, accepted, reserved, consumed [개] | 개수 실사, 승인 후 스캔; 잘못된 품번/품질을 제외 |
| 정상 시간 | stage_start/end [s], activity_start/end [s], worker_id | 영상/PLC/MES, 인력 노동량과 경과시간 분리 |
| 부족 | discovery_time, request_time, arrival_time, acceptance_time [s], shortage_qty [개], request_id | 정정 티켓, 입고, 검사 승인 시각 |
| 자원 | resource_id, calendar, allocation, start/end [s] | 작업자·공구·공간·설비의 점유·해제 |
| 완료 | stage_completion, quality_pass, handover_time [s], censor_time [s] | 단계 라벨·독립 검사·MES |
| 유틸리티 | timestamp [s], power [W], tool_state, air_pressure [Pa] | 계측이 있는 경우에만 연결; 보충지연의 대체 변수가 아님 |
| 계측 품질 | clock_id, resolution [s], offset [s], drift, coder agreement, missing flags | 동기화 시험, 계측기 교정, 독립 판독, 누락 감사 |

위는 데이터 계약 제안이며 특정 데이터셋에 전부 있는 필드가 아니다. 영상과 단계 완료를 분리하는 실제 예: Schoonbeek et al. 2024, WACV, https://openaccess.thecvf.com/content/WACV2024/papers/Schoonbeek_IndustReal_A_Dataset_for_Procedure_Step_Recognition_Handling_Execution_Errors_WACV_2024_paper.pdf ; 피킹 시간 및 오류 기록 예: https://b2find.eudat.eu/dataset/e9f80ef4-9376-5598-a71f-246f67ce4f88 ; 계측 불확도 기준: https://www.nist.gov/pml/nist-technical-note-1297

분모 계약:

$$
p_K=\frac{\sum_u \mathbf{1}(\sum_i m_{ui}>0)}{N_{kit}},\qquad
p_M=\frac{\sum_{u,i} m_{ui}}{\sum_{u,i} Q_{ui}},\qquad
p_E=\frac{N_{reported\,errors}}{N_{picked\,components}}.
$$

여기서 Q_ui [개]는 초기 요구량, m_ui=max(0,Q_ui−k_ui(t0)) [개]는 최초 독립 검수의 부족량, k_ui(t0) [개]는 양품으로 사용 승인되고 해당 작업품에 할당된 수량이다. p_K [kit/kit], p_M [개/개], p_E [오류 보고 건/피킹 개수]는 다른 지표다. p_E의 분자가 중복 오류 건이면 단순한 Bernoulli 확률조차 아닐 수 있다. 필요한 경우 피킹 주문행, 실제 오류, 보고 오류, 검출 오류를 각각 센다. 분모 0이나 독립 실사 없는 검출률은 NA. Fager et al. (2021), International Journal of Production Research 59(18), 5525–5539, 기존 총론에서 확인된 보고 누락 사례: https://doi.org/10.1080/00207543.2020.1785035

정상 취급시간은 활동 유형을 구분하여 H=sum_l (t_end,l−t_start,l) [person·s/kit], h=H/N_picked [person·s/개]로 저장한다. 여러 작업자가 동시에 작업할 때 H와 T를 동일하게 취급하지 않는다. 실제 작업시간 필드가 있는 자료: https://zenodo.org/records/15340717 ; https://b2find.eudat.eu/dataset/e9f80ef4-9376-5598-a71f-246f67ce4f88

## 2. 신규 공개 실측 자료

### D01. 실제 제조현장 작업 단위 시간 — AI-PRISM / Silverline

Angela Lago Alvarez (2025), Dataset of Workers Operation Durations in Assembly Tasks, Zenodo v1, DOI https://doi.org/10.5281/zenodo.15340717 ; 데이터 노트 Angela Lago Alvarez, Gulen Canbul, Oktay Gun, Engin Talas, Jose Luis Martinez Lastra (2025), Open Research Europe, https://doi.org/10.12688/openreseurope.20530.1 (확인한 게시 버전은 2025-06-18, 심사 대기 표시). 기관 기록 https://researchportal.tuni.fi/en/datasets/dataset-of-workers-operation-durations-in-assembly-tasks/

- 취득: https://zenodo.org/records/15340717 의 Download all 또는 개별 CSV. CW1–CW4.csv, MW1–MW4.csv 총 8개, 저장소 표기 파일 합계 79.0 kB. CW는 협동 작업장, MW는 수동 작업장. 실제 후드 조립 라인의 검사/청소/라벨링 관련 작업이다. 각 파일의 MD5도 레코드에 표시된다.
- 라이선스: 레코드가 Open이라고 표시되지만 이번 텍스트 접근의 Rights에는 구체 라이선스 값이 나타나지 않았다. not found. API 접근도 실패. 데이터 노트 논문 라이선스 또는 Zenodo 기본값을 파일의 라이선스로 대입하지 않는다.
- 원시 위치: CW CSV는 Units processed, Grab, R1 start/stop, Pick, R2 start/stop, End. MW CSV는 Units processed, Start, End. 시각 hh:mm:ss, 세션 시작 기준. 출처 https://ore.eu/article/view/962?tab=metrics ; https://zenodo.org/records/15340717
- 검증: MW의 T_unit=End−Start [s/unit]을 정상 작업 시간분포 후보로, CW의 Grab→R1→Pick→R2→End를 인간/로봇 순차-동기화 입력으로 사용한다. 해당 작업이 완전 키트였다는 확인 필드가 없으므로 'complete-kit control'로 승격하지 않는다. 숙련된 수동 작업과 초기 협동작업 노출을 단순 공법 인과효과로 해석하지 않는다(데이터 노트의 조건).
- 원시행 실측 수치: 파일 다운로드 링크 https://zenodo.org/records/15340717/files/MW1.csv?download=1 를 직접 열었지만 HTTP 429. 실제 행수, 평균, 최소/최대, 오류/빈 값 분포를 계산하지 못했다: not found. 장치 교정 및 표준불확도: not found. hh:mm:ss 형식이 1 s 교정 정확도를 보장하지 않는다.
- 알려진 한계: SKU, 초기 완전도, 자재 보충 요청/입고, 부족 라벨 및 에너지 기록이 문서화된 시간 필드에 없다. 공장 전체 조립시간, 부족 원인, 단위 누락 정정시간을 검증하지 못한다. 데이터 노트의 본문 직접 열기는 캐시 오류였으므로 검색 인덱스의 작성자·필드 설명과 Zenodo 원본 레코드를 이용했다.

**판정:** E2 정상 작업 시간 보정/독립 검증의 1순위(라이선스 확인 후). 공개된 정상 시간 원자료 후보를 확보했다는 의미이지 계수를 산출하거나 실측 검증을 실행한 것은 아니다.

### D02. 피킹 실험 원시 기록 + 실험 계측기 코드 — TU Darmstadt

Jan-Karl Knigge (2020), Virtual Reality in Manual Order Picking — Results of the experimental study, TUdatalib; Knigge (2021), Virtual Reality in Manual Order Picking: Using Head-Mounted Devices for Planning and Training, Springer, https://doi.org/10.1007/978-3-658-34704-8 . 실제 랙과 HTC Vive의 가상 랙을 비교한 연구. 실험 설명에는 참가자 112명 및 전문 피커 10명이 언급되며 이를 서로 독립인 122명의 동일 실험 참가자로 임의 합산하지 않는다. https://tudatalib.ulb.tu-darmstadt.de/items/d8365d52-ff92-4155-845f-420ddd262280

| 패키지 | 취득 URL | 라이선스 | 규모/내용 |
|---|---|---|---|
| 원시 실험 | https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2477.4 ; https://b2find.eudat.eu/dataset/e9f80ef4-9376-5598-a71f-246f67ce4f88 | CC BY 4.0 (연계 메타데이터) | 286.54 KB, 1.47 MB, 5.43 KB, 10.6 KB, 4.82 KB, 112.81 MB로 표기된 ZIP/CSV/TXT; 주문 완료시간, 기록 오류, 떨어뜨린 물품, 설문, IR 센서 상호작용 시각 |
| 계측/VR 코드 | https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2480 ; https://b2find.eudat.eu/dataset/d4e87d0a-8429-5c38-a0f8-f7cd9c5a3e8e | MIT (연계 메타데이터) | 주문 지시·수동 오류기록 및 시간 측정 도구, Raspberry Pi/Python IR 센서 제어, Unity 모델; 총 바이트 not found |
| 통계 재현 | https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2479.3 ; https://b2find.eudat.eu/dataset/a5727278-31ed-5a01-88aa-362fd1dc51fc | CC BY 4.0 (연계 메타데이터) | R 3.6.1, RStudio 1.2.1335에 사용한 분석 코드; 용량 not found |

[제안] 주문 완료시간과 오류 발생을 주문/참가자별로 결합 가능하면, 같은 랙·주문 난이도에서 오류 동반/비동반 취급시간의 조건부 분포를 추정한다. IR 센서 시각의 차이는 접근·상호작용 구간의 대용 측정으로 별도 취급한다. IR 센서 감지 이벤트가 피킹 성공이나 정상품 입고를 확증하지는 않는다. 동일 참가자의 반복 주문은 참가자 단위로 분리한다.

알려진 측정 한계: 오류 등록은 수동이고 센서는 랙과의 상호작용을 관측한다. 실제 누락 부품의 독립 사후 실사 및 조립 소비·보충 완료와의 연결은 not found. 실제/VR 혼합은 도메인 차이를 만들며 물리적 취급시간을 VR 시간으로 대체하지 않는다. 실험 논문의 요약은 VR과 현실에서의 적용 범위를 제한한다. https://link.springer.com/book/10.1007/978-3-658-34704-8

이번 웹에서 원본 handle 및 B2FIND 직접 열기는 접근/캐시 오류가 발생했다. 저자·저장소 제공 검색 메타데이터 및 기관의 연구 설명까지만 확인했고 원시 ZIP, 행별 오류 정의, 교정 불확도, 오차 수치 및 코드 실행 결과는 not found. 통계 코드가 참조하는 raw handle 버전이 2477.2로 표시되므로 2477.4와 파일/변수 호환성을 확인하고 버전을 고정해야 한다. 단순 최신 다운로드로 재현을 선언하지 않는다.

**판정:** E2 후보. 공개 실험 계측 코드를 조사한 후 피킹 오류 수집기를 개선하는 데 유용하나 본 조사에서 실제 키트 누락확률이나 복구 리드타임 추정값을 얻지는 못했다.

### D03. 산업 유사 조립 누락·오장착 라벨 및 복제 가능한 물리 지그 — IndustReal

Tim J. Schoonbeek, Tim Houben, Hans Onvlee, Peter H.N. de With, Fons van der Sommen (2024), WACV pp. 4365–4374, https://doi.org/10.1109/WACV57701.2024.00431
논문 https://openaccess.thecvf.com/content/WACV2024/papers/Schoonbeek_IndustReal_A_Dataset_for_Procedure_Step_Recognition_Handling_Execution_Errors_WACV_2024_paper.pdf
데이터 https://doi.org/10.4121/b008dd74-020d-4ea4-a8ba-7bb60769d224.v2 ; https://data.4tu.nl/datasets/b008dd74-020d-4ea4-a8ba-7bb60769d224/2
코드 https://github.com/TimSchoonbeek/IndustReal ; 프로젝트 https://timschoonbeek.github.io/industreal.html

- 취득: 4TU version 2의 ZIP/TAR, 공개 GitHub PSR/AR/ASD 코드와 모델 가중치. 데이터 및 GitHub 코드 표기 Apache-2.0. 크기: CVF COVE가 77 GB로 표시(2024-01-18 프로필, v2 정확한 합계 not found); 영상 84건, 27명, 약 6시간. https://cove.thecvf.com/datasets/990 ; https://github.com/TimSchoonbeek/IndustReal
- 실제 실험 범위: 3D 프린트 조립 자동차와 유지보수, 하위 목표 사이 순서 유연성. 논문 §4.1은 36개 부품 모델을 설명한다. 프로젝트는 48가지 작업 순서를 보고한다. 논문 §4의 단계 완료 통계 724개의 올바른 단계 완료, 38개의 잘못된 단계 완료, 누락 또는 잘못 완료된 단계가 있는 영상 35/84. 이 수는 초기에 부품이 부족했던 주문 수가 아니다. 14개의 오류가 validation/test 전용이라고 프로젝트가 설명한다.
- 원시 위치: recordings/{train,val,test}/recording_x/PSR_labels.csv, PSR_labels_with_errors.csv, PSR_labels_raw.csv, AR_labels.csv, OD_labels.json; part_geometries/{fbx_files,3mf_files,overview_of_states.pdf}; train.csv, val.csv, test.csv. PSR raw 상태 −1(오완료), 0(미완료), 1(정상 완료). AR은 시작·끝 프레임. 논문 Figure 2 (p.4369)와 Eq. (8), 웹 PDF 스크린샷 직접 확인 성공.
- 계측: HoloLens 2 영상/추적 10 fps, depth/IR 5 fps(논문 §4.2). 따라서 명목 프레임 간격은 각각 0.1 s/0.2 s(산술). GitHub README에는 5 fps 프레임을 복제해 동일 프레임 수를 맞춘다고 명시되어 있다. 중복 프레임을 독립 측정으로 세지 않는다. 논문과 README의 RGB/스테레오 픽셀 해상도 표기가 서로 다르므로 실제 파일로 해상도를 점검한다. 교정된 시각 정확도, 라벨러의 시간 표준불확도, 물류 보충 시각은 not found.
- 재현 물리 지그: 데이터의 3MF를 사용하고 원저와 동일 크기/공차를 확인한다. 원저 설정은 200% 스케일, PLA, 0.3 mm 레이어, 15% triangle infill, 50 mm/s 프린트, 0.5 mm hole horizontal expansion(README/논문 §4.1). 최신 STEMFIE 모델은 데이터 수집 당시와 조금 다를 수 있다는 저자 경고가 있다. 이 값들은 프린팅 조건이지 조립 지연 계수가 아니다.
- 알려진 결함/베이스라인 실패: GitHub README가 test 03_assy_1_3에서 전방 섀시 오류와 누락된 휠 이후 단계 인식 실패, 08_assy_2_3에서 잘못된 핀을 썼음에도 정상 최종 상태로 판단한 사례를 제시한다. depth의 거리 클리핑/색상화 및 8비트 변환, 프레임 복제가 명시돼 있다. 원시 거리·실제 시간과 변환 영상이 같지 않다.
- 검증할 수 있는 것: 정상 설치 완료와 단순 집기/놓기 구분, 부품 상태 −1/0/1, 누락/오장착/후속 순서 오류, 관측된 단계 완료 시각, 영상에서 계측하는 보조 시스템. 부품을 일부러 주지 않고 별도 공급 이벤트를 기록한 현장 실험은 아니다. 영상 누락이 초기 키트 부족, 작업자 생략, 오장착, 관측 가림 중 어느 것인지는 추가 라벨 없이는 구분 불가. 35/84를 p_K로 사용하지 않는다.

[제안] 원본 제공 split을 그대로 써서 AMS 계측 모듈을 평가하되, 숨길 것은 PSR 완료 상태/시각이고 입력은 영상과 선언된 절차다. 공정 시뮬레이터에서는 영상으로 관측한 완료 상태를 독립 출력의 측정값으로 쓰고, 모델 입력에 완료 프레임 자체를 넣어 예측 성능을 평가하는 누출은 금지한다. PSR 과제의 average delay는 인식 지연이지 부족 보충 지연이 아니다. 원저 Eq.(8)은 참양성만의 평균 지연이므로 FP/FN을 따로 평가한다.

**판정:** E2 공정상태 계측·실험 지그 최우선. 공개 자료 중 실물 복제와 독립적인 부족품 실험의 연결 경로가 가장 명확하다.

### D04. 대규모 작업 오류 및 교정 행동 영상 — Assembly101

Fadime Sener, Dibyadip Chatterjee, Daniel Shelepov, Kun He, Dipika Singhania, Robert Wang, Angela Yao (2022), CVPR pp.21096–21106. https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html ; https://openaccess.thecvf.com/content/CVPR2022/papers/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.pdf

취득: https://assembly-101.github.io/ 의 Dataset/Code; 프로젝트 공지상 2026년 5월 Hugging Face로 이전. https://huggingface.co/datasets/cvml-nus/assembly101 의 메타데이터는 CC BY-NC 4.0으로 표기(직접 재열기는 HTTP 429). 사업용 게임/상용 제품에 데이터 자체를 포함하려면 별도 권한 확인 전 사용 보류. 코드 라이선스와 영상 라이선스는 별개이며 코드 개별 저장소 라이선스 not found.

규모: 4,321개 조립/분해 녹화 단위, 101개 장난감 차량, 8개 고정/4개 착용 시점, coarse 라벨 10만 이상, fine 라벨 100만 이상. 데이터 전체 용량 not found. 원저 Figure 4 (p.21101, 스크린샷 확인) 평균 영상 7.1 min, 세부 행동 1.7 s, 큰 단위 행동 16.5 s. 이들은 완료/부족 키트의 시간 차이나 작업자별 범위가 아니다. §4.4에서 조립 coarse segment 약 60k 중 15.9% 오류 및 6.7% 교정 행동으로 표시했다. 분모는 행동 구간이지 주문·부품이 아니다.

원시 위치: 프로젝트 Dataset 및 mistake annotations 링크, §4.4–4.6, Figure 4. 프로젝트 2023년 8월 오류 라벨 공개, 2024년 10월 시험 라벨 공개 및 CodaLab 종료를 공지. 원래 blind test는 현재 공개되었으므로 새로운 독립 holdout을 선언하려면 이번 학습 데이터와 참가자/장난감/녹화 단위를 재분리하고 실제 미열람 출력을 보장해야 한다. https://assembly-101.github.io/

활용: 정상 행동과 교정행동의 시간분포 분리, 잘못된 조립순서로 인한 분해 후 재조립 등 상태 기계 시험. 알려진 한계: 지시문이 고정되지 않았고 참가자는 장난감을 작업하며, 다중 시점의 같은 기록을 별개 표본으로 세면 안 된다. 원 논문의 인식 난이도 및 시점 차이는 인식 시간 측정의 오차 위험을 시사한다. 초기 키트 개수 및 외부 보충 시각, 조립품 양품 보증, 장치 시간 불확도 not found. 교정 구간의 길이로 부족품 공급 리드타임을 정하지 않는다.

**판정:** E2 연구용 오류/교정 행동 자료. 상용 사용 라이선스 확인, 시간 라벨 샘플 검토 전 자동 가져오기 보류.

### D05. 작업 압박, 오류수, 작업시간 및 인체 에너지 — NO-STRESS

Ainhoa Apraiz et al. (2024), Scientific Data 11, 1340, https://doi.org/10.1038/s41597-024-04165-4 ; https://www.nature.com/articles/s41597-024-04165-4
데이터: Apraiz Iriarte et al. (2024), ACTi Graphs: Data Collections from Physiological Experiments on Stress and Energy Expenditure, Mendeley Data v1, https://data.mendeley.com/datasets/pnwgmm8f4g/1 ; https://doi.org/10.17632/pnwgmm8f4g.1

취득: Mendeley Download All, CC BY 4.0. 7명, 각 신체 세 위치의 ACTiGraph; 전체 파일 바이트 not found. 원시 위치: 논문 Figure 5/Data Records, NO-STRESS ACTiGraph/참가자별 performance.xlsx, ACTiLife_DataTable.csv, NoStress_Processing.py, 조건·설문 PDF. performance.xlsx에 활동 시작·종료, 오류 건수, 환경 온도·소음과 설문. ACTiGraph 값은 비공개 제조사 방식으로 전처리된 counts이며 센서 원래 신호가 아님을 데이터 설명이 명시한다.

원저 Methods의 Full kitting에는 준비된 재료로 15개 무작위 주문을 만들며 후보 품번 20종, 주문별 품번 5–7종, 품번당 7–11개, 시간 제약 18/15/12 min(기준 시간 대비 여유/기준/압박)이 기술되어 있다. 이 시간들은 계획된 조건이지 실제 개별 완성 시간 범위가 아니다. 조립 과업은 별개로 방열기 커버 가공/조립이다. 일부 참가자 1–4는 같은 순서로 12개 조건을 경험하므로 순서효과를 고려해야 한다. 참가자 5–7의 실산업 과업은 다른 조건이다. 디지털 스톱워치 사용이 기술되어 있으나 교정·시각 불확도 not found.

[제안] 작업 시간 제한을 z로 추가하여 피킹 시간과 오류 빈도의 조건부 변화 분석에 활용. 인체 에너지 소비 추정치를 설비 전기 에너지 [kWh]로 넣지 않는다. 피킹에서 완전 키트 만들기와 완전/불완전 상태에서 조립하기를 구분한다. 누락 보충 실측 및 인과효과 not found. 이번에는 논문과 저장소 메타데이터를 열어 읽었으며 xlsx 실제 행은 독립 다운로드하지 않았다.

**판정:** E2 취급과 오류의 조건 변화; D02를 보완하지만 부족 모델 계수는 아님.

### D06. 실제 자동차 조립라인 기반 선행관계 — Schmid

Nico André Schmid (2024), Generated assembly line balancing precedence graphs from automotive OEM, Mendeley Data v1. https://doi.org/10.17632/tsp5gfd559.1 ; https://data.mendeley.com/datasets/tsp5gfd559/1

취득: Download All, CC BY 4.0. 미국 자동차 OEM의 세 조립라인 관측을 바탕으로 12개 CSV 그래프와 시각화 PDF, order strength 20/40/60/80의 각 버전. 실제 파일 용량 및 각 그래프의 정점 수 not found(파일 목록이 도구에서 표시되지 않음).
생성 방식: 현재 작업장 배치에서 같은 또는 앞선 작업장의 작업만 선행할 수 있도록 그래프를 생성했다. 원래 작업자의 실제 선행 제약을 전부 독립 실측한 자료는 아니다. 따라서 제조 DAG의 밀도, 분기/합류, 조립선 밸런싱 테스트에 유용하나 특정 엣지를 필수 SKU 또는 물리적 조립 제약으로 단정할 수 없다. 시간을 측정한 원시 주문이력 및 불확도 not found.

[제안] order strength를 DAG의 도달가능성 밀도 OS=2R/[n(n−1)]로 비교 가능하다(R은 서로 다른 정점의 도달 가능한 순서쌍 수, n>1은 작업 노드 수). 100을 곱하면 %이며 여기서 식은 본 보고서의 그래프 계측 정의다. 제공 레코드의 OS 생성기와 분모 일치 여부는 실제 파일을 검사한 후 확정한다. 동일 라인에서 생성한 네 그래프를 네 개 독립 공장으로 취급하지 않는다.

**판정:** E1 현실 형태의 합류 그래프/스케줄러 구조 검증, 시간 계수 증거 아님.

## 3. 공개 벤치마크·대회·코드

### B01. NIST ARIAC — 키트 부족을 명시하는 공개 시나리오

NIST (2023–2024), Agile Robotics for Industrial Automation Competition. https://www.nist.gov/news-events/news/2024/02/spotlight-coders-wanted-robotics-prize-challenge-offered-nist ; https://pages.nist.gov/ARIAC_docs/en/2023.5.0/competition/challenges.html ; https://pages.nist.gov/ARIAC_docs/en/2024.1.0/competition/challenges.html

취득: https://github.com/usnistgov/ARIAC/releases 에서 2024.1.0 등 버전 고정. ROS 기반 경쟁 환경, YAML 주문/부품/트레이/과제의 설정 및 시뮬레이션 로그. 2024.1.0에는 LICENSE.md가 있다(직접 GitHub plugin으로 읽음). 미국에서 NIST 직원 작성분은 public domain, notice/disclaimer를 유지하는 자유로운 사용·수정·배포 허용, 함께 묶인 제3자 코드의 라이선스는 별도 준수. https://github.com/usnistgov/ARIAC/blob/2024.1.0/LICENSE.md
규모: 2023/2024 문서 각각 8종 agility challenge; 이번 전체 시험 YAML 수 및 패키지 다운로드 바이트 not found. 2023 문서의 주문 유형 kitting/assembly/combined, 부품 유형 battery/pump/regulator/sensor 및 색상 5종. https://pages.nist.gov/ARIAC_docs/en/2023.5.0/competition/terminology.html

**공개 시험 입력을 직접 확인:** 2023.5.0 Insufficient Parts, Listing 20의 MMB30H58 주문은 t=0에 발표, 청색 배터리 4개(네 quadrant), 전체 작업 셀의 해당 부품 2개만 bin1에 존재. 컨베이어 추가 청색 배터리 공급이 없는 설정이다. 부족량 2개, 초기 수량 기준 충족 2/4=50%는 원본 YAML의 산술 결과. 원문: https://pages.nist.gov/ARIAC_docs/en/2023.5.0/competition/challenges.html#insufficient-parts

실패가 아닌 명시된 대회 정책: 부족이 해소되지 않을 때 ARIAC는 불완전 주문 제출을 요구한다. TAKT의 실제 조립 양품 완료를 이 대회 제출 이벤트로 매핑하면 거짓 양품이 발생한다. 출력은 submitted_partial=true, completed_good=false, missing=2로 분리한다. 센서 토픽 /ariac/bin_parts 및 /ariac/conveyor_parts는 현재·예상 부품 type/color/quantity 제공, 품질 서비스 /ariac/perform_quality_check는 오품·누락·불량·방향 등을 구분한다. 미래 컨베이어 정보가 제공되는 대회와 그 정보를 알 수 없는 실제 공장을 구분한다. 2024.1.0의 GUI 버그 수정 후속 릴리스 2024.1.1이 공개되어 있다(릴리스 노트); 해당 버그가 부족 평가에 영향을 준다는 별도 근거 not found. https://github.com/usnistgov/ARIAC/releases

2025 공식 시나리오는 EV 배터리 공장, 네 셀 키트 및 모듈 조립으로 변경되었다. 2023/2024 시험과 같은 작업이라고 합치지 않는다. https://pages.nist.gov/ARIAC_docs/en/latest/pages/scenario.html

[제안] 파생 인공 팔: 원본 주문의 전체 공급을 4개로 증가한 완전 키트, 처음 2개+추후 2개 공급, 영구 2개 부족, 타 주문 선점, 품질 불합격 후 정상품 재공급. 새 파생 조건은 원저 실측값이 아니다. 경쟁 점수 및 Gazebo 실행시간은 공장 실물의 관측값이 아니다. 공개 실제 완전/불완전 실물 사이클, 교정 불확도 및 현장 보충분포 not found.

**판정:** V0 직접적인 부품 부족 상태/완료 플래그/정정경로 시험. 공장 생산성 모델의 실측 검증 아님.

### B02. TU/e Job Shop Scheduling Benchmark — FAJSP

Robbert Reijnen, Igor G. Smit, Hongxiang Zhang, Yaoxin Wu, Zaharah Bukhsh, Yingqian Zhang (2026), Annals of Mathematics and Artificial Intelligence, https://doi.org/10.1007/s10472-026-10007-3 ; 2023년 선행 공개판 Reijnen, van Straaten, Bukhsh, Zhang, https://doi.org/10.48550/arXiv.2308.12794
취득: https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; MIT 저장소 라이선스, 개별 외부 인스턴스의 원저 권리/재배포 조건은 따로 확인. 폴더 data/fajsp/에 dafjs 30개, yfjs 20개, 총 50개 원시 인스턴스 파일을 이번 GitHub tree 직접 조회로 확인했다. https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/tree/main/data/fajsp ; https://api.github.com/repos/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/git/trees/b4d2d94bc7489f6502a60ffaaf10f90603e9da5c?recursive=1
데이터 저장소 전체 바이트 및 원저 문제별 별도 라이선스는 not found. 코드: scheduling_environment/, solution_methods/, data/data_parsers/, tutorial_benchmark_environment.ipynb, tutorial_custom_problem_instance.ipynb. README 표의 FAJSP 호환 MILP, CP-SAT, dispatching, GA를 비교 가능. DRL 항목 모두가 FAJSP를 지원하는 것은 아니다. 알려진 한계: 문제 인스턴스의 처리시간 및 선행 관계는 알고리즘 비교 입력이지 관측된 키트 실수나 보충 지연이 아니다.

원문 Appendix §1.5 Eq. D17은 다른 job의 모든 선행 operation이 끝나야 조립 operation을 시작할 수 있도록 한다. 고정 스케줄의 각 작업 o와 선행 작업 p에 대해 요약하면 S_o≥C_p=S_p+d_p [instance time unit]. 정확한 양품 SKU 수량 게이트는 별도 추가해야 한다. https://link.springer.com/article/10.1007/s10472-026-10007-3

**독립 원시 파일 분석:** https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/blob/main/data/fajsp/dafjs/DAFJS01 (blob 23dad5b668ebd62c2168971147f96688b3a173e1) 직접 읽고 수치 계산. 첫 줄 26 26 5 (26 작업 정점, 26 선행 간선, 5 기계). 가용 기계-처리시간 쌍의 처리시간 수치 최소 1, 최대 99. 단위는 인스턴스 시간단위; s 환산 근거 not found. 간선 3→8, 7→8은 작업 8의 합류 제약. 기계별 최솟값을 택하고 기계 충돌과 부품 대기를 무시한 완화 하한:

$$
d_j^{min}=\min_{m\in M_j}d_{jm},\quad
L_j=d_j^{min}+\max(0,\max_{p\in Pred(j)}L_p),\quad LB=\max_j L_j.
$$

j 작업 정점, m 기계, M_j 후보 기계 집합, d_jm 처리시간, L_j 최단 선행경로 완료 하한; 단위 instance time unit. 이번 원시 배열을 재귀 계산한 값 L_3=165, L_7=158, L_8=244, LB=244. 이는 최적 makespan도, 실제 공장 cycle time도 아니다. 정확히 같은 인스턴스와 제약에서 모든 실행 가능한 스케줄의 makespan은 이 하한보다 작을 수 없다. 처리시간을 초라고 가정하지 않았으며 스케줄러 전체 실행은 미실시. DAFJS01은 이미 본 개발 시험용. 예비 독립 후보로 yfjs/YFJS20을 별도 보관하고 원시 내용을 이번에 읽지 않았다. 독립 정답 스케줄 파일은 not found; CP-SAT/MILP 실행으로 생성하고 모델 비교 전에 잠근다.

**판정:** V0 병렬 작업 및 합류 시간 하한/제약 정합성 검증의 핵심.

### B03. SimPy — 연속 사건시각 참조 모델

SimPy 프로젝트, 버전 4.1.2 (2026), MIT. https://simpy.readthedocs.io/en/stable/ ; https://pypi.org/project/simpy/4.1.2/ . 설치 pip install simpy==4.1.2; 소스 410.1 kB, wheel 27.4 kB(Python ≥3.8). Resource/Container/Store/FilterStore와 AllOf, Interrupt를 제공한다. API https://simpy.readthedocs.io/en/stable/api_reference/simpy.html ; https://simpy.readthedocs.io/en/stable/api_reference/simpy.resources.html

[제안] TAKT의 이산시간 구현과 독립된 이벤트 시간 참조기를 만든다. 필수 부품이 모두 준비됐다는 이벤트 또는 원자적 예약을 확인한 후 자원과 단계 실행을 결합한다. AllOf는 이벤트의 논리 합류이지 공유 재고의 원자적 다품목 인출 보장이 아니다. 각각 Container.get을 먼저 요청하면 일부 재고가 선점된 상태에서 나머지를 기다릴 수 있으므로 다른 작업품을 교착시키는 모델링 실패가 가능하다(자원 동작에 따른 추론). 단일 중앙 예약기 또는 명시적 취소/반환 규칙을 사용한다. 동시 이벤트 순서가 다르면 다른 결과가 나올 수 있으니 동일 우선순위/경계를 사전 동결한다. 구현이 독립되어야 하며 같은 함수 복사로 교차검증하지 않는다.
알려진 범위: 공식 문서는 연속 물리 시뮬레이션을 지원하는 기능이 없음을 명시한다. 공장 계수나 관측 레코드를 제공하지 않는다. 설치 및 예제 실행을 이번 채팅에서 수행하지 않았다. 해당 릴리스의 provenance attestation이 없다는 PyPI 표기(보안 결함 확정 아님)를 확인하고 공급망 통제에 해시를 사용한다. 실측 불확도 및 정량 정확도 not found.

**판정:** V0 시간 이산화·예약·재시작의 참조 오라클.

### B04. Stockpyl — BOM 및 공급 차질의 기간별 독립 계산

Lawrence V. Snyder (2023), Stockpyl: A Python Package for Inventory Optimization and Simulation, INFORMS TutORials in Operations Research pp.156–197. https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html . MIT, Python 패키지; 데이터/예제/노트북/tests 공개. 이번 확인한 패키지 파일 크기, 데이터 인스턴스 총수 not found. 설치 pip install stockpyl 후 버전·의존성 잠금.

기능: BOM 구조의 여러 제품, 수요, 공급 차질, 재고정책, 기간·노드별 결과 CSV. 특히 Sequence of Events 절은 주문 수신 후 발주, 입고, 출고, 상태 갱신 순서를 명시하고 일반적인 order-first 순서와 다름을 설명한다. 이는 같은 리드타임 숫자로 두 엔진을 비교하면 1 period 오프셋이 생길 수 있는 명시적 모델 차이이며 버그라고 단정하지 않는다. 기간 단위를 seconds로 맞추는 변환은 사용자 결정이며, 실제 물류 공급시간이 자동 검증되지는 않는다.

[제안] 단순 BOM의 정수 수량·입고·출고·backorder·미완료 일치 시험에 쓰고 작업자 동작/재착수/개별 공정의 정확한 조립 완료시각은 SimPy/TAKT가 처리한다. 리드타임과 계측 조건을 동일하게 만들기 전 비용/시간 수치를 대조하지 않는다. 실행 및 실제 공장 적합도 not found.

**판정:** V0 자재 계정과 공급 정책 경계 독립 계산.

### B05. 추가 공개 스케줄링 자원 (후순위)

- New hard benchmark for the 2-stage multi-machine assembly scheduling problem: Design and computational evaluation (2021), Computers & Industrial Engineering 158, 107364. https://doi.org/10.1016/j.cie.2021.107364 . 초록 기준 2단계 조립의 240개 단일 조립기계 인스턴스와 960개 복수 조립기계 인스턴스, 총 1,200개, 생성 120,000개 중 선택. 실제 공장 원시 키트 이력 아님. 공개 인스턴스 파일의 직접 다운로드 위치 및 별도 라이선스, 저자명 원문 확인 not found. 본문 및 파일을 열람/실행한 것으로 간주하지 않으므로 B02보다 낮은 우선순위.
- Assembly Line Balancing 연구자 포털 https://assembly-line-balancing.de/ (Boysen, Fliedner, Klein, Scholl): 다양한 데이터 및 알고리즘 배포 링크. 전체 공통 라이선스, 파일 수 not found. 실제 데이터 다운로드별 조건을 확인해야 한다. 선행관계·작업장 부하 검증 후보이며 초기 키트 결품/도착시간 필드 근거 not found.
- Karmakar (2026-11-25), Executable plans without a bucket stage: synthetic instances, instance generator and results, Mendeley v1 https://data.mendeley.com/datasets/8jvsyhpj74/1 . 검색 레코드 기준 CC BY 4.0, 22개 합성 및 21개 held-out 인스턴스, BOM형 생산 archetype 및 입력 생성 Python. 산업 데이터 미공개, 계획기/validator 소스는 요청 시 제공. 전체 용량 not found, 원문 심사 결과 not found. 파일·코드 직접 실행 미실시, 완전한 오픈소스 재현 패키지로 보지 않는다.

## 4. (b) 재사용 코드와 데이터가 뒷받침하는 최소 모델

총론을 다시 유도하지 않고 검증용 인터페이스를 고정한다.

$$
A_j=\max_{i:q_{ji}>0} A_{ji},\qquad
U_j=\max(t_0,r_j,\max_{p\in Pred(j)} C_p),
$$

$$
S_j=\max(U_j,A_j),\qquad
W_j=[A_j-U_j]_+,\qquad
C_j=S_j+b_j+h_j,\qquad
T=\max_{j\in Terminal}C_j-t_0 .
$$

기호: A_ji [s] 단계 j의 품번 i에 대한 요구 수량 q_ji [개] 전량이 실제 사용할 수 있게 된 시각, A_j [s] 마지막 필수 부품의 확보시각, r_j [s] 작업장·인력·공구가 허용한 착수시각, Pred(j) 선행 단계 집합, U_j [s] 자재 이외 착수 가능시각, S_j/C_j [s] 실제 단계 시작/완료, W_j [s/stage] 추가 자재대기, b_j [s/stage] 정상 작업·취급시간, h_j [s/stage] 다른 항에 포함되지 않은 직렬 재착수/복구시간, T [s/unit] 경과시간. 부품이 없는 작업의 A_j=t0, 선행 없는 작업의 선행 항=t0으로 정한다. 이 식은 확보한 부품이 계속 예약돼 있고 비선점 순차 작업 또는 자원 일정이 주어진 DAG에서 유효하다. D17 선행조건 출처 https://link.springer.com/article/10.1007/s10472-026-10007-3 ; 사건·공유 자원 실행의 코드 참조 https://simpy.readthedocs.io/en/stable/api_reference/simpy.resources.html

[확립: 조건부 수학] 병렬로 들어오는 부족품의 대기는 합이 아니라 최대 확보시각에 의해 결정된다. 동일한 정상 작업 조건에서 필요한 시각보다 앞서 부품이 도착하면 W_j=0이다. [제안] 아직 예약되지 않았거나 다른 주문으로 차용될 수 있다면 시간별 정수 게이트를 사용한다.

$$
k_i[n+1]=k_i[n]+a_i[n]-c_i[n]-z_i[n]+v_i[n],\qquad
G_j[n]=\prod_{i:q_{ji}>0}\mathbf{1}(k_i[n]\ge q_{ji}).
$$

k_i [개]는 가용 정수 재고, a_i/c_i/z_i/v_i [개/tick]는 입고/소비/제거 또는 이관/재승인. I_work=G_j × I_resource × I_precedence × I_approval, 각 항 0/1. 진행 작업의 남은 작업량 w_j[n+1]=max(0,w_j[n]−I_work[n]Δt), Δt [s/tick]. 착수 시 필요 수량을 원자 예약하고 진행 중 장착된 부품을 가용 재고에서 이중 차감하지 않는다. 참고: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://pages.nist.gov/ARIAC_docs/en/2024.1.0/competition/challenges.html ; https://simpy.readthedocs.io/en/stable/api_reference/simpy.html

[제안: 데이터 보정] b_j의 경험 분포는 D01의 작업 구간, D02·D05의 피킹 구간, D03·D04의 행동 라벨 중 공정 경계가 일치하는 것만 사용한다. 보충 리드타임 L=t_accepted−t_request [s/request], 재착수 h_j, 초기 부족확률 p_K는 별도의 실제 관측을 요구한다. E[T|z]의 차이는 작업자·제품·가용 자원 등 z를 통제하지 않으면 조건부 인과효과가 아니다. 이벤트 재생에서는 관측 L을 입력할 수 있지만 forecast에는 입력할 수 없다.

유틸리티: E_elec=sum_n P[n]Δt [J]; P [W], Δt [s]; kWh로 변환하려면 3.6×10^6으로 나눈다(단위 항등식). D05의 인체 활동량은 설비 소비전력이 아니며, 전력/공압/공구 상태→작업 처리시간의 독립 계수 not found. 조립의 물리적 합격 조건과 수량·시각의 이산 모델은 별도 모형으로 묶는다.

## 5. (c) 공개 수치가 실제로 의미하는 범위 및 실패 영역

| 관측·입력 | 공개 수치/조건 | 단위 및 분모 | 채택 가능 범위 / 불가 | 출처 |
|---|---|---|---|---|
| D01 시간 | 개별 행 접근 실패, 평균/범위 not found | hh:mm:ss, 세션 기준; 작업 단위 s/unit으로 변환 가능 | 검사·청소·라벨링 조건의 정상시간 후보만 | https://zenodo.org/records/15340717 ; https://doi.org/10.12688/openreseurope.20530.1 |
| D02 피킹시간 및 오류 | 데이터 메타데이터 존재, 실측 분포 not found | s/order, 기록 오류/주문 또는 피킹 부품 분모 확인 필요 | 실제 랙과 VR 분리, 제조 조립의 부족 지연으로 전이 금지 | https://b2find.eudat.eu/dataset/e9f80ef4-9376-5598-a71f-246f67ce4f88 |
| D03 관측 상태 | 35/84 영상에 누락/오완료, 정상 단계 724/오완료 38; 10 fps, depth 5 fps | 영상/영상, 단계 건수, frames/s | 상태 판정 시험, 결품확률·보충 시간으로 사용 불가 | https://openaccess.thecvf.com/content/WACV2024/papers/Schoonbeek_IndustReal_A_Dataset_for_Procedure_Step_Recognition_Handling_Execution_Errors_WACV_2024_paper.pdf ; https://github.com/TimSchoonbeek/IndustReal |
| D04 작업 행동 평균 | 1.7 s fine, 16.5 s coarse, 영상 7.1 min; 오류/교정 15.9%/6.7% | s/action, min/video, labeled assembly coarse segment 비율 | 장난감의 행동 시간 해상도, 조립 완료시간이나 부족계수 아님 | https://openaccess.thecvf.com/content/CVPR2022/papers/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.pdf |
| D05 피킹 주문 조건 | 5–7 SKU/order, 7–11개/SKU, 12/15/18 min 조건 | 품번/주문, 개/품번, 계획시간 | 시간 압박 조건, 실제 완료시간 분포 not found | https://www.nature.com/articles/s41597-024-04165-4 |
| D06 선행 관계 밀도 | OS 20/40/60/80 생성 조건 | 그래프마다 지정된 order strength 값 | 분기·합류; 정량 물리 계수 아님 | https://data.mendeley.com/datasets/tsp5gfd559/1 |
| B01 수량 | 요구 4, 공급 2 (Listing 20) | 개/order, 충족률 50% | 영구 부족 상태 및 partial submission 시험; 실측 공급 시간 아님 | https://pages.nist.gov/ARIAC_docs/en/2023.5.0/competition/challenges.html |
| B02 처리시간 | DAFJS01 입력 1–99, 완화 LB 244 | instance time unit | 하한·스케줄 제약, s/개로 전이 불가 | https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/blob/main/data/fajsp/dafjs/DAFJS01 |
| 부족품별 보충시간, 정정 작업 시간 | not found | s/request, s/restart, person·s/request | 자체 측정 필요 | D01–D06의 문서화된 필드 한계, 위 각 URL |
| 범용 완전/불완전 차이 및 허용운전영역 | not found | s/unit, missing count, SKU별 부족률 | 공장별 보정·독립시험 | https://doi.org/10.1057/jos.2012.20 |

[조건부] 위 수치는 원저의 특정 과업/시나리오 값 또는 집계이며 범용 계수 범위가 아니다. 기존 총론의 2.9–22.4 s/피킹부품은 별도 현장 사례 평균 범위일 뿐 조립 또는 보충 계수로 사용할 수 없다(https://doi.org/10.1080/00207543.2019.1566653). 이번 조사에서 해당 수치를 확장하는 직접적인 보충 시간분포를 찾지 못했다.

| 실패 조건 | 탐지할 공개 시험/관측 | 대응 |
|---|---|---|
| 누락품이 영구히 도착하지 않음 | ARIAC Listing 20 | 미완료/검열과 partial submission 분리, 무한 대기 또는 종료 정책 |
| 설치했으나 오품/오장착 | IndustReal test 오류, PSR raw −1 | 합격 상태 없이 완료시키지 않음 |
| 공유 자원의 경쟁으로 일부 재고 선점 | SimPy 자원과 예약 상태, B02 기계 충돌 | 원자적 예약, 교착 탐지, 자원 큐 |
| 동일 시각의 요청/입고 처리 순서 변경 | Stockpyl Sequence of Events | 이벤트 우선순위 명세와 회귀 테스트 |
| 작업자/레이아웃/학습·압박 변화 | D01 수동/협동; D02 실물/VR; D05 조건 | 모드별 계수, 참가자·공장별 holdout |
| 단계보다 긴 시간간격 | D04 평균 1.7 s의 세부 행동 | 해상도 수렴 시험 또는 하위 사건 시각 |
| 물리적으로는 부품이 있는데 인식 실패 | D03 알려진 실패 영상 | 독립 실사 및 계측 불확도; 인식 오차를 부족 원인으로 만들지 않음 |

위 대응은 모델 설계 제안. 수치적인 실패 경계(예: 누락 5% 이하에서 항상 오차 10% 미만)는 not found. 적용영역을 자료의 작업 종류, BOM 형태, 자원 수, 보충 방식, 시간해상도, 제품·작업자 분포로 기록한다.

## 6. (d) 실제 완전/불완전 조립 사이클을 어디에서 찾을 수 있는가

직접성을 평가하기 위해 기존 보고서에서 확인한 두 원저를 다시 열어 그림/표 위치와 공개 제약만 대조했다.

| 원저 / 위치 | 무엇이 공개 | 재사용 판단 |
|---|---|---|
| Maria Koudinova (2018), Tampere University of Technology MSc, §4.1.2, Figure 22 p.53(PDF index 60), Figure 24 p.54(index 61) | 완료 주문별 지각 및 주문 투입–완료 리드타임 그래프, F 표시 완전 키트; 14주간 23개 투입(6개 완전), 16개 완료 | 비교 관측 자료. 미완료 7개 및 조기 투입 16F, 인력·공간·공통 자재 부족 교란. 동일 조건 짝지어진 원시 주문·부품도착 이력 및 불확도 not found. https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 |
| Siddhartan Ramamoorthy (2007), Wichita State University MS, §3.6 Tables 1/2, Figures 6/9 | 개선 전후 20키트씩 부족품 기록 및 개선 후 필요 단계 전에 보충되어 조립 추가지연 없다는 관측 | 부족수 분포/조기 보충 무지연 검토 후보, 개별 실측 완전/불완전 사이클 이력 not found. PDF 저작권 All Rights Reserved, 자유 재배포 허용 아님. https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf |
| D01 CW/MW CSV | 개별 작업의 start/end | 초기 키트 완전도 없음. https://zenodo.org/records/15340717 |
| D02 피킹 결과 CSV/TXT/센서 로그 | 주문시간/피킹 오류 | 조립 완료 및 승인 보충 사건 없음. https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2477.4 |
| D03 PSR raw/AR/영상 | 실물 조립 상태와 오류/시간 라벨 | 시작할 때 부족했는지, 공급으로 회복했는지 확인 불가. https://doi.org/10.4121/b008dd74-020d-4ea4-a8ba-7bb60769d224.v2 |

Koudinova Figure 22의 원문은 작은 표본에 대한 결론 한계를 명시한다. 두 학위논문 PDF 스크린샷 호출은 cache miss로 실패했다. 이전 보고서처럼 막대값과 이미지 표 셀의 값을 임의 전사하지 않는다. 개별 기록의 디지털 파일 및 재배포 라이선스(Koudinova) not found. 관측된 완전/불완전 공장 사이클의 원시 시각과 장비 불확도를 같은 표로 제공하는 신규 공개 자료는 not found.

### 6.1 불확도와 그림 추출 계약

[확립: 오차 전파] T=t_end−t_start일 때

$$
u_T^2=u_{end}^2+u_{start}^2-2\,Cov(t_{end},t_{start}).
$$

u는 표준불확도 [s], 공분산 [s²]. 양 시각이 독립이며 눈금 간격 δ에 균일 반올림하는 모형이라면 눈금 성분만 u_T=δ/√6 [s]. 예를 들어 D03의 10 fps RGB에서 δ=0.1 s이면 이 가정 아래 눈금 성분 약 0.041 s. 5 fps면 약 0.082 s. 이는 산술적인 예시이며 실제 카메라·라벨러의 측정 불확도가 아니다. 프레임 시각 정렬, 가림, 라벨러 판단, 누락, 센서 동기화가 따로 필요하다. 그림에서 읽은 막대의 픽셀 판독 오차와 원래 장비 불확도를 구분한다. 근거 Taylor & Kuyatt (1994), NIST TN1297, https://www.nist.gov/pml/nist-technical-note-1297 ; NIST SP960-12 (Gust, Graham, Lombardi, 2009), https://www.nist.gov/publications/stopwatch-and-timer-calibrations-2009-edition ; D03 프레임 조건 https://github.com/TimSchoonbeek/IndustReal

[제안] 그림 digitization을 향후 수행한다면 그림 번호, 페이지, 축 단위, 판독한 픽셀좌표, 두 판독자의 차이, 계산한 데이터, 파일 해시를 남긴다. 원래 자료를 재배포할 권한은 별도 확인. 개별 관측의 입력 이력이 없어 식의 예측 오차를 계산할 수 없다면 그 값은 not found로 유지한다.

## 7. (e) 홀드아웃 시험 — 독립 관측량을 숨기는 구체 절차

시험을 구현 verification / 부분모델 validation / 완전 공정 validation으로 분리한다. 기준: Robert G. Sargent (2013), Journal of Simulation 7, 12–24, https://doi.org/10.1057/jos.2012.20 . 아래 수치·분할·시험 ID는 별도 지시가 없으므로 본 보고서가 제안한 사전 시험 계약 예시이며 실제 승인된 사용자 기준이 아니다.

### V0-A: 공개 ARIAC 원본 및 파생 부족 입력

원본 MMB30H58의 4개 요구·2개 공급 사례에서 정상 완료 false, shortage=2가 오라클이다. 원본은 공개되어 있으므로 holdout이라고 부르지 않는다. 아래는 독립 생성 가능한 새 파생 단위시험으로, 정상시간과 도착 시각은 전부 인공 값이다. 부품 4개를 두 단계에서 2개씩 소비, 작업자 1명 상시 가용, t0=0 s, b1=20 s, b2=30 s, h=0, Δt=1 s. 같은 주문과 자원에서:

| 팔 | 초기 승인 수량, 외부 입고 이력 | 단계 완료 예측 | 전체 출력 |
|---|---|---|---|
| F | 4개 at 0 s | 20, 50 s | T=50 s, good=true |
| E | 2개 at 0 s, +2 at 10 s | 20, 50 s | T=50 s, W=0 |
| L | 2개 at 0 s, +2 at 37 s | 20, 67 s | T=67 s, W=17 s |
| S | 2개 at 0 s, +1 at 37 s, +1 at 42 s | 20, 72 s | T=72 s, W=22 s |
| N | 2개 at 0 s, 이후 없음, 관측 종료 100 s | 20 s, 두 번째 미완료 | good=false, censor=100 s, 자재대기 80 s |

완전 키트 투입 정책의 L은 t0가 동일하면 37+20+30=87 s, 조립 시작만 기준으로 하면 50 s. 지연 합산/경계 오류 시험. 같은 사건 이력을 틱과 SimPy로 각각 구현해 결과를 대조한다. 정수 시간의 오라클 일치 tolerance 0 s, 수량 음수 0건, 잘못된 양품 0건. 이산화 민감도 시험은 1 s, 0.5 s 등(설계값)에서 시행하고 비정수 시간의 예약/완료 순서를 검증한다. 원본 근거 https://pages.nist.gov/ARIAC_docs/en/2023.5.0/competition/challenges.html ; 참조 실행기 https://simpy.readthedocs.io/en/stable/

### V0-B: 독립 스케줄링 인스턴스

개발군: DAFJS01과 선행 그래프. YFJS20은 파일 이름만 확인했으며 내용을 이번에 열지 않은 후보. 독립 담당자가 인스턴스 및 정답 제약 만족 스케줄을 보관한다. 입력은 작업 정점, 기계별 처리시간, 선행 간선과 동일 기계 할당·작업 순서; 외부 보충시간은 없는 원본 상태. 예측은 각 S_j,C_j 및 makespan, 제약 위반 수. 오차 단위 instance time unit(초 환산 not found). 독립 오라클은 같은 스케줄을 MILP/CP-SAT 또는 직접 DAG 최대경로로 계산한다. 최적 스케줄을 비교하려면 목적과 최적성 증명/경계가 필요하며 최적과 휴리스틱 차이를 시간 재생 버그로 보지 않는다. 정수 사건시간 재생 오차 0, 모든 precedence/resource 위반 0. 실행 결과 not found. https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/tree/main/data/fajsp ; https://doi.org/10.1007/s10472-026-10007-3

### V1: 공개 실물의 부분 모델 검증

D01의 MW1–MW3를 보정군, MW4를 미열람 검증군 후보로 사전 지정한다. 사용 전 동일 과업인지, 독립 작업자/날짜인지, 시간 형식·라이선스·누락을 확인한다. 이번에 MW1 원시 접근조차 실패했으므로 실제 보정/독립 검증은 미실시. MW4.csv는 실제 관측 결과이며 이를 먼저 내려받아 결과를 보고 기준을 변경해서는 안 된다. 실제 Start 이력을 입력하고 End 또는 End−Start를 숨긴다. 작업자별 특성의 전달 규칙을 동결. 시작시간을 주었으므로 주문대기 예측을 검증하지 않는다. 필요 부품 수 및 완전도 미기록이므로 검증 판정 명칭은 '기준 작업 경과시간'으로 제한한다. https://zenodo.org/records/15340717

D03은 공개 train/val/test를 유지해 조립 완료의 측정 모듈을 검증. video 03_assy_1_3 및 08_assy_2_3은 이미 결과가 알려진 회귀시험, 홀드아웃이 아니다. RGB/AR 관측과 절차 입력만 주고 PSR 완료시각/오류 라벨은 가린다. 측정의 정확성을 먼저 확보한 후 공정 모델 검증에 사용한다. 오류 미검출을 분모에서 빼지 않으며 단계별 참/거짓 완성, 시간 지연을 분리한다. https://github.com/TimSchoonbeek/IndustReal ; https://openaccess.thecvf.com/content/WACV2024/papers/Schoonbeek_IndustReal_A_Dataset_for_Procedure_Step_Recognition_Handling_Execution_Errors_WACV_2024_paper.pdf

### V2: 실제 완전/불완전 키트 신규 독립 시험

직접 공개 holdout not found. 신규 실물 시험은 D03의 재현 가능한 프린트 지그를 이용할 수 있다. 다른 제조업종으로의 정확도 전이는 별도 검증. 제품/작업표/품질조건을 선언하고 정상 작업의 계측과 보충 요청→사용 승인 시간을 독립 보정한다. 시험 감독자가 출력 파일을 가리고 동일 제품·비슷한 숙련도·동일 작업장 조건에서 완전/불완전 팔을 블록 무작위화한다. 작업자, 공급 배치, 작업일 단위 분리를 고정한다. 보정군에서 표준편차를 산출한 뒤 사전 목표 정확도와 검정력으로 표본수를 결정(현장 산포 및 필요한 표본수 not found). 누락을 고의 주입하는 시험은 비생산 지그에서 수행한다.

| 시험 팔 | 입력 이력(실제 측정해야 함) | 숨길 출력 |
|---|---|---|
| 실물 F | BOM, 초기 전량 양품, 자원 일정, 정상 작업 조건 | 실제 단계 시작/완료, 양품 인계 |
| 실물 E | 후반 작업 부품의 초기 결품, 필요 전 보충 승인 시각 | 지연 없음 여부 및 실제 완료 |
| 실물 L | 필요 뒤 보충, 요청·도착·승인 시각 | 중단/재개 및 추가 지연 |
| 실물 M | 두 품번/수량 부족, 상이한 도착시간, 공유 공급자 | 동시 대기 vs 직렬 복구, 다른 주문 영향 |
| 실물 N | 관측창 끝까지 미보충 | 미완료, 검열시간, 점유·대기 |
| 실물 Q | 물건 도착했으나 승인 불가, 정상품 대체 입고 | 양품 승인 전 착수/완료 오류 여부 |

replay 모드에 실제 승인 시각을 제공하면 조립 동기화·시간 모델의 검증이고, forecast 모드는 초기 수량/요청 시각/공급 조건만 제공하고 승인 및 완료시각 둘 다 예측한다. 같은 레코드의 결과를 모수 추정과 검증 양쪽에 쓰지 않는다. D03 지그 근거 https://github.com/TimSchoonbeek/IndustReal ; 사전 허용 정확도 및 독립 검증 https://doi.org/10.1057/jos.2012.20

### 7.4 오차 단위 및 판정 계약

$$
e_u=\hat T_u-T_u^{obs},\quad
MAE=\frac{\sum_{u=1}^{N_c}|e_u|}{N_c},\quad
RMSE=\sqrt{\frac{\sum_{u=1}^{N_c}e_u^2}{N_c}},\quad
Bias=\frac{\sum_{u=1}^{N_c}e_u}{N_c}.
$$

N_c는 양쪽에서 실제 유한 완료가 있는 단건 비교 수; 모든 단위 s/unit. 전체 N에 대한 완료 여부 일치, 잘못 완료시킨 건수, 미완료, 검열을 별도 공개. 짝 v에 대해 D_v=T_{I,v}−T_{F,v} [s/pair], eD_v= Dhat_v−Dobs_v [s/pair]. 짝 차이 0도 가능하므로 상대오차를 D로 나누지 않는다. 보충 예측에는 e_L=Lhat−Lobs [s/request]를 별도 저장. 부품 수량 오차는 count/kit, 오류 검출에는 TP,FP,FN 및 F1=2TP/(2TP+FP+FN), 분모 0은 NA. 확률 모형에는 사전 선언한 예측구간 커버리지(포함 관측/전체 평가 가능 관측)와 폭 [s] 및 검열 처리 원칙을 저장한다. 원저 PSR의 average delay는 TP만으로 계산됨을 확인했으므로 단독 판정하지 않는다. https://openaccess.thecvf.com/content/WACV2024/papers/Schoonbeek_IndustReal_A_Dataset_for_Procedure_Step_Recognition_Handling_Execution_Errors_WACV_2024_paper.pdf

[제안] 수용오차는 제품의 조립 완료시간 예측으로 무엇을 결정할지(납기, 버퍼, 작업자 배치, 단위 제품 추적)에 따라 먼저 정한다. 예를 들어 시험 지그의 정상 50 s 과업에서 5 s의 예측 오차가 결정에 영향을 주지 않는다고 시험 책임자가 사전 선언했다면 τ=5 s를 계약할 수 있다(인공 예시, 문헌 허용범위 아님). 단위는 s/unit이고 짝 차이의 τ_D도 별도로 계약. 허용오차를 관측된 RMSE에 맞춰 사후 늘리지 않는다. 관측/수치/예측 불확도 성분을 독립 또는 상관 구조에 맞춰 평가한다.

$$
|e_u|+U_e\le\tau \ \Rightarrow\ pass,\qquad
|e_u|-U_e>\tau \ \Rightarrow\ fail
$$

그 사이 inconclusive. U_e [s]는 오차의 사전 정의된 확장불확도이며 이미 포함한 성분은 중복 합산하지 않는다. 측정/이산화 불확도가 허용오차보다 크면 타임스탬프 품질이나 모델 해상도를 높인다. V0 정수 상태는 exact; V1/V2는 과업별 사전 한계와 집단 지표를 모두 평가한다. 이 계약은 본 보고서 제안, NIST가 조립 전용 합격식을 강제한다는 의미가 아니다. https://www.nist.gov/pml/nist-technical-note-1297 ; https://doi.org/10.1057/jos.2012.20

**V2 실물 독립 검증 실행 및 결과: not found / 미실시.** 자료 자체가 공개돼 있거나 계산한 하한이 있다는 사실로 정확도 승인하지 않는다.

## 8. TAKT 데이터 패키지 적용 및 재현 체크

[제안] 이 공정 프로파일의 evidence manifest에는 source_id/version/DOI 또는 commit, license_id 및 원문 URL, file_hash, evidence_grade, process_boundary, units, denominator, provenance(real/lab/synthetic/derived), observation/inference flags, train_split/holdout_split, known_defects, missing_fields, calibration_status, validation_status를 저장한다. 다운로드 시 원본 불변 보존, 변환기 버전 관리, 단위/분모 계약 확인, 실행 환경 잠금, 동일한 seed 및 이벤트 순서 선언. 모델 검증은 코드·정답·관측량을 독립 보관한다. 실측 값의 권리와 코드 라이선스가 동일하다고 가정하지 않는다. 예: https://data.4tu.nl/datasets/b008dd74-020d-4ea4-a8ba-7bb60769d224/2 ; https://huggingface.co/datasets/cvml-nus/assembly101 ; https://github.com/usnistgov/ARIAC/blob/2024.1.0/LICENSE.md

| 필드 그룹 | 최소 출력 |
|---|---|
| 자재 | free/reserved/installed/removed, SKU count, shortage requests |
| 시간 | elapsed, active, material_wait, resource_wait, restart, censor; 단위 s |
| 품질 | completed_good, submitted_partial, wrong_installation, approval state |
| 상태 저장 | event queue, remaining time, reservations, recovery request IDs, RNG state |
| 증거 | source reference, validity envelope, uncertainty, model revision, validation result |
| 유틸리티 | measured_power_W/energy_J; 측정이 없으면 null, 부족시간 추정계수 not found |

개발 검증 순서: ARIAC 원본 부족→인공 보충 팔→SimPy 사건 참조→FAJSP 합류/자원 제약→Stockpyl 재고 계정→IndustReal 상태 인식→D01/D02 부분시간 실측→신규 실물 완전/불완전 시험. 공정 외부의 물류 보충과 내부 조립을 분리하여 장부의 시간 비용을 중복하지 않는다. 기존 프로젝트의 시간·상태·단위·저장/복원 공통 인터페이스에 연결하되 공정의 물리/재료적 합격은 별도 검증한다.

## 9. 접근 및 연구의 한계

이번 보고서는 딥리서치 도구를 사용하지 않았다. GitHub plugin으로 총론 및 FAJSP 원시 파일/트리, ARIAC 라이선스를 직접 읽었다. 공개 웹에서 Zenodo, 4TU, Mendeley, Springer, Nature, NIST 공식 문서, GitHub README, SimPy/Stockpyl 공식 문서 및 CVF 원문을 확인했다. IndustReal Figure 2 및 PSR 식, Assembly101 Figure 4의 PDF 스크린샷을 확인했다. 학위논문 두 건의 그림/표 스크린샷은 캐시 실패. D02 TUdatalib와 연계 저장소 직접 열기, D01 CSV 및 API, Hugging Face 직접 재열기에는 실패하여 접근 가능한 검색 메타데이터/기관 원문으로 제한했다. B05는 검색 레코드 수준의 후보이며 추가 본문 검토가 필요하다. 대용량 영상 전체나 원시 XLSX/CSV를 다운로드해 파싱하거나 제3자 소프트웨어를 설치·실행한 것이 아니다. 유일한 원시 인스턴스 수치 계산은 DAFJS01의 텍스트 처리시간 범위 및 완화 선행경로 하한이다. 다른 자료에서 원시행 수, 파일 라이선스, 교정 불확도 또는 정확도를 임의 추정하지 않았다.

확립: 단계 선행 제약, 수량 보존과 조건부 max 구조, 원저에 명시된 실험 설계·데이터 구성. 관행/제안: 원자적 재고 예약, 버전 동결, 참조 엔진 및 holdout 판정 계약. 미확립: 특정 산업의 완전 키트 정책이 항상 우월하다거나 공개 행동 데이터의 오류 비율이 실제 자재 결품확률과 같다는 주장. 실측 보충시간 범위, 공장 장치 불확도, 독립 시험 오차, 범용 전력-지연 계수 모두 not found. 이번 설계에서 물리 지그, 시험 분할, 인공 시각, 증거 등급, 허용오차 예시를 선택했으며 사용자에 의해 확정된 값은 아니다.

## 10. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것과 근거 URL

| 적용 변경 | 판정 | 근거 URL |
|---|---|---|
| M111의 상태식과 실물 정확도를 따로 승인 | 구조 구현 가능, 실제 정확도 보류 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1007/s10472-026-10007-3 |
| 키트 제출과 양품 완료 분리, 영구 부족/후속 보충 시나리오 | ARIAC V0 최우선 | https://pages.nist.gov/ARIAC_docs/en/2023.5.0/competition/challenges.html ; https://pages.nist.gov/ARIAC_docs/en/2024.1.0/competition/challenges.html |
| 조립 합류·기계 자원 제약에 FAJSP 50개 원시 파일 사용 | V0 구조 검증 | https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/tree/main/data/fajsp ; https://link.springer.com/article/10.1007/s10472-026-10007-3 |
| SimPy와 Stockpyl로 독립 시간/재고 오라클 마련 | V0, 원자 예약 및 사건 순서 맞춤 | https://simpy.readthedocs.io/en/stable/api_reference/simpy.resources.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| D01 작업 CSV로 정상 작업 부분 모델을 보정/holdout | 파일 라이선스·원시행 확인 전 보류, 부족 모델 검증 아님 | https://zenodo.org/records/15340717 ; https://doi.org/10.12688/openreseurope.20530.1 |
| D02 피킹 시간·오류·IR·코드를 수량/취급 계측 참고로 사용 | 부분 실측 후보, 파일·버전 확인 필요 | https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2477.4 ; https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2480 ; https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2479.3 |
| IndustReal의 PSR 상태/오류 및 지그로 직접 실물 부족 시험 준비 | Apache-2.0 자료 우선, 공개 영상만으로 부족 리드타임 추정 금지 | https://doi.org/10.4121/b008dd74-020d-4ea4-a8ba-7bb60769d224.v2 ; https://github.com/TimSchoonbeek/IndustReal |
| Assembly101 교정행동은 재작업 참고, 상용 데이터 사용 보류 | CC BY-NC 제한 및 오류 분모 구분 | https://assembly-101.github.io/ ; https://huggingface.co/datasets/cvml-nus/assembly101 |
| 작업 압박·환경과 취급 오류, DAG 변형을 별도 조건으로 관리 | 실험 조건 및 생성자료 범위만 | https://data.mendeley.com/datasets/pnwgmm8f4g/1 ; https://data.mendeley.com/datasets/tsp5gfd559/1 |
| 실제 완전/불완전 비교 그림을 근거 카드에만 연결하고 가짜 raw CSV 생성 금지 | E1, 원시 이력/불확도 not found | https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 ; https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf |
| 보충·재착수 분포와 장치 불확도를 신규 계측하고 사전 τ를 동결 | V2 필수, 실행 및 결과 not found | https://www.nist.gov/pml/nist-technical-note-1297 ; https://doi.org/10.1057/jos.2012.20 |
