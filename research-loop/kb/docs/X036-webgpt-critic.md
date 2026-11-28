---
id: X036-webgpt-critic
question_id: X036
domain: factory-sim
source: webgpt-critic
title: 알람 폭주와 작업자의 처리 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #13 — AMS 탐지 건수보다 작업자가 제때 처리할 수 있는 중요 알람이 무엇인지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X036 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 정확한 고장 탐지가 안전한 대응을 방해할 때 — AMS 알람 관리의 반증 연구

- 조사 기준일: 2026-11-28.
- 대상: TAKT의 반도체 12단계 공정 및 AMS.
- 관점: 알람의 합리화·우선순위·군집화·억제·온라인 분류·대기열 평가가 실패하는 조건, 부정적/귀무 결과, 상충하는 결과, 계측의 허점. 성공 사례는 반대 결과가 성립하는 경계조건을 드러내는 목적으로만 사용한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X036/webgpt.md (GitHub 플러그인으로 master에서 읽음, 확인한 blob SHA 8991de7b2bd719cc42295fe41afc5c5ef7638fee). 기본 용어, 일반 대기열 수식, HSE/ISA 지표, 기존 공개 데이터 및 기본 재생 계약은 선행 보고서에 있으므로 재설명 대신 반증과 추가 시험에 집중했다.
- 구분: **[실증]** 해당 실험의 관찰 결과; **[귀무]** 유의한 차이를 찾지 못한 결과(동등성 증명 아님); **[사고]** 공식 조사에서 확인한 사례(통제 실험 아님); **[지침]** 기관의 권고/공개 표준 범위; **[수학]** 명시 가정에 따른 도출; **[제안]** 프로젝트 실험·설계 명세; **[not found]** 검색 범위에서 확인하지 못함.
- 조사 방법: Deep Research 없이 일반 채팅에서 웹 검색, 원문·기관 보고서·대학 저장소·저자 초록 확인. 일부 유료 원문과 PDF 페이지 이미지 조회는 실패했다. 각 항목에 접근 범위를 밝힌다. 내부 수치는 사용자 과제문 및 프로젝트 브리프(2026-11-28)의 잠정 자료이며 독립 문헌 실측이 아니다.

## 0. 결론: 알람 감소를 안전 개선으로 채택하는 가설을 반증해야 한다

**[실증/귀무]** 알람을 줄이거나 우선순위를 조정한다고 해서 중요 사건의 인지·대응이 자동으로 좋아지지 않는다. 원전 운전원 실험에서 화면·억제·처리 방식이 달라도 객관적 수행 차이가 제한적이었고, 다른 연구에서는 후발 사건의 탐지 성능 저하를 알람 필터링으로 해소하지 못했다. 반대로 다른 설계는 복수 고장의 후발 사건 탐지를 개선했다. 이 상충은 알람 개수만으로 안전을 판정할 수 없다는 근거다. 출처: https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index ; https://digital.library.unt.edu/ark%3A/67531/metadc1399137/m2/1/high_res_d/10189333.pdf

**[실증]** Stanton 등의 실험에서는 표적 메시지 비중을 바꾸어도 탐지 개선이 유의하지 않은 반면, 메시지 제시 속도를 매우 빠르게 하면 성능이 저하되었다. 즉 같은 양의 원시 정보를 어떤 속도로, 어떤 작업 상황에서 보여주는지 중요하다. 알람 감소와 정보 보존을 반대 목표로 놓는 단순 최적화도 부적절하다. 출처: https://bura.brunel.ac.uk/bitstream/2438/1624/1/Sorting_the_Wheat_from_the_Chaff_Stanton_et_al.pdf

**[사고]** NTSB의 Marshall 송유관 사고에서는 경보 및 상태 정보가 있었지만 누출을 다른 현상으로 해석했고, 모델과 실제 상태의 불일치 및 절차·훈련 문제까지 겹쳤다. 단순 알람 폭주가 아닌 해석 오류의 반례다. AMS에서도 패턴 유사성이나 원인 1위 가설을 진짜 위험의 부재와 동일시해서는 안 된다. 출처: https://www.ntsb.gov/investigations/Pages/DCA10MP007.aspx ; https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=.PDF&FileName=Marshall%2C+MI+pipeline+accident+final+report-Master.PDF&ID=40373954

**[제안]** 채택할 대상은 더 적은 경보가 아니라, **동일한 독립 대응 의무를 더 늦지 않게 올바르게 해결하는 표현 및 자원 배정 정책**이다. 경보 묶음, 상태 기반 억제, 우선순위, 레버 평가 스케줄을 별개 실험 팔로 나누고, 한 건의 중요 경보라도 새로 숨기거나 늦추거나 잘못된 원인 가설 때문에 조치를 상실하면 기각한다. 단, 기준판 자체가 이미 안전하지 않은 경우는 별도 불합격이며, 상대 개선만으로 현장 적용 안전성을 선언하지 않는다. 지침 근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

## 1. AMS 자체의 기존 숫자로는 알람 폭주가 원인이라고 할 수 없다

| 사용자 제공 잠정 지표 | 반대 해석 및 추가 확인 |
|---|---|
| 탐지 59/65 | 고장 탐지 분모이다. 정상 시간대의 거짓 양성, 운전원당 발화 수, 동시 다발 및 반복량은 모른다. |
| 설비 14/71, 복수 허용 42/71 | 복수 후보가 늘어난 것을 대응 성능 개선이라 평가하면 안 된다. 추가 후보가 사람의 검증 작업량을 늘릴 수 있다. |
| 원인 8/71, 레버 7/71 | 진단/제어 가능성 병목이다. 이를 카드 묶음으로 숨기는 것은 원인 정밀도 개선이 아니다. |
| 최상위 설비 16/92 | 나머지 76/92에서 최상위 설비가 참 설비가 아니다(제공 수치에서 계산). 이 집합을 묶음 억제 규칙의 필수 반증 대상으로 삼되, 76건이 모두 독립 중요 고장인 것은 아니다. |
| 직접 정비 5/5 물리 해소 | 참 설비를 미리 제공한 양성 대조군이다. 실제 사람·진단기의 선택 정확도나 경제 판정의 성공률이 아니다. |
| 실제 해소 0/81 | 경제성 계약, 실행 가능 레버 부족, 자연 종료 및 진단 실패가 섞일 수 있다. 운전원이 폭주 때문에 놓친 비율로 해석 불가. |
| what-if 약 79초/120초 | 직렬 2회는 약 158초로 예산 초과. 사람의 인지시간과 동일한 변수로 쓰면 안 된다. |
| 소모품 정비 승인, 사람·사건·차량 자연 종료 | 추가 레버가 없다고 위험 대응 필요가 없다는 뜻은 아니다. 승인, 현장 실행, 실패, 재발을 별개로 계측해야 한다. |

위 표의 숫자는 사용자 과제문·내부 브리프에 근거한다. 공개 비교 출처는 선행 보고서에 정리되어 있다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X036/webgpt.md

**[not found]** TAKT의 연속 alarm/event/ACK/조치 로그, 담당자별 실제 유입률, 비고장 시간대, 실제 사용자 시선·응답, 안전 마감, 그룹별 원시 발생 정답을 이번 조사에서 확보하지 못했다. 따라서 81건의 실재 로그를 사용해 폭주를 입증하거나 묶음 시험의 실제 효과를 보고하지 않는다.

**[제안]** 고장에 대한 검사와 사람의 업무 검사를 분리한다. AMS가 검출한 고장, 검출한 고장의 위치, 발화된 경보, 독립 대응 의무, 운전원 인지, 물리 해소, 경제성 평가의 각각에 고유 분모를 두고 이어지는 링크를 저장한다. 59/65와 16/92를 곱해서 정답 조치 확률을 산출하지 않는다. 공통 분모와 같은 이벤트 ID를 확보한 후에만 조건부 퍼널을 계산한다.

## 2. 용어와 가시성의 함정: 참인 신호라도 불필요한 경보일 수 있다

HSE의 핵심 원칙은 운전원이 적시에 평가/조치해야 하는 상황을 알려주고 해당 대응을 수행할 시간이 충분해야 한다는 것이다. ISA의 공개 소개는 알람 생애주기와 합리화의 범위를 명시하며, 배치/이산공정용 기술 보고서도 열거한다. 두 기관의 자료는 모든 참 센서 신호를 경보로 만들거나 현장에서 유효성을 입증하지 않고 무조건 억제하라는 근거가 아니다. 출처: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards

### 2.1 구별하지 않으면 잘못되는 객체

아래는 기존 보고서의 용어 사전을 반복하는 것이 아니라, 혼동으로 생기는 오류를 검출하기 위한 TAKT용 명세다.

| 객체 | 잘못된 대리 지표 | 반증 사례/필요한 증거 |
|---|---|---|
| event(이벤트) | 이상 로그마다 운영자 경보 생성 | 정상 레시피 전이의 상태 로그가 참이어도 즉시 조치가 필요하지 않을 수 있음. |
| alarm(경보) | 센서 오류의 정답 라벨과 동치 | 동일 고장으로부터 참 증상 100개가 생겨도 각기 100개 대응이 필요하다는 근거는 없음. 반대로 한 증상에 여러 독립 조치가 필요할 수 있음. |
| acknowledgment(ACK, 확인) | 조치 완료 또는 위험 해소 | 확인만 하고 현장 정비는 미착수; 자동 일괄 확인은 개별 인지의 증거도 아님. |
| standing alarm(상존 경보) | 활성 시간이 길면 중요하지 않음 | 오래된 중요 경보가 여전히 해결되지 않은 상태에서 교대조가 바뀌거나 새 독립 고장이 발생함. |
| priority(우선순위) | 탐지 신뢰도·PCA 순위·발생 순서 | 신뢰도는 낮아도 피해가 크고 마감이 짧은 위험이 있음. 신뢰도 높은 일반 경보가 이를 밀어내면 실패. |
| operator-visible information(운전원 가용 정보) | 서버에 로그가 존재하거나 상세 페이지가 열림 | 화면 밖, 다른 역할의 콘솔, 축소 카드, 현재 읽을 수 없는 상태라면 즉시 인지 가능하다고 할 수 없음. |
| suppressed/shelved | 미발생 또는 정상 | 억제 중 실제 상태 악화, 담당 변경, 보류 만료 실패, 해제 직후 재폭주. 원시 상태가 남아야 함. |

근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 ; https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index . 표의 실패 예시는 설계용 합성 사례이다.

### 2.2 시각별 가시성은 계층적으로 검사한다

[제안] 경보 i, 담당자 o, 시각 t에 대해 R_i(t)는 원시 활성(0/1), U_i(t)는 미확인(0/1), O_i(t)는 독립 대응 의무 미완료(0/1), P_i(t)는 즉시 전달 의무(0/1)라고 둔다. P_i는 위험 분석 및 명세에 따라 사전 정의한다. 실제 담당 화면에 독립적으로 표시된 경우 V_io(t)=1, 전송되었으나 필터/그룹/화면 밖이면 0이다. 서버에서 검색 가능한 상태와 자동 노출을 별도 필드로 저장한다. 운전원 실제 인지는 사람 실험으로 확인할 대상이지 V와 같지 않다.

$$
H_i=\int_{t_{required,i}}^{t_{end,i}} P_i(t)O_i(t)[1-\max_{o\in eligible(i,t)} V_{io}(t)]\,dt .
$$

H_i의 단위는 초, eligible은 해당 시각에 권한·책임을 갖고 실제 당번인 사람의 집합(빈 집합이면 max=0), t_end는 표시 의무 종료 또는 관측 종료다. 중요 경보 H_i>0은 숨김 발생이며, 순간적인 숨김도 별도 전이 로그로 검사한다(수치 적분 간격보다 짧으면 놓칠 수 있음). ACK로 R 또는 O를 0으로 바꾸지 않는다. 화면 카드에서 위험 자체의 식별성 및 최초 표시가 요구되는 중요 경보는 일반 필터를 우회한다. 단, 새 중요 경보가 즉시 보이더라도 사람의 시선·업무 중단·실제 조치를 보증하지 못하므로 H_i=0만으로 합격 불가.

[제안] 원인 추정 카드에는 분류기 결과의 생성 시각과 참조한 정보의 마지막 시각, 반대 증거, UNKNOWN 여부를 보존한다. 그룹의 내용이 바뀌면 버전을 올리고 이전 ACK가 신규 독립 조치 의무를 닫지 못하게 한다. 예: 0초에 그룹이 표시되고 10초에 별개의 중요 경보가 들어오면 카드 생성 시각 0초를 그 중요 경보의 발화 시각으로 소급 기록하지 않는다.

근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 ; https://depositonce.tu-berlin.de/handle/11303/9583 . H_i 및 데이터 스키마는 신규 제안이지 표준 규정의 수식이 아니다.

## 3. 반대 증거: 알람 축소·분류가 기대한 효과를 내지 못한 연구

### 3.1 Stanton 등 — 표적 비율을 개선하는 것만으로는 탐지가 개선되지 않았다

Neville A. Stanton, David J. Harrison, Karen L. Taylor-Burge, Les J. Porter (2000), Sorting the Wheat from the Chaff: A Study of the Detection of Alarms, Cognition, Technology & Work 2(3), DOI 10.1007/PL00011496. 저자 대학 공개 원고의 실험 방법·결과·논의 검토. https://bura.brunel.ac.uk/bitstream/2438/1624/1/Sorting_the_Wheat_from_the_Chaff_Stanton_et_al.pdf ; https://doi.org/10.1007/PL00011496

- [실증] 스크롤 메시지에서 표적 메시지를 찾는 과제와 별도 공간 판단 과제를 병행. 표적 비율 2%, 6%, 10% 및 제시 간격 1, 4, 8초를 변화시켰다.
- [귀무] 표적 비율 주효과 F(2,36)=0.769, 유의하지 않음. 비율과 속도의 상호작용 F(2,36)=0.016도 유의하지 않음.
- [실증] 제시 간격의 주효과 F(2,36)=3.387, p<0.05. 1초 조건에서 4·8초 조건보다 표적 탐지 성능이 낮았으나 4초 대 8초 차이는 유의하지 않았다.
- [한계] 비운전원 참가자, 인공적인 메시지 분류 과제. 실제 현장 조치 효과나 안전 한계는 측정하지 않았다. 비유의 결과를 동등성 증명으로 사용하지 않는다.

**AMS에 대한 반증 가설:** 일반 카드의 비중을 낮춰 중요 경보 비중을 높여도, 새 카드/재정렬/갱신이 빠르고 현재 작업을 계속 중단시키면 성능이 유지되거나 악화할 수 있다. 또한 원시 트렌드를 삭제하면 새 가설을 반증할 수 있는 증거가 사라질 수 있다. 1·4·8초는 이 실험의 메시지 제시 조건이지 TAKT 안전 임계값이 아니다.

### 3.2 NRC의 과거 알람 시스템 평가 — 후발 고장을 놓치는 문제

J. M. O'Hara, W. S. Brown, J. C. Higgins, W. F. Stubler (1994), Human Factors Engineering Guidance for the Review of Advanced Alarm Systems, NRC/BNL 보고서 NUREG/CR-6105, §4.1, pp.4-5–4-6. 기관 연구 검토 원문: https://digital.library.unt.edu/ark%3A/67531/metadc1399137/m2/1/high_res_d/10189333.pdf ; https://inis.iaea.org/records/vjhaz-ey117

| 그 보고서가 검토한 원 연구 | 부정적 또는 상충 결과 | 해석 제한 |
|---|---|---|
| Marshall (1982), 정적 디스플레이 비교 | 필터링의 진단 정확도 개선은 특정 과도 상황에 의존, 응답시간 유의차 없음 | 경험이 적은 대상과 정적 화면 |
| Baker et al. (1985), Marshall & Øwre (1986), HALO | 2인 7개 팀, 12개 시나리오. 약 50%를 필터링하고 그 정보를 운전원에게 제공하지 않았으나 관찰 수행 개선은 제한적. 초반 사건 탐지 81% 대비 후반 사건 51%로 감소했고 시험한 체계들이 문제를 완화하지 못함 | 화면 종류와 필터 효과가 혼재되어 독립 인과효과 추정 불가 |
| Fujita & Sanquist (1988) | 3명의 운전원 구두 프로토콜 분석; 필터를 선호했지만 수행 개선을 보여주는 증거는 확인되지 않음 | 방법 자체의 한계, 작은 표본 |
| Fujita (1988/1989), DPAS | 반대 결과: 경험 있는 3인 9개 팀. 최초 고장 식별은 차이 없었지만 4개 중 3개 시나리오의 두 번째 고장 탐지시간이 유의하게 단축; 조치시간은 4개 중 2개에서 개선 | 시나리오 의존, HALO와 표시·알람 처리 구현·통합 차이 |

표는 NRC의 1994년 기관 보고서에서 확인한 기존 실험 요약이다. HALO 원 연구보고서(Baker et al., Halden Reactor Project HWR-142 등) 및 DPAS 개별 연구의 전체 원자료와 완전한 실험 프로토콜은 **not found**. 따라서 위 차이는 독립적인 직접 재현 실패의 확증이 아니라 조건이 다른 결과 사이의 불일치로 분류한다.

**AMS 반증 포인트:** 최초 고장에 대한 좋은 요약 화면이 두 번째 독립 고장을 발견하게 하는지는 별도 시험이다. 그룹의 원인 1위가 이미 화면을 지배한 후 같은 센서군 또는 다른 공정에서 새 중요 위험이 발생하는 시험을 필수로 넣는다. 첫 번째 고장 해소율과 두 번째 고장 탐지율을 나누고, 둘을 평균 내어 숨기지 않는다.

### 3.3 NRC의 직접 실험 — 좋은 화면끼리의 차이는 크지 않을 수 있다

J. M. O'Hara, W. S. Brown, B. Hallbert, G. Skråning, J. J. Persensky, J. Wachtel (2000), The Effects of Alarm Display, Processing, and Availability on Crew Performance, NUREG/CR-6691, U.S. NRC. 공식 연구 초록: https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index

[실증/귀무] 원전 운전원 2인 6개 팀이 8개 표시·처리·가용성 조건에서 난이도가 다른 16개 시험을 수행했다. 팀은 교란을 탐지하고 대응할 수 있었고 객관적인 작업·발전소 수행·인지 측정에서 유의차는 많지 않았다. 연구진은 전반적으로 양호한 설계, 풍부한 정보 환경, 정보 탐색 전략의 보상 가능성을 설명으로 제시했다. 차이는 상황 복잡도와의 상호작용 형태가 두드러졌고 주관적 평가가 설계 차이에 더 민감했다.

**반대 결론이 성립할 조건:** 이미 좋은 우선순위 비묶음 화면(A2)이라면 새 묶음 UI가 거의 추가 이득이 없을 수 있다. 사용자가 익숙한 트렌드 화면, 팀 간 의사소통 및 탐색 전략이 있는 경우다. 카드 수와 선호도 개선만으로 실제 대응 성능 개선을 주장하지 않는다. 반대로 작은 표본에서 유의차가 없었다고 해로운 효과가 없다고 할 수도 없다. 공식 초록 확인, NRC PDF 전문 직접 열람 실패(403), 개별 효과량·신뢰구간·원자료는 **not found**.

### 3.4 파이프라인 연구의 불일치는 임계값의 보편성을 반박한다

선행 보고서에 사용한 두 자료를 여기서는 반증에 한해 재사용한다.

- Glen David Uhack II (2010), LSU 석사논문, 학생 중심 실험에서 10→20건/10분 부하 증가와 성능 저하, 분류형 화면 개선 보고. https://repository.lsu.edu/gradschool_theses/4148/
- Dileep Buddaraju (2011), LSU 석사논문, 파이프라인/정유 운전원 25명 실험에서 25와 30건/10분의 응답시간 차이가 유의했지만 화면별 차이는 유의하지 않음. 조건 설계상 모든 알람률에서 두 화면을 완전히 교차한 시험은 아니었다. https://repository.lsu.edu/gradschool_theses/1105/

[귀무/제한] 이는 똑같은 방법으로 얻은 엄밀한 재현 실패라고 단정할 수 없다. 참가자 경험, 조건, 화면 종류가 다르다. 그러나 하나의 연구에서 관측된 급격한 저하 지점을 모든 산업에 고정 적용할 근거로 사용할 수는 없다. 또한 분류형 화면의 평균이 더 좋다는 것과 통계적 개선, 중요 경보의 개별 안전성은 다르다.

**[not found]** 반도체 현직 운영자에게 동일한 두 연구를 반복한 자료, 동일한 fault cascade와 동일한 사람이 독립 우선순위 비묶음 대 자동 원인 묶음을 비교한 공개 무작위 시험, 출판되지 않은 귀무 연구의 전체 목록, 공식 재현 실패 등록 자료.

## 4. 정확도 지표가 숨기는 과부하: 희귀 고장·오경보·진짜 중복

### 4.1 FAR와 FDR는 다른 양이다

Abdoul Rahime Diallo, Lazhar Homri, Thomas Boeuf, Jean-Yves Dantan, Frédéric Bonnet (2026), Quantifying and mitigating alarm fatigue caused by fault detection systems, Reliability Engineering & System Safety 267(B), 111890. 저자 초록 및 공개 미리보기에서 희귀 고장 상황의 기존 FAR/탐지율 평가 한계, FDR 기반 방법, Tennessee Eastman 및 도금 라인 사례를 확인했다. https://doi.org/10.1016/j.ress.2025.111890 ; https://www.sciencedirect.com/science/article/pii/S0951832025010907

[수학] 평가 단위를 고정한 이진 분류에서 F는 실제 고장, A는 검출 양성이라고 하자. 단위는 예를 들어 동일 길이의 독립 평가창, 또는 사전에 규정된 하나의 사건 후보여야 한다. 다음은 확률의 정의와 Bayes 법칙이다.

$$
\pi=P(F),\quad r=P(A\mid F),\quad f=P(A\mid \neg F),
$$

$$
PPV=P(F\mid A)=\frac{r\pi}{r\pi+f(1-\pi)},\qquad
FDR_{\rm population}=1-PPV=\frac{f(1-\pi)}{r\pi+f(1-\pi)}.
$$

모두 무차원 비율이다. 표본에서 FDP=FP/(TP+FP), 확률론적 FDR은 일반적으로 FDP의 기대값으로 정의할 수 있다. 이 보고서의 FDR_population은 정상·이상 비중을 둔 장기 양성 중 거짓 양성의 비율로서 다른 다중검정 정의와 구분한다. 알람 공학 문헌의 FAR는 시간 점유/샘플 확률/발생 건수·시간 등 정의가 다를 수 있으므로 이 f와 함부로 같은 값을 넣지 않는다.

**가상 계산(실측 아님):** 민감도 r=0.99, 정상창 거짓 양성 확률 f=0.01(특이도 99%)를 고정한다.

| 고장 평가창 비율 π | PPV | FDR_population | 뜻 |
|---:|---:|---:|---|
| 0.50 | 99% | 1% | 균형 데이터에서 양성이 거의 모두 고장 |
| 0.01 | 50% | 50% | 양성 두 건 중 한 건이 고장 |
| 0.001 | 약 9.02% | 약 90.98% | 대부분 양성이 거짓 고장 |

FDR_population≤q를 원한다면 f≤q r π/[(1-q)(1-π)]이다. 예컨대 π가 감소하면 같은 허용 비율을 유지하기 위해 f도 줄여야 한다(단, 임계값을 높여 r이 하락하면 다시 계산해야 함). 이는 위 식의 대수 결과이지 TAKT의 고장률 또는 허용 목표를 정한 것이 아니다. Diallo 등의 논문에서 제안한 실제 보정의 상세 계수·현장 개인별 경보 반응 원자료는 유료 전문 접근 실패로 **not found**.

### 4.2 완벽한 검출도 조치 기준의 거짓 요청을 만들 수 있다

[수학/제안] '참 물리 이상'을 F, '지금 이 사람이 독립적으로 판단/조치할 의무'를 J라고 둔다. J는 경보 합리화 및 독립 위험 분석으로 결정한다. 동일 이벤트 단위에서 두 개의 정밀도를 따로 산출한다.

$$
PPV_{\rm fault}=\frac{N(A\cap F)}{N(A)},\qquad
PPV_{\rm action}=\frac{N(A\cap J)}{N(A)}.
$$

모든 경보가 참 이상이라도 하나의 고장에 대한 반복 증상만 제공하여 조치 의무가 없는 경보가 많으면 두 값은 달라진다. 예: 모든 참 이상 20건을 표시했지만 1건만 독립 대응을 요구하고 나머지는 상태 증거인 합성 사례에서 PPV_fault=100%, PPV_action=5%. 이것은 물리 검출기의 거짓 경보가 95%라는 뜻이 아니다. J의 라벨은 동일 fault_id가 아니라 별도 response_obligation_id와 운전원 역할을 사용해 정의하며, 1대다 대응은 매칭 규칙을 명시한다. 분모 0은 미정의로 남긴다.

중복 신호를 필터 없이 발화시킨 정책과, 반대로 모든 후속 증상을 억제한 정책을 각각 음성 대조군으로 만든다. 어느 쪽도 고장 정밀도만 평가하면 문제를 발견하지 못할 수 있다. 출처: HSE의 조치 중심 원칙 https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; 희귀 고장 평가의 한계 https://doi.org/10.1016/j.ress.2025.111890 .

### 4.3 Cry-wolf는 고정 인지 실패 함수가 아니다

James P. Bliss, Richard D. Gilson, John E. Deaton (1995), Human probability matching behaviour in response to alarms of varying reliability, Ergonomics 38(11), 2300–2312. 대학 저장소 저자 초록에 따르면 138명 학생이 별도 과제를 하면서 25/50/75% 신뢰도의 경보를 받았고 약 90%는 경보 신뢰도에 따라 응답 빈도를 바꾸는 전략을 사용했다. https://stars.library.ucf.edu/facultybib1990/1289/ ; https://doi.org/10.1080/00140139508925269

Dietrich Manzey, Nina Gérard, Rebecca Wiczorek (2014), Decision-making and response strategies in interaction with alarms: the impact of alarm reliability, availability of alarm validity information and workload, Ergonomics 57(12), 1833–1855. 네 실험 총 256명에서 교차 확인 불가능 및 낮은 양성예측도(≤0.5) 조건에서 미응답 행동이 관찰되었지만, 경보 타당성을 확인할 정보 제공이 그 효과를 크게 완화했고 동시 작업 부하에도 영향을 받았다. 대학 공개 acceptedVersion의 서지와 저자 초록 확인. https://depositonce.tu-berlin.de/handle/11303/9583 ; https://doi.org/10.1080/00140139.2014.957732

**상충의 의미:** 경보 신뢰도는 응답 행동에 관련되지만 응답 확률=PPV라는 결정론적 함수는 아니다. 원시 트렌드와 다른 증거를 확인할 수 있는 경우, 그리고 동시 부하가 낮은 경우는 다른 결과가 가능하다. 두 연구의 심리 실험을 반도체 작업자의 실제 인지 실패 곡선으로 보정할 수 없고, 정확한 개인별 계수는 **not found**.

[제안] 그룹의 세부 증거를 삭제하지 않고 확인 비용을 측정한다. 원시값, 정상 범위, 센서 품질, 공정 상태, 가설과 충돌하는 증거가 열리는지 확인한다. 다만 상세보기 제공 자체가 효과를 보증하지 않으므로 실제 사용자 시험에서 조회 비용, 새 중요 경보에 대한 미응답률 및 진단 정확도를 함께 본다.

## 5. 대기열·폭주 지표가 정상인데도 안전하지 않은 조건

### 5.1 평균 부하 1 미만이어도 마감을 놓친다

[수학] 독립 대응 의무 j의 도착 a_j, 완료 마감 d_j, 사람의 실제 작업시간 s_j(초), 담당 자원수 m(t), 기존 업무로 사용할 수 없는 시간률 b(t)∈[0,1]를 정의한다. 하나의 공통 그룹 G를 처리하는 시간 g_G도 실제로 계측할 대상이다. 카드 수가 줄었다고 g_G=0이라고 둘 수 없다.

작업량 기준 단순 평균 사용률(관측 구간 [0,T] 및 고정 m, 기존 작업량 B 초):

$$
\rho_{\rm work}=\frac{B+\sum_j s_j}{mT}.
$$

분자와 분모는 사람·초, 비율은 무차원이다. 평균 안정성은 장기 도착·서비스 분포의 조건에 따라 달라지며 이 유한구간 값은 정상상태 존재의 증명이 아니다. 마감이 몰리는 단일 구간 [u,v]에 대해, 그 안에서 release되고 그 안까지 완료해야 하는 작업의 합이 가용 용량을 넘으면(분할 가능한 선점·동질 자원이라는 낙관적 가정에서도) 모든 마감을 충족할 수 없다.

$$
\sum_{j:a_j\ge u,\,d_j\le v}s_j
>
\int_u^v m(t)[1-b(t)]\,dt .
$$

이미 진행 중인 일, 비선점, 작업 순서, 역할별 기술 제한, 현장 이동 등은 추가 제약이다. 이 부등식의 역은 일반적으로 충분조건이 아니다. 예를 들어 한 종류의 작업을 수행할 수 있는 기술자가 한 사람뿐이라면 전공정 평균 m을 크게 잡아도 실패할 수 있다. HSE의 인간 처리능력 및 허용 대응시간 원칙을 구현한 수학적 필요조건으로, 표준 공식은 아니다. https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

### 5.2 비선점 작업의 잔여시간: 우선순위 표시만으로 못 푼다

[수학] 새 중요 의무 i가 도착할 때 사람이 이미 작업 중이고 그 잔여시간이 r_i(초)인 단일 비선점 큐라면, 그 사람이 처리해야 할 중요 의무의 최소 완료시간은 (다른 중요 작업이 없다는 낙관적 조건에서)

$$
t_{{\rm finish},i}\ge a_i+r_i+s_i.
$$

$$
L_i=d_i-a_i-r_i-s_i
$$

를 잔여 여유시간(slack, 초)으로 정의하면 L_i<0일 때 화면 우선순위가 정확하고 탐지기 민감도가 100%이어도 마감 실패가 불가피하다. 조치 전달·실행·효과 발생 지연이 있다면 이 식에 추가한다. 그룹 분석 한 건이 긴 비선점 작업으로 바뀌는 경우에도 동일하다.

AMS의 what-if는 별도의 계산 자원으로 모형화한다. 필요한 안전 조치가 계산에 종속되는 경우에는 계산 대기/서비스시간이 실제 마감에 더해진다. 약 79초라는 내부값을 사람의 평균 작업시간으로 대체하거나 임의의 공정 안전 허용시간으로 쓰지 않는다.

### 5.3 지연·누락은 각각 기록하고 평균으로 상쇄하지 않는다

[제안] t0=독립 대응 의무 발생시각, tv=최초 독립 가시시각, tn=인지시각, ts=올바른 대응 시작, te=물리적으로 유효한 대응시각, d=절대 마감으로 둔다. 모두 동일 시계의 초이며, 인간 인지와 실제 물리시간의 시계 매핑은 별도다. 미발생 시각은 null/무한대로 명시하고 단계별 순서 및 원인을 기록한다.

$$
te-t0=(tv-t0)+(tn-tv)+(ts-tn)+(te-ts).
$$

이는 네 단계가 해당 순서대로 성립하는 대응 경로의 산술 분해다. 사전 조치 또는 다른 경로로 인지한 경우는 별도 경로를 기록한다. ACK는 위 식의 필수 단계가 아니고, ACK만으로 tn·ts·te를 추론하지 않는다.

중요 의무 집합 C에서 전체 누락 및 마감 실패율:

$$
M_C=\frac{1}{|C|}\sum_{i\in C}{\bf1}\{te_i>d_i \text{ 또는 기한까지 유효 대응 없음}\}.
$$

C는 표시된 경보 집합이 아니라 주입 정답 및 위험 명세로 정한 전체 중요 대응 의무다. 따라서 미검출 또는 묶음 내부에서 숨겨진 사건도 분모에 포함된다. 관측이 마감 전에 끝나면 별도 검열로 표시하고 기한까지 공통 연장한다. 완료 건만 평균 지연을 계산하는 것은 실패 건의 제거로 결과가 좋아질 수 있으므로 지연·미완료·검열을 함께 보존한다.

중요 경보의 우선순위가 모두 맞더라도 개별 완료 지연 분포가 꼬리가 길 수 있다. 포아송·독립 서비스·단일 FCFS·정상상태 모형의 예측값을 실제 사람 반응시간으로 확정하지 않는다. 연쇄 안의 다수 신호는 같은 사건의 결과로 상관될 수 있고 역할·상태가 달라지면 서비스 분포도 달라진다는 것은 TAKT가 시험할 가설이다. 실제 분포와 적합도 검정은 **not found**.

### 5.4 폭주 KPI는 숨김을 보상할 수 있다

[제안] 담당 콘솔의 실제 신규 발화 시각 집합 A, 전체 원시 발생 집합 R, 독립 대응 의무 집합 J를 각각 계측한다. 이동 600초 창에서

$$
N_A(t)=\sum_{i\in A}{\bf1}\{t-600<a_i\le t\},
\quad
N_{\rm peak}=\max_tN_A(t).
$$

일정 창 분모의 초과 비율 F_bin=(10건 초과 완전한 600초 창 수)/(완전한 창 수), 시간 비율 F_time=∫1{N_A(t)>10}dt/T를 구분한다. 폭주 진입/복귀에 히스테리시스를 사용하는 구현은 별도 표시하며, 이 식은 히스테리시스 없는 TAKT 계측 예다. 창 경계나 관측 길이를 바꿔 유리한 숫자만 채택하지 않는다. 각 지표에는 원시/표시/행동의 분모를 명시한다.

반례: 모든 경보를 숨기면 N_A(t)=0, F_bin=F_time=0이지만 중요 의무가 전혀 보이지 않을 수 있다. 이 극단적인 결함을 발견하지 못하는 KPI는 채택 기준이 될 수 없다. 10분당 단 1건의 중요 경보라 해도 마감이 짧아 실패할 수 있다. 별도 H_i, M_C, 최악 지연 및 업무 부하를 반드시 평가한다.

관리 수치의 근거 및 한계: https://www.hse.gov.uk/pubns/chis6.pdf ; https://www.csb.gov/file.aspx?DocumentId=6275 (선행 보고서에서 확인한 CSB의 ISA 인용표).

## 6. ISA/HSE 지침 및 사고 기록의 오용

### 6.1 관리 목표를 생리학적 한계·안전 인증으로 바꾸지 말 것

[지침] HSE의 Better alarm handling은 정상 장기 평균 1건/10분 이하 및 이상 후 처음 10분 10건 이하를 관리 목표로 제시한다. ISA-18.2의 공개 목록은 공정산업 알람 생애주기 표준 및 배치·이산공정 기술 보고서의 존재를 확인한다. 이 수치는 원 보고서에서 정리한 기준이며 본 보고서는 새 임계값을 제시하지 않는다. https://www.hse.gov.uk/pubns/chis6.pdf ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards

[반대 해석] 정상 평균과 이상 후 첫 10분의 지표는 서로 다른 모집단이다. 창 안의 중요 사건 분포나 실제 대응 난이도가 없으면 안전한 최대 처리속도를 역산할 수 없다. 위험을 낮은 우선순위로 재분류하여 목표 분포를 맞추거나, 담당자별 통계 대신 전체 공장 평균을 내어 목표를 충족시키는 것도 안전 개선의 증거가 아니다. 반도체 라인에서 장비 인터페이스·MES·정비 계획·안전 보호가 서로 다른 역할에 배정되는 구조는 실측으로 확인할 가설이다. ISA/TR18.2.6 및 IEC 62682의 범위가 이산공정을 포함한다고 해서 현장별 수치 보정이 완료됐다는 뜻은 아니다. IEC 공개 범위: https://webstore.iec.ch/en/publication/65543

[not found] ISA/EEMUA 유료 전문 전체에 대한 독립적인 열람 및 해당 요구사항을 TAKT에 적용한 적합성 판정, 반도체 각 공정·교대·운영 상태별 실제 안전 알람률. 이 보고서는 인증 문서가 아니다.

### 6.2 HSE 초기 현장 조사 자체에도 선택·기록 편향이 있다

M. L. Bransby, J. Jenkinson (1998), The management of alarm systems, HSE Contract Research Report 166/1998. 연구기관이 HSE에 제출한 보고서의 본문 및 Appendix 6 검토. HSE 공식 소개: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; 원문 사본: https://humanfactors101.com/wp-content/uploads/2016/05/the-management-of-alarm-systems.pdf

[실증] 연구는 15개 화학/발전 플랜트 방문 및 제어실 운영자 96명 설문을 포함한다. Appendix 6의 일부 현장 기록에서는 반복을 제외한 449건 중 조치를 한 비중이 25%, 낮은 유용성/방해로 분류한 비중이 27%였다.

[한계] 저자들은 기록 시간이 평온한 기간에 치우쳤을 가능성, 시작/종료 시각 누락, 반복 경보를 한 번만 기록하라는 지시의 불일치를 명시했다. 약 절반을 줄이거나 다른 형식으로 표시할 가능성을 제시한 것은 설문에 기반한 평가이지 절반을 제거한 뒤 중요 사고 발생이 감소했다는 실험 결과가 아니다. 연구 결과는 HSE 정책 그 자체도 아니다.

**AMS에 적용:** 운전원 행동이 없었다는 이유만으로 알람을 불필요하다고 라벨하지 않는다. 평가·상황 이해·정비 인계가 필요한지 전문가가 확인한다. 조용한 상태에서만 타이머를 교정하거나 사용자가 직접 입력한 ACK 이력만 쓰면 교대 중 폭주와 미인지를 누락할 수 있다. 전수 원시 발화 로그와 무응답 건을 보존한다.

### 6.3 Marshall 송유관 사고 — 경보가 있었으나 잘못된 설명을 믿었다

National Transportation Safety Board (2012), Enbridge Incorporated Hazardous Liquid Pipeline Rupture and Release, Marshall, Michigan, NTSB/PAR-12/01. 공식 조사 결과 및 보고서 분석부 p.99 검토. https://www.ntsb.gov/investigations/Pages/DCA10MP007.aspx ; https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=.PDF&FileName=Marshall%2C+MI+pipeline+accident+final+report-Master.PDF&ID=40373954

[사고] 누출은 17시간 넘게 파악·대응되지 않았다. 조사 결과는 반복적인 물질수지 경보가 있었는데도 액주 분리라는 가설로 잘못 해석하고, 실제 배관 상태와 탐지 모델의 불일치 및 일관되지 않은 절차/역할, 훈련 문제 등이 개입했다고 밝혔다. 경보 하나의 정밀도나 단일 알람률로 모든 실패를 설명할 수 없다.

[제안] AMS의 operating-state identification이 OFF/IDLE/RAMP/FULL을 분류하고 fishbone이 원인 가설을 묶는 구조에서 이 유형을 직접 시험한다. 정상 전이 가설을 우선 제시하더라도 위험한 다른 설명을 배제할 독립 관측을 보여주고, 모드 정보가 오래됐거나 실제와 불일치하면 해당 가설을 근거로 중요 경보를 억제하지 않는다. 모드 판정과 경보 억제 로직의 공통 실패 원인도 시험한다. NTSB 사례에서 반도체의 특정 조작 절차나 제한시간을 복사하지는 않는다.

### 6.4 BP Texas City — 더 줄여야 하는 경보와 반드시 있어야 할 경보

U.S. Chemical Safety and Hazard Investigation Board (2007), BP Texas City Final Investigation Report. 공식 조사기관의 공개 요약 및 보고서 검색 가능한 본문: https://www.csb.gov/assets/1/20/csbfinalreportbp.pdf?13841= ; https://www.csb.gov/u-s-chemical-safety-board-concludes-organizational-and-safety-deficiencies-at-all-levels-of-the-bp-corporation-caused-march-2005-texas-city-disaster-that-killed-15-injured-180/

[사고] 높은 액위에 대한 일부 알람 및 계측이 제대로 작동하지 않았고 화면 정보·인력 배치·훈련·정비 등 복수의 문제가 조사되었다. 이는 과다 알람 문제를 해결하더라도 필요한 경보 채널이 작동하지 않으면 안전하지 않다는 사례다. 원시 안전 입력의 독립성, 센서 오류, 실제 화면 노출, 담당자와 대응 절차를 함께 검증해야 한다. 이 사고는 경보 군집화 자체의 원인 효과를 입증하는 자료는 아니다.

[제안] 이미 정비 승인된 소모품 경보를 모두 삭제하는 대신 승인과 실제 작업 완료를 별개로 표시한다. 조치가 미실행·실패하거나 위험이 상향된 경우 다시 독립 대응 의무를 열 수 있어야 한다. 안전 관련 보호나 현장 절차는 추천 레버 탐색 결과에 종속되지 않도록 위험 분석을 별도로 수행한다. 근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm

## 7. 표준 기법 자체의 반례: 타이머·데드밴드·원인 분류·묶음

### 7.1 Chattering 감소는 조기 탐지와 교환된다

Naseeb Ahmed Adnan, Iman Izadi, Tongwen Chen (2011), Computing Detection Delays in Industrial Alarm Systems, American Control Conference, DOI 10.1109/ACC.2011.5991505. 원문: https://skoge.folk.ntnu.no/prost/proceedings/acc11/data/papers/1262.pdf ; 확장 논문 On expected detection delays for alarm systems with deadbands and delay-timers, Journal of Process Control 21(9), 1318–1331, https://doi.org/10.1016/j.jprocont.2011.06.019

Jianwei Xu, Jiandong Wang, Iman Izadi, Tongwen Chen (2012), Performance Assessment and Design for Univariate Alarm Systems Based on FAR, MAR, and AAD, IEEE Transactions on Automation Science and Engineering 9(2), DOI 10.1109/TASE.2011.2176490. 저자 공개 PDF: https://www.ece.ualberta.ca/~tchen/papers/Xu_Wang_Izadi_TASE12n4.pdf ; https://doi.org/10.1109/TASE.2011.2176490

[실증/이론] 두 연구는 불필요한 경보를 줄이는 설정의 평가에 오경보·미경보와 탐지 지연을 동시에 고려한다. 정상/비정상 신호 확률분포에 의존하는 계산과 Markov 모델을 사용한다. 실제 운전원 대기시간이나 모든 공정의 안전 마감까지 제공하는 연구는 아니다.

[수학] 단순 샘플 기반 on-delay에서 임계 초과 여부 X_k∈{0,1}, 샘플 간격 Δ(초), 연속 초과 요구 수 n≥1이라고 하자. 동일한 샘플이 끊기지 않고 초과한다면 최초 초과 샘플 k0부터 발화까지 (n−1)Δ초가 걸린다. 물리 조건 시작부터 첫 샘플까지 최대 약 Δ의 샘플 위상 지연도 있다. 초과 샘플 수가 n보다 작으면 경보는 나오지 않는다.

$$
A_k=\prod_{\ell=0}^{n-1}X_{k-\ell}.
$$

독립 동일 확률 p=P(X_k=1)이라는 강한 가정하에서는 처음 n회 연속 성공까지의 기대 샘플수는

$$
E[K_n]=\frac{1-p^n}{(1-p)p^n}\quad(0<p<1),
$$

p=1이면 n, p=0이면 무한대다. 유도: 연속 성공 상태 0~n을 두고 E_n=0, E_j=1+pE_{j+1}+(1-p)E_0를 풀면 된다. E[K_n]Δ는 관측 시작에서 표본수를 세는 규약에 따른 시간이다. p가 시간·운전 모드마다 달라지거나 자기상관이 강하면 이 식은 맞지 않는다. 샘플 간격이 바뀌면 동일 n의 실제 시간도 달라진다.

**AMS 반증:** information-interval estimation이 Δ를 늘린 뒤 같은 n을 적용하거나, 고장 초기의 짧은 신호를 모두 잡음으로 처리하면 경보 감소와 중요 누락이 함께 발생할 수 있다. 소모품·사람·사고·차량처럼 짧은 사건도 실제 대응 필요와 무관하게 길이만으로 분류하지 않는다. Δ와 n을 독립 레버로 기록하고 지속시간 n−1,n,n+1 샘플 및 위상 이동을 포함하여 경계 시험한다. '짧은 사건에 경보가 없었다'는 결과가 실제 안전성 향상은 아니다.

### 7.2 온라인 분류기의 정확도는 완전한 로그가 주는 착시일 수 있다

Gianluca Manca, Amirhossein Najafi, Nicola Tamascelli, Franz C. Kunze, Marcel Dix, Martin Hollender, Alexander Fay, Tongwen Chen (2025), Measuring the Robustness of Alarm Flood Classification Against Alarm Data Quality Issues, IEEE ETFA, Porto. https://doi.org/10.1109/ETFA65518.2025.11205709 ; https://ieeexplore.ieee.org/abstract/document/11205709 ; https://bibliographie.ub.rub.de/work/457198

[실증] 저자 초록은 TEP 기반 데이터로 기존 여섯 분류 방법을 평가하고 알람 누락, 거짓 알람, 폭주 탐지 지연, 순서 변경의 네 교란에 대한 강건성이 방법별·교란별로 다르다고 보고한다. 최상위 방법의 세부 성능 수치와 원자료 실행 결과는 원문 접근 제한으로 **not found**. 선행 보고서가 소개한 AFC-RobustBench 코드의 관련성은 확인했으나, 본 보고서에서는 새 학술 근거인 ETFA 연구를 추가했고 해당 코드 실행은 하지 않았다.

[제안] 완성된 연쇄의 분류 결과를 첫 알람 시점의 원인 라벨로 사용하면 미래 정보를 누출한다. 현재 t까지 실제로 전달된 이벤트열 E_≤t만을 입력으로 사용하여 다음을 측정한다.

$$
\hat c(t)=g(E_{\le t}),\qquad
T_{\rm correct}=\inf\{t:\hat c(t)=c^*\}.
$$

c*는 채점기에만 있는 참 원인. T_correct가 최초로 맞은 순간이라도 이후에 틀린 가설로 바뀔 수 있으므로 일정 검증 구간의 안정적 정답 여부와 UNKNOWN 선택도 기록한다. 마감 d 이후에만 맞은 분류는 해당 대응의 온라인 성공이 아니다. 전체 에피소드 accuracy와 마감 이전 correct-and-stable 비율을 구분한다. 검증 시드를 먼저 봉인하고 시간 순서·설비·운전 상태를 분리한다. 같은 연쇄의 접두열이 학습과 평가에 동시에 들어가지 않게 한다.

### 7.3 공활성·상관·PCA의 일치가 인과 또는 대응 동치를 보장하지 않는다

[수학/제안] 두 알람 X,Y가 같거나 상관계수 1인 관측열을 갖더라도, 데이터 생성 모형 1(X→Y)과 모형 2(잠재 변수 Z가 X,Y 모두를 만듦)를 관측값만으로 구별할 수 없는 예가 있다. X와 Y가 같은 조치로 해소된다는 결론도 자동으로 나오지 않는다. 동시성 기반 알고리즘의 상존 경보 연결 위험은 선행 보고서가 사용한 Manca & Fay (2021), IEEE Access, Detection of Historical Alarm Subsequences Using Alarm Events and a Coactivation Constraint에서 이미 설명했다. https://d-nb.info/137864901X/34 ; https://doi.org/10.1109/ACCESS.2021.3067837

추가 반증: PCA가 높은 분산의 흔한 증상을 대표하고 독립적인 중요 센서는 버리는 상황을 시험한다. 수학적 합성 반례로 공분산 행렬 diag(100,1)에서 제1주성분은 첫 센서 방향이다. 두 번째 센서만 위험 지표라면 제1주성분은 위험의 정보를 포함하지 않는다. 이는 PCA를 금지하자는 것이 아니라, 분산 최적화와 안전상 필요한 증거 보존을 다른 목적으로 두어야 한다는 뜻이다. AMS의 실제 PCA 성능과 사용 변수는 이 조사에서 실행·확인하지 않았다.

[제안] 군집 오병합을 개별 중요 의무 기준으로 평가한다. 대형 정상 그룹의 pairwise F1이 좋아도 중요 고장 하나를 병합하면 실패. 서로 다른 조치 의무 j,k를 동일 그룹으로 표시하더라도 독립 경보와 별도 의무가 유지되어야 한다. 같은 시간창·같은 태그·같은 원인 1위만으로 자동 억제 금지. 복수 원인일 가능성을 출력에서 허용한다.

## 8. 공개 자료: 실패를 재생할 수 있는 기록과 재생 불가능한 것을 구분

선행 보고서의 포장설비/TEP/FCC 데이터 목록은 반복하지 않는다. 대신 사고 조사 원자료와 교란 실험에서 얻을 수 있는 반증 자료를 추가한다.

| 공개 자료와 확인한 범위 | 가능한 실패 시험 | 해서는 안 될 해석 |
|---|---|---|
| NTSB Marshall 조사 docket DCA10MP007. 공개 목록에 379개 항목, 142번 SCADA data log, 147번 MBS/액주 분리 경보 요약, 196·197번 날짜별 SCADA Alarms and Pipeline Operator Comments PDF 등 존재. https://data.ntsb.gov/Docket/?NTSBNumber=DCA10MP007 | 실제 기록의 순서·발화/복귀·상태 메시지·조치 로그 유형 구별, 기존 가설을 반박하는 새 증거의 보존 | 반도체 인간 응답 계수나 그룹화 효과를 직접 보정할 수 없음. |
| NTSB docket 196번(48쪽), 197번(14쪽) 실제 PDF. 추출 텍스트에서 날짜/초 단위 시각·운영자 조작 기록·알람 OCCURRED/CLEARED 등의 행 확인. https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=.PDF&FileName=Line+6B+Console+SCADA+Alarms+and+Pipeline+Operator+Comments_07-25-10-Master.PDF&ID=40371229 ; https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=.PDF&FileName=Line+6B+Console+SCADA+Alarms+and+Pipeline+Operator+Comments_07-26-10-Master.PDF&ID=40371230 | 실제 이벤트/상태 혼입, 반복, 후발 경보의 분류 스트레스. 해당 사고의 과거 경보 해석 실패를 사례화. | 전 행이 운전원에게 새롭게 울린 경보라 간주 금지; 실제 시선/인지/안전 조치 완전 정답 없음. PDF 전 행을 파싱·검산하지 않았으며 스크린샷 조회 실패. |
| Stanton 등 2000 논문 공개 원고, 제시 속도 및 표적 비율 실험 명세. https://bura.brunel.ac.uk/bitstream/2438/1624/1/Sorting_the_Wheat_from_the_Chaff_Stanton_et_al.pdf | UI 메시지 속도와 신호 비율을 직교 설계하는 합성 시험 | 개인별 응답 원시 데이터 및 독립 재현 가능한 코드 not found. |
| Manca 등 2025 ETFA 저자 초록. https://ieeexplore.ieee.org/abstract/document/11205709 ; 관련 공개 코드 https://github.com/GianMan89/afc-robustbench | 누락/허위/시간 순서/탐지 지연 교란 시험 설계 | 데이터·코드 실행 및 정확한 성능 재현 not found; 그룹 UI 인지 성능과 다름. |

[제안] 실제 조사 로그를 재생할 때 발생 종류, 같은 시각의 tie, 중복 표기, ACK의 존재 여부, 출처 및 추출 행 번호를 유지한다. 시각의 정밀도를 임의로 높이거나 'CLEARED'를 '사람이 적절히 해결'한 것으로 바꾸지 않는다. 자료의 라벨이 없으면 UNKNOWN으로 남긴다. 파일 변환 후 hash, 추출 규칙, 검증 결과를 남긴다. 일반 공개 자료는 실패 유형을 보강하는 외부 반례이며 TAKT 물리 모델의 검증 대체물이 아니다.

## 9. 짝지은 반증 재생: 실제로 계산한 작은 합성 시험과 TAKT 검증 계획

### 9.1 실행된 합성 대기열 시험(사람 실험 또는 TAKT 실행 아님)

이 조사 중 동일 원시 연쇄를 세 표시 정책으로 재생하는 결정론적 단일 자원 비선점 큐를 JavaScript로 계산했다. 외생 고장 시점·중요 대응 서비스·마감은 정책 사이에 고정했다. 아래 수치는 문헌 실측이나 안전 설정이 아니라 반례를 만들기 위해 선택한 가상 입력이다.

- A: 우선순위 비묶음(현재 사용 중인 제품 기준판과 동일하다고 가정하지 않음), 각 일반 신호의 검토 작업을 분리.
- G: 일반 신호가 모두 동일 평가 업무로 처리 가능하다고 가정하고 묶음 평가 작업 1개, 중요 신호 독립 즉시 표시.
- H: G와 같은 카드 수이지만 중요 신호를 잘못 숨겨 나중에 풀어 주는 결함 대조군.
- 모든 팔의 서비스는 비선점, 큐가 비면 다음 이벤트까지 시각을 전진한다. 가용 작업 중 중요 우선, 동순위는 도착/ID순. 서비스 완료를 유효 대응으로 단순화하며 실제 사람의 인지·물리 지연은 포함하지 않았다.

| 시나리오 | 0초 일반 신호 수 n | 일반 각각 s(초) | G 묶음 평가 g(초) | 중요 발생 a(초) | 중요 서비스 c(초) | 마감 d(초) | H 중요 표시 지연 후 시각(초) |
|---|---:|---:|---:|---:|---:|---:|---:|
| S1: 묶음이 긴 비선점 작업 | 5 | 10 | 25 | 12 | 8 | 32 | 40 |
| S2: 묶음이 실제 중복 업무 제거 | 4 | 15 | 20 | 46 | 5 | 65 | 60 |
| S3: 아주 적은 경보이나 절대 마감 불가능 | 1 | 2 | 2 | 3 | 5 | 7 | 40 |

재현 규칙(의사코드):

    jobs = [n ordinary jobs at t=0 with service s] if A
           else [one group job at t=0 with service g]
    jobs += [critical job at a if A or G else hidden_until, service c]
    t = 0
    while jobs:
        ready = jobs with arrival <= t
        if ready is empty:
            t = minimum arrival in jobs
            ready = jobs with arrival <= t
        j = choose ready by critical first, then arrival, then id
        start[j] = t
        t = t + service[j]
        finish[j] = t
        remove j
    delay = finish[critical] - original_critical_arrival
    miss = finish[critical] > deadline
    hidden = visible_time[critical] > original_critical_arrival

실제 계산 출력:

| 시나리오 / 정책 | 원시 신호 수 | 화면 발화 카드 수 | 중요 독립 표시(초) | 중요 시작(초) | 중요 완료(초) | 원시 발생→완료(초) | 마감 실패 | 숨김 |
|---|---:|---:|---:|---:|---:|---:|---|---|
| S1 A | 6 | 6 | 12 | 20 | 28 | 16 | 아니오 | 아니오 |
| S1 G | 6 | 2 | 12 | 25 | 33 | 21 | 예 | 아니오 |
| S1 H | 6 | 2 | 40 | 40 | 48 | 36 | 예 | 예 |
| S2 A | 5 | 5 | 46 | 60 | 65 | 19 | 아니오 | 아니오 |
| S2 G | 5 | 2 | 46 | 46 | 51 | 5 | 아니오 | 아니오 |
| S2 H | 5 | 2 | 60 | 60 | 65 | 19 | 아니오 | 예 |
| S3 A | 2 | 2 | 3 | 3 | 8 | 5 | 예 | 아니오 |
| S3 G | 2 | 2 | 3 | 3 | 8 | 5 | 예 | 아니오 |
| S3 H | 2 | 2 | 40 | 40 | 45 | 42 | 예 | 예 |

**판정:**

- S1: G가 카드 수를 66.7% 줄이고 총 일반 작업시간도 50→25초로 줄였지만, 중요 완료는 5초 지연 및 마감 실패. G 기각. 눈앞에 중요 알람이 계속 보이는 것만으로 부족하다.
- S2: G가 60% 카드를 줄이고 중요 완료를 14초 단축했다. 이 시나리오의 중요 게이트에 한해 통과. H는 마감과 A 대비 완료시간이 동일하지만 숨김 발생으로 기각. G의 전체 일반 대응 및 경제성 검증은 하지 않았다.
- S3: 10분 창의 경보 수가 2건에 불과해도 A/G 모두 실패. 상대적 비열등만으로 기준판의 결함을 덮지 않는다.
- 3개 시나리오에서 G의 중요 완료 지연 차이의 단순 평균은 (5−14+0)/3=−3초로 개선된 것처럼 보인다. 그러나 S1의 중요 신규 실패를 상쇄할 수 없다. 따라서 이 시험군 전체에서 G는 기각이다. 해당 값은 통계적 효과 추정이 아니라 의도적으로 구성한 3개 반례의 산술이다.

재생의 가설과 판정 근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index . 입력 수치와 알고리즘은 자체 합성이다.

### 9.2 다음 TAKT 재생에서 의도적으로 깨뜨릴 것

실제 기준판 A0(현재 켜져 있는 정책), 우선순위 비묶음 A2, 가역적 묶음 G, 상태 억제까지 포함한 S, 결함 대조군 H를 따로 실행한다. 표시 속도, 큐 선점, 그룹화, 억제, 탐지 민감도, 레버 후보 평가 정책을 한꺼번에 바꾸지 않는다. 같은 초기 상태와 외생 고장·시드, 책임자, 시간축, 위험 마감을 사용한다. 개방 루프는 동일 원시 로그, 폐쇄 루프는 조치 효과에 따른 이후 신호 변화 허용. 정답 fault_id와 action_id는 채점기 전용이다.

| 반증 ID | 동일 고장 연쇄에 대한 교란 | 기각 증거 |
|---|---|---|
| X036-C01 | 첫 고장에 이미 집중한 뒤 두 번째 독립 중요 고장, 발생 시점을 앞/뒤로 이동 | 후발 중요 인지율 저하, 새 중요 조치 지연 |
| X036-C02 | 긴 상존 경보가 여러 시간창과 서로 다른 설비를 연결 | 독립 조치 오병합, 오래된 ACK 전파 |
| X036-C03 | 동일 센서/공정 상태이나 실제 독립 위험이 존재, AMS 원인 1위가 틀림 | '정상 전이' 또는 기존 그룹을 이유로 중요 경보 누락 |
| X036-C04 | 정상 모드 전이 가설의 버전/센서 시각 불일치 | 설계 억제가 중요 신호의 최초 발화를 늦춤 |
| X036-C05 | 샘플링 위상 이동·on-delay 경계·짧은 실제 위험 | 타이머로 중요 신호가 사라짐 |
| X036-C06 | 로그 이벤트 누락, 허위 추가, 재정렬, 지연 및 조합 | 원인 확신 증가에도 중요 독립 의무 소실 |
| X036-C07 | 중요 신호가 그룹 생성/재정렬/보류 만료/교대 중 도착 | 독립 즉시 가시성 H_i>0, 책임 미지정 |
| X036-C08 | what-if 79초급 작업이 실행되는 도중 새 중요 대응 요구 | 계산 대기로 마감/올바른 조치 지연 |
| X036-C09 | 정비 승인 후 미착수·실패·재발 또는 자연 종료 | ACK/승인/정상 복귀를 실제 해소로 계상 |
| X036-C10 | 낮은 알람률 + 짧은 중요 마감, 높은 알람률 + 장기 상태 정보 | 고정률 기준과 실제 중요 대응 판정 불일치 |
| X036-C11 | 다수 일반 카드 감소 대신 하나의 긴 그룹 검토 | 평균 작업량 감소에도 비선점 중요 지연 증가 |
| X036-C12 | 경보 정보 신뢰도가 낮고 교차 확인 불가/가능, 동시 일반 업무의 양 변화 | 그룹화로 반증 증거 접근을 잃거나 업무 전환 실패 |

외부 연구 근거: https://digital.library.unt.edu/ark%3A/67531/metadc1399137/m2/1/high_res_d/10189333.pdf ; https://www.ntsb.gov/investigations/Pages/DCA10MP007.aspx ; https://doi.org/10.1109/ACC.2011.5991505 ; https://doi.org/10.1109/ETFA65518.2025.11205709 ; https://depositonce.tu-berlin.de/handle/11303/9583 . 시험 ID와 시나리오는 제안이다.

### 9.3 기각 판정 및 선택 편향 통제

[제안] 각 짝의 중요 대응 의무 i에 대해 다음을 비교한다.

$$
\Delta_{i}^{\rm start}=t_{s,i}^{G}-t_{s,i}^{A},
\qquad
\Delta_{i}^{\rm effective}=t_{e,i}^{G}-t_{e,i}^{A}.
$$

$$
N_{\rm new\ miss}=\sum_{i\in C}{\bf1}\{t_{e,i}^{G}>d_i,\ t_{e,i}^{A}\le d_i\}.
$$

$$
N_{\rm new\ hide}=\sum_{i\in C}{\bf1}\{H_i^G>0,\ H_i^A=0\}.
$$

무응답은 성공 지연 0으로 대체하지 않고 기한에 실패 처리, 검열은 별도 보류. 위험 대응 없이 자연 종료했다는 것은 유효 조치의 기록이 아니며, 평가 의무의 종료 정의를 사전에 확정한다. 중요 기준판 실패가 존재하면 그 절대 수치를 같이 보고한다.

1. 결정론적 replay에서 새 중요 숨김 1건, 새 중요 누락/마감 위반 1건, 중요 대응 시작/유효 완료의 양의 짝 지연이 확인되면 기각.
2. 일반 독립 대응의 지연 악화도 별도 실패 게이트로 유지. 단순 표시 속도 개선을 전체 안전 개선으로 승격하지 않는다. 정확한 물리적 해소·경제성 판정은 별도 유지.
3. 관측 종료, 미검출, 시스템 중단, 시험 팔 변경 등으로 비교가 불가능하면 불합격 또는 보류 사유를 남긴다. 이를 성공 표본에서 제외하여 성과를 좋게 표시하지 않는다.
4. G가 통과하더라도 그 결과를 S(억제 정책)로 승계하지 않는다. 실제 의사결정의 불확실성, 잘못된 그룹 가설, 지연 교란에서 재검증한다.
5. 사람의 반복 시나리오 시험은 순서효과, 학습, 피로, 역할 차이를 교차 배정하고 해당 조건에 대한 불확실성을 추정한다. 주관적 업무량/선호도, 실제 중요 인지·정확한 조치·시작·유효 대응을 분리한다. 가상 큐의 결정론적 결과를 사람에게 일반화하지 않는다.

[수학] 실패 0건의 경우에도 유한 표본에서 안전성을 증명하지 못한다. 독립·동일 분포의 Bernoulli 시험 n개에서 0건의 실패를 관찰한 경우, 단측 95% 정확 상한은 1−0.05^(1/n)이다. 예를 들어 정말 독립적인 검증 시나리오가 62개이고 0건 실패라면 상한은 약 4.72%이다. 그러나 TAKT의 62개 pinned moment가 독립 시험이라는 증거는 **not found**, 81개 사건과도 동일 분모가 아니므로 이 숫자를 실제 안전 위험 상한으로 보고하지 않는다. 같은 연쇄 안의 센서 알람 개수로 n을 부풀리지 않는다.

비유의 차이는 동등성을 입증하지 않는다. 사람 실험에서 의미 있는 양의 지연을 허용하는 비열등성 margin은 별도 위험분석/승인 없이 설정하지 않으며, 이 조사에서는 0 악화 기준을 유지한다. 표본이 부족하면 미입증으로 보류. NRC 실험에서 객관적 차이가 제한적이고 주관적 평가가 더 민감했던 근거: https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index

## 10. 조사 한계 및 남은 의사결정

| 항목 | 확인 상태 |
|---|---|
| 기존 일반 조사 | GitHub master의 webgpt.md 읽음. 기존 출처를 확인하고 NRC·Stanton·NTSB·HSE 166·Diallo·Manzey·Bliss·Adnan·Xu·ETFA 원문/초록을 우선 추가. |
| 유료 표준 전체 전문, 반도체 역할별 안전 알람률 | not found. 공개 ISA 소개/HSE 지침 및 선행 보고서의 공개 인용에 한정. |
| HALO/DPAS 개별 원 논문·원자료, 엄밀한 직접 반복 연구 | not found. NRC의 권위 있는 문헌 평가 원문을 사용했고 조건 간 상충으로만 표현. |
| NUREG/CR-6691 전체 전문 | NRC 공개 초록 직접 열람. PDF 403으로 실패, 개별 효과량 not found. |
| Stanton 및 NTSB·NUREG/CR-6105 PDF 페이지 이미지 | 스크린샷 조회 일부 실패, 공개 추출 텍스트 이용. Adnan/Xu와 HSE 166 표지 이미지 확인. 사고 보고서 및 공개 도켓 파일 전체 파싱/독립 검산은 하지 않음. |
| Diallo 등 2026, Manca 등 2025 | 출판사/저자 서지·초록에서 확인한 범위만 사용. 전문 접근 및 정량 성능 재현 not found. |
| 실제 반도체 운전원 시선, 안전 응답시간, 장기 업무 부하, 동일 연쇄 A/B 시험 | not found. |
| TAKT 실재 알람 로그·시드 재생·물리 엔진 실행 | 수행하지 않음. 3개 합성 시나리오×3팔의 작은 큐 계산만 실행. |
| 적용 한계 | 사고는 복합 인과 사례, 실험은 참가자·환경 의존, 수학은 명시한 가정 안의 결과. 그룹 개수 목표·위험 마감·선점 정책을 임의로 실공장 기준으로 확정하지 않음. |

반대 증거를 중심으로 선택한 문헌 조사이므로 전체 문헌에 대한 체계적 문헌고찰이나 효과량 메타분석이 아니다. '알람 축소는 항상 해롭다'는 결론도 지지하지 않는다. 핵심 결정은 **묶음이 없어도 되는 상태 정보와 실제 대응 의무를 구별하고, 중요한 정보가 사라지거나 조치가 늦어지는 순간 묶음 정책을 기각하는 것**이다. 사람 시험 및 독립 위험 검토가 필요하다.

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| TAKT / AMS에서 변경할 것 | 근거 원문 URL |
|---|---|
| 카드 수·선호도가 아니라 후발 독립 중요 고장에 대한 실제 대응을 통과 기준으로 추가 | https://digital.library.unt.edu/ark%3A/67531/metadc1399137/m2/1/high_res_d/10189333.pdf ; https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index |
| 중요 비율과 제시 속도, 반복 업무량, 실제 조치 마감을 각각 측정 | https://bura.brunel.ac.uk/bitstream/2438/1624/1/Sorting_the_Wheat_from_the_Chaff_Stanton_et_al.pdf ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| 희귀 고장의 FDR와 참 이상 중 독립 조치 필요 여부 분리, 비고장 시간도 시험 | https://doi.org/10.1016/j.ress.2025.111890 |
| 낮은 신뢰도에서도 반대 증거를 조회할 수 있게 하고 동시 업무를 실험 | https://doi.org/10.1080/00140139508925269 ; https://depositonce.tu-berlin.de/handle/11303/9583 |
| 원인 1위/정상 모드 가설로 중요 경보를 자동 억제하지 않음 | https://www.ntsb.gov/investigations/Pages/DCA10MP007.aspx ; https://data.ntsb.gov/Docket/?NTSBNumber=DCA10MP007 |
| on-delay, 샘플 간격, 미경보율과 탐지 지연을 함께 최적화 | https://doi.org/10.1109/ACC.2011.5991505 ; https://doi.org/10.1109/TASE.2011.2176490 |
| 온라인 접두열만으로 분류 검증, 누락·허위·재정렬·탐지 지연 교란 | https://doi.org/10.1109/ETFA65518.2025.11205709 |
| 조용한 시점 설문·ACK·정비 승인만으로 경보를 제거하지 않음 | https://humanfactors101.com/wp-content/uploads/2016/05/the-management-of-alarm-systems.pdf ; https://www.csb.gov/assets/1/20/csbfinalreportbp.pdf?13841= |
| 실제 실패 로그를 외부 반증 자료로 재생하되 경보/상태/조치/복귀를 구분 | https://data.ntsb.gov/Docket/?NTSBNumber=DCA10MP007 |
| 평균 개선과 별개로 새 중요 숨김/누락/지연을 한 건이라도 기각, 기준판 자체의 위험도 공개 | https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.csb.gov/file.aspx?DocumentId=6275 ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards |
