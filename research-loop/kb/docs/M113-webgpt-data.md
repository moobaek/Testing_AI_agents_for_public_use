---
id: M113-webgpt-data
question_id: M113
domain: manufacturing-processes
source: webgpt-data
title: 프레스 스트로크의 성형력과 유압 에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HYDRAULIC_PRESS 행의 공정 모델·실측 연결 한계
---
# M113 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M113 연구보고서 — 판재 성형 1스트로크 에너지 모델의 재사용 가능한 실측 자료, 벤치마크 및 공개 코드

조사일: 2026-11-29. Deep Research 미사용. 대상은 냉간 판재 성형, 특히 유압 구동 프레스이다. 기계식 프레스 및 별도 유압 시험기는 보조 검증 대상으로 분리한다.

## 0. 결론: 완전한 정답지 하나 대신 독립 부분 정답지 세트

기존 총론을 GitHub master의 research-loop/results/M113/webgpt.md에서 읽었다(원본 blob 9dd5f8805b4864a20fd5b2392a8586cb3cd7dbfe, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M113/webgpt.md). 총론의 ISO 표준, Lohse, Zhao, Kauranne 등의 원리를 반복 조사하는 대신 실제 재사용 가능한 파일의 구조, 라이선스, 비교 시험과 접근 제한을 중심으로 조사하였다.

**핵심 결과는 RDDAC의 실제 펀치 위치·총 프레스 힘 열, ESAFORM EXACT의 하중–변위 실험, NUMISHEET 2025의 맹검 성형력 벤치마크, ZeMA의 압력·유량·모터 전력 동기 사이클, DDACS의 수치해석 대응 자료 및 공개 유압 라이브러리를 서로 다른 검증 계층으로 연결할 수 있다는 것이다.** 반면 하나의 실제 판재 성형 스트로크에서 양측 압력, 램 변위, 인입 유효전력, 원시 시간축, 센서별 불확도가 모두 확보된 재배포 가능한 데이터는 이번 검색에서도 **not found**이다.

특히 기존 보고서에서 램 변위 채널 미확인으로 남긴 RDDAC에 대해 공식 HDF5 스키마의 punch_pos [mm] 및 total_force [kN]를 확인했다. 기존 전력 논문 Carrillo 등의 후속 Zenodo 등록본도 발견했으나, 해당 파일은 저장소에서 Restricted로 표시한다. 이 두 가지는 기존 총론의 증거 목록을 갱신할 만한 결과이다.

출처: https://rddac.readthedocs.io/en/latest/hdf5-structure/ ; https://zenodo.org/records/18369327 ; https://doi.org/10.5281/zenodo.6874577 ; https://doi.org/10.1007/s12289-026-01984-1 ; https://doi.org/10.24432/C5CW21 ; https://doi.org/10.18419/DARUS-4801 ; https://github.com/modelica-3rdparty/OpenHydraulics .

판정 구분:
- 확립: 에너지·동력의 물리 정의, 단위, 경계.
- 실측: 데이터 생산자가 특정 조건에서 계측한 결과.
- 통상/권고: 본 프로젝트의 구현·검증·데이터 관리 방식.
- 조건부/논쟁 가능: 경험계수의 전용, 보간·외삽, 계측 경계 해석, 모형 형태.
- not found: 이번 조사에서 해당 항목을 확인하지 못함. 부존재의 증명은 아니다.

접근 수준은 P(공개 원시 파일의 저장소/스키마 확인), G(공개 그림 또는 집계), R(접근 제한/확인 실패), S(합성·수치해석·소프트웨어)로 별도로 표기한다. P라 해도 파일 바이너리를 실제 다운로드·실행하지 않았다면 그 사실을 표시한다. 공개 자료의 논문과 데이터와 소프트웨어 라이선스를 별도 관리한다.

## 1. 재사용 증거 목록 및 획득 방법

| ID / 자료 | 종류 및 접근 방법 | 라이선스 및 크기 | 검증 가능한 것 / 불가능한 것 | 원 출처 |
|---|---|---|---|---|
| D01 EXACT, Vincze 등, 2022, Zenodo / ESAFORM 2021 | P 후보. Zenodo의 Porto_cup drawing information.zip, 파일 식별 PDF, 소재 시험 ZIP 다운로드 | 공개 레코드, 개별 데이터 라이선스 not found(429 접근 제한, 재배포 보류). 파일 총 648.8 MB, Porto 묶음 608.3 kB | 실험 펀치력–변위, 형상, 소재 모델. 유압 펌프 및 실전력 검증 불가 | https://zenodo.org/records/6874577 ; https://doi.org/10.1007/s12289-022-01672-w |
| D02 NUMISHEET 2025 Scientific Benchmark, Maier 등, 2026 논문 / Zenodo | P 후보. 소재 교정 세트 및 MUC 검증 세트; 버전 DOI로 취득 | Aalto 메타데이터 CC BY 4.0; 파일 크기·목록 not found(Zenodo 접근 실패) | 독립 성형력 및 변형률 예측, 블라인드 절차; 전력 없음 | https://research.aalto.fi/en/datasets/numisheet-2025-scientific-benchmark-dataset/ ; https://doi.org/10.5281/zenodo.18431261 ; https://doi.org/10.1007/s12289-026-02026-6 ; https://doi.org/10.1007/s12289-026-01984-1 |
| D03 RDDAC, Baum·Heinzelmann, 2026, DaRUS | P. 공식 Python 패키지, sample.zip, HDF5, manifest, 인덱스 | 데이터 CC BY 4.0, 코드 MIT; 9,000건, 압축 약 87 GB, 작은 묶음 약 174 MB | 시간–펀치 위치–총 힘, 초기 두께, 윤활, 성형/절단 후 형상. 전기·압력 없음 | https://doi.org/10.18419/DARUS-5589 ; https://github.com/BaumSebastian/RDDAC ; https://rddac.readthedocs.io/en/latest/ |
| D04 DDACS, Baum·Heinzelmann, 2025, DaRUS | S. HDF5와 Python 도구, small teaser | 데이터 CC BY 4.0, 코드 MIT; 32,466 시뮬레이션, 약 640 GB, 예제 22 MB | FE 대리모델·재현성 및 형상 상태, 실측 전력이나 독립 실험 정확도 아님 | https://doi.org/10.18419/DARUS-4801 ; https://github.com/BaumSebastian/DDACS ; https://ddacs.readthedocs.io/en/latest/dataset/ |
| D05 ZeMA/UCI hydraulic condition monitoring, Helwig 등, 2015 연구/2018 등록 | P. UCI Download 또는 ZeMA data.zip, 탭 구분 행렬 및 profile.txt | CC BY 4.0, UCI 73.1 MB 또는 ZeMA 76.6 MB; 2,205개 60 s 사이클 | 압력, 유량, 모터 전력, 유온 및 고장 조건별 유압 회로 손실; 성형력·램 위치 없음 | https://doi.org/10.24432/C5CW21 ; https://zenodo.org/records/1323611 ; https://doi.org/10.1109/I2MTC.2015.7151267 |
| D06 Aviation piston pump, Jiming Ma, 2025, Mendeley Data V1 | P 후보. Download All 및 valid segments ZIP | CC BY 4.0, 187 MB; 표본 수 not found | 압력·유량·회전수·토크·온도의 펌프 성능 후보; 시험의 정확한 실물/모사 성격과 위치·단위 확인 필요 | https://data.mendeley.com/datasets/xw8gjjk9km/1 ; https://doi.org/10.17632/xw8gjjk9km.1 |
| D07 Multi-stage transfer press setup, Nagel 등, 2026, LUIS | P 후보. Processed Measurements as HDF5 Files 및 Dataset Format Description.md | CC BY 3.0; 문서 4 kB, HDF5 총량·건수 not found | 다단 성형력·변위와 단계별 형상 연결; 압력 및 유효전력 없음/미확인 | https://data.uni-hannover.de/en/dataset/press-set ; https://doi.org/10.25835/r9yt5ut7 |
| D08 Carrillo González·Díaz-Dorado, 2026, Zenodo | R. 레코드 공개, 파일 Restricted. 소유자 권한 요청 필요 | 대학 기록에는 CC BY 4.0, 저장소 파일 권리 미확인; 저장소 data volume 2.0 GB, 4,907개 4분 기록 | RMS 전기량 및 생산시간 분석 후보. 위상/유효전력·압력·변위 미확인 | https://zenodo.org/records/18369327 ; https://portalcientifico.uvigo.gal/documentos/6977a2dfb76dea43386c071c?lang=es ; https://doi.org/10.3390/en16196972 |
| D09 Hercík·Svoboda, 2023, Data 8(4), 72 | R. 논문 Data Availability의 Drive 폴더, 직접 열기 실패 | 공개 일부 자료의 명시적 데이터 라이선스·실제 파일 수와 용량 not found | 산업 프레스의 압력·위치·전압/전류 후보; 동기 유효전력 확인 안 됨 | https://doi.org/10.3390/data8040072 ; https://drive.google.com/drive/folders/1D7IIgGiojowqyr2a4Aqt3KmV3e9BPRt3 |
| T01 OpenHydraulics v2.0.0 | S. GitHub release, Modelica 4.0.0 기반 모델과 DevelopmentTests | BSD-3-Clause(v2); 다운로드 크기 not found | 유압 회로 모델 검산, FMU 후보; 프레스 실측 보정값 제공하지 않음 | https://github.com/modelica-3rdparty/OpenHydraulics ; https://build.openmodelica.org/Documentation/OpenHydraulics.html |
| T02 Hopsan, Linköping University | S. 소스/공식 release, CLI, 예제 모델, CSV 출력/FMI | Core·CLI·기본 컴포넌트 Apache-2.0, GUI GPL-3.0; 배포판 크기 not found | 동적 압력·유량·실린더 위치 및 손실 계산 비교; 실험 정답지 아님 | https://github.com/Hopsan/hopsan ; https://github.com/Hopsan/hopsan/blob/master/Models/43valve_animation.hmf |

