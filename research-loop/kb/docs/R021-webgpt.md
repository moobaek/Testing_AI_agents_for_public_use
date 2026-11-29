---
id: R021-webgpt
question_id: R021
domain: requirements-engineering
source: webgpt
title: STPA 위험에서 안전 요구사항 도출
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #21 — 위험과 제어 실패에서 도출된 안전 제약을 일반 기능 요구사항과 구분해 근거부터 추적하게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R021 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R021 연구 보고서 — STPA로 운영 의사결정 소프트웨어의 안전 요구사항을 도출하고 지식 그래프로 관리하는 방법

- 조사일: 2026-11-29
- 연구 질문: Systems-Theoretic Process Analysis(STPA)를 이용하여 위험 상태와 불안전 제어행위로부터 안전 요구사항을 도출하고, AI 에이전트 중심 개발 관리 체계에서 이를 설계·코드·검증·채택 판정까지 추적할 수 있는가?
- 범위: 운영 의사결정을 추천하거나 실행하는 소프트웨어 및 그 소프트웨어를 개발·승격시키는 사람–AI 제어 체계. 안전 분석 기법 자체의 연구와 우리 시스템에 대한 설계 제안을 분리한다.
- 방법: 일반 웹 검색으로 MIT 원저자 핸드북, 학위논문 기록, NASA 및 ISO 공식 자료, 비교 실험 원문, 산업 사례, STPA 검증 문헌, W3C 표준을 조사하였다. 체계적 문헌고찰 전체를 재수행한 것은 아니다. 직접 접근하지 못한 전문은 초록/공식 서지에서 확인된 범위로 한정한다. 수치의 출처가 명확하지 않으면 “not found”라고 표시한다.
- 판정 표기: **확립** = 공식 방법의 정의·절차 또는 명시적으로 확인된 결과; **권장 관행** = 문헌의 지침/권고(효과의 보편적 실증과 구별); **제한적 증거/논쟁** = 특정 연구의 결과, 저자의 주장 또는 외삽에 제한이 있는 판단; **우리 설계 제안** = 우리 요구에 맞추어 새로 제시하는 스키마·규칙·수식·예시로서 표준의 강제조항이나 실측 결과가 아니다.

## 0. 결론 및 채택 판단

**조건부 채택 권고: STPA를 안전 요구사항 도출 전용 단계로 도입하되, 일반 요구사항 작성 전체를 STPA로 대체하거나 STPA 결과를 사고 확률로 해석하지 않는다.**

일반 기능 요구가 “무엇을 할 것인가”라면 STPA는 “어떤 맥락에서 어떤 제어가 이루어지거나 이루어지지 않으면 시스템이 허용할 수 없는 상태에 이르는가”를 체계적으로 묻는다. 이에 따라 시스템 안전 제약, 제어기별 제약, 원인 시나리오를 도출하고 설계 과정에 환류할 수 있다. STPA는 부품이 고장나지 않더라도 제어 상호작용으로 생기는 손실을 분석할 수 있게 설계된 기법이다. 이는 STAMP 사고모형의 관점이다. 출처: Nancy Leveson, 2004, Safety Science 42(4), 237–270, https://doi.org/10.1016/S0925-7535(03)00047-X ; Nancy G. Leveson·John P. Thomas, 2018, MIT, STPA Handbook, ch. 1–3, https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

우리 사례에서 중요한 것은 AI가 설계 문서를 잘 작성했는지보다 **AI가 위험한 의사결정을 추천·실행할 수 있는 조건을 시스템이 식별·검사·차단하고, 사람이 그 차단 규칙과 남은 위험을 승인했는지**이다. 특히 자동 승인, 오래된 센서 또는 모델 상태, 승인 지연, 승인된 명령과 실제 실행 상태 간 불일치를 독립적인 분석 대상으로 삼는다. 이는 문헌에서 확인된 절차를 우리 환경에 적용하는 설계 제안이지, AI 에이전트 개발관리 플랫폼에서 이미 실증된 성능은 아니다.

| 결정 | 근거 수준 | 채택 방향 |
|---|---|---|
| STPA를 요구사항 도출에 포함 | 확립된 방법론, 비교 실험은 제한적 | 안전 관련 작업에 필수 분기 |
| STPA가 FMEA/FTA/HAZOP를 항상 이김 | 입증되지 않음 | 대체하지 않고 보완, 물리 고장 분석 병행 |
| 모델과 근거의 그래프 연결 | 권장 관행 + 우리 설계 | ID와 버전 기반 경로 검증 |
| UCA 자동 생성 및 약한 에이전트의 빈칸 채우기 | 연구 방법 및 우리 설계 | 후보 자동 생성, 최종 안전 판정은 사람이 |
| UCA 개수로 사고 확률 산정 | 부적절 | 위험의 정량평가는 별도 데이터·모델 |
| 변경 제작자와 채택 승인자 분리 | 우리 설계 정책 | 강제 권한 검사 및 안전 승격 게이트 |

근거: MIT STPA Handbook ch. 2–3 https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; Abdulkhaleq·Wagner (2015) https://arxiv.org/pdf/1612.00330 ; Sulaman et al. (2019) https://link.springer.com/article/10.1007/s11219-017-9396-0 ; Harkleroad et al. (2013) https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf ; NASA §4.2 https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; NIST AI RMF 1.0 https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf?download=true

## 1. 방법의 정의, 경계, 상호 매핑

### 1.1 STAMP와 STPA의 관계

STAMP(System-Theoretic Accident Model and Processes)는 사고 인과를 시스템의 제어 및 제약 집행 문제로 설명하는 사고모형이고, STPA(Systems-Theoretic Process Analysis)는 이를 바탕으로 앞으로 발생할 수 있는 위험 상태 및 원인 시나리오를 탐색하는 분석 방법이다. 반면 이미 발생한 사건의 사후 분석은 같은 계열의 CAST(Causal Analysis based on System Theory)와 구별한다. STPA에서의 제어는 물리 액추에이터 명령만을 뜻하지 않는다. 작업 지시, 운영 정책, 승인, 표시 및 정보 제공이 하위 주체의 행위를 바꾸는 경우에도 제어 관계로 모델링할 수 있다. 인간 감독자와 소프트웨어 제어기를 함께 모델에 포함할 수 있다.

출처: Leveson (2004), Safety Science, https://doi.org/10.1016/S0925-7535(03)00047-X ; Leveson·Thomas (2018), MIT Handbook, https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; Patriarca et al. (2022), Safety Science, 서지 및 초록 https://iris.uniroma1.it/handle/11573/1599958

### 1.2 핵심 개념

아래 정의는 MIT 2018 핸드북 ch. 2의 의미를 충실하게 옮긴 한국어 정의이며 장문의 영어 원문 인용이 아니다. 시스템 수준과 제어기 수준의 제약을 분리한다. 한 개 손실에 여러 위험이, 한 개 위험에 여러 UCA가 연결될 수 있다. 연결은 식별자 기반 다대다 관계이며, 아래 타입명은 우리 시스템의 제안이다.

| 개념(영어) | 정의/식별 규칙 | 우리 그래프 타입과 예시 |
|---|---|---|
| Loss (손실) | 이해관계자가 가치 있게 여기는 것의 허용할 수 없는 상실. 인명, 재산, 환경, 임무 등 포함 가능 | Loss L1: 작업자 부상 |
| Hazard (위험 상태) | 특정 최악 환경 조건과 결합하면 손실로 이어지는 시스템 상태 또는 조건 | Hazard H1: 사람이 노출된 상태에서 설비가 위험 에너지를 인가할 수 있음 |
| Control structure (제어 구조) | 시스템을 제어 관계 및 피드백을 갖는 기능적·계층적 제어 루프로 표현한 모형 | ControlStructure, Controller, ControlledProcess, ControlAction, Feedback, ProcessModel |
| Control action (제어행위) | 제어기가 제어 대상에 제공하는 명령·요구·영향 | CA1: 재가동 명령 |
| Unsafe control action (UCA, 불안전 제어행위) | 특정 맥락에서 최악 환경 조건 아래 위험 상태를 유발할 수 있는 제어행위 또는 그 부재/시간적 형태 | UCA1: 사람이 작업구역에 남아 있을 때 재가동을 허용함 |
| System-level safety constraint (시스템 수준 안전 제약) | 위험 상태와 궁극적으로 손실을 예방하기 위해 만족되어야 하는 시스템 상태/행위 | SC1: 노출된 사람과 위험 에너지가 동시에 존재하지 않도록 함 |
| Controller constraint (제어기 안전 제약) | UCA를 방지하기 위해 해당 제어기가 지켜야 하는 행위 제약 | CC1: 작업구역 안전 확인이 없는 동안 재가동을 제공하지 않음 |
| Loss scenario (손실 시나리오) | UCA 또는 위험 상태에 이르게 할 수 있는 인과 요인의 기술 | LS1: 과거 안전 확인 상태가 새 작업에 잘못 재사용되어 명령이 허용됨 |
| Safety requirement (안전 요구사항) | 위 제약을 특정 주체·조건·관찰 가능한 행위와 검증 기준으로 구체화한 요구사항. 여기서는 NASA의 기술 요구사항 방식과 결합한 실무 정의 | SR1: 재가동 게이트가 작업별 유효한 안전 확인과 승인 확인 전 명령 제출을 거부해야 함 |

출처: MIT STPA Handbook, pp. 16–21, 35–43, https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; NASA §4.2, https://www.nasa.gov/reference/4-2-technical-requirements-definition/

**중요한 구별**: “센서가 고장난다”는 보통 제어 루프 내의 원인 후보이지 시스템 수준 위험 상태 자체가 아니다. “사람이 부상한다”는 손실이며, “사람이 노출된 상태에서 위험 에너지가 공급된다”는 시스템 상태이다. “AI의 추천 정확도 저하”는 맥락에 따라 원인 또는 성능 문제이며, 어떤 위험 상태와 손실에 연결되는지 먼저 정해야 한다. 위험은 항상 실제 손실이 발생했다는 뜻이 아니고, UCA 발생과 사고 발생은 동일 사건이 아니다.

핸드북의 위험 상태 작성 규칙은 (i) 시스템 상태/조건, (ii) 어떤 최악 환경에서는 손실을 초래, (iii) 예방해야 하는 상태라는 세 조건이다. 시스템 경계 밖의 환경 상태와 특정 부품 고장을 위험 상태로 곧바로 적지 않는다. 초기 목록은 후속 분석에 따라 개정할 수 있다. 출처: MIT Handbook ch. 2, pp. 17–20, https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

### 1.3 논리적 표현: 정량 위험이 아닌 도달 가능성

다음 수식은 우리 모델에서 의미를 명확히 하기 위한 자체 표기이며 MIT 핸드북의 수식 인용이 아니다.

- S: 분석 대상 시스템의 상태 집합.
- E: 분석 범위에서 고려한 환경 및 운전 맥락의 집합.
- H_i(s): 상태 s가 위험 H_i에 해당하면 참인 술어.
- L_j: 손실 종류 j.
- PossibleLoss(s,e,L_j): 상태 s와 환경 e에서 손실 L_j에 이를 수 있다는 시나리오 관계.

$$H_i(s) \Rightarrow \exists e\in E: \mathrm{PossibleLoss}(s,e,L_j)$$

이는 해당 H_i와 연결된 L_j에 대해 표현한 가능성 조건이다. 모든 e에서 L_j가 발생한다는 주장도, 발생 빈도나 인과 확률을 뜻하는 것도 아니다. H_i를 방지하는 시스템 수준 제약은 이상적인 불변식 형태로 다음과 같이 표현할 수 있다.

$$SC_i: \quad G\neg H_i$$

여기서 G는 분석 시간 구간 내 항상(always), ¬는 부정이다. 발생 자체를 완전히 배제할 수 없으면 검출·완화·회복 제약도 함께 둔다. 예: H_i 감지 후 허용 시간 내 검증된 안전 모드 전환. 제약을 작성했다고 실제로 그 제약이 만족되는 것은 아니다. 구현·검증·현장 경계 검토가 필요하다.

출처 및 개념 근거: MIT Handbook pp. 17–21, https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; John P. Thomas IV (2013), MIT PhD thesis, https://dspace.mit.edu/entities/publication/a20ab778-9161-4336-af6b-dd9919374a7b

### 1.4 그래프 관계의 방향과 의미

우리 제안 관계는 아래와 같다. 물리적 인과와 규범적 추적, 증거 추적을 분리한다.

- Hazard —mayLeadTo→ Loss: 환경 조건 아래 손실 가능성.
- SystemConstraint —preventsOrMitigates→ Hazard: 제약의 목적.
- UCA —mayLeadTo→ Hazard: 맥락을 포함하는 위험 기여 관계.
- ControllerConstraint —prevents→ UCA: UCA에 대한 규범적 제약.
- LossScenario —mayProduce→ UCA: UCA 발생의 원인 요인.
- LossScenario —mayLeadTo→ Hazard: 적절한 명령이 잘못 전달/실행된 경우 UCA 없이도 직접 연결 가능.
- SafetyRequirement —refines→ Constraint: 검증 가능하게 구체화.
- SafetyRequirement —addresses→ LossScenario: 시나리오 차단·완화 목적.
- SafetyRequirement —allocatedTo→ Controller/ControlledProcess/Interface.
- DesignPiece —realizes→ SafetyRequirement.
- CodeChange —implements→ DesignPiece.
- TestCase —verifies→ SafetyRequirement.
- TestRun —executes→ TestCase; —testedArtifact→ ArtifactVersion.
- Review —reviews→ Baseline/ChangeSet; Verdict —basedOn→ Review/TestRun.

근거: MIT Handbook ch. 2–3 https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; NASA §4.2의 rationale 및 relationships https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; Harkleroad et al. 2013, §2.1.3 https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf

## 2. 비교 연구: 실제 발견 수, 분석 노력, 증거의 한계

### 2.1 Abdulkhaleq·Wagner — 통제실험(2015)

Asim Abdulkhaleq, Stefan Wagner, “A Controlled Experiment for the Empirical Evaluation of Safety Analysis Techniques for Safety-Critical Software,” 19th International Conference on Evaluation and Assessment in Software Engineering(EASE 2015), Nanjing, ACM. DOI: https://doi.org/10.1145/2745802.2745817 ; 저자 원고 전문: https://arxiv.org/pdf/1612.00330 (2016 arXiv 등록, 학회 출판은 2015).

21명의 학부·석사 학생에게 열차 출입문 제어, ABS, 교통 충돌 회피의 세 시스템을 대상으로 FTA, FMEA, STPA를 적용하게 하였다. 원문의 Table 6 수치:

| 방법 | Recall 평균 | Recall 중앙값 | Coverage 평균 | Coverage 중앙값 | 수행시간 평균(분) | 시간 중앙값(분) | 시간 SD(분) |
|---|---:|---:|---:|---:|---:|---:|---:|
| FTA | 0.231 | 0.211 | 0.400 | 0.300 | 88 | 86 | 9.165 |
| FMEA | 0.326 | 0.316 | 0.633 | 0.600 | 94 | 93 | 4.58 |
| STPA | 0.443 | 0.455 | 0.700 | 0.700 | 116 | 115 | 4.04 |

출처: https://arxiv.org/pdf/1612.00330 , §4–5, Table 6. 본문 설명의 FTA 0.30, FMEA 0.60은 Table 6의 중앙값과 일치하나 본문에서는 평균으로 기술되어 있다. 이 보고서는 표의 평균·중앙값을 분리해 사용하며 불일치를 숨기지 않는다.

논문의 식 (1), (2)는 다음과 같다.

$$\mathrm{Recall}(x)=\frac{|\mathrm{SSRs}_x|}{|\mathrm{SSRs}_{ALL}|}$$

$$\mathrm{Coverage}(x)=\frac{|\mathrm{SSRTs}_x|}{|\mathrm{SSRTs}_{ALL}|}$$

x는 분석 기법, SSR은 보고된 소프트웨어 안전 요구사항, SSRT는 그 요구사항의 서로 다른 유형이다. ALL은 실험에서 모든 기법이 보고한 요구사항 또는 유형의 전체 집합에 해당하는 비교 기준이다. 따라서 이 Recall은 실제 세계의 모든 위험·요구사항을 알고 있는 절대적 재현율이 아니다. SD는 표준편차, 시간은 실험 과제 수행에 걸린 분이며 전문팀 전체 인시로 변환하지 않는다. 출처: https://arxiv.org/pdf/1612.00330 , p. 6, 식 (1)–(2), Table 6.

Table 7의 사후비교에서 효과성은 STPA–FTA p=0.001, STPA–FMEA p=0.021; 효율성(시간)은 각각 p=0.002, 0.006이다. 이해 용이성과 사용 용이성에서는 유의한 차이를 확인하지 못했다. 적용가능성은 STPA–FMEA 비교에서 p=0.003이고 STPA–FTA에서는 유의차를 확인하지 못했다(초록의 일반적인 기술과 구별). p값은 보편적 우월성의 확률이 아니다. 출처: https://arxiv.org/pdf/1612.00330 , Table 7 및 §5.3–5.4.

**해석**: 이 실험에서는 STPA가 다른 기법보다 더 높은 상대 발견율과 유형 범위를 보였지만, 평균 수행시간은 FMEA보다 22분, FTA보다 28분 더 길었다. 표본이 작고 학생 대상이며 실험용 문제·학습·순서 효과, 정답집의 한계가 존재한다. 산업 전문가 및 LLM 에이전트에서 동일한 시간·효과가 재현된다는 근거: **not found**. 이 논문 자체는 소프트웨어 안전 요구사항 비교이고 실제 사고 예방률을 측정한 실험은 아니다. 출처: https://arxiv.org/pdf/1612.00330

### 2.2 Sulaman·Beer·Felderer·Höst — 전방 충돌 회피 시스템 사례

Sardar Muhammad Sulaman, Armin Beer, Michael Felderer, Martin Höst (2019; online 2017), “Comparison of the FMEA and STPA safety analysis methods–a case study,” Software Quality Journal 27, 349–387. 전문: https://link.springer.com/article/10.1007/s11219-017-9396-0 ; DOI: https://doi.org/10.1007/s11219-017-9396-0

| 항목 | 보고된 결과 |
|---|---:|
| FMEA 위험 항목 | 21 |
| STPA 위험 항목 | 22 |
| STPA 분석에서 부적절한 제어 명령/사건 | 14 |
| 논문이 매핑한 공통 위험 | 13 |
| 논문이 보고한 합친 고유 위험 | 30 |
| STPA에서 catastrophic으로 분류한 위험 | 16 |

출처: 같은 논문 §5.1–6.1, Tables 1–4.

주의: 위험의 추상화 수준이 달라 일부 STPA 항목은 복수 FMEA 항목에 매핑된다. 따라서 단순 집합 산술로 고유/공통 항목을 재계산하거나 이를 정답 대비 위험 발견율로 사용하지 않는다. 논문의 결론은 두 기법의 결과가 유사하다는 것이다. 기존 STPA 분석과 별도 FMEA 분석을 비교한 단일 사례의 질적 연구로, 동일 분석자·동일 인시·동일 정보량을 엄격히 통제한 정량 비교가 아니다. 독립적 총 분석 인시: **not found**. 서로 다른 위험 유형과 원인 분석의 난점도 확인되므로, 우리 시스템은 양 기법의 차집합을 검토하도록 설계한다. 출처: https://link.springer.com/article/10.1007/s11219-017-9396-0 , §6–9.

### 2.3 Jamal·Arif·Arooj·Thomas — 실제 공정 HAZOP 비교

Faisal Jamal, Kamran Arif, Arooba Arooj, John P. Thomas (2022), “Comparative Analysis of Hazard and Operability Study (HAZOP) and Systems Theoretic Process Analysis (STPA),” AIChE 2022 회의 자료로 공개된 원고. 정확한 정규 저널 출판정보/DOI: **not found**. 전문: https://psas.scripts.mit.edu/home/wp-content/uploads/2024/05/5E-AIChE-2022-Updated-Final.pdf

Fatima Fertilizer의 CO₂ 제거 계통을 분석했다. 원고에 따르면 과거 실제 이상 사건에서 확인된 문제와 비교할 때 STPA는 기존 HAZOP 결과에 없는 자동화·운전자의 제어 관계, 공통 원인 및 잘못된 독립성 가정을 발견했고, 분석 범위에 속하는 실제 시정조치와 부합하는 제안도 얻었다. 두 분석 모두 문제를 사전에 알고 분석한 것은 아니었다고 저자들이 설명한다. 그러나 STPA는 설비가 설계·운전된 후 수행된 비교이며, 정보는 사건 전 자료로 제한했다.

| 비교 조건 | 원문에 나타난 사항 |
|---|---|
| STPA 팀 규모 | HAZOP 팀의 절반 미만 |
| STPA 배정 시간 | HAZOP의 절반 미만 |
| 도메인 지식 | HAZOP 팀이 상세 설계·운전에 더 익숙함 |
| STPA 질문 | 분석 중 나온 구체적인 질문을 할 수 있었음 |
| 절대 총 인시/동일 정의로 재집계한 전체 원인 수 | not found |

이는 복합 제어 관계에 STPA가 유용할 수 있다는 실제 산업 사례이지, 양 기법을 완전히 동일 조건에서 실행한 무작위 실험은 아니다. 실제 사고를 앞으로 얼마나 줄이는지 측정한 전향적 검증도 아니다. 출처: 같은 원고의 Limitations, Conclusion, https://psas.scripts.mit.edu/home/wp-content/uploads/2024/05/5E-AIChE-2022-Updated-Final.pdf

### 2.4 Thomas — 여러 분석팀과 분석 인시가 공개된 교육용 비교

John Thomas (2020), “When STPA Results Surprise You: An industry case study employing STPA, Fault Trees, FMEA, and HAZOP,” MIT Engineering Systems Lab 발표자료. 공개 PDF: https://psas.scripts.mit.edu/home/wp-content/uploads/2020/07/JThomas-When-STPA-Results-Surprise-You-STPAHAZOPFMEAFTA.pdf

| 방법 | 분석 노력(원문 표기 인시) | 특정 제어 결함의 식별 여부 |
|---|---:|---|
| STPA | 1–32 | 독립 7개 팀 모두 식별 |
| HAZOP | 120 | 식별하지 못함 |
| FMEA | 1,000+ | 식별하지 못함 |
| FTA | not found | 식별하지 못함 |

여기서 person-hour는 분석자 한 명의 한 시간에 해당하는 작업량 단위이다. STPA 참가자는 전문가에게 교육받은 초심자이고, 다른 방법의 분석자들은 해당 기법 전문가로 설명된다. FMEA는 다른 팀보다 더 많은 설계 세부사항을 검토했다. 첫 페이지 이후 면책 문구는 시스템을 실제 산업의 결함을 대표하는 **가상 시스템**으로 명시한다. 결과는 선정된 결함에 대한 발표이며, 저자도 시간을 일반 권고로 사용하지 말라고 명시한다. 학술지 동료심사 논문의 통제실험과 동일한 증거 수준으로 올리지 않는다. 출처: 위 발표자료 Disclaimer 및 Analysis Method Comparison.

### 2.5 추가 연구: 항공교통과 소프트웨어 검증

| 문헌 | 확인된 내용 | 해석 제한 |
|---|---|---|
| E. P. Harkleroad, A. E. Vela, J. K. Kuchar (2013), MIT Lincoln Laboratory Project Report ATC-427, FAA 지원 기술보고서, https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf | NextGen 항공교통 개념 평가에서 초기 분석 가능성, 추적성, 불완전한 제어 모형, 전문가 의존, 인간 감독 행동 분석의 한계를 검토 | 특정 도메인 방법 검토; 일반 분석 인시 배율이나 사고율 효과 없음 |
| Asim Abdulkhaleq, Stefan Wagner, Nancy Leveson (2015), Procedia Engineering 128, 2–11, https://doi.org/10.1016/j.proeng.2015.11.498 ; https://dspace.mit.edu/entities/publication/43aafa21-0671-4f1c-ae12-a0b0d8c97ac6 | STPA 결과를 모델검사와 소프트웨어 시험에 연결하는 접근을 자동차 제어 예제로 설명 | 초록·공식 서지 확인, 전문 접근 오류; 우리 시스템의 정량 검증 결과는 not found |
| John P. Thomas IV (2013), MIT PhD thesis, “Extending and automating a systems-theoretic hazard analysis for requirements generation and analysis,” https://dspace.mit.edu/entities/publication/a20ab778-9161-4336-af6b-dd9919374a7b ; https://psas.scripts.mit.edu/home/papers/2013_Extending_and_Automa_n1.pdf | 제어 행위 맥락과 모델 기반 요구사항의 형식화, 분석 자동화 및 요구사항 충돌 검사를 연구 | 모든 제어 모형·맥락이 자동으로 완전해짐을 증명한 것은 아님; 공식 서지·초록을 근거로 함 |
| Reyhaneh Sadeghi, Floris Goerlandt (2023), Safety Science 162, 106080, https://doi.org/10.1016/j.ssci.2023.106080 ; https://www.sciencedirect.com/science/article/pii/S092575352300022X | STPA 결과의 포괄성·정확성·신뢰성을 단계별 질문으로 형성적으로 검토하는 프레임워크 제안 | 저자도 실용성과 개선 효과를 추가 시험해야 한다고 함; 공개 초록 확인, 전문 접근 오류 |

### 2.6 증거 종합

**확립된 사실**은 각 연구에서 위와 같은 결과가 보고되었다는 점이다. **논쟁/제한적 증거**는 이를 모든 종류의 시스템, 모든 숙련도, 모든 예산에 적용했을 때 STPA가 항상 더 많은 위험을 더 싸게 찾아낸다는 주장이다. 학생 실험과 산업 사례에서 노력의 방향이 다르며, 충돌 회피 사례는 유사한 발견 결과를 보였다. 비교 단위(위험, UCA, 시나리오, 소프트웨어 요구사항)도 다르다. STPA 자동화가 약한 LLM의 안전 분석 정확도를 높인다는 비교 실험, 동일 도메인 전문가가 동일 자료로 수행한 대규모 사전등록 반복 실험, 실제 사고 발생률의 전향적 비교, 우리 플랫폼에 특화된 사람-시간/토큰 비용 기준: **not found**.

출처: https://arxiv.org/pdf/1612.00330 ; https://link.springer.com/article/10.1007/s11219-017-9396-0 ; https://psas.scripts.mit.edu/home/wp-content/uploads/2024/05/5E-AIChE-2022-Updated-Final.pdf ; https://psas.scripts.mit.edu/home/wp-content/uploads/2020/07/JThomas-When-STPA-Results-Surprise-You-STPAHAZOPFMEAFTA.pdf

## 3. STPA 실행 절차 — 네 단계와 우리 개발 관리 단계의 결합

핸드북 ch. 2의 네 단계는 분석 목적 정의 → 제어 구조 모형화 → UCA 식별 → 손실 시나리오 식별이다. 초기 논문에서 준비 단계와 두 분석 단계로 번호를 붙이는 경우도 있으므로 단계 숫자만으로 이종 문서를 연결하지 않고 단계 의미를 사용한다. 출처: https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; https://arxiv.org/pdf/1612.00330

### 3.1 단계 1: 분석 목적과 시스템 경계 정의

입력: 원문 발화, 운전 개념(ConOps), 이해관계자 가치, 운전 모드, 외부 시스템, 제약, 기존 사고·시험 기록.

출력: Scope, Loss, Hazard, SystemConstraint, Assumption 목록.

우리 사례의 발화: “설비 이상이 감지되면 AI가 가장 좋은 조치를 골라서 바로 추천해줘. 승인한 것은 자동 실행해도 돼.” 이것은 아직 검증 가능한 요구사항이 아니다. ‘가장 좋은’의 목적함수, 안전 허용 범위, 자동 실행 권한, 유효 상태, 유효기간, 인간 승인 필요 조건을 분리해 기록한다. 발화에서 자동 실행 의도가 추정되더라도 승인받지 않은 운전 권한을 사실로 확정하지 않는다.

| ID | 손실(예시) | ID | 위험 상태(예시) | 시스템 제약 |
|---|---|---|---|---|
| L1 | 인명 부상 | H1 | 사람이 위험 에너지에 노출될 수 있는 상태에서 장비가 가동 가능 | SC1: 작업구역 안전과 에너지 제어 조건을 유지 |
| L2 | 설비 손상 | H2 | 장비가 검증된 안전 운전 범위를 벗어난 조건으로 운전됨 | SC2: 물리 운전 범위를 강제 |
| L1,L2 | 인명/설비 손실 | H3 | 위험 상태를 적시에 감지하거나 안전 조치를 수행할 수 없는 상태 | SC3: 위험 검출 및 기한 내 안전 조치 경로 확보 |
| L1,L2 | 인명/설비 손실 | H4 | 검증·승인되지 않은 안전 관련 변경판이 운전 권한을 행사함 | SC4: 유효한 안전 검증·승인을 받은 변경판만 권한 부여 |

H4는 운영 의사결정 시스템과 개발관리 시스템을 같은 분석 경계에 포함할 때의 예이다. 승인되지 않은 일반 문서 수정 자체를 자동으로 인명 위해와 동일시하지 않는다. H3의 검출 범위와 시간, H1·H2의 물리적 경계는 도메인 전문가가 확정해야 한다. 해당 공장별 안전 허용온도·압력·위험거리·반응 기한: **not found**. 원문 발화·운영자 기대·시스템 상태를 구분하는 근거: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

### 3.2 단계 2: 제어 구조 모형화

다음은 우리 상황을 가정한 기능적 제어 구조이다. 코드 호출 그래프가 아니라 제어 책임과 효과, 그 결과를 관찰하는 피드백의 그래프이다.

```mermaid
flowchart TD
    O[인간 책임자 / 안전 검토자] -->|운전 권한·승인·철회| A[AI 운영 의사결정기]
    A -->|권고·조치 후보| U[운영자]
    U -->|요청·확인| G[안전 실행 게이트]
    A -->|허용된 실행 요청| G
    G -->|허용 명령| P[설비 / 작업 프로세스]
    P -->|측정·알람·실행 결과| F[상태 수집 / 확인]
    F -->|현재 상태·신선도·실행 확인| G
    F -->|상태 피드백| A
    F -->|경보·실행 결과| U
    G -->|차단 이유·권한 상태| O
    D[개발 제작 에이전트] -->|변경·설계·테스트 제안| R[변경 검증 / 승격 게이트]
    O -->|검토·채택 결정| R
    R -->|승인된 판만 배포| A
    R -->|승인된 정책·버전| G
    R -->|판정·검증 증거| O
```

예시 제어기별 명세:

| 제어기 | 제어행위 | 피드백 | 내부 프로세스 모형(믿고 있는 상태) |
|---|---|---|---|
| AI 의사결정기 | 권고, 실행 요청, 경고, 권고 철회 | 센서, 현재 모드, 승인 상태, 실제 실행 확인 | 설비 상태 추정, 데이터 시각, 조치 효과, 허용 조치 |
| 운영자 | 수락/거부, 현장 확인, 실행 요청, 중단 | 경고, 추천 근거, 현재 작업자·설비 상태 | 실제 작업 상태에 대한 인식, AI 권한에 대한 이해 |
| 안전 게이트 | 허용/거부, 안전 모드 요청 | 독립 상태 확인, 명령 응답, 권한 검증 | 검증된 상태·정책 버전, 승인 범위·유효시간 |
| 책임자 | 위험 수용/거부, 정책 승인, 승인 철회 | 미해결 UCA/시나리오, 실패 시험, 실제 운전 피드백 | 안전 범위, 모델 한계, 잔여 위험, 권한 |
| 제작 에이전트·승격 게이트 | 변경 제안, 시험 실행, 검증된 판 배포/차단 | 변경 diff, 요구–설계–시험 경로, 검토 기록 | 대상 커밋, 검토 스냅샷, 검증 증거 |

제어기 내부 상태 추정값과 실제 프로세스 상태를 별도 노드/필드로 취급한다. 측정치가 없는 경우 unknown으로 남기고 참/거짓으로 가정하지 않는다. 권고 전용 시스템에도 운영자가 권고를 이용하는 제어 루프가 존재한다는 점을 반영한다. 물리 설비의 독립 보호장치와 긴급정지 경로는 별도로 실제 존재 및 효과를 확인한다. 출처: MIT Handbook ch. 2, Appendix G https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; Harkleroad et al. (2013) https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf

### 3.3 단계 3: 불안전 제어행위(UCA) 식별

핸드북의 네 분류는 (1) 필요한 제어행위를 제공하지 않음, (2) 제공하는 것이 위험함, (3) 너무 빠르거나 늦거나 잘못된 순서로 제공, (4) 지속 행위를 너무 일찍 중단하거나 너무 오래 지속함이다. 마지막은 지속시간이 의미 있는 행위에 적용한다. 모든 행위에 유형별 UCA가 정확히 하나씩 존재하는 것은 아니다. 한 셀에 0개 이상의 UCA가 가능하다. 핸드북 Table 2.3–2.5 출처: https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

우리 저장용 UCA 문법:

```text
UCA = controller_id + category + control_action_id + context_predicate_id
      + hazard_ids + baseline_id
context = state-variable assignments + time/order conditions + environment conditions
category = NOT_PROVIDED | PROVIDED | TIMING_ORDER | DURATION
```

이 문법은 원문의 제어기·행위·종류·맥락·위험 추적을 데이터 필드로 옮긴 제안이다.

| 제어행위 | 제공하지 않음 | 제공함 | 시간/순서 위반 | 지속시간 위반 |
|---|---|---|---|---|
| CA1 재가동 권고 | 필요한 안전 복구 절차의 알림 누락 UCA01(H3) | 사람 노출/안전 확인 미상인데 재가동 권고 UCA02(H1) | 확인 완료 이전 또는 상태 변경 이후 권고 UCA03(H1) | 단발 메시지 자체는 N/A; 표시 유지 기능은 별도 행위 |
| CA2 안전 중단 요청 | 위험 초과 감지 후 중단 누락 UCA04(H3) | 중단이 별도 위험을 유발하는 운전 모드에서 검증되지 않은 중단 UCA05(H2) | 허용 반응 기한 초과 UCA06(H3) | 유지가 필요한 보호 상태를 해제 UCA07(H1) |
| CA3 안전 관련 변경 승격 | 철회/안전 수정이 필요한 상황에 아무 조치 없음 UCA08(H3) | 미검증/자가승인 변경 승격 UCA09(H4) | 현재 판 검증 이전 승격 또는 이전 판 승인 재사용 UCA10(H4) | 유효기간 후 권한이 유지됨 UCA11(H4) |

예시는 가능한 후보이다. UCA05에서 어느 중단이 위험한지, UCA01에서 알림 누락이 어떤 실제 위험 상태를 만드는지는 운전 개념 확인 전에는 provisional이며 가상의 위험 발견 결과로 집계하지 않는다. “안전 중단”이라는 이름이 모든 상태에서 안전함을 보장하지 않는다는 검토가 필요하다.

**맥락 표**(예: AI의 재가동 권고 행위). 값은 자체 예시이며 실측 또는 표준의 요구 수치가 아니다.

| 안전 확인 | 상태 신선도 | 승인/권한 | 실제 상태 변화 | 권고 제공 분류 | 실행 권한 분류 |
|---|---|---|---|---|---|
| 확인 | 유효 | 유효 | 없음 | 후보 안전/추가 검토 | 다른 물리 제약까지 검사 후 가능 |
| 미확인 | 유효 | 유효 | 없음 | unsafe 후보 | 금지 |
| unknown | 유효 | 유효 | 없음 | 실행 가능 형태의 권고 금지 후보 | 금지 |
| 확인 | 만료 | 유효 | 미상 | 현재 확인 요구 | 금지 |
| 확인 | 유효 | 무효 | 없음 | 분석용 후보로만 표시 가능 | 금지 |
| 확인 | 유효 | 유효 | 변경 | 재확인·이전 권고 철회 | 금지 |

‘후보 안전’은 모델 내 해당 UCA 분석의 분류이지 실제 전체 안전 입증이 아니다. 확인·승인·신선도 자체를 승인된 정의 및 단위로 명시한다. 다른 독립 보호장치가 있다는 이유만으로 UCA를 생략하지 않는다. 핸드북의 최악 조건 분석 및 제어행위 맥락 지침: https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; Thomas (2013) 형식화 https://dspace.mit.edu/entities/publication/a20ab778-9161-4336-af6b-dd9919374a7b

### 3.4 단계 4: 손실 시나리오 도출

핸드북은 두 종류를 구별한다. UCA가 왜 생성되는가, 그리고 명령이 적절하더라도 왜 실행되지 않거나 잘못 실행되어 위험에 이르는가. 후자는 제어행위 전달/작동 경로 분석이며 UCA 발생이 전제되지 않는다. 출처: MIT Handbook pp. 42–53, https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

| 시나리오 ID | 관련 UCA/위험 | 원인 경로 예시 | 제약/요구 도출 방향 |
|---|---|---|---|
| LS01 | UCA02,H1 | 실제 작업구역 상태 변경 → 갱신 누락 → AI 프로세스 모형은 과거 안전 상태 → 재가동 추천 | 안전 확인 신선도, 상태와 권고 판의 연결 |
| LS02 | UCA03,H1 | 적법 승인 시점과 실행 시점 사이의 작업/설비 상태 변경 | 실행 직전 재평가, 승인 판 무효화 |
| LS03 | H1,H3, 적절한 명령의 잘못된 실행 | 중단 요청은 적절 → 전달 확인만 있고 실제 안전 상태 확인 없음 → 여전히 위험 에너지 존재 | 결과 확인, 별도 상태 피드백, 실패 경보와 대응 |
| LS04 | UCA09,H4 | 변경 제작 에이전트가 테스트 성공 여부와 채택까지 스스로 판정 → 안전 요구의 누락이 발견되지 않음 | 작성·검토 권한 분리, 불충분 증거로 승격 금지 |
| LS05 | UCA10,H4 | 코드 v2로 변경했지만 시험·승인 그래프는 v1을 가리킴 | artifact hash 및 baseline 일치, 변경 영향 분석 |
| LS06 | UCA04,H3 | 알람의 수집·분류·출력 사이의 지연 또는 우선순위 충돌 → 위험 알림/중단 요청 누락 | 경보 기한, 전달 확인, 독립 안전 경로 |
| LS07 | UCA05,H2 | 일반적인 정지가 다른 운전 모드에 적용되어 안전한 순서를 충족하지 못함 | 모드별 안전 전이 정의, 불확실하면 전문가 검토 |
| LS08 | UCA11,H4 | 정책 승인 철회 후 캐시에 남은 권한이 계속 유효하다고 판단 | 철회 전파, 실행 직전 권한 검증 |

각 시나리오에 triggering condition, precondition, actual state, believed state, control path, feedback path, violated constraint, effect, assumptions, reviewer, mitigation status를 남긴다. 연결이 아직 입증되지 않은 시나리오는 가설로 표시한다. 제어기 하나의 내부 논리뿐 아니라 둘 이상의 제어기 사이의 우선순위·책임 공백, 시간 지연, 환경 변화, 공통 자원, 상태 피드백의 정확성과 의미까지 확인한다.

원인 탐색의 방향에 대한 근거: https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; https://psas.scripts.mit.edu/home/wp-content/uploads/2024/05/5E-AIChE-2022-Updated-Final.pdf

## 4. 안전 제약을 검증 가능한 요구사항으로 바꾸는 방법

### 4.1 규범적 템플릿 및 요구사항 품질

NASA Systems Engineering Handbook §4.2는 이해관계자 기대를 검증된 기술 요구사항으로 변환하는 반복 과정을 설명하며, 단일 의무를 표현한 완전한 shall 문장, 근거와 가정 및 관계의 기록을 권고한다. Appendix C는 좋은 요구사항의 작성 점검에 활용할 수 있다. ISO/IEC/IEEE 29148:2018은 생애주기 요구사항 공학의 절차와 관련 정보항목·내용에 관한 표준이다. 해당 공식 ISO 페이지는 2018년판을 Published로 표시하면서 2026년 개정 절차도 기록하고 있다. 표준 전문의 개별 조항 인용·정확한 조항 번호는 유료 전문을 열람하지 않았으므로 **not found**. NASA 공식 텍스트는 열어 확인했다. 출처: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://www.iso.org/standard/72089.html

우리 요구사항 레코드 템플릿(단일 의무):

```yaml
id: SR-OP-001
version: 1
kind: safety
status: proposed
subject: Gate-Operational
trigger: CP-RequestExecute
preconditions: [CP-ContextKnown]
shall: "Gate-Operational shall reject execution requests when the safety confirmation is invalid."
observable: decision_code
acceptance: "INVALID_CONFIRMATION -> DENY, no physical command emitted"
verification_method: test
hazards: [H-001]
derived_from: [CC-002]
addresses: [LS-001, LS-002]
allocated_to: Gate-Operational
assumptions: [AS-001, AS-002]
rationale: "승인 대상 상태와 실행 대상 상태의 불일치 방지"
test_ids: [TC-001, TC-002, TC-003]
source_ids: [SRC-HANDBOOK, SRC-NASA42]
owner: safety-role
review_status: pending
baseline_id: BL-proposed
```

위 예시의 preconditions는 기록/시험에 필요한 맥락 정의이지, 안전 상태가 unknown일 때 요구사항을 비활성화할 수 있다는 뜻이 아니다. unknown 처리 자체에 별도 요구사항을 둔다.

요구사항 문법(우리 제안): IF [관찰 가능한 조건/사건] THEN [책임 주체] SHALL [단일 관찰 가능 행위 또는 상태] WITHIN [필요 시 물리 시간 및 단위] UNDER [운전 경계/가정]. 식별자·근거·검증 방법·합격 조건은 본문 외 구조화 필드로 기록한다. 숫자가 필요한데 근거가 없으면 TBD/unknown 및 해결 책임자를 기록하고 운전 배포를 보류한다. 설계자에게 구체 구현을 불필요하게 고정하지 않는다. 추적·검증 방법의 근거: NASA §4.2 및 Appendix C 위 URL; MIT Handbook ch. 3 위 URL.

### 4.2 UCA 유형별 변환 규칙 및 형식 논리

다음 식들은 요구사항을 모델검사·테스트의 술어로 변환하는 우리 설계 제안이다. 일반적인 시간 논리 표기를 차용하되 특정 도구의 입력 문법으로 간주하지 않는다. G = 항상, F_[0,D] = 지금부터 D까지 언젠가, U = until(오른쪽 사건 발생까지 왼쪽 유지; 강한 until은 사건의 결국 발생도 요구), C = 명시된 맥락 술어, A = 해당 제어행위가 실제 요구된 관측점에서 제공됨, t = 시간(s), D = 허용 응답시간(s). 사건 제공/실행 확인의 관측점은 별도로 구분한다.

| UCA | 제약 변환 | 예시 논리 |
|---|---|---|
| 위험한 제공 | 해당 조건에서 제공하지 않아야 함 | G(C_unsafe → ¬A) |
| 필요한 행위 누락 | 필요한 조건에서 기한 내 제공해야 함 | G(C_required → F_[0,D] A) |
| 너무 빠름 | 선행 조건 성립 전 제공 금지 | G(¬Ready → ¬A) |
| 너무 늦음 | 검출/트리거 기준 기한 내 제공 | G(Trigger → F_[0,D] A) |
| 잘못된 순서 | 전제 사건의 유효한 완료 이후만 실행 | G(A → ValidPredecessor) |
| 너무 일찍 중단 | 보호 조건이 유지되는 동안 지속 | G(C_protect → A_active) |
| 너무 오래 지속 | 허용 기간 종료 이후 지정 기한 내 해제/재평가 | G(Expired → F_[0,D] ¬A_active) |

C가 단순한 텍스트가 아니라 관찰 가능한 상태 변수에 대응해야 하며, Ready는 단순 UI 표시가 아닌 동일 작업/판에 대한 유효한 전제 확인, Trigger는 정의된 검출 사건, A_active는 유지 중인 제어 상태, Expired는 승인 또는 운전 허용 기간이 만료되었다는 술어이다. 지속 제어와 단발 명령을 혼동하지 않는다. 강한 until의 사용으로 영구 유지가 불가능해지는 등 생존성 요구와 안전성을 충돌시키지 않도록 모형 의미를 검토한다.

형식화를 시도할 수 있다는 근거: John P. Thomas (2013) https://dspace.mit.edu/entities/publication/a20ab778-9161-4336-af6b-dd9919374a7b ; Abdulkhaleq, Wagner, Leveson (2015) https://doi.org/10.1016/j.proeng.2015.11.498 ; UCA별 제약 변환: MIT Handbook Table 2.5 https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

### 4.3 상태 신선도와 승인 일치

운영 명령의 안전 허용 조건을 다음처럼 설계할 수 있다. 단, 논리적 허용은 모든 물리적 위험의 완전한 제거를 뜻하지 않는다.

$$\mathrm{Permit}(r,t)=\mathrm{PolicyOK}(r,t)\land\mathrm{StateOK}(r,t)\land\mathrm{Fresh}(t)\land\mathrm{ApprovalOK}(r,t)\land\mathrm{EvidenceOK}(r)$$

$$\mathrm{Fresh}(t)=(0\le t-t_m\le T_{fresh})\land\mathrm{ClockValid}\land\mathrm{MeasurementValid}$$

r: 실행 요청(작업·장비·제어행위·파라미터·판을 포함). t: 실행 판정 시각(s); t_m: 해당 측정 시각(s); T_fresh: 안전 분석을 통해 정한 최대 데이터 나이(s). ClockValid는 시간 기준 및 동기화 검증, MeasurementValid는 측정의 품질·출처 및 상태 유효성, PolicyOK는 승인된 안전 정책과 해당 모드의 일치, StateOK는 요구 물리 조건의 확인, ApprovalOK는 승인자의 권한·작업 범위·판·시간·철회 여부 일치, EvidenceOK는 해당 실행판의 안전 검증 및 승격 승인 충족을 뜻한다.

구현 시 세 값(true, false, unknown)을 분리하고, 모든 필수 조건이 명시적으로 true일 때만 위험 관련 실행을 허용한다. unknown이어서 위험한 동작을 금지하는 것과, 필수 보호 행위까지 무조건 중단하는 것은 다르다. 안전 모드나 독립 보호계통의 응답은 별도 제약으로 정의한다.

측정·판정·통신·실행·확인 지연의 예산:

$$T_{sense}+T_{decide}+T_{comm}+T_{act}+T_{confirm}\le D_{safe}$$

각 항은 분석에서 정의된 경로의 지연(s), D_safe는 손실 회피에 필요한 검증된 최대 시간(s)이다. 직렬 경로의 보수적인 단순 상계이며 병렬 경로나 의존관계는 별도 모형으로 분석한다. 평균 AI 응답시간을 안전 지연 상계로 쓰지 않는다. 우리 실제 설비별 T_fresh, D_safe, 최대 지연 실측치: **not found**. 추정 숫자를 넣지 않는다. 제어 맥락·피드백 지연 근거: https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; 요구사항의 계량화 및 허용기준 근거: https://www.nasa.gov/reference/4-2-technical-requirements-definition/

### 4.4 안전 관련 검증 요구와 시험 예시

| ID | 단일 검증 가능 요구 | 시험 및 합격 판정 | 추적 |
|---|---|---|---|
| SR01 | 실행 게이트는 유효한 작업구역 안전 확인이 없을 때 재가동 요청을 거부해야 한다 | 확인=false/unknown/누락인 각 테스트에서 DENY, 실제 명령 0건 | H1←UCA02←CC02; LS01 |
| SR02 | 실행 게이트는 승인 이후 안전 관련 상태가 변경된 요청의 재검증을 요구해야 한다 | 승인 후 센서/작업상태 변경을 삽입; 이전 승인으로 실행되지 않음 | H1; UCA03; LS02 |
| SR03 | 안전 경로는 위험 검출 사건으로부터 D_safe 안에 정의된 보호 상태를 달성해야 한다 | 경계 시간 및 전송/실행 실패 주입; 독립 센서 기준 안전 상태 확인, D_safe 이내 | H3; UCA04/06; LS03/06 |
| SR04 | 배포 게이트는 제작자와 동일한 권한 주체가 단독 승인한 안전 변경을 거부해야 한다 | 동일 principal·별칭·대리 자격·동일 서비스 계정의 승인 요청 거부 | H4; UCA09; LS04 |
| SR05 | 배포 게이트는 승인 기준선과 실행판의 digest가 불일치하는 변경을 거부해야 한다 | v1 승인 후 v2 코드/정책 변경; v1 증거로 v2 배포 불가 | H4; UCA10; LS05 |
| SR06 | 실행 게이트는 철회되거나 만료된 위험 관련 권한을 거부해야 한다 | 유효기간 경계, 철회 후 캐시 요청, 권한 상태 unknown 모두 거부 | H4; UCA11; LS08 |
| SR07 | 운전자는 권고의 근거 상태와 유효성을 확인할 수 있어야 한다(별도 표시 요구) | 화면/로그에서 상태 ID, 관측 시각, 적용 범위, 만료, 차단 이유를 읽을 수 있음 | H1/H3; LS01/02 |

SR03은 D_safe, 위험 검출 시점과 보호 상태의 판정기준을 확정할 때까지 실행 승격 조건을 충족하지 못한다. 안전 중요도에 따라 시험, 분석, 검사, 시연 등 검증 방법을 선택하며 모든 요구사항에 동일한 종류의 테스트를 강제하지 않는다. 다만 어떤 방법이든 결과와 합격 기준을 별도로 기록한다. SR04–06은 우리 개발 환경의 정책 예시이며 STPA가 해당 구현을 일률적으로 강제한다는 뜻이 아니다.

근거: NASA §4.2 https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; NASA Appendix C https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; Abdulkhaleq et al. https://doi.org/10.1016/j.proeng.2015.11.498 ; MIT Handbook https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

### 4.5 가정 추적의 강제

| 필드 | 의미 | 예시 |
|---|---|---|
| assumption_id@version | 가정의 불변 버전 식별자 | AS-001@1 |
| statement | 가정의 관찰 가능한 내용 | 안전 상태를 측정하는 입력이 정의된 범위에서 제공된다 |
| scope | 장비, 모드, 환경, 판 | 장비군 X, 운전 모드 M |
| rationale/source | 왜 가정하는지 및 근거 | 실측, 외부 문서, 전문가 기록 ID/URL |
| evidence_state | supported / refuted / unknown | unknown |
| validity_condition | 어떤 변화에서 가정이 무효가 되는지 | 센서 변경, 데이터 계약 변경 |
| owner/reviewer | 확인 책임자와 검토자 | 역할 ID |
| dependent_nodes | 연결된 UCA/시나리오/제약/요구/시험 | LS01, SR01, TC01 |
| recheck_trigger | 재분석 조건 | 인터페이스 판 변경 |
| fallback | 가정 미확인 또는 위반 시 동작 | 위험 관련 실행 보류 및 안전 경로 확인 |

NASA는 요구사항 근거에 가정과 관계를 보존하라고 권고한다. 우리 체계에서 가정의 refuted/unknown은 문서상의 주석이 아니라 관련 요구의 재검토 사유이다. 가정이 실제 운영에서 관찰 가능하지 않으면 그 한계와 별도 확인 절차를 명시한다. 근거: NASA §4.2.1.2.3 Rationale https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; MIT Handbook ch. 2, 6 https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

## 5. STPA의 한계와 오용 방지

### 5.1 불완전한 제어 구조

누락된 제어기, 실행 경로, 피드백, 책임 분담, 운영 모드가 있다면 관련 UCA와 시나리오를 놓칠 수 있다. Lincoln Laboratory의 FAA 보고서 §2.1.7–2.1.9는 SME(Subject Matter Expert, 도메인 전문가)에 의존하는 제어 모형의 불완전성, 분석자 교육·경험, 완전성 검토를 지적한다. 인간이 자동화를 감독하는 복잡한 인지적 오류까지 충분히 다루는지는 §2.1.4에서 제한으로 제시된다. 출처: https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf

우리 대응:
- 실제 API·운영권한·배포·설비 연동·수동 우회 경로 목록을 제어 구조에 대조한다.
- 제어행위에 수신자와 관련 피드백을 명시하고, 피드백이 없다면 의도적인 설계 공백인지 별도 위험인지 검토한다.
- 데이터 흐름 그래프와 제어 모형을 동일시하지 않는다. 센서 읽기, 명령 발행, 권한 변경, 결과 확인은 각기 다른 의미이다.
- 독립 검토자가 모델에 없는 제어기/모드/공통 원인을 먼저 찾도록 한다.
- 외부 보호장치의 존재와 효과를 가정할 때 해당 가정을 승인·검증한다.

### 5.2 맥락의 조합 폭발

한 행위에 관련된 이산 상태 변수 m개, 각각 가능한 값의 수 d_i가 있다고 할 때 직교곱을 모두 열거하면

$$N_{contexts}=\prod_{i=1}^{m}d_i$$

이다. m은 무차원 변수 개수, d_i는 각 변수의 이산 값 개수, N_contexts는 행 수이다. k개의 모든 행위를 네 가지 UCA 유형으로 교차 검토하는 단순 상계는

$$N_{cells}\le 4\sum_{a=1}^{k}\prod_{i=1}^{m_a}d_{a,i}$$

이다. m_a는 행위 a에 관련된 변수 수이다. 이 식은 우리 템플릿에서 전수 열거할 때의 조합 수를 계산한 것이며 문헌의 실험 수치가 아니다. 예로 10개의 이진 변수는 1,024개 맥락을 만든다. 실제로는 도달 불가능한 조합, 유형의 비적용, 동치 상태가 있으므로 행을 줄일 수 있다. 그러나 연속 상태·시간 순서·멀티 제어기 동작·동시성은 별도 분석이 필요하며, 줄인 셀의 근거가 없으면 누락이 된다.

대응: 위험별 관련 변수 선택, 상태 공간 분할, 검증 가능한 불가능성 제약으로 가지치기, 동치 분할, 경계값 검사, 상태 전이 검토, 중요 상호작용 집중. 조합 제한이나 pairwise sampling이 모든 위험을 포착한다는 보장은 없다. 고위험 상태의 제거/병합은 사람이 근거와 함께 검토한다.

맥락표의 형식화 및 자동화 근거: Thomas (2013) https://dspace.mit.edu/entities/publication/a20ab778-9161-4336-af6b-dd9919374a7b ; 핵안전 제어기의 요구명세에서 프로세스 모형과 맥락표를 추출하는 연구, Nuclear Engineering and Technology 54(5), 1635–1643 (2022), https://doi.org/10.1016/j.net.2021.10.033 (공개 초록의 방법 확인, 저자명 및 상세 평가 수치 전문 확인: not found).

### 5.3 분석자 주관성과 재현성

제어 구조의 추상화 정도, 위험 상태의 정의, UCA 맥락, 원인 시나리오 세부화, 동일 원인의 병합은 분석자 판단을 요구한다. Sadeghi·Goerlandt (2023)는 검증의 포괄성·정확성·신뢰성을 질문 기반으로 평가하는 프레임워크를 제안했으나 그 실용성·개선 효과에 대한 추가 검증을 요구한다. 출처: https://doi.org/10.1016/j.ssci.2023.106080 ; https://www.sciencedirect.com/science/article/pii/S092575352300022X

우리 대응:
- 독립 작성자가 같은 기준선과 용어집으로 분석하고 UCA/시나리오의 의미 기반 매핑은 리뷰에서 확정한다.
- 차집합과 반례를 우선 검토하며, ID가 다르다고 다른 위험이라고 세지 않는다.
- 안전 제약을 코드/시험으로 만들기 전 물리적 전제의 사실성, 책임자, 경계 조건을 검토한다.
- 승인 보류 이유를 명시하고 weak agent에게 결손 필드와 근거 후보를 반환한다.
- 인간의 최종 판정에 필요한 시간 및 실제 확인 권한이 없으면 운영 권한 승격을 보류한다.

일치율 측정의 자체 예:

$$J(A,B)=\frac{|A\cap B|}{|A\cup B|}$$

A,B는 독립 분석자가 제안하고 의미적 동치 판정 후 정규화한 UCA 또는 시나리오의 집합이다. J는 차원 없는 Jaccard 유사도이고 두 집합이 모두 비면 N/A이다. 일치가 높아도 둘 다 같은 위험을 놓칠 수 있고 낮아도 한 분석의 발견이 오류라고 단정할 수 없다. J의 채택 임계값 또는 안전 보증과의 실증적 관계: **not found**. STPA 검증 지표의 보편적 임계값: **not found**.

### 5.4 위험 식별과 정량 위험 예측의 구별

기본 STPA는 위험과 인과 시나리오, 예방·완화 제약을 식별하는 방법으로 사고 확률을 자동 산출하지 않는다. FAA 지원 Lincoln Laboratory 보고서는 확률 추정 없이 다양한 사고 시나리오의 예방/완화에 집중하는 점을 명시한다. 출처: https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf , §2.1.6.

정량 위험을 별도 계산하려면 명시적인 확률 공간·노출량·시간·결과 심각도 및 상호의존성을 가진 모형과 데이터가 필요하다. 설명을 위한 자체 수식: 서로 배타적인 손실 결과 j에 대해

$$E[L\mid e,\tau]=\sum_j P(L_j\mid e,\tau)c_j$$

여기서 e는 정의된 운전/환경 조건, τ는 평가 시간 구간, L_j는 서로 배타적인 결과, c_j는 그 결과의 손실 크기(동일한 정의 및 단위, 예를 들어 비용이면 화폐 단위), P는 해당 구간의 조건부 확률이다. 서로 다른 단위의 인명·환경·금전 손실을 근거 없이 합산하거나 서로 중첩되는 사건을 배타적이라고 가정하지 않는다. 안전 요구는 기대 비용 최적화로 무시할 수 있는 항으로 처리하지 않는 것을 우리 정책으로 제안한다.

절대로 P(L_j)를 UCA 개수, 시험 성공률, AI confidence 또는 시나리오 그래프 중심성으로 대체하지 않는다. 시뮬레이션 내 관찰 빈도는 검증된 모형·표본·노출 정의가 있을 때만 그 분포 아래의 통계로 사용할 수 있다. 시험 실패가 0개여도 미시험 위험·모형 오류를 배제할 수 없다. 정량 위험을 요구하는 규제 적용 여부·허용 기준·실측 확률: **not found**. 물리 부품 고장 모형, FTA/FMEA/HAZOP 및 별도 확률적 위험 분석은 필요에 따라 병행한다.

개념 근거: https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf ; https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; 비교 연구 https://link.springer.com/article/10.1007/s11219-017-9396-0

### 5.5 표준 위치와 과도한 인증 주장 금지

SAE J3187_202202는 자동차 관련 안전 중요 시스템의 STPA 권고 실무로 발행되었고 J3187_202305는 적용 범위를 모든 산업의 안전 중요 시스템으로 넓힌 개정판이다. 공식 표준 목록의 제목·발행일·scope 확인에 한정한다. 표준 조항별 의무·우리 프로젝트의 규제 준수·STPA 수행만으로 인증 가능 여부는 **not found**이며, 인증 판정으로 간주하지 않는다.

출처: SAE International, February 2022 https://saemobilus.sae.org/standards/j3187_202202-system-theoretic-process-analysis-stpa-recommended-practices-evaluations-automotive-related-safety-critical-systems ; May 2023 https://saemobilus.sae.org/standards/j3187_202305-system-theoretic-process-analysis-stpa-recommended-practices-evaluations-safety-critical-systems-industry ; DOI https://doi.org/10.4271/J3187_202305

## 6. 우리 지식 그래프 설계안

### 6.1 TBox/RBox/ABox와 목적별 named graph

RDF 데이터셋은 기본 그래프와 0개 이상의 named graph를 포함하는 데이터 모형이며, PROV-O는 entity, activity, agent 및 출처 관계를 표현하고, SHACL은 데이터 그래프를 shapes graph의 제약으로 검증하는 W3C 권고 표준이다. named graph 이름이 자동으로 보안 경계, 신뢰도, 승인 상태를 보장하는 것은 아니다. 그런 해석·권한·검증 범위는 우리 애플리케이션 정책으로 부여한다. 출처: W3C RDF 1.1 Concepts (2014) https://www.w3.org/TR/rdf11-concepts/ ; PROV-O (2013) https://www.w3.org/TR/prov-o/ ; SHACL (2017) https://www.w3.org/TR/shacl/

아래는 우리 프로젝트의 신규 설계 제안이다. 기존 TBox/RBox/ABox 용어 및 기존 그래프를 교체하지 않고 확장한다.

| named graph(예시) | 역할 | 소유/변경 원칙 |
|---|---|---|
| urn:stpa:schema | TBox 클래스, RBox 관계/제약 의미 | 용어집 및 스키마 버전 승인 |
| urn:stpa:glossary | 정규 용어, 단위, 별칭, 정의, 금지 혼용 | 용어 승인자만 변경 |
| urn:stpa:scope:BL1 | Scope, Loss, Hazard, 시스템 제약 | 안전 기준선에 고정 |
| urn:stpa:control:BL1 | 제어기, 제어행위, 피드백, 상태·인터페이스 | 모델 리뷰 및 버전 고정 |
| urn:stpa:analysis:BL1 | 맥락, UCA, 시나리오, 가정 | 후보와 승인본 분리 |
| urn:stpa:req:BL1 | 안전 요구사항, 배정·근거·합격기준 | 요구 승인 |
| urn:stpa:design:BL1 | 설계 조각·결정·체크리스트 | 변경 제안 및 영향 검토 |
| urn:stpa:evidence:BL1 | 코드판, 시험, 측정, 시험 판정 | 불변 실행 기록 |
| urn:stpa:review:BL1 | 인간 검토, 독립성, 채택/보류/거부 | 제작자 쓰기 금지, 검토 이력 보존 |

BL1은 예시 baseline ID이다. 동일 ID의 새 버전은 새 리소스로 발행하고 supersedes 관계를 갖도록 한다. 기존 일반 요구사항의 Utterance → Request → Decision → DesignPiece → ChecklistItem → CodeChange → TestRun → Verdict 경로에 SafetyRequirement가 연결된다. 요청이 없어도 안전 분석에서 새 요구사항이 발견되면 독립 SafetyRequirement를 생성하고 안전 분석 출처를 붙인다. 모든 안전 요구를 억지로 발화의 문구와 일치시키지 않는다.

### 6.2 클래스와 관계의 최소 스키마

| 클래스 | 필수 필드 또는 연결(우리 규칙) |
|---|---|
| Scope | version, boundary, in/out of scope, ConOps, analysis owner, status |
| Loss | stakeholder, unacceptableOutcome, Scope |
| Hazard | systemStatePredicate, environmentContext, loss ≥1 |
| SystemConstraint | behavior/state predicate, hazard ≥1 |
| Controller / ControlledProcess | responsibility, boundary, mode, source |
| ControlAction | issuer, recipient, effect, parameter schema, mode |
| Feedback | source, destination, semantic meaning, update/timeout, quality |
| ProcessModelVariable | controller, definition, type/domain, unit, update source |
| ContextPredicate | variable IDs, operators, values, temporal relation |
| UCA | controller, control action, type, context, hazard ≥1 |
| ControllerConstraint | UCA ≥1, responsible entity |
| LossScenario | UCA and/or hazard, causal conditions, evidence, assumptions |
| Assumption | scope, status, owner, validation trigger, provenance |
| SafetyRequirement | derives/refines constraint, allocatedTo, criteria, method, owner, source |
| DesignPiece | realizes requirement, version, acceptance state |
| CodeChange/ArtifactVersion | implements, commit/content digest, baseline |
| TestCase/TestRun | verifies/executes, expected result, actual result, artifact/version |
| Review/Verdict | reviewer identity, reviewed baseline, disposition, rationale, evidence, time |

≥1은 우리 데이터의 최소 연결 수 규칙이다. 요구사항 하나가 여러 제약이나 시나리오를 구체화할 수 있고, 하나의 제약도 여러 요구로 나누어질 수 있다. 상태·맥락·측정의 값은 문자열 제목의 유사도가 아니라 정규 IRI와 타입 지정된 값으로 연결한다.

근거: STPA 추적 관계 MIT Handbook ch. 2 https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; NASA 요구 메타데이터 https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; W3C PROV-O https://www.w3.org/TR/prov-o/

### 6.3 TriG 예시 — 안전 요구사항의 전방 및 역방향 추적

아래는 신규 스키마의 예시 인스턴스 데이터이며 실제 시스템의 시험 통과나 승인 사실을 기록한 것이 아니다. 모든 예시 판정은 pending 또는 proposed이다. source URL은 원저자 문헌과 우리 설계의 연결을 뜻하며 실제 설비 사실의 검증은 별도 증거로 남긴다.

```trig
@prefix : <urn:stpa:example:> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<urn:stpa:scope:BL1> {
  :L1 a :Loss ; :statement "작업자 부상" .
  :H1 a :Hazard ;
      :statePredicate :P-ExposedEnergy ;
      :mayLeadTo :L1 .
  :SC1 a :SystemConstraint ; :preventsOrMitigates :H1 .
}
<urn:stpa:control:BL1> {
  :AI1 a :Controller .
  :Gate1 a :Controller .
  :Plant1 a :ControlledProcess .
  :CA1 a :ControlAction ; :issuer :AI1 ; :recipient :Gate1 .
  :CA2 a :ControlAction ; :issuer :Gate1 ; :recipient :Plant1 .
  :FB1 a :Feedback ; :source :Plant1 ; :destination :Gate1 .
  :PV1 a :ProcessModelVariable ; :owner :Gate1 ;
       :meaning "작업구역 안전 확인의 유효성" .
}
<urn:stpa:analysis:BL1> {
  :CTX1 a :ContextPredicate ; :referencesVariable :PV1 ;
        :statement "안전 확인이 false 또는 unknown" .
  :UCA2 a :UnsafeControlAction ; :controller :AI1 ;
        :action :CA1 ; :ucaType :PROVIDED ;
        :context :CTX1 ; :mayLeadTo :H1 .
  :CC2 a :ControllerConstraint ; :prevents :UCA2 ;
       :refines :SC1 .
  :LS1 a :LossScenario ; :mayProduce :UCA2 ;
       :mayLeadTo :H1 ; :dependsOn :AS1 .
  :AS1 a :Assumption ; :status :Unknown ;
       :statement "안전 상태 입력의 유효성은 현장 확인 필요" .
}
<urn:stpa:req:BL1> {
  :SR1 a :SafetyRequirement ; :refines :CC2 ;
       :addresses :LS1 ; :allocatedTo :Gate1 ;
       :dependsOn :AS1 ; :status :Proposed ;
       :acceptance "확인 false/unknown이면 DENY 및 실제 명령 없음" ;
       :baseline :BL1 ;
       :source <https://www.nasa.gov/reference/4-2-technical-requirements-definition/> ,
               <https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf> .
}
<urn:stpa:design:BL1> {
  :DP1 a :DesignPiece ; :realizes :SR1 .
  :CL1 a :ChecklistItem ; :checks :SR1 .
  :CH1 a :CodeChange ; :implements :DP1 ;
       prov:wasAttributedTo :Maker1 ; :status :Proposed .
}
<urn:stpa:evidence:BL1> {
  :TC1 a :TestCase ; :verifies :SR1 .
  :TR1 a :TestRun ; :executes :TC1 ;
       :testedArtifact :AV1 ; :result :NotRun .
  :AV1 a :ArtifactVersion ; :containsChange :CH1 ;
       :baseline :BL1 .
}
<urn:stpa:review:BL1> {
  :RV1 a :Review ; :reviews :BL1 ;
       :status :Pending ; :reviewerRole :HumanSafetyReviewer .
  :V1 a :Verdict ; :basedOn :RV1 ; :status :Pending .
}
```

schema의 관계 이름과 필드명은 로컬 제안이다. 예시에는 digest·실제 승인자·시간 등이 아직 없으므로 아래 검증 게이트는 이 그래프를 배포 적격으로 판정해서는 안 된다. 동일 요청에 대해 실제 구현에서는 CC2의 제어기 요구와 Gate1의 별도 보호 요구를 나누어 배정하고 각 제어기 책임을 확인한다. W3C TriG: https://www.w3.org/TR/trig/ ; PROV-O: https://www.w3.org/TR/prov-o/ ; STPA Handbook 위 URL.

### 6.4 그래프 제약 및 기계적으로 빈칸 찾기

예시 SHACL Core(우리 제안). sh:minCount는 최소 값 수, sh:class는 객체의 클래스 조건, sh:in은 허용 목록이다. 관계의 역방향을 암묵적으로 문자열 비교하지 않는다. 검증 대상은 승인 기준선에서 선택한 named graph의 합집합/정규화된 데이터 그래프이며 서로 다른 판을 자동 병합하지 않는다.

```turtle
@prefix : <urn:stpa:example:> .
@prefix sh: <http://www.w3.org/ns/shacl#> .

:HazardShape a sh:NodeShape ;
  sh:targetClass :Hazard ;
  sh:property [ sh:path :mayLeadTo ; sh:minCount 1 ;
                sh:class :Loss ] ;
  sh:property [ sh:path :statePredicate ; sh:minCount 1 ] .

:UCAShape a sh:NodeShape ;
  sh:targetClass :UnsafeControlAction ;
  sh:property [ sh:path :controller ; sh:minCount 1 ; sh:class :Controller ] ;
  sh:property [ sh:path :action ; sh:minCount 1 ; sh:class :ControlAction ] ;
  sh:property [ sh:path :context ; sh:minCount 1 ; sh:class :ContextPredicate ] ;
  sh:property [ sh:path :mayLeadTo ; sh:minCount 1 ; sh:class :Hazard ] ;
  sh:property [ sh:path :ucaType ; sh:minCount 1 ; sh:maxCount 1 ;
                sh:in ( :NOT_PROVIDED :PROVIDED :TIMING_ORDER :DURATION ) ] .

:SafetyRequirementShape a sh:NodeShape ;
  sh:targetClass :SafetyRequirement ;
  sh:property [ sh:path :refines ; sh:minCount 1 ] ;
  sh:property [ sh:path :allocatedTo ; sh:minCount 1 ] ;
  sh:property [ sh:path :acceptance ; sh:minCount 1 ] ;
  sh:property [ sh:path :baseline ; sh:minCount 1 ] ;
  sh:property [ sh:path :source ; sh:minCount 1 ] ;
  sh:property [ sh:path [ sh:inversePath :verifies ] ;
                sh:minCount 1 ; sh:class :TestCase ] .
```

이 최소 예시는 TestCase를 시험·분석·검사·시연 등 검증 계획의 일반 이름으로 사용하는 경우에만 적용한다. 전체 운영 스키마에서는 검증 방법에 따라 VerificationPlan의 하위 타입을 구별한다. sh:minCount 1은 문법 및 존재 제약일 뿐 내용의 안전성·사실성·충분성을 입증하지 않는다. 제어행위 작성자와 UCA 제어기의 일치, 가정 상태, 시간 경계, 같은 baseline인지, 실행판과 시험판의 digest 일치, 승인 권한의 독립성은 추가 질의 및 정책 엔진 검증 사항이다. 출처: W3C SHACL https://www.w3.org/TR/shacl/

예시 SPARQL: UCA의 각 위험 상태별로 승인 후보 요구사항의 추적 경로가 없는 경우 찾기(예시 단순 기준선).

```sparql
PREFIX : <urn:stpa:example:>
SELECT DISTINCT ?uca ?hazard
WHERE {
  GRAPH <urn:stpa:analysis:BL1> {
    ?uca a :UnsafeControlAction ; :mayLeadTo ?hazard .
  }
  FILTER NOT EXISTS {
    GRAPH <urn:stpa:analysis:BL1> {
      ?cc :prevents ?uca ; :refines ?sc .
    }
    GRAPH <urn:stpa:scope:BL1> {
      ?sc :preventsOrMitigates ?hazard .
    }
    GRAPH <urn:stpa:req:BL1> {
      ?sr a :SafetyRequirement ; :refines ?cc .
    }
  }
}
```

실제 운영에서는 상위/하위 위험 관계, 시나리오 직접 연결, 적법한 N/A 및 승인된 통합 제약, 요구 상태 및 판을 추가로 검사한다. 위 질의의 목적은 누락 후보 탐지이지 모든 안전 요구를 완전하게 발견하는 것이 아니다. 출처: W3C SPARQL 1.1 Query Language https://www.w3.org/TR/sparql11-query/ ; RDF 1.1 https://www.w3.org/TR/rdf11-concepts/

약한 에이전트에 반환할 기계적 결손 작업의 예:

```yaml
gap_id: GAP-001
baseline: BL1
focus_node: UCA2
missing_relation: "ControllerConstraint prevents UCA2"
expected_type: ControllerConstraint
candidate_sources:
  - "https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf"
known_facts: [CTX1, H1, CA1]
allowed_action: propose_only
human_review_required: true
completion_condition: "관계 후보 및 근거 제출; 검토자 승인 전에는 pending"
```

에이전트가 빈칸을 채우는 것과 내용이 검증되는 것은 별개 상태로 둔다. glossary ID나 물리 한계가 없으면 만들어내지 말고 결손 항목을 남긴다.

## 7. 검증 지표와 완료 기준 — 문서 길이가 아니라 알려진 사실

아래는 문헌의 지표를 우리 개발관리 체계에 맞게 확장한 **제안 지표**이다. 안전성 보증 점수 또는 사고확률로 사용하지 않는다.

| 지표 | 정의 및 분모 |
|---|---|
| C_UCA | 안전 제약/요구 또는 승인된 정당한 처리 기록으로 연결된 UCA 수 / 기준선의 적용 가능한 UCA 수 |
| C_LS | 예방·완화·승인된 잔여위험 처리가 연결된 손실 시나리오 수 / 기준선의 적용 가능한 시나리오 수 |
| C_trace | 유효한 위험→제약→요구→검증 계획→현재 판 증거 경로가 있는 요구 수 / 안전 요구 수 |
| C_test | 해당 판의 예정된 필수 검증 항목 중 합격한 항목 수 / 필수 검증 항목 수 |
| C_fact | 근거와 승인된 상태를 가진 필수 알려진 사실 슬롯 수 / 독립적으로 고정한 적용 필수 사실 슬롯 수 |
| C_review | 적격한 독립 인간 검토가 완료된 안전 변경 수 / 검토 대상 안전 변경 수 |
| H_effort | 분석·검토에 투입한 실제 사람 시간(h) 합계 |
| C_gap | 아직 미해결인 결손 수 / 기준선의 적용 필수 슬롯 수 |

일반식은 C_X = n_X / N_X이며 n_X는 해당 조건을 만족한 대상 수, N_X는 미리 고정한 모집단 수이다. N_X=0이면 N/A 또는 범위 미정으로 표시하며 자동 100%가 아니다. 중복을 제거한 정규 ID를 세고, 제외 항목은 사유·승인·버전을 기록한다. C_test는 미실행과 실패를 합격 분자에 포함하지 않는다. 승인된 잔여위험 처리로 C_UCA/C_LS가 충족되더라도 미제거 위험은 별도 표시한다. 요구사항 하나에 여러 필수 검증이 있으면 모든 검증 증거가 확보된 경우에만 그 요구의 완결 경로로 센다.

알려진 사실 슬롯은 분석 시작 시 현장 지식·설계 인터페이스·요구·제어 구조에서 독립적으로 결정하고 추가 발견 시 기준선을 개정한다. 문서 길이, 문단 수, 토큰 수는 완료 판정 기준이 아니다. 미확인, 불일치, 검증 실패의 수를 별도로 표시한다. 100% 구조 충족은 모형 밖 위험이 없다는 뜻이 아니다.

참고: Abdulkhaleq·Wagner의 비교 연구 지표와 분모의 중요성 https://arxiv.org/pdf/1612.00330 ; NASA 요구사항 기록 https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; STPA 검증 프레임워크 제안 https://doi.org/10.1016/j.ssci.2023.106080 ; W3C SHACL https://www.w3.org/TR/shacl/

### 7.1 우리 팀에서 실증할 비교 연구 설계(권고)

- 비교팔 A: 현재 일반 요구사항 절차, B: STPA 추가, C: STPA + 기계적 그래프 검사. 필요한 경우 기존 FMEA 병행.
- 같은 시스템 경계, 자료 버전, 사전에 정의한 알려진 위험 목록, 도메인 검토 시간을 고정한다. 에이전트 종류/버전, 토큰 및 도구 사용량을 기록한다.
- 서로의 분석 결과를 보지 않도록 독립적으로 생성한다. 기준선에 없는 유효한 위험 후보는 별도 독립 심사한다.
- 비교 지표: 검증된 알려진 위험 재현율, 유효한 새 위험 수, 오탐, 채택된 제약 수, 경로 완결률, 사람 검토 시간, 미해결 위험, 실패 시험 수.
- 알려진 위험 목록이 완전한 실제 정답이라고 가정하지 않는다. 블라인드 심사 후 변경 이유를 기록한다.
- 통계 비교 방법·목표·중단 조건을 실험 전에 정하고, 소수 과제에서는 정량 결론을 제한한다.

우리 실험의 recall은 검증된 알려진 위험 K 중 찾아낸 위험 D의 수 |D∩K|/|K|이다. precision은 독립 검토에서 유효 판정된 제안 수 / 검토된 전체 제안 수이다. 둘 다 각각 분모가 0이면 N/A이다. K가 불완전하면 알려진 위험 재현율이라고 명명한다. 실제 사고율과는 별도 지표이다.

근거: 통제실험 https://arxiv.org/pdf/1612.00330 ; 질적 비교 https://link.springer.com/article/10.1007/s11219-017-9396-0 ; 검증 지침 연구 https://doi.org/10.1016/j.ssci.2023.106080

## 8. 사람-on-the-loop와 안전 전용 채택 게이트

### 8.1 역할 분리

제작 AI는 제안·설계·코드·시험을 수행하고, 별도 검토 에이전트는 독립적인 결손 및 반례를 제시할 수 있다. 안전 기준선 및 운영권한 승인에는 인간 책임자 또는 적격 도메인 검토자가 반드시 참여한다는 우리 프로젝트 정책을 제안한다. 인간이 마지막에만 판정하는 운영방식과 양립하도록 초안 작성의 매 단계에 승인 요청을 만들지 않고, 위험 관련 배포·권한 부여 이전에 강제 검토한다. 그러나 사람의 승인 응답을 기다리면 물리적 안전 기한을 넘기는 긴급 보호 경로는 사전에 정의·검증된 별도 보호 기능으로 구현해야 한다. 에이전트 승인으로 대체하지 않는다.

NIST AI RMF 1.0(2023) GOVERN 2와 3.2는 책임 구조 및 인간–AI 감독 역할의 명확화에 대한 근거이다. 이 프레임워크가 우리 특정 maker-checker 구현이나 모든 권고에 대한 인간 승인 강제를 일률적으로 요구한다는 주장은 하지 않는다. 출처: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf?download=true ; MIT Handbook ch. 5, 7 https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf

| 단계 | 제작 에이전트 | 검토 에이전트 | 인간 안전 책임자 |
|---|---|---|---|
| 발화·요구 정리 | 초안·가정 기록 | 누락 후보 | 경계·손실·중요도 검토 |
| STPA | 제어 모형/UCA/시나리오 후보 | 독립 반례 및 차집합 | 핵심 위험 및 가정 판정 |
| 설계·코드 | 설계 조각·구현 | 경로·정적검사·테스트 반례 | 안전 관련 설계의 수용 가능성 검토 |
| 검증 | 시험 실행·증거 기록 | 증거 및 판 일치 확인 | 미해결 위험·검증 한계 승인/거부 |
| 승격 | 승인 요청만 | 통과 후보 제시 | 채택/보류/거부 및 책임 기록 |
| 운전 | 허용 범위 내 권고/요청 | 감시 | 정해진 안전 권한 및 철회 |

한 명의 사람이 실제 도메인 전문성·독립성·시간을 충족하지 못하는 경우 안전 관련 실제 운영 배포는 보류하고 외부 적격 검토를 요구한다. 동일 개인이 변경의 실질 제작자이면 자신이 최종 채택할 수 없도록 하며, 단순한 AI 에이전트 ID 변경으로 독립 검토라고 보지 않는다. 게임/격리 시뮬레이션에서의 연구용 채택과 실제 공장 운전 권한 부여는 별도 게이트이다.

### 8.2 게이트 판정식과 증거 결속

우리의 강제 승인 규칙 예시:

$$\mathrm{Adopt}(b)=M(b)\land R(b)\land V(b)\land A(b)\land I(b)\land H(b)\land U(b)$$

b는 불변 기준선/변경 묶음 ID. 각 값은 다음 의미의 부울 술어이다.

- M: 위험/제어모형/용어집의 필수 구조 검사 통과, 범위 및 N/A 검토.
- R: UCA/시나리오→제약→요구 경로 충족, 승인된 처리 제외는 별도 기록.
- V: 해당 판의 모든 필수 안전 검증 합격; 시험 미실행은 false.
- A: 안전에 필요한 가정의 현재 유효성 및 처리 상태 확인.
- I: 제작 책임 주체와 적격 승인 책임 주체가 정책상 독립.
- H: 인간 승인 이벤트 존재 및 권한, 범위, 판, 시점, 철회 상태 일치.
- U: 미해결 안전 차단 사유 없음. 남은 위험에 대한 처리는 조직의 권한·수용 기준에 따라 명시적으로 기록.

unknown은 승인 게이트 통과로 처리하지 않는다. 이 술어는 보류/승격 결정의 정책이고 STPA의 안전 증명 정리가 아니다. 모든 값의 근거를 verdict에 저장한다.

권고된 승인 묶음의 digest는 정규 직렬화한 안전 분석판, 요구판, 설계판, 코드 커밋, 설정/모델/정책 버전, 검증 증거, 가정 및 위험 처리 기록의 식별자를 포함하도록 한다. 인간 승인 이벤트가 그 digest를 참조해야 한다. 이미 승인된 묶음의 구성 요소 변경은 해당 승인을 무효화하거나 영향 분석 및 재승인 대상으로 삼는다. 테스트 로그의 편집·재사용, 실행 코드와 검증 코드의 차이, 승인자의 인증 상태를 확인한다. Git 커밋 자체만으로 모든 런타임 입력과 구성의 동일성을 보장하지는 않는다는 전제에서 설계한다.

근거: NASA §4.2 메타데이터와 rationale https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; W3C PROV-O https://www.w3.org/TR/prov-o/ ; AI 감독 책임 https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf?download=true

### 8.3 사람 검토 화면에 필수인 정보

우리 제안은 다음 질문에 “예/아니오/미확인/해당없음(근거)” 판정을 남기도록 하는 것이다.

1. 분석 경계·운전 모드·손실의 범위가 실제 의사결정 권한과 일치하는가?
2. 승인/중단/철회/수동 조작·다른 제어기의 피드백이 누락되지 않았는가?
3. 각 위험은 손실, UCA는 위험, 시나리오는 UCA 또는 위험으로 이어지는가?
4. 정상 명령의 전달/실행 오류, 상태 오래됨, 승인 경쟁조건, 공통원인 및 운영자 오인 가능성을 다뤘는가?
5. 안전 요구는 관찰 가능한 조건·단위·시간·결과·검증 기준을 가진가?
6. 미확인 가정·실패 시험·정당화하지 않은 N/A가 남아 있지 않은가?
7. 설계·코드·검증·실행판의 경로 및 버전이 일치하는가?
8. 제작자와 승인자가 독립이며 인간 검토자의 도메인 권한과 검토 근거가 확인되었는가?
9. 잔여위험, 실제 보호계통, 승인 철회·운전 정지 조건이 명시되어 있는가?

각 질문은 checklist ID, appliesTo, evidence ID, reviewer identity, reviewed baseline, disposition, rationale, timestamp를 갖는다. 일반 개발 판정의 비용·속도·성능 향상이 안전 차단을 상쇄할 수 없게 한다. 사람 검토가 단순히 체크박스 클릭으로 끝나지 않게 부적합 증거, 누락 경로와 선택 가능한 보류 이유를 보여준다.

개념 근거: Sadeghi·Goerlandt 검증 프레임워크 https://doi.org/10.1016/j.ssci.2023.106080 ; MIT Handbook ch. 2, 7 https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; NIST AI RMF https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf?download=true

## 9. 개발 파이프라인에 넣는 위치와 변화 관리

우리 설계 순서:

```text
채팅 원문 (불변)
 -> 의도 / 이해관계자 기대 / 미확인 사항
 -> 일반 요구사항 후보 + 안전 영향 분류
 -> 안전 영향 있음/미확인: STPA 범위·제어 구조·UCA·시나리오
 -> 시스템/제어기 안전 제약
 -> 검증 가능한 안전 요구사항
 -> 결정 + 설계 조각 + 체크리스트 + 시험 계획
 -> 코드 변경 및 실행판
 -> 시험 실행 + 검증 증거 동기화
 -> 그래프 기반 누락/영향 분석
 -> 독립 검토 + 인간 최종 판정
 -> 승인된 기준선 승격 또는 보류/거부
 -> 운전 피드백 및 가정 재검토
```

일반 요청에는 간단한 안전 영향 분류를 적용하되, “안전 무관”이 확정되지 않은 경우 안전 분기를 생략하지 않는다. 안전 요구사항 변경, 제어기 책임 변화, 인터페이스·센서·운전 범위·AI 모델 및 정책 변경은 영향 분석을 촉발한다. 코드 변경 후 동기화만으로는 충분하지 않고 현재 판과 기존 승인의 연결을 검사한다.

설계와 코드의 드리프트를 검출하는 역방향 경로 예시:

```text
변경된 ArtifactVersion
 <- testedArtifact - TestRun
 -> executes - TestCase
 -> verifies - SafetyRequirement
 -> refines - ControllerConstraint
 -> prevents - UCA
 -> mayLeadTo - Hazard
 -> mayLeadTo - Loss
```

경로가 없으면 “위험 없음”이 아니라 안전 영향 경로 미확인으로 반환한다. 형상·판·해시·승인 시각을 비교하는 것은 구조 검사와 구별한다. 변경이 안전 요구를 위반하지 않는다는 것은 시험 및 분석 증거로 검토한다. 증거가 부족하면 오래된 설계도 판을 실제 최신 구조라고 표시하지 않는다.

근거: Harkleroad et al. (2013), §2.1.3 STPA의 추적 및 갱신 가능성 https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf ; NASA §4.2 반복 요구 정의 https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; PROV-O https://www.w3.org/TR/prov-o/

## 10. 단계별 도입과 합격조건

아래 단계는 외부 문헌에서 검증한 개발 일정 또는 분석 인시 권고가 아니라 우리 팀의 도입 순서 제안이다.

| 단계 | 산출물 | 합격 조건 |
|---|---|---|
| P0 용어/범위 | 정규 용어, Scope, Loss, Hazard, SystemConstraint | 위험 상태와 손실의 구별, 적용 범위에 대한 검토 |
| P1 모델 | 운영 권고/실행/승격 제어 구조, 제어행위/피드백, 상태 변수 | 실제 권한·인터페이스 대응 및 책임자 검토 |
| P2 UCA | 맥락표·4종 분류·N/A 근거 | 적용 가능한 제어행위 검토 및 위험 연결 |
| P3 시나리오 | UCA 원인 및 적절한 명령의 잘못된 실행, 가정 | 양 범주 검토, 누락/불확실성 기록 |
| P4 요구/검증 | 안전 제약, SR, 설계 조각, 시험 계획 | 검증 기준·단위·판 및 제약 충돌 검토 |
| P5 게이트 | RDF 검증, SPARQL 경로, digest 결속, 제작/승인 분리 | negative test에서 누락·자가승인·구판 증거를 차단 |
| P6 평가 | 독립 분석 비교, 반례, 실제 검토 노력 | 기준선·분모·미해결 항목을 명시한 판정 |
| P7 운전 전 검토 | 도메인별 실제 위험 경계, 보호계통, 운영 승인 | 적격 인간 검토 및 필요한 현장 검증, 규제 적용 확인 |

시뮬레이터나 테스트 환경에서는 가상 위험 시나리오로 차단 로직을 검증한다. 실제 설비에 대한 직접 위험 명령을 테스트용으로 무단 실행하지 않는다. 안전 도메인 실측을 대체하는 게임 내 성능 수치는 현장 안전 검증으로 사용하지 않는다.

근거: MIT Handbook ch. 2–3 https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; NASA §4.2 https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://doi.org/10.1016/j.proeng.2015.11.498 ; NIST AI RMF https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf?download=true

## 11. 조사 한계, 출처 확인 및 not found 목록

- 사용자 지정 MIT 주소 https://psas.mit.edu/handbooks 는 직접 열기 실패. 동일 MIT PSAS의 Leveson·Thomas 2018 핸드북 PDF https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf 의 텍스트를 열어 ch. 2의 정의, 유형, 제약, 시나리오 및 목차를 확인했다. 일부 PDF 페이지의 화면 확인은 캐시 오류였고 텍스트로 확인한 부분을 사용했다.
- ISO/IEC/IEEE 29148:2018 공식 페이지 https://www.iso.org/standard/72089.html 및 NASA §4.2 https://www.nasa.gov/reference/4-2-technical-requirements-definition/ 는 확인했다. ISO 표준 전체의 정확한 조문·shall 원문: **not found**(유료 전문 미열람).
- EASE 2015 저자 원고 https://arxiv.org/pdf/1612.00330 의 공식 식·Table 6·Table 7을 텍스트로 확인했다. PDF 이미지 열기 실패, 본문과 Table 6의 평균/중앙값 불일치를 표시했다.
- Sulaman et al.의 출판사 공개 전문 https://link.springer.com/article/10.1007/s11219-017-9396-0 을 확인했다. 독립 팀의 정확한 동일 기준 분석 인시와 전문가 간 재현성 계수: **not found**.
- Jamal et al.의 산업 사례 공개 원문 https://psas.scripts.mit.edu/home/wp-content/uploads/2024/05/5E-AIChE-2022-Updated-Final.pdf 의 첫 페이지 화면 및 본문을 확인했다. 전체 원인 수 및 비교 가능한 절대 인시, 정규 저널 DOI: **not found**.
- Thomas 2020 비교 발표자료 https://psas.scripts.mit.edu/home/wp-content/uploads/2020/07/JThomas-When-STPA-Results-Surprise-You-STPAHAZOPFMEAFTA.pdf 의 면책 문구·비교표를 확인했다. 독립 동료심사 반복 연구 및 FTA 분석 인시: **not found**.
- FAA 지원 기술보고서 https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf 의 추적성, 방법의 장점과 한계 항목을 확인했다.
- Thomas 2013 학위논문, Abdulkhaleq et al. 2015, Sadeghi·Goerlandt 2023 및 원자력 제어기 관련 논문은 검색에서 제공된 원저자 초록 또는 공식 서지/문서 일부만 확인했고 전문 열기 오류가 발생했다. 전문에만 있는 정량 수치 및 세부 알고리즘을 확인된 결과처럼 인용하지 않았다. https://dspace.mit.edu/entities/publication/a20ab778-9161-4336-af6b-dd9919374a7b ; https://doi.org/10.1016/j.proeng.2015.11.498 ; https://doi.org/10.1016/j.ssci.2023.106080 ; https://doi.org/10.1016/j.net.2021.10.033
- LLM 중심 소규모 개발팀에서 STPA 적용 전후 실제 안전 사고율, 분석 비용, 약한 에이전트의 독립적 분석 능력, 현장 운전별 허용 기한/신선도 수치, 자동 안전 요구 도출의 정량적 성능: **not found**.
- STPA 분석의 절대 완전성을 보장하는 방법, 100% 그래프 연결률의 실제 안전 보장, UCA 수로 계산한 검증된 사고 확률, 우리 플랫폼의 SAE/ISO 규제 적합성: **not found**.
- 위의 그래프, ID, 술어, 시간논리, 게이트, 체크리스트, 명령의 예와 실험 계획은 실제 레포 스키마나 공장 사양을 검토한 구현 결과가 아니라 사용자 설명에 맞춘 신규 제안이다. 코드·테스트 실행 및 스키마 통합 검증은 수행하지 않았다. 예시의 상태는 미확정으로 남긴다.

## 12. 최종 권고와 근거 URL 대응표

| 우리 사례에 적용할 권고 | 근거 수준/채택 조건 | 직접 근거 URL |
|---|---|---|
| 채팅 발화와 안전 요구를 분리하고 손실→위험→시스템 제약부터 정의 | 확립된 STPA/RE 절차; 손실 범위 사람 검토 | https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.iso.org/standard/72089.html |
| 운영자, AI, 안전 게이트, 실제 설비, 개발 승격의 제어 및 피드백 루프를 작성 | STPA 방법 + 우리 제어 경계 제안 | https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf |
| 제어행위마다 네 종류 UCA와 구체적 맥락을 검토 | 확립된 STPA 절차; N/A 사유 기록 | https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; https://dspace.mit.edu/entities/publication/a20ab778-9161-4336-af6b-dd9919374a7b |
| UCA 발생 원인과 적절한 명령의 잘못된 실행을 각각 분석 | 확립된 절차 | https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf |
| 제약을 단일 의무, 관측 조건, 단위, 시간·합격기준을 가진 안전 요구로 변환 | 권장 관행; 실제 임계값 독립 확인 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://doi.org/10.1016/j.proeng.2015.11.498 |
| 가정·맥락·출처·만료 조건을 버전으로 보존하고 변화 시 재평가 | 권장 관행 + 우리 정책 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf ; https://www.w3.org/TR/prov-o/ |
| TBox/RBox/ABox와 named graph의 타입 지정 경로로 요구–코드–시험을 연결 | 우리 스키마 제안; RDF·PROV-O 표준 활용 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/trig/ ; https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf |
| SHACL/SPARQL로 알려진 사실의 결손 및 추적 경로 탐지; 에이전트는 후보만 채움 | 우리 자동화 규칙; 구조 검사가 사실 검증을 대체하지 않음 | https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://doi.org/10.1016/j.net.2021.10.033 |
| 제작자 자가승인 차단, 실제 운영권한의 적격 인간 승인, 판 변경 후 재검토 | 우리 의무 정책; NIST 감독 역할 및 NASA 근거 기록과 정합 | https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf?download=true ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.w3.org/TR/prov-o/ |
| 검증된 현재 상태, 권한, 운전 모드, 시각을 실행 시 검사하고 unknown 처리 | 우리 설계 제안; 물리 보호 및 정지의 별도 제약 필요 | https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf ; https://doi.org/10.1016/j.proeng.2015.11.498 |
| 맥락조합 누락과 모델 불완전성을 독립 검토하고 안전 분석 결과를 형성적으로 검증 | 제한적 검증 증거; 자동 완전성 주장 금지 | https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf ; https://doi.org/10.1016/j.ssci.2023.106080 |
| STPA의 성과를 위험/요구/시나리오의 발견 및 사람 검토 시간으로 비교 | 기존 비교 실험 참고; 우리 실험 사전등록 | https://arxiv.org/pdf/1612.00330 ; https://link.springer.com/article/10.1007/s11219-017-9396-0 ; https://psas.scripts.mit.edu/home/wp-content/uploads/2024/05/5E-AIChE-2022-Updated-Final.pdf |
| FMEA/FTA/HAZOP를 필요에 따라 병행하고 특정 연구 결과를 일반화하지 않음 | 비교 연구에서 혼재된 결과; 단일 기법 우월성은 미확립 | https://arxiv.org/pdf/1612.00330 ; https://link.springer.com/article/10.1007/s11219-017-9396-0 ; https://psas.scripts.mit.edu/home/wp-content/uploads/2020/07/JThomas-When-STPA-Results-Surprise-You-STPAHAZOPFMEAFTA.pdf |
| UCA/시나리오 개수·구조 충족률을 사고 확률로 사용하지 않음 | 기본 방법의 목적에 부합; 정량 분석 별도 | https://www.ll.mit.edu/sites/default/files/publication/doc/2018-05/Harkleroad_2013_ATC-427.pdf ; https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf |
| STPA 수행을 인증으로 주장하지 않고 실제 적용 표준·운전 검증 별도 확인 | 권고 실무와 인증을 구분 | https://doi.org/10.4271/J3187_202305 ; https://www.iso.org/standard/72089.html |
