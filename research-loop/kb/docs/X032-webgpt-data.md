---
id: X032-webgpt-data
question_id: X032
domain: simulation-evaluation
source: webgpt-data
title: 희귀 연쇄 정지의 확률 추정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #9 — 평균 비용이 좋아도 드물게 발생하는 대규모 정지 위험을 놓치지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X032 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X032 후속 연구 — 연쇄 품절 희귀확률 추정기를 검증할 수 있는 공개 자료와 재현 시험

조사일: 2026-11-28. 일반 웹 검색 및 원출처 확인, GitHub 기존 보고서 열람, 독립 소형 계산 실험. Deep Research 미사용.

## 0. 결론과 조사 경계

이번 보고서는 일반론의 반복이 아니라 **다운로드하거나 다시 생성하여 정답과 대조할 수 있는 증거**의 조사다. 선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md (master에서 읽은 blob SHA 37dd1043b456440e0ea57a067c62a71953b82429)는 이미 사건 정의, MC/IS/분할/SuS, ESS, 생산재고 논문, 2개 소형 예제의 독립 반복, PRISM/UQpy/furibec 및 검증 계약을 설명한다. 따라서 기존 결과를 다시 실험 결과인 것처럼 인용하거나 그 알고리즘의 이론을 길게 재서술하지 않는다. 새 자료를 중심으로 하되 검산에 필요한 최소 수식은 명시한다.

**추천하는 독립 시험 자료는 다음 네 묶음이다.**

1. **QComp 2023 Rare Events**: IS와 분할을 동일 모델·동일 시간 예산으로 비교한 7개 모델, 10개 속성 및 5개 도구의 재현 패키지. 특히 유한시간 도달 사건에서 과소평가가 실제로 보고된 대기행렬 모델이 중요하다. https://doi.org/10.1007/978-3-031-67695-6_4 ; https://doi.org/10.6084/m9.figshare.23818395
2. **Rice University 격자망 + Storm/QVBS**: 정적 연결 단절 확률과 유한시간 도달 확률의 독립 oracle을 만든다. 작은 망에서는 전수열거, 큰 망에서는 검증된 상·하한을 사용한다. https://duenas-osorio.rice.edu/sissra/datasets-and-benchmarks ; https://www.stormchecker.org/ ; https://qcomp.org/benchmarks/about.html
3. **RPRepo Black-box Reliability Challenge 2019 + otbenchmark**: 실패 영역이 여러 개이거나 비선형인 입력-출력 문제, 평가 횟수 제한, 수치 계산 실패 및 독립 참조값으로 가속법의 약점을 시험한다. https://rprepo.readthedocs.io/en/latest/ ; https://github.com/openturns/otbenchmark
4. **Stockpyl + SimOpt**: BOM·공급 중단·재고 부족의 시간적 의미, 그리고 난수 스트림·공유 기준판·독립 반복·보류 평가의 실행 계약을 검증한다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://doi.org/10.1287/ijoc.2023.1273

[자체 실행] Rice 공개 모형에서 파생한 3×3 격자망과 Stockpyl 문서의 2상태 고장·복구 구조를 단순화한 유한기간 2공장 연쇄 예제를 각각 400회 독립 외부 반복으로 비교했다. 정확 확률은 각각 0.0002079859767905378 및 0.0004974923310908717이다. IS의 경험 분산 감소비는 약 61.4배와 172.9배였다. 격자망 분할은 평균 점추정의 상대편향이 +1.38%에 불과하고 분산이 약 8.24배 줄었지만 95% 명목 구간의 실제 포함률은 89.5%, 상한 과소평가율은 10.5%였다. 이 결과로 해당 분할 신뢰구간은 채택 보류/거부 대상으로 삼는다. 아래 §6에 수식·실행 코드·정확값·결과를 모두 둔다. 외부 연구의 발표 수치도, 실제 TAKT 판의 결과도 아니다.

[한계] 공개 자동차 인바운드 망의 모든 공급업체별 운용시간, 수요·수리·배차·공통충격의 공동분포와 연쇄 품절 결과가 짝지어진 자료는 **not found**. 공개 프로그램의 존재는 현장 확률 보정 근거가 아니다. 외부 프로그램의 설치 및 실행, 대형 TAKT 판 재실행은 하지 않았고, 공개 문서와 자료 등록정보를 확인한 뒤 Python으로 독립 소형 시험만 수행했다. 파일별 라이선스·압축크기·알려진 버그를 확인할 수 없는 경우 not found로 표시한다.

### 0.1 증거 등급

| 등급 | 의미 | 사용 허용 범위 |
|---|---|---|
| E0 | 해석식 또는 유리수 전수열거 | 추정기 편향·포함률의 정답 |
| E1 | 명시적 모델의 독립 수치 해 또는 보증된 상·하한 | 오차 허용 범위를 명시한 비교 |
| E2 | 공개 재현 패키지, 논문 또는 문서의 참조 계산 | 동일 버전·속성·예산 재현; 참조값의 정확도 별도 확인 |
| E3 | 현실에서 관측된 외생 사건·시설·노출 관련 자료 | 입력 분포 보정 후보; 관측하지 않은 품절확률은 미확인 |
| E4 | 현장과 모형을 짝지은 독립 검증 자료 | 실제 배치 위험 주장에 필요; 이번 조사에서 not found |

위 분류는 이 보고서가 제안하는 내부 규약이지 외부 표준이 아니다. 정량 검증에서 모델·속성·결과를 함께 보존하는 실제 사례: https://qcomp.org/benchmarks/about.html . 검증은 이론상 정확함 [확립], 공개 실험에서 관찰됨 [발표/관행], 적용 조건 및 미해결 [쟁점], TAKT 채택 제안 [제안], 이 보고서의 독립 계산 [자체]로 구분한다. not found는 검색·접근 범위에서 못 찾았다는 뜻이며 부존재를 뜻하지 않는다.

### 0.2 지정 시드 문헌 재확인

| 문헌 | 확인한 범위 | 이 관점에서의 활용 |
|---|---|---|
| Yuan-Lu Bai, Zhi-Yuan Huang, Henry Lam, Ding Zhao (2025), Black-Box Rare-Event Simulation for Safety Testing of AI Agents: An Overview, Journal of the Operations Research Society of China 13(3), 750–774. https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 ; https://doi.org/10.1007/s40305-025-00585-0 | 출판사 초록·서지·참고문헌. | 과소평가와 적응적 추정의 검증 기준. 해당 리뷰 자체에 딸린 실행 가능한 공개 재현 패키지, 전문 및 데이터 라이선스: not found. 초록 이상의 실험 수치를 이 출처로 주장하지 않는다. |
| James L. Beck, Konstantin M. Zuev (2015 저자 공개판), Rare-Event Simulation, Handbook of Uncertainty Quantification, Springer. https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://doi.org/10.1007/978-3-319-11259-6_24-1 | 26페이지 공개 PDF, 표지 이미지 및 본문 확인. | 10^-3 정도 이하라는 설명은 예시이며 외부 산업 합격 규정은 아니다. 원본 실행코드/독립 데이터 라이선스 not found. |

## 1. 공개 자산을 비교할 때 먼저 일치시켜야 하는 양

### 1.1 사건과 시간: QComp의 속성 차이를 데이터 계약에 반영

[확립] 하나의 확률모형에 대해 서로 다른 속성을 묻는 것이 서로 다른 수치적 문제라는 점은 QComp의 정의와 실제 경쟁 사례에 잘 나타난다. https://qcomp.org/benchmarks/about.html ; Andriushchenko et al. (2024), TOOLympics Challenge 2023, LNCS 14550, 90–146, §9, https://doi.org/10.1007/978-3-031-67695-6_4 .

[제안] 판 b, 정책 π, 초기 분포 ν, 외생 공동법칙 P, 틱 수 T, 연결된 공급 부족 사건의 정의 A를 하나의 인스턴스로 등록한다. 내부 프로젝트 설명(공개 URL not found, 00-PROJECT-BRIEF.md, 2026-11-28)은 Leipzig 기준 24,780틱, 1틱 30초, 따라서 약 8.60417일이다. 이를 기준으로 하되 다른 판의 기간은 해당 인스턴스의 실제 설정을 저장한다.

$$
p_{b,\pi,T}=P_{b,\nu}(\tau_A\le T),\quad
\tau_A=\inf\{t:X_{0:t}\text{가 사전 정의한 연쇄 품절 조건을 만족}\}.
$$

t는 틱, T는 종료 틱, X는 재고·수요·공급 이력·수리·차량 등 상태, p는 무차원 경로 확률이다. 연쇄의 판정은 최종상태가 아니라 기간 내 처음 도달한 시점으로 한다. 임계 예: 서로 연결된 생산노드 2개 이상, upstream 공급 실패가 downstream 품절로 전파, 물류 부족 정지 20틱 이상. 이 숫자는 예시이고 프로젝트의 승인 기준 또는 업계 규격 not found. 10^-3, 10^-4, 10^-5를 검산 목표로 삼되 물리 심각도 임계와 혼동하지 않는다. 최초 도달 정의의 출처: https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

| 데이터 속성 | 의미·분모 | 잘못 비교하는 사례 |
|---|---|---|
| P(F≤T A) | T까지 1번 이상 도달한 전체 경로 비율 | 기간 중 회복한 실패를 누락 |
| P(X_T∈A) | 종료 상태만 실패인 전체 경로 비율 | first-hit과 동일하다고 간주 |
| P(B U≤T A) | 제한된 기간, A 도달 전 B 조건 유지 | 정지 후 복구·다른 시작상태 포함을 혼동 |
| S(A) | 정상상태에서 A에 있는 확률 | 8.6일 내 사건 확률로 환산 |
| P(A∣fault=h) | 원인 h 조건부 경로 확률 | 과표집된 고장의 재현률을 실제 발생률로 오해 |

속성 형식과 예제: https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf §9 Table 7; 표의 물류 적용은 제안이다.

[제안] 샘플링 점수는 재고 커버시간, 미충족 BOM 품목 수, 가장 짧은 공급경로의 위험, 도크 및 트럭 대기, 고장 경과 및 남은 시간 등을 사용할 수 있다. 그러나 점수는 사건 자체를 바꾸지 않는다. 예를 들어 고장·복구 상태가 동일해 보여도 이전 연쇄 품절 이력이 있으면 first-hit flag가 달라야 한다. 공개 FIG의 구조/속성 기반 점수, Stockpyl의 상태 표현은 좋은 출발점이지만 실제 TAKT의 점수 및 최적 임계는 not found. https://doi.org/10.1007/978-3-030-45190-5_27 ; https://stockpyl.readthedocs.io/en/latest/api/datatypes/disruption_process.html .

### 1.2 공개 자료에서도 모집단과 독립 단위를 분리한다

[확립/직접 유도] 상호배타적이고 전체를 포함하는 원인/판/초기조건 층 h를 사용하면

$$
p_{\rm deploy}=\sum_h w_hp_h,\qquad
p_h=P(A\mid h),\quad w_h=P_{\rm deploy}(h),\quad \sum_h w_h=1.
$$

p_h, w_h 모두 무차원. 예제 인스턴스의 균등 평균은 그 인스턴스 집합의 성능 요약일 뿐 실제 자동차 배치 위험이 아니다. 공개 모형의 확률법칙을 다른 공장에 그대로 적용하지 않는다. 근거는 전확률법칙 및 입력 모형 불확실성: https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

독립 표본 단위는 한 전체 경로, 또는 고정 설정의 독립 분할 캠페인이다. 공동 난수를 사용한 두 정책은 한 짝이다. 같은 기준판을 여러 후보에 재사용했으면 후보별 개선은 독립 관측치가 아니다. SimOpt의 난수 스트림 및 macroreplication 구조가 참고 구현이다. Eckman, Henderson & Shashaani (2023), INFORMS Journal on Computing 35(2), 495–508, https://doi.org/10.1287/ijoc.2023.1273 .

[제안] 정책별 위험차 D_i=Y_{candidate,i}-Y_{base,i}, 여기서 Y∈{0,1}는 같은 배치 입력을 공유한 기간 내 사건이다. n개 독립 짝에서 평균과 표준오차는

$$
\widehat\Delta=\frac1n\sum_iD_i,\qquad SE(\widehat\Delta)=s_D/\sqrt n .
$$

공유 기준판의 여러 개선치를 함께 평가할 때는 짝 전체를 블록으로 재표집한다. IS라면 같은 제안법 Q에서 정책별 가중 사건 기여를 계산하거나 공통 외생 변수에 대한 명시적 결합을 검증한 뒤 차의 분산을 추정한다. 개별 정책의 ESS를 짝의 표본 수로 간주하지 않는다. 근거: https://doi.org/10.1287/ijoc.2023.1273 ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

## 2. 가장 우선할 공개 경쟁·재현 패키지

### 2.1 QComp 2023 Rare Events — 직접 적용 가치가 가장 높다

서지: Roman Andriushchenko, Alexander Bork, Carlos E. Budde, Milan Češka, Kush Grover, Ernst Moritz Hahn, Arnd Hartmanns, Bryant Israelsen, Nils Jansen, Joshua Jeppson, Sebastian Junges, Maximilian A. Köhl, Bettina Könighofer, Jan Křetínský, Tobias Meggendorfer, David Parker, Stefan Pranger, Tim Quatmann, Enno Ruijters, Landon Taylor, Matthias Volk, Maximilian Weininger, Zhen Zhang (2024), Tools at the Frontiers of Quantitative Verification: QComp 2023 Competition Report, TOOLympics Challenge 2023, LNCS 14550, pp. 90–146, Springer. https://doi.org/10.1007/978-3-031-67695-6_4 ; 저자 PDF https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf ; 출판본 https://pure.tue.nl/ws/files/345909314/978-3-031-67695-6_4.pdf . 2023은 대회 이름, 정식 출판은 2024. 재현 묶음은 Carlos E. Budde, Arnd Hartmanns, Enno Ruijters, Matthias Volk, Landon Taylor, Bryant Israelsen, Zhen Zhang (2023), Figshare, https://doi.org/10.6084/m9.figshare.23818395 .

| 자산 항목 | 확인 결과 |
|---|---|
| 획득 | DOI에서 archive 다운로드, 압축 해제, 최상위 README 및 각 도구 README 실행. 대학 데이터 등록정보: https://research.tue.nl/en/datasets/qcomp-2023-competition-report-rare-events-experimental-reproducti/ |
| 규모 | 7개 모델(6 CTMC, 1 비마르코프 stochastic automata), 10개 속성, 5개 도구; 1·5·10·30분 예산. 압축 바이트 및 각 도구 버전 전체: not found. |
| 라이선스 | CC BY 4.0은 최상위 README와 models/에만 적용; FIG·DFTRES의 내부 자료 GPLv3, RAGTIMER MIT, 나머지 내부 도구의 재현 archive 라이선스 정확 조항 not found. 출판 PDF는 데이터/코드 라이선스와 별도. |
| 검증 가능 | 목표 사건의 종류, 시간 제한, multiple paths, 독립·조건부 전이, 점수 자동 도출, 동일 예산 비교, 과소 구간, lower bound와 CI의 구별. |
| 검증 불가 | 자동차 공장 현장 고장률, 수량 BOM·트럭 휴게/배차 모델 정확성, 무조건적 추정기 불편성·실제 coverage. |
| 접근 결함 | DOI 및 Figshare API를 직접 열었으나 이번 환경에서 접근 실패. 대학 등록페이지·논문 본문으로 내용/라이선스 확인. 실제 archive 다운로드·실행·해시 검증은 not found. |

출처: 위 논문 §9 Table 6–8 및 데이터 등록정보 https://research.tue.nl/en/datasets/qcomp-2023-competition-report-rare-events-experimental-reproducti/ .

#### 2.1.1 인스턴스 선택

| 공개 모델 | 규모·대상 속성 | 공개 보고서 참조확률 | TAKT에서 새로 시험할 것 |
|---|---|---:|---|
| forked-cycle-tandem-queue | 3개 대기열, Q2≥6; 재방문·분기 | φ1/φ2 약 9.23e-10, φ3 약 9.00e-8, φ4 약 5.64e-11 | 도크·수송 대기·임계 도달/종료/정상상태 구별 |
| 7nodes-network | 7개 대기열, 비지수 처리 포함, Q7≥30 정상상태 | φ5 약 7.57e-15 | 비마르코프 잔여시간 복원; 시간 내 사건과 동일시 금지 |
| 2react | 2개 반응, 단일 최단경로, 100 시간단위 이내 s2≥80 | φ6 약 3.06e-7 | 알려진 단일 경로 양성 시험 |
| 6react | 6개 반응, 순환, 100 이내 s5=25 | φ7 약 1.70e-7 | 순환 복구·재시도 및 경로 길이 |
| 8react | 8개 반응, 동시 진행, 여러 최단경로, 20 이내 G_bg≥50 | φ8 약 1.20e-6 | 여러 실패 경로, 순서와 점수 선택 |
| HECS | 가상 컴퓨터 시스템 동적 fault tree, 1 이내 top-level event | φ9 약 2.20e-4 | AND/OR, 짧은 실패 경로 |
| MAS | 항공전자 동적 fault tree, 1 이내 top-level event | φ10 약 1.00e-5 | 다중 예비부품·중복 경로 |

수치는 논문 표에서 반올림한 기준값이며 일부는 수치/통계적 참조값이다. 물리 시간은 모형의 시간단위로서 자동차 틱으로 환산되지 않는다. 정확 해석식이 전부 있는 것은 아니다. 원문 §9 Table 7–8 https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf ; 출판본 https://pure.tue.nl/ws/files/345909314/978-3-031-67695-6_4.pdf .

#### 2.1.2 도구의 교차검증 가치와 한계

| 도구 | 알고리즘·지원 모형(대회 당시) | 획득/라이선스 | 검증 및 공개된 결함 |
|---|---|---|---|
| DFTRES | IS Path-ZVA, forcing; DFT/RFT 및 지원 CTMC/MA | 위 Figshare 내부 GPLv3 | DFT에는 효과적이나 아래 φ3 과소 구간; φ4 JANI renewal 계산 실패 |
| FIG | importance splitting RESTART-Pj, fixed effort; IOSA/DFT/RFT | 위 Figshare GPLv3; Carlos E. Budde (2020), TACAS, LNCS 12078, 483–491, https://doi.org/10.1007/978-3-030-45190-5_27 | 자동 점수 생성; DFT의 짧은 지배 경로에서 유용한 점수를 얻지 못해 crude MC 선택 |
| modes | RESTART-Pj, fixed effort; Modest/JANI, DTMC/CTMC/SHA | Figshare 내부; 별도 라이선스 not found. https://www.modestchecker.net/ (원도구 주소, 해당 라이선스는 확인하지 못함) | 7nodes 비마르코프 모형 가능, 짧은 DFT에서는 MC 사용; 특정 구간 불일치 |
| RAGTIMER | 일부 상태공간만 탐색해 신뢰할 수 있는 하한 산출; CRN/CTMC | Figshare 내부 MIT | 하한이 매우 작아 실제 위험의 상한을 제한하지 못하는 사례 |
| StormDftRes | 비수리 DFT/CTMC의 RESTART | Figshare 내부; 해당 archive 라이선스 not found | MAS에서 큰 불일치가 있는 발표 행; 아래 주의 |

출처: §9 Table 6–8 https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf ; 라이선스 구분 https://research.tue.nl/en/datasets/qcomp-2023-competition-report-rare-events-experimental-reproducti/ . 개별 프로그램의 최신 설치 가능성, 최신 릴리스와의 차이, 특정 버그 수정 여부는 not found. 대회 재현 자료를 기준으로 하고 새 버전은 별도 실험한다.

#### 2.1.3 발표된 분산 감소에 대한 간접 비교와 과소·과대 평가 사례

다음은 Table 8 일부의 독립적 해석이다. ±는 논문에서 보고한 명목 95% CI 반폭, 시간은 분, 별표는 custom command 결과이다. 숫자의 원인은 소스 감사로 확정하지 않았고 표의 수치를 소형 테스트의 목표로만 사용한다.

| 속성·예산 | 기준 | 도구·발표 추정 및 반폭 | 판정 교훈 |
|---|---:|---|---|
| φ2, 30분 | 9.23e-10 | DFTRES 9.2e-10 ±3e-14; FIG 9.2e-10 ±2e-11* | 동일 시간이라도 효율 차가 매우 큼. 표 반올림 때문에 기준값 포함 여부를 이 행에서 정확히 판단하지 않는다. |
| φ3, 5분 | 9.00e-8 | DFTRES 8.6e-9 ±1e-9; modes 9.2e-8 ±6e-9* | DFTRES 상한 9.6e-9로 기준의 약 10.7%에 불과; 유한기간 속성을 바꿔 다시 검증해야 함. |
| φ7 | 1.70e-7 | RAGTIMER 하한 약 2.8e-18 | 하한은 점추정도 상한도 아님; 작다고 시스템이 안전하다는 의미가 아님. |
| φ8, 30분 | 1.20e-6 | modes 1.7e-6 ±5e-8* | 기준값을 포함하지 않는 과대 사례. 과소만이 아니라 양쪽 오차를 검사. |
| φ9, 30분 | 2.20e-4 | DFTRES 2.2e-4 ±1e-7; FIG crude MC 2.2e-4 ±5e-6 | 반폭 제곱비 (5e-6/1e-7)^2=2500. 같은 CI 스케일이라는 가정하의 분산 효율 대용치이지 독립 반복에서 측정한 분산감소 2500배라는 주장이 아님. |
| φ10, 10분 | 1.00e-5 | StormDftRes 9.8e-5 ±1e-6 | 원문 표의 약 9.8배 불일치; 오탈자 또는 구현/추정 원인 확인 not found. 자동 합격 금지. |

출처: 원문 Table 8 https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf ; 출판본 https://pure.tue.nl/ws/files/345909314/978-3-031-67695-6_4.pdf . QComp는 기본 설정 결과와 맞춤 설정 결과 차이가 15% 미만이면 기본 설정을, 그 밖에는 참조값에 더 가까운 쪽을 선택하여 표에 보고한다고 밝힌다. 따라서 대회 표를 사전 고정 설정의 반복 coverage로 해석하면 안 된다. [제안] 우리 시험에서는 두 설정을 모두 보존하고 참값을 본 뒤 고른 결과는 탐색으로 분류한다. 기본/맞춤을 선택한 채 평가할 경우 별도 숨긴 인스턴스를 둔다.

### 2.2 QVBS 및 Storm — 독립 oracle 저장소

[발표/공식 문서] QVBS는 원본 모델·JANI 변환본·속성·도구 결과와 실행 환경을 제공하며, 모델/데이터 CC BY 4.0으로 공개한다. DTMC, CTMC, MDP, MA, PTA를 포함한다. 파라미터로 규모 조절이 가능하다. https://qcomp.org/benchmarks/about.html . 2019/2020 QComp는 100개 인스턴스를 사용했고, 이는 QVBS 전체 개수가 아니다. 전체 최신 인스턴스 수 및 바이트: not found. 근거: https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf §1 .

Storm은 PRISM, JANI, 명시적 전이, GSPN 및 DFT 등을 다루는 확률 모형검사기다. https://www.stormchecker.org/ . 정식 논문: The probabilistic model checker Storm (2021 online, International Journal on Software Tools for Technology Transfer), https://doi.org/10.1007/s10009-021-00633-z . 이 논문은 부동소수점, 정확 유리수 및 유리함수 표현을 설명한다. 코드 https://github.com/stormchecker/storm 및 Python 바인딩 https://github.com/stormchecker/stormpy 는 GPL-3.0으로 표시된다. 설치 및 실행 가이드 https://www.stormchecker.org/documentation/usage/running-storm.html ; 매개변수 해 https://www.stormchecker.org/documentation/usage/running-storm-on-parametric-models .

| 항목 | 적용 |
|---|---|
| 획득 | QVBS에서 모델·property·command 다운로드. Storm CLI를 문서대로 설치. 예: storm --prism small.pm --prop 'P=? [ F<=12 fail ]' (우리 제안 명령, 미실행). |
| 규모 | QVBS의 다수 파라미터형 모델, 구체 소형 판은 자체 설계. Storm 패키지 바이트 not found. |
| 검증 | 흡수 플래그 포함한 bounded reachability, 상태 전이확률, 수치 해의 검산. |
| 한계 | 모든 모형·속성에서 정확 모드가 되는 것은 아님. 실수 전이·CTMC·공간폭발·모형 변환의 오차를 따로 처리한다. MDP에서 배차 규칙을 고정하지 않고 min/max 도달확률을 계산하면 정책 위험과 다른 양이 된다. |
| 결함 | 해당 버전에서 우리 속성의 알려진 버그 not found; QComp의 비마르코프 모델 committed action은 JANI 변환 불가라고 보고됨. |

출처: https://qcomp.org/benchmarks/about.html ; https://doi.org/10.1007/s10009-021-00633-z ; https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf §9.2 . 도구 설치와 모델 변환은 미실행. 기존 보고서에 있던 PRISM과 달리 Storm/QVBS의 별도 데이터/라이선스 및 대회 자료를 추가한 것이다.

## 3. 공개 정적 네트워크·블랙박스 확률 벤치마크

### 3.1 Rice University Square Grid Benchmarks

서지: Roger Paredes, Leonardo Dueñas-Osorio (2018.03), Square Grid Benchmarks for Source-Terminal Network Reliability Estimation, Rice University SISRRA 기술 문서. 원문 https://duenas-osorio.rice.edu/sites/g/files/bxs3351/files/2020-02/Readme_Grid_Benchmarks_v1.pdf ; 다운로드 링크를 제공하는 연구실 페이지 https://duenas-osorio.rice.edu/sissra/datasets-and-benchmarks ; recursive decomposition Matlab 예제 https://duenas-osorio.rice.edu/sites/g/files/bxs3351/files/2020-02/Reliability%20of%20Grid%20Networks%20and%20Recursive%20Decomposition%20Algorithms.html .

| 항목 | 확인 |
|---|---|
| 얻는 법 | 연구실 페이지 Benchmark 2 → Grid Benchmarks 다운로드. 문서에 파일 형식, 계산 결과 CSV 경로, 예시 연결 그래프 제공. |
| 크기 | N=3,4,…,10,20,30,…,100의 17개 크기 × 간선 고장 확률 10^-1…10^-5의 5개 = 85 인스턴스(문서에서 계산); N² 노드, 2N(N−1) 간선. 100×100은 10,000노드, 19,800간선. ZIP 바이트 not found. |
| 라이선스 | 페이지가 공개 다운로드를 제공하나 데이터/코드에 관한 명시적 허용 라이선스 not found. 외부 배포 전 확인, 독립적으로 규칙에 따라 망을 생성하는 편이 안전. |
| 정답 종류 | MC 점추정 및 분산·CoV와 SSP 상·하한; 일부 작은 망은 직접 전수열거 가능. 모든 망의 exact value가 제공되는 것은 아님. |
| 검증 | 독립 간선의 여러 절단 경로, 작은 확률의 가중치, 분할 점수, 0-hit/상한 처리, 규모 증가에 따른 비용. |
| 한계 | 정적, 무방향, 독립 링크 실패가 기본. 트럭·재고·시간별 전파 및 공통 충격을 직접 모형화하지 않는다. |
| 알려진 결함 | 매우 희귀한 경우 MC가 불안정하고 큰 망 SSP 상한이 실용적이지 않다는 원저자 경고. 원본 실행코드 전체 및 파일별 버그는 not found. |

출처: 위 PDF §1–4. 논문 표의 N=3,p_edge=0.01에 대한 385,711,900회 CMC 결과는 0.000207, CoV 0.003539, 28,080초(7.8시간)이다. N=100,p_edge=0.01은 445,975회, 추정 0.000168, CoV 0.115460, 같은 예산이다. 이것은 서로 다른 인스턴스의 MC 효율 예시이지 같은 정답의 차이가 아니다. https://duenas-osorio.rice.edu/sites/g/files/bxs3351/files/2020-02/Readme_Grid_Benchmarks_v1.pdf Table 2 . 이번 자체 3×3 oracle 0.00020798597679는 그 문서의 반올림된 MC 결과와 정합적이다.

[확립/유도] 간선 집합 E, 고장 집합 F⊆E, 독립 고장확률 p_e, 연결 단절 지시함수 I_disc를 사용한다.

$$
u_{s,t}=\sum_{F\subseteq E} I_{\rm disc}(F)
\prod_{e\in F}p_e\prod_{e\notin F}(1-p_e).
$$

모두 무차원. 원래 문제 정의 https://duenas-osorio.rice.edu/sites/g/files/bxs3351/files/2020-02/Readme_Grid_Benchmarks_v1.pdf . 3×3이면 간선 12개, 조합 2^12=4096개이므로 exact oracle을 독립 코드로 생성할 수 있다. 100×100은 전수열거 방법을 그대로 확장할 수 없으므로 upper/lower bounds를 사용한다. 독립 가정이 깨지면 위 곱셈은 공동질량함수 P(F)로 대체한다.

### 3.2 RPRepo / Black-box Reliability Challenge 2019

서지: Árpád Rózsás & A. Slobbe (2019), Repository and Black-box Reliability Challenge 2019, 프로젝트 자료/대회. https://gitlab.com/rozsasarpi/rprepo/ ; https://rprepo.readthedocs.io/en/latest/ . 정식 논문 venue: not found. 자료 자체를 인용한다.

| 항목 | 확인 |
|---|---|
| 획득 | GitLab 소스, 공식 reliability problems 문서와 수치/분포, competition result. https://rprepo.readthedocs.io/en/latest/reliability_problems.html ; https://rprepo.readthedocs.io/en/latest/results.html |
| 크기 | Tutorial 3개, challenge set 1의 16개, set 2의 11개(따라서 경쟁 문제 27개, tutorial 3개; RP33은 중복). 각 경쟁 인스턴스 모델 평가 최대 10,000회. 전체 repository의 서로 다른 인스턴스 수/바이트 not found. https://rprepo.readthedocs.io/en/latest/challenge2019_problems.html |
| 라이선스 | 프로젝트 MIT(공식 홈페이지). 원 논문 별도 데이터·유한요소 솔버의 재배포 조건 별도 확인. |
| 검증 | 함수 평가만 허용하는 상황, 숨겨진 실패 조합, 참조 reliability index, 평가 예산, 상이한 실패 경로. |
| 결함·한계 | 일부 반복 계산은 수렴하지 않아 NaN 반환한다고 공식 문서가 경고한다. set 2 제목은 알려진 함수 개수라고 하고 설명 본문은 unknown number라고 적어 있어 자체 API 계약 확인 필요. 원 대회는 종료; 서버 현재 실제 동작/로그 접근 not found. 발표 결과는 참가자 익명화 그래프 및 참조 해 공개, 각 참가자의 모든 독립 반복 raw log not found. |
| 검증 불가 | 정적 함수 검산만으로 DES snapshot 조건부 미래, 품절 기간, 현장 확률은 인증 불가. |

위 출처 및 https://rprepo.readthedocs.io/en/latest/challenge2019_problems.html . [제안] TAKT도 함수/시뮬레이터 평가 API에 query budget을 둔 뒤 정상·실패·NaN/timeout을 구별한다. NaN을 정상으로 조용히 세지 않는다. 동일 P 또는 Q에서 결정적 함수 실패이면, 사건 여부가 불명인 표본의 가중 기여를 포함해 민감도 하·상한을 계산한다.

$$
\widehat p_L=\frac1n\sum_i W_i1\{\text{확인된 실패}\},\quad
\widehat p_U=\widehat p_L+\frac1n\sum_iW_i1\{\text{평가 불명}\}.
$$

이는 각 표본의 가능한 사건기여를 묶은 표본 수준의 브래킷이며 그 자체는 신뢰구간이 아니다. W=1인 MC에도 적용된다. 실제 p의 신뢰 하·상한은 별도 추론이 필요하다. 입력을 고쳐 무조건 성공하도록 만드는 것은 다른 모델이다.

### 3.3 otbenchmark / OpenTURNS — 정적 블랙박스에 대한 자동 회귀 시험

Michaël Baudin, Youssef Jebroun, Elias Fekhari, Vincent Chabridon, otbenchmark (공개 패키지, 2024-10-09 릴리스 메타데이터), https://pypi.org/project/otbenchmark/ ; https://github.com/openturns/otbenchmark ; https://openturns.github.io/otbenchmark/master/ . 공식 문서의 전체 reliability benchmark 예제는 26개 문제를 순회한다. 원 자료 대부분은 RPRepo에서 파생했다. 코드 LGPLv3+ (PyPI), GitHub에 GPL/LGPL 전문 포함; 별도 문제의 원저작권은 출처별 확인한다. OpenTURNS 자체 LGPLv3+ https://github.com/openturns/openturns .

획득: pip install otbenchmark openturns, 또는 소스/공식 예제 Python·Jupyter 다운로드. Python >=3.8이라는 패키지 메타데이터가 있으나 모든 의존성 버전이 동일하게 지원하는지는 not found. 전체 압축크기 not found.

| 예제 | 참조 P_f(공식 문서) | 테스트 |
|---|---:|---|
| RP25 | 4.148566293759747e-5 | 몇몇 기법의 0 추정 문제 |
| RP28 | 1.4532945550025393e-7 | 깊은 꼬리; 매우 좁은 실패 영역 |
| RP107 | 2.92e-7 | 극희귀 영역 |
| RP110 | 3.19e-5 | 비선형 실패 경계 |
| RP111 | 7.65e-7 | 양·음 부호의 여러 꼬리 경로 |
| Four-branch serial system | 0.0022227950661944398 | 복수 실패 경로 |
| R-S | 0.07864960352514257 | 덜 희귀한 sanity check |

출처: https://openturns.github.io/otbenchmark/master/auto_examples/reliability_methods/plot_reliability_benchmark_table.html . 공식 예제는 값을 exact라고 표기하지만 원 논문의 수치 참조/해석값 여부와 문제 정의를 별도 기록한다. 예컨대 OpenTURNS의 별도 Four Branch 예제는 p=6, 표준정규 입력에서 0.004354184의 MC 결과를 내고 위 otbenchmark 값과 다르다. 두 예제의 모든 함수/계수/판정식 동일성 확인 not found; 이름만 같다고 oracle을 공유하면 안 된다. https://openturns.github.io/openturns/latest/auto_reliability/reliability_analysis/plot_four_branch_function.html .

[발표/관찰] otbenchmark의 RP8 공개 실행 예에서 참조 0.0007897927545598118, SubsetSampling 0.00216(3,000 evaluations), FORM-IS 0.0006636229068220883(475 evaluations)이다. 이는 한 번의 문서 예제 결과이며 반복 편향/포함률을 확정하지 않는다. https://openturns.github.io/otbenchmark/master/auto_examples/reliability_methods/plot_reliability_benchmark.html . 문서에서 제공하는 단일 정확도 또는 성능지표에 더하여 독립 반복의 coverage를 산출한다. 특정 패키지 버그 및 우리 환경의 실행 가능 여부 not found.

#### 3.3.1 RP111을 독립 수치 oracle로 만들기

공식 RPRepo는 RP111을 X_1,X_2 독립 표준정규, 성능함수 g=25/2−|X_1X_2|, 참조확률 7.65e-7로 정의한다. https://rprepo.readthedocs.io/en/latest/reliability_problems.html#rp111 .

[직접 유도] 실패 g≤0, c=12.5, Φ 표준정규 CDF, φ 표준정규 밀도이면 조건부 대칭성을 이용하여

$$
p=P(|X_1X_2|\ge c)=4\int_0^\infty\phi(x)[1-\Phi(c/x)]\,dx.
$$

x,c 무차원. 원 문제 식으로부터 유도한 1차원 quadrature oracle이며 이 보고서에서는 수치 적분 실행은 하지 않았다. 양의 사분면 하나에 대한 IS만 수행하면 다른 실패 사분면이 누락되므로 지지집합과 사건별 기여 검산에 사용한다. 이 사분면 분리는 실제 품절 실패 모드를 의미하지 않는다.

### 3.4 정규 공동분포의 꼬리 검산: TruncatedNormal

Zdravko I. Botev (2017), The Normal Law Under Linear Restrictions: Simulation and Estimation via Minimax Tilting, JRSS Series B, 79(1), https://doi.org/10.1111/rssb.12162 ; Botev & Pierre L'Ecuyer (2015), Winter Simulation Conference, https://doi.org/10.1109/WSC.2015.7408180 . 코드: Zdravko Botev, Leo Belzile, TruncatedNormal v2.3 (2024-07-08), CRAN, GPL-3, https://cran.r-project.org/web/packages/TruncatedNormal/index.html ; https://lbelzile.github.io/TruncatedNormal/ .

획득: R에서 install.packages("TruncatedNormal"), CRAN 소스 또는 GitHub. R 패키지 소스/도움말, 바이너리, 예제; 바이트 및 정확한 예제 개수 not found. 문서는 절단 다변량 정규·Student 분포 표본 생성, (quasi-)MC 적분 및 이론적 상한을 설명한다. https://search.r-project.org/CRAN/refmans/TruncatedNormal/html/TruncatedNormal-package.html . 상한이 실제 확률오차의 신뢰구간인지 문서의 정의를 개별 확인한다. 다른 분포, 경로의 이산 이벤트, 임의 상관 copula 및 블랙박스 DES를 이 코드가 검증하는 것은 아니다. 최신 구체 버그 not found; 보고된 이슈 경로 https://github.com/lbelzile/TruncatedNormal/issues .

[제안] 공동 충격으로 상관된 정규 잠재 부하를 쓰는 경우, 선형 임계 예제에서 원분포 Σ와 변경분포 Σ의 정확 likelihood ratio를 교차검증한다. 특히 Σ의 비대각 원소를 삭제한 독립 근사가 실제 정답인지 별도로 판정한다. QMC 점의 의존성 때문에 단순 IID 표본오차식을 적용하지 않고 독립 난수화 반복을 사용하거나 보증된 계산구간을 사용한다. 공개 자료는 정규 모형 검산에만 해당한다.

## 4. 동적 재고 및 실험 관리용 공개 도구

### 4.1 Stockpyl — 생산재고·공급 중단의 의미 검산

Lawrence V. Snyder (2023, 패키지 권장 인용), Stockpyl, https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ ; 기술 근거 Snyder & Shen (2019), Fundamentals of Supply Chain Theory, 2nd ed., 문서에서 교재 예제와 연결 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html . 코드 MIT.

| 항목 | 확인·활용 |
|---|---|
| 획득 | pip install stockpyl; 공식 문서와 데이터 JSON, load_instance로 불러옴. https://stockpyl.readthedocs.io/en/latest/api/other/instances.html |
| 규모 | 문서에는 1노드 및 3노드 직렬 모형, 여러 품목/BOM, 교재 Example 9.3 및 6.1을 포함. 전체 JSON 인스턴스 수·압축크기 not found. 코드 MIT; 외부 교재 원문 권리 별도. |
| 가능한 검증 | 수요, 재고, 운송 중 상태, 주문/입고/출고 순서, 2상태 공급 중단, 복구 확률, multi-echelon 재고의 비용/서비스 측정. |
| 알려진 차이·결함 | 일반적 주문 우선 모형과 달리 수요를 관측하고 주문한다; lead time 보정 필요. 명시적 중단 상태 목록 E는 길이가 부족하면 반복 사용한다. 저장 state_vars는 load_instance 기본값에서 무시한다. 이들 동작은 문서화된 것이므로 버그라고 단정하지 않으나 snapshot 및 horizon 시험에서 주의. |
| 불가능 | TAKT 트럭 경로, EU 운전규정, 도크·작지 상태의 정확 복제, 실제 희귀확률 또는 IS/분할 불편성은 이 라이브러리 하나로 검증 불가. |

출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/api/datatypes/disruption_process.html ; https://stockpyl.readthedocs.io/en/latest/api/other/instances.html ; https://pypi.org/project/stockpyl/ .

[확립/문서] 중단 종류 OP 주문 정지, SP 출하 정지, TP 운송 정지, RP 입고 정지를 구별한다. 원인 하나라도 물류망의 상태전이 영향이 다르다. 2상태 중단은 α=P(down_{t+1}|up_t), β=P(up_{t+1}|down_t)이고 단위는 period당 조건부 확률(무차원)이다. α,β>0인 2상태 정상상태 down 비중은 α/(α+β)이다. 공식 API 예제 α=0.1, β=0.3이면 down=0.25. https://stockpyl.readthedocs.io/en/latest/api/datatypes/disruption_process.html . 초기 정상에서 12기간 내 연쇄품절 first-hit 확률은 이 정상상태 비중과 전혀 다른 양이다. §6의 동적 예제는 이 전이 구조를 사용하되 Stockpyl 원본 인스턴스를 돌린 결과가 아니다.

문서 Example 9.3은 수요 2000/period, α=0.04, β=0.25, base-stock=8000, 10,000 periods 예제를 제공한다. 이 값은 교재 예제이고 현장 추정치 아님. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html . [제안] 유형별 상태가 바뀌는 틱에 처음 실패한 공장과 하류 공장의 순서를 검사할 때 동일한 event contract를 별도로 작성한다. 반복되는 E 리스트를 실제 독립 고장으로 오해하지 않는다.

### 4.2 SimOpt — 공유 기준판, 반복 실험, 보류 평가 실행 규약

David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), SimOpt: A Testbed for Simulation-Optimization Experiments, INFORMS Journal on Computing 35(2), 495–508. https://doi.org/10.1287/ijoc.2023.1273 . 논문 재현 소스 https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 ; 현재 공개 코드 https://github.com/simopt-admin/simopt ; https://pypi.org/project/simoptlib/ .

| 항목 | 확인 |
|---|---|
| 획득·라이선스 | pip install simoptlib 또는 master clone. PyPI MIT; 논문 스냅샷의 라이선스 전문은 따로 확인. 검색 시 PyPI의 Python 범위 >=3.11,<3.14; 과거 Python3.9 환경이라면 분리 가상환경 또는 지원 버전 선택 필요. |
| 규모 | 다수의 model/problem/solver, 실험 예제; 이번 조사에서 전체 개수 및 파일 바이트 not found. (s,S) 단일 재고 및 FACSIZE 다중 시설 모형을 확인. |
| 검증 | MRG32k3a streams/substreams/subsubstreams, common random numbers, 독립 macroreplications, bootstrap, 평가 횟수 예산과 post-processing을 분리하는 실험 구조. |
| 한계 | 자체적으로 희귀사건 가속기의 불편성·coverage를 보증하지 않는다. bootstrap을 독립 뿌리/짝이 아닌 자손 단위로 하면 안 된다. |
| 알려진 결함·제약 | 공식 README/PyPI가 development branch의 버그 가능성, 구 MATLAB 미지원이라고 밝힌다. 해당 문제의 known exact optimum은 아래처럼 제공되지 않는 사례가 있다. 우리 환경 실행 검증 not found. |

출처: 위 논문, https://pypi.org/project/simoptlib/ ; https://simopt.readthedocs.io/en/development/models/sscont.html ; https://simopt.readthedocs.io/en/latest/models/facilitysizing.html .

(s,S) 예제의 시간단위는 일, 지수 수요 평균 μ=100, Poisson lead time 평균 θ=6일, 초기 예제 및 5일 event ledger 제공; 목표 재고 부족률 ≤10%는 수요 미충족분의 비율이며 전체 경로에서 한 번 이상 부족한 확률이 아니다. 최적해 문서상 unknown. https://simopt.readthedocs.io/en/development/models/sscont.html . FACSIZE-2는 재고 부족하지 않을 확률을 최대화하는 시설용량 문제, 기본 3시설 및 설치비용 예산 500(모형 내부 단위), 최적해 not found. https://simopt.readthedocs.io/en/latest/models/facilitysizing.html . [제안] 이를 확률 추정기와 정책 최적화기 평가를 구분하는 외부 모형으로만 사용한다.

### 4.3 pyTAMS — 저장·복원 구조를 비교할 후보

Lucas Esclapez 등, pyTAMS (공개 패키지 v1.0.0, 2025-12-04 릴리스 메타데이터), https://pypi.org/project/pytams/1.0.0/ ; https://github.com/nlesc-eTAOC/pyTAMS . 코드 Apache-2.0 계열(Apache Software License 표기); Python ≥3.10; 베타 분류. 이전/관련 모듈 https://github.com/nlesc-eTAOC/pyREVS 는 Apache-2.0으로 표시되고 AMS/TAMS를 대상으로 한다. 두 저장소의 버전 연속성·정확한 릴리스 매핑은 not found.

획득: pip install pytams 또는 공식 Git clone 후 python -m pip install .; 공식 PyPI 문서상 예제는 PyPI 배포에서 바로 이용하기 어렵기 때문에 Git 저장소에서 얻는 편을 권한다. 모형 예제 수·배포 바이트·알려진 구체 버그 not found. 지점: 동적 상태 복제, 고차원 경로 메모리 구조, finite-time trajectory rare event 샘플링의 구현 비교. 단, 원 모델은 대기행렬·물류 DES가 아니라 동역학 시스템을 위한 범용 구성이고 이산 동점, 동시 물류 이벤트, 불완전 snapshot의 정확성은 별도 검증한다. 동명 별개 저장소를 섞지 않는다. 원출처: https://pypi.org/project/pytams/ ; https://github.com/nlesc-eTAOC/pyREVS .

## 5. 관측 데이터의 역할과 빈칸

모형검증과 모집단 보정은 다르다. 실제 자동차 인바운드 고장/품절 전체 경로 데이터의 공개본을 찾기 위해 automotive plant shortage, inbound logistics disruption, supplier failure, production interruption, exposure, public dataset 등을 검색했다. 이번 범위에서는 판별 실제 공동법칙 및 아래 요구의 원자료 not found.

다만 미국 Spartanburg 유형 판의 외생 날씨 충격 후보로 NOAA NCEI Storm Events Database를 사용할 수 있다.

| 항목 | 내용 |
|---|---|
| 제공자·획득 | NOAA NCEI, https://www.ncei.noaa.gov/access/storm-events-database/ ; 연도별 CSV 디렉터리 https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ |
| 크기·기간 | 검색된 공식 페이지는 1950-01부터 2026-07까지라고 표기. 파일 업데이트 시점별 변화 가능; 이번 조사에서 고정 스냅샷의 행 수·바이트 not found. |
| 단위 | 발생·종료 시각, event_id, episode_id, 장소 등을 갖는 사건 데이터. episode 단위로 여러 이벤트를 묶을 수 있다. 필드 문서 https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/Storm-Data-Bulk-csv-Format.pdf (본문 검색으로 확인, 별도 PDF 이미지 확인은 not found). |
| 라이선스 | 공식 무료 데이터 접근; 개별 제3자 기록의 재배포 조건 및 이 스냅샷 라이선스 문구 not found. NOAA 문서의 출처·면책을 유지. |
| 검증 | 미국 일부 지역의 실제 기상 이벤트 시간·공통 에피소드 정의 후보. |
| 결함 | NOAA FAQ는 심각 사건 중심 수집, 외부 정보가 미검증일 수 있으며 정확성 보장하지 않는다고 설명. https://www.ncei.noaa.gov/access/storm-events-database/faq |
| 불가능 | 해당 기상 사건이 특정 자동차 공장의 도로 폐쇄·부품 미도착·라인정지로 이어졌는지, 노출 없는 날·운용시간, 유럽·일본·한국의 동질적 모집단을 확인하지 못함. |

[제안] 기상 이벤트를 공장 outage로 바로 치환하지 않고 공장·도로 exposure와 연결한 조건부 입력 모형 P(hazard), P(facility disruption|hazard), P(A|disruption)으로 분리한다. P(hazard)조차 같은 지역·계절·관측 방식에 대한 분모를 확정한 뒤 추정한다. 유한기간 배치 위험을 보고하려면 다음 실제 자료가 필요하다.

| 자료 필요 조건 | 현재 상태 |
|---|---|
| 공급망·운행 경로의 버전과 유효기간, BOM·리드타임·재고 | 전체 공개 자료 not found |
| 고장 원인별 발생수 및 정상·정지 노출시간/운행 횟수 | not found |
| 출고·도착·수리·회복 및 작업지시 일치 키 | not found |
| 공통 충격 ID, 실제 공동분포와 미발생 기록 | not found |
| 사건이 없는 연속 관측 기간, 검열·보고 누락 규칙 | 자동차 판별 not found |
| 정책별 운영 결과와 재고·배차 교란 통제 | not found |

빈칸을 인위 고장 균등 과표집이나 다른 산업의 발생률로 채우지 않는다. 기준: 입력/모형 불확실성 구별 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

## 6. 새 독립 실행: 공개 망과 동적 전이의 exact oracle에서 MC·IS·분할 비교

이번 섹션의 수치와 알고리즘 선택은 자체 계산·실험이다. 선행 webgpt.md의 4단계 독립/공통충격 예제를 복사하지 않았다. **G와 D는 소형 검산이며, 전체 DES 및 외부 패키지 재현은 아니다.**

### 6.1 시험 G: Rice 3×3 공개 격자망의 exact 버전

Rice 문서의 3×3 격자 모양, 대각 정점 1과 9(코드에서는 0과 8), 간선당 독립 고장 p_e=0.01을 사용한다. 문서 https://duenas-osorio.rice.edu/sites/g/files/bxs3351/files/2020-02/Readme_Grid_Benchmarks_v1.pdf Figure 2, Table 2 . 입력은 파일을 복사하지 않고 규칙에 따라 생성하였다.

간선 12개, 고장 집합 4096개를 열거한다. 고장 간선수 k에서 s-t 단절인 집합 개수 c_k는 직접 열거 결과 다음과 같다.

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| c_k | 0 | 0 | 2 | 28 | 161 | 480 | 758 | 744 | 489 | 220 | 66 | 12 | 1 |

$$
p_G=\sum_{k=0}^{12}c_k(0.01)^k(0.99)^{12-k}
=\frac{207985976790537805993}{10^{24}}
=0.0002079859767905378 .
$$

E0. G의 시간은 간선 상태를 공개하는 12회의 순서이지 물리시간이 아니다. 고장간선 수 1→2→최종 단절을 splitting level로 삼는다. 간선 수 2 이상이 단절의 필요조건이지만 충분조건이 아니므로 점수의 한계를 평가할 수 있다.

### 6.2 시험 D: 유한기간 연쇄품절의 2상태 고장·복구 예제

Stockpyl의 2-state disruption process https://stockpyl.readthedocs.io/en/latest/api/datatypes/disruption_process.html 에 착안해 별도로 만든 예제. 2개 공장 중 upstream이 공급중단 1기간째부터 품절, downstream은 2기간분 완충재고를 소진해 3기간째 품절한다고 가정한다. 기간 종료마다 up이면 완충재고가 가득 복구된다는 강한 단순화, 수요는 항상 존재, 전파 지연·수리시간은 오직 Markov 상태로 표현한다. 이 물리 가정은 실제 Stockpyl 또는 TAKT의 코드 설명이 아니다.

초기 up, T=12 기간, α=0.005 (정상일 때 다음 기간 중단), β=0.9 (중단일 때 다음 기간 복구). 기간은 임의 단위이며 30초 틱과 연결하지 않는다. 연속 3회 down이 처음 발생하면 연쇄사건. 상태는 r=0,1,2,3+ (연속 down 및 흡수 실패). 확률행벡터 v=(v_0,v_1,v_2,v_F), v(0)=(1,0,0,0).

$$
\begin{aligned}
v'_0&=(1-\alpha)v_0+\beta(v_1+v_2),\\
v'_1&=\alpha v_0,\quad v'_2=(1-\beta)v_1,\\
v'_F&=v_F+(1-\beta)v_2 .
\end{aligned}
$$

12회 유리수 전개:

$$
p_D=\frac{5094321470370526453359}{10240000000000000000000000}
=0.0004974923310908717.
$$

E0. splitting level은 연속 down 횟수 1→2→3의 최초 도달. 어떤 경로는 up으로 복구한 뒤 다시 실패할 수 있으므로 level 통과 후 계속 조건부 전이를 생성한다. 시간을 복사하지 않거나 수리 확률을 무조건 다시 독립화하면 다른 사건이 된다.

### 6.3 추정기 계약, 분모 및 ESS

공개 이론적 근거: Beck & Zuev (2015) https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; QComp §9 https://doi.org/10.1007/978-3-031-67695-6_4 . 아래 설정·검산 수치는 [자체].

MC는 N개 독립 전체 경로의 Y_i=1(A) 평균:

$$
\widehat p_{MC}=\frac1N\sum_iY_i,\quad
\operatorname{Var}(\widehat p_{MC})=p(1-p)/N .
$$

G의 IS는 모든 간선 q=0.15 독립 고장으로 표집, 원래 p=0.01. k는 고장 간선수.

$$
W_G=(0.01/0.15)^k(0.99/0.85)^{12-k}.
$$

D의 IS는 α_Q=0.12, β_Q=0.4로 변경. z_t=down이면 1, up이면 0; 원래 조건부 down 확률 a_t는 직전 up이면 α, 직전 down이면 1−β, 가속 b_t도 같은 방식으로 α_Q 및 1−β_Q를 사용한다.

$$
W_D=\prod_{t=1}^{12}(a_t/b_t)^{z_t}
[(1-a_t)/(1-b_t)]^{1-z_t},\quad
\widehat p_{IS}=\frac1N\sum_i W_iY_i .
$$

D는 첫 실패 뒤에도 원래/제안 분포에 따른 후속 12기간까지의 비율을 모두 계산한다. 정확히 같은 전체 경로 사건에 대한 IS이며, 첫 도달에서 멈추는 구현도 올바른 정지경로 비율을 쓰면 가능하다. 모두 양의 전이 확률이 있으므로 두 제안은 이 시험에서는 지지집합을 보존한다. ESS의 통상적인 진단:

$$
ESS_W=\frac{(\sum_i W_i)^2}{\sum_i W_i^2},\quad
ESS_A=\frac{(\sum_i W_iY_i)^2}{\sum_i(W_iY_i)^2}.
$$

분모 0이면 ESS_A 미정의(또는 명시적으로 0-hit 플래그), W 무차원, ESS는 명목 경로 수에 대한 가중 기여 집중도. ESS는 독립 표본 수나 CI 포함률 보증이 아니다. 이 시험은 재현 코드를 간단하게 두기 위해 ESS 수치 집계는 하지 않았다(not found); 별도 대형판의 필수 로그로 권한다. ESS 진단의 해석 한계: https://doi.org/10.1111/insr.12500 (선행 보고서와 중복이나 해당 최소 공식의 출처).

분할은 각 캠페인 M=128개 particle, level j마다 최초 도달 성공 수 K_j와 성공 상태를 복제하여 다음 level을 원래 확률법칙으로 생성한다. 0개 성공이면 전체 캠페인 0이며 제외하지 않는다. 세 level의 fixed effort 추정은

$$
Z_g=\prod_{j=1}^{3}\frac{K_{gj}}{128},\qquad
\widehat p_{split}=\frac1{20}\sum_{g=1}^{20}Z_g .
$$

g는 독립 캠페인, j는 level, K는 해당 캠페인의 level 통과 입자 수. 자손 128개가 독립 전체 경로 128개라는 뜻은 아니다. 동점 규칙은 고정 level의 >=, 분기는 그 level 최초 통과 상태와 시간을 보존하며, 미래 난수는 새로 생성한다. 동일 성공 부모를 여러 번 선택할 수 있다. FIG fixed effort 계열의 공개 비교 https://doi.org/10.1007/978-3-030-45190-5_27 .

### 6.4 실험 설계

| 항목 | 설정 |
|---|---|
| 환경 | Python, NumPy 2.3.5, SciPy 1.17.0, numpy.random.default_rng(32032), PCG64 기본. 두 모델과 방법을 코드 순서대로 순차 실행. |
| 외부 반복 | 각각 R=400개 독립 평가 반복(시뮬레이터 물리 판이 아닌 난수 반복). |
| MC/IS | 외부 반복마다 N=20×128=2560개의 전체 경로; 원분포 MC는 양측 95% Clopper–Pearson. IS는 가중 사건 기여의 t 근사 95% 구간. |
| splitting | 외부 반복마다 G=20개 독립 캠페인, 각 level M=128. 20개 캠페인 평균의 t 근사 95% 구간. |
| 가속 파라미터 | 위에서 고정한 예시 α_Q,β_Q,q, level. 실제 숨긴 시험으로 튜닝하지 않았으나 이 연구자가 선택한 모형 특화 설정이므로 일반화/외부 holdout 성능 미확인. |
| 비용 | 독립 전체 경로 12회 난수 전이 또는 간선 공개. split은 실제 활성 경로에 대한 난수 전이 횟수; 복제·정렬·로그·컴퓨터 시간은 포함 안 함. 실제 벽시계 효율 not found. |

[자체] 측정 정의: 외부 반복 i=1,…,R, 참값 p*, 추정치 \hat p_i 및 구간 [L_i,U_i].

$$
B_{rel}=(\overline{\hat p}-p^*)/p^*,\quad
V=\frac{\sum_i(\hat p_i-\overline{\hat p})^2}{R-1},
\quad
RRMSE=\frac{\sqrt{R^{-1}\sum_i(\hat p_i-p^*)^2}}{p^*}.
$$

$$
Cov=\frac1R\sum_i1\{L_i\le p^*\le U_i\},\quad
Umiss=\frac1R\sum_i1\{U_i<p^*\},\quad
VR=V_{MC}/V_{alt},\quad
E_{work}=\frac{V_{MC}C_{MC}}{V_{alt}C_{alt}} .
$$

C는 외부 반복당 평균 활성 전이 횟수. 모든 확률·비율·VR은 무차원, V는 확률 제곱, C는 전이 횟수. Coverage는 400개 외부 반복이 분모이고, 하나의 실행에 든 자손 수가 아니다. Clopper–Pearson 기준의 출처 Bai & Lam (2025), Journal of Applied Probability 62(1), 84–110, https://arxiv.org/abs/2305.02434 .

### 6.5 실제 실행 결과

모든 값은 이 채팅에서 직접 실행한 아래 코드를 반올림하여 기록한 것이다. 외부 자료에서 발표된 수치가 아니다. 모형 출처 G: Rice https://duenas-osorio.rice.edu/sites/g/files/bxs3351/files/2020-02/Readme_Grid_Benchmarks_v1.pdf ; D: Stockpyl 전이 구조 https://stockpyl.readthedocs.io/en/latest/api/datatypes/disruption_process.html .

| 모형 | 방법 | 평균 추정 p | 상대편향 | RRMSE | 95% 포함률 | 상한 과소율 | 0 추정율 |
|---|---|---:|---:|---:|---:|---:|---:|
| G | MC | 2.1386719e-4 | +2.83% | 136.47% | 98.75% | 0.0% | 57.5% |
| G | IS | 2.0819848e-4 | +0.10% | 17.41% | 94.75% | 4.25% | 0.0% |
| G | split | 2.1085584e-4 | +1.38% | 47.54% | 89.50% | 10.50% | 0.0% |
| D | MC | 5.1660156e-4 | +3.84% | 89.04% | 99.50% | 0.0% | 28.5% |
| D | IS | 4.9859841e-4 | +0.22% | 6.77% | 93.50% | 3.50% | 0.0% |
| D | split | 4.9750376e-4 | +0.0023% | 12.46% | 93.50% | 5.50% | 0.0% |

| 모형·방법 | 경험 분산 V | 평균 전이 C | 분산비 VR | 전이 예산 정규화 효율 E_work |
|---|---:|---:|---:|---:|
| G MC | 8.0729128e-8 | 30,720 | 1 | 1 |
| G IS | 1.3142678e-9 | 30,720 | 61.43 | 61.43 |
| G split | 9.7945892e-9 | 51,545.06 | 8.24 | 4.91 |
| D MC | 1.9633645e-7 | 30,720 | 1 | 1 |
| D IS | 1.1356497e-9 | 30,720 | 172.88 | 172.88 |
| D split | 3.8518069e-9 | 54,626.48 | 50.97 | 28.67 |

판정:

- MC의 높은 CP coverage와 많은 0 추정은 동시에 가능하다. 0 추정이 안전을 입증하지 않는다.
- G split에서 평균편향이 작고 전이 효율은 4.91배 좋아졌지만 42/400회에서 참확률이 신뢰상한보다 높았다. 이 구간을 배포하면 안 된다. 점수, 입자수, 독립 캠페인 수 및 구간 방법을 바꿔 새 독립 평가를 실시해야 한다.
- D split도 22/400회 상한 과소, D IS는 14/400회 상한 과소. G IS는 17/400회. 이 결과를 95% 구간이 엄밀히 보장되었다고 선언하지 않는다. 400회의 표본 불확실성도 평가해야 한다. 예컨대 G split의 89.5% 관측 coverage는 명목 95%보다 낮으며 선행 보고서 예시 운영 하한 0.90을 입증하지 못한다. 통계적으로 최소 0.90 미달을 확정하려면 별도 상한 검증이 필요하므로 엄밀한 판정은 **현재 설정 채택 거부/추가 검증**, 추정기 불편성 자체의 반증이 아니다.
- D는 시간축이 있고 같은 고장이 연속되며 회복도 가능하다. 복제 시 시간과 연속상태를 빠뜨리면 정확 oracle과 어긋난다. 더 복잡한 잔여 수리/공통충격의 실제 로그까지 확인하는 시험은 not found.
- 가속 설정 선택, 예산·모형 크기·판정 기준은 연구자의 제안이다. 비슷한 난수와 모형을 사용하는 내부 반복이고 숨겨진 외부 인스턴스 재현은 수행하지 않았다.

