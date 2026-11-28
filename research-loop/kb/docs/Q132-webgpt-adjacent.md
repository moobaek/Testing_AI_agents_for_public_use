---
id: Q132-webgpt-adjacent
question_id: Q132
domain: logistics
source: webgpt-adjacent
title: 커버 기간(Reichweite)이 가장 짧은 부품 먼저 — 세트 완성과 부딪칠 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q132 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q132 보완 연구 보고서 — 보완재 동기화 문제의 이웃 분야 해법과 2021–2026년 진전

조사일: 2026-11-29 (KST). Deep Research 미사용. 일반 웹 검색과 출판사·저자 원문·연구기관·공개 저장소 확인을 이용했다.

## 0. 판정 요약: 무엇이 기존 결론을 바꾸는가

**결론: shortest-cover-first(이하 SCF, 최단 재고 커버리지 우선)는 유지할 만한 부족 경보이지만, 최종 배차 우선순위를 보완재가 합류하는 작업 단위의 시간·위험·자원 기회비용으로 바꾸는 것을 우선 검증해야 한다. 키트 완성도 역시 최종 목적함수가 아니라 동기화 제약을 표현하는 중간 상태다.**

이번 시각에서 추가하는 핵심은 다섯 가지다.

1. **정보통신의 coflow(공동 작업에 속하는 전송 묶음)**: 가장 짧은 개별 전송이 아니라 마지막 필수 전송의 완료 시각과 공유 자원 병목을 대상으로 삼는다. 2022년 Philae, 2024년 CoFair, 2026년 AdaCoflow는 각각 관측되지 않은 작업 크기 추정, 공정성, 온라인 피드백에 관한 별도의 발전을 보여 준다. https://doi.org/10.1109/TNET.2021.3138923 ; https://ieeexplore.ieee.org/document/10640278/ ; https://doi.org/10.1016/j.comnet.2026.112526
2. **재고 OR의 최근 반례와 정리**: 2021년 MTS 연구는 ATO에서 성립하던 준비완료 우선의 지배 관계가 MTS에서는 일반적으로 성립하지 않음을 보였다. 2023년 일반 BOM과 이질적 리드타임의 점근 최적 제어, 2024년 확률적 리드타임의 상관 문제, 2026년 다단계 조달 최적화가 이 문제를 확장했다. https://doi.org/10.1007/s43069-021-00067-y ; https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/opre.2009.0365 ; https://doi.org/10.1016/j.ejor.2026.01.043
3. **건설·병원의 준비 완료 관리**: 투입 가능한 작업의 조건 충족 여부와 실제 작업 완료율은 서로 다른 측정 대상이다. 필수 도구·자재 중 하나가 빠져도 작업이 지연될 수 있지만, 준비 상태 개선이 곧바로 일정 전체의 개선을 보장하지는 않는다. https://escholarship.org/uc/item/5t90q8q9 ; https://doi.org/10.24928/2021/0147 ; https://doi.org/10.1186/s12893-024-02407-1
4. **확률 제어·학습의 평가 대상 변경**: 개별 품목의 ETA 평균오차를 줄이는 것과 전체 키트가 제때 완성되는 결정을 잘 고르는 것은 다르다. 공동 도착 분포, 제한된 미래 탐색, 실제 의사결정 후회(regret)를 측정한다. https://doi.org/10.1287/opre.2009.0365 ; https://doi.org/10.1016/j.eswa.2022.117156 ; https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1007/s12532-024-00255-x
5. **양자 통신·경제 생산망의 경고**: 여러 자원이 함께 있어야 성립하는 서비스와 상류 공급의 파급효과는 개별 부족량과 독립적으로 평가할 수 없다. 특정 장기 안정성 정리나 거시경제의 수치 자체를 8.6일 물류 시뮬레이션에 이식해서는 안 된다. https://doi.org/10.1287/opre.2023.0032 ; https://doi.org/10.1016/j.jedc.2022.104527

**직접 답변:** SCF가 키트 기반 정책보다 정지를 줄이는 경우도, 늘리는 경우도 있다. 다른 필수 부품이 충분하고 운송시간·정지단가·자원경합이 비슷하면 낮은 커버리지가 실질적 긴급성을 나타낼 수 있다. 반대로 동시에 부족한 자재 중 하나만 먼저 보내도 다른 자재가 늦게 도착해 정지가 풀리지 않고, 그 운송이 다른 공장의 즉시 해제 기회를 빼앗으면 SCF가 정지를 늘릴 수 있다. 키트 우선도 긴급한 단일 결품을 장시간 희생하거나 불필요한 조립가능 재고를 쌓으면 역효과가 난다. 이 방향성은 주어진 AND 제약의 논리적 귀결 및 기존 보고서의 자체 반례를 종합한 판정이며, 보편적인 경험적 효과 크기는 아니다.

질문의 자동차 인바운드 다단계 운송 네트워크와 동일한 조건으로 두 정책의 정지시간을 직접 비교한 2021–2026 공개 실증 효과의 범위: **not found**. 따라서 외부 논문의 수치로 TAKT의 절감률을 약속하지 않는다.

### 0.1 기존 문서 확인 및 중복 방지

GitHub 플러그인으로 master 브랜치의 기존 Q132 일반 조사 원문을 읽었다.

- 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q132/webgpt.md
- 읽은 파일 blob SHA: 41ca90fd6f921d0dc30f2488a6295cb318875ff6.
- 기존 원문은 SAP의 Reichweite 정의, ATO의 NHB/FRFS와 분리 원리, 자동차 사내 공급·허브 밀크런, BOM 최소값, 정지 장부 반사실적 점수, Stockpyl/OR-Tools, 시드짝 실험 및 지각 장부 종료 경계 문제를 이미 상세히 다룬다. 이 글은 그 장들을 다시 서술하지 않고 해당 문제와 구조적으로 대응하는 이웃 연구의 추가 결과를 중심으로 한다. 기존 U1–U12와 정책 P0–P4는 보존하고, 아래 A 계열 진단 및 실험을 추가하는 형태로 제안한다.
- 프로젝트 조건은 질문 및 제공된 00-PROJECT-BRIEF.md의 내부 설명(2026-11-28, 잠정 기록)에 따른다. 내부 브리프의 수치는 외부 공개 실측으로 취급하지 않는다. 실제 엔진 실행·소스 수정은 하지 않았다.

### 0.2 검색 범위와 근거 표시

검색 범위는 2021–2026 출판물 중심으로, 필요시 그 이전 공개 소프트웨어와 기초 개념을 포함했다. 검색어: make-to-stock assembly component allocation, asymptotic assemble-to-order inventory control, exogenous random lead times, coflow scheduling, shortest-effective-bottleneck, controlled slowdown, multi-way matching, max-weight, online hypergraph matching, construction make-ready Last Planner, sterile processing surgical instrument errors, dynamic input-output production networks, scenario economic MPC, decision-focused learning, smart predict then optimize, deep reinforcement learning assembly systems.

근거 표시: T=명시된 모형·가정 안의 정리, E=논문 내 수치실험 또는 관측, P=실무 방법·공식 자료, D=본 보고서의 자체 유도·설계 제안, L=제한된 공개 초록·등록 정보만 확인. 정리·수치실험·현장 관측은 서로 대체하지 않는다. 직접 확인한 웹 원문은 Reiman 등(2023) 출판사 HTML, Nichol 등(2024) 출판사 HTML, Jajoo 등과 Zubeldia 등의 저자 프리프린트, Pavone 등의 저자 프리프린트, Elmachtoub & Grigas의 저자 프리프린트, Zenodo 재현 자료 등록 기록 및 공식 코드 README 등이다. Albrecht(2021), Muharremoglu 등(2024), Tang & Khalil(2024), Qian 등(2022), Pang 등(2026) 등의 일부 출판사 본문은 초록/미리보기 또는 검색 색인만 접근되었다. ScienceDirect 403, MDPI 429, PMC 보안 확인, 일부 IGLC 캐시 실패가 있었으므로 읽지 못한 표·원시 자료·실험 조건은 not found로 남긴다. 문헌의 연도는 정식 권·호 기준으로 쓰고 온라인 선출판 연도는 필요한 경우 병기한다. 아래 제안은 기존 프로젝트 결정이 아니라 연구자가 선택한 시험 설계다.

## 1. (a) 이웃 분야의 공통 결정 대상: 부족 품목이 아니라 동기화 장벽

### 1.1 비교 대응표

| 분야 | 동시에 필요한 자원 또는 사건 | 최종 성과 | 우리 배차와 대응 | 이식할 수 없는 전제 |
|---|---|---|---|---|
| ATO/MTS 재고 OR | 공용·전용 부품의 BOM 조합 | 조립품 미충족 비용·재고 비용 | 재고와 예정입고의 공동 상태 | 무제한 공급능력, 즉시 조립, 무한기간 등 |
| 데이터센터 coflow | 한 단계의 필수 데이터 전송 전체 | 마지막 전송 완료 시간 | 배치의 필수 자재 하역 완료 | 연속·분할 가능한 대역폭, 가변 전송률 |
| 양자 스위치 matching queue | 요청 및 둘 이상의 qubit | 매칭 처리율·대기열 안정성 | 공유 자원과 여러 필수 입력의 매칭 | 양자 소멸, 장기 안정성 조건 |
| 호출형 합승 hypergraph matching | 함께 서비스할 수 있는 승객 집합 | 매칭 효용/비용 | 적법한 복수 운송의 조합 및 실행 기한 | 승객이 사라지는 outside option, 특정 단조비용 |
| 건설 Last Planner | 자재·선행작업·작업자 등 제약 해소 | 준비 완료·계획 이행 | 배치 시작 전 준비 장벽 | 일·주 단위 계획, 작업 순서 협상 |
| 수술실 준비 | 정확한 도구·트레이·가용 인력 | 수술 시작/진행 지연 | 필수 부품의 실제 사용 가능 여부 | 환자 안전의 비가격 제약, 도구 재사용 |
| 생산망 경제학 | 필수 중간재 및 생산능력 | 산업·경제 산출량 | 상류 원인과 하류 병목 | 산업별 집계, 가격·수요 조정 |
| MPC·의사결정 중심 ML | 상태·제약·미래 시나리오 | 실행 행동의 비용 | 순위 대신 합법 행동의 조건부 효과 | 선형 모델·고정 가능집합 등의 가정 |

근거: ATO/MTS https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1007/s43069-021-00067-y ; coflow https://doi.org/10.1109/TNET.2021.3138923 ; https://ieeexplore.ieee.org/document/10640278/ ; matching https://doi.org/10.1287/opre.2023.0032 ; https://doi.org/10.1287/opre.2022.2277 ; 건설 https://escholarship.org/uc/item/5t90q8q9 ; 의료 https://doi.org/10.1186/s12893-024-02407-1 ; 경제 https://doi.org/10.1016/j.jedc.2022.104527 ; 제어/ML https://doi.org/10.1016/j.eswa.2022.117156 ; https://doi.org/10.1287/mnsc.2020.3922 . 자동차로의 대응과 비이식 판단은 D.

### 1.2 운영 정의와 단위: 미래 장벽의 해소 시각

기존 원문의 재고 커버리지와 BOM 정의를 사용하되, 이웃 분야 관점에서는 다음 양을 추가한다.

| 기호 | 의미 | 단위 |
|---|---|---|
| \(t,H,W\) | 배차 결정 틱, 전체 실험 끝, 온라인 예측 구간 | tick |
| \(j,p,i\) | 작업/배치, 공장, 필수 품목 | ID |
| \(M_j\) | 배치 j에 필요한 품목 집합 | 집합 |
| \(b_{ji}\) | 배치 j의 품목 i 요구량 | 개/배치 |
| \(T_{ji}^{a,\omega}\) | 정책 후보 a와 시나리오 \(\omega\) 아래 j에 실제 사용 가능한 i의 요구량이 확보되는 최초 시각 | tick |
| \(T_j^{a,\omega}\) | 모든 필수 품목의 동시 사용 가능 시각 | tick |
| \(e_j,d_j\) | 배치가 재료만 있으면 시작할 수 있는 기준 시각, 작업 납기 | tick |
| \(v_j\) | 사전 정의한 작업별 지연 가중치 | 비용단위/tick 또는 무차원 |
| \(S_p^\pi\) | 정책 \(\pi\)의 공장 p 재료 부족 정지 | 공장-tick |
| \(\mathcal F_t\) | 시각 t에 관측 또는 발표된 정보 | 정보집합 |
| \(\mathcal A(s)\) | 현재 상태 s에서 엔진이 허용하는 후보 행동 | 집합 |

예약된 단일 배치, 확보량을 다른 배치가 먼저 소비하지 않는 단순 상태라면

$$
T_j^{a,\omega}=\max_{i\in M_j}T_{ji}^{a,\omega}.
$$

실제로는 재고가 공유되고 생산 순서가 변할 수 있으므로 위의 max는 각 물량이 해당 배치에 계속 확보될 때만 정확하다. 그렇지 않으면 시뮬레이터의 순차 재고 차감 및 배치 이벤트에 따라 다음 식으로 정의한다.

$$
T_j^{a,\omega}=\inf\{u\ge t:\ I_{pi}^{a,\omega}(u\mid j)\ge b_{ji}\;\forall i\in M_j\}.
$$

\(I(u\mid j)\)는 이전 작업의 재고 소비, 기존 예약, 하역 및 후보 행동을 반영하고 j가 아직 시작하기 직전의 사용 가능한 재고다. 실제 생산 재개는 여기에 설비·작업자·선행 작업·수요 제약을 더한 결과다. 구간 내 해소되지 않으면 +∞라는 영구 예측이 아니라 right-censored(최소한 \(t+W\) 이후)로 표시한다. 이 수식은 공동 완료를 재고·운송에 옮긴 D이다. 대응하는 coflow 정의: https://arxiv.org/abs/2108.11255 ; 공용 부품의 배정·리드타임 결합: https://doi.org/10.1287/stsy.2022.0099 .

**새로 구분할 세 가지 양**: (i) 품목이 얼마나 빨리 부족해지는가, (ii) 해당 배치의 모든 제약이 언제 해소되는가, (iii) 그 해소 시각을 앞당기기 위해 다른 공장에 어떤 기회비용을 부과하는가. (i)는 SCF, (ii)는 키트 준비도, (iii)는 최종 행동 비교다. 동일한 양으로 취급하지 않는다.

### 1.3 결정 시점의 정보 계약

사용 허용: 지금 재고 및 예약, 알려진 BOM/작업 순서·공장 가동 일정, 출고 준비 상태, 현재 트럭 및 도크·운전 가능 상태, 이미 예정된 도착, 당시 존재했던 ETA 예측과 불확실성, 기존 배송 계획. 사용 금지: 아직 발표되지 않은 작업지시, 실제로 앞으로 발생할 교통·생산 장애·하역시간 난수의 참값, 실험 종료 후 작성된 라벨. 시뮬레이션 상태를 복사할 수 있어도 미래 사건 테이프는 운영 정책에 넘기지 않는다. 조건부 시나리오 샘플과 oracle 진단은 별도 모드다.

상태에서 계산할 수 없는 경우 unknown, 실제 확인된 무수요, 단순히 예측창 안에 관측되지 않는 경우를 구분한다. 불확실한 ETA는 사후 실현 시각으로 덮어쓰지 않는다. 이 계약은 D이며, 순차적으로 공개되는 정보의 구조에 대한 관련 논문은 https://doi.org/10.1287/opre.2022.2277 ; 공동 확률적 리드타임 평가에 대한 문헌은 https://doi.org/10.1287/opre.2009.0365 .

## 2. (b) 재고 OR의 최근 결과: ATO에서 MTS로, 독립 리드타임에서 공동 상태로

### 2.1 2021년 MTS 연구: 준비된 주문 우선도 일반적인 지배 전략이 아니다

Martin Albrecht (2021), “Component Allocation in Make-to-stock Assembly Systems,” SN Operations Research Forum(현 Operations Research Forum 표기), 2, article 27. https://doi.org/10.1007/s43069-021-00067-y ; 출판사 초록 https://link.springer.com/article/10.1007/s43069-021-00067-y .

저자는 재고생산(MTS) 조립에서 FCFS와 FRFS를 비롯한 부품 배정 규칙을 비교했다. ATO에서 보고된 FRFS의 지배성이 MTS로 일반화되지 않는다는 결과를 보고했다. 논문 내 수치실험에서 예상 완제품 백오더 비용을 최소화하는 FRFS의 변형은 표준 FCFS 대비 보유·백오더 비용 평균 8.2%를 절감했으며, 용량이 빡빡할 때 개선폭이 커졌다고 한다(E/L). 세부 사례별 최소/최대 및 재현용 원자료는 not found. 공개 초록에서 확인한 비용 범주 이외에 트럭 정지 비용을 포함했다고 가정하지 않는다.

TAKT 적용: 현재 물류판은 완제품 재고생산인지 주문 조립인지 한 가지 이름으로 고정하기보다 각 공장의 실제 생산 개시·재고 예약·완제품 수요 구조를 분류해야 한다. 상류 공장이 후속 수요를 위해 선행 생산하고 하류가 출하계획에 맞춰 조립한다면 동일한 배정 규칙의 효과가 공장마다 달라질 수 있다. P1(SCF)과 P3(키트) 비교를 전체 평균 한 개로 종료하지 않고, 고정 생산 순서, 공용 부품 경합, 상류 선행 생산의 조합에 따라 층화한다. 외부의 8.2%는 우리의 정지시간 감소율이 아니다.

### 2.2 2023년 일반 BOM과 이질적 리드타임의 점근 최적 제어

Martin I. Reiman, Haohua Wan, Qiong Wang (2023; online 2022), “Asymptotically Optimal Inventory Control for Assemble-to-Order Systems,” Stochastic Systems 13(1), 128–180. CC BY 4.0. https://doi.org/10.1287/stsy.2022.0099 .

이 논문은 일반 BOM, 부품마다 다른 결정론적 리드타임 및 미충족 수요의 백오더를 포함한다. 공급능력 무제한 및 조립시간 무시의 모형에서 장기 평균 재고 비용의 하한을 다단계 확률계획으로 구하고, 재고 위치와 백오더의 목표를 추적하는 제어 정책을 만든다. 부품 배정 시에는 BOM과 백오더 비용을 반영한다. 최장 리드타임이 증가하는 점근 구조에서 diffusion scale의 최적성을 증명한다(T). 저자의 제2정리, 5.2절, 식 (15) 및 수치실험을 확인했다. 출처: https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 .

원 논문의 정리에서 하한은 단계별 확률계획의 해와 기대 수요에 관련된 항으로 구성되지만, 그 식을 그대로 TAKT의 유한기간 정지·지각·운송 장부 하한으로 취급할 수 없다. 다음은 이 논문에서 가져온 하한-정책 비교 구조만 이식한 D이다.

$$
\underline J(s,\omega)=\min_{x\in\mathcal X_{\rm relax}(s,\omega)}J(x,\omega),\qquad
\mathcal X_{\rm legal}(s,\omega)\subseteq\mathcal X_{\rm relax}(s,\omega).
$$

같은 초기상태·장부·기간에서 같은 외생 경로를 사용하고, 실제 가능한 정책이 만드는 실행 궤적을 모두 포함하도록 제약을 완화했다면

$$
\underline J(s,\omega)\le J^\pi(s,\omega).
$$

\(\mathcal X_{\rm relax}\)는 예를 들어 차량 충돌·공유 도크 제약 일부를 제거하고 미래를 아는 최적화 모형이다. 비용항을 임의로 없애는 경우에는 다른 비용 하한으로 명시하고 같은 장부 비교라는 표기를 사용하지 않는다. 실제로 전수해를 풀지 않고 미래를 아는 휴리스틱을 실행한 결과는 하한이 아니라 oracle 휴리스틱의 성과다. 최적 solver의 인증된 bound와 incumbent를 분리한다.

이 방법의 직접 적용은 검증용 소형 판에서만 권한다. 예컨대 기준판 전체 대신 한두 공장, 제한된 작업·차량의 모든 적법 순서를 열거하여 SCF와 키트 선택이 얼마나 손해를 만드는지 측정한다. 아래 8절의 regret는 하한과의 차이(최적성 격차 상계)와 정확한 최적 행동 대비 후회를 구분한다. 일반 ATO의 점근 최적성 자체가 24,780틱의 물류판에서 성립한다는 근거: not found.

### 2.3 2024년 확률적 리드타임: 주변 분포가 정확해도 합류는 틀릴 수 있다

Alp Muharremoglu, Nan Yang, Xin Geng (2024), “Single-Product Assemble-to-Order Systems with Exogenous Lead Times,” Operations Research 72(3), 916–939. https://doi.org/10.1287/opre.2009.0365 .

논문은 단일제품 ATO, 부품 base-stock 제어, 유한 지지집합을 갖는 확률 수요·리드타임에서 서로 상관된 n개 확률변수의 최소값 분포를 평가하는 어려움을 다룬다. 최종 제품 수요가 부품 발주량에 공통 영향을 주므로 상관이 생긴다. 독립·동일분포 리드타임과 순차 리드타임이라는 특수 경우를 먼저 분석한다(T/L, 공개 초록). 실제 운송 경로·하역 공통 원인에 대한 추정 파라미터나 우리 정책 비교는 not found.

중요한 전이점: 동일 시점에 모든 부품이 들어와야 하는 사건의 확률을 개별 서비스 수준의 평균이나 단순 곱으로 대체해서는 안 된다. (3절의 공동 도착 검정 참조.) 외생 리드타임을 전제로 한 이 연구와 달리 TAKT의 리드타임은 운송 선택·도크 경합의 결과일 수 있으므로 고정분포를 전 배차 정책에 무비판적으로 적용해서도 안 된다.

### 2.4 2026년 다단계 조달: 장기 계약과 단기 선택은 다른 시간척도

Huiyuan Pang, Lu Zhen, Shuaian Wang, Gilbert Laporte (2026), “Procurement scheduling for Assemble-to-Order systems,” European Journal of Operational Research 334(2), 604–620, 2026-10-16 호. https://doi.org/10.1016/j.ejor.2026.01.043 ; 공개 초록 https://www.sciencedirect.com/science/article/abs/pii/S0377221726000858 .

다품종 BOM, 공급자별 가격·리드타임, 수요 불확실성, 기간별 조달·재고·조립·계약을 공동 최적화하는 다단계 확률모형과 Benders 분해를 제안했다. 공개 초록에 따르면 대규모 사례에서 1시간 제한의 Gurobi 최고 발견해보다 목적값 13.7% 개선, 시나리오 축소는 비교 방법보다 해의 품질 최대 15.4% 개선 및 계산 3.5배 가속을 보고한다(E/L). 각 결과의 상세 분모·인스턴스·시드·실제 계약 원자료 및 코드: not found. 특히 개선값은 같은 종류의 최적화 해 비교이지 라인 정지 감소율이 아니며, 1시간 최적화 결과가 실시간 배차에 실행 가능함을 뜻하지 않는다.

이식: 수요·도착을 여러 시나리오로 보고, 느리지만 싼 정상 운송과 빠르지만 희소한 예외 운송의 가치를 구분한다. 트럭 수 변경/공급처 계약 같은 장기 결정을 고정한 채 운영 정책을 먼저 비교하며, 구조·용량 변경은 후속 실험으로 분리한다.

## 3. (b) 통계와 확률 제어: 전체 키트의 도착 확률과 위험

### 3.1 교집합 확률로 평가

배치 j가 재료상 준비되어야 할 시각 \(e_j\)가 알려져 있고, 각 품목의 요구량이 그 배치에 확보되는 사건을 \(E_{ji}=\{T_{ji}\le e_j\}\)로 둔다. 여기서는 1.2절의 계속 확보되는 단일배치 가정을 적용한다. \(m=|M_j|\)이다.

$$
p_j(a)=P(\cap_{i\in M_j}E_{ji}\mid\mathcal F_t,a)
=P(T_j^a\le e_j\mid\mathcal F_t).
$$

개별 확률 \(p_i=P(E_{ji}\mid\mathcal F_t,a)\)만 알 때, 여사건 합집합 상계와 교집합 포함관계로부터 다음의 수학적 경계가 성립한다(D, 자체 유도).

$$
\max(0,\sum_i p_i-(m-1))\le p_j(a)\le\min_i p_i.
$$

조건부 독립을 추가로 가정할 때에만 \(p_j=\prod_i p_i\)이다. 실측 상관 자료가 없는 경우 독립 가정 대신 경계를 먼저 보이거나 공통 원인 시나리오를 구성한다. 확률적 ATO에서 상관된 최소값 평가가 필요한 배경은 Muharremoglu, Yang & Geng (2024) https://doi.org/10.1287/opre.2009.0365 . 위 경계는 그 논문의 추정 결과가 아니라 확률 공리의 직접 귀결이다.

합성 예시(D, 현장 수치 아님):

| 두 부품의 도착 사건 | 행동 A | 행동 B |
|---|---:|---:|
| 둘 다 제때 | 0.80 | 0.85 |
| A품목만 제때 | 0.10 | 0 |
| B품목만 제때 | 0.10 | 0 |
| 둘 다 늦음 | 0 | 0.15 |
| 각 품목의 주변 정시확률 | 각각 0.90 | 각각 0.85 |
| 독립이라고 오인한 전체 정시확률 | 0.81 | 0.7225 |
| 실제 공동 정시확률 | 0.80 | 0.85 |

동일한 운송비·정지 손실·행동 적법성, 마감 전 모두 들어올 때만 보상이 있는 경우, 개별 정시확률이나 독립 곱을 쓰면 A가 우선하지만 공동 분포를 쓰면 B가 우선한다. 예는 상관만으로 순위가 바뀔 수 있다는 반례이지 양의 상관이 항상 유리하다는 주장이 아니다. 공동 지연이 장기화되거나 동일 트럭의 늦은 도착으로 많은 작업이 동시에 차단되면 분산·꼬리 손실은 오히려 커질 수 있다. 실제 정지시간의 분포를 별도로 계산해야 한다.

### 3.2 확률적 장벽 지연의 비용

일정 구간 내 대기 길이를 다음처럼 정의한다(D).

$$
D_j^a=\min([T_j^a-e_j]^+,[t+W-e_j]^+),\qquad [x]^+=\max(0,x).
$$

이는 해당 배치의 재료 준비 지연 상한 절단값이다. 실제 공장 정지와 일치하려면 설비가 준비되어 있고 그 시각에 수요가 존재하며 다른 작업·정지 원인과 중복되지 않아야 한다. 다품종에서 이 값을 모두 더하면 동일 공장-틱을 여러 번 세기 때문에, 후보 선별 지표로만 사용한다. 최종 판정의 \(S_p\)는 실제 엔진의 재료 부족 정지 이벤트로 한 번씩 적분한다.

확률 시나리오 \(\omega=1,\ldots,M\)에서 가중치 \(w_\omega\ge0,\sum w_\omega=1\)라면

$$
\hat p_j(a)=\sum_\omega w_\omega \mathbf 1\{T_j^{a,\omega}\le e_j\},\quad
\widehat E[D_j^a]=\sum_\omega w_\omega D_j^{a,\omega}.
$$

동일한 공동 시나리오를 후보에 공통 사용한다. 후보 변경으로 트럭·도크 상태가 바뀌면 같은 외생 경로 안에서 내생 도착시각을 재계산한다.

위험을 명시적으로 관리하려면 정지 비용 확률변수 \(Z\)에 대해 다음과 같은 꼬리 목적을 보조로 둘 수 있다(D 적용; 기본 CVaR 최적화 출처 Rockafellar & Uryasev (2000), Journal of Risk 2(3), 21–41, https://doi.org/10.21314/JOR.2000.038).

$$
{\rm CVaR}_\alpha(Z)=\min_{\eta\in\mathbb R}\left\{\eta+\frac{1}{1-\alpha}E[(Z-\eta)^+]\right\},\quad 0<\alpha<1.
$$

\(\eta,Z\)는 비용단위, \(\alpha\)는 무차원 분위수 수준이다. 평균 개선에 비해 최악의 일부 시드에서 특정 공장이 지나치게 손해를 보는지 확인하는 보조 지표다. 이 프로젝트의 정지 손실에 맞는 \(\alpha\), 위험 가중치, 공동 ETA 분포 및 정확한 시나리오 수: not found. 실제 정책 적용 이전에 개발 시드와 기존 판정 계약으로 확정한다.

### 3.3 교정 평가: 개별 ETA RMSE와 공동 준비도 확률을 분리

시점과 배치별로 \(\hat p_j\)와 실현 준비완료 라벨 \(y_j\in\{0,1\}\)을 기록하고, 같은 정의의 평가 코호트에서 다음 제곱오차를 계산한다.

$$
BS_{\rm kit}=\frac1N\sum_{j=1}^N(\hat p_j-y_j)^2.
$$

단위 없음, 분모 N은 평가 가능한 배치-예측 쌍 수다. 이 식의 기본 출처: Glenn W. Brier (1950), “Verification of Forecasts Expressed in Terms of Probability,” Monthly Weather Review 78(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2 . 공동 준비 사건에 적용하는 것은 D이다.

분모가 실제 마감시각 이전에 관측될 수 있는 코호트인지, 반복 예측으로 같은 배치가 여러 번 포함되었는지 기록한다. 실현 라벨은 선택한 행동 아래서 관측되므로 다른 행동의 라벨을 관측한 것으로 간주하지 않는다. 반사실적 라벨은 독립적으로 분기 재생한 모형값으로 구분한다. 키트 확률의 개선, 운송 선택의 regret 개선, 실제 정책의 정지 감소를 별도 평가한다. 자료가 충분하지 않으면 복잡한 copula/확률망을 채택하지 않는다.

## 4. (b) 가장 가까운 이웃: 데이터센터 coflow와 온라인 조합 스케줄링

### 4.1 완료 단위의 변경

데이터 병렬 처리에서는 여러 flow가 공동으로 한 작업의 전송 단계를 완성한다. coflow는 이 묶음을 단위로 하는 네트워크 추상화다. 특히 마지막 필수 flow의 완료가 다음 계산 단계를 좌우한다. 다음 문헌 원문에서 확인했다.

- Akshay Jajoo, Y. Charlie Hu, Xiaojun Lin (2022), “A Case for Sampling-Based Learning Techniques in Coflow Scheduling,” IEEE/ACM Transactions on Networking 30(4), 1494–1508. https://doi.org/10.1109/TNET.2021.3138923 ; 저자 원문 https://arxiv.org/abs/2108.11255 .
- Francesco De Pellegrini, Vaibhav Kumar Gupta, Rachid El Azouzi, Serigne Gueye, Cedric Richier, Jeremie Leguay (2024), “Fair Coflow Scheduling via Controlled Slowdown,” IEEE Transactions on Parallel and Distributed Systems 35(12), 2347–2360. https://ieeexplore.ieee.org/document/10640278/ ; 저자기관 원문 https://orbilu.uni.lu/bitstream/10993/53131/1/IEEE%20TPDS.pdf .

공동 완료시간의 일반 정의(원문의 개념을 기호로 재정리):

$$
CCT_j=\max_{f\in F_j}C_f-r_j,
$$

\(F_j\)는 공동 작업의 flow 집합, \(C_f\)는 개별 전송 완료 시각, \(r_j\)는 공동 작업의 기준 도착 시각, 단위는 시간이다. 개별 flow의 완료시간 합과 다르다. 대응되는 자동차 배치는 부분 부품 도착을 성과로 기록하더라도, 작업의 모든 부품이 준비되어야 생산을 재개한다.

일부 인접 분야에서 SCF라는 약어는 Shortest-Coflow-First라는 뜻이다. 본 프로젝트의 Shortest-Cover-First와는 정반대로 집계 단위가 다르다. 문서·코드에서 혼용하지 않기 위해 이하 coflow 정책은 CF-short로 부른다.

### 4.2 병목 자원으로 정의한 남은 공동 작업량

Coflow에서 여러 포트가 각각 용량을 갖는 경우의 직관을 우리 후보 계획에 이식하면, 해당 배치에 아직 필요한 운송 및 상류 작업을 완료하기 위한 자원별 최소 필수 작업량을 구할 수 있다.

$$
L_j^{\rm lb}=\max\left\{\ell_j^{\rm chain},\max_{r\in\mathcal R}\frac{w_{jr}}{u_r}\right\}.
$$

\(w_{jr}\): 배치 j의 완성에 필요한 자원 r의 작업량(예: 차량-tick, 도크-tick), \(u_r\): r이 해당 기간에 동시에 제공할 수 있는 단위 시간당 작업량(예: 사용 가능한 동일 자원 대수), \(\ell_j^{\rm chain}\): 선행 제약 경로의 최단 지속시간(tick), \(L_j^{\rm lb}\): tick. 수식은 필수 작업과 일정한 최대 용량이라는 명시된 가정에서의 자체 하한(D)이다. 대체 경로가 있다면 모든 가능한 계획에 대해 성립하는 최소 작업량을 사용해야 하며, 서로 겹칠 수 있는 자원을 합산해서는 안 된다. 이미 다른 작업이 점유한 실제 잔여 용량을 사용하는 경우 비교 시점과 다른 예약을 고정해야 한다. 시간변동 용량은 누적 가용 작업량으로 바꾼다.

이 하한은 트럭의 이동 경로, 빈차 이동, 도크 대기, 운전시간 위반을 무시한 최단 추정일 수 있다. 따라서 실현 가능한 ETA로 표시하지 않는다. 원 coflow의 shortest-effective-bottleneck 개념과 Philae의 그룹 경합 추정이 참고 근거다. https://arxiv.org/abs/2108.11255 ; 공식 비교 코드 https://github.com/coflow/coflowsim .

새 후보 점수의 진단용 정의:

$$
s_j^{\rm group}=e_j-t-\widehat L_j,\qquad
a^{\rm group}=\arg\min_{a\in\mathcal A(s)}\min_{j\in{\cal J}(a)}s_j^{\rm group}.
$$

\(\widehat L_j\)는 실제 후보의 예상 완료 계획으로부터 계산한 남은 tick; \({\cal J}(a)\)는 행동 a가 영향을 주는 작업 집합이다. 이 값이 작다고 해서 행동 a가 실제로 장벽을 앞당기는 것은 아니다. 점수는 경보/후보 생성용이고, 최종 선택은 아래 한계 효과를 계산한다.

$$
G_j(a)=E\left[D_j^{\rm ref}-D_j^a\mid\mathcal F_t\right].
$$

\(G_j\)는 tick. 여러 j의 중복 손실을 더하지 않도록 실제 공장 정지 원장으로 연결한다. 도착 시간이 고정된 단일 배치에서 어떤 부품의 도착만 \(\delta\)만큼 앞당겼을 때 다른 부품이 여전히 마지막이면 \(G_j=0\)일 수 있다. 이때 부품 자체의 커버리지가 낮더라도 개별 단기 한계 가치가 0이라는 사실을 확인한다. 반대로 현재 비병목이어도 다음 배송이 늦어질 예정이면 선제 공급의 가치가 있다. 마지막 부품만 일률적으로 운송하는 규칙을 만들지 않는다.

### 4.3 2022 Philae: 관측 부족과 추정 비용

Philae는 공동 작업에 속하는 일부 flow를 먼저 관측하여 작업 크기를 추정하고, 공동 작업 간 경합까지 고려한 CF-short를 적용한다. Azure 시험 환경 및 공개된 Facebook 클러스터 trace에서 Aalo 대비 CCT 개선 배수를 보고했다(E). 150노드 평균 1.50배/P90 8.00배, 900노드 평균 2.72배/P90 9.78배. 논문의 개선 배수 표현을 그대로 기록하며 백분율 또는 자동차 정지 비용으로 환산하지 않는다. https://doi.org/10.1109/TNET.2021.3138923 ; https://arxiv.org/abs/2108.11255 .

전이점은 일부 저비용 관측·근사 계산을 이용하여 공동 작업을 평가하고 유망한 후보에 한해 비싼 시뮬레이션을 실행하는 것이다. 비트 전송을 샘플링하듯 실제 부품 일부를 무조건 먼저 보내는 것이 아니다. 트럭 운송 자체가 희소 행동이므로 탐색을 실제 배송으로 실행할 때는 비용이 발생한다. 정책 후보 선별의 표본 크기·실시간 계산 한계는 내부 측정 전 not found.

### 4.4 2024 CoFair: 평균을 줄여도 한 공장이 계속 밀릴 수 있다

CoFair는 고립 실행에 비한 slowdown을 제한하면서 평균 CCT를 최소화하는 문제를 다룬다. 저자는 해당 coflow 모형의 다항시간 스케줄러 및 평균 CCT에 관한 4-근사 결과를 보고한다(T). 이론적 근사 배수는 실험에서의 4배 개선이라는 뜻이 아니다. 출처 https://ieeexplore.ieee.org/document/10640278/ ; https://orbilu.uni.lu/bitstream/10993/53131/1/IEEE%20TPDS.pdf .

다음은 TAKT용 고립 대비 추가 지연 진단(D):

$$
SD_j^\pi=\frac{\max(0,T_j^\pi-r_j)}{T_j^{\rm isolated}-r_j}
$$

분모는 동일 시점·재고·선행 생산·적법 운송 조건을 유지하되 다른 작업의 희소 운송 경합만 제거했을 때의 소요시간(tick)이다. 양수이고 관측 가능한 사례만 비율을 계산한다. 분모가 0 또는 기간 검열이면 비율 대신 절대 추가 지연을 기록한다. 원문의 공정성 정리나 배수를 이 정의의 보증으로 가져오지는 않는다.

공장별 \(S_p\), 최장 연속 정지, 최장 미처리 작업의 age, 정지시간 P90, 현재보다 새로 생긴 blocked order를 동시 보고한다. 평균 최소화가 일부 공장을 영구적으로 뒤로 미루는지 검증하고, 이미 존재하는 판정 계약의 제약이 있으면 먼저 적용한다. 임의의 slowdown 임계값을 외부 논문으로부터 선정하지 않는다.

### 4.5 2023–2026 최근 진전과 주의: 완전성 완화 vs 피드백

2023년에 정식 게재된 “Meeting Coflow Deadlines in Data Center Networks With Policy-Based Selective Completion,” IEEE/ACM Transactions on Networking 31(1), 178–191, DOI는 이 조사에서 not found, 공개 원문 초록: https://ieeexplore.ieee.org/abstract/document/9826834 . 논문은 일부 입력 손실을 허용하는 데이터 처리에서 완료율과 마감의 교환관계를 연구한다(L). 저자 정보는 해당 접근 결과에서 확인되지 않아 not found. **일부 데이터 입력을 포기할 수 있다는 전제는 필수 BOM 자재에 적용 금지**다. 실제로 대체 부품·품질 승인된 공정 경로가 있는 경우에만 별도 선택 제약으로 모델링한다.

Jifang Rong, Xuchong Liu, Fengjuan Zhang, Qiangying Xiao, Ying Liu, Wei Shi (2026), “AdaCoflow: Adaptive coflow scheduling for datacenter networks with uncertainty,” Computer Networks, article 112526. https://doi.org/10.1016/j.comnet.2026.112526 ; https://www.sciencedirect.com/science/article/pii/S1389128626005384 . 공개 초록은 잔여 작업 추정, 하류 압력 기반 우선순위, 계층별 자원 배분을 온라인 피드백으로 결합하고 특정 추정 조건에서 오차 소멸을 증명했다고 설명한다(T/L). 실제 수치·코드·원자료는 not found. 이식할 것은 새 입고/차량 변화에 따라 우선순위를 다시 계산하는 방식이다. 모든 30초마다 전역 최적화를 반드시 수행해야 한다는 결론은 아니다. 기존 합법 결정 이벤트와 계산 예산을 유지하고 이벤트 기반 갱신 주기를 실험한다.

## 5. (b) 대기열·매칭 이론: 조합을 만들되 즉시 서비스가 무조건 최선은 아니다

### 5.1 양자 스위치의 Max-Weight

Martin Zubeldia, Prakirt R. Jhunjhunwala, Siva Theja Maguluri (2026, online 2025), “Matching Queues with Abandonments in Quantum Switches: Stability and Throughput Analysis,” Operations Research 74(1), 339–355. https://doi.org/10.1287/opre.2023.0032 ; 저자 원문 https://arxiv.org/abs/2209.12324 .

두 요청 유형과 세 qubit 유형의 W 형태 네트워크에서 요청과 자원을 함께 매칭해야 하고, 일부 자원은 시간에 따라 소멸한다. 저자는 명시된 모형에서 Max-Weight 정책의 처리율 최적성을 증명하며, 시스템이 안정해도 가장 긴 요청 큐가 한동안 더 커지는 반직관적 사례를 보인다(T). 프리프린트의 3.3절 제2정리는 수요 유입률이 정의된 안정 영역 안에 있을 때의 양의 재귀성을 다룬다. 이는 유한기간의 작업 납기 또는 총비용 최소화 정리가 아니다.

TAKT에서 비교할 변형(D):

$$
a^{MW}(s)=\arg\max_{a\in\mathcal A(s)}
\sum_j \lambda_j(s)\widehat{\Delta n_j}(s,a).
$$

\(\widehat{\Delta n_j}\)는 동일 예측창의 기준 행동 대비 추가로 시작/완료 가능한 해당 작업 유형의 배치 수, \(\lambda_j\)는 지연 나이 또는 백로그 비용으로 사전 지정한 가중치(비용/배치이면 점수는 비용)이다. 오래된 주문에 더 큰 가중치를 주는 실험은 할 수 있지만, 특정 가중치 함수가 우리 판의 최적성을 보장한다는 근거는 not found. 가중치가 무제한으로 커져 불법 배송을 선택해서는 안 된다. 차량·운전 규칙은 항상 hard constraint다.

장점: 이미 준비된 배치만 무한히 선택하는 키트 우선의 starvation을 줄일 수 있는 후보. 실패 가능성: 늙은 주문을 살리기 위해 막대한 운송자원을 써서 다수의 긴급 작업을 잃을 수 있다. 같은 시드에 대해 단일 결품·복수 결품·오래 대기한 작업·미래 결품 유형을 분리한다.

### 5.2 합승과 배송의 온라인 하이퍼그래프 매칭

Marco Pavone, Amin Saberi, Maximilian Schiffer, Matt Wu Tsao (2022), “Technical Note—Online Hypergraph Matching with Delays,” Operations Research 70(4), 2194–2212. https://doi.org/10.1287/opre.2022.2277 ; 저자 프리프린트 https://arxiv.org/abs/2009.12022 .

작업이 순차적으로 공개되고 정해진 대기 기한 뒤 외부 선택지로 빠지며, 여러 꼭짓점을 하나의 하이퍼엣지로 묶어야 보상이 생기는 문제다. 저자 원문의 경쟁비율을 정확히 구분하면, 효용 최대화에서 최대 묶음 크기 \(k\ge3\)인 모형의 최적 경쟁비율은 \(1/d\)(d는 대기 가능한 이산 기간 수); 비용 최소화에서 \(k=2\)일 때 결정론적 최적 경쟁비율 \(3/2\); 더 큰 k에서는 특정 단조 비용 구조에서 무작위 배칭의 경쟁비율 \((2-1/d)\log k\)이다(T, 저자 프리프린트). 이는 자동차 운송 정지비용의 범위가 아니라 그 문제의 알고리즘 최악경우 정리다.

추가로 Thorben Tröbst, Rajan Udwani (2024), “Almost tight bounds for online hypergraph matching,” Operations Research Letters 55, 107143. https://doi.org/10.1016/j.orl.2024.107143 . 적대적 순서로 크기 k의 하이퍼엣지가 들어오는 문제에서 탐욕법의 경쟁비율 \(1/k\), 무작위 알고리즘의 상한 \((2+o(1))/k\)를 다룬다(T/L). 동일한 온라인 문제도 정보 공개 방식과 목적함수가 바뀌면 보증이 달라진다는 근거다.

차량 운송의 현실 대응은 단일 작업에 필요한 여러 후보 배송을 하나의 논리적 조합으로 표시하는 것이다. 두 배송이 서로 독립적으로 합법이더라도 동시에 선택하면 같은 차량·출고재고·도크를 사용할 수 있으므로 조합 수준에서도 적법성을 점검한다. 예측창 안에서 계획 A와 B의 AND 관계는 다음 이진 보조변수로 표현할 수 있다(D).

$$
y_j\le x_a\quad(a\in R_j),\qquad
y_j\ge\sum_{a\in R_j}x_a-|R_j|+1,\qquad x_a,y_j\in\{0,1\}.
$$

\(R_j\)는 배치 j를 준비시키는 한 가지 충분한 운송 조합이다. 여러 대체 조합이 있으면 각각의 보조변수와 OR 조건을 별도로 구성한다. \(x_a=1\)은 행동 선택, \(y_j=1\)은 지정 조합이 전부 선택됨을 뜻한다. 시간, 수량, 배송 성공, 순서, 도크 제약은 이 식만으로 충족되지 않으므로 별도 반영한다. 다음 적법 계획까지의 대기 \(d\)를 외부 논문의 승객 이탈 기한으로 대체하지 않는다.

## 6. (b) 다른 산업의 관측 사례 및 경제 생산망

### 6.1 건설: Last Planner의 작업 준비와 이행 분리

Glenn Ballard & Iris D. Tommelein (2021), “2020 Current Process Benchmark for the Last Planner System of Project Planning and Control,” 공개 저자기관 자료 https://escholarship.org/uc/item/5t90q8q9 ; Lean Construction Journal 공개본 https://leanconstruction.org/wp-content/uploads/2022/08/LCJ_21_001.pdf .

Last Planner에서 SHOULD(해야 할 작업), CAN(제약을 해소해 실행 가능한 작업), WILL(실행하기로 약속한 작업), DID(실제로 완료한 작업)의 구분을 사용한다(P). 저자 자료는 PPC가 100%이고 생산성이 좋아도 프로젝트가 전체 일정에 뒤처질 수 있다는 문제를 지적한다. 제약 해소의 시점과 순서·속도가 전체 목표에 중요하다. 이를 그대로 TAKT의 지표로 바꾸지 않고, 다음 세 지표를 명시적으로 구분한다.

$$
ReadyRate(t)=\frac{\#\{\text{알려진 대상 배치 중 재료·선행 제약 해소}\}}{\#\{\text{알려진 대상 배치}\}},
$$

$$
MaterialReadyByNeed=\frac{\sum_j\mathbf 1\{T_j\le e_j\}}{\#\{j:e_j\text{가 평가 구간 안}\}},\quad
PPC=\frac{\#\{\text{약속한 작업 중 기간 내 완료}\}}{\#\{\text{약속한 작업}\}}.
$$

앞의 두 지표는 D, PPC의 개념은 P. 분모가 0이면 NA이며, 배치 목록은 외생 작업 계획으로 고정하거나 발표 시점이 동일한 코호트를 쓴다. 계획의 목표일을 바꾸어 준비율을 올리는 행동과 실제 재료를 적시에 공급하는 행동을 구별한다.

Anjali Sharma & Jyoti Trivedi (2021), “Application of Information Theory in Last Planner System for Work Plan Reliability,” 29th IGLC, 727–735(공식 등록). https://doi.org/10.24928/2021/0147 ; https://www.iglc.net/papers/details/1916 . 제약 범주를 분석해 TA(Task Anticipated), TMR(Task Made Ready), PPC에 영향을 미치는 요인을 구분하고 작업계획 신뢰도 지표를 최대 18% 개선할 가능성을 보고했다(E/L). 본문 표를 독립 확인하지 못했으므로 18%의 지표별 분모·인과효과·비교군은 not found. 실제 자동차 정지 감소로 전이 불가.

TAKT에서는 재료가 준비되지 않은 배치에 대해 아래와 같이 상태를 분해하여 어디에서 가치가 막히는지 계측한다: SHOULD=알려진 수요, MATERIAL_CAN=부품 모두 준비, CAN=기타 생산 제약까지 해소, DID=실제 시작/완료. 재료가 완비된 뒤 라인이 설비 고장으로 멈추는 경우를 배송정책 실패로 잘못 채점하지 않는다. 단, 기존 정지 장부를 변경하지 않고 진단용 원인을 추가한다.

### 6.2 의료: 수술 도구 준비의 실측 결품·지연

Peter F. Nichol, Mark J. Saari, Natalia Navas 외 (2024), “Observed rates of surgical instrument errors point to visualization tasks as being a critically vulnerable point in sterile processing and a significant cause of lost chargeable OR minutes,” BMC Surgery 24, article 110. https://doi.org/10.1186/s12893-024-02407-1 ; https://link.springer.com/article/10.1186/s12893-024-02407-1 .

2021년 여름 7주간 소아 수술실 7곳을 24명의 훈련된 관찰자가 조사했다. 관측 오류는 236건, 영향을 받은 수술은 147건. 누락·추가·잘못된 도구를 묶은 Missing+ 범주가 160건이므로 160/236=약 67.8%이다(자체 환산; 단순 누락률과 다름). 지연 여부를 기록한 103건의 사례에서 입원·외래 모두 절반 초과에 지연이 있었고, 저자는 평균 지연 10.16분/사례 및 연간 lost charges 추정 범위 6,751,058.06–9,421,590.11 USD를 보고했다(E). 출판사 본문 접근 확인. 이 비용은 청구 가능 시간에 대한 추정 손실로, 기업의 직접 제조원가나 인과적으로 검증된 정책 절감액이 아니다.

30초 틱을 적용한 단순 단위 환산은 10.16분=20.32틱이다. 단, 의료 환경의 대체 도구·일회성 준비·재사용·안전 제약이 자동차 BOM과 다르므로 이 값을 트럭 지연의 기본 파라미터로 사용하지 않는다. 직접 전이할 수 있는 것은 (a) 주문된 도구와 실제 사용할 수 있는 도구를 구분하고, (b) 결품 오류와 실제 작업 지연을 사건으로 연결하고, (c) 지연 여부가 미기록된 사례를 별도로 처리하는 것이다. 데이터는 저자에게 합리적 요청을 통해 제공될 수 있다고 명시되어 있으며 공개 다운로드 원시자료는 not found. https://link.springer.com/article/10.1186/s12893-024-02407-1#Sec13 (데이터 가용성은 위 본문에서 확인; 앵커가 변동되면 본문 Data availability 항목 참조).

### 6.3 경제학의 생산망: 상류 배송의 가치는 최종 산출에서 나타날 수 있다

Anton Pichler, Marco Pangallo, R. Maria del Rio-Chanona, François Lafond, J. Doyne Farmer (2022), “Forecasting the propagation of pandemic shocks with a dynamic input-output model,” Journal of Economic Dynamics and Control 144, 104527. https://doi.org/10.1016/j.jedc.2022.104527 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9472492 ; 기관 기록 https://ora.ox.ac.uk/objects/uuid%3A59a72f13-9570-46e0-aab8-9f84553041c4 .

팬데믹 공급·수요 충격을 영국 산업별로 분석하는 동적 비균형 투입산출 모형에서 재고와 산업별 필수 투입의 구분을 사용했고, 생산함수의 선택과 재고 수준이 충격 전파를 크게 좌우한다고 보고했다(E). 공개 초록 및 기관 자료, 재현 코드·데이터 등록 기록 확인. 논문은 산업 평균 단위의 경제모형이고 실제 개별 주문·트럭을 표현하지 않으므로 30초 시뮬레이션의 절대 정지시간에는 전이할 수 없다.

필수 투입만을 표현한 단순 Leontief형 대응식(D):

$$
Y_p(t)\le\min\left\{Cap_p(t),D_p(t),\min_{i\in C_p}\frac{I_{pi}(t)}{a_{pi}}\right\}.
$$

\(Y_p\): 구간 내 생산량(개 또는 배치), \(Cap_p,D_p\): 해당 구간 생산능력과 수요량(동일 단위), \(C_p\): 실제로 대체 불가능한 필수 투입 집합, \(a_{pi}\): 생산 단위당 i 요구량, \(I_{pi}\): 재고량. 여기서 단위 일관성 및 생산 구간을 맞춰야 한다. 이 식은 기존 BOM 최소값의 생산망 확장으로 특정 논문의 전체 방정식은 아니다. 실물 산업 연구에서는 모든 투입이 단기적으로 절대 필수라는 가정도 부정확할 수 있으나, TAKT에서 BOM에 정의한 필수 자재를 완화해서는 안 된다.

추가 연구: Anton Pichler & J. Doyne Farmer (2022; online 2021), “Simultaneous supply and demand constraints in input–output networks: the case of Covid-19 in Germany, Italy, and Spain,” Economic Systems Research 34(3), 273–293. https://doi.org/10.1080/09535314.2021.1926934 . 공급 부족시의 배급(rationing) 규칙에 따라 충격 전파가 달라지고, 입력 병목이 중요한 역할을 한다는 연구다(T/E, 공개 초록 및 저자 원문 검색 결과). 배급 규칙을 자동차 배차의 절감률로 바꾸지 않는다.

전이: 예를 들어 상류 공장 p에 원재료 i를 배송해도 p가 생산을 하지 못하거나 생산 후 부품의 최종 하류 배송이 제때 되지 않으면 하류 정지 예방량은 0일 수 있다. 반대로 현재 하류 커버리지가 충분해도 장기 리드타임 때문에 상류 투입을 지금 시작해야 한다. 근사 의존 그래프에서 upstream input → 생산 완료 → 후속 운송 → 최종 배치 시작 순의 최소 시간경계를 계산하고, 짧은 예측창의 말단상태 가치를 진단한다. 고정 BOM에서는 실제 공정 그래프를 사용하며 거시경제의 산업 승수나 input-output 금액 계수를 차량 배차 가치로 직접 사용하지 않는다.

## 7. (b) 제어·머신러닝의 최근 진전: 순위를 맞추는 학습보다 결정을 맞추는 학습

### 7.1 시나리오 경제 MPC

Hongyu Qian, Haifeng Guo, Baiqing Sun, Ye Wang (2022), “Integrated inventory and transportation management with stochastic demands: A scenario-based economic model predictive control approach,” Expert Systems with Applications 202, 117156. https://doi.org/10.1016/j.eswa.2022.117156 .

다단계 공급망에서 수요 불확실성을 시나리오로 표현하고, 재고와 운송 운영을 경제 목적에서 공동 최적화하며 특정 설계조건에서 위험 확률을 관리하는 방법을 제시했다(L). 실제 모델의 모든 제약·세부 수치·코드는 접근 제한으로 not found. 이는 제어의 설계 개념 근거이며 직접적인 SCF/키트 정지 비교는 아니다.

TAKT용 재ceding-horizon 제어(D):

$$
\min_{\pi_{t:t+W-1}} \sum_{\omega}w_\omega\left[
\sum_{u=t}^{t+W-1}c(s_u^\omega,a_u^\omega)+V_f(s_{t+W}^\omega)
\right].
$$

$$
s_{u+1}^\omega=f_{\rm DES}(s_u^\omega,a_u^\omega,\xi_u^\omega),\qquad
a_u^\omega\in \mathcal A(s_u^\omega).
$$

\(f_{\rm DES}\)는 현재 상태에서 다음 틱/이벤트까지의 실제 엔진 상태변화, \(\xi\)는 외생 불확실성, \(c\)는 증분 원장 비용(비용단위), \(V_f\)는 구간 끝에 남은 부족·미처리 주문·예약 및 상류 준비의 추정 비용(비용단위)이다. 모든 시나리오에서 같은 정보이력에 같은 행동이 적용되는 non-anticipativity를 강제한다. 첫 행동만 실제 실행하고 다음 기존 배차 이벤트에서 재계획한다.

말단 \(V_f=0\)이면 장기 상류 준비를 창 밖으로 밀어 무가치하게 평가할 수 있다. 너무 큰 \(V_f\)는 아직 필요하지 않은 재고를 쌓을 수 있다. 유한기간 최종 평가의 종료시점과 온라인 예측창 끝을 구분하며, 말단항은 기존 장부와 중복 합산하지 않는다. 비교는 동일 창과 계산 예산으로 하며, 더 큰 계산량에서 얻은 우월성을 점수의 개선으로 오인하지 않는다. 적정 예측창, 행동 후보 수, 시간제한, 말단 계수는 not found; 개발판에서 계측한다.

### 7.2 Smart Predict then Optimize (SPO) 및 2024 PyEPO

Adam N. Elmachtoub & Paul Grigas (2022; online 2021), “Smart ‘Predict, then Optimize’,” Management Science 68(1), 9–26. https://doi.org/10.1287/mnsc.2020.3922 ; 저자 원문 https://arxiv.org/abs/1710.08005 .

예측 \(\hat c\)로 최적화한 결정의 실제 비용을 평가하는 접근이다. 원 논문은 SPO 손실과 convex surrogate SPO+를 제시하고, 명시된 조건 아래 통계적 일관성을 분석한다(T). 기호를 바꾸지 않고 핵심 정의를 재정리하면:

$$
w^*(c)\in\arg\min_{w\in S} c^\top w,\quad z^*(c)=\min_{w\in S}c^\top w.
$$

$$
\ell_{\rm SPO}(\hat c,c)=\max_{w\in W^*(\hat c)}c^\top w-z^*(c).
$$

$$
\ell_{\rm SPO+}(\hat c,c)=\max_{w\in S}(c-2\hat c)^\top w+2\hat c^\top w^*(c)-z^*(c).
$$

\(S\)는 고정 가능집합, \(W^*(\hat c)\)는 예측 목적계수 아래 최적해 집합, \(w\)는 결정벡터, \(c,\hat c\)는 실제·예측 목적계수 벡터이다. 내적과 손실의 단위는 목적함수 비용단위이다. 최악의 동률 처리 대신 고정된 tie-break 선택을 기록하는 변형도 본 프로젝트 실험에 사용할 수 있지만 원래 정의와 구분한다. 저자 원문 3절의 Definition 3.5 등: https://arxiv.org/abs/1710.08005 .

Bo Tang & Elias B. Khalil (2024), “PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming,” Mathematical Programming Computation 16, 297–335. https://doi.org/10.1007/s12532-024-00255-x ; 공식 코드 https://github.com/khalil-research/PyEPO . 선형 목적계수 예측과 고정 가능집합의 LP/MIP에 여러 학습 손실·solver를 제공한다(P). 저장소는 논문 재현용 MPC 브랜치를 별도 제공한다. 현 저장소 MIT 라이선스 표기, solver 의존 라이선스는 별도다. https://khalil-research.github.io/PyEPO/content/install.html .

TAKT에서 그대로 사용하기 어렵다는 조건: 트럭 위치와 시간에 따라 \(\mathcal A(s)\) 자체가 달라지고, 비용도 상호작용이 있는 DES에서 비선형으로 발생한다. 따라서 우선 고정 스냅샷마다 합법 후보 집합을 만들고 모든 후보 비용을 분기 재생으로 평가할 수 있는 소형 사례를 구성한다. 이때 후보 선택을 one-hot 벡터 \(w\)로 표현하면 \(c_a\)를 후보 a 실행 후 동일 기준 후속 정책의 비용으로 정의할 수 있다. 단, 이 값은 전체 최적 정책 가치가 아니라 지정한 후속 정책의 rollout 값이다. 그 다음에 지도학습 예측 오차와 선택 regret를 비교한다. 단순 회귀 MAE가 작아져도 실제 선택의 후회가 커질 수 있는지 확인한다. 학습 대상은 외부 산업의 개선율이 아니라 우리 합법 행동의 평가비용이다.

### 7.3 2025 DQN: 직접 조립형 재고 연구도 비판적으로 읽어야 한다

Lativa Sid Ahmed Abdellahi, Zeinebou Zoubeir, Yahya Mohamed, Ahmedou Haouba, Sidi Hmetty (2025), “Deep Reinforcement Learning for Optimal Replenishment in Stochastic Assembly Systems,” Mathematics 13(14), 2229. https://doi.org/10.3390/math13142229 ; https://www.mdpi.com/2227-7390/13/14/2229 .

단일 단계·복수 부품의 확률 수요/리드타임과 주문량 결정을 MDP 및 DQN으로 모델링했다. 공개 초록은 약 100 episode 이후 정책 안정화, 500 episode 학습에서 서비스 수준 평균 96.93%를 보고한다(E/L). 초록에는 stockout 사건이 초기 학습 대비 100%를 넘게 감소했다는 표현도 있는데, 일반적인 \((초기-이후)/초기\) 정의에서는 불가능한 수치다. 다른 분모를 사용했는지 본문 직접 확인이 제한되어 해당 감소율은 **채택 금지**, 정확한 분모·서비스 수준 정의·독립 테스트 성과·코드 not found. 96.93%를 우리 OTIF 또는 물류판 도입 기준으로 바꾸지 않는다.

DQN을 이식한다면 학습 형식의 최소 정의는 \(Q(s,a)=E[\sum_{h=0}^{T-t-1}\gamma^h r_{t+h}+\gamma^{T-t}r_T\mid s,a]\) (이산 시간, 보상 비용단위, \(\gamma\) 무차원, 종료 보상은 정의에 따라 0 또는 말단비용)이다. 그러나 우리 유한기간 누적 비용 목적과 일치하려면 할인·종료 처리를 명시해야 하고, 기존 닫힌 주문만 지각비용을 내는 장부를 그대로 학습 보상으로 삼으면 미완료 주문을 남기는 행동에 유리할 수 있다. 먼저 해석 가능한 후보 평가 및 시드짝 검증으로 구조를 확인한 뒤 학습 모델을 대체 순위기로 시험한다. 2025 논문의 행동은 주문량이지 차량 운송계획 선택이 아니다. 학습 안정화가 제품 최적성 또는 외부 판 일반화를 입증하는 것은 아니다.

## 8. (c) 정량 근거의 범위와 전이 가능성

아래 표의 수치는 각 논문의 평가 대상 안에서만 해석한다. 비교 가능한 공통 분모가 없는 수치를 평균하거나 한 범위로 통합하지 않는다. 직접 확인되지 않은 상세 실험 범위는 not found.

| 연구/연도/발표처 | 보고된 수치 또는 정리 | 조건/분모 | TAKT 전이 판정 | 출처 |
|---|---|---|---|---|
| Albrecht 2021, SN OR Forum | 평균 8.2% 비용 절감 | MTS FRFS 변형 vs 표준 FCFS, 보유+백오더 비용, 용량 경합 | MTS 반례 및 층화 근거, % 전이 금지 | https://doi.org/10.1007/s43069-021-00067-y |
| Reiman/Wan/Wang 2023, Stochastic Systems | 최장 리드타임 증가의 점근 최적성; 논문이 정한 하한과 상대 격차 수렴 | 일반 BOM, 결정론적 리드타임, 무제한 공급능력 및 장기 평균 | 하한 비교 구조만, 유한기간 정지율 보장 없음 | https://doi.org/10.1287/stsy.2022.0099 |
| Muharremoglu/Yang/Geng 2024, OR | 상관된 n개 확률변수의 최소 분포 평가 | 단일품, 확률 수요/외생 리드타임, base-stock | 공동 확률, 독립 가정의 위험. 현장 상관 범위 not found | https://doi.org/10.1287/opre.2009.0365 |
| Jajoo/Hu/Lin 2022, IEEE/ACM ToN | 150노드 평균/P90 1.50/8.00배, 900노드 2.72/9.78배 | Philae vs Aalo, Azure+Facebook trace 기반 CCT 개선 | 전체 묶음 완료 및 관측, 시간 개선 배수 전이 금지 | https://doi.org/10.1109/TNET.2021.3138923 |
| De Pellegrini 외 2024, IEEE TPDS | 평균 CCT 4-근사 | 해당 공정성 제약 coflow 모형, 이론적 근사 | 공장별 추가 지연 진단, 배수 전이 금지 | https://ieeexplore.ieee.org/document/10640278/ |
| Rong 외 2026, Computer Networks | 추정오차 소멸(명시 조건), 효과 크기 not found | 폐루프 coflow | 갱신 신선도·하류 영향 시험 | https://doi.org/10.1016/j.comnet.2026.112526 |
| Pavone 외 2022, OR | \(1/d\), \(3/2\), \((2-1/d)\log k\) | 목적·묶음 크기에 따라 다른 경쟁비율 | 조합·기한의 이론적 중요성만 | https://doi.org/10.1287/opre.2022.2277 ; https://arxiv.org/abs/2009.12022 |
| Tröbst/Udwani 2024, OR Letters | 탐욕 \(1/k\), 무작위 상한 \((2+o(1))/k\) | 적대적 온라인 k-하이퍼엣지 | 단독 탐욕의 보증 범위 점검 | https://doi.org/10.1016/j.orl.2024.107143 |
| Zubeldia 외 2026, OR | 해당 W 구조에서 처리율 최적 | 두 요청 종류, 세 자원 종류, 소멸·안정 조건 | backlog 가중 조합 후보, 정지 비용 보장 없음 | https://doi.org/10.1287/opre.2023.0032 |
| Sharma/Trivedi 2021, IGLC29 | 작업계획 신뢰도 지표 최대 18% 개선 가능성 | 건설 제약 분석; 상세 분모 not found | 준비 상태와 실현 성과 분리 | https://doi.org/10.24928/2021/0147 |
| Nichol 외 2024, BMC Surgery | 오류 236건, 영향 수술 147건, Missing+ 160건, 10.16분 평균 지연 | 소아 수술실 7곳, 여름 7주 관찰; 일부 지연 기록 103건 | 사건 정의/추적, 지연 단가와 분포 전이 금지 | https://doi.org/10.1186/s12893-024-02407-1 |
| Abdellahi 외 2025, Mathematics | 약 100 episode 안정화, 서비스 수준 96.93%, 500 episode | 단일단계 DQN; 서비스 분모/독립 평가 not found; 100% 초과 결품 감소 표현 불채택 | 실험 설계 아이디어만, 수치 신뢰 제한 | https://doi.org/10.3390/math13142229 |
| Pang 외 2026, EJOR | 목적값 13.7% 개선, 시나리오 축소 최대 15.4% 품질 개선 및 3.5배 가속 | 대규모 조달계획, 1시간 Gurobi 비교 등, 상세 분모 not found | 분해·축소 방법 시험, 실시간 속도 보장 아님 | https://doi.org/10.1016/j.ejor.2026.01.043 |

자동차 판별 실제 shortage duration, 물량별 조달 지연 상관계수, 도착 예측의 오차 분포, 작업별 대체 가능성, stop risk 감소율의 보편적 범위: **not found**. 이들은 판의 시드짝 원장과 관측 자료에서 추정해야 한다.

## 9. (d) 새 공개 자료·코드·벤치마크 및 접근 조건

기존 일반 보고서의 Stockpyl, OR-Tools, 자동차 벤치마크는 중복 표기하지 않는다. 아래는 동기화·공동 작업·학습·생산망이라는 별도 측면을 검증하는 자료다. 내려받기·실행 검증은 이번 조사에서 하지 않았으므로 실제 설치 성공이나 재현 성공을 주장하지 않는다.

| 공개 자원 | 내용과 평가 대상 | 접근/라이선스 | 사용 방법과 한계 | URL |
|---|---|---|---|---|
| CoflowSim | Java flow-level 시뮬레이터. 개별 flow 우선과 coflow FIFO/SCF/SEBF 등 비교 | GitHub 공개 열람, 저장소의 명시 재사용 라이선스 not found | 코드 복제/제품 통합 전 권리 확인. 데이터 전송 비교의 개념을 독립 검증 | https://github.com/coflow/coflowsim |
| Coflow-Benchmark | FB2010-1Hr-150-0의 합성된 실제 기반 1시간 trace, 526 coflow, 150 포트로 축약 | GitHub 공개 다운로드; 별도 데이터 재배포 라이선스 not found | 구성원 수·도착의 편차를 이용한 동기화 시험의 구조 참고. 자동차 BOM이나 운송시간 아님 | https://github.com/coflow/coflow-benchmark |
| Varys | 공동 전송 스케줄러 및 포트 병목 비교의 기초 구현 | 공개 저장소, LICENSE-2.0.txt 제공; 실제 통합 시 해당 파일과 의존성 확인 | 연속 전송률 정책을 그대로 이식하지 않고 완료 단위·경보 개념 참고 | https://github.com/coflow/varys |
| Pichler 등 생산망 재현자료 v3 | 2022 동적 투입산출 연구의 R 코드·자료, 55부문 UK 초기화와 입력 중요도 데이터 정리 스크립트 | Zenodo 공개, 등록 라이선스 CC BY 4.0; 개별 외부 원자료 조건 확인 | 상류 충격 및 필수 투입의 구조를 독립 재현. 우리 공장의 정량 보정자료 아님 | https://zenodo.org/records/7113762 |
| PyEPO | 결정 손실·합성 최적화 데이터 생성 및 solver 통합, 논문 재현 브랜치 MPC | MIT 코드, Gurobi/COPT 상용 라이선스 및 학술 라이선스 조건 별도; Pyomo/OR-Tools 등 공개 backend도 안내 | 작은 고정 상태의 후보 선택 regret 학습. 제품 전체 DES에는 인터페이스 필요 | https://github.com/khalil-research/PyEPO ; https://khalil-research.github.io/PyEPO/content/install.html |
| SmartPredictThenOptimize | 저자 Julia 실험 코드/실험 스크립트 | GitHub 공개, LICENSE 파일 제공. 상세 라이선스 유형 이 조사에서 not found | 원 논문의 기초 실험 참고, 실제 물류 적용은 PyEPO 또는 별도 구현 | https://github.com/paulgrigas/SmartPredictThenOptimize |
| PSPLIB | 자원 제약 프로젝트 스케줄의 single/multi-mode 문제 및 최적·휴리스틱 해 | 공식 TUM 사이트 연구용 다운로드 허용, 광범위한 재배포 라이선스 not found | 선행작업·동시 자원 제약의 소형 정확해 검증. BOM·동적 트럭·재고 모델 추가 필요 | https://www.om-db.wi.tum.de/psplib/library.php |
| Nichol 등 2024 | 수술 도구 오류 관측 및 지연 사례 | 논문 공개, 자료는 교신저자에게 합리적 요청; 즉시 공개 원시 CSV not found | 사건/지연 분모 정의 참고, 임상 개인자료를 임의로 다운로드·공개하지 않음 | https://doi.org/10.1186/s12893-024-02407-1 |
| Reiman 등 2023 | 일반 ATO 하한/정책 정리와 수치예제 | 출판사 원문 CC BY 4.0; 별도 실행 코드 not found | 하한·공용 부품 구조 단위 시험의 수학적 대조 | https://doi.org/10.1287/stsy.2022.0099 |

직접 동기화된 자동차 공장의 BOM, 품목별 실제 재고, 출하-하역 시각, 차량 선택 가능집합, 정지 원장과 양 정책을 비교한 공개 데이터셋: not found. 서로 다른 분야의 trace를 억지로 실제 BMW/Škoda/Toyota/Hyundai 자료로 표시하지 않는다.

## 10. (e) 재현 가능한 TAKT 검증: 기존 실험의 추가 팔과 반증 기준

### 10.1 질문을 바꾸지 않고 새 가설만 추가

기존 문서의 P0(현재), P1(정적 SCF), P2(ETA 보정 SCF), P3(시간대별 키트), P4(예방 정지/지각의 반사실적 평가)를 보존한다. 기존 실험의 결과를 읽기 전에 추가 가설을 등록한다.

- H-adj1: 복수 결품이 많고 적법 운송이 경쟁하는 상태에서 공동 작업 완료시각 평가가 P1 대비 정지를 줄인다.
- H-adj2: 공동 도착의 확률 분포를 쓰면 독립 ETA/주변 확률을 쓴 동일 키트 정책보다 고위험 상태의 행동 선택 regret가 줄어든다.
- H-adj3: 한 개 후보에 대한 탐욕 평가보다 소형 묶음의 후보와 원래의 장부를 함께 평가할 때 zero-marginal blind spot을 줄인다.
- H-adj4: 공장별 장기 지연을 진단 또는 제약하는 경우, 평균 정지 개선이 최악 공장/미완료 작업의 손해로만 발생하는 것을 줄일 수 있다.
- H-adj5: ML을 적용할 때 ETA 오차만 최소화한 모델보다 후보 결정 regret로 선별한 모델이 같은 계산 예산 및 정보 조건에서 정책 결과를 개선하는지는 별도 시험한다.

근거는 각각 coflow https://doi.org/10.1109/TNET.2021.3138923 ; 상관 ATO https://doi.org/10.1287/opre.2009.0365 ; 조합 매칭 https://doi.org/10.1287/opre.2022.2277 ; 공정성 https://ieeexplore.ieee.org/document/10640278/ ; SPO https://doi.org/10.1287/mnsc.2020.3922 . 가설 자체는 D로서 아직 입증되지 않았다.

### 10.2 비교팔

모든 팔에서 기존 배차 이벤트, 후보 적법성, 생산 및 재고 소비 순서, 수요 공개 시점, 초기 상태, 차량 수, 도크, 비용단가 및 종료 경계를 동일하게 유지한다. 후보 생성 방식이 다른 팔을 섞어 점수 개선으로 해석하지 않는다.

| 팔 | 변경점 | 대조 | 검증 목적 |
|---|---|---|---|
| B0 | P0 현재 제품 배차 | — | 제품 기준판 |
| B1 | P1 단순 SCF | B0 | 현재 대비 부족순위의 효과 |
| B2 | P3 ETA/공동 완성시간 (기존 정의 동결) | B1 | 보완성 자체의 주 비교 |
| A1 | 공동 완료시각 및 병목 작업량을 이용한 후보 선별 | B2 | 단독 품목 우선 대신 공동 작업 크기·슬랙 |
| A2i | 동일 후보·동일 위험 점수에서 개별 ETA를 조건부 독립으로 생성 | A2j | 정보 구조 대조 |
| A2j | 같은 주변 ETA 모형에서 공동 시나리오를 사용 | A2i | 상관관계 가치 |
| A3 | 현재 행동만 평가하는 점수 vs 제한된 합법 후속 행동 조합, 두 경우 같은 평가예산 | B2 또는 동등한 단독 rollout 팔 | 조합 탐색 효과 |
| A4 | 같은 공동 장부 점수에 사전등록 공장/작업 starvation 보호를 추가 | A3 | 공정성·최악손해 |
| A5 (후속) | MAE/MSE 예측 모델과 결정 손실 모델을 같은 라벨·분할에서 비교 | A3 | 학습 목표 자체의 효과 |
| D-opt | 완전히 열거한 소형 모델 또는 인증된 최적해/하한 | 모든 팔 | 진단용 후회/최적성 격차, 운영 정책 아님 |

팔 수가 너무 커지면 B0/B1/B2/A2i/A2j를 첫 주 실험으로 고정하고 나머지를 개발 단계에서 분리한다. A3는 다른 후보 수를 쓰게 될 수 있으므로 동일 후보 수·계산 예산의 별도 대조가 필수다. A5는 A1–A4의 결정론적·확률적 검증이 통과된 이후에만 시행한다.

### 10.3 최소 합성 테스트(기존 U1–U12에 추가)

수치는 설계한 fixture이며 실측값이 아니다. 1틱=30초, 이벤트 순서와 수요 개시의 정의를 먼저 고정한다.

| ID | 합성 입력/조작 | 정확한 기대 결과 또는 반증 기준 |
|---|---|---|
| A-U1 | 배치 j의 계속 확보되는 두 필수 부품, 도착 틱 5, 9, 기준 시작 틱 4. 첫 부품만 5→3으로 앞당김 | 장벽 9→9, 지연 5틱 유지; 빠른 첫 입고를 즉시 정지 해제로 계산하면 오류 |
| A-U2 | 같은 입력에서 두 번째만 9→6으로 앞당김 | 장벽 9→6, 재료 준비 지연 5→2, 감소 3틱. 실제 공장 정지는 수요/설비 준비 가정 아래서만 동일 |
| A-U3 | 두 자재 모두 도착 9, 한쪽만 6으로 앞당김; 둘 다 앞당기는 대안도 계산 | 단독 각각 장벽 9, 조합 장벽 6; 동일 물량/ETA에서 보완성 손실 방지 |
| A-U4 | 3.1절의 공동 도착 분포 A, B | 독립 점수 A 0.81 > B 0.7225, 실제 공동 확률 A 0.80 < B 0.85 |
| A-U5 | 두 후보가 각각 합법이지만 같은 트럭을 같은 시간에 요구 | 조합 불법, 조합 점수에 상관없이 선택 금지 |
| A-U6 | 장벽이 창 밖에서 풀리는 상류 운송, 말단 가치 0 대 확장 창 | 짧은 창이 실제로 보지 못한 하류 사건을 별도 로그; 창 확대에 따른 순위 반전 여부 기록. 숫자는 엔진 fixture 확정 후 산출 |
| A-U7 | 준비 완료 후 설비가 비가용인 배치 | MATERIAL_CAN=1이어도 CAN/DID=0일 수 있음. 재료 부족만 원인인 공장-틱을 별도 기록 |
| A-U8 | 두 배치가 공용 품목 한 개를 동시에 요청 | 같은 물량을 두 배치 모두에 확보했다는 표시 금지 |
| A-U9 | 동일 마감/초기상태인데 후보 비용 벡터 c=(2,9), 예측 (8,3) 및 동률 없음 | 예측 선택 행동 2의 실제 비용 9, 최적 행동 1의 비용 2, SPO 선택 regret 7 비용단위 |
| A-U10 | 고립 소요 4틱, 공유 경합 아래 12틱 | slowdown 3, 추가 지연 8틱; 다른 작업 경합만 제거했는지 확인 |
| A-U11 | 동일한 현재 정보·다른 미발표 미래 사건 테이프 | 결정은 동일(동일 정책용 RNG 포함), oracle만 달라도 됨 |
| A-U12 | 기준판과 동일 정책에 계측만 추가 | 원장·작업 상태·난수 이벤트 해시가 동일해야 함 |
| A-U13 | 이미 정지 상태인 배치 A를 미뤄 다음 배치 B의 재료만 보냄 | 기존 엔진이 순서변경을 허용하지 않으면 B 완료를 A 정지 해제처럼 세지 않음 |
| A-U14 | 두 팔에서 같은 외생 수요·교통 상태, 다른 차량 행동으로 도크 큐가 달라짐 | 외생 충격 일치, 도크 큐/실제 ETA는 내생적으로 달라지는 것이 정상. 강제로 동일 ETA를 덮어씌우지 않음 |

### 10.4 소형 판 전수검색 및 행동 regret

스냅샷 s에서 합법 행동 \(a\)를 선택하고 고정된 후속 정책 \(\rho\)로 실행했을 때, 공동 외생 시나리오 \(\omega\) 아래 비용을 \(C_W(s,a,\rho,\omega)\)라 하자. 여기서 \(C_W\)는 정지 + 누적 지각 + 직접 비용의 명시적 창 기준 원장이다.

$$
\hat Q_W(s,a)=\sum_\omega w_\omega C_W(s,a,\rho,\omega),\qquad
R_W(s,\pi)=\hat Q_W(s,a^\pi)-\min_{a\in\mathcal A(s)}\hat Q_W(s,a).
$$

\(R_W\ge0\)는 동일 후보 집합 전수 평가일 때의 rollout regret, 비용단위. 후보 일부만 평가했다면 전체 최적 행동 대비 regret가 아닌 평가된 후보 집합의 regret이다. 제한된 창, 모형의 예측 오류, 후속 정책 \(\rho\)에 영향을 받는다. 실제 유한기간 최적 정책의 regret로 부르지 않는다.

작은 판에서 최적 동적 계획의 모든 적법 행동 시퀀스까지 전수 평가한 경우에는 별도로 \(J^\pi-J^*\)를 기록한다. 완전 미래정보 oracle을 쓴다면 비현실적 정보 상계(비용 최소화에서는 하한 가능성)를 표시한다. 2.2절과 7.2절의 근거 https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/mnsc.2020.3922 . 외생 난수 샘플로 후보를 최적화한 뒤 같은 샘플에서의 최저 비용을 독립 일반화 성과라고 주장하지 않는다.

### 10.5 개발 및 홀드아웃 선정

기존 보고서의 개발 EU-LEIPZIG 1001–1015, 동결 시험 2001–2030, Mikawa 3001–3030은 먼저 로그에서 실제 미사용 여부를 확인한다. 기존 일반 보고서의 제안이 승인되어 이미 사용됐다면 그 시드는 새 홀드아웃이 아니다.

이번 시각의 추가 설계는 다음과 같다(D).

| 단계 | 입력/설정 | 동결/확인 |
|---|---|---|
| 0 합성 | A-U1–A-U14 및 기존 U1–U12 | 실제 이벤트 순서와 산술 불변식 |
| 1 개발 | EU-LEIPZIG의 확인된 개발 시드, 단일 결품과 공동 결품 구분 | 예측창·시나리오 생성·후속 탐색·가중치·실행시간 상한을 선택 |
| 2 기본 비교 | 미사용 EU-LEIPZIG 시드짝 | B2−B1을 주효과, A2j−A2i를 정보 구조의 별도 효과로 사전등록 |
| 3 이웃 분야 핵심 홀드아웃 | 미사용 Spartanburg 판/시드 권장. 별도로 기존 Mikawa 주 홀드아웃을 유지 | 지역/네트워크·공급 리드타임이 다른 판에 파라미터를 바꾸지 않고 전이 시험 |
| 4 합성 구조 홀드아웃 | 개발 중 사용하지 않은 상류 연쇄·다중 결품·공용 재고·도크 공통 충격 조합 | 구조가 다른 상태에서의 순위/공동 확률 오류 검증 |

Spartanburg 및 Mikawa를 선정한 것은 연구자 제안이며 실제로 미사용 판인지, 각 판의 수요 구성·도크 데이터가 어느 정도 다른지는 not found. 기존에 쓴 판이라면 아직 사용하지 않은 고정 시나리오를 확보하고 사전에 명시한다. 시드 수는 기존 계획을 참고하되, 최소 의미 있는 효과 및 개발 시드의 차이 분산으로 결정한다. 30짝이 충분한 검정력을 보장하지 않는다.

### 10.6 평가 원장과 통계

주 정지 변수를 다음과 같이 기존 원장 정의에 맞춰 기록한다.

$$
S^\pi=\sum_p\sum_{u=0}^{H-1}1\{\text{p가 수요를 가지고 자재 부족으로 배치를 시작하지 못함}\},
\qquad C_{\rm stop}^\pi=\sum_p c_p S_p^\pi.
$$

\(S\): 공장-tick, \(c_p\): 비용단위/(공장-tick). 30초/틱이므로 공장-분은 \(S/2\)이다. 이벤트가 설비 비가용·수요 없음 등과 겹칠 때의 분류는 제품 기존 계약을 사용하며 이번 연구에서 수정하지 않는다.

기존 장부와 종료 편향을 진단하는 누적 장부를 병기한다. 작업지시 j의 수량 \(Q_j\), 납기 \(d_j\), 완료 틱 \(C_j^\pi\), 지각단가 \(r_j\)를 사용한다.

$$
C_{\rm late,legacy}^\pi=\sum_{j:C_j^\pi\le H}r_jQ_j[C_j^\pi-d_j]^+,
$$

$$
C_{\rm late,accrued}^\pi=\sum_{j}r_jQ_j[\min(C_j^\pi,H)-d_j]^+.
$$

두 번째 식은 기간 중 이미 발생한 지각까지 세는 진단용 정의다. 열린 주문은 \(C_j^\pi=+\infty\), 부분 완료의 회계처리는 기존 엔진의 작업지시 단위를 유지한다. 초기 이월 지각이 있다면 t=0 이전 경과량을 양 팔 공통 기준으로 차감하거나 별도 기록한다. 사용자 정의 OTIF는 \(\#\{j:d_j\in[0,H),C_j^\pi\le d_j\}/\#\{j:d_j\in[0,H)\}\)로 두고 기존 엔진이 끝 틱을 포함하는 정의인지 확인하여 일치시킨다. 수량 충족 여부가 작업 완료에 포함된다는 내부 정의를 그대로 사용한다. 위 식은 외부 논문 실측이 아니라 질문의 원장 및 기존 보고서의 회계 진단이다.

독립 단위는 틱이나 운송 이벤트가 아니라 외생 시드짝이다. \(D_k=S_k^{B2}-S_k^{B1}\), 평균 \(\bar D=n^{-1}\sum_kD_k\), 표준편차 \(s_D=\sqrt{\sum_k(D_k-\bar D)^2/(n-1)}\). 사전등록한 신뢰구간 방법을 적용한다. 짝이 독립이고 t 근사가 적절하면 \(\bar D\pm t_{n-1,0.975}s_D/\sqrt n\). 동시에 개별 공장별 분포, 공동 결품 여부, 도착 오차 상관과 비용 원장 차이를 보여준다. 시드짝 설계의 배경은 기존 일반 보고서에 이미 있는 CRN 문헌 https://informs-sim.org/wsc08papers/027.pdf (이 절의 실험 계승을 위한 최소 중복 참조). 다수 시점의 동일 공장 관측은 독립 실험 반복으로 취급하지 않는다.

공동 도착 실험에서 A2i/A2j는 주변 ETA 성능이 비슷한지 먼저 확인한다. 공동 분포의 변경으로 주변 분포까지 좋아졌다면 상관 모델 자체의 효과를 분리할 수 없다. 실현된 정책별 상태에서만 비교한 공동 결품 비율은 정책의 결과이므로 인과적 하위집단 효과로 해석하지 않는다. 사전에 고정된 공통 스냅샷 또는 외생 스트레스 조건에서 층화하고, 운영 경로 중 발생한 상태별 통계는 기술통계로 표기한다.

### 10.7 반증/채택 규칙

| 사전등록 결과 | 판정 |
|---|---|
| B2−B1의 정지 틱 차이가 동결 판과 홀드아웃에서 실용적 감소 기준 충족 | 공동 장벽 기반 정책 가설 지지. 기존 제품 B0보다 우수한지는 별도 검정 |
| B2−B1의 CI 하한이 0보다 큼 | 그 판/조건에서 키트 우선의 정지 감소 가설 반증 |
| B2−B1이 0을 포함하거나 실용 기준 미달 | 결론 유보 또는 실용성 미달, 성공 주장 금지 |
| A2j가 공동 확률을 더 잘 교정하나 A2i보다 정책 regret 또는 정지 개선이 없음 | 상관 예측의 유용성과 제어 개선을 구별; 새 복잡도 도입 보류 |
| A3에서 조합 탐색의 이점이 계산 예산을 초과하거나 공통 예산에서 사라짐 | 온라인 적용 무효, 오프라인 진단만 유지 |
| A4가 평균 정지를 줄여도 특정 공장 연속 정지/새 blocked order/OTIF 계약을 위반 | 기본 정책 승격 금지 |
| A5가 예측 MAE만 줄이고 regret 및 held-out 원장이 개선되지 않음 | 예측 성과만 인정, 배차 개선 주장 반증 |
| 어떤 팔이든 미래정보 누출, 불법 운행, 공용재고 이중 계상, 비교 원장 변경, 미사용 시드 조건 위반 | 해당 실험 무효 |
| 정지는 줄지만 종료 미완료 지각 또는 총비용·OTIF가 기존 판정 계약 위반 | 정지 가설과 제품 정책 채택을 분리; 제품 승격 실패 |

실용적인 정지 감소량 \(\delta_S\), 비용 허용폭, OTIF margin, 공정성 threshold, 시간 한도는 실제 판정 계약에 따르며 구체 수치: not found. 기존 계약이 없다면 개발 단계에서 소유자가 승인한 뒤 동결한다. 결과를 확인한 뒤 기준을 바꾸지 않는다.

### 10.8 구현용 계측 계약과 단계적 도입

기존 계측 필드를 보존하고 다음을 추가한다(D).

| 계측 범주 | 추가 필드 |
|---|---|
| 작업 동기화 | batch_id, required_item_ids, material_ready_tick, all_constraints_ready_tick, actual_start_tick, last_required_item_id, tied_last_items, censored |
| 공동 확률 | info_hash, eta_model_version, joint_scenario_id, marginal_p_i, joint_p_ready, observed_ready, calibration_bin, joint_vs_independent_rank |
| 상류 및 후보 조합 | dependency_path_ids, relaxed_bottleneck_lb_ticks, action_set_id, joint_feasible, common_resource_conflict, first_action, continuation_policy_version |
| 공정성 | isolated_ready_tick, extra_delay_ticks, slowdown_valid, oldest_open_order_age, max_consecutive_stop_ticks_by_plant |
| 후회/계산량 | snapshot_hash, common_exogenous_trace_id, cost_vector_hash, rollout_regret, oracle_bound_type, candidate_count, evaluated_count, elapsed_ms, budget_exhausted, fallback_reason |

후보 평가 순서(실제 코드 API가 아닌 제안):

    freeze currently observable information
    generate legal actions using unchanged product candidate generator
    estimate group completion, uncertainty and bottleneck lower bounds
    retain zero-single-gain actions if part of a feasible completion bundle
    select a subset using frozen budget and reproducible tie-break
    for each common conditional exogenous scenario:
        replay candidate first action and identical continuation policy
        record actual material-starvation ledger and accrued tardiness
    compare expected ledger and pre-registered safety/service constraints
    execute only first legal action
    log forecast, actual event and residual error
    replan on next existing decision event

학습 기반 후보 선별은 마지막 단계다. 작은 상태의 전수 평가로 선택 손실을 먼저 검증하고, 훈련/검증/홀드아웃을 시드·판 단위로 분리한다. 예측 시점에 존재하지 않은 라벨 필드를 특징량으로 입력하지 않는다. 실제 상태 저장/복구 동일성과 재현 가능한 RNG 분리가 이미 완성됐는지 이번 조사에서 확인하지 못했으므로 단위검증이 선행되어야 한다.

## 11. 결론 및 미확인 사항

이웃 분야에서 공통으로 확인되는 방향은 개별 자재의 효율보다 그 자재가 기여하는 공동 작업의 해소 여부를 평가하고, 그 결정을 실제 목적 및 다른 작업의 자원 경합과 연결한다는 것이다. ATO, MTS, coflow, matching queue, 건설, 수술 도구, 생산망은 모두 제약의 결합을 드러내지만 서로 다른 최적화 문제다. 따라서 **SCF를 폐기하기보다 경보로 보존하고, 공동 작업 완성시각·공동 확률·제약된 후보 묶음 및 공장별 손실의 평가를 추가하라.**

이 글은 일반 보고서와 달리 다음 가설을 명시적으로 추가한다: 공동 도착 확률의 순위 역전, 그룹 단위 완료 및 병목 작업량, 소형 정확해 대비 결정 후회, 공장별 starvation 보호, 상류 말단가치, 준비율과 실제 실행률의 구분. 어느 것도 제품에서 이미 입증되었다고 주장하지 않는다. 모델·실험의 기준 변경은 기존 P0–P4와 판정 계약을 보존하는 범위에서 별도 팔로 수행한다.

한계: 일부 논문의 세부 표/원자료·라이선스 및 2026 연구의 재현 코드에 대한 공개 확인은 not found. 본 보고서는 서지·초록·접근 가능한 원문에 근거한 비체계적 이웃 분야 조사이며 모든 2021–2026 문헌을 전수 수집한 체계적 문헌고찰은 아니다. 2026년 결과도 확보한 발행·온라인 공개 기록 범위에 한정한다. 선택한 보조 팔, 후보 점수, 시험 fixture, 권장 홀드아웃은 연구자 제안이고 사용자 승인 또는 엔진 측정 결과가 아니다. 실제 물류판을 실행하지 않았으므로 양 정책의 정지 변화량, OTIF/총비용 변화량은 not found.

## 12. 최종 매핑 — 이웃 분야 시각이 우리 사례에서 바꾸는 것

| 우리 사례에서 바꾸는 것 | 근거의 성격 | 지원 출처 URL |
|---|---|---|
| 개별 커버리지에서 공동 작업의 마지막 필수 입고 및 병목 완료시각 평가로 확장 | coflow 정의·관측 실험 | https://doi.org/10.1109/TNET.2021.3138923 ; https://arxiv.org/abs/2108.11255 |
| MTS/ATO·공용부품·리드타임 구조에 따라 정책 성과 층화, 일반 우월성 가정 철회 | 배정 규칙 반례 및 제한된 점근 최적성 | https://doi.org/10.1007/s43069-021-00067-y ; https://doi.org/10.1287/stsy.2022.0099 |
| 주변 ETA 정확도와 공동 키트 도착 확률을 분리하고 동일 주변분포로 상관 모형 비교 | 확률적 ATO, 자체 교집합 반례 | https://doi.org/10.1287/opre.2009.0365 |
| 한계가치 0인 후보라도 합법 조합에 속하면 검토, 미래 정보 금지 | 온라인 조합 매칭과 다중 자원 매칭 | https://doi.org/10.1287/opre.2022.2277 ; https://doi.org/10.1016/j.orl.2024.107143 ; https://doi.org/10.1287/opre.2023.0032 |
| 준비완료와 실제 생산 이행을 분리하고 결품→지연 사건을 추적 | 건설 실무 지표·수술 관측 | https://escholarship.org/uc/item/5t90q8q9 ; https://doi.org/10.24928/2021/0147 ; https://doi.org/10.1186/s12893-024-02407-1 |
| 공장별 고립 대비 추가 지연·최장 미처리 작업을 기록, 기존 판정 계약으로 보호 | coflow 공정성 및 backlog 안정성 연구 | https://ieeexplore.ieee.org/document/10640278/ ; https://doi.org/10.1287/opre.2023.0032 |
| 상류 배송의 하류 파급과 예측창 말단 상태, 시나리오 피드백 평가 | 생산망 연구, 시나리오 경제 MPC, 2026 다단계 조달 | https://doi.org/10.1016/j.jedc.2022.104527 ; https://doi.org/10.1016/j.eswa.2022.117156 ; https://doi.org/10.1016/j.ejor.2026.01.043 ; https://doi.org/10.1016/j.comnet.2026.112526 |
| 소형 전수검색/인증 하한 대비 regret로 후보 선별과 학습 평가 | 확률계획 하한과 SPO·PyEPO | https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1007/s12532-024-00255-x |
| 이웃 분야의 독립 재현 자료를 사용하되 라이선스·실제 적용 경계를 보존 | 공개 저장소 및 데이터 등록 기록 | https://github.com/coflow/coflowsim ; https://github.com/coflow/coflow-benchmark ; https://zenodo.org/records/7113762 ; https://github.com/khalil-research/PyEPO ; https://www.om-db.wi.tum.de/psplib/library.php |
