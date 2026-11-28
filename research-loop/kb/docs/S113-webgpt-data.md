---
id: S113-webgpt-data
question_id: S113
domain: semiconductor-processes
source: webgpt-data
title: 웨이퍼 절단 조건과 가장자리 깨짐
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_DICING 행의 공정 모델·실측 연결 한계
---
# S113 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S113 — 웨이퍼 블레이드 다이싱 가장자리 치핑: 재사용 가능한 검증 자산 조사

조사 기준일: 2026-11-29 (KST). 기존 일반 조사 [webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S113/webgpt.md), 확인 당시 blob 81dd00a2c61a5aa5036af8aa43f2a5c5e1a24a4f를 먼저 읽었다. 기존 보고서의 파괴역학, 미변형 절삭두께, 일반 공정 논문을 재요약하지 않고, 독립적으로 검증 가능한 자료의 획득·권리·규모·결측·재현 절차를 조사하였다. Deep Research는 사용하지 않았다.

## 1. 결론 및 범위

**공개된 Si 다이싱의 개별 치핑 폭 목록, 실제 절삭 이력, 테이프 물성, 현미경 교정 불확도, 웨이퍼 단위 독립 holdout을 모두 포함한 데이터셋은 이번 조사에서 not found다.** 공개 자료라고 해서 원시 데이터나 재배포 권리가 자동으로 확보되는 것은 아니다.

새로 찾은 가장 직접적인 공정 실측 자료는 Amri 등의 양면 테이프 실험(90 die의 2,160 구획별 측정)이다. 가장 유용한 기계판독용 공개 원자료 후보는 Rennpferdt 등의 절삭 표면 프로필로미터 6개 파일이다. 전자는 Si 치핑 **면적**의 지지 방식 비교이며 개별 raw 파일이 없고, 후자는 실제 다운로드가 가능한 높이장 데이터이지만 **용융 실리카**이다. Chang 등의 센서 연구는 코드 링크와 신호 분류 결과를 제시하나 개별 치핑 폭에 대한 물리 ground truth는 아니다. 각각의 근거와 한계는 2–5절의 출처에서 확인한다.

따라서 우리 모델을 한 번에 하나의 공개 데이터로 검증하려 하지 말고 다음 층을 구분한다.

- 수학·소프트웨어 검증: 분석해, 단위변환, 이산시간 누적 길이, 복원 후 재현성.
- 계측 검증: 실제 원시 높이장, 좌표/축척, mask, 경계와 폭 및 면적 계산.
- 물리 검증: 실제 Si 치핑의 면별 최대 폭, 면적, 개별 결손 개수·분포를 동일한 관측 프로토콜에서 비교.
- AMS 신호 검증: 장비 신호와 독립 품질 정답의 대응 및 장비·lot별 전이.
- 생산 사용 판정: 제품 허용오차 및 독립적인 웨이퍼 단위 전향 holdout.

가정: 기계식 diamond blade dicing, front/back 분리, 테이프 지지 단결정 Si를 목표로 한다. 레이저 분리, DBG(dicing before grinding), plasma, 유리 절삭, 일반 wafer defect는 전이 근거 또는 검사 도구 검증에만 사용한다. 공정 경계는 장착된 wafer의 절삭 전 상태부터 절삭·세정 후 명시된 시점의 계측 상태까지로 하되 UV 처리/박리/후면연삭에 의한 변화는 구분한다. 이 구분은 설계 제안이다.

## 2. 증거 지도 — 획득·라이선스·크기·검증 가능성

아래 등급은 우리 연구 라이브러리의 제안: A = 대상 공정의 독립 raw measurement 및 조건 기록, B = 대상 논문 표·그림 및 집계, C = 다른 재료·공정·관측량의 제한적 전이, D = 소프트웨어·측정·합성 benchmark. 논문 공개, 데이터 공개, 오픈소스 코드, 재배포 권리를 각각 기록한다.

| ID | 자료·URL | 공개 규모·획득 방법 | 권리 및 확인 한계 | 검증 용도 |
|---|---|---|---|---|
| DA01 | Amri et al. 2024, https://oiccpress.com/mjee/article/view/5048 | 3 장착 조건, 총 90 die, 2,160 구획 계측. PDF https://oiccpress.com/mjee/article/download/5048/2061/3081 | 논문 CC BY 4.0. 개별 측정 CSV/원영상 not found | B: Si front/back 치핑 면적과 테이프 방식 |
| DA02 | Mohd Noh et al. 2024, https://journal.uthm.edu.my/index.php/ijie/article/view/14249 | 3 wafer, 300 µm. 출판사 논문 | CC BY-NC-SA 4.0, 데이터 다운로드 미제공 표시. DA01과 독립성 미확인 | B: 유사 장착 비교 |
| DA03 | Mohd Noh et al. 2024, https://doi.org/10.1109/TSM.2024.3435338 | 기관 저장소 6 MB 전문, https://eprints.utem.edu.my/id/eprint/28378/ | 등록 이용자 제한, CC BY-NC-ND 표시. 진동 원시 이력 not found | B: 진동·장착 관계 후보 |
| DA04 | Mohd Noh 2025 학위논문, https://eprints.utem.edu.my/id/eprint/29566/ | 공개 24쪽 약 1 MB, 전문 약 9 MB | 전문 등록 사용자 제한, 데이터 허가 not found | B: 연구군의 요약 및 자료 요청 경로 |
| DA05 | Rennpferdt et al. 2026, https://doi.org/10.15480/882.15763 | 6 높이장, data_raw.zip 24.28 MB, https://tore.tuhh.de/entities/product/21dd92af-fd07-45c9-b51d-159ccf2d8638 | Public Domain Mark 1.0. 원자료 다운로드 항목 확인, 실행은 하지 않음 | C: 유리 절삭면 계측 파서 및 거칠기 |
| DA06 | Chang et al. 2022, https://doi.org/10.3390/math10244631 | 112 wafer, 223,990 신호. Sample Program.zip 링크 | 논문 CC BY 4.0. ZIP 내용·별도 라이선스·크기 not found | B/C: 신호-치핑 coverage 분류 |
| DA07 | Chang et al. 2024, https://doi.org/10.3390/electronics13101802 | 112 wafer, 231,990 신호, 2 장비, 프로그램 폴더 링크 | 논문 CC BY 4.0, 실제 코드·기업 로그 권리 not found | B/C: 장비 간 적응 평가 |
| DA08 | Kim et al. 2023, https://doi.org/10.1186/s40486-023-00183-w | 3 분리법×3 두께, 굽힘 조건당 15 시편 | 공개 논문, 개별 raw CSV·정확한 데이터 라이선스 not found | C: DBG 후 측벽·굽힘 강도 |
| DA09 | Friedrich et al. 2025 online/2026, https://doi.org/10.1007/s10845-024-02559-0 | 5 wafer 유형 영상 연구, 코드 https://github.com/TSchlosser13/Hexnet | 코드 MIT, 논문 데이터 미제공(Data availability not applicable) | D/C: 영상 증강·검사 |
| DA10 | Kofler et al. 2024 Carinthia v2, https://doi.org/10.5281/zenodo.10715190 | 4,591 SEM 이미지, 6 클래스, 136.4 MB | 공개 다운로드 https://zenodo.org/records/10715190 ; 상세 권리 값 접근 실패, not found | D/C: 일반 SEM 영상 파이프라인 |
| DA11 | Bergmann et al. 2019, https://www.mvtec.com/research-teaching/datasets/mvtec-ad | 5,354 영상, 15 범주, 평가 코드 | CC BY-NC-SA 4.0. 다운로드 안내 제공 | D: 산업 검사 baseline |
| DA12 | Heckler-Kram et al. 2026, https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 | 8 시나리오, 8,000장 초과, 비공개 정답 평가 서버 | CC BY-NC-SA 4.0. 패키지 실제 크기 not found | D: blind benchmark 운영 |

규모의 분모가 다르다. 신호 row, 검사 구획, die, wafer, 장비 수를 독립 관측 수로 합산하지 않는다. 서로 다른 DOI가 서로 독립 표본을 의미하지도 않는다. 특히 DA01–DA04는 유사 연구군으로 원자료 식별자 확인이 필요하다.

## 3. (a, d) 새로 확인한 직접 물리 자료: 테이프·장착 구조

### 3.1 DA01: 실제 치핑 면적 비교

Mohd Syahrin Amri, Ghazali Omar, Mohd Syafiq Mispan, Fuaida Harun, Zaleha Mustafa (2024), “Semiconductor Chipping Improvement via a Full Sandwich Wafer Mounting Technique”, Majlesi Journal of Electrical Engineering 18(1), 145–163. https://doi.org/10.30486/mjee.2024.2001373.1323 ; 원문 https://oiccpress.com/mjee/article/download/5048/2061/3081 .

§2.1–2.3, Tables 1–3에 따르면 회로 없는 8-inch Si를 300 µm로 연삭하고 DFD6362로 6×6 mm die를 single cut했다. 명령 회전수 40,000 rpm, 이송 30 mm/s. conventional backside tape, 부분 양면, 전체 양면 지지 구조를 비교한다. 동일 블레이드를 사용하였으나 실제 직경·폭·입도·마모와 냉각 유량·actual time series는 not found.

중대한 입력 정의 공백: Table 3에 cut depth 0.0065 mm가 표시된다. 300 µm 웨이퍼를 관통한다는 본문 설명 및 tape 두께 약 30% 침투 설명과 비교할 때 이를 절삭 전 Si 상면 기준 실제 penetration으로 해석하면 맞지 않는다. 장비의 blade height/reference 좌표를 먼저 확인해야 한다. 명령값을 조용히 고치거나 물리 깊이로 변환하지 않는다.

**Table 2에서 얻는 재사용 가능한 테이프 명세**

| 유형 | 총 두께 µm | 기재 두께 µm 및 재료 | 접착층 µm | UV 전/비UV mN/25 mm | UV 후 mN/25 mm |
|---|---:|---|---:|---:|---:|
| UV A | 85 | 80 polyolefin | 5 | 4900 | 80 |
| UV B | 85 | 80 polyolefin | 5 | 3100 | 30 |
| non-UV | 80 | 70 PVC | 10 | 940 | 해당 없음 |

출처: https://oiccpress.com/mjee/article/download/5048/2061/3081 (Table 2). 박리력 폭당 단위 P'=P/b [N/m]이며 1 mN/25 mm=0.04 N/m이다. UV A/B 전 196/124 N/m, 후 3.2/1.2 N/m, non-UV 37.6 N/m는 위 명세로부터의 산술 변환이다. 실제 압축강성·전단강성·박리시험 각도·속도·온도·표면 처리·불확도는 not found. 이 수치는 독립 측정된 치핑 민감도나 응력 [Pa]가 아니다.

### 3.2 관측량과 표본의 정확한 분모

원문 §2.6과 Fig.13–14, pp.152–153: 다이 한 면을 12 구획으로 분할하고 optical microscopy와 ImageJ로 치핑 면적을 평가한다. 3 그룹 각각 30 die, 앞·뒤 두 면으로 총 3×30×2×12=2,160 구획 계측이다. 일부 SEM 관찰과 3D profiler(Shodensha GR3400)를 사용한다. https://oiccpress.com/mjee/article/download/5048/2061/3081

우리 측정 프로토콜 제안:

$$
A_{d,f}=\sum_{r=1}^{12} A_{d,f,r},\qquad R_{d,f}=\frac{100 A_{d,f}}{36\ \mathrm{mm}^2}.
$$

d=die ID, f=top/bottom, r=중복 없는 구획, A[mm²]는 nominal die 영역에 침입한 실제 결손의 평면 면적, R[%]는 명목 6×6 mm die 면적에 대한 비율. R은 본 보고서가 제안한 지표이지 저자의 coverage class 정의라고 주장하지 않는다. 겹치는 영상은 합집합으로 계산한다. 장착 방식 m별 평균과 기준 대비 감소량:

$$
\bar A_{m,f}=n_m^{-1}\sum_d A_{d,f},\quad
B_{m,f}=1-\bar A_{m,f}/\bar A_{\mathrm{conv},f}.
$$

n_m=해당 그룹 검사 die 수, B=무차원; 기준 평균이 0이면 정의하지 않는다. 면적의 감소율을 개별 폭 감소율, 결손 개수 감소율, 불량 다이 감소율로 대체하지 않는다.

| 원문 위치 | 관측 내용 | 검증 자산으로 쓰는 범위 |
|---|---|---|
| Figs.13–14, pp.152–153 | 구획 촬영 및 ImageJ 면적 | 측정 어댑터 계약, 원본 2,160 이미지/mask not found |
| Table 6, Fig.18, pp.156–157 | 테이프 제거/UV 관련 관측 | 절삭 전후 지지 상태와 후처리 분리 |
| Fig.19, p.157 | 세 구조의 상·하면 치핑 면적 통계 비교, 95% 분석 | B급 집계 검증 후보; 원시 값과 정확한 error bar 정의 확인 필요 |
| Fig.21, p.158 | SEM 선택 영역, 다른 배율 | 균열·형태 확인, 전체 분포 아님 |
| Figs.23–24, pp.159–160 | 연삭흔과 표면 거칠기 | 표면 계측 검증, 치핑 폭과 다름 |
| Fig.26, p.160 전후 | 굽힘 강도 | 후속 강도 검증, 치핑-강도 독립 계수 아님 |

출처: https://oiccpress.com/mjee/article/download/5048/2061/3081 . PDF 텍스트 열람은 성공하였지만 screenshot 호출에서 cache miss가 발생했다. Fig.19 축의 수치와 raw table을 직접 읽었다고 주장하지 않으며 디지털화 값도 만들어내지 않았다. 현미경 검교정서·원시 다이 ID별 면적 및 폭·픽셀 축척 불확도·작업자 간 반복성: not found.

**알려진 한계/설계 위험:** 테이프 구조와 테이프 물성이 동시에 바뀔 수 있다. 하나의 wafer가 하나의 장착 방식과 대응하면 장착 효과와 wafer 편차가 혼재한다. 30 die나 720 구획을 30 또는 720 독립 wafer로 보지 않는다. 원 저자 역시 추가 상면 tape로 인한 blade loading 및 후속 wire bonding 오염 문제의 추가 검토를 언급한다. 동일 tape ID에서 구조만 바꾸는 신규 통제 시험이 필요하다. 출처 위 논문.

### 3.3 DA02–DA04 관련 연구군의 활용 및 중복 문제

- Mohd Syahrin Amri Mohd Noh, Ghazali Omar, Mohd Syafiq Mispan, Fuaida Harun (2024), International Journal of Integrated Engineering 16(9), 314–325. https://journal.uthm.edu.my/index.php/ijie/article/view/14249 . 3개 300 µm wafer와 6×6 mm die의 장착 구조 비교. 논문 CC BY-NC-SA 4.0, 출판사 데이터 다운로드 미제공 표시. 원문 재열람 cache miss. DA01과 wafer/lot의 독립성 및 개별 raw 수치 not found.
- Mohd Noh, Omar, Mispan, Harun, Md Nazri Othman, Nor Azazi Ngatiman, Masrullizam Mat Ibrahim (2024), IEEE Transactions on Semiconductor Manufacturing 37(4), 583–590. https://doi.org/10.1109/TSM.2024.3435338 . 기관 기록 https://eprints.utem.edu.my/id/eprint/28378/ . 광학/ImageJ 치핑과 NI 9234 및 SDT1-028K 진동 측정 사용. 6 MB 전문 등록 사용자 제한, CC BY-NC-ND 표시. raw vibration, sampling history, 전달함수, 교정 불확도, 진동-치핑 회귀계수 not found. 신호의 관측 가능성은 뒷받침하지만 진동으로 치핑을 계산하는 보편 법칙은 아니다.
- Mohd Noh (2025), Universiti Teknikal Malaysia Melaka 박사논문, https://eprints.utem.edu.my/id/eprint/29566/ . 공개 24쪽 요약 약 1 MB, 제한 전문 약 9 MB. 공개 요약에서 full sandwich의 상면 치핑 84% 감소, 굽힘 강도 40% 증가, 진동 진폭 26% 감소를 보고한다. 이 수치는 저자 보고의 특정 비교이며 집계 분모·신뢰구간·raw 반복값·테이프 물성 불확도 not found. 원저자에게 원시 파일을 요청할 식별자로 사용하며 독립 검증 3건으로 합산하지 않는다.

요청할 원자료 목록: 익명 wafer/lot ID, actual recipe log, blade serial/dressing, coolant history, tape lot 및 물성 시험, image/ROI/mask, wafer/die/face/section 위치, 검사 전후 시간, 불확도 및 split.

## 4. (a, d) 가장 명시적인 raw 파일 후보: 절삭 표면 프로필로미터

### 4.1 DA05 원자료

Lukas Rennpferdt, Sven Bohne, Hoc Khiem Trieu (2026), TORE v1, “Optical Profilometer Dataset for Diced Surfaces Obtained with Wafer Dicing Machine at Varying Feed Velocities”, https://doi.org/10.15480/882.15763 . 저장소 https://tore.tuhh.de/entities/product/21dd92af-fd07-45c9-b51d-159ccf2d8638 ; README https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/e34d27fc-2c67-44da-af49-1dbaa4284b5a/content . 관련 연구: 동일 저자, “Enhancing the Applicability of Femtosecond Laser Written Waveguides in Fused Silica”, MikroSystemTechnik Kongress 2025 (VDE), README 참조.

| 필드 | 원자료 명세 |
|---|---|
| 재료·두께·직경 | fused silica, 1 mm, 100 mm |
| 수집·발행 | 2025-08-10 수집, 2026-01-29 저장소 발행 |
| saw/blade | DISCO DAD3350 / R07-SDC600-BB101-75 |
| 명령 회전수·이송 | 30,000 rpm, 0.1–5 mm/s, 완전 관통 |
| 현미경 | Keyence VK-X3000, white-light interferometry, 10× objective |
| raw | data_raw/의 6개 2D 높이 map, .vk7 |
| 파일명 | Dicing_surfaceroughness_white_light_XXmms.vk7 (XX = feed 값) |
| 비교 분석 | VK-A3D MultiFileAnalyzer, multiple-line line roughness |
| 파일 크기 | ZIP 24.28 MB, README.txt 3.47 KB, README.pdf 200.26 KB; README의 비압축 raw 약 24.7 MB |
| 권리 | Public Domain Mark 1.0, https://creativecommons.org/publicdomain/mark/1.0/ |

위 수치는 DOI landing page 및 README §2–5의 명세이다. Public Domain Mark는 권리 상태의 표시이고 추가 제3자 권리를 보증하는 라이선스 계약이 아니다. 다운로드 항목을 확인했지만 ZIP 자체를 받아 실행하지 않았다. README PDF 텍스트 확인, screenshot cache miss. 실제 유량, 시간 이력, 각 map의 실제 axes/pixel spacing, calibration certificate, 반복수, individual Si edge-chip mask는 not found. 6 map을 6 독립 wafer라고 해석하지 않는다.

**검증할 수 있는 것:** 높이장 파서, 좌표 및 z 단위, 결측값 처리, profile extraction, reference 소프트웨어와 동일한 영역·필터의 거칠기, 해당 재료의 절삭면 비교. **검증하지 못하는 것:** Si의 상·하면 치핑 사건 분포, blade-induced fracture 계수, 테이프 효과, µm 단위 모델의 생산 정확도.

### 4.2 오픈소스 파서: Surfalize

Frederic Schell, Christoph Zwahr, Andrés F. Lasagni (2024), Nanomaterials 14(13), 1076, “Surfalize: A Python Library for Surface Topography and Roughness Analysis Designed for Periodic Surface Structures”, https://doi.org/10.3390/nano14131076 . 코드 https://github.com/fredericjs/surfalize , 문서 https://surfalize.readthedocs.io/ . GPL-3.0, pip install surfalize 또는 clone 후 pip install . ; .vk7 읽기를 지원하며 쓰기는 지원하지 않는다고 명시. 실제 DA05에서 reader가 성공하는지, wheel 설치 크기, 해당 .vk7 내부 단위 및 mask는 not found. 저자가 수치 정확도를 보증하지 않고 검증된 프로그램과 대조하도록 안내한다. 논문 실험 자료는 합리적 요청 시 제공 표시. GPL 코드의 배포 조건을 상용 TAKT와 별도 검토하고, 우선 독립 분석 환경에서 사용한다. 별도 실행 프로세스라고 자동으로 모든 권리 문제가 해결된다고 단정하지 않는다.

### 4.3 G1: 공개 데이터 기반 계측 소프트웨어 holdout

DA05 파일의 실제 목록을 확인한 후 가장 큰 feed 파일 하나를 holdout으로 지정하고 나머지 5개의 파일만 사용하여 파서·필터·ROI·단위를 고정한다. VK-A3D에서 같은 profile/mask/필터를 평가한 참조 결과를 독립 담당자가 봉인한다. 높이 z_i[µm], 등간격 유효 표본 수 n으로 단순 기준선 제거 후:

$$
R_a=\frac1n\sum_{i=1}^n |z_i-\bar z|,\qquad
R_q=\sqrt{\frac1n\sum_{i=1}^n(z_i-\bar z)^2}.
$$

