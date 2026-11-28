---
id: M106-webgpt-data
question_id: M106
domain: manufacturing-processes
source: webgpt-data
title: 선삭의 절삭 동력과 재료 제거율
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CNC_TURNING 행의 공정 모델·실측 연결 한계
---
# M106 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M106 보완 연구보고서 — 증분 절삭 전력 모델을 재현하고 반증할 수 있는 공개 자료

조사일: 2026-11-29. 조사 관점: 공개 데이터, 벤치마크, 재현 패키지, 오픈소스 도구 및 경진대회. 일반 웹 검색만 사용했으며 Deep Research는 사용하지 않았다.

## 0. 요약 및 기존 보고서와의 차이

GitHub master의 기존 종합 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M106/webgpt.md 를 읽었다. 기존 보고서의 주요 문헌인 Klippel 직교절삭 계수, Janota 스핀들 보정, Cornelius 증분 전력 10개 절삭 표, Brillinger 500 Hz NC/형상/전력 자료, ISO/Sandvik 공식은 다시 길게 조사하지 않았다. 이번 보고서는 이를 실제 파일 기반 시험으로 확장할 수 있는 새로운 자료를 우선한다.

**가장 큰 신규 발견은 MU-TCM이다.** 같은 절삭의 CNC 내부 스핀들 유효전력, 전력 피드백, 토크, 실회전수, 이송, 축 위치와 외부 3축 동력계 신호를 연결할 수 있고, 공구 마모 및 실험 조건도 기록되어 있다. 데이터와 신호 처리 코드의 라이선스가 명시되어 있다. 단, 내부 전력은 CNC가 보고한 값이므로 별도 전력계의 소급 가능한 측정과 동일시하지 않는다. 데이터 수집 시 내부·외부 신호의 동기화 문제도 있었다. 논문: Peralta Abadia, Cuesta Zabaljauregui, Larrinaga Barrenechea (2025), Scientific Data 12, 855, https://doi.org/10.1038/s41597-025-05168-5 ; 저장소: https://hdl.handle.net/20.500.11984/6926 ; 코드: https://github.com/spartanjoax/MU-TCM .

**두 번째 신규 발견은 독립 힘 계측용 JUST_CAS_milling과 C45E 선삭 데이터이다.** 앞 자료는 전단·날끝 계수 보정을 위한 15개 슬롯 밀링과 100개 다른 절삭 조건을 갖추고 있고, 뒤 자료는 100개 선삭 조합에 대한 접선력 원시 CSV와 재현 노트북을 갖추고 있다. 두 자료 모두 전기측 전력을 직접 검증하는 자료로 바꾸어 쓰면 안 된다. 출처: https://doi.org/10.1016/j.dib.2024.110703 ; https://data.mendeley.com/datasets/8jk3kyxmbn/1 ; https://doi.org/10.1016/j.dib.2025.112051 ; https://data.mendeley.com/datasets/y89s8vn8r4/1 .

**결론:** 기존 M0(일정 SEC), M1(Kienzle), M2(전단+날끝) 후보를 유지한다. 새로 제안하는 것은 모델을 검증할 증거의 조합이다. 기하 검증, 독립 절삭력 검증, CNC 전력 재생, 교정된 실제 전기측 전력과 독립 실측 체적 검증을 서로 다른 게이트로 만든다. 이 가운데 앞 세 가지를 위한 공개 자료 후보는 확보했으나, 마지막 게이트의 모든 필수 항목이 한 절삭 ID로 완전히 연결된 공개 원자료는 **not found**. 따라서 독립 실험 정확도 승인은 보류한다.

### 0.1 범위, 조사 가정, 표시 규칙

- [확립] 원저자가 기록한 실제 시험 조건과 관측량, 단위의 정의 및 차원식. 특정 시험에서 관측된 사실이지 보편적인 계수라는 뜻이 아니다.
- [통상] 모델 및 계측 관행. 실제 목적·경계에 맞게 교정할 필요가 있다.
- [조건부/논쟁] 서로 다른 장비·재료·공구에서의 계수 전이, CNC 내부 전력의 전기계량 정확도, nominal MRR와 실제 제거량 일치, 모의 데이터에서 실물 정확도로의 전이.
- [제안] 본 보고서가 선택한 데이터 분할, 적합식, 판정 방법, 데이터 구조. 인용 저자의 검증 결과나 표준의 필수 조항으로 주장하지 않는다.
- not found: 이번 공개 검색에서 확인하지 못한 정보. 존재하지 않는다는 결론이 아니다. 다운로드 페이지와 논문이 확인되어도 실제 압축 파일을 읽고 계산하지 않았으면 별도로 표시한다.

일반 선삭 및 밀링의 정상 절삭을 우선한다. 공장 시뮬레이터 전역 틱과 절삭 시계열 시간축은 별개로 가정한다. 특히 물류 시뮬레이션의 30 s 틱을 절삭의 계측 샘플 주기로 가져오지 않는다. 원자료 파일 전체의 다운로드, 바이너리 압축 해제, 모든 행의 검사, 코드 실행 및 계수 재적합은 이번 채팅에서 수행하지 않았다. 아래 수치 예시는 명시된 공개 시험 설정으로부터 계산한 명목값이다. 일부 웹 페이지는 인증/접근 제한으로 본문 대신 공개 색인과 저자 자료 설명을 대조했으며 MU 논문 PDF의 페이지 이미지 조회는 실패하였다. 해당 PDF의 텍스트와 표 및 독립 저장소 README는 확인했다.

## 1. 어떤 자료가 어떤 물리량의 정답인가

### 1.1 증거 분류 — 파일 단위로 대상 물리량을 명시

| 등급(본 보고서 정의) | 정답 또는 비교 기준 | 해당 자료 | 판정 불가 |
|---|---|---|---|
| A | 교정된 스핀들 전기 입력 유효전력 W, 동일 RPM 무부하, 독립 실측 제거 체적 mm³, 공통 시간, 불확도 | 모든 항목을 동시에 갖춘 공개 절삭 데이터: not found | A 없이 전기/체적 결합 정확도를 최종 승인할 수 없음 |
| B | 장비 내부 전력, 토크, 실제 속도·위치 + 독립 힘 | MU-TCM: https://doi.org/10.48764/3hdp-gf23 | 외부 전력계와 독립 체적의 소급성 |
| B-후보 | NC·형상·전력 이력 또는 실험 전력 자료 | Brillinger: https://doi.org/10.17632/gtvvwmz7r7.2 ; Pratap et al.: https://doi.org/10.17632/4m9n7zzvwk.1 | 전력 경계·교정·제거량 필드가 확인되기 전 최종 판정 |
| C | 독립 힘 N 및 명목 칩 기하 | JUST_CAS: https://doi.org/10.17632/8jk3kyxmbn.1 ; C45E: https://doi.org/10.17632/y89s8vn8r4.1 ; NIST: https://data.nist.gov/od/id/mds2-3023 | 전기측 W 및 효율 |
| D | 모터 전류 A, 전체 장비 입력 W, 마모·채터 라벨 | NASA: https://data.nasa.gov/dataset/milling-wear ; MSM: https://doi.org/10.1038/s41597-026-07255-7 ; PHM: https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/ | 전류를 유효전력으로 바꾸거나 전 장비 W를 스핀들 W로 대체하는 것 |
| S | 해석식, 가상 절삭, 모의 안정성 경계, 공구경로 | https://github.com/CauldronDevelopmentLLC/CAMotics ; https://github.com/aewallin/cutsim ; https://doi.org/10.1016/j.mfglet.2026.07.065 | 물리 실험 검증 |

등급은 데이터 품질의 종합 순위가 아니라 **M106의 특정 관측량에 대한 적합성**이다. 공개 여부와 수정·재배포 허가 여부도 독립된 속성이다.

### 1.2 공통 데이터 어댑터의 측정 계약 (a)

기존 종합 보고서의 식을 파일 판독 규칙으로 최소화한다. 참조: ISO 14955-2:2018, https://www.iso.org/standard/66354.html ; Sandvik Coromant, https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling ; MU-TCM Table 3/6 https://doi.org/10.1038/s41597-025-05168-5 .

| 필드 | 단위·정의 | 정답 취득/실패 조건 |
|---|---|---|
| n(t) | rev/min, 실제 스핀들 RPM | 내부 엔코더/CNC SREAL, 설정값과 별도 |
| D | mm, 절삭 유효 직경 | 공구 실측/제원; 선삭은 가공 직경 |
| v_c | m/min, 원주 절삭 속도 | π D n / 1000 |
| v_f | mm/min, 실제 이송 속도 | 실제 축 위치의 시간 차분 또는 실제 feed; 명령값과 분리 |
| f_n, f_z | mm/rev, mm/tooth | f_n=v_f/n, f_z=v_f/(nz), z는 유효 작동 날 수 |
| a_p, a_e | mm, 축방향/반경방향 절입(밀링), a_p는 선삭 반경 절입 | 경로·공구·소재 기하; 가변 구간은 각 구간별 |
| h, b | mm, 미변형 칩 두께·폭 | 날의 접촉 각도/형상으로 계산; 배출 칩 두께와 다름 |
| P_sp,el | W, 스핀들 전용 전기 채널의 유효전력 | 동일 측정 위치를 보존; TV51 같은 내부 신호는 별도 경계 태그 |
| P_0 | W, 동일 채널의 비접촉 정상 전력 | 같은 n, 열상태, gear/drive mode, 냉각 조건의 air-cut |
| F_t | N, 절삭 접선 방향 힘 | 동력계 측정 좌표를 공구 방향으로 변환; xyz 크기와 다름 |
| V_meas | mm³, 실제 제거 체적 | 질량차/밀도 또는 독립 치수·형상 계측; CAD 계산값은 V_nom으로 별도 |
| t | s, 공통 물리 시간 | 센서 원시 시간과 보정된 시간 양쪽 보관 |