### 6.6 재현 코드 전체

다음은 이 채팅의 독립 실험을 재생하는 Python 코드이다. NumPy 2.3.5/SciPy 1.17.0, 시드 및 방법 실행 순서 유지. Python minor version은 별도로 기록하지 못했다. 원격 Rice 자료·Stockpyl 소스는 가져오지 않고 문서에서 명시된 망의 구조와 확률 전이를 독립 구현한다. 외부 라이브러리 설치 후 복사 실행 가능. 실제 Git 저장소에는 이 보고서 외에 코드를 별도 파일로 추가하지 않는다.

~~~python
import numpy as np
import scipy
from scipy.stats import beta as bd, t as td
from fractions import Fraction as F

R, G, M = 400, 20, 128
N = G*M
rng = np.random.default_rng(32032)

edges = [(i,j) for i in range(9) for j in (i+1,i+3)
         if j<9 and (j==i+3 or (j==i+1 and i//3==j//3))]
fail = np.zeros(1<<len(edges), bool)
count = np.zeros(len(fail), int)
for mask in range(len(fail)):
    count[mask] = mask.bit_count()
    reach = {0}
    for _ in range(9):
        for k,(i,j) in enumerate(edges):
            if not (mask>>k)&1 and (i in reach or j in reach):
                reach.update((i,j))
    fail[mask] = 8 not in reach

def grid_exact(p):
    return sum((p**int(k)*(1-p)**(12-int(k))
                for k in count[fail]), F(0))

def dynamic_exact(a,b,T=12):
    x = [F(1), F(0), F(0), F(0)]
    for _ in range(T):
        x = [x[0]*(1-a)+(x[1]+x[2])*b,
             x[0]*a, x[1]*(1-b), x[3]+x[2]*(1-b)]
    return x[3]

pgrid = grid_exact(F(1,100))
pdyn = dynamic_exact(F(1,200), F(9,10))
print(np.__version__, scipy.__version__)
print(pgrid, float(pgrid), pdyn, float(pdyn))
print(np.bincount(count[fail], minlength=13))

def summarize(est,lo,hi,p,work):
    return dict(mean=est.mean(),
                relbias=(est.mean()-p)/p,
                variance=est.var(ddof=1),
                rrmse=np.sqrt(np.mean((est-p)**2))/p,
                coverage=np.mean((lo<=p)&(hi>=p)),
                under=np.mean(hi<p),
                zero=np.mean(est==0),work=np.mean(work))

def ci_mc(y):
    k=y.sum(axis=1); n=y.shape[1]; e=k/n
    lo=np.where(k==0,0,bd.ppf(.025,k,n-k+1))
    hi=np.where(k==n,1,bd.ppf(.975,k+1,n-k))
    return e,lo,hi

def ci_t(y):
    e=y.mean(axis=1)
    se=y.std(axis=1,ddof=1)/np.sqrt(y.shape[1])
    d=td.ppf(.975,y.shape[1]-1)*se
    return e,np.maximum(e-d,0),np.minimum(e+d,1)

def grid_mc(q):
    p=.01
    mask=np.zeros((R,N),np.int32)
    for j in range(12):
        mask|=(rng.random(mask.shape)<q).astype(np.int32)<<j
    y=fail[mask]
    if q==p:
        return ci_mc(y)
    k=count[mask]
    w=(p/q)**k*((1-p)/(1-q))**(12-k)
    return ci_t(w*y)

def dyn_mc(aq,bq):
    a,b=.005,.9
    run=np.zeros((R,N),np.int16)
    y=np.zeros(run.shape,bool)
    w=np.ones(run.shape)
    for _ in range(12):
        old=run>0
        q=np.where(old,1-bq,aq)
        p=np.where(old,1-b,a)
        down=rng.random(run.shape)<q
        w*=np.where(down,p/q,(1-p)/(1-q))
        run=np.where(down,run+1,0)
        y|=run>=3
    return ci_mc(y) if (aq,bq)==(a,b) else ci_t(w*y)

def split(kind):
    shape=(R,G,M)
    time=np.zeros(shape,np.int16)
    state=np.zeros(shape,np.int32)
    alive=np.ones((R,G),bool)
    prod=np.ones((R,G))
    work=np.zeros(R,np.int64)
    for lev in [1,2,3]:
        success=np.zeros(shape,bool)
        # For this executed instance the third stage has active particles.
        # A general implementation should explicitly check terminal success
        # before a stage starts (including when every particle is at T).
        for _ in range(12):
            active=(time<12)&(~success)&alive[:,:,None]
            if not active.any(): break
            work+=active.sum(axis=(1,2))
            u=rng.random(int(active.sum()))
            old=state[active]
            if kind=='grid':
                state[active]=old|((u<.01).astype(np.int32)
                                   <<time[active])
                time[active]+=1
                success=(count[state]>=lev) if lev<3 else (
                    (time==12)&fail[state])
            else:
                state[active]=np.where(
                    u<np.where(old>0,.1,.005),old+1,0)
                time[active]+=1
                success=state>=lev
            success &= alive[:,:,None]
        hits=success.sum(axis=2)
        prod*=hits/M
        alive &= hits>0
        if lev<3:
            order=np.argsort(~success,axis=2,kind='stable')
            pick=(rng.random(shape)*hits[:,:,None]).astype(np.int32)
            parent=np.take_along_axis(order,pick,axis=2)
            state=np.take_along_axis(state,parent,axis=2)
            time=np.take_along_axis(time,parent,axis=2)
    return ci_t(prod),work

for name,p,mc,isf in [
    ('grid',float(pgrid),lambda:grid_mc(.01),lambda:grid_mc(.15)),
    ('dyn',float(pdyn),lambda:dyn_mc(.005,.9),lambda:dyn_mc(.12,.4))]:
    m=summarize(*mc(),p,N*12)
    i=summarize(*isf(),p,N*12)
    spl,work=split(name)
    s=summarize(*spl,p,work)
    for lab,z in zip(['MC','IS','split'],[m,i,s]):
        print(name,lab,z,'vr',m['variance']/z['variance'],
              'work efficiency',
              m['variance']*m['work']/(z['variance']*z['work']))
~~~

코드의 현재 특수 모형에서는 level 1과 2가 시간 순서대로 최초 도달한다. 범용 구현에 옮길 때 모든 particle이 종료시점에 이미 존재하는 경우에도 level 성공 판정을 해야 하며, 위 프로토타입은 이를 일반적으로 보장하는 코드가 아니다. 초기 단계와 단계 시작에서 성공 플래그를 평가하는 별도 테스트가 필요하다. 동일 seed가 다른 NumPy 버전에서도 bit-for-bit 재현될 것이라고 단정하지 않는다.

## 7. 공개 자료에서 TAKT 보류판으로 이어지는 재현 프로토콜

### 7.1 검증 인스턴스 매트릭스

아래는 [제안]이다. 목표값과 원래 확률법칙을 파일로 묶고 자료 소유자가 명시한 라이선스를 보존한다. 동일 원 자료의 단순 변형은 독립 외부 데이터로 과장하지 않는다.

| 단계 | 자료 | 고정할 대상 | 공개 자료가 검증하는 것 | 합격의 범위 |
|---|---|---|---|---|
| A0 | RPRepo/otbenchmark, R-S·RP111·RP28 | 입력 분포·실패함수·reference type | LR, multi-mode, NaN, 입력 support | 정적 추정기 |
| A1 | Rice 3×3 및 exact 4×4 일부 | edge law·s,t·실패 집합·확률 정답 | 연결 구조와 절단 경로 | 정적 oracle |
| A2 | Stockpyl에서 파생한 §6 D 및 추가 재고 소형망 | 초기상태·T·BOM·수요·공급·고장복구 | bounded first-hit, replay와 LR | 소형 동적 모형 |
| A3 | QComp forked-cycle-tandem-queue 및 HECS/MAS | 원 모델·속성·version·예산 | 도구 간 결과/과소/과대, 구간 | 공개 외부 모델 |
| A4 | QVBS/Storm에 옮긴 숨긴 소형 TAKT | 작은 상태공간, 정책 고정, 정확 도달확률 | 실제 엔진 이벤트 순서·도약·기억 상태 | 엔진 어댑터 |
| A5 | 훈련 전용 TAKT 판 | 점수·제안분포·분할 level 학습 | 방법 선택 | 탐색만 |
| A6 | 보류 대형 TAKT 판·시드 | 동결된 설정과 독립 짝, 동일 horizon | MC/IS/split 교차 비교 및 계산비용 | 모형 내 확률; 참값 없으면 제한 |
| A7 | 외부 운영 관측 | 모집단·노출·사건별 실제 가중치 | 분포·현실 타당성 | 실제 운용 위험; 현재 not found |

근거 URL: https://rprepo.readthedocs.io/en/latest/ ; https://openturns.github.io/otbenchmark/master/ ; https://duenas-osorio.rice.edu/sissra/datasets-and-benchmarks ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://doi.org/10.6084/m9.figshare.23818395 ; https://qcomp.org/benchmarks/about.html ; https://www.stormchecker.org/ ; https://doi.org/10.1287/ijoc.2023.1273 .

보류 판을 선정할 때 해당 공장형태·규모·공통충격/희귀모드가 훈련과 중복되는지 점검한다. 판 수는 사용자 승인 not found. 예시로 Leipzig 및 일부 판에서 훈련하고 Mikawa/Asan 등 일부 토폴로지를 보류하되 판 이름만으로 독립성이 보장되지는 않는다. 동일 도로 날씨·원인·seed를 공유한 판의 비교는 군집으로 관리한다. 구체 holdout split은 제안이며 아직 수행하지 않았다.

### 7.2 숫자 판정 및 불합격 기준

[제안] 선행 보고서의 허용 편향·coverage 조건을 이어받되 여기서는 외부 자산의 참값 등급과 일치하는지 먼저 확인한다.

- E0의 exact 확률은 전수열거 또는 독립 정밀 계산으로 고정. E1 참조가 [a,b]로만 주어지면 추정 CI가 이를 교차하는지 기록하고 임의 중앙값을 exact로 만들지 않는다. E2 통계 참조는 자체 분산과 오차를 반영한다.
- 사건·기간·모집단이 동일하지 않거나 확률비 누락/지지집합 위반/복제 상태 누락/0-run 삭제가 있으면 통계 효율과 무관하게 거부.
- 독립 외부 반복의 coverage 및 과소 상한 비율에 정확 이항 구간을 적용한다. 명목 95% 구간, 허용 최소 coverage 0.90 및 과소 상한 비율 0.05 등은 사전 등록할 예시 운영 기준이고 업계 강제 표준 not found. 통계적 확인은 반복 수/동시 검정 수를 반영한다.
- 참조를 보며 방법을 고른 QComp 표처럼 default/custom 둘 중 더 가까운 값을 사후 채택하는 평가를 금지한다. 원자료는 보존하지만 tuning과 confirmation을 구분한다. https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf §9.2 .
- 희귀 조건별 원인 과표집을 사용한 경우 가중치를 알려진 배치 비중으로 복원한다. 실제 비중이 없으면 층별 조건부 결과만 발표.
- 벽시계 예산은 training, 실패한 시도, 계산·정렬·복제·로그 및 재현 검증을 포함한다. §6의 전이수 정규화 효율을 wall-clock speedup이라고 홍보하지 않는다.
- 원래 분포에서 실패가 0회 관측되면 n개 독립 전체 경로에 대한 단측 95% 상한 1−0.05^(1/n)을 보고한다. 예: n=2560이면 약 0.00117(직접 계산). 10^-4 보증을 주장할 수 없다. 가중 추정이나 분할 자손에 이 공식을 직접 쓰지 않는다.

근거: https://arxiv.org/abs/2305.02434 ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://rprepo.readthedocs.io/en/latest/challenge2019_problems.html ; https://doi.org/10.1287/ijoc.2023.1273 .

### 7.3 공개 benchmark manifest를 지식베이스에 추가

[제안] 선행 보고서의 evaluation record를 유지하되 공개 자산의 출처와 정답 등급을 추가한다. QVBS의 모델/속성/결과 묶음, QComp의 라이선스 경계 및 SimOpt의 macroreplications를 참고. https://qcomp.org/benchmarks/about.html ; https://research.tue.nl/en/datasets/qcomp-2023-competition-report-rare-events-experimental-reproducti/ ; https://doi.org/10.1287/ijoc.2023.1273 .

~~~yaml
benchmark_id: X032-G-grid3-p2
source:
  origin_url: https://duenas-osorio.rice.edu/sissra/datasets-and-benchmarks
  documentation_url: https://duenas-osorio.rice.edu/sites/g/files/bxs3351/files/2020-02/Readme_Grid_Benchmarks_v1.pdf
  citation: Paredes and Duenas-Osorio (2018), Rice technical documentation
  artifact_version: grid rules independently recreated
  obtained_at: 2026-11-28
  redistribution_license: not_found_for_original_zip
  artifact_sha256: required_when_downloaded
model:
  model_family: independent_undirected_network
  state_size: 9_nodes_12_edges
  target_law: independent_Bernoulli_0.01_per_edge
  event: disconnected_0_to_8
  horizon_type: static_edge_revelation_not_physical_time
reference:
  type: exact_rational
  numerator: "207985976790537805993"
  denominator: "1000000000000000000000000"
  approximate_value: 0.0002079859767905378
  origin: independent_enumeration
  validation_scope: estimator_only
campaign:
  train_or_holdout: exploratory_reproduction
  seed: 32032
  independent_unit: full_path_or_independent_campaign
  external_repetitions: 400
  mc_paths: 2560
  split_groups: 20
  particles_per_level: 128
  proposal_version: q_0.15
  level_contract: first_hit_edge_count_1_2_then_disconnect
  ci_method: CP_or_t
  dependency_versions: numpy_2.3.5_scipy_1.17.0
  cost_unit: active_transition_draw_not_wall_time
result:
  p_hat: ...
  ci: ...
  coverage: ...
  upper_underestimate_rate: ...
  ess_weights: not_measured_in_this_run
  ess_event_contribution: not_measured_in_this_run
  raw_mode_counts: ...
  source_reproduction_status: independently_recreated
  known_limitations: [static_graph, no_real_plant_calibration]
  deployment_claim: prohibited
~~~

경로별 기록에는 원래 P, 변경 Q, 조건부 확률비, 부모 ID, fork time, 사전 상태 해시, 원인층, 이벤트 정의 해시, 관측 기간 및 종료 관측 규칙을 남긴다. 같은 데이터가 다른 보고서에서 재사용되면 origin_run_id가 같음을 표시한다. 독립 캠페인이 여러 설정을 공유하면 covariance를 보존한다. 소스 바이트를 재배포할 수 없다면 URL·버전·해시와 자체 생성기만 등록한다.

## 8. 자료 조사에서 남은 미확인 항목 및 결정 사항

- 명시적으로 요청받은 두 시드 출처는 재확인했으나 2025 리뷰의 전문/원본 코드 not found. QComp DOI 직접 접근 실패, 대학 등록정보와 저자/출판본 PDF 본문은 확인. QComp 및 Rice PDF 페이지 이미지 요청은 실패하여 표는 텍스트 추출본에서 검증했다. Caltech PDF 표지 스크린샷은 성공. QComp archive 실제 해제와 프로그램 실행은 하지 않았다.
- 공개 프로그램의 전수 설치·소스 감사 및 버그 목록 검산 not found. 문서로 확인된 실패/제약과 이번 환경의 미확인을 구별했다. 공개 다운로드에 명시적 라이선스가 없는 Rice 원본 ZIP은 재배포하지 않았다.
- 직접 읽은 자료로부터 독립적으로 생성한 G/D 모형은 기존 보고서와 다른 새 검산이다. 원 외부 프로그램의 결과 재현이라고 주장하지 않는다. QComp 표의 특정 불일치는 오류 원인 not found. 수치 반올림이나 참조값 오차의 영향을 별도로 고려한다.
- 실제 8.6일 연쇄품절 빈도, 원인별 배치 비율, 실제 공동분포, 모든 판의 독립 검증 데이터 not found. 시간 단위가 서로 다른 자료를 그대로 합치지 않았다.
- §6에는 희귀 원인의 의도적 지지집합 누락이나 공통 충격의 추가 반례를 중복 실행하지 않았다(선행 보고서에 있음). 추가 외부 사례 QComp·RPRepo로 그 검증 필요성을 보강했다. 실제 대형판 holdout과 ESS 집계·실제 wall time 비교는 미실행.
- 각 라이선스는 확인한 공개 코드/등록 페이지의 범위에 한한다. 상업 코드 통합 여부는 별도 검토한다. 실험 설정 R=400, G=20, M=128, q 및 전이율은 이 보고서가 임의로 선택한 검산값이며 현장 추정치가 아니다.
- 공개 자산 목록은 우선순위가 높은 실제 접근 가능한 출처를 중심으로 선별한 것이며 전수 목록은 아니다.

## 9. 최종 권고: 공개 데이터·벤치마크 관점에서 우리 경우에 바뀌는 것

| 권고 | 우리 경우에 바뀌는 것 | 근거 URL |
|---|---|---|
| 1. 공개 외부 경쟁 패키지를 고정한다 | QComp 7모델·10속성·5도구로 분할·IS 비교 및 과소 구간 회귀시험. 참값을 본 뒤 유리한 설정 선택 금지. | https://doi.org/10.1007/978-3-031-67695-6_4 ; https://doi.org/10.6084/m9.figshare.23818395 |
| 2. exact 소형망과 공식 수치 oracle을 별도로 둔다 | Rice 3×3 및 Storm/QVBS에서 가중치·기간·도달 사건을 정답과 대조. 상·하한과 exact를 구분. | https://duenas-osorio.rice.edu/sissra/datasets-and-benchmarks ; https://qcomp.org/benchmarks/about.html ; https://www.stormchecker.org/ |
| 3. 블랙박스 및 다중 실패 경로 시험을 도입 | RPRepo 평가 예산·NaN·숨긴 실패함수, otbenchmark 26개 문서 예제 및 RP111 대칭 모드 검산. | https://rprepo.readthedocs.io/en/latest/challenge2019_problems.html ; https://github.com/openturns/otbenchmark |
| 4. 재고 event semantics 및 복원 시험을 분리 | Stockpyl의 주문·출하·운송·입고 중단 차이와 Markov recovery를 별도 검사; pyTAMS/FIG 구조를 조건부 미래 생성 참고용으로만 사용. | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/api/datatypes/disruption_process.html ; https://pypi.org/project/pytams/ ; https://doi.org/10.1007/978-3-030-45190-5_27 |
| 5. 공동 입력 꼬리의 확률비를 독립 도구로 대조 | 정규·Student 공동분포에 한해 TruncatedNormal, 그 밖의 의존구조는 실제 공동법칙과 별도 oracle 필요. | https://cran.r-project.org/web/packages/TruncatedNormal/index.html ; https://doi.org/10.1111/rssb.12162 |
| 6. 독립 반복·공유 기준판·보류 평가를 코드 계약으로 만든다 | SimOpt의 스트림/하위 스트림, macroreplication/post-processing 참고. 짝/군집 단위의 uncertainty를 보존한다. | https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.5281/zenodo.7468744 |
| 7. 분산감소와 구간 합격을 별도 채점 | 자체 G/D 실험의 G split처럼 VR>1이어도 under-coverage로 채택 거부. MC exact interval 유지. | 본 보고서 §6 (자체 코드); https://arxiv.org/abs/2305.02434 ; https://www.cs.ox.ac.uk/people/david.parker/papers/qcomp23.pdf |
| 8. 현실 보정 자료와 인공 benchmark를 분리 | NOAA 등 외생 관측만으로 자동차 연쇄 품절률을 발표하지 않는다. 배치 가중치와 현장 노출 not found이면 조건부 위험만. | https://www.ncei.noaa.gov/access/storm-events-database/ ; https://www.ncei.noaa.gov/access/storm-events-database/faq ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf |
