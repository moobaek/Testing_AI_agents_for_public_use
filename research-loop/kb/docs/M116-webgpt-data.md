---
id: M116-webgpt-data
question_id: M116
domain: manufacturing-processes
source: webgpt-data
title: 레이저 절단 속도와 절폭·보조 가스 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LASER_CUTTING 행의 공정 모델·실측 연결 한계
---
# M116 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M116 추가 연구 — 레이저 판재 절단의 공개 검증 자산, 재현 패키지 및 오픈소스

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터/공통 물리 엔진의 레이저 판재 절단 공정. 이 보고서는 모델 일반론을 다시 조사하는 대신 **무엇을 다운로드하여 어떤 관측량과 비교할 수 있는가**를 중심으로 한다.

기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M116/webgpt.md (GitHub 플러그인으로 읽음). 기존 보고서의 Vora 3 mm Ti6Al4V L9, Orazi 노즐 유량표, Lind 에너지수지, Thomas 단면, Mahrle 드로스 자료와 그 보류 계산은 재수록하지 않는다. 이 자료들은 비교 기준 및 가스 데이터 공백을 설명할 때만 참조한다. Deep Research 미사용.

판정 표기: **[확립]** 보존법칙, 저장소가 명시하는 내용, 논문이 직접 보고한 측정; **[관행]** 출처에 나온 실험 방법; **[조건부]** 특정 실험 또는 데이터 범위에만 타당; **[제안]** 이번 연구에서 고안한 데이터 계약·축약모델·채점법. **not found**는 이번 조사에서 접근·확인하지 못했다는 뜻이며 존재하지 않는다는 단정이 아니다. 원문 공개, 데이터 공개, 상업적 재사용 가능, 기계 판독 가능, 실제 재현 완료를 분리한다. 원자료를 내려받아 실행하거나 계측기를 교정한 것은 아니다. 몇몇 DOI 랜딩과 개별 테이블에 캐시 오류가 있었고 PDF 화면 캡처 시도도 실패했다. 확인된 메타데이터와 HTML 본문만 사용한다.

## 0. 결론 — 하나의 데이터셋으로 모든 현상을 승인하지 않는다

가장 실용적인 조합은 (1) Pocorni 등의 CC BY 4.0 절단 단면 좌표/다항식, (2) Alsaadawy 등의 성공·실패를 포함한 4 mm Ti 합금 실험표, (3) Levichev의 실제 절단 영상/드로스 사진 재현 패키지, (4) 기존 보고서의 Orazi 가스 유량표, (5) Goffin 등의 산업 장비 전력 계측 패키지이다. 각자 서로 다른 출력의 정답지다. 특히 (3)은 공개 열람되지만 비상업·변경금지 조건이라 상용 엔진 내장용 개방형 데이터가 아니다.

| 자산 | 바로 가능한 검증 | 불가능하거나 보류할 검증 | 출처 URL |
|---|---|---|---|
| Pocorni 좌표+식 | 단면 수치 적분, 테이퍼, 비선형 단면 기하 | 입력 시간 이력/가스 유량/실패 확률 | https://doi.org/10.17632/8xrb8rr7kc.1 ; https://doi.org/10.17632/53rsm97hjb.1 |
| Alsaadawy 4 mm Ti | 상·하 폭, 드로스 높이, 실패 레이블 | 독립 흡수율 및 실제 누적 가스 | https://doi.org/10.1007/s13369-024-09083-6 |
| KU Leuven 영상+품질 패키지 | 속도에 따른 드로스 면적과 품질 분류, 영상 신호 검증 후보 | 범용 회귀계수, 원본 파일 미열람 상태에서 정량 재현 주장 | https://doi.org/10.48804/XFC8PQ |
| Stuttgart X-ray | 절단 전면/용융막 시공간 관측, 좌표와 시간 단위 | 전 두께·전 재질·가스 사용량, 미관통 전이 전체 | https://doi.org/10.18419/DARUS-1824 |
| Goffin 계측 패키지 | 장비 전기 에너지 장부와 운전상태 | 광흡수율, 절단폭, 가스 실측 | https://doi.org/10.17028/rd.lboro.23545758 ; https://doi.org/10.1007/s40684-023-00563-y |
| Modelica MSL | 공급관·밸브의 압축성 유량 모델 | 레이저 kerf 내부 다상유동과 실제 노즐 계수 | https://github.com/modelica/ModelicaStandardLibrary ; https://build.openmodelica.org/Documentation/Modelica.Fluid.Valves.ValveCompressible.html |
| NIST AM-Bench | 에너지 결합 서브모델, 교정 오류 관리, 블라인드 시험 설계 | 판재 관통 절단/드로스/보조가스의 직접 벤치마크 | https://www.nist.gov/ambench/benchmark-test-data ; https://data.nist.gov/od/id/mds2-3842 |

[제안] 프로파일 상태는 **equations_defined / data_located / data_imported / calibration_reproduced / heldout_passed** 순으로 분리한다. 이번 결과는 자료 발견과 일부 공개 수치의 계산 예까지이며, 독립적인 전체 공정 정확도 승인은 아니다.

## 1. 공개 파일 저장소 — 실측 기하와 동적 현상

### D01. 절단 전면 및 kerf 좌표: Pocorni, Powell, Frostevarg, Kaplan

- 논문: J. Pocorni, J. Powell, J. Frostevarg, A.F.H. Kaplan, 2018, Optics & Laser Technology 103, 318–326, The geometry of the cutting front created by Fibre and CO2 lasers when profiling stainless steel under standard commercial conditions. https://doi.org/10.1016/j.optlastec.2018.01.055 ; 대학 서지 https://ltu.diva-portal.org/smash/person.jsf?pid=authority-person%3A101619 .
- 좌표 데이터: Mendeley Data V1, 2018-08-30, https://data.mendeley.com/datasets/8xrb8rr7kc/1 ; https://doi.org/10.17632/8xrb8rr7kc.1 . Download All에서 TXT 파일을 받는다. CC BY 4.0. 총 바이트와 TXT별 행수: not found(파일 목록 미표시).
- 다항식 데이터: 별도 Mendeley Data V1, https://data.mendeley.com/datasets/53rsm97hjb/1 ; https://doi.org/10.17632/53rsm97hjb.1 . CC BY 4.0. 두께 2, 3, 5, 10 mm × CO2/Fibre × CutFront/Kerf의 16 MAT 파일, 각 약 2.16–3.08 KB(저장소 표시). ZIP 실제 크기는 not found.
- 예: 2mm_Fibre_CutFront_RawData.txt, 3mm_CO2_Kerf_RawData.txt, 3mm_CO2_Kerf_Equation.mat. MAT의 fitobject는 전면, fitobjectLower/fitobjectUpper는 kerf 양측의 MATLAB cfit 객체이다. TXT y1,z1과 y2,z2는 서로 다른 측벽에 해당한다. 저장소 설명상 좌표가 90도 반시계 회전되어 left/right가 lower/upper에 대응한다. 출처: 위 두 저장소.
- [확립/조건부] 논문의 실험은 상용 조건의 스테인리스 절단을 정지시켜 보존한 전면 형상을 측정하고 곡선 근사한 것이다. 파일명의 RawData가 센서 원시값임을 보장하지 않는다. 저장소는 곡선 피팅의 좌표라고 명시한다. 두 패키지는 같은 실험에서 파생되므로 독립 검증 쌍이 아니다.
- 검증 가능: CAD 좌표 변환, 두 측벽의 폭과 평균 단면적, 상하 테이퍼, 전면 경사 계산. 계수 또는 피팅 곡선을 사용하여 자체 단면 모델과 비교 가능.
- 검증 불가: 독립 센서 오차, 폴리노미얼 피팅 이전의 원시 스캔, 동일 속도에서 gas flow 및 드로스, 절단 실패 확률. 정확한 실험별 출력·속도·초점·가스 및 측정 확장불확도는 이번 접근에서 not found. 논문 전체 표는 확보하지 못했으므로 이를 넣기 전 물리 프로파일 학습을 승인하지 않는다.
- 라이선스: 재가공 CSV는 원저자/DOI/CC BY 4.0/변경 사항 명기. MATLAB 파일의 객체 호환 문제를 피하려면 TXT 우선, 다항식 계수는 별도 추출(실제 변환 실행 미수행). https://creativecommons.org/licenses/by/4.0/

[제안] 단면 검증 알고리즘. 물리적인 판재 깊이 축 z와 폭 축 y를 먼저 정렬하고 단위를 m로 변환한다. 두 벽의 공통 깊이 범위에서

$$
w(z)=|y_R(z)-y_L(z)|,\qquad F=\int_0^h w(z)\,dz,\qquad
\bar w=F/h.
$$

w, h, z, y는 m, F는 m², 평균 폭은 m. 두 벽의 차는 동일 깊이에서 계산하며 좌표 배열 인덱스 차가 아니다. 다각형 보간 시

$$
F_{\rm trap}=\sum_{j=1}^{N-1}\frac{w_j+w_{j+1}}2(z_{j+1}-z_j)
$$

N은 공통 깊이 표본 수. 단면이 완전하지 않으면 외삽하지 말고 coverage를 기록한다. 상·하 폭만의 사다리꼴 F_lin=h(w_top+w_bottom)/2에 대한 상대 편차를 (F_lin−F)/F로 정의(F>0); 이 계산은 기하 근사의 검증이지 실제 공정 물리 정확도 검증이 아니다. 동일 조건의 TXT와 MAT을 비교할 때도 정답 불확도를 추정했다고 하지 않는다.

### D02. 절단 품질의 재현 패키지: KU Leuven RDR

Levichev, Nikita (2023), Replication Data for: Coaxial camera-based monitoring of fiber laser cutting of thick plates, KU Leuven RDR V1. https://doi.org/10.48804/XFC8PQ ; 저장소 https://rdr.kuleuven.be/dataset.xhtml?persistentId=doi%3A10.48804%2FXFC8PQ . 원 논문: N. Levichev, G. Costa Rodrigues, V. Vorkov, J.R. Duflou (2021), Optics & Laser Technology 136, 106743, https://doi.org/10.1016/j.optlastec.2020.106743 .

- 획득: Download ZIP 또는 Globus Transfer, 349.5 MB, 전체 목록 148개 파일 표시. README.txt 11.5 KB, MD5 350d56b9a83b772bdbd1c858080a102a. PDF, AVI, JPG, MLAPP 형식. 이미지 필터 적용 목록은 16개 파일로 전체 파일 수와 다르다. 저장소 원본 데이터 설명과 파일 목록으로 확인했으며 ZIP 및 README 본문 직접 다운로드는 미수행/접근 실패.
- 라이선스 **CC BY-NC-ND 4.0**. https://creativecommons.org/licenses/by-nc-nd/4.0/ . 공개 접근이 상용 재배포나 변환 결과 공개의 허용을 의미하지 않는다. 원문 파일, 파생 데이터, 코드의 권리 확인을 별도로 하고 제품 내장 전에 권리자 허락을 확보한다. 공개 저장소에 데이터 자체를 복사하지 않는다.
- [확립] 논문은 4 kW 이터븀 파이버 레이저, 15 mm 연강 및 12 mm 스테인리스, 서로 다른 속도의 절단 품질과 동축 카메라 영상의 관계를 조사했다. 용융 절단의 Fig.6 품질 지표, Fig.7 절단면, Fig.5 MATLAB 영상처리 알고리즘이 대응한다. 논문 페이지: https://www.sciencedirect.com/science/article/pii/S0030399220313761 .
- 직접 확인한 원시 파일 위치와 조건(파일명에서 읽은 속도):
  - Fusion cutting/Dross pictures/4_700mmmin_leftedge.jpg (441.0 KB, MD5 177ad183a2c8eece6fd1588628daf70a);
  - Fusion cutting/Dross pictures/5_770mmmin_rightedge.jpg (449.5 KB);
  - Fusion cutting/Dross pictures/8_980mmmin_rightedge.jpg (339.4 KB, MD5 10e92963e49160141bd99e12f3bfe4c5);
  - Flame cutting/Roughness measurements/2_770mmmin_bottom.pdf (19.5 KB).
  출처: 위 RDR 저장소 파일 목록. 좌우 edge를 구분한다. 단위는 파일명에 적힌 mm/min이며 공작물의 실제 동적 이송 이력을 확인한 것은 아니다.
- [조건부] Fig.6의 저속 영역은 드로스가 많고 중간 속도 영역에서 품질이 개선된다. 저속부터 고속까지 단조함수를 일반 법칙으로 적용하지 않는다. 화염 절단에서는 노즐이 관측을 가리는 문제가 보고되었다. 원 논문 DOI 위와 같음.
- 수치 비교: Fig.6에 드로스 면적 등 품질 측정이 있고 이미지 자체가 재현 자산이다. 그러나 Fig.6의 좌표 전체, 사진의 공간 교정 및 드로스 면적 수치, 동일 시편의 top/bottom kerf 수치, 교정 불확도, 노즐 유량 이력은 이번 접근에서 not found. 파일명을 근거로 정답 수치를 발명하지 않는다.
- 가능한 검증: 동일 시편의 품질사진으로부터 드로스 면적 추출 알고리즘, 영상의 시간변화/속도별 불량 분류, 모델의 적용 제외 조건. 모델 실행 결과의 높이와 원문 면적을 직접 대조하지 않는다. 영상 MLAPP 파일이 있다는 사실은 OSI 오픈소스 코드 라이선스를 의미하지 않는다.

[제안] 드로스 사진의 물리 스케일이 s [mm/pixel]이고 드로스 마스크가 n 픽셀이면 투영면적 A_D=n s² [mm²]. 검사 edge 길이 L_e [mm]일 때 A_D/L_e [mm²/mm]을 사용 가능. 이는 평균 높이와 차원이 같더라도 단면 돌출 높이와 동일한 측정량이 아니다. 동일 검사 조건에서 좌우 합계인지 각 면별인지 고정. 실제 확대율과 투영기하 미확인 시 pixel²까지만 보존하고 물리량 채점 금지.

### D03. 시간해상 X-ray: Universität Stuttgart DaRUS

Lind, Hagenlocher, Blazquez-Sanchez, Hummel, Olowinsky, Weber, Graf (2021), High-speed synchrotron X-ray video of the laser beam cutting process in a 2 mm thick sheet of aluminium, https://doi.org/10.18419/DARUS-1824 ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2Fdarus-1824 . 관련 논문 IOP Conference Series: Materials Science and Engineering 1135, 012009 (2021), https://doi.org/10.1088/1757-899X/1135/1/012009 .

- 파일: Figure_3,6.avi, 18.7 MB, 1개, MD5 7431d6b248e2e9492f0a74e4e339bf8a. ZIP 또는 개별 다운로드. CC BY 4.0. 저장소 버전 표시는 1.2, 인용 표기는 V1. 취득 후 정확한 버전 및 파일 hash를 고정.
- 다음 수치는 저장소 Engineering/Process Metadata의 해당 영상 조건이다(범위나 최적값이 아님).

| 항목 | 값 | 출처 |
|---|---|---|
| 재료/형상 | AlMg3, 100×4×2 mm | https://doi.org/10.18419/DARUS-1824 |
| 광출력, 파장 | 1000 W, 1030 nm | https://doi.org/10.18419/DARUS-1824 |
| 초점 waist, 표면 빔 직경 | 150 µm, 184 µm | https://doi.org/10.18419/DARUS-1824 |
| 초점 위치 | +2 mm(저장소 원 부호, 우리 좌표와 변환 확인 필요) | https://doi.org/10.18419/DARUS-1824 |
| 속도 | 1.75 m/min | https://doi.org/10.18419/DARUS-1824 |
| 가스 압력 / 노즐 / 간격 | 2 bar(압력 기준 확인 필요) / 3 mm / 1 mm | https://doi.org/10.18419/DARUS-1824 |
| 영상 계측 | 1000 fps, 256 px/mm, 920×920 px, 노출 0.001 s, X-ray 37.7 keV | https://doi.org/10.18419/DARUS-1824 |

- [계산] 프레임 간격 1 ms; 1 pixel=1000/256=3.90625 µm. 이 값은 해상도 환산이지 위치 오차 ±3.90625 µm라고 주장할 수 없다. 실측 위치 불확도 not found.
- [확립] 영상은 flat-field 보정 및 Kalman filtering 등 ImageJ 1.52q 후처리를 거쳤고 색으로 절단 전면 및 kerf를 표시한다. 원본 비가공 X-ray 프레임과 완전한 3D 복원 정답지는 not found. 출처 위 DaRUS metadata.
- [제안] x_f(z,t) [mm] 전면 좌표, 국소 용융막 두께 δ(z,t) [µm] 및 프레임별 변동을 예측하는 고충실도 서브모델의 검증 후보로 사용. 1프레임을 독립 시편으로 세지 않고 연속된 시퀀스를 한 실험으로 묶는다. 영상 픽셀별 참값은 직접 열람·분할하지 않아 not found.
- 기존 연구의 2020년 loss-of-cut 10 mm X-ray 논문 https://doi.org/10.1016/j.jmapro.2020.10.068 와 혼동하지 않는다. D03은 2021년 2 mm 알루미늄 한 조건의 영상이다. 따라서 미관통 시간별 깊이 정답지, 전체 절단폭-속도 곡선, gas kg/s를 검증할 수 없다.

### D04. 속도별 화염 절단 영상 및 동적 빔 형상 영상

| 데이터/서지 | 획득·라이선스·크기 | 검증 가능/제약 |
|---|---|---|
| Levichev, Staudt, Schmidt, Duflou (2021), Mendeley Data V1, High-speed trim-cut videos of laser flame cutting; CIRP Annals 논문 https://doi.org/10.1016/j.cirp.2021.04.015 | https://data.mendeley.com/datasets/2tknbm2b4s/1 ; https://doi.org/10.17632/2tknbm2b4s.1 ; CC BY 4.0, 30 kfps, 15 mm 연강 3가지 속도. 바이트·파일 수 not found | 산소/화염 절단의 동적 전면 영상. trim-cut 관측 기하, 원 논문 속도·보조가스·영상 교정 확인 필요; 질소 일반 판재의 폭/가스 직접 검증 불가 |
| Levichev (2023), KU Leuven RDR V1, High-speed videos of the laser cutting process; Levichev, Vetrano, Duflou, Optics and Lasers in Engineering 161 (2023) 107333 | https://doi.org/10.48804/KLCB4W ; https://doi.org/10.1016/j.optlaseng.2022.107333 ; ZIP/Globus 808.0 MB, AVI, CC BY-NC-ND 4.0; 파일 수 not found | 동적 빔 성형과 전면/용융 흐름 검증 후보. 재배포·변환·상용 이용 권리 확인 필수; 프레임별 정답 폭, 가스 사용량 not found. |

이 두 패키지는 D02와 다른 연구 목적·데이터다. D04를 프레임 단위로 무작위 split하면 동일 실험의 프레임이 학습/평가에 섞일 수 있으므로 실험 단위로 분리하는 것이 이번 연구의 권고다.

## 2. 공개 논문표 — 수치 정답과 미관통을 포함한 별도 사례

### D05. 4 mm Ti–6Al–4V, 상하 폭과 드로스 및 실패

Muhammad Alsaadawy, Montasser Dewidar, A. Said, Ibrahem Maher, Taher A. Shehabeldeen, 2024 온라인/2025 권호, Arabian Journal for Science and Engineering 50, 2425–2442, Investigation of the Effect of Laser Cutting Parameters on Surface and Kerf Quality of Thick Ti–6Al–4V Alloy Sheets. https://doi.org/10.1007/s13369-024-09083-6 ; https://link.springer.com/article/10.1007/s13369-024-09083-6 . 논문 CC BY 4.0. 별도 CSV, SEM 원본 이미지 전체, 분석 스크립트, 바이트 수 not found. 공개 표로 재구성할 때 저자·DOI·라이선스·변환을 기록한다.

[확립/관행] §2.1–2.4: 파이버 장비 OR_p4020 t3 3 kW Raycus, 중심파장 1080±5 nm, 최대 modulation frequency 5 kHz, 제조장비 설명상 power instability ±1.5%, 질소, 4 mm Ti 합금. 받은 120×80×4 mm 재료를 80×10×4 mm 시편으로 나누어 고정. 고정 조건은 Table 3, 변수 수준은 Table 4, L9의 성공 상태는 Table 5, 폭은 Table 7/Fig.12, 드로스는 Table 9/Fig.17, 단면 SEM은 Figs.14,16,18. §2.4는 JEOL JSM IT 100 SEM과 ImageJ 사용, 폭은 절단선당 약 3–5점 평균, 드로스는 높이 1회 측정을 명시한다. 반복 폭의 ±값은 본문에 있으나 그것이 교정된 장비의 확장불확도인지 not found. ±1.5% 출력 불안정성을 전체 광출력 측정불확도로 대체하지 않는다. 실제 가스 질량유량·초점 waist와 시간 이력은 확인하지 못했다. 출처 위 DOI.

다음은 §3.2–3.4 본문과 그림 캡션에서 직접 확인한 수치 발췌 및 단위 환산이다. Table 5,7,9의 세부 셀 페이지 열기 실패 때문에 확인하지 않은 셀은 not found. 한 행의 시편·조건·품질을 정확하게 조인하는 것이 목적이며 표 전체를 완전하게 추출했다고 주장하지 않는다.

| 시편 | P [kW] | v [mm/min] | p [bar, 원 보고 스케일] | 관통 | 상폭 [mm] | 하폭 [mm] | 드로스 높이 [mm] |
|---|---:|---:|---:|---|---:|---:|---:|
| 1 | 2 | 1000 | 6 | 성공 | not found | not found | not found |
| 2 | 2 | 1500 | 8 | 성공 | not found | not found | 0.370 |
| 3 | 2 | 2000 | 10 | 실패 | N/A | N/A | N/A |
| 4 | 2.5 | 1000 | 8 | 성공 | 0.896±0.004 | not found | 0.807 |
| 5 | 2.5 | 1500 | 10 | 성공 | 0.774±0.016 | 0.408±0.039 | 1.183 |
| 6 | 2.5 | 2000 | 6 | 실패 | N/A | N/A | N/A |
| 7 | 3 | 1000 | 10 | 성공 | 1.377±0.015 | 0.439±0.017 | 0.546 |
| 8 | 3 | 1500 | 6 | 성공 | not found | not found | 0.719 |
| 9 | 3 | 2000 | 8 | 성공 | 1.043±0.021 | 0.640±0.029 | 0.270 |

모든 행 출처: https://doi.org/10.1007/s13369-024-09083-6 (§3.2–3.4, 특히 Figs.14,16,18 캡션). N/A는 정상 관통폭/드로스 높이의 평가 제외이며 미관통의 물리적 홈 폭이 0이라는 뜻이 아니다. 시편 1은 하폭>상폭이라는 특이 사례라 테이퍼 도표에서 저자가 제외했다(§3.3); 우리 라이브러리는 삭제하지 않고 별도 경고로 보존한다. 시편 3과 6은 정상폭 회귀에서 제외되었으나 관통 게이트 검증에서는 가장 중요한 데이터다. 원문 일부 설명에는 시편 7의 출력과 관련한 서술 불일치가 있어 Fig.14,16 및 §3.2의 3 kW를 사용하고 감사 플래그를 남긴다.

[조건부] 이 자료로 얻는 범위는 P=2–3 kW, v=1000–2000 mm/min, 보고 압력 6–10 bar의 L9 설계 범위, 두께 4 mm, 동일 장비·재료에 한한다. 각 독립 변수를 범위 안에서 임의 조합할 수 있는 완전 factorial이 아니다. 관통 실패 2/9는 실험 설계점 중 관측 실패 분율이지 실제 생산 불량률이 아니다. 기존 3 mm Vora 모델과 물성/출력/가스 조건이 다르므로 두 자료를 무조건 합쳐 회귀하지 않는다. https://doi.org/10.3390/met11091461 ; https://doi.org/10.1007/s13369-024-09083-6 .

### D06. AISI 304 및 다른 판재 데이터 후보와 결함

| 원문/서지 | 수치 및 위치 | 라이선스/크기/알려진 한계 |
|---|---|---|
| Cebeci, Özlü, Demir (2022), Nigde Omer Halisdemir University Journal of Engineering Sciences 11(2), https://dergipark.org.tr/en/pub/ngumuh/article/764983 | 압력 0.8/1 bar, 속도 20/24/28/32 mm/s, 주파수 3500/4000/4500/5000 Hz, 디지털 현미경 폭과 드로스. PDF Download 링크 | PDF 세부 표/그림 수치·교정 불확도·파일 크기·데이터 라이선스 not found. 주파수 효과에 대해 초록 자체가 상이한 표현을 포함하므로 본문 확인 전 계수 채택 금지. CW 질소 프로파일과 별도 |
| Ali, Abdelmonem, Elsoeudy, Abdel Mohsen, Elzayady (2025), Scientific Reports 15, 41036, https://doi.org/10.1038/s41598-025-24932-6 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12635116/ | AISI 304 4 mm, 15회, 속도 1.5–3.5 m/min, focus 30–50%, 14 bar. Fig.7 kerf, Table 6 최적조건 | 공개 논문, 별도 데이터 라이선스/원 CSV/계측 불확도/파일크기 not found. 초록의 2,000 W와 결론의 200 W, 최저 138 µm의 focus 50%와 본문·Table 6의 30%가 불일치. 명시적 정정 확인 전 수치 회귀 blocked |
| 2020 Applied Sciences 10, 4956, Experimental Investigation of Industrial Laser Cutting, https://doi.org/10.3390/app10144956 | AlMg3/AISI304 질소와 St37-2 산소, 5 kW CO2 장비, 약 0.3 mm spot, 상하폭·테이퍼·거칠기; Table 2 재료 물성 | 별도 데이터 파일, 크기, 개별 교정 불확도 not found. 논문 열람 시 429 오류; 검색 색인의 Table 2에서 AISI304 solidus 1450°C > liquidus 1400°C로 표기. 원문/정오표 대조 전 물성 import 금지. 불량 배제 검사로 실패 회귀에 부적합 |
| Suwito, Brueckner, Kaplan (2026), Int J Adv Manuf Technol 145, 3839–3854, https://doi.org/10.1007/s00170-026-18426-6 | 100 µm stainless foil, Table 1–2, Eq.1 line energy, 초기 70회 초과 시험 중 대표 8조건, 4000 fps/250 µs 노출. 드로스 직경 220–420 µm, 모드별 약 3 ms/18 ms drop completion, 한쪽 연속 최대 36개 | 원자료는 합리적 요청 시 제공(공개 다운로드 not found); 파일크기·계측불확도 not found. 직경과 높이는 다른 지표, 대표조건 선택으로 발생확률 추정 불가. 배터리 박막에 별도 프로파일 필요 |
| Lai et al. (2017), J Phys Conf Ser 844, 012062, https://doi.org/10.1088/1742-6596/844/1/012062 | 박판 스테인리스 두께, 속도, 디포커스, 압력에 따른 폭·드로스·직각도 | 공개 초록, 전체 원표·라이선스·파일 크기·불확도 not found. 추가 취득 후보 |

이 표는 논문에 공개된 입력 범위와 오류 후보를 기록한 것이다. 정오표가 발견되지 않았다고 해서 연구 전체가 틀렸다는 뜻은 아니다. 숫자와 원문 표 간 일관성을 우선 검증하고, 오류 후보는 자동 보정하지 않는다.

### D07. 형상 전이 반례 — 튜브 자료는 판재 검증으로 세지 않는다

Alexandre Miguel de Almeida Fabião (2022), Universidade do Porto FEUP, 석사학위논문 Optimization of the Laser Cutting Process for Different Metallic Materials. https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 . PDF 공개. 명시적 데이터 재사용 라이선스/별도 파일 크기/교정 불확도 not found. Table 20(인쇄 p.48)에는 AISI304 3 mm 튜브의 9행 속도·초점·가스·폭·드로스 높이가 있고 Table 21은 표면사진. 예 C1(v=4 m/min, focus −2 mm, p=14 bar, w=292.94 µm, D=350.56 µm), C5(v=5, focus 0, p=16, w=543.59 µm, D=402.96 µm). 출처 위 PDF, Table 20. PDF screenshot 캐시 오류; 표 텍스트로 확인. 이 숫자로 판재 모형의 오차 합격을 주장하지 않는다. 튜브의 기하/고정/가스 유동 차이를 검토할 별도 형상 프로파일만 제안한다.

## 3. 가스 및 전력 유틸리티에 대한 데이터 공백과 대체 검증

### D08. 산업 장비 전력의 공개 데이터

Nicholas Goffin, Lewis C.R. Jones, John R. Tyrer, Jinglei Ouyang (2023 온라인/2024 권호), Int J Precision Engineering and Manufacturing-Green Technology 11, 765–779, Industrial Energy Optimisation: A Laser Cutting Case Study. https://doi.org/10.1007/s40684-023-00563-y . 논문 Data availability의 데이터 DOI https://doi.org/10.17028/rd.lboro.23545758 (Loughborough University Repository). DOI와 Figshare API 재접근 시 캐시 오류; 파일별 형식·바이트·라이선스 not found. 논문이 공개라고 데이터의 상용 사용권을 추정하지 않는다.

[확립/관행] §2.1: 0.2–0.5 mm 박판을 처리하는 산업 현장, 2 kW disk laser/1030 nm의 Trumpf TruLaser Cell 3000, 6개 제품, 광출력 설정 300 W. MultiCube 950으로 레이저 소스, 칠러, 셀 세 전기 연결을 동시 측정; 최대 1 point/s, 각 점에 1200 sub-samples/s. 저자에 따르면 BS EN 60688:2013의 Class 0.25(kW,kVA) 장비 정확도 ±0.25%. 이것은 전체 계측 사슬의 확장불확도와 동일하지 않다. 제품 4/6 사진은 상업적 이유로 누락. 출처 위 논문 §2.1/Table 1.

[제안] 세 채널의 순간 전력 P_el,j [W]를 더해 E_el=∫Σ_j P_el,j dt [J] 또는 kWh로 환산한다. 같은 job/제품 수 N_good으로 나눌 때 E_el/N_good [J/합격품]; N_good=0이면 null. idle, configuring, processing, changeover의 경계별 에너지 적분 검증에 사용. 이 자료는 광흡수 출력이 아니며 가스 소비 및 kerf 품질은 검증하지 못한다.

### D09. 실제 가스를 측정했지만 공개 원자료가 확인되지 않은 사례

Artur Krause, Tobias Dannerbauer, Steffen Wagenmann, Greta Tjaden, Robin Ströbel, Jürgen Fleischer, Albert Albers, Nikola Bursac (2024), Procedia CIRP 130, 1674–1679, Enhancing efficiency and environmental performance of laser-cutting machine tools: An explainable machine learning approach. https://doi.org/10.1016/j.procir.2024.10.299 ; 공개 PDF https://publikationen.bibliothek.kit.edu/1000176787/155836456 .

[확립] §4: 제조사 내부 분석 데이터, 자동 solid-state laser cutting 장비, 약 3개월 전기·N2·O2·압축공기 센서의 초 단위 기록을 프로그램 단위로 변환. 최종 898 프로그램 실행, 51 특징, 4 자원 소비 목표. NC 사전 프로그램의 kerf, pressure, power, speed 및 윤곽 길이를 포함한다. 이는 실제 계측 kerf width가 아니라 프로그래밍 데이터일 수 있다. 결측을 0으로 설정하거나 제외하는 처리도 기술한다. 논문 CC BY-NC-ND 4.0, 데이터 자체의 다운로드 URL·라이선스·바이트·유량계 모델/교정 불확도 not found. PDF screenshot 캐시 오류로 텍스트 §4를 확인했다.

[제안] 우리 로그와 유사한 데이터 구조의 설계 근거로만 사용한다. 실제 데이터 확보 시에도 missing→0 치환을 금지하고 sensor_valid 필드를 둔다. 가스 소비 회귀가 잘 맞는다는 논문의 결과를 우리 시뮬레이터의 검증 통과로 세지 않는다.

추가적인 가스 관련 자료:
- Kellens, Costa Rodrigues, Dewulf, Duflou (2014), Physics Procedia 56, 854–864, https://doi.org/10.1016/j.phpro.2014.08.104 . 논문 공개 CC BY-NC-ND 3.0(저자 공개본 https://www.researchgate.net/publication/270999380_Energy_and_Resource_Efficiency_of_Laser_Cutting_Processes ); 독립 다운로드 원시 가스 데이터와 유량계 교정 not found.
- 2024 Processes 12, 377, https://doi.org/10.3390/pr12020377 . §2.1.3은 압력-노즐직경 관계로 계산한 유량과 가공시간으로 산출한 총량을 사용한다. 계산된 가스량을 독립 실측으로 피팅하지 않는다. 별도 데이터 파일·불확도 not found.
- 직접 실험 가스 수치의 우선 참조는 기존 M116 보고서의 Orazi, Darwish, Reggiani (2019), Metals 9, 1257, https://doi.org/10.3390/met9121257 Table 3. 새로운 조사에서는 이 표를 넘어 동일 장비의 시간정합 P(t), v(t), mass flow(t), kerf 및 드로스를 포함한 독립 공개 원장 **not found**. 기존 보고서의 가스 회귀가 이미 다뤄졌으므로 중복 계산하지 않는다.

## 4. 재사용 가능한 오픈소스 및 인접 분야 챌린지

### S01. Modelica Standard Library — 가스 공급망의 최소 재사용 후보

Modelica Association, MSL v4.1.0(2025-05-23 릴리스), https://github.com/modelica/ModelicaStandardLibrary ; BSD-3-Clause https://github.com/modelica/ModelicaStandardLibrary/blob/master/LICENSE . 다운로드는 GitHub release/tag 또는 clone. 전체 바이트·구성요소 수는 not found. Modelica 실행 환경 별도 필요.

Modelica.Fluid.Valves.ValveCompressible 문서 https://build.openmodelica.org/Documentation/Modelica.Fluid.Valves.ValveCompressible.html ; https://doc.modelica.org/om/Modelica.Fluid.Valves.ValveCompressible.html . IEC 534/ISA S.75 방식의 압축성 밸브(상변화 없는 기체/증기), choking과 압력비를 고려하고 Fxt_full 등의 파라미터를 사용한다.

[제안] 공통 엔진에 가스 공급관, 용량, 제어밸브와 유량 누적 상태를 결합하기 좋은 코드다. 실제 레이저 노즐은 밸브와 다른 형상/방출특성이 있으므로 동일 컴포넌트의 기본값을 노즐 coefficient로 사용하지 않는다. 실제 p0,T0,노즐 형상/유량계로 calibration 한다. 물리 이력 저장/복원과 FMU 연결 시 재시작의 동일성, 이벤트 전후 질량보존을 별도 확인한다. 코드 사용 검증과 노즐 실험 검증은 분리한다.

### S02. laserbeamFoam — 오프라인 고충실도 모델 후보

Flint et al. (2023), SoftwareX 21, 101299, https://doi.org/10.1016/j.softx.2022.101299 ; Flint, Ćosić, Parivendhan, Rodriguez, Bunaziv, O'Toole, Cardiff (2025), SoftwareX 32, 102419, https://doi.org/10.1016/j.softx.2025.102419 . 코드 https://github.com/laserbeamfoam/LaserbeamFoam ; https://github.com/laserbeamfoam/LaserbeamFoam/releases ; https://laserbeamfoam.com/solvers/laserbeamFoam/laserbeamFoam.html . GPLv3. V3.0 공개 release, OpenFOAM 호환 버전과 branch에 유의. 코드 바이트·실행시간·메모리 요구량은 not found. 논문 v1 Data availability는 해당 연구에 사용한 데이터 없음이라고 명시한다.

획득: git clone, 호환 OpenFOAM에서 ./Allwmake -j, tutorials/의 Allrun. [확립] VOF, ray tracing/Fresnel 반사, 열·유동·잠열·표면장력 모델. 기존 solver는 비압축성 기체/금속, 증발 체적 팽창 대신 recoil pressure 근사; V3.0은 compressibleLaserbeamFoam을 추가한다. 출처 위 README와 SoftwareX 논문.

[제안] 직접 공장 틱마다 구동하기보다는 독립적인 광학/용융 모델의 오프라인 고충실도 비교에 사용. 실제 절단폭·노즐 가스·드로스가 함께 검증된 sheet cutting tutorial 또는 독립 정답 데이터는 not found. 레이저 용접·적층·드릴링 사례가 있다는 사실이 판재 관통을 검증하지 않는다. GPL과 상용 엔진 배포의 관계는 별도 검토; 외부 프로세스로 호출하더라도 무조건 라이선스 의무가 없어지는 것은 아니다.

### B01. NIST AM-Bench — 직접 절단 대회가 아닌 인접 물리 챌린지

NIST, AM-Bench 2018/2022, https://www.nist.gov/ambench ; https://www.nist.gov/ambench/benchmark-test-data ; https://www.nist.gov/ambench/amb2018-02-description . 공식 challenge 문제와 계측 자료가 존재하지만 적층제조 및 bare metal scan이다. 관통 절단 대회라고 분류하면 안 된다.

[확립] AMB2018-02의 IN625 bare plate 세 조건 A 150 W/400 mm/s, B 195 W/800 mm/s, C 195 W/1200 mm/s, 일부 B 예시가 calibration용. AMMT 출력 교정 오류가 뒤늦게 확인되어 실제 출력 A 137.9 W, B/C 179.2 W로 정정됨. CBM은 명령값이 맞다고 NIST가 명시. 일부 데이터 링크 비활성 안내도 있다. 출처 위 NIST Benchmark Test Data. 관련 Lane, Heigel, Ricker, Zhirnov, Khromschenko, Weaver, Phan, Stoudt, Mekhontsev, Levine (2020), Integrating Materials and Manufacturing Innovation, https://www.nist.gov/ambench/referencing-am-bench-data .

2022-03 bare IN718 단일 track의 다종 beam diameter/power/speed, 동적 coupling 데이터(NIST 2025 공개) https://data.nist.gov/od/id/mds2-3842 ; https://catalog.data.gov/dataset/dynamic-laser-coupling-of-scanned-single-tracks-on-bare-in718-with-varying-beam-diameter-s . NIST license https://www.nist.gov/open/license . 다운로드 매니페스트/README, 시계열 ZIP, 조건 CSV:
- https://data.nist.gov/od/ds/mds2-3842/3842_README.txt
- https://data.nist.gov/od/ds/mds2-3842/dynamic_laser_coupling_data.zip
- https://data.nist.gov/od/ds/mds2-3842/summary_of_data_files.csv

크기·시편 수 not found, 원시 파일 미열람. 정부 데이터 카탈로그는 100 kHz 측정, 교정 integrating hemisphere로 반사량 관측, 시간 단위 ms와 coupling의 두 열을 명시한다.

$$
C_L(t)=1-P_{\rm reflected}(t)/P_{\rm applied}(t).
$$

C_L 무차원, 분모 P_applied[W]>0. [확립] NIST는 이 값을 실제 금속에 흡수된 비율과 동일시하지 않는다(플룸 등의 흡수도 포함할 수 있음). 현 단계 불확도 예산을 제공하지 않는다고 명시. 출처 위 카탈로그. 직접 판재 흡수율 교정에 쓰지 않고 광학 서브모델의 정의와 오류관리 예제로 쓴다. 이 자료의 존재는 레이저 절단용 benchmark 통과 증거가 아니다.

[제안] 우리도 NIST 사례처럼 commanded_power와 measured_power를 별개 필드로 하고 calibration revision 변경 전후 입력 해시를 저장한다. 직접적인 공개 판재 kerf·dross·gas 통합 챌린지/공개 leaderboard 또는 공통 대회 채점 인스턴스는 이번 조사에서 not found.

## 5. (a,b,c) 데이터를 연결할 최소 모델과 계측 계약

기존 M116의 에너지-폭-유량 분리를 유지하되 이번 보고서는 입력과 정답 데이터를 명확하게 연결하는 형식으로 제시한다. 표준 참조는 앞 보고서에서 확인한 ISO 11146-1:2021(빔 폭/전파, https://www.iso.org/standard/77769.html), ISO 11554:2025(광출력, https://www.iso.org/standard/85866.html), ISO 14511:2019(기체 열식 질량유량계, https://www.iso.org/standard/76490.html), ISO 9013:2017(열절단 기하, https://www.iso.org/standard/60321.html). 세부 유료 표준 조항은 not found. 표준 인용을 실험 적합성 인증으로 간주하지 않는다.

| 경계 및 관측 | 입력 기록/실측 규약 [제안] | 공개 대조 자료 |
|---|---|---|
| 공작물: 가공 전/후 | h [m], 경로별 교정 마이크로미터 두께·초기온도·재질 lot; 관통 여부, 상하폭 및 단면 형상 | https://doi.org/10.17632/8xrb8rr7kc.1 ; https://doi.org/10.1007/s13369-024-09083-6 |
| 광학계: 공작물 입사면 | P [W], 실측/설정 분리, spot/waist [m], 위치 z_f [m], 빔 정의·파장; 프로파일러 caustic과 교정 광출력계 | https://doi.org/10.18419/DARUS-1824 ; https://www.iso.org/standard/77769.html ; https://www.iso.org/standard/85866.html |
| 이동: 실제 축 위치 | x(t) [m]의 시간차로 v [m/s], 정지와 가속 기록; 설정속도만 있는 데이터는 nominal 표시 | https://doi.org/10.1007/s13369-024-09083-6 ; https://doi.org/10.48804/XFC8PQ |
| 가스: 장비 유입/노즐 공급 | gas_id, p0/pb [Pa abs], T0 [K], ṁ [kg/s], 기준 체적 유량이면 기준 T,p 명시, 노즐 ID/직경/간격 | https://doi.org/10.3390/met9121257 ; https://www.iso.org/standard/76490.html |
| 장비 전기 유틸리티 | 소스·칠러·셀 전력 [W], 작업품·프로그램 ID·상태 전환 | https://doi.org/10.17028/rd.lboro.23545758 |
| 드로스 | 높이 [µm] 또는 면적 [mm²] 또는 직경 [µm], 계측기/분모/검사 위치 명시 | https://doi.org/10.1007/s13369-024-09083-6 ; https://doi.org/10.48804/XFC8PQ ; https://doi.org/10.1007/s00170-026-18426-6 |

[확립/제안] 일정 방향 정상 용융 구간 v>0에서 광학 에너지 및 단위 길이 열 요구량:

$$
e_{\rm inc}=P/v,\qquad e_{\rm abs}=\eta_A P/v,\qquad
H_v=\rho\left[\int_{T_i}^{T_m}c_p(T)dT+L_f\right],
$$
$$
e_{\rm net}=(\eta_A P+P_{\rm ox}-P_{\rm loss})/v,\qquad
S_E=e_{\rm net}/(H_vF_{\rm req}).
$$

e [J/m], η_A 무차원 흡수율(분모 입사 P), P_ox 및 P_loss [W], ρ [kg/m³], c_p [J/(kg K)], L_f [J/kg], T [K], H_v [J/m³], F_req [m²]는 폭 서브모델에서 독립적으로 정한 요구 관통 단면, S_E 무차원. 기존 Lind 수지 및 축약의 근거 https://doi.org/10.1007/s00170-023-11215-5 ; 산소 절단은 반응열 별도 https://doi.org/10.1070/QE2015v045n09ABEH015739 . 폭을 에너지에 맞춰 무조건 줄이면 실패 게이트가 사라진다. S_E<1이면 정한 목표단면 에너지 부족, S_E≥1은 충분조건이 아니다. D05 실패점을 retained_failure로 독립 검증하고 가스 배출 조건도 별개 확인.

[제안] 두께별 폭 응답 w_top=f_top(h,d_f,z_f,P,v,p_g,...), w_bottom=f_bottom(...). D01의 단면으로 두 폭 근사와 실제 F 차이를 검증한다. D05에서는 국소적으로 선형/보간과 단위 길이 에너지 단독 baseline을 비교할 수 있으나 F, η_A, P_loss 세 항의 개별 독립 추정은 같은 P/v와 폭 관측만으로 식별되지 않는다.

[제안] 가스 우선순위: 실측 로그→동일 노즐의 유량 맵→보정된 압축성 노즐식. 이상 기체의 choked 영역에서

$$
\dot m=C_d A_t p_0\sqrt{\frac{\gamma}{R_sT_0}}
 \left(\frac{2}{\gamma+1}\right)^{\frac{\gamma+1}{2(\gamma-1)}},\quad
\frac{p_b}{p_0}\le\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma}{\gamma-1}}.
$$

ṁ [kg/s], Cd 유효 방출계수 [-], A_t [m²], p0/pb [Pa abs], Rs [J/(kg K)], T0 [K], γ 열용량비. 이상 등엔트로피 오리피스 근사; 근거 NASA https://www.grc.nasa.gov/WWW/k-12/airplane/mchkdrv.html . 다른 영역은 압력비에 따른 subcritical 식이나 공급망 모델을 사용. 압력만으로 가스 소비를 측정했다고 기록하지 않는다. 독립 Cd 범위 not found; 기존 Orazi의 노즐별 유량표만 국소 대조 가능. 전체 이벤트 경계를 포함하여

$$
M_g=\sum_k\dot m_k\Delta t_k,\quad E_{\rm inc}=\sum_k P_k\Delta t_k,\quad
L=\sum_k v_k\Delta t_k.
$$

단위 kg, J, m. 구간 분할 시 각 적분이 유지되어야 한다. 부품당 kg/개는 M_g/N_good, 관통 길이당 kg/m은 M_g/L_ok. N_good=0 또는 L_ok=0이면 효율은 null이나 소비 M_g는 그대로 남긴다. 선행가스, pierce, 실제 절단, 후행, idle leak 및 실패를 각각 기록. v=0에서 P/v를 평가하지 않는다. Modelica 압축성 밸브 문서와 실제 노즐 시험 https://build.openmodelica.org/Documentation/Modelica.Fluid.Valves.ValveCompressible.html ; https://doi.org/10.3390/met9121257 .

### 5.1 계수·운전창의 실제 확보 상태

| 계수/수치 | 확보한 조건 | 적용창/판정 |
|---|---|---|
| 독립 광흡수율 η_A, 열손실 계수 | NIST coupling 정의와 계측 파일 존재, bare IN718, 100 kHz. 절단 공정 η_A 독립 범위 not found | coupling→절단 흡수율 자동 대입 금지. https://data.nist.gov/od/id/mds2-3842 |
| 폭 보정 계수 또는 단면 다항식 | D01의 16 MAT 및 대응 TXT, 스테인리스 2/3/5/10 mm, CO2/Fibre | 다항식의 수치계수 및 fitting 이전 독립 불확도 not found. 실험 속도/가스 조건 확인 후만 사용. https://doi.org/10.17632/53rsm97hjb.1 |
| Ti4mm 경험 폭, D의 값 및 ±표기 | D05 Table 7/9; 예 0.774±0.016 mm 상폭, 0.408±0.039 mm 하폭, 높이 1.183 mm | P 2–3 kW, 1000–2000 mm/min, 6–10 bar L9만. 통합 Cd/흡수율 아님. https://doi.org/10.1007/s13369-024-09083-6 |
| 용융막 두께/이동 속도 참고 | Pocorni, Petring, Powell, Deichsel, Kaplan (2015), Physics Procedia 78, 99–109, 10 mm AISI304, 6 kW fibre, N2. hump 약 0.4 m/s, liquid 약 1.1 m/s, bottom melt depth 약 0.17 mm | 직접/해석 혼합의 해당 조건 값. 보편 계수 또는 실제 분리 질량률 아님. https://doi.org/10.1016/j.phpro.2015.11.022 |
| 가스 Cd, kerf 전달률 및 동적 밸브 시간상수 | 신규 독립 공개 범위 not found | 노즐별 유량과 밸브 on/off 계측 필요. https://doi.org/10.3390/met9121257 ; https://build.openmodelica.org/Documentation/Modelica.Fluid.Valves.ValveCompressible.html |
| 드로스 응답 | 100 µm foil의 모드별 생성시간 및 직경, D05 4 mm Ti의 단일 높이 | 서로 다른 단위와 물리 영역. 한 함수로 합치지 않음. https://doi.org/10.1007/s00170-026-18426-6 ; https://doi.org/10.1007/s13369-024-09083-6 |

[조건부/논쟁] D05에서는 같은 재질이라도 속도·출력·압력이 함께 달라져 독립 효과 분리가 어렵다. D02의 속도 품질 영역과 박막 D06의 용융막/표면장력 사례는 단순 P/v 관계의 외삽을 경계하게 한다. 별도의 독립 연구기관이 같은 장비·조건을 반복한 coefficient replication package는 not found.

## 6. (e) held-out 재현 설계와 실제 숫자 예

### 6.1 B-TI4-RETRO — 보류 계산의 진짜 목적: 단순 모델의 실패 탐지

D05의 이미 공개된 시편을 대상으로 계산 예를 만든다. **사후 공개 보류(retrospective holdout)** 이며 결과를 먼저 본 조사자가 수행하므로 진정한 blind가 아니다. 허용치도 사전 승인되지 않았으므로 공식 pass/fail을 하지 않는다. 출처: https://doi.org/10.1007/s13369-024-09083-6 .

기준은 에너지 단독 baseline. 수식 e_inc [J/mm]=60 P[W]/v[mm/min]. 학습 7번(3000 W,1000 mm/min,10 bar,e=180), 9번(3000 W,2000 mm/min,8 bar,e=90), 보류 5번(2500 W,1500 mm/min,10 bar,e=100). 동일 Ti6Al4V 4 mm/N2/장비, 그러나 압력 차이와 P 차이를 고의로 무시한 비교 기준이다. 두 점 보간이 강한 물리적 검증 모델이라는 주장은 하지 않는다.

예측식:

$$
\hat y(e)=y_9+(y_7-y_9)(e-90)/90.
$$

y는 상폭, 하폭 또는 드로스 높이 [mm]. 실제 5번 값은 회귀 입력에서 제외했다.

| 보류 출력 | baseline 예측 [mm] | 공개 실측 [mm] | 예측−실측 [µm] |
|---|---:|---:|---:|
| 상폭 | 1.080111 | 0.774±0.016 | +306.111 |
| 하폭 | 0.617667 | 0.408±0.039 | +209.667 |
| 드로스 높이 | 0.300667 | 1.183 | −882.333 |

숫자 출처 D05 §3.2,3.4/Fig.14,18, 계산은 본 보고서. 공개 ±값의 통계 정의 및 전체 계측 불확도 not found. 드로스 높이 1점으로 측정한 값이 평균 높이의 공간분포를 대표하지는 않는다. 이 비교는 2점에서의 line energy 보간에 큰 잔차가 있을 수 있음을 수치로 보여 주며, 가스/초점/형상 변수를 넣은 모델이 반드시 해결한다는 증명은 아니다.

관통 단독 smoke test: 2번(2 kW,1500 mm/min,8 bar, e=80) 성공과 6번(2.5 kW,2000 mm/min,6 bar,e=75) 실패로 임시 threshold e*=77.5 J/mm를 정하면 보류 3번(2 kW,2000 mm/min,10 bar,e=60)을 실패로 예측하고 9번(90 J/mm)을 성공으로 예측한다. 이것은 두 점 사이 산술중간값이지 실험에서 독립적으로 측정한 흡수/관통 한계가 아니다. 9번은 폭 baseline에서 학습에 사용했으므로 관통 예에만 별도 보류로 취급하고 전체 모델 blind 수로 합산하지 않는다. 임계값을 동일 소재·장비 외로 전이하지 않는다.

### 6.2 B-XRAY — 입력 이력과 시간 격자 확인

D03의 조건표를 기반으로 가상 정상 구간을 설정한다. 데이터에 실제로 1 s 절단 기록이 있다는 주장이 아니다. t=0부터 1 s(검증 하네스 설계값), P=1000 W, v=1.75 m/min, h=2 mm, d_f=150 µm, z_f 원보고 +2 mm, p=2 bar(압력 종류 불명), 노즐 3 mm, 간격 1 mm. e_inc=34.285714 J/mm, 이동 길이 29.166667 mm, 입사에너지 1000 J. 입력 이력의 시작/종료 상태, laser/gas actual logs가 없는 구간은 nominal/reconstructed 표시. 출처 https://doi.org/10.18419/DARUS-1824 . 가스 질량은 not found이며 p만으로 실측 비교하지 않는다.

영상에서 x_f(z,t), δ(z,t)를 물리 좌표로 추출할 수 있으면 프레임 시간 1 ms와 엔진 물리시간으로 정렬. 같은 길이에서 폭/전면 위치 MAE [µm]와 시간 지연 [ms]를 평가. 교정과 segmentation의 반복성을 측정하기 전 tolerance/정식 결과는 not found. 영상 미다운로드 상태이므로 실제 예측·오차 not evaluated.

### 6.3 B-BLIND-NEW — 실제 미공개 검증 사전등록

[제안] 아래는 공정 시험 계약 예시이지 장비 운전 처방이 아니다. 실제 레이저 운전 설정은 장비 담당 시험기관이 승인한다. D05와 동일 nominal 조건의 보정된 장비를 확보한 경우 새 lot, 새 시편, 새 실행을 사용한다. 공개 D05는 설계 참고용으로만 사용하며 새 데이터 라벨을 예측자에게 숨긴다.

| 구간 | 고정할 입력 history / 사건 | 관측 및 채점 |
|---|---|---|
| 준비 | 재질 lot/h(x), 초기 T, caustic·실측 광출력 교정, p 절대/게이지 규약, gas purity/nozzle ID | 입력 누락은 blocked |
| 선행/피어싱 | 실측 t, P(t), gas valve, mass flow(t), x(t) | E_el/M_g에 포함; 정상 폭 모델은 미지원 |
| 정상 절단 | 일정 nominal P=2.5 kW, v=1500 mm/min, 질소 보고압 10 bar, h=4 mm(조건 참고 D05); 직선 평가길이 50 mm는 설계값, 정상시간 2 s 계산값; 실제 입력 로그 동결 | top/bottom kerf [µm], D_height [µm], 실제 연속 관통(yes/no), M_g [kg] |
| 별도 속도 블록 | 동일 lot 안의 1000/1500/2000 mm/min 후보, 장비 담당자가 승인한 조합; whole run 단위 무작위 할당 | 고속 실패를 포함하여 gate confusion matrix; 미지원 범위는 unknown |
| 후행/검사 | 가스 유량 종료까지 기록, 제품 검사·스크랩 상태 | 완전 이벤트 에너지/가스, 실측 불량 및 재작업 경로 |

위 숫자 출처/설계 참고 https://doi.org/10.1007/s13369-024-09083-6 ; 시간 이력의 길이 및 구간은 제안. 실제 가스 p0/T0와 spot의 측정값·측정불확도는 확보 전 not found. 이 프로토콜은 실험 미수행 상태.

### 6.4 오차·허용치·분모의 사전 동결

[제안] 시편별 e_i=ŷ_i−y_i, bias=Σe_i/n, MAE=Σ|e_i|/n, RMSE=sqrt(Σe_i²/n). n은 독립 검증 시편 수. 폭·드로스는 µm, 가스는 kg/job 또는 g/s, 광전력과 전기전력을 구분. 전체 width 평가의 분모는 정상 관통·측정가능 시편 수를 명시하고, 실패/unknown 수를 전체 지정 시편 분모로 함께 보고. 상대 오차는 y_i>0일 때만 계산. D=0에서는 절대오차 사용. 관통 false_pass = 실제 미관통인데 성공 예측한 수 / 실제 미관통 시편 수; 분모 0이면 null. coverage = 유효 예측을 반환한 수 / 전체 사전 지정 시편 수.

제품 도면이 허용하는 폭 편차 B_w, 드로스 높이 오차 예산 B_D, 가스 원가 오차 예산 B_cost 및 단가 c_g를 현장 책임자가 결과 열람 전에 확정한다. 모델에 할당할 오차 비중 f_w,f_D를 결정하고 T_w=f_w B_w, T_D=f_D B_D, T_g=B_cost/c_g(c_g>0)를 잠근다. 이 비중은 표준값이 아니다. 실제 제품 허용치 not found. 불확도 결합은 표준불확도 u_meas, u_pred가 독립일 때 u_e=sqrt(u_meas²+u_pred²), 확장계수 k로 U_e=k u_e. 보수적 판정 예는 |e|+U_e≤T이면 pass, |e|−U_e>T이면 fail, 나머지 indeterminate. 출처 원리: JCGM GUM https://doi.org/10.59161/JCGM100-2008E ; JCGM 적합성평가 https://doi.org/10.59161/JCGM106-2012 . 이 규칙은 본 프로젝트 선택이다. 정식 사전 계약과 독립 검증이 없으면 not evaluated. 측정 해상도나 문헌의 ±값으로 확장불확도를 임의 생성하지 않는다.

## 7. 라이브러리 도입 계약과 재현성 감사

[제안] 각 자산에 다음 필드를 기록한다. 데이터셋 식별자/DOI/버전/획득일/파일명/원본 hash/라이선스 및 상용·파생권 검토/측정 타입/원문 table 또는 figure/시편 그룹/입력 nominal·actual 구분/관측 단위/표본 분모/계측 uncertainty/변환 스크립트 버전/검증 목적/calibration-test 그룹/결과 상태. 행별로 evidence_status=direct_measured, reported_setting, computed_from_measurement, simulated, inferred, unavailable를 구분한다.

절단 공작물 상태 및 원장 처리:
1. width_top/width_bottom/F, dross_height/dross_area/dross_diameter를 각각 정의하고 지원되지 않는 지표는 null.
2. 보존식 검증은 합성 입력으로 단위·부호·이벤트 분할·저장복원 테스트(계수 실측 검증과 별도).
3. Pocorni 기하의 동일 실험에서 파생된 TXT와 MAT는 parser 일치성 테스트로만 사용. 실험별 split.
4. Alsaadawy D05의 9행 상태 모두 확보하고 실패/비정상 테이퍼를 보존. 동일 시편의 여러 SEM 위치는 train/test로 분리하지 않는다.
5. X-ray/카메라 데이터는 시퀀스 및 specimen 단위 보류. NC-ND 자료는 공개 변환 데이터/제품 내장 전 별도 권리 검토.
6. 가스는 실제 유량·기준조건이 있는 데이터를 먼저 채택. 압력으로 산출한 사용량을 실측 정답으로 재사용하지 않는다. 원료와 스크랩 및 미관통품에 사용한 유틸리티도 원장에 남긴다.

[한계 및 결정] 이번 조사에서 raw zip을 다운로드하여 해시와 행수 검증, 영상 segmentation, CFD/Modelica 빌드/실행, 독립 실험은 하지 않았다. RDR, DaRUS 일부 랜딩 및 Springer의 표별 접근·PDF 캡처에 오류가 있었다. 원시 데이터셋 크기와 라이선스가 검색 메타데이터에 명시되지 않은 경우 not found. 4 mm Ti 데이터 일부 수치와 원문 불일치 후보는 숨기지 않았다. 통합 가스/폭/드로스 데이터와 실제 현장 허용오차는 미확보. 기본 범위를 정상 용융 절단에 두고, 박막·산소·튜브·적층제조를 별도 범위로 선택한 것은 연구 설계 결정이다. 상용 내장 우선순위는 CC BY 좌표 및 BSD MSL; GPL과 NC-ND는 별도 검토. 공개 파일의 존재를 실제 재현 완료로 세지 않는다.

## 8. 이 시각이 우리 사례에 바꾸는 것 → 출처

| 권고/변경 | 직접 근거 URL |
|---|---|
| R-D01: 단면 기하 검증 자산으로 CC BY TXT/MAT 우선 취득, 같은 실험 파생본을 독립 검증으로 세지 않음 | https://doi.org/10.17632/8xrb8rr7kc.1 ; https://doi.org/10.17632/53rsm97hjb.1 ; https://doi.org/10.1016/j.optlastec.2018.01.055 |
| R-D02: 4 mm Ti 성공 7/9와 실패 2/9를 함께 보존, 상·하 폭 및 드로스 단독 baseline 별도 채점 | https://doi.org/10.1007/s13369-024-09083-6 |
| R-D03: 실제 광학 및 속도·시간 좌표를 교정하고 X-ray 시퀀스를 통째로 평가 | https://doi.org/10.18419/DARUS-1824 ; https://doi.org/10.1088/1757-899X/1135/1/012009 |
| R-D04: 드로스 높이·면적·직경 별도, 영상 조건별 저속/고속 위험을 보존, 권리 제한 확인 | https://doi.org/10.48804/XFC8PQ ; https://doi.org/10.48804/KLCB4W ; https://doi.org/10.1007/s00170-026-18426-6 ; https://creativecommons.org/licenses/by-nc-nd/4.0/ |
| R-D05: 화염/질소 프로파일과 동적 빔 형상 자료 구분 | https://doi.org/10.17632/2tknbm2b4s.1 ; https://doi.org/10.1016/j.cirp.2021.04.015 ; https://doi.org/10.1016/j.optlaseng.2022.107333 |
| R-D06: 장비 전기 에너지와 광출력 별도, 실제 가스 공급계량 추가 및 결측 0 치환 금지 | https://doi.org/10.1007/s40684-023-00563-y ; https://doi.org/10.17028/rd.lboro.23545758 ; https://doi.org/10.1016/j.procir.2024.10.299 ; https://doi.org/10.3390/met9121257 |
| R-D07: 공급망은 MSL 활용 후보, nozzle Cd는 독립 보정; CFD는 offline 비교에만 | https://github.com/modelica/ModelicaStandardLibrary ; https://build.openmodelica.org/Documentation/Modelica.Fluid.Valves.ValveCompressible.html ; https://github.com/laserbeamfoam/LaserbeamFoam ; https://doi.org/10.1016/j.softx.2025.102419 |
| R-D08: NIST의 교정 오류 사례처럼 command/actual 분리, coupling/absorption 구분, 적층제조 벤치마크를 절단 통과로 세지 않음 | https://www.nist.gov/ambench/benchmark-test-data ; https://data.nist.gov/od/id/mds2-3842 ; https://catalog.data.gov/dataset/dynamic-laser-coupling-of-scanned-single-tracks-on-bare-in718-with-varying-beam-diameter-s |
| R-D09: 사후 보류와 신규 블라인드 구분, 측정/예측 불확도와 허용오차 선동결 | https://doi.org/10.1007/s13369-024-09083-6 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
| R-D10: 원문 수치 상충과 범위 밖 자료는 자동 import 차단; 데이터 공개, 코드 라이선스, 실험 검증을 독립 상태로 관리 | https://doi.org/10.1038/s41598-025-24932-6 ; https://doi.org/10.3390/app10144956 ; https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 ; https://doi.org/10.48804/XFC8PQ |