단일 방향 밀링에서 정상 구간의 명목 제거율, 선삭의 얇은 직사각 칩 근사:

$$
q_{\rm nom}=\frac{a_p a_e v_f}{60} \quad\text{(밀링)},\qquad
q_{\rm nom}\simeq \frac{1000 v_c a_p f_n}{60}\quad\text{(선삭)}
$$

q의 단위 mm³/s. 두 번째 식은 대표 직경의 절삭속도에 기반하며, 직경 변동이 클 때 정확한 단면 차를 사용한다. 실제 제거량은 독립 측정으로 얻은 질량 m [g]와 밀도 ρ [g/mm³]로 $V_{\rm meas}=(m_{\rm before}-m_{\rm after})/\rho$ 또는 전후 형상차로 평가한다. 위 식은 기하 및 차원 정의의 유도이며 공개 데이터에 실제 질량이 있다는 주장은 아니다.

$$
\Delta P=P_{\rm sp,el}-P_0,\quad E_{\Delta,j}=\sum_{i\in C_j}\Delta P_i\,\Delta t_i,\quad V_{{\rm nom},j}=\sum_{i\in C_j} q_i\Delta t_i,\quad e_{\Delta,j}=\frac{E_{\Delta,j}}{V_j}.
$$

C_j는 j번째 절삭의 미리 지정된 시간 구간, Δt_i [s], E [J], V [mm³], e [J/mm³]. V=0은 NA. 전체 장비 전력에서 spindle-only를 추출하려면 다른 부하를 별도 계측해야 한다. 전류 A의 적분은 A·s이지 J가 아니다. 토크 τ [N·m]와 각속도 ω [rad/s]의 곱은 기계측 W이며 드라이브 전기 입력 W와 별개다.

## 2. 핵심 데이터셋 1 — MU-TCM, 전력-힘-기하의 같은 절삭 연결

### 2.1 식별·취득·라이선스·크기

- Jose Joaquin Peralta Abadia, Mikel Cuesta Zabaljauregui, Felix Larrinaga Barrenechea (2025), Mondragon Unibertsitatea face-milling dataset for smart tool condition monitoring, Scientific Data 12:855. https://doi.org/10.1038/s41597-025-05168-5 ; 본문 공개 https://pmc.ncbi.nlm.nih.gov/articles/PMC12102343/ ; PDF https://www.nature.com/articles/s41597-025-05168-5.pdf .
- 데이터 version 1, DOI https://doi.org/10.48764/3hdp-gf23 ; 대학 저장소 직접 다운로드 https://ebiltegia.mondragon.edu/handle/20.500.11984/6926?locale-attribute=en . 저장소 표기 full_dataset.7z 4.122 Gb, small_subset.7z 376.7 Mb, MU-TCM_Readme.txt 14.64 Kb (원래 표시 그대로). 데이터 CC BY 4.0: https://ebiltegia.mondragon.edu/handle/20.500.11984/6926?locale-attribute=en&show=full .
- 공식 README: https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6926/MU-TCM_Readme.txt?isAllowed=y&sequence=5 . 32개 실험 설계 × 2회 반복, 실제 signals_stats.csv에는 67행 × 228변수라고 README에 명시한다. 따라서 64개라는 계획과 67개 파일 행을 같다고 가정하지 않는다. 논문 Table 1의 67 cuts 표기도 확인했다. 작은 묶음은 experiment 13–20, 같은 절삭조건에서 두 소재를 포함한다.
- 처리 코드 https://github.com/spartanjoax/MU-TCM ; 버전 고정 예 v1.1 https://zenodo.org/records/14055658 (33.4 kB, AGPL-3.0-only 명시); 최신 계열 재현용 v1.2 https://zenodo.org/records/15074138 (33.4 kB, 저장소 AGPL-3.0 표시). 코드와 데이터 라이선스는 다르다. 기업 배포 방식은 라이선스 검토 후 결정한다.
- 상태: 논문, 저장소의 파일 목록과 README, 코드 README를 확인. 압축 파일 실물의 내부 배열·해시 계산은 미실행.

### 2.2 시험 조건과 명목 제거율

[확립: 해당 논문의 설계] LAGUN L1000 수직 머시닝센터, Fagor CNC 8065, 직경 80 mm 페이스밀, 유효 인서트 1개(Ayma SPKR M55 계열), 공작물 200×292.5×50 mm 블록. 주철은 건식, 스테인리스강은 MQL. VB 목표 0, 0.1, 0.2, 0.3 mm; 실제 VB를 파일명/metadata에서 읽어야 한다. 출처: Table 2, Fig. 2–3, Methods, https://doi.org/10.1038/s41597-025-05168-5 .

다음 q는 Table 2의 a_p=1.5 mm, a_e=58.4 mm, z=1과 nominal n, f로 계산한 값이다. 실제 절삭 전력 및 제거 체적 측정 수치가 아니다. V_nom=q_nom t_C. 시간 t_C는 실제 파일에서 읽어야 하며 1초를 가정해 원 실험 체적을 만들지 않는다.

| 소재/냉각 | v_c [m/min] | n [rpm] | f [mm/rev] | nominal v_f [mm/min] | nominal q [mm³/s] |
|---|---:|---:|---:|---:|---:|
| 스테인리스/MQL | 50 | 198.94 | 0.05 | 9.947 | 14.523 |
| 스테인리스/MQL | 50 | 198.94 | 0.10 | 19.894 | 29.045 |
| 스테인리스/MQL | 100 | 397.89 | 0.05 | 19.8945 | 29.046 |
| 스테인리스/MQL | 100 | 397.89 | 0.10 | 39.789 | 58.092 |
| 주철/건식 | 100 | 397.89 | 0.10 | 39.789 | 58.092 |
| 주철/건식 | 100 | 397.89 | 0.20 | 79.578 | 116.184 |
| 주철/건식 | 200 | 795.77 | 0.10 | 79.577 | 116.182 |
| 주철/건식 | 200 | 795.77 | 0.20 | 159.154 | 232.365 |

수치 원출처 Table 2: https://pmc.ncbi.nlm.nih.gov/articles/PMC12102343/ . nominal q는 a_p a_e n f/60으로 산술 계산했다. **중요한 원문 내부 불일치:** Table 2/Methods는 a_e=58.4 mm이나 Table 6의 ae 설명은 58.5 mm라고 기재한다. 실제 .mat와 프로그램을 확인해 정의를 확정하고 둘 중 하나를 무단 선택하지 않는다. 위 표는 명시적으로 Table 2를 사용한 계산 예일 뿐이다. 같은 논문 Methods의 속도 표기 m/mm도 Table 2의 m/min 및 RPM/직경과 대조한다. 출처: https://www.nature.com/articles/s41597-025-05168-5.pdf .

### 2.3 원시 정답의 위치와 단위

| 파일/원문 위치 | 채널 | 단위 및 샘플링 | M106에서의 용도 |
|---|---|---|---|
| unsynchronised .mat, synchronised .mat; Table 3/6 | SREAL, FREAL | rpm, mm/rev; 250 Hz | 명령값 대신 실제 입력 역사 |
| 같은 .mat | POS_S, POS_X/Y/Z | 각도 °, 위치 μm; 250 Hz | 경로, 접촉 기하, 회전 위상; 단위 변환 필수 |
| 같은 .mat | TV51 | W, CNC spindle motor active power, 250 Hz | 내부 전기측 후보, P0 차감 |
| 같은 .mat | TV50 | kW, spindle motor power feedback, 250 Hz | TV51과 별도 비교; 1000배 단위 환산만으로 경계 동일성 확정 금지 |
| 같은 .mat | TV2_S, CV3_S | N·m, A RMS; 250 Hz | 토크-속도 비교/전류 보조 채널 |
| 같은 .mat | F_x, F_y, F_z | N, Kistler 9139AA, 50 kHz | 독립 힘 기준 |
| 같은 .mat | vibration, AE | g, V; 50 kHz / 1 MHz | 모델 범위 이탈 표지 후보 |
| signals_sync.csv | 기준 신호, start/end, peak 등 | 인덱스 및 관련 값 | 동기화/구간 재현 |
| signals_stats.csv | metadata 및 통계 특징 | 67×228, 세미콜론 구분 | 그룹 정의 및 품질 점검; 평균 W 대신 RMS/특징을 쓰지 않음 |
| VB images | 마모 사진 및 주석 | VB mm | 마모 상태 층화 |

위 데이터 딕셔너리, Fig. 9(동기화 전후 TV50와 힘), Fig. 10(폴더), Tables 3, 6, 7: https://doi.org/10.1038/s41597-025-05168-5 ; README https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6926/MU-TCM_Readme.txt?isAllowed=y&sequence=5 . 논문이 제시한 파일명 예는 Insert2Edge1_Vc200.0_fz0.2_ap1.5_VB0.125_Rep1.mat 이다. 원시 절삭별 W와 J 수치는 파일을 읽지 않았으므로 not found. Fig. 9는 파형 위치 안내이며 픽셀에서 숫자를 읽은 결과를 원시 표로 재구성하지 않는다.

### 2.4 기기 불확도와 저자가 밝힌 데이터 결함

[확립] Kistler 9139AA 3축 동력계와 Kistler 5223 증폭기를 사용했다. Table 3의 힘 범위 ±20,000 N, TV50 표기 ±100 kW, TV51 ±2147×10^6 W 등은 표시된 채널 범위이지 정확도나 실제 관측 극값이 아니다. 특히 TV51의 매우 큰 표기 범위를 전력계 성능 또는 물리적 기계용량으로 해석하면 안 된다. 출처: https://www.nature.com/articles/s41597-025-05168-5.pdf (Table 3, Methods).

[확립] 내부·외부 데이터 자동 동기화에 실패했고, 외부 신호가 첫 반복에서 빠진 실험 4개가 있었다. AE의 지연도 발생하여 저자들은 피크를 수동 정렬했다. SREAL과 Fz를 기준 신호로 삼았으며 완전 접촉 이후의 피크를 이용한다. 원문 Fig. 9와 Technical Validation: https://doi.org/10.1038/s41597-025-05168-5 . 이 때문에 동기화된 배열에서 공구 최초 접촉 시각이 정확히 보존된다는 가정은 위험하다. trim 된 구간을 원래 절삭 전체로 간주하지 않는다.

[조건부] 내부 TV51의 실제 전기적 측정 경계, 모터/드라이브 교정 성적서, 전력계·힘 계측의 절삭별 확장불확도, 독립 전후 질량/체적의 수치 및 불확도, 온도별 무부하 맵: not found. 신호 품질에 대한 저자 validation은 절대 W 및 mm³의 불확도 검증과 다르다. 동일 RPM 공회전이 원시 배열에 충분히 남아 있는지 아직 확인하지 않았다.

[제안] 첫 분석은 small_subset로 파일 읽기·단위·동기화·마모별 분리만 검증하고, 전력 값 미열람 상태에서 full_dataset의 테스트 그룹을 별도 봉인한다. 작은 subset은 주철 dry와 스테인리스 MQL이 함께 변하므로 재료 차이와 냉각 효과를 분리하는 실험으로 쓰지 않는다. 고정 a_p와 a_e 때문에 깊이/폭 일반화는 별도 JUST_CAS 자료로 점검한다.

## 3. 핵심 데이터셋 2 — JUST_CAS_milling, 날끝 효과의 독립 검증

G. Li, H. Zheng, S. Xu et al. (2024), Multi-Sensor monitoring dataset for milling process with varied parameters and materials, Data in Brief 55, 110703. https://doi.org/10.1016/j.dib.2024.110703 ; 본문 및 Tables 1–6 https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ . 공개 데이터 Mendeley v1 https://data.mendeley.com/datasets/8jk3kyxmbn/1 ; DOI https://doi.org/10.17632/8jk3kyxmbn.1 ; CC BY 4.0. Mendeley 저자는 杨磊로 기재되며 논문 저자와 저장소 contributor를 구별한다.

### 3.1 취득 방법과 크기

[확립] 각 절삭의 XLSX 파일, 115개 실험(4그룹×25 + 15 슬롯). 안정 구간의 50,000 샘플을 각 파일에 남긴다. 50 kHz이므로 nominal 1 s 분량, 115×50,000=5,750,000개 시간 행으로 계산된다(원시 파일을 실제 계수한 값 아님). 한 행 10개 신호 열: Fx/Fy/Fz N, Vx/Vy/Vz g, SN Pa, I_U/I_V/I_W A. 파일명 G1_01.xlsx 등과 슬롯용 M_7030_x, M_45_x. 공개 목록의 G1 파일 예는 약 3.6–3.7 MB/개이며 전체 바이트와 해시 실측 not found. 다운로드 페이지: https://data.mendeley.com/datasets/8jk3kyxmbn/1 ; 원문 Data Description: https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ .

[확립] DX-650, SECO 직경 6 mm 4날 경질합금, helix 48°, 건식 하향 밀링; Kistler 9129AA 동력계, CPL8100B 전류 프로브, Yokogawa DL950 등. 네 그룹 a_p 및 a_e 각 1.2, 1.4, 1.6, 1.8, 2.0 mm. G1은 5000 rpm, 800 mm/min, Al 7030. 출처 Table 4/6: https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ .

### 3.2 계수 보정 전용 절삭과 활용

| 소재 | n [rpm] | a_p/a_e [mm] | f_z [mm/tooth] | nominal q 범위 [mm³/s] | 출처 |
|---|---:|---|---|---:|---|
| Al 7030 | 5000 | 1/6 | 0.020, 0.030, 0.040, 0.050, 0.060, 0.070, 0.080 | 40–160 | Table 5 https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ |
| CK45 | 5000 | 1/6 | 0.020, 0.025, 0.030, 0.035, 0.040, 0.045, 0.050, 0.055 | 40–110 | Table 5 https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ |

q 계산: a_p a_e n z f_z/60. 동일 rpm, 여러 f_z에서 힘의 절편과 기울기를 식별하기 좋은 구조이다. 모든 열은 명목 설정이다. 원자료 힘과 각 날 위상/방향을 사용하여 접선력으로 회귀한다. 계산된 계수 수치, covariance, 교정된 힘 계측 불확도, 실제 제거 체적 측정값은 not found(파일 재적합 미실행). 데이터는 전류만 보유하고 전압/유효전력 원자료를 제공한다고 확인되지 않았으므로 SEC_electric 절대값을 산출하지 않는다.

[제안] 15개 슬롯으로 M2의 K_tc, K_te 및 필요한 반경/축력 계수를 보정한 뒤 100개 폭/깊이 조건을 검증에 남긴다. G1과 같은 전체 그룹을 단위로 분리하여 동일 절삭의 50,000점을 50,000개의 독립 시험으로 세지 않는다. 주파수 5000/60 Hz의 회전 평균을 가능한 한 완전 회전에 걸쳐 계산한다(회전 위상 신호 부재시 초기 위상 민감도 분석). 힘 단위 및 좌표는 원문 Table 3, 식 (1)을 확인하고, 작업물에 작용하는 힘과 공구에 작용하는 힘의 부호를 구별한다.

### 3.3 결함 및 범위 이탈

저자들이 명시한 한계: 같은 공구를 모든 시험에 사용하여 후반 데이터에 마모 효과가 섞일 수 있고, CK45 G4에서 잡음이 더 강하다. 진입·이탈의 비정상 신호는 제거되어 있다. 원문 일부 설명에서 stainless-steel이라는 일반 표현도 나타나므로 강종은 Table 5의 CK45와 실제 파일 메타데이터에 근거해 확정한다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ . 따라서 이 자료로 air-cut 기준 전력, 진입/이탈, 가속, 최소 칩 두께 경계, 마모 독립 효과를 승인할 수 없다. 검증 가능한 물리량은 제한된 조건의 힘/명목 칩 기하 관계이다. 안정 구간만 통과하면 전체 공정에서도 정확하다고 주장하는 것은 금지한다.

## 4. 핵심 데이터셋 3 — C45E 선삭의 100개 힘 계측과 재현 노트북

V. Mitrović, M. Trifunović, P. Janković et al. (2025), Dataset for exploring relation between sound and cutting forces components in longitudinal turning of C45E steel, Data in Brief 62, 112051. https://doi.org/10.1016/j.dib.2025.112051 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12493221/ . 데이터 v1 https://doi.org/10.17632/y89s8vn8r4.1 ; 다운로드 https://data.mendeley.com/datasets/y89s8vn8r4/1 ; 2026-10-08 v2 https://data.mendeley.com/datasets/y89s8vn8r4/2 ; v1 CC BY 4.0. v2의 실제 파일·라이선스 텍스트는 다시 확인 후 사용한다. 코드 별도 라이선스는 not found; 데이터 레코드의 라이선스와 코드 재배포 가능성을 따로 검토한다.

### 4.1 실험과 파일

C45E, POTISJE PA-C 30, CORUN PCLNR 3225P 12, Pramet CNMG 120408E-NF, Kistler 9265A 동력계(9441 홀더, 5007 증폭기), Tascam DR-05 음향 96 kHz/24 bit. v_c=160, 180, 219, 248 m/min; a_p=0.80, 1.35, 1.90, 2.45, 3.00 mm; f_n=0.142, 0.178, 0.214, 0.249, 0.285 mm/rev. 4×5×5=100개 시험. v1의 파일 구조:

| 경로 | 크기/관측량 | 용도 |
|---|---|---|
| raw_data/forces/forces_NNN.csv | 100개 파일, time [s], Ft/Fr/Fa [N] | 접선력 원자료 및 절삭 구간 |
| raw_data/sound/ | 100개 WAV | 음향 보조 |
| raw_data/sound_segments/ | 100개 안정 1 s WAV | 정상 구간 특징 |
| datasets/cutting_parameters.csv | 100개 시험 조합 | 입력 join key |
| datasets/force_features.csv | 시험별 반올림 median Ft/Fr/Fa [N] | 빠른 회귀 준비; 평균 동력 정답으로 바로 사용 금지 |
| notebooks/feature_extraction_forces.ipynb 및 feature_extraction_sound.ipynb | 원시값→특징 재현 코드 | 동일 전처리 재현 |

근거: 원문 Data Description, Fig. 1, https://pmc.ncbi.nlm.nih.gov/articles/PMC12493221/ 및 https://data.mendeley.com/datasets/y89s8vn8r4/1 . v2 설명에서 roughness 정보가 추가되고 sound 폴더명이 바뀌며 cutting_parameters.csv에 experiment 열이 추가되었다고 한다: https://data.mendeley.com/datasets/y89s8vn8r4/2 . 버전 혼용 금지. 실제 파일 바이트/행 수 및 전체 교정 성적서 not found.

### 4.2 기계적 SEC 계산과 범위

[정의/유도] 접선력 실측 Ft, 원주속도 v_c의 곱으로 spindle cutting mechanical power를 계산한다.

$$
P_c=F_t v_c/60,\qquad
e_c=\frac{P_c}{q_{\rm nom}}\simeq\frac{F_t}{1000a_p f_n}.
$$

F_t [N], v_c [m/min], P_c [W], q [mm³/s], e_c [J/mm³]. 동력계 신호에서 안정 시간 평균을 구하고 v_c가 일정하지 않으면 곱을 먼저 적분한다. 대표 시험 v_c=219 m/min, a_p=1.90 mm, f_n=0.214 mm/rev일 때 명목 q=1484.09 mm³/s(위 식의 산술), 기계적 전력=3.65×Ft W. 따라서 예측 비교에 별도 전력계가 없어도 접선력→기계 동력은 구할 수 있다. 이는 독립적인 힘 계측을 이용한 **유도 관측량**이지 독립 전기측 실측 W가 아니다. 출처는 위 시험 레코드와 Sandvik 선삭 공식 https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/services/metal-cutting-e-learning/formulas-and-definitions/formulas-and-definitions-for-turning-metric-enu.pdf .

실측 계수 범위 및 전기 SEC 범위: not found(이번 조사에서 force_features.csv 파일 수치 적합 미실행). [확립] 원 저자는 가장 거친 조합(v_c=248 m/min, a_p=3 mm)의 5개 시험에서 과도한 진동을 관찰했고 진동 센서는 기록하지 않았다고 한다. 실험실 음향 조건 및 균질 소재에도 한계가 있다. 원문 Limitations: https://pmc.ncbi.nlm.nih.gov/articles/PMC12493221/ . 해당 5개는 실패 사례 그룹으로 별도 보관하고 일반 정상 절삭 회귀에 섞지 않는다. 마모·형상·윤활 또는 다른 재료를 이 100개에서 독립적으로 식별한다는 근거는 not found.

## 5. 추가 실측 데이터·대회 및 적합성

### 5.1 전력 또는 기계 상태를 포함하는 후보

| 자료(원저자/연도/venue) | 얻는 법·크기·라이선스 | 검증 가능 / 불가능 및 결함 |
|---|---|---|
| Pratap, Vi, Lee, Sardana, Hsiung & Kao (2024), Int J Adv Manuf Technol 135:915–938, https://doi.org/10.1007/s00170-024-14477-9 | Mendeley v1 https://data.mendeley.com/datasets/4m9n7zzvwk/1 ; CC BY 4.0; modified Kakino path, Kakino_ap1–5, NC Program, ADT_Result, 실제 영상/가상 시뮬레이션. 총 바이트/행 not found. | 깊이별 속도·이송 변화와 경로 검증 후보. 데이터 폴더 이름의 깊이 숫자는 단위/실제 절입 정의를 원자료에서 확인. 공개 초록은 계산 전력과 실험 전력 차이가 크다는 점을 언급. 전문 접근 제한으로 전력 경계, idle, 원시 칼럼, 계측 불확도 및 독립 체적 not found. ADT 예측을 실측 정답으로 혼용 금지. |
| Brillinger et al. (2025), Data in Brief 61:111814, https://doi.org/10.1016/j.dib.2025.111814 | 기존 보고서 자료. v2 https://data.mendeley.com/datasets/gtvvwmz7r7/2 ; CC BY 4.0. 4형상×Al/PLA, 500 Hz JSON, NC, 형상. 실제 파일 총크기 not found. | NC/실제 위치 기반 제거량 및 전력 재생. Raw Datasets에 토크/전류/전력/속도 배열 제공 설명: https://pmc.ncbi.nlm.nih.gov/articles/PMC12269468/ . 독립 체적·전력 경계·교정 not found. ABS/강재 등으로 전이 금지. |
| Brillinger & Wuwer (2021), Energy consumption for a CNC machining process, Mendeley Data | https://data.mendeley.com/datasets/7cghj7fffp ; NLM catalog https://datasetcatalog.nlm.nih.gov/dataset?q=0001392240 (CC BY 4.0). raw NCU, NC 명령과 대응 에너지 자료 설명. 파일 바이트/행 not found. | NC 명령 정렬 후보. 저장소 직접 접근 실패, NLM의 원자료 메타데이터만 확인. 전력 경계·실측 체적 not found. 별도 장비/시험임이 확인되기 전 2025 자료의 독립 홀드아웃으로 주장하지 않음. |
| Kim, Sim, Li, Mostafiz, Van Meter, Jun, Bertino & Shakouri (2026), Scientific Data 13:945, MSM, https://doi.org/10.1038/s41597-026-07255-7 | https://doi.org/10.34740/kaggle/ds/8392825 ; CC BY 4.0. 2대 실험실 CNC와 1대 산업 CNC, MTConnect CSV 및 음향/진동/label.csv. 총 용량 및 파일 실측 not found. | 정상/즉시 중단 이상/결함 공구 라벨, 전체 장비 전력과 운전상태 검증. 실험실 AcuVim CL + 3 CT가 주 전원선에 설치되어 watt/energy 채널은 **전체 장비**의 W/kWh. 약 1 s 실제 센서 갱신(0.1 s 조회와 다름). 산업 tmf_vf10은 첫 전원선 전류만 10 s 주기. 스핀들 전력·독립 제거량 not found. Fig. 2–5, 11 및 Table 1/3 원문. |
| Piecuch & Żabiński (2025), Scientific Data 12:650, https://doi.org/10.1038/s41597-025-04923-y | Figshare https://doi.org/10.6084/m9.figshare.28589216 ; 14 공구, 968 cycles, 20 계측 채널+2 시간 열, raw 및 aggregated. 데이터 파일 총크기 및 데이터 라이선스 별도 확인 not found; 논문 CC BY 4.0. | 42CrMo4 마모/전류/진동의 장기 상태 검증. 첫 사이클 파손 P114_F01_C1을 outlier로 판단했지만 데이터에 유지. 전류로 전기 W 계산 금지. 공구 단위 분할. |
| Langenhorst & Sölter (2026), Workpiece temperature fields and process force data in turning operations..., Zenodo v2 | https://zenodo.org/records/21708426 ; upload.zip 74.4 MB, md5 5a289fcbce0010de3c54ad92de8136d2. 상세 라이선스/개별 시험 수/열·힘 계측 불확도 not found. | 선삭에서 강/Al의 힘 및 온도장으로 열분배 후속 모델 후보. 기록의 파일 메타데이터 확인, 압축 내용 미확인. 전력·제거 체적 정답으로 승격하지 않음. |

위 표는 공개된 각 원자료 기록 또는 저자 논문에서 확인한 항목만 적었다. 논문 라이선스와 데이터 라이선스가 다른 경우 명시적으로 구분했다.

### 5.2 NIST 독립 동력계 데이터 — 범위 이탈 검증

NIST (2023/2024), Cutting Force Monitoring Experiment 01/02, 기관 데이터 릴리스. https://catalog.data.gov/dataset/cutting-force-monitoring-experiment-01 ; https://catalog.data.gov/dataset/cutting-force-monitoring-experiment-02-e2dba ; https://data.nist.gov/od/id/mds2-3023 ; https://data.nist.gov/od/id/mds2-3121 . 두 레코드 모두 라이선스 https://www.nist.gov/open/license 를 지정한다. 각각 7개 배포 리소스(Configurations, Cutting data, FTF data, Impact data, Pictures and Videos, README, Simulated cutting data). 총 바이트/절삭 개수/기기 불확도는 이번 메타데이터 조회에서 not found.

직접 파일 위치:
- Exp01 https://data.nist.gov/od/ds/mds2-3023/Cutting%20data.zip ; https://data.nist.gov/od/ds/mds2-3023/README.pdf .
- Exp02 https://data.nist.gov/od/ds/mds2-3121/Cutting%20data.zip ; https://data.nist.gov/od/ds/mds2-3121/README.pdf .

[확립] 가공 전 계측 구성으로 회전 중 가진 및 진동을 기록하고, 절삭 중에는 독립 테이블 동력계와 가속도계를 사용한 실험이다(위 NIST 설명). [제안] 관측된 힘과 가상 힘을 분리하여 힘 모델의 교차 확인 및 진동→힘 추정의 실패 검증에 사용한다. Simulated cutting data ZIP은 정답 분류 S, Cutting data ZIP은 실측 C로 태깅한다. 서로 다른 실험의 시나리오·재료·공구·설비 동일 여부를 README에서 확인한 후 분할한다. spindle-only W와 독립 제거량을 제공한다고 이번 조사에서 확인되지 않았다.

### 5.3 NASA Milling Wear 및 PHM 2010 경진대회: 유용한 음성 대조군

Agogino & Goebel (2007), BEST Lab UC Berkeley, NASA Ames Prognostics Data Repository, Milling Data Set. 원기관 https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ ; 다운로드 https://data.nasa.gov/docs/legacy/mill.zip ; 공식 카탈로그 https://data.nasa.gov/dataset/milling-wear . 카탈로그 라이선스 링크 https://www.usa.gov/government-works ; 대학 기여 자료의 실제 재배포 권리 범위는 별도 확인. MU 논문 Table 1의 비교 수치 16 cases, 167 cuts, 250 Hz, AC/DC 전류와 진동/AE, 두 깊이·이송의 조합은 https://doi.org/10.1038/s41597-025-05168-5 에서 확인했다. 압축 크기는 not found. NASA 공식 자료 설명의 목적은 insert VB 마모이다. 실측 전기 유효전력 W, 전압과 역률, 절삭별 제거 체적은 not found. 이 자료로 W 예측 성능 순위를 매기면 관측량이 바뀐다.

PHM Society (2010), 2010 PHM Society Conference Data Challenge: https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/ . 공식 페이지에서 cutter#1–6 아카이브 및 원 경기 규칙 제공. c1/c4/c6 훈련, c2/c3/c5 시험; 기록당 약 800 MB, 훈련 기록은 각각 약 300개 절삭 파일, 열은 3방향 힘 N, 3방향 진동 g, AE-RMS V. n=10400 rpm, feed=1555 mm/min, radial depth=0.125 mm, axial depth=0.2 mm, 50 kHz/channel. wear 라벨 단위 10^-3 mm. 주최자는 c3.zip에 wear 파일이 포함된 이전 배포본은 그 wear 파일이 틀렸다고 공지했다. 다운로드의 현재 실제 동작, 데이터 재배포 라이선스는 not found; 대회 무료 열람과 오픈 데이터 라이선스를 혼동하지 않는다.

[제안] PHM의 공구 전체 holdout 구조만 채택한다. 절삭률 nominal q=0.125×0.2×1555/60≈0.648 mm³/s(공식 설정에서 계산). 고정된 이송과 속도 때문에 일정 SEC 대 칩 두께 효과의 식별에는 부적합하며, 마모에 따른 힘 변화 및 모델 범위 이탈 테스트에 적합하다. 도전 과제의 원래 목표는 RUL이지 W가 아니다. 원래 경기 점수/리더보드의 우수 모델을 M106 전력 예측 성능으로 해석하지 않는다. 증분 스핀들 W·독립 체적·교정 불확도를 평가하는 같은 목적의 공개 대회는 not found.

## 6. 오픈소스/모의 벤치마크: 기하·회전 평균·실패 감지에만 사용

| 도구/자료 | 취득·라이선스·규모 | 검증 대상 / 한계 |
|---|---|---|
| CAMotics, Cauldron Development 및 기여자 | https://github.com/CauldronDevelopmentLLC/CAMotics ; GPL-2.0 계열 표기(COPYING/LICENSE 확인), examples/tests/src. 공개 3축 G-code simulator. 고정 릴리스 파일 크기·실행 테스트 수 not found. | 독립 구현으로 공구경로, 가공 전후 stock, 중복 제거 검사. 기하 해상도 수렴 테스트 필요. 스핀들 W/힘 계수/실제 치수 정답 아님. |
| Cutsim, A. E. Wallin 및 기여자 | https://github.com/aewallin/cutsim ; GPL-3.0, CMake, examples/ngc/src, README의 octree stock/tool volume 및 isosurface 설명. 저장소 바이트 not found. | 제거/추가 기하 실험용. 개발자가 매우 실험적인 코드라고 명시, 구형 GUI 의존성. 실제 가공 정확도·전력 검증 없음. |
| OpenCAMLib, Wallin 및 기여자 | https://github.com/aewallin/opencamlib ; https://pypi.org/project/opencamlib/ ; README는 2018년 8월 이후 LGPL이라고 표기. 버전별 COPYING 확인. C++/Python/Node.js, precompiled. 파일 크기 not found. | drop-cutter/push-cutter 및 원통/볼/토러스/테이퍼 등 공구 기하. toolpath 계산 라이브러리이지 절삭 전력 또는 시간별 제거 체적의 완성된 솔버가 아님. |
| MU-TCM 처리 코드 | https://github.com/spartanjoax/MU-TCM ; https://zenodo.org/records/14055658 (v1.1, 33.4 kB, AGPL-3.0-only) ; https://zenodo.org/records/15074138 (v1.2, 33.4 kB). Python 3.11. | Signal_sync.py, Signal_feature_extraction.py, Signal_evaluator.py. 수동 정렬과 feature 계산의 재현. 물리 파라미터 정확도와 절삭 전력 모델 검증은 추가 작업. |
| Digital Machining Database, Schmitz, Zameroski & Gomez (2026), Manufacturing Letters 49 Suppl. 548–554 (NAMRC54), https://doi.org/10.1016/j.mfglet.2026.07.065 | 원 Kaggle https://www.kaggle.com/datasets/tonylschmitz/digital-machining-database ; 허가받은 mirror https://huggingface.co/datasets/gomezmfg/digital-machining-database (v17, 155 datasets/49,806 files/약 60 GB, CC BY-ND 4.0). 작성자 plotting notebook https://www.kaggle.com/code/tonylschmitz/notebook-to-load-and-plot-stability-data (Apache-2.0). | 공구/공작물 변위·속도·가속도, 힘, 안정성 경계의 **모의** 데이터. 1–60 고유 입력, 61–90 및 91–120은 앞 조합에 1%/5% 잡음, 126–155는 앞 조합의 장시간 버전. 분할시 같은 원 시나리오의 파생 데이터를 묶는다. CC BY-ND는 수정 데이터의 배포를 제한; 원본 참조와 별도 파생 결과 정책 검토. 실험 W, 실제 체적, 기기 교정과 무관. |
| Roman & Myhovych (2026), FEM-Based Cutting-Force Dataset for End Milling of AL6061 Aluminum Alloy | https://zenodo.org/records/21128248 ; 11 numerical cases, CSV/Excel/geometry/FEM notes/processing script. a_e 0.3/0.6/0.9/1.5 mm, n 4000/6000/8000 rpm, a_p=10 mm, v_f=1500 mm/min. 라이선스 및 바이트 확인 not found. | 전산 모델 간 힘 비교, 형식/기하 회귀. FEM 출력이지 실제 계측 데이터가 아님. 11개 조합에서 실험 범위/오차/전기 SEC를 승인하지 않음. |

도구의 실행 및 저장소 바이너리 검증은 하지 않았다. 라이선스 본문과 종속성은 채택 시 pin된 버전에서 재확인한다. 공개 기하 코드와 데이터 정답을 서로 독립으로 유지한다. 특정 프로그램이 스핀들 전체 에너지까지 예측한다는 확인은 not found.

### 6.1 기하 재현용 합성 benchmark instance (본 보고서 자체 제안)

원통형 평엔드밀, 일정한 직선 슬롯/포켓, 시작 stock을 명시한 단순 경우를 만든다. 해석식으로 정확히 정의한 제거 영역 (A)와 외부 기하 솔버 (B), 우리 CAD 엔진 (C)을 분리 비교한다. 절삭 진입/이탈은 별도 기하로 나누고, 일정 단면 절삭만 다음 수치에 포함한다.

- 입력: a_p=1 mm, a_e=6 mm, v_f=600 mm/min, 일정 절삭길이 L=20 mm. 시간=2 s, q=60 mm³/s, V=120 mm³. 이 수치는 저자가 만든 단위 시험이며 실험 자료가 아니다.
- 동일 스윕을 두 번째 실행하면 V_new=0이어야 한다(이미 제거된 영역을 제외).
- M0의 합성 계수 e=2 J/mm³를 가정하면 첫 패스 ΔP=120 W, E=240 J; 두 번째 비접촉 패스 ΔP=0, SEC=NA. 이 값은 구현 테스트용이며 실제 금속 계수가 아니다.
- 체적 수렴: 기하 해상도 ℓ, ℓ/2, ℓ/4 각각에서 $r_V=V_{\rm geometry}-120$ [mm³]를 기록. 실제 CAD/voxel 방식의 오차 허용치는 사용자 요구에서 별도 지정.
- 구간 Δt=2 s 단일, 1+1 s, 이벤트 기반 서브스텝으로 나누어 같은 결과를 확인한다. 중간 저장/복원 후 잔존 stock과 에너지 장부의 동일성도 본다.

기하 근거: Sandvik MRR 정의 https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling ; 외부 비교 구현 https://github.com/CauldronDevelopmentLLC/CAMotics ; https://github.com/aewallin/cutsim . 이 테스트가 맞아도 실제 금속의 SEC 또는 장비 효율을 검증한 것은 아니다.

## 7. 축약 모델의 식별 방법과 계수 범위 (b), (c)

### 7.1 모델의 동일한 입력과 서로 다른 정답

기존 보고서의 표준 참조/고전식은 반복하지 않고, 데이터로 검증하는 형태만 정리한다.

[통상] M0: $\Delta P_{\rm el}=e_\Delta q$. 전기측 e_Δ [J/mm³]는 동일 경계의 공회전 차감 W와 q로 적합한다. 기계측 힘 데이터만 있으면 $P_c=e_c q$의 e_c를 적합하며 e_Δ라고 부르지 않는다.

[통상] M1: Kienzle 칩 두께 크기 효과. $F_t=b h k_{c1.1}(h/h_0)^{-m_c}$; $h_0=1$ mm, $k_{c1.1}$ [N/mm²], $m_c$ 무차원, h,b [mm]. $P_c=F_t v_c/60$ [W]. 일정 h에서 $e_c=k_{c1.1}(h/h_0)^{-m_c}/1000$ [J/mm³]. 원전의 공개 재검증 근거 Klippel et al. (2024), Int J Adv Manuf Technol 135:2871–2908, 식 8–11, https://doi.org/10.1007/s00170-024-14597-2 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ . $h\to0^+$에서 SEC 발산은 외삽 위험이다. 무부하 극한과 긁힘/최소 칩 형성은 별도 상태.

[통상] M2: 날끝 항을 포함한 힘 모델 $F_t=b(K_{tc}h+K_{te})$. K_tc [N/mm²], K_te [N/mm]. 각 날 각도에 따라 순간 힘을 더한다. 직선 90°날, 일정 폭, z날, 반경 R=D/2, v=π D n/60 [mm/s], h(φ)=f_z sinφ [mm], I=맞물림 각도 [rad]일 때 회전 평균

$$
\overline P_c=\frac{z a_p v}{2\pi\,1000}\int_I(K_{tc}h(\phi)+K_{te})\,d\phi,\quad
\overline q=\frac{z a_p v}{2\pi}\int_Ih(\phi)\,d\phi.
$$

그러므로 $\overline P_c=A\overline q+B R_e$, $A=K_{tc}/1000$ [J/mm³], $B=K_{te}$ [N/mm], $R_e=z a_p v|I|/(2\pi\,1000)$ [mm²/s ÷ 1000; N·mm/s를 W로 환산하는 계수 포함]. 전단+날끝은 하나의 힘 모델이며 M1의 동력에 추가로 더하지 않는다. 기계측 $P_c$를 전기측으로 옮길 때 $g_{\rm spindle}(P_c,n,T)$ 또는 제한된 조건의 $P_c/\eta_\Delta$는 별도 보정해야 한다. 근거: Janota et al. (2022), Machines 10:1095, https://doi.org/10.3390/machines10111095 ; Cornelius, Karandikar & Schmitz (2024), npj Advanced Manufacturing 1:11, https://doi.org/10.1038/s44334-024-00011-y .

### 7.2 이미 보고된 계수와 신규 자료의 독립 측정 설계

기존 보고서의 수치를 그대로 범용 상수로 등록하지 않는다. 아래는 비교 대상 앵커이며 새 자료의 회귀 결과는 아니다.

| 계수 | 기존 공개 실험에서 보고된 범위/조건 | 신규 자료로 반증할 항목 |
|---|---|---|
| Kienzle k_c1.1, m_c | Klippel Tables 19–20: Ti6Al4V 662–1299 N/mm², 0.21–0.41 (11–500 m/min), Ck45 1368–1935 N/mm², 0.17–0.51 (10–450 m/min); 건식 준직교, 설정 조합별 계수. https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ | C45E 선삭 별도 공구·조건에서 h/f 변화와 속도 효과를 보되 강종이 같다는 가정 금지. https://doi.org/10.17632/y89s8vn8r4.1 |
| K_tc, K_te | Cornelius Table 6 독립 동력계 기준 2278 N/mm², 30.0 N/mm, 특정 12 mm 4날 공구와 시험 소재. https://doi.org/10.1038/s44334-024-00011-y | JUST_CAS 15 슬롯의 다른 2소재/6 mm 공구로 계수를 독립 식별하고 다른 100개 절삭으로 검증. https://doi.org/10.17632/8jk3kyxmbn.1 |
| e_Δ, 전달 보정 | Janota et al. (2022) 두 장비에 보정 배율 1.05, 1.32 보고. https://doi.org/10.3390/machines10111095 | MU의 TV50/TV51/토크와 독립 힘의 서로 다른 경계 비교. https://doi.org/10.48764/3hdp-gf23 |
| M106 모든 소재의 SEC 상수 또는 h_min | not found | 동일 재료/공구/마모별 실험에서만 사용. PHM/PIECUCH의 마모 기록은 별도 상태 시험. |

범위의 최솟값과 최댓값은 열별 값이지 모든 조합을 허용하는 범위나 불확도 구간이 아니다. 신규 자료 자체의 계수 숫자 및 표준오차는 not found(재적합하지 않음).

### 7.3 모델 간 판별력과 계산 절차

[제안] 각 독립 절삭 j에서 평균 접선력/전력/명목 제거율을 동일 시간창으로 계산한다. 로그 변환 기반 M1 초기 적합:

$$
y_j=\ln\left(\frac{F_{t,j}/(b_jh_j)}{k_*}\right),\qquad x_j=\ln(h_j/h_0),\qquad y_j=\beta_0-m_c x_j+\epsilon_j,\qquad k_{c1.1}=k_*e^{\beta_0}.
$$

k_*는 단위 없는 로그를 만들기 위한 1 N/mm² 기준, ε는 무차원 잔차. h,b,F_t>0인 안정 구간만 사용. 로그 잔차의 최소제곱은 원래 W의 최소제곱과 다르므로 최종 평가는 원래 단위로 한다. 접촉각이 바뀌는 밀링에서 평균 h를 그냥 멱법칙에 대입하지 말고 회전 평균식 사용. M2의 각 날 방향 및 위상 추정이 불가능하면 full-slot의 평균 힘 방정식을 사용하되 절삭좌표와 반경/축 계수를 함께 고려한다.

전기측 M0의 가중 원점회귀 $\hat e=\sum_j w_j q_j\Delta P_j/\sum_j w_j q_j^2$. w_j는 예를 들어 독립적으로 산정된 역분산이며 모든 시험의 분산이 같다는 가정이면 동일 가중. 관측된 q의 오차가 크면 입력 불확도 반영 회귀로 바꾼다.

M2의 두 설명변수 (q,R_e)가 비례하는 데이터에서는 A,B가 식별되지 않는다. JUST_CAS처럼 고정 속도/깊이에서 feed를 바꾸는 자료가 유용한 이유이다. MU는 깊이/폭을 변화시키지 않으므로 그 변수가 전력에 주는 일반 효과를 단독 검증하지 못한다. 마모와 실험 순서, 재료와 냉각의 교락도 확인한다. 예를 들어 동일 소재 동일 n에서 다른 f를 비교하면 R_e가 동일하고 q가 변하므로 M0/M2의 구분이 가능하지만, VB가 달라지면 마모 층화 또는 별도 항이 필요하다. 근거 실험 설계: https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ ; https://doi.org/10.1038/s41597-025-05168-5 .

운영 범위 밖: 공구 형상/유효 날수 변경, 최소 칩 두께 영역, 가속·이탈, 공구 마모, 채터, 냉각 변경, 과부하. 각 자료가 가진 실제 실패 사례를 사용하여 out_of_domain 플래그를 검증한다. 모든 소재의 공통 실패 임계값은 not found. 특히 모델이 잘 맞는 평균 힘과 맞지 않는 피크/채터를 구분한다.

## 8. 공개 전력-체적 짝의 구체적 취득/재생 프로토콜 (d)

### 8.1 실제 데이터에서 읽어야 할 것

| 필수 증거 | 우선 공개 자료의 정확한 위치 | 상태 |
|---|---|---|
| 정상 절삭과 진입 전 스핀들 전력 W | MU .mat의 TV51/TV50; 논문 Fig. 9 및 Table 6 https://doi.org/10.1038/s41597-025-05168-5 | 공개 원자료 후보, 실제 배열 미열람 |
| 실제 RPM, feed, 위치 | MU .mat SREAL/FREAL/POS; https://doi.org/10.48764/3hdp-gf23 | 필드 확인, 실제 시간 이력 not found |
| 기하와 가공 NC | Brillinger raw JSON 및 geometry/NC folders https://doi.org/10.17632/gtvvwmz7r7.2 ; Pratap NC Program https://doi.org/10.17632/4m9n7zzvwk.1 | 파일 목록/설명 확인, 실제 경로와 전력 정렬 미실행 |
| 독립 힘 N | MU Kistler, JUST_CAS XLSX, C45E forces_NNN.csv | 계측/정의 확인, 원시 수치 계산 미실행 |
| 절삭별 증분 W 공개 수치표 | 기존 Cornelius Table 5/7 https://doi.org/10.1038/s44334-024-00011-y | 기존 보고서에 이미 10개 절삭의 수치 확인; 이번에 Zenodo 원시 저장소 https://doi.org/10.5281/zenodo.13381781 재접근도 실패 |
| 실제 독립 제거 V_meas와 교정불확도 | 해당 실험의 질량차, 치수 또는 형상 계측 원자료 | not found |
| 스핀들 전력 교정 성적서, 계측시각 불확도 | MU/Pratap/Brillinger/Cornelius 각 기록 | not found(기기명/채널 범위나 저자 추정 잡음을 교정불확도로 대체하지 않음) |

결론: 공개 전력 배열의 접근 경로와 동일 실험의 가공 설정·위치 배열까지 찾았다. 그러나 본 보고서에서 실제 파일을 읽어 얻은 절삭별 전력 수치와 독립 실측 체적의 완성된 raw pair는 not found. 공개 데이터셋의 존재만으로 검증 완료 판정하지 않는다.

### 8.2 소스-측정-모델 데이터의 재현성

[제안] 데이터셋별 manifest는 dataset DOI, version, licence, download URL, retrieved_at, archive SHA-256, member file hashes, experiment_id, material/tool/edge_id, conditions, measurement boundary, units, raw timestamps, missing channels, transformations/version, calibration certificate URI, uncertainty, exclusion_reason, split_role을 담는다. 해시는 다운로드 후 계산하는 값이며 이 보고서가 아직 산출한 값은 아니다. 원자료를 외부 링크로 보관하고 AGPL/GPL 코드 및 ND 데이터는 프로젝트 배포 권리와 분리 검토한다.

동기화는 다음 순서를 고정한다.
1. MAT/CSV/XLSX의 signal name과 unit을 공식 딕셔너리와 대조한다.
2. 실제 시간 또는 명시된 샘플 주기로 타임스탬프를 생성하되, 누락/중복/clock offset을 검사한다. MU의 signals_sync.csv, 원래 unsynchronised 배열 및 synced 배열 양쪽을 보존한다.
3. 입력 경로 및 실제 위치로 contact 창을 정하고, 출력 전력으로 정한 경계를 다시 평가 입력으로 사용하지 않는다. 힘을 사용하여 경계를 정하는 경우 보조 관측 사용임을 명시하고 예측 입력에서 제외한다.
4. 동일 속도·상태에서 접촉 전후 기준 전력 P_0를 별도로 구한다. 공회전 구간 부족이면 idle_subtraction_unverified로 표시하고 total measured W와 ΔW를 혼합하지 않는다.
5. 물리적 시간창에서 적분하여 틱에 배분한다. 샘플 N개가 반드시 동일 Δt를 가진다고 가정하지 않는다. 절삭별 q와 V_nom을 계산하고 독립 V_meas 부재시 null로 둔다.
6. 힘/토크/전기 전력을 경계별 세 컬럼으로 남기고, 음의 차감 잡음은 원본에 그대로 남긴다. 기계적 절삭 동력의 음수 예측과 구별한다.

근거: MU 저자 sync workflow https://github.com/spartanjoax/MU-TCM ; https://doi.org/10.1038/s41597-025-05168-5 ; Brillinger 시간/NC 자료 https://doi.org/10.1016/j.dib.2025.111814 ; ISO 측정 기준 https://www.iso.org/standard/66354.html .

### 8.3 불확도의 수치 계약

[확립/유도] NIST TN1297 Appendix A https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty 에 따른 일차 전파. 절삭·공회전 평균에 대해

$$
u^2(\Delta P)=u^2(P_{\rm cut})+u^2(P_0)-2\,{\rm cov}(P_{\rm cut},P_0)
$$

u는 표준불확도 [W], cov 단위 W². E=ΣΔP_i Δt_i이면 시간오차를 별도 고려할 때 전력 공분산의 기여는 $\mathbf t^T\Sigma_P\mathbf t$ [J²]이다. $\mathbf t$는 Δt 벡터 [s], Σ_P는 전력 오차 공분산 [W²]. 각 샘플이 독립이라고 가정해 1/√N으로 줄이면 안 된다. 체적과 SEC는

$$
u^2(e)\simeq\frac{u^2(E)}{V^2}+\frac{E^2u^2(V)}{V^4}-\frac{2E\,{\rm cov}(E,V)}{V^3}.
$$

V>0, E [J], V [mm³], u(e) [J/mm³]. 교정 편향·센서 범위/정확도·반복 분산·샘플링/시간 경계·모델 구조 오차를 따로 기록한다. MU 내부 신호의 교정 불확도 수치 not found. 250 Hz와 50 kHz라는 샘플 주파수 자체를 W/N의 정확도로 해석하지 않는다. MSM의 1 s adapter 갱신과 0.1 s polling 차이는 https://doi.org/10.1038/s41597-026-07255-7 에 명시되어 있다.

## 9. 사전 봉인 홀드아웃 — 결과를 보지 않고 설계할 사례 (e)

### 9.1 H1: 실제 CNC 내부 스핀들 전력의 시간 이력 재생 (MU-TCM)

[제안] 데이터 선택을 출력 미열람 상태에서 문서화한다. 이 보고서는 논문과 파일명 설명만 읽었으며 실제 holdout 결과는 아직 읽지 않았다. 원 논문 자체의 tool wear correlation 등의 요약은 공개되어 있으므로 전체 자료가 역사적으로 비공개였다는 주장은 아니다. 동일 실험의 반복·공구 edge를 임의 점 단위로 분할하지 않는다.

- 테스트 조합: 주철 dry, v_c=200 m/min, D=80 mm, z=1, n_nom=795.77 rpm, f_nom=0.2 mm/rev, a_p=1.5 mm, a_e=58.4 mm(Table 2); 파일명 예 Insert2Edge1_Vc200.0_fz0.2_ap1.5_VB0.125_Rep1.mat (실제 파일 존재·재료·조건 일치 여부는 manifest 생성 시 검증). 같은 material/speed/feed 조건 전체와 그 파일이 속한 edge 그룹 전체를 테스트에 넣는다. 필요한 훈련 조건이 없어지면 계수 식별 불가로 보류한다. 훈련에는 주철의 나머지 조건 중 같은 경계와 상태의 독립 그룹만 사용한다. 모든 훈련/검증 그룹을 metadata로 미리 고정한다.
- 실제 input history: 해당 .mat 파일의 시간별 SREAL, FREAL, POS_S, POS_X/Y/Z, 도구/edge/VB, geometry ap/ae 및 선언된 lubrication. 동기화 원자료와 signals_sync.csv로 구간을 복원한다. TV51, TV50, 독립 힘 배열은 정답으로 분리하여 적합 후의 테스트 입력에 제공하지 않는다.
- t_0…t_1 공회전(원시 파일에 있으면 동일 상태 baseline), t_1…t_2 진입, t_2…t_3 완전 접촉, t_3…t_4 이탈, t_4…t_5 이후 공회전. 구체적인 시각 값은 not found. 기하 기반 또는 사전에 동결한 외부 이벤트 분할 규칙으로 산정. 전체 배열에 baseline이 없으면 별도 훈련 idle map만 쓰고 독립 idle 확인 전 ΔW 검증은 미결정.
- 명목 steady q=232.365 mm³/s, steady 이동속도 159.154 mm/min; 이 값은 Table 2로부터 계산한 입력 사전 점검값이며 실제 기록된 제거율이 아니다. 실제 접촉 구간에서 $V_{\rm nom}=\sum q_i\Delta t_i$; 측정 체적은 not found.
- 일차 출력: TV51와 같은 CNC 경계의 구간 평균 증분 W, 절삭 전체 증분 J; 이차 출력: 토크, TV50/독립 힘과 경계별 비교. 예측은 센서 W 입력 없이 생성한다. 테스트의 실제 W 및 오차 값 not found.
- 보조 고장 시험: ae=58.4/58.5 표기 불일치, 외부 신호가 빠진 절삭, 진입/이탈 누락을 플래그로 내보내야 한다. 강제 보간해 정확도 점수에 섞지 않는다.

원자료: https://doi.org/10.48764/3hdp-gf23 ; 논문 Table 2/3/6, Fig. 9, 파일명 예, 결측 기록 https://doi.org/10.1038/s41597-025-05168-5 . 이 시험은 동일 장비의 새로운 조건/edge 그룹에 대한 제한 검증이며 다른 공장 장비 또는 절대 전력 계량 검증이 아니다.

### 9.2 H2: 독립 접선력과 chip-size 모델의 홀드아웃 (C45E)

[제안] v_c=219 m/min 및 f_n=0.214 mm/rev가 동시에 성립하는 5개 a_p 조합 전체를 테스트로 고정하고 나머지 안정 조건에서 적합한다. 248 m/min, 3 mm의 다섯 조합은 실패/범위 이탈 별도 세트로 지정한다. 테스트 중 대표 a_p=1.90 mm에 대해 nominal q=1484.09 mm³/s, $P_c=3.65 F_t$ W. 실제 시계열 time/Ft는 forces_NNN.csv에 있고, 입력 조합 ID는 cutting_parameters.csv에서 찾는다. 파일명 NNN을 현재 숫자로 추측하지 않는다. V_nom은 안정 창 t_C를 사용해 적분한다. 예측 관측량은 접선력 N, 유도 기계적 W, 기계적 J/mm³. 전기 W는 not found. 적합 전 force 파일을 봉인하고, 원문 데이터의 100개 조합 전체와 별도 실패 조건을 manifest에 정의한다. 출처: https://data.mendeley.com/datasets/y89s8vn8r4/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12493221/ .

[제안] H1은 같은 장비의 전기측 재생, H2는 독립 힘/기계측 물리 검증이다. 서로 다른 장비·소재의 두 시험에서 얻은 계수와 효율을 단일 A급 검증으로 합쳐서는 안 된다. JUST_CAS의 15/100 슬롯-외부 조합 분리도 세 번째 보완 시험으로 사용한다.

### 9.3 H3: 독립 전력/체적 최종 시험 (새 실험 제안)

공개 자료에 없는 부분을 사내 실험으로 수집할 계획이다. 같은 설비, 공구, 소재 로트, 일정 RPM, 여러 feed에서 공회전-진입-정상-이탈-공회전 순서의 실제 시계열을 기록한다. 각 절삭의 시작/종료 stock을 별도 질량 또는 형상 계측하여 V_meas와 교정 불확도를 보관한다. 스핀들 전용 입력의 교정된 유효전력계를 사용하고 장비 전체 전력도 별도 채널로 측정한다. 별도 교육/검증용 절삭에서 선정한 계수와 idle map, 구간 길이, 속도/이송/절입, 측정 조건, 검증 출력 파일 해시를 동결한다. H1/H2에 맞추어 H3의 결과를 본 뒤 재보정하지 않는다. 실제 H3 결과는 not found(새 실험 미실시). 측정 계약 근거: https://www.iso.org/standard/66354.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

### 9.4 에러와 사전 허용오차

[제안] 절삭 j 단위의 시간가중 평균 전력 $\bar P_j=\sum_i P_{ji}\Delta t_{ji}/\sum_i\Delta t_{ji}$ [W]. 동일 구간의 예측과 비교하여 $r_{P,j}=\widehat{\bar P}_j-\bar P_j$ [W], $r_{E,j}=\hat E_j-E_j$ [J], $r_{V,j}=\hat V_j-V_{\rm meas,j}$ [mm³], $r_{F,j}=\hat F_j-F_j$ [N]. $N$은 독립 절삭 횟수.

$$
{\rm MAE}_P=N^{-1}\sum_{j=1}^N|r_{P,j}|,\quad
{\rm RMSE}_P=\sqrt{N^{-1}\sum_{j=1}^N r_{P,j}^2},\quad
{\rm Bias}_P=N^{-1}\sum_{j=1}^N r_{P,j}.
$$

모두 W. 에너지의 상대오차는 100 r_E/|E| [%]이며 E가 검출한계에 가까우면 절대 J만 보고한다. 장시간 기록이 더 큰 표본수를 가진다는 이유만으로 독립 절삭 평가 가중치를 늘리지 않는다.

결과 보기 전 생산 비용/전력용량 요구에서 T_E [J/part], T_P [W], 도면/부품 요구에서 T_V [mm³], 힘 모델의 용도에서 T_F [N]을 정한다. 비용 오차 예산 B [원/part]와 요금 c [원/kWh]가 주어지면 에너지 비용만의 예산은 T_E=3.6×10^6 B/c [J/part]이다. 예정 t_C [s]의 평균 W 허용차는 T_P≤T_E/t_C 및 장비용량 여유로 설정한다. 실제 사용자 B/c/도면/용량/계측불확도 수치: not found. 보편적인 ±10%를 채택하지 않는다.

확장불확도 U와 허용차 T가 같은 단위일 때 보수적인 예시 판정 규칙은 |r|+U≤T 합격, |r|-U>T 불합격, 그 사이는 미결정. 측정불확도 및 입력불확도 전파 방법을 사전 고정한다. 이 규칙은 본 보고서 제안이며 NIST 강제 규칙이 아니다. 추정 불확도 계산과 판정의 근거는 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 보편적 합격 허용차 not found. 실제 단위별 오차와 합격 결과도 not found(파일 수치 실험 미실행).

## 10. 우리 공통 물리 엔진에 적용 — 데이터 기반 승인 정책

프로젝트의 공통 엔진이 CAD와 구조화 입력을 물리 모델에 연결하고 저장·복원할 수 있다는 내부 설명을 전제로 하되, 현재 절삭 전력 모듈이 실측 검증을 통과했다고 가정하지 않는다.

[제안] adapter는 spindleBoundaryId, idleMapId, material/tool/edge/lot, thermal/lubrication/wear state, actual input history, contact and stability state, calibration version, source URI/hash, nominal and measured volume 분리, error status를 최소 계약으로 한다. 선택 가능한 모델은 M0/M1/M2이며, 검증되지 않은 외삽을 요구하면 predicted_unvalidated / not_supported를 구별한다. 다음 상태 전이가 필요하다.

| 검증 단계 | 통과 증거 | 승인 가능 범위 |
|---|---|---|
| G0 unit/geometry | §6.1 합성 해석식, 독립 기하 프로그램과 비교, save/restore | 기하 및 시간 적분 구현만 |
| G1 force model | JUST_CAS 15→100, C45E H2, 실제 독립 힘 원파일 | 해당 조건 기계적 힘/유도 동력 |
| G2 replay | MU H1, NC 시간 이력/신호 동기화, 동일 경계 idle map | 해당 장비·신호의 내부 전력 재생 |
| G3 traceable real energy/volume | H3 독립 전력·실측 제거 체적·교정 불확도 및 사전 판정 계약 | 해당 설비/재료/공구/운영 범위 실제 정확도 |
| G4 transfer | 다른 공구/재료/설비 독립 홀드아웃 | 시험으로 확인한 전이 범위만 |

어떤 단계도 이번 채팅에서 실행해 합격한 것으로 간주하지 않는다. 신규로 가장 가치 높은 준비는 MU-TCM small subset importer와 C45E force importer이며, 실제 절삭 계수를 데이터 파일에서 계산하고 봉인된 holdout을 실행하는 작업은 별도 연구 과제다. 독립 체적·전력 불확도 자료가 확보되기 전에는 G3를 잠근다. 공개 자료를 이용한 검증의 가치와 한계는 각 데이터 원출처 https://doi.org/10.48764/3hdp-gf23 ; https://doi.org/10.17632/y89s8vn8r4.1 ; https://doi.org/10.17632/8jk3kyxmbn.1 ; https://www.iso.org/standard/66354.html 에 근거한다.

## 11. 최종 권고 — 이 관점에서 우리 사례의 무엇이 바뀌는가

| 변경/권고 | 원자료 및 지원 URL |
|---|---|
| R1. 기존 M0/M1/M2 구현에 MU-TCM 전력·힘·실제 위치 replay를 최우선 추가한다. | https://doi.org/10.1038/s41597-025-05168-5 ; https://doi.org/10.48764/3hdp-gf23 ; https://github.com/spartanjoax/MU-TCM |
| R2. TV51 W/TV50 kW/토크/전류/외부 힘 및 장비 전체 W의 경계를 별도 데이터 계약으로 둔다. | https://doi.org/10.1038/s41597-025-05168-5 ; https://doi.org/10.1038/s41597-026-07255-7 ; https://www.iso.org/standard/66354.html |
| R3. 15 슬롯 힘 계수 보정→100 절삭 조건 검증 및 C45E 100개 조합의 독립 H2를 구성한다. | https://doi.org/10.1016/j.dib.2024.110703 ; https://doi.org/10.17632/8jk3kyxmbn.1 ; https://doi.org/10.1016/j.dib.2025.112051 ; https://doi.org/10.17632/y89s8vn8r4.1 |
| R4. 시간 동기화, 결측 반복, 마모, 58.4/58.5 mm 메타데이터 불일치와 진입/이탈 제거를 품질 게이트로 둔다. | https://www.nature.com/articles/s41597-025-05168-5.pdf ; https://ebiltegia.mondragon.edu/bitstream/handle/20.500.11984/6926/MU-TCM_Readme.txt?isAllowed=y&sequence=5 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ |
| R5. NC/형상/시간별 제거량 검증을 별도로 구축한다. 모의 기하·전력 재생과 독립 실제 체적을 구분한다. | https://doi.org/10.17632/gtvvwmz7r7.2 ; https://doi.org/10.17632/4m9n7zzvwk.1 ; https://github.com/CauldronDevelopmentLLC/CAMotics ; https://github.com/aewallin/cutsim |
| R6. 공개 경진대회의 공구/조건 그룹 분할만 빌리고 잘못된 c3 wear 라벨 및 전류 A를 W로 오용하지 않는다. | https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/ ; https://data.nasa.gov/dataset/milling-wear ; https://doi.org/10.1038/s41597-025-04923-y |
| R7. 채터/마모 범위 이탈 검증에 NIST 실측, C45E의 과도 진동 사례, MSM 및 모의 안정성 데이터를 구분하여 사용한다. | https://data.nist.gov/od/id/mds2-3023 ; https://data.nist.gov/od/id/mds2-3121 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12493221/ ; https://doi.org/10.1038/s41597-026-07255-7 ; https://doi.org/10.1016/j.mfglet.2026.07.065 |
| R8. 데이터 CC BY와 코드 AGPL/GPL, 모의 ND 자료를 구분해 버전/원본 해시/파생물 권리를 기록한다. | https://ebiltegia.mondragon.edu/handle/20.500.11984/6926?locale-attribute=en&show=full ; https://zenodo.org/records/14055658 ; https://github.com/CauldronDevelopmentLLC/CAMotics ; https://huggingface.co/datasets/gomezmfg/digital-machining-database |
| R9. H1/H2/H3 입력과 그룹 분할·W/J/mm³/N 허용오차를 결과 보기 전에 동결한다. | https://doi.org/10.48764/3hdp-gf23 ; https://doi.org/10.17632/y89s8vn8r4.1 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| R10. 교정된 전기측 전력과 독립 측정 체적이 같은 절삭 ID로 연결되기 전 실제 정확도 승인을 보류한다. 공개 A급 완성 짝 및 실제 홀드아웃 합격 결과: not found. | https://www.iso.org/standard/66354.html ; https://doi.org/10.1038/s41597-025-05168-5 ; https://doi.org/10.17632/gtvvwmz7r7.2 ; https://doi.org/10.1038/s44334-024-00011-y |
