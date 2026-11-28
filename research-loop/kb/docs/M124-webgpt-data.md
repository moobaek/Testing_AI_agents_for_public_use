---
id: M124-webgpt-data
question_id: M124
domain: manufacturing-processes
source: webgpt-data
title: 표면실장의 부품 위치 오차와 후속 공정 경계
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SMT_PLACEMENT 행의 공정 모델·실측 연결 한계
---
# M124 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M124 연구 보고서 — 리플로 전 부품 장착 정밀도: 재사용 가능한 공개 데이터·벤치마크·오픈소스

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터 및 공통 물리 엔진. 기존 일반 조사 원문(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M124/webgpt.md)을 GitHub 플러그인으로 읽었다. 기존 보고서의 IPC, Cao, He, Krammer 중심의 물리·계측 설명은 반복하지 않고, 추가 데이터와 재현 가능한 계산·교정 도구를 중심으로 조사한다. 딥리서치 도구는 사용하지 않았다. 공개 웹 자료의 원문, 공식 저장소·데이터 포털, 논문 초록 및 공개 본문을 확인했다. 다운로드 파일을 전부 내려받아 실행하거나 계측 실험을 수행한 것은 아니다.

## 0. 결론 — 공개 자료의 존재와 물리 검증 가능성은 다르다

**추천: 기존 M124의 장착 순간 오차 모델과 리플로 독립 전이 구조를 유지하되, 검증을 좌표·계측 소프트웨어, 실제 장착 기계, 젖은 페이스트 위 부품, 리플로, 품질검사 및 운영 데이터로 나누어 판정한다.**

이번 조사에서 새로 확인한 주요 자료는 PHME 2022 실제 SMT 데이터 챌린지, 한국공학대 TUK PCA(2026), Siemens AOI 공개 데이터(2024), OpenPnP 교정 및 시뮬레이션 예제, Strathclyde 대학 KUKA 위치정밀도 계측 원자료(2017), FPIC 및 PCB-SAID 영상 자료이다. SolDef_AI와 PhyViT-GAN은 기존 조사에도 나온 연구이지만 이번에는 원자료 공개 여부·파일 구조·라이선스·라벨 범위를 추가 확인했다.

| 판정 대상 | 재사용 가능한 근거 | 현재 판정 |
|---|---|---|
| 기준점 좌표 정합·픽셀→길이 변환·회전 편심 | OpenPnP, OpenCV, KUKA 좌표 데이터 | 구현 및 계산 재현 가능; 대상 SMT 장비 물리 검증과 별개 |
| 노즐 편심 보정·속도별 백래시 계측 | OpenPnP 교정 절차와 실행 코드 | 현장 계측 도구 후보; 공개 SMT 반복 계측 숫자는 not found |
| 실제 장착 처리시간·흡착 오류·생산 이력 | TUK PCA | 보드 단위 운영 벤치마크 후보; 개별 부품의 실제 위치와 축 운동속도 계수는 not found |
| 인쇄 편차와 후공정 검사 라벨 | PHME 2022 | 입력 스키마 및 품질 분류 검증; 장착 오차 계수는 식별 불가 |
| 검사 오판·드리프트 | Siemens 2024 | 별도 검사기 모델 후보; 전체 생산 불량률과 물리 단위 위치오차는 식별 불가 |
| 조립 부품 인식, 방향 및 패드 상대 위치 | SolDef_AI, FPIC, PCB-SAID | 영상 알고리즘 검증; 같은 부품의 전후 물리 이동을 측정하는 자료 아님 |
| 등록된 실제 pre/post-reflow 원영상 + 명령 위치 + 측정 불확도 + 실제 온도 이력 | PhyViT-GAN은 일부 측정 변수를 가진 연구이나 비공개; 기존 문헌 도표는 제한된 공개 관측 | 전체 조건을 만족하는 공개 패키지 not found |
| 블라인드 SMT 위치 물리 모델 합격 | 공개 데이터의 부족으로 자체 시험 필요 | not found / UNVALIDATED |

근거 URL: https://github.com/openpnp/openpnp ; https://github.com/openpnp/openpnp/wiki/Calibration-Solutions ; https://github.com/PHME-Datachallenge/Data-Challenge-2022 ; https://github.com/Mint1125/TUK_PCA ; https://doi.org/10.1016/j.dib.2024.110110 ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; https://doi.org/10.3390/jmmp8030117 ; https://physicaldb.ece.ufl.edu/index.php/fics-pcb-image-collection-fpic/ ; https://doi.org/10.1109/ICCVW69036.2025.00145 ; https://link.springer.com/article/10.1007/s00170-025-17227-7

### 0.1 조사 및 채택 기준

본 보고서의 증거 분류(프로젝트 제안)는 E0 문서·사양·공개 그림, E1 실행 가능한 코드 또는 합성 기준시험, E2 실제 측정 원자료(단, 필요한 변수 일부만 있음), E3 동일 부품 입력/출력 및 독립 참조·불확도까지 있는 물리 검증 자료, E4 E3의 독립 보류 조건에서 사전 공차를 통과한 프로젝트 시험이다. 등급은 논문의 품질 순위가 아니라 *M124의 의도된 검증에 사용할 수 있는 범위*를 뜻한다. 예를 들어 KUKA는 자체 로봇 계측에 대해서는 매우 유용한 E2 원자료지만 SMT 노즐에 대해서는 대리 자료에 불과하다.

확립: 좌표계 변환, 실제 위치와 명령 위치 차이, 반복 측정 산포, 전후 동일 물체의 변위 정의. 일반적인 실무: 기준점과 비전 보정, SPI/AOI의 연계, 장착기 시험. 조건 의존/논쟁적: 한 장비의 보정계수를 다른 장비로 옮길 수 있다는 가정, 합성 자기정렬 데이터의 실제 공정 일반화, 불량 분류 정확도가 장착 물리 정확도를 뜻한다는 해석. 마지막 해석은 채택하지 않는다. 근거: https://www.ipc.org/TOC/IPC-9850A.pdf ; https://doi.org/10.59161/JCGM100-2008E ; https://github.com/openpnp/openpnp/wiki/Fiducials ; https://doi.org/10.1109/MFI.2016.7849510 ; https://doi.org/10.1016/j.jmsy.2026.08.004

가정: 우선 수동 직사각형 2단자 칩, 평탄 PCB, 비전 기반 픽업·장착, 젖은 페이스트, 리플로 단계 분리를 전제로 한다. 각 자료에서 부품군/장비/레시피가 불명확하면 해당 가정을 확인한 것으로 처리하지 않는다. 수치의 출처는 실험 측정, 제조사 사양, 계산 유도, 합성 시험으로 각각 명시한다. 웹 검색에서 자료를 못 찾았다는 말은 세계 어디에도 없다는 증명이 아니다.

## 1. 공개 데이터 인벤토리 — 취득 방법, 라이선스, 단위, 크기, 검증 가능 범위

### 1.1 TUK PCA — 한국공학대 실제 다단계 SMT 생산 로그 (신규, 운영 데이터 우선 후보)

Kim, Ji Woong; Bae, So Young; Bae, You Suk (2026), TUK PCA: A Multi-Stage SMT Line Dataset for Printed Circuit Assembly Manufacturing. 저장소는 ICCAS 2026 제출 자료로 인용하고 있고, 2026-10-29 ICCAS 프로그램에도 해당 저자와 발표 초록이 등재되어 있다. 정식 proceedings DOI와 최종 출판본: not found. 기관: 한국공학대 AMIC. 원출처 https://github.com/Mint1125/TUK_PCA ; 학회 프로그램 https://ras.papercept.net/conferences/scripts/rtf/ICCAS2026_ContentListWeb_3.html

README의 상세 검색 색인에 따르면 장착기 Yamaha YSM10 두 단계, Heller 1810MK7 리플로, MIRTEC MV-6e OMNI 3D AOI의 로그를 2025-10-15~12-24 기간 생산 환경에서 모았다. SPI는 수행하지 않은 라인이다. 장착/검사 사이에 공통 보드 식별자가 없어 시간과 기판 모델명을 기준으로 연결했다. 상세 README 색인과 직접 열람된 GitHub 페이지의 버전이 달라(직접 열람 페이지는 짧은 초기 README) 아래 규모와 경로는 **저장소 저자 설명에 따른 잠정 메타데이터**, 실제 다운로드 후 검증해야 한다. 출처: https://github.com/Mint1125/TUK_PCA

| 자료 경로(저자 README 표기) | 규모 | 검증할 수 있는 항목 |
|---|---:|---|
| concat/chip/pcb_log_concat.csv | 7,472 보드 요약행 | 칩 마운터 장착/대기/이송 사이클 |
| concat/chip/error_log_concat.csv | 174 이벤트 | 오류 사건과 시간 |
| concat/chip/program_log_concat.csv | 15,002 이벤트 | 프로그램 변경 및 운영 이력 |
| concat/multi/pcb_log_concat.csv | 8,124 보드 요약행 | 멀티 마운터 운영 및 실패 건수 |
| concat/multi/error_log_concat.csv | 413 이벤트 | 오류 이벤트 |
| concat/multi/program_log_concat.csv | 16,314 이벤트 | 프로그램 이력 |
| concat/reflow oven concat.csv | 14,738 시점 × 571 열(시간+190채널×SP/PV/OP) | 5분 단위 설비 제어 상태, 부품의 실제 T(t)는 아님 |
| concat/aoi_concat.csv | 2,966 ROI 검사행 | 부품 참조명/검사창/결함 라벨 |
| concat/aoi_file_index(전체검사결과).csv | 6,416 내보내기 파일 색인 | 검사 자료의 추적 |
| concat/aoi_image_index.csv | 3,453 이미지 색인 | ROI 이미지 연결 후보; 실제 원이미지 전체 배포 확인 not found |
| test/matching_dt.py | 시간 동기화 스크립트 | 연계 알고리즘 재현 |
| test/temporal matching.csv | 7,301 장착 단계 연결 보드 | 매칭 입력 모집단 |
| test/temporal matching + full feature + defect.csv | 4,178 동기화 보드 | 장착→리플로→AOI 보드 단위 품질 분석 |

모든 규모와 경로의 출처: https://github.com/Mint1125/TUK_PCA

