---
id: S103-webgpt-data
question_id: S103
domain: semiconductor-processes
source: webgpt-data
title: 노광량과 초점 오차에 따른 선폭 허용창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DUV_LITHOGRAPHY 행의 공정 모델·실측 연결 한계
---
# S103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S103 — 초점–노광량 행렬(FEM) 선폭 모델: 공개 데이터·벤치마크·오픈소스 조사

조사일: 2026-11-29. 일반 웹 검색 및 GitHub 플러그인 사용. Deep Research 미사용.

## 0. 요약과 이번 시각의 범위

기존 S103 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S103/webgpt.md)를 읽었다. 기존에 확보한 Robertson 2002 KrF, Kritsun 2007 ArF, Mack 2022 EUV, NIST mds2-2290 산란 CSV, NIST CD-AFM 자료를 반복 조사하지 않고, 추가적인 실험·재현 코드·벤치마크·권리 조건에 집중한다. 기존 보고서의 6계수 역dose Bossung 모델은 비교의 기준으로만 사용한다.

**결론: 공개 데이터로 모델의 알고리즘·재현성·계측 처리는 단계적으로 검증할 수 있지만, DUV 양산 장비의 절대 ADI CD 정확도를 승인할 만한 완전 공개 FEM 원시표는 이번에도 not found이다.** 가장 유용한 추가 자산은 다음과 같다.

- 실측 선폭 및 장비 성능 수치: Mack, Stephanakis, Hershel (1986)의 광대역 UV 실험, Figure 12–13. 구형 공정이지만 SEM 반복성/정확도와 focus 정확도가 명시되어 있는 별도 실측 검증 후보다. https://www.lithoguru.com/scientist/litho_papers/1986_5_Lumped%20Parameter%20Model%20of%20Photolithographic%20Process.pdf
- 새로운 193 nm 실측 FEM: Smith et al. (2018), Lab on a Chip, 보충자료 Figure S3. 레지스트 기둥 직경과 간격으로 관측량이 다르므로 선폭과 분리하여 재사용한다. https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf
- 가장 관련 높은 공개 계산 벤치마크: He et al. (2025), NeurIPS LithoSim. 4,087,574개 행의 다운로드 자료이며 dose·defocus·source·mask가 입력에 포함된다. 실측 데이터가 아닌 계산된 resist image이고, 데이터 라이선스 표기가 서로 충돌한다. https://huggingface.co/datasets/grandiflorum/LithoSim ; https://dw-hongquan.github.io/LithoSim/
- 작은 합성 기준: OpenILT/ICCAD 2013, pyoptics. 이미지-선폭 변환, 보간, 단위, 공정창 코드를 검산하기에 적합하다. https://github.com/OpenOPC/OpenILT ; https://aeberspaecher.github.io/pyoptics/api/generated/pyoptics.litho.metrics.html
- 실제 CD의 계층적 변동을 검증하는 별도 자료: NIST/SEMATECH e-Handbook의 LITHOGRA.DAT, 450행. FEM 입력은 없다. https://www.itl.nist.gov/div898/handbook/pmc/section6/pmc611.htm

판정 등급(이 보고서의 제안): M = 실물 계측, G = 논문 그림/요약으로만 접근 가능한 실물 계측, S = 계산/합성 기준, T = 도구/실행법, X = 목표 관측량이 달라 참고만 가능한 자료. 출처의 공개 여부와 재배포 권한은 별도 필드로 관리한다. 'not found'는 이번 조사에서 확보하지 못한 항목이며 전 세계에 존재하지 않는다는 주장은 아니다.

## 1. 검증하려는 물리량과 데이터 계약 (a)

TAKT에서는 코팅, DUV 노광, 현상, 식각을 연속 재료 변화로 구현한다. 이 보고서는 코팅 및 전처리 이후부터 노광/고정 PEB/현상을 마친 시점까지를 대상으로 한다. ADI(현상 후 검사) resist CD를 평가하고 식각 후 구조(AEI), 마스크 CD, 산란광 및 결함 판정은 서로 다른 출력으로 둔다. 실제 DUV 공정에서 노광 후 현상 CD와 후속 RIE를 분리할 수 있는 사례: Smith et al. (2018), ESI §1.1, Figure S3. https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf

| 변수 | 단위·계측/메타데이터 | 자료 재사용 시 확인 |
|---|---|---|
| E | mJ/cm², 웨이퍼 면 입사 에너지 밀도; 교정된 에너지 밀도계 및 노광 로그 | 설정값 E_cmd, 전달값 E, 무차원 dose factor를 구별. 193 nm 교정 참조 https://www.nist.gov/publications/dose-meter-calibration-system-193-nm |
| F | nm, 설정 focus offset과 실제 초점 참조면/부호를 기록 | 자동초점 원점과 최적 CD 초점은 별개. UCSB SOP https://wiki.nanofab.ucsb.edu/wiki/ASML_Stepper_3_Standard_Operating_Procedure ; https://wiki.nanofab.ucsb.edu/wiki/Lithography_Calibration_-_Analyzing_a_Focus-Exposure_Matrix |
| p | nm, 웨이퍼 스케일 동일 방향 인접 feature 중심 간격 | 선+공간 주기, mask 배율, 설계/실측 pitch 구분. Smith ESI Figure S3에 400 nm 피치, 150 nm square mask 표기 https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf |
| NA | 무차원, n sin(theta); 광학장비 pupil 설정 및 독립 pupil 교정 | n은 이미지측 굴절률, theta는 최대 광선 반각. 광학계 스케일 https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion ; 독립 장비별 NA 성적서와 불확도는 not found |
| lambda | nm, 광원의 진공 파장/스펙트럼 | 광대역 UV의 단일 유효 파장과 ArF 단색 근사를 구별. Mack et al. (1986) 실험부 https://www.lithoguru.com/scientist/litho_papers/1986_5_Lumped%20Parameter%20Model%20of%20Photolithographic%20Process.pdf |
| C | nm, 지정 단면 높이와 에지 검출 정의로 측정된 CD | CD-SEM/OCD, scale calibration, 알고리즘, 반복성, bias, sample count. CD-SEM 모델 기반 참조 ISO 21466:2019 https://www.iso.org/standard/70944.html |
| recipe | resist, tone, thickness, bake/develop, substrate, BARC, illumination, pattern geometry | 다르면 다른 교정 그룹. UCSB의 substrate matching 안내 https://wiki.nanofab.ucsb.edu/wiki/Lithography_Calibration_-_Analyzing_a_Focus-Exposure_Matrix |

입력 적산 및 관측 정의(본 연구의 명시적 데이터 계약):
$$
 E(t)=\int_0^t q(s)\,ds,\qquad E_{k+1}=E_k+q_k\Delta t_k,\qquad
 C_i=x_{R,i}-x_{L,i}.
$$
q: mW/cm², 시간 s, E: mJ/cm²; x_R, x_L: nm, 동일 높이/경계 규칙. q가 변동할 때는 위치별 적산. F가 고정되지 않는 노광은 별도 이력 모델 필요. 실제 시간파형이 없는 FEM에서 가상 q를 실제 스캐너 로그라고 주장하지 않는다. 도즈 계측 근거 https://www.nist.gov/publications/dose-meter-calibration-system-193-nm ; CD 계측 표준 https://www.iso.org/standard/70944.html .

실험 원시행에 최소한 dataset_id, source_url, figure_or_table, evidence_type, license, recipe_id, wafer_id, field_id, feature_id, dose_value, dose_unit, dose_basis, focus_nm, focus_reference, pitch_nm, mask_cd_nm, NA, wavelength_nm, measurement_stage, CD_definition, CD_nm, u_CD_nm, repeat_count, validity_flag, extraction_method, u_digit_nm, source_hash를 둔다. 모르는 값은 null과 not found 사유를 함께 기록한다. 수치 변환은 원래 입력을 보존한 별도 열로 생성한다. 특히 이미지 해상도나 반복성 표기만으로 측정 장비의 절대 표준불확도를 생성하지 않는다.

## 2. 새 실물 측정 증거 (d)와 계수 후보 (c)

### 2.1 M/G1 — 구형 광학 선폭 FEM: 모델–실험 비교와 계측 제한이 동시에 있는 자료

Chris A. Mack, Adonis Stephanakis, Ron Hershel (1986), “Lumped Parameter Model of the Photolithographic Process”, Kodak Microelectronics Seminar Interface '86, pp. 228–238. 공개 전자 재인쇄본: https://www.lithoguru.com/scientist/litho_papers/1986_5_Lumped%20Parameter%20Model%20of%20Photolithographic%20Process.pdf

획득: 위 PDF의 “COMPARISON WITH EXPERIMENTAL DATA”, pp. 232–233, Figure 12–13(그림 페이지 인쇄쪽수 237), Figure 16(238)을 이용한다. 12쪽 분량 전자 재인쇄본의 실제 측정 심볼만 추출하고 적합 선은 별도 분류한다. 공개 다운로드 가능하나 첫 페이지에 개인용 한 부 이외의 복제·배포·상업 복제·변경 제한이 명시되어 있다. 오픈 데이터 라이선스가 아니다. 저장소에는 링크와 문헌 요약만 보관하고 원 그림/전체 디지털화 표의 재배포는 권리 확인 후에 한다.

| 항목 | 원문 정보/단위 |
|---|---|
| 장비 | Ultratech 1000 stepper, NA=0.315, 부분결맞음 sigma=0.45 |
| 광원 | 390–450 nm 광대역, 이미지 계산에 420 nm 사용 |
| 막 | Si 위 AZ1470 1.1 µm |
| 현상 | 5:1 AZ developer, 90 s |
| 패턴 | 1.0 µm line/space, 따라서 계산 pitch 2.0 µm |
| 초점 | 0, ±2, ±3 µm의 5개 설정; Figure 12에는 0, +2, +3 µm 범례로 표시 |
| CD 계측 | 자동 SEM 선폭, 반복성 ±0.02 µm(±20 nm), 정확도 ±2.5%라는 원문 표기 |
| 초점 계측 | 정확도 ±0.25 µm(±250 nm) |
| 노광량 축 | nominal energy에 대한 자연로그; 절대 nominal dose 및 점별 dose 불확도 not found |
| 모델 적합 | 유효 contrast gamma=1.6, 유효 두께 D_eff=1.5 µm |
| raw 행수 및 별도 불확도 | 총 측정 포인트 수, 개별 반복, 신뢰수준/coverage factor, CSV: not found |

위 수치의 출처는 동일 원문의 실험부 및 Figure 12–13이다. 반복성 ±20 nm와 정확도 ±2.5%는 표준불확도(1σ)로 명시되어 있지 않다. 서로 독립이라고 가정하거나 임의로 제곱합을 취하면 안 된다. 1 µm 선폭의 2.5%가 25 nm라는 산술은 가능하지만 이는 기준 장비가 해당 크기에서 달성한 표준불확도라는 뜻이 아니다.

이 자료의 장점은 모델 적합과 실제 SEM 데이터가 구별되어 있고, 장비의 정확도가 목표 CD의 스케일과 함께 나와 있다는 것이다. 한계: (i) DUV가 아니므로 ArF 교정계수 전용 금지, (ii) +/- focus 정보가 그림에서 접혀 보일 수 있어 비대칭 모델의 근거로 사용하기 어려움, (iii) 원 실험에 전 영역을 적합한 Figure 13은 홀드아웃이 아님, (iv) 본 연구에서 Figure 12 좌표를 수치화하지 않았으므로 실측 RMSE not found.

원 논문의 lumped parameter model(LPM), Eq. (8)을 상대 노광량 형태로 옮기면:
$$
 \left(\frac{E}{E_{\rm clear}}\right)^{\gamma}
 =1+\frac{1}{D_{\rm eff}}\int_0^x
 \left(\frac{I(\xi;F)}{I(0;F)}\right)^{-\gamma}d\xi .
$$
x는 대칭 feature의 반폭(길이 단위), xi는 위치, I는 동일 기준의 상대 aerial intensity, gamma는 무차원 contrast, D_eff는 유효 두께(예: µm), E_clear는 x=0에서의 해당 레시피 dose-to-clear(E와 동일 단위). 선/공간 tone에 맞는 좌표 정의를 사용해야 한다. 논문 Eq. (8)은 로그 에너지 표현이며 적분의 dummy variable을 xi로 정리했다. 출처: https://www.lithoguru.com/scientist/litho_papers/1986_5_Lumped%20Parameter%20Model%20of%20Photolithographic%20Process.pdf .

[확립/원문 관측] 위 gamma, D_eff는 해당 실험의 적합치이다. [제한] 독립 계측된 물질 고유 상수가 아니다. [제안] 이 모델은 기존 Bossung 응답면과 다른 물리 기반 비교 기준으로 사용하되 실제 aerial image 또는 공개 계산 이미지를 별도로 제공해야 한다. 저자의 다른 NA에 대한 전이 예측은 모델 계산이지 이번 자료의 독립 검증 증거가 아니다.

### 2.2 M/G2 — ArF 193 nm 현상 후 기둥/간격 CD FEM, 2018

Joshua T. Smith, Benjamin H. Wunsch, Navneet Dogra et al. (2018), “Integrated nanoscale deterministic lateral displacement arrays for separation of extracellular vesicles from clinically-relevant volumes of biological samples”, Lab on a Chip 18(24), 3913–3925, DOI https://doi.org/10.1039/c8lc01017j ; 서지 https://pubmed.ncbi.nlm.nih.gov/30468237/ .

획득: https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf 의 §1.1(pp.3–4), Figure S3(p.17). Figure S3(a–c)는 현상 후 SEM 사진과 예시 CD, (d–e)는 각 FEM 설정의 기둥 직경 D0와 간격 G 그래프. ESI의 © RSC 2018 표기를 확인했으며 FEM 원시 데이터 자체의 독립 오픈 라이선스는 not found. 원 그림/전체 추출 데이터 재배포는 보류한다. PDF 텍스트와 캡션을 읽었으나 웹 PDF 스크린샷은 타임아웃되어 개별 도표점을 읽지는 못했다.

| 항목 | 확인 내용 |
|---|---|
| 장비 | ASML PAS 5500/1100 B-4X, 193 nm, NA 0.75 |
| 웨이퍼/막 | 200 mm Si, 300 nm SiO2, 500 nm HM8006 OPL, 70 nm SHBA-940-L35 Si ARC, 126 nm negative-tone AIM7946-126 |
| 현상 | NBA FN-DP001 |
| 패턴 | mask의 150 nm square pillar, pitch 400 nm |
| FEM dose 축 | 16–30 mJ, 2 mJ 간격(원문 단위 표기 그대로; cm² 분모의 명시/독립 에너지 계측 기록 not found) |
| FEM focus 축 | −0.2…+0.3 µm, 0.1 µm 간격 |
| 규모 | 8×6=48개 계획 조합(보고서 계산); 각 점 유효 여부·반복 수 not found |
| CD 계측기 | AMAT NanoSEM 3D Automated CD Metrology System autoscan |
| 관측량 | ADI pillar diameter D0, gap G; 선형 line/space와 다름 |
| 장비 불확도 | 점별 SEM 불확도/scale calibration, focus/dose 실제값의 불확도, 원 SEM 파일, CSV not found |

캡션에 숫자로 공개된 실제 CD 쌍(전체 48점 raw table은 아님):

| dose (원문 mJ) | focus (nm로 환산) | gap G (nm) | 위치 |
|---:|---:|---:|---|
| 16 | +100 | 202 | Fig. S3(a) |
| 22 | +100 | 149 | Fig. S3(b) |
| 30 | 0 | 103 | Fig. S3(c) |

출처: https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf , §1.1 및 Figure S3 캡션. 두 동일 초점 점으로 유한차분을 구하면 (149−202)/(22−16)=−8.83 nm/(원문 dose 단위)이다. **본 보고서의 산술**이며 국소 미분, 원문 추정 계수, 독립 계측 상수 모두 아니다. 또한 negative-tone pillar의 gap이므로 positive-tone 잔존 line CD 계수의 부호/값으로 전용하면 안 된다. 논문의 최종 기판 gap 80–225 nm 범위는 식각과 산화 touch-up까지 포함할 수 있으므로 이 범위를 ADI FEM 결과로 전용하지 않는다.

재사용 방안: 2D pattern adapter를 구축하여 pillar gap을 별도 observable로 등록한다. 같은 높이/방향에서 중심 간격 p와 동일한 직경 D라면 기하학적 이상 관계 G=p−D이다. 실제 D0의 축/형상 정의를 확인한 뒤에만 이 관계를 검산한다. S3(d,e)의 실제 점과 정의를 확보하지 않은 상태에서 모든 D0를 역산해 원문 측정값처럼 저장하지 않는다.

### 2.3 G3 — i-line 선폭 FEM 후보, RIT

Jason L. Burkholder (2000), “Lithographic Process Evaluation by CD-SEM”, Journal of the Microelectronic Engineering Conference 10(1), Article 2. https://repository.rit.edu/ritamec/vol10/iss1/2/

공개 초록: Canon FPA 2000-i1 stepper, SSI 150 coat/develop, Hitachi S-6780 CD-SEM. Dose 120–200 mJ/cm², 간격 10 mJ/cm²; focus −0.5…+1.5 µm, 간격 0.25 µm. 따라서 전조합을 사용했다고 가정할 경우 9×9=81 계획점이다(산술, 실제 유효행수는 not found). 저자는 ±10% 이상의 CD 변화 범위를 얻었다고 보고한다. 다운로드 링크 https://repository.rit.edu/cgi/viewcontent.cgi?article=1247&context=ritamec 는 이번 열람에서 HTTP 403을 반환했다. 원시 표/그림 위치/정확한 pitch/NA/계측 uncertainty/라이선스: not found. 초록의 장비·설정 범위만 추가 후보 목록에 등록하며 검증 데이터로 계산하지 않는다.

### 2.4 G/T4 — UCSB 공개 실제 장비의 FEM 절차와 SPC

Demis D. John (2024-10-22), UCSB Nanofab Wiki, “Lithography Calibration - Analyzing a Focus-Exposure Matrix”. https://wiki.nanofab.ucsb.edu/w/index.php?title=Lithography_Calibration_-_Analyzing_a_Focus-Exposure_Matrix&oldid=163336

장비/획득: https://wiki.nanofab.ucsb.edu/wiki/ASML_Stepper_3_Standard_Operating_Procedure ; https://wiki.nanofab.ucsb.edu/wiki/Stepper_3_%28ASML_DUV%29 ; https://wiki.nanofab.ucsb.edu/wiki/Process_Group_-_Process_Control_Data .

- 문서의 설명용 ideal FEM은 dose 11–18(원문 mJ 표기) 8열, focus −0.2…+0.4 µm 7행으로 56개 이진 판정 셀이다. 이 표는 실측 CD가 아니다.
- 동일 문서는 실제 ASML stepper의 nominal 200 nm isolated waveguide 예시 사진과 선택 중심 dose 15 mJ, focus −0.05 µm를 명시한다. 이미지 credit: Xuefeng Li, Joshua Castro, Lillian Thiel, Max Meunier, Galan Moody. 전체 실제 수치 CD, 사진 원본 크기와 uncertainty: not found.
- coarse→fine FEM, ASML 5500/300의 coarse focus 탐색 예 ±0.10~0.15 µm와 dose 단계 약 nominal의 10%, 양쪽 불량 경계를 포함해야 한다는 지침을 제공한다. 이는 실험 운영 권장치이지 보편 공정창이 아니다.
- 별도 Process Group은 320 nm feature SEM/CD 반복성 및 위치별 균일도 자료를 링크한다. 이번 검색에서 소개 페이지까지 확인, 연결된 데이터 시트의 행수/필드별 설정/라이선스 및 실제 SEM 원본 접근은 not found.

사용: pass/fail window 추출과 불연속/가장자리 잘린 FEM 테스트, 실제 운영 SOP 기반 신규 실험 계획. 사용 불가: 예시 표를 물리적 CD 곡선의 학습용 데이터로 삼기. 사이트/제3자 이미지의 명시 재배포 허락: not found. 링크만 저장.

### 2.5 M/X5 — NIST 실제 선폭 계층 변동 데이터

NIST/SEMATECH e-Handbook of Statistical Methods, §6.6.1.1 “Background and Data”, lithography process case study. https://www.itl.nist.gov/div898/handbook/pmc/section6/pmc611.htm

원 자료 직접 링크: https://www.itl.nist.gov/div898/handbook/datasets/LITHOGRA.DAT . 본문 표 및 text file 열람 확인. 30 cassette × 3 wafer × 5 site = 450행, 6열(cassette, wafer, site, raw line width, sequence, cleaned line width). 공식 HTML에 R 및 Dataplot 분석 코드 링크가 있다. 측정량은 linewidth지만 해당 페이지에서 단위/NA/피치/도즈/초점/장비 절대 불확도는 not found. 따라서 nm로 환산하거나 DUV ADI FEM 자료로 넣지 않는다. 공식 원데이터를 사용하고 cleaned 열과 raw 열을 혼합하지 않는다.

라이선스: NIST 일반 정보는 저작권 별도 표시 제외 복사/배포 가능, 적절한 출처 표기 요청, 개별 자료 제한은 따로 확인. https://www.nist.gov/copyrights-disclaimers . 이 특정 외부 기원 가능 데이터의 별도 SPDX 표기 not found.

재사용: 장비/lot/wafer/site 데이터 계층과 통계 파이프라인을 검산한다. 제안 혼합모형:
$$
 Y_{cws}=\mu+a_c+b_{cw}+g_s+\epsilon_{cws}.
$$
Y는 원 데이터의 CD 단위, mu는 전체 평균, a_c cassette 효과, b_cw cassette 내 wafer 효과, g_s site 고정효과, epsilon 잔차. 이는 본 연구의 구조 제안이며 NIST 표의 450값으로 분산성분을 실제 추정하지는 않았다. 450개의 값은 450 독립 wafer가 아니다. 데이터 분할은 cassette 단위(예: 1–24 훈련, 25–30 holdout)로 하고, 신규 wafer 생성과 위치 변동 모듈만 비교한다. 도즈 민감도·초점 곡률·절대 ADI CD 승인에는 불충분하다.

### 2.6 독립 물성 측정의 연결 후보(계수는 CD 응답면과 구분)

Kang, Wu, Choi, Prabhu, De Silva, Ober (2010), Macromolecules, “Characterization of the photoacid diffusion length and reaction kinetics in EUV photoresists with IR spectroscopy”. NIST 공식 레코드 https://www.nist.gov/publications/characterization-photoacid-diffusion-length-and-reaction-kinetics-euv-photoresists-ir ; 저자 PDF 링크 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=904320 .

IR 분광/반사측정용 bilayer로 PEB의 탈보호 시간변화, 반응·포획·확산 계수를 추정한 실험이다. 서로 다른 polymeric/molecular resist 비교이고, CD dose–focus 회귀와 독립된 물성 측정이라는 점에 가치가 있다. 원시 시간–온도–농도 표, 자료 크기, 해당 DUV recipe로 연결할 수 있는 수치 계수표, 오픈 데이터 라이선스는 not found(이번에는 공식 초록만 확인). 확산거리 하나만으로 CD를 확정하지 않는다.

Lavery, Vogt, Prabhu, Lin, Wu, Choi (2006), JVST B 24(6), “Exposure Dose Effects on the Reaction-Diffusion Process in Model Extreme Ultraviolet Photoresists”. https://www.nist.gov/publications/exposure-dose-effects-reaction-diffusion-process-model-extreme-ultraviolet-photoresists . 중성자 반사측정으로 특정 모델 EUV polymer의 탈보호 공간 길이를 확인한 실험. 공식 초록의 긴 거리 경로 10–100 Å(1–10 nm), 추가 sub-nm 경로는 해당 재료 조건의 관측이며 DUV 공통 확산계수 범위가 아니다. raw 프로파일 및 라이선스 not found. 이 측정은 PEB 반응-확산에만 연결할 수 있고 FEM CD holdout이 아니다.

**공개된 독립 계수에 대한 판정:** 기존 일반 보고서의 6개 Bossung 계수 각각을 동일 장비/레지스트에서 독립적으로 측정한 공개 자료: not found. 광학 해상도 스케일, LPM 적합계수, 공개 합성 설정 및 물성 측정은 별개 종류의 근거이다.

## 3. 공개 계산 데이터·벤치마크·재현 패키지

### 3.1 S1 — LithoSim (NeurIPS 2025), 최우선 다변량 합성 기준

Hongquan He, Zhen Wang, Jingya Wang, Tao Wu, Xuming He, Bei Yu, Jingyi Yu, Hao Geng (2025), Advances in Neural Information Processing Systems 38, Datasets and Benchmarks Track. https://papers.nips.cc/paper_files/paper/2025/hash/e6f1c64aa72e867b6dc54e87d1d196c8-Abstract-Datasets_and_Benchmarks_Track.html ; 저자 원문 https://www.cse.cuhk.edu.hk/~byu/papers/C300-NeurIPS2025-LithoSim.pdf .

| 항목 | 확인 사항 |
|---|---|
| 획득 | https://github.com/dw-hongquan/LithoSim ; https://huggingface.co/datasets/grandiflorum/LithoSim ; pretrained https://huggingface.co/grandiflorum/LithoSim |
| 크기 | 공식 HF 카드 4,087,574 rows / 136 GB. 전체 원본 다운로드는 수행하지 않음 |
| 기하 | 4096×4096 mask, 16 µm² 영역(논문 §3.1); 등간격 정사각 격자라면 계산상 4000/4096≈0.977 nm/pixel, 실제 이미지 저장 격자/배율은 loader 확인 전 확정하지 않음 |
| 광학 | 논문 §3.2 NA 1.35, λ=193 nm |
| 변화 | 논문 §3.1 dose factor α∈[−0.12,0.12], defocus β∈[−80,80]; Table 1은 source 620, dose 13, defocus 5 |
| 확인한 데이터 행 | HF metal subset의 train 예시는 dose −0.10…0.10, defocus −40/0/+40, source_simple.src, mask.png, RI_dose_..._defocus_....png |
| 분할 | Metal/OPC-Metal/Via/OPC-Via, 각 70/10/20% train/val/test; OOD 별도 M3/via·dipole/quasar. https://dw-hongquan.github.io/LithoSim/data-info.html |
| 라이선스 | 프로젝트 페이지는 코드 Apache-2.0, 데이터 CC BY-NC 4.0. 그러나 논문이 연결한 HF 공식 카드 표시는 AFL-3.0. https://dw-hongquan.github.io/LithoSim/ ; https://huggingface.co/datasets/grandiflorum/LithoSim |
| 결함/제약 | 논문 §5 및 checklist: 고정 resist kinetics와 균질 광학상수 근사, 전체 제조/EDA 연결 미완성. 실제 SEM 검증용 원시 CD와 uncertainty: not found |

범위 차이(논문 최대 범위 vs subset 실제 행), absolute dose E0 미확인, source ID 보존 및 경로 문제에 주의한다. HF 미리보기의 파일 경로는 저자 환경의 /home/hehq/... 절대 경로이므로 다운로드한 local root에 재매핑하는 manifest가 필요하다. Defocus 저장값의 물리 단위와 부호는 loader/메타데이터를 확인 후 nm로 변환한다. 모든 subset이 13×5 완전 격자라는 가정은 하지 않는다. 라이선스 충돌은 문서만으로 해결할 수 없으므로 저자의 서면 확인 전 상업 데이터 학습·내장·재배포 금지(보수적 프로젝트 정책). 모델 가중치의 별도 라이선스 확인도 필요하다.

실행 재현의 판정: 이 데이터는 source, mask, dose, defocus에 대응하는 계산 RI를 입력·출력 쌍으로 공급하여 **대리모형이 참조 계산을 얼마나 따라가는지** 평가한다. 측정된 레지스트 물리계수, scanner calibration 및 SEM uncertainty를 제공하는 실험 데이터로 분류하지 않는다. 논문 Table 4는 OPC-Metal 학습→Metal 테스트에서 ED-CNN의 IoU 74.58%(ID 대비 17.74%p 하락)를 보고한다. 동일 논문의 계산 데이터에 대한 결과이며 실제 wafer 수율이 아니다. 이처럼 layout/tone/OPC 그룹별 holdout이 필요하다. 원문 https://www.cse.cuhk.edu.hk/~byu/papers/C300-NeurIPS2025-LithoSim.pdf ; 라이선스/크기는 위 공식 카드. 대규모 학습을 처음부터 할 필요 없이 고정 mask/source의 작은 sweep만 먼저 등록한다.

### 3.2 S2 — LithoBench (NeurIPS 2023)

Su Zheng, Haoyu Yang, Binwu Zhu, Bei Yu, Martin Wong (2023), NeurIPS 36 Datasets and Benchmarks. https://papers.nips.cc/paper/2023/hash/604b9fa9e1c16284e6517d923cf9ff20-Abstract-Datasets_and_Benchmarks.html ; 원문 PDF 링크 https://papers.nips.cc/paper_files/paper/2023/file/604b9fa9e1c16284e6517d923cf9ff20-Paper-Datasets_and_Benchmarks.pdf .

획득: https://github.com/shelljane/lithobench ; 데이터 https://drive.google.com/file/d/1MzYiRRxi8Eu2L6WHCfZ1DtRnjVNOl4vu/view?usp=sharing ; 모델 https://drive.google.com/file/d/1N-VCv0gX49zzVWlwSs0yDqq2zKNQHKNB/view?usp=sharing . 저장소에 설치·훈련·평가 안내와 MetalSet/ViaSet, 시험 전용 StdMetal/StdContact가 있다.

크기: 논문 초록 120k 이상 tiles, 정확한 tar 크기/실 다운로드 여부 not found. 실제 설계에서 crop한 기하도 있으나 reference aerial/resist 결과는 계산 모델과 ILT로 생성한 값이다. 코드 MIT https://github.com/shelljane/lithobench/blob/main/LICENSE ; 별도 tar 및 사전 학습 가중치/원 layout의 권리까지 MIT라는 명시 근거는 not found. README에서 데이터 파일명 안내가 lithomodels.tar.gz와 lithodata.tar.gz로 섞여 있어 압축 파일 실제 이름 및 sha256 확인 필요. 저자는 일부 복소수 layer의 멀티 GPU 문제 때문에 CFNO/DOINN 단일 GPU를 권장한다. https://github.com/shelljane/lithobench .

적합 용도: 이미지→CD/edge 추출, pattern shape 및 fixed corner에서 EPE/PVBand 평가. 불가능: 절대 dose, continuous focus–dose 곡면, 레지스트별 실제 선폭 계수. LithoSim 논문 Table 1의 비교 설명에서도 LithoBench의 source/dose/defocus 변동 입력이 제한되어 있음을 확인한다. https://www.cse.cuhk.edu.hk/~byu/papers/C300-NeurIPS2025-LithoSim.pdf .

### 3.3 S/T3 — ICCAD 2013 마스크 최적화 대회와 OpenILT

Shayak Banerjee, Zhuo Li, Sani R. Nassif (2013), IEEE/ACM ICCAD, “ICCAD-2013 CAD contest in mask optimization and benchmark suite”, https://doi.org/10.1109/ICCAD.2013.6691131 ; IBM 저자 페이지 https://research.ibm.com/publications/iccad-2013-cad-contest-in-mask-optimization-and-benchmark-suite .

대회는 제공된 mask transfer model에서 패턴 fidelity와 PV band, 실행시간을 평가한다. 실제 fab SEM CD 경연이 아니다. 공식 배포의 모든 원본 파일/별도 라이선스는 not found. 대회 모델을 재구현한 OpenILT(Stanley Zheng 등의 공개 저장소)의 사용을 우선 검토한다.

획득: https://github.com/OpenOPC/OpenILT ; 코드 MIT https://github.com/OpenOPC/OpenILT/blob/main/LICENSE ; benchmark/ICCAD2013, kernel, pylitho/exact.py, pylitho/simple.py, pyilt/evaluation.py, config/lithosimple.txt. README의 10개 M1_test1–10 사례와 2048² 처리, 유효 중심 1024² 영역을 기준으로 할 수 있다. repo 실제 MB, 전체 케이스와 원 kernel의 독립 데이터 라이선스/실측 교정 불확도는 not found.

직접 읽은 config/lithosimple.txt(8줄, 130 bytes):
| 변수 | 설정 |
|---|---:|
| KernelNum | 24 |
| TargetDensity | 0.225 |
| PrintThresh | 0.5 |
| PrintSteepness | 50 |
| DoseNom | 1.00 |
| DoseMin / DoseMax | 0.98 / 1.02 |

출처 https://github.com/OpenOPC/OpenILT/blob/main/config/lithosimple.txt ; 모델 코드 https://github.com/OpenOPC/OpenILT/blob/main/pylitho/simple.py . 이 값들은 공개 계산 설정이며 resist 물성 계수, mJ/cm², nm, 측정된 focus 축 범위가 아니다. nominal/max/min 출력에는 focus/defocus kernel 조합이 들어간다. 세 corner만으로 continuous FEM을 식별할 수 없으며, 동일 mask/source에 대한 고밀도 sweep은 별도 생성해야 한다.

일반적 Hopkins SOCS 형태(계산 기준):
$$
 I_\beta(x,y)=\sum_{j=1}^{K}w_j |(M*h_{j,\beta})(x,y)|^2,\qquad
 B(x,y)=\mathbf 1\{g(D,I_\beta)\ge T\}.
$$
M: mask transmission(무차원), h: optical kernel, w: 가중치(정규화 관례 의존), K: 모드 수, beta: focus index, D: dose factor, T: 무차원 threshold, B: 이진 resist label. g의 dose 적용 위치/제곱 여부/시그모이드/threshold 및 tone은 코드별로 확인한다. 이 식은 일반 표현이지 OpenILT exact.py의 모든 계산을 동일하다고 단정하지 않는다. 출처 https://github.com/OpenOPC/OpenILT ; LithoSim Appendix A.1 https://www.cse.cuhk.edu.hk/~byu/papers/C300-NeurIPS2025-LithoSim.pdf .

재현: 우선 동일 config와 mask를 입력하고 exact/simple 출력, 좌표 중심, crop과 threshold를 비교한다. 단, 두 구현이 같은 kernel/모델을 공유하므로 둘의 일치는 독립 물리 검증이 아니다.

### 3.4 T4 — TorchLitho

개발자 공개 저장소 https://github.com/TorchOPC/TorchLitho ; README의 관련 논문 목록 및 설치 안내 참조. 미분 가능 Abbe/Hopkins/TCC 이미징과 analytical resist development 모델을 표방한다. Imaging.ipynb, ImagingModel.csv, mask.csv가 보이며 후자는 예제/모델 입력으로 취급, 실제 wafer FEM CSV라는 근거 not found. 코드 GPL-3.0, https://github.com/TorchOPC/TorchLitho/blob/main/LICENSE . 버전별 repo 바이트 크기, 실제 FEM 계측 검증 수, vector optics 완성 범위는 not found(README에 작업 중 표시). 코드 통합은 배포 형태의 GPL 의무를 검토해야 한다.

용도: 광학 스케일 변경 및 threshold model 민감도 교차 검산, dose/focus sweep reference generator 후보. 단, 자체 코드를 실행해 실제 numerical agreement를 확인한 것은 아니며 도구의 공개 상태 자체는 정량적 물리 정확도 근거가 아니다.

### 3.5 T5 — pyoptics, 직접 FEM 및 CD 생성 가능 후보

Alexander Eberspächer, 공개 연구·교육 소프트웨어 pyoptics(문서 버전 0.1). https://github.com/aeberspaecher/pyoptics ; https://aeberspaecher.github.io/pyoptics/index.html ; API https://aeberspaecher.github.io/pyoptics/api/generated/pyoptics.litho.metrics.html ; 예제 https://aeberspaecher.github.io/pyoptics/notebooks/32_lithography_toolbox.html .

문서에서 threshold_cd, dose_to_size, fem_cd, process_window, el_dof, Gaussian blur 등을 제공하고, MaskLayout/Illumination/Projector/wafer stack을 별개 구성요소로 처리한다. 예제의 ArF 193 nm/NA 1.35 및 KrF 248 nm 설정은 계산용 사례로 명시되어 있고, 재료 광학상수는 설명용 근사라 실제 제품의 실측값으로 대체하라고 설명한다. 코드 README에는 3-clause BSD형 조건(저작권 표기 2014–2017)이 있다. https://github.com/aeberspaecher/pyoptics . 신규 문서 버전과 저장소 snapshot의 일치, 실제 repo MB/개별 CD 실측 검증 수는 not found. 문서상 PyPI 배포 전이고 API 변경 가능. 이번에는 검색 인덱스의 API 문서 내용을 확인했으나 상세 페이지 직접 재접근에 cache miss가 있었다. 따라서 특정 commit에서 fem_cd 구현/라이선스가 존재하는지 실제 clone 후 확인해야 한다.

우선 채택 판단: 의존성이 작고, 1차원 line/space에서 실제 광학 입력값과 normalized dose로 조밀한 synthetic FEM을 만들 수 있는 후보. 독립적으로 교정된 resist parameter가 없으면 S 등급만 부여한다.

### 3.6 T6 — euvsimulator: 출처·실패값 기록 방식의 참고(보조, DUV 전용 아님)

Florian Scheide (2026), 소프트웨어 euvsimulator, 공개 README가 기재한 v2.2.1, Apache-2.0. https://github.com/Flowbudget/euvsimulator ; https://github.com/Flowbudget/euvsimulator/blob/main/README.md . README는 EUV 광학/노광/PEB/현상 및 process-window CSV/JSON export, 문헌 digitized anchor와 자체 calibration 기능을 설명한다. 예를 들어 NXE1716 dose-to-size에서 계산 19.7 대 실측 11.0 mJ/cm²를 구별하고 1.79배 dose 교정을 별도 표시한다. 이 값은 개발자 자체 보고이며 원 실험 데이터 및 독립 재현을 확인한 수치가 아니다. README에는 threshold의 mask 의존성 문제와 공정 예측 제한도 명시되어 있다.

코드 라이선스와 제3자 자료 권리는 구별한다. 자료의 저작권과 개별 anchor 원본, 버전별 다운로드 크기, 실제 실행 결과, 독립 실측 benchmark: not found. 이번에는 README 검색 결과를 확인했고 repo 직접 열람 재시도는 cache miss였다. 현 시점에는 DUV CD solver 채택 근거가 아니라 모델카드/교정과 실패 결과를 함께 보존하는 설계 참고로 제한한다.

## 4. 공개 자산을 같은 모델 검증에 쓰기 위한 수식 (b)

### 4.1 해상도와 초점심도는 CD 관측식이 아니다

Rayleigh scale:
$$
 R=k_1\lambda/NA,\qquad DOF=k_2\lambda/NA^2 .
$$
R, λ, DOF는 nm(본 연구 DOF는 전체 폭), k1, k2, NA는 무차원. 근축·광학 스케일 비교이며 고NA 실제 DOF 및 특정 pitch의 CD에 대한 보편식으로 사용하지 않는다. 해상도 정의/DOF 기준 명기. 참조 https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion ; https://www.lithoguru.com/scientist/litho_tutor/Tutor44%20%28Feb%2004%29.pdf .

예: 2018 Smith의 150 nm mask feature와 NA=0.75, λ=193 nm를 대입한 형식적 k1=150×0.75/193≈0.583, half-pitch 기준이라면 200×0.75/193≈0.777. 이는 설계 치수를 스케일링한 산술값이지 실측 분해능 계수나 CD 교정치가 아니다. 소스 https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf . DOF 실제 규격에 대응하는 k2, 독립 광학 오차 성적서: not found.

### 4.2 기존 축약식의 재현용 최소 계약

기존 일반 보고서의 후보를 그대로 기준으로 둔다:
$$
 d=1-E_0/E,\quad f=(F-F_0)/F_s,\qquad
 \hat C=a_{00}+a_{10}d+a_{20}d^2+a_{01}f+a_{02}f^2+a_{12}df^2 .
$$
E,E0: mJ/cm² 또는 같은 상대 dose 단위, F,F0,Fs: nm(또는 동일 초점 단위, Fs>0), d,f 무차원, a 모두 nm. 근거가 된 역dose 모델: Chris A. Mack, Jeffrey D. Byers (2003), Proc. SPIE 5038, 396–405. https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf .

계수는 recipe/pitch/tone/observable별 fit. 대조군으로 (1) 고정 focus에서 선형 dose, (2) 일반 이차 다항식, (3) 완전 셀에서 bilinear interpolation, (4) 독립 optical threshold reference의 CD를 두고 같은 holdout에서 비교한다. 본 연구의 모델 비교 제안이다. 역dose 모델이 항상 이긴다는 실측 증거: not found.

독립 측정된 a의 일반 범위: not found. 대체 근거: 1986 LPM의 유효 gamma=1.6, D_eff=1.5 µm(적합치), 2018 gap 유한차분 −8.83 nm/원문 dose 단위(본 연구 산출), OpenILT의 dose factor와 threshold(설정치), LithoSim의 합성 범위(설계치). 이 네 종류를 동일 계수 표의 평균으로 합치지 않는다. 적용 제한은 실험 자료에서 확인된 단위, 동일 recipe 및 지원 영역까지다.

### 4.3 측정된 공정창과 이미지 대리 지표

관측 CD 규격 [L,U] nm와 인쇄 성공 flag가 주어지면
$$
 \mathcal W=\{(E,F)\in\mathcal D:\;L\le C(E,F)\le U,\; {\rm print\_ok}=1\}.
$$
D는 실제 관측/모델 검증 지원 영역. 연결된 통과 사각형에서 DOF=F_H−F_L(nm), EL=100(E_H−E_L)/[(E_H+E_L)/2](%, 전체 폭). 다른 EL에서 DOF를 비교하지 않는다. 창이 격자 경계에 닿으면 truncated flag를 저장하고 외삽으로 닫힌 경계를 그리지 않는다. 참고(실제 실험 운영): https://wiki.nanofab.ucsb.edu/wiki/Lithography_Calibration_-_Analyzing_a_Focus-Exposure_Matrix ; 광학 공정창 지표 https://www.lithoguru.com/scientist/litho_papers/1995_45_Focus%20Effects%20in%20Submicron%20Optical%20Lithography_Part%204.pdf .

이미지 비교 지표(본 연구에서 분모를 명시한 버전):
$$
 {\rm IoU}=\frac{|B_{\rm pred}\cap B_{\rm ref}|}{|B_{\rm pred}\cup B_{\rm ref}|},\qquad
 {\rm L2}_{\rm sum}=\sum_{i\in\Omega}(B_{\rm pred,i}-B_{\rm ref,i})^2 .
$$
Omega는 동일 유효 crop의 pixel 집합. MSE=L2_sum/|Omega|. 이진 영상에서 L2_sum은 불일치 pixel 수, MSE와 IoU는 무차원이다. union이 0이면 별도 empty 사례로 분리한다. PV band는 binary max/min mask 차이 영역으로 정의:
$$
 A_{\rm PV}=s_xs_y\sum_{i\in\Omega}|B_{{\rm max},i}-B_{{\rm min},i}|.
$$
s_x,s_y: nm/pixel, A_PV: nm². 도구에 따라 soft image MSE 또는 pixel 수를 보고하므로 정의/threshold를 고정한다. EPE는 표본 target edge와 printed edge의 거리(nm) 또는 기준 초과 edge count로 보고될 수 있으므로 두 metric을 이름부터 분리한다. OpenILT 및 LithoBench 코드 기준 https://github.com/OpenOPC/OpenILT ; https://github.com/shelljane/lithobench .

CD 추출: 고정된 패턴 중앙의 단면 및 에지 crossing 정책에 대해 C=s_x (i_R−i_L), 여러 단면이면 평균/표준편차를 각각 보고. soft intensity의 threshold crossing을 subpixel 보간할 경우 reference와 동일 알고리즘 적용. 실제 feature가 끊기거나 bridge가 생기면 잘못된 C=0 또는 p를 입력하지 말고 실패 유형을 남긴다. pyoptics threshold metric 참고 https://aeberspaecher.github.io/pyoptics/api/generated/pyoptics.litho.metrics.html . 픽셀 정확도/IoU가 높아도 작은 line의 CD 절대오차가 작다는 보증이 없다(지표의 정의상 전체 배경 픽셀 비율의 영향). CD holdout은 nm로 직접 채점한다.

## 5. 사전등록 holdout 실험 설계 (e)

두 종류를 분리한다. C1은 공개 합성 기준에 대한 계산 재현/근사 정확도, C2는 외부 실물 계측에 대한 물리 정확도. 실제 실행/점수는 이 보고서에서 산출하지 않았다.

### 5.1 C1 — LithoSim subset의 dose 행을 감춘 재현 시험

획득/재현 조건: HF 공식 카드 https://huggingface.co/datasets/grandiflorum/LithoSim ; 공식 split https://dw-hongquan.github.io/LithoSim/data-info.html . 현재 preview에서 metal/train_val/10810 등 고정 source/mask 조합에 dose −0.10…0.10을 0.02 간격으로, defocus −40/0/+40으로 기록한 행을 확인했다. 이 특정 subset의 split은 예시 경로이며 공개 test split의 첫 유효 mask/source로 별도 재현하는 것이 권고안이다.

사전 계획:
1. 저자가 제공한 test split의 정렬된 식별자 중 첫 10개의 적격 metal mask/source를 선정(제안 수량). 각 그룹에서 정해진 line ROI가 존재하고 11×3 조합이 완전한지를 CD 값이 아니라 manifest/target geometry로 확인. 부적격 기준과 다음 ID 선택 규칙을 사전등록.
2. 한 그룹 내부에서 alpha=−0.04, +0.04의 전 행(3 focus씩)을 감춘다. 33점이 완전한 경우 27 fit, 6 holdout/그룹, 전체 60 holdout 예상(본 설계의 산술). 교정 그룹과 모델 구조는 따로 고정; 공식 OOD test를 교정에 섞지 않는다. 본 실험은 동일 pattern의 내부 보간 테스트이며 공식 모델 일반화 test 성능과 구별한다.
3. 입력 history는 각 노광 전 E_acc=0, 해당 F 고정, 상대 노광량 D=1+alpha를 시간 1 s 동안 q_norm=D s⁻¹로 적산한다. 이는 합성 알고리즘 검산용이지 실제 노광기 history가 아니다. 0.1 s씩 10분할 및 0.5 s 저장복원 결과와 1 s 일괄 결과를 일치시킨다. Fs 등은 holdout 공개 전 고정.
4. 예측 관측량: 동일 line ROI의 resist image에서 계산된 중앙 CD(nm). scale metadata가 없다면 pixel 오차만 보고 nm 승인 불가. Print failure flag를 별도 예측. fit label은 실제 이미지가 아닌 reference solver의 계산 RI.
5. 합성 단계 허용치 제안: RMSE ≤2 reference pixels, maximum absolute error ≤4 pixels, false-pass=0(사전에 선언한 규격 내 통과 여부에 대해). 2/4 pixel은 임시 계산 검산 예산이지 제품 tolerance가 아니다. 실제 pixel scale 확인 후 nm 환산. reference grid보다 미세한 정확도를 근거 없이 요구하거나 합격을 실물 검증으로 승격하지 않는다.
6. 배포 데이터 권리 충돌이 해결되기 전에는 public preview/문서만 연구용으로 이용하고 실제 다운로드·학습·상업 통합은 보류. 데이터 선택과 score 산출은 아직 하지 않았다.

### 5.2 C2 — 새 ArF 실물 자료의 독립 검증 후보

Smith et al. 2018 ESI Fig. S3 https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf . 동일 recipe/pillar geometry에 한해서만 검증. 이미 보고서에 공개된 (16,+100),(22,+100),(30,0) 예시값은 완전히 눈가림된 값이 아니므로 blind holdout에서 제외한다. 이 셋은 추출 검산점으로만 활용한다.

- 가능한 경우 원 저자에게 Figure S3(d,e)의 48개 계획 조합에 대한 원시 CD, 반복 계측, dose 분모 및 설정/전달값, 실제 F와 uncertainty를 요청한다. 완전 원시표 확보 not found.
- 행 단위 홀드아웃: 원본 label을 열기 전에 E=20,26(원문 dose 단위)의 전체 focus 6점, 최대 12점 holdout으로 지정. 훈련은 나머지 행. 다른 wafer가 확보되면 완전 별도 wafer를 더 강한 C3 검증으로 추가한다. 동일 wafer의 dose 행 분리는 내삽 검증이지 장비/lot 전이 검증이 아니다.
- 입력 이력: wafer 200 mm, 동일 stack/NA/pattern/tone/현상액, F=−200,−100,0,+100,+200,+300 nm 고정. 실제 광량 q(t)·PEB 시간·온도·dose 분모는 not found. 원문 단위가 검증될 때까지 dose는 상대 비교용 레이블. 정적 endpoint 모델만 시험하며, 실제 history가 확보된 이후 시간 이력 검증 별도 수행.
- 예측: ADI gap G(nm)와 print 상태; D0는 별도 output. line CD에 일반화하지 않는다. 1986 G1의 선폭 실험이나 기존 Robertson KrF의 별도 holdout과는 따로 결과 표 작성.
- 허용치: 실제 제품 목표 G_target 및 허용범위 [L,U]를 공정 담당자가 정하고 모델 오차에 배정할 비율 alpha_m을 데이터 공개 전 합의. 예시 G_target=150 nm, ±10 nm 규격을 **가정**하면 B=10 nm, alpha_m=0.5일 때 T_model=5 nm(예시 계산). 실측 규격 및 독립 metrology uncertainty not found이므로 5 nm는 산업 권고치가 아니다.

허용치 판정 수식(사전등록 예):
$$
 e_i=\hat C_i-C_i^{\rm meas},\quad {\rm Bias}=\frac1N\sum e_i,\quad
 {\rm MAE}=\frac1N\sum |e_i|,\quad {\rm RMSE}=\sqrt{\frac1N\sum e_i^2}.
$$
$$
 u_{{\rm cmp},i}^2=u_{{\rm meas},i}^2+u_{{\rm input},i}^2+u_{{\rm fit},i}^2+u_{{\rm digit},i}^2 .
$$
C는 해당 output(G 또는 line CD), 오차·u는 nm, N은 사전 정의한 유효 CD 쌍 수. 입력/계측/fit/추출이 독립일 때만 위 분산 합을 적용하고 상관항을 필요시 추가한다. 같은 공정 산포의 이중 계상 주의. 제안 판정 RMSE≤T_model, 각 |e_i|+k u_cmp,i≤T_model, k=2(coverage를 입증하지 않으면 정확한 95%라는 주장 금지), false-pass=0, planned vs valid vs no-print vs missing 별도 보고. JCGM 106:2012 의사결정 규칙 참조 https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf . 계측 불확도를 알 수 없으면 판정은 INSUFFICIENT_EVIDENCE. Figure digitization의 축 해상도와 독립 추출자 차이는 u_digit 산정용이지 SEM 자체 불확도와 동일하지 않다.

### 5.3 C3 — G1을 이용한 독립적인 구형 line CD 시험

Mack et al. (1986) Fig. 12의 raw measurement symbol을 사용하고 Fig. 13의 fitted curve는 label에서 제외한다. nominal energy가 없는 상태에서는 E/E_nom과 nm 환산 CD만 사용. +2 µm focus 곡선 전체를 숨기고 0,+3 µm 곡선으로 보간 시험을 설계하되, 부호별 원자료 구분이 불가능하면 대칭 모델만 평가. 절대 dose 설정·실측 파형을 재현할 수 없으므로 이력 기반 공정 검증은 불가. ±20 nm 반복성, ±2.5% 정확도, ±250 nm focus 정확도의 통계 정의를 저자/계측 문서로 확인하고, 그 전에는 보수적 한계 보고만 가능하다. 보고서에서 실제 디지털화·적합은 하지 않았다. https://www.lithoguru.com/scientist/litho_papers/1986_5_Lumped%20Parameter%20Model%20of%20Photolithographic%20Process.pdf .

## 6. 연구 라이브러리 입고와 재현성 규칙

다음은 우리 시뮬레이터를 위한 설계 결정이다. 파일 전체 다운로드, solver 설치 및 numerical run, 원본 그림 좌표 추출 및 SHA256 생성은 이번 조사에서 수행하지 않았다. 링크와 공개 메타데이터 확인 상태를 입고 준비로만 간주한다.

| 입고 단계 | 실행/검증 기준 | 실패 처리 |
|---|---|---|
| R0 권리 | 논문/코드/데이터/모델/제3자 mask별 라이선스·출처 기록 | 명시 없음/충돌 시 LINK_ONLY 또는 RIGHTS_PENDING |
| R1 수집 | URL, 릴리스/commit 또는 dataset revision, 다운로드 시간, bytes, SHA256 | 재다운로드/손상/단위 누락 표시 |
| R2 파싱 | 실제 dose/정규화 dose, focus 부호, 레시피, CD stage, pitch, 이미지 스케일·유효 crop | UNKNOWN_UNIT, MISSING_META, INVALID_CELL |
| R3 수치 검산 | synthetic reference, 해석식 단위 및 시간분할/저장복원 비교 | NUMERICAL_FAIL |
| R4 계산 근사 | 고정된 synthetic holdout에 대한 nm/pixel 오차·창 boundary | SIM_REFERENCE_PASSED만 부여 |
| R5 실물 검증 | 독립 wafer 또는 최소 독립 FEM row, 측정 불확도, frozen 판정 계약 | MEASUREMENT_PENDING/FAIL 또는 승인된 도메인만 VALIDATED |

출처/권리 정책 근거: LithoSim 코드/데이터 분리 표기 https://dw-hongquan.github.io/LithoSim/ ; HF 상이한 표기 https://huggingface.co/datasets/grandiflorum/LithoSim ; NIST 재사용 정책 https://www.nist.gov/copyrights-disclaimers ; 측정 적합성 https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf . 표의 상태 이름은 프로젝트 제안이다.

라이브러리에 재현 가능한 최소 자료 세트는 raw manifest, derived rows 및 변환 코드, fit/test split, coefficient covariance와 model version, frozen tolerance, 결과 원장이다. 논문 내 전체 숫자·이미지를 허가 없이 복제하지 않는다. synthetic과 measurement의 row count를 분리한다. 검증 전 계수를 기본 제품 레시피로 고정하지 않는다.

## 7. 이번 조사에서 확인하지 못한 것과 설계상 선택

- 동일 DUV recipe의 전체 raw focus–dose–ADI CD 표, actual dose/actual focus 독립 교정과 개별 CD 불확도, 독립 held-out wafer, 공정 전체 이력의 공개 결합 데이터: not found.
- S103 일반 조사 자료는 이미 확보된 근거로 존중하되 이번 보고서가 반복하지 않았다. 추가 실물 근거 G1(광대역 UV), G2(ArF 기둥 gap), G3(RIT 초록), G4(UCSB FEM), M5(NIST CD 변동)는 역할이 다르다.
- RSC Fig. S3, Mack 1986, LithoSim PDF의 웹 스크린샷을 요청했으나 타임아웃/cache miss 등으로 실패했다. 텍스트/캡션과 공개 metadata를 근거로 작성했으며 시각 판독에 의한 추가 개별 수치 생성은 하지 않았다. RIT 다운로드 403, 일부 도구 상세 페이지 cache miss도 그대로 표시했다.
- 대용량 데이터 136 GB와 외부 tar, 원 SEM 이미지, 오픈소스 실행 파일은 내려받아 재현하지 않았다. 따라서 본 보고서는 자료 입고 후보·검증 계획이지 시험 실행 보고서가 아니다.
- 라이선스 충돌, 저작권 표기가 있는 논문, 별도 데이터 권리가 불명확한 코드 번들은 링크 중심으로 보존하는 결정을 내렸다. 계약의 10개 그룹/숨긴 dose 행/2·4 pixel 합성 판정/5 nm 가상 실험 오차 예산은 본 조사자의 제안이며 원문이 입증한 규격이 아니다.
- 결론의 지위: compact 모델 후보는 기존 6항 국소 Bossung 응답면, LPM/optical threshold/FEM 보간은 독립 비교 구조. 공정 정확도 승인 보류, 데이터 기반 검증 구조의 구현은 진행 가능하다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 권고 | 우리 사례의 변경 | 근거 URL |
|---|---|---|
| D01 | 실제/논문그림/계산/교육용 표의 evidence_type을 분리, 실측만 물리 승인 | https://www.lithoguru.com/scientist/litho_papers/1986_5_Lumped%20Parameter%20Model%20of%20Photolithographic%20Process.pdf ; https://papers.nips.cc/paper_files/paper/2025/hash/e6f1c64aa72e867b6dc54e87d1d196c8-Abstract-Datasets_and_Benchmarks_Track.html |
| D02 | 구형 line CD 실험의 명시 반복성/정확도를 별도 기록하고 DUV 전용 금지 | https://www.lithoguru.com/scientist/litho_papers/1986_5_Lumped%20Parameter%20Model%20of%20Photolithographic%20Process.pdf |
| D03 | 새 ArF pillar/gap FEM을 2D feature 검증 후보로 등록, ADI/AEI와 line/gap 분리 | https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf ; https://doi.org/10.1039/c8lc01017j |
| D04 | coarse→fine, 공정창 양쪽 불량 경계와 격자 잘림을 검사 | https://wiki.nanofab.ucsb.edu/wiki/Lithography_Calibration_-_Analyzing_a_Focus-Exposure_Matrix ; https://wiki.nanofab.ucsb.edu/wiki/ASML_Stepper_3_Standard_Operating_Procedure |
| D05 | NIST 450행은 계층적 CD 변동 및 통계 검산에만 사용 | https://www.itl.nist.gov/div898/handbook/pmc/section6/pmc611.htm ; https://www.itl.nist.gov/div898/handbook/datasets/LITHOGRA.DAT |
| D06 | PEB 반응·확산 물성 근거와 endpoint CD 회귀를 별도 등록 | https://www.nist.gov/publications/characterization-photoacid-diffusion-length-and-reaction-kinetics-euv-photoresists-ir ; https://www.nist.gov/publications/exposure-dose-effects-reaction-diffusion-process-model-extreme-ultraviolet-photoresists |
| D07 | LithoSim의 작은 고정 mask/source sweep으로 역dose 응답면의 계산 오차 검증, OOD 별도 | https://www.cse.cuhk.edu.hk/~byu/papers/C300-NeurIPS2025-LithoSim.pdf ; https://huggingface.co/datasets/grandiflorum/LithoSim ; https://dw-hongquan.github.io/LithoSim/data-info.html |
| D08 | LithoSim data-license 충돌 해소 전 상업적 통합/재배포 보류 | https://dw-hongquan.github.io/LithoSim/ ; https://huggingface.co/datasets/grandiflorum/LithoSim |
| D09 | OpenILT/ICCAD 2013을 계산 corner 및 영상 평가 검산에 사용, LithoBench의 고정 광학 조건을 명기 | https://research.ibm.com/publications/iccad-2013-cad-contest-in-mask-optimization-and-benchmark-suite ; https://github.com/OpenOPC/OpenILT ; https://github.com/OpenOPC/OpenILT/blob/main/config/lithosimple.txt ; https://github.com/shelljane/lithobench |
| D10 | pyoptics/TorchLitho를 독립 계산 generator 후보로 검토하되 버전·라이선스·resist 한계 확인 | https://github.com/aeberspaecher/pyoptics ; https://aeberspaecher.github.io/pyoptics/api/generated/pyoptics.litho.metrics.html ; https://github.com/TorchOPC/TorchLitho |
| D11 | 모델카드에 초기 예측 실패와 보정 후 결과를 모두 보존 | https://github.com/Flowbudget/euvsimulator/blob/main/README.md |
| D12 | CD 오차 허용치와 uncertainty, holdout·failure 분모를 결과 열람 전 동결하고 실측 정확도 승인 보류 | https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf ; https://www.rsc.org/suppdata/c8/lc/c8lc01017j/c8lc01017j1.pdf ; https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf |
