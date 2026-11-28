---
id: F102-webgpt-practice
question_id: F102
domain: factory-sim
source: webgpt-practice
title: 대표 센서를 고른 뒤 고장 신호가 사라지는 조건
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — PCA 대표 센서 단계
---
# F102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F102 연구보고서 — 현장 FDC의 대표 센서 선별, 수집 계획, 검증과 운영 승인

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터 AMS의 PCA 대표 센서 단계. 관점: 산업 표준·현장 업무·벤더 제품·실제 설비 및 공개 산업 시험 데이터. Deep Research 미사용.

## 0. 요약 및 판정

**조건부 채택: PCA로 물리 센서 후보를 설명하고 선별하는 것은 가능하지만, PCA 로딩만으로 실제 감시 채널을 제거할 근거는 부족하다. 현장에서 더 직접적인 근거가 있는 구조는 '계측 및 공정 문맥 계약 → 정상 PCA와 잔차 감시 → 고장 관련성과 중복의 별도 검증 → 설비별 승인 → 변경 및 복귀 관리'이다.**

- SEMI E134는 장비에서 어떤 데이터를 어떤 수집 계획으로 받는지 정하는 인터페이스를 제공한다. E157은 모듈 및 레시피 단계의 문맥을 제공한다. 두 표준은 물리 센서 제거 알고리즘의 성능 인증이 아니다. 출처: https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.cimetrix.com/SEMI-E157-Standard .
- 실제 상용 분석 도구는 로딩·분산을 통한 설명, 다변량 이상 통계, 이상 관측의 변수 기여도를 구분한다. Minitab과 JMP의 공식 문서에는 각각 이러한 기능이 설명돼 있으나 고장별 필수 센서 수를 규정하지 않는다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/multivariate/how-to/principal-components/interpret-the-results/all-statistics-and-graphs/ ; https://www.jmp.com/en/statistics-knowledge-portal/quality-and-reliability-methods/control-charts/multivariate-control-chart ; https://www.jmp.com/support/help/en/19.2/jmp/plot-options.shtml .
- 반도체 현장 출신 Applied Materials 저자 Moyne & Iskandar (2017), Processes는 공정 전문가의 개입, 파형 분할, 특징 선택, 경보 한계 설정을 강조했다. Zhu et al. (2021), IEEE Transactions on Semiconductor Manufacturing은 실제 에처의 감시용 71채널 중 7채널을 선별한 사례에서 분류 오류가 감소했다고 보고했다. 그러나 그 채널 제거 실험의 원시 자료는 비공개이며, PCA 로딩 선정법의 검증도 아니다. https://doi.org/10.3390/pr5030039 ; https://doi.org/10.1109/TSM.2020.3037085 .
- Zhu et al. (2023), 같은 저널의 반도체 사례에서는 동일 센서 축소 후에도 PCA 기반 분류의 총오류가 증가하고 MDA 기반 분류의 총오류는 감소했다. 즉 채널 선별 효과는 후단 분석기와의 조합에 따라 달라진다. https://doi.org/10.1109/TSM.2022.3222475 .
- 공개 유압 시험설비 데이터는 2,205회, 각 60초, 물리 측정 채널 14개와 가상 채널 3개를 제공한다. König & Helmi (2020), Sensors는 밸브 감시에서 17개 입력을 압력 3개로 줄여 재학습해 완전 입력과 동일한 분류 성능을 보고했다. 이 결과를 모든 고장이나 실제 반도체 센서 철거에 일반화해서는 안 된다. https://doi.org/10.24432/C5CW21 ; https://doi.org/10.3390/s20113307 .

기존 일반 보고서 연구를 재탕하지 않기 위해 GitHub master의 research-loop/results/F102/webgpt.md를 읽고 출처 목록을 확인했다(원본 blob SHA bb91424d54b4dac79afc521eee79a99a2184279f). 일반 보고서의 PCA·QR·부분공간·LAM 1997·SECOM·TE 및 합성 실험은 재서술하지 않는다. 신규 표준, 제품 도움말, 2017년 산업 저자 논문, 2021/2023년 반도체 선별 논문, 유압 실험을 중심으로 보강한다. 일반 보고서와 같은 LAM 데이터는 2023년 논문의 후단 분석기별 역전이라는 새로운 결과를 보여주기 위해서만 사용한다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F102/webgpt.md .

근거의 층위: [표준] 공식 공개 범위·판본, [제품] 공식 도움말 또는 벤더 주장(독립 성능 검증 아님), [실측] 연구가 보고한 특정 시험 결과, [관행] 산업 저자의 기술·경험 보고, [제안] AMS를 위한 이 보고서의 규칙 또는 산술, [not found] 공개 근거 미확인. 정식 유료 표준 전문은 구매하지 않았다. 일부 출판사 페이지의 열기 실패(403/429), PMC 보안 화면, ZIP 다운로드 실패가 있어 공개 색인에 제시된 논문 본문·표, 저자 공개 원고, 공식 서지 자료를 함께 확인했다. 두 Zhu 논문은 저자 공개 원고 HTML 전사문을 읽었다. 원본 PDF 페이지 이미지나 원시 측정 데이터에 대한 독립 재현은 수행하지 못했다. 공개 자료의 보편적 산업 채택률이나 권위 있는 성능 보증은 주장하지 않는다.

## 1. (a) 현장에서 무엇을 선정하는가

### 1.1 AMS 현황에서 연구 범위를 정하는 이유

아래는 사용자 제공 내부 측정이며 공개 산업 실측값이 아니다. 내부 자료: 01-FACTORY-SIM-BRIEF.md, 9–32행 및 질문 본문. 공개 URL: not found.

| 평가 항목 | 내부 분자/분모 | 이 연구에서의 의미 |
|---|---:|---|
| 검출 | 59/65 | 이미 상당수 검출; 축소 후 이 분모 유지 |
| 정확한 설비, 단일 응답 | 14/71 | 중요한 식별 병목 |
| 정확한 설비, 복수 허용 | 42/71 | 후보 집합 안에 들어가는지의 별도 지표 |
| 정확한 원인 | 8/71 | 설비 식별과 별개 |
| 연결된 레버 | 7/71 | 조치 가능성과 별개 |
| 실제 해결 | 0/81 | 물리 해소·경제 조건까지 포함한 결과 |
| 최상위 의심 설비 정답 | 16/92 | 별도 평가 모집단 |
| 정답 설비 직접 유지보수의 물리 해소 | 5/5 | 올바른 대상을 지정하면 해소 가능한 제한 사례 |
| 후보 what-if 소요 / 의사결정 예산 | 약 79 s / 120 s | 센서 선정 계산과 물리 실행 시간은 별도 계측 |

서로 다른 분모를 연속 조건부 확률로 곱하지 않는다. 81건에 대한 현행 대표 센서 선택의 개별 성공표, 센서 수, 데이터 속도, 실제 채널별 처리 시간은 not found. 소비재 교체 레버 부재와 자연 종료 사건의 개입 불능은 물리 센서의 정보량 증가만으로 해결된다고 간주하지 않는다.

### 1.2 '대표 센서'를 네 가지 운영 결정으로 분리

[제안] 현장 데이터 계약상 다음 결정을 각각 기록한다. 동일 센서라도 화면 표시에서 제외하는 것, 분석에서 제외하는 것, 수집을 중단하는 것, 현장 장치를 제거하는 것은 다른 변경이다. SEMI E134의 수집 계획·활성화 개념과 Exensio의 기존 수집기 활용 및 오프라인 모델 관리 기능이 이를 분리하는 데 직접적인 실무 근거다. https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.pdf.com/products/exensio-analytics-platform/modules/process-control/ .

| 층 | 결정 | 관측 단위·분모 | 승인 제안 |
|---|---|---|---|
| L0 장치 | 설치/철거 | 실제 계측기 수, 장치별 태그 수 | 설비·안전·품질 담당 별도 변경 승인 |
| L1 수집 | 수집 계획에 채널 및 속도 포함 | 채널-시간, 이벤트/트레이스, byte/s | 장비 부하·재현 로그 확인 |
| L2 분석 | 모델 입력으로 유지/제외 | 물리 채널 ID의 합집합, 특징 수 별도 | 과거·hold-out 성능 검증 |
| L3 제시 | 운영자에게 우선 표시 | 경보 사건/의사결정/화면 항목 | 현장 조치 연결·승인 검증 |

우선 AMS에서 변경하는 것은 L2와 L3다. L0 철거는 이번 연구의 범위 밖이며 L1 최적화도 별도 실험으로 한다. 제어·보호·안전용 센서는 분석에서 낮은 순위를 받아도 제어 경로에 영향이 없어야 한다. IEC 62682:2022는 제어시스템·HMI의 운영자 경보 관리 원칙을 다루며 안전 계통 경보도 범위에 포함한다. 적용 범위는 공정산업의 연속·배치·이산공정이며, TAKT가 실제 인증을 받았다는 뜻은 아니다. https://webstore.iec.ch/en/publication/65543 .

### 1.3 운영 문맥과 결정 시점 정보

[표준/제품] SEMI E120/E125/E164를 포함하는 EDA는 설비 구성요소에 연결된 데이터 수집을 지원하고, E134 DCP(Data Collection Plan)는 이벤트·예외·트레이스 구성을 다룬다. E157은 모듈·공정 작업·레시피·기판 및 단계 실행 문맥에 연결된다. Cimetrix의 E157 설명에는 ModuleID, RecID, RCID 등의 문자열 필드가 있다. https://www.semi.org/en/products-services/standards/information_and_control ; https://www.semi.org/en/about/SEMI_Standards ; https://www.cimetrix.com/SEMI-E157-Standard .

[제안] 센서 레지스트리 및 관측 단위:

| 필드 | 정의 및 단위 |
|---|---|
| asset/module/chamber | 설비 ID, 모듈 ID, 챔버 ID; 상하 관계 |
| source_id, stream_id | 실제 센서 및 개별 보고 채널; 파생·가상·명령값 여부 |
| quantity, unit | 압력 Pa/bar, 온도 °C, 전력 W 등 원 단위; 변환 이력 |
| sample_period, resolution | 초, Hz, 계측 분해능(해당 물리 단위) |
| event_time, available_time | 측정 시각 및 분석기가 실제로 읽을 수 있게 된 시각; 초 또는 UTC |
| state, recipe, step, job, substrate | 당시에 알려진 운전·공정 문맥 |
| quality, calibration, missing | 품질 플래그, 교정 버전, 결측/고착/포화 및 원인 |
| dependency | 파생값이 의존하는 실제 채널 ID, 필수 보호/제어 계통 |
| fault_event_id | 평가용 사후 정답, 실시간 모델 입력 금지 |

선택 시점 t에 허용되는 정보는 다음과 같이 정의한다.

$$
\mathcal I_t=\{x_j(u),q_j(u),s(u),r(u),a_j(u): u\le t,\ a_j(u)\le t\}.
$$

x는 센서값, q는 품질 플래그, s는 운전 상태, r은 당시 공정 문맥, a는 해당 기록이 사용 가능해진 시각이다. u, a, t는 같은 시간 기준으로 기록한다. 훈련·평가에는 사후 고장 라벨을 사용하되 실시간 선택은 미래 정비 결과나 웨이퍼 완료 품질을 볼 수 없다. 레시피의 종료 이후 전체 파형 분석과 진행 중 early warning은 다른 제품 기능으로 표시한다. AMS의 정보 구간에서 결정한 샘플 간격과 창을 초기 비교에서 그대로 유지한다.

## 2. (b) 적용 가능한 표준과 실제 벤더 구현

### 2.1 표준은 무엇을 지지하고 무엇을 정하지 않는가

| 문서·판본 | 공개 확인 범위 | AMS에 적용할 항목(제안) | 출처 |
|---|---|---|---|
| SEMI E134-1225 | 2026-11-29 확인 시 공식 판매 페이지의 현행판; 목적별 데이터 묶음·자동/요청 수집·계획 실행 | 수집 계획 ID, 버전, 활성화 상태, 활성 채널·속도와 전송 지연 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management |
| SEMI E120, E125, E164 | 장비 모델, 자기기술, 공통 메타데이터 | 채널-설비 귀속과 단위 레지스트리 | https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI E157, E90, E116 | 모듈 공정 추적, 기판 추적, 설비 성능 추적 | 레시피 단계·웨이퍼·장비 상태와 이벤트 조인 | https://www.semi.org/en/products-services/standards/information_and_control ; https://www.cimetrix.com/SEMI-E157-Standard |
| SEMI E151, E160 | 데이터 품질 이해 지침 및 품질의 통신 규격이라는 공식 목록 | 데이터 품질을 변수 선택 이유에 별도 포함 | https://www.semi.org/en/products-services/standards/information_and_control |
| ISO 13379-1:2025, 2판 | 기계시스템 진단·상태감시 개념, 기술적 원리와 적용별 진단 접근 선정 | 고장 목표와 적용 범위별 선정 근거 | https://www.iso.org/standard/88027.html |
| ISO 13379-2:2015, 1판, 2025 확인 | 데이터 기반 감시 및 진단 구현 절차 | 진단 모델 관리와 검증 문서 | https://www.iso.org/standard/52258.html |
| ISO 13374-1:2003, 1판, 2025 확인 | 상태감시 정보의 처리·통신·표현을 위한 SW 일반 지침 | 수집→검출→진단→제시의 인터페이스 분리 | https://www.iso.org/standard/21832.html |
| IEC 62682:2022, 2판 | 운영자 경보 및 응답, 이벤트 이력·성능 지표를 포함하는 관리 원칙 | 모델 이상점과 운영자 경보를 분리; 조치와 이력 연결 | https://webstore.iec.ch/en/publication/65543 |

E134를 통해 제어 가능한 범위를 모델 점수에 바로 연동하는 것은 위험하다. 벤더 Cimetrix 문서에 따르면 trace에는 수집 주기와 시작·종료 조건, event에는 발생 시 데이터, exception에는 장비 공급자가 정의한 데이터가 연결된다. 과도한 수집으로 장비 처리 성능이 악화될 수 있어 성능 상태 및 계획 비활성화도 기술한다. 이는 '무조건 모든 신호를 최고 주기로' 수집하지 말아야 할 운영 근거이며 PCA 로딩 절단점을 뜻하지 않는다. https://www.cimetrix.com/semi-e134 .

EDA의 메타데이터 조회→수집 계획 설정/활성화→보고 수신→비활성화 절차는 실제 연결 제품에서 설명된다. https://www.cimetrix.com/InterfaceA . PEER Group은 GEM의 주목적과 별도로 EDA가 대량 데이터 발행 경로를 제공한다고 설명한다. https://www.peergroup.com/resources/semi-standards/eda/ . SEMI의 2026년 중국 DDA 활동 소개도 EDA가 GEM/SECS 또는 GEM300을 대체하지 않는다고 밝힌다. https://www.semi.org/en/standards-watch-2026-aug/dda-task-force-china .

위 표준의 공개 부분에서 특정 PCA 로딩 값, 설명분산 기준, 상관 절단점, 고장 민감도 보존율, 유지해야 할 센서 수를 의무화하는 규정: not found. ASTM, VDA, VDI, SAE에서 이 질문에 직접 적용할 수 있는 물리 센서의 PCA 선택 및 성능 보존 규격: not found(조사 범위 내). 무관한 품질 규격을 PCA 선정의 강제 기준처럼 끌어오지 않는다. E157·E151·E160의 세부 판본 및 유료 전문 조항 단위의 요구사항은 미확인.

### 2.2 벤더가 제공하는 분석 기능과 선정의 한계

| 제품·공식 문서 | 실제 문서에 있는 기능 | 이 질문에 대한 제한 |
|---|---|---|
| Minitab, PCA 해석 가이드(연도 미표시, 2026 열람) | 고유값, 누적분산, score, loading plot, 상관 구조 이상 거리; 중요 로딩 크기는 분야 지식으로 해석 | PC 중요도이지 고장 감시용 센서 제거 보증 아님. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/multivariate/how-to/principal-components/interpret-the-results/all-statistics-and-graphs/ |
| JMP 19.2, 2026-01-13 | 상관/공분산 PCA 및 로딩, Model Driven Multivariate Control Chart의 T²·SPE·Normalized DModX, 기여도 heatmap, 선택 관측·변수별 drill-down | 정상 로딩과 현재 관측의 이상 기여도 분리 가능. 기여도가 원인·조치라는 보증은 없음. https://www.jmp.com/support/help/en/19.2/jmp/principal-components-report.shtml ; https://www.jmp.com/support/help/en/19.2/jmp/plot-options.shtml |
| PDF Solutions Exensio Process Control, 연도 미표시 | 센서 수준 excursion 진단, 드릴다운, 기존 수집기, 오프라인 모델 생성/시뮬레이션, 설정 버전 관리, OCAP, 승인 및 실시간 보고 | 벤더의 기능 소개. 구체 PCA subset 공식·알람별 민감도 및 현장 원시 자료 not found. https://www.pdf.com/products/exensio-analytics-platform/modules/process-control/ |
| Cimetrix/PEER Group, EDA | 수집 요청·활성화와 계측 메타데이터 및 전송 경로 | 수집과 분석의 분리 근거. 최적 센서 목록은 제공된 인터페이스에서 자동으로 결정되지 않음. https://www.cimetrix.com/semi-e134 ; https://www.peergroup.com/resources/semi-standards/eda/ |

PDF Solutions는 6/8/12인치 팹에서 4만 대 초과 제조 장비 관리 규모를 제품 페이지에 명시한다. 이 수치는 벤더 자기 보고의 설치·관리 규모이며 센서 축소 후 검출 정확도의 표본 수가 아니다. 독립 시장점유율·성능 검증은 not found. https://www.pdf.com/products/exensio-analytics-platform/modules/process-control/ .

### 2.3 정상 구조에서의 선별 점수와 사건 시점 기여도를 분리

[확립 및 제안] 정상 훈련 평균과 표준편차로 입력 z를 표준화하고, 공분산 또는 상관행렬의 고유벡터 p_l, 고유값 lambda_l을 얻는다. r개 축을 모은 행렬 P_r, 양의 고유값 대각행렬 Lambda_r에 대해 다음을 저장한다. 상세 수학은 일반 보고서 §2를 참조한다. Minitab과 JMP의 로딩·표준화·기여도 정의와 연결해 구현한다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/multivariate/how-to/principal-components/interpret-the-results/all-statistics-and-graphs/ ; https://www.jmp.com/support/help/en/19.2/jmp/statistical-details-for-contributions.shtml .

$$
h_j=\sum_{\ell=1}^{r}p_{j\ell}^2,\qquad c_j=\sum_{\ell=1}^{r}\lambda_\ell p_{j\ell}^2.
$$

h는 retained 부분공간의 j번째 대각 성분, c는 표준화 입력의 retained 분산 기여다. 둘 다 무차원이며 축의 부호 반전에 불변이다. h는 같은 부분공간 내부 직교회전에도 불변이다. 부호가 바뀌면 정상 복원 및 이상 통계는 그대로여야 한다. 공분산/상관 사용 여부와 로딩이 고유벡터 계수인지 상관 로딩인지 반드시 기록한다. 여러 특징이 한 채널에서 생성되는 경우 각 특징의 h/c를 그대로 센서 개수로 세지 않고 그 원천 채널에 합산하거나 평균한다(선정 기준에 사전 명시).

$$
t=P_r^\top z,\quad T^2=t^\top\Lambda_r^{-1}t,\quad
e=z-P_rt,\quad Q=e^\top e.
$$

정상 모델 바깥의 Q를 별도 감시한다. JMP 제품 문서에서 T² 기여도와 SPE 및 잔차 시각화가 별도 제공된다. 표준화 z의 변수별 기여도를 다음과 같이 분해할 수 있다.

$$
d_j^{T^2}=z_j\sum_{\ell=1}^{r}p_{j\ell}t_\ell/\lambda_\ell,\qquad d_j^Q=e_j^2.
$$

따라서 sum_j d_j^{T²}=T², sum_j d_j^Q=Q이다. T² 기여도는 부호를 가질 수 있으며, 그것이 오류는 아니다. 정상 로딩을 부호 불변으로 쓰라는 규칙을 현재 관측의 signed contribution에 무차별 적용하면 합의 의미가 달라진다. 제품 문서: https://www.jmp.com/support/help/en/19.2/jmp/statistical-details-for-contributions.shtml ; https://www.jmp.com/en/statistics-knowledge-portal/quality-and-reliability-methods/control-charts/multivariate-control-chart . 위 식은 표준화 PCA의 대수적 분해이고, Q를 그대로 벤더별 Normalized DModX와 동일한 수치로 간주하지 않는다.

[제안] 재학습 시 센서 선정의 변화는 다음 두 숫자로 별도 기록한다.

$$
J(S_a,S_b)=\frac{|S_a\cap S_b|}{|S_a\cup S_b|},\quad
d(P_a,P_b)=\frac{\|P_aP_a^\top-P_bP_b^\top\|_F}{\sqrt{2r}}.
$$

J는 선택 집합의 Jaccard 일치율(합집합 비어 있으면 미정의), d는 같은 rank r의 부분공간 불일치다. 둘 다 0~1의 무차원량이다. 축 순서 뒤바뀜·부호 반전으로 가짜 모델 변경을 만들지 않는다. 공정 또는 정비 그룹별 resampling과 상태별 모델로 확인하고, 강한 상관의 센서끼리 그룹 일치율도 낸다. 이러한 안정성 지표와 임계치는 AMS의 제안이며 SEMI 규격 요구가 아니다.

### 2.4 상관·저분산 고장의 실무 처리

JMP의 다변량 관리도 설명은 개별 변수는 정상 범위에 있어도 둘 사이 상관 관계가 깨진 관측을 다변량 이상으로 찾는 예를 제공한다. https://www.jmp.com/en/statistics-knowledge-portal/quality-and-reliability-methods/control-charts/multivariate-control-chart .

[제안 및 대수적 예시] 표준화된 두 센서의 정상 상관을 rho라 두면

$$
\mathrm{Var}(z_1-z_2)=2(1-\rho),\quad
\mathrm{Var}(z_1+z_2)=2(1+\rho).
$$

정상 상관이 매우 높으면 차분의 정상 분산은 작다. 센서 하나만 드리프트하거나 반대 방향으로 변화하는 고장은 이 차분에 드러날 수 있다. 따라서 상관을 중복 제거의 후보 표시로만 사용하고, 두 센서를 모두 유지해야 하는 잔차·물리 대비(contrast)는 별도 보호한다. 장비 입력 명령과 응답값도 구분한다. 예: 전력 지령과 실측 전력, 밸브 명령과 유량 응답의 차이; 실제 12개 공정에서 반드시 필요한 쌍은 설비·레시피·고장 검증에 따라 선정하며 목록을 임의로 확정하지 않는다.

상관의 임계값 대신 두 종류의 검증을 실시한다. (i) 정상 복원 구조는 h/c, QR 또는 그룹 대표 선정으로 평가, (ii) 고장 진단 목적은 실제 알려진 고장·미지 고장·계측기 자체 고장의 감도와 오경보로 평가. 센서 하나의 측정 오류가 시스템의 실제 물리 고장으로 잘못 귀속되지 않도록 sensor-health 상태를 별도 둔다. Helwig et al. (2015), SENSOR 2015가 유압 네트워크에서 센서 자체 offset, drift, noise, peak를 탐지하고 일부 센서 실패의 영향을 보상하는 결과를 보고했다. https://doi.org/10.5162/sensor2015/D8.1 .

## 3. (b,c) 현장 절차·연구 사례와 실제 수치

### 3.1 반도체 공정 전문가와 자동 선별의 역할

Moyne, J. & Iskandar, J. (2017), Applied Materials 소속, Big Data Analytics for Smart Manufacturing: Case Studies in Semiconductor Manufacturing, Processes 5(3), 39. https://doi.org/10.3390/pr5030039 ; https://www.mdpi.com/2227-9717/5/3/39 .

[관행, 2017년 당시] 저자들은 자동 FDC 구성과 공정 전문성의 병행 필요를 산업 협의 경험에 연결한다. 한 현장 배포 경험에서는 단변량 감시의 장비별 설정에 최대 약 2주가 걸릴 수 있다고 보고했다. 파형 전체 통계, 수동 창, 반자동 파형 분할을 비교하고 마지막 방식의 경보 절충이 더 좋았다고 보고했다. 2017년 기술 보고의 공정 수집 속도는 1990년대 1 Hz 미만에서 당시 10 Hz 수준으로 발전했다는 서술이며, 향후 100 Hz는 전망이었다. 특정 전용 센서에는 10 kHz 초과도 언급된다. 현재 모든 팹의 대표값이나 AMS에 지정할 sampling 값은 아니다. 출처: 같은 논문 §2.2, §4.1.

[제안] AMS의 상태 구분→정보 구간→패턴 분화는 유지하고, 대표 센서 후보 단계가 끝나기 전에 엔지니어가 레시피 단계·고장 민감도·수집 품질을 확인하도록 한다. 정상 전체 구간의 설명분산이 아니라 짧은 고장 증상을 포함한 창의 판별력을 검사한다. 이를 현장 기준의 자동 제안 및 검토 흐름으로 만들되 사용자가 임의로 고정한 상위 N개가 선택 로직을 지배하지 않게 한다.

### 3.2 실제 에처 채널 선별: 정상 PCA와 다른 실무 목적

Feng Zhu, Xiaodong Jia, Marcella Miller, Xiang Li, Fei Li, Yinglu Wang, Jay Lee (2021; 온라인 2020), Methodology for Important Sensor Screening for Fault Detection and Classification in Semiconductor Manufacturing, IEEE Transactions on Semiconductor Manufacturing 34(1), 65–73. DOI: https://doi.org/10.1109/TSM.2020.3037085 . 저자 공개 전문: https://www.researchgate.net/publication/345767011_Methodology_for_Important_Sensor_Screening_for_Fault_Detection_and_Classification_in_Semiconductor_Manufacturing .

[실측·공정 연구] 원시 파형을 시간 정렬 커널(TSAK)로 비교하고 클래스 관련성 및 센서 간 중복(mRMR)으로 선택한 뒤 KPCA 시각화와 SVM으로 검사한다. PCA는 주로 시각화·기준 특징 방식에 등장하며 고장 관련성에 대한 선택 근거는 지도학습이다. 에처 사례의 수치는 아래와 같다(표 III·IV 및 §IV).

| 항목 | 값 및 분모 |
|---|---|
| 전체 장비 원시 채널 | 300개 초과 |
| 감시 대상 | 71채널(나머지는 제어 입력으로 구분) |
| 2클래스 표본 | 세정 직후 100회 웨이퍼 run, 세정 직전 100회 |
| 3클래스 표본 | 위 200회 + 중간 상태 100회 |
| GA+mRMR 선정 | 71 중 7채널: 53,16,12,7,25,47,11 |
| 기존 PCA 특징 기반 선정(FeaSet #3) | 53,47,25,7: 4채널 |
| GA+SVM 2클래스 평균 분류 오류 | 축소 전 2.50%, 축소 후 0% |
| GA+SVM 3클래스 평균 분류 오류 | 축소 전 6.10%, 축소 후 2.23% |

7/71 = 9.86%의 감시 채널 유지, 90.14% 제외는 이 논문의 보고 숫자에서 계산한 결과다. 오류율은 3-fold 교차검증에서의 평균이지 고장별 재현율이나 외부 독립 생산 데이터에서의 오경보율이 아니다. 특히 세정 직전/직후는 저자가 부여한 상태 라벨이므로 실제 모든 파티클 고장의 인과적 정답이라는 뜻은 아니다. 원시 proprietary etcher 데이터·채널 이름·단위·독립 챔버 시험·축소 후 클래스별 혼동행렬: not found. 논문은 별도의 공개 데이터도 검토하지만 위 71→7 실험은 비공개 에처 자료라는 점을 구분한다. 선정과 평가를 완전히 독립 외부 챔버에서 반복한 결과도 not found.

[제안] AMS에서는 정상 PCA 점수와 달리 고장 관련성 및 중복을 동시에 확인하는 비교 팔을 둔다. 일반적인 관련성-중복 목적의 간단한 형태를 다음처럼 정의할 수 있다(아래는 원 논문의 커널 mRMR 전체 구현과 동일한 식이라고 주장하지 않는 AMS 구현 후보).

$$
R_j=I(f_j;Y),\quad
D_j(S)=|S|^{-1}\sum_{i\in S}I(f_j;f_i),\quad
j^*=\arg\max_{j\notin S}\{R_j-\beta D_j(S)\}.
$$

I는 이산 확률의 mutual information 또는 훈련에서 정의한 연속 추정량, f는 채널별 과거 창 특징, Y는 개발용 고장 클래스, beta는 무차원 중복 가중치(프로젝트 튜닝 값), S는 이미 선택된 채널 집합이다. S가 비면 D=0으로 둔다. 상호정보량을 자연로그로 계산하면 nat 단위, log2면 bit이다. 높은 정상 상관이라도 실제 고장 분리에서 유용한 쌍은 제거 후보에서 보호한다. 직접 지원되는 원 연구: https://doi.org/10.1109/TSM.2020.3037085 .

### 3.3 같은 채널 축소라도 분석기마다 결론이 달라짐

Feng Zhu, Xiaodong Jia, Wenzhe Li, Min Xie, Lishuai Li, Jay Lee (2023; 온라인 2022), Cross-Chamber Data Transferability Evaluation for Fault Detection and Classification in Semiconductor Manufacturing, IEEE Transactions on Semiconductor Manufacturing 36(1), 68–77. https://doi.org/10.1109/TSM.2022.3222475 ; 공식 서지 https://scholars.cityu.edu.hk/en/publications/cross-chamber-data-transferability-evaluation-for-fault-detection/ ; 저자 공개 원고 https://www.researchgate.net/publication/365462090_Cross-chamber_Data_Transferability_Evaluation_for_Fault_Detection_and_Classification_in_Semiconductor_Manufacturing .

[실측/모의 확장] LAM 9600의 19개 machine-state 신호를 대상으로 도메인 불변 특징을 만드는 MDA(multi-domain discriminant analysis)와 채널 제거를 평가했다. 최종 선택은 #13,#10,#9,#18의 4채널이다. 원고 표 II의 LOOCV 총오류와 오류 성분을 그대로 전사하면 다음과 같다.

| 분석기 | 전 19채널 총오류 | 후 4채널 총오류 | 전 Type I / II | 후 Type I / II |
|---|---:|---:|---:|---:|
| SVM | 12.75% | 14.96% | 0 / 12.75% | 3.94 / 11.02% |
| PCA | 14.96% | 16.54% | 0 / 14.96% | 3.15 / 13.39% |
| KPCA | 15.75% | 13.39% | 1.57 / 14.17% | 4.72 / 8.66% |
| MDA | 1.57% | 0% | 0 / 1.57% | 0 / 0% |

원고에서 Type I/II 성분이 총오류에 합산되는 형태이므로 이를 고장 표본만을 분모로 하는 missed-fault rate 또는 정상 표본만을 분모로 하는 false alarm rate로 그대로 변환하지 않는다. 동일 데이터의 표 II 혼동행렬과 정확한 각 클래스 분모: not found. 4/19 = 21.05% 채널 유지(78.95% 제외)에도 PCA 기반 총오류는 1.58 %p 증가했고 MDA는 1.57 %p 감소했다(본 보고서 산술). 따라서 '채널 수 감소 자체가 정확도 개선을 보장한다'는 결론이 아니다. 원고의 LOOCV 결과를 완전히 미관측 신규 생산 챔버에 대한 검증이라고 부르지 않는다.

같은 논문의 CMU 에칭 데이터에서는 RF forward/reflected power, chamber pressure, 405/520 nm emission, DC bias의 6개 스트림에서 광 방출 2채널을 최종 선택했다. Fig. 9 설명상 두 채널 제거 후 분류 정확도 100%에 도달했지만 다섯 채널 제거하여 한 채널만 남기자 성능이 악화했다. 특히 CMU는 실측 1개 챔버에 진폭 교란·잡음을 추가해 2개 모의 도메인을 만들었으므로 실제 독립 챔버 3개의 실측으로 해석해서는 안 된다. 새 제품군과 충분한 훈련 자료의 한계는 원고 결론에도 나온다. https://doi.org/10.1109/TSM.2022.3222475 .

[제안] AMS의 모델 버전, 운전 상태, 레시피, 챔버·설비 계열을 독립 검증 단위에 포함한다. 대표 센서가 같은 채널이라도 그 후단 분류기·ranking과 결합한 성능을 다시 승인해야 한다. 타 장비에 동일 센서 순위를 복사하지 않는다. 원 논문의 PCA 실패 사례가 직접적인 근거다.

### 3.4 산업 시험설비에서 공개된 센서 실패 대응과 ablation

Helwig, N., Pignanelli, E. & Schütze, A. (2015), Detecting and Compensating Sensor Faults in a Hydraulic Condition Monitoring System, Proceedings SENSOR 2015, D8.1, 641–646. https://doi.org/10.5162/sensor2015/D8.1 ; https://www.ama-science.org/proceedings/details/2077 .

[실측·초록 확인] 유압 계측 네트워크에서 최대 5개 센서의 실패를 상관 구조를 이용해 보상하고 적정 분류 성능을 유지했다고 보고한다. 자동 특징 선택 및 LDA를 사용한다. 논문 다운로드 링크는 실패했으므로 5개의 정확한 조합·분모·조건별 수치와 시험 재현표: not found. 이 결과는 센서 고장 시 fallback 설계의 근거이지 다섯 센서를 임의로 제거해도 된다는 보증이 아니다.

König, Caroline & Helmi, Ahmed Mohamed (2020), Sensitivity Analysis of Sensors in a Hydraulic Condition Monitoring System Using CNN Models, Sensors 20(11), 3307. https://doi.org/10.3390/s20113307 ; https://www.mdpi.com/1424-8220/20/11/3307 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7308971/ ; https://pubmed.ncbi.nlm.nih.gov/32532058/ .

[실측·공개 논문 §7 및 표 5, 7, 10] 논문은 가상 센서를 포함하는 17개 입력의 CNN 기여도를 분석해 실제 채널을 재선별한다. 저자 보고의 기여도 필터 theta>=0.5는 해당 attribution 정의에서의 설정이지 일반 센서 로딩 기준이 아니다.

| 진단 대상 | 원 입력 | 선정 입력 | 축소 재학습 비교의 확인 여부 |
|---|---:|---:|---|
| 밸브 | 17 | 3 (PS1–PS3) | 원문은 전체와 동일 성능이라고 명시; 표 5 전체 입력의 4개 클래스 precision/recall/MCC 모두 1.0 |
| 냉각기 | 17 | 12 | 축소 선정 수만; 축소 재학습 수치 not found |
| 펌프 | 17 | 16 | 축소 선정 수만; 축소 재학습 수치 not found |
| 축압기 | 17 | 9 (가상 효율 SE 포함) | §7은 축소 accuracy 0.993, MCC 0.983이라고 서술 |

축압기의 전 채널 accuracy/MCC는 표 7과 §7 문장 사이에서 0.982와 0.947의 역할이 뒤바뀌어 있다. 따라서 어느 값을 정확한 비교 분모로 채택할지 임의 판정하지 않고, 축압기의 성능 개선 비율 및 축소 후 고장별 recall은 not found로 남긴다. 밸브는 전체 데이터 라벨 기준 정상 1,125사이클과 각 고장 상태 360사이클씩 총 1,080 고장 사이클(3종)이라는 자료는 확인되나 실제 테스트 fold의 고장 분자/분모와 축소 후 원시 예측은 not found. 전체 데이터 라벨 수를 시험 검출 건수로 바꿔 쓰지 않는다. 같은 논문은 밸브 외에 펌프·축압기의 난도가 더 높고 센서 결측에 대한 강건성은 후속 연구로 남긴다.

Tao, Haohan, Jia, Peng, Wang, Xiangyu & Wang, Liquan (2024), Real-Time Fault Diagnosis for Hydraulic System Based on Multi-Sensor Convolutional Neural Network, Sensors 24(2), 353. https://doi.org/10.3390/s24020353 ; https://www.mdpi.com/1424-8220/24/2/353 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10819953/ .

[실측] 실험용 전기유압 subsea 제어시스템 데이터에서 MS-CNN의 시험 정확도 99.40±0.81%, CNN-1 89.55±0.96%, CNN-2 98.30±1.38% 및 표 5의 시험 소요 0.27/0.64/0.39 s를 보고한다. 이 시간은 해당 연구의 시험 처리 시간이며 단일 AMS what-if의 79 s와 비교할 수 없다. 별도 공개 ZeMA 유압 자료 실험의 표 8에서 전체 채널 CNN 대비 축소 MS-CNN의 평균 분류 정확도는 99.66%→99.98%였다. 동일 평가 단위의 축소 후 고장 recall 및 정확한 최종 채널 수·실제 제조 라인 외부 검증 결과는 이번 확인 범위에서 not found. 채널 선별에 지도 학습 특징·RF 중요도·상관 필터를 조합한다. 즉 순수 정상 PCA 로딩이 아니라 실제 목표 분류에 최적화한 방식의 보조 증거다.

### 3.5 산업 수치의 전이 조건

| 수치 | 원래 의미와 범위 | AMS에 그대로 옮기면 안 되는 이유 |
|---|---|---|
| Minitab 80%, 90% | 제품 도움말의 서술용/후속 분석용 설명분산 예시 | 고장 감도·센서 수 규격 아님. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/multivariate/how-to/principal-components/interpret-the-results/all-statistics-and-graphs/ |
| Minitab 로딩 -1~1 | 단위 고유벡터 계수 설명 | 표준화 및 정의를 확인; 고장 임계치 아님. 같은 URL |
| 2017년 10 Hz 및 전망 100 Hz | 산업 저자의 팹 수집 속도 당시 서술/전망 | 2026년 실측값 아님; 짧은 과도·대역폭·공정마다 다름. https://doi.org/10.3390/pr5030039 |
| 에처 71→7, 2-class 오류 2.50→0% | 특정 파티클 축적 상태 분류, CV | 비공개, 사후 라벨, 독립 챔버 검증 없음. https://doi.org/10.1109/TSM.2020.3037085 |
| LAM 19→4 | machine-state 신호 및 MDA 도메인 선별 | 분석기별 오류 방향 다름. https://doi.org/10.1109/TSM.2022.3222475 |
| 유압 밸브 17→3 | 실측 시험설비의 4상태 분류, 압력 채널 | 밸브용 subset이며 펌프·축압기·미지 고장·전체 장비의 subset이 아님. https://doi.org/10.3390/s20113307 |
| 유압 1/10/100 Hz | 각 실제 채널의 측정 주기 | 원 자료 조건 그대로의 관측·고장 시간 척도일 때만 의미. https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems |

고정 로딩 절단점, 고장 민감도 최소값, 안전 센서 철거 가능 비율, 모든 12개 공정의 표준 채널 보존율: not found. 현장 수치와 사전등록 판정 계약은 구분한다.

## 4. (d) 공개 검증 자료, 접근 조건 및 한계

### 4.1 1순위 신규 공개 데이터: ZeMA 유압

Helwig, N., Pignanelli, E. & Schütze, A., Condition monitoring of hydraulic systems [Dataset], UCI의 인용 연도 2015, 등록 2018-04-25. DOI https://doi.org/10.24432/C5CW21 . 공식 페이지 https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems . ZeMA 저자 제공 Zenodo https://zenodo.org/records/1323611 . 관련 원 실험 논문: Helwig et al. (2015), IEEE I2MTC, https://doi.org/10.1109/I2MTC.2015.7151267 . 라이선스 CC BY 4.0, 출처를 표기하면 공유·변형 가능(공식 페이지 명시): https://creativecommons.org/licenses/by/4.0/ .

원 데이터는 2,205회 반복 60 s 부하 주기, 각 파일의 행=주기, 열=주기 내 표본이다. UCI가 표시하는 43,680 features는 독립 물리 센서 수가 아니라 주기별 시점 측정값 총수다.

| 스트림 ID | 입력 수 | 물리량 및 단위 | 표본률 | 주기당 표본 수(산술) |
|---|---:|---|---:|---:|
| PS1–PS6 | 6 | 압력 bar | 100 Hz | 6,000/채널 |
| EPS1 | 1 | 모터 전력 W | 100 Hz | 6,000 |
| FS1–FS2 | 2 | 유량 L/min | 10 Hz | 600/채널 |
| TS1–TS4 | 4 | 온도 °C | 1 Hz | 60/채널 |
| VS1 | 1 | 진동 mm/s | 1 Hz | 60 |
| CE, CP, SE | 3 | 가상 냉각 효율 %, 냉각 전력 kW, 효율 계수 % | 1 Hz | 60/채널 |

출처: UCI Variable Information; 가상/물리 구분은 König & Helmi (2020), 표 1, https://doi.org/10.3390/s20113307 . 합계 7×6000+2×600+8×60=43,680. 실제 물리 채널 14, 가상 3. 가상 스트림은 어떤 물리 입력을 내부적으로 요구하는지 완전한 dependency mapping이 확보되기 전 물리 센서 절감 계산에서 제외한다.

profile.txt의 레이블(공식 UCI):
- 냉각기 효율 100, 20, 3 %.
- 밸브 100, 90, 80, 73 % (전환 상태 등급).
- 내부 펌프 누설 등급 0, 1, 2 (무차원 범주 코드).
- 축압기 압력 130, 115, 100, 90 bar.
- stable flag 0/1(0=안정, 1=정상 상태에 아직 도달하지 않았을 수 있음).

공식 데이터 사전의 값과 논문 장비 설명이 완전히 일치하지 않는 경우 사전의 profile 코드를 판정 계약으로 사용한다. 이 데이터는 실제 센서의 다중 고장 및 강도 변화 자료지만 생산 웨이퍼·수율·정비 조치·경제비용이 없다. 정답 단위는 부하 주기의 상태 라벨이지 서로 독립적인 실제 고장 발생 사건이 아니다. 독립 신규 장비, 명확한 run/block ID 및 실제 레시피의 이력은 not found. 인접 주기를 무작위로 흩뿌리는 split은 쉽게 성능을 과대평가할 수 있으므로 그룹 검증 및 별도의 알려지지 않은 강도 테스트를 제안한다.

원 ZIP 링크: https://archive.ics.uci.edu/static/public/447/condition%2Bmonitoring%2Bof%2Bhydraulic%2Bsystems.zip . 공식 페이지 표시는 73.1 MB. 웹 도구는 용량 초과로 실패했고 실행 환경에서 DNS 해석도 실패했다. 실제 SHA-256·raw parser 결과·독립 재학습 시험 수치: not found. Zenodo 페이지는 검색 색인에서 확인됐으나 열기 시 429였다. 이 보고서는 파일 배포 및 논문 ablation 존재를 확인하고, 아래 재실행 방법을 제공하지만 원 데이터 실행 결과를 창작하지 않는다.

### 4.2 반도체 교차검증 보조: CMU Wafer 다중 스트림

Zhu et al. (2023)의 6→2 채널 선별 실험은 일반 보고서에서 다루지 않은 신규 분석 근거다. 원 자료의 물리적 의미 및 6개 변수는 저자 원고에서 확인했다. Olszewski, R. T. (2001), Generalized Feature Extraction for Structural Pattern Recognition in Time-Series Data, Carnegie Mellon University 박사논문, 제공자 주소 http://www.cs.cmu.edu/~bobski (현 원본 데이터의 접근·이용 허가 확인 not found). 재배포 대안의 제공자 문서 https://ls.home.amu.edu.pl/mfds.pdf 는 다중 스트림 Wafer를 1,194개 표본, 정상 1,067/이상 127, 6변수, 각각 198 시점으로 길이 연장한 형태로 기술한다. 별도 변환본 안내 https://zenodo.org/records/10839966 . 원 저자의 raw 물리 파형과 동일한 전처리·분할·라이선스라고 확정할 수 없다. 특히 https://zenodo.org/records/11198387 는 univariate UCR Wafer로 명시돼 있으므로 6개 동시 스트림 제거 실험에 그대로 쓰면 안 된다.

위 제공자 패키지 PDF의 전사 정보는 검색에서 확인했지만 PDF 원본 페이지를 별도로 분석하지 않았으며, 패키지 내 데이터 자체의 상업적 재사용·원 논문 정확한 6채널 원본 파일과의 일대일 동일성은 not found. 우선 검증 데이터로는 라이선스가 명시된 ZeMA를 택하고 CMU는 원본 권리 및 데이터 구조 확인 후 보조 검증으로만 쓴다.

## 5. (e) 보존 고장 민감도/유지 채널을 이용한 재현 가능한 비교

### 5.1 판정 지표의 정확한 분모

[제안] F는 시험 고장 클래스 집합, E_f는 해당 클래스 평가 사건, N0는 정상 결정 기회 집합, S는 유지 물리 채널 집합, B는 전체 입력 또는 현행 기준 팔이다. 사건 내 중복 경보는 사전 정의한 병합 규칙에 따른다. 고장 검출은 결정 시점부터 허용 지연 L 이내이고, 고장 전 알람을 정답으로 바꾸지 않는다.

$$
D_f(S;L)=\frac{\sum_{e\in E_f}1\{\text{허용 시간 안에 검출}\}}{|E_f|},\qquad
D_{\rm macro}(S)=\frac{1}{|F|}\sum_{f\in F}D_f(S;L).
$$

$$
FAR(S)=\frac{\text{정상 창에서 거짓 경보가 발생한 창 수}}{|N_0|},\qquad
R_f(S)=\frac{D_f(S)}{D_f(B)},\quad
RFSC_f(S)=\frac{R_f(S)}{|S|}.
$$

$$
\eta_f(S)=D_f(S)/|S|,\qquad
G_f(S)=RFSC_f(S)/RFSC_f(B).
$$

D, FAR, R은 무차원; RFSC와 eta는 채널당 무차원 비율(1/channel); G는 기준 대비 배수. E_f 또는 N0가 비어 있거나 기준 민감도 0이면 해당 비율은 not found/undefined로 보고한다. E_f의 분모를 팔별로 변경하거나 missing 채널 때문에 제외한 고장을 정상으로 계산하지 않는다. 기계마다 물리 센서 개수와 통신 스트림 개수가 다르면 RFSC_phys와 RFSC_stream을 각각 기록한다. 어떤 가상 센서를 유지할 때 필요한 물리 채널까지 합집합으로 센다.

또한 정답 설비가 1위인 사건 수/설비 정답 평가 대상 사건 수, Top-k 후보 포함률, 고장별 경보 지연(s), 정상 가동 시간당 운영자 경보 수(events/hour), 채널 누락률, 처리 시간 p50/p95(s)를 기록한다. IEC 62682의 경보 및 응답·이력·성능 관리 범위, Moyne & Iskandar의 ROC 한계 선택에 대한 산업 설명과 정합되도록 설계하되 위 식 자체를 표준의 의무 지표로 주장하지 않는다. https://webstore.iec.ch/en/publication/65543 ; https://doi.org/10.3390/pr5030039 .

### 5.2 공개 논문 숫자의 재계산 — 실행 없이 재현 가능

König & Helmi (2020) 표 5 및 축소 검증 서술의 밸브 결과만 활용한다. 전체 모델의 밸브 세 가지 고장 상태별 recall 1.0, 축소 모델의 결과가 동일하다는 저자 서술에 조건부로 D_macro=1.0을 사용한다. 고장별 축소 표나 시험 예측을 독립 확보한 것은 아니다. 비교 분모는 모델 입력 스트림 수이다.

| 밸브 감시 팔 | m(입력) | 논문 기반 D_macro | R_macro | RFSC_macro(1/channel) |
|---|---:|---:|---:|---:|
| 전 입력 CNN | 17 | 1.0 | 1.0 | 1/17=0.058824 |
| PS1–PS3 축소 CNN | 3 | 1.0(저자 동일 성능 서술) | 1.0 | 1/3=0.333333 |

G=17/3=5.6667, stream 감소 14/17=82.35%. 물리 입력 수만 세면 14→3이고, 전체 모델 가상 채널의 계산에 14개 물리 채널 이외의 숨은 계측이 필요하지 않다는 가정 하에 14/3=4.6667배다. 이 가정은 완전한 의존성 사전으로 확인해야 한다. 고장별 시험 분자/분모, 독립 hold-out 및 공통 FAR에서의 재비교는 not found. 밸브 결과는 같은 자료·목표에서 축소가 가능한 사례이며 다른 고장·데이터의 사전 보증이 아니다. 출처: https://doi.org/10.3390/s20113307 .

추가로 Zhu et al. (2021)의 GA+SVM 2-class 분류 정확도 기준 계산을 하면 A_full=0.975, A_subset=1.000, 71→7. 따라서 A_subset/A_full/7=0.14652/input, A_full/A_full/71=0.01408/input. 단 이는 **정확도 보존율/채널**이지 RFSC가 아니다. 유형별 recall 없이 정확도를 고장 민감도로 부르지 않는 이유다. 출처: https://doi.org/10.1109/TSM.2020.3037085 .

### 5.3 신규 공개 데이터 비교 실행 계약 — 실제 실행 결과 not found

다음은 재실행할 수 있는 AMS 모사 비교이며 기존 F102 합성 실험을 재탕하지 않는다. 물리 채널 14개만 비교하고 동일 60초의 주기 종료 판단을 대상으로 한다. 3개의 특징(mean, standard deviation, end-minus-start)을 원 물리 채널별로 계산한다. 센서별 3개는 동일 물리 센서 하나로 센다. 실제 AMS의 실시간 짧은 창, 각 고장 onset 및 설비 선택과는 별도다.

데이터의 원 주기 순서가 실제 연속 시간이나 독립 생산 배치라는 것은 not found. 임시로 인접 30주기 블록을 같은 split에 둔다. 고정 난수 102, 여섯 fold 중 3개 fit, 1개 정상 보정, 1개 개발, 1개 hold-out. 블록 크기와 분할은 이 보고서의 제안이지 표준값이 아니다. 밸브의 가장 심각한 코드 73은 알려지지 않은 severity로서 fit/cal/dev에서 모두 제거한다. hold-out 73이 없거나 다른 클래스가 없으면 해당 지표는 미정의로 남긴다. train에서 밸브 정상 100은 타 부품 상태가 섞여 있는 조건부 정상이다. 따라서 얻는 결과는 밸브 판별력이며 전체 장비 정상/이상 진단이 아니다. 다른 부품 고장 조합과 stable flag 별 성능을 후속 검증에서 분리해야 한다.

비교 팔:
- Full: 물리 14개. 정상 PCA의 rank도 개발에서 튜닝.
- PCA-loading: 동일 특징에 대해 정상 PCA의 고유값 가중 제곱 로딩을 센서별로 합쳐 순위.
- Group-RFE: 개발에서 정상 FAR과 알려진 밸브 강도별 민감도를 기준으로 한 채널씩 제거, 다시 모델 적합.
- Pressure-only: PS1–PS3, 위 논문 사례를 차용한 외부 벤치마크.
- Random: 동일 채널 예산의 고정 seed 무작위 선택.
- 모든 팔은 T²와 Q를 결합하고 같은 정상 보정 자료에서 같은 알람 목표를 적용한다. 개발 기준에서 FAR이 높은 방법을 후순위로 한다. hold-out에서는 재보정하지 않는다.

아래 코드에서 1% 정상 창 알람 보정 및 2% 개발 상한, rank 후보, 30주기 그룹 크기는 재현을 위한 연구용 설계값이다. AMS 현장 의무 임계값은 아니다. NumPy/Pandas 사용; 실행 환경에서 데이터 다운로드 실패로 실데이터 코드 미실행. 실행 시 압축을 해제하고 파일이 모인 디렉터리를 인수로 전달한다. 실제 실행 환경, 패키지 버전, ZIP hash, 결과표는 실행자가 기록한다.

~~~python
# python f102_practice.py /path/to/unzipped/dir
import sys, hashlib
from pathlib import Path
from functools import lru_cache
import numpy as np

root = Path(sys.argv[1])
ids = [f"PS{i}" for i in range(1,7)] + ["EPS1","FS1","FS2"] + [
    f"TS{i}" for i in range(1,5)] + ["VS1"]
p = len(ids)
all_ids = tuple(range(p))
def read(name):
    paths = sorted(root.rglob(name + ".txt"))
    if len(paths) != 1:
        raise ValueError((name, paths))
    f = paths[0]
    # Stream hashing keeps the audit reproducible without loading duplicate bytes.
    h = hashlib.sha256()
    with f.open("rb") as b:
        for chunk in iter(lambda: b.read(1024*1024), b""):
            h.update(chunk)
    print("sha256", f.name, h.hexdigest())
    return np.loadtxt(f)
profile = read("profile")
y = profile[:,1].astype(int)   # target: valve state
n = len(y)
assert n == 2205
assert set(np.unique(y)) == {100,90,80,73}
features = []
for j, s in enumerate(ids):
    a = read(s)
    expected = 6000 if j <= 6 else (600 if j <= 8 else 60)
    assert a.shape == (n, expected)
    features.append(np.column_stack((a.mean(1), a.std(1),
                                    a[:,-1]-a[:,0])))
    del a
X = np.stack(features, axis=1).reshape(n, p*3)
assert np.isfinite(X).all()
print("numpy", np.__version__)
rng = np.random.default_rng(102)
block = np.arange(n)//30
blocks = rng.permutation(np.unique(block))
groups = np.array_split(blocks, 6)
fit = np.flatnonzero(np.isin(block, np.concatenate(groups[:3]))
                     & (y == 100))
cal = np.flatnonzero(np.isin(block, groups[3]) & (y == 100))
dev = np.flatnonzero(np.isin(block, groups[4]) & (y != 73))
test = np.flatnonzero(np.isin(block, groups[5]))
assert len(set(block[fit]) & set(block[test])) == 0
assert len(set(block[cal]) & set(block[test])) == 0
assert len(set(block[dev]) & set(block[test])) == 0
assert len(fit)>20 and len(cal)>20
assert all(np.any(y[dev]==k) for k in (100,90,80)), \
    "known development state absent; protocol not evaluable"
print("counts by split",
      [{k:int(np.sum(y[a]==k)) for k in (100,90,80,73)}
       for a in (fit,cal,dev,test)])
mu = X[fit].mean(0)
sd = X[fit].std(0, ddof=1)
# For zero-variance features use a fixed finite scale, retain Q.
# Scale 1 is in original feature units; audit these separately.
print("constant features", np.flatnonzero(sd==0))
sd[sd==0] = 1.
Z = (X-mu)/sd

def basis(A):
    v,U = np.linalg.eigh(A.T@A/(len(A)-1))
    return v[::-1], U[:,::-1]

lam,U = basis(Z[fit])
rload = max(1, min(len(lam)-1, int(np.searchsorted(
    np.cumsum(lam)/lam.sum(), .90)+1)))
c = (U[:,:rload]**2*np.maximum(lam[:rload],0)).sum(1)
order = np.argsort(-c.reshape(p,3).sum(1), kind="stable")

def counts(a, pred, k):
    mask = y[a]==k
    return int(pred[mask].sum()), int(mask.sum())

def rate(pair):
    a,b = pair
    return a/b if b else np.nan

def known_score(a,pred):
    far = rate(counts(a,pred,100))
    rr = [rate(counts(a,pred,k)) for k in (90,80)]
    # Among feasible methods prioritize worst known fault recall.
    return (far<=.02, min(rr), np.mean(rr), -far)

@lru_cache(None)
def model(S, rank):
    cols = [3*j+q for j in S for q in range(3)]
    v,U = basis(Z[fit][:,cols])
    r = min(rank, len(cols)-1, int((v>1e-9).sum()))
    def stat(a):
        z = Z[a][:,cols]
        t = z@U[:,:r]
        t2 = (t*t/v[:r]).sum(1) if r else np.zeros(len(a))
        q = ((z-t@U[:,:r].T)**2).sum(1)
        return np.column_stack((t2,q))
    scale = np.maximum(np.quantile(stat(fit),.99,axis=0),1e-12)
    h = np.quantile((stat(cal)/scale).max(1),.99)
    def pred(a):
        return (stat(a)/scale).max(1)>h
    # No test values used in tuning.
    return known_score(dev,pred(dev)), pred

@lru_cache(None)
def best(S):
    ranks = sorted(set(min(k,3*len(S)-1) for k in (1,2,4,8,12)))
    rank = max(ranks,key=lambda k:model(S,k)[0])
    return rank, model(S,rank)[0]

# RFE on development only; retain entire budget curve.
path = {p:all_ids}
S = all_ids
while len(S)>1:
    candidates = [tuple(j for j in S if j!=i) for i in S]
    S = max(candidates,key=lambda s:best(s)[1])
    path[len(S)] = S

B = all_ids
def results(S):
    rank, _ = best(S)
    pred = model(S,rank)[1](test)
    out = {k:counts(test,pred,k) for k in (100,90,80,73)}
    known = np.mean([rate(out[k]) for k in (90,80)])
    novel = rate(out[73])
    return rank,out,known,novel

_,bcount,bd,bnovel = results(B)
print("Full", len(B), bcount)
def report(name,S):
    rank, cnt, d, novel = results(S)
    rel = d/bd if bd>0 else np.nan
    print(name, [ids[j] for j in S], rank, cnt,
          "known_macro",d,"novel_73",novel,
          "FAR",rate(cnt[100]),"RFSC_known",rel/len(S),
          "RFSC_novel",(novel/bnovel/len(S) if bnovel>0 else np.nan))
for m in range(1,p+1):
    report("loading",tuple(sorted(order[:m])))
    report("RFE",path[m])
    for q in range(5):
        report("random",tuple(sorted(rng.choice(p,m,replace=False))))
report("pressure-only",(0,1,2))
~~~

코드의 목적은 새로운 방법이 실제 데이터에서 우월하다고 미리 선언하는 것이 아니라 비교 전부를 반복할 수 있게 하는 것이다. 고장 73의 감도는 새로운 강도(동일 밸브 고장 종류의 심각도) 일반화이지 완전히 새로운 물리 고장 유형에 대한 일반화가 아니다. 독립 미지 원인 및 신규 설비는 추가 AMS 실험으로 확인한다. 이 코드에서 pressure-only 논문 모델은 CNN이 아니라 공통 PCA detector를 사용하므로 원 논문 정확도 재현이 아니라 센서 집합의 전이 여부 검사다. 차분을 추가하는 경우도 원 채널의 합집합 예산을 동일하게 적용한다. 코드의 테스트 결과 및 성능 추정: not found.

### 5.4 TAKT 실험 및 운영 승인 계약

[제안] 62개 pinned moment와 81개 사건은 현재까지 개발·분석에 노출됐으므로 개발셋으로 간주하고 기존과 다른 seed 및 장비/레시피/정비 주기와 적어도 하나의 미지 고장 유형을 확인용으로 동결한다. 독립 자료 존재 및 개수: not found. 현행 센서 budget이 확인될 때까지 특정 N개를 고정하지 않고 유지 채널 수별 Pareto 곡선을 작성한다.

| 단계 | 검증할 조치 |
|---|---|
| A. 그림자 감시 | 원 센서 로그·기존 모델 유지. 선택 결과만 별도 재생 |
| B. 채널 mask 실험 | 현행 AMS, full, loading, fault-aware/RFE, pressure/physics 보호 또는 random을 같은 seed·사건에 비교 |
| C. 운영 조건 | 새로운 레시피/모듈/교정 이후·짧은 사건·센서 오류와 데이터 지연 시험 |
| D. 후단 점검 | 설비 Top-1/복수 후보, 원인, 레버 연결 및 실제 물리 해소·경제성을 분리 |
| E. 배포 승인 | 기존 설정 버전, 근거 표, 폐기 채널 목록, 담당자 승인, 복귀 조건 저장 |
| F. 수집 최적화 | L2/L3 통과 후 별도 DCP 수집 속도·전송량 실험; 장치 제거는 별도 검토 |

현행 기준과 full 모두 충분히 튜닝하되 선택기 변경 외의 후단 모듈은 첫 실험에서 동일하게 고정한다. 데이터가 분석에서 제외됐는데 파생변수나 PCA score를 통해 우회 입력되지 않게 의존성을 추적한다. 모든 팔에 동일한 정상 오경보 기준·검출 시간 제한·알람 병합·고장 중요도를 사용한다. 통계 비교의 독립 단위는 이벤트 내부 tick이 아니라 시드/실행·실제 공정 배치로 정의하고 paired block bootstrap 등으로 차이의 불확실성을 구한다. 실제 지연 허용값, 중요도 가중치, 통과 마진은 프로젝트 판정 계약이 필요하며 외부 표준의 수치로 대체할 수 없다.

검출률/채널 지표가 좋은 것만으로 통과시키지 않는다. 다음 중 하나면 채택을 기각하거나 보류한다.

1. 고장별 최소 보존 감도, 정상 FAR 또는 지연 조건을 만족하지 않음. 샘플이 너무 적어 보존 여부를 입증 못해도 보류.
2. 기존보다 전체 검출은 좋아 보이지만 중요 고장 또는 미지 유형에서 실제 미검출 증가.
3. 정확한 설비 Top-1·원인 및 조치 연결이 악화. 특히 14/71 및 16/92의 현재 병목을 감추는 집계 금지.
4. 제어·보호 계통이나 차분/잔차 감시를 필요로 하는 물리 신호가 손실되거나 가상 센서가 제외 원천에 의존.
5. 수집·분석 처리 비용 감소가 없거나, 모델 재학습 때마다 선택 변경으로 운영 위험이 커짐.
6. 신규 장비·상태·레시피에서 선택 기준이 전이되지 않거나, 독립 센서 실패 후 검증된 fallback이 없음.

선택기 성능은 사용 가능한 채널, timestamp, 데이터 품질의 문제와 함께 감시한다. Cimetrix의 E134 계획 상태 및 Exensio의 설정 버전·승인·OCAP 기능이 운영 변경 관리의 직접 근거다. https://www.cimetrix.com/semi-e134 ; https://www.pdf.com/products/exensio-analytics-platform/modules/process-control/ . IEC 62682 경보 관리와 ISO 진단 지침은 경보 응답 및 진단 방법 선택의 상위 근거이며 수치 통과 조건은 이 연구의 설계다. https://webstore.iec.ch/en/publication/65543 ; https://www.iso.org/standard/88027.html .

### 5.5 계산 비용·현장 작업량을 분리

수집 대역폭의 1차 추산(제안):

$$
B_{\rm payload}=\sum_{j\in S} f_j b_j,\qquad
T_{\rm decision}=T_{\rm acquire}+T_{\rm features}+T_{\rm select}+T_{\rm rank}+\sum_{i=1}^{n_{\rm eval}}T_{\rm whatif,i}+T_{\rm overhead}.
$$

f_j는 Hz(표본/s), b_j는 byte/sample, B는 byte/s; 타임스탬프·프로토콜 헤더·압축 등은 별도 실측. 모든 T는 s, n_eval은 실제 평가 후보 수. 이 식은 시간 성분이 직렬인 경우이며 병렬 실행은 wall-clock critical path를 따로 계측한다. 유압 100 Hz와 1 Hz 입력은 같은 채널 하나라도 데이터량이 100배 다를 수 있다(동일 bytes/sample이라는 계산 가정). 센서 수 절감률과 실제 대역폭 절감률은 동일하지 않다. 수집 부하를 조절할 수 있다는 실무 근거: https://www.cimetrix.com/semi-e134 .

AMS의 79 s what-if가 대표 센서 축소로 빨라지는지: not found. 선택과 ranking 계산이 빨라져도 물리 모의 실행 자체가 그대로라면 120초 안에 후보 평가 수가 늘어난다고 주장할 수 없다. 그 문제는 상태 재사용·부분 모의·후보 탐색 등 별도 연구로 다룬다.

## 6. 산출물 설계와 미확인 사항

[제안] SensorSelectionApproval 레코드에는 scope(asset/module/state/recipe/step), registryVersion, dcpVersion, currentModelHash, candidateModelHash, physicalSources, virtualDependencies, featureDefinitions, protectedSources, modelType, PCA convention, rank, sign/rotation test, normal coverage, selection stability, dev/test split hashes, per-fault counts, FAR, RFSC, alarm latency, Top1 equipment, cost and latency, approvalOwner, fallbackVersion, reason, status를 저장한다. 이 명세는 AMS를 위한 제안이며 SEMI E134 준수 구현을 증명하는 형식은 아니다.

| 확인 요구 | 판정 |
|---|---|
| 현장 표준에서 보편적인 PCA 로딩/상관/설명분산에 의한 센서 제거 기준 | not found |
| 주요 상용 FDC 내부 selector 공식과 독립적으로 재현 가능한 센서 제거 성능표 | not found |
| 모든 12공정에 대한 동일 감도·적정 채널 수·절감 비용 | not found |
| 에처 71→7 원시 데이터, 센서 이름, 권리, 외부 신규 챔버 재시험 | not found |
| Zhu 2023 CMU의 실측 신규 챔버 검증 | not found; 2개 추가 도메인은 모의 |
| 유압 센서 원 ZIP 해시, 파싱 및 본 보고서의 held-out 재실행 | not found; 크기/DNS 제한으로 다운로드 실패 |
| König & Helmi의 축압기 accuracy/MCC 정확한 전후 일치 | not found; 본문과 표 7 수치 역할 충돌 |
| 동일 조건 축소 후 고장별 recall/오경보 원시 예측 | not found; 밸브는 저자 동일 성능 서술을 조건부 사용 |
| 실제 제품의 현행 채널 목록·보호 센서·채널별 속도·비용 | not found |
| 센서 축소가 79초 개입 평가 비용·실제 0/81 해소에 미치는 영향 | not found |
| 정식 유료 표준 조항별 준수 판정 | not found; 공개 범위만 확인 |

이 보고서는 별도 현장 자료가 지정되지 않아 유압 시험설비를 새 공개 비교의 주 자료로 선택했다. 가상 센서는 물리 예산 검증에서 제외했고, 30주기 블록·seed·강도 73 hold-out·정상 경보 목표·모델 비교 팔은 재현을 위한 제안이다. 공개 자료는 전문 검색 및 저자 원고·공식 도움말을 활용했으며 일부 본문 열기 제한이 있었다. 모든 실제 수치는 보고 출처에서 가져오거나 명시적으로 산술한 값이며 데이터에서 새로 학습한 실측 결과는 아니다.

## 7. 이 관점에서 우리 사례에 바뀌는 권고 → 지원 출처

| TAKT/AMS 변경 | 근거 URL |
|---|---|
| 물리 장치 제거가 아니라 분석 mask부터; 수집 계획과 분석 및 제어를 독립 버전으로 관리 | SEMI E134 https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.cimetrix.com/semi-e134 |
| 센서 ID를 모듈/챔버/레시피/작업·문맥 및 품질에 귀속 | SEMI https://www.semi.org/en/products-services/standards/information_and_control ; https://www.cimetrix.com/SEMI-E157-Standard |
| 정상 loading과 사건 T²/SPE 기여도 구분, 부호 불변 및 잔차 감시 유지 | Minitab https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/multivariate/how-to/principal-components/interpret-the-results/all-statistics-and-graphs/ ; JMP https://www.jmp.com/support/help/en/19.2/jmp/statistical-details-for-contributions.shtml ; https://www.jmp.com/en/statistics-knowledge-portal/quality-and-reliability-methods/control-charts/multivariate-control-chart |
| 공정 문맥·파형 창·고장 관련성과 중복을 결합한 선별 및 현장 검토 | Moyne & Iskandar (2017) https://doi.org/10.3390/pr5030039 ; Zhu et al. (2021) https://doi.org/10.1109/TSM.2020.3037085 |
| 분석기별 효과 역전을 검사하고 신규 장비/레시피 검증 전 복사 금지 | Zhu et al. (2023) https://doi.org/10.1109/TSM.2022.3222475 |
| 공개 유압 채널 축소 및 고장별 RFSC 비교, 미지 강도/센서 결함 fallback | Helwig et al. (2015) https://doi.org/10.5162/sensor2015/D8.1 ; UCI https://doi.org/10.24432/C5CW21 ; König & Helmi (2020) https://doi.org/10.3390/s20113307 ; Tao et al. (2024) https://doi.org/10.3390/s24020353 |
| 오프라인 검증·설정 버전·승인·OCAP·경보 이력과 복귀 | PDF Solutions https://www.pdf.com/products/exensio-analytics-platform/modules/process-control/ ; IEC 62682 https://webstore.iec.ch/en/publication/65543 ; ISO 13379-1 https://www.iso.org/standard/88027.html ; ISO 13374-1 https://www.iso.org/standard/21832.html |
