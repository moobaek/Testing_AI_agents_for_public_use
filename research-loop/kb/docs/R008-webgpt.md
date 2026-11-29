---
id: R008-webgpt
question_id: R008
domain: requirements-engineering
source: webgpt
title: 요구사항 리뷰와 독립 인스펙션
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #8 — 작성 에이전트의 자체 승인을 배제하고 요구사항 검토에서 발견한 결함과 처리 근거를 독립적으로 기록하게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R008 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R008 연구 보고서 — 작성자의 자기 승인에 의존하지 않는 요구사항 검사와 검토

조사일: 2026-11-29  
범위: 요구공학의 고전적 검토·검사 방법, 비교 실험, 산업 현장 자료, 지식 그래프 기반 개발 관리 및 AI 에이전트 적용.

## 0. 결론과 연구 범위

**권고: 정형 검사(formal inspection)의 책임 분리와 결함 처리 절차를 골격으로 삼고, 체크리스트 기반 읽기(CBR)를 공통 최소선으로, 관점 기반 읽기(PBR)를 독립 검토자의 적극적인 산출물 재구성 방법으로 채택한다. 워크스루는 이해와 요구 도출을 위한 보조 수단이지 승인 게이트가 아니다.**

요구사항 검사와 검토는 산출물에 존재하는 문제를 찾고 처리하는 활동이다. 검사 절차와 읽기 기법은 서로 대체하는 것이 아니다. 검사는 누가 언제 무엇을 검토하고 결함을 어떻게 처리하는지 정하고, 읽기 기법은 각 검토자가 무엇을 어떻게 확인하는지 정한다. 근거: IREB CPRE Glossary https://cpre.ireb.org/en/downloads-and-resources/glossary ; Shull, Rus, Basili (2000), IEEE Computer 33(7), 73–79, https://www.cs.umd.edu/~basili/publications/journals/J79.pdf .

PBR의 우월성은 조건부다. 시나리오 기반 읽기가 체크리스트보다 유리한 통제 실험도 있었으나 재현에 실패한 연구도 있다. 검토자 관점을 다르게 명명한다고 해서 검출되는 결함 집합이 반드시 달라지지는 않는다. 근거: Porter, Votta, Basili (1995), IEEE Transactions on Software Engineering, https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf ; Sandahl 외 (1998), Empirical Software Engineering, https://www.academia.edu/15816234/An_extended_replication_of_an_experiment_for_assessing_methods_for_software_requirements_inspections ; Regnell, Runeson, Thelin (2000), Empirical Software Engineering, https://doi.org/10.1023/A:1009848320066 .

이 연구에서 확립(표준·정의 또는 충분히 확인된 관측), 실무 관행(기관의 권고·운영 경험), 논쟁(비교 우위·일반화에 반례 또는 불확실성이 존재), 제안(우리 시스템에 맞춘 신규 설계)을 구별한다. 표준의 권고가 곧 효과 크기에 관한 실험적 증명이라는 뜻은 아니다.

가정: 사용자의 설명대로 한 사람이 최종 채택을 결정하고, 에이전트들이 요구사항 명세 작성·설계·개발을 수행한다. 그래프는 스키마 수준과 인스턴스 수준을 분리하고 목적별 named graph를 사용할 수 있으며 버전 고정, 원본 발화 보존, 작업별 동기화가 가능하다고 가정한다. 본 보고서는 현재 저장소의 실제 구현에 대한 감사가 아니며, 이하 ID·속성명·심각도·시간 예산·게이트 규칙은 신규 제안이다.

요구사항 검사 대상은 **구현 전 요구사항 버전**이다. 설계 가능성과 테스트 가능성을 판단하기 위해 얇은 개념 모델·테스트 초안을 만들 수 있으나, 이를 구현 완료나 실제 검증 통과로 간주하지 않는다. 별도 설계 검사·코드 검사·테스트 실행·채택 판정은 이후 단계다.

## 1. 씨앗 출처 검증 및 자료 선정

| 지정 출처 | 검증 결과 | 본 보고서에서의 용도 |
|---|---|---|
| https://ieeexplore.ieee.org/abstract/document/869376 | IEEE 검색 메타데이터에서 DOI 10.1109/2.869376 및 서지 확인. 직접 열기는 실패했으나 저자 공개 PDF https://www.cs.umd.edu/~basili/publications/journals/J79.pdf 본문 열람 | PBR 절차·관점·제약 |
| https://cpre.ireb.org/en/downloads-and-resources/downloads | 공식 다운로드 목록 확인. 최신 영문 Handbook v1.3.2 다운로드 시간 초과. 대신 공식 Syllabus v3.3.0 원문 및 v1.2.0 Handbook 공개 배포본 확인 | 용어와 요구사항 검증 원칙 |
| https://www.nasa.gov/reference/4-2-technical-requirements-definition/ | NASA Systems Engineering Handbook §4.2 본문 확인, 페이지 수정일 2023-07-26 | 발화→요구, 검토 기준, 추적, 기준선 |

추가 자료는 원 저자 논문·저자 소속기관 저장소·표준 기관·공식 가이드 위주로 선정했다. 일부 논문은 초록만 확인 가능했고, 공개 PDF 중 일부 페이지 이미지 조회가 실패하여 검색 가능한 본문을 이용했다. 원문에서 검증되지 않은 표준 문구나 수치, 신뢰구간을 재구성하여 인용하지 않는다. 전체 분야의 체계적 문헌고찰(PRISMA)이나 AI 에이전트 실험 자체는 수행하지 않았다.

## 2. 용어와 방법의 구별

### 2.1 검토 절차와 읽기 전략은 직교한다

IREB의 용어집에서 Review는 문제를 발견하거나 개선을 제안하기 위한 산출물 평가, Inspection은 기준과 정해진 절차를 따르는 전문가 집단의 공식 검토, Walkthrough는 저자가 산출물을 순서대로 설명하고 검토자가 질문·의견을 내는 검토다. 이 정의의 한국어는 의미를 보존한 요약이며 표준 원문 전문을 전재한 것은 아니다. 원문: https://cpre.ireb.org/en/downloads-and-resources/glossary .

IEEE 1028-2008은 관리 검토, 기술 검토, 검사, 워크스루, 감사의 다섯 종류를 구별했다. IEEE SA의 공개 메타데이터에서 2019-11-07 비활성화된 Inactive-Reserved 표준임을 확인했다. 따라서 현재 의무 표준처럼 주장하지 않고 역사적 분류로 사용한다. 2008판 전체 유료 원문의 상세 조항 확인은 not found. 비교에는 IEEE 1028-1997(R2002) 공개 사본 §5–7 및 Annex C를 참고했다. 출처: https://standards.ieee.org/ieee/1028/4402/ ; https://profs.etsmtl.ca/claporte/english/enseignement/cmu_sqa/travaux/TP_Reviews/IEEE%201028-2002%20-%20Software%20Reviews.pdf .

| 방법 | 구분 | 목적·작업 | 작성자 역할 | 검토의 종료 산출물 | 우리 적용 판단(제안) | 근거 |
|---|---|---|---|---|---|---|
| Walkthrough, 워크스루 | 검토 절차 | 설명을 듣고 질문·이해·대안 확인 | 설명 주도 | 질문, 이상 징후, 수정 제안 | 발화 명료화·초기 개념 확인 | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| Technical review, 기술 검토 | 검토 절차 | 기술 적합성, 명세·계획과의 부합, 변경의 건전성 평가 | 설명·자료 제공 가능, 별도 의사결정 역할 설정 가능 | 검토 결과·기술 쟁점·의사결정 지원 | 복잡한 제약·인터페이스·설계 타당성 쟁점 처리 | https://profs.etsmtl.ca/claporte/english/enseignement/cmu_sqa/travaux/TP_Reviews/IEEE%201028-2002%20-%20Software%20Reviews.pdf |
| Formal inspection, 정형 검사 | 검토 절차 | 결함 검출, 기록, 수정, 후속 확인 | 설명·수정 담당; 별도 진행자 | 결함 목록, 조치, 후속 확인 기록 | 요구사항 승인 게이트의 골격 | https://swehb.nasa.gov/spaces/7150/pages/16449965/7.10%2B-%2BPeer%2BReview%2Band%2BInspections%2BIncluding%2BChecklists |
| Ad hoc reading, 자유 읽기 | 읽기 기법 | 검토자의 판단과 경험으로 결함 찾기 | 필수 역할 아님 | 발견사항 | 보조 자유 탐색 | https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf |
| Checklist-based reading, CBR | 읽기 기법 | 정해진 질문·결함 분류로 조사 | 필수 역할 아님 | 항목별 결과와 결함 | 공통 필수 검사 | https://www.cs.umd.edu/~basili/publications/journals/J79.pdf |
| Defect-based reading, DBR | 읽기 기법 | 특정 결함 종류를 찾도록 조작적인 절차와 책임 부여 | 필수 역할 아님 | 결함 유형별 증거 | 기존 누락 유형에 특화한 규칙 | https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf |
| Perspective-based reading, PBR | 읽기 기법 | 사용자·설계자·테스터 등 관점에서 명세를 사용해 모델을 작성하고 정보 부족을 검출 | 필수 역할 아님 | 재구성 모델과 구체적 결함 | 독립 검토자의 주된 읽기 | https://www.cs.umd.edu/~basili/publications/journals/J79.pdf |

CBR·PBR의 병용은 모순이 아니다. IREB Foundation Level Syllabus v3.3.0 §4.4는 적절한 이해관계자 참여, 발견과 수정 분리, 여러 관점, 반복 검증을 강조하고 검토 방식의 선택은 위험·복잡도·감사 요구 등에 따라 달라진다고 설명한다. 저자: Stan Bühne, Martin Glinz, Hans van Loenhout, Stefan Staal (2026), IREB, https://hub.ireb.org/media/pages/resources/cpre-foundation-level-syllabus/9c084b1cfd-1787039954/cpre_foundationlevel_syllabus_en_v.3.3.0.pdf .

### 2.2 요구사항, 발화, 결함의 경계

NASA Systems Engineering Handbook §4.2에서는 이해관계자 기대를 검증된 기술 요구사항으로 전환하고, 요구사항의 작성 형식, 기술적 정확성, 이해관계자 만족, 실현 가능성, 검증 가능성, 중복·과잉 명세를 점검하도록 한다. 기준선과의 양방향 추적성 및 근거·가정도 기록한다. 출처: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ .

우리의 운용 정의(제안):

- 요청(Request): 원본 발화와 당시 맥락을 포함하는 변경 요구의 출처. 그 자체가 검증 가능한 의무는 아니다.
- 요구사항(Requirement): 대상, 의무적 행위 또는 제약, 적용 조건, 성공 기준과 출처를 식별할 수 있는 버전 관리된 명세 단위.
- 이해관계자 기대(Stakeholder expectation): 이해관계자가 원하는 목적·결과·가치·제약; 구체적 요구사항으로 정제되기 전 상태일 수 있다.
- 기준선(Baseline): 권한 있는 주체가 채택해 이후 변경 관리 대상으로 삼은 요구사항 버전 집합.
- 발견사항(Finding): 독립 검토자가 제출한 잠정적 문제 주장. 사실로 확인되기 전에는 결함 수에 포함하지 않는다.
- 확정 결함(Confirmed defect): 검토 대상 버전에서 근거와 위반 기준 또는 반례가 확인되어 판정된 문제.
- 이의·질문(Question): 필요한 정보나 의도가 불명확하여 판정 보류인 경우. 승인 불가 사유가 될 수 있지만 근거 없는 결함 수 부풀리기에 사용하지 않는다.
- 개선 제안(Suggestion): 기존 요구를 위반하지 않지만 품질·편의 등을 높일 수 있는 새 제안. 결함과 분리.
- 처분(Disposition): 발견사항의 실체·우선순위·대응·종료 여부에 관한 기록된 결정.
- 검증(Verification): 명세된 요구를 충족하는지 증거로 확인. 타당성 확인(Validation)은 의도된 이해관계자 필요·사용 목적에 맞는지를 확인. 요구사항 자체의 검토는 제품의 검증 완료와 별개다. 용어 근거: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ .

**요구사항 품질의 검사 단위(제안)**: 출처 정확성, 필요성, 명확성, 단일 의무, 범위 완전성, 상호 일관성, 실현 가능성, 검증 가능성, 추적 가능성, 용어 통일. 문장 길이 또는 문서 페이지 수는 이 속성의 대용물이 아니다. 아래 §7에서 알려진 사실을 기준으로 별도 충족률을 정의한다.

## 3. 고전 검사 절차

### 3.1 Fagan의 검사와 NASA의 제도화

M. E. Fagan (1976), Design and code inspections to reduce errors in program development, IBM Systems Journal 15(3), 재수록 1999년 38(2/3). 원전은 설계와 코드 검사 중심이며, 산출물별 종료 기준, 명시적인 검사 역할, 결함 데이터로 개선하는 공정 관리의 기반이다. 이 논문의 결과를 요구사항이나 LLM에 그대로 전이하지 않는다. https://userweb.cs.txstate.edu/~rp31/papersSQ/Fagan76.pdf .

NASA (1993), Software Formal Inspections Standard, NASA-STD-2202-93은 초기 결함 발견·제거 및 검사 데이터 분석을 목적으로 한다. 역사적 표준 레코드: https://ntrs.nasa.gov/citations/19980228458 . NASA Software Engineering Handbook §7.10은 계획, 개요, 개별 준비, 검사 회의, 재작업, 후속 확인의 실무 지침과 진행자·작성자·검토자·기록자 등의 책임을 설명한다. https://swehb.nasa.gov/spaces/7150/pages/16449965/7.10%2B-%2BPeer%2BReview%2Band%2BInspections%2BIncluding%2BChecklists .

| 단계 | 고전 검사에서의 목적 | 우리 시스템의 대응(제안) |
|---|---|---|
| Planning | 대상·참가자·기준·자원·준비 상태 확인 | 검토 패킷 ID, 대상 요구 버전, 위험도, 관점·도구 지정 |
| Overview | 배경과 범위 전달 | 원본 요청·용어집·관련 결정·기준선의 읽기 전용 묶음 |
| Preparation | 개별 검토자의 결함 탐지 및 기록 | 서로의 답을 보기 전 별도 작업에서 CBR/PBR 수행 |
| Examination / collection | 발견사항 수집·정리 | 원시 기록 합집합, 중복 병합, 이견 분리, 결함 판정 |
| Rework | 작성자가 수정 | 새 요구사항 버전과 변경 사유 등록 |
| Follow-up | 조치 확인과 종료 또는 재검사 | 비작성자 검증, 최신 버전 일치, 게이트 평가 |

출처: 위 NASA §7.10; Shull 외 (2000), https://www.cs.umd.edu/~basili/publications/journals/J79.pdf . 비동기 자동화, 별도 문맥, 해시 고정은 우리 적용 설계이며 고전 원전에서 검증한 AI 절차가 아니다.

### 3.2 역할 분리

| 역할 | 책임 | 우리 운영 제한(제안) |
|---|---|---|
| 작성자 Author | 검사 가능한 초안과 근거 제공, 질문 답변, 재작업 | 자신이 작성·실질 수정한 버전의 승인 불가 |
| 진행자 Moderator | 준비성·범위·관점·판정 절차·후속 확인 책임 | 작성자와 별도 실행·권한, 증거 누락 시 중단 |
| 검토자 Inspector | 산출물의 문제 발견·기록 | 작성·수정 이력 없는 주체, 제출 전 상호 답변 금지 |
| 읽는 사람 Reader | 대상 내용을 검토 진행에 맞게 제시 | 필요 시 진행자가 맡거나 자동 자료 생성으로 대체 |
| 기록자 Recorder | 발견사항·결정·조치 기록 | 자동 집계 가능하되 원시 기록 변경 금지 |
| 이해관계자 / 최종 승인권자 | 목적·상충 가치·위험 허용 판단 | 한 사람의 최종 판정, 작성자 주장만으로 통과시키지 않음 |

근거: NASA §7.10의 역할 설명 https://swehb.nasa.gov/spaces/7150/pages/16449965/7.10%2B-%2BPeer%2BReview%2Band%2BInspections%2BIncluding%2BChecklists ; Glinz, van Loenhout, Staal, Bühne, IREB Foundation Level Handbook v1.2.0, https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20FL/cpre_foundationlevel_handbook_en_v1.2.pdf .

IEEE 구판의 기술 검토에도 decision maker, review leader, recorder, technical staff 역할이 존재한다. 다만 한 사람이 복수 역할을 할 수 있는 경우가 있으므로, 우리 시스템의 엄격한 자기 승인 금지는 표준에 대한 추가 제약이다. https://profs.etsmtl.ca/claporte/english/enseignement/cmu_sqa/travaux/TP_Reviews/IEEE%201028-2002%20-%20Software%20Reviews.pdf .

### 3.3 PBR의 핵심: 읽고 답하는 것보다 요구로부터 모델 만들기

Shull, Rus, Basili (2000), IEEE Computer 33(7), PBR의 기본은 요구사항을 실제 소비할 주체의 관점으로 읽고 해당 작업에 필요한 표현을 생성하면서 부족한 정보를 찾는 것이다. 예를 들어 시험 관점의 동등 분할은 입력 구간, 경계 및 기대 동작을 구성하면서 필요한 정보가 모두 명세되어 있는지 확인한다. 훈련 수준과 조직의 상황에 따라 절차를 조절한다. 출처: https://www.cs.umd.edu/~basili/publications/journals/J79.pdf ; DOI https://doi.org/10.1109/2.869376 .

Parnas와 Weiss (1987), Active design reviews: Principles and practices, Journal of Systems and Software 7(4), 259–265는 설계 검토의 질문지·전문성 맞춤·긍정적 주장 검증을 강조했다. 설계 연구이지 요구사항 실험은 아니다. 우리 시스템에서는 검토자에게 결함을 반드시 찾으라고 하지 않고, 필요한 성질을 실제로 입증하거나 입증 불가 이유를 제시하도록 응용한다. https://doi.org/10.1016/0164-1212(87)90025-2 .

## 4. 검출률, 수율, 노력과 불확실성

문헌의 detection rate는 결함을 찾은 비율(무차원)과 시간당 결함 수(단위: 결함/h)를 혼동하기 쉽다. 우리 명세에서는 분리한다. Porter 외 (1995)와 Maldonado 외 (2006)의 결함 검출 측정 방식에 맞추되, 현장 수율·중복률·완전성 등의 추가 지표는 운영 정의로 명시한다. 출처: https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf ; https://www.cs.umd.edu/~basili/publications/journals/J101.pdf .

### 4.1 기호

- G: 검토 대상 버전·범위에 대한 독립적으로 정해진 참조 결함 집합, |G|=N (개).
- F_i: 검토자 i가 독립 제출한 발견사항 집합(원시 주장).
- D_i: F_i 가운데 근거가 확인되고 G에 대응되는 고유 결함 ID 집합.
- D: 모든 D_i의 합집합; m: 검토자 수.
- C: 실무에서 판정된 고유 결함 집합(참조 정답에 한정하지 않음).
- L: 검토 이후 정해진 관찰 기간 내 발견된, 검사 대상 버전에서 이미 존재한 고유 유출 결함 집합. C와 중복 제거.
- h_i: i번째 검토자의 개인 준비 시간(h), E: 검사 총 투입 노력(person-hour 또는 agent-hour); W: 검사 착수~종료 경과 시간(h).
- q: 검사 대상 요구사항 개수, p: 대상 페이지 수. ID와 범위를 고정.
- A: 판정 완료한 고유 결함 후보 수(확정/기각). U: 아직 판정하지 않은 고유 후보 수. 질문·개선안은 따로 관리.

### 4.2 수식

| 지표 | 정확한 운영 정의 | 단위/주의 |
|---|---|---|
| 개인 검출률 | R_i = 100 × \|D_i\| / N | %, N>0 |
| 팀 검출률 | R_team = 100 × \|∪ D_i\| / N | %, 중복 제거 |
| 평균 개인 검출률 | R_avg = (1/m) Σ R_i | %, 동일 N인 경우. 문서별 N이 다르면 각 비율을 계산 후 평균 |
| 결함 출현 합계 | O = Σ \|D_i\| | 건, 동일 결함이 여러 번 포함될 수 있음 |
| 검출 효율 | η_ind,i = \|D_i\| / h_i | 결함/시간 |
| 현장 검사 효율 | η_team = \|C\| / E | 결함/person-hour 등 |
| 검사 노력/결함 | c_E = E / \|C\| | 시간/결함, C가 비면 정의되지 않음 |
| 검사 밀도 | ρ_req = \|C\| / q, ρ_page = \|C\| / p | 결함/요구사항, 결함/페이지 |
| 판정 정밀도(운영 대용) | Precision_adj = \|C\| / A | 판정 완료 후보만 분모, U 별도 표시 |
| 판정 완료율 | DispositionCoverage = A / (A+U) | 미판정 제외로 수치 왜곡되지 않게 병기 |
| 관측 제거 수율 | Yield_obs = 100 × \|C_removed\| / (\|C\|+\|L\|) | %, C_removed는 검사에서 찾아 실제 수정 확인된 결함. 우연한 수정은 별도 |
| 관측 검출 수율 | DetectYield_obs = 100 × \|C\| / (\|C\|+\|L\|) | %, 후속 관찰 범위·기간 명시 |
| 팀 중복률 | Overlap = 1 − \|D\| / O | O>0, 0~1 |
| 쌍별 Jaccard | J_ij = \|D_i∩D_j\| / \|D_i∪D_j\| | 합집합 비면 NA |
| 검토자 고유 기여 | M_i = \|D_i \ (∪_{j≠i} D_j)\| | 개 |
| 검토자 추가 효과 | ΔR = 100 × (\|D_before∪D_new\|−\|D_before\|)/N | 퍼센트포인트 |
| 회의 증가·손실 | Gain = 100 × \|D_final \ D_pre\|/N, Loss = 100 × \|D_pre \ D_final\|/N | pp, 동일 정답 집합에서 계산 |
| 회의 순효과 | Net = Gain−Loss | pp |

C_removed는 C의 부분집합이다. 분모가 0이거나 참조 정답 N을 모르면 NA/not found이지 100%가 아니다. 발견 후보 중에 질문이나 신규 기능 제안이 섞인 경우 분리한다. 현장 발견률은 잠재 결함 전체가 보이지 않으므로 사후 관측 수율과 진짜 검출률을 동일시하지 않는다. 후속 관찰 기간이 다른 두 버전의 관측 수율을 비교하지 않는다.

Maldonado 외 (2006), Empirical Software Engineering 11, 119–142의 원문 정의: TotalOc = Σ x_i, Effectiveness = (Σ(x_i/y_i))×100/n. x_i는 i번째 피험자가 발견한 결함 수, y_i는 해당 문서에서 알려진 결함 수, n은 피험자 수다. 위 표의 평균 개인 검출률과 같다. 원문: https://www.cs.umd.edu/~basili/publications/journals/J101.pdf .

Porter 외 (1995)는 개인·팀 검출률 및 회의 gain/loss를 측정했다. 위 표는 원문의 개념과 동일한 고정 정답 집합에서 차집합으로 정의한 우리 운영 수식이다. https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf .

### 4.3 총비용의 계산(제안)

$$
E = E_{plan}+E_{overview}+\sum_i h_i+E_{merge}+E_{adj}+E_{rework}+E_{follow}
$$

모든 E는 해당 단계 참가자의 실제 투입 시간을 합산한 동일 단위다. 여러 사람이 한 시간 동안 함께 일하면 각자의 한 시간을 더한다. 경과 시간 W와 섞지 않는다. 에이전트는 모델 실행 시간, 토큰 입·출력, 도구 호출, API 청구 비용 및 사람의 실제 개입 시간을 별도 장부로 기록한다. 경제 비교 시 화폐 단위로 환산한 총비용을 사용한다.

$$
Cost = C_{human}+C_{model}+C_{tool}+C_{infra}
$$

각 C는 실제 또는 사전에 합의한 비용률로 계산한 화폐액; 사람 시간은 사람 시간률과 곱한다. 절감 효과는 후속 재작업비·지연비의 비교 집단 차이가 있을 때 평가하고, 발견 결함 수에 일률적인 미래 수정비를 곱해 확정 절감액이라 부르지 않는다. Porter, Siy, Votta (1996), A Review of Software Inspections, Advances in Computers 42, 39–76은 검사 경제성 추정의 한계를 지적한다. https://doi.org/10.1016/S0065-2458(08)60484-2 ; 공개 저장소 https://drum.lib.umd.edu/items/4394efcb-d3e6-4e07-9da9-99d410f857bc .

### 4.4 독립성에 따른 기대 검출률(수학적 예시, 실측치 아님)

특정 결함에 대해 각 검토자가 독립적으로 확률 p_i로 검출한다는 강한 가정을 두면,

$$
P(\text{at least one detects}) = 1-\prod_{i=1}^{m}(1-p_i).
$$

예를 들어 각각 p=0.5인 두 검토자가 독립일 때 팀의 검출 확률은 0.75, 세 명은 0.875다. 동일한 결함만 찾는 완전 상관이라면 모두 추가되어도 0.5다. 두 검토자에 대해 p_1,p_2가 동일하고 사건이 완전 상관일 때의 예시이며 일반적인 상관식이 아니다. 이 값들은 가정에서 유도한 산술 예시로 실험 결과나 SLA가 아니다. 관점 간 검출 중복에 관한 실제 반례: Regnell 외 (2000), https://doi.org/10.1023/A:1009848320066 ; Maldonado 외 (2006), https://doi.org/10.1007/s10664-006-5967-6 .

참조 결함 집합이 없는 실무에서 두 검토자의 일치로 미검출 결함 수를 쉽게 추정하려는 유혹이 있다. 두 집합의 크기 n_1,n_2, 교집합 k로 Chapman capture-recapture 추정량 ((n_1+1)(n_2+1)/(k+1))−1을 계산할 수 있으나, 폐쇄 모집단·독립 포획·검출 확률의 이질성 등에 민감하다. 본 시스템에는 이를 승인 게이트로 도입하지 않는다. 실제 소프트웨어 검사에서의 적용 연구: not found(본 조사에서 원문 확인하지 못함). 따라서 위 수식은 참고용 통계적 모형으로만 표시하고 실무 결함 총량으로 사용하지 않는다.

불확실성 평가(제안): 동일 요구사항 패킷을 여러 읽기 방법에 배정한 경우 패킷 단위 차이를 계산한다. 검토자가 동일 요구에 대해 여러 번 발견한 결과는 독립 표본으로 세지 않는다. 독립 패킷 단위의 쌍별 차이에 대한 재표집 신뢰구간 또는 적절한 쌍별 분석을 보고한다. 모형·프롬프트·요구 패킷 유형별로 층화하고 표본 수, 미판정 건수, 심각도별 검출률을 공개한다.

## 5. 통제 실험과 현장 연구

### 5.1 요구사항 직접 연구 — 유리한 결과와 실패를 함께 비교

| 연구(저자/연도/학술지) | 대상·인원·조건 | 관측 결과 | 노력·불확실성·한계 | 출처 |
|---|---|---|---|---|
| Porter, Votta, Basili (1995), IEEE TSE 21, 563–575 | 컴퓨터과학 대학원생 48명, 3명씩 16팀; 각 팀 2개 SRS, Ad hoc/Checklist/Scenario 비교 | WLMS 팀 평균 43%/41%/57%, Cruise 31%/24%/45%; 방법과 문서 효과 각각 p<0.01. 체크리스트의 자유 읽기 대비 우위 없음, 회의 gain/loss 상쇄 | 실험 대상·문서에 제한. 상세 인시·효과 신뢰구간은 본 조사에서 not found | https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf ; https://doi.org/10.1109/32.391380 |
| Porter, Votta (1998), Empirical Software Engineering 3(4), 전문 개발자 재현 | Lucent 전문 개발자 18명, 기존 대학원생 실험 재현 | Scenario 우위, CBR 대 ad hoc 우위 없음, 회의 순검출 이득 없음이라는 방향 재현 | 인원별 검출률·정확한 준비 시간·CI not found. 동일 실험 계열의 반복이라는 한계 | https://doi.org/10.1023/A:1009776104355 ; https://www.researchgate.net/publication/2767598_Comparing_Detection_Methods_For_Software_Requirements_Inspections_A_Replication_Using_Professional_Subjects |
| Basili, Green, Laitenberger, Lanubile, Shull, Sørumgård, Zelkowitz (1996), Empirical Software Engineering 1(2), 133–164 | NASA GSFC 전문 개발자; 익숙한 NASA 문서와 일반 ATM/주차장 문서; 사용자·테스터·설계자 PBR | 팀 합산 검출 우위; 개인 효과는 일반 문서에서 유의, NASA 문서에서는 비유의 | 원 연구의 정확한 회차별 참가 인원·효과 CI not found. 통상 방법을 먼저 수행하는 순서 및 문서 효과에 주의 | https://doi.org/10.1007/BF00368702 ; https://www.cs.umd.edu/projects/SoftEng/ESEG/manual/pbr_package/manual.html ; https://www.cs.umd.edu/~basili/publications/journals/J101.pdf |
| Sandahl, Blomkvist, Karlsson, Krysander, Lindvall, Ohlsson (1998), Empirical Software Engineering 3, 327–354 | 학부생 24명, 8개의 3인 팀, 2회; 원 실험의 문서·도구 활용. 결함 정의를 확장 | Scenario 우위를 유의하게 지지하지 못함. 문서 차이가 더 주요한 변동 요인 | 개별 탐지 2.5시간, 팀 회의 최대 2.5시간. 원 참조 결함 42/26 → 확장 76/73. 교육·표기법 숙련도와 정답 정의 영향 | https://www.academia.edu/15816234/An_extended_replication_of_an_experiment_for_assessing_methods_for_software_requirements_inspections |
| Regnell, Runeson, Thelin (2000), Empirical Software Engineering 5(4), 331–356 | 대학원생 30명, 관점당 10명; 사용자 use case, 테스터 동등 분할, 설계 구조 분석 | 관점별 검출률, 결함/h, 결함 커버리지 차이 비유의. 여러 관점을 혼합한다고 더 넓게 찾는다는 가정 지지 부족 | 논문은 검정법이 비교적 작은 차이를 검출할 수 있는지 시뮬레이션으로 조사. 정확한 CI 및 평균 투입 시간 not found | https://doi.org/10.1023/A:1009848320066 ; https://portal.research.lu.se/en/publications/are-the-perspectives-really-different-further-experimentation-on-/ |
| Maldonado, Carver, Shull, Fabbri, Dória, Martimiano, Mendonça, Basili (2006), Empirical Software Engineering 11, 119–142 | 브라질 학부생 18명, 9명씩 2집단; CBR→PBR, ATM·PG 문서 교차; 추가 파일럿 6명 | 아래 상세표. 두 문서 모두 개인 PBR 우위 비유의. PG 문서에서는 일부 PBR 관점 간 유의한 상관 | 각각 훈련 2시간 및 읽기 세션 105분. 가상 팀 합산이며 실제 회의 결과 아님; 순서·훈련·경험의 영향 | https://www.cs.umd.edu/~basili/publications/journals/J101.pdf ; https://doi.org/10.1007/s10664-006-5967-6 |
| Shull, Rus, Basili (2000), IEEE Computer 33(7), 73–79 | 여러 적용 연구를 종합한 방법 설명, 독립적인 새 효과 크기로 합산하지 않음 | 낯선 영역에서 PBR 유용성 설명; 경험이 풍부한 검토자에게 추가 이득이 제한될 수 있음 | 전문 개발자 연구에서 문서별 평균 시간은 기존 방식과 비슷한 수준~30% 증가라고 서술 | https://www.cs.umd.edu/~basili/publications/journals/J79.pdf |

Porter 등의 Scenario는 특정 결함 종류별로 체계적인 탐색을 배정한 방법(DBR 계열)이다. 모든 Scenario 효과를 자연어 PBR 효과로 인용하면 안 된다.

**Porter 외 (1995)의 원문 Table III 재계산**:

| 문서 | Ad hoc | CBR | Scenario | Scenario−CBR |
|---|---:|---:|---:|---:|
| WLMS | 43% | 41% | 57% | +16 pp |
| Cruise | 31% | 24% | 45% | +21 pp |

두 차이는 표의 반올림 평균으로부터 직접 계산한 퍼센트포인트다. 연구에서 보고한 약 35% 개선이라는 설명을 모든 문서·조직에 통용하는 절대 증가치로 해석하지 않는다. 출처: https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf .

**Maldonado 외 (2006), Table 1 및 Fig. 3 재정리**:

| 문서 | CBR 개인 평균 검출률 | PBR 개인 평균 검출률 | CBR 결함/h | PBR 결함/h | 검출률 비교 p | 효율 비교 p |
|---|---:|---:|---:|---:|---:|---:|
| ATM | 7.21% | 11.41% | 2.00 | 3.62 | .143 | .107 |
| PG | 15.63% | 15.28% | 3.53 | 4.10 | .911 | .51 |

팀 합집합 기준 ATM은 15/37(CBR) 대 21/37(PBR), PG는 20/32 대 14/32다. PG의 CBR 20/32는 산술적으로 62.5%이며, 검색 가능한 원문 표의 괄호에는 60.5%로 표시되어 있어 여기서는 원래 개수와 재계산을 구별한다(페이지 이미지 확인 실패). 이 팀은 각 방법별 9명 기록의 합집합이며 3인 실제 회의의 실적이 아니다. 읽기 기법 주효과 p=.354(검출률), p=.094(효율); 문서 주효과 p=.005(검출률). p>.05는 동등성 증명이 아니다. 원문: https://www.cs.umd.edu/~basili/publications/journals/J101.pdf .

### 5.2 현장 연구와 인접 영역 — 실제 운영 비용의 근거

| 연구 | 대상·규모 | 주요 수치·결과 | 해석 한계 | 출처 |
|---|---|---|---|---|
| Kelly, Sherif, Hops (1990), 15th Annual Software Engineering Workshop; 1992 Journal of Systems and Software, 111–117 | NASA/JPL 3년간 203건 검사, 요구·설계·코드·테스트 혼합, 본문 초록 팀 3~8명 | 요구 단계에서 결함/페이지가 유의하게 높음, 회의 진행 속도가 증가하면 결함 밀도 하락. 전체 검사 평균 결함 발견 1.1 인시, 수정·확인 0.5 인시(major/minor 합산) | 관찰 연구, 요구사항만의 검출률·효과 CI not found; 전체 평균을 요구 단계에 귀속하지 않음 | https://ntrs.nasa.gov/citations/19920010193 ; https://ntrs.nasa.gov/api/citations/19920010193/downloads/19920010193.pdf |
| E. P. Doolan (1992), Experience with Fagan's inspection method, Software: Practice and Experience | 요구사항 명세 검사의 산업 경험 | 초록은 검사 투입 한 시간당 추정 회수 효과 30배 보고 | DOI 원문 접근 403, 참가 인원·분모·비용 산출 원자료 및 CI not found. 추정 미래 비용 회수이지 무작위 대조시험의 인과 효과 아님 | https://doi.org/10.1002/SPE.4380220205 |
| NASA Software Engineering Handbook SWE-119 (2017 페이지) | NASA 전역 2,400건 초과 검사 자료에 관한 운영 가이드 | 4~6명 팀 평균 12 결함, 범위 밖 평균 7; 요구 문서 회의 대상 20페이지 목표, 10~30페이지 범위, 회의 2시간 이내 | 혼합 검사, 결함 수이며 검출률 아님. 통제된 인과 비교나 AI 적정 팀 크기가 아님. 원 데이터·CI not found | https://swehb.nasa.gov/spaces/7150/pages/16450565/SWE-119%2B-%2BSoftware%2BDocumentation%2BRequirements%2B-%2BSoftware%2BInspection%2BPeer%2BReviews%2BInspections |
| Porter, Toman, Siy, Votta (1997 기술보고서/1998 저장소 공개), An Experiment to Assess the Cost-Benefits of Code Inspections in Large Scale Software Development | 상용 제품 코드 검사 88건, 전문 개발자 11명 풀에서 무작위 선정, 팀 크기 1/2/4, 팀 수 1/2 및 중간 수정 여부 비교 | 검출, 총 노력, 경과 시간을 함께 관측하고 기존 경제성 통념에 의문 제기 | 코드 연구. 세부 효과 크기 및 CI not found. 요구 검사 인원 수의 직접 근거로 사용할 수 없음 | https://drum.lib.umd.edu/items/392250ba-1f02-4839-b6b1-e9e9bac50f98 |

NASA JPL의 203건은 모든 요구사항 검사가 203건이었다는 뜻이 아니며, 한 건에 사람이 여러 명 참여한 노력이다. 현장 밀도는 실제 잠재 결함 수를 분모로 하지 않으므로 실험의 검출률과 직접 합산할 수 없다.

### 5.3 무엇이 확립되었고 무엇이 논쟁인가

| 판정 | 명제 | 근거 URL |
|---|---|---|
| 확립(정의/방법) | 검토·워크스루·정형 검사를 구분할 수 있으며, 개별 검토와 결함 처리·후속 확인을 분리할 수 있다. | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://standards.ieee.org/ieee/1028/4402/ |
| 확립(연구 관측) | 특정 요구 명세 실험에서 시나리오 읽기가 높은 검출률을 보였고 다른 실험에서는 우위가 재현되지 않았다. | https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf ; https://www.academia.edu/15816234/An_extended_replication_of_an_experiment_for_assessing_methods_for_software_requirements_inspections |
| 실무 관행 | 계획·개별 준비·기록·수정·후속 확인, 역할별 전문성, 준비/완료 기준, 조치 추적 | https://swehb.nasa.gov/spaces/7150/pages/16449965/7.10%2B-%2BPeer%2BReview%2Band%2BInspections%2BIncluding%2BChecklists |
| 논쟁 | PBR의 체크리스트 대비 평균 우위, 서로 다른 관점의 보완성, 회의의 추가 검출 가치 | https://doi.org/10.1007/s10664-006-5967-6 ; https://doi.org/10.1023/A:1009848320066 |
| 논쟁 | 최적 검토자 수·검사 경제성·모든 프로젝트에 통용되는 고정 검출률 | https://drum.lib.umd.edu/items/4394efcb-d3e6-4e07-9da9-99d410f857bc ; https://drum.lib.umd.edu/items/392250ba-1f02-4839-b6b1-e9e9bac50f98 |
| not found | 한 명의 인간과 다수 LLM이 그래프 요구사항 검사를 수행할 때 최적 인원·검출률·수율·경제성·인간 승인 대체 가능성에 관한 직접 검증 | 본 조사에서 직접 근거 미발견. 고전 연구와 AI 평가 연구는 간접 근거로만 사용 |

## 6. 실패 모드와 대응

### 6.1 서로 상관된 검토자와 겉보기 독립성

다른 관점의 이름만 부여해도 서로 다른 결함이 발견된다는 가정은 Regnell 외(2000) 및 Maldonado 외(2006)에서 제한된다. https://doi.org/10.1023/A:1009848320066 ; https://doi.org/10.1007/s10664-006-5967-6 .

AI 쪽 별도 근거: Arjun Panickssery, Samuel R. Bowman, Shi Feng (2024), LLM Evaluators Recognize and Favor Their Own Generations, NeurIPS 37. 평가 모델이 자기 계열의 생성물을 알아보고 선호할 수 있음을 연구했다. 이 연구는 요구사항 검사 자체의 실험이 아니지만 동일 모델을 작성과 판정에 사용하는 경우의 이해상충을 경계할 근거다. https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract.html ; https://arxiv.org/abs/2404.13076 .

우리의 대응: 독립 실행 ID와 권한 분리만으로 충분하지 않다. 작성자와 검토자의 모델 계열·버전·프롬프트·공유 근거·입력 패킷·선행 답 접근 여부를 기록한다. 동일 모델의 다른 세션을 사람 두 명과 등가라고 부르지 않는다. 가능하면 다른 모델 계열, 다른 도구(그래프 규칙/시나리오 재구성), 별도 기억 문맥을 사용하며, 증거 제출 이후만 교차 열람한다. 사람이 검증해야 하는 의도나 실제 운영 지식은 에이전트가 독립적으로 추론했다고 간주하지 않는다.

### 6.2 체크리스트 맹점과 기계적 통과

Porter 외(1995)의 CBR은 ad hoc 대비 유의한 우위를 보이지 않았다. 구체적 발견 행동이 없는 질문 목록은 충분한 읽기 전략이라는 보장이 없다. https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf .

대응(제안): 체크 결과를 PASS/FAIL/UNKNOWN/NA로 구별하고 PASS도 근거를 제출한다. 목록에 없는 문제를 별도 자유 탐색으로 접수한다. 과거 유출 결함을 근거로 체크리스트를 버전 관리하며 항목마다 어떤 결함이 실제로 발견되었는지 보존한다. NASA SWE-088의 역사적 가이드 역시 반복적으로 놓치는 유형의 추가와 항목의 개선을 언급한다. https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604575/SWE-088%2B-%2BSoftware%2BPeer%2BReviews%2Band%2BInspections%2B-%2BChecklist%2BCriteria%2Band%2BTracking .

### 6.3 결함 수 부풀리기

Sandahl 외(1998)는 기존과 확대된 결함 목록을 구분하고 동일 결함을 여러 번 보고해도 하나로 센다. 정답 목록과 결함 정의가 달라지면 수치가 달라진다. https://www.academia.edu/15816234/An_extended_replication_of_an_experiment_for_assessing_methods_for_software_requirements_inspections .

대응(제안): 원시 Finding은 보존하되 동일 위반의 canonical Defect ID로 모은다. 문구를 여러 표현으로 바꾼 것은 별개 결함이 아니다. 반대로 하나의 위치에서 별개 의무·독립적인 수정 필요성이 입증되면 다른 결함일 수 있다. 단순 선호, 제안, 추측은 각각 다른 유형이다. 목표는 확정 결함 수 최대화가 아니라 심각한 유출 최소화와 해결 여부다. 에이전트에게 발견 건수 목표치를 부여하지 않는다.

### 6.4 회의·토론의 손실

Porter 외(1995, 1998)는 개별 발견 후 모임에서 새로 찾은 것과 놓친 것을 비교하여 순검출 이득이 없었던 결과를 보고했다. https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf ; https://doi.org/10.1023/A:1009776104355 .

대응(제안): 집계 전 원본은 변경 불가; 모든 후보는 반드시 판정 기록과 연결. 합의 회의가 원시 발견을 삭제하는 권한을 갖지 않는다. 회의의 목적을 중복·실체·처분 판정에 두되, 실제 새로운 결함 검출을 별도 측정한다. 이해관계자 간 상충은 다수결 자동 해결하지 않는다.

### 6.5 문서 수준과 도메인 이해 부족

Sandahl 외(1998)의 재현 실패에서 요구 문서의 차이가 검출률 변동을 설명하는 주요 요인이었다. PBR 원전도 경험이 적은 사람에게 구체 절차를 제공하는 동시에 산출물 모델을 만드는 기초 역량을 요구한다. https://www.academia.edu/15816234/An_extended_replication_of_an_experiment_for_assessing_methods_for_software_requirements_inspections ; https://www.cs.umd.edu/~basili/publications/journals/J79.pdf .

대응(제안): 검토자에게 알 수 없는 사실을 채워 넣지 말고 출처가 없음을 기록하도록 한다. 도메인 전문가가 실제 운영 사실을 확인할 필요가 있으면 UNKNOWN으로 승격한다. 복잡한 명세에 예시·용어·경계·상태 전이 모델이 없다면 검토 준비 불충족으로 되돌린다.

### 6.6 형식적 통과와 진짜 내용 타당성 혼동

NASA §4.2는 형식, 기술 정확성, 이해관계자 기대, 실현 가능성, 검증 가능성, 중복 여부를 서로 구별한다. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ .

대응(제안): 그래프에 연결이 있다는 사실은 연결 의미가 옳거나 코드가 요구를 만족한다는 뜻이 아니다. 문자열·필드 존재만으로 통과 금지. 산출물 내용의 사실 검증과 구조 검사를 분리하고, 요구 기준선과 코드·테스트 버전이 달라졌을 때 이전 채택 판정의 적용 가능성을 재평가한다.

## 7. 우리 시스템에 맞춘 경량 요구사항 전용 검사 프로토콜 RIR-1 (신규 제안)

### 7.1 단계와 게이트

설계 제안은 NASA 검사 절차와 IREB 검증 원칙을 기반으로 하되, AI의 실제 성능에 대해 추가 실험이 필요하다. https://swehb.nasa.gov/spaces/7150/pages/16449965/7.10%2B-%2BPeer%2BReview%2Band%2BInspections%2BIncluding%2BChecklists ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://hub.ireb.org/media/pages/resources/cpre-foundation-level-syllabus/9c084b1cfd-1787039954/cpre_foundationlevel_syllabus_en_v.3.3.0.pdf .

~~~mermaid
flowchart TD
  A[원본 발화·근거 등록] --> B[작성자: 요구 초안 버전 고정]
  B --> C{준비성 자동 검사}
  C -->|실패·근거 부족| B
  C -->|충족| D[독립 검토 A: 사용자 관점]
  C -->|충족| E[독립 검토 B: 테스터·기술 관점]
  D --> F[원시 발견 고정·집계]
  E --> F
  F --> G[진행자: 결함 판정·처분]
  G -->|수정| H[작성자: 새 요구 버전]
  H --> I[독립 후속 확인·영향 재검사]
  I -->|실패| H
  I -->|충족| J[인간의 최종 판정 패킷]
  G -->|미확정 의도·고위험| J
  G -->|문제 없음| J
  J -->|채택| K[요구 기준선]
  J -->|수정·보류| B
  K --> L[설계 조각·체크 항목·구현·시험 계획]
~~~

단계별 규칙:

1. 접수: 원본 요청의 ID, 변경 대상, 발화 시점의 근거를 보존한다. 의미가 명료하지 않으면 요구 작성자가 가능한 해석들을 정리한다.
2. 준비: 초안은 이전 기준선·용어집·결정·원본 요청·적용 범위·알려진 사실 목록의 스냅샷을 참조한다. 해시 불일치·권한 누락은 리뷰 시작 전에 차단한다. 누락 자체가 중요한 요구 결함이면 반려 이유로 기록한다.
3. 독립 읽기: 각 검토자가 동일한 사실 기반을 읽고 독립적으로 공통 CBR 및 지정 관점 작업을 수행한다. 서로의 결함 목록이나 작성자의 자기 평가를 공개하지 않는다.
4. 집계: 원시 결과 전부 보존. 중복 병합은 결함 단위로만 하고 발생 위치·검토자·관점을 남긴다.
5. 처분: 각 후보에 확정/중복/기각/판정 보류/개선 제안을 기록하고 확정된 결함은 수정·이관·예외 여부를 추가 기록한다.
6. 재작업: 작성자는 원래 요구를 덮어쓰지 않고 새 버전을 생성한다. 변경 전후와 결함 ID를 연결한다.
7. 재검사: 비작성자가 수정 범위와 연결된 인접 요구를 확인한다. 변경으로 새로운 문제가 생기면 새 Finding을 등록한다. 중대 변경은 전체 관점 재검사, 경미한 변경은 변경부와 영향 경로만 검사하는 정책을 제안한다.
8. 최종 판정: 사람은 채택/수정 요청/보류/기각/명시적 예외를 결정한다. 채택 시 버전 해시와 판정 근거 고정. 단계별 인간 동의가 아니라 끝의 결정이다. 위험이 커서 진행할 수 없는 경우 중간에 보류하여 최종 판단 패킷으로 전달한다.
9. 동기화: 작업 완료 시 요구·결정·설계·코드·테스트·채택 판정 그래프의 관계를 갱신한다. 요구 검토가 통과했다고 코드 시험을 통과한 것으로 기록하지 않는다.

### 7.2 검토 단위, 독립성 및 위험에 맞춘 인원

정확한 AI 최적 인원 수는 not found. 초기 운영 가설은 다음과 같다. 인원은 에이전트 역할 수가 아니라 독립적으로 수행되고 증거가 제출된 검토 실행 수로 계산한다.

| 위험 | 초기 제안(규범이 아닌 실험 가설) | 인간 게이트 |
|---|---|---|
| 낮음: 표시 문구 등 영향이 제한됨 | 자동 구조 점검 + 비작성자 1개 읽기, 테스트 가능성 포함 | 채택 시 근거 일괄 판정 |
| 보통: 기능/데이터 변경 | 자동 구조 점검 + 2개의 독립 읽기, 사용·시험/기술 관점 | 이견·UNKNOWN과 수정 결과 요약 |
| 높음: 승인 권한, 저장 데이터 손실, 지표/온톨로지 의미 변경, 보안 경계 등 | 별도 모델/도구를 가능한 한 활용한 3개의 독립 읽기(사용/검증/설계·통제), 실패 사례 추가 | 실제 의도·위험의 인간 판정, 주요 미결 결함 차단 |

동일 모델 계열밖에 사용할 수 없을 때는 degraded independence로 기록하고 고위험이면 사람 또는 별도 전문가·검증 도구에게 이관한다. 검토자 수가 늘었다는 사실만으로 통과할 수 없다. 이 인원 정책은 고전 연구의 3명 팀이나 NASA 4~6명 가이드를 그대로 복제한 값이 아니다. 근거로 활용한 연구: https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf ; https://doi.org/10.1023/A:1009848320066 ; https://swehb.nasa.gov/spaces/7150/pages/16450565/SWE-119%2B-%2BSoftware%2BDocumentation%2BRequirements%2B-%2BSoftware%2BInspection%2BPeer%2BReviews%2BInspections .

### 7.3 요구사항 템플릿(신규 운영 양식)

| 필드 | 내용과 판정 기준 |
|---|---|
| reqId / version / digest | 안정적 개념 ID, 불변 버전 ID, 해시 |
| sourceRequest / sourceEvidence | 원본 요청 및 원문 위치·출처 |
| stakeholder / goal | 이해관계자와 해결하려는 목적 |
| subject / condition | 의무의 주체, 발동·적용 조건 |
| obligation / object | 하나의 관측 가능한 동작 또는 제약과 대상 |
| observable / acceptanceCriterion | 관측 변수와 판정 조건, 단위·허용 오차·경계 |
| verificationMethod | 검사/분석/시연/시험 중 적절한 방법과 검증 계획 |
| assumptions / unknowns | 명시적 가정과 아직 모르는 사항 및 책임자 |
| constraints / exceptions | 제한 조건·예외 동작 |
| glossaryTermIds | 문장에 등장한 주요 용어의 표준 ID |
| rationale / decisionRefs | 근거 및 관련 결정 버전 |
| dependencies / scope | 상하위·상충·인터페이스 요구 및 적용 범위 |
| status | draft / in_review / rework / awaiting_decision / baselined / rejected / superseded |

문장형: 「[조건]에서 [주체]는 [대상]에 대해 [관측 가능한 의무]를 수행해야 한다.」 수치, 시간 제한, 실패 동작 등은 요구에 해당할 때 명확한 판정 조건으로 기록한다. 하나의 의무와 검증 기준을 분리한 것은 NASA §4.2의 acceptable shall statements 및 근거 기록의 적용이다. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ .

### 7.4 공통 CBR 체크리스트(우리 규칙, 버전 관리)

| ID | 질문 | 필요한 증거 |
|---|---|---|
| C01 | 원본 발화 또는 승인된 상위 요구로부터 정당화되는가? | 출처 노드·관계·해당 문장 |
| C02 | 사용자 의도와 작성자 해석이 구별되는가? | 원문, 가정, 결정 참조 |
| C03 | 의무 주체와 조건·대상이 명료하며 하나의 책임인가? | 명세 문장 |
| C04 | 정상·경계·예외·실패 조건이 필요한 범위에서 정의되었는가? | 시나리오·조건표 |
| C05 | 관측 가능한 성공/실패 기준이 있는가? | 입력/출력/단위/판정식 |
| C06 | 다른 요구·정책과 모순 또는 중복되지 않는가? | 관련 버전·충돌하는 문장 |
| C07 | 알려진 제약하에서 실현 가능한가? | 기술 근거·가정 |
| C08 | 구현 방식 제약이 있으면 승인 근거가 있는가? | 결정·합의 링크 |
| C09 | 용어의 의미·ID가 용어집과 일치하는가? | glossary ID·버전 |
| C10 | 알려진 관련 사실이 빠지지 않았는가? | 사실 목록과 포함/제외 근거 |
| C11 | 이후 검증 계획을 작성할 수 있는가? | 테스트 조건·예상 결과 |
| C12 | 영향 요구와 추적 경로가 연결되어 있는가? | 그래프 질의 결과 |
| C13 | 검토 버전, 작성자와 승인 권한이 구별되는가? | provenance·해시 |
| C14 | 목록 밖의 결함이 있는가? | 자유 탐색, 반례 또는 없다는 범위 기록 |

결과 상태 PASS는 증거로 해당 판단이 성립한 경우, FAIL은 위반 증거 확인, UNKNOWN은 증거 부족, NA는 적용하지 않는 이유와 근거가 있는 경우다. 자동 검사와 의미 판단을 분리한다. 체크리스트 질문의 근거: NASA §4.2 및 IREB §4.4, https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://hub.ireb.org/media/pages/resources/cpre-foundation-level-syllabus/9c084b1cfd-1787039954/cpre_foundationlevel_syllabus_en_v.3.3.0.pdf . 이 목록 자체는 표준의 원문 복제가 아니다.

### 7.5 PBR 관점별 작업지시

| 관점 | 반드시 만드는 검토용 산출물 | 구체적 검사 행동 |
|---|---|---|
| U: 사용자·운영자 | 정상/실패 사용 사례, 역할-목적-상태 표 | 원래 발화 없이도 요구에 맞는 행동을 이해할 수 있는지, 승인·취소·실패 경로가 누락되지 않았는지 확인 |
| T: 테스터·독립 검증자 | 입력-조건-기대 출력 및 판정표 | 동등 분할, 경계, 잘못된 입력, 누락 상태를 만들어 각각 기대 결과가 명세에서 도출되는지 확인 |
| D: 설계·구현 가능성 | 개념 엔티티·인터페이스·상태 전이·의존 경로 | 필요한 입력과 출력, 책임 주체, 버전 의미, 가정, 요구 간 충돌 및 구현 가능성 검토 |
| G: 그래프·감사·통제 | 요구-결정-근거 경로 목록, 권한/승인 불변식 표 | 문자열이 아니라 관계 ID로 찾을 수 있는지, 자기 승인·오래된 버전·누락 근거·예외의 경로 확인 |

G는 우리 시스템에 추가한 신규 관점이다. 낮은 위험의 단일 리뷰에서는 여러 산출물 중 필요한 것을 수행하더라도 두 명의 독립 리뷰로 세지 않는다. 높은 위험에서는 D와 G를 분리하거나 별도 자동 검증기를 이용할 수 있다. PBR 원형의 설계자, 사용자, 테스터 관점 및 실제 모델 생성은 https://www.cs.umd.edu/~basili/publications/journals/J79.pdf ; 실험 재현 자료 https://www.cs.umd.edu/projects/SoftEng/ESEG/manual/pbr_package/manual.html 에 근거한다.

약한 에이전트에게는 빈칸을 임의로 메우라는 지시 대신 다음 절차를 강제한다(제안): 요구 ID를 읽는다 → 관련 근거를 질의한다 → 작은 표에 값을 옮긴다 → 빈 칸마다 원문 근거 부재인지 권한 부족인지 표시한다 → FAIL/UNKNOWN이면 해당 위치·질문·반례를 제출한다 → 다음 요구로 진행한다. 의미를 모르면 추측을 확정 사실로 쓰지 않는다.

### 7.6 요구사항 검토에서 알려진 사실 완전성을 측정

문서 길이와 독립적으로 알려진 사실의 누락을 평가하는 우리 운영 수식:

- K: 검토 시작 전 동결한 적용 후보 사실 원장(원자 사실 ID 집합). 각 사실은 출처·범위·관련 요구·증거 버전을 가진다.
- X⊆K: 승인된 근거로 적용 제외된 사실. 미판정 사실은 X에 넣지 않는다.
- S⊆(K\X): 명세에 의미상 반영되었음이 검증된 사실. 단순 링크만으로 S에 포함할 수 없다.
- F_unknown: 아직 출처의 신뢰·의미·적용 여부를 판단하지 못한 사실 목록. 신규 사실은 다음 원장 버전에서 추가한다.

$$
KnownFactCoverage = |S| / |K\setminus X|
$$

분모가 0이면 NA다. 예를 들어 적용 후보 10개 중 근거 있는 제외 2개, 실제 반영 6개면 6/8=75%이고 두 사실이 빠져 있다. 수치는 예시 계산이다. 100%라 해도 K에 아직 없는 사실이나 틀린 원장 내용이 있으면 완전하지 않을 수 있다. 항목 길이, 임의 문장 개수와 무관하게 측정한다. 기준선 이후 알게 된 사실은 기존 원장을 조작하지 않고 별도 버전으로 등록한다.

직접적인 고전 요구 검사 문헌에서 이 지표와 동일한 공식 및 보편적 임계값: not found. NASA 요구사항 검증·양방향 추적·가정 기록을 바탕으로 한 신규 설계다. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ .

### 7.7 그래프, 독립 검토자 ID, 출처

W3C PROV-O (2013)는 Entity, Activity, Agent와 생성·사용·연관 관계로 출처를 표현한다. SHACL (2017)은 RDF 데이터 그래프를 shapes graph 조건에 대해 검증하는 언어다. SPARQL 1.1 (2013)의 property path와 GRAPH는 연결 관계 질의에 사용할 수 있다. 출처: https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ .

아래는 프로젝트에 맞춘 논리 모형(제안). 실제 온톨로지 이름과 호환되는지는 미검증 상태이며, 기존 용어·식별자에 매핑한 뒤 도입해야 한다.

| 노드 | 필수 관계/속성 |
|---|---|
| Request | hasEvidence → Evidence |
| RequirementVersion | derivedFrom → Request; usesTerm → GlossaryTermVersion; supersedes → RequirementVersion; hasCriterion → Criterion; generatedBy → AuthoringActivity |
| AuthoringActivity | associatedWith → AgentPrincipal; modelVersion, runId |
| InspectionRun | targets → RequirementVersion; packetDigest; scope; risk; checklistVersion; perspectiveScriptVersion |
| ReviewerRun | partOf → InspectionRun; associatedWith → AgentPrincipal; inputDigest; modelFamily/version; runId; contextId; startedAt/finishedAt |
| Finding | reportedBy → ReviewerRun; targets → RequirementVersion; violates → Criterion; cites → Evidence |
| Defect | consolidates → Finding; canonicalId; severity; affectedScope |
| Disposition | resolvesCandidate → Finding/Defect; decidedBy → AgentPrincipal; rationale; state; evidence |
| Revision | fixes → Defect; generates → RequirementVersion |
| Reinspection | checks → Revision/Defect; reviewedBy → AgentPrincipal; evidence; result |
| AdoptionVerdict | evaluates → RequirementVersion; approvedBy → human principal; references → InspectionRun/Reinspection/Disposition |
| DesignPieceVersion / ChecklistItem / CodeChange / TestRun | implements/derivesFrom/verifies 관계를 프로젝트 스키마에 맞춰 버전 단위로 연결 |

목적별 named graph 예: requirements-baseline, evidence, review-raw, review-adjudicated, glossary, design, development, test-runs, verdicts. 실제 named graph의 IRI는 기존 규약에 따른다. 스키마·관계 정의는 TBox/RBox 층에, 실행·검토·결함·판정은 ABox 층에 두는 설계안을 권고한다.

**독립성 규칙** (우리 정의; 실행 ID 변경만으로 충족할 수 없음):

- principal(a): 인증된 주체의 안정적 ID. agentId는 단지 화면 표시 이름이 아니라 인증·권한 주체에 연결한다.
- authors(v): 해당 요구 버전 v를 실질적으로 작성·수정한 주체 집합; 이전 작성자를 포함할 정책 범위는 변경의 실질성으로 정하고 이력을 보존한다.
- reviewer(r): 검토 실행의 권한 주체. submitted(r): 변경 불가 발견사항·증거 제출.
- 기본 적격성: reviewer(r) ∉ authors(v) AND submitted(r) AND target(r)=v AND inputDigest(r)=packetDigest(v).
- 별도 문맥, 답안 열람 전 제출, 모델 계열·도구 다양성 등의 독립성 증거를 추가 기록한다. 절차 독립성과 통계적 독립성을 구분한다.
- 승인 가능 주체는 정책으로 지정된 인간 principal이고 해당 요구 버전을 실질 작성한 주체가 아니어야 한다. 사람이 단지 원래 요청·목표의 제공자라는 사실만으로 요구 작성자로 분류하지는 않는다. 사람이 직접 명세 작성·수정까지 수행해 승인권자와 겹치면 independent_authority_needed로 보류한다. 사람 한 명뿐일 때 이 엄격한 조건을 항상 만족시키는 것은 불가능할 수 있다. 별도 승인권자 또는 명시적 예외 기록 없이는 정상 독립 채택으로 표시하지 않는다.

SHACL의 minCount, datatype, nodeKind 등 구조 조건을 이용하여 필수 필드 누락을 찾고, SPARQL로 버전·작성자·검토자·후속 판정 연결을 검사한다. 권한 있는 저장소 및 고정된 named graph 집합만 평가한다. 아래 예는 기존 스키마에 설치되지 않은 개념 질의이며 실행 검증하지 않았다.

~~~sparql
PREFIX ex: <https://example.org/review/>
SELECT DISTINCT ?version ?review ?principal
WHERE {
  GRAPH ex:requirements {
    ?version ex:authoredBy ?principal .
  }
  GRAPH ex:reviews {
    ?review a ex:ReviewerRun ;
            ex:targets ?version ;
            ex:principal ?principal .
  }
}
~~~

위 결과가 한 건이라도 나오면 같은 principal의 자기 검토를 검출한다. 실제 구현에서는 실질 편집 활동 및 대리 주체, 입력 스냅샷 일치도 함께 검사해야 한다. 위 질의는 독립성이 확보되었다는 증명은 아니다.

~~~sparql
PREFIX ex: <https://example.org/review/>
SELECT DISTINCT ?request ?requirement
WHERE {
  GRAPH ex:requirements {
    ?requirement a ex:RequirementVersion ;
                 ex:derivedFrom ?request .
    FILTER NOT EXISTS {
      ?requirement ex:hasCriterion ?criterion .
    }
  }
}
~~~

이는 지정 graph에 기준이 등록되지 않은 요구의 검출 예다. 열린 세계의 전체 진리에 대한 부존재 증명은 아니며, 우리 게이트의 관리 범위에서 미등록으로 판정하는 운영 규칙이다. SHACL/SPARQL의 구조적 판정은 요구 문장·의미의 적합성이나 실제 테스트 성공을 대체하지 않는다.

### 7.8 결함 증거 카드와 처분 레코드

**Finding 양식 (제안)**:

~~~yaml
findingId: F-EXAMPLE-001
inspectionId: I-EXAMPLE-001
targetRequirementVersion: REQ-EXAMPLE@v2
targetDigest: "<실제 대상 해시>"
reviewerPrincipal: agent-review-test
reviewerRun: RUN-EXAMPLE-T1
perspective: tester
criterionId: C05
location:
  artifactId: REQ-EXAMPLE@v2
  anchor: acceptanceCriterion
category: unverifiable
claim: "예상 동작의 시간 경계가 정의되지 않았다."
evidence:
  - sourceId: REQ-EXAMPLE@v2
    anchor: obligation
    excerpt: "요청을 빨리 처리해야 한다."
counterexample:
  input: "동일 요청의 처리시간이 각각 1초와 10초인 두 구현"
  reason: "어느 구현을 채택할지 명세만으로 판별할 수 없음."
severityProposed: major
proposedRepair: "허용 지연과 부하 조건을 이해관계자 근거에서 확정한다."
status: submitted
~~~

이 예는 가상의 요구이며 실제 프로젝트 수치나 결함이 아니다. 개선 방향을 적을 수 있지만 작성자는 근거 없는 허용 지연 수치를 만들어서는 안 된다.

**처분 양식(제안)**:

~~~yaml
dispositionId: DISP-EXAMPLE-001
targetFinding: F-EXAMPLE-001
targetVersion: REQ-EXAMPLE@v2
canonicalDefectId: D-EXAMPLE-001
adjudicatedBy: agent-moderator
classification: confirmed
severity: major
rationale: "시간 요구를 검증할 판정 기준이 없음."
disposition: fix_required
assignee: agent-author
resolutionEvidence: []
reinspectionId: null
humanDecisionRequired: true
state: open
~~~

| 후보 판정 | 의미 | 다음 상태 |
|---|---|---|
| confirmed | 기준 위반이 입증됨 | open → 수정 또는 명시적 예외 |
| duplicate | 같은 canonical defect에 대응 | 해당 ID 연결; 원본 보존 |
| rejected | 결함 주장 불성립 | 근거 기록 후 종료 |
| question / unresolved | 의도·사실 부족 또는 이견 | 인간·전문가 판정 대기 |
| suggestion | 기존 기준 위반 아닌 개선 | 새 Request로 분리 가능 |

확정 결함의 조치는 fix_required, deferred, waived, fixed_verified 등으로 별도 관리한다. deferred는 해결이 아니고 waived는 예외이며 정상 통과와 분리한다. 수정 확인자는 수정한 주체와 달라야 한다.

심각도(우리 정의): critical은 권한·보안·안전·비가역 손실 또는 승인 정당성에 중대한 영향을 주는 결함, major는 주요 의무나 테스트 판정을 불가능하게 하는 결함, minor는 의도를 바꾸지 않는 제한적 표현·정리 문제다. 실제 등급은 위험과 적용 조건에 근거한다. 미해결 중대 결함이나 인간 의도 관련 질문은 설계 기준선 채택을 차단한다. 심각도 숫자 합산으로 자동 승인하지 않는다.

### 7.9 종료 판정 계약과 에스컬레이션

제안하는 정상 채택 필요조건:

$$
Eligible(v) =
Ready(v)\land
IndependentReview(v)\land
AllFindingsDispositioned(v)\land
NoOpenBlockingDefects(v)\land
RequiredEvidencePresent(v)\land
LatestReinspectionValid(v)
$$

각 항의 의미:

- Ready: 패킷·버전·범위·용어집·기준선·원본 근거가 고정되고 읽을 수 있음.
- IndependentReview: 위험 등급별 필요한 독립 읽기 수행과 증거 제출·적격성 확인.
- AllFindingsDispositioned: 모든 발견사항에 판정 상태 및 이유가 등록됨. 판정 보류는 미해결로 별도 표시.
- NoOpenBlockingDefects: critical/major 또는 정책상 승인 차단인 결함·질문이 없음. 명시적 예외는 정상 통과와 별도 분기.
- RequiredEvidencePresent: 필수 체크의 근거, 필요한 사실·용어·추적 관계 및 검증 기준이 확인됨.
- LatestReinspectionValid: 수정된 현재 버전에 대한 비작성자 후속 확인이 유효함(수정 없으면 해당 없음이라는 근거 기록).

이 조건은 충분조건이 아니다. 최종 승인권자의 채택 결정과 해당 버전의 의미 타당성 판단이 추가로 필요하다. 인간이 보게 될 최종 화면은 전체 에이전트 대화가 아니라 요청 원문, 요구 버전, 변경점, 독립성 수준, 중대 결함, 미결 질문, 사실 충족률, 이견, 후속 확인, 선택 가능한 결정과 각각의 영향이다.

에스컬레이션 트리(제안): 이해관계자 의도 부재 → 인간; 상충 요구/기준선 의미 변경 → 인간; 기술 지식 부재 → 다른 검토자·전문 도구; 검토자 동일 계열 및 높은 위험 → 독립성 강화 또는 인간 보류; 수정 실패 반복 → 다음 자동 루프 금지, 원인 패킷을 인간에게 전달. 자동 재시도 횟수는 실행 환경에 맞게 설정하며 보편적 적정값은 not found.

### 7.10 예시: “내가 만든 변경은 내가 승인하지 않게 해줘”

사용자의 설명에서 착안한 예시이며 현재 제품의 실제 요구 ID는 아니다.

| 요구 초안 | PBR/CBR 발견 | 명세화 방향 |
|---|---|---|
| “작성자는 승인하지 못해야 한다.” | 작성자 정의 모호, 리뷰와 채택 혼동, 같은 에이전트의 여러 이름 우회 가능 | 실질 작성 활동 및 principal을 정의, 버전별 승인 검사 |
| “모든 변경에 리뷰 두 개 필요.” | 두 실행이 같은 principal/model/context일 가능성, 저위험 과잉 비용 | 위험별 정책 및 독립성 필드 |
| “테스트 완료면 승인.” | 시험 실행은 필요조건일 수 있으나 요구 의도 검토와 다른 단계 | requirement baseline verdict와 implementation adoption verdict 분리 |
| “관련 문서를 찾아 연결한다.” | 제목이나 문자열 매칭만 수행할 수 있음 | 관계 종류와 방향, 연결된 버전·증거 명시 |

검증 기준의 예: 작성 principal과 승인 principal이 같고 대상 버전도 같은 경우 채택 요청은 거부되며 사유가 기록되어야 한다. 정상 독립 검토 및 적격 인간 판정이 있는 경우만 다음 기준선 게이트를 평가한다. 이전 버전 승인 기록으로 새 버전을 자동 승인하지 않는다. 실패·성공 사례 모두 그래프 ID와 연결한다.

## 8. 도입 실험 — 어떤 읽기 방법이 실제로 효과적인가

고전 연구의 결과를 우리 에이전트 환경에서 직접 검증한다. 원자료와 실험 패키지 설계 참고: https://www.cs.umd.edu/projects/SoftEng/ESEG/manual/pbr_package/manual.html ; https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf ; https://www.cs.umd.edu/~basili/publications/journals/J101.pdf .

### 8.1 비교 설계(제안)

- Arms: A=현행 자기점검(비교용이며 실제 승인에는 사용하지 않음), B=독립 CBR, C=독립 CBR+PBR, D=다른 계열/도구까지 결합한 CBR+PBR.
- 동일한 동결 패킷과 독립 정답 목록을 각 arm에 제공한다. 정답은 제공하지 않고 학습용과 평가용 패킷을 분리한다.
- 패킷별 요구 수·결함 유형·위험·문서 길이·기존 그래프 연결 수를 기록한다. 결함의 실제 빈도를 반영하는 자연 사례와 주입 결함 사례를 구별한다.
- 정답 작성에는 인간 또는 독립 도메인 전문가가 관여하고, 정상 문서도 포함하여 거짓 양성을 측정한다. 새로 확인된 실제 결함은 모든 arm에 동일한 판정 기준으로 정답 목록의 새 버전에 반영하고 최초 정답 기준의 결과도 남긴다.
- 평가 arm의 순서나 발견 결과가 서로 누설되지 않도록 한다. 같은 요구를 반복 검토한 동일 모델 결과는 별도 실행으로 기록하되 완전 독립 표본으로 세지 않는다.
- 비용을 동일하게 맞춘 비교와 총 노력 차이까지 허용한 비교를 별도 실시한다. 프롬프트·모델 버전·토큰 예산·도구·온톨로지 버전·정답 기준·타임아웃을 사전 기록한다.

### 8.2 성공 기준 및 신뢰구간

주요 평가값(제안): 중요 결함 팀 검출률, 거짓 양성/미판정, 심각도별 유출 결함, 인간 최종 판정 소요 시간, 총 비용, 검토자 고유 기여, 정확한 추적 경로 비율. 부차: 요구사항당 밀도, 알려진 사실 충족률, 반복 수정 후의 새 결함.

패킷 k에서 arm A와 B의 검출률을 R_A,k와 R_B,k라 하면 비교의 기본량 d_k = R_B,k − R_A,k (pp)이고, 전체 패킷 n개에 대해 평균 차이는 Σ d_k/n이다. 패킷 단위 재표집으로 평균 차이의 구간을 계산하는 방식을 제안한다. 필요한 표본 수와 합격 효과 크기는 현재 관측 분산과 비용이 없어 not found; 임의로 충분하다고 선언하지 않는다. 요구사항 하나의 여러 결함·여러 리뷰 실행을 독립 표본으로 다루지 않는다.

권고 판정: 독립 검토 도입이 더 많은 중대 결함을 발견하면서 거짓 양성, 인간 개입 시간, 운영 비용 및 유출 결함에 수용 불가능한 악화를 일으키지 않는지 판정한다. 수율은 후속 관찰 기간과 범위가 같을 때만 비교한다. 효과 없음/불명확/악화 결과도 연구 원장에 저장한다.

## 9. 남은 공백과 도입 순서

| 공백 | 판정 | 대응 |
|---|---|---|
| IEEE 1028-2008 전문의 세부 규범 | not found(공식 메타데이터만 직접 확인) | 구판 역사적 분류와 NASA 공개 지침을 사용 |
| IREB Handbook 최신 v1.3.2 본문 | not found(다운로드 실패) | 최신 공개 Syllabus v3.3.0 및 v1.2.0 Handbook 참고 |
| Doolan 현장 연구의 원자료·정확한 리뷰어별 effort | not found(초록만 확인) | 30배 수치를 ROI 목표로 사용하지 않음 |
| 모든 실험의 CI 및 표준화된 공통 효과 크기 | not found | 유의/비유의 및 연구별 분모 표시, 단일 통합 검출률 산출 안 함 |
| AI 요구 검사의 최적 모델 조합/인원/예산 | not found | §8 직접 비교 |
| 실제 제품 그래프의 필드·권한·검사기 동작 | not found(구현 감사 범위 아님) | 스키마 매핑·질의/권한 시험 후 적용 |
| 인간 단독 최종 판정의 독립성 보장 | not found(모든 경우에 성립하는 절차 없음) | 사람이 실질 작성한 경우 보류·별도 승인권자·예외를 구분 |

초기 도입 순서(제안): ① 버전과 작성 주체 및 승인 주체 등록 ② 요구 전용 검토 패킷과 발견사항/처분 스키마 ③ 공통 CBR과 독립 PBR 스크립트 ④ 자동 그래프 검증·누락 사실 원장 ⑤ 사람의 최종 판정 패킷 ⑥ 재검사와 기준선 이후 영향 추적 ⑦ 실제 데이터로 비용·유출·독립성을 평가. 기존 시스템의 식별자와 그래프 구조를 확인하지 않고 바로 온톨로지를 변경하지 않는다.

## 10. 우리 적용 권고 → 출처 대응표

| 권고 | 판정/근거의 범위 | 출처 URL |
|---|---|---|
| 발화를 그대로 요구로 승인하지 않고 검증 기준·근거·가정을 명세화 | NASA 요구사항 정의에 직접 근거 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 워크스루를 이해·도출용, 정형 검사를 승인 전 검토용으로 분리 | 정의 및 운영 응용 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://standards.ieee.org/ieee/1028/4402/ |
| 작성자, 검토자, 진행자, 최종 승인권자의 책임 분리 | 검사 원전 및 NASA/IREB; 엄격한 principal 정책은 제안 | https://userweb.cs.txstate.edu/~rp31/papersSQ/Fagan76.pdf ; https://swehb.nasa.gov/spaces/7150/pages/16449965/7.10%2B-%2BPeer%2BReview%2Band%2BInspections%2BIncluding%2BChecklists |
| 모든 개별 발견사항을 토론 이전에 고정하고 삭제 금지 | 회의 gain/loss 실험을 운영에 응용 | https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf ; https://doi.org/10.1023/A:1009776104355 |
| CBR을 공통 기준으로 두되 PBR에서 실제 시험·사용·개념 모델 생성 | 읽기 방법 원전 | https://www.cs.umd.edu/~basili/publications/journals/J79.pdf ; https://www.cs.umd.edu/projects/SoftEng/ESEG/manual/pbr_package/manual.html |
| 관점별 검출 보완성을 실제 측정하고 팀 크기 고정 신화 배제 | 반례 및 현장 자료 | https://doi.org/10.1023/A:1009848320066 ; https://doi.org/10.1007/s10664-006-5967-6 ; https://ntrs.nasa.gov/citations/19920010193 |
| 같은 계열 LLM의 다른 세션을 완전 독립으로 보지 않음 | AI 평가 편향의 간접 근거 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract.html |
| 결함 개수의 중복·허위·미판정 분리, 정답 버전 고정 | 재현 연구와 측정 방법 | https://www.academia.edu/15816234/An_extended_replication_of_an_experiment_for_assessing_methods_for_software_requirements_inspections ; https://www.cs.umd.edu/~basili/publications/journals/J101.pdf |
| 수정 후 독립 확인, 미결 조치의 종료 추적 | NASA와 IREB 운영 관행 | https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604575/SWE-088%2B-%2BSoftware%2BPeer%2BReviews%2Band%2BInspections%2B-%2BChecklist%2BCriteria%2Band%2BTracking ; https://hub.ireb.org/media/pages/resources/cpre-foundation-level-syllabus/9c084b1cfd-1787039954/cpre_foundationlevel_syllabus_en_v.3.3.0.pdf |
| 용어집의 표준 ID와 기준선 버전 사용 | IREB 용어집 및 NASA 추적성 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 그래프에서 provenance, 제약 검증, 경로 검사 수행 | W3C 표준, 프로젝트 온톨로지 매핑은 신규 제안 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ |
| 완전성을 알려진 사실 원장으로 측정 | NASA 요구 완전성·근거 기록에 착안한 신규 공식, 직접 실증 not found | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 검출률·유출·비용·인간 시간을 함께 비교하고 과장된 ROI 금지 | 현장 경험·경제성 비판 | https://ntrs.nasa.gov/api/citations/19920010193/downloads/19920010193.pdf ; https://doi.org/10.1016/S0065-2458(08)60484-2 |
| 작은 모델에도 재구성 표와 근거 질문을 제공하되 모르는 사실은 UNKNOWN | PBR의 절차화 근거, AI 성능 전이는 미검증 | https://www.cs.umd.edu/~basili/publications/journals/J79.pdf ; https://doi.org/10.1007/s10664-006-5967-6 |
| 인간 최종 채택·예외·보류를 분리하고 요구 검사와 코드 검증 판정을 분리 | NASA 기준선 설정 및 IREB 수용 기준, 시스템용 추가 정책 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://cpre.ireb.org/en/downloads-and-resources/glossary |
