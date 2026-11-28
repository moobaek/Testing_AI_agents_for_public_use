---
id: F06-webgpt-practice
question_id: F06
domain: factory-sim
source: webgpt-practice
title: 정보량으로 샘플링 간격 · 계산 시계 정하기 · 다시 학습할 때
origin: 무백의 원래 방법 — 정보량이 샘플링/패턴 간격을 정하고, 3D 다각형 안 비율이 떨어지면 재학습
---
# F06 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F06 — 정보 시계의 공장 적용: 산업 표준, 데이터 수집 계약, 이벤트 실행, 재학습 운영 및 계산 예산

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터의 AMS 분석 및 레버 의사결정.

## 0. 조사 범위와 결론

기존 일반 조사본(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F06/webgpt.md, 확인한 blob SHA 15fc0075f4ec772d68c05609b70199973a29dee1)을 먼저 읽었다. 일반 조사에 이미 포함된 임베딩 정리, 정보이론, 이벤트 제어의 논문 계보는 반복하지 않고, 이번에는 표준의 적용 범위, 산업용 제품의 실제 설정 항목과 사례, 적용 과정의 운영 제약을 중심으로 보강한다. 일부 공식 문서에 있는 동일한 수식은 구현 명세를 위해 필요한 범위에서만 다시 적는다.

근거 구분:
- **[표준]** 공개 표준 본문/미리보기 또는 발행기관의 공식 범위 설명에서 확인한 사항. 범위 설명만 읽은 경우 개별 조항의 적합성까지 주장하지 않는다.
- **[벤더]** 공식 매뉴얼, 설정 예제, 사례에서 확인한 구현. 시장 전체의 보편값이나 제3자 검증으로 간주하지 않는다.
- **[현장]** 공장 데이터 또는 산업 배치 경험이 명시된 원 연구. 개별 사례의 결과로 제한한다.
- **[인접 실험]** 산업 공정을 대상으로 한 공개 데이터 재생 또는 벤치마크 시뮬레이션. 실제 공장의 온라인 배치 성과와 다르다.
- **[제안]** 위 근거에 기반한 TAKT 설계·평가 가설. 표준 요구사항이 아니며 실험 전에는 채택 완료로 간주하지 않는다.
- **not found**: 이번 범위의 공개 자료에서 요청한 직접 근거 또는 수치를 확인하지 못함. 부재의 증명은 아니다.

내부 전제: TAKT는 세정–포토레지스트 도포–DUV 노광–현상–플라즈마 식각–식각 후 계측–다이싱–다이 접착–와이어 본딩–몰딩–최종 전기검사–마킹/포장으로 이어지는 12공정이다. AMS는 상태 식별→정보 간격→패턴 구별→PCA 대표 센서→순위→피시본→확률 트리→관리 경로→레버 추천을 수행한다. 입력된 내부 잠정 결과는 감지 59/65, 장비 정답 14/71(복수 허용 42/71), 원인 8/71, 연결 레버 7/71, 실제 해결 0/81이다. 분모가 서로 달라 단순 연쇄 확률로 곱하면 안 된다. 실제 장비를 직접 유지보수한 경우 물리적 해소 5/5였지만, 1순위 장비 정답은 16/92, what-if 한 건은 약 79 wall-clock 초, 예산은 120 wall-clock 초이다. 소모품의 이미 승인된 정비 등으로 추가 레버가 없거나, 사람·사고·차량 이벤트가 자연 종료하는 문제도 존재한다. 프로젝트 제공 사실이지 외부 검증치가 아니다.

**결론:** 정보 시계를 없앨 이유는 없다. 다만 하나의 통계적 시간 간격을 모든 실행에 적용하는 대신, 산업에서 쓰는 **취득 계획(DCP) + 상태별 데이터 계약 + 사건/주기 혼합 스케줄러 + 모델 변경 승인**으로 제품화해야 한다. 산업 표준은 고장의 진행·위험·동작 조건을 고려하라고 하고, 벤더는 취득과 발행, 데드밴드와 최대 경과시간, 이벤트와 주기 실행, 감시와 재학습을 따로 설정한다. 특히 실제 산업 사례에서 계산이나 검사를 줄이는 핵심은 엔트로피가 높고 낮음 자체보다는, 확인하지 않았을 때 위험해지는 물량, 의사결정 마감, 불확실성, 제한된 자원이다. 근거: https://www.iso.org/standard/71194.html ; https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://reference.opcfoundation.org/specs/OPC-10000-4/7.21 ; https://docs.aveva.com/bundle/pi-server-l-da-smt/page/1021930_2.html ; https://www.informs-sim.org/wsc12papers/includes/files/inv247.pdf .

## 1. 산업 표준과 제품을 어떤 층에 적용할 것인가

| 표준/기관 | 확인한 적용 범위 | TAKT 적용점 | 근거 |
|---|---|---|---|
| ISO 17359:2018, Condition monitoring and diagnostics of machines — General guidelines | 장비 상태감시 프로그램; §8.4~8.8에서 조건, 측정간격, 취득률, 기록, 위치 고려 | 측정 주기의 상한을 고장 진행·위험·운전 프로파일로 먼저 정함 | https://www.iso.org/standard/71194.html ; 공개 미리보기 p.6 https://cdn.standards.iteh.ai/samples/71194/c551f4c170654bb19be2ee017d144969/ISO-17359-2018.pdf |
| ISO 13374-1:2003 | 장비 상태감시 소프트웨어의 데이터 처리·통신·표현 지침 | 수집, 특징, 진단 결과 인터페이스 분리 | https://www.iso.org/standard/21832.html |
| ISO 13379-1:2025 | 장비 진단 기법의 공통 개념, 개발 및 선택 지침 | 고장별 적합한 모델의 선택 기준 | https://www.iso.org/standard/88027.html |
| SEMI E120/E125/E164 | 장비 모델·자기 기술·EDA 공통 메타데이터 | 장비/모듈/센서 식별자, 단위와 데이터 능력 | https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI E134-1225 | 장비 이벤트, 예외, trace를 명명된 데이터 수집 계획으로 요청 | 상태별 취득과 이벤트 burst 관리, 수집 계획 버전 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management |
| SEMI E116/E157/E90/E94 | 장비 성능 상태·모듈 공정·기판·제어 작업 추적 | 설비 상태와 레시피 단계, 작업을 센서 시계에 결합 | https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI E133/E151/E160 | APC 인터페이스, 데이터 품질 이해 지침 및 전달 규격 | 품질 상태와 제어 의사결정 연결; 구체 조항은 미확인 | https://www.semi.org/en/products-services/standards/information_and_control |
| OPC UA Part 4/8 | 모니터링 간격, 데이터 변경 필터, 상태, 타임스탬프, 큐 | 요청/실제 수집 주기 분리, 변화 보고, 손실 처리 | https://reference.opcfoundation.org/specs/OPC-10000-4/5.13 ; https://reference.opcfoundation.org/specs/OPC-10000-8/7.2 |
| IEC 62682:2022 | 공정 산업 경보 시스템 관리, 이산·배치·연속 적용; 운영자 대응과 성능 지표 | 진단 신호와 대응 필요 경보의 분리, 경보 성능 계측 | https://webstore.iec.ch/en/publication/65543 |
| IEC 61131 계열 | PLC와 프로그래밍 언어; PLCopen 안내 | 빠른 제어층을 분석 및 최적화층과 분리 | https://www.plcopen.org/standards/logic/ |
| ISO/IEC 23894:2023 | 조직별 AI 위험관리 지침 | 새 모델 승인·위험 검토·롤백 정책 설계 참고 | https://www.iso.org/standard/77304.html |

범위 주의: E116의 자동 장비·모듈 성능 상태는 SEMI E10의 사용자 입력이 포함되는 상태와 동일하지 않다. E116 공식 설명은 이를 구별한다. TAKT 내부 off/idle/full power/ramp-up 분류는 E10 또는 E116 규격 상태와 그대로 일치한다고 가정하지 말고 별도 매핑해야 한다. https://store-dev2.semi.org/en-kr/products/e11600-semi-e116-specification-for-equipment-performance-tracking

E157 관련 SEMI 2024 개정 활동 문서는 고정 챔버를 통과하는 기판과 연속 이동하며 단계가 겹치는 기판의 차이를 지적한다. 따라서 전공정 chamber trace 설계를 후공정 컨베이어에 그대로 복제하지 않는다. 개정 활동 문서는 규격 발행 자체의 증거가 아니다. https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/237991027c049da388258b150070dd55%21OpenDocument

VDA, VDI, ASTM, SAE에서 AMS의 정보량 기반 주기와 3차원 hull 재학습을 직접 표준화한 조항, 특정 fab의 사내 FDC 파라미터 전체 공개본: **not found**. 이 보고서에서는 가장 직접적인 SEMI, ISO, IEC 및 OPC UA를 우선한다. 유료 SEMI/IEC 표준은 공개 범위만 읽었으며 인증 적합성 판정이 아니다.

## 2. (a) 샘플링과 창: 실무의 첫 질문은 무엇을 놓쳐서는 안 되는가

### 2.1 ISO의 고장 진행 기준과 실제 데이터 취득률

[표준] ISO 17359 §8.4~8.6은 비교 가능한 동작 조건, 고장 검출에서 실제 고장까지의 lead time to failure(LTTF), 위험·비용, 운전주기, 정상과 과도 상태의 취득 요구를 구분한다. 통계적 상관시간이나 엔트로피만으로 간격을 정하라는 규정은 확인되지 않는다. https://www.iso.org/standard/71194.html ; https://cdn.standards.iteh.ai/samples/71194/c551f4c170654bb19be2ee017d144969/ISO-17359-2018.pdf

[제안] 고장 유형 f, 운영 문맥 q에 대해 현장에서 허용할 실제 조치 마감까지의 물리시간 D_f(q)와 처리 지연의 상한을 계약한다.

$$
T_{\mathrm{sample,worst}}+T_{\mathrm{detect}}+T_{\mathrm{queue}}+T_{\mathrm{solve}}+T_{\mathrm{act}}+T_{\mathrm{effect}}\le D_f(q).
$$

각 T는 서로 중복되지 않는 경과시간이다. 샘플 대기, 증거 누적, 큐잉, 계산, 조치 실행, 물리 효과 발현을 포함한다. 실시간 설비 적용에서는 모두 초로 환산한다. 게임에서는 simulated tick과 서버 wall-clock을 별도 기록하고, 대응의 시뮬레이션 시간 변환 정책을 명시한 경우에만 합산한다. 알려진 고장별 D가 없으면 안전 보증은 **not found**로 표시하고 현장 FMEA·시험·공정 전문가를 통해 정한다. 이 식은 ISO가 직접 제공한 공식이 아니라 LTTF와 마감에 기반한 설계 예산이다.

### 2.2 반도체 데이터 취득과 전송은 같은 시계가 아니다

[표준] SEMI E134의 DCP에는 이벤트, 예외, trace가 있다. 정기적으로 읽는 신호와 장비가 알리는 사건을 같은 방식으로 처리하지 않는다. https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management

| 공개 사례 | 수치/설정 | 적용 한계 | 출처 |
|---|---|---|---|
| PDF Solutions/Cimetrix, 2020-01-22, Cached Data 기술 블로그 | 작성자가 경험한 일반 EDA trace 10 Hz, 일부 20/40 Hz. 특정 고객 1 kHz 취득 후 1초마다 1,000점 배열 보고 | 개인 현장 경험; CPU 절감률, 해당 고객 고장 검출 품질 수치 not found | https://www.pdf.com/cached-data-a-new-feature-in-eda-freeze-3/ |
| 같은 블로그의 Freeze 3 제안 예 | 0.1 ms(10 kHz) 수집, 1 s 보고; 지원 타입 및 파라미터 능력 제한 | 설명용 구성, 전체 장비 10 kHz 보증 아님 | https://www.pdf.com/cached-data-a-new-feature-in-eda-freeze-3/ |
| Cimetrix EDATester 제품 사양 | 50~40,000 parameters/s의 전체 성능 시험, trace 100~1,000 ms | 시험 범위이지 모든 장비 보증 또는 센서별 고장 검출 표준이 아님; Freeze 1/2 | https://www.pdf.com/products/cimetrix-connectivity-control/edatester/?hsLang=en |
| NI, Anti-Aliasing Filters, 2026-01-27 갱신 | 실제 저역통과 필터에는 천이대역이 있어서 단순 Nyquist 경계보다 여유 필요 | DAQ 설계; fab 고장별 숫자 아님 | https://www.ni.com/en/shop/data-acquisition/measurement-fundamentals/analog-fundamentals/anti-aliasing-filters-and-their-usage-explained.html |
| INFICON FabGuard FDC 제품 소개 | 조건에 따라 실시간 수집을 조절하는 기능을 명시 | 정량 절감률과 비교군 not found; 제품 기능 설명 | https://www.inficon.com/en/products/intelligent-manufacturing-systems/fabguard-fdc |

[제안] 각 센서의 기본 수집 주기와 분석 다운샘플 주기, 전송/저장 주기, 패턴 길이, 엔진 호출 주기를 구별한다. 고속 버퍼를 로컬에 유지하고 레시피 경계, 알람, 품질 상태 변화에서 원시 burst를 내보낸다. 절감 효과는 각각 원시 취득 수, 전송 메시지 수/바이트, 분석 호출 수로 따로 기록한다.

예: 1 kHz 취득, 1초 보고는 1초의 해상도라는 뜻이 아니다. 동일 타임스탬프 하나만 부여하거나 평균값 하나로 줄이면 1,000점의 순서와 고속 특징을 잃는다. 배열 시작시각, 실제 표본 간격, 누락, 수집 계획 ID를 함께 보낸다. 위 Cimetrix 사례를 적용하는 제안이다.

### 2.3 ACF, AMI, FNN, GCMI, 엔트로피를 실제 계산 부품으로 다루기

[벤더/공식 핸드북] NIST/SEMATECH e-Handbook은 자기상관 플롯을 잔차의 비무작위성과 시계열 모델 구조를 확인하는 도구로 설명한다. MATLAB Predictive Maintenance Toolbox의 phaseSpaceReconstruction은 균일 취득 시계열에서 AMI 첫 국소 최소와 false nearest neighbors(FNN)를 이용한다. 즉 산업용 라이브러리에 들어 있는 것은 지연 좌표 특징 추출 기능이지 ADC를 자동 설정하는 보편 규칙이 아니다. https://itl.nist.gov/div898/handbook/eda/section3/autocopl.htm ; https://www.mathworks.com/help/predmaint/ref/phasespacereconstruction.html ; https://nl.mathworks.com/help/predmaint/ref/phasespacereconstruction.html

| 방법 | 실제 구현 입력/출력 및 정의 | 현장 적용 판단 | 근거 |
|---|---|---|---|
| ACF | 균일 간격 잔차 x, lag k. $\hat\rho(k)=\sum_{t=1}^{n-k}(x_t-\bar x)(x_{t+k}-\bar x)/\sum_{t=1}^{n}(x_t-\bar x)^2$ | 값이 작아지는 k 또는 주기 피크를 후보로 저장; 선형 무상관≠독립. 상태/레시피 분리 후 평가 | https://itl.nist.gov/div898/handbook/eda/section3/autocopl.htm |
| AMI/FNN | $I_k=\sum_{a,b}p_{ab}(k)\log_2[p_{ab}(k)/(p_ap_b)]$. 좌표 지연 $\tau=k\Delta$; 임베딩 차원 m은 FNN 비율로 후보 결정 | 패턴 표현에 사용. 첫 최소가 없거나 불안정하면 UNKNOWN 처리. 물리 취득 간격과 동일시하지 않음 | https://nl.mathworks.com/help/predmaint/ref/phasespacereconstruction.html |
| Gaussian-copula MI | $u_t=(r_t-0.5)/n,\ z_t=\Phi^{-1}(u_t)$, 스칼라 두 변수에 대해 $I_G=-\frac12\log_2(1-\hat r_z^2)$ | 순위변환 후 빠른 후보 lag 스캔. 상수·ties·결측·공분산 특이성 점검. 비단조 의존성을 놓치는지 검증 | Ince, Giordano, Kayser, Rousselet, Gross, Schyns (2017), Human Brain Mapping, https://doi.org/10.1002/hbm.23471 ; 저자 구현 https://github.com/robince/gcmi |
| Entropy rate | 이산 기호화한 과정에 대해 $h=\lim_{n\to\infty}H(X_1,\ldots,X_n)/n$ [bit/sample]; 규칙적인 $\Delta$초 취득에서 $h/\Delta$ [bit/s] | 양자화 폭·잡음·결측 정책 변경 시 수치 비교 불가. 고장 판별에 필요한 정보와 무관한 잡음도 정보량을 늘릴 수 있음. 산업용 보편 주기 선정 규격 not found | 정보이론 정의는 기존 F06 및 Cover & Thomas, Ch.4 https://ftp.esat.kuleuven.be/pub/pub/SISTA/decock/voor_xander/referenties/Cover%26Thomas/4.pdf |
| Multiscale entropy | scale a에서 $y_j^{(a)}=a^{-1}\sum_{i=(j-1)a+1}^{ja}x_i$, 각 scale의 SampEn $=-\log(A_{m+1}/B_m)$ (동일 쌍 정의·거리허용 r에서 길이 m+1 및 m의 매칭수) | 표본 수가 $\lfloor n/a\rfloor$로 줄어 큰 scale의 추정이 불안정. MSE는 특징·후보 척도 탐색용, 공장 보편 주기 규격 not found | Costa, Goldberger, Peng (2002), Physical Review Letters, https://doi.org/10.1103/PhysRevLett.89.068102 ; 공개 구현 https://neuropsychology.github.io/NeuroKit/_modules/neurokit2/complexity/entropy_multiscale.html |
| 스펙트럼 | $f_s=1/\Delta$ [Hz], 이상적 대역 $B$에 $f_s>2B$; 실제 필터 천이대역 및 잔류 alias 고려 | ADC/신호 생성 층의 제약. 이미 alias된 데이터를 GCMI로 복구할 수 없음 | https://www.ni.com/en/shop/data-acquisition/measurement-fundamentals/analog-fundamentals/anti-aliasing-filters-and-their-usage-explained.html |

기호: n은 유효 표본 수, p는 이산화 확률질량(합 1), r_t는 표본 순위, $\Phi$는 표준정규 CDF, $\hat r_z$는 Gaussianized pair의 Pearson 상관, log2의 단위는 bit, SampEn에 자연로그 사용 시 nat. GCMI의 식은 스칼라 비보정 Gaussian MI이며 저자 라이브러리의 유한표본 보정 설정과 구별한다. GCMI가 Gaussian copula 이외의 관계에서 실제 MI를 과소평가할 수 있다는 점은 원 논문에 근거한다. 위 방법을 실제 제조 12공정 전체에 적용한 통합 실측 CPU 벤치마크: **not found**.

[제안] 임베딩의 물리적 span $W_{\mathrm{embed}}=(m-1)k\Delta$ [s]와, 모델 추정에 사용하는 학습 history 길이 $W_{\mathrm{fit}}$ [s], 패턴 분류의 관측 구간 $W_{\mathrm{pattern}}$ [s]은 별도 필드다. 최소 표본 수와 최대 허용 검출지연도 각각 기록한다. 후보를 원시 고정 취득 데이터에서 다운샘플해 생성하고, held-out 정상 및 주입 고장 replay에서 탐지 지연, 장비·원인 정확도, 에너지/비용을 확인한다. 주기를 변경할 때 anti-alias 필터 및 모델 버전을 함께 관리한다. 샘플 간격이 불규칙하거나 변화량에 따라 선택된 자료를 시간 순서 그대로 균일 샘플이라고 넣으면 위 lag의 물리시간 해석이 달라진다.

### 2.4 Jitter: 진짜 시간 오차와 값 데드밴드, 스케줄 허용오차를 분리

[벤더] Analog Devices의 2021 DAQ 기술 문서는 이상 ADC의 정현파 입력에서 RMS aperture jitter만 고려한 SNR을 다음으로 계산한다.

$$
\mathrm{SNR}_{j}=-20\log_{10}(2\pi f_{\mathrm{in}}\sigma_t)\quad[\mathrm{dB}].
$$

$f_{\mathrm{in}}$ [Hz], $\sigma_t$ [s RMS]. 목표 SNR로 역산하면 $\sigma_t\le 10^{-\mathrm{SNR}_j/20}/(2\pi f_{\mathrm{in}})$. 작은 시간 오차, 정현파, jitter만의 잡음 모델이라는 조건이 붙는다. https://www.analog.com/en/resources/analog-dialogue/articles/2021/09/30/23/33/the-easy-steps-to-calculate-sampling-clock-jitter-for-isolated-precision-high-speed-daqs.html

[제안] 예를 들어 시간 편차가 균등분포 $[-\Delta/4,\Delta/4]$이고 평균 0이라 **가정**하면 $\sigma_t=\Delta/(4\sqrt3)$이다. 이 가정은 현 AMS 실제 jitter 분포를 뜻하지 않는다. $f_{\mathrm{in}}\Delta$가 커질수록 위 SNR이 나빠지며, 허용폭 1/4이라는 값만으로 데이터 품질은 보장되지 않는다. 실제 측정 jitter와 timestamp 정렬 오차, task release jitter, 값 단위의 deadband를 혼동하지 않는다. 동기된 계측 데이터에서는 원본 timestamp를 보존하고, 정렬 시 오차와 보간 여부를 태그한다. ABB PLC task 설정은 실제 주기 편차를 watchdog 화면의 periodic jitter로 표시한다. https://en.help.plc.abb.com/AB280/_cds_obj_task_tab_config_type.html

정확히 정보 간격의 1/4을 sampling/engine jitter band로 삼도록 정한 공장 표준 또는 FDC 벤더 권고: **not found**. 현재 1/4은 삭제를 전제할 필요는 없지만 기본 실험군으로만 보존한다. 정상·짧은 고장·레시피 경계에서 시간오차를 주입하여 최대 지연, 오경보, 실제 해결률을 재검증한다.

## 3. (b) 사건 기반 실행: 표준 프로토콜과 산업 제어의 보증 범위

### 3.1 OPC UA 및 historian의 send-on-delta

[표준] OPC UA Part 4 v1.05.07 §7.21은 ms 단위 samplingInterval과 서버의 revisedSamplingInterval을 구별한다. 0은 가능한 가장 빠른 속도의 요청, 음수는 기본 발행 간격을 요청하는 의미다. §5.13은 서버 취득을 best-effort로 설명하므로 하드 실시간 보증은 아니다. 큐 크기 1은 최신 알림 위주의 용도이며, 모든 변경을 보존하려면 충분한 큐와 overflow 처리가 필요하다. https://reference.opcfoundation.org/specs/OPC-10000-4/7.21 ; https://reference.opcfoundation.org/specs/OPC-10000-4/5.13

§7.22.2의 값 변화 조건 및 Part 8 §7.2의 비율 데드밴드는 다음과 같다.

$$
|x_{\mathrm{current}}-x_{\mathrm{cached}}|>d_{\mathrm{abs}},
\qquad d_{\mathrm{abs}}=\frac{d_{\%}}{100}(EU_{\mathrm{high}}-EU_{\mathrm{low}}).
$$

$d_{\%}$는 0~100, 값의 단위는 해당 공학 단위이다. cached는 마지막으로 큐에 들어간 값이다. 상태코드 변경에는 데드밴드를 무시한다. https://reference.opcfoundation.org/specs/OPC-10000-4/7.22.2 ; https://reference.opcfoundation.org/specs/OPC-10000-8/7.2

[벤더] AVEVA PI Server의 2024 Exception deviation 설정은 변화 허용치(공학 단위/Span 비율), 최소·최대 보고 경과시간을 별도로 관리한다. 변화 예외 설정을 압축 편차보다 적어도 두 배 작게 두도록 안내한다. 이 수치는 PI 수집 설정에 한정되며 AMS의 1/4 시간 jitter와 아무 관계가 없다. https://docs.aveva.com/bundle/pi-server-l-da-smt/page/1021930_2.html

[제안] 원시 취득이 유지되며 관측 순간에 임계값을 검사한다면, 이상적 무손실·즉시 전달의 send-on-delta에서 보고 생략 순간의 값 오차는 d_abs 이하이다. 관측 사이에 변화율이 L [unit/s] 이하이고 통신지연 상한 d_net [s]가 있다면 보수적 오차 예산은 다음과 같이 둘 수 있다.

$$
|x(t)-x_{\mathrm{held}}|\le d_{\mathrm{abs}}+L(\Delta_{\mathrm{acq}}+d_{\mathrm{net}}).
$$

이 부등식은 변화율 제한, 최대 샘플 간격, 전송 손실 없음, 순서 보장 등에서 유도한 TAKT 설계용 조건이며 OPC UA가 보증하는 식이 아니다. 순간 점프, 센서 고장, 큐 드롭, 통신 단절에는 성립하지 않는다. 변화율 제한 미확인 시 이 보증은 not found. 데이터 전달 오차의 제한도 순위·레버·해결률의 보증이 아니다.

### 3.2 정보 신선도(AoI)와 침묵의 의미

OPC UA의 SourceTimestamp는 값 인스턴스의 원천 시각, ServerTimestamp는 서버가 값을 받거나 정확하다고 알게 된 시각이다. 변경 없이 정상 연결이 유지되어 서버가 값을 확인한 경우 후자만 갱신될 수 있다. https://reference.opcfoundation.org/specs/OPC-10000-4/7.11.3 ; https://reference.opcfoundation.org/specs/OPC-10000-4/7.11.4

[제안] 세 가지 age를 둔다.

$$
A_{\mathrm{source}}=t-t_{\mathrm{source}},\quad A_{\mathrm{verified}}=t-t_{\mathrm{verified}},\quad A_{\mathrm{decision},j}=t-t_{\mathrm{snapshot},j}.
$$

모두 동일 물리 시간축의 초 또는 동일 시뮬레이션 시간축의 tick. 첫째는 값 생성·변경 이후 경과, 둘째는 원천값 유효성이 확인된 이후 경과, 셋째는 마지막 엔진 결과의 입력 스냅샷 경과다. 수신시각을 원천 생성시각으로 쓰지 않는다. 별도의 heartbeat가 없으면 일정 시간 무수신은 안정과 통신고장을 구별하지 못한다. maximum-age와 status/heartbeat 이벤트를 별개로 트리거한다. 현재값이 오랫동안 일정해도 소모품 수명과 예정 정비, 설비 가용성, 생산량 위험은 계속 변화할 수 있다.

### 3.3 PLC와 MPC가 실제로 사용하는 혼합 실행 및 계산 상한

[벤더] Rockwell Studio 5000 지침은 일정 주기의 periodic task와 짧은 입력 pulse에 대응하는 event task를 구분하며, 트리거 과밀로 이전 작업이 끝나기 전에 다음 작업이 겹치는 문제와 통신 CPU 여유를 고려한다. Logix 5000 매뉴얼(1756-RM094-EN-P, 2025)은 사건 또는 설정한 시간 경과 시 실행하도록 구성하는 이벤트 작업을 설명한다. https://www.rockwellautomation.com/en-be/docs/studio-5000-logix-designer/37-00/contents-ditamap/studio-5000-logix-designer/tasks--programs--and-routines/tasks/guidelines-to-identify-and-manage-tasks.html ; https://literature.rockwellautomation.com/idc/groups/literature/documents/rm/1756-rm094_-en-p.pdf

[현장 실무 기술문헌] Darby & Nikolaou, 2012, Control Engineering Practice 20(4), 328–342, MPC: Current practice and challenges: 일반 정유·석화 계층형 제어에서 하위 DCS는 sub-second~수 초, MPC는 통상 30초~2분 주기를 보고한다. 이 관찰은 공정 특성과 당시 구현을 반영한 것이며 반도체 AMS의 최적 주기가 아니다. https://doi.org/10.1016/j.conengprac.2011.12.004 ; https://www.sciencedirect.com/science/article/pii/S0967066111002528

[벤더] MathWorks MPC 가이드의 출발점은 $T_s$를 원하는 최소 폐루프 응답시간 $T_{\mathrm{cl,min}}$의 10~25%에 두고 반으로 줄인 실험으로 외란 제거 개선을 확인하는 것이다. 예측 horizon p의 물리길이 $pT_s$를 보존하며 T_s를 줄이면 p가 커져 계산도 증가한다. 이는 폐루프 MPC의 휴리스틱이지 고장진단에 대한 법칙이 아니다. https://www.mathworks.com/help/mpc/ug/choosing-sample-time-and-horizons.html

MathWorks 선형 QP MPC는 active-set warm start와 iteration limit를 지원하고, 예산 초과 시 마지막 조작변수를 고정하거나 중간 해를 사용하는 설정이 있다. 문서의 실행시간 제한은 반복당 시간에 대한 측정과 검증을 전제로 한다. https://www.mathworks.com/help/mpc/ug/qp-solver.html ; https://www.mathworks.com/help/mpc/ref/mpc.html

[제안] 따라서 AMS에도 평균 CPU 절감과 별개로 최악 지연 관리가 있어야 한다. 직렬 worker 하나에서 주기적 작업 j의 예산 사용률 $U=\sum_j C_j/T_j$는 기본 용량 지표다(C_j: 실행 wall-clock 초, T_j: release 간격 wall-clock 초). U가 1을 초과하면 장기적으로 감당 불가; U<1만으로 각 작업의 마감 준수는 보장되지 않는다. burst, 비선점 블로킹, I/O, queue와 동시 상태전환을 따로 시험한다. 시간제한은 실제 작업 중단 또는 격리가 가능해야 의미가 있다. 종료 불가 시 deadline miss로 분리한다.

### 3.4 정보가치 기반 스케줄링의 현장 대응물

[현장] 2007 IEEE/SEMI ASMC, C. Mouli & M. J. Scott, Adaptive Metrology Sampling techniques enabling higher precision in variability detection and control: Intel의 lot/wafer/field 단위 검사 선택을 과거 관측, fab 사건, 공정 제어 피드백, 장비 용량과 연결한다. 논문의 AMS는 adaptive metrology sampling이며 TAKT의 AMS와 이름이 같지만 다른 시스템이다. https://ieeexplore.ieee.org/document/4259238/

[현장] Justin Nduhura Munga, Stéphane Dauzère-Pérès, Philippe Vialletelle, Claude Yugma, 2012 Winter Simulation Conference, STMicroelectronics Crolles 300 mm fab 사례에서는 여러 문맥을 함께 고려하는 Global Sampling Indicator와 Permanent Index per Context를 산업화했다. 챔버나 레시피 등의 누적 카운터를 활용하여 위험 계산을 단순화했다. https://www.informs-sim.org/wsc12papers/includes/files/inv247.pdf

[제안] 시간보다 노출량이 위험을 더 직접 설명하는 상황에서는 문맥별 노출 시계를 둔다.

$$
R_c(t)=\frac{\max(0,N_c(t)-N_c(t_{\mathrm{last\ verified},c}))}{L_c}.
$$

N_c는 문맥 c에서 처리된 기판/lot/작업 누적 수, L_c는 허용 위험 노출 수(동일 단위). R_c는 무차원이다. 이것은 사례의 GSI 원식을 복제한 것이 아니라 적용을 위한 단순화다. 뒤늦게 도착한 검사 결과는 실제 확인한 lot의 생산 인덱스를 사용하며 최근 확인 경계를 역행시키지 않는다. 이미 새 검사 이후 생산된 material을 확인된 것으로 표시해서는 안 된다. 문맥별 위험 제한과 현재 가용한 레버가 일정 센서 정보량보다 중요한 경우를 수용한다.

[제안] VoI의 실행 계약: 엔진 j의 추가 계산에 기대되는 손실 감소를 비용 단위로 놓는다.

$$
V_j=E[L(a_{\mathrm{hold}},\theta)-L(a_j^{\mathrm{new}},\theta)\mid\mathcal F_t]-\lambda C_j-\mathrm{risk}_j.
$$

$\theta$: 불확실한 실제 상태, $\mathcal F_t$: 현재 사용 가능한 관측, L: 운영 손실(cost unit), $C_j$: CPU초/worker초 중 하나로 통일, $\lambda$: cost unit/초, risk: 같은 비용 단위로 정의한 위험 항. 위험을 정확히 추정하지 못하면 hard constraint를 별도 사용한다. 단위·추정 오류로 score가 달라지므로 초를 비용과 직접 더하지 않는다. 기대 개선은 후보 순위가 바뀔 확률과 손실 개선을 함께 반영한다. 정보가치가 불명확하면 cheap screening, 추가 측정, 사람 검토 또는 주기적 fallback을 선택한다.

기존 일반 보고서에 소개된 Gauss–Markov VoI 최적성 및 이벤트 MPC의 안정성 보증은 해당 모델과 정책에 제한된다(https://openaccess.city.ac.uk/id/eprint/33334/ ; https://ieeexplore.ieee.org/document/9842327/). SEMI나 OPC UA가 TAKT의 VoI 점수 또는 경제성 해결률을 보증하는 근거: **not found**.

## 4. (c) 재학습 트리거: 현장 SPC와 MLOps의 구체적인 운영

### 4.1 3차원 영역의 의미

[벤더] JMP Statistical Discovery LLC, JMP 19 Quality and Process Methods (2025), Ch.12의 다변량 관리도는 PCA score의 $T^2$와 재구성 잔차 SPE를 따로 사용한다. https://www.jmp.com/content/dam/jmp/documents/en/support/jmp19/quality-and-process-methods.pdf ; https://www.jmp.com/en/statistics-knowledge-portal/quality-and-reliability-methods/control-charts/multivariate-control-chart

표준화한 센서 벡터 $z$와 학습된 정규직교 loading $P_k$, score $t=P_k^\top z$, score 공분산 $\Lambda_k$에 대해

$$
T^2=t^\top\Lambda_k^{-1}t,\qquad Q=\mathrm{SPE}=\|z-P_kt\|_2^2.
$$

표준화했다면 두 값은 무차원이며 표준화하지 않은 SPE는 센서 단위 혼합에 주의한다. k=3은 표시할 차원으로 둘 수 있지만 잔차 감시의 필요를 없애지 않는다.

[제안] 기존 3-D polygon이 닫힌 다면체인지, 2-D 투영들의 교집합인지, 혹은 convex hull인지 자료에 명시되지 않았다. 여기에서는 고정된 정상 집합 S를 membership 판정하는 추상적 모델로 놓는다. 정확한 정의를 코드와 맞춰야 한다. Hull은 서로 떨어진 정상 구역 사이의 빈 공간을 포함할 수 있으며 외곽 이상점이 경계를 팽창시킬 수 있다. 반대로 훈련에서 경험하지 못한 정상 점은 밖으로 나간다. 이 설명은 convex hull의 기하학적 성질과 기존 보고서의 support 논의에 기반한다(https://academic.oup.com/biomet/article-abstract/52/3-4/331/336455). 현장 제품에서 해당 3-D hull 단독 재학습을 표준화했다는 근거는 **not found**.

[벤더] MATLAB ocsvm은 one-class SVM 이상 점수와 학습 데이터의 contamination fraction 설정을 제공한다. 문서 예제의 0.1과 0.01은 사용법 예제일 뿐 공장 정상 데이터의 미래 오경보 확률이 아니다. https://www.mathworks.com/help/stats/ocsvm.html

[제안] one-class score를 $g(z)=\sum_i\alpha_i K(z,z_i)-b$ (정상 쪽이 양수인 관례), radial kernel $K(z,z_i)=\exp(-\gamma\|z-z_i\|^2)$로 구성할 수 있다. $\gamma$는 표준화 차원의 역제곱, $\alpha_i$는 모델 가중치, b는 절편. 기존 일반 보고서의 Schölkopf et al.(2001), Neural Computation, https://doi.org/10.1162/089976601750264965 에 기반한 정의. 정상 holdout에서 score의 하위 분위수를 경보 기준 후보로 정하고, 실제 운영에서 장비별 episode false alarm과 고장 누락을 측정한다. one-class로 바꾼다는 사실만으로 hull 오경보 문제가 해결되지는 않는다.

### 4.2 Inside ratio의 오경보: 비율 관리도에서 배울 것

[제안] 학습과 분리된 정상 검증 자료로 상태별 $p_{0,q}=P(X\in S_q\mid q,\mathrm{healthy})$를 추정한다. 최근 유효한 m개 점의 inside indicator $Z_i=\mathbf1(X_i\in S_q)$, 비율 $\hat p=\sum_i Z_i/m$를 계산한다. 실제로 없는 값이나 품질 BAD를 outside로 바꾸지 말고 결측률로 따로 보낸다.

고정된 S와 독립 Bernoulli 관측, 알려진 p0라는 이상 조건에서 경보를 $\hat p\le c$로 정하면

$$
P_{\mathrm{FA,one}}=\sum_{k=0}^{\lfloor mc\rfloor}{m\choose k}p_0^k(1-p_0)^{m-k}.
$$

JMP 19의 비율 관리도는 이항 기반 분산 형태 $p(1-p)/m$를 이용한다(https://www.jmp.com/content/dam/jmp/documents/en/support/jmp19/quality-and-process-methods.pdf). 그러나 학습 샘플을 그대로 다시 검사하면 p0가 부풀려지고, overlap·자기상관·여러 센서 및 장비 검사·상태 추정 오류가 있으면 위 식은 실제 거짓경보율을 주지 못한다.

가상 예: p0=0.95, m=20, c=0.90, 경보 조건 ≤라고 하면 outside가 2개 이상인 순간 울린다. 이때 $P_{\mathrm{FA,one}}=1-0.95^{20}-20(0.05)0.95^{19}\approx0.2642$이다. 이는 실제 AMS 관측 결과가 아니라 계산한 반례이며 c의 엄격/비엄격 부등호에도 민감하다. 연속 감시가 정상인데 한 번도 울리지 않을 확률은 이보다 더 복잡하다.

[표준적 통계 실무] NIST/SEMATECH e-Handbook의 CUSUM ARL 설명에서 독립 정규 관측의 양측 3σ Shewhart 관리도는 점별 오경보 확률 0.0027, 정상 ARL 약 370.37 표본의 예를 든다. ARL은 평균 첫 경보까지의 샘플 수이며, 위 inside ratio의 실제 ARL과 같지 않다. https://itl.nist.gov/div898/handbook/pmc/section3/pmc3231.htm

연속된 m개 indicator의 자기공분산 $\gamma_\ell$를 이용하면 정상 과정에서

$$
\mathrm{Var}(\hat p)=\frac{1}{m}\left[\gamma_0+2\sum_{\ell=1}^{m-1}(1-\ell/m)\gamma_\ell\right].
$$

정의에서 직접 유도한 항등식이다. 양의 자기상관은 분산을 확대할 수 있다. 겹치는 창의 반복검정까지 포함한 실제 episode 오경보율은 정상 재생에서 직접 측정한다. 기준을 고른 run과 최종 검증 run을 분리하고 정상 장비시간당 오경보 건수, 최초 경보까지의 시간, 모델 재학습 횟수 및 고장 검출 지연을 기록한다. ARL 기준을 tick 수로 환산할 때 비정규 sample interval이면 실제 경과시간 분포를 별도 사용한다.

### 4.3 PSI, ADWIN, Page–Hinkley: 이미 배포 가능한 도구가 보여주는 차이

| 방법 | 공개 제품/구현 | 수치 및 한계 | 출처 |
|---|---|---|---|
| PSI | MATLAB Risk Management Toolbox R2026a 도입, R2026b 도움말 | 0.1 미만/0.1~0.25/0.25 초과의 신용위험 등급 분포 해석. fab에서 동일 경계의 유효성 not found | https://uk.mathworks.com/help/risk/risk.validation.populationstabilityindex.html |
| 통계적 drift 비교 | MATLAB detectdrift | permutation p값과 CI로 warning/drift, 기본 DriftThreshold=0.05, WarningThreshold=0.1. 시계열 exchangeability 문제 별도 해결 필요 | https://uk.mathworks.com/help/stats/detectdrift.html |
| ADWIN | River 공개 구현 | delta와 clock 분리, clock 기본 32개 관측마다 검정, clock=1이면 매 관측. 계산 절감과 검출 지연의 교환 | https://github.com/online-ml/river/blob/main/river/drift/adwin.py |
| Page–Hinkley | River 공개 구현 | min_instances=30, delta=0.005, threshold=50, forgetting alpha=0.9999, 양방향 기본. 입력 수치의 스케일에 민감 | https://github.com/online-ml/river/blob/main/river/drift/page_hinkley.py |
| CUSUM | NIST/SEMATECH e-Handbook | 작은 지속 평균 변화 탐지, reference와 limit의 선택, 정상 ARL과 변화 후 ARL 비교 | https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc323.htm ; https://itl.nist.gov/div898/handbook/pmc/section3/pmc3231.htm |

PSI는 reference bin 비율 $p_i$, target 비율 $q_i$에 대해 $\sum_i(q_i-p_i)\ln(q_i/p_i)$이다. 자연로그, 무차원; 동일 경계·분모, 0 bin 처리(예: 사전 선언한 smoothing)가 필요하다. 변경 감지 임계값과 실제 재학습 필요성을 동일시하지 않는다. 기존 F06의 PSI 통계 검정 관련 논의와 함께 읽는다.

ADWIN은 최근 창을 두 부분 $W_0,W_1$으로 나눠 평균 차이를 검사한다. bounded [0,1] 독립 관측의 고정된 한 split에 대한 Hoeffding 스타일의 설명용 임계값 예는

$$
|\bar x_0-\bar x_1|>\sqrt{\frac12(1/n_0+1/n_1)\ln(2/\delta)}.
$$

여기서 $n_0,n_1$은 각 부분의 표본 수, $\delta$는 해당 단일 양측 검정 오류 상한이다. 이 식은 River의 실제 적응적 분할/분산 보정/다중 검사 구현을 복제한 것이 아니다. 구현과 보증을 확인하려면 Bifet & Gavaldà(2007), SIAM SDM, https://doi.org/10.1137/1.9781611972771.42 및 River 코드를 참조한다. autocorrelated 센서 indicator에서 동일 delta의 보증: not found. clock=32의 시간상 지연은 규칙적 간격 $\Delta$에서 확인 기회 사이가 $32\Delta$라는 뜻이지 변화 검출 상한 자체가 아니다.

Page–Hinkley의 River 증가 방향 구현은 $S_t=\alpha S_{t-1}+(x_t-\bar x_t)-\delta$, $S_t-\min_{u\le t}S_u>\lambda$ 조건을 쓴다. 감소 방향도 따로 감시한다. S, delta, threshold는 입력 스케일에 따라 보정하며, 예를 들어 연속 점수의 표준화 여부와 bounded 여부를 기록한다. Page(1954), Biometrika, https://doi.org/10.1093/biomet/41.1-2.100 ; River 구현 URL은 위 표 참조. 기본값을 정보 시계의 새 보편 규칙으로 승격하지 않는다.

### 4.4 모델 감시에서 모델 배포까지의 절차

[벤더] Azure ML 공식 문서는 입력 drift, 예측 drift, 데이터 품질, 성능 등 복수 감시 신호를 구성하고 각 임계값에 따라 alert/event를 발행한다. ground truth가 들어오는 성능 저하에 따라 retraining job을 시작하는 예와 데이터 축적량에 맞춘 감시 빈도 설정을 안내한다. https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-monitoring?view=azureml-api-2

[벤더] Amazon SageMaker AI의 Model Monitor 문서도 입력·출력 캡처, 기준 통계/제약, 정기 작업, 결과 분석을 분리한다. 현재 문서상 신규 고객에게 제공하지 않으므로 기능 참고만 하며 도입 권고는 아니다. https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-data-quality.html

[제안] TAKT 재학습은 다음 상태 머신으로 정의한다.

1. NORMAL: 문맥과 모델 버전이 확정된 정상 감시; cheap detector 유지.
2. SUSPECT: hull/score/Q/순차 감시가 변했으나 원인 미확정. 증거 저장, 수집률 확대, 실제 설비 상태 확인.
3. DATA_BAD: 센서 단절, 시간 역행, calibration/단위 변경 등의 데이터 오류. 모델 학습 금지, 품질 복구.
4. FAULT: 비정상 공정으로 볼 근거 있음. 기존 정상 기준 동결, 원인·레버 진단. fault를 정상 모델에 넣지 않음.
5. NEW_REGIME: 승인된 레시피/정비/재구성 등 정상 문맥의 실제 변경. 기존 문맥 baseline 재사용 또는 새 baseline 구축.
6. CANDIDATE_MODEL: 독립 검증 데이터로 학습한 새 버전. 현행과 shadow 비교, 운영자/정책 승인 후 전환.
7. ROLLBACK: 성능·오경보·마감 조건을 위반하면 직전 승인 모델로 복귀.

이 절차는 산업 제품에서 감시와 알림을 분리하는 방식 및 AI 위험관리 지침을 바탕으로 한 자체 설계이며 규격상의 상태명은 아니다. 근거: https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-monitoring ; https://www.iso.org/standard/77304.html .

동일 경보의 중복 firing은 incident ID로 묶고 hysteresis, 최소 정상 확인량, cooldown을 적용한다. 단, safety/interlock 또는 새로운 핵심 이벤트는 cooldown으로 억제하지 않는다. 초기 상태의 자료가 부족하면 offline prior를 쓸 수 있으나 추정 불확실성과 외삽 여부를 출력한다. 실제 재학습 승인 후에도 경보 검증 자료는 다시 학습에 섞지 않는다.

## 5. (d) 상태 변화와 현장 맥락: 운전 상태 ID를 단순 클러스터로 만들지 말 것

[표준] ISO 17359 §8.4는 가능한 한 동일 운전조건 또는 정해진 과도 프로파일에서 비교하는 방향이다. SEMI 정보·제어 표준군에는 장비, 공정 모듈, 기판, 작업의 추적 수단이 있다. https://cdn.standards.iteh.ai/samples/71194/c551f4c170654bb19be2ee017d144969/ISO-17359-2018.pdf ; https://www.semi.org/en/products-services/standards/information_and_control

[벤더] INFICON FabGuard EPI 사례는 clean recipe의 CEID 이벤트, 레시피 필터 및 timer를 결합한다. 특정 구성에서 시작/종료 구별을 위한 3초 지연과 12시간 미실행 알림을 예시하며, 3개의 EPI trigger와 하나의 보고서로 구성한다. 절대 공장 표준값, 실제 수율 개선률, 지연 민감도는 not found. https://www.inficon.com/en/news/implementing-fabguard-epi-for-monitoring

[제안] 공통 상태는 (장비/모듈, 명령 상태, 실제 상태, 레시피 및 step, 제품군/부하, PM 이후 사용량, data quality, 모델 버전)의 문맥으로 기록한다. 모든 조합을 별도 모델로 생성하는 것이 아니라 공유 baseline 및 상태별 보정 모델을 두고, 희귀 문맥은 계층형 fallback으로 대응한다. 외부 상태 신호가 관측 상태와 충돌하면 UNKNOWN/TRANSITION으로 판단하고 정밀 수집을 켠다.

다음은 12공정 중 정보 시계를 선정하는 예시 가설이며 공정별 수집률을 외부 자료로 확인한 것이 아니다.

| 공정 묶음 | 빠른 사건/시계 예 | 비교 문맥/장기 특징 | 유의점 |
|---|---|---|---|
| 세정·도포·현상 | 레시피 step, 유량/압력 이상, 밸브 이벤트 | 화학액 사용량, 유량·온도 패턴 | 짧은 transient를 주기 평균으로 제거하지 않음 |
| DUV·플라즈마 식각 | recipe 시작·종료, 설정/실측 불일치 | 제품/step/chamber, 시간 또는 wafer 사용량 | setpoint 전환 자체는 새 fault가 아님 |
| 식각 후 계측·전기검사 | 측정 완료, 불량·품질 결과 도착 | lot/제품군, 최근 유효 검사 이후 노출량 | 지연 라벨을 이전 판단에 소급 누출하지 않음 |
| 다이싱·다이 접착·와이어 본딩 | 개별 작업/진동/힘 등 관련 이벤트 | 부품/recipe, 공구 수명, 재료 lot | 모니터링 clock과 동작 주기 분리 |
| 몰딩·마킹/포장 | 배치·작업 전이, 알람, material event | 배치, 금형, 교체 이벤트 | 정상 배치 전환과 불량 변화 구별 |

표의 설계 근거는 SEMI E157/E90/E134의 문맥과 이벤트 구분, ISO 조건 감시이다. https://www.semi.org/en/products-services/standards/information_and_control ; https://www.iso.org/standard/71194.html . 각 공정의 확정 적정 수집률·pattern window: **not found**, 실제 신호의 대역·고장 진행 및 센서 능력으로 보정할 것.

### 5.1 선택적으로 수집한 데이터는 더 이상 동일한 모분포 표본이 아니다

[제안] 평상시 1초에 한 점, 이상 의심 시 더 빠르게 수집한다면 점 비율은 물리시간 비율과 다르다. 단순한 예로 정상/의심 구간의 포함 확률이 각각 $\pi_N,\pi_S$이면 관측 집합에서 의심의 비중은 $\pi_S P(S)/[\pi_S P(S)+\pi_N P(N)]$이 된다. 이는 조건부 확률에서 유도한 식이며, $\pi_S>\pi_N$이면 실제 시간 비율보다 커진다. point inside ratio를 관측 정책에 따라 바뀌는 지표로 인정해야 한다.

원시 고정-rate sentinel을 독립 유지하거나, 고정 물리시간 grid에서 평가하고, 임의 포함확률이 확실한 경우에만 inverse probability weighting을 검토한다. 완전히 수집하지 않은 영역($\pi=0$)의 통계를 가중치로 복원할 수 없다. NIST의 공개 CMP 동적 샘플링 연구는 불확실성이 높은 곳에서 선택적으로 측정하는 실제 형태의 인접 증거다(https://doi.org/10.1109/TSM.2025.3531920). 위 선택 편향식 및 보정은 TAKT용 통계적 설계 추론이다.

## 6. (e) 수치가 있는 산업 사례와 계산–품질의 증거 수준

| 출처/연도/발표처 | 실제 비교 또는 정량 결과 | 무엇을 측정했는가 / 한계 |
|---|---|---|
| Nduhura Munga, Dauzère-Pérès, Vialletelle, Yugma (2012), Winter Simulation Conference, STMicroelectronics Crolles | 300 mm fab의 초기 산업화 평가에서 lot 검사 작업 30% 초과 생략 가능, 생산 material-at-risk 증가 없음 | 검사량·위험 지표의 결과. CPU 초·TAKT root-cause 정확도·레버 해결률 보증 아님. https://www.informs-sim.org/wsc12papers/includes/files/inv247.pdf |
| Han, Miller, Moyne, Vogl, Penkova, Jia (2025), IEEE Transactions on Semiconductor Manufacturing 38(2), NIST 등 | 공개 CMP 데이터 replay. 50개 초기 학습점, predictive variance threshold percentile 0.8에서 OGP(SE) 두 그룹 샘플 81/69, BARX 53/31; 고정 샘플링 비교 수 88/92 | 적게 측정하는 BARX가 더 부정확할 수 있음. 아래 표 참조. 실제 fab 온라인 배치/CPU 절감률은 not found. https://doi.org/10.1109/TSM.2025.3531920 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 |
| Boruah & Roy (2019), Journal of Water Process Engineering, Event triggered nonlinear model predictive control for a wastewater treatment plant | BSM1 모의 폐수 처리에서 conventional NMPC 대비 계산·통신 부담 약 50% 감소 보고; PI 대비 EQ/OCI 개선 | 산업 공정 벤치마크 시뮬레이션. 실플랜트 현장 배치 증거 아님. 세부 CPU 초 및 ETNMPC 대 NMPC 정확한 품질 차는 이번 공개 초록에서 not found. https://doi.org/10.1016/j.jwpe.2019.100887 |
| PDF Solutions/Cimetrix (2020), 현장 엔지니어 사례 | 1 kHz 취득, 1초 단위 배열 전송 | 보고 효율 향상 서술. 1,000개 값은 그대로 취득됨. 계산 절감률·검출률 not found. https://www.pdf.com/cached-data-a-new-feature-in-eda-freeze-3/ |
| INFICON, FabGuard EPI 사례 | recipe 이벤트 + 타이머, 3초 지연 및 12시간 알림 설정 예 | 불필요 경보 저감 목적. 대조군의 경보율·CPU·수율 수치 not found. https://www.inficon.com/en/news/implementing-fabguard-epi-for-monitoring |

### 6.1 공개 CMP 데이터의 실제 trade-off를 자세히 보기

Han et al. 2025, 위 논문 p.238 Table VII 및 Fig.10, 다음은 threshold percentile 0.8의 실험 숫자이다(원문 PDF 표 직접 확인).

| 모델 | 그룹 1 / 2 측정 샘플 | MSE 그룹 1 / 2 (MRR 단위 제곱) | MAPE 그룹 1 / 2 (%) |
|---|---:|---:|---:|
| BARX | 53 / 31 | 49.32 / 111.11 | 7.56 / 10.59 |
| OGP (SE kernel) | 81 / 69 | 19.40 / 30.27 | 4.76 / 5.59 |
| OGP (RQ kernel) | 92 / 102 | 20.44 / 27.44 | 4.98 / 5.05 |
| OGP (Matérn kernel) | 82 / 93 | 19.56 / 28.14 | 4.78 / 5.16 |

출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 ; https://www.nist.gov/publications/comparative-study-semiconductor-virtual-metrology-methods-and-novel-algorithmic .

$\mathrm{MSE}=\frac1n\sum_i(y_i-\hat y_i)^2$, $\mathrm{MAPE}=\frac{100}{n}\sum_i|(y_i-\hat y_i)/y_i|$ [%], n은 평가 관측 수이며 $y_i$는 실제 material removal rate(MRR), $\hat y_i$는 예측값. 0 분모는 별도 처리해야 한다.

OGP(SE)는 논문의 fixed sampling 수 88/92와 비교하여 각각 7/88, 23/92만큼(약 7.95%, 25%) 측정 수가 감소한다. 계산한 것은 샘플 수 차이이지 CPU 시간 감소가 아니다. 더 적은 샘플의 BARX는 두 그룹에서 MAPE가 높다. OGP RQ 및 Matérn은 일부 그룹에서 fixed 수보다 더 많이 측정한다. 따라서 동적이라는 이유만으로 항상 절약되지 않는다. 저자들은 BARX의 predictive variance가 지나치게 낮아지는 문제와 threshold percentile 1에서 온라인 학습에 필요한 표본이 부족해지는 성능 붕괴를 지적한다. 고정 측정 개수와 표 VII의 수치에 초기 학습점을 어떤 방식으로 포함하는지는 논문 비교조건을 그대로 따르고, 새 분모로 비용 절감률을 확대 해석하지 않는다.

### 6.2 산업화의 간극

STMicroelectronics WSC 사례가 특히 중요한 이유는 복잡한 알고리즘을 그대로 배치한 것이 아니라 문맥별 카운터를 사용해 위험 계산을 단순화했으며 검사 장비 qualification, 검사 계획, excursion 관리의 실무적 문제가 함께 발생했기 때문이다. 해당 논문은 대량 데이터 처리와 IT·ROI·현장 협업의 난점을 명시한다. 이 관찰을 TAKT에는 저렴한 요약 상태, 캐시 무효화, action feasibility, 기존 업무 절차와의 연결로 적용한다. https://www.informs-sim.org/wsc12papers/includes/files/inv247.pdf

위 문헌에서 **실제 fab에서 per-signal entropy/MI 기반 clock을 사용하여 PCA·원인 순위·레버 what-if를 호출하고, 동일 예산·동일 고장 사건에서 fixed clock보다 경제적 해결률을 얼마나 개선했는지**에 대한 직접 정량 근거: **not found**. 30%, 약 50%, 25% 등은 서로 다른 분모이고 합하거나 TAKT 목표치로 채택하지 않는다. 실무 제품에서 MI 첫 최소값이나 MSE를 결정 스케줄러의 보편 지연으로 쓰는 공개 성공 사례 역시 not found.

## 7. 권장 설계: AMS의 정보 시계를 실행 계약으로 바꾸기

### 7.1 시계 레지스트리

[제안] 아래 필드는 기존 단계 순서를 바꾸는 것이 아니라 단계별 호출권을 명문화한다. 출처 모델은 SEMI DCP, OPC UA MonitoringParameters, Rockwell task, ISO condition monitoring이다.

| 시계 | 저장 값 | 실행 조건 및 강제 처리 |
|---|---|---|
| 취득 | requested/actual interval, sensor bandwidth, timestamp quality | 설비·고장별 최소 요구를 충족. 위험 사건은 fast path |
| 보고/저장 | deadband, min/max report time, queue size, raw ring buffer | 품질/상태 변경 즉시, 정상 변화 없으면 heartbeat |
| 패턴 | embedding lag, m, W_pattern, W_fit, 최소 유효 표본 | 상태별 추정; 새 후보는 별도 검증 |
| 상태 | command/observed mode, recipe step, transition age | 장비·작업 이벤트 우선, 미확인 시 보수적 fallback |
| 진단 | evidence revision, last snapshot, uncertainty, maximum age | 상태 전환·증거 변화·마감에 따라 stage dirty 표시 |
| what-if | worker budget, deadline, snapshot version, action validity, candidate bound | 값 변화가 아니라 실행 가능한 action과 위험 변화에 따라 호출 |
| 재학습 | baseline model ID, detector configuration, label availability, cooldown | 정상 변경의 확인 및 새 모델 승인; fault 중 기준 동결 |

근거: https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://reference.opcfoundation.org/specs/OPC-10000-4/7.21 ; https://www.rockwellautomation.com/en-be/docs/studio-5000-logix-designer/37-00/contents-ditamap/studio-5000-logix-designer/tasks--programs--and-routines/tasks/guidelines-to-identify-and-manage-tasks.html ; https://www.iso.org/standard/71194.html .

### 7.2 혼합 실행기의 의사코드(설계 제안)

    on raw_tick_or_event(e):
        record source time, receive time, quality, context, sequence
        run mandatory detector/interlock path
        update regime and cheap residual/risk features
        invalidate affected stages by dependency/version
        for j in decision_engines:
            due = critical_event(j) or expired_validity(j) or max_age(j)
            useful = material_evidence_change(j) and positive_expected_value(j)
            if due or (useful and cooldown_elapsed(j)):
                merge duplicate requests without losing earliest deadline
                enqueue(j, deadline, risk, snapshot_version)
        dispatch only tasks fitting reserved resource and deadline budgets
        if infeasible: flag deadline_miss, execute validated fallback/escalate
        before publishing: recheck snapshot/context and action feasibility
        record start/end, skipped reason, compute, decision, effects

정해진 시간 안에 실행되지 못하는 강제 작업을 단순 skip으로 숨기지 않는다. 발생 당시의 원시 fault ID(정답)는 오프라인 검증에만 쓰고 런타임 trigger에는 관측 가능한 사건·설비 신호만 제공한다. 보장할 수 있는 자원 한도와 서비스 지연을 사전에 분리하며, 여러 설비가 동시에 바뀌는 경우를 최악 부하로 검증한다. 설계 근거: https://literature.rockwellautomation.com/idc/groups/literature/documents/rm/1756-rm094_-en-p.pdf ; https://www.mathworks.com/help/mpc/ug/qp-solver.html .

캐시 키는 equipment/chamber/context/model_version/evidence_revision/dependency_revision/horizon/objective_version/action_constraint_version/seed-set를 포함한다. 설정, 승인된 정비, 재고, 생산 작업, 경제성 장부 변경은 센서가 조용해도 의사결정 캐시를 무효화한다. 중복 요청을 병합해도 safety event 자체와 발생시각은 원장에 남긴다. stale 결과는 제출하지 않고 재검증하거나 만료한다.

### 7.3 현재 79초 병목은 호출 빈도만 줄여 해결되지 않는다

사용자가 제시한 79초를 후보당 일정한 실행시간으로 **가정**하고 병렬화·기타 비용이 없으면 한 결정의 최대 후보 수는 $\lfloor120/79\rfloor=1$이다. 두 후보를 순차 평가하려면 평균이 아니라 해당 두 건의 합계가 남은 예산 이하여야 한다. 동일 시간이라면 후보당 최대 60초이고, 전처리·검증·큐 비용을 $C_o$초로 측정하면 두 건 목표는 $(120-C_o)/2$초 이하이다. 이는 프로젝트 숫자에서 나온 산술 제약이지 외부 산업 수치가 아니다.

따라서 다음을 동시에 수행한다.

- 먼저 조절 가능한 레버의 존재·권한·시간·정비 상태를 검증하여 불가능 후보에는 expensive solve를 할당하지 않는다.
- 장비 후보의 불확실성이 높으면 cheap evidence 및 다수 후보의 낮은 비용 screening을 우선한다. 사용자의 원칙에 따라 고정 top-5가 아니라 점수의 구분 불확실성·남은 예산·가치로 후보 집합을 결정한다.
- 79초 엔진 자체의 snapshot reuse, warm start, 부분 재계산, surrogate의 정확도와 중단 가능한 실행을 별도 과제로 검증한다. 절감한 배경 계산 예산이 동일 의사결정의 후보 예산으로 옮겨가는지는 스케줄러 계약에서 명확히 한다.
- 사람/사고/차량처럼 사건의 잔여 수명이 계산 및 조치 시간보다 짧은 경우, 현 레버가 줄일 수 있는 손실이 없으면 예방·기록·상위 관리로 보낸다. 자연 종료를 레버 성공으로 세지 않는다.
- 물리 효과와 경제 조건 만족을 별도 지표로 유지한다. 내부 퍼널 0/81에서 단순히 비열등하다는 이유로 채택하지 않고, 실제 개선 또는 최소한 병목 악화 없음 및 신뢰할 수 있는 대응능력 개선을 입증한다.

이 우선순위는 프로젝트 상황에 대한 제안이다. 벤더의 iteration limit와 constraint 검토가 방향을 뒷받침하지만 정확한 79초 solver 개선 방법과 절감률은 코드 및 프로파일링을 보지 않아 **not found**. https://www.mathworks.com/help/mpc/ref/mpc.html ; https://www.mathworks.com/help/mpc/ug/qp-solver.html .

## 8. 현장 인수 시험(commissioning) 및 판정 계약 제안

Darby & Nikolaou(2012)의 산업 MPC 실무는 공정 시험, 모델 개발, 현장 시운전 및 운영자 교육을 단계로 다룬다(https://doi.org/10.1016/j.conengprac.2011.12.004). ISO 17359는 감시 조건/측정 위치/기록을 고려한다(https://www.iso.org/standard/71194.html). EDATester의 다중클라이언트 성능 시험 또한 고부하 검증의 참고가 된다(https://www.pdf.com/products/cimetrix-connectivity-control/edatester/?hsLang=en). 다음은 TAKT 고유 인수 시험 명세다.

### 8.1 실험 팔

| 팔 | 실행 계약 | 분리하려는 효과 |
|---|---|---|
| A | 현행 켜진 AMS 설정 그대로 | 현재의 기준판 |
| B | 동일 원시 취득/모델 + fixed engine clock, 평균 CPU를 혼합 방식과 맞춘 여러 주기 | 단순히 적게 실행하는 효과 |
| C | event + max-age + deadline, 기존 특징/순위/레버 유지 | 엔진 호출 시간 선택의 순수 효과 |
| D | C + 상태별 수집/패턴 후보 추정 | 입력 시간척도의 추가 영향 |
| E | D + 별도 drift/retraining gate | 재학습 운영 변화의 영향 |
| F | C/E + 값싼 후보 screening 또는 solver 개선 | 계산 절감이 적중 후보 증가로 이어지는지 |
| 진단용 oracle | 참 장비 또는 참 레버 제공, 동일 action 평가 | 가동 정책 아님; 원인 조준과 물리/경제 한계를 분리 |

현행 기준판과 각 개선은 같은 사건 생성 시드 및 모델 버전을 사용한다. 정책의 다른 실행 횟수가 RNG 순서를 바꾸지 않도록 외생 사건 난수와 정책 난수를 분리한다. 기존 62 pinned moments와 81 scorable events를 우선 재생하되, 새로운 데이터/시드로 검증하고 모델 학습/임계값 조정/최종 평가를 분리한다. 상태별 짧은 정상/이상 구간, drift, sensor dropout, recipe 전환, 동시다발 사건, queue overflow를 주입한다. 주입한 fault 정보를 실제 알고리즘 입력으로 쓰지 않는다.

### 8.2 측정 지표 및 분모

| 지표 | 정의 | 해석 |
|---|---|---|
| 호출 절감 | $1-N_{\mathrm{calls,new}}/N_{\mathrm{calls,base}}$ | 호출 한 건 비용 동일할 때만 CPU 절감과 비례 |
| CPU 절감 | $1-C_{\mathrm{CPU,new}}/C_{\mathrm{CPU,base}}$ | detector, scheduler, serialization, 재학습, solver를 모두 포함한 CPU초 |
| wall-clock 절감 | $1-W_{\mathrm{new}}/W_{\mathrm{base}}$ | 동일 하드웨어·동시성; CPU초와 별도 |
| 보고량 | 전체 bytes, events, raw observations per asset-hour | 압축/전송 효과 |
| 마감 위반율 | deadline miss / 마감이 부여된 모든 작업(실행 생략·큐 드롭 포함) | 평균으로 최악을 숨기지 않음 |
| 상태별 경보 부하 | 정상 기간 false alarm episode / 정상 장비시간 | 알림 중복과 실제 fault 분리; 시간 단위 고정 |
| detection | 검출한 eligible fault / 감지 평가 가능 fault | 현행 59/65와 같은 분모 규칙 |
| equipment/cause/lever | 올바른 장비·원인·연결 및 feasible 레버 / 해당 단계 평가 가능 사건 | top-1과 집합 정답, 분모와 제외 이유 별도 |
| physical clearance | action으로 해소 확인된 fault / 실제 평가 가능한 전체 fault | 자연 종료·대기 대조군 확인 |
| final resolution | 모든 경제 판정 조건까지 충족한 fault / 전체 scorable fault | 현재 0/81과 직접 비교 |
| action yield | 실제 물리 해소 또는 최종 해결 건수 / 평가한 action 수 | 값싼 선별 및 solver 성과 |
| 경제 손실 | 동일 장부의 fault 손실 + action 비용 + 관련 에너지/품질/생산 손실 | 물리 해소와 별개로 기록 |

분모 0이면 NA, 퍼널 표에는 조건별 도달 건수와 전체 eligible 기준 값을 모두 적는다. 평균 검출지연뿐 아니라 누락 및 종료 전에 검출하지 못한 건수를 보존한다. 안전 대응 시간의 hard limit, 경제 손실 허용 여유 및 비열등성 margin은 사용 목적에 맞춰 사전 등록하고, 본 조사에서 산업 공통의 해당 숫자는 **not found**. 독립 seed 단위의 paired 차이와 uncertainty interval을 계산하고 사건별 상관이 있으면 사건을 독립 반복으로 세지 않는다. zero-event 기준에서 단순 상대 향상률은 계산하지 않는다. 현행 baseline과 동일 평균 CPU의 fixed 팔 모두를 상대로 평가해야 한다. 근거는 현장 사례의 위험–용량 교환과 QP 실행 제약이며 구체적인 TAKT 판정은 제안이다(https://www.informs-sim.org/wsc12papers/includes/files/inv247.pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 ; https://www.mathworks.com/help/mpc/ug/qp-solver.html).

## 9. 예상 실패 모드와 중지 조건

| 실패 | 관찰할 신호 | 방어 및 중지 조건 | 실무 근거 |
|---|---|---|---|
| 샘플링이 너무 느려 짧은 고장 소실 | raw vs downsample에서 이벤트 유실 | 필터·상한 주기 재설정, fast path 강제 | https://www.ni.com/en/shop/data-acquisition/measurement-fundamentals/analog-fundamentals/anti-aliasing-filters-and-their-usage-explained.html |
| 보고 빈도를 취득 빈도로 오인 | 누락/중복 timestamp, queue overflow | 원본 시계·배열 메타데이터·손실 플래그 | https://reference.opcfoundation.org/specs/OPC-10000-4/5.13 |
| 데이터 침묵을 정상으로 오인 | stale verified time, BAD status | heartbeat 및 max-age; 안전한 fallback | https://reference.opcfoundation.org/specs/OPC-10000-4/7.11.4 |
| 정상 레시피 전환이 drift 경보 | step 경계에서만 detector spike | 레시피 문맥 및 과도 구간 모델 | https://www.inficon.com/en/news/implementing-fabguard-epi-for-monitoring |
| hull 안의 residual fault | inside 유지, Q 증가 | $T^2$ 및 Q/개별 센서 감시, 이상 진단 | https://www.jmp.com/content/dam/jmp/documents/en/support/jmp19/quality-and-process-methods.pdf |
| 재학습이 고장을 정상화 | baseline이 이상 구간을 흡수 | 정상 확인 및 shadow 검증 전 배포 금지 | https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-monitoring |
| delta·clock이 과도해 미검출 | 분포 변화 시 늦은 경보 | 입력별 검정 빈도와 threshold 조정, 지속 감시 | https://github.com/online-ml/river/blob/main/river/drift/adwin.py |
| 불확실성 과소평가 | 매우 낮은 variance인데 오차 증가 | 강제 sentinel/노출 한도/재보정 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 |
| 모든 엔진 동시 trigger | 큐 지연, deadline miss, stale result | 우선순위·자원 예약·병합·hard cap | https://www.rockwellautomation.com/en-be/docs/studio-5000-logix-designer/37-00/contents-ditamap/studio-5000-logix-designer/tasks--programs--and-routines/tasks/guidelines-to-identify-and-manage-tasks.html |
| 후보 부족·불가능 레버·자연종료 | 높은 감지율, 낮은 action yield | feasibility gate, 대기 대조군, 경제성 별도 확인 | 프로젝트 내부 잠정 측정; 산업 보편 수치 not found |
| 경보 과다·대응 불능 | 정상 장비시간당 alarm, 미처리 건 증가 | 경보 합리화, 대응 가능한 경우에만 운영 경보, 무시된 건 원장 기록 | https://webstore.iec.ch/en/publication/65543 |

IEC 62682의 공개 설명은 경보가 운영자의 비정상 상태 대응을 돕도록 하는 관리 체계를 명시한다. AMS 내부 상태 변화 모든 것을 운영자 경보로 발행하지 말아야 한다는 것은 해당 목적에서 도출한 권고이다. 표준의 세부 경보율 권고 원문은 유료 본문 접근 제한으로 본 보고서에서는 직접 인증하거나 숫자를 채택하지 않았다.

## 10. 판정 및 자료의 한계

1. **확립/표준**: 수집 계획의 사건/예외/trace 분리, 협상 가능한 취득 간격과 변경 보고, 상태·시간·품질 기록, 고장 진행과 위험에 따른 감시 간격 선정 방향. 구체 지원 여부는 개별 장비·프로토콜 구현에서 시험해야 한다.
2. **실무 관행·제품 기능**: 주기 작업과 사건 작업의 혼합, 값의 데드밴드와 최소/최대 시간, 예산 제한 및 하위 제어 계층, drift alert 및 모델 성능 감시. 제시한 10 Hz, 100~1000 ms, 3초, 12시간, 10~25% 등의 수치는 각각 맥락이 다르다.
3. **현장/인접 실험**: STMicroelectronics의 위험 기반 검사 생략, NIST 공개 CMP 데이터의 불확실성 기반 검사 선택, 폐수처리 BSM1 사건 기반 MPC. 실제 TAKT 12공정의 전체 해결률 보증은 아니다.
4. **검증 전 가설**: 정보 시계로 비싼 의사결정을 선별하면 절약한 자원을 올바른 후보의 검증에 사용할 수 있다. 그러나 state misclassification, 잘못된 VoI, 불가능 레버, latency, 경제조건으로 0/81이 그대로 유지될 수 있다.
5. **not found**: 보편적인 1/4 jitter 규칙; 3-D polygon inside-ratio의 공장 공통 임계값; SEMI/ISO/IEC의 엔트로피/AMI 기반 optimizer 시계 공식; fab별 비공개 수집 설정; TAKT와 동일한 종단 해결률 및 계산 절감의 paired 산업 벤치마크; GCMI와 MSE를 활용한 전체 FDC 의사결정 엔진의 공개 비교 CPU 수치.
6. **자료 접근 한계**: ISO 17359는 공개 미리보기의 §8.4~8.8을 확인했고, SEMI/IEC의 유료 조항 전부는 접근하지 않았다. JMP PDF의 표 및 공식 문서 텍스트는 확인했지만 해당 PDF의 페이지 이미지 요청은 실패했다. 일부 ScienceDirect 원문 열람은 접근 제한으로 저자·초록 및 공개 검색 발췌만 사용했다. STMicroelectronics 논문과 NIST CMP 논문은 원문 PDF/페이지를 확인했다. 벤더 성공 사례를 독립 재현했다고 주장하지 않는다. 조사에는 실제 AMS 코드, 고장별 마감, 센서 원시 로그, CPU profile을 포함하지 않았으므로 개별 파라미터 채택값은 제안하지 않는다.

## 11. 최종 권고 — 이 시각이 TAKT에 바꾸는 것

| 우리 경우에 바꿀 것 | 직접 뒷받침하는 출처 |
|---|---|
| 정보 시계를 수집 계획·전송·패턴·진단·최적화·학습의 여러 실행 계약으로 정의 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://reference.opcfoundation.org/specs/OPC-10000-4/7.21 |
| 고장 진행·위험·운전 조건이 샘플링 상한을 정하고 AMI/ACF/GCMI/MSE는 패턴 후보에 사용 | https://www.iso.org/standard/71194.html ; https://www.mathworks.com/help/predmaint/ref/phasespacereconstruction.html ; https://github.com/robince/gcmi |
| 1/4 jitter를 검증되지 않은 가설로 격리; 시간오차와 값의 deadband를 별도로 보정 | https://www.analog.com/en/resources/analog-dialogue/articles/2021/09/30/23/33/the-easy-steps-to-calculate-sampling-clock-jitter-for-isolated-precision-high-speed-daqs.html ; https://reference.opcfoundation.org/specs/OPC-10000-4/7.22.2 |
| event + periodic fallback, 검증 신선도, 큐 상한과 마감·solver 실행 제한 적용 | https://reference.opcfoundation.org/specs/OPC-10000-4/7.11.4 ; https://www.rockwellautomation.com/en-be/docs/studio-5000-logix-designer/37-00/contents-ditamap/studio-5000-logix-designer/tasks--programs--and-routines/tasks/guidelines-to-identify-and-manage-tasks.html ; https://www.mathworks.com/help/mpc/ug/qp-solver.html |
| 3-D hull은 표시/보조 점수로 유지하고 residual Q·정상 ARL·상태별 holdout 및 순차 감시를 결합 | https://www.jmp.com/content/dam/jmp/documents/en/support/jmp19/quality-and-process-methods.pdf ; https://itl.nist.gov/div898/handbook/pmc/section3/pmc3231.htm ; https://github.com/online-ml/river/blob/main/river/drift/adwin.py |
| drift alert와 재학습 승인, 새 모델 검증·롤백을 분리 | https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-monitoring ; https://www.iso.org/standard/77304.html |
| 상태뿐 아니라 recipe/step/chamber/lot/PM 문맥과 누적 위험량을 스케줄 입력에 포함 | https://www.semi.org/en/products-services/standards/information_and_control ; https://www.inficon.com/en/news/implementing-fabguard-epi-for-monitoring ; https://www.informs-sim.org/wsc12papers/includes/files/inv247.pdf |
| 현행 및 동일 CPU 예산 fixed 팔 대비 실제 계산시간, 마감, 후보 적중·물리 및 경제 해결을 함께 시험; 30% 검사 절감이나 약 50% 모의 MPC 절감을 목표 수치로 이식하지 않음 | https://www.informs-sim.org/wsc12papers/includes/files/inv247.pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 ; https://doi.org/10.1016/j.jwpe.2019.100887 |
