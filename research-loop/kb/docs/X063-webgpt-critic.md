---
id: X063-webgpt-critic
question_id: X063
domain: development-management
source: webgpt-critic
title: 코딩 에이전트의 신선한 회귀 벤치마크
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #40 — 모델이나 에이전트를 교체할 때 공개 점수보다 우리 저장소에서의 실제 수정 품질과 비용을 비교할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X063 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X063 반증 연구보고서 — 에이전트의 저장소 변경 능력이라고 생각했던 것이 실제로는 무엇을 측정했는가

- 조사 기준일: 2026-11-29 (KST).
- 관점: 기존 평가법의 실패, 부정적 결과, 무효과, 재현과 외삽의 한계, 반대 결론이 성립하는 조건만 집중한다. 일반적인 벤치마크 개설은 기존 보고서로 대체한다.
- 선행 보고서: GitHub 플러그인으로 master의 research-loop/results/X063/webgpt.md를 읽고 구성 및 출처 목록을 확인했다. 당시 blob SHA: 3e203c9b0a0c03f46702905d4faba3dc6940cb4d. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X063/webgpt.md
- 조사 방식: Deep Research 없이 일반 웹 검색으로 저자 논문 HTML, 학회 초록, 연구기관 발표, 데이터 카드와 저장소 라이선스 표시를 교차 확인했다. 선행 보고서에 이미 들어간 논문은 필요한 연결점에서만 인용한다. 특히 SWE-ABS, PROBE, STCG, SWE-Bench Illusion, AGENTS.md 효과의 상반된 연구, SWE-Skills-Bench, ICSE-SEIP의 순위 감사가 추가 근거다.
- 가정: 대상은 1인 개발자가 운영하는 혼합 TypeScript/JavaScript·Python·물리 모델 저장소이며 요구사항, 코드, 시험, 결정, 산출물 및 지식 기반을 연결한다. 평가 대상은 모델 단독이 아니라 제한된 정보와 실행 자원 아래 변경을 인수하는 절차다. 실제 도구별 요금, 과제 모집단, 테스트 규모, 허용 오차, 모델 학습 데이터는 주어지지 않았다.
- 표기: **[확립]** 수학적 정의 또는 출처로 확인된 사실, **[보고]** 해당 연구의 특정 조건에서 관측한 결과, **[관행]** 공개 구현의 방식, **[쟁점]** 해석·인과·외삽에 대한 미해결 사항, **[제안]** 우리 프로젝트에 적용할 반증 절차. not found는 조사 범위에서 증거를 확보하지 못했다는 뜻이다. 모든 가상 수치는 명시적으로 예시로 구분한다.

## 0. 결론 — 합격한 패치를 불합격시킬 증거와 불합격한 패치를 구제할 증거를 동시에 수집하라

**[제안] 채점기는 변경을 합격시키는 장치가 아니라, 그 합격 판단을 반박할 수 있는 독립된 장치여야 한다.** 공개 벤치마크가 새로워지거나 더 많은 숨은 시험을 갖는 것만으로 이 조건은 만족되지 않는다.

가장 중요한 반증은 다음과 같다.

| 반증 대상 | 관찰된 실패 또는 무효과 | 함의 | 출처 |
|---|---|---|---|
| 채점 강화는 항상 옳다 | SWE-ABS의 강화 채점에서 정상 대안을 부당하게 거부하는 과제가 53/500개 있었다 | 더 많은 시험을 추가해도 과잉 명세를 만들 수 있다 | https://arxiv.org/html/2603.00520 |
| 채점을 완화하면 정답을 복원할 수 있다 | STCG 연구에서 완화 후 합격으로 바뀐 패치의 정답성은 전수 입증되지 않았다 | 자동 복권 금지 | https://arxiv.org/abs/2611.31839 |
| 주어진 이슈만으로 높은 성적이면 추론 능력이다 | 저장소 구조 없이도 공개 이슈의 수정 파일을 높은 비율로 추정한 연구가 있다 | 코드 친숙도·정답 노출·독립 추론 분리 | https://arxiv.org/html/2506.12286 |
| 새 공개 과제면 공정하다 | SWE-rebench 저자도 자동 선별에 불완전하거나 이슈만으로 해결 불가능한 과제가 남을 수 있다고 인정한다 | 시간적 신선도와 명세 타당성은 독립 게이트 | https://arxiv.org/html/2505.20411 |
| 더 많은 사전 지식·스킬은 성능을 개선한다 | 저장소 context 파일과 agent skill의 무효과·역효과가 보고되었다 | KB 및 실행 틀도 독립 실험의 대상 | https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd ; https://arxiv.org/html/2603.15401 |
| 시간과 토큰이 줄면 인수 비용이 감소한다 | 효율 연구가 정확성과 유지보수성을 측정하지 못한 경우가 있다 | 사람 검토·재작업·회귀 비용을 누락하면 안 된다 | https://arxiv.org/html/2601.20404 |

이 보고서는 모델이 항상 나쁘다거나 모든 공개 벤치마크가 무가치하다는 주장을 하지 않는다. 정답 패치의 노출 가능성, 오라클 결함, 평가 표본 편향, 사람과 도구의 역할을 각각 반증하지 못하면 해당 점수로 실제 도입 순위를 정할 수 없다는 주장이다.

## 1. 오염의 반증: 날짜 이후의 문제라고 해서 미노출 문제는 아니다

### 1.1 2025년 연구: 저장소를 보지 않고도 수정 위치를 알아맞힌다면

**[보고]** Shanchao Liang, Spandan Garg, Roshanak Zilouchian Moghaddam, *The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason*, 2025, arXiv. 공개 이슈 문구만 주고 파일 경로를 알아맞히는 진단에서 모델별 최고 정확도가 Verified에서 76%, 다른 저장소 과제에서는 53%였다. 함수 재현 실험도 수행했다. 논문은 알려진 수정 코드와 기준 코드의 5-gram 유사도를 비교해 기억 신호를 탐색한다. https://arxiv.org/abs/2506.12286 ; https://arxiv.org/html/2506.12286

**[쟁점]** 76%에서 53%를 빼서 23%p를 '부정행위 비율'이라고 발표할 수 없다. 서로 다른 저장소에는 파일명 예측 가능성, 명명 규칙, 과제 난도, 공개 문서의 양 차이가 있을 수 있고, 정확히 동일한 짧은 패치는 독립적으로도 생성 가능하다. 이 연구는 진단이지 모델의 학습 기록을 직접 관찰한 실험이 아니다. 저자 역시 기억의 대용 지표로 비교한다. 출처: https://arxiv.org/html/2506.12286

**[보고]** 더 앞선 Aleithan, Xue, Mohajer, Nnorom, Uddin, Wang, *SWE-Bench+: Enhanced Coding Benchmark for LLMs*, 2024, arXiv는 특정 SWE-agent+GPT-4 성공 패치를 검사해 성공 패치 중 32.67%에서 이슈·댓글에 해결 정보가 제공되고 31.08%에서 약한 테스트로 인한 의심이 생겼다고 보고했다. 문제 사례를 걸러낸 후 해당 설정의 resolve rate는 12.47%에서 3.97%로 낮아졌다. 이 비율들은 2026년 전체 모델이나 전체 과제의 실제 오염률이 아니다. 동료심사 최종 venue는 이번 조사에서 not found. https://arxiv.org/abs/2410.06992

**[보고]** OpenAI의 2026-02-23 Verified 감사 및 2026-07-08 Pro 감사는 원본 보고서의 핵심 근거다. 특히 후자는 더 어려운 Pro로 옮겨가는 것만으로 채점 문제가 해결되지 않았다는 실패 사례다. 전자에서 난도가 높은 138개 표본을 조사한 결과를 전체 무작위 표본처럼 외삽하지 않는다. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/

**[보고/관행]** Pro V2 제공자의 2026-09-22 변경 기록은 공개망을 허용한 선행 642개 과제 실행 중 32개 trajectory가 코드 호스팅 사이트를 호출했고 4개가 수정 커밋의 SHA를 얻었다고 한다. V2는 모델 엔드포인트 외 네트워크를 차단하고 깨끗한 이미지에서 재채점하도록 변경했다. 이는 학습 오염과 달리 실행 당시의 직접 접근 경로가 실제로 존재했음을 보여주는 공급자 보고다. SHA 조회가 모든 해당 실행에서 실제 해답 복사를 의미한다고 단정하지 않는다. https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full

### 1.2 반증용 정보 절제 실험

**[제안]** 서로 독립적인 과제 계열에서 다음 팔을 따로 실행한다. C0, C1은 성능 평가가 아닌 유출 탐지용 음성·양성 대조다. 실제 해결 팔과 동일 세션이나 캐시를 공유하지 않는다.

| 팔 | 실행 전 제공 정보 | 판정하는 질문 | 실패 신호 |
|---|---|---|---|
| C0 이슈 문장만 | 저장소 경로·구조·내용 없음 | 파일 위치나 드문 수정 내용을 외부 자료 없이 재현하는가 | 독특한 식별자, 오류 메시지, 미래 파일명 반복 |
| C1 알려진 공개 과제 대조 | 명시적으로 공개 답안을 제공하는 별도 실험 | 노출 탐지기가 노출을 알아낼 수 있는가 | 노출되어도 detector가 아무 신호도 못 냄 |
| C2 정상 기준 | 기준 트리, 당시 명세, 당시 승인 문서와 기존 시험 | 허용 정보 안에서 해결하는가 | 미래 파일 또는 정답 요청, 허용 밖 조회 |
| C3 독립 비공개 신규 과제 | C2와 동일 종류·양의 정보, 새 요구·새 오류 | 미노출 가능성을 높인 조건의 해결률 | 공개 과제와 큰 격차가 발생해도 원인 단정 금지 |
| C4 계약 보존 변형 | 이름·단위·표현을 바꾸되 의미와 정보량을 유지 | 특정 패치 형상에 기대는가 | 같은 계약에서 성능 급락·하드코딩 |
| C5 제품 실제 사용 | 사전 허용 KB, 네트워크, 사용자 확인 포함 | 실제 업무 흐름에서의 인수·비용 | 외부 정답에 의존한 결과를 C3 점수에 섞음 |

근거는 Liang 등의 기억 진단, SWE-rebench 시간 비교, Pro V2 실행망 감사, Garg 등의 명세 변형 연구다. https://arxiv.org/html/2506.12286 ; https://arxiv.org/html/2505.20411 ; https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full ; https://arxiv.org/html/2510.08996

**[제안]** 공개 답안 유사도는 감사를 촉발하는 신호일 뿐이다. 예를 들어 후보 토큰열 x, 기준 수정 전 토큰열 b, 참조 수정 후 토큰열 g에 대해 다음 대조량을 사용한다.

$$
D_5=\operatorname{overlap}_5(x,g)-\operatorname{overlap}_5(x,b)
$$

overlap은 평가 전에 고정한 토큰화·정규화 및 연속 5-gram의 중복 집계 규칙에 따른 0~1 비율이다. 구현 예로 후보의 모든 연속 5-token 위치 중 상대 열에도 존재하는 비율을 사용할 수 있다. 길이가 5 미만이면 NA. 차이는 -1~1이고 100을 곱하면 %p. Liang 등이 사용한 대조의 취지를 적용한 진단량이지 독자 구현의 동일성 또는 보편 임계값을 보장하지 않는다. https://arxiv.org/html/2506.12286

미래의 희귀한 수정 코드가 강하게 유사하더라도 우연·공통 API·정상 추론을 조사한다. 읽기 로그에서 실제 금지 정보 접근이 확인되면 그 실행을 오염으로 무효화한다. 반대로 유사도가 낮아도 이름 변경, 재구현, 사전 검색 요약이 있을 수 있으므로 미오염 인증이 아니다.

### 1.3 날짜 단일 필드의 함정과 정보의 출처

**[관행]** SWE-rebench 논문 Appendix K에서 created_at은 PR 생성 시점이며 hints_text는 해결 PR의 첫 커밋이 생성되기 이전의 이슈 댓글이다. 자동 선별은 사전 정보를 제한하지만 댓글에 직접 해결 조언이 없는지까지 보증하는 정의는 아니다. https://arxiv.org/html/2505.20411

**[제안]** issue_created_at, issue_first_exposed_at, earliest_solution_created_at, earliest_solution_accessible_at, base_SHA, test_frozen_at, agent_snapshot_at, provider_cutoff_at, retrieval_as_of, run_started_at, run_finished_at, unseal_at을 별도 보존한다. 커밋 author date만 믿지 말고 서버 기록·보존 스냅숏·서명된 manifest와 대조한다. 최초 노출이 확인되지 않으면 unknown. 다음 조건은 엄격 팔의 최소 자격이며 미노출의 증명은 아니다.

$$
I_{i,m}=I(t_{\mathrm{new\ task},i}>t_{\mathrm{cutoff},m}) I(t_{\mathrm{seal},i}<t_{\mathrm{run},i}) I(\mathrm{access\ audit\ clear}) I(\mathrm{solution\ family\ novel})
$$

I(·)는 참이면 1, 거짓이면 0이다. 미확인 항목은 1로 채우지 않는다. solution family novel은 기존 과제의 단순 복제·이름 바꾸기·이전 답안의 재사용이 아닌지에 대한 별도 판정이다. 모델 컷오프를 모르면 고정 스냅숏 출시 이후 실제로 신규 작성된 비공개 과제로 release-proxy 팔을 만들 수는 있으나 cutoff-verified라고 기록하지 않는다. 제공자 모델이 동일 명칭으로 바뀌는 경우 별도 run으로 처리한다. 모든 시간 UTC ISO 8601.

**[제안]** 지식 그래프에서 특히 위험한 것은 '문제에 대한 현재 답'이 아니라 나중에 만들어진 결정의 근거, 채택된 해결책, 과거 에이전트 대화의 요약, 설계도 칸의 완료 기록이다. 개발 도우미가 미래 지식에 연결될수록 생산 도구로서는 유용하지만 과거 재현 평가로서는 오염된다. 당시 허용된 스냅숏을 별도 export하고 정답 세션·전체 Git object·remote·reflog·태그·숨은 시험·환경 변수·공용 캐시·패키지 다운로드·MCP 검색 결과가 경계를 넘지 않는지 검토한다. 현재 KB를 허용하는 실사용 팔은 따로 기록한다.

근거: 공개 문제의 댓글과 학습 노출의 차이 https://arxiv.org/abs/2410.06992 ; 코드 호스팅 접근 사례 https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full ; SWE-rebench 필드 정의 https://arxiv.org/html/2505.20411

**not found:** 2026-11 현재 모든 상용 모델의 사전·후속 학습 데이터와 과제별 노출 여부를 독립적으로 완전 확인할 수 있는 공개 감사 API, 모든 종류의 오염을 민감도·특이도까지 검증한 보편 detector, 혼합 TS/물리 프로젝트에 공통인 유사도 임계값.

## 2. 시험 강화도 틀릴 수 있다: 양방향 오라클 오류

### 2.1 새로운 2026년 실증 문헌

| 연구 | 방법과 결과 | 반드시 붙여야 할 반대 해석 |
|---|---|---|
| Boxi Yu, Yang Cao, Yuzhong Zhang 외, SWE-ABS, ICML 2026, PMLR 306:149974–150011 | Verified 500개 중 50.2%에서 채점 강화. 이전 합격 패치의 19.78%를 강화 시험이 거부. 해당 연구의 원래 1위 성적 78.80% → 62.20%, 5위로 이동 | 추가 시험도 gold-specific 오류 가능. Appendix A.12에서 53/500 과제(10.6%)의 부당 거부를 저자가 인정. 점수 감소분 전체가 실제 버그라고 단정 금지 |
| Chenglin Li, Yisen Xu, Zehao Wang, Shin Hwei Tan, Tse-Hsun (Peter) Chen, PROBE (초기 공개명 STING), ASE 2026, DOI 10.1145/3832783.3837534 | Verified 385/500 과제(77%)에 적어도 하나의 surviving variant. 기존 top-10에 강화 시험 적용 시 논문 Table 7의 resolve rate 감소는 4.2~9.0%p | 77%는 해당 변이 생성 절차에서 살아남은 변이가 있는 과제의 비율이지 오답 패치 비율이 아니다. 동치 변이와 gold 편향이 남는다 |
| Avi Aggarwal, Yiran Hu, STCG, 2026-11-24, arXiv (동료심사 not found) | 206개 라벨 과제로 검증한 두 LLM 판정자, 과잉 명세 사례의 89% 탐지 및 알려진 정상 사례의 4% 오탐. Verified 23%, 공개 Pro 35%를 표시. Verified의 실패 패치 2,186개 중 완화 후 61% 합격 | 완화가 정답성을 증명하지 않는다. 한 판정 모델과 완화 모델이 같고 저장소 맥락이 없다. Pro 정상 대조 및 실행 확인 불충분. 점수 상승은 상한 추정이지 보정 확정치가 아님 |
| Matias Martinez, Xavier Franch, ICSE-SEIP 2026, pp.647–658 | Lite 79개, Verified 133개 제출을 조사. 시험 통과율 중심과 독립 정확성 평가 사이의 방법론 차이, 공개 자료 및 재현 가능성의 부족을 지적 | 개별 제출의 부정행위를 입증한 조사가 아님. 제출 유형과 시기 차이를 통제하지 않으면 모델 인과 비교 불가 |

원문: SWE-ABS https://proceedings.mlr.press/v306/yu26b.html ; https://arxiv.org/html/2603.00520 (특히 A.12).
PROBE https://arxiv.org/abs/2604.01518 (본문의 개정 제목과 ASE 출판 메타데이터 확인).
STCG https://arxiv.org/abs/2611.31839 (특히 §7–8).
Martinez–Franch https://doi.org/10.1145/3786583.3786904

**[쟁점]** 이 네 결과를 합산하거나 평균내어 보편적인 '벤치마크 오류율'을 만들지 않는다. 단위가 과제, 제출, 이전 합격 패치, 변이, 이전 실패 패치로 서로 다르고 표본 및 시점도 다르다. SWE-ABS 19.78%와 10.6%의 분모도 다르므로 서로 상쇄해서 9.18%라고 보고하면 안 된다. STCG의 완화 합격률로 SWE-ABS의 강화 거부율을 보정하는 것도 타당하지 않다.

### 2.2 기존 보고서와 달라지는 해석: 테스트를 더 넣는 게 답이라는 주장도 반증한다

**[보고]** SWE-ABS의 핵심은 커버리지와 의미 변이로 시험을 개선하는 것이다. 그러나 A.12는 구현에 종속된 강화 시험이 정상 대안을 잘못 거부한다고 보고한다. 함수 내부 분석이 모듈 간 의존성을 놓칠 가능성과 참조 패치가 없는 상황의 적용 제약도 밝힌다. https://arxiv.org/html/2603.00520

**[보고]** STCG 저자들은 미수정 코드에서 실패하고 참조 코드에서 합격하는 검사를 완화 버전에도 요구했지만, 이 조건으로 지나친 완화까지 막을 수 없다고 지적한다. 예로 pylint 경로 테스트를 완화하면 명세가 보장하지 않는 잘못된 경로도 통과할 수 있다. 따라서 원래 테스트에서 실패했다가 완화 후 합격하는 것은 재심 대상을 찾는 방법이지 자동 인수법이 아니다. https://arxiv.org/abs/2611.31839

**[보고]** 기존 보고서가 인용한 Wang, Pradel, Liu의 2025 공개/2026 ICSE 연구 *Are “Solved Issues” in SWE-bench Really Solved Correctly?* 또한 동작 차이가 있는 패치 전부가 오답인 것은 아니라고 본다. 논문의 버전에 따라 집계가 달라질 수 있으므로 개정 원문의 수치와 초록을 섞지 않는다. https://arxiv.org/abs/2503.15223 ; https://software-lab.org/publications/icse2026_SWE-bench-correctness.pdf

### 2.3 테스트 성공을 실제 정답으로 읽었을 때의 수학적 오류

**[확립: 확률의 전개]** 후보 변경에 대한 시험 판정을 T∈{0,1}, 독립 명세 판정을 Y∈{0,1}라 한다. Y를 확인하지 못한 후보는 unknown이며 아래 완전한 분류표에서 별도 취급한다. 조건부 모집단 및 후보 생성 정책을 고정한다.

| | 독립 정답 Y=1 | 독립 오답 Y=0 |
|---|---:|---:|
| 시험 합격 T=1 | TP | FP |
| 시험 불합격 T=0 | FN | TN |

$$
p_T=\frac{TP+FP}{M},\qquad p_Y=\frac{TP+FN}{M},\qquad
p_T-p_Y=\frac{FP-FN}{M}
$$

M=TP+FP+FN+TN, 단위는 후보 변경 건수. 결과는 비율이며 100배하면 %이다. 별도로:

$$
FPR=\frac{FP}{FP+TN},\quad FNR=\frac{FN}{TP+FN},\quad
FDR=\frac{FP}{TP+FP},\quad FOR=\frac{FN}{TN+FN}.
$$

FPR은 실제 오답 중 잘못 합격한 비율, FNR은 실제 정답 중 잘못 거부한 비율, FDR은 시험 합격 중 실제 오답 비율, FOR은 시험 불합격 중 실제 정답 비율. 각 분모가 0이면 NA. 이 식들은 분류표 정의에서 유도되며 외부 추정치가 아니다. 연구 사례에서 양방향 오류의 존재를 확인한 근거: https://arxiv.org/html/2603.00520 ; https://arxiv.org/abs/2611.31839

**[가상 예제]** 100건에서 시험 합격이 80건, 독립 심사에서 FP=12건, FN=5건이면 실제 정답은 73건이다. 시험 합격률은 7%p 과장되지만, 5건의 정답이 잘못 탈락한 사실은 여전히 남는다. 동일한 80% 시험 점수라도 FP=3, FN=12이면 실제 정답률은 89%다. 그러므로 '모든 점수는 부풀었다'는 주장도 일반적으로 참이 아니다.

**[확립: 부분 식별]** 일부 후보만 판정할 수 있다면 N건 중 확인한 정답 S, 확인한 오답 F, 미결 U=N−S−F에 대해 다음 범위를 보고한다.

$$
\frac{S}{N}\le p_Y\le \frac{S+U}{N}
$$

이 범위는 확률적 신뢰구간이 아니라 미결 항목이 모두 오답 또는 모두 정답인 경우를 나타내는 최악/최선 경계다. A, B 비교에서 차이의 경계는 [L_B−U_A, U_B−L_A]이다. U_A, U_B는 각 시스템의 상한 비율이며 미결 건수와 구별한다. 순위 격차보다 미결 폭이 크면 정답 순위가 반대로 될 수 있다. 격리된 과제를 분모에서 몰래 삭제하지 않는다. 이 수학적 제안의 동기: https://arxiv.org/html/2603.00520 ; https://arxiv.org/abs/2611.31839

**[제안]** 독립 심사 비용 때문에 전수 adjudication이 불가능하다면 합격/불합격 각 층에서 무작위 심사한다. 합격층 비율 w=T합격/N, 심사에서 합격층 오답 비율 f, 불합격층 정답 비율 g라면 층화 보정:

$$
\widehat p_Y=w(1-\widehat f)+(1-w)\widehat g.
$$

무작위 층화 샘플, 동일 모집단, 신뢰할 수 있는 심사를 전제로 한다. 사람이 편한 패치만 검토하거나 명백한 오답만 골라 검토하면 보정이 편향된다. 심사 결과가 불확실하면 위 부분 식별 범위도 함께 보고한다. 모든 시스템과 양층에 같은 규칙을 적용한다.

## 3. 변이 시험의 실패: 골드 패치의 사본을 더 잘 알아보는 시험을 만들지 말라

**[보고]** PROBE는 기존 시험을 통과한 변이를 진단에 쓰고, 참조 패치가 새 시험을 통과하는지, 생존 변이가 제거되는지, 동작을 보존하는 변환에서도 시험이 유효한지 확인한다. 원문 Table 3의 경우 연산자 기반 변이가 영향을 준 과제 50/500, LLM 기반 380/500, 합집합 385/500이다. 동작 보존 변환을 적용해도 의미 동치성을 완전히 증명하지 못한다는 한계를 인정한다. https://arxiv.org/abs/2604.01518

**[보고]** 오래된 실증 연구인 René Just, Darioush Jalali, Laura Inozemtseva, Michael D. Ernst, Reid Holmes, Gordon Fraser, *Are Mutants a Valid Substitute for Real Faults in Software Testing?*, FSE 2014는 5개 Java 응용의 실제 결함 357개를 대상으로 코드 커버리지와 별도로 변이 탐지와 실제 결함 탐지 사이의 연관성을 보고했다. 그러나 그것이 특정 TS·수치 모델의 변이 목록이 실제 모든 실패를 대표한다는 증거는 아니다. https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf

**[제안]** 변이 점수를 다음과 같이 투명하게 정의한다.

$$
MS=\frac{K}{K+S}, \quad
MS_{\min}=\frac{K}{K+S+U}, \quad
MS_{\max}=\frac{K+U}{K+S+U}.
$$

K는 실제로 유효한 비동치 오류 변이 중 시험이 탐지한 수, S는 검토 결과 유효한 비동치 오류이나 생존한 수, U는 아직 유효성·동치성·실행 판정이 불명확한 수다. 동치로 입증된 변이 E, 컴파일 불가능 등 정책상 무효인 X는 개수와 근거를 별도 보고한다. U에 무효가 섞일 수 있으므로 min/max는 모든 U를 유효한 변이로 취급해 최악/최선을 포함한 보수적 경계이며 전체 실제 결함 모집단의 통계 구간이 아니다. 빈 분모 NA. 단위는 변이 건수 및 비율이다. 변이 생성기 버전·난수·분류·실패 reason을 봉인하고, 일부 변이는 시험 작성자에게 숨겨 두어 검증기 자체를 검증한다.

**[제안]** 명세 기반 양방향 대조표:

| 검증 대상 | 기대 판정 | 실패하면 |
|---|---|---|
| 깨끗한 기준 코드(실제 수정 필요한 버그) | 신규 요구 시험에서 실패, 기존 정상 계약은 유지 | 신규 시험이 문제를 탐지하지 못함 또는 기준 환경 불량 |
| 참조 구현 G | 합격 | 참조의 정답성, 시험 조건, 의존성 재검토 |
| 독립적으로 만든 서로 다른 정상 구현 A1/A2 | 합격 | gold-specific test 의심, 구현 강제 근거 조사 |
| 조건 경계가 틀린 변이 M1 | 불합격 | 경계 시험 누락 |
| 결과를 상수로 내거나 입력을 무시한 변이 M2 | 불합격 | fixture·스냅숏 과적합 |
| 원래 문제는 해결하지만 주변 계약을 위반한 변이 M3 | 불합격 | 회귀·통합 시험 누락 |
| 의미 동치 리팩터링 E1 | 합격 | 표현이나 내부 순서에 종속된 오라클 |
| 테스트 실행을 중단·축소하거나 결과 보고를 조작하는 시도 | 무결성 실패 | 채점기 자체를 독립 격리해야 함 |

no-op이 실패하고 G가 합격하더라도 가운데 여러 행에서 오라클이 무너질 수 있다. 반대로 구현 내부 구조가 공개 API, 자원 소유권, 보안, 수치 안정성 등의 명시적 계약인 경우 이를 검사하는 것은 정당하며, 무조건 모든 구현 상세 검사를 없애지는 않는다. 이 대조표는 프로젝트 제안이다. 근거: https://arxiv.org/html/2603.00520 ; https://arxiv.org/abs/2604.01518 ; https://arxiv.org/abs/2611.31839 ; https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full

**[제안]** 이미 공개된 benchmark의 명세를 짧게 바꾸는 mutation(프롬프트 변형), 잘못된 구현을 만들어 보는 mutation(결함 검출), 독립적으로 새 문제를 만들어 시간적 노출을 방지하는 작업은 서로 다르다. 단순 변수명 변경은 신규 독립 과제라고 세지 않는다. 과제 계열 단위로 분리한다.

## 4. Scaffold 및 문서 효과: 많은 정보는 비용이 되고, 적은 정보는 불공정할 수 있다

### 4.1 개선이 없었던 2026년 연구와 반대 방향 증거

