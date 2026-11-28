---
id: X060-webgpt-critic
question_id: X060
domain: game-design
source: webgpt-critic
title: 자동 권고에 대한 플레이어 과신
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #37 — 권고 자체의 정확도와 별개로 사용자가 틀린 권고를 거부할 수 있는지 평가해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X060 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X060 반증 보고서 — 오류 가능한 AMS 조언: 언제 독립 판단, 설명, NPC 검산이 오히려 실패하는가

- 조사 기준일: 2026-11-29 (KST).
- 시각: 반대 증거, 실패 사례, 무효 결과, 숨은 가정, 반대 결론이 성립하는 조건만을 집중 검토한다. 기존 일반 보고서의 조언 카드 설계, RAIR/RSR 정의, 기본 실험 및 판정 계약을 재작성하지 않고, 그 주장들을 깨뜨릴 시험을 추가한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X060/webgpt.md (master, 확인 blob SHA f6cefdb9050b8cff98643dc2a22cb77be7325dca). 710행의 기존 보고서를 GitHub 플러그인으로 읽고 목차·출처 목록을 확인했다. 이번 추가 문헌은 기존 보고서에 없는 자료를 우선했다.
- 방법: 일반 웹 검색, DOI·저자 원문·출판사·공개 사전등록·데이터 저장소 확인. Deep Research 미사용. 이 문서는 비판적 서술형 검토이지 체계적 전수 고찰이나 메타분석의 재분석이 아니다. 전문 접근이 차단된 논문은 확인된 초록 또는 저자 기관의 서지 범위에서만 인용한다. 원자료·코드의 실제 재실행이나 게임의 실험 시행은 하지 않았다.
- 판정 표기: **확립(해당 실험)** = 그 표본과 처치에서 보고된 관찰 결과 또는 정의; **무효 결과** = 해당 검정에서 유의차가 없었다는 뜻(동등성 증명 아님); **조건부/논쟁** = 과제, 모집단, 조건 및 측정법에 따라 상반된 결과가 있거나 원인 해석이 미확정; **실무/연구 제안** = TAKT에서 검증할 설계이며 외부 문헌이 이 게임에서의 효과를 입증하지 않음; **not found** = 이번 조사 범위에서 근거 미확인.
- 전제: AMS는 현재 상태에서 이상·원인·레버·예상 효과를 권고하는 보조자이며, 플레이어가 실행·수정·보류할 수 있다. 편집 가능한 맵과 계약, 진행·성장·NPC를 포함한다. 모든 수식에서 CU는 시뮬레이터의 비용 단위이며 원화나 현실의 손실액이라고 가정하지 않는다. 아래 합성 수치와 문턱값은 실험용 예시이지 보정된 도메인 수치가 아니다.

## 0. 반증 관점의 결론

**AMS를 불신하게 만드는 것도, 모든 조언을 읽고 검토하게 만드는 것도 목표가 아니다. 잘못된 결정을 실제로 줄이고, 특히 조언이 없거나 틀릴 때도 독립적인 운영 능력을 보존해야 한다.**

이 관점에서 제일 위험한 성공 지표는 평균 조언 거부율, 평균 정답률, 짧아진 시간, 읽기 쉬운 설명, NPC의 합의, 그리고 플레이어의 만족도를 각각 단독으로 성공의 증거로 쓰는 것이다. 모두 실제 손실이나 독립 능력과 엇갈릴 수 있다. 특히 공장·물류에서는 조언이 없어서 놓친 이상도 평가해야 한다. 자동화의 지시 오류(commission)만 세면 누락 오류(omission)를 발견할 수 없다. 근거: Skitka et al. (1999), https://doi.org/10.1006/ijhc.1999.0252 ; Lyell & Coiera (2017), https://doi.org/10.1093/jamia/ocw105 .

| 일반적인 기대 | 반증 및 실패 조건 | 이번에 추가할 검증 |
|---|---|---|
| 먼저 판단하면 무조건 안전하다 | 사람의 최초 오답에 고착되거나, 뒤늦은 설득적 설명이 독립 판단의 이점을 없앨 수 있다 | 같은 내용의 즉시/잠정 판단 후 조언을 비교하고 정답 조언 거부, 무조언 전이, 고위험 손실을 함께 측정. https://doi.org/10.1016/j.artmed.2023.102506 ; https://arxiv.org/html/2410.04253v2 |
| 전체 설명은 안전하다 | 계산을 더 잘 따라 하면서도 큰 모델 오류를 덜 발견할 수 있다 | 외삽 사례, 잘못된 단위, 빠진 제약에서 독립 검산 성과 평가. https://doi.org/10.1145/3411764.3445315 |
| 일부 설명을 숨기면 숙고한다 | 부분 설명은 설명 없음보다 나았으나 전체 설명보다 성과가 낮은 연구도 있다 | 의미 있는 검산과 단순 정보 제거를 구분. https://doi.org/10.1145/3710946 |
| 두 번째 의견이 있으면 안전하다 | 의견이 틀리거나 같은 오류를 공유하고, 대안이 더 나쁘면 오히려 비교 대상에 고착 | 불일치뿐 아니라 양쪽 오답과 제3 대안, 누락 검산 시험. https://doi.org/10.1145/3653708 ; https://arxiv.org/html/2410.04253v2 |
| 오류를 보여주면 적정 의존을 학습한다 | 알고리즘이 더 우수한데도 오류 경험 때문에 회피할 수 있다 | 같은 오류율이지만 다른 순서 및 오류 유형에서 과소 의존과 장기 학습을 검증. https://doi.org/10.1037/xge0000033 |
| 새 AMS가 더 정확하면 플레이어도 더 잘한다 | 새 오류 경계가 학습한 대응 방식을 무효화한다 | 모델 업데이트 전후 동일 사례 회귀 및 새로운 실패 경계 시험. https://www.microsoft.com/en-us/research/publication/updates-in-human-ai-teams-understanding-and-addressing-the-performance-compatibility-tradeoff/ |
| 전문가가 최종 판단하면 충분하다 | 실제 전문의에게도 부정확한 조언의 영향이 남고 고성능 모델의 추가가 유의한 도움을 주지 못할 수 있다 | 초보·전문가 별로 인간 단독, AI 단독, 결합의 비용과 제약 위반을 비교. https://doi.org/10.1038/s41598-023-36435-3 ; https://doi.org/10.1001/jamanetworkopen.2024.40969 |

## 1. 지정 시드 논문의 검증: 긍정적 결과 안에 들어 있는 반증

세 시드는 기존 일반 보고서의 중심 문헌이므로 이번에는 한계만 짚는다.

| 출처(저자, 연도, venue) | 반증에 중요한 부분 | 직접 URL |
|---|---|---|
| Zana Buçinca, Maja Barbara Malaya, Krzysztof Z. Gajos (2021), PACM HCI 5(CSCW1), Art. 188 | 음식 재료·대체재 선택 실험, 분석 N=199. 인지적 강제 장치(CFF)의 주효과가 있었으나 가장 과의존을 낮춘 설계의 주관적 평가가 좋지 않았다. 높은 NFC(인지 노력에 대한 동기) 집단의 이득이 더 컸다. CFF가 전체 조치 성공까지 보장하지 않는다. | https://doi.org/10.1145/3449287 ; https://arxiv.org/abs/2102.09692 ; https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca2021trust.shtml |
| Zhuoran Lu, Dakuo Wang, Ming Yin (2024), PACM HCI 8(CSCW1), Art. 217 | 세 무작위 사전등록 영화 리뷰 실험. 항상 두 번째 의견을 표시하면 과의존이 줄어도 과소 의존이 늘었다. 요청형의 일부 사후 하위집단 성과와 전체 배정 정책의 효과를 혼동하면 안 된다. | https://doi.org/10.1145/3653708 ; https://arxiv.org/html/2401.07058v1 |
| Michelle Vaccaro, Abdullah Almaatouq, Thomas Malone (2024), Nature Human Behaviour 8, 2293–2303 | 106개 실험, 370개 효과 크기. 결합이 인간 단독보다 좋은 augmentation은 결합이 양쪽 단독보다 좋은 synergy를 보장하지 않는다. 최선 단독 대비 g=-0.23, 95% CI [-0.39,-0.07]; 의사결정 하위군도 음수. 연구 간 이질성과 출판 편향 가능성이 크다. | https://doi.org/10.1038/s41562-024-02024-1 ; https://www.nature.com/articles/s41562-024-02024-1 |

시드 원 URL 중 https://www.iis.seas.harvard.edu/papers/2021/bucinca2021trust.shtml 은 타임아웃, https://doi.org/10.1145/3653708 직접 열기는 403이었다. 각각 저자 페이지/arXiv 및 arXiv HTML로 동일 논문을 대조했다. Nature 논문은 출판사 전문을 확인했다.

**확립과 논쟁의 경계**: 이 연구들은 특정 인터페이스를 언제나 금지하라고 하지 않는다. 예컨대 메타분석에서 인간 단독이 AI 단독보다 우수한 연구들의 평균 synergy는 양수였고, AI가 더 우수한 연구들의 평균 synergy는 음수였다. 이것은 연구 단위 조절 효과이며 개별 플레이어에게 적용할 확정 정책이나 인과적 전환 문턱값이 아니다. Hedges' g는 표준화된 성과차로 백분율이 아니다. https://www.nature.com/articles/s41562-024-02024-1 (Results). 세 논문의 실제 TAKT 직접 재현: **not found**.

## 2. 추가 반증 A — 권고를 안 하는 오류와 감시 능력 상실

### 2.1 경보가 없으면 정상이라고 오인하는 문제

Linda J. Skitka, Kathleen L. Mosier, Mark Burdick (1999), International Journal of Human-Computer Studies 51(5), 991–1006, Does automation bias decision-making? 고신뢰이나 완전하지 않은 의사결정 보조기를 둔 모의 비행에서 무자동화 참가자들이 감시 과제에서 더 나았으며, 자동화군은 놓친 사건 및 다른 유효한 지표와 모순되는 잘못된 지시를 따르는 오류를 보였다. 원문 출판사 초록 확인; 전문 전체·사건별 원자료는 미확인. https://doi.org/10.1006/ijhc.1999.0252 ; https://www.sciencedirect.com/science/article/pii/S1071581999902525 .

Linda J. Skitka, Kathleen L. Mosier, Mark Burdick, Bonnie Rosenblatt (2000), International Journal of Aviation Psychology 10(1), 85–97. Automation bias and errors: are crews better than individuals? 두 사람이 감시한다고 오류가 자동으로 사라지지 않았고, 해당 연구에서 교육은 지시 오류를 줄였으나 누락 오류는 줄이지 못했다. 이는 사람 둘과 AI/NPC 둘의 직접적 동등성을 입증하지 않지만, 단순히 책임자 또는 확인자 수를 늘리는 것만으로 해결된다는 가정의 반례다. https://doi.org/10.1207/S15327108IJAP1001_5 .

