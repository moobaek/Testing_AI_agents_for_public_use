---
id: D104-webgpt-adjacent
question_id: D104
domain: development-management
source: webgpt-adjacent
title: 호출 경로가 누락된 개발 도구의 사용률 추정
origin: platform_all/factory_automation_mvp_web/claude/vcca-root-diagnosis-discovery-apply-2-20261110.md — 직접 파일을 읽는 경로가 중계 기록에 집계되지 않음
---
# D104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D104 — 관측되지 않는 접근 경로에서 도구 사용을 추정하고 퇴역·유지를 결정하는 방법: 이웃 분야 및 2021–2026년 동향

조사 기준일: 2026-11-29. 본 보고서는 일반 조사본의 보완 문서이다. 기존 조사본은 GitHub master의 research-loop/results/D104/webgpt.md (blob SHA deba1c5161c70bcdc4a5d44ffa7d2e9d00908939)로 읽었다. 기존 보고서가 다룬 HT, MCAR/MAR/MNAR, 고전적 포획-재포획, 개발자 IDE 로그, Debian popcon, OpenTelemetry, ABB 시연 사례 및 이항 검출 실험을 반복하지 않는다. 대신 소매·예비품·의료·인구통계·온라인 정책 학습·업무 프로세스 마이닝의 최근 연구를 조사한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D104/webgpt.md

## 0. 요약 — 이웃 분야에서 가져올 여섯 가지

1. **관측 채널은 수요 자체가 아니라 수요에 대한 관측 장치이다.** 재고 부족으로 판매가 없을 때 이를 수요가 없다고 해석하는 오류와, 도구가 이용 불가하거나 기록이 잘려 사용 로그가 없을 때 이를 미사용이라고 해석하는 오류가 구조적으로 유사하다. 적극적 탐색으로 검열을 줄이는 재고 연구를 참고하여, 낮은 빈도·불확실한 도구에 감사 예산을 집중할 것을 제안한다. https://doi.org/10.1111/poms.13326 ; https://doi.org/10.1002/nav.22211
2. **통계적 적합도와 식별 가정을 별도 증거로 심사한다.** 최근 다중시스템 추정 연구는 같은 관측 데이터 적합도로 전혀 다른 미관측 모집단을 추정할 수 있음을 강조한다. ML의 복잡도를 늘리는 것만으로 비가시 경로는 해결되지 않는다. https://doi.org/10.1093/biomtc/ujad028
3. **사용량의 상한과 대체 정책의 손실 상한은 다르다.** 광고 추천 분야의 off-policy evaluation(OPE)은 기존 선택 정책에서 수집한 로그로 새로운 정책의 결과를 평가하는 문제를 다룬다. 기록을 보정하는 데 그치지 말고, 안전한 대체/비활성화 실험의 별도 장부를 둔다. https://proceedings.mlr.press/v139/karampatziakis21a.html ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/9379ea6ba7a61a402c7750833848b99f-Abstract-Conference.html
4. **매주 반복 판정한다면 순차 오류 예산을 적용한다.** 한번 계산한 95% 구간을 계속 새로 계산하여 임계값을 넘을 때 폐기하는 방식과, 시간 전체를 대상으로 오류를 통제하는 방식은 다르다. https://doi.org/10.1214/20-AOS1991
5. **실제 행동과 디지털 흔적의 대응을 외부 자료로 검증할 수 있다.** 2024년 Solve4X에는 수작업 영상 주석, 자산관리 시스템 이벤트, 브라우저 작업 기록, 센서 등 서로 다른 관측원이 있다. 2024년 WONDERBREAD에는 영상·행동 기록·절차서가 있다. 다만 실제 에이전트 프로젝트의 무관측 경로 및 도구 퇴역 후 결과를 모두 갖춘 자료는 not found. https://doi.org/10.1016/j.dib.2024.110716 ; https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ ; https://arxiv.org/abs/2406.13264
6. **결정 재구성은 클릭의 재현이 아니라 증거와 정책의 재현이다.** 업무 프로세스의 불확실한 이벤트에 대해 가능한 실행 이력의 적합성 범위를 분석하는 연구와 객체 중심 로그의 관계 오류 연구가 있다. 모델이 생성한 누락 이벤트를 실제 근거로 승격하지 말아야 한다. https://doi.org/10.1016/j.is.2021.101810 ; https://doi.org/10.1016/j.is.2026.102766

**결론:** 도구를 무조건 유지하는 대신 '검열 정보 보존 → 범위 계산 → 안전한 추가 관측 → 대체 효과 검증 → 가역적 승인' 순서로 바꾼다. 이번 보고서에서 설계한 합성 홀드아웃에서는 상한 기반 규칙의 잘못된 퇴역이 0건이었지만 강한 누락 조건에서 6개 중 4개를 보류한다. 이는 안전장치의 비용과 한계가 드러나는 계산 예시일 뿐 실제 프로젝트의 성능 검증이 아니다. 자동 퇴역 허용 기준, 실제 도구별 계측 확률 및 손실의 실측 수치는 not found.

## 1. (a) 운영 정의 — 산업별 관측 문제와 의사결정 시점

### 1.1 동일해 보이는 세 가지 질문의 분리

기존 보고서의 workflow_id × tool_id × version × capability 단위는 유지한다. 이 보고서에서는 다음의 세 가지를 별도 추정 대상으로 추가한다. 이는 D104 설계 정의이며 특정 논문의 표준 스키마라고 주장하지 않는다.

| 대상 | 정의와 분모 | 실제로 필요한 참값 | 의사결정 때 아는 정보 |
|---|---|---|---|
| 실현 사용률 | 적격 노출 작업 중 해당 기능을 1회 이상 수행한 작업의 비율 | 기능 실행의 독립 확인 | 작업 등록·권한·기능 버전·채널 상태·표본 정책 |
| 잠재 수요율 | 도구가 제공되었을 반사실 조건에서 사용을 원하거나 사용할 작업 비율 | 이용 가능성 변화 또는 독립 요구 관측 | 요청, 실패, 대체 행동, 가용성; 잠재 행동 그 자체는 미관측 |
| 퇴역 효과 | 동일한 목표의 작업에 도구 유지/대체 정책을 적용할 때 비용·완료·검증의 차이 | 무작위 또는 조건이 충족된 정책 실험 결과 | 당시의 후보 도구, 위험·의존성, 관측 근거, 실험 배정확률 |

수요와 실현 판매가 달라지는 재고 연구가 첫 두 대상을 구분할 근거이며, 추천 정책 평가 연구가 세 번째 대상의 근거이다. https://doi.org/10.1111/poms.13326 ; https://doi.org/10.1609/aaai.v37i8.26113

$$
\theta_j^{use}=\frac{\sum_i E_{ij}X_{ij}}{N_j},\quad N_j=\sum_i E_{ij},\qquad
\theta_j^{offer}=\frac{1}{N_j^*}\sum_{i\in \mathcal E^*_j}X_{ij}(A=1).
$$

$i$는 고유 작업, $j$는 도구·버전·기능, $E_{ij}$는 실제 제공 환경에서 적격인 작업인지(0/1), $X_{ij}$는 실제 사용(0/1), $A=1$은 도구가 이용 가능한 상태, $X_{ij}(A=1)$은 잠재적 사용, $\mathcal E^*_j$는 사전 규정된 업무상 적격 작업의 모집단, $N_j^*=|\mathcal E^*_j|$는 그 크기(작업 건수)이다. 첫 식은 과거 실현된 사용률, 둘째 식은 제공될 경우의 사용률(반사실)이다. 두 비율 모두 무차원이며 분모 0은 not found. 접근할 수 없었던 작업을 실현 노출 분모에 억지로 추가하지 말고, 두 번째 모집단에는 기록한다. 자동 실행, 단순 화면 표시, 명령 재시도, 실제 기능 성공의 의미를 각각 고정한다. 이 수식은 재고 검열 및 정책 평가 문제를 D104에 대응한 것이다.

### 1.2 이웃 분야에서의 관측·결정 대응

| 분야 | 관측 단위와 관측되지 않는 것 | 결정 | D104 이전 가능 / 불가 |
|---|---|---|---|
| 소매·공급망 | SKU×점포×시간의 판매와 재고; 품절 때 잃은 수요 | 주문량, 재고 보충 | 도구 가용성·요청 거절·관측 제한을 따로 저장; 판매량이나 상품 품절률을 도구 사용률로 대입 불가. https://arxiv.org/abs/2505.16319 |
| 예비품 | 부품×기간의 간헐 수요; 무수요와 노후화 | 비축, 유지, 재고 폐기 | 적격 작업의 노출과 희귀 고손실 상황 분리; 달력 기간만으로 필수 복구 도구를 폐기 불가. https://doi.org/10.1080/00207543.2023.2199435 |
| 의료정보 | 환자 진료 건, 의료진 관찰 세션, 감사 이벤트; 화면 밖 활동과 시간 경계 | 사용 지표 검증, 지원 도구 효과 | 관찰과 로그의 교차 검증, 활동 지속시간/호출 구분; 임상 세션 정확도를 에이전트에 이전 불가. https://doi.org/10.2196/38385 ; https://doi.org/10.1055/a-2698-0841 |
| 인구통계/역학 | 여러 불완전 명단의 고유 대상; 어느 명단에도 없는 대상 | 규모 추정, 정책 근거 | 중복 연결 및 검출 가정의 별도 심사; 같은 서버의 두 출력이 독립 명단이라고 가정 불가. https://doi.org/10.1093/biomtc/ujad028 ; https://doi.org/10.1080/01621459.2023.2187814 |
| 온라인 추천·경제 | 노출/선택/보상 삼중항; 미선택 대안의 결과 | 대체 정책의 배포 | 배정확률과 별도 결과 계측, 순차 안전 관문; 장기 연쇄 소프트웨어 변경을 독립 단일 클릭으로 취급 불가. https://proceedings.mlr.press/v139/karampatziakis21a.html ; https://doi.org/10.1609/aaai.v37i8.26113 |
| 업무 프로세스 | 작업 단계, 물체, 활동과 시간; 누락 또는 모호한 연결 | 적합성 확인·업무 개선 | 사건과 객체 연결을 별도 검증; 가능한 이력을 실제 발생한 기록으로 확정 불가. https://doi.org/10.1016/j.is.2021.101810 ; https://doi.org/10.1016/j.is.2026.102766 |

결정 시각 $t_0$에서 사용 가능한 정보 집합 $\mathcal F_{t_0}$는 그 시점까지 도착한 이벤트, 작업 노출 목록, 제공/권한 상태, 샘플러와 보존 규칙의 버전, 관측 가용 구간, 독립 감사 결과, 과거 실험 배정 및 성과, 의존성 목록과 손실 계약이다. 미래의 테스트 결과는 검증에는 사용할 수 있지만 과거 결정의 복원 입력에는 사용할 수 없다. 정책·시간·스키마 변경 시 $\mathcal F_{t_0}$를 새로 동결한다. 순차 정책 검증의 배경: Howard 등(2021) https://doi.org/10.1214/20-AOS1991 ; Karampatziakis 등(2021) https://proceedings.mlr.press/v139/karampatziakis21a.html .

## 2. (b) 방법론 — 고전 보정을 넘어서는 최근 전개

### 2.1 OR·경제학: 검열의 방향과 임계값을 데이터로 보존

Boxiao Chen (2021), Data-Driven Inventory Control with Shifting Demand, Production and Operations Management 30(5). 검열된 판매만 알고 수요 분포가 변하는 환경에서 학습을 위한 재고 수준의 능동 탐색을 연구했다. 가정된 문제에서 $\Omega(\sqrt T)$ 하한과 그에 거의 대응하는 비모수 알고리즘을 제시한다. 여기서 $T$는 기간 수이며, 수식은 점근적 후회(regret) 분석의 결과이지 오류율이나 권고 관측 기간이 아니다. https://doi.org/10.1111/poms.13326

Michael N. Katehakis, Ehsan Teymourian, Jian Yang (2024), Data-driven inventory control involving fixed setup costs and discrete censored demand, Naval Research Logistics 71(8), 1220–1236. 비용을 내고 재고를 높여 학습하는 기간과 기존 정보를 이용하는 기간을 분리한다. 유한 지지집합, 엄격한 비용 조건 등 논문 가정 아래 $O(T^{2/3}\sqrt{\ln T})$의 후회 경계를 보고한다. https://doi.org/10.1002/nav.22211

수요 $D_t$ (개/기간), 제공 재고 $S_t$ (개), 판매 $Y_t=\min(D_t,S_t)$ (개), 미충족 수요 $D_t-Y_t\ge0$를 놓으면, 재고를 다 소진하지 않은 경우에만 $D_t=Y_t$라고 알 수 있다. 품절 지시가 따로 있고 $D_t$가 정수이면 검열 우도는

$$
\mathcal L_t(\eta)=
\begin{cases}
P_\eta(D_t=Y_t), &Y_t<S_t,\\
P_\eta(D_t\ge S_t), &Y_t=S_t .
\end{cases}
$$

$\eta$는 수요 분포 모수, 우도는 무차원. 정확한 추가 요청이 기록되면 마지막 행의 하한을 더 올릴 수 있다. 이 식은 위 논문들의 잃어버린 판매 관측 문제의 기본 구조를 정수 형태로 표현한 것이다. 데이터가 사라진 경우와 0개 판매, 품절로 검열된 경우는 서로 다르다. 소프트웨어에 그대로 적용하려면 물리 재고와 달리 도구를 이용 가능하게 만들면 다른 도구 선택 자체가 변할 수 있음을 고려해야 한다.

D104에서 특히 구분해야 할 보존 임계값의 제안:

| 관측 정책 | 정확히 아는 사실 | 보존하는 값 / 잘못된 처리 |
|---|---|---|
| 하위 빈도 비공개 | 정확한 관측수 $s$가 $k$ 미만 | SUPPRESSED, $s\in[0,k-1]$; 0으로 저장 금지 |
| 상한 quota/top-code | 관측수가 상한 $c$에 도달 | CAPPED, $s\ge c$; 정확히 $c$였다고 가정 금지 |
| 상위 K개 공개 | 탈락 항목이 컷오프 이하일 가능성 | 모집단 전체 ID 및 순위 컷오프와 동점 규칙이 있으면 제약; 없으면 not found |
| 채널 장애/삭제 | 관측할 수 있었던 시간·작업 수가 감소 | OUTAGE 또는 EXPIRED, 유효 관측분모를 별도 기록 |
| 도구 미제공 | 이용할 수 없는 환경 | UNAVAILABLE, 실현 사용과 잠재 수요를 구분 |

첫 두 검열의 집계 우도(본 보고서 유도): 실제 관측수의 분포를 $f_\eta(s)$, CDF를 $F_\eta$라고 하면 SUPPRESSED 행의 우도는 $F_\eta(k-1)$, CAPPED 행은 $1-F_\eta(c-1)$, 정확 공개 행은 $f_\eta(s)$이다. $s,k,c$ 단위는 작업 수 또는 동일 단위 호출 수이고 $k,c$는 보존 시스템의 정책값이다. 단순한 검출률 하나를 곱하거나 나누는 방식이 집계 절단을 보정하지 못하는 이유이다. 근거가 되는 유사한 재고 검열 모형 및 적극적 정보 수집: https://doi.org/10.1002/nav.22211 ; https://arxiv.org/abs/2609.39397 . 프로젝트 실제 임계값 및 순위 보존 설정은 not found.

### 2.2 예비품: 수요 도착과 크기를 분리하되 미관측을 0으로 입력하지 않는다

Kamal Sanguri, Sabyasachi Patra, Konstantinos Nikolopoulos, Sushil Punia (2024; online 2023), Intermittent demand, inventory obsolescence, and temporal aggregation forecasts, International Journal of Production Research 62(5), 1663–1685. 연구는 간헐 수요와 노후화 상황에서 ADIDA, Forecast Combination, Temporal Hierarchies 등의 시간 집계 및 가변 결합 가중치를 비교하고 감소 수요 시나리오의 결과를 보고하였다. https://doi.org/10.1080/00207543.2023.2199435

도구용 단순 제안: 작업 기회 $i$별 이용 발생 $X_i\in\{0,1\}$ 및 발생 시 사용량 $B_i$ (호출/사용 작업)를 분리한다. 검증된 관측일 때만 발생 추정치 $p$를 갱신하는 예:

$$
p_i=(1-\beta)p_{i-1}+\beta X_i,\quad
\mu_i=
\begin{cases}
(1-\alpha)\mu_{i-1}+\alpha B_i,&X_i=1,\\
\mu_{i-1},&X_i=0 .
\end{cases}
$$

$\alpha,\beta\in(0,1]$은 무차원 평활 계수, $p_i$는 기회당 사용확률, $\mu_i$는 양성 작업당 호출, 예측 $p_i\mu_i$는 호출/적격 작업이다. 이는 간헐 수요 발생과 크기를 분리하는 원리를 차용한 예시이며 위 논문에서 사용한 정확한 알고리즘을 재현한 것은 아니다. $X_i$가 UNKNOWN이면 이 업데이트를 그대로 사용하지 않고 감사/구간 추정을 적용한다. 1개월 동안 도구가 보이지 않은 상황에서 노출 자체가 감소했는지, 실제 발생 확률이 감소했는지, 로그가 누락되었는지를 먼저 판별한다. 시간 집계는 추세 탐지에 유용한 후보일 수 있으나 드문 복구·보안 기능의 한 건을 평균에 묻을 수 있다. 도구별 적합한 평활 계수 및 집계 기간: not found.

### 2.3 인구통계: 관측 분포와 미관측 식별 가정을 분리

Serge Aleshin-Guendel, Mauricio Sadinle, Jon Wakefield (2024), The central role of the identifying assumption in population size estimation, Biometrics 80(1), ujad028 (2021 preprint). 논문의 핵심은 여러 명단 중 하나에도 포함되지 않은 모집단을 추정하는 식별 가정과 관측 부분의 모형 적합을 분리해야 한다는 점이다. 식별 가정을 정당화하지 못하면 점추정하지 않을 것을 권한다. https://doi.org/10.1093/biomtc/ujad028 ; https://arxiv.org/abs/2101.09304 ; 재현 코드 https://github.com/aleshing/central-role-of-identifying-assumptions

예를 들어, 실제 사용 사건(작업×기능) 100건의 관측 채널 A/B에 대한 관측 셀이 각각 $n_{10}=12,n_{01}=8,n_{11}=4$라고만 하자(합성 예시, 미관측 셀 미지). 의존성을 오즈비 $\omega=(n_{11}n_{00})/(n_{10}n_{01})$로 나타내면

$$
n_{00}(\omega)=\omega\frac{n_{10}n_{01}}{n_{11}}=24\omega,\quad
M(\omega)=n_{10}+n_{01}+n_{11}+n_{00}(\omega)=24+24\omega.
$$

$n_{ab}$는 해당 포착 조합의 사용 작업 수, $M$은 사용 작업 총수, $\omega$는 무차원 의존성 매개변수. 전체 노출 $N=100$건으로 제한하고 $M\le N$이라면 $\omega$의 허용 범위 역시 제한된다. 처음에 실제 사용 총량을 100으로 놓은 것이 아니라 전체 적격 노출을 100으로 놓은 예시이다.

| 의존 가정(가상) | 미포착 작업 추정 | 사용 작업 추정/100 | 임계값 50/100에서 예시 판정 |
|---:|---:|---:|---|
| 0.5 | 12 | 36 | 퇴역 후보 |
| 1 | 24 | 48 | 퇴역 후보 |
| 2 | 48 | 72 | 유지 |

관측 셀은 동일하고 미관측 가정만 다르다. 독립성은 $\omega=1$에 해당한다. 이는 단순 셀 평균의 대수 예시이며 논문의 실제 자료나 신뢰구간이 아니다. 중요한 것은 통계 모델의 관측 검증 결과와 $\omega$ 범위를 정당화하는 계측 설계 증거를 각각 버전 관리하는 일이다. 채널이 같은 collector에서 파생될 경우 양의 의존성이 가능하며, 우회 실행에서 모든 채널이 함께 누락되면 로그 적합도는 이를 알아낼 수 없다. 실제 D104의 $\omega$ 범위: not found.

### 2.4 이중강건 포획-재포획: 최신 비모수 추정의 조건

Manjari Das, Edward H. Kennedy, Nicholas P. Jewell (2024, online 2023; preprint 2021), Doubly Robust Capture-Recapture Methods for Estimating Population Size, Journal of the American Statistical Association 119(546), 1309–1321. 측정 공변량을 조건으로 두 명단이 독립이라는 식별 가정 하에서 포착확률의 비모수 효율 경계와 이중강건 추정량을 제시했다. https://doi.org/10.1080/01621459.2023.2187814 ; 공개 원문 https://arxiv.org/abs/2104.14091 (Proposition 1, Eq. 5–7, §4).

원문 기호를 D104의 도구 사용 사건에 맞춰 설명한다. $Y_1,Y_2$는 두 로그 명단 포함 여부(0/1), $Z$는 실제 사용 사건의 버전/환경 등 공변량, $Q$는 적어도 한 명단에 포착된 대상의 분포이다. $q_a(z)=Q(Y_a=1\mid Z=z)$, $q_{12}(z)=Q(Y_1=Y_2=1\mid Z=z)$이다. $\gamma(z)$는 실제 사용 대상이 모든 명단 중 적어도 하나에 들어갈 조건부 확률, $\psi$는 그 모집단 전체의 포착확률이다.

$$
\gamma(z)=\frac{q_{12}(z)}{q_1(z)q_2(z)},\qquad
\psi^{-1}=E_Q[\gamma(Z)^{-1}].
$$

위 식은 원문 Proposition 1의 식별식이며 조건부 독립과 양의 겹침을 전제로 한다. $n$이 실제 포착된 고유 대상 수(작업 건)라면 전체 사용 사건 규모는 $n/\widehat\psi$로 추정할 수 있다. 원문의 효율 영향함수에 해당하는 항:

$$
\phi(Y,Z;Q)=\frac{1}{\gamma(Z)}
\left[\frac{Y_1}{q_1(Z)}+\frac{Y_2}{q_2(Z)}
-\frac{Y_1Y_2}{q_{12}(Z)}\right]-\psi^{-1}.
$$

원문 Eq. 7. 확률·영향함수는 무차원. 훈련과 평가를 분리해 nuisance 함수를 학습하고 이 항을 이용하는 보정량을 검토할 수 있다. 단순 적용보다 독립 감사로 식별 가정의 근거를 만드는 것이 먼저다. 논문에서 포착 및 두 명단 겹침이 작아질수록 효율 경계의 분산이 악화되고 포착 확률의 이질성도 영향을 준다. 이중강건성은 특정 nuisance 함수 오차 조합에 대한 강건성이지, 양의 포함확률 위반·식별 가정 위반·모든 명단에 미포착인 작업층을 해결하는 성질이 아니다.

**판정:** 정립된 조건부 이론. D104에서 그 조건이 성립하는지의 경험적 증거는 not found. 공변량이 포착된 경우에만 알려지고 누락층의 정의조차 모른다면 보조 모형을 신뢰하지 않는다. 기존 HT·독립 감사 방식보다 복잡한 도입은 양의 겹침과 검증 표본이 충분한 기능군에 한정한다.

### 2.5 제어·순차 통계: 매주 판정하는 관리판의 오류 통제

Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, Jasjeet Sekhon (2021), Time-uniform, nonparametric, nonasymptotic confidence sequences, Annals of Statistics 49(2), 1055–1080. 시간 전반에 대한 동시 포함 확률을 갖는 confidence sequence(CS)를 연구하고 비점근적 경계를 제공한다. https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240

$$
P(\forall n\ge1:\theta_n\in[L_n,U_n])\ge1-\alpha .
$$

$n$은 관측/감사 순번(건), $\theta_n$은 사전 정의된 추정 대상(일정한 사용확률 또는 조건에 맞는 순차 평균), $L_n,U_n$은 하·상한, $\alpha$는 전체 관측 기간의 오류 예산(무차원). 시점별 95% 신뢰구간을 매주 재계산하는 것만으로 이 성질을 얻지 못한다. 예를 들어 아주 단순하고 보수적인 적용은 각 고정 시점에서 유효한 구간을 구축하고 $\alpha_n=6\alpha/(\pi^2 n^2)$를 배정하는 것이다. $\sum_n\alpha_n=\alpha$이므로 합집합 부등식으로 동시 실패 확률은 $\alpha$ 이하이다. 이것은 본 보고서의 초급 구현 예시이고 Howard 등의 더 효율적인 CS 공식을 그대로 가져온 것이 아니다. 여기서 $\pi$는 원주율이다.

툴 버전과 프로젝트 상태가 변해 $\theta_n$의 정의가 달라지거나 audit이 과거 결정에 따라 달라지면 그에 맞는 조건부 모형이 필요하다. 누락이 있는 관측 $O$에 대한 구간을 실제 사용 $X$의 구간이라고 쓰지 않는다. 구조적으로 누락된 경로에는 별도의 부분식별 경계를 적용한다. 여러 기능을 동시 판정할 때는 $\sum_j\alpha_j\le\alpha_{portfolio}$의 오류예산을 먼저 정하는 방안을 제안한다. 실제 도구의 적정 $\alpha$와 순차 감사 중단 시점: not found.

Nikos Karampatziakis, Paul Mineiro, Aaditya Ramdas (2021), Off-Policy Confidence Sequences, ICML, PMLR 139:5301–5310. 시간 전체에서 유효한 OPE 구간과 정책 교체의 gated deployment 사례를 제공한다. https://proceedings.mlr.press/v139/karampatziakis21a.html . 따라서 D104의 '판 상태 변경'을 고정 시점 임계값 하나가 아니라 누적 감사의 안전 관문으로 운용할 근거가 있다. 단, 해당 이론은 명시된 보상·행동·배정확률과 통계 조건을 요구한다.

### 2.6 ML·계량경제: 도구를 실제 제거했을 때의 반사실 결과

Yusuke Narita, Kyohei Okumura, Akihiro Shimizu, Kohei Yata (2023), Counterfactual Learning with General Data-Generating Policies, AAAI 37(8), 9286–9293. 특정 부류의 지원 부족/결정론적 기록 정책에도 반사실 정책 평가를 확장하는 방법을 제안하였다(쿠폰 정책 적용). https://doi.org/10.1609/aaai.v37i8.26113 ; https://www.rieti.go.jp/en/publications/summary/22100002.html . 이는 구조적 조건을 추가한 연구이지 임의로 관측되지 않은 기능의 결과를 얻는 일반 해법은 아니다.

Otmane Sakhi, Imad Aouali, Pierre Alquier, Nicolas Chopin (2024), Logarithmic Smoothing for Pessimistic Off-Policy Evaluation, Selection and Learning, NeurIPS 37. 오프라인 contextual bandit의 중요도 가중 위험 추정량에 경험적 집중 경계를 제시하고, 위험 상한 기반 정책 선택을 검토한다. https://proceedings.neurips.cc/paper_files/paper/2024/hash/9379ea6ba7a61a402c7750833848b99f-Abstract-Conference.html

D104에서 적용할 기본 OPE 정의(문헌의 공통 contextual bandit 설정을 단순화): $Z_i$는 작업 시작 정보, $A_i$는 유지/대체/비활성화 정책 중 배정된 행동, $Y_i$는 사전에 정한 추가 손실 또는 보상, $b(a\mid z)$는 실제 행동 정책의 배정확률, $\pi(a\mid z)$는 평가할 후보 정책의 확률, $n$은 독립 작업 표본 수. 비용형 IPS 식:

$$
\widehat V_{\rm IPS}(\pi)=\frac{1}{n}\sum_{i=1}^n
\frac{\pi(A_i\mid Z_i)}{b(A_i\mid Z_i)}Y_i .
$$

$Y_i$를 원/작업 또는 분/작업으로 정하면 $V$의 단위도 동일하다. 비율은 무차원. 후보 정책이 양의 확률을 주는 행동에 $b=0$이면 통상 IPS의 식별/불편성 조건이 성립하지 않는다. 단일 작업의 결과, 컨텍스트에 조건부로 교란이 통제됨, 기록된 배정확률이 실제 배정과 일치, 결과 계측이 유효함 등 필요한 가정이 있다. 비교를 위해 가역적 sandbox에서 선택적으로 대체 도구를 제공하는 실험을 설계할 수 있으나 실제 배포·보안·감사 필수 도구는 실험 제거하지 않는다. 여러 작업이 도구 공유 상태에 영향을 주면 이 단일 단계 공식을 적용하지 않고 작업군/저장소/기간 단위 무작위 실험이나 명시적 장기 모형을 설계한다.

정책 위험 상한의 D104 버전: 유지 정책 $\pi_K$, 대체 정책 $\pi_R$, $\Delta=V(\pi_R)-V(\pi_K)$를 비용 증가량으로 정의한다. (i) $\Delta$의 검증된 일방 상한이 사전 합의한 허용 추가 손실 $\varepsilon$ 이하, (ii) 필수 회귀·보안·결정 재구성 검증 통과, (iii) 사용량 상한 검토, (iv) 되돌리기 가능해야 퇴역 후보를 승인한다. $\varepsilon$는 원/작업 등 $V$와 동일한 단위이다. 자동 퇴역의 최적 $\varepsilon$와 실제 추가 손실 분포는 not found. 사용률만 알아도 $\Delta$를 알 수 있다는 가정은 하지 않는다.

실험 자료의 산업 선례: Yuta Saito, Shunsuke Aihara, Megumi Matsutani, Yusuke Narita (2021), Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation, NeurIPS Datasets and Benchmarks. 같은 패션 전자상거래 플랫폼 ZOZOTOWN에서 서로 다른 정책으로 수집한 bandit 자료를 이용해 OPE를 비교하도록 공개했다. https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; https://openreview.net/forum?id=tyn3MYS_uDT . 행동의 클릭 보상과 업무 성공/검증은 동일하지 않으며, 이 데이터는 사람의 독립 워크플로 참값을 제공하는 자료가 아니다. 별도 접근 약관 및 원자료의 세부 라이선스는 이번 조사에서 not found.

### 2.7 프로세스 마이닝: 복원 후보와 실제 증거의 구별

Marco Pegoraro, Merih Seran Uysal, Wil M. P. van der Aalst (2021), Conformance Checking over Uncertain Event Data, Information Systems 102, 101810. 활동·시각·사건의 불확실성을 명시하는 로그의 가능한 실현에 대한 정렬 비용의 상하한을 분석하였다. https://doi.org/10.1016/j.is.2021.101810 ; https://arxiv.org/abs/2009.14452

D104용 단순화:

$$
d_{\min}(o,M)=\min_{x\in\mathcal R(o)}d(x,M),\qquad
d_{\max}(o,M)=\max_{x\in\mathcal R(o)}d(x,M).
$$

$o$는 부분 관측된 사건 기록, $\mathcal R(o)$는 로그 및 명시한 불확실성·업무 규칙과 양립 가능한 유한 실행 기록 집합, $M$은 요구-검증-리뷰-발행 업무 모형, $d$는 지정한 정렬 비용(예: 누락·불일치 행위당 1 비용 단위의 합). $d_{\min}=0$은 일치하는 이력이 적어도 하나 가능하다는 것뿐이며 실제 그 이력이 발생했다는 보증이 아니다. 모든 현실적 실현을 포함하지 못한 $\mathcal R$의 상한을 전체 참값에 적용할 수도 없다. 무한 반복을 허용하면 상한이 유한하지 않을 수 있으므로 경계를 선언한다. 이웃 논문의 모델과 D104 결정 복원을 연결한 정의이다.

Sareh Sadeghianasl, Moe Thandar Wynn, Robert Andrews, Wil M. P. van der Aalst, Jonghyeon Ko (2026), Object-centric event-data imperfection patterns, Information Systems 141, 102766. 객체·속성·객체 간 관계·이벤트와 객체의 관계 오류를 분류하고 실제 자료와 오류 삽입 실험 등으로 검증했다. https://doi.org/10.1016/j.is.2026.102766 . 도구 호출 자체의 유실만 세지 말고 요구사항↔변경↔시험↔결정↔산출물 연결에서 고아, 잘못된 객체 연결, 잘못된 버전을 별도로 계측하는 근거다. 원래 기록에 없던 연결을 추정해 보충할 때 observed/inferred/conflict 상태를 나눈다.

A. Martínez-Rojas, A. Rodríguez-Ruíz, A. Jiménez-Ramírez, J. G. Enríquez, H. A. Reijers, Ali Nour Eldin, Jan Sedmidubsky, Alexander Kraus (2026), Assessing reproducibility in screenshot-based task mining: A decision discovery perspective, Information Systems 140, 102745. UI 로그에 스크린샷을 결합해 결정 규칙을 추출하고 Docker 기반 재현 프로토콜에서 결과를 검토했다. 저자들은 원 연구가 약한 의미에서 재현 가능하다고 평가한다. https://doi.org/10.1016/j.is.2026.102745 ; https://research-portal.uu.nl/en/publications/assessing-reproducibility-in-screenshot-based-task-mining-a-decis/ . 원래 결정을 추정하는 도구와 당시 입력으로 원래 결정을 재실행하는 감사가 별개라는 점을 D104에 적용한다.

## 3. (c) 수치·최신 동향과 이전 가능 범위

아래 수치는 논문의 조건과 분모를 함께 기록했다. 모형의 정확도, 데이터 크기, 이론 경계, 관측 확률을 서로 바꿔 쓰지 않는다.

| 시기/연구 | 보고 수치·분모·단위 | 적용 조건과 이전 제한 | 원문 URL |
|---|---|---|---|
| Chen, 2021, POM | $\Omega(\sqrt T)$ 후회 하한; 수요분포 변화가 $O(\log T)$회까지인 문제의 $T$ 기간 | 이론적 차수; 도구 누락률이나 필요 감사 수가 아니다. | https://doi.org/10.1111/poms.13326 |
| Howard 등, 2021, Annals of Statistics | 비점근적 동시 포함 보장 $1-\alpha$; 논문 Fig. 1 예시 100,000 iid draw, 반복실험 10,000회 | 고정 분포/명시된 martingale 조건과 예시 실험. 임의 누락 로그의 coverage 보장은 아님. | https://arxiv.org/abs/1810.08240 |
| Yan, Husby, Mudiganti, Gbotoe, Delatorre-Reimer, Knobel, Hudnut, Jones, 2022, JMIR Med Inform 10(9), e38385 | 진료 101건, 의사 9명, 의원 3곳; 감사 로그와 직접 관찰 시간 지표 차이 0.8분 미만으로 요약. 관찰되지 않는 진료실 출입 두 시점은 직접 관찰 기반 보완 | 같은 진료과·업무 정의를 검증한 결과. 모든 행위의 검출률 100%가 아니며 평균 차이가 개별 오류를 보증하지 않음. | https://medinform.jmir.org/2022/9/e38385/ |
| Chvirova 등, 2024, Data in Brief 55:110716 | 121 프로세스 사례, 6 종류, 37 영상 녹화(논문 초록); 제공 사이트는 36 scripted scenes, 1,464 이벤트, 86 객체 | 장면/녹화/사례는 다른 분모. 36과 37의 세부 대응 설명은 not found; 함부로 동일시하지 않음. 실험실 ITAM이며 독립 현업 에이전트 작업이 아님. | https://doi.org/10.1016/j.dib.2024.110716 ; https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ |
| Wornow 등, 2024, NeurIPS Datasets and Benchmarks, WONDERBREAD | 598 종류 웹 업무에 2,928개 인간 수행 시연; 논문 초록의 영상 단계 회상률 88%, 일부 세밀한 완료 검증 F1<0.3 | 시연별 작업 단계가 분모이며 F1은 precision/recall의 조화평균. 반복 시연이지 2,928개 독립 업무 유형이 아니다. LLM 성능을 도구 포착률로 이식 금지. | https://arxiv.org/abs/2406.13264 ; https://zenodo.org/records/12671568 |
| Nguyen, Sinha, Dziorny, Tawfik, 2025, Applied Clinical Informatics 16(5), 1350–1358 | 훈련 111분의 모의 진료 화면; 실제 영상 검증 86분, 고수준 작업 분류 정확도 94%, 작업 전환 감도 90.6% | 시간 및 전환 기준의 의료 영상 평가. 감도의 분모는 라벨된 실제 전환 수. 정확도 세부 집계 및 정수 분자·분모는 이번 확인 범위에서 not found. 미세 입력을 쓰는 작업의 오차가 더 커질 수 있음. | https://pubmed.ncbi.nlm.nih.gov/40930500/ ; https://doi.org/10.1055/a-2698-0841 |
| Wang 등, 2025, FreshRetailNet-50K, arXiv 기술보고서 | 50,000 점포-상품 시계열, 898개 점포, 18개 도시, 원문 초록 863 SKU; 데이터 카드에 다른 SKU 수가 기재되는 경우 원문 기준 사용. 합성 MNAR 구간 복원 WAPE 27.62–61.54% (Table 2의 7개 복원 모델 최솟값/최댓값) | 품절 아닌 구간을 정답으로 놓고 마스킹한 복원 평가. 자연 품절 구간의 실제 잃어버린 수요가 관측된 것은 아님. | https://arxiv.org/abs/2505.16319 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K |
| 같은 연구, Table 3 | TFT WAPE 31.75% 원래 판매 → 29.02% TimesNet 보완, 2.73%p 감소; WPE -7.37% → +2.58%; iTransformer 보완은 WAPE 29.26%, WPE +0.57%. | 품절 없는 평가 구간의 합계 기준. 평균적 과소예측 개선과 개별 희귀 도구의 안전한 퇴역은 다름. | https://arxiv.org/abs/2505.16319 |
| Sadeghianasl 등, 2026, Information Systems 141 | 객체 중심 로그 8개 오류 패턴, 실자료 10개(공개·비공개), 설문 24명; 객체 관계 누락 Lost Relative 5/10 자료에서 관측 | 데이터셋 단위 존재 여부이지 관계 행의 누락률 아님. 일부 검증은 합성 오류이며 자연 오류의 완전 정답은 아님. | https://doi.org/10.1016/j.is.2026.102766 |
| Han, Fan, Zhang, Zhou, 2026-09-30, arXiv:2609.39397 | 정책 학습에 충분한 검열수준 coverage 조건과 한쪽 방향 편향 SAA의 이론적 성과를 주장 | 사전공개 연구, 정식 동료심사 게재/독립 재현 not found. 다기간 재고·base-stock 구조 한정. | https://arxiv.org/abs/2609.39397 |

FreshRetailNet-50K의 WAPE와 WPE 정의(원문 식 4, 5; 본 보고서는 표기만 정리):

$$
\mathrm{WAPE}=\frac{\sum_{t}|d_t-y_t|}{\sum_t y_t},\quad
\mathrm{WPE}=\frac{\sum_t(d_t-y_t)}{\sum_t y_t}.
$$

$d_t$는 추정/예측 수요, $y_t$는 평가에서 관측된 정답 판매·수요(동일 상품량 단위), $t$는 평가 구간, 분모는 그 구간 정답량의 합이다. 100을 곱하면 %. 합계가 0이면 not found. 양의 WPE는 과대, 음의 WPE는 과소. D104에서는 기능별 사용수 오차와 방향을 병기하되, 빈도 높은 도구의 합계 가중 지표와 별개로 저빈도 필수 도구의 잘못된 퇴역 비율을 보고한다. 정답 수 0에 WAPE를 적용하지 않는다. https://arxiv.org/abs/2505.16319

최근 동향의 평가: 2021년 시간 균일 추론·불확실 이벤트 정렬, 2022년 의료 현장의 교차 검증, 2023~24년 식별 가정·이중강건 추정·비관적 정책 평가와 멀티모달 공개 업무자료, 2025년 검열 수요의 대규모 공개 벤치마크와 영상 검증, 2026년 객체 중심 데이터 오류 분류·결정 추출 재현 및 검열 하 능동 관측 연구로 이어지는 사례를 확인했다. 이 연도 배열은 문헌 사례의 정리이며 분야 전체의 합의나 특정 연구가 최초라는 주장은 아니다. 출처는 각 표의 원문과 §2의 원전이다.

## 4. (d) 공개 검증 재료 — 실제 업무 관찰과 접근 추적의 짝

### 4.1 우선순위 1: Solve4X / Fraunhofer FIT (2024)

논문: Diana Chvirova, Andreas Egger, Tobias Fehrer, Wolfgang Kratsch, Maximilian Röglinger, Jakob Wittmann, Niklas Wördehoff, A multimedia dataset for object-centric business process mining in IT asset management, Data in Brief 55, 110716. https://doi.org/10.1016/j.dib.2024.110716 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11305206/ .

데이터: Fehrer, Egger, Chvirova, Wittmann, Wördehoff, Kratsch, Röglinger (2024), Business Processes in IT Asset Management Multimedia Event Log, Figshare. https://doi.org/10.6084/m9.figshare.25246291 ; https://figshare.com/articles/dataset/Business_Processes_in_IT_Asset_Management_Multimedia_Event_Log/25246291 . 공식 소개와 이용조건: https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ .

| 원천 | 제공 내용/분석 제안 | 링크 |
|---|---|---|
| 영상 | 두 카메라를 통해 실제 활동 관찰; 활동·시각 구간·작업 객체 주석을 독립 참값 후보로 동결 | https://x2log.pages.fraunhofer.de/solve4x/docs/data-sources/video/ |
| 브라우저 작업 로그 | timestamp, eventType, url, DOM 등; 클릭/입력을 한 업무 기능에 대응시킴 | https://x2log.pages.fraunhofer.de/solve4x/docs/data-sources/web-task-mining/ |
| Snipe-IT | 자산 상태 변경 등 시스템 기록의 OCEL1 변환; 실제 시스템 트랜잭션과 행동을 대조 | https://x2log.pages.fraunhofer.de/solve4x/docs/data-sources/asset-management-system/ |
| 센서 | 이동·환경 센서 등 행동의 보조 검출, 영상과 동시 정렬 | https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ |
| 장면 예시 | Scene 01 공개 페이지와 메타데이터; 장면 단위 분리 가능 | https://x2log.pages.fraunhofer.de/solve4x/dataset/scenes/scene01/ |

논문은 장면별 영상 주석 및 OCEL 로그, 전체 ITAM 기록과 병합 로그를 기술한다. 참값을 만들 때 병합 로그(global_ocel.json)로 감사 라벨을 만들고 같은 병합 로그를 검증 채널로 쓰면 순환 검증이다. 영상 라벨을 별도로 동결한 뒤 브라우저·시스템 기록만 이용한 기능 검출을 평가한다. 자산 대여/반납/수리/셀프 서비스 등의 업무 종류를 홀드아웃으로 분리할 수 있다(공식 소개의 6 종류). https://pmc.ncbi.nlm.nih.gov/articles/PMC11305206/ ; https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/

이용조건: 공식 사이트에서 데이터 및 주석 CC BY-NC 4.0, 코드 MIT로 명시한다. 연구·교육에 출처 표시/라이선스 링크/변경 표시, 상업 목적은 별도 문의. https://creativecommons.org/licenses/by-nc/4.0/ ; https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ . 논문은 참가자의 동의를 얻었다고 명시한다. 이번 조사에서는 Figshare 파일 원본 접근 요청이 403, API도 접근 불가였으므로 파일 다운로드/해시 검증/영상 독립 재판독은 not found. 공식 프로젝트의 소개·데이터 원천별 문서와 제공 논문 본문 검색 결과를 확인하였다.

제약: 스크립트로 정해진 ITAM 실험, 실제 개발 업무가 아님; 논문 한계절에 따르면 이동 추적은 Scene 01–15에만 제공되고, 장면 준비 시각이 제외되어 연속적인 활동 기록을 구성하지 못하며 생애주기 업무가 단순화되었다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11305206/ . 로그 샘플이 처음부터 알려진 확률로 추출되었다는 근거는 not found. 따라서 원본 trace를 사전 등록된 확률/조건으로 마스킹하여 검출 모델을 검증하고, 실제 자연 누락률은 별도로 감사해야 한다. 영상에서 보이지 않는 브라우저 내부 기능 및 음성·오프라인 활동은 UNKNOWN 처리한다.

### 4.2 우선순위 2: WONDERBREAD — 절차서와 행동의 독립 비교

Michael Wornow, Avanika Narayan, Ben Viggiano, Ishan S. Khare, Tathagat Verma 등(2024), WONDERBREAD: A Benchmark for Evaluating Multimodal Foundation Models on Business Process Management Tasks, NeurIPS 2024 Datasets and Benchmarks. https://arxiv.org/abs/2406.13264 ; https://github.com/HazyResearch/wonderbread ; https://wonderbread.stanford.edu/ .

Zenodo v4: https://zenodo.org/records/12671568 . 작성자 자료는 598 웹 업무의 2,928 시연과 기록, 단계별 행동, 절차서 등의 제공을 기술한다. 소규모 debug_demos.zip은 24 시연(약 1 GB), gold_demos.zip 약 33 GB로 설명된다(해당 버전 설명). 전체 파일은 다운로드하지 않았다. 본 조사에서 원자료의 라이선스 전문/재배포 조건을 직접 확정하지 못했으므로 not found; 사용 전 Zenodo 해당 버전의 권리 및 웹사이트 콘텐츠 조건을 확인한다. 시연자가 직접 작성한 SOP는 단순 시스템 로그보다 추가적인 정보지만 동일 작성자의 기억 오류가 있을 수 있다. 독립적으로 영상을 판독한 참값과 SOP의 일치율을 먼저 확인하고, 동일 workflow의 여러 시연을 학습/평가에 섞지 않는다.

제안 실험: 기록에서 랜덤으로 click/keystroke/scroll을 누락하고, SOP와 영상에서 확정한 작업 기능을 대상으로 누락에 따른 기능 유지/퇴역 결정을 평가한다. UI 단계·화면은 기능 호출과 동일하지 않으므로 매핑 사전을 별도 고정한다. 자료는 지정된 웹 환경과 시연 과제를 대상으로 하며 실현 퇴역 후 업무 손실을 포함하지 않는다. 실제 D104의 접근 경로별 관측확률은 여기서 이전하지 않는다.

### 4.3 다른 검증 재료 — 직접 정답의 범위를 혼동하지 않기

| 자료 | 이용 조건 및 독립 검증 범위 | 미충족 및 제안 |
|---|---|---|
| FreshRetailNet-50K, Yangyang Wang, Jiawei Gu, Li Long, Xin Li, Li Shen, Zhouyu Fu, Xiangjun Zhou, Xu Jiang (2025), arXiv | 공식 데이터 카드 CC BY 4.0; 시간별 판매/재고상태, 공변량 제공. https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://creativecommons.org/licenses/by/4.0/ ; 코드 https://github.com/Dingdong-Inc/frn-50k-baseline ; 논문 https://arxiv.org/abs/2505.16319 | 실제 품절 중 잠재 수요 참값 not found. 비품절 구간을 참값으로 놓고 인위적 MNAR 마스킹으로 모델의 검열 대응을 시험. 업무 수행 자체의 참값은 아님. |
| Martínez-Rojas 등 (2026), Information Systems 140:102745 | 결정 재현 논문과 mockup/실제 UI screenshot 기반 UI 로그 자료 Zenodo v3 (2026-03-03), https://zenodo.org/records/18678567 ; 논문 https://doi.org/10.1016/j.is.2026.102745 | 원본 로그 파일 및 데이터 라이선스 전문 열람 not found(429). 논문의 CC BY 표기와 데이터 권리를 동일시하지 않음. 실제 화면을 사용한 부분도 실험적 프로세스 모델 기반이므로 자연 발생 워크플로와 구별. |
| Yan 등 (2022), JMIR | 101 진료의 직접 time-motion 관찰과 감사 로그 비교, 공개 논문 및 보충 요약. https://medinform.jmir.org/2022/9/e38385/ | 환자별 시간 짝 데이터/접근 로그 전체의 공개 사용 권한 not found. 내부 감사를 설계하는 참고 사례. |
| Nguyen 등 (2025), Applied Clinical Informatics | 실제 진료 화면을 판독한 영상 모델 검증, 원문 서지 및 초록. https://pubmed.ncbi.nlm.nih.gov/40930500/ | 실제 영상과 원시 접근 로그의 공개 짝 데이터 및 라이선스 not found. 화면 기반 감사 정확도도 작업 유형별로 달라짐. |
| Open Bandit Dataset (2021) | 상이한 행동 정책의 실제 전자상거래 로그, 논문/소프트웨어 공개 설명. https://openreview.net/forum?id=tyn3MYS_uDT | 미선택 개별 행동의 보상과 독립 업무 관찰 not found; 정책 평가 방법을 비교하는 용도. |

종합: 독립 관측과 시스템 추적을 함께 공개한 **인접 산업** 자료는 확보하였다. 본 프로젝트의 에이전트·CLI·서버·캐시를 모두 독립 관측하고 자연 발생 확률 샘플의 포함확률, 노출 분모, 퇴역 전후 결과까지 제공하는 일체형 공개 자료는 not found. 독립 영상 관측 역시 인간 주석/시간 동기화 오류가 가능한 불완전 참값이므로 검증 채널의 불일치를 따로 남긴다.

## 5. (e) 재현 비교 — 집계 비공개 임계값 + 채널 손실 + 독립 감사

### 5.1 문제 정의 및 식별 구간

기존 D104 보고서는 알려진 독립 검출률에서 이항 검출 및 HT 추정량을 비교했다. 본 실험은 그와 다른 문제인 **공개 집계가 low-count threshold로 검열되고, 채널별 로그 대상 자체도 불완전하며, 검출이 결과 의존적일 수 있을 때**를 검토한다. 재고 검열·능동적 관측·식별 가정 분리의 영향을 실험에 반영한 것이다. 방법론 출처 https://doi.org/10.1002/nav.22211 ; https://doi.org/10.1093/biomtc/ujad028 .

유한 고정 모집단에서 기능 $j$의 적격 작업을 서로 겹치지 않는 층 $g$로 나눈다. $N_g$는 전체 노출(건), $m_g$는 정상 계측된 적격 작업(건), $s_g$는 그 중 실제 사용 건수이며 정확한 로그라고 가정한다. $N_g-m_g$는 미계측이다. 정확 공개된 셀은 $l_g=u_g=s_g$; $s_g<k$일 때 비공개이면 $l_g=0,u_g=\min(k-1,m_g)$이다. 미계측 영역 중 독립 감사 $a_g$건을 선택하고 실제 사용 $z_g$건을 확정했다고 하자. $a_g\le N_g-m_g$이고 감사와 계측은 겹치지 않는다.

$$
L=\sum_g(l_g+z_g),\qquad
U=\sum_g(u_g+z_g+N_g-m_g-a_g),\qquad
\theta\in[L/N,U/N],\quad N=\sum_g N_g.
$$

이는 문헌 숫자를 가져온 것이 아닌 본 보고서의 유한모집단 구간이다. 관측·감사가 오류 없고 서로 배타적이며 노출 원장이 정확할 때, 미감사 미계측 작업의 값이 0/1이라는 사실만으로 $L\le M\le U$가 성립한다. 무작위 누락 가정이나 독립 검출확률은 필요하지 않다. 단 $s$가 단순 클릭 횟수이면 이 식을 사용할 수 없고, $m$을 계측 정상 시간이 아니라 실제로 완전 판독한 작업 개수로 검증해야 한다. 감사 오판의 최대 건수 $e$가 별도 근거로 주어지면 $[\max(0,L-e),\min(N,U+e)]$로 확장하는 방안을 검토한다. 그러한 오판 한계의 실제 값은 not found.

비교 정책(모두 같은 필수 도구 보호 조건):

- B0: 공개된 양성 개수의 합만 사용. SUPPRESSED를 0, 미계측도 0으로 보고 $>10$이면 유지(K), 아니면 퇴역 후보(R).
- B1: 관측된 작업에서의 단순 층별 비율을 전체에 확대 $\hat M=\sum_{g:m_g>0} N_g l_g/m_g$. $m_g=0$인 층은 0 취급. 점추정이 $>10$이면 K, 아니면 R. 선택 편향 및 검열 무시를 의도적으로 드러내는 비교선으로, 정당한 가중 추정량의 일반 성능을 의미하지 않는다.
- B2: $L>10$이면 K, $U\le10$이면 R, 나머지 D(판정 보류, 실서비스에서는 유지). 해당 도구가 필수이면 언제나 K.

$10/100$이라는 임계값과 $k=4$, 미계측 영역 감사율 80%는 설명을 위한 가정이다. 실제 임계값에 대한 실증은 not found. 퇴역 후보는 실제 삭제와 다르다. 본 실험에서는 빈도만의 정답을 정의하고 마지막 필수 도구를 예외로 둔다. 대체 도구의 가치나 유지 비용을 평가한 실험은 아니다.

### 5.2 실행한 합성 비교 및 분리된 홀드아웃

각 도구마다 적격 작업 100건, 두 층 각각 50건. 두 집단은 서로 다른 가상 도구로, D1~D6(규칙 설계)과 H1~H6(별도 홀드아웃)이다. 각 층의 실제 사용 개수를 아래처럼 고정했다. 마지막 도구는 희귀하지만 필수이며 모든 방법에서 K로 보호한다. 참값 RRRKKK는 두 집단에서 동일하다.

| 집단 | 도구 1 | 2 | 3 | 4 | 5 | 6(필수) |
|---|---|---|---|---|---|---|
| 설계 | (0,0) | (1,2) | (4,5) | (6,6) | (12,8) | (0,1) |
| 홀드아웃 | (0,1) | (3,4) | (5,5) | (1,10) | (2,18) | (0,2) |

각 층의 50개 이진 작업을 LCG와 Fisher–Yates 방식으로 섞은 뒤 앞 $m_g$개를 관측했다. 홀드아웃의 두 번째 층은 양성 작업을 뒤로 정렬해 의도적으로 양성에 불리한 MNAR을 구성했다. 미계측 작업은 별도 seed의 섞기를 거쳐 $\lceil0.8(50-m_g)\rceil$개를 독립 참값 감사로 확인한다. LCG 모듈러 방식은 실험 재현을 위한 고정된 결정론적 마스크 생성이지 엄밀한 확률표본 설계라고 주장하지 않는다. 구간은 무작위성이 필요 없으므로 성립한다. 마스킹은 기준선과 제안 정책에 동일하며 규칙과 임계값을 홀드아웃에 맞춰 재조정하지 않았다. 이번 일반 채팅에서 실제 JavaScript로 아래 결과를 계산했다.

| 집단 | 마스킹(작업 계측 수 / 층; 공개 임계) | B0 | B1 | B2 | B2 감사 작업수/600 |
|---|---|---|---|---|---:|
| 설계 | 완전 50,50; k=0 | RRRKKK | RRRKKK | RRRKKK | 0/600 |
| 설계 | 50,50; k=4 | RRRKKK | RRRKKK | RRRKKK | 0/600 |
| 설계 | 40,40; k=4 (20% 미계측) | RRRRKK | RRRRKK | RDDDKK | 96/600 |
| 설계 | 25,25; k=4 (50% 미계측) | RRRRRK | RRRRKK | DDDDKK | 240/600 |
| 설계 | 50,0; k=4 (한 층 장애) | RRRRKK | RRRRKK | DDDDKK | 240/600 |
| 홀드아웃 | 완전 50,50; k=0 | RRRKKK | RRRKKK | RRRKKK | 0/600 |
| 홀드아웃 | 50,50; k=4 | RRRRKK | RRRRKK | RRRDKK | 0/600 |
| 홀드아웃 | 40,40; k=4 | RRRRRK | RRRRRK | DDDDKK | 96/600 |
| 홀드아웃 | 25,25; k=4 | RRRRRK | RRRRRK | DDDDKK | 240/600 |
| 홀드아웃 | 50,0; k=4 | RRRRRK | RRRRRK | DDDDKK | 240/600 |

B2의 감사 예산은 B0/B1과 다르다. 비교는 감사 0건의 로그 전용 기준선과 독립 감사를 결합한 안전 정책의 운영 비용 교환을 보기 위한 것이지 같은 정보량에서의 통계 효율 대결이 아니다. 동일 감사 결과를 점추정법에도 제공하는 비교는 후속 필수 실험이다. B2의 80% 미계측 감사는 현실 운영 비용을 감안해 고른 값이 아니며 보수적 구간의 동작을 드러내는 설정이다.

홀드아웃의 B2 구간(실제 사용 작업 수의 범위, 분모 100):

| 시나리오 | H1 (참1) | H2 (참7) | H3 (참10) | H4 (참11) | H5 (참20) | H6 (참2, 필수) |
|---|---|---|---|---|---|---|
| 완전 | [1,1] | [7,7] | [10,10] | [11,11] | [20,20] | [2,2] |
| k=4 | [0,6] | [4,7] | [10,10] | [10,13] | [18,21] | [0,6] |
| 20% | [1,11] | [4,14] | [9,16] | [8,18] | [16,23] | [2,12] |
| 50% | [1,17] | [3,19] | [5,21] | [10,26] | [16,32] | [0,16] |
| 한 층 장애 | [1,14] | [3,16] | [8,18] | [8,21] | [16,29] | [2,15] |

모든 60개의 도구×시나리오 구간이 합성 참값을 포함하였다. 이는 수학적 경계를 구현한 코드의 일관성 검사이지 60개의 독립 외부 표본에서 통계적 coverage를 증명했다는 뜻이 아니다. 설계·홀드아웃은 합성 분리이며 실제 프로젝트의 외부 홀드아웃은 not found.

평가지표 정의:

$$
FR=\frac{\#(d=R,\ d^*=K)}{\#(d^*=K)},\quad
CR=\frac{\#(d=R,\ d^*=R)}{\#(d^*=R)},\quad
DR=\frac{\#(d=D)}{J},\quad
Flip(s)=\frac{\#(d_s\ne d_{\rm full})}{J}.
$$

$d$는 정책 판정, $d^*$는 완전 라벨의 정답, $J$는 도구 수(여기서는 각 집단 6), 분자는 도구 수. FR의 분모는 실제 유지 대상 3개(필수 1개 포함), CR은 퇴역 후보 참값 3개이다. 별도로 비필수 유지 대상만의 FR도 보고한다(분모 2). Flip은 각 정책의 완전 정보 판정 대비 변화(보류 포함), 정확도와는 다르다. 모두 무차원, 100을 곱하면 %.

| 홀드아웃 시나리오 | FR B0 / B1 / B2 | CR B0 / B1 / B2 | DR B2 | Flip B0 / B1 / B2 |
|---|---|---|---|---|
| 완전 | 0/3 · 0/3 · 0/3 | 3/3 · 3/3 · 3/3 | 0/6 | 0/6 · 0/6 · 0/6 |
| k=4 | 1/3 · 1/3 · 0/3 | 3/3 · 3/3 · 3/3 | 1/6 | 1/6 · 1/6 · 1/6 |
| 20% | 2/3 · 2/3 · 0/3 | 3/3 · 3/3 · 0/3 | 4/6 | 2/6 · 2/6 · 4/6 |
| 50% | 2/3 · 2/3 · 0/3 | 3/3 · 3/3 · 0/3 | 4/6 | 2/6 · 2/6 · 4/6 |
| 한 층 장애 | 2/3 · 2/3 · 0/3 | 3/3 · 3/3 · 0/3 | 4/6 | 2/6 · 2/6 · 4/6 |

비필수 유지 기능 2개만 보면 강한 누락에서 B0/B1의 FR은 2/2, B2는 0/2이다. 하지만 B2는 참 퇴역 3개를 모두 보류하므로 효율성은 0/3이다. 이 결과가 보여주는 것은 안전성과 정보 비용 간 교환이다. B2가 '판정 뒤집힘이 작다'는 주장은 오히려 이 예에서 반증된다. 보류로의 전환 때문에 Flip은 더 높다. 구간 상한을 낮추기 위한 감사 가치 평가가 다음 과제다. 예를 들어 추가 감사에 $a$건의 비용 $c_a$ 원/건이 든다면 감사 총비용 $a c_a$와 기대 오판 손실 감소를 비교하고, 상한이 임계값과 멀리 떨어진 도구에는 불필요한 감사를 중단한다(제안). 이 원리는 재고의 학습 기간/운용 기간 분리와 연결된다. https://doi.org/10.1002/nav.22211

### 5.3 재현 코드 (Node.js 표준 JavaScript; 외부 패키지 없음)

아래 코드는 실행한 로직이다. 행마다 N_g=50이고 시나리오별 $m_g,k$를 고정한다. 생성한 이진 사용 원장 이외의 입력이 필요하지 않다.

```javascript
const train = [[0,0],[1,2],[4,5],[6,6],[12,8],[0,1]];
const hold = [[0,1],[3,4],[5,5],[1,10],[2,18],[0,2]];
const scenarios = [
  ["full",50,50,0],["supp",50,50,4],["20%",40,40,4],
  ["50%",25,25,4],["outage",50,0,4]
];
function shuffle(x, seed) {
  let s = seed >>> 0;
  for (let i=x.length-1; i>0; i--) {
    s = (Math.imul(s,1664525)+1013904223) >>> 0;
    const j = s % (i+1);
    [x[i],x[j]] = [x[j],x[i]];
  }
  return x;
}
for (const [h,cohort] of [train,hold].entries()) {
  for (const [label,m1,m2,k] of scenarios) {
    let rows = [];
    for (const [j,cs] of cohort.entries()) {
      let lo=0,hi=0,raw=0,adj=0,audits=0;
      for (const [g,m] of [m1,m2].entries()) {
        let seed=20261129+1000*h+10*j+g;
        let x=shuffle(Array.from({length:50},(_,i)=>+(i<cs[g])),seed);
        if(h && g===1) x.sort((a,b)=>a-b);
        let s=x.slice(0,m).reduce((a,b)=>a+b,0);
        let rest=shuffle(x.slice(m),seed+123456);
        let a=Math.ceil(.8*rest.length);
        let z=rest.slice(0,a).reduce((a,b)=>a+b,0);
        let sl=s<k?0:s, sh=s<k?Math.min(k-1,m):s;
        raw+=sl; adj+=m?50*sl/m:0;
        lo+=sl+z; hi+=sh+z+rest.length-a; audits+=a;
      }
      let gt=cs[0]+cs[1]>10||j===5?"K":"R";
      let b0=raw>10||j===5?"K":"R";
      let b1=adj>10||j===5?"K":"R";
      let b2=lo>10||j===5?"K":hi<=10?"R":"D";
      if(!(lo<=cs[0]+cs[1]&&cs[0]+cs[1]<=hi))
        throw Error("bound failed");
      rows.push({gt,b0,b1,b2,lo,hi,audits});
    }
    console.log({
      cohort:h,scenario:label,
      labels:["gt","b0","b1","b2"].map(x=>rows.map(r=>r[x]).join("")),
      bounds:rows.map(r=>[r.lo,r.hi]),
      audits:rows.reduce((s,r)=>s+r.audits,0)
    });
  }
}
```

### 5.4 외부 공개 자료를 활용한 검증 프로토콜 (미실행)

Solve4X와 WONDERBREAD는 이번 조사에서 데이터 설명과 접근 조건을 확인했으나 원본 자료를 내려받아 실제 재판독 및 마스킹을 수행하지 않았다. 아래는 그 후속 실험이며 완료했다고 주장하지 않는다.

1. Solve4X 원본 버전·라이선스 및 파일 digest를 동결한다. 영상 활동 라벨에서 자산관리 작업의 사전 정의된 기능 및 적격 기회를 작성한다. 시스템·브라우저 로그를 보지 않는 별도 판독자가 양성과 음성 작업을 모두 재판독한다. 영상에서 관측 불가능한 행위는 미판정. 파일 이름과 제공 구조는 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11305206/ , 자료 https://doi.org/10.6084/m9.figshare.25246291 참조.
2. Scene 01–15의 적절한 업무 종류를 개발군 후보로 쓰고, 이후 장면이나 완전히 다른 업무 종류(예: 셀프 서비스)를 홀드아웃 후보로 지정한다. 앞/뒤 장면의 작업 종류가 겹치는지 확인 후 최종 분리를 선언한다. 이동 센서가 일부 장면에만 존재하므로 새로운 채널 부재를 별도 홀드아웃 조건으로 유지한다.
3. 모든 기록을 전체로 제공하는 기준선, 브라우저만, 시스템만, 두 채널 결합, B2+감사를 같은 업무 단위에서 비교한다. 독립 랜덤 0/20/50% 제거, 기능별 저빈도 집계 비공개, 시간 블록 삭제, 결과/업무 종류 의존 누락, 채널 장애, 거짓 양성 클릭 삽입을 사전 등록한다. 이 수치는 검증 시나리오 설계값이지 산업의 실측 누락률이 아니다.
4. 같은 마스크에서 B0/B1/B2와 동일 감사 예산의 대체 정책을 비교한다. 감사 표본의 선택확률, 비가시 시간, 주석 불일치, 실제 업무 분모를 기록한다. 표본이 감사에만 존재하고 노출 원장이 없으면 전체 사용률 점추정은 보류한다.
5. WONDERBREAD에서는 동일 workflow의 여러 시연을 한 데이터 분할에만 둔다. 도구 기능과 SOP 단계의 매핑을 학습군에서 고정하고 홀드아웃에서 영상 독립 라벨을 검증한다. https://arxiv.org/abs/2406.13264 ; https://zenodo.org/records/12671568
6. 최종 외부 검증 이후에도 실제 프로젝트의 CLI/MCP/CI/직접 접근 경로를 동시에 관찰하는 소규모 독립 감사를 시행한다. 로그 마스킹으로 추정량의 감도를 시험할 수 있어도 실제 사용률/대체 비용에 대한 현업 관측을 대체할 수 없다.

반증 계약(운영 전 합의할 제안): (i) 검열 및 감사 조건이 맞다고 확인한 고정 모집단에서 B2의 상한보다 실제 사용 수가 큰 사례가 하나라도 있으면 경계 구현 또는 계측 전제를 기각한다. (ii) 독립 확률 감사/순차 구간의 명목 포함률이 검정 오차를 감안해도 목표 미달이면 해당 추정량을 기각한다. (iii) 필수 의존성·과거 결정 복구·테스트·보안 기능이 하나라도 파손되면 퇴역 집행 금지. (iv) B2가 대부분 보류하여 합의한 감사 예산/처리량 내에서 후보를 식별할 수 없으면 안전해도 실용성이 부족하다. (v) 동일 감사 예산 비교에서 더 단순한 방식이 위험·효율 조건을 모두 충족하고 우월하면 복잡한 방법을 채택하지 않는다. 운영 오류 예산, 최소 정밀도, 감사당 비용, 허용 손실은 not found이므로 임의로 합격 판정하지 않는다.

## 6. 지식 기반·선택적 재검증에 구체적으로 무엇을 바꿀 것인가

### 6.1 신규 필드와 기존 데이터의 상태 구별

기존 보고서의 노출 원장 및 결정 기록에 다음을 추가하자는 설계 제안이다. 근거는 재고의 관측 한계, 다중명단의 식별 가정, 객체 중심 업무 로그 연구이다. https://arxiv.org/abs/2609.39397 ; https://doi.org/10.1093/biomtc/ujad028 ; https://doi.org/10.1016/j.is.2026.102766

| 객체 | 추가 필드 | 감사 의미 |
|---|---|---|
| exposure | offer_status, availability_reason, eligible_opportunity, requested_but_blocked | 미제공과 미사용 분리; 잠재 수요 후보 |
| observation_cell | exact/suppressed/capped/outage/expired/unknown, population_n, observed_n, lower_count, upper_count, cutoff, retention_policy_id | 집계 임계값의 정보 보존, 0으로 치환 금지 |
| capture_assumption | assumption_id, identification_model, channel_dependency, positivity_check, covariates, evidence_hash, valid_scope, invalidators | 식별 가정의 근거와 관측 적합도의 분리 |
| independent_audit | selection_probability, observation_unit, method, blind_label, reviewer, timestamp, disagreement, no_access_confirmed | 양성·음성·알 수 없음의 구분 |
| policy_trial | policy_version, action, assignment_probability, workflow_group, outcome_unit, outcome, alternative_version, mandatory_guard | 정책 평가와 사용 추정 분리 |
| trace_link | evidence_type=observed/inferred/conflict, source_version, object_id, event_id, mapping_rule, time_bounds | 누락 링크를 복구 후보와 실제 근거로 분리 |
| decision_snapshot | cutoff, threshold_version, loss_contract, bound_kind, bound_inputs, sequential_error_budget, evidence_digest, code_version | 과거 동일 결정 재구성 |
| audit_budget | expected_loss_reduction, audit_cost, next_sampling_rule, budget_remaining | 추가 감사의 선택 및 종료 |

모든 not found는 근거가 없거나 확인하지 못했음을 명시하는 별도 값이다. 합성 보완/모델 예측을 observed evidence로 저장하지 않는다.

### 6.2 변경 영향과 선택 검증 — 추적 링크도 검사 대상

이 변경에 대해 실제 또는 보수적으로 가능한 의존성 그래프를 $G^+$, 새 변경 노드의 집합을 $\Delta$라 하자. $Reach_{G^+}(\Delta)$는 이들에서 영향 전파 규칙에 따라 도달 가능한 노드(요구/테스트/리뷰/산출물 포함) 집합이다. 추정 링크를 사용하더라도 영향 후보에만 포함하고 검증 통과의 근거로는 사용하지 않는다. 아래 지표는 D104의 추가 정의이다.

$$
R_{\rm impact}=\frac{|T_{\rm sel}\cap T_{\rm oracle}|}{|T_{\rm oracle}|},\quad
P_{\rm impact}=\frac{|T_{\rm sel}\cap T_{\rm oracle}|}{|T_{\rm sel}|}.
$$

$T_{\rm sel}$은 선택적 검증 시험 집합, $T_{\rm oracle}$은 별도 완전 검증 또는 독립적인 영향 조사에서 확인된 필요 시험, 단위는 시험 건 또는 시험 ID(사전 정의). 분모 0은 not found. 미관측 접근이 있어도 관련 경로가 가능한 경우 $G^+$에 보수적으로 포함한다. 변경 후 모든 관련 근거의 버전 확인과 미검증 영향 검토가 끝나기 전에는 pass로 승격하지 않는다. 선택적 검증의 자동화는 불확실 이벤트 적합성 분석과 객체 링크 오류 연구에서 유추한 정책이며 논문이 D104의 영향 재검증 정확도를 검증한 것은 아니다. https://doi.org/10.1016/j.is.2021.101810 ; https://doi.org/10.1016/j.is.2026.102766

### 6.3 과거 결정 재현 감사

| 검사 | 조건 | 실패하면 |
|---|---|---|
| Source recovery | 당시 원자료의 URI, 버전·해시와 실제 접근 가능 여부 | 해시만 있고 원문이 없으면 '근거 없음/복구 불가' |
| Observation recovery | 당시 분모, 정책, 비공개 컷오프, 표본, 가용 범위를 재생 | 추정 구간이 재생되지 않으면 결정 검증 실패 |
| Policy recovery | 당시 비용표·임계값·필수 보호·코드 버전으로 라벨 재계산 | 최신 정책을 과거 결정에 소급하지 않음 |
| Evidence-current | 새 변경이 원래 관측/식별 가정/의존성에 미친 영향 확인 | 해당 기능군만 재감사하거나 범위 불명 시 확대 |
| Replay vs inference | 계산상 가능한 결정 후보와 확정된 기록을 분리 | 실제 과거 라벨을 추론으로 위조하지 않음 |

복구 지표 제안:

$$
RR_{\rm exact}=\frac{\#\{\text{원본·정책·계산·결정이 모두 재생된 감사 대상}\}}{\#\{\text{감사 대상으로 등록한 과거 결정}\}},
$$

$$
RR_{\rm possible}=\frac{\#\{\text{하나 이상의 양립 가능한 재구성 후보가 존재하는 감사 대상}\}}{\#\{\text{감사 대상으로 등록한 과거 결정}\}}.
$$

분모는 등록된 모든 결정(건), 원본 삭제나 권한 실패도 제외하지 않는다. 정확 복구와 가능 복구를 구분하고 분모 0은 not found. 추정이 맞아 보이는 경우라도 원본 결정 복구 실패를 숨기지 않는다. 근거: https://doi.org/10.1016/j.is.2021.101810 ; https://doi.org/10.1016/j.is.2026.102745 . 운영 수치와 두 비율의 현실 기준은 not found.

## 7. 근거 수준과 한계

| 수준 | 판단 |
|---|---|
| 확립된 결과 | 유한 관측 범위·검열의 부분식별, 조건부 식별 가정 하의 다중명단 추정, 조건을 만족하는 순차 신뢰구간, 알려진 행동 정책의 OPE. 수학적 결과와 적용 조건을 지킨 경우에 한정. https://doi.org/10.1093/biomtc/ujad028 ; https://doi.org/10.1214/20-AOS1991 ; https://proceedings.mlr.press/v139/karampatziakis21a.html |
| 실증된 타 산업 사례 | EHR의 직접 관찰 교정, ITAM의 멀티모달 업무 자료, 소매의 검열 주석, 스크린샷을 포함한 RPA 결정 재현. 해당 환경·측정 단위에서만 실증됨. https://doi.org/10.2196/38385 ; https://doi.org/10.1016/j.dib.2024.110716 ; https://arxiv.org/abs/2505.16319 ; https://doi.org/10.1016/j.is.2026.102745 |
| 조건부 또는 아직 검증되지 않은 주장 | ML의 누락 보완을 실제 업무 참값처럼 사용, 조건부 독립을 로그 적합도만으로 선택, 다른 산업의 회상률을 D104에 이전, 부분 로그만으로 미래 퇴역 손실 예측. 채택 근거 부족. https://doi.org/10.1093/biomtc/ujad028 ; https://arxiv.org/abs/2406.13264 |
| 2026 사전공개 연구 | Han 등 검열 수요 coverage 조건과 편향 SAA 연구. 유망하지만 외부 재현/정식 출판은 not found. https://arxiv.org/abs/2609.39397 |
| 본 보고서의 독자 계산 | 6개+6개 가상 도구에 5가지 마스킹; 구간 포함성, 퇴역·보류 변화 비교를 실제 실행. 실측값 아님. 동일 감사비용 기준 비교, 실제 현업 자료 외부 검증, 장기 퇴역 효과는 미수행/not found. |

조사 방식: Deep Research 미사용, 일반 웹 검색으로 재고 검열·간헐수요·식별 가정·이중강건성·시간 균일 추론·OPE·멀티모달 process mining·의료 감사 로그·2026 객체 중심 데이터 오류의 원전 검색. arXiv 공개 본문(식별 가정, 포획-재포획, CS, 불확실 이벤트, FreshRetailNet, 2026 재고 연구, WONDERBREAD), Fraunhofer 공식 자료 문서, JMIR 공개 본문, PMLR 및 NeurIPS 공식 출판 페이지, 대학 연구 포털과 저자 데이터 카드를 읽었다. 일부 출판사 페이지(AAAI, ScienceDirect, Wiley/Taylor & Francis), PMC 재접근 및 Figshare/Zenodo는 접근 제한이 있어 확인 가능한 초록·검색 본문·공개 원문·공식 자료 페이지의 범위로 제한하였다. 제한된 논문에 대해 원문 전체를 완독했다고 주장하지 않는다. 실제 공개 원시 데이터 다운로드 및 독립 영상 판독은 미실행이다. 합성 비교는 실제 JS 코드 실행 결과이다. not found는 이 조사에서 검증 가능한 자료/수치를 찾지 못했다는 뜻이다. 체계적 문헌고찰의 전 데이터베이스 검색·PRISMA 절차는 수행하지 않았다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 출처 매핑

| 권고 | 바뀌는 것 | 근거 URL |
|---|---|---|
| A01 | 사용, 제공 시 잠재 수요, 퇴역 손실을 서로 다른 추정량으로 기록 | https://doi.org/10.1111/poms.13326 ; https://doi.org/10.1609/aaai.v37i8.26113 |
| A02 | SUPPRESSED/CAPPED/OUTAGE를 0이 아닌 관측 제약으로 저장하고 감사 예산을 배정 | https://doi.org/10.1002/nav.22211 ; https://arxiv.org/abs/2609.39397 |
| A03 | 노출과 간헐 수요의 발생·크기·감소 추세를 분리; 미관측 기간의 0 업데이트 금지 | https://doi.org/10.1080/00207543.2023.2199435 |
| A04 | 포획-재포획의 식별 가정을 버전 있는 근거로 남기고 의존성 감도 표를 첨부 | https://doi.org/10.1093/biomtc/ujad028 ; https://arxiv.org/abs/2101.09304 |
| A05 | 겹침·공변량 조건이 입증된 기능군만 비모수/이중강건 포착 모형 적용 | https://doi.org/10.1080/01621459.2023.2187814 ; https://arxiv.org/abs/2104.14091 |
| A06 | 반복 감사·판 상태 변경에 순차 오류 예산과 안전 관문 적용 | https://doi.org/10.1214/20-AOS1991 ; https://proceedings.mlr.press/v139/karampatziakis21a.html |
| A07 | 가역적 대체 정책의 별도 배정확률·실패·비용 장부 및 손실 상한 검사 | https://doi.org/10.1609/aaai.v37i8.26113 ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/9379ea6ba7a61a402c7750833848b99f-Abstract-Conference.html |
| A08 | 영상/센서/시스템 로그가 분리된 Solve4X 및 영상/SOP/행동 로그의 WONDERBREAD로 외부 홀드아웃 설계 | https://doi.org/10.1016/j.dib.2024.110716 ; https://doi.org/10.6084/m9.figshare.25246291 ; https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ ; https://arxiv.org/abs/2406.13264 |
| A09 | 독립 관찰로 기능·활동 시간·미관측 행위를 각각 검증하고 의료 수치를 직접 이전하지 않음 | https://doi.org/10.2196/38385 ; https://doi.org/10.1055/a-2698-0841 |
| A10 | 검열이 있는 공개 자료에서 자연 누락 참값의 부재를 밝히고 비검열 구간의 마스킹으로 재현 | https://arxiv.org/abs/2505.16319 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K |
| A11 | 이벤트뿐 아니라 요구·검증·리뷰·산출물의 객체 연결 품질을 감사; 추론 연결은 별도 상태 | https://doi.org/10.1016/j.is.2026.102766 ; https://doi.org/10.1016/j.is.2021.101810 |
| A12 | 소스 복구, 정책 재계산, 현재 유효성, 가능한 복원을 별도 검사 | https://doi.org/10.1016/j.is.2026.102745 ; https://doi.org/10.1016/j.is.2021.101810 |
| A13 | 누락·비공개·장애 홀드아웃에서 FR/CR/보류/감사 비용을 모두 보고; 실제 임계값 확정 전 자동 퇴역 금지 | 본 보고서 §5 실행 코드와 표; 방법의 배경 https://doi.org/10.1093/biomtc/ujad028 ; https://doi.org/10.1002/nav.22211 |
