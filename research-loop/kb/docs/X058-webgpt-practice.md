---
id: X058-webgpt-practice
question_id: X058
domain: game-design
source: webgpt-practice
title: 게임 숙련의 실제 작업 전이
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #35 — 게임에서 높은 점수를 얻는 능력과 실제 공장 문제를 해결하는 능력이 같은지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X058 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X058 — 게임 고득점에서 산업 현장 문제 해결 역량으로: 자격평가, 훈련 시뮬레이터 및 도입 사례

- 조사일: 2026-11-29
- 대상: 편집 가능한 공장·물류 판, 계약, 성장·해금, NPC, 고장 진단 및 운영 의사결정을 결합한 TAKT.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X058/webgpt.md (master의 원문 확인, blob e1ef56399c740ce8c4ffdddbe54b183eb469235b).
- 본 편의 차별점: 학습전이의 일반 이론과 기존 보고서의 메타분석 재서술 대신, 직무 자격·유지 교육, 장비/HMI 모델의 검증, 현장 평가의 실제 조건, 공급자 과정과 고객 사례를 중심으로 조사했다. 산업체와 공동으로 수행한 실증 연구를 포함하되 일반 교육 분야 연구의 전수 고찰은 하지 않는다.
- 근거 구분: **표준/규정** = 해당 문서의 적용 범위 안의 요구사항 또는 지침; **현장 연구** = 특정 산업 과업에서 관찰된 결과; **벤더 실무** = 공개 과정·제품·고객 사례의 설명; **미확정** = 일반화·인과효과 미입증; **제안** = TAKT 설계안; **not found** = 이번 검색으로 확인되지 않은 자료. 문헌의 수치는 실제 연구 또는 과정의 수치이고 제안의 수치는 실험 전 합의할 설계값이다. 표준의 제목·공개 범위는 확인했으나 유료 본문 전체를 취득하지 않았다.

## 0. 결론 — 교육 도구, 시험 도구, 직무 자격을 분리한다

**현재 TAKT 성공이 새로운 산업 고장 해결에 전이된다는 직접 근거는 not found.** 다만 실제 산업 훈련에는 명확한 검증 경로가 존재한다. 공인 교육과 훈련 이수뿐 아니라 실무 경험, 작업 수행 평가, 안전 조건 및 갱신을 별도 요구하는 체계가 있고, 산업용 시뮬레이터는 훈련 목적에 맞는 설비 반응과 시험 무결성을 따로 검증한다. 근거: ISO 18436-2:2014, https://www.iso.org/standard/50447.html ; OSHA 29 CFR 1910.178(l), https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; NRC 규제 지침, https://www.nrc.gov/licensing-applications/licensing-process-for-operators/faqs-for-new-reactor-operator-licensing .

실제 로봇을 이용한 KUKA 협력 연구에서는 가상 훈련이 실제 장비의 익힌 정비 절차 수행으로 이어졌지만, 종합 평가가 같아도 실제 작업은 더 느렸다. 산업 조립 게임화 연구는 실제 조립 오류를 줄일 가능성을 제시하지만, 낯선 고장 원인이나 다른 산업으로의 전이를 검증한 것은 아니다. 출처: Pratticò & Lamberti (2021), Computers in Industry 129, 103446, https://doi.org/10.1016/j.compind.2021.103446 ; Ulmer et al. (2022), International Journal of Human-Computer Studies 165, 102854, https://doi.org/10.1016/j.ijhcs.2022.102854 .

| 현장 질문 | 현재 판정 | TAKT에서 필요한 증거 | 근거 URL |
|---|---|---|---|
| 게임을 잘했는가? | 게임 내 성과로만 인정 | 계약·점수·재도전 로그 | https://doi.org/10.1016/j.ijhcs.2022.102854 |
| 배운 절차를 실제와 유사한 장비에서 할 수 있는가? | 산업 사례에서 가능, 조건부 | 별도 실습 평가, 작업 단계·시간·오류 기록 | https://doi.org/10.1016/j.compind.2021.103446 |
| 새로운 고장도 원인에 맞게 해결하는가? | TAKT 직접 결과 not found | 새 계통·증상·원인, 정보가 제한된 시험 | https://pubmed.ncbi.nlm.nih.gov/35815520/ |
| 실제 업무 자격을 인정할 수 있는가? | 게임만으로 인정 불가라는 프로젝트 방침 | 감독하 현장 평가, 직무별 권한 및 자격 기록 | https://www.iso.org/standard/50447.html ; https://www.osha.gov/etools/powered-industrial-trucks/training |
| 현실적인 그래픽이 충분조건인가? | 아님 | 기능, 관찰 정보, 반응과 제약의 목적별 검증 | https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa77-20 ; https://pubmed.ncbi.nlm.nih.gov/35815520/ |

핵심 변경 권고: 게임용 맵과 별도로 **시험판의 승인 절차**를 만들고, 교육 담당과 시험 채점 담당의 역할을 나눈다. 게임 내 XP·계약 보상·NPC 및 모델 정확성은 별개 증거로 관리한다. 훈련군 비교의 1차 결과는 처음 보는 과업에서의 안전한 복구·판단 품질이며 게임 내 점수는 2차 제품 지표이다. 직무 자격 및 실공장 생산성 향상은 그보다 별도 단계의 증거가 필요하다. 이 권고는 이하 표준·사례에서 도출한 설계안이지 TAKT에서 이미 확인한 효과가 아니다.

## 1. 표준 및 규제: 현장에서 실제로 무엇을 증명하는가

### 1.1 역량 관리와 사람의 자격

| 기관·문서(발행연도) | 공개적으로 확인한 범위 | 실무적으로 가져올 것 | 적용 제한 및 URL |
|---|---|---|---|
| ISO 10015:2019, 2판 | 역량 관리·인력 개발 체계의 수립, 운용, 유지, 개선에 관한 지침; ISO 9000 계열의 요구를 바꾸지 않음 | 직무 요구 역량과 교육목표, 결과 증거, 후속 개선을 연결 | 게임 교육의 시험 점수·효과크기를 강제하는 표준이 아님. https://www.iso.org/standard/10015 |
| ISO 18436-2:2014, 2판 | 진동을 활용한 기계 상태감시·진단 인력의 훈련, 관련 경험, 시험 및 4개 범주 | 사전 능력 구분, 시험과 경험 증거를 분리, 업무 범위별 역량 | 진동 분석 직무에 한정. ISO 공개 목록상 개정 예정. https://www.iso.org/standard/50447.html |
| ISO 18436-1:2021 / ISO 18436-3:2025 | 각각 인증기관·인증 과정, 훈련기관·훈련 과정에 관한 계열 문서 | 교육 제공자와 인증 판단의 역할을 문서화 | 공개 목록의 제목과 상태 확인; 세부 조항의 실제 내용 not found(유료 전문 미확인). https://www.iso.org/ics/03.100.30/x/ |
| 미국 OSHA 29 CFR 1910.178(l), 공식 규정 | 산업용 동력 운반차 교육은 이론, 실습, 작업장 수행 평가의 결합; 평가자의 자격, 현장 변화·불안전 행동 시 재훈련 등 | 물류 교육에서 실제 작업을 평가하고 장비·조건 변경 시 재확인 | 미국 산업용 운반차(지게차 등) 규정이지 도로 화물차 운전이나 TAKT 배차 담당자에 적용되는 규정이 아님. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 |
| 미국 NRC, 10 CFR Part 55 관련 공식 절차 | 발전소별 면허, 필기·운영시험, 시뮬레이터 및 현장 walkthrough | 평가용 설비·시험·현장 수행을 별도 승인 | 원전 운영자에 한정. 공장 게임에 법적 요건을 전용하지 않음. https://www.nrc.gov/licensing-applications/licensing-process-for-operators |
| IAEA, Recruitment, Qualification and Training of Personnel for Nuclear Power Plants, §4.18–4.19 | 강의·OJT·시뮬레이터를 결합; 사전 목표·종료 기준·브리핑·복기·교관 및 팀 수행 기준 | 훈련 시나리오 안내서, 운영팀 역할, 관찰 가능한 수행기준 | 원전 안전 지침이며 제조업 효과크기가 아님. https://nucleus.iaea.org/sites/nss-oui/Published%20Collections/m_fde4d85d-85f9-41d0-9d21-b8e4794ce8f8/m_fde4d85d-85f9-41d0-9d21-b8e4794ce8f8__3_0.Html |

현장 교육 체계가 요구하는 것은 통상 교육 이수 자체와 수행 확인을 구별하는 것이다. 예를 들어 OSHA는 감독하 훈련과 직장 내 수행 평가를 명시한다. 이것은 게임이 쓸모없다는 뜻이 아니라, 특정 훈련 도구가 해당 현장의 독립 수행 증거를 자동으로 대신하지 못함을 보여준다. OSHA 공식 가이드: https://www.osha.gov/etools/powered-industrial-trucks/training ; https://www.osha.gov/training/library/powered-industrial-trucks/training-program .

### 1.2 실제 자격·훈련에서 쓰는 숫자

아래는 해당 제도의 실제 숫자이다. TAKT의 합격점, 추천 훈련시간이나 보편적 안전 마진으로 가져오지 않는다.

| 제도/과정 | 실제 수치 | 분모·조건 | 출처 |
|---|---|---|---|
| Mobius Institute Board of Certification, 진동 Category I | 시험 70% 이상, 객관식 60문항, 2시간, 실무 6개월 | 승인 훈련 + 검증된 경험; 인증 유효 5년 | https://www.mobiusinstitute.com/training-certification-resources/ |
| 같은 제도의 Category II | 70% 이상, 100문항, 3시간, 실무 18개월 | 독립적으로 확인한 진동 분석 경험 | https://www.mobiusinstitute.com/training-certification-resources/ ; https://www.mobiusinstitute.com/professional-growth/understanding-certification/ |
| Category III | 70% 이상, 100문항, 4시간, 실무 36개월 | 일반 경로는 II 인증 포함; 예외 경로 있음 | https://www.mobiusinstitute.com/training-certification-resources/ |
| Category IV | 70% 이상, 60문항, 5시간, 실무 60개월 | III 인증 포함 | https://www.mobiusinstitute.com/training-certification-resources/ |
| OSHA 산업용 동력 운반차 | 최소 3년에 한 번 수행 평가 | 작업자별, 초기 및 조건 변화 등에 따른 재교육과 별도 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 |
| NRC RO(원자로 운전원) | 필기 75문항, 80% 이상 및 운영시험 합격 | 면허 신청자별; 원전 운영시험 | https://www.nrc.gov/licensing-applications/licensing-process-for-operators |
| NRC SRO(상급 원자로 운전원) | 총 100문항에서 80% 이상, SRO 전용 25문항에서 70% 이상 및 운영시험 합격 | 전체 필기와 별도 부분 기준, 특정 시설 자격 | https://www.nrc.gov/licensing-applications/licensing-process-for-operators |
| NRC 재자격 | 연간 운영시험, 격년 종합 필기시험 | 규제 대상 면허자에게 해당 | https://www.nrc.gov/about-nrc/covid-19/reactors/info-rtrs |

Mobius 수치는 ISO 유료 본문의 직접 인용이 아니라 인증기관이 공개한 운용 사례다. 문서에 명시된 실무 기간과 시험 조건을 적용 범위별로 등록해야 한다. 이 숫자를 게임 레벨의 숫자로 복제하는 것은 근거가 없다.

TAKT 권고: 사용자 프로필의 능력은 하나의 레벨 대신 직무-업무 단위의 벡터로 저장한다. 예를 들어 진단, 검사 계획, 복구, 생산 계획, 물류 판단, 안전 및 협업을 서로 다른 항목으로 두고, 각 항목에 증거의 종류(교육 이수/모의시험/감독 실무), 평가 버전, 담당자, 적용 가능한 대상, 재검토 조건을 연결한다. NPC의 친밀도나 XP는 자격 데이터의 입력이 아니다.

### 1.3 시뮬레이터 그 자체의 검증과 평가용 정보

| 기관·문서 | 무엇을 다루는가 | TAKT에서 가져올 검사 | 근거 URL |
|---|---|---|---|
| ANSI/ISA-77.20.01-2012, Fossil Fuel Power Plant Simulators: Functional Requirements | 화력발전 제어실 시뮬레이터의 기능 요구, 복제·모형 상세·계측 성능에 관한 기준을 다루는 위원회 범위 | 시뮬레이터의 학습용·평가용 기능과 재현할 반응을 명세 | https://www.isa.org/standards-and-publications/isa-standards/isa-77-standards ; https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa77-20 |
| NRC, ANSI/ANS-3.5-2009 관련 RG 1.149 Rev.4 및 10 CFR 55.46 설명 | 발전소 대응 시뮬레이터의 성능 시험, 시험 예측 가능성 제한, 알려진 오차가 시험에 끼치는 영향 | 기준 설비와 비교, 미해결 차이 등록, 시험 문제 누출 방지 | https://www.nrc.gov/licensing-applications/licensing-process-for-operators/faqs-for-new-reactor-operator-licensing |
| NUREG-1021 Rev.12 (Scheetz, Buchanan, Nist & Seymour, NRC, 2021) | 원전 면허 시험 절차 및 중요 과업·수행 결함 판정 개선, 공개 양식 제공 | 중요 행동의 독립 판정, 평가표 및 시험 출제·채점 통제 | https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/operator-licensing-examination-standards-for-power-reactors-nureg-1021/r12 |
| IEC 62682:2022, Management of alarm systems for the process industries | 제어시스템/HMI에서 운전자에게 제공되는 이상 경보 관리 및 대응 지원; 연속·배치·이산 공정 적용 가능 | 경보와 원인 정답 분리, 사건·경보·이력의 기록, 조치 전 실제 이용 가능 정보 | https://webstore.iec.ch/en/publication/65543 ; https://webstore.iec.ch/en/publication/80816 |
| ISA-101.01-2015, Human Machine Interfaces for Process Automation Systems | 안전·사용성·운영을 고려한 HMI 생애주기 | 현장형 시험 UI, 경보/표시/조작의 일관성과 사용성 검토 | https://www.isa.org/standards-and-publications/isa-standards/isa-101-standards |
| SEMI E10-0422, RAM and Utilization | 관찰기간에 상호 배타적인 기본 장비 상태 6개와 신뢰성·가용성·정비성·이용률 지표 | 엔진 상태를 장비 상태 정의와 연결, 교육 보상과 장비 KPI 분리 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |

ISA·IEC·SEMI의 공개 범위는 확인했지만 세부 수치 허용오차나 유료 조항의 식은 not found. 이 문서들에서 게임 학습전이를 인증하는 공통 허용오차, 최소 게임 시간, 표준화 효과크기 또는 transfer-regret 기준은 not found. VDA·VDI·SAE·ASTM에서 편집 가능한 공장/물류 게임의 새 고장 전이를 직접 인증하는 공개 표준 역시 이번 조사에서 not found. 관련 직무나 기계 규정 자체가 없다는 주장이 아니다.

### 1.4 충실도 수용 검사(제안)

원전 규제의 핵심은 고급 그래픽 자체가 아니라 시험을 위한 적합성과 관리되는 차이이다. TAKT에는 시험에 사용되는 행동/결과의 계약을 작성한다. 각 시험판에 실제 설비·공정과 같은 것, 축약한 것, 다른 것, 아직 확인되지 않은 것을 명시한다. NRC의 시뮬레이터 검증과 별개 시험 보호 절차를 참조한다: https://www.nrc.gov/licensing-applications/licensing-process-for-operators/faqs-for-new-reactor-operator-licensing .

| 충실도 항목 | 수용 시험 제안 | 예시 실패 |
|---|---|---|
| 기능·인과 | 전문가가 제공한 정상/이상 입력에 대한 시뮬레이터 응답 비교, 정상 복귀 조건 확인 | 실제로 복구 불가능한 조치가 게임에서는 수율을 즉시 회복 |
| 관측 정보 | 역할별로 이용 가능한 센서·알림·문서·이력·검사의 시간과 정확도 검토 | 실제 현장에는 없는 진짜 원인 표시 |
| 물리 조작 | 조작의 종류와 제약을 검토; 실제 공구 조작이 교육 목표라면 별도 실습 | 화면 클릭이 실제 유지보수 숙련을 대체한다고 주장 |
| 인지·조직 | SOP, 작업허가, 의사소통, 검사비·작업 제한 검증 | 작업자가 혼자서 권한 밖의 장비 설정 변경 가능 |
| 경제 | 독립 장부의 비용·정시율·품질·잔여 주문 일관성 검사 | 시험 종료 시 미해결 비용을 숨김 |
| 시험 무결성 | 시험용 맵·시드·답·출제자 권한, 시나리오 변경 기록 | 훈련 과정에서 본 시험의 고장 순서를 알 수 있음 |

제안하는 반응 검증식:

$$
e_{r,k}(t)=y^{sim}_{r,k}(t)-y^{ref}_{r,k}(t), \quad
RMSE_{r,k}=\sqrt{\frac{1}{n}\sum_{\ell=1}^{n}e_{r,k}(t_\ell)^2}.
$$

$r$은 검증 시나리오, $k$는 관찰 변수, $y$는 해당 변수의 물리값, $t_\ell$은 같은 물리시간에서 비교하는 표본, $n$은 유효한 동기화 표본 수이다. RMSE 단위는 변수 단위(예: K, Pa, 개수)와 같다. 서로 다른 단위의 RMSE를 그대로 합산하지 않는다. 경보 발령·정지·승인 등 이산 사건은 시점·순서·상태 일치 및 허용오차로 별도 검증한다. 허용 기준 $\epsilon_{r,k}$는 시험 목적, 계측 오차, 위험에 따라 사전 합의한다. $RMSE_{r,k}\leq\epsilon_{r,k}$만으로 전이를 증명하지 않는다. 공식 표준의 RMSE 허용치라는 주장이 아니라 모델 검증을 운영화한 제안이다. TAKT 과업별 실측 허용오차: not found. 근거 방향: ISA 시뮬레이터 범위 및 NRC 가이드, 상기 URL.

## 2. 벤더 교육에서 보이는 실제 훈련·평가 구조

### 2.1 과정과 사전 숙련

| 공급자/과정(공개 카탈로그, 조사일 기준; 개별 게시연도 미표기) | 실제 내용과 수치 | 시사점(제안) | 근거 URL |
|---|---|---|---|
| Siemens SITRAIN TIA-SERV1, 대면 | 5일; PLC, I/O, HMI, 구동장치 및 벨트 모형에서 진단·시운전 | 초보에게 구체적인 실제 인터페이스·고장 관찰 방법을 교육 | https://www.sitrain-learning.siemens.com/en/product/chapter/44AAOSD/course/44AACMK/description.do |
| Siemens TIA-SERV1, 온라인 | 5일; 가상 S7-1500 및 컨베이어 실습 | 가상 실습도 기존 장비 목표와 연결 | https://www.sitrain-learning.siemens.com/en/product/chapter/44AAOSD/course/QA3495R/description.do |
| Siemens TIA-SERV2 | 선행 SERV1 수준 및 실무 적용 경험, 온라인 입문 평가; 특정 영국 과정 안내는 정답률 70% 초과를 준비 수준으로 제시 | 게임 레벨이 아니라 독립 입문 진단으로 배치 | https://www.sitrain-learning.siemens.com/en/product/chapter/44AAOSD/course/44AACEQ/description.do ; https://www.sitrain-learning.siemens.com/en/product/chapter/none/course/91AABDI/description.do |
| Siemens TIA-SERV3 | 5일, 선행 SERV2 또는 SYSUP 수준 및 경험; 프로그램·HMI·통신 진단 | 고난도 과제의 실제 직무 범위와 사전 요구를 분리 | https://www.sitrain-learning.siemens.com/en/product/chapter/44AAOSD/course/44AACER/description.do |
| Rockwell Automation CCP153-EL | 8시간 e-learning; Level 1 또는 동등 경험; 제어기·I/O·노이즈·설정 오류의 체계적 진단과 복구 | 동일 증상이라도 하드웨어/소프트웨어/신호 문제를 구별하는 훈련 | https://www.rockwellautomation.com/en-us/support/workforce-development-training/learning-plus/studio-5000-logix-designer-lvl-2-ctrllgx-maint-trblsht-ccp153-el.html |
| SEMI University Electronic Troubleshooting | 3일, 정원 14명; 회로 실습, 데이터시트, 멀티미터·오실로스코프 등 | 검사 도구를 사용하고 근거를 읽는 과업을 별도 목표로 설정 | https://www.semi.org/jp/semi-university/onsite-training-course-catalog |

공개 과정에서 제시하는 학습목표·일수·선수조건은 벤더 실무 자료이며 효과를 입증한 무작위 대조 시험이 아니다. 동일 훈련 시간, 미공개 고장, 독립 현장 평가로 산출한 과정별 Hedges g, 숙련별 장기 성과, 해당 과정의 원자료: not found. Siemens의 특정 입문 평가 70%는 해당 과정의 준비 수준이지 다른 직무의 자격 점수가 아니다.

### 2.2 고객 사례: 교육 효과와 시스템 개발 효과가 섞일 수 있다

Yokogawa의 Iowa Fertilizer Company OTS 사례에서는 제어/안전 시스템 데이터베이스가 3개월 지연되었으나 모델 및 데이터베이스 수정으로 비숙련 운전자 교육을 예정대로 시작할 수 있었고, 벤더는 제어 시스템의 문제를 예정 시점보다 8개월 앞서 발견했다고 보고했다. 출처: Yokogawa, Operator Training Simulator Application Reduces Start-up Time at Iowa Fertilizer Complex, 게시연도 not found, https://www.yokogawa.com/cn/library/resources/references/operator-training-simulator-application-reduces-start-up-time-at-iowa-fertilizer-complex/ .

이는 중요한 도입 사례이지만, 8개월은 개인의 학습 전이 효과나 훈련시간 단축량이 아니다. OTS로 제어 설계 오류를 미리 발견하고 수정한 효과, 가동 준비 효과, 교육 효과가 함께 존재한다. 무작위 대조군, 참가자별 신규 문제 성과, 순수 훈련의 시간 절감량, 효과크기, 지연 시험은 공개 사례에서 not found.

TAKT에서도 엔진 자체를 개선하면서 교육 효과를 측정하면 둘이 섞인다. 실험 동안 엔진·시험 채점·문항·안전 기준의 버전을 고정하고, 엔진 오류 발견 건수와 인간의 학습 성과를 별개 로그로 보고할 것을 권고한다. 새 UI 또는 AMS 추천으로 사용자 수행이 개선된 경우 그것이 도구가 있는 상태의 성과인지 도구 없이 유지된 능력인지 분리한다.

## 3. 산업 현장 실증 연구 — 실제 작업을 평가한 결과와 한계

두 시드의 정확한 서지는 검증했다. 기존 일반 보고서에서 이미 상세히 다룬 문헌이므로 본 편에서는 산업 자료를 해석하는 경계조건만 기록한다.

- Doozandeh & Hedayati (2022), IISE Transactions on Occupational Ergonomics and Human Factors 10(3), 117–134, https://pubmed.ncbi.nlm.nih.gov/35815520/ ; https://doi.org/10.1080/24725838.2022.2099483 . 25개 연구, 57개 실험, 1,481명. 중간 충실도가 특히 낮은 사전 숙련에서 유리했고 높은 숙련 및 전자 시스템의 경우 충실도 상승의 긍정적 관계가 관찰됐다. 단일 최적 충실도는 없었다. 이 결과를 현장 표준의 요구값으로 사용하지 않는다.
- Wouters, van Nimwegen, van Oostendorp & van der Spek (2013), Journal of Educational Psychology 105(2), 249–265, https://doi.org/10.1037/a0031311 ; https://research-portal.uu.nl/en/publications/a-meta-analysis-of-the-cognitive-and-motivational-effects-of-seri/ . 학습 d=0.29(k=77, N=5,547), 유지 d=0.36, 동기 d=0.26(유의하지 않음). 평균은 공장 고장 진단·물류 운영의 신규 과제 전이에 대한 효과가 아니다.

### 3.1 KUKA: 실제 로봇을 조작하는 시험에서 가상 훈련의 이점과 손실이 공존

F. Gabriele Pratticò & Fabrizio Lamberti (2021), Computers in Industry 129, 103446. DOI: https://doi.org/10.1016/j.compind.2021.103446 . 공개 저자본: https://iris.polito.it/retrieve/handle/11583/2874574/e384c433-3e2c-d4b2-e053-9f05fe0a1d67/body_with_names.pdf ; 저장소: https://iris.polito.it/handle/11583/2874574 .

KUKA 교육 담당과 실제 로봇의 경정비 절차를 대상으로 교육을 구성했다. 자원자 18명(각 군 9명), 78%는 산업 로봇에 익숙하지 않았으며 나머지도 경험이 적었다. 무작위로 표준교육(STG)과 VR 자습(VRG)으로 나누었다. 평가 때는 회사 교관이 실제 장비의 수행을 관찰했으며 안전상 필요한 경우에만 중단 개입할 수 있었다. 평가 방식은 7문항/5분 퀴즈, 실제 작업의 단계별 시간, 오류 및 교관 평가를 포함했다.

| 평가 | STG(표준) | VRG | 해석 |
|---|---:|---:|---|
| 훈련 평균 시간(분, 논문 표기 ± 산포) | 90.7 ± 4.8 | 36.3 ± 8.2 | 훈련 시간이 같지 않은 연구 |
| 실제 절차를 독립 완료 | 9/9 | 9/9 | 익힌 절차의 실제 장비 수행 |
| 교관 종합 평균 점수 | 7.89 | 7.89 | 유의 차이 없음; 동등성 입증은 아님 |
| 실제 절차 총 시간(초, Fig. 6) | 767 | 1,035 | VR군이 유의하게 더 느림 |
| 펜던트 관리 평가(평균 점수) | 8.00 | 9.22 | VR군 유리 |
| 장비 관리 평가(평균 점수) | 7.56 | 8.89 | VR군 유리하나 신중한 조작으로 더 느렸을 가능성도 저자가 논의 |

출처: 위 저자본 §4, §5.1–5.2 및 Fig.6. 수치는 해당 그림의 텍스트 추출을 바탕으로 했고 웹 캡처 시도는 캐시 오류였다. 점수는 연구에서 사용한 교관 척도이며 TAKT의 게임 점수가 아니다. 두 교육의 인력 투입 방식도 동일하지 않다.

계산 예(표의 평균에서 직접 유도):

$$
Saving_{train}=1-36.3/90.7\approx 0.600, \qquad
Slowdown_{test}=1035/767-1\approx 0.349.
$$

훈련 평균은 약 60.0% 짧지만 실제 시험 수행시간은 약 34.9% 길다. 이 두 값은 각각 표준군 훈련시간/시험시간을 분모로 삼은 비율이며 논문의 별도 표준화 효과크기가 아니다. 표본이 작고 익힌 정비 절차를 시험한 것이므로 미학습 고장에 대한 원거리 전이 또는 숙련 정비사 효과는 not found. 지연 유지, 같은 훈련시간에서의 비교, 원자료 기반 안전 비열등성은 이 연구에서 확인하지 못했다.

### 3.2 초보 작업자, 숙련 기술자 및 게임화 사례

| 산업 연구(저자/연도/학술지) | 비교와 관찰 | 중요한 제한 | URL |
|---|---|---|---|
| Kalkan, Karabulut & Höke (2021), Arabian Journal for Science and Engineering 46, 12697–12708 | VR·조립 경험 없는 공장 작업자 112명; 무작위 사후설계 56명, 매칭 사전/사후 무작위 설계 56명. 논문 초록은 훈련시간 25% 감소, 복합 조립 수행 27.9% 개선, 6개월 품질보고에서 조립 결함률 89% 감소 보고 | 90개 부품 클러치 조립 사례. 초록 수준 확인이며 각 성과 원자료·분모·CI·다른 고장 전이 not found. 결함률 개선을 모두 훈련 때문이라고 단정하지 않음 | https://doi.org/10.1007/s13369-021-06138-w ; https://research.hacettepe.edu.tr/en/publications/effect-of-virtual-reality-based-training-on-complex-industrial-as-4/ |
| Gavish et al. (2015, 온라인 2013), Interactive Learning Environments 23(6), 778–798 | 숙련 기술자 40명, 4개 무작위 군. 실제 액추에이터 조립에서 VR과 영상 대조의 최종 수행 차이 유의하지 않음; AR군은 실제 장비+영상군보다 미해결 오류가 적었고 VR/AR 훈련 시간은 각각 대조군보다 길었음 | 숙련자의 천장 효과 가능성을 저자가 제안; 고장 진단 일반화 및 시간 일치 효과는 not found. 유의하지 않음은 동등성 아님 | https://doi.org/10.1080/10494820.2013.815221 ; https://www.iris.santannapisa.it/handle/11382/510917 |
| Ulmer, Braun, Cheng, Dowey & Wollert (2022), International Journal of Human-Computer Studies 165, 102854 | 실제 산업 부품 조립에서 게임화 VR군 26명, 비게임화 VR군 27명; 최소 3회 VR 연습 후 실제 조립. 난이도·오류 확률을 단계화한 게임군에서 실제 오류·자기 수정·지원 사용 감소 보고 | 논문 highlights의 전체 79명과 초록의 두 군 53명을 혼동하지 않음. 전체 분모 차이, 구체적 평균·SD·효과크기·지연 평가 not found(초록 범위). 점수와 레벨/난이도 개별 효과를 분리할 수 없음 | https://doi.org/10.1016/j.ijhcs.2022.102854 ; https://www.sciencedirect.com/science/article/pii/S1071581922000805 |
| So, Macrowski, Dunston, Proctor & Goodney (2016), ASCE Construction Research Congress, 1968–1977 | John Deere 시범 현장에서 실제 굴착기만 훈련한 군과 시뮬레이터 군을 비교, 동일 실제 장비에서 trench-and-load 과업 평가; 시뮬레이터 군이 10시간 연습 후 실제군 수준 도달 보고 | 운전·조작의 특정 과업에 한정, 낯선 고장/배차 판단 아님. 초록 수준, 표본수·CI·비열등성 시험 not found | https://doi.org/10.1061/9780784479827.196 |

이 표는 서로 다른 산업, 대상, 과업, 훈련량 및 평가 척도에 대한 관찰값을 보여준다. 숙련별 상반된 결과를 직접 비교한 하나의 실험이 아니므로 초보자가 항상 유리하다거나 숙련자에게 VR 효과가 없다고 판단하지 않는다. 고장 진단 자체에 관한 숙련·충실도 조절의 방향은 시드 Doozandeh & Hedayati (2022)와 일치 여부를 시험할 가설이다. 실제 조립·운전·정비 절차 전이와 새로운 원인 진단의 전이를 엄격히 구별한다.

### 3.3 게임 요소 자체가 영향을 줄 수 있지만 점수 최적화는 별개

Ulmer et al.에서는 더 높은 훈련 난이도에서 오류가 증가하여 주관적 유능감이 낮아져도 실제 조립 오류가 감소할 수 있었다고 보고한다. 출처: https://doi.org/10.1016/j.ijhcs.2022.102854 . 따라서 사용자 만족도, 즉시 게임 점수, 그리고 실제 장비에서의 오류는 같은 변수로 합산하지 않는 편이 타당하다. 하지만 연구가 사용한 점수와 단계적 난이도의 결합을 XP만의 효과라고 해석하지 않는다.

TAKT의 성장과 NPC는 제거할 대상이 아니라 실험할 제품 요소다. 단계가 올라갈 때 고장의 다양성, 정보 불확실성, 제약, 복기 피드백을 조정하는 경우 새로운 원인 진단에 도움이 되는지 별도 검증한다. 무한 재시도, 답을 직접 제시하는 NPC, 특정 행동에만 보너스를 지급하는 등의 규칙을 두고도 전이가 유지되는지 시험한다. 최적 점수 배수·NPC 빈도·진행 속도·계약 수 및 조합별 효과: not found.

## 4. 평가에서 무엇을 '새롭다'고 볼 것인가 — 실무 시험의 과업 경계

이 절은 프로젝트 설계 제안이며 기존 일반 보고서의 F0–F4 분류를 유지하되 실제 자격시험의 과업·증거 연결을 추가한다. 근거: https://www.iso.org/standard/50447.html ; https://www.nrc.gov/licensing-applications/licensing-process-for-operators/faqs-for-new-reactor-operator-licensing ; https://www.osha.gov/etools/powered-industrial-trucks/training .

| 평가 수준 | 훈련과 달라지는 것 | 허용 주장 | 현장 평가 방식 |
|---|---|---|---|
| F0 익숙한 게임 | 없음 또는 난수만 변경 | 게임 숙련 | 점수·완료·재플레이 |
| F1 가까운 전이 | 동일 계통·원리, 다른 장치 이름·위치·초기값 | 해당 원리의 적용 범위 일부 | 미공개 사례, 실제 정보만 사용 |
| F2 새로운 내용 | 원인 계열·상호작용·제약 변경, 새 설비·물류망 | 미학습 과업에서의 진단·운영 | 증상 겹침, 상이한 실제 원인, 복구 후 검증 |
| F3 독립 환경 | 게임 보상·NPC·UI 제거, 현장 작업표·도면·자료 | 독립 시험 환경 전이 | 평가자가 모르는 훈련군, 별도 시험 UI |
| F4 실제 현장 | 독립 실습 장비 또는 감독하 실제 업무 | 해당 장비·업무 범위의 행동 전이 | 허가·안전·시간·장비 제약, 실제 작업 검증 |
| D 지연 | 동일 목표의 새로운 시험 형태, 시간 간격 | 특정 평가층에서 유지 | 훈련·현장 재노출 기록 |

같은 물리 시스템이어도 신규 원인 진단이 아닐 수 있고, 실제 장비를 썼다고 다른 원리를 이해했다는 뜻도 아니다. F4는 F2와 별개 축으로 기록한다. KUKA 연구는 실제 환경에서 배운 절차의 수행을 평가했으므로 F4형 환경 변화가 있되 새로운 원인 계열의 진단이 아니다. 근거: https://doi.org/10.1016/j.compind.2021.103446 .

### 4.1 사전 정보와 직무 권한을 고정

시험판의 결정 시각 $t$에 이용 가능했던 정보집합을 다음으로 정의한다(제안).

$$
I_{i,j,t}=(O_{\le t},A_{\lt t},D_t,B_t,P_t), \qquad
a_{i,j,t}\in\mathcal A(I_{i,j,t}).
$$

$i$는 참가자, $j$는 시나리오, $O$는 시각별 관측, $A$는 이전 행동 이력, $D_t$는 그때 접근 가능한 SOP·작업지시·센서 문서, $B_t$는 검사비·시간 등 잔여 예산, $P_t$는 역할·허가·권한이다. $I$에는 미래 사건, 잠재 원인 정답, 전체 시뮬레이션 상태, 이후의 AMS 분석 결과를 넣지 않는다. 출처 방향: IEC 경보·운전자 대응 https://webstore.iec.ch/en/publication/65543 ; NRC 시험 무결성 https://www.nrc.gov/licensing-applications/licensing-process-for-operators/faqs-for-new-reactor-operator-licensing .

| 교육/평가 모드 | 허용 정보 | 평가의 의미 |
|---|---|---|
| 튜토리얼 | 정답 해설·힌트·안전한 재시도 | 학습 기회 제공 |
| 지원된 현장형 훈련 | SOP, AMS, 현장형 NPC 문의, 정해진 검사 | 도구 포함 직무 수행 |
| 독립 시험 | 양 군 공통 문서·센서·질의 권한, 숨은 답/게임 힌트 없음 | 사람 능력과 합리적 조사 |
| 현장 실습 | 실제 승인된 장비와 자료, 감독, 위험 시 중단 | 특정 작업 범위에서 감독하 수행 |

AMS를 사용하는 직무 능력을 평가하는 군과 AMS가 없어도 유지된 개인 역량을 평가하는 군을 구분한다. 같은 참가자에게 두 조건을 제시할 때는 동형 문제와 순서 균형을 사용한다. 현실적으로 필요한 정보가 없는 문제는 정답 맞히기가 아니라 안전한 검사 요청·보류·보고를 채점한다. 직무 권한을 초과한 해결은 성공 처리하지 않는다.

## 5. 같은 훈련시간에서 인과효과를 검증하는 현장형 시험

### 5.1 시험 절차 및 판정 책임

NRC 공개 시험 체계와 IAEA 시나리오 안내서를 참고하여, 과정 운영자·독립 평가자·시험 관리자·분석자의 책임을 구분한다. 근거: https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/operator-licensing-examination-standards-for-power-reactors-nureg-1021/r12 ; https://nucleus.iaea.org/sites/nss-oui/Published%20Collections/m_fde4d85d-85f9-41d0-9d21-b8e4794ce8f8/m_fde4d85d-85f9-41d0-9d21-b8e4794ce8f8__3_0.Html .

| 단계 | 작업(제안) | 완료 증거 |
|---|---|---|
| 과업 분석 | 생산·정비·물류 전문가가 교육 목표와 중요한 작업, 금지 행동 및 실패 조건 선정 | 직무-목표-문항 추적표, 전문가 승인 |
| 시험판 승인 | 모델 담당자가 공정 및 자료·이력·행동 제약을 검증 | 사용 목적, 참조 데이터, 모델 차이 등록 |
| 기초 측정 | 새 시험 형태 A로 사전 검사; 실제 경험, 기존 게임 경험, 직무/교대 기록 | 원점수, 사전 층화 기준, 조작 숙련도 |
| 무작위화 | 동일 직무·기초 실력 층에서 G(게임)와 C(전통교육) 배정; 팀 훈련은 팀 단위 배정 | 배정표와 난수, 배정 은폐 기록 |
| 훈련 | 동일 시간 예산, 목표와 설명·실습·피드백 기회, 동일 교관 지원; 활성 전통교육군 | 순수 학습 시간, 접속 장애, 이탈, 교관 시간 |
| 즉시 사후 | 봉인된 형태 B; 평가자는 배정군을 모르고 사람별 행동 증거 채점 | 독립 F2/F3 결과, 오답·시간초과 포함 |
| 지연 평가 | 또 다른 형태 C, 사이 기간의 추가 경험·교육 기록 | 유지 결과, 미참여 이유 |
| 업무 확인 | 승인된 실제 또는 독립 교육용 설비에 과업 적용 | 감독관 평가, 안전, 작업 표준과 비교 |
| 잠금/감사 | 독립 채점표 확정 후 배정군 공개, 사전 정의 분석 | 원자료, 버전, CI, 실패 포함 보고 |

실험 수치 예(제안, 기존 일반편과 호환): 공통 안내 후 사전 평가; 양 군 각각 30분×3회=90분의 훈련; 즉시 평가와 4주 후 평가. 이 시간이 산업 표준에 정해진 값이라는 근거 또는 TAKT 최적값은 not found. 공개 과정의 5일·8시간·3일과 별개이다. 시간의 정의를 동일하게 적용하고 기술 장애를 기록한다. 훈련 시간은 참가자-분, 교관 시간은 교관-분으로 각각 계산한다. 테스트 시간은 훈련시간에 산입하지 않는다. 게임군만 무한 연습하도록 허용하지 않는다.

전통교육군은 동일 목표의 설명, 실제 직무 자료, 능동적인 문제 풀이·복기·피드백을 받는다. 현장의 게임 교육을 기존 과정에 덧붙였을 때의 효과는 별도 실험에서 기존 과정+게임 대 기존 과정+동일 시간의 추가 실습으로 비교한다. 게임화 자체의 효과를 분리할 경우 같은 엔진과 과업에서 보상과 성장 연출만 제거한 M군을 후속 시험에 둔다. 근거: Siemens 온라인/대면 실습 과정, https://www.sitrain-learning.siemens.com/en/product/chapter/44AAOSD/course/QA3495R/description.do ; https://www.sitrain-learning.siemens.com/en/product/chapter/44AAOSD/course/44AACMK/description.do ; Ulmer et al., https://doi.org/10.1016/j.ijhcs.2022.102854 .

같은 수의 시행을 맞추는 것은 같은 시간이 아니다. KUKA의 훈련량 차이 사례에서 본 것처럼, 시간 효율성 연구와 동일 시간 학습효과 연구를 구분한다. 실제 현장에서는 훈련자원의 절감도 가치가 있으므로 충분한 표본에서 같은 목표 수행수준에 이르기까지의 학습시간을 별도 평가할 수 있다. 근거: https://doi.org/10.1016/j.compind.2021.103446 .

### 5.2 직무 지표와 운영 지표를 분리하는 식

SEMI E10은 장비의 신뢰성·가용성·정비성·이용률 측정 범위를 다룬다. 출처: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization . 아래 식들은 프로젝트 시험용의 단순화된 정의이며 E10의 공식 식이나 인증 준수 주장이 아니다. E10식의 엄밀한 분모 및 제외 조건은 유료 전문 확인 전까지 not found.

| 지표 | TAKT 시험 정의 | 단위 및 분모 |
|---|---|---|
| 안전 해결률 | $P_{safe}=\sum_j\mathbf1[\mathrm{resolved}_j\land\mathrm{safe}_j]/m$ | 무차원, 전체 배정 유효 과제 $m$개; 미해결·시간초과 포함 |
| 중요 과업 결함률 | $P_{critical}=\sum_j\mathbf1[\mathrm{critical\ failure}_j]/m$ | 비율, 한 번 이상 중대한 실패가 있는 과제/전체 |
| 잘못된 개입 | $E_{act}=N_{unjustified}/m$ | 건/과제, 중복 행동도 사전 규칙대로 기록 |
| 전체 해결시간 | $T_j=t_{verified\ recovery}-t_{presentation}$ | 분 또는 초; 미해결은 평가 종료의 우측 검열 또는 실패로 표시 |
| 시간 제한 내 복구 | $\sum_j\mathbf1[T_j\le H\land safe_j]/m$ | 비율; $H$는 시나리오별 사전 시간 제한 |
| 정비 시간 평균(단순형) | $T_{repair}=\sum_r d_r/n_r$ | 시간/완료 정비; $d_r$은 해당 완료 정비시간, $n_r$ 완료 건수. 미완료를 따로 집계 |
| 상태 점유율 | $U_s=T_s/T_{obs}$ | 상태 $s$의 지속시간/고정 관찰시간; 상태가 완전 분할이면 $\sum_sU_s=1$ |
| 물류 정시율 | $P_{on}=\sum_{o:d_o\in W}\mathbf1[c_o\le d_o]/N_{due}$ | $W$ 평가기간, $d_o$ 납기, $c_o$ 완료 시각(미완료는 무한대); $N_{due}$ 납기 도래 작업지시 |
| 학습 자원 | $\bar T_{train}=\sum_iT_i/n_{assigned}$ | 참가자당 분; 이탈자의 시간도 집계 |
| 생산 품질 | $P_{defect}=N_{defect}/N_{inspected}$ | 검사한 단위 중 불량 단위 비율; 불량 항목 수와 혼용하지 않음 |
| 게임 KPI | 계약 완료/수락, 재도전 인원/기회 제공 인원, 포인트/세션 | 별도의 놀이 지표; 현장 자격에 넣지 않음 |

분모 0은 NA. 사람별 과제 비율을 구한 뒤 사람 단위 평균 또는 사전 지정된 다층 모형으로 분석한다. 하나의 참가자에게 여러 문제가 있다고 참가자가 여러 명인 것처럼 계산하지 않는다. 비용이 낮더라도 필수 안전조건을 충족하지 못한 행동은 자격 성공이 아니다. 위 구조의 근거: 현장 실제 작업의 시간·오류·안전 평가 https://doi.org/10.1016/j.compind.2021.103446 ; 중요 과업의 규제 평가 https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/operator-licensing-examination-standards-for-power-reactors-nureg-1021/r12 ; 장비 지표의 범위 SEMI E10 상기 URL.

### 5.3 표준화 효과크기 및 지연 유지

정부 교육 연구 평가 지침인 What Works Clearinghouse (2022), U.S. Department of Education / IES, Procedures and Standards Handbook Version 5.0, 2022년 12월 개정, Appendix E 식 E.1–E.4는 기초 차이를 조정한 평균 차이와 비조정 표준편차를 이용하는 Hedges g의 계산을 제시한다. 출처: https://ies.ed.gov/ncee/wwc/Handbooks ; https://ies.ed.gov/ncee/wwc/Docs/referenceresources/Final_WWC-HandbookVer5_0-0-508.pdf . 이 지침의 대상은 교육 연구이며 산업 훈련 자격 표준이 아니다.

TAKT에서 높을수록 좋은 연속 결과 $Y$를 선택하고, 게임군 지시자 $G_i$에 대해 사후 평가 시점별로 다음 ANCOVA를 사전 등록한다(제안).

$$
Y_{i,post}=\alpha+\tau G_i+\beta Y_{i,pre}+\gamma^\top X_i+\varepsilon_i .
$$

$G_i=1$이면 게임군, 0이면 전통교육군, $X_i$는 배정 이전에 정한 직무·숙련 등 공변량이다. $\tau$는 사전 능력을 조정한 군 간 차이(원척도). 낮을수록 좋은 비용·시간·후회는 $Y=-L$처럼 방향을 명시하고 원 단위 차이도 함께 보고한다. 지연 시점도 같은 사전 지표로 조정한다. 훈련 후 생긴 게임 점수나 자발적 연습량을 주효과의 조정변수로 넣지 않는다.

$$
s_p=\sqrt{\frac{(n_G-1)s_G^2+(n_C-1)s_C^2}{n_G+n_C-2}},
\quad
J=1-\frac{3}{4(n_G+n_C-2)-1},
\quad
g=J\frac{\hat\tau}{s_p}.
$$

$n_G,n_C$는 각 군 분석 인원, $s_G,s_C$는 사후 결과의 비조정 군내 표준편차, $g$는 무차원 표준화 차이. 이 식은 개인 배정·연속 결과에 대한 WWC 형식이다. 군집 배정·반복 측정은 별도 분산 추정과 자유도 보정이 필요하다. 사후 조정군 차이의 CI와 원척도 CI를 같이 제공한다. 이진 성공률은 위험차(%p)와 신뢰구간이 우선이며 연속형 식을 무리하게 적용하지 않는다.

즉시 효과와 유지 효과를 각각 $\tau_1,\tau_2$로 추정하고 $\tau_2-\tau_1$ 및 그 CI를 보조로 보고한다. 이 차이는 원척도 단위이며 양 시점의 과제 척도가 동등해야 한다. 단순히 $\tau_2/\tau_1$을 사용하면 즉시 효과가 0 근처일 때 불안정하므로 필수 판정으로 사용하지 않는다.

숙련 조절은 $Y_{post}=\cdots+\eta S+\theta(G\times S)$에서 $S$를 사전 기술점수 또는 사전 지정 층으로 둔다. 충실도 실험에서는 같은 목표·사례·시간에서 별도의 기능적 충실도 조건을 무작위화하고 $G\times S$ 대신 또는 별도로 fidelity×skill 상호작용을 모델링한다. 하위집단의 p값 하나만으로 상호작용을 주장하지 않는다. 산업별 최적 표본수, 기대 분산, 최소 실무 차이, 안전 한계: not found. 표본수는 파일럿에서 확인한 참가자 단위 분산과 직무 전문가가 사전 승인한 최소 차이를 사용해 산정한다.

## 6. transfer-regret: 현장에서 더 적은 자원을 써서 더 잘 판단했는가

현장 규정에 transfer-regret의 표준 식이나 합격점은 이번 조사에서 not found. 다음은 작업 전 정보, 안전 필수 조건, 복구 비용을 결합하는 **프로젝트 제안**이다. 선행 일반편의 regret을 유지하되 현장 훈련 시험에 필요한 참조 정책의 승인자·버전·가용 정보·시간 경계를 추가한다. 근거 방향: IEC 62682 경보·대응 https://webstore.iec.ch/en/publication/65543 ; NRC 중요 과업·평가 https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/operator-licensing-examination-standards-for-power-reactors-nureg-1021/r12 ; SEMI E10 지표 https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization .

### 6.1 안전·법규 제약을 먼저 판정

$$
\Pi_{safe}(I)=\{\pi:\pi\text{가 당시 허용 정보·권한·안전 제약을 충족}\}.
$$

안전 위반은 별도 실패이며 가중 비용을 줄여 통과할 수 없게 한다. 안전한 정책의 집합을 열거할 수 없다면 전문가가 허용 행동군, 금지 행동, 복수 타당한 대안을 사전 등록한다. 모든 정책은 미래를 모른다는 조건을 갖는다.

$$
L_j(\pi,\omega)=C_{stop}+C_{late}+C_{inspect}+C_{repair}+C_{scrap}+C_{logistics}+C_{terminal}.
$$

$L$은 사례 전체의 평가 비용(원 또는 일관된 비용 단위), $\omega$는 외생 사건 시드, 각 $C$는 동일 화폐/비용 단위의 서로 중복되지 않는 항목이다. 엔진/현장 데이터가 없는 비용항은 출처 미확인으로 표시하거나 별도 민감도 분석한다. 가중치는 실제 물리·운영 장부를 참조하고 XP와 무관하게 승인한다. 안전 위반을 단순 원 단위 값으로 바꿔 상쇄하지 않는다.

예컨대 물류 종료시간 $H$에서 미해결 주문의 지각을 평가할 때 다음처럼 종료까지 발생한 지각을 모두 계상하는 시험용 장부를 제안한다.

$$
C_{late,H}=\sum_{o:d_o\le H}q_or_o[\min(c_o,H)-d_o]_+.
$$

$q_o$는 주문 수량(개), $r_o$는 개·틱당 비용, $d_o,c_o,H$는 틱, $[x]_+=\max(x,0)$이다. 미완료는 $c_o=\infty$. 종료 후의 미래 손실을 추가 추정한다면 $C_{terminal}$에서 이미 이 식에 계상한 지각을 빼 중복을 방지한다. 이 식은 평가 취약점을 방지하는 내부 제안이지 산업 표준식이 아니다. 프로젝트 브리프(00-PROJECT-BRIEF.md)의 미완료 지각 비용 문제는 내부 잠정 관찰이며 공개 실증 수치는 not found. 정확한 비용 계수도 not found.

### 6.2 참조 정책과의 전이 후회

$$
V_j^*(I)=\min_{\pi\in\Pi_{safe}(I)}E_\omega[L_j(\pi,\omega)\mid I], \qquad
R_{ij}=E_\omega[L_j(\pi_{ij},\omega)\mid I]-V_j^*(I).
$$

$\pi_{ij}$는 참가자가 해당 정보 하에서 선택한 행동 규칙 또는 기록된 계획, $V^*$는 같은 정보와 권한·시간·검사 예산의 최선 기대 손실, $R$은 비용 단위/사례. 완전 최적 정책을 계산할 수 있다면 기대 후회는 음수가 아니다. 실제로는 최적성 증명이 어려우므로 전문가 또는 현재 사용되는 승인 정책 $\pi_B$와 비교하는 실무형 차이를 우선 사용한다.

$$
\widehat D_{ij}=\frac1K\sum_{k=1}^K[L_j(\pi_{ij},\omega_k)-L_j(\pi_B,\omega_k)] .
$$

$K$는 동일 조건의 시드 짝 수, $\omega_k$는 양 정책에 공통으로 적용하는 외생 시드이다. $D$가 음수이면 참가자의 정책이 해당 기준보다 낮은 비용을 냈다는 뜻이지 음의 최적 후회가 아니다. 실행 과정에서 각 정책의 관측 정보는 달라질 수 있지만 양쪽은 같은 관측 가능 규칙과 예산을 갖는다. 참가자의 실제 선택 이후 상태를 재실행할 때 새로운 상황에서의 행동 규칙을 정의하지 않은 단발 행동이라면 완전 정책을 사후 만들어내지 말고 고정 continuation 정책을 양쪽에 사용한다. 기준 정책에 미래 시드를 제공하지 않는다. 전지적 oracle 결과는 문제의 난이도 상한 점검용으로만 따로 보고한다.

$$
\Delta_D = \overline D_{C,novel}-\overline D_{G,novel}.
$$

양수는 게임군이 대조군보다 낮은 기준 대비 손실을 냈음을 뜻한다. 참가자별 사례 평균을 사용하여 한 사람이 시행을 많이 했다는 이유로 큰 가중치를 주지 않으며 사람·과업 군집과 시드 불확실성을 분석에 반영한다. 단위는 비용/사례. 표준화할 때는 $Y=-D$로 §5.3의 방식을 쓸 수 있다. 참조 정책이 최적이 아닐 경우 보고서의 지표명은 regret 대신 reference-relative loss를 사용한다.

### 6.3 수치 예시 — 답을 아는 채점과 합리적 판단을 구분

다음은 가상 비용의 예로, 실제 반도체 정비비는 아니다. 두 관측상 유사한 원인 A/B의 사전 확률이 각각 0.5이고 직접 교체 손실이 맞으면 10, 틀리면 100 비용 단위라 하자. 안전하게 원인을 구별하는 검사 비용은 5, 검사 후 적합한 조치는 10이라고 가정한다.

| 행동 | A일 때 | B일 때 | 사전 기대 비용 |
|---|---:|---:|---:|
| A용 조치를 바로 실행 | 10 | 100 | 55 |
| B용 조치를 바로 실행 | 100 | 10 | 55 |
| 검사 후 맞는 조치 | 15 | 15 | 15 |

검사 후 조치가 유일한 최적이라고 가정한 이 예에서 A용 조치의 기대 후회는 40, 검사 후는 0이다. 운 좋게 A였을 때 10을 기록한 사람에게 사후 원인 정답만 보고 더 높은 실무 능력을 부여하지 않는다. 검사가 현실적으로 불가능하거나 더 큰 위험을 야기하면 행동집합과 비용 자체를 변경한다. 이 계산은 사전 정보 기준을 설명하기 위한 가상 사례이다.

## 7. 시험 재현 자료: 공개할 수 있는 범위와 자료 부재

| 자료 | 공개 확인 범위 | 활용 | 미확인 |
|---|---|---|---|
| NRC NUREG-1021 Rev.12 (2021) | 공식 페이지에 보고서와 Word/Excel 양식 ZIP 제공 표시 | 직무 중요 과업·수행 결함·출제·채점표의 형식 참고 | ZIP 다운로드·실행은 미확인. 반도체/물류 문항이 아님. https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/operator-licensing-examination-standards-for-power-reactors-nureg-1021/r12 |
| NRC Generic Fundamentals Examinations | 종료된 원전 기초 필기시험 자료 및 제도 설명 | 직무 지식평가와 수행평가 분리의 예 | 해당 시험은 원전 기초시험; 신규 공장 고장 자료 아님. https://www.nrc.gov/licensing-applications/about-operator-licensing/history-of-rulemaking-activities-for-operator-licensing/generic-fundamentals-examinations-for-reactor-operators |
| KUKA 협력 연구 | 공개 저자본, 실험 절차·단계별 시간·평가 그림, 본문에 설문 링크 http://tiny.cc/l2p6tz 및 영상 링크 http://tiny.cc/s2p6tz 명시 | 현실 실습 시험의 양식과 계측 항목 재설계 | 단축링크의 실제 목적지 접근, 전체 참가자 데이터, 실행 VR 소프트웨어는 not found. https://iris.polito.it/handle/11583/2874574 |
| Mobius 인증 자료 | 공개 과정 요구조건, 가이드/데모 링크 | 사전 숙련 및 경험 검증의 형태 | 실제 자격시험 문항·개인별 데이터 not found. https://www.mobiusinstitute.com/training-certification-resources/ |
| SEMI University | 공개 교육 과정·교육목표 | 직무 목표와 교육자료 구성 | 시험 전체·참가자 결과 not found. https://www.semi.org/jp/semi-university/onsite-training-course-catalog |
| Siemens / Rockwell | 과정·선수조건·실습 내용 공개 | 능동 전통교육 비교군의 내용 설계 | 전체 시험 문항·현장 전이 원자료 not found. https://www.sitrain-learning.siemens.com/en/product/chapter/44AAOSD/course/44AACEQ/description.do ; https://www.rockwellautomation.com/en-us/support/workforce-development-training/learning-plus/studio-5000-logix-designer-lvl-2-ctrllgx-maint-trblsht-ccp153-el.html |
| WWC (2022) | 정부 공개 핸드북, Appendix E 효과크기·분산 공식 | 집단별 요약 통계와 효과크기의 독립 재계산 | 산업용 데이터셋이 아님. https://ies.ed.gov/ncee/wwc/Docs/referenceresources/Final_WWC-HandbookVer5_0-0-508.pdf |
| 두 시드 메타분석 | 원 논문 서지와 요약 수치, 기존 일반편의 자료 목록 | 기존 근거와 방향 비교 | 추가로 검증한 산업 훈련의 공개 연구별 원자료·메타분석 재계산 파일 not found. https://pubmed.ncbi.nlm.nih.gov/35815520/ ; https://doi.org/10.1037/a0031311 |

기존 일반 보고서에 이미 있는 Smith/Basak OSF 및 Tennessee Eastman 등 공개 자료는 반복 탐색 대상으로 삼지 않았다. 산업 훈련의 평가 양식은 공개되어도 기업의 실제 사람별 성과·장비 정보·정답은 별개이며, 이번 조사에서는 같은 참가자의 사전·사후·지연·현장 데이터가 모두 공개된 제조/물류 문제 해결 자료를 찾지 못했다. not found.

### 7.1 신규 시험판 사양(가상 과제, 구현·실행 전 제안)

다음 과제는 실물에 위험한 고장을 유발하는 작업지시가 아니라 모의/승인된 실습용 사례 정의이다. 사람에게 보여주는 데이터는 원인과 별개 파일로 관리한다. 직무 목표는 SEMI 과정의 계측기 활용, Rockwell의 하드웨어·노이즈·설정 구분, IEC 경보 및 현장 시험의 중요 과업에서 가져왔다. 근거: https://www.semi.org/jp/semi-university/onsite-training-course-catalog ; https://www.rockwellautomation.com/en-us/support/workforce-development-training/learning-plus/studio-5000-logix-designer-lvl-2-ctrllgx-maint-trblsht-ccp153-el.html ; https://webstore.iec.ch/en/publication/65543 .

| 시험 패밀리 | 훈련 예와 다른 점 | 참가자가 결정 전에 볼 자료 | 핵심 평가 | 반증할 지름길 |
|---|---|---|---|---|
| D1 설비 상태 진단 | 동일 이상 표시, 장비 자체와 관측 계통의 원인이 다름 | 상태 이력, 교정 기록, 허용된 확인 검사 | 원인별 합리적 검사와 안전한 조치 | 항상 표시된 설비 교체 |
| D2 공정 품질 변화 | 소모품 원리와 다른 recipe/환경 원인 조합 | 품질 이력, 변경 이력, 가용 검사·권한 | 근거의 식별성, 복구 후 확인 | 점수 보너스가 큰 레버만 사용 |
| D3 다중 원인/자연 회복 | 증상이 일시적으로 소실되는 사례 포함 | 시간 이력과 독립 검증 정보 | 잘못된 인과 추정 방지, 보류·보고 | 자연 회복을 자기 조치의 성공으로 기록 |
| L1 물류 병목 | 신규 공급망 구조·작업 순서·부품 동시 필요 조건 | 주문·재고·차량·도크 작업표 | 납기와 안전·미해결 비용 | 무조건 가장 가치 큰 화물 먼저 |
| L2 종료 장부 | 종료 시 미완료 주문이 많아지는 상황 | 납기 도래 주문과 평가시간 | 종료까지 실제 지각 및 잔여 위험 | 고의 미완료로 비용 회피 |
| X1 독립 평가 인터페이스 | 실제 문서와 도식 형태로 변환 | 동일 직무 정보, 점수·NPC 없음 | 진단 근거와 안전한 해결 | 이름·색·NPC를 외움 |

각 계열에서 훈련/파일럿/본시험은 인과 구조와 지도 계열 단위로 분할한다. F1 동형 과제와 F2 새 계열의 결과는 혼합하지 않는다. 평가자는 미리 정한 행동·복구 검증 증거를 바탕으로 채점하고 과제 종료까지 훈련군을 모르게 한다. 모델의 사전에 알려진 오류가 결과에 영향을 주면 해당 사례를 사전 등록한 무효 기준에 따라 다루고 별도 보고한다.

### 7.2 공개 데이터의 최소 필드

| 파일 | 필수 필드 |
|---|---|
| job_task_matrix.csv | job_role, task_id, prerequisite, target_competence, critical_action, prohibited_action, allowed_tools, source_url |
| simulator_acceptance.csv | scenario_family, intended_use, reference_model, deviation, unit, tolerance, test_status, assessor, engine_hash |
| training_exposure.csv | participant_id, arm, role, prior_skill, prior_game_exposure, assigned_minutes, active_minutes, instructor_minutes, interruptions |
| assessment_forms.jsonl | form_id, case_family, observation_packet, action_space, safety_constraints, time_budget, evaluation_type, version |
| sealed_reference.jsonl | case_id, truth, admissible_information, approved_reference_policy, exogenous_seed, cost_version, grading_rationale |
| decision_log.jsonl | participant_id, case_id, t, visible_packet_hash, observation_snapshot, requested_test, allowed_action, chosen_action, justification, confidence |
| evaluator_log.csv | anonymous_attempt_id, assessor_id, critical_defect, resolution, safety, time, cost, disagreement, adjudication |
| trial_results.csv | arm, participant_id, phase, baseline, transfer_level, safe_success, reference_loss, training_minutes, missing_reason |
| audit.md | protocol version, allocation method, engine hash, item split, deviations, analysis version, missingness, licensing and privacy |

파일은 실제로 생성한 것이 아니라 구현 제안이다. 공개 재현 세트는 가상 자료 또는 적법하게 익명화한 자료로 구성하고, 채점 정답·시드는 시험 종료 전에 참여자에게 공개하지 않는다. 원자료의 이용권한과 공개 범위를 기록하고 다음 시험은 새 문항으로 출제한다.

## 8. 도메인 값과 게임 값의 변경 관리 및 플레이 실험

| 범주(제안) | 값의 예 | 승인 근거/담당 |
|---|---|---|
| D 도메인 | 공정시간, 실제 신호·장비 상태, BOM, 트럭 및 도크 용량, 비용·법규, 검사 오차 | 독립 계측 또는 권위 있는 문서, 단위·적용 범위·불확실성; 도메인 담당 |
| G 놀이 | XP, 스킨, NPC 연출, 보상 배수, 계약 등장 빈도 | 플레이 관측과 대조 실험; 게임 담당 |
| M 혼합 | 시간 압축, 고장 빈도, 검사/승인 지연, 난이도, 힌트 정보 | D값과 게임 override 분리; 기능적 시험 및 게임 실험, 공동 승인 |
| U 미확인 | 현실 수치인 것처럼 보이지만 출처 없음 | not found로 명시, 현장 인증에 사용 금지 |

근거 방향: 장비 상태 및 측정 기준 SEMI E10 https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; 경보 IEC 62682 https://webstore.iec.ch/en/publication/65543 ; 산업 게임화 사례 https://doi.org/10.1016/j.ijhcs.2022.102854 .

모든 설정에 setting_id, unit, source_url, source_revision, calibrated_range, uncertainty, intended_use, domain_value, play_override, owner, validation_status, last_changed를 기록한다. 예를 들어 같은 운송 수요라도 실제 납기와 놀이용 보상 배수를 분리한다. 게임 균형을 위해 물리값을 변경하면 그 판을 실제 검증용으로 표시하지 않는다.

놀이값 A/B 시험에서는 참여·완료·이탈·복기 등을 관찰한다. $p_{complete}=N_{completed}/N_{accepted}$, $p_{drop}=N_{drop}/N_{assigned}$, $p_{replay}=N_{replaying\ participants}/N_{offered\ replay}$로 정의하며 분모 0은 NA, 기회·관찰기간을 고정한다. 실제 교육 목표를 해치지 않는지 F2/F3 평가를 별도 유지한다. 게임 점수 개선을 도메인 보정의 근거로 사용하지 않는다.

## 9. 실무와 학술 방식의 간극을 어떻게 판정할 것인가

| 현장 관행 또는 근거 | 가능한 오류 | 연구 절차가 추가할 것 |
|---|---|---|
| 과정 이수율, 퀴즈 합격, 만족도 | 교육 완료를 역량 전이로 오해 | 동일 시간의 능동 비교군, 독립 신규 과제 |
| 자격의 필기·실무 경험·갱신 조건 | 직무 기준 충족을 게임의 인과효과로 오해 | 무작위 비교와 효과크기, 이후 별도 자격 확인 |
| 현실과 동일한 제어 시스템 | 모형이 정확하면 교육 효과도 높다고 오해 | 시뮬레이터 수용시험과 사람 시험 분리 |
| 벤더의 현장 생산성·가동 준비 개선 사례 | 동시 설비·프로세스 개선과 학습 효과 혼동 | 버전 고정, 교관/업무 환경 통제, 가능한 경우 현장 대조 |
| 새 장비에서 익힌 순서를 완료 | 미학습 고장·다른 산업으로의 전이로 과장 | 인과 계열 분리 및 독립 UI, 지연 시험 |
| 통계적으로 유의하지 않음 | 동등성 또는 위험 없음으로 오해 | 사전 정의 실무 마진, 구간, 안전 평가 |

근거: Mobius 공개 운용 https://www.mobiusinstitute.com/training-certification-resources/ ; KUKA 실제 장비 비교 https://doi.org/10.1016/j.compind.2021.103446 ; Yokogawa 도입 사례 https://www.yokogawa.com/cn/library/resources/references/operator-training-simulator-application-reduces-start-up-time-at-iowa-fertilizer-complex/ ; NRC 시뮬레이터 검증 https://www.nrc.gov/licensing-applications/licensing-process-for-operators/faqs-for-new-reactor-operator-licensing ; WWC 교육연구 지침 https://ies.ed.gov/ncee/wwc/Handbooks . 표의 오른쪽 열은 프로젝트 적용 제안이다.

### 9.1 채택/거부 판정 계약

높을수록 좋은 신규 과제 성과의 게임군 대 전통교육군 효과를 $\hat\tau$, 사전 정의한 실무 최소 차이를 $\delta_{min}>0$, 신뢰구간을 $[L,U]$라 한다. 안전·품질·권한의 마진과 필수 행동은 산업 전문가가 승인한다. 마진 숫자는 not found이며 시험 후 변경하지 않는다.

| 관측 결과 | 판정(제안) |
|---|---|
| F0 점수만 상승, F2/F3의 독립 성과 개선을 입증하지 못함 | **전이 주장 기각(승인 거부).** 단, 통계적 무효과 증명은 아님 |
| $L>\delta_{min}$, 안전·품질·권한 조건 충족 | 해당 신규 과업 범위에서 실질적 우월성 인정 |
| $L>0$ 이지만 $L\le\delta_{min}$ | 긍정적 차이가 있을 수 있으나 사전 실무 기준 미충족 |
| $U<\delta_{min}$ | 사전 정의한 유용성에 미달한다는 근거 |
| CI가 0과 최소 차이를 모두 포함 | 불확실; 전이 승인 보류 |
| 즉시 전이는 통과하지만 지연 성과는 기준 미달 | 즉시 전이만 인정; 지속되는 전이 주장 거부 |
| 독립 모의 과제는 통과하지만 현장 자료 없음 | 모의 시험 범위만 인정; 실공장 개선 효과 not found |
| 안전 필수 조건 위반 | 비용·게임 점수와 무관하게 자격/현장 전이 승인 거부 |

동등성을 주장하려면 사전 허용범위에 대한 동등성 검정이 필요하다. 단순히 p값이 0.05보다 크다는 이유로 동등하지 않다. 기준: 기존 일반편에서 확인한 통계 방법 Lakens (2017), Social Psychological and Personality Science 8(4), 355–362, https://doi.org/10.1177/1948550617697177 ; WWC 효과크기와 분산 https://ies.ed.gov/ncee/wwc/Docs/referenceresources/Final_WWC-HandbookVer5_0-0-508.pdf . 실제 업무의 안전 조건을 별개로 둔 설계의 근거 방향: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 .

### 9.2 실행 순서 및 한계

P0: 시험판의 intended use, 장비 상태·경보의 참조 정의, 알려진 모델 차이와 보상값의 분리, 역할별 정보 스냅샷, 안전 필수 행동 및 기준 정책을 등록한다. P1: 새 고장·독립 문서 평가의 채점표를 만들고 전문가와 파일럿을 시행한다. P2: 동일 시간 G/C 무작위 시험과 지연 평가를 시행한다. P3: 독립 장비 실습 및 현장 감독 평가를 별도 진행한 후 적용 범위를 승인한다. 이 순서는 연구자의 설계 결정이며 사용자의 기존 엔진 변경을 실행하거나 다른 파일을 수정한 것이 아니다.

한계: 공개 표준의 소개·범위와 일부 규제 원문, 벤더 과정·사례, 산업 연구의 공개 저자본·초록을 사용했다. KUKA 및 WWC PDF의 웹 페이지 이미지 요청은 캐시 오류였으므로 추출된 본문과 그림/식의 텍스트를 이용했다. 일부 DOI 및 출판사 원문/공식 페이지는 로봇 차단·403·캐시 오류가 있었고 검색 결과의 원 출처 요약 또는 기관 저장소로 대체했다. 유료 표준 조항, 벤더 내부 평가표, 기업별 개인 데이터, 산업 신규 고장 전이의 보편적 효과크기 및 TAKT 실제 참가자 원자료는 not found. 본 보고서는 새 체계적 메타분석이나 실험 실행 결과가 아니며, 표에 명시한 연구의 표본·과업 이상으로 결론을 확대하지 않는다.

## 10. 최종 권고 — 이 관점이 TAKT에 바꾸는 것과 출처

| ID | 바꿀 사항 | 근거 URL |
|---|---|---|
| X058-P01 | XP와 직무 역량·경험·재평가 기록을 분리 | https://www.iso.org/standard/10015 ; https://www.iso.org/standard/50447.html ; https://www.mobiusinstitute.com/training-certification-resources/ |
| X058-P02 | 게임판과 독립 시험판의 승인, 출제·채점 책임 및 시험 무결성 분리 | https://www.nrc.gov/licensing-applications/licensing-process-for-operators/faqs-for-new-reactor-operator-licensing ; https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/operator-licensing-examination-standards-for-power-reactors-nureg-1021/r12 |
| X058-P03 | 시각보다 과업별 기능·센서·경보·모형 반응을 검증; D/G/M/U 값 분리 | https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa77-20 ; https://webstore.iec.ch/en/publication/65543 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| X058-P04 | 사전 기술검사·직무 경험 기준으로 층화하고 단계별 과제 설정 | https://www.sitrain-learning.siemens.com/en/product/chapter/44AAOSD/course/44AACEQ/description.do ; https://www.rockwellautomation.com/en-us/support/workforce-development-training/learning-plus/studio-5000-logix-designer-lvl-2-ctrllgx-maint-trblsht-ccp153-el.html ; https://pubmed.ncbi.nlm.nih.gov/35815520/ |
| X058-P05 | 실제와 유사한 자료·검사·제약을 사용하는 독립 문제, 실제 장비 시험의 단계·오류·시간 평가 | https://doi.org/10.1016/j.compind.2021.103446 ; https://www.semi.org/jp/semi-university/onsite-training-course-catalog |
| X058-P06 | 동일 훈련시간 능동 전통교육 대조, 신규 시험 및 지연 측정; 조정 군차·Hedges g와 원척도 CI 공개 | https://ies.ed.gov/ncee/wwc/Handbooks ; https://doi.org/10.1007/s13369-021-06138-w ; https://doi.org/10.1016/j.compind.2021.103446 |
| X058-P07 | 사전 정보 조건부 기준 정책 및 비용·안전 분리; 최적 후회와 기준 대비 손실 명칭 구분(신규 프로젝트 식) | https://webstore.iec.ch/en/publication/65543 ; https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/operator-licensing-examination-standards-for-power-reactors-nureg-1021/r12 |
| X058-P08 | 게임화 요소는 별도 실험, 실제 오류와 주관적 만족을 분리 | https://doi.org/10.1016/j.ijhcs.2022.102854 |
| X058-P09 | 현장 준비/모델 개선 효과와 개인 교육 효과를 혼동하지 않음 | https://www.yokogawa.com/cn/library/resources/references/operator-training-simulator-application-reduces-start-up-time-at-iowa-fertilizer-complex/ |
| X058-P10 | 공개 재현 양식·시험 버전·판정 기록, 원자료 없는 주장은 not found | https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/operator-licensing-examination-standards-for-power-reactors-nureg-1021/r12 ; https://iris.polito.it/handle/11583/2874574 |
| X058-P11 | 익숙한 맵만 개선되면 전이 주장을 기각; 실제 현장 권한·자격은 별도 평가 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.nrc.gov/licensing-applications/licensing-process-for-operators ; https://doi.org/10.1177/1948550617697177 |
