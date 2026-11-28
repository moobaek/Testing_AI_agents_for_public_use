---
id: S113-webgpt-adjacent
question_id: S113
domain: semiconductor-processes
source: webgpt-adjacent
title: 웨이퍼 절단 조건과 가장자리 깨짐
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_DICING 행의 공정 모델·실측 연결 한계
---
# S113 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 다이싱 가장자리 치핑: 타 산업에서 가져올 모델·계측·검증 방법 (2021–2026)

조사일: 2026-11-29. 대상: TAKT 제조 시뮬레이터의 기계식 블레이드 다이싱 단위 공정.

## 1. 결론: 평균 치핑 폭 대신 '실제 손상–검사–의사결정'을 분리한다

기존 S113 종합 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S113/webgpt.md, 읽은 blob SHA 81dd00a2c61a5aa5036af8aa43f2a5c5e1a24a4f)는 미변형 절삭두께, 취성-연성 임계깊이, 가장자리 파괴 역학, 거리 기반 포아송 발생률과 Weibull/lognormal 크기 후보, 테이프 선형 지지 근사, Si 실험표 및 그룹 홀드아웃을 이미 제안했다. 본문은 이를 재조사하지 않고 2021–2026년 인접 분야의 새로운 근거로 **무엇을 변경해야 하는지**를 다룬다.

결론은 네 가지이다.

1. 치과 CAD/CAM과 SAW(표면탄성파) 기판 가공에서 확인되는 것은 접촉의 방향·크기와 가장자리 형상이 파손 양상을 바꾼다는 점이다. 파괴인성만으로 손상 크기 분포를 정할 수 없다. 특히 파괴 개시와 결손 크기는 다른 관측량이다. https://doi.org/10.1111/jace.18825 ; https://doi.org/10.3390/lubricants11070297
2. 항공 복합재 가공의 지지 실험과 점착제 연구는 지지 강성, 가공력 및 접착 파괴를 분리할 이유를 제공한다. 지지판을 댔을 때 가공력은 커져도 손상이 줄어드는 사례가 있다. 테이프 효과를 한 개의 일정 회귀계수나 힘의 단조함수로 확정하지 않는다. https://doi.org/10.1016/j.aej.2023.08.004 ; https://doi.org/10.1080/00218464.2024.2334340
3. 공구 수명 데이터 연구, 비파괴검사(NDE), 계층 통계와 해양 극값 연구의 공통 교훈은 물리 상태, 관측 시스템, 군집 및 꼬리 위험을 따로 검증하는 것이다. 이를 기존 확률 모델의 경쟁 후보 및 관측 연산자로 연결한다. https://doi.org/10.1016/j.dib.2024.110703 ; https://www.nature.com/articles/s41597-024-04345-2 ; https://store.astm.org/e2862-23.html ; https://arxiv.org/abs/2306.06342 ; https://doi.org/10.1016/j.oceaneng.2024.119247
4. 의료기기 FDA 지침과 NASA 모델 신뢰성 표준은 사용 목적·오판 영향에 맞춰 검증 증거와 합격 기준을 관리한다. 이를 채택 승격 계약에 적용한다. 최적화 알고리즘은 검증을 대체하지 않는다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009

이상은 타 분야에서 관찰된 사실과 본 연구의 전이 제안을 구분한 결론이다. 완전한 공개 Si 다이싱 개별 치핑 분포, 테이프 물성별 전달계수와 검증된 공정 창을 새로 확보하지는 못했다: **not found**. 현재 채택 판정은 구조 및 시험 설계 proposed, 물리 파라미터 uncalibrated, 실제 생산 예측 unvalidated이다.

### 1.1 조사 범위, 가정 및 증거 등급

- 대상은 단결정 Si의 직선 블레이드 절삭, DI수 냉각, 테이프/척 지지로 가정한다. 레이저·플라즈마·와이어쏘는 유사점 탐색용이지 동일한 모델 파라미터의 근거가 아니다.
- 기존 보고서의 [R01]–[R20]을 추가 문헌으로 다시 세지 않는다. 모든 외부 사실에는 URL을 붙이고, 새 수식은 원 논문의 관계식인지 본 연구의 유도·모델 가설인지 표시한다. 내부 프로젝트 문서는 요구사항의 근거이지 외부 검증 근거가 아니다.
- 증거의 범위: A = 원문/공개 PDF/공식 기술 문서의 내용을 직접 확인; B = 출판사 본문 검색 노출 또는 저자 소속기관의 초록을 확인하였으나 직접 원문 재열람 제한; C = 방법의 전이 제안 또는 수학적 유도; N = not found. A도 타 산업에서 측정되었다면 Si의 검증 증거가 되지 않는다.
- 검색은 dental edge chipping, microcontact/scratch, LiTaO3 grinding, composite drilling support, diamond wire sawing, PSA viscoelasticity, tool wear datasets, probability of detection, hierarchical conformal, extreme values, Bayesian optimization, model credibility 등으로 확장했다. 일부 ScienceDirect/Wiley/Taylor & Francis/MDPI/PMC 직접 접근은 403/429/보안 확인을 반환했다. 이 경우 접근 상태를 숨기지 않는다. 딥리서치 미사용.
- 모든 수치 예시는 문헌의 재료·형상·실험 조건 또는 본 연구에서 정한 계획값에 국한한다. 2026년 논문은 확인된 11월 29일까지의 문헌이며 전 분야 체계적 문헌고찰의 완전성을 주장하지 않는다.

## 2. 최근 6년의 진전과 전이 가치

| 연도 | 분야와 1차 연구/권위 문서 | 확인된 진전 | TAKT로 가져올 것 / 가져오지 않을 것 |
|---|---|---|---|
| 2021 | Singh, Saraswat, Joshi, Materials Today: Proceedings 44, 4462–4466, https://doi.org/10.1016/j.matpr.2020.10.719 (B) | float glass 초음파 가공에서 이송과 초음파 출력의 RSM 비교, 특정 조건에서 비단조 치핑 반응 | 요인 간 상호작용 시험 / 초음파를 쓰지 않는 Si의 최적 출력 수치 |
| 2021 | Devesa, Matos, Durão, Composites Part C 5, 100144, https://doi.org/10.1016/j.jcomc.2021.100144 (B) | CFRP 천공에서 영상 손상, 힘, 파괴 시험을 연결 | 손상 영상과 후속 강도 독립 검증 / delamination factor를 치핑 폭으로 변환 |
| 2022 | Costa, Weingaertner, Xavier, Materials Science in Semiconductor Processing 106525, https://doi.org/10.1016/j.mssp.2022.106525 (B) | 태양광 단결정 Si 와이어쏘에서 힘, 거칠기 및 균열 깊이의 공동 실험 | 직접 힘과 손상 계측 / 와이어 장력·표면거칠기 계수의 직접 이식 |
| 2022 | Grzelka, Kooij, Woutersen, Adda-Bedia, Bonn, Soft Matter 18, 999–1004, https://doi.org/10.1039/D1SM01270C (B) | PSA 박리에서 환경과 점탄성 체제의 관계 | 지지재 환경 조건과 완화시간 계측 / 상용 Scotch tape 수치 |
| 2022 | ISO 25178-700:2022, https://www.iso.org/standard/78204.html (A, 공개 적용 범위) | 면적 표면 형상 측정기의 일반 교정·검증 절차 | 광학 형상 계측 계약 / Si 치핑 합격 규격 |
| 2023 | Sánchez-González et al., Journal of the American Ceramic Society 106, 1309–1320, https://doi.org/10.1111/jace.18825 (B) | 미세접촉에서 입자 반경과 축/슬라이딩 하중을 독립 변화 | 개시와 크기의 독립 보정 / 치과 재료 계수 |
| 2023 | Juri et al., Dental Materials 39, 557–567, https://doi.org/10.1016/j.dental.2023.04.001 (A, 기관 공개 초록) | 재료 미세구조별 다이아몬드 가공 손상 깊이·면적 비교 | 물성뿐 아니라 미세구조와 관측량 분리 / 초음파 감소율 |
| 2023 | Hwang, Han, Lee, Lubricants 11, 297, https://doi.org/10.3390/lubricants11070297 (A, 공개 PDF) | LiTaO3 스크래치와 FEA의 가장자리 형상 비교 | 파국 파손 별도 상태, FEA 편향 측정 / 단일 압입 수치 |
| 2023 | Khashaba, Alexandria Engineering Journal 79, 181–195, https://doi.org/10.1016/j.aej.2023.08.004 (B) | GFRP 양면 지지와 파괴 물성 독립시험 | 지지 개입의 인과 실험 / 적층재 손상률 감소율 |
| 2023 | ASTM E2862-23, https://store.astm.org/e2862-23.html (B, 공식 공개 범위); FDA 2023 지침, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions (A) | 결함 크기별 검출 확률 및 사용 위험 기반 신뢰성 평가 | 검사모형과 예측 사용 목적 분리 |
| 2024 | Maesaka et al., The Journal of Adhesion 100, 1554–1569, https://doi.org/10.1080/00218464.2024.2334340 (B) | 점탄성 독립 시험과 계면 파괴에너지 측정 후 별도 국부하중 비교 | 테이프 내부상태 및 독립 계수 / PI–PMMA 접착 계수 |
| 2024 | Zhu, Li, Li, Lin, Journal of Manufacturing Systems 72, 308–322, https://doi.org/10.1016/j.jmsy.2023.11.003 (B) | 물리 기반 잠재 상태 구분을 포함한 공구 마모 HMM | 공구 상태 변화와 센서 추론 분리 / 금속 밀링 HMM 수치 |
| 2024 | Li et al., Data in Brief 55, 110703, https://doi.org/10.1016/j.dib.2024.110703 (B); Angelopoulos et al., ICLR 2024, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html (A) | 별도 힘 계수 보정 데이터 및 monotone loss의 conformal risk control | 보정 분리와 예측 위험 표시 / 분포 이동에서 무조건 보장 |
| 2025 | Li et al., Scientific Data 12, 16, https://www.nature.com/articles/s41597-024-04345-2 (A) | 공구 수명 전 기간의 동기 센서·현미경 자료 공개 | 블레이드 수명 로그 계약 / 밀링 마모 법칙의 직접 이식 |
| 2026 | Li, Wang, Kar, Jin, IISE Transactions 58, 257–271, 온라인 2025, https://doi.org/10.1080/24725854.2025.2475505 (B); NASA-HDBK-7009B, 2026-02-03, https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 (A) | 제약 학습과 베이지안 실험 선택 결합, 2024 모델 표준의 실행 지침 갱신 | 가능 영역과 최적점의 분리, 신뢰도 생애주기 관리 |

## 3. (a) 공정 경계 및 계측: 인접 분야의 실험 설계를 이식

기존 S113의 입력 변수 정의에 더해 기계식 절삭 상태와 관측기를 두 개의 하위 시스템으로 나눈다. 물리 공정 경계는 장착 직후 기준 영상/형상 취득부터 절삭 종료 및 세정 후 상태까지이며, 후속 UV 박리·픽업은 별도 사건으로 분리한다(설계 가정). 영상 취득 시각을 물리 시각과 혼용하지 않고, 미검사 영역은 결함 없음으로 기록하지 않는다. 이러한 데이터 계약의 근거는 수명 전 기간 계측과 검사 확률 연구이다. https://www.nature.com/articles/s41597-024-04345-2 ; https://store.astm.org/e2862-23.html

| 계측 입력 | 기호/단위 | 기존 정의에 추가할 계측 계약(제안) | 전이 근거 |
|---|---|---|---|
| 두께·형상 | T_w(x,y) [µm], 국소 가장자리 반경 r_e [µm], 남은 지지 길이 d_e [µm] | 독립 기준면과 좌표계, 비접촉 양면 두께지도, 곡면/모서리/테이프 처짐의 구분; 실제 CAD와 측정 차이 저장 | Hwang et al. 2023, https://doi.org/10.3390/lubricants11070297 ; ISO 25178-700, https://www.iso.org/standard/78204.html |
| 블레이드 외경·폭·돌출 | D [mm], b [µm], e [µm], r_g [µm] | 절삭 전후 광학 외형 및 입자 돌출 표본, 공구 ID별 수명 이력; 활성 입자 반경 분포는 명목 입도와 별도 | Sánchez-González et al. https://doi.org/10.1111/jace.18825 ; Li et al. https://www.nature.com/articles/s41597-024-04345-2 |
| 이송·회전·깊이 | v_f [mm/s], n [rpm], a_p [µm] | encoder, spindle feedback, Z 원점과 진입/이탈 실측; 좌표-시간 동기화, 변경 이력 유지 | Li et al. https://doi.org/10.1016/j.dib.2024.110703 ; Hwang et al. https://doi.org/10.3390/lubricants11070297 |
| 냉각 | Q_j [L/min], T_c [°C], P_c [Pa] | 각 노즐 공급별 센서 및 수집 질량/시간 확인, 실제 접촉·가감속 이력과 연결. 공급 유량과 국부 냉각 효과 구별 | 기존 S113의 냉각 DOE https://doi.org/10.1007/s42452-022-05146-1 ; 독립 센서·계수 데이터 설계의 유사 사례 https://doi.org/10.1016/j.dib.2024.110703 |
| 절삭 하중 | F_n,F_t [N], 전류 I [A], 토크 M_s [N·m] | 무부하 기준, 다축 힘 직접 측정과 대리 신호를 함께 기록; 스핀들/척 전달함수 별도 확인 | https://doi.org/10.1016/j.mssp.2022.106525 ; https://doi.org/10.1016/j.aej.2023.08.004 |
| 테이프·척 | t_a,t_b [m], E(t),G(t) [Pa], G_c [J/m²], 척 압력 [Pa] | 박리 시험뿐 아니라 DMA 또는 완화/압축 시험, UV/온도/수분·노출 시간과 실제 접착 면적, 기포·국부 유격 상태 | https://doi.org/10.1080/00218464.2024.2334340 ; https://doi.org/10.1016/j.engfracmech.2022.108653 |
| 검사기 | s_xy [µm/pixel], u_z [µm], 검사 길이 L [mm] | 인증 스케일, 현미경 교정 이력, 반복 촬영, 분할 버전, 검출 확률, 표면별 mask 및 확인용 고분해능 영상 | https://store.astm.org/standards/e1951 ; https://www.iso.org/standard/78204.html ; https://store.astm.org/e2862-23.html |

예를 들어 actual feed를 v_f = (x(t+Δt)-x(t))/Δt [mm/s]로, 수집 질량 m_c [kg] 및 물 밀도 ρ [kg/L]로 유량을 Q_j=60m_c/(ρΔt) [L/min]로 계산한다(Δt는 s). 냉각수 전체 사용량은 실제 공급 상태를 적분한다. 이는 단위 변환 및 제안 계측식이며 원 논문의 장비 사양값은 아니다. 같은 명목 유량이라도 노즐 배치가 달라지는 조건을 공통 모델의 동일 입력으로 간주하지 않는다. 이 인접 분야 조사에서 각 센서에 대한 Si 다이싱의 교정 불확도나 물성-냉각 전달계수의 독립 자료는 not found.

## 4. (b)(c) 물리 모델의 새 후보: 미세접촉, 지지, 공구 상태

### 4.1 치과 재료의 미세접촉: 발생 문턱과 결손 폭 분리

Sánchez-González, Borrero-López, Rodríguez-Rojas, Hoffman, Guiberteau (2023; online 2022), J Am Ceram Soc 106:1309–1320. https://doi.org/10.1111/jace.18825 ; https://ceramics.onlinelibrary.wiley.com/doi/full/10.1111/jace.18825 (B).

해당 실험은 반경 20 및 200 µm의 압입자를 사용해 축방향 압입과 슬라이딩을 비교했다. 더 작은 반경 및 접선 하중을 가한 조건은 파손 개시 하중을 낮췄다. 그러나 작은 팁의 결손 자체는 더 작을 수 있다. 따라서 하나의 하중 지표가 발생률과 폭을 모두 같은 방향으로 바꾼다고 가정하지 않는다. Table 1은 재료 물성, Fig. 2–4는 광학/SEM, Fig. 6은 접촉별 스케일링, Supplementary Table S1은 임계 하중이다. 원문 검색에 노출된 본문을 확인했으나 Wiley 직접 열람은 차단되었다. S1 전체 개별 반복 데이터는 not found.

원문 Fig. 6의 축 방향 스케일은

$$
P_C \propto S_P=\frac{E}{H}\frac{K_{IC}^{4}}{H^{3}}.
$$

E,H [Pa], K_IC [Pa√m], S_P [N], P_C [N]. 이는 해당 취성 표면 접촉의 하중 척도이며 기존 S113의 자유 가장자리 거리 법칙과 별개이다. 슬라이딩에서는 원문이 마찰 관련 보정 항을 포함한다. 정확한 Si 고속 절삭 보정 및 입자별 유효하중 계수 not found. 따라서 S_P를 독립적인 물성 특징으로 고려하되 P_C를 Si 다이싱에서의 보편 임계값으로 사용하지 않는다.

물성 예시(원문 Table 1의 보고치; ±의 구체적 통계 의미를 여기서 계측 불확도로 단정하지 않음):

| 재료 | E [GPa] | H [GPa] | K_IC [MPa√m] |
|---|---:|---:|---:|
| zirconia | 210 | 11.9±0.1 | 6.1±0.4 |
| lithium disilicate | 88.3 | 5.6±0.1 | 1.20±0.05 |
| soda-lime glass | 72.5 | 5.2±0.1 | 0.67±0.05 |

출처: https://doi.org/10.1111/jace.18825 (Table 1). 일부 E는 선행자료 값이다. Si 물성으로 쓰지 않는다. Yao, Chen, Wang, Qi (2022), Coatings 12, 1146의 문헌 비교 Table 2에서도 SiC의 SEVNB/edge-chipping 인성 값은 각각 3.2/4.9 MPa√m으로 다르다(2차 정리, 새 독립 시험으로 세지 않음). https://doi.org/10.3390/coatings12081146. 시험법과 조건까지 라이브러리에 연결해야 한다.

Juri, Belli, Lohbauer, Ebendorff-Heidepriem, Yin (2023), Dental Materials 39:557–567, https://doi.org/10.1016/j.dental.2023.04.001 ; https://cris.fau.de/publications/298202653/ (A, 저자 기관의 공개 초록). 재료 상태에 따라 일반 가공에서 손상 깊이와 면적의 비가 각각 1.8 및 1.6으로 달랐으며, 최적 초음파 조건의 감소 효과도 상태별로 달랐다. 이는 재료 내 미세구조를 입력으로 유지해야 할 사례이며 Si 다이싱의 절대 크기, 발생률, 초음파 적용 효과의 증거는 아니다. 개별 폭/깊이/면적 데이터 및 계측 불확도 not found.

Song, Yu, Jing, Zhao (2023), Journal of Manufacturing Processes 101, 1383–1395, https://doi.org/10.1016/j.jmapro.2023.06.048 (B)는 치과 연삭의 무작위 다입자 유한요소 모델과 실험 비교를 보고한다. 전이할 것은 평균 입자 하나만 쓰지 않는 방법 및 FE를 오프라인으로 사용한 국소 대리모델이다. 해당 논문의 결과로 Si에서 같은 FE 정확도나 초음파 효과가 보장되지는 않는다.

### 4.2 항공 GFRP/CFRP의 지지판: 힘이 크다고 결손도 반드시 크지 않다

Khashaba (2023), Alexandria Engineering Journal 79,181–195, https://doi.org/10.1016/j.aej.2023.08.004 (B). 입·출구의 지지 상태를 변경하고 파괴 물성을 별도로 시험하였다. 논문 초록은 드릴 직경 10 mm/지지홀 12 mm의 특정 실험에서 지지 시 thrust가 최대 8.3% 증가하지만 박리 손상이 약 65.5% 감소했다고 보고한다. 이 비율은 논문 요약 지표이며 반복 원표를 재계산한 결과가 아니다. 고체 테이프나 취성 Si가 아니라 섬유 강화 적층재이므로 이 값의 직접 이식 금지. 특히 힘과 지지의 상호작용을 독립 요인으로 설계한다.

Devesa, Matos, Durão (2021), Composites Part C: Open Access 5, 100144, https://doi.org/10.1016/j.jcomc.2021.100144 (B)는 다른 드릴과 이송에서 손상과 힘을 비교하였으나 해당 bearing 시험의 강도 차이는 작았음을 보고했다. 외관 손상과 최종 기능 간 연결은 별도 시험이 필요하다. Si 다이의 결손 폭만으로 전기 시험 불량이나 다이 강도를 결정하는 계수: not found.

축약 후보(본 연구 제안): 공통 엔진에서 독립 계수로 계산한 국부 지지 응답 U_s [m]과 국부 가공 힘 F_eff [N]를 각각 입력으로 사용한다. 파괴 판단을 선형탄성 파괴 역학의 에너지 조건에 대응시킬 경우, 일반적인 등방성 Mode I 평면변형 근사에서

$$
G_I=\frac{K_I^2}{E'},\qquad E'=\frac{E}{1-\nu^2},\qquad \Pi_G=\frac{G_I}{G_{Ic}}.
$$

G_I,G_Ic [J/m²], K_I [Pa√m], E [Pa], ν 무차원. 이 관계는 파괴 에너지 기반 특징을 만드는 제안이다. Si 결정방향과 혼합모드에서는 해당 등방식 대신 별도 탄성/계면 모형이 필요하며, 치핑을 자동으로 확정하는 식이 아니다. 참고 근거: 파괴인성 측정의 비교 https://doi.org/10.3390/coatings12081146 및 지지 개입 연구 https://doi.org/10.1016/j.aej.2023.08.004. 국부 G_I의 측정·검증과 Si에서의 F_eff 변환 계수 not found.

### 4.3 접착제 산업: 테이프를 점탄성 상태로 확장하는 조건

Maesaka, Kakei, Osaka, Kudo, Sekiguchi, Sato (2024), The Journal of Adhesion 100(16),1554–1569. https://doi.org/10.1080/00218464.2024.2334340 (B). PI 시트–아크릴 PSA–PMMA 곡면 기판의 사례이다. 두께 19 µm PSA의 점탄성은 nanoindentation DMA로, 계면 파괴에너지는 별도 DCB 시험으로 평가하고, 직경 8 mm 영역의 국부하중 실험으로 모델과 비교했다. 이것은 동일 반응량으로 물성과 계면 파괴를 함께 적합하지 않는 구체적인 실험 구조이다. 전체 Maxwell 수치 표 및 원 데이터의 직접 열람은 not found.

Yamada, Takahashi, Fujimura, Nakamura (2022), Engineering Fracture Mechanics 271,108653, https://doi.org/10.1016/j.engfracmech.2022.108653 (B)는 PSA 박리의 변형률속도·각도·두께를 비교했다. Grzelka et al. (2022), Soft Matter 18:999–1004, https://pubs.rsc.org/en/content/articlehtml/2022/sm/d1sm01270c (B)는 상용 테이프의 환경 영향과 박리 체제 변화를 연구했다. 대상은 Scotch 810, 접착층 28 µm, backing 38 µm이며 backing 탄성률 1.44±0.26 GPa를 보고했다. 저속 박리에서 얻은 이 값이나 습도 의존성을 DI수에 노출되는 UV dicing tape에 직접 대입하지 않는다.

점탄성 지지 모델 후보(C; 위 Maesaka의 일반화 Maxwell 방식에 대한 본 연구의 시간 이산화):

$$
E_a(t)=E_\infty+\sum_{i=1}^m E_i e^{-t/\tau_i}, \quad \tau_i=\eta_i/E_i,
$$

$$
\sigma=E_\infty\varepsilon+\sum_i z_i,\qquad
\dot z_i+z_i/\tau_i=E_i\dot\varepsilon.
$$

E∞,E_i [Pa], η_i [Pa·s], τ_i [s], 변형률 ε 무차원, z_i 및 σ [Pa]. 선형 변형률 구간(Δε/Δt 일정)의 정확한 시간 업데이트는

$$
z_i^{k+1}=e^{-\Delta t/\tau_i}z_i^k+
E_i\tau_i (1-e^{-\Delta t/\tau_i})\frac{\Delta\varepsilon}{\Delta t}.
$$

소변형에서 접착층 변형률 ε=u_a/t_a이며 u_a [m], t_a [m]. 완전 부착 시 압축 응답으로만 사용한다. backing 변형을 직렬 조건에서 별도로 연결하며, 접착층과 backing에 동일 변위를 각각 적용하지 않는다. 정상·전단 응답에 서로 다른 적격화 계수를 사용한다. Δt→0에서 유한한 응답을 유지하고, 장시간 일정 변형에서는 내부응력이 완화된다. 수치 테스트는 이 수학적 극한으로 할 수 있으나 치핑 실측 검증과는 다르다.

간단 계면 손상 모델 후보:

$$
T_n=(1-d)k_{n0}\delta,\quad
G_c=\int_0^{\delta_f}T_n(\delta)d\delta.
$$

T_n [Pa], δ [m] 계면 개구량, k_n0 [N/m³], d∈[0,1] 손상상태, G_c [J/m²], δ_f 완전 분리 변위 [m]. 순수 모드 I의 이상화된 traction-separation 관계 정의이다. 압축 접촉과 개구 파괴를 구분하고, 전단 및 혼합모드는 별도 모델이어야 한다. G_c만 알면 최대 traction이나 δ_f를 모두 식별할 수 없다. 점탄성 벌크 소산과 계면 소산을 이중계상하지 않는다. 근거: https://doi.org/10.1080/00218464.2024.2334340 ; https://doi.org/10.1016/j.jmps.2021.104706.

ASTM D4065-20의 공개 범위는 플라스틱 동적 물성 측정/보고에 대한 지침이다(0.01–1000 Hz, 탄성률 0.5 MPa–100 GPa의 적용 범위를 제시). https://store.astm.org/d4065-20.html. 범위 밖의 연질 PSA나 고주파 접촉에 그대로 적용되는 규격은 아니며 실제 dicing tape가 그 범위에 든다는 증거도 not found.

권고: 처음에는 선형 지지 모델 유지. 독립적인 완화 데이터 및 시험 주파수에서 개선이 입증되면 Maxwell branch를 1개부터 추가하고, 박리 관측이 있으면 계면 손상을 별도 도입한다. 내부 상태 z_i, d와 접촉 여부를 save/restore에 포함한다. 기존의 tape_id 효과와 물성 효과를 동시에 자유롭게 두지 않고 서로 식별할 실험이 없으면 한쪽만 사용한다.

### 4.4 태양광 웨이퍼 및 금속 밀링: 공구 상태의 직접 계측

Costa, Weingaertner, Xavier (2022), Materials Science in Semiconductor Processing, 106525, https://doi.org/10.1016/j.mssp.2022.106525 (B). 태양광 단결정 Si 와이어 가공에서는 feed force와 균열 깊이·거칠기를 함께 비교했고 microcrack depth가 R_z의 약 1.37배라는 실험 요약을 보고한다. 이 비는 특정 와이어 가공 관측 관계로서 블레이드 절단 폭이나 균열 깊이의 환산계수로는 사용할 수 없다. Ge, Chen, Wang, Ge (2022), 같은 저널 106838, https://doi.org/10.1016/j.mssp.2022.106838 (B)는 와이어 절삭의 균열 깊이 예측과 조건 선택을 실험으로 확인하였다. 전이 가능: 실제 힘과 표면하 균열의 병행 시험. 전이 금지: 와이어 장력이나 손상 깊이를 칩 폭에 등치.

Zhu, Xin Li, Shenshen Li, Xin Lin (2024), Journal of Manufacturing Systems 72,308–322, https://doi.org/10.1016/j.jmsy.2023.11.003 (B)는 공구 마모 상태 구분에 물리를 포함한 HMM을 제안한다. 적용 후보:

$$
p(z_{k+1}=j\mid z_k=i,x_k)=A_{ij}(x_k),\qquad
y_k\sim p(y_k\mid z_k,x_k).
$$

z는 공구의 잠재 상태(초기/안정/이상 등 예시), A는 행의 합이 1인 상태전이 확률, x는 실제 feed, 회전수, 접촉 등, y는 힘·전류·진동 등 센서 특징이다. 이는 이산시간 통계 상태 모델이지 실제 마모량의 물리 법칙이 아니다. 전이는 경과시간뿐 아니라 신규 절삭 길이와 드레싱에 조건화하고, 비절삭 시간에 불필요한 가공 마모를 생성하지 않는다. 구체적인 전이 확률과 관측 분산은 Si 자료 not found. 독립 블레이드 외형/입자 돌출 측정 없이 센서만으로 공구 상태가 식별된다고 선언하지 않는다.

Li, Zheng, Xu, Zhu, Liu, Jiang, Sun, Ning (2024), Data in Brief 55,110703, https://doi.org/10.1016/j.dib.2024.110703 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ (B, 공개 본문 검색). 금속 밀링 자료 총 115개 중 15개를 힘 계수용 별도 슬롯 시험으로 확보했다. 표 1 및 Data Description의 시계열 열, 원자료 JUST_CAS_milling(Zenodo는 논문 Data Availability에서 접근). Si에 전이할 것은 계수용 시험 세트와 공정 반응용 시험 세트를 분리하는 구조이다.

Li, Wang, Wang, Xin, Yuan, Zhang (2025), Scientific Data 12,16, https://www.nature.com/articles/s41597-024-04345-2 (A). Ti6Al4V 밀링 데이터 QIT-CEMC는 68개 샘플의 다채널 센서 및 마모 영상을 포함한다. Fig. 4는 마모 계측 흐름, Fig. 10은 마모 추세, 원자료 및 처리 코드는 https://doi.org/10.6084/m9.figshare.27323346 의 tool wear.csv, data processing.py에서 제공한다고 명시한다. Figshare 직접 접속은 403으로 파일 바이트까지 확인하지 못했다. 이 자료의 마모 폭은 웨이퍼 결손 폭이 아니다. 검증 시 CSV 행 무작위 분할 대신 공구 ID 전체를 제외하도록 설계한다.

## 5. (b) 통계·검사 분야: 기존 치핑 크기 분포를 대체하지 않고 보강

### 5.1 확률 모형에서 군집과 검출 확률을 별개로

기존 S113의 독립 포아송을 기준 모델로 유지한다. 관측 길이가 같은 스트리트의 사건수 분산이 평균보다 크거나 인접 위치에서 사건이 함께 발생한다면 경쟁 모델을 검증한다. 본 연구의 간단한 gamma-Poisson 유도(새 제안, 무조건 채택 금지):

$$
N_j\mid Z_j\sim{\rm Poisson}(Z_j\lambda_j L_j),\quad Z_j\sim{\rm Gamma}(r,r),
$$

여기서 Gamma의 모수는 shape와 rate, r>0 무차원, 평균 1이다. λ [개/mm], L [mm], μ=λL [개]. 전체 평균과 분산은

$$
{\rm E}N=\mu,\qquad {\rm Var}N=\mu+\frac{\mu^2}{r}.
$$

r→∞에서 기준 포아송에 접근. 공구 또는 wafer별로 Z를 공유하면 해당 그룹의 조건부 독립 관측들이 주변적으로 상관된다. 한 구간마다 Z를 새로 뽑아놓고 시간 간격에 따른 결과가 달라지는 구현은 금지한다. 이 모델은 과분산을 허용하지만 국부 연쇄 균열의 정확한 위치 상관까지 자동 재현하지 않는다. 실제 위치 검정, 반복 wafer 수 및 분포 모수 r는 not found. 배경: 계층 반복 관측의 통계적 문제 https://arxiv.org/abs/2306.06342 ; 극단 군집의 적용 연구 https://doi.org/10.1007/s10182-023-00474-y.

독립적으로 검사기의 POD(probability of detection)를 측정한다. ASTM E2862-23은 hit/miss 비파괴검사에서 크기별 검출확률을 회귀하는 절차의 범위를 공개한다. NASA 2022의 NDE POD 연구 지침 역시 파괴 중요 하드웨어에서 특정 검출 신뢰도 계약을 사용한다. https://store.astm.org/e2862-23.html ; https://ntrs.nasa.gov/citations/20220013822. 반도체에서 그대로 요구되는 검출 기준이라는 뜻은 아니다.

제안하는 관측모형:

$$
p_D(w,f)=\frac{1}{1+\exp[-(\gamma_{0f}+\gamma_{1f}\ln(w/w_0))]},
$$

w,w0 [µm], f=top/bottom/검사방식, γ 무차원, 양의 크기에서 사용. p_D는 실제 존재하는 결손에 대한 검출 확률이다. 검출된 사건수의 평균은

$$
{\rm E}N_{\rm detected}=L\lambda\int_0^\infty p_D(w,f)f_W(w)\,dw + L\lambda_{\rm FP}.
$$

f_W는 실제 사건 크기 PDF [µm⁻¹], λ_FP는 잘못 검출된 사건 밀도 [개/mm] (독립 가산 거짓 양성이라는 가정). 실제 사건을 대상으로 한 기대값 유도이다. 검출된 참 사건의 조건부 크기 밀도는 p_D(w)f_W(w)/∫p_D(v)f_W(v)dv. 이로부터 '검사에서 보이지 않는 작은 결손'과 '실제로 없는 결손'을 분리한다. p_D와 f_W를 동일 불완전 영상만으로 모두 추정할 수는 없다.

독립 계측: 크기가 확인된 reference defect를 폭/면/배율별 블라인드 영상에 포함하고 hit/miss/false call을 수집한다. 기준 결함 자체의 크기 불확도도 기록한다. NASA의 90/95라는 사례는 목표 확률과 신뢰수준을 분리하는 발상만 참고하고, TAKT 합격 숫자로 수입하지 않는다. Si의 실제 POD 곡선 및 γ 계수 공개자료 not found.

### 5.2 해양공학의 꼬리 위험: 극값을 별도 보정

Tendijck, Randell, Feld, Jonathan (2024), Ocean Engineering 312,119247, https://doi.org/10.1016/j.oceaneng.2024.119247 (B)는 비정상 peaks-over-threshold의 일반화 Pareto 분포(GPD) 적합과 튜닝/재현값 불확도를 연구한다. 다이싱에서는 기후 변수 대신 재료·면·공구 상태·절삭조건을 조건 변수로 검토한다. 이식은 방법에 한정한다.

$$
\Pr(W>u+z\mid W>u)=
\begin{cases}
(1+\xi z/\beta)^{-1/\xi}, & \xi\ne0,\\
e^{-z/\beta}, & \xi=0.
\end{cases}
$$

z≥0, threshold u [µm], scale β>0 [µm], shape ξ 무차원, 지지조건 1+ξz/β>0. GPD는 꼬리 후보이며 치핑 전체 분포가 아니다. 실제 한계 폭 W_lim>u, decluster된 큰 결손 군집률 λ_u [군집/mm]에서 일정 조건·포아송 군집 가정을 별도로 세우면

$$
p_{\rm exceed}(L,W_{\lim})=1-\exp[-L\lambda_u
\Pr(W>W_{\lim}\mid W>u)].
$$

여기서 W는 군집 최대폭으로 정의해야 한다. 개별 사건 꼬리 분포를 그대로 군집 최대에 넣지 않는다. 해양 재현기간을 절삭 길이로 바꿔 쓴 유도이며, 안전한 외삽이나 Si GPD 계수는 not found. 문턱 u와 declustering 간격은 훈련 자료로 확정하고 임계 초과 자료가 부족하면 꼬리 모형 사용을 보류한다. 독립적인 최대 폭 검증과 함께 수행한다.

### 5.3 제약을 가진 데이터 기반 보정: 작은 모델부터

Li et al. (2024), https://doi.org/10.1016/j.dib.2024.110703 및 Maesaka et al. (2024), https://doi.org/10.1080/00218464.2024.2334340 에서 가져오는 설계 원칙은 센서, 재료/계면 물성, 전체 손상 반응을 분리해 계측하는 것이다. 본 연구 제안:

$$
\log \lambda=\log \lambda_{\rm base}+b^T\phi(x),\qquad
\log \eta=\log \eta_{\rm base}+a^T\phi(x).
$$

η는 기존 S113 크기 분포의 양의 척도 [µm], λ는 개/mm, φ는 무차원화한 물리 특징과 상태, a,b는 무차원 계수. 로그는 같은 단위의 기준척도에 대한 비로 해석한다. λ_base와 η_base가 물리 시험에서 식별되지 않으면 독립 계수인 척하지 않는다. 새 특징 예: 실측 반경/기준 반경, 지지 변형/기준 두께, 독립적으로 보정한 하중/기준 힘. 부호를 사전에 모두 정하지 않는다. 현재 독립 계수와 통제 실험 데이터가 없으므로 대형 신경망이나 PINN을 1차 예측기로 사용하지 않는다. 물리 구동량이 같아도 가공 체제와 지지가 달라지면 residual의 외삽을 금지한다.

## 6. (c)(d) 공개 데이터의 실측 위치와 실패 범위: 인접 분야 검증 카드

### 6.1 D-A: LiTaO3 가장자리 스크래치 — 실제 실패를 숨기지 않는 비교

Hwang, Han, Lee (2023), Lubricants 11:297. 출판사 https://www.mdpi.com/2075-4442/11/7/297 ; 공개 원문 PDF https://pdfs.semanticscholar.org/7127/1b8e4bb69feed1d3fc70968849a381d8d4a0.pdf (A, 텍스트 직접 열람; p.11 Fig.12 screenshot 확인, p.9–10 screenshot은 cache miss).

Table 2 및 §2.2: 상온 Rockwell C diamond, 반경 200 µm, 원추각 120°, 이동 0.2 mm/s, 정상력 3–6 N의 시험. 형상 비교에서는 4 N, 길이 10 mm의 시험(표 2). Table 4의 시뮬레이션 길이는 0.3 mm로 다르다. Fig. 7–8은 하중별 영상 및 힘, Fig. 9(p.9)는 형상별 실측 영상/힘, Fig. 12(p.11)는 FE의 소성영역 길이.

| 가장자리 | 실측 파손 길이 [µm] | FEA 소성영역 길이 [µm] | 단순 수치 차이 [µm] |
|---|---:|---:|---:|
| C-cut | 115 | 80 | -35 |
| trimmed | 227 | 120 | -107 |
| thinned half C-cut | 전체 파괴 | 150 | 정의 불가 |

출처: 위 PDF §3.1.2 및 §3.2, Fig. 9/12. 차이는 본 연구의 산술 예시이며 다른 물리 관측량 간 차이이므로 엄밀한 예측 오차가 아니다. 원문은 순위가 일치하는 것으로 해석했지만, **실제 전체 파괴를 유한 치핑 폭으로 대체하면 실패**이다. 인접 모델의 유효성은 순위와 수치·파국 재현을 각각 판단해야 한다. 이 자료의 원시 반복 영상, 길이 계측기 교정 불확도 및 개별 반복수 not found. LiTaO3 기판 가장자리와 Si 스트리트 측면은 다르므로 수치 이식 금지.

### 6.2 D-B: Si3N4 산업용 와이어쏘 — 영상과 거칠기의 구별

Zhang, Gao, Zhang, Guo (2023), Micromachines 14,1660, https://doi.org/10.3390/mi14091660 ; https://www.mdpi.com/2072-666X/14/9/1660 (B, 공개 본문 검색, 직접 재열람 429).

| 조건 및 값 | 원문 위치 |
|---|---|
| 와이어 속도 800–1600 m/min, feed 0.1–0.4 mm/min | 초록, §2 |
| wire speed 1000 m/min, feed 0.3 mm/min의 laser confocal 표면 영상 | Fig. 6–7 |
| feed 0.3 mm/min 고정 속도별 3D 형상·거칠기 | Fig. 11–12 |
| wire speed 1200 m/min 고정 feed별 3D 형상·거칠기 | Fig. 13–14 |
| R_a 0.27–0.38 µm, W_a 0.09–0.21 µm | 초록 및 결론 |

모든 값의 출처는 위 공개 논문이다. 이들은 절단 표면의 높이/프로파일 지표이지 다이 가장자리 치핑 폭의 분포가 아니다. 원시 픽셀 높이 배열, 영상별 교정 불확도와 edge chip 별 폭 not found. 전이할 것은 동일 조건군에서 위치 지도와 거칠기 요약을 모두 보존하는 관측 설계이다.

### 6.3 D-C~F: 비교 자료의 공개 상태와 활용 범위

| 데이터 | 원표/그림 위치 및 접근 | 확보하지 못한 것과 사용 제한 |
|---|---|---|
| D-C 치과 미세접촉, Sánchez-González et al. 2023 | Table 1, Fig. 2–4, Fig. 6, Supplementary Table S1 및 Figs. S1–S4; https://ceramics.onlinelibrary.wiley.com/doi/full/10.1111/jace.18825 (B) | 하중별 모든 개별 영상/치핑 폭과 계측 불확도 not found; 표면 파손 시험, 다이 가장자리 절삭 아님 |
| D-D 치과 다이아몬드 가공, Juri et al. 2023 | 저자 기관 공개 초록 https://cris.fau.de/publications/298202653/ ; 논문 https://doi.org/10.1016/j.dental.2023.04.001 | SEM 깊이·면적 실험의 정량 그림 번호, 전체 입력 조건, 개별 영상 원자료, 불확도 not found; 상대 비교만 |
| D-E GFRP 지지 실험, Khashaba 2023 | https://doi.org/10.1016/j.aej.2023.08.004 ; 공개 초록에서 영상 처리와 지지/무지지 비교 확인 | 전체 원표/현미경 영상 위치 및 불확도 not found(직접 재열람 403); 박리와 Si 결손 구별 |
| D-F 금속 밀링 공구 수명, Li et al. 2025 | Fig. 4, Fig. 10, tool wear.csv; https://www.nature.com/articles/s41597-024-04345-2 ; https://doi.org/10.6084/m9.figshare.27323346 | 실제 데이터 파일 다운로드 미확인, 웨이퍼 결손 폭 아님. Si blade 마모/치핑 동기화 자료 not found |

이 자료를 기존 S113 D1–D5와 동일 CSV 열에 단순 병합하지 않는다. 각 data card에 material, operation, support, observable, units, protocol, sampling frame, uncertainty, source figure/table, access, data license 및 raw URI를 둔다.

### 6.4 적용 창 및 계수의 판정

| 계수 또는 창 | 공개 증거 | Si에서의 상태 |
|---|---|---|
| 치핑 개시 접촉 크기·하중 효과 | 20/200 µm 팁, 축방향/슬라이딩 비교, https://doi.org/10.1111/jace.18825 | 변수 선정 근거만; Si 개시력/폭 변환 not found |
| 지지의 절삭력·손상 효과 | GFRP 10/12 mm 드릴/지지홀 사례, https://doi.org/10.1016/j.aej.2023.08.004 | 시험 설계만; 테이프 정상/전단 강성→결손 계수 not found |
| E_i, τ_i, G_c의 독립 계측 | 19 µm PSA의 DMA 및 계면 DCB, https://doi.org/10.1080/00218464.2024.2334340 | UV tape의 독립 수치 범위 not found |
| 공구 상태전이 | https://doi.org/10.1016/j.jmsy.2023.11.003 ; https://www.nature.com/articles/s41597-024-04345-2 | Si dicing blade의 전이율/관측 계수 not found |
| 분포·꼬리·검출 | https://doi.org/10.1016/j.oceaneng.2024.119247 ; https://store.astm.org/e2862-23.html | λ, η, k, r, ξ, β, γ, λ_FP의 Si 독립 범위 not found |

고속 반복 접촉, 접착제의 큰 변형/기포/부분 박리, 유량 급변, 복합재 웨이퍼 또는 누적 균열, 치핑 사건이 군집 또는 병합되는 경우에는 단순 선형·독립 모델의 가정이 깨질 수 있다(모형 가정으로부터의 판단). 숫자로 된 범용 Si 실패 경계 not found. 그러므로 기존 보고서의 공정 창에 다른 재료 수치를 추가하여 허용 공간을 넓히지 않는다.

## 7. (e) 검증: 의료·항공·계측의 최근 신뢰도 체계

FDA (2023), Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions (A). 의료 규제 제출의 물리 기반 모델에 대해 위험에 맞는 신뢰성 평가를 권고하는 비구속적 지침이다. 독립 ML 모델까지 포괄하는 가이드라고 과장하지 않는다: https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated.

NASA-STD-7009B(2024) 공식 범위 https://standards.nasa.gov/node/263 는 프로젝트가 합격 기준을 정하고 승인하도록 모델 생애주기의 신뢰성 평가를 다룬다. NASA-HDBK-7009B(2026) https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 는 그 실행 지침이다. 이 두 문서의 공개 메타데이터/범위 설명을 확인했다. 세부 요구 조항을 모두 구현했다고 주장하지 않는다.

Eurachem/CITAC (2021), Use of uncertainty information in compliance assessment, 2nd ed., https://www.eurachem.org/index.php/publications/guides/uncertcompliance (B, 공식 공개 안내)는 측정 불확도와 guard band를 이용한 적합성 판단을 다룬다. 이를 모델 오차와 제품 합격 기준의 분리에 참고한다.

### 7.1 새 홀드아웃 H-ADJ: 미세 조건 변경 및 지지 상호작용

다음은 아직 실행하지 않은 전향 시험이다. 기존 S113의 H1 일정 조건과 달리 입력 변경 및 지지 상태를 보정 밖에서 검증한다. 기존 S113의 Si 실험 범위(https://doi.org/10.1007/s00170-012-4379-6 ; https://doi.org/10.1109/ISAPM.2005.1432066)를 참고했으나 조합의 안전·정확성 보장 자료는 not found. 수치는 아래 시험 설계를 위한 가정이며 반드시 해당 장비 허용치/제품 아닌 시험 wafer로 확인한다.

| 계약 항목 | 입력 또는 관측 |
|---|---|
| 훈련/보정 | wafer lot A들, blade lot A들, tape lot A들에서 재료/테이프 쿠폰 계측, 정속 절삭과 지지 조건의 독립 반복. 시험군과 공유 금지 |
| 예측 구간 | t=0–4 s: feed 4 mm/s, 4–6 s: feed 4→6 mm/s 선형 증가, 6–10 s: feed 6 mm/s. 정상 접촉 구간 계획 길이 16+10+24=50 mm. 모든 가감속의 실제 로그를 적분. 이전/이후 진입·탈출 구간은 별도 평가 |
| 회전/깊이/냉각 | 35,000 rpm, 목표 Si 두께 110 µm, 각 tape 실제 두께 t_tape에서 목표 관통 깊이 a_p=T_w+0.25t_tape, blade DI수 목표 1 L/min. 별도 노즐의 실제 유량/온도, Z 추적, 공구 노출량 및 외경/폭/입도 직접 측정. 설정값은 모델 입력 이력의 대체물이 아님 |
| 지지 비교 | 학습에 포함하지 않은 wafer·blade·tape lot 조합. 두 지지 수준은 사전 쿠폰 시험에서 구별되는 완화특성을 갖도록 선택; 동일 명목 tape 종류와 새로운 종류의 검증은 구분. 압력/기포/UV 전후 상태 저장 |
| 검사 | 동일한 50 mm 구간의 양면/양측(완전 검사 시 면별 100 mm), 정합된 고분해능 참조 영상과 일반 검사 영상. 결손 수, 폭, 면적, 검출 여부, 별도 전면 균열/파국 여부. 구간 경계는 영상 보기 전에 결정 |
| 예측 출력 | 고정 길이의 면별 최대폭 [µm], q95의 정의를 정한 개별 결손 폭 [µm], 검출 전후 사건 밀도 [개/mm], W_lim 초과확률 [0–1], 전체 파손 여부/확률, support displacement [µm] 가능 시 |
| 정답 봉인 | 검사 원본/마스크를 독립 담당자가 보유, 코드·coefficients·seed·POD·판정 기준·실제 입력 이력 hash를 먼저 기록. 이미 공개된 D-A/B는 진정한 블라인드 검증이 아니라 방법 시험 |

새 계수의 fitted value 및 H-ADJ 실측 결과: not found. 현재 수치 검증을 통과했다고 하지 않는다.

### 7.2 오차 단위와 판정

각 독립 검증 단위 i(예: wafer 또는 blade-lot 블록)에서 사전 정의된 관측량 y_i와 예측 ŷ_i를 비교한다. e_i=ŷ_i−y_i [µm 또는 개/mm 등 해당 관측 단위], MAE=Σ|e_i|/N, RMSE=√(Σe_i²/N). N은 독립 단위의 대응쌍 개수이며 이미지 픽셀 수가 아니다. 이산적인 초과여부 b_i∈{0,1}와 예측 p_i에는 Brier score:

$$
BS=\frac1N\sum_{i=1}^N(p_i-b_i)^2.
$$

BS 무차원. 초과폭 허용값 W_lim [µm]은 제품 설계, 공정·검사 품질 담당자가 먼저 정한다. 해당 제품의 실제 수치 및 안전 여유 not found. 모델 오차 허용 δ_model [µm], 목표 예측구간 coverage 1−α, 허용 불량 위험 p_max [무차원] 및 최소 의사결정 차이 Δ_dec [µm]는 각각 별도이다. 측정 불확도가 크다고 δ_model을 사후에 늘리지 않는다. 측정 불확도가 설계에 비해 너무 크면 추가 측정/판정 불가로 처리한다. 참고 https://www.eurachem.org/index.php/publications/guides/uncertcompliance ; https://standards.nasa.gov/node/263.

예시(제안, 특정 숫자 없는 계약): 검증 단위에서 model error의 사전 지정 신뢰구간 전체가 [-δ_model,+δ_model] 안에 들어오면 동등성 통과, 완전히 밖이면 실패, 그 외 판정 보류. 생산 사용 시 상측 초과위험의 독립적으로 검증된 상한이 p_max 이하일 때만 가능 영역으로 표시한다. 모든 사전 지정 관측량과 조건을 평가하고 선택적으로 성공한 것만 보고하지 않는다. 측정 불확도는 ISO/ASTM 공개 범위를 참고하여 기기·교정·반복·기준선·분할·검출 오차로 분리한다. https://www.iso.org/standard/78204.html ; https://store.astm.org/standards/e1951 ; https://store.astm.org/e2862-23.html. 공개 자료의 기기 교정 성적서 not found.

### 7.3 통계학·ML의 최근 진전: 계층별 예측구간

Dunn, Wasserman, Ramdas (2023; online 2022), JASA 118,2491–2502, https://doi.org/10.1080/01621459.2022.2060112 (B)는 환자 내 반복 관측과 같은 계층 자료의 distribution-free 예측 집합을 연구했다. Lee, Barber, Willett (2023 preprint, JSM 2024 발표), https://arxiv.org/abs/2306.06342 ; https://ww2.amstat.org/meetings/jsm/2024/onlineprogram/abstract.cfm?sid=1934&tid=1934-p3 (A) 역시 계층적 교환가능성과 반복 관측의 예측 보장을 다룬다. Si 공정의 시간 drift가 이 가정을 충족한다는 증거는 not found.

간단한 wafer 블록 conformal 적용안(C): 하나의 wafer에 대한 미리 고정한 동일 검사 관측 벡터 y_ij의 최대 절대 잔차 R_i=max_j |y_ij−ŷ_ij| [µm]를 보정 점수로 사용한다. n개의 교환가능한 calibration wafer에서 R_(k)를 k=ceil((n+1)(1−α))번째 순서통계량으로 정하며 k>n이면 +∞로 처리한다. 새 wafer의 동시 예측 범위는 각 j에 대해 [ŷ_new,j−R_(k), ŷ_new,j+R_(k)]이다. 서로 다른 단위를 가진 관측량은 사전 지정 물리척도로 정규화하거나 별도 구간을 쓴다. 이 수식은 그룹 자체를 한 표본으로 쓰는 split-conformal 구성(위 연구의 응용 제안)이다. 고정 학습모델 및 교환가능한 블록이 필요하다. 하나의 wafer에서 수천 결손을 얻어도 calibration wafer 수 n을 수천으로 늘릴 수 없다. 블레이드 lot 공유로 wafer 블록 간 상관이 있다면 상위 블록 전체를 단위로 사용한다. coverage는 평균적이며 모든 새 레시피에 대한 조건부 보장은 아니다.

Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html (A)는 단조 손실 함수의 기대 위험을 제어하는 conformal risk control을 제안하였다. TAKT 전이 후보는 보수적 경보 문턱에 따른 실제 초과 결손 미경보율 등 사전 정의된 단조 손실이다. 모델의 경보 보수성을 높이는 조절값 c에 대해 손실 ℓ(c)∈[0,1]을 비증가로 정하고, 새로운 블록에서 기대 손실 ≤α를 목표로 삼는다. 실제 치핑 자료, 교환가능성 또는 별도 검증 없이 95% 보장이라고 표시하지 않는다. 향후 방법론 검토용으로 Angelopoulos (2026), Philosophical Transactions A 384, 20250068, https://doi.org/10.1098/rsta.2025.0068 (B)는 비단조 손실 및 안정성의 문제도 다룬다. 현재 시뮬레이터에는 단순 교환가능 블록 방법부터 적용한다.

## 8. OR·제어: 파라미터 최적화와 검증을 분리

Hickman, Aldeghi, Häse, Aspuru-Guzik (2022), Digital Discovery 1,732–744, https://doi.org/10.1039/D2DD00028H (B)는 화학 실험의 알려진 설계 제약을 고려한 BO를 연구했다. Petsagkourakis, Sandoval, Bradford, Galvanin, Zhang, del Rio-Chanona (2022), Journal of Process Control 111,35–45, https://www.sciencedirect.com/science/article/pii/S0959152422000038 (B, 출판사 공개 초록)는 불확실한 화학공정의 chance-constrained policy optimization을 연구했다. Li, Wang, Kar, Jin (2026; online 2025), IISE Transactions 58,257–271, https://doi.org/10.1080/24725854.2025.2475505 (B)는 고비용 제조 실험의 제약 학습과 최적화의 결합을 제시했다. 다이싱의 안전 운전 정책을 검증한 연구는 아니다.

TAKT에서 제안하는 실험 선택의 최소 구조:

$$
\min_{x\in\mathcal X_{\rm equipment}} C(x)=c_t t_{\rm cut}(x)+c_w V_{\rm water}(x)+c_d {\rm E}N_{\rm bad}(x)+C_{\rm tool}(x),
$$
$$
\Pr(M_{\rm top}>W_{\rm spec,top}\ {\rm or}\ M_{\rm bottom}>W_{\rm spec,bottom}\mid x)\le p_{\max}.
$$

C는 비용 [원/wafer 등 한 화폐 단위], c_t [원/s], t_cut [s], c_w [원/L], V_water [L], c_d [원/불량 die], N_bad [die 수], C_tool [원]. W_spec [µm], p_max [무차원]. 위 비용의 값과 제품의 허용 위험은 not found. 실제 비용 또는 수율을 임의 설정해서 생산 최적점을 제시하지 않는다. 두 면의 결합 위험을 계산할 수 없다면 합집합 상한 p_top+p_bottom을 사용할 수 있다(확률 부등식; 보수적 상한). 공구 수명에 불량 비용과 이중계상되는 항은 정의 단계에서 제거한다.

예측기를 적격화하는 실험은 기존 운전점의 불확도/물성 식별을 줄이는 것을 목표로 하고, 생산 레시피를 찾는 실험은 품질과 비용의 목적함수를 사용한다. 장비 제약은 제조사 승인 범위로 하드하게 적용한다. 확률 제약의 계산에 쓰는 모형이 미검증 상태라면 탐색 결과를 후보로만 표시한다. BO로 얻은 최적점은 학습 과정에 포함된 선택의 결과이므로 별도 holdout에서 검사한다. 최근 최적화 알고리즘을 도입하는 것 자체가 공정 정확도의 향상을 의미하지 않는다.

## 9. 구현·승격 계획 및 연구 라이브러리 변경

| 단계 | 산출물과 검증 계약 | 권장 상태 |
|---|---|---|
| A0 관측 모델 | edge geometry, tape state, actual history, reference images, microscope calibration, hit/miss test와 검출 전후 표본 구분 | schema proposed |
| A1 독립 물성 | 쿠폰 별도 시험: 테이프 완화/압축/박리, 블레이드 표면/하중, 재료 물성; 시험 ID와 데이터 URI 연결 | coefficient pending |
| A2 물리+확률 | 기존 S113 기준 모델과 상태/군집/POD 경쟁 모델 비교. 파라미터를 식별 못하면 복잡도 추가 금지 | math verified 이후에도 calibration 필요 |
| A3 보조 모델 | 국소 FE/점탄성/계면 손상 응답을 선택적으로 오프라인 생성, 직접 실측 응답과 오차 분리, 모든 유효범위 기록 | experimental |
| A4 위험 검증 | H-ADJ와 새로운 lot/blade 전향 holdout, 독립 블록 단위 예측구간/오차/파국 검증 | not yet validated |
| A5 최적화 | 검증된 영역 안의 비용·위험 비교. 독립 검증 이후 AMS 조절 레버 연결 | release only for declared use |

추가 필드(제안): material_test_id, tape_relaxation_id, interface_fracture_test_id, blade_wear_id, geometry_role, load_calibration_id, observation_protocol_id, POD_model_id, physical_damage_events, detected_damage_events, catastrophic_failure, holdout_group_id, validation_context_of_use, acceptance_contract_hash, domain_status. 공정 물리 틱과 사진 샘플링 틱을 분리하며, 점탄성 내부상태, 공구 잠재상태, 군집 효과, 난수 상태를 재생/복원한다. 한 스텝을 여러 개로 분할해도 동일 물리 입력의 거리 적분과 완화 응답이 일치하는지 먼저 확인한다. 검증된 관측량이 최대폭뿐이라면 개별 크기분포, 불량률, 치핑 체적에 임의 숫자를 채우지 않는다.

## 10. 확립·실무·논쟁 및 조사 한계

| 분류 | 이 관점에서의 판정 |
|---|---|
| 확립된 방법 | 독립 물성시험과 별도 반응시험, 크기별 검출확률, 계층·극값 통계의 가정과 수학적 정의. 적용 근거 https://doi.org/10.1080/00218464.2024.2334340 ; https://store.astm.org/e2862-23.html ; https://arxiv.org/abs/2306.06342 ; https://doi.org/10.1016/j.oceaneng.2024.119247 |
| 표준/가이드 실무 | 계측기 교정 및 모델 사용 목적·위험에 따른 신뢰성 증거. https://www.iso.org/standard/78204.html ; https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 조건부 실험 관찰 | 지지와 힘의 영향이 단순 단조가 아닐 수 있음, 미세접촉 반경과 파손 크기의 관계, 재료 미세구조 및 형상별 차이. https://doi.org/10.1016/j.aej.2023.08.004 ; https://doi.org/10.1111/jace.18825 ; https://doi.org/10.3390/lubricants11070297 |
| 논쟁적/불충분 | FEA의 소성영역 길이를 실제 취성 결손과 동일시, 거칠기를 균열 깊이로 일반 환산, 포아송/GPD/계층 conformal의 가정이 실제 다이싱에서 성립한다는 주장. https://doi.org/10.3390/lubricants11070297 ; https://doi.org/10.1016/j.mssp.2022.106525 ; https://arxiv.org/abs/2306.06342 |
| not found | 독립적으로 측정된 Si 테이프 점탄성→치핑 전달계수, POD 및 군집/꼬리 계수, 모든 가공 입력 이력과 개별 영상·기기 불확도를 갖춘 신규 Si 공개 자료, 수치 허용오차와 진정한 사전등록 holdout 결과 |
| 접근 한계 | 공개 원문 및 공식 페이지 우선, 일부 출판사/PMC/figshare에서 재열람 제한. D-A PDF는 p.11 시각 확인, p.9–10 이미지 재호출 실패. 검색 노출 원문/초록과 직접 본문을 등급으로 구분. 실제 실험 또는 신규 데이터 적합 실행 없음 |

결정사항: 단결정 Si 기계식 절삭을 기준으로 선정하고 H-ADJ의 입력 변경, 그룹 분할 및 시험 상태를 설계하였다. 실제 제품 규격, 장비 안전창, 절삭 물리 틱, 불량 비용은 제공받지 않았으므로 가정값을 생산 수치로 확정하지 않았다. 이 보고서는 기존 종합 보고서의 모델을 새로운 방법으로 보완하기 위한 연구 자료이지 실제 공정 정확도를 승인하는 결과지가 아니다.

## 11. 이웃 분야 관점이 바꾸는 것 → 출처 (최종 권고)

| 변경 | 출처 URL | 채택 범위 |
|---|---|---|
| 발생 문턱, 크기, 전체 파괴를 독립 관측 | https://doi.org/10.1111/jace.18825 ; https://doi.org/10.3390/lubricants11070297 | 즉시 스키마 분리; Si 계수 not found |
| 지지 조건을 독립 개입하고 하중과 상호작용 검증 | https://doi.org/10.1016/j.aej.2023.08.004 ; https://doi.org/10.1016/j.jcomc.2021.100144 | 실험 설계 채택; 타 재료 수치 이식 금지 |
| 테이프 점탄성·계면 파괴 독립 계측 | https://doi.org/10.1080/00218464.2024.2334340 ; https://doi.org/10.1016/j.engfracmech.2022.108653 ; https://doi.org/10.1039/D1SM01270C | 필요 시 상태식 확장; 실제 UV tape 계수 미확보 |
| 공구 수명별 직접 계측과 독립 힘 보정 | https://doi.org/10.1016/j.dib.2024.110703 ; https://www.nature.com/articles/s41597-024-04345-2 ; https://doi.org/10.1016/j.jmsy.2023.11.003 | 데이터 계약 및 경쟁 상태 모델 |
| 참 결손과 검사 결손 분리, POD 적격화 | https://store.astm.org/e2862-23.html ; https://ntrs.nasa.gov/citations/20220013822 ; https://www.iso.org/standard/78204.html | 필수 관측 연산자; 검출 계수 not found |
| 큰 결손 꼬리/군집 및 wafer·lot 단위 검증 | https://doi.org/10.1016/j.oceaneng.2024.119247 ; https://doi.org/10.1007/s10182-023-00474-y ; https://arxiv.org/abs/2306.06342 ; https://doi.org/10.1080/01621459.2022.2060112 | 데이터 확보 후 경쟁 적합 |
| 예측 불확도 및 위험 제어 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://www.eurachem.org/index.php/publications/guides/uncertcompliance | 독립 블록 가정 및 사전 판정 계약 |
| 장비 제약과 품질 위험 아래에서 실험/레시피 선택 | https://doi.org/10.1039/D2DD00028H ; https://doi.org/10.1080/24725854.2025.2475505 | 검증된 영역에서만; 최적화≠검증 |
| 사용 목적별 승격 및 H-ADJ 결과 봉인 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 | 채택 계약에 추가; 실제 홀드아웃 미실행 |
