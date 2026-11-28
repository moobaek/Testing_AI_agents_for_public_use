---
id: C105-webgpt-critic
question_id: C105
domain: environment-energy
source: webgpt-critic
title: 공장 맵의 공조 에너지와 청정도 절충
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 공조·오염·원가·수율 패널의 공동 평가
---
# C105 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C105 반대 증거 연구 보고서 — 풍량을 낮춰도 팬 에너지가 줄지 않거나 청정 서비스가 무너지는 조건

조사일: 2026-11-29  
대상: 제조 시뮬레이터의 국소 공정 환경, FFU(fan-filter unit), 재순환·외기·배기 공유 설비  
관점: 회의적 검증, 음성·무효 결과, 숨은 가정, 잘못된 전이, 반증 가능성  
선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C105/webgpt.md

## 0. 요약 — 권고 모델의 채택보다 반증을 먼저 설계해야 한다

선행 보고서(읽기 완료, 당시 blob SHA 2958baff7a8c1583c66a7227a390bf09a360a161)는 풍량-팬 곡선-필터 압력손실-효율-입경별 농도를 결합하는 모델과 Loomans 등(2020)의 동일 4 ACH, 다른 방 차압 사례를 이미 상세히 분석했다. 이 보고서는 그 계산을 반복하지 않는다. 새로 확인한 반대 근거를 통해 다음 다섯 주장을 시험 대상으로 삼는다.

| 흔히 암묵적으로 채택하는 주장 | 반대 증거 또는 논리적 반례 | C105 판정 |
|---|---|---|
| 풍량 저감만큼 팬 전력이 계속 감소한다 | Shim, Song, Wang(2014)의 저부하 분석에서 최소 풍량비 30%→10%의 추가 절감이 유의하지 않음; Tian 등(2019)의 축류팬 시험에서 상사 예측과 경험 곡선의 공기동력 편차 최대 48% | 일정 효율 세제곱 외삽 기각. 절감 포화 및 반전 시험 필요. https://doi.org/10.1016/j.buildenv.2013.11.003 ; https://doi.org/10.1080/25726668.2019.1631623 |
| 같은 ACH이면 같은 입자 제거 서비스를 제공한다 | Li 등(2024)의 환류구 배치 실험/CFD; Nikoopayan Tak 등(2023)의 작업자·추가 여과 조건 실험 | 풍량 하나로 청정도 예측 금지. https://doi.org/10.1371/journal.pone.0296803 ; https://doi.org/10.1080/09613218.2022.2160299 |
| 필터가 오래될수록 차압이 단조 증가하며 효율은 유지된다 | Godoy와 Thomas(2020)는 습한 공기 노출로 그을음 부하 필터의 차압 감소를 관측; Payet 등(1992)은 액적 로딩 중 입자 투과율 증가 관측 | 필터 저항과 포집효율 분리. https://doi.org/10.1080/02786826.2020.1726278 ; https://doi.org/10.1016/0021-8502(92)90039-X |
| 입자센서가 낮게 읽으면 제품 보호도 확보된다 | 샘플 유로 손실, 국소 오염, 웨이퍼 표면 전하에 따른 침착의 독립성 | 계측 모델과 국소 노출·표면 침착 검증 분리. https://doi.org/10.5194/amt-2-479-2009 ; https://doi.org/10.18948/shase.13.37_21 |
| 공개 실험에 맞춘 시뮬레이션이 실제 시설에서도 독립 검증되었다 | 공개 농도 실험 XLSX는 있지만, 동일 운전 구간의 팬 유효전력·필터 자체 차압·입경별 방 농도 동시 원시자료는 not found | 부품별 검증과 통합 물리 검증을 분리. https://doi.org/10.1371/journal.pone.0296803 ; https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf |

**결론:** 팬 상사법칙 자체가 틀렸다는 것이 아니다. 상사조건을 만족하지 않는 장치·제어·오염 조건에 상사식을 전이하는 것이 문제다. 또한 전력을 정확히 예측하더라도 실제 제품 보호가 무너지는 풍량을 추천했다면 C105의 사용 목적에서는 실패다. 현재 공개 증거로는 독립적인 완전 통합 검증을 승인할 수 없다. 실제 공정 적용 전에는 시험 대상 팬/필터/설치 상태에서 측정한 전력 지도, 압력 경계, 입경·위치별 제거 성능을 함께 확인해야 한다. 이 마지막 판단은 본 보고서의 채택 제안이다.

## 1. 범위와 근거의 성격

### 1.1 가정

- 특정 제조사의 FFU, 청정등급, 팬 전력계 경계, 필터 매체, 공정 배기량 및 실제 운영 데이터는 제공되지 않았다. 여기서 제시하는 임계치와 계산 사례는 현장 설정 명령이 아니다.
- 정상상태 저속 공기의 팬 전력 계산을 출발점으로 삼되, 실제 팬 명령과 송풍량, 공급 계통의 정압과 필터 자체 차압, 회수 유량, 국소 오염원 및 입자계수의 측정 오차를 구분한다.
- 반도체 전공정뿐 아니라 다른 제조업에 쓰이는 공통 모델을 목표로 하므로 생물학적 클린룸, 상업용 VAV, 광산 축류팬 자료도 **실패 메커니즘의 존재 증명**에 한해 사용한다. 해당 설비의 계수를 반도체 FFU에 복사하지 않는다.
- 선행 보고서의 출처 목록을 확인하고 기존 Loomans/Faulkner/Xu-Wang 사례의 재서술을 최소화했다. 표준 경계 확인상 필요한 출처만 예외적으로 중복한다.

### 1.2 근거 등급과 실제 검색 범위

| 표기 | 뜻 |
|---|---|
| 확립 | 보존식, 차원 관계, 표준·공식 모델 문서에서 확인한 정의/조건 |
| 실측 반례 | 실제 계측에서 관측한, 단순 가정을 부정하는 결과 |
| 제한적 실측+모델 | 실험 자료가 있으나 특정 숫자는 회귀·CFD·시뮬레이션 결과인 경우 |
| 음성/무효 결과 | 비교 방법의 효과가 없거나 작다고 보고했을 때. 통계적 동등성 입증과는 다름 |
| 관행/규정 | 해당 적용 대상의 설계 또는 감시 지침. 범용 실측 계수 아님 |
| 제안/해석 | C105에 추가할 방정식·시험계약·반례. 실제 현장 측정과 구분 |
| not found | 이번 조사로 찾거나 확인하지 못함. 존재하지 않는다는 주장 아님 |

일반 웹 검색에서 cleanroom air quality filtration reduced flow, return outlet particle concentration, fan affinity law overestimate, VAV minimum flow power plateau, HEPA liquid/solid aerosol loading humidity, wafer deposition electrostatic force, aerosol sampling tubing losses, cleanroom fan particle pressure drop open dataset 및 관련 DOI/기관 저장소를 검색했다. PLOS ONE 원문, LBNL 자료 카탈로그, 대학 저장소 초록, Sage 출판사 서지/초록, EU Commission 공식 지침, ENRIS 2025 발표집 텍스트를 확인했다. 일부 Elsevier 및 Taylor & Francis 원문 열기는 접근 제한/캐시 오류로 실패했으므로 초록이나 확인 가능한 본문 발췌 이상의 검증을 주장하지 않는다. ENRIS 발표집과 EU GMP PDF 페이지 이미지 조회도 시도했으나 캐시 오류가 발생해 텍스트만 근거로 사용했다. 보조 XLSX는 논문상 존재를 확인했지만 실제 파일 내부 열과 모든 단위를 독립 확인하지 못했다.

## 2. (a) 의사결정의 정의에서 생기는 실패

### 2.1 명령과 전달 서비스의 구별

제안 관측 단위는 (실제 물리 팬 또는 동일 계측 경계의 팬 그룹, 청정 구역 및 중요 작업 위치, 제어 결정 시각, 유량 제어 모드, 필터 이력, 생산 상태, 평가 구간)이다. 하나의 결정은 이전 설정을 유지하는 반사실 B와 새로운 설정을 적용하는 A의 비교다. 공급·회수·배기·외기 팬이 공유되는 경우 독립 팬별 차분을 한 번만 집계한다.

같은 Q_set(명령)이 같은 Q(실제 유량)를 보장하지 않는다. 압력 제어·변동 시스템 저항에 따라 팬 운전점이 바뀌기 때문이다. Sherman과 Wray(2010), LBNL-3542E, 그리고 ASHRAE Handbook(2025), Fundamentals, Ch.19는 필터·코일의 선형 성분 및 정압 제어 때문에 단일 제곱 저항 곡선이 충분하지 않음을 설명한다. https://eta.lbl.gov/publications/parametric-system-curves-correlations ; https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch19/F25_Ch19_si.aspx

| 변수 | 단위 | 결정 시점에 알고 있는 값과 실제 평가값을 분리하는 이유 |
|---|---|---|
| Q_set, Q | m³/s | 명령/실제 송풍량. 측정 실패 시 실제량을 명령으로 덮어쓰지 않음 |
| n, u_VFD, m | rpm, 무차원, 대수 | 속도, 인버터 명령, 가동 팬 대수의 차이 및 단속 운전 |
| Δp_fan, Δp_filter, Δp_room | Pa | 팬 압력 상승, 필터 매체 전후 차압, 방 사이 차압 |
| Q_leak, Q_rec, Q_oa, Q_ex | m³/s | 누설·재순환·외기·배기의 서로 다른 경계 |
| P_el | W | 실제 유효전력, 전류나 명판 정격이 아님 |
| x_occ, x_process, x_exposed | 상태/0·1 | 사람 재실, 생산 가동, 제품 노출은 서로 다른 상태 |
| y_i,b, v_s | 개, m³ | 센서 원시 카운트, 시료 체적 |
| C_i,b, G_b | 개/m³, 개/s | 위치 i와 입경 구간 b의 실제 농도, 발생률 |
| L_f, H_f | kg, 이력 상태 | 필터 질량 부하(알 수 있으면), 매체·습윤·입자종류·교체 등 이력 |
| t_obs, t_available | s | 관측 시각과 제어기가 실제 읽을 수 있게 된 시각 |

측정 범위의 근거: Xu, LBNL의 *Standard Methods of Characterizing Performance of Fan Filter Units, Version 3.0* (2007년 무렵 공개 보고서)은 유효전력·유량·유닛 양단 압력의 실험실 특성화를 다루며 설치 상태 자동 인증을 뜻하지 않는다. https://escholarship.org/uc/item/51t8r332 ; IEST-RP-CC036 공식 소개 https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036

### 2.2 의사결정 정보의 누설 및 선택편향

제안: 결정 시점 t에 사용 가능한 것은 t_available ≤ t인 값, 현재 승인한 장비 지도와 사전에 알려진 생산 계획뿐이다. 실제 미래 입자 피크·필터 교체·사람 이동은 예측 또는 확률 입력으로 취급한다. 나중에 확인된 오염의 원인이나 다음 구간 농도로 앞선 Q_set을 결정하면 실제로 불가능한 예측기가 된다.

특히 정상 운전 데이터에서 풍량과 입자 농도의 양의 상관이 관측되어도 팬이 입자를 발생시킨다는 인과 결론이 아니다. 입자 검출에 반응하여 풍량을 올리는 정책 자체가 역인과를 만들 수 있다. 반대로 무재실 구간만 풍량을 낮춘 관측 비교는 동시에 오염원도 줄어드는 교란을 가진다. 이 두 가지는 다음 구조식으로 설명되는 논리적 반례다.

$$
Q_t=\pi(y_{\leq t},x_t),\qquad
C_{t+1}=f(C_t,Q_t,G_t,Q_{\mathrm{leak},t},H_t)
$$

π는 제어정책, f는 물리 상태 전이, G는 실제 입자 발생률이다. 제안: 같은 외생 발생 이벤트, 같은 출발 농도·필터 상태에서 A/B를 비교한다. 실제 현장에서는 제어 조건을 교차 배치하고 생산 활동·외기 상태·필터 조건을 기록해야 한다. 이러한 설계가 중요한 근거는 사람·이동·여과 조건에 따라 입자 제거 효과가 달라진 실험이다. https://doi.org/10.1080/09613218.2022.2160299 ; https://doi.org/10.1016/j.buildenv.2022.109777

## 3. (b) 팬 전력 모델이 실패하는 조건

### 3.1 세제곱 법칙의 숨은 조건과 반전 조건

같은 장치·밀도·상사 운전점에서 회전수비 r_n에 대한 유량·압력·축동력 관계는 r_n, r_n², r_n³이다. 축동력에서 전기입력으로 넘어가려면 구동계 효율 변화까지 반영해야 한다. 근거: AMCA Publication 201-23, *Fans and Systems*, https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf ; ASHRAE Handbook 2025, https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch19/F25_Ch19_si.aspx

이를 부정하는 것이 아니라 실제 저항과 효율을 살펴보면, 아래 식(본 보고서의 단순화)이 왜 세제곱의 전역 적용을 깨뜨리는지 알 수 있다.

$$
\Delta p_{\rm sys}(Q)=p_s+aQ+bQ^2,\qquad
P_{\rm el}(Q)=P_{\rm aux}+\frac{Q(p_s+aQ+bQ^2)}{\eta(Q)}
$$

- Q: 팬 경계의 실제 유량(m³/s).
- p_s: 해당 시스템 경로의 고정 압력 성분(Pa); 방 차압을 무조건 가산하는 것이 아니다.
- a: 해당 로딩/댐퍼 모드에서의 선형 저항 계수(Pa/(m³/s)).
- b: 제곱 저항 계수(Pa/(m³/s)²).
- η: 팬·벨트(있을 때)·모터·VFD의 결합 효율(무차원).
- P_aux: 별도 보조부하(W), η에 이미 포함된 손실의 중복 추가 금지.
- P_el: 전력계 경계에서의 유효전력(W).

일정 η, P_aux=0이라는 제한 아래, 유량이 줄 때 압력항의 선형·제곱 성분 비율에 따라 전력의 유효 지수도 달라진다.

$$
n_{\rm eff}=\frac{d\ln(P_{\rm el}-P_{\rm aux})}{d\ln Q}
=1+\frac{aQ+2bQ^2}{p_s+aQ+bQ^2}
-\frac{d\ln\eta}{d\ln Q}
$$

p_s,a,b가 모두 비음수가 아니고 일정 효율이라면 유효 지수는 1~3 범위다(이 식으로부터의 수학적 귀결이며 실측 범위가 아님). 효율이 저속에서 나빠지거나 보조부하가 지배적이거나 압력 제어 방식이 바뀌면 이 범위도 보장되지 않는다. 이 모형은 전체 유로의 압력 평형을 대체하는 범용 공식이 아니다. 특히 Sherman-Wray의 실제 제안 모델에는 누설 및 댐퍼 상태도 들어간다. https://eta.lbl.gov/publications/parametric-system-curves-correlations

같은 보조부하, 동일 필터 상태에서 두 점의 유효전력을 비교하면,

$$
P_2-P_{\rm aux}\ge P_1-P_{\rm aux}
\quad\Longleftrightarrow\quad
\frac{\eta_2}{\eta_1}\le
\frac{Q_2\Delta p_2}{Q_1\Delta p_1}.
$$

따라서 Q_2<Q_1이라도 효율비가 우변 이하이면 절감이 사라지거나 역전된다. 이것은 가정된 전력식의 대수적 반증 조건이며 현장 반전 발생률은 not found. 실제 부분부하 손실의 필요성은 EnergyPlus Engineering Reference의 Component Fan Model 및 Shim 등 연구가 뒷받침한다. https://bigladdersoftware.com/epx/docs/9-2/engineering-reference/air-system-fans.html ; https://doi.org/10.1016/j.buildenv.2013.11.003

### 3.2 직접적인 음성 결과: 더 낮은 최소 풍량이 더 큰 절감으로 이어지지 않음

Gyujin Shim, Li Song, Gang Wang(2014), *Comparison of different fan control strategies on a variable air volume systems through simulations and experiments*, Building and Environment 72, 212–222. DOI https://doi.org/10.1016/j.buildenv.2013.11.003 ; 대학 저장소 https://scholarship.miami.edu/esploro/outputs/journalArticle/Comparison-of-different-fan-control-strategies/991031614752702976

저자들은 고정 덕트 정압, 총 유량에 의한 정압 재설정, 최대 구역 요구량에 따른 정압 재설정 세 제어 방식을 모델·실험으로 비교했다. 모의 결과에서는 중간 수준의 구역 부하 다양성에서 정압 재설정의 큰 전력 절감 가능성을 보고했다. 그러나 최소 풍량비를 30%에서 10%까지 낮추는 추가 변경에는 의미 있는 추가 절감이 없었다고 보고했으며, 저부하 팬·모터·인버터 손실을 이유로 제시했다.

**해석 제한:** 이 숫자는 논문 초록에 명시된 모델 분석 결과다. 반도체 FFU 현장 전기계량의 30%/10% 비교로 읽으면 안 된다. 유의성 검정 통계량, 실험 원시전력 행, 동일 청정도 조건에서의 추가 절감 신뢰구간은 not found. 무효 결과가 곧 통계적 동등성 증명인 것도 아니다. 하지만 시뮬레이터의 저속 구간에서 일정 η 및 무한 절감 가능성을 보장하는 것은 부적절함을 보여준다.

### 3.3 상사법칙의 실측 이탈: 축류팬에서는 저주파일수록 커진 오차

Feng Tian, Hai-qiao Wang, Shi-qiang Chen, Zhu-long Zhu(2019), *Energy efficiency overestimated by classic affinity laws: relation between volumetric flow rate and static pressure of an axial mine fan adjusted by a variable frequency driver*, Mining Technology 128(3), 186–191. https://doi.org/10.1080/25726668.2019.1631623 ; https://journals.sagepub.com/doi/10.1080/25726668.2019.1631623

18.5 kW급 축류 광산팬을 기준 주파수 50 Hz의 여러 비율에서 시험하고 유량-정압 관계를 5차 다항식으로 적합했다. 초록에 따르면 주파수가 낮아질수록 고전 상사 예측과 시험 기반 곡선의 차이가 증가했다. 공기동력에 대한 최대 편차는 해당 다항식의 극값 비교 기준 48%였다.

48%는 **전기계량 팬 전력의 보편 오차나 평균이 아니다.** 광산팬 시험에 의한 공기동력 추정 편차이며, FFU에 0.48이라는 보정계수를 적용할 근거는 not found. 논문 전문은 제한 접근이므로 오차 분모의 세부 식과 주파수별 수치를 재현하지 못했다. 이 사례의 가치: 상사 변환한 팬 곡선을 실측 곡선 없이 완전한 사실로 취급하지 않는 검증 항목.

### 3.4 제조사 단품 곡선과 설치 후 운전점의 차이; 공유 팬 그룹의 다중 해

미국 DOE, *Improving Fan System Performance: A Sourcebook for Industry*, 다중 팬 구성 절 및 Fig. 2-25는 병렬 팬의 불안정 운전 영역을 설명한다. ASHRAE Handbook, Systems and Equipment(2024), Ch.21 §11은 개별 팬 곡선에서 압력 피크 부근의 불안정한 특성이 있는 경우 병렬 운전의 유량 변동과 다중 교점을 경고한다. https://www.energy.gov/sites/prod/files/2014/05/f16/fan_sourcebook.pdf ; https://handbook.ashrae.org/Handbooks/S24/IP/S24_Ch21/S24_Ch21_ip.aspx

공통 플리넘의 축약식(제안):

$$
Q_\Sigma=\sum_{j=1}^m Q_j,\quad
F_j(Q_j,n_j)=\Delta p_{\rm plenum}+\Delta p_{{\rm branch},j}(Q_j),
\quad P_\Sigma=\sum_{j=1}^m P_j.
$$

F_j는 팬 j의 압력 상승(Pa), 분기 압력손실(Pa), n_j는 RPM, Q_j는 실제 분기 유량이다. 서로 다른 팬 및 필터 부하 상태, 팬 정지·역류 방지 장치의 상태를 분리한다. 단품 곡선을 단순히 대수만큼 수평 확대하는 방법은 동일 팬·동일 압력·정상 설치에서의 근사다. 압력 곡선이 비단조이며 복수 해가 있을 때에는 허용 안정 운전 영역을 먼저 지정한다. 팬이 정지했을 때 역류량이 0이라고 자동 가정하지 않는다.

이상적인 네트워크 수치해가 실제 팬 안정성을 보장한다는 독립 검증: not found. C105에서는 가용 영역 밖의 후보를 조용히 외삽하거나 수치 수렴만으로 합격 처리하지 않는 것이 우선이다.

### 3.5 시설 경계와 국소 비용의 부호가 다를 수 있다

공유 설비에서 공정 i의 증분 팬 비용은 다음과 같이 정의할 것을 제안한다.

$$
\Delta E_i=\int_0^T\left[\sum_{j\in\mathcal F}P_j^{A}(t)-\sum_{j\in\mathcal F}P_j^{B}(t)\right]dt/(3.6\times10^6)
$$

P는 W, t는 s, 결과 kWh, F는 중복 없는 팬 계측 경계 집합이다. 개별 공정의 풍량비로 시설 팬 에너지를 배분한 값은 회계상 배분이지 한계 물리량이 아니다. 하나의 댐퍼를 닫을 때 다른 분기의 공급량/압력/속도 제어가 어떻게 달라지는지 알아야 한다. 시설 냉각·배기처리 등은 별도 장부로 비교한다. 이 차분 정의는 본 보고서의 제안이며, 공유 공조 제어 및 누설의 물리적 필요성 근거는 https://eta.lbl.gov/publications/parametric-system-curves-correlations ; https://doi.org/10.1016/j.buildenv.2013.11.003 이다. 우리 공정별 실제 한계 에너지 실측은 not found.

## 4. (b,c) 필터 로딩 모델이 실패하는 조건

### 4.1 차압의 단조 증가를 보장하지 못함

Charlotte Godoy, Dominique Thomas(2020), *Influence of relative humidity on HEPA filters during and after loading with soot particles*, Aerosol Science and Technology 54(7), 790–801. https://doi.org/10.1080/02786826.2020.1726278 ; https://www.tandfonline.com/doi/full/10.1080/02786826.2020.1726278

시험은 평판형 유리섬유 HEPA 매체, 일정 여과면 속도 3 cm/s에서 진행했다. 건조 그을음 로딩 후 차압 조건 1500, 2500, 3500 Pa에서 입자 공급을 멈추고 RH 50~90%의 깨끗한 습윤 공기에 노출했다. 저자들은 높은 RH에서 차압이 상당히 감소하는 현상, 특히 RH 90% 조건에서 더 갑작스러운 감소를 보고했다. 발췌 본문상 한 예외점을 제외한 적합 시간상수는 5~30 s였다.

이것은 일반 반도체 FFU의 정상 운전 차압 범위가 아니다. 고도로 부하된 평판 매체 및 그을음의 특정 시험 조건이다. 특히 1500~3500 Pa나 5~30 s를 반도체 필터 기본값으로 채우면 안 된다. **단조 로딩 법칙을 깨는 물리적 가능성**과, 습윤 이력을 무시하면 차압 변화가 오염량 감소로 잘못 분류될 수 있다는 점이 중요하다. 전문 직접 열기는 403 오류였고 검색에서 제공된 본문 발췌와 서지의 범위까지만 확인했다. 독립 반복 시험과 원시 시계열은 not found.

### 4.2 필터 저항과 입자 포집 성능은 독립 검증 대상

- S. Payet, D. Boulaud, G. Madelaine, A. Renoux(1992), *Penetration and pressure drop of a HEPA filter during loading with submicron liquid particles*, Journal of Aerosol Science 23(7), 723–735. 시험의 0.02~0.5 μm 액적 로딩 구간에서 매체 투과율 증가를 보고했다. https://doi.org/10.1016/0021-8502(92)90039-X
- D. Thomas, P. Penicot, P. Contal, D. Leclerc, J. Vendel(2001), *Clogging of fibrous filters by solid aerosol particles: Experimental and modelling study*, Chemical Engineering Science 56(11), 3549–3561. 고체 에어로졸 로딩의 차압·효율 증가를 포집 구조 및 침투 분포와 연결했다. https://doi.org/10.1016/S0009-2509(01)00041-0
- A. Joubert, J.C. Laborde, L. Bouilloux, S. Chazelet, D. Thomas(2011), *Modelling the pressure drop across HEPA filters during cake filtration in the presence of humidity*, Chemical Engineering Journal 166(2), 616–623. 습도에 평형화되는 분진층별 저항을 합산하는 모델을 제안하며, 흡습성 에어로졸은 조해점 미만이라는 적용 제한을 명시한다. https://doi.org/10.1016/j.cej.2010.11.033

위 서로 다른 시험은 로딩에 따른 효율 변화 방향을 하나로 일반화하기 어렵게 만든다. 액적·고체·흡습성·비흡습성 입자가 동일 매체에 동일하게 거동한다는 증거가 아니다. 위 세 논문의 상세 계수/공개 원시 데이터/동일 장치에서의 반복 결과는 이번 접근에서 not found(출판사 초록 및 일부 발췌에 한함).

### 4.3 최소한의 이력 모델과 고장 판정

다음은 보존식에 맞춘 C105용 후보 표현이지 위 실험에 적합한 계수의 재현이 아니다.

$$
\begin{aligned}
L_{t+\Delta t}&=L_t+\Delta t\sum_b m_b\,Q_f C_{{\rm up},b}\eta_{{\rm cap},b}
-M_{{\rm release},t},\\
R_f&=R_f(L,H,\mathrm{RH},v_f,\mathrm{media}),\\
\Delta p_f&=\mu v_f R_f,\qquad v_f=Q_f/A_f,\\
p_b^{\rm eff}&=\beta+(1-\beta)p_b^{\rm media},\qquad
\eta_b^{\rm eff}=1-p_b^{\rm eff}.
\end{aligned}
$$

L: 부하량(kg), m_b: 입경 구간당 대표 입자 질량(kg/개), Q_f: 필터 유량(m³/s), C_up,b: 상류 농도(개/m³), η_cap,b: 매체 포집분율, M_release,t: 단계 동안 탈락·재비산 질량(kg). μ: 점도(Pa·s), v_f: 매체 유효 여과면 속도(m/s), R_f: 유효 저항(m⁻¹), A_f: 이 면 속도에 대응하는 매체 면적(m²), H: 습도·입자종류·포집 구조·압착 등 이력 상태. β: 여과를 우회하는 유량분율, p_b: 입경별 투과분율. 단순 완전 비여과 우회 및 균일 상류 농도 가정이며 실제 누설 구조에 따라 변경한다.

로딩 질량을 얻지 못하면 일정 유량으로 환산한 차압을 **저항 관측치**로 저장하고 질량으로 단정하지 않는다. 차압 감소를 무조건 새 필터로 간주하지 않는다. 차압 증가를 제거율 증가로 간주하지도 않는다. 공개 근거: https://doi.org/10.1080/02786826.2020.1726278 ; https://doi.org/10.1016/0021-8502(92)90039-X ; https://doi.org/10.1016/j.cej.2010.11.033

차압, 질량, 투과율을 분리 계측하고 습도 단계 변화와 교체 이벤트를 보류 시험에 넣는다. 정상 RH 범위의 실제 반도체 H14/ULPA 장기 이력의 위 계수와 로딩 임계값은 not found.

## 5. (b,c) 최소 청정 성능을 한 숫자로 보증할 때의 반례

### 5.1 작업자와 추가 필터가 제거율을 악화시킨 시험

Mohammad Saleh Nikoopayan Tak, Arup Bhattacharya, Andrew R. Metcalf, Ehsan Mousavi(2023), *Cleanroom air quality: combined effects of ventilation rate and filtration schemes in a laboratory cleanroom*, Building Research & Information 51(6), 717–729. https://doi.org/10.1080/09613218.2022.2160299 ; https://repository.lsu.edu/construction_management_pubs/228/

오염원이 실내에 존재하는 실험실에서 작업자 이동 세 조건과 두 유동 조건을 시험했다. 0.3 μm 입자의 감쇠율이 사람 존재 시 최대 약 50% 감소했으며 추가 여과에 의해 풍량이 떨어지자 환기 효과도 거의 절반으로 낮아졌다고 초록에서 보고한다. 입자 제거 성능이 필터 등급만으로 결정된다는 해석의 직접 반례다. 다만 풍량·전력·차압·원시 카운트의 상세값, 통계량, 동일 압력에서의 절감 정도는 전문 접근 제한으로 not found. 이 결과를 곧바로 반도체 ISO 등급 위반률로 변환하지 않는다.

### 5.2 동일 ACH 및 같은 입자발생량 가정의 실패 — 공개 실험/CFD

Chao Li, Hao Li, Minwei Zhang, Xin Wang, Cui Huang(2024), *The research on the particle concentration distribution of directed airflow in cleanrooms for operators*, PLOS ONE 19(3), e0296803. 공개 원문 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0296803 ; DOI https://doi.org/10.1371/journal.pone.0296803

실험실은 약 29.8 m³이고 두 개 FFU를 설치했다. 작업면 0.8 m, 앉은 위치 1.2 m, 선 위치 1.5 m에서 공간별로 농도를 측정하고, 0.3 μm 폴리스티렌 입자 발생원을 사용했다. 실제 사람 자체의 전체 입경 분포 실측과 이 입자원을 혼동해서는 안 된다.

| 항목 | 보고 결과 | 제한 |
|---|---|---|
| 높은 환류구 H vs 낮은 환류구 L, 실험 | 발생 조건별 H 농도 증가 2.0%, 11.4%, 12.7% | 논문 결론 §5의 실험 비교. 상대 기준 L. |
| CFD 비교 | H의 농도 12.34~33.2% 증가 | 실험에 보조된 수치해석이지 전부 실측 아님 |
| H의 ISO Class 6 만족 예 | 1인 상당 입자원 20 ACH, 2인 상당 35 ACH | 수치해석 조건; 작업자 수만으로 보편 환기량 결정 금지 |
| 같은 목표 농도에서 필요 풍량 H/L | 1.11~1.25; 400×400 mm 공급구, 500×300 mm 환류구 사례 약 1.22 | §3.3 및 Table 3의 모델 산출; 전력 실측 아님 |
| CFD 모델 선택 | 선택한 k-ε RNG의 10개 지점 중 최대 유속 편차 0.03 m/s | 유속 선상 검증, 제품 주변 모든 입경 농도와 팬 전력의 검증 아님 |

원문 및 Table 3: https://doi.org/10.1371/journal.pone.0296803 ; https://doi.org/10.1371/journal.pone.0296803.t003

저자들은 낮은 환류구 주변 장비 배치나 작업자의 동적 영향은 분석하지 못했다고 명시했다. 배치를 바꾸면 효과가 불안정할 수 있다는 제한이 있으므로 높은 환류구가 항상 불리하다고 일반화하는 것도 옳지 않다. 가장 중요한 반례는 완전혼합 이론에 대해 H 쪽 수치 농도는 높고 L 쪽은 낮았다는 방향 차이다(§3.3). 단일 ACH나 일괄 보정계수는 공간 배치가 달라진 보류 사례에서 실패할 수 있다.

### 5.3 재실 인원수 기반 제어의 시간 평균 함정

Fan Zhang, Angus Shiue, Yingying Fan, Junjie Liu, Han Meng, Jinxian Zhang, Graham Leggett(2022), *Dynamic emission rates of human activity in biological cleanrooms*, Building and Environment 226, 109777. https://doi.org/10.1016/j.buildenv.2022.109777 ; https://www.sciencedirect.com/science/article/pii/S0360132322010071

제약된 생물학적 Class B 모사 공간에서 사람 활동에 따른 입자수의 시공간 변화를 조사했다. ≥0.5 μm 농도가 ≥5 μm 농도의 약 10~27배라는 결과 및 질량수지로 추정한 상당 발생률 50,000~180,000 개/(인·분)을 제시했다. 해당 수치를 반도체 클린룸 사람 발생률의 기본값으로 옮길 근거는 없다. 특히 입실 직후 농도가 1분 내 최고치에 도달하고 3분 이후 안정값이 최고치의 1/5 미만이 되는 예를 보고했다(Fig. 3에 대한 본문 설명). 전체 시험을 한 남성으로 수행했고 혼합 불균일에 따른 평균 기반 발생률 추정 오차를 저자들이 제한으로 밝혔다.

논문이 제시한 50% 초과 팬 에너지 절감은 잠재량 분석으로, 같은 제품·시설에서 장기 계량한 절감과 구분해야 한다. 입실 1분 피크를 나중에 읽은 센서 값으로 미리 예측했다고 취급하지 않는다. 생산·사람 이동·문 열림의 별도 이벤트가 필요하다는 근거다.

### 5.4 제거율과 국소 농도를 따로 검증하는 모델

본 보고서가 반증 시험용으로 제안하는 단일 구역 모델:

$$
\dot C_b=\frac{G_b+Q_{\rm in}C_{{\rm in},b}}{V}
-\left(\frac{Q_{\rm out}+\epsilon_b\eta_b Q_r}{V}+k_{{\rm dep},b}\right)C_b
$$

V(m³) 일정, 공급·배출 질량수지 만족, G_b(개/s), Q_in,Q_out,Q_r(m³/s), C_b 및 C_in,b(개/m³), ε_b(무차원 유효 제거 보정), η_b(여과효율), k_dep,b(s⁻¹). 외기/배기와 재순환 경계 중복 금지. ε_b는 보정된 구역 유효값으로 물리적인 단품 포집 효율이 아니며, 공간·운전점 변화에 따라 달라질 수 있다.

$$
\lambda_b=\frac{Q_{\rm out}+\epsilon_b\eta_b Q_r}{V}+k_{{\rm dep},b},
\quad C_{\infty,b}=\frac{G_b+Q_{\rm in} C_{{\rm in},b}}{V\lambda_b},
\quad C_b(t)=C_{\infty,b}+(C_b(0)-C_{\infty,b})e^{-\lambda_b t}.
$$

λ_b(s⁻¹)는 해당 고정조건의 유효 제거율. 단일 지수 감쇠는 G, Q, ε, k 등이 구간에서 고정일 때만 성립한다. 오염원이 멈춘 회복시험에서 C∞를 배경 농도로 따로 식별하고, 배경 차감 농도 100:1 회복시간은 ln(100)/λ다(수학적 귀결). 다중 지수 꼬리, 국소 정체 구역, 재비산을 반복적으로 놓치면 이 축약 모델을 기각하고 중요 작업면과 배경을 최소 두 구역으로 분리할 것을 제안한다.

다구역의 일반형(제안):

$$
V_i\dot C_{i,b}=G_{i,b}
+\sum_{j\ne i} q_{ji}C_{j,b}
-\sum_{j\ne i}q_{ij}C_{i,b}
+Q_{{\rm in},i}C_{{\rm in},i,b}
-Q_{{\rm out},i}C_{i,b}
-R_{i,b}C_{i,b}.
$$

q_ij는 구역 간 전달유량(m³/s), R_i,b는 구역 내 여과·침착 등을 해당 단위로 환산한 제거량 계수(m³/s). 내부 이동은 전체 구역 합산 시 상쇄되어야 한다. 파라미터는 독립 농도/유량·추적 시험으로 보정하고 팬 전력 적합만으로 결정하지 않는다. 공간 효과의 근거: https://doi.org/10.1371/journal.pone.0296803 ; https://doi.org/10.1080/09613218.2022.2160299

### 5.5 측정값 0과 실제 입자수 0은 같지 않다

S.-L. von der Weiden, F. Drewnick, S. Borrmann(2009), *Particle Loss Calculator – a new software tool for the assessment of the performance of aerosol inlet systems*, Atmospheric Measurement Techniques 2, 479–494. https://doi.org/10.5194/amt-2-479-2009 ; https://amt.copernicus.org/articles/2/479/2009/

여러 튜브 배치에서 확산·침강·관성 침착 손실을 실험적으로 비교했다. 지나치게 극단적인 형상이 아닌 경우에 만족할 만한 모델 일치를 보고했으며, 유로 형상이 성능에 영향을 준다. 이는 클린룸 센서의 실제 손실률 수치가 아니므로 대상 샘플 튜브별 효율은 별도 계측해야 한다.

EU Commission(2022), *EU GMP Annex 1: Manufacture of Sterile Medicinal Products*, §5.9는 샘플링 배관의 검증, 제조사 지침에 맞는 지름·굽힘 반경, 정당화가 없을 경우 통상 1 m 이하 길이, 일방향류에서 등속 채취를 권고한다. §4.15~4.16은 실제 작업과 정지 상태의 기류 시각화 및 중요 차압 감시를 요구한다. 무균 의약품 지침의 요구사항이지 반도체에 바로 적용되는 법정 기준은 아니다. 그러나 계측·기류 검증의 실패 방지 절차에는 참고할 수 있다. 공식 문서 https://health.ec.europa.eu/document/download/e05af55b-38e9-42bf-8495-194bbf0b9262_en?filename=20220825_gmp-an1_en_0.pdf&prefLang=es ; https://health.ec.europa.eu/latest-updates/revision-manufacture-sterile-medicinal-products-2022-08-25_en

제안 측정 모델: 독립 사건과 균일 농도를 가정한 포아송 근사

$$
Y_{i,b}\sim\mathrm{Poisson}\left(
q_s\int_{t_0}^{t_1}\tau_{i,b}(t) C_{i,b}(t)\,dt + B_{i,b}\right).
$$

Y: 관측 카운트(개), q_s: 채취 유량(m³/s), τ: 입경별 총 전달 및 검출 효율(0~1), B: 배경 거짓 카운트의 기대값(개). 일정 농도·효율 및 B=0 조건에서 C 추정은 Y/(τv_s), v_s=q_s(t_1−t_0)(m³). τ를 1로 잘못 고정하면 낮게 읽는 계통을 깨끗한 방으로 오인한다. 카운트가 0일 경우 P(Y=0)=exp(−τv_s C)이므로 단측 95% 상한은 −ln(0.05)/(τv_s) ≈ 2.996/(τv_s) 개/m³이다(포아송 가정에서 직접 유도). 군집 방출·센서 포화·시료 지연에는 이 신뢰상한을 그대로 쓰지 않는다.

따라서 센서 통신 끊김, 낮은 샘플 체적, 데이터 지연, 교정 실패, 범위 밖의 튜브 손실 상태를 별도 missing/invalid로 보존한다. 0으로 치환한 뒤 풍량을 줄이는 정책은 제안 시험의 즉시 기각 대상이다. 입경별 누적 카운트(≥d)를 배타 입경 구간 카운트와 혼합하지 않는다.

### 5.6 공기 중 입자 농도와 웨이퍼 침착은 같은 목표가 아니다

Satoru Chirifu, Masanori Inoue, Soichiro Sakata, Takanori Yoshida, Takao Okada(1988), *Study of Aerosol Deposition on Wafer Surface: Experimental Analysis*, Transactions of the Society of Heating, Air-conditioning and Sanitary Engineers of Japan 13(37), 21–27. https://doi.org/10.18948/shase.13.37_21 ; https://www.jstage.jst.go.jp/article/shase/13/37/13_KJ00006678240/_article/-char/en

웨이퍼 전압, 입자 전하·크기, 상대 유동 방향을 변화시켜 침착 속도를 측정했다. 초록은 서브마이크론 및 수 μm 입자의 침착에서 정전기력이 주요한 효과를 가졌다고 보고한다. 이는 방 농도를 같게 유지하더라도 다른 전하/표면/유동 조건에서 제품 침착이 같다고 결론낼 수 없다는 실측 근거다. 해당 논문의 상세 계수는 전문 확인 실패로 not found.

제안 노출식은

$$
D_b=\int_{t_0}^{t_1} A_{\rm exposed}(t)\,v_{{\rm dep},b}(t)\,C_{{\rm local},b}(t)\,dt
$$

D_b는 예상 침착 개수, A는 제품 노출 면적(m²), v_dep는 침착속도(m/s), C_local은 작업면 근처 농도(개/m³), t는 s. 제품별 실제 결함률이나 수율로 매핑하는 독립 검증은 not found. 따라서 제품 품질에 민감한 공정에서는 방 ISO 등급만 통과했다고 자동으로 에너지 최적화를 승인하지 않는다.

## 6. (c) 수치 근거와 전이 금지 목록

| 원문 (저자/연도/venue) | 숫자와 분모 | 수치의 성격 | 전이가 성립하지 않는 조건 | URL |
|---|---|---|---|---|
| Shim, Song, Wang 2014, Building and Environment | 최소 풍량비 30%→10%, 의미 있는 추가 절감 없음 | VAV 모델 분석; 실험 비교도 수행 | 다른 저속 구동계·FFU·정압 제약·부하 다양성 | https://doi.org/10.1016/j.buildenv.2013.11.003 |
| Tian 등 2019, Mining Technology | 기준 50 Hz, 정격 18.5 kW, 공기동력 편차 최대 48% | 광산팬 시험 기반 곡선 비교 | 팬 형식과 효율, 전기 측정 경계가 다른 경우 | https://doi.org/10.1080/25726668.2019.1631623 |
| Godoy, Thomas 2020, Aerosol Science and Technology | 3 cm/s, 초기 로딩 차압 1500/2500/3500 Pa, RH 50~90%, 한 예외 외 적합 시간상수 5~30 s | 특정 그을음 평판 HEPA의 습윤 응답 | 주름형 정상 FFU, 다른 입자·습도·하중, 응결 | https://doi.org/10.1080/02786826.2020.1726278 |
| Payet 등 1992, Journal of Aerosol Science | 0.02~0.5 μm에서 액적 로딩 중 투과 증가 | 시험 매체의 실측 방향성 | 고체 분진·다른 매체. 효율 증가 가정 금지 | https://doi.org/10.1016/0021-8502(92)90039-X |
| Nikoopayan Tak 등 2023, Building Research & Information | 0.3 μm 감쇠율 최대 50% 감소, 추가 여과로 환기효과 거의 50% 감소 | 실험실 시험; 초록 확인 | 작업자 이동, 위치, 유로가 다른 방 | https://doi.org/10.1080/09613218.2022.2160299 |
| Li 등 2024, PLOS ONE | 약 29.8 m³, H/L 필요 풍량 1.11~1.25, 1인/2인 상당 발생 조건 20/35 ACH | 농도 실험 및 CFD; 풍량비/ACH는 모델 결과 | 배치·발생원·유동 유형 변화 | https://doi.org/10.1371/journal.pone.0296803 |
| Zhang 등 2022, Building and Environment | ≥0.5/≥5 μm 농도비 10~27; 상당 발생률 50,000~180,000 개/(인·분) | Class B 모사 시험 및 수지 추정 | 복장, 사람, 동작, 공정 발생 입자와 환기 형식 | https://doi.org/10.1016/j.buildenv.2022.109777 |
| European Commission 2022, GMP Annex 1 | 통상 1 m 이하 샘플 배관(정당화한 예외 가능) | 무균 의약품 제조 지침 §5.9 | 다른 산업의 법규로 직접 주장 금지 | https://health.ec.europa.eu/document/download/e05af55b-38e9-42bf-8495-194bbf0b9262_en?filename=20220825_gmp-an1_en_0.pdf&prefLang=es |

이 표는 문헌값을 모아 범용 범위를 추정하려는 것이 아니라, **적용 대상별로 검증해야 할 실패 영역을 명시**하기 위한 것이다. 반도체 FFU 저부하 η 곡선의 범용 범위, 오염 부하별 HEPA/ULPA 저항·효율 계수의 범용 범위, 생산 중 방/작업면별 제거효율의 범용 범위: 모두 not found. 서로 다른 실험의 최소·최대치를 이어 붙여 하나의 사전분포로 만들지 않는다.

## 7. (d) 공개 검증 자료 감사 — 실제 데이터와 디지털 재현 자료는 다르다

### 7.1 추가 발견한 자료

| 자료 | 확인 가능한 내용 | 팬 유효전력 | 필터 자체 차압 | 입경별 방 농도 | 접근 및 제한 |
|---|---|---|---|---|---|
| Li 등 2024, PLOS ONE | 29.8 m³ 실험, 유속·농도, CFD; S1 모델 검증, S2 실험, S3 수치해석 XLSX | not found | not found | 0.3 μm 도전입자 조건 확인, XLSX의 전체 입경 채널/시계열은 not found | 논문 CC BY 공개; XLSX 링크 확인, 실제 파일 내부 미확인. https://doi.org/10.1371/journal.pone.0296803 |
| Johansen, Hosseini Rad, Eriksen 2025, ENRIS, P03/ENRIS25-0051 | 실제 DTU Nanolab ISO 7 방, FFU 속도별 풍량·전력·소음, 19 지점 농도 측정, swirl plate 유무 비교 | 발표 초록에 측정 및 그래프 있음 | not found | 측정했다는 기술 있음; 입경별 원시값 not found | 공개 발표집 p.55; 원시 파일·재사용 허가 not found. https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf |
| Godoy와 Thomas 2020 | 습윤 단계 전후 여과 저항 및 시간 응답 | not found | 평판 매체 실험 차압 | 방 농도 없음; 필터 시험 입자 | 발췌·서지 확인; 원시 파일 재사용 허가 not found. https://doi.org/10.1080/02786826.2020.1726278 |
| von der Weiden 등 2009, AMT | 튜브 손실 실험, 계산 도구, supplement | 없음 | 없음 | 샘플링 손실의 부분 검증만 | CC BY 3.0 공개. https://amt.copernicus.org/articles/2/479/2009/ |
| Granderson 등 2022, LBNL Fault Detection and Diagnostics Datasets (OEDI) | 상업용 HVAC 정상/고장 시계열 CSV, 메타데이터 및 시뮬레이션·실험·현장 자료 구분 | 데이터셋별 컬럼 확인 필요; 정확한 클린룸 팬 계량 not found | 대상 FFU 차압 not found | 청정실 입경별 농도 not found | OEDI CC BY 4.0; 클린룸 통합 데이터 아님. https://doi.org/10.25984/1881324 ; https://faultdetection.lbl.gov/data/ |

Li 등의 공개 보조자료 직접 식별자:
- S1 Table (모델 검증): https://doi.org/10.1371/journal.pone.0296803.s001
- S2 Table (실험 주요 자료): https://doi.org/10.1371/journal.pone.0296803.s002
- S3 Table (시뮬레이션 주요 자료): https://doi.org/10.1371/journal.pone.0296803.s003

논문이 공개 자료를 제공한다는 점은 확인했다. 다만 이번 웹 환경에서는 DOI 보조자료 직접 열기 실패 및 XLSX 실제 열·시각 정보·단위 독립 확인 실패로, 이 자료에 통합 팬 전력과 필터 차압이 들어 있다고 주장하지 않는다. 다운로드 가능한 실험 자료가 있다는 사실과 우리 연구에 필요한 측정항이 있다는 사실을 구분한다.

DTU 발표는 특히 유망한 후속 원시자료 요청 대상이다. 보고된 방의 126 m² 면적, 2.4 m 천장 높이, 0.6 m 플리넘, FFU 상부 약 20 cm 공간 제약, 약 25% FFU 면적 비중, H14 필터와 서로 다른 디퓨저를 대상으로 한 실제 계측이다. 발표 초록의 전력 그래프는 개별 장치 특성 확인에는 유용할 수 있지만 시험일에 생산 도구 설치가 지연된 상태라는 배경, 필터 양단 차압과 입경별 원시농도가 없다는 제한이 크다. 발표집 원문 https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf (p.55). 발표자 Leif Steen Johansen, Anahita Sadat Hosseini Rad, Jan Vasland Eriksen. 심포지엄 초록이며 정식 저널 실증의 근거 수준으로 올리지 않는다.

### 7.2 검증 오용 사례: 동일 엔진의 출력으로 엔진을 검증

LBNL FDD 공개 카탈로그는 single-duct AHU 자료가 EnergyPlus/Modelica 시뮬레이션으로 생성되었음을 명시한다. 반면 다른 HVAC 자료에는 실험실 및 현장 측정도 포함된다. 원자료 유형이 동일하지 않다. https://faultdetection.lbl.gov/data/ ; Jessica Granderson 등(2022), OEDI, https://data.openei.org/submissions/5763 ; https://doi.org/10.25984/1881324

이 중 EnergyPlus나 Modelica로 생성한 AHU 결과를 동일 방정식을 쓰는 우리 모델과 비교하는 것은 코드·연동·단위의 회귀 검증에는 유용하지만 독립 물리 정확도 입증이 아니다. S3 CFD 수치해와 S2 실험의 역할도 분리한다. OEDI 표기 라이선스 CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). PLOS 논문 역시 원저자와 출처를 밝혀야 한다. 공개 열람 가능 여부와 원시 데이터 라이선스·별도 자료 이용 조건은 각 파일별로 보존한다.

### 7.3 자료 합성 금지와 실제 확인 결과

요구된 동기화된 공개 통합 검증 자료(실제 유효전력, 필터 매체 전후 차압, 복수 입경의 방 농도 및 시간·공간 매핑, 유량 설정 변경, 생산/점유 기록, 이용 조건): **not found**.

팬 시험 자료와 농도 실험과 필터 로딩 실험이 따로 공개되어 있어도 한 시설에서 동시 실측한 것처럼 결합하지 않는다. 결합은 구조적 시나리오 또는 합성 자료로 표기할 수 있을 뿐이다. 실제 공동 분포, 압력-유량-입자수의 동시 공변동, 제품 수율까지 포함한 독립 반복/재현 실패 보고서는 not found. 이는 새 자료에 대한 수색 결과이며 선행 C105의 미발견을 보완하지 못했다는 뜻이다.

## 8. (e) 재현 비교 — 반례를 견디지 못하면 개선 모델도 기각

### 8.1 동일 청정 서비스의 분모

점유 체적시간의 분모를 아래와 같이 제안한다. 구역은 관리 대상의 실제 공기 체적을 사용하고, 플리넘·미니환경 포함 여부를 실험 전 확정한다.

$$
V_{\rm occ,h}=\sum_z V_z\int_0^T I_{{\rm occ},z}(t)\,dt_h,\qquad
I_{\rm fan}=\frac{\int_0^T\sum_{j\in\mathcal F}P_j(t)\,dt_h/1000}
{V_{\rm occ,h}}
$$

V_z(m³), I_occ는 사전 확정한 점유 여부(0/1), dt_h(h), P_j(W), I_fan(kWh/(m³·h)). 분자는 **무재실 저감 및 재가동 회복을 포함한 전체 기간** 에너지다. 분모가 0인 완전 무재실 시험은 별도 kWh/m³ 또는 kWh를 보고한다. 제품 노출/가동 시간도 따로 고정해 재실자만 없는 공정 상태에서 청정 서비스가 사라지는 것을 막는다. 생산량, 제품 노출 면적·시간, 압력 및 다른 유틸리티 경계를 함께 비교한다. 지표는 본 보고서의 제안이며 표준 인증 원단위라고 주장하지 않는다. 시스템 에너지 경계의 원칙: https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch19/F25_Ch19_si.aspx ; https://www.iso.org/standard/66331.html

청정도 판정은 입경과 위치별로 한다.

$$
U_{i,b}=\frac{\sum_k I_{\rm exp,k}\mathbf 1(C_{i,b,k}>C^{\lim}_{i,b})\Delta t_k}
{\sum_k I_{\rm exp,k}\Delta t_k}
$$

U는 노출시간 대비 위반시간 비율(무차원), I_exp는 공정/제품 노출 표시, Δt_k는 시간 단위 일관, C_lim은 사전에 승인한 입경별 농도 한계(개/m³). 분모 0인 경우 적용 불가. 최대치, 피크 지속, 배경 차감 회복시간, 국소 기류 및 차압의 별도 제약을 병행한다. 정책 A가 평균 청정도를 잘 맞춰도 국소 또는 입경별 위반을 새로 만들면 동일 청정 서비스로 간주하지 않는다. 근거: https://doi.org/10.1371/journal.pone.0296803 ; https://doi.org/10.1080/09613218.2022.2160299 ; EU GMP Annex 1 https://health.ec.europa.eu/document/download/e05af55b-38e9-42bf-8495-194bbf0b9262_en?filename=20220825_gmp-an1_en_0.pdf&prefLang=es

### 8.2 새 공개 사례를 이용한 구조 반증 — Li 등의 동일 농도 목표 비교

선행 보고서의 4 ACH 사례를 재사용하지 않고 Li 등(2024) §3.3/Table 3의 결과를 독립 반례로 삼는다. H와 L 배치의 동일 목표 농도·동일 발생률에서 보고된 필요 풍량비는 1.11~1.25, 특정 배치 1.22다. https://doi.org/10.1371/journal.pone.0296803.t003 ; https://doi.org/10.1371/journal.pone.0296803

완전혼합·동일 제거계수 모형 M0은 기하 배치 차이를 알지 못하므로 H/L=1을 예측한다. 해당 논문의 1.22에 비교한 풍량비 상대오차는 (1−1.22)/1.22=−18.03%다(공개 CFD 기반 결과에 대한 본 보고서의 산술). 기준 L을 보정하고 H를 별도의 배치 시험으로 보류하는 설계를 제안한다. 하지만 이미 문헌의 결과를 읽고 만든 사후 구조 반례이며 블라인드 검증이 아니다. 논문 값 자체도 팬 전력 실측이 아니라 수치해석의 같은 농도 목표 비교다.

동일 체적과 점유 시간, 동일 효율과 제곱 시스템 저항이라는 **가정** 아래에만 에너지 비율이 1.22³=1.815848가 되고, 일정 정압에서는 1.22가 된다. 따라서 동일 목표 농도에서 팬 에너지 원단위가 약 1.816배 또는 1.22배가 되는 것은 서로 다른 가정의 조건부 산술이지 해당 논문의 계측 결과가 아니다. 입자 측정 원자료 S2와 팬 전력·필터 차압이 동기화된 통합 계측이 없어 실측 matched-cleanliness 에너지 원단위 비교는 not found. 이 구분을 저장소에 보존한다.

### 8.3 새 합성 스트레스 시험: 같은 청정도를 유지해도 전력 절감이 반전될 수 있음

실제 공개 계량 결과인 것처럼 꾸미지 않기 위해 아래 수치는 모두 본 보고서가 선택한 **합성 시험 입력**이다. 실제 FFU의 정상 운전 범위 또는 산업 표준값으로 사용 금지.

조건: V=100 m³, 총기간 10 h, 점유시간 8 h, 단일 팬, 일정 상태, 보조부하 0, Q_B=1.0 m³/s, Q_A=0.7 m³/s. 필터 및 저항은 3.1절의 단순식으로 계산한다.

$$
\Delta p(r;L)=50+100Lr+150r^2\ {\rm Pa},\qquad
P(r;L,\eta)=r(1\,{\rm m^3/s})\Delta p(r;L)/\eta .
$$

r=Q/(1 m³/s) 무차원, L은 여기에서만 쓰는 무차원 필터 저항 배수이며 필터 부하 kg와 혼동하지 않는다. 50,100,150은 Pa 단위 합성값이다. 보정 조건 L=1, η_B=η_A=0.5; 보류 고부하·저속 조건 L=3, η_B=0.5, η_A=0.2. 각 조건에서 A/B는 **같은 L**에서 비교한다. 다른 필터 부하를 교차 비교해서 허위 반전을 만들지 않는다. 보류 효율 0.2도 스트레스값이지 실측 추정이 아니다.

청정도는 동등성 계산을 보이기 위해 외부 유입·침착을 생략하고, G=693 개/s, η_filter=0.99, ε_B=0.7, ε_A=1.0의 유효 제거 모델을 가정한다. 두 정책의 εη_filterQ는 0.693 m³/s로 같다. 초기 농도 1000 개/m³라면 두 정책에서 한 입경의 농도가 1000 개/m³로 일정하다. 합성 한계 1200 개/m³ 및 공간 제약은 실제 ISO 등급이 아니다. η_filter와 팬의 전기 효율 η는 전혀 다른 변수다. 전력 반전 조건에서 청정도 가정을 일부러 동일하게 유지한다.

| 조건 | 정책 | 실제 Q 입력 m³/s | Δp Pa | 전기효율 | P W | E kWh/10h | I kWh/(m³·h) | B 대비 절감 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 보정 clean L=1 | B | 1.0 | 300 | 0.5 | 600 | 6.000 | 0.007500 | 기준 |
| 보정 clean L=1 | A | 0.7 | 193.5 | 0.5 | 270.9 | 2.709 | 0.00338625 | 54.85% |
| 보류 loaded L=3 | B | 1.0 | 500 | 0.5 | 1000 | 10.000 | 0.012500 | 기준 |
| 보류 loaded L=3 | A | 0.7 | 333.5 | 0.2 | 1167.25 | 11.6725 | 0.014590625 | −16.725% |

보정 기준에서만 세제곱으로 예측한 A의 205.8 W는 합성 실제값 270.9 W와 다르다. 보류 기준 B 전력까지 알더라도 세제곱은 343 W를 예측하여 부호를 뒤집는다. 부하 조건에서 동일 청정도에 대한 A의 에너지 절감률은 음수가 된다. 구동계 손실이 달라진다는 근거: https://doi.org/10.1016/j.buildenv.2013.11.003 ; https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch19/F25_Ch19_si.aspx

추가 청정 실패 H2: 같은 A 풍량에서 ε_A가 0.5로 내려가는 오염/유동 조건을 합성한다. 그러면 λ_A=0.3465/100=0.003465 s⁻¹, 정상 농도 2000 개/m³가 된다. 초기 농도 1000부터 농도 한계 1200에 도달하는 시간은 −ln(0.8)/0.003465≈64.4 s이다. B의 농도는 기존 가정에서 1000이다. 평균 ε를 고정한 추천기는 위반을 놓친다. 이 스트레스값은 사람이 있는 경우 감쇠율이 감소할 수 있다는 Nikoopayan Tak 등(2023)의 실험 방향성을 참고하되 해당 논문의 계수를 전이한 것이 아니다. https://doi.org/10.1080/09613218.2022.2160299

재현 코드(Python 표준 라이브러리, 아래 입력은 전부 합성; 산술 재현용):

~~~python
import math

V, h_total, h_occ = 100.0, 10.0, 8.0
G, eff_filter = 693.0, 0.99
Q0 = 1.0
def power(r, L, eff):
    dp = 50.0 + 100.0*L*r + 150.0*r*r
    P = (Q0*r)*dp/eff
    return dp, P, P*h_total/1000.0
def comparison(L, eff_B, eff_A):
    b = power(1.0, L, eff_B)
    a = power(0.7, L, eff_A)
    print("L", L)
    print("B", b, "I", b[2]/(V*h_occ))
    print("A", a, "I", a[2]/(V*h_occ))
    print("saving_percent", 100*(1-a[2]/b[2]))
    print("cubic_A_W", b[1]*0.7**3)
    return b, a
b0, a0 = comparison(1.0, 0.5, 0.5)
bh, ah = comparison(3.0, 0.5, 0.2)
assert a0[2] < b0[2] and ah[2] > bh[2]

def concentration(r, epsilon, t, initial=1000.0):
    clean_flow = Q0*r*epsilon*eff_filter
    lam = clean_flow/V
    steady = G/clean_flow
    return steady+(initial-steady)*math.exp(-lam*t)
assert abs(concentration(1.0, 0.7, 3600)-1000) < 1e-8
assert abs(concentration(0.7, 1.0, 3600)-1000) < 1e-8
assert concentration(0.7, 0.5, 3600) > 1200
lam_bad = 0.7*0.5*eff_filter/V
print("bad_cleanliness_crossing_s", -math.log(0.8)/lam_bad)
print("Li_ratio_relative_error", (1-1.22)/1.22)
print("conditional_cubic_ratio", 1.22**3)
~~~

이 사례는 실제 회의에서 다음 질문을 바로 재현하기 위한 것이다. '저감 후보가 더 낮은 Q인데도 총 전력이 커지는가?', '농도 위험을 놓친 이유가 팬 모델인지 입자 제거 모델인지?', '정확한 전력 계산을 한 것과 안전한 최적화를 한 것을 혼동했는가?' 실제 독립 측정 검증 성공으로 기록하지 않는다. 보류 조건 역시 사전에 생성한 실험 데이터가 아닌 결정론적 스트레스 사례다.

### 8.4 실제 보류 실험 — 결과를 보고 기준을 바꾸면 기각

제안하는 검증 계약의 숫자는 산업 표준 수치가 아니라 초기 구현용 가설이다. 시험 전 사용 목적·측정 불확실성에 맞춰 조정하고 잠근다.

| 시험 | 기준/보류 | 판정 |
|---|---|---|
| 팬 전력 지도 | 기존 승인 RPM 및 동일 필터 상태에서 여러 풍량/압력점을 보정. 다른 RPM, 필터 상태 및 날짜를 통째로 보류 | 전력 NMAE ≤ 10%, 누적에너지 상대오차 ≤ 10%를 초기 제안. 저속/대기 손실 별도 절대 W 오차; 허용범위 밖은 not validated |
| 필터 저항 및 효율 | 청정 및 중간 부하를 보정; 별도 사용 필터·습도 변화·누설 시험을 보류 | 차압 예측과 입경별 투과율을 각각 비교. 하나만 맞으면 다른 하나의 합격을 추론하지 않음 |
| 청정 회복 | 승인된 작업·오염원 조건을 보정; 다른 사람 활동, 장비 배치, 고농도 피크, 문 개방, 재가동을 보류 | 안전 제약 위반의 거짓 합격이 있으면 안전 모델 기각. 목표 한계와 회복 시간은 공정별 사전 승인 |
| 센서 장애 | 정상 시료관·정상 샘플 체적 보정; 지연·통신 끊김·입경 손실·데이터 누락을 보류 | 결측을 0으로 변환하거나 안전 저감 명령을 내리면 제어 정책 기각 |
| 공유 시설 | 동일 생산 작업·필터 출발 상태·배기 조건에서 현재 정책 B와 후보 A 교차 비교; 별도 생산일/구역 보류 | 전체 팬 전력 차분 및 점유 체적시간 원단위 평가, 동일 청정 서비스에서만 경제 채택 |
| 제품 보호 | 같은 방 농도에서 작업면 및 제품 노출을 비교; 다른 전하·장비 배치 조건 보류 | 제품 중요 위치의 악화가 없음을 확인할 때만 승인 |

여기서

$$
{\rm NMAE}_P=\frac{\sum_k |P_k^{\rm pred}-P_k^{\rm meter}|\Delta t_k}
{\sum_k P_k^{\rm meter}\Delta t_k},\quad
e_E=\frac{|E^{\rm pred}-E^{\rm meter}|}{E^{\rm meter}}
$$

두 지표는 무차원, 분모가 0이면 별도 절대 오차를 사용한다. 전체 기간의 좋은 평균이 저부하 구간 실패를 숨길 수 있으므로 RPM/필터/제어 모드별로 나눠 계산한다.

짝 i의 원단위 차이를 d_i=I_A,i−I_B,i로 두고 독립 시험일 또는 독립 생산주기를 짝으로 분석한다. 초기 제안은 양측 불확실성 구간의 상한이 0보다 작고 사전에 정한 청정 비열등성 및 안전 제약을 만족할 때만 에너지 채택이다. 차이 구간이 0을 포함하면 절감 불확실, 하한이 0보다 크면 에너지 악화다. 위반율 차이는 미리 정한 공정별 허용 한계 δ를 기준으로 판단하며 허용값을 실험 후 늘리지 않는다. 시간행 개수를 독립 표본수로 세지 않는다. 측정 오류 및 실험 설계의 근거가 되는 자료는 https://doi.org/10.1371/journal.pone.0296803 ; https://doi.org/10.5194/amt-2-479-2009 ; https://doi.org/10.1016/j.buildenv.2013.11.003 이며, 10% 등 구체 합격 기준은 문헌의 의무값이 아니라 이 보고서의 제안이다.

**실패를 구별하는 상태:** power-model-fail / particle-model-fail / sensor-invalid / operating-envelope-exceeded / service-infeasible / savings-not-established / integration-not-validated. 모델 성능과 정책 성과를 분리하여, 예를 들어 팬 전력 오차를 통과하더라도 청정도 실패라면 후보를 탈락시킨다.

## 9. 복제 실패와 증거의 공백 — 무엇까지 말할 수 있는가

- 특정 반도체 FFU 장기 무작위 교차실험에서 동일 생산 조건·동일 국소 청정도를 맞춰 풍량 저감 절감률의 독립 재현 실패를 직접 보고한 연구: not found.
- 유량·유효전력·필터 자체 차압·입경별 방 농도·제품 침착을 하나의 공개 원시 시계열에서 검증하는 자료: not found.
- 위의 3.2 음성 결과와 3.3 상사 이탈은 서로 다른 시스템에서의 반대 증거이지 동일 논문을 독립 재현해 실패한 것이 아니다.
- 5.2의 Li 등 자료는 일부 실측과 수치해석을 구별해야 한다. 여러 난류 모델 중 가장 잘 맞는 모델을 선택한 같은 자료는 독립 보류 검증으로 집계하지 않는다.
- 4.1~4.2의 필터 연구에서 관찰되는 반대 방향은 재료·입자·습도 조건 차이로 해석할 수 있다. 모순으로 보고 한 논문을 자동 폐기하지 않는다.
- 논문 전문 접근 제한, 보조 XLSX 미열람, PDF 이미지 조회 오류가 있었고 코드 예시는 외부 데이터 실행 없이 재현 가능하도록 작성했으나 실제 공장 데이터에서 실행하지 않았다. 실측으로 확인하지 않은 전력·농도 수치의 계수는 합성 스트레스 테스트로만 분류한다.
- 따라서 현재 연구의 도달 수준은 '구조적 반증, 부분 실험 자료와 검증 설계 확보'다. '실제 공장 청정 서비스에서 독립 검증 완료'가 아니다.

## 10. 최종 — 이 반대 증거 관점이 우리 C105에 바꾸는 것

| ID | 우리 시뮬레이터에서 바꿀 것 | 근거/출처 URL |
|---|---|---|
| C105-C01 | 세제곱은 기준선으로만 유지. 저속 효율·보조부하·정압 제어·절감 포화 및 반전 후보를 시험 | https://doi.org/10.1016/j.buildenv.2013.11.003 ; https://doi.org/10.1080/25726668.2019.1631623 ; https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch19/F25_Ch19_si.aspx |
| C105-C02 | 공유 팬의 압력 경계·댐퍼·팬 대수·운전 안정영역을 저장하고 설치 후 실측 지도 사용 | https://eta.lbl.gov/publications/parametric-system-curves-correlations ; https://handbook.ashrae.org/Handbooks/S24/IP/S24_Ch21/S24_Ch21_ip.aspx ; https://escholarship.org/uc/item/51t8r332 |
| C105-C03 | 필터 압력손실과 입경별 투과율을 독립 상태로 관리. 습도 이력·액적 부하·누설을 시험 | https://doi.org/10.1080/02786826.2020.1726278 ; https://doi.org/10.1016/0021-8502(92)90039-X ; https://doi.org/10.1016/j.cej.2010.11.033 |
| C105-C04 | 고정 ACH와 단일 완전혼합 계수에 의존하지 않고 환류구·국소 작업면·발생원 배치를 보류 시험 | https://doi.org/10.1371/journal.pone.0296803 ; https://doi.org/10.1080/09613218.2022.2160299 |
| C105-C05 | 인원수와 활동을 분리하고 입실/재가동 피크·발생원 지연을 평가 | https://doi.org/10.1016/j.buildenv.2022.109777 |
| C105-C06 | 센서 샘플 체적·입경별 전달효율·지연·결측을 분리하며 무효 센서에서 저감 금지 | https://doi.org/10.5194/amt-2-479-2009 ; https://health.ec.europa.eu/document/download/e05af55b-38e9-42bf-8495-194bbf0b9262_en?filename=20220825_gmp-an1_en_0.pdf&prefLang=es |
| C105-C07 | 방 농도와 제품 침착/노출의 독립 판정. 전하 등 제품 상태가 바뀌면 재검증 | https://doi.org/10.18948/shase.13.37_21 |
| C105-C08 | 공개 S1/S2/S3를 모델 검증·실험·시뮬레이션으로 분리. DTU의 동기 원시자료 요청 후보 등록 | https://doi.org/10.1371/journal.pone.0296803.s001 ; https://doi.org/10.1371/journal.pone.0296803.s002 ; https://doi.org/10.1371/journal.pone.0296803.s003 ; https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf |
| C105-C09 | 상용 HVAC FDD의 시뮬레이션 자료를 독립 청정실 팬 계량으로 집계 금지 | https://faultdetection.lbl.gov/data/ ; https://doi.org/10.25984/1881324 |
| C105-C10 | 점유 체적시간의 동일 분모·동일 청정 서비스 계약에 에너지 부호 반전 합성 시험과 실제 독립 보류 시험을 추가. 통합 실측 검증은 not found | https://doi.org/10.1016/j.buildenv.2013.11.003 ; https://doi.org/10.1371/journal.pone.0296803.t003 ; https://www.iso.org/standard/66331.html |