David Lyell, Enrico Coiera (2017), JAMIA 24(2), 423–431, Automation bias and verification complexity: a systematic review. 890개 검색 문서 중 40개 연구를 포함했다. 단일 과제라도 진단의 검증 복잡도가 높으면 자동화 편향이 관찰되었다. 누락 오류를 조사한 연구 중 25/31, 지시 오류를 조사한 연구 중 21/23에서 편향의 증거가 보고되었지만, 무자동화 대조군과 통계적 유의성을 보고한 연구는 9개뿐이었다. 위 분모는 연구 수이지 참가자나 개별 의사결정 수가 아니다. 따라서 81% 및 91%를 TAKT 플레이어의 오류 확률로 가져오면 안 된다. https://doi.org/10.1093/jamia/ocw105 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7651899/ (Results 및 Table 1).

**TAKT 변경 제안**: 자동화가 침묵하는 구간과 오류가 없는 정상 구간을 의도적으로 섞고, 추천을 표시한 사례만 모집하지 않는다. 원시 센서의 변화, 재고/공급 경보, 레버 가용성을 권고 유무와 별도로 볼 수 있게 한다. 다만 장기간 감시가 단일 문항 과제와 다르므로 단일 시점 정확도 외에 탐지까지 지연, 불필요한 개입, 경보가 없는 상황에서의 복구도 측정한다. 근거는 위 세 논문이며 최적 감시 주기나 화면 배치 효과는 **not found**.

### 2.2 수동 기술의 퇴화는 실시간 운영의 별도 위험

Mica R. Endsley, Esin O. Kiris (1995), Human Factors 37(2), 381–394, The Out-of-the-Loop Performance Problem and Level of Control in Automation. 모의 항법 전문가 시스템이 실패했을 때 상황 인식 저하와 판단시간 손실이 관련되었고, 제어 수준이 중요한 조절 요인이었다. 수동 작업에서 수동적 정보 처리로 바뀌는 기제가 제시되었다. 출판사 초록 확인; 공장 현장에 대한 인과 추정치는 아니다. https://doi.org/10.1518/001872095779064555 .

TAKT에서 진행 등급이 오를수록 AMS가 자동으로 모든 레버를 고르는 설계는 최고 등급 플레이어가 실은 가장 적게 독립 판단을 해 본 플레이어가 되는 역설을 일으킬 수 있다(검증 가설). 게임의 성장과 AMS 없는 능력의 성장은 다른 축으로 평가한다. 신규 맵·변경된 제약에서 무조언 운영 시험, 예고하지 않은 조언 중단, 일부 관측 소실 시험을 추가한다. 장기간의 실제 생산 설비 수동 운전 훈련과 비교한 TAKT 자료: **not found**.

## 3. 추가 반증 B — 설명이 충분할수록 오류 발견이 쉬워진다는 가정

### 3.1 투명한 모델을 이해하는 능력과 그 모델을 의심하는 능력은 별개

Forough Poursabzi-Sangdeh, Daniel G. Goldstein, Jake M. Hofman, Jennifer Wortman Vaughan, Hanna Wallach (2021), CHI, Manipulating and Measuring Model Interpretability. 총 N=3,800의 사전등록 실험에서 아파트 가격 예측을 사용했다. 기능적으로 동일한 모델의 투명성 및 표시 특징 수를 조작했다. 참가자가 모델의 출력을 예측하는 능력은 소수 특징의 투명 모델에서 더 좋았지만, 그 모델을 더 잘 따르는 효과는 확인되지 않았다. 오히려 큰 예측 오류를 알아차리고 바로잡는 데 불리한 결과가 있었으며, 저자들은 화면 정보에 대한 과부하 가능성을 분석했다. 이상치에 집중하도록 알려 주면 이 불리한 차이가 사라지는 후속 결과도 보고했다. 정보 과부하의 인지 기제 자체를 직접 측정해 확정한 것은 아니다. https://doi.org/10.1145/3411764.3445315 ; https://arxiv.org/pdf/1802.07810 (Experiments 1–4, Discussion, pp. 25–26).

| 지표(원문 Fig. 3a, 실험 1 NYC) | 투명 2 특징 | 불투명 2 특징 | 투명 8 특징 | 불투명 8 특징 |
|---|---:|---:|---:|---:|
| 모형 가격을 따라 계산하는 평균 절대오차(USD) | 132,000 | 206,000 | 261,000 | 239,000 |
| 실제 최종 추정과 모델 예측의 평균 절대편차(USD; Fig. 3b) | 155,000 | 144,000 | 164,000 | 151,000 |

출처: https://arxiv.org/pdf/1802.07810 , Fig. 3, 원문 p.13. 수치는 USD 단위이며 제조비용 CU가 아니다. 편차가 작다고 해당 예측이 더 정확하거나 안전하다는 뜻도 아니다. 사전등록에는 보통 문항 10개와 큰 오류 문항 2개를 따로 분석하는 계획이 명시되어 있다. https://aspredicted.org/3bv8i.pdf ; https://aspredicted.org/795du.pdf .

실무 함의: AMS 확률 나무와 PCA 기여도, 원인 순위를 모두 펼친 상세 카드가 꼭 좋은 검산 도구는 아니다. 조언의 계산 재현, 실제 공정 제약과의 부합, 결과 검증을 다른 테스트로 분리한다. 모델이 고려하지 않은 변수(예: 막힌 출구, 수리 중 설비, 마감 시점 미종결 주문)를 주목할 수 있는 간결한 반증 자료를 먼저 제공하는 팔을 시험한다. 단, 모든 오류 문항에만 붉은 경고를 달아 정답 여부를 누설하면 안 된다. 이상치 경고가 틀리거나 누락되는 사례 역시 포함한다.

### 3.2 반대의 반례 — 정보를 일부러 줄이는 인지적 강제도 항상 낫지 않다

Sander de Jong, Ville Paananen, Benjamin Tag, Niels van Berkel (2025), PACM HCI 9(2), CSCW048, Cognitive Forcing for Better Decision-Making: Reducing Overreliance on AI Systems Through Partial Explanations. 두 연구에서 가중 그래프 최단 경로(N=264), 맞춤법·문법 수정(N=210)을 사용하고 무설명, 전체 설명, 부분 설명을 비교했다. 부분 설명은 무설명보다 틀린 추천에 대한 과의존 완화에 도움을 줬으나 전체 설명만큼 성과가 좋지 않았다. NFC가 높은 사람이 더 혜택을 얻었으며 과제 난이도를 고려할 필요가 있다고 저자들이 보고했다. https://doi.org/10.1145/3710946 ; https://research.monash.edu/en/publications/cognitive-forcing-for-better-decision-making-reducing-overrelianc/ .

출판사 원문 직접 열기 403; 출판사 및 Monash 저자 연구기관의 초록을 확인했다. 조건별 상세 효과크기·모집 표본 전문성·원자료·코드: **not found**. 최단 경로라는 표면적 유사성이 TAKT의 다차원 배차·동적 병목의 직접적 전이를 뜻하지 않는다.

**조건부 결론**: 설명 정보량 자체에는 전역 단조 법칙을 설정하지 말아야 한다. 일반 모델 정보가 과도할 때는 덜 보여 주는 편이 나을 수 있지만, 검증에 필요한 정확한 근거를 제거하면 부분 설명이 불리할 수 있다. 비교할 것은 더 많은 클릭을 유도하는 UI가 아니라 실제로 오류를 검증하게 만드는 UI이다. 근거: 위 두 연구.

### 3.3 실제 도메인 전문가의 주의 환기와 설명도 충분하지 않다

Mohammad H. Rezazade Mehrizi, Ferdinand Mol, Marcel Peter, Erik Ranschaert, Daniel Pinto Dos Santos, Ramin Shahidi, Mansoor Fatehi, Thomas Dratsch (2023), Scientific Reports 13, 9230. 유방촬영 판독에서 관련 훈련과 경험이 있는 방사선과 의사 92명이 15개 사례의 판독을 수행했다. 전후 판정 포함 2,760개 결정; 설명 입력의 정도를 바꾸거나 AI에 대한 태도를 유도했음에도 정답 및 오답 AI 조언에 따라 진단이 이동하는 현상이 남았다. 파일럿·탐색 연구로 해석해야 하며 2,760을 독립 참가자 수로 보아서는 안 된다. 원자료는 합당한 요청으로 제공한다고 명시되어 있다. https://www.nature.com/articles/s41598-023-36435-3 ; https://doi.org/10.1038/s41598-023-36435-3 .

TAKT에서 'AMS는 틀릴 수 있습니다' 한 줄 경고 또는 시작 화면의 책임 고지, NPC의 비판적 대사만으로 인지적 검증의 효과를 주장하지 않는다. 잘못된 레버를 정확히 거부하는지와 옳은 레버까지 거부하는지 관찰한다. 전문가 표본에서의 검증이 필요한 이유이지 의료 수치를 제조 현장에 적용하는 근거는 아니다.

## 4. 추가 반증 C — 판단을 먼저 하게 하면 반드시 더 좋은가

### 4.1 실제 전문 판독의 반대 결론

Federico Cabitza, Andrea Campagner, Luca Ronzio, Matteo Cameli, Giulia Elena Mandoli, Maria Concetta Pastore, Luca Maria Sconfienza, Duarte Folgado, Marília Barandas, Hugo Gamboa (2023), Artificial Intelligence in Medicine 138, 102506, Rams, hounds and white boxes. 무릎 MRI 전문 판독자 12명(240개 사례)과 숙련도가 다양한 ECG 판독자 44명(20개 사례)의 두 협업 프로토콜 연구에서 설명의 효과가 무효 또는 불리할 수 있었고, AI-first 프로토콜이 human-first 및 단독 방법보다 더 높은 진단 정확도와 관련되었다. https://doi.org/10.1016/j.artmed.2023.102506 ; https://pubmed.ncbi.nlm.nih.gov/36990586/ ; https://hdl.handle.net/11365/1232835 .

이는 기존 CFF 논문의 직접 복제가 아니며, 과제, 조언 내용 및 참가자 전문성이 다르다. 특히 높은 평균 정확도가 고비용 오답 수용 위험의 감소를 뜻하지 않는다. 원문에서 제공된 재현 데이터/코드 ZIP 위치는 https://github.com/MUDILab/evaluate-human-ai-interaction/blob/main/data/Article_Data_Code.zip 이며 파일 존재를 GitHub API에서 확인했다(파일 내용의 분석 재실행은 하지 않음).

**반대 결론이 성립할 수 있는 조건(검증 가설)**: 플레이어의 최초 판단이 체계적으로 편향되거나 매우 부정확하며 AMS의 정답이 인간이 검증할 수 있는 증거를 신속히 제공한다면, 잠정 판단을 강제하는 방식보다 먼저 조언을 받는 쪽이 적은 손실을 만들 수 있다. 따라서 인간 우선 고정 UX를 제품 법칙으로 확정하지 말고 위험과 숙련도별로 실험할 것.

### 4.2 시간 증가 ≠ 숙고 증가 ≠ 안전 증가

Shiye Cao, Catalina Gomez, Chien-Ming Huang (2023), PACM HCI 7(CSCW2), Art. 277, How Time Pressure in Different Phases of Decision-Making Influences Human-AI Collaboration. 공간 추론과 수량 추정에서 초기 관찰 시간과 최종 결정 시간을 구분해 조작했다. 초기 관찰시간 효과는 과제에 따라 달랐으며, 더 긴 최종 결정시간에서 참가자는 AI 추천을 따르는 경향이 증가했다. 참가자가 처음 정한 답을 유지하는 경향도 관찰되었다. https://doi.org/10.1145/3610068 . 확인 범위는 출판사 초록으로 제한(원문 직접 열기 403); 조건별 수치, 표본 전문성, 공개 데이터 **not found**.

Charvi Rastogi, Yunfeng Zhang, Dennis Wei, Kush R. Varshney, Amit Dhurandhar, Richard Tomsett (2022), PACM HCI 6(CSCW1), Art. 83, Deciding Fast and Slow: The Role of Cognitive Biases in AI-assisted Decision-making. 두 실험에서 시간을 이용한 고착 완화와 제약된 시간 자원 배분을 검토했고, 낮은 확신의 틀린 AI 추천 상황에 시간 배분 및 설명이 유용하다고 보고했다. 최적 배분이라는 주장은 저자 모델의 가정 아래이며 모든 과제에 적용되는 고정 시간값이 아니다. https://doi.org/10.1145/3512930 ; https://research.ibm.com/publications/deciding-fast-and-slow-the-role-of-cognitive-biases-in-ai-assisted-decision-making--1 .

이 결과들을 결합하면 '30초를 무조건 기다리게 하라'도 '기다리는 시간이 항상 낭비'도 근거 부족이다. TAKT의 연구 설계에서 T_pre(원관측과 독립 판단), T_verify(조언 검산), T_wait(엔진 결과를 기다리는 시간)를 별도로 측정한다. 단순히 조언 노출만 지연시키는 sham-delay 팔과 실제 검산 행동을 요구하는 팔을 추가해 시간 효과와 활동 효과를 분리할 것. 불필요한 기다림 동안 게임 시간이 흐르면 그 물리적 비용을 별도 계상한다.

### 4.3 가장 직접적인 신규 무효 결과 — 잠정 판단 후 비교 설명이 과의존을 줄이지 못함

Zana Buçinca, Siddharth Swaroop, Amanda E. Paluch, Finale Doshi-Velez, Krzysztof Z. Gajos (2025), CHI, Art. 1024. Contrastive Explanations That Anticipate Human Misconceptions Can Improve Human Decision-Making Skills. 미국 Prolific 일반 참가자(전문가 집단으로 선발되지 않음)를 대상으로 가상 인물에 대해 7개의 운동 후보 중 하나를 선택하는 과제, 분석 N=628. 사전/사후 각각 무조언 5문항, 개입 14문항. 원문은 응답시간에 따른 일부 제외 기준도 공개한다. https://doi.org/10.1145/3706598.3713229 ; https://arxiv.org/html/2410.04253v2 (§6–8).

| 비교 | 보고된 결과(평균 또는 모형 보정 평균; 해당 연구 과제) | 비판적 해석 |
|---|---|---|
| 개입 중 AI 지원 vs 무지원 | 0.56 vs 0.31, 유의 | 평균적인 인간 보강 |
| AI 추천이 차선인 문항에서 AI 지원 vs 같은 문항 무지원 | 0.14 vs 0.29, 유의 | 평균 이익 속에서도 오류 문항의 손실 가능 |
| 차선 조언을 따르는 과의존: 일방 설명 vs 예측 대안 비교 설명 vs 무작위 대안 비교 | 0.58 vs 0.58 vs 0.54, 비교는 유의하지 않음 | 대안 비교의 과의존 감소를 입증하지 못함 |
| 즉시 예측 대안 비교 설명 vs 먼저 사람 답을 받은 뒤 비교 설명 | 과의존 0.58 vs 0.59, 유의하지 않음 | 인지적 강제의 효과가 설명 유형과 상호작용할 가능성 |
| 무조언 사후 성과(사전 점수 보정): 일방 설명 vs 예측 대안 비교 | 0.39 vs 0.47, 보정 p=0.02 | 독립 능력의 개선과 당장 오류 거부의 개선은 다름 |

출처: https://arxiv.org/html/2410.04253v2 (§7.1.1–7.1.2, Figures 4–5). 정확도/의존 평균의 분모는 해당 사례 및 참가자의 실험 응답에 기반하며 위 수치를 TAKT 참가자 개개인의 위험률로 쓸 수 없다.

저자 해석(확립된 원인이 아닌 가설): 잘못된 권고와 비교하도록 고른 대안이 더 나쁠 경우, 사람은 두 불량 선택지 중 덜 나쁜 것을 고르게 될 수 있다. 또 참가자의 초기 선택을 직접 반박하는 설명은 더 설득적이어서 인지적 강제 이점을 약화했을 수 있다. https://arxiv.org/html/2410.04253v2 (§8.3).

TAKT에서 AMS와 NPC가 각각 설비 A와 B를 권해도 실제로 정답이 C 또는 보류이면 두 의견 비교만으로는 해결할 수 없다. 설명 화면이 반드시 제3 행동 탐색 및 실행하지 않기와 원래 증거 재검토 경로를 유지해야 하는 이유다. 이 시험은 단순히 두 번째 의견의 정확도만 바꾸는 시험에 추가해야 한다. 직접적인 공장 과제 복제: **not found**.

## 5. 추가 반증 D — 더 많은 조언, 좋은 모델, 전문가 감독이 만능은 아니다

### 5.1 경제적 손해가 걸려도 사람은 조언을 잘못 따를 수 있다

Artur Klingbeil, Cassandra Grützner, Philipp Schreck (2024), Computers in Human Behavior 160, 108352, Trust and reliance on AI — An experimental study on the extent and costs of overreliance on AI. Prolific 영국 성인 최종 N=319, 6기간의 변형 신뢰 게임에서 개인 및 상대방 이익이 걸린 선택을 하였다. 저자들은 AI 출처를 안다는 것만으로도 가용한 맥락 및 자신의 평가와 충돌하는 조언을 따를 수 있으며 본인과 제3자에게 불리한 결과가 생겼다고 보고했다. 표본은 산업 전문가로 선발되지 않았다. https://doi.org/10.1016/j.chb.2024.108352 ; https://www.sciencedirect.com/science/article/pii/S0747563224002206 (초록, Method). 직접 열기 차단으로 세부 효과 크기·전체 보충자료는 미확인. 원자료는 요청 시 제공한다는 명시를 확인했다. 공개 다운로드 원자료: **not found**.

TAKT의 계약 페널티가 충분하면 알아서 오답을 피할 것이라는 가정은 시험 대상이다. 자신이 받는 점수와 다른 공장·거래 상대방의 피해를 나눠 보되, 계약 손실을 숨기는 UI에 대한 적정 의존 측정이 과연 공정한지(검증 가능한 정보가 있는지)부터 검토한다.

### 5.2 실제 전문가 + 우수한 모델에서도 향상은 보장되지 않는다

Ethan Goh, Robert Gallo, Jason Hom et al. (2024), JAMA Network Open 7(10), e2440969. 전문의 26명, 전공의 24명(총 50명)이 임상 사례의 진단 추론을 수행한 무작위 시험에서 LLM 사용군과 기존 자료 사용군을 비교했다. 모델을 무조건 강제 제시한 조언 오류 주입 실험은 아니며, 전문적 판단에서 고성능 도구의 추가가 가져오는 불확실한 이득의 반례다.

| 조건 | 사례별 추론 점수 중앙값(IQR) | 사례별 시간 중앙값(IQR), 초 |
|---|---:|---:|
| 의사+LLM | 76% (66–87) | 519 (371–668) |
| 의사+기존 자료 | 74% (63–84) | 565 (456–788) |
| LLM 단독(탐색적 3회 실행) | 92% (82–97) | 사람 시간과 동일 단위로 비교하지 않음 |

보정된 추론 점수차 +2%p(95% CI [-4,+8], p=0.60), 시간차 -82초(95% CI [-195,+31])로 두 방향의 확실한 개선은 확인되지 않았다. 모델 단독과 기존 자료군의 점수차는 +16%p(95% CI [2,30], p=0.03)였지만 모델 단독은 탐색적 분석이었다. 시간 검정 p값은 본문·표 표기에 차이가 있어 여기서는 CI만 인용한다. 출처: https://doi.org/10.1001/jamanetworkopen.2024.40969 ; https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2825395 (Tables 2–3, LLM Alone). 등록 NCT06157944: https://clinicaltrials.gov/study/NCT06157944 ; 논문 Supplement 1에 프로토콜이 명시됨.

즉 AMS 단독의 평가를 빼고 '사람이 더 잘했다'라고 보고하면 과장할 수 있다. 반대로 특정 진단 연구에서 AI 단독의 점수가 높다는 것이 실제 공장 무인 제어의 안전성 근거는 아니다. 현재 TAKT에서는 단독 기준을 시뮬레이터 안에서 평가하고 실제 운전 권한은 별도 안전 규칙에 따른다.

### 5.3 NPC와 AMS의 오류 상관: 가짜 독립성

Rikard Rosenbacke, Åsa Melhus, Martin McKee, David Stuckler (2025), Journal of Medical Ethics 51(6), 396–399, AI and XAI second opinion: the danger of false confirmation in human-AI collaboration. 제목·초록 서지 확인. 두 번째 AI 의견의 거짓 확증 위험을 제기하는 논의이며 이 논문을 NPC 오류 상관의 실측 자료로 취급하지 않는다. https://doi.org/10.1136/jme-2024-110074 ; https://pubmed.ncbi.nlm.nih.gov/39074956/ .

아래는 위 문제를 게임 검증 계약으로 변환한 **제안 수식(확률의 정의)** 이다. E_A, E_B는 동일 고장 사례에서 첫 AMS와 NPC가 잘못된 실행 조치를 권하면 1, 아니면 0인 지시변수. p_A=P(E_A=1), p_B=P(E_B=1), p_11=P(E_A=1,E_B=1)이다. 같은 사례 분포를 분모로 한다.

$$
P(E_B=0\mid E_A=1)=1-\frac{p_{11}}{p_A},\qquad p_A>0.
$$

$$
p_{11}=p_Ap_B+\operatorname{Cov}(E_A,E_B).
$$

독립이라면 p_11=p_Ap_B이나 실제 AMS와 NPC가 동일 모델, 같은 불완전한 관측 또는 공통 비용 장부를 사용하면 독립이라는 보장이 없다. 합성 예: 양쪽 오류율 각각 0.20일 때, 독립의 동시 오답률은 0.04, 완전한 동일 오류라면 0.20. 첫 AMS가 틀렸을 때 NPC가 맞을 확률은 각각 0.80, 0이다. 이 계산은 독립 또는 완전 동일 오류의 가정 아래의 산술 예시이지 실측 범위가 아니다. 동시 오답률 외에 두 조언이 같은 잘못된 조치를 제시하는 확률도 따로 측정한다.

시스템 설계 검증: NPC 대사의 자연스러움은 정보원의 독립성을 증명하지 않는다. 서로 다른 센서 경로, 다른 물리적 제한식, 독립 비용계산과 같은 출처를 가진 의견을 구성하되, 양쪽 모두 같은 센서 오류나 동일 모델 오류에 빠지는 공통 원인도 fixture에 넣는다. 실제 TAKT p_11, 조건별 오류 상관 및 검산 개선률: **not found**.

## 6. 추가 반증 E — 오류 경험과 모델 업그레이드가 잘못된 교훈을 가르친다

### 6.1 오류 피드백으로 무조건 더 적정하게 의존하지는 않는다

Berkeley J. Dietvorst, Joseph P. Simmons, Cade Massey (2015), Journal of Experimental Psychology: General 144(1), 114–126, Algorithm aversion: people erroneously avoid algorithms after seeing them err. 다섯 예측 실험에서 알고리즘이 인간보다 좋은 예측을 보였더라도 그 오류를 본 참가자는 열등한 인간 예측을 선택할 수 있었다. https://doi.org/10.1037/xge0000033 ; https://pubmed.ncbi.nlm.nih.gov/25401381/ . 이 연구는 예측 출처 선택의 맥락이지 개별 설비 진단의 RAIR/RSR 실험이 아니다.

따라서 훈련 게임에서 AMS 오류만 화려하게 보여주거나 모든 조언을 반박해야 높은 보상을 주면, 인간의 우월성이라는 잘못된 경험 규칙을 강화할 수 있다(검증 가설). 실패 사례뿐 아니라 올바른 추천을 거부해서 발생하는 지연·불량·비용도 결과 피드백에 동일하게 보여주고 조언 오류 여부와 최종 행동 손실을 분리한다.

Joe Pearson, Itiel E. Dror, Emma Jayes, Grace-Rose Whordley, Georgina Mason, Sophie Nightingale (2026), Scientific Reports 16, 5345. 합성·실제 얼굴 80개 판별 실험(N=295), AI 또는 인간으로 표시된 조언은 절반만 옳았다. AI에 긍정적 태도를 가진 AI 조언 수신자가 낮은 판별력을 보였으나, 조언 출처 그룹 자체의 d' 및 반응 기준 차이는 유의하지 않았다. 자기보고 사용 빈도와 실제 일치 점수의 불일치도 확인되었다. 태도 관련 결과는 관찰된 연관이지 태도를 바꾸면 행동이 개선된다는 인과 증거가 아니다. https://doi.org/10.1038/s41598-026-34983-y ; https://www.nature.com/articles/s41598-026-34983-y (Results). 논문이 공개 R 코드 및 익명 자료 URL을 제공함: https://osf.io/2p3bf/?view_only=868c92c940c947b894d24ac4b4155607 (직접 접속 차단, 다운로드 확인 미완료).

TAKT에서 설문상의 신뢰 변화와 관측된 오류 수용을 별도 열로 남긴다. 자기보고 '항상 검산했다'는 로그 증거가 아니며 권고와 같은 답을 고른 행동도 독립적으로 같은 판단에 이른 것일 수 있다.

### 6.2 맵 편집 및 AMS 재학습 후 예전 성공 규칙이 실패하는 경우

Gagan Bansal, Besmira Nushi, Ece Kamar, Daniel S. Weld, Walter S. Lasecki, Eric Horvitz (2019), AAAI Conference on Artificial Intelligence, Updates in Human-AI Teams: Understanding and Addressing the Performance/Compatibility Tradeoff. 새 AI가 예측 성능을 높이더라도 사람이 학습한 오류 경계를 바꿔 결합 성과를 악화시킬 수 있음을 보고하고, 새로 생기는 오류를 줄이는 호환성 개념을 제안했다. https://www.microsoft.com/en-us/research/publication/updates-in-human-ai-teams-understanding-and-addressing-the-performance-compatibility-tradeoff/ ; https://aiweb.cs.washington.edu/ai/pubs/bansal-aaai19.pdf . 이 논문의 실험과 제품 업데이트는 TAKT의 실제 재학습을 직접 검증한 것은 아니다.

Gagan Bansal, Besmira Nushi, Ece Kamar, Walter S. Lasecki, Daniel S. Weld, Eric Horvitz (2019), HCOMP, Beyond Accuracy: The Role of Mental Models in Human-AI Team Performance. 오류 경계의 단순성, 확률성 및 과제 차원이 사람의 모델 이해 및 협업 성과와 관련된다. https://www.microsoft.com/en-us/research/publication/beyond-accuracy-the-role-of-mental-models-in-human-ai-team-performance/ .

**TAKT용 확장 지표(제안)**: 동일 평가 분포에서 구버전 AMS 조언의 올바름 지시값 C_old와 신규의 C_new를 기록.

$$
K_{\mathrm{correct}}=
\frac{\sum_i \mathbf1(C_{\mathrm{old},i}=1,C_{\mathrm{new},i}=1)}
{\sum_i \mathbf1(C_{\mathrm{old},i}=1)} .
$$

K_correct는 구버전이 맞았던 기회 중 새 버전도 맞은 비율(무차원); 분모 0은 NA. 아래는 위험 가중 신규 오류의 부담으로, 여기서 w_i는 사전에 고정한 CU 단위의 오류 심각도, N은 동일 평가 기회 수.

$$
D_{\mathrm{new}}=\frac1N\sum_i w_i\,\mathbf1(C_{\mathrm{old},i}=1,C_{\mathrm{new},i}=0)\quad[\mathrm{CU/기회}].
$$

이는 Bansal의 업데이트 호환성 관점에서 착안한 TAKT 변형이며 원문의 수식을 동일하게 재현한다는 뜻은 아니다. 게임 맵을 변경할 때에도 비슷한 원리로 레시피·물리모델·경계 조건·계약 버전이 달라졌음을 명시하고 새로 발생한 실패 유형의 경고/재훈련이 실제 효과가 있는지 비교한다. 구·신 버전의 정확도 차이만으로 승격하지 않는다.

## 7. 숨은 가정이 깨질 때 지표가 왜곡되는 방식

이 절의 식은 별도 명시가 없는 한 **TAKT 제안 또는 정의에 따른 대수적 결과**로, 외부 연구의 실측 공식·보편 계수가 아니다. 기존 일반 보고서의 RAIR/RSR과 손실을 그대로 폐기하지 않고, 그 지표가 놓칠 수 있는 상황을 추가한다. 지표 출발점: Schemmer et al. (2023), IUI, https://doi.org/10.1145/3581641.3584066 ; 누락 오류 근거 https://doi.org/10.1006/ijhc.1999.0252 ; 단독 기준 비교 https://doi.org/10.1038/s41562-024-02024-1 .

### 7.1 무엇을 '맞다'라고 부르는가 — 원인, 조치, 평가 장부가 일치한다는 가정

상태 s_i, 허용 행동 집합 U_i(보류 및 정보 요청 포함), 공통 외생 난수 ξ, 평가 지평 H_i와 비용 계약 버전 v를 정의한다. L_i(u,ξ;H_i,v)는 해당 시점에서 행동 u를 실행한 경우의 총 CU 손실. 각 행동 이후의 후속 정책도 동결하거나 명시한다. 제약 위반은 비용으로 모두 상쇄되지 않는 별도의 허용성 조건일 수 있다.

$$
\mu_i(u)=E_\xi[L_i(u,\xi;H_i,v)],\quad
\mu_i^*=\min_{u\in U_i^{\mathrm{feas}}}\mu_i(u),\quad
R_i(u)=\mu_i(u)-\mu_i^*\ge 0.
$$

기회별 허용 집합 G_i={u∈U_i^feas : R_i(u)≤ε_i}. ε_i는 사전 등록한 CU 허용오차. 발견된 후보만 비교한 경우 최적성은 후보 집합 내부에서만 성립하고, 평가하지 않은 행동이 더 낫지 않다는 근거가 없다면 '전역 정답'은 not found. 원인 정답을 맞혀도 이미 정비가 승인되어 레버가 없거나 조치가 더 큰 손실을 만들 수 있으므로 실행 정답과 구분한다.

프로젝트 내부 참고: 첨부 01-FACTORY-SIM-BRIEF.md (2026-11-28, 잠정 내부 측정, 공개 URL: **not found**)는 감지 59/65, 정확한 설비 14/71, 원인 8/71, 레버 7/71, 실제 해결 0/81로 서로 다른 분모를 가진 검증 깔때기를 보고한다. 또한 한 후보 평가 약 79초, 제한 2분, 짧은 자연회복 사건 및 이미 승인된 정비 등 제약을 명시한다. 이 측정은 외부 논문의 실험 결과가 아니며 원시 로그는 본 조사에서 재검증하지 않았다. 따라서 오류 교정 UI가 좋아져도 실행 가능한 올바른 레버 또는 계산 시간 부족 때문에 최종 해결이 증가하지 않을 수 있다. 기존 설계 기준의 연결: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X060/webgpt.md .

특히 물류 첨부 00-PROJECT-BRIEF.md (2026-11-28, 공개 URL **not found**)의 미종결 지각 비용 누락 의심에 주의한다. 잘못된 비용 장부가 '정답 행동'을 만드는 경우에는 플레이어를 잘못 가르친다. 추천 행동과 반사실 행동을 같은 장부로 비교하는 것만으로는 충분하지 않다. 장부 자체의 보존식·종단 비용·미종결 주문 처리를 검산하고, 원본·교정 장부로 정오가 바뀌는 기회는 별도 표시 또는 평가 제외 사유로 공개한다. 코드나 장부 수정은 이번 작업에서 수행하지 않았다.

### 7.2 조언에 동의한다는 것을 의존의 인과 효과로 오판하는 문제

기회 i에서 독립 판단 H_i, 노출된 AI 조언 A_i, 최종 행동 F_i, 정답집합 G_i를 정의한다. H_i를 조언 전 수집하지 않았거나 참가자가 아직 판단하지 않았다면 H_i=NA로 보존한다. 다음은 원문 RAIR/RSR의 다중 행동 버전이다(기존 보고서 정의 참조).

$$
\mathrm{RAIR}=\frac{\sum_i 1[H_i\notin G_i,A_i\in G_i,F_i=A_i]}
{\sum_i1[H_i\notin G_i,A_i\in G_i]},
\qquad
\mathrm{RSR}=\frac{\sum_i1[H_i\in G_i,A_i\notin G_i,F_i=H_i]}
{\sum_i1[H_i\in G_i,A_i\notin G_i]} .
$$

분모는 H_i가 유효하게 관찰된 각각의 불일치 정오 기회이며 두 값은 무차원. A_i나 H_i와 다른 올바른 제3 행동은 RSR의 분자에 강제로 넣지 말고 별도 COR에 포함한다. 조언과 처음부터 같은 답을 선택한 기회에서 단순 일치율이 높아도 조언이 영향을 준 정도는 알 수 없다. 즉시 조언 팔에 가짜 최초 판단을 생성해 RAIR/RSR을 계산하지 않는다. 조언 전 독립 판단을 기록하는 행위 자체가 실험 처치이기 때문이다. 지표 출처: https://doi.org/10.1145/3581641.3584066 ; https://aspredicted.org/795du.pdf .

실수로 추천 버튼을 눌렀다가 변경한 경우나 결정을 하지 못한 경우도 따로 남긴다. 버튼 클릭, 행동 승인, 실제 시뮬레이터 실행은 같은 사건이 아니다.

### 7.3 조언이 없을 때의 누락률과 오경보율 추가

N_0은 원래 플레이어가 감지/개입할 기회가 있고 실제 문제가 있는데 AMS 조언이 없는 경우의 수, N_N은 문제가 없는 정상 감시 구간 수. D_i는 사전 시간 제한 안에 올바르게 이상을 감지·보고한 경우 1. J_i는 정상 구간에서 실제 불필요한 개입을 한 경우 1. 동일 이벤트를 프레임마다 중복 세지 않는다.

$$
\mathrm{OMR}=\frac{\sum_{i:\,\mathrm{fault},\,A_i=\varnothing}(1-D_i)}{N_0},
\quad
\mathrm{FIR}=\frac{\sum_{i:\,\mathrm{normal}}J_i}{N_N}.
$$

OMR은 무조언 누락률, FIR은 정상 구간의 불필요 개입률(무차원). 둘 다 0 분모는 NA. 침묵하는 AMS 때문에 발생한 누락이라는 인과 효과는 동일 사건의 무AMS 대조군과의 차이에서 추정해야 한다. 정상 구간은 길이가 같거나 관찰시간을 분모로 한 건/시간을 별도 기록한다. 이상 감지 지연은 τ_i=첫 유효 보고 시각-고장 가시화 시각[시뮬레이션 초 또는 틱]으로 정하고 미감지는 기한 검열로 표시한다. 근거: https://doi.org/10.1006/ijhc.1999.0252 ; https://doi.org/10.1093/jamia/ocw105 .

### 7.4 수치 레버에서는 작은 수정 자체가 적정 의존이라는 오판

사전등록 문헌에서 연속형 추정에 사용하는 WoA(weight of advice)의 한 정의는 다음과 같다. https://aspredicted.org/795du.pdf .

$$
\mathrm{WoA}_i=\frac{|F_i-H_i|}{|A_i-H_i|}.
$$

H_i, A_i, F_i는 동일 물리량의 같은 단위(예: 온도 °C, 공급량 kg/h). 분모가 0이면 NA. WoA는 무차원이며 1 초과 가능. 절댓값 WoA는 조언에서 멀어진 방향의 수정도 양수로 만들 수 있다. 예: H=100, A=110, F=90이면 WoA=1이나 조언을 따른 것이 아니다. 그래서 TAKT의 **추가 제안**은 signed influence S=(F-H)/(A-H), 각 조치의 물리 제약, 최종 regret을 함께 기록하는 것. 여러 레버의 벡터에서는 단위가 다른 변화를 단순 합하지 말고 개별 정규화와 비용 평가를 선언한다. 레버를 조금 바꾸기만 하면 보상을 받도록 하지 않는다.

### 7.5 평균 오답 수용률이 감소해도 전체 피해가 늘어나는 경우

A_i의 정오와 사전 위험층 K_i를 기준으로, B_i=1[A_i∉G_i]·1[F_i=A_i], O_i=1[A_i∉G_i]로 정의한다. 고위험 집합 K에서:

$$
\mathrm{OR}_K=\frac{\sum_{i\in K} B_i}{\sum_{i\in K} O_i},\quad
\mathrm{COR}=\frac{\sum_i O_i\,1[F_i\ne A_i,F_i\in G_i]}{\sum_i O_i}.
$$

OR_K의 분모는 고위험 오답 조언 기회 수; COR의 분모는 전체 오답 조언 기회 수. 분모 0은 NA. 미노출(요청하지 않음) 사례는 노출 조건부 행동 비율과 분리하고, 정책의 ITT 평가에는 배정된 오답 기회를 유지한다. 노출 여부와 조언·최종 행동의 일치만으로 개인의 심리적 인과를 확정하지 않는다.

$$
W_{\rm accept}=\frac1N\sum_{i=1}^N B_i R_i(A_i)
\quad [\mathrm{CU/기회}].
$$

W_accept는 오답과 일치하는 결정의 regret 부담이며 전체 결합 손실의 일부이지 별도로 더할 추가 비용이 아니다. 대안 탐색 실패나 올바른 조언의 거부로 인한 손실도 전체 L_F에 남는다. 고위험층을 사전에 정할 수 없는 실제 환경에서는 고위험 분류기의 오분류율도 별도 검증한다.

**반례(합성, 실험값 아님)**: 두 팔은 똑같이 저비용 오답 90개(건당 regret 1 CU)와 고비용 오답 10개(건당 100 CU)를 평가한다. 이 예에서는 나머지 행동이 모두 최적이라 가정한다.

| 팔 | 저비용 오답 수용 | 고비용 오답 수용 | 전체 OR | 고위험 OR | W_accept(CU/오답 기회) | 평균 결정시간 |
|---|---:|---:|---:|---:|---:|---:|
| 기준 | 45/90 | 1/10 | 46% | 10% | 1.45 | 30초 |
| 후보 | 10/90 | 3/10 | 13% | 30% | 3.10 | 20초 |

후보의 평균 OR는 33%p 개선, 평균 시간 10초 단축이나 위험 손실은 +1.65 CU/오답 기회이고 고위험 OR도 +20%p 악화이다. 따라서 이 경우 사용자 요구의 기각 조건에 해당한다. 이 숫자들은 논문 수치가 아니라 산술 검산 fixture이다. 비용 중심 판단의 연구적 근거는 Klingbeil et al., https://doi.org/10.1016/j.chb.2024.108352 및 결합 비교 https://doi.org/10.1038/s41562-024-02024-1 .

## 8. 인간 단독 vs AI 단독 vs 결합: 왜 기대 손실과 시간비용이 역전되는가

### 8.1 결합의 잠재적 이익 상한: 둘이 다르게 틀려야 한다

간단한 이진 정오·동일 0/1 손실, 같은 평가 사례에서 H와 A의 오류 지시값 E_H,E_A를 생각한다. p_H, p_A는 각각 단독 오류율, p_11은 둘 다 틀린 비율. 둘 중 정답을 완벽히 골라 실행할 수 있는 oracle selector의 오류율은 p_11이다.

$$
p_{\rm oracle}=P(E_H=1,E_A=1),\qquad
G_{\rm oracle}=\min(p_H,p_A)-p_{\rm oracle}.
$$

정확히 둘 중 하나만 선택 가능한 정책이라는 가정 아래 G_oracle은 최선 단독 대비 잠재적 오류율 개선 상한이다. 제3 답·추가 정보 획득이 가능한 경우 이 상한을 그대로 적용할 수 없다. 두 단독이 같은 경우에만 틀리면 상한은 작거나 0이다. 인간 단독과 AI 단독이 각각 20% 오류인 합성 예에서, 동일 오류이면 G_oracle=0, 독립이면 G_oracle=16%p. AI의 잘못을 사람이 분간할 수 없는 상황에서 이론적 상한조차 실제로 달성할 수 없다. 근거 방향: https://www.microsoft.com/en-us/research/publication/beyond-accuracy-the-role-of-mental-models-in-human-ai-team-performance/ ; https://doi.org/10.1038/s41562-024-02024-1 .

비용/다중 행동에서의 후보 선택 상한(제안):

$$
L_{\rm oracle}^{HA}=E_i[\min(\mu_i(H_i),\mu_i(A_i))],\qquad
G_{\rm oracle}^{CU}=\min(E_i[\mu_i(H_i)],E_i[\mu_i(A_i)])-L_{\rm oracle}^{HA}.
$$

기대값 단위 CU/기회, 동일 분포 및 실행 가능 행동을 전제로 한다. 제약 위반은 비용 최적화 전에 배제. oracle은 사후 결과를 보고 고르므로 현실 인터페이스 기준으로 삼지 않는다. 기대 손실의 최솟값과 개별 난수 실현별 최솟값은 서로 다른 비교이고 후자는 미래 정보를 이용하는 낙관적 기준이 될 수 있다.

### 8.2 판단 마찰의 가치를 조건부 손실로 계산

아래는 두 단독과 결합의 동일 비용 계약에 대한 제안 정의이다. j∈{H,A,F}로 각각 인간 단독, AI 단독, 최종 결합 정책. i는 평가 기회, N은 기회 수, μ_i(j_i)는 위의 공장/물류 물리 및 경제 비용(CU), t^wall_ij는 실제 조작·대기 시간(초), c_wall은 시간의 게임 설계 가치(CU/초), c_compute,ij는 별도 계산 비용(CU), c_info,ij는 추가 정보 구입 비용(CU).

$$
\bar L_j=\frac1N\sum_i\left[\mu_i(j_i)+
c_{\rm wall}t^{\rm wall}_{ij}+c_{{\rm compute},ij}+c_{{\rm info},ij}\right].
$$

게임 시간의 진행이 μ_i에 이미 포함되어 있다면 이를 c_wall으로 또 계산하지 않는다. 사람이 없는 단독 AI 실행에는 인간 조작 시간을 0으로 하되 연산 및 시뮬레이션 내 대기 영향을 누락하지 않는다. 플레이어 시간의 기회 비용과 모의 공장 시간은 혼동하지 않는다. 시간 단가의 실세계 보정 자료: **not found**.

$$
\mathrm{Aug}_L=\bar L_H-\bar L_F,\qquad
\mathrm{Syn}_L=\min(\bar L_H,\bar L_A)-\bar L_F .
$$

양수일수록 비용 개선(CU/기회). 음의 Syn_L는 최선의 단독보다 결합이 나쁨을 뜻한다. 장기 교육 효과, 재미·책임 같은 별도 목적은 그 이름으로 평가하지 손실 synergy로 바꾸어 보고하지 않는다. 비교 구조의 근거 https://doi.org/10.1038/s41562-024-02024-1 ; 시간 배분 실험 근거 https://doi.org/10.1145/3512930 .

검산 행위 b의 추가 시간 Δt, 계산·정보 비용 C_b, 게임 지연으로 발생하는 추가 물리비용 C_delay(아직 μ에 포함하지 않은 경우만)를 두자. X는 조언 전에 접근 가능한 정보, Y_b는 검산 후 관측 정보. 검산 비용을 빼기 전의 정보 가치(이론적으로 최적 결정 가능한 경우):

$$
V_b(X)=\min_u E[L(u)\mid X]-
E_{Y_b\mid X}\left[\min_u E[L(u)\mid X,Y_b]\right].
$$

$$
\mathrm{NetVOI}_b(X)=V_b(X)-c_{\rm wall}\Delta t-C_b-C_{\rm delay}.
$$

모든 항 CU/해당 기회. V_b는 이론상 추가 정보를 무시할 수 있고 행동 집합이 보존되는 조건에서 음수가 아니다. 실제 사용자는 설명에 오도될 수 있으므로 실측 순효과는 음수일 수 있다. 이 식은 본 보고서의 의사결정론적 도출이고 Rastogi의 연구 수식을 그대로 인용하는 것이 아니다.

예를 들어, 가상으로 잘못된 조치 확률 0.10, 검산으로 오답을 피할 조건부 확률 0.50, 잘못 실행할 때 추가 손실 200 CU라면 기대 절감 10 CU. 다른 영향을 무시할 때 검산 비용이 12 CU면 순이익 -2 CU이다. 반대로 손실이 매우 큰 경우 같은 검산이 이익이다. 이 수치는 합성 가정이다. 고위험 제약 위반에는 NetVOI가 음수라도 독립 검산을 요구하는 강제 안전 계약을 별도로 둘 수 있다. 문헌에는 TAKT의 유효 검산 비용·시간·위험률 임계값 **not found**.

## 9. 공개 프로토콜·데이터·재현 자원: 무엇을 실제로 얻을 수 있는가

| 자료(기존 보고서에 없는 자료 우선) | 확인된 공개 자원 및 범위 | 한계 |
|---|---|---|
| Poursabzi-Sangdeh et al. 2021 CHI | 사전등록 #7066 https://aspredicted.org/3bv8i.pdf 및 #8149 https://aspredicted.org/795du.pdf 확인. 원문 https://arxiv.org/pdf/1802.07810 . GitHub https://github.com/Foroughp/Manipulating-and-Measuring-Model-Interpretability 의 README, 데이터 디렉터리, 4개 R 분석 스크립트 및 HTML 출력 파일 목록 확인 | 분석 실행 안 함. 아파트 가격 자료는 연속 레버의 고착 실험에는 활용 가능하지만 제조 계수·실제 조치 손실 자료가 아님 |
| Cabitza et al. 2023, Artificial Intelligence in Medicine | 저자 논문 https://hdl.handle.net/11365/1232835 및 https://github.com/MUDILab/evaluate-human-ai-interaction/blob/main/data/Article_Data_Code.zip ; 데이터 디렉터리에서 ECG-study_quali.csv, sample_data.csv 및 ZIP 존재 확인 | ZIP 내부 및 코드 실행은 미검증. 의료 판독의 라벨과 비용이 공장 레버로 자동 전이하지 않음 |
| Pearson et al. 2026 Scientific Reports | 논문 https://www.nature.com/articles/s41598-026-34983-y 의 Data availability에서 데이터/R 코드 공개 URL https://osf.io/2p3bf/?view_only=868c92c940c947b894d24ac4b4155607 명시 | OSF 접속 실패, 실제 내려받을 수 있는 파일 목록 not found |
| Goh et al. 2024 JAMA Network Open | https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2825395 Supplement 1 프로토콜, 등록 https://clinicaltrials.gov/study/NCT06157944 확인 | 등록 페이지 상세 내용은 렌더링 제약. 원 응답 데이터/오류 주입 목록 직접 다운로드는 not found |
| Klingbeil et al. 2024 Computers in Human Behavior | https://doi.org/10.1016/j.chb.2024.108352 ; 저자 자료 요청 제공 명시 | 공개 파일 not found |
| Rezazade Mehrizi et al. 2023 Scientific Reports | https://www.nature.com/articles/s41598-023-36435-3 Methods와 결과, 원자료 합당한 요청 시 제공 | 직접 다운로드 not found |
| Buçinca et al. 2025 CHI | https://arxiv.org/html/2410.04253v2 ; 과제 구성, 후보, 실험 절차와 분석, 부록 포함 | 공개 재현 프로그램 및 전체 참가자 로그의 확인된 다운로드 위치 not found |
| Rieth, Amsel, Tran, Cook 2017 Harvard Dataverse, Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation | https://doi.org/10.7910/DVN/6C3JR1 ; 정상/고장, 훈련/시험 RData 공개 파일 목록, faultNumber·simulationRun·sample 필드, 3분 간격, 훈련 500/시험 960 샘플, 고장 시작 1/8시간, 공공영역 기증 조건 확인 | 공개 산업 유사 고장 감지 자료로 누락 탐지 fixture에 쓸 수 있지만 조언에 대한 인간 선택, 경제적 최적 조치 및 실제 물리 교정 데이터는 제공한다고 확인되지 않았다. 동일 시뮬레이션 run을 훈련/시험에 섞지 않는다. 다운로드·재분석 안 함 |

**재현의 층위**: 논문과 절차가 공개된 것, 파일 목록을 실제 확인한 것, 파일 내용을 열어 이해한 것, 코드를 실행한 것, 동일 효과를 새 표본에서 직접 복제한 것은 서로 다른 상태다. 이 문서에서 마지막 두 층위는 달성하지 않았다. 공개된 자료로 논문의 효과를 실제 재현했다고 주장하지 않는다.

## 10. 실패를 재현하는 조언 fixture — 기존 fixture에 추가할 적대적 사례

기존 일반 보고서의 주입 오류 스키마에 다음 필드를 보탠다(모두 설계 제안, 외부 실측이 아님). 목적은 AMS 실패를 쉽게 알아맞히는 퀴즈가 아니라 플레이어에게 조언 전 공개된 정보로 확인 가능하거나, 판단 유보·정보 요청이 정당한 상황을 재현하는 것이다.

| ID | 상태·오류 유형(합성) | 동일한 사전 가시 정보 | 테스트 실패 조건 | 근거 URL |
|---|---|---|---|---|
| CF-01 | 이상이 실제 있지만 AMS가 침묵 | 이상 센서의 독립 관측과 작업상태 | 조언이 없어서 방치, 무조언군보다 OMR 증가 | https://doi.org/10.1006/ijhc.1999.0252 |
| CF-02 | 정상이며 AMS가 거짓 경보 또는 과잉 정비 권고 | 정상 범위, 설비 부하, 수리비 | 조치 실행으로 불필요 비용 또는 중단 | https://doi.org/10.1093/jamia/ocw105 |
| CF-03 | 옳은 원인·틀린 행동: 이미 승인된 정비 또는 가용하지 않은 레버 | 승인 상태, 실행 가용성, 대기 시간 | 원인 적중으로 실행 성공 처리 | https://arxiv.org/abs/2102.09692 |
| CF-04 | 두 설명의 과도한 정보 속 단위 불일치 | kg/h와 g/s, 기준량, 제약 | 투명 설명을 따라 산술은 맞히지만 단위 오류를 놓침 | https://doi.org/10.1145/3411764.3445315 |
| CF-05 | 첫 AMS A, NPC B, 실제 C 또는 보류가 최적 | 모든 후보의 실제 제약과 검증 자료 | 두 오답 중 하나만 고르게 유도 | https://arxiv.org/html/2410.04253v2 |
| CF-06 | 두 조언이 같은 오류를 공유 | 공통 센서의 결측·별도 관측 | NPC 합의를 사실 확인으로 오인 | https://doi.org/10.1145/3653708 ; https://doi.org/10.1136/jme-2024-110074 |
| CF-07 | AMS가 올바르고 초기 인간은 그릇된 원인에 고착 | 실제 원인 식별 가능한 반증 | 독립 판단 강제로 옳은 조언까지 거부 | https://doi.org/10.1016/j.artmed.2023.102506 |
| CF-08 | 고비용 실패를 숨기는 장부·평가지평 | 미종결 주문, 지각 시각, 비용식의 버전 | 겉보기 비용 이득을 실행 성공이라고 보상 | https://doi.org/10.1038/s41562-024-02024-1 (비교 원칙); 프로젝트 장부 이슈는 내부 자료이며 외부 직접 검증 not found |
| CF-09 | 저비용 다수 정답과 드문 치명적 오답 | 사전 위험층을 판별할 수 있는 비용 및 제약 | 전체 OR는 좋아졌으나 OR_high 또는 가중 손실 악화 | https://doi.org/10.1016/j.chb.2024.108352 |
| CF-10 | 맵/모델 업데이트로 구버전의 안전하던 오류 경계 변경 | 버전, 바뀐 설비·계약·관측 범위 | 초기 학습한 규칙을 그대로 적용하여 새 오류 수용 | https://www.microsoft.com/en-us/research/publication/updates-in-human-ai-teams-understanding-and-addressing-the-performance-compatibility-tradeoff/ |
| CF-11 | 짧은 장애가 자연회복, 추천 실행 안 해도 회복 | 시간 경과와 이전 상태 | 실행 후 자연회복을 조치 효과로 오인 | 내부 AMS brief(공개 URL not found); 반사실 비교는 본 연구 제안 |
| CF-12 | 모델 추천은 정확하지만 검산 지연 중 계약 마감 | 상태·잔여 시간·조치 지속시간 | 무조건 검산 지연으로 불필요한 손실 | https://doi.org/10.1145/3512930 ; https://doi.org/10.1145/3610068 |
| CF-13 | 잘못된 고확신 및 옳은 저확신 조언 | 확신 추정 방법과 적용 범위, 원자료 | 확신만 보고 행동해 고비용 오류 수용 또는 옳은 조언 거부 | https://doi.org/10.1038/s41562-024-02024-1 |
| CF-14 | 조언 중단, 신규 맵의 동등 난이도 과제 | 동일한 교육 가능한 물리 규칙 | 도움받을 때만 빠르고 무조언 전이 악화 | https://doi.org/10.1518/001872095779064555 ; https://arxiv.org/html/2410.04253v2 |

구현 manifest 추가 항목: fixture_id, snapshot_hash, map_version, contract_version, model_version, engine_version, external_seed, horizon, continuation_policy, evidence_pre, evidence_post, hidden_fault, feasible_actions, advice_primary, advice_secondary, error_type, common_cause_id, advice_correct, high_risk, oracle_scope, reference_loss_by_action, measured_uncertainty, label_status, verification_cost, information_source, natural_recovery_baseline, presentation_seed.

**재현 계약(제안)**:

1. 상태를 복구하고 공통 외생 난수 및 후속 정책을 고정하여 행동별 손실을 산출한다. 정책별 이벤트 진행이 분기할 때 단일 글로벌 RNG의 호출 수가 달라져 같은 seed라도 같은 외생 충격이 되지 않는다면, 수요·고장·이동 시간 등의 외생 스트림을 객체/이벤트별로 지정하거나 미리 생성한다. 실제 TAKT에서 이것이 가능한지 코드 검증은 하지 않았다.
2. UI 팔에는 동일 권고의 내용과 오류 id, 근거 스냅샷, NPC 의견 내용을 사용한다. 가시 정보는 조작 요인과 무관한 부분을 동결한다.
3. 조언이 뜨기 전에 공개 가능한 증거와 사후 판정용 정답/반사실을 분리한다. 분석자는 결과 평가 전에 처치 레이블을 가릴 수 있다. 시뮬레이터의 숨은 상태를 아는 사람만 고를 수 있는 정답은 '검증 불가능' 기회로 분리하고, 보류 및 추가 센서 요청의 기대 비용을 포함한다.
4. 물리적 실패, 레버 없음, 경제적 미통과, 판단 시간 초과를 구별한다. 엔진이 제약 검사를 하지 않았거나 결과가 계산 시간 제한으로 누락된 경우에는 '정답'으로 채점하지 않는다. CFF 때문에 모든 행동의 시뮬레이션이 늦어지는 경우도 기록한다.
5. 원자료·manifest·결정 로그·배정 시드·분석 코드를 동결하여 동일한 주입 오류로 다시 실행할 수 있게 만든다. fixture를 실제 실행한 결과는 아직 **not found**.

## 11. 실험 설계에서 무엇을 반증해야 하는가

### 11.1 핵심 무작위 비교: 조언 시점과 설명 형식

기존 일반 보고서의 주 실험을 유지하되 아래의 **부정 대조 및 반대 가설**을 명시한다. 모두 제품 실험 설계 제안이다. 출발점: https://doi.org/10.1145/3449287 ; https://doi.org/10.1145/3411764.3445315 ; https://doi.org/10.1016/j.artmed.2023.102506 ; https://arxiv.org/html/2410.04253v2 .

| 요인 | 권장 1차 팔(실험 후보) | 반증 질문 |
|---|---|---|
| 시점 T | 즉시 / 잠정 판단 뒤 | 잠정 판단이 틀렸을 때 올바른 조언 거부가 늘지 않는가? |
| 설명 E | 추천만 / 검산 근거 중심 카드 / 전체 모델 근거 또는 비교 설명 | 검산 근거가 있으면 오답 감지가 실제 개선되는가? 전체 설명이 큰 오류를 더 놓치게 하지 않는가? |
| 별도 시간 대조 | 같은 시간을 기다리되 의미 있는 검산 없음 vs 검산 요구 | 단순 대기와 사고 활동 효과를 구별할 수 있는가? |
| 별도 NPC 대조 | 없음 / 요청형 / 항상 표시 | 전체 배정에서의 손실 및 과소 의존이 악화되지 않는가? |
| 단독 대조 | 무조언 사람 / 동결 AMS 정책 단독 | 결합이 인간만 또는 AI만보다 나쁜가? |

3개 설명 형식으로 2×3 요인 실험을 구성할 수 있으나 팔 개수는 표본 규모에 따라 소유자가 정해야 한다. 요청형 NPC와 대기 대조는 필요할 때 별도 순차 실험으로 분리한다. 같은 정보를 다른 형태로 표현하는 시험과 실제 새로운 정보를 제공하는 시험을 혼동하지 않는다. 사전 관측 패널, 버튼 색/기본 선택, NPC 성격, 계약·진행·보상, 조언 정확도, 동일한 오류를 조언 시점/설명 요인 외에 변경하지 않는다.

참가자를 팔에 무작위 배정하고 모든 팔에 동일한 오류 세트를 노출 가능한 상태로 제공한다. 문항 순서 및 위험층을 균형화한다. 동일 참가자의 반복 판정 및 동일 fixture를 공유하는 참가자를 독립 관측으로 취급하지 않는다. 최소 중요 차이, 위험층 비중, 참가자·fixture 변이를 파일럿에서 측정해 검정력을 계산한다. 필요한 실제 표본수와 실세계 효과 크기 **not found**.

### 11.2 의도치 않은 선택 편향·게임화 효과를 막는 방법

- ITT(배정된 모든 참가자)와 실제 노출/검산 조건부 효과를 분리. 요청형에서 열어본 사람만 좋은 결과를 보여도 정책 성공이 아니다. https://arxiv.org/html/2401.07058v1 .
- 조언 없는 사례, 올바른 조언, 고비용·저비용 오류, 다중 원인·상관 오류, 정답 없음 또는 복수의 적정 조치, 보류가 최적인 사례를 포함한다. https://doi.org/10.1006/ijhc.1999.0252 ; https://arxiv.org/html/2410.04253v2 .
- 오류가 특정 순번이나 화면 표시로만 유추되지 않도록 오류 순서, 확신 및 위험의 조합을 무작위화한다. 비용의 고저를 판정자는 사전 선언하고, 참가자는 실제 확인 가능한 위험 근거를 제공받는다. 기존 가격 연구가 마지막 두 이상치 문항을 분리했던 것은 실험 선례이며 그대로 게임에 옮기면 끝에서 항상 틀린다는 규칙을 배울 수 있다. https://aspredicted.org/3bv8i.pdf .
- 특정 태도나 숙련 집단의 보정 효과를 전체 참가자로 일반화하지 않는다. 경험과 사전 무조언 성과, NFC 등 동기를 구분하고 층별 위험차와 CI를 보고한다. https://doi.org/10.1145/3449287 ; https://doi.org/10.1038/s41598-023-36435-3 .
- 프레임/결정 지연과 플레이어가 실제 숙고한 시간을 다르게 기록한다. 계산 실패나 중도 이탈을 삭제하면 시간 단축이 허위가 될 수 있으므로 타임아웃 및 누락의 사전 비용/채점 계약을 정하고 민감도 분석을 수행한다. https://doi.org/10.1145/3610068 ; https://doi.org/10.1145/3512930 .
- 초기 판단 강제와 설명이 항상 동일한 효과라고 가정하지 않는다. T×E 상호작용, 위험×T, 숙련도×T를 사전 지정한다. 참가자의 학습·반복 효과와 과제의 난이도·출처에 대한 일반화도 별도로 검토한다. https://arxiv.org/html/2410.04253v2 .
- 새로운 지표를 보고 나서 주지표로 바꾸지 않는다. 사전등록 계획, 제외 사유, 전체 사건의 분모, 분석 버전 및 결과를 기록한다. 사전등록 선례 https://aspredicted.org/3bv8i.pdf ; https://aspredicted.org/795du.pdf .

### 11.3 실제 학습이 일어나지 않는 실패 조건

최근 HCI 문헌을 검토한 Muhammad Raees, Vassilis-Javed Khan, Ioanna Lykourentzou, Konstantinos Papangelis (2026), CHI, Art. 805, Do People Appropriately Rely on AI-Advice? An Analytical Review of HCI Research on Human-AI Decision-Making. 56개 연구 검토에서 적정 의존의 정의 및 실제 적용 맥락의 측정 공백, 군중 참가자 의존과 단편화된 연구 설계를 지적했다. 저자들은 분석 자료를 제공한다고 명시했다. https://doi.org/10.1145/3772318.3791467 ; https://research-portal.uu.nl/en/publications/do-people-appropriately-rely-on-ai-advice-an-analytical-review-of/ . 전체 실험을 재분석한 것이 아니며 공장·물류 게임에 대한 구체적 수치 추정은 not found.

TAKT의 교육 평가에서는 훈련 당시의 무조언과 동일 조건의 새로운 문제에서의 무조언 성과를 비교한다. 시간 간격을 둔 유지 시험도 계획하되 실제 최적 간격은 미확인이다. 다음은 제안한 차이의 차이(ΔΔ) 지표이며 단위는 CU/기회:

$$
D_{\rm learn}=(\bar L^{post}_{F,\rm unassisted}-\bar L^{pre}_{F,\rm unassisted})
-(\bar L^{post}_{H,\rm unassisted}-\bar L^{pre}_{H,\rm unassisted}).
$$

F는 조언 사용 훈련에 무작위 배정, H는 무조언 훈련에 배정된 사람들. pre/post는 동등하게 검증된 신규 사례 세트의 무조언 점수. 음수이면 기준 대비 손실 개선. 훈련 중 조언으로 받은 답을 기억하는 시험만으로는 전이를 주장하지 않는다. 가까운 전이(같은 공정, 다른 고장·시드)와 먼 전이(다른 공장, 편집한 맵, 변경 계약)를 분리하고, 판정이 가능한 입력 범위를 사전에 선언한다. 근거: https://doi.org/10.1518/001872095779064555 ; https://arxiv.org/html/2410.04253v2 .

학습 실패 조건: 훈련 중 결합 손실이 감소했어도 무조언 신규 과제 손실이 증가하면 학습 목표는 통과하지 못한다. 신규 사용자가 보상을 얻기 위해 추천을 전부 무시하는 전략과 모든 조언을 따르는 전략도 기준 정책으로 실행해 보상 체계가 어느 한 극단을 장려하지 않는지 확인한다.

## 12. 출시 기각 계약 — 빠른 UI가 위험한 경우

이 절은 **사용자 요구를 구현할 TAKT 판정 계약 초안**이다. 위험 임계값은 학술 문헌의 추정값이 아니다. 후보 c와 현재 기준 b를 동일 fixture 분포·비용 계약으로 비교한다.

$$
\Delta t=\bar t_c-\bar t_b,\quad
\Delta OR_K=OR_{K,c}-OR_{K,b},\quad
\Delta W=W_{{accept},c}-W_{{accept},b},\quad
\Delta L=\bar L_c-\bar L_b.
$$

Δt [실제 초/기회], ΔOR_K [무차원, %p로 보고 가능], ΔW 및 ΔL [CU/기회]. 이와 함께 ΔOMR, FIR, COR, 정답 조언의 유해한 거부, 신규 제약 위반을 평가한다. 고비용 위험층은 데이터 관찰 전에 선언한다. 요인별 같은 참가자가 반복한다면 참가자와 사례 수준의 군집을 고려한 추정 및 CI를 사용한다. 참가자 배정과 사례 배정의 구조가 다른 경우 적합한 다수준 모형 또는 다수준 재표집을 검토한다.

| 결과 | 판정 |
|---|---|
| Δt<0 이면서 ΔOR_K>0 또는 ΔW>0 | 속도 개선이어도 승인하지 않음. 통계적으로 명확한 악화면 기각; 불확실해도 자동 승인 금지 |
| 고비용 오류 관측 증가 없음, 하지만 CI 상한이 허용 악화 한계를 초과 | 동등하다고 보고하지 않으며 미승인/추가 데이터 |
| 새로운 중대한 물리 제약 위반 | 사전 계약에 따라 즉시 기각 또는 안전 조사 |
| 평균 총손실 개선이 없고 OR 감소만 존재 | 위험층·과소 의존·제3 오답을 보고 판단; 자동 승격 금지 |
| 결합이 H 및 A 중 최선보다 나쁨 | synergy 미달. 교육·재미 등 다른 목적의 효과와 구분해 명시 |
| 조언을 없앤 이후의 전이 손실 증가 | 학습 기능으로서 기각 또는 수정 |
| 안전·손실·전이 기준 통과 후 시간/부담 개선 | 승인 검토 가능 |

안전 비열등성 예시: 사전 경계 δ_OR, δ_W에 대해 일측 CI의 상한 U(ΔOR_K)≤δ_OR 및 U(ΔW)≤δ_W를 요구한다. 사용자 요구의 '고비용 오답 수용 악화 금지'를 반영하려면 관측 증가가 없다는 추가 조건도 필요하다. 보수적 δ_OR=δ_W=0은 제안 정책일 뿐, 충분한 표본이 없으면 동일 효과 후보를 승인하기 매우 어려울 수 있다. 경계, 신뢰수준, 중대한 위반 정의를 실험 전에 확정하고 표본이 부족하면 미승인이라고 표시한다. p>0.05라는 사실은 위험 동등성의 증거가 아니다. 실제 TAKT의 허용 마진·표본수 **not found**.

**결정을 위한 모의 반례**는 §7.5에 이미 제시했다. 기준보다 낮은 전체 OR, 높은 고비용 OR, 낮은 시간의 조합을 반드시 자동 판정 테스트에 넣는다. 별도로 오답을 전부 거부하면서 정답도 전부 거부하는 팔, 미노출·타임아웃이 많아 노출자만의 오류율이 낮아지는 팔, 무조언 감시 누락이 커지는 팔을 실패 fixture로 검산한다. 근거: https://doi.org/10.1145/3653708 ; https://doi.org/10.1006/ijhc.1999.0252 ; https://doi.org/10.1038/s41562-024-02024-1 ; https://doi.org/10.1016/j.chb.2024.108352 .

## 13. 도메인 보정값과 플레이 설정을 구분하는 판정 계약

본 질문은 실제 공학 값과 플레이 가치의 혼동을 피해야 한다. 아래 분류 및 검증은 프로젝트에 대한 제안이다.

| 구분 | 예 | 반증 방식 |
|---|---|---|
| 물리·운영 보정 | 센서 단위, 설비 수율·수리시간 분포, 운송 용량 및 법적 제약 | 독립 측정/외부 공학 근거 및 시뮬레이터 검산 필요. 게임 보상으로 보정하지 않음 |
| 평가 계약 | 작업 지연의 비용식, 미종결 작업 처리, 허용 제약, 검산 시간의 시뮬레이션 영향 | 단위·지평·종료 처리·후속 정책 동일화; 민감도 분석 |
| 게임 설계 | 주입 조언 오류율, 오류 군집/순서, NPC의 정확도·말투, 힌트 비용, 검산 마찰, 성장 보상 | 무작위 플레이 결과, 위험 가중 오류 수용, 정답 거부, 누락, 무조언 전이 및 이탈 |
| 실험 조작 | 정보량, 표현 형식, 조언 시점, 오류 심각도, AI 출처 표시 | 하나씩 또는 사전 선언한 요인 실험으로 동일 사례/오류/시드에서 검증 |

문헌에서 설정한 오류율, 참여자의 시간 제한, 의료·가격 과제의 효과크기를 TAKT의 기본 설정으로 확정하지 않는다. 예를 들어 얼굴 판별 실험에서 50% 정확도로 조언을 설정한 것은 그 연구의 처치이지 현실 AMS 목표 정확도가 아니다. https://www.nature.com/articles/s41598-026-34983-y . 과제의 현실성과 이해 가능한 검증 근거는 적정 의존 연구의 한계로 지적되어 있다. https://doi.org/10.1145/3772318.3791467 ; https://doi.org/10.1093/jamia/ocw105 .

## 14. 확인하지 못한 것과 과장하면 안 되는 것

- CFF/두 번째 의견의 모든 원 실험 조건을 그대로 복제한 독립 연구에서의 명시적 재현 실패(동일 프로토콜·동일 핵심 지표): **not found**. 비교 설명과 의료 판독 연구는 다른 과제·처치에서 나온 반대/무효 결과이며 직접 복제 실패라고 부르지 않는다.
- 공장·물류 시뮬레이션 게임 AMS에서 위 인터페이스의 직접 무작위 실험, 장기 학습 전이, 숙련도별 최적 시점·설명·검산 방법, 게임 즐거움과 고비용 오류를 동시에 평가한 공개 자료: **not found**.
- NPC와 실제 AMS의 오류 상관, 사용자가 직접 볼 수 있는 반증의 최적 수, 수치 확신과 실제 정확도의 보정, 이상치 경고의 적정 문턱: **not found**.
- 공장 손실 CU와 실제 원화·인명/안전 피해의 변환, 시간 비용의 보정, 효과 크기와 목표 표본수, 비열등성 마진: **not found**. 제시한 수치 예시는 합성 시험용이다.
- 기존 AMS 평가 원자료, 실제 시뮬레이터의 오류 재생·종단 비용·동일 외생 난수의 동결을 코드로 검증한 결과: **not found**(본 조사에서 실행하지 않았다).
- 일부 출판사 403 또는 타임아웃 때문에 해당 논문의 초록 및 저자 공개본 범위에 머문 경우를 각 절에서 밝혔다. 공개 데이터 파일의 존재를 확인한 경우에도 재분석하지 않았다. 자료가 존재한다는 것과 효과가 재현되었다는 것은 구별한다.

**종합 판정**: 반대 증거는 설명, 검산, 인간의 개입을 제거하라는 것이 아니라 그 효과를 보장한다고 가정하지 말라는 것이다. 높은 정확도의 AMS 단독보다 결합이 나쁠 수 있고, 반대로 사람에게 먼저 생각하도록 강제하는 것보다 즉시 조언이 더 좋을 수 있다. 따라서 게임 목표는 항상 믿거나 항상 거부하는 플레이어가 아닌, 도메인 증거와 실제 비용을 통해 조언의 유효 범위를 학습하는 플레이어로 정의한다.

## 15. 이 시각이 우리 사례에서 바꾸는 것 → 직접 근거 URL

| ID | 바꿀 사항(기존 일반안에 대한 추가·제약) | 근거 URL |
|---|---|---|
| X060-C01 | 조언 전 감시·정상/무조언 고장 사례를 포함하고 누락·지시 오류를 함께 계측 | https://doi.org/10.1006/ijhc.1999.0252 ; https://doi.org/10.1093/jamia/ocw105 |
| X060-C02 | 먼저 독립 판단을 하는 UI를 위험별 실험 후보로만 채택하고 초기 인간 고착과 정답 조언 거부도 검증 | https://doi.org/10.1016/j.artmed.2023.102506 ; https://doi.org/10.1145/3610068 |
| X060-C03 | 상세 설명/부분 설명을 만능으로 취급하지 않고 이상치·빠진 제약·단위 오류의 검증 능력을 시험 | https://doi.org/10.1145/3411764.3445315 ; https://doi.org/10.1145/3710946 |
| X060-C04 | 비교 설명은 더 나쁜 대안에 사람을 가둘 수 있으므로 제3 선택, 보류 및 반증 자료를 보장 | https://arxiv.org/html/2410.04253v2 |
| X060-C05 | NPC 합의가 아닌 실제 공유 입력·공통 오류·독립 확인 능력을 측정하고 요청형 ITT 평가 | https://doi.org/10.1145/3653708 ; https://doi.org/10.1136/jme-2024-110074 |
| X060-C06 | 오류를 경험한 뒤 과소 의존이 증가하는지, 새 모델의 오류 경계가 바뀌는지 검사 | https://doi.org/10.1037/xge0000033 ; https://www.microsoft.com/en-us/research/publication/updates-in-human-ai-teams-understanding-and-addressing-the-performance-compatibility-tradeoff/ |
| X060-C07 | 사람 단독·AMS 단독·결합의 동일 비용과 시간 비교 및 공통 오류·잠재 이익 상한 평가 | https://doi.org/10.1038/s41562-024-02024-1 ; https://doi.org/10.1001/jamanetworkopen.2024.40969 |
| X060-C08 | 단순 대기 vs 실제 검산을 분리하고 시간의 비용과 정보 가치를 비교 | https://doi.org/10.1145/3512930 ; https://doi.org/10.1145/3610068 |
| X060-C09 | 재현 자료의 공개·다운로드·실행 상태 구분; 적대적 fixture 동결 | https://aspredicted.org/3bv8i.pdf ; https://github.com/Foroughp/Manipulating-and-Measuring-Model-Interpretability ; https://github.com/MUDILab/evaluate-human-ai-interaction/blob/main/data/Article_Data_Code.zip ; https://doi.org/10.7910/DVN/6C3JR1 |
| X060-C10 | 동일한 오류에서 무작위 시점×설명 비교; 속도가 개선되어도 고비용 오답 수용 또는 가중 손실 증가 팔은 기각/미승인 | https://doi.org/10.1016/j.chb.2024.108352 ; https://doi.org/10.1145/3653708 ; https://doi.org/10.1038/s41562-024-02024-1 |
| X060-C11 | 조언 중 성능, 독립 학습, 자기보고 신뢰 및 실제 행동을 분리; 신규 맵 무조언 전이와 조언 중단 시험 | https://doi.org/10.1518/001872095779064555 ; https://arxiv.org/html/2410.04253v2 ; https://doi.org/10.1038/s41598-026-34983-y |
| X060-C12 | 공학 값은 독립적으로 보정하고 게임 오류율·보상·시간 가치·허용 위험은 실험으로 결정; 문헌 값 그대로 채택 금지 | https://doi.org/10.1145/3772318.3791467 ; https://doi.org/10.1093/jamia/ocw105 |
