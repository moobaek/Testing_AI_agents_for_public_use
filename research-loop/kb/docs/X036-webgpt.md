---
id: X036-webgpt
question_id: X036
domain: factory-sim
source: webgpt
title: 알람 폭주와 작업자의 처리 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #13 — AMS 탐지 건수보다 작업자가 제때 처리할 수 있는 중요 알람이 무엇인지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X036 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X036 연구보고서 — 정확한 고장 탐지기가 운전원의 안전한 조치를 방해하는 조건: 알람 폭주, 대기열, 중요 경보 보존 및 짝지은 재생시험

- 조사 기준일: 2026-11-28.
- 적용 대상: TAKT 반도체 12단계 생산 시뮬레이터 및 AMS 진단·조치 추천 계층.
- 조사 방법: 일반 웹 검색으로 ISA, IEC, HSE, EEMUA, 미국 CSB, OPC Foundation, 학술논문·대학 저장소·공개 데이터 저장소를 교차 확인했다. Deep Research는 사용하지 않았다. 출처 URL은 각 관련 문단·표와 마지막 권고 표에 기재한다.
- 근거 구분: **[확립]** 공개 표준 범위·기관 지침·수학적 관계, **[실증]** 해당 연구 조건에서 관찰된 결과, **[관행/권고]** 산업 가이드의 관리 목표, **[제안]** TAKT용 신규 정의·알고리즘·판정 계약, **[not found]** 이번 검색에서 직접 확인하지 못한 자료. 표준의 존재와 표준 준수 인증은 다르다.
- 내부 출처: 사용자가 제공한 과제문 및 프로젝트 브리프 `01-FACTORY-SIM-BRIEF.md`(2026-11-28, 잠정 내부 계측). 이 자료에는 공개 URL이 없으므로 외부 논문의 결과로 표시하지 않는다. 내부 계측 이외의 데이터·실제 운전원 실험을 수행했다고 주장하지 않는다.

## 0. 요약 및 결정

**탐지의 정확성과 알람 시스템의 안전성은 서로 다른 성능이다.** 정확하게 검출된 이상이라도, 동시에 발생한 신호가 운전원의 처리 시간을 초과하거나, 하나의 고장에서 파생된 증상이 개별 대응 의무처럼 전달되거나, 필요한 조치가 중요 경보의 마감시각까지 완료되지 않으면 정확한 탐지기가 안전한 조치를 지원하지 못한다. HSE는 운전원이 평가·조치할 수 있는 시간과 인간의 처리 능력을 알람 설계에 포함하도록 권고한다. [HSE Alarm management](https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm), [HSE Control systems](https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm).

**[관행/권고]** HSE의 정상운전 장기 평균 목표는 10분당 1건 이하, 중대 이상 직후 첫 10분의 목표는 10건 이하이다. CSB가 공개 조사보고서에서 인용한 ISA-18.2의 권고도 10분당 평균 약 1~2건, 10건 초과 구간 비율 및 폭주 시간 비율 약 1% 미만을 제시한다. 이는 공정산업의 관리 목표이며, 모든 운전원에게 적용되는 절대적인 안전 한계가 아니다. [HSE Chemicals Sheet 6](https://www.hse.gov.uk/pubns/chis6.pdf), [CSB BP-Husky 2024, §4.3, Fig. 39](https://www.csb.gov/file.aspx?DocumentId=6275).

**[실증]** 학생 기반 파이프라인 실험에서는 10건에서 20건/10분으로 증가할 때 성능 저하가 뚜렷했다. 실제 파이프라인·정유 운전원 25명의 후속 실험에서는 25건과 30건/10분 조건에서 응답시간 차이가 유의했고, 우선순위 분류 화면의 평균 성능이 나았으나 화면 종류 간 통계적 유의성은 확인되지 않았다. 한편 가스화 공정 운전원 실험에서는 설비별 상세 표시와 반복 알람 처리, 대응 전략의 조합이 유망했다. [Uhack II, 2010, LSU](https://repository.lsu.edu/gradschool_theses/4148/), [Buddaraju, 2011, LSU](https://repository.lsu.edu/gradschool_theses/1105/), [Bullemer et al., 2011, ISA Automation Week](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/October%2031%202011%20-%20Towards%20Improving%20Operator%20Alarm%20Flood%20Responses%20Alternative%20Alarm%20Presentation%20Techniques.pdf).

**[제안]** AMS에서 우선 채택할 방향은 탐지 민감도를 낮추는 것이 아니라 다음과 같다.

1. 모든 검출 증거를 원장에 남기고, 사람에게 조치를 요구하는 알람만 별도 객체로 승격한다.
2. 센서 신호, 알람 발생, 원인 가설, 운영자 확인, 실제 조치, 물리적 해소를 서로 다른 시간·상태로 계측한다.
3. 공통 조치로 해결되는 종속 증상은 가역적인 사건 묶음으로 보여주되, 중요 경보는 묶음과 독립된 고정 영역에 즉시 표시한다.
4. 현재 가동 중인 기준판과 동일한 고장·시드·초기 상태를 사용해 비묶음/묶음 재생을 수행한다. 알람 수 감소만으로는 합격시키지 않는다. 중요 경보 숨김·새로운 미응답·마감 위반·조치 지연이 발생하면 기각한다.
5. AMS의 79초 what-if 계산은 사람의 대응 서비스 시간과 별도 자원으로 모델링하고, 즉시 필요한 안전 조치를 계산 결과에 종속시키지 않는다.

## 1. 프로젝트의 질문 재정의

### 1.1 기존 퍼널과 새로운 측정 대상

아래 수치는 외부 문헌이 아닌 과제문과 내부 브리프에서 주어진 잠정 결과이다.

| 단계 | 내부 결과 | X036에서 확인할 추가 질문 |
|---|---:|---|
| 이상 탐지 | 59/65 | 탐지된 증거 중 몇 개가 실제 운전원 알람으로 발화되는가? |
| 정확한 설비 | 14/71, 복수 허용 42/71 | 원인 순위 오류가 중요한 증상을 묶음 아래 숨기는가? |
| 정확한 원인 | 8/71 | 실제로 독립 조치가 필요한 고장 두 개를 하나로 합치는가? |
| 레버 연결 | 7/71 | 대응 방법이 없는 상태를 긴급 조치 요청처럼 표시하는가? |
| 실제 해소 | 0/81 | 보지 못한 것, 늦게 본 것, 잘못 대응한 것, 경제조건 실패를 구별했는가? |
| 직접 정비 실험 | 5/5 물리 해소 | 올바른 설비를 겨냥한 대응의 양성 대조군 |
| 최상위 설비 적중 | 16/92 | 1위 가설을 확정 원인으로 표시하거나 다른 경보를 억제하면 위험 |
| what-if | 약 79초/건, 결정 예산 120초 | 사람이 대기하는 시간과 컴퓨팅 시간을 분리 |
| 소모품·사람·사고·차량 | 승인된 정비로 추가 레버 부재, 또는 자연 종료 | 알람·정비 작업·경과 관찰·자연 종료를 구별 |

내부 브리프의 물리 해소와 경제 판정은 별개이며, 물리적으로 해소된 6건 중 5건이 경제조건에서 실패했다. 따라서 0/81 전체를 알람 폭주 탓으로 해석할 수 없다. 또한 62개 고정 시점과 81개 채점 이벤트 및 각 단계 분모가 다르므로, 행을 독립적인 동일 모집단으로 가정해 단계 비율을 곱하지 않는다.

**[제안]** 추가 퍼널을 설치한다. `ground_truth_response_obligation -> detected -> annunciated -> continuously discoverable -> noticed -> correctly understood -> correct action started -> effective action by deadline -> physically mitigated -> economically accepted`. 각 단계의 분모와 탈락 이유를 고정한다. 탐지가 충분했는데 사람이 놓친 경우와, 애초에 검출·레버 연결이 실패한 경우를 분리한다. 설계 근거: [HSE Alarm management](https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm).

### 1.2 어떤 때 과부하로 판단하는가?

[제안] 다음 세 가지가 각각 독립적인 실패 유형이다.

- **용량 과부하**: 시간 구간에 유입된 평가·대응 작업량이 가용 인력시간보다 큰 상태.
- **정보 과부하**: 화면의 표시 순서, 동시 카드 수, 중첩된 팝업, 반복음, 스크롤·탐색 때문에 중요한 상황을 알아차리지 못하는 상태. 대기열이 안정적이라도 발생할 수 있다.
- **마감 과부하**: 평균 처리능력이 충분하더라도 순간 폭주나 비선점 작업 때문에 단 하나의 중요 대응이 허용시간을 초과하는 상태.

안전 판정은 마지막 두 유형까지 포함해야 한다. 이 분류 자체는 TAKT의 운영 정의이며 표준에 그대로 등장하는 분류라고 주장하지 않는다. 근거: [HSE Control systems](https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm), [CSB 2024](https://www.csb.gov/file.aspx?DocumentId=6275).

## 2. 용어·상태·시각별 운전원 정보

### 2.1 표준과 용어 사전

ISA 공식 사이트에서 ANSI/ISA-18.2-2016, ISA-18.1-2024, TR18.2.3-2024(기초 설계), TR18.2.5-2022(모니터링·평가·감사), TR18.2.6-2012(배치·이산공정) 등의 목록을 확인했다. IEC 62682:2022 제2판의 공식 범위에는 연속·배치·이산공정이 포함된다. EEMUA 191은 2024년 제4판이 발간되었다. 유료 표준 전문의 인증 요구사항을 모두 열람한 것은 아니다. [ISA 공식 목록](https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards), [IEC 공식 서지 및 범위](https://webstore.iec.ch/en/publication/65543), [EEMUA 제4판](https://www.eemua.org/products/publications/print/eemua-publication-191).

| 용어 | 운용 정의 및 AMS에서의 표현 | 근거 |
|---|---|---|
| 이벤트(event) | 상태 전이, 정비 승인, 센서 임계값 통과, 사용자 입력 등의 시각이 있는 기록. 모두 알람일 필요는 없다. | https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |
| 알람(alarm, 경보) | 정상 범위를 벗어난 상황 중 지정 운전원이 적시에 평가하거나 대응해야 할 필요가 있는 신호. 단순 정상/비정상 분류 및 기록과 구별. | https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| 발생(activation) | 이상 조건이 참이 되는 전이. 실제 운전원에게 전달되는 시점과 별개로 기록. | https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 |
| 알림 발화(annunciation) | 운전원에게 청각·시각적으로 전달되는 새 알람. 발생했지만 억제된 신호, 상태 조회·화면 갱신과 구별. | https://webstore.iec.ch/en/publication/65543 |
| 확인(acknowledgment, ACK) | 사용자가 알람을 인지했음을 시스템에 기록하는 전이. ACK는 진단 성공, 대응 시작, 조건 해제 또는 해소의 증거가 아니다. | https://reference.opcfoundation.org/specs/OPC-10000-9/4.3 |
| 활성/정상 복귀 | 이상 조건의 현재 존재 여부. 정상 복귀와 ACK는 독립적으로 저장. | https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 |
| 상존 경보(standing alarm) | 특정 시각에 활성인 경보. 오래 지속되는 stale alarm과 혼동하지 않도록 지속시간 임계값은 별도 정의. 이번 보고서에서는 억제 포함/제외를 나눠 계수. | https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |
| 우선순위(priority) | 대응하지 않았을 때의 결과와 대응 시급성을 바탕으로 사전 합리화한 조치 순서. 모델 신뢰도, PCA 기여도, 원인 순위와는 별개. | https://www.hse.gov.uk/pubns/chis6.pdf ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| 일시 보류(shelving) | 운전원에 의해 통제되는 일시적 표시 억제. 종료 및 복원 조건이 있어야 함. | https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 |
| 설계 억제(suppressed by design) | 상태·설비 조건 등에 의한 시스템 측 억제. 단순 화면 접기와 구별. | https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 |
| 서비스 제외(out of service) | 정비 등으로 관리된 경보 제외 상태. 복구 시 관련 경보가 다시 활성화되도록 관리. | https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |
| 사건 묶음(incident group) | TAKT 제안: 공통 조치 가설 아래 복수 경보를 탐색하는 표현 단위. 원시 경보의 삭제·ACK 전파를 의미하지 않음. | https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |

용어 번역은 프로젝트 구현을 위한 임시 용어이며 KS/TTA 한국어 공식 역어 확인은 **not found**. OPC UA의 구현 상태와 공정산업 표준의 모든 용어를 동일시하지 않는다.

### 2.2 알람 생애와 전이

[제안] 각 발생 인스턴스 i에 대해 다음 정보를 저장한다. 알람 정의 ID와 발생 ID를 분리하여 같은 태그가 다시 발생했을 때 별도 인스턴스로 식별한다.

- A_i(t): 원시 이상 활성 여부(0/1).
- K_i(t): ACK 여부(0/1).
- S_i(t): 정상 전달, 설계 억제, 보류, 서비스 제외 중 하나. 필요한 경우 복수 원인을 별도 비트로 저장.
- V_i(t): 사람의 담당 화면에 실제 표시되는지 여부(0/1).
- G_i(t): 화면의 사건 묶음 ID 또는 null.
- P_i: 사전 결정된 대응 우선순위.
- action_state: 없음, 평가 중, 요청, 실행 중, 성공, 실패, 자연 종료, 미해결.
- alarm_source / equipment_id / process_step / owner / severity / consequence / deadline / reason / evidence_ids / policy_version.

| 사건 | 상태 전이 예시 | 운전원 화면 정책 |
|---|---|---|
| 조건 정상 | A=0, 이전 건 ACK 완료 | 불필요한 팝업 없음 |
| 신규 이상 | A:0→1, K=0 | 해당 담당자에게 발화, 미확인 표시 |
| ACK | A=1, K:0→1 | 활성 상태 유지, 확인자·시각 표시 |
| ACK 전에 정상 복귀 | A:1→0, K=0 | 미확인 복귀 이력 유지, 필요한 확인 의무는 삭제하지 않음 |
| ACK 후 정상 복귀 | A:1→0, K=1 | 활성 목록에서 종료; 이력은 유지 |
| 일시 보류/설계 억제 | S 변경 | 근거·기한·복원 조건을 별도 목록에 기록 |
| 조치 완료 | action_state 변경 | 물리 검증과 경제 검증 각각 기록 |

OPC UA Part 9의 활성·확인·보류·억제 상태 모델을 참고한 TAKT 운영 명세이다. 특히 ACK나 화면에서의 제거만으로 이상이 해소되었다고 추정하지 않는다. [OPC UA Part 9 §4.8](https://reference.opcfoundation.org/specs/OPC-10000-9/4.8), [§4.3](https://reference.opcfoundation.org/specs/OPC-10000-9/4.3), [§4.11](https://reference.opcfoundation.org/specs/OPC-10000-9/4.11).

### 2.3 시각 t에 운전원이 실제로 아는 정보

[제안] 평가에는 전지적 시뮬레이터 상태와 운전원 관측을 분리한다.

$$I_o(t)=\{x: t_{available}(x)\le t,\; permission_o(x)=1,\; delivered_o(x,t)=1\}.$$

여기서 o는 운전원, x는 신호·경보·진단 증거 등의 정보 항목, t_available은 계산·통신·렌더링 이후 사용 가능한 시각이다. 아직 발생하지 않은 고장, 미래 레버 성과, 비공개 주입 정답은 포함하지 않는다. 실제 뷰포트에 보이는 집합 V_o(t)는 I_o(t)의 부분집합이며, 상세 펼치기·검색으로 접근할 수 있는 정보와 자동으로 현재 화면에 노출되는 정보를 구별한다.

| 화면 계층 | 표시 내용(제안) | 금지 사항 |
|---|---|---|
| 고정 중요 경보 영역 | 미확인 및 활성 중요 경보 ID, 설비, 시각, 현재값, 임계값, 남은 조치 시간, 요구 대응 | 묶음 접기·일반 필터·스크롤에 의해 중요 경보가 사라지는 것 |
| 사건 카드 | 증상 수, 최초/최근 발생, 활성/미확인 수, 최대 우선순위, 가장 이른 마감, 대응 주체, 가설·불확실성 | 원인 1위 가설을 사실로 단정 |
| 상세 목록 | 자식 경보 각각의 현재 상태, 발생·ACK·복귀 시각, 원시 데이터, 별도 대응 요구 여부 | 묶음 ACK로 독립 중요 경보 ACK 처리 |
| 조치 카드 | 실행 가능한 레버, 기존 승인된 정비, 안전 제한, what-if 진행·예상 완료, 조치 후 효과 검증 | 없는 레버를 조작 가능한 것처럼 표시 |
| 억제/보류 목록 | 유형, 이유, 담당자, 시작·복귀 시간, 원시 상태 | 억제 건수를 원시 발생 원장에서 삭제 |
| 전체 상황 | 운영 상태, 담당 영역, 최근/장기 폭주, 잔존 경보, 데이터 품질 | 다른 영역의 긴급 경보가 라우팅 실패로 누락 |

기본 설계의 출처는 [HSE Alarm management](https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm), [OPC UA Part 9 §4.8](https://reference.opcfoundation.org/specs/OPC-10000-9/4.8), [IEC 62682:2022 공식 범위](https://webstore.iec.ch/en/publication/65543)이다. 정확한 TAKT 화면의 구성은 신규 제안으로서 실제 운전원 검증이 필요하다.

## 3. 알람 도착률·서비스 대기열·폭주·누락 수식

### 3.1 세 원장과 두 시계

[제안] (a) 원시 이상 발생 원장 R, (b) 운전원에게 실제 전달된 알림 원장 A, (c) 평가 및 대응 작업 원장 J를 분리한다. 하나의 실제 고장이 여러 알람을 만들 수 있고, 하나의 공통 조치가 여러 종속 증상을 해소할 수 있다. 반대로 한 개의 카드 안에 독립적인 조치가 여러 개 있을 수 있다. 따라서 단순히 A가 감소해도 J가 감소했다고 단정할 수 없다.

시간은 기본적으로 실제 운전 상황을 재현하는 simulated seconds 단위로 정규화하되, 실제 화면 렌더·what-if 계산은 wall-clock seconds를 기록한다. 재생 배속을 r(시뮬레이션 초/벽시계 초)라고 하면 대응 모델의 시간이 어느 시계에 속하는지 명시해야 한다. 예를 들어 79초의 계산 중 실제로 시뮬레이션이 진행될 때만 79r 시뮬레이션 초가 경과한다. 정지 상태의 오프라인 계산에서는 다르다. 사람에 대한 120초 결정 예산인지 계산 예산인지도 구분한다. 이산공정에 대한 외부 기준: https://webstore.iec.ch/en/publication/65543 ; 시간 매핑 자체는 TAKT 신규 명세.

### 3.2 발생률과 폭주 지표

T는 유효 관측 시간(초), a_i는 각 전달 알림의 최초 발화 시각(초)이다. 재발화가 실제 새로운 알림으로 표시되는 경우 그 인스턴스도 포함한다. ACK, 단순 화면 갱신, 정상 복귀 로그는 기본 발생률에서 제외하고 별도로 집계한다.

$$N_A(u,v)=\sum_i \mathbf{1}\{u\le a_i<v\},\quad \hat\lambda_A=N_A(0,T)/T.$$

$$R_{600}(t)=N_A(t-600,t),\quad R_{peak}=\max_t R_{600}(t).$$

$$B_j=N_A(600j,600(j+1)),\quad F_{bins}=\frac{\sum_{j=0}^{m-1}\mathbf{1}\{B_j>10\}}{m},\quad m=\lfloor T/600\rfloor.$$

고정 10분 구간 비율 F_bins와 이동창 R_600를 분리한다. 고정 구간의 경계에서 폭주가 둘로 쪼개질 수 있으므로 이동창 최대값도 보존한다. 불완전한 말단 구간은 분리 보고하고, 앞부분 관측이 없는 이동창은 표시한다.

[제안] 폭주 상태 f(t)는 이동 10분창 건수가 10을 초과할 때 1로 진입하고, 5 미만이 되면 0으로 복귀하는 히스테리시스를 사용한 실험 팔을 정의할 수 있다. 이 5는 이번 구현의 명시적인 비교용 파라미터이며 표준의 최신 규범값이라고 주장하지 않는다. 별도로 히스테리시스 없는 f_0(t)=1{R_600(t)>10}도 산출한다. 폭주 연속 구간 I_k의 길이를 d_k라고 두면:

$$F_{time}=\frac{1}{T}\int_0^T f(t)\,dt=\frac{\sum_k d_k}{T}.$$

각 구간별 폭주 수 K, 지속시간 d_k, 구간 내 신규 알림 건수 N_A, 구간 중 최대 R_600, 최장 지속시간 max d_k, 교대조별 F_time을 보존한다. 이 정의는 반개구간·가용기간을 명시한 TAKT 계측 구현이다. 폭주 수·길이·알람 건수·피크율을 함께 분석하라는 근거: [CSB 2024 §4.3.3, Fig.39](https://www.csb.gov/file.aspx?DocumentId=6275).

상존 경보:

$$S_{raw}(t)=\sum_i A_i(t),\quad S_{visible}(t)=\sum_i A_i(t)V_i(t).$$

$$\bar S=T^{-1}\int_0^T S(t)\,dt,\quad S_{stale}(t;\tau)=\sum_i A_i(t)\mathbf{1}\{t-a_i^{raw}\ge\tau\}.$$

a_i^raw는 조건 최초 활성 시각, τ는 사전 정의한 상존 기간(초). 모든 상존 건과 장기 상존 건을 따로 보고하고 억제 중인 상존 경보는 S_raw에 남긴다. τ의 반도체 AMS 적정값은 **not found**. Chattering은 동일 태그의 짧은 반복 활성·복귀, fleeting은 짧게 나타나 사라지는 발생으로 운영 정의하고, 창·지속시간 임계값을 기록한다. 반복 상위 태그 비중 = 상위 k개 태그의 발화수 / 전체 발화수; k는 분석 설정이며 10개 예시는 [Reising & Montgomery 2005](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/February%2028%202005%20-%20Acheiving%20Effective%20Alarm%20System%20Performance%20Benchmarking.pdf)에 근거한다. HSE도 상존 및 반복 경보와 반응시간을 모니터링할 것을 권고한다: https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm.

측정 단위는 설비 개수가 아니라 **실제로 같은 운전원에게 도달하는 콘솔/책임 범위**이다. 여러 콘솔이 같은 사람에게 배정되면 합치고, 같은 경보를 두 명이 받으면 각자의 부하와 전체 유일 경보를 구별한다. 기준: [Reising & Montgomery 2005, §2](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/February%2028%202005%20-%20Acheiving%20Effective%20Alarm%20System%20Performance%20Benchmarking.pdf).

### 3.3 대기열 용량 모델

[확립] 단일 FCFS 서버를 생각한다. λ는 작업 도착률(건/초), S는 서비스 시간(초/건), μ=1/E[S]는 평균 처리능력(건/초), ρ=λE[S]는 무차원 부하이다. 정상상태 안정성에 필요한 조건은 ρ<1이다. 동일한 능력의 c명이 완전히 공유되는 이상적 풀이라면 평균 가용능력은 cμ이나 실제 설비 담당·기술·권한 제약은 별도로 고려한다.

Little의 법칙:

$$L=\lambda W,\qquad L_q=\lambda W_q.$$

L은 시스템 내 평균 작업수, W는 도착부터 서비스 종료까지 평균 시간, L_q는 대기 중 평균 작업수, W_q는 대기시간. 정상상태에서 동일한 모집단과 단위, 유한한 평균 등 전제가 필요하다. John D. C. Little (1961), *Operations Research* 9(3), 383–387, A Proof for the Queuing Formula: L=λW, 원문 https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/9/2055/files/2020/05/ContentServer.pdf ; DOI https://doi.org/10.1287/opre.9.3.383.

M/M/1(포아송 도착, 지수 서비스, 독립, 한 서버, 정상상태, FCFS)에서는:

$$W_q=\frac{\rho}{\mu-\lambda},\quad W=\frac{1}{\mu-\lambda},\quad P(W>d)=e^{-(\mu-\lambda)d}\quad(d\ge0).$$

M/G/1(일반 독립 서비스 분포)에서는 Pollaczek–Khinchine 평균 대기식:

$$E[W_q]=\frac{\lambda E[S^2]}{2(1-\rho)},\quad E[S^2]=Var(S)+E[S]^2.$$

출처: Dimitri Bertsekas, Robert Gallager, *Data Networks*, Chapter 3, MIT 공개 교재 https://web.mit.edu/dimitrib/www/Queueing_Data_Nets.pdf ; J. Virtamo, Queueing Theory, M/G/1 강의자료 https://www.netlab.tkk.fi/opetus/s383143/kalvot/E_mg1jono.pdf.

[해석] ρ가 1에 가까워질수록 평균 대기시간이 커지고 서비스 시간 분산도 부담을 증가시킨다. 하지만 고장 연쇄는 상관된 다발 도착이고, 중요 경보 우선처리·업무 전환·계산 대기가 존재한다. 위 지수 꼬리 확률을 실제 AMS 중요 경보 누락률로 사용하면 안 된다. 포아송 기준선은 단위·모델 sanity check에만 사용한다.

[제안] 복수 운영자 및 다발 도착에는 사건 단위 이산 대기열을 기본으로 한다. t_k 간격 Δ 동안 도착한 작업 집합 J_k, 가용 운전원 수 c_k, 기타 업무로 소비한 시간 b_k(인력·초), 전환 비용 h_k(인력·초)라 두자.

$$U_{k+1}=\max\{0,U_k+\sum_{i\in J_k}s_i+h_k-(c_k\Delta-b_k)\}.$$

U는 잔여 인력·초의 이상적 공유 작업량, s_i는 평가·대응에 필요한 인력·초이다. 도착·서비스 순서와 자원 제약이 있으므로 이 식은 구간 작업량 경보용 근사이며, 실제 마감 판정은 작업별 시각을 계산하는 DES로 한다. 한 서버 FCFS 정렬 작업의 정확한 재귀는:

$$b_i=\max(a_i,c_{i-1}),\quad c_i=b_i+s_i,\quad w_i=b_i-a_i.$$

여기서 b_i는 서비스 시작, c_i는 종료, w_i는 대기시간(초). 우선순위·선점·비선점·작업 취소는 이벤트 스케줄러로 별도 구현한다. 중요 작업은 독립 큐에서 우선 배정하되, 중단할 수 없는 안전 조치는 강제 선점하지 않는다. 기준 모델을 확장하는 설계이며 공정 안전 절차를 대신하지 않는다.

[제안] 특정 마감 구간 [u,v] 안에 모두 release되고 완료되어야 하는 의무 집합 J(u,v)에 대해, 이상적인 공유 서비스에서도

$$\sum_{i\in J(u,v)}s_i > \int_u^v c_{available}(t)dt$$

라면 그 모든 작업을 해당 구간에 완료할 수 없다. 이는 필요조건 위반을 보이는 단순 작업량 증명이다. 반대 부등식이 성립해도 설비 접근성·선점 불가·다중 자원 등의 조건으로 실패할 수 있다. 따라서 10분 알람 수 이하라도 매우 긴 대응 두 개 또는 짧은 마감의 중요 작업 하나 때문에 실패할 수 있다.

### 3.4 조치 시각과 중요 경보 누락

[제안] 각 독립 대응 의무 i에 다음 시각을 기록한다(초, 같은 시간 기준).

| 기호 | 의미 |
|---|---|
| t0_i | 주입/실제 이상 시작(평가에만 사용) |
| td_i | 검출 알고리즘이 증거 생성 |
| ta_i | 담당자에게 경보 전달 |
| tv_i | 실제 뷰포트에서 식별 가능해진 시각 |
| tn_i | 운전원이 알아차린 시각(실험에서 관찰, ACK와 다름) |
| tk_i | ACK 시각 |
| tb_i | 적절한 평가 또는 대응 작업 시작 |
| tx_i | 올바른 조치 실행 시각 |
| te_i | 조치가 물리적으로 유효해진 시각 |
| tr_i | 실제 조건 복귀 |
| d_i | 독립 위험 분석에서 정한 최종 유효 대응 마감 |

$$D_{det}=t_d-t_0,\quad D_{announce}=t_a-t_d,\quad D_{visible}=t_v-t_a,\quad D_{notice}=t_n-t_a,$$
$$D_{ack}=t_k-t_a,\quad D_{action}=t_x-t_a,\quad D_{effective}=t_e-t_0,\quad slack_i=d_i-t_{e,i}.$$

마감이 실행 시각인지 물리적 유효 시각인지는 조치별 사전 계약에 지정한다. 기본 제안은 위험 회피에 실제 효과가 필요한 경우 te를 사용한다. 사람이 보았다는 증거 없이 화면에 표시되었다고 인지 시각을 기록하지 않는다. 조치가 원래 필요 없던 자연 종료는 대응 의무 집합에서 제외하되 종료 분류가 사후 성능 조작이 되지 않도록 사전 주입 라벨·위험 조건으로 결정한다.

C는 독립적인 중요 대응 의무의 정답 집합(모든 팔 공통), y_i는 d_i까지 적절한 효과가 있었으면 1, 그렇지 않으면 0이다.

$$M_{critical}=\frac{\sum_{i\in C}(1-y_i)}{|C|},\qquad y_i=\mathbf{1}\{correct_i=1\land t_{e,i}\le d_i\}.$$

$$M_{hidden}=\frac{\sum_{i\in C}\mathbf{1}\{\exists t\in[t_{a,i}^{required},t_{end,i}^{required}]: V_i(t)=0\}}{|C|}.$$

V_i는 해당 담당자가 별도 묶음 탐색 없이 중요 경보와 조치 필요성을 식별할 수 있는 상태이다. required 구간은 적절한 발화가 요구되는 시점부터 승인된 해결·정상 종료 등 사전에 정의한 해제 조건까지이며, ACK 하나로 구간이 끝나지 않는다. 탐지 실패·통신 장애·UI 숨김은 서로 다른 이유 코드로 남긴다. 실제 눈에 띄지 않은 것(noticed miss)과 표시가 불가능한 것(visibility miss)은 별개로 산출한다. 분모 |C|=0이면 not applicable, 0%로 계산하지 않는다.

기존 문헌의 반응시간 측정은 주로 발화부터 ACK·응답까지이지만, 이 보고서의 개별 마감/누락 산식은 HSE 원칙을 구체화한 신규 평가 계약이다. [HSE](https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm), [Buddaraju 2011](https://repository.lsu.edu/gradschool_theses/1105/).

## 4. ISA/HSE 및 산업 실증: 수치의 의미와 전이 한계

### 4.1 지침의 정확한 적용

| 지표 | 확인된 관리 목표/근거 | 해석 |
|---|---|---|
| 정상운전 장기 평균 | HSE ≤1건/10분 | 인당 책임 범위, 단일 고장당 아님 |
| 이상 직후 최초 10분 | HSE ≤10건 | 이상 발생 후 최초 구간, 일반 평균과 별개 |
| 시간당 평균 | CSB가 인용한 ISA 약 6건(매우 수용 가능) / 약 12건(최대 관리 가능) | 권고, 안전 보증 아님 |
| 10분당 평균 | 같은 표 약 1건 / 약 2건 | 시간당 기준과 같은 단위 환산 |
| 10분 구간 중 10건 초과 | 약 1% 미만 | 고정 구간 비율, 연속 폭주 시간과 다름 |
| 최대 10분 건수 | ≤10 | 이상적인 목표 |
| 폭주 시간 비율 | 약 1% 미만 | 단일 긴 폭주를 가릴 수 있음 |
| 우선순위 분포 | HSE 약 3개 우선순위; 높음/중간/낮음 5/15/80% 예시 | 예시 분포이지 위험 등급을 할당량에 맞추라는 규칙이 아님 |
| 상존 경보 | HSE는 건수·지속시간을 계측하도록 권고 | 제4판의 상세 수치 기준은 원문 확인 not found |
| 모니터링 기간 | CSB의 ISA 인용 표: 최소 30일 데이터 | 짧은 시뮬레이션을 월간 적합성으로 과장하지 않음 |

출처: [HSE Better alarm handling, pp.1–2](https://www.hse.gov.uk/pubns/chis6.pdf), [CSB BP-Husky report 2024, Figure 39](https://www.csb.gov/file.aspx?DocumentId=6275), [HSE Control systems](https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm). 수치들은 공개 기관 자료를 읽어 확인했으며 ISA/EEMUA 최신 유료 전문의 세부 조항 전부를 독립 검증한 것이 아니다.

CSB는 월 1% 미만이라는 목표를 만족하더라도 장시간 폭주가 한 교대조에 집중될 수 있다는 문제를 지적했다. 예를 들어 30일 × 24시간 × 0.01 = 7.2시간이다. 따라서 월평균이나 짧은 한 판의 평균만으로 안전성 판단을 하지 않는다. [CSB §4.3.3](https://www.csb.gov/file.aspx?DocumentId=6275).

### 4.2 실제 보고된 부하와 대응 성능

| 원문·연도·장소 | 실증 결과 | 한계 |
|---|---|---|
| HSE, Better alarm handling, Chemicals Sheet 6; 1994 Milford Haven 정유시설 사고 조사 기반 | 운전원 2명에게 11분 동안 275개 경보가 주어진 사례. 우선순위, 화면 이해 및 훈련 부족이 함께 지적됨. | 비정상 상황의 사례로 인과효과 크기나 일반 최대 용량은 추정 불가. https://www.hse.gov.uk/pubns/chis6.pdf |
| U.S. Chemical Safety and Hazard Investigation Board, 2024, Investigation Report 2022-01-I-OH, BP-Husky Toledo Refinery | 장시간의 경보 폭주 및 누락·의사소통 오류를 사고 기여 요인으로 조사. 보고된 평균 254.50건/시간 및 약 12시간 동안 3,712건의 기록. | 보고서의 집계 시간·범위가 다른 숫자를 같은 분모로 환산하지 않음. https://www.csb.gov/file.aspx?DocumentId=6275 |
| Dal Vernon C. Reising, Tim Montgomery (2005), 20th Annual CCPS International Conference, Achieving Effective Alarm System Performance | 정유·석화 37개 고유 콘솔 중 약 1/3이 정상운전 목표를 달성했고 추가 약 1/4은 1~2건/10분 수준. 이상 상황 목표에 근접한 것은 2/37. | 참여사 자료, 무작위 대표 표본 아님; 40개 표시 자료와 37개 고유 콘솔을 구분. https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/February%2028%202005%20-%20Acheiving%20Effective%20Alarm%20System%20Performance%20Benchmarking.pdf |
| Glen David Uhack II (2010), LSU 석사논문, Empirically evaluating and developing alarm rate standards for liquid pipeline control room operators | 39명, 10개 반복 시나리오; 시간순·우선순위 분류 비교. 10→20건/10분 조건의 성능 저하, 분류형 화면의 ACK·응답시간 개선. | 학생 중심 시뮬레이션; 반도체 운전원에 그대로 외삽 불가. https://repository.lsu.edu/gradschool_theses/4148/ ; https://centerforoperatorperformance.org/projects/alarm-rates-i |
| Dileep Buddaraju (2011), LSU 석사논문; Buddaraju, Harvey, Knapp (2011), 61st Annual IIE Conference and Expo Proceedings | 현직 파이프라인·정유 운전원 25명, 1시간 시나리오, 15/20/25/30건/10분 일부 화면 조합. 25와 30에서 응답시간 유의차. 분류형 평균 우세였지만 화면 간 차이는 통계적으로 유의하지 않음. | 시나리오·경험·화면별 비교가 제한됨. 30건까지 안전하다는 증명이 아님. https://repository.lsu.edu/gradschool_theses/1105/ ; https://repository.lsu.edu/mechanical_engineering_pubs/1489 |
| Dal Vernon C. Reising, Joshua L. Downs, Danni Bayn (2004), Proceedings of the Human Factors and Ergonomics Society Annual Meeting 48(10), 1189–1193 | KLM과 Markov 분석으로 기존 관리 목표의 인적 성능 근거를 검토. 후자의 평균 응답시간 모델 추정 약 49초. | 모델 추정, 실제 지속 가능한 작업시간이나 안전 보장 아님. https://doi.org/10.1177/154193120404801009 ; 2005 벤치마크 원문 https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/February%2028%202005%20-%20Acheiving%20Effective%20Alarm%20System%20Performance%20Benchmarking.pdf |
| Peter T. Bullemer, Mischa Tolsma, Dal Vernon C. Reising, Jason C. Laberge (2011), ISA Automation Week | Sasol 가스화 공정 현직 콘솔 운전원 16명, 과거 알람 기반 12개 10분 재생. 평균 146건/10분, 85~316건, 고유 경보 평균 25개. 반복 알림 완화와 설비 중심 탐색·훈련이 유망. | 실제 조작 대신 해석 응답 양식 사용, 탐색적 통계(유의수준 p<.10, 일부 경향 p<.20), 소표본. https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/October%2031%202011%20-%20Towards%20Improving%20Operator%20Alarm%20Flood%20Responses%20Alternative%20Alarm%20Presentation%20Techniques.pdf |

Uhack와 Buddaraju 자료는 대학 저장소의 저자 초록을 열어 수치와 결과를 확인했다. 전체 원자료·개별 시험 응답 시각은 **not found**. Reising 2004의 상세 서비스 시간 분포도 **not found**. 이들 논문 숫자로 TAKT의 작업당 서비스 시간을 교정했다고 주장하지 않는다.

### 4.3 과학적 합의와 불확실성

- **[확립/지침]** 알람은 사람의 조치를 지원해야 하며, 필요 없는 상황은 기록 계층으로 분리한다. 출처: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm.
- **[실증]** 알림 부하 증가가 일부 공정 모사 실험에서 반응시간·정확도 저하와 연관되었으며, 표현 방식에 따른 차이가 관찰되었다. 출처: https://repository.lsu.edu/gradschool_theses/4148/ ; https://repository.lsu.edu/gradschool_theses/1105/.
- **[관행]** 1건/10분, 이상 시 10건/10분은 출발점으로 유용하다. 그러나 실제 처리능력의 불변 상한이나 알람 하나에 정확히 60초가 필요하다는 법칙은 아니다. 출처: https://centerforoperatorperformance.org/projects/alarm-rates-i ; https://doi.org/10.1177/154193120404801009.
- **[불확실]** 우선순위에 따른 분류와 원인 기반 그룹화는 서로 다른 개입이다. 설비별 탐색이 유망하다고 해서 자동 원인 병합에 안전성 근거가 자동으로 따라오는 것은 아니다. 출처: https://repository.lsu.edu/gradschool_theses/1105/ ; https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/October%2031%202011%20-%20Towards%20Improving%20Operator%20Alarm%20Flood%20Responses%20Alternative%20Alarm%20Presentation%20Techniques.pdf.
- **[not found]** 반도체 12단계 공정 전체에서 운전원 1인당의 안전한 최대 알람률, 역할별 서비스시간 분포, AMS 수준의 원인 정확도와 묶음 위험 사이의 보편적 함수, 묶음 화면의 허용 지연(초). 제약을 현장 위험평가와 실험으로 정해야 한다.

### 4.4 공정산업에서 반도체로 옮길 때

IEC 공식 범위는 이산 및 배치 공정까지 포함하지만 구현은 공정 유형에 따라 달라질 수 있다. [IEC 62682:2022](https://webstore.iec.ch/en/publication/65543). EEMUA 역시 다른 산업 적용 시 해석이 필요하다는 취지를 밝힌다. [EEMUA 191 제4판](https://www.eemua.org/products/publications/print/eemua-publication-191).

[제안] 반도체 AMS에서 다음 조건을 별도로 검증한다.

| 전이 요소 | 공정산업 기준선에서 TAKT로 옮길 때의 가설/실험 |
|---|---|
| 운전원·정비 역할 | 전 공정 통합 콘솔 1명 모델과 장비군별 운영자·정비사 분리 모델을 각각 측정. 무조건 설비별 1인 처리로 가정하지 않음. |
| 공정 단계 | idle/off/ramp/full 및 레시피 단계마다 유효한 경보·조치가 다를 수 있으므로 상태별 계측. |
| 안전과 품질 | 인명·환경·설비 안전 의무와 제품 품질·수율·경제적 이상을 별도 우선순위/마감 계약으로 처리. |
| 물질 흐름 | 상류 이상이 후공정 수율·대기열 증상으로 퍼지는 상황에서 동일 원인 가설과 독립 위험 신호를 구별. |
| 자연 종료 | 사람이 지나가거나 차량이 잠시 지연된 사례는 자연 종료와 실제 조치 효과를 혼동하지 않음. |
| 독립 보호 | 경보 표시 계층이나 AMS 추천 실패가 독립적인 인터록·보호계통의 기능을 변경하지 않도록 설계. |
| 계산 | 판단 예산 안에 what-if가 끝나지 않을 수 있으므로 사전 정의된 안전 대응과 최적화 추천을 분리. |

마감·역할별 실제 숫자는 **not found**. 위 표는 실험 가설이며 반도체에 대한 외부 실증 결과가 아니다. 독립 보호 및 대응 설계의 근거: https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm.

## 5. 공개 예제·알람 순서 데이터·생성기

### 5.1 공개 데이터 및 연구 구현

| 자료 / 저자·연도·출처 | 확인한 데이터/방법 | TAKT에서의 활용 및 제약 |
|---|---|---|
| Diego Tosato, Davide Dalle Pezze, Chiara Masiero, Gian Antonio Susto, Alessandro Beghi (2022), Alarm logs of industrial packaging machines, IEEE DataPort / University of Padova | 실제 산업 포장 장비 20대, 2019-02-21~2020-06-17, 알람 코드 154종. 원시 CSV는 코드·시각·장비 ID, ZIP과 Python 전처리 파일이 공개 저장소에 CC BY 4.0으로 표시됨. https://researchdata.cab.unipd.it/1031/ ; https://doi.org/10.21227/nfv6-k750 | 실제 이산 생산설비의 폭주·빈도·재생·묶음 스트레스에 유용. ACK·사람 대응·위험 마감·원인 정답은 공개 설명에서 not found. 저장소 직접 open은 timeout, 검색 인덱스의 저장소 원문 상세를 확인했고 ZIP은 내려받아 검사하지 못함. |
| Diego Tosato, Enrico Convento, Chiara Masiero, Gian Antonio Susto, Alessandro Beghi (2022), PIADE Dataset, Zenodo | 포장설비 5대의 생산 구간, 장비·정지 이유·생산수·지속시간. https://zenodo.org/records/7071747 ; https://doi.org/10.5281/zenodo.7071747 | 운영 상태별 알람 분류 및 정지/정상 복귀 연결에 유용. 알림 발화 시각과 ACK 전이의 완전한 원장인지는 not found. |
| Gianluca Manca (2020), Tennessee-Eastman-Process Alarm Management Dataset, IEEE DataPort; Manca, Fay (2021), IEEE Access 9, Detection of Historical Alarm Subsequences Using Alarm Events and a Coactivation Constraint | 시뮬레이션 이상과 활성/복귀 및 공정 상태, 연결·임계값·주입 정답으로 연쇄 검증. 논문 §IV에서 활성 경보 7,343건(활성 원인 교란 단계 4,860, 정상화 단계 2,483) 보고. https://doi.org/10.21227/326k-qr90 ; https://doi.org/10.1109/ACCESS.2021.3067837 ; 공개 논문 전문 https://d-nb.info/137864901X/34 | 사건 경계·독립 동시 고장·복귀 이후 증상 병합 검증에 적합. 논문 원문 확인, DataPort DOI 접근은 이번 환경에서 차단되어 실제 다운로드·데이터 라이선스 확인 not found. 인간 응답 실험 자료 아님. |
| Gianluca Manca, Franz Christopher Kunze (저장소에 확인된 creator 표기, 2025), Fluid Catalytic Cracking (FCC) Alarm Dataset, Ruhr University Bochum ReSeeD | 16종 이상 ×100 실행 = 1,600개 시뮬레이션; 60초 해상도; 57개 알람 상태, 25개 공정 변수, 11개 밸브 위치, 15개 교란/환경 변수; CC BY 4.0 표시. https://rdms.rd.ruhr-uni-bochum.de/concern/datasets/2v23vv393?locale=en ; https://doi.org/10.60517/2v23vv393 | 복수 설비의 알람 활성 시계열, 고장종류별 짝지은 변형. 60초 이내 발생 순서·정확한 알림 시점 및 ACK를 역추정하지 말 것. 직접 접속은 timeout/502, 저장소 검색 원문 확인; 실제 파일 검사 not found. |
| Matthieu Lucke, Moncef Chioua, Chriss Grimholt, Martin Hollender, Nina F. Thornhill (2019), Journal of Process Control 79, 56–71, Advances in alarm data analysis with a practical application to online alarm flood classification | 가스·오일 분리 공정 사례를 이용한 알람 이벤트열과 이진 활성 시계열 비교 및 온라인 분류 접근. https://doi.org/10.1016/j.jprocont.2019.04.010 ; https://spiral.imperial.ac.uk/entities/publication/952c14a8-5916-431f-afbe-3d1131caab12 | AMS 패턴 구간에 이벤트 순서와 활성 상태를 별도 입력하는 근거. 대학 저장소의 논문 초록·서지 확인, 원시 산업 로그의 공개 다운로드 not found. |
| Gianluca Manca et al., AFC-RobustBench 및 AFC-FullBench(2026 저장소 표기) | 온라인 접두 구간·교란 강건성 비교 및 완성 에피소드 분류 구현. https://github.com/GianMan89/afc-robustbench ; https://github.com/GianMan89/afc-fullbench | 누락·허위 이벤트·시각 불확실성·탐지 지연의 스트레스 시험 참고. FullBench는 README상 MIT, 전체 에피소드 분류 전용이며 원시 데이터 미포함. 저장소 README 확인, 코드를 실행하지 않음. |

Manca & Fay 2021은 긴 상존 경보가 공활성 조건을 통해 관계없는 하위 시퀀스까지 병합할 수 있다는 한계를 설명한다. 그 반대로 병합 임계값이 너무 크면 하나의 실제 상황을 쪼갤 수 있다. 이는 TAKT의 인과 가설 없이 시간적 동시 발생만으로 알람을 묶는 위험을 직접적으로 보여주는 알고리즘적 근거다. https://d-nb.info/137864901X/34 (특히 §III~IV).

추가로 HSE의 [Better alarm handling](https://www.hse.gov.uk/pubns/chis6.pdf)은 산업 현장의 개선 사례를, Bullemer 등의 [ISA Automation Week 연구](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/October%2031%202011%20-%20Towards%20Improving%20Operator%20Alarm%20Flood%20Responses%20Alternative%20Alarm%20Presentation%20Techniques.pdf)는 실험적 설비 영역 표시 사례를 제공한다. CSB의 [BP-Husky 조사 보고서](https://www.csb.gov/file.aspx?DocumentId=6275)는 실제 폭주 시계열을 요약한 도표를 제공한다. 다만 이 그림을 이벤트별 원시 CSV나 대응 정답 원장으로 간주할 수는 없다.

**[not found]** 반도체 공장 전체에서 (i) 밀리초/초 단위 원시 알람, (ii) 중요도/상태/ACK, (iii) 실제 운전원 인지와 조치, (iv) 독립 고장 정답 및 안전 마감, (v) 동일 고장 묶음/비묶음 조건의 관찰 자료가 모두 공개된 데이터셋. 위 공개 데이터로는 알고리즘의 일부만 검증할 수 있다.

### 5.2 TAKT의 최소 합성 연쇄 생성기

[제안] 외부 공개 데이터와 별도로, 시뮬레이터의 고장 주입 기능에서 같은 원인을 복수 증상으로 확장한 정답 로그를 생성한다. 다음 명세는 테스트용으로 만든 것이며 경험적으로 검증된 사람 행동 모델이 아니다.

원인 c에 대해 발생 시각 t_c, 공정 그래프의 경로 p, 개별 전파 지연 δ_e, 센서 지연 η_i를 지정한다.

$$t_i^{raw}=t_c+\sum_{e\in p(c,i)}\delta_e+\eta_i,\quad \delta_e,\eta_i\ge0.$$

같은 설비의 정상 신호가 임계값 주변을 반복 횡단하는 테스트에서는 y_i(t)=x_i(t)+ε_i(t), 상향 임계 θ_i, 복귀 임계 θ_i-h_i를 사용한다. 연속 활성 조건의 길이가 설정된 on-delay 이상일 때 발화 후보로 등록하되 중요 경보가 해당 지연을 허용하는지는 별도 검증한다.

| 생성 유형 | 설정할 항목 | 목적 |
|---|---|---|
| 단일 고장-다중 센서 | 동일 cause_id, 1~여러 증상, 공통 action_id | 진짜 중복의 묶음 |
| 독립 동시 고장 | 근접 시각의 서로 다른 cause_id·action_id | 거짓 병합 방지 |
| 희귀 중요 경보 | 낮은 우선순위 다발 도중 독립 중요 경보 도착 | 중요 경보 노출·마감 보존 |
| 반복 경보 | 지속·간격·진폭을 조절한 활성/복귀 반복 | 중복·재발 구분 |
| 상존 경보 | 긴 유지시간, 이전 교대조로부터 인계 | 무한 연결로 인한 병합 방지 |
| 정상 상태 전이 | off/idle/ramp/full 또는 레시피 전환 | 상태 인식·안전한 복원 |
| 자연 종료 및 정비 승인 | 조치와 무관한 종료, 이미 승인된 정비 | 허위 조치 성공 방지 |
| 누락·지연·재정렬 | 동일 난수 키로 로그 교란 | 온라인 가설과 복원 강건성 |
| 계산 자원 경쟁 | what-if 중 새 중요 경보, 다중 요청 | 대기·취소·타임아웃 |

참고 근거: [TEP 데이터 생성과 공활성](https://d-nb.info/137864901X/34), [HSE 알람 처리 기법](https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm), [AFC-RobustBench](https://github.com/GianMan89/afc-robustbench). 실제 지연·진폭·상관 분포는 사용자 로그에서 추정하며, 이번 보고서에서 실측 범위 **not found**. 합성 파라미터는 실험 입력이지 관측치가 아니다.

## 6. AMS 묶음 정책: 구현 가능하되 진단 실패를 숨기지 않는 설계

### 6.1 사건 카드는 조치 단위, 고장 가설은 증거 단위

[제안] AMS의 기존 흐름(운전 상태→정보 구간→패턴→PCA 대표 센서→순위→피시본→확률 트리→최적 경로→레버)을 그대로 보존한다. 이후에 경보 합리화와 담당자 큐를 설치한다.

    raw detector / PCA / fishbone / probability tree
          |
          v
    evidence log (immutable)
          |
          v
    alarm rationalization -> operator response obligations
          |                         |
          v                         v
    incident group candidates     critical independent lane
          |                         |
          +------ operator UI ------+
                      |
          ACK / assessment / action / verify
                      |
          audit ledger + paired replay

그룹 후보는 상태·공정 그래프·시간적 관련성·공통 대응 의무를 이용해 형성한다. 모든 신호에 하나의 근본 원인을 강제 할당하지 않고 multi-hypothesis / unknown을 허용한다. 공통 원인 가설의 사후확률이 높더라도 독립 중요 대응 의무는 따로 유지한다.

예를 들어 plasma etch에서 한 설비의 공정 변수 변화, 후공정 계측 편차, 생산 대기 증가가 시간적으로 연쇄 발생한다면 동일 사건으로 탐색할 수 있다. 하지만 별개 위험을 알리는 독립 압력·가스 안전 경보는 화면 상단의 독립 경보로 유지한다. 예시는 TAKT의 가상 시나리오이며 실제 특정 장비의 위험 분석이나 조작 절차가 아니다.

근거: [HSE control systems의 grouping 및 first-up 지원](https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm); [Manca & Fay 2021 공활성·상존 문제](https://d-nb.info/137864901X/34).

### 6.2 금지 규칙과 그룹 속성

| 규칙 | 구체적 구현 및 판정 |
|---|---|
| 중요 경보 독립 노출 | 모든 중요 대응 의무가 독립 식별 가능; 일반 접기/필터/그룹 점수/계산 대기와 무관 |
| 우선순위 단조성 | 그룹의 표시 우선순위=max(자식 우선순위), 마감=min(미해결 자식 마감). 단, 이 규칙만으로 자식 노출이 보장되지 않음 |
| 대응 의무 보존 | 독립 action_id가 여러 개라면 각각 작업 큐에 남김 |
| 모호성 허용 | root-cause 후보의 순위가 바뀌면 수정 이력과 근거를 기록, 불확실할 때 병합 보류 |
| 시간 역행 금지 | 최초 발표 시점보다 뒤의 데이터로 이전 화면을 재작성하지 않음 |
| ACK 제한 | 그룹 ACK는 해당 요약에 대한 확인일 뿐, 독립 경보 ACK를 자동 처리하지 않음 |
| 억제 관리 | 설계 억제와 보류는 승인·사유·복원·감사기록이 필요한 별도 기능. 기본 UI 실험은 억제를 하지 않음 |
| 보호 계층 독립 | AMS 경제성/레버 최적화가 독립 보호·안전 대응을 지연시키지 않음 |
| 초과 상태 | 부하가 과도하면 새 중요 경보가 가려지지 않게 별도 전달하고 감독자 지원 요구를 기록; 임의로 폐기하지 않음 |

근거: https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm ; https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm. 표는 독립 경보 보호를 강화한 TAKT용 규칙이다.

### 6.3 기존 AMS 병목과의 관계

사용자가 제공한 계산 예산에서는 두 건을 직렬로 평가하는 데 약 158초가 필요하므로 120초 내에 두 건을 완료하지 못한다(79×2, 내부 계측이 일정하다는 조건의 산술). 이것은 알람을 묶어서 해결할 문제가 아니라 별도의 계산 자원 병목이다.

[제안] 우선순위 큐를 다음과 같이 분리한다.

- 안전 대응·상태 확인: 사전 합리화된 운전 절차 또는 안전 담당자 연결. 새 레버 탐색 완료를 기다리지 않는다.
- 비긴급 진단과 경제성 what-if: 계산 큐. 추천 가능성이 낮은 가설을 화면에서 확정하지 않고, 남은 예산·타임아웃·대기 중 중요 경보의 도착을 기록한다.
- 소모품 정비가 이미 승인된 사례: 승인된 조치 상태와 추가 조치 필요 여부 표시. 필요하다면 지연·실패에 대한 별도 경보 발화.
- 자연 종료: 시뮬레이션 정답에서는 조치 효과와 자연 소멸을 구분; 실제 위험 평가상 조치 필요하면 짧은 사건도 삭제하지 않는다.

이렇게 하면 top-rank 적중 16/92라는 내부 문제를 그룹 UI로 가리지 않고, 원인 추정과 안전 대응을 분리할 수 있다. 외부 근거는 [HSE의 정의된 대응 원칙](https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm), 적용은 프로젝트 제안이다.

## 7. 짝지은 재생시험과 기각 계약

### 7.1 재생 자료 봉인과 실험 팔

[제안] 기준판은 **현재 실제 활성 정책**으로 고정한다(프로젝트 원칙). 같은 저장된 시점/초기 설비·재공 상태/외생 고장·시드·운전 상태·서비스 시간 샘플을 각 팔에 전달한다. 주입 이벤트 ID별 난수 키를 사용해 조건별 RNG 호출 순서 변화가 다른 고장을 만들지 않게 한다. 기준판과 새 정책의 차이만 남기며, 기존 탐지기까지 바꾸는 시험은 별도로 한다.

| 팔 | 처리 정책 | 비교 목적 |
|---|---|---|
| A0 | 현재 동작 그대로 | 제품 회귀 기준 |
| A1 | 비묶음, 모든 필요한 경보의 개별 발화, 시간순 | 묶음 없는 단순 기준선 |
| A2 | 비묶음, 중요 우선순위와 명확한 대응 상태 표시 | 우선순위 효과 자체 통제 |
| B | A2 + 가역적 사건 카드, 중요 독립 레인, 원시 로그 불변 | 묶음 추가 효과 |
| C | B + 사전 검증된 상태 기반 알림 억제/반복 완화 | 억제 추가 효과 별도 평가 |
| N | 위험한 병합·숨김을 일부러 만드는 합성 음성 대조군(오프라인 전용) | 테스트가 실제 실패를 잡는지 확인 |

두 단계 시험:

1. **개방 루프 로그 재생**: 동일 원시 고장·검출·알람 기록을 각 UI/큐 정책에 공급한다. 조치 결과가 물리 로그에 반영된다고 가정하지 않는다. 발화·가시성·평가 및 대응 요청 지연의 차이를 고립시킨다.
2. **폐쇄 루프 분기 재생**: 저장 상태에서 각 정책을 시작하고 외생 고장·시드·가용 인력을 맞춘다. 다른 조치 결과 때문에 이후 알람과 공정 상태가 달라지는 것은 실제 정책 효과로 기록한다. 발화 수를 강제로 같게 만들지 않는다. 실제 물리 해소·비용·안전 제약을 평가한다.

이후 실제 사용자 시험은 시나리오·화면 순서를 교차 배정하고 유사 난이도의 연쇄를 사용하여 학습·피로를 통제한다. 동일 사건의 답을 외운 영향은 별도 점검한다. 실증 연구의 비교 방식 참고: https://repository.lsu.edu/gradschool_theses/4148/ ; https://repository.lsu.edu/gradschool_theses/1105/.

### 7.2 시험 표본 및 계측 스키마

기존 62개 고정 시점/81개 채점 이벤트와 연속 원시 로그를 함께 확보한다. 고정 시점만으로 폭주율·대기시간을 재현할 수 없으므로 이전부터 활성인 상존 경보와 전체 도착 시계열이 필요하다. 이번에 제공된 내부 집계만으로는 시각별 로그, 알람 중요도, 사용자 화면 노출 상태, 실제 서비스시간, 독립 안전 마감이 **not found**. 그러므로 기존 81건을 실제로 B팔까지 재생한 결과는 없다.

[제안] 입력·출력 스키마 예:

    run_id, seed, scenario_id, tick, sim_time_s, wall_time_s
    fault_id, causal_truth_id (evaluation_only), equipment_id, process_step, mode
    alarm_def_id, alarm_instance_id, transition, raw_time_s, available_time_s
    priority, critical_flag, owner_id, response_obligation_id, deadline_s
    policy_version, group_id, group_version, member_ids
    suppression_state, suppression_reason, expires_at, restore_reason
    actual_announced_at, viewport_visible_intervals, noticed_at, ack_at
    service_start, assessment_result, action_id, action_start, action_effective_at
    physical_resolved_at, natural_clear, right_equipment, right_cause
    whatif_submit_wall, whatif_finish_wall, timeout, simulation_state_hash

정답 cause_id는 평가기만 접근한다. 운영자가 볼 수 있는 레이블과 분리하며, 개방 루프에서 각 팔의 원시 알람 로그 hash 및 시나리오 키가 동일해야 한다. 화면에는 최초 알림·변경·접기·펼치기·탐색·필터 이벤트와 스크롤 위치 등을 계측한다. 실제 눈의 인지 여부는 UI 로그만으로 보장되지 않으므로 사람 실험의 응답·관찰이 별도로 필요하다.

### 7.3 합성 재생으로 보는 기각 조건 — 계산 예제(실측 아님)

다음은 신규 시험 계약이 작동하는지 보여주는 완전히 명시된 작은 큐 모델이다. 가정: 운전원 1인, FCFS 또는 중요 우선, 비선점 서비스, 모든 개별 작업 서비스 30초, 문맥 전환 0초, 0초에 같은 고장에 대한 종속 증상 8건, 10초에 다른 독립 중요 경보 1건 도착. 독립 중요 대응의 완료 마감은 절대시각 70초. B의 공통 그룹 작업은 30초에 끝난다고 가정한다. 이 값들은 실험용으로 만든 입력이며 사람의 실측값이 아니다.

| 팔 | 신규 화면 알림 수 | 중요 경보 발화·독립 노출 | 중요 작업 시작/완료 | 마감 결과 |
|---|---:|---|---|---|
| A1: 시간순 비묶음 | 9 | 10초 | 240/270초 | 실패 |
| A2: 중요 우선 비묶음 | 9 | 10초 | 30/60초 | 통과 |
| B: 종속 8개 묶음 + 중요 독립 | 2 | 10초 | 30/60초 | 통과 |
| N: 중요 경보까지 잘못 병합, 60초에야 별도 인식 가능 | 초기 1개, 이후 별도 1개 | 60초, 이전 숨김 | 60/90초 | 실패, 숨김 |
| B': 긴 비선점 그룹 평가 작업 40초 + 중요 독립 | 2 | 10초 | 40/70초 | 마감은 충족, A2 대비 10초 늦어 기각 |

계산: A1은 8×30=240초 이후 중요 작업을 시작한다. A2와 B는 0초에 시작한 서비스가 30초에 종료된 후 중요 작업을 처리한다. B'의 그룹 작업은 40초에 끝나서 중요 작업 완료가 70초이다. N은 합성 UI 버그로 별도 대응을 60초에야 시작한다. B는 신규 알림 7건을 줄였지만 안전성은 A2의 우선처리보다 더 나아졌다고 할 수 없다. N은 화면 알림 수만 평가할 경우 매우 좋아 보이지만 중요 대응 실패로 기각된다. B'은 마감 내 완료했더라도 기준판 대비 지연을 증가시킨다. 이 결과는 산술로 재생한 예시이며 실행 로그나 사용자 실험 결과가 아니다.

추가 단위시험: 0초에 중요 경보 도착 시 1초 뒤에 묶음이 갱신되더라도 독립 중요 알림은 0초여야 한다; 경보의 우선순위가 활성 중 상향되는 경우 즉시 중요 레인으로 옮기고 기존 ACK로 신규 대응 의무를 닫지 않는다; 두 독립 고장이 같은 태그를 공유하는 경우 원시 증거의 공유와 별개 대응 의무를 보존한다.

### 7.4 평가 지표 및 paired 분석

각 시드 s에서 고정된 동일 시나리오를 비교한다. 알람 수 감소율은

$$Reduction_s=1-\frac{N_{A,B,s}}{N_{A,A2,s}}$$

로 정의하며 분모 0이면 not applicable. 원시 경보 건수 및 중요 의무 수는 개방 루프에서 동일해야 한다. 폐쇄 루프는 정책 결과로 변화할 수 있어 분모의 정답 의무는 외생 주입과 발생한 신규 위험을 별도 원장으로 표시한다.

| 지표 | 방향 및 분모 |
|---|---|
| 원시 검출 recall/precision | 주입·비주입 기준; 묶음 정책의 논리적 손실 여부 |
| 알림률·폭주율·최장 폭주·상존 | 운전원 콘솔별, 관측시간을 분모로 함 |
| 표시 카드 수·최대 동시 항목·탐색 클릭 | UI 부담 대리지표; 안전 성능과 별개 |
| 중요 경보 가시성 누락 | 독립 중요 대응 의무 전체가 분모 |
| 알아차리지 못한 비율·ACK 지연 | 인지/ACK 별개; 전체 및 중요 서브그룹 |
| 대응 시작·물리 유효 지연 | 시각별 p50/p95/max, 마감 위반·미완료 별도 |
| 잘못된 설비·원인·레버 | 독립 대응 의무 또는 고장별 명시 분모 |
| 물리적 해소·경제성 | 기존 프로젝트 판정과 분리하여 유지 |
| 작업 대기열·서비스 시간·가동률 | 인력 자원별 및 what-if 자원별 |
| 그룹 분할·오병합 | 주입 cause_id와 response_obligation_id를 각각 비교 |

연쇄 그룹 정확도는 정답 집합의 pairwise precision/recall로 참고 측정한다. 동일 대응 의무인 두 알람이 같은 그룹이면 TP, 독립 대응 의무인데 같은 그룹이면 FP, 동일 대응 의무인데 그룹이 분리되면 FN이다.

$$P_{group}=TP/(TP+FP),\qquad R_{group}=TP/(TP+FN).$$

알람 수가 적은 독립 중요 사건을 대형 그룹 성능이 압도하지 않도록 고장별 및 중요도별 결과를 같이 보고한다. Manca & Fay의 군집 평가 참고: https://d-nb.info/137864901X/34.

각 짝에 대한 차이 Δ_s=metric(B,s)-metric(A2,s)를 구한다. 연쇄 안의 알람 여러 건은 독립 표본이 아니므로 시드/독립 시나리오 단위 재표본화 또는 짝 차이 신뢰구간을 사용한다. 평균 및 최악값과 사건별 대조표를 제공하고, 동일한 운영 상태별 결과를 함께 산출한다. 후보 B 선택에 사용한 시드와 잠금 검증 시드를 구별한다.

실험 계약에서 마감이 지났지만 아직 완료되지 않은 건은 실패로 계수한다. 관측 종료 전에 마감이 오지 않은 미해결 건은 우측 검열로 별도 표시하고 공통 연장 관측으로 추적한다. 완료건만 남겨 응답시간 평균을 계산하는 편향을 피하기 위해 공통 제한시간 H를 정한 뒤

$$D_{cap,i}=\min(t_{e,i}-t_{0,i},H)$$

를 참고 지표로 사용한다(미완료는 H, 실패율·검열 상태는 반드시 병기). H가 개별 마감보다 짧으면 그 건의 마감 판정은 미확정이다. 모든 팔에서 동일 H를 사용하며 안전 게이트에서는 지연을 상한으로 잘라 은폐하지 않는다.

### 7.5 하드 기각 게이트와 통계적 한계

아래는 사용자 요구를 반영한 신규 판정 계약이다. 공인 표준이 이 수치 그대로를 의무화한 것은 아니다.

| 게이트 | 합격 조건 | 기각/보류 |
|---|---|---|
| G0: 동일성 | 개방 루프 동일 원시 기록, 동일 담당·가용 자원·시드·마감 | 입력 불일치시 결과 무효 |
| G1: 중요 독립 노출 | 모든 중요 경보가 요구 구간 동안 식별 가능, 중요 자동 억제 0 | 단 1건의 새 숨김/라우팅 실패도 기각 |
| G2: 중요 마감 | 새 중요 누락 0, 새 마감 위반 0, 기존 중요 실패 수 악화 없음 | 1건이라도 신규 실패면 기각 |
| G3: 중요 지연 | 각 중요 의무의 발화·가시·조치 시작·물리 유효 시간이 기준판보다 늦지 않음(동일 시간축의 결정론적 시험) | 양의 짝 지연이 확인되면 기각; 측정 불능은 보류 |
| G4: 일반 대응 | 전체의 대응 지연 분포 및 실패율이 기준판보다 악화되지 않음. 일반 독립 대응도 개별 지연 증가가 재현되면 기각 | 평균 개선으로 개별 악화를 숨기지 않음 |
| G5: 실제 이득 | 부하·중복 작업 감소, 마감·조치 정확도 유지, 물리/경제 계약 충족 | 화면 건수만 감소하면 합격 아님 |
| G6: 강건성 | 동시 독립 고장, 장기 상존, 상태 전이, 잘못된 원인 1위, 계산 타임아웃 시험을 통과 | 미시험 층은 합격 범위에서 제외 |

실제 운전원 시험에서는 개인 차이·측정 오차로 모든 짝의 지연이 정확히 0이하라는 것을 통계적으로 증명하기 어렵다. 중요 대응의 새 실패/숨김은 여전히 하드 게이트이며, 지연은 허용 증가를 0으로 설정한 단측 신뢰상한과 실제 최악 사례를 확인한다. 표본이 부족해서 상한이 양수이면 미입증 상태로 보류한다. 비열등성 여유를 양수로 완화하려면 별도의 위험평가와 사용자의 명시적 승인 필요. 응답 증가를 허용하는 여유를 이번에 임의 설정하지 않는다.

실패 0건이 실패확률 0의 증명은 아니다. n개의 독립적인 동일 분포 Bernoulli 시험에서 실패 0건일 때 정확한 단측 95% 상한은

$$p_U=1-0.05^{1/n}$$

이다. 유도: 실패 0건의 확률 (1-p)^n을 0.05로 놓아 해를 구한다. 서로 상관된 한 연쇄의 많은 알람을 n개의 독립 시험으로 계산하지 않는다. 이 식은 이항 모형의 수학적 결과이며, TAKT의 안전보증 수치가 아니다. 안전 지침과 실험 근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://repository.lsu.edu/gradschool_theses/1105/.

## 8. 무엇을 지금 구현하고 무엇을 유보할 것인가

[제안] 첫 작업은 UI의 사건 카드보다 **알람과 대응 의무의 원장**이다. 별도 측정이 없는 상태에서 묶음이 더 좋아졌다는 결론은 내릴 수 없다.

| 우선 작업 | 완료 증거 |
|---|---|
| 경보 합리화 레지스트리 | 각 경보에 필요한 대응, 결과·우선순위·운영 상태·담당자·마감·정의 버전 |
| 알람/조치/화면/계산 계측 | 원시 발생과 실제 발화, ACK와 조치, 표시와 인지, wall/sim clock 분리 |
| 기준판·A2 구현 | 우선순위가 있는 비묶음 비교팔, 전체 원시 로그 및 상태 봉인 |
| B 구현 | 독립 중요 레인, 공통 대응 증상만 가역적 그룹 카드, UNKNOWN 유지 |
| 재생·기각 테스트 | 합성 음성 대조군이 실패하고 B가 중요 게이트를 통과하는지 확인 |
| 현직 대상 사용자 시험 | 실제 서비스 시간·인지율·대응 정확도·업무 전환 측정, 무작위 교차 설계 |
| 단계적 확장 | 검증된 규칙에 한해서만 상태 억제·보류 검토. 도입 이후 폭주 지속 및 미응답 감시 |

판정 결과의 순서는 **안전 제약 → 대응 효과 → 인간/컴퓨팅 부하 → 경제성**이다. 심각도와 마감은 위험 분석에서 사전 결정하며, 그룹화의 신뢰도 점수로 대신하지 않는다. 알람 최적화는 독립 안전 설계나 현장 절차를 대체하지 않으며, 실제 적용은 담당 안전 엔지니어의 검토와 현장 검증이 필요하다. [HSE Control systems](https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm).

## 9. 조사 한계와 not found 정리

| 확인하지 못한 항목 | 처리 |
|---|---|
| ISA-18.2와 IEC 62682 및 EEMUA 191 최신 유료 전문의 모든 의무 조항, 상존/stale/chatter 상세 수치 | not found — 공개 공식 목록·범위와 HSE/CSB가 공개한 수치만 사용 |
| 반도체 공정별 안전한 알람률, 운전원 대응시간 분포 및 인지 실패 함수 | not found — 공정산업 수치를 직접 보정값으로 사용하지 않음 |
| 파이프라인 운전원 연구 원시 개별 응답 데이터 | not found — 대학 저장소 저자 초록의 실증 결과와 제약만 사용 |
| TEP·FCC·포장설비 원시 파일의 다운로드와 해시·열 전수 검증 | not found — 공개 저장소 메타데이터 및 연구 전문으로 자료 식별; 일부 DOI·저장소 접속 실패 |
| TAKT 시각별 알람·가시성·ACK·대응·마감 로그 | not found — 제공 집계로 실제 연쇄 재생 불가능 |
| 묶음의 안전 효과 및 최적 그룹 크기에 대한 반도체 현직 운전원 무작위 실험 | not found — 합성 계산 예제와 시험 계획으로 분리 |
| 사람의 인지·반응시간과 79초 계산 시간 사이의 보정식 | not found — 별도 시계/자원으로 계측 |
| 허용 가능한 중요 경보 지연 여유 | not found — 신규 지연을 허용하지 않는 보수적 판정 선택 |

조사 범위와 결정: 유료 표준의 전문을 확보하지 않았고, 일부 원문은 저자/기관 초록 또는 공개 인덱스로만 확인했다. HSE PDF와 일부 논문·교재는 공개 텍스트와 페이지를 검토했고, CSB 및 일부 PDF는 페이지 이미지 조회가 실패하여 텍스트를 사용했다. 공개 데이터와 코드는 실제 실행·검증하지 않았다. 보고서의 수학적 큐, 가시성 지표, 합성 연쇄, 우선순위 레인, 0 지연 악화 게이트는 프로젝트의 실험 명세로 설계한 것이다. 표준 적합성 인증 및 실공장 안전 검증은 수행하지 않았다.

## 10. 최종 권고 → 근거 URL

| TAKT / AMS 권고 | 이를 뒷받침하는 주요 원문 URL |
|---|---|
| 탐지 증거와 운전원 조치 경보를 분리하고 각 경보의 대응·마감을 합리화 | https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards |
| 발생/ACK/복귀/보류/억제를 별개 상태로 감사 가능하게 기록 | https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 ; https://webstore.iec.ch/en/publication/65543 |
| 정상/이상 알람률, 폭주 길이·피크·교대별 부하를 함께 계측 | https://www.hse.gov.uk/pubns/chis6.pdf ; https://www.csb.gov/file.aspx?DocumentId=6275 |
| 운전원 서비스·마감 대기열과 계산 자원을 분리 | https://doi.org/10.1287/opre.9.3.383 ; https://web.mit.edu/dimitrib/www/Queueing_Data_Nets.pdf ; https://doi.org/10.1177/154193120404801009 |
| 우선순위 비묶음 대조군 대비 사건 카드 검증, 중요 경보 독립 보존 | https://repository.lsu.edu/gradschool_theses/4148/ ; https://repository.lsu.edu/gradschool_theses/1105/ ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |
| 동시 독립 고장·상존·정상화의 거짓 병합 검증 | https://doi.org/10.1109/ACCESS.2021.3067837 ; https://d-nb.info/137864901X/34 |
| 공개 이산 설비 로그와 합성 공정 연쇄를 별도 검증 자원으로 사용 | https://researchdata.cab.unipd.it/1031/ ; https://zenodo.org/records/7071747 ; https://doi.org/10.21227/326k-qr90 ; https://doi.org/10.60517/2v23vv393 |
| 중요 경보 숨김·새 누락·대응 지연 증가를 하드 기각하고 현직 운전원으로 확인 | https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.csb.gov/file.aspx?DocumentId=6275 ; https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/October%2031%202011%20-%20Towards%20Improving%20Operator%20Alarm%20Flood%20Responses%20Alternative%20Alarm%20Presentation%20Techniques.pdf |