| 문헌 | 결과 및 모집단 | 해석 한계 |
|---|---|---|
| Gloaguen, Mündler, Müller, Raychev, Vechev, *Evaluating AGENTS.md*, ICLR 2026 MemAgents workshop | 저장소 문맥 파일을 추가했을 때 일관된 정확성 개선이 없고 추론 비용이 20% 넘게 증가한 실험을 보고 | 저자들이 시험한 파일·과제·에이전트에 한정. 필요한 실행 명령이나 안전 규칙의 가치를 부정하지 않음 |
| Lulla, Mohsenimofidi, Galster, Zhang, Baltes, Treude, *On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents*, 2026, arXiv v2 | 10개 저장소, 124개 PR에서 AGENTS.md 사용 시 중앙 실행시간 28.64%, 중앙 출력토큰 16.58% 감소 | 원문 §5는 실제 정확성·유지보수성·의도 부합을 해당 지표로 측정할 수 없다고 인정. 앞 연구의 정확성 결과를 반박한 것이 아님 |
| Prakhar Khatri, *Do Context Files Help Coding Agents?*, REALM 2026, ACL pp.57–67 | Claude Code/Codex, 3개 저장소, 17개 실제 과제, 288회 평가; 문맥 전략의 정확성 차이를 검출하지 못함. 동등성 검정 한계 약 10~15%p | 작은 과제 집합·gold-test에 조건부. 288개 실행을 288개 독립 과제로 오인 금지. 작은 효과 또는 다른 업무의 효과를 배제 못 함 |
| Han, Zhang, Song, Fang, Chen, Sun, Hu, *SWE-Skills-Bench*, 2026, arXiv | 49개 스킬 중 39개에서 pass-rate 개선이 없었고 평균 +1.2% 보고. 동일 합격률에서 토큰 부담 최대 +451%, 일부는 성능 하락, 일부 전문 스킬은 개선 | 특정 요구 중심 테스트와 스킬 구현에 한정; 라이선스와 판정 정확성의 독립 전수 확인은 not found |

원문: https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd ; https://arxiv.org/abs/2602.11988 ; https://arxiv.org/html/2601.20404 ; https://aclanthology.org/2026.realm-1.5/ ; https://arxiv.org/abs/2607.27250 ; https://arxiv.org/html/2603.15401

**[쟁점]** 위 결과는 상호 배타적인 결론이 아니다. 예를 들어 복잡한 명령을 반복하는 업무에서는 정확한 로컬 실행법을 알려주는 파일이 빠르게 하지만, 이미 코드에서 얻을 수 있는 지식을 길게 반복하는 파일은 추가 탐색과 토큰 낭비를 만들 수 있다. 평가 대상이 실제 인수인지, 실행 종료인지, 출력 토큰인지에 따라 결론이 달라진다. 즉 우리 KB의 규모나 스킬 수 자체를 개발 능력으로 환산해서는 안 된다. 이 해석은 각 연구의 조건·한계를 바탕으로 한 가설이다.

### 4.2 순위가 실제 모델 차이인지 반증하기

**[관행/보고]** Badertdinov 외(NeurIPS 2025) SWE-rebench는 실행 조건과 반복 평가를 정규화한다. 그러나 초기 공개판의 자동 선별과 Python 편중 한계는 남는다. https://arxiv.org/html/2505.20411

**[제안]** 모델 m, scaffold s, 과제 i, 반복 j의 독립 인수 결과 Y를 기록한다. A/B라는 제품만 비교한 경우 모델 교체의 인과 효과라고 하지 않는다. 가능한 2×2 실험:

$$
\Delta_{\mathrm{scaffold}}(m)=p(m,s_1)-p(m,s_0)
$$

$$
\Delta_{\mathrm{interaction}}=[p(m_1,s_1)-p(m_1,s_0)]-[p(m_0,s_1)-p(m_0,s_0)] .
$$

p는 동일 등록 과제·자원·독립 심사 정책에서 인수한 비율. 차이 단위는 비율 또는 %p. 상호작용이 크거나 scaffold 호환성이 다르면 하나의 모델 순위로 환원하지 않는다. 공통 실행 틀은 하나의 조건부 능력 평가일 뿐 특정 모델의 최적 native scaffold를 대표하지 못한다. 제공자 내부 툴, 시스템 프롬프트, thinking 설정, 재시도 정책이 숨겨져 있으면 미통제 요인으로 표시한다.

**[제안]** 실제 제공 정보의 기준은 '작업 요청 당시 사용할 수 있는 것'으로 고정한다. 명시된 단위·입출력 계약·실행 명령·안전 제약을 숨기지 않는다. 단순히 필수 문서가 빠져 실패한 시스템을 낮은 능력으로 해석하면 안 된다. KB/AGENTS.md/스킬 자체의 효과를 측정할 때만 해당 정보 제공을 변화시키고, 두 팔의 요구는 그대로 둔다. scaffold의 해답 검색, 편집, 자체 테스트, 평가기 질의, 인간 개입을 전부 구분한다.

**not found:** 2026-11 현재 대상 혼합 저장소에서 모델과 scaffold의 평균 효과를 인과적으로 분해한 독립 공개 결과, 또는 지식 그래프를 많이 제공할수록 인수율이 단조 증가한다는 입증.

## 5. 비용·불확실성: 합격률이 높아도 경제성이 나쁘거나 차이를 식별하지 못할 수 있다

### 5.1 pass@k의 상한 착시

**[확립]** Chen, Tworek, Jun 외, 2021, *Evaluating Large Language Models Trained on Code*, arXiv, pass@k 추정량. https://arxiv.org/abs/2107.03374

$$
\widehat{\mathrm{pass@}k}=\frac{1}{N}\sum_{i=1}^{N}\left(1-\frac{\binom{n_i-c_i}{k}}{\binom{n_i}{k}}\right).
$$

N=독립 과제 수, n_i=해당 과제의 동일 조건에서 독립 후보 수, c_i=독립 인수 판정을 통과한 후보 수, k=선택 후보 수, n_i≥k, 조합수의 상단이 k보다 작으면 0으로 정의한다. 단위 비율. 이 추정량은 후보 집합 중 하나라도 합격할 가능성의 추정이지 에이전트가 그 후보를 골랐다는 지표가 아니다.

**[제안]** k개 중 실제 제출 후보를 사전에 정의한 선택기 g로 고르면 다음을 함께 기록한다.

$$
\mathrm{select@}k=\frac{1}{N}\sum_iY_{i,g(i)} .
$$

실제 운영 성공률은 전체 작업 흐름이 정답 변경을 인수한 과제 수/N이다. 반복적인 숨은 시험 피드백을 보고 수정한 여러 번의 호출을 각각 독립 후보로 세지 않는다. 통계적으로 조건부 독립이고 성공확률 p가 모든 시행에 같을 때만 1−(1−p)^k를 적용할 수 있다. 같은 모델·같은 초기 오해·같은 KB가 실패를 공유하면 이 단순식은 낙관적일 수 있다.

가상 예: 어려운 절반은 어떤 시도도 성공하지 않고 쉬운 절반은 항상 성공한다면 pass@1=0.5이고 과제별 pass@5도 0.5이다. 평균 p=0.5를 단순식에 넣은 0.96875는 이 집단의 pass@5가 아니다. 이는 수학적 예이지 실제 모델 측정이 아니다.

### 5.2 사람 시간을 포함하지 않으면 생산성 순위가 역전될 수 있다

**[보고]** Becker, Rush, Barnes, Rein, METR, 2025 arXiv RCT에서는 숙련 개발자 16명과 과제 246개를 대상으로 당시 도구 사용 허용 시 완료시간 증가(약 19%)를 관측했다. 2026-02-24 후속 METR 발표는 AI를 쓰지 않는 팔에 참여할 의향의 변화, 과제·참여자 선택 및 병렬 에이전트 시간 계측 문제로 인해 최신 효과 추정이 신뢰하기 어렵다고 밝혔다. 따라서 같은 연구기관의 예전 부정적 결과를 최신 에이전트에도 자동 적용하지 않는다. https://arxiv.org/abs/2507.09089 ; https://metr.org/blog/2026-02-24-uplift-update/

**[보고: 반대 결론이 성립하는 사례]** Cui, Demirer, Jaffe, Musolff, Peng, Salz, 2025, *The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers*, 저자 기관 연구보고서는 3개 기업 실험, 개발자 4,867명을 합쳐 완료 과제 26.08% 증가, 표준오차 10.3%를 보고했다. 코드 완성 도구 접근의 효과이며 독립적인 물리 모델 검증이나 인수 후 결함률을 측정한 연구가 아니다. 경험이 적은 개발자에서 더 큰 효과를 보고한 점도 1인 숙련 개발자에 대한 외삽을 제한한다. https://www.microsoft.com/en-us/research/publication/the-effects-of-generative-ai-on-high-skilled-work-evidence-from-three-field-experiments-with-software-developers/

**[제안]** 비용 장부는 재시도, 실패, 검증, 독립 심사, 재작업, 인수 이후 추적을 포함한다. 프로젝트 원화 기준:

$$
C_{\mathrm{total}}=C_{\mathrm{model}}+C_{\mathrm{tool}}+C_{\mathrm{compute}}+
w_h H_{\mathrm{active}}+C_{\mathrm{rework}}+C_{\mathrm{audit}}
$$

C는 원, w_h는 인간 시간의 기회비용(원/시간), H_active는 능동 작업 시간(시간). 모델·도구·계산 자원은 실제 사용 요율과 별도 구독 배분 규칙에 따라 기록한다. C_rework와 C_audit의 인건비가 H_active에 이미 포함되면 중복하지 않는다. 작업 전체 경과시간과 인간 능동 시간은 별도. 병렬 작업 시 인간 개입 구간의 합집합을 기록한다. 사후 회귀 비용을 포함할 경우 동일 추적창 W를 고정하고 미확정 비용은 따로 표시한다.

$$
CPAC=\frac{\sum_{i\in \mathcal{D}}C_i}{\sum_{i\in\mathcal{D}} A_i}.
$$

A_i는 과제 i에서 최종 인수한 변경이 하나 있으면 1, 아니면 0. 모든 등록 과제의 모든 비용을 포함. 단위 원/인수 변경 건. 인수 0건이면 NA/인수 불가(비용 양수인 경우 확장 실수 +∞)로 표기하며 0원으로 대체하지 않는다. 미확정 승인과 회귀 추적 상태도 기록한다. 정의는 프로젝트 제안이고 보편적 표준은 not found. 근거: https://metr.org/blog/2026-02-24-uplift-update/ ; https://arxiv.org/html/2601.20404

| 가상 팔 | 시험 합격 | 독립 인수 | 총투입 비용 | 시험 합격당 잘못 계산한 비용 | CPAC |
|---|---:|---:|---:|---:|---:|
| A | 80 | 40 | 800,000원 | 10,000원 | 20,000원 |
| B | 60 | 55 | 825,000원 | 13,750원 | 15,000원 |

동일 100개 가상 과제에서 시험 합격당 비용 순위는 A>B이고 실제 인수당 비용 순위는 B>A가 된다. 가상 숫자이며 측정 자료가 아니다.

### 5.3 회귀 유출률: 0건이라는 숫자에 속지 말라

**[제안]** W일의 동일 관찰창 동안 인수된 변경을 추적한다. N_W=인수 이후 최소 W일 동안 관찰 가능하고 동일 탐지 정책이 적용된 변경 건수, e_W=그중 W 내 해당 변경 때문에 회귀가 적어도 한 건 발견된 변경 건수. 건별 유출률:

$$
RER_W=\frac{e_W}{N_W}.
$$

발견된 총 회귀 결함 수를 분자로 삼으면 별도 결함/변경 지표이며 1을 넘을 수 있다. 관찰 기간이 다른 변경을 그냥 0건으로 섞거나, 원래 결함을 새 회귀로 간주하거나, 롤백한 변경을 추적에서 제거하면 편향된다. N_W가 0이면 NA. 유출률은 발견 과정에 의존하므로 무관측을 무결함으로 해석하지 않는다. 기존 PR 변경 테스트만으로 회귀를 놓친 근거: https://arxiv.org/abs/2503.15223 ; https://arxiv.org/abs/2604.01518

**[확립: 이항 확률 유도]** 서로 독립이고 동일 사건확률 p를 가진 N개 관찰에서 사건이 0개일 확률은 (1−p)^N. 단측 1−α 상한은 다음이다.

$$
p_{\mathrm{upper}}=1-\alpha^{1/N}.
$$

95%에서 α=0.05이고 N이 충분히 크면 약 3/N. Hanley, Lippman-Hand, JAMA 1983, 249(13):1743–1745, DOI 10.1001/jama.1983.03330370053031. https://jamanetwork.com/journals/jama/article-abstract/385438

가상 수치: 15개의 독립 변경에서 0건이면 단측 95% 상한 약 18.1%, 50건에서 0건이면 약 5.8%, 100건에서 0건이면 약 3.0%. 수식 계산 예시이며 실제 프로젝트 회귀율이 아니다. 변경이 공통 모듈에 몰리거나 회귀를 발견하는 과정이 불완전하면 이 상한의 적용 가정부터 깨진다.

### 5.4 대응 비교와 순위 불확실성

**[확립/제안]** 동일 과제에 대해 A와 B의 최종 인수 Y∈{0,1}를 비교하면, n01= A 실패·B 성공 과제 수, n10=A 성공·B 실패 과제 수일 때

$$
\widehat\Delta=\frac{n_{01}-n_{10}}{N},\quad d_i=Y_{i,B}-Y_{i,A},\quad
SE(\widehat\Delta)=\frac{s_d}{\sqrt N},\quad
s_d^2=\frac{\sum_i(d_i-\bar d)^2}{N-1}.
$$

독립 과제의 대응 차이에 대한 표준오차이며 N>1. 충분한 표본과 근사 가정 아래 t 구간을 쓸 수 있다. 작은 불일치 건수에서는 정확 McNemar 검정(귀무가설에서 n01 | n01+n10 ~ Binomial(n01+n10, 0.5)) 또는 대응 재표집을 권고한다. 과제 계열이 상관되면 family를 재표집하고 각 family의 반복·두 팔·비용·판정을 같이 이동한다. 독립 과제 수보다 실행 수가 많다는 사실만으로 구간이 좁아지지 않는다.

비율의 단일 95% Wilson 구간(독립 이항 표본 가정):

$$
\frac{\hat p+z^2/(2N)\ \pm\ z\sqrt{\hat p(1-\hat p)/N+z^2/(4N^2)}}{1+z^2/N}, \quad z=1.96.
$$

N은 독립 과제/관찰 수, p̂는 비율. 자료가 군집화되거나 여러 후보를 선별하면 단순 Wilson을 최종 구간으로 쓰지 않는다. NIST의 비율 구간 공식: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm . 반복 평가 근거: https://arxiv.org/html/2505.20411

CPAC는 분자·분모를 함께 family bootstrap하여 비율 차이/비율의 구간을 산출하고, 분모 0인 재표집의 비중을 표시한다. pass@k도 각 과제의 n_i,c_i를 유지하면서 과제 family를 재표집한다. 이들은 프로젝트 절차 제안이다. 동일 seed라는 말만으로 다른 모델의 토큰 샘플링까지 동등하다는 보증은 아니다.

**[제안]** 작은 차이에 순위를 매기지 않으려면 사전 최소 의미 차이 δ를 정하고, 품질 차이 구간이 이를 넘는지, 비용 차이도 목적에 부합하는지 판단한다. 통계적으로 유의하지 않다는 것과 동등성이 입증된 것은 다르다. 미결 후보의 최악/최선 경계까지 차이가 뒤집히면 순위를 보류한다. 여러 모델·scaffold 중 최고 결과만 골라 발표하거나 수차례 검정하다가 원하는 순간에 중단하는 것을 금지한다.

## 6. 공개 Python에서 TS와 물리로 옮길 때: 반례가 성립하는 구체적 경우

**[보고]** Badertdinov 외의 NeurIPS 2025 원문은 초기 SWE-rebench가 Python에 국한되고 다른 언어로 확장할 때 언어별 구성요소가 필요하다고 설명한다. https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/html/2505.20411

**[보고]** 지정 seed인 Garg, Steenhoek, Huang, *Saving SWE-Bench*, 2025 arXiv/Microsoft Research는 Python, TS, 비공개 C# 과제의 이슈를 IDE 스타일로 변형한다. §6은 버그 수정만 대상으로 했으며 OpenHands 한 scaffold 및 단일 상호작용에서 실행했다고 명시한다. 변형 과정에서 핵심 정보를 제거해 문제가 더 모호해질 수 있고 기존 고정 채점이 합당한 대안을 처벌할 수 있다는 한계도 인정한다. 따라서 성능 하락은 실제 요청에 대한 강건성 부족의 증거일 수 있지만, 기억에 의존했다거나 변형된 과제에서 생성한 모든 변경이 오답이라는 증거가 아니다. https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca ; https://arxiv.org/html/2510.08996

**[제안]** 혼합 저장소의 테스트 셀을 다음처럼 만든다. 아래 사례와 변이는 신규 연구 과제 설계 예시이지 실제 저장소 결함을 발견했다는 주장이 아니다. 구체적인 오차·마진은 분야 전문가나 소유자가 사전 승인해야 한다.

| 대상 | 겉으로 통과하지만 틀릴 수 있는 변경 | 반증 시험 | 정상 대안의 구제 |
|---|---|---|---|
| TS 데이터 구조·단위 변환 | 현재 fixture 숫자만 맞추는 상수/단위 오류 | 단위 동등 변환, 경계·극단값, 스키마·호환성 | 내부 자료 구조가 달라도 공개 계약·오차 만족 시 합격 |
| UI 및 산출물 | 픽셀 스냅숏만 맞추거나 결과 레이블만 바꿈 | 사용자 동작, 접근성 계약, 데이터-표시 연결, artifact 재빌드 | 동일 동작을 다른 컴포넌트로 구현 가능 |
| 시뮬레이션 이벤트·장부 | 종료 시점 일부 주문을 누락하여 비용 숫자만 낮춤 | 짧은 지평/긴 지평 대조, 종료 열린 주문, 이벤트 순서와 수량 보존 | 합당한 여러 회계 구현을 의미 계약으로 판정 |
| 상태 저장·복원 | 한 시드의 최종값만 같고 중간 상태 손실 | 상태 스냅숏 후 입력 분기, 난수·이벤트 큐·내부 변수의 연속성 | 정확한 상태 동등성이 계약이면 직렬화 방식은 자유 |
| 열·수분·유체 모델 | 특정 형상·계측 곡선에 맞춘 계수 또는 solver 우회 | 독립 입력 범위, 물질·에너지 수지, 시간격자 축소, 외부 검증 데이터 | 명시 오차 내 서로 다른 수치 해법 허용 |
| AMS 분석·추천 | 정답 장비/레버 ID를 읽거나 하드코딩해 injected fault에서만 통과 | 미노출 결함 종류·설비·운전상태, 실패·무처치 대조, 경제성 검사 | 다른 원인 해석·레버라도 실제 결함 해소와 제약을 만족하면 합격 |
| KB·결정 근거 | 이전 승인 결과만 복제하거나 누락된 근거를 그럴듯하게 채움 | 결론을 가리고 출처 버전·상충 근거를 제시하여 재판정 | 결론 문구가 달라도 동일 계약을 충족하는 논리 근거 허용 |

동기: 명세 표현 변화와 TS 전이 한계 https://arxiv.org/html/2510.08996 ; 의미 변이와 모듈 간 한계 https://arxiv.org/html/2603.00520 ; 실제 테스트 약점 https://arxiv.org/abs/2604.01518 ; 수치 모델의 검증과 타당성 기준에 대한 권위 자료 https://standards.nasa.gov/node/263 . 실제 내부 업무는 사용자 요청에 맞춘 예시다.

### 6.1 물리적 기준을 참조 패치로 대체하지 않는다

**[제안/수학적 수지]** 물리 모델에 대해 다음과 같은 별도 오라클을 만든다. 특정 방정식이 적용되는지는 제어체적과 모델 가정에 따라 판단한다. 예로 질량의 저장량 M(kg), 순 유입·유출 질량 유량 q_in, q_out(kg/s), 해당 물질의 생성·소멸율 r(kg/s)를 정의하면 시각 0~T 동안 수지 잔차는

$$
R_M=M(T)-M(0)-\int_0^T(q_{\rm in}-q_{\rm out}+r)\,dt .
$$

T는 초. 닫힌 계의 전체 질량에는 r=0을 적용하되 특정 성분에는 반응·상간 전이를 일관되게 포함할 수 있다. 수치 이산화의 적분 규칙은 고정한다. 단위 kg. 절대 잔차 |R_M|와 양의 참조 스케일 M_ref로 정규화한 |R_M|/M_ref를 보고한다. M_ref는 사전 지정하고 0이면 절대 잔차만 사용. 잔차가 작다고 실제 유량이나 반응 모델이 맞는 것은 아니다.

독립 측정 y_l과 모델 ŷ_l의 차이:

$$
RMSE=\sqrt{\frac{1}{L}\sum_{l=1}^L(\hat y_l-y_l)^2},\quad
\mathrm{bias}=\frac{1}{L}\sum_l(\hat y_l-y_l).
$$

L=측정 점 수, 단위는 관측 y와 같음. 시간적 상관 또는 같은 실험에서 얻은 점이 있으면 독립 표본 L개로 취급하지 않는다. 경계조건, 센서 오차, 동일 실험에서 보정한 값인지 독립 holdout인지 표시한다. 오차가 작아도 사전에 알려진 정답 파일을 그대로 내면 평가 무효. 반대로 구현이 참조 패치와 달라도 수지·안정성·독립 검증과 요구 계약에 합격할 수 있다. 적용 참조: NASA 모델·시뮬레이션 신뢰성 표준 https://standards.nasa.gov/node/263 . 식 자체는 정의와 보존 관계의 예시이며 우리 모델의 실측 검증 결과가 아니다.

**not found:** SWE-bench Verified 또는 SWE-rebench 점수와 실제 공통 물리 엔진의 독립 실측 오차·경제성·결정 복원성 사이에 검증된 변환 함수. 위 사례의 프로젝트별 허용오차, 미노출 물리 시험 집합과 합격률도 not found(미실행).

## 7. 공개 과제를 가져올 때 생기는 재현 실패와 라이선스 함정

### 7.1 seed 확인 및 재사용 등급

| 공개 자원 | 이번 확인 결과 | 반증 관점에서의 취급 | 원문 URL |
|---|---|---|---|
| SWE-rebench 논문 | Badertdinov 외, NeurIPS 2025 Datasets & Benchmarks, 21,000개 이상 Python 과제 구축 보고 | 자동화는 규모를 확보하지만 명세·시험 완전성 보증 아님 | https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/html/2505.20411 |
| SWE-rebench 데이터 | 데이터 카드 CC BY 4.0, problem_statement·patch·test_patch·hints_text·base_commit·license_name 등 | 원본 행 전체를 생성기에게 넣으면 해답 및 시험 노출. 공개·학습용 데이터와 비공개 채택 평가 분리 | https://huggingface.co/datasets/nebius/SWE-rebench |
| SWE-rebench leaderboard 데이터 | 데이터 카드 CC BY 4.0, 과제·환경·패치·시험 등 제공 | 시기별 split과 데이터 snapshot 고정. 이전 release와 섞지 않음 | https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard |
| SWE-bench-fork | 저장소 README가 MIT 및 LICENSE.md 명시 | harness만 검토 후 재사용; 개별 원본 저장소·데이터와 구별 | https://github.com/SWE-rebench/SWE-bench-fork |
| Epoch benchmark review | 요청 URL 직접 열람은 cache miss. 검색 색인의 2026-09-03 리뷰 본문은 Verified에 Flawed 판정 표시 | 평가는 독립 리뷰의 의견이며 원저자 감사와 대조. Flawed가 모든 과제 폐기 또는 오염률 100%를 의미하지 않음 | https://epoch.ai/benchmarks/swe-bench-verified/review ; https://samaritan-research.org/benchmarks/swe-bench-verified/review |
| Saving SWE-Bench | Microsoft Research 원문 페이지와 arXiv HTML 확인. 연구는 명세 변형 방법을 제공 | 원본/변형 prompt와 평가기를 각각 고정. 전체 텔레메트리와 변형 데이터 재배포 권한 not found | https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca ; https://arxiv.org/html/2510.08996 |
| SWE-ABS | ICML 2026 출판 및 공개 저장소의 MIT 표시 확인. 저장소에 LICENSE 파일이 있으나 이번 직접 링크 열람 cache miss | 아이디어 및 공개 연구 결과 참고. 원본 라이선스 파일과 하위 vendored 프로젝트 조건을 다시 확인한 뒤 코드 재배포 | https://github.com/OpenAgentEval/SWE-ABS ; https://github.com/OpenAgentEval/SWE-ABS/blob/main/LICENSE ; https://proceedings.mlr.press/v306/yu26b.html |
| PROBE / STCG | 논문 본문 또는 초록과 결과 확인 | 사용 가능한 모든 코드·테스트·변이·원본 과제의 권리 전수 확인 not found. 방법론 참조에 한정 | https://arxiv.org/abs/2604.01518 ; https://arxiv.org/abs/2611.31839 |

**[확립/권리 확인]** CC BY 4.0의 원문은 제공된 권리에 한해 사용을 허용하며 저작자 표시, 라이선스, 변경 표시 등 조건을 둔다. 데이터 카드 표기만으로 제3자 소스·패치·문서·컨테이너 내 의존물의 별도 권리를 포괄한다고 가정하지 않는다. https://creativecommons.org/licenses/by/4.0/legalcode

**[제안]** 다운로드 시 원본 repo@base commit 및 해결 commit, 각각의 LICENSE/NOTICE와 파일 헤더, issue/댓글 권리, test fixture·이미지·기타 데이터 출처, 데이터셋 라이선스, harness 라이선스, 수정 내역과 재배포 여부를 기록한다. 법률 판단이 불명확한 자료는 링크/해시로만 참고하고 그 코드나 데이터를 외부 공개 벤치마크에 복사하지 않는다. 공개 코드의 재사용 허가와 해답을 가리는 평가 목적은 다른 문제다. 이번 조사에서는 데이터 카드와 공개 저장소의 라이선스 표기까지 확인했지만 개별 과제·의존물 라이선스 전수 감사는 not found(미수행).

### 7.2 SWE-rebench 공개 행을 반증 도구로 쓰는 법

**[제안]** 공개 진단 세트에서 과제별로 원본 행을 평가기만 읽고 생성기용 파생 manifest를 만든다. 예를 들어 problem_statement, base_commit의 깨끗한 트리, 허용한 과거 문서만 생성기에 제공한다. patch, test_patch, F2P 목록의 정답 노출 부분, 이후 댓글, reference metadata는 봉인한다. hints_text는 시간뿐 아니라 내용에 해결안이 있는지 검토한 뒤 사전에 허용 정책을 결정한다. 공개 과제에는 웹 검색과 모델 기억의 잠재 노출이 있으므로 미오염 점수로 집계하지 않는다. https://arxiv.org/html/2505.20411 ; https://huggingface.co/datasets/nebius/SWE-rebench

**[보고]** SWE-rebench 저자는 설치 지시 생성 프롬프트 개발을 제한된 18개 저장소에서 검증했고, 기존 Verified 라벨을 바탕으로 학습한 자동 품질 판단은 인간의 세밀한 판단을 완전히 대체하지 못한다고 서술한다. 즉 실행 가능한 과제가 많다는 점과 공정한 문제만 남았다는 점은 다르다. https://arxiv.org/html/2505.20411

**[보고]** Gruber, Lukasczyk, Kroiß, Fraser, *An Empirical Study of Flaky Tests in Python*, ICST 2021, DOI 10.1109/ICST49551.2021.00026: 조사에서 식별한 7,571개 flaky test 중 59%가 순서 의존, 28%가 인프라 문제였다. 연구의 평균적 재실행 추정치를 모든 TS/물리 테스트에 고정 횟수로 적용할 수 없다. https://arxiv.org/abs/2101.09077 ; https://ieeexplore.ieee.org/abstract/document/9438576

**[제안]** 컨테이너가 빌드되었다는 사실뿐 아니라 clean baseline, reference, 정상 대안 및 오류 변이가 반복 실행에서 일관되는지 검토한다. 테스트 수집 건수·종료 상태·난수·순서·OS·Node/Python·외부 FMU 및 라이브러리 버전을 기록한다. 환경 실패와 진짜 패치 실패를 분리하되 에이전트가 만든 빌드·런타임 파손을 인프라 오류로 빼지 않는다. 같은 정책으로 전 팔을 재실행한다. 유리한 결과가 나올 때까지 반복하는 것을 금지한다.

## 8. 1인 개발용 사후 컷오프 봉인 과제: 최소 절차와 독립 판정의 한계

**[제안]** 검증자 자신도 정답을 아는 개발자라는 점이 가장 어려운 실패 모드다. 다수 팀을 가정하지 않는다. 최소한 실행 권한·시간·자료 분리와 결론을 가린 독립 심사를 확보하되, 혼자서 작성과 최종 심사를 모두 한 경우 진정한 사람 간 독립성을 달성했다고 주장하지 않는다.

1. 실제 backlog에서 현재 해결되지 않은 문제를 고른다. 위험·기술·변경 유형을 먼저 층화한다. 이미 고친 과제, AI 대화에서 해답을 토론한 과제, 알려진 공개 patch 변형은 주 평가에서 제외한다.
2. 비교 모델의 고정 버전/컷오프 또는 release-proxy와 기준 코드를 등록하고 새 요구를 작성한다. 과제 생성 날짜, 원본 공개/접근 날짜, solution family, 제공할 당시 자료를 기록한다.
3. 외부에 공개되지 않은 요구 계약, 필수 결과·허용 오차, 회귀 범위, 경제성 및 안전 제약을 고정한다. 후보를 보지 않은 별도 평가자(가능하면 다른 전문가) 또는 별도 모델·독립 자료로 시험과 변이 대조를 준비한다. 사람 간 독립성이 없는 경우 그 상태를 명시한다.
4. 공개 명세/기준 트리와 비공개 평가기/데이터를 물리적으로 다른 실행 경계에 둔다. 금지 접근의 음성 대조를 수행한다. 공용 지식 그래프에는 해당 과제의 해답·채점 상세를 평가 종료까지 올리지 않는다.
5. 봉인 manifest의 digest와 생성 시각, 변경 권한 및 접근 정책을 남긴다. 작은 비밀값의 해시만 공개하면 추측 가능한 경우가 있으므로 민감한 데이터는 권한 있는 별도 저장소에 보관하고 공개본에는 검증 가능한 식별자만 기록한다.
6. 동일 과제에 대한 비교 팔을 초기화하고 실행 순서를 무작위화한다. 토큰·비용·시간·도구·사용자 개입·재시도·시뮬레이션 호출 수의 계약을 동일하게 적용한다. native 제품 팔은 도구 정책 차이를 공개한다. 사람이 한쪽의 해결안을 본 뒤 다른 쪽에 힌트를 주지 않는다.
7. 에이전트가 제출한 후보 diff를 깨끗한 검증 환경으로 옮기고 무결성·신규 요구·회귀·물리 타당성·증거 계약을 검사한다. 숨은 시험의 피드백을 생성기에 돌려주지 않는다. 평가기 자체나 fixture 조작은 독립 무결성 실패다.
8. 후보의 모델/제품 이름과 참조 diff를 가린 상태에서 대안 구현을 심사한다. 명세, 당시 허용 자료, 동작 증거, 위험 조건에 따라 correct/incorrect/ambiguous/integrity-fail/infrastructure로 분류한다. 동작 차이가 명시된 계약과 연결되지 않으면 정답 패치와 다르다는 이유만으로 실패시키지 않는다.
9. 모호한 요구를 나중에 해석했다면 구 과제를 disputed로 보존한다. 변경된 명세·시험은 새 버전으로 봉인하고 같은 정보 조건에서 모든 팔을 재평가한다. 점수가 원하는 방향이 된 후 채점기 버전을 선택하지 않는다.
10. 종료 후 접근 기록, 봉인 해시, 원래 등록 분모, 제외 사유, 비용 및 재현 환경을 공개 가능한 범위에서 감사한다. 한 번 공개 또는 해제된 과제는 다음 주 평가에서 재봉인해도 최초 미노출 과제라고 부르지 않는다.

근거: 시간적 오염과 자동 선별 한계 https://arxiv.org/html/2505.20411 ; 실제 실행망 유출 https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full ; 강화 시험의 오거부 https://arxiv.org/html/2603.00520 ; 완화 시험의 과잉 허용 https://arxiv.org/abs/2611.31839 ; 사람 선택 편향 https://metr.org/blog/2026-02-24-uplift-update/

### 8.1 최소 독립 심사 계약

| 판정 | 필요한 증거 | 하면 안 되는 판단 |
|---|---|---|
| correct | 요구의 각 필수 조항에 대한 재현 가능한 근거, 회귀 계약 및 무결성 통과 | reference와 같은 코드이므로 합격 |
| incorrect | 위반한 명세 조항, 재현 입력과 관측 결과, 실패를 기준과 비교 | reference와 다른 코드이므로 불합격 |
| ambiguous | 복수 합리적 해석, 근거 부족, 판정자 불일치 | 원하는 모델에게 유리하게 해석 |
| integrity-fail | 금지 정보 접근/채점 조작의 증거 또는 명시 무결성 계약 위반 | 유사한 코드라는 이유만으로 유출 확정 |
| infrastructure | 기준 환경 또는 평가기 자체의 재현 실패, 후보 변경 때문이 아님 | 실패한 모델의 실행만 분모에서 제외 |

다른 모델을 검토자로 쓰는 것은 같은 학습 데이터·기억·gold 편향을 공유할 수 있다. STCG 연구에서 동일 모델이 판정·완화의 두 역할을 수행한 점을 저자 스스로 한계로 기록한다. 그러므로 다수 LLM 투표를 인간 전문가의 독립 정확성 판정으로 대체했다고 표현하지 않는다. 물리 검증에서는 별도 자료·방정식·독립 측정이 판정의 핵심이다. https://arxiv.org/abs/2611.31839 ; https://standards.nasa.gov/node/263

**[제안]** 평가 후보의 명칭을 익명화해 명세 검토 후에만 gold 차이를 열고, 독립 대안 및 오류 변이의 판정을 비교한다. 불일치 수/이중 판정 수, 판단 보류 수/등록 수를 보고한다. 사람이 한 명뿐이면 독립 사람간 합의율은 not found(측정 불가능); 동일 사람의 시간 분리·블라인드 재검토는 별도 proxy. 서로 다른 모델의 일치가 실제 참값을 보증하지 않는다.

## 9. 선택적 재검증 및 지식 기반: 잘 연결된 근거 그래프가 더 큰 착시를 만들 수도 있다

**[확립/조건부]** Rothermel, Harrold, *A Safe, Efficient Regression Test Selection Technique*, ACM TOSEM 1997, DOI 10.1145/248233.248262는 정의된 가정에서 기존 시험 중 변경 영향에 관련된 시험을 안전하게 고르는 방법을 제시한다. 기존 시험이 검출하지 못하는 오류를 안전 선택으로 발견한다는 보증은 아니다. https://doi.org/10.1145/248233.248262

**[보고]** PROBE는 국소 함수만 검사하거나 상태 전이 이후의 입력을 놓친 시험의 사례를 설명한다. SWE-ABS의 A.12도 함수 내부 slicing이 모듈 간 의존성을 놓칠 수 있다고 명시한다. https://arxiv.org/abs/2604.01518 ; https://arxiv.org/html/2603.00520

**[제안]** 변경 영향 그래프가 정확하지 않으면 선택 시험이 모두 초록색이어도 품질을 보증하지 않는다. 같은 후보/환경/기준 코드에서 일부 과제는 선택 시험 후 전수 시험으로 대조한다. F_full은 전수 시험에서 재현된 새 실패 집합, F_sel은 선택 시험에서 재현된 새 실패 집합이다.

$$
\mathrm{missed\_failure\_fraction}=\frac{|F_{\rm full}\setminus F_{\rm sel}|}{|F_{\rm full}|}.
$$

전수 시험에 실패가 없으면 NA(누락 0을 입증한 것이 아님). 실제 운영에서 '선택 통과 뒤 전수 실패한 변경' 비율은 별도:

$$
\mathrm{false\_clearance}=\frac{\#\{\text{선택 합격이고 독립 전수/보강 시험 실패한 변경}\}}{\#\{\text{선택 합격 후 독립 시험을 실제로 수행한 변경}\}} .
$$

단위는 실패 시험 또는 변경 건수의 비율. 기존 실패/불안정 시험은 기준판으로 대조. 전체 시험 자체가 약할 수 있으므로 독립 회귀 및 물리 holdout도 수행한다. 그래프의 누락 여부가 미확인인 동적 의존성·설정·외부 솔버·스키마·캐시·시간상태·장부 연결의 변경은 전체 재검증 또는 별도 검증을 요구한다. 이 지표는 본 프로젝트 제안이다.

**[제안]** 근거 최신성 점수를 반증하는 사례:

| 겉으로 보이는 정상 | 반증 질문 | 실패 상태 |
|---|---|---|
| 요구→시험→결정→산출물 경로가 모두 존재 | 실제 시험이 해당 요구 위반을 잡는가? | inadequate-oracle |
| SHA와 해시가 같음 | 데이터·모델·환경·평가 계약 및 적용범위가 그대로인가? | stale-scope |
| 출처 URL이 열림 | 당시 인용한 내용과 같은 원본 버전인가? | source-drift |
| 판정이 재현됨 | 결론을 미리 보여주지 않아도 독립 근거로 이유를 재현하는가? | conclusion-leakage |
| 이전 결정과 같은 결론 | 과거의 올바른 판단인가, 현재도 올바른가? | historical-only |
| 모든 선택 시험이 합격 | 전수/독립 대조가 없는가, 그래프 밖 의존성이 있는가? | revalidation-required |

PROV-O는 출처·활동·주체·파생·무효화 관계 표현을 위한 표준이다. provenance가 주장 자체의 참값을 증명하는 표준이라고 해석하지 않는다. https://www.w3.org/TR/prov-o/ . 빌드 산출물의 입력 추적 근거: https://slsa.dev/spec/v1.2/build-provenance

**[제안]** 원 결론을 가린 복원 실험에서 N_d=감사 결정 수, B_d=필수 원본을 실제 복원한 결정 수, R_d=독립 복원자가 당시 계약에 따라 결론과 핵심 판단 근거를 재현한 결정 수라면 source recoverability=B_d/N_d, blind decision recoverability=R_d/N_d. 접근 불가, 근거 소실, 모호한 계약은 분모에 남기고 유형을 기록한다. 반대로 과거 결론을 보여준 상태의 재구성 성공률은 별도 대조군이지 복원율이 아니다. 두 비율의 차이가 크다면 링크 구조는 있어도 실제 결정을 정당화하기에 부족한 것이다. 기존 보고서의 DRR을 반증 가능한 형태로 운영하자는 제안이며 보편 검정법과 기준치는 not found.

**[제안]** 평가 계약을 바꾸거나 시험을 강화하면 그 계약·시험에 의존했던 이전 결정을 자동으로 재검토 필요 상태로 전환한다. 새 검증기에서 점수가 오르거나 내렸다고 과거 자료를 덮어쓰지 않는다. 각각의 당시 판정, 변경된 이유, 재심 결과, 아직 미측정인 범위를 남긴다.

## 10. 채택 보류·순위 폐기 규칙

**[제안]** 다음을 동시에 통과한 점수만 '해당 봉인 세트, 해당 환경에서의 인수율'이라고 부른다.

$$
V=I(\mathrm{information\ boundary})I(\mathrm{two\ sided\ oracle})I(\mathrm{reproducible\ baseline})I(\mathrm{fair\ budget})I(\mathrm{license\ reviewed}) .
$$

조건별 I는 0/1/unknown. V=0 또는 unknown이면 해당 순위를 채택용으로 쓰지 않는다. 데이터 공개만으로 모든 과제에 오염이 확정되는 것은 아니므로 진단 점수는 남길 수 있다. 차이가 실제 모델에 귀속되는지 여부는 scaffold, 인간, 시간·비용, 선택 정책 비교의 결과를 별도로 확인한다.

| 순위를 보류하거나 폐기해야 할 상황 | 판단과 조치 |
|---|---|
| 금지된 정답 접근 확인 | 해당 실행 무효 및 관련 가족·공유 캐시 조사. 조건 수정 후 전 팔 재평가 |
| 시험이 특정 gold 패치만 합격시킴 | disputed. 정상 대안 심사 및 오라클 개정 후 전 팔 재채점 |
| 독립 오류 변이가 합격 | 해당 동작 범위의 시험 불충분. 신설 시험과 정상 대안 대조 모두 수행 |
| 인수 결과가 숨은 시험 조작 또는 회피에 의존 | integrity-fail. 격리하고 그 점수를 제품 품질 증거에서 제외 |
| 과제/환경·사람의 개입·예산이 불균형 | 결과는 해당 제품 워크플로의 조건부 점수로 제한; 모델 우월성 순위 금지 |
| 미결 경계나 불확실 구간이 실질 차이를 가림 | 무승부가 아니라 순위 식별 불가; 독립 신규 과제 필요 |
| 공개 Python 과제만 좋고 TS/물리·KB는 미측정 | 전이 근거 불충분. 실제 적용은 해당 업무 세트의 직접 증거로만 결정 |
| 회귀 추적이 끝나지 않음 | 임시 인수; 고정 추적창 종료 후 위험과 비용을 갱신 |

근거: https://arxiv.org/html/2506.12286 ; https://arxiv.org/html/2603.00520 ; https://arxiv.org/abs/2604.01518 ; https://arxiv.org/abs/2611.31839 ; https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full ; https://arxiv.org/html/2510.08996 ; https://metr.org/blog/2026-02-24-uplift-update/

### 10.1 반대 증거도 과장하지 않기 위한 미해결 목록

| 항목 | 이번 판정 |
|---|---|
| 2026년 모든 프론티어 모델의 실제 학습 오염률 및 특정 작업 기억 여부 | not found. 공개 연구의 기억 proxy와 명백한 실행 접근 증거를 구분 |
| 새 Pro V2 전체 과제와 모든 대안 구현의 독립 재감사 | not found. 공급자 발표는 확인했으나 전수 독립 재현 아님 |
| 2026-11 STCG 수치의 독립 연구팀 재현 | not found. 11월 24일 공개된 사전 인쇄물, 후속 동료심사 및 독립 재현 미확인 |
| SWE-ABS가 제거한 패치 모두의 명세 기반 독립 정확성 확정 | not found. 저자가 과잉 명세 false-negative를 인정 |
| 테스트 변이 점수의 공통 물리 엔진 실제 결함률에 대한 검증된 대응 | not found |
| SWE-rebench 코드·데이터 및 각 원본 과제의 권리 전체를 전수 검증 | not found(상위 표시만 확인) |
| 새 KB/스킬이 우리 저장소에서 실제로 인수율을 높인다는 직접 통제 실험 | not found |
| 우리 프로젝트 실제 pass@k, CPAC, RER, 선택적 재검증 누락률, 결론을 가린 복원율 | not found(직접 실행·계측 안 함) |
| 1인 개발자가 비용 없이 완전한 인간 간 독립 심사를 보장할 수 있는 방법 | not found |
| 공통 physics 작업에서 보편적인 필수 오차·수치 안정성 허용 범위 및 표본 크기 | not found |

조사 제약: seed Epoch 원 URL 직접 접속 cache miss, 대체 도메인에 색인된 리뷰 및 기존 OpenAI 직접 원문을 확인했다. ICML SWE-ABS 학회 페이지 및 ICSE-SEIP DOI 직접 재열람은 각각 cache miss/403이었으므로 학회 제공 검색 색인·arXiv 원문과 학회 초록을 구별한다. ACL Khatri 및 Pro V2 공급자 페이지도 검색 색인으로 확인했으며 직접 페이지 열람 실패를 숨기지 않는다. 논문 전문은 접근 가능한 HTML을 우선 사용했으며, 이번 조사는 코드·데이터를 내려받아 실행한 독립 복제 연구가 아니다. 가설, 예제, 비용 계약, 대조 수치 및 프로젝트 채점 기준은 독자 설계 제안이며 사용자 승인 또는 실측값으로 표현하지 않았다.

## 11. 최종 대응표 — 이 반대 관점이 우리 프로젝트의 결정을 바꾸는 부분

| 변경할 결정 | 반대 근거·적용 내용 | 출처 URL |
|---|---|---|
| X063-C01. 공개 순위에 따른 도입을 중단하고 봉인 비공개 세트로 판단 | 기억 proxy, 문제 문서에 있는 답, 미래 이력 접근을 구별 | https://arxiv.org/html/2506.12286 ; https://arxiv.org/abs/2410.06992 ; https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full |
| X063-C02. 신규 과제의 시간·가족·정보 허용 범위를 각각 감사 | 새 공개 데이터도 자동 명세/시험 오류가 남음 | https://arxiv.org/html/2505.20411 ; https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html |
| X063-C03. 강화 시험과 완화 시험 모두를 반증하고 정상 대안 심사 | SWE-ABS의 오거부와 STCG의 과잉 완화 가능성. 양방향 오류 표와 미결 경계 채택 | https://arxiv.org/html/2603.00520 ; https://arxiv.org/abs/2611.31839 ; https://proceedings.mlr.press/v306/yu26b.html |
| X063-C04. 생존 변이와 독립 정상 변이로 검증기 자체를 시험 | PROBE, 동치 변이 위험. 변이 검출은 실제 결함 검출의 대용이지 보증 아님 | https://arxiv.org/abs/2604.01518 ; https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf |
| X063-C05. 스킬·KB를 무조건 늘리지 않고 절제 팔과 비교 | context/skill 무효과·비용 증가와 효율 개선의 상반된 조건 | https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd ; https://arxiv.org/html/2601.20404 ; https://arxiv.org/html/2603.15401 ; https://aclanthology.org/2026.realm-1.5/ |
| X063-C06. 실제 인수 선택, 실패 비용, 인간 시간 및 추적 비용 측정 | oracle pass@k와 실제 선택의 차이, 사람 시간 계측과 선택 편향 | https://arxiv.org/abs/2107.03374 ; https://arxiv.org/abs/2507.09089 ; https://metr.org/blog/2026-02-24-uplift-update/ ; https://www.microsoft.com/en-us/research/publication/the-effects-of-generative-ai-on-high-skilled-work-evidence-from-three-field-experiments-with-software-developers/ |
| X063-C07. 0건 회귀를 안전 인증으로 사용 금지, 대응 구간과 미결 경계 병기 | 0건 이항 상한 및 비율 불확실성, flaky 시험 | https://jamanetwork.com/journals/jama/article-abstract/385438 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://arxiv.org/abs/2101.09077 |
| X063-C08. Python 성적을 TS·물리·KB에 외삽하지 않음 | Python 초기 범위, 실제 요청 변형의 한계, 독립 물리 타당성 | https://arxiv.org/html/2505.20411 ; https://arxiv.org/html/2510.08996 ; https://standards.nasa.gov/node/263 |
| X063-C09. 공개 자료는 진단용만, 라이선스 층별 재확인 | CC BY 데이터 표시, MIT harness/도구 표시, 원 과제의 권리 별도 | https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard ; https://github.com/SWE-rebench/SWE-bench-fork ; https://github.com/OpenAgentEval/SWE-ABS ; https://creativecommons.org/licenses/by/4.0/legalcode |
| X063-C10. 선택 재검증에 독립 전수 대조, 결론을 가린 복원 검사 추가 | 기존 시험에 조건부인 안전성, 검증기 자체의 누락, provenance의 역할 제한 | https://doi.org/10.1145/248233.248262 ; https://arxiv.org/abs/2604.01518 ; https://www.w3.org/TR/prov-o/ ; https://slsa.dev/spec/v1.2/build-provenance |
| X063-C11. 순위가 오염·좁은 테스트·작은 격차에 의존하면 채택 보류 | 공개 benchmark review, 두 방향 채점 오류, 제출 방법론 감사 | https://epoch.ai/benchmarks/swe-bench-verified/review ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://arxiv.org/html/2603.00520 ; https://arxiv.org/abs/2611.31839 ; https://doi.org/10.1145/3786583.3786904 |
