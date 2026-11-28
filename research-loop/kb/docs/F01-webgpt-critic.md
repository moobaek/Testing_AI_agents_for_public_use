---
id: F01-webgpt-critic
question_id: F01
domain: factory-sim
source: webgpt-critic
title: 설비 겨냥 — 진짜 문제 설비를 상위 몇 위 안에 넣기 · 후보를 빨리 거르기
origin: AMS 깔때기 근본 원인(11-10) — 위치 14/71 · 후보 평가 1개에 79초
---
# F01 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F01 반대 증거 · 실패 사례 — AMS의 설비 근본원인 순위와 제한시간 내 레버 선택을 언제 믿으면 안 되는가

조사일: 2026-11-29. 범위: 직렬 다단계 생산라인의 고장 검출 이후 설비 위치 추정, 순위 결합, 저비용 레버 선별, 제한시간 내 시뮬레이션 배분, 순차 검사·정비. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md (master의 원문을 GitHub 플러그인으로 읽음). 그 보고서의 추천 방법을 다시 소개하는 대신 그 방법이 성립하지 않는 조건을 조사한다. 일반 채팅 웹 검색으로 조사했으며 별도의 Deep Research는 사용하지 않았다.

## 0. 판정 요약

**반대 시각에서의 결론: AMS의 0/81을 '고급 인과 모델이 없어서'라고 진단하는 것은 아직 이르다. 관측 불가능성, 평가 분모 혼용, 조치 불가능성, 경제 판정의 병목을 각각 반증해야 한다.** 특히 다음 네 주장은 일반 조사에서 제시한 방향에 대한 채택 조건이지 방향 자체를 부정하는 것이 아니다.

1. 전파 보정이나 인과 발견은 관측된 고장 지문이 서로 구별될 때에만 위치 추정력을 높인다. 지문이 동일하거나 측정 주기가 너무 느리면 알고리즘을 복잡하게 해도 정답을 알 수 없다. Ding et al. (2003), IEEE Transactions on Robotics and Automation; Gong et al. (2015), ICML. https://aml.engr.tamu.edu/wp-content/uploads/sites/164/2017/11/J4.pdf ; https://proceedings.mlr.press/v37/gongb15.html
2. PCA 재구성 기여도(RBC) 역시 만능이 아니다. 다중 센서 고장에서는 단변량 진단이 더 잘 작동한 사례가 있으며, PCA 부분공간 차원이 1인 경우 특정 RBC가 구별력을 잃는다는 이론적 반례가 있다. Van den Kerkhof et al. (2013), Chemical Engineering Science; Ji et al. (2016), Journal of Process Control. https://doi.org/10.1016/j.ces.2013.08.007 ; https://doi.org/10.1016/j.jprocont.2016.01.011
3. 여러 모델의 합의는 여러 독립 증거가 아니다. 단순 규칙이 복잡한 RCA를 이기는 벤치마크도 있고, 더 복잡한 벤치마크에서는 둘 다 실패한다. 동일 센서·동일 PCA로 만든 여러 순위의 중복 투표를 조심해야 한다. Deng et al. (2014), JASA; Fang et al. (2025), arXiv preprint. https://doi.org/10.1080/01621459.2013.878660 ; https://arxiv.org/html/2510.04711v1
4. 저비용 후보 평가를 늘리는 것이 정확한 후보 평가를 늘리는 것과 같지 않다. 특히 시뮬레이션 시간이 분할되지 않거나 저충실도 순위가 역전되면 racing은 효과가 없거나 더 나빠진다. 고전 OCBA의 점근적 배분도 작은 예산과 상관된 시드에서는 적절하지 않을 수 있다. Pfisterer et al. (2022), AutoML; Fu et al. (2007), INFORMS Journal on Computing; Cao et al. (2025), EJOR. https://proceedings.mlr.press/v188/pfisterer22a ; https://doi.org/10.1287/ijoc.1050.0141 ; https://doi.org/10.1016/j.ejor.2025.04.015

### 증거 등급 및 제한

- **확립(조건부)**: 명시된 가정 아래의 수학적 정리·반례, 원 데이터의 라벨 구조, 프로젝트 수치에서 직접 도출되는 산술.
- **실험적 반대 증거**: 저자들이 제시한 특정 시뮬레이션/데이터셋 비교에서의 실패·무효·열세. 모든 산업에 적용되는 보편 법칙은 아니다.
- **논쟁/미검증**: 논문의 실험 범위를 넘어서는 일반화, 12공정 반도체 라인 실시간 적용, 시뮬레이터의 레버 경제성. 특히 preprint는 동료평가 여부와 독립 재현 여부를 구별한다.
- **제안**: 아래 AMS 실험·수식·판정 계약 중 저자가 직접 제시한 것이 아닌 것은 이 보고서의 설계안 또는 계산용 반례로 표시한다. 새로운 임계값이나 개선율을 측정치처럼 제시하지 않는다.
- 접근 범위: 공개 원문 HTML(예: Fang 등), 데이터 원 배포처(UCI), 학회 논문 레코드·초록(PMLR), 출판사 공개 초록과 공개 본문 일부를 확인했다. Elsevier 일부 원문 열기는 403으로 차단되어 공개 초록/섹션 스니펫 범위의 결과만 사용한다. 전문에만 있을 세부 표, 원시 재현 실험 및 AMS 실제 실행 검증은 not found 또는 미실행으로 표시한다. 반례·재평가를 정식 재현 실패와 혼동하지 않는다.

## 1. 먼저 반증할 내부 가설: 정말 순위만 문제인가?

내부 출처: 질문 및 프로젝트 파일 01-FACTORY-SIM-BRIEF.md (2026-11-28, 잠정 내부 계측); 기존 GitHub 조사에 동일 수치가 기록되어 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md

| 내부 측정 | 단순 계산 | 무엇을 주장할 수 없는가 |
|---|---:|---|
| 검출 59/65 | 90.8% | 전체 81건에 대한 검출 확률이라고 부를 수 없음 |
| 설비 정답 14/71 | 19.7% | 검출 59건에 대한 조건부 확률이라는 보장이 없음 |
| 복수 허용 설비 정답 42/71 | 59.2% | 복수 후보 수와 규칙 미상; Hit@3 또는 Hit@5로 전용 금지 |
| 원인 정답 8/71 | 11.3% | 설비 정답 14건 중 몇 건인지 교차표 필요 |
| 연결 레버 7/71 | 9.9% | 실제 조작 가능하고 유효한 레버라는 보장 없음 |
| 실제 해결 0/81 | 0% | 물리적으로 회복 불가능한 사건의 비율은 아님 |
| 설비 1위 정답 16/92 | 17.4% | 위 71건과 동일 모집단인지 확인 필요 |
| 실제 평가 후보가 정답 설비 10/62 | 16.1% | 후보 확대만으로 경제 판정을 통과한다는 뜻 아님 |
| 정답 설비 직접 정비 물리 해소 5/5 | 100% (5건) | 정답 설비 정비의 보편적 성공확률 아님 |
| 별도 표적 실험: 물리 해소 6건 중 경제 조건 실패 5건 | 83.3% | 모든 사건에 대한 경제 실패율 아님 |

이 분모들을 연쇄 곱해서 최종 성공률을 추정하면 안 된다. 같은 사건 ID·관측 시점·시드·판정 기준으로 연결한 교집합이 없다. 정비 5/5도 독립 동일분포 Bernoulli라는 강한 가정 아래 단측 95% 정확 하한은 $0.05^{1/5}=0.549$일 뿐이다. 0/81의 같은 가정하 단측 상한은 $1-0.05^{1/81}=0.0363$이다. 이는 관측 모두 성공/실패의 확률을 역산한 계산으로, 사건 의존성·선택된 표적 실험 때문에 실제 AMS 신뢰구간으로 사용하지 않는다. 외부 근거가 아닌 내부 수치에서의 계산이다.

**반증 실험 (제안)**: 사건별로 (i) 검출 가능, (ii) 관측으로 설비 분리 가능, (iii) 검색 풀에 정답 존재, (iv) 현재 조작 가능한 레버 존재, (v) 정답 레버가 물리 개선, (vi) 같은 시드 무조치 대비 경제 개선, (vii) 120초 내 완료를 각각 기록한다. 정답 원인을 강제로 공급한 oracle 실험과 레버 강제 실행 oracle 실험을 분리한다. oracle은 오직 오프라인 상한 진단용이며 제품의 입력으로 금지한다. 실제 물리 성공 5건은 직접 정비한 조건에 국한되므로 정답을 찾아도 경제 조건이 남는다. 소모품(5건 중 4건 이미 정비 승인), 짧게 스스로 끝나는 사람·사고·차량 이벤트는 별도 상태로 평가한다.

## 2. 다단계 위치 추정의 근본 한계: 식별 가능성과 관측 가능성

### 2.1 Stream-of-variation (SoV): 전파 모델을 맞추어도 해가 유일하지 않을 수 있다

Ding, Ceglarek & Shi (2002), Journal of Manufacturing Science and Engineering, 124(2), 313–322는 고정구 기하와 센서 배치에 따른 공정 지문을 사용하며 공정 내·공정 간·전체 공정 진단 가능성을 따로 분석했다. https://doi.org/10.1115/1.1445155 . 기존 조사에서는 SoV 모델의 장점을 강조했다. 이에 추가하여 Ding, Kim, Ceglarek & Jin (2003), IEEE Transactions on Robotics and Automation, 19(4), 543–556은 검사에 적절한 센서 배치와 변동 원인 진단을 위한 센서 배치가 다르다는 문제에 집중했다. https://aml.engr.tamu.edu/wp-content/uploads/sites/164/2017/11/J4.pdf . 이 문헌은 자동차 조립 치수 변동 연구이지 반도체 12단계 전체 성능의 검증은 아니다.

**수학적 반례(이 보고서의 선형화)**. 공정별 품질 상태 $x_s$, 국소 고장 크기 $f_s$, 측정 $y_s$에 대해

$$x_s=A_s x_{s-1}+B_s f_s+w_s,\qquad y_s=C_s x_s+v_s.$$

관측 가능한 측정(동일 제품 또는 시간창)을 쌓으면 $\mathbf y=G\mathbf f+\boldsymbol\epsilon$이며, $G$의 설비 $i$에 해당하는 열/블록 $G_i$가 전파 지문이다. $G$의 단위는 측정 단위/고장 강도 단위, $\mathbf y$는 측정 편차, $\mathbf f$는 고장 강도, $\boldsymbol\epsilon$은 모델 오차·측정 잡음이다. 상태와 센서 단위가 다르므로 정규화 또는 공분산 $\Sigma$가 필요하다.

- 미지 고장 벡터를 제약 없이 유일 복원하려면 $G$의 열랭크가 열 수와 같아야 한다(잡음 없는 선형모델). 그렇지 않으면 $G(\mathbf f+\mathbf h)=G\mathbf f$인 $\mathbf h\ne0$가 존재한다.
- 단일 고장 가정에서도 $G_i=\alpha G_j$이고 허용 강도 범위가 겹치면 고장 위치 $i$와 $j$의 측정이 동일하다. 예: $G_1=(1,2)^\top,\ G_2=(2,4)^\top$; $f_1=2$와 $f_2=1$은 같은 관측 $(2,4)^\top$.
- 잡음 하에서 동일 공분산의 두 가설의 구별 지표는 $d_{ij}^2=(\mu_i-\mu_j)^\top\Sigma^{-1}(\mu_i-\mu_j)$이다. 단순 가우시안·동일 사전확률 가설에서 최적 이진 분류 오류는 $\Phi(-d_{ij}/2)$ (표준정규 누적분포 $\Phi$). $d=0$이면 오류 1/2. 일반 다중 가설·미지 강도에 그대로 적용하지 않는다.
- 미지 강도를 가진 고장 가설에 대해서는 whitened 지문들의 각도와 최소 특이값을 진단 참고치로 사용하되 작은 특이값을 단정적 불가능 판정으로 바꾸지 않는다. 관측 소음·강도·지원 집합을 함께 확인한다.

이 반례는 SoV의 개념에서 직접 도출한 것으로, Ding 등의 수치가 아니다. 정답 두 개가 관측상 같고 사전확률도 같으면 어떤 순위 결합도 그 두 후보 중 정답 1위를 항상 맞힐 수 없다. 후보를 넓히면 Hit@k는 높아지지만 레버 평가 비용은 커진다. 따라서 설비별 가상 고장 주입으로 관측 지문을 산출하고, 겹치는 지문에 대해 실제 센서/검사 추가가 어떤 정보를 주는지 먼저 평가해야 한다.

### 2.2 다단계 모니터링의 숨은 가정

SoV가 보통 표현하는 제품 경로와 AMS의 벽시계 기반 설비 상태 경로는 동일하지 않다. 세정·코팅·노광·식각·다이싱·패키징의 측정 대상이 변하고, 대기·병렬 장비·배치·공유 환경의 영향이 개입하는 경우 단순 12노드 직렬 행렬은 불완전하다. 이는 사용자 제공 라인에 대한 모델링 반례이며 해당 제품의 실제 토폴로지를 확인한 주장은 아니다. 다단계 상태-측정 모델의 적용 범위 출처: https://doi.org/10.1115/1.1445155 .

특히 아래 조건을 검증하지 않은 '로컬 혁신' 순위는 잘못된 상류 예측을 하류의 국소 고장으로 해석한다.

| 문제 | 반례/상황 (설계 가설) | 확인 방법 |
|---|---|---|
| 제품/시간 경로 혼동 | 이전 로트의 식각 결과를 다음 로트의 노광 입력과 비교 | wafer/lot ID 또는 배치 genealogy로 정렬; 없으면 불명 처리 |
| 상태 전환 | 정상 ramp-up인데 full-power 기준에서 큰 잔차 | 상태 전환 직후 오경보와 실제 검출 지연을 별도 보고 |
| 공유 원인 | 청정실 습도가 두 장비에 동시에 영향 | 공통 원인 노드를 허용; 장비 간 직접 인과와 구분 |
| 측정 부족 | 최종 전기검사만 존재하며 두 upstream 고장 지문이 동일 | 중간 계측 추가 전후의 지문 분리력 평가 |
| 물리 모델 오차 | 틀린 열/전달 계수로 잔차 생성 | 정상 및 독립 고장 실험의 잔차 평가; 모델 불일치 상태 표시 |

실제 TAKT의 전체 센서 배치, 시간 지연 분포, 상태별 지문 랭크: not found. 출처: 내부 브리프 및 위 SoV 논문; 상기 표는 설계 검사 목록이다.

## 3. PCA와 contribution plot: RBC로 바꾸면 해결된다는 명제의 반례

### 3.1 관측 고장과 설비 고장의 혼동

Van den Kerkhof, Vanlaer, Gins & Van Impe (2013), Chemical Engineering Science 104, 285–293, “Analysis of smearing-out in contribution plot based fault isolation for Statistical Process Control”은 complete/partial decomposition뿐 아니라 reconstruction-based contribution에도 smearing이 발생함을 분석했다. PCA/PLS 차원 선택과 학습 데이터의 상관성이 영향을 미치며, 모의 실험의 다중 센서 고장에서는 단변량 위치 추정의 정확도가 더 높았다. 단일 작은 센서 고장에서의 상대적 이점과 달리 다중 고장에서는 올바른 격리가 보장되지 않았다. https://doi.org/10.1016/j.ces.2013.08.007 ; https://www.sciencedirect.com/science/article/pii/S0009250913005502

이것은 기존 보고서의 Alcala & Qin (2009), Automatica 45, 1593–1600의 특정 단일 센서 큰 고장에 대한 RBC 진단성 결과(https://doi.org/10.1016/j.automatica.2009.02.027)를 일반 물리 설비 고장으로 확장하는 것에 대한 반대 증거이다. 센서 하나의 offset과 여러 센서로 전파하는 설비의 드리프트는 서로 다른 고장 모델이다. 특히 PCA 대표 센서를 고르는 AMS에서는 고장에 민감한 저분산 센서나 정상상태에서는 중복인 센서를 제거해 진단력을 잃을 수 있는지 별도 측정해야 한다.

### 3.2 1차원 퇴화: 큰 센서 고장에서도 RBC가 동률이 될 수 있다

Ji, He & Zhou (2016), Journal of Process Control 40, 24–34, “On the use of reconstruction-based contribution for fault diagnosis”는 PCA 주성분 또는 잔차 부분공간 차원이 1일 때 특정 RBC 지표가 무효화될 수 있음을 보이고 두 수치 예제 및 세 탱크 시뮬레이션을 사용했다. 결합 지표, Mahalanobis distance 기반 RBC, 이동창 chi-square contribution 대안을 검토했다. https://doi.org/10.1016/j.jprocont.2016.01.011 ; https://www.sciencedirect.com/science/article/pii/S0959152416000196

기존 보고서의 수식에서 직접 도출:

$$RBC_i=\frac{(e_i^\top Mx)^2}{e_i^\top M e_i},$$

$x$는 표준화된 센서 벡터, $M\succeq0$는 감시 지표의 행렬, $e_i$는 센서 $i$의 단위 좌표 벡터이다. $M=vv^\top$인 랭크 1 상황이면 $v_i\ne0$인 모든 센서에서

$$RBC_i=\frac{v_i^2(v^\top x)^2}{v_i^2}=(v^\top x)^2.$$

$v_i=0$에서는 해당 방향의 재구성 정보가 없어 식을 그대로 계산할 수 없다. 모든 비영 좌표의 RBC가 같은 값을 가지므로 동률의 장비 ID 정렬을 높은 진단 확신으로 해석하면 안 된다. 이것은 해당 문헌의 한계에 대한 자체 계산이다. AMS의 thin state PCA에서 이런 현상이 생기는지는 not found.

다차원 장비 블록 $D_i$의 가상 재구성 점수(제안):

$$R_i=x^\top MD_i(D_i^\top MD_i)^+ D_i^\top Mx.$$

$D_i$는 후보의 센서/고장방향 행렬, $+$는 Moore–Penrose 의사역행렬. 공간이 큰 후보가 더 큰 감소를 쉽게 설명한다. 예를 들어 후보 $D_j$가 $D_i$의 모든 열공간을 포함하면 최소화하는 재구성 문제에서 $R_j\ge R_i$. 센서 수가 많은 설비에 유리한 편향이므로 블록별 정상 점수 분포, 유효 차원 및 공통 관측 가능성으로 보정한 뒤 비교한다. 이 점수는 실제 정비의 반사실과 같지 않으며 지표 감소를 물리 개선으로 보고하지 않는다.

### 3.3 반대로 가장 큰 편차가 정답인 경우

위 2013년 실험의 단변량 진단 우위처럼, 실제 고장의 효과가 국소 센서에 직접 나타나고 센서가 대표 센서로 유지되며 모델 추정 오차가 큰 경우 복잡한 전파 모델이 오히려 노이즈를 추가한다. 따라서 multivariate 검출 후 univariate 위치 추정 기준을 반드시 남겨야 한다. https://doi.org/10.1016/j.ces.2013.08.007 .

자체 수치 반례: upstream 편차 $y_1=f_1$, downstream $y_2=ay_1+f_2$; $f_1=1,\ f_2=0,\ a=5$. 원편차 순위는 5 대 1로 downstream이 1위다. 정확한 전파계수로 혁신 $e_2=y_2-a y_1=0$을 계산하면 upstream이 1위. 반대로 실제 $a=1$, $f_1=0.2$, $f_2=1$인데 모델이 $\hat a=6$이면 $e_2=1.2-1.2=0$으로 진짜 downstream 원인을 지운다. 그러므로 전파 보정의 부호·강도 오차로 인한 순위 역전을 검증한다. 이 예시의 수치는 공장 측정치가 아닌 수학적 반례이다.

## 4. 인과 발견: Granger/transfer entropy/PCMCI가 맞히지 못하는 조건

### 4.1 Granger의 예측 인과는 개입 인과가 아니다

Gong, Zhang, Schölkopf, Tao & Geiger (2015), ICML, PMLR 37:1898–1906는 원래 인과 시간 해상도에서 VAR인 시스템이 subsampling되면 기존/동시효과 확장 Granger 모두 기저 인과 관계를 발견하지 못할 수 있음을 보였다. 가우시안 조건에서는 일반적으로 해가 유일하지 않고, 비가우시안 잡음 등 추가 가정 하에서 식별 가능성을 제시했다. https://proceedings.mlr.press/v37/gongb15.html

Granger 효과의 일반적 정의(로그 분산비):

$$G_{X\rightarrow Y}=\log\frac{\operatorname{Var}(\epsilon_{Y|Y^-,Z^-})}{\operatorname{Var}(\epsilon_{Y|Y^-,X^-,Z^-})}.$$

$X^-,Y^-,Z^-$는 과거 이력, $\epsilon$은 예측 잔차이며 분산비는 무차원이다. Granger (1969), Econometrica 37(3), 424–438, https://doi.org/10.2307/1912791 . 예측력이 향상되었다고 해당 설비를 정비하면 결과가 바뀐다는 보장은 없다.

자체 반례: 관측되지 않은 공통 원인 $U_t$가 $X_t=U_t+\eta_t$, $Y_{t+1}=U_t+\nu_{t+1}$에 작용한다. $U$가 i.i.d., 독립 영평균 잡음의 가우시안 예에서 $X_t$를 사용하면 $Y_{t+1}$의 예측 잔차 분산이 줄어들지만 구조식에서 $do(X_t=x)$는 $Y_{t+1}$을 바꾸지 않는다. 공유 유틸리티·레시피·환경이 관측되지 않을 때 동일 종류의 오류가 가능한지 검사한다.

### 4.2 빠른 공정과 느린 샘플링

Gong 등의 결과는 정보량으로 sampling interval을 정하는 AMS에 직접 중요하다. 별도로 Anderson, Deistler & Dufour의 “On the Sensitivity of Granger Causality to Errors-In-Variables, Linear Transformations and Subsampling” (Journal of Time Series Analysis, 2019 저널판, 공개 레코드 2018)은 측정 잡음·필터링·다운샘플링이 허위 인과를 만들 수 있는 조건과 그렇지 않은 조건을 분석했다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7814891/ . 해당 페이지 전문은 접근 제한이 있어 검색에 노출된 논문 초록의 조건부 결과만 사용했다.

자체 반례: $X_t=u_t,\ Y_t=X_{t-1}+\eta_t$에서 $u_t$는 독립. 짝수 시점만 저장하면 $Y_{2j}$의 직접 원인 $X_{2j-1}$은 누락된다. 물리 관계가 없어진 것은 아니지만 동일 시계열 샘플의 lagged 예측 정보가 사라진다. 반대로 두 관측의 로깅 지연이 다르면 실제 시간 순서도 뒤집힐 수 있다.

AMS 실험(제안): 현재 정보 구간을 고정한 뒤 원시 데이터, 현재 구간, 더 성긴 구간을 동일 사건으로 비교한다. 샘플링 변경으로 탐지율은 유지되지만 위치 추정 Hit@k가 감소하면 압축 규칙을 분리한다. 알고리즘 입력은 결정 시점까지 수신된 데이터만 사용하며, 고장 주입 시각이나 미래 downstream 측정 사용 금지. 상류·하류의 lag 범위는 제품 이동 및 제어 지연을 따로 설정한다. 실제 TAKT의 최적 샘플 주기 및 lag 범위: not found.

### 4.3 Transfer entropy와 다변량 조건부 독립성

$$TE_{X\to Y}=I(Y_t;X^-|Y^-),\qquad TE_{X\to Y|Z}=I(Y_t;X^-|Y^-,Z^-).$$

$ I $는 conditional mutual information, 로그 밑에 따라 bit 또는 nat 단위. Schreiber (2000), Physical Review Letters 85, 461–464, https://doi.org/10.1103/PhysRevLett.85.461 . 첫 식은 다른 공통 구동원이나 간접 경로를 제거하지 않는다. Novelli, Wollstadt, Mediano, Wibral & Lizier (2019), Network Neuroscience 3(3), 827–847는 다변량 TE와 계층적 검정의 네트워크 추정 방법을 제시했다. https://doi.org/10.1162/netn_a_00092 . “Inferring network properties from time series using transfer entropy and mutual information: Validation of multivariate versus bivariate approaches” (2021, Network Neuroscience의 PubMed 레코드에서 확인)는 합성 네트워크와 macaque connectome 기반 검증에서 짧은 시계열의 이변량 방법이 더 높은 recall을 보일 수 있지만 false-positive 제어가 열악하고, 긴 시계열에서 다변량 TE가 구조 복원에 유리함을 보고했다. 저자 전원/세부 페이지 및 AMS 전용 표본수 임계값: not found. https://pubmed.ncbi.nlm.nih.gov/34189370/

Runge et al. (2019), Science Advances 5(11), eaau4996의 PCMCI 원 논문도 각 시간에 새 정보가 거의 생기지 않는 매우 결정론적인 시스템에 부적합하다는 실험 결과를 명시한다. 이 경우 상태공간 방법의 검출력이 높았으나 허위 양성을 잘 제어하지 못한 사례도 보고했다. https://doi.org/10.1126/sciadv.aau4996 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6881151/ . 그러므로 결정론적 시뮬레이터에서 많은 틱을 생성한다고 독립적인 원인 정보가 늘어난다고 가정하면 안 된다.

검정 다중성: $p$개 센서, $L$개 lag의 단순 전수 방향 검정은 $p(p-1)L$개 가설이다. 모든 귀무가설이 참이고 각 검정의 유의수준이 $\alpha$라면 기대 허위 양성 개수는 $p(p-1)L\alpha$ (기댓값의 선형성; 독립 불필요). Benjamini & Yekutieli (2001), Annals of Statistics 29(4), 1165–1188은 의존성 하 FDR 제어의 조건을 다뤘다. https://doi.org/10.1214/aos/1013699998 . lag·상태·센서 선택과 검정이 같은 데이터에서 이루어질 때의 추가 선택편향은 별도 검토해야 한다. 유의한 엣지의 수를 원인 정확도라고 보고하지 않는다.

**채택 보류 조건**: 인과 그래프가 재시드·상태·샘플링 변경에도 불안정하거나 전파 방향을 잘못 제약해 known feedback을 제거하는 경우, 그래프를 단독 게이트로 사용하지 않는다. 물리 경로는 허용 관계를 제한하는 사전 지식이지 실제 원인 판정 자체가 아니다.

## 5. 공개 벤치마크의 반대 증거 — 숫자가 같아도 태스크가 다르다

### 5.1 제조·공정 데이터의 정답 구조

| 자료 (원 출처) | 실제 평가 가능 범위 | 정답 설비 Hit@1/3/5 |
|---|---|---|
| Tennessee Eastman Process, Downs & Vogel, 1993, Computers & Chemical Engineering 17(3), 245–255, https://doi.org/10.1016/0098-1354(93)80018-I ; Rieth, Amsel, Tran & Cook, 2017, Harvard Dataverse, https://doi.org/10.7910/DVN/6C3JR1 | 플랜트 모델의 disturbance 유형 및 시뮬레이션 계열; 분류와 원인 장비 탐색은 구별 | 동일한 설비 ID 단위의 공개 표준 top-k 비교: not found |
| SECOM, McCann & Johnston (2008), UCI Machine Learning Repository, https://archive.ics.uci.edu/dataset/179/secom | 1,567개 생산 개체, UCI 명시 591 features, 104 fail; pass/fail 라벨과 시간. 데이터 설명의 causal-discovery 태그는 개별 정답 설비 라벨을 뜻하지 않음 | not found |
| Bosch Production Line Performance, Bosch/Kaggle (2016), https://www.kaggle.com/c/bosch-production-line-performance | 다단 생산라인 부품 불량 예측; 이진 분류, MCC | 고장 원인 설비 ID/개입 라벨 및 동일 top-k: not found |
| 다단 조립 센서 진단성, Ding et al. (2003), IEEE TRA, https://aml.engr.tamu.edu/wp-content/uploads/sites/164/2017/11/J4.pdf ; He et al. (2022), Mathematical Problems in Engineering, https://doi.org/10.1155/2022/7904677 | 센서 배치와 자동차 조립 변동 진단 사례 | 원시 공개 이벤트별 설비 순위 벤치마크 및 top-k: not found |
| Two-Stage Esterification Process (TSEP) / TEP, Ali, Wang & Cao (2026), Process Safety and Environmental Protection, online 2026-11-12, https://doi.org/10.1016/j.psep.2026.109888 | TEP의 시작 메커니즘이 명시된 고장에 대한 process-area localization 87.50%; TSEP/TEP 대표 원인 변수 11/7. 이는 저자 자체 실험, 공개 초록 확인 범위 | 장비 instance Hit@1/3/5 및 외부 재현: not found |

Ali, Wang & Cao 논문에서 정상계열 예측 RMSE가 구조 기준 대비 TEP hold-out 12.6%, 외부 정상 데이터 13.8% 감소했고 TSEP에서는 각각 9.3%, 6.3% 감소했다고 보고한다. 그러나 정상 예측 RMSE 개선은 개입 효과/원인 순위 개선을 보장하지 않는다. 87.50%는 지정된 시작 메커니즘이 있는 고장들의 공정 영역 판정이지 전체 사건의 설비 instance top-k가 아니다. 해당 논문은 강하게 영향을 받은 측정치도 실제 원인 증거가 약할 수 있음을 반사실 복원 분석으로 설명한다. https://www.sciencedirect.com/science/article/pii/S0957582026015065 . 전문 상세 검증 및 실험 시간: not found.

SECOM에서 다수 정상만 예측하면 $1463/1567=93.36\%$의 accuracy를 얻지만 fail recall은 0이다. UCI의 공식 baseline 표에서 feature selection 40개와 kernel ridge classifier의 BER은 Ftest 33.5±2.2%, Relief 40.1±2.8%로 보고된다. BER은 $\tfrac12(FNR+FPR)$이다. 이 수치는 장비 RCA 정확도와 무관하다. 원 데이터 설명: https://archive.ics.uci.edu/dataset/179/secom .

**따라서 반도체 SECOM에서 높은 accuracy를 보고 AMS의 설비 위치 추정이 해결되었다고 주장하는 것은 평가 태스크 전용이다.** TEP에서도 특정 disturbance classification을 설비 위치 추정으로 바꾸려면 원인 매핑, 복수 정답 정책, 미지/관측 불가능 고장 정의를 명시해야 한다. 본 조사에서 동일 조건의 독립 복제 논문/동일 설비 Hit@k 표는 not found. 이는 방법이 존재하지 않는다는 주장이 아니라 확인된 근거의 한계다.

### 5.2 방법론적 유사 사례: 마이크로서비스 RCA의 재평가

Fang, Zhang, Yang, Wu, Xu, Wang, Wang, Wang, Lu & He (2025), “An Empirical Study of SOTA RCA Models: From Oversimplified Benchmarks to Realistic Failures”, arXiv:2510.04711, preprint, https://arxiv.org/abs/2510.04711 ; 원문 https://arxiv.org/html/2510.04711v1 . 이 연구는 네 종류의 널리 쓰이는 벤치마크에서 단순 규칙 기반 SimpleRCA가 기존 모델과 경쟁함을 보고하고, 동적 workload와 더 복잡한 전파를 포함하는 벤치마크를 구성했다. 저자들은 9,152회 주입 중 1,430개의 검증된 고장 사례, 25개 고장 유형을 얻었다고 보고한다. 동료평가 확정 여부 및 독립 재현: not found. 기존 논문 수치를 가져온 비교(Table 2)는 모든 모델을 동일 실행으로 재현한 것이 아니며 그 한계를 인정한다.

| 기존 자료의 Table 2 | Top@1 | Top@3 | Top@5 |
|---|---:|---:|---:|
| RE2-TT, BARO | .67 | .84 | .89 |
| RE2-TT, SimpleRCA | .80 | .87 | .93 |
| RE3-SS, BARO | .00 | .83 | .93 |
| RE3-SS, SimpleRCA | .83 | .90 | .90 |
| Eadro-TT, Eadro | .99 | .99 | .99 |
| Eadro-TT, SimpleRCA | .81 | .83 | .83 |

출처: 위 preprint §3.2, Table 2, https://arxiv.org/html/2510.04711v1 . 단순 방법이 항상 이긴 것이 아니고, Eadro 사례는 저자들이 학습-시험 패턴 중첩 문제를 논의한 비교다. 이 수치를 오염을 제거한 재실행 결과로 바꾸어 부르지 않는다.

새 벤치마크의 동일 논문 Figure 9에서 비교 가능한 Full Dataset 행만 발췌:

| 방법 | Top@1 | Top@3 | Top@5 | Time(s) |
|---|---:|---:|---:|---:|
| Baro | .36 | .50 | .58 | .99 |
| CausalRCA | .22 | .40 | .42 | 927.11 |
| MicroDig | .35 | .61 | .67 | 19.03 |
| MicroHECL | .34 | .34 | .34 | 34.82 |
| MicroRCA | .37 | .50 | .64 | 35.64 |
| SimpleRCA | .28 | .60 | .80 | .90 |

출처: https://arxiv.org/html/2510.04711v1 , §6.2 Figure 9. 저자들의 전체 평가 요약: 평균 Top@1 .21, 최고 .37. 일부 고장(DNSRandom, TimeSkew)에서는 거의 모든 알고리즘이 0에 가까웠고, 다른 고장에서는 단순 규칙이 경쟁력이 있었다. MicroHECL은 표의 세 top-k 값이 같아 후보 수를 늘려도 이 지표가 개선되지 않는 반례다. CausalRCA의 논문상 소요시간은 이 환경에서만 927.11초로, 우리 120초 제한과 비교할 경고 신호는 되지만 TAKT 성능 예측치는 아니다. 여기의 Top@k는 해당 논문의 근본원인 라벨/계층 기준에 따르며 AMS 설비 ID의 Hit@k와 직접 비교하지 않는다.

원래 RCAEval의 논문: Pham, Zhang, Ha, Salim & Zhang (2025), WWW Companion, https://doi.org/10.1145/3701716.3715290 ; https://arxiv.org/abs/2412.17015 . 새 반대 증거는 RCAEval 자체의 오류를 전부 확정하는 것이 아니라 기존 자료의 쉽거나 좁은 고장 설정이 모델 비교를 왜곡할 가능성을 보여준다. 12공정에서 실제 전파가 약한 일부 주입만 사용하면 새로운 알고리즘이 벤치마크를 맞히고 실제 공장에 실패할 수 있다.

## 6. 순위 결합과 learning-to-rank: 여러 순위의 합의가 틀릴 때

Deng, Han, Li & Liu (2014), Journal of the American Statistical Association 109(507), 1023–1039, “Bayesian Aggregation of Order-Based Rank Data”는 순위기들의 신뢰도 차이와 중복 정보 문제를 다루었다. https://doi.org/10.1080/01621459.2013.878660 . 이 연구의 BARD는 순위기 품질이 크게 다른 상황에서 기존 방법보다 좋은 실험 결과를 제시했으나 공장 설비 위치 추정의 증명은 아니다.

### 6.1 RRF 중복 투표의 구체적 반례

Cormack, Clarke & Büttcher (2009), SIGIR의 RRF, https://doi.org/10.1145/1571941.1572114 :

$$S(i)=\sum_{m=1}^{M}\frac{1}{c+r_m(i)}.$$

$c>0$ 상수, $r_m(i)$는 1부터 시작하는 순위. 자체 반례: 두 후보 A(실제 원인), B(결과). 순위기 1은 A>B, 순위기 2와 3은 동일한 입력으로 동일한 잘못된 B>A를 출력한다. A의 점수 $1/(c+1)+2/(c+2)$, B는 $2/(c+1)+1/(c+2)$. 차이 $S(B)-S(A)=1/(c+1)-1/(c+2)>0$. 어떠한 양의 $c$로도 이 중복 편향을 고치지 못한다. 반대 순위기가 적은 데이터에서 정확하다고 증명된 것도 아니므로 단순히 가중치를 학습하는 것도 답이 아니다.

프로젝트 제안: 순위기 이름이 아니라 **정보원** 단위로 그룹(센서 직접 이상, 독립 물리 경로/계측, 제어·정비 이력 등)을 만들고, 같은 정보를 여러 번 변환한 순위는 그룹당 한 표 또는 그룹 가중치 합을 고정한다. 각 ranker 단독, 단순 동등 RRF, 그룹 RRF, 제한된 정규화 LTR를 비교한다. RRF 점수를 확률로 간주하거나 중복된 순위기로 확률 질량을 부풀리지 않는다. 그룹화 기준은 실험 전 고정하며 TAKT 최적 $c$ 및 가중치: not found.

### 6.2 소표본에서 '최고 ranker'를 고르는 것 자체가 편향

Varma & Simon (2006), BMC Bioinformatics 7:91, https://doi.org/10.1186/1471-2105-7-91 ; Cawley & Talbot (2010), JMLR 11:2079–2107, https://jmlr.org/papers/v11/cawley10a.html (기존 조사에도 포함)은 모델 선택 과정의 재사용 평가가 낙관적 편향을 야기함을 실험적으로 분석했다.

공장에 대한 제안: 62 pinned moment, 81 scorable event, 92 rank observation을 각각 독립 사례로 보고 섞지 않는다. 같은 주입, 같은 판·시드, 같은 물리 상태에서 잘린 다수 시간창은 하나의 그룹으로 분할한다. 유사 반복 시나리오가 train/test에 나뉘는지 hash·event lineage로 확인한다. 현재 전체 사례를 이미 여러 연구에서 사용했다면 그 데이터는 개발 세트이며 완전히 새로운 블라인드 주입 세트가 필요하다.

정규화 LTR의 최소 비교안(제안):

$$\min_w \sum_{e}\sum_{j\notin T_e}\sum_{i\in T_e}\omega_e\log(1+\exp[-w^\top(\phi_{ei}-\phi_{ej})])+\lambda\|w\|_2^2.$$

$\phi_{ei}$는 결정 시점의 후보 특징, $T_e$는 오프라인에만 있는 정답 설비 집합, $\omega_e$는 이벤트별 정규화 가중치, $w$는 학습 계수, $\lambda$는 정규화 강도. 이는 비교용 pairwise logistic 설계안으로 문헌의 최적 모델이라고 주장하지 않는다. 양성-음성 쌍이 많아져도 이벤트 독립 표본수가 늘지는 않는다. 정답 설비 강제 후보 생성, 주입 전용 플래그, 정답 고장 family, 미래 수리 효과로 특징을 만들면 누출이다. 모델 선택·특징 선택·보정·임계값 모두 inner training에서만. Outer held-out 평가를 보고 고르면 새로운 최종 test 필요.

### 6.3 점수 개선의 실제 측정

단일/복수 원인에 대해 정의를 분리한다.

$$Hit@k=\frac1N\sum_e \mathbf1[T_e\cap R_e^{(k)}\ne\varnothing],$$

$$Recall@k=\frac1N\sum_e \frac{|T_e\cap R_e^{(k)}|}{|T_e|},\quad MRR=\frac1N\sum_e \frac1{r_e},$$

$R_e^{(k)}$는 상위 $k$개 설비, $r_e$는 첫 정답 순위(없으면 역수 0), $N$은 사전에 정한 대상 사건 수. 검출되지 않은 사건을 0으로 넣은 end-to-end 지표와 검출 사건 조건부 지표를 함께 보고한다. 복수 정답 없는 사건과 비설비 원인은 별도 분모. 무작위 단일원인 baseline은 사건 후보 수 $M_e$마다 $\min(k,M_e)/M_e$; 무작위 비교 기준이지 고장 prior를 반영한 모델이 아니다.

adaptive pool에서는 Hit@pool와 평균/중앙/최대 후보 수, true action available@pool, 시간 초과율, false shortlist exclusion을 같이 공개한다. 단순히 풀을 모두 넣으면 Hit가 높으므로 후보 수와 의사결정 비용이 없는 성능 수치는 무의미하다. 벤치마크 top-k 정의 출처: https://arxiv.org/html/2510.04711v1 ; https://arxiv.org/abs/2412.17015 . 수식과 분모 정책은 AMS용 정의다.

A/B에 대해 같은 사건 그룹별 차이 $\Delta_e=I_B(e)-I_A(e)$를 계산하고 그룹 단위 bootstrap 또는 사건 그룹의 짝지은 비교를 사용한다. 독립 이벤트 수가 매우 작거나 군집 구조를 모르면 불확실성 추정치도 탐색적이다. 기존 14/71 vs 42/71 차이 28건을 새 모델의 증분으로 간주하지 않는다.

## 7. 저비용 선별이 오히려 틀린 레버를 더 빨리 선택하는 경우

### 7.1 최적화자의 저주: 무편향 surrogate도 선택 후에는 낙관 편향

Smith & Winkler (2006), Management Science 52(3), 311–322, “The Optimizer’s Curse”는 대안 가치 추정치가 개별적으로 무편향이어도 최대 추정치를 고른 이후 그 값이 실제 가치보다 낙관적일 수 있음을 분석했다. https://doi.org/10.1287/mnsc.1050.0451 .

단순 자체 예: 모든 레버의 실제 이득이 0이고 예측 $\hat \Delta_i=\epsilon_i$, 독립 $N(0,\sigma^2)$이면

$$E[\hat\Delta_{\arg\max_i\hat\Delta_i}]=E[\max_i\epsilon_i]>0\quad(M>1,\sigma>0).$$

$M$은 평가 대안 수, $\Delta$는 무조치 대비 이득(비용 단위), $\sigma$는 추정오차 표준편차. 2개 후보라면 $E[\max(\epsilon_1,\epsilon_2)]=\sigma/\sqrt{\pi}$. 많은 가짜 후보를 생성하면 surrogate가 더 높은 가짜 효과를 찾아낼 수 있다는 반례다.

**제안**: 다음을 별개로 추정한다. (i) 물리 회복 확률, (ii) 무조치 대비 paired economic delta, (iii) 품질·안전 제약 위반, (iv) 시간 비용. 품질 위험을 벌점 하나로 녹여 절대 제약을 완화하지 않는다. 물리 회복과 경제성 곱셈 점수는 비용 중복 계상 또는 의존성 문제를 일으킬 수 있어 $E[\Delta U(a)]$의 실제 정의를 고정하고 경제·안전 판정을 분리한다.

### 7.2 Multi-fidelity: 저충실도가 top-k를 보존한다는 가정

Peherstorfer, Willcox & Gunzburger (2018), SIAM Review 60(3), 550–591, https://doi.org/10.1137/16M1082469 (일반 조사에도 포함)은 fidelity간 비용/정확도 균형과 보정·모델 관리가 핵심임을 정리했다. 추가 반대 증거 Pfisterer, Schneider, Moosbauer, Binder & Bischl (2022), AutoML, PMLR 188, “YAHPO Gym”은 14개 시나리오, 700개 이상의 다중 충실도 최적화 문제를 포함한 자료에서 기존 tabular benchmark가 최적화 방법의 순위를 충실하게 반영하지 못할 수 있음을 보고했다. https://proceedings.mlr.press/v188/pfisterer22a . 저충실도는 단순 계산량 줄이기만의 문제가 아니다. 이 논문의 실험에서는 초기 예산(25%)에 여러 다중충실도 최적화기가 유리하였으나 최종 예산에서는 full-fidelity SMAC가 선두권인 결과도 보고되었다. 정확한 절감 배수의 제조 시뮬레이션 전용 검증은 not found.

저비용 및 고비용 평가 $L(a), H(a)$가 같은 단위의 이득을 예측할 때(제안) paired Kendall rank consistency(동률 없는 경우)를 측정한다.

$$\tau=\frac{C-D}{\binom M2},$$

$C,D$는 고충실도와 저충실도의 concordant/discordant 후보 쌍 수, $M$은 후보 수. 동률이 있으면 별도 정책이나 tau-b를 사용한다. 전체 상관이 높아도 최적 후보가 탈락할 수 있으므로 다음이 더 직접적인 지표다.

$$Survival_m=\frac1N\sum_e\mathbf1[a_e^*\in S_{e,m}],\qquad
Regret_e=H_e(a_e^*)-H_e(\hat a_e),$$

$a^*$는 해당 오프라인 후보 집합 내 고충실도 최적의 feasible action, $S_{e,m}$는 저비용 선별 상위 $m$ 또는 adaptive survivors, $\hat a$는 실제 선택. 모두 같은 평가 시점·계약을 사용한다. 고충실도도 모델이며 실제 현장의 진실로 자동 승격하지 않는다.

반례(가상 비용 단위): 유지보수 A는 정지 비용 때문에 1단계 평가 이득 -10, 전체 기간 +100. 일시적 설정 변경 B는 초기 +15, 전체 -5. short horizon에서 A를 탈락시키면 어떤 racing도 복구할 수 없다. 정비 후 생산 재개, downstream 품질 관측, 재고 영향 등은 시간 지평을 연장해야 나타날 수 있는 효과의 예시이며 TAKT 해당 수치는 미측정이다.

검증된 균일 오차 경계 $|H_i-L_i|\le\epsilon_i$가 있는 경우에는

$$L_j+\epsilon_j < \max_{i\ne j}(L_i-\epsilon_i)$$

인 후보 $j$만 제거하면 최적 후보를 보존할 수 있다(최대화, 모든 경계가 참이라는 조건하의 자체 유도). 단순 예측 구간을 동시 오차 경계로 취급하면 이 보장은 성립하지 않는다. 적어도 오프라인에서 전체 후보를 고충실도로 확인해 top-survival·false elimination·feasibility false negative를 측정하고 경계 밖 상태에서는 탈락을 유예한다. 탐색적 모델·안전하지 않은 surrogate 단독 권고는 금지한다.

### 7.3 Successive halving/racing의 가정, 실패 및 보고된 절감

Jamieson & Talwalkar (2016), AISTATS PMLR 51:240–248, https://proceedings.mlr.press/v51/jamieson16.html ; Li et al. (2018), JMLR 18(185), https://jmlr.org/papers/v18/16-558.html (기존 조사 수치 확인용)은 각각 successive halving/Hyperband의 자원 배분을 다룬다. 기존 일반 보고서는 학습 실험에서 약 한 자릿수 차수의 시간 절감 및 6–70배 사례를 인용했으나 이 연구의 예산은 학습 자원이지 AMS 79초 what-if가 아니다. 추가로 Mallik, Bergman, Hvarfner, Stoll, Janowski, Lindauer, Hutter & Nardi (2023), NeurIPS “PriorBand: Practical Hyperparameter Optimization in the Age of Deep Learning”은 부적절한 prior가 짧은 계산 예산에서 성능을 떨어뜨릴 수 있고 더 긴 예산에서 평균적으로 Hyperband에 근접하는 사례를 부록 Table 10에 보고한다. https://proceedings.neurips.cc/paper_files/paper/2023/file/1704fe7aaff33a54802b83a016050ab8-Paper-Conference.pdf ; https://proceedings.neurips.cc/paper_files/paper/2023/file/1704fe7aaff33a54802b83a016050ab8-Supplemental-Conference.pdf . 부록 표의 개별 수치 재검산은 하지 않았으며 이 방향의 반대 증거만 사용한다.

Racing (F-Race) Birattari, Stützle, Paquete & Varrentrapp (2002), GECCO 2002, 11–18, https://iridia.ulb.ac.be/~stuetzle/pub.html 은 반복 평가에서 열등 대안을 순차 제거하는 접근이다. 시드 하나만 평가 가능한 상황에서는 분산/유의성 판단 자체가 불가능하다. 소표본 순차 제거에서 임의로 동일 유의수준을 반복 적용하면 정지 규칙에 의한 오판을 제어한 것이 아니다. 순차 경계가 사전에 설계되어 있거나 전체 절차를 시뮬레이션해 오탈락률을 측정해야 한다(AMS 제안).

| 기법/문헌 | 문헌의 절감 또는 결과 | 반대 조건 / TAKT 전용 수치 |
|---|---|---|
| Successive halving, Jamieson & Talwalkar 2016, https://proceedings.mlr.press/v51/jamieson16.html | 기존 조사에서 동일 수준 성능에 약 한 차수 빠른 학습 예 | 레버 효과가 지연·교차하면 초기 탈락. 공장 레버 절감: not found |
| Hyperband, Li et al. 2018, https://jmlr.org/papers/v18/16-558.html | 기존 조사 인용 6–70배 범위의 학습/탐색 사례 | 후보별 79초 원자적 실행이면 2개 정확 평가 불가 |
| YAHPO, Pfisterer et al. 2022, https://proceedings.mlr.press/v188/pfisterer22a | 벤치마크와 예산 구간에 따라 방법 순위 차이 | 최종 성능 우위나 공장 wall-time 절감 보장 없음 |
| PriorBand, Mallik et al. 2023, 위 NeurIPS 부록 URL | 나쁜 prior의 단기 성능 열세 사례 | AMS 기존 16/92 순위를 강한 prior로 믿으면 악화 가능 |
| OCBA, Chen et al. 2000, https://doi.org/10.1023/A:1008349927281 | 기존 조사 인용 10-design 약 75% 비용 절감 사례 및 210-design 약 23배 사례 | 반복예산 결과이며 원자적 wall-time과 동일하지 않음 |
| 공장/반도체 실시간 120초 정책에서 위 방법으로 정확 레버 후보 2개 이상 검증한 독립 연구 | not found | TAKT 직접 측정 필요 |

이 표에서 기존 조사의 절감 수치는 문헌이 보고한 조건의 참고점이며 이번 조사가 원시 데이터로 재현한 값이 아니다. 표의 미발견 항목을 수치 외삽하지 않는다.

## 8. OCBA의 역방향 결과: paired seed에서는 균등 배분이 더 나을 수 있다

Chen, Lin, Yücesan & Chick (2000), Discrete Event Dynamic Systems 10, 251–270, https://doi.org/10.1023/A:1008349927281 . 고전 OCBA의 점근 배분(이득 최대화, 동일 비용 단위)에서 best $b$, nonbest $i,j$의 반복 수는 대략

$$\frac{n_i}{n_j}=\frac{(\sigma_i/\delta_i)^2}{(\sigma_j/\delta_j)^2},\qquad \delta_i=\mu_b-\mu_i.$$

$\mu_i$는 기대 이득, $\sigma_i$는 반복 표준편차, $n_i$는 반복 수. 추정 $\delta_i$가 0에 가까우면 배분 비율이 불안정해지고, 초기 샘플로 best와 분산을 추정할 수 있어야 한다. 큰 표본 점근 규칙을 1회 평가 문제에 적용하지 않는다.

**직접 반대 문헌**: Fu, Hu, Chen & Xiong (2007), INFORMS Journal on Computing 19(1), 101–111, “Simulation Allocation for Determining the Best Design in the Presence of Correlated Sampling”은 두 대안의 양의 상관이 충분히 크고 한쪽 분산이 지나치게 크지 않으면 동일 반복 배분이 최적일 수 있다는 정확해를 제시했다. https://doi.org/10.1287/ijoc.1050.0141 . Cao, Wang, Chew, Li & Tan (2025), European Journal of Operational Research 325(2), 247–260은 고전 OCBA가 예산 크기의 유한 효과를 무시한다고 지적하고 budget-adaptive 규칙의 수치 실험 우위를 보고했다. https://doi.org/10.1016/j.ejor.2025.04.015 ; https://arxiv.org/abs/2304.02377 . 수치 실험의 자세한 절감 배수는 not found. Hu, Xu, Chen & Hu (2025), EJOR 322(1), 147–156은 대안 간 공간 상관을 고려한 GPOCBA가 수치 실험에서 고전 OCBA보다 우수했다고 보고한다. 공간적 유사성과 common random numbers의 표본 상관은 서로 다른 대상이다. https://doi.org/10.1016/j.ejor.2024.11.049 .

짝지은 시드 $s$에서 $D_s=U(a,s)-U(b,s)$, 동일 $n$개의 독립 시드 짝을 사용하면

$$\operatorname{Var}(\bar D)=\frac{\sigma_a^2+\sigma_b^2-2\rho\sigma_a\sigma_b}{n}.$$

$\rho$는 같은 시드에서의 대안 출력 상관계수. 양의 상관이 강할 때 짝 비교가 좋고 음의 상관에서는 역으로 나쁠 수 있다. 동일 정수 시드가 시뮬레이터의 모든 외생 난수를 효과적으로 짝지었다는 보장은 없으므로 난수 소비 순서가 달라지는 branching에서 exogenous streams를 검증한다(제안). 경제 조건이 모든 시드에서 무손실이라는 계약이라면 단순 평균 최적화의 PCS도 다른 목표이다. Gao, Xiao, Zhou & Chen (2017), Automatica 81, 30–36의 robust R&S는 입력 불확실성 하 worst-case performance를 다룬다. https://doi.org/10.1016/j.automatica.2017.03.019 . 우리의 모든 시드 무손실 계약과 동치라는 뜻은 아니다.

## 9. 120초 제한의 불가능성 및 검증 가능한 실행 구조

사용자 제공 계측: full what-if 약 79초. 내부 일반 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md .

$B=120$초, $h$는 진단·선별·복구·출력 등의 오버헤드, $c_H=79$초(잠정 대표값), $m$은 직렬 고충실도 횟수, $c_L$은 저충실도 횟수당 초, $q$는 그 평가 수일 때

$$h+q c_L+m c_H\le B.$$

| 가정한 실행 구성 (산술 예, 실측 아님) | 제한시간 |
|---|---:|
| 기존 full 2회 | 158초, 최소 38초 초과 |
| 기존 full 3회 | 237초, 최소 117초 초과 |
| 오버헤드 10초, full 1회 | 저비용 평가에 최대 31초 |
| 오버헤드 10초, full 1회, 저비용 6회 | 저비용 1회당 최대 31/6=5.17초 |
| 오버헤드 10초, full 2회 | 각 full 55초 이하(79초 대비 30.4% 감소) |
| 오버헤드 10초, full 3회 | 각 full 36.67초 이하(79초 대비 53.6% 감소) |

위 예시의 10초/6회는 용량 계획용 가정이며 제품의 고정 후보 개수나 새 목표 임계값이 아니다. 사용자 설계 원칙상 후보 수는 증거와 실제 남은 예산에 따라 변해야 한다. 현재 79초의 평균/중앙값/p95/p99 구분 및 런타임 분포는 not found. 보장된 deadline이라고 말할 수 없다.

병렬 평가를 하면 벽시계 예산과 총 CPU/메모리 예산이 다르다. 2개 worker가 각각 독립적으로 79초에 실행되는 조건이라면 이론적으로 한 배치 내 2회가 가능하지만 동시 실행 시 메모리와 잠금·캐시·복제 비용으로 느려질 수 있다. 스냅샷에서 정확히 복구되는지, 같은 레버의 full-from-start와 branch 결과가 일치하는지, 난수 상태와 예약 이벤트·캐시까지 복원되는지 확인한다. 일반 보고서/공통 엔진 브리프의 save/restore 예제가 AMS 79초의 절감 검증은 아니다.

실행 계측(제안): 진단, 후보 생성, restore, full/low fidelity, 집계, 출력, queue wait를 각각 monotonic elapsed time으로 계측하고, 단일/동시 worker에서 동일 사건의 wall time 분포와 총 CPU time을 기록한다. deadline 미완료 결과는 승자로 채택하지 않고 명시적으로 TIMEOUT/UNVERIFIED 처리한다. 병렬성·체크포인트·실행 범위 축소 효과를 분리한다. 실측하지 않은 2배/10배 속도 향상은 not found.

## 10. 순차 검사·정비: 싼 정비부터 해도 되는 경우와 안 되는 경우

Heckerman, Breese & Rommelse (1995), Communications of the ACM 38(3), 49–57, https://doi.org/10.1145/203330.203341 (일반 조사)는 의사결정 이론 기반 troubleshooting을 제시했다. 반대 시각의 추가 근거: Langseth & Jensen (2003), Reliability Engineering & System Safety 80(1), 49–62는 완전하지 않은 수리와 수리 목적이 아닌 정보 질문을 명시적으로 모델링했다. https://doi.org/10.1016/S0951-8320(02)00202-8 . Gökçay & Bilgiç (2002), International Journal of Approximate Reasoning 29(2), 107–133은 세 가지 실험 문제에서 더 낮은 비용의 수리 계획을 만들었으나 계획 계산 시간이 상당히 증가했다. https://doi.org/10.1016/S0888-613X(01)00057-3 . 그러므로 VOI를 계산하는 것 자체가 120초를 소모할 수 있다.

### 10.1 왜 posterior top-1이나 p/c 규칙이 일반 해가 아닌가

단일 원인, 완전 정비, 일정 비용, 즉시 검증, 상호 배타적 사건, 부작용 없음인 단순 수리 순서에서는 인접 교환으로 $p_i/c_i$ 내림차순이 최적임을 유도할 수 있다. 먼저 $i$를 수리하는 2개 후보 비용은 $c_i+(1-p_i)c_j$, 먼저 $j$는 $c_j+(1-p_j)c_i$이므로 $i$ 우선 조건은 $p_i/c_i\ge p_j/c_j$. $c$는 수리 시도 비용, $p$는 진짜 원인 확률. 이는 이 보고서가 단순화한 수리 순서 반례용 정의이며 Heckerman 원문의 관측 비용 모델과 동일하지 않다.

그러나 정비 성공확률 $s_i<1$이면 실패 시 원인이 아니라고 배제할 수 없다. $F=i$가 원인 가설, $Z$는 실패 관측, 민감도 및 자연 종료를 포함한 관측 모델에서

$$P(F=i|Z,a)=\frac{P(Z|F=i,a)P(F=i)}{\sum_j P(Z|F=j,a)P(F=j)}.$$

$P(Z|F=i,a)=1-s_i$이고 다른 가설에서 모두 실패한다는 단순 가정일 때 $P(F=i|\text{실패},a_i)=p_i(1-s_i)/(1-p_i s_i)$. 정비 실패를 이유로 해당 설비를 후보 목록에서 즉시 삭제하면 안 된다. 정비가 여러 원인에 영향을 주거나 재시작으로 일시 개선되는 경우의 likelihood는 더 복잡하다. Langseth & Jensen의 non-perfect repair 문제에 대한 자체 유도: https://doi.org/10.1016/S0951-8320(02)00202-8 .

### 10.2 값싼 정보의 가치와 기다림

$z$는 검사 결과, $b$는 현재 믿음, $U(a,F)$는 물리·경제 효과를 반영한 의사결정 효용, $C_t$는 검사 비용, $b_z$는 검사 후 믿음. 지평 1의 순수 정보 가치(제안):

$$EVSI(t)=E_z[\max_{a\in\mathcal A} E[U(a,F)|b_z]]-\max_{a\in\mathcal A}E[U(a,F)|b],$$

$$NetVOI(t)=EVSI(t)-C_t-C_{\rm delay}(t).$$

$C_{\rm delay}$는 지연 중 예상 손실, $EVSI$의 단위는 효용 또는 비용 단위. 같은 허용 행동, 동일 종료 시점, 무비용 정보라면 기대값의 최대화로 $EVSI\ge0$이다. 검사 시간이 길거나 부작용이 있으면 net은 음수가 된다. 검사가 시스템을 바꾸면 순수 정보가 아니라 개입으로 모델링한다. VOI 접근의 근거: https://doi.org/10.1016/S0888-613X(01)00057-3 .

자체 반례: 정답확률 높은 정비가 제품을 폐기하거나 장비 재인증에 긴 시간이 필요하고 검사는 수 초라면 검사 먼저가 나을 수 있다. 반대로 되돌릴 수 있는 센서 확인이나 안전한 시뮬레이션에서의 저비용 진단 행동은 실행이 나을 수 있다. 실제 설비 조작은 제품 what-if와 구별하고 안전·권한·검증 조건을 강제한다.

자연 종료가 있는 사람·사고·차량 이벤트에서 단일 정비 분기 결과의 회복만 보고 정비 효과를 판정하면 안 된다.

$$\Delta T_s(a)=T_{\rm recovery}(\text{no action},s)-T_{\rm recovery}(a,s).$$

$T$는 동일 기준 시점부터 회복까지 경과 틱/초, $s$는 같은 시드·초기 상태. 양수는 단축. 미회복이면 지평 검열 플래그와 함께 별도 판정. 물리·경제 효과도 $U(a,s)-U(\mathrm{wait},s)$로 비교한다. 정답 설비 정비의 직접 성공 5/5는 효과 검증의 출발점일 뿐이며 자연종료 baseline이 없는 경우 원인 개입의 효과 크기는 not found. 소모품에 이미 승인된 정비가 존재하는 경우 중복 정비는 후보가 아니라 기존 상태로 표시한다.

## 11. AMS에 적용할 반증 중심 연구 프로토콜

### 11.1 데이터 계약 및 사건 원장

아래는 문헌에서 그대로 가져온 제품 설계가 아니라 이 보고서의 검증 제안이다. 기준 동작은 현재 switched-on AMS이며 변경 임계값은 프로젝트의 판정 계약에서 사전 승인한다. 재현/통계 기준의 근거는 https://jmlr.org/papers/v11/cawley10a.html ; https://doi.org/10.1287/ijoc.1050.0141 ; https://arxiv.org/html/2510.04711v1 .

사건 행: event_id, group_id, board, seed, operating_state, decision_time, observation_cutoff, available_equip_ids, sensor coverage, route/genealogy 여부, cause family(정답은 오프라인에만), true equipment set, active lever IDs, approved-order state, ranked full list, tie flags, candidate pool, ranker outputs, simulation status, physical delta, economic delta, constraint pass, wall seconds, CPU seconds, parent snapshot hash, baseline hash. 물리 해소와 경제 계약은 다른 bool 값. non-equipment 및 unknown 원인 허용. 새 모델을 이 목록의 정답 필드에 접근하지 못하게 한다.

### 11.2 실험 팔 및 실패 시 조치

| 실험 팔 (사전 계획) | 반증하려는 가설 | 우위가 없거나 실패하면 |
|---|---|---|
| A0 현재 AMS | 기존 기준 재현성 | 분모·로그·재시드 일치부터 수리 |
| A1 단순 표준화 편차/단변량 잔차 | 복잡한 진단은 반드시 더 낫다 | A1이 우수한 고장군에 복잡 모델 강제하지 않음 |
| A2 전파 보정(정상 기준과 경로만 사용) | 전파를 알면 항상 정확해진다 | 지문 겹침, lag, model mismatch로 분해 |
| A3 RBC/T²/SPE/결합 지표 | RBC가 단독 해결책이다 | rank-1/다중 고장/블록 크기 테스트; 동률 표시 |
| A4 물리 prior 포함 causal rank | Granger/TE/PCMCI 그래프가 항상 도움이 된다 | 누락 원인·downsampling·feedback stress test; 불안정 엣지로 탈락 금지 |
| A5 단독·일반 RRF·그룹 RRF·제한 LTR | 여러 순위기는 독립이고 결합이 반드시 우수하다 | 중복 ranker 제거, 그룹 단위 비교, blind validation |
| A6 저비용 후보 선별·racing | 저충실도 승자가 정확 승자다 | 전체 offline 평가에서 top-survival/false drop 및 regret 기준 미달 시 선별 금지 |
| A7 exact branch/병렬 worker | 체크포인트·병렬이면 120초 내 2 full 보장 | restore 일치 및 동시 runtime 분포 검사 |
| A8 uniform paired vs correlation-aware allocation | 고전 OCBA가 더 효율적이다 | 작은 예산에서 균등 배분을 유지하거나 offline에만 사용 |
| A9 wait/test/repair 순차 정책 | 높은 원인확률이면 항상 즉시 정비 | no-action 대비 효과, 수리 불완전성, 비용/안전/시간 계약 확인 |

실험 축: 단일 장비 offset vs 다중 원인, 약한 고장 vs 강한 고장, 국소 vs 긴 전파, 정상 전환 vs 진짜 고장, feedback, 공유 환경, 소모품, 자연종료, late-effect repair, 이미 승인된 정비, 결측 센서, 로깅 지연. 이 축의 빈도나 범위를 제조 현실에 맞게 교정한 실측 분포는 not found. 주입 강도·타입을 임의로 편중시키지 않도록 측정 자료를 얻기 전에는 synthetic stress test로 명시한다. 특정 사건의 정답이 쉽게 드러나는 센서 또는 고장 플래그는 테스트 전 누출 감사를 한다.

### 11.3 62 pinned / 81 scorable / 92 rank observation을 활용하는 순서

1. 기존 자료는 개발·재현용으로 재구성. 사건 연결표를 먼저 만들어 검출, 정답 설비, 정답 원인, 조작 가능 레버, 물리 효과, 경제성의 교집합을 재계산한다. 서로 다른 분모를 붙인 퍼널 그림을 전이확률로 사용하지 않는다.
2. 고정된 새 블라인드 사건 그룹에서 top-1, 진단용 Hit@3/5(제품이 무조건 상위 3/5개를 실행한다는 뜻이 아님), adaptive Hit@pool, MRR, 후보 수, 동률·판정 보류를 평가한다. A0 대비 같은 그룹의 증분과 불확실성을 보고한다. 분모가 바뀌면 별도 표.
3. 모든 모델에 동일한 실시간 입력 cutoff. 장비가 하나도 구별되지 않으면 ambiguous_equipment_set을 결과로 표시하고 센서 검사 후보를 제시한다.
4. offline에서만 정답 설비를 포함해 feasible 레버를 폭넓게 full 평가한다. 후보 풀 밖의 진짜 유효 레버까지 포함해야 false exclusion을 확인할 수 있다. 해당 oracle 결과를 온라인 입력으로 사용하지 않는다.
5. offline의 full vs cheap pair로 저충실도 후보 보존율, 손실 분포, delayed action의 별도 성능을 검증한다. 모델이 학습한 소모품/사람/사고/차량의 행동 가능성도 체크한다.
6. 온라인에서는 feasibility gate, 중복 제거, 불확실성 기반 후보 풀, 검증된 cheap evaluation, deadline-safe full scheduling, 무조치 비교, 조치 후 재관측 순으로 진행한다. 79초가 줄지 않는 동안 정확한 직렬 full 평가 2회는 목표 달성이 아님을 명시한다.
7. top-k 개선에도 실제 해결이 0이면 원인 레버 mapping·경제 계약·자연 종료·권한을 조사한다. 단순히 경제 조건을 완화해서 해결률을 올리지 않는다. 기준 판정 계약과 정책 변경 효과는 별개 팔로 측정한다.

### 11.4 채택 전 필수 보고

- 정의된 같은 사건으로 A0 대비 개선한 Hit@pool와 후보 수. 정답 설비 없는 사건에서 거짓 확신이 얼마나 늘었는지.
- 정답 설비/원인/레버/회복/경제 판정의 단계별 오분류. 실제 해결 수를 절대 개수로 함께 보고.
- full 후보 수와 cheap 후보 수 분리. timeout 포함 deadline 내 완료율, wall/CPU 시간, memory, 복구 일치 여부. 모든 성공 사건만 모아 시간 계산하지 않음.
- 실제 효과 기준의 false elimination 및 regret, 안전 제약 위반, 조치 불가율. 모든 seed 무손실 계약의 통과율과 평균 효과를 각각 기록.
- 고장군별 결과 및 새로운 주입 그룹의 결과. 비교 기준보다 열세인 실험은 기록하고 현재 baseline 유지.
- 사전 채택 임계값, 공장 실제 센서/정비 비용, full/cheap 지표 상관, 적정 후보 수, 독립 블라인드 자료 수, 최종 정비 성공확률은 현재 not found. 특정 목표 %를 외부 수치에서 차용하지 않는다.

## 12. 이 조사로 확정할 수 없는 것

| 요청한 근거 | 확인 상태 |
|---|---|
| TEP, SECOM, 실제 다단 반도체 생산에서 동일 설비 instance 기준 공개 top-k 표 | not found (위에서 찾은 것은 disturbance/불량/공정 영역 또는 센서 지표) |
| AMS 전체 12단계에 대한 SoV/RBC/Granger/TE/PCMCI 독립 재현 | not found |
| 미세조정 없이 모든 상태·고장군에 우수한 단일 ranker | not found; 위 반례들이 조건부 우위를 보여줌 |
| 실제 120초 / 79초 조건의 독립 검증된 후보 평가 절감 | not found |
| 5/5 직접정비를 전체 사건에 일반화할 물리·경제 해소율 | not found |
| Fang 2025 preprint 및 Ali 2026 논문의 독립 재현과 현장 반도체 전이 검증 | not found |
| 레버 예측기의 동시 오차 경계·정확한 런타임 p95/p99·병렬 실측 | not found |

검색으로 찾지 못한 것을 존재하지 않는다고 주장하지 않는다. 반대 문헌의 시뮬레이션은 외부 독립 재현이 아니라 저자 자신의 수치 실험일 수 있다. 이 보고서는 구현 코드를 변경하거나 외부 논문 실험을 재실행한 것이 아니며, 내부 원시 사건 로그는 확인하지 않았다.

## 13. 최종 표 — 이 시각이 우리 사례에서 바꾸는 것

| 우리 사례의 변경/권고 | 근거 URL |
|---|---|
| 순위기 교체 전 설비 지문 분리 가능성·센서 관측을 검사하고 동률 후보를 인정 | Ding et al. 2003 https://aml.engr.tamu.edu/wp-content/uploads/sites/164/2017/11/J4.pdf |
| RBC만으로 진단하지 않고 단변량 기준과 rank-1/다중 고장 시험 유지 | Van den Kerkhof et al. 2013 https://doi.org/10.1016/j.ces.2013.08.007 ; Ji et al. 2016 https://doi.org/10.1016/j.jprocont.2016.01.011 |
| 샘플링 해상도·공통 원인·결정론적 한계를 확인하고 인과 엣지를 단독 탈락 기준으로 사용하지 않음 | Gong et al. 2015 https://proceedings.mlr.press/v37/gongb15.html ; Runge et al. 2019 https://doi.org/10.1126/sciadv.aau4996 ; https://pubmed.ncbi.nlm.nih.gov/34189370/ |
| SECOM 불량 분류와 TEP 영역/유형 판정을 설비 Hit@k로 오인하지 않음. 단순 모델·어려운 고장과 누출 방지 기준 포함 | https://archive.ics.uci.edu/dataset/179/secom ; https://doi.org/10.7910/DVN/6C3JR1 ; https://doi.org/10.1016/j.psep.2026.109888 ; Fang et al. 2025 https://arxiv.org/html/2510.04711v1 |
| 순위 결합은 정보원별 중복 제거부터. 소표본에서 LTR는 grouped blind 평가 없이는 보류 | Deng et al. 2014 https://doi.org/10.1080/01621459.2013.878660 ; Cawley & Talbot 2010 https://jmlr.org/papers/v11/cawley10a.html |
| surrogate 상위 점수를 사실로 보지 않고 offline oracle로 후보 보존율·regret 및 장기 효과를 검증 | Smith & Winkler 2006 https://doi.org/10.1287/mnsc.1050.0451 ; Pfisterer et al. 2022 https://proceedings.mlr.press/v188/pfisterer22a |
| 79초 원자적 평가에 racing을 강제하지 않고 exact branch/동시성/저충실도 성능을 각각 측정 | Li et al. 2018 https://jmlr.org/papers/v18/16-558.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md |
| 동일 시드 비교에서는 균등 짝 배분을 baseline으로 두고 예산 적응·상관 고려 방식과 비교 | Fu et al. 2007 https://doi.org/10.1287/ijoc.1050.0141 ; Cao et al. 2025 https://doi.org/10.1016/j.ejor.2025.04.015 |
| 불완전 수리·자연종료·무조치·검사 비용과 권한을 반영하고 물리 회복/경제 계약을 별도로 유지 | Langseth & Jensen 2003 https://doi.org/10.1016/S0951-8320(02)00202-8 ; Gökçay & Bilgiç 2002 https://doi.org/10.1016/S0888-613X(01)00057-3 ; 내부 수치 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md |
