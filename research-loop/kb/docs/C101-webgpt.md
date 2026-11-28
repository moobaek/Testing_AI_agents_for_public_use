---
id: C101-webgpt
question_id: C101
domain: environment-energy
source: webgpt
title: 압축기 부하·무부하 사이클의 비에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AIR_COMPRESSOR 행의 공정 모델·실측 연결 한계
---
# C101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C101 — 압축공기 공급 단위당 전력 에너지: 제조 이산시간 시뮬레이터용 축약 물리 모델

조사일: 2026-11-28. 조사 방법: 일반 채팅에서 직접 웹 검색 및 공개 표준 페이지, 정부 시험법, 기술 보고서, 제조사 성능표, 학술 논문과 공개 데이터 저장소 대조. Deep Research 미사용.

## 0. 결론과 연구 판정

**권고 모델: 압축기 패키지별 전력–토출유량 성능 맵 + 부하/무부하/정지 상태기계 + 저장조 공기 질량수지 + 공장 수요·전달 경계별 에너지 장부.** 가장 작은 형태는 정속 부하/무부하 장비의 두 전력점과 한 토출점이다. 인버터(VSD) 장비에는 실측 또는 제조사 공개 부분부하 맵을 구간선형 보간한다. 저장조 압력, 제어 히스테리시스와 블로다운을 모델링하는 경우 실제 수요와 압축기 가동률을 별개로 보존한다.

이 권고는 다음의 결합이다. ISO 1217은 변위식 압축기의 인수시험, ISO 11011은 압축공기 시스템 전체의 공급·전달·수요 평가를 다룬다. NREL의 평가 지침은 부하별 전력 곡선이 제어 방식과 저장 용량에 따라 다른 것을 제시한다. Vyas 등의 이산시간 모델과 Maxwell–Rivera의 동적 모델은 저장조와 제어를 연결할 수 있는 근거다. 이 보고서의 상태기계·데이터 계약·검증 판정은 그러한 자료를 이용한 **설계 제안**이지 새로 시험하여 검증한 결과가 아니다.

출처:
- https://www.iso.org/standard/44769.html
- https://www.iso.org/standard/46580.html?browse=tc
- https://www.nrel.gov/docs/fy21osti/77820.pdf
- https://doi.org/10.3390/su131810340
- https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf

| 증거 구분 | 이 보고서의 판정 |
|---|---|
| 확립 | 질량·에너지 보존, 기준 상태를 명시한 유량 환산, 실전력 적분, 정의된 공급 경계의 비에너지, 측정 범위 내의 개별 장비 인수시험 |
| 통상 실무 | 압축기 제어 유형별 전력 곡선, 저장조와 압력밴드, 유량·전력·압력 동기 계측, 부하 프로파일 분할, 제조사 맵을 이용한 초기 모델 |
| 조건부/논쟁·미확정 | 모든 장비의 공통 무부하 전력비, 압력 1 bar 변화당 보편적 전력절감률, 짧은 사이클에서의 선형 전력비, 일반 성능표의 개별 공장 전이 가능성, 논문 자체의 적합도와 독립 검증의 동일시 |
| 미확보 | 동일 압축기의 상세 부분부하·흡입상태·압력·과도전력 계수와 동기 원시 수요 이력이 모두 공개되어 있으며 독립 검증까지 가능한 완전한 단일 데이터세트: not found |

분류 근거: https://www.iso.org/standard/44769.html ; https://www.iso.org/standard/46580.html?browse=tc ; https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://doi.org/10.3390/en14248395 ; https://doi.org/10.3390/su131810340 .

### 0.1 가정과 범위

- 공기 제조는 산업용 전동 압축기, 저장조, 공기 건조·여과 및 배관, 공정별 공압 수요로 한정한다. 가스 조성 변화·압축 공기의 열 회수 경제성·비상 안전계통의 설계는 별도 문제다.
- 고정 기준체적은 프로젝트에서 임의로 선택한 건조공기 100 kPa(abs), 293.15 K(20 °C)로 둔다. CAGI/NREL 참조조건과 맞추기 위한 선택이며, 모든 공장에서 쓰는 정상상태(Nm³)의 유일한 정의라는 뜻은 아니다. 출처: https://www.nrel.gov/docs/fy21osti/77820.pdf , §3.1.1.
- 공장 공정의 틱 길이가 고정되어 있다는 가정은 하지 않는다. 아래 30초 예는 계산 시험에만 사용하며, 실제 틱·내부 이벤트 시간은 엔진 계약에서 받는다.
- 저장조의 초기 축약형은 등온·균일 압력·이상기체로 제한한다. 온도·압력·습도 변동이 유의하거나 응축수·국소 유동을 설명해야 하면 추가 모형을 사용한다. 모델 근거: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf .
- 실측·표준·제조사 선언치·가이드의 예시 곡선·본 보고서의 계산 예는 서로 다른 증거 유형으로 저장한다. 공개 원시데이터를 찾지 못한 항목은 not found로 명시하고 추정값을 관측값으로 등록하지 않는다.

## 1. (a) 공정 경계 및 측정량

### 1.1 경계를 세 가지로 분리

ISO 11011:2013의 공급(supply), 전달(transmission), 수요(demand) 분할을 적용한다. 전력계와 유량계가 어디에 있는지에 따라 동일한 수치라도 의미가 달라진다. 출처: https://www.iso.org/standard/46580.html?browse=tc .

| 경계 ID | 전기 에너지 분자 | 공기량 분모 | 관측/용도 |
|---|---|---|---|
| B1 압축기 패키지 | 압축기 패키지 실전력 적분(패키지 내부 팬·오일 펌프 등 해당 패키지 시험 경계에 포함된 부하) | 패키지 출구를 통과한 토출 공기의 기준체적 | 개별 장비 성능 맵, 인수시험 |
| B2 공급 헤더 | B1들의 합과 경계 내 별도 건조기·냉각 보조기기 등의 전력 | 건조·여과 후 헤더로 공급된 기준체적 | 유틸리티 공급 효율 |
| B3 공정 소비 | B2의 전력 및 경계 내 추가 전달 보조 전력 | 해당 창에서 각 공정 경계에 실제 전달된 유용한 공기 기준체적 합 | 공장 서비스 효율 및 비용 배부 |
| B4 공정 개별 | 별도 로컬 압축기라면 직접 계측; 공유 헤더 사용이면 배부 전력 또는 한계 전력 | 개별 장비로 전달된 기준체적 및 압력·품질 조건 충족 체적 | 공정 레시피, 설비 상태와 연결 |

표는 ISO 11011 분할에 따른 본 보고서의 제안이다. 패키지 시험 경계의 근거: ISO 1217 및 미국 DOE 시험법, https://www.iso.org/standard/44769.html , https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; 시스템 경계 근거: https://www.iso.org/standard/46580.html?browse=tc ; 수요/누설/건조기/제어의 실무 사례: https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf .

주의: 압축기의 흡입실 환경과 웨이퍼 공정의 클린룸 국소 온도·습도·입자 농도를 같은 상태로 취급하지 않는다. 압축공기의 수분·입자·오일 등급과 압력은 실제 공정 포트에서 서비스 판정에 사용한다. ISO 8573-1은 압축공기 오염물의 순도 분류를 제시한다. 출처: https://www.iso.org/standard/46418.html . B3/B4는 그 기준을 시뮬레이터에 연결하는 제안이다.

### 1.2 FAD(Free Air Delivery)와 체적 기준

FAD는 압축기에서 실제 토출한 공기량을 흡입 측의 명시된 자유공기 조건으로 되돌려 표현하는 정격 유량이다. 따라서 고압 배관에서의 실제 체적유량이나 이론적 행정체적과 같다고 가정하지 않는다. 압축기 시험에 쓰이는 조건 및 보정 절차는 ISO 1217, CAGI 및 DOE 공개 시험법으로 확인한다.

출처: https://www.iso.org/standard/44769.html ; https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 .

| 기호 | 단위 | 의미 |
|---|---|---|
| $p_1,p_2$ | Pa(abs) | 압축기 흡입·토출 절대압 |
| $p_{2,g}$ | Pa(gauge) | 토출 게이지압 |
| $p_a$ | Pa(abs) | 현장 대기압 |
| $T_1,T_2,T$ | K | 흡입·토출·계측 단면 온도 |
| $\phi$ | 1 | 상대습도(0~1) |
| $p_{sat}(T)$ | Pa | 온도 T의 포화 수증기압 |
| $p_{da}$ | Pa | 건조공기 분압 |
| $R_{da}$ | J/(kg·K) | 건조공기 기체상수, 계산에서는 약 287.05 |
| $q_{act}$ | m³/s | 해당 계측 단면의 실제 체적유량 |
| $q_1$ | m³/s | 실제 흡입 상태로 환산한 토출 공기의 체적유량 |
| $\dot m_{da}$ | kg/s | 건조공기 질량유량 |
| $q_r,Q_r$ | m³(ref)/s | 명시된 공통 기준상태의 공기 유량; 대문자는 용량 또는 정격에 사용 |
| $V_r$ | m³(ref) | 시간창을 통과한 기준체적 |
| $P$ | kW | 실전력 |
| $E$ | kWh | 시간 적분한 전기에너지 |

다음은 NREL §3.1.1의 표준/실제 조건 유량 보정과 이상기체식으로부터 유도한 프로젝트용 환산식이다. 건조공기 질량 보존을 기준으로 한다. 출처: https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf .

$$
p_2=p_{2,g}+p_a,\quad p_{da}=p-\phi p_{sat}(T)
$$

$$
\rho_{da}=\frac{p_{da}}{R_{da}T},\qquad
\rho_r=\frac{p_r}{R_{da}T_r}
$$

$$
\dot m_{da}=\rho_{da}q_{act},\qquad
q_r=\frac{\dot m_{da}}{\rho_r}
=q_{act}\frac{p-\phi p_{sat}(T)}{p_r}\frac{T_r}{T}
$$

여기서 $p_r=100000$ Pa, $T_r=293.15$ K, 기준 상대습도는 0이다. 이러한 보정은 이상기체·국소상태가 알려진 조건에서 사용하며, 습공기 질량을 건조공기 질량과 혼용하지 않는다. 이미 특정 표준 상태로 보정된 질량유량계의 값을 다시 보정하지 않는다. 포화증기압 물성 상관식의 독립 비교 데이터: 이번 C101 범위에서는 not found. 이 물성은 기존 엔진의 검증된 물성 모듈에서 받는 것을 권고한다.

미국 DOE 공개 시험법은 압력·온도·유량·전기입력·필요한 보정 절차를 별도로 명시한다. 엄밀한 ISO 인수시험 계산의 모든 습도·응축수 보정 절을 위 축약식으로 대체할 수는 없다. 유료 표준 전문의 모든 계산식과 허용오차 원문을 무료 공개 문서에서 확인: not found. 출처: https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 .

### 1.3 단위당 에너지의 정확한 분모

틱 $k$의 길이를 $\Delta t_k$ [s]라고 한다. 평균 실전력 $\bar P_k$ [kW], 평균 기준유량 $\bar q_{r,k}$ [m³(ref)/s]에 대하여

$$
E_k=\frac{\bar P_k\Delta t_k}{3600},\qquad
V_{r,k}=\bar q_{r,k}\Delta t_k
$$

$$
SEC_W=\frac{\sum_{k\in W}E_k}{\sum_{k\in W}V_{r,k}}
\quad [\mathrm{kWh/m^3(ref)}]
$$

상수 유량에서 $SEC=P/(3600q_r)$, 유량을 m³/min으로 쓰면 $SEC=P/(60q_{r,min})$이다. 순간 SEC의 산술평균을 전체 SEC로 사용하지 않는다. 무부하·정지 중 $V=0$이어도 소비전력은 합계에 넣으며, 분모가 0인 창의 SEC는 정의하지 않는다(undefined). 이 식은 에너지·체적 적분과 비에너지 정의의 직접적인 유도다. 표준 근거: ISO 1217 Amd 1:2016, https://www.iso.org/standard/66998.html ; NREL, https://www.nrel.gov/docs/fy21osti/77820.pdf .

CAGI식 $S$ [kW/(100 acfm)]과 단위변환:

$$
1~\mathrm{ft^3}=0.028316846592~\mathrm{m^3},
\quad SEC=\frac{S}{100\cdot60\cdot0.028316846592}
=\frac{S}{169.901079552}
$$

이는 동일한 공기 기준 상태에 대해서만 성립하는 단위변환이다. SCFM, ACFM, FAD, Nm³/min 사이에 조건을 생략하고 이 변환만 적용하지 않는다. 제조사 표의 단위 예: https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 ; NREL 보정 절: https://www.nrel.gov/docs/fy21osti/77820.pdf .

### 1.4 실제 측정 계획

| 채널 | 측정 경계·방법 | 필수 기록 |
|---|---|---|
| 실전력 $P$ | 압축기 패키지 전원 입력에 3상 전력분석기; 별도 건조기 등 독립 계량 | 시간 평균 kW, 적산 kWh, 계기 모델·정확도·교정일·측정 범위 |
| 토출유량 | 시험용 또는 현장 유량계, 명확한 측정 단면에서 기록 | 측정 원리, 유량 범위, 보정상태, 온도·압력·습도, 양방향 유량 여부 |
| 흡입 상태 | 실제 흡입부의 절대압, 온도, 상대습도 | 대기압과 흡입 손실을 구분 |
| 토출/헤더/포트 압력 | 각 측정 단면에 압력 센서, 게이지/절대 단위 구분 | 제어 밴드, 순간 및 평균 압력, 최소 서비스 압력 |
| 제어 상태 | PLC 또는 압축기 통신에서 loaded/unloaded/off, speed, 타이머 수집 | 모드 천이와 시작/정지 시각, 실제 토출량 |
| 수요 | 공정 포트 또는 분기 헤더 유량계, 생산 상태와 동기화 | 총 수요, 실제 전달, 규격 충족 체적, 비생산 수요 |
| 저장 | 저장조 유효체적, 압력, 공기 온도 | 초·말 저장 상태, 누설·퍼지 배출 위치 |
| 품질 | 필요한 경우 노점, 입자·오일 측정 | 규격 등급, 측정 위치, 공정 최소조건 |

출처 및 근거: DOE 시험 절차 §2, §3, https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; DOE/CAC Sourcebook, https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf ; NREL 평가 프로토콜, https://www.nrel.gov/docs/fy21osti/77820.pdf ; ISO 8573-1, https://www.iso.org/standard/46418.html . 표의 프로젝트 데이터 계약은 권고사항이다.

정확도에 관하여 미국 DOE 10 CFR 431 Subpart T Appendix A §2.1은 해당 전기입력 등을 측정하기 위해 결합 계기 정확도를 명시하고, 기본 공급 주파수에서 측정값의 ±2.0% 조건과 개별 정확도 제곱합의 제곱근 정의를 제공한다. 직접 계측한 밀도 정확도 조건은 ±1%다. 시험 환경 온도 범위는 68–90 °F(20–32.2 °C), 시험 안정화 구간은 적어도 15분의 16개 판독값, 판독 간격은 10–60초로 명시한다. 구체적인 적용 계측량과 보정은 해당 절을 따라야 하며 이 값을 모든 현장 계기의 보편 오차로 취급해서는 안 된다. 예를 들어 동 법규의 실험실 토출 압력 탭 위치 지침은 일반 공장 말단 설치 지침과 다르다. 출처: https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 .

부하율은 세 가지를 구별한다.

$$
x_Q=\frac{\bar q_{r}}{Q_{L,r}},
\quad f_L=\frac{t_L}{t_W},
\quad f_{run}=\frac{t_L+t_U+t_B}{t_W}
$$

- $x_Q$: 동일 기준의 평균 유량/전부하 용량.
- $f_L$: 창 중 실제 부하 모드의 시간 비율.
- $f_{run}$: 부하·무부하·블로다운 등 회전 상태의 시간 비율(장비 상태 정의에 맞춰 조정).
- VSD의 정격 속도 대비 실제 속도 비율은 별도 필드다. 속도 비율, 모터 부하율, 토출 용량비는 서로 대체하지 않는다.

근거: 제어별 부하율/전력비 자료 https://www.nrel.gov/docs/fy21osti/77820.pdf ; 현장 모터 정격 대비 전력 측정과 제어 유형 구분 https://doi.org/10.3390/en14248395 . 위 세 비율 분리는 프로젝트 정의다.

## 2. (b) 표준 및 지배식

### 2.1 표준과 지침의 역할

| 문헌/기관 | 적용 | 이 연구의 활용 및 제한 |
|---|---|---|
| ISO 1217:2009, Displacement compressors — Acceptance tests | 변위식 압축기의 인수시험 | 토출유량, 입력전력의 시험 경계; 전체 공장 평가 대체 불가. https://www.iso.org/standard/44769.html |
| ISO 1217:2009/Amd 1:2016 | 등엔트로피 효율 및 비에너지 관련 개정 | 제조사 맵 효율의 비교 참조. https://www.iso.org/standard/66998.html |
| ISO 11011:2013, Compressed air — Energy efficiency — Assessment | 공급·전달·수요 시스템 평가 | B1~B4 경계 설계 근거. https://www.iso.org/standard/46580.html?browse=tc |
| ISO 8573-1:2010 | 압축공기 순도 분류 | 유량뿐 아니라 공급 품질 판정. https://www.iso.org/standard/46418.html |
| ASME EA-4, Energy Assessment for Compressed Air Systems | 시스템 에너지 평가 | ISO 11011과 함께 공장 경계의 평가 참조. https://www.asme.org/codes-standards/find-codes-standards/energy-assessment-for-compressed-air-systems |
| US DOE 10 CFR 431 Subpart T Appendix A | 규제용 압축기 시험법 | 공개 시험 조건·계측·보정·효율 정의의 검토 가능 원문. https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 |
| CAGI Performance Verification Program | 참여 제조사의 선언 성능 검증 제도 | 제조사별 데이터시트 비교; 개별 시트가 모두 독립시험된 것은 아님. https://www.cagi.org/performance-verification/ |
| Benton, Burns, Zahlan (2021), NREL/SR-7A40-77820, Chapter 22: Compressed Air Evaluation Protocol | 평가에 쓰는 부하-전력 곡선 및 계측 | 범용 초기 곡선과 현장 검증 설계. https://www.nrel.gov/docs/fy21osti/77820.pdf |

ISO 원문 유료 부분에 접근하지 않았으므로 공개 초록과 공개 정부 시험법이 지원하는 수준만 주장한다. 미국 DOE VSD 효율 시험의 40%, 70%, 100% 유량 지점 및 각각 0.25, 0.50, 0.25의 규제용 가중치는 공장 수요의 실제 시간분포와 다르다. 출처: https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 , §3.4. 이를 공장의 실제 부하율로 입력하지 않는다.

### 2.2 열역학 기준식 — 정격 점검용, 전력 맵의 대체물이 아님

건조 이상기체의 단열 가역 압축을 기준으로 두면 다음과 같다.

$$
r=\frac{p_2}{p_1},\qquad
F(r)=\frac{\gamma}{\gamma-1}
\left(r^{(\gamma-1)/\gamma}-1\right)
$$

$$
P_{is}=\frac{p_1q_1F(r)}{1000}
\quad [\mathrm{kW}],\qquad
\eta_{is}=\frac{P_{is}}{P_{el}}
$$

$p_1,p_2$는 절대압 Pa, $q_1$은 실제 흡입상태 기준의 토출량 m³/s, $\gamma=c_p/c_v$는 비열비(공개 DOE 시험의 계약 조건에서는 1.400), $P_{el}$은 패키지 실전력 kW이다. 압력비를 계산할 때 psig/bar(g)를 직접 나누지 않는다. 이상기체 단열 가역 일과 패키지 효율 비교의 근거: ISO 1217 개정 및 DOE Appendix A §3의 계산식, https://www.iso.org/standard/66998.html , https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 .

참조 전부하점 $(p_{10},q_{10},r_0,P_{L0})$ 주변에서만 사용 가능한 압력 보정 후보(보고서의 설계 제안):

$$
P_L(p_1,q_1,r)=P_{aux}+
(P_{L0}-P_{aux})
\frac{p_1q_1F(r)}{p_{10}q_{10}F(r_0)}
$$

$P_{aux}$는 회전 중 별도 고정 보조전력으로 간주한 값이다. 전부하 효율과 보조전력이 근방에서 일정하다고 둔 가설이며, 실제 압축기 단계별 중간냉각, 오일분사, 모터·인버터 효율 등을 예측하는 일반 물리식은 아니다. $q_1$ 자체도 흡입 온도·압력, 압력비, 회전수에 따라 달라질 수 있으므로 성능표 없이 독립적인 정격 유량 보정계수를 임의로 만들지 않는다. 동일 장비의 여러 흡입 온도·습도·압력비에서 이 보정의 유효범위를 독립적으로 검증한 공개 데이터: not found. 관련 측정 연구 https://doi.org/10.3390/en14248395 ; 공식 효율 계산 https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 .

압축비와 전력의 단조 관계가 압축기 이상 일에는 존재하더라도, 여러 기기가 순차 제어되는 시스템의 총 소비전력 절감과 동일하지 않다. Maxwell–Rivera의 모델은 제어·저장·기기 구성에 따른 시스템 거동을 보여 준다. 출처: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf .

### 2.3 최소 모델 M0 — 평균 부하/무부하

정속 부하/무부하 제어에서 무부하 시 유용 토출유량을 0으로 놓고, 장비는 정지하지 않으며 블로다운 과도구간을 무시한다. 한 평가 창에서 저장량 변화가 0이고 유량을 모두 같은 기준으로 환산한 경우, 토출 용량비 $x=x_Q=f_L$가 된다.

$$
a=\frac{P_U}{P_L},\qquad
\bar P=P_L[x+a(1-x)]
$$

$$
SEC_L=\frac{P_L}{3600Q_{L,r}},\qquad
SEC(x)=SEC_L\left[(1-a)+\frac{a}{x}\right],\quad 0<x\leq 1
$$

$P_U,P_L$은 충분히 안정된 무부하·전부하 실전력 [kW], $a$는 그 비율 [1], $Q_{L,r}$은 전부하 기준유량 [m³(ref)/s]. 예: $a=0.25,x=0.5$인 가상 장비의 평균전력은 $0.625P_L$, 단위당 에너지는 전부하의 1.25배이다. $x=0.1$에서는 각각 0.325배, 3.25배다. 예시 수치들은 식에서 계산한 것으로 실제 특정 모델의 계측 결과가 아니다.

이 식은 상태별 전력 가중평균에서 직접 유도되며, NREL Table 1의 이상화한 무부하 곡선과 기술 지침의 무부하 전력 개념에 근거한다. 실제 급속 사이클의 비선형 곡선과 다를 수 있다. 출처: https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://prod-natural-resources.azure.cloud.nrcan-rncan.gc.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air .

### 2.4 권고 모델 M1 — 이산 상태와 저장조

Maxwell, G. M. 및 Rivera, J. (2003), Dynamic Simulation of Compressed Air Systems, ACEEE Summer Study on Energy Efficiency in Industry, 질량·압력 동적식. Vyas, A.; Jeon, Y.; Wang, B. (2021), Sustainability 13(18), 10340, 압축기 전력·저장조·이산시간 수요 모델(Eqs. 1–11). 이들로부터 엔진용 축약형을 구성한다. 출처: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf ; https://doi.org/10.3390/su131810340 .

상태 $z$는 OFF, LOAD, UNLOAD, BLOWDOWN, 필요시 STARTING 및 VSD_RUNNING으로 둔다. 각 모드 $j$의 틱 내 시간 $\Delta t_{j,k}$와 비율 $f_{j,k}$를 보존한다.

$$
\sum_j f_{j,k}=1,\quad
f_{j,k}=\frac{\Delta t_{j,k}}{\Delta t_k}
$$

$$
E_{pkg,k}=\frac{1}{3600}\sum_j
\int_{\text{mode }j\text{ in }k} P_j(t)\,dt
$$

$$
V_{gen,k}=\sum_j\int_{\text{mode }j\text{ in }k}q_{j,r}(t)\,dt
$$

모드별 전력과 공급량 예: LOAD $(P_L,Q_L)$, 안정 UNLOAD $(P_U,0)$, OFF $(P_{off},0)$, BLOWDOWN $(P_B(t),q_B(t))$. $P_{off}$도 제어기·대기부하가 계측되면 0이 아닌 값으로 입력한다. $q_B$는 실제 네트워크에 공급되는 유량이며 블로다운 배출을 무조건 헤더 유량에서 한 번 더 차감하지 않는다. 상태별 독립 측정을 요구한다.

저장조 건조공기 질량 $m$ [kg], 유효체적 $V_s$ [m³], 온도 $T_s$ [K]라 하면 질량 보존의 이산형은

$$
m_{k+1}=m_k+\Delta t_k
\left[\sum_i\overline{\dot m}_{gen,i,k}
-\sum_h\overline{\dot m}_{del,h,k}
-\overline{\dot m}_{leak,k}
-\overline{\dot m}_{purge,k}\right]
$$

여기서 gen은 저장조 경계로 들어오는 공급, del은 경계에서 나간 실제 수요 충족량, leak은 누설, purge는 건조기·밸브 등의 배출 중 해당 경계를 가로지르는 것만 의미한다. 각 항 단위 kg/s. 계측 경계 바깥의 누설·퍼지를 중복 차감하지 않는다. 등온 이상기체에 대해

$$
p_{s,k}=\frac{m_k R_{da}T_s}{V_s}
$$

$$
B_k=\frac{m_k}{\rho_r},\quad
C_s=\frac{V_s}{R_{da}T_s\rho_r},\quad
\frac{dp_s}{dt}=\frac{1}{C_s}(Q_{gen,r}-D_r)
$$

$B_k$는 저장된 기준체적 [m³(ref)], $C_s$는 압력당 기준체적 [m³(ref)/Pa], $D_r$은 저장 경계를 떠나는 총 유량(공정 전달+누설+해당 퍼지) [m³(ref)/s]. $p_s$는 절대압. 압력밴드 $p_{lo},p_{hi}$ 사이의 기준체적은

$$
\Delta B=C_s(p_{hi}-p_{lo}).
$$

단일 정속 압축기, 일정한 수요 $0<D_r<Q_{L,r}$, 즉시 천이, 안정 무부하에서 토출 0이라면

$$
t_{load}=\frac{\Delta B}{Q_{L,r}-D_r},\qquad
t_{unload}=\frac{\Delta B}{D_r}
$$

$t$ 단위 s. 합으로 나누면 $f_L=D_r/Q_{L,r}$가 되어 M0에 연결된다. $D_r=0$이면 무부하 하강시간 공식은 무한대 또는 해당 배출 경계에 따라 별도 처리하고, $D_r\geq Q_{L,r}$이면 이 순환식이 성립하지 않는다. 압력 부족을 발생시키거나 다른 장비를 기동해야 한다. 유도 근거: Maxwell–Rivera 및 Vyas 등의 질량·압력식, 위 두 URL.

#### 블로다운 과도전력

정속 오일분사식 장비는 무부하 전환 후 내부 압력 감소 과정에서 즉시 안정 무부하 전력에 도달한다고 가정하기 어렵다. DOE/CAC Sourcebook Fact Sheet 5는 전형적인 블로다운에 약 40초, 재부하에 약 3초가 걸리는 예를 설명한다. Maxwell–Rivera 2003 Fig. 3은 약 40초의 전력 전이, 정격전력의 60%에서 30%로 내려가는 **가정 모델**과 5분 정지 지연을 사용했다. 어느 값도 모든 장비의 독립 측정 상수가 아니다. 출처: https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf .

선형 또는 지수 근사를 선택할 수 있다. 예를 들어 지수형 후보:

$$
P_B(t)=P_U+(P_{B0}-P_U)e^{-t/\tau_B}
$$

$$
E_B(t_a,t_b)=\frac{P_U(t_b-t_a)+
(P_{B0}-P_U)\tau_B(e^{-t_a/\tau_B}-e^{-t_b/\tau_B})}{3600}
$$

$\tau_B$ [s], $P_{B0}$ [kW], $t_a,t_b$ [s]는 무부하 전환 이후의 시간이다. 독립적인 실제 모델별 $\tau_B$ 측정 범위: not found. 40초 블로다운 시간과 지수 시정수는 같은 양이 아니다. 따라서 위 식의 계수는 장비 데이터로 식별할 때만 실측으로 표시한다. 계측 자료가 없으면 NREL의 경험 곡선을 사용하거나 과도전력 불확실성 범위를 함께 출력하는 방안을 제안한다.

제어 규칙은 다음과 같이 모델링한다.

1. LOAD에서 상한압 도달 시 UNLOAD/BLOWDOWN으로 천이.
2. UNLOAD에서 하한압 도달 시 LOAD로 천이. 무부하 유지 후 정지시간, 최소 기동·정지시간은 실제 PLC/제조사 설정으로 받음.
3. OFF 상태에서 재기동 조건 충족 시 기동 이벤트를 처리. 기동에너지는 실측치가 있을 때 별도 더하되, 이미 해당 시간의 실전력을 적분했다면 중복 가산하지 않음.
4. 틱 안에서 압력 경계를 넘는 시점을 계산하고 그 시점에서 구간을 나눔. 예컨대 위 등온 조건에서는 $t_{hit}=C_s(p_{target}-p_s)/(Q_{gen,r}-D_r)$가 양수이고 남은 틱보다 작을 때 분할.
5. 상태가 변화하거나 수요가 변하는 이벤트에서 재계산. 압력과 질량의 비물리적 음수 보정으로 오차를 숨기지 않고 공급 부족을 별도로 기록.

이들은 본 보고서의 구현 권고이며, 배경 제어·저장 물리의 출처는 https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://doi.org/10.3390/su131810340 ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf 이다.

### 2.5 VSD 모델 M2

VSD는 장비별 실측 또는 CAGI 성능표의 유량·전력 점을 사용한다. 보간식:

$$
P(q)=P_i+(P_{i+1}-P_i)\frac{q-q_i}{q_{i+1}-q_i},
\qquad q_i\leq q\leq q_{i+1}
$$

$p_2,p_1,T_1,\phi$의 측정 조건을 키로 저장한다. 압력과 흡입 상태가 다른 맵을 보간할 때에는 충분한 실측 점을 요구한다. 제조사 최소속도 이하에서 위 식을 0까지 무조건 외삽하지 않는다. 최소유량 미만은 별도 on/off 또는 load/unload 제어 모델로 처리하며, 최대유량을 초과한 수요는 미충족 수요나 추가 장비의 기동으로 기록한다. 근거: https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 ; https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://doi.org/10.3390/en14248395 .

### 2.6 시스템 총전력 및 공정 장부

$$
E_{facility,W}=\sum_iE_{pkg,i,W}+E_{dryer,W}
+E_{cooling,W}+E_{other,W}
$$

$$
SEC_{facility,W}=\frac{E_{facility,W}}
{\sum_h V_{del,h,W}}
$$

패키지에 포함된 냉각 팬 등을 별도 항에서 다시 합산하지 않는다. 건조기 퍼지로 손실된 공기가 이미 건조기 후단의 유량계에 반영되었다면 손실을 유량에서 다시 빼지 않는다. 전력 분모의 기준상태와 시간창을 일치시킨다. B3의 공기량 분모에는 공정별 전달량만, B2에는 공급 헤더량만 들어간다. 근거: https://www.iso.org/standard/46580.html?browse=tc ; https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf .

프로젝트 정의:

$$
V_{good,h}=\int q_{del,h,r}(t)
\mathbf{1}\{p_h(t)\geq p_{min,h},\ quality_h(t)\in spec_h\}\,dt
$$

$$
V_{unmet,h}=\int\max(q_{req,h,r}-q_{del,h,r},0)\,dt
$$

$h$는 공정 식별자, req는 요청량, del은 실제 전달량, good은 품질·압력 충족량이다. 일치하는 기준과 조건에서 물리적 전달량과 유효 서비스량을 모두 출력하고, 부족한 서비스가 마치 에너지 절감처럼 보이지 않게 한다. 품질 기준의 근거: https://www.iso.org/standard/46418.html .

저장량 장부는

$$
V_{gen}-\sum_h V_{del,h}-V_{leak}-V_{purge}=\Delta B
$$

이다. 저장 압력이 높은 초기 상태를 소비하거나 종료 시 높은 압력으로 남기는 두 정책을 공평하게 비교하려면 초·말 저장 상태를 일치시키거나 $\Delta B$를 별도 결과로 보고한다. 미래 에너지 비용을 임의로 보충하는 방식은 이 연구의 실측 근거가 없으므로 기본 모델에 넣지 않는다.

공유 유틸리티에서는 개별 공정이 요청하는 유량에 의해 전력이 계단식으로 바뀔 수 있으므로, 단순 배부와 한계에너지를 구분한다. 배부 예: 동일 시간창에서 $E_h=E_{facility}V_{del,h}/\sum_hV_{del,h}$; 분모가 0이면 공통 대기전력으로 보관. 한계에너지는 동일 초기 상태와 외생조건의 두 모델 실행에서 공정 수요의 변화 전후 $E_{facility}$ 차이로 산출한다. 두 식은 비용 배부·비교 목적의 제안이며, 개별 공정에서 직접 측정한 압축기 전력으로 표시하지 않는다. 근거: ISO 11011 시스템 경계 https://www.iso.org/standard/46580.html?browse=tc ; 복수 압축기 제어 사례 https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf .

## 3. (c) 발표된 계수와 조건, 적용 범위

### 3.1 범용 초기 곡선: 가이드이지 독립 측정 분포가 아니다

Natural Resources Canada/CEATI의 Energy Efficiency Reference Guide: Compressed Air는 무부하 상태의 오일분사식 스크루 압축기에 대해 전부하 전력의 약 15–35%를 설명한다. DOE/CAC Sourcebook도 유사한 전부하 마력 대비 무부하 값을 제시한다. 분모가 실전력과 축출력인 자료를 구분한다. 이 수치는 개별 장비의 허용공차 또는 모집단의 신뢰구간이 아니다.

출처: https://prod-natural-resources.azure.cloud.nrcan-rncan.gc.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air ; https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf .

Benton, Nathanael; Burns, Patrick; Zahlan, Joel (2021), NREL, Chapter 22, report NREL/SR-7A40-77820, §3.1, Table 1. 다음은 표의 일부를 발췌한 수치이며 전부하 소비전력 대비 백분율이다. 표 자체는 Scales와 McCulloch의 자료에 기초한 일반 제어 유형 곡선이다. 개별 장비 독립 반복시험으로 얻은 계수 범위가 아니다.

| 토출 용량비 % | 오일프리 L/U | L/U 1 gal/cfm | L/U 3 gal/cfm | L/U 5 gal/cfm | L/U 10 gal/cfm | 흡입 조절, 블로다운 없음 | VSD, 무부하 | VSD, 정지 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 27 | 27 | 27 | 27 | 27 | 71 | 12 | 0 |
| 10 | 34 | 32 | 34 | 36 | 35 | 74 | 20 | 12 |
| 20 | 42 | 63 | 54 | 44 | 42 | 76 | 28 | 24 |
| 40 | 56 | 81 | 73 | 65 | 60 | 82 | 45 | 41 |
| 50 | 64 | 87 | 79 | 70 | 68 | 86 | 53 | 53 |
| 70 | 78 | 95 | 90 | 85 | 83 | 92 | 71 | 71 |
| 90 | 93 | 100 | 98 | 97 | 96 | 97 | 89 | 89 |
| 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |

전체 표와 각 셀의 근거: https://www.nrel.gov/docs/fy21osti/77820.pdf , Table 1(문서 인쇄 p. 11). Table 2에는 원심식 압축기의 다른 제어 곡선이 제시된다. 예컨대 낮은 유량의 무부하/블로오프에서 전력비가 상당히 높은 경우가 있어 정속 스크루의 두 점 식을 그 장비에 그대로 전이하지 않는다.

표에서 gal/cfm은 저장 용량/정격유량이다. 미국 갤런과 ft³/min 단위변환을 적용하면 1, 3, 5, 10 gal/cfm은 각각 약 8.02, 24.1, 40.1, 80.2초의 기하학적 체적/정격유량 비이다. **압력밴드에서의 실제 사이클 길이가 아니다.** $a=0.27$인 이상 L/U의 50% 수요 계산값은 63.5%로 오일프리 표의 64%와 유사하지만 1 gal/cfm L/U의 표 값은 87%다. 따라서 짧은 사이클에서 고정 전력 두 점만으로 전력과 저장 용량의 상호작용을 설명한다고 간주하면 안 된다. 표 값 출처: https://www.nrel.gov/docs/fy21osti/77820.pdf ; 비교값은 본 보고서의 계산.

DOE/CAC Sourcebook은 대표적으로 100 psig에서 단일단 오일분사식 스크루의 전부하 성능을 16–19 kW/100 cfm, 2단을 15–17 kW/100 cfm 정도로 비교한다. 동일 체적 기준의 환산은 각각 약 0.094–0.112, 0.088–0.100 kWh/m³이다. 이는 기술 안내의 대표 범위이며, 개별 장비 성능 보증·독립적으로 표본추출된 통계 범위가 아니다. 출처: https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf .

### 3.2 제조사 공개 성능점: 실제 제품별 독립 계수 후보

Werner Rauer (2021), Kaeser Compressors, CAGI Data Sheets: An apples to apples performance comparison, 기술자료, pp. 8–9. 표는 문서에 포함된 실제 데이터시트에서 가져왔다. 출처: https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 .

#### Kaeser SFC 90: VSD, 단일단, 공랭식

2020-07-01 데이터시트, 460 V/3상/60 Hz, 125 psig 토출 설정(약 8.62 bar(g)), 정격 모터 125 hp. Item 8의 각 점.

| 토출량 acfm | 패키지 입력 kW | 표기 비전력 kW/100 acfm | 계산 SEC kWh/m³(동일 기준) |
|---:|---:|---:|---:|
| 655 | 117.0 | 17.86 | 0.1051 |
| 490 | 87.4 | 17.84 | 0.1050 |
| 337 | 61.4 | 18.22 | 0.1072 |
| 228 | 44.7 | 19.61 | 0.1154 |
| 127 | 28.9 | 22.76 | 0.1340 |

출처: https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 , p. 8의 SFC 90 CAGI 데이터시트(모델명과 item 8로 찾을 수 있음). SEC 열은 표에 표시된 비전력을 위 단위변환으로 계산한 값이다. 최소 유량비는 $127/655=0.1939$, 최대 1.0. 시트의 zero-flow power item은 0 kW로 표시되지만 저전력 보고 관례 및 실제 정지/대기 상태를 구분해야 한다. 이 값만으로 최소속도 이하의 연속 운전 곡선을 구축하지 않는다. 이 데이터시트가 제공하는 실제 흡입 온도·습도·기압의 시험 시계열: not found.

#### Kaeser DSG 140-2A: 고정속도, 2단 오일프리, 공랭식

2020-07-01 데이터시트, 460 V/3상/60 Hz, 정격 토출압 115 psig(약 7.93 bar(g)), 최대 전부하 토출압 125 psig. 정격 조건 유량 576 acfm, 패키지 전부하 입력 114.7 kW, 제로 유량 입력 23.6 kW, 비전력 19.93 kW/100 acfm. 따라서 본 보고서가 계산한 $a=23.6/114.7=0.2058$, 전부하 SEC 약 0.1173 kWh/m³이다.

출처: https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 , p. 9의 DSG 140-2A CAGI 데이터시트. 같은 시트의 정격점과 제로 유량점에서 얻은 값이며, 부분부하 중간 점과 실제 사이클 길이·전력 파형은 not found.

CAGI 데이터시트의 공차 관련 주석에 기재된 유량/비에너지 허용공차 예는 다음과 같다.

| 유량 m³/min | 유량 허용공차 | 비에너지 허용공차 |
|---|---:|---:|
| <0.5 | ±7% | ±8% |
| 0.5–1.5 | ±6% | ±7% |
| 1.5–15 | ±5% | ±6% |
| >15 | ±4% | ±5% |

무부하 전력 허용공차 ±10%도 시트에 제시된다. 이는 제품 선언/인수시험의 허용공차로 해석하며 **개별 전력계의 계측 불확실성이나 실제 모델 오차의 표준편차로 해석하지 않는다.** CAGI 프로그램은 참여 제품의 성능 검증 체계를 제공하지만 이 시트 자체는 CAGI가 보고 수치를 개별적으로 독립 검증했다는 보증이 아니다. 특정 모델의 실제 제3자 시험 원본 로그 및 시험기기 불확실성: not found.

출처: https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 ; https://www.cagi.org/performance-verification/ .

### 3.3 실측 연구: 전력과 정격 모터의 비를 별도로 취급

Hummel, D.; Radgen, P.; Ülker, C.; Schelle, R. (2021), Energies 14(24), 8395, DOI 10.3390/en14248395. 공개 논문은 산업 압축기 측정과 실험실 시험을 포함하여 CAER(compressed air energy ratio)를 다룬다.

원문: https://doi.org/10.3390/en14248395 ; 공개 PDF 사본: https://psecommunity.org/wp-content/plugins/wpor/includes/file/2303/LAPSE-2023.16938-1v1.pdf .

$$
CAER=\frac{P_{el}}{P_{motor,rated,mech}}
$$

분모는 정격 모터의 기계출력 [kW]이며, 토출 체적이나 전부하 패키지 실전력이 아니다. 따라서 CAER=0.2라고 해서 $a=P_U/P_L=0.2$라는 뜻은 아니다.

논문 Table 2의 스크루 압축기 전부하 CAER 예는 약 0.84–1.23 범위이며, 예시 행은 다음과 같다.

| 모터 정격 기계출력 kW | 실제 운전압 bar(g) | 전부하 실전력 kW | CAER 계산 |
|---:|---:|---:|---:|
| 7.5 | 5.0 | 6.30 | 0.840 |
| 55 | 9.431 | 67.461 | 1.227 |
| 132 | 7.0 | 119.02 | 0.902 |

출처: https://doi.org/10.3390/en14248395 , Table 2; 계산은 표의 두 전력값의 비. Fig. 2에는 실전력과 부하 관련 표시의 변동, Fig. 3에는 30 kW VSD 장비의 약 27–92% 부하 범위 예, Fig. 5에는 복수 VSD 측정이 있다. 논문에서 22 kW급 장비의 무부하 CAER 0.19와 0.21 예를 제시한다. 이 값의 분모 역시 모터 정격 기계출력이다. 출처: 같은 DOI 및 공개 PDF.

실측 방법의 전력 로거 PEL103, 1초 단위의 측정, 전류 ±0.5%, 전압 ±0.2%가 논문에 보고되어 있다. 이 두 정확도만으로 실전력의 결합 불확실성을 계산할 수는 없다. 현장 유량·압력·부하 표시의 상당 부분은 압축기 자체 표시값으로, 모든 실측이 독립 유량계 인수시험인 것은 아니다. 모든 장비의 동기 유량·실전력 원시 표 및 개별 P의 불확실성: not found.

이 자료의 의미: CAER는 장비 이름판만을 사용하는 모델의 위험을 보여 주지만 FAD 분모를 직접 제공하지 않는 행으로 SEC를 보정해서는 안 된다.

### 3.4 이산시간 모델에 쓰인 가정 계수

Vyas, Jeon, Wang (2021), Sustainability 13(18), 10340, https://doi.org/10.3390/su131810340 ; 공개 PDF 사본 https://www.wisdomlib.org/uploads/journals/mdpi-sust/2021-volume-13-issue-18--2071-1050-13-18-10340-.pdf .

논문 Eqs. 1–2의 전력 추정은 정격 모터 hp, 모터 효율 $\eta_m$와 1.10 및 0.33의 인자를 이용한다.

$$
P_L=\frac{1.10\cdot0.746\cdot hp}{\eta_m},\qquad
P_U=\frac{0.33\cdot0.746\cdot hp}{\eta_m}
$$

정격 hp의 kW 환산을 포함하는 식이며, 이 식의 결과는 $P_U/P_L=0.30$이다. 본 연구에서는 이것을 **논문의 경험적 가정**으로만 등록한다. 현장 장비별로 독립 계측한 보편적 계수라는 증거는 not found. 논문에서는 0.01 min(0.6 s) 계산간격과 저장조 압력 갱신식을 사용한다(Eqs. 8–11). 이 값은 연구의 수치 설정이며 TAKT의 모든 틱에 요구하는 표준 간격이 아니다. 출처: 같은 논문.

### 3.5 계수 우선순위 및 모델 실패 범위

| 계수/조건 | 공개 범위·예 | 증거 유형 | 권고 |
|---|---|---|---|
| 안정 무부하 전력비 $a$ | 0.15–0.35 | NRCan/CEATI 가이드의 대표 범위 | 초기 불확실성 시나리오, 보정 후 교체. https://prod-natural-resources.azure.cloud.nrcan-rncan.gc.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air |
| $a$ 개별 제품 | 0.2058 DSG 140-2A | 제조사 표 두 전력점에서 계산 | 특정 모델·압력·조건에만 적용. https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 |
| VSD 용량비 | 0.1939–1, SFC 90 | 제조사 표 범위 | 범위 내 보간만 승인. https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 |
| 블로다운/재부하 | 약 40초/3초 예 | DOE 기술 가이드 | 개별 장비의 상태 로그로 재보정. https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf |
| 블로다운 지수 시정수 $\tau_B$ | not found | 독립 실측 범위 없음 | 추정/미확인 플래그, 장비 시험 |
| 순시 기동에너지 kWh/start | not found | 장비별 공개 실측 범위 미확보 | 기동 계측으로 식별 |
| 압력별 전부하 효율 변화 및 흡입습도별 FAD | 보편 계수 not found | 장비 의존 | 여러 상태의 실제 맵을 요구 |
| 저장 용량별 평균 전력 곡선 | 1/3/5/10 gal/cfm 등 | NREL 예시 | 명시한 제어 유형의 초기 맵. https://www.nrel.gov/docs/fy21osti/77820.pdf |

M0/M1/M2의 적용 중단 또는 등급 강등 조건(프로젝트 제안):

- 압력·흡입 온도·습도·속도·유량이 개별 맵의 검증 범위 밖이다. 제조사 표에 실제 흡입 조건이 없다면 흡입 상태 전이 검증은 미확보로 표시.
- 빠른 부하 전환에서 블로다운·기동 상태가 전력에 영향을 주지만 해당 전이 계수를 모른다.
- 저장조의 온도 변화, 압력파 또는 배관 분기 손실이 요구 관측량을 바꾼다. 단일 균일압 저장조의 예측을 각 공정 말단압으로 간주하지 않음.
- 오일프리·오일분사식·원심식·피스톤식 또는 다단기의 서로 다른 제어 곡선을 교환 사용하려 한다.
- 원심 압축기의 서지/블로오프 및 기계 보호, 다중 장비의 안티서지/시퀀싱을 표현해야 하는데 모델이 없다.
- 입력 전력이 패키지 밖에 있는 별도 건조기/냉각기의 영향을 포함하는지 알 수 없거나 공정 수요와 압축기 토출의 경계가 다르다.
- 시간창의 저장량 차이 또는 압력·품질 미달을 기록하지 않아 SEC가 비교 불가능하다.

배경 자료: https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf ; https://doi.org/10.3390/en14248395 ; https://www.iso.org/standard/46580.html?browse=tc . 정확한 범위 밖에서는 경고와 함께 결과를 탐색용으로 표시하고 검증 완료/인수시험 등급으로 승격하지 않는 것이 이 보고서의 권고다.

## 4. (d) 공개 성능 맵, 현장 수요 이력 및 불확실성

### 4.1 증거 목록 — 자료의 실제 위치

| ID | 문헌/데이터 | 수치의 위치 및 공개 정도 | 사용 등급 |
|---|---|---|---|
| D1 | Rauer (2021), Kaeser, CAGI Data Sheets | pp. 8–9 SFC 90 item 8, DSG 140-2A 정격·제로 유량점 | 공개 정적 맵, 제조사 선언. 독립 원시 시험 not found. https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 |
| D2 | Benton, Burns, Zahlan (2021), NREL/SR-7A40-77820 | §3.1.1 참조조건, §3.1.4, Table 1·2 제어별 곡선, Table 4 부하구간 예 | 공공 평가 가이드, 예시를 실측 원시데이터로 분류하지 않음. https://www.nrel.gov/docs/fy21osti/77820.pdf |
| D3 | Hummel, Radgen, Ülker, Schelle (2021), Energies 14(24) 8395 | Tables 1–2, Figs. 2, 3, 5; 실험실 및 현장 실측 일부 | 측정 기반 전력/정격, 모든 행의 FAD/전력 동기 로그 not found. https://doi.org/10.3390/en14248395 |
| D4 | Vyas, Jeon, Wang (2021), Sustainability 13(18) 10340 | Eqs. 1–11, Tables 1–2 및 전력/수요 모델 도표; 공개 집계값 | 시간 모델 및 집계 비교; 원시 이력은 공개 파일 not found. https://doi.org/10.3390/su131810340 |
| D5 | Arda, Z. (2025), Processes 13(11) 3590 | Tables 1–3; Fig. 2 계측 위치, Fig. 4 계측 장비, Figs. 5–7/9–11 전·후 전력·압력·유량 | 실제 공장 전후 이력 그래프와 계기 정확도; 원시 수치 파일 not found. https://doi.org/10.3390/pr13113590 |
| D6 | Taranto, McKane, Amon, Maulhardt (2007), ACEEE Summer Study on Energy Efficiency in Industry, Del Monte 사례 | Tables 1–2 시간별 및 주간 수치, Fig. 2 전력·유량·압력 이력, Figs. 3–4 구역별 유량 | 공개 계측 표·그림, 원시 6초 파일 not found. https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2007/21_2_041.pdf |
| D7 | Yuan, Lin, Wang, Mao, Zhang (2024), Zenodo 데이터 저장소 | preair_G.xlsx, preair_P.xlsx, micro_ele.csv 등 별도 파일 | 압축공기 유량/압력 공개 데이터 후보. 동일 압축기 실전력과의 매핑, 단위·계기·시간간격 및 파일 내부 수치 확인 not found. https://zenodo.org/records/13927178 |
| D8 | Maxwell & Rivera (2003), ACEEE Summer Study | Eqs. 1–2, Fig. 3 블로다운 가정, Fig. 6 예시 부하 | 동적 모델의 구조; 가정 프로파일을 현장 실측으로 사용하지 않음. https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf |

DOI 원문 접근이 제한된 일부 출판사 페이지는 공개 사본과 검색 인덱스의 본문을 교차 참조했다. D3 PDF 사본: https://psecommunity.org/wp-content/plugins/wpor/includes/file/2303/LAPSE-2023.16938-1v1.pdf . D4 PDF 사본: https://www.wisdomlib.org/uploads/journals/mdpi-sust/2021-volume-13-issue-18--2071-1050-13-18-10340-.pdf . D5 출판사 URL https://www.mdpi.com/2227-9717/13/11/3590 . 일부 PDF 페이지 스크린샷은 캐시/접근 오류로 시각 대조에 성공하지 못했으며, 위 표·수치는 읽을 수 있는 원문 텍스트/표 추출 기준으로 기록했다. 특히 표의 행·열과 원시 그림 좌표를 기계적으로 대량 디지타이즈한 데이터로 제시하지 않는다.

### 4.2 D5 현장 전후 계측: 수요·전력·압력이 함께 존재

Zaim Arda (2025), Processes 13(11), 3590. DOI: https://doi.org/10.3390/pr13113590 . 출판사: https://www.mdpi.com/2227-9717/13/11/3590 .

논문의 공장 사례는 37 kW급 IE2 모터의 오일분사식 부하/무부하 압축기 2대, 각 7 m³/min @ 7.5 bar의 사양, 500 L 저장조 2개, 냉동식 건조기 2대(각 11 m³/min, 압력노점 3 °C 표기)를 사용한다. baseline의 운전압은 약 7 bar로 제시된다. 논문 Fig. 2의 압력·유량 계측 위치에 따르면 P1/P2는 공급 전후, P3/P4는 링 배관 쪽이고 F1/F2는 링 배관 공급 측의 두 유량계다. 설명의 표현상 압축기 출구와 링 공급 위치를 혼용하지 말고 배관도 기준으로 실제 경계를 확인해야 한다. 24시간 기준·개선 측정을 각각 2분 간격으로 수행했다. 출처: 같은 DOI, Tables 1–3 및 Figs. 2, 4.

| 수치 | 기준 | 개선 | 자료 위치 |
|---|---:|---:|---|
| 평균 압축기 전력 | 57.1 kW | 38.5 kW | 전력 결과 및 Figs. 5, 9 |
| 하루 압축기 전기에너지 | 약 1371 kWh | 924 kWh | 집계 결과 |
| 생산 중 유량 예 | 약 11–12 m³/min | 시간 그래프 참조 | Figs. 7, 11 |
| 비생산/정적 수요 예 | 약 4 m³/min | 약 1.2 m³/min | 유량 그래프 및 해석 |
| 설정압 | 약 7.0 bar | 약 6.5 bar, 제어 범위 6.3–6.7 bar | Figs. 6, 10 및 개선 설명 |

모든 행 출처: https://doi.org/10.3390/pr13113590 . 전력은 논문의 압축기 전력이며 건조기 전기입력 합산 여부가 확정되지 않으므로 B2 전체 전력과 동일시하지 않는다. 누설량 감소와 압력 변경 등 여러 개선이 동시에 이루어졌으므로 단일 압력 보정계수의 인과 효과를 분리하는 시험은 아니다.

계기 관련 Table 2:

| 항목 | 논문 보고 범위 | 논문 보고 정확도 | 주의 |
|---|---|---|---|
| 전력 | 0.7–746 kW | ±3% | 정확도의 통계적 커버리지 not found |
| 압력 | 0.01–14 bar | ±0.05% | FS 대비인지 판독값 대비인지 not found |
| 유량 | 0–27.70 m³/min | ±1.5% | 기준상태와 오차의 분모 상세 not found |

출처: https://doi.org/10.3390/pr13113590 , Table 2. 이 표는 계기의 보고 정확도이며 전체 데이터 처리·설치·교정 불확실성은 아니다. 실제 2분 간격의 동기 원시 CSV/XLS 및 개별 압축기의 상태로그·흡입상태·각 건조기 실전력: not found. 논문의 데이터 가용성 안내는 합리적인 요청에 의한 제공으로 읽히므로 공개 원시 데이터세트로 분류하지 않는다.

### 4.3 D6 실제 공장 측정값: 공개 시간별 표

Taranto, McKane, Amon, Maulhardt (2007), ACEEE Summer Study on Energy Efficiency in Industry, Del Monte 식품 제조 사례. 원문 PDF: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2007/21_2_041.pdf .

이 자료는 총 공기 수요, 가동 압축기 용량, 전력, 압력과 효율 지표를 시간별로 보여 준다. 논문 Table 1 일부:

| 시각 표기 | 실제 수요 scfm | 운전 중 용량 cfm(원표 표기 기준) | 평균 헤더 압력 psig | 보고 전력 kW |
|---|---:|---:|---:|---:|
| 02:00 | 2976 | 4318 | 101.5 | 711.6 |
| 03:00 | 3034 | 4318 | 101.5 | 728.1 |
| 04:00 | 3239 | 4318 | 101.6 | 758.7 |
| 18:00 | 3002 | 4318 | 100.4 | 731.9 |
| 19:00 | 3047 | 4318 | 100.1 | 733.6 |
| 20:00 | 3139 | 3876 | 98.4 | 730.3 |
| 21:00 | 3188 | 4318 | 100.0 | 751.3 |
| 22:00 | 2968 | 4318 | 93.3 | 664.2 |
| 23:00 | 2972 | 3746 | 90.7 | 658.0 |

수치 전체 출처: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2007/21_2_041.pdf , Table 1. 이는 원표 일부의 전사이며 별도 디지타이즈 추정값이 아니다. 시간 구간의 레이블이 구간 시작인지 종료인지 실험 데이터 계약에서 원문과 대조해 확정해야 한다.

Table 2의 날짜별 지점 예:

| 지점 | 수요 scfm | 가동용량 cfm | 비전력 kW/100 cfm | CASE scf/kWh | 계산 SEC kWh/m³(원자료 기준 상태) |
|---|---:|---:|---:|---:|---:|
| 08/26 04:00 | 3503 | 3746 | 19.9 | 302.1 | 0.1169 |
| 08/21 04:00 | 1894 | 4096 | 31.7 | 189.4 | 0.1865 |

여기서 CASE는 원문에 표기한 공급 공기량/전기에너지 지표이며 $SEC=1/(CASE\cdot0.028316846592)$. 원자료 SCFM의 구체적인 참조 온도·절대압·습도는 not found이므로 프로젝트 20 °C/100 kPa 기준의 절대값으로 재라벨링하지 않는다. 출처: 같은 PDF, Table 2. 원문 Fig. 2 부근의 특정 시각 CASE 설명(256.1)과 Table 1의 해당 표기(250.0)가 일치하지 않는 것으로 읽혀 이 보고서는 표의 직접 수치로 재현 시험을 설계한다. 원시데이터로 원인을 확인: not found.

계측 정보: 구역별 진단 계측에서 열식 질량유량계의 센서 정확도 ±2%, 압력센서 범위 0–200 psig, 정확도 ±0.15% FS(계산상 ±0.3 psi, 약 ±2.07 kPa), 10 ms 샘플링을 6초 평균으로 기록한 설명이 있다. 전력의 일부는 전류 기반 추정이므로 모든 표의 전력이 직접 실전력 계측이라고 주장할 수 없다. 시간별 상설 계측표 전체에 적용되는 결합 불확실성과 정확한 참조 상태: not found. 출처: 같은 PDF, p. 2-167 부근 및 Figs. 2–4.

### 4.4 D4 연구의 정확도 수치 재계산 — 표기 문제

Vyas, Jeon, Wang (2021), Sustainability 13(18), 10340, Table 1의 대상 장비 조건: 40 hp, 모터 효율 0.924, 상·하한압 125/105 psig, 제시된 공기 유량 105 cfm, 저장조 53.47 ft³(약 400 US gal). 이 자료는 논문의 시뮬레이션 조건이며 그 105 cfm을 무조건 개별 압축기의 정격 FAD로 라벨링하지 않는다. 출처: https://doi.org/10.3390/su131810340 ; 공개 사본 https://www.wisdomlib.org/uploads/journals/mdpi-sust/2021-volume-13-issue-18--2071-1050-13-18-10340-.pdf .

Table 2의 모델과 실제 비교값을 다시 계산했다.

| 관측량 | 실제(원문) | 예측(원문) | 계산한 예측−실제 | 계산한 부호 있는 상대오차 |
|---|---:|---:|---:|---:|
| 2분 피크 전력 kW | 28.42 | 28.92 | +0.50 kW | +1.759% |
| 15분 피크 전력 kW | 26.68 | 26.49 | −0.19 kW | −0.712% |
| 평균 전력 kW | 26.13 | 26.37 | +0.24 kW | +0.918% |
| 총 에너지 kWh | 85.35 | 86.01 | +0.66 kWh | +0.773% |

원문 수치: 같은 DOI, Table 2. 상대오차 정의 $100(\hat y-y)/y$. 원문 APE 열의 0.02%, 0.01% 등의 표기는 표시된 실측·예측값을 분모로 계산한 백분율과 일치하지 않는다. 비율을 반올림하고 %를 붙인 것일 가능성은 있지만 원인을 원저자가 확인했다는 자료는 not found. 따라서 해당 논문의 모델이 0.02% 이내 정확도를 독립적으로 증명했다는 주장은 채택하지 않는다. 이 논문의 전체 입력 수요 시계열, 초기 모드, 초기 저장압, 개별 계기 불확실성 및 명확히 분리된 held-out 검증 원본: not found.

### 4.5 D7 공개 원시 수요 파일 후보

Zenodo 기록 Yuan, Lin, Wang, Mao, Zhang (2024), https://zenodo.org/records/13927178 . 산업단지 데이터에 압축공기 관련 preair_G.xlsx, preair_P.xlsx와 별도 전력 파일이 열거되어 있다. 저장소 접근 가능 여부와 파일 목록은 확인했으나 이번 조사에서는 파일 내부의 모든 수치·열 정의를 다운로드하여 분석한 것은 아니다.

다음은 not found로 유지한다: 파일 내 유량의 참조 온도·압력·습도, 단위·시간간격의 확인된 데이터 사전, 계기 교정 불확실성, 별도 전력 파일에서 압축기 패키지 실전력만 식별하는 열/경계 매핑. 따라서 이 기록은 입력 수요의 후보로 등록하되 SEC 독립 검증 데이터로 승인하지 않는다.

### 4.6 계수 및 계측 불확실성을 다루는 원칙

공개된 장비 선언 공차와 전력계/유량계 정확도, 표 디지타이즈 오차, 모델 잔차를 서로 독립인지 확인하지 않은 채 합산하지 않는다. JCGM 100:2008, Evaluation of measurement data — Guide to the expression of uncertainty in measurement, BIPM, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

$S=E/V$, $u_E,u_V$는 각각의 표준불확실성, $u_{EV}$는 공분산이라 하면 1차 전파식:

$$
u_S^2=
\frac{u_E^2}{V^2}+\frac{E^2u_V^2}{V^4}
-\frac{2E}{V^3}u_{EV}
$$

$$
\left(\frac{u_S}{S}\right)^2=
\left(\frac{u_E}{E}\right)^2+
\left(\frac{u_V}{V}\right)^2-
2\frac{u_{EV}}{EV}
$$

독립이라고 정당화될 때에만 공분산을 0으로 둔다. 시간에 공통인 교정 편향을 샘플 수의 제곱근으로 무조건 감소시키지 않는다. 위 식은 JCGM 불확실성 전파의 $E/V$ 적용이다.

예를 들어 D5의 ±3% 전력, ±1.5% 유량을 둘 다 판독값의 절대 상대오차 한계이며 동일 시간적분에도 적용된다고 **추가 가정**하면, 비의 최대/최소 상대오차는

$$
\frac{1.03}{0.985}-1=+4.57\%,\quad
\frac{0.97}{1.015}-1=-4.43\%
$$

이다. 실제 측정 불확실성이 반드시 이 수치라는 주장도 아니고 표준불확실성을 각각 3%/1.5%로 간주한 RSS 계산도 아니다. D5 계기 출처: https://doi.org/10.3390/pr13113590 . 불확실성 정의: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

## 5. (e) 독립 검증 설계

### 5.1 무엇을 검증한다고 할 것인가

검증 단계를 다음처럼 분리한다(프로젝트 권고).

| 등급 | 대상 | 필요한 데이터 | 가능한 판정 |
|---|---|---|---|
| V0 수치 검증 | 질량·에너지 장부, 적분·단위·상태 복구 | 합성 정답, 해석해 | 코드의 계산이 맞는지 |
| V1 정적 성능 | 개별 장비의 전력–유량 맵 | 학습에 쓰지 않은 성능점 | 같은 운전 조건의 보간 성능 |
| V2 동적 장비 | 상태 전이와 저장조 압력 | 독립 시계열 q/P/p 및 초기 상태 | 과도전력, 압력, 에너지 |
| V3 시설 | 복수 압축기, 건조기, 배관, 공정 수요 | 시설 경계 동기 시계열 | 전달 SEC, 총에너지, 미충족 서비스 |
| V4 전이 검증 | 다른 장비·흡입상태·공장 | 독립 데이터 | 범위 확대 여부 |

근거의 출발점은 실측 및 평가 절차 https://www.nrel.gov/docs/fy21osti/77820.pdf , 현장 장비 측정 https://doi.org/10.3390/en14248395 , 불확실성 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e 이다. 위 등급은 국제표준의 등급명이 아니라 이 연구의 판정 계약이다.

### 5.2 V0 해석해 및 보존 시험 — 실제 입력 이력과 단위

다음은 실제 장비를 재현한다고 주장하지 않는 합성 테스트다. 초기 저장 상태가 같고 등온 저장조, 정속 장비의 전력과 유량을 고정한다.

| 항목 | 테스트용 입력 |
|---|---:|
| 전부하 전력 | 60 kW |
| 안정 무부하 전력 | 15 kW |
| 전부하 기준유량 | 0.100 m³(ref)/s |
| 무부하 유량 | 0 |
| 입력 이력 | 0–30 s LOAD, 30–60 s UNLOAD |
| 공정 수요 | 0–60 s 일정 0.050 m³(ref)/s |
| 누설, 퍼지 | 0 |
| 저장 여유 | 위 30초 상태 전환에 필요한 1.5 m³(ref) 이상 |
| 초·말 저장량 | 동일 |
| 기대 결과 | 공급 3.000 m³(ref), 전달 3.000 m³(ref), 에너지 0.625 kWh, SEC 0.208333 kWh/m³(ref) |

해석 계산: $60(30)/3600+15(30)/3600=0.625$ kWh, $0.100(30)=3$ m³, 수요 $0.050(60)=3$ m³. 질량수지 잔차 0. 처음 30초 저장량 +1.5 m³, 다음 30초 −1.5 m³. 틱 60초, 30초, 10초 등으로 나눠 같은 이벤트 이력을 적분할 때 같은 결과를 얻는지 검사한다. 수치 허용오차는 예를 들어 1e−9 kWh 및 1e−9 m³(이 간단한 해석시험의 부동소수점 테스트용 제안)로 미리 고정한다. 단위와 질량식의 외부 근거: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf ; https://www.nrel.gov/docs/fy21osti/77820.pdf .

추가 V0 시험: 수요 0인데 무부하 전력이 양수인 상태에서 에너지는 누적되고 SEC는 undefined; 높은 초기 저장량을 써서 OFF 중 전달이 있는 경우; 틱 중 두 차례 상태변경; 공급능력 초과 수요의 unmet; 압력 부족 상태; 저장·복구 후 동일 입력에 동일 상태와 장부. 이들은 구현 시험이며 실물 정밀도 증거가 아니다.

### 5.3 V1 공개 성능점의 held-out 구성 예

D1의 SFC 90 정적 맵에서 228, 490 acfm의 두 점만 보간에 사용하고 337 acfm 점을 검증 행으로 제외하는 사례다. 데이터 URL: https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 .

| 역할 | 유량 acfm | 입력/관측 전력 kW | 조건 |
|---|---:|---:|---|
| 보정 | 228 | 44.7 | 125 psig, SFC 90 |
| 보정 | 490 | 87.4 | 동일 |
| 평가 입력 | 337 | 평가 때까지 은닉해야 함 | 동일 |

보간 예측:

$$
\hat P=44.7+\frac{337-228}{490-228}(87.4-44.7)
=62.4645\ \mathrm{kW}
$$

공개 표의 평가 전력은 61.4 kW이다. 차이는 +1.0645 kW(+1.734%); 고정 상태의 1시간 등가 에너지 차이는 +1.0645 kWh다. 1시간 등가는 실제 1시간의 계측값이 아닌 계산이다. 동일 유량에서 SEC 상대오차도 1.734%다. 수치 출처: 위 제조사 PDF, SFC 90 item 8; 나머지는 직접 계산.

중요한 제한: 이 보고서는 이미 공개 표를 읽었으므로 이 계산을 진정한 사전 은닉 시험이라고 부를 수 없다. 보간 검증 방법을 설명하는 **회고적 holdout 예시**일 뿐이다. CAGI 선언 허용공차를 모델 허용오차로 삼는 것도 금지한다. 실제 held-out 시험에서는 별도의 검증자가 행을 숨기고, 입력 행·맵 학습 자료·해시·허용오차를 사전에 확정한 뒤 평가한다.

### 5.4 V2/V3 독립 측정 검증 사례 A — Arda (2025) 공장

가장 적합한 동적 검증 후보는 D5의 전·후 24시간 측정이다. 소스: https://doi.org/10.3390/pr13113590 .

**입력 이력:** baseline의 계측 데이터 및 별도 장비 성능시험으로 장비 계수를 고정하고, 개선 후 24시간의 2분 간격 F1+F2 실제 유량, 공정 수요 상태, 해당 일의 제어 설정(약 6.3–6.7 bar 밴드), 초기 저장압·온도·장비 상태를 평가 입력으로 사용한다. 두 저장조 사양, 두 압축기와 건조기의 연결을 Fig. 2의 경계와 일치시킨다. 수요 이력은 Fig. 11, 실제 압력 이력은 Fig. 10, 실제 전력은 Fig. 9에서 확인할 수 있다. 원시 수치·시작 상태는 논문 저자로부터 얻어야 하며 공개 파일 not found.

**두 검증 수준:**

- 조건부 전력 재생: 측정된 토출/헤더 압력 이력을 입력으로 준다. 출력은 압축기 전력/에너지/SEC이며, 동일 압력을 모델이 예측했다고 판정하지 않는다.
- 결합 재생: 제어 상·하한, 초기 저장량과 수요만 입력하고 압력·모드·전력을 모두 예측한다. 압력 관측을 입력으로 주지 않는다. 링 유량이 이미 전달량이면 누설·퍼지 항이 별도로 어느 위치에서 들어오는지 명시해야 한다.

**관측량과 오차:** 각 2분 평균 실전력 kW의 MAE/RMSE, 24시간 총에너지 kWh의 오차, 해당 경계 전달 SEC kWh/m³의 오차, 헤더 압력 bar의 RMSE/최소값 오차, 최소 서비스 압력 미달 시간 min. 전력의 공개 집계 비교 대상은 개선일의 약 38.5 kW와 924 kWh다. 이 수치를 이미 보았으므로 진정한 은닉 시험은 독립 검증자가 보관하는 미열람 시간 구간 또는 새 계측일로 시행해야 한다. 입력이 없는데 924 kWh를 목표로 조정하는 것은 검증이 아닌 적합화다.

**판정 상태:** 이 연구에서는 원시 이력·초기 제어 상태 미확보로 V2/V3 실제 실행 not found. 공개 표를 근거로 검증 계획을 구체화했으나 성공 판정을 내리지 않는다.

### 5.5 공개 표만으로 가능한 시설 수준의 제한적 사례 B — Del Monte

D6 Table 1은 시간별 집계 입력과 전력 결과가 수치로 공개되어 있다. 자료 URL: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2007/21_2_041.pdf .

다음 6개 연속 시간 레코드를 평가 입력으로 미리 고정한다(원문의 시각 구간 정의를 최종 확인). 유량은 원자료 SCFM, 가동 용량은 원표의 cfm, 압력은 psig. 압력과 가동 용량은 조건부 전력 평가에 주는 입력이다.

| 시간 | 수요 scfm | 가동 용량 cfm | 압력 psig |
|---|---:|---:|---:|
| 18:00 | 3002 | 4318 | 100.4 |
| 19:00 | 3047 | 4318 | 100.1 |
| 20:00 | 3139 | 3876 | 98.4 |
| 21:00 | 3188 | 4318 | 100.0 |
| 22:00 | 2968 | 4318 | 93.3 |
| 23:00 | 2972 | 3746 | 90.7 |

독립 장비 맵과 다른 시간대 자료로 보정하고 이 6행은 계수 식별에 넣지 않는다. 평가 시에는 각 시간 평균 kW와 누적 kWh, 원자료 기준 체적의 SEC를 예측한다. 시간별 평균값만으로 6초 단위 압력·상태기계가 올바르다고 판단하지 않는다. 조건부 단순 시설 회귀/맵은 별도의 surrogate로 표시한다. 알려진 실제 비교값은 §4.3 표에 있고 독립 평가자가 사전 은닉을 담당해야 한다.

공개 자료만으로도 계산 입력은 구성할 수 있으나, 해당 공장의 각 압축기 개별 성능 맵, 정확한 원자료 유량 기준과 개별 전력 실측의 불확실성, 저장 초기 상태는 not found. 따라서 위 이력으로 본 보고서가 지금 독립 물리 모델의 시설 정확도를 검증했다고 주장하지 않는다.

### 5.6 오차 정의 및 허용오차를 먼저 정하는 절차

관측값 $y_i$, 예측값 $\hat y_i$, 평가 행 수 $n$에 대해

$$
e_i=\hat y_i-y_i,\quad
MAE=\frac{1}{n}\sum_i |e_i|,
\quad RMSE=\sqrt{\frac{1}{n}\sum_i e_i^2}
$$

$$
Bias_E=\hat E-E,\qquad
RE_E=100\frac{\hat E-E}{E},\quad E>0
$$

$$
RE_{SEC}=100\frac{\widehat{SEC}-SEC}{SEC},\quad SEC>0
$$

MAE/RMSE는 관측량의 단위(kW 또는 bar 등), $Bias_E$는 kWh, $RE$는 %. 유량이 0 근처인 개별 틱에서는 SEC나 MAPE를 주 지표로 쓰지 않고 kW, kWh, 실제 유량 및 압력 오차를 사용한다. 각 창에 동일한 분모·경계·시각을 사용하고 누락치 처리와 시간평균 가중을 미리 선언한다. 이 식은 일반 오차정의이며, 에너지/유량 관측의 근거 https://www.nrel.gov/docs/fy21osti/77820.pdf ; 불확실성 적용 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

검증자가 평가값을 보기 전에 다음을 결정한다.

1. 사용 목적: 설비 에너지 계획, 공압 부족 진단, 정책 A/B 비교 등. 해당 의사결정에서 오류가 어느 정도까지 허용되는지 정한다. 예를 들어 두 정책의 예상 에너지 차이가 작다면 평균 절대오차 10%만으로 충분하다고 할 수 없다.
2. 계측 시스템의 불확실성을 별도 산출한다. 장비표 공차, 전력·유량의 계측 표준불확실성, 시간동기 오차, 그림에서 읽은 경우 좌표 오차 및 모델의 보정 불확실성을 구분한다.
3. 응용 허용한계 $T_{app}$를 공장 요구에서 정하고, 불확실성 때문에 판정이 불가능하면 계측을 보강한다. 허용한계를 넓혀 사후 통과시키지 않는다.
4. 검증 코드·맵·계수 버전, 입력 이력, 평가 창, 시간분할, 기준상태, 제외 조건, 오차식과 허용오차를 파일로 확정하고 해시를 남긴다.
5. 검증자가 실제 전력·에너지·압력 결과를 개방한다. 계산 후 재적합한 경우 새로운 평가 데이터가 필요하다.

예시 판정 계약(아래 수치는 연구자가 선택한 가상의 실무 한계이며 출판 문헌의 보편 합격 규격이 아니다):

| 지표 | 사전 지정 예시 | 단위·조건 |
|---|---|---|
| 24 h 총에너지 상대 절대오차 | 10% 이하 | 측정 E>0, 동일 경계 |
| 24 h 전달 SEC 상대 절대오차 | 10% 이하 | 유효한 분모와 일치한 시작/끝 저장상태 |
| 헤더 압력 RMSE | 0.2 bar 이하 | 결합 재생만, 공정 요구가 이를 허용할 경우 |
| 무부하/피크 시간 전력 | 절대오차 한계를 장비별 계측·정격에 따라 고정 | kW |
| 최소 공정 서비스 조건 | 허용 미충족량/시간을 사전 지정 | m³(ref), min |
| 계산 수렴 | 시간 분할을 바꾸어도 허용오차 예산 안 | kWh, bar, m³(ref) |

실제 공장의 허용 에너지·압력 오차 계약: not found. 따라서 위 수치는 채택 전 검토 필요.

불확실성을 고려한 보수적인 3판정 예(프로젝트 제안): 오차 절대값 $|e|$, 비교 차이의 확장불확실성 $U_{diff}$, 응용 허용한계 $T_{app}$가 같은 단위일 때

$$
|e|+U_{diff}\le T_{app}\ \Rightarrow\ pass
$$

$$
|e|-U_{diff}>T_{app}\ \Rightarrow\ fail
$$

그 사이면 inconclusive. 이는 JCGM 불확실성 원칙을 적용한 이 연구의 보수적 판정 예이며 JCGM 100이 직접 명령하는 유일한 합격 규칙이라는 뜻이 아니다. 출처: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

## 6. 구현 권고 — 공통 물리 엔진과 공정 어댑터

공통 모듈이 압축기별 공급 물리와 저장 상태를 소유하고, 각 공정 어댑터는 요청량·필요압력·품질·실제 전달량을 연결한다. 아래 필드는 C101 모델을 위한 설계안으로 기존 코드가 이미 이 구조를 구현했다는 주장이 아니다.

### 6.1 입력 및 상태 계약

| 레코드 | 필수 항목 |
|---|---|
| CompressorSpec | id, controlType, referenceState, mapPoints[{q_ref,p_abs,p_in_abs,T_in,RH,P_el}], unloadedPower, standbyPower, capacity, mapValidity, sourceURL, evidenceClass |
| CompressorController | pressureLow/High, minimumRunTime, minimumOffTime, unloadToStopTime, blowdownModel, coefficients, calibrationSource |
| ReservoirState | effectiveVolume, dryAirMass, temperature, pressure, currentMode, elapsedModeTime, lastStart/Stop |
| FacilityBoundary | supply/demand meter locations, includedElectricalLoads, dryer/purge boundary, branchLinks, serviceQuality |
| ProcessDemand | timestamp, processId, q_requested_ref, minimumPressure, requiredQuality, q_delivered_ref |
| MeasurementMetadata | unit, denominator, referenceState, instrumentId, accuracyType, range, calibrationDate, samplingInterval, uncertainty, timestampConvention |
| OutputLedger | intervalStart/End, kWh_pkg, kWh_aux, m³_generated, m³_delivered, m³_good, m³_leak, m³_purge, storageDelta, unmet, flags |
| Evidence | URL, authors/year/venue, table/figure/equation locator, values, source type, operating bounds, missing items, validation status |

설계 근거: ISO 11011 https://www.iso.org/standard/46580.html?browse=tc ; DOE 공개 시험법 https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; ISO 8573-1 https://www.iso.org/standard/46418.html ; 제조사 데이터시트 https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 ; 불확실성 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

### 6.2 실행 순서

1. 공정 어댑터의 상태와 레시피로부터 기준유량 수요 이력을 받는다. 직접 계측 데이터가 있으면 이를 입력한다.
2. 공급 상태와 압력밴드에 따라 활성 압축기·제어 모드를 결정한다.
3. M1/M2로 각 압축기 구간 전력·유량을 결정하고 배관·공정 압력과 전달량을 계산한다.
4. 저장 질량을 적분하고 틱 내부에 발생한 천이를 처리한다. 장부의 질량·에너지 보존을 검증한다.
5. 공정 수요 충족과 품질을 평가하고 시설 에너지 장부를 업데이트한다.
6. 상태 저장에는 저장량·온도·모드·타이머 및 다음 제어 이벤트를 포함한다. 복구 후 재생과 동일 이력의 장부를 비교한다.
7. 미확인 계수나 범위 밖 조건을 별도 플래그로 기록한다. 검증 자료를 새로 얻으면 출처 및 허용범위를 포함하여 승격한다.

이 순서의 물리 근거: https://doi.org/10.3390/su131810340 ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf ; https://www.nrel.gov/docs/fy21osti/77820.pdf . 상태 저장과 출처 승격은 프로젝트 설계 제안이다.

초기 구현의 우선순위는 (i) 패키지 전력/유량 맵 및 동일 기준 단위의 장부, (ii) 저장 질량과 L/U 상태기계, (iii) 건조기/퍼지 및 전달 경계, (iv) VSD 최소용량과 다중 장비 시퀀싱, (v) 계측 기반 압력·흡입상태 전이 모델의 순으로 한다. 이 순서도 설계 제안이며 외부 연구가 지정한 유일한 순서는 아니다.

## 7. 확립 결과와 미확정 쟁점의 최종 분리

| 주장 | 판정 | 근거 |
|---|---|---|
| 전기에너지는 실전력의 시간적분이며 서비스 SEC는 전달량으로 나누어야 한다 | 확립(정의 및 보존) | https://www.iso.org/standard/66998.html ; https://www.iso.org/standard/46580.html?browse=tc |
| 시험 유량에는 기준상태·계측 경계를 명시해야 한다 | 확립(시험·환산) | https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; https://www.nrel.gov/docs/fy21osti/77820.pdf |
| 정속 장비 무부하에서도 전력이 발생할 수 있다 | 확립(실측 및 선언치) | https://doi.org/10.3390/en14248395 ; https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 |
| 안정 무부하 전력비 15–35%를 초기 범위로 쓸 수 있다 | 통상 가이드, 특정 장비에는 검증 필요 | https://prod-natural-resources.azure.cloud.nrcan-rncan.gc.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air |
| 부하율 50%일 때 모든 압축기의 전력도 50%이다 | 기각(일반 주장) | https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 |
| 저장조가 크면 항상 특정 비율의 전력 절감이 생긴다 | 미확정(조건·제어 의존) | https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf |
| 공장마다 상수 SEC 하나면 모든 공정·운전모드의 에너지를 예측할 수 있다 | 기각(일반 주장); 일정한 창의 집계에는 사용 가능 | https://doi.org/10.3390/pr13113590 ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2007/21_2_041.pdf |
| 동일 장비의 VSD 맵을 다른 토출압·흡입조건으로 무조건 외삽할 수 있다 | not found(독립 검증 근거) | 공개 맵 범위 https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 ; 현장 전력 연구 https://doi.org/10.3390/en14248395 |
| 논문 모델 적합도가 독립 held-out 검증 성공을 증명한다 | 미확정; Vyas Table 2 상대오차 표기 문제도 존재 | https://doi.org/10.3390/su131810340 |

## 8. 조사 한계 및 남은 검증 과제

- ISO 1217의 모든 유료 본문 절·부속서 확인: not found(무료 원문 미확보). 공개 표준 개요 및 DOE 시험법을 이용했다.
- 실제 장비별 블로다운 시정수, 기동에너지, 다압력/흡입습도에 걸친 독립 측정 계수: not found.
- 제조사 표의 해당 개별 시험 원시 로그, 독립 계측 정확도 및 실제 흡입 상태: not found.
- D4, D5의 동기 원시 수요·전력·압력 파일과 초기 제어 상태: not found. D6에는 시간별 공개 수치 표가 있으나 고주파 원시 데이터와 개별 장비 맵은 not found. D7 공개 파일 후보의 열별 실제 단위·계측기·전력 매핑은 미확인.
- 실제 공장의 사전 합격 허용오차: not found. 예시 계약은 본 연구의 설계 결정이다.
- 일부 PDF의 페이지 이미지 확인은 도구 접근 오류로 완료하지 못했다. 공개 텍스트 추출 및 표를 확인했으나 그림의 원시 점 좌표를 수치화하지 않았다.
- 정적 공개 점의 보간오차를 계산했지만 자료가 이미 공개되어 있어 참된 blind/held-out 검증 완료는 아니다. 실제 독립 측정으로 M1/M2를 구현해 실행한 결과: not found.
- 제조사 표 및 평가 가이드의 조건부 적용범위를 유지했다. 사용자가 별도로 지정하지 않은 기준체적(건조 20 °C/100 kPa), 등온 초기 저장 모델, 선형 보간, 사전 판정 예시는 연구자의 명시적 선택이다.

관련 소스: https://www.iso.org/standard/44769.html ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 ; https://doi.org/10.3390/su131810340 ; https://doi.org/10.3390/pr13113590 ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2007/21_2_041.pdf ; https://zenodo.org/records/13927178 .

## 9. 권고–근거 URL 매핑 (최종표)

| 권고 ID | 권고 및 채택 조건 | 근거 URL(전문 또는 공개 원문 위치) |
|---|---|---|
| C101-R01 | 압축기 패키지·공급 헤더·공정 전달을 분리하여 SEC의 분자·분모를 선언 | https://www.iso.org/standard/46580.html?browse=tc ; https://www.iso.org/standard/44769.html ; https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf |
| C101-R02 | FAD·SCFM·ACFM을 기준상태/질량으로 환산, 게이지압을 절대압과 구분 | https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 |
| C101-R03 | 실전력, 유량, 압력, 흡입조건 및 상태의 동기 계측; 모터 정격만으로 전력을 대신하지 않음 | https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; https://doi.org/10.3390/en14248395 ; https://doi.org/10.3390/pr13113590 |
| C101-R04 | 전기에너지 및 공기량을 먼저 합산, 단위당 에너지는 합계의 비. 유량 0에서 무부하 전력은 보존 | https://www.iso.org/standard/66998.html ; https://www.nrel.gov/docs/fy21osti/77820.pdf |
| C101-R05 | 전부하·무부하 전력 두 점 모델은 느린 L/U, 충분한 저장, 동일 조건의 초기 축약형으로만 사용 | https://prod-natural-resources.azure.cloud.nrcan-rncan.gc.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air ; https://www.nrel.gov/docs/fy21osti/77820.pdf |
| C101-R06 | 실제 제어·저장조 압력·질량수지와 틱 내부 전이를 포함하는 M1을 기본 동적 모델로 채택 | https://doi.org/10.3390/su131810340 ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf |
| C101-R07 | 블로다운·기동·정지 타이머를 별도로 기록. 40초/3초는 DOE 예시이며 계측으로 교체; 시정수 not found | https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf |
| C101-R08 | VSD는 개별 제품 맵으로 범위 내 보간하고 최소/최대 유량 밖에서는 별도 제어 및 부족 모델 | https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 ; https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://doi.org/10.3390/en14248395 |
| C101-R09 | 열역학 압축일은 정격 점검과 국소 보정 후보. 여러 압력·흡입조건 독립 맵 없이는 전이 승인 금지 | https://www.iso.org/standard/66998.html ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; https://doi.org/10.3390/en14248395 |
| C101-R10 | 가이드 일반 곡선과 제조사 선언치, 현장 실측·독립 인수시험을 증거 유형으로 구분 | https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://www.cagi.org/performance-verification/ ; https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 |
| C101-R11 | 공정별 전달압력·품질·미충족량과 공통 에너지 배부/한계전력을 분리 | https://www.iso.org/standard/46418.html ; https://www.iso.org/standard/46580.html?browse=tc ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel3_Paper14.pdf |
| C101-R12 | 실제 수요 이력은 D5 현장 전후 그림·D6 공개 시간표로 검증 설계, 공개 원시파일 미확보는 not found 유지 | https://doi.org/10.3390/pr13113590 ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2007/21_2_041.pdf ; https://zenodo.org/records/13927178 |
| C101-R13 | 독립 평가자가 고정 맵/입력·허용오차·불확실성·시드/초기 상태를 사전 등록하고 미사용 실측 결과로 평가 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://doi.org/10.3390/su131810340 |
| C101-R14 | 원문 오차율을 직접 재계산하고 V0, 정적 보간 V1, 동적 V2, 시설 V3의 검증을 구분 | https://doi.org/10.3390/su131810340 ; https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 ; https://doi.org/10.3390/pr13113590 |
| C101-R15 | 계기 정확도와 제품 허용공차를 별개로 보관하고 SEC 불확실성에는 공분산을 포함 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.3390/pr13113590 ; https://us.kaeser.com/download.ashx?id=tcm%3A46-37894 |