단위는 µm, n은 지정된 한 profile 내 유효 점 수. 2D 등면적 격자에서는 별도 Sa/Sq 정의. 형상 제거·공간 필터·profile 길이·결측 규칙을 일치시키기 전 원저자 multiple-line Ra와 같다고 가정하지 않는다. 근거: https://doi.org/10.3390/nano14131076 ; https://doi.org/10.15480/882.15763 .

예측 관측량 = 동일 profile의 Ra, Rq, valid mask. 오차 µm 및 mask mismatch. 판정 허용오차는 기준기의 수치 반올림/파서 정밀도 및 필터 계약으로 사전 정한다. 참조 수치, 정량 허용오차, 실행 결과 not found. 이 G1은 **물리 모형** holdout이 아니라 실제 측정 데이터 처리기의 holdout이다.

## 5. 재현 프로그램, 센서 데이터, 인접 공정 및 일반 검사 benchmark

### 5.1 DA06–DA07: 장비 신호 분류 재현 후보

Bao Rong Chang, Hsiu-Fen Tsai, Hsiang-Yu Mo (2022), Mathematics 10(24), 4631. https://doi.org/10.3390/math10244631 ; https://www.mdpi.com/2227-7390/10/24/4631 . 저자 Data Availability의 Sample Program.zip: https://drive.google.com/file/d/1SPfMmKr43bQDvxU5iY9O1jpab7H-GUGn/view?usp=sharing .

동일 저자 (2024), Electronics 13(10), 1802. https://doi.org/10.3390/electronics13101802 ; https://www.mdpi.com/2079-9292/13/10/1802 . 저자 프로그램 폴더: https://drive.google.com/drive/folders/1HibUtORzDRl7taHIC0JOfiPAiobc3q95?usp=drive_link .

2022 연구는 wafer grinding이라는 표현도 사용하지만 cutline/kerf와 연결된 장비 신호를 다룬다. 2024는 dicing을 명시하며 143개 파라미터 후보를 검토한다. MDPI 검색에 노출된 원문 본문 및 표는 확인했으나 재열람은 429 제한, Drive 파일 직접 접근도 실패했다. 따라서 프로그램과 기업 측정 로그의 완전 공개·내용·용량·별도 권리는 not found. 논문 CC BY를 외부 코드/데이터에 자동 적용하지 않는다.

| 연구 | 전체 신호/wafer | 학습 신호/wafer | 시험 신호/wafer |
|---|---:|---:|---:|
| 2022 | 223,990 / 112 | 167,993 / 82 | 55,997 / 30 |
| 2024 장비 1 | 176,900 / 85 | 167,993 / not found | 8,907 / not found |
| 2024 장비 2 | 55,090 / 27 | 52,336 / not found | 2,754 / not found |
| 2024 합 | 231,990 / 112 | 위 두 그룹 | 위 두 그룹 |

출처: https://www.mdpi.com/2227-7390/10/24/4631 §4.2.2; https://www.mdpi.com/2079-9292/13/10/1802 §4.1, 4.3. 신호 개수와 독립 wafer 수를 분리한다. 2022/2024 wafer 중복 여부 not found.

2022 Table 4의 DD-BLSTM은 저자의 Class I(치핑 coverage 30% 미만) 0.9314, Class II(30% 초과) 0.8412를 보고한다. 2024 Tables 2–3의 HMM+VAE+BLSTM ensemble은 장비 1에서 0.9323/0.8233, 장비 2에서 0.9027/0.8154. Table 4 인접 본문에서 두 범주 데이터 비율 약 11:1, 결측 및 수동 표기의 문제를 설명한다. 장비 2 데이터로 적응 학습했으므로 zero-shot 시험이 아니다. coverage 계산 원시 mask 및 분모, 정확한 클래스별 독립 wafer 수, confusion matrix, 원본 데이터의 시간적 분할은 not found. 출처 위 두 논문.

검사·AMS의 사전 평가 계약:

$$
Accuracy=\frac{TP+TN}{TP+TN+FP+FN},\quad Recall=\frac{TP}{TP+FN},\quad Precision=\frac{TP}{TP+FP},
$$

$$
BalancedAccuracy=\frac12\left(\frac{TP}{TP+FN}+\frac{TN}{TN+FP}\right),\quad F_1=\frac{2TP}{2TP+FP+FN},
$$

$$
Brier=\frac1N\sum_i (\hat p_i-y_i)^2.
$$

TP/TN/FP/FN은 미리 지정한 관측 단위(wafer 또는 street)의 참양성·참음성·거짓양성·거짓음성 수, N은 해당 예측 단위 수, p는 위험확률, y는 이진 정답. 모두 무차원; 분모 0의 처리 사전 명시. 분류 성능은 치핑 폭 오차[µm]와 별개다. 위 식은 본 연구의 제안 지표다.

감사 항목: 같은 wafer의 겹치는 window를 train/test로 나누었는지, 전체 데이터로 t-SNE/정규화 후 split했는지, 양방향 시계열 모델이 실제 결정 시점 이후의 입력을 보는지, 수동 label 정의 및 결측값 처리. 이는 누출 가능성 점검 항목이지 저자의 코드에 누출이 실제 존재한다는 주장 아님. 코드 확보 전 판정은 not found.

### 5.2 DA08: DBG에서 관측 시점이 달라지는 반례

Keunhoi Kim, Jongcheol Park, Kyoungmin Kim, TaeHyun Kim, SooHyun Kwon, Yeeun Na (2023), Micro and Nano Systems Letters 11, article 16. https://doi.org/10.1186/s40486-023-00183-w ; https://link.springer.com/article/10.1186/s40486-023-00183-w .

Fig.2에서 blade/stealth/plasma dicing before grinding(DBG)의 top/bottom/sidewall 비교, 기계 절삭 chip 규모 약 10 µm 기술. Fig.4는 400×300 µm optical profiler 영역, Fig.6은 100/200/300 µm 두께별 굽힘. 조건당 wafer에서 15 시편 선택. 100 µm에서 blade DBG 1023 MPa, stealth DBG 333 MPa, plasma DBG 1584 MPa 보고. 원시 강도 배열·현미경 TIFF·교정 자료·정확한 데이터 재사용 라이선스 not found.

$$
\sigma=\frac{3PL}{2bh^2}
$$

P[N] 파단하중, L[mm] span, b[mm] 폭, h[mm] 두께, σ[N/mm²]=MPa (원문 3-point bending). 원문 L=300 µm 표기는 실제 지그에서 확인 전 임의로 mm로 고치지 않는다. 본문의 Sku/Sz 비교에 PDBG 명칭이 중복 기재된 부분도 있어 숫자를 다른 방법에 추정 할당하지 않는다. 이 데이터는 후면연삭 및 dry polishing까지 포함하며 완전 관통 blade 직후의 관측량이 아니다. 별도 후공정 상태와 강도 모델을 검증하고 치핑 단독의 강도 전달계수로 사용하지 않는다. 출처 위 논문.

### 5.3 DA09: 실제 절삭이 아닌 시각 결함 생성

