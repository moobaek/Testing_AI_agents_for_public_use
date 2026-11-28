---
id: E101-webgpt
question_id: E101
domain: simulation-evaluation
source: webgpt
title: 원인별 균등 표본을 운영 분포로 환산하기
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 62핀의 원인 비율이 전체와 다름
---
# E101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E101 연구 보고서 — 원인 균등 표본에서 종단 간 고장 진단 성능을 추정하는 방법

조사일: 2026-11-28. 연구 질문: 고장 원인별 균등 표집, 희귀 원인 과대표집, 동시 발생 사건, 공유 기준판 및 반복 시드가 있는 제조 시뮬레이터에서 어떤 평가 설계가 배포 모집단의 종단 간 진단 성능과 개선량을 타당하게 추정하는가?

## 0. 요약 판정

**채택 권고: 원인 균등 시험은 희귀 원인의 검증을 위한 층화 시험으로 유지하되, 배포 성능은 별도로 발생률 가중 추정하고, 동일 시드의 비교를 유지한 채 독립 실행 군집 단위로 불확실성을 계산한다.** 원인별 성공률의 산술평균은 원인에 동일한 가치를 부여하는 별도 목적에 부합하지만, 일반적으로 현장 발생 건당 성공 확률과는 다르다. 이 구분은 전체확률법칙, 불균등 확률표집의 Horvitz–Thompson(HT) 추정 및 층화 정확도 평가로 뒷받침된다. 근거: Horvitz & Thompson (1952), JASA, https://doi.org/10.1080/01621459.1952.10483446 ; Olofsson et al. (2014), Remote Sensing of Environment, https://doi.org/10.1016/j.rse.2014.02.015 ; Brodersen et al. (2010), ICPR, https://kaybrodersen.github.io/publications/Brodersen_2010b_ICPR.pdf .

- **확립:** 표집확률을 아는 확률표본의 유한 모집단 총계 추정, 모집단 층 비중에 따른 표준화, 의존 관측치의 군집 단위 분산 추정, 짝지은 차이의 분산에 공분산이 들어간다는 사실.
- **일반적 실무:** 정상과 고장 구간 분리, 고장별 반복 실행, 시드/시나리오 그룹 단위 분할, 원인별 분모와 혼동행렬 공개, 사전 고정된 Top-k 지표 및 평가 시한, 기준판 재사용 시 비교 계열 공동 관리.
- **조건부/논쟁점:** 실제 배포에서 원인별 조건부 성능이 그대로 유지되는가, 제한된 군집에서 어떤 신뢰구간이 충분한가, 동시 고장에 대한 부분 정답을 어느 수준까지 인정할 것인가, 경제성까지 포함한 해결의 효용을 어떻게 규정할 것인가. 이러한 사항은 표본을 균등화하는 것만으로 해결되지 않는다.
- **not found:** 이 프로젝트와 같은 반도체 공정·물류·다중 원인·진단·레버·물리적 해결·경제성 전체를 포함하고, 실제 배포 발생률과 표집확률, 시드/핀 군집, 동일 사건 기준판 및 후보 결과가 공개된 독립 벤치마크. 본 조사에서 확인한 공개 자료들은 각각 일부 요소만 검증한다.

군집 및 전이 조건의 근거: Cameron & Miller (2015), Journal of Human Resources, https://doi.org/10.3368/jhr.50.2.317 ; Lipton, Wang & Smola (2018), ICML, https://proceedings.mlr.press/v80/lipton18a.html ; Glasserman & Yao (1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 .

### 조사 방법과 범위

일반 웹 검색으로 표집론 원전, CDC/NCHS 복합표본 지침, 분류 평가 논문, 군집 추론 및 공통난수 논문, 공정 시뮬레이션 데이터 원 등록처, 실제 산업 데이터 등록처, RCA 벤치마크 논문 및 저장소를 교차 확인했다. 논문은 저자·연도·게재처와 URL을 제시한다. 출판사 접근 제한(403), DOI 리다이렉트 및 자바스크립트 제한이 있는 경우 검색으로 반환된 원 등록처 설명 또는 저자 공개본을 사용했다. 이는 체계적 문헌고찰의 완전성이나 원자료 전수 검증을 의미하지 않는다. 공개 자료의 원시 시계열과 모델 예측을 내려받아 재실행한 것은 아니며, 아래 재현 실험은 명시한 합성 자료로 직접 산술 및 신뢰구간을 계산한 것이다. Deep Research는 사용하지 않았다.

프로젝트 배경: 첨부된 01-FACTORY-SIM-BRIEF.md(2026-11-28, 내부 잠정 자료)를 사용했다. 내부 자료의 공개 URL: not found. 외부 출판 사실과 혼동하지 않는다. 구체적인 새 정책의 실측 성능은 추정하지 않고, 현재 평가 프로토콜을 교체·보완하는 방법을 제안한다.

## 1. (a) 무엇을 측정하는가: 결정, 모집단, 관측 단위, 시점

### 1.1 목적을 세 가지로 분리

| 목적 | 모집단/분모 | 지표 | 해석 |
|---|---|---|---|
| 배포 고장 진단 | 고정된 운영 기간과 운영판에서 발생한 모든 적격 고장 사건 | 발생률 가중 종단 간 성공률 | 무작위로 만나는 고장 한 건을 성공적으로 처리할 확률 |
| 희귀 원인 검증 | 사전 정의된 원인 층을 동일 비중으로 상정 | 원인 균등 성공률 및 최저 원인 성능 | 드문 고장을 포함한 진단 범위 |
| 실제 운영 안전성 | 전체 감시 시간 또는 사전 정의한 모든 의사결정 기회(정상 포함) | 오경보/장비시간, 정밀도, 유해 개입률, 손실 | 현장 운영 비용·안전성 |

위 표는 E101의 설계 제안이다. 통계적 근거는 층화 정확도 추정 및 원인별 균등 지표의 구별이다. Olofsson et al. (2014), https://doi.org/10.1016/j.rse.2014.02.015 ; Brodersen et al. (2010), https://kaybrodersen.github.io/publications/Brodersen_2010b_ICPR.pdf . 정상 구간을 포함한 시간 범위 평가의 근거: Tatbul, Lee, Zdonik, Alam & Gottschlich (2018), *Precision and Recall for Time Series*, NeurIPS, https://proceedings.neurips.cc/paper/2018/file/8f468c873a32bb0619eaeb2050ba45d1-Paper.pdf .

고장 발생 건당 성능과 공장 하루당 기대 해결 건수는 다르다. 기간 노출량을 T(장비시간 등), 고장 사건 수를 N, 성공 건수를 C로 정의하면 고장 성공률 A=C/N(무차원), 고장 발생률 lambda=N/T(건/장비시간), 성공 사건률 C/T=lambda A(건/장비시간)이다. 이는 정의로부터의 항등식이다. 여러 정책이 이후 고장 발생 자체를 바꾸는 경우 고정된 사건 표본의 A와 실제 운영 중의 C/T를 별도 추정할 것을 권고한다. 정책별 발생 사건만 골라 비교하면 분모가 정책에 종속된다. 비교 목적을 먼저 정의하는 근거: https://doi.org/10.1080/01621459.1952.10483446 ; https://doi.org/10.1287/mnsc.38.6.884 .

### 1.2 관측 단위와 독립 표집 단위

| ID | 단위 | 역할 |
|---|---|---|
| scenario_id | 판/공정 구성·운영 모드·환경 | 고정 층 또는 상위 랜덤 군집 |
| run_id | 시나리오, 초기 상태, 외생 난수 스트림으로 식별한 실행 | 기본 1차 표집 단위(PSU) 후보 |
| seed_pair_id | 기준과 후보가 공유하는 외생 고장·수요 난수 묶음 | 짝지은 비교 키 |
| pin_id | 분석을 시작하는 특정 시점/스냅샷 | 의사결정 기회; 다수 사건을 포함할 수 있음 |
| event_id | 하나의 고장 에피소드/인과적으로 정의된 개별 고장 | 기본 성공률의 분자·분모 단위 |
| arm_id | 고정 버전의 기준/후보 정책 | 동일한 사건의 비교 팔 |
| intervention_id | 추천 및 실제 시행한 조치 | 물리적·경제적 판정 근거 |

같은 실행의 시간 틱, 센서 수, 반복 핀, 같은 고장의 반복 관측 또는 여러 what-if 실행은 독립 고장 표본으로 세지 않는다. 한 핀에 여러 개의 실제 고장이 있으면 사건별 점수는 각각 기록하되, 같은 핀/실행의 상관을 분산에서 유지한다. 상위 실행이 다른 핀까지 공유 상태를 가지면 핀이 아니라 실행 전체를 군집으로 묶는다. 독립적인 외생 실행이 아닌 공유 기준판이 여러 실행의 결과에 영향을 미치면 공통 부모를 더 높은 군집으로 사용하거나 공유 의존성을 별도 모형화한다. 이는 이 프로젝트에 대한 군집 설계 권고이며, 이론 근거는 Cameron & Miller (2015), https://escholarship.org/uc/item/1jq5d0pq ; CDC/NCHS, Variance Estimation, https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx .

가정: 독립 PSU는 서로 독립적으로 생성된 외생 난수·초기 상태 묶음이고, 같은 seed 값이라도 서로 독립인 RNG 스트림일 수 있으며 반대로 다른 seed 값이라도 공통 부모 상태를 공유할 수 있다. 따라서 문자열 seed 자체가 독립성을 증명하지는 않는다. 모델이 모든 연구에서 공통으로 동결된 고정 객체인 경우에는 그 객체에 조건부인 추론임을 명시한다.

### 1.3 결정 시점의 정보 계약

사건 i의 고장 시작 시각 t0_i(초 또는 시뮬레이터 틱), 최초 적격 의사결정 시각 t_i, 평가 마감 t_i+H_i를 고정한다. 결정 함수는

$$a_i^{(m)} = f_m(\mathcal I_{t_i}, B_i), \qquad \mathcal I_{t_i}=\{x(u):u\le t_i;\ \text{그때 확인 가능한 운전상태·작업기록·승인 상태·조치 가능 목록}\}.$$

