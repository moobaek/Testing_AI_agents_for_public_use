---
id: P05-webgpt-data
question_id: P05
domain: common-engine
source: webgpt-data
title: 불확실성을 넣은 조정값 제안 — 예상 범위와 검증 수준을 어떻게 보여 주나
origin: 공통 엔진 급기 수분 시나리오(v1212) — 재료 · 경계조건 · 측정 오차의 불확실성을 조정값 제안에 반영
---
# P05 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# TAKT 공통 물리 엔진: 불확실성 전파·강건 설정값·예측 신뢰도의 재현 가능한 검증 자산 조사

조사일: 2026-11-29. 관점: 공개 데이터, 실행 가능한 벤치마크, 오픈소스, 재현 패키지 및 챌린지. 기존 P05 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P05/webgpt.md)를 GitHub에서 읽고, 그 보고서에서 다룬 UQ 이론·표준 설명을 반복하기보다 실제 검증에 투입할 수 있는 새로운 자산을 우선 조사하였다. 일부 표준은 신뢰도 기록 양식의 연결을 위해 다시 인용한다. Deep Research 미사용.

## 0. 결론: 벤치마크 합격과 공정 검증 합격은 서로 다른 증거이다

가장 직접적인 외부 실험 후보는 KU Leuven의 HAM hot-box/cold-box 데이터(4개 벽 조립체, 동일 배치 재료의 물성 측정, 표면 전달계수, 온도·상대습도·열유속·수분 질량)와 Tampere의 56개 목구조 벽 데이터이다. 공장 건조기의 온도·잔류수분 제어와 동일한 장치는 아니지만, 열·수분 결합 모델의 입력-응답 분리 검증에 유용하다. 식품 건조 반복 실험 데이터도 공정 독립적 건조 모델의 검증 후보이다. 이들은 서로 다른 재료이므로 물성의 직접 전용은 금지한다. 근거: https://zenodo.org/records/10998834 ; https://doi.org/10.1007/s12273-024-1176-8 ; https://zenodo.org/records/17778563 ; https://data.mendeley.com/datasets/zkvb73tn79/1 .

설정값 최적화 전반을 검증하기 가장 유사한 공개 과제는 NASA/DNV 2025 챌린지이다. 제한된 합성 실험으로 불확실성을 구체화하고, 혼합 불확실성을 전파하고, 제어변수를 선택하도록 구성했다. 다만 온라인 참조 시스템 이용권은 2025-04-01에 종료된다고 문서화되어 있다. 공개 예시와 로컬 모델은 유용하지만 완전 재실행 가능 또는 현실 물리 검증이라고 주장할 수 없다. https://dnv-opensource.github.io/UQ-Challenge-2025/ ; https://dnv-opensource.github.io/UQ-Challenge-2025/USING_STC.html .

권장 조합은 Reference-FMUs + UQTestFuns + OpenTURNS + pba + PyROS의 독립 테스트와, 실제 열·수분 실험의 동결 검증을 함께 운영하는 것이다. SEPIA는 모델 불일치 모델링의 비교 시험, BOPTEST는 제어 및 경계조건 시계열의 통합 시험, NASA/DNV와 Sandia 챌린지는 의사결정의 검증 시험으로 각각 쓰면 된다. https://github.com/modelica/Reference-FMUs ; https://github.com/damar-wicaksono/uqtestfuns ; https://github.com/openturns/openturns ; https://pypi.org/project/pba/ ; https://pyomo.readthedocs.io/en/6.7.2/contributed_packages/pyros.html ; https://github.com/lanl/SEPIA ; https://github.com/ibpsa/project1-boptest ; https://doi.org/10.1115/1.4032498 .

**증거 분류(본 보고서 제안):** V=해석해·수치검증, S=합성 실험·가상 장치, R=실제 계측, M=방법 도구, H=사람의 판독 행동 데이터, G=신뢰도 심사 지침·예시. 이는 신뢰도 등급이 아니라 자료 유형이다. 예를 들어 S의 표본을 백만 개 늘려도 R이 되지 않는다. 공통 엔진의 내부 65/100과 공개 비교 1,202점, 37점, 독립 실험 정확도 채택 0은 제공받은 프로젝트 현황이지 이번 조사의 재측정 결과가 아니다.

조사의 범위: 원저자·기관 자료, 저장소 README/릴리스·데이터 등록 페이지, 실행 매뉴얼 위주. 다운로드 경로는 확인하였으나 원본 압축파일 전수 다운로드, 실행, 라이선스 법률 검토, 해시 재계산, 엔진 적용 실험은 수행하지 않았다. 공개 페이지에 확인되지 않는 파일 크기·계수·수치적 허용오차·라이선스·결함은 **not found**로 표시한다. 공개 열람 가능하다는 사실과 재배포·상업적 이용 허가는 별개이다. 아래의 '한계'는 원자료가 밝힌 사항과 본 보고서의 적용범위 판단을 구분한다.

## 1. 실제 계측 자산: 열·수분·유체 모델의 독립 실험 검증

### R01. KU Leuven HAM hot-box/cold-box — 가장 먼저 받을 데이터

- 저자·연도·발표처: Xinyuan Dang, Hans Janssen, Staf Roels (2024), Building Simulation 17(11), 1893–1907, “A comprehensive benchmark dataset for the validation of building component heat, air, and moisture (HAM) models.” https://doi.org/10.1007/s12273-024-1176-8 .
- 다운로드: Zenodo v1, https://zenodo.org/records/10998834 (DOI https://doi.org/10.5281/zenodo.10998834). 자료 등록정보에는 2개 XLSX, 합계 2.4 MB: 재료 물성 172.7 kB, 경계조건·표면 전달계수·열습 응답 2.3 MB로 표시된다. 직접 열기 재시도에서 429 응답을 받았으므로 페이지 색인과 논문 메타데이터에 기초한 확인이며 파일 내부의 각 행은 아직 조사하지 않았다.
- 라이선스: 데이터 등록은 Open 상태이나 정확한 이용허락 식별자 **not found**. 배포·번들링 전 원기록 rights 및 XLSX의 이용조건 확인.
- 실험 범위: 칼슘실리케이트 보드, 미네랄울, 목섬유 보드, 방습막의 순서를 달리한 4개 벽 조립체. 같은 배치의 재료 물성, 장치 표면 전달계수, 준정상 경계조건하 온도·RH·열유속·수분 질량을 얻었다. 논문 및 데이터: https://www.sciopen.com/article/10.1007/s12273-024-1176-8 ; https://zenodo.org/records/10998834 .
- 할 수 있는 검증: 재료 특성을 입력으로 고정한 상태에서 경계 응답과 내부 응답 비교, 열·수분 교환의 분리/결합, 독립 전달계수의 불확실성 전파, 조립 순서 변경 시 적용성 비교. 기존 석고 37점의 평형 흡착 비교와 달리 결합 응답을 대상으로 삼을 수 있다.
- 할 수 없는 검증: 고온 공업용 건조로, 진공, 표면반응, 3차원 배관, 특정 반도체 공정의 계수·정확도. 해당 장치의 수치 범위를 넘는 전용은 별도 검증 필요. 온도·RH의 전 범위, 각 물성 수치 및 표준불확실성, 계측기 교정 이력, 행 수는 현 조사에서 **not found**. 데이터의 알려진 오류 정정 내역은 **not found**.
- 우선 작업(제안): 조립체별 열경계/습경계/물성 테이블을 먼저 ingest하고, 조립체 하나 또는 독립 실험 조건을 통째로 숨긴 뒤 예측 동결. 온도·수분 질량을 맞추려고 두 결과 데이터를 모두 재보정했다면 그 조건을 validation이 아닌 calibration으로 등록한다.

### R02. Tampere 56개 열습 벽 데이터 — 외삽 거리와 조건 분할에 적합

- Antti Mikkonen, Juha Vinha (2025), Zenodo v1.0.0, “Dataset of hygrothermal measurements of 56 timber-framed wall structures and material properties.” https://doi.org/10.5281/zenodo.17778563 .
- 획득: https://zenodo.org/records/17778563 에서 wallStructures.zip(33.8 MB), materialProperties.zip(2.4 MB), src.zip(3.5 kB), README 및 미리보기 파일. 페이지 표기 전체 39.0 MB, 56종 벽, 가을·겨울·봄 조건. JSON 위주이며 XLSX와 TXT도 제공; Python 접근 예제가 포함된다. 페이지에 미리보기 자료가 중복 포함됨을 저자가 명시한다. 39.0 MB를 고유 데이터의 크기 또는 실험 반복 수로 오해하지 말 것.
- 라이선스: Open 접근 확인, 명시적인 라이선스 이름은 열람된 페이지에 노출되지 않아 **not found**. API 재조회도 실패. 실제 재사용 전에 원기록 권리 확인 필요.
- 검증 범위: 재료의 RH 의존 물성, 기하, 초기/경계 온도·RH 및 관측값의 매핑, 구조·계절 단위 holdout. 동일 구조의 시계열을 무작위 행 분할하면 독립 시험의 근거가 약해지므로, 구조/실험별 분할을 권한다.
- 한계: 건물 벽과 공장 건조품은 다른 대상이다. 56개 구조를 56개의 독립 계측 오차 표본이라고 단정할 수 없다. 실제 독립 배치 수, 재료 물성의 측정 불확실성 범위, 센서 교정과 결측 수, 알려진 결함: **not found**. 모든 필드는 README와 실제 파일을 읽은 후 확정. 출처: 위 Zenodo 기록.

### R03. 비트·생강 강제대류 건조 — 질량 시계열과 반복 실험

- Suian Granella (2025), Mendeley Data v1, “Drying kinetics (MR) data and AI model scripts for ethanol-pretreated beetroot and ginger.” https://doi.org/10.17632/zkvb73tn79.1 .
- 획득·권리: https://data.mendeley.com/datasets/zkvb73tn79/1 → Download All, CC BY 4.0. 전체 바이트/행 수: **not found**. 데이터 등록정보는 조건당 n=3의 raw mass–time, 수분비(MR), Page 모델 계수, Fick 및 anomalous 유효확산계수, train/test 분할, Python notebooks 및 학습 모델을 명시한다.
- 확인된 운전조건: 비트 정육면체 10 mm, 생강 슬라이스 2 mm, 공기 60/70/80 °C, 에탄올 전처리 유/무(50% v/v, 15 min). 물성 범위로 확대하지 말 것. 출처: 위 데이터 등록.
- 시험 방법(제안): 같은 재료·같은 조건의 세 반복을 묶어 관측 변동을 추정하고, 특정 온도 조건을 통째로 holdout. Fick 기반 compact model과 Page surrogate는 각각 같은 독립 조건에 대한 예측오차·interval coverage를 기록한다. 저자 제공 train/test 분할이 곡선 단위인지 확인되기 전 그대로 채택하지 않는다.
- 모델식: 건량 기준 수분함량 X=(m-m_d)/m_d [kg water/kg dry solid], MR=(X-X_e)/(X_0-X_e) [1]. X_e는 평형 수분함량, m과 m_d는 각각 총 질량과 건조 고형물 질량 [kg]. Page 형태 MR=exp(-k t^n), t[s] 사용 시 k[s^(-n)], n[1]. 유효확산계수 D_eff[m²/s]를 쓰는 Fick 모델은 형상/경계조건과 함께 정의. 데이터가 Page 파라미터 및 확산계수를 제공한다는 근거는 위 등록이며, 이 단위식은 본 보고서의 차원 정의이다.
- 실제 k,n,D_eff의 수치와 불확실성·풍속·공급 습도·내부 온도·계측기 분해능·파일 결함은 **not found**. 공개된 계수의 존재는 독립 측정이라는 뜻이 아니므로 건조곡선으로 역산한 D_eff를 같은 곡선의 독립 검증 입력으로 사용하면 안 된다. 물리 검증 후보는 질량 시계열이며 히터 전력→내부 제품 온도→수분의 전 과정 검증은 아직 불가.

### R04. 느타리버섯 트레이 건조 + 흡착 자료 — 조건 탐색과 수분비의 보조 검증

- Talbachew Tadesse, Tsegaye Sissay Tedla, Yonas Desta Bizuayehu, Shimeles Nigussie Abate, Lemlem Tadesse Teklehaymanot (2024), Mendeley Data v1, https://doi.org/10.17632/y8yrky75b2.1 ; 관련 Heliyon 논문 https://doi.org/10.1016/j.heliyon.2024.e24623 .
- 획득: https://data.mendeley.com/datasets/y8yrky75b2/1 , CC BY 4.0. 색인에 6개 파일 16.9, 26.5, 17, 17.8, 15, 23.4 KB가 표시되며, 수분흡착 원자료, 조건 최적화, 시간-수분 제거율 자료를 포함한다. 고유 행 수와 반복 수: **not found**. 자료 형식은 XLSX/DOCX이므로 단위·표 머리글 및 병합 셀 검증 후 수집.
- 자료는 온도·풍속·투입 질량을 Box–Behnken 설계로 바꾸는 실험 및 수분활성 측정을 설명하며, CCTD/SCADA 트레이 건조기 및 Aqua Lab 4TE를 사용했다고 기술한다. 출처: 데이터 등록 페이지.
- 검증: 운전조건 변경 시 종료 수분, 흡착 데이터와 건조 데이터의 구분, 최적화 알고리즘이 명목 최적점과 실험 기반 목표를 다르게 처리하는지. 한계: RSM 결과는 전체 물리시간해의 정답이 아니며, 자료 전체가 raw 시계열인지 여부 및 온도·풍속 수치·계측 불확실성·알려진 결함 **not found**. 모델 계수의 다른 재료 전용 불가.

### R05. FDA 노즐·펌프 round robin — CAD 연계 압력·유속·실험 오차의 검증 참고

- 미국 FDA (2024), RST24CV11.01. 공식 설명 및 다운로드 링크: https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/benchmark-dataset-validating-computational-fluid-dynamic-cfd-simulation-blood-flow-through ; 저장소 https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks .
- 실험 원 논문: Hariharan 등, 노즐 PIV https://doi.org/10.1115/1.4003440 ; 펌프 PIV https://doi.org/10.1007/s13239-018-00378-y . 노즐 논문의 정확한 서지 연도는 FDA 페이지 본문에서 표기가 혼재되어 있어 여기서는 DOI와 저자만 확정한다(연도·발표처 추가 확인: not found).
- 두 기하, 세 독립 실험실의 PIV, 압력·속도장, CAD/유체 물성/유량 조건. 파일 전체 크기, 조건별 표본 수, 정확한 Re/점도/밀도 범위는 **not found**. 라이선스: 저장소 README의 FDA 정부 저작물 public domain 및 수정/재배포 허용 고지, 파생 표시 요청. 단 외부 실험실의 개별 첨부 자료까지 동일 권리인지 확인.
- 활용: CAD 면역할·단면·유량/압력 계측 위치, 압력 손실 및 물성 반영에 대한 별도 벤치마크. 시스템 모델과 CFD의 출력 비교는 실험 계측 위치/평균화 방식을 일치시켜야 한다. 예를 들어 차압 Δp=p_up-p_down [Pa], 유량 Q [m³/s], 평균속도 U=Q/A [m/s], Reynolds 수 Re=ρUD_h/μ [1], 손실계수 K=Δp_loss/(ρU²/2) [1]. Δp_loss는 정압차에서 고도·속도수두 변화 등 해당 시험에 필요한 항을 분리한 비가역 손실이다. 정의는 본 보고서 비교 규약이며 노즐의 K를 일반 엘보 값으로 간주하지 않는다.
- FDA는 이 자료의 적용을 유사 기하의 압력·유속 조기 검증으로 제한한다. 기기별 V&V는 별도 필요하며, 따라서 공통 엔진의 임의 3D 밀착 엘보·유체 가변물성·열수분 연성 보증도 아니다. 알려진 원자료 오류: **not found**. 2026년 저장소는 hemolysis 데이터도 별도 추가하고 있으므로 대상 자료의 커밋과 폴더를 고정한다. 근거: 두 공식 링크.

### R06. NIST FDS 실험 데이터베이스 — 검증 원장 구조 참고

- NIST Fire Dynamics Simulator/Smokeview 공식 페이지 https://pages.nist.gov/fds/ ; Fire Research Division Experimental Database https://github.com/firemodels/exp ; 실행 코드 https://github.com/firemodels/fds .
- 코드 NIST public domain 고지, 실험 데이터는 다양한 출처의 비교 자료 모음으로 폴더별 라이선스 확인 필요(통합 데이터 라이선스 **not found**). 전체 크기/사례 수 **not found**. Verification, Validation, 소스와 매뉴얼이 구분되어 있고 원 실험보고서 모음 링크도 공식 페이지에 있다.
- 활용: 데이터셋별 계측 파일, 실험 보고서, 입력 스크립트, 실행 결과, 해석해 테스트를 서로 링크하는 저장소 구조의 참고. 유동/열 전달의 적절한 사례를 별도 검토할 수 있다. 화재 중심 LES 코드 자체를 공장 건조 공정의 진리 모델로 사용할 수 없다. FDS+Evac가 6.7.8 이후 지원 중단되었다는 공개 공지처럼 버전별 기능과 지원의 변화를 추적해야 한다. 출처: 공식 페이지. TAKT와 동일한 가열·건조 계수 및 통합 정확도: **not found**.

### V01. HAMSTAD — 실험이 아니라 수치해·해석해 비교

Hagentoft, Kalagasidis, Adl-Zarrabi, Roels, Carmeliet, Hens, Grunewald, Funk, Becker, Shamir, Adan, Brocken, Kumaran, Djebbar (2004), Journal of Thermal Envelope and Building Science 27(4), 327–352, https://doi.org/10.1177/1097196304042436 ; 기관 기록 https://research.tue.nl/en/publications/assessment-method-of-numerical-prediction-models-for-combined-hea/ .

5개 1D 열·공기·수분 문제로, 하나는 해석해가 있고 네 개는 여러 모델 간 합의해다. 소스: 논문/기관 페이지. 공개 일괄 machine-readable 파일·데이터 라이선스·압축 크기 **not found**. 논문 조건에서 입력과 참조해를 재구성하는 작업 필요. 합의해와의 일치는 코드 간 일관성의 증거이지 독립 실험 정확도가 아니다. 단일 공간축 문제이므로 임의 3D 기하나 공장 건조 중 복잡한 표면 반응 검증에는 부족하다. 알려진 구현별 오류 목록 **not found**. 우선 R01을 실행하기 전 1D heat/moisture discretization의 회귀시험으로 사용하는 것을 제안한다.

## 2. UQ 전파 및 stiff DAE를 재현할 실행 자산

### V02. Modelica Association Reference-FMUs + FMI Cross-Check

획득: https://github.com/modelica/Reference-FMUs , https://github.com/modelica/Reference-FMUs/releases ; BSD-2-Clause. CMake 빌드 또는 release 사용. README에 BouncingBall, Dahlquist, Feedthrough, Resource, Roberts, Stair, StateSpace, VanDerPol의 8개 모델이 열거되어 있으며 리포지토리에는 추가 실험 폴더도 있다. 파일 바이트와 모든 릴리스의 총 FMU 수는 **not found**. 소스와 FMI XML을 함께 확인 가능.

별도 자산인 https://github.com/modelica/fmi-cross-check 는 FMI 1.0/2.0의 ME/CS, 플랫폼·도구 버전별 .fmu, 입력 CSV, 참조 CSV, 참조 옵션 등을 관리한다. 라이선스는 개별 제출물/README 확인 필요; 저장소 전체 데이터 재배포 조건과 정확한 개수 **not found**. 규칙상 IP 또는 라이선스로 FMU를 공개 못 할 경우 .nofmu를 제출할 수 있고, importer 출력 CSV 필수 규정은 저장공간 문제로 삭제되었다. 따라서 passed 표시만으로 원시 오차를 재현하지 못하는 사례가 있을 수 있다. 출처: https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md .

**알려진 실제 결함:** Reference-FMUs 릴리스 v0.0.42 변경 내역에 Roberts 기준 출력 수정(#711)이 명시되어 있다. v0.0.41에 Roberts가 처음 추가되었다. 또한 상태 복원 관련 수정(#653)이 v0.0.39에 기록되어 있다. 출처: https://github.com/modelica/Reference-FMUs/releases . 참조해 자체가 변경될 수 있으므로 버전/파일 해시, reference generator, 테스트 허용오차를 각각 저장해야 한다. 단순히 최신 태그로 기준을 교체하면 과거 합격 의미가 바뀐다.

Dahlquist 시험의 대표 해석식(시험 규약): dy/dt=λy, y(t)=y_0 exp(λt), t[s], λ[s⁻¹], y 무차원 또는 시험에서 선언한 단위. 실제 FMU의 λ, 초기값, 시간 범위는 해당 고정 버전 소스 기준으로 설정하며 여기서는 수치 **not found**. Roberts의 공식 릴리스 문서는 DAE 시험임을 밝힌다. 일반적인 검증은 잔차 F(t,y,y')와 algebraic consistency를 포함해야 한다. 이 보고서는 해당 FMU의 정확한 계수와 FMI 확장 지원 여부를 실행 확인하지 않았으므로 임의 Roberts 상수를 복사하지 않는다.

권장 시험: ME/CS 차이를 기록하고, 강성·이벤트·초기화·타임스텝 변경·상태 되감기·동일 seed 재생을 각각 실행. Reference-FMUs를 사용하더라도 지원하지 않는 get/set/serialize state 호출을 성공으로 간주하지 않는다. FMI 3.0 구현 가이드는 단일 FMU 테스트 외에 다중 FMU, algebraic loop, 초기화 반복 등을 권장한다. https://modelica.github.io/fmi-guides/main/fmi-guide/ . 공정 물성의 실험적 정확성, CAD 자동 조립, 실물 열·수분 결합은 이 시험으로 검증할 수 없다.

### V03. UQTestFuns — 샘플링, 민감도, PCE의 수학적 회귀시험

Damar Wicaksono, Michael Hecht (2023), Journal of Open Source Software 8(90), 5671, https://doi.org/10.21105/joss.05671 . 코드 https://github.com/damar-wicaksono/uqtestfuns , MIT; 설치 pip install uqtestfuns, 또는 릴리스 DOI(예: v0.6.0 https://doi.org/10.5281/zenodo.14710452). 함수 목록 https://uqtestfuns.readthedocs.io/en/latest/test-functions/available.html . 정확한 전체 수와 패키지 크기는 버전별로 다르며 고정 릴리스에서 **not found**. 예: Ishigami 3입력, Borehole 8입력, GenzDiscontinuous 가변 차원, DampedOscillator 7입력. README가 진행 중인 개발로 API 변경 가능성을 명시한다. 개별 함수의 근사 참조값을 해석 정답과 혼동하지 말 것.

Ishigami는 좋은 첫 테스트다. 출처 https://uqtestfuns.readthedocs.io/en/latest/test-functions/ishigami.html .

$$Y=\sin X_1+a\sin^2 X_2+b X_3^4\sin X_1.$$

독립 X_i ~ U[-π,π], 각 입력/출력은 시험에서 무차원(삼각함수의 인자는 rad). a=7, b=0.1(기본), 대안 b=0.05. 해석 평균과 분산:

$$E[Y]=a/2,\quad V=\frac12+\frac{a^2}{8}+\frac{b\pi^4}{5}+\frac{b^2\pi^8}{18}.$$

$$S_3=0,\qquad S_{T3}=\frac{8b^2\pi^8}{225V}>0.$$

이는 상호작용 효과를 빼면 중요 변수를 놓친다는 테스트이다. X3는 주효과 0이지만 총효과 양수. 근거: 같은 문서 및 https://uqtestfuns.readthedocs.io/en/stable/getting-started/tutorial-sensitivity.html . 따라서 사용자 화면의 dominant uncertainty가 주효과만 기반이라면 테스트에서 실패시킨다.

이 함수에서 일반 MC, LHS, 회귀 PCE의 평균·분산·분위수·Sobol 지표와 계산 횟수를 비교하고, GenzDiscontinuous에서 저차 PCE의 임계값 위반확률 오차를 확인한다. 함수별 참조값의 표본오차를 저장한다. 단, Ishigami의 빠른 수렴을 stiff DAE wall-clock의 증거로 확대하지 않는다. 이 자산은 M/S/V 성격이며 실제 유체·열습 계수 검증은 불가.

### M01. OpenTURNS 및 M02. Sandia UQTk

| 자산 | 획득 및 라이선스 | 규모·입력과 검증 기능 | 한계/알려진 결함 |
|---|---|---|---|
| OpenTURNS | https://github.com/openturns/openturns ; LGPL-3.0-or-later, https://github.com/openturns/openturns/blob/master/LICENSE | C++/Python UQ, 확률 모델, LHS/MC/QMC, PCE, 민감도·실패확률 계산. https://openturns.github.io/openturns/latest/theory/reliability_sensitivity/reliability_sensitivity.html . 예제 수·바이트 not found | LGPL 및 제3자 구성요소 조건 별도 확인; 기존 FMU를 외부 평가기로 연결하는 실험 필요. 임의 불연속 DAE에 PCE 오차 보증 없음. 실제 엔진 속도 및 구체적 결함 not found |
| UQTk 3.1.x | https://www.sandia.gov/uqtoolkit/ ; https://github.com/sandialabs/UQTk ; BSD-3-Clause | C++/Python, intrusive/non-intrusive UQ, sparse surrogate, 민감도, Bayesian inference. 예제 수·바이트 not found | 기존 Modelica를 수정하지 않는 non-intrusive 경로를 우선 시험. 성능/강성 DAE 검증 자료 및 구체적 결함 not found |

OpenTURNS 서지: Michaël Baudin, Anne Dutfoy, Bertrand Iooss, Anne-Laure Popelin (2017), Handbook of Uncertainty Quantification, Springer, pp. 2001–2038, https://doi.org/10.1007/978-3-319-12385-1_64 . UQTk 기관 페이지는 핵심 개발진과 3.1.x 범위를 명시한다. 두 라이브러리 모두 물리모델이 아닌 UQ 실행 도구이다. TAKT의 설치/통합 전 실행 재현 결과는 not found.

**DAE용 실측 비용 시험 설계(제안)**

확률 입력 ξ(물성 θ, 경계 b(t), 측정에 따른 추정 오차), 제어 u(히터 W, 시간 s), DAE F(t,x,dx/dt,z;u,ξ)=0, 출력 Y=(T_end[K], m_res[kg], max T[K])라 둔다.

- MC/LHS: N개의 독립 또는 설계된 입력 평가, 전체 실행 비용 W_MC=Σ_i t_i [CPU-s], wall time 별도 [s]. 예측 분포는 \hat F(y)=N⁻¹ Σ_i 1(Y_i≤y). LHS 표본으로 얻은 결과를 IID binomial 시험처럼 취급하지 않고 최종 확인은 새 IID 표본으로 한다.
- PCE: Y≈Σ_{|α|≤p} c_α Ψ_α(ξ), basis 개수 K=binom(d+p,p). d=10, p=3일 때 286개라는 값은 조합식으로 계산한 예시이며 실측 실행 수가 아니다. 최소 모델 호출·회귀 조건수·holdout 오차·전환점 주변 최대 오차를 기록.
- 같은 FMU·고정 출력 정의·시드·장비에서 MC, LHS, PCE의 n_eval, wall/CPU time, peak memory, solver rejection, event count, failure count, 분위수 및 제약 경계 오류를 비교. PCE 학습 비용과 반복 평가 이득을 따로 표시. 정확도 기준과 표본예산은 사전 고정. stiff DAE 전반에 적용할 공개 speed-up 배수, 허용오차, 통합 benchmark 결과는 **not found**.
- OpenTURNS의 실제 threshold sensitivity 예제(정규 2입력 선형 모델 x0+2x1, threshold 3)는 MC/importance sampling의 코드 비교 출발점이다. https://openturns.github.io/openturns/latest/auto_reliability/reliability_analysis/plot_simulation_sensitivity_analysis.html . 이를 실제 건조 실패율로 읽으면 안 된다.

### M03. pba — 구간·probability box 연산 및 재현 패키지

Nicholas Gray, Scott Ferson, Marco De Angelis, Ander Gray, Francis Baumont de Oliveira (2022), Software Impacts 12, 100246, https://doi.org/10.1016/j.simpa.2022.100246 ; 기관 등록 https://livrepository.liverpool.ac.uk/3148507/ . PyPI https://pypi.org/project/pba/0.90.4rc3/ , MIT, pip install pba. 논문은 Code Ocean 재현 인증을 받은 코드·자료의 존재를 명시하지만 인증 패키지 직접 다운로드 경로·바이트 및 회귀시험 수 **not found**. 0.90.4rc3은 release candidate 식별자이며 운영버전으로 확정하지 않는다. 배포본별 API/의존성 변화, 알려진 수치 버그 **not found**.

작은 벤치마크를 엔진에 넣는다(본 보고서의 제안, 정의로부터 유도): x∈[1,2], y=x-x이면 참값 범위는 [0,0]이나 x의 동일성을 무시한 자연 구간 연산은 [-1,1]이다. 동일 물성의 반복 사용을 독립 변수로 바꾸면 과대 범위를 만들 수 있음을 점검. 또 \underline F_Y(t)≤F_Y(t)≤\overline F_Y(t)이면 실패 사건 Y>t의 확률범위는 [1-\overline F_Y(t),1-\underline F_Y(t)]이다. 정상 실행에서도 수치적으로 보장된 외부 enclosure인지, 단지 finite sample의 최소/최대인지 결과형을 명시한다. 입력 간 dependence가 미상일 때 독립 결합을 강요하지 않는다. pba의 연산 테스트를 통과해도 nonlinear hybrid DAE의 전체 상태에 대한 엄밀 bound를 얻은 것은 아니다. 유체·물성 계수 범위, stiff DAE verified integrator 및 성능 결과 **not found**. 근거: https://doi.org/10.1016/j.simpa.2022.100246 .

### M04. NIST Uncertainty Machine — 측정 불확실성과 표시의 비교 기준

Thomas Lafarge, Antonio Possolo (2015), NCSLI Measure Journal of Measurement Science 10(3), 20–27. 공식 서비스 https://uncertainty.nist.gov/ (열람 페이지 v1.6.4), Gauge/Resistance/Stefan/Thermal/Viscosity/Voltage/Allende 등 7개 명명 예제, 입력 분포·상관·seed·R expression을 지원하며 coverage interval과 uncertainty budget 출력. https://uncertainty.nist.gov/?example=Gauge 에서 V&V script 버전별 다운로드 안내를 확인했다. 스크립트 전체 바이트, 개별 라이선스 표기 **not found**; NIST 일반 소프트웨어 이용고지 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications 참조, 특정 배포 파일 고지 재확인 필요.

GUM 기반 명시적 측정 모델 계산을 비교하는 용도다. 예를 들어 동일 센서 오프셋이 두 계측 채널에 작용한다면 Cov 항을 뺀 결과와 넣은 결과를 비교한다. 입력이 온도 [K], 질량 [kg] 등일 때 출력 uncertainty budget 역시 출력 단위와 분산 단위를 구분하도록 시험한다. NIST 도구는 임의의 FMU·stiff DAE 솔버를 대체하지 않으며 공정 모델 discrepancy 또는 실험 coverage를 자동 보증하지 않는다. 입력 분포가 틀린 경우에 대한 실험 검증은 별도. 알려진 구체적 결함 및 사용자 공정에 대한 성능은 **not found**.

## 3. 강건/확률제약 최적화 및 추천 보류 벤치마크

### M05. Pyomo PyROS — 보류와 실패의 상태 기계

획득: pip install pyomo, https://github.com/Pyomo/pyomo ; BSD-3-Clause, https://github.com/Pyomo/pyomo/blob/main/LICENSE.md . 설명과 예제: https://pyomo.readthedocs.io/en/latest/explanation/solvers/pyros/getting_started.html ; API https://pyomo.readthedocs.io/en/stable/api/pyomo.contrib.pyros.pyros.PyROS.html . 별도 local/global NLP solver 설치 및 라이선스 필요. 구체적으로 IPOPT 등을 local solver, SCIP/COUENNE/BARON 등을 global solver 후보로 제시하는 매뉴얼이다. 버전/solver별 호환 여부·테스트 사례 수·바이트 **not found**. PyROS는 algebraic structured optimization을 위한 구현이며 불투명한 FMU를 넣는다고 글로벌 강건 인증이 자동 제공되지 않는다.

Pyomo 6.7.2 문서가 열거하는 종료 사유는 robust_optimal, robust_feasible, robust_infeasible, max_iter, time_out, subsolver_error이다. https://pyomo.readthedocs.io/en/6.7.2/contributed_packages/pyros.html . 이 분리를 TAKT의 상태 모델에 직접 참조하되 실제 solver 상태의 보장 조건을 별도 검토. 특히 max_iter/time_out/subsolver_error를 infeasible로 바꾸면 안 된다. 알려진 특정 PyROS 버그 **not found**; 외부 NLP solver 의존성은 알려진 실행 제약이다.

재현용 최소 수학 문제(제안): 설정값 u∈[0,1], θ∈[-a,a], Y=u+θ, 제약 L≤Y≤H. 모두 무차원 합성 시험. robust feasible set=[L+a,H-a]∩[0,1]. a=0.1,L=0.4,H=0.6일 때 u=0.5 하나; a=0.2에서는 infeasible. a와 L,H는 실측 계수가 아니라 단위 테스트 fixture. 유한 Monte Carlo 시나리오가 모두 통과해도 위 robust proof 없이 set 전체 보장으로 표시해서는 안 된다. 수치 허용오차로 경계의 아주 작은 위반을 처리할 정책은 사전 정의.

### V04. AdaptiveCC — 유한지지 확률제약 논문 재현

Marius Roland, Alexandre Forel, Thibaut Vidal (2025), SIAM Journal on Optimization 35(1), 476–505, https://doi.org/10.1137/24M1632772 . 재현 코드 https://github.com/alexforel/AdaptiveCC (MIT). Python 3.10, requirements, Gurobi 설치 및 별도 라이선스 필요. data 폴더의 다차원 knapsack instance와 generate-all-instances.sh로 확률제약 instance를 생성, pytest, main.py, run_all_experiments.sh, export_results.py가 제공된다. 전체 생성 instance 수/바이트 및 알려진 계산 결함 **not found**. 저장소의 MIT는 Gurobi 라이선스를 대신하지 않는다.

유한 시나리오 s, 확률 w_s, Σ_s w_s=1, 실패 indicator I_s=1(적어도 하나의 제약 위반)이면

$$\sum_s w_s I_s\le\varepsilon.$$

이것은 해당 finite-support distribution에 대한 제약이다. 가능한 모든 운전조건의 robust 보장이나 모집단에 대한 out-of-sample 보장이 아니다. knapsack 최적화의 결과를 hybrid DAE의 글로벌 최적해 성능으로 일반화 불가. 검증 목적은 scenario weights/공동 위반 판정·최적화 목적함수와 feasibility를 분리하는 solver logic. 최종 FMU 후보는 다른 seed/조건으로 확인한다. 출처: 위 논문·저장소.

보조 자료: A. Lodi, E. Malaguti, M. Monaci, G. Nannicini, P. Paronuzzi의 정수 recourse chance-constrained 문제 instance https://github.com/paoloparonuzzi/CCP-INT-problems-instances . 파일 포맷이 200개 수요 시나리오(27~226번째 줄)를 명시한다. 전체 instance 수, 라이선스, 논문 연도/venue, known defect **not found**. 제조 물리 문제가 아니므로 이번 단계에는 AdaptiveCC를 우선하며 이 자료는 비교 후보로만 보관.

### S01. NASA/DNV 2025 — 혼합 UQ + 실험예산 + 최적화의 통합 시험

기관·연도·발표처: NASA Langley Research Center와 DNV Group R&D, 2025 UQ Challenge, ESREL 2025 special session. 공식 안내 https://dnv-opensource.github.io/UQ-Challenge-2025/ (문제정의 링크, 로컬 모델, Python/MATLAB 실행 예시, 예제 출력 및 결과 제출 템플릿 제공).

| 공개 사양 | 수량 / 의미 |
|---|---|
| aleatory / epistemic / control 차원 | 2 / 3 / 3, 추가 random seed ω |
| 제한 실험 예산 | N=10개 제어 설정, 각 K=100 synthetic samples |
| 출력 | 6개 출력 시계열, 첫 3개와 나머지 3개를 서로 다른 시간구간 평가에 이용 |
| 예제 제어점 | [0.533,0.666,0.5] |
| limit-state 상수 | c1=2750, c2=2000, c3=1000; 물리 단위 not found, 임의로 K·kg·Pa로 표기하지 않음 |
| 제출 형식 | uncertainty model 생성 샘플 CSV, results.json |
| 접근·권리 | 로컬 모델은 compiled black box; 전체 바이너리 크기·코드/데이터 라이선스 not found |
| 알려진 접근제약 | STC synthetic truth 서비스 접근권 종료 2025-04-01, dummy model은 모두 0을 반환; 현재 온라인 실험 재개 가능 여부 not found |

표 출처: https://dnv-opensource.github.io/UQ-Challenge-2025/ ; https://dnv-opensource.github.io/UQ-Challenge-2025/USING_STC.html . 팀별 10×100은 주어진 예산에서의 생성 수이며 공개 다운로드 가능한 전체 관측 건수를 뜻하지 않는다.

TAKT 적용: ① 로컬 모델 및 baseline 공개 예시로 데이터 스키마, 비용·불확실성·목표 joint判定을 재현 ② synthetic truth의 추가 호출이 불가능하면 공개 부분만 실행하고 전체 챌린지 재현은 보류 ③ 우리 자체 열습 모델을 대상으로 동일한 제한 예산형 블라인드 과제 생성. 진리모델과 compact model이 같으면 discrepancy 시험이 아니므로 다른 구조·세분화된 모델을 숨겨야 한다. 공개 바이너리가 제공되는 것을 오픈소스라고 쓰지 않으며, dummy의 0 출력은 정상 물리 응답으로 처리하면 안 된다.

### S02. Sandia 2014 V&V Challenge — 불완전 자료와 모델형식 오차

Kenneth Hu, George Orient (2016), Journal of Verification, Validation and Uncertainty Quantification 1(1), “The 2014 Sandia Verification and Validation Challenge: Problem Statement”, https://doi.org/10.1115/1.4032498 ; https://www.sandia.gov/research/publications/details/the-2014-sandia-verification-and-validation-challenge-problem-statement-2016-01-18/ . 자료·모델·코드·자료 생성에 사용한 truth model이 공개 논문에 수록됨을 기관이 명시. 워크숍 소개 Kenneth Hu, Brian Carnes, George Orient (2016), 같은 학술지, https://doi.org/10.1115/1.4032569 . 2014 워크숍에서 10개 팀 발표. 다운로드는 DOI와 기관 OSTI 링크를 따라가며 별도 일괄 데이터 ZIP·라이선스·정확한 파일 크기 **not found**.

이 과제의 핵심은 합성으로 생성된 자료가 실제 계측 상황과 유사한 제약을 가지도록 설계되어 있다는 점이다. 참조 truth가 공개되었으므로 기존 답안을 재현하거나 일부 자료를 가린 자체 blind test에 적합하다. 완전한 재현 시험의 정확한 수치나 팀별 우열은 이번 조사에서 재계산하지 않았다. 물리적 압력용기 실험 검증으로 세면 안 된다. 기계적 challenge 논문의 코드/자료 이용조건을 확인하고 truth에 접근하는 채점자와 solver 개발자를 분리하는 것을 권한다. 참고로 NASA 2014 챌린지도 https://uqtools.larc.nasa.gov/nda-uq-challenge-problem-2014/ 에서 받을 수 있지만, https://uqtools.larc.nasa.gov/nda-uq-challenge-problem-2014/download-software/ 에 명시된 MATLAB R2011a 이상, MEX/P-code 및 구형 플랫폼 배포라는 실행 제약이 있다. 소스·라이선스·크기 not found. 공개 코드라고 분류하지 말 것.

### S03. BOPTEST — Modelica/FMI 기반 시계열 경계조건과 제어 평가

David Blum, Javier Arroyo, Sen Huang, Ján Drgoňa, Filip Jorissen, Harald Taxt Walnum, Yan Chen, Kyle Benne, Draguna Vrabie, Michael Wetter, Lieve Helsen (2021), Journal of Building Performance Simulation 14(5), https://doi.org/10.1080/19401493.2021.1986574 ; https://eta-publications.lbl.gov/publications/building-optimization-testing .

획득: https://ibpsa.github.io/project1-boptest/ , https://github.com/ibpsa/project1-boptest . 라이선스는 revised BSD-3-Clause에 개선사항에 관한 추가 문단을 포함, 서비스 부분은 별도 BSD 고지. https://github.com/ibpsa/project1-boptest/blob/master/license.md . 단순 BSD라고만 등록하지 않는다. 데이터/날씨 및 개별 FMU 구성 라이선스는 별도 확인. 전체 파일 크기 not found.

테스트 목록 https://github.com/ibpsa/project1-boptest/blob/master/testcases/README.md 에서 prototype 3개와 BESTEST·아파트·다중구역 사무실 등 9개, 총 12개의 명명 사례를 확인했다(고정 커밋에서 재계수 권장; 공식 서비스 활성 사례 수와 동일하다고 단정하지 않음). 규모 예시: 1구역 R1C1부터 15구역 다중 사무실. API: measurements, inputs, advance, initialize, results, kpi, forecast, scenario. scenario 설정에는 temperature_uncertainty, solar_uncertainty, seed가 문서화됨. https://github.com/ibpsa/project1-boptest/blob/master/README.md .

TAKT에서 할 수 있는 검증: time-varying supply, 제어전력·측정 피드백, 초기화·시나리오 재현, 동일 조건에서 제어 전략 비교, 실제 예측오차가 있는 forecast 경로의 인터페이스 시험. 각 사례가 불확실성 옵션을 모두 지원한다고 단정하지 말 것. 설정값 제안 후 미래 경계조건이 바뀌면 재평가하도록 구성. 에너지 KPI E=∫P(t)dt/3.6e6 [kWh, P W, t s], 허용 온도 상한 초과 정도 D=∫max(T(t)-T_max(t),0)dt [K·s]는 본 보고서의 공통 KPI 예시이며 BOPTEST의 정확한 KPI 규격을 대신하지 않는다. 출처: BOPTEST 공식 문서 및 논문.

한계: 가상 건물 응답이며 공장 실험이 아니다. 시험에서 성공하면 controller integration의 S 증거를 추가할 수 있으나, 실제 제품 내부 온도·잔류수분의 R 증거는 추가할 수 없다. 특정 오차분포의 수치와 전체 실행환경별 speed-up, 공개된 정확한 known bug 목록 **not found**. 자체 회귀시험과 baseline은 https://github.com/ibpsa/project1-boptest/blob/master/testing/README.md 에 문서화되어 있다.

## 4. 모델 discrepancy, Bayesian calibration, model averaging용 재현 자산

### M06. LANL SEPIA

James Gattiker, Natalie Klein, Earl Lawrence, Grant Hutchings (2020), software archive, https://doi.org/10.5281/zenodo.4048801 ; 코드 https://github.com/lanl/SEPIA , BSD-3-Clause. clone/ZIP 후 pip install -e .[sepia]. 설명 https://sepia-lanl.readthedocs.io/en/latest/ ; 예제 https://sepia-lanl.readthedocs.io/en/latest/examples.html ; workflow https://sepia-lanl.readthedocs.io/en/latest/quickstart.html . 전체 데이터 크기 및 예제별 관측 n **not found**.

| 예제 | 자료 유형 | 검증 대상 / 금지할 해석 |
|---|---|---|
| Univariate, multivariate toy | 합성 | MCMC/emulator 예측, cross-validation 구현 |
| Tower ball drop, discrepancy 포함/제외 및 ragged outputs | 합성 | 알려진 체계적 오차를 θ 추정치만으로 흡수하는지, 불규칙한 계측 시간 처리; 실제 낙하 실험 아님 |
| Al-5083 flyer plate | 실제 데이터를 다룬 예제(11입력 simulator design) | 다변량 calibration 파이프라인, posterior 재현; TAKT 건조 물성 검증 아님 |

출처: SEPIA examples. 저자 문서가 research tool이며 production-level 아님을 경고한다. 구 버전 문서는 일부 시각화·진단·민감도 기능 개발 중이라고 표시(https://sepia-lanl.readthedocs.io/en/v1.0.0/). 최신 버전에서 각 기능의 상태를 재확인. 개별 예제 raw data 라이선스, 물리계수 수치/범위, 알려진 특정 버그 **not found**. 코드 라이선스가 예제 데이터 권리를 항상 포함한다고 간주하지 않는다.

권장 비교 식:

$$y_{obs}(x)=M(x,\theta)+\delta(x)+e,\qquad e\sim p_e.$$

δ는 모델형식 discrepancy이고 e는 계측오차이며 같은 출력 단위(예: K, kg)이다. Tower 합성 자료는 discrepancy 포함/제외가 함께 제공되므로 파라미터 오차와 예측오차를 따로 비교할 수 있다. 예제에서 한 방법을 성공적으로 실행했다고 해서 실제 장비의 δ가 알려졌다는 뜻은 아니다. 공장용 δ prior·covariance kernel lengthscale의 숫자 **not found**. 열습 R01/R02에서 training과 validation을 구분하고 측정오차를 이중 합산하지 않는 별도 실험을 해야 한다.

### M07. CRAN BMS 및 BMA — 모델 평균의 계산 참고

| 자산 | 다운로드/라이선스 | 기능과 규모 | 한계/결함 |
|---|---|---|---|
| BMS | https://cran.r-project.org/web/packages/BMS/index.html , 0.3.5 (2022), BSD-3-Clause + LICENSE; R install.packages("BMS") | Martin Feldkircher, Stefan Zeugner, Paul Hofmarcher; linear model priors, enumeration/MCMC, posterior/model inclusion probabilities, predictive density; vignette와 R code 제공. 크기 및 예제 행 수 not found | 선형 통계모델용이며 임의 FMU posterior evidence를 직접 계산하지 않음. 구체적 결함 not found |
| BMA | https://cran.rstudio.org/web/packages/BMA/index.html , 3.18.21 (2026-03-13), GPL≥2; R install.packages("BMA") | Raftery, Hoeting, Volinsky, Painter, Yeung, Sevcikova; linear/GLM/Cox model averaging 및 변수 선택; source와 바이너리 제공. 크기/예제 규모 not found | GPL 조건과 컴파일 의존성 검토 필요; arbitrary physics ensemble 아님. 구체적 결함 not found |

두 패키지는 통계적 model weighting 구현을 교차 확인하는 참고 자산이지 실제 건조 모델 간 posterior probability의 자동 증명 수단이 아니다. 비교할 K개 모델의 예측분포 p_k(y|D), weight w_k=P(M_k|D)를 정의했다면 p(y|D)=Σ_k w_k p_k(y|D), Σ_k w_k=1, w_k≥0. 혼합 평균 μ=Σ_k w_k μ_k, 분산 V=Σ_k w_k[V_k+(μ_k-μ)^2]는 전체분산 법칙에서 유도된다. μ는 출력 단위, V는 그 제곱. 단일 모델 내부 분산과 모델 간 분산을 분리해 표시하는 fixture로 활용할 수 있다. 주어진 데이터/priors에서 계산한 w_k는 모델 집합 안에서의 조건부 결과이며, 모든 모델이 공유한 누락 현상을 없애지 못한다. 동일한 실험데이터로 모델 선택·weight 추정·최종 coverage 검증을 동시에 완료했다고 선언하지 않는다. 실제 공정 모델별 prior weight 및 보정범위 **not found**.

## 5. 신뢰도 assessment를 위한 공개 양식·예시: 표준의 직접 등급 전환은 금지

일반 보고서가 NASA-STD-7009B, PCMM, ASME V&V40을 설명했으므로 여기서는 구체적인 재사용 자료와 등급 테스트만 다룬다.

| 자산 / 접근 | 규모와 권리 | 재사용 가능한 요소 | 한계 |
|---|---|---|---|
| NASA-STD-7009B (2024) https://standards.nasa.gov/node/263 | 공개 PDF 1.35 MB, 기관 페이지 Internet Public; 별도 소프트웨어 라이선스 해당 없음, 번역/재배포 조건 not found | context-of-use별 acceptance criteria와 개발/사용단계 결과 credibility | TAKT 점수/허용오차를 제공하지 않음 |
| NASA-HDBK-7009B (2026-02-03) https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 | active, change 0, 2.88 MB 공개 다운로드, §5.5/5.6 및 Appendix D가 assessment 관련. PDF 상세 서식/재사용 라이선스 not found | capability와 results assessment, evidence 수집 및 보고의 구현 참고 | 표준과 가이드는 서로 역할이 다름; 공개 Excel/JSON 양식 및 자동 심사 코드 not found |
| Sandia PCMM SAND2007-5948 (2007) https://doi.org/10.2172/976951 ; https://www.sandia.gov/research/publications/details/predictive-capability-maturity-model-for-computational-modeling-and-simulat-2007-10-01/ | 6요소·4수준, 공개 보고서; 다운로드 크기/재사용 라이선스 not found | 기하 충실도, 물리/재료, code V, solution V, validation, UQ/SA별 성숙 증거 | 보고서는 성숙도 평가와 정확도 합격을 구별. 단일 65/100을 PCMM 수준으로 환산 금지 |
| ASME V&V40 공개 사례: Morrison, Hariharan, Funkhouser, Afshari, Goodin, Horner (2019), ASAIO Journal 65(4), 349–360, https://doi.org/10.1097/MAT.0000000000000996 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6493688/ | 동일 펌프 모델의 2가지 COU, 공개 논문; 데이터/코드 일괄 라이선스·크기 not found | 위험과 의사결정 기여도가 다르면 동일 모델에도 요구 수준을 다르게 설정하는 심사 예제 | round-robin 데이터를 예시 목적에 맞게 수정했으며 hypothetical 결론; 원시 데이터로 오인 금지 |
| FDA final guidance (2023) https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions | 공개 문서; 표준 자체의 라이선스와 별개 | code verification, calibration, bench/in vivo/population validation, emergent behavior, plausibility, COU calculation V/UQ의 구분을 참조 | 의료기기 지침을 공장 규제 준수로 일반화 금지 |

NASA 표준 페이지와 handbook 페이지를 확인했다. handbook 본문 PDF 전체를 별도 정독하지 않았으므로 상세 항목 번호/양식은 적용 시 확인한다. PCMM 및 V&V40의 검증 데이터 기반 공통 환산식, 모든 공정에 통용되는 credibility 수치 threshold 및 공식 오픈소스 자동 판정기는 **not found**.

권장하는 자체 4등급(표준 원문 공식 등급 아님, 기존 보고서 E0–E3를 자산 수용 규칙으로 구체화):

| 등급 | 최소 증거(제안) | 허용 화면/조치 |
|---|---|---|
| E0 미확인 | 모델/계측 근거 없음 또는 실패·경계 미확인 | 계산 탐색 표시, 공식 설정값 추천 보류 |
| E1 계산검증 | V02/V03 등에서 실행·수치해·UQ 알고리즘의 사전 시험 합격, 모델 가정과 범위 기록 | 조건부 예측범위, 실험 미검증 라벨; 실물 성공률로 표시하지 않음 |
| E2 제한 실험검증 | R01–R05 중 해당 physics/QOI와 일치하는 독립 조건, 오차·coverage·적용 범위·사전 허용오차 합격 | 시험범위 내 조건부 추천, 외삽은 별도 경고/보류 |
| E3 사용 목적 검증 | 목표 장치/재료/경계 및 결과 위험도에 맞는 독립·반복·전향적 evidence, numerical+UQ+discrepancy와 joint constraint 확인, 위험별 승인 | 승인된 COU 안의 추천, 조건 변경 시 재심사 |

E2에 단순 R 데이터 보유만으로 들어가지 않는다. 현재 프로젝트에서 독립 실험 정확도가 채택되지 않았으므로 지금의 정보만으로 E2/E3를 부여할 수 없다. 이 매핑과 E1의 허용 사용 범위는 본 보고서의 제안이지 NASA/Sandia/ASME 공식 등가관계가 아니다. 합격 수치와 위험별 허용 실패율은 사용자가 정하지 않았으므로 not specified. 근거: 표의 NASA 표준, PCMM, FDA 사례.

## 6. 화면의 실제 오해를 재현할 인간 대상 실험

### H01. Hypothetical Outcome Plots의 공개 실험 자료

Alex Kale, Francis Nguyen, Matthew Kay, Jessica Hullman (2019), IEEE Transactions on Visualization and Computer Graphics (Proc. InfoVis), https://doi.org/10.1109/TVCG.2018.2864909 ; 저자 페이지 https://idl.uw.edu/papers/hops-trends ; 자료 및 코드 https://github.com/kalealex/jobs-report-hops .

두 crowdsourced 실험(E1/E2)의 anonymized CSV, Rmd 분석, HTML supplement, 자극/화면 코드와 MATLAB 함수. 전체 파일 바이트, 고유 참가자 수 및 데이터 이용허락은 **not found**(공개 repo에 LICENSE가 표시되지 않음). 데이터의 공개 열람과 제품에 그래프 코드를 복사할 권한을 구분할 것.

**확인된 데이터 처리 차이:** E1 FullSample CSV에 실수로 추가 모집된 참가자 6명이 더 있으며, InferenceSample CSV는 논문 추론에 실제 쓰인 표본이다. README가 이를 명시. 따라서 분석 재현은 InferenceSample을 기준으로 하고 FullSample을 sensitivity check로 분리한다. 공개 자료로 선택적 표본 처리와 결과 해석을 점검할 수 있다는 점이 중요하다.

연구 결과: 사용자는 애니메이션 표본(HOP)과 정적 불확실성 표시에서 애매한 추세를 다르게 판단했고, HOP가 더 약한 근거에서도 올바른 추세 판단을 돕는 결과가 보고되었다. 근거: 저자 페이지/논문. 이 연구의 참가자는 공장 엔지니어만을 대상으로 한 것이 아니다. 산업 현장의 alarm, 설정값 승인, 작업 시간, 수분·온도 안전 임계치에 같은 효과 크기가 나타난다는 직접 자료는 not found.

### H02. Error Bars Considered Harmful — 화면 설계의 대조 시험

Michael Correll, Michael Gleicher (2014), IEEE Transactions on Visualization and Computer Graphics 20(12), 2142–2151, https://doi.org/10.1109/TVCG.2014.2346298 ; https://graphics.cs.wisc.edu/Papers/2014/CG14/ . 여러 crowdsourced 실험에서 평균·불확실성 시각화가 판단에 영향을 미쳤고 gradient/violin encoding을 대안으로 제안했다. 저자 페이지 공개 논문 및 project page. 직접 raw CSV와 재현 코드 다운로드, 데이터 라이선스, 표본 크기, 알려진 파일 오류는 이 조사에서 **not found**. 확립된 것은 해당 과제에서 encoding에 따른 판단 변화가 관측되었다는 점이지, 모든 현장 UI에서 violin이 가장 좋다는 규칙이 아니다.

TAKT 자체 화면 평가(제안): 동일한 온도·잔류수분 joint sample을 ① 평균+오차막대, ② 숫자/조건부 예측 범위와 joint success frequency, ③ 작은 분포 또는 실제 가능한 공동 궤적 표본 및 허용범위 표시로 제공. 참가자의 정답률 = 올바른 판단 수/총 판단 수, 잘못된 승인율 = 보류가 정답인 케이스에서 승인한 건수/보류가 정답인 케이스 수, 작업시간[s]을 사전 정의. 어떤 표본에서 입력 불확실성과 실험 오차를 혼동했는지 질문한다. 공장 엔지니어 집단에 대한 기존 공개 평가 데이터와 효과크기 not found. H01 코드/설문을 연구 참고로만 쓰고 저작권을 확인한다.

## 7. 엔진에 적용할 수치 계약과 검증 라이브러리 최소 설계

### 7.1 자산 유형마다 성공 기준이 달라야 한다

실제 데이터는 알려진 물리모델이 만드는 정답지가 아니다. V용 해석해에는 solver 검증 오차를, S용 숨은 truth에는 합성 목표 의사결정을, R용 실제 데이터에는 측정 불확실성을 포함한 검증 오차를, H용 사용자 실험에는 판단 성과를 등록한다. 출처 및 설계 근거: https://github.com/modelica/Reference-FMUs ; https://dnv-opensource.github.io/UQ-Challenge-2025/ ; https://zenodo.org/records/10998834 ; https://github.com/kalealex/jobs-report-hops ; https://standards.nasa.gov/node/263 .

다음은 TAKT 자체 판정식(보편적 허용오차 아님):

$$e_i=y_i^{pred}-y_i^{obs},\quad RMSE=\sqrt{\frac1n\sum_{i=1}^n e_i^2},\quad bias=\frac1n\sum_{i=1}^n e_i.$$

$$\widehat C_{1-\alpha}=\frac1n\sum_{i=1}^n {\bf 1}\{l_i\le y_i^{obs}\le h_i\},\qquad \overline w=\frac1n\sum_i(h_i-l_i).$$

오차·폭은 출력 단위 [K], [kg], [Pa] 등을 각각 유지하고 coverage는 무차원. 관측된 y를 대조하는 경우 계측오차 포함 observation predictive interval을 써야 하며, latent true product output의 범위와 구분. 분모 n이 시계열의 측정점 수인지 실험 run 수인지 각각 기록; 같은 실험 내 측정점을 독립 표본으로 부풀리지 않는다. 넓은 interval로 coverage만 맞추는 것을 방지하기 위해 interval score도 같이 표시(정의):

$$IS_\alpha=(h-l)+\frac{2}{\alpha}(l-y){\bf1}_{y<l}+\frac{2}{\alpha}(y-h){\bf1}_{y>h}.$$

IS의 단위는 출력과 동일하며 작을수록 폭/미포함 벌점이 작다. 원 방법 Gneiting & Raftery (2007), Journal of the American Statistical Association 102(477), 359–378, https://doi.org/10.1198/016214506000001437 (서지 참조; 이번 조사에서 논문 전문 재열람은 하지 않음). 실물의 연속 조건에서 허용오차와 coverage를 보편적으로 보증하는 숫자는 not found. R01과 R02를 대상으로 정답을 보기 전 온도·습도·수분·열유속별 허용치와 적용 목적을 고정해야 한다.

### 7.2 설정값 제안/보류의 판정 가능한 규약

예시: u=(P,t_hold) [W,s], 목표 g1=T_min-T_end≤0 [K], g2=T_peak-T_safe≤0 [K], g3=m_res-m_target≤0 [kg]. 확률 시나리오에서 공동 성공 I=1(모든 g≤0 및 계산 유효). epistemic 분포군 ℘를 설정할 수 있는 경우

$$\inf_{P_\xi\in{\cal P}}\Pr_{P_\xi}\{g_j(u,\xi)\le0,\ \forall j\}\ge 1-\varepsilon.$$

확률모델이 없으면 선언된 집합 U 안의 max g_j≤0 조건으로 전환한다. 계산 실패나 미확인 입력은 성공으로 세지 않는다. 최종 독립 IID 확인에서 failure 0건/총 n이면 true failure probability에 대한 단측 1-β exact upper bound는 정의로부터 1-β^(1/n)이다(조건부 모델의 표본오차, 실험 discrepancy 보장 아님). 목표 ε, 신뢰수준 1-β는 COU가 정한다. 예를 들어 ε=0.01, β=0.05라는 **가상의 설계 기준**에서 0실패를 근거로 삼으려면 n≥ceil(log(0.05)/log(0.99))=299; 현실 공정 권장 표본 수가 아니라 수식 예제다. Exact binomial 참고: https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm . 이는 기존 보고서에도 쓰인 보조 근거이다.

상태는 최소 proposed / no_robust_candidate_proven / search_exhausted / insufficient_evidence / solver_failure / outside_validation_domain 으로 구분(명칭은 제안). 두 번째는 엄밀히 설정된 모델·집합에 대한 불가능성 증명 시에만. PyROS 종료 상태 및 NASA/DNV 실험제약에서 가져온 설계: https://pyomo.readthedocs.io/en/6.7.2/contributed_packages/pyros.html ; https://dnv-opensource.github.io/UQ-Challenge-2025/ .

### 7.3 검증 거리와 계수의 evidence manifest

본 보고서 제안: 검증 벡터 q=(기하 class, 재료 ID, 길이[m], 유량[kg/s], 온도[K], RH[1], 초기 수분[kg/kg], 공급 경계시간함수 ID, reaction regime). 범주형 mismatch를 먼저 판단하고, 일치하는 실험의 연속변수에 한해

$$d_\mathrm{near}(q)=\min_{i\in V_\mathrm{matching}}\left(\sum_k((q_k-q_{ik})/s_k)^2\right)^{1/2}.$$

s_k는 사전에 정한 물리적 scale/검증 span으로 q_k와 같은 단위. validation hull/range 초과량, 가장 가까운 case ID, 누락된 필드를 별도 표시. s_k=0이거나 데이터가 미상이면 임의 0으로 나누거나 거리 0을 표시하지 않고 unavailable. d_near=0이라도 material lot·boundary regime·model form이 다르면 적합성 보장 없음. 거리 임계값의 보편적인 공인 수치 **not found**. 근거: R01/R02의 조건·재료·기하 분리와 COU 심사 사례 https://zenodo.org/records/10998834 ; https://zenodo.org/records/17778563 ; https://doi.org/10.1097/MAT.0000000000000996 .

| manifest 필드 | 값 / 검증 규칙 |
|---|---|
| asset_id, source_url, DOI, citation, retrieval_date | 공개 원출처와 정확한 버전/tag/commit, 라이선스 및 조건 |
| file_sha256, raw_size, rows, distinct_runs | 실제 다운로드 후 측정; 미수집이면 null(not found), 행수와 독립 run 분리 |
| evidence_kind, COU, validation_domain | V/S/R/M/H/G; 범주, 단위, 경계, 시료 및 계측 위치 |
| parameter | 기호, 수치/구간, SI 단위, 추정/독립계측/문헌, 실험조건, correlation, uncertainty source |
| data_split | calibration / tuning / final frozen validation; test run IDs 및 시간축, batch ID |
| run_manifest | solver/FMUs version/hash, step/tolerance, initial state, seed, input set, hardware, warning/failure, CPU/wall |
| metrics | 출력별 RMSE/bias/width/coverage, joint violation, numerical convergence, uncertainty budget, 적용 거리 |
| decision | 사전 계약/결과/등급/보류 사유, evidence artifact URL |

수치 범위의 조사 상태: R03의 60–80 °C, 형상 10/2 mm, 50% v/v, 15 min 등은 공개 조건으로 확인됨. R01은 동일 배치의 재료 물성과 표면 전달계수 파일이 제공됨을 확인했으나 실제 물성 수치 및 uncertainty 범위는 파일 내부 확인 전 **not found**. 열전도율 [W/(m·K)], 비열 [J/(kg·K)], 수분 확산계수 [m²/s], 표면 열전달계수 [W/(m²·K)], 수분 전달계수(선택한 구동력에 따라 단위 명시), 접촉 열저항 [K/W 또는 m²·K/W], 엘보 손실계수 [1], adsorption/reaction kinetics의 공정별 수치·적용 범위는 이 자산 조사에서 독립 확인하지 못했으므로 임의 범위를 채우지 않는다. 각 실제 계수와 측정 불확실성은 R 자산에 포함된 원본을 확인한 후 registry에 입력한다.

### 7.4 최소 화면 — 결과 예시의 값은 합성이며 실제 예측이 아니다

결과 카드에는 다음을 분리한다.

- 설정값 P [W], 시간 [s], 목표/한계, 예측 중앙값과 명시된 분위수 범위(조건부).
- T_end 및 T_peak [K 또는 °C를 명확히], 잔류수분 [kg 또는 dry basis kg/kg], 공동 성공률 k/n, 표본 신뢰한계, solver failure 수/분모.
- 불확실성 source: boundary, 물성, 계측, model discrepancy, numerical; 값이 미확정이면 not found. Sobol 주효과/총효과를 구분하며 단순 독립분해의 전제 확인.
- 검증점의 범위, 거리, 근거 데이터 ID/종류, calibration/독립 실험 여부, evidence level E0–E3와 COU. 위험도에 맞는 미달 사유를 함께 표시.
- 예: “명목조건에서는 목표 도달. 독립 실험 근거 부족(E1), 공급 RH 범위 외, 설정값 승인 보류.” 이는 표시 테스트 문구이지 실제 TAKT 계산 결과가 아니다.

근거: NIST Uncertainty Machine의 uncertainty budget/coverage output https://uncertainty.nist.gov/ ; 사람 판독 실험 https://idl.uw.edu/papers/hops-trends ; NASA handbook https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 .

## 8. 도입 순서와 공개 증거의 공백

| 우선순위 | 실행할 시험(제안) | 사전 판정·산출물 |
|---|---|---|
| 1 | Reference-FMUs 고정 릴리스, Ishigami 해석 정답, pba dependency fixture | 해석해/참조 출력 오차, MC/PCE 민감도, state restore 및 오류 보고, 버전 고정 |
| 2 | R01 HAM 4조립체·R03 질량 반복 자료 및 R02 구조 holdout | 물성/경계와 관측 분리, frozen prediction, RMSE/coverage/width, 독립 조건과 허용치 사전 계약 |
| 3 | PyROS 작은 robust/infeasible 사례, AdaptiveCC 공동 확률 및 NASA/DNV 공개 부분 | 보류 상태 및 seed 재확인, 모델 실행 예산/실패, 실제 infeasible와 검색 실패 구별 |
| 4 | BOPTEST 시간변동 경계·SEPIA discrepancy tower·FDA 노즐/펌프 | 제어 loop 재현, discrepancy 포함/제외 비교, CAD/압력·유량 시험; 데이터에 대응하는 QOI만 승격 |
| 5 | NASA handbook/PCMM/ASME 사례와 H01 UI 실험 | COU 근거 카드, 사용자 등급과 위험별 요구, 인간 판독 오류·보류율 |

확립된 자료와 불확정 영역: (1) 실제 물리 실험 데이터, 합성 챌린지, 해석해, 실행 도구가 공개되어 있다는 사실과 그 명시된 조건/권리는 원출처에 근거한다. (2) 위 등급·거리·gate·도입 순서·manifest는 본 보고서가 제안한 엔진 구현이지 표준 강제 규정이 아니다. (3) 실험을 직접 수행하지 않아 성능 비교·실제 계수 추출·원본 파일 해시·허용오차 채택·라이선스 법적 검토는 아직 없다. 데이터 소유자/버전을 바꾸지 않고 실험 후 결정할 필요가 있다.

명시적 공백: 공통 엔진의 CAD→임의 3D 배관→근접 엘보 상호작용→가변물성→반응열→시간변동 공급→강건 설정값→독립 실험 coverage를 한 번에 검증하는 공개 end-to-end benchmark **not found**. 특정 반도체 장비의 표면반응과 adsorption coefficients를 독립 계측한 동일 공정 입력·출력·오차 포함 자료 **not found**. NASA/PCMM/ASME의 자동 상호 환산 코드와 보편적 검증 거리 threshold **not found**. 공통 엔진 자체의 실제 UQ runtime/메모리/실험 예측 정확도 **not found**. 이 공백을 데이터 기반 검증 원장에 open issue로 남기고, 공개 도구가 존재한다는 이유로 검증 성숙도를 올리지 않는다.

## 9. 이 시각이 TAKT에 바꾸는 것 — 최종 권고와 출처

| 권고 | 뒷받침하는 재사용 자산 / 출처 URL |
|---|---|
| 새로운 물성·경계·관측을 함께 얻는 실제 열습 실험을 우선 확보. 기존의 평형 흡착 데이터만으로 건조 설정값을 검증하지 않음 | KU Leuven https://doi.org/10.5281/zenodo.10998834 ; https://doi.org/10.1007/s12273-024-1176-8 ; Tampere https://doi.org/10.5281/zenodo.17778563 |
| 반복 건조곡선과 독립 조건을 통째로 분리하여 보정과 검증을 수행 | https://doi.org/10.17632/zkvb73tn79.1 ; https://doi.org/10.17632/y8yrky75b2.1 |
| solver·FMU 상태복원·강성·이벤트와 UQ 정확도는 물리 검증과 별도 회귀시험으로 관리. reference 수정 이력까지 고정 | https://github.com/modelica/Reference-FMUs/releases ; https://github.com/modelica/fmi-cross-check ; https://uqtestfuns.readthedocs.io/en/latest/test-functions/ishigami.html |
| OpenTURNS로 MC/LHS/PCE를 비교하고 pba로 epistemic range를 따로 전파. 실제 DAE의 비용은 자체 계측 | https://github.com/openturns/openturns ; https://www.sandia.gov/uqtoolkit/ ; https://doi.org/10.1016/j.simpa.2022.100246 |
| robust infeasible, 시간초과, 자료부족을 분리하고 최종 후보를 별도 샘플로 시험 | https://pyomo.readthedocs.io/en/6.7.2/contributed_packages/pyros.html ; https://github.com/alexforel/AdaptiveCC ; https://dnv-opensource.github.io/UQ-Challenge-2025/ |
| 시간 가변 경계의 제어 인터페이스와 부족한 실험예산의 의사결정 검증 | https://github.com/ibpsa/project1-boptest ; https://doi.org/10.1115/1.4032498 |
| 모델 discrepancy의 포함/제외·ragged output의 재현과 model averaging을 별도 테스트 | https://sepia-lanl.readthedocs.io/en/latest/examples.html ; https://cran.r-project.org/web/packages/BMS/index.html |
| 실제 데이터로도 COU가 달라지면 별도의 위험 기반 심사를 실시. 등급은 자체 4단계·증거별 gate, 점수의 확률화 금지 | https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; https://doi.org/10.2172/976951 ; https://doi.org/10.1097/MAT.0000000000000996 ; https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks |
| 측정 불확실성 budget·결과범위·공동 성공과 적용성 거리·보류를 함께 제시하고 실제 판독 오류 시험 | https://uncertainty.nist.gov/ ; https://github.com/kalealex/jobs-report-hops ; https://doi.org/10.1109/TVCG.2014.2346298 |