Michael Friedrich, Tobias Schlosser, Danny Kowerko, “Simulation of semiconductor wafer dicing induced faults on chips and their application as augmentation method for a deep learning based visual inspection system”, Journal of Intelligent Manufacturing 37, 573–596 (online 2025, 권호 2026). https://doi.org/10.1007/s10845-024-02559-0 ; https://link.springer.com/article/10.1007/s10845-024-02559-0 .

대상은 thermal laser separation, 5 wafer 유형의 영상 결함 합성과 분류(LOOCV, Table 5, Figs.7–8). Data availability not applicable, code availability는 Hexnet 링크. Hexnet https://github.com/TSchlosser13/Hexnet 는 MIT, README에 C 라이브러리/ImageMagick 의존성. 일반 augmenters.py https://github.com/TSchlosser13/Hexnet/blob/master/_ML/misc/augmenters.py (표시 279 lines/11.7 KB). 완전한 논문별 합성 모듈·입력 템플릿·split·실측 데이터·저장소 전체 용량 not found. 합성 결손은 검사 알고리즘을 검증하는 데만 사용하고, 실제 blade 파괴와 크기 분포의 검증으로 인정하지 않는다. 동일 실측 이미지의 증강본을 test에 넣지 않는다.

### 5.4 DA10: Carinthia 실제 SEM

Corinna Kofler et al. (2024), Carinthia Dataset v2, Zenodo. https://doi.org/10.5281/zenodo.10715190 ; https://zenodo.org/records/10715190 . 비구조화 반도체 웨이퍼 생산층의 4,591 SEM 영상, 불균형 6 클래스, data.zip 133.8 MB, 설명 HTML 2.6 MB(총 136.4 MB). Open 표시 및 파일 다운로드 경로 확인, 라이선스 세부 값 웹 추출 누락 및 API 접근 실패. 재배포나 상용 데이터 학습 전 확인 필요. 절삭 street/edge mask·테이프 및 실제 절삭 이력·폭 ground truth는 not found. 용도: 영상 로딩, SEM metadata, 불균형 및 일반 결함 분류 시험.

### 5.5 DA11–DA12: 경쟁 benchmark의 운영 방식

Paul Bergmann, Michael Fauser, David Sattlegger, Carsten Steger (2019), CVPR, pp.9592–9600, “MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection”. https://openaccess.thecvf.com/content_CVPR_2019/html/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_Detection_CVPR_2019_paper.html ; 공식 https://www.mvtec.com/research-teaching/datasets/mvtec-ad . 5,354 영상, 15 범주, 정상 학습 영상 및 결함 pixel-level mask와 평가 스크립트. 다운로드 안내/폼, CC BY-NC-SA 4.0. 실제 압축 크기 not found. Si 다이싱 물리 검증 불가.

Lars Heckler-Kram, Jan-Hendrik Neudeck, Ulla Scheler, Rebecca König, Carsten Steger (2026), International Journal of Computer Vision 134(4). https://doi.org/10.1007/s11263-026-02743-0 ; 공식 https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 . 8 새로운 산업 검사 시나리오, 8,000장 초과; 정상 학습/검증, 일부 공개 정답 및 비공개 ground truth를 평가 서버에서 처리하는 test, 제출 검사 도구 제공. CC BY-NC-SA 4.0, 유틸리티 별도 라이선스 및 실제 파일 크기 not found. 상업 데이터·제품 배포에 NC 자료를 자동 포함하지 않는다. 이 연구가 주는 이점은 이미지 자체가 아니라 **답안 봉인과 분리 평가 운영 계약**이다.

공개 Si wafer blade dicing 치핑 폭, 실제 조건 이력, 독립 물성·교정 현미경 원본을 함께 제공하는 공식 leaderboard, challenge, physics benchmark instance set 및 완전한 오픈소스 solver 재현 패키지: not found. 일반 wafer map의 edge-ring/edge-loc 결함은 치핑 폭과 다른 관측량이므로 제외했다.

## 6. (a, b) 측정 어댑터와 오픈소스 검증 계약

### 6.1 공정 입력 및 측정 경계

아래는 제안하는 필드이며, 공개 실험에서 모두 실제 측정되었다는 뜻이 아니다.

| 변수 및 단위 | 권장 독립 계측/기록 | 현재 확보 근거 |
|---|---|---|
| T_w(x,y)[µm], TTV | 장착 전 두께지도, TTV=max−min, 좌표 및 calibration ID. 초박형은 방법 적용 범위 별도 확인 | SEMI MF1530 https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; DA01 명목 300 µm |
| blade D[mm], b[µm], grit[µm], exposure, wear | 실제 직경·폭/입도 및 dress/cut length 이력, tool ID, 명목과 실측 구분 | DA05 모델명 및 DA01 동일 blade, https://doi.org/10.15480/882.15763 ; https://doi.org/10.30486/mjee.2024.2001373.1323 |
| n[rpm], v_f[mm/s], a_p[µm] | actual encoder, Z 원점과 물리 절입, 접촉 시작/끝/가감속. n,v,a의 time series | DA01 depth 정의 문제, DA05 명령 범위만, 위 두 DOI |
| Q_b,Q_s,Q_2[L/min], T_c[°C] | 라인별 실제 유량계 및 온도·압력, 노즐 위치, 수집 부피/질량으로 검교정 | 신규 raw not found. 기존 DOE https://doi.org/10.1007/s42452-022-05146-1 |
| tape t_a,t_f[m], P'[N/m], M[Pa] | 층별 두께, 박리각·속도·온도 명시, 압축/전단 또는 점탄성 시험, 부착 범위 mask·UV 시점 | DA01 명세 https://doi.org/10.30486/mjee.2024.2001373.1323 ; 진동 후보 https://doi.org/10.1109/TSM.2024.3435338 |
| 출력 계측 | 면/edge/street/die, 검사 시점·길이, pixel scale, raw TIFF, mask, 결손 검출한계 | DA01 Figs.13–14, https://imagej.net/ij/docs/menus/analyze ; https://doi.org/10.6028/NIST.SP.250-96 |

수학적 기록: blade 주속 v_s=πDn/60 [m/s] (D[m]), 물 사용 V=∫Q(t)dt/60 [L] (Q[L/min], t[s]), 신규 절삭 길이 Δℓ=∫|v_f|dt [mm] (v_f[mm/s]). 이미 지나간 경로는 재절삭 pass로 명시되지 않는 한 중복 누적하지 않는다. 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S113/webgpt.md 의 물리 모형과 연결한다.

### 6.2 도구 목록

| 도구 | 라이선스·획득·규모 | 검증 가능한 것 / 불가능한 것 |
|---|---|---|
| ImageJ 1.x, Schneider, Rasband, Eliceiri (2012), Nature Methods https://doi.org/10.1038/nmeth.2089 | Public domain, https://github.com/imagej/ImageJ ; Java/macro, 설치 크기 not found | calibrated area/line, 수동 ROI, CSV; 현미경 물리 교정은 별개 |
| scikit-image | BSD-3-Clause 및 부속 고지 https://scikit-image.org/docs/stable/license.html ; pip install scikit-image, 크기 not found | label, regionprops, contour, spacing https://scikit-image.org/docs/stable/api/skimage.measure.html ; Feret 폭과 edge-normal 폭 다름 |
| Surfalize | GPL-3.0 https://github.com/fredericjs/surfalize ; pip install surfalize, 크기 not found | .vk7 판독 및 roughness, 독립 reference 대조 필요 |
| Hexnet | MIT https://github.com/TSchlosser13/Hexnet ; 일반 augmenter 11.7 KB | synthetic augmentation/검사, 물리 파괴 모델 아님 |
| SciPy stats | BSD 계열, 설치 버전 고지 확인 https://github.com/scipy/scipy ; pip install scipy, 크기 not found | https://docs.scipy.org/doc/scipy/reference/stats.html 분포 및 likelihood 수치 계산. 물리 적합성은 별개 |

ImageJ 사용 설명 https://imagej.net/ij/docs/menus/analyze ; https://imagej.github.io/imaging/annotating-images . scale bar가 있는 PDF 그림의 디지털화는 교정된 원시 TIFF보다 낮은 등급. resize, pixel aspect ratio, lens distortion 및 배율 변경을 추적한다.

Kristine A. Bertness (2017), NIST SP 250-96, https://doi.org/10.6028/NIST.SP.250-96 ; https://www.nist.gov/publications/dimensional-measurement-nanostructures-scanning-electron-microscopy . ASTM E766과 RM 8820 기반 SEM 배율·치수 교정과 불확도 절차. Michael T. Postek et al. (2010), Proceedings of SPIE 7729, https://www.nist.gov/publications/new-scanning-electron-microscope-magnification-calibration-reference-material-rm-8820 . 이 참조 자료는 자체 계측 검증 설계에 사용하며 DA01–DA08의 실제 교정서가 아니다.

### 6.3 폭과 면적의 계산, 불확도

M_chip을 명목 다이 영역 안의 결손 mask로 정의하고 정상 kerf는 제외한다. s_x,s_y[µm/pixel], N_pix=결손 pixel 수:

$$
A=s_xs_y N_{\rm pix}\quad [\mu m^2].
$$

연결 성분 C_i, 명목 edge 기준점 r_0, 내부를 향하는 단위법선 n:

$$
w_i=\max_{r\in C_i}[\mathbf n\cdot(\mathbf r-\mathbf r_0)]_+\quad [\mu m],\qquad
\hat\lambda_{\rm obs}=\frac{\sum_i 1(w_i\ge w_{\rm det})}{L_{\rm inspected}}\quad [mm^{-1}].
$$

r 좌표는 µm, L_inspected는 해당 면/edge의 실제 검사 길이 합[mm], w_det는 검출한계[µm]. 타일 중복과 결손의 분할/병합을 좌표로 처리한다. 코너 및 곡선 경계의 기준선 계약을 별도 기록. 면적과 폭으로 3D 결손 부피를 바로 산출할 수 없다. 위 정의는 ImageJ/scikit-image 기능을 바탕으로 한 우리 측정 계약이며 실측으로 검증된 치핑식이 아니다. https://imagej.net/ij/docs/menus/analyze ; https://scikit-image.org/docs/stable/api/skimage.measure.html .

참조 mask R, 예측 P에 대하여 IoU=|P∩R|/|P∪R|, Dice=2|P∩R|/(|P|+|R|). 분모는 같은 축척의 픽셀 수 또는 면적. 둘 다 빈 경우 규칙 사전 고정. 높은 IoU가 국소 최대폭 정확도를 보장하지 않는다. 검사 benchmark 참고 https://www.mvtec.com/research-teaching/datasets/mvtec-ad .

w=sp에서 독립 1차 전파 예:

$$
u_w^2=p^2u_s^2+s^2u_p^2+u_{\rm ref}^2.
$$

p[pixel], s[µm/pixel], 각 u는 해당 변수의 표준불확도, u_ref[µm]는 기준선 선택 등 분리 항. 면적이 양수이면 독립 가정에서

$$
\left(\frac{u_A}{A}\right)^2\simeq
\left(\frac{u_{s_x}}{s_x}\right)^2+
\left(\frac{u_{s_y}}{s_y}\right)^2+
\left(\frac{u_N}{N_{\rm pix}}\right)^2 .
$$

공유 축척·작업자·mask에 의한 공분산을 필요한 경우 합산한다. 0 면적에는 상대식을 사용하지 않는다. 확대불확도 U=k_u u_c, k_u는 coverage factor. 근거 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://doi.org/10.6028/NIST.SP.250-96 . 해당 실험별 수치 u_meas와 교정서: not found.

## 7. (b, c) 기존 축약 모델을 실제 자료에 연결할 때 식별되는 계수

기존 S113의 거리 기반 marked Poisson 모형을 유지하되, 개별 width 데이터가 없는 단계에서 추정 가능한 범위를 제한한다. j는 신규 절삭 구간/면별 상태, λ_j[개/mm], Δℓ_j[mm], W[µm], 조건부 CDF F_j:

$$
P(M\le w)=\exp\{-\sum_j\lambda_j\Delta\ell_j[1-F_j(w)]\}.
$$

M은 검사된 동일 edge 길이의 최대 결손 폭. 2모수 Weibull 후보 F(w)=1−exp[−(w/η)^k], η[µm], k 무차원. lognormal도 경쟁 후보. 포아송 독립 발생 가정에서의 유도이며 Si 치핑이 그 분포를 따른다는 주장은 아니다. 출처 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S113/webgpt.md ; 확률식 https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm ; https://itl.nist.gov/div898/handbook/eda/section3/eda3668.htm .

검출한계 w_det 이상 완전 관찰하는 조건 g별 노출 L_g, 관측 수 N_g, 폭 w_i를 확보한 경우 상수항을 제외한 marked likelihood 제안:

$$
\log\mathcal L=
\sum_g\left[-L_g\lambda_g S_g(w_{\rm det})+
N_g\log\lambda_g+\sum_{i\in g}\log f_g(w_i)\right].
$$

S=1−F, f=크기 확률밀도[1/µm], log는 고정된 기준 단위에서 평가. 불완전 검출이면 검출확률 r(w) 및 적분 ∫r(w)f(w)dw 사용, 검출 크기·빈도 관측 모델을 명시한다. SciPy 검산 https://docs.scipy.org/doc/scipy/reference/stats.html . 독립 Poisson 가정, 완전 검출, 모수 동질성은 모두 검정 대상이다.

| 자료의 실제 관측량 | 추정 가능 | 추정 불가 |
|---|---|---|
| DA01 다이 면적 집계 | 면적의 지지 범주 효과 후보 | λ,η,k, 면적→폭 변환, 칩 깊이 |
| DA05 높이장 | roughness/파서 계측 | Si edge-chip 계수 |
| DA06/07 신호와 coverage label | 장비별 분류·AMS | µm 폭, 테이프 물성, 인과계수 |
| 기존 Shi DOE 최대폭 반복 | 같은 관측 프로토콜의 max-width 회귀 | 개수와 크기분포 분리 |
| DA03/04 진동/장착 | 중간 관측량 가설 | 진동→폭 보편 계수 |

근거: https://doi.org/10.30486/mjee.2024.2001373.1323 ; https://doi.org/10.15480/882.15763 ; https://doi.org/10.3390/math10244631 ; https://doi.org/10.3390/electronics13101802 ; https://doi.org/10.1007/s42452-022-05146-1 ; https://doi.org/10.1109/TSM.2024.3435338 ; https://eprints.utem.edu.my/id/eprint/29566/ .

테이프는 먼저 범주 효과로 두고, 두 층의 균일 정상방향 압축 직렬 근사:

$$
k_n=\left(t_a/M_a+t_f/M_f\right)^{-1}\quad [N/m^3].
$$

t[m] 층두께, M[Pa] 압축에 대응하는 유효 탄성률. 이 식은 기초역학적 모델 제안이며 DA01의 압축탄성률이 측정되었다는 뜻이 아니다. DA01 명세의 P'[N/m]를 k_n으로 대입하지 않는다. 지지 물성→치핑 감도, λ/η/k, coolant sensitivity 등의 독립 공개 계수 범위 not found. 실제 tool wear/결정방향/층 구조를 추가하지 않고 다른 재료로 외삽하지 않는다.

| 공개 조건의 단면 | 검증 허용 범위 | 실패 또는 보류 |
|---|---|---|
| DA01 300 µm Si, 40k rpm, 30 mm/s, single cut | 같은 지지 구조 및 면적 관측 | 절입량 미확정, 다른 tape·층·두께·blade·유량에서 외삽 금지 |
| DA05 fused silica 1 mm, 30k rpm, 0.1–5 mm/s | 동일 높이장/거칠기 및 software | Si 치핑 width로 이전 금지 |
| DA06/07 장비 1/2 | 논문 coverage 분류·장비 적응 | 다른 장비, 결측 신호, 심한 class에서 재검증 |
| DA08 DBG 및 후처리 | 실제 명시된 상태의 관측·강도 | 일반 through-cut 직후로 이전 금지 |

각 조건의 출처는 바로 위 자료 DOI 및 https://doi.org/10.1186/s40486-023-00183-w . 이들은 안전한 가동범위가 아닌 discrete experimental support다. 공정 전용 공개 표준 benchmark의 실패 경계 not found.

## 8. (e) holdout 및 판정 계약

### 8.1 V0: 수학 검증용 합성 fixture

다음 숫자는 의도적으로 선택한 **합성 계수**이며 측정 결과가 아니다. λ=0.2/mm, η=5 µm, k=2, 한 면·한 edge, 10 mm 신규 절삭, feed=2 mm/s, 접촉 5 s. E[N]=2, P(N=0)=exp(−2), P(M≤5 µm)=exp(−2/e), P(M≤0)=exp(−2). 초과확률은 1−exp(−2/e). 접촉 없는 대기에서는 누적 위험도 증가 0. 1 s step과 0.1 s step이 동일 적분 위험도를 제공하는지, save/restore 이후 동일 이벤트 위치와 marks를 재현하는지 테스트한다. 무차원 CDF의 수치 오차 허용치 예 1e-10(제안, 실제 µm tolerance 아님). 고정된 난수·합산 계약으로 Monte Carlo confidence interval을 사전 지정. 근거 식 https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm ; https://itl.nist.gov/div898/handbook/eda/section3/eda3668.htm .

### 8.2 G1: 공개 raw의 실제 파서 검증

4.3절의 6 map 중 최고 feed 하나 holdout. 데이터 버전/파일해시, 입력 및 reference 프로그램 설정, 예측 결과 해시를 먼저 고정한다. 이는 새 절삭 공정을 예측하는 것이 아니라 이미 측정된 surface map을 올바르게 처리하는지 검증한다. https://doi.org/10.15480/882.15763 ; https://github.com/fredericjs/surfalize . 원본 파일 및 참조 계산 실행은 하지 않았다.

### 8.3 P1: 새 Si 지지 실험 — 실제 블라인드 물리 검증 설계

DA01 논문 그림은 이미 공개되었다. 그 그림을 감춘다고 진정한 독립 holdout이 되지 않는다. 미공개 원본 중 독립적인 새 wafer와 lot 또는 새 실험이 확보될 때만 P1으로 판정한다. 아래는 DA01을 재현하기 위한 사전 계약 제안이며 실제 실행 데이터가 아니다.

| 필드 | 사전 계약 |
|---|---|
| 시험 목적 | 동일 tape 재료에서 conventional 대 full sandwich 구조 변경에 따른 각 면 치핑 면적 예측 |
| 기준 설정 | 300 µm Si, 40,000 rpm, 30 mm/s, 6×6 mm die, single cut (DA01) |
| 시간 history | t<0: 장착/기포/두께 지도, blade 치수·wear·dress, 냉각 안정화, 교정 기록. 정상 60 mm 구간 0≤t≤2 s는 본 시험의 설계값. 실제 n(t),v(t),Z(t),Q(t),T_c(t), 접촉·좌표 기록. t>2 s: 이탈·세정·UV/박리·검사 시각. entry/exit 별도 기록 |
| 중요 입력 미확정 | Table 3의 cut depth 0.0065 mm를 실제 depth로 사용하지 않음. 실제 Z 기준, wafer 관통 및 tape penetration 검증 전 실행 불가. 실제 coolant 양과 blade geometry도 확보 필수 |
| 반복 | 다른 wafer·blade lot·tape lot 단위로 calibration/holdout 분리. 독립 wafer 수는 사전 파일럿 분산과 목표 검정력으로 결정. die 구획은 하위 반복 |
| 측정 | 우선 DA01과 동일 12구획/면 및 30 die/wafer 검사 계획; 전수 actual length/누락 구획 기록. A_top,A_bottom [mm²/die]. 별도로 M_top/M_bottom [µm], 개별 폭/개수와 L[mm] 측정 계약 |
| 동결 | 모델 담당자에게 실제 입력 history만 전달. 출력 TIFF/CSV/mask를 독립 담당자가 봉인. commit, data hash, parameter set, seed, tolerance 및 split ID를 먼저 기록 |
| 평가 | 면별 MAE/RMSE/bias [mm²], width [µm], 사건 밀도 [개/mm], 불량률 오차 [percentage point] |
| 한계 | 실제 coolant history, independent sample, 정량 tolerance 및 P1 결과 not found |

기준 레시피 출처 https://doi.org/10.30486/mjee.2024.2001373.1323 ; 봉인 운영 참조 https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 .

### 8.4 결과 공개 전에 정하는 오차 허용치

같은 관측량 및 단위의 대응 쌍 i=1…N:

$$
e_i=\hat y_i-y_i,\quad
MAE=N^{-1}\sum_i |e_i|,\quad
RMSE=\sqrt{N^{-1}\sum_i e_i^2},\quad
Bias=N^{-1}\sum_i e_i.
$$

N은 평가 단위의 대응 쌍 수. die/구획 오차도 표시하되 독립성에 기반한 신뢰구간은 wafer/lot 군집을 반영. 참값 0에 상대오차를 사용하지 않는다. 면적·폭·발생률은 별도 판정한다.

1. 품질 책임자가 실제 설계 keep-out과 허용 치핑 폭 W_spec[µm] 또는 허용 면적 A_spec[mm²], recipe 선택에 필요한 최소 차이 Δ_dec를 제공하고 목표 모델 오차 δ_model을 확정한다. 사용자의 제품 사양은 제공되지 않아 숫자 not found. 실험 결과 산포에 맞춰 사후에 tolerance를 넓히지 않는다.
2. 계측 표준편/반복 작업자에서 u_meas, 입력/보정 계수에서 u_pred, timestep 수렴에서 u_num, 독립 반복에서 u_sampling을 산정. 독립이면 u_val²=u_meas²+u_pred²+u_num²+u_sampling², 공통 성분은 공분산을 포함하고 이중계상 금지.
3. 사전 지정한 e와 같은 단위의 u_val, coverage factor k_u에 대하여 |e|+k_u u_val≤δ_model이면 합격, |e|−k_u u_val>δ_model이면 불합격, 그 외는 판정보류. 여러 관측량 시험이면 다중 비교와 집계 규칙을 사전 확정한다. 이는 보수적 제안이며 ASME가 강제하는 보편 숫자가 아니다.
4. 결과를 본 뒤 재보정하면 P1은 더 이상 독립 검증 집합이 아니다. 새 P2를 확보한다.

근거: NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; ASME V&V 10 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; NIST SEM calibration https://doi.org/10.6028/NIST.SP.250-96 .

## 9. 연구 라이브러리의 최소 구조 및 권리 관리

| 레코드 | 필수 필드 |
|---|---|
| evidence_manifest.json | DOI/URL, 저자·연도·venue, access date/version, artifact kind, material, protocol, licence/권리확인, bytes/hash, table/figure/page |
| recipe_history.csv | wafer/tool/pass ID, t_s, x_mm,y_mm,z_um, contact, actual rpm/feed/coolant/temperature, dress/누적 거리, tape ID |
| metrology.csv | image/die/edge/face/section ID, 측정 시점, pixel size, calibration ID, uncertainty, inspected length, detection limit, mask hash |
| chip_events.csv | event/die/face/edge ID, 위치 mm, width_um, planar_area_um2, depth_um(null 가능), truncation, segmentation |
| aggregate.csv | protocol/group, n_wafer,n_die,n_section, observable, units, mean/std, error-bar 정의, 검사길이 |
| splits.json | wafer/lot/tool grouping, 데이터 중복 감사, train/validation/heldout ID, freeze hash |
| verification_record.json | version, seed, step/replay, target, tolerance source, uncertainty budget, prediction hash, outcome/restrictions |

이는 구현 제안이다. 원본(raw immutable), 디지털화(extracted), 보정(calibrated), 동결시험(frozen test)을 구분한다. PDF plot 디지털화에는 축, page, figure, software version, 좌표 선택 및 작업자 차이를 남기고 추정으로 명시한다. 공개 접근과 권리 허용을 혼동하지 않는다. DA05와 Surfalize는 별도 분석 환경에서 먼저 검증, DA01은 원저자에게 raw/mask 요청, DA06/07은 저자 링크와 별도 라이선스 확인, DA03/04는 접근 제한 해결 후 처리. MVTec 및 NC 데이터는 상업 배포 자산과 구별한다.

## 10. 증거의 상태 및 한계

| 구분 | 내용 |
|---|---|
| 확립된 공개 자료/측정 절차 | DA01의 특정 실험에서 상/하면 면적 및 테이프 명세 보고, DA05의 6개 용융 실리카 프로필 파일 제공 표시, ImageJ 면적 계측·NIST SEM 교정 절차. https://doi.org/10.30486/mjee.2024.2001373.1323 ; https://doi.org/10.15480/882.15763 ; https://imagej.net/ij/docs/menus/analyze ; https://doi.org/10.6028/NIST.SP.250-96 |
| 일반적 재현 관행의 참고 | 공개/비공개 답안 및 test 서버, raw와 코드 권리 분리. https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://link.springer.com/article/10.1007/s10845-024-02559-0 |
| 조건부/불충분 | tape peel→치핑 폭의 직접 전달식, 신호의 인과성, fused silica→Si, DBG→일반 관통 절삭 전이. 관련 실험은 각각 위 DA01/05/07/08에 국한 |
| not found | 완전 raw Si width + 실제 recipe history + 독립 tape/재료 계수 + 계측 불확도 + 독립 holdout, 물리 solver 재현 패키지, 해당 공정 전용 공개 경진대회, 실제 허용오차 및 실험 pass/fail |

검색 범위: silicon wafer dicing chipping dataset, microscopy, blade, support tape, full sandwich mounting, dicing signal reproducibility, optical profilometry, GitHub, Zenodo/Figshare/Mendeley, 晶圆划片/崩边/数据集, industrial anomaly benchmark 등의 조합. 기존 일반 보고서의 출처를 반복하지 않고 추가 자료의 original paper/저장소/README/공식 도구를 우선하였다. 한계: 일부 PDF screenshot 호출 실패(cache miss), MDPI 429, Drive 링크 직접 확인 불가, UTeM 전문 제한, Carinthia API 권리 확인 실패. 실제 raw ZIP 다운로드, 원본 현미경 디지털화, 프로그램 실행, 모델 학습, 독립 실험은 하지 않았다. 합성 fixture, 증거 등급, acceptance rule, 독립 wafer 시험은 연구자가 제안한 설계이다. 사용자가 지정하지 않은 제품 규격을 임의로 만들지 않았다. 공개 데이터의 존재와 정확도 검증 완료는 구분한다.

## 11. 이 시각이 우리 사례에 바꾸는 것 → 근거 URL

| 권장 변경 | 출처 URL |
|---|---|
| tape 지지 효과를 면적 관측 adapter 및 범주 효과로 먼저 추가하고 width와 구별 | https://doi.org/10.30486/mjee.2024.2001373.1323 ; https://oiccpress.com/mjee/article/download/5048/2061/3081 |
| 진동을 중간 관측량 후보로 추가하되 전달계수 보류 | https://doi.org/10.1109/TSM.2024.3435338 ; https://eprints.utem.edu.my/id/eprint/29566/ |
| 공개 6개 프로필은 파서/거칠기 검증에 사용하고 Si 계수에서 제외 | https://doi.org/10.15480/882.15763 ; https://tore.tuhh.de/entities/product/21dd92af-fd07-45c9-b51d-159ccf2d8638 ; https://github.com/fredericjs/surfalize |
| AMS 신호 분류와 물리 예측을 별도 평가하고 wafer/장비 단위 split | https://doi.org/10.3390/math10244631 ; https://doi.org/10.3390/electronics13101802 |
| 절삭 후 관측 시점과 연삭/박리/굽힘 상태 구분 | https://doi.org/10.1186/s40486-023-00183-w |
| ImageJ/scikit-image와 독립 계측 교정으로 폭·면적 추출; 합성·SEM 일반 데이터는 검사만 검증 | https://imagej.net/ij/docs/menus/analyze ; https://scikit-image.org/docs/stable/api/skimage.measure.html ; https://doi.org/10.6028/NIST.SP.250-96 ; https://doi.org/10.1007/s10845-024-02559-0 ; https://zenodo.org/records/10715190 |
| 최대폭 회귀와 개별 사건 분포의 식별 분리; 계수 미확인 시 null | https://doi.org/10.1007/s42452-022-05146-1 ; https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S113/webgpt.md |
| 비공개 정답 관리 및 제품 요구 기반 사전 tolerance, 소프트웨어 G1과 물리 P1을 분리 | https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |
