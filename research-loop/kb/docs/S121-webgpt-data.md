---
id: S121-webgpt-data
question_id: S121
domain: semiconductor-processes
source: webgpt-data
title: 패키지 마킹 가독률과 트레이 추적 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MARK_PACK 행의 공정 모델·실측 연결 한계
---
# S121 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S121 보완 연구 보고서 — 마크 판독성과 트레이 식별 연속성을 검증할 재사용 가능한 증거

- 조사일: 2026-11-29 (한국 시간).
- 대상: 반도체 후공정 final test → mark & pack, 개별 패키지의 Data Matrix ECC 200 직접 마킹(DPM), 판독, 트레이 적재, 품목–슬롯 대조. OCR, 릴 포장 및 다이 내부 관계는 별도 프로파일로 유보한다.
- 기존 종합 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S121/webgpt.md (읽은 blob SHA 33e4bd54e870674c61952de62c869c880c495347). 종합 보고서의 표준 설명, Axicon 성적서, Sales-Contini 실험, Karrach & Pivarčiová 보충 이미지, 반도체 EPTC 논문, TI 트레이 도면, E142 데모를 재조사 결과인 것처럼 반복하지 않는다. 아래에서는 추가 자료의 취득, 권리, 재현성, 데이터 계약 및 검증 한계를 다룬다.
- 증거 구분: **확립**은 공개 원자료의 관측 또는 규격/정의, **실무**는 제공자 권고와 배포 사례, **제안**은 우리 엔진용 시험 계약, **미확립**은 실제 패키지에 대한 일반화가 입증되지 않은 경우다. **not found**는 검색 및 접근 범위에서 확인하지 못했다는 뜻이다.
- 방법: 공개 웹 검색과 원문 페이지 열람, 공개 GitHub 자료의 README·파일 목록·일부 원자료 행·릴리스 메타데이터 확인. Deep Research 미사용. ZIP/대규모 영상은 다운로드하거나 디코더를 실행하지 않았고 물리 계측도 수행하지 않았다. 따라서 아래 결과는 제공자의 보고값과 그 메타데이터를 검토한 것이며 새로운 측정 성적서가 아니다.

## 0. 핵심 결론 — 실행 검증과 물리 검증은 다르다

**제안: 광학 판독 모형을 실측 조건표 또는 소수 계수의 조건부 확률표로 만들고, 트레이 신원 연속성은 별도의 이산 이벤트 원장으로 만든다.** 이 시각에서 가장 중요한 것은 표준을 더 많이 열거하는 일이 아니라, 각 구성 요소를 독립적으로 시험할 수 있는 데이터 묶음을 확보하고 어느 수준의 검증인지 표시하는 것이다.

| 증거 층 | 지금 확보 가능한 자료 | 판정 |
|---|---|---|
| V0 부호화/복호화 정답 | ZXing blackbox, libdmtx, ZXing-C++ | 도입 가능: 버전 고정 회귀시험 |
| V1 합성 광학 입력–출력 | libscanner 1,368장 벤치마크 | 도입 우선: 입력 교란별 디코더 성능 검증. 생산계수 아님 |
| V2 실제 촬영 영상 | Dynamsoft 경사·다중 코드, BarBeR, 산업 DM 후보 | 데이터 이용 권리 및 참조 문자열 확인 후 시험 |
| V3 검증기 계측 표준물 | Applied Image 실물 카드 및 Cognex 시험 절차 | 구입·독립 교정 후 계측 검증. PDF만으로 불가 |
| V4 이벤트 문법/오류 처리 | GS1 EPCIS 예제, OpenEPCIS test resources 및 generator | 맵 연계/원장 회귀 시험에 활용. E142와 동일하지 않음 |
| V5 실제 반도체 제품·트레이 | 독립 참조 ID, 물리 포켓 실측, grade, 판독 이력, 전후 맵을 연결한 자료 | not found. 별도 취득 전 현장 수치 정확도 승인 보류 |

근거: https://github.com/zxing/zxing/tree/master/core/src/test/resources/blackbox ; https://github.com/libscanner/datamatrix-benchmark ; https://github.com/Dynamsoft/datasets-from-dynamsoft ; https://ditto.ing.unimore.it/barber/ ; https://www.appliedimage.com/product/conformance-calibration-standard-test-card-for-iso-iec-data-matrix-and-gs1-datamatrix-symbol-verifiers-ai-ccs-dm-e24/ ; https://ref.gs1.org/docs/epcis/examples ; https://github.com/openepcis/openepcis-test-resources . 표의 도입 여부는 본 보고서의 제안이다.

## 1. (a) 재사용 자료를 분류하기 위한 공정 경계와 계측 사전

기존 보고서의 물리 경계를 유지하되, 증거 수집의 시작을 실제 품목 참조 ID와 마킹 명령의 기록 시점, 종료를 독립 슬롯 감사 및 출하 승인 시점으로 둔다. 원본 표면 영상/검증기 기록과 생산 판독 이벤트는 별도 테이블로 저장한다. 이 설계의 규격 기반은 https://www.iso.org/standard/87123.html 및 https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping 이며, 공개 영상 데이터의 실제 가용 필드는 https://ditto.ing.unimore.it/barber/ 와 https://github.com/Dynamsoft/datasets-from-dynamsoft/blob/main/skewed-datamatrix/annotations.json 에서 확인된다.

| 구분 | 최소 필드 | 측정/기록 단위 | 공개 벤치마크에서의 가용성 |
|---|---|---|---|
| 실제 품목 | truth_item_id, lot, 실제 표면 payload M, 마킹 명령 payload M_cmd | 문자열 | 합성 문자열은 가능, 실제 패키지 독립 ID not found |
| 표면/마크 | 소재, 표면 상태, 마커 recipe, 보정 밝은/어두운 셀 반사율, verifier edition, grade, aperture, illumination | 반사율 분율, grade point, µm/module, degree, nm | 교정 grade 카드 별도, 일반 JPG는 보정 반사율 없음 |
| 카메라 | exposure, gain, focal length, pose, working distance, raw frame, decoder version | µs, mm, degree, px/module | 합성 파라미터와 다각형은 일부 가능; 실측 교정/각도 대부분 not found |
| 트레이 | tray ID, layout revision, 슬롯 행·열, 포켓 중심, fiducial, 좌표계 방향 | 정수 index, mm, degree | 이벤트 예제는 식별 관계만; 실측 슬롯 대조 not found |
| 이송 | event ID, command, source, destination, 실제 위치, ack, commit, timestamp, map revision | s 및 사건 단위 | 합성 이벤트 가능; 실제 handler 오류율 not found |
| 독립 정답 | raw payload, expected bytes, 독립 물리 포켓 ID, occupancy, reader response, quarantine, release | 문자열/상태, 건수, s | 정답 문자열·예제 이벤트 가능, 통합 실측 not found |

### 1.1 영상에서 얻는 기하 특성과 계측 특성을 구별한다

제안하는 기하 축약: 꼭짓점으로부터 심벌의 평면 homography H를 구하고, 모듈 격자 좌표 (u,v)에서 영상 좌표 p를 계산한다.

$$
\tilde{\mathbf p}\sim H[u,v,1]^T,\quad
r_u(u,v)=\|\mathbf p(u+1,v)-\mathbf p(u,v)\|_2,\quad
r_v(u,v)=\|\mathbf p(u,v+1)-\mathbf p(u,v)\|_2 .
$$

u,v는 module index, p는 px, r_u,r_v는 px/module. 심벌의 가로·세로 모듈 수를 독립적으로 알아야 하고 quiet zone과 finder를 섞지 않는다. r_min은 해당 심벌에서 두 축의 최소값 또는 사전 고정한 분위수로 정의한다. BarBeR의 PPE 및 다각형과 Dynamsoft의 points를 이러한 이미지 특성의 입력으로 사용할 수 있다. 카메라 교정행렬/렌즈 왜곡/실제 길이가 없으면 H로부터 물체면 모듈 크기(µm) 또는 기울기 θ(degree)를 유일하게 복원할 수 없다. 평면 대상의 정면 근사에서만 $r_u \simeq X/a$ (X: µm/module, a: µm/px), 한 축 기울기 투영 근사 $r_u(\theta)\simeq r_u(0)|\cos\theta|$를 쓴다. 각은 광축과 대상 법선 사이이며 계산 시 rad로 바꾼다. 이 식은 광택으로 인한 반사율 변화까지 설명하지 않는다.

출처/입력 필드: https://ditto.ing.unimore.it/barber/ ; https://github.com/Dynamsoft/datasets-from-dynamsoft/blob/main/skewed-datamatrix/annotations.json ; 카메라 교정 절차 참고 https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html .

마크 밝기에서 연구용 proxy $C_{\rm img}=(L-D)/L$를 구할 수 있다. L,D는 고정된 전처리 및 알려진 밝고 어두운 셀 중심에서의 영상 밝기 평균(예: 8-bit gray level), L>0. **이 값을 ISO DPM CC라고 표시하면 안 된다.** 검증기 DPM CC는 정의된 조명·광학·처리 조건에서 밝은/어두운 셀 반사 신호를 사용한다. 일반 2D SC와도 다르다. DPM CC의 정의는 기존 보고서의 식을 적용하되, 원본 교정 여부를 provenance로 저장한다. 출처: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A29158%3Aed-2%3Av1%3Aen ; https://github.com/libscanner/datamatrix-benchmark (합성 gray-level/contrast 설정).

트레이 슬롯은 $(T,\mathrm{rev},r,c)$ 정수 키로 표현하며, 포켓 중심 $x_{rc},y_{rc}$ (mm)는 독립 도면·실측에서 제공한다. 슬롯 좌표 매칭은 관측 중심에서 가장 가까운 포켓을 무조건 선택하는 방식이 아니라, 사전에 정한 거리 허용치, fiducial 기반 좌표계와 1대1 제약, 미할당 UNKNOWN 상태로 처리한다. 거리 $d_{ij}=\|\mathbf x_i-\mathbf s_j\|_2$ (mm)와 할당 변수 $a_{ij}\in\{0,1\}$를 두고 최소 비용 매칭의 제약 $\sum_j a_{ij}\le1,\ \sum_i a_{ij}\le1$ 및 $a_{ij}=0$ if $d_{ij}>d_{\max}$를 제안한다. 미할당 비용도 별도로 명시한다. 이 방식은 포켓 위치 추정용이지 물품 ID 증명이 아니다. E142 규격 및 참조 구현 출처: https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html . 실제 tray layout별 d_max 및 포켓 공차·좌표 불확도는 not found.

## 2. (b) 축약 모델과 벤치마크가 검증하는 식

### 2.1 판독 결과의 분모

한 영상에 코드 1개가 있는 libscanner 자료와 여러 코드가 있는 Dynamsoft 자료를 같은 이미지 단위 accuracy로 합치지 않는다. 기준 문자열 M_i와 관측 Y_i를 매칭한 코드 기회 i를 단위로 삼는다. 디코더가 반환하지 않은 경우 U, 틀린 문자열 반환 W, 일치 C, 별도로 존재하지 않는 심벌의 검출/중복 반환 FP를 기록한다. 실제 마크 M_i와 물품 ID I_i가 다르면 correct decode라도 출하 identity 오류가 될 수 있다.

$$
N=N_U+N_W+N_C,\quad
\hat p_U=N_U/N,\quad
\hat p_W=N_W/N,\quad
\hat p_{W|R}=N_W/(N_C+N_W).
$$

$N$은 정답이 있는 코드 기회 수(개), $N_U,N_W,N_C$는 각 결과 개수, 확률은 무차원. 빈 장면 FP의 분모는 빈 장면 수 또는 사전 정의한 빈 슬롯 수로 별도 기록한다. N=0 또는 $N_C+N_W=0$일 때 해당 비율은 NA. 문자열은 가능한 경우 원시 byte/ECI/FNC1 표현 규칙으로 정규화하고 일반 텍스트 변환에 따른 오류를 별도 유형으로 둔다.

원자료에서 읽은 정답 정의 출처: https://github.com/libscanner/datamatrix-benchmark/blob/main/README.md ; https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/expected.csv ; https://github.com/Dynamsoft/datasets-from-dynamsoft/blob/main/skewed-datamatrix/annotations.json . 표준 symbology: https://www.iso.org/standard/80926.html . 위 분모 및 FP 처리법은 우리 시험 계약 제안이다.

### 2.2 조건표 → 적은 계수의 모형

제안: 렌더링 조건 $z=(r_{\min},C_{\rm img},\theta,b,\sigma,\ldots)$의 셀별로 판독 카운트를 얻고, reader version v에 대해 $p_U(z,v),p_W(z,v)$를 보정한다. 물리 실측에서는 C_img 대신 적절한 verifier CC 또는 보정 신호를 사용하며, 둘 사이의 변환은 별도 독립 검증 전에는 정의하지 않는다. 데이터가 충분할 때에만 예를 들어

$$
\operatorname{logit}(p_U)=\beta_0+\beta_r\log(r_*/r_{\min})+\beta_c(1-C)+\beta_\theta(1-|\cos\theta|)+\beta_b b/r_{\min}+\beta_n \sigma/255
$$

를 적합한다. r_*와 r_min: px/module, C: 같은 계측 정의에서의 0–1 대비, b: blur 길이(px), σ: 8-bit gray-level noise 표준편차, θ: 기울기, β: 무차원. σ/255는 해당 8-bit 영상에 한정한다. θ와 r_min이 강하게 연동되면 계수 식별이 약해질 수 있으므로 별도 실험과 조건수/프로파일 점검이 필요하다. 조건표의 분모를 공개하지 않은 success %만으로 계수를 적합하지 않는다. 틀린 판독이 0건인 데이터에서 무한한 로짓 계수를 강제로 추정하지 않고 상한 또는 추가 실험을 사용한다. 적합 가능한 파라미터에 한해서만 모델의 validationDomain을 선언한다. 이 식은 표준 지배 방정식이 아니라 프로젝트용 축약 가설이다. 비교 원자료 및 독립 단위별 이항 신뢰한계 참고: https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/results/per_point.csv ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

### 2.3 트레이 식별 원장: 맵 오배정과 시간적 신원 보존

실제 물리 점유 $A_t(s)$, 기록 $B_t(s)$, 관측 $O_t(s)$, 명령 목적지 $P_t(i)$를 분리한다. 개별 품목 i, 슬롯 s의 상태는 ID 또는 EMPTY/UNKNOWN(UNKNOWN은 관측·장부 상태, 실제 truth의 미관측을 표시하는 데에도 별도 플래그로 표현). 물리적으로 이동이 일어난 사건에서만 A를 변경하고, 기록 commit이 일어난 사건에서만 B를 변경한다. 시뮬레이터의 truth는 reader에서 반환한 값으로 덮어쓰지 않는다.

$$
D_t=\sum_{s\in S_t}\mathbf1\{A_t(s)\ne B_t(s)\},\qquad
E_t=\sum_{s:A_t(s)\ {\rm occupied}}\mathbf1\{B_t(s)\ne A_t(s)\}.
$$

$S_t$는 감사 대상 전체 슬롯, D_t는 전체 불일치 슬롯 수, E_t는 실제 점유 슬롯 중 불일치 수(개). $D_t/|S_t|$와 $E_t/N_{\rm occ}$는 다른 분율이다. UNKNOWN, 빈 슬롯 phantom 및 중복 ID는 별도 카운트로 분해한다. 실제 배치와 기록이 서로 일치해도 명령 위치가 잘못될 수 있으므로 $E_{\rm plan}=\sum_i\mathbf1\{s_{\rm actual}(i)\ne P_t(i)\}$도 분리한다(분모: 이동을 완료해야 했던 품목 수; 미완료 처리 규칙 사전 등록). 트레이 단위 승인 오류는 승인된 트레이 수와 승인된 실제 품목 수 각각을 분모로 보고한다. 사건 모델은 GS1 EPCIS의 association/aggregation/correction 예제를 참고하되 슬롯의 물리 좌표/품목 정답은 자체 extension/E142 어댑터에서 보존한다. 출처: https://ref.gs1.org/docs/epcis/examples ; https://github.com/openepcis/openepcis-test-resources ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping .

시간 연속성 추가 검증 후보는 다중 물체 추적 ID 지표이다. Luiten et al. (온라인 2020, IJCV 2021), HOTA: https://doi.org/10.1007/s11263-020-01375-2 ; 구현 https://github.com/JonathonLuiten/TrackEval . 예를 들어 IDF1은 전역 ID 대응을 기준으로 $2IDTP/(2IDTP+IDFP+IDFN)$이며 각 항은 ID에 맞게 대응된 참양성/거짓양성/거짓음성 관측 수, 결과는 무차원이다. HOTA는 검출 정확도와 association 정확도를 분리한다. 우리 원장에서는 IDF1이 높아도 출하 순간 단 한 건의 ID escape를 용인하는 지표가 될 수 없으므로, 보존식·정확한 슬롯 대조·release guard와 함께만 활용한다. MOT의 사람/차량 영상과 칩 트레이의 물리 오류는 다른 모집단이다.

## 3. (c) 공개 판독 데이터·벤치마크의 구체적 입수와 사용 판정

### 3.1 D01 — libscanner DataMatrix Benchmark Synthetic Frames v1 (2026)

**최우선 소프트웨어 시험 후보.** 제공자는 libscanner(dmr 제품 개발자)이며 학술 동료평가 venue는 not found. 2026-10-10 공개 릴리스의 메타데이터와 README, expected.csv 및 per_point.csv 처음 행을 직접 확인했다.

- 원문: https://github.com/libscanner/datamatrix-benchmark/blob/main/README.md
- 릴리스: https://github.com/libscanner/datamatrix-benchmark/releases/tag/v1
- ZIP: https://github.com/libscanner/datamatrix-benchmark/releases/download/v1/synthetic-frames-v1.zip (59,463,836 bytes, 릴리스 API 기준)
- 무결성: https://github.com/libscanner/datamatrix-benchmark/releases/download/v1/SHA256SUMS.txt ; GitHub 릴리스 API https://api.github.com/repos/libscanner/datamatrix-benchmark/releases 에 표시된 ZIP SHA-256: 0d0560a565d2cabd34ba68f3f5e438a3119372fdb05c36e3ce521d195b131a48. 이번 조사에서 ZIP을 실제 해시 검증한 것은 아니다.
- 라이선스: 프레임·expected.csv는 CC0 1.0(https://creativecommons.org/publicdomain/zero/1.0/), 저장소 스크립트 MIT No Attribution(https://github.com/libscanner/datamatrix-benchmark/blob/main/LICENSE). 다만 dmr과 dmgen은 README에 30일 시험판으로 표시된다. 전체 재현 체인이 오픈소스라고 주장할 수 없다.
- 크기 및 원자료: 1,368개의 720×540 gray frames. 16개의 교란 유형, 일반 조건에서 4 px/module, 회전 0–360°, print contrast 0.85, noise σ=3 gray levels. 각 실험점 12장, 16×16·22×22·40×40 심벌. 데이터 용량 채움은 보통 60–85%, without-padding 조건은 100%. 기준 조건 및 각 측정 조건은 README와 https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/make_frames.py 에서 확인할 수 있다.
- raw 위치: https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/expected.csv (세미콜론 구분, file/axis/value/symbol size/expected); https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/results/per_point.csv (axis,value,library,frames,read,wrong); https://github.com/libscanner/datamatrix-benchmark/tree/main/synthetic/results/raw ; https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/results/summary_synth.md ; 렌더러 https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/render_limits.py .
- 재현: ZIP을 풀고 png_to_pgm.py로 변환, README의 Windows/MSYS2, Python, Java 설치 및 run_synth.ps1을 따를 수 있다. 우리 환경에서는 먼저 공개 프레임과 ZXing-C++/libdmtx만 사용하고 독립 encoder를 추가하는 편이 낫다. dmgen으로 프레임 재생성 시 별도 이용 조건 필요.
- 측정 조건: 제공자 시험은 Windows 10의 i5-1335U 노트북 단일 논리 코어, 8-bit gray PGM 메모리 입력, decode 호출 시간만 측정한 것이다. zxing-cpp와 Java에 설정된 탐색 옵션 및 dmr/libdmtx 시간 제한도 기록돼 있다. 장비 trigger→exposure→transfer→decode 전체 takt는 아니다. 실제 계측기의 반사율/각도/모듈 길이 불확도는 not found(합성 입력).

보고된 집계(표의 no-read는 전체−correct−wrong으로 계산, 성능값은 제공자의 README를 검토한 결과):

| 디코더 버전 | correct/1368 | no-read (계산, 개) | wrong (개) | median decode ms |
|---|---:|---:|---:|---:|
| dmr 1.0.7 | 1126 | 242 | 0 | 5.7 |
| ZXing-C++ 3.1.1 | 955 | 413 | 0 | 1.9 |
| libdmtx 0.7.8 | 892 | 476 | 0 | 12.1 |
| ZXing Java 3.5.4 | 43 | 1325 | 0 | 0.8 |

출처: https://github.com/libscanner/datamatrix-benchmark/blob/main/README.md . 집계 자체는 각 교란점을 동등하게 채택한 해당 인공 표본에서만 유효하다.

공개 조건별 표의 일부(최소 90% 읽힌 시험점 중 nominal에서 가장 멀리 떨어진 값, 실제 물리 운전 한계가 아님):

| 입력 축 | dmr | ZXing-C++ | libdmtx | 단위 |
|---|---:|---:|---:|---|
| 모듈 영상 크기 | 1.4 | 2.0 | 2.5 | px/module |
| defocus σ | 1.8 | 1.5 | 1.2 | px |
| 운동 blur | 6 | 4 | 5 | px |
| 합성 대비 | 0.05 | 0.12 | 0.12 | 무차원(렌더링 입력) |
| 표면 기울기 | 60 | 60 | 50 | degree |
| 데이터 영역 손상 | 10 | 5 | 5 | % |

출처: https://github.com/libscanner/datamatrix-benchmark/blob/main/README.md . 실제로 per_point.csv 첫 조건 module px=1.2의 12장에서 dmr 8건, ZXing-C++/Java/libdmtx는 각 0건을 읽고 wrong=0으로 표시된다: https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/results/per_point.csv . 따라서 이 자료로 조건부 성공률을 재계산할 수 있다. n=12에서 90% 기준은 최소 11/12라는 작은 표본의 분류다. 90% 이상 모집단 성공률이 입증됐다는 뜻이 아니다. 실제 반도체 DPM에서 1.4–2.5 px/module이 충분하다는 주장으로 쓰면 안 된다.

**결함 및 편향:** 한 번에 한 변수만 교란하므로 대비×각도×광택×노출의 상호작용이 식별되지 않는다. 자체 generator와 자체 dmr 개발 환경의 유리한 편향을 제공자가 명시한다. 일부 한계는 단지 실험 범위의 끝이며 실제 실패 경계를 확정하지 않는다. 실제 표면·검증기 등급·출하 맵·운전 빈도는 없다. wrong=0도 희귀 오판독 확률 0을 뜻하지 않는다. 예를 들어 독립 동일확률을 가정한 단측 95% 이항 상한 $1-0.05^{1/1368}\simeq0.00219$ (0.219%, 약 2,187 ppm)이다. 같은 공개 패턴의 혼합 조건이고 표본 독립성이 보장되지 않으므로 이 수치는 산술 예시이지 제품 보증치가 아니다. 출처: https://github.com/libscanner/datamatrix-benchmark/blob/main/README.md ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

### 3.2 D02 — Dynamsoft 경사 촬영 및 다중 Data Matrix 이미지/비디오 (2026 공개 자료)

제공자 Dynamsoft, 학술 논문/venue not found. README 및 실제 JSON 헤더/일부 주석, 경사 데이터 폴더 파일 목록을 확인했다.

| 묶음 | 공개 규모/원자료 | 검증 용도 |
|---|---|---|
| skewed-datamatrix | 42 JPG 및 annotations.json의 1,313 barcode 선언 | 다중 코드 위치/문자열 연결, 경사 및 perspective robustness |
| challenging-images | 전체 68 이미지, 514 barcode (혼합 symbology) | 다양한 촬영 조건에 대한 외부 교란 확인 |
| video-based-testing | Data Matrix wide-to-close, batch, inverted batch 등의 1080p 프레임 CSV | 같은 물품의 연속 판독 및 재시도 상관·중복/누락 시험 |

취득: https://github.com/Dynamsoft/datasets-from-dynamsoft ; https://github.com/Dynamsoft/datasets-from-dynamsoft/tree/main/skewed-datamatrix ; https://github.com/Dynamsoft/datasets-from-dynamsoft/blob/main/skewed-datamatrix/annotations.json ; https://github.com/Dynamsoft/datasets-from-dynamsoft/tree/main/challenging-images ; https://github.com/Dynamsoft/datasets-from-dynamsoft/tree/main/video-based-testing . 경사 폴더에서 42 JPG와 533,736-byte annotations.json을 확인했다. JSON의 images[].file, barcodes[].text, format, points로 기준 payload와 꼭짓점 좌표를 읽을 수 있다. 선언된 1,313건이 독립 물품 1,313개라는 의미는 아니다. 다운로드된 전체 영상·CSV의 크기와 프레임 수, 검증기로 확인된 ground truth, 라벨 제작 절차, 각도 실측 및 불확도는 not found.

**라이선스 주의:** 저장소 README는 UPS 합성 라벨에 대해서 CC BY 4.0을 명시한다. 해당 허가를 경사 사진/비디오에 자동 적용하지 않는다. 이 묶음들의 개별 공개 재배포·상업 이용 허가는 확인하지 못했다(not found). 데이터 제공자에게 확인 후 승인된 환경에서만 사용. 실사 주석에 들어 있는 문자열은 무심코 공개/재배포하지 않는다.

**결함/한계:** 벤더가 수집·주석한 사례 모음이므로 대표적 생산 실패율 표본이 아니다. 실제 각도 degree, 반사율, mm/module, verifier grade와 물리 슬롯 감사가 없다. 파일명 타임스탬프나 사진의 다각형만으로 정답 identity continuity를 보증하지 않는다. 영상 프레임 간 중복/상관이 높을 수 있으므로 frame random split 대신 영상/장면/동일 payload 그룹 split을 사용한다. 라이선스가 해결되면 실제 영상에 대한 독립 외부 검증의 우선 후보이나, 결과를 물리 계수로 직접 전이하지 않는다. 근거: https://github.com/Dynamsoft/datasets-from-dynamsoft/blob/main/README.md ; 상기 JSON.

### 3.3 D03 — BarBeR: Barcode Benchmarking Repository

Enrico Vezzali, Federico Bolelli, Stefano Santi, Costantino Grana, ICPR 2024 발표·2025 LNCS 출판, pp.187–203, https://doi.org/10.1007/978-3-031-78447-7_13 . 후속 종합 벤치마크: 같은 저자, 2025 Engineering Applications of Artificial Intelligence, https://doi.org/10.1016/j.engappai.2025.110259 . 기관 기록 https://iris.unimore.it/handle/11380/1350766 ; 저자 재현 저장소 https://github.com/Henvezz95/BarBeR/blob/main/README.md .

- 취득: https://ditto.ing.unimore.it/barber/ 에서 계정 생성/로그인 후 데이터 및 사전 훈련 모델 다운로드. README에 따라 Annotations 및 dataset 디렉터리를 배치하고 CMake/OpenCV/Boost, Python requirements 환경에서 실행한다. 결과 재현을 위한 알고리즘·설정·실행 도구가 제공된다. 로그인 후 실제 파일 접근/다운로드는 이번 조사에서 수행하지 않았다.
- 규모: 12개 기존 데이터셋에서 통합된 실제 이미지 8,748장, barcode instance 9,818개(1D 8,062개, 2D 1,756개), 2D PPE 1.21–71.1 px/element(모든 2D 심벌 혼합), 이미지 해상도 200×141부터 5984×3376까지. 폴리곤, code type, PPE, encoded string 주석을 제공한다. 2D 1,756개를 Data Matrix 수라고 쓰면 안 된다. Data Matrix만의 표본 수 및 PPE 범위, 다운로드 압축 용량: not found. 원자료 위치는 사이트 Features/ Dataset Structure 표, 실제 파일 JPG/JSON VGG 주석이다. 출처 https://ditto.ing.unimore.it/barber/ .
- 라이선스: 코드 LICENSE는 GNU AGPL v3이다(직접 원문 헤더 확인): https://github.com/Henvezz95/BarBeR/blob/main/LICENSE . 합쳐진 12개 원천 데이터 전체의 상업 재배포 허가나 통일된 데이터 라이선스는 not found. 원천별 조건을 확인하고 AGPL 도구의 통합/네트워크 배포 의무도 따로 평가한다.
- 검증 가능: 동일 테스트 세트의 검출/localization recall, PPE별 성능 비교, 정확한 ROI 제공 여부가 decoder 성능에 미치는 영향. 제공자의 기준은 localization/segmentation 평가 중심이며, decode 정확도는 독립 reference string을 이용해 별도 harness가 필요하다.
- 결함/한계: 서로 다른 출처·이미징 조건의 통합 표본이다. 같은 원천 dataset을 다른 이름으로 중복 train/test에 넣지 말아야 한다. 2D 혼합 범위는 package DPM operating envelope가 아니다. 교정 반사율·grade·instrument uncertainty·실제 item-to-tray 기록 not found. 정답 문자열의 생성 및 검증 독립성은 실제 샘플별로 재검토해야 한다. 코드 라이선스와 데이터 원본 권리는 별개다.

### 3.4 D04 — Chungang Han, Industrial Data Matrix Code Dataset (2025, 공개 GitHub/공유링크)

README의 자체 인용이 Chungang Han (2025), 학술 venue not found로 표시된다. PCB/전자조립/금속 등 산업 이미지를 제공한다고 설명하며 소재로 aluminum, copper, metal, resin 등을 열거한다. 출처: https://github.com/HIT-HanCG/Industrial-DM-code-dataset/blob/master/README.md .

**중요한 재현성 결함:** GitHub master의 재귀 tree 조회(https://api.github.com/repos/HIT-HanCG/Industrial-DM-code-dataset/git/trees/master?recursive=1)는 잘리지 않았으며, blob은 README.md와 Share link.md 두 파일뿐이고 이미지 파일은 0개였다. 실데이터는 https://github.com/HIT-HanCG/Industrial-DM-code-dataset/blob/master/Share%20link.md 의 Baidu 공유 경로(https://pan.baidu.com/s/15n22KfzHG1Dcxb_zV6gDJg , 해당 파일에 extraction code 수록)를 사용해야 한다. 다운로드 가능 여부, 이미지 개수/용량, payload 주석/실제 grade, 카메라 조건 및 독립 불확도는 직접 확인하지 못했으므로 not found. README의 인용 BibTeX에는 일반 placeholder URL도 남아 있다. 라이선스는 연구·비상업 용도로만 제한하며 상업 활용은 관리자의 허가가 필요하다는 설명이다. 공개 다운로드 후보라고 해서 오픈 데이터로 재배포할 수 있는 것은 아니다.

판정: 소재 다양성 면에서 유망하나, 실물을 열어 원자료·주석·권한을 검수하기 전에는 자동 검증 세트로 승인하지 않는다. 특히 이미지 자체 없는 GitHub clone을 완료된 데이터셋으로 셈하지 않는다.

### 3.5 D05 — SBD (Synthetic Barcode Datasets)

Jerome Quenum, Kehan Wang, Avideh Zakhor, 2021 IEEE ICIP, Fast, Accurate Barcode Detection in Ultra High Resolution Images, https://doi.org/10.1109/ICIP42928.2021.9506134 ; 저자 공개 원고 https://arxiv.org/abs/2102.06868 ; 데이터 배포 설명 https://github.com/jquenum/Barcodes-dataset-generator .

README에는 LR 합성 이미지 100,000개(400×400, 약 2.2G)와 UHR 100,000개(약 10k×10k 이상, 약 150G), bounding box 및 mask의 정답이 명시돼 있다. 서로 독립된 20만 개의 실제 물품이 아니다. LR 다운로드: https://drive.google.com/file/d/1q9AU1y9qs2yaAPe1K2a8Th5AFKm03_uZ/view?usp=sharing ; UHR은 README의 10개 Drive 조각을 취득해 문서대로 cat 및 tar로 결합한다. Data Matrix가 포함되지만 여러 다른 symbology도 섞여 있다. CC BY 4.0 표기는 제3자 색인 https://github.com/BenSouchet/barcode-datasets 에서 확인되지만, 저자 README에서 이를 직접 확인하지 못했다. 따라서 원본 데이터와 generator 코드의 정확한 이용 조건·다운로드 권한은 not found(허가 확인 전 반입 보류). 원자료는 배포 archive의 boxes/masks, Data Matrix 개별 payload/grade/물리 치수 및 불확도는 not found. 주 사용처는 밀집된 마크 localization, 메모리/타일링, 검출기의 크기 민감도 시험. 얇은 실제 패키지의 광학 반사 및 tray identity continuity에는 직접적인 근거가 아니다.

### 3.6 D06 — ZXing blackbox + 실제 디코더 버전 교차 검증

| 도구/제공자 | 입수 및 권리 | 크기/검증 가능 | 결함 또는 한계 |
|---|---|---|---|
| ZXing Java, ZXing 프로젝트 | https://github.com/zxing/zxing ; https://github.com/zxing/zxing/blob/master/LICENSE (Apache 계열, 버전별 확인) | core/src/test/resources/blackbox/datamatrix-1, -2, -3. 2026-11-29 목록 조회에서 PNG 각각 23/18/18, 총 59장; txt 27/18/18 및 첫 폴더 error 확장자 1개 | 이미지와 txt가 단순 1:1이라는 가정 금지; 테스트 정의 확인. 물리적 grade 및 실제 모집단 성능 아님 |
| ZXing-C++, 프로젝트 | https://github.com/zxing-cpp/zxing-cpp ; https://github.com/zxing-cpp/zxing-cpp/blob/master/LICENSE (Apache-2.0) | ECC 200 reader, C++ 및 Python 활용; https://github.com/zxing-cpp/zxing-cpp/blob/master/test/blackbox/BlackboxTestRunner.cpp . 코드 전체 크기 not found | 버전/옵션에 따라 성공률 차이. 2026년 #1072에서 변형된 Data Matrix 판독 실패 사례 보고, 현재 버전에도 남는 결함이라고 단정할 수 없음 |
| libdmtx, 프로젝트 | https://github.com/dmtx/libdmtx ; https://libdmtx.org/ ; https://github.com/dmtx/libdmtx/blob/master/README | ECC200 read/write C 라이브러리, core Simplified BSD, 다른 유틸 권리는 프로젝트 페이지에서 LGPLv2로 설명. 크기 not found | decoder이지 교정 verifier가 아님. 시간 제한 및 wrapper 설정 고정 필요 |
| 산업 DPM 예제 코드 Arun Kumar Murugan (2025) | https://github.com/arunkumarmc/DPM-Data-Matrix-Decoder (README MIT); dpm_images, testing.ipynb, decoder.py | OpenCV와 pylibdmtx로 기계별 ROI/전처리/CSV 출력. 이미지 수, 독립 payload 라벨, 재배포 권리 not found | 결과 CSV는 decoder 자체 출력이지 정답이 아니다; 머신별 최적화와 데이터 누설 위험 |

ZXing blackbox 원자료 디렉터리:
https://github.com/zxing/zxing/tree/master/core/src/test/resources/blackbox/datamatrix-1 ;
https://github.com/zxing/zxing/tree/master/core/src/test/resources/blackbox/datamatrix-2 ;
https://github.com/zxing/zxing/tree/master/core/src/test/resources/blackbox/datamatrix-3 .
원자료 예시 https://github.com/zxing/zxing/blob/master/core/src/test/resources/blackbox/datamatrix-1/C40.txt .
보고된 결함: https://github.com/zxing-cpp/zxing-cpp/issues/1072 ; 반사/미러링 및 rawbytes 관련 과거 이슈 https://github.com/zxing-cpp/zxing-cpp/issues/195 . 독립적으로 이슈를 재현하지 않았다. 라이브러리 내부 error-correction 잔여량 계산 구현 참고 https://github.com/zxing-cpp/zxing-cpp/blob/master/core/src/datamatrix/DMDecoder.cpp . 내부 UEC-like 값은 검증기 ISO 등급을 대체하지 않는다.

추천 harness: 실제 mark image를 고정하고 ZXing-C++와 libdmtx로 동일 입력을 돌린 뒤 expected bytes와 결과를 비교한다. 두 디코더가 서로 같은 결과를 반환하는 것 자체를 정답으로 삼지 않는다. encoder와 decoder를 다른 구현으로 교차하고 버전/해시/timeout/ROI/회전옵션을 보관한다. 공개 디코더를 실물 검사기의 정확도 대리물로 삼지 않는 것이 중요하다.

## 4. (d) 검증된 코드 등급·계측 불확도 — 별도로 확보해야 할 증거

### 4.1 D07 — Applied Image conformance test card와 Cognex 시험 절차

공개 PDF 이미지 자체가 아니라 **추적 가능한 실물 표준물**을 이용하는 방법이다.

| 자료 | 취득 및 권리 | 표본/조건 | raw 위치와 한계 |
|---|---|---|---|
| Applied Image AI-CCS-DM-E24 (신규 판본 카드) | https://www.appliedimage.com/product/conformance-calibration-standard-test-card-for-iso-iec-data-matrix-and-gs1-datamatrix-symbol-verifiers-ai-ccs-dm-e24/ ; 구매품, 공개 데이터 재배포 라이선스 not found | 제조사 설명상 12개 reference symbol, 4개 반사율 패치, X=0.2–0.5 mm, 80% X effective aperture, photographic paper. 개별 serial과 교정 자료 | 동봉 Calibration Certificate/Data report 원본이 필요. 개별 수치·coverage factor·불확도 공개 원표 not found |
| 기존 AI-CCS-DM-E 기술 사양 | https://www.appliedimage.com/wp-content/uploads/2019/09/AI-CCS-DM-E_spec_v1-05.pdf ; 공개 열람, 재배포 허가 not found | p.2의 nominal target table: 예를 들어 #1은 0.5 mm 모듈의 대비/ANU/GNU 4등급 목표; #4는 0.5 mm 대비 1등급 목표; #5는 0.2 mm 대비 4등급 목표 | 목표 등급 표이지 개별 카드의 측정 결과가 아님 |
| Cognex 2024, ISO/IEC 29158 Rev C 시험서 | https://www.cognex.com/support/downloads/ns/397/402/AI%20Data%20Matrix%20Test%20Card%20Procedure%20for%2029158%20-%20Rev%20C%20cor1.pdf ; 저작권 보유, 공개 열람만 | 기존 E/G 카드 중 7개 심벌, 29158:2011 또는 2020용; aperture Auto 80%, 설정·조명·serial 기록. p.5의 #7 UEC 목표 41.7%, 반올림 42%; #8 FPD 목표 2.0 | 실제 측정값 기입 칸은 빈 서식. 2025판 적합성을 이 절차만으로 주장 금지 |
| Cognex ISO/IEC 15415 Rev D 시험서 | https://www.cognex.com/support/downloads/ns/397/402/AI%20Data%20Matrix%20Test%20Card%20Procedure%20for%2015415%20-%20Rev%20D.pdf | 일반 2D 대비 등의 기준편차를 계산하는 시험 문서 | 기준 허용편차와 계측 표준불확도는 다름. 실제 측정값 not found |

제조사 설명에 따르면 E24 카드는 ISO/IEC 15415:2024와 ISO/IEC 15426-2:2023에 따라 인증되며 ISO 17025:2017 인정 실험실에서 교정되고 NIST 또는 다른 NMI로 소급 가능하다. 제조사 주장이고 개별 인증서를 이번 조사에서 확인한 것은 아니다. 출처: 상기 E24 상품 설명. 보관 및 사용 중 마모·오염의 영향, 유효 기간 조건은 https://www.appliedimage.com/reference-info/conformance-calibration-standard-test-cards-for-barcode-verifiers/ 에 명시된다. DPM과 일반 15415의 대비 측정 차이 때문에 일반 카드로 DPM 값이 정확히 같아지지는 않는다는 제작사 FAQ https://www.cognex.cn/en/tools-and-resources/resource-center/barcode-verifier-calibration-faqs 도 참고한다. 이 FAQ는 기존 보고서에도 있으므로 여기서는 교정 카드 선택의 제한만 사용했다.

PDF 원문 텍스트에서 표를 확인했으나 Cognex p.5 및 Applied Image p.2 스크린샷 호출은 캐시 오류로 실패했다. 그림의 배치·치수 및 시각적 원본을 검증했다고 주장하지 않는다. 공개 자료의 nominal 목표값은 보고서에 필요한 최소 항목만 인용했다.

### 4.2 진짜 측정 grade와 공개 decoder 결과의 증거 접합

기존 종합 보고서에서 확보한 Axicon 예시 성적서 https://axicon.com/assets/example/example-report-ACV-DPM-code.pdf 및 Sales-Contini et al. (2024 online / 2025, Journal of Thermoplastic Composite Materials) https://doi.org/10.1177/08927057241251826 는 실제 verifier 출력/논문 결과를 보여준다. 다만 이 시각의 새로운 데이터셋으로 중복 계상하지 않는다. 기존 Karrach & Pivarčiová (2021 Journal of Imaging) 보충 자료 https://www.mdpi.com/article/10.3390/jimaging7090163/s1 도 별도 비교군이다. 공개 grade 성적서와 공개 판독 원영상이 **동일 마크, 동일 시점, 동일 측정 설정, 독립 정답**으로 연결된 반도체 자료는 이번 추가 조사에서 not found. 성적서의 PDF 이미지와 제3의 JPG 데이터에 대해 행 단위로 merge하면 안 된다.

계측 예산 제안: $C=(L-D)/L$이며 L,D의 동일 계측 단위, 표준불확도 u_L,u_D 및 공분산이 제공될 때 선형 전파는

$$
u_C^2=(D/L^2)^2u_L^2+(1/L)^2u_D^2-2D/L^3\operatorname{cov}(L,D).
$$

C는 무차원, pp 불확도는 100u_C. 각도는 degree, 물리 길이는 µm, grade는 grade point로 별도 처리한다. 좌표계 교정, 조명·노출 drift, 샘플 재장착, 작업자 및 반복성·재현성, 표준물 성적서, 광택에 따른 모델 불일치 등은 실험 예산에서 다룬다. 같은 영상을 반복 계산하는 것은 독립 재장착 측정이 아니다. GUM/적합성 판정 근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 . 실제 패키지별 u_C, u_X, u_θ, 슬롯 위치 u_xy 및 grade 불확도 값은 not found.

### 4.3 숫자 범위의 채택/보류 판정

| 요구 계수/운전 영역 | 공개 확인 결과 | 모델 사용 |
|---|---|---|
| 디지털 blur/contrast/tilt/px per module의 판독 반응 | D01 공개 조건별 수치(§3.1) | 합성 모형 시험점; 물리 예측 계수 채택 금지 |
| 실제 반도체 DPM의 β_C, β_r, β_θ 및 interaction | not found | 장비·제품별 독립 DOE 필요 |
| 반사율/등급·치수 계측기 적합성 | D07 표준물 및 절차, 실제 성적서 필요 | 검증기 검사 입력 |
| 노출/gain/초점/재시도 conditional probability | D02 영상에서 디코더 행동 시험 가능, 교정값 not found | 연속 프레임 회귀만 |
| tray mispick/misplace/record commit 누락/트레이 회전의 확률 및 상관 | 실측 원장 not found | 주입 시험값과 보정값을 분리 |
| 공장 운영 한계(실제 mm, θ, 온습도, 소재, 조명, tray pitch) | 독립 원자료 not found | 명목 설계와 실측 영역 별도 |
| grade→실제 생산 reader no-read 및 wrong-read 전이 | 범용 독립 계수 not found | 하나의 grade threshold로 치환하지 않음 |

자료 출처: https://github.com/libscanner/datamatrix-benchmark ; https://github.com/Dynamsoft/datasets-from-dynamsoft ; https://www.appliedimage.com/product/conformance-calibration-standard-test-card-for-iso-iec-data-matrix-and-gs1-datamatrix-symbol-verifiers-ai-ccs-dm-e24/ ; https://www.iso.org/standard/87123.html ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping .

## 5. 트레이 reconciliation에 재사용할 공개 이벤트·코드·대회

### 5.1 D08 — GS1 EPCIS/CBV 2.0 공개 사례 및 스키마

표준화 기관 GS1, 공개 자료 https://ref.gs1.org/docs/epcis/examples ; https://ref.gs1.org/standards/epcis/artefacts ; 개발 저장소 https://github.com/gs1/EPCIS 및 https://github.com/gs1/EPCIS/blob/master/JSON/README.md .

취득: 공식 examples에서 XML 및 JSON/JSON-LD 예제를 파일명으로 검색한다. 열람한 목록에는 aggregation_event, association_event-a~h, error_declaration_and_corrective_event, event_with_identical_hash_id, persistent_disposition 및 여러 sensor_data example이 있다. 실제 개별 파일의 크기·전체 개수와 허용 재배포 조건은 not found. 개발 저장소의 LICENSE는 GS1 IP policy 및 면책 안내를 담고 있으므로 Apache/MIT 오픈소스 파일이라고 간주하지 않는다(https://github.com/gs1/EPCIS/blob/master/LICENSE ; https://www.gs1.org/standards/ip).

**확립된 자료 종류:** 공식 페이지가 명시하는 것은 non-normative 예제다. 실제 트레이 대조 실측 데이터가 아니다. JSON Schema 및 SHACL, 예제의 교정/오류 선언, association/aggregation 이력을 이용하여 import/export, 상태 전이와 이벤트 검증을 시험할 수 있다. 트레이-자식 품목 ID 관계만 있으면 그 안에서 A와 B가 서로 자리를 바꿔도 구성원 집합은 동일하다. 반드시 slot coordinate 및 layout revision을 추가한 어댑터가 필요하다. 포켓 교정, 실제 물리 위치의 독립 참조, 반도체 E142 인증 시험 전체는 not found.

### 5.2 D09 — OpenEPCIS test resources 및 testdata generator

제공자 OpenEPCIS/benelog, https://github.com/openepcis/openepcis-test-resources ; https://github.com/openepcis/epcis-testdata-generator ; 문서 https://openepcis.io/docs/platform-overview/community-edition/ . 테스트 자원 README 및 저장소 구조를 확인하였다.

| 자원 | 입수 및 라이선스 | 규모와 raw 위치 | 검증/한계 |
|---|---|---|---|
| openepcis-test-resources | Git clone, Maven artifact io.openepcis:openepcis-test-resources; Apache-2.0 | XML/JSON valid/invalid 문서. 자원 수/총 압축 크기 not found; README의 2.0/EPCIS/JSON/Capture/Invalid/ObjectEvent_with_non_standard_bizStep.json 경로 및 openepcis-test-resources.list | 음성 시험, 문법/유효성, 버전/표현 변환. 물리 truth 없음 |
| epcis-testdata-generator | Git clone/Java library/REST; OpenEPCIS 공개 프로젝트 Apache-2.0 안내 https://github.com/openepcis | 사용자 템플릿에 따른 임의 serial/time 및 XML/JSON-LD 생성, 고정 corpus 크기 없음 | 부하/순서/중복 시험에 활용, 임의 분포가 현장 오배정률이 아님 |
| epcis-repository-ce | https://github.com/openepcis/epcis-repository-ce ; Apache-2.0, 공개 문서 기준 0.9.4 컨테이너(2026-11-25 release) | ghcr.io/openepcis/openepcis-quarkus-rest-api-ce:0.9.4; 이미지 크기 not found | 로컬 capture/query 연계, E142 자체 및 물리 검증 아님 |

알려진 도구 한계: test-resources의 ResourceFinder.searchResource는 의도적으로 Invalid 폴더를 자동 검색 결과에서 제외한다고 README가 설명한다. 따라서 negative test는 직접 경로를 지정해야 한다. 해시 일치·이벤트 중복 제거는 실제 로봇 이송이 한 번만 발생했다는 뜻이 아니다. physical/record 중복 사건의 결과를 따로 검사할 필요가 있다. 출처 https://github.com/openepcis/openepcis-test-resources . GS1/E142 의미 차이가 있으므로 동일한 표준이라고 표시하지 않는다.

### 5.3 D10 — TrackEval/MOTChallenge (시간적 ID 유지 벤치마크의 인접 사례)

Luiten, Osep, Dendorfer, Torr, Geiger, Leal-Taixé, Leibe, HOTA, IJCV (2020 online/2021 volume) https://doi.org/10.1007/s11263-020-01375-2 ; 원 구현 https://github.com/JonathonLuiten/TrackEval ; 대회 도구 https://github.com/JonathonLuiten/TrackEval/blob/master/docs/MOTChallenge-Official/Readme.md .
- 취득: TrackEval Git clone, 예제 data.zip https://omnomnom.vision.rwth-aachen.de/data/TrackEval/data.zip (README 약 150 MB, 정답/예제 tracker/metadata), MOT17 https://motchallenge.net/data/MOT17/ 등 원 대회. 코드 MIT, 데이터의 이용권은 각 대회별 조건을 확인하며 이 통합 ZIP의 모든 원본 권리가 MIT라는 근거는 not found.
- 검증: 시간 순서에서 ID swap, miss, fragment가 검출 성능과 독립적으로 집계되는지를 작은 synthetic tray trajectory로 시험할 때 참조할 수 있다. §2.3의 IDF1과 실제 slot mismatch의 차이를 시험하는 oracle 보조용.
- 결함: 영상의 객체 추적 정답은 전기검사 genealogy 또는 포켓 실측 ID가 아니다. MOT의 픽셀 좌표·IoU 관측과 고정 포켓 identity 사이의 변환 및 평가 규칙을 별도로 만들어야 한다. 물리적인 tray 오배정률과 현장 불확도 not found. competition은 검증 설계 레퍼런스이지 반도체 Mark & Pack 대회가 아니다.

### 5.4 검색 결과가 비어 있는 부분

검색어: "semiconductor tray substrate mapping E142 open source github", "tray reconciliation records device serial slot", "public traceability EPCIS event dataset real manufacturing", "IC package marking OCR dataset", "direct part marking verifier grade dataset uncertainty", "industrial data matrix barcode challenge". E142 관련 기존 종합 보고서가 소개한 demo/XML 및 공급업체 문서는 공개 사례로 유지하되 실측 독립 대조 기록으로 승격하지 않는다.

| 요청 자료 | 결과 |
|---|---|
| 실제 반도체 tray ID + 포켓별 실제 품목 독립 감사 + 전후 MES 맵 + transfer/ack timestamp의 완전한 원장 | not found |
| 오배정 건수와 총 이송 기회 수, 불량형별 실제 확률 및 측정 불확도 | not found |
| 같은 개별 마크의 raw image, verifier grade, µm/module, 측정 θ, 생산 reader bytes를 연결한 공개 자료 | not found |
| 독립적인 완전 공개 ISO/IEC 29158:2025 적합성 reference verifier 구현·검증 패키지 | not found |
| 최신 SEMI E142 공식 트레이 conformance suite 및 오배정 발생률을 갖춘 공개 벤치마크 | not found |
| 반도체 DPM grade와 tray slot reconciliation 통합 공개 경진대회 및 평가 데이터 | not found |

이것은 존재하지 않는다는 증명이 아니다. 보안·고객 traceability 관련 자료는 회사별 비공개일 수 있으나, 이번 조사로 비공개 사유를 입증한 것은 아니다.

## 6. (e) 결과 전에 고정할 홀드아웃 시험

### 6.1 H-S121-DATA-01: 공개 합성 벤치마크를 사용한 재현/전이 시험

목적을 두 개로 분리한다. A는 라이브러리 회귀 시험이고 B는 compact conditional model의 합성 반응 예측 시험이다. 공개 벤치마크에는 이미 전체 결과가 공개돼 있으며 본 보고서에서 집계 및 일부 행을 열람했기 때문에 완전히 숨겨진 독립 블라인드 시험이라고 부르지 않는다. 검증 담당자가 split의 원결과를 가리고 새 실행에서 확인하는 pseudo-held-out 방식이다.

| 단계 | 사전 등록 내용 |
|---|---|
| 취득 | D01 v1 release ZIP 및 checksum을 보존, expected.csv, renderer version, decoder 버전·설정·CPU, 실행 timeout을 manifest로 고정 |
| 분할 | symbol size 16/22 조건의 일부를 보정용, 40×40의 동일 축 조건을 별도 검증용으로 삼는 제안. 실제 expected.csv에서 교차표를 먼저 작성하고 부족 셀은 NA 처리; 1.2 px 결과는 이미 읽었으므로 블라인드 검증에서 제외. 같은 payload/파생 프레임 그룹은 분할하지 않음 |
| 입력 이력 | 각 파일의 axis, value, size, expected, 영상 hash; 투입 순서는 사전 정한 file ID 순, 프레임당 독립 1회 시도; 다른 조건으로 retry하지 않음 |
| 예측 | 조건별 correct/no-read/wrong count, $\hat p_U$, $\hat p_W$, latency quantile. ground truth 문자열을 모델 입력으로 넣어 판독을 미리 맞히는 방식 금지; 실제 oracle 비교에만 사용 |
| 정답 | 기대 문자열 + frozen decoder 실제 출력; 이전 per-point table은 회귀 확인용이고 실제 생산 정답 아님 |
| 오차 | 건수 차(개), 비율 차(pp), Brier score(무차원), 중앙값 latency 차(ms, 동일 timing scope) |
| 판정 | 아래 식과 사전 허용치 규칙 적용. 40×40에 대한 심벌 크기 효과를 보정 범위 밖 전이로 분류하고 일반 내삽 점수와 혼합하지 않음 |

출처: https://github.com/libscanner/datamatrix-benchmark/releases/tag/v1 ; https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/expected.csv ; https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/results/per_point.csv ; https://github.com/libscanner/datamatrix-benchmark/blob/main/README.md . 위 split은 제안이며 실제 결과를 실행하지 않았다.

모델의 기대 no-read 건수와 실측 카운트의 오차:

$$
\hat N_U=\sum_{i=1}^N q_{U,i},\quad
e_U=100(\hat N_U-N_U)/N\quad[\mathrm{pp}],\quad
BS=N^{-1}\sum_{i=1}^N(q_{U,i}-y_{U,i})^2.
$$

q_U는 시도당 예측확률, y_U는 실패 여부 0/1, N은 고정 홀드아웃 정답 기회 수. wrong-read와 FP에도 별도 지표를 둔다. N이 작은 셀을 통합하여 가짜 정밀도를 만들지 않는다. 독립 Bernoulli 가정하에서 variance $\sum_i q_i(1-q_i)$, 반복 물품/영상의 상관이 있는 경우 그룹 재표본 또는 모형화한 상관을 반영한다. 이 식은 본 보고서의 평가 정의이다. 이항 신뢰구간 방법 참고 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

허용치 선정: 예를 들어 운영상 no-read 예측 오차 δ_U=5 pp가 의사결정에 충분한지 별도로 결정한 후 동결한다(예시 수치, 사용자 요구나 표준값 아님). 개별 n=12 시험점의 한 건은 8.33 pp이므로 그 점만으로 5 pp 정밀도를 입증하기 어렵다. 단순 독립 표본과 최악 p=0.5에서 정규 근사 95% 반폭 5 pp의 계획 표본 수는 $n\ge1.96^2(0.25)/0.05^2=384.16$, 즉 385이며 실제 설계에서는 군집과 정확구간을 반영한다. 코드 회귀는 기준 버전과 동일한 환경에서 예상 문자열/고정 fixture 결과의 일치 여부를 엄격하게 검토하되, 알려진 디코더 한계를 실제 표준 적합성 실패와 혼동하지 않는다.

### 6.2 H-S121-DATA-02: 실제 촬영 이미지의 외부 전이

D02 및 D03의 라이선스·정답 provenance를 검수한 경우에만 진행한다. 보정은 D01 및 별도 자체 calibration 촬영으로 하고, D02 경사 사진은 장면/동일 payload/촬영 sequence 단위로 그룹을 가른다. 전체 42장과 1,313개 주석이라는 규모를 확보하더라도 유효 독립 표본 수는 더 작을 수 있으므로 그룹을 단위로 불확도를 계산한다. BarBeR에서는 Data Matrix만 분리하고 origin dataset 단위 홀드아웃을 만든다. 예측 관측량: 위치 검출 recall, px/module 구간별 no-read, wrong payload per annotated code, 다중 코드의 누락/중복 FP, processing time. 정답: annotation의 독립성 검토 후 raw bytes와 points. 중복 매칭은 금지, 사전 고정한 IoU/좌표/ROI 규칙을 적용한다.

광학 grade나 실제 µm, θ degree, 물리 트레이 위치를 이 시험의 정답으로 지정하지 않는다. 해당 자료에는 그 독립 참조가 없다. 허용치는 시험 목표별로 사용자 의사결정 최소 차이 및 불확도를 통해 정하고, p-value만으로 동등성을 주장하지 않는다. 출처: https://github.com/Dynamsoft/datasets-from-dynamsoft/blob/main/skewed-datamatrix/annotations.json ; https://ditto.ing.unimore.it/barber/ ; https://github.com/Henvezz95/BarBeR/blob/main/README.md .

### 6.3 H-S121-DATA-03: 공개 이벤트 문법과 자체 소형 트레이 oracle

다음은 독립 정답을 손으로 작성한 deterministic fixture(실제 공장 측정자료 아님). 트레이 T1의 A,B,C,D 슬롯(모두 index), T2의 E,F 슬롯, 초기 물품 P,Q,R. 실제 위치와 기록을 독립 replay한다. 상대 시간은 s 단위로 제안한 synthetic time이며 실제 설비 takt가 아니다. EPCIS 예제의 구조를 참고하지만 아래는 E142 규범 인증 사례가 아니다.

| t(s) | 사건 | T1 실제 [A,B,C,D] | T1 기록 | T2 실제 [E,F] | T2 기록 | 기대 판정 |
|---:|---|---|---|---|---|---|
| 0 | initial manifest | P,Q,R,- | P,Q,R,- | -,- | -,- | 일치 |
| 1 | P 마크 no-read | P,Q,R,- | P,Q,R,- | -,- | -,- | read U=1, P 승인 보류 |
| 2 | Q pick B→E, 실제 성공, commit 누락 | P,-,R,- | P,Q,R,- | Q,- | -,- | 전체 mismatch 2 |
| 3 | 중복 ack로 record E에 Q 추가, B 삭제 누락 | P,-,R,- | P,Q,R,- | Q,- | Q,- | phantom 1, 중복 ID extra 1 |
| 4 | 독립 감사와 승인된 B 삭제 correction | P,-,R,- | P,-,R,- | Q,- | Q,- | mismatch 0, correction event id 보존 |
| 5 | 같은 correction 재전송 | P,-,R,- | P,-,R,- | Q,- | Q,- | 상태 불변, idempotent |
| 6 | 물리 E→F 오적재, 기록 그대로 | P,-,R,- | P,-,R,- | -,Q | Q,- | mismatch 2; 실제 Q 위치 오류 |
| 7 | 모든 실제 P,Q,R 코드 정확히 읽음(장부 미변경) | P,-,R,- | P,-,R,- | -,Q | Q,- | correct 3, mismatch 그대로 |
| 8 | 독립 슬롯 감사 후 Q 이동 보정 또는 격리 | P,-,R,- | P,-,R,- | Q,- | Q,- | 실제·기록·명령 일치. 모든 추가 release guard 만족 시만 승인 |

t=6의 전체 슬롯 mismatch=2/6, 실제 점유 슬롯 중 mismatch=1/3, 빈 슬롯 phantom=1/3. t=7까지 읽기 기회는 4회, no-read=1/4, correct=3/4, wrong=0/4. 동일 물품 P,Q,R 총 3개는 보존된다. 이 정답들은 정의의 산술 결과다. t=8은 실제 물리 이동이 수행된 경우에만 A를 변경하는 별도 이벤트를 주입한다. 보류만 하면 t=6 상태가 계속된다는 음성 fixture도 작성한다. reference map과 시간 순서가 모두 일치해야 하며 mismatch count만 맞추는 것은 실패다. 실제 품목의 중복/손실, 미승인 출하, 미래 이벤트를 앞당긴 적용, 같은 이벤트 중복 적용은 허용오차 0건으로 제안한다. checkpoint/restore에서 pending events, revision, RNG 상태까지 재현하는지 검증한다.

참조 자료: https://ref.gs1.org/docs/epcis/examples ; https://github.com/openepcis/openepcis-test-resources ; https://github.com/openepcis/epcis-testdata-generator . 이는 공개 자료에서 실측 오배정 건수를 취한 것이 아니라 우리가 부가한 oracle이다.

### 6.4 H-S121-DATA-04: 아직 취득해야 하는 실제 패키지 통합 홀드아웃

현장 독립 검증이 최종 목표다. 공개 통합 실측 원자료는 not found이므로 다음 실험 계약을 제안한다. 이 시험은 보정 후 새로운 lot 및 장비(가능하다면 날짜/조명/handler 교대)를 봉인하고 결과를 보지 않은 상태에서 모델·판정 기준을 고정한다.

| 입력 이력 | 독립 예측 관측량 및 정답 | 오차 단위 |
|---|---|---|
| upstream 참조 ID 및 mark command, lot/recipe/재료 | 실제 마크 payload(독립 확인) 및 오마킹 여부 | 품목 개수/ppm |
| 새 마크별 보정 verifier, 교정 카드 serial·설정, 실제 X/Y 및 pose | CC/grade/X/Y/θ의 예측 및 측정쌍 | pp, grade point, µm, degree |
| reader trigger, 독립 횟수/카메라/노출/재시도 로그 | no-read/wrong read 및 처리시간 | 개, pp, ppm, ms |
| tray layout revision, pose, command 및 source/destination | 물리 슬롯 좌표 및 독립 actual map vs 기록 | mm, mismatch slots(개), pp |
| ack/commit/correction/release 로그 | 승인된 물품의 실제 identity와 슬롯 대조, escape | 개, ppm; zero-escape 가드 |

물리 grade·contrast를 예측할 모델이 아직 없다면 관측값을 입력받는 conditional reader profile만 검증한다. 측정된 grade를 입력으로 사용해 동일 grade를 맞히는 것은 예측 검증이 아니다. 실제 위치/handler fault 결과를 입력으로 주는 시험과 오배정률을 예측하는 시험을 분리한다.

허용치 선정은 (1) 고객/제품 traceability 요구와 재작업 능력, (2) 제품 최소 grade, 허용 µm/angle 등 규격, (3) 별도 검증기 및 포켓 좌표계 측정 능력, (4) lot/tray 단위 독립 표본 수를 이용한다. 이 값들은 현재 not found. 예시 보수 판정 $|e|+k\sqrt{u_{\rm pred}^2+u_{\rm obs}^2}\le\delta$는 독립 오차·동일 단위 가정에서만 쓴다. 확률은 사전 지정한 동등성 구간 내부에 차이의 불확도 구간이 들어가는지 확인하고, 증거 부족은 inconclusive로 판정한다. rare wrong read를 검증할 때 독립 동일확률 시도에서 0건을 관측한 단측 95% 상한 $1-0.05^{1/n}$을 사용하면 100 ppm 이하를 보이려면 $n\ge\lceil\log(0.05)/\log(1-10^{-4})\rceil=29,956$이 필요하다(설계 예시, 현장 spec 아님). 같은 품목의 반복 frame으로 이 표본 수를 채우지 않는다. 계측/판정 근거 https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

## 7. 재사용 가능한 연구 라이브러리의 등록·실행 계약

권고하는 자원 등급은 본 연구자의 설계 결정이다. 이미 프로젝트의 실제 코드/폴더를 구현하거나 수정한 것이 아니다.

| 등록 자원 | provenance 필수 필드 | 검증 상태 |
|---|---|---|
| raw dataset | url, release/commit, licence 및 scope, byte size, SHA256, source group, acquisition date, annotation reference | inspected / downloaded / checksum verified / licensed |
| physical measurement | instrument ID, calibration certificate, edition, uncertainty, conditions, measured variable/unit, raw table/figure path | nominal / independently measured / uncertainty qualified |
| benchmark harness | source hash, OS, dependencies, reader version/options, raw input hash, timeout, oracle version | unrun / reproduced / regression pass / fail |
| fitted model | train hashes, excluded groups, parameter units, covariance, domain, OOD policy, model hash | synthetic calibrated / field calibrated / heldout accepted / inconclusive |
| tray test | layout revision, physical map, record map, event history, fault provenance, golden expected map, release guard, checkpoint | syntax pass / replay pass / physical heldout accepted |

보정용 원자료와 검증 정답은 분리 보관한다. 외부 라이선스가 불명확하거나 제한적인 자료를 공개 제품 레포에 그대로 복제하지 않는다. 합성 데이터의 probability profile에는 synthetic-only 표시를 강제한다. 검증기/실제 광학 범위가 없는 경우에는 해당 계수를 null/unvalidated로 둔다. AMS와 연결할 경우 no-read와 slot mismatch를 별도 관측량으로 노출한다. 광학 레버 효과와 물류/기록 레버 효과를 하나의 마킹 품질 지표로 합치지 않는다.

제안하는 최소 실행 순서:
1. D06에서 독립 encoder/decoder 고정 및 known-answer 시험.
2. D01 CC0 공개 프레임 입수 및 무결성 확인 후 동일 입력 교차 비교와 합성 조건표 작성.
3. D02/D03 권리 및 annotation 독립성 확인 후, 실제 영상으로 외부 전이 시험.
4. D08/D09 공개 예제에서 문법/예외 입력 시험, 자체 H-S121-DATA-03에서 실제 맵과 기록 맵의 차이를 회귀 시험.
5. D07의 실제 카드와 calibration report를 확보하고 별도 패키지 실측 및 교정 평가.
6. H-S121-DATA-04를 봉인된 새 lot에서 수행하기 전까지 실제 현장 계수 승인하지 않음.

실행 근거: https://github.com/zxing/zxing/tree/master/core/src/test/resources/blackbox ; https://github.com/libscanner/datamatrix-benchmark ; https://github.com/Dynamsoft/datasets-from-dynamsoft ; https://ditto.ing.unimore.it/barber/ ; https://github.com/openepcis/openepcis-test-resources ; https://www.appliedimage.com/product/conformance-calibration-standard-test-card-for-iso-iec-data-matrix-and-gs1-datamatrix-symbol-verifiers-ai-ccs-dm-e24/ .

## 8. 증거 해석, 결함, 조사 제약

- **확립(공개 원자료):** D01의 조건/정답 문자열과 per-point 카운트 CSV는 소프트웨어 벤치마크로 재계산 가능한 구조이다. D02 JSON에는 실제 영상 파일명, 문자열, 꼭짓점, 주석 수가 있다. D03은 논문 저자의 localization benchmark와 실제 영상 통합 목록을 제공한다. D08/D09는 공개 예제와 valid/invalid 시험 입력이다. 출처: https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/expected.csv ; https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/results/per_point.csv ; https://github.com/Dynamsoft/datasets-from-dynamsoft/blob/main/skewed-datamatrix/annotations.json ; https://ditto.ing.unimore.it/barber/ ; https://ref.gs1.org/docs/epcis/examples ; https://github.com/openepcis/openepcis-test-resources .
- **실무:** 실제 교정 표준물의 serial·교정성적서 및 조건 기록이 필요하다. 제품/도구 제공자가 설명한 인증은 해당 제품의 개별 certificate와 독립 검증으로 확인해야 한다. 출처 https://www.appliedimage.com/reference-info/conformance-calibration-standard-test-cards-for-barcode-verifiers/ .
- **논쟁/미확립:** 제공자 합성 benchmark의 승자를 실제 DPM 장비에서도 승자로 채택하는 것, localization recall을 correct payload로 바꾸는 것, 프레임을 독립 제품으로 세는 것, grade를 광학 확률로 직접 바꾸는 것, EPCIS parent-child를 트레이 슬롯 identity와 동일시하는 것은 근거가 부족하다. 일부 사례의 서로 다른 조건/분모 때문에 수치를 통합하여 ranking하지 않는다. 근거 https://github.com/libscanner/datamatrix-benchmark/blob/main/README.md ; https://ditto.ing.unimore.it/barber/ ; https://www.iso.org/standard/87123.html ; https://ref.gs1.org/docs/epcis/examples .
- 제한: 이번 조사는 일반 채팅의 웹 검색 및 GitHub 읽기 범위이다. 바이너리 ZIP/영상 전량 다운로드와 라이브러리 실행, 계정이 필요한 BarBeR 원자료 다운로드, Baidu 및 Google Drive archive 접근, 상용 디코더/검증기 실험을 수행하지 않았다. 일부 공개 GitHub 페이지는 웹 열람 실패로 GitHub 원문 connector를 이용했다. PDF 두 표의 screenshot은 캐시 오류로 실패하여 텍스트와 제조사 공개 문서에 한정했다. 공개 자료를 완전 독립 blind holdout이라고 부르지 않는다. 소스별 미발견 권리, 데이터 규모 및 계측값을 not found로 표시했다.
- 사용자 지정이 아닌 결정: ECC200/DPM으로 범위를 제한한 것, 벤치마크 등급, 도구 우선순위, 조건부 확률식, 그룹 분할, 5 pp와 100 ppm의 예시 기준, 작은 트레이 oracle은 보고서 제안이다. 실제 제품의 요구와 데이터 이용 권리를 확인해야 한다. 실측 계수 또는 공장 오배정률을 임의로 만들지 않았다.

## 9. 최종 권고 — 이 시각이 우리 사례에 바꾸는 것

| ID | 무엇을 바꾸는가 | 근거 URL 및 판정 |
|---|---|---|
| R1 | 표준 문서 검토 외에 1,368장·정답 CSV·조건표로 decoder 회귀를 추가 | https://github.com/libscanner/datamatrix-benchmark/releases/tag/v1 ; https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/expected.csv ; https://github.com/libscanner/datamatrix-benchmark/blob/main/synthetic/results/per_point.csv — 합성 |
| R2 | 공개 프레임을 활용하고 특정 상용 generator/reader에 종속되지 않도록 교차 구현 | https://github.com/zxing-cpp/zxing-cpp ; https://github.com/dmtx/libdmtx ; https://github.com/zxing/zxing/tree/master/core/src/test/resources/blackbox — 코드 시험 |
| R3 | 실제 사진의 다중 코드와 경사/해상도별 외부 평가를 추가하되 권리 검토 | https://github.com/Dynamsoft/datasets-from-dynamsoft/blob/main/skewed-datamatrix/annotations.json ; https://ditto.ing.unimore.it/barber/ ; https://github.com/Henvezz95/BarBeR/blob/main/LICENSE — 실제 영상, 물리 계측 아님 |
| R4 | 산업 이미지 후보를 실제 다운로드/라이선스/annotation 검사 전에는 승인하지 않음 | https://github.com/HIT-HanCG/Industrial-DM-code-dataset/blob/master/README.md ; https://github.com/HIT-HanCG/Industrial-DM-code-dataset/blob/master/Share%20link.md — 외부 링크·비상업 제한 |
| R5 | grade 계측을 교정 카드 및 개별 calibration certificate로 별도 검증 | https://www.appliedimage.com/product/conformance-calibration-standard-test-card-for-iso-iec-data-matrix-and-gs1-datamatrix-symbol-verifiers-ai-ccs-dm-e24/ ; https://www.cognex.com/support/downloads/ns/397/402/AI%20Data%20Matrix%20Test%20Card%20Procedure%20for%2029158%20-%20Rev%20C%20cor1.pdf — 표준물/절차, 실제 제품 불확도 not found |
| R6 | GS1 이벤트 검증과 E142 슬롯 맵을 분리하고 negative fixture·correction·replay를 추가 | https://ref.gs1.org/docs/epcis/examples ; https://github.com/openepcis/openepcis-test-resources ; https://github.com/openepcis/epcis-testdata-generator ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping — 문법/합성 시험 |
| R7 | 시간적 ID 평가를 참고하되 출하 순간의 실제 슬롯 및 무단 release를 별도 가드 | https://github.com/JonathonLuiten/TrackEval ; https://doi.org/10.1007/s11263-020-01375-2 — 인접 벤치마크 |
| R8 | 외부 재현 점수와 제품 물리 모델 정확도를 분리해 판정, 허용오차와 holdout을 사전 동결 | https://doi.org/10.59161/JCGM106-2012 ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm — 통계/계측 방법, 실제 현장 데이터 not found |
| R9 | 실제 반도체의 동일 mark–grade–read–item–slot 전후 감사 원자료 확보 전 물리 계수 승인 보류 | https://www.iso.org/standard/87123.html ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://github.com/libscanner/datamatrix-benchmark ; https://ref.gs1.org/docs/epcis/examples — 공개 자원과 요구 실측의 차이, 통합 paired data not found |
