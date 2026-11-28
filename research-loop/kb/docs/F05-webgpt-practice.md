---
id: F05-webgpt-practice
question_id: F05
domain: factory-sim
source: webgpt-practice
title: 전력으로 운전 상태 가르기 · 상태별 사전학습(데이터가 얇을 때)
origin: 무백의 AMS 방향 — 상태 먼저(완전 꺼짐 · 대기 · 풀가동 · 초기 생산), 상태별 패턴 · 룰 · 순위, 공통 + 상태별 사전학습
---
# F05 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 설비 전력 신호 기반 운전 상태 선행 판정과 상태별 AMS 모델: 현장 실무·표준·벤더 조사

조사 기준일: 2026-11-29. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F05/webgpt.md (master에서 읽음)를 바탕으로 중복을 최소화했다. 기존 보고서가 다룬 HSMM, 다중 모드 PCA, 계층모형의 일반 문헌 대신 표준의 적용 범위, 실제 설비·생산 데이터, 벤더 실행 방식, 교정·재학습·배포 절차를 중심으로 조사했다. SEMI E167/E175 등 문제에서 직접 지정한 표준만 일부 다시 인용한다. Deep Research는 사용하지 않았다.

## 1. 결론과 증거의 등급

**현장 기준의 결론은 상태를 먼저 식별하는 접근을 채택하되, 전력 상태와 생산 상태를 동일시하지 말고, 모든 상태에 독립 모델을 강제하지 않는 것이다.** 반도체 공정 FDC는 레시피 단계와 측정 시점을 연결하고 그 구간에 맞는 지표와 관리한계를 적용하는 방식이 실무적으로 확인된다. SEMI E116은 설비 및 모듈 상태 변화·체류시간·작업 불가 사유를 자동으로 보고하는 인터페이스를 정의하고, E157은 레시피 단계와 추적 데이터를 연결한다. 전력이 불명확한 설비라도 이러한 정보가 있으면 상태 정답 또는 보조 증거로 사용 가능하다. [S1, S3, S11]

증거 등급을 다음과 같이 사용한다.

- **표준(확립)**: 표준 발행기관의 공개 본문 또는 초록에서 실제 요구·범위를 확인한 경우. 표준이 해당 적용 대상에 대해 정한 내용이며 모든 설비에 법적 의무라는 뜻은 아니다.
- **현장 실증(조건부 확립)**: 실제 설비 또는 실제 제조 데이터에서 수행된 연구. 수치의 분모와 설비 범위를 유지한다.
- **벤더 관행(구현 확인)**: 제품 매뉴얼에서 기능이 존재함을 확인하거나 공급사가 직접 설명하는 실무. 시장 전체 채택률이나 독립적으로 검증된 성능을 뜻하지 않는다.
- **제안(미검증)**: 아래에 제시하는 TAKT/AMS 구현 계약, 수식의 적용과 채택 판정 기준. 표준의 의무 조항이나 현재 구현의 달성 성과가 아니다.
- **not found**: 공개 원문·초록·기술문서에서 해당 수치 또는 요구사항을 확인하지 못한 경우. 존재하지 않는다는 단정이 아니다.

현재 AMS 내부 수치는 제공된 질문과 프로젝트 내부 brief의 잠정 결과다. 탐지 59/65, 설비 정확 14/71(복수 허용 42/71), 원인 8/71, 레버 연결 7/71, 실제 해결 0/81; 별도 시험의 설비 top-1은 16/92, 정답 설비 직접 정비 시 물리적 해결 5/5. 각각 분모가 다르므로 곱해서 전체 해결 확률을 구하면 안 된다. 79초/후보와 120초 의사결정 예산은 내부 측정치이며 외부 산업 벤치마크가 아니다. 따라서 상태 판정 개선은 설비 순위 개선을 먼저 검증해야 한다. 이 보고서는 AMS의 모든 센서와 제어 레버가 현장에서 이미 존재한다고 가정하지 않는다.

## 2. 표준이 실제로 구분하는 상태

| 문서·발행기관 | 공개 범위에서 확인된 내용 | AMS에 반영할 것 | 표준이 보장하지 않는 것 |
|---|---|---|---|
| SEMI E167, Equipment Energy Saving Mode Communications (EESM), 2013 | 호스트와 설비 간 절전 모드 협조 | host 명령, sleep 요청·해제, 준비 여부를 원천 이벤트로 기록 | 전력 임계값, 4상태 분류 정확도 | 
| SEMI E175, Subsystem Energy Saving Mode Communication (SESMC), 2016 | 생산 설비와 하위 시스템 간 sleep level 관리 | 설비와 펌프·칠러 등 하위 시스템 전력 및 상태 분리 | 펌프 전력으로 웨이퍼 처리 여부를 항상 복원 가능 |
| SEMI S23, Guide for Conservation of Energy, Utilities and Materials Used by Semiconductor Manufacturing Equipment | 에너지·유틸리티·재료의 보존 가이드. 일반 조사에서 확인한 process/idle/rest/sleep 용어와 연결 | 에너지 절약 상태 사전의 상호운용 매핑 | full power 및 ramp-up이 모든 장비에 동일한 표준 분류라는 주장 |
| SEMI E116-0726 (2026년 7월판, 공식 판매 페이지 Current) | 모듈과 설비의 기본 상태, 변화 이벤트, 상태별 경과시간, 작업 불가 이유 보고; MES 정보와 E10/E79 지표를 구성 | 모듈 ID, 상태 시작·끝, 사유 코드, 생산 문맥 | 전력만으로 E10 상태를 완전 분류 |
| SEMI E10, RAM/Utilization | 6개 기본 설비 상태 및 사용자 정의 하위 상태 매핑 | 신뢰성·가용성·정비 및 생산 손실을 별도 축에 기록 | 여섯 상태가 전력 레벨 여섯 개라는 의미 |
| SEMI E157, Module and Substrate Process Tracking | 레시피 단계 시작/종료를 추적·요약 데이터 및 job/recipe/substrate 문맥과 연결 | chamber/module/recipe/step/substrate ID를 센서 특징에 결합 | 측정 주기나 특정 분류 ML 지정 |
| ISO 14955-2:2018, ISO/TC 39 | 공작기계 에너지 측정의 재현성, 동일 조건 비교. §4.3은 에너지 비중이 중요할 경우 전환 상태도 별도 기록하며 설비별 정의를 문서화 | off/standby/ready/processing 및 warm-up·failure 분리; 측정 경계 기록 | 모든 반도체 장비에 그대로 적용되는 절대 전력값 |
| OPC UA for Machinery, OPC 40001-1 v1.04.1 §12–13 | MachineryItemState와 MachineryOperationMode 별도, 통신 단절은 알려진 NotAvailable과 구별 | 상태 축·운전 목적 축·데이터 품질 축 분리 | 전력 임계값, 안전 인터록 대체 |
| OPC UA for Machine Tools, OPC 40501-1 §8.3.9 | IsWarmUp, OperationMode, 장비 상태 등을 표현; warm-up은 비생산적 안정화 작업으로 표현 가능 | warm-up과 ramp-up을 구별; 상태 근거 출처 보관 | 모든 모터 상승 구간을 warm-up으로 분류 |
| ISO 50006:2023 | 에너지 성과지표(EnPI)와 에너지 기준선(EnB)의 설정·유지·평가 지침 | 생산량·레시피·환경을 고려한 에너지 기준선 | 특정 상태 분류기나 재학습 임계치 |
| ISO 17359:2018 / ISO 13374-1:2003 | 상태 감시 프로그램 절차와 진단정보 처리·통신·표현의 일반 지침 | 관측→판정→권고를 분리하는 모듈 및 감사 기록 | AMS PCA나 순위 알고리즘 지정 |

표의 출처(행 순서): E167 https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm ; E175 https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc ; S23 https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; E116 [S1]; E10 [S2]; E157 [S3]; ISO 14955-2 [S4]; OPC [S5–S6]; ISO 50006 [S7]; ISO 17359/13374 [S8–S9]. 이들은 표준 범위의 확인이며 전체 유료 표준을 구매하여 조항별 적합성 심사를 한 것은 아니다. E167/E175의 절전 의도와 coordinated wake-up은 SEMI 산업 설명 [S10]에서도 확인된다.

### 2.1 TAKT 내부의 직교 상태 축(제안)

전력 축 e, 생산·가용성 축 b, 운전 목적 축 c, 건강 축 h, 데이터 품질 축 q를 분리한다.

$$
z_{m,t}=(e_{m,t},b_{m,t},c_{m,t},h_{m,t},q_{m,t})
$$

m은 장비 또는 하위 모듈, t는 측정 시각이다.

| 내부 필드 | 값 예시(제안) | 혼동 금지 |
|---|---|---|
| energy_state | off, sleep, standby, active-low, active-high, ramp-up, ramp-down, unknown | active-high ≠ 생산 |
| activity_state | processing, waiting, blocked, stopped, unknown | waiting ≠ 고장 |
| operation_context | production, setup, warm-up, maintenance, recipe_step, unknown | warm-up ≠ 단순 전력 상승 |
| health | nominal, suspect, fault, unknown | 정비 중이라는 이유로 고장을 자동 소거하지 않음 |
| quality | good, uncertain, stale, bad, missing | missing ≠ off |

OPC UA의 NotAvailable(알려진 사용 불가), OutOfService(내부 기술 사유로 동작 불가), NotExecuting(기능은 정상이나 외부 조직적 사유로 동작 안 함), Executing(활동 수행) 구분은 이 구조에 특히 유용하다. Executing은 정비 활동도 포함할 수 있으므로 생산량 카운터로 직접 사용하지 않는다. [S5] SEMI E116의 상태 보고는 E10 분류를 위한 데이터이지 E10 자체와 동일하지 않다는 점도 중요하다. [S1]

