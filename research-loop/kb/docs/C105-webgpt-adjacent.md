---
id: C105-webgpt-adjacent
question_id: C105
domain: environment-energy
source: webgpt-adjacent
title: 공장 맵의 공조 에너지와 청정도 절충
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 공조·오염·원가·수율 패널의 공동 평가
---
# C105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C105 보완 연구 보고서 — 클린룸 풍량 변경의 팬 에너지 추정: 인접 산업에서 배울 것과 전이 한계

조사 기준일: 2026-11-29  
시각: 이웃 분야 · 최근 동향(2021–2026)  
대상: TAKT 제조 시뮬레이터와 공통 물리 엔진의 국소 공정 요구–공기 서비스–공용 팬 전력 연결.

## 0. 결론과 이번 조사의 차별점

기존 C105 일반 보고서(research-loop/results/C105/webgpt.md, master, 읽은 blob SHA 2958baff7a8c1583c66a7227a390bf09a360a161)는 팬 상사법칙, FFU 실험 맵, ISO 14644, 필터 차압, 입경별 수지 및 Loomans의 실험실 반례를 이미 상세히 조사했다. 기존 문헌의 재조사가 아니라, 해당 모형에 어떤 추가 상태·제어·실험 계약을 붙여야 하는지에 집중한다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C105/webgpt.md

**핵심 결론: 풍량을 구매하는 것이 아니라 일정 품질의 청정 공기 서비스를 최소 비용으로 공급하는 문제로 바꿔야 한다.** 이때 (1) 정화 공기 공급량을 풍량 자체와 분리하고, (2) 필터의 저항과 포집 효율을 서로 다른 상태로 다루고, (3) 팬별 유량 배분과 팬 대수·회전수 조합을 결정하고, (4) 중요 공정의 요구를 공유 공조에 전달하며, (5) 보류된 다른 장치·필터 상태·운전 모드에서 예측과 제어를 별도로 검증하는 구조가 필요하다. 이는 본 보고서의 설계 제안이며 실측 정확도의 승인이 아니다. 근거가 되는 이웃 분야: https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf ; https://doi.org/10.1111/ina.13163 ; https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/ ; https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_s_20240229.pdf ; https://doi.org/10.1080/19401493.2021.1986574

| 이웃 분야에서 발견한 추가 근거 | C105에서 달라지는 것 | 수준 |
|---|---|---|
| 공기청정기 성능 시험(2026 PNNL): 공급 청정 공기량이 비슷한 팬 조합의 전력 차이 | 풍량 연속 제어 외에 가동 대수·속도 조합을 탐색 | 장비 실험 + 조합 계산 |
| 산불 연기 여과(2022 EPA): 작은 차압 변화에도 CADR 크게 하락 | 차압으로 포집 효율을 추정하지 말고 효율 열화·누설 독립 상태로 보유 | 조건부 실험 |
| 수술실(2021): 외기 50% 변경과 LAF 전체 순환량 불변의 조합 | 외기, 재순환, 배기, 국소 보호류를 구별하고 점유 중 청정도 실측 | 조건부 실험 |
| VAV 공유 공조(2024 Guideline 36 개정, 2026 LBNL 현장 연구) | 구역별 요청→공유 팬 압력 재설정의 계층 제어 | 일반 관행 + 현장 HVAC 절감 근거 |
| 교실 예측제어(2025) 및 외기 오염 대응 교차 시험(2026) | 실제 의사결정 시점의 신호 지연, 미래 오염 불확실성, 계절 보류 | 제한된 현장 연구 |
| BOPTEST(2021) | 기준 제어·동일 외생 조건·표준 API·고정 KPI를 검증 계약으로 구성 | 공개 시뮬레이션 방법론 |

행별 근거 URL: PNNL https://www.pnnl.gov/publications/laboratory-testing-portable-air-cleaner-products-energy-efficiency-and-clean-air ; EPA https://doi.org/10.1111/ina.13163 ; 수술실 https://doi.org/10.1016/j.jhin.2021.06.009 ; 공유 공조 https://doi.org/10.20357/B77G80 ; 교실 https://doi.org/10.1080/23744731.2025.2539048 및 https://doi.org/10.1080/23744731.2026.2664366 ; BOPTEST https://doi.org/10.1080/19401493.2021.1986574

**증거의 빈칸:** 실제 제조 클린룸에서 동일 시각·동일 측정 경계의 유효 팬 전력, 필터 자체 차압, 입경별 실내 개수 농도를 모두 담은 공개 원시 시계열은 이번 조사에서도 not found. 대신 EPA 공개 XLSX와 PNNL 시험 표, 수술실 실측 논문을 각각 부분 검증 자료로 사용할 수 있다. 서로 다른 설비에서 측정한 값들을 한 행으로 합쳐 동일 설비의 관측인 것처럼 쓰지 않는다.

## 1. 조사 범위 및 가정

일반 채팅에서 GitHub 원문 열람 후 일반 웹 검색을 수행했다. 검색 축: (i) hospital operating theatre ventilation particle count fan energy; (ii) portable air cleaner CADR measured power fan setting filter loading; (iii) residential HRV filter pressure loss; (iv) Eurovent actual operating conditions filter energy; (v) ASHRAE Guideline 36 trim and respond; (vi) MPC classroom IAQ field crossover; (vii) BOPTEST. 2021–2026의 일차 실험 논문, 정부기관의 원자료 등록 페이지와 기술 보고서, 표준 공식 공개 자료에 우선순위를 두었다. 정식 표준 전문에 접근하지 못한 부분은 의무 조항으로 주장하지 않는다.

전제: 실제 공장 설비의 팬 형식, 운전점, 필터 규격, 입경별 요구 및 작업면 유동, 위치별 농도, 풍량의 계측 오차는 주어지지 않았다. 따라서 실측 수치를 이식하는 것이 아니라 측정 방법, 계측 경계, 모델 구조, 검증 방법을 이식한다. 비일방향류에서는 혼합 모형을 후보로 사용하고, 일방향류·미니환경·국소 보호류는 별도 검증한다. ISO 등급은 기존 C105의 정의를 유지한다. 이번 보고서에서 제시하는 보류 오차 한계 및 예시 방 체적은 저자가 정한 시험용 가정이며 표준값이 아니다.

근거 등급: **확립**(보존식·측정 정의·시험 원리), **관행/권고**(공식 지침), **실측 조건부**(대상과 조건이 명시된 관측), **미확정/논쟁**(다른 대상·품질로 외삽하거나 인과 추정), **제안**(C105 설계·검증 선택), **not found**(검색에서 확인하지 못했으며 부존재의 증명은 아님).

## 2. (a) 관측 단위 및 의사결정의 재정의 — 건물 제어와 서비스 품질

### 2.1 청정 공기 전달 서비스

미국 DOE는 가정용 공기청정기 효율 기준을 PM2.5 청정 공기 공급률(CADR)을 전력으로 나눈 통합 에너지 계수(IEF)에 두고 있다. ASHRAE Standard 241-2023 및 2024 Addendum a는 감염성 에어로졸 제어를 위한 공기정화량을 시험·구역 공급으로 연결한다. 둘 다 제조 클린룸 적합성 기준은 아니지만, 기기 출력과 전달 서비스량을 분리하는 관점이 유용하다. 공식 근거: https://www.govinfo.gov/content/pkg/FR-2023-04-11/html/2023-06499.htm ; https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/241_2023_a_20241021.pdf

본 보고서 제안: C105의 의사결정 단위를 (제어 그룹, 영향받는 구역 집합, 결정 시각 t, 공정 모드, 필터 상태, 유효 제어 기간 H)로 정한다. 장비마다 독립적인 청정 공기 요구가 있고 공용 팬은 여러 요구를 동시에 충족해야 한다. 장비별 CADR 요구가 물리적으로 같은 공기 흐름을 중복 요청하는 경우 단순 합산하지 않는다.

| 구분 | 결정 시점에서 읽는 정보 | 사후에 확인하는 정보 |
|---|---|---|
| 요구 | 승인된 공정 일정, 노출 제품 여부, 공정별 입경 상한, 작업면 풍속·배기 요구 | 실제 작업량, 실제 오염원 이벤트, 표면 오염 |
| 전달 | 현재 Q·RPM·댐퍼·필터 상태·구역 차압·실내외 입경 농도와 마지막 측정 시간 | 실제 분기 Q, 유효 청정 서비스, 위반 피크 및 회복 |
| 전력 | 팬별 현재 W, 전력 맵, 허용 운전영역, 가용 대수, 운전 모드 | 누적 kWh, 저속/정지/전환 소비전력, 고장 |
| 예측 | 승인된 미래 일정, 당시 이용 가능한 예보·오염 발생률의 범위 | 실현된 미래 사건; 보정이나 정책 선택 입력으로 누설 금지 |

이는 제안 데이터 모델이다. 현장 교실 제어에서 실외 PM2.5 정보와 실내 CO2, 공기청정기 속도를 결합하고 실제 응답 지연이 관측된 근거: Theresa Pistochini, Graham Jaeger, Christopher Cappa, Matthew J. Ellis, Deborah Bennett (2026), Science and Technology for the Built Environment 32(7), 946–967, https://doi.org/10.1080/23744731.2026.2664366

### 2.2 용량과 청정도를 구분하는 지표

제안 정의:

$$D_{z,b}=\sum_j \alpha_{j,z,b}Q_{j,z}\eta_{j,b}$$

D는 구역 z 및 입경 b의 유효 재순환 정화 공급률(m³/s), Q는 실제로 해당 구역에 전달되는 유량(m³/s), η는 입경별 단일통과 포집 효율(무차원, 누설 포함), α는 위치별 혼합·전달 효과의 실험적 보정(무차원)이다. α는 공간에 따라 다르며 임의 기본값으로 성능 보증하지 않는다. 동일 공기가 직렬 필터를 통과하면 효율은 1−∏(1−η_i)이고, CADR을 직렬로 합산하지 않는다. 이 식은 분리된 유량과 필터 포집을 사용하는 본 보고서의 축약 모델이다.

입자 공급이 없는 감쇠 실험에서, 같은 체적의 장치 on/off 측정으로:

$$C_b(t)-C_{b,\infty}=(C_b(0)-C_{b,\infty})e^{-\lambda_b t}$$
$$CADR_b=V(\lambda_{b,on}-\lambda_{b,off})$$

C: 개/m³(또는 원자료가 질량이면 μg/m³, 혼용 금지), λ: h⁻¹, t: h, V: m³, CADR: m³/h. 배경이 일정하고 자연 제거 조건이 같은 감쇠 구간에서 추정한다. 장치 시험의 배경 감쇠를 빼는 근거: Amara L. Holder, Hannah S. Halliday, Larry Virtaranta (2022), Indoor Air 32(11), e13163, https://doi.org/10.1111/ina.13163 ; https://pubmed.ncbi.nlm.nih.gov/36437679/ . 청정 공기 공급률은 방 전체 또는 작업면의 실제 농도 분포 그 자체가 아니다.

## 3. (b) 인접 분야의 방법을 물리 엔진으로 옮기기

### 3.1 팬 곡선 + 필터 부하 + 제어 모드

기존 보고서의 팬 곡선 교점, 풍량-압력-효율 식은 변경하지 않는다. 여기에 일반 환기 필터의 실사용 에너지 계산 방법을 추가한다. Eurovent Association(2023), Eurovent 4/24, Energy consumption evaluation of air filters for general ventilation purposes, §2는 실제 유량·가동시간·평균 필터 저항·팬 효율과 교체 방식을 반영한다. https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/ ; https://www.eurovent.eu/wp-content/uploads/publications-files/eurovent-rec-4-24-energy-consumption-evaluation-2023-en-update-1.pdf

이를 SI 시간 적분으로 일반화(제안):

$$P_{j,k}=P_{aux,j,k}+\frac{Q_{j,k}\Delta p_{fan,j,k}}{\eta_{j,k}}$$
$$E_{filter,attrib}=\frac{1}{3.6\times10^6}\sum_k\frac{Q_k\Delta p_{filter,k}}{\eta_k}\Delta t_k$$

P는 W, Q는 m³/s, Δp는 Pa, η는 팬·모터·드라이브의 경계가 정의된 전기-공기 효율, Δt는 s, E는 kWh. P_aux는 효율 정의에서 제외한 별도 보조 부하만 포함한다. E_filter,attrib는 필터가 요구하는 동력의 회계적 기여량이지 이미 계측한 팬 에너지에 추가할 값이 아니다. 필터 교체의 실제 한계 절감은 교체 전후 전체 운전점을 다시 풀어 계산한다.

정압·정풍량 제어와 고정 RPM 제어를 구분한다. 일반 환기 Eurovent 문서는 일정 풍량을 유지하도록 팬 속도를 조정할 수 있어야 필터 저항 감소를 에너지 저감으로 직접 연결할 수 있으며, 고정 속도에서는 유량이 늘고 효율이 달라질 수 있다고 명시한다. 위 문서 §1. 실측된 Q 없이 Q_set만 쓰면 오류다. 간단한 국소 민감도(수학적 도출, 보조전력 제외)는 다음과 같다.

$$d\log P=d\log Q+d\log \Delta p_{fan}-d\log\eta$$

동일 Q에서는 압력과 효율의 효과가 남지만, 고정 RPM에서 Q도 바뀌면 전력 변화 부호는 사전에 정해지지 않는다. 세제곱 법칙은 별도 제한된 대응점 근사다(기존 C105, https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf ).

### 3.2 교체 방식별 수명 에너지와 필터 상태

Eurovent 4/24 §2.2는 조건 기반 교체에서 수명 전체의 평균 차압을 추정하는 간이식으로 다음을 제시한다.

$$\overline{\Delta p_f}=\frac23\Delta p_{f,0}+\frac13\Delta p_{f,end}$$
$$E_{f,year}=\frac{Q\overline{\Delta p_f}t_h}{1000\eta}$$

Q는 m³/s, t_h는 h/년, 초기·최종 및 평균 차압은 Pa, E는 kWh/년. 전자는 특정 로딩 곡선을 가정한 일반 환기 필터의 추정식이고 모든 HEPA 필터의 실제 수명 평균이 아니다. 실제 운전시간·효율이 없을 때 문서에 나오는 비교용 기본값 6000 h/년 및 η=0.5도 반도체 설비 값으로 채우지 않는다. 문서의 적용 분류는 ISO 16890 일반 환기 필터이다. 근거: https://www.eurovent.eu/wp-content/uploads/publications-files/eurovent-rec-4-24-energy-consumption-evaluation-2023-en-update-1.pdf

본 보고서 제안: 필터 상태를 최소 x_f=(R_f, η_b, M_f, bypass, age, media_type)로 분리한다. R_f는 차압-유량 곡선을 정하는 저항 파라미터, η_b는 입경별 효율, M_f는 포집 질량 kg, bypass는 누설 유량 비율, age는 누적 시간. 입자 계측만으로 포집 질량을 추정하려면 입경 구간 내 대표 질량 m_b(kg/개)가 별도 필요하다.

$$M_{f,k+1}=M_{f,k}+\Delta t_k\sum_b m_b Q_k C_{in,b,k}\eta_{b,k}$$
$$\eta_{eff,b}=(1-\beta)\eta_{media,b}+\beta\eta_{bypass,b}$$

β는 필터를 우회하는 유량 비율. η_bypass=0인 무여과 누설 경로가 존재할 때 유효효율이 감소한다. M_f를 모를 때는 보정된 기준 유량 Q_ref의 Δp_filter를 저항 상태의 대용으로만 쓴다. 효율·누설 상태까지 같다고 하지 않는다.

EPA 연구의 특히 유용한 결과: 전기적으로 대전된 MERV 13 매체에 연기를 부하한 실험에서 청정 필터 CADR 111.2±1.3 cfm 수준이었던 기본 구성과 달리 연기 부하 필터의 CADR은 4.3±0.9 cfm(다른 필터 반복 9.7 cfm)까지 낮아졌다. 별도 저항 측정은 819 cfm에서 청정 0.27±0.01, 연기 부하 0.29±0.01 inH2O였다. 측정한 연기 침착 질량은 10.0±1.1 mg. 연구자는 매체의 정전 효과 저하를 가능한 설명으로 제시했다. 두 차압 값은 해당 시험 유량에서의 필터 저항이고 실제 방 장치 CADR 운전점이 아님에 유의한다. 정확한 HEPA/ULPA 전이값은 not found. 근거: Holder 등(2022) §3.6 https://onlinelibrary.wiley.com/doi/10.1111/ina.13163 ; https://doi.org/10.23719/1527973

제안 검증: 필터 저항만 증가시키는 경우, 효율만 감소시키는 경우, 누설만 생긴 경우를 서로 다른 고장으로 주입한다. 세 경우의 압력·전력·입경별 회복 양상이 분리되는지 검사한다. 차압이 정상이므로 청정도도 정상이라는 진단은 통과시키지 않는다.

### 3.3 다구역 공유 공조: trim-and-respond를 제어기의 기준으로

ASHRAE Guideline 36-2021 Addendum s(2024-02-29) §5.16.1.2에는 여러 VAV 구역의 정압 요구를 이용하여 공급 팬의 덕트 정압 설정을 올리거나 낮추는 방식이 있다. 공개 표의 예시 시작 설정 120 Pa, 하한 25 Pa, 시작 지연 10분, 주기 2분, 감압 −12 Pa, 응답 +15 Pa, 회차 최대 +32 Pa를 확인했다. 중요한 구역이나 공조기의 요청은 무시 허용 개수를 0으로 두라는 취지가 공개 개정문에 있다. 이 수치는 일반 건물 VAV의 초기 설정이며 실제 제조 공정의 차압, 풍속, 응답 한계로 옮기지 않는다. 원문: https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_s_20240229.pdf

C105용 의사 코드(공개 지침 개념을 단순화한 제안, 표준 알고리즘의 정확한 복제가 아님):

$$p^*_{k+1}=\mathrm{clip}_{[p_{min},p_{max}]}(p^*_k+\delta_k)$$
$$\delta_k=\begin{cases}-a & R_k\le I\\ \min(b(R_k-I),d) & R_k>I\end{cases}$$

p*: 공유 팬 덕트 정압 설정 Pa, R: 구역의 부족 요청 개수, I: 무시 허용 요청 개수(중요 구역은 별도 우선 처리하고 무시하지 않음), a,b,d: 양의 Pa 단위 응답 파라미터. 내부 팬 속도 제어가 실제 압력을 추종한다. R은 입자 상한뿐 아니라 실제 풍량 부족·공정 풍속·방 차압·배기 요구를 바탕으로 결정하고, 오류 센서는 따로 표시한다. 센서 이상 상태에서 무조건 감압하지 않는다. 기존 Modelica Buildings에 G36 다구역 VAV 공급 팬 세트포인트 블록 및 PI 제어 구현이 존재한다. 공식 구현: https://svn.openmodelica.org/Documentation/Buildings.Controls.OBC.ASHRAE.G36.AHUs.MultiZone.VAV.SetPoints.SupplyFan.html

2026년 현장 자료: Revati Deshpande, Armando Casillas, Guhan Velmurugan, Jessica Granderson, Enter the AHU (36th Chamber of ASHRAE): A Multi-site Field Study of ASHRAE G36, LBNL, conference paper, 2026-08. 17개 프로젝트를 대상으로 공조 제어 개선을 조사하고 제어 재프로그래밍에서 HVAC 절감 2–49%, 중앙값 18%를 보고했다. 여러 전략을 함께 다룬 HVAC 기준이며 팬만의 절감 범위가 아니다. 발표처 세부는 접근 가능한 기관 서지에서 not found. https://bies.lbl.gov/publications/enter-ahu-36th-chamber-ashrae-multi ; https://doi.org/10.20357/B77G80

**전이:** 공유 팬의 압력 설정은 최악의 중요 구역 요구를 만족하도록 낮추는 기준 정책으로 채택 가능. 반대로 상업용 건물의 열적 쾌적성 요청을 웨이퍼 노출 중 청정도 요청과 동일하게 취급할 수 없다. 단일 FFU에는 중앙 VAV 덕트 정압 리셋을 그대로 설치할 이유가 없다.

### 3.4 운영연구: 팬 대수·속도·공급 유로의 조합

PNNL-38694(2026)는 여러 대의 공기청정기를 낮은 설정으로 운전하는 경우와 소수 기기를 높은 설정으로 운전하는 경우를 비교했다. 동일 청정 공기 요구를 충족하는 조합이 전력과 수명 비용에서는 다른 결과를 낼 수 있다는 직접적인 설계 동기다. https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf

제안: 장치 j와 인증된 설정 s마다 이진 변수 x_{j,s,k}를 둔다. 설정에는 off를 포함하고, 시험된 전력 P_{j,s,k}와 해당 상태의 유효 정화 서비스 D_{j,s,z,b,k}를 준비한다. 가장 단순한 정적 후보 탐색은 다음과 같다.

$$\min_x\sum_{j,s}x_{j,s}P_{j,s}$$
$$\sum_s x_{j,s}=1,\quad x_{j,s}\in\{0,1\}$$
$$\sum_{j,s}D_{j,s,z,b}x_{j,s}\ge D^{req}_{z,b}\quad \forall(z,b)$$

D와 D_req는 m³/s, P는 W. 실제 방 압력·공정 풍속·배기량·장비 허용영역 제약을 추가한다. 독립 장치의 합산을 가정할 수 없으면 개별 계수의 단순 MILP가 아니라 네트워크를 다시 풀어 후보를 평가한다. 동일 팬의 저속 효율이 항상 좋아지는 법칙은 없다. 팬 그룹의 부분 부하 효율, 설치 위치, 회로 공유, 유동 간섭을 시험해야 한다. PNNL 보고서는 다대 운전 계산에서 CADR 상호작용을 고려하지 않았다고 명시한다(15–16쪽 표시 슬라이드). 따라서 C105의 병렬 장치 상호작용 보정값은 not found.

수명 경제성(제안): 기간 k에서 에너지 단가 c_e(k)(원/kWh), 팬 기동 전환 비용 c_sw(원/회), 필터 교체비 c_f(원/회)를 구분한다.

$$J=\sum_k c_e(k)E_k+\sum_{j,k}c_{sw,j}y_{j,k}+\sum_{f,k}c_{f}r_{f,k}$$

y는 전환 여부, r은 교체 여부, E_k는 실제 전력 적산 kWh. 청정도 위반은 큰 벌금 항으로만 치환하지 않고 하드 제약으로 별도 둔다. 목표가 전력 최소인지 총비용 최소인지 판정 계약에 명시한다. 설치 대수 변경은 운영 중 속도 변경과 다른 투자 결정이다. 근거: PNNL-38694의 5년 비용 조합 계산 https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf ; Eurovent의 교체 시점 접근 https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/

### 3.5 예측제어, 통계적 추정과 안전한 제약

2025년 실제 유치원 교실 ERV 연구: Seon Jung Ra, Hyeong-Gon Jo, Cheol-Soo Park, Science and Technology for the Built Environment 31(9), 1155–1166. ANN 기반 PM2.5·PM10·CO2 예측 및 재실 모델을 사용해 MPC를 평가했다. 각 4일의 비교에서 요구 농도 충족 시간 비율이 기준 83.1%에서 MPC 96.1%로 개선되었고 ERV 에너지 6.5% 절감이 보고되었다. 원자료는 윤리·법률·상업 이슈로 비공개라고 데이터 가용성 문구에 명시된다. 이는 짧은 단일 교실 연구이지 제조 환경에 대한 예측 오차 보증이 아니다. https://doi.org/10.1080/23744731.2025.2539048

2026년 Pistochini 등은 두 교실을 대상으로 제어기를 교대하는 현장 실험을 했다. 외부 PM2.5가 높을 때 외기 댐퍼를 제한하고 공기청정기를 조절하여 고정 환기 대비 CO2 16–18% 감소, 동등 이상 상당 환기량, 에너지 증가 없음 등을 보고했다. 오염이 높아 해당 제어 모드가 점유 중 작동한 사례가 한 수업일에 한정되었고, 예보/제어 지연과 교사의 수동 속도 변경 사례가 있었다. 따라서 실제 사용자 override와 센서의 마지막 갱신 시각을 모델에 저장한다. https://doi.org/10.1080/23744731.2026.2664366

또 다른 인접 분야: ChanHyeok Jeong, SungKu Heo, TaeYong Woo, SangYoun Kim, ChangKyoo Yoo (2024), Energy and Buildings 323, 114786, 지하철역의 환기에서 rolling-horizon 보정과 PPO 제어 연구. 출판사 초록/하이라이트에서 보정 모델 PM 예측 MAPE 11%, 에너지 22% 절감을 제시한다. 실제 독립 검증과 팬별 계량 경계, 원자료 이용 조건의 세부는 not found; 해당 수치를 C105 성능 목표나 RL 우월성 증명으로 사용하지 않는다. https://doi.org/10.1016/j.enbuild.2024.114786 ; https://www.sciencedirect.com/science/article/pii/S0378778824009022

C105 권고: 먼저 해석 가능한 수지+시험 맵+안전한 룰 제어, 다음에 예측제어(MPC), 마지막으로 학습 기반 잔차 보정이나 RL을 비교한다. 보류 조건에서 미래 발생률을 알 수 없다는 전제 아래 물리 상태 x_{k+1}=F(x_k,u_k,w_k)를 사용한다. x는 입경 농도, 필터 상태, 팬·댐퍼 및 압력 상태, u는 제어, w는 외부 오염·공정 이벤트·재실 등의 교란이다. 다음은 제안 강건 MPC:

$$\min_{u_{0:H-1}}\ \max_{w_{0:H-1}\in\mathcal W}\sum_{k=0}^{H-1}P_k(x_k,u_k)\Delta t_k/(3.6\times10^6)$$
$$C_{z,b,k}(w)\le L_{z,b},\quad \Delta p_{room,z,k}\ge p^{min}_z,\quad v_{work,z,k}\ge v^{min}_z$$

H는 단계 수, Δt는 s, P는 W, L은 공정 승인 입자 농도 상한 개/m³, p_min은 Pa, v_min은 m/s. W 집합은 보정 구간에 근거해 지정한 교란의 물리적으로 가능한 범위. H 종료 뒤 오염 회복도 평가하고 안전 복귀 모드를 갖춘다. W를 잘못 지정하면 강건 최적화도 안전을 보장하지 못한다. 확률 제약으로 바꾸는 경우 허용 위험 ε은 제품·품질 책임자가 정해야 한다. 공개 연구에서 반도체 웨이퍼 보호용 ε, H, 외삽 가능한 ANN 계수: not found.

추가 제안: 샘플의 입자수 N_b와 공기 채취 체적 V_s(m³)를 함께 저장하고, 이상적인 독립 포아송 계수라면 C_hat=N_b/V_s, 표준오차 근사 sqrt(N_b)/V_s이다. N=0에서 무오염을 주장하지 않는다. 포아송 가정 아래 관측 0일 때 단측 95% 상한은 −ln(0.05)/V_s≈2.996/V_s(수학적 도출). 군집·이동·센서 포화·다중 위치 상관에서는 단순 포아송 한계 대신 독립 반복 시험과 계측 불확실성을 쓴다. 이는 논문에서 얻은 클린룸 실측 분포가 아닌 제안 관측모형이다. 입경 채널과 체적 측정 근거: https://doi.org/10.1016/j.jhin.2021.06.009 ; https://www.iso.org/standard/14644-1

## 4. (c) 최근 실측 범위와 전이 가능성

### 4.1 수술실에서 배울 핵심: 외기 감소 ≠ 전체 보호류 감소

L.V. Marsault, C. Ravn, A. Overgaard, L.H. Frich, M. Olsen, T. Anstensrud, J. Nielsen, S. Overgaard(2021), Journal of Hospital Infection 115, 117–123. 2014–2015년 겨울에 수행된 32회 모의 고관절 수술(조건당 8회). 논문은 2021년 발표됐지만 실험이 최신 연도에 수행된 것은 아니다. LAF와 TAF에서 외기 100% 및 50% 조건을 교차 비교했다. LAF 초기 외기 2760 m³/h, 재순환 7075 m³/h이며, 외기를 낮추어도 재순환이 늘어 LAF 총 유입 풍량은 변하지 않았다고 방법절에 명시한다. TAF 초기 2533 m³/h는 모두 외기였다. 팬 전력계에서 시작/종료 kWh를 측정했다. https://doi.org/10.1016/j.jhin.2021.06.009 ; https://findresearcher.sdu.dk/ws/files/185027904/1_s2.0_S0195670121002425_main.pdf

| 조건 | 팬 계량 에너지 중앙값 kWh/모의 수술(범위) | 0.5–10 μm 입자 중앙값(천 개/m³) | 5–10 μm 중앙값(천 개/m³) |
|---|---:|---:|---:|
| LAF 외기 100% | 1.85 (1.66–2.03) | 21 | 0.6 |
| LAF 외기 50% | 1.12 (0.95–1.31) | 25 | 1.3 |
| TAF 외기 100% | 1.54 (1.53–1.83) | 224 | 11 |
| TAF 외기 50% | 0.75 (0.73–0.87) | 174 | 8.0 |

출처: 원문 Tables IV–V. https://findresearcher.sdu.dk/ws/files/185027904/1_s2.0_S0195670121002425_main.pdf . 입자 측정 28.3 L/min, 측정기 채널 0.3/0.5/1/3/5/10 μm, 수술 중 50분 측정. 공개 표는 일부 채널을 두 묶음으로 집계한 것이다. 모든 개별 채널 시계열 not found.

저자는 LAF 41%, TAF 51% 에너지 절감을 보고한다. 다만 LAF의 정화 유동 자체는 유지되었고, TAF는 큰 입자 기준을 매번 넘겼다고 결과를 기술한다. 중앙값이 비슷하거나 통계적으로 유의한 차이가 없다는 사실은 비열등성 증명이 아니다. LAF의 큰 입자 관측 범위도 저자가 채택한 2.9천 개/m³ 기준을 초과하는 값이 포함된다. 따라서 절감 표를 동일 청정도 합격 데이터로 선언하지 않는다. 환자 감염 위험과 공기입자/CFU 사이 관계 또한 별도 문제이다. 반도체 표면 결함률을 여기에 대입하는 근거는 not found. 제조 전이: MAU 외기 저감과 국소 FFU 보호류 유지 조합을 별도의 제어 후보로 추가하되 실제 공정 배기 및 압력 유지 필요량은 독립 측정한다.

### 4.2 일반 건물 필터: 풍량·저항·전력의 조건부 관측

Kyungjoo Cho, Chang-U Chae, Dongwoo Cho, Taeyeon Kim(2021), Sustainability 13(18), 10119. 한국 주거용 열회수 환기장치의 필터와 유량·방별 운전경로를 바꾸는 시험. HEPA 교체 때 동일 명목 환기 설정에 대해 프리필터 대비 전력 증가율을 보고하였다.

| 명목 환기량 h⁻¹ | HEPA 전력 증가율 범위 | 평균 |
|---:|---:|---:|
| 0.5 | 13.5–17.5% | 16.1% |
| 1.0 | 11.8–16.0% | 13.8% |
| 1.5 | 16.8–41.3% | 30.1% |

가장 큰 41.3%는 전 방, 요구 풍량 235 m³/h 조건이다. 분모는 해당 동일 명목 조건의 프리필터 장착 HRV 전력이다. 표 5에는 실제 유량, 필터 압력손실, 전력이 함께 제시된다. 실측 HEPA 필터 저항과 풍량을 C105에 복사하는 대신 유로·필터·설정별 시험 설계를 채택한다. 산업용 HEPA와 주거 HRV의 정압 여유와 풍량은 다르므로 보편적 절감률 not found. https://doi.org/10.3390/su131810119 ; https://www.mdpi.com/2071-1050/13/18/10119

Finn Felix Duill, Florian Schulz, Aman Jain, Berend van Wachem, Frank Beyrau(2023), Atmosphere 14(9), 1437. 186 m³ 교실용 HEPA 공기청정기 비교에서 3개 대형 장치를 190일×8h 운전한 결과, 입자 개수 농도 감소 성능 변화가 −3%에서 −34%까지 장치별로 달랐다. 필터 차압 측정 및 팬 조정을 한 장치는 순환량 감소를 약 3% 이내로 억제했다고 보고한다. 장치 토출 방향에 따라 실내 감쇠 성능도 달랐다. 이 수치는 해당 장치와 교실 환경의 장기간 실측이며 실제 제조 구역의 필터 수명 계수는 아니다. https://doi.org/10.3390/atmos14091437 ; https://www.mdpi.com/2073-4433/14/9/1437

### 4.3 2023–2026 청정 공기 효율 기준 및 시험

미국 DOE 2023 final rule 및 10 CFR 430.32(ee)는 일반 실내용 공기청정기에서 PM2.5 CADR 10–600 cfm 제품에 적용되는 IEF 기준을 두었다. 2025-12-31 이후 제조 제품의 해당 구간별 최소는 각각 1.9(10≤CADR<100), 2.4(100≤CADR<150), 2.9(150 이상) PM2.5 CADR/W이다. 이는 통합 시험계수이므로 특정 팬의 순간 효율 η나 클린룸 의무 기준이 아니다. https://www.govinfo.gov/content/pkg/FR-2023-04-11/html/2023-06499.htm ; https://www.law.cornell.edu/cfr/text/10/430.32

K.M. Keene, A. Ormanova, J.R. Tuenge, M.K. McNulty, G.E. Arnold(2026), PNNL-38694, 2026-05-22 기관 등록, PDF 표지 2026-02-10. 34개 상품 검토 중 7개를 선정하여 각 저·중·고속 조건의 CADR와 전력을 시험했다. 장치 최고 설정 제품 비교 표의 측정 m-CADR/W는 4.8–9.6 cfm/W이고, 제조사 표시값 및 입자별 CADR과 구분한다. 기관 페이지는 AC-7 시험, PDF 슬라이드의 방법절은 AC-1 절차로 표기하며 원시 시험 프로토콜 확인 전 둘을 동일한 것으로 단정하지 않는다. 보고서는 저속일 때 서비스량도 낮아지며 장치 간 성능이 달라지는 점을 보여준다. https://www.pnnl.gov/publications/laboratory-testing-portable-air-cleaner-products-energy-efficiency-and-clean-air ; https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf

| 전이 대상 | 그대로 전이 가능한가? | 사유/근거 |
|---|---|---|
| 정화 서비스/W, 장치별 속도 맵 | 방법 전이 가능 | PNNL 실험 https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf |
| 필터 저항과 효율의 독립 측정 | 구조 전이 가능 | 산불 연기 실험 https://doi.org/10.1111/ina.13163 |
| 수술실 외기 저감률, 교실 효율 수치 | 직접 전이 불가 | 국소 보호·오염원·공기 경로 상이 https://doi.org/10.1016/j.jhin.2021.06.009 ; https://doi.org/10.3390/atmos14091437 |
| 상업 건물 덕트 정압·제어 주기 | 초기 구조만 전이 | 일반 VAV 지침 https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_s_20240229.pdf |
| 건강 목적 PM2.5 질량, CO2, 감염 에어로졸 기준 | 제조 입경별 개수 한계로 전이 불가 | 제어 대상 상이 https://doi.org/10.1080/23744731.2025.2539048 ; https://www.iso.org/standard/14644-1 |
| 수율, 웨이퍼 결함의 허용 위험 및 국소 오염 임계치 | not found | 실제 공정별 별도 계측 필요 |

## 5. (d) 공개 검증 자료, 접근 조건, 빈칸

| 자료 | 확인된 계측 또는 자료 | 이용 조건·제한 | C105에서 쓸 수 있는 검증 |
|---|---|---|---|
| EPA Holder 등 2022, DOI 10.23719/1527973 | 설계별 CADR, 전력, 비용, 소음 XLSX 공개 등록. 논문에 별도 필터 차압 시험 수치 | public; EPA ScienceHub license 링크 제공. 파일 내부의 모든 열 및 원시 동기화 여부는 미확인 | CADR–전력 응답, 청정/연기/먼지 부하의 별도 회귀 반례 |
| PNNL-38694 2026 | 7개 제품 3속도 시험, 입자 종류별 CADR·전력, 조합별 총 공급량·전력 | 공개 PDF, 명시적 재배포 라이선스 not found; 원시 시험 시계열과 필터 차압 not found | 속도·대수 최적화, 다른 제품 보류 |
| Marsault 등 2021 | 전력계 kWh와 입자 계수기의 입경 묶음, 32개 모의 수술의 요약 | 논문 CC BY, 필터 차압·전체 개별 시간 자료 not found | 팬 에너지와 보호 성능을 분리 판정하는 사례 |
| Cho 등 2021 | 표 5의 필터별 압력손실 Pa, 전력 W, 실제 유량 | CC BY, 방 입경별 계수와 동기화된 원시 자료 not found | 동일 설정·다른 필터 저항과 팬의 운전점 |
| Duill 등 2023 | 교실 입자 개수 농도 감소, 장기간 로딩·팬 보정 비교 | 공개 논문 페이지, 웹 원문 재열람 429; 모든 계측의 원시 파일과 라이선스 세부 not found | 저항/유량/효율 장기 drift |
| Ra 등 2025 | 실제 교실 MPC와 ERV 에너지, 농도 충족 시간 비율 | 원자료 미공개(저자 명시) | 제어 구조와 비교기간 참고만 |
| Pistochini 등 2026 | 두 교실 교차 시험, 실내외 PM2.5·CO2, HVAC/PAC 제어 | 출판사 공개 기사 검색 결과의 본문·표 일부; 원시 동기화 파일/필터 차압 not found | 외생 상태·신호 지연·수동 개입 처리 |
| BOPTEST | 공개 Modelica/FMI 기반 건물 emulator, 기준 제어, API, KPI | 공개 프로젝트; 각 버전·시험 사례의 라이선스 확인 필요. 현장 실측 데이터가 아님 | 동일 조건 정책 평가 harness, checkpoint와 KPI 분리 |

원문·다운로드·접근 URL(각 자료):
- EPA 카탈로그 https://catalog.data.gov/dataset/dataset-for-diy-air-cleaner-efficacy-testing ; DOI https://doi.org/10.23719/1527973 ; XLSX 직접 링크 https://pasteur.epa.gov/uploads/10.23719/1527973/DIY%20Data%20Tables%20and%20Dictionary%2020220926.xlsx ; 조건 https://pasteur.epa.gov/license/sciencehub-license.html ; 논문 https://doi.org/10.1111/ina.13163
- PNNL https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf
- Marsault https://findresearcher.sdu.dk/ws/files/185027904/1_s2.0_S0195670121002425_main.pdf ; CC BY https://creativecommons.org/licenses/by/4.0/
- Cho https://doi.org/10.3390/su131810119
- Duill https://doi.org/10.3390/atmos14091437
- Ra https://doi.org/10.1080/23744731.2025.2539048
- Pistochini https://doi.org/10.1080/23744731.2026.2664366
- BOPTEST https://ibpsa.github.io/project1-boptest/ ; https://www.energy.gov/cmei/buildings/boptest-building-operations-testing-framework

이번 조사에서 EPA XLSX의 공개 다운로드 주소와 메타데이터는 확인했지만 바이너리 파일을 내려받아 모든 셀을 읽지는 못했다. 따라서 공개 원자료 후보로 등록하되 정확한 열 구성을 추정으로 기재하지 않는다. PNNL 조합 표는 PDF 이미지로 확인했다. PNNL의 다른 일부 페이지, Eurovent, 수술실 PDF의 이미지 조회에서 캐시 오류가 있어 텍스트 추출 결과로 보완했다. Wiley, MDPI, Taylor & Francis의 일부 원문 재열람에서 403/429/캐시 오류가 발생했으므로 해당 논문은 검색 결과에 노출된 초록·본문·표와 기관 기록이 지원하는 범위만 사용하였다. 모든 원자료를 확보해 독립 재분석했다는 주장은 하지 않는다.

통합 공개 자료에 대한 판정: metered fan power + Δp_filter + size-resolved room counts + Q + 공정 모드 + 시간 동기화가 모두 있는 완전한 제조 데이터셋 **not found**. 팬 측정/저항 시험/실내 카운트 부분 자료를 각각의 하위 모델에 사용한다. 전체 에너지–청정 성능의 실제 공동 검증은 별도 현장 시험을 요구한다.

## 6. (e) 재현 비교: 2026 PNNL의 청정 공기량이 거의 같은 조합

### 6.1 검증하려는 가설 및 지표

일반 C105의 Loomans 보류 반례를 반복하지 않는다. 이번에는 독립 제품에서 풍량 감축 및 병렬 대수 증가의 에너지 절감비를 이식할 수 있는지 검사한다. PNNL PDF 16쪽 표시 슬라이드(0-based page 16)의 조합 표를 사용한다. 표는 장비 시험값을 토대로 여러 대를 합산한 계산이지 해당 개수의 장치를 같은 방에 실제로 설치해 동시에 측정한 실험은 아니다. 원문 보고서의 예시 교실은 중앙 공조를 제외하고 약 790 cfm의 추가 정화 서비스를 필요로 한다. https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf

제안 원단위:

$$I_{occ}=\frac{E_{fan}}{\int_{T}\sum_z V_z o_z(t)\,dt_h}$$
$$I_V=\frac{E_{fan}}{\sum_z V_z}$$
$$ACH_{clean}=\frac{CADR[\mathrm{m^3/h}]}{V[\mathrm{m^3}]}$$

o_z는 해당 평가 구역 점유 상태 0/1(제품 노출과 구분), dt_h는 시간 h, V_z는 고정 정의한 서비스 체적 m³. I_occ 단위 kWh/(m³·h), I_V 단위 kWh/m³/평가기간, ACH_clean h⁻¹. 분자는 무재실·준비·회복·대기까지 평가 기간의 전체 팬 전력을 포함한다. 분모 0이면 I_occ를 not applicable로 표시하고 E와 I_V를 제공한다. 점유 체적시간을 줄여 인위적으로 절감한 것으로 보이지 않도록 동일 작업 일정과 체적을 고정한다.

청정 공기량이 거의 같다고 해서 방 청정도가 반드시 같지 않다. 완전혼합, 같은 입경별 발생·유입·자연 침착, 동일 초기 농도, 같은 크기별 유효 CADR를 조건으로 할 때만 동등 농도 궤적을 추론할 수 있다. PNNL 표에는 m-CADR라는 집약 지표가 있으나 제조의 모든 입경별 공간 카운트와 필터 부하가 없다. 따라서 아래는 **matched clean-air service의 대용 비교**이며, 실제 matched cleanliness 실측은 not found.

### 6.2 원자료와 계산 조건

선택한 25-PAC-2(보정)와 25-PAC-6(보류)에서 모두 높은 속도 2대와 낮은 속도 다대 조합을 비교한다. 두 제품에서 조합 총 CFM 차이가 약 2% 이내다. 이는 이미 공개 표를 본 후 선택한 사후 보류 예시로 독립 블라인드 검증을 주장하지 않는다. 비교의 목적은 장치별 효율 곡선 대신 공통 절감률을 복사하는 단순 모델을 기각하는 것이다.

가정: 추가 정화 서비스 하한 790 cfm(원 연구 예시), 동일 가상 방 100 m³, 8시간 점유·운전, 중앙 공조 및 다른 오염 제거는 동일하여 본 장부에서 제외. 환산 1 cfm≈1.69901 m³/h. 100 m³와 8h는 연구의 실제 방 크기나 시간으로 주장하지 않는다. 원자료는 PNNL 조합표의 총 CFM과 총 W이며, 아래의 에너지·원단위·상당 환기량은 재계산이다. 전력은 팬만을 분리한 값이 아닌 PAC 전체 전기 입력을 합산한 값이므로 실제 클린룸의 팬 계량 경계와 구별한다. https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf

| 제품 / 정책 | 대수×속도 | 총 CADR cfm | 총 입력 W | 상당 ACH h⁻¹(가상 V) | E kWh/8h | I_occ kWh/(m³·h) | I_V kWh/m³/8h |
|---|---|---:|---:|---:|---:|---:|---:|
| 보정 PAC-2 기준 | 2×고 | 827 | 85.8 | 14.05 | 0.6864 | 0.000858 | 0.006864 |
| 보정 PAC-2 후보 | 8×저 | 841 | 39.5 | 14.29 | 0.3160 | 0.000395 | 0.003160 |
| 보류 PAC-6 기준 | 2×고 | 830 | 153.0 | 14.10 | 1.2240 | 0.001530 | 0.012240 |
| 보류 PAC-6 후보 | 15×저 | 831 | 86.7 | 14.12 | 0.6936 | 0.000867 | 0.006936 |

원출처: PNNL-38694 슬라이드 조합표 https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf . PAC-2 절감률 53.96%, PAC-6 절감률 43.33%는 위 입력 W로부터 계산했다. 비용에서는 같은 방향이 아니다. PNNL의 가정된 5년 총비용 표에서 PAC-6 저속 15대 $27,150, 고속 2대 $9,990이다. 설치 대수와 교체·구매 비용을 무시할 때만 에너지 우선 순위와 총비용 순위가 같은 것으로 간주할 수 있다. 실제 공장 비용에 위 금액을 복사하지 않는다.

### 6.3 단순 전이 모형의 보류 판정

M_A0: 모든 제품이 보정 제품과 같은 저속 대수 조합 전력비 r을 가진다고 가정하는 모형. M_A1: 제품별 상태·풍량·전력 맵을 이용하는 권고 모형. M_A1의 별도 독립 예측값은 not found(표의 관측 전력을 다시 읽으면 검증이 아니다).

$$r_A=39.5/85.8=0.460373$$
$$\widehat P_{6,low}=r_A\cdot153=70.4371\,W$$
$$e_{rel}=\frac{|70.4371-86.7|}{86.7}\approx18.76\%$$

보류 PAC-6의 실제 후보 조합은 86.7 W, 예측은 약 70.44 W. I_occ 예측 약 0.00070437 kWh/(m³·h) 대 관측 기반 0.000867이다. 사전 계약의 예시 10% 절대 상대오차로 판단하면 실패한다. 이 10%는 설계자가 정한 임의 데모 기준이지 PNNL이나 ISO의 요구가 아니다. 다대 저속이 항상 비경제적이라는 결론도 아니며, 장치별 시험맵 없이는 절감량 예측 정확도를 보장할 수 없다는 결론이다.

재현 코드(외부 라이브러리 불필요; 위 가정과 슬라이드 수치 사용):

~~~python
V, h = 100.0, 8.0
cfm_to_m3h = 1.69901
rows = [
    ("PAC2-high", 827, 85.8),
    ("PAC2-low", 841, 39.5),
    ("PAC6-high", 830, 153.0),
    ("PAC6-low", 831, 86.7),
]
for label, cadr, W in rows:
    E = W*h/1000
    print(label, round(cadr*cfm_to_m3h/V, 2),
          round(E, 4), round(E/(V*h), 8), round(E/V, 6))
    assert cadr >= 790
r = rows[1][2]/rows[0][2]
p_hold = r*rows[2][2]
err = abs(p_hold-rows[3][2])/rows[3][2]
print("prediction W, relative error", p_hold, err)
for high, low in [(rows[0], rows[1]), (rows[2], rows[3])]:
    print("energy saving", 1-low[2]/high[2])
    print("service mismatch", abs(low[1]-high[1])/high[1])
print("M_A0 pass:", err <= .10)
~~~

### 6.4 입경별 청정 서비스가 실제로 같은 시험의 계약

수술실의 공개 표는 입자 개수와 팬 에너지를 같이 보여주지만 각 반복의 체적시간·동기 입경별 자료 및 필터 차압이 부족하며, 위 PNNL 예시는 청정 공기량 대용이다. 따라서 제조 C105의 최종 승인은 다음 독립 실측으로만 한다.

- 기준 B: 현재 승인된 풍량·팬 운전 및 동일 생산계획. 후보 A: 필터 상태·유로·대수를 반영한 제어. 같은 작업면 보호와 품질 요구, 초기 필터/농도 상태, 외생 오염 또는 반복 가능한 주입 조건을 고정한다.
- 보정: 장치별 Q–Δp_filter–P 전력 맵, 오염원 독립 발생률, 입경별 자연 감쇠 및 실제 제거율, 국소 위치별 차이를 얻는다. 운전점과 필터 상태를 교차시켜 유량 변화와 로딩 효과의 식별을 확보한다.
- 진짜 보류: 다른 필터 로딩 기간(신품/중간/교체 직전 중 보정에서 제외한 상태), 다른 공정·교대조, 별도 팬 또는 다른 구역을 블라인드로 잠근다. 제어기와 학습 모델은 보류 평가 전에 버전을 고정한다. 인접 시계열 행의 무작위 분할로 누설시키지 않는다.
- 현장 비교는 동일 외생 조건을 가능한 범위에서 짝짓거나, 교대 순서를 무작위/균형 배정해 시간·오염원 차이를 완화한다. 시뮬레이션의 동일 시드와 실제 현장의 짝 비교를 구별한다. 2026 교실 교차 시험의 설계 참조: https://doi.org/10.1080/23744731.2026.2664366
- 제안 판정: 모든 중요 구역·입경의 상한 L_z,b, 규정된 작업면 풍속, 방 차압, 배기·열습도, 회복 시간 제약을 만족해야 한다. 같은 청정 등급이라는 이유만으로 동일 성능으로 인정하지 않는다. 후보의 피크·초과 지속 시간·상위 분위수·회복 및 측정 불확실성을 사전 계약의 비열등 한계 내로 제한한다.

정량 계약 예시(전부 제안): 입경별 초과율

$$U_{z,b}=\frac{\sum_k o_z(t_k)\Delta t_k\mathbf1\{C_{z,b,k}>L_{z,b}\}}{\sum_k o_z(t_k)\Delta t_k}$$

단위는 무차원. 분모 0이면 NA로 기록하고 제품 노출 상태를 별도 보고한다. 측정 누락을 합격으로 세지 않는다. 청정 제약이 하나라도 미달하면 I_occ가 낮아져도 승인하지 않는다.

$$\Delta I_i=I_{A,i}-I_{B,i},\qquad \overline{\Delta I}=n^{-1}\sum_i \Delta I_i$$

i는 독립 시험일/시드 쌍, n은 쌍의 수. 짝별 분포와 불확실성을 공개하고, 평균 차이의 신뢰구간을 독립 단위로 평가한다. 단순히 모든 시계열 행을 독립 관측으로 취급하지 않는다. 에너지 예측에는 NMAE=Σ|P_hat−P|/ΣP, 기간별 상대 오차를 둘 다 사용하고, 초기 데모의 허용 한계는 10%로 제안하되 실제 장비·목적의 계측 오차를 반영해 승인 전 결정한다.

**무효화 조건:** 보류 실측 전력 오차가 한계를 넘거나, 장치·필터를 바꿀 때 실제 에너지 변화 방향 또는 후보 순위가 틀리거나, 입경별 최악 위치 피크나 회복을 지속적으로 과소 예측하거나, 동일 생산량·점유 체적·청정성 조건에서 실제 원단위 절감이 확인되지 않거나, 필터가 부분 열화되어도 차압 정상만으로 안전 판정을 하면 제안 방법을 승인하지 않는다. 청정도 불합격과 에너지 예측 불합격은 서로 다른 사유 코드로 보존한다. 정확한 제조 청정도 일치 실측 결과: not found.

## 7. BOPTEST에서 가져올 검증 인프라와 구현 순서

David Blum, Javier Arroyo, Sen Huang, Ján Drgoňa, Filip Jorissen, Harald Taxt Walnum, Yan Chen, Kyle Benne, Draguna Vrabie, Michael Wetter, Lieve Helsen (2021), Journal of Building Performance Simulation, Building optimization testing framework (BOPTEST) for simulation-based benchmarking of control strategies in buildings, DOI 10.1080/19401493.2021.1986574. 기준 제어를 내장한 Modelica 에뮬레이터, 반복 실행 환경, 표준 API와 KPI를 제공하여 제어 알고리즘을 동일 조건에서 평가한다. 공식 사이트는 Modelica 및 FMI 기반임을 명시한다. https://eta.lbl.gov/publications/building-optimization-testing ; https://doi.org/10.1080/19401493.2021.1986574 ; https://ibpsa.github.io/project1-boptest/

공통 물리 엔진에 옮길 것은 BOPTEST의 특정 건물 열 모델이나 쾌적성 한계가 아니라 독립적인 평가 인터페이스다. 기존 C105의 AirNetwork/FanElectricPower/FilterResistance/ZoneParticleBalance 구성에 다음 항목을 보완한다(제안).

| 구현 순서 | 추가할 요소 | 입력/출력 및 검증 |
|---|---|---|
| P0 | FilterServiceState | R_f·η_b·bypass·age 분리, 교체·열화 독립 이벤트; 저항과 효율의 엇갈리는 반례 |
| P0 | ServiceMeter | 팬 유효 W, Q, Δp_filter, Δp_fan, Δp_room, size bin, count, sample volume, 측정 위치·시간·경계 |
| P0 | LocalDemand/SharedService 계약 | 공정별 요구와 실제 전달값을 분리하고 중요 구역 요청은 무시하지 않음 |
| P1 | FanDispatch 후보 | off/low/medium/high 또는 연속 곡선, 가동 대수, 분기 압력, 불능 후보 판정 |
| P1 | Rule baseline | 정격/현재 승인 제어, 수요 기반 trim-and-respond; 센서 stale·override·safe fallback 저장 |
| P1 | Replay benchmark | initialize/advance/measure/KPI와 save/restore, 시드·모델 버전·외생 일정 고정 |
| P2 | Robust MPC 및 잔차 보정 | 보류에 대한 전력·서비스 예측 및 제어 제약 비교; 룰 기준을 이기지 못하면 미채택 |
| P2 | 필터 수명 장부 | 교체 이벤트, 필터 압력 기여 kWh, 전체 팬 kWh, 경제성 따로 계산 |

스키마 추가(제안, 단위 명시): control_group_id, shared_meter_id, zone_id, critical_request, service_bin_um, delivered_cadr_m3_s, q_oa_m3_s, q_recirc_m3_s, q_exhaust_m3_s, fan_mode, fan_active_count, rpm, dp_fan_pa, dp_filter_pa_at_q_ref, q_ref_m3_s, dp_room_pa, filter_eta_by_bin, bypass_fraction, loading_mass_kg, occupied, exposed_product, sample_volume_m3, count_raw, sample_timestamp_s, sensor_age_s, quality_flag, override_flag, fan_power_W, cumulative_fan_kWh, meter_boundary, source_url, calibration_split, version, allowed_envelope.

공유 팬 전력은 고유 계량 경계별로 한 번만 적산한다. 여러 공정의 요구가 동시에 바뀌면 한 공정에 배분하는 회계 비용은 물리적 한계 비용이 아닐 수 있다. 공정 i의 반사실 한계 에너지(제안)는 ΔE_i=E(u_all)−E(u_without_i), 동일 외생 조건과 안전 제약에서 재실행한 결과이다. 각 공정의 한계값 합이 시설 총 전력과 일치할 필요는 없다. 배분과 총계는 별도 필드를 사용한다. BOPTEST가 제공하는 표준 제어점 및 KPI 기반 비교 구조 참고: https://www.energy.gov/cmei/buildings/boptest-building-operations-testing-framework

## 8. 확립·관행·미확정 결과의 최종 구별

- 확립: 동일 조건 감쇠에서 배경 제거를 빼서 CADR를 추정하는 방법, 공기동력과 압력손실·유량·효율의 관계, 계측 단위 변환. https://doi.org/10.1111/ina.13163 ; https://www.eurovent.eu/wp-content/uploads/publications-files/eurovent-rec-4-24-energy-consumption-evaluation-2023-en-update-1.pdf
- 일반 관행: 실제 필터 운영조건을 반영한 에너지 산정과 상태/시간 교체, VAV 구역 요청 기반 정압 리셋, 건물 제어 벤치마킹. https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/ ; https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_s_20240229.pdf ; https://doi.org/10.1080/19401493.2021.1986574
- 실측 조건부: 수술실 국소 유동 유지 외기 저감, 필터 전력 변화, 입자 계수 감소 성능의 장기 열화, 교실 제어 개선, PNNL 장비 시험. https://doi.org/10.1016/j.jhin.2021.06.009 ; https://doi.org/10.3390/su131810119 ; https://doi.org/10.3390/atmos14091437 ; https://doi.org/10.1080/23744731.2025.2539048 ; https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf
- 미확정: 저속 다대 조합의 실제 공동 공간 CADR, HEPA 효율 열화의 재료별 계수, 최적 제어 알고리즘이 공장 환경에서도 동일 순위를 가지는지, 청정도와 장기 제품 수율의 인과 연결. not found.
- 조사 한계: 실제 제조 설비가 제공되지 않았고, 일부 전문 접근·PDF 이미지 조회 실패 및 EPA XLSX 미다운로드가 있다. PNNL 비교는 공개 표의 사후 보류이며 실제 동일 청정도 실험이 아니다. 검증 허용 오차, 가상 체적, 시간 및 후보 선정은 본 보고서에서 명시적으로 정한 가정이다. 정량 실측 정확도 승인이나 안전 보증은 하지 않는다.

## 9. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| ID | 우리 사례에서 바꿀 사항 | 출처 URL |
|---|---|---|
| C105-A01 | Q_set뿐 아니라 입경별 전달 정화 서비스와 실제 Q를 기록 | https://doi.org/10.1111/ina.13163 ; https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/241_2023_a_20241021.pdf |
| C105-A02 | 필터 저항·효율·누설 상태를 분리하여 차압 정상만으로 합격하지 않음 | https://doi.org/10.1111/ina.13163 ; https://doi.org/10.3390/atmos14091437 |
| C105-A03 | 실제 팬 운전모드와 수명·교체 방식별 압력손실 에너지 적산 | https://www.eurovent.eu/wp-content/uploads/publications-files/eurovent-rec-4-24-energy-consumption-evaluation-2023-en-update-1.pdf ; https://doi.org/10.3390/su131810119 |
| C105-A04 | 국소 보호류·외기·재순환·배기 요구를 따로 전달 | https://doi.org/10.1016/j.jhin.2021.06.009 |
| C105-A05 | 장치 대수/속도 조합을 청정 서비스 제약 하에서 비교하고 비용과 에너지를 분리 | https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf |
| C105-A06 | 공용 팬은 구역 요청 기반 정압 리셋을 기준 정책으로 구현, 중요 요청 미무시 | https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_s_20240229.pdf ; https://doi.org/10.20357/B77G80 |
| C105-A07 | 교란·예보 지연·수동 변경을 보존하고 룰 제어 대비 MPC의 독립 성능 시험 | https://doi.org/10.1080/23744731.2025.2539048 ; https://doi.org/10.1080/23744731.2026.2664366 |
| C105-A08 | EPA 공개 XLSX, HRV 표, 수술실 입자·전력 표를 각각 다른 하위 모델 검증에 사용 | https://doi.org/10.23719/1527973 ; https://doi.org/10.3390/su131810119 ; https://doi.org/10.1016/j.jhin.2021.06.009 |
| C105-A09 | 같은 정화량·점유 체적시간 조건의 대수 조합 예제로 공통 절감률 전이를 기각; 실제 matched cleanliness는 별도 실측 | https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38694.pdf ; https://doi.org/10.1016/j.jhin.2021.06.009 |
| C105-A10 | 기준 제어, 시험 시나리오, 독립 보류, 공통 API·KPI의 평가 harness 도입 | https://doi.org/10.1080/19401493.2021.1986574 ; https://ibpsa.github.io/project1-boptest/ |
