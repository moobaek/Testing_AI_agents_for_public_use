---
id: M103-webgpt
question_id: M103
domain: manufacturing-processes
source: webgpt
title: 구동계 탑재의 정렬 오차와 조립 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_POWERTRAIN_FIT 행의 공정 모델·실측 연결 한계
---
# M103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M103 연구 보고서 — 정렬 제한형 파워트레인 맞물림 시간의 축약 물리 모델

조사일: 2026-11-28  
대상: 이산시간 제조 시뮬레이터의 배터리·금속가공·조립·운반 계열 중 정렬 오차가 지배하는 파워트레인 결합 공정.  
방법: 일반 웹 검색 및 공개 원문·표준 소개·공개 데이터 설명 확인. Deep Research 미사용.

## 0. 결론 및 채택 판정

**권고 모델: 공차 누적에 의해 초기 상대 자세를 결정하고, 준정적 접촉·컴플라이언스 및 정렬 탐색의 상태 전이를 계산하는 혼성 축약 모델(hybrid quasi-static contact/compliance and search model).** 단순한 공차 초과량 → 고정 지연시간 회귀식보다, 기하학적 정렬·힘 제한·회전 위상·재시도·안착 판정의 인과관계를 분리하는 것을 권한다. 근거는 Whitney의 준정적 조립 모델, NIST의 오차·탐색별 실제 삽입 실험, Ford의 변속기 스플라인 조립 특허, Tang 등의 힘 피드백 이송 실험이다. 출처: https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1109/TRO.2018.2791591 ; https://patents.google.com/patent/GB2296485A/en ; https://doi.org/10.1109/AIM.2016.7576815

채택 수준은 **물리 구조 채택, 계수는 설비별 계측 후 채택, 실제 파워트레인 시간 정확도는 미검증**이다. 공개 원형 핀 실험을 가지고 엔진-변속기 결합의 초 단위 시간을 직접 확정할 수 없다. 공정별 제품 형상, 중량 및 지지조건, 윤활, 복수 위치결정 핀, 스플라인 치형·각위상, 탐색 방식, 조립력 한계가 필요하다. 일반 원형 삽입과 복수 스플라인의 차이는 아래 자료로 뒷받침되며, 양산 파워트레인의 정량적인 일반화 계수는 이번 조사에서 **not found**. 출처: https://doi.org/10.1115/1.3149634 ; https://patents.google.com/patent/GB2296485A/en ; https://www.iso.org/standard/77819.html ; https://doi.org/10.1098/rsos.221021

### 0.1 근거의 수준

| 구분 | 의미 | 이번 보고서 적용 |
|---|---|---|
| 확립 | 표준의 정의, 주어진 가정에서의 역학식, 공개된 실험 결과 | ISO 치수공차/자세 반복정밀도, 준정적 힘 평형, 특정 시험에서 관찰된 시간·힘 |
| 일반 실무/보고 사례 | 특정 설비의 작업 방식 또는 계측·제어 방법 | RCC, 위치/힘 혼합제어, 스파이럴 탐색, 스플라인 회전 탐색 |
| 조건부·논쟁/제한 | 모델 가정 또는 다른 시스템으로 전이 가능성이 불확실 | 2차원 접촉의 jam 판정, 보편 마찰계수·강성·시간 계수, 고정 성공확률 |
| 본 보고서 제안 | 시뮬레이터 구현을 위한 유도식·판정·시험 설계 | 혼성 상태기계, 속도/힘 제한, 검색 범위, 검증 계약 |
| not found | 이번 검색에서 해당 근거를 확인하지 못함 | 실제 양산 파워트레인 원시 시계열, 설비별 불확도·검증 허용치 등 |

근거를 분리한 이유: 공차는 허용 형상, 반복정밀도는 반복 위치의 분산, 컴플라이언스는 하중-변위 관계, 조립시간은 제어·작업 순서의 결과이다. 네 항목을 동일한 상수로 취급하지 않는다. 참조: https://www.iso.org/standard/45975.html ; https://www.iso.org/standard/22244.html ; https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1109/TRO.2018.2791591

### 0.2 검색 범위 및 한계

검색어는 automotive/powertrain/engine/transmission mating, torque converter assembly, spline alignment, peg-in-hole insertion, remote center compliance, friction identification, fixture tolerance, robot repeatability, insertion force/success rate, public dataset, verification validation 등으로 확장했다. 직접 확인한 자료에는 Whitney 원 논문의 USPTO 공개 증거 사본, NIST 논문 및 기술보고서 PDF, Tang 학회 원문, Alpek 학회 원문, Li 저널 원문, NIST 데이터 페이지, Zenodo 데이터 페이지, ISO 공식 표준 페이지가 포함된다. 일부 PDF 페이지의 스크린샷 요청은 실패했으므로 그 경우 텍스트 추출 및 원문 그림/표 번호에 의존했으며, Tang Table I은 페이지 이미지도 확인했다. Ford 특허는 공개 특허 원문 검색 결과로 확인했고 Gravel 등의 학회 논문은 공개 초록만 확인했다. SAE 논문도 공개 초록 수준이다. ZIP/XLSX 파일의 존재·구조·다운로드 URL은 확인했으나 본 조사에서 직접 전체 행을 내려받아 재집계하지 않았다. 따라서 표 수치는 원 저자의 발표값 또는 명시적으로 표시한 산술 유도값이며, 독립 재현 완료를 뜻하지 않는다. ISO 유료 전문 전체는 검토하지 못했다.

## 1. (a) 공정 경계 및 측정 방법

### 1.1 어떤 결합을 모델링하는가

공정 이름: alignment_limited_powertrain_mating. 가정: 자동화된 엔진-변속기 또는 모터-감속기와 같은 축방향 결합이며, 순수 간극 끼워맞춤과 위치결정 핀·스플라인의 정렬에 걸리는 시간을 주로 다룬다. 압입, 체결 토크 형성, 접착 경화, 엔진 작동 중 진동은 별개 공정이다. 실제 대상 제품 CAD·공차표·PLC 레시피가 제공되지 않았으므로 특정 OEM의 실제 공정 구성으로 단정하지 않는다.

실제 변속기 조립 근거: Ford의 US5794339 (1998)/GB2296485A (1996)는 토크 컨버터와 변속기 서브어셈블리의 복수 스플라인을 맞추기 위한 유연 지지부, 축방향 위치 검출, 왕복 회전 장치의 실시형태를 설명한다. 여러 스플라인이 독립 회전할 수 있어 단일 원형 핀 정렬로 축약하기 어려운 사례다. 특허는 제안된 장치의 근거이지 독립적으로 계측된 생산시간이나 성공률의 근거는 아니다. https://patents.justia.com/patent/5794339 ; https://patents.google.com/patent/GB2296485A/en

Gravel, Maslar, Zhang, Nidamarthi 외 (2008), 7th World Congress on Intelligent Control and Automation (WCICA), Toward Robotizing Powertrain Assembly: 자동차 변속기 토크 컨버터 및 기타 파워트레인 조립의 로봇 적용을 보고한다. 공개 초록 확인, 정량 원표 not found. https://doi.org/10.1109/WCICA.2008.4592981 ; https://www.researchgate.net/publication/224324188_Toward_Robotizing_Powertrain_Assembly

Hay, Dutfoy, Ligier, Merçay (2024), SAE WCX, Study of the Connection between E-Machine and Gearbox of a Hybrid Powertrain: Renault의 스플라인 연결 및 오정렬, 마찰·마모, 부품 거동 모델링 사례. 이 자료의 초록은 연결부 사용 중 신뢰성 문제를 다루며 조립 소요시간 데이터가 아니다. https://doi.org/10.4271/2024-01-2592 ; https://saemobilus.sae.org/papers/study-connection-e-machine-gearbox-a-hybrid-powertrain-2024-01-2592

### 1.2 경계 이벤트 및 물리 변화

다음은 본 보고서의 모델 경계 제안이다. NIST Van Wyk 등의 정의는 파지·이송과 분리한 정렬/삽입 완료시간이며, Li 등의 기어박스 부품 실험도 탐색·모따기 진입·삽입 단계를 분리한다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206 ; https://journals.sagepub.com/doi/full/10.1177/16878132241304254

| 이벤트 | 정의 및 측정값 | 시간 장부 |
|---|---|---|
| READY | 양쪽 부품 및 치구가 결합 준비 위치에 도달, 인터록 확인 | 준비·운반시간은 별도 |
| APPROACH | 삽입 접근 시작, 명령 위치·속도 기록 | 접근시간 |
| CONTACT/SEARCH | 접촉 검출, xy 탐색·자세/위상 보정 | 정렬시간 |
| CAPTURE | 모따기 또는 가이드 영역에 진입, 초기 구속 접촉 형성 | 정렬시간 |
| INSERT | 축방향 결합 깊이가 증가 | 삽입시간 |
| SEAT/VERIFY | 목표 깊이·간격·힘/토크·스플라인 결합 조건 확인 | 확인시간 |
| RETRACT/RETRY | 정체·한계 초과 시 후퇴·재정렬 | 재시도시간 |
| FAILED/REWORK | 제한 초과, 미안착, 결함/의심 부품 분기 | 실패까지의 설비 점유 및 별도 재작업 |

부품 상태 변화는 질량 감소가 아니라 상대 자세, 결합 깊이, 잔류 틈새 및 접합 관계가 바뀌는 것으로 정의한다. 상태값은 unjoined → partially_engaged → seated_verified 또는 failed/suspect. 볼트 체결 단계로 넘어가기 전에 안착 검사를 요구하도록 제안한다. 시간 정의는 아래와 같다.

$$
T_{\rm mate}=t_{\rm verified}-t_{\rm ready}
=T_{\rm approach}+T_{\rm align}+T_{\rm insert}+T_{\rm verify}
+\sum_{i=1}^{N_r}T_{{\rm retry},i}.
$$

각 시간은 s, $N_r$은 재시도 횟수(무차원 정수). 각 항은 상호 배타적인 상태 점유시간이며 중복 계산하지 않는다. 별도로 첫 접촉부터 안착까지의 $T_{\rm contact}$, 최초 탐색부터 안착까지의 $T_{\rm CT}$, 모든 시도의 종료시간을 남긴다. 실패 시 $t_{\rm verified}$가 없으므로 $T_{\rm mate}$를 0으로 대입하지 말고, 실패까지의 점유시간과 검열/실패 표식을 출력한다. NIST가 보고한 CT·PS의 개념을 실제 셀에 확장한 본 보고서의 정의다. 근거: https://doi.org/10.1109/TRO.2018.2791591

### 1.3 치구, 간극, 위치 및 각도 반복성

**측정 권고안** — 공차 도면과 실물 측정을 분리하고, 좌표계를 통일한다. 각 값에는 부품 일련번호, 로트, 설비, 온도, 치구 체결 상태, 센서 교정본, 측정 위치·일시를 연결한다. 표준의 근거는 ISO GPS/robot performance 및 NIST 계측 불확도 지침이다. https://www.iso.org/standard/66777.html ; https://www.iso.org/standard/87855.html ; https://www.iso.org/standard/40954.html ; https://www.iso.org/standard/22244.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

| 측정량 | 기호·단위 | 측정 방법 및 필요 기록 |
|---|---|---|
| 구멍·보어 내경 | $D_h$ mm | 교정된 CMM·보어 측정기; 진입부와 깊이별 단면, 원형도·원통도 분리 |
| 축·핀 외경 | $d_p$ mm | CMM/외경 측정기, 축방향 여러 단면과 각방향; 극한 치수 및 실측 분포 |
| 직경 간극·반경 간극 | $C_d=D_h-d_p$, $c_r=C_d/2$ mm | 대응 부품의 실측 차; 설계 극한과 개별 실측 분리 |
| 모따기 | $b$ mm, $\alpha$ rad | 유효 반경 확대량, 경사각, 시작·종료 높이 |
| 위치결정 요소 | $\mathbf r_j$ mm | 도면 데이텀에 대한 핀/홀 중심과 축, 두 핀 간 거리, 부품 기준면 |
| 치구 설치·재장착 오차 | $\delta\mathbf r_f$ mm, $\delta\boldsymbol\theta_f$ rad | 탈착·재클램프 후 독립 CMM/외부 위치계로 반복 측정; 하중 및 클램프 힘 기록 |
| 로봇 실제 자세 | $\mathbf p_i,\boldsymbol\theta_i$ mm/rad | 동일 명령, 동일 접근 방향, 실제 공구·중량·속도에서 외부 계측 |
| 로봇 자세 바이어스 | $\bar{\mathbf p}-\mathbf p_c$ mm | 교정 기준과 비교, 평균 오차를 반복성에 섞지 않음 |
| 상대 결합 자세 | $\mathbf e,\boldsymbol\theta$ mm/rad | 공구뿐 아니라 양쪽 부품 기준좌표 변환; 결합 인터페이스에서 계산 |
| 스플라인 | $Z_j,\phi_j,\beta_j$ 개/rad/rad | 치수·치형·각위상, 유효 각 허용창, 가이드/치끝 형상, 검사 게이지 |
| 위치·힘·토크 이력 | $z(t),\mathbf F(t),\mathbf M(t)$ mm/N/Nm | 시간 동기된 실제/명령 자세 및 힘센서, 기준좌표 변환, 중력/영점 제거 |
| 잔류 틈새 및 안착 | $g_{\rm seat}$ mm | 최소 한 개의 독립 깊이/면간격 측정과 다핀/스플라인 결합 확인 |
| 유틸리티 | $P(t)$ W, $p(t)$ Pa, $Q(t)$ m³/s | 전력계, 공압/유압 압력·유량계; 구동기 종류별 공급과 실제 축력의 별도 교정 |

ISO 286-1:2010은 치수 공차 및 끼워맞춤의 기본 정의를 제시하되 위치·자세 구속 없는 두 치수 형상을 다룬다. ISO 286-2:2010은 공차 등급의 극한 편차 표를 제공한다. 따라서 H7/g6과 같은 기호만으로 치구의 동축도, 평행도, 기준면 정렬이 보장된다고 가정하지 않는다. https://www.iso.org/standard/45975.html ; https://www.iso.org/standard/54915.html

ISO 1101:2017은 형상·자세·위치·흔들림의 기하공차, ISO 5459:2024는 데이텀 체계를 규정한다. ISO 10360-2:2009는 접촉 프로빙을 사용하는 직교좌표 CMM의 선형치수 성능 인수·재검증 시험에 해당한다. 개별 부품의 측정 불확도나 비접촉 계측기 성능을 자동 보장하는 규격으로 사용하지 않는다. https://www.iso.org/standard/66777.html ; https://www.iso.org/standard/87855.html ; https://www.iso.org/standard/40954.html

### 1.4 반복성 및 측정 불확도의 정의

ISO 9283:1998 §7.2에서 같은 명령 자세에 동일 방향으로 반복 도달한 위치의 반복성과 정확도를 구분한다. 표준 공식 페이지와 공개 미리보기 참고: https://www.iso.org/standard/22244.html ; https://www.iteh.asia/catalog/standards/cen/bd6e0b51-df41-44c2-806f-fbd0f53f30de/en-iso-9283-1998 ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf

$$
\bar{\mathbf p}=\frac1n\sum_i\mathbf p_i,\qquad
AP_l=\|\bar{\mathbf p}-\mathbf p_c\|,
$$
$$
l_i=\|\mathbf p_i-\bar{\mathbf p}\|,\quad
\bar l=\frac1n\sum_i l_i,\quad
s_l=\sqrt{\frac{\sum_i(l_i-\bar l)^2}{n-1}},\qquad
RP_l=\bar l+3s_l.
$$

$p_i$는 반복 실측 좌표(mm), $p_c$는 명령 좌표(mm), $n$은 반복 측정 수, $AP_l$은 위치 정확도의 크기(mm), $RP_l$은 위치 반복정밀도 지표(mm). 자세 각 성분의 반복성은 각각 $\pm3s_{\theta_j}$로 보고할 수 있다. $RP_l$를 각 축의 표준편차 $\sigma_x$로 간주하지 않는다. 자세의 작은 각 편차는 rad로 통일하고 큰 회전은 회전행렬/쿼터니언을 사용하도록 제안한다. 실제 로봇의 하중·속도·시험 경로·환경을 통제하여 비교해야 한다. 출처: 위 ISO 9283 공개 소개 및 §7.2 미리보기.

실제 공차 분포와 계측 오차는 별도 장부. NIST TN 1297 (Taylor, Kuyatt, 1994 edition), Appendix A, 식 A-3의 1차 불확도 전파를 사용한다.

$$
u_c^2(y)=\sum_i a_i^2u_i^2+2\sum_{i<j}a_i a_j\,{\rm Cov}(X_i,X_j),\quad
a_i=\partial f/\partial X_i,\quad U=k_{\rm cov}u_c.
$$

$u_i$는 입력 표준불확도, $u_c$는 출력 표준불확도, $U$는 확대불확도, $k_{\rm cov}$는 커버리지 계수(무차원). $u_c,U$의 단위는 측정량 $y$의 단위와 같다. $k_{\rm cov}$의 선택과 확률 해석을 명시한다. 예: 반경 간극의 $u_c^2(c_r)=(u^2(D_h)+u^2(d_p)-2{\rm Cov}(D_h,d_p))/4$ (mm²). 치수의 제조 변동과 측정 불확도를 단순 합산하거나 같은 오차를 두 번 샘플링하지 않는다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

실제 양산 파워트레인 치구의 공차 값, 장착 반복성 공분산, 로봇 TCP 바이어스, 부품/치구/로봇 측정 불확도의 공개 동시 보고: **not found**.

## 2. (b) 표준·지배식: 공차 누적과 컴플라이언스의 분리

### 2.1 표준 및 참고 문헌

| 근거 | 역할 | 적용 제한 / URL |
|---|---|---|
| ISO 286-1:2010, ISO 286-2:2010 | 치수공차·끼워맞춤·극한 편차 | https://www.iso.org/standard/45975.html ; https://www.iso.org/standard/54915.html |
| ISO 1101:2017 | 기하공차 | https://www.iso.org/standard/66777.html |
| ISO 5459:2024 | 데이텀/데이텀 체계 | https://www.iso.org/standard/87855.html |
| ISO 10360-2:2009 | 접촉식 직교 CMM의 성능시험 | https://www.iso.org/standard/40954.html |
| ISO 9283:1998 | 로봇 정확도·반복성·정적 컴플라이언스 등 성능시험 | https://www.iso.org/standard/22244.html |
| ISO 4156-1:2021 | 직선 원통 인벌류트 스플라인(측면 끼워맞춤) 치수·공차 | https://www.iso.org/standard/77819.html ; 다른 치형이면 해당 규격 적용 |
| D. E. Whitney (1982), ASME J. Dynamic Systems, Measurement, and Control 104(1), 65–77 | 강체 부품 준정적 결합·RCC·접촉 모드 | https://doi.org/10.1115/1.3149634 ; 공개 사본 https://ptacts.uspto.gov/ptacts/public-informations/petitions/1460618/download-documents?artifactId=NnJY0FjDRp2_R2aq9NuY_y-CuHlaMfhnqlMU04PeqhBTwtki5KMeBcc |
| Lan, Castellani, Pham, Wang (2023), Royal Society Open Science 10, 221021 | 2D 근사의 한계 | https://doi.org/10.1098/rsos.221021 ; https://research.birmingham.ac.uk/en/publications/on-the-correctness-of-using-two-dimensional-representations-in-th/ |
| NIST TN 1297, Appendix A | 계측 불확도 전파 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| ASME V&V 10-2019 (R2025) | 고체역학 모델 검증·확인·불확도 정량화의 일반 틀 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |

표준들은 공차·계측·검증 방법을 제공하지만 파워트레인 결합시간을 직접 계산하는 공통 표준식은 **not found**. 아래는 이들에 기반한 공정 어댑터용 제안이며, ISO가 지정한 결합시간 공식이라고 주장하지 않는다.

### 2.2 기하학적 여유와 최악/통계적 누적

치수공차의 극한에서 원형 축-보어의 직경 간극은 다음과 같이 정의한다.

$$
C_{d,\min}=D_{h,\min}-d_{p,\max},\quad
C_{d,\max}=D_{h,\max}-d_{p,\min},\quad c_r=C_d/2,\quad c=C_d/D_h.
$$

$c_r$는 mm, $c$는 무차원 간극비. $c_r\le0$이면 본 간극삽입 모델의 적용대상이 아님(간섭/압입 모델 분기). 실제 형상 오차가 있는 경우 크기 차만으로 보장되는 유효 간극을 정의할 수 없으므로 최대재료 경계나 CAD 실측 형상에서 유효 갭을 구해야 한다. 출처: ISO 286-1 및 ISO 1101 https://www.iso.org/standard/45975.html ; https://www.iso.org/standard/66777.html ; 간극비 정의 Van Wyk 외 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206

각 부품 및 장비의 작은 기하편차 벡터를 $\boldsymbol\xi$로 정의한다. 치구의 기하 편차, 부품 가공 편차, 공구 교정 편차, 로봇 평균 바이어스 및 반복 위치편차, 부품 파지 편차 등을 포함한다. 상대 결합 위치의 1차 감도식:

$$
\mathbf q_0=\mathbf q_{\rm nom}+J\boldsymbol\xi,\qquad
\Sigma_q=J\Sigma_\xi J^T.
$$

$\mathbf q_0=(e_x,e_y,e_z,\theta_x,\theta_y,\phi)^T$, 앞 세 항은 mm, 후 세 항은 rad. $J$는 CAD/좌표변환으로 구한 감도행렬이며 행별·열별 단위가 다르다. $\Sigma_\xi$는 공정 편차 공분산, $\Sigma_q$는 상대 자세 공분산. 큰 각, 복잡한 공차구역 또는 간극이 작을 때는 실제 강체 좌표변환 후 샘플링으로 대체한다.

스칼라 기능치 $s=s_0+\sum_i a_i\xi_i$에서 $|\xi_i|\le t_i$인 독립 직육면체 허용구역에 대해:

$$
|s-s_0|\le\sum_i |a_i|t_i,\qquad
\sigma_s^2=\sum_i a_i^2\sigma_i^2+2\sum_{i<j}a_i a_j{\rm Cov}(\xi_i,\xi_j).
$$

첫 식은 보수적 최악조건(공차 제한), 둘째는 분산 전파(통계적 제조 편차). 서로 독립이면 교차 공분산이 0이고 RSS가 된다. 규격 반폭 $t_i$를 자동으로 $3\sigma_i$라고 간주하지 않는다. 균일분포가 별도로 입증된 경우에만 $\sigma_i=t_i/\sqrt3$이며, 정규분포 가정은 측정 분포·로트·편향과 절단 여부를 기록한다. 공차 구역의 비원형 또는 상관 관계는 실제 구역 샘플링으로 처리한다. 위 수식은 1차 감도식과 분산 전개의 직접 유도이다. 참고: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.iso.org/standard/66777.html ; https://doi.org/10.6028/NIST.IR.8198r1

제안: 부품마다 한 번 뽑은 가공 편차, 치구/교정 바이어스, 시간 드리프트를 해당 부품·치구의 상태로 저장한다. 재시도 시 가공 편차를 다시 뽑지 않는다. 로봇 실행 노이즈만 조건부로 갱신한다. NISTIR 8198r1의 반복 실행에서 실패율이 시간에 따라 변한 결과는 드리프트 항을 분리하는 근거다. https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8198r1.pdf

### 2.3 기하학적 무접촉 통과 조건

단일 직선 원통, 작은 기울기에서 보어 입구의 횡오차 벡터를 $\mathbf e=(e_x,e_y)$ mm, 축 방향 거리 $s$ mm에서의 중심선 기울기를 $\mathbf a=(\theta_y,-\theta_x)$ rad로 근사한다(회전벡터 정의에 따라 부호가 바뀔 수 있음). 실제 삽입된 구간 길이를 $h$ mm라 하면:

$$
\mathbf e(s)\simeq\mathbf e+s\mathbf a,\qquad
g(s)=c_r(s)-\|\mathbf e(s)\|.
$$

균일한 $c_r$와 직선 중심선이라면 노름의 볼록성으로부터

$$
g_{\min}=c_r-\max(\|\mathbf e\|,\|\mathbf e+h\mathbf a\|).
$$

$g_{\min}>0$은 이 근사의 무접촉 통과 조건이다. $g_{\min}<0$은 **접촉 필요**이지 곧바로 조립 실패가 아니다. 접촉에 따라 자세와 위치가 수정될 수 있기 때문이다. 이 식은 Whitney의 기하 모델에서 착안한 본 보고서의 직접 유도이며, 원통의 실제 경사진 투영 단면 변화(고차 항), 모서리·치형, 다핀 구속, 편심을 모두 표현하지 않는다. 출처: https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1098/rsos.221021

모따기 유효 반경폭을 $b$ mm, 수평면과 모따기 면 사이의 각을 $\alpha$ rad, 입구에서 진행한 깊이를 $z$ mm로 두면 이상적인 선형 입구의 유효 여유를 다음과 같이 정의할 수 있다.

$$
c_{\rm cap}(z)=c_r+\max(0,b-z/\tan\alpha),\qquad 0<\alpha<\pi/2.
$$

가이드 영역의 포착 여부는 해당 단면의 상대 편심이 $c_{\rm cap}$ 이내인지 판단한다. 이 포착 반경은 순수 기하 기준일 뿐 실제 경사면 마찰을 극복한다는 보장이 아니다. CAD의 축 방향 기준과 실제 모따기 방향에 맞게 $b,\alpha$를 정의해야 한다. 참고: Whitney의 모따기 통과 모델 https://doi.org/10.1115/1.3149634 ; Li 등의 모따기 접촉 해석 https://journals.sagepub.com/doi/full/10.1177/16878132241304254

다핀 조립: 부품 기준점에서 핀 $j$까지의 레버암 $\mathbf r_j$ mm에 대해 작은 각에서 위치오차는 $\delta\mathbf p+\delta\boldsymbol\theta\times\mathbf r_j$이다. 각 핀의 국소 좌표로 투영한 뒤 각각의 $g_j$를 계산한다. 한 핀의 횡방향 보정이 다른 핀의 간극을 악화시킬 수 있어 동시 만족을 요구한다. 이 모델은 1차 강체 기구학의 응용이며 복수 스플라인이 존재하는 실제 변속기 특허는 별도의 회전 정렬 필요성을 보여준다. https://patents.google.com/patent/GB2296485A/en ; https://doi.org/10.1098/rsos.221021

### 2.4 준정적 접촉 및 탄성 지지

**확립된 물리 기반** — Whitney (1982)는 부품 자체가 큰 변형을 겪지 않는 조립에서, 기하 조건과 지지 컴플라이언스의 힘 평형을 해석하고 실험과 비교했다. 식 (74)–(82)는 모따기/단일/이중 접촉의 삽입력 모델이다. 공개 원문: https://doi.org/10.1115/1.3149634 ; https://ptacts.uspto.gov/ptacts/public-informations/petitions/1460618/download-documents?artifactId=NnJY0FjDRp2_R2aq9NuY_y-CuHlaMfhnqlMU04PeqhBTwtki5KMeBcc

본 어댑터에서는 좌표를 삽입 방향 z, 횡방향 x,y로 정하고, 일관된 SI 단위(m, N, Nm, rad)로 내부 계산하는 것을 권고한다. 표·입력에 mm를 사용하면 변환을 한 번 수행한다.

지지의 탄성 관계를 원격 컴플라이언스 중심(RCC)에서:

$$
\mathbf w_s=K(\mathbf q_{\rm cmd}-\mathbf q)+B(\dot{\mathbf q}_{\rm cmd}-\dot{\mathbf q}).
$$

$\mathbf w_s=(F_x,F_y,F_z,M_x,M_y,M_z)^T$ (N,Nm), $K$는 6×6 강성 행렬, $B$는 감쇠 행렬; 순수 병진 성분 N/m 및 N·s/m, 순수 회전 성분 Nm/rad 및 Nm·s/rad, 교차 성분은 각 출력 행과 입력 열의 단위 비. $\mathbf q$는 m/rad, $\mathbf q_{\rm cmd}$는 명령값이다. 접촉점과 지지점이 다르면 좌표 변환을 통해 모멘트와 결합항을 포함한다. 준정적 한계에서는 속도항·관성을 무시할 수 있을 때 $B$를 생략한다. $K$는 물리 RCC·치구·로봇·구동기의 총 유효 강성인지 가상 제어 강성인지 구별한다. 출처: Whitney 및 Van Wyk 외의 임피던스 제어 사례 https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1109/TRO.2018.2791591

같은 방향으로 직렬 연결된 독립 선형 지지 요소라면 컴플라이언스 합으로 축약할 수 있다.

$$
C_{\rm eff}=\sum_i C_i,\quad K_{\rm eff}=C_{\rm eff}^{-1}.
$$

$C_i=K_i^{-1}$, 동일 좌표 기준의 가역 강성인 경우에 한하며, 회전과 병진이 결합된 요소는 각 컴플라이언스를 동일 기준점으로 변환하고 더한다. 병렬 구속의 경우 강성 합이 되는 등 실제 지지 토폴로지를 따르며 무조건 직렬로 합산하지 않는다. 이 식은 선형 탄성의 직렬 하중-변위 관계 유도이며, RCC 적용 배경: https://doi.org/10.1115/1.3149634 ; https://www.imeko.org/publications/wc-2000/IMEKO-WC-2000-TC17-P445.pdf

접촉 후보 $i$의 갭 $g_i$ (m, 양수는 분리), 법선 힘 $N_i$ (N), 접선 힘 $\mathbf f_{t,i}$ (N), 위치벡터 $\mathbf r_i$ (m)를 사용한다.

$$
g_i\ge0,\quad N_i\ge0,\quad g_iN_i=0,\qquad
\|\mathbf f_{t,i}\|\le\mu_s N_i
$$
$$
\mathbf f_{t,i}=-\mu_kN_i\frac{\mathbf v_{t,i}}{\|\mathbf v_{t,i}\|}
\quad(\|\mathbf v_{t,i}\|>0).
$$

$\mu_s,\mu_k$는 정지/운동 마찰계수(무차원). $\mathbf v_{t,i}$는 접선 상대속도(m/s). 정지에서는 접선 힘이 마찰원뿔 안에서 평형을 맞출 수 있고, 미끄러질 때에는 운동 마찰 방향을 적용한다.

$$
\mathbf f_i=N_i\mathbf n_i+\mathbf f_{t,i},\qquad
\mathbf w_s+\mathbf w_g+\sum_i
\begin{bmatrix}\mathbf f_i\\\mathbf r_i\times\mathbf f_i\end{bmatrix}\simeq0.
$$

$\mathbf n_i$는 접촉 법선 단위벡터, $\mathbf w_g$는 중력과 기타 외력의 일반화 하중. 원통 단일/이중 접촉 후보를 열거하는 소형 접촉 평형 풀이로 구현할 수 있다. $g,N$ 상보성 조건은 비관입 강체 접촉의 모델 정의다. 순수 페널티 접근법을 쓰면 $N_i=k_{n,i}[-g_i]_+$로 법선을 근사할 수 있으나, 이때 $k_{n,i}$는 N/m의 접촉 강성으로 지지 강성과 다르다. 접촉 페널티의 작은 허용 관입량이 검증되어야 한다. 근거: Whitney의 힘 평형·마찰, Lan 등의 3D 마찰원뿔 분석 https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1098/rsos.221021

센서 좌표 S의 힘/모멘트를 실제 결합점 P로 이동할 경우 같은 방향의 좌표축에서 $\mathbf M_P=\mathbf M_S-\mathbf r_{SP}\times\mathbf F$이다. 여기서 $\mathbf r_{SP}$는 S에서 P로 향하는 m 단위 벡터. 서로 다른 좌표축이면 추가 회전변환을 적용하고 질량중심 및 중력 방향을 보정한다. Tang 등의 식 (1)은 센서점과 TCP의 모멘트 변환을 실제 학습 데이터에 적용했다. https://wjchen84.github.io/publications/C2016_AIM.pdf

**저비용 1차 대리식**: 단일 지배 접촉과 충분한 포착 여유가 검증된 상황에서는 횡방향 과잉 편심 $\delta=[e_{\rm eff}-c_r]_+$ (m)으로부터 $N\approx k_\perp\delta$ (N), 원통 벽의 축방향 마찰 저항 $F_{\rm slide}\approx\mu_k N$ (N)으로 축약할 수 있다. 모따기에서는 실제 접촉 법선의 축성분도 더한다. $\delta$는 접촉 전에 요구되는 지지 변위로 정의하고, $k_\perp$는 측정된 지지 유효 강성이다. 접촉 고유 강성을 별도로 사용하는 경우 같은 변형을 중복 계산하지 않는다. 이 단일 항으로 2점 쐐기, 중력, 스플라인 치끝 충돌 및 다핀 구속을 예측하지 않는다. 근거: https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1098/rsos.221021

Whitney식의 직관을 보존하려면 2D 이중 접촉 시 깊이 $h$, 축 기울기 $\theta$, 직경 간극 $C_d$에 대해 $h|\theta|\simeq C_d$인 소각 기하 관계와, 한 가지 평면 좌표 정의에서 두 점의 축방향 마찰합 $F_z=\mu(N_1+N_2)$를 사용할 수 있다. 접촉점의 모멘트 팔과 힘 평형을 함께 풀어야 한다. Zhang, Lu, Pham, Wang, Qu (2019), Royal Society Open Science 6:190476은 인출 문제에서 관련 식 (3.3)–(3.5)를 명시한다. 삽입의 힘 부호는 역방향으로 다시 설정하며 인출 데이터를 삽입력과 동일시하지 않는다. https://doi.org/10.1098/rsos.190476 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6731726/

### 2.5 2차원 jam/wedge 판정과 한계

Whitney는 특정 평면 모델에서 간극비 $c$와 마찰계수 $\mu$가 결합하는 쐐기 위험의 경계(대표적인 소각 조건 $|\theta|\gtrsim c/\mu$)를 논한다. 이것은 기하·접촉 상태·마찰 조건에 종속하는 경계이며 모든 자세의 충분조건이 아니다. jamming은 인가 하중·마찰 때문에 움직이지 않는 상태, wedging은 상반된 접촉력과 구속으로 자체 고착되는 상태로 구별해 기록한다. 출처: Whitney (1982), §§5,7 https://doi.org/10.1115/1.3149634 ; https://ptacts.uspto.gov/ptacts/public-informations/petitions/1460618/download-documents?artifactId=NnJY0FjDRp2_R2aq9NuY_y-CuHlaMfhnqlMU04PeqhBTwtki5KMeBcc

**조건부/논쟁의 해소**: Lan 외 (2023)는 3D 원통 삽입/인출을 2D 절단면으로 표현했을 때 접촉점의 기하학적 대응과 힘·모멘트의 운동학적 대응이 별개임을 보였다. 3D 마찰원뿔을 평면으로 축소하면 jam의 거짓양성·거짓음성이 가능하다. 따라서 2D 공식은 위험 표식 및 좁은 실험 검증영역에서의 축약에만 쓰며, 오프플레인 하중·복수 핀은 3D 접촉으로 승격한다. https://doi.org/10.1098/rsos.221021 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10465190/

### 2.6 정렬 탐색과 삽입 제어

**공개 실험의 실제 제어식** — Tang, Lin, Zhao, Fan, Chen, Tomizuka (2016), IEEE AIM, 488–494쪽, 493쪽의 축방향 이송 명령:

$$
v_z=\max(0,\ 0.01(1-F_z/20))\quad {\rm m/s}.
$$

저항력 $F_z$는 N, 무저항 속도 0.01 m/s (10 mm/s), 20 N 이상 이송 정지. 이 값은 해당 연구의 제어 레시피이지 범용 안전한계 또는 파워트레인 설정이 아니다. 나머지 횡/각속도는 학습된 어드미턴스로 보정하였다. https://doi.org/10.1109/AIM.2016.7576815 ; https://wjchen84.github.io/publications/C2016_AIM.pdf

본 보고서 제안: 설정별 이송 특성을 아래처럼 분리한다.

$$
v_z[k]=v_0[k]\,\left[1-\frac{F_{\rm res}[k]}{F_{\rm stop}[k]}\right]_0^1
$$
$$
z[k+1]=\min(z_{\rm goal},z[k]+v_z[k]\Delta t).
$$

$[x]_0^1=\min(1,\max(0,x))$, $v_0$는 자유 이송속도(m/s), $F_{\rm res}\ge0$은 삽입 방향 저항력(N), $F_{\rm stop}>0$은 설비에 맞춰 별도 확인한 이송정지 설정(N), $\Delta t$는 s. 제어기의 속도 제한 형태가 다르면 실제 명령-응답을 사용한다. $F_{\rm stop}$보다 작은 값이라도 안전 한계를 넘으면 중단한다. 하중 제한은 설비/제품 기준으로 별도 선언한다. 선형 감속은 Tang 사례에 직접 근거한 모델 선택이다. https://wjchen84.github.io/publications/C2016_AIM.pdf

능동 보정의 경우 단순 어드미턴스 $\dot{\mathbf q}_{\rm corr}=A(\mathbf w_{\rm meas}-\mathbf w_{\rm ref})$를 접촉 모드에 따라 선택한다. $A$는 힘/모멘트 오차를 병진/각속도(m/s, rad/s)로 변환하며 행별 부호를 실제 센서 좌표 및 안정 조건과 일치시킨다. 피드백 입력 $\mathbf w_{\rm meas}$는 시뮬레이션에서는 예측 접촉력, 실험 재생에서는 별도로 표시한 계측값이다. 예측하려는 힘을 관측값으로 주입해 정확도를 주장하지 않는다. 참고: Li 외 (2025), 힘/위치 혼합제어 https://doi.org/10.1177/16878132241304254 ; Tang 외 (2016) https://doi.org/10.1109/AIM.2016.7576815

정렬 탐색의 예로 Archimedean spiral:

$$
r(\psi)=a\psi,\quad x_s=r\cos\psi,\quad y_s=r\sin\psi,\quad p_{\rm turn}=2\pi a,
$$
$$
S(\psi)=a\int_0^\psi\sqrt{1+u^2}\,du
=\frac{a}{2}[\psi\sqrt{1+\psi^2}+\operatorname{asinh}(\psi)].
$$

$r,a,p_{\rm turn},S$는 m, $\psi$는 rad, $p_{\rm turn}$은 한 바퀴의 반경 증가량. 일정 경로속도 $v_s$ m/s이면 $T_s=S(\psi_*)/v_s$ s이며, $\psi_*$는 실제 포착 조건이 처음 성립한 탐색 각이다. 스파이럴은 횡오차를 미리 정확히 알지 못할 때의 경로이지 기하 오차를 초기시간으로 치환하는 보편식이 아니다. 이상적 무경사·연속 탐색에서 포착반경 $r_{\rm cap}$가 보장된 경우 $p_{\rm turn}\le2r_{\rm cap}$는 보수적 경로 간격 설계 출발점이며, 시작/끝·이산 waypoint·접촉·각도는 별도 확인한다. 경로 길이 적분은 본 보고서의 수학적 유도. NIST Van Wyk 외 (2018), §III-B 및 Fig.7은 스파이럴·랜덤·준랜덤 방식의 실험적 비교를 제공한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206

초기 xy 오차가 독립 등분산 영평균 정규분포라는 가정을 별도로 검증한 경우, $r=\sqrt{e_x^2+e_y^2}$에 대해

$$
P(r\le R)=1-\exp[-R^2/(2\sigma^2)].
$$

$R,\sigma$는 같은 길이 단위. 이 식은 2차원 정규밀도의 극좌표 적분이다. 예를 들어 $R=4\sigma$이면 계산상 99.966%가 원 안에 들어간다. NIST 해당 실험도 탐색 반경 $4\sigma$를 설정한다. 이는 탐색 원 안에 존재할 확률이지 조립 성공률이 아니다(힘 제한·기울기·위상·제어 실패 제외). https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206

### 2.7 스플라인 위상 및 다중 결합

파워트레인에서는 단순 원형 축과 달리 회전 위상이 의미 있는 경우가 있다. Ford 특허의 복수 스플라인 왕복 회전 및 축방향 위치 감지는 직접 근거이며 ISO 4156-1은 해당 인벌류트 스플라인의 치수·끼워맞춤 정의를 제공한다. https://patents.google.com/patent/GB2296485A/en ; https://www.iso.org/standard/77819.html

본 보고서 제안: 결합 대상 $j$의 균일 치수 스플라인 치수(이 개수) $Z_j$, 상대 위상 $\phi_j$ rad, 기준 위상 $\phi_{0j}$ rad에 대해

$$
\Delta\phi_j={\rm wrap}_{[-\pi/Z_j,\pi/Z_j)}(\phi_j-\phi_{0j}),\qquad
|\Delta\phi_j|\le\beta_j(z,\mathbf q).
$$

$\beta_j$는 치형, 백래시, 모따기, 깊이 및 오정렬에 따른 유효 각 허용 반폭(rad). 균일 치 반복 및 키 없는 경우에만 주기 $2\pi/Z_j$를 사용한다. 마스터 스플라인, 키, 비대칭 치형은 CAD 또는 게이지로 실제 허용 위상 집합을 정의한다. 여러 독립 스플라인은 모든 활성 결합 조건을 확인한다. 구동 명령 $\omega_j$ rad/s이면 $\phi_j[k+1]=\phi_j[k]+\omega_j[k]\Delta t$로 갱신하고 회전 제한·토크 정지·왕복 반전을 별도 구현한다. $\beta_j$를 보편적인 치수 간극으로 추정하지 않는다. 스플라인 결합각 허용창·마찰·탐색속도·회전 주기의 양산 실측 범위 **not found**.

### 2.8 유틸리티 및 물리적 결과 연결

전력 또는 압력만으로 맞물림 시간을 정하지 않는다. 본 보고서의 에너지 장부와 이상 구동 관계:

$$
P_{\rm mech}=\mathbf F\cdot\mathbf v+\mathbf M\cdot\boldsymbol\omega,\quad
E_{\rm in}=\sum_k P_{\rm meter}[k]\Delta t,\quad
F_{\rm cyl,ideal}=p_A A_A-p_B A_B.
$$

$P_{\rm mech},P_{\rm meter}$ W, $E_{\rm in}$ J, 힘 N, 속도 m/s, 모멘트 Nm, 각속도 rad/s, 압력 Pa, 피스톤 양쪽 유효 면적 m². 실제 힘은 구동기 마찰·관성·중력·제어 제한을 포함하여 계측한다. 공압/유압 공급이 실제로 존재할 경우만 이 식을 쓰며 전동 로봇에서는 전력계 및 로봇 명령/힘 센서를 사용한다. 공압 공급 에너지와 전기 소비는 이중 계상하지 않는다. 위 식은 일/시간 및 압력/면적의 차원적 정의에 따른 모델 제안; 조립 시스템의 힘·위치 측정 근거는 https://journals.sagepub.com/doi/full/10.1177/16878132241304254 ; https://doi.org/10.1109/AIM.2016.7576815 이다. 실제 파워트레인 조립 셀의 압력-유량-힘-시간 동기 원시 기록 및 효율 지도는 **not found**.

## 3. (c) 계수·실험조건·작동 한계

### 3.1 문헌에서 확인한 정량 계수

단위 환산: 1 N/mm = 1000 N/m, 1000 Nmm/rad = 1 Nm/rad. 아래 값은 서로 다른 시험계의 관찰 또는 설정이며 결합하여 하나의 보편 범위를 만들지 않는다. 불확도·측정 방법이 공개되지 않은 값은 별도로 구분한다.

| 연구 / 근거 유형 | 계수 또는 기하 | 조건 / 측정·의미 | 원문 |
|---|---|---|---|
| Whitney (1982), 물리 RCC 및 접촉 실험 | $K_x=7$ N/mm, $K_\theta=53$ Nm/rad, $\mu\simeq0.1$ | Draper Lab Model 4B RCC; 경화·연삭 강재 홀/핀 직경 12.705/12.672 mm, $c=0.0026$, 초기 횡오차 약 0.85 또는 1.4 mm, 초기 각도 0, 지지 거리 1 또는 45 mm. 마찰은 한 점 접촉 자료로 경험적 추정. 강성 교정 세부·불확도 not found | https://doi.org/10.1115/1.3149634 ; 공개 원문 p.75 https://ptacts.uspto.gov/ptacts/public-informations/petitions/1460618/download-documents?artifactId=NnJY0FjDRp2_R2aq9NuY_y-CuHlaMfhnqlMU04PeqhBTwtki5KMeBcc |
| F. Alpek, T. Szalay, N. Krys (2000), XVI IMEKO World Congress, 독립 RCC 시험 | 제조사 표 2: 111A/B/C 횡강성 12/11/23 N/mm, 굽힘 350/380/660 Nm/rad, 비틀림 5.7/7.8/13.6 Nm/rad | Table 2 정격값; 보상 ±2.2 mm, 굽힘 1.1°, 비틀림 5°; Table 3 시험 하중 9/9/18 N. 수평하중으로 하중-변위 측정 | https://www.imeko.org/publications/wc-2000/IMEKO-WC-2000-TC17-P445.pdf |
| Alpek 외 (2000), Fig.7 직접 실측 곡선 | 111A 가압 약 12–12.5 N/mm, 감압 약 5.5–11.8 N/mm | 그림의 대략 판독값(원시 수치 표 아님); 약 1–8.5 N 범위에서 가압, 감압 저하 및 히스테리시스 관찰. 변형 게이지 분해능 1 µm, 범위 10 mm, 단축 로드셀 범위 100 N; 교정 불확도 not found | https://www.imeko.org/publications/wc-2000/IMEKO-WC-2000-TC17-P445.pdf |
| Van Wyk, Culleton, Falco, Kelly (2018), IEEE Transactions on Robotics 34(2), 542–549, 제어 설정 | 손 시스템 병진 $k_p=0.4$ N/mm, $k_d=0.02$ N·s/mm; 로봇 팔 시스템 xy 2 N/mm, z 1 N/mm, 각 강성 200 Nm/rad | 손은 수동 튜닝한 임피던스 이득, 팔은 명령 강성; ABS 시험체, 직경 14.8/15.1 mm, 평면 위치오차 σ=1 또는 2 mm. 물리 강성 독립 시험값이 아님 | https://doi.org/10.1109/TRO.2018.2791591 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206 |
| Tang 외 (2016), IEEE AIM, 제어 레시피 | $v_0=10$ mm/s, 이송정지 20 N, 깊이 20 mm | Al 6061-T6, 외경 25.370 mm/홀 25.400 mm, 모따기 1 mm, H7h7; 힘 제한 설정값 | https://wjchen84.github.io/publications/C2016_AIM.pdf |
| Zhang, Lu, Pham, Wang, Qu (2019), Royal Society Open Science 6:190476, 인출 실험/모델 입력 | $\mu=0.1$ (모델 표), $K_z=5$ N/mm, $v=10$ mm/s | 45강 경화·연삭, 반경 12.44/12.53 mm, 길이 50 mm, 질량 0.4 kg, 초기각 0.0036 rad. 시뮬레이션 비교의 한 예 $K_x=4$ N/mm, $K_\theta=2000$ Nmm/rad. 인출이므로 삽입 계수로 자동 이식하지 않음 | https://doi.org/10.1098/rsos.190476 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6731726/ |
| Alec Lin (2001), University of Victoria MASc thesis, 마찰 식별 연구 | 이전 Van Vliet/Sharf 강-강 단일접촉 삽입 실험을 인용하여 $\mu_k=0.22\pm10\%$ | §5.5.1 p.86; 축/횡력 비로 추정했다고 보고. 원 실험 논문 및 상세 윤활/속도/교정 확인 not found; 직접 확인한 논문 Whitney의 0.1과 다른 조건의 보조 자료로만 보관 | https://dspace.library.uvic.ca/server/api/core/bitstreams/3a9b47e8-d8d5-4b72-818a-c46505033ab6/content |

범위 해석: 예컨대 Alpek의 명목 횡강성 11–23 N/mm는 세 제품에 한정된 범위이고, Whitney의 7 N/mm 및 NIST의 0.4–2 N/mm와 합쳐 보편 파워트레인 강성 범위라고 하면 오류다. 같은 하드웨어에서도 Alpek의 하중-제하 곡선 차이 때문에 일정 강성 근사에 한계가 있다. 참고: https://www.imeko.org/publications/wc-2000/IMEKO-WC-2000-TC17-P445.pdf ; https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1109/TRO.2018.2791591

### 3.2 계수를 독립 측정하는 절차 (권고)

| 계수 | 측정 방안 | 저장할 조건 / 불확도 |
|---|---|---|
| $K$, RCC 중심 | 실제 작업중량·자세에서 직교 방향으로 단계 하중과 토크를 가해 변위를 외부 측정; $K=\partial w/\partial q$ 국소 기울기, 양방향 반복 | 하중/제하 분리, 레버암·좌표 변환, 하중 범위, 온도, 자세, 회귀 공분산 |
| $B$ 또는 응답시간 | 접촉 없는 계단 명령·임펄스 응답, 하중-변위 동기 기록 | 제어 모드, 샘플주기, 필터, 모드별 응답과 포화 |
| $\mu_k,\mu_s$ | 같은 재질/표면/윤활 조건의 독립 미끄럼 시험 또는 단일접촉에서 법선·접선 힘 동시 측정 | $F_t/N$, 정지 최대 힘 및 정상 미끄럼을 구별; 하중·속도·온도 |
| $c_r,b,\alpha$ | 실제 가공 부품의 CMM 및 표면/치형 측정 | 실측 극한·분포·불확도; 축 방향 단면 |
| $A,v_0,F_{\rm stop}$ | 제어 프로그램 및 안전한 독립 응답시험 | 명령값과 실제값 구분; 상한/포화/샘플 지연 |
| $\beta_j(z,\mathbf q)$ | 치형 형상/측정 게이지 및 독립적인 위상-깊이 통과 시험 | 각도, 윤활, 체결 방향, 각 스플라인 초기위상 |
| 힘 센서 오프셋·축간 간섭 | 무하중/중력 보상 및 추적성 있는 표준 하중 | 분해능, 정확도, 반복성, 드리프트, 교정 일시, 측정 축·범위 |

Alpek의 RCC 로드셀-변위 게이지 시험, Whitney의 단일접촉 마찰 추정, Tang의 힘/속도 학습, ISO 9283 정적 컴플라이언스 시험, NIST TN 1297에 기반한 독립 계측 제안. 출처: https://www.imeko.org/publications/wc-2000/IMEKO-WC-2000-TC17-P445.pdf ; https://doi.org/10.1115/1.3149634 ; https://wjchen84.github.io/publications/C2016_AIM.pdf ; https://www.iso.org/standard/22244.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

### 3.3 적용영역과 승격 기준

| 조건 | 축약 모델 적용 판정 | 근거 |
|---|---|---|
| 양의 간극, 작은 기울기, 강체 및 저속, 단일 지배 접촉 | 기하·준정적 지지 모델 후보 | https://doi.org/10.1115/1.3149634 |
| 비평면 힘·토크, 2점 접촉, 복수 핀 | 2D 판정 단독 금지; 3D 평형/정밀 접촉 필요 | https://doi.org/10.1098/rsos.221021 |
| 간섭 끼워맞춤·플라스틱 변형·긁힘·가공흔 발생 | 간극 삽입 모델 중단; 변형·마모·별도 압입 모델 | https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1109/TRO.2018.2791591 |
| RCC 하중-변위 히스테리시스 및 비선형성 | 단일 K 대신 가압/제하 분기 또는 표 기반 | https://www.imeko.org/publications/wc-2000/IMEKO-WC-2000-TC17-P445.pdf |
| 복수 스플라인의 각위상 구속·치끝 충돌 | 개별 위상/치형과 회전 탐색 상태 추가 | https://patents.google.com/patent/GB2296485A/en |
| 속도·가속도·충격·고주파 진동이 지배 | 준정적 근사 불가; 동적 모델로 분기 | https://doi.org/10.1115/1.3149634 ; https://journals.sagepub.com/doi/full/10.1177/16878132241304254 |
| 센서 포화·클램프 이동·미측정 마찰, 새 제품/레시피 | 신뢰도 낮음 또는 out_of_domain; 자동 외삽 금지 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |

준정적 여부의 자체 점검 지표를 제안한다. $m_{\rm eff}a_{\max}/F_{\rm ref}$와 $I_{\rm eff}\dot\omega_{\max}/M_{\rm ref}$가 충분히 작고, 시간 해상도에서 힘 및 변위의 수렴이 확인되어야 한다. 질량 kg, 가속도 m/s², 관성 kg·m², 각가속도 rad/s², 참조 힘 N 및 참조 모멘트 Nm이며 지표는 무차원. 충분히 작은 수치의 임계값은 제품의 허용력·검증오차 예산으로 사전에 정한다. 보편적인 속도 상한, 최대 허용 편심, 최대 각도, 마찰 및 정적 강성의 안전한 파워트레인 공통 범위 **not found**. 제안 모델의 가정은 Whitney의 준정적 조건에 기반한다. https://doi.org/10.1115/1.3149634

## 4. (d) 공개 실측 삽입력·성공률 및 원자료 위치

### 4.1 Whitney (1982): 물리 힘-깊이 곡선

D. E. Whitney, Quasi-Static Assembly of Compliantly Supported Rigid Parts, ASME Journal of Dynamic Systems, Measurement, and Control, 104(1), 65–77. DOI https://doi.org/10.1115/1.3149634 . USPTO 공개 저자 원문 사본: https://ptacts.uspto.gov/ptacts/public-informations/petitions/1460618/download-documents?artifactId=NnJY0FjDRp2_R2aq9NuY_y-CuHlaMfhnqlMU04PeqhBTwtki5KMeBcc

- Fig.19 실험장치, Fig.20 삽입력 $F_z$ (N) 대 삽입깊이 (mm), Fig.21 횡력, Fig.22 모멘트, Fig.23 다른 초기 편심의 삽입력, Fig.24 다른 지지점의 삽입/횡력, Fig.25 각도 대 깊이. 장치·계수·조건은 75쪽의 실험 설명에 있다.
- Fig.20과 Fig.23의 조건 차이, Fig.24에서 지지점 변화에 따른 접촉 상태를 이용해 형상/강성 영향의 검증이 가능하다. 원문의 그래프를 디지타이징할 수 있지만 이번 조사에서는 개별 수치 점을 복원하지 않았다.
- 공개 원시 CSV, 실험 삽입 속도 이력, 힘 센서 교정 및 불확도, 독립 반복 합격 수/분모: **not found**.
- 마찰계수 0.1은 한 점 접촉 자료로 식별되었으므로 같은 시험 곡선에 맞춰 재추정하면 검증의 독립성을 잃는다.

### 4.2 Tang 외 (2016): 힘과 성공률을 함께 제공하는 대표 자료

Te Tang, Hsien-Chung Lin, Yu Zhao, Yongxiang Fan, Wenjie Chen, Masayoshi Tomizuka, Teach Industrial Robots Peg-Hole-Insertion by Human Demonstration, 2016 IEEE International Conference on Advanced Intelligent Mechatronics (AIM), 488–494. DOI https://doi.org/10.1109/AIM.2016.7576815 ; 공개 원문 https://wjchen84.github.io/publications/C2016_AIM.pdf

시험체: 알루미늄 6061-T6, 핀 25.370 mm, 홀 25.400 mm, H7h7, 모따기 1 mm, 깊이 20 mm. 보고 직경으로부터 직경 간극 0.030 mm, 반경 간극 0.015 mm(산술 유도). FANUC LR Mate 200iD/7L. 각 그룹 25회. 원문 493쪽 Table I, 494쪽 Fig.12–13.

| 그룹 | 초기 위치 오차 | 초기 각도 오차 | 성공/시도 | 성공률 | 평균 cycle time (s) | 평균 contact force (N) | 평균 contact torque (Nm) |
|---|---|---|---|---|---|---|---|
| a | ±1 mm | ±1° | 25/25 | 100% | 2.2 | 1.87 | 0.023 |
| b | ±2 mm | ±1° | 25/25 | 100% | 2.3 | 2.03 | 0.025 |
| c | ±1 mm | ±3° | 24/25 | 96% | 2.8 | 1.91 | 0.032 |
| d | ±2 mm | ±3° | 24/25 | 96% | 2.8 | 2.21 | 0.030 |

출처: https://wjchen84.github.io/publications/C2016_AIM.pdf Table I. 성공/시도 수는 원문의 25회와 백분율로 계산했다. 표의 힘은 평균 contact force이며 축 방향만의 평균이라고 해석하지 않는다. 평균의 시간·시도별 집계 방식 및 실패 시도 포함 여부의 충분한 명세 **not found**. 동일 논문의 Fig.12–13 및 본문에 대표 시험에서 접촉 0.25 s, 최대 힘 5.71 N, 최대 토크 0.085 Nm, 잔류 힘 오차 0.41 N 미만, 잔류 토크 오차 0.006 Nm 미만, 총 삽입시간 2.43 s가 보고된다. 잔류 제어 오차는 센서 계측 불확도와 다르다. 원시 샘플 CSV와 그 시험의 정확한 초기 오차 벡터, 명령 시계열, 실험별 기기 교정 불확도 **not found**.

인간 시범 데이터 계측은 ATI Mini45 F/T 센서 및 PhaseSpace 모션 캡처를 사용하며, 논문의 보고 샘플링은 힘 1 kHz 및 운동 960 Hz이다(인간 시범에 해당, 로봇 시험 전체의 샘플주기로 이식 금지). 제조사 Mini45의 SI 교정별 힘 분해능은 0.0625/0.125/0.25 N, 신형 공식 페이지의 일반 정확도는 full-scale 0.75–1.25%로 표시되지만, 해당 2016년 시험의 교정 범위·정확도·센서 동일성 세부는 **not found**. 이 제조사 수치를 실험의 실측 불확도로 대입하지 않는다. 출처: https://wjchen84.github.io/publications/C2016_AIM.pdf ; https://www.ati-ia.com/products/ft/ft_models.aspx?id=Mini45 ; https://ati.novanta.com/product/mini45-force-torque-sensor/

해석: 각도오차와 위치오차의 조건을 분리한 시험에서 그 제어 방식의 시간이 증가하고 일부 실패가 발생했다. 타 파워트레인에 대한 보편 확률은 아니다. 특히 25/25는 관측 성공률이지 진정한 성공확률 1을 증명하지 않는다. 근거: 같은 Table I 및 NIST의 성공확률 추정 방법 https://doi.org/10.1109/TRO.2018.2791591

### 4.3 Van Wyk 외 (2018): 오차-탐색 방식-시간의 공개 비교

Karl Van Wyk, Mark Culleton, Joseph Falco, Kevin Kelly (2018), Comparative Peg-in-Hole Testing of a Force-Based Manipulation Controlled Robotic Hand, IEEE Transactions on Robotics 34(2), 542–549. https://doi.org/10.1109/TRO.2018.2791591 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206

Fig.1: 핀 직경 14.8 mm, 홀 15.1 mm, 핀 길이 50 mm, 홀 길이 25 mm, ABS 출력 시험체; 간극비 약 0.02. 동일 xy 오차를 두 시스템에 적용하고 표준편차 1 또는 2 mm의 영평균 오차 조건을 비교했다. 조건별 60회. CT는 정렬과 삽입의 시간, 파지 및 부품 이송은 제외. §IV Tables I–III 및 §IV-A.5에 발표된 수치:

| 방식 | $\sigma$ (mm) | 평균 CT (s) | CT 분산 (s²) | 관측 성공/60 | 논문의 PS (%) |
|---|---:|---:|---:|---:|---:|
| System 1 손 컴플라이언스 | 1 | 11.70 | 40.57 | 56/60 | 85.4 |
| System 1 | 2 | 18.31 | 107.30 | 57/60 | 87.6 |
| System 2 스파이럴 | 1 | 7.19 | 12.79 | 60/60 | 95.2 |
| System 2 스파이럴 | 2 | 37.13 | 399.60 | 60/60 | 95.2 |
| System 2 랜덤 | 1 | 8.01 | 59.92 | 60/60 | 95.2 |
| System 2 랜덤 | 2 | 15.62 | 417.72 | 60/60 | 95.2 |
| System 2 준랜덤 | 1 | 3.11 | 8.84 | 60/60 | 95.2 |
| System 2 준랜덤 | 2 | 8.20 | 50.25 | 60/60 | 95.2 |

출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206 . PS는 논문의 신뢰수준을 반영한 지표이고 단순 관측 성공률과 동일하지 않다. §IV-A.5에 손 시스템 4/3회 실패, 팔 시스템 실패 없음이 설명된다. 해당 자료에서 정렬 오차와 탐색 정책에 따라 CT의 평균뿐 아니라 산포도 달라진다. §V에서는 손 시스템의 접촉력이 삽입 중 0.5 N 미만이었다고 보고하며 팔 시스템의 ABS 표면 흠집을 관찰했다(Fig.9). 이 값은 저자의 해당 장치 관찰이며 다른 장치의 허용 삽입력으로 사용하지 않는다. 힘 센서의 교정 불확도 및 전체 원시 F/T 궤적은 **not found**.

공개 원자료 위치: NIST Performance data of a robotic system with a robotic hand and a robotic gripper completing a peg-in-hole assembly task, DOI https://doi.org/10.18434/M3GQ1K ; CSV ZIP https://www.nist.gov/file/374826 ; 데이터 카탈로그 https://catalog.data.gov/dataset/performance-data-of-a-robotic-system-with-a-robotic-hand-and-a-robotic-gripper-completing- . 논문에 오차와 성능자료 다운로드가 명시되어 있다. 개별 CSV 스키마 및 완전한 힘·제어 명령 시계열 존재 여부는 이번 조사에서 확인하지 못했으므로 **not found**로 표기. 논문의 모든 성공/시간 통계가 독립 재집계되었다고 주장하지 않는다.

### 4.4 Cheok 외 (2018): 위치 오차와 Pass/Fail의 공개 짝 데이터

Geraldine S. Cheok, Marek Franaszek, Karl Van Wyk, Jeremy A. Marvel, Improving Automated Insertion Applications by Restoring Rigid-Body Condition in Point-Based Registration, NISTIR 8198r1, March 2018. https://doi.org/10.6028/NIST.IR.8198r1 ; 원문 PDF https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8198r1.pdf ; 데이터 DOI https://doi.org/10.18434/T4/1500929 ; https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data

- A2 공구강 핀 12.675 mm, 알루미늄 어댑터; 명령 좌표에 따라 고정 자세 제어를 시행한다. Experiments 1–3의 대상 80개, 기준점 277개. Experiment 3은 평평한 핀, 홀 직경 12.700–12.725 mm이며 핀 직경은 Experiment 2 시작 때 12.675 mm에서 Experiment 3 이후 12.662 mm로 보고됨. 마모 등으로 치수/실험 조건이 변할 수 있으므로 초기 치수와 종료 치수를 섞어 단일 초기 간극으로 계산하지 않는다. (§2.1 및 §3.1)
- 합격은 완전 삽입과 17 N 미만의 공구 끝 힘 조건을 사용하며, 완전 삽입 뒤 인출 중 jam도 불합격으로 처리한다. 17 N은 해당 시험의 경험적 기준이지 실측 평균 또는 양산 허용력 값이 아니다. (§2.2)
- Table 1, Figs.3–6은 시도별 실패율을 집계한다. Experiment 3, 12개 run 평균: baseline 6.4%, 기존 registration 51.0%, RRBC 보정 13.2% 실패(성공률 각각 93.6%, 49.0%, 86.8%로 산술 변환). 표의 실패율은 80개 대상 시도/각 run에 대한 것이고, Table 2의 다수 run에서 실패한 위치 비율과 구별해야 한다.
- §2.3의 노이즈 시험은 52개 위치에 대해 각 16회 반복 재장착 및 자세 기록을 실시한다. §3.6에 노이즈 특성. 본 조사에서 17 N 판정에 사용한 F/T 센서의 추적성 있는 확대불확도 및 고해상도 force-time trace **not found**.

원자료 페이지의 입력 파일은 Exp-1_Runs1-7.xlsx, Exp-2_Runs1-7.xlsx, Exp-3_Runs1-12.xlsx; 명령 자세 시트(Raw/Uncor/Cor/Local, Original/Fixed angles), 결과 Fail_Locations.xlsx의 0=Pass, 1=Fail. 좌표 mm, 각도 °. 파일 위치 https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data . 이 자료는 위치 변환 오차 및 성공 여부 검증에 적합하지만 삽입 시간과 힘 시계열 동시 검증용은 아니다.

### 4.5 Li 외 (2025): 기어박스 부품의 단계적 조립

Xiangpan Li, Bingjing Guo, Jianhai Han, Xiang Zhang (2025), Research on hybrid force/position control method for robot peg-in-hole assembly, Advances in Mechanical Engineering. https://doi.org/10.1177/16878132241304254 ; 공개 전문 https://journals.sagepub.com/doi/full/10.1177/16878132241304254

농업기계 기어박스의 planetary peg와 십자형 부품으로 φ25H7/g6 간극 조립 실험, ER20-C10 산업용 로봇과 손목 6축 힘센서 사용. Fig.8–11에서 수직 결합의 자세·토크·힘 변화를, Fig.12 이후 경사방향 실험을 설명한다. 수직 시험 0–45 s 파지/사전 위치 이동, 45–60 s 홀 탐색, 60–67 s 모따기 진입/미세 조정, 67 s 이후 안정적인 삽입 구간으로 보고한다. 이 구간 경계는 논문의 특정 시험 값이며 완전 조립 시간 67 s로 단정하지 않는다. 경사 방향 실험은 저자가 6 s 완료를 보고하였다. 저자의 ±3.5 µm 위치정확도 주장은 공차표에서 역추정된 것으로 설명되므로 독립 측정된 TCP 정밀도로 쓰지 않는다. 실험별 성공 분모, 힘의 기계 판독 가능한 원시 표, F/T 센서 교정 불확도 **not found**.

### 4.6 추가 공개 계측 데이터와 한계

| 자료 | 원자료 / 조건 | 사용 가능·불가능 |
|---|---|---|
| Zhang 외 (2019), Royal Society Open Science | https://pmc.ncbi.nlm.nih.gov/articles/PMC6731726/ ; https://doi.org/10.1098/rsos.190476 ; Fig.16 및 Supplementary rsos190476supp1.xlsx; z 방향 F/T 분해능 1 N, 로봇 반복정밀도 ±0.1 mm, 초기 힘 허용 ±2 N, 최소 3회 반복 | 인출 실험의 접촉 모드/힘 검증 후보. 필터된 곡선과 원자료 구분. 전체 계측 불확도 not found. 삽입 성공률로 사용 금지 |
| Mihael Simonič, Matevž Majcen Horvat (2022), Zenodo, Copper Rings Insertion Attempts Dataset | https://doi.org/10.5281/zenodo.6364950 ; https://zenodo.org/records/6364950 ; insertion-dataset.zip, 300 entries, 4 슬롯, x 또는 y의 −3~+3 mm 오차 조건, Franka Panda 및 ATI Nano25, 명령/실제 Cartesian pose 및 F/T CSV와 RGB | 접근 가능한 원시 측정 파일의 후보. 각 CSV가 연속 시계열인지 종점인지, 샘플링, 실제 성공 라벨/분모, 기기 불확도 및 간극의 확인은 not found. 이번 조사에서 ZIP 직접 검토하지 않음 |
| Ford 및 Renault 산업 자료 | https://doi.org/10.1109/WCICA.2008.4592981 ; https://patents.google.com/patent/GB2296485A/en ; https://doi.org/10.4271/2024-01-2592 | 실물 적용/기구·스플라인 관련성. 양산 실측 삽입력 시계열, 측정 불확도, 성공/시도 분모, 결합시간 짝 자료 not found |

**자료 등급 결론**: Whitney는 기계 접촉력-깊이 근거, Tang은 힘·시간·성공률의 함께 보고된 실측, NIST Van Wyk는 위치 오차와 탐색/시간의 짝 비교, NIST Cheok은 자세·Pass/Fail 원시 자료이다. 어느 하나도 실제 파워트레인 전체의 시간·힘·성공률·유틸리티·교정 불확도를 모두 제공하지 않는다. 따라서 공정 어댑터에서 별도의 현장 계측 계약을 필수화한다. 근거 URL은 각 절 참조.

## 5. (e) 독립 검증: 결과를 보기 전에 허용오차를 정하는 시험

### 5.1 기본 원칙 및 지표

ASME V&V 10-2019는 고체역학 모델의 검증/확인 및 불확도 정량화 틀을 제시한다. NIST TN 1297은 실측 불확도 전파의 방법을 제공한다. 아래 시험 계약은 이들 틀을 시뮬레이터에 적용한 본 보고서의 제안이며 표준이 정한 M103 합격 수치가 아니다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

먼저 (i) 코드/수치 검증, (ii) 독립 계수 측정 및 훈련, (iii) 동결 모델의 비공개 시험을 분리한다. 같은 로그에서 $K,\mu,F_{\rm stop},A$를 모두 최적화한 뒤 그 로그로 정확도를 선언하지 않는다. 이 보고서에서 이미 문헌의 발표 집계값을 읽었으므로 해당 표를 진정한 미열람 시험 결과라고 부르지 않는다. 아래의 데이터 행 또는 신규 설비 측정값을 실제 평가자에게 봉인하여 실행해야 한다.

성공 정의 예:

$$
Y_i=\mathbb1\{z_i\ge z_{\rm goal}-\epsilon_z,\ 
|g_{{\rm seat},i}|\le g_{\rm allow},\
\mathrm{phaseOK}_i,\
F_{{\rm peak},i}\le F_{\rm allow},\
\mathrm{noDamage}_i,\
T_i\le T_{\max}\}.
$$

$z,\epsilon_z,g_{\rm seat},g_{\rm allow}$는 mm, $F$는 N, $T$는 s. $Y_i=1$이면 사전에 정한 시험에 성공. 검열된 시도와 미시험, 중단은 별도 라벨을 남기되 생산 품질의 분모를 사전에 정한다. NIST의 pass/fail 기준과 시간/성공확률 구분에 기반한 확장: https://doi.org/10.6028/NIST.IR.8198r1 ; https://doi.org/10.1109/TRO.2018.2791591

$$
\hat p=\frac{\sum_i Y_i}{n_{\rm attempts}},\qquad
p_{\rm first}=\frac{n_{\rm first-pass}}{n_{\rm started-parts}},\qquad
p_{\rm eventual}=\frac{n_{\rm eventually-verified-parts}}{n_{\rm started-parts}}.
$$

$n_{\rm attempts}$는 재시도를 포함한 실제 시도 수, $n_{\rm started-parts}$는 조립 시작 부품 수, 첫 시도와 최종 양품 분모를 혼용하지 않는다. 성공률의 차이는 100배 하면 percentage points(pp). 불확실한 성공 라벨은 별도 집계하고 낙관·비관 경계를 보고한다.

$$
{\rm MAE}_T=\frac1{n_m}\sum_{i\in M}|\widehat T_i-T_i|,\quad
{\rm Bias}_T=\frac1{n_m}\sum_{i\in M}(\widehat T_i-T_i).
$$

$M$은 실측·예측이 모두 정의된 짝의 집합, $n_m=|M|$, 시간 오차 s. 실패를 제외해 MAE만 낮추지 않도록 모든 시작 시도의 설비 점유시간과 성공/실패 오류, 검열 수를 함께 보고한다. 힘 궤적을 동일 시각 또는 동일 삽입깊이의 격자로 비교할 때:

$$
{\rm RMSE}_F=\sqrt{\frac{1}{m}\sum_{j=1}^m(\widehat F_j-F_j)^2},\quad
E_{\rm peak}=|\max_j\widehat F_j-\max_j F_j|.
$$

$m$은 사전에 지정한 비교점 수, 오차 단위 N. 측정 구간·축·부호·필터·시간/깊이 정합을 동결한다. 위치오차는 mm, 각도오차 rad, 분류 오류율 $(FP+FN)/n$은 무차원. 과소 예측된 위험력을 별도로 보고한다. 위 식은 지표 정의이며 NIST의 CT/PS 평가와 불확도 방법을 확장한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

### 5.2 공개 데이터 보류 검증 H1 — NIST 위치-합격

목적: 초기 자세와 포착조건에 기반한 성공 판정, 드리프트 및 분류 오류를 공개 실측으로 독립 확인. 데이터: https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data ; https://doi.org/10.18434/T4/1500929 ; 시험 명세 https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8198r1.pdf

| 항목 | 사전 등록안 |
|---|---|
| 학습/계측 | Experiment 2와 Experiment 3의 앞 7 run을 사용하거나 별도 표준편차/드리프트 계측 자료로 고정. Experiment 3 마지막 5 run의 결과표를 열기 전에 모델·허용치 동결 |
| 독립 시험군 | Exp-3_Runs1-12.xlsx의 마지막 다섯 run(논문 Run 23–27에 대응하는지 파일 메타데이터 확인); 고정 각도, Raw-Fixed 및 Uncor-Fixed, Cor-Fixed 명령좌표. 80개 target ×5 run ×선택 방법의 예정 시도; 실제 누락은 기록 |
| 입력 이력 | 이전 위치에서 접근→제공된 명령 xyz(mm), 각도(°)→삽입→인출→다음 위치, 실제 제공 순서. target 기준은 raw 측정 자세, 사용된 홀/핀 치수 및 데이터의 run 구분. 실제 힘 명령 시간 이력 및 시간간격 not found; therefore event-level replay |
| 동결 입력 | 좌표 변환/오차 규칙, 측정 치수 구간, 제어 방식, 17 N 시험 판정 및 인출 실패 조건. 누락된 마찰·지지 강성은 앞 run/독립 계측에 근거한 사전 범위, 추후 시험 결과로 조정 금지 |
| 출력 | 각 시도의 예측 Pass/Fail, 방법별 성공률, 위험 오분류율, 가능하면 위험률 점수 |
| 정답 | Fail_Locations.xlsx의 Exp.3 - Fixed Angles 시트, 0=Pass/1=Fail; 시험 전 담당자만 파일 해시와 행 대응을 확인, 모델 작성자는 해당 행을 읽지 않음 |
| 오차 단위 | 성공률 차이 pp, 분류 오류율 %, 좌표 오차 mm; 힘/시간 RMSE는 측정 시계열 부재로 판정 불가 |
| 한계 | 공개 보고서에는 전체 결과 집계 및 일부 run 값이 노출되어 있으므로 완전 맹검 자료는 아니다. 공개 원자료 행 수준 검증과 독립 신규 시험을 구별 |

이 시험으로 물리력 및 삽입시간을 검증했다고 말하지 않는다. 또한 raw 명령이 이상적인 절대 진실이 아니라 수동 기준 계측값이므로 측정 노이즈를 고려한다. NIST 시험은 인출까지 합격 기준에 포함하므로 모델에서 인출 상태를 지원하지 않으면 그 부분은 검증 범위 밖으로 표시한다. 출처: 위 NISTIR §2, §3 및 데이터 설명.

### 5.3 공개 데이터 보류 검증 H2 — 힘-깊이와 시간의 별도 벤치마크

Whitney 논문 Fig.20/21/22를 보정용 참고, Fig.23의 다른 초기 편심 및 Fig.24의 다른 지지점은 독립 담당자가 디지타이징한 보류 곡선으로 정의한다. 입력 $h$는 원문 그래프의 깊이 범위와 단조 삽입 이력(mm), 홀/핀 12.705/12.672 mm, $K_x=7$ N/mm, $K_\theta=53$ Nm/rad, $\mu\approx0.1$, $\theta_0=0$, $L_g$ 및 초기 편심은 해당 그림 표시값을 사용한다(본문의 반올림값과 그림 표기 차이 존재). 모델 예측은 축방향 힘 N 대 깊이 mm 및 접촉 전이 깊이 mm. 시간 입력은 **not found**이므로 $F(h)$ 검증에만 쓰고 $F(t),T_{\rm mate}$ 검증이라고 부르지 않는다. 디지타이징 오차는 축 눈금과 반복 판독으로 추정하고, 원 계측 불확도가 없음을 표시한다. 원 그림 값이 이미 공개되어 있으므로 실제 완전 맹검 신규 측정은 H3에 의존한다. 근거: https://doi.org/10.1115/1.3149634 ; https://ptacts.uspto.gov/ptacts/public-informations/petitions/1460618/download-documents?artifactId=NnJY0FjDRp2_R2aq9NuY_y-CuHlaMfhnqlMU04PeqhBTwtki5KMeBcc

시간 검증의 대리 자료: Van Wyk CSV에서 동일 오차 조건의 개별 시도 이력을 보정군/평가군으로 미리 분리하거나, σ=1 mm를 보정군, σ=2 mm를 평가군으로 두고 시작 자세 오차와 탐색 방법(스파이럴/랜덤/준랜덤)을 입력으로 한다. 시스템 2의 XY 2 N/mm, z 1 N/mm, 회전 200 Nm/rad 설정과 탐색 반경 4σ가 공개되어 있다. 실제 시각별 waypoint/속도 및 전체 제어로그는 **not found**, 파일 검사 후 없으면 경로속도와 dwell에 대한 독립 입력 자료 없이는 정량 시간 검증을 보류한다. 논문 표의 CT 평균에 맞춰 속도를 역추정하지 않는다. https://doi.org/10.1109/TRO.2018.2791591 ; https://doi.org/10.18434/M3GQ1K ; https://www.nist.gov/file/374826

Tang 시험의 공개 대표 힘·시간 곡선 및 Table I은 규모 점검과 제어식 단위 검증에 사용하되 개별 시험 초기 자세와 보정 입력 이력 불충분으로 독립 시계열 검증은 보류한다. https://wjchen84.github.io/publications/C2016_AIM.pdf

### 5.4 진정한 사전 봉인 독립 검증 H3 — 파워트레인 결합 셀 신규 실측

가장 중요한 시험. 아래 수치는 계획 제안이며 실제 OEM 값이 아니다. 사용자 공정 사양이 없어서 절대 허용값을 발명하지 않는다. 사전에 선언할 입력·예측과 오류 단위:

| 항목 | 요구 데이터 / 검증 방법 |
|---|---|
| 초기 상태 | 실제 부품 CAD/실측 직경·간극·핀 위치·스플라인 치형/위상, 부품 일련번호, 양쪽 fixture 자세, 질량·무게중심, 윤활·온도 |
| 입력 시간 이력 | 시작 t=0부터 설비의 접근 위치/속도 명령, 자유이송 $v_0(t)$, 힘 제한·제어 모드 및 게인, xy 탐색/회전 명령, 압력 또는 전력 계측, 인터록/타임아웃·후퇴 레시피. 시간 s, 위치 mm, 각 rad, 힘 N, 토크 Nm, 전력 W |
| 독립 계수 | 별도 표준 하중/변위 실험의 $K,B$, 단일 접촉 마찰 $\mu_s,\mu_k$, 치구 및 로봇의 반복 분포, 센서 교정. 입력/계수의 불확도 동결 |
| 보류 방법 | 훈련 로트와 다른 부품 로트, 측정 세션/치구를 통째로 분리. 평가 셀의 오차 조합은 허용영역 중심·경계 및 실패 가능 조건을 포함. 라벨/힘/시간 결과는 시험 담당자가 보관; 모델 및 기준 해시 등록 후 공개 |
| 입력과 출력의 분리 | 실제 명령은 입력; 실측 실제 자세·힘·깊이·안착·재시도·성공·전력은 독립 비교값. 폐루프 모델이면 측정 힘을 입력으로 대신 쓰지 않고 예측 힘으로 가상 제어기 실행. 실측 힘을 주입하는 재생은 제어 응답 검증으로만 표시 |
| 1차 예측량 | $T_{\rm mate}$ s, 실패까지의 설비 점유시간 s, $Y_i$, first-pass/최종 성공률 pp |
| 2차 예측량 | $F_z(t),F_\perp(t),F_{\rm peak}$ N, 모멘트 Nm, $z(t)$ mm, $\theta(t)$ rad, 재시도 횟수, $E_{\rm in}$ J |
| 기록 | 입력 파일 해시, 모델 버전, 계수 버전, solver 및 시간 간격, 시드, 초기/중간 상태, 예측 결과 해시, 실측 결과 해시, 제외 규칙, 계측 불확도 |
| 판정 | 아래 오차 예산 및 합격 규칙을 결과 열기 전에 합의. 실패하면 버전 수정은 가능하나 같은 보류군에 재합격시키는 것은 보정으로 간주하고 새 보류군 필요 |

이 계획은 ASME V&V 10의 일반 지침 및 NIST 실험의 입력/결과 분리 구조를 근거로 작성했다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data ; https://doi.org/10.1109/TRO.2018.2791591

### 5.5 허용오차를 사전 선택하는 방법

사용 목적을 먼저 선언한다. 설비 생산능력 및 병목 분석용 시간 예측 오차와 안전한 힘 한계 판정의 오차는 별개다.

- 시간 허용 $\varepsilon_T$ (s): 기준 셀의 takt/작업분배/대기열 판단이 허용하는 시간 오차 예산. 시뮬레이터 시간 양자화·입력 불확도·계측 타임스탬프 및 모델 오차에 배분한다.
- 힘 허용 $\varepsilon_F$ (N): 제품/장비 허용 힘과 정상 힘의 여유, 안전 판정의 최대 허용 과소예측, 교정 불확도를 바탕으로 결정한다. 생산 라인의 안전 제어를 이 모델이 대체하지 않는다.
- 성공률 허용 $\varepsilon_p$ (pp): 품질 비용과 허용 첫 시도 실패 비율, 허용 거짓합격률 및 요구 신뢰수준을 기반으로 사전 정함.
- 자세/깊이 허용 $\varepsilon_z$ (mm), $\varepsilon_\theta$ (rad): 실제 데이텀 및 제품 기능 요구에서 배분.
- 필요한 표본 수는 가장 중요한 성공률/시간 정밀도에서 설계하며, 관측 실패가 0이라고 위험이 0이라고 해석하지 않는다.

오차 $e=\hat y-y$에서 모델 및 측정 불확도가 독립일 경우 $u_e=\sqrt{u_{\rm pred}^2+u_{\rm meas}^2}$이며 공통 입력 계측이 있으면 공분산을 포함한다. 시험의 비교 대상에 대해 확대불확도 $U_e=k_{\rm cov}u_e$를 사전 정의한다. 제안하는 보수적 판정은

$$
|e|+U_e\le\varepsilon_y\quad\text{합격},
$$
$$
|e|-U_e>\varepsilon_y\quad\text{불합격},
$$

그 외는 불확정. 통계량(평균/MAE/성공률 차이)도 사전에 정한 신뢰구간의 상한 또는 양측 경계로 판정한다. 단위는 해당 관측량과 같다. 전 범위에서 동일한 커버리지로 무조건 모든 시점을 개별 판정하지 않고, 주 검증 통계량을 미리 정한다. 이 규칙은 본 보고서가 선택한 가드밴드 방식이지 ASME V&V 10의 강제 수치 공식은 아니다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019

표본 설계 예시(수학적 유도, 표준 지정값 아님): 독립 Bernoulli 시도 $n$회가 모두 성공일 때, 한쪽 신뢰수준 $1-\alpha$에서 성공확률의 정확한 하한은 $p_L=\alpha^{1/n}$이다. 목표 $p_L\ge p_{\rm req}$이면 $n\ge\log\alpha/\log p_{\rm req}$로 계산할 수 있다. 예를 들어 가정한 $p_{\rm req}=0.99,\alpha=0.05$의 무실패 시험은 299회가 필요하다(계산 유도값). 로트·작업자·치구별 상관이 있거나 실패가 관측되면 해당 설계를 그대로 사용할 수 없다. 이 숫자는 M103의 승인 기준이 아니며 성공확률 신뢰수준을 함께 보고하는 NIST 실험의 필요성을 구체화한 예다. https://doi.org/10.1109/TRO.2018.2791591

실제 공장 품질/안전 기준, takt 허용 지연, 센서 전체 교정 불확도, 검증에 합의된 수치 허용오차: **not found**. 따라서 이 보고서에서 H3 합격을 선언하지 않는다.

## 6. 이산시간 공통 물리 엔진에 넣는 구현안

### 6.1 최소 상태 및 속성 계약

본 절은 구현 제안이다. 물리의 근거는 Whitney, Tang, NIST, Ford 사례이며 코드 구조 자체는 제안이다. https://doi.org/10.1115/1.3149634 ; https://wjchen84.github.io/publications/C2016_AIM.pdf ; https://doi.org/10.1109/TRO.2018.2791591 ; https://patents.google.com/patent/GB2296485A/en

| 종류 | 권고 필드 |
|---|---|
| PartGeometry | datum_frame, peg/hole pair, local contact features, measured diameters, chamfer, spline tooth phase, seating_depth, measured uncertainty |
| Fixture | fixture_pose_bias, part locating covariance, clamp state, stiffness matrix, compliance_center, hysteresis mode |
| Recipe | approach/search/insertion/rotation commands, speed limits, force limit, retract, timeout, retry policy, final inspection condition |
| PhysicsState | phase, relative_pose, depth, spline_phase, active_contacts, wrench, compliance_deflection, search_path_progress, retry_count |
| Context | part_id, lot_id, fixture_id, drift state, material/lubrication, mass/gravity, model fidelity, seed/state |
| Output | completed/failed/censored, cycle_time, first_pass, final_fit, peak_force, time-in-state, energy, residual_gap, out_of_domain |
| Evidence | source URL, coefficient status (measured/configured/inferred), calibration_id, validity window, uncertainty, validation status |

상태전이는 다음 순서로 구현한다.

1. READY에서 개별 제조편차 및 치구 위치 편차를 고정하고 상대 자세를 구한다. 직경 간극 음수, 형상 결손, 미확인 치형이면 unsupported 또는 정밀 모델로 분기.
2. APPROACH에서 명령 속도로 접촉 이벤트까지 진행한다. 이벤트 시각은 보간하여 저장.
3. SEARCH에서 기하 및 접촉 여부에 따라 보정 경로를 전진시키고 spline phase를 갱신한다. 목표가 탐색 영역 밖이거나 시간 한계를 넘으면 RETRACT/FAILED.
4. CAPTURE/INSERT에서 실제 자세의 접촉 후보·평형을 계산하고 저항력으로 이송속도를 수정한다. 정체·마찰원뿔·과도한 힘 또는 변위가 발생하면 후퇴 또는 정밀 모델 호출.
5. 목표 깊이와 모든 위치결정 요소의 안착 조건 만족 시 VERIFY. 합격해야 part 상태를 seated_verified로 변경. 실패·후퇴 횟수는 지우지 않는다.
6. 재시도에서 초기 부품·치구 고정 편차를 유지하고 탐색 정책, 상대 위상, 동작 노이즈만 갱신. 점유시간과 에너지 합산.
7. 최종 실패/종료/검열 이벤트를 별도 기록하고 제품 이동 가능 여부를 반환.

### 6.2 시간 적분과 설비 점유

공장 시뮬레이터 외부 틱의 크기를 $\Delta T_{\rm factory}$, 접촉/제어 내부 스텝을 $\Delta t_{\rm phys}$라 둔다. 양쪽은 s이며 같을 필요가 없다. 내부 물리 이벤트 시간 $T$를 사용해 완료 이벤트를 외부 일정에 예약한다. 외부가 정수 틱만 지원한다면 보고용 점유 틱 $n=\lceil T/\Delta T_{\rm factory}\rceil$로 변환하되, 이로 인한 시간 오차 $0\le n\Delta T_{\rm factory}-T<\Delta T_{\rm factory}$를 별도로 기록한다. 한 틱마다 새로운 부품이 진행하는 식으로 접촉 물리를 한 번만 평가하면 짧은 정렬/충돌을 놓칠 수 있으므로 event crossing 또는 서브스텝을 쓴다. Tang 실험의 완료시간과 NIST 시험의 초 단위 차이가 작은 공정에 대한 해상도 필요성의 근거다. https://wjchen84.github.io/publications/C2016_AIM.pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206

내부 스텝은 시간 수렴시험으로 선택한다. $\Delta t$와 $\Delta t/2$에서 완료시간, 힘 피크, 성공 여부가 각각의 수치 오차 예산 안에 들어오는지 먼저 검사한다. 수치 안정성이 없는 경우 해상도를 올리거나 접촉 해법을 교체한다. 이 설계는 ASME V&V 10 일반 지침을 따른 제안이다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019

저장·복구 시에는 각 접촉 모드, 탐색 진행량, 누적 시간/에너지, 치구 드리프트, 부품 고정 편차 및 RNG 상태를 포함한다. 검색 경로 상태를 버리고 재시작하면 동일 입력의 시간 재현을 깨뜨리므로 회귀시험에 넣는다. 이는 공통 엔진용 구현 결정이다.

### 6.3 작동 예시: 단위·상태 시험이지 실측 예측 결과가 아님

Tang 레시피 $v_0=10$ mm/s, $F_{\rm stop}=20$ N, 목표 깊이 20 mm를 가져와, 정렬된 시험체에 일정 저항력을 주입하는 해석적 소프트웨어 검증을 한다. 예를 들어 0 N이면 $v_z=10$ mm/s로 2 s, 10 N이면 $v_z=5$ mm/s로 4 s, 20 N 이상이면 전진이 0이고 정체/타임아웃 상태가 되어야 한다. 실제 저항력은 일정하다고 가정하지 않으며 이 값은 유도된 코드 테스트의 기대값이다. 문헌의 실험 CT와 비교해 물리 정확도라고 표시하지 않는다. 근거 제어식: https://wjchen84.github.io/publications/C2016_AIM.pdf

Whitney 실험 직경 12.705/12.672 mm에서 계산한 $c_r=0.0165$ mm. 순수 원형·완전 평행 상태에서 횡오차 0이면 양의 간극을 반환, 편심이 0.0165 mm를 넘으면 접촉 후보를 생성해야 한다. 초기 편심이 곧 실패라는 판정은 금지. 컴플라이언스에 의한 수정이 이어질 수 있다. 이 역시 단위/기하 테스트. 근거: https://doi.org/10.1115/1.3149634

### 6.4 최소 모델과 고충실 모델의 역할

- L0: 공장 시뮬레이션의 간단 시간 분포. 계측된 동일 설비·제품에만 사용; 레버의 기하학적 효과를 예측할 수 없다.
- L1: 본 보고서 추천. 공차 누적 + 원통/가이드 접촉 + 정렬 탐색 + 힘 제한 이송 + 위상/재시도 상태. 독립 계수 없으면 잠정 시나리오.
- L2: 3D 다접촉, 비선형 지지·스플라인 CAD 접촉, 충돌/동역학, 제품별 변형/압입. L1의 out_of_domain에 연동.
- L3: 현장 디지털 트윈 검증 및 설비 실측과 지속 비교. 예측 허용 영역에 대한 승인과 재보정 이력 관리.

위 수준은 본 보고서의 제안 분류. 2D 접촉의 한계, 비선형 RCC, 복수 위상과 검증 요구에서 도출한다. https://doi.org/10.1098/rsos.221021 ; https://www.imeko.org/publications/wc-2000/IMEKO-WC-2000-TC17-P445.pdf ; https://patents.google.com/patent/GB2296485A/en ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019

## 7. 부족한 증거와 연구 라이브러리 등록 판정

| 요청 근거 | 결과 |
|---|---|
| 파워트레인 조립 방식의 1차 자료 | Ford 특허 및 Gravel 등 사례 초록 확인 |
| 원형 삽입 접촉 지배식 | Whitney 원문 확인 |
| 2D/3D 근사의 실패 조건 | Lan 등의 3D 마찰원뿔 연구 확인 |
| 강성의 독립 측정 범위 | Alpek의 RCC 단일제품 하중별 곡선 및 측정 절차 확인; 실제 파워트레인 강성 행렬 not found |
| 독립 마찰 계수 | Whitney 특정 강재 한 점 접촉 추정 확인; 양산 윤활·표면·하중·속도 조건별 값 not found |
| 공개 삽입력과 성공률 | Tang Table I, Fig.12–13, NIST Van Wyk CT/PS 등 확인 |
| 독립적인 센서 불확도 | Alpek 및 Zhang의 분해능/계측 범위 확인, 제조사 Mini45 사양 확인; 개별 실험의 교정 성적서와 전체 불확도 not found |
| 공개 입력-결과 짝 | NIST의 CSV ZIP 및 자세/Pass-Fail XLSX, Zenodo 원시 측정 파일 위치 확인; 파일 개별 행 직접 재집계 미수행 |
| 파워트레인 현장 결합 시간·힘·성공률의 동기 원자료 | not found |
| 유틸리티→실제 축력/시간의 현장 계측 | not found |
| 보류 검증의 사전 규정 | H1–H3 및 오차 예산 제안; 실제 H3 시험 결과와 승인 기준 not found |
| 실제 파워트레인 정량 모델 검증 | 미실행, not found |

근거: 각 해당 절의 원문 URL. 신규 데이터가 없으면 provisional / surrogate-supported로만 등록한다. 본 보고서는 물리 모델과 계측 계약을 확정 후보로 제안하지만 검증 정확도를 확정하지 않는다.

## 8. 권고사항 ↔ 근거 URL 매핑 (최종 표)

| ID | 권고 및 채택 상태 | 직접 근거 URL |
|---|---|---|
| M103-R01 | 공정 시간에서 정렬·삽입·재시도·안착 확인을 구분. 운반/체결과 시간 중복 금지. 구조 채택 권고 | https://doi.org/10.1109/TRO.2018.2791591 ; https://journals.sagepub.com/doi/full/10.1177/16878132241304254 |
| M103-R02 | 치수 간극과 위치/자세 기하공차·데이텀을 분리. 실측 형상과 도면 공차를 별도 보관 | https://www.iso.org/standard/45975.html ; https://www.iso.org/standard/54915.html ; https://www.iso.org/standard/66777.html ; https://www.iso.org/standard/87855.html |
| M103-R03 | CMM·외부 계측을 사용해 실제 하중의 치구/로봇 반복성·바이어스 및 불확도 계측 | https://www.iso.org/standard/40954.html ; https://www.iso.org/standard/22244.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| M103-R04 | 최악조건과 공분산 전파를 분리하고 부품 고정 편차·장비 드리프트를 재시도에서 유지 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://doi.org/10.6028/NIST.IR.8198r1 |
| M103-R05 | 양의 간극·소각 근사에서 상대 중심선과 접촉 후보를 계산하고 단순 공차 초과=실패 판정 금지 | https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1098/rsos.221021 |
| M103-R06 | 준정적 3D 힘/모멘트 평형, 마찰원뿔 및 RCC 컴플라이언스를 연결. 2D는 제한적 위험 표식으로 사용 | https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1098/rsos.221021 ; https://doi.org/10.1098/rsos.190476 |
| M103-R07 | 강성·마찰 독립 시험, 하중/제하 히스테리시스 구분, 계수의 출처와 적용영역 기록 | https://www.imeko.org/publications/wc-2000/IMEKO-WC-2000-TC17-P445.pdf ; https://doi.org/10.1115/1.3149634 ; https://dspace.library.uvic.ca/server/api/core/bitstreams/3a9b47e8-d8d5-4b72-818a-c46505033ab6/content |
| M103-R08 | 힘 제한 이송과 능동/수동 보정 상태 추가. 공개 실험의 10 mm/s·20 N을 예시로만 사용 | https://doi.org/10.1109/AIM.2016.7576815 ; https://wjchen84.github.io/publications/C2016_AIM.pdf ; https://doi.org/10.1177/16878132241304254 |
| M103-R09 | 탐색 정책의 경로·시간·범위·실패를 개별 상태로 계산 | https://doi.org/10.1109/TRO.2018.2791591 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922206 |
| M103-R10 | 스플라인의 독립 각위상·회전 탐색과 다핀 동시 안착을 지원 | https://patents.google.com/patent/GB2296485A/en ; https://patents.justia.com/patent/5794339 ; https://www.iso.org/standard/77819.html |
| M103-R11 | 실측 힘/시간/성공률의 대리 실험은 Tang Table I 및 NIST 공개 자료를 이용, 실제 현장과 구별 | https://wjchen84.github.io/publications/C2016_AIM.pdf ; https://doi.org/10.1109/TRO.2018.2791591 ; https://doi.org/10.18434/M3GQ1K ; https://www.nist.gov/file/374826 |
| M103-R12 | NIST 위치/합격 행의 보류 평가, 실패 분모와 인출 실패 정의 보존 | https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data ; https://doi.org/10.18434/T4/1500929 ; https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8198r1.pdf |
| M103-R13 | 힘 센서 분해능·정확도·교정 불확도 및 제어 잔류오차를 혼용하지 않음 | https://www.ati-ia.com/products/ft/ft_models.aspx?id=Mini45 ; https://ati.novanta.com/product/mini45-force-torque-sensor/ ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6731726/ |
| M103-R14 | 검증 목적·입력 이력·오차 단위·허용치 사전 동결. 공개 집계 읽음과 진정한 독립 신규 시험을 구분 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| M103-R15 | 이산시간 서브스텝/이벤트 및 코드 수렴 검증, out_of_domain에서 정밀 모델 승격 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://doi.org/10.1098/rsos.221021 ; https://wjchen84.github.io/publications/C2016_AIM.pdf |
| M103-R16 | 실제 설비의 전력/압력/유량-축력-시간 동기 계측을 추가. 공개 양산 계수 not found | https://journals.sagepub.com/doi/full/10.1177/16878132241304254 ; https://doi.org/10.1109/AIM.2016.7576815 ; https://doi.org/10.1109/WCICA.2008.4592981 |
| M103-R17 | 공개 원시 파일 후보의 힘·자세·결과 스키마 확인 후 보조 검증. 인출과 삽입 분리 | https://zenodo.org/records/6364950 ; https://doi.org/10.1098/rsos.190476 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6731726/ |
| M103-R18 | 물리 구조는 채택하되 양산 파워트레인의 시간·힘·성공률 검증 상태는 미검증으로 유지 | https://patents.google.com/patent/GB2296485A/en ; https://doi.org/10.4271/2024-01-2592 ; https://doi.org/10.1109/TRO.2018.2791591 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |
