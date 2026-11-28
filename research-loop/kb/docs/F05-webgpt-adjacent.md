---
id: F05-webgpt-adjacent
question_id: F05
domain: factory-sim
source: webgpt-adjacent
title: 전력으로 운전 상태 가르기 · 상태별 사전학습(데이터가 얇을 때)
origin: 무백의 AMS 방향 — 상태 먼저(완전 꺼짐 · 대기 · 풀가동 · 초기 생산), 상태별 패턴 · 룰 · 순위, 공통 + 상태별 사전학습
---
# F05 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F05 — 전력 기반 운전 상태를 먼저 식별하는 AMS: 이웃 분야의 해법과 2021–2026년 진전

- 조사 기준일: 2026-11-29.
- 범위: 산업 에너지 계측/NILM, 건물 자동제어, 풍력 설비군 모니터링, 통계적 순차 검정, 계량경제 패널 예측, 다중 과제 학습 및 화학공정의 소량 데이터 적응, 운영 중 모델 관리.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F05/webgpt.md — 읽고 비교했다. 기존의 39개 출처와 동일한 자료는 표준의 범위 확인과 기준선 설명에 필요한 경우에만 다시 인용했다. 이번 조사는 그 결론을 반복하기보다 새로운 근거가 설계 선택을 어떻게 바꾸는지에 집중한다.
- 방법: 직접 웹 검색, 공개된 논문 본문·저자/기관 저장소·공식 표준 초록·데이터 저장소 확인. 일부 출판사 본문은 403 또는 캐시 제한으로 열리지 않아 검색으로 접근 가능한 출판사 초록 및 공개 저장소 내용에 한정했다. 논문별 수치의 정의를 확인하지 못한 경우 not found로 표시한다. 모든 수식 중 별도로 표시한 것은 AMS용 제안/수학적 도출이며 논문의 그대로의 구현을 의미하지 않는다. 체계적 문헌고찰이나 새 시뮬레이션 실험을 수행한 것은 아니다.

## 0. 요약 — 다른 산업에서 가져올 것

**결론: 상태를 먼저 고려하는 설계는 타당하다. 다만 상태를 정답처럼 확정한 뒤 모든 모델을 독립적으로 학습시키는 설계는 피해야 한다. 상태의 추정, 이상 판정, 모델 공유 수준, 실제 조치 선택을 독립적으로 검증하는 것이 더 강한 설계다.**

| 이웃 분야 | 추가로 확보한 근거 | AMS에 가져올 변경 |
|---|---|---|
| HVAC 자동 고장진단 | ASHRAE 2024 개정문이 모드 변경 후 안정화 지연과 경보 지속 시간을 별개로 두고 현장 로그로 조정하도록 설명 | 두 타이머 분리, 긴급 이상 경로 유지. https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_p_20240229.pdf |
| 풍력발전 | Chesterman et al. 2023은 실제 5개 풍력단지에서 정상 거동 모델 비교. Bel-Hadj et al. 2026은 다른 센서에서 운전 상태를 추론하고 설비군 간 표현을 공유 | 동일 기종·상태·부하의 비교군 활용, 전력 단독의 모호성 검증. https://doi.org/10.5194/wes-8-893-2023 ; https://doi.org/10.5194/wes-11-1363-2026 |
| 산업 NILM | Bermeo-Ayerbe et al. 2023의 전환 파형 군집화, Zhao et al. 2024의 산업 FHMM, Carter & May 2026의 관측가능성 실험 | 정상 전환 파형 사전, 직접 계측 우선, 공장 총전력의 비식별성 표기. https://doi.org/10.1016/j.engappai.2023.106625 ; https://doi.org/10.19781/j.issn.1673-9140.2024.05.012 ; https://doi.org/10.3390/machines14101161 |
| 유통·경제 예측 | Montero-Manso & Hyndman 2021, Pesaran et al. 2026의 전역/국소 및 패널 풀링 비교 | 상태를 나눈다는 것과 파라미터를 분리한다는 것을 별개로 판정. https://doi.org/10.1016/j.ijforecast.2021.03.004 ; https://doi.org/10.3982/QE2589 |
| ML·화학공정 | CAGrad 2021, MOMENT 2024, CPAM-Transformer 2026 | 공통 표현을 학습하고 작은 상태별 어댑터만 적응시키되 역전이 감시. https://proceedings.neurips.cc/paper_files/paper/2021/hash/9d27fdf2477ffbff837d73ef7ae23db9-Abstract.html ; https://proceedings.mlr.press/v235/goswami24a.html ; https://doi.org/10.1016/j.compchemeng.2026.109823 |
| 의료 운영 ML | Subasri et al. 2025의 유해 분포 이동 탐지 및 적응 | 센서 추가·운전 구성 변화·실제 성능 저하를 서로 다른 사건으로 처리. https://doi.org/10.1001/jamanetworkopen.2025.13685 |

내부 전제는 질문과 프로젝트의 2026-11-28 공장 브리프다(외부 검증된 수치 아님). 현재 62개 고정 시점과 81개 채점 가능 사건에서 탐지 59/65, 장비 적중 14/71(복수 허용 42/71), 원인 8/71, 레버 7/71, 해결 0/81이다. 장비 최상위 적중은 16/92이며 실제 고장 장비를 직접 정비한 시험은 5/5 물리적 해소였다. 한 번의 what-if 약 79초와 120초 예산 때문에 실질적으로 한 후보만 실행한다. 이 분모들은 서로 다르므로 퍼널의 조건부 전환확률을 임의로 곱하지 않는다. 상태 모델의 첫 목표는 **실제 레버가 존재하는 사건의 장비/원인 순위를 개선하는 것**이다. 상태 분류 정확도만으로 성공을 선언하지 않는다. 소모품의 레버 소진, 스스로 종료되는 사건, 경제적 판정은 별도 문제다.

## 1. 산업 전력 계측: 분류기 선택보다 먼저 관측가능성 (질문 a)

### 1.1 새로 확인한 산업·공항·풍력 사례

| 출처(저자·연도·발표처) | 데이터 및 방법 | 공개된 성과와 정확도 해석 | 전이 한계 |
|---|---|---|---|
| Miguel Ángel Bermeo-Ayerbe, Carlos Ocampo-Martínez, Javier Díaz-Rozo (2023), Engineering Applications of Artificial Intelligence 124, 106625. https://doi.org/10.1016/j.engappai.2023.106625 ; 공개 기관 저장소 https://hdl.handle.net/2117/405014 | 합산 전력에서 전환을 검출하고 기울기 파형을 함수형 데이터로 군집화. 시험대와 산업 현장 포함, Bilbao 공항 수하물 컨베이어의 열화 추세 분석 | 시험대 5개 부하의 검출에 대해 초록은 precision >99%라고 보고(하이라이트는 accuracy 99%로 표현). 정확한 TP/FP 집계와 상태별 recall: not found(열람 가능한 초록 범위) | 부하의 시작/종료 검출이지 반도체 공정 4상태의 tick 정확도가 아님. |
| Xueming Zhao, Guozhao Yang, Zhaowen Yang, Shuang Hao, Long Jiao (2024), Journal of Electric Power Science and Technology 39(5), 112–117. https://jepst.researchcommons.org/journal/vol39/iss5/12/ | 공장 현장 에너지 계측 자료에 factorial HMM(FHMM), 독립 잠재 상태 연쇄별 전력 분해 | 분해 가능성을 확인했다는 초록. 상태 분류 수치: not found | 공정 장비의 상태가 서로 영향을 주는 경우 독립 연쇄 가정이 부정확할 수 있음. |
| Matthew Carter, Gokan May (2026-10-07), Machines 14(10), 1161. https://doi.org/10.3390/machines14101161 ; https://www.mdpi.com/2075-1702/14/10/1161 | Haas Mini Mill의 무부하 동작 44회, 채널당 70 kHz 전류 계측, 스핀들 및 축 운동/대기. 신호 변동·반복가능성에 기초한 전환 검출 | 관측가능성 및 고정 순서의 오프라인 개념증명. 범용 분류 정확도: not found | 고주파 원시 파형과 무부하 고정 순서에 의존하는 특징은 AMS의 저주파 관측에 바로 이식할 수 없음. |
| Daniele Atzeni, Reshawn Ramjattan, Roberto Figliè, Giacomo Baldi, Daniele Mazzei (2023), Sensors 23(13), 6078. https://doi.org/10.3390/s23136078 ; 데이터 https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset | 두 중소 제조기업에서 7개월 및 1년의 후설치 계측 자료. 전력, 생산 수량, 기계 상태 등. 상태 예측 등 활용 예시 | 공개 자료로 외부 검증 구성 가능. 본 질문과 동일한 전력 단독 4상태 판별 정확도: not found | 제공된 상태 코드는 idle/manual/automatic/alarm 등이며 off/ramp-up과 동일하지 않음. |
| Yacine Bel-Hadj, Francisco de Nolasco Santos, Wout Weijtjens, Christof Devriendt (2026), Wind Energy Science 11, 1363–1382. https://doi.org/10.5194/wes-11-1363-2026 | 해상 풍력터빈 44기 중 11기의 31.25 Hz 가속도에서 학습, 1분 스펙트럼 표현과 자기지도 군집/도메인 적대 학습, SCADA는 검증에 사용 | 피치·회전속도·출력·풍속과 학습 표현의 정규화 상호정보량 0.8 초과. 피로하중 회귀 R²=0.96. 상태 정확도: not found | 진동 신호이고 NMI와 회귀 R²는 상태 분류 정확도와 다르다. 동일 기종/풍력단지에서 얻은 증거다. |
| Wei Yan, Chenxun Lu, Ying Liu, Xumei Zhang, Hua Zhang (2022), Sensors 22, 6628. https://doi.org/10.3390/s22176628 | 기존 조사와 비교하기 위한 기준점: 밀링 전류 파형으로 운전 상태 분류 | 기존 F05가 확인한 ACNN 정확도 97.89%; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F05/webgpt.md | 동일 종류 밀링 장비의 실험 성과이지 새로운 장비나 Fab 전반의 성능 보증은 아니다. |

수치의 분모를 통일하지 않고 단순 평균을 내면 안 된다. 특히 Bermeo-Ayerbe의 99%는 시험대의 부하 사건 검출, Yan의 97.89%는 특정 실험의 분류, Bel-Hadj의 NMI와 R²는 다른 목적의 지표다. AMS 반도체 12단계에 공통으로 적용되는 보장 정확도는 **not found**. 전력에서 공정 상태를 추론할 수 있다는 실증은 있으나 정확한 수치가 해당 설비군과 계측 조건 밖으로 일반화된다는 증거는 없다. (위 각 연구의 실험 설계 및 결과.)

### 1.2 관측 문제를 분리하라

[제안] 우선 관측 경계를 두 수준으로 구분한다.

- 기계 직접계측: 장비 m의 유효전력 P_{m,t}(W 또는 kW), 가능하면 무효전력 Q_{m,t}(var), RMS 전류(A), 레시피/명령 u_{m,t}, 압력·유량 등 문맥 c_{m,t}.
- 공장 총계측: 수전점 P_{F,t}, 장비별 계측과 계측 밖 공조/펌프 등 공용 부하.

$$
P_{F,t}=\sum_{m=1}^M P_{m,t}+P_{utility,t}+e_t.
$$

모든 항은 같은 전기적 경계와 단위의 유효전력이다. e_t는 계측 오차 및 누락 부하. 순전력 수전점이면 발전·저장 방전 등 부호 있는 항을 추가한다. 이 합에서 장비 상태를 역으로 추정하는 일은 NILM이다. 예를 들어 동일한 두 장비가 켜진 경우 각각 5 kW, 꺼진 경우 0 kW인 가상의 모형에서는 (on,off), (off,on) 모두 합 5 kW다. 이 예시는 계산상 반례이며 실제 설비 수치가 아니다. 총전력 하나만으로 어느 장비가 가동 중인지 유일하게 알아낼 수 없다.

FHMM 계열의 기본적인 추상화는 다음과 같다(2024 Zhao et al. https://doi.org/10.19781/j.issn.1673-9140.2024.05.012 에서 산업 적용 확인).

$$
p(z_{1:M,1:T},x_{1:T})=
\prod_m p(z_{m,1})
\prod_{t=2}^T\prod_m A^{(m)}_{z_{m,t-1},z_{m,t}}
\prod_{t=1}^T p(x_t\mid z_{1:M,t}).
$$

여기서 z_{m,t}는 장비 m의 잠재 상태, A^{(m)}는 상태 전이확률, x_t는 합산 전력 등의 관측이다. 각 장비 상태 연쇄가 독립이라는 가정이다. 공정 순서, 공급 공조/진공 펌프, 동시 시동 등의 제약이 있으면 이 독립성을 완화하거나 외생 문맥으로 넣어야 한다. 상태 수 K가 같을 때 순진한 결합 상태 공간은 K^M이므로 전 장비를 하나의 결합 HMM으로 완전 열거하지 않는다. 장비 계측이 있을 때는 각 장비의 간단한 추정기를 사용하고 총전력은 합계 일관성을 검증하는 보조 신호로 삼는 것이 AMS의 우선순위다.

클러스터링은 전력/기울기의 군집 번호를 발견할 뿐 공정 의미를 제공하지 않는다. 최초 시뮬레이션 학습 시에만 엔진의 참 상태를 이용해 군집 번호와 의미를 매핑하고, 실시간에는 관측만 이용한다. HMM은 상태 연쇄를 고려하고 HSMM은 체류시간까지 별도로 학습한다. 이 기본 방법은 기존 F05에 있으므로 반복 설명을 줄인다. 이번 추가점은 공항 사례처럼 **전환 파형 자체를 분류 대상**으로 두는 것이다. 파형군이 관측되지 않는 샘플링 주기에서는 이 기법의 장점을 주장하지 않는다. https://doi.org/10.1016/j.engappai.2023.106625 ; https://doi.org/10.3390/machines14101161

### 1.3 SEMI와 풍력·HVAC 표준의 역할 비교

| 표준/관행 | 확인한 범위 | AMS 판정 |
|---|---|---|
| SEMI E167-1213(공식 스토어 current 표시) | 호스트와 생산설비 사이 에너지 절감 모드의 진입/해제, 메시지 및 상태 모델. https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm | 명령/상태 증거의 인터페이스. 전력만으로 분류하는 알고리즘 표준 아님. |
| SEMI E175-1116(공식 스토어 current 표시) | 설비와 하위 시스템의 절전 모드/슬립 레벨 통신. https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc | 펌프·부대장치와 상위 장비 상태 분리. |
| SEMI S23-1021E2(공식 스토어 current 표시) | 에너지·유틸리티·재료의 효율, 공정/대기/rest/sleep 모드. https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment | 전력상태와 절전상태의 매핑. full-power와 processing을 동의어로 확정하지 않음. |
| IEC 61400-25-6 풍력의 운영 상태 bin | Bel-Hadj et al. 2026, §1에서 유사 운전 조건별 비교를 위한 bin과 전력 단독 bin의 한계를 설명. https://doi.org/10.5194/wes-11-1363-2026 | 비교 가능한 정상 조건끼리 비교한다는 원칙. IEC 조문 원문 직접 열람: not found. |
| ASHRAE Guideline 36-2021의 2024 addendum p | 모드 기반 자동 고장진단, 안정화 지연 및 경보 지연을 운영자가 현장 계측으로 튜닝. https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_p_20240229.pdf | 전환 상태와 안정 상태의 서로 다른 진단 조건. |

유료 SEMI 본문은 확인하지 못했으므로 공식 공개 초록의 범위를 넘는 필수 상태명, 전력 임곗값, 의무 전환 시간은 not found. 표준과 AMS 분류 상태를 일대일로 동일시하는 대신 versioned mapping으로 둔다.

[제안] 다음 세 축을 분리한 상태 객체를 둔다. 전력 모드(off/idle/active/ramp-up/ramp-down/unknown), 생산 모드(가공/대기/준비/정비 등 관측 가능한 의미), 건강 상태(정상/이상/미확정)이다. 예를 들어 히터를 최대 출력으로 올리는 준비 단계와 전력을 낮게 유지하는 정상 공정은 모두 가능하다는 설계상의 반례가 있다. 전력 모드만으로 생산 모드 또는 건강 상태를 결정하지 않는다. 물리적 의미를 별도 확인할 때까지 unknown을 허용한다. 풍력의 정지·공회전은 출력이 비슷해도 동역학이 다를 수 있다는 실증적 동기는 Bel-Hadj et al. 2026, §1에 있다(https://doi.org/10.5194/wes-11-1363-2026).

### 1.4 외부 벤치마크를 확보할 수 있는가

| 자료 | 출처, 검증에 사용할 부분 | 한계 |
|---|---|---|
| SPARK (2026) | Jonas Sievers, Simon Bischof, Frank Simon, Thomas Blank, KIT 연구 데이터. 공작기계·펌프 등 22대 및 PV, 5초 주기, 1~7년 관측, 전력·전류·고조파 등의 채널과 결측 통계. https://doi.org/10.35097/bjdg3m3rg5jv3skk ; https://radar.kit.edu/radar/en/dataset/bjdg3m3rg5jv3skk | SEMI 상태 라벨이 있는지: not found. 라벨이 없으면 정상 체류·센서 분포·샘플링/드리프트 검증만 가능. |
| SME-Manufacturing-Dataset (2023) | Atzeni et al., Sensors, https://doi.org/10.3390/s23136078 ; https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset | 공개 상태 코드와 전력으로 기존 모델의 외부 판별력 시험 가능. 원 논문의 다음 상태 예측과 현재 상태 분류를 구별할 것. |
| IMDELD (공개 산업 부하 데이터) | IEEE DataPort, https://doi.org/10.21227/cg5v-dk02 ; Martins (2020), UFRJ 학위논문, http://hdl.handle.net/11422/23207 | 사료 공장, 오래된 자료이지만 외부의 합산/개별 부하 분해 검증에 적합. 해당 학위논문 보고 ON/OFF F1 WaveNILM 0.93±0.07, FHMM 0.79±0.12. ±의 정확한 정의는 공개 초록에서 not found. 네 상태 성과가 아니다. |

이 자료들의 원시 데이터를 직접 내려받아 AMS를 실행하지는 않았다. 데이터셋에 라벨이 없는 경우 자체 생성한 전력 임곗값 라벨로 다시 전력 분류기를 채점하면 순환 검증이므로 하지 않는다. 라벨 없는 자료는 반응시간, 측정 분포 및 분포 이동 시험에만 사용하고, 라벨 있는 독립 자료를 별도 구축한다.

## 2. 자동제어와 순차통계: 상태 전환과 고장 경보의 시간척도를 분리 (질문 b)

### 2.1 건물의 고장진단 규칙이 주는 설계상의 힌트

ASHRAE (2024-02-29), Addendum p to Guideline 36-2021, High-Performance Sequences of Operation for HVAC Systems, p.15, DFDD Heating AHU 표를 직접 확인했다. 그 표의 초기값은 모드 변경 후 고장 평가 유예(ModeDelay) 30분, 이상 조건 지속 후 경보(AlarmDelay) 30분, 시험 모드 120분이다. 운영자는 전환 후 준정상까지 필요한 시간을 추세 로그에서 관찰해 지연을 조정할 수 있다. 초기값은 오경보를 줄이는 쪽에 편향되어 있고 실제 고장을 놓칠 수 있다고 주석이 명시한다. 출처: https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_p_20240229.pdf#page=17

**30분을 반도체 장비에 복사하라는 의미가 아니다.** HVAC와 수초짜리 공장 이벤트의 물리 시간척도는 다르다. 모드 확정 시간, 전환 정상화 시간, 고장 경보 지속시간을 서로 별도로 관리한다는 원칙과 현장 튜닝 방식만 이식한다. 기존 F05가 제안한 체류시간과 히스테리시스에 다음 설계상의 구분을 추가한다.

| 타이머 | 의미 | 데이터에서 얻는 방법 |
|---|---|---|
| T_confirm | 다음 모드로 확정할 때 필요한 증거 지속 시간 | 정상 스파이크 길이 및 실제 상태 전환 지연의 교차검증 |
| T_settle(i,j) | i→j 전환 뒤 안정 상태용 모델이 유효해지기까지의 시간 | 정상 전환별 목표 범위 복귀 및 기울기 감소 시간 분포 |
| T_alarm(k,f) | 상태 k에서 고장 유형 f에 관한 경보를 확정하는 지속시간 | 고장 지속시간, 오경보, 조치 가능 시간 및 비용의 절충 |
| T_stale | 계측이 끊겼을 때 이전 상태를 신뢰하는 한계 | 데이터 지연/결측 분포와 사용 목적. 안전 측면은 별도 제어 정책 |

이는 ASHRAE의 지연 분리 원리를 AMS로 옮긴 제안이며 T_confirm 등은 원 표준 변수명을 재현한 것이 아니다. 상태가 안정화되지 않았다고 모든 고장 채널을 끄는 것은 금지한다. 정상 전환 중에도 과전력, 센서 단절, 장시간 전환 정체 및 다른 기계의 이상을 탐지한다. 경보 채널마다 유예 가능 여부를 선언한다.

### 2.2 정보량을 세는 단위를 시간과 독립 사건으로 바꾼다

[제안/수학적 도출] 샘플 간격 Δt(s), 정상 잔차의 자기상관 ρ(h), N개 관측에 대하여 정상 평균 추정의 유효 표본수 근사를 사용한다.

$$
n_{\rm eff}\approx {N\over 1+2\sum_{h=1}^{H}(1-h/N)\rho(h)}.
$$

위 식은 정상 잔차의 표본평균 분산
Var(mean)=σ²/N × [1+2∑(1−h/N)ρ(h)]에서 분산을 σ²/n_eff로 맞춰 도출한 것이다. H는 신뢰 가능한 ACF 구간으로 제한하며 비정상/주기/강한 음의 상관에서는 기계적으로 적용하지 않는다. 단위는 무차원. 동일한 N tick이라도 상관이 긴 상태에서 평균·공분산·한계를 따로 추정할 정보는 줄어든다. 이 n_eff는 모든 파라미터의 정확한 유효 표본수는 아니며, 별도로 독립 생산 사이클·시드·장비 수를 함께 보고한다. 시간 의존 데이터의 검증 분리 원칙은 Chesterman et al. 2023, §2–3에서도 확인된다. https://doi.org/10.5194/wes-8-893-2023

[제안] 변동의 시간척도와 계측 간격을 다음 순서로 구한다.

1. 정상 상태·정상 전환·실제 이상 스파이크에 라벨을 붙인 뒤 정상 안정 구간에서 강건 위치·분산과 ACF를 계산한다. 상태별 시동 반복 간 시간과 레시피 주기를 별도로 추정한다.
2. 인접 상태 평균 차이와 정상 잡음을 함께 본다. P의 안정 상태별 중앙값 m_k(W), MAD 기반 척도 s_k(W)를 얻고 정상 잔차에서 차분 분포를 만든다. 두 상태의 분포가 중첩되어 필요한 오분류 위험을 만족할 수 없으면 전력에 다른 신호를 보강하거나 모호로 보낸다.
3. 정상 고립 스파이크의 지속시간 d_spike(s), 정상 전환의 안정화시간 d_settle(s), 실제 고장 검출이 늦어져도 되는 시간 d_action(s)를 독립 사건 단위로 관측한다. 후보 지연은 경험적 분위수로 만들되 사용 분위수는 검증에 의해 정한다.
4. Δt를 여러 후보로 재표본화해서 사건 경계 오차·macro F1·고장 탐지 recall을 비교한다. 시뮬레이터가 전환보다 느리게 출력하는 경우 상태의 실제 발생시점이 샘플 안에서 식별되지 않는다. 입력에 물리적으로 보존할 수 없는 고주파 고조파를 합성해 넣지 않는다. 2026 CNC 연구의 70 kHz 취득 조건과 SPARK 5초 계측은 서로 다른 관측 범위라는 실증 사례다. https://doi.org/10.3390/machines14101161 ; https://doi.org/10.35097/bjdg3m3rg5jv3skk

히스테리시스와 최소 지속시간을 같이 선택하는 비용함수 예시:

$$
J(\Theta)=c_f N_{\rm false}+c_m N_{\rm miss}
+c_d\sum_{e\in D_{\rm matched}}\max(0,\hat t_e-t_e)
+c_u T_{\rm unknown}.
$$

Θ=(상승/하강 임계값, 기울기 임계값, 체류시간, 전환 안정화 시간 등). N_false 및 N_miss는 사건 수, 시간항은 초, c_f,c_m은 비용/사건, c_d,c_u는 비용/초. D_matched는 일대일로 매칭된 전환 또는 경보 집합. 놓친 사건은 별도 비용으로 포함한다. 경계가 너무 이른 경우도 따로 기록해 숨기지 않는다. 임계값을 최적화하는 데이터와 최종 평가 데이터는 분리한다. 이 목적함수는 AMS 제안으로, ASHRAE의 오경보/미경보 절충(위 표준)과 순차 통계의 지연/오경보 절충(https://doi.org/10.1111/rssb.12447)에 근거한다.

1차 동역학을 설명할 수 있는 전환에서는 추가 후보로
$$
P(t)=P_\infty+(P_0-P_\infty)\exp[-(t-t_0)/\tau],
\qquad
T_{\rm settle}=\tau\ln {|P_0-P_\infty|\over\epsilon}
$$
를 쓸 수 있다(초기 오차가 ε보다 크고 τ>0인 단일 지수 응답에서 대수적으로 도출). τ는 s, ε는 W, P는 W. 복수 부품 시동·주기 공정·비단조 응답에는 이 근사를 강제하지 않는다. 시간 기준은 정상 전환의 empirical settling time으로 돌아간다. 이 식은 제조 범용 실험계수가 아니다. 범용 히스테리시스 비율, 모든 설비의 τ, 범용 rate-of-change 기준: **not found**.

### 2.3 순차 검정의 핵심은 오경보 시간과 검출 지연

Yudong Chen, Tengyao Wang, Richard J. Samworth (2022), Journal of the Royal Statistical Society B 84(1), 234–266, High-Dimensional, Multiscale Online Changepoint Detection. https://doi.org/10.1111/rssb.12447 ; https://www.repository.cam.ac.uk/handle/1810/333286

이 연구는 다변량 Gaussian 스트림의 평균 변화에 대해 각 좌표와 여러 변화 크기의 검정을 합친다. 과거 기록 길이에 의존하지 않는 순차 업데이트 및 저장 공간을 목표로 하며, 귀무가설 아래 평균 경보 대기시간과 변화 시의 지연을 다룬다. 시뮬레이션과 지진 자료를 사용했다. 정리의 직접 적용은 독립 관측·평균 변화·가정된 공분산 등의 설정에 제한된다. 반도체 센서의 자기상관·비정규·정상 주기를 무시한 채 이론적 오경보 보장을 주장할 수 없다.

Lei Xin, George T.-C. Chiu, Shreyas Sundaram (2025), Automatica 171, 111894, Online change points detection for linear dynamical systems with finite sample guarantees. https://doi.org/10.1016/j.automatica.2024.111894 — 시간 상관을 갖는 미지 선형 동역학 및 복수 변화점 문제를 명시하고 검출 지연과 오경보의 유한 표본 보장을 연구한다(공개 초록 확인). AMS의 비선형 공정·센서 잡음 전체로의 보장 전이는 not found.

AMS에서는 다음 두 성능을 따로 기록한다(정의/제안).
$$
ARL_0=E_0[T_{\rm alarm}],\qquad
D_e=\hat t_e-t_e
$$
ARL_0는 정상 운전에서 첫 잘못된 경보까지의 평균 시간(s 또는 tick, 단위 명시), D_e는 실제 사건 시작과 검출의 차이. 관찰 기간 끝까지 경보가 없을 때는 우측 검열로 표시한다. 정상 전환과 고장 전환을 각각 평가하고, 경보가 없었던 고장을 지연 평균에서 조용히 빼지 말고 별도 miss율로 보고한다. 실제 사용은 순차 필터링 p(z_t|x_{1:t}); 전체 기록을 본 오프라인 스무딩 p(z_t|x_{1:T})은 정답 구축/사후 분석에만 사용한다. 그래야 사건 뒤 관측을 선행 의사결정에 누출하지 않는다.

## 3. 풍력 설비군과 화학공정에서 보는 상태별 패턴·관리한계 (질문 c)

### 3.1 정상 거동 모델(Normal Behavior Model)과 비교군

Xavier Chesterman, Timothy Verstraeten, Pieter-Jan Daems, Ann Nowé, Jan Helsen (2023), Wind Energy Science 8, 893–924. https://doi.org/10.5194/wes-8-893-2023. 논문은 실제 5개 풍력단지 SCADA/고장 정보를 이용해 여러 NBM 기법을 여섯 가지 실험으로 비교했다. 특히 입력은 환경, 운전 조건, 대상 부품의 신호로 구분할 수 있으며, 같은 설비군의 중앙값을 빼 공통적인 변동을 상쇄하는 방법을 제시/비교한다. 중앙값이 정상 거동의 참조가 되려면 비교군 과반수가 정상이라는 가정이 중요하다. 실제 Fab 장비로의 전이 성과: not found.

[제안] 동일 기종·레시피·운전 상태·부하가 맞는 비교 장비 집합 G_t를 만든다. 설비가 충분히 존재할 때
$$
b_{i,t}=\operatorname{median}_{j\in G_t,\ j\ne i} y_{j,t},\qquad
r^{peer}_{i,t}=y_{i,t}-b_{i,t}.
$$
y는 비교 대상 물리량(예: kW, °C), r의 단위는 원 신호와 같다. 비교군이 없으면 해당 항은 unavailable이고 0으로 대체하지 않는다. 공장 전체 환경 이상, 공용 전원 이상 등으로 여러 장비가 동시에 움직이면 중앙값 차감이 오히려 고장을 상쇄할 수 있으므로 절대 잔차와 공용설비 감시를 병렬 유지한다. 반도체 12개 이종 공정을 서로의 중앙값 비교군으로 두는 것은 부적합하다. 동일 장비의 과거 레시피 기록 또는 물리적으로 대응되는 서브시스템이 대안이다.

[제안] 정상 예측의 조건에는 현재 관측 상태만 아니라 기대 명령을 넣는다.
$$
\hat y_{i,t}=f_{\theta_s,\delta_k}(u_{i,t},c_{i,t},h_{i,t}),\qquad
r_{i,t}=y_{i,t}-\hat y_{i,t}.
$$
k는 운전 문맥, u는 명령/레시피, c는 외부 조건, h는 과거 관측의 요약. 고장 때문에 결과 전력이 변한 것을 새로운 정상 모드로만 해석하면 이상이 소거된다. 따라서 명령 기준 잔차, 관측 상태 기준 잔차, 상태 전환의 이상 여부를 서로 다른 증거로 둔다. 예를 들어 commanded processing인데 observed idle이면 상태 불일치 자체가 증거다. 이는 풍력 분야에서 출력과 환경 및 제어를 함께 해석한다는 원리를 가져온 설계이며 원인 인과성의 증명은 아니다. https://doi.org/10.5194/wes-8-893-2023 ; https://doi.org/10.5194/wes-11-1363-2026

### 3.2 모델 공유 수준: 공통 표현, 그룹 공유, 설비·상태 적응

다음은 최신 근거가 보여주는 발전 방향이다.

- Pablo Montero-Manso, Rob J. Hyndman (2021), International Journal of Forecasting 37(4), 1632–1653, Principles and algorithms for forecasting groups of time series: Locality and globality. https://doi.org/10.1016/j.ijforecast.2021.03.004 ; https://otext.robjhyndman.com/publications/global-forecasting/ . 여러 제품 수요, 서버 부하 등의 시계열을 한 모델로 학습하는 경우와 각 계열마다 따로 학습하는 경우를 이론 및 실험으로 비교한다. 전역 모델이 반드시 동질적인 계열에만 쓸 수 있는 것은 아니고, 연구의 설정에서 국소 모델이 표현하는 예측을 전역 모델로 표현할 수 있다. 계열 수에 따라 국소 모델의 전체 복잡도가 커지는 반면 전역은 고정된 복잡도 설계를 사용할 수 있다는 관점이 중요하다. 이는 모든 상황에서 같은 가중치의 단순 선형 모델이 승리한다는 정리가 아니다.
- Mononito Goswami, Konrad Szafer, Arjun Choudhry, Yifu Cai, Shuo Li, Artur Dubrawski (2024), ICML, PMLR 235, 16115–16152, MOMENT: A Family of Open Time-series Foundation Models. https://proceedings.mlr.press/v235/goswami24a.html ; https://moment-timeseries-foundation-model.github.io/ . 여러 출처의 시계열에서 사전학습하고 제한된 감독 조건에서 다양한 시계열 과제를 시험했다. 기존 시계열 모형보다 반드시 우월하다는 결과로 해석하지 않는다. 공개 프로젝트의 분류 비교에도 더 높은 평균/중앙 정확도를 얻는 특화 모델이 표시되어 있다. AMS 고장 장비 top-1 개선량: not found.
- Borui Yang, Kai Yin, Gaosheng Wei, Jin'an Wang, Feiya Lv, Jinsong Zhao (2026-11), Computers & Chemical Engineering 214, 109823, A meta-learning enhanced transformer for few-shot fault prognosis in multi-mode chemical processes. https://doi.org/10.1016/j.compchemeng.2026.109823 . 공개 초록에서 공통 운전 모드 표현을 Transformer로 학습하고 경량 CPAM만 새로운 모드의 소수 샘플로 적응시키는 구조를 확인했다. Tennessee Eastman 및 실제 FCC 공정에서 평가했으며 적응을 수초 안에 수행한다고 보고한다. 상세 실험 분모, 초 단위 정확한 값, 독립 재현 결과: not found. 예측 기반 고장 예후의 결과로, 반도체 상태 분류 및 실제 조치 성과와 다르다.
- Xue Xu, Chaogang Yang, Xianglei Meng, Yuanjian Fu, Chaomin Luo, Chengyi Xia (2025), Process Safety and Environmental Protection 199, 107272, Feature transfer projection with low-rank and dual graph embedding for multimode process monitoring. https://doi.org/10.1016/j.psep.2025.107272 . 저차원 표현과 그래프 구조를 이용하는 모드 간 특징 전달 접근을 제안했다. 본문에 접근하지 못해 정확도/비교 효과 크기는 not found.

[제안] 상태별로 모든 AMS 파이프라인을 복제하지 않고 공유 범위를 파라미터 단위로 선언한다.

| AMS 구성 | 공통으로 둘 후보 | 상태별로 학습할 후보 | 분리 금지 조건 |
|---|---|---|---|
| 계측·정보 구간 | 센서 단위/시간 정렬/공통 특징과 데이터 품질 | 정상 잡음, 체류/전환 길이, 정보 창 | 독립 전환 기록 부족 |
| 패턴·관리한계 | 공통 시간 표현, 공통 물리 제약 | 상태별 절편, 잔차 척도, 상태별 분위수 | 고장 표본을 정상 한계 학습에 혼입 |
| PCA 대표 센서 | 공유 공분산 또는 공유 부분공간 | 편차·가중치, 충분한 데이터의 상태별 고유 부분공간 | 공분산 표본 부족/고유값 간격 작음 |
| 원인 랭킹 | 설비 구조와 원인-센서 대응, 공통 회귀 계수 | 운전 상태와 증상 상호작용, 상태별 보정 | 희소 상태의 순위가 검증 없이 급변 |
| 물고기뼈·확률나무 | 설비 구조/가능한 원인과 레버 관계 | 실제 발생률/증거 우도/조건부 확률 | 상태만으로 물리적으로 존재하는 관계 삭제 |
| 최적 관리 경로·제어 | 물리적으로 가능한 개입, 비용 구조 | 상태별 실행 가능성, 레시피 조건, 예상 효과 | 존재하지 않는 레버 생성, 정비 불가/이미 승인된 조치 반복 |

구체적인 추정 예는 다음과 같다. 연속 특징 x∈R^p에 대해 상태별 평균 μ_k, 공분산 S_k를 추정하고
$$
\tilde\Sigma_k=(1-\lambda_k)S_k+\lambda_k S_{\rm shared}+\eta I,\quad 0\le\lambda_k\le1,\ \eta>0.
$$
각 특징을 공통 단위/척도로 표준화하고 적용하며 η는 양의 정칙화 값이다. λ는 희소 상태에서 클 후보가 되지만 검증으로 정한다. 이는 공통 부분공간으로의 수축 구현 제안이다. p×p 공분산에서 독립 표본 n_k≤p이면 표본 중심화 공분산의 rank≤n_k−1이므로 역행렬이 존재하지 않는다는 선형대수적 이유도 있다. 독립 PCA를 적용할지, 이 공분산으로 공유 PCA를 만들지, 일부 축만 상태별 적응할지는 별도 비교한다. 전역·국소 예측과 부분공유의 근거: https://doi.org/10.1016/j.ijforecast.2021.03.004 ; https://doi.org/10.3982/QE2589 .

[제안] 관리한계는 상태별 동일 경보 위험을 기준으로 맞춘다. 정상 예측 잔차의 점수 a_t(예: 공분산으로 표준화한 거리)의 상태 k 조건부 한계를
$$
q_k=\widehat Q_{1-\alpha_k}(a\mid z=k,\ {\rm healthy})
$$
로 정의한다. α_k는 상태별 목표 거짓 경보확률, q_k는 점수 단위. 보정 데이터가 부족하면 통합 한계 또는 부분풀링 한계로 돌아가며 점 추정의 불확실성을 표시한다. 모드가 불명확할 때 혼합 정상 예측분포와 명령 기준 잔차를 동시에 사용한다. 서로 다른 점수의 raw 크기로 장비를 직접 정렬하지 말고 보정 데이터에서 동일한 의미의 초과확률 또는 검증된 고장확률로 바꾼 뒤 비교한다. 상태별 점별 α가 동일하더라도 연속 경보 규칙, 표본 주기, 다중 장비 수가 다르면 시간당 경보율은 달라지므로 실제 정상 시간 단위 오경보를 반드시 측정한다. 이는 아래 순차 검정 및 pooling 선택 원리에 따른 AMS용 구현이다. https://doi.org/10.1111/rssb.12447 ; https://doi.org/10.3982/QE2589

### 3.3 시뮬레이션 사전학습: 모델을 적응 가능하게 만들지 시뮬레이터를 정답으로 만들지 않는다

[제안] 세 가지 학습 데이터를 분리한다.

A. 정상 오프라인 시뮬레이션 배치: 전 공정·레시피·설비군·상태와 정상 전환을 다양화. 상태 라벨, 문맥 및 엔진 계측을 사용해 공통 특징과 전환 모형을 학습한다.

B. 고장 주입 배치: 원인, 참 장비, 레버 존재 여부, 개입 효과를 따로 기록. 정상 상태 분류기의 훈련용 기준에서 고장으로 인한 전력 패턴을 정상으로 편입하지 않으며, 랭킹·원인 학습에는 고장 주입 라벨을 활용한다.

C. 실측 적응 및 독립 검증: 독립 상태 라벨이 있는 장비의 소량 실측으로 전력 스케일/잡음/상태별 어댑터를 보정하고, 나머지 설비·기간으로 검증한다. 실제 데이터가 없는 시점에는 sim-only로 표시한다.

공통 인코더 θ와 상태별 작은 파라미터 φ_k에 대해 예시 목적함수:
$$
\min_{\theta,\{\phi_k\}}
\sum_{k}w_k {1\over n_k}\sum_{i\in k}
\ell_k(g_{\phi_k}(f_\theta(x_i)),y_i)
+\lambda\sum_k\|\phi_k-\phi_0\|_2^2 .
$$
n_k>0은 상태 k의 훈련 표본수, w_k는 사전 선언한 상태 가중치, φ_0은 공통 초기화. n_k=0인 상태는 해당 손실항 제외, 공통 모델 또는 unknown으로 처리하고 미검증 상태임을 명시한다. 연속 파라미터의 상태 차이는 계측·레시피·물리 특성을 따른다. 완전히 다른 센서 의미나 단위의 상태를 억지로 동일 φ로 묶지 않는다.

오프라인 배치에 물리 파라미터·계측 오차·결측·동시 전환을 실제 측정 범위 안에서 변동시키고, 실제 외삽 시험에서는 일부 설정/기종/고장 조합을 통째로 제외한다. 단순히 엔진 내부의 state 값이 전력 생성식과 일대일이라면 높은 합성 정확도는 코드 자기검증일 수 있다. 독립 데이터가 필요하다. 도메인 이동/적응의 실증 동기는 위 Yang et al. 2026 및 Bel-Hadj et al. 2026이며, MOMENT는 다원 시계열 사전학습의 예다. 이들로 TAKT의 sim-to-real 성능을 보장할 수는 없다. https://doi.org/10.1016/j.compchemeng.2026.109823 ; https://doi.org/10.5194/wes-11-1363-2026 ; https://proceedings.mlr.press/v235/goswami24a.html

## 4. 계량경제의 정량적 교훈: 언제 상태별 모델이 더 나쁜가? (질문 d)

### 4.1 2026년 패널 예측 연구의 직접적인 설계 함의

M. Hashem Pesaran, Andreas Pick, Allan Timmermann (2026-06-03), Quantitative Economics 17(2), 342–393, Forecasting with panel data: Estimation uncertainty versus parameter heterogeneity. https://doi.org/10.3982/QE2589 ; 출판본 기관 저장소 https://www.repository.cam.ac.uk/handle/1810/404172 .

개별 추정, 풀링, 고정효과, 경험적 베이즈 및 예측 결합을 수학적 분석·Monte Carlo·주택 가격과 CPI 실증으로 비교했다. 저자들은 시계열 길이, 횡단면 규모, 설명력, 절편·기울기의 이질성 및 그 상관에 따라 방법 간 순위가 변함을 보고한다. 이질성이 작고 시간 방향 자료가 짧으면 풀링의 이득이 크고, 이질성이 강하며 각 계열에 충분한 관측이 있을 때 개별 모형이 유리할 수 있다. 해당 실험의 평균적 결과로 경험적 베이즈와 예측 결합은 극단적으로 나쁜 개별 예측을 줄이는 데 유리했다. 이것은 모든 공정/데이터에서 부분풀링이 절대적으로 우월하다는 정리가 아니다.

기존 F05의 '통합 vs 분리 vs 부분풀링' 결론에 추가되는 것은 **예측 목적의 풀링 여부 검증과 예측 결합**이다. 상태별 평균/분산이 다르다는 통계적 유의성 검정만으로 복잡한 상태별 모델을 채택하지 않는다. 미래 예측/순위가 실제로 나아지는지 확인한다.

### 4.2 작은 수학 모형에서 풀링 경계 도출

[수학적 도출: 위 패널 연구의 복잡한 모형을 그대로 옮긴 것이 아닌 AMS 설명용 스칼라 모형.]

정상 상태별 데이터 y_{ki}=μ_k+ε_{ki}, Eε=0, Varε=σ²로 하고 각 상태 k의 유효 독립 표본수 n, 상태 수 K≥2, 오차 독립·등분산·고정된 μ_k를 가정한다. 미지 평균 μ_k를 추정할 때의 MSE를 비교한다.

$$
{\rm MSE}_{\rm local}(k)={\sigma^2\over n},\qquad
{\rm MSE}_{\rm pool}(k)=(\bar\mu-\mu_k)^2+{\sigma^2\over Kn}.
$$

여기서 μ̄=(∑μ_j)/K이며 동일 표본수의 전체 평균으로 추정한다. 완전 풀링이 유리할 조건은
$$
(\bar\mu-\mu_k)^2 < {\sigma^2\over n}(1-1/K).
$$

두 상태의 실제 정상 기준차가 잡음/추정불확실성에 비해 작을수록 독립 모델의 분산 비용이 크다. 상태별 차이가 크고 n이 늘면 독립 추정의 이점이 커질 수 있다. 미지 평균 대신 새 관측 y의 예측 MSE라면 두 식 모두 독립 새 잡음 σ²를 더하므로 이 비교 방향은 유지된다. n_eff를 대신 쓰는 것은 자기상관의 단순 근사일 뿐, 원래 독립 모형의 정리가 그대로 성립한다는 뜻은 아니다.

더 일반적으로 공통 사전 평균 μ_0, 상태 간 분산 τ², 상태 평균 관측오차 v_k=σ_k²/n_eff,k로 놓으면 Gaussian 계층모형의 조건부 사후 평균은
$$
\tilde\mu_k=w_k\hat\mu_k+(1-w_k)\mu_0,\qquad
w_k={\tau^2\over \tau^2+v_k}.
$$
μ_0, τ², v_k를 알고 있는 정규-정규 모형에서 제곱손실의 해를 도출한 것이다. 실제로는 훈련 데이터에서 추정하며 그 불확실성도 평가한다. y의 단위가 W라면 μ는 W, τ²와 v_k는 W², w_k 무차원. 데이터가 거의 없는 상태는 공통 평균에 가까워지고 충분히 관측되면 자기 평균의 비중이 커진다. 모든 상태에 같은 수축 강도를 쓰지 않는 설계의 이유다. 근거는 Pesaran et al.의 경험적 베이즈 및 풀링 비교(https://doi.org/10.3982/QE2589).

### 4.3 신경망에서의 반대 문제: 공통 모델이 희소 상태를 해친다

Bo Liu, Xingchao Liu, Xiaojie Jin, Peter Stone, Qiang Liu (2021), NeurIPS 34, Conflict-Averse Gradient Descent for Multi-task learning. https://proceedings.neurips.cc/paper_files/paper/2021/hash/9d27fdf2477ffbff837d73ef7ae23db9-Abstract.html . 단순 평균 손실의 공유 학습은 과제별 기울기 충돌로 개별 학습보다 나쁜 성과를 낼 수 있음을 문제 삼고 CAGrad를 제시한다. 감독학습 및 강화학습 실험을 보고한다. 반도체 모드별 AMS에서 이 기법의 효과 크기: not found.

[제안] 공유 가중치에 대해 g_k=∇_θ L_k, g_j=∇_θ L_j를 기록하고 cosine
$$
C_{kj}={g_k^\top g_j\over \|g_k\|\|g_j\|}
$$
을 진단 지표로 계산한다(두 노름이 0이 아닐 때). 음수인 방향은 다른 과제에 대한 한 과제의 국소 1차 손실 개선을 방해할 가능성이 있다. 이는 전체 학습 성과가 반드시 나빠진다는 판정은 아니다. 지속되는 충돌과 희소 모드 검증 손실 악화가 함께 나타날 때만 공유 그룹을 나누거나 상태별 어댑터를 확대한다. 우선 균형 가중 손실과 단순 수축을 검증하며, CAGrad 등 복잡한 최적화는 그 다음 비교군이다.

### 4.4 모델 선택을 사전에 계약할 것

| 비교군 | 목적 |
|---|---|
| M0 — 현재 켜져 있는 AMS | 사용자 기준판 그대로. 교체 대상이자 배포 판단의 기준. |
| M1 — 공통 모델 + 상태 문맥 입력 | 상태를 조건으로 삼되 학습 파라미터를 독립 복제하지 않음. |
| M2 — 공유 + 상태별 정칙화 편차 | 기본 추천 후보. |
| M3 — 완전 상태별 독립 | 충분한 데이터/큰 이질성에서 유리한지 확인. |
| M4 — 공통·상태 모델 예측 결합 | 희소/불확실한 모드에서 최악의 성능을 줄일 수 있는지 시험. |
| Oracle — 참 상태 입력 | 배포 불가 진단 도구. 상태 분류 개선의 상한 및 downstream 문제 분리. |

M4 예시: \hat y=(1−w)\hat y_pool+w\hat y_local, w∈[0,1]. 검증 손실 최소화로 w를 선택한다. 상태를 새로 구분하는 것과 그 상태마다 독립 신경망을 만들지는 별개의 선택이며, 예측 결합과 경험적 베이즈를 포함한 최근 경제 연구가 이 선택의 근거다. https://doi.org/10.3982/QE2589 ; https://doi.org/10.1016/j.ijforecast.2021.03.004 .

[검증 제안] 외부 fold는 seed, 시나리오, 사건 및 장비 ID의 중복/파생 윈도우가 누출되지 않도록 목적에 맞춰 그룹화한다. 동일 seed의 같은 fault 이벤트에서 여러 윈도우를 생성하더라도 한 평가 단위로 둔다. 시간 순서로 분리하는 실측 평가 및 leave-one-equipment-family-out 전이 시험을 추가한다. 모든 상태 임계값, PCA 축수, 사전학습, λ, 결합 가중치 및 관리한계는 내부 훈련/검증에서만 결정한다. 기준은 Chesterman et al. 2023의 시계열 정상 모델 훈련/검증 분리 원칙(https://doi.org/10.5194/wes-8-893-2023)에 AMS의 paired 사건 검증을 적용한 것이다.

공통 비교 손실의 정의:
$$
L_{\rm macro}(M)={1\over K'}\sum_{k:N_k>0}{1\over N_k}\sum_{i\in k}\ell_i(M),
\quad
L_{\rm mix}(M)=\sum_k\pi_k^{\rm target}\bar\ell_k(M).
$$
K'은 검증 데이터가 있는 상태 수; N_k는 독립 평가 사건/구간 단위 수; π_target은 사전에 선언한 목표 운영 비율. 검증 불가 상태를 별도로 기록한다. 두 지표를 동시에 제시하여 자주 발생하는 idle의 높은 정확도가 ramp-up의 실패를 가리지 않게 한다. 상태별 최소 n, 상업적으로 유의한 개선폭의 범용 값은 not found. 각 상태의 독립 사건 수와 실험 예산으로 결정한다.

## 5. 상태 변화와 재학습: 의료·ML 운영 분야의 최근 증거 (질문 e)

### 5.1 드리프트 탐지와 실제 피해를 구분하는 운영 절차

Vallijah Subasri, Amrit Krishnan, Ali Kore, et al. (2025), JAMA Network Open 8(6), e2513685, Detecting and Remediating Harmful Data Shifts for the Responsible Deployment of Clinical AI Models. https://doi.org/10.1001/jamanetworkopen.2025.13685 ; https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2834882 .

토론토 7개 병원, 환자 143,049명의 연구에서 병원 및 시기 등 분포 변화에 대한 모니터링 파이프라인을 구성하고 학습 전이 및 드리프트 기반 지속학습의 성과를 조사했다. 레이블에 직접 의존하지 않는 변화 감지와 실제 예측 성능의 관련성을 분리하고 적응으로 성능을 개선한 사례다. 의료에서의 결과이지 AMS의 재학습 주기를 증명하지 않는다. 새 센서가 추가될 때 무조건 재학습하거나 분포 변화만을 근거로 성능 향상을 보장하는 주장은 not found.

TensorFlow Extended 공식 TFDV 가이드(운영 문서): https://tensorflow.github.io/tfx/guide/ . 스키마 검증, 입력 통계·이상/드리프트 감시, ML 메타데이터를 통한 실행 결과 추적을 제공한다. 이 운영 사례에서 가져올 점은 모델 업데이트 전에 입력 스키마와 센서 계측 품질을 먼저 확인한다는 것이다. 문서가 모든 AMS의 정확한 임곗값을 정한 것은 아니다.

### 5.2 분포 변화의 종류와 간단한 보정

[제안/수학적 도출] 상태 z, 입력 x, 상태 k 비율 π_k=P(z=k)를 두면 전체 분포는
$$
p_t(x)=\sum_k \pi_{k,t}p_t(x\mid k).
$$
운전 계획만 바뀌어 π가 달라져도 전체 분포가 바뀔 수 있다. 조건부 분포가 동일하다는 강한 전제 아래 기존 상태 posterior를 새로운 사전확률로 보정할 수 있다.
$$
p_t(k\mid x)=
{\frac{\pi_{k,t}}{\pi_{k,0}}p_0(k\mid x)\over
\sum_j\frac{\pi_{j,t}}{\pi_{j,0}}p_0(j\mid x)}.
$$
이는 Bayes 공식의 직접 도출이며 π_{k,0}>0, 클래스 조건부 분포의 불변, posterior 보정의 타당성이 필요하다. HMM/HSMM의 시간 의존 모델에서는 체류/전이 과정까지 검증하지 않고 각 tick 사전확률을 무조건 덧씌우면 안 된다. π의 변화 자체만으로는 기존 상태별 정상 한계의 무효를 뜻하지 않는다. 현재 주어진 생산계획이 달라질 때의 상태 혼합 변화와 고장으로 인한 상태 혼합 변화를 분리한다. 분포 이동을 조사하고 유해한 경우 적응하는 최근 근거: https://doi.org/10.1001/jamanetworkopen.2025.13685 .

[제안] 연속 잔차의 조건부 변화는 정상·동일 상태 구간에서만 감시한다. 다변량 검정 후보로 최대 평균 불일치(MMD)를 사용한다. 예를 들어 독립 표본을 가정한 biased empirical MMD²는
$$
{1\over n^2}\sum_{i,i'}K(x_i,x_{i'})
+{1\over m^2}\sum_{j,j'}K(y_j,y_{j'})
-{2\over nm}\sum_{i,j}K(x_i,y_j).
$$
x_i는 참조 상태 k의 특징벡터, y_j는 최근 상태 k의 특징벡터, K는 커널, n,m은 비교 표본수다. 단위는 커널에 따르며 표준화한 특징에서 사용한다. Subasri et al. 2025는 변화 감시에 MMD 기반 두 표본 검정을 사용했다(https://pmc.ncbi.nlm.nih.gov/articles/PMC12138723/). AMS는 상관된 tick을 독립 표본으로 검정하지 않고 시드/사이클 단위 순열 또는 재표본화 등으로 귀무 분포를 보정한다. 변화가 검출되어도 성능 저하를 함께 확인한다. 보편 MMD 임곗값, 윈도우 길이 및 최소 변화율: not found.

### 5.3 AMS 재학습 트리거 표

| 사건 | 실제로 검사할 것 | 권장 조치(제안) |
|---|---|---|
| 신규 센서/삭제/단위 변경 | sensor ID, 위치, 단위, 주기, 결측, 품질, 보정 버전, 기존 추론 인터페이스 호환성 | 스키마 불일치로 격리. 기존 모델 호환 경로 유지, 신규 특징을 별도 평가하고 PCA/정규화/랭킹 등 의존 산출물만 후보 재학습. |
| 정상 운전 비율 π만 변화 | 상태별 잔차/경보율 및 레이블 조건부 성능 불변 확인 | 상태 사전분포 또는 위험 가중치 재보정 후보, 기존 모형 유지 가능. |
| 같은 상태 내 입력 분포 변화 | 센서/레시피 변경인가, 실제 고장인가, 환경 변화인가 | 원인 확인; 건강한 정상 구간만 적응 데이터로 승인. |
| 같은 입력에서 원인/고장 판정이 달라짐 | 독립 참 라벨이 있는 사건의 고장 recall, top-1, calibration | 관련 상태별 헤드 재학습/재검증. 모델 업데이트가 고장을 정상으로 학습하지 않도록 격리. |
| 새로운 상태/지원되지 않는 상태 | 거부율, 지속적 불일치, 전이 그래프 위반 | unknown 증가를 기록하고 의미 확인; 임의 상태번호로 정상 승격 금지. |
| 심각한 오류/안전 조건 | 계측 이상, 안전 제약, 실행 가능한 레버 및 현재 승인 상태 | 모델 재학습보다 즉시 기존 안전 로직/보호 절차와 정상 기준판으로 전환. |

운영 데이터 변화 감시와 스키마 관리의 근거: https://tensorflow.github.io/tfx/guide/ ; 성능을 고려한 적응 근거: https://doi.org/10.1001/jamanetworkopen.2025.13685 . 위 조치는 AMS 설계안이며, 특정 현장 재학습 횟수나 비용은 not found.

[제안] 업데이트는 champion/challenger로 운영한다. 변경 사건이 발생하면 champion을 유지하고 영향 받는 특징/상태/모델 버전만 새 후보로 훈련한다. 오프라인 정상·고장·전환·희소 상태의 회귀 시험, 기존 시드 재실행, 지연 예산, 레버 안전성/경제성 계약을 통과한 후에만 승격한다. 모드 분류기만 바뀌어도 다운스트림이 받는 데이터 구성은 달라지므로 하위 단계의 회귀 검증을 생략하지 않는다. 온라인 무감독 학습은 고장 시점에서 동결 또는 검역한다.

## 6. AMS 구현 설계 — 상태에서 레버로 가는 시간 제한된 파이프라인

### 6.1 제안하는 상태 자료 계약

장비별 레코드에 다음을 명시한다(프로젝트 결정안, 표준 규정 아님).

| 속성 | 내용 |
|---|---|
| machine_id, timestamp, measurement_schema_version | 장비 식별자, 물리 시간, 계측 스키마 |
| observed_power_mode, p_mode[] | 추정 상태와 상태 posterior |
| commanded_mode, command_source | 존재하는 경우에만 명령/레시피와 근거 |
| transition_from/to, start/confirmed_at, age_s | 전환과 지연의 근거 |
| unknown_reason, data_quality, OOD_flag | 저신뢰, 누락, 상태 중첩, 외삽 등 |
| baseline_version, shared_model_version, adapter_version | 적용된 모델의 재현 가능한 버전 |
| raw_residual, conditioned_residual, transition_residual | 이상 경보 증거. 이상이 이미 정상 모드에 흡수되는지 비교 |
| state_label_source | 실측/엔진 oracle/추론 라벨 구분 |

첫 구현: 직접계측 기반 강건 필터+히스테리시스 상태기계, 정상 전환 사전 및 저신뢰 거부를 M1의 상태 추정기로 구현하고 단순 HMM/HSMM을 동일 데이터로 경쟁시킨다. 전환 중에는 전환 전용 잔차와 명령 불일치를 유지한다. 전력 단독/전력+문맥의 효과를 별도 비교한다. 모델이 복잡해질 필요는 검증으로 판정한다. 근거: https://doi.org/10.1016/j.engappai.2023.106625 ; https://doi.org/10.19781/j.issn.1673-9140.2024.05.012 ; https://doi.org/10.3390/machines14101161 ; ASHRAE의 모드 전환 규칙 https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_p_20240229.pdf .

공장 상태는 장비 posterior의 합과 전력/생산 문맥을 이용하여 별도로 정의한다.
$$
s_{F,t}=(P_{F,t},\ \sum_m w_m\gamma_{m,t,1},\ldots,\sum_m w_m\gamma_{m,t,K},\ q_t,\ u_{F,t}).
$$
γ는 장비별 상태 posterior, w_m≥0 및 ∑w_m=1은 사전 선언한 동일 장비 수 또는 정격 전력 가중치, q_t는 생산량/시간 등의 생산 문맥, u_F는 공장 계획/제약. 가중치 의미가 다르면 두 지표를 같이 표시한다. 전력 합계가 높다고 전 공정이 full power라 하지 않는다. plant_mode가 기계별 state를 덮어쓰지 않고 공용 환경 원인을 구별할 추가 문맥만 제공한다. 비교군 및 전력 관측의 근거는 풍력/산업 NILM 사례(https://doi.org/10.5194/wes-8-893-2023 ; https://doi.org/10.19781/j.issn.1673-9140.2024.05.012).

### 6.2 의사결정 시간을 절약하는 순위 평가

[제안] 상태 기반 모델은 expensive what-if 앞에서 저비용으로 장비/원인을 좁힌다. 운영연구의 의사결정 목적에 맞춰 분류 확률과 실행 가능한 레버를 분리하여 후보를 평가한다. 다음은 AMS의 단순 위험중립 예상 순편익 예시로 새로운 물리 시뮬레이션 결과가 아니다.
$$
V(a\mid x)=\sum_{k,e,f} p(k,e,f\mid x)\ E[\Delta B(a)\mid k,e,f,x]-C(a),
$$
a는 실제 실행 가능한 레버, k 운전 상태, e 원인 장비, f 고장 유형, ΔB는 조치로 피한 예상 손실(비용 단위), C는 조치 비용(같은 단위). 확률이 보정되지 않았거나 실제 조치 효과 기록이 부족하면 V의 숫자를 확정하지 않는다. 레버가 없으면 후보 집합에서 제외하고 미해결 이유를 표시한다. no action도 비교군에 넣어 단지 순위가 있다는 이유로 조치를 강제하지 않는다. 한 번의 고비용 실행 전 후보 평가의 목표로 사용하되 실제 통과 판정은 기존 시뮬레이션과 경제 조건 그대로 적용한다. 79초/120초 제약은 내부 자료이며 외부 문헌으로 입증된 것이 아니다.

운전 상태 개선으로 사람/사건/차량 이벤트에 새 레버가 생긴다는 결론은 성립하지 않는다. 원인과 개입 효과가 다른 문제이므로 기계의 참 원인/상태가 맞아도 복구가 불가능한 사건은 따로 태그한다. 경제적 불합격과 물리적 미해결을 분리해서 기록한다. 비교군 모델이 실제 조치 성과를 개선하는지 입증되기 전 전체 AMS 개선 완료로 처리하지 않는다.

### 6.3 지표와 평가 설계

$$
{\rm Accuracy}={\sum_t I(\hat z_t=z_t)\over N_{\rm labelled}},
\quad F1_k={2TP_k\over 2TP_k+FP_k+FN_k},\quad
F1_{\rm macro}={1\over K'}\sum_k F1_k .
$$
N_labelled는 평가 가능한 상태 라벨을 가진 모든 tick 수, unknown/거부를 제외한 정확도는 coverage와 함께 별도로 표시한다. K'는 정의 가능한 상태 수; 분모가 0이면 NA로 기록하고 임의 0 또는 1을 주지 않는다. 전환 event-F1은 한 실제 경계에 하나의 예측 경계만 매칭하여 TP/FP/FN을 계산하고 허용 시간 차 δ(s)는 물리적 평가 목적에 맞게 사전 선언한다. 평균 검출 지연과 늦은 검출의 꼬리 및 누락을 별도 보고한다. 상태군집의 NMI 또는 에너지 오차는 이 지표와 바꿔 쓰지 않는다(§1 각 논문의 지표 비교).

실제 순위에는
$$
{\rm Top1}={1\over N}\sum_i I(\operatorname{rank}_i(e_i^*)=1),
\qquad
{\rm MRR}={1\over N}\sum_i {1\over\operatorname{rank}_i(e_i^*)}
$$
를 이용한다. e_i*는 참 원인 설비, N은 순위가 평가 가능한 사건의 고정 분모, 참 원인이 후보에 없으면 역순위 0. 복수 참 원인 정책은 사전 선언한다. 베이스라인과 상태 모형별 paired 차이를 사건/시드 단위로 산출하며 같은 seed의 상관된 반복은 그룹화한다. 실제 해결 여부도 paired로 기록하되 이산 고장 수가 적으면 불확실성을 표시한다.

| 시험 | 고정 입력과 보고 결과 |
|---|---|
| 상태 추정의 실효성 | 전력 단독 vs 전력+문맥 vs oracle 상태, tick 정확도+macro F1+전환 경계 F1+거부 coverage+정상 시간당 오전환 수 |
| 상태 오판의 영향 | oracle 상태 vs 추정 상태 vs 현재 baseline으로 동일한 downstream 평가; 차이로 병목이 상태 추정인지 패턴/랭킹인지 분리 |
| 풀링 수준 | M0–M4의 상태별 정상 오경보율, 고장 recall, 장비 top-1/MRR, cause→lever 전환율 |
| 전환 스트레스 | 동시에 여러 장비 ramp, 고립 스파이크, 실제 짧은 이상, 전력 저하 고장, 센서 결측, 잘못된 레시피 문맥 |
| 희소 및 외삽 | 미학습 장비·레시피·상태와 적은 지원 데이터, 부분풀링 강도, 성능 최하 상태 |
| 드리프트 | π 변화만/조건부 변화/신규 센서/실제 고장률 변화의 네 종류를 분리한 테스트. 불필요 재학습·실패 업데이트·탐지 지연 |
| 실제 운영 가치 | 고장 장비 실제 적중 → 원인 → 레버 존재/실행 가능 → 물리 해소 → 경제적 해결, 단계별 고정 분모와 최종 0/81 기준판 비교. |
| 계산 비용 | 상태 추론·특징·PCA·순위·what-if 각각 wall-clock, 온라인 전체 예산 초과율 및 결과 누락 수 |

위 지표·비교군은 AMS 검증 계약 제안이다. 원 논문들이 이런 AMS 전체 퍼널을 검증한 것이 아니다. 시간 지연과 순차검정의 근거 https://doi.org/10.1111/rssb.12447 ; 모델 공유 비교 근거 https://doi.org/10.3982/QE2589 ; 실제 설비 데이터 분할 및 정상 모델 비교 근거 https://doi.org/10.5194/wes-8-893-2023 ; 모드 적응의 최근 실증 https://doi.org/10.1016/j.compchemeng.2026.109823 .

## 7. 이웃 분야 증거의 성숙도와 전이 판정

| 항목 | 확립·실증된 내용 | 아직 논쟁/조건부인 부분 |
|---|---|---|
| 상태 우선 문맥 | 풍력/HVAC 등은 운영 조건을 정상 거동 비교와 경보에 활용한다. https://doi.org/10.5194/wes-8-893-2023 ; https://www.ashrae.org/news/ashraejournal/guideline-36-2021-what-s-new-and-why-it-s-important | 모든 Fab 장비에 동일 4상태가 충분한지: not found |
| 산업 전력 상태 인식 | 전환 파형 군집, HMM/FHMM, 직접 전류 측정의 실증. https://doi.org/10.1016/j.engappai.2023.106625 ; https://doi.org/10.19781/j.issn.1673-9140.2024.05.012 ; https://doi.org/10.3390/machines14101161 | 범용 상태 정확도, 저주파 전력만으로 모호한 상태 구별: not found |
| 오경보 억제 | 지연과 오경보 절충의 순차통계 이론, HVAC의 모드/경보 지연 구분. https://doi.org/10.1111/rssb.12447 ; https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_p_20240229.pdf | 반도체 범용 지연/히스테리시스 숫자, 모든 비정상 센서의 이론 보장: not found |
| 부분 풀링 | 단순 모형의 편향-분산 도출, 최근 계량경제에서 경험적 베이즈와 예측 결합의 강건성. https://doi.org/10.3982/QE2589 | 실제 AMS에서 최적 수축값·상태별 데이터 수: not found |
| 공유 표현 | 다원 시계열 사전학습과 모드별 어댑터 연구. https://proceedings.mlr.press/v235/goswami24a.html ; https://doi.org/10.1016/j.compchemeng.2026.109823 | 공통 표현이 언제나 유리하지 않음. 역전이 연구 https://proceedings.neurips.cc/paper_files/paper/2021/hash/9d27fdf2477ffbff837d73ef7ae23db9-Abstract.html |
| 재학습 | 스키마 검증, 분포 변화 감시 및 유해한 변화에 대한 적응 사례. https://tensorflow.github.io/tfx/guide/ ; https://doi.org/10.1001/jamanetworkopen.2025.13685 | 항상 자동 재학습이 유리하다는 증거/범용 재학습 간격: not found |

추가 미확인 사항: 실제 반도체 장비의 독립 전력/SEMI 모드/고장 원인/조치 결과를 동시에 제공하는 공개 통합 벤치마크는 이번 검색에서 not found. 12공정 공통 전력 임계값, 모든 제조 장비에 대한 HSMM 우위, 이번 개선의 장비 적중 향상률 및 최종 해결률은 not found. 실제 시뮬레이터 소스코드/원시 센서/실측은 분석하지 않았으므로 운영 상태 라벨과 계산 예산 외부 검증을 완료했다고 말하지 않는다. 2026 연구 중 Carter & May 및 Yang et al.은 출판사 접근 제한으로 공개 초록 및 검색 노출 본문에 근거했고 상세 결과를 만들어내지 않았다. 다른 문헌에서 가져온 수치는 각 연구 조건에 한정된다.

## 8. 이번 시각이 우리 사례에서 바꾸는 것 → 근거

| 변경 권고 | 뒷받침하는 출처 URL |
|---|---|
| 장비 직접계측을 우선하고 총전력은 분해 문제/공장 문맥으로 별도 처리. 부하 사건 검출을 상태 정확도와 구분 | https://doi.org/10.1016/j.engappai.2023.106625 ; https://doi.org/10.19781/j.issn.1673-9140.2024.05.012 |
| 전력상태·생산상태·건강상태·명령의 구분, SEMI 매핑은 별도 관리 | https://doi.org/10.5194/wes-11-1363-2026 ; https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm ; https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| T_confirm, T_settle, T_alarm 분리. 전환 중 긴급 이상·명령 불일치 유지. 신호의 정상 시간척도로 후보 설정 | https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/g36_2021_p_20240229.pdf ; https://doi.org/10.1111/rssb.12447 |
| 외부 계측 데이터와 정답 있는 상태 자료로 정보 구간·전이 성능 검증 | https://doi.org/10.35097/bjdg3m3rg5jv3skk ; https://doi.org/10.3390/s23136078 ; https://doi.org/10.3390/machines14101161 |
| 동일 기종/레시피/상태 비교군과 원신호·명령 기준 잔차를 병렬 유지 | https://doi.org/10.5194/wes-8-893-2023 ; https://doi.org/10.5194/wes-11-1363-2026 |
| 공통 표현+희소 상태의 작은 어댑터를 기본 후보로. 공유 학습의 역전이와 sim-to-real을 따로 검사 | https://proceedings.mlr.press/v235/goswami24a.html ; https://doi.org/10.1016/j.compchemeng.2026.109823 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/9d27fdf2477ffbff837d73ef7ae23db9-Abstract.html |
| 통합·분리·부분풀링·예측 결합을 사건/시드 단위로 비교하고 희소 상태의 최악 성능도 평가 | https://doi.org/10.1016/j.ijforecast.2021.03.004 ; https://doi.org/10.3982/QE2589 |
| 센서 스키마, 운전 비율, 상태 내 분포, 실제 성능 저하를 분리하여 영향 받은 모델만 재학습 후보로 | https://tensorflow.github.io/tfx/guide/ ; https://doi.org/10.1001/jamanetworkopen.2025.13685 |
| 상태 정확도에 그치지 않고 현재 AMS 대비 장비/원인 순위, 레버 존재 및 실제 물리·경제 해결을 별도 평가(프로젝트 검증안) | https://doi.org/10.5194/wes-8-893-2023 ; https://doi.org/10.3982/QE2589 ; 기존 기준판 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F05/webgpt.md |
