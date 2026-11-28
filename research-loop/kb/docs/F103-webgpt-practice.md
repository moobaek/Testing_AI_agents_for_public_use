---
id: F103-webgpt-practice
question_id: F103
domain: factory-sim
source: webgpt-practice
title: 피시본 가지에서 서로 바꿔 쓸 수 있는 레버의 검증
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 군집 내부 레버 대체 가능 가정
---
# F103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F103 연구보고서 — 피시본 가지 내부 레버 대체성을 현장에서는 어떻게 자격 검증하는가

- 조사일: 2026-11-29
- 대상: TAKT 반도체 공장 시뮬레이터의 AMS
- 관점: 산업 표준, 현장 품질관리·공정제어, 장비 공급사, 산업 실험 자료. 인과추론·학계의 일반 방법론을 반복하는 보고서가 아니다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F103/webgpt.md (master에서 읽음, 532줄, blob b5f1a1750d78773975c0b86b7db342aeda04d011). 기존 ASQ, Pearl, 4수조, Causal Chamber, Tennessee Eastman 등의 서술을 반복하지 않고 이번에는 별도의 실무 출처를 우선했다.
- 근거 등급: **표준** = 발행기관이 공개한 적용 범위 또는 절차; **현장 사례** = 해당 장치·공정에서 보고된 결과; **벤더 문서** = 공급사의 도구 사용법 또는 자체 보고이며 독립 성능 검증은 아님; **제안** = TAKT 적용 설계; **not found** = 이번 조사에서 확인하지 못한 자료. 표준의 유료 전문을 확보하거나 준수 인증을 한 것은 아니다.

## 0. 결론 — 가지는 진단 분류, 대체성은 별도의 조치 자격 승인

실무적으로 가장 가까운 방법은 FMEA의 시정조치 효과 확인, 반도체 챔버 매칭(chamber matching), 공정 변경의 자격 검증, 측정·시험 절차의 동등성 평가를 조합하는 것이다. 어느 하나의 표준도 AMS 피시본에서 동일 가지로 묶인 원인들의 조치가 자동으로 교환 가능하다는 규칙을 제공하지 않는다. 그러한 직접 규정이나 실증 자료: **not found**.

이번 조사에서 새로 확인한 중요한 근거:

1. IEC 60812:2018은 고장 형태·영향의 체계적 식별과 대응 우선순위를 다룬다. AIAG & VDA FMEA Handbook(2019)의 최적화 단계는 조치 실행과 효과 확인을 포함한다. 원인 그룹화와 조치 효과 확인은 다른 일이다. https://webstore.iec.ch/en/publication/26359 ; https://blog.aiag.org/its-here...claim-your-copy-of-the-new-aiag-vda-fmea-handbook-today ; https://vda-qmc.de/wp-content/uploads/2024/04/VDA-QMC-White-Paper-FMEA-Englisch-24.pdf
2. ASTM E2935-26의 공개 적용 범위는 시험 절차 변경의 평균·분산 등의 사전 한계 기반 비교를 다룬다. 측정 절차용이라는 범위를 지키면서 AMS의 조치 검증에 유추할 수 있다. 이는 시정조치 동등성 인증 규격이 아니다. https://store.astm.org/e2935-26.html
3. 반도체 실무 사례에서 동일한 레시피조차 웨이퍼 종류와 챔버에 따라 다른 응답을 보였다. INFICON의 PVD 사례와 STMicroelectronics/Rudolph Technologies의 식각 R2R 사례는 상태뿐 아니라 제품·챔버·레시피를 승인 조건으로 사용해야 할 이유를 준다. https://www.inficon.com/media/4770/download/Application-Note---Achieving-Process-Understanding-and-Real-time-Fault-Detection-on-a-PVD-Tool.pdf?language=ko&v=1 ; https://www.semiconportal.com/AECAPC/2015/abstract/MT-O-37.pdf
4. NIST/SEMATECH가 공개한 실제 웨이퍼 CVD 실험에서는 균일도와 응력의 최적화 방향이 달랐고, 선정 조건의 16회 확인 실험에서 응력 목표는 달성되지 않았다. 단일 지표의 개선만으로 조치를 대체할 수 없다는 실무 증거다. https://www.itl.nist.gov/div898/handbook/pri/section4/pri473.htm

**판정 제안: 실험 채택 / 가지 단위 자동 대체 보류 / 조건별 승인된 쌍만 압축.** 기존 피시본 및 현재 켜진 추천을 보존하고 검증되지 않은 레버가 순위에서 삭제되지 않도록 한다. 이 연구의 목적은 조치 선택의 비용을 줄이는 것이지 고장 진단 자체를 무효화하는 것이 아니다.

## 1. 현재 AMS 상황의 실무적 해석

프로젝트 제공 정보(2026-11-28, 내부 01-FACTORY-SIM-BRIEF.md 및 이번 질문; 공개 원시 로그 URL: not found):

| 지표 | 내부 잠정치 | 실무적으로 분리할 업무 |
|---|---:|---|
| 고정 분석 시점 / 채점 이벤트 | 62 / 81 | 결정 ID와 물리 고장 이벤트 ID 연결 |
| 검출 | 59/65 | 관측·알람 검증 |
| 설비 적중 | 14/71, 복수 허용 42/71 | 진단 및 정확한 조치 대상 확인 |
| 원인 적중 | 8/71 | 고장 형태·원인 추적 |
| 레버 연결 | 7/71 | 당시 승인된 실행 가능 조치 확인 |
| 실제 해결 | 0/81 | 물리 해소와 경제 판정의 결합 |
| 최고 순위 설비 적중 | 16/92 | 설비 조준 성능 |
| 정답 설비 직접 정비 | 물리 해소 5/5 | 오라클 조치 자체의 작동 가능성, 대체 가능성 증거 아님 |
| what-if 평가 | 약 79초/회, 120초 예산 | 단일 완전 평가 후 41초가 남는 산술; 두 회는 약 158초 |
| 추가 표적 실험 | 20 이벤트, 60 물리 평가 | 설비 6건 중 5 물리 해소 및 1 경제 계약 통과; 소모품 5건 중 1건만 후보 존재; 사람·사고·차량의 자연 종료 별도 검토 |

분모가 다르므로 위 숫자를 곱해서 최종 해결 확률을 만들지 않는다. 현행 제품의 실제 시간 분포, 부분 실행 비용, 상태별 표본 수, 각 장비의 OEM 허용 레시피 및 판정 한계: not found. 물류 시뮬레이터의 틱 길이를 공장 모델에 그대로 적용하지 않는다.

**제안:** 피시본 가지가 설비·원인·레버의 연결을 보여주더라도 FMEA에서의 고장 형태와 조치의 관계처럼 저장한다. 레버의 대체성은 그 관계의 새 속성이 아니라 별개의 검증 기록으로 둔다. 예를 들어 두 챔버에 나타나는 같은 종류의 오염 신호와 두 챔버를 각각 정비하는 조치는 구별한다. 소모품의 이미 승인된 정비는 중복 승인하지 않고, 자동 제어와 기존 예약을 유지하는 기준판을 포함한다. 근거로 활용할 산업 절차: https://webstore.iec.ch/en/publication/26359 ; https://www.aiag.org/training-and-resources/training-catalog/details/VFUP?CourseCode=UFMEA

## 2. (a) 현장 기준의 결정량, 관측 단위 및 결정 시점 정보

### 2.1 어떤 대상에 대해 교환 가능하다고 말하는가

IEC 60812:2018, ISO 13379-1:2025 및 ISO 17359:2018의 발행기관 설명은 각각 고장 대응, 기계 시스템의 입력·출력 기반 진단, 상태감시 계획을 다룬다. 여기서 가져올 수 있는 것은 진단 대상과 조치 대상의 명시적 정의이다. https://webstore.iec.ch/en/publication/26359 ; https://www.iso.org/standard/88027.html ; https://www.iso.org/standard/71194.html

TAKT 적용 정의(제안):

- 조치 a: (설비/챔버 ID, 조작 대상 ID, 조치 종류, 설정 이전값·이후값과 단위, 시작 가능 시간, 적용 기간, 안전·권한·자원 조건, 레시피/제어기 버전).
- 적용 문맥 r: (운전 상태, 장비/챔버, 제품·공정 단계, 레시피, 배치/로트, 현재 제어 모드, 정비/소모품 승인 상태, 조작 범위).
- 결정 t0: AMS가 당시 수집 완료된 신호·로그를 보고 조치를 선택하는 시간. 설비 정답, 실제 남은 소모품 수명, 미래 사건 종료시간 및 미래 계측값은 사후 검증에만 사용한다.
- 상호 대체: 같은 r에서 양쪽 조치가 가능하고, 지정된 평가 지평·조작량에서 공정 품질·회복·위험·경제성의 차이가 허용 한계 안에 있음을 입증한 경우. 대표 조치가 다른 조치를 항상 대신할 수 있다는 의미가 아니라 범위에 묶인 승인이다.
- 일방 대체: 대표가 비교 조치보다 나쁘지 않음을 검증하고 별도 필수 조건과 비용 비교를 통과한 경우. 양방 대체와 별도 레코드다.

| 관측 계층 | 관측 단위 | 결정 시 사용 여부 |
|---|---|---|
| FDC 계측 | 센서 채널·타임스탬프·단위·수집 품질·recipe phase | t0 이전 수신 완료분 |
| 레시피 실행 | tool/chamber/wafer/recipe/step, setpoint와 actual | 가능 |
| 제품 품질 | 웨이퍼·다이·로트·검사 결과와 계측 완료 시점 | t0 이전 결과만 |
| 조치 승인 | 설비/챔버·명령·자원·권한·정비 작업 ID | 가능 |
| paired 시험 | 독립 시작 블록 ID + 외생 시드 + 세 개 실행(0, a, b) | 실험 결과는 사후 전용 |
| 판정 | 채점 이벤트 ID와 정책 실행 ID | 사후 전용; 센서 샘플 수와 분리 |

위 데이터 구성은 표준의 구현 필드를 그대로 인용한 것이 아니라 설계 제안이다. SEMI 정보·제어 표준의 범위 및 산업 FDC 사례를 참조했다. https://www.semi.org/en/products-services/standards/information_and_control ; https://www.inficon.com/media/4893/download/Technical-Note---FabGuard-Tool-Data-Sensor-for-Equipment-Data-Collection-and-Diagnostics.pdf?language=ja&v=1

### 2.2 SEMI 표준과 AMS 상태·레버 기록의 연결

| 발행기관/규격 | 공개 설명에서 확인한 영역 | AMS에 적용할 것(제안) |
|---|---|---|
| SEMI E10-0422 | 설비 신뢰성·가용성·보전성·이용률, 상태 시간 | 물리적 회복과 설비 가동을 분리; PM·고장 정지 시간 별도 |
| SEMI E79 | 설비 생산성 | 처리량, 품질·시간 손실을 별도 관리 |
| SEMI E116 | Equipment Performance Tracking | 실제 장비 상태 변화 추적 |
| SEMI E90, E94 | 기판 추적, 제어 작업 관리 | wafer/job/lot ID와 실행 순서 |
| SEMI E120, E125, E134, E164 | 공통 설비 모델, 자기 기술, 데이터 수집 관리, 공통 메타데이터 | 센서·설비·챔버·타임스탬프·수집계획의 버전 |
| SEMI E132 | 장비 클라이언트 인증·인가 | read/diagnose와 실제 write/action 권한을 분리 |
| SEMI E133, E157 | APC 시스템 인터페이스, 모듈 공정 추적 | 조치 명령·레시피 문맥과 결과 연결 |
| SEMI E151, E160 | 데이터 품질 및 품질 정보 통신 | 누락·지연·품질 불량 표지 |

출처: SEMI의 공개 카탈로그 https://www.semi.org/en/products-services/standards/information_and_control ; E10 카탈로그 https://store-dev2.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; E10/E79 교육 https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics

SEMI의 E10 설명에서는 여섯 기본 장비 상태와 이에 매핑하는 사용자 정의 하위 상태를 설명한다. AMS의 off/idle/full power/ramp-up은 그 자체로 E10 상태와 동일하다고 볼 수 없다. 물리 상태와 생산·보전 활동 상태를 별도 축으로 유지하고 매핑표를 만든다. E10-0422 및 E79-0422 개정 활동이 2026-09-23 문서 번호 7521로 제안된 점도 확인했다. 개정 제안은 새 규격 발행을 뜻하지 않는다. https://www.semi.org/en/Standards/CTR_031244 ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument

### 2.3 성공 기준은 설비 상태뿐 아니라 생산과 공정 품질이다

제안하는 단위 일치 지표:

| 지표 | 계산·분모 |
|---|---|
| 물리 해소 C | 주입한 고장 상태가 확인 창 동안 해소되면 1, 아니면 0; 평가 이벤트 또는 짝 |
| 회복 지연 T | t0부터 안정 상태 최초 복귀까지 초/분. 지평 내 미복귀는 별도 표시 |
| 생산 수율 Y | 양품 수 / 동일 단위의 검사 완료 수; 검사 미완료와 재작업 별도 |
| 생산량 Q | 평가 지평 H 내 양품 웨이퍼/다이/로트 수; 분모 및 단위 고정 |
| 장비 손실 시간 L | H 내 지정된 고장·정비·생산 지연 상태 누적 시간; 상태 중복 집계 금지 |
| 비용 K | 동일 H에서 실제 기록된 정비·폐기·생산 손실·에너지 등의 현행 대비 비용 |
| 최종 성공 Z | 기존 물리·경제 계약 및 필수 제약이 모두 만족되면 1 |
| 안전 및 승인 V | 금지된 조치 또는 제약 위반 여부; 별도 하드 게이트 |

위 식은 AMS용 정의이며 E10/E79 공식 계산이라고 주장하지 않는다. 정확한 SEMI 시간 분류, MTBF, MTTR, OEE 계산은 해당 구매 규격의 정의를 확인해 구현할 일이다. E10은 MTBF, MCBF, MTTR 및 PM 시간 등을 다룬다. https://store-dev2.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

## 3. (b) 현장에서 쓰는 방법: 진단, 공정 제어, 동등성 승인을 서로 분리

### 3.1 FMEA 및 관리계획의 조치 효과 확인

| 자료 | 공개 범위에서 확인한 내용 | F103에서 의미 |
|---|---|---|
| IEC 60812:2018, 3판 | 고장 형태와 국소·전체 영향 식별, 위험 우선순위, 대응 선정 | 같은 영향이 나타나도 조치와 장비가 같다는 보장 없음 |
| AIAG & VDA FMEA Handbook, 2019 | 7단계의 위험 분석과 최적화, 조치 구현·효과 확인 | 원인 분류 이후 조치별 확인 기록 |
| VDA QMC 백서, 공개 p.5 | 6단계에서 책임·기한·조치 효과를 기록 | 검증 담당과 승인 사유 |
| AIAG PFMEA/Control Plan 교육 | PFMEA에서 얻은 정보를 관리계획에 연결 | 피시본 가지와 실제 recipe/maintenance 관리계획 연계 |
| ISO 17359:2018 / ISO 13379-1:2025 | 감시 프로그램 및 진단 접근 선정 | 상태·입출력 구분, 진단 체계 관리 |

URL: https://webstore.iec.ch/en/publication/26359 ; https://www.aiag.org/training-and-resources/manuals/details/FMEAAV-1 ; https://vda-qmc.de/wp-content/uploads/2024/04/VDA-QMC-White-Paper-FMEA-Englisch-24.pdf ; https://www.aiag.org/training-and-resources/training-catalog/details/VFUP?CourseCode=UFMEA ; https://www.iso.org/standard/71194.html ; https://www.iso.org/standard/88027.html

AIAG/VDA의 AP(Action Priority)는 FMEA 조치 우선순위이지 두 조치의 효과 차이의 통계량이 아니다. RPN 또는 AP가 같아도 조치 비용과 효과가 같은 것으로 취급하지 않는다. AIAG의 2019 안내는 AP를 기존 RPN 대신 사용하는 변경점을 밝힌다. https://blog.aiag.org/its-here...claim-your-copy-of-the-new-aiag-vda-fmea-handbook-today

**제안:** 각 가지에 대하여 기존 원인·레버 연결을 기록하는 칸과 실제 조치의 시험 기록을 구별한다. 검증 실패가 나왔다고 진단 가지를 자동 삭제하지 않으며, 오히려 가지가 너무 넓은지 별도 검토할 근거로 삼는다. 기존 AMS를 FMEA로 대체하는 제안이 아니다.

### 3.2 장비 신호 상관보다 중요한 것: setpoint→actual→품질

INFICON의 FabGuard Tool Data Sensor 기술문서는 챔버별 SVID 및 레시피 기대값과 실제 장비 조건, 추가 센서 데이터를 연결해 모니터링하는 실무를 보여준다. https://www.inficon.com/media/4893/download/Technical-Note---FabGuard-Tool-Data-Sensor-for-Equipment-Data-Collection-and-Diagnostics.pdf?language=ja&v=1

실무를 위한 두 거리의 정의(제안):

관측 단계에서는 기존 상태별 피시본 거리를 유지한다. 관측 거리의 구현이 실제 Pearson, PCA 점수 또는 다른 거리인지 소스 확인 결과: not found. 조치 단계에서는 로그를 별도 구성한다.

$$R_{i,r,k}^{a}=Y_{i,r,k}^{a}-Y_{i,r,k}^{0},\quad D_{i,r,k}^{ab}=R_{i,r,k}^{a}-R_{i,r,k}^{b}.$$

여기서 i는 독립 시작 블록/시드, r은 승인 범위, k는 평가 지표, Y는 동일 지평의 결과, 0은 현행 제어·정비 예약 유지다. 각 R 및 D의 단위는 Y와 같다. 작은 조작량의 연속 레버 j는 다음처럼 국소 공정 이득으로 기록한다.

$$\widehat G_{kj,r}(h)=\frac{y_k(t_0+h;u_j+\Delta u_j)-y_k(t_0+h;u_j)}{\Delta u_j}.$$

h는 개입 후 초/분, u_j는 입력 설정, Δu_j는 단위가 있는 변화량, G는 출력 단위/입력 단위다. 다른 입력 및 현행 제어 모드는 고정한다. 정비·교체는 불연속 조치이므로 미분 이득이 아닌 0/a/b 결과를 사용한다. MathWorks의 시스템 식별 문서는 충분한 입력 여기, 시간상수 포착, 측정 및 샘플링, 입력/출력 동기화 및 검증 데이터 사용을 안내한다. https://www.mathworks.com/help/ident/gs/about-system-identification.html ; https://www.mathworks.com/help/ident/ref/iddata.html?s_tid=doc_ta

실제 조치 명령과 물리 작동을 분리하는 대표적 벤더 사례: Emerson/Fisher, Control Valve Handbook, 6th ed., Aug 2023, ch.2. 유량이 흐르는 조건에서의 계단 입력으로 전체 밸브 조립체의 동적 성능을 보며, 액추에이터 이동만으로 공정 효과를 판단하지 말 것을 설명한다. https://www.emerson.com/is/content/emerson/en/final-control/isolation-valves/documents/control-valve-handbook-en-3661206.pdf

그 문서의 T63은 입력 변화 시작부터 출력 변화가 최종 변화량의 63%에 이르는 시간이다. 단조 step response에서 다음과 같이 나타낼 수 있다.

$$T_{63}=\inf\{h\geq0: \operatorname{sgn}(\Delta y_\infty)[y(t_0+h)-y(t_0)]\geq0.63|\Delta y_\infty|\}.$$

T63 단위 초, Δy∞는 안정 출력의 변화량, 초기값은 y(t0)이다. 정착하지 않거나 포화·강한 비단조 응답은 T63 단독으로 자격을 승인하지 않는다. 이는 해당 벤더의 정의를 단조 응답 조건에 맞춰 수식화한 것이다. source: 위 Emerson ch.2 URL.

**제안:** 반응 서명은 [실제 작동량, 응답 방향, 지연, 최대 편차, 회복, 비표적 품질, 생산량, 비용]으로 관리한다. 상관 가지와 별도로 반응 서명 차이를 선별용으로 정규화한다.

$$d_{ab,r}=\max_{k\in K}\frac{|\overline D_{r,k}^{ab}|}{\delta_{r,k}}.$$

δ는 k의 승인 한계로 양수이며 k의 단위를 가진다. d는 무차원이다. d<1은 점추정의 후보 조건에 불과하다. 실제 승인에는 신뢰구간, 유익성, 제약과 상태 범위를 확인한다. a-b와 b-c의 허용 관계가 a-c로 자동 전달되지 않으므로 승인된 모든 필요한 방향의 쌍을 검사한다. 일반적인 응답 모델의 검증 실무 참조: https://www.mathworks.com/help/ident/ug/compare-simulated-output-with-measured-data.html

### 3.3 SPC의 관리 한계와 제품 규격 및 대체 한계를 혼동하지 않는다

INFICON, Statistical Process Control with FabGuard, 기술노트(저작권 2002). 웨이퍼 온도 예시는 단일 툴·챔버·레시피·하루로 필터한 자료를 사용한다. 온도 X-bar 차트에 관리 한계를 벗어나는 관측이 있어도 규격 만족이 가능했고, DC power 사례에서는 관리 한계 내부에서도 규격 불만족이 나타났다. https://www.inficon.com/media/4901/download/Technical-Note---Statistical-Process-Control-with-FabGuard.pdf?language=en&v=1

NIST/SEMATECH 공정능력 정의(안정 공정·정규 분포·양측 규격이라는 조건):

$$C_p=\frac{USL-LSL}{6\sigma},\qquad
C_{pk}=\min\left(\frac{USL-\mu}{3\sigma},\frac{\mu-LSL}{3\sigma}\right).$$

USL, LSL, μ, σ는 동일한 물리 단위다. Cp/Cpk는 무차원. ISO 22514-2:2026은 시간 의존 연속 품질 특성의 능력/성능 추정, ISO 22514-7:2026은 측정 시스템·측정 프로세스의 적합성을 다룬다. https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm ; https://www.iso.org/standard/88883.html ; https://www.iso.org/standard/89276.html

| 한계 | 의미 |
|---|---|
| UCL/LCL | 과거 공정의 통계적 관리 상태 판단 |
| USL/LSL | 제품/공정 규격 |
| ±δ | 두 조치의 결과 차이에 대해 사전 허용하는 범위 |
| 실행 금지 조건 | 조치 명령을 내릴 수 없는 범위 |

동일한 Cpk, 유사한 센서 평균 또는 양쪽 모두 정상 알람이라는 사실은 대체 한계를 충족했다는 증거가 아니다(정의에서 나오는 결론). 또한 측정 오차보다 작은 차이를 판정할 경우 먼저 계측 방법과 시뮬레이터 계측 해상도를 검증한다. AMS에서 쓰는 Cpk 승인값, 측정 불확도, 품질별 δ: not found. 프로젝트가 기존 제품의 손실 허용 계약을 갖고 있으므로 임의의 Cpk 숫자나 일반 퍼센트를 가져와 대체하지 않는다.

### 3.4 시험 절차 변경의 동등성 표준을 조치 변경에 유추

ASTM International E2935-26, Standard Practice for Evaluating Equivalence of Two Testing Processes (2026)의 공개 카탈로그는 시험 절차의 비교, 실험 설계, 사전에 정하는 동등성 한계, 여러 재료·측정 범위의 비교 및 오판 위험을 다룬다. 구판 E2935-15 공개 설명은 TOST를 명시한다. 표준 전문은 유료이며 본 조사에서 이용하지 않았다. https://store.astm.org/e2935-26.html ; https://store.astm.org/e2935-15.html

이 표준의 적용 대상은 시험 절차이며 반도체 설비 복구 레버 규격은 아니다. 다음은 AMS에 대한 방법의 유추다.

- 평균 동등성: 지정 상태에서 두 조치의 평균 차이.
- 범위 동등성: 부하·레시피·제품 범위에서도 유지되는지 확인.
- 비열등성: 더 저렴하거나 빠른 대체 조치의 손실 방향만 제한할 때. 단, 프로젝트의 기존 경제 조항을 임의로 완화하지 않는다.
- 변동성: 평균이 비슷해도 일부 로트의 품질·복구가 불안정해질 수 있으므로 별도 평가.

Minitab의 paired equivalence test는 의존된 관측을 전제로 하며 한계를 사전에 입력하는 실제 상용 구현을 제공한다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/before-you-start/overview/

공통 조건에서 n개의 독립 짝 차이 d_i를 계산한다.

$$\bar d=\frac1n\sum_i d_i,\quad s_d^2=\frac1{n-1}\sum_i(d_i-\bar d)^2,\quad SE=s_d/\sqrt n.$$

$$H_0:\mu_d\leq-\delta_L\ \mathrm{or}\ \mu_d\geq\delta_U,\quad H_1:-\delta_L<\mu_d<\delta_U.$$

$$t_L=(\bar d+\delta_L)/SE,\quad t_U=(\bar d-\delta_U)/SE.$$

두 단측 검정 모두 α에서 귀무가설을 기각할 때 승인한다. 독립 정규 짝 차이 가정 하에 통상적인 TOST와 대응하는 신뢰구간은

$$[\bar d-t_{1-\alpha,n-1}SE,\bar d+t_{1-\alpha,n-1}SE]$$

이며 α=0.05일 때 통상 90% 양측 구간이다. Minitab은 기본으로 별도의 100(1−α)% 동등성 CI를 표시할 수 있으며 100(1−2α)% 방식도 선택할 수 있다. 출력의 CI 이름과 방식이 같지 않을 수 있으니 검정의 α, 양측 구간 종류와 판정 기준을 명시한다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/methods-and-formulas/test-mean---reference-mean/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/interpret-your-results/all-statistics-and-graphs/test/

모든 필수 k와 사전 승인 상태 r을 통과해야 하는 단일 전역 가설은 intersection-union 방식으로 각 필수 시험을 모두 통과시키는 구조다. 여러 쌍 중 성공한 쌍을 탐색하여 승인하는 경우에는 전체 오승인 위험이 별도 문제이므로 사전에 정한 쌍을 독립 확인하고 다수 승인에는 Holm 또는 Bonferroni 등을 적용하는 방안을 제안한다. 선택 편향을 피하기 위해 학습에 쓰인 자료에서만 승인하지 않는다.

## 4. (c) 산업 사례와 수치: 실제 조건을 함께 적어야 하는 이유

### 4.1 반도체 공급사 및 제조사 사례

| 사례 | 공개된 조건/수치 | F103에 대한 적용 범위 |
|---|---|---|
| Suradej Promreuk, INFICON, MICRO, PVD tool application note (연도 원문 내 명확한 표기 not found) | 25-wafer production lot의 degas profile; 동일 레시피에서 epitaxial과 비 epitaxial wafer의 overshoot 약 30°C와 10°C, 전자의 진동 8–12°C 및 주기 20–25 s | 제품 종류에 따라 제어 응답이 다를 수 있음. 이 수치를 모든 히터의 승인 한계로 전이하지 않음 |
| 같은 PVD 사례, 챔버 비교 | 350°C, 200 s 레시피로 동일 로트를 두 챔버에 분할해 처리했으나 응답 및 lamp cycle 차이 관찰 | 동일 레시피·같은 종류 챔버도 자동 대체 아님 |
| 같은 PVD 사례, degas 시간 변경 | 200 s→120 s, 시간 40% 감소 보고; 총 처리량 개선에 기여했다고 공급사가 서술 | 시간 레버 검증의 실제 사례. 웨이퍼 수율·경제 개선의 독립 수치와 신뢰구간 not found |
| INFICON, FabGuard SPC 기술노트(©2002) | 온도 계산창: 웨이퍼 시작 후 30–90 s. 단일 chamber/tool/recipe/day의 예시. 평균 481.66°C, 웨이퍼 내 평균 표준편차 1.49°C | 감시 창과 분모의 예시이지 조치 δ 아님 |
| Denis Pompier(STMicroelectronics), Yulei Sun(Rudolph Technologies), 2015, AEC/APC Symposium Asia | 회사의 식각 R2R 제어를 chamber 단독에서 chamber×product별로 확장; reticle open area를 feedforward 변수로 사용; 가변 EWMA 계수 및 수개월 생산 이력 replay | 제품 및 레시피 조건을 분리하고 오프라인에서 재생 후 적용하는 사례 |
| 같은 ST 사례 Fig.1 | 특정 챔버의 표시 회귀식 Y=65.85−0.04443X, R=−0.8676, R²=0.7527 | X=reticle open area, Y=etch rate; 그림의 명시 단위 및 표본 수 not found. 상관이 강해도 조치 대체성 수치 아님 |
| Feyza Haskaraman, 2016, MIT M.Eng. thesis, Analog Devices 현장 프로젝트 | plasma ashing 챔버별·전체 DOE 모델, 계측 웨이퍼와 in-situ 센서, EWMA 제어 시뮬레이션 | 개별 장비 응답 모델과 전체 모델 비교. 공개 초록에서 개선 폭·원시 실험 자료 not found |

자료 URL(각 행 대응): PVD https://www.inficon.com/media/4770/download/Application-Note---Achieving-Process-Understanding-and-Real-time-Fault-Detection-on-a-PVD-Tool.pdf?language=ko&v=1 ; SPC https://www.inficon.com/media/4901/download/Technical-Note---Statistical-Process-Control-with-FabGuard.pdf?language=en&v=1 ; ST https://www.semiconportal.com/AECAPC/2015/abstract/MT-O-37.pdf ; ADI https://dspace.mit.edu/entities/publication/7d97eee4-eccd-42c7-a2e1-36960c1cf33d

위 사례는 특정 fab/tool/recipe의 결과이거나 공급사의 자체 보고이다. 일부는 장비·제품 간 관측 또는 분할 로트 비교로서 무작위 paired 시정조치 시험이 아니다. 공급사 자료를 일반적 성능 보증 또는 AMS의 기대 해결률로 읽지 않는다. 실제 상업 생산에서 비공개인 조치 A/B 원시 자료 및 분모: not found.

ST 사례의 EWMA를 단순한 정의로 나타내면,

$$\hat q_j=\lambda_j q_j+(1-\lambda_j)\hat q_{j-1}.$$

j는 처리 로트/런의 순서, q_j는 측정한 공정량, λ_j는 무차원 가중치(0~1), q와 추정량은 같은 단위다. 이 수식은 해당 방식의 일반 표현이며 ST 제품의 구현 세부식을 확인한 것이 아니다. ST 문서의 요점은 제품 도입 시점에 따라 추정 계수를 바꾸는 운영 사례다. AMS의 상태가 같아도 현재 제어기의 추정 상태가 다르면 조치 효과가 달라질 수 있다는 설계 시사점이 있다. https://www.semiconportal.com/AECAPC/2015/abstract/MT-O-37.pdf

### 4.2 반도체에서 상관 신호의 정확한 조준이 먼저라는 사례

INFICON, Detecting Contamination in a Transfer Chamber by a CVD Chamber using FabGuard, ©2002 기술노트. 장비에 4개의 공정 챔버가 있고 그중 두 CVD 챔버에서 동일 계열 분해 부산물을 다룬다. 기술노트는 transfer chamber에서 검출된 질량 채널 15/42의 증가를 각 챔버 slit valve 개폐 신호와 함께 표시해 두 번째 CVD 챔버를 특정했다. 조건이 지속되는 2개 연속 데이터 지점의 규칙으로 알람을 설정했다. 실제 정비 비교나 해결률은 보고하지 않는다. https://www.inficon.com/media/4863/download/Technical%20Note%20-%20Detecting%20Contamination%20in%20a%20Transfer%20Chamber%20by%20a%20CVD%20Chamber%20Using%20FabGuard.pdf?v=1

TAKT 적용 제안: 원인 가지를 '오염' 하나로 표시해도 조치 대상은 서로 다르게 남긴다. 공정 이벤트·자재 이동·밸브 열림·챔버의 실제 상태 등 결정 당시의 증거로 조준하고, 정답 설비 직접 정비 vs 잘못된 설비 정비를 같은 짝으로 확인한다. 특히 현행 16/92 적중을 조치 압축만으로 개선할 것이라는 근거는 not found.

### 4.3 장치 응답 측정과 표본 수에 관한 숫자

| 출처·조건 | 수치 | 전이 제한 |
|---|---|---|
| Emerson/Fisher Control Valve Handbook (2023), ch.2 | 유동 조건의 예시 step 입력 0.5–10% 범위 | 밸브 특성 시험의 명령 변화량 예. AMS 정비량/안전 범위 아님 |
| 동일 문서의 자체 소개 현장 감사 | 밸브 30%에서 deadband 4% 초과, 루프 65% 초과에서 deadband 2% 초과 | 감사의 n, 공장·표본 선정 not found; 현재 fab의 분포로 사용 불가 |
| NIST/SEMATECH 확인 실험 안내 | 선택한 조건의 확인 실험 최소 3회 권고 | 반복성 확인 실무 지침. 동등성 검정의 충분한 표본 크기 아님 |
| Minitab paired equivalence 예시 | 14쌍, 접촉각 차이 허용 ±0.5°, 차이의 표준편차 0.42324° | 교육용 사례; 반도체 장비 허용오차 아님 |
| 같은 Minitab의 검정력 예시 | 14쌍, σ_d=0.42°, α=0.05, 한계 ±0.5°; 실제 차이가 0.1, 0.2, 0.3, 0.4°일 때 검정력 각각 0.957371, 0.811858, 0.517255, 0.211869 | 가정된 σ와 차이에 따른 설계 수치, AMS 필요 시드 수 아님 |

출처: https://www.emerson.com/is/content/emerson/en/final-control/isolation-valves/documents/control-valve-handbook-en-3661206.pdf ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/before-you-start/example/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/power-and-sample-size/how-to/equivalence-tests/power-and-sample-size-for-equivalence-test-with-paired-data/before-you-start/example/

Minitab의 데이터 조건 안내는 짝 차이에 심한 왜도·이상치가 없는지와 표본 수를 확인하도록 한다. 표본 수가 작거나 분포가 문제가 있으면 결과 해석을 주의한다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/before-you-start/data-considerations/

**우리 사례의 δ는 어떤 값인가?** 공정별 허용 제품 편차, 손실 비용, 고장 회복 시간, 승인 가능한 에너지 차이 및 각 측정의 반복성으로 정해야 한다. DUV, 식각, 와이어 본딩 등의 레버 대체에 쓸 보편 δ, 산업 평균 동등 쌍 비율, 보편적 필요 실험 횟수: not found. 전문가 승인값과 검증 자료의 분산을 사전에 고정하고, 결과를 본 뒤 δ를 확대하지 않는다. 기존 경제 계약이 시드별 무손실을 요구하면 평균 동등성으로 덮지 않는다.

## 5. (d) 공개 검증 자료 — 단일 레버의 실제 변경인가, 진단 데이터인가

이번 조사에서는 기존 일반 보고서에 등장한 Causal Chamber, TE, 4수조, BOSCH 자료를 재조사하지 않고 새 자료를 우선했다.

| 공개 자료 | 실험 내용 / 단위 | 접근·권리 | F103 적합성 및 한계 |
|---|---|---|---|
| NIST/SEMATECH e-Handbook 5.4.7.3, Czitrom & Spagon 편집 산업 사례집(1997), Chapter 15 Experiment 2 | 웨이퍼 CVD tungsten 압력 4–80 torr, H2/WF6 2–10; 공개 표 11개 실행(3 centerpoint). 단일 입력 변화의 중심축과 두 요인 모서리 비교, 균일도·응력 | 웹 표 및 텍스트 다운로드, 원출판 ASA/SIAM 저작권·NIST 게재 허락. 상업적 재배포 일반 허락 not found | 가장 직접적인 공개 반도체 조작 실험. 모서리에서 다른 입력 수준의 단일 요인 대비 가능. 동일한 시작상태의 두 시정조치 반복 짝이나 시간응답은 아님 |
| Minitab ContactLensCleaner.MWX | 14명, 각각 두 렌즈를 서로 다른 세정액으로 세정하는 교육용 짝 비교, 접촉각 ° | 웹 결과와 예제 파일 링크 공개; 파일 라이선스·실제 원 실험 출처 not found | 통계 구현 교차 확인. 복수 운전점 및 반도체 복구 데이터는 아님 |
| Stief, Tan, Cao, Ottewill 외(2019), Journal of Process Control 79, 41–55, PRONTO | 산업 규모 다상 유동 시설, 정상/유도 고장 및 여러 운전 조건; 공정 계측·경보·고주파 압력/초음파·운전 로그·영상 | Zenodo ZIP 1.7 GB, technical report 1.3 MB; NLM 카탈로그 CC BY 4.0 | 상태별 진단/고장 개입. 조치 A/B/유지의 동일 블록 교정 쌍은 미확인; 보고서 파일 열기 429 |
| Helwig, Pignanelli, Schütze(2015), UCI Condition monitoring of hydraulic systems | 2,205개 60초 주기; cooler 효율 3/20/100%, valve condition 73/80/90/100%, pump leakage 3 등급, accumulator 90/100/115/130 bar | UCI 다운로드, CC BY 4.0 | 여러 구성품 상태를 실험적으로 조정했지만 고장 복구 조치 순서가 아니라 상태 등급. 다른 세 상태가 동일한 대비를 찾고 안정 flag를 확인해야 함 |
| Phan, Truong, Nguyen, Ho, Nguyen, Ha, Marimuthu, Nguyen, Jung, Duong (2026), Data in Brief, 113269, 기체-액체 막 압력 시스템 | 물 유량 0.45/0.90/1.35 L/h, 3개 입력 여기 파형×3유량=9개 시험, 1 Hz, 20분/1,200행씩 총 10,800행; 두 밸브 명령과 두 압력 출력 | Mendeley Data V2, CC BY 4.0; 3개 ZIP | 실제 산업 PLC 계측 기반 다중 입력 동특성 자료. 원시 파일을 열지 못했으므로 한 밸브만 바뀌는 구간 및 동일 블록 A/B 여부 not found. 샘플 수는 독립 짝 수가 아님 |

출처:
- NIST CVD: https://www.itl.nist.gov/div898/handbook/pri/section4/pri473.htm
- Minitab: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/before-you-start/example/
- PRONTO: https://zenodo.org/records/1341583 ; https://doi.org/10.1016/j.jprocont.2019.04.009 ; 라이선스 확인 https://datasetcatalog.nlm.nih.gov/dataset?q=0002035529
- UCI: https://www.archive.ics.uci.edu/dataset/447/condition%2Bmonitoring%2Bof%2Bhydraulic%2Bsystems ; https://doi.org/10.24432/C5CW21
- Phan 외: https://doi.org/10.1016/j.dib.2026.113269 ; https://data.mendeley.com/datasets/r92bsc5ksw/2 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13635002/

### 5.1 실제 자료 선정 계약

공개된 자료 중 전체 12단계 반도체 라인에서 (i) 같은 고장 상태, (ii) 두 서로 다른 실행 가능한 단일 시정조치, (iii) 현행 유지, (iv) 짝 반복, (v) 여러 운전 조건, (vi) 품질·비용·회복까지 갖춘 검증 데이터: **not found**. 단일 요인 변화 자료와 조치 대체성 자료를 같은 것으로 판정하지 않는다.

NIST CVD를 우선 사용할 이유는 조작량이 구체적이고 실제 웨이퍼 품질이 있으며, 다른 조작값을 유지한 대비가 포함되어 있기 때문이다. PRONTO와 UCI는 설비 조준·상태 분리 실험의 보완 자료, Phan 데이터는 동특성 식별 실험의 보완 자료다. 이 세 자료를 이미 검증된 레버 압축 학습 데이터라고 주장하지 않는다.

재현용 데이터 등록표 제안: DOI, 다운로드 URL, 데이터 라이선스, checksum, run/lot ID, 변수 사전·단위, 입력 조작 시점, 실제 출력 시점, 운전점, 안정화 여부, 무작위화 또는 블록 설계, 조치의 물리 작동 확인, pair ID의 근거. 실제 paired ID가 없으면 다른 파일의 같은 행 번호를 짝으로 지정하지 않는다. 원시 로그의 이용 조건을 검토한 뒤 사내 사용 및 배포 여부를 정한다.

## 6. (e) 재현 비교: 실제 공정 대비, 상용 검정 재현, 홀드아웃 예제

### 6.1 실측 반도체 실험에서 무엇을 확인할 수 있는가

NIST/SEMATECH, CVD tungsten 사례의 데이터와 모델: https://www.itl.nist.gov/div898/handbook/pri/section4/pri473.htm. Czitrom & Spagon(eds., 1997), Statistical Case Studies for Industrial Process Improvement, chapter 15. 개별 장 저자 표기는 공개 페이지에서 확인하지 못함: not found.

압력 P(torr), 가스비 q=H2/WF6(무차원), 코드 변수

$$x=(P-42)/38,\qquad z=(q-6)/4.$$

균일도 U는 웨이퍼 49개 위치의 sheet resistance 측정값 평균으로 표준편차를 나눈 백분율이다.

$$U=100s_{49}/\bar R_{49}\quad [\%].$$

R은 동일 웨이퍼 내 sheet resistance, s와 평균은 같은 단위다. 49개 위치는 49개의 독립 웨이퍼가 아니다. 응력 S는 wafer bow 광학 측정으로 계산된다. 공개 페이지에 S의 명시 물리 단위는 not found; 이하 수치는 원표 응력 척도로만 표기한다.

예로 공개 표의 일부 대비를 계산한다.

| 다른 조건이 유지된 변경 | U 변화(%p) | S 변화(원표 척도) |
|---|---:|---:|
| q=3.17, P=15.13→68.87 torr | 3.4−8.6=−5.2 | 7.58−6.66=+0.92 |
| q=8.83, 같은 P 변경 | 5.1−6.9=−1.8 | 8.33−7.27=+1.06 |
| P=15.13 torr, q=3.17→8.83 | 6.9−8.6=−1.7 | 7.27−6.66=+0.61 |
| P=68.87 torr, 같은 q 변경 | 5.1−3.4=+1.7 | 8.33−7.58=+0.75 |

이것은 실제 관측 요인 수준의 대비이며, 독립 시작 상태에서 반복된 0/a/b 짝은 아니다. 특히 q의 단일 입력 변경 효과가 P 수준에 따라 U에서 반대 방향이라는 점은 표의 산술 결과다. 각각 한 실행씩이므로 CI, 오승인율, 통계적 반증을 산출하지 않는다.

NIST 페이지의 공개 요약 모델(코드 단위, 반올림 계수)은

$$U(x,z)=5.93-1.91x-0.22z+1.70xz,$$
$$S(x,z)=7.73+0.74x+0.50z-0.49x^2.$$

이 식에서 압력의 균일도 국소 기울기는 −1.91+1.70z, 가스비의 균일도 기울기는 −0.22+1.70x이다. 코드 변수 1단위당 U의 %p 변화다. 즉 조치 효과의 방향과 크기가 상대 운전점에 의존한다. 원자료의 보고된 설계는 3개 중심점 및 11개 표 행이며 NIST 설명의 13-run 표현과 표 행 수 사이 표기 불일치가 있다. 중심점 반복 3개인 실제 표를 우선 해석하며 추가 두 행 원자료는 not found.

또한 TiN peeling 반응이 q 약 5 미만에서 허용되지 않았다고 보고되었다. 그러므로 낮은 U만 목표로 q를 낮추는 것은 승인할 수 없다. 확인 실험 16회에서도 응력 목표가 달성되지 않았다. 모델의 예측을 조치 승인과 동일시하지 말아야 한다는 현장적 근거다. 이 사례의 레시피는 연구용 분석 범위이며 TAKT의 다른 식각·증착 장비 실제 운전 설정으로 권고하지 않는다. CVD는 TAKT 12단계 지도에 별도 단계로 명시되지 않았으므로 증착 레시피 사례를 플라즈마 식각에 수치 그대로 이식하지 않는다.

### 6.2 상용 도구의 paired test 교차 확인

Minitab의 공개 교육용 세정액 예제는 n=14, 평균 짝 차이 −0.11929°, 표준편차 0.42324°, δ=0.5°, α=0.05이다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/before-you-start/example/

공개 요약 통계로 계산한 90% 통상 t 구간: [−0.319610, +0.081030]°. 공개된 벤더 출력 [−0.319605, +0.0810335]°와 요약값 반올림 범위에서 일치한다. 이 예제에서는 두 한계를 모두 만족한다. 이것은 교육 예제 검산이며 실제 반도체 개입 효과나 다른 운전 조건에서의 검증 결과가 아니다. 원 MWX 파일은 다운로드/실행하지 않았다.

### 6.3 독립 가상 블록으로 계산한 공정 응답의 대체성 반례

목적: 한 상태에서 동등한 U 반응을 보인 두 조치가 다른 상태나 S에서도 동등하다고 확대하는 오류를 확인한다. 6.1절의 공개 모델을 그대로 사용해 실행한 **합성 회귀시험**으로서 실제 추가 웨이퍼 계측은 아니다.

현행 0은 해당 운전점 유지. a는 x만 +0.1(압력 +3.8 torr), b는 z만 +0.1(가스비 +0.4). 학습용 상태 (x,z)=(-0.5,0.5), 즉 (23 torr,8), 미사용 평가용 상태 (0.5,0), 즉 (61 torr,6). 두 상태와 조치량은 설명을 위해 선택했다. 이 예시에서는 두 상태 모두 q가 5 이상이고 모델의 변수 범위 내부지만 실제 안전 승인을 의미하지 않는다.

두 출력에 각 상태별 24개 가상 독립 블록을 만들고, 0/a/b에 같은 블록 오프셋 N(0,0.2²)을 더하며 각 팔에 독립 N(0,0.03²)의 작은 오차를 더한다. σ 수치와 δ_U=0.05%p 및 δ_S=0.05(원표 척도)는 통계 검산용 가정이며 출처에서 추정한 오차나 공장 승인 한계가 아니다. 합성 데이터의 홀드아웃은 조치 선정에 사용하지 않은 상태이며, NIST가 모델을 실제로 학습할 때 제외한 물리 측정은 아니다.

| 상태 | 출력 | 평균 R(a) | 평균 R(b) | 평균 D=a−b | 90% CI | ±0.05 판정 |
|---|---|---:|---:|---:|---|---|
| 학습 | U(%p) | −0.11157 | −0.11080 | −0.00078 | [−0.01655, 0.01500] | 동등 |
| 학습 | S(원표) | +0.12659 | +0.04643 | +0.08016 | [0.06804, 0.09228] | 비동등 방향 |
| 미사용 상태 | U(%p) | −0.20921 | +0.05608 | −0.26529 | [−0.28012, −0.25046] | 비동등 방향 |
| 미사용 상태 | S(원표) | +0.01483 | +0.05193 | −0.03711 | [−0.05507, −0.01915] | 미확정 |

n은 행마다 24개의 가상 짝이다. δ 이탈 방향은 신뢰구간이 한계 바깥쪽에 전부 위치한 경우, 미확정은 동등성 입증에는 부족한 경우로 표시했다. 낮은 U와 S가 바람직한 사례다. 학습 상태의 U만 보면 거의 동일한 개선이지만 S에서 차이가 있으며, 미사용 상태에서는 U 개선 방향 자체가 반대이다. 그러므로 두 상태 전체와 두 지표를 요구하는 대체 승인은 거부된다. 모델 계수의 불확도, 실제 웨이퍼 변동성, 과도응답·생산량·비용 및 실제 peeling 계측은 포함하지 않았다.

아래 Python/NumPy/SciPy 코드를 이번 조사에서 실제 실행하여 위 숫자를 계산했다. 단일 파일, 인터넷 없이 재현 가능. 원 모델: https://www.itl.nist.gov/div898/handbook/pri/section4/pri473.htm ; TOST 계산: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/methods-and-formulas/test-mean---reference-mean/

~~~python
import numpy as np
from scipy.stats import t

rng = np.random.default_rng(103)
alpha, n = 0.05, 24
delta = np.array([0.05, 0.05])

def f(x, z):
    return np.array([
        5.93 - 1.91*x - 0.22*z + 1.70*x*z,
        7.73 + 0.74*x + 0.50*z - 0.49*x*x
    ])

for label, x, z in [('train', -.5, .5), ('held', .5, 0.)]:
    common = rng.normal(0, .2, (n, 2))
    eps = rng.normal(0, .03, (3, n, 2))
    y0 = f(x, z) + common + eps[0]
    ya = f(x+.1, z) + common + eps[1]
    yb = f(x, z+.1) + common + eps[2]
    ra, rb = ya-y0, yb-y0
    d = ra-rb
    m = d.mean(axis=0)
    se = d.std(axis=0, ddof=1)/np.sqrt(n)
    h = t.ppf(1-alpha, n-1)*se
    lo, hi = m-h, m+h
    for k in range(2):
        verdict = ('equivalent' if -delta[k] < lo[k]
                   and hi[k] < delta[k] else
                   'outside' if hi[k] < -delta[k]
                   or lo[k] > delta[k] else 'inconclusive')
        print(label, k, ra[:, k].mean(), rb[:, k].mean(),
              m[k], lo[k], hi[k], verdict)

# Cross-check the published vendor example using rounded summaries
m, s, n = -.11929, .42324, 14
h = t.ppf(.95, n-1)*s/np.sqrt(n)
print('Minitab example', m-h, m+h)
~~~

## 7. 현장식 자격 시험을 TAKT에 넣는 실행 계약(제안)

### 7.1 승인 단계를 분리한다

| 단계 | 통과 조건 | 실패 시 |
|---|---|---|
| E0 진단 자격 | 원인·고장 형태·대상 ID, 당시 증거 연결 | 조준 검증, 레버 삭제 아님 |
| E1 실행 자격 | 권한·자원·기존 예약·안전 범위 만족 | infeasible 표기; 효과 없음과 분리 |
| E2 작동 자격 | 명령 이후 actual 또는 물리 상태 변화 확인 | 액추에이터/모델/조치 구현 검토 |
| E3 반응 자격 | 같은 문맥과 짝에서 0 대비 효과, a/b 차이 검정 | 비동등/미확정 분리 |
| E4 제품·경제 자격 | 모든 필수 품질, 기존 경제 계약 및 제약 만족 | 실행 추천 금지 또는 범위 제한 |
| E5 배포 자격 | 미사용 설비/제품/상태 및 현재 정책 대비 시간 제한 내 검증 | 기존 추천으로 복귀 |

근거의 조합: IEC FMEA https://webstore.iec.ch/en/publication/26359 ; AIAG/VDA 최적화 단계 https://vda-qmc.de/wp-content/uploads/2024/04/VDA-QMC-White-Paper-FMEA-Englisch-24.pdf ; ASTM 시험 변경 공개 범위 https://store.astm.org/e2935-26.html ; MathWorks 독립 검증 데이터 https://www.mathworks.com/help/ident/ug/compare-simulated-output-with-measured-data.html

### 7.2 비교 팔, 실험 모집단 및 판정 계약

| 팔 | 무엇을 실행하는가 |
|---|---|
| P0 현행 | 현재 켜져 있는 AMS의 후보·추천·120초 평가 예산을 보존 |
| P1 가지 대표 | 같은 가지라는 이유만으로 대표를 뽑는 가설 비교 팔; 오프라인 전용 |
| P2 조건별 승인 대표 | E0–E5 중 필요한 조치 자격을 충족하는 쌍만 압축. 불명확한 쌍은 분리 |
| P3 무압축 오프라인 | 실행 가능한 단일 레버 모두 평가; 예산 제한 없는 기준(오라클에 가까우나 미래정보는 입력 금지) |
| O 표적 오라클 | 실제 고장 설비에 승인 가능한 직접 정비; 제품 추천 성능과 분리 |
| 0 현행 유지 | 개별 조치 효과 측정의 기준. 기존 예약 및 자동제어 포함 |

절차:

1. 내부 62 시점 및 81 이벤트에 대해 event ID/decision ID를 연결하고, 현재 평가 불가·경제 계약 조건을 기록한다. 모든 비교 정책에서 공통 채점 대상을 고정한다.
2. 후보는 기존 분석이 발견한 실행 가능한 조치에서 생성한다. 임의의 고정 top-N을 제안하지 않는다. 실험 참여 조건 및 제외 사유를 사전에 정한다.
3. 설비·챔버·제품·레시피·운전 상태·정비 승인 여부·고장 유형으로 독립 시작 블록을 구성한다. 같은 시작 상태 및 외생 난수열에서 유지/단일 레버 a/단일 레버 b를 실행한다. 조치에 따라 외생 난수 호출 순서가 달라지지 않는지 확인한다. 동일 조치 복원 실행의 재현성은 별도 테스트한다.
4. 탐색 자료에서 반응·후보 쌍을 고르고, 검증 자료에서 사전 한계·필수 지표로 승인한다. 최종 시험은 겹치지 않는 설비·제품·운전 상태 또는 독립 이벤트/시드 블록으로 보존한다. 물리 상태와 실제 로트가 겹치는 누출도 금지한다. 상태가 희소하면 미검증으로 표시한다.
5. 현재 정책(P0)과 제안 정책(P2)은 동일한 120초 벽시계 계약으로 비교한다. P3 및 개별 쌍 자격 시험은 오프라인으로 수행하며 제품 성능 비교와 예산을 혼동하지 않는다. timeout은 미평가로 기록한다.
6. 최초 배포는 실제 조치 실행이 아닌 simulator/shadow 검증으로 한다. 진짜 공장에서는 승인된 레시피 범위·장비 담당자·안전 인터록 및 공정 변경 절차를 지킨다. 어떤 생산 장비에도 여기서 고른 CVD 예시 설정을 직접 적용하지 않는다.

실무 참고: NIST 확인 실험 https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; ST 생산 데이터 replay 사례 https://www.semiconportal.com/AECAPC/2015/abstract/MT-O-37.pdf ; MathWorks 독립 데이터 검증 https://www.mathworks.com/help/ident/ug/compare-simulated-output-with-measured-data.html

### 7.3 네 종류 고장군에서 할 구체 시험

| 사례군 | 조치/기준판 구성 제안 | 판정 포인트 |
|---|---|---|
| 설비 wear/drift | 현행, 의심 설비 A 정비, 다른 가지 구성원 B 정비. 정답 직접 정비는 별도 오라클 | 신호가 함께 움직여도 정확한 장비 고장 해소와 다른 설비의 정지 손실은 다를 수 있음 |
| 소모품 | 이미 예약된 정비 유지, 합법적·권한상 가능한 대체 조치가 있을 때만 단일 실행 | 조치 부재와 실패를 구분. 승인 중복 금지 |
| 레시피 및 환경 | 동일 문맥에서 가능한 설정 A/B의 조작량과 실제 변화 확인 | 표적 품질뿐 아니라 다른 품질·안전·포화·시간 응답 |
| 사람·사고·차량 | 현행 유지에서 자연 종료까지 관찰, 실제 단축할 수 있는 레버가 존재할 때만 비교 | 단순 사후 정상화는 조치 성공이 아님; 남은 지속시간 및 손실의 짝 차이 |

이는 프로젝트 내부 결과에 대한 해석이며 각 고장군의 공개 산업 paired 복구 효과 수치: not found. 특히 실제 장비 직접 정비의 5/5는 오라클 작동 근거이지 동일 가지의 장비가 서로 대체된다는 근거가 아니다.

### 7.4 기록과 계산을 구현에 반영

제안 레코드:

~~~text
qualification_id, branch_id, action_a_version, action_b_version,
tool_id, chamber_id, recipe_id, product_id, step_id, operating_state,
controller_version, maintenance_approval_state, permission_scope,
allowed_dose, dose_unit, valid_context, horizon_seconds,
baseline_version, snapshot_hash, external_stream_hash, block_id, seed,
observed_information_end, action_request_at, action_actual_at,
actual_actuation_value, actual_actuation_unit, feasibility_status,
reason_not_executed, output_metric, output_unit,
y0, ya, yb, difference, margin_lower, margin_upper,
physical_clear, economic_pass, constraint_violation,
sample_size_pairs, ci_method, confidence_interval, verdict,
model_version, test_dataset_hash, approved_by, invalidation_reason
~~~

비용·시간·해결 지표는 원래 분모에 맞춰 계산한다.

$$p_Z = \frac{\sum_{i=1}^{N}Z_i}{N},\quad
p_{\mathrm{coverage}}=\frac{N_{\mathrm{decision\ with\ approved\ alternative}}}{N_{\mathrm{all\ decisions}}}.$$

별도로 두 개 이상 실행 가능 조치가 있는 결정만의 coverage를 표시한다.

$$\mathrm{Saving}_{calls}=1-\frac{\sum_i N_{\mathrm{P2},i}}{\sum_i N_{\mathrm{P0},i}},\quad
\Delta T_i=T_{\mathrm{P2},i}-T_{\mathrm{P0},i}.$$

N은 실제 채점 대상 이벤트 수 또는 해당 결정의 실행 완료/호출 개수(지표마다 분모 명시), T는 벽시계 초다. 분모가 0이면 정의하지 않는다. 절약률이 크더라도 실제 물리 해소 및 경제 계약이 나빠지면 배포하지 않는다. 초기 데이터에서 p_Z=0/81이므로 "상대적인 해결률 개선 %"는 분모가 0이라 계산하지 않으며 절대 %p 및 성공 건수를 사용한다.

조치 대체의 품질은 이미 승인한 쌍 중 재시험에서 한계를 벗어난 쌍 수/재시험한 승인 쌍 수로 집계하되, 미확정과 시험 불가를 따로 표시한다. 목표 값과 실제 P0/P2 효과 차이: not found.

### 7.5 무엇이 방법을 무효화하는가

| 관측 | 조치 |
|---|---|
| 같은 가지의 어느 두 조치가 공통 문맥에서 중요한 응답 차이를 허용 한계 밖으로 보임 | 가지 전체 자동 대체 규칙을 반증. 해당 쌍을 분리 |
| 신뢰구간이 동등성 경계와 겹침 | 미확정. 효능이 없거나 다르다고 단정하지 않되 병합 금지 |
| 양쪽이 유지와 동일하거나 자연 종료만 관측 | 대체 가능한 무효 조치일 수 있음. 고장 해결 조치로 승인 금지 |
| setpoint 변경은 있으나 actual 또는 공정 출력에 작동하지 않음 | E2 실패; response model 및 actuator 조건 재검토 |
| 같은 품질 평균, 다른 응력·불량·설비 안전·비용 | 다중 지표 자격 실패 |
| 홀드아웃에서 효과 방향 반전 또는 비용 손실 | 승인 범위가 과도함. 더 좁게 검증하거나 폐기 |
| P2가 P0보다 현재 판정 계약에 위반하거나 120초 내 호출 절약/선택 개선을 보이지 못함 | 제품 배포 가설 실패; 연구 결과와 채택을 분리 |
| 정답 정비 O가 고장 상태를 해소하지 못함 | 조준이 아니라 시정조치 모델·계측·물리 모델 검증 우선 |

반증 기준은 F103 설계 제안이다. 유사한 실무적 근거는 ASTM의 사전 한계 기반 동등성, NIST의 확인 실험, INFICON의 명령과 실제 공정 및 SPC/규격의 차이, MathWorks의 독립 데이터 모델 비교이다. https://store.astm.org/e2935-26.html ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://www.inficon.com/media/4901/download/Technical-Note---Statistical-Process-Control-with-FabGuard.pdf?language=en&v=1 ; https://www.mathworks.com/help/ident/ug/compare-simulated-output-with-measured-data.html

## 8. 실무와 학술 방법의 간극 및 증거 수준

| 구분 | 확인된 범위 |
|---|---|
| 표준에서 확립 | 상태·진단·고장 형태·영향·조치 절차를 명시하는 지침, 시험 변경의 사전 한계 기반 비교, 설비 데이터와 생산성의 공통 언어 |
| 벤더가 실제로 제공 | 챔버/레시피별 감시, setpoint/actual 확인, step test와 응답 지표, paired equivalence test, 모델 검증용 데이터 분리, 생산 데이터 replay |
| 조건부 실증 | PVD split-lot 및 레시피/제품별 차이, ST 제품×챔버 제어 개선, 실제 CVD 두 입력·두 품질의 상충 |
| 실무의 간극 | 실제 공장 시정조치의 원시 반복 실험 자료, 경제 비용, 안전 승인, 장비·제품별 한계가 공개 사례에서 충분하지 않음 |
| 미확립 | AMS 피시본 가지 대체성 비율 및 보편 승인 한계, 표본 수, 개선률, 국제 표준의 직접 요구: not found |
| 이 연구의 제안 | 조치 자격 레지스트리, 별도 E0–E5 게이트, 현재 정책 및 독립 상태 비교, 승인된 쌍의 조건부 압축 |

근거: https://webstore.iec.ch/en/publication/26359 ; https://www.semi.org/en/products-services/standards/information_and_control ; https://store.astm.org/e2935-26.html ; https://www.mathworks.com/help/ident/gs/system-identification-workflow.html ; https://www.inficon.com/media/4770/download/Application-Note---Achieving-Process-Understanding-and-Real-time-Fault-Detection-on-a-PVD-Tool.pdf?language=ko&v=1 ; https://www.semiconportal.com/AECAPC/2015/abstract/MT-O-37.pdf ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri473.htm

추가 표준 검색에서 SAE, VDI 및 기타 산업 규정 중 AMS 가지 기반 레버 교환 가능성을 직접 정량화한 공개 조항은 확보하지 못했다(not found). FMEA 및 SEMI 표준을 대체성 보증으로 인용하지 않는다. 규격의 적합성 선언이나 인증은 이번 과제 범위 밖이다.

### 조사 한계 및 선택 사항

- Deep Research를 사용하지 않고 일반 채팅의 웹 검색으로 발행기관 카탈로그, 벤더 기술문서, 산업 사례 및 공개 자료를 조사했다. 학술 DB 전수 검색이나 업체 인터뷰는 아니다.
- AIAG/VDA의 공개 백서 p.5는 이미지로도 확인했다. 일부 PDF(Emerson, INFICON, ST)는 텍스트 원문과 반환된 표·그림 설명은 확인했으나 페이지 이미지 재조회가 cache miss로 실패했다. MIT ADI 학위논문 원문 페이지 재열기는 405로 막혀 공개 초록만 사용했다. PRONTO technical report는 429, 일부 UCI/Mendeley 페이지 원문 재열기는 cache miss였으므로 검색 반환의 공식 메타데이터와 공개 카탈로그 범위에서만 인용했다. ASTM 등 유료 전문 미확보.
- NIST의 공개 표·모델을 읽고 수치 대비 및 합성 paired 계산을 실행했다. PRONTO/UCI/Phan 원시 자료 ZIP과 Minitab MWX는 다운로드·검산하지 않았다. 실제 AMS 로그, 소스, 설비 시뮬레이션을 실행하지 않았으며 실제 홀드아웃 성능은 not found.
- 새로 정한 조치 자격 E0–E5, 모델 예시의 조치량·가상 오차·한계·n=24, 정책 팔 및 평가 지표는 실무 문헌을 참고한 본 연구의 선택이지 프로젝트 승인 사항이 아니다. 특히 예시의 σ 및 δ는 실공장 값이 아니다.
- 직접 대체성 연구가 부족하므로 실무에서 실제로 검증하는 절차와 가까운 표준·사례를 유추 적용했다. 이 한계를 감추지 않고 실행 승인과 연구 실험 승인을 분리한다.

## 9. 이 관점에서 우리 사례가 바뀌는 점 → 근거 URL

| 권고 | 지지하는 출처 URL |
|---|---|
| 피시본 가지는 진단 관계로 보존하고, 레버별 효과 확인과 자격 승인 기록을 별도로 둔다 | https://webstore.iec.ch/en/publication/26359 ; https://vda-qmc.de/wp-content/uploads/2024/04/VDA-QMC-White-Paper-FMEA-Englisch-24.pdf |
| 상태에 tool/chamber/product/recipe/step 및 실제 제어·승인 상태를 함께 저장한다 | https://www.semi.org/en/products-services/standards/information_and_control ; https://www.semiconportal.com/AECAPC/2015/abstract/MT-O-37.pdf |
| 센서 상관 대신 명령→actual→공정·품질 반응까지 확인한다 | https://www.inficon.com/media/4893/download/Technical-Note---FabGuard-Tool-Data-Sensor-for-Equipment-Data-Collection-and-Diagnostics.pdf?language=ja&v=1 ; https://www.emerson.com/is/content/emerson/en/final-control/isolation-valves/documents/control-valve-handbook-en-3661206.pdf |
| 설비 조준을 먼저 검증하고 같은 종류 설비를 잘못 정비하지 않도록 한다 | https://www.inficon.com/media/4863/download/Technical%20Note%20-%20Detecting%20Contamination%20in%20a%20Transfer%20Chamber%20by%20a%20CVD%20Chamber%20Using%20FabGuard.pdf?v=1 |
| 관리 한계·제품 규격·대체 한계를 분리하고 계측 적합성 검증 | https://www.inficon.com/media/4901/download/Technical-Note---Statistical-Process-Control-with-FabGuard.pdf?language=en&v=1 ; https://www.iso.org/standard/89276.html |
| 기준판 대비 짝 반응 차이 및 사전 동등성 한계 검정; 미확정은 병합하지 않는다 | https://store.astm.org/e2935-26.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/equivalence-tests/how-to/equivalence-test-with-paired-data/methods-and-formulas/test-mean---reference-mean/ |
| 다른 운전점·다중 출력·품질 조건에서 확인 실험을 한다 | https://www.itl.nist.gov/div898/handbook/pri/section4/pri473.htm ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm |
| 공개 DOE와 외부 자료로 반응 분석을 검증하되 진단 자료를 시정조치 대체성 데이터로 둔갑시키지 않는다 | https://zenodo.org/records/1341583 ; https://doi.org/10.24432/C5CW21 ; https://data.mendeley.com/datasets/r92bsc5ksw/2 |
| 현행 정책 대비 시간 예산·해결·경제 계약을 동일하게 평가하고, 오프라인 replay와 홀드아웃을 분리한다 | https://www.semiconportal.com/AECAPC/2015/abstract/MT-O-37.pdf ; https://www.mathworks.com/help/ident/ug/compare-simulated-output-with-measured-data.html |
