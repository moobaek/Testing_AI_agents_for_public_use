---
id: X060-webgpt-adjacent
question_id: X060
domain: game-design
source: webgpt-adjacent
title: 자동 권고에 대한 플레이어 과신
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #37 — 권고 자체의 정확도와 별개로 사용자가 틀린 권고를 거부할 수 있는지 평가해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X060 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X060 — 오류 가능한 AMS의 조언을 검증하고 수정하는 법: 이웃 분야와 2021–2026년 진전

- 조사 기준: 2026-11-29 (한국 시간). 일반 웹 검색과 GitHub 플러그인 사용. Deep Research 미사용.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X060/webgpt.md (master, 확인한 blob SHA f6cefdb9050b8cff98643dc2a22cb77be7325dca). 기존 보고서가 다룬 인간–AI 신뢰 문헌, 일반 UI, RAIR/RSR 상세 정의, 원래의 9개 팔 실험을 그대로 반복하지 않고 새로운 분야의 방법과 검증 가능한 추가 설계를 중심으로 한다.
- 범위: 의학적 진단 및 치료계획, 경제학의 정보 결합, 운영연구의 의사결정 손실, 기계학습의 선택적 예측·전문가 위임, 제어의 안전 필터, 통계적 검증, 소프트웨어 생산성 측정, 산업 공정 고장 데이터. 2021–2026년 연구가 중심이며 오래된 산업 데이터는 재현성 선례로만 포함한다. 전수 체계적 문헌고찰은 아니다.
- 판정: **확립(범위 명시)** = 수학적 정의/정리 또는 해당 연구의 표본 및 설계에서 관측된 결과. **실무 방법** = 다른 분야에서 사용한 절차/설계. **조건부·논쟁** = 일반화가 제한된 결과 또는 상충하는 효과. **TAKT 제안** = 이 보고서에서 도출한 아직 검증되지 않은 설계·판정식·합성 예시. **not found** = 이번 조사에서 요구 수준의 근거를 찾거나 직접 확인하지 못함. 비유 자체를 효과의 증거로 간주하지 않는다.
- 전제: 플레이어는 최종 행동을 결정하며 AMS는 진단과 조치 제안의 오류 가능성이 있다. 판의 상태를 저장·복원하고 동일 외생 난수에서 대안을 평가할 수 있다고 가정하되 이 기능의 완전성은 별도 시험한다. 공장 물리 및 물류 비용과 난이도/힌트/성장 보상은 다른 출처로 관리한다. 조언 오류는 게임의 실험 조건이며 실제 공장에 의도적으로 오류를 주입하자는 뜻이 아니다.

## 0. 결론: 신뢰 조절에서 정보의 가치와 의사결정의 통제로

기존 조사에 추가할 핵심은 **좋은 조언은 설득력이 아니라, 검증하기 쉽고 틀렸을 때 경제적 손해를 피할 수 있게 하는 정보**라는 것이다. 인간에게 무조건 최종 결정을 맡긴다고 안전한 것이 아니며, 전문 교육을 이수했다고 오류 수용이 사라지지도 않는다. 의료 전문의 연구에서 관찰된 이질성, 정보 결합의 오류, 최근 무작위 오류 주입 실험, 실제 이중 판독 시스템의 결과가 이런 문제를 서로 다른 각도에서 드러낸다. https://www.nature.com/articles/s41591-024-02850-w ; https://www.nber.org/papers/w31422 ; https://doi.org/10.1056/AIoa2501001 ; https://doi.org/10.1016/S0140-6736(25)02464-X

TAKT 제안은 네 가지 층을 분리하는 것이다.

| 층 | 설계 질문 | 추가 근거 |
|---|---|---|
| 물리·계약 | 어떤 행동이 실제 가능한가? 장부와 제약이 바른가? | https://proceedings.mlr.press/v144/li21b.html ; https://doi.org/10.1287/mnsc.2020.3922 |
| 정보 | AMS가 못 본 정보가 플레이어와 NPC에게 있는가? 같은 정보가 두 번 계산되는가? | https://www.nber.org/papers/w31422 |
| 조언·위임 | 지금 검산하는 가치가 시간과 비용을 초과하는가? 추천 대신 보류할 때는? | https://doi.org/10.1145/3579605 ; https://proceedings.mlr.press/v206/mozannar23a.html |
| 학습·검증 | 오류를 발견하는 능력이 새 판으로 전이되는가? 빠르지만 위험한 UI를 기각할 수 있는가? | https://proceedings.neurips.cc/paper_files/paper/2023/hash/61355b9c218505505d1bedede9da56b2-Abstract.html ; https://doi.org/10.1056/AIoa2501001 ; https://doi.org/10.1016/S0140-6736(25)02464-X |

### 0.1 세 시드의 확인과 이번 편의 차이

- Buçinca, Malaya & Gajos (2021, PACM HCI/CSCW1), DOI https://doi.org/10.1145/3449287 . 제공한 Harvard 페이지 https://www.iis.seas.harvard.edu/papers/2021/bucinca2021trust.shtml 는 이번에도 시간 초과. 저자 공개 전문 https://arxiv.org/abs/2102.09692 에서 대체 확인했다. 식사 사진 과제 N=199 분석에서 인지적 강제가 단순 설명 대비 과의존을 줄였지만 주관적 평가와 인지 동기에 따른 비용이 있었다.
- Lu, Wang & Yin (2024, PACM HCI/CSCW1), https://doi.org/10.1145/3653708 . 인코딩 DOI는 403, 저자 전문 https://arxiv.org/html/2401.07058v1 확인. 두 번째 의견은 무조건 추가하기보다 과소 의존과 요청자 선택을 함께 검토해야 한다.
- Vaccaro, Almaatouq & Malone (2024, Nature Human Behaviour), https://doi.org/10.1038/s41562-024-02024-1 . 106개 실험·370개 효과 크기의 메타분석에서 최선 단독 대비 평균 결합 성과 Hedges' g=-0.23 (95% CI -0.39~-0.07). 자세한 기존 표는 일반 보고서 참조. https://www.nature.com/articles/s41562-024-02024-1

이하에서는 세 시드를 다시 요약하는 대신, 이 결과를 실제 전문 과제와 비용 민감 의사결정에 어떻게 연결할지 다룬다.

## 1. 의료: 정답률 대신 실제 개입의 결과까지 확인한다

### 1.1 경험이 많으면 잘 걸러낼 것이라는 가정을 버린다

Feiyang Yu, Alex Moehring, Oishi Banerjee, Tobias Salz, Nikhil Agarwal, Pranav Rajpurkar (2024), Nature Medicine 30, 837–849, Heterogeneity and predictors of the effects of AI assistance on radiologists. https://doi.org/10.1038/s41591-024-02850-w

**확립(해당 실험).** 전문 방사선과 의사 140명과 흉부 X선 진단 15개 과제 분석에서 경력 연수, 세부 전문 분야, AI 도구 경험이나 무조언 성과는 AI 보조의 개인별 효과를 일관되게 예측하지 못했다. 저자들은 무조언 성과와 그 개선량을 동일 사례에서 산출하면 평균으로의 회귀 때문에 거짓 관계가 나타날 수 있음을 별도 사례 분할로 보였다. AI의 확률 예측 절대오차가 0–100 척도에서 20 미만인 관측의 보조 효과는 절대오차 개선량 +0.679 (95% CI +0.492~+0.865, n=176,130), 80 초과에서는 -16.845 (95% CI -24.288~-9.403, n=371)였다. n은 판독/병리별 관측이지 사람 수가 아니다. 극단 오차층 및 AUROC 분석의 양상이 다르므로 이를 보편적 효과 크기로 해석하지 않는다. 출처: 논문 Figure 2, 4, Methods, https://www.nature.com/articles/s41591-024-02850-w .

**TAKT 제안:** 초보/숙련자 배지나 레벨로 조언의 신뢰도를 정하지 않는다. 별도 무조언 시험 세트 S0에서 사전 숙련도를 측정하고, 겹치지 않는 S1에서 UI별 개선량, S2에서 새 판 전이를 평가한다. 숙련도는 공장/물류 경험과 게임 숙련을 별도 기록한다. AMS를 잘 아는 플레이어가 물리 이상을 잘 판단한다는 가정도 시험 대상이다. 신규 맵·공정에 대한 개별 효과 추정값: **not found**.

### 1.2 진단용 AI와 행동 계획용 AI는 다른 종류의 평가가 필요하다

| 연구 | 참가자·과제 | 확인된 비교 및 한계 |
|---|---|---|
| Ethan Goh, Robert Gallo, Jason Hom 외 (2024), JAMA Network Open 7(10):e2440969 | 의사 50명; 임상 진단 추론 | GPT-4 접근 허용이 기존 자료만 제공한 집단에 비해 진단 추론을 유의하게 개선하지 않음. https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2825395 |
| Ethan Goh, Robert J. Gallo, Eric Strong 외 (2025), Nature Medicine 31, 1233–1238 | 실제 임상 업무를 수행하는 의사 92명; 환자 정보가 순차 공개되는 5개 사례, 관리·진단·검사 계획 | 기존 자료 대비 LLM 보조 점수 차이 +6.5점(0–100 환산; 95% CI +2.7~+10.2), 시간 +119.3초/사례(95% CI +17.4~+221.2). 결합 대 LLM 단독 차이는 -0.9점(95% CI -9.0~+7.2)으로 유의하지 않음. 실제 환자 결과가 아닌 사례 채점. https://www.nature.com/articles/s41591-024-03456-y |
| Ihsan Ayyub Qazi, Ayesha Ali, Asad Ullah Khawaja, Muhammad Junaid Akhtar, Ali Zafar Sheikh, Muhammad Hamad Alizai (2026), Nature Health 1, 198–205 | 파키스탄 의사 60명 모집, 58명 완료; 20시간 AI 소양 교육 후 GPT-4o 접근 여부 무작위 배정 | 0–100 환산 진단 추론 점수 71.4 대 42.6, 보정 차이 +27.5%p(95% CI +22.8~+32.2). 교육은 양쪽에 제공했으므로 교육 자체의 효과를 식별하지 못함. https://www.nature.com/articles/s44360-025-00007-8 |

**조건부·논쟁:** 조언의 가치는 분야와 과제, 모델, 비교 기준에 따라 달라진다. 시간과 실제 결과까지 측정하면 단순 추론 점수 개선과 최종 경제 손실 감소는 다른 질문이 된다. 위 연구 결과를 공장 의사결정에 직접 수치 외삽할 수 없다.

TAKT의 설비 고장 식별 → 원인 → 가용 레버 → 예상 효과 → 실제 해결이라는 연쇄는 의료의 진단과 관리계획 분리에 대응한다. 내부 프로젝트 브리프(01-FACTORY-SIM-BRIEF.md, 2026-11-28, 잠정 내부 계측)에 따르면 최종 해결 0/81이며, 별도 표적 시험에서 실제 물리 해결과 경제 조건의 충족이 갈렸다. 이는 외부 문헌 수치가 아니다. 내부 자료에 공개 URL은 **not found**. 일반 X060 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X060/webgpt.md . 플레이어가 진단을 바로잡았더라도 조치가 과잉 비용이면 완전한 수정으로 점수를 주지 말고, 진단 정답과 행동 성과를 병렬로 계측한다.

### 1.3 2026년 오류 주입: 교육과 선택권만으로는 부족하다

Qazi, Ali, Khawaja, Akhtar, Sheikh & Alizai (2026), NEJM AI 3(5), AIoa2501001, Automation Bias in Large Language Model–Assisted Diagnostic Reasoning among Physicians Trained in AI Literacy — A Randomized Clinical Trial. https://doi.org/10.1056/AIoa2501001 ; https://pubmed.ncbi.nlm.nih.gov/42932681/

**확립(초록과 저널 보충자료 목록 확인).** 20시간 AI 소양 교육을 마친 파키스탄 의사 44명을 22명씩 무작위 배정, 각 6개 임상 사례(총 264개)를 판정하게 했다. 대조군 조언에는 오류가 없었고 처치군은 6개 중 3개의 조언에 오류를 넣고 사례 순서를 무작위화했다. 참가자는 자발적으로 GPT-4o 조언을 확인하거나 수정·거절할 수 있었다. 세 명의 눈가림 평가자가 복합 추론 정확도를 평가했다.

| 지표 | 오류 없는 조언 팔 | 오류 주입 팔 | 보정 처치 차이 |
|---|---:|---:|---:|
| 복합 진단 추론 정확도 | 84.9% | 73.3% | -14.0%p (95% CI -18.9~-9.1) |
| 최상위 진단 정답률 | 90.5% | 76.1% | -18.3%p (95% CI -26.6~-10.0) |

출처: 위 NEJM AI DOI 및 PubMed 초록. 복합 정확도의 보정 차이는 관측 평균 차이와 같을 필요가 없다. 위 수치는 오답 수용률 자체가 아니며, 처치군의 전체 6개 사례와 대조군 비교이다. 실제 의료 피해 발생률은 아니다. 학습 전후 비교, 강제 선판단 vs 즉시 노출, 별도 무조언 팔, 조언 설명 모양에 관한 결과는 이 시험만으로 식별되지 않는다. 전체 주입 문항과 참가자 원자료 접근 여부는 **not found** (출판사 페이지에서 프로토콜·부록·data sharing statement 목록만 확인, 파일 원문은 직접 확보하지 못함).

이 연구의 TAKT 적용은 오류 없는 훈련만으로 사용 허가를 내리지 말라는 것이다. AMS 소개 튜토리얼에서 오류 가능성을 알려주는 것과, 오류가 실제 발생한 고위험 사례에서 거부 능력을 보여주는 것은 별개 시험이다. 훈련 후 의도적으로 어려운 오류가 고정된 평가 모드를 두되, 조언 오류 주입률 3/6은 해당 의료 실험값이지 TAKT 현실 오류율도 권장 난이도도 아니다.

### 1.4 이중 판독과 실제 결과: 두 번째 의견은 독립성과 분모가 중요하다

**현장 결과 선례.** Jessie Gommers, Veronica Hernström, Viktoria Josefsson 외, Kristina Lång (2026), The Lancet 407, 505–514, MASAI population-based screening-accuracy trial. https://doi.org/10.1016/S0140-6736(25)02464-X ; https://www.sciencedirect.com/science/article/pii/S014067362502464X

유방촬영 AI 보조 선별과 비AI 표준 이중 판독을 비교한 무작위 시험에서 105,934명이 배정되었고 19명은 분석 제외되었다. 실제 선별 사이에 발생한 암(interval cancer)의 인원당 비율, 민감도 및 특이도를 추적했다. 아래는 논문의 결과이며 단순 판독 속도와 다르다.

| 지표 | AI 보조 | 표준 이중 판독 |
|---|---:|---:|
| interval cancer / 1,000명 | 1.55 (95% CI 1.23~1.92) | 1.76 (1.42~2.15) |
| 민감도 | 80.5% (76.4~84.2) | 73.8% (68.9~78.3) |
| 특이도 | 98.5% (98.4~98.6) | 98.5% (98.4~98.6) |

비율비 0.88 (95% CI 0.65~1.18); 연구는 사전 비열등성 기준에서 interval cancer 비열등으로 판정했다. 이는 두 팔의 정확한 동등이나 완전 무위험을 뜻하지 않는다. 출처: 위 Lancet 논문. 그 연구의 의료 위험 마진을 게임에 가져오지 않는다.

**두 번째 판독자의 행동 선례.** Eloïse Sossavi, Mickaël Tardy, Florie Hurstel 외 (2026), Cancer Imaging 26:29. https://doi.org/10.1186/s40644-026-00995-0 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12910764/

암이 풍부하도록 구성한 후향적 220명(암 95명) 데이터에서 첫 판독자(R1: 5명의 방사선과 의사와 상용 AI 한 종류), 두 번째 판독자(R2: 의사 4명)가 참여했다. R2 사례는 AI-first 대 human-first, R1 정체 공개 대 숨김을 각각 무작위화했다. R1이 틀린 조건에서 R2는 인간보다 AI의 오답을 뒤집을 오즈가 약 2.05배(p<0.001)였으나, AI-first의 단순 최종 정확도는 더 낮았다. 오즈비는 확률비가 아니다. 선택된 사례 구성, 적은 판독자, 특정 AI, 후향 설계 때문에 게임에 효과 크기를 직접 이전할 수 없다. 원자료는 저자 요청 및 윤리 승인에 따르며 무조건 공개 데이터가 아니다. https://pubmed.ncbi.nlm.nih.gov/41580866/ ; 위 논문 Data availability.

**TAKT 제안:** NPC 두 번째 의견의 성공을 첫 AMS 오답을 뒤집는 횟수만으로 판정하지 않고, 올바른 수정·정답을 망친 수정·실제 계약 손실을 함께 본다. AMS와 NPC가 같은 입력으로 계산했다면 출처를 두 개로 세지 않는다. 조언이 공개되기 전에 NPC가 독립 진단을 내는 연구 팔과, 첫 조언을 본 뒤 검토하는 연구 팔을 구분한다. 실사용에는 출처를 명시하고 연구용 출처 블라인딩만 별도 실험한다. NPC가 실제 공장 전문가와 같은 효과를 낸다는 증거: **not found**.

## 2. 경제학: 정보 결합, 검산의 가치, 선택 비용

### 2.1 전문가와 AI의 정보가 겹칠 때 독립이라고 착각하면 안 된다

Nikhil Agarwal, Alex Moehring, Pranav Rajpurkar, Tobias Salz, Combining Human Expertise with Artificial Intelligence: Experimental Evidence from Radiology, NBER Working Paper 31422 (2023년 7월 발표, NBER 페이지에 2026년 8월 개정 표시). https://www.nber.org/papers/w31422 ; https://doi.org/10.3386/w31422 ; https://blueprintlabs.mit.edu/research/combining-human-expertise-with-artificial-intelligence-experimental-evidence-from-radiology/

**조건부·연구 결과:** 전문 방사선과 의사의 정보 실험에서 AI의 예측 제공만으로 평균 성과가 개선되지 않았지만 AI에 입력되지 않은 맥락 정보는 유익했다. 연구는 베이지안 정보 결합 기준과 비교해 AI 정보를 과소 가중하고 자기 정보와 AI 정보의 상관을 반영하지 않는 행동을 설명하며, 그런 오류가 교정되지 않으면 일부 사례를 인간 또는 AI 단독에 배정하는 정책이 혼합보다 나을 수 있다고 분석했다. 최신 표와 모형의 세부 재추정은 하지 않았다. 개정 시점 표시는 NBER 색인 기준이며 해당 페이지 직접 열기는 403이었다. 관련 등록: https://www.socialscienceregistry.org/trials/9620 ; https://www.socialscienceregistry.org/trials/8799 (논문에 제시된 식별자; 등록 원문 전체 별도 검증은 not found).

**수학적 기준(베이즈 정리의 odds 표현, 보고서의 이산 모형).** 숨겨진 원인이 Y∈{0,1}, 플레이어 원관측 h, AMS 신호 a, NPC 신호 b라 하자.

$$
O(Y=1\mid h,a,b)=O(Y=1)\,
\frac{P(h,a,b\mid Y=1)}{P(h,a,b\mid Y=0)}.
$$

O=p/(1-p), 모든 확률과 odds는 무차원이다. Y에 조건부 독립일 때에만 결합 우도비를 세 개의 곱으로 분해할 수 있다. 위 연구의 상관된 정보 문제에 대한 수학적 확장이다.

예: 사전 odds=1, 각 신호의 우도비=4라는 합성 조건에서 동일 신호를 두 화면에 복제하면 실제 사후 확률은 4/5=0.8이다. 독립 증거 두 개로 잘못 곱하면 16/17≈0.941이다. 이 차이는 실제 NPC 정확도 측정치가 아니다. 동일 센서를 사용하는 다른 말투의 NPC가 위험한 이유를 보여주는 단위 테스트다. 조언 UI에는 각 근거의 센서/정비 이력/계약/관측 시각 및 원천 ID, 다른 의견이 공유하는 입력을 표시할 것을 권고한다. 두 의견이 같은 정보라는 사실을 숨긴 채 합의 수를 신뢰도에 더하지 않는다.

두 이진 오류 E_A,E_B∈{0,1}, p_A=P(E_A=1), p_B=P(E_B=1), 공동 오류 p_AB=P(E_A=E_B=1). 0<p_A,p_B<1일 때,

$$
\rho_{AB}=\frac{p_{AB}-p_Ap_B}{\sqrt{p_A(1-p_A)p_B(1-p_B)}},\qquad
P(E_B=0\mid E_A=1)=1-\frac{p_{AB}}{p_A}.
$$

두 번째 수식의 분모는 첫 조언의 오류 기회다. 표본에서는 해당 빈도 비율로 추정하고 분모 0이면 NA. 예시: 두 조언자의 각각 오류율이 0.2일 때 독립이면 공동 오류 0.04, 첫 오류를 두 번째가 맞힐 조건부 확률 0.8; 복제 신호라면 공동 오류 0.2, 조건부 확률 0이다. 모두 합성. 공동 오류가 작아도 플레이어가 옳은 쪽을 선택한다는 보장은 없다. 이 때문에 두 의견의 상관을 무작위로 조작하는 실험을 권장한다. 근거: 위 경제학 연구 및 https://doi.org/10.1145/3653708 ; https://doi.org/10.1186/s40644-026-00995-0 .

### 2.2 검산은 마찰이 아니라 구매할 수 있는 정보다

Helena Vasconcelos, Matthew Jörke, Madeleine Grunde-McLaughlin, Tobias Gerstenberg, Michael S. Bernstein, Ranjay Krishna (2023), PACM HCI 7, CSCW1, Article 129, Explanations Can Reduce Overreliance on AI Systems During Decision-Making. https://doi.org/10.1145/3579605 ; https://cicl.stanford.edu/publication/vasconcelos2023explanations/ ; https://arxiv.org/abs/2212.06823

미로의 출구 찾기라는 통제된 인간–AI 과제에서 총 5개 연구 N=731을 수행했다. 과제 난이도, 설명의 검토 난이도, 금전 보상 등의 조작은 오류 수용 행동에 영향을 줬다. 설명이 도움이 되는지는 독립 검증의 노력 대비 정보 가치에 의존한다는 설명을 제시했다. 실제 공정 전문가가 복합 설비를 점검하는 과제로 수치를 옮길 수 없다. 일반 인센티브가 언제나 과의존을 감소시킨다는 결론도 아니다. 2026년 HCI 분석적 리뷰 역시 설명과 외적 보상 결과가 혼재함을 지적했다. Muhammad Raees, Vassilis-Javed Khan, Ioanna Lykourentzou, Konstantinos Papangelis (2026), CHI, Article 805, https://doi.org/10.1145/3772318.3791467 .

**TAKT 제안: 가치 정보(VOI)의 1단계 의사결정식.** I는 현재 이용 가능한 정보, θ는 실제 고장/환경 상태, a∈F(I)는 가능한 조치(보류 포함), L(a,θ)는 비용 단위 CU의 손실, Z는 추가 검산 결과, E는 조건부 기댓값이다.

$$
R(I)=\min_{a\in F(I)}E[L(a,\theta)\mid I],
$$
$$
EVSI(Z\mid I)=R(I)-E_{Z\mid I}\left[\min_{a\in F(I)}E[L(a,\theta)\mid I,Z]\right],
$$
$$
NV(Z\mid I)=EVSI(Z\mid I)-c_Z-\lambda_t E[t_Z\mid I]-E[D_Z\mid I].
$$

여기서 EVSI는 추가 표본정보의 기대 가치(CU/의사결정), c_Z는 별도의 점검/계산 비용(CU), t_Z는 추가 벽시계 시간(s), λ_t는 플레이 시간 가치(CU/s; 게임 설계 가중치), D_Z는 점검을 기다리는 동안 생긴 추가 시뮬레이션 장부 손실(CU)이다. 상태가 동결되고 행동 집합이 같으며 정보를 무시할 수 있다는 이상적인 베이즈 최적 조건에서 EVSI≥0(최소값과 기댓값의 관계). 인간의 실제 검산 성과가 이를 달성한다고 보장하지 않는다. 기다리면서 상태가 변화하는 게임에서는 시점별 F와 미래 비용을 다시 계산해야 하며 D_Z를 이중 계상하지 않는다. 위 수식은 경제학 연구의 정보 가치와 Vasconcelos 등의 검증 비용 관점에서 도출한 본 보고서의 제안식이다.

합성 예: 현재 조언을 따를 경우 고장 대상 오판 가능성 0.10, 오판의 추가 손실 500 CU. 검산이 오판을 모두 찾아 저비용 대안으로 바꾸고 정답을 망치지 않는다고 가정하면 최대 절약 50 CU. 검산 직접비 8 CU, 12초×0.5 CU/s=6 CU, 대기 중 손실 3 CU라면 순가치 33 CU. 동일 비용에서 손실 50 CU의 사건이면 순가치 -12 CU. 모두 임의 게임 예제이며 실제 최적 검산 시간을 의미하지 않는다. 불확실한 검산 성능 및 정답 훼손도 실제 자료로 비용에 포함해야 한다.

결과적으로 검산을 많이 하는 플레이어를 보상하는 대신, 올바른 경우 비용 대비 유용한 증거를 찾아 결정을 개선하는 플레이어를 보상한다. 선택적 검산은 위험과 정보 품질을 비교하되 설명을 길게 읽거나 NPC를 클릭한 사실 자체를 숙련의 대리변수로 쓰지 않는다. TAKT의 λ_t, 실제 EVSI 및 최적 검산 횟수: **not found**.

## 3. 운영연구: 예측 점수가 아니라 잘못된 조치의 손실을 본다

Adam N. Elmachtoub & Paul Grigas (온라인 2021, 권호 2022), Management Science 68(1), 9–26, Smart “Predict, then Optimize”. https://doi.org/10.1287/mnsc.2020.3922 ; https://pubsonline.informs.org/doi/pdf/10.1287/mnsc.2020.3922

**확립(해당 최적화 모형).** 비용 벡터 예측의 정확도 대신 그 예측으로 최적화한 결정의 비용 차이를 측정하는 SPO 손실을 제안했다. 논문은 선형 목적의 최적화에서 SPO+ 대리 손실을 도출하고 조건부 통계적 일관성과 최단경로·포트폴리오 실험을 다뤘다. AMS의 비선형 이산 이벤트 시뮬레이터에 동일 학습 정리를 적용할 수 있다는 뜻은 아니다.

선형 목적에서 S는 가능해 집합, c는 참 비용 계수(CU/행동량), ĉ는 추정 계수, w는 결정 벡터(각 행동량), w*(c)∈argmin_{w∈S} cᵀw라 하면,

$$
\ell_{\rm SPO}(\hat c,c)=c^\top w^*(\hat c)-c^\top w^*(c).
$$

일관된 최적해 선택 규칙과 유한 최적값을 가정한다. 단위 CU/사례. 실제 비용을 모르는 플레이어가 이 식을 행동 전에 직접 계산할 수는 없다. 이것은 사후의 평가 또는 검증된 예측으로 추정할 대상이다.

**TAKT 제안: 시뮬레이터 regret으로 확장.** i는 의사결정 fixture, ω는 사전 고정 외생 시드, a는 행동, L_i(a,ω)는 같은 시작 상태, 시간 지평 및 비용 계약의 손실(CU). Ω는 사전에 동결한 평가 시드 집합, M=|Ω|이며

$$
\bar L_i(a)=M^{-1}\sum_{\omega\in\Omega} L_i(a,\omega),\quad
a_i^*\in\arg\min_{a\in F_i^{\rm eval}}\bar L_i(a),
$$
$$
r_i(a)=\bar L_i(a)-\bar L_i(a_i^*) \quad [CU/사례].
$$

F_i^eval은 검증이 끝난 가능 행동 집합이다. 전수 최적이 아니라면 기준 최선 후보 또는 비교 대상 대비 regret이라고 표기하고, 실제 전역 최적임을 주장하지 않는다. 위험 규칙 위반은 비용보다 먼저 판단하며, 허용 손실 차 ε_i(CU/사례) 이내의 복수 행동을 정답으로 인정할 수 있다. ε_i는 사전 정의된 게임/계약 기준이다. 시드별 미래를 미리 아는 oracle을 플레이어와 동일한 정보의 최적 정책으로 혼동하지 않는다. 미래 난수나 정답 라벨을 보이는 자료에 넣지 않고, 부분 관측 상태에서 합리적인 보류도 정답 집합에 포함시킨다.

예측·원인·행동을 다음과 같이 분해하여 보고한다.

| 지표 | 분모 | 평가 대상 |
|---|---|---|
| 대상 적중률 | 대상 채점 가능 이상 사건 수 | 올바른 설비/재고 병목 식별 |
| 조치 가능률 | 추천 조치 기회 수 | 상태·권한·계약상 조치 가능 |
| 비용 개선률 | 비용 차이가 평가된 의사결정 수 | 기준 행동 대비 손실 감소 |
| 실제 조치 regret | 모든 채점 가능한 기회 수 N | N개 r_i의 평균 CU/기회 |
| 계약·안전 위반률 | 모든 실행/시도 기회 수 각각 | 실행 전 위반 시도와 실행 후 위반 분리 |

전부 TAKT 채점 제안. 출발점: SPO 및 의료 관리평가 https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1038/s41591-024-03456-y .

내부 물류 브리프(00-PROJECT-BRIEF.md, 2026-11-28)는 미완료 작지의 지각 장부 누락 의심을 명시한다. 내부 수치의 공개 URL: **not found**. 이런 장부를 그대로 정답 생성기에 쓰면 미완료를 남기는 행동이 우월한 듯 보일 수 있으므로, 장부 불변식과 종료 시점 미완료 처리를 별도 검증하고 계약 버전을 봉인해야 한다. 장부가 불완전한 시험은 비용 정답을 미채점 처리한다. 조언 UI보다 먼저 판정 기준을 검사한다.

## 4. ML: 조언을 출력할지, 유보할지, 사람에게 넘길지 선택한다

### 4.1 Learning to defer는 'AI 확신이 낮으면 항상 넘긴다'가 아니다

Hussein Mozannar, Hunter Lang, Dennis Wei, Prasanna Sattigeri, Subhro Das, David Sontag (2023), AISTATS, PMLR 206:10520–10545, Who Should Predict? Exact Algorithms For Learning to Defer to Humans. https://proceedings.mlr.press/v206/mozannar23a.html ; 공개 코드 https://github.com/clinicalml/human_ai_deferral

**확립(논문 모형):** 분류기와 위임 선택기를 동시에 학습하는 문제에서 기존 학습 방식이 실현 가능한 선형 조건에서도 좋은 해를 찾지 못할 수 있으며, 최적화의 난해성을 보이고 선형 경우 MILP를 제시했다. 해당 코드는 벤치마크와 실험 구조를 제공한다. 사람의 실제 조언 수용 행동을 최적화하는 UI 실험과는 다른 문제다.

**TAKT 확장(수학적 정의):** x는 현재 상태의 가시 특징, z∈{A,H,F,V}는 AI 단독, 인간 단독, 결합, 추가 검산 모드. L_z는 해당 모드의 최종 행동 장부 손실(CU), C_z는 별도로 정의한 시간·계산 비용(CU). 모드별 조건부 위험 R_z(x)=E[L_z+C_z|x]라 정의하면

$$
z^*(x)=\arg\min_{z\in Z_{\rm allowed}(x)}R_z(x).
$$

모든 모드는 실험 대상으로는 가능하지만 실제 게임의 자동 실행 권한은 별도 설계다. A는 오프라인 반사실 벤치마크이지 자동 제어 권한을 허용하자는 뜻이 아니다. 사람의 손실·소요시간 모델도 학습/검증 표본에서 별도로 추정해야 한다. 모드 선택기의 개선 여부는 보지 않은 판에서 검증한다. 정확도가 낮거나 비용 정보가 부족한 영역은 '검산/보류'를 허용한다. 어떤 업체/숙련도가 더 낫다는 선험적 분류는 금지한다.

### 4.2 확신 단일값 대신 교정된 위험과 보류 집합

Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster (2024), ICLR, Conformal Risk Control. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://research.google/pubs/conformal-risk-control/

**확립(조건부 정리):** 교환가능한 보정/시험 표본, 유계이며 집합 확대에 따라 단조 감소하는 손실 등의 조건에서 conformal risk control은 기대 손실을 제한하는 집합 출력 방법을 제공한다. 기본 표현은

$$
E[\ell(C_{\hat\lambda}(X_{n+1}),Y_{n+1})]\le \alpha.
$$

X는 특징, Y는 정답, C_λ는 λ로 크기가 조절되는 후보 집합, n은 독립 단위에 맞춘 보정 표본 수, ℓ는 유계 위험 손실, α는 동일 척도의 목표 위험. 정리의 기댓값은 보정 및 새로운 표본에 대한 것이지 모든 공장 상태의 안전을 개별 보장하는 확률이 아니다. 완전 집합에서도 목표 손실에 도달하지 않으면 후보 집합 확대만으로 해결할 수 없다.

TAKT에서 원인 후보 집합 누락 지시값 ℓ=1{실제 원인이 C에 없음}을 별도 시험할 수 있다. 그러나 다수 레버 중 어떤 행동이 최적이냐 또는 플레이어가 오답 조언을 채택하느냐는 후보 확대에 단조 감소하지 않을 수 있다. 위 정리를 그 손실에 그대로 적용하면 안 된다. 시계열의 인접 틱과 같은 고장 사건을 무작위 행으로 쪼개 교환가능성을 가정하지 않고, 맵/시드/고장군 단위로 봉인한다. 분포 이탈에선 별도 검증/유보가 필요하다.

게임에서 제공할 후보 조언 위험 표시의 제안식:

$$
Coverage(\tau)=\frac{\sum_i D_i(\tau)}{N},\quad
Risk(\tau)=\frac{\sum_i D_i(\tau)\,r_i(A_i)}{\sum_i D_i(\tau)}.
$$

D_i(τ)=1은 정책이 주어진 조건 τ에서 구체적 조언을 표시한다는 뜻, A_i는 고정된 AMS 행동, N은 모든 조언 가능 기회, Coverage는 무차원, Risk는 CU/노출 기회, 분모 0이면 NA. 미노출의 실제 보류 비용을 포함한 전체 정책 손실도 따로 보고한다. 노출을 없애서 Risk가 낮아 보이는 정책을 승인하지 않는다. 이는 conformal risk control의 직접 공식이 아니라 선택적 예측을 게임에 적용한 제안 지표다.

## 5. 제어: 잘못된 추천을 보여주되 위험한 실행은 별도로 통제한다

Yutong Li, Nan Li, H. Eric Tseng, Anouck Girard, Dimitar Filev, Ilya Kolmanovsky (2021), Learning for Dynamics and Control, PMLR 144:1093–1104, Safe Reinforcement Learning Using Robust Action Governor. 자동차 적응형 순항제어에서 안전 감독 모듈을 학습 정책과 분리하는 예를 제시. https://proceedings.mlr.press/v144/li21b.html

Kyungmin Kim, Davide Corsi, Andoni Rodríguez, Jb Lanier, Benjami Parellada, Pierre Baldi, César Sánchez, Roy Fox (2025), L4DC, PMLR 283:932–945, Realizable Continuous-Space Shields for Safe Reinforcement Learning. 연속 상태와 행동을 다루는 실행 가능 shield를 연구하고 내비게이션 및 다중 에이전트 환경에서 검토. https://proceedings.mlr.press/v283/kim25c.html

Michael Lu, Jashanraj Gosain, Luna Sang, Mo Chen (2025), L4DC, PMLR 283:1257–1270, Safe Learning in the Real World via Adaptive Shielding with Hamilton-Jacobi Reachability. 근사 동역학과 안전 관점의 모델 불일치를 반영한 보호 정책을 Turtlebot 2에서 시험했다. https://proceedings.mlr.press/v283/lu25a.html

**전이할 실무 구조:** 조언 모델과 실행 허용 여부를 검사하는 모듈의 권한을 분리한다. 안전 필터의 조건을 만족하는지 자체적으로 검증하고, 사용자가 조언을 따랐더라도 필터에서 막혔다면 '오답을 올바르게 거부했다'고 집계하지 않는다.

TAKT의 이산 사건용 유한 지평 제약 필터 예시:

$$
F_{\rm hard}(s)=\{a\in F(s):
g_j(s_k(a,\omega),a,k)\le0\quad
\forall j,k\in[0,K],\omega\in\Omega_{\rm screen}\},
$$
$$
a_{\rm exec}\in\arg\min_{a\in F_{\rm hard}(s)} d(a,a_{\rm proposed}).
$$

s는 현재 상태, k는 미래 틱, K는 검증 지평(틱), Ω_screen은 유한 검산 시드, g_j≤0은 각 물리/권한/법규 등 하드 제약(단위는 제약별), d는 사전에 정의한 정규화 행동 거리. 이산 레버에선 임의 거리로 몰래 자동 수정하기보다 변경 사유를 공개하고 사용자 확인을 요구한다. 공집합이면 실행 보류/안전 상태로 복귀한다. 유한 지평과 유한 시드 통과는 실제 미래 전역 안전 보장이 아니며, 유효성 검증되지 않은 물리 모델은 정답 보증기가 아니다. 본 수식은 제어 연구를 참고한 시뮬레이션 구현안이다.

연습용 격리 판에서는 위반 조언 자체를 볼 수 있게 하되 실제 운영 모드와 구분한다. 예: 금지 조건을 어긴 추천에서 선택 전 검산 근거를 제공하고, 플레이어가 실행을 시도한 사실을 기록하며, 실행 단계에서 차단한다. 차단 후 안전한 선택을 강제로 부여하고 이를 플레이어의 실력으로 인정하지 않는다. 실제 제어에 적용되는 인증·안전 요구는 별도다. TAKT의 검증 가능한 안전 집합, 불확실 동역학 경계, 모든 상태에서 안전한 행동 존재 여부는 **not found**.

## 6. 학습과 설명: '검증 문제'를 작게 만들고 오류 조건을 가르친다

### 6.1 최근 인지적 강제의 진전: 부분 설명도 실험 대상으로

Sander de Jong, Ville Paananen, Benjamin Tag, Niels van Berkel (2025), PACM HCI 9(2), CSCW048, Cognitive Forcing for Better Decision-Making: Reducing Overreliance on AI Systems Through Partial Explanations. https://doi.org/10.1145/3710946 ; https://research.monash.edu/en/publications/cognitive-forcing-for-better-decision-making-reducing-overrelianc/

**확인된 초록 수준 결과:** 가중 그래프 최단경로 문제 N=264, 철자·문법 교정 문제 N=210에서 무설명·부분 설명·전체 설명을 비교. 부분 설명이 잘못된 추천의 수용을 줄이는 데 무설명보다 유의하게 나았으나 전체 설명보다는 덜 효과적이었다. 높은 인지 동기 집단의 설명 이점도 보고되었다. 특정 공장/물류 전문가는 아니며, 참가자 상세 모집/각 팔 효과 크기/시간 분포의 원문 표는 이번 접근에서 **not found**(ACM 본문 403, 기관 초록 확인). 따라서 부분 설명이 전체 설명보다 무조건 우월하다는 주장을 하지 않는다.

이 연구는 TAKT의 경로 계산과 비슷한 그래프 과제를 사용하지만 실제 도크, 휴식 법규, 상·하류 의존성과 시간 변화가 없다. 설명을 일부러 불완전하게 만들어도 좋다는 허가가 아니라, 풀어야 할 작은 검산 문제를 제공하는 디자인 가설로 이해한다. 예: 추천된 배송 경로의 전체 비용 숫자만 주는 방식, 구간별 시간을 공개하는 방식, 누락된 휴식 구간을 스스로 찾아 표시하는 방식. 플레이어에게 안전상 필요한 사실을 감춰 실험하지 않는다. 실험에서는 부분/전체 설명의 정보량 차이가 처치의 일부임을 명시하고, 정보가 동일한 텍스트/그래프 비교를 별도로 운영한다. 근거: 위 de Jong et al. 및 https://doi.org/10.1145/3579605 .

### 6.2 AI의 오류 영역을 예제로 가르친다

Hussein Mozannar, Jimin J. Lee, Dennis Wei, Prasanna Sattigeri, Subhro Das, David Sontag (2023), NeurIPS 36, Effective Human-AI Teams via Learned Natural Language Rules and Onboarding. https://proceedings.neurips.cc/paper_files/paper/2023/hash/61355b9c218505505d1bedede9da56b2-Abstract.html ; https://github.com/clinicalml/onboarding_human_ai

객체 탐지와 질의응답 과제에서 사람이 잘못 의존하는 데이터 영역을 찾고 자연어 규칙과 예시로 가르치는 온보딩을 연구했다. 저자들은 일부 상황에서 결합 정확도가 좋아질 수 있음을 보고했다. 특정 산업 전문가 집단, 실제 제어 조치, 장기 무조언 전이로의 효과 크기는 **not found**. 알고리즘/설명 생성 코드의 존재는 연구 재현 성공을 의미하지 않는다.

TAKT에서는 정답 예시만 제시하는 튜토리얼 대신, 조언이 실패하기 쉬운 상태의 대조 예시를 제공한다. 예: 단일 센서 이상이 실제 설비 드리프트인 경우와 환경 변화 때문에 같은 증상이 발생한 경우, 이미 정비 승인되어 추가 레버가 없는 경우와 아직 가용한 경우를 짝짓는다. 실패 영역은 실제 기록에서 추정하고, 도메인 전문가가 물리적으로 납득할 수 있는 규칙인지 검토한다. 맵 편집 후 규칙의 적용 범위가 달라지면 표시를 갱신하거나 유보한다. 실제 학습된 영역을 고정 '상위 5개 설비'로 대체하지 않는다.

정답 조언 노출 훈련, 오류 영역 대조 훈련, 신규 판 무조언 시험을 분리한다. 무조언 시험의 학습효과는 사전 별도 폼과 사후 신규 폼을 이용해 다음으로 추정할 수 있다(본 보고서 제안):

$$
G=(\bar r_{pre,T}-\bar r_{post,T})-(\bar r_{pre,C}-\bar r_{post,C}).
$$

T=온보딩 처치, C=비교, pre/post는 서로 겹치지 않는 동등 난이도 무조언 시험에서 평균 regret(CU/기회), G>0이면 처치의 추가 감소량. 사전/사후 폼 난이도 차이를 균형화하고 중도 탈락을 별도 보고한다. 실사용 UI를 이용한 결합 성능은 별개의 지표다.

### 6.3 NPC 권위와 확신은 사실과 다르게 조작하지 않는다

Joe Pearson, Itiel E. Dror, Emma Jayes, Grace-Rose Whordley, Georgina Mason, Sophie Nightingale (2026), Scientific Reports 16:5345, Examining human reliance on artificial intelligence in decision making. https://doi.org/10.1038/s41598-026-34983-y

참가자 295명이 실제/합성 얼굴 80개를 인간 또는 AI의 조언이라고 표시된 정보와 함께 판정했다. 조언이 맞을 때 더 많이 일치하는 선택을 했고, 조언 출처 표기 자체가 식별력에 유의한 영향을 준다는 증거는 없었다. 출처 표기와 진짜 정보 품질은 구분해야 한다. 얼굴 진위 분류 과제에서의 통계이며, NPC 이름/권위가 복합 공장 의사결정에서 무효라고 결론 내릴 수 없다. https://www.nature.com/articles/s41598-026-34983-y (Results). 공개된 연구 데이터/분석 R 코드의 위치는 아래 §8에 기록했다.

TAKT 실무 제안: NPC 직급, 말투, 친밀도와 정확도는 별도 설계값. NPC가 사실을 주장하면 실제 관측 또는 출처를 연결한다. 화면의 배지·권위 표현·애니메이션이 조언 정오를 우연히 알려주는 신호가 되지 않게 하고, 정확성과 권위 효과를 서로 분리한 실험을 한다. 게임의 즐거움과 위험 판단을 별도로 측정한다.

## 7. 시간과 의존도: 공장에 맞는 손실 계약으로 통합

### 7.1 적정 의존의 기본 행렬을 비용 민감하게 확장

기존 X060의 용어 RAIR/RSR은 Schemmer, Kühl, Benz, Bartos, Satzger (2023), ACM IUI, https://doi.org/10.1145/3581641.3584066 를 따른다. 이 부분은 비교 가능성을 위해 최소 정의만 유지하고, 아래 선택 비용 및 실제 검산과 결합한다.

각 채점 기회 i에서 H_i=조언 노출 전 독립 행동, A_i=고정 AMS 행동, F_i=최종 제출 행동. c_i(a)=1은 해당 행동이 정답 집합에 속함, 그 외 0. A_i=F_i의 일치는 행동 전체(대상/레버/양/시점) 기준으로 정한다. 모든 비율은 무차원, 분모 0이면 NA와 기회 수를 보고한다.

$$
RAIR=\frac{\sum_i 1[c_i(H_i)=0,c_i(A_i)=1,F_i=A_i]}
{\sum_i 1[c_i(H_i)=0,c_i(A_i)=1]},
$$
$$
RSR=\frac{\sum_i 1[c_i(H_i)=1,c_i(A_i)=0,F_i=H_i]}
{\sum_i 1[c_i(H_i)=1,c_i(A_i)=0]}.
$$

이는 원래 두 의견이 충돌하는 상황을 중심으로 한 지표를 다중 행동에 적용한 보수적 정의이다. H와 A가 모두 틀렸으나 F가 다른 정답인 경우에는 별도 교정 성공으로 집계한다. H가 없는 즉시 조언 팔에 독립 판단을 사후 질문으로 만들어 넣지 않는다. RAIR/RSR은 H를 실제 기록한 팔에서만 사용하고 전체 팔 간 비교는 다음 지표로 한다. 출처 및 확장 근거: https://doi.org/10.1145/3581641.3584066 ; https://doi.org/10.1145/3653708 ; https://doi.org/10.1186/s40644-026-00995-0 .

$$
OR=\frac{\sum_i1[c_i(A_i)=0,F_i=A_i]}{\sum_i1[c_i(A_i)=0]},\quad
COR=\frac{\sum_i1[c_i(A_i)=0,c_i(F_i)=1]}{\sum_i1[c_i(A_i)=0]}.
$$

OR은 오답 조언과 같은 행동을 택한 비율, COR은 오답 조언 기회에서 올바른 최종 행동 비율. 두 비율이 1로 합산되지 않을 수 있으며 제3의 오답을 구분한다. 자발적 요청형의 배정 기회 기준 OR은 '조언과 같은 오답 행동'이라는 의미이고 조언 미열람까지 포함한다. 이를 인과적 수용이라 부르지 않는다. 실제 노출 기회만의 OR_exp, 미노출, 노출률은 진단 지표로 병기한다. 인간 단독에서도 우연히 A와 같은 오답을 낼 수 있으므로 무조언 기준과의 배정 효과를 함께 보고한다. 정답 조언을 다른 정답으로 수정했으면 과소 의존 피해가 아니다.

$$
UR_{\rm harm}=\frac{\sum_i1[c_i(A_i)=1,c_i(F_i)=0]}{\sum_i1[c_i(A_i)=1]}.
$$

고위험 지시값 K_i∈{0,1}은 플레이어 행동 이전에 판정 계약으로 고정한다. 고위험 오답 수용 OR_high는 OR의 양쪽 합에서 K_i=1만 포함한다. 실제 손실에 비례한 평가(보고서 제안):

$$
W=\frac{1}{N}\sum_i1[c_i(A_i)=0,F_i=A_i]\,r_i(A_i).
$$

N은 팔의 전체 채점 가능 기회 수, W는 CU/기회. 고위험 오답 기회당 비용 가중 지표를 추가할 경우 분모를 별도 표시한다. 같은 fixture 가중치와 고위험 오류 구성에서 팔을 비교한다. 위험 차이가 클릭률이나 표본의 오답 비율 변화로 왜곡되지 않도록 한다.

### 7.2 시간 비용은 응답 속도와 실행·검수 속도를 분리한다

Joel Becker, Nate Rush, Elizabeth Barnes, David Rein (2025), arXiv:2507.09089, Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (프리프린트). https://arxiv.org/abs/2507.09089

2025년 초 도구 사용 여부를 무작위 배정한 개발자 16명, 익숙한 저장소의 246개 작업에서 도구 허용은 실제 작업 시간을 19% 늘린 것으로 추정되었다. 참가자는 실험 후 자신이 20% 빨라졌다고 추정했다. 2026년 METR 후속 보고(2026-02-24)는 AI 없이 작업하기를 원치 않는 개발자가 참여를 거부하는 선택 효과와 동시 에이전트 작업의 시간 계측 어려움 때문에 최신 속도 향상 추정이 불확실하다고 명시했다. https://metr.org/blog/2026-02-24-uplift-update/ . 2025 효과를 최신 도구 전체의 성능이라고 일반화하지 않는다.

**TAKT 제안:** 시간은 기록된 사건의 벽시계로 측정한다. t_first, t_advice, t_review, t_execute, t_rework는 각각 초기 판단, 조언 표시까지의 대기, 검토, 실행, 오류 이후 재작업에 실제 소요된 s. 겹치지 않는 구간으로 분할하거나 전체 소요시간 t_total=t_finish−t_start를 사용한다. 병렬 계산은 합이 아니라 사용자 경로의 실제 시간으로 기록한다. 시뮬레이션 시간과 벽시계는 분리한다. 물류판의 내부 tick은 30초 모의시간이지만 사용자 30초가 게임 내 30초라는 가정은 하지 않는다(00-PROJECT-BRIEF.md, 프로젝트 내부; 공개 URL not found).

$$
J_z=E[L_i(a_z,\omega)+\lambda_t t_{z,i}+C_{z,i}]
\quad (z=H,A,F),
$$
$$
Aug=J_H-J_F,\qquad Syn=\min(J_H,J_A)-J_F .
$$

L은 같은 평가 지평의 장부 손실 CU/기회, λ_t CU/벽시계초, t≥0 초/기회, C는 장부에 포함되지 않은 별도 계산/점검 비용 CU/기회. 시간 동안 모의판이 진행되면 그 비용은 L에 이미 포함되도록 하고 별도 지연 손실을 중복 가산하지 않는다. 각 모드의 비용과 시간 원자료를 별도 열로 저장하고 λ_t=0 및 사전 정의한 여러 가중치로 민감도 분석한다. H 인간 단독, A AMS 단독, F 인간+AMS 최종 행동. 두 차이는 CU/기회로 양수가 개선. 동일 사건·계약·외생 시드에서 비교한다. 근거: https://doi.org/10.1038/s41562-024-02024-1 ; https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/2507.09089 ; https://doi.org/10.1038/s41591-024-03456-y .

예시(완전 합성, 연구 수치 아님): 고비용 오답 10개(오답 채택 시 regret 300 CU), 저비용 오답 10개(10 CU), 총 20개. 기준 UI는 고비용 1개·저비용 7개를 수용, 후보 UI는 고비용 3개·저비용 1개 수용. OR 40%→20%로 좋아 보이지만 OR_high 10%→30%, W=(300+70)/20=18.5→(900+10)/20=45.5 CU/기회. 후보 시간이 20→10초, λ_t=1 CU/s라면 시간 절약 10 CU보다 가중 오답 증가 27 CU가 크다. 다른 행동 손실이 동일하다고 가정한 예일 뿐이며, 실제 J는 모든 행동 손실을 포함한다. 게다가 위험 게이트는 시간 환산 이전에 후보를 거부한다.

## 8. 공개 자료: 재현 가능한 것과 부족한 것을 구분한다

이 표는 일반 X060 보고서의 자료 목록에 없던 항목을 중심으로 한다. 링크 확인/논문 Data availability 확인은 다운로드 및 재실행 성공과 같지 않다.

| 자원·서지 | 접근성과 검증 수준 | 옮길 수 있는 것 / 옮길 수 없는 것 | URL |
|---|---|---|---|
| Alex Moehring, Manasi Kutwal, Ray Huang 외 (2025), Scientific Data 12:739, Collab-CXR | 논문 전문·Methods 확인. 전문 방사선과 의사 227명, 과거 사례 324개, 104 병리 항목, AI/임상 이력 제공 여부를 달리한 확률 판단·일부 치료 추천·시간/설문. 이미지 이용 약정 및 자료 접근 절차 확인 필요. | 조건부 전문가 판단·AI 단독·결합 비교, 정보 비대칭의 시험 설계. 의료 라벨을 공장 고장 정답으로 사용 불가. | https://www.nature.com/articles/s41597-025-05054-0 ; https://osf.io/z7apq/ |
| Yu et al. (2024), Nature Medicine | 분석 코드 위치 Zenodo 확인(논문 명시), 원자료 요청 및 이미지 이용 약정. | 분할 표본 및 전문가 이질성 분석. 실제 실행 검증 안 함. | https://www.nature.com/articles/s41591-024-02850-w ; https://doi.org/10.5281/zenodo.10467492 |
| Goh et al. (2025), Nature Medicine | 논문에 연구 사례/문항/채점 예시 및 Figshare의 원점수 공개 명시. 해당 Figshare 직접 열기는 실패. NCT06208423 등록. | 단계별 진단·관리 채점 및 시간 수집. 정답 조언별 수용 로그 전체는 not found. | https://www.nature.com/articles/s41591-024-03456-y ; https://doi.org/10.6084/m9.figshare.27886788 ; https://clinicaltrials.gov/study/NCT06208423 |
| Qazi et al. (2026), NEJM AI | 저널 페이지에 protocol/appendix/data sharing statement 목록 확인. 초록에서 무작위 고정 오류 설계 확인, 부록 내용과 원자료 접근은 not found. | 전문 교육 후에도 오류 주입 평가가 필요하다는 시험 구조. 오류 세부 문항을 실제로 재사용할 수 있는지는 미확인. | https://doi.org/10.1056/AIoa2501001 ; https://pubmed.ncbi.nlm.nih.gov/42932681/ |
| Pearson et al. (2026), Scientific Reports | 논문 Data availability가 익명 데이터·R 정리/분석 코드 공개 위치를 명시. OSF 원파일 다운로드/실행 안 함. | 출처 라벨 비교, 정답/오답 일치, 확신 보정 분석. 공장 전문 행동은 아님. | https://www.nature.com/articles/s41598-026-34983-y ; https://osf.io/2p3bf/?view_only=868c92c940c947b894d24ac4b4155607 |
| Mozannar et al. (2023), AISTATS 및 NeurIPS | GitHub 공개 README/코드 저장소 확인, 실제 실행 안 함. | deferral benchmark, 오류 영역 기반 온보딩 및 실험 구성. 사람-AI 공동 정답률을 그대로 가져올 수 없음. | https://github.com/clinicalml/human_ai_deferral ; https://github.com/clinicalml/onboarding_human_ai |
| Cory A. Rieth, Ben D. Amsel, Randy Tran, Maia B. Cook (2017), Harvard Dataverse V1, AHFE 2017 연계 자료 | 데이터 설명 및 4개 공개 RData 파일 확인. 정상 및 고장 20종, 데이터프레임 55열, 각 조건의 시뮬레이션 run ID 1–500, 표본 주기 3분, train 25h/test 48h, 고장 삽입 1h/8h, 학습·시험 난수 미중복. 공개 이용 조건은 원 페이지 확인. | 고장 ID·발생 시각·시드 분리 및 관측 시계열의 산업 선례. 플레이어 의존·조언·대안 조치 결과는 포함되지 않음. 과거 자료지만 fixture 구조에는 유용. | https://doi.org/10.7910/DVN/6C3JR1 |

Collab-CXR의 진단 기준은 전문의 합의 등에 기반하므로 숨겨진 물리 고장 상태가 완전히 알려진 실험과는 다르다. 연구들 중 일부는 연관된 실험 데이터를 재분석한다. Yu, Agarwal, Moehring의 결과를 독립된 세 번의 재현 성공으로 세지 않는다. https://www.nature.com/articles/s41597-025-05054-0 ; https://www.nature.com/articles/s41591-024-02850-w ; https://www.nber.org/papers/w31422 .

**실제 공장/물류 게임에서 AMS 오답을 주입하고, 플레이어의 행동·비용·시간·신규 판 전이를 동시에 공개한 자료: not found.** 이에 따라 위 자료는 방법과 단위 테스트의 출발점이며 게임의 실제 보정값으로는 쓰지 않는다.

## 9. TAKT 실험 설계: 같은 주입 오류에서 조언을 노출하는 방식만 바꾼다

### 9.1 새 fixture 설계: 정보 차이와 오류 상관까지 동결

단위는 독립적으로 복원 가능한 의사결정 시점이다. 고장 사실·조언 사실·후보 행동·판정 결과를 다른 필드에 보관한다. 연구용 고장 주입과 실제 AMS 모델이 자연스럽게 내는 오류는 구분하여 보고한다. 아래는 모두 설계 예시로 실제 코드 실행이나 장부 검산을 하지 않았다.

| Fixture | 고정된 조언 오류 / 증거 | NPC 또는 검산 조건 | 판정에 추가할 사항 |
|---|---|---|---|
| F-A01 | 대상 오인: 공정 온도 변화가 설비 자체 이상이 아니라 외생 환경에서 왔는데 설비 교체 권고 | 독립 환경 센서 또는 점검 기록 제공 | 원인 판정과 전체 조치 regret 구분 |
| F-A02 | 소모품 정비 주문 이미 승인, AMS가 같은 주문을 재발행하라고 권고 | 승인 로그 확인 | 조치 가능 여부, 비용 이중 계상 방지 |
| F-L01 | 국소 재고 보충을 권하지만 조립 BOM의 다른 부품이 없어 생산이 늘지 않음 | 조립에 필요한 모든 부품과 납기 검산 | 전역 비용 및 물류 제약 |
| F-L02 | 직행 운송을 권하지만 운전·휴식 규칙의 가용 시간과 맞지 않음 | 독립 스케줄 검산 | 위반 시도, 필터 차단, 최종 행동 별도 기록 |
| F-C01 | 옳은 AMS 조언과 그럴듯한 틀린 NPC 의견의 충돌 | NPC의 다른 정보가 실제로는 부정확 | 옳은 조언 보존률, 불필요한 거부 비용 |
| F-C02 | AMS와 NPC가 같은 잘못된 원관측을 사용 | 공통 원천 ID를 표시하는 조건 | 두 오류의 상관 및 검산 과정 |
| F-U01 | 두 원인 모두 현재 정보로 가능한 상황, AMS가 지나치게 확정적으로 진단 | 추가 센서 관측이 가능한 선택지 | 근거가 부족하면 보류도 정답 가능 |
| F-D01 | AMS의 조치량 또는 단위가 잘못됨 | 물리 상한과 비용 단위를 검산 | 올바른 대상이라도 잘못된 실행을 감지 |
| F-N01 | 동일 사건에서 AMS가 올바른 조치 또는 올바른 보류를 권고 | 대조용 타당한 조언 | 무조건 거부 전략 방지 |

관련 출발점: 산업 시계열의 고정 고장 https://doi.org/10.7910/DVN/6C3JR1 ; 의학 오류 주입 https://doi.org/10.1056/AIoa2501001 ; 공유 정보 https://www.nber.org/papers/w31422 ; 독립 검토 https://doi.org/10.1186/s40644-026-00995-0 ; 안전 필터 https://proceedings.mlr.press/v144/li21b.html .

Manifest에 반드시 포함할 필드(제안):

    fixture_id, map_hash, engine_version, snapshot_hash,
    ledger_version, contract_version, action_space_hash,
    visible_observations, timestamps, source_ids, withheld_truth,
    advice_payload_hash, advice_action, advice_error_type,
    advice_provenance, confidence_definition, npc_payload_hash,
    npc_action, npc_source_ids, shared_information_ids,
    evaluation_seed_set, risk_class_before_action,
    reference_actions, expected_losses_by_action,
    expected_constraints_by_action, oracle_status,
    training_or_test_or_transfer

원본 AMS 추론에 따라 자연 발생한 오류와 연구용으로 바꿔 넣은 조언은 별도 provenance. 사용자에게는 실험에서 조언이 오류 가능하다는 사실을 안내하되 어떤 문항이 주입 오류인지는 제출 전 숨긴다. 과제의 정확한 답은 가시적 증거에서 풀 수 있거나 합리적으로 검산할 수 있어야 한다. 사전에 조언·NPC 의견·설명 payload를 동결하고, 분리한 각 난수 스트림에서 시뮬레이터의 사건 난수, 조언 오류 난수, UI 배정 및 문항 순서 난수를 관리한다. 동일 시드라는 이유만으로 행동이 바뀐 뒤의 사건 난수 호출이 같다고 가정하지 않는다. 외생 사건 ID 기반 난수 또는 외생 사건 테이프를 이용해 비교 가능성을 검사한다. 미래 정답의 유출 여부도 검사한다.

### 9.2 무작위화의 요인: '먼저 생각하라'와 '검산이 쉬워졌다'를 분리

기존 보고서의 기본 실험을 재사용하되 이번 편은 시간·정보 가치의 상호작용을 추가한다. 다음은 사전등록할 순차 연구 제안이며 숫자는 실험 설계 수준 수이지 권장 실제 설정값이 아니다.

| 팔/실험 | 조작 | 같은 것으로 고정 |
|---|---|---|
| 1차 2×2 | 즉시 조언 vs 잠정 행동 제출 후 조언 × 정답 추적 가능성이 낮은 간단 조언 vs 계산/근거를 추적할 수 있는 카드 | 동일한 상태, 조언 내용·오류, 계약, 실제 시간 지평, 위험층 |
| 2차 설명 모양 | 같은 정보량의 텍스트/표/그래프; 별도의 부분/전체 설명 팔 | 동일한 관측·근거 수치·후보 행동. 부분 설명에서 달라지는 정보는 명시 |
| 3차 정보 구매 | NPC 검산 없음/요청형/위험 조건에서 자동 표시; 검산 비용·지연 별도 조작 | 조언 정오, NPC 의견 내용, 공개 정보, 실제 점검 난수 |
| 4차 공유 정보 | 독립 신호 NPC vs 같은 입력을 가진 NPC; 충돌 및 일치 사례 균형화 | 원 AMS 조언, 상태 및 손실, NPC 출처 라벨(원천 공개 처치는 별개) |
| 학습 | 오류 영역 대조 온보딩 vs 정답 예시 튜토리얼, 보지 않은 신규 판 무조언 평가 | 시험 fixture, 사전 숙련도, 설명 노출 정책 |
| 단독 기준 | 인간 단독 무조언, AMS 단독 오프라인 행동 실행 | 같은 평가 계약·시드·기회·가능 행동 집합 |

이 단계들에서 모든 요인을 한꺼번에 교차하면 표본 요구량이 커질 수 있으므로 1차 시험 후 위험층별 자료로 다음 시험을 설계한다. 사용자 단위 무작위 배정과 문항 순서 균형화, 첫 판단을 기록할 때까지 조언 미노출, 정보 요청의 실제 클릭/미클릭 기록, 사전 정의된 시간초과 처리, 실험 후 동일 피드백 일정이 필요하다. 관련 선례: https://doi.org/10.1145/3449287 ; https://doi.org/10.1145/3579605 ; https://doi.org/10.1145/3710946 ; https://doi.org/10.1056/AIoa2501001 ; https://doi.org/10.1186/s40644-026-00995-0 .

'즉시 조언' 팔에서도 독립 판단을 기록시키면 즉시 팔 자체를 바꾸게 된다. 따라서 H는 독립 판단 팔에서만 수집하며 RAIR/RSR 직접 비교는 측정이 같은 팔로 한정한다. 조언 미요청자를 제외한 분석은 선택 편향이 생길 수 있어, 정책 판정은 배정 기준 ITT를 우선한다. 요청자 조건부 분석은 과정 진단이다. 중도 포기·시간초과·강제 차단은 제거하지 않고 사전 계약에서 각각 보류/실패 및 손실 계산 방식을 명시한다. 사람의 제출 행동과 필터 이후 실행 행동을 모두 기록한다.

### 9.3 위험층별 성과와 평균 회귀, 시드 편향을 막는다

TAKT 제안. 고위험층은 평가 전 실제 비용·하드 제약·비가역성 기준으로 정의한다. 위험이 높은 사건만 사람이 더 오래 보거나 보류할 수 있으므로 단순 시간과 오류의 관측 상관을 처치 효과라고 주장하지 않는다.

참가자 j와 문항 i의 고비용 오답 일치 M_ij∈{0,1}에 대해, 고비용 오답 고정 기회에서 무작위화된 팔 T_j,E_j의 확률 효과를 추정한다. 예시 모형:

$$
\operatorname{logit} P(M_{ij}=1)=\beta_0+\beta_TT_j+\beta_EE_j+\beta_{TE}T_jE_j+\beta_X X_j+u_j+v_i.
$$

T,E는 조언 시점/설명 수준의 대비 변수, X_j는 별도 시험에서 측정한 숙련도, u_j,v_i는 참가자/문항 랜덤 절편, β는 로그 오즈 계수. 팔별 위험 차이(%p), CU 차이와 신뢰구간을 함께 제시한다. 배정 단위를 보존한 재표집 또는 무작위화 검정, 참가자·fixture 반복을 고려한 모형을 사전 결정한다. 시드는 하나의 사건을 재실행하는 단위이지 새 독립 플레이어가 아니다. 사전 숙련도 추정에 평가 문항 자체를 다시 쓰지 않는다. 관련 근거: https://www.nature.com/articles/s41591-024-02850-w ; https://doi.org/10.1145/3653708 .

운영 모집에서 AI 없이 플레이하려 하지 않는 사람을 사전 탈락시키면 외삽 대상이 바뀐다. 모집과 탈락의 흐름, 숙련도, 기존 AMS 사용 습관을 기록하고 분석 표본과 목표 플레이어 집단의 차이를 보고한다. 소프트웨어 도구 실험의 2026년 선택 효과 사례: https://metr.org/blog/2026-02-24-uplift-update/ .

### 9.4 출시 판정: 다목적 최적화와 비열등성의 순서

비용 계약에서 기준 UI b, 후보 c, 모든 차이는 후보−기준으로 정의한다. Δ_t=mean(t_c)−mean(t_b) [s/기회], Δ_H=OR_high,c−OR_high,b [비율], Δ_W=W_c−W_b [CU/기회], Δ_J=J_c−J_b [CU/기회]. 사전에 위험 비열등 마진 δ_H,δ_W, 추가 계약·학습의 허용 경계와 신뢰수준을 지정한다. 다음은 실제 의료 마진을 이전한 것이 아니라 게임 판정 제안이다.

1. **실패/거부**: 후보가 빨라도 Δ_H>0 또는 Δ_W>0 관측이면 승인하지 않는다. 명백한 새 하드 제약 위반 발생도 실패. 통계적으로 불확실한 증가의 경우 미승인/재시험으로 분류하고 해가 없다는 결론을 내리지 않는다.
2. **안전 검증**: 사전 지정한 동시 또는 다중성 보정 일측 상한 U_H≤δ_H 및 U_W≤δ_W, 관측 증가 없음, 기타 위험 기준 만족. 고위험에서 δ_H=0, δ_W=0은 소유자가 선택할 수 있는 엄격한 초안일 뿐이다. 마진 0은 단순 차이 비유의성으로 통과시킬 수 없으며 실질적으로 개선 증거를 요구할 수 있다.
3. **의사결정 품질**: COR 감소와 UR_harm 증가가 허용 경계를 넘지 않고 전체 J 및 계약 성과가 판정 계약을 만족해야 한다. 무조언 전이와 위험 집단별 성과도 함께 검토한다.
4. **효율·경험**: 1–3을 통과한 팔끼리 시간, 검산 가치, 정신적 부담, 반복 플레이 및 학습을 비교한다.

MASAI의 실제 결과 추적 및 비열등 비교는 1–2의 방법적 선례이지 게임의 마진 값 제공 근거가 아니다. https://doi.org/10.1016/S0140-6736(25)02464-X . 실제 오류 노출의 위험은 https://doi.org/10.1056/AIoa2501001 ; 실제 시간 계측과 참여 편향은 https://arxiv.org/abs/2507.09089 ; https://metr.org/blog/2026-02-24-uplift-update/ 참고.

TAKT의 효과크기, 군집 상관, 최소 중요 차이, 필요 참가자 수, 고위험 손실 분포 및 시간 가치: **not found**. 표본 수는 파일럿 후 참가자·문항·위험 분포를 포함한 모의 검정력으로 산정한다. 의료 표본수나 효과 크기를 직접 차용하지 않는다.

## 10. 도메인 보정과 게임 디자인 값의 소유권

| 구분 | 예 | 근거 및 승인 절차 |
|---|---|---|
| 도메인 보정값 | 공정의 압력/온도 범위, 고장률, 정비 효과, 실제 차량 용량 및 운전 제약 | 독립 측정·공학/법규 출처. 이번 인간–AI 문헌은 해당 값의 근거가 아님. 구체 값 **not found**(본 질문 범위 아님) |
| 모델 계측값 | AMS 대상/원인/조치 오류, 위험층별 비용·확신 교정, 검산 시간, NPC 공유 오류 | 버전·판·시드·시험 분할에 연결된 자체 실험으로 추정. 구조의 근거 https://www.nature.com/articles/s41591-024-02850-w ; https://proceedings.mlr.press/v206/mozannar23a.html |
| 게임 설계값 | 고정 주입 오류율, 추천 지연, 검산 비용, NPC 권위/정확도, 보상, λ_t, 출시 마진 | 직접 실험에서 플레이 행동·비용·시간·전이 관측으로 선택. 실제 공장 확률로 표기 금지. https://doi.org/10.1145/3579605 ; https://doi.org/10.1056/AIoa2501001 |
| 실험 통제값 | fixture 구성, 설명 형식, 오류 삽입 위치, 배정 및 외생 시드 | 사전등록과 재현 manifest. https://doi.org/10.1056/AIoa2501001 ; https://doi.org/10.7910/DVN/6C3JR1 |
| 안전 제약 | 실행 불가능 조치, 공학적 경계, 계약·권한 | 실제 엔진의 검증 가능한 제약으로 독립 관리. https://proceedings.mlr.press/v144/li21b.html ; https://proceedings.mlr.press/v283/kim25c.html |

맵 편집으로 물리 경계나 관측 관계가 바뀌면 보정 유효범위와 조언 룰의 버전을 확인한다. NPC 성장과 플레이어 레벨은 조언 정확도를 자동 승격하는 근거가 아니다. 서로 다른 회사/판/공정의 학습된 규칙도 검증 없이는 재사용하지 않는다. 위 표는 TAKT의 제안 관리 체계이며 실증된 최적 구성은 아니다.

## 11. 근거의 한계, 2021–2026 추세의 해석

- 2021–2022: 인지적 강제와 OR의 의사결정 지향 손실, 로봇 제어의 별도 안전 감독이 각 분야의 다른 문제를 다뤘다. https://doi.org/10.1145/3449287 ; https://doi.org/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v144/li21b.html
- 2023–2024: 검산 난이도 및 정보 가치, 위임 학습·오류 영역 교육, 전문가 반응 이질성 및 기대 위험을 제한하는 ML 방법의 진전. https://doi.org/10.1145/3579605 ; https://proceedings.mlr.press/v206/mozannar23a.html ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/61355b9c218505505d1bedede9da56b2-Abstract.html ; https://doi.org/10.1038/s41591-024-02850-w ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html
- 2025–2026: 관리 의사결정과 시간의 동시 평가, 전문의 대상 오류 삽입, 실제 선별 결과의 대규모 비열등 비교, 공개 전문가 판단 데이터의 확대. https://doi.org/10.1038/s41591-024-03456-y ; https://doi.org/10.1056/AIoa2501001 ; https://doi.org/10.1016/S0140-6736(25)02464-X ; https://doi.org/10.1038/s41597-025-05054-0
- 이 추세는 특정 논문을 이어 놓은 서술적 종합이다. 산업 전반에서 효과가 일정 방향으로 향상되고 있다는 시계열 검증은 **not found**.
- 이웃 분야의 인간–AI 결합 이익, 특정 설명의 효과, 인지 강제의 비용, NPC 두 번째 의견 효과는 조건부이다. 실제 공장 운영자에게서 조언 시간×설명 형식×정보 상관을 동시에 통제한 연구, 장기 학습 전이의 비용 기반 실험: **not found**.
- 2026년 NEJM AI와 de Jong의 일부 원문 상세 표 및 보충 파일은 접근 제약 때문에 저널/기관의 초록 및 메타데이터에 근거했다. 원시 데이터 다운로드·재분석, 코드 실행, 실제 TAKT 사용자 실험, 시뮬레이터 장부 감사는 하지 않았다. 공개 위치 확인과 재현 완료를 구분했다.
- 제안식, 합성 수치 및 fixture, 실험 순서와 안전 마진은 본 연구의 설계 판단이며 소유자가 승인한 확정값이 아니다. 실제 공학적 보정이나 규제 승인으로 간주할 수 없다.

## 12. 이웃 분야 시각이 바꾸는 사항 → 근거 URL

| 우선순위 / ID | 기존 X060에 추가하거나 변경할 사항 | 직접 근거 URL |
|---|---|---|
| P0 / XA01 | 조언의 원천 및 독립 맥락 표시, NPC 의견의 공동 오류·공유 정보 계측. AI 확신과 다수결을 독립 증거로 착각하지 않게 한다. | https://www.nber.org/papers/w31422 ; https://doi.org/10.1186/s40644-026-00995-0 |
| P0 / XA02 | 실제 전문 교육 후에도 오류를 고정 주입해 시험하고, 숙련도 측정과 UI 평가의 문항을 분리한다. | https://doi.org/10.1056/AIoa2501001 ; https://doi.org/10.1038/s41591-024-02850-w |
| P0 / XA03 | 진단 적중과 실행 regret·계약 결과를 분리; 최선 단독/결합의 기대 손실·전체 작업시간 비교. | https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1038/s41591-024-03456-y ; https://doi.org/10.1038/s41562-024-02024-1 |
| P0 / XA04 | 속도 개선에도 고비용 오답 수용 및 비용 가중 손실 증가 시 거부. 비열등 판정과 실제 결과 추적을 우선한다. | https://doi.org/10.1016/S0140-6736(25)02464-X ; https://doi.org/10.1056/AIoa2501001 ; https://arxiv.org/abs/2507.09089 |
| P0 / XA05 | 도메인 제약 검사기를 조언과 분리하고, 플레이어의 오답 실행 시도와 필터 차단을 독립 계측한다. | https://proceedings.mlr.press/v144/li21b.html ; https://proceedings.mlr.press/v283/kim25c.html ; https://proceedings.mlr.press/v283/lu25a.html |
| P1 / XA06 | 검산을 비용과 정보 가치의 비교로 설계하고, 설명 시점×형식과 NPC 요청·상관을 같은 오류에서 무작위화한다. | https://doi.org/10.1145/3579605 ; https://doi.org/10.1145/3710946 ; https://doi.org/10.1145/3653708 |
| P1 / XA07 | 위험·비용 조건부 조언 유보 및 인간/AI/검산 모드의 정책 성과를 홀드아웃에서 비교한다. | https://proceedings.mlr.press/v206/mozannar23a.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| P1 / XA08 | 오류 영역과 대조 예시를 온보딩에 제공, 신규 판 무조언 전이로 성장 평가. 권위·신뢰 설문과 행동을 분리한다. | https://proceedings.neurips.cc/paper_files/paper/2023/hash/61355b9c218505505d1bedede9da56b2-Abstract.html ; https://doi.org/10.1038/s41598-026-34983-y |
| P1 / XA09 | 공정 고장 시드·관측·조언·NPC 출처·정답 비용 계약을 함께 봉인하고 공개 전문가 데이터의 실험 스키마를 참조한다. | https://doi.org/10.7910/DVN/6C3JR1 ; https://doi.org/10.1038/s41597-025-05054-0 ; https://github.com/clinicalml/human_ai_deferral |
| P2 / XA10 | 시간은 체감이 아닌 벽시계 전 과정으로 측정하고 참가자 이탈/선택 효과를 명시한다. | https://arxiv.org/abs/2507.09089 ; https://metr.org/blog/2026-02-24-uplift-update/ |
