---
id: C103-webgpt-critic
question_id: C103
domain: environment-energy
source: webgpt-critic
title: 배기 세정기의 제거율과 압력손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — EXHAUST_SCRUBBER 행의 공정 모델·실측 연결 한계
---
# C103 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C103 반증 연구보고서 — 습식 배기 스크러버의 제거율·팬 부하 모델은 어디에서 틀리는가

조사일: 2026-11-29. 일반 채팅에서 직접 웹 검색 및 원문 열람. Deep Research 미사용.

## 0. 결론: 기존 모델 구조는 유지하되 성공을 판정하는 조건을 바꿔야 한다

기존 총론 [C103 webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C103/webgpt.md) (읽은 blob SHA: 697bb7506b45586e3d5eafa6071e80aa7ca02650)은 2막/NTU, 액상 상태, 충전층 차압, 팬 운전점과 시설 경계를 제시했다. 여기서는 이를 반복하지 않고 모델이 실패하거나 잘못 채택되는 경우를 검토한다. 새 문헌과 데이터는 기존 총론의 URL 목록과 대조했다.

**최종 판정: 질량 보존과 팬 동력식은 채택, 정상 상태의 2막/NTU는 조건부 채택, 범용 단일 제거율·단일 차압 상관식·계측 없는 에너지 추정은 채택 보류.** 아래 반증과 자료 제약을 근거로 한 프로젝트 제안이지 제품 정확도 실증 결과가 아니다.

| 반증 | 실측 또는 문헌의 핵심 결과 | 우리 모델에 생기는 문제 |
|---|---|---|
| 같은 차압, 다른 제거율 | SO₂ 파일럿: 같은 가스속도와 L/G, 표의 동일 차압에서 제거율 16.37% 대 94.12% | 차압→효율 매핑은 비식별 |
| 반도체 팹 저농도 가스 | HF/HCl/NH₃의 기존 충전탑 최대 제거율 각각 53/40/27%; 일부 순제거율 음수 | 고정 95% 및 음수 clip이 잘못됨 |
| 액체 처리 방식의 null 결과 | 국내 NH₃ 현장시험: 세 가지 세정수 평균 효율 18~25.3%, 유의 차이 없음 | 약품 종류만으로 향상을 부여할 수 없음 |
| 상관식 재현 오류 | Hanley–Chen 정오표: 표면장력 처리 조건 누락 | 문헌 식 전사와 검증을 분리해야 함 |
| 차압·전달 상관식의 구조적 한계 | M250.X에서 무보정 BRF 기막계수 과소, 액막계수 과대; SBF 습식 차압 적합도 저하 | 하나의 packing-independent 계수 금지 |
| 팬 부하의 반대 방향 | AMCA: 설치 환경 때문에 카탈로그와 실제 운전점 불일치; 고정 속도에서 저항 증가가 전력 증가를 보장하지 않음(아래 유도) | 전력 절감에도 국소 배기 서비스가 악화될 수 있음 |

근거: https://doi.org/10.1016/j.dib.2020.106383 ; https://doi.org/10.1080/10473289.2005.10464644 ; https://doi.org/10.11109/JAES.2021.23.1.014 ; https://doi.org/10.1002/aic.13827 ; https://doi.org/10.1016/j.cherd.2020.06.031 ; https://www.amca.org/educate/articles-and-technical-papers/amca-inmotion-articles/mitigating-system-effect-to-optimize-fan-performance-efficiency.html .

증거 구분:
- **확립:** 경계 질량수지, 압력과 체적 유량의 동력 차원, 문헌이 해당 시험에서 관찰한 결과, 출판된 정오표.
- **통상 관행:** 기액 전달 상관식과 설치 팬 곡선, 차압·pH·액체 유량의 대리 지표 활용. 적용 범위와 보정이 필요하다.
- **조건부/미확립:** 저농도 제거율 저하의 개별 원인 귀속, 계수의 패킹 간 전이, 높은 적합도가 다른 시설에서도 유지된다는 주장, 모든 가스에 공통인 pH 최적값, 동적 운전에서 동일한 정확도.
- **제안/유도:** 아래 우회·화학 저장·관측 모델, 수치 예제, 반증 시험 계약. 문헌 실측치와 구별한다.

가정: 대상은 유해 가스의 산업용 습식 흡수기와 공용 배기 팬이며, 희석 가스부터 시작한다. SO₂ 파일럿·축산 NH₃·도금 HCl 자료는 서로 다른 장치 프로파일로 비교한다. 반도체 HF/HCl/NH₃와 같은 계수를 공유하지 않는다. 실제 TAKT 장치의 형상·화학 상태·운전 곡선·규제 한계는 제공되지 않았다: **not found**. 실제 위험물 운전 절차나 인터록 설정을 이 축약 모델로 결정하지 않는다.

## 1. (a) 실패하는 공정 경계 및 계측

### 1.1 굴뚝의 높은 제거율은 공정의 배기 서비스 충족이 아니다

OSHA Technical Manual, Section III Chapter 3, Ventilation Investigation은 후드의 교차기류·설치 위치·개구와 작업 상태가 포집을 저해할 수 있다고 설명한다. 강한 횡류에 대한 75% 포집 성능 저하 예도 있으나 이를 우리 설비의 감소 계수로 전용할 수 없다. 출처: https://www.osha.gov/otm/section-3-health-hazards/chapter-3 .

경계를 명시한 단순 수지(본 보고서 유도): 공정 i의 오염물 발생률 $s_i$ [mol/s], 국소 포집분율 $\gamma_i$ [무차원], 실제 분기 기체 체적 유량 $Q_i$ [m³/s], 스크러버 순제거율 $\eta$ [무차원]라 하자. 청정 외기 유입, 덕트 내 저장·반응 무시, 동일 화학종에 한하여

$$
\dot n_{\rm scrub,in}=\sum_i\gamma_i s_i,\qquad
\dot n_{\rm local,uncaptured}=\sum_i(1-\gamma_i)s_i,
$$
$$
\dot n_{\rm stack}=(1-\eta)\dot n_{\rm scrub,in}.
$$

전체 발생원 기준 순간 제거분율은 $\eta\sum_i\gamma_i s_i/\sum_i s_i$이다. 국소 미포집량이 반드시 같은 순간에 실외 배출된다는 뜻은 아니다. 국소 구역에 별도 축적 상태가 필요하다.

**가상 반례:** 발생률 1 mol/s, 포집분율 0.6, 스크러버 효율 0.95이면 스크러버 유입 0.6 mol/s, 굴뚝 0.03 mol/s, 국소 미포집 0.4 mol/s, 전체 포집 후 제거 0.57 mol/s이다. 굴뚝만 보면 좋지만 전체 발생량의 57%만 스크러버에서 제거했다. 수치는 가상이며 OSHA의 실측값이 아니다.

### 1.2 유량·농도·차압이 동시에 틀릴 수 있는 계측 경계

EPA의 가스 스크러버 감시 지침은 기체/액체 유량 변동, 잘못된 분배, 액상 오염물 농도 증가, 공기 누입, 재비산, 막힘 및 스케일을 운전 문제로 명시한다. 이는 복수 상태를 감시해야 할 근거이지 차압으로 기체 ppm을 역산할 수 있다는 증거가 아니다. 출처: https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control .

| 측정 대상 | 실패 또는 잘못된 해석 | 반증 측정/필수 메타데이터(제안) |
|---|---|---|
| 국소 가스 수요와 실제 전달 유량 | 정격 팬 유량을 각 장치에 그대로 배분 | 각 분기 실측 $Q_i$; 후드·댐퍼 상태, 공간 농도와 포집 성능 별도 |
| 혼합 헤더 유입·유출 농도 | 공기 누입이나 수증기 증가를 흡수로 해석 | 각 포트 동시 유량·온도·절대압·습도·농도, wet/dry 기준 |
| 액체 공급 | 순환펌프 ON 신호를 젖은 접촉면으로 오인 | 분배기 앞 실제 순환량, 분배/막힘 상태, 보충·배수 유량 |
| 화학 상태 | pH 정상이라 용량도 충분하다고 가정 | 독립 적정/농도, 온도, 전도도, 초기 저장량과 약품 소비 |
| 압력 | 피토 속도압, 충전층 차압, 팬 총압 혼동 | 별도 포트 ID, 영점/범위, Pa, 정압·총압 구분 |
| 팬 전력 | 물질 제거율로 전력 역산 | 전기 입력 kW, 회전수, 실제 유량, 팬 전후 총압 |
| 검출하한 | ND를 0으로 저장하거나 서로 다른 시각 비교 | 검출한계, 시간창, 센서 응답과 시료 수송 지연, 원시 신호 |

근거: OSHA 위 문서; EPA 위 지침; Chein 등(2005) Table 2 및 실험 방법 https://doi.org/10.1080/10473289.2005.10464644 ; AMCA 설치 손실 설명 https://www.amca.org/educate/articles-and-technical-papers/amca-inmotion-articles/mitigating-system-effect-to-optimize-fan-performance-efficiency.html ; EPA 시험법 목록 https://www.epa.gov/emc/emc-promulgated-test-methods .

정량 정의(수지로부터 유도):

$$
\eta_m=1-\frac{Q_o C_o}{Q_i C_i},\quad
\eta_c=1-\frac{C_o}{C_i},\quad
\eta_m-\eta_c=\frac{C_o}{C_i}\left(1-\frac{Q_o}{Q_i}\right).
$$

$C_i,C_o$는 동일 기준의 몰농도 [mol/m³], $Q_i,Q_o$는 그 기준의 유량 [m³/s]. 농도는 ppmv일 경우 이상기체 근사 $C=10^{-6}\mathrm{ppmv}\ p/(RT)$, $p$ [Pa], $T$ [K], $R$ [Pa·m³/(mol·K)]. 동일 압력/온도/수분 기준이 아닌 ppmv를 직접 비교하지 않는다. $C_i=0$에서는 비율 NA, 배출 몰수는 적산한다. 예를 들어 순흡수 없이 같은 온도·압력에서 깨끗한 공기가 유입량만큼 누입되면 $Q_o=2Q_i$, $C_o=C_i/2$: 농도 제거율 50%, 질량 제거율 0%. 가상의 수지 예제다.

기체 측정은 적합한 트래버스 단면과 보정된 유속계로 $Q=\int_Au_n\,dA$ [m³/s]를 산출하고, 액체는 실제 순환 배관 유량계로 $Q_L$ [m³/s]를 얻어야 한다. 압력 센서의 고압·저압 포트 사이 차이를 $\Delta p=p_{\rm up}-p_{\rm down}$ [Pa]로 정의하되 높이/속도압 변화에 따른 총압과 정압 차이를 혼동하지 않는다. 제안 근거: https://www.epa.gov/emc/method-1-samplevelocity-traverses ; https://www.epa.gov/emc/emc-promulgated-test-methods ; https://www.amca.org/educate/articles-and-technical-papers/amca-inmotion-articles/mitigating-system-effect-to-optimize-fan-performance-efficiency.html .

### 1.3 대리 지표의 규제상 의미와 물리 모델의 의미는 다르다

미국 40 CFR Part 63 Subpart N은 특정 크롬 배출 제어용 packed-bed scrubber에서 초기 성능시험으로 차압과 유입 속도압을 사업장별 운전 지표로 설정하도록 하고, 특정 절차에서 차압 ±1 inch water column 및 속도압 ±10%의 운전 범위를 허용한다. 이 값은 해당 규정의 예이지 센서 불확도, 모델 오차 허용치, 가스 HF/HCl 제거율 공식이 아니다. 특히 크롬 미스트 관련 규정의 숫자를 산성 기체 흡수기 판정에 이식하지 않는다. 출처: https://www.govinfo.gov/content/pkg/CFR-2025-title40-vol11/xhtml/CFR-2025-title40-vol11-part63-subpartN.html .

## 2. (b) 2막/NTU 모델의 반례 및 방어 모델

### 2.1 차압은 화학적 흡수의 충분통계량이 아니다

Flagiello, Erto, Lancia, Di Natale (2020), Data in Brief 33, 106383은 구조화 충전재 M250.X에서 서로 다른 세정액에 대한 SO₂ 정상 상태 시험을 공개했다. Table 1(산성 증류수)과 Table 2(알칼리 첨가 합성 해수)의 첫 행은 가스속도 1.00 m/s, 액기비 1.42 L/m³, 기체 및 액체 입구 25°C, 표기 차압 구배 2.50 mbar/m에 해당한다. 유입 농도는 각각 513/493 ppmv, 유출은 429/29 ppmv이며 효율은 16.37/94.12%다. 입구 pH는 3.00/9.40이다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; https://doi.org/10.1016/j.dib.2020.106383 (Tables 1–2).

완전히 동일한 실험은 아니다(유입 농도·습도 등이 조금 다름). 하지만 차압·가스속도·L/G만 고정한 모델은 이 큰 차이를 식별할 수 없다. 논문 표에서 같은 차압 값이 반복되는 것이 독립 측정의 정밀도를 뜻하지도 않는다. 차압 계측의 실제 동시 시계열과 반복 측정 공분산은 **not found**.

2막 특수해를 재검토한다.

$$
C_o=C^*+(C_i-C^*)\exp(-N),\quad
N=\frac{K_c a_e AZ}{Q_G},\quad
\frac{1}{K_c}=\frac{1}{k_g}+\frac{m}{E k_l}.
$$

$C_i,C_o,C^*$: 기상 몰농도 [mol/m³]; $K_c,k_g,k_l$: 농도 구동력 기준 총괄/기막/액막 계수 [m/s]; $a_e$: 유효 접촉면적/층 부피 [m²/m³]; $A$ [m²], $Z$ [m], $Q_G$ [m³/s], $N$ 무차원; $m=C_G^*/c_L$는 선형 평형 기울기 [무차원]; $E$는 반응 증진계수 [무차원]. 전제: 일정 유량과 계수, 단일 평형농도, 축방향 분산·저장 무시. 출처(표준식): https://doi.org/10.1252/jcej.1.56 ; https://doi.org/10.1186/s42834-021-00094-8 ; https://doi.org/10.1016/j.cherd.2020.06.031 .

이 모델을 거부하는 것이 아니라 가정의 실패를 식별한다. 위 식에서 $C^*>C_i$이면 $C_o>C_i$, 즉 순탈착이다. 강제로 $\eta=\max(0,1-C_o/C_i)$로 계산하면 오염된 액체의 재방출이 사라진다. 희석 및 동일 유량 가정에서도 음수 제거율이 가능하다.

### 2.2 반도체 팹에서 실제 음수 제거율과 상충하는 pH 경향

Chein, Aggarwal, Wu, Chen, Huang (2005), Journal of the Air & Waste Management Association 55(5), 647–657, DOI 10.1080/10473289.2005.10464644, 반도체 현장 두 충전탑 연구. 대표적인 고유량 배기 약 500 m³/min, 저농도 산성 가스 1 ppmv 미만과 염기성 가스 3 ppmv 미만의 기존 습식 처리 어려움을 보고했다. 개선 전 HF/HCl/NH₃ 최대 효율 53/40/27%(n=11), 개선 후 76±13%(n=10), 76±8%(n=7), 78±7%(n=7). 개선 후 NH₃의 유입 조건은 14 ppmv 미만으로 초록에 기재된다. 출처: https://pubmed.ncbi.nlm.nih.gov/15991673/ ; 원문 https://www.tandfonline.com/doi/pdf/10.1080/10473289.2005.10464644 .

같은 연구의 Fig. 3–5 및 Table 3은 산성종과 NH₃의 pH 반응 방향이 다를 수 있고 일부 조건에서 음의 농도 제거율이 나타난다는 증거다. 특정 순환량 및 pH 구간의 회귀관계는 장치별 관찰이지 범용 설정값이 아니다. Table 3의 대표값은 §4에 제시한다. 이는 저농도 가스를 항상 높은 효율로 제거한다는 주장에 대한 직접 반례다. 반면 후처리 개선 효과도 있었으므로 습식법 자체가 불가능하다는 결론 역시 맞지 않는다.

저농도에서 $\eta$가 낮아지는 이유를 모두 Henry 상수 탓으로 돌리는 것도 오류다. 청정 액체·고정 $N$인 선형식의 경우 $\eta=1-\exp(-N)$은 유입 농도와 무관하다. 저농도에서 낮은 겉보기 효율을 설명하려면 유한 액상 평형농도, 기액 분배·전달면적 변화, 분석 검출/편향, 누입 등을 별도 확인해야 한다(본 보고서 유도). Chein 등은 액상 이온 및 평형 변화에 따른 재방출을 가능한 원인으로 제안했다. 인과적 독립 분리 및 모든 종의 동시 질량수지: **not found**. 출처: 위 원문 Eqs. 2–12, Fig. 3–5, Table 3.

### 2.3 동일 평균 pH, 서로 다른 가용 용량: 식별성의 실패

pH는 평형에 관계하지만 총 중화 당량 또는 세정액 잔존 용량을 직접 의미하지 않는다. 사고조사 자료도 화학 용량 고갈이 단순 처리성능 저하를 넘어 재방출 위험으로 이어질 수 있음을 뒷받침한다. 미국 CSB, DPC Glendale 최종 조사보고서(2007)는 스크러버의 유효 세정약품이 소진되고 저장된 반응생성물이 불안정해진 상황에서 유해 물질이 방출되었다고 분석했다. 출처: https://www.csb.gov/assets/1/20/dpc2-_final.pdf ; https://www.csb.gov/csb-issues-final-report-on-chlorine-release-at-dpc-enterprises-in-glendale-arizona-report-notes-company-s-lack-of-engineering-safeguards/ .

따라서 상태 저장에 용량을 포함한다(프로젝트 제안; 위험물 반응 상세 모델은 범위 밖).

$$
B_{k+1}=B_k+\Delta t(\dot B_{\rm makeup}-\dot B_{\rm blow}-\sum_j\nu_j R_{{\rm chem},j}),
$$
$$
M_{j,k+1}=M_{j,k}+\Delta t(R_{{\rm transfer},j}-R_{{\rm chem},j}+\dot M_{{\rm feed},j}-\dot M_{{\rm blow},j}).
$$

$B$ [mol-eq]는 잔여 가용 반응당량, $\dot B$ [mol-eq/s]; $M_j$ [mol]은 용존 미반응 종, $R_{{\rm transfer},j}$ [mol/s]는 부호 있는 기→액 전달률, $R_{{\rm chem},j}$ [mol/s]는 액상 반응 소비율, $\nu_j$ [mol-eq/mol]은 정의된 당량계수, $\Delta t$ [s]. $\dot M$ [mol/s]. 반응생성물은 별도 수지에 저장한다. 한 액체에 여러 종이 동시에 접근하면 용량을 종별로 복제하지 않는다. 제한된 용량으로 반응률을 제한하되 물리적 용해까지 일괄 정지시키지 않는다. $B$ 고갈 시 미검증 화학의 재방출량을 임의 계산하지 않고 out-of-domain과 안전 관련 경고 상태를 출력한다.

**미확립:** 실제 팹의 약품 소비/반응속도/활동도/용량 계측자료, 재방출 속도 상관식, 혼합가스의 교차 반응 데이터: **not found**. 고갈 상태에서 일반 모델이 실제 안전성 평가를 대체해서는 안 된다.

### 2.4 평균 유량이 충분해도 채널링으로 실패: 우회 모델의 최소 추가

가스 중 비율 $b$가 효과적으로 젖은 충전면을 만나지 않는다고 놓는 간단한 혼합 모델(프로젝트 가설):

$$
C_o=b C_i+(1-b)\left[C^*+(C_i-C^*)\exp\left(-\frac{K_ca_eV_{\rm active}}{(1-b)Q_G}\right)\right].
$$

$b\in[0,1]$ [무차원]는 기체 우회분율, $V_{\rm active}$ [m³]는 활성층 체적. $b=1$에서는 접촉 없는 경로로 분기한다. 액상 평형농도를 0, 전달을 무한대로 놓아도 $\eta\le 1-b$이다. 예시 $b=0.1$이면 최대 제거율 90%; 실측값이 아니다.

한 운전점의 $C_o$만으로 $b$, $K_ca_e$, $C^*$를 함께 추정할 수 없다. 독립 분배 시험, 추적자/체류시간 시험과 화학 상태가 필요하다. 평균 액체 유량으로 $b=0$이라 놓지 않는다. EPA가 액체 분배 불량을 문제로 명시하며, Flagiello 등의 scale-up 설명도 균일 분배를 전제로 한다. 출처: https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control ; https://doi.org/10.1016/j.cherd.2020.06.031 . TAKT의 $b$ 독립 계측 및 유효면적 감소량: **not found**.

### 2.5 국소 압력손실 증가가 팬 소비전력 증가라는 결론은 조건부다

AMCA, Mike Humann, 2020 inMotion(웹 게시 2024)과 AMCA Publication 201-23 §8.12는 설치 덕트 및 불균일한 팬 입구 흐름으로 카탈로그 대비 실제 운전 성능이 달라지는 system effect를 설명한다. 출처: https://www.amca.org/educate/articles-and-technical-papers/amca-inmotion-articles/mitigating-system-effect-to-optimize-fan-performance-efficiency.html ; https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf .

일반식:

$$
P_{\rm elec}=\frac{Q_f\Delta P_{f,t}}{\epsilon_f\epsilon_m\epsilon_d},\quad E_{\rm kWh}=\sum_k P_{{\rm elec},k}\Delta t_k/(3.6\times10^6).
$$

$Q_f$ [m³/s], $\Delta P_{f,t}$ [Pa] 팬 총압 상승, $\epsilon_f,\epsilon_m,\epsilon_d$는 팬/모터/구동부 효율 [무차원], $P_{\rm elec}$ [W], $E$ [kWh]. 팬 이외 보조전력은 별도 측정한다. 팬 효율을 전기입력부터 유체출력까지의 총합으로 입력했다면 효율을 이중 적용하지 않는다. 표준적 물리식 및 팬 곡선 근거: https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf .

반례(분석용 가상 팬 곡선; 설비 데이터가 아님). 일정 회전수, $\epsilon=\epsilon_f\epsilon_m\epsilon_d$ 일정, 팬 곡선 $\Delta P_f=A_f-B_fQ^2$, 시스템 곡선 $\Delta P_s=KQ^2$를 가정한다. $A_f$ [Pa] 및 $B_f,K$ [Pa/(m³/s)²], 모두 양수. 운전점은

$$
Q=\sqrt{\frac{A_f}{B_f+K}},\qquad
P=\frac{A_f^{3/2}K}{\epsilon(B_f+K)^{3/2}},\qquad
\frac{dP}{dK}=\frac{A_f^{3/2}}{\epsilon}\frac{B_f-K/2}{(B_f+K)^{5/2}}.
$$

$K>2B_f$이면 저항이 증가해도 이 가상 모델에서는 팬 전력이 감소한다. 유량은 모든 $K$에서 감소한다. 반면 일정 유량을 유지하는 제어가 작동하고 효율이 일정하다면 $P\propto K$로 증가한다. 실제 팬의 효율과 제어가 변하면 각각의 경향도 바뀔 수 있다. 따라서 정속·유량제어·압력제어를 구분해야 하며, 동일 유량 및 효율에서만 차압 변화의 에너지 효과를 직접 비교할 수 있다. AMCA의 system effect는 이 예제의 실제 계수값을 제공하지 않는다.

공유 팬의 전력을 공정별 단순 배분한 뒤 이를 국소 공정 부하로 다시 입력하면 중복 적산이 생긴다(장부 설계상 오류). 시설 $P$를 한 번 적산하고, 공정별 전달 유량과 미충족 수요를 별도 판정한다. 추가 국소 수요의 한계전력은 동일 조건에서 두 네트워크 운전점을 비교한 $\Delta P_{\rm elec}$ [W]이며, 유체 압력강하 $\Delta p$ [Pa]와 기호를 구별한다. 실제 시설 팬 맵·동시 전력 및 공정별 분기 로그: **not found**.

## 3. (c) 출판 계수와 상관식 실패 범위

### 3.1 다른 연구에서 측정 또는 보정한 계수는 이전할 수 있는가

| 출처(저자·연도·발행처) | 비교/계수 | 조건과 제한 |
|---|---|---|
| Piché, Grandjean, Iliuta, Larachi (2001), Environmental Science & Technology 35, 4817–4822 | 2,675개 환경공학 관련 전달계수 문헌 측정값. Onda 및 Billet–Schultes의 정확도·영역 한계 지적. 새 ANN 기반 상관식의 전체 DB 절대평균 상대오차 22.1%, SD 21.1% | 랜덤 패킹; 전체 DB 통계는 개별 held-out 장치 오차 보증 아님. https://doi.org/10.1021/es011099s |
| Djebbar, Narbaitz (1998), Water Science and Technology 38(6), 295–302 | 15개 현장/파일럿 VOC stripping 자료에 맞춘 개선 Onda 상관식, 개발·검증 평균 오차 26% 미만 | 흡수기와 역방향 전달이 있는 탈기 공정. 저농도 산성 팹 가스에 수치 전용 불가. https://doi.org/10.1016/S0273-1223(98)00589-7 |
| Flagiello, Di Natale, Lancia, Erto (2020), Chemical Engineering Research and Design 161, 340–356 | M250.X의 보정된 Billet–Schultes 모델 상수 $C_G=0.564$, $C_L=0.966$ (Table 2), 검증 서술은 $C_L=0.967$ | 가스/액막별 식의 기하 보정 계수로, m/s 전달계수가 아님. 반올림/전사 차이 추적 필요. https://doi.org/10.1016/j.cherd.2020.06.031 ; 공개 pre-proof https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X |
| 같은 연구, Table 1 | 보정된 SRP 건식·습식 차압 상수 0.727/0.840, BS 차압 상수 0.080 | 정의된 각 수력 상관식과 M250.X에만 적용. Pa 단위의 차압이나 범용 저항 계수가 아님. https://doi.org/10.1016/j.cherd.2020.06.031 |
| 같은 연구, Fig. 2 | 건식 차압 power-law 지수 약 1.56 | 가스부하 1.04–3.00 Pa^(1/2), 해당 건식 시험. 습식 loading/flooding에는 연장 불가. https://doi.org/10.1016/j.cherd.2020.06.031 |

상관식 상수는 각각 원식의 정규화에 따르는 수치이며, 구현 전 원식의 단위 확인이 필요하다. 새로운 패킹의 독립 전달계수로 등록하지 않는다.

### 3.2 높은 R²는 잘못된 물리를 감출 수 있다

Flagiello 등(2020), §4.1–4.3 및 Tables 1–2/Figs. 4–9의 공개 pre-proof와 출판사 초록을 대조했다. 해당 M250.X 연구에서 무보정 Bravo 등 BRF 전달식은 기막계수를 약 1.5–2.5배 낮게, 액막계수를 약 4–5배 높게 추정했다. 보정 뒤에도 기막/액막 적합도는 각각 R² 0.384/0.673이었다. 습식 SBF 차압 적합도는 0.391, 건식은 0.940이다. 반면 보정된 SRP 습식 차압 R²=0.948, Delft=0.963이었고, 보정 BS 기막·액막 R²=0.991/0.981이었다. 출처: https://doi.org/10.1016/j.cherd.2020.06.031 ; https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X .

후속 Set C에서 SO₂ 제거율 R²=0.998±0.001, 액상 pH R²=0.982±0.012를 보고했지만 일부 조건의 오차가 20–30%였다고 밝혔다. 또한 이 검증의 ASPEN PLUS는 실측 차압 자료를 입력했다. 따라서 농도 예측의 높은 R²를 차압의 독립 예측이나 팬 전력 검증으로 전용하면 안 된다. 동일 연구그룹의 분리 실험이라는 점에서는 좋은 검증 설계이나, 다른 연구실에서의 재현이나 다른 패킹 검증은 아니다. 출처: 위 pre-proof §4.3 및 Fig. 9.

$$
R^2=1-\frac{\sum_{j=1}^n(z_j-\hat z_j)^2}{\sum_{j=1}^n(z_j-\bar z)^2}
$$

(통상적인 잔차 기반 결정계수의 정의.) $z_j,\hat z_j$: 관측/예측, $\bar z$: 관측 평균, $n$: 관측 개수; 무차원. 출판된 논문이 모든 표의 R²를 정확히 이 정의로 산출했는지는 원문 계산 자료 **not found**. 이 값은 절대 ppm/Pa 오류의 상한을 제공하지 않는다.

### 3.3 실제 출판된 구현 오류: 상관식 비교도 틀릴 수 있다

Hanley, Chen (2012), AIChE Journal 58(7), 2290–2293, *Corrections to “New mass transfer correlations for packed towers”*. 저자들은 앞선 논문(58(1), 132–152)의 Tables 1–2 및 Figs. 10–12에서 Billet–Schultes 식의 구현 조건을 빠뜨렸음을 인정하고 정정했다. 표면장력 0.03 N/m 미만에서 적용해야 하는 하한 조건이 코드에 빠져 있었다. 출처: https://doi.org/10.1002/aic.13827 ; 원래 논문 https://doi.org/10.1002/aic.12574 .

정오표가 있는 경우 기존 수치 재현 자체가 잘못된 목표가 될 수 있다. 식을 복사해도 분기 조건·단위·문헌 버전까지 함께 저장해야 한다. 이 특정 조건을 모든 스크러버 상관식에 일반화하지 않는다. 구현 검증에서는 입력 표면장력이 문헌 하한 바로 아래/같음/바로 위인 시험을 별도로 둔다. 모델 비교 결과의 전면적인 독립 재현 연구(특히 팹 HWS): **not found**.

### 3.4 명시적 운전영역과 모순되는 자료는 격리한다

M250.X의 문헌 가스/액체 부하 조건은 §4의 데이터와 연결된다. pre-proof Fig. 2–4는 건식/습식 거동이 다르며, 습식 loading 영역과 flooding 부근에서 차압의 증가 경향이 급격히 변하는 결과를 기술한다. 출처: https://doi.org/10.1016/j.cherd.2020.06.031 ; https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X .

**중요한 원자료 QA 이슈:** Data in Brief Table 1–2는 $\Delta P/Z$의 단위를 mbar/m로 표기하고 예를 들어 2.50을 기록했다. 반면 관련 모델 논문 pre-proof §4.1의 flooding 차압 구배 서술은 약 15 mmH₂O/m이다. 표를 문자 그대로 환산하면 2.50 mbar/m ≈25.5 mmH₂O/m로, 그 서술의 flooding 수치를 넘는다. 시험 조건/측정 경계/출판본 단위 차이 혹은 표기 오류 중 무엇인지는 현재 확인하지 못했다. 두 표기가 같은 압력 측정 경계를 의미한다는 보장도 없다. 어느 쪽이 오기인지 추측하지 않으며, 차압 단위 검증 전에는 절대 Pa 보정/합격 판정을 보류한다. 원출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X . 최종 출판본 해당 그림과 계측 기록을 대조한 정정/확인 자료: **not found**.

권장 범위 검사는 $F_G=u_G\sqrt{\rho_G}$ [Pa^(1/2)], $u_G=Q_G/A$ [m/s], $u_L=Q_L/A$ [m/s], $\rho_G$ [kg/m³]와 패킹별 시험된 온도, 액체 조성 및 분배 조건으로 한다. 다차원 검증 영역을 단순 최솟값/최댓값 상자와 동일시하지 않는다. 범위 이탈 시 not_validated로 반환하고 정상 성능 보장 금지. 실제 제조 시설의 loading/flooding 경계, 막힘의 시간 법칙 및 포트별 차압 상관식: **not found**.

### 3.5 다른 역방향·null 실측 사례

Kempner, Seiler, Bowman (1970), Journal of the Air Pollution Control Association 20(3), 139–143, 도금 배기 HCl에 대한 여섯 상용 장치 비교. 목표 조건은 2500 scfm, HCl 20 mg/m³, 90% 제거. 일부 충전형 장치는 거의 100%였지만 fan-spray형은 부적합 판정이었다. 수직 충전형에서는 제조사 권장 물 유량보다 낮은 유량에서도 높은 효율이 관찰되었고, 특정 시험에서는 가스 유량 증가가 효율 증가와 함께 나타났다. 일정 $K_ca_e$ NTU 모델로 가스 유량의 영향 방향을 고정할 수 없다는 반례이다. 일회통과 용수 조건이며 현대 순환형 팹에 직접 전이 불가. 출처: https://doi.org/10.1080/00022470.1970.10469384 ; https://www.tandfonline.com/doi/pdf/10.1080/00022470.1970.10469384 ; EPA 재수록 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9101X626.TXT .

일정 $C^*=0$에서 $N=K_ca_e AZ/Q_G$라면 $\partial\ln N/\partial\ln Q_G=\partial\ln(K_ca_e)/\partial\ln Q_G-1$이다. 따라서 전달계수가 유량에 따라 충분히 빠르게 증가할 경우 NTU 증가도 가능하다. 이는 수학적 조건이며 해당 실험에서 독립 전달계수 기울기까지 측정했다는 뜻이 아니다.

Roh, Kim, Shin, Lee, Wi, Ahn (2021), 축산시설환경학회지 23(1), 14–20. 물·염기성제·미생물제 그룹의 NH₃ 효율 평균±SD는 18.0±10.0%, 18.0±18.1%, 25.3±14.9% (Table 1); 유의 차이를 확인하지 못했다. 주야 차이의 원인으로 온도에 따른 휘발을 논의했다. 해당 시험에서 세정수 유형만으로 우열을 단정하기 어렵고, 그룹 간 동등성이 증명된 것은 아니다. 본문과 표의 기기 오류 그룹 및 n 표기에 불일치가 있다. 출처: https://www.jaes.or.kr/articles/xml/x40e/ ; https://doi.org/10.11109/JAES.2021.23.1.014 .

Melse, Ogink (2005), Transactions of the ASAE 48(6), 2303–2313: 현장 연구 종합에서 산성 NH₃ 스크러버 효율 40–100%(평균 96%), 생물학적 trickling filter −8~100%(평균 70%)로 보고했다. 특정 산성 세정 프로파일이 높게 작동할 가능성은 인정하되 정상 평균을 모든 시간창의 하한으로 쓰지 않는다. 생물학적 장치에는 미생물 반응 상태가 별도로 필요하며 산성 가스 화학흡수기와 같은 계수를 쓰지 않는다. 출처: https://doi.org/10.13031/2013.20094 ; https://elibrary.asabe.org/abstract.asp?aid=20094&t=2&redir=&redirType= .

## 4. (d) 새 공개 데이터: 반증 재현과 불확도

### 4.1 C103-D-CRIT-01: M250.X SO₂, 농도와 차압 동시 표

원 데이터: D. Flagiello, A. Erto, A. Lancia, F. Di Natale (2020), *Dataset of wet desulphurization scrubbing in a column packed with Mellapak 250.X*, Data in Brief 33, 106383. DOI https://doi.org/10.1016/j.dib.2020.106383 ; 공개 원자료 위치 https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ (Specifications Table, Tables 1–6); 출판사 https://www.sciencedirect.com/science/article/pii/S2352340920312737 .

시험 장치: 지름 0.10 m, 단면 0.00785 m², 충전 깊이 0.892 m의 구조화 금속 패킹. 첫 실험군은 가스 유량 28–40 m³/h, 액체 유량 40–130 L/h, 25°C 및 1 atm의 공급 기준, SO₂ 유입 455–650 ppmv, 액기비 1.00–4.64 L/m³. 전체 데이터는 기체 온도 25–60°C 및 여러 용액 조건을 포함하며, 정상 상태 도달 후 표로 기록되었다. 초 단위 원 로그는 **not found**. 출처: 위 원자료 Specifications Table 및 §1.

다음은 Tables 1–2에서 반증에 필요한 첫 가스속도군의 원자료 숫자 일부를 재배열한 것이다. 차압은 단위가 의심되더라도 원문 표기 그대로 옮겼다.

| Table/세정액 | 입구 pH | L/G [L/m³] | SO₂ 입구 [ppmv] | 출구 [ppmv] | 원문 효율 [%] | 원문 ΔP/Z [mbar/m] | 출구 pH |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 / 산성 증류수 | 3.00 | 1.42 | 513 | 429 | 16.37 | 2.50 | 2.68 |
| 1 / 산성 증류수 | 3.00 | 2.50 | 513 | 376 | 26.71 | 2.67 | 2.69 |
| 1 / 산성 증류수 | 3.00 | 3.57 | 513 | 328 | 36.06 | 2.83 | 2.70 |
| 1 / 산성 증류수 | 3.00 | 4.64 | 513 | 287 | 44.05 | 3.00 | 2.80 |
| 2 / 알칼리 첨가 합성 해수 | 9.40 | 1.42 | 493 | 29 | 94.12 | 2.50 | 3.44 |
| 2 / 알칼리 첨가 합성 해수 | 9.40 | 2.50 | 493 | 18 | 96.35 | 2.67 | 5.78 |
| 2 / 알칼리 첨가 합성 해수 | 9.40 | 3.57 | 650 | 12 | 98.15 | 2.83 | 5.95 |
| 2 / 알칼리 첨가 합성 해수 | 9.40 | 4.64 | 650 | 8 | 98.77 | 3.00 | 6.28 |

모든 행 $u_G=1.00$ m/s, 입구 기체/액체 온도 25.0°C. 원자료 첫 행 입구 상대습도는 25.1%/25.0%, 출구 상대습도 26.8%로 제시된다. 원문 효율은 농도비이며 입출구 몰유량 완전 수지는 별도 계산이 필요하다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; https://doi.org/10.1016/j.dib.2020.106383 .

기기 명목 정확도(같은 자료의 Specifications Table):

| 항목 | 계측기 | 보고된 명목 정확도 |
|---|---|---|
| SO₂ 농도 | ABB O2020, 0–5000 ppmv 범위 | ±5 ppmv |
| 기체 차압 | FLUKE Air Flow Meter 922 | ±0.1 mmH₂O(약 ±0.98 Pa로 환산) |
| 기체 온도 | PCE T-390 | ±0.1°C |
| 상대습도 | HOBO UX100–23 | ±0.1% RH (원문 표기) |
| 액체 pH | PCE-228 | ±0.01 pH |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; https://doi.org/10.1016/j.dib.2020.106383 . 명목 정확도는 표준불확도나 신뢰구간과 같지 않다. 농도계의 두 측정 포트 사이 교정 공분산, 반복 측정 SD, 가스·액체 유량계의 완전 불확도 및 원시 센서 타임스탬프, 차압 측정 원시 단위 검증: **not found**.

### 4.2 직접 계산한 반증 및 계수 범위(실측 계수와 구별)

선형 NTU, $C^*=0$, 입출구 유량 동일, 단일 기체 통과를 가정하여 역산한 겉보기 총괄 체적계수:

$$
(K_ca_e)_{\rm app}=-\frac{u_G}{Z}\ln(C_o/C_i)\quad[\mathrm{s}^{-1}].
$$

Table 1의 첫 가스속도군 양끝 행: 약 0.20–0.65 s⁻¹. Table 2의 같은 가스속도군 양끝 행: 약 3.18–4.93 s⁻¹. 숫자는 위 공개 농도와 $u_G,Z$를 대입해 계산한 결과다. 액상 평형 및 반응 효과를 모두 흡수한 겉보기 값이라 직접 측정된 고유 $k_g$, $k_l$ 또는 $a_e$가 아니다. 출처: https://doi.org/10.1016/j.dib.2020.106383 (Tables 1–2).

예를 들어 알칼리 세정액 첫 행의 94.12% 효율을 산성 세정액 첫 행에 이전하면 예측 출구는 $513(1-0.9412)=30.16$ ppmv이고 관측 429 ppmv 대비 오차 $\hat C_o-C_o=-398.84$ ppmv이다. 효율 오차는 +77.75 percentage points. 차압이 같음에도 이런 오차가 발생한다. 이미 공개된 행을 이용한 반례이지 사전 봉인 검증이 아니다.

관련 연구 §4.2, Figs. 5–6은 독립적인 산성/알칼리 조건 시험에서 전달저항을 분리하고 기막/액막 체적 전달계수를 추정했다. 그러나 해당 그림의 개별 수치를 이번 조사에서는 추출·검증하지 못했다. 실험으로 얻은 각 막 계수의 정확한 수치 범위 및 신뢰구간: **not found**. 얻을 수 있는 것은 위 겉보기 범위, 원문의 패킹별 보정 상수, 원 그래프 위치이며 세 가지를 서로 다른 증거 등급으로 관리한다. 출처: https://doi.org/10.1016/j.cherd.2020.06.031 ; https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X .

### 4.3 C103-D-CRIT-02: 반도체 실측 음수 및 0 근처

Chein 등 (2005), Table 3 (p. 652), 대표 NH₃ 짝 농도. 다음 수치는 원문의 비교 행 일부만 옮긴 것이다.

| Bed | 블로다운 후 경과 [h] | NH₃ 입구 [ppb] | 출구 [ppb] | 원문 제거율 [%] |
|---|---:|---:|---:|---:|
| S5 | 1.0 | 11264 | 7997 | 29 |
| S5 | 2.5 | 8569 | 8572 | 0 (반올림) |
| S5 | 7.0 | 14205 | 14915 | −5 |
| S4 | 8.0 | 1725 | 1725 | 0 |
| S5 | 10.0 | 9861 | 10650 | −8 |

원문 각 행 pH 9–10, 순환량 약 50–52 ton/h의 시험이며 블로다운은 채취 전 약 50% 실시했다고 보고했다. 이 숫자는 운전 지침이나 범용 한계가 아니다. 순제거율 음수의 관측과 반올림 0을 구분한다. 출처: https://www.tandfonline.com/doi/pdf/10.1080/10473289.2005.10464644 (Table 3, footnotes); https://doi.org/10.1080/10473289.2005.10464644 .

Table 2의 IC 검출한계(용액 분석)는 F⁻/Cl⁻/NH₄⁺ 각각 11/12/7 ppb, 반복 RSD 5.4/6.1/4.1%로 보고된다. 4회 반복, 지정 분석 농도의 수치이며 30분 채취·추출을 거치는 전체 가스 농도 불확도나 제거율 불확도는 아니다. 동시 차압, 실제 기체 출구 유량, 각 행 완전한 측정 오차, 원 denuder 시계열은 **not found**. 이 데이터는 농도 관측/부호 회귀에 활용할 수 있으나 음수의 크기를 계측 오차와 구별할 독립 질량수지 증거로 과장하지 않는다.

### 4.4 C103-D-CRIT-03: null 결과와 결측 표기

Roh 등 (2021), Table 1에는 물, 염기성제, 미생물제별 입·출구 평균 농도(ppmv)가 각각 21.8±3.4→17.3±2.7, 20.5±2.9→15.5±1.9, 18.0±2.9→13.0±1.5로 보고되어 있다. 전기화학식 NH₃/CR-200 센서, 표준가스 교정, 입출구 동시간 채취의 조건을 논문 Methods에서 확인했다. SD는 일별 변동을 포함한 통계량이지 계측기 정확도라고 해석하지 않는다. 표에는 water(n=9), basic(n=9), microorganism(n=5)가 표시되나 인접 본문은 염기성제의 기기 오류로 n=5라 서술한다. 원자료 및 저자 확인 전 그룹별 n 관련 추론 보류. 차압과 팬 kW, 전체 센서 불확도 및 개별 측정 이력 **not found**. 출처: https://www.jaes.or.kr/articles/xml/x40e/ ; https://doi.org/10.11109/JAES.2021.23.1.014 .

### 4.5 자료의 채택 범위

| 데이터 | 실제 농도 쌍 | 실제 차압 | 계측 정보 | 시간 이력 | 판정 |
|---|---|---|---|---|---|
| D-CRIT-01 M250.X | 정상상태 행별 | 행별 표; 단위 확인 이슈 | 명목 기기 정확도 | not found | 농도·화학 대리 검증 우선, 차압 절대값은 단위 QA 후 |
| D-CRIT-02 반도체 | 30분 시료, 일부 행 | not found | 분석기 RSD/LOD | 샘플 경과 일부만 | 부호·저농도 반증 |
| D-CRIT-03 국내 NH₃ | 그룹 평균 | not found | 기종·교정, SD | 원로그 not found | 저성능/null 결과, 모델 검증 보류 |

출처: https://doi.org/10.1016/j.dib.2020.106383 ; https://doi.org/10.1080/10473289.2005.10464644 ; https://doi.org/10.11109/JAES.2021.23.1.014 .

실제 팹에서 동시에 계측한 입출구 질량유량, 탱크 중화 용량, 충전층 차압, 팬 입력 전력, 분기 서비스, 완전한 계측 불확도 및 시계열이 모두 있는 공개 데이터: **not found**. 따라서 시설 통합 모델 독립 실증을 완료하지 못했다.

## 5. (e) 실패를 잡기 위한 held-out 검증 설계

### 5.1 논문에 존재하는 분리 검증과 우리가 아직 수행하지 않은 검증

Flagiello 등 모델 연구는 Set A(수력), Set B(전달계수), Set C(새 액체·부하 조건의 SO₂ 흡수)로 분리했다. 이 구조는 재보정과 검증을 구분하는 참고 사례다. 다만 같은 팀·같은 장치이고, Set C에서 실측 차압을 시뮬레이션에 입력했으므로 팬과 수력의 독립 동시 검증이 아니다. 출처: https://doi.org/10.1016/j.cherd.2020.06.031 ; 공개 pre-proof §1 및 §4.3 https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X .

공개 표 일부를 이미 열람했으므로 §4.2의 계산을 blind hold-out이라 부르지 않는다. 다른 독립 담당자가 기존 열람행과 별도로 출력이 봉인된 데이터 세트를 준비해야 한다. 공개 D-CRIT-01의 아직 모델 구축에 사용하지 않은 액체/온도/가스부하 블록은 정상상태 외부 검증 후보로 사용 가능하지만, 모델 선택에 이미 활용했다면 그 블록을 제외한다. 원문 논문과 이미 보정한 모델 사이 데이터 계보가 겹치는지도 검사한다. 진정한 동적 held-out 실측 이력: **not found**.

### 5.2 제안하는 검증 케이스 C103-H-CRIT-01 (실측 재생용 사전 등록안)

아래는 순수 시뮬레이터 검증 및 승인된 과거 로그 재생을 위한 **가상 입력 역사**이다. 실제 유해 물질 시험이나 용량 고갈 실험을 요청하는 지침이 아니다. 안전 운영은 설비 담당자의 별도 승인 절차에 따른다. 파일럿 기준 유량/농도는 D-CRIT-01의 보고 범위에서 선택했으며 동적 측정 결과는 없다.

| 구간 [s] | $Q_G$ [m³/h] | $Q_L$ [L/h] | 입구 농도 [ppmv] | 전달되는 상태/메타데이터 |
|---|---:|---:|---:|---|
| 0–600 | 28 | 70 | 500 | 초기 액상 조성, 온도, 부피, 중화 당량 |
| 600–1200 | 32 | 70 | 500 | 동일 세정액, 실제 유량 관측 |
| 1200–1800 | 32 | 100 | 500 | 액체 공급 변화, 실제 계측된 화학 상태 |
| 1800–2400 | 28 | 100 | 600 | 혼합/부하 변화 |
| 2400–3000 | 28 | 70 | 500 | 회복 구간 |

기하 조건은 D-CRIT-01의 0.1 m 지름 및 0.892 m 층, 유량·농도 범위 출처 https://doi.org/10.1016/j.dib.2020.106383 ; 시간 스케줄 자체는 제안이다. 실제 검증은 목표값이 아닌 보존된 입력 로그를 사용한다. 각 구간에서 가스 입출구 온도·압력·수분, 약품과 보충·배수, 액체 적정 및 센서 상태를 독립 측정한다. 초기 화학 상태가 기록되지 않은 경우 재생 불가로 판정한다. 물질전달은 독립 시험으로 고정한 계수만 사용하고 출력으로 재조정하지 않는다.

두 단계 분리:
1. **강제 유량 검증**: 실제 $Q_G,Q_L$를 모델 입력으로 사용하고 $C_o$, 액상 상태, $\Delta p_{\rm scrub}$를 예측한다. 이 결과로 팬의 유량 예측을 검증했다는 주장 금지.
2. **결합 운전점 검증**: 팬 회전수, 분기 댐퍼, 경계압, 액체 상태와 수요를 입력으로 사용하고 $Q_i,Q_f,\Delta p,P_{\rm elec}$를 모두 예측한다. 실측 유량은 출력 검증에만 사용한다. 장치와 시설 경계를 각각 합격시켜야 한다.

대립 가설:
- M0: 상수 효율 + 단일 차압 곡선.
- M1: 총론 NTU + 액체 상태 + 독립 수력 모델.
- M2: M1에 우회/가용 용량 및 설치 팬 효과를 조건부 추가.
- 목적: M2가 복잡하다는 이유만으로 채택하지 않는다. 동일 봉인 데이터에서 M1/M0보다 실질적으로 작은 오차와 비물리적 결과 감소가 확인되는지 비교한다. 불확도로 차이를 구분하지 못하면 더 복잡한 모델 채택 보류.

### 5.3 관측 연산자와 오차

$z_j$는 지정 계측창의 관측값, $\hat z_j$는 그 계측창을 재현한 예측. 샘플 유량 $q_{\rm sample}$ [m³/s]가 가변인 경우 농도는

$$
\hat C_W=\frac{\sum_{k\in W}q_{{\rm sample},k}\hat C_k\Delta t_k}{\sum_{k\in W}q_{{\rm sample},k}\Delta t_k}.
$$

이는 유량가중 채취의 단순 모델(제안)이며 실제 센서 반응과 샘플 수송 지연은 독립 계측으로 확인한다. 구간 간 통합 배출은 샘플 유량 대신 공정 배기 실제 몰유량을 사용한다. 30분 denuder 결과를 30초 순간값과 직접 비교하지 않는다. Chein 등 시험법 근거: https://doi.org/10.1080/10473289.2005.10464644 .

$$
e_{z,j}=\hat z_j-z_j,\quad
\mathrm{MAE}_z=\frac{1}{n}\sum_j|e_{z,j}|,\quad
\mathrm{RMSE}_z=\sqrt{\frac1n\sum_j e_{z,j}^2},\quad
\mathrm{Bias}_z=\frac1n\sum_j e_{z,j}.
$$

$n$은 사전에 정한 비교 가능한 측정창 수. $e$, MAE, RMSE, Bias 단위는 각각 $z$와 동일하다. 평균을 계산할 수 있어도 과도구간의 최대오차와 기체 제거 부호를 별도 평가한다.

| 관측량 | 오차 단위 | 방어할 오류 |
|---|---|---|
| 출구 농도 | ppmv 또는 mol/m³ | 낮은 농도에서 0 강제 |
| 배출량 적산 | mol, kg | 희석으로 인한 제거율 과대 |
| 제거율 | percentage points | 상대오차 및 분모 0 문제 |
| 차압 | Pa (원래 측정 탭 기준) | 단위 오류, loading 외삽 |
| 분기/시설 유량 | m³/s | 국소 서비스 미충족 |
| 팬 전력/에너지 | W, kWh | 정속·정유량 혼동 및 중복 적산 |
| 액상 pH/당량 | pH, mol-eq | 용량 고갈 누락 |

출구가 검출하한 미만이면 구간 관측으로 저장한다. 예를 들어 $0\le C<L$ [ppmv]이면 $\max(0,\hat C-L,-\hat C)$를 구간 위반량으로 보고할 수 있다(제안). $L$은 개별 시험에서 확인한 가스 농도 검출한계이며 IC 추출액 검출한계와 다르다. 검출하한 미만 자료를 숫자 0으로 바꿔 로그계수를 역산하지 않는다.

### 5.4 허용오차는 결과 열람 전에 선택한다

NIST TN 1297의 측정 불확도 전파 원칙: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . ASME V&V20의 사용점에 맞춘 검증 개념: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 아래 규칙은 자체 제안이며 표준이 강제하는 합격 수치는 아니다.

$$
u_{\rm val,z}^2=u_{\rm obs,z}^2+u_{\rm input,z}^2+u_{\rm num,z}^2
$$

독립 가정일 때만 적용. 공분산이 있으면 교차항을 반영한다. $u$ [해당 관측량 단위]는 표준불확도이며 $U=k u_{\rm val,z}$ [동일 단위]는 사전 계약의 포함인자 $k$ [무차원]를 적용한 확장불확도다. 모델 구조 오차를 불확도 항에 임의로 합산해 합격시켜서는 안 된다.

의사결정 허용오차 $\delta_z$를 다음 절차로 정한다.
- 공정/환경 의사결정에서 구별해야 하는 배출 차이와 국소 배기량 최소 마진을 책임자가 정한다. 허용 오차를 문헌에서 임의 복사하지 않는다.
- 비용 비교에 필요한 kWh 최소 차이를 정하고 팬 전력·에너지의 허용오차를 설정한다.
- 계측법의 확장불확도와 수치 수렴 오차가 이 허용치보다 충분히 작은지 사전에 확인한다. 불가능하면 합격 범위를 넓히지 말고 계측을 개선하거나 판정 보류한다.
- 모델 버전, 데이터 분할 해시, 시간간격, 관측창, 임계치, 결측처리, 주요 판정항목, 하위그룹과 제외 규칙을 출력 열람 전에 고정한다.

보수적 규칙:

$$
|e_z|+U\le \delta_z \Rightarrow PASS,\qquad
|e_z|-U>\delta_z \Rightarrow FAIL.
$$

그 외 INCONCLUSIVE. 농도 한계·유량 하한 등 한쪽 방향 위험은 별도 단측 규칙을 사전 정의한다. 실제 프로젝트의 $\delta_z$, 팬 전력 오차 허용치, 법적 운전 마진: **not found**. 임의 수치로 합격을 선언하지 않는다.

D-CRIT-01의 ±5 ppmv를 두 측정값의 절대 오차 한계로 간주한다는 **조건부** 가정을 예로 들면, $C_i>5$일 때 농도비 효율의 가능한 범위는

$$
1-\frac{C_o+5}{C_i-5}\le \eta_c \le 1-\frac{\max(0,C_o-5)}{C_i+5}.
$$

Table 2 마지막 행 650→8 ppmv의 경우 약 97.98–99.54%이다. 농도계 명목 정확도를 사용한 단순 worst-case 예이며, 통계적 신뢰구간이나 전체 계측 불확도는 아니다. 출력 8 ppmv에 대한 ±5 ppmv는 상대적으로 큰 오차다. 원자료: https://doi.org/10.1016/j.dib.2020.106383 . 이 사례로부터 제거율 99%의 소수점 둘째자리까지 정확하다고 주장하지 않는다.

**실행 결과:** 공개 자료 숫자로 산출한 반증 산술 외에 실제 모델 실행, 독립 블라인드 검증, RMSE, 팬 입력 전력 오차, 동적 재현 및 검증 PASS는 **not found**.

## 6. 공통 물리 엔진에서 바꿀 구현 판정

기존 총론의 모델을 유지하되 다음 상태/계약을 추가한다. 본 절은 구현 제안이다.

| 레이어 | 오류를 드러내는 필수 기록 |
|---|---|
| process demand | demanded_flow, delivered_flow, capture_fraction 또는 unknown, 미포집 몰수 |
| contact model | packing_id, valid_domain, 독립 wetting/bypass 근거, $K_ca_e$ 근거 및 추정 여부 |
| liquid inventory | 종별 용존량, 가용 화학 당량, 반응생성물, 액상 공급/배출, 시간 상태 |
| hydraulics | dry/wet separate curve, loading/flooding/blocked flags, pressure_tap_id, unit_verified |
| installed fan | speed/control_mode, fan total pressure, system_effect flag, electrical meter, uncertainty |
| observation | sample time window, sensor delay, wet/dry basis, detection limit, censoring, uncertainty_kind |
| evidence | source URL, 정확한 표/그림, 원문 버전 및 정오표, measured/fitted/assumed/derived, 독립 검증 여부 |

필수 회귀시험:
- 같은 $Q_G,Q_L,\Delta p$인데 액상 상태가 다른 두 행의 출구 농도 차이가 유지되는지 검사.
- $C^*>C_i$에 대해 순탈착 부호를 보존하는지 검사.
- 용량 고갈 시 무한 반응흡수가 계속되지 않는지 검사. 미검증 화학 분기에서는 정상 효율 표시 금지.
- 정상 pH 신호와 용량 상태를 독립 변경하는 가상 식별시험.
- 고정 속도와 유량 유지 조건을 분리해 동일 저항 증가의 서비스 및 전력 방향 비교.
- 실제 데이터 단위가 확인되지 않으면 Pa 차압 모델 PASS 금지.
- 저장·복원 시 약품 상태, 분배/오염 상태, 관측 창, 제어기 상태와 시설 적산량 포함.
- 정상/오염/과도 구간 분리 회귀; 상태를 모르는 경우 unknown으로 남김. 실패 사례를 정상 평균으로 희석 금지.
- $Q_G=0$ 또는 $C_i=0$에서 분모 방어, 질량수지 잔차 기록.
- 유량을 입력으로 사용한 시험과 유량 자체를 예측하는 시험을 서로 다른 검증 단계로 기록.
- 시간간격 $\Delta t,\Delta t/2,\Delta t/4$의 수치 수렴을 확인하고, 물리 상태의 음수 clip 대신 수지 보존 적분 사용.
- 평형 재방출이 발생할 경우 액체에서 빠진 몰수와 가스 배출 증가를 대조. 화학 반응생성물까지 별도 보존.

이 테스트들의 물리 및 계측 근거는 위 연구들이다. 고장 발생률, 실제 fouling 시간상수, HWS 동적 계수, 설치 팬의 정량적 저하 지도, 검증된 위험물 비정상 반응률은 **not found**. 시뮬레이터에 임의 고장 계수를 넣을 수는 있어도 독립 물리 근거로 승격하지 않는다.

## 7. 조사 범위 및 한계

기존 보고서의 출처를 대조한 뒤 반도체 저농도 현장시험, 한국어 현장 null 결과, 상관식 정오표, 구조화 패킹 계수·수력 비교 연구, 공개 FGD 데이터, OSHA 및 AMCA 자료를 중심으로 조사했다. 원문 Chein 2005 및 Kempner 1970 PDF 본문 텍스트는 열람했으나 스크린샷 요청은 cache miss로 실패했다. 따라서 그림의 좌표를 임의 디지타이즈하지 않고 본문 설명과 식별 가능한 표 수치만 사용했다. Data in Brief 공개 표는 PMC 검색 색인에서 Tables 1–2의 행과 Specifications Table을 확인했다. PMC 직접 열기는 CAPTCHA, 출판사 열기는 403이어서 전체 파일을 다운로드·검산하지 못했다. 모델 논문 출판사 초록과 공개 pre-proof를 함께 이용했으며 출판 확정본의 계수표/그림은 직접 검증하지 못했다. ACS 및 Wiley 원문 접근 제한 때문에 Piché와 Hanley–Chen의 세부 내용은 출판사 색인/초록/정오표 검색 결과에 한정했다. CSB 자료는 공식 조사문서의 공개 발췌를 활용했다. 모든 계수의 독립 측정, 반도체 원로그 및 팬 동시 전력, 대규모 타 시설 재현은 **not found**.

명시적 선택: 반증 능력이 높은 SO₂ 파일럿 자료를 새로운 데이터 후보로 선택했지만 반도체 팹으로의 계수 전이를 거부했다. 문헌 단위 불일치 가능성을 해소하지 못해 절대 차압 채택을 보류했다. 정량 예시는 공개 행을 열람한 뒤 수행한 산술 비교 또는 가상 입력이므로 blind validation으로 부르지 않았다. 실험이나 제조 시설 조작은 수행하지 않았다.

## 8. 권고–출처 대응표 (이 시각으로 바뀌는 점)

| ID | 우리 사례에서 바꿀 것 | 근거 URL |
|---|---|---|
| CR01 | 굴뚝 제거율과 국소 포집/전달 서비스 분리, 공정 미포집량 별도 상태 | https://www.osha.gov/otm/section-3-health-hazards/chapter-3 |
| CR02 | 차압 단독 제거율 공식 거부, 액상 화학 상태와 전달 독립화 | https://doi.org/10.1016/j.dib.2020.106383 |
| CR03 | 저농도 효율 고정 및 음수 clip 금지, 부호 있는 수지와 관측 오차 구분 | https://doi.org/10.1080/10473289.2005.10464644 |
| CR04 | 약품 종류에 무조건 효율 증가를 부여하지 않고 null 결과 보존 | https://doi.org/10.11109/JAES.2021.23.1.014 |
| CR05 | 공용 액체 가용 용량과 미검증 비정상 상태를 분리하고 안전성 보장 금지 | https://www.csb.gov/assets/1/20/dpc2-_final.pdf |
| CR06 | 패킹별로 전달·압력 상관식을 검증; 높은 R²만으로 채택 금지 | https://doi.org/10.1021/es011099s ; https://doi.org/10.1016/j.cherd.2020.06.031 |
| CR07 | 문헌 구현의 조건 분기와 정오표에 대한 단위/경계 회귀 테스트 | https://doi.org/10.1002/aic.13827 |
| CR08 | 원자료 차압 단위·측정 경계 확인 전 절대 Pa 검증 보류 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X |
| CR09 | 물/가스 증가가 항상 효율 향상·저하를 의미하지 않음; 장치 프로파일별 검증 | https://doi.org/10.1080/00022470.1970.10469384 ; https://doi.org/10.1080/10473289.2005.10464644 |
| CR10 | 설치 팬 곡선, 제어 모드, 국소 유량, 실제 전력 동시 판정 | https://www.amca.org/educate/articles-and-technical-papers/amca-inmotion-articles/mitigating-system-effect-to-optimize-fan-performance-efficiency.html ; https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf |
| CR11 | 독립 전달 보정 및 봉인된 정상/과도 검증, 수력 실측 입력 시험을 팬 검증으로 오인 금지 | https://doi.org/10.1016/j.cherd.2020.06.031 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| CR12 | 계측 정확도/SD/LOD 구분, 허용오차 사전 등록 및 판단 보류 규칙 | https://doi.org/10.1016/j.dib.2020.106383 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
