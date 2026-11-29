---
id: R023-webgpt
question_id: R023
domain: requirements-engineering
source: webgpt
title: 유지보수 코드에서 요구사항 복원
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #23 — 현행 코드에 구현된 동작을 원래 의도나 승인된 요구사항으로 혼동하지 않고 근거와 상태를 구분해 복원한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R023 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R023 연구보고서 — 레거시 소프트웨어에서 누락·노후 요구사항을 복원하는 방법

조사 기준일: 2026-11-29. 대상: 사람이 마지막 결정을 내리고 AI 에이전트가 설계·구현·시험·동기화를 수행하는 소규모 개발 조직의 지식 그래프 기반 개발 관리 체계.

## 0. 결론과 적용 범위

**코드에서 요구사항을 복원할 수는 있지만, 코드가 곧 요구사항인 것은 아니다.** 복원 결과의 첫 산출물은 규범적 요구사항 명세서가 아니라, 특정 버전과 실행 조건에서 무엇이 구현·관찰되었는지 기록한 근거 연결형 현행 동작 명세(as-is behavioral baseline)여야 한다. 무엇을 보존하고 무엇을 고칠 것인지는 별도의 요구사항 검토 및 변경 승인 과정에서 결정한다. 이 구분은 Fahmi·Choi의 역공학과 요구공학 연결, Yu 등의 목표 모델 복원에서 드러나는 원래 의도와 구현된 의도의 차이, NASA의 요구사항 변경 통제에 근거한다. https://doi.org/10.1109/ICCIT.2007.4420580 ; https://www.cs.toronto.edu/~alexei/pub/re05re.pdf ; https://www.nasa.gov/reference/6-2-requirements-management/

우리 시스템에 권고하는 핵심 구조는 다음과 같다.

- 현행 코드·테스트·매뉴얼·실행 기록·결정 기록의 버전을 고정한다.
- 기능의 입력, 조건, 관찰 가능한 결과, 예외, 부수 효과 및 출처 위치를 원자적 주장으로 복원한다.
- 정적 분석으로 가능한 경로를 찾고 동적 실행으로 실제 경로를 확인하며, 독립된 문서나 사람의 진술로 의미를 해석한다.
- 구현 세부사항, 업무 규칙, 알려진 결함, 잠재 의도, 증거 부족을 서로 다른 상태로 기록한다.
- 발견된 주장은 임시 그래프에 적재하고 기존 요구사항과 비교한다. 제작자의 자기 승격을 금지한다.
- 사람의 명시적 승인 후에만 규범 요구사항 버전을 생성한다. 그 후에도 설계·코드·시험의 일치 여부를 따로 판정한다.

위 여섯 단계는 본 보고서의 설계 제안이지, 특정 표준의 원문 절차가 아니다. 근거: https://www.scitepress.org/PublishedPapers/2010/30386/pdf/index.html ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.nasa.gov/reference/6-2-requirements-management/

### 0.1 연구 방법 및 증거 구분

일반 웹 검색으로 제시된 시드, 역요구공학, 프로그램 이해, 행위 채굴, 업무 규칙 추출, 요구사항-시험 추적 복원, 테스트 오라클, 동적 불변식, AI 에이전트 기반 복원 및 지식 그래프 표준을 검색했다. 출판사 논문 페이지, 저자 소속기관 공개 원고, 학술 저장소, 표준기관의 문서를 우선했다. 원문 접근이 제한된 경우 확인 범위를 명시했다. 정식 체계적 문헌고찰이나 메타분석, 원 논문의 실험 재실행은 아니다.

표기: [확립] 정의·표준 또는 한정된 조건에서 직접 확인되는 성질. [사례] 특정 실험에서 보고된 결과. [관행] 실제 적용 사례 및 지침에 근거하는 접근(업계 전체 채택률 의미 아님). [논쟁/한계] 외적 타당성, 효과 크기, 원문 간 불일치, 검증 부족. [제안] 우리 시스템에 맞춘 모델·규칙·지표로서 외부에서 그대로 검증되지 않음. not found = 이번 검색에서 요청된 근거를 확인하지 못함(존재하지 않는다는 뜻은 아님).

가정: 분석 권한이 있는 저장소, 테스트 및 실행 환경에 접근할 수 있다. 운영 로그에는 접근 권한과 비식별화가 필요하며 추출은 원칙적으로 읽기 전용 및 격리 환경에서 한다. 현행 요구사항이 없거나 오래되었다는 상황을 가정하되, 실제 저장소의 요구사항 누락률은 조사하지 않았다. TBox/RBox/ABox와 목적별 명명 그래프는 유지하며 아래 노드/관계명은 예시다. 이번 보고서는 개발 관리 시스템의 요구사항 복원에 한정한다.

## 1. 용어·정의와 시드 문헌 검증

### 1.1 용어의 경계

| 용어 | 정의 및 범위 | 출처 |
|---|---|---|
| 역공학(reverse engineering) [확립] | 기존 시스템을 분석해 구성 요소와 관계를 식별하고 다른 형태 또는 더 높은 추상 수준으로 표현하는 활동. 대상 시스템 자체의 변경과 구분한다. | Elliot J. Chikofsky, James H. Cross II, 1990, IEEE Software 7(1), 13–17, https://doi.org/10.1109/52.43044 ; https://www.dsg.tuwien.ac.at/Teaching/Courses/SWV/papers/chikofsky90.pdf |
| 재문서화(redocumentation) [확립] | 같은 수준의 의미를 다른 문서 표현으로 만든다. 소스에서 API 표를 만드는 것이 예다. | https://doi.org/10.1109/52.43044 |
| 설계 복원(design recovery) [확립] | 코드 관찰에 도메인 지식·외부 정보·추론을 더해 더 높은 수준의 설계 의미를 복원한다. | https://doi.org/10.1109/52.43044 |
| 재공학(reengineering) [확립] | 기존 시스템의 분석 및 변환을 통해 다른 형태로 재구성하고 구현하는 활동. 분석 자체와 구분. | https://doi.org/10.1109/52.43044 |
| 요구사항 복원(requirements recovery / reconstruction) [연구 개념] | 기존 시스템과 관련 산출물에서 기능, 제약, 이해관계자의 목표에 관한 후보를 추출하고 요구공학으로 가져오는 활동. 원래 의도에 대한 완전 복원을 의미하지 않는다. | Fahmi·Choi, 2007, ICCIT, https://pure.kaist.ac.kr/en/publications/software-reverse-engineering-to-requirements/ ; Yu 등, 2005, RE, https://www.cs.toronto.edu/~alexei/pub/re05re.pdf |
| 현행 동작(as-is behavior) [제안 정의] | 버전 v, 환경 e, 관찰 또는 분석 범위 D에서 대상이 실제로 나타낸 동작 또는 코드로부터 추론된 동작. 관찰과 추론은 별도 표시. | 개념적 근거: https://doi.org/10.1002/sys.21788 ; https://doi.org/10.1109/32.908957 |
| 의도된 동작(intended behavior) [제안 정의] | 이해관계자 목적, 계약, 승인된 정책 등에 비추어 시스템이 수행해야 하는 동작. 과거에 의도한 동작과 지금 승인하려는 동작을 시간적으로 구분한다. | https://www.nasa.gov/reference/6-2-requirements-management/ ; https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| 규범 요구사항(normative requirement) [제안 정의] | 권한 있는 결정자가 특정 적용 범위·검증 기준·버전에 대해 승인한 의무, 금지, 제약 또는 목표. 구현이 만족한다는 사실과 별개다. | https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics ; https://www.nasa.gov/reference/6-2-requirements-management/ |
| 근거 확신도(evidence confidence) [제안 정의] | 출처, 버전, 관찰 범위, 재현성, 추론 가정, 상충 및 근거의 독립성에 따라 주장을 얼마나 뒷받침하는지 분류한 값. 사람의 승인 여부와 직교한다. | Terry·Chandrasekar, 2025, Systems Engineering, https://doi.org/10.1002/sys.21788 ; https://www.w3.org/TR/prov-o/ |

역공학과 요구사항 복원은 동일한 작업이 아니다. 코드의 함수 구조를 찾는 것은 역공학, 사용자가 수행할 수 있는 작업의 조건과 결과로 추상화하는 것은 요구사항 복원 후보 생성, 무엇이 앞으로 의무인지 정하는 것은 요구사항 검토와 승인이다. [제안: 용어 경계 적용] 위 표의 두 마지막 정의와 as-is/intended의 구체적인 형식은 본 보고서에서 운용을 위해 정의했다. 분야 전체에 통용되는 단일 확신도 확률 공식 및 원래 의도의 자동 판정 표준: not found.

### 1.2 시드 3건 검증

| 시드 | 확인 내용 | 원문 접근 범위 및 URL |
|---|---|---|
| Syed Ahsan Fahmi, Ho Jin Choi (2007), Software reverse engineering to requirements, ICCIT 2007, 2199–2204 | 역공학 결과를 요구 도출로 환류해 유지·재사용·제거 대상을 구분하는 재공학 모델을 제안. 자동 추출 정확도를 입증하는 논문으로 해석하지 않는다. | KAIST 공식 연구 산출물 서지 및 초록 확인. 전체 실험 수치·소요 인시 not found. https://pure.kaist.ac.kr/en/publications/software-reverse-engineering-to-requirements/ ; https://doi.org/10.1109/ICCIT.2007.4420580 |
| Sian Terry, V. Chandrasekar (2025; 온라인 2024-10-28), Systems engineering barriers to legacy system evolution: Legacy system assessment, Systems Engineering 28(2), 207–223 | 레거시 시스템 기준선의 불완전·잘못된·누락된 정보 복원 방법 및 격차 검토. §3.3.2에서 이해관계자 인터뷰, 문서 검토, 전문가 참여, 식별·연역·추론의 확신도 구분을 논의. 시스템 수준의 정형화되고 반복 가능한 역공학 절차 부족을 지적. | Wiley 직접 열기는 403. 검색 인덱스가 제공한 원문 일부(§3.3.2, 결론, 부록 및 서지) 확인. 전 페이지 완독 아님. https://incose.onlinelibrary.wiley.com/doi/full/10.1002/sys.21788 ; https://doi.org/10.1002/sys.21788 |
| IEEE Computer Society, SWEBOK Guide v4.0/4.0a | 요구 출처·도출, 분석과 충돌 해결, 자연어/수락 기준/모델 기반 명세, 검토·실행·프로토타입을 통한 검증, 변경 통제·추적·측정이 별개 활동임을 목차로 확인. 2025년 9월 개정 표기는 v4.0a. | 공식 주제 페이지는 직접 열기 제한, 검색 결과의 공식 목차 및 공식 가이드 안내 확인. https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics ; https://www.computer.org/education/bodies-of-knowledge/software-engineering ; https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf |

[확립] 유지보수 자체의 활동과 용어에 관한 별도의 국제 표준은 ISO/IEC/IEEE 14764:2022이다. 공개 표준 소개는 유지보수 계획, 활동·작업 및 12207:2017의 유지보수 프로세스와의 정합성을 명시한다. 표준 전문 조문은 접근하지 않았으므로 이 보고서에서 세부 의무를 인용하지 않는다. https://standards.ieee.org/ieee/14764/7701/

### 1.3 현행과 의도를 수학적으로 분리

[제안] 구현 버전 $v$, 초기 상태 $s$, 외부 입력 $x$, 환경 $e$ 및 비결정적 사건열 $\omega$에 대해 실행을 $B_v(s,x,e,\omega)=(y,s',\tau)$로 기록한다. $y$는 외부 관찰 출력, $s'$는 종료 상태, $\tau$는 시간·부수 효과를 포함하는 관찰 기록이다. 관찰 집합 $D$는 실제 실행한 $(s,x,e,\omega)$의 유한 집합이다.

주장 $c$가 조건 $P_c$와 결과 $Q_c$의 관계라면, 현행 주장의 실측 지지는 다음과 같다.

$$n_c=|\{d\in D:P_c(d)\}|,\quad k_c=|\{d\in D:P_c(d)\land Q_c(B_v(d))\}|$$

$$S_{obs}(c)=k_c/n_c\quad(n_c>0).$$

$n_c$는 조건이 실제로 성립한 관찰 수, $k_c$는 결과까지 일치한 수, $S_{obs}$는 관찰 지지율(무차원)이다. $n_c=0$이면 not found/미실행이며 100%가 아니다. 독립 표본이나 무작위 표집이 보장되지 않으므로 이는 참일 확률이 아니다.

승인된 요구사항 $r$의 만족 여부는 승인된 적용 영역 $\Omega_r$에서의 명제 $\forall d\in\Omega_r:P_r(d)\Rightarrow Q_r(B_v(d))$로 표현할 수 있다. 유한 시험은 일반적으로 이 전칭 명제를 완전히 증명하지 않는다. 정적 증명도 모델과 가정의 범위 내에서만 효력이 있다. $D\subseteq\Omega_r$일 때 관찰과 규범을 동일시하지 않는다. 원칙의 근거: https://plse.cs.washington.edu/daikon/pubs/invariants-tse2001-abstract.html ; https://doi.org/10.1016/S1571-0661(04)00256-7 ; https://discovery.ucl.ac.uk/id/eprint/1471263/

## 2. 실증 연구 — 무엇을 얼마나 복원했나

### 2.1 실제 복원과 추적 링크 복원의 구별

요구사항 문장을 새로 복원하는 것, 이미 있는 요구사항을 코드/테스트와 연결하는 것, 관찰에서 불변식 또는 목표를 도출하는 것은 분모가 다르다. 본 보고서는 이들을 분리해 정리한다. 요구사항 복원 자체에 대한 범용 정확도·전체 업무 요구 커버리지·사람 인시를 모두 같은 데이터셋에서 측정한 독립 반복 연구: not found.

| 연구 (저자·연도·발표처) | 대상·산출물 수 | 정확성/범위 | 인적 노력 및 한계 | URL |
|---|---|---|---|---|
| Yu, Wang, Mylopoulos, Liaskos, Lapouchnian, Leite (2005), IEEE RE, Reverse Engineering Goal Models from Legacy Code | PHP SquirrelMail(69,771 LOC, 주석 32,249 LOC) 및 Java Columba. 두 코드베이스의 목표 모델을 복원; Columba 시작 코드에서 22개 메서드 추출 사례 | 코드와 추상 목표 간 연결 보존. 원래 목표 복원 정밀도·재현율 not found | 주석 해석, 추상화 및 비기능 목표 연결 필요. 총 인시 not found | https://www.cs.toronto.edu/~alexei/pub/re05re.pdf |
| El-Ramly, Stroulia, Sorenson (2002), SEKE, Recovering Software Requirements from System-user Interaction Traces | 미국 의회도서관 LOCIS, 사용자 1명의 3개 세션, 길이 454·185·369인 기록, 화면 상태 26개. 설정된 채굴 조건에서 패턴 19개 | 표본 검토로 세 개의 정보검색 작업과 대응하는 패턴 확인. 전체 기능의 recall 및 19개 전체의 precision not found | 여러 설정 재실행과 패턴 사람 검토. 총 인시 not found | https://citeseerx.ist.psu.edu/document?doi=e5285bb44c9421cbd1404b31a44c57a25e3f53b2&repid=rep1&type=pdf ; https://doi.org/10.1145/568760.568837 |
| Liu (2005), Systems, Signs & Actions 1(1), 38–61, Requirements Reengineering from Legacy Information Systems Using Semiotic Techniques | 대학 도서관 사례. 인터뷰·현장 관찰에서 역할-활동, 시나리오, 규범, 의미 모델 도출 | 전체 복원 수·정답률·전체 요구 커버리지 not found | 복수 관점 모델과 교차검토, DOORS로 연결 관리. 인시 not found | https://www.researchgate.net/ ; https://www.academia.edu/67035633/Requirements_Reengineering_from_Legacy_Information_Systems_Using_Semiotic_Techniques (저자 원고 내용 확인 가능한 재게시본; 공식 원문 URL not found) |
| Dugerdil, Jossi (2010), ICSOFT, 232–237 | 실제 사용자 관찰→실행 추적→정적 분기 분석→대체 흐름을 다시 실행하는 유스케이스 복원 | 대체 흐름 발견의 방법을 제시; 전체 유스케이스 정답 대비 precision/recall not found | 사용자의 실행 및 분석자 검토가 필요. 복원 전체 인시 not found | https://www.scitepress.org/PublishedPapers/2010/30386/pdf/index.html ; https://doi.org/10.5220/0003038602320237 |
| Chaparro, Aponte, Ortega, Marcus (2012), WCRE, 479–488 | SIFI 금융 레거시 DB. 저자 공개 원고 표 II: 155 테이블, 3,142 컬럼, 3,625 fact type, 후보 규칙 756개 | 공개 원고와 출판사 초록 수치가 불일치(아래 §2.2). 업무 규칙과 구현 규칙 구분 필요 | 도메인 검토 필요; 출판사 초록은 회사 직원 4명의 평가를 보고. 인시 not found | https://ojcchar.github.io/files/2-wcre12.pdf ; https://doi.org/10.1109/WCRE.2012.57 ; https://ieeexplore.ieee.org/abstract/document/6385143 |
| Śmiałek, Rybiński, Jarzębowski, Nowakowski, Blatkiewicz (2014), Computational Methods in Science and Technology 20(4), 139–150 | 데스크톱→웹 이관. GUI 테스트 스크립트에서 제한 자연어 유스케이스 및 도메인 모델 추출 | 출판사 초록에서 방법 확인. 복원 개수·정확도·커버리지·인시 not found | 테스트 기록을 분석 가능한 모델로 바꾸는 근거; 전문 수치 미확인 | https://cmst.eu/articles/extracting-use-case-scenarios-and-domain-models-from-legacy-software/ ; https://doi.org/10.12921/cmst.2014.20.04.139-150 |
| Lormans, van Deursen, Gross (2008), Empirical Software Engineering 13, 727–760 | 기존 요구사항 121개, 요구 범주 45개, 테스트 범주 29개, 테스트 98개. 요구-테스트 참조 링크 297개/가능 조합 11,858개 | 텍스트 기반 링크 복원. 테스트 커버리지 74% 대 참조 79%, 테스트 범주 83% 대 참조 85% 보고 | 어떤 설정에서는 후보 링크 87%를 검토해야 함. 실측 인시 not found | https://link.springer.com/article/10.1007/s10664-008-9078-4 |
| Ernst, Cockrell, Griswold, Notkin (2001), IEEE TSE 27(2), 99–123 | Daikon: Gries의 프로그램들에서 기존 불변식 재발견, 별도의 C 프로그램 변경 지원 | 작은 프로그램에 대한 타당성, 입력·계측 지점에 민감. 이것은 요구사항 승인율이 아님 | 실행·계측·후보 검토 필요. 범용 요구 복원 수 및 사람 인시 not found | https://plse.cs.washington.edu/daikon/pubs/invariants-tse2001-abstract.html ; https://doi.org/10.1109/32.908957 |
| Agrawal, Das, L, N, Sarvade, Manivanan, Joshna, Kalyansundaram (2026), arXiv 사전공개 2609.22719 | 기업 서비스 14개 실측 범위에서 업무 여정 280개, 규칙 1,612개, 연결 테스트 327개 | 5개 표본 서비스에서 100건 초과 결함을 검토하고 규칙 115개가 결함 triage에서 뒷받침됨. 전체 precision/recall 아님 | 자동 생성 평균 8.78분/서비스(검토 제외); 별도 프로그램 규모 비용 비교는 모델 기반. 아래 §2.4 | https://arxiv.org/abs/2609.22719 |

수치는 해당 산출물 단위의 사례 보고치다. LOC는 source lines of code(논문 자체의 줄 집계 방식), fact type은 사실 관계 유형, 업무 여정은 사용자/업무 흐름, 링크는 산출물 간 추적 관계다. 서로 다른 행의 수치로 기법의 순위를 매기지 않는다.

### 2.2 금융 업무 규칙 추출의 상충 수치 — 가장 중요한 경고

[사례/논쟁] Chaparro 등의 저자 사이트 및 그곳의 PDF 표 II와 평가 단락은 756개 후보 중 약 640개를 실제 구조적 업무 규칙으로 평가했다고 서술한다. 이는 $640/756$로 약 85%이다. 이 공개본에서는 기술·업무 전문가가 참여한 비형식적 검토라고 명시한다. 그러나 동일 DOI의 IEEE 출판사 검색 초록은 네 명의 직원 평가에서 29% 정확한 구조적 업무 규칙, 36% 구현 규칙, 35% 불완전 또는 잘못된 규칙이라고 보고한다. 두 수치의 평가 표본·버전·판정 차이를 확정할 수 있는 최종 본문은 직접 열기 실패: not found. 그러므로 756에 출판사 비율을 곱해 개수를 만들어 내지 않으며 85%를 정식 최종 정확도로 단정하지 않는다. https://ojcchar.github.io/publications/2-wcre12 ; https://ojcchar.github.io/files/2-wcre12.pdf ; https://ieeexplore.ieee.org/abstract/document/6385143

[사례] 공개 원고는 실제 업무 개념과 DB 테이블/컬럼 매핑, FK 관계, 주석, NULL 제약을 추출하고, 업무 규칙에 해당하지 않을 가능성이 있는 필드를 걸러 874개에서 756개로 줄인 예를 제시한다. 주석 품질, 품사 분석 오류, 다른 레이어에서 강제되는 제약이 오탐 또는 누락의 원인이다. https://ojcchar.github.io/files/2-wcre12.pdf

[제안] 우리 그래프는 추출 결과의 분류를 business-rule / implementation-rule / uncertain / incorrect / obsolete로 구별해야 한다. 업무 규칙으로 자동 승격하면 구현 관습과 결함도 정책이 된다. 위 연구 결과는 분류의 필요성을 뒷받침하나 우리 시스템의 목표 정확도 수치로 쓰지 않는다.

### 2.3 산업 추적 복원의 노력 — 높은 재현율의 비용

[사례] Lormans 등의 산업 프로젝트에서는 요구사항과 테스트 범주/테스트 사례를 잇기 위해 LSI(latent semantic indexing)를 적용했다. §6.5에서 요구사항-테스트 범주 후보의 2%만 검토하는 설정은 참조 링크 59개를 놓친다. 재현율을 거의 100%까지 높인 설정은 후보의 64%를 검토해야 했다. 요구사항-개별 테스트 사례의 경우에는 후보 87% 검토와 함께 여전히 20–30개 링크가 누락됐다고 보고했다. 연구자도 후보 검토 비율이 실제 노동을 대변하는지 충분한 실측 자료가 없다고 밝힌다. https://link.springer.com/article/10.1007/s10664-008-9078-4

[제안] 문자열 유사도는 검색 후보 생성에만 사용한다. 업무 흐름의 구조적 연결, 호출 경로, 테스트 assertion, 버전 및 실제 실행으로 엣지를 뒷받침하고, 판정된 엣지만 규범 경로로 사용한다. 테스트 범주 링크 하나가 있다는 것과 모든 관련 분기가 검증됐다는 것은 다르다.

### 2.4 2026년 AI 기반 산업 연구의 실제 측정과 추정 구분

[사례, 사전공개] Garima Agrawal, Prasun Das, Priyanka L, Minisha N, Akshay Sarvade, Hemath Manivanan, Sravani Joshna, Prasad Kalyansundaram, 2026, arXiv, From Code to Requirements: Agentic Reverse Engineering of Business Rules at Enterprise Scale. 원문 §4.2 표 2–5와 §5 논의 확인. https://arxiv.org/abs/2609.22719

| 구분 | 원문 보고 | 해석 |
|---|---|---|
| 서비스 실측 범위 | 14개, 업무 여정 280개, 업무 규칙 1,612개, 테스트 매핑 327개 | 산출량과 추적 연결 수이지 전체 요구 커버리지 아님 |
| 서비스별 범위 | 여정 3–42, 규칙 10–187, 테스트 3–42 | 해당 기업 표본의 범위 |
| 자동 생성 시간 | 평균 8.78분, 범위 3.00–12.45분 | 검토·검증의 사람 시간 제외 |
| 프로그램 규모 비교 | 39개 저장소, 18개 서비스; 수작업 추정 34,981시간 vs 약 18시간 사람 검토, 초기 설정 약 3개월 | 직접 관측한 동등 작업의 전후 대조가 아님 |
| 비용 절감 주장 | 98% 초과; 시간 절감 99.4% | 수작업 기준이 모델 산출이고 비용 항목 대칭이 아님. 일반화 금지 |
| 별도 결함 대조 | 5개 서비스, 결함 100건 초과, 서로 다른 복원 규칙 115개 corroboration | 결함과 규칙의 연결을 LLM 판정자로 비교, 불일치 일부 사람 검토. 분모·전체 gold set 미공개; 전체 정밀도/재현율 not found |

표 전체 출처: https://arxiv.org/abs/2609.22719 (특히 §4.2–5). 독립 반복실험, 익명화된 실제 저장소의 외부 재현, 모든 규칙을 독립 전문가가 평가한 혼동행렬은 not found. 저자들은 정적 분석 중심이라 런타임 DI, reflection, proxy 및 코드 외부 규칙이 과소대표된다고 인정한다. 따라서 우리 체계의 에이전트 적용 가능성을 보여주는 초기 증거로 채택하되, 노동 절감률을 확정 투자효과로 쓰지 않는다.

### 2.5 문헌으로 확정할 수 있는 것과 없는 것

[확립/사례] 서로 다른 산출물이 제공하는 정보의 보완성, 동적 기록에서 가능한 현행 행위 모델 도출, 정적 구조에서 가능한 후보 조건 추출은 연구에서 시연되었다. https://www.cs.toronto.edu/~alexei/pub/re05re.pdf ; https://www.scitepress.org/PublishedPapers/2010/30386/pdf/index.html ; https://doi.org/10.1109/32.908957

[논쟁/한계] 보편적 자동 복원 성공률, 원래 의도까지의 복원율, 약한 모델이 생성한 규칙의 사실 정확도, 1인 승인 체제의 검토 시간 절감률, 소규모 TypeScript/Python 개발 관리 그래프에서의 실험 결과: not found. 독립적인 우리 실험으로 측정해야 한다.

## 3. 여러 종류의 산출물에서 현행 명세를 추출하는 절차

### 3.1 먼저 경계를 정하고 산출물을 고정한다 [제안]

요구사항을 한 번에 전 저장소에서 자유서술로 생성시키지 않는다. 기능 단위를 외부 진입점(HTTP endpoint, CLI command, UI event, scheduled task, message handler, 파일 import/export 등)으로 정의하고 다음 증거 목록을 버전과 함께 만들어 분석한다.

| 산출물 | 기계 추출 항목 | 근거 위치의 최소 단위 | 의미 한계 / 연구 근거 |
|---|---|---|---|
| 코드 | AST 심볼, 시그니처, 분기 predicate, 호출, 상태 변경, 예외, transaction, IO | repository + commit + blob hash + path + line range + symbol ID | 조건이 구현됐다는 근거이지 승인된 의도 아님. https://www.cs.toronto.edu/~alexei/pub/re05re.pdf |
| 테스트 코드 | fixture, 전제, 호출, expected assertion, exception assertion, mock/skip | commit + file + test ID + assertion 위치 | 무엇을 기대하도록 작성했는지; 실행 여부 및 기대값의 정당성은 별개. https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| 테스트 실행 | 정확한 revision/build, 결과, 입력, actual/expected, trace, coverage | run ID + test ID + artifact hash + timestamp | 성공은 해당 시험 오라클에 대한 성공. https://doi.org/10.1145/2568225.2568271 |
| API/CLI/UI 계약 | endpoint, schema, 필수·선택 필드, 오류 코드, 결과 및 권한 | route ID + schema pointer + version | 선언과 실행이 다를 수 있어 통합 시험을 병행. https://www.scitepress.org/PublishedPapers/2010/30386/pdf/index.html |
| DB·설정·외부 규칙 | key, cardinality, check, NULL, trigger, SQL, feature flag, 단위, 기본값 | migration/DDL + object ID + config version | 저장 구조·구현 제약과 업무 정책을 분리. https://ojcchar.github.io/files/2-wcre12.pdf |
| 매뉴얼·과거 요구·결정·대화 | actor, 업무 목적, 규범 표현, 범위, 예외, 당시 승인 상태 | 문서 ID+revision+section/paragraph/hash; 대화 ID와 turn | 오래된 문서는 버전 제한, 대화는 결정/승인과 구별. https://doi.org/10.1002/sys.21788 |
| 실행 기록·관찰 | event sequence, 실제 입력과 결과, 상태 전이, 외부 서비스 반응 | run ID + event IDs + environment + time range + hash | 실제 사용된 경로만 포착; 빈도와 의무는 다름. https://citeseerx.ist.psu.edu/document?doi=e5285bb44c9421cbd1404b31a44c57a25e3f53b2&repid=rep1&type=pdf |
| 이슈·수정 이력 | known defect, 예외 처리 결정, 변경 시점, 영향 파일, 수정 이유 | issue/decision ID + commit + 승인 기록 | 버그 신고와 승인된 기대를 구분; 검증 보조 근거. https://arxiv.org/abs/2609.22719 |

문서/코드 문자열에서 동일 ID를 발견했다면 그 ID를 해석할 후보일 뿐이다. 해당 ID가 정규 용어집에 존재하는지, 버전이 일치하는지, 증거로 가는 타입 지정 경로가 맞는지 확인한다. 의도적인 호환 계층이나 동적 디스패치, 빌드 구성은 분석 범위에 명시한다.

### 3.2 정적 분석: 기능 진입점에서 결과까지

[확립] Mark Weiser (1984), Program Slicing, IEEE Transactions on Software Engineering SE-10(4), 은 데이터 및 제어 흐름을 통해 관심 동작에 영향을 미치는 프로그램 부분을 분리하는 방법을 제시했다. https://doi.org/10.1109/TSE.1984.5010248

[제안] 관심 지점 $p$와 관심 변수 집합 $V$를 지정한다. $Slice(p,V)$는 그 지점에서 변수 값에 영향을 줄 수 있는 제어·데이터 의존성의 분석상 부분집합(실제 분석은 보수적 근사일 수 있음)이다. 결과를 다음과 같이 추적한다.

1. HTTP/CLI/UI 진입점에서 함수 호출과 데이터흐름을 따라간다.
2. 외부적으로 관찰 가능한 반환값, 오류, 저장소 갱신, 메시지 전송, 파일 쓰기, 사용자 화면 상태를 먼저 찾는다.
3. 결과로부터 역방향 슬라이스를 추출한다. 데이터 의존과 제어 의존을 구별한다.
4. 각 분기 조건을 술어로 분해하고 입력·권한·설정·상태·외부 의존성을 별도 필드에 저장한다.
5. 반복·비동기·예외·취소·트랜잭션 rollback·재시도·timeout 경로 및 분석 불가 구간을 표시한다.
6. 내부 자료구조 및 알고리즘은 implementation-choice로 분류하고, 관찰 효과 또는 독립 요구에 필요한 경우에만 규범 후보로 올린다.

근거: Yu 등(2005)의 코드 리팩터링과 AST→목표 모델, Weiser(1984)의 프로그램 슬라이싱, Dugerdil·Jossi(2010)의 정적 분기 분석. https://www.cs.toronto.edu/~alexei/pub/re05re.pdf ; https://doi.org/10.1109/TSE.1984.5010248 ; https://www.scitepress.org/PublishedPapers/2010/30386/pdf/index.html

단순 calls 경로만 존재한다고 결과에 인과적으로 기여했다고 단정하지 않는다. 값이 실제로 전달되는지, 해당 분기가 만족되는지, 예외로 우회되지 않는지 확인한다.

### 3.3 동적 분석: 관찰 가능한 행위와 미실행 대체 경로

[관행/사례] AMBOLS는 운영자와 시스템의 상호작용, 업무 환경 및 역할 규범을 검토한다. El-Ramly 등의 CelLEST는 순차 패턴 채굴로 반복 작업을 찾고, Dugerdil·Jossi는 현행 유스케이스를 실제 실행하여 분기 대체 경로를 추가한다. https://www.academia.edu/67035633/Requirements_Reengineering_from_Legacy_Information_Systems_Using_Semiotic_Techniques ; https://doi.org/10.1145/568760.568837 ; https://doi.org/10.5220/0003038602320237

[제안] 실행 기록의 이벤트를 $a_i=(id_i,t_i,actor_i,operation_i,resource_i,outcome_i)$로 구조화한다. $id_i$는 유일 사건 ID, $t_i$는 시간, actor는 행위자, operation은 수행 동작, resource는 대상 자원, outcome은 결과다. 같은 case ID로 사건열을 묶고 정규화한다.

예시: 채팅 요청 수신 → 요구 후보 생성 → 설계 조각 작성 → 코드 변경 → 시험 실행 → 독립 검토 → 채택/보류. 성공 흐름뿐 아니라 권한 실패, 입력 누락, 이미 처리된 요청, 테스트 실패, 승인 취소, 중복 동기화도 각각 실행한다.

특정 패턴 $p$의 세션 지지도(본 보고서 지표)는 $sup(p)=|\{s\in S:p\preceq s\}|/|S|$이다. $S$는 분석한 세션 집합, $p\preceq s$는 정의된 순서 조건에서 $p$가 $s$의 부분수열임을 뜻한다. 이는 El-Ramly 논문의 IPM 원래 점수식을 전재한 것이 아니라 현행 관찰 빈도를 비교하기 위한 단순화된 자체 지표이다. 희귀하지만 필수인 복구·권한 거절 경로는 빈도와 별도로 시험한다.

분기 상태는 다음으로 기록한다: observed / statically-possible-not-observed / proved-unreachable-under-assumptions / unknown. 미실행을 미존재로 판정하지 않고 분석 시간 제한으로 해결하지 못한 조건도 unknown에 둔다. 반복 분석으로 새로운 대체 흐름이 더 나오지 않으면 탐색 종료의 실무 조건으로 삼되 완전성 증명이라고 부르지 않는다. 근거: https://www.scitepress.org/PublishedPapers/2010/30386/pdf/index.html

### 3.4 테스트와 불변식: 사후 조건 후보와 오라클을 분리한다

[확립] Ernst 등의 Daikon(2001, IEEE TSE)은 실행 추적에서 유력한 불변식을 추론한다. Nimmer·Ernst(2001, RV/ENTCS 55(2))는 동적 탐지 후보를 정적 검증과 결합하여 보완하는 방법을 제시했다. 동적 후보는 모든 실행에서 참이라는 보장이 없다. https://doi.org/10.1109/32.908957 ; https://doi.org/10.1016/S1571-0661(04)00256-7

[제안] 관찰한 시점별 값으로 후보를 생성한다.

- 범위 제약: $L\le z\le U$, 변수 $z$와 경계 $L,U$는 같은 단위. 실측 최소·최대는 의무 경계가 아니다.
- 상태 불변식: $I(s)$, 상태 $s$에서 성립해야 한다고 추정한 조건.
- 전이 관계: $P(s,x)\Rightarrow Q(s,x,s',y)$, 전제와 사후 조건.
- 관계형 속성: $f(x_1)=f(x_2)$ 또는 $f(x_2)\ge f(x_1)$처럼 두 실행의 관계. 단, 도메인 가정과 단위 및 허용 오차가 명시되어야 한다.

검증 단계는 기존 assertion 재확인, 새 독립 시험, 경계값/반례/실패 경로 시험, 필요할 경우 정적 증명 순으로 구성한다. 예를 들어 승인과 구현을 분리하고 싶다면 두 에이전트 ID가 달라야 한다는 assertion과, 동일 제작자 ID로 승인 호출했을 때 실제로 거절되는지 확인한다. 다른 세션 ID만으로 다른 독립 검토자라는 결론을 내리지 않는다.

[확립] Barr, Harman, McMinn, Shahbaz, Yoo (2015), IEEE TSE 41(5), 507–525, The Oracle Problem in Software Testing: A Survey는 출력이 올바른지 판단하는 오라클 문제와 명세, 모델, 계약, 메타모픽 시험 및 사람의 역할을 정리한다. https://discovery.ucl.ac.uk/id/eprint/1471263/ ; https://doi.org/10.1109/TSE.2014.2372785

따라서 기존 구현 출력을 복사한 특성화 테스트(characterization test)는 동작 변화를 검출하는 회귀 기준으로 유용할 수 있으나, 옳은 동작을 인증하는 규범적 수락 시험과 다르다. [제안] oracleOrigin = observed-legacy / approved-requirement / independent-model / stakeholder / external-contract / unknown 중 하나 이상을 기록한다. approved-requirement도 실제 시험의 적합성과 실행 여부를 따로 확인한다.

### 3.5 업무 규칙과 용어집

[확립/관행] OMG의 SBVR 1.5는 업무 어휘와 규칙의 의미를 위한 공식 표준 및 기계판독 자료를 제공한다. Chaparro 연구는 이를 DB에서 구조적 업무 규칙을 복원하는 데 활용했다. https://www.omg.org/spec/SBVR/1.5/ ; https://ojcchar.github.io/files/2-wcre12.pdf

[제안] 용어집에 표준 개념 ID, 정의, 동의어/폐기어, 자료형, 단위, 범위, 정의 버전, 책임자를 저장한다. 동일 문자열이라도 의미가 다르면 별도 ID, 동의어라도 동일 의미일 때만 매핑한다. 업무 규칙에는 다음 두 유형을 구별한다.

- 구조적 후보: 모든 승인 결정은 하나의 대상 요구사항 버전을 참조한다. 예시 논리: $\forall a:Approval(a)\Rightarrow\exists! r:RequirementVersion(r)\land target(a,r)$. $\exists!$는 정확히 하나가 존재함. 프로젝트 예시이지 현재 구현 사실이 아니다.
- 운영적 후보: 제작자가 승인하려 할 때 시스템은 승인을 거절한다. 예시 논리: $maker(c)=actor(a)\Rightarrow rejected(a)$, 여기서 $c$는 변경, $a$는 승인 시도. 해당 변경의 제작자 집합이 여러 명이면 집합 소속 조건으로 확장한다.

현재 DB가 nullable이라고 해서 업무적으로 선택 사항이라는 규범을 세우지 않는다. 다른 레이어에서 필수 제약을 강제할 수 있다. 용어집에서 업무 규칙의 개념을 먼저 식별한 후 모든 증거에서 동일 개념을 가리키도록 정규 ID를 지정한다.

### 3.6 임시 주장과 요구사항의 정확한 템플릿 [제안]

원자 주장 템플릿(한 개의 검증 가능한 결과 또는 하나의 불변식):

| 필드 | 형식·의미 |
|---|---|
| claimId / revision | 불변 주장 ID + 주장 버전 |
| kind | behavior / interface / invariant / business-rule / implementation-choice |
| subject / actor / action | 용어집의 개념 ID 또는 API/도메인 심볼 URI |
| scope / artifactVersion | 적용 제품, 기능, 환경, 코드 commit, 설정, schema |
| trigger / precondition | 이벤트와 입력·상태·권한 조건, 필요 단위 |
| observedOutcome / effects | 외부 결과, 상태 변경, 오류, 부수효과; 사실형 문장 |
| exceptions / unknowns | 반례·미확인·미실행 조건 |
| evidenceRefs | 증거 ID, 불변 위치, 관계 supports/refutes, 생성·수집자 |
| coverage / assumptions | 관찰 수, 분기 범위, 모형/환경 가정 |
| confidence | 아래 근거 등급과 판단 이유 |
| intentStatus | unknown / historic-intent / proposed-intent / approved-intent 등; 승인과 별도 |
| classification / disposition | 업무/구현/결함/폐기 여부 및 처리 결정 |

표준의 원문 템플릿이 아니라 본 연구가 정의한 데이터 계약이다. 근거: https://www.w3.org/TR/prov-o/ ; https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics ; https://www.nasa.gov/reference/6-2-requirements-management/

규범 명세 템플릿(승인 후에만 shall 표현): [적용범위]에서 [전제/발생 조건]일 때 [시스템/행위자]는 [검증 가능한 결과]를 [기한/오차/단위/예외]에 맞게 수행해야 한다. 별도 속성: requirementID, version, rationale, owner, acceptanceCriteria, verificationMethod, effectiveFrom, approvedBy, decisionID, derivedFromClaim, supersedes. 출처가 없는 칸은 작성하지 말고 not found, 필요 없으면 not applicable + 이유로 기록한다.

예시: C-17@1(가상)은 “커밋 V의 POST /approve에 제작자 A가 동일 변경의 승인자로 들어간 시험 T에서는 성공 응답이 관찰되었다”이다. 이 문장은 위험한 현행 행위의 기록이지, 허용해야 한다는 정책이 아니다. R-17@1(가상)은 “동일 변경의 제작자 집합에 속한 행위자가 승인을 시도하면 시스템은 승인 상태를 변경하지 않고 거절한다”이고, 독립 결정자가 승인한 이후에만 규범이다. 오류 응답 코드와 감사 이벤트 계약은 별도로 확정한다. 이 예는 실제 저장소 조사 결과가 아니다.

## 4. 실패 위험과 반대 증거

| 위험 | 왜 생기는가 / 증거 | 우리 시스템의 방어 [제안] |
|---|---|---|
| 버그를 요구사항으로 굳힘 | 오라클이 관찰 출력과 의도된 출력의 차이를 정해야 함. https://discovery.ucl.ac.uk/id/eprint/1471263/ | characterization과 normative acceptance를 분리, known-defect 표기, 독립 도메인 확인 없이는 자동 승격 금지 |
| 미실행 경로 및 희귀 예외 누락 | 실제 사용 사례만으로는 모든 대체 흐름을 얻지 못함. https://doi.org/10.5220/0003038602320237 | 정적 branch inventory와 실행 결과 차집합, 실패·권한·재시작·중단 경로 우선 추가 |
| 코드로부터 원래 stakeholder 의도를 잘못 추론 | Yu 등의 결론은 구현자가 이해한 의도와 원래 의도가 다를 수 있음을 인정. https://www.cs.toronto.edu/~alexei/pub/re05re.pdf | 목적·원래 승인·현재 의도를 각각 기록; 미확인 rationale은 not found |
| 구현 특이사항을 업무 정책으로 오해 | DB 규칙 추출에서 구현 규칙 및 잘못된 후보 확인. https://ieeexplore.ieee.org/abstract/document/6385143 ; https://ojcchar.github.io/files/2-wcre12.pdf | business/implementation/unknown 분류, 변경해도 외부 계약이 보존되는지 평가 |
| 고정된 지연, 자원 제한을 비기능 요구로 오인 | 설계 당시 기술 제약과 양보가 관찰 성능에 영향을 주며 사후 추론이 어려움. https://doi.org/10.1002/sys.21788 | 성능 실측은 조건·분포·환경과 함께 기록하고 목표 SLA/안전 기준은 별도 승인 |
| 문자열 매칭을 의미상 연결로 오판 | LSI 추적 복원의 높은 검토 비율 및 잔존 누락. https://link.springer.com/article/10.1007/s10664-008-9078-4 | 검색 후보와 확인된 타입 관계를 분리, graph path를 판정 기준으로 사용 |
| 테스트 커버리지=정확도라고 생각 | Inozemtseva·Holmes(2014, ICSE)는 Java 5개 시스템에서 31,000개 테스트 스위트를 생성했으며 테스트 수를 통제하면 커버리지와 결함 탐지력 관계가 낮거나 중간 정도라고 보고. https://doi.org/10.1145/2568225.2568271 ; https://cs.uwaterloo.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf | 분기 커버리지는 미시험 영역 찾기에 사용, 별도 오라클·반례·규범 판정 유지 |
| 자동화 결과 과신 | 2026 에이전트 연구의 평가 범위 한정, 정적 우선 및 비용 모델 한계. https://arxiv.org/abs/2609.22719 | LLM 요약은 주장 후보, 확신도 및 근거 검증은 독립 작업, 자동 비용 절감률은 현장 실험으로 검증 |
| 문서와 구현의 시간적 불일치 | 레거시 기준선 누락 및 변경 통제 문제. https://doi.org/10.1002/sys.21788 ; https://www.nasa.gov/reference/6-2-requirements-management/ | revision/effective interval로 비교, 오래된 근거 삭제 대신 supersede, 영향 경로 재검토 |
| 근거 중복·동일 오류 전파 | [제안: 논리적 위험] 같은 소스로 만든 코드 주석, 자동 매뉴얼, 생성된 테스트는 독립 증거라고 볼 수 없다. | lineage의 공통 조상 표시, 같은 근원은 한 계열로 계산. https://www.w3.org/TR/prov-o/ |

[논쟁] 테스트와 코드에서 의도를 어느 수준까지 자동 복원할 수 있는지는 확정된 범용 답이 없다. 현재 실행을 충실히 표현하는 모델과 변경을 정당화하는 모델은 다른 평가 과제다. 특히 보안·권한, 안전 제약, 재현성·데이터 무결성 등은 단일 성공 실행을 일반화하면 안 된다. 근거: https://doi.org/10.1109/32.908957 ; https://doi.org/10.1109/TSE.2014.2372785 ; https://doi.org/10.1002/sys.21788

## 5. 지식 그래프와 사람의 마지막 승인

### 5.1 TBox / RBox / ABox 및 명명 그래프 [제안]

[확립] RDF 1.1은 트리플 집합인 그래프와 기본 그래프 및 명명 그래프를 포함하는 데이터셋을 정의한다. PROV-O는 Entity, Activity, Agent 및 파생·생성·사용·귀속을 표현하는 온톨로지를 제공한다. SHACL은 RDF 그래프의 조건 검증에 사용한다. SPARQL 1.1은 관계 경로 질의를 지원한다. https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/

[제안] TBox에 클래스와 개념, RBox에 관계의 타입·의미, ABox에 구체적 버전 인스턴스를 둔다. 목적별 그래프의 예:

| 명명 그래프 | 기록 범위 | 쓰기 권한 |
|---|---|---|
| g:schema / g:glossary | 클래스, 관계, 용어집 및 버전 | 스키마/용어 관리 권한 |
| g:artifact | 코드·시험·매뉴얼·로그의 버전과 위치 | 수집기 |
| g:evidence | 분석/실행 활동과 결과 및 파생 계보 | 추출기/실행기 |
| g:recovery | 현행 주장, 지지·반박, 분석 가정·공백 | 복원 에이전트 |
| g:review | 독립 검토 및 승인·보류·거절·결함 결정 | 검토 서비스/권한 있는 사람 |
| g:requirements | 승인된 요구사항 버전과 변경 이력 | 승인 검증을 수행하는 발행 서비스만 |
| g:implementation | 설계 조각, 체크리스트, 코드 심볼·관계 | 개발 동기화 |
| g:verification | 테스트 명세, 실행, 결과 및 승인된 오라클 관계 | 시험 동기화 |

명명 그래프는 그 자체로 접근 통제를 제공하지 않는다. 이 권한 분리는 애플리케이션 또는 저장소 ACL과 서버 측 검증을 통해 구현한다. OWL/RDF 추론만으로 누락 필드를 완성했다고 판정하지 않는다. SHACL의 데이터 적합성과 사실 정확성 또한 구분한다.

노드·관계 최소 집합:

| 시작 → 관계 → 끝 | 의미 |
|---|---|
| ChatUtterance → proposes → CandidateRequirement | 사용자 발언과 검증 가능한 후보의 연결 |
| RecoveredClaim → supportedBy / refutedBy → Evidence | 현행 주장을 뒷받침하거나 반박하는 근거 |
| Evidence → prov:wasDerivedFrom → ArtifactVersion | 증거의 구체적 출처 |
| Evidence → prov:wasGeneratedBy → ExtractionActivity | 어떤 추출/시험이 증거를 생성했는지 |
| ExtractionActivity → prov:wasAssociatedWith → Agent | 수행 주체 |
| ExtractionActivity → prov:used → ArtifactVersion | 입력·버전 |
| RecoveryReview → evaluates → RecoveredClaim | 주장 검토 및 판정 대상 |
| ApprovalDecision → authorizes → RequirementVersion | 규범 버전에 대한 명시적 승인 |
| RequirementVersion → derivedFromClaim → RecoveredClaim | 규범이 채택/수정한 현행 후보 |
| RequirementVersion → realizedBy → DesignPieceVersion | 설계 분해·실현 관계 |
| DesignPieceVersion → implementedBy → CodeSymbolVersion | 실제 구현 지점 |
| CodeSymbolVersion → calls / writesStorage → CodeSymbolVersion 또는 StorageObject | 호출·저장 의존성 |
| RequirementVersion → hasAcceptanceCriterion → AcceptanceCriterion | 수락 기준 |
| AcceptanceCriterion → testedBy → TestCaseVersion | 해당 기준을 검증하도록 연결된 시험 |
| TestExecution → executes → TestCaseVersion | 실제 실행한 시험 |
| TestExecution → testedBuild → BuildVersion | 실행 대상 빌드 |
| AdoptionVerdict → assessed → RequirementVersion 또는 ChangeVersion | 채택의 범위와 결정 |
| RequirementVersion → supersedes → RequirementVersion | 폐기/대체 이력 |

PROV-O 표준 속성을 제외한 이름은 프로젝트 제안이며 표준 속성이 아니다. 같은 객체에 대한 문자열 표기가 아니라 URI와 버전으로 연결한다. 코드의 path + line range만으로 버전 변경 후 동일 심볼이라고 단정하지 않는다.

### 5.2 근거 확신도와 승인 상태를 별도 축으로 [제안]

Terry·Chandrasekar 논문에서 소개된 식별(identifying), 연역(deducing), 추론(inferring)이라는 개념을 참고하되 아래 등급은 별도의 프로젝트 설계다. 확신도의 확률 보정 연구: not found. https://doi.org/10.1002/sys.21788

| 등급 | 판정 규칙 | 필요한 기록 |
|---|---|---|
| E0 unknown | 위치/버전이 없거나 주장과 증거의 연결을 확인하지 못함 | unknownReason, 추가 조사 항목 |
| E1 inferred | 주석, 매뉴얼, 코드 경로 또는 단일 추론에서 후보가 나옴; 실행 또는 별도 대조 미확인 | evidence kind, 분석 가정, 버전 |
| E2 observed/deduced | 조건에 맞는 재현 실행 또는 명시된 범위의 정적 증명 확보 | 입력, 결과, 재현 방법 또는 증명 모델 및 가정 |
| E3 corroborated | E2 + 서로 다른 근거 계열의 지지 + 적용 범위 내 독립 검토, 해결되지 않은 반박 없음 | provenance, reviewer, coverage, 반례 검색 결과 |
| X disputed | 동일 적용 범위에 대한 미해결 반박 존재 | 상충 근거 및 해결 책임자 |

E3도 확실한 의도나 전체 경로의 증명을 뜻하지 않는다. E0–E3의 숫자를 확률처럼 평균하지 않는다. X는 순서 등급이 아니라 상충 상태로 별도 필드에 저장 가능하다.

다른 축: normativeStatus = unproposed / proposed / approved / rejected / deferred / superseded. 또 다른 축: implementationStatus = unknown / conforms-in-tested-scope / violates / untested. 예: E3 + rejected + violates는 현재의 동작을 잘 관찰했지만 규범으로 채택하지 않았거나 기존 규범에 위반되는 경우다.

### 5.3 복원→승격 상태 기계

[제안] 작업 흐름:

    1. scope-frozen
       → 2. artifacts-indexed
       → 3. claims-extracted
       → 4. evidence-linked
       → 5. challenged-and-reviewed
       → 6. decision-pending
       → 7a. approved → normative-version-published
       → 7b. rejected / known-defect / implementation-only
       → 7c. deferred / missing-evidence
       → 7d. superseded-by-existing-requirement

단계 3부터 단계 6까지는 자동화 가능하도록 만들고, 최종 승인 권한은 사람에게 둔다. 다만 안전·보안·데이터 파괴 위험이 있는 분석 실행은 자동으로 시행하지 않고 별도의 실행 권한에 종속한다. 이미 승인된 요구사항을 거꾸로 복원된 문장으로 덮어쓰지 않는다.

승인 선택지는 preserve(현행 동작을 그대로 규범화), correct(현행 결함을 고칠 새 요구), retire(불필요하거나 노후 기능 폐기), retain-as-implementation(구현 선택으로 유지), defer(근거 부족), merge(기존 규범과 의미가 같음을 판정)로 구분한다. correct/retire에는 영향 분석·후속 테스트·마이그레이션 작업을 생성한다.

NASA 요구관리 지침은 변경의 영향 평가, 양방향 추적 및 승인된 기준선 관리를 강조한다. NASA의 IV&V는 기술·관리·재정적 독립성까지 요구하는 별도 제도이므로, 소규모 AI 팀의 서로 다른 검토 역할을 NASA 수준 IV&V라고 부르지 않는다. https://www.nasa.gov/reference/6-2-requirements-management/ ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695499/SWE-141%2B-%2BSoftware%2BIndependent%2BVerification%2Band%2BValidation

### 5.4 승격 게이트와 제작자/승인자 분리

[제안] 요구사항 후보 버전 $r$, 관련 주장 버전 $c$, 변경 버전 $d$, 승인 결정 $a$를 두고 다음 조건을 전부 확인한다.

$$Publish(r,c,d,a)\iff SchemaOK(r)\land EvidenceOK(c)\land ConflictResolved(c,a)\land ReviewOK(c)\land Authorized(a,r)\land Separation(a,c,d)\land ImpactRecorded(r).$$

정의:

- SchemaOK: 필수 필드, 정규 용어 ID, 명확한 조건/결과, 검증 방법 존재.
- EvidenceOK: 관련 현행 주장의 출처·범위·버전과 분석 유형이 확인되며 공백이 명시됨. 실제 현행을 보존할 결정이면 E2 이상의 현행 확인을 기본 조건으로 권고한다. 현행을 고치는 요구는 잘못된 현재 상태를 보존할 이유가 없으므로 별도의 의도 근거로 승인 가능.
- ConflictResolved: 반박이 없거나 사람이 반박의 의미와 해결 이유를 기록. 단순 반박 삭제 금지.
- ReviewOK: 후보 제작과 별도의 검토 작업·결과가 있음.
- Authorized: 해당 사람의 권한, 대상 버전, 승인 시각, 적용 범위와 결정 내용이 일치하고 철회되지 않음.
- Separation: 제작·수정 주체 집합과 승인자의 교집합 없음. 검토자 역시 해당 평가 대상의 제작자가 아님. 모델 이름이나 세션명이 다른 것만으로 독립성 보장하지 않음.
- ImpactRecorded: 기존 요구/설계/코드/테스트/문서에 대한 영향과 처리 결정 존재.

이것은 자체 게이트이다. 승인자 한 명이 대상 변경의 제작자이기도 하면 게이트를 우회하지 않는다. 대리 독립 승인 권한을 마련하거나 보류한다. 검토 에이전트는 증거를 준비할 뿐 규범 승인 권한을 갖지 않는다.

[제안] 필요한 불변식:

$$\forall a:\ activeApproval(a)\Rightarrow approver(a)\notin Makers(target(a))$$

$$\forall r:\ published(r)\Rightarrow \exists a:\ validApproval(a)\land authorizes(a,r).$$

Makers는 해당 버전 작성·수정·제작에 참여한 책임 주체의 집합이다. activeApproval은 유효한 승인, published는 규범 그래프에 발행됨, validApproval은 취소되지 않은 권한 검증 완료 상태다. 이 공식은 NASA 지침을 직접 옮긴 것이 아니라 우리 사례의 분리 규칙으로 설계한 것이다.

### 5.5 SHACL/SPARQL 기계 검증 예제

[제안] 아래는 설명용 Turtle/SHACL이며 실제 프로젝트 namespace, 그래프 접근권한, SHACL 엔진 설정에 맞춰 수정해야 한다. 출처: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/

    @prefix ex: <https://example.org/recovery/> .
    @prefix sh: <http://www.w3.org/ns/shacl#> .
    @prefix prov: <http://www.w3.org/ns/prov#> .
    @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

    ex:RecoveredClaimShape a sh:NodeShape ;
      sh:targetClass ex:RecoveredClaim ;
      sh:property [
        sh:path ex:scopeVersion ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:nodeKind sh:IRI
      ] ;
      sh:property [
        sh:path ex:observedStatement ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:datatype xsd:string ; sh:minLength 1
      ] ;
      sh:property [
        sh:path ex:hasEvidence ; sh:minCount 1 ; sh:nodeKind sh:IRI
      ] ;
      sh:property [
        sh:path ex:confidence ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:in (ex:E0 ex:E1 ex:E2 ex:E3)
      ] .

E0이라도 최소한 근거 탐색 시도 자체의 기록을 hasEvidence에 붙일 수 있다. 그러나 실패한 탐색은 supports가 아니다. evidence-node의 kind와 지원/반박 속성은 별도 검증한다. 관찰 없는 경우에도 observedStatement라는 이름의 필드는 관찰된 사실이라고 오인될 수 있으므로 실제 구현에서는 asIsStatement + assertionMode로 이름을 바꾸는 것을 권고한다.

경로 조회: 요구사항 → 설계 조각 → 구현 심볼 및 요구사항 → 기준 → 시험 → 실행. 그래프를 교차하는 경우 각각 GRAPH로 명시한다. 다음 예시는 모든 경로가 있는 발행 요구사항을 조회하는 골격이며 적합성 판정은 별도 필터가 필요하다.

    PREFIX ex: <https://example.org/recovery/>
    SELECT DISTINCT ?r ?design ?code ?criterion ?test ?run
    WHERE {
      GRAPH ex:requirements {
        ?r a ex:RequirementVersion ;
           ex:realizedBy ?design ;
           ex:hasAcceptanceCriterion ?criterion .
      }
      GRAPH ex:implementation {
        ?design ex:implementedBy ?code .
      }
      GRAPH ex:verification {
        ?criterion ex:testedBy ?test .
        ?run ex:executes ?test ;
             ex:testedBuild ?build .
      }
      GRAPH ex:artifact {
        ?build ex:containsCodeVersion ?code .
      }
    }

동일 named graph 내 호출 연결의 예: GRAPH ex:implementation { ?code ex:calls+ ?downstream . } . SPARQL의 +는 하나 이상, /는 연속, ^는 역방향이다. 추적 경로의 존재가 의도/사실의 정확성을 증명하지 않으며 각 엣지의 심사 상태와 버전·scope를 확인한다. https://www.w3.org/TR/sparql11-query/

발행 전 자기 승인 위반 조회 예(복수 제작자 집합):

    PREFIX ex: <https://example.org/recovery/>
    SELECT DISTINCT ?r ?a ?actor
    WHERE {
      GRAPH ex:review {
        ?a a ex:ApprovalDecision ;
           ex:authorizes ?r ;
           ex:approver ?actor ;
           ex:decisionStatus ex:Active .
      }
      GRAPH ex:recovery {
        ?r ex:proposedFromChange ?d .
        ?d ex:madeBy ?actor .
      }
    }

결과가 하나라도 나오면 발행 금지. 별도로 모든 승인에서 제작자 정보와 권한 및 승인 대상이 존재하는지 확인해야 한다. 쿼리 결과 0건은 제작자 정보 누락에도 발생할 수 있으므로 누락 검사와 같은 트랜잭션에서 수행한다. 결과 조회만으로 강제하지 말고 발행 서비스를 쓰기 권한의 유일한 경로로 둔다.

### 5.6 설계 문서와 코드의 드리프트 처리

[제안] 매 작업 동기화 후 변경 집합 $\Delta A$를 생성한다. 이는 변경된 산출물 버전(코드 심볼·테스트·문서·설정 등)의 집합이다. 영향 대상 $Impact(\Delta A)$는 변경 산출물에서 타입 지정된 영향·추적 경로를 역방향으로 따라 도달하는 기존 주장/요구사항/설계 조각의 집합이다.

정규화한 주장에 해시를 붙이되 해시는 동일한 표현을 검사하는 수단일 뿐 의미 동일성을 증명하지 않는다. 변경 없는 파일에도 호출 대상·설정·외부 계약이 바뀌면 영향이 발생할 수 있다. 스키마나 분석기 버전 변경도 재검토 트리거다.

각 영향 주장에 stale-evidence, changed-observation, missing-path, conflict, verified-no-semantic-change 중 해당 상태를 기록한다. 승인 요구사항은 자동 수정하지 않는다. 코드가 요구사항을 위반하면 코드 수정 작업을 생성하거나 정당한 변경이면 요구사항 변경 요청을 만든다. 변경 이전 증거는 역사 그래프에 보존한다.

근거: NASA 요구관리의 변경 영향 평가와 양방향 추적, Lormans 등의 요구 경로 뷰, PROV-O 파생 이력, 에이전트 연구의 incremental regeneration 논의. https://www.nasa.gov/reference/6-2-requirements-management/ ; https://link.springer.com/article/10.1007/s10664-008-9078-4 ; https://www.w3.org/TR/prov-o/ ; https://arxiv.org/abs/2609.22719

## 6. 완전성·정확성·노동의 측정 계약

### 6.1 정답지와 분모를 먼저 고정한다

[확립] Lormans 등(2008)은 추적 복원에서 precision을 복원 링크 중 올바른 링크, recall을 참조 링크 중 올바르게 복원한 링크로 정의하고, 테스트 커버리지는 일관된 시험 연결이 있는 요구사항의 비율로 제시한다. https://link.springer.com/article/10.1007/s10664-008-9078-4

[제안] 이를 우리 문제에 적용할 때 한 건의 측정 단위는 원자 주장 또는 링크이고 두 종류를 섞지 않는다. 동일 시점의 gold set $G$는 검토자가 증거 및 승인 기록으로 작성한 독립 참조집합이며, $P$는 자동 복원 결과이다. 의미 동등 여부를 표준 ID 및 조건·결과·범위 비교로 판정한 일대일 대응을 먼저 확정한다. 중복 후보는 중복 산출로 별도 집계하고 하나의 정답으로 여러 true positive를 얻지 못한다.

$$TP=|P\cap G|,\quad FP=|P\setminus G|,\quad FN=|G\setminus P|.$$

$$Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN},\quad F_1=\frac{2Precision\cdot Recall}{Precision+Recall}.$$

분모가 0이면 not applicable (정답지가 비어 있는 경우 포함)로 처리하며 F1에서 P=R=0이고 각각 정의된 경우 0으로 처리한다. Gold가 부분 표본이면 gold 범위 밖의 발견을 곧바로 FP로 처리하지 않고 unseen/needs-adjudication으로 둔다. 심사되지 않은 후보는 별도 보고한다. 이 식은 주장을 gold와 비교하는 본 보고서 적용이며, 문헌의 추적 링크 지표와 단위를 구별한다.

별도 gold: 현행 구현 사실 $G_{as-is}$, 승인된 의도 $G_{intent}$, 추적 링크 $G_{link}$, 업무 규칙과 구현 선택의 분류 정답 $G_{class}$를 독립적으로 만든다. 승인되지 않은 as-is를 $G_{intent}$에 자동 복사하지 않는다.

### 6.2 알려진 사실의 기록 완전성: 길이 금지

[제안] 문서의 텍스트 길이가 아닌, 기준 스냅샷에서 독립적으로 확인한 원자 사실 목록 $F_{known}$을 먼저 고정한다. $F_{written}$은 승인 또는 검토된 명세에 정확한 버전·조건·결과로 기록되어 있고 근거 연결을 검증한 사실들의 집합이다.

$$C_{fact}=\frac{|F_{known}\cap F_{written}|}{|F_{known}|}.$$

동일 사실을 여러 문단에 쓰는 것은 한 건이다. 다만 기존 문서에 없던 새로운 사실을 검증해 발견했다면 분모 버전 변경 사유를 기록하고 새 기준선을 만든다. 이 지표는 알려진 사실 기준의 완전성이지 세상의 모든 요구사항을 발견한 비율이 아니다. not found 필드는 공백 기록에는 성공했지만 사실 완성으로 세지 않는다.

$$C_{field}=\frac{\sum_{i\in K}1[validKnown(i)]}{|K|},\quad U_{field}=\frac{\sum_{i\in K}1[unknown(i)]}{|K|}.$$

$K$는 적용 가능한 필수 필드 인스턴스 집합(예: 후보 A의 전제조건, 후보 B의 결과 등), validKnown은 증거로 확인된 올바른 값, unknown은 미확인 표시다. 두 값 모두 비율이다. $K$에서 제외하는 not applicable은 이유를 검토해야 한다. 잘못된 값은 validKnown이 아니며 unknown도 아닐 수 있으므로 두 비율의 합이 반드시 1은 아니다. 근거 및 응용: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://link.springer.com/article/10.1007/s10664-008-9078-4

### 6.3 실제 검증 범위 및 드리프트 지표

| 자체 지표 | 정의(모든 비율은 무차원, 분모 0은 not applicable) | 의미 및 근거 |
|---|---|---|
| 분기 실행 범위 | $C_{branch}=|B_{observed}\cap B_{scope}|/|B_{scope}|$; B_scope는 사전 선언한 분기 결과 집합, B_observed는 실행된 결과 집합 | 미실행 탐색용; 불가능 분기나 미분류를 별도 보고. https://doi.org/10.1145/2568225.2568271 |
| 증거 위치 확인률 | $C_{loc}=N_{resolved}/N_{refs}$; 참조 위치 전체 중 해당 버전에서 접근·일치가 검증된 수 | 출처 추적과 정확도는 별개. https://www.w3.org/TR/prov-o/ |
| 경로 완성률 | $C_{path}=|\{r\in R_{app}:\text{all required typed paths valid}\}|/|R_{app}|$; R_app은 적용 중인 승인 요구 | 필수 설계·코드·수락 기준·테스트 경로의 버전 일치, 제외 이유 명시. https://link.springer.com/article/10.1007/s10664-008-9078-4 ; https://www.w3.org/TR/sparql11-query/ |
| 수락 기준 실행률 | $C_{run}=|\{a\in A_{app}:validRun(a)\}|/|A_{app}|$; A_app은 적용 중인 승인 수락 기준, validRun은 올바른 버전의 실행 결과가 있음 | 통과율과 분리. https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| 승인 수락 기준 충족률 | $C_{pass}=|\{a\in A_{app}:allRequiredChecksPass(a)\}|/|A_{app}|$ | 미실행/실패도 분모 포함; 다만 미실행과 실패를 별도 표기 |
| 드리프트 미해결률 | $D=|\{c\in I:status(c)\in unresolved\}|/|I|$; I는 영향을 받은 주장/요구사항 검토 대상 | 변경 후 처리 지연과 의미 불일치. https://www.nasa.gov/reference/6-2-requirements-management/ |
| 잘못된 자동 승격 수 | $N_{unauthorized}=|\{r\in Published:\neg validAuthorization(r)\}|$ | 반드시 0이어야 하는 자체 통제; https://www.nasa.gov/reference/6-2-requirements-management/ |
| 자기 승인 위반 수 | $N_{self}=|\{a\in ActiveApprovals:approver(a)\in Makers(target(a))\}|$ | 반드시 0이어야 하는 자체 통제; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695499/SWE-141%2B-%2BSoftware%2BIndependent%2BVerification%2Band%2BValidation |
| 검토 부하율 | $V=N_{reviewedCandidates}/N_{allCandidates}$ | 검토 건수 비율이지 시간 절감률 아님. https://link.springer.com/article/10.1007/s10664-008-9078-4 |

수락 기준 충족률은 이 연구의 자체 지표이며 오라클의 타당성이 선행되어야 한다. 하나의 시험 실행이 여러 수락 기준에 연결될 때 criterion별 assertion 증거를 요구한다. 모든 required check가 없는 수락 기준은 충족으로 세지 않는다.

### 6.4 인적 노력 및 경제성

[제안] 시간은 서로 다른 것으로 기록한다.

$$H=\sum_j(h_{prep,j}+h_{extract,j}+h_{review,j}+h_{decision,j}+h_{rework,j}),\quad M=\sum_j m_j.$$

$H$는 사람 인시(person-hour), $h$는 작업별 사람 준비·수동 추출·검토·결정·재작업 시간, $M$은 총 기계 실행 분(machine-minute), $m_j$는 작업별 실행 시간이다. 병렬 작업이면 벽시계 시간 $W=t_{finish}-t_{start}$를 별도 기록한다. 승인된 올바른 후보 수를 $N_{acceptedCorrect}$라 하면 $Y=N_{acceptedCorrect}/H$ (건/인시)이다.

같은 범위·정답·완료 조건에서 수동 기준선 $H_0$과 지원 방식 $H_1$을 비교:

$$Saving_H=(H_0-H_1)/H_0,\quad H_0>0.$$

측정 비용은 $Cost=wH+Cost_{compute}+Cost_{setup}+Cost_{other}$, $w$는 인시당 인건비(통화/인시), 각 Cost는 같은 통화의 비용이다. 설정 비용의 상각 기준은 사전 정의한다. 자동 생성 시간만 수동 전체 인시와 비교하지 않는다. 근거: Lormans 등의 검토 비율 한계, Agrawal 등의 비대칭 추정 기준선 논의. https://link.springer.com/article/10.1007/s10664-008-9078-4 ; https://arxiv.org/abs/2609.22719

## 7. 약한 에이전트가 기계적으로 채우는 운영 구조

[제안] 한 에이전트가 모든 저장소를 읽고 추측하여 최종 규범을 쓰는 형태 대신 도구와 역할을 나눈다.

| 역할 | 입력 → 산출물 | 금지 사항 |
|---|---|---|
| 인덱서 | 고정 commit → AST/endpoint/DB/test inventory 및 정규 locator | 근거 없는 의미 부여 |
| 추출기 | 대상 entrypoint와 slice, 매뉴얼 단락 → 원자 주장 템플릿 | unknown을 추측으로 채우기, 규범 발행 |
| 실행기 | 테스트/안전한 시나리오 → run, 실제 결과, coverage | 관찰 출력을 규범 오라클로 승격 |
| 연결기 | 정규 ID와 관계 타입 → evidence/trace edge 후보 | 문자열 유사만으로 confirmed 처리 |
| 반례 검사기 | 후보·범위·분기 목록 → 상충, 반례 및 미실행 목록 | 제작자 답변을 재검증 없이 통과 |
| 형식 검사기 | SHACL, 버전/권한 검사 → 오류 목록 | 형식 통과를 의미 검증으로 보고 |
| 결정 지원기 | 후보, 근거, 반박, 영향, 선택지 → 사람 결정 카드 | 권한 있는 사람 대신 승인 |
| 발행기 | 유효 결정+검증 결과 → 규범 버전 생성·후속 작업 | 제작자 자체 승인 및 덮어쓰기 |

구조적 근거: https://arxiv.org/abs/2609.22719 ; https://www.w3.org/TR/shacl/ ; https://www.nasa.gov/reference/6-2-requirements-management/ . 각 역할의 효과 및 약한 에이전트의 성공률은 우리 환경에서 미실측.

약한 모델의 출력 계약:

    claim_id: mandatory
    scope_version: mandatory
    subject_id: glossary lookup required
    assertion_mode: observed | static-inference | historical-document | unknown
    condition: value or not found
    result: value or not found
    evidence:
      - immutable_artifact_id
      - locator
      - supports | refutes | contextual | failed-search
    unknowns: explicit
    proposed_next_test: optional
    normative_status: unproposed

에이전트가 not found를 기록했다고 해서 임의로 0, false, 정상, 보류 완료로 바꾸지 않는다. evidence locator는 실제 resolver가 검증한다. 누락 필드는 그래프 질의 결과로 구체적인 작업함을 생성한다. 예: “C-17@2의 권한 거절 결과 시험 위치 없음 → 분기 조건 ID B-41에서 확인한 API를 격리 환경에서 실행하고 실제 결과 기록.” 약한 에이전트는 결과 형식과 입력 범위가 고정된 작업만 처리한다.

사람의 결정 카드에는 주장 ID@버전, 현행 관찰 문장, 기존 규범 문장, 서로 다른 근거 계열, 반례, 범위, 영향 받는 설계·코드·테스트 경로, 보존/수정/폐기/보류 선택지, 권한/제작자 충돌을 표시한다. 장문의 명세를 검토시키는 대신 변경되는 규범과 의도 공백을 확인하도록 구성한다.

## 8. 도입 실험 설계와 채택 기준

### 8.1 첫 실험 범위 [제안]

우리 실제 코드는 읽지 않았으므로 아래 대상과 수치는 정책 제안이지 실측 결과가 아니다. 요청→결정→설계 조각→코드→테스트→채택 판정의 대표 기능, 명시적 권한 오류가 있는 승인 경로, 동기화 실패/재시도 경로를 작은 파일럿으로 삼는다.

1. 동일 commit/build에서 기능 경계를 동결하고, 검토자에게 일부 원래 승인 기록과 실행 가능 환경을 제공하여 정답지를 만든다.
2. 동일한 대상에 A(수동 복원), B(코드만 자동), C(코드+시험+매뉴얼+실행 증거+그래프) 세 방식으로 복원한다. A와 B/C의 참여자 경험 차이 및 같은 과제 반복 학습을 기록한다. 정답지는 자동 복원 결과를 보기 전에 만들고 보지 못한 새로운 후보는 별도 심사한다.
3. 기존 정답의 일부 요구 문서를 가려 실제 누락 상황을 모사한다. 의도적으로 삽입된 결함, 오래된 매뉴얼, 실행되지 않은 분기, 동일 계열의 중복 근거, 구현 세부사항, 서로 다른 용어의 동일 개념을 각각 포함한다. 결함 삽입은 격리된 사본에서만 실시한다.
4. 각각 precision/recall/F1, 현행·규범 혼동률, 분기 공백, evidence locator 검증률, 경로 완성률, 누락 사실 비율, 인시를 기록한다.
5. 후보 승격을 별도의 사람이 검토하고, 채택/수정/거절 이유 및 후속 요구를 기록한다. 실제 코드 변경 후 검증을 별도 수행한다.
6. 다음 commit에서 기능을 변경하여 기존 증거의 낡음 탐지와 재심사 발생 여부를 비교한다. 전체 재분석을 참조로 두어 증분 영향 탐지의 누락을 평가한다.

동일 모델을 추출기와 판정자로 쓸 경우 공유 오류 위험을 보고하고, 승인 정답지를 만드는 사람과 최종 평가 절차를 독립시킨다. 평가할 때 문장 길이 또는 그래프 엣지 개수만 최적화하지 않는다. 근거: https://link.springer.com/article/10.1007/s10664-008-9078-4 ; https://doi.org/10.1109/TSE.2014.2372785 ; https://arxiv.org/abs/2609.22719 ; https://www.nasa.gov/reference/6-2-requirements-management/

### 8.2 채택 판정 [제안]

절대적인 통제: 승인 없이 발행된 요구 0건, 자기 승인 0건, 존재하지 않는 근거를 검증 완료로 표시한 건 0건. 이 값은 외부 연구에서 제시한 성공률이 아니라 우리 시스템이 요구하는 금지 조건이다.

품질은 고정한 수동 기준선과 대조한다. 자동 지원 방식은 현행 복원 정밀도·재현율, 알려진 사실의 기록 완전성, 수락 기준 경로 및 사람 인시를 동시에 보고한다. 업무 규칙과 구현 세부사항, 버그와 의도 구별의 오류를 별도로 비교한다. 평가에서 오류가 발견되면 자동 발행의 권한을 넓히지 않는다.

권고 임계값: 위 금지 조건 외에 일반화 가능한 목표 정밀도/재현율/인시 절감 수치 not found. 제품의 위험도와 파일럿 실측 결과를 기준으로 사람이 사전 결정할 사항이다.

## 9. 조사에서 확인하지 못한 사항 및 한계

- Fahmi·Choi 시드의 전문 실험 표 및 상세 복원 인시: not found. KAIST 공식 초록/서지 확인.
- Terry·Chandrasekar 시드의 Wiley 직접 원문은 접근 제한. 검색 인덱스의 본문 단락 및 서지로 확인, 전체 원문 완독하지 못함.
- SWEBOK 시드 주제 페이지의 직접 접근 제한. 공식 목차·판 안내 확인. 표준/가이드 조문을 추측하지 않았다.
- Chaparro 연구의 저자 공개 PDF와 IEEE 출판사 초록의 정확성 수치 상충. 최종 본문 평가 표의 차이를 해소하지 못함. not found.
- 일부 학술 PDF의 페이지 이미지 조회는 실패했으나 접근 가능한 PDF 텍스트(본문, 표, 결론)로 확인했다. Śmiałek 등의 상세 본문 수치는 not found.
- 공개된 완전한 업무 요구사항 정답지와 사람의 실제 수작업 인시를 함께 포함한 우리 사례의 독립 비교 및 반복실험: not found.
- 2026 에이전트 연구는 arXiv 사전공개이며, 보고된 비교 기준선의 비용 모델과 실제 측정 시간은 분리했다. 독립 재현은 not found.
- 지식 그래프의 노드명, 상태기계, 확신도 등급, 역할, 템플릿, 수학적 지표와 게이트는 직접 설계한 제안으로 사용자와 사전 확정하지 않았다. 적용 전 실제 TBox/RBox, 용어집, 권한 규정에 매핑해야 한다. 예제 쿼리/SHACL은 실 저장소에서 실행하지 않았다.
- 레거시 구현, 실제 요구사항 그래프 및 테스트를 감사하지 않았다. 위 예시들은 가상이며 현재 제품의 결함/정확성 판정이 아니다.

## 10. 우리 사례에 대한 최종 권고–근거 연결표

| 권고 | 적용 결과 | 직접 근거 URL |
|---|---|---|
| R023-01. 요구사항 복원을 별도 유지보수 단계로 둔다. | 역공학 결과를 신규·변경 요구 도출로 연결하되 현행과 규범 분리 | https://pure.kaist.ac.kr/en/publications/software-reverse-engineering-to-requirements/ ; https://doi.org/10.1109/52.43044 |
| R023-02. 사용자·업무 목적·현행 실행을 함께 조사한다. | 사용자 관찰 및 독립 의도 검토를 포함한 as-is 기준선 | https://doi.org/10.1002/sys.21788 ; https://www.academia.edu/67035633/Requirements_Reengineering_from_Legacy_Information_Systems_Using_Semiotic_Techniques |
| R023-03. 코드 심볼·조건·출력부터 정적 슬라이스를 생성한다. | 근거 있는 동작 및 설계 조각 후보 | https://doi.org/10.1109/TSE.1984.5010248 ; https://www.cs.toronto.edu/~alexei/pub/re05re.pdf |
| R023-04. 실행 추적과 정적 분기 분석을 반복 결합한다. | 미실행·희귀·대체 흐름의 조사 작업함 | https://doi.org/10.5220/0003038602320237 ; https://doi.org/10.1145/568760.568837 |
| R023-05. 추출된 업무 규칙과 구현 규칙을 구분하고 용어집 ID를 연결한다. | 현행 구조가 정책으로 오인되는 문제 감소; 검토 필요 | https://ojcchar.github.io/files/2-wcre12.pdf ; https://ieeexplore.ieee.org/abstract/document/6385143 ; https://www.omg.org/spec/SBVR/1.5/ |
| R023-06. 동적 불변식은 후보로만 저장한다. | 반례·추가 시험·조건부 정적 증명 확보 | https://doi.org/10.1109/32.908957 ; https://doi.org/10.1016/S1571-0661(04)00256-7 |
| R023-07. 특성화 테스트와 규범 수락 시험, 커버리지와 검증을 구분한다. | 기존 버그의 보존 및 미실행 경로를 정확성으로 오인하는 문제 방지 | https://doi.org/10.1109/TSE.2014.2372785 ; https://doi.org/10.1145/2568225.2568271 |
| R023-08. 현행 주장·출처·추론·반례를 명명 그래프로 보존한다. | 버전 고정, 출처·실행 계보와 상충 검토 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ |
| R023-09. 정규 URI 및 타입 관계로 추적하고 문자열은 후보 검색에 한정한다. | 요구–설계–코드–시험 경로의 기계적 질의와 공백 발견 | https://link.springer.com/article/10.1007/s10664-008-9078-4 ; https://www.w3.org/TR/sparql11-query/ |
| R023-10. SHACL로 형식·누락을 검사하고 약한 에이전트에는 명확한 작업만 부여한다. | 템플릿과 근거 위치 중심의 자동 보충, 사실 검증은 별도 | https://www.w3.org/TR/shacl/ ; https://arxiv.org/abs/2609.22719 |
| R023-11. 최종 발행은 독립 검토 및 권한 있는 사람의 버전별 승인으로 제한한다. | 제작자 자기 승인 금지, 현행과 규범의 별도 생애주기 | https://www.nasa.gov/reference/6-2-requirements-management/ ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695499/SWE-141%2B-%2BSoftware%2BIndependent%2BVerification%2Band%2BValidation |
| R023-12. 코드/문서 변경 때 영향을 받는 주장과 규범을 재판정한다. | 이력 보존, 자동 덮어쓰기 방지, 증분 복원 | https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.w3.org/TR/prov-o/ ; https://arxiv.org/abs/2609.22719 |
| R023-13. 길이가 아닌 알려진 사실·골드셋·경로·반례·실측 인시로 채택을 판정한다. | 현행/의도 정확도 및 검토 비용을 각각 측정, 근거 없는 절감률 사용 금지 | https://link.springer.com/article/10.1007/s10664-008-9078-4 ; https://arxiv.org/abs/2609.22719 ; https://doi.org/10.1145/2568225.2568271 |
