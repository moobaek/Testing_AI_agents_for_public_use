---
id: X047-webgpt-adjacent
question_id: X047
domain: manufacturing-processes
source: webgpt-adjacent
title: 전지 초기 활성화와 후속 수명
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #24 — 전극 제조 이후 활성화 공정의 생산능력과 제품 수명이 서로 연결되도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X047 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X047 이웃 분야·최근 동향 연구보고서 — 화성을 조기 관측 기반의 지연 품질·신뢰성·공정 최적화 문제로 다루기

- 기준일: 2026-11-28
- 대상: TAKT의 배터리 제조 공정 어댑터와 공통 물리 엔진
- 조사 방식: 일반 채팅에서 웹 검색 및 출판사, 저자·기관 저장소, 공식 지침, 데이터 원본 확인. Deep Research 미사용.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X047/webgpt.md (master, 읽은 blob SHA 98c0b40de71db439fd6b386ff9e17beba08ba751). 기존 보고서의 SEI 세부 유도식, 화성 실험 비교 및 일반 검증안을 다시 쓰지 않고, 다른 산업에서 얻을 수 있는 설계 변경점에 집중한다. 사용자 지정 데이터와 직접 화성 연구는 경계조건 확인을 위해 필요한 만큼만 재인용한다.
- 판정 표기: **확립**은 정의·수학적 결과 또는 명시된 조건의 직접 관찰, **관행**은 조건이 있는 산업적 방법, **논쟁/제한**은 일반화·인과·메커니즘이 검증되지 않은 부분, **제안**은 TAKT 적용 설계, **not found**는 이번 조사에서 찾거나 독립 확인하지 못했다는 뜻이다.

## 0. 결론: 축약 모델은 가능하지만, 초기 지표를 수명의 대체 판정으로 승격하면 안 된다

배터리 화성의 다른 산업에서의 대응 문제는 가공속도와 피로수명, 반도체 설비센서와 지연 계측, 제약 제조의 공정 중 분석과 최종 품질검사, 신약의 조기 대리지표와 장기 임상 결과, 소재 탐색의 저렴한 모사와 비싼 실제 실험이다. 공통 구조는 **공정 설정을 결정한 시점과 실제 품질·수명이 확인되는 시점 사이에 큰 간격이 있다**는 것이다. 이 대응관계는 본 보고서의 해석이며, 물리계수의 산업 간 동일성을 주장하지 않는다.

새로 도입할 핵심은 다음 다섯 가지다.

1. 임상시험의 대리지표 검증: 셀 사이의 초기 신호-수명 상관과 레시피를 변경했을 때의 초기 신호-수명 효과 상관을 따로 평가한다. 초기 저항·ICE·전압곡선은 우수한 예측 변수일 수 있어도 조작 목표가 되는 순간 별도 인과 검증이 필요하다. Manyara et al., 2024, BMJ 386:e078525, https://doi.org/10.1136/bmj-2023-078525
2. 신뢰성 공학: 사용 중 열화 속도를 높이는 가속 시험과, 제품을 다르게 만드는 화성 단축은 다른 개입이다. 시간 축을 일정 배수로 줄여도 실패 종류와 분포 모양이 같은지 확인한다. NIST/SEMATECH, https://itl.nist.gov/div898/handbook/apr/section1/apr14.htm ; https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm
3. 반도체·제약 제조: 저렴한 공정 센서로 가상계측을 하고, 불확실하거나 분포 이동이 나타난 곳은 직접 시험을 추가한다. 모든 검사를 지우는 방식은 아니다. Han et al., 2025, IEEE Transactions on Semiconductor Manufacturing 38(2), 232–239, https://doi.org/10.1109/TSM.2025.3531920 ; ICH Q13, 2022, https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf
4. 통계: 반복 셀을 독립 레시피로 계산하지 않고, 계층화된 모집단 및 우측 검열을 고려한 수명 예측 하한을 산출한다. Candès, Lei & Ren, 2023, JRSS B 85(1), 24–45, https://doi.org/10.1093/jrsssb/qkac004 ; Dunn, Wasserman & Ramdas, 2023, JASA 118(544), 2491–2502, https://doi.org/10.1080/01621459.2022.2060112
5. 운영연구·제어: 화성 설정 탐색은 저충실도 계산, 조기 검사, 전체 수명시험을 구별한 비용·지연 제약형 다중충실도 최적화로 한다. 안전 제약은 목적함수에 벌점만 주는 것으로 대체하지 않는다. Folch et al., 2023, Computers & Chemical Engineering 172:108194, https://doi.org/10.1016/j.compchemeng.2023.108194 ; Krishnamoorthy, 2025, Journal of Process Control 152:103467, https://doi.org/10.1016/j.jprocont.2025.103467

**판정:** 연구·가상 공정 비교용으로 조건부 채택, 실제 셀 출하 승인 및 미검증 화학계 운전 결정에는 채택 보류. 이 보고서에서 TAKT의 모델을 실행해 얻은 수치나 실제 블라인드 검증 통과 결과는 없다.

## 1. 다른 산업이 같은 구조의 문제를 해결하는 방식

| 분야 | 대응 관계 | 2021–2026년 확인한 근거 | 가져올 것 / 가져오지 않을 것 |
|---|---|---|---|
| 의약품 제조 | 공정 센서 → 품질 속성 → 출하 | ICH Q13 Step 4, 2022; FDA 최종 가이던스 2023. https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products | 실시간 대체시험의 대표성 검증, 추적, 예외품 분리 / 약품의 법적 출하 절차를 배터리에 그대로 이식하지 않음 |
| 반도체 CMP | 센서·레시피 → 물리 계측치 → 재보정 | Han, Miller, Moyne, Vogl, Penkova & Jia, 2025, IEEE TSM. https://doi.org/10.1109/TSM.2025.3531920 | 가상계측, 동적 표본추출, 설비별 드리프트 감시 / 수명 레이블은 CMP 제거율보다 훨씬 늦게 들어오므로 즉시 온라인 교정 가정 금지 |
| 임상시험 | 치료 → 조기 바이오마커 → 환자 장기 결과 | Manyara et al., 2024, BMJ, SPIRIT-Surrogate. https://doi.org/10.1136/bmj-2023-078525 ; CONSORT-Surrogate https://doi.org/10.1136/bmj-2023-078524 | 개체 수준 및 개입 수준의 대리지표 타당성 / 의료 임상 결론·임계값의 직접 이식 금지 |
| 전자·기계 신뢰성 | 온도·하중·습도 → 손상 → 고장 | NIST 가속 시험 핸드북; 최근의 측정오차·경쟁고장 고려 ADT 논문(2024), Applied Stochastic Models in Business and Industry 40(4), 1125–1152. https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm ; https://doi.org/10.1002/asmb.2878 | 고장 원인별 가속 인자, 검열 설계 / 온도가 높으면 모든 실패가 같은 배수로 빨라진다는 가정 금지 |
| 재료·적층 제조 | 시험 조건 → 다목적 재료 성능 | Liang et al., 2021, npj Computational Materials 7:188, https://doi.org/10.1038/s41524-021-00656-9 ; Myung et al., 2025, Digital Discovery 4, 464–476, https://doi.org/10.1039/D4DD00281D | 단일 모델 우월성 가정 대신 반복 비교, 파레토 탐색 / 다른 재료의 최적점·반응계수 이식 금지 |
| 화학 공정 제어 | 조작량 탐색 → 제약 준수 → 경제 최적점 | Krishnamoorthy, 2024, IFAC-PapersOnLine 58(14), 893–898, https://doi.org/10.1016/j.ifacol.2024.08.450 ; 2025, J. Process Control, https://doi.org/10.1016/j.jprocont.2025.103467 | 빠른 보호 제어와 느린 레시피 탐색 분리 / 정상상태의 안전성 증명이 과도 화성 및 미래 내부 결함에도 성립한다는 주장 금지 |
| 의료기기 모델 신뢰성 | 계산모델 → 물리시험 대체 여부 → 위험 의사결정 | FDA 2023, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; Pathmanathan et al., 2024, PLOS Computational Biology 20(8):e1012289, https://doi.org/10.1371/journal.pcbi.1012289 | 사용 목적별 신뢰성 증거 등급 / 시뮬레이터 정확도만으로 규제 승인 선언 금지 |

표의 적용/금지 항목은 위 문헌에 근거해 만든 TAKT 설계 판단이다. 표의 분야별 논문이 배터리 화성을 직접 실험한 것은 아니다.

## 2. 임상시험의 대리지표: 초기 품질이 좋아 보이는 것과 레시피 변경의 장기 효과를 분리한다

### 2.1 문제 정의 및 사전 관측 계약

**가정:** 액체전해질 리튬이온 풀셀의 특정 소재·셀 구조를 하나의 도메인으로 정의한다. 시뮬레이터에는 작업물별 ID와 lot, 설비, 채널, 레시피, 시각을 남긴다. 향후 사용조건은 지정된 표준 시험 프로파일로 고정한다. 실제 제조 품질·안전 임계치는 사용자로부터 주어지지 않았다. 공장 승인값: not found.

| 기호/필드 | 단위·정의 | 입수 시점 및 역할 |
|---|---|---|
| r | 레시피 벡터: CC/CV 전류 A, 전압 V, 시간 s, 종료조건, 온도 K, 압력 Pa, 단계 순서 | 적용 전 개입 변수 |
| b, c | lot/설비/채널 ID 및 화학계, 전극 구성, 형식 | 적용 전 교란·층화 변수 |
| I(t), V(t), T(t), p(t) | 실측 A, V, K, Pa; 압력은 센서가 있을 경우 | 해당 시각 이후만 사용 |
| Q_{0,ref}, E_{0,ref} | 동일한 기준 방전시험의 Ah, Wh | 시험 종료 후, 실제 등급 전에 존재하는 경우만 |
| Q_{irr}, ICE | 동일한 비교 종점의 초기 비가역 전하 차 Ah 및 초기 쿨롱 효율 % | 대응 충·방전 완료 이후 |
| R_\tau, Z(\omega), Q(V) | Ω, 복소 Ω, Ah; SOC/주파수/온도/전류·시험조건 포함 | 펄스, EIS, 방전곡선 확보 뒤 |
| m | 위 관측 및 휴지 전압 변화, 온도/압력 특징 등; 각 원단위와 오차 보존 | 정의된 등급 전 마감 시각까지 |
| \pi | 이후 열화시험의 온도 K, 전류 A, 전압창 V, DOD 등 | 사전에 정한 사용 조건 |
| N_Q,N_E,J | 용량·에너지 기준 수명(사이클) 및 최초 실패 원인 코드 | 미래 결과(레이블), 등급 전 입력 금지 |

관측 종류와 제한의 직접 근거: Weng et al., 2021, Joule 5, 2971–2992, https://doi.org/10.1016/j.joule.2021.09.015 ; Cui et al., 2024, Joule 8, 3072–3087, https://doi.org/10.1016/j.joule.2024.07.024 ; Stock et al., 2022, Journal of Energy Storage 50:104144, https://doi.org/10.1016/j.est.2022.104144 ; 압력 추가 근거 Xu et al., 2025, J. Power Sources 652:237706, https://doi.org/10.1016/j.jpowsour.2025.237706 ; 에너지 수명 Preger et al., 2026, https://doi.org/10.1115/1.4071224 . 표 전체를 모든 데이터에서 이미 측정했다는 뜻은 아니다.

**제안:** 예측 서비스의 명시적 시간 인덱스는 r 선택 이전 P0, 화성 종료 P1, 선택 검사 완료 P1+, 장기 추적 P2로 구분한다. P0 모델은 미래 실측 m을 입력으로 받지 않는다. P1+에서만 이용할 검사라면 비용과 대기가 반드시 실제 시뮬레이션에 남아야 한다. 미래 용량 곡선 또는 전체 수명에서 역산한 특징은 데이터 누수 검사를 통과할 수 없다.

### 2.2 개체 수준 상관과 개입 수준 효과의 차이

Manyara et al. (2024, BMJ 386:e078525, SPIRIT-Surrogate) 지침은 개인별 대리지표와 목표 결과의 연관성, 그리고 치료가 대리지표에 미치는 효과와 목표 결과에 미치는 효과의 연관성을 구분할 것을 권고한다. https://doi.org/10.1136/bmj-2023-078525 ; https://www.bmj.com/content/386/bmj-2023-078525.full

배터리에 적용한 **제안**은 다음과 같다. lot 내 셀 i의 초기 지표 M_i와 수명 N_i의 관계는

$$
R_{\rm cell}=\operatorname{corr}(M_i,N_i\mid r,b,\pi)
$$

로 표시한다. 레시피 비교 g에서 기준 r_0 대비 후보 r_g의 효과는

$$
\Delta M_g=E[M\mid do(r_g),b,\pi]-E[M\mid do(r_0),b,\pi],
$$

$$
\Delta N_g=E[N\mid do(r_g),b,\pi]-E[N\mid do(r_0),b,\pi].
$$

$$
\Delta N_g=a+\beta\Delta M_g+u_g+\epsilon_g.
$$

M 단위는 선택 지표에 따라 Ω, Ah, 무차원 등; N과 a, u, epsilon은 사이클; beta는 사이클/M 단위. do는 동일한 모집단에 레시피를 부여하는 개입이며 단순 조건부 평균과 다르다. g는 독립적인 무작위 레시피 비교 단위다. 가중 회귀 시 효과 추정오차, 기준군 공유에 따른 공분산, lot 효과를 반영한다. 새 g의 효과 예측구간과 기울기 부호를 평가한다. M이 벡터이면 후보를 사전 선택하고 차원을 제한한다.

반례를 이해하기 위한 합성식(실험 결과 아님):

$$
M=A+U,\qquad N=1000+50U-30A.
$$

A는 레시피 개입 0/1, U는 무차원 잠재 소재 품질. 고정 A에서 M과 N은 양의 관계이지만, A를 0에서 1로 바꾸면 동일 U에서 M은 1 증가하고 N은 30 사이클 감소한다. 따라서 예측에 유용한 조기 특징을 최대화하는 제어가 장기 수명에 유리하다는 결론은 논리적으로 따르지 않는다.

직접 화성 연구에서는 Cui et al.의 특정 NMC532/흑연 실험에서 첫 충전 전류와 온도가 서로 다른 수명 메커니즘을 보였고, Weng et al.의 NMC111/흑연 연구에서 초기 저항이 수명과 관련됐지만 고온 팽창은 별도 위험이었다. https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1016/j.joule.2021.09.015 . 이는 대리지표 검증의 필요성을 지지하나 위 합성식의 계수를 검증하지는 않는다.

**거절 조건:** 개체 수준 MAE가 낮아도 새 레시피에 대한 효과 부호가 불일치하거나, 장기 위험이 증가하거나, 효과 예측 불확실성이 비열등성 경계를 넘으면 최적화 목표로 사용하지 않는다. 제조 현장에서 배터리 초기 지표의 다수 독립 개입 수준 메타분석, 대리지표 효과 경계의 보편 수치: not found.

## 3. 신뢰성 공학에서 이전할 물리·확률 축약식

### 3.1 시간·전하·에너지 보존과 모델 불확실성의 경계

기존 보고서와 호환되는 최소 적분 정의만 남긴다. 전류 충전 양수, 시간 초, 단자전압 V로 하고, I^+=max(I,0), I^-=max(-I,0).

$$
Q_{\pm}=\frac{1}{3600}\int I^\pm dt,\quad
E_{\pm}=\frac{1}{3600}\int VI^\pm dt.
$$

$$
Q_{\rm irr,obs}=Q_+-Q_-,\quad ICE=100Q_-/Q_+.
$$

Q는 Ah/셀, E는 Wh/셀, ICE는 %. 동일한 충·방전 종점에서 계산하며 Q_+=0이면 ICE 미정의. 가동 전후 SOC가 다르면 Q 차이를 모두 비가역 손실로 식별하지 않는다. 측정 적분과 장비의 누계값을 대조한다. 데이터 정의의 직접 근거: https://doi.org/10.1016/j.joule.2021.09.015 ; https://data.matr.io/8/ . 공장 AC 전력은 단자 에너지와 별개로 계량한다는 것은 TAKT 장부 설계 제안이다. 실제 회생 효율 및 온도조절 전력 계수: not found.

**제안:** 물리식의 오차와 계측 오차를 다음 상태공간 형태에서 분리한다.

$$
x_{k+1}=f_{\Delta t}(x_k,u_k;\theta)+w_k,\qquad
y_k=h(x_k,u_k;\theta)+v_k.
$$

x: SOC, 활성 Li 재고(Ah), SEI 유효두께(m), 저항(Ω), 온도(K) 및 필요시 압력·활성물질 손실; u=(I,V 설정,T 설정,단계 등), y=(V,T,기타 실측); theta는 교정 계수; w는 상태·모형 불일치, v는 계측 오차(각 벡터 원단위). 보존량의 오차를 임의 가산 잡음으로 생성하지 않고 보존 수지 또는 물리적으로 가능한 반응항에 넣는다. 표본 간격 Delta t는 초. x와 y 및 추정 신뢰구간을 구분 저장한다. 이 형태를 배터리 화성에 적용하는 것은 제안이며 반도체 OGP 및 제약 공정 모형 관리에서 얻은 계측·추정 분리 원칙이 근거다. https://doi.org/10.1109/TSM.2025.3531920 ; https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf

### 3.2 가속 열화의 기본 가정: 시간 변환은 같은 고장 메커니즘에만

NIST/SEMATECH의 신뢰성 핸드북은 정상 사용의 고장 과정이 고스트레스에서 시간만 압축되어 나타나는 경우에 물리적 가속 관계를 적용하고, 스트레스에 따라 새 고장 모드가 생기지 않도록 실험을 설계할 것을 명시한다. https://itl.nist.gov/div898/handbook/apr/section1/apr14.htm ; https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm

$$
t_u=AF\,t_s,\quad F_u(t)=F_s(t/AF).
$$

t_s,t_u는 스트레스/사용 조건에서의 고장 시간(동일 단위, h 또는 day), AF는 무차원, F는 누적고장확률. 단일 활성화 과정의 온도 가속 후보:

$$
AF(T_s,T_u)=\exp\left[\frac{E_a}{R_g}\left(\frac{1}{T_u}-\frac{1}{T_s}\right)\right].
$$

T는 K, E_a는 J/mol, R_g는 J/(mol·K). E_a>0이고 T_s>T_u일 때 AF>1이다. 같은 메커니즘에서 Arrhenius 수명이 온도에 따라 변한다는 가정 하의 유도식. https://www.itl.nist.gov/div898/handbook/apr/section1/apr15.htm

적용 조건: 고장 종류가 유지되고 분포 형상과 시간 스케일 관계가 실험에서 지지되는 경우. 예를 들어 Weibull 생존 S(t|T)=exp[-(t/\lambda_T)^k]에서 k는 동일하되 스케일 lambda_T만 달라지는 후보를 검사한다. k는 무차원, lambda_T는 시간. 온도에 따라 형태가 달라지거나 새로운 팽창·석출 모드가 발생하면 단일 AF를 기각한다. **화성 레시피 단축은 제품 초기 상태 자체를 바꾸는 제조 개입**이므로 AF를 그대로 적용하지 않는다. 이것은 문제 구조로부터 도출한 핵심 설계 판단이다.

### 3.3 SEI 성장식과 여러 손상 경로를 연결하는 최소 인터페이스

기존 보고서에 있는 반응-확산 SEI 후보를 다음처럼 모듈 경계로 요약한다(정확한 화학양론은 원 보고서 참조).

$$
\dot\delta=\frac{k_\delta(T,\eta)}{\delta+\delta_*},\qquad
L_{\rm SEI}=a_\delta(\delta-\delta_0).
$$

delta 및 delta_*는 m, k_delta는 m²/s, eta는 음극의 부반응 과전압 V, a_delta는 Ah/m, L_SEI는 SEI 관련 전하당량 손실 Ah/셀. 일정 계수일 때

$$
(\delta(t)+\delta_*)^2=(\delta_0+\delta_*)^2+2k_\delta t.
$$

이는 반응 저항과 확산 저항을 하나의 유효 길이 delta_*로 표현한 제안이다. 반응계수·확산·면적을 별도 측정하지 않으면 a_delta와 k_delta는 독립 식별되지 않을 수 있다. 직접 물리 근거 및 첫 화성에 대한 반증: Manmi, Tuchel, Kendrick & Brosa Planella, 2024, J. Electrochem. Soc. 171:100530, https://doi.org/10.1149/1945-7111/ad8548 . 초기 부반응과 장기 SEI 성장의 지배식이 항상 같다는 근거: not found.

대안으로 별도 상태 D_j를 도입한다. 신뢰성 분야의 손상누적 아이디어를 가져온 **제안식**이다.

$$
D_j(t)=D_j(0)+\int_0^t g_j(x(s),u(s);\theta_j)ds,\qquad j\in\{\mathrm{SEI,plating,LAM,gas}\}.
$$

D_j는 정의한 손상 단위(Ah, mol, mL 등)이며 서로 다른 단위를 그냥 더하지 않는다. g_j는 해당 단위/s. SEI와 비가역 손상 상태는 정의상 비음수 증가율을 갖도록 설계하되, 가역 금속 리튬 재삽입 또는 가스 배출을 나타내는 상태는 별도 생성·제거항을 둔다. 활성 리튬 재고와 용량 관측 사이의 변환은 전극 이용 범위에 의존하므로 모든 손상을 Ah로 더하는 단일식으로 강제하지 않는다.

장기 손상 후보(고정 사용 조건의 예):

$$
D_{\rm cal}(t)=a[(t+t_0)^\gamma-t_0^\gamma],\qquad
D_{\rm cyc}(n)=bn+c(n-n_k)_+^p.
$$

D_cal,D_cyc Ah; t,t_0는 day; n,n_k는 cycle; a는 Ah/day^gamma, b는 Ah/cycle, c는 Ah/cycle^p; gamma,p 무차원. (z)_+=max(0,z). 계수는 실험에서 식별한다. 이 두 경로가 실제로 가산적인지, 같은 활성화 에너지인지 검증해야 한다. 동일 시험에서 날짜와 사이클 수가 함께 증가하면 달력 및 사이클 효과 분리를 보류한다. 실제 초기 화성 메커니즘과 사용 스트레스가 영향을 미친다는 근거: https://doi.org/10.1149/1945-7111/ad8548 ; Li et al., 2024, Cell Reports Physical Science 5(4):101891, https://doi.org/10.1016/j.xcrp.2024.101891

제조 압력, 온도, 화학계 및 전류에 공통으로 유효한 k_delta, delta_*, a, b, c와 독립 실측 오차범위: not found. 실험 근거 없이 임의의 보편 계수를 등록하지 않는다.

### 3.4 경쟁 위험, 생존분포, 미완료 테스트

2024년 ADT 연구(측정오차와 랜덤 충격을 함께 고려한 최적 가속 열화시험 설계, Applied Stochastic Models in Business and Industry 40, 1125–1152, https://doi.org/10.1002/asmb.2878)는 연속 열화 경로와 별도 충격 고장 및 계측오차를 구분한다. 이 분야에서 사용하는 구조를 아래처럼 전이할 수 있다. 위 논문의 상세 저자 명단과 원문 접근: not found; 확인된 출판사 초록 이상의 수치 결과는 인용하지 않는다.

$$
N=\min(N_Q,N_E,N_{\rm safety}),\qquad J=\arg\min_j N_j.
$$

N_j는 기준별 최초 도달 사이클. 용량 기준, 에너지 기준, 안전 사건이 동시에 관측되는 경우 사건 코드를 복수로 남긴다. 원인별 hazard h_j(n|r,b,\pi)는 사이클당 위험률(연속 근사). 경쟁위험의 수학적 정의(연속 근사):

$$
S(n)=\exp\left[-\int_0^n\sum_j h_j(s)ds\right],\qquad
F_j(n)=\int_0^n S(s)h_j(s)ds.
$$

S는 모든 정의된 사건 없이 남아 있는 확률, F_j는 j가 최초 사건일 누적확률. 단일 원인에 관한 원인별 hazard 적합과 전체 사건 확률을 구분한다. 검열 시점 C까지 관측하면 n_i=min(N_i,C_i), d_i=1(N_i<=C_i), J_i는 사건 발생 시 원인이다. 조건부 독립 검열 가정 하에서

$$
\ell=\sum_i \left[\log S(n_i)+d_i\log h_{J_i}(n_i)\right].
$$

d=0이면 두 번째 항을 0으로 둔다. hazard의 단위는 1/cycle이고 이 likelihood는 연속 시간 근사이므로 정확한 이산 사이클 이벤트에서는 구간별 확률로 적합한다. 경쟁위험을 제거해 얻은 가상 원인 수명과 실제 최초 사건 수명은 다르다. 시험 이전부터 누락된 셀을 단순 우측검열로 처리할 수 없다. 사전 누락, 실제 실패, 행정적 시험 종료를 구분한다.

근거: NIST의 원인별 가속 인자 원칙 https://itl.nist.gov/div898/handbook/apr/section1/apr14.htm ; Candès et al., 2023, https://doi.org/10.1093/jrsssb/qkac004 ; 배터리 고온 팽창 사례 https://doi.org/10.1016/j.joule.2021.09.015 . 지정 화성 자료에서 고장 유형별 발생 시각과 안전 사건 전체를 이용한 신뢰성 곡선: not found.

## 4. 2021~2026년의 진전: 관측→분포→의사결정

### 4.1 실제 화성 및 조기 진단의 최근 증거: 일반 보고서에 없는 추가 관점

| 연구(저자/연도/학술지) | 실험·결과 | 다른 산업 방법으로 해석할 때의 의미 및 한계 |
|---|---|---|
| Weng, Mohtat, Attia, Sulzer, Lee, Less & Stefanopoulou, 2021, Joule 5, 2971–2992 | NMC111/흑연 파우치, 실온 화성 56 h→14 h(진단 제외), 후속 실온/45°C 시험, 논문의 70% 용량 수명 기준. 빠른 화성군의 수명 우위 및 고온 팽창 관찰. https://doi.org/10.1016/j.joule.2021.09.015 ; https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf | 기존 보고서의 직접 자료 앵커; 동일 품질과 안전 시험 통과가 전제된 보편 이득이 아니다. |
| Stock, Pohlmann, Günter, Hille, Hagemeister & Reinhart, 2022, Journal of Energy Storage 50:104144 | NMC111/흑연 29 파우치 셀, EIS 및 사이클 데이터의 24 특징. 2일 미만 관측으로 ANN의 최소 시험오차 10.1%; 두 수명 그룹 최대 분류정확도 97% 보고. https://doi.org/10.1016/j.est.2022.104144 ; https://portal.fis.tum.de/en/publications/early-quality-classification-and-prediction-of-battery-cycle-life/ | 가상계측의 제조 직접 사례. 시험오차 세부 분모, 화성 레시피 전체를 봉인한 독립 예측, 온도 범위 및 외부 분류 정확도: not found. 소표본 최고 정확도를 생산 출하 오분류율로 해석 금지. |
| Cui et al., 2024, Joule 8, 3072–3087 | 62 화성 프로토콜, 186 NMC532/흑연 셀, 첫 고전류 조건에서 평균 50% 수명 증가; 전극 이용범위 변화 해석. 30°C 후속 시험, 80% 용량 기준. https://doi.org/10.1016/j.joule.2024.07.024 ; https://www.sciencedirect.com/science/article/pii/S2542435124003532 | 개체 예측과 레시피 효과를 나누기 좋은 실험. 기존 보고서와의 교차 기준. 다른 조성의 승인을 입증하지 않음. |
| Xu et al., 2025, Journal of Power Sources 652:237706 | 압력·전류/전압 프로그램을 조합해 15 실험군, 45 셀을 비교. 특정 최적안이 기준보다 화성시간 약 1/3 감소, 용량 약 5% 증가, 후속 사이클에서 더 높은 용량 유지라고 보고. https://doi.org/10.1016/j.jpowsour.2025.237706 ; https://www.sciencedirect.com/science/article/pii/S0378775325015423 | 기계가공·코팅과 같이 치구/접촉 압력을 경계조건으로 기록할 이유가 생김. 절대 화성시간, 화학계 상세, 온도·압력값 및 EOL 시험 조건은 이번 접근에서 독립 확인 not found. 5%를 EOL 수명 5% 증가라고 바꾸지 않는다. |
| Nedsaengtip, Karami, Huang, Chernova, Gupta & Kalra, 2026, Energy Storage Materials 105613, 2026-10-28 온라인 journal pre-proof | BMLMP/흑연 계열, operando SHINERS 및 EIS-DRT 계면 지표를 연구. C/10에서 약 1.5 사이클 후 계면 안정화 지표를 얻고 두 가속안에서 최대 60% 화성시간 감소, 파우치 셀 비교 성능 유사하다고 보고. https://doi.org/10.1016/j.ensm.2026.105613 ; https://www.sciencedirect.com/science/article/pii/S2405829726007452 | 단순 시간 종료보다 실제 계면 상태 기반 종료 연구에 대한 최신 직접 근거. 공개 저자 원자료는 요청 방식; 절대 시간, 온도, 시험 수명 기준·안전 결과 및 독립 재현 not found. C/10이나 1.5 사이클을 다른 화학계 운영값으로 사용 금지. |

위의 효과량은 논문 내부 비교이며, 연구 간 상대 변화율을 합치거나 최대값을 공정 모델의 보너스로 쓰지 않는다. 직접 화성 시간 수치와 시험 조건의 자세한 목록은 이미 읽은 기존 일반 조사 4절을 유지한다. 2025·2026 추가 자료 중 초록/검색 색인만 확보된 것은 효과 방향 탐색용 근거이지 교정 가능한 완전한 운영창이 아니다.

### 4.2 사용조건이 바뀌는 수명 예측: 계층 모델의 실제 실증

Li, Zhou, Thelen, Howey & Hu (2024, Cell Reports Physical Science 5(4):101891)는 NMC/흑연 셀 225개에 서로 다른 충전·방전율 및 방전깊이 조건을 적용해 초기 사용 데이터로 수명을 예측했다. 그룹 단위로 데이터를 나누고 전압-용량 곡선에서 열화 모드 관련 특징을 만들었다. 논문 보고 MAPE는 분포 내 15.1%, 계층 Bayesian 모델의 분포 밖 21.8%였다. https://doi.org/10.1016/j.xcrp.2024.101891 ; https://ora.ox.ac.uk/objects/uuid:1540819a-a436-45f8-b6cb-af45afbc3c17

이 실험은 **사용 중 초기 열화 데이터**를 포함하므로 화성 종료만으로 같은 오차를 달성한다는 근거가 아니다. 데이터는 https://doi.org/10.25380/iastate.22582234 , 코드 https://doi.org/10.5281/zenodo.10648587 에 안내되어 있으나 본 조사에서 각각의 데이터·코드 라이선스 및 원시 헤더 전수 검증은 not found. 화성 자료와 병합하는 대신 사용조건 계층 구조를 비교하기 위한 방법 연구로 분리한다.

제안 계층 AFT 구조:

$$
\log (N_{ig}/1{\rm\,cycle})=
\beta_0+\beta_r^\top\phi(r_g)+
\beta_m^\top\psi(m_{ig})+
\beta_\pi^\top \zeta(\pi_g)+u_{\mathrm{lot}(i)}+v_g+\epsilon_i.
$$

$$
u_l\sim{\cal N}(0,\sigma_l^2),\quad v_g\sim{\cal N}(0,\sigma_g^2),\quad
\epsilon_i\sim{\cal N}(0,\sigma_c^2).
$$

g는 프로토콜 그룹, i는 셀. 표준화된 phi, psi, zeta의 각 입력 및 기준 단위를 보존하면 beta, log 수명, 분산은 무차원. lot 효과, 레시피별 설명되지 않는 효과, 개체 오차를 분리한다. 새로운 lot 또는 새 레시피 예측에 이미 학습된 그룹 랜덤효과를 그대로 쓰지 않고 해당 모집단 랜덤효과를 적분한다. 서로 다른 그룹이 교차 배치되지 않았으면 lot 효과와 레시피 효과의 분리 가능성 자체를 검토한다. 가정에 맞지 않으면 lognormal, Weibull, survival GP 등 단순 대안과 비교한다.

### 4.3 2026년 에너지 수명 연구: 초기 용량과 수명 기준이 같아도 경제적 품질은 다를 수 있다

Preger, Wittman, Harris & Dubarry (2026), ASME Journal of Electrochemical Energy Conversion and Storage 23(2):021109는 여러 양극 조성, 온도, 충·방전율의 셀 데이터를 비교해, 일부 사례에서 80% 에너지 retention을 EOL 기준으로 쓰면 80% 용량 retention 기준보다 사이클 수가 최대 15% 감소했다고 보고했다. https://doi.org/10.1115/1.4071224 ; https://escholarship.org/uc/item/0wp7j174

**확립된 산술 정의** 및 적용 제안:

$$
\bar V_d(n)=E_d(n)/Q_d(n),\quad
r_E(n)=\frac{E_d(n)}{E_d(0)}
=r_Q(n)\frac{\bar V_d(n)}{\bar V_d(0)},\quad
r_Q(n)=Q_d(n)/Q_d(0).
$$

평균 방전 전압 V, 에너지 Wh, 용량 Ah, retention은 무차원. 분모는 같은 기준 시험, Q_d>0. N_Q=\inf\{n:r_Q(n)\le\rho_Q\}, N_E=\inf\{n:r_E(n)\le\rho_E\}. rho_Q와 rho_E는 사전 정의한 무차원 수명 기준이다. 초기 절대 Wh, Ah 및 요구 출력도 별도 비교한다. 위 15%는 이 연구의 관측 최대 사례이지 전 배터리의 보정률이 아니다.

기존 보고서의 수명 비교는 Q0 분모 함정을 이미 경고했다. 새로운 결정은 **N_Q 및 N_E를 병렬 레이블과 판정 제약으로 등록**한다는 것이다. 사용 조건이 다르면 에너지 retention 비교도 성립하지 않는다. 배터리 종류에 따른 공통 에너지/용량 수명 환산식: not found.

## 5. 반도체·제약에서 가져올 동적 계측과 지연된 피드백

### 5.1 반도체 가상계측과 계측 선택

Han et al. (2025, IEEE TSM 38(2), 232–239)은 CMP 공개 데이터를 이용한 모의 온라인 상황에서 OGP(online Gaussian process)를 비교했다. 본문 Table VII, p.238의 두 그룹 중 SE 커널 OGP는 동적 계측 81/69개, MAPE 4.76%/5.59%를 보고했다. 비교 고정 샘플 수는 88/92개였다. BARX의 동적 표본 수는 53/31개, MAPE 7.56%/10.59%였다. 즉 측정 개수만 최소화한 정책이 정확도도 최선인 것은 아니다. 논문은 분산이 지나치게 작아지는 문제도 지적한다. https://doi.org/10.1109/TSM.2025.3531920 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 (Table VII와 Fig. 10을 페이지 이미지로 확인). 이 수치는 CMP 실험 재생/모의 운영의 결과이지 배터리에서 기대할 수 있는 감소율이 아니다.

배터리 **제안**:

$$
m_i\mid r_i,b_i,\mathcal D\sim(\hat m_i,\Sigma_i),\qquad
N_i\mid m_i,r_i,\pi_i,\mathcal D\sim F_i.
$$

m의 공분산 Sigma 단위는 해당 관측 단위들의 곱. 검사 행동 a는 추가 펄스/EIS/기준용량 검사/장기 시험으로 구분하고, 검사의 기대 정보 가치:

$$
EVSI(a)=\min_d E[L(d,Z)\mid\mathcal D]-
E_{y_a\mid\mathcal D}\left[\min_d E[L(d,Z)\mid\mathcal D,y_a]\right].
$$

Z는 진짜 품질 및 수명 상태, d는 등급/보류/추가시험 결정, L은 비용(원). y_a는 검사 결과. EVSI도 원/의사결정; 검사비 C_a(원), 자원 점유시간 h 및 대기·정보 도착시간을 함께 고려한다. 단, 금전 손실함수는 안전시험 생략의 권한을 주지 않는다. 검사비와 대기비를 포함하고 의무 검사는 EVSI와 무관하게 실행한다.

구체 운영 계약: (i) 제품 사양 경계 가까움, (ii) OOD, (iii) 측정 불확실성 과다, (iv) 설비 변경/센서 드리프트, (v) 안전 필수 항목은 실제 검사로 보낸다. 그 외에도 사전 정한 무작위 감시 표본을 유지해 자신 있게 틀리는 구간을 발견한다. 단일 임계치로 검사를 전부 없애지 않는다. 수명 레이블의 지연 때문에 즉시 업데이트 가능한 것은 초기 품질 모형뿐이다. 수명 모형의 데이터 버전은 실제 EOL 레이블 도착 시점으로 동결한다. 검사 선택 확률을 기록하여 향후 선택 편향을 평가한다.

### 5.2 의약품의 실시간 출하 시험 원칙

ICH Q13(2022-11-16 채택), Annex III §2.3(p.29)은 공정 중 시험을 최종 시험의 대리로 쓰려면 대표성이 입증되어야 하며 온라인으로 측정할 수 없는 속성에는 기존 오프라인 시험이 여전히 필요하다고 설명한다. 미국 FDA는 2023년 3월 해당 최종 가이던스를 게시했다. https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products . Annex III 원문 해당 페이지 이미지도 확인했다.

TAKT에서는 release gate를 다음 세 부분으로 나눌 것을 제안한다.

| 종류 | 배터리에서의 예 | 판정 |
|---|---|---|
| 현재 직접 관측 품질 | 용량, 에너지, 저항, 전압 감쇠, 실측 온도, 필수 검사 | 사전에 승인된 실제 사양으로 판정 |
| 검증된 가상계측 | 초기 신호에서 직접 검사 항목 예측 | 해당 속성에 대해 독립 오차·드리프트 증거 확보 후 보조 판정 |
| 미래 신뢰성/안전 | 수명 분포, 내부 단락·팽창 등 | 장기·안전 별도 시험 및 모델 한계; 미확인이면 unknown/보류 |

의약품의 공정 흐름 내 이탈 물질 추적 아이디어는 개별 셀 ID에 대한 격리·재작업·추적 이벤트로 바꾼다. 연속 혼합 물질의 체류시간분포 계수나 의약품 규제 기준을 개별 셀 화성에 가져오지 않는다.

## 6. 통계의 최근 발전: 미관측 프로토콜의 예측분포 및 신뢰 가능한 하한

### 6.1 conformal prediction의 유용성과 제한

Candès, Lei & Ren (2023, JRSS B 85(1), 24–45)은 생존예측 모델에 보정된 하한을 덧붙이는 conformalized survival analysis를 제시했다. 완전히 외생적인 Type I 우측 검열 및 iid 조건에서는 유한표본 주변 coverage 보장이 있고, 조건부 독립 검열 상황에서는 검열모형 또는 조건부 생존모형의 추정이 충분히 좋을 때 근사적 보장에 대한 결과가 있다. https://doi.org/10.1093/jrsssb/qkac004 . 이를 고장으로 누락된 셀이 존재하는 자료에 무조건 적용하지 않는다.

Dunn, Wasserman & Ramdas (2023, JASA 118(544), 2491–2502; online 2022)는 계층 분포에서 예측집합을 구성하는 여러 방법을 연구했다. https://doi.org/10.1080/01621459.2022.2060112 . 서로 다른 레시피 군 내 반복 셀은 개별 관측 교환가능성을 가정하기 어렵다는 점을 직접 연결할 수 있다. Lee, Barber & Willett (2023, preprint), https://arxiv.org/abs/2306.06342 역시 계층 교환가능성과 반복 관측에서의 보정 문제를 연구한다. preprint는 심사 완료 여부를 이 조사에서 독립 확인하지 않았다.

보정 예시(완전 관측, 각 프로토콜이 교환가능하다는 가정, **제안**): 학습과 독립인 m개 보정 프로토콜에서 미리 정한 하한 예측 l_hat 및 셀별 사건 수명 N을 사용한다.

$$
s_g=\max_{i\in g}\{\hat l(r_g,m_i,\pi)-N_{ig}\},\quad
k=\lceil(m+1)(1-\alpha)\rceil.
$$

$$
\hat q=s_{(k)},\quad L_i=\hat l_i-\hat q.
$$

s_g와 q,L_i는 사이클, m은 보정 프로토콜 수, alpha는 무차원 오보정 허용률. k>m이면 q=+infty로 둔다. 위의 그룹 최대잔차 방식은 동일 그룹 표본구성이 포함된 그룹 전체가 교환가능할 때 새 그룹의 모든 관측 셀이 하한 이상일 사건을 겨냥한 보수적 단측 split-conformal 구성이다. 개별 셀의 조건부 커버리지나 다른 그룹 크기의 새 공장 전체 보장을 뜻하지 않는다. 90% 명목 하한(alpha=0.1, 설계 예시)에서 m<9이면 유한한 k번째 보정잔차를 얻을 수 없다는 것은 식의 산술 결과다. 보정군의 수명을 확인하지 못하면 이 방법을 직접 쓰지 않고 검열 대응 방법을 사용한다.

Barber, Candès, Ramdas & Tibshirani (2023, Annals of Statistics 51(2), 816–845)는 교환가능성 위반에서의 conformal 추론을 연구했다. https://doi.org/10.1214/23-AOS2276 . Gibbs & Candès (2024, JMLR 25, 22-1218)는 시간 이동이 있는 온라인 추론의 방법을 연구했다. https://jmlr.org/papers/v25/22-1218.html . 여기서의 이전 한계는 새 화학계, 신규 레시피 조합 및 장기 수명 관측 지연이다. OOD가 선언되었으면 보정된 구간이라고 해서 출하를 보장하지 않는다.

### 6.2 판정 지표: 절대 오차 외에 수명 하한·그룹 효과를 동시에 평가

완전 사건을 관측한 테스트 그룹 g의 크기 n_g, 그룹 수 G, 전체 N_cells=sum n_g에 대해

$$
MAE_{\rm macro}=\frac1G\sum_g \frac1{n_g}\sum_{i\in g}|\hat N_i-N_i|,
$$

$$
Coverage_{\rm group}=\frac1G\sum_g {\bf1}\{\forall i\in g:N_i\ge L_i\}.
$$

MAE는 사이클, coverage는 0~1. cell micro-coverage도 별도 표시한다. 예측이 매우 넓어지면 하한의 실용성이 낮아지므로 하한의 크기 및 구간 폭, CRPS와 생존 likelihood를 같이 보고한다. 완전 관측 데이터에서 한 셀의 CRPS는

$$
CRPS(F_i,N_i)=\int_{-\infty}^{\infty}(F_i(z)-{\bf1}\{N_i\le z\})^2dz
$$

로 정의(사이클). 검열 데이터에서는 생존모형의 검열 가정과 별도 점수를 사용한다. 행정적 검열을 실패로 치환하지 않는다. 두 레시피 비교 효과의 부호 일치율:

$$
A_{\rm sign}=\frac{1}{G^*}\sum_{g=1}^{G^*}{\bf1}\{\operatorname{sign}(\widehat{\Delta N_g})=\operatorname{sign}(\Delta N_g)\}.
$$

G*는 사전 정의한 비교 수. 효과가 거의 0인 경우 별도 미결 영역을 지정한다. 위 점수 정의는 본 보고서의 제안이며 생존 하한 근거는 https://doi.org/10.1093/jrsssb/qkac004 , 그룹 효과 근거는 https://doi.org/10.1136/bmj-2023-078525 이다. 높은 point accuracy가 분포·인과 효과를 보증하지 않는 이유를 평가 계약에 명시한다.

### 6.3 수명 시험의 실패 표본과 극단 위험

제안 표본설계에서 동일 독립 사건확률 p, 관측한 n개의 셀에서 실패가 0건이면 단측 1-alpha exact 이항 상한은

$$
p_U=1-\alpha^{1/n}.
$$

이는 (1-p_U)^n=alpha의 해이다. 예컨대 독립 동일분포의 3셀만 시험해 0건이면 alpha=0.05에서 p_U≈0.632, 30셀에서 약 0.095이다(가상 산술 예시, 실제 실패율 아님). 3셀 반복으로 희귀 고장률이 안전 사양 미만임을 입증하기 어려운 이유다. lot 공유, 공통 설비 결함, 관측 지연, 검열이 있으면 이 단순 이항 상한의 적용이 부적절할 수 있다. 불량을 숨기고 EOL 도달 셀만 분석한 결과는 안전성 주장의 모집단에서 제외한다.

## 7. 운영연구·경제·제어에서 가져올 후보 탐색 구조

### 7.1 2021–2026년 다중충실도 실험 및 공정 제어 흐름

| 연구 | 확인한 진전 | 적용 한계 |
|---|---|---|
| Liang, Gongora, Ren et al., 2021, npj Computational Materials 7:188 | 다섯 소재 실험 데이터셋에서 BO 대리모형·획득함수를 비교; 비등방성 GP와 RF가 경쟁력 있었다. https://doi.org/10.1038/s41524-021-00656-9 | RF/GP를 기준으로 둘 이유이지 화성에서 최고 모델을 확정한 것 아님 |
| Folch, Lee, Shafei, Walz, Tsay, van der Wilk & Misener, 2023, Computers & Chemical Engineering 172:108194 | 실험 반환 시점이 다른 다중충실도 비동기 배치 BO; 코인셀을 파우치 셀 소재 설계의 저비용 정보원으로 활용한 응용. https://doi.org/10.1016/j.compchemeng.2023.108194 | 화성 수명에 대한 코인셀-파우치 간 상관/편향은 다시 추정해야 함 |
| Myung, Deneault, Chang, Kang, Maruyama & Pitt, 2025, Digital Discovery 4, 464–476 | 재료 압출의 다목적 BO 적용 사례. https://doi.org/10.1039/D4DD00281D | 압출 소재 성능·공정 조건을 배터리에 직접 전용하지 않음 |
| Harris, Vasudevan & Liu, 2025, npj Computational Materials 11:23 | 주 목적 GP와 데이터 품질 제약 GP를 분리하고 사람 개입을 통합, 합성자료와 pulsed laser deposition 자료에 적용. https://doi.org/10.1038/s41524-024-01485-2 | 나쁜 데이터를 배제하는 GP가 물리적 안전 보증이나 불량 삭제 허가가 아님 |
| Krishnamoorthy, 2025, Journal of Process Control 152:103467 | 제약 제어기를 BO와 다른 빠른 시간척도에 두어 정상상태 제약 만족을 추구. https://doi.org/10.1016/j.jprocont.2025.103467 | 현재 계측 가능한 제약과 수년 뒤 발생할 수 있는 위험은 다름 |
| Alvi, Vela, Attari, Janssen, Perez, Allaire & Arróyave, 2026, npj Computational Materials 12:105 | 고엔트로피 합금 설계에서 비용을 구분한 다중 출력 DGP와 배치 탐색, 상관된 물성의 선택적 질의. 논문 내 in-silico 비교와 CALPHAD 기반 대리 oracle 포함. https://doi.org/10.1038/s41524-026-01981-7 | 평가 예산 배분의 아이디어만 전이. 실제 화성에서 DGP가 소표본 GP보다 우수하다는 근거 not found |

### 7.2 다중충실도는 값싼 데이터가 목표 변수의 참값이라는 뜻이 아니다

제안 충실도 계층:

| 층 | 관측·계산 | 비용 및 결과 지연 | 주의 |
|---|---|---|---|
| L0 | 빠른 전하·에너지·SEI·열 축약계산 | 계산시간, 초 또는 분 | 모델 오차, 적분 오차 |
| L1 | 상세 전기화학 또는 다른 셀 형식의 시험 | 계산/실험비, 실제 기간 | 셀 크기·재료 차이, 편향 |
| L2 | 실제 생산 셀 화성 완료 후 조기 검사 | 채널 h, 검사비 및 대기 | 장기 안전 관측이 아님 |
| L3 | 목표 조건에서 전체 수명·장기 품질시험 | 시험 설비 h/day, 시험비 | 우측 검열과 정보 지연 |
| L4 | 별도 안전 검증 | 별도 설비·검사비 | 다른 목적이므로 L3의 값싼 근사로 대체 금지 |

같은 목적을 근사하는 연속 충실도의 경우에만

$$
f_H(r)=\rho f_L(r)+d(r)
$$

를 고려한다. f_H,f_L,d는 동일 목표 단위(예: 사이클), rho 무차원. 편향 d를 추정하기 위해 같은 레시피에서 겹치는 고·저충실도 표본이 필요하다. 저항(Ω)과 수명(사이클)처럼 관측량 자체가 다르면 다중 출력 모형 또는 명시적 단위 변환을 사용하고 동일 수명 관측으로 간주하지 않는다. 가정 출처: 다중충실도 비동기 탐색 https://doi.org/10.1016/j.compchemeng.2023.108194 ; 비용 분리 연구 https://doi.org/10.1038/s41524-026-01981-7 . 지정 화성 데이터에서 이 계층 간 rho 및 d의 독립 검증값: not found.

### 7.3 선택 기준: 비용·검사 대기·품질을 포함하는 Pareto 탐색

레시피 r, 검사 선택 a, 시뮬레이션 내 설비 배치 z에 대해 다음을 **제안**한다.

$$
\min_{r,a,z}\left(E[t_{\rm gate}], E[E_{\rm grid}], E[C_{\rm good}], -q_p(N_Q),-q_p(N_E)\right)
$$

subject to

$$
\Pr(Q_{0,ref}\ge Q_{\min}, E_{0,ref}\ge E_{\min},
R_\tau\le R_{\max},\ldots)\ge1-\epsilon_q,
$$

$$
\Pr(J=\mathrm{safety\ event}, N\le n_*)\le\epsilon_s,\quad
(r,z)\in\mathcal A_{\rm verified}.
$$

시간 h/셀, 전력 Wh/셀 또는 배치에서 일관된 분모, 비용 원/합격셀, q_p는 하위 p 수명 분위수(사이클), epsilon은 확률, n_*는 사전 정한 위험 관측 사이클; A_verified는 실제 승인 운전창. Q_min(Ah), E_min(Wh), R_max(Ω)는 제품 사양이다. 안전 필수 검사가 완료된 경우에만 위험확률 제약을 보조 판정에 사용한다. 이 식의 epsilon이나 사양은 설정 예가 아니라 외부에서 입력될 변수다. 승인된 임계값 수치: not found. 검증 불가능한 후보를 적은 비용·시간으로 상쇄하지 않는다.

비용을 고려한 다음 실험 선택 예:

$$
(r^*,l^*)=\arg\max_{r,l\ \mathrm{eligible}}
\frac{E[\Delta U_{\rm feasible}(r,l)\mid\mathcal D]}
{C(r,l)+c_h\,E[H(r,l)]}.
$$

l은 실험 종류, U_feasible는 동일 품질에서만 인정하는 의사결정 효용(예: 예상 절감 원), C는 직접 비용 원, H는 점유시간 h, c_h는 원/h의 사전 정의한 자원 기회비용. 이미 C에 포함된 기회비용을 중복 가산하지 않는다. 분모 양수. 이 단순 획득식은 본 보고서 제안이며 원 논문의 정확한 알고리즘을 재현한 것이 아니다. 배치에서 미완료 L3의 결과는 아직 정보가 없으므로 평균값을 실제로 관측한 것으로 처리하지 않는다. 목적을 공통 척도로 환산하기 어렵다면 Pareto hypervolume 개선을 사전 정한 정규화·기준점으로 계산한다.

### 7.4 빠른 안전 제어와 느린 최적화는 별도 책임

Krishnamoorthy(2024, 2025)의 방법은 정상상태 제약을 빠른 제어기에 맡기고 느린 BO가 설정점을 탐색하는 구조를 보여준다. https://doi.org/10.1016/j.ifacol.2024.08.450 ; https://doi.org/10.1016/j.jprocont.2025.103467

TAKT 적용 제안: 계획기의 r 후보는 검증된 범위에 한정. 물리 적분기는 V/I/T 및 인터록 이벤트를 더 빠른 시간척도에서 감시하고 차단한다. 실제 조작량 u에 대한 제약 제어의 수학적 표현은

$$
u_{\rm applied}=\arg\min_{u\in\mathcal U_{\rm verified}}\|u-u_{\rm requested}\|_W^2
$$

subject to 사전 확인한 과도 물리 제한 및 설비 인터록. 서로 다른 단위의 u는 W에서 기준량으로 무차원화한다. feasible 해가 없거나 필수 센서가 없으면 정지/격리한다. 안전성은 실제 설비 독립 보호기능과 검증이 필요하며 위 투영식이 물리적 안전을 보장한다는 주장은 아니다. Fiedler, Menn & Trimpe (2025, preprint), https://arxiv.org/abs/2501.13697 은 safe BO의 불확실성 경계가 부정확할 때 위반이 발생할 수 있는 문제를 지적한다. 공장 모델에서 확률적 신뢰구간만으로 실제 안전을 보장한 검증: not found.

### 7.5 제조 경제: 시간 절약과 유효 제품이 증가하는 것을 구분

제안 회계식:

$$
H_{\rm good}=\frac{\sum_i h_{{\rm channel},i}}{N_{\rm good}},\quad
E_{\rm good}=\frac{E_{\rm grid,all}}{N_{\rm good}},\quad
C_{\rm good}=\frac{C_{\rm total,all}}{N_{\rm good}}.
$$

단위 channel-hour/합격셀, Wh/합격셀, 원/합격셀. 실패·재작업·미결 셀의 투입자원도 분자에 남기고, N_good=0이면 미정의이며 후보 성공 아님. 모든 후보를 동일한 완료조건 또는 동일 종료 정산 규칙으로 비교한다.

자원 j의 사용시간 H_j(h), 단위 시간 기회비용 lambda_j(원/h), 부하 한계 H_j^max(h)라면 병목 비용의 후보는 sum_j lambda_j H_j. lambda는 공장 배치 최적화에서 유도하거나 자원 추가/감소 시 총비용 변화로 독립 추정한다. 병목이 아닌 자원의 1시간 절약과 실제 병목 1시간의 가치를 같다고 고정하지 않는다. 이 식은 운영연구의 자원 제약을 화성 공장에 적용한 설계안이며, 특정 업체의 원가 계수 실측 결과는 not found.

예시(순수 가정): 후보가 채널 점유를 20% 줄였더라도 안전·품질 불합격이 증가하거나 검사가 다른 설비의 병목을 늘리면 H_good 또는 총 처리량이 개선되지 않을 수 있다. 단일 화성시간 목적의 우위를 최종 공장 판정과 분리하는 이유다. 제조 품질 보존의 방법 근거: https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; 다목적 비용 탐색 근거: https://doi.org/10.1038/s41524-026-01981-7 ; 에너지 수명의 독립성 https://doi.org/10.1115/1.4071224

## 8. 공개 데이터 감사: 같은 데이터의 재게시와 독립 증거를 구별

### 8.1 요청한 두 자료의 재확인

| 감사 항목 | A: Battery Data Commons → TRI | B: Sandia RAIICE → University of Michigan |
|---|---|---|
| 카탈로그 | bdc_000026, Battery Formation and Electrode Utilization Dataset. https://batterydatacommons.org/find-data/ ; 요청 필터 https://batterydatacommons.org/find-data/?category=performance 직접 열기 cache miss, 검색 색인 확인 | https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ 검색 색인에서 게시 2026-09-29, 자료 갱신 2021-09-24, UM 제공 확인. 직접 열기 cache miss |
| 원본 및 버전 | https://data.matr.io/8/ 직접 열어 2025-03-03 현행판, 2024-07-31 원판 및 라이선스 확인 | https://doi.org/10.7302/pa3f-4w30 ; https://deepblue.lib.umich.edu/data/concern/data_sets/b2773w109 직접 열기 403; 공식 연구실 https://batterycontrolgroup.engin.umich.edu/software-data 및 논문으로 확인 |
| 표본 설계 | 62 프로토콜, 186 NMC 파우치 셀. https://doi.org/10.1016/j.joule.2024.07.024 | 40셀 제작, NMC111/흑연 2.36 Ah, 두 화성 레시피 및 실온/45°C 사이클링. https://batterycontrolgroup.engin.umich.edu/software-data |
| 공개 변수 | 원시 화성 계측, BEEP 보간 사이클 및 요약. https://data.matr.io/8/ ; 레시피 입력·수명·전극 관련 분석 코드 https://github.com/cx26/formation-analysis | Maccor 계측, Voltaiq CSV, 화성 및 열화 시계열, 가공 특징 및 보조 코인셀 자료. https://www.sciencedirect.com/science/article/pii/S2542435121004438 ; https://github.com/wengandrew/fast-formation |
| 데이터 라이선스 | **CC BY-NC 4.0** 원본 명시. https://data.matr.io/8/ ; https://creativecommons.org/licenses/by-nc/4.0/ | **not found**: 원본 랜딩 403, DataCite API https://api.datacite.org/dois/10.7302/pa3f-4w30 열기 불가; 다운로드 가능 여부와 법적 재사용 권한 구별 |
| 온도/압력/안전 | 레시피 온도 조건 확인; 모든 파일의 독립 실측 온도와 압력, 전량 안전시험 원시자료, AC 전력계 not found | 시험 환경 온도 확인; 모든 파일의 실측 온도 및 압력, 안전시험 전수 자료, AC 전력계 not found |
| 누락·검열 | 공유 자료의 실패 셀 제외 문제를 원 저자 코드/기존 보고서가 지적. https://github.com/cx26/formation-analysis ; 전체 모집단 및 원시 제외 사유 전수 확인 not found | 논문과 연구실 설명의 제작 셀/시험 모집단·팽창 분모를 따로 대조할 필요. https://doi.org/10.1016/j.joule.2021.09.015 ; 전체 원자료 및 제외 행 감사 not found |
| 실제 감사 깊이 | 원본 랜딩·코드 페이지·출판사 색인 확인. ZIP 전체 다운로드, 실제 V/I/t/온도 헤더 및 checksum 전수 확인 not found | 연구실·논문·코드 페이지·Sandia 색인 확인. ZIP/README 실파일, 파일별 변수 단위, checksum 전수 확인 not found |

A는 공개 비상업 데이터이고 상용 게임/공장 제품을 위한 학습·파생모델 배포 권한이 자동 부여되지 않는다. B는 원본 권리 문구 확인 전 다운로드·학습·재배포 권리를 확정하지 않는다. 코드는 데이터와 별도 라이선스로 관리한다. 이 조사에서 A/B의 별도 코드 라이선스 확정: not found.

2026년 Sandia 게시를 새로운 실험으로 세지 않는다. Sandia의 실제 데이터 링크가 UM DOI로 연결되는지 카탈로그 직접 열기 실패 때문에 확인할 수 없었으며, 제목·기관·갱신일·연구실 및 원 논문의 일치에 근거해 해당 원자료 후보로 연결한다. 확정 링크를 확인하기 전 manifest에 관계 상태를 probable로 남긴다.

### 8.2 이웃 분야 관점에서 추가할 자료와 사용 제한

| 자료 | 확인한 정보 | 연구 사용 결정 |
|---|---|---|
| ISU-ILCC NMC/Gr aging | Li et al. 2024 사용조건 연구. https://doi.org/10.25380/iastate.22582234 ; 코드 https://doi.org/10.5281/zenodo.10648587 | 화성 후 사용 스트레스 반응 검증 후보. 화성 실험 자체로 간주 금지. 별도 라이선스·원시 변수 not found |
| BatteryLife (KDD 2025 연구의 공식 저장소) | 여러 데이터셋의 표준화 및 2026년 갱신(v10~v12 공지). https://github.com/Ruifeng-Tan/BatteryLife ; https://huggingface.co/datasets/Battery-Life/BatteryLife_Processed/blob/main/README.md | 형식, 단위, 원자료 provenance 및 데이터 중복 제거의 참고. 갱신 버전마다 표본 수가 달라질 수 있어 카탈로그 숫자를 고정하지 않는다. A/B와 중복 여부, 개별 원 데이터의 라이선스와 화성 원시자료 보존 여부 not found |
| Sandia Energy Storage Safety R&D data repository | ARC, TGA-DSC, abuse, cycle, EIS 자료 목록. https://www.sandia.gov/energystoragesafety/rd-data-repository/ | 안전 별도 모델의 탐색 후보. A/B와 동일 cell_id/lot/protocol로 연결된 안전 결과가 있다는 근거 not found. 데이터별 라이선스 및 실제 헤더 별도 확인 필요 |

**제안:** data lineage에 source dataset ID, release version, license text, original experiment ID, lot/protocol/cell ID, event timestamp, measured vs inferred, omission reason, measurement boundary, availability_at, sha256을 둔다. 한 실험이 논문, 카탈로그, 재가공 공개자료로 각각 등록돼도 한 실험으로 센다. 파일의 다운로드 가능성과 상용 재사용 권한은 두 독립 상태 필드로 둔다.

## 9. 블라인드 검증 및 동일 품질·안전 판정: 기존 시험 계획에 추가할 실험

아래는 사전등록할 구체적인 추가 시험이지 이 조사에서 원자료를 내려받아 적합하거나 실행한 결과가 아니다. 실제 학습/블라인드 예측 파일, 점수 및 안전성 통과 결과: not found. A는 연구권한과 원본 확보, B는 라이선스 확인을 전제로 한다.

### 9.1 시험 모집단·봉인과 다중 시점 평가

**제안:** A의 62개 프로토콜을 메타데이터로만 확인해 일반 보고서의 개발 50/최종 시험 12 구조를 유지하되, 개발 50 중 예를 들어 적합·튜닝 40 / 완전 독립 보정 10으로 분리한다. 이는 이번 보고서에서 추가한 설계 예시이며 실제 그룹 ID가 결정됐다는 뜻은 아니다. 유효 그룹과 실패·누락을 확인하기 전 실제 배정: not found. 조건별 표본이 부족하면 nested group CV로 탐색하고 최종 봉인 시험 및 독립 보정군을 해제하지 않는다.

- Test-I: 보간형 미관측 레시피(조합 내 전체 프로토콜 그룹을 제외).
- Test-II: 전류·온도 방향별 hold-out을 사전에 정하고 개발 내 별도 수행. 최종 Test-I와 중복되는 경우 그룹 수준 공개·봉인 규칙을 정하고 두 결과의 독립성을 주장하지 않는다.
- Test-III: 독립 연구실/다른 화학계 B. 두 레시피만 있으므로 일반 반응면 검증을 주장하지 않는다. 사용조건별 결과, 라이선스, 동일 수명 정의 및 관측 계약이 맞지 않으면 외부 전이 진단으로만 기록한다.
- Test-IV: 실제 안전 및 품질 기준을 맞춘 신규 lot를 대상으로 하는 전향 무작위 검증. 제조/채널/온도 배치를 블록으로 하며 공통 기준 레시피와 비교한다. 조기 대리 지표와 장기 효과를 함께 기록한다.

적합 데이터에 있는 반복 셀, 동일 프로토콜, 동일 lot가 시험으로 누수되지 않도록 그룹을 구성한다. 완전히 교차된 lot/protocol 설계가 아니라면 lot와 프로토콜을 동시에 홀드아웃하는 것이 가능한지 점검하고 평가 대상을 명시한다. P0, P1, P1+ 예측을 동일 모델 이름으로 섞지 않는다. Rhyu et al., 2025의 화성 종료 특징 연구(기존 보고서 앵커) https://doi.org/10.1016/j.joule.2025.101884 ; 계층/사용조건 예측의 직접 유사 연구 https://doi.org/10.1016/j.xcrp.2024.101891 ; 계층 보정 https://doi.org/10.1080/01621459.2022.2060112

### 9.2 비교 모델과 추가 ablation

| 모델 | 입력 및 용도 | 추가 판정 |
|---|---|---|
| B0 | 고정 경험 생존분포, 단순 레시피 시간 회귀 | 이보다 나아야 복잡한 모델 채택 |
| B1 | 레시피만, P0 | 현재 알 수 없는 초기 관측을 사용하지 않음 |
| B2 | B1 + Q0, ICE, R_tau, 온도·압력, 완료된 전압곡선, P1/P1+ | 초기 관측의 순증분 가치 |
| B3 | B1 + 물리상태 및 예측 초기 지표 | P0에서 예측한 m 불확실성까지 전달 |
| B4 | 계층 생존 + 경쟁위험 + 별도 용량/에너지 수명 | 분포 및 원인별 미확인 상태를 표시 |
| B5 | B4 + 그룹 보정 하한 | 유한 표본 보정군 수 및 OOD 조건을 명시 |
| B6 | 독립 진단을 추가할 행동 정책(동적 검사) | 추가 시간·비용·선택편향과 위험 저감 평가 |

P0의 확률적 전달 식:

$$
p(N\mid r,b,\pi)=\int p(N\mid m,x,r,b,\pi)\,p(m,x\mid r,b)\,dm\,dx.
$$

m의 각 관측 단위, x의 각 물리 상태 단위는 §2~3과 같다. 적분 또는 Monte Carlo draw로 예측 초기 상태와 계수·lot·개체 불확실성을 전달한다. 모형 오차와 셀간 실제 변동을 별도 draw로 관리한다. 실제 P1 관측을 P0에 넣어 성능을 부풀리지 않는다. 모델 비교는 동일 정보예산(동일 허용 관측시간), 동일 검증군, 동일 사양으로 한다.

### 9.3 효과 판정과 거절 계약

레시피 비교 시 임계값, 검사 범위 및 안전 요구를 사전 봉인한다. 같은 제품 사양에서
- 모든 의무 안전·전기 품질 시험 통과(모델 예측으로 대체하지 않음).
- 절대 초기 Ah·Wh 및 출력, 불가역 손실, 저항, 팽창/누설 등 제품의 정해진 항목에 대한 비열등성 및 최소 규격 만족.
- N_Q와 N_E 각각에 대해 사전 정한 하위 분위수 및 평균/중앙 수명 차의 하한, 안전 사건확률의 상한을 보고.
- 동일한 품질·안전 조건에서 합격품 기준 처리량, 비용, 설비 점유, 에너지에 유의미한 이점이 존재할 것.

예시 수학 계약:

$$
LCB_{1-\alpha}[\Delta q_p(N_Q)]\ge-\delta_Q,\quad
LCB_{1-\alpha}[\Delta q_p(N_E)]\ge-\delta_E,\quad
UCB_{1-\alpha}[\Delta p_{\rm safety}]\le\delta_s.
$$

q_p는 하위 p 분위수(사이클), delta_Q,delta_E는 허용 열등 사이클 수, delta_s는 허용 사건확률 차, alpha는 단측 오류확률. 그룹/lot 수준 재표본화 또는 무작위 시험 설계를 반영한 분석을 사전 지정하며 여러 판정의 동시 오판율을 관리한다. 실제 기준 숫자는 품질 담당자가 확정할 때까지 not found. 기준 미충족, 불확실성 과다 및 검사 누락은 각각 REJECT, INCONCLUSIVE, UNKNOWN으로 표시한다. 비열등성 검정이 실패했다는 것과 열등성이 확립됐다는 것은 구별하되 둘 다 채택 보류한다.

추가 거절 조건: ① 수명점 오차는 개선되나 레시피 효과 예측 부호가 불안정, ② 용량 수명 우위가 에너지/절대 초기 품질에서 사라짐, ③ 안전 실패를 학습 모집단에서 제거했을 때만 개선, ④ 고온 시험에서 다른 실패 메커니즘이 발생, ⑤ 추가 검사와 대기를 빼야 시간 우위, ⑥ 저충실도만으로 확정한 새 조건, ⑦ 보정/최종 테스트 재사용으로 인한 누수. 근거: https://doi.org/10.1136/bmj-2023-078525 ; https://doi.org/10.1115/1.4071224 ; https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm ; https://doi.org/10.1016/j.joule.2021.09.015

## 10. 공통 엔진 적용: 배터리 전용 물리보다 공통 검증·결정 서비스가 더 많이 재사용된다

FDA 의료기기 계산모델 가이던스(2023)는 물리·기전 모형의 신뢰성 증거를 의사결정 위험에 맞춰 요구하는 프레임워크를 설명한다. 독립 데이터 기반 ML 자체에 관한 규제 가이던스라고 확대하지 않는다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated

TAKT에서의 적용 제안: 공정별 물리계수와 관측식은 adapter가 소유하고, 계측 출처·불확실성·검열·보정·품질 게이트·다중충실도 탐색을 공통 서비스로 승격한다. 전기화학 모형을 다른 공정에 가져오지 않고, 같은 검증 문제를 해결하는 계약을 재사용한다.

| 공통 서비스(제안명, 아직 미구현) | 배터리 적용 | 이웃 공정 전이 |
|---|---|---|
| ObservationAvailability | P0/P1/P1+/P2, 미래 레이블 유입 차단 | 코팅 경화 후 시험, 가공 후 계측, 조립 후 검사 |
| MechanismEnvelope | 화학계/온도/전류/압력/고장모드 및 적용불가 | 열처리 조직변화, 피로, 코팅 박리 |
| MultiFidelityRegistry | 축약 해석/상세해석/조기검사/장기 수명 | FEM/실측, 샘플 계측, 장기 물성시험 |
| GroupCalibration | lot·레시피·설비별 생존·잔차 및 봉인 보정 | 반도체 lot/장비·금속 배치 변동 |
| DelayedEvidenceQueue | EOL 실측 도착 이벤트, 모델 버전 갱신 | 내구 시험, 경화/노화 검사, 사후 보증 결과 |
| QualityGate | 현재 품질·미래 분포·필수 안전을 분리 | 품질 사양/검사 누락/안전 기준의 공통 계약 |
| ExperimentScheduler | 비용·점유시간·결과 지연을 함께 평가 | 여러 설비 실험 자원 및 대기 병목 |
| CredibilityRecord | intended use, 독립 시험, 모델/계수 버전, 적용범위 | 공정 공통의 증거 및 승인 등급 |

공장 이산사건 모델은 장기 시험을 실제로 매번 끝까지 적분할 필요 없이 검증된 분포에서 미래 사건 시각과 원인을 표본추출할 수 있다(제안). 단, 실제 검증용 수명시험 실행 결과와 모델에서 생성된 수명 레이블은 별도 provenance를 보존한다. 상태 저장·복원에는 잠재 lot 효과, 셀별 난수 스트림, 계측/판정 시각, 시험 진행, 데이터·모델 버전 및 정책 결정을 포함한다. 가상 시간 진행과 실제 결과 도착 시간의 혼용을 금지한다.

사용 목적별 증거 수준도 분리한다. (A) 게임용 물리 일관성: 보존 및 복원 시험, (B) 공정 비교 연구: 실측의 독립 잔차와 blind protocol 평가, (C) 실제 생산 후보 선정: 신규 lot 전향 실험 및 동일 사양, (D) 실제 출하·안전 승인: 별도 규정과 물리적 검증. C/D를 A/B의 통과만으로 자동 승격하지 않는다. 이는 FDA 방식의 위험 비례 신뢰성 개념을 활용한 내부 정책이지 의료기기 규제 준수를 선언하는 것이 아니다.

## 11. 증거 한계와 조사 과정 공개

- 일반 조사 파일을 GitHub에서 읽었다. 기존 문헌을 반복하지 않기 위해 인접 분야의 신규 문헌·기관 지침을 우선했다. 사용자 seed 3개는 직접 열기 실패(ScienceDirect 403, BDC 및 Sandia cache miss)가 있어 검색 색인과 TRI 원본·UM 연구실을 대조했다.
- ICH Q13 원문과 NIST/IEEE CMP 논문은 PDF 본문 및 관련 페이지 이미지를 확인했다. NIST 가속수명 핸드북, JRSS B 생존 conformal 논문, npj 소재 최적화 논문, FDA 공식 페이지, TRI 원본 등은 직접 열었다. 일부 ScienceDirect·BMJ·Taylor & Francis·RSC 본문은 403 등으로 검색 색인/초록 및 기관 레코드까지만 확인했다. 해당 연구의 미확인 원문 수치를 추정하지 않았다.
- Xu 2025의 상세 운전조건, Nedsaengtip 2026의 완전 시험·안전 조건, B 원자료 라이선스, 전량 원시 파일·온도 헤더·측정 불확실성·독립 SEI 계수, 공장 실제 AC 전력·승인 임계치·희귀 고장률: not found.
- 최신 연구 탐색은 2021–2026년(2026-11-28 기준)의 일반 웹 검색으로 수행한 비체계적 조사이다. 2026년 journal pre-proof와 preprint를 독립 반복 실험 또는 최종 인증과 구별했다. 효과량을 통합하는 메타분석은 수행하지 않았다.
- 모델 식, 계층 분할, 자원 장부, 그룹 보정 구성, 권고 서비스 이름은 본 보고서가 제안한 설계이다. 실제 학습·수명 분포 예측·TAKT 통합·블라인드 평가 수치·생산 승인: not found. 실제 원자료를 공개 저장소에 복제하거나 재배포하지 않는다.
- 결론: 화성 시간·초기 지표·수명 사이의 관계를 축약할 수 있지만, 조건이 다른 공정에서의 인과적 효과, 안전한 절대 운전창과 실패 모드별 장기 위험까지 하나의 식으로 확정할 수 있다는 증거는 없다.

## 12. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 ↔ 출처

| 권고 | 이웃 분야 시각에서 바꾸는 결정 | 근거 URL |
|---|---|---|
| X047-A01 | 셀 수준 예측력과 레시피 변경의 수명 효과를 별도 검증 | https://doi.org/10.1136/bmj-2023-078525 ; https://doi.org/10.1136/bmj-2023-078524 |
| X047-A02 | 가속 열화와 화성 단축을 분리; 고장 모드별 AF와 검열 계약 | https://itl.nist.gov/div898/handbook/apr/section1/apr14.htm ; https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm |
| X047-A03 | 압력·치구 및 상태 기반 조기 종료의 연구 경계를 추가, 미확인 계수는 보류 | https://doi.org/10.1016/j.jpowsour.2025.237706 ; https://doi.org/10.1016/j.ensm.2026.105613 |
| X047-A04 | N_Q, N_E, 절대 초기 Wh/Ah를 병렬 품질 지표로 등록 | https://doi.org/10.1115/1.4071224 |
| X047-A05 | 가상계측의 불확실성·드리프트를 활용한 추가 시험 및 무작위 감시 표본 | https://doi.org/10.1109/TSM.2025.3531920 ; https://doi.org/10.1016/j.est.2022.104144 |
| X047-A06 | 대체 가능한 검사의 대표성 검증, 안전 및 미계측 속성은 독립 시험 유지 | https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf |
| X047-A07 | 그룹/검열 생존 모델 및 독립 보정 하한; OOD에서 보장 승격 금지 | https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1080/01621459.2022.2060112 ; https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.1016/j.xcrp.2024.101891 |
| X047-A08 | 독립 저·고충실도 쌍을 교정; 실제 수명 시험 지연까지 포함한 비용·배치 탐색 | https://doi.org/10.1016/j.compchemeng.2023.108194 ; https://doi.org/10.1038/s41524-026-01981-7 ; https://doi.org/10.1038/s41524-021-00656-9 |
| X047-A09 | 빠른 제약 제어와 느린 탐색 분리, 안전성은 벌점과 GP 분산으로 대체하지 않음 | https://doi.org/10.1016/j.jprocont.2025.103467 ; https://doi.org/10.1038/s41524-024-01485-2 ; https://arxiv.org/abs/2501.13697 |
| X047-A10 | 원본 데이터 버전·라이선스·실험 독립성 확인 및 누락 기록 | https://data.matr.io/8/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ ; https://doi.org/10.7302/pa3f-4w30 |
| X047-A11 | 사용 목적별 신뢰성 수준 및 공통 서비스 승격, 물리 검증과 생산 승인 분리 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1371/journal.pcbi.1012289 |
| X047-A12 | 동일 품질·안전에서만 합격품당 비용/전력/채널시간 이득 인정 | https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1115/1.4071224 ; https://doi.org/10.1038/s41524-026-01981-7 |
