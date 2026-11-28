---
id: M123-webgpt-data
question_id: M123
domain: manufacturing-processes
source: webgpt-data
title: 스크루 압출의 토출량과 다이 압력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SCREW_EXTRUSION 행의 공정 모델·실측 연결 한계
---
# M123 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M123 — 단축 스크루–다이 정상 토출량: 재사용 가능한 측정자료, 수치 벤치마크 및 구현 자산

조사일: 2026-11-29. 대상: TAKT 비반도체 공정 및 공통 물리 엔진. 일반 웹 검색과 GitHub 플러그인으로 조사했다. Deep Research는 사용하지 않았다.

## 0. 결론, 범위, 기존 조사와의 차이

**권고: 스크루 계량부–다이 질량유량 일치 모델의 검증을 (1) 해석해 단위시험, (2) 공개 수치해 비교, (3) 독립 물성 및 조건부 압력/토출량 검증, (4) 자유 운전점의 압력·토출량 동시 실험 검증으로 분리한다.** 하나의 공개 압출 논문이나 CFD 결과를 모든 수준에 대한 정답으로 쓰지 않는다.

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M123/webgpt.md (읽은 blob SHA f98108481f69827b638b5739e6b7bc7e88cdcd4d)를 확인했다. 기존에 정리된 일반 유동 이론, Rathner의 배압 스윕, Bovo의 PVC 연구 및 Herzog의 실측 자료를 반복 조사하기보다는 다음 신규 자산을 중심으로 확장했다.

- Spalding 등의 2006년 크기 확대 실험: 63.5 mm 및 500 mm 스크루의 실측 압력과 서로 다른 계산법의 차이를 수치로 확인 가능하다. https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf
- Fabijański의 2023년 PLA 실험: 두 온도 및 네 회전속도에서 압력·질량·전력의 표를 확보할 수 있다. https://doi.org/10.3390/polym15193878
- Johann 등의 2022년 공급부/전체 압출기 비교: 고체 이송 제한 및 배압 독립성의 반례가 있다. https://doi.org/10.3390/polym14050898
- JKU의 2024–2026년 곡률 채널, 플라이트 누설 및 회귀모델 파일, 실측에 대응하는 비등온 네트워크 계산 파일이 별도 공개되어 있다. https://research.jku.at/en/projects/design-and-optimization-of-wave-dispersion-screws/datasets/
- extrucal의 MIT 구현은 견인 유동 검산에만 직접 유용하고, RheoTool의 GPL 구현은 별도 수치 비교 도구로 유용하다. https://github.com/johnwslee/extrucal ; https://github.com/fppimenta/rheoTool

조사 범위는 단축 연속 열가소성 수지 압출이다. 사출 계량, 금속 소성 압출, 이축 혼련, 슬러리, 불완전 용융을 동일한 계수로 처리하지 않는다. 시뮬레이터의 개별 제품은 연속 질량 흐름을 생산 버퍼와 절단 단계로 연결한다고 가정한다. 실제 프로젝트 장비의 도면, 수지 등급, 계측 불확도와 허용오차는 not found(제공되지 않음).

### 0.1 증거의 등급과 조사 한계

| 표기 | 근거 종류 | 사용 가능 범위 |
|---|---|---|
| A | 가정 안에서 도출한 해석해 | 코드 verification, 단위·부호·보존 |
| E-table | 실험 표/숫자 | 정해진 센서 위치의 실측 비교 |
| E-figure | 실험 그림 | 그래프 수치화 후 비교; 수치화 오차 포함 |
| E-file | 측정 파일 목록과 변수 확인 | 다운로드·스키마·권리 검증 이후 활용 |
| S-file | 수치해 파일 | 축약 근사와 수치모델의 일치; 독립 실험 아님 |
| M-file | 회귀식/계수 파일 | 모델 재현 및 계산 비용 비교 |
| C | 공개 구현 | 코드 비교 및 별도 해석; 실측 검증 아님 |
| not found | 해당 공개 근거 미확인 | 결측을 추정값으로 대체하지 않음 |

확립된 관계는 보존식 및 명시한 경계조건 아래의 해석해이다. 일반화 뉴턴 유체, 무미끄럼 및 등온은 조건부 관행이다. 임의의 압출기에 기하·수지와 무관한 선형 펌프 특성을 부여하거나 압력만으로 토출량을 보증하는 것은 근거 부족이다. 반례 및 모델 비교: Spalding et al. (2006) 위 SPE 원문; Johann et al. (2022) https://doi.org/10.3390/polym14050898 ; Marschik et al. (2021) https://doi.org/10.3390/polym13121919 .

파일 다운로드 링크와 메타데이터, 논문 본문 및 표를 확인했다. Zenodo XLSX 링크를 실제로 요청했으나 웹 도구와 파일 다운로드 모두 실패했다. 따라서 시트 이름, 행수, 측정 셀, 실제 체크섬 일치 여부, 결측값·중복행 검사 결과는 not found이다. SPE PDF 텍스트와 그림 설명은 열람했으나 페이지 이미지 요청은 실패했다. MDPI/PMC 일부 직접 열람은 429/reCAPTCHA로 차단되어 검색에 노출된 원문 표와 본문을 사용했다. 픽셀 디지타이징은 수행하지 않았다. 보고된 크기는 저장소에 표시된 파일 또는 GitHub API 저장소 크기이지 직접 다운로드한 바이트 수가 아니다. 공개 열람과 재배포 허가는 구별한다. 권리 메타데이터가 표시되지 않은 자료에는 CC BY를 추정하지 않는다. 공개된 압출 전용 경쟁대회/공식 리더보드와 전체 실험 코드·센서 교정·독립 물성·다중 속도별 배압 원시값이 함께 들어 있는 단일 패키지는 이번 검색에서 not found이다.

## 1. (a) 데이터 수집 계약: 실제 무엇을 검증하는가

경계는 계량부 시작면 i, 스크루 끝/다이 연결면 h, 다이 출구 o이다. 상류 공급·용융, 어댑터/필터, 인취를 별도 요소로 식별한다. 스크루 계량부의 압력차는 p_h−p_i, 다이 압력손실은 p_h−p_o이다. 센서가 여러 개이면 센서 위치별 관측량으로 유지하고 평균 압력을 헤드 압력으로 대입하지 않는다. 이 구분에 대한 직접 실험 사례: https://doi.org/10.3390/polym15193878 ; https://doi.org/10.3390/polym10080929 ; https://doi.org/10.5281/zenodo.17672241 .

| 항목 | 저장할 원시값과 SI 단위 | 공개 근거 및 결측 |
|---|---|---|
| 회전수 | 설정 rpm과 실측 rpm, N=rpm/60 [rev/s], 시각 s | Herzog 실측 파일 및 Fabijański Table 2–5: https://zenodo.org/records/17672241 ; https://doi.org/10.3390/polym15193878 |
| 압력 | 센서 ID, 축방향 좌표 m, p_i,p_h,p_o [Pa], 절대/게이지 구분, 범위·교정·불확도 | Herzog 7개 축방향 위치; Spalding Fig.3–4; PLA Fig.1과 Table 2·4. https://zenodo.org/records/17672241 ; https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf ; https://doi.org/10.3390/polym15193878 |
| 형상 | D, h, w, pitch/lead, L_a, flight clearance δ, 다이 land 길이와 R 또는 W,H [m]; 위치 기준 | 스크루 연장부 파일, PLA Fig.1, SPE 형상 본문. https://doi.org/10.5281/zenodo.17673742 ; https://doi.org/10.3390/polym15193878 ; https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf |
| 실제 용융온도 | T_m,T_d [K], 센서 위치, 배럴 설정·실측을 별도 저장 | Herzog 끝단 온도 분포 및 배럴 온도; PLA 실험의 공정 온도는 설정/처리 조건으로 저장. https://zenodo.org/records/17672241 ; https://doi.org/10.3390/polym15193878 |
| 유변물성 | 독립 rheometer 원시 전단율 s⁻¹, 전단응력 Pa 또는 점도 Pa·s, 온도 K, 측정 지오메트리 및 보정 | HDPE 물성 파일은 전단율–온도별 점도, pvT, 열용량 및 회귀식을 포함한다고 설명. https://research.jku.at/en/datasets/processing-properties-of-the-pipe-grade-hdpe-he3493ls-h/ ; https://doi.org/10.5281/zenodo.17672065 ; PP https://doi.org/10.5281/zenodo.17672111 ; 모세관 규격 공개 설명 https://www.iso.org/standard/80003.html |
| 토출량 | 수집 질량 m [kg], 수집 시작/끝 시각 [s], 평균·반복, 저울 정확도 | PLA 15초 샘플 세 개, Johann 공급부 45초 계량, Herzog 토출시험. https://doi.org/10.3390/polym15193878 ; https://doi.org/10.3390/polym14050898 ; https://zenodo.org/records/17672241 |
| 전력·토크 | P_el [W], 토크 M_s [N·m], 측정 경계(모터/전체), 가열·냉각 분리 | PLA Table 3,5의 유효전력 및 전류; Herzog 토크. https://doi.org/10.3390/polym15193878 ; https://zenodo.org/records/17672241 |
| 공급·용융 상태 | 소재 등급·lot, 공급/용융/충전 여부, 필터·다이 변경, 정상구간 및 안정화 기록 | 공급부 실험과 전체 압출기의 차이: https://doi.org/10.3390/polym14050898 ; 전체 계측·교정 자료를 갖춘 공통 파일 not found |

측정량의 정의(단위변환 및 보존에서 유도):

$$G=\frac{m_b-m_a}{t_b-t_a}\ [\mathrm{kg/s}],\quad G_h=3600G\ [\mathrm{kg/h}],\quad Q=G/\rho\ [\mathrm{m^3/s}].$$

ρ는 해당 위치의 용융밀도 [kg/m³]이다. 펠릿 벌크밀도나 고체 밀도와 구분한다. pvT 자료가 있는 경우 ρ=1/v_spec (v_spec [m³/kg]). 계측 전력의 단위 생산량당 소비량은

$$SEC=\frac{\sum_k P_{el,k}\Delta t_k}{3.6\times10^6\sum_k G_k\Delta t_k}\ [\mathrm{kWh/kg}].$$

P_el은 W, Δt는 s, G는 kg/s이다. 스크루 축동력은 2πNM_s [W]이고, 다이 압력 일률은 Q(p_h−p_o) [W]로서 전기 소비와 동일하다고 가정하지 않는다. 이 식들은 에너지·질량 장부 정의이며, 물리적으로 독립된 손실계수는 not found. 자료 근거: https://doi.org/10.3390/polym15193878 ; https://doi.org/10.5281/zenodo.17672241 .

## 2. (b) 코드 비교에 필요한 최소 방정식과 해석 벤치마크

기존 조사에서 선정한 축약 모델을 재정의하지 않고 테스트에 필요한 정식만 적는다. 스크루 고정 좌표계에서 폭 w, 깊이 h, 나선 길이 L_c, 배럴 하류 속도 U=πDN cosθ (θ는 원주 기준 헬릭스각, tanθ=lead/(πD))를 둔다. 뉴턴 유체 일정 점도 η [Pa·s], 넓은 평행판, 층류·등온·무미끄럼:

$$Q_s=\frac{whU}{2}-\frac{wh^3}{12\eta L_c}(p_h-p_i).$$

첫 항이 견인 유량, 둘째 항이 압력 증가에 반대되는 유량이다. 압력 감소이면 압력 구동 유동이 토출을 돕는다. 원형 다이는

$$Q_d=\frac{\pi R^4}{8\eta_d L_d}(p_h-p_o),$$

넓은 슬릿 다이는

$$Q_d=\frac{WH^3}{12\eta_d L_d}(p_h-p_o).$$

H는 전체 간격이며, Q_s,Q_d는 m³/s, 기하 변수는 m, 압력은 Pa이다. 출처: Marschik, Roland, Osswald (2022), Polymers 14, 875, 식 46–50, https://doi.org/10.3390/polym14050875 ; Spalding et al. (2006), SPE ANTEC 52, 792–795, https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf . 뉴턴 형상계수 F_d,F_p는 채널의 측벽 영향용이며 전단박화에 자동 이식하지 않는다.

스크루와 다이의 물성값이 서로 다르면 질량으로 연속을 강제한다.

$$F(p_h)=\rho_sQ_s-\rho_dQ_d=0,\qquad \Delta m=G^*\Delta t.$$

일반화 뉴턴 power law의 응력 구성식을 쓰면

$$\tau=K(T)|\dot\gamma|^{n-1}\dot\gamma,\quad K(T)=K_0e^{-\beta(T-T_0)}.$$

τ [Pa], K_0 [Pa·sⁿ], β [K⁻¹], n 무차원, γ̇ [s⁻¹]. 평행판의 운동량 균형을 직접 적분하는 독자 유도:
$$g=(p_h-p_i)/L_c,\quad s(\tau)=\operatorname{sgn}(\tau)(|\tau|/K)^{1/n},$$
$$U=\int_0^h s(\tau_0+gy)dy,\quad Q_s=w\int_0^h(h-y)s(\tau_0+gy)dy.$$

τ_0 [Pa]는 미지 벽응력, g [Pa/m]. 단조 근 찾기로 τ_0를 구한 뒤 p_h의 연속 조건을 푼다. 원형 다이의 완전 발달 power-law 해(응력 분포 τ(r)=−(p_h−p_o)r/(2L_d) 적분, 양의 압력차):
$$Q_d=\frac{\pi n}{3n+1}R^{3+1/n}\left(\frac{p_h-p_o}{2K_dL_d}\right)^{1/n}.$$

n=1일 때 뉴턴 해로 환원되는지를 시험한다. 전단박화에서 견인과 압력 구동을 따로 계산 후 단순 중첩하는 것은 일반적으로 정확하지 않다. 곡률·누설·횡유동 데이터와 비교하는 이유도 여기에 있다. 근거: https://doi.org/10.3390/polym13121919 ; https://doi.org/10.3390/polym14050875 ; SPE 2006의 서로 다른 해법 비교(위 원문).

### 2.1 재현 가능한 해석해 fixture(본 보고서 생성, 실측 아님)

폭이 무한한 이상 평행판 근사의 단위시험이다. 유한 폭 실제 장비의 정확성을 주장하지 않는다. 선택한 수치: w=W=0.01 m, h=H=0.001 m, L_c=L_d=0.1 m, U=0.1 m/s, η_s=η_d=100 Pa·s, ρ=800 kg/m³, p_i=p_o=0 Pa(게이지), 누설 없음. 식의 직접 대입 결과:

| 검사 | 기대값 | 판정 대상 |
|---|---:|---|
| 배압 없는 스크루 견인유량 | 5×10⁻⁷ m³/s | 부호와 단위 |
| 스크루/다이 각 전도도 | 8.333333333×10⁻¹⁴ m³/(Pa·s) | h³ 및 길이 적용 |
| 연립 운전점 p_h | 3 MPa | 연속 조건 근 |
| Q_s=Q_d | 2.5×10⁻⁷ m³/s | 질량 보존 |
| G_h | 0.72 kg/h | 밀도 및 시간 변환 |
| 30 s 출력 질량 | 0.006 kg | 이산 단계 누적 |

추가 해석 테스트: n=1 환원, Δp_s=0 순수 견인, N=0인 압력 구동 방향, 압력차에 대한 단조성, 경계 밖 상태 표시. 수치 허용오차 예시는 상대 10⁻⁶(정확한 해에 대한 코드 검사에만 쓰는 제안)이고 실험 정확도의 기준은 아니다. 해석식 근거는 위 리뷰이며 표의 수치는 본 보고서 유도이다. 실행 결과와 회귀 테스트 통과 여부는 not found(코드 미실행).

## 3. (c) 신규 공개 실험과 계수: 모델의 작동 범위를 판별하는 데이터

### E01. 2006년 SPE 크기 확대 비교 — 독립 실험 기반 조건부 압력 벤치마크

Mark A. Spalding, Greg A. Campbell, Fredrick Carlson, Kambiz Nazrisdoust (2006), Using Extreme Barrel Diameters to Verify the Numerical Simulation of Single-Screw Extruders, SPE ANTEC Technical Papers 52, 792–795. 공식 SPE 압출부 공개 원문:
https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf

원문 Resins, Experimental Data, Tables 1–3 및 Figs.1–4에서 얻는다. 공개 PDF 1개, 정확한 바이트 크기 not found, 재배포 라이선스 not found(무료 열람을 CC 라이선스로 해석하지 않는다). 그래프의 원시 디지털 데이터/반복값/압력 트랜스듀서 정확도 not found.

Table 1의 power-law 계수 및 온도 기준:

| LDPE 등급 | K_0 [Pa·sⁿ] | n | β [K⁻¹] | T_0 [°C] |
|---|---:|---:|---:|---:|
| 0.8 MI | 9720 | 0.41 | 0.00913 | 210 |
| 2 MI | 7361 | 0.48 | 0.0157 | 190 |

논문의 점도식 (1)을 본 보고서 K_0 표기로 바꾸었다. Figs.1–2는 온도별 전단 점도 곡선을 제공한다. 유변계 모델·교정 성적서 및 개별 점도 표 not found. 본문 약 210°C의 용융밀도 740 kg/m³, 열전도율 0.18 W/(m·K), 비열 1260 J/(kg·K)가 제시된다. 두 수지에 해당하는 조건부 값이며 범용 고분자 물성이 아니다. 출처: 동일 원문.

| 시험 | 입력·관측 조건 | 실제 자료 위치 |
|---|---|---|
| 63.5 mm, 2 MI LDPE | 21 L/D, 단일 사각 피치, 계량부 깊이 3.18 mm 및 7D 길이, 간극 0.07 mm; 배럴 150/177/205°C; 40/60/80 rpm | Fig.3 범례 28/41/52 kg/h 및 축방향 압력곡선; Table 2의 60 rpm 계량부 압력구배 −0.96 MPa/D |
| 500 mm, 0.8 MI LDPE | 용융 공급 225°C, 0.1 MPa; 배럴 190°C; 46 rpm, 11800 kg/h; 3.1D 길이 계량부 깊이 27 mm, 간극 0.5 mm, 이중 플라이트 | Fig.4 및 Table 3: 시작점에서 5.6D 위치 실측 6.4 MPa |

동일 원문 Tables 2–3에서 63.5 mm의 유사 뉴턴 Tadmor 압력구배는 −1.3 MPa/D, unwrapped 3D FEA −1.1, wrapped 3D FEA −1.0이다. 실측 대비 부호 있는 오차는 각각 −0.34, −0.14, −0.04 MPa/D(표의 차이 계산). 500 mm의 유사 뉴턴 결과는 15 MPa로, 실측 6.4 MPa 대비 +8.6 MPa, +134.375%의 상대 오차이다. 3D FEA는 보고 정밀도에서 6.4 MPa이다. 이러한 결과는 한 논문의 특정 수지·형상에서의 관측이며 모든 큰 스크루의 보편적 오류율은 아니다. 서로 다른 수지 등급도 사용했기 때문에 지름의 단독 인과효과로 해석하지 않는다.

**재사용 범위:** N,G,경계압·온도와 독립 물성에서 센서 위치 압력 또는 구배를 조건부로 예측하는 시험. 500 mm 시험은 용융 공급량이 입력이다. 따라서 스크루–다이 자유 토출량의 독립 검증으로 채택하지 않는다. 정상 도달 시간·다이 land 형상·실측 불확도 not found.

연결된 현대 재현 자료 E01-S: Daniel Herzog (2025), Zenodo v1, https://zenodo.org/records/17209049 ; 파일 Experimental_model_validation_Spalding.xlsx, 65.7 kB, 저장소 MD5 316ddd75aacbccbbc6e59681ec6a4416, CC BY 4.0. 여기에는 2006년 실험을 대상으로 한 3D 비선형 곡률 채널 및 2D 누설을 사용하는 비등온 네트워크의 모사 압력·온도 프로파일이 들어 있다고 설명한다. 이를 2006년 원시 실측 파일로 오인하지 말 것. 동일 실험에 대한 세대 간 모델 비교가 가능하지만, 셀 및 원시 코드 not found.

### E02. PLA 압출기의 압력·유량·전력 표 — 표 형태의 다중 속도 운전점

Mariusz Fabijański (2023), Study of the Single-Screw Extrusion Process Using Polylactide, Polymers 15(19), 3878.
https://doi.org/10.3390/polym15193878 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10575316/ .

공개 논문 15쪽, §2, Fig.1, Tables 2–5. 파일 크기 및 원시 CSV/XLSX, 이 조사에서 확인한 원시 데이터 라이선스 not found. 논문은 공개 접근 가능하나 해당 별도 데이터 재배포 권리를 확인하지 못했다.

T-45, D=45 mm, L/D=27, 20 mm 폭×2 mm 두께의 평판 성형 다이, Ingeo 4043D PLA. 처리 조건 180°C와 200°C 각각 20,40,60,80 rpm; 저울로 15 s마다 샘플 3개 계량. 사전 건조 90°C/48 h. 아래는 Fig.1의 센서 ID를 보존하여 Tables 2–5의 요약값을 재배열한 것이다(측정 원시 시계열은 아님).

| T 조건 [°C] | rpm | G [kg/h] | p_50 [MPa] | p_49 [MPa] | p_22 [MPa] | p_21 [MPa] | 전력 [kW] |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 180 | 20 | 9.36 | 5.5 | 12.0 | 13.0 | 10.5 | 4.0 |
| 180 | 40 | 17.09 | 13.0 | 18.0 | 29.0 | 15.0 | 5.5 |
| 180 | 60 | 25.83 | 18.0 | 25.5 | 36.0 | 22.0 | 7.3 |
| 180 | 80 | 34.48 | 21.5 | 31.0 | 36.0 | 21.0 | 9.0 |
| 200 | 20 | 9.85 | 5.5 | 8.0 | 9.5 | 6.0 | 3.8 |
| 200 | 40 | 18.54 | 10.0 | 15.0 | 18.0 | 12.0 | 5.0 |
| 200 | 60 | 27.58 | 14.5 | 21.0 | 27.0 | 17.0 | 6.8 |
| 200 | 80 | 36.37 | 18.5 | 25.0 | 31.0 | 19.0 | 8.8 |

출처: https://www.mdpi.com/2073-4360/15/19/3878 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10575316/ (Tables 2–5).

주의: Table 3·5의 Pressure 열은 여러 압력의 평균이므로 p_h로 사용하지 않는다. 센서 21 위치와 다이 경계 대응은 Fig.1 확인 후 결정한다. Table 6·7에서 계산한 점도는 동일 공정의 압력/유량에서 계산된 값이므로 독립 물성으로 간주하지 않는다. 예를 들어 180°C의 80 rpm에서 p_21은 60 rpm보다 작고 p_22는 동일하다. 두 점을 임의로 단조화하지 말고 원자료와 정상화·미용융 여부를 검토한다. 논문 자체도 낮은 온도 조건의 흐름 방해를 논의한다. 전력의 측정 범위, 정확도, 개별 계량 샘플 산포, 실제 국소 용융온도 및 완전한 독립 die/스크루 계수는 not found. 따라서 조건별 추세 및 장부 검산으로 적합하며 순수 계량부 물리계수의 독립 검증에는 불충분하다. 출처 동일.

### E03. 공급부 제한과 배압 독립성 — 모델 선택 게이트용 반례

Kai S. Johann, Stephan Mehlich, Marcus Laichinger, Christian Bonten (2022), Experimental Investigation of the Solid Conveying Behavior of Smooth and Grooved Single-Screw Extruders at High Screw Speeds, Polymers 14(5), 898.
https://doi.org/10.3390/polym14050898 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8912641/ .

원문 18쪽, §2–3.5, Fig.3, Figs.6–12, Tables 2–3. PDF 공개, 별도 원시 데이터 파일·정확한 파일 용량 및 데이터 라이선스 not found. Data Availability Statement는 해당 없음으로 기재된다.

- 분리 공급부는 내경 35 mm, 세 종류 배럴, 50–1350 rpm 범위. 수지 및 펠릿 형상을 다르게 하고 45 s 동안 나오는 펠릿 질량을 잰다. 저자가 보고한 독립 계열 최대 편차 5%는 재현성 지표로 사용한다. 스프링 배압 장치의 평균 압력은 최대 80 bar, 시간 변동 표준편차 약 2 bar(Fig.3). 이 값은 압력계 교정 불확도가 아니다.
- 전체 압출기 비교 Fig.12(a)는 PE에서 50 bar, Fig.12(b)는 나선 홈 공급부 PP에서 50/100/200 bar 조건의 여러 rpm에 대한 실제 토출 곡선이다. 해당 PP 시험에서 배압 증가에 따른 토출 저하가 나타나지 않았다는 보고가 있다. 일반 매끈한 계량부의 견인–압력 식이 곧 전체 기계의 G(N,p_h)이라는 가정을 반박한다.
- 매끈한 공급부를 전체 매끈한 압출기와 비교하면 28–48% 차이가 보고된다. 일부 고체 이송 조건은 고속 비선형, 펠릿 뭉침, 토크 제한으로 실험 자체를 수행하지 못했다. 결측은 0 생산량 데이터로 변환하지 않는다.

동일 출처 §2–3.5. 중요한 계측 한계: ±2 bar는 스프링으로 고체를 누르는 장치의 변동으로, Fig.12 용융 다이의 압력센서 정확도로 이식 금지. 전체 용융부 센서 교정 정확도, 각 점의 원시 반복값 not found. 고체 공급부 데이터와 실제 용융 압출기 데이터에 별도 태그를 붙인다. 설계 제안: feed-limited/fully-filled-melt 분기를 먼저 결정한 후 모델을 적용한다.

### E04. 직접 배압 스윕 — 기존 조사 출처를 보완하는 필수 앵커

Raffael Rathner, Claudia Leimhofer, Wolfgang Roland, Alexander Hammer, Bernhard Löw-Baselli, Georg Steinbichler, Sabine Hild (2022), Improving Layer Adhesion of Co-Extruded Polymer Sheets by Inducing Interfacial Flow Instabilities, Polymers 14(3), 587.
https://doi.org/10.3390/polym14030587 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8838223/ .

§2.2.2, Table 4, Fig.4(a,b)는 PP 및 PP/탈크에 대하여 조절 밸브를 사용한 8 속도×12 배압=96 조건의 측정, 조건별 3회 평균을 제공한다. 10–150 rpm 및 25–300 bar(2.5–30 MPa), Fig.5는 측정–회귀 비교, Tables 5–6은 회귀계수이다. 원시 반복 표/저울·압력센서 교정 자료 및 별도 데이터 라이선스 not found. 논문 1개, 파일 크기 not found. 데이터 획득 시 Fig.4의 측정 곡선과 Fig.5의 산점도만 측정으로 등록하고 회귀식 생성값은 합성으로 분리한다. 저자의 58/38 무작위 분할은 속도 전체 보류와 다른 검증이다.

비교 대상 E03의 홈 공급부에서는 다른 배압 반응이 나타나므로, E04로 학습한 특성곡선을 E03에 외삽하지 않는다. 출처: https://doi.org/10.3390/polym14030587 ; https://doi.org/10.3390/polym14050898 .

추가 계측 참고: E. Bovo, M. Sorgato, G. Lucchetta (2023), Digital twins for the rapid startup of manufacturing processes: a case study in PVC tube extrusion, International Journal of Advanced Manufacturing Technology, https://doi.org/10.1007/s00170-023-11906-z . 기존 보고서가 정리한 Fig.8 다이별/속도별 압력–토출량, 원시 파일 not found, 압력 계측 ±0.25% full scale 및 반복성 수치의 원문 확인 경로이다. 별도 데이터 라이선스/파일 크기 not found. 이 계기 오차는 PVC 실험에만 적용하며 E01–E04에 전용하지 않는다. 정확한 모든 계측기의 합성 불확도를 갖춘 다중 속도·다중 배압 데이터는 not found.

## 4. 공개 재현 패키지: 파일 단위 인벤토리

### 4.1 JKU의 측정·물성·기하·계산 결과 묶음

기존 조사에서 언급한 실측 XLSX를 기준으로 새로 대응 계산 파일을 찾았다. 각 DOI는 데이터 버전이며 출처마다 권리와 파일 크기를 별도 기록한다. 다운로드할 때 Zenodo Files의 해당 파일을 선택한다.

| ID / 저자·연도·저장소 | 파일·크기 및 권리 | 가능한 검증 / 제한 | 원본 URL |
|---|---|---|---|
| D01 Herzog & Roland (2025), Zenodo v2; 데이터 수집 Zeilinger·Weingartshofer | 8 XLSX, 6.8 MB, 파일당 약 849 kB; 라이선스 값 not found(권리 제목만 노출) | 2 수지×4 스크루의 rpm, 온도, 질량 토출, 토크, 축방향 압력 7개, 끝단 온도 분포. 셀 및 교정 불확도 not found. 여러 rpm이지만 단일 고정 배압 시험이므로 배압 스윕 아님 | https://zenodo.org/records/17672241 |
| D01-v1 Herzog & Roland (2024), Zenodo v1 | 8 XLSX, 6.8 MB, 구버전 파일명 screw1–4, 라이선스 not found | 버전 이력 재현; v2와 동일 실험 계열이므로 별개의 독립 검증 데이터로 중복 집계 금지. 정확한 셀 변경 내역 not found | https://zenodo.org/records/10552513 |
| D02 Herzog et al. (2025), Zenodo | HDPE-HE3493LS-H 물성 Excel, 파일 수·크기·라이선스 not found | 전단 점도, pvT, 비열 및 물성 모델 입력. 장비 실측 토출량에서 역피팅한 계수와 분리 | https://doi.org/10.5281/zenodo.17672065 ; https://research.jku.at/en/datasets/processing-properties-of-the-pipe-grade-hdpe-he3493ls-h/ |
| D03 Herzog et al. (2025), Zenodo | PP-RD204CF 물성, 세부 파일 크기·라이선스 not found | D01의 PP 등급 대응 자료; JKU 목록 확인, 개별 셀 not found | https://doi.org/10.5281/zenodo.17672111 ; https://research.jku.at/en/datasets/experimental-process-data-from-throughput-tests-on-a-high-speed-s/ |
| D04 Herzog, Pühringer, Roland (2025), Zenodo | 스크루 연장부 치수 Excel, 정확한 크기·라이선스 not found | 모델 형상 입력, CAD 정합성. 전체 die 형상과 필터 저항까지 있다는 근거 not found | https://doi.org/10.5281/zenodo.17673742 ; https://research.jku.at/en/datasets/dimensions-of-screw-extensions-used-for-validation-experiments-on/ |
| D05 Herzog, Roland, Zacher (2025), Zenodo v2 | 8 XLSX 4.0 MB, CC BY 4.0 | D01과 대응하는 비등온 네트워크 모사 평균 압력·평균 온도 vs 축 위치·rpm. 모델 대 모델 비교이며 E-file 아님. 해석기 코드/메시/셀 미확인 | https://zenodo.org/records/17672291 |
| D06 Herzog (2025), Zenodo v1 | E01-S 65.7 kB, CC BY 4.0 | 2006년 SPE 압력 시험 재계산. 원 실험과 별개의 독립 실험 아님 | https://zenodo.org/records/17209049 |

D01의 PP M2 파일을 얻는 직접 링크:
https://zenodo.org/records/17672241/files/Process_data_PP_M2screw.xlsx?download=1
저장소 표기 MD5 f9e6dacd07fe9b25f20d02d9e23f25c6, 849.3 kB. 같은 조합 D05 파일 Simulation_results_M2screw_PP.xlsx, 360.1 kB, MD5 fe88b10845eb7aef91fe8eb065d18d22, 원본 https://zenodo.org/records/17672291 .

관련 논문: Daniel Herzog, Wolfgang Roland, Christian Marschik, Gerald Berger-Weber (2026), Application of Non-Isothermal Network Theory With Curved-Channel Element Characteristics to Predict Melt Conveying in High-Performance Single-Screw Extruders, Journal of Polymer Science, https://doi.org/10.1002/pola.70118 . 기존 보고서의 프로토콜을 재사용: 50,75,100,125,150 rpm, 초기 평형 ≥15분·이후 ≥10분, 어댑터 280 bar 설정, HDPE 90 s 및 PP 45 s 질량 계량. 이력은 논문 시험 절차이지 XLSX 실제 행을 읽었다는 의미가 아니다. 계량부 실제 시작점의 센서 대응·모든 계기 정확도 및 보정표는 not found.

권리 확인된 D05/D06의 CC BY 4.0 조건은 출처 표시, 변경 사항 명시 등이다. https://creativecommons.org/licenses/by/4.0/ . 다른 데이터 파일에 이를 일괄 적용하지 않는다. D01 다운로드 실패로 데이터값을 대신 만들어 넣지 않았다.

### 4.2 곡률·누설·회귀계수 — 기존 보고서가 다루지 않은 핵심 수치 벤치마크

| ID / 저자·연도·저장소 | 크기·파일·권리 | 사용 및 알려진 제한 | 출처 |
|---|---|---|---|
| S01 Herzog, Marschik (2025), Zenodo v3 | Parametric_study_M3D-curved-generic.xlsx 526.5 kB, MD5 899a2f17d08f5aad0b6b5995c8291cdf; 라이선스 값 not found | 3D 곡률 채널의 무차원 유량, 소산, 평균 전단율 수치해. 다양한 conventional/multiflight 조건. 플라이트 간극 제외. 독립 측정이 아님; 정확한 격자 범위·행수 미확인 | https://zenodo.org/records/16833944 |
| M01 Herzog, Marschik et al. (2025), Zenodo v3 | Models_3D_curved_channel_generic.xlsx 59.5 kB, MD5 361fb13ee7d032e9fa5b00f760ce26f2, CC BY 4.0 | 압력구배→유량, 유량→소산·평균 전단율의 무차원 회귀식/계수. 구간별 모형으로 재사용 가능. 간극·전체 다이 미포함, 보간/외삽 오차를 별도 평가 | https://zenodo.org/records/16834106 |
| S02 Marschik, Roland (2024), Zenodo v1 | Parametric_study_M2D-leakage.xlsx 477.9 kB, MD5 12981b534c45d1604361c33abf360c6d, 라이선스 값 not found | 플라이트 간극 무차원 유량/소산 수치해. 실제 마모·제작오차나 전체 스크루 토출량 검증 아님 | https://zenodo.org/records/10556901 |
| M02 Herzog, Marschik, Roland (2025), Zenodo | Regression models for the leakage flow in screw extruders, 파일명·용량·권리 not found | 누설 회귀식 후보. JKU의 S02 연계 레코드로 확인. 직접 파일 열람 실패, 배포 보류 | https://doi.org/10.5281/zenodo.17403837 ; https://research.jku.at/en/datasets/simulation-data-for-leakage-flow-in-screw-extruders/ |
| S03/M03 Herzog, Roland, Lehner 등 (2024/2026), Zenodo | 2D undercut curved channel 모델 및 수치해, 파일 크기·권리 not found | 구형/신형 버전 및 자료 종류를 정확히 매칭해야 한다. JKU 목록에서 식별, 셀 미확인 | https://doi.org/10.5281/zenodo.10552017 ; https://doi.org/10.5281/zenodo.10552093 ; https://doi.org/10.5281/zenodo.10552094 ; https://research.jku.at/en/projects/design-and-optimization-of-wave-dispersion-screws/datasets/ |
| M04 Herzog, Lehner et al. (2025), Zenodo | Global prediction accuracies XLSX, 크기·권리 not found | 4종 물리 지식 주입 방식의 MAE와 R², 보간/외삽 수치 점에 대해 비교. 공정 실측 오차가 아니다 | https://doi.org/10.5281/zenodo.15043628 ; https://research.jku.at/en/datasets/global-prediction-accuracies-of-knowledge-guided-symbolic-regress/ |
| M05 Herzog, Lehner et al. (2025), Zenodo | Training times and failure ratios, 크기·권리 not found | 회귀 탐색 비용/실패율 비교 후보. 정답 토출량이나 실행코드 공개 확인 not found | https://doi.org/10.5281/zenodo.15044926 ; https://research.jku.at/en/organisations/chemistry-and-polymer-engineering/datasets/ |

S02의 근거 논문: Christian Marschik, Wolfgang Roland, Marius Dörner, Georg Steinbichler, Volker Schöppner (2021), Leakage-Flow Models for Screw Extruders, Polymers 13(12), 1919. https://doi.org/10.3390/polym13121919 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8228144/ . §2.3의 수치 회귀 실험은 학습 4000, 시험 2000, 검증 3231 설계점(합 9231)을 사용한다. 이는 논문 설계점 수이지 XLSX 행수 확인이 아니다. 제안 회귀식은 power-law index n, pitch/diameter t/D_b, 무차원 압력구배 등을 입력으로 한다. 수치 압력구배·유량의 정규화 정의는 해당 논문의 식을 사용하고 다른 3D 파일의 무차원 변수를 이름만 같다고 합치지 않는다.

독자적으로 정의한 최소 비교용 정규화(저자 데이터의 정규화와 동일하다고 주장하지 않음):

$$\Pi_Q=\frac{2Q}{whU},\quad \Pi_p=\frac{h\,\Delta p_s}{L_c K(U/h)^n}.$$

Q m³/s, w,h,L_c m, U m/s(양수), Δp_s Pa, K Pa·sⁿ, n 무차원. 분자/분모 모두 응력인 Π_p 및 유량 비 Π_Q는 무차원. 뉴턴 평행판이면 Π_Q=1−Π_p/6이다. U=0에서는 이 정규화가 정의되지 않으므로 별도의 압력 구동 시험으로 전환한다. 원 데이터 정의를 읽은 뒤 명시적인 변환기를 구현한다. 소산율/전단율까지 모델을 승격하는 근거: https://zenodo.org/records/16833944 ; https://zenodo.org/records/16834106 .

S01과 M01은 같은 데이터 계열이므로 M01의 적합 결과를 S01에 다시 비교하더라도 실험 검증으로 승격하지 않는다. 누설의 합성 수치해 S02는 전체 스크루의 누설 보정치를 독립 측정했다는 증거가 아니다. 회귀 모델의 압력 영역 바깥, 미용융, 벽 미끄럼, 고압 점도 변화의 별도 검증 자료가 없으면 out_of_domain으로 반환한다. 근거: https://doi.org/10.3390/polym13121919 ; https://doi.org/10.3390/polym14050875 .

## 5. 오픈소스·재현 도구 및 경쟁대회

| 후보 | 입수 및 권리, 규모 | 검증 가능한 것 | 검증 불가/결함 |
|---|---|---|---|
| C01 John W.S. Lee, extrucal, GitHub/PyPI | https://github.com/johnwslee/extrucal ; pip install extrucal ; MIT; GitHub API size 3087 KB(저장소 표시 크기, 소스 단독 크기 아님); 학술 venue not found | 견인 유동, 기하 입력 mm→SI, 제품 단면·선속·질량의 연결 | 압력, 점도, 다이 결합 입력 없음. 실제 전체 토출량 검증 아님 |
| C02 F. Pimenta & M.A. Alves, RheoTool (2017 논문 및 후속 GitHub 구현) | https://github.com/fppimenta/rheoTool ; GPL-3.0; GitHub API size 34392 KB; OpenFOAM v9/v7, foam-extend v4.0용 코드 | GNF와 점탄성 유동의 유한체적 계산, 재료 함수 및 독립 채널/다이 계산 | 스크루·다이 완제품 실측 benchmark 패키지 not found. 복잡 수축부에서는 격자 민감도 존재 |
| C03 OpenFOAM, GNU GPL | https://openfoam.org/licence/ ; https://doc.openfoam.com/2312/examples/verification-validation/laminar/planar-poiseuille/ ; 전체 설치 크기 not found | 공개 planarPoiseuille Maxwell 시작유동 케이스 및 해석해 비교 | Maxwell의 과도응답은 power-law 스크루 정상 토출량 측정 자료가 아니다 |
| C04 HeuristicLab, 기호회귀 | https://dev.heuristiclab.com/ (Marschik et al. 2021 및 Rathner et al. 2022가 사용한 도구); 해당 실험 설정 파일·버전별 라이선스·크기 not found | 수치해→축약 식 후보 생성 | 물리적 타당성/외삽 자동 보증 없음. 원 논문의 완전 재현 패키지 not found |