m은 정책 버전, x(u)는 시간 u에 실제 사용 가능한 관측, B_i는 계산/행동 예산(초·후보 수·비용 단위 등)이다. H_i는 탐지 또는 해결을 기다리는 고정 기간으로, 예를 들어 프로젝트 운영 계약에 따라 결정하며 본 보고서가 숫자를 보편값으로 정하지 않는다. 미래 센서값, 실제 주입 원인 ID, 미래 정비 기록, 실제 성공한 what-if 결과 등은 채점용으로만 보관한다. 학습·정규화·특성선택·threshold 선정도 보류 실행을 보아서는 안 된다. 시간 범위 지표 및 블록 분할 근거: Tatbul et al. (2018), NeurIPS, https://proceedings.neurips.cc/paper/2018/file/8f468c873a32bb0619eaeb2050ba45d1-Paper.pdf ; Roberts et al. (2017), Ecography 40:913–929, https://doi.org/10.1111/ecog.02881 .

현장에서 고장 원인을 이미 아는 조건으로 핀을 생성하는 것은 평가자의 표집에만 허용한다. 그 핀이 실제 시스템에서도 자동으로 발생할 수 있는지 구분한다. oracle 주입 시점에서만 호출한 모델 성능은 '고장을 알려 준 조건부 진단'이지 자동 탐지 포함 종단 간 성능이 아니다. 기준과 후보는 동일한 배포 가능한 호출 규칙, 계산 시간 및 조치 승인 규칙으로 시험한다. 실제 고장 발생 여부와 무관하게 발생하는 경보도 기록해야 한다. 제안의 근거: https://proceedings.neurips.cc/paper/2018/file/8f468c873a32bb0619eaeb2050ba45d1-Paper.pdf ; https://arxiv.org/html/2412.17015v2 (RCAEval의 실패 사례 조건부 평가와 구별).

### 1.4 단계별 정답과 종단 간 성공

사건 i의 진실 집합 G_i(고장 원인과 장비의 식별자), 정책의 상위 k개 순위 집합 R_i,k, 탐지 지시변수 D_i, 정답 장비 지시변수 E_i, 정답 원인 지시변수 C_i, 실행 가능한 연결 레버 지시변수 L_i, 물리 해결 P_i, 경제성/안전성 판정 K_i를 정의한다. 각각 0/1, 단위 없음. 각 단계의 일치와 한계는 평가 시작 전에 고정한다.

$$Y_i^{diag}=D_i E_i C_i,\qquad Y_i^{act}=D_i E_i C_i L_i,\qquad Y_i^{strict}=D_i E_i C_i L_i P_i K_i.$$

Y_diag는 자동 탐지 포함 정확한 진단, Y_act는 실행 가능한 조치까지, Y_strict는 정확한 경로의 물리·경제적 해결까지의 엄격한 종단 간 성공이다. 진단이 틀렸지만 다른 유효한 조치가 물리적으로 해결할 수도 있으므로 별도로 Y_i^outcome=P_i K_i를 공개한다. 실제 해결을 원인 맞힘과 같다고 두지 않는다. 위 곱은 독립성 가정을 사용하지 않는 교집합의 지시변수이다.

$$P(D\cap E\cap C\cap L)=P(D)P(E|D)P(C|D,E)P(L|D,E,C).$$

단계별 조건부 통과율의 분모는 이전 단계까지 모두 통과한 사건의 수(가중 분석에서는 그 가중 합)이다. 서로 다른 가용성 마스크를 가진 단순 단계별 비율을 곱하면 안 된다. 무응답, 계산 시간 초과 및 후보 없음은 적격 사건이면 0으로 기록하고, 실제 검증 관측이 유실된 것은 별도로 missing으로 기록한다. 평가자가 보지 못하는 고장까지 포함한 분모가 필요하다. 출처/설계 근거: RCAEval의 정답 순위 지표, Pham et al. (2025), WWW Companion, https://doi.org/10.1145/3701716.3715290 ; CDC의 응답/무응답 조정, https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx . 종단 곱과 경제성 기준은 본 보고서의 운영 정의이며 제조업 보편 표준이라고 주장하지 않는다.

### 1.5 동시 고장·부분 일치·자연 회복

사건별 하나의 정답을 가진 경우 Hit@k=1{정답이 R_i,k에 포함}. 한 핀에서 G_i가 여러 원인을 포함하면 다음을 구별한다.

$$\begin{aligned}
Exact_i&=\mathbf 1(R_i=G_i),\\
Recall_i@k&=\frac{|R_{i,k}\cap G_i|}{|G_i|},\\
Precision_i@k&=\frac{|R_{i,k}\cap G_i|}{|R_{i,k}|},\\
J_i@k&=\frac{|R_{i,k}\cap G_i|}{|R_{i,k}\cup G_i|}.
\end{aligned}$$

분모는 각기 전체 정답 수, 제시한 후보 수, 합집합 크기(건)이다. G_i가 비어 있는 정상 기회는 위 고장 지표에서 빼고 별도 오경보 지표로 처리한다. 후보가 없고 실제 고장이 있는 경우 precision을 0으로 처리하는 정책을 명시한다. 사건별 점수는 중복된 후보 ID를 제거하고 한 고장에 한 번만 매칭한다. 원인 집합 정확도는 핀 수준이고 사건별 성공률과 혼용하지 않는다. 권고의 근거: RCAEval 논문의 다중 정답 순위 정의, https://arxiv.org/html/2412.17015v2 (4.2절). 아래의 AC@k는 recall@k와 반드시 동일하지 않다.

고장들이 서로 겹쳐 있을 때 단일 알람이 여러 고장에 중복 성공으로 처리되는 것을 방지할 수 있도록 장비/원인/시간 허용 구간을 정의하고, 사건별 또는 핀별 점수 목적에 따라 대응관계를 결정한다. 해결 여부는 동일 외생 난수의 무조치/기준 대비 추가로 개선된 물리 지표 및 재발 여부로 평가한다. 자연 종료·이미 승인된 정비·다른 정책의 조치로 끝난 사건을 추천의 효과로 귀속시키지 않는다. 이는 제안된 판단 계약이다. 시간 범위 평가와 공통난수 비교의 근거: https://proceedings.neurips.cc/paper/2018/file/8f468c873a32bb0619eaeb2050ba45d1-Paper.pdf ; https://doi.org/10.1287/mnsc.38.6.884 .

## 2. (b) 표집확률을 보정하는 추정 방법

### 2.1 원인 균등 평균과 배포 평균

서로 배타적이고 전체를 덮는 원인 또는 원인×운전모드×시나리오 층 h=1,...,H를 정의한다. P는 목표 배포 분포, Q는 시험 표집 분포다.

$$p_h=P(H_i=h),\quad q_h=Q(H_i=h),\quad r_{mh}=E_P[Y_i^{(m)}\mid H_i=h].$$

p_h, q_h 및 r_mh는 0~1의 무차원 비율이며 합계 p_h=q_h=1(각각 층 전체 합). 고정된 적격 고장 모집단이라면 p_h=N_h/N으로, N_h는 층 사건 건수, N은 전체 사건 건수이다.

$$A_m^P=\sum_{h=1}^H p_h r_{mh},\qquad A_m^{bal}=\frac{1}{H}\sum_{h=1}^H r_{mh},\qquad \Delta^P=\sum_h p_h(r_{1h}-r_{0h}).$$

A는 성공 비율, 100A는 %, 100Delta는 %p 차이이다. 상대 개선율은 기준이 0이 아닐 때만 100Delta/A_0^P(%)로 별도 기록한다. Y가 원인 분류 정답 지시변수이면 A_bal은 매크로 재현율(균등 정확도)에 해당한다. 종단 성공 지시변수이면 원인 균등 종단 성공률이다. 일반적인 전체 정확도와 매크로 F1은 다른 목적의 지표다. 이 수식은 전체확률법칙에서 직접 유도되며 정확도에 대한 층화 적용 사례: Olofsson, Foody, Herold, Stehman, Woodcock & Wulder (2014), *Good practices for estimating area and assessing accuracy of land change*, Remote Sensing of Environment 148:42–57, https://doi.org/10.1016/j.rse.2014.02.015 ; 균등 정확도: Brodersen, Ong, Stephan & Buhmann (2010), *The Balanced Accuracy and Its Posterior Distribution*, ICPR, https://kaybrodersen.github.io/publications/Brodersen_2010b_ICPR.pdf .

$$A_m^P-A_m^{bal}=\sum_h(p_h-1/H)r_{mh}.$$

따라서 배포 비중이 균등하거나 모든 층의 성능이 같으면 두 지표가 일치한다. 일반적으로는 일치하지 않으며 개선량의 부호가 바뀔 수도 있다. 본 보고서의 5절은 실제 계산으로 보인다.

단일 정답 원인에서 모집단 혼동행렬의 셀을 M_hj=P(실제 h, 예측 j)로 정의하면 M_hj=p_h P(예측 j|실제 h)이다. 대각합이 전체 정확도, M_hh/p_h가 원인 h 재현율, M_jj/(sum_h M_hj)가 예측 j의 정밀도이다. 행과 열의 분모를 구별하며, 오경보를 알고 싶으면 정상 클래스를 표집/모집단에 포함한다. 비율 기반의 모집단 오류행렬 근거: https://doi.org/10.1016/j.rse.2014.02.015 .

### 2.2 유한 모집단 확률표본: HT와 Hájek 비율 추정

모집단 U={1,...,N}을 동결하고 S를 표본, I_i=1{i in S}, pi_i=P_design(I_i=1)>0, pi_ij=P_design(I_i=I_j=1)로 놓는다. pi는 고장 발생 확률이 아니라 **표집 설계에 의해 해당 사건이 평가 표본에 들어올 확률**이다. 모든 확률은 단위 없음. 각 사건을 중복 제거하여 한 번만 사용한다.

$$\widehat T_m^{HT}=\sum_{i\in S} \frac{Y_i^{(m)}}{\pi_i},\quad \widehat A_m^{HT}=\frac{\widehat T_m^{HT}}{N}.$$

E_design(I_i/pi_i)=1이므로 HT 총계와 N을 알고 있을 때의 HT 평균은 불편이다. N을 모르는 경우 흔히 사용하는 정규화 비율 추정량은

$$\widehat A_m^{Hajek}=\frac{\sum_{i\in S} w_iY_i^{(m)}}{\sum_{i\in S}w_i},\qquad w_i=1/\pi_i.$$

가중치는 대표되는 사건 수에 대응하는 무차원 수치이다. 비율 추정은 일반적으로 정확히 불편하다고 할 수 없으며, 분모가 랜덤이다. 원전: D. G. Horvitz & D. J. Thompson (1952), *A Generalization of Sampling Without Replacement from a Finite Universe*, Journal of the American Statistical Association 47(260):663–685, https://doi.org/10.1080/01621459.1952.10483446 ; 공개 원문 사본 https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf ; Penn State STAT 506, https://online.stat.psu.edu/stat506/Lesson03 ; 실무 가중치/사후층화 예: CDC/NCHS https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx .

알려진 N을 쓰는 HT 평균의 설계 분산:

$$\operatorname{Var}_d(\widehat A^{HT})=\frac{1}{N^2}\sum_{i\in U}\sum_{j\in U}(\pi_{ij}-\pi_i\pi_j)\frac{Y_iY_j}{\pi_i\pi_j}.$$

pi_ii=pi_i. 모든 필요한 pi_ij가 양수인 설계에서 표본 이중합의 각 항을 pi_ij로 추가 나누면 분산의 불편 추정량이 된다. pi_ij=0인 쌍이 있으면 그 형태를 무조건 적용할 수 없다. 정확한 표집분산 대신 실제 다단계 설계를 반영한 선형화 또는 반복 가중치를 사용한다. 동일 공식은 Y를 짝차이 d_i=Y_i^1-Y_i^0으로 바꾸어 적용할 수 있다. 출처: https://doi.org/10.1080/01621459.1952.10483446 ; https://online.stat.psu.edu/stat506/Lesson03 ; Rao & Wu (1988), JASA, https://doi.org/10.1080/01621459.1988.10478591 .

### 2.3 단순 층화와 사후층화

층마다 N_h 중 n_h개를 독립적으로 단순무작위 비복원 추출하면 pi_i=n_h/N_h, w_i=N_h/n_h이다. r_hat_mh=(1/n_h)sum_{i in S_h}Y_i^m이고, 배포 정확도의 층화 추정은 sum_h(N_h/N)r_hat_mh이다. 독립 층·사건 단순무작위 추출의 경우

$$\widehat{\operatorname{Var}}(\widehat A)=\sum_h p_h^2(1-f_h)\frac{s_h^2}{n_h},\quad f_h=\frac{n_h}{N_h},\quad s_h^2=\frac{\sum_{i\in S_h}(Y_i-\bar Y_h)^2}{n_h-1}.$$

짝차이면 Y 대신 d를 사용한다. f_h는 유한 모집단 표집 비율, s_h^2는 층내 표본분산이며 각각 무차원 또는 성공비율 제곱 단위이다. n_h>=2 필요. 군집 표집에서는 이 사건 독립 분산식을 그대로 쓰지 않는다. 출처: Olofsson et al. (2014), https://doi.org/10.1016/j.rse.2014.02.015 (층화 정확도, 분산); https://online.stat.psu.edu/stat506/Lesson03 ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx .

일반적으로 실험 생성 분포 Q를 알고 층 안에서 P와 Q의 결과 분포가 같다면 w_i=p_h/q_h를 이용한 중요도 가중 평균도 가능하다. n개 독립 Q 추출이면 A_hat=(1/n)sum_i w_iY_i이며 정규화 비율도 보고할 수 있다. 층 내에서 실제 배포와 같은 생성 조건이어야 한다. 고정된 원인 할당량에서는 층별 평균 표준화가 더 직접적이다. p_h가 실제 로그에서 추정되면 그 불확실성도 전달한다. 출처: https://proceedings.mlr.press/v80/lipton18a.html ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx .

### 2.4 핀 선택, 동시 발생, 다중 표집틀

예를 들어 하나의 핀에 설비 원인과 환경 원인이 동시에 들어 있고 어느 원인 목록에서든 선택될 수 있다. 원인별 목록에서 똑같은 핀을 두 번 채점했다고 해서 독립 사건 두 개가 되는 것은 아니다. 다단계 선택을 정확하게 기록한다.

- 실행 g가 확률 pi_g로 뽑힌 후 핀 j가 pi_j|g로, 사건 i가 pi_i|gj로 선택되는 유일 경로에서는 pi_i=pi_g pi_j|g pi_i|gj.
- 같은 사건이 여러 핀 또는 여러 원인 목록에서 들어올 수 있다면 pi_i=P(union_k I_ik=1). 두 경로 A,B의 경우 pi_A+pi_B-pi_AB. 경로가 독립일 때에만 pi_i=1-product_k(1-pi_ik)를 사용한다. 단일 무작위 추출의 비복원 종속성을 독립으로 취급하지 않는다.
- 평가에 선택된 핀에 딸려 들어오는 모든 사건도 그 포함확률을 계산한다. 선택 이유(목표 원인)와 실제 동시 원인 집합, 모든 표집 경로를 기록한다.
- 사건 수준 모집단은 고유 event_id로 중복 제거한다. 핀 수준 전체 원인 정답은 고유 pin_id로 채점한다. 두 모집단의 가중치는 달라질 수 있다.

첫 번째 식은 조건부 확률의 곱, 두 번째 식은 합집합 확률 항등식이다. 이론 및 실무 출처: CDC/NCHS https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx ; Statistics Canada, *Estimation in classical multiple-frame surveys*, https://www150.statcan.gc.ca/n1/pub/12-001-x/2021002/article/00008/03-eng.htm (Hartley의 중첩 표집틀 이론 설명); Horvitz & Thompson (1952), https://doi.org/10.1080/01621459.1952.10483446 .

대안으로 처음부터 사건 원인 집합의 배타적 층을 정의한다(예: 설비 단독, 소모품 단독, 설비+환경, 기타 복합 등). 혹은 한 사건의 독립적으로 확인 가능한 주원인 규칙을 고정하고 동시 원인을 보조 변수로 둔다. 각 원인 marginal p_h를 복합 사건에도 각각 더하여 합이 1을 넘게 하면 단일 사건당 정확도가 아니다. 다중라벨 성능은 별도의 다중라벨 모집단으로 보고한다. 복합 원인의 빈도는 프로젝트 실측이 필요하며 외부 범위: not found.

### 2.5 표집확률이 없거나 0인 경우

선별된 20개의 사례가 판단자가 어려운/쉬운 사례를 임의로 고른 것인지, 각 층 안에서 확률표집된 것인지 구별한다. 표집확률을 모르면 역확률 가중치는 계산할 수 없고, 모집단 p_h만 알아도 층 내 선택편향을 제거할 수 없다. 이를 조건부 스트레스 테스트로 표기한다. p_h>0인데 시험에서 q_h=0인 층은 positivity/support 위반으로 외삽이 필요하다. 관측된 층 집합 O에서 성능을 알고 누락 층 비중 m=sum_{h notin O}p_h라면, 0<=Y<=1로부터

$$\sum_{h\in O}p_h r_h\ \le A^P\ \le\ \sum_{h\in O}p_h r_h+m.$$

이는 성능 범위만 사용한 식별 경계이며 표본오차 구간과는 다르다. 두 정책의 차이는 누락층에서 [-1,1]이므로 관측층의 가중 차이에 ±m을 더한 식별 범위를 낸다. 발생률 추정이 불확실하면 사전 지정한 가능한 p 벡터의 집합 안에서 최소/최대 성능 및 개선량을 계산한다. 근거: HT의 양수 포함확률 조건 https://online.stat.psu.edu/stat506/Lesson03 ; label shift 전제 및 비식별 문제 https://proceedings.mlr.press/v80/lipton18a.html . 경계식은 위 가정으로부터 본 보고서가 유도했다.

## 3. (b 계속) 군집 추론, 공유 기준판 및 반복 연구

### 3.1 짝차이를 계산한 뒤 군집 단위로 불확실성을 계산

$$d_i=Y_i^{(1)}-Y_i^{(0)}\in\{-1,0,1\},\quad \widehat\Delta=\frac{\sum_i w_id_i}{W},\quad W=\sum_i w_i.$$

짝은 같은 사전 지정 사건 및 초기/외생 조건을 의미한다. 정책에 따라 내부 동작이 바뀌더라도 외생 난수 스트림(고장 발생, 수요 등)을 역할별로 분리하고 공통 이벤트 ID를 유지한다. 후보의 실패/타임아웃을 버려 완전사례만 남기지 않는다. 공통난수의 분산 효과는

$$\operatorname{Var}(X_1-X_0)=\operatorname{Var}(X_1)+\operatorname{Var}(X_0)-2\operatorname{Cov}(X_1,X_0).$$

양의 공분산일 때 분산이 줄어들며, 모든 시스템에서 양수라고 보장되지 않는다. 출처: Glasserman & Yao (1992), *Some Guidelines and Guarantees for Common Random Numbers*, Management Science 38(6):884–908, https://doi.org/10.1287/mnsc.38.6.884 ; 저자 기관 원문 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

독립 동일 설계의 실행 군집 g=1,...,G(임의 군집 크기, 군집 내 의존 허용), 고정 가중치의 비율 추정량에 대한 단순 선형화:

$$u_g=\sum_{i\in g}w_i(d_i-\widehat\Delta),\qquad \widehat V_{cl}(\widehat\Delta)=\frac{G}{G-1}\frac{\sum_g u_g^2}{W^2}.$$

근사 양측 95% CI는

$$\widehat\Delta\ \pm\ t_{G-1,0.975}\sqrt{\widehat V_{cl}}.$$

u_g는 가중 합, W는 전체 가중치, 분산은 성공 비율 제곱, CI에 100을 곱하면 %p이다. 이 식은 독립 군집의 비율 선형화와 단일 평균 모형의 유한 군집 보정으로 유도된다. 임의 다단계 비복원/층화 설계의 만능 분산식은 아니다. 고정 모집단 비중에 맞춘 층별 비율 표준화에서는 W_h=sum_{i in S_h}w_i, rhat_dh=sum_{i in S_h}w_id_i/W_h로 하고, 공동 군집 점수를

$$v_g=\sum_h p_h\frac{\sum_{i\in g\cap S_h}w_i(d_i-\widehat r_{dh})}{W_h},\qquad \widehat V_{cl}=\frac{G}{G-1}\sum_g v_g^2$$

로 계산하는 근사를 사용할 수 있다. 같은 군집이 여러 원인에 기여할 경우 합을 먼저 구해 층 사이 공분산을 보존한다. 확률표집의 공식 분산은 실제 PSU 층화, 가중치, 유한 모집단 보정에 맞춘다. 이론 출처: Cameron & Miller (2015), *A Practitioner's Guide to Cluster-Robust Inference*, Journal of Human Resources 50(2):317–372, https://doi.org/10.3368/jhr.50.2.317 ; 저자 공개본 https://escholarship.org/uc/item/1jq5d0pq ; CDC/NCHS https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx .

### 3.2 군집 부트스트랩과 적은 군집

실무 권고: (1) 가장 높은 독립 PSU를 찾는다. (2) 시나리오가 고정 층이면 층별로 PSU를 원래 수만큼 복원추출한다. (3) 선택된 PSU의 모든 핀·사건·모든 팔을 함께 복사하며 재추출된 군집에 새 복제 ID를 부여한다. (4) 설계에 따라 가중치를 재계산하고 전체 지표 및 짝차이를 재추정한다. (5) 예시 설정 B=10,000회의 반복으로 2.5%, 97.5% 분위수 또는 적절한 studentized interval을 보고한다. B는 본 보고서의 설정 제안이지 보편적인 최소값이 아니다. 별도 배포 로그로 p_h를 추정했다면 로그의 독립 군집도 반복마다 재표집한다. 두 데이터 출처가 공유되면 공동 재표집한다.

독립 군집을 반복 생성하는 모형의 단순 cluster bootstrap과 실제 복합 조사 설계의 bootstrap은 구별한다. 층화·비복원·다단계 확률표집이면 설계에 적합한 재척도/반복가중 방식(Rao–Wu 등)을 사용한다. 근거: Field & Welsh (2007), *Bootstrapping Clustered Data*, JRSS Series B 69(3):369–390, https://doi.org/10.1111/j.1467-9868.2007.00593.x ; Rao & Wu (1988), *Resampling Inference with Complex Survey Data*, JASA 83(401):231–241, https://doi.org/10.1080/01621459.1988.10478591 ; CDC/NCHS https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx .

Cameron & Miller는 균형 군집의 회귀 맥락에서 적은 군집이라는 경계가 문제에 따라 약 20 미만부터 50 미만까지 달라질 수 있다고 설명한다. 이는 이 프로젝트의 최소 시드 수를 보증하지 않는다. 군집 수·군집 크기·희귀층의 군집 수·군집 가중치 집중을 같이 보고한다. 적은 군집의 회귀에서는 CR2와 Satterthwaite 자유도 등의 보정이 제안되어 있다. 참고: Pustejovsky & Tipton (2018), *Small-Sample Methods for Cluster-Robust Variance Estimation and Hypothesis Testing in Fixed Effects Models*, Journal of Business & Economic Statistics 36(4):672–683, https://doi.org/10.1080/07350015.2016.1247004 ; Cameron & Miller https://escholarship.org/uc/item/1jq5d0pq .

모든 군집에서 성공이 0이면 관측 분산이 0이 되더라도 미래 성공 확률이 정확히 0이라고 결론내리지 않는다. 이 상황의 단순 부트스트랩과 Wald 구간은 퇴화할 수 있다. 군집 단위의 이항 성공 여부(사건 성공률과 다른 estimand)에 대한 정확 구간, 사전 지정한 모형 및 민감도 분석, 추가 독립 실행을 검토한다. 희귀 원인별로 관측된 독립 군집이 하나도 없다면 층 성능/CI는 not found. 군집 수에 대한 보편적인 보증값도 not found. 근거: https://wwwn.cdc.gov/nchs/nhanes/tutorials/reliabilityofestimates.aspx ; https://doi.org/10.3368/jhr.50.2.317 .

### 3.3 설계 효과, 정밀도 및 표본 크기

$$DEFF(\widehat\theta)=\frac{\operatorname{Var}_{design}(\widehat\theta)}{\operatorname{Var}_{SRS}(\widehat\theta)},\qquad n_{\mathrm{eff,design}}\approx n/DEFF.$$

같은 크기 m의 군집에서 공통 분산 sigma^2와 모든 서로 다른 사건 사이 동일한 상관 rho를 가정하면 Var(군집합)=m sigma^2[1+(m-1)rho]이므로 단순 평균에 대한 DEFF=1+(m-1)rho가 유도된다. 예시 m=5, rho=0.25이면 DEFF=2, 100개 사건의 정보량은 해당 이상화 조건에서 독립 50개 수준이다. 이 수치는 가정 예제이지 현장 측정치가 아니다. 가중치 집중 진단으로 n_eff,w=(sum w_i)^2/sum w_i^2도 병기하되, 이는 군집 상관을 포함하지 않으므로 군집 CI를 대체할 수 없다. 출처: CDC/NCHS, https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/reliabilityofestimates.aspx ; Cameron & Miller https://doi.org/10.3368/jhr.50.2.317 . 프로젝트의 실제 ICC, 설계효과, 희귀층 유효표본수: not found.

독립 실행별 차이 Z_g가 동일 분산 sigma_Z^2인 단순 설계의 계획상 필요한 G 근사는 (z_(1-alpha/2) sigma_Z / epsilon)^2 이다. epsilon은 목표 신뢰구간 반폭(비율), z는 표준정규 분위수이다. 이는 평균의 표준오차 sigma_Z/sqrt(G)에 기반한 계획식이다. 예비 독립 시드로 sigma_Z를 구하고, 목표 정밀도 및 원인별 최소 관측을 동시에 충족하도록 계산한다. 작은 G에서는 t 분위수와 실제 군집 구조를 반영하여 계획한다. 외부 논문의 실험 반복 수를 그대로 표본 수의 정답으로 삼지 않는다. 근거: https://doi.org/10.3368/jhr.50.2.317 ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx .

### 3.4 여러 후보가 한 기준판을 재사용하는 경우

동일한 군집 g의 기준 결과 Z_0g가 후보 j와 k의 차이 모두에 들어간다.

$$\operatorname{Cov}(Z_j-Z_0,Z_k-Z_0)=\operatorname{Cov}(Z_j,Z_k)-\operatorname{Cov}(Z_j,Z_0)-\operatorname{Cov}(Z_0,Z_k)+\operatorname{Var}(Z_0).$$

차이 추정치가 독립이라는 가정을 하지 않는다. 기준판 저장본을 재사용한 횟수는 독립 실행 수가 아니다. 기준과 모든 후보를 동일 PSU 블록으로 재표집하고, 평가 계열(공통 기준을 공유하는 연구/후보들)을 기록한다. 사전 지정한 주요 비교는 짝차이 CI를 사용한다. 여러 후보를 탐색하고 가장 좋은 후보를 선택할 때는 별도의 시드·판 보류 평가를 수행하고, 확증 비교가 K개라면 보수적으로 각 양측 CI의 오류수준을 alpha/K로 조정하는 방법 또는 설계에 맞는 공동 max-statistic을 검토한다. Dunnett (1955), *A Multiple Comparison Procedure for Comparing Several Treatments with a Control*, JASA 50(272):1096–1121, https://doi.org/10.1080/01621459.1955.10501294 는 공통 대조 비교의 고전적 근거이나 독립 정규 ANOVA용 표를 군집·가중 시뮬레이션에 바로 적용하지 않는다. 공분산 항등식은 직접 유도, 공통난수 원전 https://doi.org/10.1287/mnsc.38.6.884 .

### 3.5 보류 분할과 전이 검증

Roberts, Bahn, Ciuti, Boyce, Elith, Guillera-Arroita, Hauenstein, Lahoz-Monfort, Schröder, Thuiller, Warton, Wintle, Hartig & Dormann (2017), *Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure*, Ecography 40:913–929, https://doi.org/10.1111/ecog.02881 는 구조적 의존성을 보존하는 블록 교차검증을 권고한다. 제조업 적용 제안은 같은 실행, 겹치는 시계열 및 공통 저장 상태를 훈련/튜닝/보류에 섞지 않는 것이다. 새로운 운영판 전이를 주장할 경우 해당 판 또는 모드 전체를 보류한다. 고정된 판들에 대한 평균은 새로운 공장 전체에 대한 랜덤 표본 평균이 아니다. 새 공장 일반화의 독립 단위가 공장이라면 시드 수가 아무리 많아도 공장 수를 대체하지 못한다.

## 4. (c) 정량 근거와 전이 가능 범위

### 4.1 문헌에서 실제 확인한 수치

| 문헌/자료 | 보고 수치 및 분모 | 성립 조건·한계 | 원 URL |
|---|---|---|---|
| Cameron & Miller, 2015, JHR | 적은 군집의 예시 경계: 약 20 미만~50 미만, 균형 군집 회귀의 맥락 | 고정 최소 표본수 규칙이 아님 | https://escholarship.org/uc/item/1jq5d0pq |
| CDC/NCHS NHANES | 2년 주기 30 PSU, 약 5,000명 검진; 설계효과와 유효표본수의 정의 | 인구조사 사례이며 공장 반복 실험 권장량이 아님 | https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx |
| Reinartz, Kulahci & Ravn, 2021, Computers & Chemical Engineering 149, 107281 | 28종 고장, 6 운전모드, 고장별 500번 난수 실행, 100시간, 3분 샘플 간격 | 모의 화학 공정; 모드/크기·변경 조건 존재; 실제 발생률 아님 | https://doi.org/10.11583/DTU.13385936.v1 ; https://doi.org/10.1016/j.compchemeng.2021.107281 |
| Pham et al., 2025, WWW Companion | RE1 375, RE2 270, RE3 90, 전체 735 실패 사례, 3 시스템, 11종 원인 | 주입 실험; 실제 서비스 장애 발생률 아님 | https://zenodo.org/records/14590730 ; https://doi.org/10.1145/3701716.3715290 |
| 동일 RCAEval 논문 표 6, RE2 Train Ticket | metric BARO의 원인별 AC@1: 0.47~1.00, 평균 0.67, TraceRCA의 0.57~0.85, 평균 0.66 | 실패 사례의 원인 서비스 위치 정확도; 조치 성공 아님, 입력 모달리티 상이 | https://arxiv.org/html/2412.17015v2 |
| UCI SECOM, 2008 | 생산품 1,567개 중 불량 104개; 104/1567=6.64% (계산), 표의 BER 33.5~40.1% | 생산품 불량이지 근본 고장 사건 빈도 아님; 10-fold CV, 원인/군집 ID 없음 | https://archive.ics.uci.edu/dataset/179/secom |
| UCI MetroPT-3, 2023 | 1,516,948 시계열 행, 신호 15개, 회사 제공 Air Leak 보고 4개 | 단일 운행 압축기 자료; 행은 사건이 아니며 다른 원인의 비중 추정 불가 | https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset |

각 수치는 위 등록처나 논문에 해당하는 표본/정의의 수치이다. 특히 공장 고장의 종류별 실제 비중, 대표 ICC, 원인별 물리 조치 성공률, 실시간 레버 예산에 따른 성공률의 외부 일반 범위: not found.

### 4.2 전이 가능성

배포에서 층 비중 p_h가 바뀌어도 조건부 성공률이 유지되면, 균등 시험의 층별 결과를 배포 비중으로 표준화할 수 있다. 이는 다음 조건을 명시한 것이다.

$$E_P[Y^{(m)}|h]=E_Q[Y^{(m)}|h],\qquad p_h>0\Rightarrow q_h>0.$$

더 강한 label shift 가정은 P(x|h)=Q(x|h)와 동일한 진단 정책을 요구한다. Lipton, Wang & Smola (2018), *Detecting and Correcting for Label Shift with Black Box Predictors*, ICML, PMLR 80:3122–3130, https://proceedings.mlr.press/v80/lipton18a.html 는 이런 조건에서 예측기 혼동행렬로 목표 클래스 비중을 추정하는 BBSE를 연구했다. 구체적으로 C_jh=P_Q(pred=j|h), b_j=P_P(pred=j)를 놓으면 b=Cp, 가역성 및 적절한 조건에서 p를 추정할 수 있다. C는 조건부 확률 행렬이고 b,p는 비율 벡터이다. 동시 원인, 감도 변화, 정상 상태 누락, 정책 변경, 비가역 혼동행렬이면 자동 해결책이 아니다. 프로젝트에서는 실제 배포 로그 또는 별도의 대표성 있는 생성판의 원인 기록이 우선이며 BBSE는 보조 실험으로만 권고한다.

물리 해결·경제성까지 포함하는 지표에는 단순 센서 조건부 분포뿐 아니라 고장 강도·지속시간·동시 발생·정비 승인·부품 가용성·비용 조건·조치 효과의 조건부 분포까지 중요하다. 따라서 운전 모드나 공장이 바뀌고 원인별 성능도 바뀐다면 원인만 재가중해서는 안 된다. 시나리오×운전상태×원인×심각도 또는 동시 발생 여부 등의 층을 설계하되, 표본이 너무 작으면 층을 사전 정의하여 합치거나 부분풀링 모형을 별도 가정으로 사용한다. 전이 가정을 검증할 독립 배포 로그의 실제 수치: not found. 근거: https://proceedings.mlr.press/v80/lipton18a.html ; https://doi.org/10.1016/j.compchemeng.2021.107281 .

### 4.3 확립·관행·논쟁 구분

| 항목 | 판정 |
|---|---|
| 알려진 양의 포함확률로 HT 총계 추정 | 확립된 표집론 |
| 배포 비중과 원인별 성공률의 가중합 | 확립된 확률 항등식; 추정의 타당성은 표본과 전이 조건에 의존 |
| 희귀 원인 균등 시험과 매크로 평균 | 실무상 유용한 별도 목적; 배포 전체 정확도와 동일하다는 주장은 일반적으로 성립하지 않음 |
| 군집을 무시한 행별 구간 | 독립성이 없는 경우 부정확; 군집 단위 재표집/분산 권고 |
| 20/30/50 군집 등의 단일 충분조건 | not found; 설계와 희귀층 정보량에 의존 |
| 동일 시드 비교의 분산 개선 | 공통난수는 확립된 기법; 개선이 항상 보장된다는 주장은 조건부 |
| 고장 분류 정확도가 실제 조치 성능을 대표 | not found; 본 연구에서는 별도 종단 지표가 필요 |
| 실제 발생률을 모르는 상태의 임의 가중치 | 배포 추정이라고 부를 수 없음; 가정 시나리오 또는 민감도 분석으로 표기 |

표 전체의 원전: https://doi.org/10.1080/01621459.1952.10483446 ; https://doi.org/10.1016/j.rse.2014.02.015 ; https://kaybrodersen.github.io/publications/Brodersen_2010b_ICPR.pdf ; https://doi.org/10.3368/jhr.50.2.317 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://proceedings.mlr.press/v80/lipton18a.html .

## 5. (d) 공개 검증 자료 및 접근 조건

### 5.1 Tennessee Eastman Process (TEP), Rieth et al.

Cory A. Rieth, Ben D. Amsel, Randy Tran & Maia B. Cook (2017), *Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation*, Harvard Dataverse V1; 관련 발표 *Issues and Advances in Anomaly Detection Evaluation for Joint Human-Automated Systems*, AHFE 2017. 원 등록처 https://doi.org/10.7910/DVN/6C3JR1 .

제공자 데이터는 정상 및 고장 학습/시험용 4개 RData 파일이며 원 등록처의 ZIP은 1.3GB이다. 설명 자료에 따르면 faultNumber(정상 0, 고장 1~20), simulationRun(1~500), sample index와 공정 변수들이 있고 훈련 500점/25시간, 시험 960점/48시간, 3분 간격, 고장 시작은 훈련 1시간/시험 8시간으로 기록된다. 이 세부 구조는 데이터 구현 문서 https://timesead.readthedocs.io/en/latest/autoapi/timesead/data/index.html 및 설명 https://github.com/jonathanwvd/awesome-industrial-datasets/blob/master/markdown/additional_tennessee_eastman_process_simulation_data_for_anomaly_detection_evaluation.md 과 교차 확인했다. 구조대로라면 시험 20×500=10,000 고장 주입 실행, 500 정상 실행(계산)으로, 수백만 시계열 행을 독립 사건으로 세지 않는다. 각 실행의 원인, 시드, 시간으로 층화 검증과 블록 분할을 구축할 수 있다. 원시 파일 전수 확인: not found(본 조사에서 미실행). Harvard 원 등록처 상세 페이지 재열기는 자바스크립트 제한이 있었으므로 데이터 약관/파일 설명은 검색 반환된 등록처 내용을 확인했다.

접근: 공개 다운로드, 기여자가 퍼블릭 도메인에 헌정한 데이터로 명시하며 책임·보증 부인 및 제공자의 보증/지지를 암시하지 말라는 조건을 준수한다. 재사용 전 원 등록처 최신 약관 확인. 원인별 현장 발생률, 복합 고장 대표 분포, 경제적 해결 정답: not found. 출처 https://doi.org/10.7910/DVN/6C3JR1 .

### 5.2 확장 TEP, Reinartz et al.

Christopher Clarc Reinartz, Murat Kulahci & Ole Ravn (2021), *An extended Tennessee Eastman simulation dataset for fault-detection and decision support systems*, Computers & Chemical Engineering 149:107281, https://doi.org/10.1016/j.compchemeng.2021.107281 ; 대학 논문 기록 https://orbit.dtu.dk/en/publications/an-extended-tennessee-eastman-simulation-dataset-for-fault-detect/ .

등록처: https://doi.org/10.11583/DTU.13385936.v1 . 28종 고장과 6개 운전 모드, 고장별 500번의 서로 다른 난수 시드 반복, 전체 실행 100시간/3분 샘플링, 모드 전환·설정값 변경 사례도 포함한다. 등록처의 전체 다운로드 표시는 약 132.96GB, 라이선스 CC0. 논문은 PCA와 Hotelling T²/Q 차트를 사용한 고장 탐지 및 average run length(검출까지의 샘플 수에 대한 평균)를 초기 벤치마크로 제시한다. 시간으로 환산할 때 이 데이터의 일정한 간격 3분/샘플을 곱하되 미검출 처리와 시작 시점 정의를 일치시켜야 한다. 정확한 층별 실행수는 README로 확인할 것. 본 조사에서 데이터 파일과 원시 ARL 표를 내려받아 재현하지 않았고, 출판사 전문 재열기는 403이었다. 동시 고장별 실측 분포/배포 발생률/실제 조치 효과: not found. 이 자료는 운영상태가 다른 보류 모드 평가에 적합한 구조의 사례이며 제조 공장 일반화 자체를 보장하지 않는다. 출처 https://doi.org/10.11583/DTU.13385936.v1 ; https://orbit.dtu.dk/en/publications/an-extended-tennessee-eastman-simulation-dataset-for-fault-detect/ .

### 5.3 RCAEval: 원인별 진단 기록의 구체적 사례

Luan Pham, Hongyu Zhang, Huong Ha, Flora Salim & Xiuzhen Zhang (2025), *RCAEval: A Benchmark for Root Cause Analysis of Microservice Systems with Telemetry Data*, Companion Proceedings of the ACM Web Conference 2025, https://doi.org/10.1145/3701716.3715290 ; 저자 공개 전문 https://arxiv.org/html/2412.17015v2 ; 원 데이터 https://zenodo.org/records/14590730 ; 소프트웨어 버전 1.0.0 https://zenodo.org/records/15117188 ; https://github.com/phamquiluan/RCAEval .

RE1은 시스템마다 5원인×5서비스×5회=125 사례, 3시스템 전체 375. RE2는 시스템마다 6원인×5서비스×3회=90 사례, 총 270. RE3는 90 사례(시스템당 30), 코드 수준 고장 5종. 총 735 실패 사례. 원인, 주입 시점, 실제 서비스 및 원인 지표가 명시되어 있다. 공개 저장소 README에는 사례 인덱스 cases.parquet(전체 735건) 및 원시 telemetry 다운로드 방식이 안내되어 있다. 이 사례 인덱스는 정답이지 모든 알고리즘의 예측 기록 자체는 아니다. 공개 실행 프레임워크는 15개 기준 방법과 결과 보고 기능을 포함한다. 출처 https://zenodo.org/records/14590730 ; https://arxiv.org/html/2412.17015v2 ; https://github.com/phamquiluan/RCAEval .

원 논문 4.2절의 순위 지표를 1부터 k까지의 중복 제거 순위로 표현하면

$$AC@k=\frac{1}{|A|}\sum_{a\in A}\frac{|R_{a,k}\cap G_a|}{\min(k,|G_a|)},\qquad Avg@k=\frac{1}{k}\sum_{j=1}^k AC@j.$$

A는 실패 사례 집합, G_a는 실제 원인 집합, R_a,k는 상위 k개 후보. 분모 |A|는 사례 수, min(k,|G_a|)는 가능한 정답 일치 최대 수, AC는 0~1. 실제 원인이 1개이면 AC@k는 Hit@k와 같다. 여러 원인에서는 전체 정답 recall과 다를 수 있다. 출처 https://arxiv.org/html/2412.17015v2 .

원 논문 표 6의 사례: RE2 Train Ticket, 원인마다 계획상 5서비스×3회=15건, 전체 90건. 공개 논문에 표시된 반올림된 AC@1 수치 두 방법 비교(분모는 실패 사례, 원인별).

| 원인 | 계획 사례 수 | Metric BARO | TraceRCA |
|---|---:|---:|---:|
| CPU | 15 | 0.47 | 0.64 |
| MEM | 15 | 0.93 | 0.63 |
| DISK | 15 | 1.00 | 0.64 |
| SOCKET | 15 | 0.60 | 0.60 |
| DELAY | 15 | 0.47 | 0.85 |
| LOSS | 15 | 0.53 | 0.57 |
| 보고 평균 | 90 (계획) | 0.67 | 0.66 |

출처: https://arxiv.org/html/2412.17015v2 표 6 및 https://zenodo.org/records/14590730 의 RE2 설계. 주의: 표의 일부 값은 15건 분모에 정확히 들어맞지 않으므로 방법별 실제 채점 건수, 제외 건수, 짝별 정오 기록은 집계표만으로 복원할 수 없다. 본 조사에서 원시 보고 파일을 실행해서 확보하지 않았으므로 해당 실제 분모 및 군집 CI는 not found. 이 표는 모달리티가 서로 다른 방법의 사례이므로 같은 정보 예산에서의 우월성을 판정할 수 없다.

표에서 공개된 반올림 수치만 사용하는 산술적 전이 예: 원인별 배포 비중을 (0.05,0.05,0.05,0.05,0.40,0.40)으로 **가정**하면 Metric BARO=0.55, TraceRCA=0.6935로 바뀐다. 균등 원인에서는 두 방법이 비슷한 반면 네트워크 장애가 많은 가상 모집단에서 순위가 뒤집힐 수 있음을 보여준다. 이 계산은 실제 서비스 또는 제조 현장의 발생률 추정이 아니다. 원 수치 출처 https://arxiv.org/html/2412.17015v2 ; 가중치와 산술 결과는 본 보고서의 예제. 이 표와 같은 원인별 기록을 AMS에도 저장하되 사건·군집별 결과를 추가한다.

접근: Zenodo 원 자료는 Open으로 표시되며 ZIP 공개 다운로드(등록처 합계 약 5.2GB). 최신 저장소는 Hugging Face Parquet도 안내한다. 논문은 CC BY 4.0, 다른 등록처의 RCAEval 자료는 MIT로 표시되어 있다(https://figshare.com/articles/dataset/RCAEval_A_Benchmark_for_Root_Cause_Analysis_of_Microservice_Systems/31048672 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0002365036 ). 이 조사에서 Zenodo v2 화면의 라이선스 구체 명칭은 렌더링되지 않아 not found; 실제 사용한 데이터 버전별 권리 확인 필요. 실제 운영 서비스 장애의 자연 발생 비중, 복합 고장의 공장 발생률, 제조 개입의 물리·경제적 정답은 not found.

### 5.4 실제 반도체 생산 SECOM: 불균형에 대한 독립 사례

Michael McCann & Adrian Johnston (2008), *SECOM*, UCI Machine Learning Repository, https://doi.org/10.24432/C54305 ; https://archive.ics.uci.edu/dataset/179/secom .

생산 엔티티 하나마다 측정치와 라인 시험 통과/실패 및 시각이 붙는다. 등록 설명은 1,567개 사례와 591개 특성, 104개 실패를 제시한다. 즉 1,463개 성공/1,567=93.36%이므로 모든 생산품을 통과로 예측해도 그 정확도를 얻으며 실패 재현율은 0이다(계산). 이 경우 균등 정확도는 (0+1)/2=0.50이다. 원 등록처의 40개 특성 선택 및 kernel ridge, 10-fold CV 초기 결과에는 BER 33.5~40.1%, true positive 48.3~59.6%, true negative 71.6~77.5%가 기록되어 있다. ± 수치의 정확한 통계 정의는 등록 설명에서 not found. BER 표의 숫자는 기록된 값 그대로이며 원인 진단 결과가 아니다. 접근: CC BY 4.0, 파일 직접 다운로드. 원인 ID, 사건 군집, 인과관계 확인, 정비 조치 결과: not found. 원문 https://archive.ics.uci.edu/dataset/179/secom .

### 5.5 MetroPT-3: 실제 사건 수와 시계열 행 수를 구별하는 사례

UCI 등록자 자료, *MetroPT-3 Dataset* (2023), https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset . 관련 논문 Davari, Veloso, Ribeiro, Pereira & Gama (2021), *Predictive maintenance based on anomaly detection using deep learning for air production unit in the railway industry*, IEEE DSAA, 링크는 UCI의 Introductory Paper 항목에 포함되어 있다.

2020년 2~8월 운행 중인 열차 압축기 APU의 데이터, 1,516,948행, 신호 15개. 등록처는 회사의 공기 누설(Air Leak) 사건 4개에 대한 시작·종료시각을 제시한다. 보고 번호 중복과 일부 정비 날짜 불일치도 원 표에 나타나므로 기계적으로 정답을 확정하기 전에 확인할 필요가 있다. 원인별 라벨이 붙은 전수 사건 기록은 아니며 자료 자체는 unlabeled로 설명된다. 첫 달 학습/나머지 시험을 제안한다. CC BY 4.0으로 공개. 행 수가 큰 반면 서로 다른 고장 원인 또는 독립적인 고장 사건 수는 적다는 점을 검증하는 예이다. 보고된 4건을 4개의 완전히 독립인 군집으로 간주하는 것도 자동으로 정당화되지 않는다. 다른 원인의 발생 분모, 모든 누설의 완전성, 조치의 비교군: not found. 출처 https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset .

### 5.6 공개 자료를 통해 검증할 수 있는 범위

| 자료 | 관측된 모집단/분모 | 사용 권고 | 검증 불가 |
|---|---|---|---|
| Rieth TEP | 고장 종류별 시뮬레이션 반복 | 같은 시계열의 블록 분할, 고장별 채점, 재가중 모의실험 | 실제 공장 발생률·조치 해결 |
| Reinartz TEP | 고장/모드/강도 반복 | 모드 보류 및 조건부 성능 전이 | 실제 복합 발생 비중·경제성 |
| RCAEval | 주입 실패 사례, 원인별 성능표 | 사례별 순위 평가, 다른 원인 비중으로 표준화 | 완전한 실제 현장 발생률·제조 해결 |
| SECOM | 실제 생산품 시험 결과 | 불균형·정상/불량 분모 | 근본 원인 정답·사건률 |
| MetroPT-3 | 실제 시계열과 제한된 고장 보고 | 사건 단위 평가·시간 보류 | 다원인 대표성·조치 대조 |

출처: https://doi.org/10.7910/DVN/6C3JR1 ; https://doi.org/10.11583/DTU.13385936.v1 ; https://zenodo.org/records/14590730 ; https://archive.ics.uci.edu/dataset/179/secom ; https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset . 결론: 공개 벤치마크는 평가 설계와 지표 구현의 외부 검증 자료이지 AMS의 실제 배포 성능을 직접 증명하는 자료는 아니다.

## 6. (e) 재현 가능한 기준/후보 비교와 보류 검증

### 6.1 사전 설계

다음은 **합성 평가 기록으로 만든 계산 검증**이다. 논문에서 가져온 성능이 아니며 AMS가 실제로 달성한 결과도 아니다. 기초 통계의 근거: HT https://doi.org/10.1080/01621459.1952.10483446 ; 층화 정확도 https://doi.org/10.1016/j.rse.2014.02.015 ; 짝비교 https://doi.org/10.1287/mnsc.38.6.884 ; 군집 CI https://doi.org/10.3368/jhr.50.2.317 .

고장 두 층 A(흔함), B(희귀)를 가정한다. 목표 배포 p_A=0.9, p_B=0.1은 가정이다. 원인 균등 시험 D는 12개의 독립 실행 군집, 군집당 A 5건/B 5건으로 총 120건(층별 60). 기준 정책 m=0과 후보 m=1은 같은 사건을 평가한다. 별도의 보류판 H는 12개의 독립 군집(다른 시드·시나리오), 군집당 A 9건/B 1건으로 총 120건(층별 108/12). H는 무작위 현장 자료가 아니라 목표 비중을 고정 할당한 독립 합성 검증판이다. 두 팔에 대해 성공은 1.4절 Y_strict 같은 사전 고정된 이항 지표라고 가정한다.

균등 시험 가중치 p_h/q_h는 A=1.8, B=0.2. H에서는 q=p이므로 가중치=1. G=12는 예시이며 작은 군집 수에 해당할 수 있다. 이 예에서는 군집별 원인 할당이 일정하므로 각 군집의 가중 성공률을 먼저 계산한 뒤 군집을 동일 비중으로 평균해도 사건 발생률 가중 정확도와 일치한다. 일반적으로 군집별 사건 수가 다르면 두 값은 다르므로 3.1절 비율식을 사용한다.

### 6.2 재현 입력 데이터

각 셀은 그 군집 내 정답 사건 건수이다. D와 H의 같은 행번호는 서로 짝이 아니며, D 내부의 두 정책과 H 내부의 두 정책만 같은 사건 짝이다. 아래 표는 실제 개별 이항 벡터 대신 그 짝별 군집 합계를 보관한다. 해당 합계만으로 이 예의 군집차이와 CI 계산이 가능하지만, 사건별 전이표·McNemar 검정·원인간 세부 의존성 추정은 불가능하다.

| 군집 | D 기준 A/5 | D 후보 A/5 | D 기준 B/5 | D 후보 B/5 | H 기준 A/9 | H 후보 A/9 | H 기준 B/1 | H 후보 B/1 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 4 | 1 | 3 | 8 | 7 | 0 | 1 |
| 2 | 5 | 4 | 2 | 4 | 7 | 6 | 1 | 1 |
| 3 | 4 | 3 | 1 | 4 | 8 | 7 | 0 | 1 |
| 4 | 3 | 3 | 2 | 3 | 7 | 6 | 0 | 1 |
| 5 | 5 | 4 | 1 | 4 | 9 | 7 | 0 | 1 |
| 6 | 4 | 3 | 2 | 3 | 7 | 7 | 1 | 1 |
| 7 | 4 | 4 | 2 | 4 | 8 | 7 | 0 | 0 |
| 8 | 5 | 4 | 1 | 3 | 6 | 6 | 0 | 1 |
| 9 | 3 | 3 | 2 | 4 | 8 | 7 | 1 | 1 |
| 10 | 4 | 3 | 1 | 3 | 7 | 6 | 0 | 1 |
| 11 | 5 | 4 | 2 | 4 | 8 | 8 | 0 | 1 |
| 12 | 4 | 3 | 1 | 3 | 7 | 6 | 1 | 1 |
| 합계 | 50 | 42 | 18 | 42 | 90 | 80 | 4 | 11 |

원인별 D 기준 A=50/60=83.33%, B=18/60=30.00%; 후보 A=42/60=70.00%, B=42/60=70.00%. 따라서 후보는 드문 B에서 +40.00%p, 흔한 A에서 -13.33%p. H 기준 A=90/108=83.33%, B=4/12=33.33%; H 후보 A=80/108=74.07%, B=11/12=91.67%.

### 6.3 실제 계산 결과

$$Z_g^{(m)}(p)=p_A\,c_{gA}^{(m)}/n_{gA}+p_B\,c_{gB}^{(m)}/n_{gB},\quad D_g(p)=Z_g^{(1)}-Z_g^{(0)}.$$

$$\widehat\Delta=\overline D,\quad SE(\widehat\Delta)=s_D/\sqrt{G},\quad s_D^2=\sum_g(D_g-\overline D)^2/(G-1).$$

G=12, 양측 95% t 분위수 t_(11,0.975)≈2.201. 각 행의 CI는 두 정책의 짝차이를 계산한 뒤 군집 사이 변이를 사용했다. 수치는 위 합성 입력으로 Python/NumPy/SciPy를 사용해 직접 계산하였다. 출처는 6.2절 재현 입력 및 다음 코드이며 외부 실측값이 아니다. 군집 단위 계산 근거 https://doi.org/10.3368/jhr.50.2.317 .

| 평가 | 기준 성공률 | 후보 성공률 | 개선량 (%p) | 짝차이 SE (%p) | 군집 95% CI (%p) |
|---|---:|---:|---:|---:|---:|
| D 원인 균등 | 56.67% | 70.00% | +13.33 | 1.88 | [9.19, 17.47] |
| D 배포 90:10 가중 | 78.00% | 70.00% | -8.00 | 2.47 | [-13.45, -2.55] |
| H 원인 균등 | 58.33% | 82.87% | +24.54 | 7.44 | [8.16, 40.92] |
| H 배포 90:10 가중 | 78.33% | 75.83% | -2.50 | 2.18 | [-7.29, 2.29] |

D 배포 가중 기준의 군집 95% CI [69.93%,86.07%], 후보 [63.77%,76.23%]. H 배포 가중 기준 [73.03%,83.64%], 후보 [71.59%,80.08%]. 정책 차이의 CI는 이 두 개의 개별 CI를 빼서 구하지 않고 짝차이로 계산한다. H에서 악화 방향은 같지만 CI가 0을 포함하므로 통계적으로 확정된 악화 또는 개선으로 판정하지 않는다. D와 H는 데이터 생성 조건이 다를 수 있는 모의판이다. D의 배포 가중 점수가 H의 모집단 값을 그대로 맞춘다고 주장하지 않는다.

민감도: D의 원인 A 비중 p에 대한 후보 개선은 Delta(p)=-(0.133333...)p+0.4(1-p)=0.4-(0.533333...)p. 경계 p=0.75에서 방향이 바뀐다. A가 배포 고장의 75%보다 많으면 점추정상 후보가 악화된다. 이는 의사결정이 원인 비중에 얼마나 민감한지 보여주는 계산이며 실제 p는 not found.

### 6.4 실행 가능한 Python 예제

입력 행은 [기준 A, 후보 A, 기준 B, 후보 B]이다. numpy와 scipy가 필요하다. 행번호 전체가 하나의 독립 군집으로 취급된다. 다음 코드는 위 표의 수치와 일치하는 계산을 재현한다.

~~~python
import numpy as np
from scipy.stats import t

D = np.array([
    [4,4,1,3],[5,4,2,4],[4,3,1,4],[3,3,2,3],
    [5,4,1,4],[4,3,2,3],[4,4,2,4],[5,4,1,3],
    [3,3,2,4],[4,3,1,3],[5,4,2,4],[4,3,1,3]
])
H = np.array([
    [8,7,0,1],[7,6,1,1],[8,7,0,1],[7,6,0,1],
    [9,7,0,1],[7,7,1,1],[8,7,0,0],[6,6,0,1],
    [8,7,1,1],[7,6,0,1],[8,8,0,1],[7,6,1,1]
])

def interval(x):
    g = len(x)
    se = x.std(ddof=1) / np.sqrt(g)
    half = t.ppf(.975, g-1) * se
    return np.array([x.mean(), se, x.mean()-half, x.mean()+half])

def evaluate(a, n_a, n_b, p):
    r = a / np.array([n_a,n_a,n_b,n_b])
    b = r[:,[0,2]] @ p
    c = r[:,[1,3]] @ p
    return 100*np.stack([interval(b),interval(c),interval(c-b)])

for name, a, n_a, n_b in [('D',D,5,5),('H',H,9,1)]:
    for p in [np.array([.5,.5]), np.array([.9,.1])]:
        result = evaluate(a,n_a,n_b,p)
        print(name,p,'rows: baseline,new,paired difference')
        print(np.round(result,2))  # columns: estimate, SE, low, high

# 별도 민감도: 독립 실행을 통째로 복원추출하는 percentile bootstrap.
# 작은 군집에서는 이 구간도 보장되지 않으며, 본문 수치는 위 t 구간이다.
def cluster_boot(a,n_a,n_b,p,B=10000,seed=101):
    rng = np.random.default_rng(seed)
    r = a/np.array([n_a,n_a,n_b,n_b])
    d = (r[:,[1,3]]-r[:,[0,2]]) @ p
    idx = rng.integers(0,len(d),size=(B,len(d)))
    return np.quantile(100*d[idx].mean(axis=1),[.025,.975])
~~~

부트스트랩 코드는 대안으로 제공하며 본문 표에는 실제 계산한 t 구간만 수록했다. 이 코드가 일반적인 불균등 군집/복합 표집의 대체 구현은 아니다. 그때는 원인별 정규화·PSU 가중·공분산을 다시 계산한다.

### 6.5 무효화 조건과 판정 계약

두 가지 주장을 분리해 반증한다.

| 주장 | 반증/기각 또는 보류 조건 |
|---|---|
| 후보가 배포 종단 성능을 개선한다 | 사전 정의한 최소 개선량 delta_min에 대해 짝차이 CI 하한이 delta_min을 넘지 않으면 채택 보류; 구간 상한이 0 미만이면 악화 근거 |
| 원인 균등 시험을 배포 비중으로 재가중하면 배포 성능을 추정할 수 있다 | 독립 보류판의 동일 비중으로 직접 추정한 성능 및 개선량이 가중 예측과 사전 허용 오차를 넘어 체계적으로 다르면 층내 전이 가정을 재검토 |
| 계산 절차가 확률표집을 제대로 보정한다 | 고정된 알려진 모집단의 반복 확률표집에서 HT 평균이 설계 기대값과 맞지 않거나 nominal CI의 반복 포함률이 설계 목표에 못 미치면 구현/분산 방법 무효 |
| 군집 CI가 적절하다 | 반복 모의 검증의 포함률이 목표보다 낮거나 한 군집 제외 시 결론이 반복적으로 바뀌면 현 설계의 확증 사용 보류 |
| 경제성 및 안전성이 보존된다 | 사전 지정한 비용·오조치·위반 조건을 충족하지 않으면 진단 정확도가 높아도 채택하지 않음 |

제안: 프로젝트의 판정 계약에서 delta_min(비율 또는 %p), 허용 추정 오차 epsilon_transfer, 오경보 상한, 경제·안전 비열등 한계, 주요 비교 계열 및 신뢰수준을 실험 전에 결정한다. 수치 기준에 대한 프로젝트의 실제 승인: not found. 방법을 검증할 때는 동일한 목표 p를 적용한 D 예측과 H 직접 추정의 차이 자체를 공동 CI 또는 독립 로그의 경우 독립 분산의 합으로 검정/동등성 평가해야 한다. 단순히 두 CI가 겹친다는 이유로 전이가 증명되지는 않는다. 위 예제에서는 H의 배포 가중 개선 CI가 0을 포함하므로 후보 채택 증거 부족이며, 이것만으로 재가중 이론이 틀렸다고 결론낼 수는 없다. 근거: https://proceedings.mlr.press/v80/lipton18a.html ; https://doi.org/10.3368/jhr.50.2.317 ; https://doi.org/10.1287/mnsc.38.6.884 .

구체적인 검증 순서 권고:

1. 배포 시뮬레이터 생성 규칙을 동결하고 비선별 로그를 얻는다. 가능한 경우 실제 공장 로그를 별도 모집단으로 정의한다. 전체 원인/복합 원인 수 및 노출량을 계산한다.
2. 알려진 모집단으로부터 희귀 원인을 과대표집한다. 선택 확률·공통 부모·시드 역할·이벤트 중복을 기록한다.
3. 기준과 후보를 같은 입력 및 결정 계약으로 돌리고 미탐지/타임아웃을 포함한 전체 분모를 채점한다.
4. 원인별 성능, macro, deployment-weighted, 최저층, 정상 오경보, 비용/해결 지표를 산출한다.
5. 모든 팔을 보존한 군집 추론, 원인 비중 민감도, 군집 하나씩 제거 분석을 수행한다.
6. 다른 시드 및 최소 하나의 사전 지정 보류판에서 동결된 비교를 반복한다. 새 모드 전이가 핵심이라면 새 모드 전체를 보류한다.
7. 알려진 합성 모집단 반복 표집의 추정 편향 및 interval coverage를 검증한다. 공개 자료에서 원인별 데이터/평가 구조를 시험하고, 현장 배포 성능의 증거는 자체 자료에서 별도로 확보한다.

근거: https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx ; https://doi.org/10.1111/ecog.02881 ; https://doi.org/10.1080/01621459.1952.10483446 .

## 7. 프로젝트 적용: 연구 지식베이스에 저장할 평가 계약

### 7.1 기존 내부 수치에 대한 해석

첨부 01-FACTORY-SIM-BRIEF.md의 잠정 수치: 62개의 핀, 81개의 채점 가능 사건, 탐지 59/65, 장비 14/71(복수 응답 허용 시 42/71), 원인 8/71, 연결 레버 7/71, 실제 해결 0/81. 원인별 목표 실험 20건, 물리 평가 60회에서 설비 6건·소모품 5건·사람 4건·사건 3건·차량 2건. 이 수치는 프로젝트가 제공한 내부 잠정 자료로 공개 URL: not found.

이로부터 각 지표의 분모가 서로 다르다는 점은 확인할 수 있으나, 특정 81건의 종단 탐지→장비→원인→레버→해결 조건부 funnel을 복원할 수 없다. 62핀을 62독립 군집으로 해석할 근거도 없다. 20건 목표 실험이 원인 균등 표본이라고 하거나 그 원인 비율을 배포 비율로 쓰는 것은 금지한다. 60회 물리 평가를 60개의 독립 고장으로 해석하지 않는다. 자료에서 알려지지 않은 실제 배포 p_h, pi_i, 핀과 시드 사이 관계, 사건별 짝 결과, 동시 발생 매트릭스, 제외 규칙: not found. 따라서 현 단계에서 AMS의 발생률 가중 정확도 또는 개선의 CI를 발표하지 말고 먼저 원장 재구성 및 대표성 검증을 실시한다. 통계적 근거 https://doi.org/10.1080/01621459.1952.10483446 ; https://doi.org/10.3368/jhr.50.2.317 .

### 7.2 최소 데이터 계약(제안)

| 테이블 | 필수 컬럼(예시) | 의미 |
|---|---|---|
| population_frame | population_id, window_start/end, scenario_id, operating_state, event_id, cause_set, primary_cause, onset/end, severity, exposure | 배포 대상 및 층별 분모 |
| inclusion | event_id, run_id, pin_ids, sampling_stratum, selection_path, pi_run, pi_pin_cond, pi_event_cond, pi_final, design_version | 표집확률 및 중첩 경로 |
| decision | policy_version, baseline_hash, seed_pair_id, parent_state_id, run_id, pin_id, decision_time, available_info_hash, time_budget, prediction_rank, proposed_lever, elapsed_seconds | 결정 당시 입력·출력·예산 |
| evaluation | event_id, arm_id, eligible, exclusion_reason, detection, equipment, cause, lever, physical_clear, economic_pass, strict_success, outcome_success, censoring, label_version | 동일 분모의 평가 기록 |
| study_claim | claim_id, target_population_id, estimand, stratum_weights, weight_source, independent_unit, cluster_ids, split_version, comparator_version, n_events, n_pins, n_clusters, estimate, delta, interval, interval_method, multiplicity_family, uncertainty_scope | 지식베이스에 승격할 주장 |

행 키는 적어도 (population_id,event_id,arm_id) 또는 평가 기회까지 포함한 고유 조합이어야 한다. 표집과 판정이 다른 레벨이면 별도 테이블로 관리한다. 기준판 공유는 baseline_hash와 seed_pair_id로 추적한다. 하위 센서 시간 틱은 관측 근거이지 독립적인 사건 ID가 아니다. 실제 p_h와 pi_i는 별도 필드로 관리한다. 군집 가중치와 원인 발생률의 근거/버전을 고정한다. 출처에 기반한 설계 권고: https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx ; https://arxiv.org/html/2412.17015v2 ; https://doi.org/10.1287/mnsc.38.6.884 .

### 7.3 보고 문구의 유형

- 스트레스 시험: “정의된 원인 할당량의 목표 시험에서 원인별 성공률/균등 평균이 X였다.” 임의 표집이라면 선택된 사례에만 조건부라고 표시.
- 배포 추정: “모집단 P의 기간 및 상태를 기준으로 층별 발생 비중 p를 고정하고, 확률표집/전이 가정하에서 발생률 가중 종단 성공률과 기준 대비 짝차이를 추정했다. 독립 PSU는 G개, 사건은 N개, CI는 해당 군집 설계를 사용했다.”
- 실제 배포 주장: “실제 운영 로그 또는 적격 대표 표본에 대해 독립 검증을 실시했다.” 자료가 없으면 not found.
- 개선 채택: “사전에 정한 판정 계약의 주요 개선 하한과 경제·안전 가드레일 및 보류 시험을 모두 통과했다.” 미충족이면 보류 또는 기각.

지식베이스에 '개선 X%'를 단독 저장하지 않는다. 반드시 목적, 가중치 출처, 표집틀, 독립 단위, 비교 기준, 점추정, 구간과 구간의 조건부 범위를 함께 저장한다. 권고 근거: https://wwwn.cdc.gov/nchs/nhanes/QualityAnalysesGuidelines.aspx ; https://doi.org/10.1016/j.rse.2014.02.015 ; https://doi.org/10.3368/jhr.50.2.317 .

## 8. 한계 및 미확인 사항

본 조사는 일반 검색을 통한 표집론·시뮬레이션·진단 벤치마크 교차 조사이다. 모든 원전의 완전한 전문에 접근한 것은 아니다. HT 원문은 공개 사본의 텍스트를 확인했으나 일부 PDF 페이지 이미지 열기가 실패했고, Harvard Dataverse와 DTU 원 등록처 직접 열기 일부에 접근 제한이 있었다. CDC 지침, 저자 공개 RCAEval 전문과 표, 대학 논문 메타데이터 및 UCI 등록처 등 실제로 반환된 내용을 확인했다. 공개 원자료 전수 분석·AMS 재실행은 수행하지 않았다. 원시 예측 데이터로 계산한 독립적인 공개 배포 가중 효과 및 군집 구간: not found. 6절의 계산은 명시된 합성 기준 및 보류 입력에 대한 재현 가능한 산술·추론 예이며 외부 검증 결과는 아니다. 추정에 필요한 실제 원인 비중, 포함확률, 독립 군집 수 및 표본 크기, 사전 판정 허용 오차는 본 보고서가 정하지 않았다. 부득이한 선택: 고장 한 건당 성공을 주 estimand로 제안하고 정상 감시와 경제성은 별도 지표로 유지했으며, 예시 가중치는 90:10, 각 시험 12군집으로 임의 구성하였다. 실제 채택 판단에는 이 값을 사용하지 않는다.

## 9. 최종 권고 — 근거 URL 대응표

| ID | 채택 권고 | 근거 수준 및 적용 조건 | 근거 URL |
|---|---|---|---|
| E101-R01 | 고장 사건·정상 기회·노출량 및 모집단 기간을 명시하고 핀과 사건을 분리 | 범위 기반 평가와 확률표집에 근거; 구체 단위는 프로젝트 정의 | https://proceedings.neurips.cc/paper/2018/file/8f468c873a32bb0619eaeb2050ba45d1-Paper.pdf ; https://doi.org/10.1080/01621459.1952.10483446 |
| E101-R02 | 원인 균등 평균과 배포 발생률 가중 평균을 동시에 저장 | 층화 평균은 확립; 전이 가정은 검증 필요 | https://kaybrodersen.github.io/publications/Brodersen_2010b_ICPR.pdf ; https://doi.org/10.1016/j.rse.2014.02.015 ; https://proceedings.mlr.press/v80/lipton18a.html |
| E101-R03 | 양의 포함확률을 기록하고 HT 또는 정규화 비율을 설계대로 적용 | HT 확립; 비율 추정은 일반적으로 정확 불편 아님 | https://doi.org/10.1080/01621459.1952.10483446 ; https://online.stat.psu.edu/stat506/Lesson03 ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx |
| E101-R04 | 동시 고장·중첩 표집틀의 고유 사건과 합집합 포함확률을 관리 | 다중 표집틀 확립; 사건 정의는 프로젝트 계약 | https://www150.statcan.gc.ca/n1/pub/12-001-x/2021002/article/00008/03-eng.htm ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx |
| E101-R05 | 기준과 후보를 짝지어 비교하고 공유 기준판의 의존성을 유지 | 공통난수 분산 공식 확립; 실제 분산 감소 조건부 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1080/01621459.1955.10501294 |
| E101-R06 | 독립 실행 PSU 단위 CI 및 설계 맞춤 재표집 | 군집 추론 확립; 작은 G 및 특수 설계에서 성능은 조건부 | https://doi.org/10.3368/jhr.50.2.317 ; https://doi.org/10.1111/j.1467-9868.2007.00593.x ; https://doi.org/10.1080/01621459.1988.10478591 ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx |
| E101-R07 | 군집 수·유효표본·희귀층 정보량과 민감도 보고 | CDC 지침 및 작은 군집 연구; 보편 최소 시드 수 not found | https://wwwn.cdc.gov/nchs/nhanes/tutorials/reliabilityofestimates.aspx ; https://doi.org/10.1080/07350015.2016.1247004 ; https://escholarship.org/uc/item/1jq5d0pq |
| E101-R08 | 결정 정보 차단, 시드/상태/판 단위 보류 | 구조적 의존성 블록 검증 권고 | https://doi.org/10.1111/ecog.02881 ; https://arxiv.org/html/2412.17015v2 |
| E101-R09 | 공개 TEP로 층별 반복·운전 모드 보류 구현을 검증 | 직접 관련 공정 시뮬레이션 자료; 배포 비중 증거 아님 | https://doi.org/10.7910/DVN/6C3JR1 ; https://doi.org/10.11583/DTU.13385936.v1 ; https://doi.org/10.1016/j.compchemeng.2021.107281 |
| E101-R10 | RCAEval 사례 ID/순위 지표/원인별 표를 진단 평가 구조의 참고로 사용 | 공개 주입 벤치마크; 산업 조치 효용 일반화 불가 | https://doi.org/10.1145/3701716.3715290 ; https://arxiv.org/html/2412.17015v2 ; https://zenodo.org/records/14590730 ; https://github.com/phamquiluan/RCAEval |
| E101-R11 | SECOM·MetroPT로 실제 불균형 및 사건과 행 수의 차이를 교육/검증 | 실제 생산 및 운행 자료; 원인별 대표 발생률 not found | https://archive.ics.uci.edu/dataset/179/secom ; https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset |
| E101-R12 | 전이 실패, 표집 누락, 비교 계열 및 무효화 조건을 사전 정의 | 확립된 통계 원리를 적용하는 프로젝트 제안; 최적 허용 한계 not found | https://proceedings.mlr.press/v80/lipton18a.html ; https://doi.org/10.1080/01621459.1955.10501294 ; https://doi.org/10.3368/jhr.50.2.317 ; https://wwwn.cdc.gov/nchs/nhanes/QualityAnalysesGuidelines.aspx |
