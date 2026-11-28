---
id: X033-webgpt
question_id: X033
domain: simulation-evaluation
source: webgpt
title: 다수 정책 비교의 승자 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #10 — 여러 후보 중 우연히 좋아 보인 하나를 채택하는 오류를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X033 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X033 연구보고서 — 다수 배차·정비 후보의 선택과 개선량 과장 방지

조사일: 2026-11-28. 조사 방식: 일반 웹 검색, 출판사 및 저자 공개 원문·공식 코드 저장소 열람, 별도 합성자료 Monte Carlo 실험. Deep Research 미사용.

## 0. 결론 및 적용 범위

**후보를 잘 고르는 문제, 고른 후보가 기준판보다 개선되었는지 확인하는 문제, 배포 모집단에서 얼마나 개선되는지 추정하는 문제는 세 가지 다른 통계 문제다.** 하나의 최고 점수와 단일 신뢰구간으로 해결하지 않는다. 선택 자료에서 최고 평균을 고르면 개별 평균 추정량이 불편이어도 선택된 개선량은 낙관적으로 편향될 수 있다. Smith & Winkler (2006), Management Science 52(3), 311–322, https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451 ; Matejcik & Nelson (1995), Operations Research 43(4), 633–640, https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 .

추천 설계는 다음과 같다. (i) 배포 모집단·후보 집합·시드 블록·비용/정시율/안전 판정 계약을 먼저 봉인한다. (ii) 탐색과 선택 시드는 공개하고, 공통난수(CRN)로 같은 외생 세계를 비교하며 예산 안에서 순위·선택(R&S) 또는 명시적으로 휴리스틱인 경주를 수행한다. (iii) 승자와 기준판의 새로운 짝만으로 확증하고, 경제적 최소 개선과 보호 지표를 사전 선언한다. (iv) 미확증 또는 예산 소진 시 보류하며 차순위를 같은 홀드아웃에서 재선택하지 않는다. (v) 동일·근접 평균 및 꼬리 위험 사례에서 절차 자체의 오류율을 검정한다. 이는 본 보고서의 프로젝트 적용 제안이며 문헌의 단일 표준을 그대로 옮긴 것이 아니다. 이론적 근거: https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis .

| 확인하고 싶은 것 | 사전 계약 | 산출물 |
|---|---|---|
| 최선 후보 찾기 | 후보군, IZ(무차별 구간) δ, 목표 PCS 또는 PGS, 선택 예산 | 잠정 승자·경쟁 후보·미해결 여부 |
| 실제 개선 확인 | 고정된 승자, 새 시드, 기준 정책, 최소 개선량 m, 오류 α | 확증 효과량과 CI, 채택/보류 |
| 모집단 대표성 | 판·고장·부하의 목표 확률, 독립 단위, 중요도 가중치 | 가중 효과, 층별 효과와 분모 |
| 절차 검증 | 합성 진실, 오류 사건, 독립 반복 수, 판정법 | 오류율·PCS·PGS·예산·불확실성 |

본 보고서는 확률적 유한 후보 선택을 다룬다. 배차 계획 자체의 최적성, 실물 공장과 시뮬레이터의 일치도, 특정 공장/차량의 개선 실측은 별도 문제다. 아래의 수치 실험은 실제 TAKT 엔진 실행이 아니다.

### 0.1 증거 등급 및 가정

- [확립] 명시된 확률 모형에서 수학적으로 증명된 결과 및 정의.
- [실증] 논문 저자가 특정 설정에서 실제로 측정한 결과.
- [관행/권고] 공개 연구 방법을 프로젝트에 적용하기 위한 설계 선택. 목표 수치나 임계값은 채택 전 소유자의 결정 필요.
- [조건부/논쟁] 모형 가정을 완화하거나 다른 분포·예산·운영 환경에 전이할 때 보장이 불명확한 결과.
- [자체계산] 본 채팅에서 실행한 합성 실험 또는 명시적 수식에서 유도한 값. 외부 논문의 측정치가 아니다. 재현 코드를 본 문서에 수록.
- not found: 해당 증거가 접근 가능한 자료에서 확인되지 않았음을 의미. 문헌에 존재하지 않는다는 뜻이 아니다.

프로젝트 내부 참고: 첨부 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정 수치)는 30초 틱, Leipzig 24,780틱, 동일 시드 짝, 비용/정시율/법규/미완료 작지 계약을 기술한다. 01-FACTORY-SIM-BRIEF.md(같은 날짜, 내부 잠정 수치)는 AMS 후보 1회 평가 약 79초, 2분 의사결정 예산 및 고장 유형별 성과를 기술한다. 공개 URL: not found(프로젝트 내부 첨부). 이를 공개 검증된 연구 결과로 사용하지 않는다. 02-COMMON-ENGINE-BRIEF.md의 저장·복원은 분기 평가에 이용 가능하다고 가정하되 정확한 독립성은 별도 검증 대상으로 둔다. 실제 배포 판·고장 빈도, 후보별 분산·공분산, 정확한 실행시간 분포, 생산 코드의 holdout 접근 통제 상태: not found. 가정한 32개 후보, δ=0.5, α=0.05, 각 합성실험 표본 수 등은 예시이지 프로젝트에서 승인된 기준이 아니다.

## 1. 시작 논문 확인 및 관련 연구 지형

| ID | 저자·연도·발행처 | 확인된 기여 및 접근 범위 | 출처 URL |
|---|---|---|---|
| S1 | Frank J. Matejcik, Barry L. Nelson, 1995, Operations Research 43(4):633–640 | 두 단계 표본으로 각 시스템과 나머지 중 최선의 기대 성과 차이를 추론; 사전 정밀도 설정. 지정 DOI의 출판사 초록 확인. 저자 PDF 링크 열기 실패, 본문 표 원수치 not found. | https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 ; https://users.iems.northwestern.edu/~nelsonb/Publications/MatejcikNelson.pdf |
| S2 | Barry L. Nelson, Frank J. Matejcik, 1995, Management Science 41(12):1935–1945 | CRN과 IZ, 다중비교 동시 수행. Bonferroni형과 특정 의존구조를 활용하는 절차를 제안. 출판사 초록 확인; 저자 PDF 텍스트 추출 및 화면 조회 실패. 원 논문 수치표 not found; 구형성 식은 S4에서 확인. | https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://users.iems.northwestern.edu/~nelsonb/Publications/NelsonMatejcik.pdf |
| S3 | Seong-Hee Kim, Barry L. Nelson, 2001, ACM TOMACS 11(3):251–273 | KN/FSP, 상관된 정규 출력에 대한 순차 탈락; 저자 공개 원문의 정리·식·표 열람. | https://doi.org/10.1145/502109.502111 ; https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf |
| S4 | Kim, Nelson, 2006, Handbooks in OR & MS 13:501–534, Chapter 17 | R&S 정의, 표본 크기, CRN, 구형성 및 절차. 저자 원문 열람. | https://doi.org/10.1016/S0927-0507(06)13017-0 ; https://users.iems.northwestern.edu/~nelsonb/Publications/17KimNelson.pdf |
| S5 | Robert E. Bechhofer, 1954, Annals of Mathematical Statistics 25(1):16–39 | 알려진 분산의 정규 평균, IZ 표본 설계의 고전. 출판사 초록. | https://doi.org/10.1214/aoms/1177728845 |
| S6 | Yosef Rinott, 1978, Communications in Statistics—Theory and Methods 7(8):799–811 | 분산 미지의 독립 정규 모집단, 두 단계 선택. 출판사 초록·대학 서지 및 S4. | https://doi.org/10.1080/03610927808827671 ; https://cris.huji.ac.il/en/publications/on-two-stage-selection-procedures-and-related-probability-inequal/ |
| S7 | James E. Smith, Robert L. Winkler, 2006, Management Science 52(3):311–322 | Optimizer's curse, 선택 후 낙관 편향 및 Bayesian 조정 제안. 출판사·Duke 자료 확인. | https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451 ; https://scholars.duke.edu/publication/798952 |
| S8 | Eric C. Ni, Dragos F. Ciocan, Shane G. Henderson, Susan R. Hunter, 2017, Operations Research 65(3):821–836 | 대규모 병렬 Good Selection Procedure(GSP), PGS 조건, 공개 저자 프리프린트 표 확인. | https://doi.org/10.1287/opre.2016.1577 ; https://arxiv.org/abs/1506.04986 |
| S9 | Cynthia Dwork, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, Aaron Roth, 2015, Science 349:636–638 | 반복적 적응 분석과 홀드아웃 재사용 문제; 특별한 재사용 메커니즘. 저자 기관 초록. | https://doi.org/10.1126/science.aaa9375 ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis |
| S10 | Pierre L'Ecuyer, Richard Simard, E. Jack Chen, W. David Kelton, 2002, Operations Research 50(6):1073–1075 | 복수 난수 스트림·서브스트림의 구현 설계. 공개 논문. | https://doi.org/10.1287/opre.50.6.1073.358 ; https://www.iro.umontreal.ca/~lecuyer/myftp/streams00/opres-streams-2002.pdf |
| S11 | L. Jeff Hong, Guangxin Jiang, Ying Zhong, 2022, INFORMS Journal on Computing 34(6):2930–2949 | 고정 예산 FBKT 및 대규모 후보 증가에 따른 예산 성장률. 출판사 초록. | https://pubsonline.informs.org/doi/10.1287/ijoc.2022.1221 |
| S12 | Ying Zhong, L. Jeff Hong, 2022(온라인 2021), Operations Research 70(1):432–453 | 병렬 knockout tournament, CRN 적용 가능. 출판사 초록. | https://doi.org/10.1287/opre.2020.2065 |
| S13 | David J. Eckman, Shane G. Henderson, Sara Shashaani, 2023, INFORMS Journal on Computing | SimOpt 테스트베드 재설계, 실험·CRN·후처리. 저자 원고 및 저장소 확인. | https://doi.org/10.1287/ijoc.2023.1273 ; https://eckman.engr.tamu.edu/wp-content/uploads/sites/233/2022/01/SimOpt-software-paper.pdf ; https://github.com/simopt-admin/simopt |
| S14 | Sébastien Bubeck, Nicolò Cesa-Bianchi, Gábor Lugosi, 2013, IEEE Transactions on Information Theory 59(11):7711–7717 | 무거운 꼬리 bandit의 강건 평균 추정, 모멘트 조건. 이 논문 자체는 누적 regret 문제로 PCS 보장과 다르다. | https://doi.org/10.1109/TIT.2013.2277869 ; https://www.microsoft.com/en-us/research/publication/bandits-heavy-tail/ |
| S15 | Sture Holm, 1979, Scandinavian Journal of Statistics 6(2):65–70 | 단계적 FWER 제어. 원문 공개 사본의 초록 확인. | https://www.jstor.org/stable/4615733 ; https://www.ime.usp.br/~abe/lista/pdf4R8xPVzCnX.pdf |
| S16 | NIST/SEMATECH e-Handbook, §7.4.7.3; NIST Dataplot | Bonferroni 동시구간 및 정확 이항 구간의 공식. | https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm |

S1/S2는 DOI가 서로 바뀌지 않았다. 원문 표를 직접 판독하지 못한 1995년 논문의 상세 예시 PCS와 표본 예산을 만들어 쓰지 않는다. S3/S4 및 S8에서는 공개된 본문으로 수식·수치 확인. PDF 화면 조회가 일부 실패하여 텍스트 추출본에 의존한 표가 있다.

## 2. 실험 설계 — 배포 모집단과 선택 정보의 봉인

### 2.1 모집단, 추정 대상, 독립 단위

[권고/정의] 후보 집합을 \(\mathcal A=\{1,\ldots,k\}\), 현재 가동 기준판을 \(0\), 배포 층을 \(s=1,\ldots,S\)로 정한다. 층은 판 × 부하 × 고장 유형 또는 사전에 정한 결합이다. 독립적인 외생 시드 블록 \(b\)에 대해 동일 시뮬레이터 버전과 관측 지평에서 결과 \(C_{isb}\)를 비용 단위/실행으로 기록한다. 개선량은 비용 감소를 양(+)으로 통일한다.

\[
D_{isb}=C_{0sb}-C_{isb},\quad
\Delta_{is}=E[D_{isb}\mid s],\quad
\Delta_i=\sum_s w_s\Delta_{is},\quad
\sum_s w_s=1,\; w_s\ge0.
\]

\(w_s\)는 **배포 모집단 확률**(무차원)이고 \(n_s\)는 해당 층 독립 시드 블록 수이다. 표본 편중과 모집단 확률을 구별한다. 비용 대신 정시율을 최대화할 때 \(D=OTIF_i-OTIF_0\)로 부호를 맞추며, 비율을 0–1로 저장하고 표에서 100을 곱해 %p로 표시한다. 실제 관심 대상이 실행당 평균인지, 모든 작업지시를 합친 주문당 평균인지, 비용 절대 차인지 비율인지 선택 전에 고정한다. 예: 실행당 상대 개선 \(E[(C_0-C_i)/C_0]\)와 총 기대 비용 대비 개선 \(1-E[C_i]/E[C_0]\)는 일반적으로 다르다. 분모 0의 처리도 고정한다. 이 문단의 식은 추정 대상의 정의 및 기대값의 선형성에서 유도; R&S의 기대 성과 정의 근거: https://users.iems.northwestern.edu/~nelsonb/Publications/17KimNelson.pdf ; https://arxiv.org/abs/1506.04986 .

희귀 고장을 과표집할 경우 층별 평균과 독립 층 가정의 분산은

\[
\bar D_{is}=n_s^{-1}\sum_{b=1}^{n_s}D_{isb},\quad
S_{is}^2=(n_s-1)^{-1}\sum_b(D_{isb}-\bar D_{is})^2,
\]
\[
\widehat\Delta_i=\sum_s w_s\bar D_{is},\qquad
\widehat{\operatorname{Var}}(\widehat\Delta_i)=\sum_s w_s^2 S_{is}^2/n_s.
\]

각 \(S_{is}^2\)는 비용 단위 제곱이며 표준오차는 제곱근. 층 사이도 같은 세계 시드를 재사용한다면 교차 공분산 \(2\sum_{s<t}w_sw_t\operatorname{Cov}(\bar D_{is},\bar D_{it})\)을 추가하거나 세계 블록 전체를 묶어 추론한다. 다른 방식으로 \(q_s\) 확률로 층을 독립 추출했다면 \(w_s/q_s\)를 곱한 중요도 표본 평균을 쓸 수 있다(\(q_s>0\) whenever \(w_s>0\)); 층화 고정할당과 그 분산식을 혼용하지 않는다. 위는 독립 표본평균 분산 및 선형 결합에서 유도한 식이며 아래 공식 자료의 동시 선형 대비 접근과 합치한다. https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://users.iems.northwestern.edu/~nelsonb/Publications/17KimNelson.pdf .

[자체계산 예시] 정상과 희귀 고장 배포 확률이 각각 0.99, 0.01이고 정상 개선 1, 희귀 개선 −20 비용 단위/실행이라면 배포 기대 개선은 0.99×1+0.01×(−20)=0.79. 절반씩 주입한 표본을 단순 평균하면 −9.5. 이는 서로 다른 모집단을 측정한 것이며 오류가 단순한 표준오차 문제가 아니다. 실제 배포 확률: not found. 빈도 미확인 시 층별 결과·가중치 민감도와 균등 고장 스트레스 점수만 제시하고 실제 평균 개선이라고 부르지 않는다.

독립 표본 단위는 무작위 시드 번호 자체가 아니라 **독립 생성된 외생 세계**다. 같은 실행 안의 틱·차량·주문·고장 이벤트는 자동으로 독립 표본이 아니다. 저장 상태 하나에서 분기한 여러 정비 후보는 짝 비교에 유용하지만 상태의 중복을 독립 사례로 세지 않는다. 같은 판·고장·세계에서 여러 후보가 공유한 기준판도 하나의 블록이다. 여러 판을 고정 층으로 두면 해당 판에 대한 조건부 일반화이지 새 공장에 대한 무작위 일반화는 아니다. CRN과 독립 반복의 구현 근거: https://www.iro.umontreal.ca/~lecuyer/myftp/streams00/opres-streams-2002.pdf ; https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf .

### 2.2 공유 기준판과 CRN

[확립, 분산 항등식] 같은 블록에서 비교할 때

\[
\operatorname{Var}(D_i)=\sigma_0^2+\sigma_i^2-2\sigma_{0i},
\]
\[
\operatorname{Cov}(D_i,D_j)=\sigma_0^2-\sigma_{0i}-\sigma_{0j}+\sigma_{ij}.
\]

\(\sigma_{ij}=\operatorname{Cov}(C_i,C_j)\). 독립 블록 \(n\)개라면 표본평균 공분산은 위 식을 \(n\)으로 나눈 값이다. 기준판 재사용 시 두 개선량의 상관을 무시하면 동시 추론과 순위 불확실성을 잘못 계산할 수 있다. 후보 간 순위 차에서는 공통 기준판이 정확히 상쇄된다(\(D_i-D_j=C_j-C_i\)). 양의 공분산은 대비 분산을 줄이고 음의 공분산은 늘릴 수 있다. https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf .

[권고] RNG를 수요, 여행시간, 고장 발생, 고장 지속시간, 처리시간, 정책 내부 탐색으로 구분한다. 사건 순서가 분기로 달라질 때 단순 동일 seed 정수만으로 동일한 외생 충격을 보장한다고 가정하지 않는다. world_id, stream_id, substream_id, entity/event_key 등을 기록해 짝을 감사하고 외생 시나리오를 정책으로부터 격리한다. 후보 간 CRN은 허용하되 블록 간 새 스트림을 사용한다. https://www.iro.umontreal.ca/~lecuyer/myftp/streams00/opres-streams-2002.pdf .

### 2.3 정보 집합, 후보군 및 선택 예산

[권고] 후보는 알고리즘 이름뿐 아니라 버전, 파라미터, 조건 분기, 스코어, 전처리, 정비 레버 후보 생성 방식까지 포함한다. 사전에 \(\mathcal F_{\rm sel}\)(선택자가 볼 수 있는 정보)를 선언한다. 후보 \(I=A(\mathcal F_{\rm sel})\)은 선택 시점까지의 자료로 결정된다. 미래 고장 라벨, 홀드아웃 점수, 실제 미래 수요, 확증 결과로 후보를 만들면 해당 정보를 사용한 정책이 된다. 과거 연구에서 동일 탐색 시드로 몇 차례 모델을 수정했는지 포함해 family를 기록한다. 고정 목록을 가정한 R&S의 보장을 적응적 후보 추가에 자동 적용하지 않는다. 탐색 결과에서 고른 유한 후보들을 별도 표본으로 정리하는 관련 연구: Jack Boesel, Barry L. Nelson, Seong-Hee Kim (2003), Operations Research 51:814–825, https://users.iems.northwestern.edu/~nelsonb/Publications/BoeselNelsonKim.pdf ; 저자 문헌 목록 https://users.iems.northwestern.edu/~nelsonb/pubs.html ; 적응적 자료 재사용 근거 https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis .

| 봉인 항목 | 반드시 기록할 값 |
|---|---|
| candidate_family | experiment_id, 기준판 해시, 후보 ID/코드·설정 해시, 생성 규칙, 전체 k, 중도 추가/삭제 이력 |
| population | 판/고장/부하의 층 정의, 배포 가중치, 고정 판인지 새 판에 일반화할지, 지평 및 초기화 |
| sampling_unit | world_id, scenario_id, seed_block_id, snapshot_parent_id, RNG 스트림 맵, 중복 판정 |
| endpoint | 비용 장부 버전, 시간 단위, 작지 종료 처리, OTIF 분모, 제약/결측/중단 처리 |
| selection | n0, 최대 블록 및 총 실행 횟수, CPU·wall-clock 예산, 알고리즘, δ, 목표 PCS/PGS, stop rule, tie-break |
| information | 후보 생성에 사용된 데이터·고장 라벨·예측 시점, 선택자 정보 집합, 탐색·선택·확증 분리 |
| holdout | 시드 목록 해시, 잠금 담당, 확증 n, 검정 방향, α, 최소 개선 m, 보호 지표, 재시험 금지 규칙 |
| output | 잠정 승자, 실제 실행 수·실패 수, 확증 추정량/CI, 경쟁 후보, 불확실·보류·채택 판정 |

예산을 \(B_{\rm sel}\)개의 정책-세계 평가 또는 CPU초, \(B_{\rm H}\)를 확증 평가로 정의. 완전 블록 k+1 팔(기준 포함), n 블록이면 \((k+1)n\) 평가, 기준판 캐시를 정확히 재사용하면 추가 평가 k개/블록. 실행 횟수와 독립 블록 수는 별개의 분모. 순차 방식에서 \(\sum_i n_i\)를 기록하고 각 paired 대비가 실제로 같은 시드끼리 짝지었는지 검증한다. 시간 편차가 후보 성과와 관련되면 먼저 끝난 결과만 사용하지 않고 선언된 블록/단계가 완결되도록 한다. 병렬 R&S 실행 설계: https://arxiv.org/abs/1506.04986 .

### 2.4 선택 자료와 잠긴 홀드아웃

[권고] 탐색 E, 선택 S, 확증 H를 별개 시드 블록으로 한다. E에서 자유로운 튜닝 후 후보군을 고정하고 S에서 승자 \(I\)를 선정한다. S에서 복수 후보를 비교했어도 H에 도달하는 것은 고정된 하나의 후보와 기준판이다. 선택 및 보고 로직을 고정한 뒤 H를 한 번 연다. H를 보고 후보, δ, 평가 지평, 비용 장부, 제외 조건을 수정하면 H는 더 이상 확증자료가 아니다. Dwork 등의 재사용 연구는 별도 적응적 메커니즘이며 일반 홀드아웃 반복 조회의 정당화가 아니다. https://doi.org/10.1126/science.aaa9375 ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis .

## 3. 순위·선택(R&S), 무차별 구간과 동시구간

### 3.1 PCS와 PGS의 분리

[확립/정의] 최대화할 참 평균 \(\mu_i=E[X_{ib}]\), 참 최선 집합 \(\mathcal B=\arg\max_i\mu_i\), \(\mu_*=\max_i\mu_i\), 선택 인덱스 \(I\), 무차별 구간 \(\delta>0\)(결과와 같은 단위)를 정의한다.

\[
PCS=P(I\in\mathcal B),\quad
PGS_\delta=P(\mu_*-\mu_I\le\delta),\quad
r_I=\mu_*-\mu_I\ge0.
\]

독특한 최선이 있고 두 번째와 차이 \(\mu_*-\mu_{(2)}\ge\delta\)일 때 전통적 IZ-PCS 절차는 조건부로 \(PCS\ge1-\alpha_{\rm sel}\)을 목표로 한다. 모든 평균이 동일할 때 임의의 팔을 선택해도 참 최선 집합에 속하므로 위 정의의 PCS는 1이다. 그러나 모두 기준판과 같으면 양의 개선을 선언하는 것은 거짓이다. 정확히 δ만큼 열등한 후보도 위 PGS의 경계에서는 좋은 후보에 포함된다. 문헌의 good-selection 구간이 엄격 부등호인지 이하인지 구현 계약에서 명확히 한다. 실제 간격이 δ보다 작은 경우 정확한 1위 보장과 near-best 보장을 혼동하지 않는다. https://doi.org/10.1214/aoms/1177728845 ; https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; https://arxiv.org/abs/1506.04986 .

[권고] δ는 정확한 1위 판별을 위해 지불할 가치가 있는 비용/정시율 차이로 결정하고, 기준판을 이기는 최소 채택 이득 \(m\)과 분리한다. 예를 들어 \(\delta=0.5\), \(m=0\)은 본 합성실험의 설계값일 뿐이다. 법규 위반 및 OTIF 조건은 통계적 개선과 별도의 보호 계약.

### 3.2 알려진 분산에서 보수적 고정 표본 설계

[확립/자체 유도] 블록 벡터가 독립 다변량 정규이고 각 후보 쌍 대비의 분산에 대해 알려진 상한 \(v_{\max}\ge \operatorname{Var}(X_i-X_j)\)가 있다면, 모든 후보에 같은 \(n\) 블록을 주고 최고 평균을 선택한다. 참 최선 \(i_*\)이 다른 후보보다 최소 δ만큼 우수한 상황에서

\[
P(\bar X_j\ge\bar X_{i_*})\le
\Phi(-\delta\sqrt{n/v_{\max}}),
\]
\[
P(\mathrm{incorrect\ selection})\le
(k-1)\Phi(-\delta\sqrt{n/v_{\max}}),
\quad
n\ge\left\lceil {v_{\max}z_{1-\alpha_{\rm sel}/(k-1)}^2\over \delta^2}\right\rceil.
\]

\(\Phi\)는 표준정규 CDF, \(z_p=\Phi^{-1}(p)\)이다. 각 대비의 정규 꼬리와 union bound로 직접 유도했으며 후보 간 독립을 요구하지 않는다. δ 바깥 후보만 합산하면 동일한 상한을 PGS에도 적용할 수 있다. 미지 분산을 임의의 작은 pilot 추정값으로 대체하면 유한표본 보장은 사라진다. 고전 Bechhofer의 정확 상수와 동일하다고 주장하지 않는 보수적 예제다. 근거: https://doi.org/10.1214/aoms/1177728845 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

[자체계산] 단위 분산, 등상관 \(\rho\)인 k=32 후보, δ=0.5, α=0.05에서는 \(v_{\max}=2(1-\rho)\). \(\rho=0\)일 때 70 블록, \(\rho=0.6\)일 때 28 블록이다. 기준판 포함 2,310 또는 924 평가. 이는 표본 분산 상한이 정확히 알려진 합성모형의 계산일 뿐 실제 엔진 예산 추정치가 아니다. δ를 절반으로 낮추면 반올림을 제외한 n은 4배가 된다(위 식).

### 3.3 Rinott 두 단계(독립 정규 출력)

[확립/조건부] \(n_0\ge2\) pilot에서 각 시스템 표준편차 \(S_i\)를 계산한다. 주어진 k, \(n_0\), 목표 \(1-\alpha\)에 해당하는 Rinott 상수 \(h\)를 이용하여

\[
N_i=\max\{n_0,\lceil(hS_i/\delta)^2\rceil\}
\]

까지 추가 독립 관측을 얻은 뒤 전체 평균으로 선택한다. \(h\)는 단순 1.96 또는 통상 t 상수가 아니다. Rinott (1978) 및 Kim & Nelson (2006) 식 (15) 확인. 독립 정규 모집단에 대한 절차이므로 상관된 후보에 상수를 그대로 적용해 동일 PCS를 주장하지 않는다. https://doi.org/10.1080/03610927808827671 ; https://users.iems.northwestern.edu/~nelsonb/Publications/17KimNelson.pdf .

### 3.4 Nelson–Matejcik의 CRN 두 단계 및 MCB

[확립/조건부] S2는 CRN을 활용하는 Bonferroni형 보수적 절차와 특정 의존구조에서 정확한 절차를 구분한다. S4에서 후자의 구형성(sphericity)을 다음과 같이 확인했다.

\[
\operatorname{Cov}(X_{ib},X_{jb})=
\begin{cases}
2\beta_i+\tau^2&i=j\\
\beta_i+\beta_j&i\ne j
\end{cases},\qquad \tau^2>0.
\]

이에 따라 모든 쌍 \(i\ne j\)에서 \(\operatorname{Var}(X_i-X_j)=2\tau^2\). 여기서 \(\beta_i,\tau^2\)는 출력 단위 제곱의 모형 계수. 같은 양의 상관·등분산인 compound symmetry는 특수 사례다. 실제 후보의 차이 분산이 다를 때 구형성을 단정하지 않는다. S2 출판사 초록은 특수 의존구조가 어긋날 때 절차가 다소 liberal할 수 있음을 명시. 두 원 논문의 상세 표·상수 원문 검증 not found이므로 구현은 S3 또는 명시적 Bonferroni 절차부터 한다. https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://users.iems.northwestern.edu/~nelsonb/Publications/17KimNelson.pdf .

### 3.5 Kim–Nelson(KN/FSP), 상관된 정규 출력의 순차 선택

[확립/조건부] S3의 c=1, CRN 버전을 최대화 문제로 정리. 초기 \(n_0\ge2\)개의 동일 시드 블록에서 \(S_{ij}^2\)를 계산한다.

\[
S_{ij}^2={1\over n_0-1}\sum_{b=1}^{n_0}
[(X_{ib}-X_{jb})-(\bar X_i(n_0)-\bar X_j(n_0))]^2.
\]
\[
\eta=\tfrac12[(2\alpha/(k-1))^{-2/(n_0-1)}-1],\quad
h^2=2\eta(n_0-1),\quad
N_{ij}=\lfloor h^2S_{ij}^2/\delta^2\rfloor,\quad N_i=\max_{j\ne i}N_{ij}.
\]
\[
W_{ij}(r)=\max\{0,\frac{\delta}{2r}(h^2S_{ij}^2/\delta^2-r)\}.
\]

r은 현재 각 생존 후보가 관측한 블록 수. \(W_{ij}(r)\)는 출력 단위. 동시 업데이트 방식으로 이전 생존집합 \(A_{\rm old}\)에서 \(\bar X_i(r)\ge\bar X_j(r)-W_{ij}(r)\)을 모든 다른 생존 후보 j에 대해 만족하는 i만 남긴다. 생존자가 하나면 종료, 아니면 생존자에게 다음 동일 블록을 하나씩 추가. \(r=\max_i N_i+1\)에 도달하면 생존자 최고 평균을 선택하며 \(n_0>\max_i N_i\)면 초기 평균으로 바로 선택한다. 동률 규칙은 구현에서 고정한다. S3 Theorem 1의 가정은 블록 벡터가 iid multivariate normal, 미지 양의 정부호 공분산, 참 최선과 차선의 차이 ≥δ. 그 조건에서 PCS≥1−α. 이 조건은 같은 블록 안의 후보 간 임의의 상관을 허용하지만 서로 다른 블록 간 자기상관을 허용하지 않는다. https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf (pp.253–256, 식 (1)–(2), Theorem 1); https://doi.org/10.1145/502109.502111 .

[권고] 예산이 모자라 KN을 강제로 중단하면 원 논문의 종료 규칙과 달라진다. 이 경우 guaranteed PCS로 기록하지 말고 budget-exhausted 상태로 보류하거나 고정예산 알고리즘으로 명시한다. 첫 버전은 완전 블록과 Bonferroni로 검증하고, 후속 KN 최적화는 기준 절차와 교차 시험한다. 본 보고서의 자체 실험은 KN 재구현 실행이 아니라 3.2 고정 표본과 3.6 구간의 실험이다.

### 3.6 다중 비교 동시 신뢰구간

[확립] 선택 표본의 고정 n paired 대비 \(D_{ib}=X_{ib}-X_{0b}\), \(\bar D_i\), \(SE_i=S_{D_i}/\sqrt n\), 자유도 \(\nu=n-1\). 독립 정규 paired 차이에서 개별 Student t 구간이 정확하다. m개의 사전 지정 대비에 대한 Bonferroni 양측 동시구간은

\[
[L_i,U_i]=\bar D_i\pm t_{\nu,1-\alpha/(2m)}SE_i,\qquad
P(\forall i:\Delta_i\in[L_i,U_i])\ge1-\alpha .
\]
\[
L_i^{(1)}=\bar D_i-t_{\nu,1-\alpha/m}SE_i
\]

는 일측 동시 하한이다. 합집합 부등식으로 유도되며 대비들 사이 상관은 가능하다. 기준판 대비만 질문하면 m=k. 32개 후보 서로의 모든 쌍이면 m=496, 기준까지 총 33팔 모든 쌍이면 m=528. 복수 지표·판별 주장을 한꺼번에 하려면 사전 가족에 포함하거나 정해진 오류 배분을 한다. 식의 m은 3.1의 채택 마진과 달리 여기서 비교 수(정수)다. 선택 뒤 승자만 남기고 같은 자료에 m=1로 계산하는 것은 원래 가족을 반영하지 못한다. https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 .

최선과의 비교(MCB): \(\theta_i=\mu_i-\max_{j\ne i}\mu_j=\min_{j\ne i}(\mu_i-\mu_j)\). 모든 쌍의 동시 유효 구간 \([L_{ij},U_{ij}]\)을 만들면 \([\min_{j\ne i}L_{ij},\min_{j\ne i}U_{ij}]\)는 모든 \(\theta_i\)의 보수적 동시구간이다(단조성에서 직접 유도). 하한 >0이면 유일 최선 근거, 하한 ≥−δ이면 δ 이내라는 근거, 상한 <−δ면 δ 이내 후보가 아니라는 근거. 이 방식은 S1 전용 MCB의 효율적 상수/절차를 복제한 것은 아니다. https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

[확립/조건부] Holm의 단계적 p-value 기각(오름차순 \(p_{(j)}\le\alpha/(m-j+1)\), 첫 실패에서 중단)은 각 귀무가설 p값이 유효할 때 강한 FWER 제어에 사용할 수 있다. 단, Holm 기각 결과에 평범한 미보정 95% 효과구간을 붙여 동시구간이라고 하지 않는다. https://www.jstor.org/stable/4615733 .

공유 기준판용 Dunnett/정규 또는 t max-statistic, 블록 bootstrap max-t는 상관을 반영해 Bonferroni보다 정밀해질 수 있는 후보 접근이다. 다만 표준 독립 처리군 Dunnett의 공분산 구조가 임의 CRN과 같다고 가정하지 않는다. 원 Dunnett(1955) 논문의 직접 원문 세부조건 확인: not found; 저자의 후속 논문 설명 https://sciences.ucf.edu/biology/pascencio/wp-content/uploads/sites/24/2016/11/Dunnetts-table.pdf . CRN 특수 구조: https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 . 본 프로젝트 데이터에서 정확한 max-t 소표본 coverage 및 bootstrap 보장: not found. 적용 전 검증 필요.

## 4. 선택 편향과 독립 확증

### 4.1 Optimizer's curse 식

[확립/자체 유도] 고정 후보의 추정량 \(\widehat\Delta_i=\Delta_i+\varepsilon_i\), \(E[\varepsilon_i]=0\)라 하자. \(I=\arg\max_i\widehat\Delta_i\)라면 단순 최대 선택에서

\[
E[\widehat\Delta_I-\Delta_I]
=E[\max_i\widehat\Delta_i]-E[\Delta_I]\ge
\max_i\Delta_i-E[\Delta_I]\ge0.
\]

첫 부등식은 \(E[\max_i\widehat\Delta_i]\ge\max_i E[\widehat\Delta_i]\)에서 나온다. 이는 개별 불편성이 선택된 추정량의 불편성을 뜻하지 않는다는 Smith & Winkler (2006)의 문제를 본 기호로 유도한 것이다. 제약 선택이나 다중 목표에서는 위 부등식의 설정 자체를 재검토한다. https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451 .

모두 참 이득 0이고 후보 평균 추정오차가 iid \(N(0,s^2)\)이면 \(P(\max_i\widehat\Delta_i\le x)=\Phi(x/s)^k\). 독립일 때 하나 이상 개별 5% 일측 검정이 거짓 양성인 확률은 \(1-0.95^k\); k=32이면 약 80.6%. 이는 독립 검정의 예제이며 공유 기준판의 t 통계량에는 그대로 적용하지 않는다. 아래 실험에서 공유 기준판으로 의존성이 생겨 다른 비율이 관측된다. 수식은 독립 사건의 곱 법칙과 정규 CDF에서 유도; 동시확률 제어 근거 https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

### 4.2 고정 승자의 새로운 평가

[확립/자체 유도] \(H\)가 \(\mathcal F_{\rm sel}\)과 독립이며 같은 배포 모집단에서 생성되고 선택된 후보 \(I\)를 고정하면

\[
E[\widehat\Delta^H_I\mid\mathcal F_{\rm sel}]=\Delta_I.
\]

각 가능한 고정 i에 대해 확증 검정의 제1종 오류가 \(\alpha_H\) 이하라면 전확률에 의해
\[
P(\text{adopt and }\Delta_I\le m)
=E[P(\text{adopt and }\Delta_I\le m\mid\mathcal F_{\rm sel})]\le\alpha_H.
\]
따라서 후보를 고르는 데 사용한 자료와 독립인 확증 자료에서 오직 한 고정 승자만 검정하면 선택 후보 수 자체로 인해 확증 검정에 다시 k 보정을 할 필요가 없다. 전제는 표본 독립성·검정 유효성·후보와 지표의 고정이다. H가 일부만 독립이거나 H에서 여러 후보·지표를 고르면 보장이 달라진다. https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis ; https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451 .

[권고] \(H_0:\Delta_I\le m\) vs \(H_1:\Delta_I>m\), 일측 하한 \(L_H=\bar D_H-t_{n_H-1,1-\alpha_H}S_H/\sqrt{n_H}\). \(L_H>m\)일 때만 경제 개선 확증. 일반 이득 보고는 별도 양측 CI도 함께. OTIF 하한이 \(-m_{\rm OTIF}\) 이상, 법규 위반 없음 등 모든 보호 조건을 통과해야 채택한다. 모든 조건을 만족해야 하는 intersection-union 결정과 개별 지표마다 각각 개선을 주장하는 다중비교 문제를 구분한다. 신규 법규 위반 확률에 대한 관측 0은 절대 안전의 증거가 아니다. 사건 정의·분모 및 이항 상한을 별도 기록. 구간 근거: https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

두 보장 \(PCS\ge1-\alpha_{\rm sel}\)와 거짓 채택률 \(\le\alpha_H\)를 합친 단일 보장으로 말할 경우 union bound는 최대 \(\alpha_{\rm sel}+\alpha_H\)이다(서로 다른 사건이며 반드시 합이 실제 오류는 아님). 전체 5%를 주장하려면 사전 분배(예: 2.5%씩)를 한다. 본 합성실험은 두 종류의 오류를 각각 5%로 평가하며 결합 5%를 주장하지 않는다.

확증 표본 예산은 사전 독립 pilot의 paired 분산에 근거한다. 정규 알려진 분산 가정에서 \(H_1\)의 참 이득이 \(m+g\), \(g>0\), 목표 검정력 \(1-\beta\)라면
\[
n_H\ge\left\lceil \sigma_D^2(z_{1-\alpha_H}+z_{1-\beta})^2/g^2\right\rceil .
\]
\(\beta\)는 제2종 오류 목표, \(g,\sigma_D\)는 결과 단위. 정규 평균의 일측 임계값에서 자체 유도. 미지 분산이면 t 분포/보수적 분산 또는 모의 검정력으로 계획한다. 실제 TAKT에서 보장할 \(g,\sigma_D,\beta\) 값: not found. 구간 근거 https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

## 5. 논문 실증치, 표본 예산 및 전이 제한

### 5.1 KN/FSP 논문의 직접 수치

[실증] Kim & Nelson (2001) §4, Tables IV–V, VII, IX–X. 정규 실험의 초기 원관측은 후보당 24, k는 2/5/10/25/100, δ는 최선 팔 표준편차를 \(\sqrt{24}\)로 나눈 값. SC(slippage configuration)는 최선 하나와 가까운 열등 후보들, MDM은 순차적으로 평균이 떨어지는 구성이다. 아래 RawRep은 한 선택 절차에서 모든 시스템의 basic(unbatched) 관측을 합친 평균이며 독립 macroreplication 수가 아니다. 출처 https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf .

| 원문 표·조건 | 방식 | 평균 총 원관측 |
|---|---|---:|
| IV, k=5, SC 증가 분산, b=1, 평균 간격 δ | Rinott RP | 1,894 |
| IV 같은 조건 | 2SP | 2,187 |
| IV 같은 조건, ρ=0 | FSP | 939 |
| IV 같은 조건, ρ=0.50 | FSP | 485 |
| IV 같은 조건, ρ=0.75 | FSP | 255 |
| VII, k=25, SC 증가 분산, 간격 2δ, b=1, ρ=0 | FSP | 21,778 |
| VII 같은 조건, ρ=0.50 | FSP | 13,801 |
| VII 같은 조건, ρ=0.75 | FSP | 9,067 |
| VII, k=25, MDM 증가 분산, 간격 2δ, b=1, ρ=0 | FSP | 1,504 |
| VII 같은 조건, ρ=0.75 | FSP | 675 |

표 IV와 VII 각각의 원문: https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf (pp.268–269). 논문 정규 실험의 상세 관측 PCS는 §5에서 수치가 보고되지 않았다고 설명하므로 not found. 목표 PCS와 실측 PCS를 섞지 않는다. 표에서 동일 k에서도 평균 간격 구조에 따라 예산이 크게 달라짐을 확인할 수 있다.

[실증] 같은 논문의 비정규·시계열 실험은 k=5, 목표 PCS .95, 초기 batch mean 10개, 500 macroreplications. EAR(1) 지수 주변분포의 자기상관 \(\phi\), batch size b, RawRep, 관측 PCS를 다음과 같이 보고했다. SCMIN은 최소화, SCMAX는 최대화 설정이다. 이 값은 새로운 독립 실행의 CRN 상관 \(\rho\)와 다른 축이다.

| 표 | 설정 | φ | b | 평균 RawRep | 실측 PCS |
|---|---|---:|---:|---:|---:|
| IX | SCMAX | 0 | 1 | 279 | 0.954 |
| IX | SCMAX | 0.5 | 1 | 72 | 0.772 |
| IX | SCMAX | 0.9 | 100 | 30,650 | 0.948 |
| X | SCMIN | 0 | 1 | 561 | 0.916 |
| X | SCMIN | 0.5 | 1 | 188 | 0.590 |
| X | SCMIN | 0.9 | 1 | 52 | 0.372 |
| X | SCMIN | 0.9 | 100 | 40,802 | 0.940 |

출처: Kim & Nelson (2001), Tables IX/X, p.271, https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf . 표의 PCS는 분모 500에서 얻은 보고값이며 신뢰구간 없이 이식하지 않는다. 저자가 강한 자기상관에서 배칭을 크게 할 필요가 있다고 보고했지만 b=100도 사례에 따라 .95 아래였다. 단순 분할·배칭이 모든 의존성 및 무거운 꼬리를 제거한다는 보장은 not found.

### 5.2 대규모 병렬 R&S

[실증] Ni et al. (2017) 공개 프리프린트 §4.3.1 Table 3: \(n_0=20,n_1=50,\alpha_1=\alpha_2=0.025,\beta=100,\bar r=10\). 여기서 \(\beta\)는 해당 알고리즘 파라미터이며 본문 검정력 식의 β와 다르다. 처리량 최대화 사례에서 아래 표와 같이 보고. 공개 프리프린트는 반복 수행 대신 단일 전체 선택 실행의 비용을 기록했다고 설명한다. 따라서 아래는 관측 PCS 표가 아니라 예산·시간 표다. 출처 https://arxiv.org/abs/1506.04986 ; 최종 논문 https://doi.org/10.1287/opre.2016.1577 .

| 후보 수/코어 | δ(처리량 단위) | GSP 총 관측 | NHH 총 관측 | NSGS_p 총 관측 | GSP wall sec |
|---|---:|---:|---:|---:|---:|
| 3,249 / 64 | 0.01 | 2.3×10^6 | 2.5×10^6 | 13×10^6 | 14 |
| 3,249 / 64 | 0.1 | 0.57×10^6 | 0.44×10^6 | 0.48×10^6 | 3.4 |
| 57,624 / 64 | 0.01 | 130×10^6 | 89×10^6 | 1,600×10^6 | 720 |
| 1,016,127 / 1,024 | 0.1 | 320×10^6 | 430×10^6 | 1,900×10^6 | 260 |

GSP가 모든 설정에서 관측 수와 시간을 줄인다고 주장할 수 없다(표의 반례). GSP의 PGS 보장은 정상적 모델 조건을 전제한다. 동일 표의 관측 PCS 및 신뢰구간: not found. 이 숫자를 AMS 79초짜리 physics evaluation 예산에 곱해 최적 알고리즘으로 단정하는 것도 불가능.

[조건부] Hong, Jiang & Zhong (2022)은 대규모 고정예산 후보 수 증가에서 일정 선택 성공률을 유지하는 예산 성장률 RMCS를 비교하고, 연구 설정에서 FBKT의 선형 \(O(k)\) 차수를 보인다. 이는 임의 분포·임의 δ에서 95% PCS를 보장한다는 문장이 아니다. Zhong & Hong (2022)의 KT는 고정 신뢰도 목적과 CRN 가능성을 연구한다. https://pubsonline.informs.org/doi/10.1287/ijoc.2022.1221 ; https://doi.org/10.1287/opre.2020.2065 .

### 5.3 상관·희귀 고장·heavy-tail 전이 한계

[확립/조건부] CRN은 같은 블록 내부의 공분산을 활용하고, 시간 또는 블록 사이 독립성은 별도 조건이다. 정규 분포 및 알려진/추정 분산에 기반한 R&S는 극단 꼬리나 비정상 출력으로부터 자동 보호되지 않는다. Bubeck et al. (2013)은 유한 모멘트 가정과 truncated mean, Catoni, median-of-means를 사용하는 heavy-tail bandit의 regret 결과를 제시하지만 그것을 그대로 본 R&S의 PCS 정리로 바꿀 수 없다. https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; https://doi.org/10.1109/TIT.2013.2277869 .

[권고] 후보별·층별 히스토그램, 꼬리·최댓값·실패율, paired 분산, 공분산, 시드별 극단 손실 원인을 기록한다. 극단값을 임의 제거/윈저화하면 원래 기대 비용이 아닌 수정된 estimand가 될 수 있다. 독립 블록 단위 강건 평균과 가정에 맞는 신뢰한계, 고장 층별 강제 표본 및 실제 빈도 가중 등을 고려한다. 평균 유한성/분산 상한 또는 물리적으로 확정된 유계 지원을 명시하지 못하면 정확한 finite-sample mean guarantee를 공표하지 않는다. 예를 들어 독립 \(D\in[a,b]\)가 확실히 유계라면 단측 Hoeffding형 하한 \(\bar D-(b-a)\sqrt{\log(1/\alpha)/(2n)}\)을 후보 고정 후 사용할 수 있다. 이 식은 참고 설계이며 원본 Hoeffding 논문 원문을 이번 조사에서 검증하지 못했으므로 구체적 유계 절차의 적용은 후속 검증 대상(not found). 무거운 꼬리 강건 추정의 근거 https://www.microsoft.com/en-us/research/publication/bandits-heavy-tail/ .

실제 BMW/Skoda/Toyota/Hyundai 물류 또는 TAKT AMS에서 검증된 R&S별 PCS·필요 표본 수·heavy-tail 계수: not found. 실제 엔진에서 분포 측정 전에는 15짝, 20짝, 80짝 등의 숫자를 통계적 보장과 동의어로 쓰지 않는다.

## 6. 공개 알고리즘·벤치마크·코드

| 구현 또는 논문 | 실제 제공/검증된 범위 | 사용 제안·제한 | URL |
|---|---|---|---|
| KN/FSP 2001 | 논문 §2에 초기화/스크리닝/종료 공식과 실험표 | 32팔 CRN 버전 구현의 기준, 식·정리와 단위 테스트 대조. 공식 저자 실행 가능한 코드의 현재 공개 위치는 not found | https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf |
| Rinott 1978 / Kim–Nelson 2006 | 2단계 공식과 상수 요구 | 독립 정규 출력 검증용. 확인하지 않은 상수 표를 대체하지 않음 | https://doi.org/10.1080/03610927808827671 ; https://users.iems.northwestern.edu/~nelsonb/Publications/17KimNelson.pdf |
| PRS 1.0, simulation-optimization/PRS | README: GSP, KT, FBKT; Java/Python 소스, 매뉴얼, Spark 3.4.0 및 Python 3.10/Java 1.8 명시 | 공개 코드 비교 후보. 라이선스 명시 및 실제 로컬 실행 성공: not found; 재사용 전 확인 | https://github.com/simulation-optimization/PRS |
| GSP 논문 공개 프리프린트 | 처리량 벤치마크, MPI 및 Hadoop 구현 설명, MapRedRnS 공개 링크를 논문에서 확인 | 큰 후보군에서 비교 알고리즘. 원 구현 링크의 현재 빌드 상태 not found | https://arxiv.org/abs/1506.04986 |
| SimOpt | Python 문제/솔버 테스트베드, MRG32k3a 계열 스트림, CRN, 후처리, bootstrap 및 라이선스 공개라는 저자 논문 설명 | 후보 탐색·후평가·매크로 반복의 참조 구조. SimOpt가 KN을 기본 solver로 제공한다는 증거 not found | https://github.com/simopt-admin/simopt ; https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.1287/ijoc.2023.1273 |
| Eckman 저자 소프트웨어 페이지 | RS_after_Search 저장소 링크 | 선택 후 추정 연구의 추가 검토 후보. 저장소 본문 접근 실패, 검증한 코드/라이선스 not found | https://eckman.engr.tamu.edu/software-and-code/ ; https://github.com/daveckman/RS_after_Search |
| NIST 통계 핸드북 | Bonferroni 및 정확 이항 구간 공식 | 간단하고 검증하기 쉬운 기준 절차 | https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm |

공개 구현 README 확인과 실행 검증은 구분한다. 이 보고서에서는 PRS나 SimOpt를 내려받아 실행하지 않았다. 본 프로젝트에 통합하기 전에 라이선스, commit SHA, 버전, seed/분산 가정, 병렬 결과 순서 및 참조 출력과의 일치 여부를 기록한다.

## 7. 자체 합성 Monte Carlo: 동등·근접 팔, 선택 후 확증, 오류율 판정

### 7.1 실험 설정 및 진실

[자체실험, 외부 논문 결과 아님] Python NumPy 2.3.5, SciPy 1.17.0 환경에서 실제 실행하였다. 각 설정당 독립 macroreplication R=10,000회, 후보 k=32개와 기준판 1개. 모든 결과를 최대화 방향으로 정의. 선택 블록 n은 24/28/70/80, 새 확증 블록 nH=100. 각 macroreplication의 원자료 모형은

\[
X_{ib}=\mu_i+\sqrt{\rho}Z_b+\sqrt{1-\rho}E_{ib},\quad
X_{0b}=\sqrt{\rho}Z_b+\sqrt{1-\rho}E_{0b}
\]

이고 \(Z_b,E_{ib}\)는 서로 독립 표준정규. 동일 블록 공통항은 대비에서 상쇄되므로 계산에서는 residual만 발생시킨다. 비정규 rare 설정의 1번 후보에는 평균 0인 충격 \(1-500B\), \(B\sim Bernoulli(0.002)\)를 더한다. 이는 유한분산이지만 심한 왼쪽 꼬리의 스트레스 반례(수학적 의미의 무한분산 Pareto라는 뜻은 아님). 모든 후보의 참 이득은 0이다. 본 프로젝트 고장 확률의 측정치가 아니다.

| 설정 | 참 평균(나머지 후보 및 기준판은 0) | PCS/PGS 해석 |
|---|---|---|
| equal | 모든 후보 0 | 어떤 후보도 엄격 우수하지 않음; 개선 선언은 전부 거짓; 모든 후보가 참 최선 |
| near | 후보 1만 0.1 | 참 1위는 유일하지만 간격 0.1<δ=0.5; 정확 PCS 보장 적용 불가, 모두 PGS 허용 |
| slip | 후보 1만 0.5 | IZ 경계, 정확 PCS 목표 적용; PGS ≤δ 정의상 모든 후보 허용 |
| outside | 후보 1만 0.6 | 참 1위 외 모든 후보가 δ 밖, PCS=PGS |
| rare | 모든 후보 0, 후보 1에 드문 큰 손실 | equal의 비정규 스트레스; 모든 개선 선언이 거짓 |

선택은 항상 S의 최고 표본 평균, 동률 시 낮은 index. 아래 A/B/C는 같은 잠정 승자에 대한 서로 다른 개선 승인 방식이다.

- A(나이브): 선택 표본에서 선택된 후보의 일측 paired t, α=0.05, 미보정.
- B(Bonferroni): 동일 선택 표본의 일측 paired t 하한을 32개 기준 대비에 동시 적용, α/32. 본 예산은 고정 n.
- C(locked holdout): 후보 인덱스를 선택 후 고정, 독립 RNG의 새로운 100개 paired 차이로 일측 t, α=0.05, 마진 0. 확증 결과를 보고 재선택하지 않는다.

나이브와 B는 탐색 편향을 제거한 점추정이 아니라 같은 선택 자료에 대한 다른 판정. C는 별도 자료에서 효과량 자체를 추정. R&S 이론 기반과 검정 기준: https://doi.org/10.1214/aoms/1177728845 ; https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis .

### 7.2 실험 결과: 정확 선택, 좋은 선택, 승인 및 잘못된 승인

아래 모든 분모는 각 행 10,000 macroreplications. PCS는 동률 최선 집합에 속하면 성공, PGS는 ≤δ. 승인률은 해당 절차에서 하한>0으로 판정한 횟수/R, 거짓 승인률은 참 선택 이득 ≤0인데 승인한 횟수/R(조건부 승인 중 비율 아님). 선택·확증 평균 편향은 선택된 후보 참 평균 대비 추정 오차를 R번 평균한 합성 출력 단위. 표의 수치는 직접 실행 결과.

| 설정 | ρ | n | PCS % | PGS % | 승인 A % | 승인 B % | 승인 C % |
|---|---:|---:|---:|---:|---:|---:|---:|
| equal | 0 | 24 | 100.00 | 100.00 | 38.35 | 2.62 | 5.06 |
| equal | 0.6 | 24 | 100.00 | 100.00 | 38.53 | 2.62 | 5.22 |
| near | 0.6 | 24 | 12.49 | 100.00 | 40.15 | 3.04 | 8.44 |
| slip | 0 | 24 | 64.05 | 100.00 | 58.77 | 9.22 | 63.98 |
| slip | 0 | 80 | 98.32 | 100.00 | 93.23 | 54.72 | 95.18 |
| slip | 0.6 | 24 | 94.52 | 100.00 | 85.05 | 32.57 | 94.76 |
| slip | 0.6 | 80 | 100.00 | 100.00 | 99.95 | 96.81 | 100.00 |
| rare | 0.6 | 24 | 100.00 | 100.00 | 97.38 | 93.79 | 78.08 |
| outside | 0 | 24 | 79.30 | 79.30 | 68.21 | 14.84 | 80.12 |
| outside | 0 | 80 | 99.75 | 99.75 | 98.52 | 77.09 | 99.19 |
| slip | 0 | 70 | 97.04 | 100.00 | 90.53 | 46.81 | 94.18 |
| slip | 0.6 | 28 | 97.25 | 100.00 | 89.68 | 40.75 | 97.38 |

| 설정 | ρ | n | 거짓 승인 A % | 거짓 승인 B % | 거짓 승인 C % | 선택 편향 | 확증 편향 |
|---|---:|---:|---:|---:|---:|---:|---:|
| equal | 0 | 24 | 38.35 | 2.62 | 5.06 | +0.4217 | −0.0009 |
| equal | 0.6 | 24 | 38.53 | 2.62 | 5.22 | +0.2662 | +0.0017 |
| near | 0.6 | 24 | 34.53 | 2.63 | 4.70 | +0.2611 | +0.0003 |
| slip | 0 | 24 | 16.51 | 1.40 | 1.75 | +0.2343 | −0.0007 |
| slip | 0 | 80 | 1.02 | 0.23 | 0.15 | +0.0078 | −0.0014 |
| slip | 0.6 | 24 | 3.08 | 0.32 | 0.24 | +0.0322 | −0.0009 |
| slip | 0.6 | 80 | 0 | 0 | 0 | −0.0009 | −0.0008 |
| rare | 0.6 | 24 | 97.38 | 93.79 | 78.08 | +0.9662 | −0.0226 |
| outside | 0 | 24 | 9.78 | 1.02 | 1.12 | +0.1506 | +0.0006 |
| outside | 0 | 80 | 0.20 | 0.06 | 0.02 | +0.0008 | −0.0011 |
| slip | 0 | 70 | 1.75 | 0.36 | 0.15 | +0.0187 | −0.0020 |
| slip | 0.6 | 28 | 1.53 | 0.26 | 0.13 | +0.0164 | +0.0007 |

해석: 동일 평균에서 선택 오차 평균이 +0.42 또는 +0.27 정도로 나타났으나 독립 확증의 평균 편향은 0에 가까웠다. 24개 블록의 near 설정은 진짜 1위를 약 12.5%만 고르지만 전부 δ 이내인 사례다. 알려진 분산 기준으로 설계한 70/28 블록의 slip은 목표 95% PCS보다 높은 관측 결과를 얻었다. 그러나 같은 표의 PGS=100%는 δ 경계 정의에 의한 것으로 우수한 PCS를 보증하는 추가 증거가 아니다. outside의 24 블록은 잘못된 선택이 20.7%, 80 블록은 0.25%였다.

rare에서 t 검정과 Bonferroni 모두 실패. Bonferroni는 유효한 개별 검정의 오류를 합산하는 방법이지 invalid marginal p-values를 고치는 방법이 아니다. 특히 rare 후보는 충격이 관측되지 않으면 실제 0인 평균이 표본에서 약 +1로 보인다. 확증 100개에서 그 충격을 한 번도 못 볼 확률은 \(0.998^{100}\approx0.819\) (자체 계산, 독립 가정). 독립 holdout조차 이 분포에 대해 평범한 t 검정의 5% 오류를 보장하지 않는다. 강건 방법도 특정 유한 모멘트나 경계 가정이 필요하다. https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://www.microsoft.com/en-us/research/publication/bandits-heavy-tail/ .

### 7.3 명시된 오류율 초과 절차의 기각

[확립/권고/자체계산] R번 독립 macroreplication, 실패 수 x에 대해 \(\hat p=x/R\). 실패 사건은 null 시 거짓 개선 선언, IZ에서 참 최선 미선택, δ 바깥 선택 등 별개 정의를 사용한다. 정확 이항 Clopper–Pearson 구간은 베타 분포 분위수로
\[
L=Q_{\mathrm{Beta}(x,R-x+1)}(\gamma/2),\quad
U=Q_{\mathrm{Beta}(x+1,R-x)}(1-\gamma/2),
\]
경계 x=0이면 L=0, x=R이면 U=1. NIST: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

검증 suite는 null 3설정 × A/B/C의 9개, slip 6설정의 정확선택 오류 6개, outside 2설정의 PGS 오류 2개, 총 17개 결과를 한 가족으로 삼는다. 본 보고서에서 선택한 보수적 양측 동시 오차 0.05/17, 각 꼬리 0.05/34. declared cap=0.05. 판정: L>cap이면 **기각**, U≤cap이면 해당 합성 셀에서 상한 기준 통과, 나머지는 불충분(보류). 이 비교 목록 및 임계값은 본 연구에서 작성한 검증 설계로 실제 엔진에 대한 사전등록이 아니다. 아래 CI는 동일 합성 결과에 대한 직접 계산이며 절차 수정 후에는 별도 검증 seed를 사용해야 한다.

| 오류 사건 | 실패 수/10,000 | 관측 % | 동시 CI % | 판정 |
|---|---:|---:|---|---|
| equal ρ0, A 거짓 승인 | 3835 | 38.35 | 36.91–39.81 | 기각 |
| equal ρ0, B | 262 | 2.62 | 2.17–3.13 | 통과 |
| equal ρ0, C | 506 | 5.06 | 4.43–5.75 | 보류 |
| equal ρ.6, A | 3853 | 38.53 | 37.09–39.99 | 기각 |
| equal ρ.6, B | 262 | 2.62 | 2.17–3.13 | 통과 |
| equal ρ.6, C | 522 | 5.22 | 4.58–5.91 | 보류 |
| rare, A | 9738 | 97.38 | 96.87–97.83 | 기각 |
| rare, B | 9379 | 93.79 | 93.04–94.49 | 기각 |
| rare, C | 7808 | 78.08 | 76.83–79.30 | 기각 |
| slip ρ0, n24 정확 오선택 | 3595 | 35.95 | 34.53–37.39 | 기각 |
| slip ρ0, n80 | 168 | 1.68 | 1.32–2.10 | 통과 |
| slip ρ.6, n24 | 548 | 5.48 | 4.83–6.19 | 보류 |
| slip ρ.6, n80 | 0 | 0 | 0–0.07 | 통과 |
| slip ρ0, n70 | 296 | 2.96 | 2.48–3.50 | 통과 |
| slip ρ.6, n28 | 275 | 2.75 | 2.29–3.27 | 통과 |
| outside ρ0, n24 나쁜 선택 | 2070 | 20.70 | 19.51–21.93 | 기각 |
| outside ρ0, n80 | 25 | 0.25 | 0.13–0.44 | 통과 |

C의 정규 null 셀에서 5.06%, 5.22%라고 관측됐다고 해서 명목 5% 검정이 통계적으로 위반했다고 단정하지 않는다. 이론상 경계 5%에 정확한 절차는 유한 반복으로 상한이 5% 이내라고 입증하기도 어렵다. 프로젝트에서 감사 통과를 위한 여유가 필요하면 운영 α를 0.025 또는 0.04 등 cap보다 낮게 별도로 사전 결정하고 새로운 suite로 검증한다(예시 정책값). 반대로 불합격 표가 나오면 해당 조건에 대한 선언을 취소한다. 실제 배포 모집단에서 95% 보장을 증명한 것은 아니며, 여러 분포를 검증해도 미시험 분포에 대한 보장이 되지 않는다.

### 7.4 하나의 승자를 실제 새 시드로 확증한 별도 예제

[자체실험] macro 실험과 분리된 SeedSequence roots 33900–33902, 80 선택 블록과 독립 확증 100블록, ρ=0.6, 후보 32개. 다음은 각 설정의 단 한 번 실행 예시이고, 대표적 수치라고 추정하지 않는다.

| 설정 | 선택 ID(1-based) | 선택 개선 | 확증 개선 | 확증 일측 95% 하한 | 양측 95% CI | 판정(m=0) |
|---|---:|---:|---:|---:|---|---|
| equal | 22 | +0.1675 | −0.2158 | −0.3736 | [−0.4044,−0.0272] | 보류 |
| near | 1 | +0.1396 | +0.0997 | −0.0585 | [−0.0893,+0.2888] | 보류 |
| outside | 1 | +0.5721 | +0.5602 | +0.4177 | [+0.3899,+0.7306] | 확증 |

이 사례에서 outside는 기준판 대비 양의 개선을 확인했으나 그 CI가 다른 31개 후보와 비교해 유일 최선임을 확증한 것은 아니다. 최선 주장에는 선택 단계의 별도 PCS 보장 또는 MCB가 필요하다. near 후보 1은 실제 좋은 후보이나 승인에 필요한 증거가 부족했으므로 이득 없음으로 단정하지 않는다.

### 7.5 재현 코드(본 채팅에서 사용한 알고리즘)

아래 코드는 보고된 실험과 동일한 배열 shape, RNG 분리, batch 및 순서, seed roots를 명시한 재현용이다. 표의 소수점 반올림 전 결과는 count로 보존된다. Python의 환경은 앞서 명시한 버전. 방법론 URL: https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm . 코드와 출력은 본 보고서에서 작성·실행한 것이며 공개 연구자의 코드 복사본이 아니다.

~~~python
import numpy as np
from scipy.stats import t, norm, beta

R, k, delta, alpha, nh = 10000, 32, .5, .05, 100

def run(case, rho, n, seed):
    rng1, rng2 = [np.random.default_rng(s)
                  for s in np.random.SeedSequence(seed).spawn(2)]
    mu = np.zeros(k+1)
    if case == 'near': mu[1] = .1
    if case == 'slip': mu[1] = .5
    if case == 'outside': mu[1] = .6
    out, sums = np.zeros(8), np.zeros(2)
    for start in range(0, R, 200):
        b = min(200, R-start)
        e = rng1.normal(size=(b,n,k+1))*np.sqrt(1-rho)
        if case == 'rare':
            e[:,:,1] += 1-500*(rng1.random((b,n)) < .002)
        d = e[:,:,1:] - e[:,:,:1] + mu[1:]
        avg = d.mean(axis=1)
        se = d.std(axis=1,ddof=1)/np.sqrt(n)
        w = avg.argmax(axis=1)
        ii = np.arange(b)
        a, s, truth = avg[ii,w], se[ii,w], mu[1:][w]
        # Only the already selected arm and the baseline on fresh seeds.
        h = rng2.normal(size=(b,nh))*np.sqrt(2*(1-rho))+truth[:,None]
        if case == 'rare':
            h += (w==0)[:,None]*(1-500*(rng2.random((b,nh)) < .002))
        ha, hs = h.mean(axis=1), h.std(axis=1,ddof=1)/np.sqrt(nh)
        naive = a > t.ppf(.95,n-1)*s
        bonf = a > t.ppf(1-alpha/k,n-1)*s
        hold = ha > t.ppf(.95,nh-1)*hs
        out += [np.sum(truth==mu[1:].max()),
                np.sum(mu[1:].max()-truth<=delta),
                naive.sum(), bonf.sum(), hold.sum(),
                np.sum(naive & (truth<=0)),
                np.sum(bonf & (truth<=0)),
                np.sum(hold & (truth<=0))]
        sums += [np.sum(a-truth), np.sum(ha-truth)]
    return out.astype(int), sums/R

cases = [('equal',0,24), ('equal',.6,24), ('near',.6,24),
         ('slip',0,24), ('slip',0,80), ('slip',.6,24),
         ('slip',.6,80), ('rare',.6,24), ('outside',0,24),
         ('outside',0,80), ('slip',0,70), ('slip',.6,28)]
results = [run(c,r,n,33000+j) for j,(c,r,n) in enumerate(cases)]
for label, (counts, bias) in zip(cases, results):
    print(label, counts, np.round(bias,4))

# Known variance planning bound.
for rho in (0,.6):
    print('n', rho, np.ceil(2*(1-rho)*norm.ppf(1-.05/31)**2/.5**2))

# Family of 17 audit error proportions; simultaneous two-sided CP.
xs = []
for idx in (0,1,7):
    xs.extend(results[idx][0][5:8])
for idx in (3,4,5,6,10,11):
    xs.append(R-results[idx][0][0])
for idx in (8,9):
    xs.append(R-results[idx][0][1])
assert len(xs)==17
tail = .05/(2*len(xs))
for x in xs:
    lo = beta.ppf(tail,x,R-x+1) if x else 0
    hi = beta.ppf(1-tail,x+1,R-x) if x<R else 1
    verdict = 'reject' if lo>.05 else ('pass_cell' if hi<=.05 else 'inconclusive')
    print(x, x/R, lo, hi, verdict)

# New example: three entirely separate roots, no reuse of macroreplications.
for name,gap,seed in [('equal',0,33900),('near',.1,33901),('outside',.6,33902)]:
    a,b = [np.random.default_rng(s)
           for s in np.random.SeedSequence(seed).spawn(2)]
    mu = np.zeros(k); mu[0] = gap
    e = a.normal(size=(80,k+1))*np.sqrt(.4)
    d = e[:,1:]-e[:,:1]+mu
    w = d.mean(axis=0).argmax()
    h = b.normal(size=100)*np.sqrt(.8)+mu[w]
    m, se = h.mean(), h.std(ddof=1)/10
    print(name,w+1,d.mean(axis=0)[w],m,m-t.ppf(.95,99)*se,
          (m-t.ppf(.975,99)*se,m+t.ppf(.975,99)*se))
~~~

### 7.6 실제 엔진 절차 검증에 추가할 합성/준실물 셀

[권고] 위 실험은 equal, near, IZ 경계, IZ 바깥, 심한 희귀 손실, ρ=0/0.6만 포함한다. 정규 이분산, 음의 CRN 상관, 자기상관 블록, 다층 가중, 불완전 paired block, 분산 0, 비용 장부의 말단 미완료 편향, 실행 중단/시간 초과, 순차 KN/GSP/FBKT 구현 비교는 본 채팅에서 실행하지 않았다(not found). 운영 도입 전 다음을 포함한다.

| 시험 | 참 진실과 기대 동작 |
|---|---|
| 완전 동일 팔 및 기준 복제 | 거짓 채택률만 확인. 임의 참 1위 ID를 지정해 PCS 실패로 계산하지 않음 |
| unique best gap 0.1δ, δ, 1.2δ, 다중 동률 | 정확 PCS는 전제 성립 영역, PGS는 별도 계산; 잘못된 후보 선택·보류를 분리 |
| 분산 비대칭, 양·음의 CRN | 실제 대비 분산으로 예산 조절. KN paired 공분산 및 초기화 검증 |
| 시간/상태 분기 중복 | 블록 독립이 깨지는 사례를 탐지하거나 다른 통계 절차로 전환 |
| 희귀 큰 손실, 고장 과표집 | 참 가중 평균과 coverage, 실패 빈도 회복; 미관측 고장 경고 |
| 선택 중 예산 중단 | winner claim/guaranteed PCS 금지, budget-exhausted |
| holdout 유출 및 반복 조회 | 재선택 방지, 오염 상태 기록, 신규 실험 ID 요구 |
| 블록·기준 캐시 재사용 | 기준 버전과 시드 매칭 검증, 불완전 블록의 제외 규칙 적용 |
| 여러 보호 지표/비용 가중치 선택 | 선언된 가족과 오류 배분 그대로 적용, 선택 후 새 지표 금지 |

매 시험에서 총 정책 평가 수, wall-clock, 유효 블록, 선택 지표, 참/추정 regret, 정확 선택/δ-good 선택, 거짓 승인, 승인 검정력, 확증 coverage, 보류 비율을 기록한다. 매크로 반복의 독립 seed root를 코드 최적화용 suite와 출시 판정 suite로 분리한다. 보장 조건 밖의 분포에는 조건부 보고와 실패 셀을 유지한다. 근거: https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; https://arxiv.org/abs/1506.04986 ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

## 8. 프로젝트에 옮길 평가 원장과 실행 순서

### 8.1 배차 정책: 유한 지평 비용과 OTIF

[권고] 프로젝트 내부 계약의 현재 기준판을 versioned control로 사용. 비용 개선은 run 단위 paired 차이로 측정. OTIF는 정의상 해당 지평 내 기한 도래 작지 중 기한 안에 완료된 작지의 비율(분모는 전체 기한 도래 작지, 미완료 포함). 비용 장부의 지평 말단 미완료 지각료가 0인 의심 문제를 해결하거나 ledger version을 고정해 문제의 영향에 대한 분석을 별도로 명시한다. 잘못 정의된 목적함수에 대해 R&S가 정확한 순위를 찾더라도 배포 목적의 정확한 개선을 뜻하지 않는다. 이 내부 이슈의 공개 근거 URL: not found, 첨부 00-PROJECT-BRIEF.md. 외부 통계 근거(정의된 기대 성과 최대화): https://arxiv.org/abs/1506.04986 .

권장 실행: 비용의 주효과를 사전에 정의하고 OTIF 비열등·법규·막힌 작지 등 보호 계약을 평가. 판 고정 균등 비교와 배포 가중 효과를 분리. 비용과 정시율의 기준 시뮬레이션 성능이 상반될 때 선택 후 유리한 지표로 바꾸지 않는다. 배차 후보 family에 현재 사용 중인 규칙과 변형 생성 규칙을 고정한다. 확증 시드의 실제 세계가 서로 독립인지 확인. 업무 지평/비용 장부 버전까지 동일해야 캐시 기준판을 재사용한다.

### 8.2 AMS 정비/레버: 오프라인 정책 검증과 온라인 제한

[권고] 내부 자료의 약 79초/후보 및 120초 예산이 현재도 성립한다고 가정하면 한 의사결정에서 순차 실행으로 수십 후보를 직접 비교하는 것은 불가능하다(단순 예산 산술, 실제 실행 속도 재측정 필요; 공개 URL not found). 따라서 오프라인에서 후보 생성·필터링·점수 모델을 포함한 **의사결정 절차 전체**를 팔로 놓고, 고장 세계를 블록으로 묶어 비교한다. 온라인에서 현재 고장 진실을 몰래 넣은 oracle과 실제 정책의 정보 집합을 분리한다. oracle 결과는 가능성 진단이지 운영 성능이 아니다. 후보 생성 실패/평가 불가/시간 초과를 임의로 빼지 말고 분모에 남긴다. 경제 보호조건과 물리 해결을 분리하고 완전한 end-to-end 해결률도 기록한다. 오프라인에서 찾은 임계값을 홀드아웃에 적용하기 전에 동결한다. 참고: https://users.iems.northwestern.edu/~nelsonb/Publications/BoeselNelsonKim.pdf ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis .

### 8.3 상태와 기록의 최소 스키마

아래는 이 보고서에서 제안한 구현 계약이며 실제 코드 스키마를 읽어 검증한 것은 아니다.

~~~yaml
experiment_id: X033-example
baseline_hash: frozen
candidate_family_hash: frozen
candidate_ids: []
candidate_generation_version: frozen
population:
  estimand: deployment_weighted_mean_run_improvement
  strata: []       # scenario_id, fault_type, weight, n_blocks
  weights_source: declared_or_unknown
  unit: independent_world_block
metrics:
  primary: cost_saving_per_run
  otif_denominator: all_orders_due_in_horizon
  ledger_version: frozen
  constraints: []
rng:
  exploration_seed_manifest_hash: frozen
  selection_seed_manifest_hash: frozen
  holdout_seed_manifest_hash: sealed
  block_key: world_id
  streams: []
selection:
  method: fixed_budget_or_KN
  k: 32
  delta: null
  target_pcs: null
  target_pgs: null
  alpha_selection: null
  initial_blocks: null
  max_policy_evaluations: null
  max_wall_seconds: null
  information_available: []
  candidate_tie_break: deterministic
holdout:
  selected_candidate_hash: frozen_before_open
  n_blocks: null
  alpha: null
  minimum_improvement: null
  no_reselection: true
  opened_at: null
results:
  selection_effect: null
  simultaneous_interval: null
  holdout_effect: null
  holdout_interval: null
  pcs_assumption_verified: false
  actual_evaluations: null
  excluded_blocks_with_reason: []
  verdict: provisional
~~~

제안하는 상태: proposed → registered → exploring → candidate_frozen → selection_finished 또는 budget_exhausted → winner_frozen → holdout_opened → confirmed / not_confirmed / invalidated. 별개 상태로 procedure_validated / procedure_rejected / inconclusive. 후보 선택과 성능 판정, procedure 오류 검증의 세 원장을 연결하되 같은 상태 필드로 덮어쓰지 않는다.

### 8.4 추천 보고 문구

"배포 모집단 W, 독립 세계 블록 n, 후보군 k 및 기준판 버전 V에서 선택 절차 A를 실행했다. 선택 예산 B, δ 및 목표 PCS/PGS는 사전 선언했다. 잠정 승자는 i이며 선택 성과는 탐색 추정량이다. 봉인 해제 전 고정된 i와 기준판을 새 H 블록에서 비교한 평균 개선은 d, 양측 CI [l,u], 사전 계약의 일측 하한 l1이다. 제약 및 결측 판정은 각각 ...이다. 실제 최선 후보 여부는 [보장 조건 만족/불명/보류]이고, 배포 모집단의 개선 채택 여부는 [확증/미확증]이다."

이는 본 보고서의 추천 문구이며 독립 홀드아웃 및 다중비교 문헌에 기반한다. https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis .

## 9. 확인되지 않은 항목 및 의사결정

- 1995년 지정 두 논문의 출판사 초록과 DOI 확인. 저자 PDF 링크를 시도했으나 1건은 접근 실패, 다른 1건은 텍스트/화면 확인 실패. 원문 상세 표의 실제 PCS/표본 예산은 not found. S3/S4의 접근 가능한 본문으로 구체적 수식을 보완.
- 공개 GSP/PRS/SimOpt 저장소의 현재 코드 실행 결과, 라이선스 적합성(PR S 특히), 최신 커밋 상태는 not found. README 및 논문으로 존재와 역할만 확인했다.
- 본 자체실험은 정규/희귀 충격 합성모형에서 고정 표본 비교를 실행했다. KN, Rinott, GSP, KT, FBKT 자체의 구현 재현이나 실제 TAKT 코드 실행은 하지 않았다. 프로젝트에서 필요한 배포 가중치, 분산, 절차별 최적 표본 예산, 실물 공장 검증 데이터는 not found.
- 제안한 선택 α=5%, 홀드아웃 α=5%, δ=.5, k=32, 시드 nH=100, audit family 17은 연구 예시이며 사용자의 실제 도입 결정이 아니다. 합산 전체 오류 5%를 주장하지 않는다. 실제 선택 budget, 최소 개선, 모집단 가중치, 오류 예산을 별도 결정해야 한다.
- 검색은 INFORMS/ACM/IEEE 관련 논문, 저자 공개 원문, NIST, 구현 저장소를 중심으로 했으며 체계적 문헌고찰의 모든 데이터베이스·인용망을 완전 탐색한 것은 아니다. 수치가 공개되지 않거나 원문에서 확인되지 않은 항목을 추정하여 채우지 않았다.
- 확립된 정리와 가정에 맞는 보장, 특정 논문의 사례 성능, 합성 반례, 운영 권고를 분리했다. 실제 엔진에 대한 보장은 추가 실험과 평가 계약 승인을 요구한다.

## 10. 최종 권고 ↔ 근거 URL 매핑

| ID | 권고 | 판정 / 근거 범위 | 출처 URL(전문) |
|---|---|---|---|
| R01 | 후보 가족·목적·δ·오류 및 선택 예산을 고정 | 확립된 R&S 문제 정의 + 운영 권고 | https://doi.org/10.1214/aoms/1177728845 ; https://users.iems.northwestern.edu/~nelsonb/Publications/17KimNelson.pdf |
| R02 | 배포 모집단·고장 빈도·분모 명시, 과표집을 층 가중으로 보정 | 기대값 및 분산의 자체 유도, 운영 권고 | https://arxiv.org/abs/1506.04986 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| R03 | 동일 세계 시드 블록으로 기준판을 공유하고 블록 간 독립을 확보 | CRN 이론·RNG 구현 | https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://www.iro.umontreal.ca/~lecuyer/myftp/streams00/opres-streams-2002.pdf |
| R04 | 최선 PCS, δ 이내 PGS, 기준 대비 개선을 별도 정의 | 확립 | https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; https://arxiv.org/abs/1506.04986 |
| R05 | 초기 고정 예산 + Bonferroni 동시구간을 기준 구현으로 | 유효한 주변 구간 및 고정 family 조건 | https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 |
| R06 | MCB로 최선 후보 대비 불확실성과 경쟁 집합 제시 | 확립 및 S1 출판사 초록 | https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| R07 | 독립 정규 후보는 Rinott, CRN paired 후보는 KN/검증된 CRN 절차 고려 | 조건부 정리 | https://doi.org/10.1080/03610927808827671 ; https://users.iems.northwestern.edu/~nelsonb/Publications/17KimNelson.pdf ; https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf |
| R08 | 고정시간 예산 소진 시 보류 또는 고정예산으로 명시 | 알고리즘 보장 범위 + 운영 권고 | https://pubsonline.informs.org/doi/10.1287/ijoc.2022.1221 ; https://arxiv.org/abs/1506.04986 |
| R09 | 선택 점추정은 개선량 확증으로 표시하지 않음 | optimizer's curse 확립 | https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451 |
| R10 | 선택된 하나의 고정 승자를 잠긴 새 시드로 확인; 차순위 재선택 금지 | 적응 분석 연구 + 조건부 불편성 유도 | https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis ; https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451 |
| R11 | 여러 가설을 보고하면 Holm 또는 동시 CI·사전 오류 분배 | FWER | https://www.jstor.org/stable/4615733 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| R12 | 희귀 손실·상관·분산 구조에 대한 스트레스 시험; t 검정을 무조건 이전하지 않음 | 논문 실증 및 heavy-tail 조건부 연구; 자체 합성 결과 §7 | https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; https://doi.org/10.1109/TIT.2013.2277869 |
| R13 | 매크로 반복으로 false selection/false adoption과 정확 이항 CI를 측정, cap 초과 절차 기각 | NIST 정확 이항 + 자체 audit 설계 | https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| R14 | PRS 및 SimOpt를 비교 참조로 사용하되 실행·라이선스·적용 가정 별도 확인 | 공개 구현/저자 논문 | https://github.com/simulation-optimization/PRS ; https://github.com/simopt-admin/simopt ; https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.1287/opre.2020.2065 |
| R15 | 배차 장부/OTIF 계약 및 AMS 후보 생성부터 정비까지 절차 전체를 버전 고정 | 운영 권고, 프로젝트 실측 공개 URL not found | https://arxiv.org/abs/1506.04986 ; https://users.iems.northwestern.edu/~nelsonb/Publications/BoeselNelsonKim.pdf ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis |
