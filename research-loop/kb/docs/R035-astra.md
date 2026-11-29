---
id: R035-astra
question_id: R035
domain: requirements-engineering
source: astra
title: 요구사항 유형 자동 분류
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #5 — 요구사항의 종류에 따라 후속 설계 조각과 검증 항목을 기계적으로 배정할 수 있게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R035 · 요구사항 유형 자동 분류

- 조사: gpt-6.2-astra(high) · 2026-11-29 14:54 KST
- 질문 문서: queue/R035-scout-requirements-agents-05.md

## 요약

- 확립(연구 관측) · 같은 모델·예시 수라도 ‘기능/비기능’과 ‘보안/비보안’의 성적이 다르다. 기존 벤치마크의 단일 라벨 점수로 현장 다중 라벨 분류의 정확도를 보장할 수 없다.[1][2][3]
- 관행(제안) · 기능·품질·제약을 기본 유형으로, 인터페이스·도메인을 함께 붙일 수 있는 축으로 둔다. 용어집에 없는 내용, 상충하는 근거, 근거 부족은 명시적으로 미상 처리한다.[3][4]
- 관행(제안) · 희소 라벨의 재현율, 자동 처리한 비율, 사람에게 되돌린 비율을 함께 검토한다.[1][3][5]

## (a) 분류 체계와 다중 라벨 지표

| 유형 | 운영 정의와 경계 예시 |
|---|---|
| 기능(functional requirement) | 관행 · 시스템이 제공할 행위·결과다. “요청을 취소할 수 있다”는 기능이다. 누가, 어느 조건에서, 어떤 상태가 되는지 원문에 연결한다.[1][4] |
| 품질(quality requirement) | 관행 · 기능이나 시스템이 만족해야 하는 성질 또는 정도다. “취소 결과를 지정한 시간 안에 알린다”의 시간 조건은 성능 품질로 연결한다.[3][4] |
| 제약(constraint) | 관행 · 허용되는 해법·과정·환경을 제한하는 의무다. 특정 전송 형식·배포 환경이 승인 원문에서 강제되는지가 기준이다.[4] |
| 인터페이스(interface) | 관행 · 시스템 경계의 당사자, 교환 데이터, 단위·버전·오류 응답 등 외부 계약을 기술한다. 기능·품질·제약 중 하나 이상과 함께 존재할 수 있다.[3][4] |
| 도메인 하위형(domain-specific subtype) | 관행 · 도메인 사전의 상하위 개념으로 한정한다. ‘설비 상태 전이’는 도메인 태그, ‘승인 전 가동 금지’는 상태·권한에 대한 행위 제약이다. 단어 ‘설비’만으로 유형을 확정하지 않는다.[3][4] |

확립 · 다중 라벨 혼동행렬(multilabel confusion matrix)은 라벨 k마다 실제 존재 여부와 예측 여부를 대조한 [[TNₖ,FPₖ],[FNₖ,TPₖ]]이다. TP는 맞게 붙인 수, FP는 잘못 붙인 수, FN은 놓친 수, TN은 양쪽 모두 없는 수다. F1ₖ=2TPₖ/(2TPₖ+FPₖ+FNₖ), macro-F1=ΣₖF1ₖ/K, micro-F1=2ΣTPₖ/(2ΣTPₖ+ΣFPₖ+ΣFNₖ)이다. K는 평가 라벨 수이고 각 값은 0~1이다.[5]

확립 · 주석자 일치도(inter-annotator agreement)는 모델 점수와 구분한다. 두 사람이 라벨별 있음/없음을 판정할 때 Cohen의 κ=(pₒ−pₑ)/(1−pₑ)이며 pₒ는 실제 일치율, pₑ는 두 사람의 주변분포에서 얻는 기대 일치율이다. 한 라벨의 ‘있음’ 비율이 각각 a,b이면 pₑ=ab+(1−a)(1−b)이다.[6] 관행 · pₑ=1이면 κ는 미정, F1 분모가 0이면 해당 라벨은 미산출로 두고, macro 평균에 포함된 라벨 목록·표본 수를 함께 공개한다.[5][6]

## (b) 모델·예시·분할에 따라 달라진 결과

| 연구와 단위 | 재현에 필요한 조건과 측정값 |
|---|---|
| 확립 · Binkhonain·Alfayez(2025), PROMISE 625건(기능 255/비기능 370), SecReq 510건(보안 187/기타 323).[1] | 층화 8:1:1 학습/검증/시험 분할. PROMISE 하위형 실험은 이식성 1건을 제외한 10종 단일 라벨이다. Gemini 2.0 Flash의 기능/비기능 macro-F1은 무예시 0.65에서 예시 5개 0.92로, GPT-4 Turbo의 보안/비보안은 0.73에서 0.87로 바뀌었다. 같은 조건에서 Llama 3.2 3B의 보안/비보안은 0.58에서 0.48로 낮아졌다.[1] |
| 확립 · Mallya 등(2025), 앱 요청 유형 자료 2,912리뷰, 비기능 자료 4,000문장·5개 범주.[2] | 실험 설정에서 보고한 처리 규모는 요청 512개·비기능 1,278개 리뷰다. 예시 없음·소수 예시·단계적 추론 조건으로 처리해 3회 평균을 보고했다. 요청 유형에서 Llama 3 소수 예시 F1 0.74, 비기능 유형에서 Gemma 단계적 추론 F1 0.55였다. 논문 평가 절에서 독립 앱 홀드아웃 분할의 성능은 찾지 못함.[2] |
| 확립 · Cleland-Huang·Vierhauser(2026), PROMISE V2.2, 프로젝트 하나씩 제외하는 검증(leave-one-project-out, LOPO). 학습 쪽에서만 F2 임계값을 최적화했다.[3] | 9개 비기능 유형의 macro 평균에서 NoRBERT F1=0.60, 에이전트 구성 F1=0.72~0.74였다. 유형별로 보안·성능이 강하고 유지보수성이 가장 어려웠다. 원문 재서술·번역 변형에서 Sonnet F2는 0.76→0.71, Fable은 0.78→0.75였다. F2=5TP/(5TP+4FN+FP)로 누락에 더 큰 비중을 준다.[3][5] |

확립 · 도메인 특화 인코더 비교군인 Almohammady 등(2026)은 비기능 문장 406건으로 기능–비기능 쌍을 구성하고 학습/검증/시험을 프로젝트 단위로 1,336/316/263쌍으로 분리했다. Re-Distill의 시험 F1은 비기능 문장만 입력→관련 기능 문맥 추가 순서로 보안 0.54→0.77, 사용성 0.80→0.88, 성능 0.83→0.87, 가용성 0.92→0.67이었다. 이 수치는 감독학습 인코더의 유형별 성적이며 생성 모델의 프롬프트 실험과는 설정이 다르다.[7]

확립 · PROMISE에서 유지보수성 17건, 내결함성 10건, 이식성 1건, 보안 66건, 사용성 67건이라는 클래스별 지지수(support)는 맞힌 건수가 아니다.[1] 연구 [3]은 표 4에 클래스별 F2를 제시한다고 명시하지만 열린 본문에서 표 셀의 정확한 숫자는 찾지 못함. 정확히 확인한 범주별 강약만 위에 적었다.[3] 서지 확인 못 함 · 시드 PII `S1877050925031631`의 출판사 페이지가 접근을 거부하여 해당 연구 수치를 인용하지 않았다.

## (c) 통제 어휘·예시·신뢰도와 사람 검토

1. 관행 · 라벨마다 불변 ID, 한국어 표제어·동의어, 상위형, 포함·제외 기준, 함께 쓸 수 있는 라벨, 긍정 예와 경계 반례를 버전 관리한다. 출력 스키마는 등록 ID 배열과 근거 구간만 허용한다.[1][3][4]
2. 관행 · 소수 예시(few-shot examples)는 학습 프로젝트에서만 뽑는다. “결과를 내보낸다”와 “다른 시스템이 읽는 버전 고정 형식으로 내보낸다”처럼 기능은 같지만 인터페이스·제약 축이 다른 쌍을 넣는다. 검증 때 예시 유무를 실제 비교한다.[1][2]
3. 관행 · 라벨별 점수 sₖ와 기준 τₖ는 검증 자료에서 고정한다. 모델이 내는 숫자를 확률로 해석하려면 별도 검증이 필요하다. 검증 구간의 오분류 비용 또는 필요한 재현율이 충족되는 범위에서 임계값을 정하고 시험 자료에서는 바꾸지 않는다.[1][3][5]
4. 관행 · 정의 밖 개념, 근거 구간 누락, 양립 불가능한 라벨, 희소 유형의 검증자료 부족은 검토로 보낸다. 일부 축만 미상일 수 있으므로 이미 근거가 있는 다른 라벨은 남긴다.[3][4][5]

## (d) 불균형·누설·도메인 이동

관행 · 전체 micro-F1과 함께 클래스별 TP/FP/FN, 지지수, macro-F1을 공개한다. 희소 유형이 빠진 실험은 ‘분류할 수 있는 유형 수’와 ‘운영에 필요한 유형 수’를 모두 명시한다. 주석자가 이견을 보인 사례를 강제 단일 라벨로 덮지 않고 복수 허용 여부를 판정한다.[1][3][5][6]

관행 · 같은 요청의 개정문, 번역본, 합성·바꿔쓰기, 같은 템플릿 계열을 묶은 뒤 프로젝트별로 나눈다. 시험 사례가 소수 예시나 임계값 선택에 들어갔는지 확인한다. 공개 벤치마크의 사전학습 노출은 완전히 배제할 수 없으며 표현만 바꾼 시험은 의미 있는 추가 대조다.[1][3]

논쟁 · 앱 리뷰와 정제된 영어 요구의 성적 차이는 과제·라벨·모델까지 함께 달라져 순수한 도메인 이동 효과로 볼 수 없다. 같은 라벨·판정기·프롬프트로 원 도메인과 한국어 개발 채팅을 비교해야 저하량을 추정할 수 있다.[1][2][3]

## (e) 온톨로지 연결과 미상 처리

관행 · 스키마 그래프는 Type(id, axis, parentId, definitionVersion), 인스턴스 그래프는 Classification(requirementVersion, axis, typeId, evidenceSpan, modelVersion, promptVersion, score, thresholdVersion, status)를 갖는다. 축마다 미상(Unknown)을 허용하고 reason에 insufficientEvidence, unseenConcept, unresolvedConflict를 구별한다. 미상은 ‘비기능 아님’이라는 음성 라벨과 의미가 다르다.[1][3][4]

관행 · “외부 설비가 보낸 상태를 2초 안에 표시”라는 가상 예에서 행위=표시, 경계=외부 설비, 품질=시간 한계, 도메인=설비 상태를 원문 구간에 연결한다. 프로토콜은 미상으로 둔다. 약한 에이전트는 미상 필드의 근거를 찾아 보강할 수 있고, 새 유형의 등록·승인은 다른 검토자가 맡는다.[3][4]

관행 · 최종 결과에는 자동 처리율=자동 결정한 축 수/대상 축 수, 자동 처리 오류율=그중 틀린 축 수/자동 결정한 축 수, 미상 재검토 회수율=검토 후 근거 있는 유형이 붙은 축 수/검토 완료 미상 축 수를 낸다. 분모 0이면 미산출이다. 낮은 오류율이 지나친 보류에서 왔는지 함께 읽을 수 있다.[3][5]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 스키마 축과 미상 사유를 명시하고 근거 있는 복수 유형을 허용한다. | [1](https://arxiv.org/html/2509.13868v1) · [3](https://link.springer.com/article/10.1007/s00766-026-00479-4) · [4](https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20FL/ireb_cpre_glossary_en_2.2.pdf) |
| 프로젝트 단위로 분리하고 경계 예시·임계값을 검증 단계에서 봉인한다. | [1](https://arxiv.org/html/2509.13868v1) · [2](https://arxiv.org/html/2510.23055v1) · [3](https://link.springer.com/article/10.1007/s00766-026-00479-4) |
| 평균과 함께 유형별 오류·검토량·주석자 일치도를 공개한다. | [3](https://link.springer.com/article/10.1007/s00766-026-00479-4) · [5](https://scikit-learn.org/stable/modules/model_evaluation.html) · [6](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html) |

## 출처

[1] M. Binkhonain·R. Alfayez · Are Prompts All You Need? Evaluating Prompt-Based Large Language Models (LLM)s for Software Requirements Classification · 2025 · <https://arxiv.org/html/2509.13868v1>

[2] M. A. Mallya 등 · From Online User Feedback to Requirements: Evaluating Large Language Models for Classification and Specification Tasks · 2025 · <https://arxiv.org/html/2510.23055v1>

[3] J. Cleland-Huang·M. Vierhauser · Automated classification of non-functional requirements twenty years later: why this isn’t a solved problem · 2026 · <https://link.springer.com/article/10.1007/s00766-026-00479-4>

[4] M. Glinz·IREB · Glossary of Requirements Engineering Terminology, v2.2.0 · 2025 · <https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20FL/ireb_cpre_glossary_en_2.2.pdf>

[5] scikit-learn 개발진 · Metrics and scoring: quantifying the quality of predictions · 2026년 열람 · <https://scikit-learn.org/stable/modules/model_evaluation.html>

[6] scikit-learn 개발진 · cohen_kappa_score · 2026년 열람 · <https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html>

[7] A. Almohammady·R. Alnanih·N. Alowidi · Context-Aware Non-Functional Requirement Classification Using Functional Requirement Guidance and Domain-Specialized Representations · 2026 · <https://www.mdpi.com/2079-9292/15/18/4299>
