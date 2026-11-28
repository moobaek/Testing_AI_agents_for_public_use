---
id: P01-webgpt-data
question_id: P01
domain: common-engine
source: webgpt-data
title: 독립 실측 검증 — 쓸 수 있는 공개 측정 자료와 허용오차를 미리 정하는 법
origin: 공통 엔진 현황(11-23) — 독립 실측 정확도 인정 0건 · 불확실성/실측 피드백 4/10
---
# P01 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 독립 검증을 위한 재사용 가능한 공개 증거: TAKT 공통 물리 엔진

조사 기준일: 2026-11-29. 조사 방법: 일반 채팅에서 웹 검색, 원 논문·기관 저장소·공식 문서 조회. Deep Research 미사용.

## 0. 범위 및 결론

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P01/webgpt.md (조회 blob 4af55955ffa3582e55b2373ffb7f8aaa633a1c97)를 먼저 읽었다. 이미 제시된 단일 엘보 NIST TN2342, Oummadi의 세라믹 건조, 목재 흡탈습, NASA 진공 곡선, Dryad 접촉저항, PillarHall, HAMSTAD 등의 일반 설명을 반복하기보다, **실제로 내려받아 사용할 자료의 목록, 새로운 데이터, 기존 자료의 메타데이터 보강, 데이터의 독립성 및 재현 절차**에 집중한다.

프로젝트 제공 현황(외부 실증 결과가 아닌 자체 잠정 평가): 성숙도 65/100, 불확도·실측 환류 4/10, 독립 실험 정확도 합격 0건. 10 g/s 고정 총유량에서의 기존 배관 실행, TCLab 1,202점 및 석고 37점 비교는 출발점이지 전체 엔진에 대한 합격 증명은 아니다. 석고 첫 가습 구간 종점 RMSE 0.832 g도 사전 합격 기준이 없으면 적합성 판정이 아니다.

**새로운 우선 후보:** Salehi 등의 연속 엘보 Z/U 배치 실측 표, Coffield 등의 엘보 상대 회전 실험, Parker–Smith의 STEP 포함 3채널 열유동 실험, KU Leuven 국제 열습기 비교시험의 4종 벽체 XLSX, Fedchak 등의 동일 형상 7개 진공 용기 탈기 측정. 기존 후보 중에는 Richter–Staněk 목재 데이터의 CC BY 4.0 확인, Dryad 자료의 실제 파일 용량, PillarHall 자료의 광학 계측 한계와 공개 모델 코드 보강이 특히 중요하다.

핵심 판정: 수치 검증(verification), 실험 타당성 확인(validation), 재현성(regression/reproducibility)은 별도 칸이다. 수치적으로 정답을 재현했거나 다른 코드가 같은 값을 내어도 실제 제조 공정과 일치하는지는 별개의 문제다. ASME V&V 20의 비교오차·불확도와 용도별 허용오차를 연결해 합격을 판정하는 규칙은 아래에서 **프로젝트 제안**으로 제시한다. ASME 자체가 모든 시스템에 공통 5% 합격선을 정하는 것은 아니다. 근거: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

### 0.1 증거 등급 및 검색 한계

| 분류 | 뜻 | 허용할 주장 |
|---|---|---|
| E1 | 내려받을 수 있는 측정 파일, 장치·경계·단위·불확도까지 확인 | 그 조건/관측량의 실험 검증 후보 |
| E2 | 원 논문 표, 또는 측정 파일은 있지만 불확도·권리 등 일부 메타데이터 미확인 | 제한된 검증 후보, 메타데이터 보완 필요 |
| E3 | 실험 그림만, 그래프 디지타이징 필요 | 탐색적 비교; 추출오차 별도 |
| A | 해석해·제조해 | 수치 검증 |
| C | 코드 비교·합의해 | 코드 간 일치성 |
| R | 동결 참조 결과·FMU 재실행 | 회귀·재현성 |
| P | 물성·상관식 파라미터 원천 | 입력/교정; 동일 데이터에 대한 독립성 없음 |

등급은 이번 조사에서 제안한 작업 분류이며 공식 표준 등급이 아니다. E1 후보도 실제 파일을 취득해 검토하고 합격시킨 상태는 아니다. 'not found'는 이번 검색 및 열람 범위에서 확인하지 못했다는 뜻이지 존재하지 않는다는 단정이 아니다. 원문이 공개되어도 데이터 재배포 권리는 별도다. 파일 크기는 저장소 표시값으로, 압축 전 행 수가 아니며 내려받은 뒤 해시·실제 행 수를 확인해야 한다. 일부 논문/PDF 접근 제한 또는 화면 확인 실패가 있었으므로 해당 수치는 접근 가능한 원문 텍스트·기관 메타데이터에 한정하였다. 원시 파일 전체 다운로드·실행·재계산은 수행하지 않았다.

## 1. 배관 압력손실, 유량 분배 및 CAD 연계

### 1.1 새 후보: 연속 엘보 간 상호작용과 공간 방향

Salehi, Idem, Sleiti (2017), Science and Technology for the Built Environment 23(7), 1132–1141, “Experimental and numerical study of the pressure loss in two elbows in close proximity” 관련 연구. 원문 식별 DOI: https://doi.org/10.1080/23744731.2016.1268904 ; 표 접근: https://www.tandfonline.com/doi/abs/10.1080/23744731.2016.1268904 ; 본문: https://www.tandfonline.com/doi/full/10.1080/23744731.2016.1268904

- 획득: 출판사 표 2–5의 CSV 다운로드 기능(직관, 단일 엘보, Z형, U형). 전체 본문 접근 제한이 발생했으며 CSV 파일 직접 다운로드·행 수 확인은 하지 않았다. 별도 재배포 라이선스 및 원시 계측 스트림: not found.
- 조건: 공기, 직경 305 mm, 5-gore 엘보, 곡률반경/직경 1.5; 203 mm 형상도 상관식 연구에 포함. 시험 절차는 ASHRAE Standard 120-2015 및 Guideline 2-2005에 기반.
- 관측: 손실계수의 엘보 간 거리 의존성, 단일·연속 배치의 손실 차이. 단일 엘보 실측 K 약 0.12 대 ASHRAE 데이터베이스 값 0.18; 해당 형상 결과이지 일반 엘보 범위가 아니다. Z형은 거리 증가와 함께 손실이 증가하는 경향, U형은 반대 경향이 보고된다. 수치해석의 enhanced-wall k-e 결과는 대체로 15% 이내였다는 해당 논문의 보고이며, 15%가 실험 불확도 또는 우리 합격선인 것은 아니다.
- 불확도: 표에서 K의 95% 불확도를 다룬다. 치수 및 노즐계수 ±1% 항목이 보고된다. 개별 점의 값 및 상관오차는 파일 획득 후 기록; 이번 조사에서 전량 확인 not found.
- 검증 가능: 단일 엘보 K의 단순 합산이 성립하는 범위, 가까운 연속 엘보, 간격과 평면 방향의 효과. 불가능: 임의 분기관·비정상 열유동·물 유동에 그대로 적용. 공기에서의 형상 효과를 우리 물성 모델에 곧바로 전이하지 않는다.

보완 실험: Sleiti, Salehi, Idem (2017), Science and Technology for the Built Environment 23(8), 1212–1223, 속도분포와 연속 엘보; https://doi.org/10.1080/23744731.2017.1285176 . 속도분포는 향후 3D CFD 연결 검증에 활용 가능하나 현재 1D 집중정수 엔진의 직접 관측량은 아니다. 원시 파일 용량·라이선스·전체 불확도: not found.

Coffield, McKeown, Hammond (1997), Bettis Atomic Power Laboratory, WAPD-T-3117, ASME Fluids Engineering Division Summer Meeting, Vancouver. https://digital.library.unt.edu/ark:/67531/metadc685433/

| 항목 | 확보 내용 |
|---|---|
| 다운로드 | UNT/DOE 저장소에서 보고서 PDF, 18쪽 |
| 규모 | 상대 방향 3종 × 엘보 간 간격 7종의 기하 조건; 원시 측정 점수와 혼동하지 말 것 |
| 측정량 | 서로 다른 상대 방향/간격의 연속 엘보 손실, 단일 대비 효과 |
| 불확도·권리 | 점별 불확도와 명시적 데이터 재배포 권리 not found; 정부 계약 보고서라고 무조건 public domain으로 간주 금지 |
| 용도 | 평면 Z/U 이외의 상대 회전에 대한 독립 도전 시험 |
| 제약 | 그림/보고서형 E3, 디지타이징 및 실제 치수·정의 확인 필요; 임의 3D 네트워크 전체 증명 아님 |

권고: Salehi는 기하간 상호작용 모델의 개발 및 교정용으로 일부 간격을 사용하되, 나머지 전체 배치와 Coffield 방향 사례를 별도 동결 검증용으로 분리한다. 동일 표에서 적합시킨 K와 계산값 일치를 E1로 승격하지 않는다.

### 1.2 직관 원시 자료와 NIST의 불확도 표

Santos-Ruiz, Pérez-Pérez, López-Estrada, Puig, Valencia-Palomo 등의 실험 및 재현 패키지: Zenodo v6 https://zenodo.org/records/20025373 ; 논문 (2020), Mathematical and Computational Applications 25(3), 56, https://doi.org/10.3390/mca25030056 ; (2021), Journal of Fluids Engineering 143(5), 051304, https://doi.org/10.1115/1.4049674 .

- 저장소 표시 17.3 kB, MIT, CSV 223 bytes 및 metadata.yml, friction.m, roughness.m 등. 다운로드는 Zenodo 파일 목록.
- 실측 입·출구 압력과 유량, 온도에 따른 점성 등의 입력과 마찰·거칠기 역산 재현에 유용하다. 정확한 행 수, 완전한 계측 불확도, Re 유효범위: not found.
- 중요한 결함 위험: 같은 압력손실에서 거칠기를 역추정해 재현하면 독립 검증이 아니다. 작은 파일이므로 독립 거칠기 값과 다른 운전 조건을 확보해야 한다. E2/P.

기존 보고서의 주요 기준인 Lin, Milesi-Ferretti, Glaeser, Kim (2025), NIST TN 2342: https://doi.org/10.6028/NIST.TN.2342 ; https://www.nist.gov/publications/measurement-and-uncertainty-analysis-pressure-losses-push-connect-elbows-and-couplings . Appendix A 측정 표와 불확도 예산, 물 약 0.6–4.6 m/s, Re 약 10^4–10^5, 3/4-inch push-to-connect fitting. 엘보 K는 Re 약 4×10^4 이상에서 약 1, 커플링 K 약 0.007이라는 해당 시험 결과. 개별 표의 확장불확도(k=2) 사용. 이 두 K와 Salehi의 0.12는 서로 다른 형상·유체·실험이므로 하나의 통합 범위로 설정하지 않는다. CSV 원시 스트림 및 행 수: not found. NIST 자료 이용 조건 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications (미국 정부 작성물과 제3자 저작권 구분).

### 1.3 Tee 및 매니폴드: 유량비까지 있는 자료

Oka, Nozaki, Ito (1996), JSME International Journal Series B 39, 489–498. https://doi.org/10.1299/jsmeb.39.489 . 급격히 결합하는 tee의 손실 실험, 면적비 11.44 및 17.72 등의 조건. J-STAGE 무료 열람 PDF 약 1007 kB; JSME 저작권 표시, 별도 데이터 라이선스·CSV·점별 불확도·행 수 not found. 이 경우 단면적 비와 결합 유동의 정의가 맞아야 한다. 등경 분기 tee에 이 계수를 바로 사용하지 않는다. E2/E3 후보.

NASA Dittrich의 기존 보고서에 있는 여섯 오리피스 면적, 세 매니폴드 기하의 압력손실·분배 실험: https://ntrs.nasa.gov/citations/19720011305 ; https://ntrs.nasa.gov/api/citations/19720011305/downloads/19720011305.pdf . 기존 조사와 중복이므로 보완만 한다. 보고서에서 치수와 분기 위치·유량 정규화 기준을 채택하고 파일화하되, 점별 불확도와 별도 원시 데이터, 개별 권리 확인 not found. 데이터셋 E2/E3.

**Parker, Smith (2020), Utah State University 연구 데이터**: https://doi.org/10.26078/cad3-j806 ; https://digitalcommons.usu.edu/all_datasets/126/ . 이번 추가 조사에서 CAD–물리 매핑에 가장 직접적인 자료다.

| 속성 | 내용 |
|---|---|
| 다운로드 | 기관 저장소의 개별 파일 및 ZIP 목록; 큰 전체 자료는 researchdata@usu.edu 문의 안내 |
| 라이선스 | CC BY 4.0 |
| 규모 | 9 실험 사례, 10 ZIP 폴더(형상 폴더 포함); 일부 순간 유동 파일 약 324000 kB, 전체 압축 용량 not found |
| 형상 | STEP/STL/Parasolid, 상·하 플리넘과 3개 병렬 수직 채널 |
| 계측 | PIV 유속장, 고체 내/공기 열전대, 1 Torr Baratron 차압계; 송풍/채널 열유속 조건 |
| 불확도 | 저장소 설명상 값별 단위·불확도 제공; 개별 수치는 파일 다운로드 후 검토, 현재 not found |
| 형식 | 설명에 CSV, 일부 목록은 XLSX; 실제 확장자·열 단위와 파일 해시를 별도 기록 |
| 가능 | CAD face role, 유동 네트워크 구성, 분배, 차압 및 열유동 결합의 독립 비교 |
| 불가능 | 습윤 다공체의 증발·공장 고정유량 순환계 전체 검증. 완전한 단면 적분이 불가능한 PIV 자료에서 가공 유량을 실측 유량으로 취급 금지 |

동일 형상의 구조화 입력 경로와 STEP 경로가 일치하는 것은 V/R; 두 경로가 실측값도 맞추면 E1 후보. PIV로 유량을 얻는 경우 $\dot m_i=\int_{A_i}\rho\mathbf v\cdot\mathbf n\,dA$ 에서 단면 전체, 보간, 속도장 공간 상관 불확도가 필요하다. 원 실험 조건의 불확도만으로 적분 불확도를 자동 가정하지 않는다.

시간변동 공급 보조 후보: Meniconi, Brunone, Maietta (2021), 수격 실험, https://zenodo.org/records/5535442 . 저장소 약 1.6 MB MATLAB .mat, HDPE 두 루프(100 m × 100 m 구성), 급속 밸브 폐쇄에 따른 수두 이력. 라이선스·개별 불확도는 이번 열람에서 not found. 준정상 K 모델의 성공을 주장하기보다는 유체 압축성·탄성관·파동 전파가 필요한 조건의 적용 제외 시험으로 사용. 수격 모델 미구현이라면 결과를 단순 실패가 아니라 미지원 물리로 구분.

### 1.4 관측량·계수와 유효범위

위 NIST TN2342, Salehi, Oka, Parker–Smith의 관측량에 맞추어 다음 비교 계약을 제안한다.

$$Re=\frac{\rho v D_h}{\mu},\quad \Delta p_f=f_D\frac{L}{D_h}\frac{\rho v^2}{2},\quad K_L=\frac{\Delta p_L}{\rho v^2/2}.$$

$\rho$ kg/m³, $v$ m/s, $\mu$ Pa·s, $D_h,L$ m, $\Delta p$ Pa, Darcy $f_D$와 $K_L$ 무차원. Darcy와 Fanning 마찰계수를 혼용하지 않는다. 단면이 변하거나 고도가 다를 때 손실은 동일한 기준에 맞춘 전압/수두 차로 정의하고 단순 정압차로 대체하지 않는다. 직관·엘보 손실의 기준 속도 및 압력 탭 위치는 원 자료대로.

$$\beta_i=\dot m_i/\dot m_{\rm in},\qquad \epsilon_m=\dot m_{\rm in}-\sum_i\dot m_i.$$

$\beta_i$ 무차원, 분배 오차는 비율 차이 또는 percentage point로, $\epsilon_m$ kg/s는 정상상태 질량보존 검사로 쓴다(축적되는 경우 저장량 변화 포함). 질량보존 성공이 분배 정확도를 의미하지 않는다.

연속 손실 상호작용:
$$\Delta K=K_{\rm pair}-K_1-K_2,$$
동일 기준 동압 및 직관 마찰 제거 규약에서만 비교. 모델 계수를 $K_{\rm pair}(Re,s/D,\psi,r/D)$로 관리하되, $s$ 간격(m), $\psi$ 상대 방향(rad), $r$ 곡률반경(m). 모든 간격·방향에서의 범용 $\Delta K$ 범위와 임의 3D tee 계수 범위: not found. 특히 기존 10 g/s만으로는 $Re$가 동일하다고 볼 수 없다. 압력·유량 온도에 의존하는 물성 검증은 별도 실험 조건을 요구한다. 전산 난류 모델의 속도장 정확도와 집중정수 K 정확도는 구분. 근거: https://doi.org/10.6028/NIST.TN.2342 ; https://doi.org/10.1080/23744731.2016.1268904 ; https://digital.library.unt.edu/ark:/67531/metadc685433/ ; https://doi.org/10.26078/cad3-j806

## 2. 건조: 세라믹과 건축 재료

### 2.1 세라믹: 온습도 조건별 그림, 수분 공간 분포, 관측계의 한계

기존 Oummadi et al. (2020), Open Ceramics 1, 100016 (질량·수축) https://doi.org/10.1016/j.oceram.2020.100016 및 MRI/건조 수분 분포 https://www.sciencedirect.com/science/article/pii/S0955221919302298 는 그대로 후보로 유지한다. 새로운 자료:

| 자료 | 접근 및 규모·권리 | 관측과 조건 | 검증 한계 |
|---|---|---|---|
| Huo, Liu (2024), Metallurgija 63(1), 113–116 | https://hrcak.srce.hr/en/307430 ; https://hrcak.srce.hr/en/file/443786 ; PDF 약 355 kB; 원시 수치 파일 및 데이터 라이선스 not found | 150×150×20 mm 위생도기용 세라믹, SiO2 51.26%, Al2O3 31.49%; 온도 35/45/55/65/75°C 및 RH 5/25/45/65/85% 명목 수준, 수분 감소곡선 | 순수 알루미나 아님. 전 조합의 곡선/원시 데이터 확인 not found. E3 |
| Barakat, Pel, Krause, Adan (2020), Journal of the American Ceramic Society 103(3), 2101–2113 | https://doi.org/10.1111/jace.16814 ; https://research.tue.nl/en/publications/direct-observation-of-the-moisture-distribution-in-calcium-alumin/ ; 논문 약 1.19 MB, TAVERNE 열람; 원시 NMR 파일·데이터 권리 not found | calcium-aluminate refractory castable, 100–300°C 최초 가열 건조, NMR 수분·온도 분포, 건조 전선 이동 | 투수율을 같은 실측으로 역추정한 결과는 교정. 순수 알루미나 green body 및 저온 단순 증발과 다름 |
| Chiariotti et al. (2026), FLEXHYON 공개 연구 데이터 | https://zenodo.org/records/20669090 ; ZIP 약 5.1 GB, 설명 약 1.2 MB; 라이선스·시편 수·불확도 not found | SWIR/HSI, 탄산칼슘 및 건조 전 green tile의 관측 | 건조 전 영상으로 수분 측정기 교정 후보. 완전한 건조 시간 이력·경계조건·온도/질량 동시 실측 not found. E2/P 후보 |

Huo–Liu에서 20°C 1h 조건화, 20h 동안 중량 변화 1 g 미만, 100°C 10h 및 변화 0.2% 미만으로 건조 기준 질량을 정하는 절차가 기술된다. 이 수치는 저울의 계측 불확도가 아니라 종료 규칙이다. 예시로 75°C/RH25%에서 약 6h, 건조 기준 수분 2% 미만 결과가 보고된다. 해당 조성·치수의 값이지 공통 건조 시간 상수가 아니다. 그림 추출로는 온도 이력 및 국소 수분 분포를 동시 확인하기 어렵다. 점별 표준불확도 not found. 출처: https://hrcak.srce.hr/en/file/443786

Barakat 등의 고온 NMR은 내부 수분 이동·건조 전선에 유용하지만 온도 의존 NMR 응답 보정, 수화물 분해 등 고온 재료 변화의 영향이 존재하므로 단순 자유수 확산 모델을 전체 구간에 강제하지 않는다. 논문 및 Barakat (2019) TU/e 학위논문 157쪽, 약 12.2 MB: https://research.tue.nl/files/138897430/20191127_Barakat.pdf . 정확한 점별 불확도 및 디지털 원시 기록 not found. 따라서 E3 탐색적 증거이며 신뢰구간을 상상해 추가하지 않는다.

**미발견 사항:** 순수 알루미나 성형체에서 동일 배치의 독립 물성(수분 의존 확산계수, 흡탈습 곡선, 열물성), 시편 3D 치수/수축, 내부 온도, 외부 공급의 시간 변화, 질량 및 수분 공간 분포, 계측 불확도, 열린 데이터 라이선스를 모두 담은 공개 원시 패키지: not found. 이것은 자체 시험 필요성을 직접 드러낸다.

### 2.2 건축 재료: 새 핵심 국제 비교시험

Dang, Janssen, Roels (2024), Building Simulation 17(11), 1893–1907. https://doi.org/10.1007/s12273-024-1176-8 ; https://www.sciopen.com/article/10.1007/s12273-024-1176-8?issn=1996-3599 . 실험 파일: https://zenodo.org/records/10998834 .

| 속성 | 내용 |
|---|---|
| 파일 | XLSX 2개, 172.7 kB 및 2.3 MB, 합계 약 2.4 MB |
| 데이터 | 4종 벽체 조합(칼슘실리케이트, 미네랄울, 목섬유, 방습층 관련), 제어된 양쪽 환경, 동일 배치의 물성·표면전달·초기 및 경계조건 |
| 계측 | 온도, RH, 열유속, 수분 질량 등 시간 이력 |
| 라이선스 | 공개 파일 목록 확인, 정확한 라이선스 문자열 not found (저장소 열람 제한) |
| 불확도 | 점별 센서·질량 불확도 전체 수치 not found; 취득 시 논문 방법과 파일의 열별 메타데이터 결합 |
| 검증 가능 | 다층 열습기, 양면 비대칭 경계, 물성 동일 배치 제공에 따른 독립 실험 |
| 검증 불가 | 고온 세라믹 수축, 증발·화학반응이 다른 공정, 임의 3D 형상 |

후속 비교: Dang et al. (2025), Building and Environment 276, 112867. https://doi.org/10.1016/j.buildenv.2025.112867 ; 기관 공개 원고 https://lirias.kuleuven.be/retrieve/c0708ce5-8e3b-408d-a080-758696e99eef (특히 §2.4, §3.1, §3.2.4). 2023–2024년 19개국, 38개 연구그룹, 70명 이상이 참여한 국제 비교의 실제 결과를 활용할 수 있다. 상금·순위 경쟁이라기보다 공개 round-robin 검증에 가깝다.

1단계: 참가자가 선택한 물성으로 예측. 2단계: 실제 시험 물성 제공 후 예측. 3단계: 실측 목표량 공개 및 조정. 응답한 28개 중 23개가 조정, 5개가 조정하지 않았다. 3단계에서 열 관련 관측량 대부분이 NRMSE 0.1 미만, 상관계수 0.5 초과라는 수준을 보였지만 미네랄울 수분 질량 등은 여전히 상관이 좋지 않은 사례가 있었다. 계측 로거 결측 구간도 보고되었다. 이 수치는 본 비교에서의 지표이며, 3단계는 독립 검증이 아니고 정규화 분모(관측 범위)를 재현해야 한다. 논문에서 논의한 온도 RMSE 1/2, RH RMSE 2/5 수준의 제안도 일반 표준 합격선으로 승격하지 않는다. 다른 실험에서의 보편 달성 정확도 not found.

**우리에게 가장 유용한 부분은 숫자뿐 아니라 공개 순서다.** 목표량을 숨겨 두고 물성 공개를 단계적으로 조절하는 실험 설계는 기존 공통 엔진의 setpoint 추천 검증에도 복제 가능하다. 열습기 양방향·동적 경계 검증을 먼저 수행하고, 이후 독립 세라믹 물성 및 시험으로 전이 가능 여부를 확인한다.

### 2.3 기존 자료의 재사용 메타데이터 보강

| 데이터 | 추가 확인 | 제약 및 불확도 | 원천 |
|---|---|---|---|
| Richter, Staněk (2024), 동적 spruce wood 수분 이력 | Mendeley v1, CC BY 4.0 확인(기존 보고서의 라이선스 not found 보완). 23°C, RH 72↔95% 반복; radial/tangential 방향, 질량·수분량, 2시편 바닥-주위 온도차, 같은 재료의 흡탈습·투습 물성 | 정확한 저장 크기·점별 불확도 not found. 동일 주기 튜닝 금지, 온도차와 수분량 동시 검증 | https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ |
| Mikkonen, Vinha (2025), 56 timber-framed walls | Zenodo, 약 39 MB ZIP, 물성 약 2.4 MB, 벽체 약 33.8 MB 등, JSON·자료 변환에 쓸 코드 포함 | 명시 라이선스 및 개별 센서 불확도 not found. 벽체별 독립성을 확인, 실험장치 공통 오차 주의 | https://zenodo.org/records/17778563 |
| RIBuild masonry test building | 10분 CSV 시간 이력, 현장 경계 포함 | 기존 보고서 자료. 현장 교란이 있어 성분 수준 식별에는 불리, 정확한 불확도·라이선스 not found | https://doi.org/10.5281/zenodo.3889876 |
| gypsum 국제 시험 | Talukdar et al. (2007), IJHMT 시설/물성 및 Roels/Talukdar 계열 2010 비교. IEA Annex41의 서로 다른 실험/코드 비교 | 기 공개된 결과를 다시 사용하면 독립성 검사 필요. 별도 원시 파일 및 재배포권 not found | https://www.sciencedirect.com/science/article/pii/S0017931007002499 ; https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; https://www.iea-ebc.org/Data/publications/EBC_Annex_41_PSR.pdf |

Roels, Talukdar, James, Simonson (2010), International Journal of Heat and Mass Transfer 53, 5355–5363, 서로 다른 실험실에서 측정한 물성의 차이: https://doi.org/10.1016/j.ijheatmasstransfer.2010.07.020 . 자료의 결함을 숨기기보다 재료 배치·측정 방법에 따른 불확도를 모델 입력으로 관리할 이유다.

### 2.4 식과 독립 검증량

건조 질량 $m_d$ kg, 습윤 질량 $m(t)$ kg. 건조기준 수분비 $X=(m-m_d)/m_d$ kg/kg, 습윤기준 $X_w=(m-m_d)/m=X/(1+X)$ kg/kg. 상대습도 $\phi$ 무차원(보고 시 % 또는 percentage point), 온도 $T$ K, 물 밀도성 수분량 $w$ kg/m³.

$$\partial_t w=\nabla\cdot(D_w(w,T)\nabla w)-\dot m_v^{'''}.$$
$$\rho c_p\partial_t T=\nabla\cdot(k\nabla T)-h_{fg}\dot m_v^{'''}+\dot q^{'''}.$$

$D_w$ m²/s, $\dot m_v^{'''}$ kg/(m³ s), $\rho c_p$ J/(m³ K), $k$ W/(m K), $h_{fg}$ J/kg, $\dot q^{'''}$ W/m³. 이는 자유수의 체적 증발원이 있는 단순화 모형의 한 형태(프로젝트 구현 제안)이다. 수증기 별도 보존식을 사용할 경우 증발원은 수증기 쪽의 생성량이 되고, 표면 증발·잠열을 경계에서 처리할 때 체적원과 이중 합산하지 않는다. 흡착열·탈착열은 상변화/물성 정의와 일관되게 포함한다. 구체적인 $D_w,k,h_{fg}$ 등 독립 범위는 재료·함수·온도·수분 조건별로 원 파일에서 취해야 하며 모든 재료를 아우르는 상수 범위 not found. Huo의 온습도 수준과 Richter의 주기 조건을 정확한 검증 적용 범위로 기록. 근거: https://doi.org/10.1007/s12273-024-1176-8 ; https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://doi.org/10.1111/jace.16814

합격은 $X(t)$, $T(t)$, 목표 수분 도달 시각, 공간 수분 분포(측정 시)에 별도 한도를 둔다. 최종 수분만 맞는 것은 열-수분 결합 검증에 부족하다. 실제 용도에서 수축이 중요하면 치수 변화도 필수 관측량으로 추가한다.

## 3. 진공: 탈기 소스의 독립 측정과 펌프다운의 분리

### 3.1 NIST 동일 형상 7개 용기

Fedchak, Scherschligt, Avdiaj, Barker, Eckel, Bowers, O'Connell, Henderson 등 (2021), Journal of Vacuum Science & Technology A, “Outgassing rate comparison of seven geometrically similar vacuum chambers of different materials and heat treatments.” https://doi.org/10.1116/6.0000657 ; https://www.nist.gov/publications/outgassing-rate-comparison-seven-geometrically-similar-vacuum-chambers-different ; 공개 원고 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 .

- 다운로드: NIST 원고 약 43쪽, Fig. 4 압력상승 이력 및 Fig. 5–6 물 탈기, Table III의 맞춤 계수 및 시간대별 비교. 원시 수치 파일·행수·개별 데이터 라이선스 not found. NIST 이용 정책은 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications .
- 동일 형상의 304L, 316L, 316LN, Ti, Al 및 진공 소둔 316L/316LN; 일부 950°C 24 h 처리. 수소 시험은 125–150°C에서 최소 72 h bake 이후 rate-of-rise. 물과 수소, 표면처리를 구분.
- 물 탈기율의 확장불확도(k=2)는 약 33%. 수소는 $10^{-11}$ Pa·L/(s·cm²) 이상에서 약 24%, 미만에서 약 72% 보고. 최소 검출 가능량 약 $2\times10^{-13}$ Pa·L/(s·cm²) 수준(하루 정도 조건).
- 시험한 일반 스테인리스 수소 탈기율 대략 $4$–$8\times10^{-11}$ Pa·L/(s·cm²), 처리/재질이 다른 일부는 $10^{-11}$ 미만. $10^4$ s 물 탈기에서 316 계열이 304L보다 수배 낮은 결과가 보고된다. 이는 재료·전처리·측정 시간에 따른 데이터이지 모든 공장 용기의 범용 범위가 아니다.
- 물 탈기 불확도 33%에서 5% 절대 정확도를 실증했다는 주장은 불가능하다. 기존 데이터의 차이를 포함한 모델 불일치와 측정 불확도를 함께 다룬다.
- 검증 범위: 면적당 탈기 항, 탈기 시간 의존성, 압력 상승으로부터 소스 적분. 전체 대기압→고진공의 $S(p)$와 가스 조성/실제 펌핑 경계가 함께 주어진 원시 pump-down 기록은 not found. 자료 E2/E3.

### 3.2 레거시 펌프다운 자료

기존 조사 NASA 빈 챔버 https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf (He/N2/Ar 압력 이력, 지수 시간상수의 산포 약 ±4%; 이것은 압력 점별 불확도가 아님), NASA/Lockheed 시료 포함 약 2시간 곡선 https://ntrs.nasa.gov/api/citations/19680006288/downloads/19680006288.pdf 는 그대로 E3 기준으로 사용 가능하다. 원시 행 수와 점별 계측 불확도, 재배포 라이선스 not found. 해당 보고서 그래프의 축, 로그좌표, 압력계 종류, 단위, 챔버/펌프 치수 및 기체 조건을 먼저 기록한다. 공압 영역 전체에서 상수 펌핑 속도를 강제하면 안 된다.

Einstein Telescope/Virgo outgassing database https://apps.et-gw.eu/outgassing/ 는 실측 이력·시료·처리·면적·펌핑 시간을 개별적으로 제공하는 검색 경로. 기록마다 배경 제거 여부, 측정 방식, 기체 종류, 단위가 달라 하나의 정제된 벤치마크라고 볼 수 없다. 전체 원시 CSV·일률적 라이선스·점별 불확도 not found. TML/CVCM 우주재료 표는 압력 이력이 아니며, NASA 포털도 데이터 미첨부 기록이 있다: https://data.nasa.gov/dataset/spacecraft-material-outgassing-data .

### 3.3 물리량 정의

등온·고정 체적, 기체 종류와 압력 기준을 고정한 집중정수 질량수지:

$$V\frac{dp}{dt}=Aq(t)+Q_{\rm leak}(t)-S_{\rm eff}(p)p,$$
$$q(t)=q_{\rm ref}(t/t_{\rm ref})^{-\alpha},\qquad
q_{\rm ROR}=\frac{V\,dp/dt-Q_0}{A}.$$

$p$ 절대압 Pa, $V$ m³, $A$ m², $S_{\rm eff}$ m³/s, $Q$ Pa·m³/s, $q$ Pa·m³/(s·m²), $t$ s, $\alpha$ 무차원. $q_{\rm ROR}$는 펌핑 격리 및 배경 $Q_0$ 제거 조건. 단위 환산 $1$ Pa·L/(s·cm²)=$10$ Pa·m³/(s·m²). $t/t_{\rm ref}$를 무차원으로 정의하면 지수 변화에도 $q_{\rm ref}$ 단위가 일관된다. 몰 유량이 필요한 경우 등온 이상기체 가정에서 $Q=RT\dot n$; $R$ J/(mol K), $\dot n$ mol/s.

분자 유동의 선형 전도도 $C$와 펌프 속도 $S$가 직렬인 경우 $S_{\rm eff}^{-1}=S^{-1}+C^{-1}$; 점성/천이 유동에서 동일 상수식 사용은 검증 범위 밖. 열 변화, 흡착/탈착 재평형, 펌프 궁극압 등이 필요하면 별도 상태를 추가. 근거: https://doi.org/10.1116/6.0000657 ; https://rtvide.cnrs.fr/wp-content/uploads/2021/06/mesure_degazage.pdf

권고: 먼저 격리 압력 상승 및 탈기율을 검증한 뒤 소스 모델을 동결하고 독립 펌프다운 곡선과 비교. $p(t)$ 한 개에 $q$와 $S$를 동시에 맞추고 독립 검증이라고 하지 않는다. 압력 여러 decade에 걸친 비교는 $\log_{10}(p_{\rm sim}/p_{\rm meas})$ 및 실제 목표압 도달 시간(s) 사용. 검출한계 이하에 로그를 취하지 않는다. 펌프다운 원시 공개 패키지의 완전성 부족으로 자체 계측이 필요한 영역이다.

## 4. 고체 과도 가열·접촉 열저항

Joshi, Milam, Pierson, Sun, Berg, Hu 등 (2025), Dryad 연구 데이터, modified ASTM D5470 thermal resistance tester: https://doi.org/10.5061/dryad.mcvdnckck ; https://datadryad.org/dataset/doi:10.5061/dryad.mcvdnckck . Dryad CC0 조건: https://datadryad.org/terms .

| 항목 | 상세 |
|---|---|
| 크기 | 2025-11-11 표시 약 253.23 MB (8월 판 약 247.16 MB); 판 고정 필요 |
| 파일/획득 | 저장소에서 원시 시간 이력, 처리 코드, uncertainty notebook, 장치 CAD 다운로드 |
| 실험 | 6 열전대 1000 Hz, graphite 9개 및 Ti grade 2 4개 샘플, TIM 유/무, 반복 시험 |
| 불확도 | 제공 분석 노트북에서 재현; 개별 온도/저항 불확도 수치 not found(직접 파일 계산 미실행) |
| 검증 가능 | 정상 열저항, 온도 이력, 센서 위치 및 경계가 충분히 주어진 경우의 열회로 과도 응답 |
| 결함/제약 | 주요 저항 산출은 정상상태 자료 기반. 독립적인 시간변화 접촉전도율을 측정한 실험이 아님. 수천 개의 샘플이 독립 반복은 아님 |

추가로 Pedrazzi, Pozzetti, Morselli, Puglia, Allesina, Muscio (2024), Thermal Science and Engineering Progress, https://doi.org/10.1016/j.tsep.2024.102437 . 온도가 다른 Al/Cu 실린더 접촉, 압력에 따라 과도 온도 응답의 역해석으로 접촉전도율 결정, 불확도 해석. 압력/전도율의 정확한 수치 범위, 원시 파일·용량·데이터 라이선스 not found. 같은 온도 이력으로 $h_c$를 식별하고 그 이력으로 타당성 확인하면 순환 논증이다.

Lenahan, Owen, Gillespie (2024), UK Heat Transfer Conference 18, Birmingham, https://more.bham.ac.uk/ukhtc-2024/wp-content/uploads/sites/80/2024/09/UKHTC-2024_paper_47.pdf . Fig. 2에서 $h_c$ 100–100000 W/(m² K)에 대해 20개의 합성 잡음 온도 실험을 통한 약 0.40–6.88% 불확도 결과가 제시된다. 이는 역산 알고리즘의 합성 검토이지 실제 접촉 계측 정확도 범위가 아니다. Fig. 3의 Ni-Cr계 L605 봉의 압력 반복 실험은 이력 의존성 도전 사례. 실제 원시 파일·불확도·라이선스 not found. E3/A 혼합 자료.

웨이퍼 자체의 센서 과도 응답 비교는 NIST PEB 자료 https://www.nist.gov/publications/comparing-transient-response-resistive-type-sensor-thin-film-thermocouple-during-post 가 참고되지만, 독립 $h_c$·입력 열유속·웨이퍼 공간 온도·오차 예산을 함께 담은 공개 검증 패키지는 not found. 센서 검증을 웨이퍼 접촉 검증과 구분한다.

열회로 모델:
$$C_i\dot T_i=\sum_jG_{ij}(T_j-T_i)+P_i,\qquad
q''=h_c(T_1-T_2),\quad R_c''=1/h_c,\quad G_c=h_c A_c.$$
$C_i$ J/K, $G_{ij},G_c$ W/K, $P_i$ W, $q''$ W/m², $R_c''$ m²K/W, $A_c$ m². 전체 접촉저항 $R_c=1/G_c$ K/W와 구분. 실제 $h_c$는 표면상태·가압·가스·재료·TIM 및 온도 의존; 모든 공정에 통하는 실험 범위 not found. 실측 압력 조건을 고정하고 정상저항 및 시간 이력의 한도를 분리한다. 근거: https://doi.org/10.5061/dryad.mcvdnckck ; https://doi.org/10.1016/j.tsep.2024.102437 .

## 5. 좁은 채널 흡착/표면 노출: 공개 실측과 공개 모형의 쌍

### 5.1 PillarHall 원시 프로파일

Puurunen, Ylivaara (2021), Zenodo https://zenodo.org/records/3974438 ; Aalto 데이터 설명 https://research.aalto.fi/en/datasets/ald-al2o3-thickness-profile-in-microscopic-rectangular-channel-tm/ ; Yim et al. (2020), Physical Chemistry Chemical Physics 22, 23107–23120, https://doi.org/10.1039/D0CP03358H ; 보충자료 http://www.rsc.org/suppdata/d0/cp/d0cp03358h/d0cp03358h1.pdf .

- 데이터 124.6 kB, CC BY 4.0, 파일 목록에서 다운로드. TMA/water 300°C, 500 cycle, 높이 약 500 nm인 측면 high-aspect-ratio 채널의 ALD Al2O3 막 두께 프로파일.
- 위치·막 두께·광학 맞춤 품질값을 보존한다. 50×에서 광학 측정 spot 약 5–6 µm는 공간 분해능 정보이지 개별 점의 표준불확도 아님.
- 위치 좌표 기준은 측정 배치에 따라 입구가 아니라 중앙 기준일 수 있으므로 입구 좌표 원점과 native oxide 포함 여부를 확인한다. 굴절률 고정, 거칠기, 채널 개방 후 막 잔류 등 광학 결과에 영향을 주는 조건을 보충자료 및 측정 품질로 확인. 정확한 점별 막 두께와 위치 불확도 not found.
- 가능: 표면 반응에 따른 반응물 소모와 침투 깊이/공간 분포. 불가능: 막 두께에서 흡착 피복률 직접 측정 주장, 반응열, 일반 임의 표면 3D, 다른 화학종, 비가역 반응에서 얻은 계수의 일반 가역 흡착 전용.

### 5.2 재현용 공개 모델 DReaM-ALD

Verkama, Puurunen (2023), DReaM-ALD v1.0.0, https://zenodo.org/records/7759195 ; https://github.com/Aalto-Puurunen/dream-ald . MIT, 약 8.9 kB, MATLAB 구현. 모델 근거 Ylilammi, Ylivaara, Puurunen (2018), Journal of Applied Physics 123, 205301 https://doi.org/10.1063/1.5028178 ; Yim, Verkama, Velasco, Arts, Puurunen (2022), PCCP 24, 8645–8660 https://doi.org/10.1039/D1CP04758B . 분압 기반 확산 및 표면 피복 모형, 공간 프로파일과 해석 근사 재현에 사용. 코드의 MIT와 실행 환경 MATLAB 라이선스는 별개. 전체 범용 독립 실험 정확도와 모든 버전에 대한 알려진 버그 목록 not found. 공개 코드 일치(C) 및 그 코드에 맞춘 실험 재현(P)과 별도 ALD holdout(E)을 분리한다.

우리 축약 1D 채널의 대표 질량수지(제안):
$$A(x)\partial_t c=\partial_x(A D_{\rm eff}\partial_x c)-P(x)\Gamma_{\max}\partial_t\theta,$$
$$\partial_t\theta=k_a c(1-\theta)-k_d\theta.$$

$A$ m², $P$ 젖은 둘레 m, $c$ mol/m³, $D_{\rm eff}$ m²/s, $\Gamma_{\max}$ mol/m², $\theta$ 무차원, $k_a$ m³/(mol s), $k_d$ s⁻¹. 정지 채널, 가역 1-site 표면 반응, 단면 평균 가정. 막 성장의 다중 half-cycle, 두께 누적 및 비가역 반응은 별도 상태로 정의; blind end는 물리적 조건에 맞는 no-flux 적용. 기체 Knudsen 영역 및 유효 확산의 물성 정의는 원 모델의 조건으로 제한. ALD의 관측 막 두께와 $\theta$를 같다고 보지 않으며 cycle별 반응 및 성장량의 관측 모델이 필요. 범용 $D_{\rm eff},k_a,k_d$ 수치 범위 및 임의 표면 열발생 계수 not found. 근거: https://doi.org/10.1063/1.5028178 ; https://doi.org/10.1039/D1CP04758B .

NIST adsorption resources https://www.nist.gov/programs-projects/nist-data-resources-adsorption 는 평형 등온선/흡착 재료 특성의 입력 P로 보완 가능하나 긴 채널 내 동적 전달의 실측으로 보지 않는다. 개별 데이터의 권리와 단위는 각 레코드 확인.

## 6. 수치 벤치마크·국제 비교시험: 좋은 코드의 정확도는 무엇을 뜻하는가

| 모음 | 접근 및 규모 | 판정/정확도 근거 | 한계·권리 |
|---|---|---|---|
| HAMSTAD, Hagentoft et al. (2004), 1D combined heat/air/moisture benchmark 논문 | 5개 1D 사례; https://cordis.europa.eu/project/id/G6RD-CT-2000-00260 ; https://repository.tno.nl/SingleDoc?find=UID+039cd736-b295-4f3b-b877-02daf79c0779 | 해석해 및 코드 간 참조 해로 비교(A/C). 사례별 프로파일·경계 조건을 그대로 재현 | 전 케이스 보편 합격오차 및 명시 패키지 라이선스 not found. 실험 아님 |
| EN 15026의 1D reference test | WUFI 공개 사례 https://wufi.de/download/EN15026_en.pdf ; https://wufi.de/en/software/validation/ | 공개된 역사적 사례의 참조 온도·수분 프로파일 편차 2.5% 기준; 원 문서의 정의·시점대로 적용 | 표준 최신판의 동일 기준 여부 별도 확인; 실제 실험 불확도가 아님, 표준 원문 재배포권 not found |
| ANSI/ASHRAE 140 BESTEST | https://data.ashrae.org/standard140/ ; https://data.ashrae.org/standard140/accompany.html ; 2020판 addendum b (2023) https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/140_2020_b_20230131.pdf | 지정 케이스별 참조 범위, 합격 규칙 그대로; 단일 5% 범위 없음 | 시험 파일 공개와 표준·제3자 코드 라이선스 별개, 전체 파일 크기 not found. 2020판+addendum을 최신판으로 주장하지 않음 |
| IEA EBC Annex 41 | https://www.iea-ebc.org/Data/publications/EBC_Annex_41_PSR.pdf ; https://backend.orbit.dtu.dk/ws/files/3156657/byg-r191.pdf | 계산 비교 exercise와 실험실/실내 비교를 구분. gypsum 실험 비교 논문에서 일부 값이 실험 불확도 내에 있음: https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 | 모든 운동 조건 합격 아님, 별도 원시 파일/라이선스 not found |
| KU Leuven 국제 비교 | https://zenodo.org/records/10998834 ; https://doi.org/10.1016/j.buildenv.2025.112867 | 38개 연구그룹, 측정 기반 3단계 공개, 후단 조정 결과 NRMSE<0.1 등(§2.2) | 3단계 튜닝 이후 결과를 holdout 정확도로 쓰면 안 됨 |
| ERCOFTAC Classic | https://www.ercoftac.com/products_and_services/classic_collection_database/ ; https://cfd.mace.manchester.ac.uk/ercoftac/doku.php | 개별 실험·DNS·LES를 구별; 형상별 속도·난류/압력장, 원 실험 불확도에 따름 | 전 자료 통합 라이선스·규모·보편 정확도 not found |
| NASA 90° square bend | Taylor, Whitelaw, Yianneskis (1981), NASA CR3367, https://ntrs.nasa.gov/citations/19810007898 ; 1982 관련 https://ntrs.nasa.gov/citations/19820061245 | Re 790 및 40000 수준 층류/난류의 내부 속도장; 향후 형상 기반 CFD에 적합 | NASA 이용 메타데이터 확인, 별도 원시 불확도·파일 크기 not found. 원형 배관 집중 모델의 K 실증과 별도 |

EN 15026의 시험에서 참조해와의 비교 규약을 충실히 구현한 결과는 수치 해법 검증이다. HAMSTAD의 응답량마다 코드의 산포를 비교할 수 있지만 그것이 실험 오차 허용 폭은 아니다. ASHRAE의 empirical validation 확대 연구 사례로 ORNL 발표(2023) https://www.energy.gov/sites/default/files/2023-05/bto-peer-2023-empi-ornl-Im-rb.pdf 참고. 역사적 자료가 최신 표준의 실험 부재를 증명하지는 않는다.

공통 엔진 전체(자동 CAD 해석→모델 구성→열유동·진공·흡착→setpoint→state 복원)를 공개 실험 정답으로 채점하는 경쟁 대회: not found. 따라서 서로 다른 수준의 벤치마크를 하나의 총점으로 단순 합산하지 말고 각 claim을 나눠야 한다. 위 국제 비교시험이 공개 검증 절차에 가장 유용한 사례다.

## 7. 오픈소스/상용 시스템 라이브러리가 검증을 문서화하는 방식

| 프로젝트 | 재사용 가능한 것과 접근 | 증거 수준 및 한계 |
|---|---|---|
| Modelica Buildings / LBNL | https://simulationresearch.lbl.gov/modelica/userGuide/development.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.Validation.html ; https://simulationresearch.lbl.gov/modelica/ | 구성요소 Validation 모델, 참조 결과와 회귀, 해석식·다른 프로그램 비교. 특정 모델의 원 실험 및 관측량과 연결될 때만 E. 설치판 라이선스 파일 및 외부 데이터 권리를 각각 보관; 개별 파일 용량 not found |
| IBPSA Project 1 | https://ibpsa.github.io/project1/ ; https://github.com/ibpsa/project1-destest | AixLib, Buildings, BuildingSystems, IDEAS 공통 핵심, district energy DESTEST 등 코드 비교(C). 정확한 DESTEST 릴리스 크기/라이선스 이번 확인 not found |
| ModelicaTest / Reference FMUs | https://build.openmodelica.org/Documentation/ModelicaTest.html ; https://github.com/modelica/Reference-FMUs | Reference FMUs BSD 2-clause, 공개 예제 모델(상태·이벤트·입출력 등) 8종, 릴리스/빌드. 버전별 용량 not found. FMI 엔진 실행 검증이지 열·습기 실증 아님 |
| FMI 도구 | https://fmi-standard.org/docs/3.0.2/ ; https://modelica.github.io/fmi-guides/main/fmi-guide/ | FMPy, fmusim, VDMCheck 등 적합성 검사 경로. 실행 파일·검사도구 버전/개별 권리는 각각 확인. FMU 상태 저장은 capability에 따라 다름 |
| NIST FDS | https://pages.nist.gov/fds/ ; https://github.com/firemodels/fds ; https://pages.nist.gov/fds-smv/manuals.html ; McGrattan et al. (2013), NIST SP1018 6th ed. https://doi.org/10.6028/NIST.SP.1018 | NIST 작성 코드 public-domain 기반, Verification Guide, Validation Guide 및 Configuration Management 분리, 공개 사례/스크립트. 외부 실험 데이터 재배포권은 별도. 화재 CFD 정확도를 공장 건조 엔진에 전이 금지 |
| COMSOL | https://www.comsol.com/verification-models ; https://www.comsol.com/legal/quality-policy | 해석해·참조해·일부 실험 비교의 모델 및 절차 문서화. 상용 실행 권리 필요, 개별 공개 모델의 재배포권 확인 필요; 전체 제품 공통 정확도 not found |
| WUFI | https://wufi.de/en/software/validation/ | EN 15026 및 ISO 10211 등의 비교, 실험 보고서와 코드 검증 구분. 상용 프로그램 전체 독립 정확도·원시 데이터 권리는 사례별 확인 |
| TRNSYS | https://trnsys.org/validation/ ; https://sel.me.wisc.edu/trnsys/validation/index.html | 검증 사례/문헌 목록. 사용판·부품 라이선스와 실험 자료별 권리는 별도. 모든 부품 불확도 보증 not found |
| Simscape Fluids / Modelon | https://www.mathworks.com/help/hydro/fluid-network-modeling-fundamentals.html ; https://help.modelon.com/latest/reference/library_documentation/ | 모형 식·가정·부품 사용법·예제. 해당 문서 자체는 모든 부품의 독립 실험 합격서가 아니다. 제품 전체 정확도 범위 not found |

FMI 3.0.2의 FMU 상태 조회/설정 및 직렬화는 선택적 capability인 canGetAndSetFMUState, canSerializeFMUState를 확인해야 한다. 우리 호스트의 물리시각·입력 큐·이벤트·솔버/통신 스텝·외부 상태까지 포함해야 exact restore 주장을 시험할 수 있다. FMU만 저장했다는 이유로 모든 플랫폼·버전에서 bitwise 동일하다고 보증하지 않는다. 30→60s 직접 실행과 30s 복원 후 재개를 Reference FMU 및 실제 결합 모델에 대해 각각 시험한다. 동일 버전·동일 환경의 참조 재실행은 R이지 실험 오차 증거가 아니다. 근거: https://fmi-standard.org/docs/3.0.2/ ; https://github.com/modelica/Reference-FMUs

**문서화 제안:** FDS처럼 검증 가이드(수치 오류), 타당성 가이드(실험 범위), 형상/모델 구성 및 변경 이력, 재현 스크립트를 분리. 각 컴포넌트마다 물리 방정식, 유효범위, 출처, raw 파일 hash, 시험 명세, 파라미터 교정 출처, 검증 버전, 합격 결과를 연결한다. 예제 존재와 검증 합격을 분리. 코드·참조 파일과 실험 자료의 권리를 각각 기록한다.

## 8. 사전 허용오차 결정 및 불확도

### 8.1 확립된 방법과 프로젝트 제안을 분리

ASME V&V 20-2009 계열 표준의 적용 범위: 지정 검증점에서 지정한 관측량에 대한 계산과 실험의 비교오차 및 불확도. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . Eça, Dowding, Roache (2020), ASME V&V Symposium, https://doi.org/10.1115/VVS2020-8826 ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

동일 물리 단위의 $S$ (simulation)와 $D$ (data)에 대해:
$$E=S-D,\qquad u_{\rm val}=\sqrt{u_D^2+u_{\rm num}^2+u_{\rm input}^2}.$$
여기서 $u_D$ 표준 실험불확도, $u_{\rm num}$ 수치해 불확도(공간/시간 이산화, solver convergence), $u_{\rm input}$ 입력의 불확도 전파. 독립 또는 무상관 가정에서의 합성식이다. 공통 물성·측정 입력의 상관이 있으면 잔차의 Jacobian $J$와 공분산 $\Sigma$로 $u_E^2=J\Sigma J^\mathsf{T}$; 독립식으로 중복 계산하지 않는다. 모든 항의 단위는 비교 관측량과 동일. 그래프 추출은 추가 불확도, 동일 이미지 눈금의 공통 오차도 고려. 원 데이터가 제공하는 확장불확도 $U_D$를 표준불확도로 바꿀 때 실제 coverage factor $k_D$ 사용. $U_{\rm val}=k u_{\rm val}$에서 k 선택은 목표 coverage와 분포/유효 자유도 조건에 따라 근거를 기록한다. 검증 모델의 구조오차가 0이라고 가정하거나 구조오차를 표준불확도 속에 숨기지 않는다.

ASME V&V 40-2018은 의료기기 모델 신뢰도 평가를 대상으로, 사용 목적/모델의 영향력 및 의사결정 결과에 따른 위험을 신뢰도 요구에 연결한다. FDA 인정: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534 ; FDA 최종 가이던스 (2023-11) https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 공장 엔진에 이 위험 원리를 차용하는 것은 제안이지 의료기기 규격 준수를 주장하는 것이 아니다.

### 8.2 용도 기반 허용오차: 사후 설정 금지

예: 목표온도 $T_{\min}$ 이상, 목표 잔류수분 $X_{\max}$ 이하라는 결정을 모델이 지원한다고 하자. 예측 불확도/검증 근거를 고려한 보수적 여유 $b_T,b_X$를 따로 두고:
$$T_{\rm pred}-b_T\ge T_{\min},\qquad X_{\rm pred}+b_X\le X_{\max}.$$

현장의 공정 규격, 실제 장치 제어 오차, 제품 안전·품질·에너지 손실 및 잘못된 추천의 영향에서 허용오차 예산을 배분한다. 예를 들어 결정함수 $g(y)$의 확보된 최소 여유 $M$에서 관측량별 허용오차 $\tau_j$가 영향을 주는 정도를 보수적으로 배분:
$$\sum_j|\partial g/\partial y_j|\tau_j\le M.$$
선형 근사 범위 밖은 실제 민감도 구간 및 최악 조합, 모형 적용범위 밖의 오차를 별도 처리. 실측점 검증구간을 임의 신형 공정에 대한 예측구간으로 그대로 전이하지 않는다. 모델 자체 신뢰도와 현장 계측·제어 여유를 혼동하지 않는다.

우리 프로젝트에 실제 허용 가능한 K, Pa, kg/kg, 시간(s), 비용 영향의 수치 예산은 제시되지 않았다. 따라서 실제 숫자 합격선은 **not found**. 벤치마크 참조해 2.5%나 논문 CFD 15%, 센서 k=2 33%를 그 대신 사용하면 안 된다. 예시만 들면 공정이 요구하는 온도 여유가 가정상 2 K라면 여러 오차원에 그 2 K를 나누어 배정해야 한다. 실제 프로젝트 2 K 규격이 있다는 뜻은 아니다.

### 8.3 프로젝트 판정 계약(제안, 표준의 직접 요구 아님)

스칼라 차이의 대칭 허용한도 $\tau>0$ 및 확장불확도 $U$를 사전에 고정한 경우:

$$\mathrm{PASS}:\quad |E|+U\le\tau$$
$$\mathrm{FAIL}:\quad \max(0,|E|-U)>\tau$$
$$\mathrm{INCONCLUSIVE}:\quad \text{나머지}.$$

불확도 구간이 모두 허용범위에 들어오면 PASS, 모두 밖이면 FAIL, 경계와 겹치면 INCONCLUSIVE. 구간의 coverage 해석을 유지한다. $U>\tau$라면 $E=0$이어도 PASS가 불가능하다. 라이선스 불명·결측 불확도 등은 별도 META_BLOCKED로 기록하고 통계 불확도를 0으로 놓지 않는다. 측정이 드문 상태에서는 합격 요건을 느슨하게 바꾸는 대신 추가 계측 또는 제한된 claim을 채택한다. 여러 관측량/시점에 대해서는 사전 지정 필수 관측량 모두 통과, 동시구간/다중 비교 또는 사전 정의된 집계지표의 불확도 규칙을 명시한다. 모든 시간점에 독립 95%를 반복 적용해 전체 95%라고 말하지 않는다.

### 8.4 Area validation metric 및 시간 이력

Ferson, Oberkampf, Ginzburg (2008), REC conference: https://rec.ce.gatech.edu/rec2008/documents/REC08_Paper_Ferson_000.pdf ; Ferson, Oberkampf (2009), International Journal of Reliability and Safety, https://www.inderscience.com/info/e_inarticle.php?artid=26832 . 계산 및 실측 분포의 누적분포함수 $F_S,F_D$ 차이를 쓰는 area metric의 대표 형태:

$$d_A=\int_{-\infty}^{\infty}|F_S(z)-F_D(z)|\,dz.$$

$z$는 관측량(K, Pa, kg/kg 등), $F$ 무차원, $d_A$는 관측량의 물리 단위. 1차 모멘트 유한 조건에서 1차원 Wasserstein-1 거리 형태와 동일. 같은 분포지만 시간 순서가 다른 이력을 검출하지 못한다. 온도 상승 지연·압력 도달 시간·건조 전선의 시간 방향성 비교에는 별도 시간 이력 지표를 둔다. 반복 시험 분포와 계측 불확도 범위가 주어지면 CDF/p-box를 적용할 수 있으나 동일 실험의 수천 시점을 독립 시행으로 쓰지 않는다. 반복 장치/시편/운전 단위 부트스트랩 및 측정 불확도 전파를 설계한다. 보편 $d_A$ 합격 숫자 not found. 비교 지표의 정의와 목적: Oberkampf, Barone (2006), Journal of Computational Physics, https://www.sciencedirect.com/science/article/pii/S0021999106001860 .

시점 $t_i$와 사전 정한 시간 가중치 $w_i$에 대해:
$$\mathrm{RMSE}_t=\sqrt{\frac{\sum_i w_i(S_i-D_i)^2}{\sum_i w_i}},\qquad B_t=\frac{\sum_i w_i(S_i-D_i)}{\sum_i w_i}.$$
$w_i$는 시간 가중(예: 구간 길이 s)이며 RMSE, bias 단위는 관측량 단위. 불규칙 표본 간격에서 고밀도 구간만 과대 반영하지 않게 지정. 논문 NRMSE를 복제할 때 관측 범위·평균·표준편차 중 실제 분모를 명시; 범위 0이면 다른 지표를 사전 지정. 상관계수가 높아도 bias가 클 수 있다. 측정량이 시간 종료까지 목표에 도달하지 않으면 시간 오차를 임의 숫자로 대체하지 않고 censored 또는 미도달 판정을 별도 기록한다.

### 8.5 튜닝 누설 방지 및 재현 패키지

1. 다운로드 담당이 실험 데이터와 권리/불확도·실험 조건을 검사하고 원본 해시를 저장. 개발자에게는 지정 물성/경계조건과 calibration 일부만 제공.
2. 교정용과 검증용은 행 무작위 분할이 아니라 전체 독립 시편·재료 배치·기하·운전 조건·시간 주기 단위로 분리. 기존 석고 및 TCLab 자료의 과거 노출 여부부터 기록.
3. 모델 방정식·파라미터·솔버·시간 스텝·FMI 버전·입력 변환·지표/단위·결측 마스크·허용오차·불확도 계산·실패 조건을 Git commit으로 동결하고 대상 파일 해시를 포함한다.
4. 원 실측 목표값 공개 전에 예측 파일을 동결. 목표값을 확인한 뒤 거칠기·열저항·확산계수·흡착계수·표면 조건 등을 조정한 경우 해당 자료는 교정/진단용으로 승격이 아니라 재분류된다.
5. PASS/FAIL/INCONCLUSIVE와 적용범위 밖 상태를 그대로 기록. 모델 개선 후 최초 합격 주장을 위해 독립 새 데이터 또는 최초부터 분리한 holdout을 사용. 과거 검증 파일은 회귀로 유지.
6. 집계 시 측정값·시간축·단위 변환을 소스 파일로부터 재생성하고 허용오차와 별도로 보존한다. 데이터 버전 변경은 새 판정 계약으로 관리.

이는 국제 비교시험의 단계별 공개 구조(https://doi.org/10.1016/j.buildenv.2025.112867)와 V&V20의 비교점 기준(https://doi.org/10.1115/VVS2020-8826)을 기반으로 만든 프로젝트 절차이며, 연구자가 이미 공개 데이터를 열람한 경우 완전한 인간 blind test가 아님을 선언해야 한다.

### 8.6 레지스트리 최소 필드

| 그룹 | 필수 필드(제안) |
|---|---|
| 출처 | dataset_id, DOI/URL, 저자·연도·venue, version, download_date, 파일명·byte·sha256, license_data, license_code, 재배포 허용 여부 |
| 실험 | geometry/CAD version, 좌표·단위, 장치 및 센서, 측정 원리, 배치·시편 ID, 경계 시간 이력, 초기 조건, 물성 독립 측정 여부 |
| 불확도 | 관측량별 표준/확장불확도, coverage factor, 공분산, 계측 범위·검출 한계, 보간·디지타이징 불확도, source |
| 독립성 | CAL/VAL/REG, exposure date, group split, freeze commit, 예측 파일 hash |
| 판정 | COU, validity envelope, QoI/metric/unit, tolerance 및 근거, numerical/input U, bias, PASS/FAIL/INCONCLUSIVE/META_BLOCKED/OUT_OF_SCOPE |
| 추적 | CAD face 역할, model/component version, FMU flags, solver step, coupling settings, checkpoint restore test, raw-to-processed script |

누락은 null/not found로 저장한다. 법적·권리 확인 전 공개 자료 원본을 프로젝트 저장소에 복제하지 않고 링크/해시를 중심으로 관리한다.

## 9. 순위별 권고: 가장 먼저 실행할 공개 자료와 판정식

순위는 기존 자료와 신규 후보를 함께 고려한 이번 조사자의 제안이다. 계측 불확도와 라이선스 완전성, 엔진의 현재 검증 가능 범위, 미검증 범위에 대한 도전 가치 및 취득 부담을 기준으로 하였다. 실제 파일 검수 전 확정 채택이 아니다. 아래에서 $\mathcal G(e,u;\tau)$는 §8.3의 3상 판정 규칙이다. 모든 숫자 $\tau$는 데이터와 비교하기 전 현장 결정 여유에서 결정, 현재 수치는 not found. 수치 벤치마크 자체 기준은 예외적으로 원 규약을 그대로 적용한다.

| 순위 | 데이터 / 경로 | 최초 검증 관측량과 사전 한도 | 승격 조건/제외 |
|---:|---|---|---|
| 1 | NIST TN2342 https://doi.org/10.6028/NIST.TN.2342 | $\Delta p$ Pa, $K_L$ 무차원, 각 지정 Re의 $\mathcal G$; NIST 표의 k=2를 표준불확도로 환산 | 실험 조건의 단일 엘보만, 형상/유체 전이 금지 |
| 2 | PillarHall https://zenodo.org/records/3974438 | 사전 지정 두께 RMSE nm 및 침투 길이 µm(예: plateau의 50% 위치 정의를 고정), 각각 $\mathcal G$ | 광학·좌표 불확도 복구, 동일 profile 튜닝 금지. 반응열은 별도 |
| 3 | KU Leuven 4벽체 https://zenodo.org/records/10998834 | $T$ K, RH pp, 질량 kg, 열유속 W/m²의 시간/공간 지표 별도; 모두 $\mathcal G$ | 물성 제공 후 목표량 비공개 예측, 권리·계측 U 확인; 3단계 결과는 독립 합격 아님 |
| 4 | Dryad Joshi https://doi.org/10.5061/dryad.mcvdnckck | 정상 $R$ K/W 또는 $R''$ m²K/W, 열전대별 온도 RMSE K와 도달 시간 s | uncertainty notebook 재현, 시편 단위 holdout, 과도 접촉법칙의 독립 검증으로 과장 금지 |
| 5 | Richter–Staněk https://data.mendeley.com/datasets/dbfdm6sy6x/1 | $X$ kg/kg, 온도차 K, 흡착/탈착 각각 $\mathcal G$ | 동일 재료 물성만 교정 사용, 주기/시편 구분; U 보완 |
| 6 | Fedchak NIST https://doi.org/10.1116/6.0000657 | $q$ Pa·L/(s·cm²) 또는 사전 정의한 log ratio, 압력 상승 Pa | 수소 24/72%, 물 33% 등 구간별 U 사용; 완전 pump-down 합격은 별도 |
| 7 | Salehi https://doi.org/10.1080/23744731.2016.1268904 및 Coffield https://digital.library.unt.edu/ark:/67531/metadc685433/ | $K_{\rm pair},\Delta K$, 간격·상대 방향별 $\mathcal G$ | CSV/표 U 및 권리 확인, 그림 추출 오차 포함. 단일 엘보 합격 이후 |
| 8 | Parker–Smith https://doi.org/10.26078/cad3-j806 | 분기 유량 kg/s 및 $\beta$ pp, $\Delta p$ Pa, $T$ K. 질량보존 별도 | STEP→face role→모형 자동 연결 경로 시험; 9 사례를 그룹 단위 holdout |
| 9 | NASA 진공 및 매니폴드 https://ntrs.nasa.gov/citations/19720011305 ; https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf ; https://ntrs.nasa.gov/api/citations/19680006288/downloads/19680006288.pdf | 분배·압력손실, $\log_{10}p$ 및 목표압 도달 s, U 포함 $\mathcal G$ | 원시 U·권리 부족 시 E3 탐색만; 현대 자체 측정으로 보완 |
| 10 | HAMSTAD/EN15026/BESTEST https://repository.tno.nl/SingleDoc?find=UID+039cd736-b295-4f3b-b877-02daf79c0779 ; https://wufi.de/download/EN15026_en.pdf ; https://data.ashrae.org/standard140/ | EN 15026 해당 참조해 2.5%, 다른 사례는 지정 프로파일/참조 범위 | A/C 전용. 실험 정확도 점수에 포함 금지 |
| 11 | Huo·Barakat https://hrcak.srce.hr/en/307430 ; https://doi.org/10.1111/jace.16814 | 질량, $X$ kg/kg, $T$ K, 내부 건조 전선 mm; E3 탐색 | 알루미나 전용 독립 물성/원시 파일 및 U 부족; 자체 실험 필요 |
| 12 | FMI Reference FMUs 및 DReaM-ALD https://github.com/modelica/Reference-FMUs ; https://zenodo.org/records/7759195 | 상태복원·이벤트·시간 연속성, 채널 참조해 일치 | A/C/R만. 실험 데이터의 별도 검증과 혼합 금지 |

실행 순서는 번호와 완전히 같을 필요는 없다. 저비용 A/C/R 검증(10,12)은 처음부터 병행해 수치 오류를 제거한다. 실제 E1/E2 독립 판정 1–6을 통해 기존 평가의 가장 낮은 칸을 먼저 메우고, 신규 배관 7–8로 검증 범위를 확대한다. 세라믹/진공/웨이퍼의 독립 물성 및 공개 데이터가 부족한 영역은 프로젝트 자체 시험 설계가 필요하다.

## 10. 남은 공백 및 이 시각이 바꾸는 결정

1. 근접 엘보 상호작용과 3D 상대방향: 자료를 새로 확보했지만 압력손실 전체/분기/열을 한 번에 검증할 통합 3D 시험은 not found.
2. 단일 액상 tee의 현대 원시 파일 및 점별 불확도까지 완비한 공개 범용 시험: not found. NASA 자료의 그림만으로 최종 합격 판정 금지.
3. 순수 알루미나 green body의 완전한 독립 물성/수분·온도 이력: not found. 건축 벽체 자료로 고온 세라믹 정확도를 주장하지 않는다.
4. 실제 펌프 속도 함수와 탈기율을 독립적으로 측정한 현대 전체 pump-down 원시 패키지: not found. NIST 소스항 결과로 범위를 좁힌다.
5. 과도 웨이퍼 접촉저항·열원·온도 동시 독립 실험: not found. Dryad 정상 저항 및 이력은 별도.
6. 임의 표면 반응열·공급 변화와 채널 흡착을 동시에 계측한 open raw: not found. ALD benchmark는 단일 조건의 침투 형상.
7. 각 자료의 실제 행 수, SHA-256, 불확도 표 전체, 실행 결과: 이번 조사의 직접 다운로드/실행 미수행으로 해당되는 값은 not found. 향후 파일 검수 없이 E1 확정하지 말 것.
8. 프로젝트 공정 용도별 실제 허용오차: not found. 소유자가 물리량의 수치 예산과 잘못된 의사결정 비용을 사전 승인해야 한다.

아래 최종 표에서 각 행은 기존 일반 조사를 중복하지 않고 공개 재사용 증거라는 관점이 프로젝트에 추가하는 조치를 연결한다. 수치 기준 및 우선순위는 조사자의 제안이며 합격 주장이나 구현 완료가 아니다.

| 우리 사례에 바뀌는 점 | 직접 근거 URL |
|---|---|
| 단일 엘보 성공 이후 연속 Z/U 및 상대 회전 엘보를 독립 검증으로 추가, K 단순 합산의 한계를 시험 | https://doi.org/10.1080/23744731.2016.1268904 ; https://digital.library.unt.edu/ark:/67531/metadc685433/ |
| 실제 STEP과 9개 실험으로 자동 형상 연결 및 분기·열유동을 동시에 시험 | https://doi.org/10.26078/cad3-j806 |
| 4종 벽체 XLSX와 국제 비교시험의 단계별 공개를 채택, 열/습기 공동 판정 및 교정·검증 분리 | https://zenodo.org/records/10998834 ; https://doi.org/10.1016/j.buildenv.2025.112867 |
| 목재 흡탈습 CC BY 4.0 재사용 가능 확인, 세라믹 내부 분포 별도 비교 | https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://doi.org/10.1111/jace.16814 |
| 진공 탈기 불확도 33% 등의 실측 한계를 반영, 소스와 펌핑 속도 식별을 분리 | https://doi.org/10.1116/6.0000657 |
| 열회로는 Dryad의 CAD·원시 온도·불확도 분석을 활용하되 과도 h_c 독립 검증으로 과장하지 않음 | https://doi.org/10.5061/dryad.mcvdnckck ; https://doi.org/10.1016/j.tsep.2024.102437 |
| PillarHall 실측과 MIT DReaM-ALD를 E/C로 나누고 막 두께·좌표 품질 및 침투 지표 동결 | https://zenodo.org/records/3974438 ; https://zenodo.org/records/7759195 ; https://doi.org/10.1039/D0CP03358H |
| 허용오차는 용도 위험/결정 여유로부터 사전 결정, V&V 20 불확도와 별도로 3상 판정 | https://doi.org/10.1115/VVS2020-8826 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.inderscience.com/info/e_inarticle.php?artid=26832 |
| 해석해·코드 비교·실험·회귀의 증거 칸 분리, 상태복원 및 물리 검증 독립 관리 | https://wufi.de/download/EN15026_en.pdf ; https://data.ashrae.org/standard140/ ; https://pages.nist.gov/fds-smv/manuals.html ; https://fmi-standard.org/docs/3.0.2/ |
