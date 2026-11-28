---
id: T101-webgpt-adjacent
question_id: T101
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 레이저 단차 측정의 표면 기울기 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DEPTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T101 보완 연구 — 레이저 단차 계측의 신뢰성: 이웃 분야의 검증·제어·검사 의사결정, 2021–2026

조사일: 2026-11-29. 일반 채팅에서 직접 웹 검색. Deep Research 미사용.

## 0. 결론: 관측 모형을 넘어, 어떤 오차가 식별 가능한지와 검사가 얼마나 가치 있는지를 모형화한다

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T101/webgpt.md 를 master에서 직접 읽었다(읽은 blob SHA: 4e2cb82fa38ac04172390fddecc9312ccf7780f3). 이미 해당 문서가 광선 교차, 단차 기하, 반사율, 스페클 하한, 에지 가림, 거리·각도 교정, 독립 CMM 비교, NIST SRM, 생산 장부 및 기본 홀드아웃을 충분히 설명한다. 여기서는 이를 다시 조사하지 않고, 다른 계측 원리 및 산업, 제어·통계·운영연구의 새로운 근거를 중심으로 확장한다.

**채택 권고(제안): 기존 물리 관측 모델에 ① 조건별 관측 가능성/형상 전달 성능, ② 식별 가능한 편향 상태, ③ 별도 확률로 추출되는 독립 참조 검사, ④ 시간에 따른 관측 분포와 자원 점유를 가진 의사결정 모델을 추가한다.** 참 단차·센서 편향·검사 누락을 단일 잠재 품질 점수로 합치지 않는다. 독립 참조값을 보지 못하는 정책과 참조값을 사용하는 검증자를 명확하게 나눈다.

| 이번 시각의 추가 발견 | 판정 | T101의 변경 |
|---|---|---|
| 광학 현미경의 topography fidelity 및 표면별 측정 가능 경사 | 계측 방법론 채택, 다른 광학계 숫자 전용 금지 | 적용 범위에 국소 경사 분포·공간 해상도·표면 상태를 추가 |
| 구조광 3D 스캐너의 step response와 ITF | 조건부 채택 | 에지 응답 및 좁은 평탄부의 높이 전달 성능을 별도 교정 |
| 해저 펌프의 센서 바이어스 관측 가능성 분석 | 수학적 조건 채택 | 기준기 없이 공정 이상과 센서 이상을 둘 다 자유 추정하지 않음 |
| 의료 진단의 부분 검증 편향 | 설계 원리 채택 | 정상·불량·무효·미검사 제품에서 확률 표본으로 독립 검사 |
| 법과학 스캐너의 반복 정밀도 재검증 | 방법 채택, 판정 수치 전용 금지 | 정비 전후 평균 편향과 분산/공분산을 서로 독립적으로 판정 |
| OR의 부분 관측 정비 최적화 및 정보 가치 | 초기에는 간단한 belief/단기 가치 비교 | 검사·정비가 점유하는 생산 자원과 참값 기준 위험을 비용화 |
| ML의 conformal risk control | 충분한 독립 교정 세션에 한해 조건부 | 보정 불확실성이 큰 제품의 보류/독립 검사 선택, 배포 외삽 금지 |
| 다중 경사 교정 단차의 공개 원시 세트 | not found | 기존 보고서의 증거 공백 유지. 실험 계약으로 보완하되 합격 처리 금지 |

위 판단은 본 연구의 설계 제안이다. 근거: TracOptic 2024 가이드 https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf ; Jain & Davies 2022 https://doi.org/10.1364/AO.444640 ; Oliveira 등 2023 https://doi.org/10.1016/B978-0-443-15274-0.50274-2 ; Kohn 2022 https://doi.org/10.1016/j.jclinepi.2022.01.022 ; Gregg 등 2026 https://doi.org/10.1111/1556-4029.70256 ; Deep 등 2023 https://doi.org/10.1016/j.ejor.2023.05.022 ; Angelopoulos 등 2024 https://arxiv.org/abs/2208.02814 .

### 범위와 증거 등급

- **확립**: 명시한 가정 하에서 성립하는 수학적 결과, 공신력 있는 계측 지침의 명시적 내용, 특정 실험에서 관측된 결과. 실험의 외적 타당성은 별도이다.
- **관행/지침**: 연구기관이 제시한 실무 절차, 규제 기관의 권고, 적용 대상이 한정된 표준적 방법.
- **조건부/미해결**: 표면·센서·분포·의사결정 구조가 달라지면 수치 또는 성능이 변할 수 있는 결과. 논쟁적 일반화는 하지 않는다.
- **제안/유도**: T101의 구현·시험·판정 계약 또는 명시된 수학적 가정에서 본 보고서가 유도한 결과. 문헌에서 T101 장비로 직접 검증했다는 뜻이 아니다.
- **not found**: 본 조사에서 요구 조건을 충족하는 공개 근거를 확인하지 못했다. 존재하지 않는다고 단정하는 표현이 아니다.

가정: 불투명 고체의 두 평탄부 단차를 기본 대상으로 하며, 단차 정의는 법선 방향 길이로 통일한다. 대상 센서 모델, 파장, 실제 도면 허용 공차, 속도, 교정 성적서, 검사기/생산기 공유 자원 여부는 제공되지 않았다. 따라서 구체적 T101 계수와 비용, 검증 합격값은 미확정이다. 프로젝트의 공통 엔진은 CAD와 상태 저장/복원, AMS는 센서 신호에서 원인과 레버를 찾는 구조라는 제공된 내부 브리프를 설계 맥락으로만 사용한다(공개 실증 연구가 아님). 생산 틱의 길이를 자동차 물류판의 30초로 가정하지 않는다.

검색 범위: 2021–2026년의 optical topography fidelity, sinusoidal chirp material measure, instrument transfer function step artifact, laser scanner orientation reflectance range bias, angular positioning calibration, sensor bias observability, partial verification bias, imperfect inspection maintenance POMDP, conformal risk control, digital twin VVUQ 및 forensic precision test. 2021년 이전 FDA 방법론은 역사적 기준으로만 포함했다. 출판사 접근 제한이 있는 일부 논문(특히 Elsevier와 Optica)은 공개 초록/검색 색인/표 수준만 확인했다. PTB 공개 가이드와 NTNU 저자 공개 원고, ICLR 원문, NIST 기관 자료, FDA 가이드를 직접 열었다. PDF 화면 확인도 시도했으며 PTB 일부 및 ICLR 본문은 렌더링 확인, 다른 일부 PDF 화면 요청은 실패하여 텍스트 기반 확인에 한정했다. 원시 자료 다운로드·피팅·실험 수행은 하지 않았다. 아래 출처에는 원문 또는 기관 URL을 모두 명시한다.

## 1. 2021–2026년의 흐름: 분야별로 발전한 것은 서로 다르다

| 연도 | 연구·분야(저자/학술지 또는 기관) | 이웃 분야의 발전과 전용 한계 | 출처 |
|---|---|---|---|
| 2021 | Rivera-Gómez, Gharbi, Kenné, Ortiz-Zarco, Corona-Armenta, Journal of Manufacturing Systems 60 | 열화되는 생산설비의 생산·표본검사·정비를 품질 제약 하에서 공동 최적화. 센서의 광학계수 연구는 아님 | https://doi.org/10.1016/j.jmsy.2021.07.018 |
| 2022 | Jain, Davies, Applied Optics 61, 4087–4097 | 실물 단차로 3D 스캐너 공간 전달함수와 측정 불확도를 평가. 대상은 구조광 계열 장비이며 데이터 비공개 | https://doi.org/10.1364/AO.444640 |
| 2022 | Kohn, Journal of Clinical Epidemiology 145, 179–182 | 저비용 시험의 결과에 따라 고비용 참조 시험을 선택할 때의 검증 편향. 정상 판정 일부를 무작위 검증하는 설계 | https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| 2022 | Akcay, European Journal of Operational Research 298(2), 510–525 | 정기 검사와 불완전 경보에 따른 검사 결합. 시뮬레이션/수치 실험 결과를 공장 실측 효과로 해석 금지 | https://doi.org/10.1016/j.ejor.2021.05.051 |
| 2023 | Oliveira, Krog, Le Roux, Jäschke, ESCAPE33 / Computer Aided Chemical Engineering 52, 1725–1730 | 센서 고장 위치 선별, 관측 가능성 분석, 상태 추정 결합. 모든 센서 바이어스 동시 추정이 불가능한 사례 | https://doi.org/10.1016/B978-0-443-15274-0.50274-2 |
| 2023 | Deep, Zhou, Veeramani, Chen, European Journal of Operational Research 311(2), 533–544 | 시간 의존 관측을 가진 부분 관측 정비 문제. 실제 배터리 자료의 적용 사례, 광학 데이터는 아님 | https://doi.org/10.1016/j.ejor.2023.05.022 |
| 2023 | Barber, Candès, Ramdas, Tibshirani, Annals of Statistics 51(2), 816–845 | 시간에 따라 분포가 변하면 통상 conformal 보장이 약화됨. 가중·무작위화를 활용하는 이론 | https://doi.org/10.1214/23-AOS2276 |
| 2024 | TracOptic EMPIR 20IND07 (2021–2024), INRIM/PTB 및 참여 기관 가이드 | 광학 계측의 표면·경사·접근성·특징 크기·불확도에 따른 장비 선택 | https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf |
| 2024 | Gao, Li, Brand, Metrology 4(3), 446–456 | 추적성 있는 원통 기준물에서 CSI 경사 의존 잔차 학습·보정 | https://doi.org/10.3390/metrology4030027 |
| 2024 | Angelopoulos, Bates, Fisch, Lei, Schuster, ICLR | 단조 손실의 기대 위험 통제. 유한 표본의 보정, 교환 가능성 등 가정 필요 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 2024 | Zhang, Liao, Shen, Ma, Reliability Engineering & System Safety 246, 110057 | 유한기간·환경 의존 검사오류를 고려한 정비. 일정한 오류 확률 가정을 재검토할 근거 | https://doi.org/10.1016/j.ress.2024.110057 |
| 2024 | Ait El Cadi, Gharbi, Dhouib, Artiba, Journal of Manufacturing Systems 77, 848–858 | 고장과 검사 오류를 포함한 생산·정비·검사 공동 정책 | https://doi.org/10.1016/j.jmsy.2024.10.020 |
| 2025 | Gao, Felgner, Brand, Instruments 9(2), 11 | 광학 표면계측의 topography fidelity와 경사/시야/방향 성능을 측정 불확도에 통합하는 접근 | https://doi.org/10.3390/instruments9020011 |
| 2025 | Muralikrishnan, Shilling, Lee, Ridzel, Holland, Villarrubia, Sensors 25(6), 1834 | 독립 회전 스테이지 각도 교정과 각도 불확도 예산 | https://doi.org/10.3390/s25061834 |
| 2025 | Wei, Wang, He, Liu, He, Reliability Engineering & System Safety 259, 110896 | 불완전 정비·동적 검사를 복합 제조설비의 정책에 포함. 정비=완전 리셋 가정의 대안 | https://doi.org/10.1016/j.ress.2025.110896 |
| 2026 | Gregg, Muralikrishnan, Shilling, Journal of Forensic Sciences 71(2), 1023–1031 | 시간 간격을 둔 TLS 정밀도 변화 검정; 정확도 검증을 대체하지 않음 | https://doi.org/10.1111/1556-4029.70256 |
| 2026 | Muralikrishnan, Shah, Gregg, Shilling, Lee, Czapla, Measurement Science and Technology 37, 285002 | 3종 TLS, 4종 알고리즘의 해상도·거리·회전 방향에 따른 표적 중심 오차 대조 | https://doi.org/10.1088/1361-6501/ae7f3c |
| 2026 | Srinivasan, NIST AMS 100-85, 10월 5일 | 실측 계측 불확도와 계산 모델 불확도를 위험 기반 VVUQ에서 연결 | https://doi.org/10.6028/NIST.AMS.100-85 |

이 표는 각 출판물에서 확인한 연구 주제와 제한된 결과이며 연도별 발전을 단일 일직선으로 해석하지 않는다. 특히 2027년 권호로 잡힌 연구는 이번 범위에서 제외했다. 2026년 연구는 조사일 이전 공개일을 확인한 것만 포함했다.

## 2. (a) 공정 경계: 광학 표면계측과 산업 측량에서 가져올 추가 입력

### 2.1 광학계 선택과 특징 단위의 적합성

TracOptic의 dimensional GPG(2024)는 물체 크기·필요 공차·표면 특성·최대 측정 가능 경사·특징 접근성·크기·측정 전략·최종 적합성 검토를 구별한다(§4, Fig. 2에 해당하는 선택 절차 그림 및 §4 D–G). 거리센서 ODS도 연구 범위에 포함되지만 모든 ODS의 내부 광학 방식이 레이저 삼각측량이라는 뜻은 아니다. https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf

T101 기존 입력에 다음과 같은 시험 가능 필드를 추가하는 것을 제안한다. 거리와 단차의 정의를 바꾸자는 것이 아니라, 이웃 분야에서 독립적으로 취급하는 적용 한계와 불확도를 데이터로 만들자는 뜻이다.

| 필드 | 단위·측정 정의 | 독립 계측·통제 방안(제안) | 근거 |
|---|---|---|---|
| d | mm, 헤드 기준 위치에서 조사선과 표면의 교차점까지 | 교정 스테이지/간섭계 또는 CMM 및 센서 자세. 표준기 회전마다 d를 다시 계산/측정 | https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf |
| θ, φ | rad 또는 deg, 조사선에 대한 법선 경사 및 방위각 | 회전 스테이지 지시값과 실제 교정값을 모두 저장, CMM 평면 법선 검증 | https://doi.org/10.3390/s25061834 |
| R, 표면 분류 | 무차원 반사율, 별도 BRDF 또는 수광 방향 정보 | 동일 파장·방향의 독립 반사 측정; 카메라 intensity와 구분; 재질/조도/가공방향 기록 | https://www.nist.gov/programs-projects/advanced-dimensional-measurement-systems ; https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf |
| H_ref, U_ref, k_cov | µm, 독립 기준 높이, 확장 불확도, 포함인자 | CMM 또는 해당 크기에 적합한 추적성 있는 CSI/접촉식 표준기, 동일 measurand와 ROI; 성적서 ID 및 공분산 | https://doi.org/10.3390/metrology4030027 ; https://doi.org/10.6028/NIST.SP.260-249 (기존 조사 출처, 정의 연결에만 사용) |
| θ_local, θ_95 | deg, 국소 기울기와 그 95분위 | 독립 참조 표면에서 산출, 필터 및 공간 샘플 간격 고정 | https://doi.org/10.3390/instruments9020011 |
| W_U,W_L, W_edge | mm, 상·하 평탄부 유효 폭 및 에지 천이폭 | 독립 프로파일에서 정의; 검사 알고리즘이 선택한 ROI도 별도 기록 | https://doi.org/10.1364/AO.444640 |
| Δx,v,algorithm_id | mm, mm/s, 무차원 버전 ID | 인코더·타임스탬프 및 실제 알고리즘 버전, 노출·필터·유효 표본 밀도 | https://doi.org/10.1088/1361-6501/ae7f3c |
| reference_selection_probability | 무차원 [0,1] | 독립 정밀 검사로 들어갈 확률을 선정 시점에 기록 | https://doi.org/10.1016/j.jclinepi.2022.01.022 |

국소 표면 경사의 요약을 다음과 같이 정의한다(본 보고서의 기하 정의).

$$\theta_{\rm local}(x,y)=\arctan\sqrt{(\partial_x z)^2+(\partial_y z)^2},\quad
\theta_{95}=Q_{0.95}\{\theta_{\rm local}(x,y):(x,y)\in A_{\rm ref}\}.$$

z,x,y의 길이 단위는 동일하며 미분값은 무차원, 각도는 rad에서 deg로 필요시 변환한다. A_ref는 독립적으로 정한 평가 면적. 비균등 표본이면 면적 가중 분위수를 사용한다. 수직 에지에서는 미분이 정의되지 않으므로 에지 마스크를 별도로 평가하고 θ_95만으로 적합성을 선언하지 않는다. TracOptic roughness GPG §4.1은 필터링하지 않은 표면 경사 분포의 95% 경사를 사용하며, Gao 등 2025는 이를 장비의 측정 가능 경사와 비교하는 접근을 제시한다. https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/20IND07_Tracoptic_GPG4_MU_Roughness_v6.pdf ; https://doi.org/10.3390/instruments9020011

**차이점:** 평탄부의 전체 설치 기울기와 단차 측벽, 거칠기의 미세 국소 경사는 다른 변수다. 평탄부가 완만해도 좁은 단차의 광학적 전달 성능이 나쁠 수 있다. 95% 경사 규칙은 거칠기 측정용 제안에 해당하므로 단차의 두 필수 ROI가 모두 가시하다는 보증은 아니다. T101은 센서 모델별 유효성·편향 평가를 함께 요구한다.

### 2.2 스테이지 자체를 독립 교정하는 이유

Muralikrishnan 등(2025), Sensors 25, 1834는 레이저 트래커와 평면 거울을 이용한 회전 스테이지의 각도 교정 방법을 제시한다. 하나의 동일 반사체를 직접 및 거울 반사 경로로 관측해 거울 법선을 구하고, 여러 위치를 공통 좌표로 등록한다. Table 1 및 §4의 결과:

| 해당 실험 방식 | U(k=2), arcsec | 관측 각도 오차 범위, arcsec |
|---|---:|---:|
| 직접 방식 | 2.4–3 | −1.7 ~ +0.6 |
| 거울 기반 stitching | 0.4–0.9 | −0.3 ~ +0.7 |
| 거울 기반 registration | 0.4–0.5 | −0.4 ~ +0.5 |

출처: https://doi.org/10.3390/s25061834 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11945419/ (Table 1 공개 색인). 이 U는 해당 트래커 시험과 Monte Carlo 불확도 평가 조건의 수치이지 T101의 회전 스테이지 보증치가 아니다.

축 방향 높이를 법선 방향으로 변환하는 단순한 상황에서 H_n=H_axis cos θ라면 각도 불확도 성분은 다음과 같다(국소 1차 유도).

$$u_{H,\theta}=|H_{\rm axis}\sin\theta|u_\theta.$$

u_θ는 rad 단위 표준 불확도. 예컨대 1 arcsec=π/648000 rad. 서로 다른 측정 위치에 대한 레버 암 항은 기존 일반 보고서의 좌표식을 적용한다. 예시로 H_axis=1000 µm, θ=30°, u_θ=0.01°라면 u_H,θ≈0.0873 µm(임의 입력을 이용한 계산이며 출판된 성능 아님). 각도가 바뀌면 거리, 조사 위치, 표준기 좌표도 함께 바뀔 수 있으므로 독립적인 위치 불확도와 공분산을 추가한다.

권고: 회전 각도 오차가 센서 경사 편향에 섞여 학습되는 것을 방지하기 위해 실제 교정 각도와 공분산, 축의 중심 위치, 각도별 재정렬 기록을 라이브러리 입력에 넣는다. T101 대상 스테이지 성적서: not found.

## 3. (b) 지배식과 이웃 분야에서 가져올 축약 모형

### 3.1 기하 가시성, 표면 응답 및 공간 전달을 따로 시험

기존 보고서의 광선 교차와 스페클 하한은 유지한다. 이 보고서의 신규 제안은 물리 파라미터의 식별 가능성을 확인하고, 점 좌표의 정확도만이 아니라 **형상 특징이 관측으로 얼마나 전달되는가**를 시험하는 것이다.

Jain & Davies(2022), Applied Optics 61, 4087–4097은 단면이 만들어지는 실리콘 웨이퍼 단차 표준을 이용해 3D 스캐너의 instrument transfer function(ITF)을 추정하고 EinScan-Pro에서 방법을 시연했다. 정렬, 에지의 정반사/확산 산란, 처리 파라미터의 불확도 영향을 검토한다. 출판사 공개 초록과 Data Availability를 직접 확인했다. 원시 데이터 및 유료 본문 그림 수치: not found. https://opg.optica.org/ao/abstract.cfm?uri=ao-61-14-4087 ; https://doi.org/10.1364/AO.444640

다음은 이 방법에서 착안한 **T101 제안의 선형 공간 응답 근사**다. 광학 파동의 완전한 모델이 아니다.

$$z_{\rm ideal}(x)=z_L+H_z1_{x\ge0},\quad
z_{\rm blur}(x)=\int h(x-\xi)z_{\rm ideal}(\xi)\,d\xi.$$

h(x)는 공간 line spread function, 단위 mm⁻¹, 적분값 1; x, ξ는 mm; z와 H_z는 µm. 이상적인 단차 경계를 충분히 길게 스캔하고 두 평탄부를 확보했을 때

$$E(x)=\frac{z_{\rm blur}(x)-z_L}{H_z},\qquad h(x)=\frac{dE(x)}{dx},\qquad
ITF(f)=\left|\int h(x)e^{-2\pi ifx}dx\right|.$$

E는 무차원 edge spread function, f는 cycles/mm, ITF는 무차원. 이 식은 정규화된 선형·공간 불변 시스템 가정의 유도식이다. 센서가 비선형 피크 선택·가림·다중 반사·재질별 가중을 사용하면 위치 및 상태별 응답을 따로 기록하고 하나의 커널을 전체에 적용하지 않는다. Jain & Davies의 근거는 단차 기반 ITF 측정법이며 위 간단한 커널 자체는 본 보고서 제안이다.

최소 예시는 가시한 균일 표면 내에서만 Gaussian h를 가정하는 것이다.

$$h(x)=\frac{1}{\sqrt{2\pi}\sigma_x}e^{-x^2/(2\sigma_x^2)},\quad
ITF(f)=e^{-2\pi^2\sigma_x^2 f^2}.$$

σ_x [mm]는 독립 단차 에지 응답에서 추정한다. Gaussian이면 10–90% 상승 폭 w_10–90=2 Φ⁻¹(0.9) σ_x≈2.563σ_x(유도; Φ는 표준정규 누적분포). 검사기의 샘플링 간격 Δx나 제조사 광점 직경을 σ_x로 자동 치환하지 않는다. 날카로운 에지의 overshoot, 잘못된 다중 피크, 음의 응답 등이 존재하는 경우 Gaussian을 채택하지 않고 경험 에지 응답표 또는 unsupported로 처리한다. TracOptic roughness GPG는 직사각 격자 및 sinusoidal chirp로 full-height transmission 폭과 small-scale fidelity를 조사한다. https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/20IND07_Tracoptic_GPG4_MU_Roughness_v6.pdf

권고하는 추가 지표(정의 및 단위):

$$G_H(W,d,\theta,\ldots)=\frac{E[\widehat H\mid A_H=1]}{H_{\rm ref}},\quad
O_{\rm edge}=\max_{x\in ROI_e}|\widehat z(x)-z_{\rm ref}(x)|.$$

G_H는 참조 높이가 0이 아닌 조건에서의 무차원 높이 전달률, W는 평탄부 폭 mm, O_edge는 에지 ROI에서의 µm 최대 오차. A_H는 단차가 유효하게 측정되었는지이다. 결측률을 별도 표시한다. 단차 전달률 1에 가까움과 전체 표면의 정확성은 동치가 아니다. 에지 제외 범위를 크게 해서 오차를 숨길 수 없도록 고정 ROI와 최소 면적을 등록한다.

### 3.2 표면의 경사 능력은 광학 방식·표면에 조건부

TracOptic dimensional GPG §4 D의 정반사 표면 예시(공기 중 대물렌즈 NA의 단순 추정):

$$\phi_{\max}\approx\arcsin(NA),\qquad \phi_{\max,{\rm conservative}}\approx\arcsin(0.8NA).$$

NA는 무차원 수치 개구, 각도는 rad/deg. 0.8은 해당 가이드의 보수 추정 권고로서 **삼각측량 센서의 수광각 보편 계수는 아니다**. 가이드는 일부 장비, 특히 많은 CSI 구성에 이 규칙이 맞지 않으며 확산 반사 표면에는 단순 보편 예측 모델이 없다고 명시한다. https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf

T101에서는 이 식을 이식하지 말고, CAD로부터 검사 후보의 가림을 우선 계산하며 거리·경사·방위각·재질·스캔 설정에 따른 경험적 다음 함수를 사용한다(제안).

$$p_{\rm good}(\mathbf x)=P(A_H=1,\ |\widehat H-H_{\rm ref}|\le T\mid\mathbf x),$$

$$p_{\rm good}=P(A_H=1\mid \mathbf x)\,P(|\widehat H-H_{\rm ref}|\le T\mid A_H=1,\mathbf x).$$

T는 용도 기반 허용 오차 µm, x는 조건 벡터, 확률은 무차원. 이는 조건부 확률의 항등식이다. 첫 항이 충분하더라도 둘째 항이 작으면 측정 가능 범위가 아니라 검출 가능 범위일 뿐이다. geometry-invalid는 A_H=0 또는 unsupported로 별도 코드화한다. 동일 센서의 물리적 가림과 실제 검출 실패를 중복 확률로 차감하지 않는다. 대상 센서의 p_good 범위: not found.

### 3.3 제어 분야: 제품과 센서의 원인을 분리할 수 있는지 먼저 판정

Oliveira 등(2023), ESCAPE33, Computer Aided Chemical Engineering 52, 1725–1730은 해저 펌프에서 압력센서 편향 검출·격리(FDI), 선형화된 관측 가능성 분석, unscented Kalman filter를 결합했다(공개 원고 §3, Fig. 2, §4). 모든 센서의 바이어스를 동시에 포함시키면 관측 가능성 문제가 생기는 사례를 보고한다. 시뮬레이션 사례이며 실제 펌프 또는 레이저 정확도 인증이 아니다. https://jaschke.folk.ntnu.no/preprints/2023/ESCAPE2023/De_Oliveira_ESCAPE33SensorBiasDetection.pdf.pdf ; https://doi.org/10.1016/B978-0-443-15274-0.50274-2

T101의 단차 수준 최소 상태를 다음과 같이 잡는다(제안). 복잡한 광선 모델은 앞선 문서의 G에 남겨 둔다.

$$h_{k+1}=h_k+w_{h,k}+g_h(a_{p,k}),\quad
b_{k+1}=b_k+w_{b,k}+g_b(a_{m,k}),$$
$$y_k=h_k+b_k+\beta^\mathsf T\varphi(\mathbf x_k)+e_k,\quad
r_k=h_k+e_{r,k}.$$

h,b,y,r [µm]는 각각 실제 단차, 센서의 해당 단차 관측 편향 상태, 레이저 관측, 별도 기준기의 관측. b는 두 평탄부 차분에 남는 편향으로 공통 영점과 동일하지 않다. w는 틱별 상태 증분 [µm]; a_p는 공정 개입, a_m은 센서 정비 개입. φ는 독립 조건을 기준점과 스케일로 정규화한 무차원 특징, β [µm]. e는 반복 잡음과 잔차이며 r의 오차도 0으로 단정하지 않는다. 실제 개입 효과 g_h,g_b의 값·분포: not found.

검증 가능한 선형 예시: x_state=[h,b]^T, F=I, C=[1,1]. 단일 레이저 신호만 이용하면 관측 가능성 행렬은

$$\mathcal O=\begin{bmatrix}C\\CF\end{bmatrix}
=\begin{bmatrix}1&1\\1&1\end{bmatrix},\quad {\rm rank}(\mathcal O)=1<2.$$

따라서 임의 q [µm]에 대해 h'=h+q,b'=b−q는 같은 관측을 만든다. 두 원인의 분산을 알고 있다는 사전 가정이 추정을 안정화할 수 있으나 데이터 자체의 식별 문제를 해소하지는 않는다. 같은 물체에 대해 독립 기준 r을 관측하면

$$C_{\rm joint}=\begin{bmatrix}1&1\\1&0\end{bmatrix},\quad {\rm rank}(C_{\rm joint})=2.$$

이것은 해당 두 상태와 동시 참조 측정의 단순 유도 결과이다. 참조기 자체의 편향도 미지의 자유 상태로 추가하면 다시 관측 불가능해질 수 있다. 독립 교정과 불확도 관리가 필요하다. 특정 제품이 시간마다 다른 경우 h_k는 개별 제품/로트 모형으로 바꾸고 표준기는 불변 기준으로 별도 관리한다. 제어 연구에서 확인한 관측 가능성 개념의 근거: 위 Oliveira 등 2023 §3.2.

경사·거리·반사율 계수의 국소 식별성은 교정 설계행렬 J의 민감도로 검사한다(제안).

$$J_{ij}=\frac{\partial \mu_i}{\partial \beta_j},\quad
I=J^\mathsf T\Sigma^{-1}J.$$

μ_i는 i번째 교정 조건의 평균 편향 예측 µm, Σ는 관측 잔차 공분산 µm², J의 열은 해당 계수 단위에 따라 정규화한다. I가 랭크 부족 또는 극도로 불량 조건이면 자유 계수 수를 줄인다. 랭크 완전이 비선형 전역 식별이나 좋은 외삽을 보장하지는 않는다. condition number 허용값은 장비·실험 정확도에 맞게 사전 정의하며 보편 임곗값: not found.

실무 예: 거리 상승과 θ 상승을 늘 동시에 시행하면 두 영향의 분리가 어려울 수 있다. 같은 표준기를 독립적인 거리 이동과 각도 회전으로 반복하고 재질/반사 조건을 교차한다. AMS의 PCA 상관이 높은 센서 묶음도 독립 원인 라벨이 없으면 관측 가능성을 대신하지 못한다. 이 결론은 위 식의 논리적 적용이며 내부 AMS에 대한 실측 결과가 아니다.

### 3.4 통계적 상태의 업데이트: 정비 완료와 교정 관측은 다른 사건

제안: random walk 편향의 과정잡음 강도를 q_b [µm²/s]로 기록하면 확산형 근사에서 Var(w_b)=q_b Δt. Δt는 물리 시간 s. 스텝 길이가 바뀌어도 q_b를 틱별 분산으로 혼동하지 않는다. 같은 단차 표준기의 전후 레이저-참조 잔차로 b의 추정값을 갱신한다. 교정은 새로운 지식을 제공하는 것이며 물리 상태 b를 반드시 0으로 바꾸지는 않는다. 조정/청소/교체가 이루어졌을 때만 실제 상태 전이 g_b를 적용한다. 불완전 정비를 정책에 포함한 이웃 연구: Wei 등(2025), https://doi.org/10.1016/j.ress.2025.110896 . 그 논문은 광학 센서의 q_b나 청소 후 잔여 오차 분포를 제공하지 않는다.

정비 전후 같은 시리얼 기준기 잔차 e_j=y_j−r_j의 평균과 분산을 동시에 유지한다. 정비 후 평균은 같아도 분산이 바뀔 수 있고 반대도 가능하다. 2026년 법과학 사례와 연결하여 각각 별도의 검정/허용 범위를 둔다(§5.4).

## 4. (c) 이웃 산업에서 보고된 수치와 운전 범위: 가져올 수 있는 숫자와 없는 숫자

### 4.1 광학 현미경 및 ODS: 경사 시험의 실제 범위

TracOptic dimensional GPG, p.13 Table 2는 구면 사례에 대해 거친/매끈한 표면에서의 최대 측정 가능 경사를 제시한다. 아래는 그중 굵은 글씨로 표시된 **특성화 측정값**만 골라 비교한 것이다. 표의 다른 값에는 가정 기반 추정도 섞여 있으므로 관측 범위와 혼동하지 않았다.

| 기기/배율 | NA | 거친 표면 최대 경사(deg) | 매끈한 표면 최대 경사(deg) |
|---|---:|---:|---:|
| CM1 20× | 0.45 | 46.5 | 19 |
| FV1 20× | 0.40 | 80 | 19 |
| ODS1 | 0.50 | 65 | 25 |
| ODS2 | 0.50 | 65 | 25 |
| CSI1 20× | 0.40 | not found(해당 셀은 가정 기반) | 7 |

출처: https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf (Table 2 및 주석). 이 비교는 측정 가능 경사이며 단차의 높이 정확도, 각도 불확도 또는 표준기 교정 결과가 아니다. ODS1/2의 해당 모델을 레이저 삼각측량 장비와 동일하다고 판정할 근거: not found. 따라서 65°를 T101의 거친 표면 허용 경사로 자동 설정하면 안 된다.

PTB의 2024 roughness GPG §4.1은 서로 다른 표면의 θ_95와 공간 특성을 함께 사용한다. 예: ARS-c3 및 ARS-f2의 명목 Sa 290 nm 및 80 nm, θ_95 43° 및 41°, 자기상관 길이 3.6 µm 및 1 µm; AIR B40은 Sq 1063 nm, 자기상관 길이 40 µm, θ_95 14.1°. 이들은 거칠기 자료이며 레이저 스페클 상관길이와 동일하지 않다. https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/20IND07_Tracoptic_GPG4_MU_Roughness_v6.pdf (p.5, §4.1). 연구의 교정 불확도 목표 5 nm 역시 지정된 Sq 범위에 관한 것이므로 T101 높이 정확도 요구로 전용하지 않는다.

### 4.2 다른 광학 방식에서 잔차를 데이터로 학습한 실증

Gao, Li, Brand(2024), Metrology 4(3), 446–456은 단일 모드 광섬유 원통을 독립 MEMS-SPM으로 측정한 참조 형상과 CSI를 비교하고, 경사에 따른 잔차를 feed-forward neural network로 보정했다. Fig. 7은 NA=0.55 Mirau 대물렌즈 및 단일 은닉층 15 뉴런의 예를 보여 주고, Table 1은 반지름 비교를 제공한다. 출판사 공개 색인의 그림 설명과 표를 확인했으나 직접 본문 재접근은 429로 제한되었다. https://doi.org/10.3390/metrology4030027

| 원통 | MEMS-SPM 반지름 µm | CSI 반지름 µm | 보정 후 CSI 반지름 µm | 보정 전/후 기준 대비 부호 오차 µm(계산) |
|---|---:|---:|---:|---:|
| SM-Fiber 1 | 62.77 ± 0.05 | 64.13 ± 0.36 | 62.73 ± 0.28 | +1.36 / −0.04 |
| SM-Fiber 2 | 62.79 ± 0.05 | 64.63 ± 0.18 | 62.94 ± 0.17 | +1.84 / +0.15 |
| SM-Fiber 3 | 64.09 ± 0.05 | 65.78 ± 0.27 | 64.18 ± 0.22 | +1.69 / +0.09 |

원문 Table 1; ±는 표에 보고된 값 그대로이며 포함인자와 완전한 불확도 정의를 이 조회 범위에서 확정하지 못했다: not found. 보정 전후 차이는 본 보고서 계산. 반지름은 단차 높이가 아니며 CSI의 간섭 신호 원리는 레이저 삼각측량과 다르다. 이 수치와 학습한 가중치를 T101의 편향 계수로 사용하는 것은 금지한다. 원통별 독립 train/test 분리의 세부 원시자료 및 다중 경사 단차 데이터: not found.

전용 가능한 것은 **독립 참조 표면에서 경사별 잔차를 관찰하고 물리 기하 모델 뒤에 저차원 잔차 보정을 붙이는 절차**이다. T101의 초기 모델은 조건별 piecewise linear/interpolation을 우선한다. 신경망의 필요성은 동일 독립 홀드아웃에서 단순 모형 대비 개선이 입증될 때만 판단한다.

### 4.3 측량/법과학 스캐너: 반사율과 알고리즘의 영향을 교차 검증

NIST ADMS 프로젝트의 2024년 CMSC 발표 소개, Fig. 4: 서로 다른 반사율의 4개 원판을 기준면에 부착하고 원판 중심-배경 거리를 교정, 구형 fiducial로 CMM과 공통 위치를 정의한 시험물이다. 해당 TLS에서 60% 반사 표면은 교정 위치의 0.1 mm 이내였으나 99% 반사 표면은 약 5.5 mm 뒤에 있는 것으로 측정되었다. 명목 사양은 약 1 mm라고 소개한다. https://www.nist.gov/programs-projects/advanced-dimensional-measurement-systems

**조건부:** 높은 반사율이 항상 정확도를 개선하지 않는다는 특정 실험 사례이다. mm 단위의 TLS 거리 오차를 µm급 삼각측량의 반사율 계수로 회귀하지 않는다. 이 소개에 원판별 인증 높이, U/k, 경사 이력, 원시 관측 배열: not found. Fig. 4는 참조물이 존재하고 측정 결과가 공개 그림에 있다는 수준의 근거다.

Muralikrishnan, Lu, Gregg, Shilling, Czapla(2025), Sensors 25, 505는 측량/법과학 TLS의 평면 체크무늬 표적 중심 좌표가 기울기와 샘플링에 따라 바뀌는 현상을 구 중심과 비교했다. 짧은 거리용 TLS에서 5/10 m, 30/60 points per degree(ppd) 조건의 각도 관련 계통오차가 최대 0.5 mm; 장거리 TLS에서 28 ppd의 오차가 약 0.3–0.8 mm, 109 ppd에서는 0.3 mm 미만으로 보고되었다. https://www.nist.gov/publications/method-evaluate-orientation-dependent-errors-center-contrast-targets-used-terrestrial ; https://doi.org/10.3390/s25020505 . 이는 구 중심이 안정적이라는 참조 가정의 상대 시험이다. 추적성 있는 절대 단차 높이 편향 자료로 분류하지 않는다.

후속 Muralikrishnan, Shah, Gregg, Shilling, Lee, Czapla(2026), Measurement Science and Technology 37, 285002, 7월 13일 공개: TLS 3종, 알고리즘 4종(자체 3, 제조사 1), 거리 2개, 해상도 2개, 회전 자세 3개, TLS별 12 조건×10 반복=120 scans를 비교했다. 저자 지표 d(조건 간 중심 변화), s(조건 내 변화)는 길이 단위이며 일부 TLS의 제조사 알고리즘에서 d가 2 mm에 이르고 s는 0.3 또는 1.3 mm에 이르는 경우가 있었다. 자체 알고리즘이 A/B에서는 더 나았으나 C에서는 제조사 방식이 소폭 더 나았다고 보고한다. NIST 기관 초록에서 확인. https://www.nist.gov/publications/terrestrial-laser-scanners-and-contrast-targets-effect-algorithm-resolution-distance ; https://doi.org/10.1088/1361-6501/ae7f3c . 지표의 정확한 저자 계산식·원시표 위치는 이번 조회에서 not found; 아래 T101 지표는 별개로 정의한다.

T101에서 바로 적용할 점: 하나의 독립 기준물에 동일한 원시 스캔을 여러 알고리즘으로 처리하는 시험과 서로 다른 경로·노출에서 실제 재스캔하는 시험을 구분한다. 앞 시험은 알고리즘 효과, 뒤 시험은 획득+처리 효과를 추정한다. 각 반복의 원시 자료가 공유된다면 독립 반복으로 중복 계산하지 않는다. 각도·거리별 평균 편향 변화와 반복 분산을 별도 결과로 낸다.

### 4.4 보편 계수의 등록 판정

| 모수 또는 범위 | 출판 근거로 등록 가능한 것 | T101 대상 센서에 대한 판정 |
|---|---|---|
| 스테이지 각도 오차/U | 특정 거울-트래커 장치의 Table 1, https://doi.org/10.3390/s25061834 | 해당 실험 조건만. 대상 장치 U는 not found |
| 경사 측정 능력 | ODS/CM/FV/CSI의 표면별 Table 2, https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf | 시험 설계 참고. 대상 센서의 θ/φ envelope not found |
| 공간 응답 σ_x 및 W의 영향 | ITF 실험 설계, https://doi.org/10.1364/AO.444640 | 해당 공개 원시 데이터 및 수치, 대상 센서 σ_x not found |
| 경사/반사 잔차 β | CSI 원통 보정 및 TLS 반사 실험, https://doi.org/10.3390/metrology4030027 ; https://www.nist.gov/programs-projects/advanced-dimensional-measurement-systems | 센서별 수치 교정 필요. 레이저 삼각측량용 신규 β 보편 범위 not found |
| speckle σ, 상관 길이 | 기존 일반 조사에서 제시한 해당 물리식 유지 | 다른 방식의 roughness autocorrelation 길이를 복사 금지. 신규 범용 범위 not found |
| 드리프트 q_b, 정비 효과/기간 | 불완전 정비·부분 관측 방법론, https://doi.org/10.1016/j.ress.2025.110896 ; https://doi.org/10.1016/j.ejor.2023.05.022 | µm²/s, µm, s 단위 대상 실측값 not found |

운전 영역을 조건 벡터 x의 교정 집합 C로 정의하고, 각도를 범위 안이라고 판단하려면 해당 재질·거리·방위각·알고리즘 조합까지 확인한다. 단지 축별 최솟값과 최댓값의 직육면체 안에 들어간다는 이유만으로 검증한 조합이라고 판단하지 않는다. 보간 가능성, 표본 수 및 잔차 상한을 가진 셀/단체(simplex) 또는 명시적 whitelist를 선택하는 것은 본 보고서의 제안이다. 신호 포화, 필수 평탄부 손실, 이중 피크/반투명, 공간 응답 검증 밖의 폭, 교정 외 재질은 별도 실패 플래그를 반환한다. 근거: TracOptic GPG의 표면/접근성/특징 크기 선택, https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf ; Jain & Davies의 영향 인자, https://doi.org/10.1364/AO.444640 .

## 5. (d) 공개 참조 자료 조사: 다중 경사에서 무엇을 검증할 수 있고 무엇이 비어 있는가

### 5.1 후보별 자료 위치와 추적성

| 자료/저자·연도 | 공개 원시 표·그림 위치 및 관측 조건 | 기준값/불확도 | 적합성 판정 |
|---|---|---|---|
| Felgner 등 2022, Proc. SPIE 12137, 121370S, PTB sinusoidal chirp 표준 | PTB 2024 프로젝트 발표자료 slide 14에 파장 2.6–82.8 µm, 높이 50 nm–10 µm, 최대 경사 42° 소개; 대물렌즈 20× NA 0.6 예시 | 표준기 시리얼별 원시 교정 표/U: not found | 다양한 경사·공간 주파수의 형상 전달 시험 후보, 평탄부 단차 세트 아님. https://doi.org/10.1117/12.2621821 ; https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/20IND07_TracOptic_Presentation_Control_2024.pdf |
| TracOptic 2024 dimensional GPG | p.13 Table 2; §5.1 Figs. 5–6 구 표준; §5.2 원통 사례 | 표면별 검출 가능 경사 및 명목 구/원통 치수. 경사별 인증 단차 원시값/U: not found | 측정 가능 경사·접근성 설계. https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf |
| Jain & Davies 2022 Applied Optics | 실리콘 단차를 이용한 EinScan-Pro ITF 시연. 출판사 Figures 19개 표시이나 접근 제한 | 데이터 공개하지 않는다고 명시; 공개 단차값/U 및 그림별 데이터 not found | 방법 검증 참고, 공개 raw benchmark 아님. https://opg.optica.org/ao/abstract.cfm?uri=ao-61-14-4087 |
| Gao, Li, Brand 2024 Metrology | Figs. 3, 5–7, Table 1 (원통 및 각도 잔차, MEMS-SPM 비교) | 반지름/± 값 공개 색인, 포함인자와 별도 원시배열 not found | 동일 원리의 경사 잔차 보정 시험 예시; 단차 아님. https://doi.org/10.3390/metrology4030027 |
| NIST ADMS 2024, CMSC 발표 기관 소개 | Fig. 4, 4종 반사율의 기준면 위 원판 및 TLS 측정 | CMM 교정 위치 언급, 높이·각도별 U 및 전체 수치 not found | 표면별 차등 참조물 설계 가능. https://www.nist.gov/programs-projects/advanced-dimensional-measurement-systems |
| Muralikrishnan 등 2025, Sensors 25, 1834 | Table 1, §4 각도 교정 | U(k=2) 0.4–3 arcsec 범위, 방식별 조건 §2.2 참조 | 각도 축의 독립 교정. 단차 자체의 레이저 관측 아님. https://doi.org/10.3390/s25061834 |
| Muralikrishnan 등 2026, Meas. Sci. Technol. | NIST 초록에 반복 수와 교차 인자 공개; 원시 배열·정확한 저자 표 위치 not found | 구 중심 상대 기준; 추적성 단차 U not found | 검사 계획/처리 알고리즘 비교의 사례. https://doi.org/10.1088/1361-6501/ae7f3c |

PTB 발표자료의 chirp 수치는 프로젝트 발표 색인에서 확인한 것이며 독립 교정된 모든 위치의 표를 확보한 것이 아니다. 참고로 NIST SRM 2323의 인증 단차 높이와 불확도는 기존 조사에서 이미 확인되었으나, 여러 설치 경사에서의 레이저 원시 관측은 그 자료에 포함되지 않는다(기존 조사 참조). https://doi.org/10.6028/NIST.SP.260-249

**(d) 최종 답변: not found.** 다음을 동일 실험/동일 시리얼의 공개 자료에서 모두 만족한 세트는 발견하지 못했다: 몇 개 이상의 부호 있는 설치 경사, 독립 인증 법선 단차와 U/k, 각도 U/k, 실제 거리 이력, 독립 표면 반사 특성, 원시 레이저 관측과 검출 실패, 동일 ROI 정의, 알고리즘/스캔 계획, 반복·개입 라벨. 원통·chirp·단차·TLS의 수치를 행 단위로 결합해 가짜 공동 데이터 세트를 만들지 않는다. 판매 표준기와 공개 원시 데이터도 구분한다.

### 5.2 의료 진단과 통계: 불량으로 의심되는 제품만 독립 확인하면 생기는 문제

Kohn(2022), Journal of Clinical Epidemiology 145, 179–182는 저비용 진단 검사 양성인 사람이 더 많이 확정 검사를 받는 부분 검증 편향을 분석한다. 양성 전체 및 음성의 무작위 일부에 참조 검사를 시행하고 표본 비율을 반영하는 설계를 설명한다. https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://pubmed.ncbi.nlm.nih.gov/35124189/ . Arifin & Yusof(2022), Statistics in Medicine 41(9), 1709–1727은 이 문제의 보정 방법과 R 예제를 정리한다. https://doi.org/10.1002/sim.9311 . FDA의 2007 진단시험 통계 가이드 §4.1은 참조 기준을 적용하지 못한 대상에 대한 보정 및 참조가 없을 때 agreement와 accuracy를 구분하는 역사적 방법론이다(의료 규정이지 공장 적용 의무 아님). https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda

공장에 전용할 설계(제안): 레이저 판정 불량, 정상, 무효, 아예 검사하지 않은 제품을 모집단 층으로 정의한다. 각 층에서 독립 CMM/참조 검사에 들어갈 확률 π_i를 사전에 정하고 기록한다. 희소 불량은 전수 독립 확인할 수 있지만 정상·미검사에 대해서도 π_i>0을 유지한다. 검증 제외 기준을 사후에 바꾸지 않는다.

N개 생산 적격 제품의 독립 라벨 D_i=1(진짜 불량), S_i=1(출하), R_i=1(독립 참조 검사 수행)로 정의한다. D_i는 실제 관측되는 독립 기준값과 판정 규칙에 의해 정해지며, 잠재 참값과 기준기의 작은 오차는 별도 불확도로 관리한다. 다음은 사전 추출 확률을 사용하는 Horvitz–Thompson형 설계 추정의 유도 예이다.

$$\widehat{N}_{\rm bad}=\sum_{i=1}^N R_iD_i/\pi_i,\qquad
\widehat{N}_{\rm escape}=\sum_{i=1}^N R_iD_i S_i/\pi_i.$$

$$\widehat{\rm EscapeFraction}=\frac{\widehat N_{\rm escape}}{\sum_i S_i},\qquad
\widehat{\rm BadShipRate}=\frac{\widehat N_{\rm escape}}{\widehat N_{\rm bad}}.$$

두 분모는 각각 전체 출하 수, 추정 전체 불량 수. 분자와 분모는 제품 개수의 추정치, 비율은 무차원. π_i=P(R_i=1|설계층, 선정 시 알려진 정보), R_i=0에서는 D_i를 0으로 저장하는 것이 아니라 항을 미관측으로 취급한다. 주어진 고정 모집단에서 독립 참조가 실제 라벨을 관측하며 알려진 확률 설계를 지키면 E[R_i/π_i]=1이므로 합계의 설계 불편성이 성립한다. 두 추정 합계의 비율은 유한 표본에서 정확히 불편이라는 보장은 없다. 층화·클러스터링을 반영한 불확도 추정이 필요하다. 분모 0은 undefined.

예시(합성 산술, 문헌 측정값 아님): 1000개 생산, 레이저 정상 판정 900개 중 90개를 무작위 확인해 3개가 진짜 불량, 레이저 불량 판정 100개를 모두 확인해 70개가 진짜 불량이라고 가정한다. 정상 판정 제품의 π=0.1, 불량 판정은 π=1. 정상 판정 제품에서 추정되는 불량 수=30개, 총 불량 추정=100개. 정상 전량 출하라고 가정하면 추정 escape fraction=30/900≈3.33%, 전체 진짜 불량 중 출하 비율은 30/100=30%. 독립 확인한 불량 판정 제품만 보고하면 이 문제를 발견할 수 없다. 실제 검증 표본 비율과 불량률은 not found.

이 방법은 설계 확률이 알려지고 각 층의 참조 관측 가능성이 양수일 때 적용한다. 반사 때문에 레이저가 검출하지 못한 모든 제품을 참조 검사에서도 제외하거나 π=0으로 하면 일반적으로 이 방법만으로 식별할 수 없다. 레이저가 실패하는 조건에서 오히려 참조 검사 표본을 확보해야 한다. 참조값 자체가 불확실해 제품 공차 경계와 겹치는 경우에는 미확정 라벨/민감도 분석을 별도로 처리한다. Cochrane Handbook for DTA, 2023, Chapter 8도 참조 검증 누락과 무작위 부분 검증을 다룬다. https://training.cochrane.org/handbook-diagnostic-test-accuracy/current/8-assessing-risk-bias

### 5.3 이웃 분야의 검증 기준: 합격과 불합격 사이의 보류

FDA 2023년 의료기기 계산모델 신뢰성 최종 가이드는 물리 기반/기전 기반 계산 모델에 위험 기반 credibility 평가를 권고한다. 단독 AI/ML 모델에 관한 규제 요건을 T101에 그대로 옮기지 않는다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated

Shao, Hightower, Schindel(2022), Manufacturing Letters, NIST 논문은 제조 디지털 트윈의 수명주기에 VVUQ가 필요하다는 접근을 제시한다. https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing . Srinivasan(2026), NIST AMS 100-85는 계산 모델과 실측 계측의 불확도 방법을 연결하고 모델 영향도와 의사결정 결과에 따른 위험 기반 검증을 논한다. https://doi.org/10.6028/NIST.AMS.100-85 . 2026년 보고서는 NIST 공개 서지/초록 확인 범위에 한정한다.

전용(제안): T101의 용도를 UI 시각화, 검사계획 비교, 실제 제품 합격 판정 및 정비 권고로 분리한다. 화면상 그럴듯함과 실제 판정에서 요구하는 신뢰성은 같은 기준이 아니다. 제품의 합격 여부나 정비를 좌우하는 용도에는 독립 참조 시험과 모델 불확도를 더 엄격히 관리한다. 모델 오차, 기준기 불확도, 실제 생산 효과 불확도를 분리하여 어느 한 항목에서 불확도가 큰 경우 inconclusive를 반환한다. 위 규제·표준의 준수 인증을 주장하지 않는다.

### 5.4 법과학의 정밀도 변화 검증: 평균 오차와 반복성의 분리

Gregg, Muralikrishnan, Shilling(2026), Journal of Forensic Sciences 71(2), 1023–1031, https://doi.org/10.1111/1556-4029.70256 ; https://onlinelibrary.wiley.com/doi/full/10.1111/1556-4029.70256 . 공개 본문 §4 및 §6은 기준 시점과 재검사 시점의 TLS 구면 좌표 잔차의 공분산 행렬을 비교하는 Robust Omnibus Test(Levene 검정의 다변량 유사)를 다룬다. 2020과 2025 사이 제조사 교정을 받지 않은 TLS 예제에서 검정 통계량 8.75, p<0.0001을 보고하고 α=0.01에서 정밀도 변화로 판정했다. 공분산의 두 각도 단위는 arcsec, 거리 단위는 mm로 섞여 있으므로 원시 수치 비교에 단위 주의가 필요하다. 아래는 논문의 거리 방향 대각성분만 발췌한 것으로, 표준편차는 본 보고서 계산이다.

| 시점 | 거리 잔차 분산 mm² | 거리 표준편차 mm(계산) |
|---|---:|---:|
| 2020 | 0.004 | 0.0632 |
| 2025 | 0.01 | 0.100 |

원문 두 공분산 행렬, https://onlinelibrary.wiley.com/doi/10.1111/1556-4029.70256 . 변화 검출이지 실제 단차 정확도 개선이나 교정 후 유지보수 성공의 증거가 아니다. 2026년 9월 NIST 프로젝트 설명은 해당 법과학 표준을 개발 중으로, 2027년 초 완료를 기대한다고 밝힌다. https://www.nist.gov/programs-projects/terrestrial-laser-scanner-performance-evaluation-and-documentary-standard-forensic . 발행 완료 표준으로 인용하지 않는다.

T101 전용: 같은 안정 표준기로 기계적/광학적 조정 전후의 평균 단차 편향 b와 반복 표준편차 s를 별도로 산출한다. 통계적으로 유의한 변화와 실무적으로 큰 변화는 다른 판정이다. 두 조건의 차이가 유의하지 않다는 이유만으로 등가라고 선언하지 않는다.

$$\bar e_j=\frac1{n_j}\sum_{i=1}^{n_j}e_{ji},\quad
s_j^2=\frac1{n_j-1}\sum_{i=1}^{n_j}(e_{ji}-\bar e_j)^2,\quad
\Delta b=\bar e_{\rm after}-\bar e_{\rm before}.$$

e는 µm, 분산은 µm², n_j는 조건 j의 유효 독립 반복 수(최소 2에서 분산 계산). 반복 세션을 군집으로 다루고 전체 시도 수, 무효 수를 별도 보고한다. 사전에 정한 동등성 범위 ε_b[µm], 분산비 허용 상한 R_s>0에 대해 Δb의 신뢰구간 및 s_after²/s_before²의 신뢰구간을 평가하는 별도 계약을 제안한다. 실제 ε_b, R_s, 교정 주기: not found. 변화 검정에서 p값만으로 합격을 주지 않으며 새 기준기의 독립 정확도도 다시 확인한다.

## 6. (e) 독립 홀드아웃: 교정·검출·검사 계획·정비를 함께 시험하되 서로 혼동하지 않는다

### 6.1 데이터 분리와 개입의 식별

기존 일반 조사에서 제안한 거리/각도 스캔 계약을 유지하면서, 아래는 이웃 분야 관점의 추가 검증이다. 특히 의료 부분 검증과 제어의 관측 가능성을 한 시험에 연결한다. 참조 관측은 비용이 큰 독립 결과 측정이지 정책에 무제한으로 제공되는 oracle이 아니다.

| 단계 | 입력 자료(제안) | 모델이 접근 가능한 것 | 결과·참조 |
|---|---|---|---|
| Train | 별도 serial A의 여러 거리/경사/표면 스캔, 독립 교정 | 참조 및 레이저 전체 | 모수 피팅 |
| Calibrate | 신규 세션과 serial B, 독립 경사/거리 조합 | 동결한 모델의 오차 점수 | 불확도/보류 임계값 선택 |
| Test | 모델·검사 정책을 동결한 뒤 신규 serial C/D 및 날짜, 미공개 독립 관측 | 조건·명목 치수·계획한 개입 정보, 정책에 허용된 실시간 센서값만 | 독립 참조값과 실제 레이저값을 평가 담당자가 봉인, 마지막에 개봉 |
| Policy test | 새 제품군, 환경과 생산계획의 독립 블록 | 정책이 스스로 선택한 검사 신호와 정비 라벨, 비용/점유 정보 | 모든 시도의 상태 및 무작위 독립 audit; 제품 실제 품질과 자원 결과 |

한 serial의 인접 프로파일 또는 한 번의 스캔으로 얻은 반복 점들을 무작위 행 분할하면 독립 센서/제품/세션으로의 일반화 검증이 아니다. 세션 단위 분할은 본 보고서 제안이며 통계적 교환 가능성 문제 및 블라인드 참조 판단 근거: Barber 등(2023), https://doi.org/10.1214/23-AOS2276 ; FDA 진단 평가 가이드, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

### 6.2 신규 held-out 입력 이력: 교차 개입/음성 대조 포함

다음 수치는 실제 공개 실험값이 아닌 **사전등록 예시**이다. 기존 문서의 80 mm급 장비 및 ±50 µm 제품 공차 가정을 그대로 강제하지 않고 대상 장비 선택 후 d0, δd, θ*를 확정한다. θ*는 양·음 모두 해당 장비에서 교정 가능한 경사, δd는 동일 교정 범위 안의 거리 오프셋이다. 실제 d0, δd, θ*의 수치와 장비 시리얼: not found. 검증 파일은 결과 개봉 전에 실제 값으로 채워야 한다.

기준기의 명목 H=1000 µm는 예시 입력, 독립 교정된 실제 H_ref 및 U_ref는 평가 파일에 봉인. r_j는 동일 measurand의 별도 CMM 또는 적합한 참조 계측 관측. 모든 스캔에 실제 pose/d/각도, R 또는 표면 분류, 속도·노출·필터, 알고리즘 버전, 샘플/무효 상태 기록.

| 이벤트 순서 t (검사 인덱스, 실제 시간 s는 로그) | 명령/개입 | 예측 관측 및 불변 상태 |
|---:|---|---|
| 0 | serial C, d0, θ=0, 기본 알고리즘 A0; 기준 관측 | 기준 조건의 b, s, 유효률, 실제 H는 그대로 |
| 1 | d0+δd, θ=0 | 거리만 바뀐 관측; 장비 위치 보정 기록 |
| 2 | d0+δd, +θ*, 실제 d 독립 확인 | 거리와 경사의 교차조건 관측 |
| 3 | d0−δd, −θ*, 반대 스캔 방향 | 방향과 거리 변화, 가림·무효 포함 |
| 4 | t=0으로 복귀, 같은 원시 스캔에 A1 적용 | A1−A0 알고리즘 효과. 물리 참 단차와 획득 원시 신호 불변 |
| 5 | 센서 정비 없는 sham: 같은 대기·재장착 절차 | 시간/재장착·드리프트 변화, 정비 효과의 음성 대조 |
| 6 | 독립 센서 청소/조정/교체 중 하나(종류 사전 지정) | 정비 시작/완료의 자원 점유 s, 전후 b와 s 변화 예측 |
| 7 | t=0,2,3 조건 재측정; 전후 참조 독립 관측 | 조건별 Δb 및 변화된 관측 분산, H의 불변성 확인 |
| 8 | serial D의 다른 인증 단차로 물체 변경, 센서 설정 동결 | 실제 H 변화의 양성 대조, 센서 정비 효과와 분리 |
| 9 | 생산 블록에서 검사 빈도 또는 경로만 변경 | 진짜 제품 품질을 직접 바꾸지 않는 관측 개입. 공정 피드백을 한다면 그 후의 인과 효과는 별도 평가 |
| 10 | 같은 생산 계획/시드에서 기준정책과 후보정책 비교, 독립 audit | 출하 불량/오판/미검사 및 정비·검사 점유, 양품 처리량 |

이것은 시간 순서의 한 예시로 완전한 실험은 아님. 각 입력 조합의 순서 효과를 없애려면 안전한 범위 내 거리·경사 스캔 순서를 세션별 무작위화/균형화하고, 정비/sham을 복수 장치 또는 독립 시기 블록으로 배치한다. 정비가 비가역이면 같은 장비에 교차 실험을 무작위로 반복하는 것이 부적절할 수 있다. 병렬 장치·시기별 대조 또는 사전에 정의된 matched block을 선택하고 잔여 교란을 표시한다. 실제 개입 소요시간, 개입 효과 데이터와 실험 실행 결과: not found.

인과 비교의 예(제안): 정비 처리군 M과 시간/재장착 대조군 C에 대해 동일 참조물의 잔차 평균으로

$$\widehat{\Delta}_{\rm net}=(\bar e_{M,post}-\bar e_{M,pre})-(\bar e_{C,post}-\bar e_{C,pre}).$$

단위 µm. 이는 차분의 차분 형태의 정의이다. 무작위 대조 또는 비교 가능한 배경 변화 등 적절한 식별 가정이 필요하며, 단일 시계열 전후 차이만으로 정비가 원인이라고 선언할 수 없다. 동일 대상의 독립 참조값이 바뀌었으면 반드시 이를 반영한다. 표준기/검사조건을 맞춘 설계의 근거: https://doi.org/10.1111/1556-4029.70256 ; https://doi.org/10.1016/B978-0-443-15274-0.50274-2 . 이 수식 자체는 본 보고서 제안이다.

### 6.3 예측 변수, 단위, 분모

| 지표 | 사전에 예측/동결할 값과 채점 |
|---|---|
| 조건별 편향 | μ_i=E[y−r \| A=1,x_i], 단위 µm. 유효 반복의 평균 잔차와 비교 |
| 반복성 | s_i 또는 covariance; 단위 µm 또는 µm²; 독립 세션 구분 |
| 공간 전달 | 고정 W 조건별 G_H(무차원), O_edge(µm), w_10–90(mm), 유효 ROI 크기/조건 |
| 무효율 | 전체 시도 N_attempted를 분모로 N_invalid/N_attempted; 미검사 제품과 구분 |
| 정비 개입 | Δb[µm], Δs[µm], 실제 정비 시작–완료 시간 [s], 재검증 완료 시점 |
| 검사 계획 개입 | 대상 제품 수 N_eligible 대비 시도·유효 검사 수, 검사기 점유 s, audit 선정확률 |
| 생산 결과 | 독립 참조를 이용한 실제 불량 출하 및 양품 출하량, 생산계획 시간당 수량, 비용 |

조건 평균 오차의 비교는 예측값과 평가용 실제 조건 평균의 차이 r_i=μ_pred,i−μ_obs,i [µm]로 정의하고 필수 조건 셀을 사전 고정한다.

$$RMSE=\sqrt{N_c^{-1}\sum_{i=1}^{N_c}r_i^2},\quad E_{\max}=\max_i|r_i|.$$

N_c는 유효 조건 셀 수. 원래 N_planned 조건과 탈락 사유를 동시에 기록해 RMSE의 분모가 바뀐 사실을 숨기지 않는다. 입력 히스토리가 없는 공개 그림으로 동적 검증을 대체하지 않는다. 유효 관측이 없으면 평균 편향을 0으로 기록하는 대신 undefined, 필수 조건 누락은 inconclusive 또는 사전 실패 규칙 적용.

### 6.4 결과를 열기 전 허용 오차의 선정: 공차, 기준기 불확도, 위험을 분리

아래 계약은 설계 예시이며 제조 표준의 수치 요구사항이 아니다. 실제 도면 공차 [L,U] µm와 소비자/생산자의 오판 비용, 실제 측정 U_ref가 확보되기 전에 수치를 확정할 수 없다: not found.

용도 공차의 반폭 A=(U−L)/2. 계측 모델의 평균 편향 예측 오차 예산 T_b=fA, f는 책임자가 사전 승인한 무차원 할당 비율. 예를 들어 A=50 µm, f=0.2이면 T_b=10 µm(예시 계산). 단차의 용도가 불량 출하 판단이면 오차의 평균뿐 아니라 꼬리 위험도 별도 한도를 정한다. 기본 계약은 모델 오차 예산과 참조/평균 잔차 불확도에 대한 예산을 분리한다.

$$u_{r,i}^2=u_{\rm pred,i}^2+u_{\rm obs,i}^2-2\operatorname{Cov}(\mu_{\rm pred,i},\mu_{\rm obs,i}),\quad U_{r,i}=k_{\rm cov}u_{r,i}.$$

u_obs에는 적절한 기준기 성분과 조건 평균의 반복성/공분산을 포함한다. 단위 µm, 공분산 µm². 동일 기준기 공통 성분의 중복 계상 금지. 결합 분산식은 수학적 항등식이며 U의 포함인자는 해당 분포/포함 확률에 따라 선택한다. 전파 방식과 위험 기반 검증 논의의 근거: https://doi.org/10.6028/NIST.AMS.100-85 ; 기존 일반 조사에서 사용한 https://doi.org/10.59161/JCGM100-2008E .

| 계약 항목(예시) | 결과 개봉 전의 판정 규칙 |
|---|---|
| 평균 편향 | 모든 필수 셀에서 abs(r_i)+U_r,i ≤ T_b |
| 불확도 능력 | 예시 U_r,i≤T_b/2; 과도한 경우 합격 대신 inconclusive |
| 정비 효과 예측 | abs(Δb_pred−Δb_obs)+U_Δ≤T_Δ, 별도로 실무 효과 최소 크기와 방향 평가; T_Δ 사전 지정 |
| 검출·유효성 | 예상 유효확률과 실제 비율 차이가 사전 p-margin 안, 독립 세션의 신뢰구간을 포함해 판단. 필수 ROI 누락 금지 |
| 제품 안전/품질 위험 | 참 불량 출하 위험의 상한을 사업 책임자가 합의; 미검사 및 무효 결과를 포함하는 규칙 |
| 생산 영향 | 동일 계획 시간의 양품 출하량·비용·자원 점유 차이 보고. 품질 효과와 경제 효과를 따로 합격 표시 |
| 표본 수 | 교정 세션에서 얻은 분산 및 목표 신뢰구간 폭으로 정하고 독립 시험 전 잠금; 분모 불충분하면 inconclusive |

독립 정규 반복의 단순 근사에서 평균 차이의 반폭 δ [µm]를 목표로 하면 n≈(z_{1−α/2} s/δ)^2, z는 정규 분위수, n은 반복 수(올림). 실제 상관된 스페클/세션에서는 유효 표본 수 또는 블록 기반 계획이 필요하며 위 계산만으로 충분하지 않다. 실제 독립 세션 분산과 필요 n: not found. 한 세션의 수천 점이 수천 독립 표준기 실험인 것은 아니다.

### 6.5 ML의 conformal prediction 및 risk control: 보류 정책에만 조건부 채택

Angelopoulos 등(2024), ICLR, Conformal Risk Control은 교환 가능한 손실 함수의 열, 유계 및 단조 손실 등의 가정에서 보정된 파라미터의 기대 손실을 통제한다(Theorem 1, §2.1). https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf ; https://arxiv.org/abs/2208.02814 . 원문 theorem 화면도 확인했다.

단순한 split conformal 예로 보정 세션에서 실제 레이저 관측의 모델 예측 오차 점수 s_i=|y_i−μ(x_i)| [µm]를 구성하고 n개 점수의 순서통계량 k=ceil((n+1)(1−α))를 쓸 수 있다. k>n이면 q=∞, 그 외 q=s_(k). 이 q를 사용한 구간 [μ−q,μ+q]는 교환 가능한 새 관측에 대한 주변적 coverage를 목표로 한다. 이 구간이 참 단차의 불확도인지, 레이저 관측의 예측구간인지는 점수 정의에 달려 있다. 참 단차에 대한 구간을 원하면 독립 참조 높이와 보정 추정값의 차이를 별도 점수로 구성한다. 참조 측정 오차를 무시하여 잠재 참값에 대한 보장이라고 부르지 않는다.

위험 통제의 전용 예(제안): λ[µm]가 커질수록 합격 영역을 좁혀 보류/재검사를 늘린다고 정의한다. 공차 [L,U] 안쪽으로 λ만큼 좁힌 구간을 레이저 보정값에 적용하고, 무효 결과는 합격시키지 않는다. 독립 기준의 불량 라벨 D_i, 후보 합격 A_i(λ)를 사용한다.

$$\ell_i(\lambda)=D_i A_i(\lambda)\in[0,1],\quad
\widehat R_n(\lambda)=\frac1n\sum_i\ell_i(\lambda),$$

$$\widehat\lambda=\inf\left\{\lambda:\frac{n}{n+1}\widehat R_n(\lambda)+\frac{B}{n+1}\le\alpha\right\},\quad B=1.$$

모든 경우를 보류하는 최대 λ에서 손실이 0이 되도록 설계하며, 조건을 만족하는 λ가 없으면 그 최대 보류값을 사용하는 규칙을 둔다. 이 경우 원문 단조성·유계성·교환가능성 가정 아래 E[ℓ_new(λ̂)]≤α라는 기대 위험을 목표로 한다. 단위는 확률/제품이며 모집단 분모는 모든 해당 제품이다. 이는 **출하된 제품 중 불량 비율**이나 **진짜 불량 중 출하 확률**을 직접 보장하지 않는다. 해당 분모에 대한 위험을 목표로 한다면 별도 손실과 검증 구조가 필요하다. 교정용 제품에 독립 라벨이 없는 경우 이 손실의 관측 자체가 편향될 수 있어 §5.2 설계와 별도 정합성 검토가 필요하다. 복잡한 가중 표본 추출/시계열에 원문의 단순 공식을 무조건 적용하지 않는다.

Barber 등(2023), Annals of Statistics 51(2), 816–845는 시간 드리프트/비대칭 모델 때문에 교환가능성이 깨질 때 가중 분위수 및 무작위화로 coverage 손실을 완화하는 방법과 조건을 제시한다. https://doi.org/10.1214/23-AOS2276 ; https://arxiv.org/abs/2202.13415 . 따라서 새로운 표면/센서/정비 이후에는 기존 보정분포가 유지된다고 가정하지 않으며, 세션 그룹별 결과를 평가하고 재교정 여부를 판단한다. OOD에서 정확성 보장, 모든 개별 경사에서 조건부 95% 보장, 대상 센서에 필요한 conformal 표본 수: not found.

권고: P0에서는 일반 교정표+명시적 불확도·보류 상태만 구현. P1에서 독립 세션이 충분할 때 conformal 구간/위험 통제를 단순 기준과 비교한다. ML의 학습 가중치가 광학의 물리 계수나 추적성 있는 성적서를 대체하지 않도록 한다.

## 7. 운영연구와 경제학: 관측의 가치와 정비의 생산능력 소비를 한 상태에서 비교

### 7.1 부분 관측 의사결정(POMDP) 관점

Deep, Zhou, Veeramani, Chen(2023), European Journal of Operational Research 311(2), 533–544는 시간 의존 조건 모니터링 신호의 emission 모델을 포함한 부분 관측 정비를 제시하고 실제 배터리 자료를 사용한 사례를 보고한다. https://doi.org/10.1016/j.ejor.2023.05.022 . Zhang, Liao, Shen, Ma(2024), Reliability Engineering & System Safety 246, 110057은 유한기간과 환경 의존 검사오류를 다룬다. https://doi.org/10.1016/j.ress.2024.110057 . Ait El Cadi 등(2024), Journal of Manufacturing Systems 77, 848–858은 고장 및 불완전 검사와 함께 생산·정비·품질 정책을 모델화한다. https://doi.org/10.1016/j.jmsy.2024.10.020 . 위 Elsevier 연구는 초록/공개 색인 확인에 한정되며 상세 알고리즘 및 성능 계수는 인용하지 않는다.

T101에 대한 최소 belief 모델(제안): 숨은 상태를 x=(제품 품질/공정 건강, 센서 편향 등급, 센서 잡음·유효성 등급, 정비 상태)로 구성. 각 등급의 µm 범위는 대상 센서 교정으로 정의하고 자의적 물리 계수를 검증값으로 쓰지 않는다. 현재 숨은 상태가 어떤 값인지를 정책은 직접 볼 수 없고, 검증자가 참조로 확인한다.

$$b_{k+1}(x')=\frac{O_{k+1}(y_{k+1}|x',a_k)\sum_x P_k(x'|x,a_k)b_k(x)}
{\sum_{\tilde x} O_{k+1}(y_{k+1}|\tilde x,a_k)\sum_x P_k(\tilde x|x,a_k)b_k(x)}.$$

여기 b_k는 잠재상태에 대한 확률분포(앞 절의 µm 단위 편향 b와 별개 표기), P는 상태 전이확률, O는 관측 확률 또는 연속밀도. y는 레이저 신호·유효 플래그·참조 관측 등의 관측; a는 검사/보류/조정/정비 등 레버. 연속 y에 대한 likelihood는 해당 단위의 밀도이며 정규화되어 확률을 이룬다. 관측이 없을 때는 설계상 누락인지 상태 의존 미검출인지를 구분한다. 상태 의존 미검출은 별도의 관측값으로 업데이트하고 단순 무시하지 않는다.

$$V_k(b,r)=\min_{a\in\mathcal A(r)}\{E[c_k(X,a,r)|b]+E[V_{k+1}(b',r')|b,a,r]\},\quad V_K=\Phi(b,r).$$

r은 생산/검사 자원 가용성과 대기열·잔여 정비시간. c_k와 V는 비용 단위, Φ는 기간 말 미해결 문제나 WIP/실제 의사결정의 잔존비용을 처리하는 사전등록 terminal cost. 만약 정비가 다수 틱을 차지하면 시작과 완료가 분리된 상태전이 또는 duration 모델이 필요하다. 상태별 q, 전이행렬, 검출 확률, 기간 말 비용계수: not found. 원문들이 T101 방정식을 직접 검증한 것이 아니라 부분 관측·시간 의존·유한기간을 전용한 설계다.

관측 가능성(§3.3)을 해결하지 않고 복잡한 POMDP를 붙이는 것은 추천하지 않는다. 물리 모형이 검증되지 않으면 O의 오류가 belief 및 정책에 전파된다. 정확한 POMDP 최적해는 처음부터 요구하지 않고 검증 가능한 소수 정책을 비교한다.

### 7.2 정보 가치로 기준기 검사 또는 추가 측정을 선택

Akcay(2022), EJOR 298(2), 510–525는 불완전 경보를 정기 검사와 결합하고 확률 동적계획으로 검사 스케줄을 최적화한다. 특정 수치 실험에서 예측 경보가 충분히 정확할 때 비용률 최대 44% 감소를 보고한다. 이는 논문 내 설정의 수치실험이며 실제 T101 비용 감소 예측이나 보증이 아니다. https://www.sciencedirect.com/science/article/pii/S0377221721004793 ; https://doi.org/10.1016/j.ejor.2021.05.051 .

T101에서 정보가 있는 경우와 없는 경우의 최소 손실 차이를 다음과 같이 정의한다(경제학적 의사결정 유도, 제안).

$$VOI(b)=\min_a E[L(X,a)|b]-E_{Y_{\rm ref}|b}\big[\min_a E[L(X,a)|b,Y_{\rm ref}]\big].$$

L은 공통 기간의 비용 또는 기대 손실, a는 참조 결과 이후 가능한 행위; VOI는 같은 화폐 단위. 관측 전후 가능한 행위집합이 같고 관측을 무시할 수도 있으며 정보가 무료인 정적 비교의 경우 VOI≥0은 min과 기댓값의 관계로 유도된다. 실제 참조 검사는 비용과 시간이 있으므로

$$NetVOI=VOI-C_{\rm ref}-C_{\rm capacity}-C_{\rm delay}.$$

C_ref는 독립 검사의 직접비용, C_capacity는 공유 자원에 미치는 기회비용, C_delay는 지연 위험 비용. 중복 회계 금지. 시간에 따라 제품 상태·행위집합이 바뀌면 위 정적 식 대신 유한기간 동적 모델로 계산해야 한다. 정보 가치가 양수여도 안전/품질 강제 제약을 위반하는 정책은 허용하지 않는다.

예시(합성, 실제 비용계수 아님): 불량 출하 손실 100 cost units, 양품 폐기 손실 10 cost units, 현재 불량 확률 p=0.2. 출하 기대손실 20, 폐기 기대손실 8이므로 검사 없을 때 최소 8. 완전 참조가 즉시·무비용으로 가능하고 모든 올바른 행위의 손실을 0으로 두면 VOI=8. 기준 검사 및 점유 비용이 3+2라면 순가치 3; 3+6이라면 −1. 실제 참조는 완전하지 않고 대기·후속 행위가 있으므로 이 예시는 상한 성격의 산술이다. 비용과 확률의 실제값 not found.

이와 같이 검사 계획은 빈도 증가 자체로 평가하지 않고, 추가 검사로 바뀔 수 있는 결정과 참조 품질, 실제 자원 가용성의 효과를 함께 평가한다. 불량의 사전 확률이 높은 제품만 audit하면 모델 검증에 편향이 생기므로 운영용 추가 검사와 실험용 무작위 audit를 별도 자원 예산으로 관리한다.

### 7.3 생산 정책 비용: 생산능력의 직접·간접 소비

Rivera-Gómez 등(2021), Journal of Manufacturing Systems 60, 585–607는 점진 열화와 품질 제약 하에 생산/표본검사/정비를 통합하는 수리모형을 제시한다. https://doi.org/10.1016/j.jmsy.2021.07.018 . 2025 Wei 등은 불완전 정비와 동적 검사를 복합 제조 시스템 모델에 포함한다. https://doi.org/10.1016/j.ress.2025.110896 . 두 논문의 추정 최적 주기 및 수치 비용은 대상 시스템에 전용하지 않는다.

아래는 T101의 자원·비용 정의 제안이다. 생산 자원 j의 정상 가용 예정시간 T_j [s]와 tick Δt [s]가 있고, 실제 실행 가능 a_j,k∈{0,1}이면

$$T_{{\rm lost},j}=\sum_{k\in scheduled}(1-a_{j,k})\Delta t,\quad
U_{{\rm productive},j}=\frac{\sum_{k\in scheduled}1_{j\ {\rm processing},k}\Delta t}{T_j}.$$

동시 발생한 불가용 원인은 같은 자원에서 시간 중복 차감하지 않고 원인 라벨과 합집합 시간을 각각 남긴다. 오프라인 CMM 점유가 실제 생산기를 차단하는지, 버퍼 또는 병렬 장비가 있는지에 따라 생산 손실이 다르다. 생산량 단위는 실제 완성 수량 또는 출하량으로 구별하며, 정비 시간이 길어진 만큼 기계당 정격률로 무조건 생산 손실을 계산하지 않는다. 병목 영향은 동일 조건의 what-if 결과로 계산한다.

$$J_\pi=E[C_{\rm inspect}+C_{\rm maint}+C_{\rm scrap/rework}
+C_{\rm badship}+C_{\rm delay/lostoutput}+C_{\rm terminal}].$$

모든 비용은 동일 기간 및 단위. 실제 생산 감소를 lostoutput에 포함했다면 같은 손실을 maint 시간당 기회비용으로 다시 합산하지 않는다. 품질/안전 한도를 비용에 묻어버리지 말고 별도 제약으로 둔다. 예를 들어 P(불량 출하)≤α_Q 등의 모집단과 분모를 명시한다. 실제 장비별 생산률·정비시간·비용계수·위험 한도: not found.

권고: 기준판과 후보판을 동일한 외생 제품/수요/환경 시드 및 계획 기간에서 비교하되, 센서 난수와 감사 선정 난수는 별도 스트림으로 관리한다. 참값을 아는 평가자를 정책에게 노출하지 않는다. 짝 차이 ΔJ_i=J_new,i−J_base,i, 단위 cost units; 양품 출하량 차이 ΔQ_i=Q_new,i−Q_base,i, 단위 제품 수. 평균 및 독립 seed/block 단위 불확도를 함께 보고한다. 평균 경제성과 안전 규칙 위반 여부를 분리한다. 시뮬레이션의 합성 참값은 구현 검증 및 정책 비교에 유용하지만 독립 실물 정확도를 대신하지 않는다. 방법론 근거: 위 OR 연구 및 NIST VVUQ https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing .

## 8. 공통 엔진/AMS 라이브러리 구현에서 새로 추가할 계약

### 8.1 최소 단위 모형과 상태 분리

기존의 기하+편향+잡음+가림 모델을 뒤엎지 않는다. 추가할 구조는 세 층이다.

1. Physics/observation: CAD 참조 표면, 실제 pose, 관측 가능 영역, 조건별 공간 응답·잔차. 기하 가림은 확정 규칙, 광학 신호 및 조건별 검출 실패는 경험적 관측모형. 검출 불가와 모형 지원 불가는 구별한다.
2. Inference/identifiability: 실제 공정 상태와 센서 상태의 관측 가능성 체크, 독립 참조의 likelihood, 검증하지 않은 파라미터의 자유 추정 제한. 실제 관측에 맞추기 위해 참조 단차를 바꾸는 금지 규칙.
3. Inspection/decision: 관측 시도와 감사 추출 계획, 보류·재검사·정비 개입, 생산 자원 점유, 참값 기준 위험 및 정보 가치. 평가자와 정책의 정보 집합 분리.

이 구조는 본 보고서의 제안이다. 기반 방법: https://doi.org/10.1364/AO.444640 ; https://doi.org/10.1016/B978-0-443-15274-0.50274-2 ; https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://doi.org/10.1016/j.ejor.2023.05.022 .

| 새 레코드/필드(제안) | 필요한 데이터와 실패 처리 |
|---|---|
| CalibrationDomain | sensor_serial, firmware, material_class, wavelength, d_range, signed_theta/phi, feature_width, scan_algorithm, paired condition IDs, n_independent, support_mask, reference_u/covariance, source_url |
| SpatialResponse | edge artifact serial, independent profile URI, dx, scan_direction, valid mask, w_10_90, gain_vs_width, ITF bins, estimator version, uncertainty, LSI assumption verdict |
| Identifiability | parameter list, unit scaling, design matrix/method, rank/conditioning, fixed versus estimated flags, reference channels, unsupported reasons |
| AuditSelection | eligible_product_id, index_result, assigned stratum, inclusion probability, random draw ID, selected flag, reference outcome/time, unverified reason |
| Intervention | target_type sensor/process/inspection, action, actual start/end/verification time, sham/control block, before/after reference IDs, consumed resources, state changes |
| FrozenValidation | model_hash, split by serial/session/material, versioned input history, tolerance hash, unblind timestamp, all planned cells and invalid counts, conditional metrics, aggregate metrics |
| PolicyScore | allowed observation channels, external seed, inspection/maintenance resource time, estimated population quality and coverage, cost/throughput pairs, terminal cost and uncertainty |

필수 출력 상태: calibrated, interpolation_supported, out_of_domain, geometry_occluded, signal_invalid, unidentifiable, unverified, inconclusive. 이 상태명은 표준의 의무 용어가 아니라 라이브러리 설계 제안이다.

### 8.2 채택 순서와 금지 사항

P0 — 참값, 관측값, 독립 참조, 물리 센서 조정, 관측 계획, 자원 점유를 분리한다. 기하 단차와 경사 기준 좌표, 조건별 유효성과 보류 이유, 참조 감사 선정 확률, 모델 검증/평가자의 정보 격리를 구현한다. 원시 입력 없이 기전만 확인되는 자료는 synthetic/unit-test로 표시.

P1 — 대상 센서와 여러 시리얼 기준기를 실제 확보한다. signed slope, standoff, material, width, 알고리즘의 교차 교정, independent rotation calibration, 반복과 개입 전후 시험을 수행한다. 단순 편향표와 저차원 함수의 식별성을 먼저 판정한다. 정비 효과와 실제 소요시간을 직접 측정한다.

P2 — 봉인된 시험으로 평균 편향·분산·검출률·에지 전달·개입 변화·자원 소비를 각각 채점한다. 제품 품질 audit와 관측 평가를 분리한다. 정보 가치에 따라 검사 정책을 비교하고 데이터가 충분할 때만 conformal 위험 제어 또는 POMDP 근사를 추가한다.

금지: 광학 방식이 다른 장비의 경사 한계, mm 단위 TLS 오차, 원통 반지름 보정계수, 표면 거칠기 자기상관 길이, 다른 설비의 정비 절감률을 T101에 그대로 이식하는 것; 표준기 명목치와 독립 실측치 혼동; 검증 데이터의 결과를 보고 허용치 변경; 무효/미검사를 정상 라벨로 처리; 시뮬레이션의 oracle 참값으로 실제 계측 정확도를 입증하는 것. 이번 조사의 최종 한계는 다중 경사 공동 원시 데이터, T101 장비별 신규 계수 및 held-out 실제 실행 결과가 모두 not found라는 점이다.

## 9. 이 시각이 우리 사례를 바꾸는 점 → 출처

| 권고 ID / 우리 사례의 변경 | 근거 URL 및 전용 한계 |
|---|---|
| A01 · 회전 각도 자체를 독립 교정하고 표면별 경사/폭/방위각의 관측 가능 영역을 등록 | https://doi.org/10.3390/s25061834 ; https://doi.org/10.3390/instruments9020011 ; https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/GPG_DIMENSIONAL_v10_Aug2024.pdf — 수치 이식 금지 |
| A02 · 단차 편향뿐 아니라 공간 응답, 높이 전달률, 에지 오차를 시험 | https://doi.org/10.1364/AO.444640 ; https://www.ptb.de/empir2021/fileadmin/documents/empir-2021/tracoptic/20IND07_Tracoptic_GPG4_MU_Roughness_v6.pdf — 대상 센서 응답 계수 not found |
| A03 · 독립 참조 표면으로 물리 모델 잔차를 교정하고 알고리즘/표면별 효과를 분리 | https://doi.org/10.3390/metrology4030027 ; https://www.nist.gov/programs-projects/advanced-dimensional-measurement-systems ; https://doi.org/10.1088/1361-6501/ae7f3c — CSI/TLS 오차값 전용 금지 |
| A04 · 센서 편향과 실제 제품 변동의 관측 가능성을 체크하고 독립 참조 채널을 도입 | https://doi.org/10.1016/B978-0-443-15274-0.50274-2 — 해저 펌프 사례와 T101 수학적 유도 |
| A05 · 정상·불량·무효·미검사에서 사전 확률 audit, 모집단 추정과 검사 누락 별도 보고 | https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://doi.org/10.1002/sim.9311 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda — 의료 통계 방법의 전용 |
| A06 · 정비 전후 평균 편향과 반복 분산을 독립 검증하고 sham/참조물 대조를 추가 | https://doi.org/10.1111/1556-4029.70256 ; https://www.nist.gov/programs-projects/terrestrial-laser-scanner-performance-evaluation-and-documentary-standard-forensic — 법과학 정밀도 변화 검정은 정확도/정비 성공을 보증하지 않음 |
| A07 · 불확도/위험에 따라 보류 및 재검사, ML은 독립 보정 자료가 있을 때만 | https://arxiv.org/abs/2208.02814 ; https://doi.org/10.1214/23-AOS2276 — 조건부/분포 변화 보장에 유의 |
| A08 · 독립 교정과 다중 경사 실제 홀드아웃의 위험 기반 사전등록 계약 | https://doi.org/10.6028/NIST.AMS.100-85 ; https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions — 실제 데이터/합격 not found |
| A09 · 검사·정비의 자원 사용과 실제 품질을 부분 관측 상태에서 비교, 추가 검사 정보 가치 평가 | https://doi.org/10.1016/j.ejor.2021.05.051 ; https://doi.org/10.1016/j.ejor.2023.05.022 ; https://doi.org/10.1016/j.ress.2024.110057 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.ress.2025.110896 — 비용·정비 시간·전이 모수 실측 필요 |