위 목록은 다운로드 가능한 경로를 찾은 것과 실제 파일 내용의 검수를 구분한다. 특히 D01, D02, D06, D07, D09는 원본 바이너리 및 센서 교정 정보를 열어 확인하지 못했다. 공개 데이터와 사용 가능 데이터는 동일하지 않다. D08은 메타데이터 공개만으로 다운로드 가능하다고 판정해서는 안 된다. 현재 조사는 데이터 파일을 저장소에 복제하지 않고 보고서만 작성한다.

## 2. (a) 실측 경계와 데이터 계약 — 데이터별 관측량을 혼용하지 않기

### 2.1 경계

- B1: 판재·공구 접촉 경계. 펀치 이동과 하중, 블랭크홀더 및 쿠션의 기계적 일. 부품 초기 및 최종 상태.
- B2: 프레스 본체 전체 전기 인입 경계. 접근, 성형, 유지, 감압, 복귀, 유휴가 포함된 기준 위치/저장 상태에서 다음 같은 기준 상태까지.
- B3: 이송·로봇 등 포함 범위를 명시한 셀 경계. B2와 다른 분모 사용.

위 구획은 본 연구의 구현 권고이고 에너지 측정 경계 설정의 표준 참고는 ISO 14955-2:2018 및 ISO 14955-4:2019의 공식 범위이다. https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/68764.html . D01/D03은 주로 B1, D05는 B2의 구성 회로와 유사하지만 B2 자체가 아니며, D08은 기계식 프레스의 전기 서브시스템이다.

| 필요량 | 계측 방식 / 실제 자료에서 읽을 위치 | 단위 및 주의 |
|---|---|---|
| 초기 두께 h0 | 여러 위치에서 외측 마이크로미터, 로트 및 방향 기록. D01 논문 Table 7·Fig.17, D03 sheet_thickness/data의 위치와 두께 | 내부 m, 데이터 μm 또는 mm |
| 최종 두께 hf | 독립 두께 계측/교정된 스캔을 형상 기준에 정렬. D01 Fig.22–23 | m 또는 mm, 초기 동일 물질 위치와 단순 공간 위치 구별 |
| 펀치/램 위치 x(t) | 엔코더 또는 선형 센서, 기준과 부호 고정. D03 force/data의 punch_pos, D07 단계별 displacement | m 또는 mm; 펀치 실제 위치인지 램 명령인지 구분 |
| 하중 F(t) | 교정된 로드셀, 펀치와 홀더/쿠션 분리. D01 Fig.18, D03 total_force 및 load_cell_1..4 | N 또는 kN; 총 프레스력과 펀치 단독력 동일시 금지 |
| 압력 p(t) | 실린더 A/B와 펌프 입출구, 귀환측 압력 측정. D05 PS1..PS6, D09 논문 Table 1 | Pa 또는 bar, 위치·기준압·유효면적 필수 |
| 유량 Q(t) | 실제 분기/펌프 입출구 계측. D05 FS1, FS2; D06 후보 | m³/s 또는 L/min; 압력 센서와 포트 대응 확인 |
| 전력 P(t) | 전원 경계에서 3상 유효전력계. D05 EPS1은 모터 전력, D08은 공개 메타데이터에 U/I | W; 전압·전류 RMS는 유효전력과 다름 |

근거: https://doi.org/10.1007/s12289-022-01672-w ; https://rddac.readthedocs.io/en/latest/hdf5-structure/ ; https://data.uni-hannover.de/en/dataset/press-set ; https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems ; https://doi.org/10.3390/data8040072 ; https://zenodo.org/records/18369327 ; 두께 측정 기기 표준 범위 https://www.iso.org/standard/77951.html .

필수 메타데이터(프로젝트 제안): source_version, sha256, source_license, press_id, die_id, part_id, stroke_id, phase, t_s, x_m, F_N, p_A_Pa, p_B_Pa, p_supply_Pa, p_return_Pa, Q_m3s, n_rev_s, torque_Nm, T_oil_C, P_grid_W, P_motor_W, h0_m, hf_m, calibration_id, sensor_latency_s, quality_flag, boundary_id, origin(raw/derived/synthetic), uncertainty, preprocessing_hash. 없는 필드는 null로 보존한다. 채널 의미와 센서 위치가 다르면 단위가 같아도 결합하지 않는다.

### 2.2 D03의 원시 구조와 재사용 시 함정 (기존 조사에 추가)

Baum, Sebastian; Heinzelmann, Pascal (2026), Real Deep Drawing and Cutting (RDDAC) Dataset, DaRUS V2, DOI https://doi.org/10.18419/DARUS-5589 . 관련 논문 Baum, Heinzelmann, Clauß et al., 2026, Transactions of the Indian Institute of Metals 79, 176, https://doi.org/10.1007/s12666-026-03870-5 .

공식 스키마에는 다음이 명시된다. https://rddac.readthedocs.io/en/latest/hdf5-structure/

| 그룹/열 | 의미, 단위 | 계측/사용 주의 |
|---|---|---|
| force/data, time | s | 가변 길이 시간 배열 |
| force/data, load_cell_1..4 | kN, 네 블랭크홀더 로드셀 | 펀치 하중 센서로 간주하지 않음 |
| force/data, punch_pos | mm, 펀치 위치 | 성형 구간과 방향 확인 |
| force/data, total_force | kN, 총 프레스 힘 | 홀더 힘을 포함하는 정확한 하중 경로 검수 필요 |
| force/data, punch_temp | °C | 작동유 온도와 다른 변수 |
| sheet_thickness/data | 위치 mm, 초기 두께 μm | 문서에 센서 설치 오프셋 50 mm 명시 |
| oil_thickness/data | 위치 mm, 오일량 g/m² | 길이 단위 두께로 오인 금지 |
| pointcloud/op10, op20 | z와 luminescence, 2000×3200 버퍼 | 원시 z는 mm가 아니며 0은 미측정 픽셀; 보정 필요 |

문서의 id 0, 0000.h5 스키마 예시는 힘 1,140행×8열, 초기 두께 208행×2열이다. 이는 문서의 예시이지 본 조사에서 HDF5를 실행해 읽은 결과는 아니다. 9,000건은 2개 형상 × 3개 홀더 하중(100/300/500 kN) × 3개 윤활 유형의 18개 조건으로 구성된다. 스캔 없는 10건, 윤활 계측 없는 123건이 플래그로 구별된다. https://rddac.readthedocs.io/en/latest/dataset/ ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-5589 .

공식 preprocessing 문서는 힘 신호의 300 Hz 기록, 0.5 mm 위치 엔코더 해상도, 기본 0.25–2.25 s 창에서 600행 선택, 최솟값 제거 및 양자화 과정을 명시한다. https://rddac.readthedocs.io/en/stable/preprocessing/force/ . 이 처리는 ML 입력의 정규화에는 편리하나, 힘에 상수 오프셋을 빼면 일 자체가 변한다. 원래 하중 F에서 일정 b를 빼면 성형 구간의 적산 차이는 다음과 같다(수학적 유도).

$$
W_{\rm raw}-W_{\rm offset}=b(x_e-x_c).
$$

따라서 기계적 일의 정답지는 raw 열에서 정의한 실제 접촉 구간과 별도 영점 교정으로 산출하고, 패키지의 처리 데이터를 정답으로 대체하지 않는다. 0.5 mm는 해상도이지 교정 확대불확도가 아니다. 계측기별 실제 교정 불확도, 총 힘에서 펀치 힘을 독립 분리하는 공식 보정계수: not found.

권장 취득 명령(공식 문서의 CLI): pip install rddac ; rddac info ; rddac download --small -y. 이후 실제 배포 버전과 패키지 버전을 고정한다. 데이터의 CC BY 4.0과 코드 MIT를 분리하고, 코드에 포함된 보정 데이터·라벨도 데이터 라이선스를 따라야 한다. README와 문서에 나온 전체/소규모 자료 크기는 압축 파일 기준의 대략값이며, 실제 다운로드 디스크 공간과 구별한다. 문서와 DaRUS 버전 표기가 시점에 따라 다를 수 있으므로 manifest 호환성을 사전 확인한다. https://github.com/BaumSebastian/RDDAC ; https://rddac.readthedocs.io/en/latest/ .

## 3. (b) 축약 모델과 수치 검증 가능한 적산식

### 3.1 성형 일 적산 (확립된 정의)

$$
W_F=\int_{x_c}^{x_e} F(x)\,dx,\qquad
W_F^{(h)}=\sum_{i=c}^{e-1}\frac{F_i+F_{i+1}}2 (x_{i+1}-x_i).
$$

F [N], x [m], W [J], x_c와 x_e는 성형 시작·끝, h는 표본 간격 또는 적분 격자. kN·mm = J. D01의 펀치 하중 및 D03의 총 힘은 경계가 다르므로 W_punch와 W_total_proxy 두 이름을 따로 쓴다. 시간당 힘 평균이나 피크 힘만으로 일의 값을 확정하지 않는다. D03의 복귀까지 포함하는 경우 signed work를 따로 집계하고 성형 접촉 구간 일과 섞지 않는다. 물리 정의 및 데이터 근거: https://doi.org/10.1007/s12289-022-01672-w ; https://rddac.readthedocs.io/en/latest/hdf5-structure/ ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf .

부품의 변형과 에너지의 분리를 다음처럼 명시한다(구현 제안).

$$
(h_f,\mathbf r_f,q)=G_{\rm die}(h_0,\text{material},\text{die},x(t),F_{\rm BHF},\text{lubrication}).
$$

q는 품질 기준 통과 여부, r_f는 성형 후 형상 좌표 [m], h0/hf는 초기/최종 두께 [m], F_BHF [N]. W_F만으로 G_die를 결정하지 않는다. D01 및 D03의 형상 정답지는 따로 적용하며 D04의 FE 결과는 대리모델을 사전 학습할 수 있어도 물리 검증을 대체하지 않는다. https://doi.org/10.1007/s12289-022-01672-w ; https://doi.org/10.1007/s12666-026-03870-5 ; https://doi.org/10.18419/DARUS-4801 .

### 3.2 유압 회로 및 손실

복동 단일 실린더에서 하향 x 양수, 양 포트 유입 유량 양수, 동일 압력 기준이라는 가정:

$$
F_h=p_A A_A-p_B A_B,\quad
A_A=\pi D^2/4,\quad A_B=\pi(D^2-d^2)/4,
$$

$$
P_{\rm ports}=p_A Q_A+p_B Q_B,\quad
P_{\rm pump}\simeq(p_s-p_T)Q_p .
$$

p [Pa], D,d [m] 보어/로드 직경, A [m²], Q [m³/s], P [W]. 압축·누설·관성 및 마찰 무시 조건에서 Q_A=A_A v, Q_B=-A_B v, P_ports=F_h v. 램 마찰·중력·관성·쿠션 하중을 별도 분리해야 실제 펀치 하중과 대응한다. ISO 4409 정상상태 펌프 시험과 Lohse 실험 및 유압 모델 라이브러리 참고: https://www.iso.org/standard/68410.html ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://github.com/modelica-3rdparty/OpenHydraulics .

제안하는 장부 균형:

$$
P_{\rm grid}=P_{\rm ram}+P_{\rm valve,return}+P_{\rm pump,loss}
 +P_{\rm motor,loss}+P_{\rm aux}+P_{\rm other}+\dot U.
$$

P_ram은 해당 프레스 경계에서 외부로 전달된 기계 동력, 나머지는 서로 중복되지 않게 분할한 손실과 보조전력, U [J]는 장부 경계 안에서 유압·기계·전기 형태로 저장된 에너지. 여기서 P_other는 미계측 항의 장부상 표시이지 모든 잔차를 특정 부품 손실로 해석할 수 있다는 뜻이 아니다. 부호 있는 회생과 외부 유출을 포함하는 경우 경계를 명시한다.

$$
P_{\rm shaft}=2\pi n T_q,\qquad
\eta_p=\frac{(p_s-p_T)Q_p}{2\pi n T_q},\qquad
P_{\rm grid}\simeq\frac{P_{\rm pump}}{\eta_p\eta_m}+P_{\rm aux}.
$$

n [rev/s], T_q [N·m], 효율 η_p,η_m 무차원, P_aux [W]. 펌프 출력/샤프트 입력의 분모와 전체 프레스 입력의 분모가 다르다. 회로 손실을 계산하는 방식으로 P_pump를 구했으면 밸브 및 리턴 손실을 다시 더하지 않는다. 영속도·저부하의 효율 나눗셈 대신 독립 무부하 동력값이나 손실 항을 사용한다. 근거: https://doi.org/10.3390/en15114030 ; https://doi.org/10.1016/j.jclepro.2014.03.093 ; https://www.iso.org/standard/68410.html .

유압 구성요소의 비교식(모델 제안, 모든 예제 파일의 실제 식이라고 주장하지 않음):

$$
Q_\ell=C_\ell\Delta p,\qquad
Q_o=C_d a\operatorname{sgn}(\Delta p)\sqrt{2|\Delta p|/\rho},\qquad
P_{\rm loss}=\Delta p\,Q.
$$

C_l [m³/(s·Pa)] 선형 누설계수, C_d 무차원 유량계수, a [m²] 개구면적, ρ [kg/m³] 밀도, Δp [Pa]. 오리피스식은 단순 준정상 유동 근사이며 실제 밸브의 저압차 전이/포화·개도 및 동특성은 모델별 검증한다. 필요 시 유효 체적 탄성률 β_e [Pa]와 챔버 체적 V [m³]를 이용하여 압력 상태를 분리한다.

$$
\dot p_A=\frac{\beta_e}{V_A}(Q_A-A_Av-Q_\ell).
$$

Q_l은 A에서 B로 가는 누설의 부호 있는 유량. B측에도 적절한 부호와 체적 변화식을 둔다. 이 식의 비교 대상으로 T01/T02의 회로를 활용할 수 있다. https://build.openmodelica.org/Documentation/OpenHydraulics.html ; https://github.com/Hopsan/hopsan ; https://github.com/Hopsan/hopsan/blob/master/Models/43valve_animation.hmf .

### 3.3 전기에너지 적산

$$
E_{\rm elec}^{(h)}=\sum_s\sum_{i\in s}
 \frac{P_i+P_{i+1}}2(t_{i+1}-t_i),\qquad
E[\mathrm{kWh}]=E[\mathrm{J}]/3600000 .
$$

시간 t [s], 전력 P [W], s는 상호 배타적 구간. 계량기가 구간 평균값을 저장한 경우 그 기록 의미에 맞춰 직사각형 적산을 적용하고 순간 샘플과 구분한다. 시뮬레이터가 큰 물류/생산 틱을 쓰더라도 프레스 내부 하위 스텝 또는 선적산된 phase table로 에너지 이벤트를 전달하는 방식을 권고한다. 이때 제품 수 n_good가 양수이면 E_good=E_elec/n_good [J/양품], 0이면 정의 불가이며 불량 제품에 소비한 에너지를 삭제하지 않는다. ISO 측정 경계 참고: https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/68764.html .

3상 실전력의 계측 정의는 동시 측정된 위상별 순간 전압 u [V], 전류 i [A]의 곱 평균이다.

$$
P(t)=\left\langle\sum_\ell u_\ell(t)i_\ell(t)\right\rangle .
$$

균형 정현파 조건에만 P=sqrt(3) U_LL I_L cos(phi)로 축약한다. RMS U와 I만 주어지면 역률과 위상 조건을 모르므로 실전력은 유일하지 않다. D08의 계측기는 여러 전력량을 기록할 기능이 있지만 공개 레코드에 명시된 필드가 그 기능 전체를 보존한다는 증거는 아니다. https://www.fluke.com/en-gb/product/electrical-testing/power-quality/1760 ; https://zenodo.org/records/18369327 .

## 4. (c) 독립 계수 및 운전영역을 어떻게 확보할 것인가

### 4.1 실제 성형 벤치마크의 범위 및 계수 한계

Habraken, A. M., Aksen, T. A., Alves, J. L. et al. (2022), International Journal of Material Forming 15, 61, Analysis of ESAFORM 2021 cup drawing benchmark of an Al alloy, critical factors for accuracy and efficiency of FE simulations, https://doi.org/10.1007/s12289-022-01672-w . 데이터 생산자 Vincze, Santos, Oliveira, Lopes, Kuwabara, Habraken, Cazacu, Barlat (2022), https://doi.org/10.5281/zenodo.6874577 .

| 항목 | 특정 시험의 조건/보고 결과 | 위치 및 해석 |
|---|---|---|
| AA6016-T4 소재 | 공칭 1 mm, 블랭크 직경 107.5 mm, 드로잉 비 1.79 | Fig.16–17, Table 7; 실제 개별 두께 확인 필요 |
| 유압 시험기 | 300 kN, 250 bar 장치 | Fig.15; 250 bar는 개별 성형 압력 곡선 아님 |
| 홀더 조건 | 40 kN 및 stopper | Fig.16, 시험 경계 |
| 펀치 | 54 mm 이동, 0.5 mm/s, 50 Hz 취득 | Fig.18; 공칭 입력 이력 |
| Coulomb μ | 0.02 및 0.07 비교 | Fig.27, 모델 입력 비교이며 독립 측정된 범위 아님 |
| 힘 민감도 | 위 μ 변화에 따라 최대 펀치력 예측 약 20% 증가 | 특정 FE 비교. 범용 보정계수 아님 |
| 형상 이슈 | 상부 두께 약 1.3 mm vs 공구 간격 1.2 mm | Fig.23, 공구 탄성 등 가능한 원인 논의 |

출처 전체: https://link.springer.com/article/10.1007/s12289-022-01672-w . 이 실험에서는 마찰계수 독립 측정값이 참가자에게 제공되지 않아 많은 팀이 힘 곡선에 맞춰 마찰을 선택했고, 일정한 마찰 모델로 drawing과 ironing 두 영역을 동시에 맞추기 어렵다고 논의했다. 따라서 μ를 고정하여 성형 일만 맞춘 뒤 범용 부품 물리 검증을 주장하는 것은 부적절하다. 직접 측정 마찰 범위 not found. 별도 계수 시험 후 검증 사례의 힘 곡선은 보류한다.

D03의 100–500 kN 홀더 범위는 DP600, 특정 두 형상과 윤활 유형에 국한된 설계 범위이지 전체 프레스 효율 또는 성형 한계 범위가 아니다. D03 관련 논문에서 형상 편차 분산은 형상의 영향이 큰 것으로 보고되었으나 힘 신호의 sim-to-real 차이는 해당 분석에서 평가하지 않았다고 명시한다. 이 논문을 힘 또는 전기에너지 예측 정확도의 직접 증거로 쓰지 않는다. https://doi.org/10.1007/s12666-026-03870-5 ; https://doi.org/10.18419/DARUS-5589 .

### 4.2 ZeMA: 유압 손실 계수의 독립 부분 교정

Helwig, Nikolai; Pignanelli, Eliseo; Schütze, Andreas (2015), IEEE I2MTC, Pisa, Condition Monitoring of a Complex Hydraulic System Using Multivariate Statistics, DOI https://doi.org/10.1109/I2MTC.2015.7151267 . UCI dataset https://doi.org/10.24432/C5CW21 ; ZeMA 복제본 Schneider, Klein, Bastuck (2018), https://zenodo.org/records/1323611 .

실험용 순환 회로의 정상·고장 조건을 변경한 데이터로, 단일 프레스가 아니다. 원본 데이터 행렬은 한 행이 한 사이클이고 표본 시각이 열로 나열된다. 60 s 사이클마다 압력과 모터 전력 100 Hz(각 6,000점), 유량 10 Hz(600점), 온도 등 1 Hz(60점)를 포함한다. 압력 PS1..PS6 [bar], 모터 EPS1 [W], 유량 FS1..FS2 [L/min]. 냉각, 밸브, 누설, 축압기 상태 및 stable flag는 profile.txt로 연결한다.

| profile.txt 항목 | 코드/조건 | 사용 |
|---|---|---|
| Cooler | 3,20,100 % | 고장 상태 표지, 효율 계수로 직접 사용 금지 |
| Valve | 73,80,90,100 % | 스위칭 상태 표지 |
| Pump leakage | 0/1/2 | 누설 없음/약/심함의 범주값; 물리 단위 누설량 아님 |
| Accumulator | 90,100,115,130 bar | 해당 시험의 축압기 상태 표지 |
| Stable flag | 0/1 | 0 안정, 1 정적 조건 미도달 가능 |

출처와 정의: https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems . 100 Hz와 10 Hz를 단순 같은 열 번호로 곱하면 시간축이 잘못 결합된다. 유량을 100 Hz로 보간하는 것은 10 Hz 측정 대역폭을 증가시키지 않는다. 포트 대응과 위상 지연을 확인한 다음 저주파 공통 구간에서 적산하거나 보간법별 민감도를 계산한다. 실제 센서별 확대불확도, 압력·전력 교정 자료, 포트별 정확한 회로 연결 검수: not found. UCI의 결측 없음 표시는 측정 오류나 독립성 없음의 문제가 해결되었다는 의미가 아니다.

검증 모델 제안:
$$
H_i=\int_0^{60\mathrm{s}}(p_{s,i}-p_{T,i})Q_{p,i}dt,\qquad
\widehat E_{m,i}=a H_i+bT_i .
$$
a [1]은 유효 손실 배율, b [W]는 해당 운전 상태의 절편, T_i [s]는 사이클 시간, H_i [J]는 확인된 펌프 포트의 유압 출력 적산, E_m [J]는 EPS1 경계에서 측정한 모터 에너지. 이 회귀는 전력 소비와 유압 에너지 경계가 정합할 때만 성립하는 축약 후보이다. EPS1이 정확히 어떤 전기/기계 경계인지 회로와 기기 자료로 검수하기 전에는 η_m 독립 측정값으로 부르지 않는다. 모든 T가 같으면 b는 사이클당 고정 절편과 동등하므로 다른 사이클 시간 일반화는 검증되지 않는다. 부하·운전 모드 변화가 부족하면 a,b 식별도 불안정하다. 계수 실측 수치: not found(원시 행렬 미실행). 데이터가 있어도 a,b가 곧 개별 펌프/모터 효율, 귀환 밸브 손실을 식별해 주는 것은 아니다.

### 4.3 펌프 지도 추가 후보 및 운전영역

Jiming Ma (2025), Experimental Data for Aviation Piston Pumps, Mendeley Data V1, https://doi.org/10.17632/xw8gjjk9km.1 . 압력, 유량, 속도, 토크, 온도 신호의 조합으로 η_p 계산에 필요한 관측량 후보를 제공한다. 등록 설명은 simulated tests라는 표현을 사용한다. 실제 하드웨어 벤치인지 모사 시험인지, 압력·유량 센서의 포트, 측정 불확도, 운전점 수와 값은 not found. 187 MB valid segments 자료를 내려받아 원시/처리 상태 및 정온 정상상태 구간을 확인하기 전에는 독립 실측 지도에 편입하지 않는다. 항공용 펌프 고장 데이터는 대상 판재 프레스와 기종 및 부하가 다르므로 계수를 전용하지 않는다. https://data.mendeley.com/datasets/xw8gjjk9km/1 .

비교 앵커로 기존 총론의 Kauranne (2022), Energies 15(11), 4030의 정상상태 펌프 시험을 유지한다. 45 cm³/rev 최대 용적 펌프에서 시험점 500–2,000 rpm, 25–250 bar, 25/60°C 및 여러 부분 용적을 사용했다. 정확한 원시 수치표는 not found이며 해당 기종 이외로 외삽하지 않는다. Table 2–3 및 Fig.6: https://doi.org/10.3390/en15114030 . 본 조사에서는 해당 수치를 새로 추정하지 않았다.

| 계수 / 운영 한계 | 이번 증거 판정 | 등록 규칙 |
|---|---|---|
| η_p(p,n,V_d,T) | 기존 정상상태 지도 G, D06 데이터 후보 P | 정상상태·기종·온도·용적·압력 범위 태그. 실제 수치 확보 전 기본값 금지 |
| η_m 또는 motor loss | D05 EPS1을 이용한 회로 수준 회귀 가능성, 독립 샤프트/인입점 짝 not found | 토크·속도·실전력 별도 시험 |
| C_l, C_d, β_e | T01/T02 예제 입력 및 모델 형태만 있음; 대상 실측계수 not found | 독립 정온 누설·밸브·압축 시험 후 확정 |
| a,b | D05 교정 후보; 대상 프레스 실제 값 not found | 같은 boundary/phase/drive에서 교정 |
| μ | D01의 비교 입력 0.02,0.07; 독립 측정값 아님 | 조정계수와 실측계수 분리 |
| 복귀 손실 | 압력·유량·밸브 상태 연결 및 전기 소비 동시 실측 정답지 not found | 접근/성형/유지/감압/복귀 구간별 회로와 전력 실측 |

출처: https://doi.org/10.3390/en15114030 ; https://doi.org/10.24432/C5CW21 ; https://doi.org/10.17632/xw8gjjk9km.1 ; https://doi.org/10.1007/s12289-022-01672-w ; https://github.com/modelica-3rdparty/OpenHydraulics ; https://github.com/Hopsan/hopsan .

실패 조건(구현 판정): 비정상 유압 전이, 축압기 충방전 또는 회생, 급격한 반전과 공기 혼입, 작동유 온도/점도 변화, 누설·밸브 고장, 공구 접촉 또는 마찰·ironing 영역 변화, 재질·두께 및 금형 변경, 전기 계측 경계 변경에서는 기존 저차 모델의 유효성을 보장하지 않는다. D05의 다양한 고장 조건, D01의 마찰 민감도, Kauranne의 운전점 의존성과 T01/T02의 별도 상태 모델은 이러한 경계검사의 근거다. 실제 실패 압력/속도에 대한 보편 임계값 not found. 위 상태는 검증 영역에서 제외하거나 새 시험으로 승격한다.

## 5. (d) 공개 동기 원시 시계열 및 계측 불확도 감사

### 5.1 데이터별 채널 감사표

Y: 공개 스키마 또는 문헌에서 확인. ?: 해당 파일/경계 미검수. N: 공개 스키마에 없는 채널. G: 그림만. R: 접근 제한. 데이터의 원시 표본을 실제 읽었다는 뜻이 아님.

| 자료 / 원시 위치 | 압력 | 펀치/램 위치 | 힘 | 실제 유효전력 | 유량 | 기기 불확도 및 한계 |
|---|---|---|---|---|---|---|
| RDDAC force/data | N | Y | Y(총 힘) | N | N | 300 Hz, 위치 해상도 0.5 mm; 교정 불확도 not found. 총 힘 경계 불명확 |
| EXACT Porto ZIP; 논문 Fig.18 및 Table 7 | 시험기 정격만, 압력 시열 not found | Y/G | Y/G | not found | not found | 50 Hz, 컵 높이 게이지 해상도 0.001 mm(Fig.19); 힘·위치·전력 불확도 not found |
| NUMISHEET MUC, Part II Fig.5–6, Appendix | not found | Y/G | Y/G | not found | not found | 3회 반복 결과; 센서 확대불확도·원시 파일 미검수 |
| ZeMA PS*.txt, FS*.txt, EPS1.txt | Y | N | N | 모터 power Y, 정확한 전기 경계 ? | Y | 혼합 샘플률; 기기 교정 불확도 not found |
| D06 valid segments ZIP | Y? | not found | not found | not found(토크·속도 후보) | Y? | 시험 의미, 단위 및 교정 not found |
| LUIS HDF5 | not found | Y(단계별) | Y | not found | not found | HDF5 미열람, 기기 불확도 not found |
| Carrillo Zenodo .mat/.xls | N/미기재 | N/미기재 | N/미기재 | U,I만 명시, P not found; R | N/미기재 | Fluke 1760, 실제 센서 결선·교정 불확도 not found |
| Hercík Drive CSV | 논문 Y, 파일 ? | 논문 Y, 파일 ? | 압력 기반 추정 가능성 | 전압·전류 Y, P ? | ? | PLC 취득 및 정렬 설명만; 파일 접근 실패, 확대불확도 not found |
| Lohse Fig.6,10 | G(Fig.10) | G | G | G(Fig.6) | 유압 동력 G | 그림 간 동일 스트로크 정렬과 원시 수치·교정 불확도 not found |

출처(표 행 순서): https://rddac.readthedocs.io/en/latest/hdf5-structure/ ; https://rddac.readthedocs.io/en/stable/preprocessing/force/ ; https://doi.org/10.1007/s12289-022-01672-w ; https://doi.org/10.1007/s12289-026-01984-1 ; https://doi.org/10.24432/C5CW21 ; https://data.mendeley.com/datasets/xw8gjjk9km/1 ; https://data.uni-hannover.de/en/dataset/press-set ; https://zenodo.org/records/18369327 ; https://doi.org/10.3390/data8040072 ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf .

**동일 시간축에 압력+변위+유효전력 및 센서 불확도까지 갖춘 공개 원본: not found.** 서로 다른 기계의 ZeMA 압력, RDDAC 위치, Carrillo 전력으로 합성한 표는 데이터 전처리의 단위시험에는 가능하지만 한 장치의 동기 실험 검증으로 쓰지 않는다.

### 5.2 Carrillo 전기 자료의 새 발견 및 접근 제한

Carrillo González, Camilo; Díaz-Dorado, Eloy (2026-01-25), Dataset for: Detailed Energy Analysis of a Sheet-Metal-Forming Press from Electrical Measurements, Zenodo V1, https://doi.org/10.5281/zenodo.18369327 . 관련 논문 Carrillo et al. (2023), Energies 16(19), 6972, https://doi.org/10.3390/en16196972 .

저장소는 .mat 구조체에 4,907개의 각 4분 기록, 시간 t, 선간 RMS 전압 U, 네 계통의 단상 전류 I가 있다고 설명한다. XLS에는 23종 제품의 생산 시작 시각이 있다고 한다. 이 전기 기록의 단순 총 길이는 19,628분(약 327.1시간)이지만, 연속 시간/중복/누락에 대한 검수가 없으므로 실제 설비 가동시간으로 쓰지 않는다. Zenodo 파일은 Restricted라고 직접 확인하였다. 대학 메타데이터의 Open access 표시 및 CC BY 4.0과 원 저장소 파일의 접근 제한이 상충한다. 원 저장소의 접근 권한과 파일별 라이선스를 우선 확인하고 재배포는 보류한다. https://zenodo.org/records/18369327 ; https://portalcientifico.uvigo.gal/documentos/6977a2dfb76dea43386c071c?lang=es .

제조사 Fluke 1760 사양에는 내부 공통 클럭 샘플링, 23±2°C 및 상대습도 60% 미만 등의 기준 조건, 특정 전압 센서에서 0.1% 전압 불확도 사양이 나타난다. 이것을 실험에 사용한 전류 센서/전력 및 위상·동기 불확도로 옮겨 쓰지 않는다. 해당 실험의 정확한 장비 옵션, 센서 조합, 교정 성적서, 유효전력의 확대불확도: not found. https://www.fluke.com/en-us/product/electrical-testing/power-quality/1760-basic ; https://www.fluke.com/en-gb/product/electrical-testing/power-quality/1760 .

### 5.3 공개 형상 벤치마크와 자료 결함

D01 EXACT 원시 배포 목록은 Zenodo에 공개되어 있으며 소재 시험 데이터와 컵 성형 자료를 분리해 얻을 수 있다. 특히 Porto ZIP과 Identification of the files and folders.pdf를 먼저 확인하면 전체 EBSD 압축을 받을 필요가 없다. 공개 기록의 설명은 논문과 데이터 DOI를 함께 인용하도록 요청한다. 저장소 본문 접근 429로 내부 원시 표의 이름/단위와 데이터 라이선스 확인은 실패했다. 라이선스를 추측하여 CC BY라고 쓰지 않았다. https://zenodo.org/records/6874577 .

D03의 형상 원시 스캔은 미측정 영역, 반사 및 좌표 보정 문제가 있으므로 raw z를 그대로 mm 오차에 사용하면 안 된다. 공식 처리 패키지는 정제 및 DDACS 좌표 정렬을 제공하나 처리 결과와 원래 센서 관측을 구분하고 동일 기준으로 평가한다. 데이터 저자 논문의 Fig.1 및 Table 1도 대표 측정에 이러한 주의사항을 보여준다. https://rddac.readthedocs.io/en/latest/hdf5-structure/ ; https://github.com/BaumSebastian/RDDAC ; https://doi.org/10.1007/s12666-026-03870-5 .

## 6. 벤치마크/공개 코드의 역할과 재현 패키지 구성

### 6.1 NUMISHEET의 실제 맹검 대회 방식을 도입

Maier, Lorenz; Walz, Erik; Hofmann, Michael et al. (2026), International Journal of Material Forming 19, 62, Part I: micro- and macroscopic experimental data set and benchmark problem, https://doi.org/10.1007/s12289-026-02026-6 . Maier et al. (2026), 같은 저널 19, 17, Part II: blind predictions, calibration strategies, and benchmark results, https://doi.org/10.1007/s12289-026-01984-1 .

NUMISHEET 2025의 DP800HHE 문제는 여러 재료 시험을 교정에 제공하고 별도의 MUC 시험을 숨긴 상태에서 17팀이 제출한 19개 예측을 비교했다. 세 검증 구성의 힘–변위 및 변형률을 비교했으며, 펀치 이동 1 mm 간격 최대 21점, 두 평가 단면에서 각 주요/부차 변형률 104점이라는 비교 격자가 문헌에 제시된다. Fig.6은 각 구성의 세 번 실험 평균 힘–변위, Fig.5 및 부록은 국소 변형률이다. 시험 폭 70/110/230 mm, 압연 방향 등의 구성 조건이 Part I에 있다. https://doi.org/10.1007/s12289-026-01984-1 ; https://doi.org/10.1007/s12289-026-02026-6 .

Part II의 마찰 민감도 분석은 정답 공개 후 수행되어 맹검 순위에는 포함되지 않았다. 이 구분을 본 프로젝트에도 적용한다. 이미 공개된 벤치마크 정답을 개발자가 본 경우 외부 보류 관리자나 새로운 데이터로 검증하고, 단순 문헌 재현을 신규 맹검으로 부르지 않는다. 공개 자료의 코드 제출물 전부, 참가자 전체 실행 패키지, 유압·전기 에너지 대회: not found. 이 대회는 성형력과 재료 모델 문제이지 전기에너지 경연은 아니다. https://doi.org/10.1007/s12289-026-01984-1 .

### 6.2 DDACS와 RDDAC의 역할 분리

Heinzelmann, Pascal; Baum, Sebastian; Riedmueller, Kim Rouven; Liewald, Mathias; Weyrich, Michael (2025), MATEC Web of Conferences 408, 01090, A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations, https://doi.org/10.1051/matecconf/202540801090 . DDACS DaRUS https://doi.org/10.18419/DARUS-4801 .

DDACS 문서는 32,466건의 LS-DYNA 해석, 두 공정 단계 및 미리 정한 train/validation/test 25,973/3,246/3,247를 명시한다. Python 소프트웨어는 MIT, 데이터는 CC BY 4.0. 설치 pip install ddacs 후 ddacs download --small -y 로 22 MB 예제를 먼저 받고, 실제 사용할 버전의 manifest와 파일을 고정한다. https://ddacs.readthedocs.io/en/latest/ ; https://github.com/BaumSebastian/DDACS .

FE 대리모델 검증은 같은 FE 설정에 대해 오차가 작다는 의미이지 실험 장치 정확도 인증이 아니다. RDDAC는 별도 실험으로, 두 데이터의 매칭 관계를 사용하되 서로 비슷한 형상과 조건이 교정과 보류에 중복되지 않도록 한다. LS-DYNA 자체를 오픈소스로 취급하지 않으며 원 FE 모델 전체의 실행 권한, 재해석 비용 및 모든 입력 덱의 공개 범위는 not found. RDDAC 논문은 실험과 대응하는 FE 변형에서 형상에 초점을 두었으며 힘-일의 정확도를 승인하지 않았다. https://doi.org/10.1007/s12666-026-03870-5 .

### 6.3 오픈소스 유압 검산기

**T01 OpenHydraulics** — Paredis 및 기여자, 2022, v2.0.0, https://github.com/modelica-3rdparty/OpenHydraulics . 1차원 유압 구성요소 및 회로 예제를 제공하는 Modelica 라이브러리이다. Examples, Basic, Components(Cylinders, Lines, MotorsPumps, Sensors, Valves, Volumes), Circuits, DevelopmentTests가 검산 후보이다. OpenModelica의 자동 문서 https://build.openmodelica.org/Documentation/OpenHydraulics.html . v2는 BSD-3-Clause, 1.x는 이전 Modelica 라이선스 수정판이며 v2 릴리스는 1.x 비호환 변경 및 문법·annotation 오류 수정 내용을 명시한다. 다운로드: 공식 releases의 v2.0.0을 고정하고 Modelica 4.0.0 환경에서 예제를 실행한다. 실제 유압 프레스 예제 파일, 독립 계측으로 검증된 펌프 지도, 모든 컴포넌트의 FMI 상태 복원 가능 여부 및 실행 성공 여부: not found. 권고는 기존 공통 엔진의 OpenModelica 경로에 회로 모델을 연결하기 위한 후보 선정이지 실행을 완료했다는 의미가 아니다.

**T02 Hopsan** — Linköping University Fluid and Mechatronic Systems, 공개 프로젝트 https://github.com/Hopsan/hopsan . CLI 배치 실행 및 결과 export, FMI co-simulation 지원을 문서화한다. Core, 기본 컴포넌트와 CLI는 Apache 2.0; GUI는 GPL 3.0. 특정 예제 https://github.com/Hopsan/hopsan/blob/master/Models/43valve_animation.hmf 에서 복동 실린더, 4/3 밸브, 탱크 및 위치 센서 구성을 확인할 수 있다. 공식 튜토리얼의 Position Servo는 https://github.com/Hopsan/documentation/blob/master/optimization-example.html . 모델의 가정/초기 상태와 포트 방향을 고정하고 동일한 입력을 주어 간단한 밸브·실린더 동작 및 에너지 수지를 비교하는 대안으로 사용한다. 배포판 크기, 해당 판재 공정의 실측 검증 패키지, 특정 버전 FMU 호환성 및 알려진 전체 결함 목록: not found. 이 조사에서 실행/비교하지 않았다.

코드가 공개되어도 예제의 C_d, 밀도, 압력, 실린더 면적 등의 설정이 실제 판재 프레스 측정값임을 뜻하지 않는다. 또한 같은 식을 두 엔진에 옮겨 결과가 일치하면 구현 교차 검증이지 독립 실험 검증은 아니다.

### 6.4 재현 패키지 제안

본 연구가 권고하는 파일 묶음(아직 생성하지 않음):

- manifest: 출처 DOI, 실제 버전, 다운로드 URL, license, 파일 바이트수·SHA256, 원래 열·단위·센서 위치·시간축.
- raw: 원본 보존, 접근 제한 데이터는 참조만 기록. 공개/사내 원시 데이터를 분리.
- adapt: 데이터별 단위/부호/타임스탬프/결측 처리, 전처리 전후 에너지 비교, 불확도 정보.
- split: 교정/검증/보류 ID와 이유, 시간·로트·기종별 그룹, 생성한 분할 해시.
- model: 축약식, 계수와 출처, 단위 및 검증 운전영역, 코드 버전.
- run: 입력 이력, 초기 상태, 하위 시간 격자, 적산기, 오차 계산.
- result: 스트로크별 예측 및 관측, kJ 오차, 상태(pass/fail/inconclusive/not_tested/out_of_envelope), 품질 오차 분리.

근거 사례: RDDAC/DDACS manifest와 API https://github.com/BaumSebastian/RDDAC ; https://github.com/BaumSebastian/DDACS ; NUMISHEET 교정·맹검 분리 https://doi.org/10.1007/s12289-026-01984-1 ; 모델 수용 기준 https://standards.nasa.gov/node/263 .

## 7. (e) 실제 보류 검증 계약 — 무엇을 예측하고 무엇을 숨길 것인가

### 7.1 W01: DP600 실측 성형 일의 보류 검증

D03 RDDAC의 공개 스키마를 직접 활용하는 **제안**이다. 데이터 바이너리 다운로드를 완료하지 않았으므로 실행 결과와 실제 대상 ID는 not found.

| 항목 | 사전 정의 |
|---|---|
| 데이터 | https://doi.org/10.18419/DARUS-5589 및 https://rddac.readthedocs.io/en/latest/hdf5-structure/ |
| 예측 대상 | 접촉~성형 종료의 총 프레스 힘 적산 W_total_proxy [kJ/stroke]; 펀치 단독 하중 계측 의미 확인 후 W_punch로 승격 |
| 보류 선택 | 형상 concave, 홀더 300 kN, 윤활 medium 조건 중 실제 acquisition order를 확인해 마지막 연속 블록 20%를 보류하고 그 첫 완전 스트로크를 대표 사례로 선정. 불가능하면 확인된 ID 정렬 규칙을 사전 고정하고 시간 분할이 아님을 표시 |
| 교정 | 동일 조건 나머지 초기 블록에서 하중 곡선을 추정. 보류 입력에 실제 힘 및 품질 정답을 주지 않음 |
| 입력 이력 | 보류 펀치 위치 x(t) [mm], 초기 두께 프로파일 [μm], 고정 형상/홀더/윤활 조건. 초기/끝 접촉 정의 및 좌표 부호는 교정 자료에서 정함. 온도를 쓸 경우 입력 시점 명시 |
| 정답 | 원시 force/data의 total_force와 punch_pos를 선택 구간에서 적산. 하중 영점·홀더 경계의 해석 기록 |
| 산출 | 예측 F(x) [kN], 적산 W [kJ], peak force [kN], 별도 형상/두께 [mm] |
| 불확도 | 힘 교정, 위치 해상도와 교정, 접촉 구간, 적산 격자에 대한 불확도. 원 계측 성적서 not found |
| 제한 | 이 시험이 통과해도 유압 손실이나 전기에너지 검증은 통과하지 않음 |

최소 모델은 교정된 같은 조건의 위치별 평균 하중 곡선을 보간한다.

$$
\widehat F(x)=\frac{1}{N_{\rm train}}\sum_{j\in {\rm train}}F_j(x),\quad
\widehat W=\int_{x_c}^{x_e}\widehat F(x)dx .
$$

N_train은 교정에 포함한 완전 스트로크 수. 위치 격자/정의 및 펀치 단조 구간이 같아야 한다. 보류 위치를 입력하면 관측 위치에 조건부인 힘 예측이며, 공구 위치 자체의 순방향 예측 정확도는 검증하지 않는다. 더 강한 검증은 18개 조건 중 통째로 하나를 숨겨 새로운 홀더·윤활 설정으로의 일반화 여부를 별도로 본다. 이는 동일 조건 반복시험과 다른 과제이며 보간/외삽 성능을 구분한다. 근거: https://rddac.readthedocs.io/en/latest/dataset/ ; https://doi.org/10.1007/s12289-026-01984-1 .

### 7.2 H01: 실제 유압 벤치 보류 사례

D05는 압력–유량–모터전력 입력/정답 쌍이 명시된 독립 부분 검증에 적합하다. 단 판재 스트로크가 아니다.

| 항목 | 사전 계약(제안) |
|---|---|
| 자료 | https://doi.org/10.24432/C5CW21 또는 https://zenodo.org/records/1323611 중 하나의 버전 고정 |
| 분할 | profile의 정상 안정 조건을 원래 행 순서로 묶고 동일 조건에서 마지막 20%를 보류. 시간/순서 metadata가 없는 경우 행 순서 분할의 한계 표시. 누설 상태 2 및 불안정 상태는 별도 범위 밖 스트레스 시험으로 분리 |
| E01 선택 | 보류 정상 블록의 첫 완전한 60 s 행, EPS1을 읽기 전에 ID 봉인 |
| 입력 이력 | 해당 행의 PS 포트압 100 Hz, 대응 FS 유량 10 Hz, TS 온도 1 Hz, 확인된 회로 위치와 초기 상태; 실제 원시 수열 not found(다운로드하지 않음) |
| 예측 | H_i 및 교정된 a,b로 E_m [kJ/cycle], 가능하면 시간별 motor power [W] |
| 정답 | 보류 행 EPS1을 60 s 구간에서 시간 적산 |
| 평가 | kJ/cycle MAE, Bias, 상대오차, 조건별 실패 및 불확도 |
| 범위 | 해당 회로 및 계측 경계만, 프레스 스트로크 에너지로 이름 변경 금지 |

압력·유량을 사용할 때는 포트 매핑과 회로 균형을 먼저 검수한다. 실제 양측 압력이 없다면 알려진 기준압의 타당성을 확인해야 하며, 불명확하면 평가 불가로 표시한다. 고장 상태가 연속적으로 반복되면 임의 표본 단위 분할이 비슷한 사이클을 교정/검증에 동시에 넣을 수 있으므로 상태/연속 블록 기반 보류를 권고한다. 원시 데이터의 실제 타임스탬프 및 구체적인 보류 행 ID: not found. https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems .

### 7.3 E01: 실제 프레스 전기에너지의 최종 독립 보류 (현재 blocked)

D09 자료를 얻고 동기 실전력·압력·변위·유량·센서 보정 여부를 확인할 수 있으면 사용할 수 있다. 현재는 요구 전체를 충족하는 원본이 없으므로 보류 시험의 실제 통과 결과는 not found. D08은 파일이 제한되어 있고 기계식이며, 공개 설명의 RMS U/I로 유압 프레스 전체 유효전력 정답을 만들지 않는다.

실험 또는 공개 원본 확보 시 본 프로젝트가 봉인할 계약:
- 입력: 재질 및 실제 h0, 금형 ID, 홀더/쿠션 설정, 접근/성형/유지/감압/복귀의 시간별 변위 명령 및 실제 위치, 펌프 포트 압력·유량·속도 또는 독립 지도, 초기 오일 및 저장 상태. 측정 채널로 조건부 예측인지 명령만으로 순방향 예측인지 구분.
- 예측: P_grid(t) [kW], E_stroke [kJ/stroke], 구간별 kJ 및 피크 kW. 필요하면 W_punch 및 부품 상태를 별도 산출.
- 관측: 독립 3상 유효전력계의 동기 전력 및 실제 제품 양품 수, 독립 로드셀 힘–변위.
- 분할: 프레스/금형/로트/속도별로 교정 구간과 보류 구간 분리. 미사용 설정 조합 하나를 포함. 모든 정답과 잔차를 보류 관리자에게 맡기고 모델·계수·입력 전처리 및 tolerance를 고정.
- 통과: 아래 기준을 사전 승인. 데이터가 없거나 계측 경계가 모호하면 not_tested/inconclusive.

근거: https://doi.org/10.3390/data8040072 ; https://zenodo.org/records/18369327 ; https://www.iso.org/standard/66354.html ; https://standards.nasa.gov/node/263 .

### 7.4 오차 및 수용 허용오차 (제안)

$$
e_i=\widehat E_i-E_i\quad[\mathrm{kJ/stroke}],\quad
{\rm MAE}=\frac1N\sum_i|e_i|,\quad
{\rm RMSE}=\sqrt{\frac1N\sum_i e_i^2},\quad
{\rm Bias}=\frac1N\sum_i e_i.
$$

N은 보류된 완전 스트로크 수(유압 벤치의 경우 사이클 수), 상대오차는 E_i>0에서 100e_i/E_i [%]. W01에는 E 대신 W 사용. 서로 다른 경계의 오차를 합하지 않는다. 추가 시계열 오차는 다음의 시간가중 정의를 사용할 수 있다.

$$
{\rm RMSE}_P=\sqrt{\frac{\sum_i(\widehat P_i-P_i)^2\Delta t_i}{\sum_i\Delta t_i}}.
$$

P [kW], Δt [s], 결과 [kW]. 피크 오차 kW, 힘 kN, 형상 mm, 시간 s를 별도 보존한다. 수치 격자의 수렴 검사는 h,h/2 등의 적산 결과 차이로 하되 측정 대역폭을 초과한 정확성을 주장하지 않는다.

비용 관점에서 스트로크당 양품 수 n_good [part/stroke], 허용 전기비용 오차 B [원/part], 단가 c [원/kWh]를 사전에 정하면:

$$
\tau_E=3600\,B n_{\rm good}/c \quad[\mathrm{kJ/stroke}].
$$

계측 및 입력·수치·교정 불확도는 적절한 공분산으로 전파한다.

$$
u_c^2=\nabla g^\mathsf T\Sigma\nabla g,\qquad U=k u_c.
$$

g는 계측/예측 비교에 필요한 함수, Σ는 관련 입력 공분산, u_c는 결합표준불확도 [kJ], k는 포함인자. 기기 해상도, 반복 편차, 교정 불확도, 모델 편향은 같은 숫자가 아니다. 예시 보수적 수용 규칙 |e_i|+U_i≤τ_E는 통과, |e_i|-U_i>τ_E는 실패, 나머지는 불확정으로 정한다. 실제 목적 기반 τ_E 및 힘·형상 허용오차는 사용자 승인 자료가 없으므로 not found. 임시 예시로 교정 집합 에너지 중앙값의 5%를 정할 수 있으나 이는 본 보고서의 가정이며 표준이나 문헌 허용오차가 아니다. 검증 결과를 보기 전에 결정하고 결과에 맞춰 고치지 않는다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 ; 실제 맹검의 사례 https://doi.org/10.1007/s12289-026-01984-1 .

## 8. 재사용 우선순위, 결함 및 조사 한계

권장 우선순위는 D03 소규모 HDF5로 힘–변위 적산, D05로 유압 손실 부분 교정, D01/D02로 성형 모델 교차 검증, T01로 공통 엔진 연결, T02로 회로 독립 구현 비교, D04로 FE 대리모델 및 형상 자료 확장이다. D06의 시험 성격과 D07의 실제 파일 크기·스키마, D08/D09의 파일 접근을 별도 체크한다. 기준 모델은 측정된 일을 예측 입력에 몰래 넣지 않으며 같은 파일의 예측 대상 채널로 모델을 교정한 결과를 독립 검증이라 부르지 않는다.

조사 한계: 일반 웹 검색 및 공개 저장소/논문/공식 코드 문서로 확인하였다. GitHub 총론의 원문을 읽었고 특히 기존 조사에 없던 EXACT, NUMISHEET, ZeMA, 항공 펌프, DDACS, 두 유압 코드 및 Carrillo 등록본을 우선 추가했다. 기존 자료는 새 스키마·권한·라이선스 사실이 발견될 때만 다시 검토했다. Zenodo EXACT 원 페이지 열기는 429, NUMISHEET 원시 저장소와 일부 DaRUS/LUIS 페이지는 캐시/접근 실패, Brose Drive는 접근 실패였다. 원 논문 HTML 및 공개 메타데이터와 실제 원본 파일 검수를 구분했다. PDF 원본의 그림을 새로 디지타이징하지 않았고 수치열을 새로 추출하지 않았다. 실제 HDF5/ZIP/MAT 파일 다운로드·실행, OpenHydraulics/Hopsan 실행, 보류 예측 결과는 모두 미수행이다. 전체 스트로크 동기 압력–변위–유효전력 파일 및 교정 불확도는 not found. 모델 적용 목적과 수용 허용오차는 연구자가 제안한 값이므로 제품 결정을 대신하지 않는다.

## 9. 최종 권고 — 이 관점이 TAKT 공통 엔진에서 바꾸는 것

| 권고 ID | 변경할 사항 | 근거 URL |
|---|---|---|
| M113-D-R01 | 단일 전기에너지 검증 등급 대신 성형 일, 회로 손실, 전체 전력, 부품 형상을 별도 검증·표시 | https://doi.org/10.18419/DARUS-5589 ; https://doi.org/10.24432/C5CW21 ; https://www.iso.org/standard/66354.html |
| M113-D-R02 | RDDAC 174 MB 작은 묶음부터, force/data의 punch_pos·total_force와 raw 영점/구간을 우선 확인 | https://rddac.readthedocs.io/en/latest/hdf5-structure/ ; https://rddac.readthedocs.io/en/stable/preprocessing/force/ ; https://github.com/BaumSebastian/RDDAC |
| M113-D-R03 | EXACT AA6016 컵의 하중과 두께로 두 번째 물리 경계 시험, ironing·마찰 민감도 분리 | https://doi.org/10.5281/zenodo.6874577 ; https://doi.org/10.1007/s12289-022-01672-w |
| M113-D-R04 | NUMISHEET처럼 재료 교정 자료와 독립 힘/변형률 정답을 분리하고 보류 후 보정은 별도 실험 처리 | https://doi.org/10.5281/zenodo.18431261 ; https://doi.org/10.1007/s12289-026-02026-6 ; https://doi.org/10.1007/s12289-026-01984-1 |
| M113-D-R05 | ZeMA에서 압력·유량·EPS1의 부분 검증 어댑터를 만들되 100/10/1 Hz 채널 및 상태별 보류, 경계 확인 | https://doi.org/10.24432/C5CW21 ; https://zenodo.org/records/1323611 ; https://doi.org/10.1109/I2MTC.2015.7151267 |
| M113-D-R06 | 펌프 데이터의 속도·압력·용적·온도·토크 경계를 고정, 대상 기종의 계수를 모르면 미확정 | https://doi.org/10.17632/xw8gjjk9km.1 ; https://doi.org/10.3390/en15114030 |
| M113-D-R07 | DDACS는 FE 대리모델, RDDAC는 실험 형상과 하중 검증으로 구별. 매칭/누락/보정 처리 기록 | https://doi.org/10.18419/DARUS-4801 ; https://doi.org/10.1007/s12666-026-03870-5 ; https://github.com/BaumSebastian/DDACS |
| M113-D-R08 | 다단 프레스 공정별 force-displacement 및 형상 상태 연결을 LUIS 후보로 검수 | https://doi.org/10.25835/r9yt5ut7 ; https://data.uni-hannover.de/en/dataset/press-set |
| M113-D-R09 | OpenHydraulics v2.0.0과 Hopsan CLI를 검산 후보로 등록, 라이선스·버전·상태 및 FMI 실험 후 채택 | https://github.com/modelica-3rdparty/OpenHydraulics ; https://github.com/Hopsan/hopsan |
| M113-D-R10 | Carrillo의 Restricted 파일과 Brose Drive를 공개 원시 자료로 확정하지 말고 유효전력·동기·권한을 확인. 부족하면 실제 계측 | https://zenodo.org/records/18369327 ; https://doi.org/10.3390/data8040072 ; https://drive.google.com/drive/folders/1D7IIgGiojowqyr2a4Aqt3KmV3e9BPRt3 ; https://www.fluke.com/en-gb/product/electrical-testing/power-quality/1760 |
| M113-D-R11 | 원시/처리/합성/FE 구분, 자료 해시, 사전 허용오차 및 불확도, 미검증 상태를 결과에 의무 기록 | https://github.com/BaumSebastian/RDDAC ; https://standards.nasa.gov/node/263 ; https://doi.org/10.59161/JCGM100-2008E |

