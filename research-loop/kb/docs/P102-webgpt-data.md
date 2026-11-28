---
id: P102-webgpt-data
question_id: P102
domain: common-engine
source: webgpt-data
title: 다중 열원에서 접촉 열저항을 식별할 수 있는 조건
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 고체 열처리의 미지 재료·복수 열원
---
# P102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P102 연구 보고서 — 다중 열원 열회로의 접촉 열저항 식별을 위한 재사용 가능한 실험 자료와 벤치마크

조사일: 2026-11-29. Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md (열람 blob ade8495dca6157ad56f1e348e53d8cfd4a46951b)을 확인했다. 기존 보고서의 TCLab 실험 및 두 노드 예제를 다시 수행하지 않고, 새로운 다중 열원 실측 자료, 독립 계면 계측 자료, 시뮬레이터와 추정 도구를 조사했다. 검색 대상은 Zenodo, Dryad, 대학 데이터 저장소, NASA, 논문 출판사, GitHub, 실험 벤치마크/재현 패키지였다.

## 0. 결론 및 증거 채택 등급

**새로 발견한 핵심은 두 가지 공개 자료를 결합한 검증 사다리다.** Terraneo, Leva, Fornaciari (2019)의 16열원 MPSoC 온도 과도 실측은 독립/혼합 열원에 대한 전달 예측을 검증하기에 적합하다. Joshi 등(2025 데이터, 2026 논문)의 수정 ASTM D5470 시험 자료는 계면과 벌크 저항의 분리 및 측정 불확실성 계산의 실험적 기준으로 적합하다. 두 자료는 다른 장비이므로 한쪽에서 얻은 접촉 R을 다른 쪽의 정답으로 사용하는 것은 금지한다. https://doi.org/10.5281/zenodo.3345878 ; https://doi.org/10.5061/dryad.mcvdnckck ; https://doi.org/10.1016/j.expthermflusci.2025.111636 .

| 등급 (본 조사 정의) | 자료 | 판정 |
|---|---|---|
| A: 동일 조립체, 독립 접촉 R 및 다중 소스 원시 과도 응답 | not found | 개별 접촉 저항의 독립 실험 정확도 승인 불가 |
| B1: 다중 열원 실제 시간 이력 | Polimi MPSoC | 전달온도, 시간 척도, 공간 결합 검증의 최우선 후보 |
| B2: 직접 계면 계측 및 메타데이터 | Dryad D5470, Jiang 등의 정상 시험 표 | 벌크/접촉 분리, 불확실성 및 조건 의존성 |
| C: 다른 실험계의 열원·센서 문제 | DaKS 전력변환기, Klink 배터리 | 입력/경계/결측 처리 검증 보조 |
| D: 수치 합성 데이터와 참조 솔버 | 다중 토폴로지 HDF5, AgentFEM T3, HotSpot, 3D-ICE | 구현 검증, 역문제 회귀 시험; 실측 승인 불가 |
| E: 범용 최적화·식별 패키지 | pyPESTO, PEtab benchmark | 식별 알고리즘 및 데이터 계약 검증 |

각 자료의 원 출처, 접근과 제한은 아래 §2~5에 제시한다. 이번 실제 수행한 세 노드 합성 비교에서는 학습 데이터가 접촉 저항 두 개의 위치를 구분하지 못하는 대칭해를 만들었다. 독립 입력과 계면 양측을 포함한 계측을 함께 추가하면 R1=1.99979 K/W, R2=5.99428 K/W를 회복하고 보류 온도 RMSE=0.05190 K가 되었다(참값 2, 6 K/W). 다만 기존 기준 모델의 두 동등 해 중 올바른 해의 RMSE도 0.05180 K였다. 개선의 핵심은 모든 경우의 RMSE 감소가 아니라 **어느 접촉에 어느 값이 속하는지 구별하는 것**이다. 이 수치는 본 보고서 §6에서 실행한 합성 시험이며 실험 데이터의 결과가 아니다.

## 1. (a, b) 어떤 증거를 검증에 사용할 것인가

프로젝트 전제: CAD/STEP에서 접촉 면과 물리 영역을 지정하고 Modelica/FMI 및 자체 축약 열회로를 실행하는 공통 엔진. 자체 평가 65/100, 측정 피드백 4/10, 독립 실험 정확도 승인 없음. 이는 사용자가 제공한 내부 전제이지 외부 보고값이 아니다.

접촉 e=(i,j)의 명목 면적 A_e [m²], 계면 양측 표면온도 T_i^s,T_j^s [K], 그 접촉을 지나는 열량률 Q_e [W]에서

$$
r_e'' = \frac{A_e(T_i^s-T_j^s)}{Q_e},\quad
R_e=r_e''/A_e,\quad G_e=1/R_e,\quad h_e=1/r_e''.
$$

r'' [m²·K/W], R [K/W], G [W/K], h [W/(m²·K)]. 면적 평균과 열유속의 기준이 동일하며 열전달 방향에 대해 온도 차를 정의한다. 패키지 전체 온도 상승/입력 전력은 개별 접촉 R이 아닌 시스템 응답이다. 표준 정의: ECSS Thermal Design Handbook, 2011-12-05, Part 4A, §5.1 https://ecss.nl/wp-content/uploads/handbooks/ecss-e-hb/ECSS-E-HB-31-01_Part4A.pdf . 이 출처는 기존 조사와 공유하는 정의 기준으로만 쓴다.

데이터에서 판단할 양은 단일 숫자 R이 아니라 (접촉 ID, 조건, R 또는 식별 가능한 저항 합, 불확실성 구간, 독립 근거)다. 관측 단위는 assembly_id × contact_condition_id × run_id × source pattern × sensor_id × time[s]. 시점 개수와 조립체 수 및 독립 실험 수는 별개다. 판정 시 정보는 CAD, 압력, 표면 상태, 전력 교정, 계측 위치, 물성 및 그때까지의 관측으로 제한한다. 보류 미래 온도와 계면의 독립 정답은 교정에 사용하지 않는다. 아래 방정식과 절차는 데이터 재사용을 위한 본 연구의 설계이며 특정 자료가 자동으로 물리 R을 제공한다는 주장이 아니다.

$$
D\dot x=-L_Gx+BP,\qquad y=Hx+b+\epsilon .
$$

x [K]: 일정 주변 온도 기준 편차; D=diag(C_i), C_i [J/K]; L_G [W/K]: 접촉·벌크 및 경계 컨덕턴스 행렬; P [W]: 열원 벡터; B: 무차원 입력 배치; H: 무차원 센서 관측행렬; b,epsilon [K]: 오프셋·오차. 수동 고정 접촉만이면 G_ij=G_ji>0. 집중 열용량과 전도 요소의 정의: Modelica Standard Library 4.0.0, Thermal.HeatTransfer.Components https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html .

각 열원 단독 계단을 측정한 선형 시불변 계의 전달 열임피던스 Z_ij(t)=(T_i(t)-T_i(0^-))/Delta P_j [K/W]. 다중 계단 입력의 온도 응답은 sum_j sum_l Z_ij(t-t_jl)Delta P_jl. 독립 열원, 관측 가능한 차동 모드 및 W/J/K 스케일 앵커가 각각 필요하다. 전력 환산계수 alpha, C 및 G를 공통 lambda로 확대하면 온도 궤적은 같지만 R은 1/lambda로 변한다(위 식에서 직접 유도). 열원 수나 센서 수만으로 충분하다는 근거: not found. 이식은 동일 접촉 상태, 열 경계, 온도/압력 범위 및 모델 차수의 적합성 아래에서만 검사한다. 기존 표준 다중 열원 전달 특성 문헌: Schweitzer 등 (2015), Microelectronics Journal https://doi.org/10.1016/j.mejo.2014.11.001 .

## 2. (d) 다중 열원 실제 과도응답 — 새 핵심 자료

### 2.1 Polimi MPSoC Thermal Modeling: 최우선 다운로드

Federico Terraneo, Alberto Leva, William Fornaciari (2019), An Open-Hardware Platform for MPSoC Thermal Modeling, SAMOS 2019, LNCS, pp.184–196. 기관 원문 https://hdl.handle.net/11311/1099255 ; 저자판 PDF §3–4.2 https://re.public.polimi.it/retrieve/e0c31c0d-9a9a-4599-e053-1705fe0aef77/2019-SAMOS-ThermalTestChipSetup.pdf ; 출판 목차 https://link.springer.com/book/10.1007/978-3-030-27562-4 .

| 항목 | 확인 내용 |
|---|---|
| 고정 버전 | Zenodo v2.0, 2019-07-22, https://doi.org/10.5281/zenodo.3345878 |
| 파일 | release.tar.gz, 37.4 MB, MD5 d399debadf28ed5ed494ea3bae887581 |
| 획득 | https://zenodo.org/records/3345878 의 파일 Download |
| 라이선스 | CC BY 4.0 명시; 출처 저자와 버전 및 변경 여부 표기. https://creativecommons.org/licenses/by/4.0/ |
| 실험 단위 | 13 전력 공간 패턴 × 3 그룹 = 39 실험(논문 §4.1); 16 가열 요소·온도 위치, 논문에서 출력한 측정은 일부 |
| 빠른 그룹 | 패턴과 전 열원 0.2 W 기준을 번갈아 적용; 2 s, 200 ms, 20 ms 주기, 1 kHz 샘플링 |
| 느린 그룹 | 동일 13 패턴에서 30분 계단; 자연 대류 및 팬 최대 동작을 각각 별도 그룹으로 측정 |
| 열원 범위 | 활성 3 W, 비활성 0.2 W, 단일 핫스폿 패턴 7 W; 이것은 실험 명령의 조건 범위이지 접촉 R 범위가 아니다 |
| 장비 | HS483-ND 상용 구리 히트싱크, 강제대류 팬 P14752-ND |
| 추가 사례 | MiBench 기반 4×4 전력 분포 구동 예시(논문 §4.2); 이 사례의 CSV가 실제 압축파일에 포함되는지는 not found |

출처: 위 논문 §4.1, §4.2와 Zenodo 레코드 https://zenodo.org/records/3345878 . 논문 §4는 전체 CSV 제공을 설명한다. 파일 내부 헤더, 정확한 행수/결측률, 히트싱크 접촉 압력/면적 및 독립 계면 R 참값은 실제 압축 파일을 검사하지 못해 not found. 공개 저자판 텍스트를 열었고 Figure 5의 PDF screenshot도 시도했으나 cache miss였다. 데이터 파일의 메타데이터와 라이선스는 Zenodo 원문에서 확인했지만 실제 아카이브 바이트의 MD5 확인은 미실행이다.

이 자료를 우선하는 이유는 열원 개별/공간 조합과 빠른/느린 온도 모드를 같은 시험 구조에서 비교할 수 있기 때문이다. 7 W 핫스폿 4개가 반드시 16개 전 열원을 독립적으로 가진한다는 뜻은 아니다. 패턴 행렬 U의 실제 rank를 검사한다. 13개 패턴만으로 모든 16개의 입력 방향을 충분히 구분한다는 보장은 not found. 논문 그림의 일부 최고온도 차이는 공간 배치가 중요함을 뒷받침하지만 이를 직접 R 값으로 역산하지 않는다.

권고 다운로드 절차(미실행):

~~~sh
curl --fail --location 'https://zenodo.org/records/3345878/files/release.tar.gz?download=1' -o release.tar.gz
echo 'd399debadf28ed5ed494ea3bae887581  release.tar.gz' | md5sum -c -
tar -tzf release.tar.gz
~~~

아카이브 목록에서 절대 경로, 상위 디렉터리 경로, 링크를 검사한 뒤 격리 디렉터리에 추출한다. 논문과 실제 CSV의 pattern/run/sensor 매핑을 확인하기 전에는 임의 열 순서를 적용하지 않는다. 입력이 실제로 총전력만 있는 그룹인지 채널별 전력 readback이 있는지 구별한다. 전력 분배가 불명확하면 개별 G 추정을 차단한다. 위 절차는 우리 자료 계약이다.

### 2.2 Kassel 전력변환기 실제 손실·온도 자료

Lukas Fräger (2025), Exploiting the Full Potential of Power Electronics Converters by Optimizing Operating Parameters - Power Loss and Thermal Measurement Data, DaKS. https://doi.org/10.48662/daks-260 ; 파일/권리 https://daks.uni-kassel.de/entities/dataset/390de7ea-f8ec-414c-90b5-b0fb7f93eea1 .

- Power Loss Measurements.tar 1.96 MB, Thermal Measurement.tar 754.5 KB; CSV 아카이브로 제공.
- 레코드 권리 표기 In Copyright 1.0 (https://rightsstatements.org/page/InC/1.0/). 공개 접근이 자유로운 재배포나 상업적 재사용 허락과 동일하지 않다. 원 파일의 저장소 재배포 금지, 허가/조건 확인 후 로컬 검증 후보로만 관리한다.
- 작성자는 해당 과도 모델 편차 5.3% 미만을 보고한다. 이 숫자의 센서·시점 분모 및 통계 정의는 레코드 요약만으로 확인할 수 없어 not found. 우리 엔진의 승인 허용차로 쓰지 않는다.
- 검증 후보: 손실 입력과 온도 동역학의 정합, 입력 분포를 제어 목적으로 바꾸었을 때 예측 전이. 각 열원의 독립 계단 조합, 계면 참값, 샘플 수, 측정 센서 교정 및 경계 조건 상세는 not found. 기관 페이지 직접 열기 cache miss로 검색에 공개된 기관 레코드 설명까지만 확인했다.

### 2.3 결측·센서 위치의 반례용 배터리 자료

Jacob Klink, 데이터 수집 기여 Jens Grabow, Nury Orazov, 관리 Ralf Benger (2024) Zenodo v1 https://doi.org/10.5281/zenodo.13903526 . 동반 논문 Klink et al. (2021), Journal of Power Sources 490, 229572 https://doi.org/10.1016/j.jpowsour.2021.229572 .

| 항목 | 내용 |
|---|---|
| 획득 | https://zenodo.org/records/13903526 의 CSV 포함 ZIP |
| 크기 | 전체 표시 6.8 MB: LocalThermalFault.zip 2.3 MB, ThermalCalibration.zip 2.3 MB, UniformThermalFault.zip 1.7 MB, Validation.zip 463.1 kB, SensorPositions.zip 57.4 kB |
| 계측 | 온도 1 Hz, K형 열전대; 위치 도면, 전압 V, 전류 A, 온도 °C; 일부 전기 측정 주기는 다름 |
| 형식 | CSV는 세미콜론 구분, 점 소수점; PNG의 결측은 보간; pickle은 실행하지 않고 CSV 사용 권고 |
| 라이선스 | Open 접근 표시 확인, 해당 레코드의 구체 라이선스 문구는 not found; 재배포 보류 |
| 알려진 결함 | 시험 중단, 센서 오류로 9999°C 기록이 NaN 처리, 균일 및 국소 가열의 센서 위치 구성 다름, 국소 계면 열전달 불충분 가능성 |
| 검증 가능 | 시간축 정렬, 센서 위치 메타데이터, 국소/균일 열원 모델 구분 및 결측 마스킹 |
| 검증 불가능 | 고정 수동 RC만으로 배터리 발열 전체를 설명하거나 전기 입력 VI를 모두 접촉 열유속으로 취급하는 것; 독립 접촉 R 정답 not found |

출처: https://zenodo.org/records/13903526 의 Structure, Content 및 Files. 고온 비정상 상황의 자료는 선형 고체 접촉 모델의 범위 밖 음성 대조군이지 재현 실험을 직접 수행하라는 권고가 아니다.

## 3. (c) 독립 접촉저항과 물성의 공개 실험 근거

### 3.1 Dryad D5470 시험기 — 정상 계면 기준 시험과 CAD

Chinmaya Joshi, Clancy Milam, Stephen Pierson, Ying Sun, Jared Berg, Han Hu (2026), Experimental Thermal and Fluid Science 172, 111636, Quantification and mitigation of uncertainties in thermal conductivity measurements using a modified ASTM D5470 thermal resistance tester, https://doi.org/10.1016/j.expthermflusci.2025.111636 . 저자 기관 레코드 https://scholarworks.uark.edu/meegpub/58/ .

데이터: Joshi et al. (2025) https://doi.org/10.5061/dryad.mcvdnckck . Dryad 레코드에 2025-08-13 최초 버전 247.16 MB, 2025-11-11 CAD 추가 버전 253.23 MB(아카이브 ned3-008_ASTMD5470.zip 253.22 MB와 README.md 5.06 KB)가 표시된다. 최신 표시 버전을 사용하고 파일 다운로드 시 날짜와 checksum을 기록한다. 획득 URL https://datadryad.org/dataset/doi%3A10.5061/dryad.mcvdnckck?public=true . Dryad 공개 데이터는 CC0 정책 https://datadryad.org/terms ; https://datadryad.org/help/guides/best_practices . 논문 자체는 기관 페이지의 CC BY-NC 4.0 표기와 데이터 권리를 구분한다. 압축 내부 별도 권리표시는 미확인이다.

패키지는 LabVIEW .lvm 실험 파일, PythonCode .ipynb 분석 코드, CAD SolidWorks/eDrawings 자료를 포함한다고 README 설명에서 확인된다. 시편 두께가 다른 pyrolytic graphite 9개와 grade-2 titanium 4개를 TIM 사용/미사용 조건에서 시험했고, 양쪽 각각 3개 열전대로 온도 기울기를 회귀한다. 보고된 대표 열전도율은 TiG2 약 16.2 W/(m·K), PG 약 2 W/(m·K). 저자 보고 TIM 적용에 따른 측정 불확실성 감소는 각각 38.8%, 27.8%로, 불확실성 감소의 상대비율이지 TCR 감소율이 아니다. 출처: https://doi.org/10.1016/j.expthermflusci.2025.111636 . 관련 학위논문(2025) https://scholarworks.uark.edu/meeguht/140/ 에서는 다른 불확실성 감소율을 제시하므로 버전을 섞지 않는다.

1차원 정상 전도, 동일 면적 A, 양 계면 조건 일정, 측면 열손실이 무시되거나 보정된 경우의 두께 회귀식은

$$
q''=-k_b\frac{dT}{dx},\qquad
r_{\mathrm{tot}}''(d)=\frac{\Delta T}{q''}=\frac{d}{k_s}+r_1''+r_2''.
$$

q'' [W/m²], x,d [m], k_b(계측 바), k_s(시편) [W/(m·K)], r'' [m²·K/W]. 기울기 1/k_s [m·K/W], 절편은 양쪽 접촉 및 별도 분리하지 않은 고정 층 저항의 합. 절편을 접촉 하나의 정답으로 사용하려면 양 계면 동일성 및 다른 고정층 제거가 필요하다. TIM 층 두께 저항과 접촉 저항도 구분한다. 표준 범위 참조 ASTM D5470, https://store.astm.org/standards/d5470 (규격 전문 접근 및 세부 개정판 확인 not found; 본 식은 논문 설명과 Fourier 법칙에서 유도). 시편별 실제 접촉 압력, 독립 접촉 R 구간, 두께 범위, 반복 수, 원시 샘플 수는 파일 미열람으로 not found. 따라서 위 대표 k를 다른 장비의 물성으로 고정하지 않는다.

검증 방법: 계측 바 온도-거리 회귀 및 양측 열유속 불일치, 시편 두께별 회귀 잔차, 절편 CI, TIM 층 조건 변화, 반복 조립의 변동을 비교한다. 상관된 교정 오차는 공통 샘플링 변수로 처리한다. 단일 두께 데이터보다 두께 변화가 벌크와 양 계면 합의 분리 가능성을 제공한다. 실제 시간별 다중 열원 응답은 이 실험으로 검증할 수 없다. SolidWorks 파일은 STEP으로 이미 변환돼 있다는 근거 not found; 원본 CAD를 필요한 경우 별도 변환하고 면/길이/면적을 검사한다. 직접 페이지 열기는 cache miss였으며 검색에 노출된 Dryad README 일부 및 파일 목록, 저자 기관 초록을 확인했다. 압축 실제 추출/노트북 실행은 하지 않았다.

### 3.2 Jiang et al. 2026의 표 형태 접촉 R 데이터

Guoqing Jiang, Wanhua Chen, Jianye Chen, Wenguo Yang (2026), Technologies 14(1), 41, Experimental Investigation of Thermal Contact Resistance at Flat/Curved Surface Interfaces Under Various Temperature, Pressure, and Surface Roughness Levels, https://doi.org/10.3390/technologies14010041 ; https://www.mdpi.com/2227-7080/14/1/41 . 출판사 검색 본문 Table 2, 3과 공개 논문 사본 https://www.researchgate.net/publication/399502622_Experimental_Investigation_of_Thermal_Contact_Resistance_at_FlatCurved_Surface_Interfaces_Under_Various_Temperature_Pressure_and_Surface_Roughness_Levels 에서 확인한 **선택된 조건의 실험값 최솟값/최댓값**만 아래에 정리한다. 전체 표의 범위가 아니다.

| 형상, 표 | 압력 MPa | 거칠기 표기 | 온도 °C | 해당 조건 r'' 범위 m²·K/W | 관측 행 |
|---|---:|---|---:|---:|---:|
| 평면 Table 2 | 1.541244 | Ra3.2 | 155 | 0.000295–0.000297 | 3 |
| 평면 Table 2 | 1.541244 | Ra3.2 | 250 | 0.000241–0.000242 | 2 |
| 평면 Table 2 | 1.541244 | Ra3.2 | 350 | 0.000211–0.000231 | 5 |
| 곡면 Table 3 | 1.541244 | Ra3.2 | 150 | 0.001288–0.001314 | 3 |
| 곡면 Table 3 | 1.541244 | Ra3.2 | 350 | 0.000811–0.000817 | 2 |
| 곡면 Table 3 | 0.385311 | Ra3.2 | 250 | 0.001408–0.001421 | 3 |

각 행의 h 범위는 [1/r_max'',1/r_min''] [W/(m²·K)]로 변환한다. 예컨대 위 평면 250°C는 약 4132–4149 W/(m²·K), 곡면 350°C는 약 1224–1233 W/(m²·K)이다(표에서 산술 도출). 일반 물성 범위나 신뢰구간이 아니다. 거칠기 Ra 표기는 원문대로 보존했다. 단위/재료/곡면 실제 면적 산정 상세는 출판사 본문 직접 열기 429로 이 조사에서 충분히 확인되지 않아 not found; 조건 외 재사용 보류. 시험 절차는 안정 상태에서 온도·압력 기록 및 반복 시험을 명시한다. 표의 같은 조건 행이 독립 재조립인지 여부와 원시 시간 이력/별도 파일·라이선스는 not found. 공개 논문 표의 사실 수치 몇 개를 출처와 함께 비교할 수 있지만 전체 표나 원문을 재배포하지 않는다. Table 2, 3의 fitted error는 회귀 적합 오차이지 새로운 접촉 상태의 보류 예측이나 계측 불확실성이 아니다.

### 3.3 역사적 직접 계측 자료 — 조건 외 검증용

S. W. Vansciver, M. Nilles (1985), NASA-CR-177093, Thermal and electrical contact conductance studies, https://ntrs.nasa.gov/search.jsp?R=19860021906 . NASA 레코드는 OFHC 구리의 4–290 K 측정, 산화 및 거칠기 영향, 정상 축방향 열전도와 벌크 저항 보정을 설명한다. NASA 분류 Public, Work of the US Gov. Public Use Permitted. 해당 레코드 다운로드 PDF로 취득 가능. 정확한 파일 크기, 시험행 수, 압력별 열전도 계수 표, 기계판독 원자료 및 다중 열원 과도 자료는 not found. 이 범위는 저온 구리의 시험 온도이지 범용 접촉 R 범위가 아니다. 직접 PDF 표를 확인하지 않아 숫자 R을 추정하지 않는다. 공정 가열 온도에 바로 외삽하지 않는다.

A. Adamantiades (1962), NYO-9458, Experimental Determination of Contact Conductance for Some Stainless Steel Contacts, U.S. Atomic Energy Commission 지원 보고서. https://digital.library.unt.edu/ark:/67531/metadc1463612/ . 31쪽 스캔, 6종 스테인리스 강을 포함하는 3가지 접촉 조합, 압력과 온도에 따른 정상 열전도 그래프. PDF 다운로드 가능, 디지털 원시 측정 자료/파일 바이트 크기/개별 저항값/명시적 재배포 라이선스는 not found. 공개 열람과 라이선스는 구별한다. 그래프 수동 추출은 픽셀/축 보정 오차와 단위 변환을 별도로 기록할 때만 조건별 회귀 점검에 사용한다. 이번에는 그래프를 디지타이즈하지 않았다.

## 4. 수치 벤치마크: 데이터가 많아도 물리 실험은 아니다

| 자원 | 입수 / 라이선스 / 규모 | 검증할 수 있는 것 | 한계 및 출처 |
|---|---|---|---|
| Multi-topology Power Module Thermal Simulation Dataset, Ruiting Ke, Jianfeng Tao, Chengliang Liu (연도·게재처 not found) | https://github.com/henkuailederen/Multi-topology-Dataset ; CC BY 4.0, 20,350 HDF5 샘플 약 4.67 GB, 7 토폴로지 계열, 256×256 필드, manifest | CADQuery/STEP 기반 전력지도와 표면온도 정렬, 토폴로지별 정상 예측 | COMSOL+MATLAB 생성 정상 FEM, 과도/독립 계면 정답 없음; 상용 FEM 생성 파이프라인 자체의 재실행 권한/완전성 not found. 같은 layout family 분리 여부 검토 |
| AgentFEM T3 Controlled Transient Heat, Hugging Face 사용자 HaomingLuo (연도·학술 게재처 not found) | https://huggingface.co/datasets/HaomingLuo/AgentFEM-Controlled-Transient-Heat ; 카드 CC BY 4.0, 64 물리 시나리오 × 3 분기=192 궤적; 61 상태/600 s, 925 온도 자유도; cohort.h5 및 index | 3열원 2D FEM 과도, 300 s에서 동일 상태 분기, 온도장/5개 센서/에너지 균형 및 복원 회귀 | 균질 고체와 대류, 분기 제어가 열원 공통 조작, 개별 접촉 R 정답 not found. 3개 분기를 서로 다른 train/test에 배치하면 공통 초기 이력 누출. 뷰어 StreamingRowsError; 다운로드 바이트 크기 및 실측 오차 not found. 카드 검색 내용만 확인 |
| Power Module Benchmark Suite v1.0, Jennifer O'Reilly (2026), TU Dublin MEng 관련 | https://zenodo.org/records/20385409 ; 12 레이아웃, 3.1 GB Benchmark_Suite.zip, STEP 및 FloEFD 결과; 라이선스 구체 문구 not found | CAD/레이아웃 가져오기와 표면/재료 연결, 동일 시뮬레이션 조건 비교 | 시뮬레이션 결과; 원시 측정/다중 열원 시간 이력/독립 접촉값 not found; 상용 EDA 생성물 포함, 재배포 보류 |

위 자료는 저자 저장소 메타데이터에서 확인한 내용이다. 수치 데이터는 코드 검증 및 독립 구현 비교(verification), 실측은 물리 타당성 확인(validation)으로 역할을 구분한다. 새 토폴로지 일반화는 geometry hash, material family, assembly 및 source pattern으로 그룹 분할하며 파일 행 무작위 분할을 피한다(본 연구 제안). 공개 데이터 전용 식별성 대회로서 독립 접촉 R 정답, 여러 열원 조합의 계측 및 숨겨진 테스트 제출을 모두 제공하는 대회는 not found. GitHub의 Terminal Bench Science 논의에서 TCLab 기반 과제가 제안되어 있으나 이미 사용한 TCLab이고 확정 채택된 대회/정답 R이 아니다. https://github.com/harbor-framework/terminal-bench-science/discussions/2311 .

## 5. 오픈소스 코드와 재현 패키지

| 도구 / 논문 | 입수, 라이선스, 규모 | 검증할 기능과 제한 |
|---|---|---|
| HotSpot v7.0; Huang, Ghosh, Velusamy, Sankaranarayanan, Skadron, Stan (2006), IEEE TVLSI 14(5), 501–513, https://doi.org/10.1109/TVLSI.2006.876103 | https://github.com/uvahotspot/HotSpot ; examples; UVA 자체 허용적 라이선스(저작권/면책 문단 유지, 이름 보증 사용 제한), https://github.com/uvahotspot/HotSpot/blob/master/LICENSE ; 고정 버전 압축 크기 및 예제 수 not found | 칩 열원별 power trace/2D·3D 온도 모델을 별도 솔버로 검산. 임의 기계 접촉 및 압력 종속 R 식별기 아님; 현재 특정 버그 재현 not found |
| 3D-ICE 4.0; Zhu, Huang, Costero, Atienza (2026), DATE, 3D-ICE 4.0: Accurate and efficient thermal modeling for 2.5D/3D heterogeneous chiplet system; Terraneo et al., 3D-ICE 3.0, IEEE TCAD | 공식 https://www.epfl.ch/labs/esl/research/open-source-tools-datasets/3d-ice/ ; https://www.epfl.ch/labs/esl/research/open-source-tools-datasets/3d-ice/3d-ice-download/ (공식 다운로드 양식, 인용 요건); https://github.com/esl-epfl/3d-ice ; 소스 파일 헤더 GPL-3.0-or-later https://github.com/esl-epfl/3d-ice/blob/master/sources/thermal_data.c ; 전체 배포판 크기 not found | stack description와 floorplan별 전력, 과도 온도 지도, 이방성 재료 및 메싱; IC 중심 모델. 배포/결합 시 GPL 의무 검토 및 독립 실행 후보. Polimi 자료에 대한 특정 예제 설치 성공/현재 버그 not found |
| pyPESTO, Yannik Schälte et al. (2023), Bioinformatics 39(11), btad711, https://doi.org/10.1093/bioinformatics/btad711 | https://github.com/icb-dcm/pypesto ; BSD-3-Clause; pip 설치 및 예제; 고정 wheel 크기 not found. https://pypesto.readthedocs.io/en/latest/example/amici.html | 목적함수/잔차를 사용자 FMU 래퍼로 연결하여 multistart, profile likelihood, MCMC; 직접 FMU 모델의 구조 식별성 자동 판정기 아님. 저자 논문은 직접 민감도/식별성 전용 방법의 한계 및 GUI 부재를 설명한다. 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10689677/ ; 실제 우리 FMU 연동 테스트 not found |
| PEtab, Leonard Schmiester et al. (2021), PLOS Computational Biology 17, e1008646, https://doi.org/10.1371/journal.pcbi.1008646 | https://github.com/petab-dev/petab (MIT); https://github.com/PEtab-dev/petab-benchmark-problems ; 버전 아카이브 https://doi.org/10.5281/zenodo.8155057 ; 원본 기여 BSD-3-Clause, 개별 데이터/모델은 원 출처 별도 권리. 최초 논문 20 예시 문제, 현재 고정 버전 정확한 개수·크기 not found | 모델, 조건, 측정, 관측/잡음, 파라미터와 경계의 명시적 데이터 계약 및 최적화 회귀. 생물학/역학 모델로 접촉 열전달 실험 근거는 아님. v1은 SBML 중심, v2는 다른 모델 형식 확장, FMI 직접 지원 확인 not found |

추천: pyPESTO는 추정 계층, HotSpot/3D-ICE는 별도 순방향 검산 계층, PEtab의 계약 구조는 실험 레지스트리 설계 참고로 분리한다. 현재 Modelica/FMI를 바꾸지 않는다. 각각의 현재 의존성, 빌드 성공 및 실제 코드 실행은 이번 조사의 범위 밖이다. 공식 자료에 적힌 알려진 한계와 우리가 추가로 제기하는 검증 조건을 구별했다.

## 6. (e) 재현 가능한 수치 비교 — 대칭 접촉의 전역 비식별성

### 6.1 비교 목적과 가정

기존 보고서의 두 노드 대칭 예제를 피하고, 관심 계면이 2개인 3노드 직렬 회로에 가운데 미지 열용량까지 둔다. 이 예제는 본 연구가 만든 합성 데이터로 공개 실측의 대체물이 아니다. 구조적 전역 비식별성을 국소 Jacobian의 full rank만으로 통과시키는 결함을 검출한다. 방법론 참고 Raue et al. (2009), Bioinformatics https://doi.org/10.1093/bioinformatics/btp358 ; pyPESTO https://doi.org/10.1093/bioinformatics/btad711 .

노드 1·3의 C=10 J/K, 가운데 C2=25 J/K(추정 대상), 경계 G_a=(0.1,0.2,0.1) W/K(알려진 값으로 고정), R12=2 K/W, R23=6 K/W. 모든 초기 편차는 0 K, 입력 전력은 정확하게 알려짐, 오차는 sigma=0.05 K 독립 가우시안. 모든 값은 본 시험의 임의 설정이지 문헌 계수나 권장 장비 규격이 아니다. 두 열원은 노드 1,3에 배치한다. 관측값은 각 2 s 끝 시점, 20구간마다 전력 명령 변경, 총 180시점/360 s/run.

M0 기준: 공통 가진 U0 및 중앙 센서만으로 세 파라미터 추정(180잔차).
M1 대안: U0 전체 세 센서와 독립 가진 U1 전체 센서(1080잔차). 추가 입력과 추가 계측을 동시에 변경하므로 어느 한 요소의 단독 기여를 분리하지 못한다. M0/M1 모두 같은 물리 모델, 같은 파라미터 경계 및 다중 시작; 추가 실험 비용은 비교의 일부다.
H 보류: 서로 다른 독립 혼합 패턴 Uh, 세 센서 540개 온도 관측; 학습에 사용하지 않는다.

대칭 순열 S가 양 끝 노드를 바꾸면 공통 입력과 중앙 관측은 불변이다. 따라서 R12,R23을 교환해도 모든 M0 출력이 동일하다(위 RC 방정식의 대칭에서 직접 유도). 국소 정보 행렬이 비특이여도 전역에 다른 해가 존재한다.

### 6.2 통계 지표와 계산 결과

z=log(theta/theta_unit), theta=(R12,R23,C2). theta_unit은 1 K/W, 1 K/W, 1 J/K. J=sum((T_sim-T_obs)/sigma)^2, 무차원. 국소 Jacobian S=partial(r/sigma)/partial z의 특이값을 계산한다. 각 파라미터를 고정하고 다른 둘을 다시 최적화한 profile J_p(theta_j)를 구해, 알려진 sigma 및 일반 정규 근사에서 J_p-J_min <= chi²_1(0.95)=3.84146을 명목 95% 구간으로 사용한다. 다중 모드에서는 연결된 단일 구간으로 합치지 않는다. 이는 명목 likelihood-ratio 기준이며 이 자료의 실제 반복 coverage를 측정하지는 않았다. 참고 https://doi.org/10.1093/bioinformatics/btp358 .

RMSE=sqrt(sum_{i,k}(T_hat_ik-T_ik)^2/N), K; H에서는 N=540. 센서별 RMSE 분모 180. Python NumPy/SciPy 실제 실행 결과:

| 지표 | M0: 공통 가진 중앙만 | M1: 추가 독립 가진·전체 센서 |
|---|---|---|
| R12, R23 [K/W] | (5.98600, 2.00929) 또는 (2.00929, 5.98600) | (1.99979, 5.99428) |
| C2 [J/K] | 25.06843 (두 해 동일) | 25.10213 |
| J 최솟값 | 205.59774 / 180잔차 | 1076.15572 / 1080잔차 |
| Jacobian 특이값 | 425.399, 43.658, 30.978 | 642.792, 596.767, 412.325 |
| R12 명목 profile 95% 집합 [K/W] | [1.91645,2.10741] ∪ [5.66211,6.30099] | [1.99055,2.00905] |
| R23 명목 profile 95% 집합 [K/W] | 대칭으로 위와 동일 | [5.97521,6.01340] |
| C2 명목 profile 95% [J/K] | not found (이번 수치 계산 생략) | [25.01829,25.18613] |
| 보류 RMSE [K] | 뒤집힌 해 1.61021 / 올바른 해 0.05180 | 0.05190 |
| 보류 센서별 RMSE [K] | 뒤집힌 해 1.86905 / 0.51190 / 2.00572 | 0.05101 / 0.05271 / 0.05196 |

M0에서 R12=2 및 6에 대한 profile Delta J는 0.03664 및 0.00740, 3과 4에 대해서는 211.46429 및 116.65540이다. 대칭 때문에 두 모드의 최소 J가 같다. M0의 작은 CI 하나만 보고하면 잘못이다. M1에서 세 참값은 해당 명목 구간에 포함된다. 단, 단일 seed의 결과이므로 coverage 보장 아님. 모형과 자료 생성식이 같아 모델 오차가 없는 유리한 합성 시험이다. 보류 H에서 M0의 좋은 해를 결과를 본 뒤 골라 baseline 성능으로 주장해서는 안 된다. M0는 애초에 해를 구분할 정보가 없기 때문이다. 예측 개선 여부는 최악/가능 해별 예측 분포와 함께 판단한다.

### 6.3 그대로 실행할 수 있는 합성 시험 코드

아래 코드는 위 실행 코드의 핵심을 포함하며 baseline의 두 profile 구간을 계산하는 추가 실행도 합쳤다. Python 3, NumPy, SciPy 필요. 패키지 문서 https://numpy.org/doc/stable/ ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.expm.html . 패키지 버전에 따른 최소값 동률의 순서는 달라질 수 있다. 두 해의 unordered 집합을 비교한다.

~~~python
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares, brentq

rng = np.random.default_rng(102)
dt, n, sig = 2., 180, .05
truth = np.array([2., 6., 25.])
lo = np.log([.3, .3, 5.])
hi = np.log([20., 20., 100.])

def pattern(seq):
    return np.repeat(np.array(seq, float), 20, axis=0)

U0 = pattern([[0,0],[3,3],[0,0],[1,1],[4,4],[0,0],
              [2,2],[4,4],[0,0]])
U1 = pattern([[0,0],[3,0],[0,0],[0,4],[2,0],[0,0],
              [0,2],[3,1],[0,0]])
Uh = pattern([[0,0],[1,4],[3,0],[4,2],[0,3],[0,0],
              [2,4],[1,0],[0,0]])

def sim(z,U):
    r1,r2,c = np.exp(z)
    g1,g2 = 1/r1,1/r2
    L=np.array([[.1+g1,-g1,0],
                [-g1,.2+g1+g2,-g2],
                [0,-g2,.1+g2]])
    D=np.diag(1/np.array([10.,c,10.]))
    B=np.array([[1.,0],[0,0],[0,1.]])
    A=-D@L
    E=expm(A*dt)
    F=np.linalg.solve(A,(E-np.eye(3))@D@B)
    x=np.zeros(3); y=[]
    for u in U:
        x=E@x+F@u
        y.append(x.copy())
    return np.array(y)

Y0=sim(np.log(truth),U0)+rng.normal(0,sig,(n,3))
Y1=sim(np.log(truth),U1)+rng.normal(0,sig,(n,3))
Yh=sim(np.log(truth),Uh)+rng.normal(0,sig,(n,3))

def resid(z,arm):
    r=(sim(z,U0)-Y0)/sig
    return r[:,1] if arm==0 else np.r_[
        r.ravel(),((sim(z,U1)-Y1)/sig).ravel()]

starts=np.log([[1,8,20],[8,1,20],[3,3,40],[1,1,10]])

def fit(arm):
    return sorted([least_squares(
        lambda z:resid(z,arm),s,bounds=(lo,hi),
        ftol=1e-11,gtol=1e-11,xtol=1e-11) for s in starts],
        key=lambda v:np.sum(v.fun**2))

def profile(arm,i,v,models):
    ids=np.array([j for j in range(3) if j!=i])
    v=np.log(v)
    def zz(q):
        z=np.empty(3); z[i]=v; z[ids]=q
        return z
    return min(np.sum(least_squares(
        lambda q:resid(zz(q),arm),s.x[ids],
        bounds=(lo[ids],hi[ids]),ftol=1e-9,xtol=1e-9,
        gtol=1e-9).fun**2) for s in models[:2])

for arm in (0,1):
    ms=fit(arm); m=ms[0]; j0=np.sum(m.fun**2)
    print(arm,j0,[(np.exp(s.x),np.sum(s.fun**2)) for s in ms])
    print("sv",np.linalg.svd(m.jac,compute_uv=False))
    for s in ms[:2]:
        e=sim(s.x,Uh)-Yh
        print("held",np.sqrt(np.mean(e**2)),
              np.sqrt(np.mean(e**2,axis=0)))
    if arm==0:
        for i in (0,1):
            print("profile",i,[(v,profile(arm,i,v,ms)-j0)
                                for v in (2,3,4,6)])
        f=lambda v:profile(0,0,v,ms)-j0-3.84145882
        for a,b in [(.3,2.00928844),(2.00928844,3),
                    (4,5.98600405),(5.98600405,20)]:
            print("CI boundary",brentq(f,a,b))
    else:
        for i in range(3):
            f=lambda x:profile(arm,i,x,ms)-j0-3.84145882
            p=np.exp(m.x[i])
            print("CI",i,brentq(f,np.exp(lo[i]),p),
                  brentq(f,p,np.exp(hi[i])))
~~~

이 예의 정확 이산화는 E=exp(A dt), F=A^{-1}(E-I)D^{-1}B이다. 코드에서 변수 D는 열용량 행렬의 역행렬을 뜻한다(본문 D와 달리 코드 명명). A=-D^{-1}L_G [1/s], F [K/W]. 경계 손실이 있어 이 사례의 A는 가역이며, 일반 고립 네트워크의 특이 A에서는 블록 행렬 expm 또는 적분을 사용한다. 계산에는 동일 난수 seed, 알려진 입력, 무잡음 초기상태를 사용했다. 실제 장비의 오차 공분산이나 모델 편향을 재현하지 못한다.

### 6.4 반증 조건과 실제 자료에 적용할 고정 프로토콜

1. **합성 회귀:** baseline에서 두 대칭해를 발견하지 못하거나, 양의 국소 SVD만으로 R이 유일하다고 승인하면 구현 결함. M1에서 허용된 수치 오차와 무작위 변동을 고려해도 반복적으로 참값 구간 포함과 보류 예측이 실패하면 방법 기각. 추가로 독립 입력만/센서만 추가한 두 arm을 만들어 효과와 비용을 분해하고, 다수 seed에서 coverage를 보고한다(이번 미실행).
2. **Polimi 검증:** 13 패턴의 입력/센서 매핑을 확인하여 동일 냉각 경계 안에서 패턴 전체를 그룹 단위로 calibration/heldout에 배정한다. 예를 들어 패턴 중 일부 단독/혼합을 학습하고 보류 혼합 패턴과 별도 핫스폿 위치를 미사용 시험으로 둔다. 실제 패턴 ID와 센서 열 확인 전 정확한 목록 not found. 자연대류→강제대류 전이는 별도 시험이다. 현재 켜져 있는 엔진의 모델과 동일 차수/경계 조건을 baseline으로 동결하고 접촉 추정 모델, 또는 전달 임피던스 중첩 baseline과 비교한다. 동일 입력·초기화·보류 데이터에서 센서별 RMSE, 최대 오차, 고속/저속 구간별 RMSE, 신뢰구간 및 양의 상호 컨덕턴스 조건을 보고한다. 실제 원자료 fitting 수치 not found (다운로드 실패).
3. **Dryad 검증:** 분석 노트북 재실행으로 두께별 저항과 불확실성을 추출하고, 재계산값과 저자 결과를 비교한다. 두께 전체 또는 특정 시편을 통째로 보류한다. 독립 계면 기준이 없는 경우 접촉 저항 합만 비교하고 개별 R 확정 금지. r'' 측정과 열유속 교정의 CI 및 오차 공분산을 저장한다. 실제 재계산 결과 not found.
4. **최종 실물 검증:** 우리 목표 조립체에서 계면 양측 계측과 개별 전력 W를 기록하고 동일 접촉 조건에 대한 독립 R 또는 R 합을 얻는다. 실제 용도 허용치 epsilon_T [K], epsilon_max [K], R 상대 CI 폭 epsilon_R [무차원]는 시험 전에 정한다. 승인 수치 not found. 독립 측정과 불일치, 비닫힌/분리된 다봉 CI, 보류 허용차 초과, 압력/온도 변경에서 재현 실패 시 물리 R 사용을 기각한다. 보류 온도만 통과하면 predictive_only이지 contact_validated가 아니다.

CI 계산 일반식: 잔차 공분산 Sigma [K²]를 고려한 J=r^T Sigma^{-1}r; local F=S^T Sigma^{-1}S에서 S는 무차원 파라미터에 대한 온도 민감도 [K]. 조건부 선형 오차 분석의 한계는 profile 및 독립 run 수준 재표집으로 보완한다. 프로파일 기반 불확실성과 공통 교정 불확실성의 참고: https://doi.org/10.1093/bioinformatics/btp358 ; JCGM 100:2008 §§5–6, https://doi.org/10.59161/JCGM100-2008E . 독립 물리 측정 없이 표준 오차만으로 참값 일치를 입증할 수 없다.

## 7. 엔진에 등록할 증거 패키지와 승인 단계 (본 연구 제안)

~~~yaml
evidence_id: P102-POLIMI-2019-v2
kind: measured_transient
source_url: https://doi.org/10.5281/zenodo.3345878
license: CC-BY-4.0
file: release.tar.gz
md5: d399debadf28ed5ed494ea3bae887581
archive_verified: false
role: candidate_validation
contact_R_reference: null
independent_accuracy_accepted: false
~~~

모든 자료에 manifest를 만들고 원본 식별자, 권리, checksum, units, 관측 위치, 입력/출력 정의, sample clock, geometry_hash, assembly_id, condition_id, calibration_id, run_id와 split_id를 기록한다. 외부 솔버와 데이터 가져오기, 물리량 검증, 교정/보류 판정, 실제 사용 승인은 별도 로그를 유지한다. FMI 상태 복원과 파라미터 변경을 혼동하지 않고 버전·상태·교정의 해시를 남긴다. FMI 상태/변수 및 기능 플래그 참고 https://fmi-standard.org/docs/3.0/ . PEtab의 모델/조건/관측/파라미터 구분 https://doi.org/10.1371/journal.pcbi.1008646 . 3D-ICE와 HotSpot은 별도 실행기 검산, pyPESTO는 외부 목적함수 식별 계층으로 둔다.

이번 조사의 우선순위는 (1) MPSoC 실측 CSV 확보 및 다중 가진 보류, (2) D5470 원자료와 분석 노트북 및 CAD 확보, (3) 세 노드 다봉 회귀 자동화, (4) 목표 장비 독립 계면 시험이다. 기존 TCLab 1,202점과 gypsum 37점을 대체/삭제하지 않고 별도 실험 증거를 확장한다. 자료의 점 수가 늘어났다는 이유로 엔진 성숙도 65/100이나 독립 실험 정확도 점수를 자동 갱신하지 않는다.

## 8. 조사 한계 및 판정 공개

- 검색은 이번 채팅에서 직접 수행했고 기존 P102 일반 보고서의 URL 목록 및 결론을 비교했다. 새 핵심 자료 위주로 선정했으며 일부 공통 정의/통계 기준만 재사용했다.
- Polimi 논문 PDF 본문은 열었으나 screenshot cache miss; Dryad, Kassel, MDPI 일부 본문 직접 열기 cache miss/429, PMC 일부 CAPTCHA가 발생했다. 이 경우 공개 검색 본문, 기관 메타데이터, 출판사 초록에서 확인한 내용만 사용했다. PDF 그래프의 수동 판독 수치나 확인하지 못한 표 값은 만들지 않았다.
- 실행 환경에서 Zenodo 다운로드 시 DNS 오류(could not resolve host)가 발생했다. 따라서 대형 아카이브 내부를 읽거나 실측 적합을 실행하지 못했다. 공개 접근/권리는 제공 기관 메타데이터 수준의 확인이다. 파일 크기는 레코드 표시값이며 자체 측정이 아니다.
- 합성 시험의 세 노드 토폴로지, 계수, 시간, 잡음, seed, 파라미터 범위, 학습/보류 입력은 조사자가 선택했다. M0/M1은 동시에 가진과 센서 수가 변하고 샘플도 증가한다. 국소/전역 비식별성 차이를 검출하려는 시험이지 현장 통계적 유의성 또는 계측 비용의 최적 설계 시험이 아니다. 프로파일은 제한 범위와 두 시작점을 이용한 수치 검사이며 임의 비선형 모델의 모든 최솟값을 보장하지 않는다.
- 사용자가 요구한 동일 실물의 독립 접촉 R 참값, 다중 입력 조합, 교정된 W 및 미사용 과도 기록이 모두 존재하는 완전 공개 벤치마크: not found. 조사한 공개 파일 중 서로 다른 장비의 두 자료를 동일 정답지로 합치지 않는다. 전체 실험 계수/압력/표면 상태의 범용 이전 범위: not found. 새 자료는 검증 후보이며 독립 정확도 승인 아님.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 출처

| 우리 사례에 대한 변경 권고 | 근거 URL |
|---|---|
| 기존 TCLab 외에 39실험/16열원 MPSoC를 다중 열원 온도 응답의 우선 실측 후보로 등록 | https://doi.org/10.5281/zenodo.3345878 ; https://hdl.handle.net/11311/1099255 |
| D5470의 원시 계측·CAD·분석 코드로 벌크와 접촉 저항 합 및 계측 불확실성 검증을 별도 수행 | https://doi.org/10.5061/dryad.mcvdnckck ; https://doi.org/10.1016/j.expthermflusci.2025.111636 |
| 압력·온도·표면·형상 조건별 r'' 레코드를 저장, 다른 계면으로 무조건 이식 금지 | https://doi.org/10.3390/technologies14010041 ; https://ntrs.nasa.gov/search.jsp?R=19860021906 |
| 국소 SVD 통과만으로 식별 승인 금지, 대칭 다봉 profile 및 보류 혼합 입력 시험 | 본 보고서 §6 재현 코드 및 https://doi.org/10.1093/bioinformatics/btp358 ; https://doi.org/10.1093/bioinformatics/btad711 |
| FEM 합성 자료는 topology/복원/에너지 회귀로 한정, 실험 정확도와 분리 | https://github.com/henkuailederen/Multi-topology-Dataset ; https://huggingface.co/datasets/HaomingLuo/AgentFEM-Controlled-Transient-Heat |
| 칩 열모델 별도 검산에 HotSpot/3D-ICE, 추정에는 pyPESTO, 실험 계약에는 PEtab 참고 | https://github.com/uvahotspot/HotSpot ; https://github.com/esl-epfl/3d-ice ; https://github.com/icb-dcm/pypesto ; https://doi.org/10.1371/journal.pcbi.1008646 |
| 라이선스·checksum·원자료 접근 수준 및 미실행 검증 기록, 실측 승인 전 자동 승격 금지 | https://zenodo.org/records/3345878 ; https://datadryad.org/terms ; https://rightsstatements.org/page/InC/1.0/ |