취득: 공개 저장소를 clone 또는 ZIP으로 받아 해당 CSV와 test 스크립트를 읽는 방법. 고정 릴리스 SHA, 다운로드 바이트 및 전체 파일 실제 읽기 성공 여부: not found. 라이선스: 저장소의 MIT 표기 확인. 상세 README는 데이터의 연구·교육용 배포를 별도로 언급하므로 상업적 게임/솔버 내 원자료 재배포가 허용되는지는 저작권자 확인 전 보류. MIT 코드와 데이터 권리 및 제품 식별 정보는 별도 관리한다. https://github.com/Mint1125/TUK_PCA

**알려진 약점 및 검수 포인트**

- 4,178/7,301=57.23%로 보고된 연결률은 장착 단계에서 이미 연결된 보드를 분모로 한다. 원시 멀티 장착 8,124를 분모로 하면 약 51.43%이다(저자 수치에서 계산). 매칭 실패를 전체 모집단의 랜덤 누락으로 가정하지 않는다.
- 장착 종료 시각 t0에 대해 같은 기판 모델, t0보다 늦고 10,800초 이내의 검사 기록을 후보로 하여 t0+600초에 가까운 미사용 검사를 선택한다. 검사기 독립 serial을 보드 식별자처럼 사용해서는 안 된다. 시각 근접은 실제 동일 보드임을 보증하지 못한다.
- 4,178개 보드 중 733개 불량, 3,445개 양품이라는 저자 집계의 분모는 연결된 보드다(17.54%). 저자 README의 세부 결함 카테고리 건수는 합하면 1,148이고, 315/1,148=27.44%인 반면 표의 합계 행은 733으로 적혀 있다. 이는 다중 결함/보드와 결함 사건의 분모가 혼합됐을 가능성 또는 문서 오류다. 원시 행 확인 전 분모를 단정하지 말 것.
- 190개의 채널에는 열원 이외의 제어장치도 포함된다고 명시돼 있다. 190개의 독립 가열 물리 영역으로 해석하면 안 된다. 제어기 PV와 PCB/부품의 실제 열전대 온도는 다른 관측량이다.
- 부품·노즐·헤드 수준 원 로그가 존재한다고 설명하지만 배포 정리본에는 포함하지 않았다고 한다. 피듀셜 위치, 노즐 편심 보정 전후, 각 축 실제 v(t)/a(t), 부품 L/W/H, SPI, 장착 명령과 pre-AOI의 대응 정답, pre/post 원영상 정합, 확대불확도: not found.

근거 및 한계: https://github.com/Mint1125/TUK_PCA ; https://ras.papercept.net/conferences/scripts/rtf/ICCAS2026_ContentListWeb_3.html

M124 채택 범위: E2 후보 운영 자료. 단위가 초인 장착 사이클, 오류 사건과 상태 흐름을 시험하되, μm 정확도, 노즐별 σ, 속도 변화에 따른 실제 위치 오차 계수, 자기정렬 시간상수의 검증 근거로 승격하지 않는다.

### 1.2 PHME Data Challenge 2022 — 인쇄부터 AOI까지 실제 생산 품질 벤치마크 (신규)

Danilo Giordano, Martino Trevisan (2022), PHME Data Challenge, European Conference of the Prognostics and Health Management Society. Bitron Spa 생산라인 자료. 공식 챌린지 https://phm-europe.org/data-challenge-2022 ; 저장소 https://github.com/PHME-Datachallenge/Data-Challenge-2022 ; 데이터 폴더 https://github.com/PHME-Datachallenge/Data-Challenge-2022/tree/main/data

실제로 제공되는 자료의 구조(디렉터리 직접 열람):

| 원자료 | 위치·규모 |
|---|---|
| AOI 훈련/시험 | data/AOI_training.csv.zip, data/AOI_testing.csv.zip |
| SPI 훈련 | data/SPI_training_0.csv.zip, SPI_training_1.csv.zip, SPI_training_2.csv.zip |
| SPI 시험 | data/SPI_testing_0.csv.zip, SPI_testing_1.csv.zip |
| 변수 정의 | SPI-ColumnDescription.txt |
| 평가 코드 | notebooks/ |
| 평가 규칙 | data_challenge_evaluation_process.pdf, data_challenge_score_function.pdf |
| 규모 | 7개 ZIP 확인; 실제 전체 압축/해제 바이트, 행 수와 패널 수 not found(다운로드 검증 미수행) |

취득: 위 data 경로와 README를 이용한다. README에는 대회 등록을 통해 압축 암호를 받는 절차가 명시되어 있다. 시험 세트 게시 여부는 확인했으나 현재 암호 제공 여부 및 접근 성공은 not found. 우회 접근하지 않는다. 라이선스: 저장소 README의 CC BY-NC-SA 4.0. 상업 제품 데이터 재배포 금지 방향으로 검토하고 승인 또는 별도 권리를 확인한다. 출처 https://github.com/PHME-Datachallenge/Data-Challenge-2022 ; https://creativecommons.org/licenses/by-nc-sa/4.0/

직접 활용할 변수(공식 Datasets and Challenge 절):

| 변수 | 원자료 단위·의미 | M124 변환·주의 |
|---|---|---|
| PanelID, FigureID | 패널·개별 보드 식별자 | 결합해서 board_id |
| ComponentID, PinNumber, PadID | 부품·핀·패드 식별 | 인쇄 핀 단위에서 부품 단위로 집계하되 키 유지 |
| PosX, PosY | mm, 기판 좌하단 기준 핀 위치 | 기준 패드 위치 후보, 실제 부품 장착 좌표와 다름 |
| Height | μm | 높이 m=값×10^-6 |
| Volume, Area | %, 별도로 μm³, μm² | 절대 체적·면적을 쓰고 %의 기준량 확인 |
| OffsetX, OffsetY | % | 기준 치수 미확인 시 μm로 변환 금지 |
| SizeX, SizeY, Shape | 공식 열 설명 참조 | SizeX/Y 단위·정의는 열 설명 파일로 확정 |
| Date, Time | 날짜, 초 | SPI 계측 이력 |
| AOILabel, OperatorLabel, RepairLabel | 검사, 사람 확인, 수리 라벨 | 물리 상태와 관측·판정을 구별 |

출처 https://phm-europe.org/data-challenge-2022 ; https://github.com/PHME-Datachallenge/Data-Challenge-2022/blob/main/DataChallenge%E2%80%93Description.md

AOI는 검출한 결함만 행을 만든다. 공식 챌린지는 SPI에 존재하나 AOI 기록이 없는 부품을 대회 분류상 정상으로 다룬다. 이것은 완전한 데이터 연계·검사 포괄성을 가정한 레이블 정의이고, 실제로 모든 위치가 규격 내였다는 물리 측정이 아니다. 사람이 확인한 false call과 수리 가능 여부까지 포함하는 계층 분류 대회이지, 장착기 위치 정확도 회귀 대회가 아니다. 출처 https://phm-europe.org/data-challenge-2022

제안 파서 검증:

- 두 단자 부품의 인쇄체적 V1,V2(μm³)는 SI로 10^-18을 곱한다. 무차원 체적 비대칭 B_V=(V1−V2)/(V1+V2), 분모는 해당 두 패드 체적의 합이며 0이면 정의 불가.
- 패널별 SPI→AOI 연결률 M=N_joined/N_eligible(분모는 실제 검사 연계 가능 부품; 공식 대회 정상 라벨과 실제 관측된 AOI 행을 분리).
- 부품 단위 binary classifier의 F1=2TP/(2TP+FP+FN), 정밀도 TP/(TP+FP), 재현율 TP/(TP+FN). TP/FP/FN은 사전 정의한 양성 라벨에 대한 부품 수, 라벨 계층마다 평가 모집단을 따로 정한다.
- 공개 공식 test split은 원래 대회 재현용으로 고정한다. 신규 모델 검증용 split은 패널 단위로 분리하며 동일 패널의 핀들이 훈련과 시험에 섞이지 않게 한다. 공식 평가 PDF의 상세 점수식을 본 조사에서 재현한 것은 아니므로 이 지표는 프로젝트 제안이며 공식 점수라고 부르지 않는다.

가능: SPI 입력 스키마, 체적·면적·인쇄 오프셋 단위 처리, 패널 단위 연계 및 검사 라벨의 확률 모델(E2 후보). 불가능: 개별 부품의 명령→해제→리플로 전→리플로 후 실제 변위, 기계 반복성, 노즐/축 속도, 온도 의존 이동계수, 기기 교정 불확도. 각 항목 원자료 not found. https://phm-europe.org/data-challenge-2022

### 1.3 Siemens AOI 실제 데이터 — 검사와 물리 오차를 분리할 때 유용 (신규)

Pfab, Korbinian; Eichler, Roman; Mallandur, Adarsh; Rothering, Marcel (2024), Data of automated optical inspection of surface-mounted technology electronic production, Data in Brief 53, 110110. https://doi.org/10.1016/j.dib.2024.110110 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10847760/ ; 버전 2 https://data.mendeley.com/datasets/99jzmh9658/2 ; 데이터 DOI https://doi.org/10.17632/99jzmh9658.2

| 항목 | 메타데이터 |
|---|---|
| 기간·크기 | 실제 Siemens 독일 생산라인 132일, 440,274행 |
| 행 단위 | AOI가 수동 검사로 보낸 납땜 검사 지점의 측정·라벨; 전체 생산 PCB 수가 아님 |
| 변수 | 검사 유형에 따라 x/y offset, 각도, 패드 크기 등의 영상 유도 특징; timestamp 및 class |
| 라벨 | class 0 false call, 1 true defect |
| 물리 단위 | 수치 특징을 개인정보/기밀 보호를 위해 [0,1]로 정규화; 원래 μm 환산 척도 not found |
| 취득 | Mendeley v2 Download All; 실제 파일명·바이트/다운로드 완료 not found |
| 권리 | 포털 CC BY-NC 3.0 표기 + Siemens 별도 법적 고지(해당 논문 관련 비상업 시험 목적 제한). 상업적 사용/모델 학습/재배포를 자유롭게 허용한다고 해석하지 않는다 |
| 알려진 결함 | 선택된 표본, 심한 불균형, 시간 분포 드리프트, 알 수 없는 비율의 사람 라벨 오류(저자 설명) |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10847760/ ; https://doi.org/10.1016/j.dib.2024.110110 ; https://data.mendeley.com/datasets/99jzmh9658/2

핵심 계산: 이 자료에서 n0/(n0+n1)은 수동 검사로 보내진 검사 지점에서의 false-call 비율이지 전체 실제 양품 중 오경보 확률 FP/(FP+TN)가 아니다. 전체 생산의 AOI 정상 사례가 누락되어 있으므로 TN 및 미검출 불량 FN은 이 모집단만으로 추정 불가하다. 정규화 변수 x'=(x−a)/(b−a)라고 가정하면 원래 물리 x를 복원하려면 a,b가 필요하다. 스케일을 임의 설정하면 물리 정확도 검증이 아니라 합성 시험이 된다. 권장: 시간 순서별 분할로 검사기의 조건부 판정 드리프트를 시험하고, 실제 부품 위치 모델과 별개의 observation adapter에서만 사용한다. E2 후보, 상업 권리 보류.

### 1.4 KUKA KR5 로봇 위치 정확도/반복성 원자료 — 개별 위치 계산의 강한 대리 벤치마크 (신규)

Riise, Jonathan (creator), Pierce, Gareth (supervisor), 2017, University of Strathclyde, Dataset for Pose Accuracy and Repeatability Study of a KUKA KR5 Robot, 측정일 2014-11-21. 논문: Morozov, Riise, Summan, Pierce, Mineo, MacLeod, Brown (2016), IEEE International Conference on Multisensor Fusion and Integration for Intelligent Systems (MFI), pp. 335–340, https://doi.org/10.1109/MFI.2016.7849510 . 데이터 DOI https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; 직접 포털 https://pureportal.strath.ac.uk/en/datasets/dataset-for-pose-accuracy-and-repeatability-study-of-a-kuka-kr5-r/ ; 원고 https://pureportal.strath.ac.uk/files-asset/65413498/Morozov_etal_MFI_2016_Assessing_the_accuracy_of_industrial_robots_through_metrology_for_the_enhancement_of_automated_non-destructive_testing.pdf

원자료 파일명과 크기(포털 표시값, 모두 CC BY 4.0):

| 파일 | 크기 | 사용 제안 |
|---|---:|---|
| kuka_path.txt | 657 bytes | 명령 위치·경로 읽기 |
| Kuka_RAW.csv | 498 KB | 로봇 내부 좌표 측정 |
| Leica_RAW.csv | 1.73 MB | 독립 레이저 트래커 좌표 |
| Vicon_RAW.csv | 489 KB | 독립 광학 측정 좌표 |
| Kuka_cut.csv | 3.09 KB | 선택된 측정값 |
| Leica_cut.csv | 3.35 KB | 선택된 측정값 |
| Vicon_cut.csv | 3 KB | 선택된 측정값 |
| Leica_to_kuka.csv | 3.08 KB | 좌표 변환 결과 |
| Vicon_to_kuka.csv | 3.08 KB | 좌표 변환 결과 |
| README.txt | 2.56 KB | 열 및 처리 설명 |

출처 https://pureportal.strath.ac.uk/en/datasets/dataset-for-pose-accuracy-and-repeatability-study-of-a-kuka-kr5-r/ . 다운로드는 포털 개별 파일 링크 이용. README.txt 직접 열기 시 403 오류가 발생하여 실제 CSV 열 배열과 파일 해시 확인은 not found. 저자는 MATLAB 2015a로 파생 데이터를 계산했다고 설명한다.

논문 §II(a,b), Fig.1–4, Table I 및 Eq.(1)–(4): ISO 9283:1998 방법에 맞춘 다섯 명령 자세, 30회 경로 반복, 자세당 100회 측정의 평균. Leica AT901-LR/T-MAC 레이저 계측 시스템의 명시 정확도는 4 m에서 ±10 μm이지만, 해당 실험의 TCP 교정 불확도는 0.32 mm로 보고되었다. 따라서 독립 센서의 명목 사양만으로 전체 측정 시스템 불확도를 대체할 수 없다. 논문은 자세/작업영역에 따른 오차 차이를 보고한다.

| Pose | KUKA 정확도(mm) | KUKA 반복성(mm) | Vicon 정확도(mm) | Vicon 반복성(mm) |
|---:|---:|---:|---:|---:|
| 1 | 1.3464 | 0.0472 | 1.5100 | 0.1448 |
| 2 | 0.5114 | 0.0522 | 0.3500 | 0.0240 |
| 3 | 0.6649 | 0.0452 | 1.7200 | 0.0156 |
| 4 | 0.3033 | 0.0847 | 2.8200 | 0.0180 |
| 5 | 1.1516 | 0.1193 | 1.9600 | 0.0400 |

위 숫자는 Table I의 보고값으로, 명령/로봇/독립 계측 프레임과 계산 관례는 논문과 README에 따라 재현해야 한다. PDF 텍스트 및 표를 열람했으나 해당 페이지 스크린샷 요청은 cache miss였으므로 원본 표의 시각적 이중검수는 미완료. 출처 https://pureportal.strath.ac.uk/files-asset/65413498/Morozov_etal_MFI_2016_Assessing_the_accuracy_of_industrial_robots_through_metrology_for_the_enhancement_of_automated_non-destructive_testing.pdf

프로젝트 적용: 두 센서의 서로 다른 기준 좌표계, 명령과 실제 피드백, 반복성 및 편향을 계산하는 일반 라이브러리 회귀시험에 매우 적합하다. 로봇의 공정/하중/크기/속도/기하가 SMT 마운터와 다르므로 이 표를 SMT μm 편심·정착 오차의 prior로 가져오지 않는다. 논문에 보고된 정적 위치 오차 약 1 mm와 정격 속도 100%의 경로 오차 4.5 mm도 대상 로봇 조건에 한정한다. 경로 중 동적 오차와 정착 후 오차가 다른 이유를 검증하는 계측 설계 사례로 사용한다. https://doi.org/10.1109/MFI.2016.7849510

## 2. 영상 벤치마크 — 부품의 위치를 읽는 능력과 부품을 움직이는 물리를 구별

### 2.1 SolDef_AI — 기존 조사에 나온 논문의 실제 배포 경로 추가 확인

Fontana, G.; Calabrese, M.; Agnusdei, L.; Papadia, G.; Del Prete, A. (2024), SolDef_AI: An Open Source PCB Dataset for Mask R-CNN Defect Detection in Soldering Processes of Electronic Components, Journal of Manufacturing and Materials Processing 8(3), 117. https://doi.org/10.3390/jmmp8030117 ; 기관 저장소 https://hdl.handle.net/20.500.14243/519134 ; 데이터 https://kaggle.com/datasets/f899d21ce26435a9aa74da20a1409641fcafee386bdaf980e451cdbd4d744e0c

저자 설명: 460 납땜 접합부를 서로 다른 시점 방향·조명으로 촬영한 총 1,150 이미지. 상부 영상 중 228장에는 부품과 PCB 패드 영역의 위치 및 정상/비정상 위치 라벨을 픽셀 polygon으로 표시했고, 45도 영상 중 200장에는 접합부 상태를 주석 처리했다. JSON 좌표는 원영상 픽셀 단위다. 논문에는 45도 접합부 검사에서 어려움이 있었다고 보고한다. 원자료 접근 링크는 논문 Data Availability Statement에서 확인했지만 Kaggle 직접 열람 실패(접근 불가). 데이터 고유 라이선스, 압축 크기, 원영상의 픽셀 길이 스케일과 소급 가능한 교정·불확도: not found. 논문 공개 라이선스를 데이터 권리로 자동 적용하지 않는다. 출처 https://www.mdpi.com/2504-4494/8/3/117 ; https://iris.cnr.it/handle/20.500.14243/519134

가능: 부품 및 패드 영역 검출/분할, 조립 위치가 정상인지 판정하는 영상 알고리즘의 기초 테스트. 주의: 여러 시점/조명의 동일 실물 영상이 train/test에 함께 들어가지 않도록 실물 부품 또는 보드 기준으로 분리해야 한다(제안). 데이터에 그러한 그룹 ID가 충분한지 not found. 불가능: 등록된 장착 전후 쌍, 명령 오프셋, 리플로 중 이동, 노즐 속도와 반복성 및 독립 μm 단위 정답. E2 후보(영상만), 공개 실측 물리 검증 아님.

### 2.2 FPIC — 실장 PCB 구성품의 분할 검증 (신규)

Jessurun, Nathan; Dizon-Paradis, Olivia P.; Harrison, Jacob; Ghosh, Shajib; Tehranipoor, Mark M.; Woodard, Damon L.; Asadizanjani, Navid (2023), FPIC: A Novel Semantic Dataset for Optical PCB Assurance, ACM Journal on Emerging Technologies in Computing Systems 19(2), Article 17. https://doi.org/10.1145/3588032 ; 원 데이터 포털 https://physicaldb.ece.ufl.edu/index.php/fics-pcb-image-collection-fpic/

기관 데이터 설명은 93개의 서로 다른 PCB(앞·뒷면), 고해상도 원영상 261장, 텍스트 및 실장 부품 포함 71,000 이상 주석 인스턴스를 명시한다. 저장소의 Download FPIC Dataset을 이용하고 등록·약관 및 압축 파일의 상세 manifest를 확인해야 한다. 직접 페이지 재열람 timeout이 있었고 검색 색인에 노출된 기관 메타데이터를 확인했다. 실제 다운로드 크기·데이터 라이선스의 전체 원문·부품 위치의 절대 길이 스케일 및 계측 불확도: not found. 보드 앞뒤는 시간 순서의 before/after가 아니다. 보드 종류가 다양하다는 사실만으로 리플로 실험 조건의 다양성을 주장하지 않는다.

가능: 부품 검출, CAD/이미지 대응의 탐색적 성능 측정, 여러 보드 도메인에서 분할 알고리즘 검증. 불가능: 실제 장착 명령, 기준점 오차, 부품 이동 속도, 리플로 전후 동일 부품 이동. E2 영상 후보. 출처 https://physicaldb.ece.ufl.edu/index.php/fics-pcb-image-collection-fpic/ ; https://doi.org/10.1145/3588032

### 2.3 PCB-SAID — 저가 카메라의 조립 방향 및 결함 검출 (신규)

Mineo, Raffaele; Sorrenti, Amelia; Faro, Robin; Mineo, Gabriele; Cancelliere, Francesco; Faro, Alberto (2025), PCB-SAID: A Low-Cost Camera-Based Dataset for Few-Shot SMD Assembly Inspection, IEEE/CVF ICCV Workshops, pp. 1362–1368. https://doi.org/10.1109/ICCVW69036.2025.00145 ; https://openaccess.thecvf.com/content/ICCV2025W/VISION%2725/html/Mineo_PCB-SAID_A_Low-Cost_Camera-Based_Dataset_for_Few-Shot_SMD_Assembly_Inspection_ICCVW_2025_paper.html

저자 초록에는 RGB 영상 175장, 부품 유형과 상태를 조합한 66개 세부 클래스를 명시한다. 위치 어긋남/회전/들뜸 및 결손/단락 상태와 정상 상태를 박스 및 polygon mask로 주석한다. 정규화된 카메라 조건이 아닌 저가 촬영·다양한 영상 조건에서 few-shot/일반 학습의 성능 격차, 희소·미세 결함과 domain shift를 저자가 보고한다. 공개 방식은 요청을 통한 제공이라고 명시한다. 누구나 즉시 내려받을 파일 URL, 데이터 라이선스, 기기 불확도, 이미지 크기 및 전체 바이트: not found. 요청 기반 자료와 실제 공개 원자료를 구분한다.

가능: 회전/어긋남 이미지 분류, 희소 결함·새 보드 인식 모델 평가. 불가능: 알려진 부품 장착 명령 및 리플로 전후 동일 물체 좌표, 시간과 공정 조건별 계수. 시각적 정상 판정과 μm 정확도는 다른 과제다. E0/요청 시 E2 후보. 출처 https://doi.org/10.1109/ICCVW69036.2025.00145

### 2.4 DeepPCB — 겉보기에는 정합 전후 영상이지만 M124 직접 검증에서 제외 (신규)

공식 저장소 https://github.com/tangsanli5201/DeepPCB ; 저자 논문명 On-line PCB Defect Detector On A New PCB Defect Dataset, 저자·연도·venue의 원 출판 서지 전체: 이번 조사에서는 not found. 공개 저장소 직접 확인. 1,500개 template/test 정합 영상 쌍, 640×640 pixel crop, CCD 해상도 약 48 pixel/mm, 정상 템플릿과 테스트 영상, 6개 bare-PCB 결함 클래스. 훈련 1,000, 시험 500쌍, PCBData/와 evaluation/gt.zip, 평가 도구 제공. 일부 결함을 수동 합성했다고 저자가 명시한다. 저장소 MIT 표기와 README의 데이터 연구 목적 전용 조건을 함께 확인해야 한다. 데이터 실제 압축 크기 not found.

계산 예: 명목 48 pixel/mm의 역수는 약 20.8 μm/pixel이다. 이는 실제 SMT 위치 오차 불확도가 아니라 bare-PCB 이미지의 명목 픽셀 간격이다. 템플릿 정합과 라벨 파서의 시험에는 활용 가능하나 리플로 전후 사진이라고 등록하면 잘못이다. 결함은 패턴 단선·단락 등이며 실장 부품의 이동 아님. 알려진 결함: 합성 결함 혼합, 실물 board 그룹 분리 확인 필요, 이미지 정합이 이미 수행되었다는 점 때문에 원래 정합 오차의 검증 자료도 아니다. 직접 M124 물리 검증에서는 제외한다. 출처 https://github.com/tangsanli5201/DeepPCB

### 2.5 실제 리플로 연구 중 가장 가까운 자료의 공개 여부 확인

| 연구 | 원자료에 가까운 위치 | 접근 및 한계 |
|---|---|---|
| PhyViT-GAN: Physics-Guided MobileViT-GAN for precise self-alignment image generation, IJAMT, 2026 | §3, Fig.2 post-AOI 영상, Fig.3 SPI 오프셋, Fig.4 pre-AOI x/y/θ, Fig.5 계측 배치, §6.1.2 2,250 RGB 100×100 픽셀 post-AOI 영상 | 논문 Data Availability가 비공개, 합리적 요청으로 접근 가능이라고 명시. 공개 raw CSV/영상/코드/데이터 라이선스 및 교정 불확도 not found. https://link.springer.com/article/10.1007/s00170-025-17227-7 |
| Kim, Jaewoo; Farrag, Abdelrahman; Zhang, Zhenxuan; Yoo, Yongho; Won, Daehan (2026), PI-UA-Opt, Journal of Manufacturing Systems 88, 1294–1311 | Experimental design and data description, Methodology, Results의 P1–P8 의도된 인쇄 오프셋 패턴, SPI/pre-AOI/post-AOI, 2D gradient 기반 합성 모델 | 발행사 공개 미리보기만 확인. 코드, 합성 생성기 및 실제 실험 파일, 라이선스·크기·계측 불확도 not found. 학습된 surrogate의 일반화 검증 미수행. https://doi.org/10.1016/j.jmsy.2026.08.004 ; https://www.sciencedirect.com/science/article/pii/S0278612526002165 |

PhyViT-GAN은 한 PCB의 세 부품군 자료, 80/20 무작위 분할을 설명한다. 저자가 극단적인 인쇄/장착 오프셋 및 다양한 생산 조건에서의 일반화에 한계가 있다고 기술한다. pre-AOI 좌표와 post-AOI 이미지를 사용했다고 해서 모든 원본 pre 이미지가 공개되었다고 추론하지 않는다. PI-UA-Opt에서 합성 데이터를 먼저 학습시키는 것은 프로젝트가 시뮬레이터를 검증할 실제 물리 정답이 자동 생성된다는 뜻이 아니다. 같은 모델에서 생성한 데이터에 다시 맞는 것은 코드 일관성 검증(E1)이다. 출처 https://link.springer.com/article/10.1007/s00170-025-17227-7 ; https://doi.org/10.1016/j.jmsy.2026.08.004

기존 M124에서 확인한 실제 공개 전후 도표를 원자료처럼 저장하지 않는다. Krammer & Illyefalvi-Vitéz (2008), Periodica Polytechnica Electrical Engineering 52, 67–75, Fig.10–13(특히 Fig.13 대응점) https://doi.org/10.3311/pp.ee.2008-1-2.08 ; He 등 (2021), SMTA Journal 34(2), Fig.8 및 Fig.11, Table III–V https://doi.org/10.37665/smt.v34i2.16 ; https://journal.smta.org/index.php/smt/article/download/16/10 . 일반 보고서가 이미 다룬 자료로 이번에는 데이터 접근 범위를 재분류한다. 개별 명령·원영상·정합 기준·기기 불확도를 하나로 묶은 공개 파일 not found. 집계 도표를 디지타이즈할 경우 그림에서 판독한 값임을 명시하고, 새로운 독립 측정값으로 취급하지 않는다.

## 3. 오픈소스 재사용 — 장착 정확도 계측 및 회귀시험

### 3.1 OpenPnP (가장 먼저 시험할 오픈소스)

공개 SMT 장착기 제어 소프트웨어 및 하드웨어 프로젝트. OpenPnP contributors, 버전별 소스 및 샘플, https://github.com/openpnp/openpnp ; GNU GPL v3 라이선스 전문 https://raw.githubusercontent.com/openpnp/openpnp/main/LICENSE.txt ; 릴리스 https://github.com/openpnp/openpnp/releases . 정확한 선택 버전/커밋, 소스 및 바이너리 다운로드 바이트 not found(실행하지 않음).

실행 절차: 공식 Quick Start에 따라 설치, 기본 가상 카메라/가상 노즐/피더 구성, samples/pnp-test/pnp-test.job.xml을 열어 가상 작업을 실행한다. 문서는 예제 환경의 8개 방향이 다른 보드와 9개 스트립 피더를 기술한다. 가상 피듀셜과 부품을 찾고 가상 기판에 장착한다. https://github.com/openpnp/openpnp/wiki/Quick-Start

| 문서 또는 경로 | 구현에 쓸 관측값 및 기능 | 검증 한계 |
|---|---|---|
| Fiducials | CAD 기준점·카메라 관측의 좌표 정합, 스케일/비직교 보정 | 실제 인증된 기준점 오차 원자료 not found. https://github.com/openpnp/openpnp/wiki/Fiducials |
| Nozzle Tip Calibration Setup | 하부 카메라의 각도별 중심 검출, 노즐 편심·카메라별 위치 오프셋, calibration invalidation | 회전 검출과 실제 장착 반복성은 다르다. https://github.com/openpnp/openpnp/wiki/Nozzle-Tip-Calibration-Setup |
| Calibration Solutions | 원형 테스트 물체를 회전·재배치하여 카메라-노즐 축 오프셋을 보정; 백래시와 이동거리별 시간/속도 그래프 | 각 기계별 보정 절차이지 범용 수치 라이브러리 아님. https://github.com/openpnp/openpnp/wiki/Calibration-Solutions |
| Backlash Compensation | 접근 방향, 접근 속도, 보정 오프셋 | 기계축 유격과 접근 이력의 영향을 별도 측정. https://github.com/openpnp/openpnp/wiki/Backlash-Compensation |
| Troubleshooting Placement Accuracy | 카메라와 노즐 위치 비교, z-height 및 units/pixel 설정 | 동일 Z 평면 밖으로 일반화하지 않음. https://github.com/openpnp/openpnp/wiki/Troubleshooting-Placement-Accuracy |
| User Manual | placements의 refdes, 부품, 보드 면, x/y, 각도, fiducial; job 구성 | 명령 좌표와 실제 계측 좌표 분리. https://github.com/openpnp/openpnp/wiki/User-Manual |

공개 문서의 노즐 교정은 최소 3개 회전 위치(-180°, -60°, 60°)를 예로 들며 더 높은 정확도를 위해 6개 분할을 제안한다. 탐지 실패를 걸러도 적어도 3개 측정값이 남아야 한다고 설명한다. 원형 테스트 물체는 시야의 70% 이하 크기를 권한다. 이는 절차의 설정값이지 교정 정밀도 범위가 아니다. 노즐 팁 형상의 검출 위치와 실제 접촉면 Z의 차이, 다중 노즐 Z축 비평행에 따른 시차, 낮은 영상 대비, 보정 오프셋 변경에 따른 기존 교정 무효화가 알려진 사용 제한이다. 출처 https://github.com/openpnp/openpnp/wiki/Nozzle-Tip-Calibration-Setup ; https://github.com/openpnp/openpnp/wiki/Calibration-Solutions

권고: OpenPnP의 기본 가상 예제로 좌표 import/보드면·각도·refdes 매핑 및 상태 재생을 비교(E1). 실제 장비가 있으면 독립 기준판과 원시 영상/노즐 각도/실제 이동 이벤트를 함께 기록하는 계측 adapter 후보. GPL 코드의 직접 결합·배포 의무를 검토하고 우선 별도 실행 도구 및 데이터 인터페이스로 평가한다. 코드 사용 가능성이 물리 검증 성공을 보증하지 않는다. 실제 코드 경로/테스트 함수의 전수 검토 및 가상 job 실행 성공: not found. https://github.com/openpnp/openpnp ; https://raw.githubusercontent.com/openpnp/openpnp/main/LICENSE.txt

### 3.2 OpenCV 교정 예제 — 영상 측정 모듈의 재현 가능한 최소 시험

OpenCV contributors, Victor Eruhimov의 camera calibration tutorial, OpenCV 4.13.0 문서 https://docs.opencv.org/4.13.0/dc/d43/tutorial_camera_calibration_square_chess.html ; 소스 https://github.com/opencv/opencv ; 라이선스 https://github.com/opencv/opencv/blob/4.x/LICENSE . 버전 4.x Apache 2.0 라이선스 적용 여부와 외부 데이터의 권리는 고정 버전 LICENSE를 취득한 뒤 검수. 튜토리얼의 data/chess 이미지와 chess_test*.jpg, calibrateCamera/solvePnP, 3 cm 체스보드 칸 크기 및 재투영 오차 계산 예제에 따라 실행한다. 실제 다운로드 이미지 수, 파일 크기 및 각 이미지의 인증 길이 불확도 not found.

수식(일반적인 카메라 투영 및 프로젝트 검증 정의):

$$
u_{ij}=\pi(K[R_i|t_i]X_j,D)+\eta_{ij},\qquad
\operatorname{RMSE}_{px}=\sqrt{\frac{1}{N}\sum_{i,j}\|\hat u_{ij}-u_{ij}\|^2}.
$$

K는 카메라 내부 행렬, D는 왜곡 파라미터, X_j는 기준 패턴 점(m), R_i,t_i는 자세와 이동(m), u는 픽셀 좌표, N은 평가에 사용한 코너 수, η는 픽셀 측정잔차. 재투영 RMSE는 픽셀 단위이고 물리 길이 정확도와 동일하지 않다. 평면 국부 스케일 s(m/pixel)가 알려진 경우에만 작은 국소 오차에서 δp≈sδu로 환산할 수 있다. 검증점 좌표는 적합에 사용하지 않은 독립 표준에서 측정한다. 배율·왜곡·초점·부품 높이 효과가 달라지면 재교정 또는 3D 모델이 필요하다. OpenCV 문서 및 GUM 근거 https://docs.opencv.org/4.13.0/dc/d43/tutorial_camera_calibration_square_chess.html ; https://doi.org/10.59161/JCGM100-2008E

가능: 핀홀 카메라 모형, 좌표 변환 코드, 이미지 정합 측정 모듈(E1) 및 현장 교정 데이터 생성. 불가능: 예제 체스보드로 실제 SMT 장착오차·페이스트 변위·리플로 시간상수 확인.

## 4. (a–c) 데이터에서 식별 가능한 축약 모델과 계측 계약

### 4.1 공정 경계, 물리 상태와 관측 상태

기존 보고서의 식을 간결하게 유지한다. 새 관점에서 중요한 것은 어떤 데이터가 각 항을 독립적으로 식별하는가이다.

$$
q=(x,y,\theta),\quad e=q-q_{\rm pad},\qquad
e_{\rm rel}=e_{\rm cmd}+J_f\delta f+b_h+b_n(\alpha)+Bz+\epsilon,
$$

$$
e_{\rm pre}=e_{\rm rel}+\Delta e_{\rm wet},\qquad
e_{\rm post}=e_{\rm pre}+\Delta e_{\rm reflow}.
$$

x,y 및 위치행 m, θ는 rad; 보고 시 μm/degree, 각도 차는 대칭과 극성 제약에 따라 wrap한다. e_cmd는 의도된 오프셋, J_fδf는 기준점 보정 오차, b_h,b_n은 헤드·노즐 편향, Bz는 실제 운전조건의 효과, ε는 조건부 잔차, Δe_wet은 해제 후 리플로 입구까지 이동이다. 위 모델은 프로젝트 제안으로, 계측 위치 분리의 근거는 https://arxiv.org/abs/2002.01527 ; https://github.com/openpnp/openpnp/wiki/Nozzle-Tip-Calibration-Setup ; https://doi.org/10.59161/JCGM100-2008E .

| 단계 | 직접 관측량·단위 | 취득 가능한 도구/자료 | 미확보 변수 |
|---|---|---|---|
| 피듀셜 정렬 | 실제 표준점과 변환 후 잔차 μm, θ rad | OpenPnP/Fiducials, OpenCV | 대상 장비 교정 원자료, U |
| 픽업·운반 | nozzle/head ID, 회전 α(rad), v(t)(m/s), a(t)(m/s²), 압력 Pa | OpenPnP 교정 절차; TUK 보드 장착 CT(s)·오류건수 | 생산 부품별 축 궤적, 흡착압력 |
| 해제 직후 | 실제 q_rel, 부품 L/W/H(m), 명령 및 Z 하중 N | OpenPnP job의 명령 좌표; 별도 실제 기준판 촬영 | 원자료의 실제 q_rel, 독립 불확도 |
| 인쇄→리플로 입구 | 패드별 SPI, 실제 q_pre 및 Δt(s) | PHME SPI; 일반 보고서 Cao | PHME q_pre 없음; 완전 대응 실측 not found |
| 리플로 및 냉각 | 독립 q_pre/q_post, 실제 부품 T(t)(K 또는 °C) | PhyViT-GAN 연구(비공개), TUK 제어 로그 | 공개 동일 부품 T(t)와 원영상 및 불확도 |
| 검사/불량 | 라벨, 재검, 수리, 시간 | PHME, Siemens, TUK, 영상 데이터 | 검사 누락 및 전체 모집단 진실값 |

출처 https://github.com/openpnp/openpnp/wiki/Calibration-Solutions ; https://github.com/Mint1125/TUK_PCA ; https://phm-europe.org/data-challenge-2022 ; https://doi.org/10.1016/j.dib.2024.110110 ; https://link.springer.com/article/10.1007/s00170-025-17227-7

### 4.2 피듀셜 및 노즐 교정 식과 독립 관측

평면 강체 좌표의 변환은 다음과 같이 적합한다(프로젝트 구현식):

$$
\hat R,\hat t=\arg\min_{R\in SO(2),t}\sum_{j\in F_{\rm fit}}\|z_j-(Rf_j+t)\|^2,\quad
r_j=z_j-(\hat R f_j+\hat t),\ j\in F_{\rm check}.
$$

f,z,t는 m, R은 무차원 회전행렬. F_fit과 F_check는 서로 겹치지 않는다. 피듀셜 RMSE_check = sqrt(sum ||r_j||² / |F_check|), 단위 m. 두 기준점 사이 D(m), 각각 독립 횡방향 표준불확도 σ_f(m), 작은 회전이면 σ_φ≈sqrt(2)σ_f/D(rad), 이는 회전 기하의 1차 유도다. 스케일/비직교가 의심되면 affine 후보 A를 강체와 비교하되 독립 검사점의 오차로 결정한다. https://github.com/openpnp/openpnp/wiki/Fiducials ; https://doi.org/10.59161/JCGM100-2008E

노즐 원형 회전 편심의 적합식(프로젝트 제안):

$$
z_k=c_0+R(\alpha_k)c_n+\eta_k,\quad
(\hat c_0,\hat c_n)=\arg\min\sum_k\|z_k-c_0-R(\alpha_k)c_n\|^2.
$$

z_k는 카메라에서 길이 좌표로 환산한 팁 중심(m), c_0는 회전축 중심(m), c_n은 편심 벡터(m), α_k는 명령/실측 회전각(rad), η_k는 잔차(m). 관측 노즐 원운동의 반경 ||c_n||과 지름 방향 최대 차 2||c_n||를 구분한다. 같은 각도의 반복 영상은 영상 검출의 반복성, 실제 픽업→회전→이동→해제 후 독립 계측은 기계 및 물체 반복성이다. 보정 학습과 독립 회전각 및 실제 장착 테스트를 분리한다. 출처 https://github.com/openpnp/openpnp/wiki/Nozzle-Tip-Calibration-Setup ; https://github.com/openpnp/openpnp/wiki/Calibration-Solutions

ISO 9283 로봇 자료를 이용할 때 Eq.(2)–(4)의 명령 위치 p_c와 n회 측정 p_i의 평균 μ_p, accuracy=||μ_p−p_c||를 계산한다. 반복 위치의 축별 s_j=sqrt(sum(p_ij−μ_j)^2/(n−1)), 단위 m 또는 mm. n은 같은 명령 자세의 반복 횟수. 별도 계산으로 거리 d_i=||p_i−μ_p||, r_rep=mean(d_i)+3 s_d를 프로젝트에서 시험할 수 있다. 원 논문의 Table I 재현은 해당 ISO 절차와 원 README의 집계 정의를 확정한 후 비교하며, 축별 s나 반경 정의가 동일하다고 가정하지 않는다. 근거 https://doi.org/10.1109/MFI.2016.7849510 ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f

### 4.3 속도와 유틸리티 — 데이터에 실제 단위가 존재하는지 확인

TUK의 장착 CT는 보드/헤드 수준 초이고 축 최고 속도 m/s가 아니다. N개 장착 성공부품과 생산 구간 t(s)에 대해 CPH=3600N/t로 처리량을 정의할 수 있다(프로젝트 정의). 다만 실제 N, 병렬 헤드와 대기·이송 시간 포함 범위를 확정하지 않으면 CPH도 재현 불가하다. 전력계가 기록한 P(t)(W)로부터 E=integral P(t) dt(J), E/N_good(J/성공 장착)를 정의한다. 공개 자료의 부품당 전력/압축공기·진공 유량과 위치 오차의 인과 계수는 not found. TUK OP(%)는 제어기 출력 비율이며 전력 W로 간주하지 않는다. 출처 https://github.com/Mint1125/TUK_PCA ; https://www.ipc.org/TOC/IPC-9850A.pdf

속도에 따라 달라지는 기계오차의 후보 식:

$$
e_{\rm rel}-e_{\rm cmd}-J_f\delta f-b_n
=b_h+\beta_v(v-v_0)+\beta_a(a-a_0)+\beta_d d_{\rm direction}+\epsilon.
$$

v(m/s), a(m/s²), 기준 v0,a0, d_direction∈{-1,+1}는 마지막 접근 방향의 무차원 부호. 위치행 β_v의 단위 s, β_a는 s², β_d는 m; 회전행은 각각 rad·s/m, rad·s²/m, rad. 이 식은 속도/방향 의존성을 계측하고자 하는 선형 후보이며 동적 서보 물리를 대체하는 보편식이 아니다. 교정 절차에서 속도별 백래시와 이동거리별 시간 그래프를 만들 수 있는 근거 https://github.com/openpnp/openpnp/wiki/Calibration-Solutions ; https://github.com/openpnp/openpnp/wiki/Backlash-Compensation . 공개 실측 SMT β_v, β_a, 노즐별 Σ, 마찰·흡착 계수 범위 및 신뢰구간: not found. 실제 운전조건의 설계행렬이 full rank인지 확인하고 속도와 가속을 항상 함께 변경한 로그로 각각의 기울기를 식별하려 하지 않는다.

### 4.4 리플로 이동 — 전후 자료와 시간 이력의 식별가능성

기존 일반 보고서에서 제안한 저차 모델의 데이터 식별 버전:

$$
e_{k+1}=e_{\infty}+\exp(-\lambda\Delta t_{\rm liq})(e_k-e_{\infty}),\qquad
\Delta t_{\rm liq}=\int_{t_k}^{t_{k+1}} I(T(t)>T_{\rm liq})\,dt.
$$

축마다 e,e∞(m 또는 rad), λ(s^-1), Δt_liq(s), T와 T_liq(K 또는 °C의 동일 단위). T_liq는 해당 합금/공정 조건에 맞는 별도 파라미터. 이 식은 상수 평형점과 λ, 과감쇠, 단일 연속 액상 구간 및 평면 이동이라는 제한된 가정에서 쓰는 프로젝트 제안이다. 실제 복원력과 평형은 단자/패드/솔더 기하에 의존하고 젖음 비대칭 및 tombstone에서는 별도 상태가 필요하다. 근거 https://doi.org/10.3311/pp.ee.2008-1-2.08 ; https://doi.org/10.1016/j.jmsy.2026.08.004 ; https://link.springer.com/article/10.1007/s00170-025-17227-7

전후 한 쌍만 있고 e∞가 알려져 있다면 r=(e_post−e∞)/(e_pre−e∞)라는 무차원 수축비를 계산할 수 있다. 0<r≤1, e_pre≠e∞, 일정 λ라는 조건에서 λ_eff=−ln(r)/Δt_liq. r<0, r>1, e_pre≈e∞, Δt_liq=0은 해당 식의 안정적 식별 범위 밖이다. e∞도 모르면 한 전후 쌍으로 두 계수를 독립 결정할 수 없다. 실제 부품 T(t) 대신 5분 샘플 오븐 PV를 넣으면 Δt_liq를 측정한 것이 아니다. 이 수식은 데이터 식별가능성의 수학적 분석이다. 범용 λ, 독립 강성/감쇠 측정치, 공개 레시피별 온도 범위에서의 유효 계수 및 불확도: not found.

### 4.5 수치 범위와 적용 한계의 요약

| 공개 숫자 | 출처 및 측정 조건 | M124에서 허용하는 해석 |
|---|---|---|
| 노즐 회전 측정 3~6개(설정 예), 원형 물체 최대 시야 70% 권고 | OpenPnP 카메라 교정 문서 https://github.com/openpnp/openpnp/wiki/Nozzle-Tip-Calibration-Setup ; https://github.com/openpnp/openpnp/wiki/Calibration-Solutions | 교정 계획의 시작 조건, 실제 μm 반복성 아님 |
| KUKA Table I의 위치 정확도 0.3033~1.3464 mm, 반복성 0.0452~0.1193 mm | Morozov 등 2016 §II, 다섯 자세 30반복, 특정 로봇 https://doi.org/10.1109/MFI.2016.7849510 | 계산 회귀시험의 실제 수치; SMT 계수로 이전 금지 |
| Leica 명목 ±10 μm(4 m), 실험 TCP 교정 0.32 mm | 동일 논문 §II(a,b) https://pureportal.strath.ac.uk/files-asset/65413498/Morozov_etal_MFI_2016_Assessing_the_accuracy_of_industrial_robots_through_metrology_for_the_enhancement_of_automated_non-destructive_testing.pdf | 전체 불확도가 센서 사양과 다를 수 있음을 보여주는 사례 |
| TUK 5분 간격 온도/제어 로그, 장착 CT 초 | 저자 저장소 https://github.com/Mint1125/TUK_PCA | 보드 운영 모델, 실제 축 속도와 부품 T(t)는 아님 |
| PHME SPI 체적 μm³, 높이 μm 및 % 오프셋 | https://phm-europe.org/data-challenge-2022 | 인쇄 입력 파서 및 분포; 배포 데이터의 실제 수치 범위 계산 미수행 |
| 공개 원자료에서의 fiducial σ, nozzle σ, β_v, β_a, λ, component-size별 계수 범위 | not found | null/NOT_CALIBRATED; 임의 수치 입력 금지 |

확립된 계측 원리와 일반적인 구현 관행은 적용 가능하지만, 모든 공개 데이터의 숫자를 한 장비 모델의 동일 조건으로 합치는 것은 허용하지 않는다. 계수의 시험 범위(부품 크기, 노즐, 방향, 속도, 하중, 온도·액상 시간, 인쇄 체적, 지지 조건)가 없으면 운영 범위를 자동 확장하지 않는다.

## 5. (d) 공개 등록 전후 이미지 판정표 — 무엇이 실제로 빠졌는가

| 자료 | 같은 실물 부품 pre/post? | 알려진 명령 위치? | 독립 길이 보정·불확도? | 원본 위치 및 공개 판정 |
|---|---|---|---|---|
| PhyViT-GAN | pre-AOI 위치 측정과 post-AOI 영상 수집; 두 단계 원영상 제공 not found | 실험 배치 설명 존재, 개별 명령 표 not found | 기기 종류는 명시, 불확도 not found | §3 Fig.2–5, §6.1.2; 비공개라고 명시. https://link.springer.com/article/10.1007/s00170-025-17227-7 |
| PI-UA-Opt | 전후 좌표 실험이 설명됨 | P1–P8 인쇄 패턴; 전체 개별 명령 not found | not found | 발행사 preview의 Experimental design/Results; raw·code not found. https://doi.org/10.1016/j.jmsy.2026.08.004 |
| SolDef_AI | 아니오, 실장 후 다양한 시점 | not found | not found | Kaggle 데이터 및 논문 주석 설명; raw 링크 접근 실패. https://doi.org/10.3390/jmmp8030117 |
| FPIC | 아니오, 보드 앞뒤 및 다양한 실장 기판 | not found | not found | 기관 Download FPIC Dataset. https://physicaldb.ece.ufl.edu/index.php/fics-pcb-image-collection-fpic/ |
| PCB-SAID | 아니오, 조립 검사 영상 | not found | not found | 저자 요청 방식. https://doi.org/10.1109/ICCVW69036.2025.00145 |
| DeepPCB | 템플릿/테스트 쌍, 부품 이동 아님 | not found | CCD 명목 해상도만, U not found | PCBData/, evaluation/. https://github.com/tangsanli5201/DeepPCB |
| TUK PCA | post 검사 이미지 색인, pre 이미지 not found | 부품별 배포 로그 없음 | not found | concat/aoi_image_index.csv 등, 이미지 실제 배포 확인 보류. https://github.com/Mint1125/TUK_PCA |
| PHME 2022 | 아니오, SPI/AOI CSV | not found | not found | data/ 폴더 7 ZIP, 암호 접근 보류. https://github.com/PHME-Datachallenge/Data-Challenge-2022/tree/main/data |
| 기존 Krammer/He 공개 실험 | 일부 전후 위치 도표와 집계 | 논문 일부 조건 | 전체 불확도 not found | 기존 보고서의 Figure/Table 위치, 원본 미확보. https://doi.org/10.3311/pp.ee.2008-1-2.08 ; https://doi.org/10.37665/smt.v34i2.16 |

따라서 사용자의 (d)에 대한 가장 중요한 결과: **공개로 취득 가능한 동일 부품의 등록된 실제 전후 원영상, 장착 명령, 실제 설정 이력, 기기 불확도를 함께 제공하는 패키지 — not found.** 공개 이미지를 시각적으로 정합하거나 모델로 생성하더라도 미공개 물리 정답을 만들어낸 것으로 취급하지 않는다.

원영상 검증 계약(제안): 각 데이터셋에 image_id, board_id, refdes, capture_phase, timestamps, image_hash, calibration_id, fiducial_fit_ids, fiducial_check_ids, pixel_to_board_transform, actual_pad_geometry, command_pose, measured_pose, U/covariance, failure/status를 저장한다. 동일 부품의 S3/S4/S5를 각 촬영계에서 독립 정합한다. 영상 측정오차 covariance Σ_pre,Σ_post 및 공유 보정항 Cov를 보존한다.

$$
\Delta p=p_{\rm post}-p_{\rm pre},\qquad
\Sigma_{\Delta}=\Sigma_{\rm post}+\Sigma_{\rm pre}-\operatorname{Cov}(p_{\rm post},p_{\rm pre})-\operatorname{Cov}(p_{\rm pre},p_{\rm post}).
$$

p(m), Σ(m²), 각도까지 포함할 경우 위치·회전 혼합 공분산의 단위를 축별로 기록. GUM 1차 전파 근거 https://doi.org/10.59161/JCGM100-2008E . 영상 분할 IoU=|A∩B|/|A∪B| (픽셀 집합 면적 비)와 중심점 길이 RMSE, 방향 오차를 별도 저장한다. IoU가 높아도 μm 단위 정밀도에 합격했다는 뜻은 아니다.

## 6. (e) 보류 검증 — 공개 계산 시험 및 실제 물리 시험의 분리

### 6.1 H124-SYN: 결정론적 좌표·상태 회귀시험(지금 작성할 수 있는 합성 계약)

이 시험의 모든 숫자는 설명용 설계값이다. 실제 기기 정확도·부품 규격이 아니다. 근거는 강체 정합/노즐 편심 구현을 재사용하는 OpenPnP 문서 및 불확도 원리 https://github.com/openpnp/openpnp/wiki/Fiducials ; https://github.com/openpnp/openpnp/wiki/Nozzle-Tip-Calibration-Setup ; https://doi.org/10.59161/JCGM100-2008E .

| 입력 | 동결할 설계값 |
|---|---|
| CAD 기준점 | (0,0), (100,0), (0,50) mm; 앞의 2개는 정합, 세 번째 독립 check |
| 합성 실제 변환 | R=R(90°), t=(20,30) mm |
| 기준점 관측 | 위 정확한 변환으로 생성; check는 변환 적합에 넣지 않음 |
| 노즐 회전 | α=0°, 90°, 180°, 270° |
| 합성 회전 편심 | c_n=(10,0) μm, c_0=(0,0) |
| 명령 부품 위치 | CAD (10,5) mm, θ*=0°; L=1.0 mm, W=0.5 mm |
| 사건 이력 | t=0 정렬, t=1 픽업, t=2 회전/운반, t=3 해제, t=4 pre-AOI, t=5 저장 복원; 초 단위. 외부 노즐/젖은 페이스트 오차 0인 결정론적 시험 |
| 정답 | 변환된 check=(-30,30) mm, 목표=(15,40) mm, 각도=90°. α=90°에서 편심=(0,10) μm. 회전 모델의 보정 후 목표 위치와 각도 비교 |
| 사전 공차 | 위치 잔차 0.001 μm 이하, 각도 10^-6 rad 이하(수치 오차용 제안; 제품 허용치 아님) |
| 추가 검증 | 동일 시드·저장 시각·이력 재생에서 사건/난수 상태/결과 동일 여부 |

독립 정답은 합성 강체 행렬의 닫힌 해에서 계산된다. 각도/미터/밀리미터 변환 및 편심 보정 방향, 보드 단위 공유 상태, 물리 초와 거시 틱의 구분을 시험할 수 있다. 이 시험에 합격해도 E1일 뿐이며 실제 측정 정확도는 검증하지 못한다. 실행 결과는 not found(프로젝트 구현 미수행).

### 6.2 H124-ROBOT: 실제 공개 위치 계측을 이용한 계산 재현 및 독립 조건 보류

자료: Strathclyde KUKA 데이터의 kuka_path.txt, Leica_RAW.csv, Kuka_RAW.csv, Vicon_RAW.csv, *_cut.csv 및 *_to_kuka.csv, README.txt. DOI https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f . 접근 실패한 README의 열 이름을 추정해서 읽지 않는다. 원 논문 §II(a,b), Table I, Fig.2–4, Eq.(1)–(4) https://doi.org/10.1109/MFI.2016.7849510 .

- 먼저 원 논문의 5개 자세 및 30회 반복에 따른 축별 위치/오차/산포를 재현하는 deterministic parser benchmark를 만든다. 공개 Table I의 값은 이미 알려졌으므로 이 비교는 블라인드가 아니다. Table I와 같은 집계 정의로 파생 수치를 재현할 때 허용할 수치 차이의 예: 보고 마지막 소수점의 반올림 단위 0.00005 mm와 계산 부동소수점 허용분(구현 전 고정). 정확한 원 집계 규칙을 확인하기 전 채택 금지.
- 별도 보류 시험은 Pose 5의 Leica 관측값 전체를 검증 담당자가 봉인한다. 명령 경로, 좌표 참조 및 t_i, 훈련 Pose 1–4의 위치 관측, 독립 변환 교정 자료만 모델 담당자에게 준다. 좌표 변환 적합 자체에 보류 관측이 들어갔는지 확인하고 들어갔다면 새로운 independent split 또는 신규 계측으로 변경한다.
- 관측량은 보류 명령 자세의 위치 편향 벡터 및 조건부 분포, 단위 mm와 μm. 관측오차 RMSE, bias, scatter를 별도 보고한다. 각축 계측 불확도 및 pose calibration이 공유하는 공분산을 이용한다. 대상 로봇의 허용 위치 오차를 실제 측정 용도에 맞게 별도로 정해야 한다. 수치 공차는 요구사항과 측정불확도 검토 전 not found, 채점하지 않는다.
- 원자료는 이미 공개됐으므로 엄밀한 의미에서 누구도 정답을 모르는 실험은 아니다. 봉인한 파일에 접근하지 않는 재현 절차로만 인정한다. 이번 조사에서 실제 봉인·적합·예측·개봉을 수행하지 않았다. SMT가 아닌 대리 계측 시험이며, M124 장착 물리 검증 통과로 기록하지 않는다.

### 6.3 H124-SMT-P: 장착 전 물리 시험(신규 실측 필요, 사전등록 초안)

공개 이미지의 부족으로 다음은 수집해야 할 최소 공개 재현 패키지의 제안이다. 프로젝트가 특정 장비의 운전조건을 아직 승인하지 않았으므로 v0,a0,진공,접촉하중 등 실제 설정값은 장비 로그에서 적재하여 동결한다. 기존 M124 모델을 채택한 상태에서 아래 설계는 계측 분리를 강화한다. 근거 https://www.ipc.org/TOC/IPC-9850A.pdf ; https://github.com/openpnp/openpnp/wiki/Calibration-Solutions ; https://doi.org/10.59161/JCGM100-2008E ; https://arxiv.org/abs/2002.01527 .

| 항목 | 사전등록 계약(제안 수치/조건) |
|---|---|
| 시험 대상 | 직사각형 1.00×0.50 mm 저항, 실제 패드 및 부품 개체 치수 측정. 부품 형상·질량·단자·극성 정의 동결 |
| 기계 계측 | 인증 기준판의 독립 fiducial check, 노즐 팁 각도별 영상, 실제 픽업/해제 반복. 마운터와 독립 카메라 사용 |
| 훈련 조건 | 동일 부품군, 승인된 정상 노즐/헤드 조합 및 2개 이상 실제 속도 모드와 마지막 접근 방향의 교차 조건; v/a/jerk/정착 시간은 실제 이력으로 기록 |
| 보류 입력 | 신규 기판/작업일과 같은 모델의 다른 노즐 또는 훈련과 겹치지 않는 운전 조합. 명령 오프셋 e_cmd=(+40,−20) μm, θ=+2° (합성 설계값, 실제 안전한 패드 범위 내임을 사전 확인 후 동결) |
| 입력 이력 | fiducial raw, transform/교정 시각, part/head/nozzle/feeder ID, 실제 속도·가속·흡착압력/하중 시간 이력, SPI 패드별 V1/V2와 좌표, release/pre 촬영 시각 및 운반 상태 |
| 측정 정답 | 독립 실제 q_rel 및 q_pre: x,y(μm), θ(deg); 각 단계의 등록 원영상과 calibration uncertainty, 실패·결손·탈락 |
| 예측 | q_rel와 q_pre의 평균·공분산·예측구간, 실패 사건의 확률. q_pre 정답 또는 post-AOI를 장착 예측 입력으로 사용하지 않는다 |
| 표본 | 독립 보드/일자/노즐 조합별 반복, 사전 power 또는 정밀도 설계로 보드 수 결정. 실제 표본 크기 not found |
| 사전 공차 | 제품 도면의 위치·회전 허용 여유에서 모델오차 예산을 먼저 배정. 아래 수치 예시는 제품 승인과 불확도 검토 전 미채택 |

H124-SMT-R은 별도 팔로 두며 H124-SMT-P의 독립 pre-AOI 관측을 리플로 모델의 입력으로 삼는다. 해당 부품군과 합금·페이스트 실제 인쇄량·패드·오븐 실제 보드 T(t)·운반/냉각 시간을 동결하고, post 위치 및 Δe_reflow만 보류한다. 훈련과 같은 열 이력의 새 보드 및 별도 승인된 열 이력 조건을 분리한다. 현재 공개 자료에서 입력을 모두 실제 숫자로 채운 독립 case는 not found. 사전 실측 후 모델 계수를 봉인하지 않은 채 시험을 시작하지 않는다.

### 6.4 오차 단위와 사전 공차 결정

각 위치축 j 및 각도축에 대해 보류 n개의 실제값 y_ij와 동결 평균예측 μ_ij:

$$
\mathrm{Bias}_j=\frac{1}{n}\sum_i(\mu_{ij}-y_{ij}),\quad
\mathrm{RMSE}_j=\sqrt{\frac{1}{n}\sum_i(\mu_{ij}-y_{ij})^2},\quad
\mathrm{RMSE}_{xy}=\sqrt{\frac{1}{n}\sum_i[(\mu_{ix}-y_{ix})^2+(\mu_{iy}-y_{iy})^2]}.
$$

위치 μm, θ는 degree 또는 rad, 같은 물리 단위를 유지. n은 해당 측정의 유효 성공 장착 수. 모든 시도 N_attempt와 실패 수를 별도로 남긴다. 확률 모델은 개별 난수 예측이 개별 실물 난수와 일치해야 한다고 요구하지 않고 분포의 평균, 산포, 공분산, 사전 선택된 예측구간 coverage를 평가한다. 측정 시스템의 불확도는 단위와 포함인자를 명시한다. 근거 https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.1109/MFI.2016.7849510 .

판정 예(설계 예시, 제품 규격 아님): 제품 설계자가 폭 방향 실제 허용 위치 여유를 50 μm로 승인하고 그 절반을 모델에 배정하는 경우 δ_W=25 μm. 독립 측정의 확대불확도가 U_W=10 μm이고 사전 채택한 보수적인 개별 잔차 guard band |r_W|+U_W≤δ_W를 사용할 경우 관측 잔차 한도는 15 μm. 이 수치는 가정에서 계산했으며 실제 공차나 IPC 기준이 아니다. 표본 RMSE의 보류 판정에는 사전 선택한 보드 단위 신뢰상한과 측정불확도 예산을 별도로 적용한다. 제품별 승인값 및 실제 U not found. U가 δ에 비해 지나치게 크면 결론을 PASS가 아니라 INDETERMINATE로 둔다.

노즐/보드 공유 효과 때문에 같은 기판의 부품 n개를 완전히 독립된 n개 장비시험으로 가정하지 않는다. 보드 단위 재표집 또는 계층 모형을 사전등록한다. 모델 적합, 좌표 보정, 하이퍼파라미터 선택, 결함 라벨 검수, 공차 선정 모두 보류 정답의 개봉 전에 끝낸다. 기존 baseline(명령+보정 평균, 리플로 이동 0), 조건부 확률 모델, OOD 반환 모델을 같은 데이터에서 비교한다. 위 판정 방식은 프로젝트 설계 제안이고 실제 합격률은 not found.

## 7. 재현 패키지·저장소 도입 순서 및 승인 규칙

### 7.1 추천 데이터 패키지 구조(프로젝트 제안)

- manifest.json: dataset_id, version/commit_sha, source_url, authors/year/venue, license_code, license_data, rights_status, downloaded_at, file_sha256, byte_count, row_count, source_locator, known_defects, data_origin(real/synthetic/digitized).
- calibration/: 인증 기준판 좌표, 원영상, 픽셀→PCB 변환, 불확도·공분산, 사용한 적합/검사점 ID.
- design/: CAD, footprint, 측정한 부품 치수, 실제 명령 레시피, 좌표계 정의.
- process/: timestamped settings/measurements, SPI, nozzle/head/feeder, actual axis history, release, transport, thermal history, failure reason.
- observations/: 원시 pre/post 이미지, 독립 pose 참조 및 검사 결과, raw/derived 구분.
- split/: train/validation/heldout ID, split 기준, embargo 기록, 모델 버전 및 해시.
- predictions/: 동결 모델 출력과 난수 상태, 물리 시각, units, prediction uncertainty.
- verdict/: 사전등록 intended use, 기준 모델, 허용오차 및 불확도, 독립 실행과 최종 판정.

이 구조는 공통 엔진의 좌표·물리 시간·상태 소유권 및 저장 복원에 맞춘 설계 선택이다. 실제 부품의 상태와 검사기의 측정 레코드를 분리하고 동일 장착 사건에서 새로운 위치 오차를 매 틱 다시 뽑지 않도록 한다. 데이터가 허가되지 않으면 원본 대신 취득 주소·해시·재현 스크립트만 등록할 수 있는지 권리 검토한다. 근거 https://github.com/openpnp/openpnp/wiki/Quick-Start ; https://doi.org/10.59161/JCGM100-2008E ; https://github.com/PHME-Datachallenge/Data-Challenge-2022 ; https://data.mendeley.com/datasets/99jzmh9658/2

### 7.2 순서

| 우선순위 | 대상 | 결과물과 합격 범위 |
|---|---|---|
| P0 | OpenPnP 가상 job, H124-SYN | 좌표·이벤트·재생 회귀시험, E1 |
| P0 | KUKA CC BY 4.0 원자료 | 물리 단위 파서 및 위치/반복성 계산 재현, SMT 외부 대리 E2 |
| P1 | TUK PCA | 접근·권리 확인, 보드 연결 분모/결함 사건 검수, CT/오류 운영 모델 후보 |
| P1 | PHME 2022 | 합법적 접근/암호 확인, SPI 입력 및 quality observation adapter 평가 |
| P2 | Siemens/영상 데이터 | 비상업 조건 및 별도 권리 확인 후 검사기·인식 알고리즘 시험 |
| P0 물리 승인 게이트 | H124-SMT-P/R | 같은 부품의 독립 측정으로 실제 물리 모델을 검증. 공개 대리 자료로 대체 불가 |

자료 근거 URL: https://github.com/openpnp/openpnp/wiki/Quick-Start ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; https://github.com/Mint1125/TUK_PCA ; https://github.com/PHME-Datachallenge/Data-Challenge-2022 ; https://data.mendeley.com/datasets/99jzmh9658/2 ; https://doi.org/10.59161/JCGM100-2008E

## 8. 조사 한계 및 최종 판정

검색 범위: SMT placement accuracy, self-alignment reflow, registered before/after images, SPI AOI public dataset, PCB assembly image dataset, placement calibration, nozzle repeatability, industrial robot pose accuracy/repeatability open data, dataset license/competition 및 공개 GitHub. 기존 보고서의 URL 목록을 확인하고 새 자료 중심으로 검색했다. 공개 검색 색인과 원문 열람이 가능한 범위에서만 판단했다. PhyViT-GAN의 Data Availability, Strathclyde 포털 및 KUKA 원 논문의 §II와 Table I, PHME 공식 설명/저장소의 data 폴더, Mendeley의 명시 라이선스·별도 법적 고지, OpenPnP GPL 전문을 직접 확인했다. 일부 자료의 발행사/Kaggle/기관 사이트에서 cache miss, 403, 429, timeout 또는 CAPTCHA가 있었다. KUKA PDF의 스크린샷은 요청했지만 실패했다. TUK 상세 README 검색 색인과 직접 열린 이전 README 사이에 버전 차이가 있어 수치·파일 경로·데이터 권리는 실제 고정 commit 파일을 내려받아 재검증해야 한다. 압축 자료의 해제 및 데이터 파일 실행, 수치 추출 실험, 소스 코드 전수 검토, 현장 측정, 독립 보류 시험은 미수행.

not found: 모든 요구를 충족하는 공개 등록 pre/post 이미지 데이터셋; 실제 SMT 명령 및 독립 q_rel/pre/post와 보정 불확도·속도/가속·진공·실제 부품 T(t)의 결합 공개 파일; 범용 피듀셜 및 노즐 반복성·속도 기울기·리플로 시간상수의 독립 측정 범위; 공개 영상 데이터의 완전한 데이터 권리 및 계측 불확도; 자체 프로젝트의 제품별 모델오차 허용값 및 실측 합격 결과. 각 자료별 미발견 항목은 위 표에 명시했다.

본 보고서에서 사용자 승인 없이 선택한 설계: 증거 E0–E4 등급, OpenPnP 우선 사용, KUKA 대리 벤치마크, 합성 및 실측 홀드아웃 분리, 사전 공차 예시, 데이터 패키지 구조. 실제 장비·제품·상업적 권리 승인과 독립 실험 결과에 따라 수정해야 한다. 이 조사가 공통 엔진의 물리 정확도를 승인하는 근거는 아니다.

## 9. 이 시각이 우리 사례에 바꾸는 것 — 권고별 최종 출처 표

| 우리 사례에 바꾸는 것 | 출처 URL | 판정 |
|---|---|---|
| 가상 장착 job으로 피듀셜·보드면·좌표·상태 회귀시험을 먼저 구성 | https://github.com/openpnp/openpnp/wiki/Quick-Start ; https://github.com/openpnp/openpnp/wiki/Fiducials | E1, 실제 물리 아님 |
| 노즐 편심·실제 기계 반복성·카메라 검출을 분리 계측하고 속도/방향별 백래시를 보존 | https://github.com/openpnp/openpnp/wiki/Nozzle-Tip-Calibration-Setup ; https://github.com/openpnp/openpnp/wiki/Calibration-Solutions ; https://github.com/openpnp/openpnp/wiki/Backlash-Compensation | 계측 코드/절차 후보 |
| 원자료가 있는 독립 로봇 위치 벤치마크로 정확도·반복성 계산을 회귀시험하되 SMT 계수를 전용하지 않음 | https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; https://doi.org/10.1109/MFI.2016.7849510 | CC BY 4.0 대리 E2 |
| 국내 생산라인 CT/오류/리플로 제어 데이터 사용; 시간 매칭과 분모 오류 검수 | https://github.com/Mint1125/TUK_PCA ; https://ras.papercept.net/conferences/scripts/rtf/ICCAS2026_ContentListWeb_3.html | 운영 후보, 원파일·권리 확인 |
| SPI 인쇄 입력과 후공정 검사 분류를 별도 연결; pre-AOI 없는 자료에서 장착 물리 계수를 fitting하지 않음 | https://phm-europe.org/data-challenge-2022 ; https://github.com/PHME-Datachallenge/Data-Challenge-2022 | 권리 및 접근 보류 |
| 수동 검사 선별 및 정규화 자료의 false-call 비율을 실제 불량률로 해석하지 않음 | https://doi.org/10.1016/j.dib.2024.110110 ; https://data.mendeley.com/datasets/99jzmh9658/2 | 검사 어댑터 전용, 사용 제한 |
| 부품 영상 검출 및 분할 평가를 물리 위치 변화 검증과 분리 | https://doi.org/10.3390/jmmp8030117 ; https://doi.org/10.1145/3588032 ; https://doi.org/10.1109/ICCVW69036.2025.00145 ; https://github.com/tangsanli5201/DeepPCB | E0/E2 영상, 일부 접근/권리 보류 |
| 실제 pre/post 연구도 데이터가 비공개이면 재현 패키지로 승격 금지 | https://link.springer.com/article/10.1007/s00170-025-17227-7 ; https://doi.org/10.1016/j.jmsy.2026.08.004 | 공개 raw not found |
| 합성 검증과 사전등록 신규 실측을 분리, 독립 교정·공분산·제품별 공차 계약 적용 | https://doi.org/10.59161/JCGM100-2008E ; https://www.ipc.org/TOC/IPC-9850A.pdf ; https://docs.opencv.org/4.13.0/dc/d43/tutorial_camera_calibration_square_chess.html | SMT 물리 합격 미확보 |