질문에 있는 off/idle/full power/ramp-up 4개는 표시용으로 유지할 수 있지만, 내부에는 최소한 ramp-down, sleep, unknown 및 생산 문맥을 별도로 유지할 것을 권한다. full power를 정격 전력의 100%나 최대 관측값으로 정의하지 않는다. 전력 구간 이름은 장비 프로파일에 명시한다. 표준 공통 수치: not found.

## 3. 현장에서 전력 상태를 어떻게 얻는가

### 3.1 센서·경계·정답

권고하는 취득 우선순위는 (1) 사용 가능한 제어기 이벤트와 전력 계측을 동시에 기록, (2) 직접 설비 입력단 전력계, (3) 모듈/분전반 부분 계측, (4) 전체 공장 계측만 있을 때 NILM 추정이다. 직접 계측한 신호로 설비 상태를 맞히는 문제와 총전력으로 설비별 전력을 복원하는 문제는 구별한다. ISO 14955-2와 OPC UA 및 실제 전력 계측 사례가 이 우선순위의 근거이며, 순서 자체는 AMS 제안이다. [S4–S6, S12, S13, S15]

삼상 계통에서 전력 정의의 기본 형태(순시 전압·전류가 관측되는 경우)는 다음과 같다.

$$
P_t=\frac1{T_w}\int_{t-T_w}^{t}\sum_{a=1}^{3}v_a(u)i_a(u)\,du,\qquad
E=\sum_i P_i\Delta t_i/3600
$$

첫 식에서 v는 V, i는 A, P는 W, T_w는 평균 구간(s). 둘째 식에서 P_i를 kW로 입력하면 E는 kWh이다. P_i가 W이면 3,600,000으로 나눈다. 전력계의 평균 주기와 AMS 샘플 주기를 분리하고, 누적 전력량의 reset·rollover·통신 결측은 원시 품질 플래그로 관리한다. 정격 전력과 소비 전력을 혼동하지 않는다. 이 식은 유효전력·에너지의 정의와 단위 변환이며, 설비별 교정 및 에너지 경계의 근거는 ISO 14955-2 [S4] 및 실제 전력 품질 데이터 [S14]다.

추천 기록 필드: timestamp/source_timestamp/receive_timestamp, asset_id/module_id, meter_boundary, P_kW, Q_kvar(가능 시), RMS 전류와 전압, 역률, 누적 kWh, sampling_period_s, quality_code, actual_state_event, recipe_id/step_id, job_id, command, model_version. SEMI E157의 레시피 문맥 및 Cimetrix EDA 가이드의 데이터 취득 구조에 부합하는 제안이다. [S3, S26]

공장 전력 잔차:

$$
r^{plant}_t=P^{main}_t-\sum_m P_{m,t}-P^{utility}_t
$$

각 항은 kW이며 utility는 별도 계측된 공조·냉각·기타 공통 부하이다. 계측 경계가 겹치면 모듈과 모설비를 중복 합산하지 않는다. 미계측 공통 부하를 모르는 경우 잔차를 곧바로 설비 이상으로 해석하지 않는다. 공장 상태는 설비 전력뿐 아니라 생산량·대기·병목·WIP 및 실제 상태의 요약 벡터로 분류한다. 현장 전체 총전력만으로 모든 설비의 4상태를 독립적으로 식별하는 공통 정확도: not found. [S4, S15–S17]

### 3.2 실제 제조 사례에서 공개된 성능

| 연구·발표처 | 실제 데이터/방법 | 보고 수치(원 지표) | 해석·한계 |
|---|---|---|---|
| Cao Vinh Le, C. K. Pang, O. P. Gan, X. M. Chee, D. H. Zhang, M. Luo, H. L. Chan, F. L. Lewis, 2013, Transactions of the Institute of Measurement and Control 35(5) | 산업 사출성형 시스템, 유한상태기계, Savitzky–Golay 필터와 신경망 기반 패턴 인식 | 상태 식별 정확도 95.85% | 공개 초록에서 검증. 장비 외부 검증과 상태별 혼동행렬 not found. [S12] |
| 박주훈·이충석, 2025, Journal of The Korean Data Analysis Society 27(3), 951–963 | 2023-10~2024-01, 6개 설비 유형, GEMS3520 및 LoRaWAN, 18개 전력 특성, RNN/LSTM/GRU | 정지·대기·가동 분류 정확도 96.87% | 클라우드 IoT 구성 실증. 초록 수치, 레시피·ramp 상태나 타 공장 전이 수치는 not found. [S13] |
| 이민정·허태욱, 2026, 한국통신학회 동계종합학술발표회, 231–232 | AI Hub에서 균형적인 6종 설비, 227,055개 데이터, 전력 6특성, 길이 10의 LSTM 입력 | 통합 정확도 98.21%, 평균 F1 0.9766. 참고문헌의 개별 모델 평균 95.66%와 차이 2.55%p | 통합 모델 가능성의 국내 사례. 서로 다른 논문의 비교이므로 동일 분할의 통제된 pooled-vs-local 시험은 아님. [S14] |
| Pedro Bandeira de Mello Martins, 2020, Universidade Federal do Rio de Janeiro 학위논문 | 브라질 사료 공장 IMDELD, 1Hz, 최장 111일, 8개 산업 설비 유형 외 회로; FHMM과 WaveNILM | 개별 부하 ON/OFF 평균 F1: FHMM 0.79±0.12, WaveNILM 0.93±0.07 | 4상태 분류 정확도가 아니라 NILM의 이진 on/off 성능. 일반화 보장 없음. [S15] |
| Florian Kalinke, P. Bielski, S. Singh, E. Fouché, K. Böhm, 2021, ACM e-Energy, 239–243 | HIPE 전자제품 생산, IMDELD 및 가정 데이터, 동일 평가 프레임 | HIPE 전체 평균 SAE: 단순 평균 기준 0.38, FHMM 78.70, S2S 0.35. IMDELD: 평균 기준 0.13, FHMM 0.86, S2S 0.07 | SAE는 에너지 합계 상대오차이며 분류 정확도가 아니다. 전자 생산라인에서 단순 평균도 경쟁력이 있었다는 특정 시험. [S16] |
| Lukas Fabri, D. Leuthe, L.-M. Schneider, S. Wenninger, 2025, Energy Informatics 8:54 | 실제 HIPE 데이터, active learning으로 전문가 라벨 선택 | 라벨 최대 99% 감소 조건에서 전량 라벨 기준 예측 성능의 62–80% 달성 | 62–80%는 기준 대비 상대 성능. 라벨 절감이 무손실이라는 의미 아님. [S17] |
| Vignesh Selvaraj·Sangkee Min, 2023, Int. J. Precision Engineering and Manufacturing–Green Technology 10(4) | 초정밀 CNC, 전력계 retrofit, MQTT/AWS; 컨트롤러 오류 및 정상/이상 판정 | 이진/다중 오류 분류 macro F1 각각 0.9971±0.0012 / 0.9974±0.0018; 이상 탐지 평균 정확도 95% | 오류 식별 결과, 운전 상태 정확도가 아니다. [S18] |
| Matthew Carter·Gokan May, 2026, Machines 14(10):1161 | Haas Mini Mill의 무부하 고정 사이클 44회, 4채널 70 kHz 계측 | 8개 구간의 최소 추정 구별 신뢰도 95%; 40.94초 중 재구성 39.99초 | 독립 시험 분류 정확도 아님. 하중·다른 프로그램 및 생산 설비 일반화 not found. [S19] |
| Jacky Tseng, 2026, PDF Solutions 공식 기술 블로그 | Fab FDC의 레시피 구간별 요약 특징 및 기준선 | 공통 accuracy, dwell, 범용 전력 임계값 not found | 제품/업계 실무 설명이지 독립 대조 실험이 아님. [S11] |

세 번째 국내 사례의 통합 모델 특징은 평균 역률, 평균 유효전력, 전류 불평형률, 누적 전력량 차이, 설비 정격 전력·정격 전압이다. 10개 연속 관측을 입력으로 구성했으나 그 10개가 몇 초라는 보편 규칙은 아니다. 설비 ID를 통째로 홀드아웃한 성능은 not found. 공개 AI Hub 원 데이터 카탈로그는 국내 신청이 필요한 자료이며 반도체 12단계의 레이블 데이터라고 간주해서는 안 된다. [S14, S20]

지표 정의(AMS에서도 동일 분모를 명시할 것):

$$
Accuracy=\frac{\sum_t I(\hat z_t=z_t)}{N},\qquad
F1_k=\frac{2TP_k}{2TP_k+FP_k+FN_k},\qquad
MacroF1=\frac1K\sum_{k=1}^K F1_k.
$$

N은 평가 가능한 샘플 수, K는 평가 클래스 수, TP/FP/FN은 클래스 k의 건수이다. 분모가 0인 상태의 처리(NA 또는 제외)는 평가 계약에 명시한다. 에너지 상대오차는

$$
SAE=\frac{|\sum_t \hat P_t\Delta t-\sum_t P_t\Delta t|}{\sum_t P_t\Delta t}
$$

(등간격이면 시간 인자가 소거). 실제 총 에너지가 0이면 NA 또는 사전 정의한 별도 지표를 적용한다. SAE가 0.35이면 비율 단위로 35% 에너지 오차이지 65% 상태 정확도가 아니다. 이 정의와 HIPE 비교 근거는 [S16], 분류 지표의 현장 예시는 [S13–S15, S18]에 있다.

추가 공개 데이터: Bischof, Trittenbach, Vollmer, Werle, Blank, Böhm, 2018, ACM e-Energy, HIPE: 전력전자 제조공장 설비 10대와 주 단자 3개월 계측. 다운로드 및 논문 링크는 [S21]. AI Hub 국내 전력설비 데이터 [S20]와 함께 외부 계측·분류 회귀시험 후보이다. 실제 반도체 12단계 전력 신호와 독립적인 상태·고장·제어 성공 레이블을 모두 가진 공개 통합 데이터: not found.

### 3.3 알고리즘 선택: 구현 가능성과 공장 도입을 구분

| 방법 | 현장/제품에서 확인한 근거 | AMS 적용 권고 | 공개 공통 수치 |
|---|---|---|---|
| 임계치+유한상태기계 | SCADA의 deadband·on/off delay [S22]; 사출성형 FSM [S12] | 가장 저비용, 표준 인터페이스와 감사 가능. baseline으로 우선 구축 | 12개 공정 공통 정확도 not found |
| 클러스터링 | 실제 제조 신호의 구간별 패턴 인식 [S12]; HIPE active learning의 군집 기반 질의 [S17] | 정상 plateau 구간 분리와 라벨 보조, 클러스터 ID를 곧바로 상태 의미로 간주하지 않음 | 보편 k값/정확도 not found |
| HMM/FHMM | IMDELD 현장 데이터 [S15]; MathWorks hmmtrain의 Baum–Welch/Viterbi 구현 [S23] | 시간 문맥을 추가하는 기준선. 다중 설비 NILM과 개별 설비 HMM을 구분 | IMDELD 이진 F1은 위 표 참조 |
| HSMM | 기존 F05 일반 조사에 명시적 체류시간 연구가 이미 있음 | 허용 체류시간 및 전이 규칙을 장비별 사전정보로 사용. 심한 데이터 부족 시 FSM과 비교 | 상용 Fab HSMM 정확도/채택률 not found |
| 변화점 | MathWorks findchangepts는 평균·RMS·표준편차·기울기 변화와 최소 간격 지정 지원 [S24] | 오프라인 후보 구간/전환시간 추정 후 온라인 인과 필터 별도 검증 | fab 현장 보편 정확도 not found |
| RNN/LSTM | 국내 실제 설비 전력 사례 [S13–S14] | 규칙/FSM 기준선이 혼동하는 장비에서 추가 비교. 정격/장비군 조건 입력 | 위 표의 범위만 유효 |

참고로 E167/E175 호환 상용 반도체 설비에서 전력만으로 off/idle/full/ramp-up을 분류한 HMM, HSMM, 변화점 각각의 공개 대규모 독립 정확도: not found. 해당 표준이 특정 알고리즘을 요구한다는 근거도 not found. 기존 일반 조사에 포함된 반도체 실제 장비 논문 Ren & Li, 2022, Journal of Manufacturing Systems, https://doi.org/10.1016/j.jmsy.2021.11.010 은 정황 센서와 구성품 상태 분리의 직접적인 선행 근거이지만 전체 상태 정확도는 공개 확인되지 않아 이번 표에서 새 수치를 제시하지 않았다.

## 4. 전환·스파이크·체류시간: 표준 및 제어 제품의 실제 운용

IEC 62682:2022(Edition 2)는 공정 산업 알람 관리이며 연속·배치·이산 공정에도 적용할 수 있다. 운전 상태 분류 알고리즘 자체의 표준은 아니다. 상태 전환 판정과 알람 통지에는 같은 디바운스 개념을 응용할 수 있다. [S25]

Ignition 8.1 매뉴얼은 deadband를 절대값 또는 공학 단위 span의 백분율로 설정하며, 활성 지연과 해제 지연을 각각 제공한다. 예시에서 범위 50–70, deadband 2이면 활성화 범위를 나간 후 48 미만 또는 72 초과에서 해제된다. 이는 제품 설명을 위한 예시이지 공장 전력의 권장 2kW 값이 아니다. Rockwell FactoryTalk Services Platform 매뉴얼도 정상 복귀의 deadband와 최소 지속시간을 지원하며, 해당 기간의 알람 자료를 놓치지 않도록 검출 시점부터 수집하는 동작을 설명한다. [S22, S27]

### 4.1 AMS 실시간 판정 계약(제안)

장비 m에서 정상 안정 구간의 원시 전력 x_t(단위 kW), 인과적으로 필터링된 p_t, 상승 판정 경계 u, 하강 경계 l (u>l), 연속 판정 지속시간 D_up, D_down(s)을 둔다.

$$
p_t=\alpha x_t+(1-\alpha)p_{t-1},\qquad
\alpha=1-\exp(-\Delta t/T_f).
$$

$$
\hat e_t=
\begin{cases}
high,&p_j\ge u\ \text{for all observed }j\text{ during }D_{up},\\
low,&p_j\le l\ \text{for all observed }j\text{ during }D_{down},\\
\hat e_{t-1},&\text{otherwise}.
\end{cases}
$$

T_f는 필터 시간상수(s), Δt는 샘플 간격(s). 실제 불규칙 샘플에서는 시간 간격을 사용하고 결측 구간을 지속시간으로 인정하지 않는다. 규칙은 인접한 상태마다 다르게 설정 가능하며 다음 상태 후보, 최초 감지시각, 확정시각, 원시 신호를 별도로 남긴다. 전환 후보가 나온 시점에 즉시 anomaly evidence는 기록하되, 상태 확정 및 사용자 알람은 별도 절차로 처리한다. off 상태 전환이라고 치명적 신호까지 억제하면 안 된다. [S22, S25, S27]

기울기 판정:

$$
v_t=\frac{p_t-p_{t-h}}{t-t_{h}},\quad
\text{ramp-up if }v_t>r^+,\quad
\text{ramp-down if }v_t<-r^- .
$$

여기서 t_h는 t보다 h개 샘플 전의 실제 시각(초), r+, r-는 kW/s 단위이며 둘 다 양수. 기울기만으로 고장과 정상 ramp를 구별할 수 없으므로 허용 전이 순서, 명령 이벤트 및 레시피 문맥을 교차 확인한다. 매끄럽게 필터링된 계열에서만 기울기를 평가하되 원시 신호의 급변도 따로 보존한다. 변화점의 평균 및 slope 기능에 대한 근거 [S24], 단계별 공정의 안정성/기울기 특성 활용 근거 [S11]. 특정 r± 표준값: not found.

### 4.2 계측 시간 스케일에서 교정값을 얻는 절차

고정 5% hysteresis, 고정 10초 dwell은 채택하지 않는다. 다음은 엔지니어가 자체 데이터를 이용해 근거를 남기는 AMS 제안이다.

1. PLC/GEM 이벤트 또는 시뮬레이터의 실제 상태로 정상 안정 구간과 실제 전환 구간을 구분한다. 시뮬레이터 정답은 개발 및 검증의 별도 관측 채널이고, 운영 모델 입력으로 넣을 때는 현장에서도 동일한 정보가 가능한지를 기록한다. 정상/고장 섞인 구간에 정상 baseline을 맞추지 않는다. [S1, S3, S28]
2. 안정 구간에서 전력 잔차의 분위수, MAD 및 자동상관(ACF)을 계산한다. 표준 계측 환경 및 활동을 기록한다. [S4, S29]
3. 상태별 정상 지속시간 D의 경험적 분포와 알려진 오버슈트·스파이크 길이 B의 분포를 추정한다. 전환 후 목표 구간에 진입하여 유지되기까지 정착시간 T_settle도 상태 쌍별로 저장한다. 준비 완료 신호는 단순 전력 안정과 별도로 기록한다. [S6, S10, S22]
4. 후보 필터/밴드/지연값을 서로 다른 run/recipe/seed에서 비교한다. 과거 파형 전체를 사용하는 오프라인 변화점의 결과를 온라인 성능으로 보고하지 않는다. [S24, S28]
5. 감지 지연과 놓친 짧은 고장 이벤트, 거짓 전환, false alarm, 상태 coverage를 함께 최적화한다. [S22, S25, S27]

수식화:

$$
\hat \rho_k(\ell)=
\frac{\sum_{t=1}^{n-\ell}(r_t-\bar r)(r_{t+\ell}-\bar r)}{\sum_{t=1}^{n}(r_t-\bar r)^2}
$$

r_t는 안정 상태 k의 전력 잔차(kW), n은 그 구간의 등간격 샘플 수, ℓ은 lag(샘플). ACF가 처음 충분히 감소하는 시차를 후보 T_corr=ℓΔt(s)로 얻을 수 있다. 주기성이 있거나 ACF가 잘 감소하지 않는 경우 레시피/사이클 정보를 우선 사용한다. NIST ACF 공식과 등간격 가정 [S29]. 임계치의 보편 값은 not found.

인접 상태 A,B의 분포 분리가 충분하다면 후보 u=Q_{1-ε}(p|A), l=Q_{ε}(p|B) 사이에 간격을 설계한다. 단, A가 저전력이고 B가 고전력일 때 A 상위 분위수가 B 하위 분위수보다 작으면 그 사이에서 l<u인 두 경계를 선택한다. 즉 분위수를 그대로 u,l에 대입하는 규칙이 아니다. 분포가 겹치면 hysteresis로 분류 정확도를 보장할 수 없고 추가 신호 또는 unknown이 필요하다. 계측 오차, 안정 상태 노이즈와 기대 전력차 모두를 고려한다.

지연 후보 D_up,D_down은 다음과 같은 제약으로 탐색할 수 있다.

$$
Q_{1-\epsilon_B}(B) < D_{\rm confirm}\le Q_{\epsilon_D}(D),\quad
T_f+D_{\rm confirm}+T_{\rm compute}\le T_{\rm response}.
$$

B는 정상 스파이크 길이(s), D는 유효한 정상 상태 체류시간(s), ε_B와 ε_D는 허용 오판 확률을 결정하는 후보값, T_compute는 처리 시간(s), T_response는 해당 업무의 허용 응답시간(s)이다. 이 제약은 대략적인 지연 예산용이며 실제 필터 교차 지연은 파형에 따라 달라 직접 측정한다. feasible 해가 없으면 지연을 더 크게 설정하는 대신 별도 전환 검출 또는 측정 주기/센서 변경을 검토한다. IEC/벤더가 제공하는 alarm delay 개념을 신호 자체 시간척도에 연결한 설계안이지 해당 표준이 제시한 공식은 아니다. [S22, S25, S29]

$$
J(\eta)=c_F N_{\rm false\ transitions}+c_M N_{\rm missed}+c_D\sum_e d_e+c_U T_{\rm unknown}
$$

η는 모든 교정 파라미터, N은 사건 단위 개수, d_e는 정답 전환부터 확정까지의 비음수 지연(s), T_unknown은 미판정 총시간(s). 각 c는 건수 또는 시간당 비용이며 AMS 판정 계약에서 사전 정의한다. 보편 c값, 최적 샘플 주기, 최소 체류시간, 표준 ramp rate: not found.

### 4.3 짧은 이벤트를 놓치지 않기 위한 두 시간축

운전 문맥은 안정성 중시, 고장/충격 이벤트는 원시 또는 짧은 창의 별도 채널로 유지한다. 온/오프 지연으로 고장 증거를 필터링해 없애지 않는다. 긴 시간 평균 P만 저장하면 한 샘플보다 짧은 이벤트의 시간 위치와 최대값이 손실될 수 있으므로 원시 min/max/mean/energy 또는 이벤트 로그를 남긴다. 이는 수학적인 집계 손실 및 실무 지연 처리 [S22, S27]에 근거한 제안이다.

운영 게임의 시간 tick 길이는 본 F05 질문에서 확정하지 않았으므로 물류 프로젝트의 30초 tick을 그대로 사용하지 않는다. AMS 샘플링 간격과 시뮬레이터 논리 시간, 현실 센서 시간 및 decision wall time을 분리한다.

## 5. 현장에서 사용하는 상태·레시피별 모델

### 5.1 Fab FDC: 전력 모드보다 레시피 단계가 먼저인 경우

PDF Solutions Jacky Tseng(2026)의 기술 설명에 따르면 기존 FDC는 공정 엔지니어가 정의한 레시피 단계 내 시간 구간별 센서 평균, 최대/최소, 표준편차, 기울기, 안정도 등을 사용하고 이를 정상 기준선/관리한계와 비교한다. 경보 이후 wafer flag, 엔지니어 통지 또는 chamber hold 같은 대응이 가능하다. [S11] SEMI E157은 단계 이벤트와 관련 추적 데이터 문맥을 표준화하므로 이 구조의 계측 계약으로 쓰기 적합하다. [S3]

예를 들어(AMS 제안), 식각기에서 RF ramp 구간은 상승 기울기와 목표 도달시간, 안정 구간은 반사전력·압력 변동, 종료 구간은 감쇠·잔류시간을 점검한다. 이는 특정 상용 장비의 실제 관리한계나 물리 레시피를 제공하는 것이 아니다. 전력은 낮지만 가스·압력 이상이 있는 경우에도 상태 정상으로 면책하지 않는다.

$$
\bar x_{m,k,r,s,j}=\frac1N\sum_{t\in W_{k,r,s}}x_{m,j,t},\quad
s_x=\sqrt{\frac{\sum_t(x_t-\bar x)^2}{N-1}}
$$

m 설비, k 운전 상태, r 레시피, s 단계, j 센서, W는 해당 구간, N은 유효 관측 개수이다. 평균과 표준편차는 센서 단위, 기울기는 센서 단위/s. 같은 m,k,r,s에서 정상 기준 데이터를 확보하고 N<2이면 s_x 미산출로 처리한다. [S11, S3, S28]

Sartorius SIMCA-online는 공정 모델을 배포하여 실시간 다변량 관리도를 평가한다. 2024-09-05 Technical Guide §5에서 연속 공정의 execution interval과 조건 태그에 따라 예측을 실행하고, 배치 모델의 단계별 evolution model 및 batch-level model을 구분한다. 제품 문서가 확인하는 것은 모델 선택과 실행 조건의 분리이다. 모든 장비마다 독립 PCA를 학습하거나 계층 베이지안 모델을 자동 선택한다는 주장: not found. 공급사 소개에는 서로 다른 processing mode에 따른 모델 전환 기능도 있다. [S30]

### 5.2 상태별 관리한계와 공유 분산

Minitab 제품 매뉴얼은 관리도 전체에 단일 평균/표준편차를 쓰거나 stage마다 다른 값으로 설정할 수 있도록 한다. 또한 pooled within variance 추정을 제공한다. Stage는 반드시 순간적인 운전 모드라는 뜻은 아니지만, 평균은 나누고 분산은 공유하는 등의 실무적인 중간 구조가 구현 가능함을 보여준다. [S31]

정상 상태별 평균은 분리하되 변동성의 동질성이 검증되면 분산을 합친다.

$$
s_p^2=\frac{\sum_{k=1}^K(n_k-1)s_k^2}{\sum_{k=1}^K(n_k-1)},\qquad
L_k=\mu_k-c\,s_p,\quad U_k=\mu_k+c\,s_p .
$$

n_k는 독립적인 관측 또는 적절히 구성된 합리적 부분군의 수, s_k는 같은 단위의 표본 표준편차, c는 선택한 관리계수. 서로 다른 단위의 센서들을 직접 풀링하지 않는다. 일반 Shewhart 형태의 3σ(정규 독립 관측에서 양측 확률 약 0.0027)는 출발점일 수 있으나, 상관이 강한 시계열·비정규 분포·상태 경계·동시 다중검정에서 실제 오경보율과 동일하지 않다. 표준편차와 관리한계의 출발점은 NIST/SEMATECH 핸드북과 Minitab [S28, S31]; AMS에서는 경험적 정상 잔차 분위수 및 사건 단위 false alarm 기준으로 재교정한다.

PCA의 공유 로딩 U와 상태별 중심·스케일을 가진 후보:

$$
r_t=D_k^{-1}(x_t-\mu_k),\quad a_t=U^\top r_t,\quad
Q_t=\|r_t-Ua_t\|_2^2,\quad T^2_t=a_t^\top\Lambda_k^{-1}a_t .
$$

x는 센서 벡터, D_k는 상태별 양의 스케일 대각행렬, r은 무차원 표준화 잔차, U는 열 직교인 공유 로딩, Λ_k는 score covariance(축별 분산이 대각이면 대각행렬). Q와 T²는 무차원 통계량. 작은 고유값/분산 0에는 정규화 또는 특징 제외를 적용하고, 상태별 경험적 한계를 독립 검증한다. 벤더의 다변량 모델 실행 [S30] 및 SPC [S28]가 이 설계의 적용 근거이며 구체적인 공유 U는 제안이다. 기여도는 조사 우선순위이지 자동으로 물리적 원인을 증명하지 않는다.

## 6. 데이터가 얇은 상태: 무엇을 공유하고 무엇을 따로 학습할지

### 6.1 세 수준을 동시에 검증

| 파라미터 | 초기 추천(제안) | 분리 조건 |
|---|---|---|
| 측정 단위, 센서 의미, 상태 사전 | 장비군 공유 | 계측 경계/물리 단위 변경 시 별도 스키마 |
| 상태별 전력 중심/정착시간 | 장비별 또는 동일 장비군 내 부분 풀링 | 정격·제어·레시피별 차이가 실제로 큰 경우 |
| 센서 대표성/PCA 로딩 | 공유 로딩 + 상태별 중심·스케일 | held-out 사건에서 공통 공간이 고장 신호를 놓칠 경우 |
| 상태별 관리한계 | 공유 분산 또는 축소 분산 + 상태별 위치 | 분산 이질성·false alarm 열화가 확인된 경우 |
| 순위/원인 점수 | 공통 특성 + 상태별 보정 | 상태별 원인 구조가 다르고 검증 자료 충분 |
| 제어 레버 및 경제 모델 | 물리·권한·작업 계약에서 공유 가능한 부분만 공유 | 레버 효력·제약이 상태에 따라 달라지는 경우 |

구현 가능한 산업 통계 기능의 근거: [S28, S30, S31, S32]. 부분 풀링은 기존 F05의 일반 학술 근거에 의존하되 아래에는 재현 가능한 수학적 조건을 직접 유도한다.

예를 들어 장비군의 상태 k에서 추정한 정규분포 평균을 전력 kW로 둘 때,

$$
y_{ki}\sim N(\mu_k,\sigma^2),\qquad \mu_k\sim N(\mu_0,\tau^2),
$$

$$
\hat\mu_k=w_k\bar y_k+(1-w_k)\mu_0,\quad
w_k=\frac{n_k\tau^2}{n_k\tau^2+\sigma^2}.
$$

σ²는 상태 내 분산(kW²), τ²는 상태 간 평균의 분산(kW²), n_k는 독립 관측 수이다. 이 수식은 σ²,τ²,μ0가 알려진 정규 모형에서의 posterior mean으로 직접 유도 가능하다. 자기상관 때문에 실제 n을 과대 계산하지 않고 독립 episode 또는 batch 단위로 불확실성을 추정한다. 두 상태 간 물리 의미와 분포가 공유 가능하다는 가정이 필요한 만큼, off와 process의 에너지 중심을 무조건 하나의 정규분포로 수축시키지 않는다. MathWorks fitlme는 고정효과와 그룹별 임의효과 구현을 제공한다. 반도체 FDC의 이 정확한 계층 구현을 사용하는 상용 사례/벤더 내부 파라미터: not found. [S32]

다중 과제 학습을 선택한다면:

$$
h=f_\theta(x,c),\quad \hat y_k=g_{\phi_0+\delta_k}(h),\quad
\min_{\theta,\phi_0,\delta}\sum_k \omega_k \frac1{n_k}\sum_i \ell(y_{ki},\hat y_{ki})+\lambda\sum_k\|\delta_k\|^2.
$$

θ는 공유 표현, φ0는 공유 head, δk는 상태별 보정, ωk는 상태/업무별 중요도, λ는 축소 강도. 손실과 가중치는 사전 계약에 맞추고 검증으로 선택한다. 상태별 독립 head가 충분한 경우에만 복잡도를 올린다. mixture-of-experts 형태는 posterior γ를 사용해 예측값을 혼합할 수 있으나, 안전 한계 및 물리적 제한은 혼합 평균이 아니라 개별 가능 상태에도 적용한다. 일반적인 연구 근거는 기존 F05, 산업 적용 동기는 [S13–S14, S30, S32, S34]이며 이 식은 직접 설계한 후보이다.

### 6.2 언제 pooled가 더 좋은가: 편향-분산의 수치적 판정

상태 k의 독립 추정 평균의 오차는 정상 iid 관측, 공통 분산 σ², 고정 참 평균, 알려진 상태 조건에서

$$
R_{\rm local,k}=E[(\bar y_k-\mu_k)^2]=\sigma^2/n_k.
$$

전체 N=Σn_k 표본을 모아 공통 평균으로 추정하면

$$
R_{\rm pool,k}=\sigma^2/N+(\mu_\star-\mu_k)^2,\qquad
\mu_\star=\sum_j n_j\mu_j/N.
$$

따라서

$$
(\mu_\star-\mu_k)^2<\sigma^2(1/n_k-1/N)
$$

이면 이 단순한 평균 추정 문제에서 pooling의 MSE가 더 작다. 양변 단위는 kW²(대상 y가 kW일 때). 이는 위 가정에서 분산+편향 제곱으로 직접 유도한 분석이지 산업 현장의 보편 cut-off가 아니다. 분류, 비선형 모형, 비동질 분산, 높은 자기상관, 계측 오차에서는 그대로 적용할 수 없다. 이 식의 의미는 thin state일수록 개별 파라미터의 분산 비용이 커지고 상태 간 차이가 충분히 커질 때만 완전 분리의 이익이 있다는 것이다.

실제 제조 전력 사례에서 통합 학습 98.21%와 개별 평균 95.66%가 보고되었지만 독립 연구 간 비교이며 동일 시험셋에서 pooling이 원인임을 입증하지 못한다. [S14] 반대로 단순 평균 모델과 신경망의 순위가 산업 데이터셋·장비에 따라 바뀌는 NILM 비교가 있다. [S16] 다만 이는 모델 선택의 경고이지 상태별 PCA partial pooling의 직접 실험은 아니다.

**반도체 12단계 AMS의 모든 상태에서 pooled/local/hierarchical 세 모델을 같은 held-out 제조 데이터로 직접 대조하여 이기는 최소 표본수를 제시한 산업 표준/벤더 연구: not found.** 상태별 공통 최소 웨이퍼 수, 공통 최소 tick 수, 공유 파라미터 비율도 not found.

제안 판정: 동일한 전체 episode/lot/seed를 평가에 사용하고 A(완전 pooled), B(상태별 독립), C(부분 pooled)를 비교한다. 특히 평가 자료의 클래스 비율을 운전 실제 비율로 집계한 결과와 클래스 균형 결과를 모두 제시한다. 모델이 복잡한데 개선 불확실성이 크면 현행 또는 더 단순한 모델을 유지한다. 사용자가 요구한 절대 점수보다 이미 활성화된 기준과의 차이를 판단한다.

## 7. 오프라인 시뮬레이션 사전학습의 실제 제품 사례와 한계

MathWorks Predictive Maintenance Toolbox는 generateSimulationEnsemble을 통해 물리 모델의 파라미터를 변화시켜 run별 로그를 저장하는 기능을 제공한다. 공식 Using Simulink to Generate Fault Data 예제는 변속기 모형의 센서 drift, 축 wear, gear-tooth fault 및 정상 데이터를 생성하고 특징 추출·분류까지 연결한다. 이 예제는 기계 모델에서 합성 데이터를 만들 수 있음을 보여주는 실행 예이며 반도체 현장 진단의 성능 증거는 아니다. [S33]

TAKT의 적용 절차(제안):

| 단계 | 데이터/처리 | 산출물과 금지사항 |
|---|---|---|
| A. 정상 앙상블 | 여러 recipe, 운전 부하, 환경 및 장비군 파라미터 조합; 측정 noise, missingness도 변화 | 상태별 정상 분포와 전환 분포. 고장 데이터와 정상 기준을 섞지 않음 |
| B. 고장 앙상블 | 마모·소모품·레시피 오류·환경·사람·사건·차량 등 제공된 고장 분류로 주입 | 원인 및 영향 경로 레이블, 실제 물리 모델 및 버전 |
| C. 공유 학습 | 훈련용 run으로 특징/상태 판정/공유 모델 적합 | 정답 상태는 감독 레이블용; 사용할 수 없는 내부 정보를 추론 입력으로 누출하지 않음 |
| D. 상태별 보정 | 각 상태의 별도 run, 부족 상태는 공통 모델 prior/regularizer | 상태별 모델의 표본수, 독립 episode 수, 보정 강도 |
| E. 실제 설비 교정 | 가능한 실제 전력+PLC/FDC 이벤트로 재보정 | sim-only / calibrated / validated 등 증거 등급 |
| F. 검증/배포 | 사전 고정한 holdout, 현행 AMS와 동시 평가 | 동일 평가자료를 튜닝과 최종 승인에 중복 사용하지 않음 |

실제 반도체 제조 데이터의 직접 전이학습 근거: Jaewoong Shim, Sungzoon Cho, Euiseok Kum, Suho Jeong(2021), Computers & Industrial Engineering 161:107632. 한국 제조사의 특정 식각 공정에서 서로 다른 레시피 두 종류(778개, 1,546개 웨이퍼, 센서 간격 0.1초, 공정 내부 25단계)를 사용했다. 레시피가 변경되고 검사 레이블이 아직 없을 때 비지도 domain adaptation을 적용하고, 일부 신규 레시피 웨이퍼 검사 결과가 도착하면 준지도 적응을 적용했다. 저자는 성능 저하 완화와 회복을 보고한다. 공개 확인 범위에서 동일 split의 상세 성능 개선 수치와 보편 최소 레이블 수: not found. [S34] 이는 현장 recipe adaptation 사례이며 합성→실제의 완전 전이가 보장된다는 뜻은 아니다.

AMS에서는 동결한 시뮬레이션 사전모형을 prior 또는 초기값으로 쓰고, 상태별 신뢰도가 부족하면 자동 제어 승인을 보류한다. 합성 데이터의 정상 envelope가 실제 설비의 환경·센서·장비 변동을 충분히 포함하는지는 실제 자료로만 확인할 수 있다. 합성 프리트레인으로 실제 Fab 고장 81개를 해결할 수 있다는 수치: not found.

## 8. 재학습: 센서 추가와 운전 상태 구성비 변화는 다른 사건

산업용 ML 운영 문서에서 실제로 제공하는 기능: Microsoft Azure ML은 입력 데이터 변화, 예측 변화, 데이터 품질 및 (제공 상태에 따라) 실제 레이블 기반 성능/특징 기여도 모니터링, 사용자 지정 임계치 알림과 Event Grid 연계를 설명한다. AWS Lookout for Equipment 문서는 주기적 재학습으로 새로운 모델 버전을 만들며, 수동 또는 관리형 활성화 방식을 제공한다. 이전에 레이블이 있고 신규 데이터에는 레이블이 없으면 이전 모델을 유지하는 사례도 명시한다. 이것은 구현 문서의 내용이며 2026년 특정 계정의 신규 서비스 가입 가능 여부를 검증한 것은 아니다. [S35, S36]

MLOps 규칙(제안):

| 트리거 | 감지 | 첫 대응 | 재학습/승격 조건 |
|---|---|---|---|
| 센서 추가/삭제, 단위·주기 변경 | schema hash, 센서 의미/위치 변화 | 호환성 확인; 기존 경로 유지 | 해당 feature extractor/PCA/모형과 하위 산출물의 의존성 재검증 |
| 데이터 결측·지연·계측 이상 | quality, missing/stale rate, 원천 시각 정렬 | 센서/통신 점검; 상태 unknown 허용 | 센서 결함을 정상 상태 학습에 반영하지 않음 |
| 상태 비율 변화 | 상태 점유율·전이 빈도·체류시간 | 공장 운영 조건 확인 | 조건부 모델 성능/분포까지 달라질 때만 업데이트 |
| 알려진 새 recipe/부하 범위 | recipe hash, setpoint context | 기존 기준의 적용 가능성 확인, shadow 평가 | 새 문맥 레이블 또는 승인된 실제 결과로 보정 |
| 상태 내부 신호 drift | 정상 확인 구간 잔차 분포 변화 | 공정 변화·장비 마모·센서 drift 구별 | 고장·정비 처리 후 새 정상으로 승인된 자료 사용 |
| 상태 정확도·순위·원인 판정 악화 | 검증 레이블 및 현장 피드백 | 근거 분석, 기존 모델 rollback 가능 | 새로운 모델이 승인용 비교에서 기준보다 개선 |
| 레버 사라짐/승인 상태 변경 | feasible action coverage | 레버 계약 재확인 | 상태 분류 재학습이 아니라 제어 가능성/원인 매핑 수정 우선 |

상태 구성비와 상태 내부 drift를 분리하는 수식:

$$
\hat \pi_{k,W}=\frac{\sum_{t\in W} \gamma_{k,t}\Delta t}{\sum_{t\in W}\Delta t},\quad
D_{TV}=\frac12\sum_k|\hat\pi_{k,W}-\pi_{k,ref}|.
$$

γ는 온라인의 상태 확률(unknown 포함 총합 1), W는 평가 창, Δt는 유효 계측 시간(s), π는 점유율(무차원), D_TV는 [0,1]. 결측 시간 비율은 별도 집계하고 unknown을 몰래 제외해 분모를 변화시키지 않는다.

$$
P_W(X)=\sum_k\pi_{k,W}P_W(X|k)
$$

상태 비율만 변해도 주변 분포 P_W(X)는 달라진다. 따라서 상태별 조건부 잔차, 변화점 빈도, 상태별 레이블 정확도와 조치 성과를 별개로 감시한다. 조건부 drift 후보 지표는 NIST 통계 및 Azure ML의 KS/Jensen-Shannon distance 등의 실무 구현을 참고할 수 있다. 임계값과 모니터링 주기는 실제 독립 관측 수 및 false retraining 비용에 따라 검증한다. [S29, S35]

Azure ML 문서의 숫자 예시를 실제 공장의 보편 경계로 복사하지 않는다. 신규 센서 추가 시 기존 모형이 여전히 원래 스키마로 운용 가능할 수 있으므로, 신규 모형과 기존 모형을 병렬 비교하고 새 센서가 성능 개선에 필요한 경우에만 기존 모형을 교체한다. 범용 자동 재학습 drift threshold, retrain 주기 및 새 센서 수 기준: not found.

배포 원장은 model_version, train_data_hash, feature_schema_hash, state_dictionary_version, recipe_version, source_domain, train/validation/test run ids, labels_available, metrics_by_state, promotion_decision, previous_version을 보존한다. 이 감사 구조는 [S35, S36]의 버전/모니터링 관행을 AMS에 구현하기 위한 제안이다.

## 9. TAKT의 12단계 공정에 적용할 구체적 설계

다음은 장비 벤더의 공정별 실측 전력 특성을 인용한 표가 아니라, SEMI E116/E157 및 실제 FDC 관행을 바탕으로 한 **계측/문맥 설계 초안**이다. 개별 장비의 정격·recipe·공정 센서는 실제 도입 시 확인해야 한다. [S1, S3, S4, S11]

| 대상 공정 | 전력과 함께 연결할 문맥 후보 | 분리해야 하는 정상/전환 예 |
|---|---|---|
| clean | bath/wafer ID, 공정 단계, pump/valve 및 가능한 유량·온도 | 대기 순환, 실제 세정, rinse/건조, 준비 |
| resist coat | wafer ID, dispense/회전 단계, 가능한 spindle 명령 | standby, 가속, 도포, 감속 |
| DUV exposure | exposure job/wafer 및 stage/조명원 문맥 | warm-up, ready, 노광, stage 이동 |
| develop | recipe step, dispense 및 rinse 문맥 | 정지, 대기, 도포/현상/세정 전환 |
| plasma etch | chamber, recipe step, RF/압력/가스 계측 문맥 | pump-down, ignition/ramp, steady etch, 종료 |
| post-etch metrology | wafer ID, 측정 job | ready, 위치 조정, 측정, 대기 |
| dicing | spindle/feed 및 lot | 가속, 실제 절단, 무부하, 감속 |
| die attach | cycle/part, 가능한 heater 및 pick-place 동작 | warm-up, 대기, 부착 작업 |
| wire bonding | bond cycle, workpiece | standby, bonding, 위치 이동 |
| molding | recipe 단계 및 가능한 온도·압력 | 예열, 압착/경화, 냉각, 대기 |
| final electrical test | test program, lot/device, tester/handler | 접촉 준비, 검사, 핸들링 |
| mark & pack | job/pack cycle, transport/카운터 | ready, 실제 marking/packing, material waiting |

공통 주의: 높은 전력이 production을 뜻하지 않을 수 있고 정상적으로 공정하지 않을 때도 하위 유틸리티 전력은 소비될 수 있다. SEMI가 idle 및 절전 상태 관리의 협조 필요성을 설명하는 이유와 같은 맥락이다. [S10] 계측 항목의 제공 여부·정확한 상태별 전력 kW, ramp kW/s, warm-up 시간, step window는 장비별 공개 실측으로 확인하지 못했으므로 not found. 각 후보는 표준 adapter와 장비 사양에 따라 수정한다.

### 9.1 상태 선행 계층과 모델 경로

~~~
raw sensors + PLC/GEM/recipe events + clock + quality
    -> meter-boundary / feature-schema validation
    -> causal state inference (FSM baseline; HMM/HSMM challenger)
    -> energy state + production context + health evidence + quality
    -> episode boundary / dwell / uncertainty
    -> information-interval estimation by eligible regime
    -> shared feature transform + state-specific normalization
    -> pattern differentiation + representative sensors
    -> state-aware equipment ranking + independent raw anomaly evidence
    -> fishbone / probability tree with context and causal constraints
    -> feasible levers, no-op, unavailable-reason
    -> existing what-if evaluation + physical/economic verdict
    -> paired outcome ledger + shadow/retraining gate
~~~

가동 상태 모형에서 fault 라벨이 도출되는 것이 아니라 별도 고장 증거가 들어온다. unknown에서는 정상 모델의 업데이트를 금지하고, 사용 가능한 pooled detector 또는 보수적 원인 추정으로 fallback한다. 너무 큰 지연이나 낮은 신뢰도 때문에 후보 평가가 불가능해진 경우에도 abstention 이유를 기록한다. 이 구조는 E116/E157, OPC UA, FDC 실무와 모델 감시 구현의 결합 제안이다. [S1, S3, S5, S11, S35]

명시적 시간 상태 모형의 최소 정의:

$$
a_{ij}=P(z_t=j|z_{t-1}=i),\qquad
d_j(\tau)=P(D=\tau|z=j),\qquad
\gamma_{j,t}=P(z_t=j|x_{1:t},c_{1:t}).
$$

a는 전이 확률, d는 HSMM의 상태 체류시간 질량함수(샘플/시간 bin), γ는 온라인 필터 확률, x는 전력 및 다른 계측, c는 사용할 수 있는 문맥. 오프라인 smoother는 x_{1:T}를 사용하므로 온라인 필터와 성능을 따로 기록한다. HMM 학습 도구 [S23], 공장 NILM의 FHMM 실증 [S15–S16], HSMM은 기존 F05 일반 조사에서 다룬 근거이며 Fab 벤더 구현 채택률은 not found.

### 9.2 생산 현장의 원인 추적과 레버 추천 연결

Sartorius의 기여도 시각화 및 PDF Solutions의 FDC는 의심 변수를 추려 조사하는 구조를 지원한다. 그러나 높은 기여도나 상관을 물리 원인 또는 조치 성공의 증명으로 사용하지 않는다. [S11, S30]

추천 설비/원인 i의 점수를 예로 들면

$$
s_i=\sum_k\gamma_k s_{ik}^{conditional}+\lambda_{raw}s_i^{raw}+\lambda_c s_i^{context}
$$

각 s는 비교 가능한 무차원 척도로 검증·교정한 점수, λ는 검증으로 선택할 가중치이다. 원시 급변 증거를 유지하며 각 항의 근거 센서/단계 및 기여도를 기록한다. 상태별 증거가 부족하면 공통 score를 사용한다. 실제 순위가 확률로 교정되지 않았다면 probability tree에 바로 확률로 넣지 않는다. 물리 제어를 시도할 수 없는 레버는 feasibility 단계에서 제외하되 원인 설명 자체를 삭제하지 않는다. 이 식은 AMS 설계 가설이며 상용 벤더가 동일 가중식으로 동작한다는 근거: not found.

후속 물리 조치의 대상이 현재 실제로 조정 가능한지, 공정·정비 조건과 충돌하는지, 남은 고장 지속시간 안에 효과를 낼 수 있는지 따로 확인한다. 직접 정비 5/5, 전체 해결 0/81은 내부 결과이지 외부 벤더가 보장한 해결률이 아니다. 이미 정비 승인이 끝난 consumable 사례나 스스로 종료되는 사건에는 더 좋은 상태 분류기를 추가해도 자동으로 새로운 레버가 생기지 않는다.

## 10. 검증 계획: 모델 성능과 현장 사업 성과를 분리

실험안(AMS 설계, 신규 성과 수치는 아직 없음):

| 시험 팔 | 변경 내용 | 확인할 질문 |
|---|---|---|
| B0 | 현재 켜져 있는 AMS | 실사용 기준 |
| B1 | 상태 사전+전력 FSM+전환 디바운스, 이후 기존 분석 | 상태 판정만으로 설비 순위 개선? |
| B2 | B1 + pooled representation, 상태별 평균/관리한계 | 작은 변경으로 상태별 정상화 효과? |
| B3 | B1 + 상태별 독립 모델 | 완전 분리의 이점/희귀 상태 열화? |
| B4 | B1 + partial pooling, 공유 표현과 수축 | B2/B3보다 안정적인가? |
| B5 | B4 + 확률적 HMM/HSMM 또는 RNN challenger | 상태 분류 복잡도가 실제 진단 개선으로 이어지는가? |
| Oracle | simulator 상태 정답 사용(진단용만) | 상태 추정의 최대 잠재 효과 및 남은 장애물은 무엇인가? |

정상 상태와 고장 상태가 포함된 전체 run/seed/lot/설비를 단위로 분리한다. 서로 겹치는 슬라이딩 창을 임의 분할하지 않고, 상태 label의 provenance, 클래스별 support 및 무판정 비율을 공개한다. 모델 튜닝과 최종 판정 자료는 분리하며, 여러 운전 상태가 연속 출현하는 평가를 유지한다. 이는 [S28, S34–S36]의 기준선과 실제 모델 변경 비교 관행에 대응하는 설계다.

측정량:

$$
Coverage=\frac{T_{\rm classified}}{T_{\rm eligible}},\qquad
FA=\frac{N_{\rm false\ alarm\ events}}{T_{\rm healthy}\,[h]} .
$$

coverage는 시간 비율, FA는 정상 관측시간당 오경보 사건 수(건/h). 정확도는 전체 및 판정된 부분집합을 별도로 보고하여 abstain으로 좋은 숫자를 만드는 것을 방지한다. 또한 state transition F1(사전에 정한 허용 시간 안의 일대일 이벤트 매칭), detection latency(s), 각 단계의 confusion matrix, dwell-time 오차를 기록한다. 허용 시간의 표준 범용 수치: not found.

$$
Top1=\frac1{N_{\rm equip}}\sum_e I(\operatorname{rank}_e(m^*)=1),\quad
MRR=\frac1{N_{\rm equip}}\sum_e\frac1{\operatorname{rank}_e(m^*)}.
$$

e는 독립 평가 가능한 고장 사건 또는 사전 명시된 pinned moment, m*는 정답 설비, N_equip은 동일 분모(누락 설비는 reciprocal rank=0). 여러 정답 설비의 채점 규칙은 기존과 동일하게 유지하고 별도 결과로 보고한다. 다음 단계인 원인 hit, 레버 연결, 실행 가능 레버, 물리 해결, 경제 해결을 각각의 분모와 함께 보고한다.

paired 차이:

$$
\Delta=\frac1N\sum_{e=1}^N\big[I_{\rm new}(e)-I_{\rm baseline}(e)\big].
$$

같은 사건/seed의 paired outcomes로 계산하고, 여러 순간을 동일 사건에서 뽑는 경우 그 사건 단위로 묶어 신뢰구간을 산출한다. 사전 등록한 오경보·지연·계산시간 가드레일을 만족하는 후보에서만 승격한다. 현행 top-1 16/92와 14/71을 서로 다른 분모로 유지한다. 독립 공개 검증을 통한 본 프로젝트의 예상 top-1 증가량: not found.

시간 예산 계약:

$$
T_{\rm inference}+T_{\rm rank}+T_{\rm candidate\ generation}+T_{\rm whatif}+T_{\rm verdict}\le120\ {\rm s}.
$$

제공된 79초 단일 what-if가 예산에 포함된다고 가정하면 나머지 단계에 사용할 수 있는 명목 시간은 41초이다(실제 오버헤드는 여기서 추가 차감). 2개 what-if를 단순 직렬 실행하면 명목 158초이므로 현재 120초 예산을 초과한다. 따라서 상태 계층은 후보 생성의 앞단에 놓고 반드시 전체 wall-clock을 측정한다. 기존의 한 후보 제약을 해결했다는 성과는 아직 없음. 특정 top-5 설비를 하드코딩하는 대신 분석 결과와 feasibility 및 계산 예산에 따라 평가 후보를 선택한다. 이 수치는 내부 입력의 산술적 귀결이며 외부 산업 표준이 아니다.

## 11. 확인된 것과 남은 공백

| 분류 | 판정 |
|---|---|
| 확립 | 에너지 측정 경계 및 문맥 기록(ISO 14955-2), 설비/모듈 상태 및 작업 불가 이유(SEMI E116), 레시피 단계 문맥(E157), 활동/운전 모드 분리(OPC UA), 공정 알람 관리(IEC 62682). [S1, S3–S6, S25] |
| 조건부 실증 | 국내 전력 상태 분류, 실제 사출성형, 산업 NILM에서 해당 조건별 수치가 보고됨. [S12–S19] |
| 벤더 구현 | 단계별 모델 실행, 전체/단계별 관리한계, 합성 데이터 앙상블, 드리프트 경보/버전 재학습 기능. [S30–S36] |
| 아직 미확립 | 상태마다 반드시 독립 모델이 우수하다는 주장; 특정 정격 비율과 dwell/ROC 값; simulator pretraining의 실제 fab 해결률 보장. |
| not found | E167/E175 공통 분류 정확도, fab HSMM 상용 채택률, 다중 상태 partial pooling의 공통 최소 표본수, 새 센서 추가의 보편 자동 재학습 임계값, 12단계 전력/고장/레버 공개 일체형 데이터, 실제 상태 개선의 AMS end-to-end 증가치. |
| 검토 범위 제한 | 일부 유료 표준은 공개 설명과 공개 미리보기만 검토했다. 일부 논문(예: 사출성형)은 공개 초록 기준이고, 실제 식각 논문은 대학 원문 메타데이터/저자 초록과 출판사 검색 노출 본문으로 확인했다(출판사 직접 열기 제한). Sartorius PDF는 텍스트 원문 열람이 가능했으나 페이지 이미지 재확인은 실패했다. 직접 설비 실험·소프트웨어 설치·벤더 교정·통합 데이터 재분석은 수행하지 않았다. |

VDA, VDI, ASTM, SAE에 대해서도 질문에 해당하는 반도체 전력 4상태 분류/전환 임계치 및 상태별 계층 모델을 명시하는 직접 기준을 이번 조사에서 확인하지 못했다(not found). 관련성이 명확한 SEMI, ISO, IEC, OPC UA와 실제 산업 소프트웨어에 집중했다. 이 표준들의 현장 준수율이나 제품별 설치 비율도 not found.

## 12. 출처 원장

모든 URL은 확인한 공개 표준, 원 연구 또는 벤더 문서이다. 동일 문서의 설명과 보고 수치는 해당 조건에서만 해석한다. 문서에 날짜가 없을 경우 열람일은 2026-11-29이며 발행년은 임의로 만들지 않았다.

- [S1] SEMI, E116-0726, Specification for Equipment Performance Tracking, 공식 표준 공개 초록(2026판). https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking
- [S2] SEMI, E10 Specification for Equipment Reliability, Availability and Maintainability, 공식 설명. https://www.semi.org/en/Standards/CTR_031244
- [S3] SEMI, E157, Specification for Module and Substrate Process Tracking, 공식 공개 초록. https://store-dev2.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; SEMI Information and Control 표준 목록 https://www.semi.org/en/products-services/standards/information_and_control
- [S4] ISO, ISO 14955-2:2018, 공식 설명 https://www.iso.org/standard/66354.html ; 공개 미리보기 §4.1–4.4 https://standards.iteh.ai/catalog/standards/iso/817dada7-c139-44c7-af5e-6bdd7cd808eb/iso-14955-2-2018
- [S5] OPC Foundation, OPC 40001-1, OPC UA for Machinery – Part 1: Basic Building Blocks, v1.04.1, §12 https://reference.opcfoundation.org/specs/OPC-40001-1/12 ; §13.1 https://reference.opcfoundation.org/specs/OPC-40001-1/13.1
- [S6] OPC Foundation, OPC 40501-1, OPC UA for Machine Tools – Part 1: Machine Monitoring and Job Management, §8.3.9, §12.5. https://reference.opcfoundation.org/specs/OPC-40501-1/full
- [S7] ISO, ISO 50006:2023, Energy management systems — Evaluating energy performance using energy performance indicators and energy baselines. https://www.iso.org/standard/79367.html
- [S8] ISO, ISO 17359:2018, Condition monitoring and diagnostics of machines — General guidelines. https://www.iso.org/standard/71194.html
- [S9] ISO, ISO 13374-1:2003, Condition monitoring and diagnostics of machines — Data processing, communication and presentation — Part 1. https://www.iso.org/standard/21832.html
- [S10] SEMI, Being “Idle” to Make Money — How Powering Down Pays Off, 산업 설명. https://www.semi.org/en/blogs/technology-trends/semi-equipment-idle-mode-standard
- [S11] Jacky Tseng (2026-04-16), Analysis-Ready FDC in the Age of AI and Big-Data Semiconductor Manufacturing, PDF Solutions 공식 기술 블로그. https://www.pdf.com/analysis-ready-fdc-in-the-age-of-ai-and-big-data-semiconductor-manufacturing/
- [S12] Cao Vinh Le, Chee Khiang Pang, Oon Peen Gan, Xiang Min Chee, Dan Hong Zhang, Ming Luo, Hian Leng Chan, Frank L Lewis (2013; online 2012), Classification of energy consumption patterns for energy audit and machine scheduling in industrial manufacturing systems, Transactions of the Institute of Measurement and Control 35(5). https://doi.org/10.1177/0142331212460883 ; 초록 https://journals.sagepub.com/doi/10.1177/0142331212460883
- [S13] 박주훈·이충석 (2025), 순환신경망 기반 전력 데이터 분석을 활용한 제조설비 운영 상태 예측 사례 연구, Journal of The Korean Data Analysis Society 27(3):951–963. https://doi.org/10.37727/jkdas.2025.27.3.951 ; KCI https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003215092
- [S14] 이민정·허태욱 (2026), 전력 품질 데이터 기반 제조설비 운영 상태 분류에 관한 연구, 한국통신학회 2026 동계종합학술발표회 논문집, 231–232. https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE12738127 ; 공개 원문 https://d2j16w31g89z0j.cloudfront.net/site/2026w/abs/0820-JKTVZ.pdf
- [S15] Pedro Bandeira de Mello Martins (2020), Non-intrusive industrial load monitoring on a factory in Brazil, Universidade Federal do Rio de Janeiro, 학위논문. https://pantheon.ufrj.br/items/f63ecea4-8118-43f6-a04d-5d3781afc728 ; http://hdl.handle.net/11422/23207
- [S16] Florian Kalinke, Pawel Bielski, Snigdha Singh, Edouard Fouché, Klemens Böhm (2021), An Evaluation of NILM Approaches on Industrial Energy-Consumption Data, ACM e-Energy 2021, 239–243. https://doi.org/10.1145/3447555.3464863 ; 저자본 https://dbis.ipd.kit.edu/download/e_energy_paper_authorversion.pdf ; KIT https://publikationen.bibliothek.kit.edu/en/1000136091
- [S17] Lukas Fabri, Daniel Leuthe, Lars-Manuel Schneider, Simon Wenninger (2025), Fostering non-intrusive load monitoring for smart energy management in industrial applications: an active machine learning approach, Energy Informatics 8:54. https://link.springer.com/article/10.1186/s42162-025-00517-5
- [S18] Vignesh Selvaraj, Sangkee Min (2023), Real-Time Fault Identification System for a Retrofitted Ultra-Precision CNC Machine from Equipment’s Power Consumption Data: A Case Study of an Implementation, International Journal of Precision Engineering and Manufacturing-Green Technology 10(4):925ff. https://doi.org/10.1007/s40684-022-00497-x ; 저자 연구실 https://min.me.wisc.edu/journals/real-time-fault-identification-system-for-a-retrofitted-ultra-precision-cnc-machine-from-equipments-power-consumption-data-a-case-study-of-an-implementation/
- [S19] Matthew Carter, Gokan May (2026), Controller-Independent Monitoring of CNC Operating States Using Non-Intrusive Net Input Current Signatures, Machines 14(10):1161. https://doi.org/10.3390/machines14101161 ; https://www.mdpi.com/2075-1702/14/10/1161
- [S20] AI Hub, 전력 설비 에너지 패턴 및 고장 분석 센서, 구축 2020·공개 2021. https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&dataSetSn=239
- [S21] Simon Bischof, Holger Trittenbach, Michael Vollmer, Dominik Werle, Thomas Blank, Klemens Böhm (2018), HIPE – an Energy-Status-Data Set from Industrial Production, ACM e-Energy. https://doi.org/10.1145/3208903.3210278 ; KIT 원 데이터 안내 https://www.energystatusdata.kit.edu/hipe.php
- [S22] Inductive Automation, Ignition 8.1 User Manual, Configuring Alarms https://www.docs.inductiveautomation.com/docs/8.1/platform/alarming/configuring-alarms ; Tag Alarm Properties https://docs.inductiveautomation.com/docs/8.1/platform/tags/tag-properties/tag-alarm-properties
- [S23] MathWorks, Statistics and Machine Learning Toolbox, hmmtrain, Hidden Markov model parameter estimates from emissions. https://www.mathworks.com/help/stats/hmmtrain.html
- [S24] MathWorks, Signal Processing Toolbox, findchangepts, Find abrupt changes in signal. https://www.mathworks.com/help/signal/ref/findchangepts.html
- [S25] IEC, IEC 62682:2022, Management of alarm systems for the process industries, Edition 2, 공개 범위. https://webstore.iec.ch/en/publication/65543
- [S26] Cimetrix/PDF Solutions, SEMI EDA/Interface A Standards Overview, 공식 데이터 취득 기술 소개. https://www.cimetrix.com/InterfaceA
- [S27] Rockwell Automation, FactoryTalk Services Platform 6.60, Alarm attributes. https://www.rockwellautomation.com/en-ro/docs/factorytalk-services-platform/6-60/factorytalk-services-platform-help-ditamap/factorytalk-linx-help/config-stand-alone-apps/work-with-ftae/tag-based-alarm-monitoring/alarm-attributes.html
- [S28] NIST/SEMATECH, Engineering Statistics Handbook, Chapter 6: Process or Product Monitoring and Control (NIST 공개 2003). https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-6-process-or-product-monitoring ; https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm
- [S29] NIST/SEMATECH, Engineering Statistics Handbook 1.3.5.12 Autocorrelation; 1.3.3.1 Autocorrelation Plot. https://itl.nist.gov/div898/handbook/eda/section3/eda35c.htm ; https://itl.nist.gov/div898/handbook/eda/section3/autocopl.htm
- [S30] Sartorius, SIMCA-online Technical Guide, 2024-09-05, §5.1–5.2. https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf ; 공식 제품 https://www.sartorius.com/en/products/data-analytics/simca-online ; Adaptive Process Mode https://www.sartorius.com/en/products/process-analytical-technology/data-analytics-software/real-time-process-monitoring-software/simca-online ; SimApi https://www.sartorius.com/en/products/data-analytics/simapi
- [S31] Minitab, Set control limits and center lines. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/supporting-topics/options/set-control-limits-and-center-lines/ ; Process Control for control charts, pooled standard deviation https://support.minitab.com/en-us/minitab-solution-center/dashboard/asset-library/process-control-for-control-charts/
- [S32] MathWorks, fitlme, Linear mixed-effects models. https://www.mathworks.com/help/stats/fitlme.html
- [S33] MathWorks, Predictive Maintenance Toolbox, Using Simulink to Generate Fault Data (R2026b). https://www.mathworks.com/help/predmaint/ug/Use-Simulink-to-Generate-Fault-Data.html ; generateSimulationEnsemble https://www.mathworks.com/help/predmaint/ref/generatesimulationensemble.html
- [S34] Jaewoong Shim, Sungzoon Cho, Euiseok Kum, Suho Jeong (2021), Adaptive fault detection framework for recipe transition in semiconductor manufacturing, Computers & Industrial Engineering 161:107632. https://doi.org/10.1016/j.cie.2021.107632 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0360835221005362 ; 연구기관 https://pure.seoultech.ac.kr/en/publications/adaptive-fault-detection-framework-for-recipe-transition-in-semic/
- [S35] Microsoft, Azure Machine Learning model monitoring, 공식 문서. https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-monitoring ; https://learn.microsoft.com/en-us/azure/machine-learning/how-to-monitor-model-performance?view=azureml-api-2
- [S36] Amazon Web Services, Amazon Lookout for Equipment, Retraining your model, 공식 문서. https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/retraining-model.html

## 13. 최종 적용 표: 이번 관점이 TAKT/AMS에 바꾸는 것

| 우리 경우의 변경·권고 | 직접 뒷받침하는 출처 URL |
|---|---|
| 4상태 UI는 유지 가능하나 전력·생산·정비·품질 상태를 내부적으로 분리; 상태 불명은 off로 취급하지 않음 | https://reference.opcfoundation.org/specs/OPC-40001-1/12 ; https://reference.opcfoundation.org/specs/OPC-40501-1/full |
| 모듈별 상태 시작/끝, 체류시간, 차단 사유, recipe/step 이벤트를 기록하고 전력과 동기화 | https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-dev2.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| 직접 설비 전력계를 우선하며 전체 공장 NILM은 분리 검증; 상태 정확도와 에너지 상대오차를 혼동하지 않음 | https://www.iso.org/standard/66354.html ; https://doi.org/10.1145/3447555.3464863 ; https://www.energystatusdata.kit.edu/hipe.php |
| FSM 및 hysteresis/dwell을 첫 기준선으로 두고 급변 원시 증거 보존; 시간척도 및 지연 비용으로 교정 | https://www.docs.inductiveautomation.com/docs/8.1/platform/alarming/configuring-alarms ; https://webstore.iec.ch/en/publication/65543 ; https://itl.nist.gov/div898/handbook/eda/section3/autocopl.htm |
| 상태와 recipe 단계별 특징·관리한계를 적용하되 단계 선택 로직과 모델 추론을 분리 | https://www.pdf.com/analysis-ready-fdc-in-the-age-of-ai-and-big-data-semiconductor-manufacturing/ ; https://www.sartorius.com/en/products/data-analytics/simca-online |
| 상태별 평균+공유 분산, 공유 표현+상태별 보정부터 비교; 완전 분리의 우위는 검증해야 함 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/supporting-topics/options/set-control-limits-and-center-lines/ ; https://www.mathworks.com/help/stats/fitlme.html ; https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE12738127 |
| 시뮬레이션 앙상블로 사전 학습하고 실제 레시피·장비 데이터를 통한 별도 적응/검증 단계 유지 | https://www.mathworks.com/help/predmaint/ug/Use-Simulink-to-Generate-Fault-Data.html ; https://doi.org/10.1016/j.cie.2021.107632 |
| schema 변경·상태 구성비·조건부 drift·실제 성능을 분리하고 재학습 후 승격 게이트를 둠 | https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-monitoring ; https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/retraining-model.html |
| 현행 AMS와 같은 사건/seed로 설비 top-1 및 원인·레버·물리·경제 해결을 평가; 단계별 정확도만으로 자동 제어 성공 주장 금지 | https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-6-process-or-product-monitoring ; https://www.pdf.com/analysis-ready-fdc-in-the-age-of-ai-and-big-data-semiconductor-manufacturing/ ; https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-monitoring |