C01은 저장소 README 및 GitHub 플러그인으로 읽은 원본 파일 https://github.com/johnwslee/extrucal/blob/main/src/extrucal/extrusion.py 를 확인했다. 함수 throughput_cal은 채널 폭을 배럴과 뿌리 기준으로 평균하고, F_d 급수의 홀수 항 1–25를 사용한다. 함수 결과는 kg/h이며, 입력 size/depth/pitch/flight width는 mm, density는 kg/m³, rpm은 분당 회전이다. 기본 피치는 D, 플라이트 폭은 0.1D로 가정한다. 이 코드는 Q_p를 계산하지 않는다. 실제 확인한 소스의 숫자 입력 검사 범위 D=5–500 mm, h/D=0.01–0.30, 밀도 300–3000 kg/m³, 플라이트 1 또는 2는 개발자가 설정한 검사 규칙이지 실험으로 검증된 범위가 아니다. 추가 코드 관찰: throughput_table의 클래스 메서드는 Python range의 상한 제외 방식이며 일부 문서 기본값과 구현 기본값이 서로 다르다. 또한 검사 범위가 양의 실제 유효 채널 폭을 별도로 보증하지 않는다. 래퍼에서 입력 양수/형상 일관성·단위·상한 포함 여부를 확인한다. 코드 실행 및 논문의 실측 검증률 not found. 도구의 소스와 라이선스: https://github.com/johnwslee/extrucal ; 위 원본 파일.

C02의 연구 근거: Francisco Pimenta, M. A. Alves (2017), Stabilization of an open-source finite-volume solver for viscoelastic fluid flows, Journal of Non-Newtonian Fluid Mechanics 239, 85–104. https://doi.org/10.1016/j.jnnfm.2016.12.002 . 논문에서 Oldroyd-B 4:1 평면 수축, Re=0.01, β=1/9, De=0–12를 시험하며 높은 De의 모서리 부근 격자 민감도를 보고한다. 여기서 De는 논문이 정의한 무차원 탄성/유동 시간비, β는 용매 점도 비, Re는 관성/점성 비이며 스크루 회귀식의 n 또는 β 온도 계수와 다른 기호이다. 해당 공개 benchmark는 수치 안정성 비교용이지 압출기의 실측 정상 토출량 데이터는 아니다. 공개 도구 문서는 버전 호환 제약과 foam-extend 갱신 중단을 명시한다. 설치·실행 성공 및 소스 기반 전용 스크루 케이스 not found. https://github.com/fppimenta/rheoTool .

C03의 OpenFOAM 예제는 일정 압력구배를 시간 0부터 가하는 1D 격자 문제로, Maxwell 응력 모델의 해석해와 비교한다. 단축 계량부 검증에는 별도 회전벽/이동벽 및 비뉴턴 압력 유동 케이스를 구축해야 한다. https://doc.openfoam.com/2312/examples/verification-validation/laminar/planar-poiseuille/ ; OpenFOAM의 powerLaw 구현 참고 https://cpp.openfoam.org/v4/classFoam_1_1viscosityModels_1_1powerLaw.html . 단위와 저전단 제한 처리의 버전별 차이는 실제 코드 확인 후 비교한다.

코드 사용 제안: MIT 코드의 필요한 계산을 출처와 권리 고지와 함께 참고하고, GPL CFD는 별도 실행 프로세스로 오프라인 검산을 우선 고려한다. 배포 형태에 따른 실제 의무는 라이선스 전문과 결합 방식으로 검토한다. GPL 분리 실행만으로 법적 문제가 자동 해소된다는 주장은 하지 않는다. https://github.com/johnwslee/extrucal ; https://github.com/fppimenta/rheoTool ; https://openfoam.org/licence/ .

ExSim은 JKU 연구 프로젝트의 2026년 포스터 제목에서 melt conveying 계산 도구로 확인된다. https://research.jku.at/en/projects/design-and-optimization-of-wave-dispersion-screws/ . 실제 공개 소스, 설치 파일, 라이선스, 크기 not found. 또한 Luna, Maya, Chejne (2026), Dynamic modeling and simulation of mass, momentum, and energy transfer in a single-screw plastic extrusion process, Multiscale and Multidisciplinary Modeling, Experiments and Design 9, 127, https://doi.org/10.1007/s41939-026-01181-2 는 DAE 모델과 산업 PP 검증을 설명하지만 데이터는 요청 시 제공이라고 명시한다. 논문 CC BY 4.0, 원시 데이터 파일/코드·크기 not found. 둘 모두 이번 릴리스의 공개 수치 fixture로 채택하지 않는다.

### 5.1 인접 고장 데이터: 정상 모델의 금지 영역

Corentin Ferreira, Ben Ko, Wen Li, Kevin Otto (2026), The University of Melbourne – Extrusion Filter RUL Dataset, Zenodo v1, https://zenodo.org/records/20710452 . 60회 run-to-failure, 93.5 MB, Extruder_Current.zip 93.3 MB(1 kHz), Extruder_Parameters.zip 198.3 kB(1 Hz 온도·모터 변수), Labels.csv 823 bytes. Filabot EX6 단축, LLDPE 6101 및 calcite 오염, 1.75 mm 필라멘트 다이. 라이선스 값 및 원시 파일 검산 not found. 파일 설명에는 시간별 압력과 유량이 필수 측정항목으로 제시되지 않는다. 따라서 정상 스크루–다이 정답 유량이나 유압 저항의 독립 보정에 사용하지 말고, 필터 막힘/파열의 이벤트 분류와 정상 모델 사용 중단 게이트의 후보로만 둔다. 별도 데이터 릴리스가 있을 수 있으므로 DOI 버전·실험 중복을 확인해야 한다. 관련 데이터 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13595067/ 은 다른 Zenodo 레코드를 가리킨다. 두 레코드를 독립 실험 120회라고 합산하지 않는다.

공개 압출 운전점 대회·독립 평가 서버·표준화된 screw–die 실측 학습/시험 benchmark suite는 not found. 검색 범위는 Zenodo/JKU, SPE, 학술 논문, GitHub의 single screw extrusion/pressure throughput/benchmark/competition/open-source 키워드였다. RheoTool 수축유동 benchmark, JKU 수치 회귀자료 및 위 실측 논문은 공개 비교 사례이지 공식 대회가 아니다.

## 6. (d) 압력–토출 곡선의 활용 가능성 및 불확도

| 원자료 | 독립 변수 | 관측 출력 및 위치 | 기기·통계 한계 |
|---|---|---|---|
| E04 Rathner | 8 rpm×12 배압 | Fig.4–5의 고정 rpm별 배압–G | 반복 3회 평균, 저울·압력계 정확도 not found; https://doi.org/10.3390/polym14030587 |
| E03 Johann | 여러 rpm, 전체 PP 다이 배압 50/100/200 bar | Fig.12(b)의 G; 공급부 비교 Figs.6–11 | 고체 공급부의 최대 반복 편차 5%, 스프링 압력 산포 약 2 bar를 용융 다이 계기 정확도로 혼동 금지; https://doi.org/10.3390/polym14050898 |
| E02 Fabijański | 4 rpm×2 온도 | Tables 2–5 센서별 p 및 G | 다이 고정, 배압 독립 스윕 아님, 3회 15 s 계량, 교정 불확도 not found; https://doi.org/10.3390/polym15193878 |
| E01 Spalding | 3 rpm(소형); 대형 1점 | Fig.3, Tables 2–3의 압력·G | G가 조건부 압력 모형의 입력; 계기 정확도 not found; https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf |
| D01/D05 Herzog | 다중 속도, 고정 어댑터 배압 | XLSX 실측 및 대응 계산 | 실제 셀 not found, 별도 raw/calibration 확인; https://zenodo.org/records/17672241 ; https://zenodo.org/records/17672291 |
| Bovo PVC | 여러 속도/다이 | Fig.8 | 저자 요청 자료, PVC 전용 계측 사양; https://doi.org/10.1007/s00170-023-11906-z |

결론: 여러 속도별 독립 배압 스윕을 다룬 원자료는 그림으로 확보 위치가 확인된다. 모든 불확도가 포함된 기계 판독 원시 표는 not found. 이 조사에서 그림의 좌표를 숫자로 추출하지 않았으므로 그림 데이터의 숫자 범위를 추가로 만들어 제시하지 않는다. 파일 크기·표의 행수·물성 계수의 범위·적용 가능한 운전 영역은 각각 별도의 메타데이터다.

## 7. (e) 보류 검증 계약 및 재현 방법

### 7.1 보류 시험의 계층

모델을 선택하기 전에 입력과 정답을 별도 파일/권한으로 분리한다. 위 문헌 수치가 이미 공개되었으므로 완전한 blind 시험이 아니다. 별도의 검증 담당자가 보류 출력값을 숨기고 모델 코드와 허용오차를 먼저 고정하는 절차를 제안한다. 아직 보류 계산·합격 판정은 미수행(not found).

| 시험 ID | 입력 이력과 보류 단위 | 예측 대상/오차 단위 | 증거 등급 |
|---|---|---|---|
| H-A | §2.1 일정 경계, 30 s 및 분할 2×15 s; 독자 생성 | p_h [Pa], Q [m³/s], Δm [kg] | 해석 단위시험 |
| H-S | S01 데이터가 확보되면 하나의 기하/aspect ratio 계열 또는 압력 영역 전체를 보류; M01 자체의 학습 분할과 중복 점 검사 | Π_Q, 소산율·전단율의 원저자 정의; MAE 무차원 | 수치 근사 검증, 실제 셀/정확한 그룹 값 not found |
| H-P | E01 500 mm 사례를 통째로 보류: 46 rpm, 11800 kg/h 용융 공급, 입구 225°C·0.1 MPa, 배럴 190°C, 형상 및 Table 1 계수 고정; 정상 구간만 | 5.6D 압력 [MPa], 실험과의 잔차. 정상 안정화 시각 not found | 조건부 압력, 지름·등급 변화 스트레스 |
| H-E | E02 PLA 200°C, 60 rpm 운전점 또는 200°C 계열 전체를 보류(둘 중 어느 분할인지 사전 고정). 원 논문 건조 90°C/48h, 15 s×3 계량; 실제 안정화 시간 not found | G [kg/h], 센서별 p [MPa] 및 P_el [kW]를 서로 독립 출력으로 비교. 독립 물성 부족으로 완전 물리 시험 아닌 조건부/경험모형 시험 | 실측 표 |
| H-D | D01 PP M2의 100 rpm 블록 또는 한 스크루×수지 파일 전체를 보류; 50→75→100→125→150 rpm, 첫 점 ≥900 s, 이후 ≥600 s, 280 bar 조건, PP 45 s 구간; D02–D04로 입력 고정 | 토출량 kg/h 및 경계에 사용하지 않은 센서 압력 MPa; D05는 별도 비교 | 측정 파일 후보, 실제 시트/타임스탬프 not found |
| H-B | E04의 70 rpm에 해당하는 모든 배압 점을 보류. 같은 수지와 형상, 25–300 bar, 다른 속도로만 보정. 도달 이력은 not found | G [kg/h], 독립 속도 블록의 보간 시험 | 실측 그림, 디지타이징 필요 |
| H-FREE | 신규 2 다이×3 속도 이상의 교차 시험(설계 제안), 별도 물성 측정·계량부 입구압/용융온도·다이 출구압 기록, 한 다이 전체 보류 | G [kg/h] 및 p_h [MPa] 동시에 숨긴 뒤 예측 | 자유 운전점의 독립 실험; 해당 공개 완성 자료 not found |

H-P 출처: https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf . H-E: https://doi.org/10.3390/polym15193878 . H-D: https://zenodo.org/records/17672241 ; https://doi.org/10.1002/pola.70118 . H-B: https://doi.org/10.3390/polym14030587 . H-S: https://zenodo.org/records/16833944 ; https://zenodo.org/records/16834106 . 신규 H-FREE의 설계 근거는 E04와 실제 계측 비교를 제공하는 E02 및 https://doi.org/10.1007/s00170-023-11906-z 이다. H-P의 대형 사례에서 이미 연구자가 본 6.4 MPa를 다시 피팅 목표로 사용하면 보류 시험이 아니다. H-E의 60 rpm 값도 본문에 공개되어 있으므로 보류 파일을 분리하는 담당자가 필요하다. H-D에서 280 bar는 입력이므로 p_h에 대한 독립 예측 성공으로 집계하지 않는다.

### 7.2 오차와 사전 허용오차

M개의 보류 관측점, 측정값 y_i, 예측값 ŷ_i, 잔차 e_i=ŷ_i−y_i. 각 출력의 단위를 보존한다.

$$\mathrm{MAE}=\frac1M\sum_i|e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac1M\sum_i e_i^2},\quad
\mathrm{Bias}=\frac1M\sum_i e_i,\quad
\mathrm{MaxAE}=\max_i|e_i|.$$

$$R^2=1-\frac{\sum_i e_i^2}{\sum_i(y_i-\bar y)^2},\quad
\bar y=\frac1M\sum_i y_i.$$

R²는 무차원이고 분모가 0이면 정의되지 않는다. 무차원 RMSE와 실제 kg/h 오차를 섞지 않는다. 수치 회귀 지표 사례: Marschik et al. (2021) §2.3 식 43, https://doi.org/10.3390/polym13121919 ; JKU 전역/국소 비교 https://doi.org/10.5281/zenodo.15043628 .

계측 입력 x_j의 표준불확도 u(x_j), 예측/측정에 대한 민감도 J_j=∂y/∂x_j로 정의하면
$$u_c^2(y)=\sum_j J_j^2u^2(x_j)+2\sum_{j<k}J_jJ_k\operatorname{cov}(x_j,x_k).$$
센서 차압의 예:
$$u^2(p_h-p_i)=u^2(p_h)+u^2(p_i)-2\operatorname{cov}(p_h,p_i).$$
압력 Pa 또는 MPa의 일관된 단위를 사용한다. 수집 질량과 시간을 포함한 유량, 센서 정확도/영점·온도 보정, 실험 산포, 도표 수치화 오차, 계산 수렴 오차를 구분한다. 계측 근거: B.N. Taylor, C.E. Kuyatt (1994), NIST Technical Note 1297, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

사전 계약(본 연구의 제안, 산업 공통 허용 수치 아님):
- 허용 유량오차 T_G=3600 Δm_allow/Δt_plan [kg/h]. Δm_allow [kg]는 계획 생산량 허용 오차, Δt_plan [s]는 계획 구간. 압력 허용오차 T_p [MPa]는 설계 여유 및 제어 요구에서 정한다. 실제 프로젝트 수치 not found.
- 예시(실측 아님): 600 s 계획 구간에서 0.1 kg을 허용하면 T_G=0.6 kg/h. 이 값을 임의 기본값으로 출시하지 않는다.
- 검증 차이의 확대불확도 U_val은 동일 단위로 계산한다. |e|+U_val≤T_y인 경우 보수적으로 통과, |e|−U_val>T_y이면 실패, 나머지 미결. u_val이 확인되지 않으면 판정 미결 또는 불확도 없는 탐색 결과로 분리한다. 별도 RMSE·최대오차 계약도 결과 열람 전에 고정한다.
- 센서 범위, 반복성, 예측 잔차, 교정 정확도, 신뢰구간은 서로 교체 가능한 수치가 아니다. 동일 원시 이력에서 파생된 관측량은 독립으로 간주하지 않는다.
- 측정 위치가 맞지 않거나 회귀 모델의 유효영역을 벗어난 경우 오차를 0으로 처리하지 않고 missing_evidence/out_of_domain으로 보고한다.

검증점의 오차·불확도를 명시하는 근거: ASME V&V 20의 공개 범위 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 이 판정법은 프로젝트 제안이며 규격 인증 또는 산업 표준의 지정 합격식은 아니다.

### 7.3 데이터 입수·동결·비교 절차(실행 계획, 이번 조사에서 파일 파싱 미수행)

1. Zenodo의 버전별 레코드 및 Files를 열어 원본을 read-only로 확보하고, 제공 MD5 검산과 자체 SHA256 기록을 수행한다. 다운로드 실패 시 not found로 남긴다. 예시 D01, D05: https://zenodo.org/records/17672241 ; https://zenodo.org/records/17672291 .
2. 데이터 manifest에는 asset_id, DOI/version, exact_url, source_file, source_sheet, source_cell_range, source_checksum, licence, evidence_kind, material_grade, screw_id, geometry_id, sensor_id, units_raw, units_si, test_condition, input_or_output, steady_window, uncertainty_kind, uncertainty_value 및 licence_status를 둔다. 원문 표에서 읽은 경우 table/figure 번호와 읽은 날짜를 기록한다. 이는 제안 스키마이며 실제 XLSX의 필드라는 뜻은 아니다.
3. XLSX의 숨은 시트·수식·병합셀·축 스케일·누락행·중복키·단위 및 시각 순서를 감사한다. 첫 파싱은 수식 결과와 수식 자체를 비교한다. 동일 센서의 위치/단위가 서로 다른 파일에 동일한지 확인한다. 실측 데이터와 수치해는 별도 저장소 파티션 또는 evidence_kind로 격리한다. D01 v1/v2도 provenance 그룹을 공유한다.
4. 그림만 있는 경우 축의 선형/로그를 확인하고 측정점만 추출한다. 독립 판독자 또는 픽셀 좌표 반복 판독 차를 기록한다. 회귀선과 실측점을 혼합하지 않는다. 예: https://doi.org/10.3390/polym14030587 .
5. S01과 M01의 무차원 정의·표에 적힌 파라미터 범위를 동결한 후 정규화 변환기를 검증한다. S02의 간극 네트워크를 이미 포함했다면 별도 누설량을 중복 차감하지 않는다. https://doi.org/10.3390/polym13121919 ; https://zenodo.org/records/16834106 .
6. 검증 코드는 해석해, CFD/수치해, 실측을 각기 독립된 시험 그룹으로 실행한다. 실측 입력·출력 파일은 분리하고 허용오차·코드 해시·보류 키를 정한 뒤에만 결과를 본다. 하나의 평균 성공률 대신 성공한 시험 수/계획 시험 수, 미결·영역 밖·결측 수를 같이 제공한다.
7. 사용 상태는 analytic_verified, numeric_benchmark_checked, conditional_measurement_checked, free_operating_point_validated, out_of_domain, missing_evidence로 구별한다. 이번 조사에서 실제 TAKT 구현에 부여할 상태는 후보/증거 식별 단계이다. 현지 장비의 승인된 계수 및 검증 통과 결과는 not found이다.

## 8. 운영 한계 및 증거 공백의 최종 판정

| 조건 | 확인된 자료 | 결론 |
|---|---|---|
| 전단박화·형상 확대 | SPE 63.5/500 mm 비교, S01/M01 | 단순 유효 점도 식의 신뢰 범위를 별도 검증. 정확한 범용 D 임계 not found. https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf ; https://zenodo.org/records/16833944 |
| 플라이트 간극 | S02/M02의 수치 모델 | 형상·간극별 수치 비교 가능, 실측 마모계수 범용값 not found. https://doi.org/10.3390/polym13121919 ; https://doi.org/10.5281/zenodo.17403837 |
| 고체 공급 제한 | Johann의 PP·PE·PA 시험 | 전체 장비 특성에 melt-only 모델 자동 적용 금지. https://doi.org/10.3390/polym14050898 |
| 낮은 온도, 비정상 상태 | PLA 두 조건의 표, 동적 DAE 연구 | 공정온도별 구분, 시동/안정화 보편 시간상수 not found. https://doi.org/10.3390/polym15193878 ; https://doi.org/10.1007/s41939-026-01181-2 |
| 막힘 및 파열 | Melbourne 60회 고장자료 | 정상 상태 벤치마크에서 제외하고 게이트/고장분류용. https://zenodo.org/records/20710452 |
| 독립 물성·형상·실측 연계 | JKU D01–D06 | 라이선스와 파일 파싱 후 사용, 데이터 파일만으로 완전한 자유 운전점 검증 아님. https://research.jku.at/en/datasets/experimental-process-data-from-throughput-tests-on-a-high-speed-s/datasets/ |
| 압력·토출량 곡선 계측 불확도 | E01–E04 및 PVC | 원시 반복과 모든 계기의 교정·공분산 포함 단일 공개 데이터 not found. 자료 간 불확도 차용 금지. https://doi.org/10.3390/polym14030587 ; https://doi.org/10.1007/s00170-023-11906-z |

확립: 명시 가정의 해석 유동식 및 보존식, 공개 논문의 조건별 관측 사실. 조건부 관행: 뉴턴 또는 power-law 축약, 형상 보정, 단순 곡선 보간, 네트워크 승격. 논쟁/제약: 회귀 모델의 외삽, 배압에 대한 전체 장비 반응, 고탄성 수축의 수치 격자 민감도. 본 보고서가 임의로 결정한 항목은 검증 등급, 자료 우선순위, 예시 해석 fixture 및 보류 분할 후보와 판정 규칙이다. 사용자의 실제 공정 요구를 대신 확정하지 않는다.

## 9. 이 시각이 우리 프로젝트에서 바꾸는 것 → 출처

| 변경 권고 | 채택 이유와 근거 URL |
|---|---|
| R1. 첫 구현의 견인 유동을 해석식과 MIT extrucal로 독립 검산하고 압력·다이 항은 자체 검증 | https://github.com/johnwslee/extrucal/blob/main/src/extrucal/extrusion.py ; https://doi.org/10.3390/polym14050875 |
| R2. 계수 파일을 새 물리 모델 후보로 등록하되 CFD 수치와 실험 데이터의 상태 태그를 분리 | https://zenodo.org/records/16833944 ; https://zenodo.org/records/16834106 ; https://zenodo.org/records/10556901 |
| R3. 크기 확대 스트레스 시험 추가(63.5 mm, 500 mm), 압력과 유량의 입력/출력 역할 구분 | https://extrusion.4spe.org/wp-content/uploads/2019/01/2006-02-SPE-Extrusion-Division-Best-Paper.pdf ; https://zenodo.org/records/17209049 |
| R4. PLA 8개 운전점의 센서별 p·G·전력 표를 조건부 검증에 등록 | https://doi.org/10.3390/polym15193878 |
| R5. 공급 제한 및 홈 배럴은 모델 선택 게이트로 분리 | https://doi.org/10.3390/polym14050898 |
| R6. 실제 G(N,p) 검증에 기존 다중 배압 자료의 속도 블록 보류; 원시 반복 미확인 표시 | https://doi.org/10.3390/polym14030587 |
| R7. JKU의 실측 8개, 대응 계산 8개, 물성·형상 DOI 및 버전/권리/해시를 하나의 manifest로 연결 | https://zenodo.org/records/17672241 ; https://zenodo.org/records/17672291 ; https://doi.org/10.5281/zenodo.17672065 ; https://doi.org/10.5281/zenodo.17672111 ; https://doi.org/10.5281/zenodo.17673742 |
| R8. RheoTool/OpenFOAM은 독립 채널·다이 수치 검산 도구로 별도 운영 | https://github.com/fppimenta/rheoTool ; https://doi.org/10.1016/j.jnnfm.2016.12.002 ; https://doc.openfoam.com/2312/examples/verification-validation/laminar/planar-poiseuille/ |
| R9. 고장 데이터는 정상 토출량 인증에서 분리 | https://zenodo.org/records/20710452 |
| R10. 결과 열람 전 오차 단위·보류 분할·허용오차를 고정하고, 자유 운전점의 G와 p_h 동시 측정이 확보될 때만 최종 실험 검증으로 승격 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://doi.org/10.3390/polym14030587 |
