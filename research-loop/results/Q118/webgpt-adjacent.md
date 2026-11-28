# Q118 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q118 추가 연구 — 도크와 차량의 공동 병목, 진입 제어 및 의사결정 중심 예측

- 조사일: 2026-11-29 (KST).
- 범위: 자동차 인바운드 자체의 일반 조사 반복이 아니라, 전기차 공유·충전망, 공항 슬롯 및 지상 관제, 의료 예약, 항만, 도로 교통 제어, 생산 데이터 분석, 경제학 및 통계·기계학습에서 2021–2026년에 발표된 연구의 전이 가능성을 평가한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q118/webgpt.md (읽은 blob SHA: 4030c3bae19c4f92633ef9065d4b507694281bf3). 기존 보고서의 제목, 내용 및 URL 목록을 확인했다. 기존의 Little 법칙, 활성기간법, D/U/F 요인실험, 도크 배정 MILP/CP-SAT, 고정·동적 TAS, CRN 및 완료 지각 장부의 상세한 일반론을 반복하지 않는다. 아래의 추가 자료는 그 보고서 URL 목록에 없는 자료를 중심으로 선정했다.
- 증거 표기: **[정립]** 정의·수학적 귀결 또는 명시된 가정하의 이론, **[논문]** 특정 연구의 모형/실험 결과, **[현장]** 실제 운영에서의 보고 결과(반드시 무작위 대조시험은 아님), **[제안]** 우리 판에 대한 신규 설계, **[not found]** 이번 조사로 확인하지 못한 사실.
- 접근 한계: 일반 웹 검색으로 출판사 초록 및 노출된 본문, 저자 공개본, 정부기관 원문 및 코드·데이터 문서를 조사했다. 일부 Elsevier, Wiley/SAGE, MDPI 등의 직접 열기에 접근 제한이나 캐시 오류가 있었으므로 보이는 출판사 초록/본문 범위 이상으로 세부 수치나 모델을 재구성하지 않았다. Deng 등의 arXiv 공개 텍스트, Hagedorn 등의 Springer 원문, NASA 공식 페이지, NeurIPS 초록 및 공개 데이터·코드 문서를 열어 확인했다. PDF 표의 세부 수치를 독립적으로 추출하지 않았다. 외부 데이터나 소프트웨어를 다운로드하여 실험을 재실행하지 않았으며, 우리 판의 엔진 코드와 실제 원시 계측도 실행 검증하지 않았다. 문헌과 제안식은 분리한다. 2026년 문헌은 확인한 범위이며 연말의 모든 연구를 망라한다는 뜻이 아니다.

## 0. 결론: 용량을 더하는 문제와 차량을 되돌려 받는 문제를 통합하라

이웃 분야가 기존 Q118에 더하는 가장 중요한 아이디어는 **도크를 트럭과 경쟁하는 별도의 용량으로만 보지 않고, 운반 자원인 차량을 다시 사용할 수 있게 해 주는 재순환 시스템의 서비스 노드로 보는 것**이다. 전기차 공유망에서 충전 시설이 차량을 붙잡아 두는 현상은 도크에서 하역을 기다리는 트럭과 구조적으로 같다. Deng, Gupta, Shroff(2022)는 한정된 충전기 수와 차량 수를 폐쇄형 대기망 안에서 함께 결정했다. 충전기 추가로 필요한 차량 수를 줄이고 차량 가용성을 높일 수 있다는 모형 결과가 보고되어 있다. https://doi.org/10.1016/j.ifacsc.2022.100210 ; 저자 공개본 https://arxiv.org/abs/2007.06687

공항 지상 관제는 또 다른 중요한 차이를 보여 준다. 비행기를 활주로 대기열에 먼저 보낼 필요 없이 적정 시점까지 게이트에서 대기시키면, 반드시 활주로의 물리 용량을 늘리지 않더라도 엔진 가동과 연료 사용을 줄일 수 있다. NASA ATD-2 현장 시연(2017–2021, 2021–2022년 발표)의 핵심 메커니즘 중 하나다. https://www.nasa.gov/news-release/nasa-transfers-air-traffic-management-tool-updates-to-faa/ ; https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/

따라서 우리 판에는 다음 다섯 가지를 추가할 것을 제안한다.

1. 트럭 수와 도크/하역 슬롯 수를 공동으로 변화시키는 **서비스 등고선**을 만든다. 한 점의 용량 민감도뿐 아니라 차량의 도크 대기 포획과 재회전 시간을 본다.
2. 물리 용량이 일정할 때 예약이 유효한 이유를 **대기 장소 변경, 도착 분산, 실제 작업 자원 공유 개선, 유휴 차량 회수**로 분해한다. 현장 대기만 줄인 정책은 따로 표시한다.
3. 시설별 명목 예약량 대신 시간대별·작업군별 **실행 가능한 서비스 용량 영역**을 만든다. 불확실한 용량과 급한 수요에 대해 확률적 여유 또는 재예약을 적용한다.
4. 병목 진단의 정답을 시뮬레이터 개입에서 얻고, 운영 시점의 데이터로 그 정답을 예측한다. ETA/분류 정확도보다 실제로 선택한 조치의 손실(regret)을 평가한다.
5. 고정 수요·동일 자원 조건에서 운용이 개선되는지를 보되, 재예약 실패·운송 지연·미완료 주문을 포함하고 홀드아웃에서 반증한다.

위 다섯 항목은 전이 가설이지 우리 판의 검증된 성능이 아니다. 관련 근거: 폐쇄망 https://arxiv.org/abs/2007.06687 ; 공항 동적 용량 https://doi.org/10.1016/j.cie.2021.107480 ; 항만 강건 예약 https://doi.org/10.1016/j.tre.2024.103495 ; 의사결정 중심 학습 https://doi.org/10.1287/mnsc.2020.3922 .

### 0.1 내부 계측이 제기하는 구체적 가설

프로젝트 내부 브리프(2026-11-28, 외부 URL: not found)는 Leipzig에서 29대, 15 시드 짝의 빈 복귀 제거 정책에 대해 정시율 +3.06%p(보고 구간 +2.07~+4.11%p), 총비용 +3.27%(−2.31~+8.82%), 빈 복귀 차량시간 비율 24.56%에서 거의 0%, 유휴 트럭이 없는 틱 비율 90.35%에서 90.16%, 도크 대기 약 1.7배를 보고한다. 이 숫자는 실물 BMW 공장의 계측치가 아니며 원시 로그·분모·신뢰구간 산출 방식은 이번에 검증하지 않았다.

이 수치로부터 결론을 내리는 대신 다음을 구별한다.

| 경쟁 가설 | 관측될 수 있는 징후 | 구별하는 신규 검사 |
|---|---|---|
| 차량 부족 | 대기 제거 후에도 합법적·호환 가능한 차량 부족 | 회전 시간과 주문의 차량 배차대기, 서비스 등고선의 차량 방향 기울기 |
| 도크·팀의 차량 포획 | 차량 수를 늘려도 대기 차량이 함께 늘어남 | 기존 차량의 포획시간 감소가 증차 효과를 대체하는지 |
| 도착 파동/호환성 | 총 문 여유와 특정 시간·문군 과부하가 공존 | 시간대별 용량 영역, 유입 분산과 문 유연성 실험 |
| 하류/생산 병목 | 하역 완료가 늘어도 조립 배치 시작이 늘지 않음 | 품목 보완관계·재고 투입·다음 배치까지 연결된 개입 효과 |
| 관측·장부 착시 | 기존 완료 지각비용과 경계보정 지각비용이 반대 방향 | 두 장부와 고정 OTIF 분모의 동시 평가 |

[제안] 단순히 1.7배를 도크 서비스시간 증가나 물리 문 부족으로 해석하지 않는다. 방문 수가 달라진 결과인지, 방문당 대기 증가인지, 관측기간 내 합계인지 먼저 검증해야 한다. 이 구분의 구조적 근거는 폐쇄망 분석 https://arxiv.org/abs/2007.06687 및 강건 예약 https://doi.org/10.1016/j.tre.2024.103495 이다.

## 1. (a) 운영적 정의 — 네트워크 상태, 의사결정, 정보 경계

### 1.1 이웃 분야의 자원 대응표

| 이웃 분야 | 제한된 서비스 자원 | 재사용되는 이동 자원/대기 개체 | 우리 판과의 대응 및 차이 | 원문 |
|---|---|---|---|---|
| 전기차 공유 | 충전기·충전 서비스시간 | 일정 수의 차량 | 도크에서 차량 포획; 고객이 차량 없으면 떠나는 원 모델과 달리 부품 요청은 미완료로 남음 | https://doi.org/10.1016/j.ifacsc.2022.100210 |
| 공항 | 활주로·게이트·지상 관제 | 항공기/항공편 | 공장 진입 제어와 차량 회전; 항공 안전 분리거리·공역 제약은 직접 전이 불가 | https://doi.org/10.1016/j.cie.2021.107480 ; https://www.nasa.gov/centers-and-facilities/ames/what-is-the-airspace-technology-demonstration-2/ |
| 병원 | 의사·검사장비·진료실 | 환자 예약 | 예약취소·지연과 재예약; 자동차 부품의 납품 의무를 환자 노쇼처럼 삭제하면 안 됨 | https://doi.org/10.1007/s10729-023-09643-6 |
| 항만 | 게이트·야드 블록·하역장비 | 컨테이너 트럭 | 물리 서비스 용량과 예약량 연동; 생산 BOM/라인 결품 비용은 별도 | https://doi.org/10.1016/j.tre.2024.103495 |
| 교통 제어 | 신호 현시·하류 저장공간 | 유입 차량 | 하류 포화 시 유입 억제; 교차로 최대 안정성 정리를 그대로 적용할 수 없음 | https://doi.org/10.1111/mice.13144 |
| 제조 데이터 | 작업장·기계·버퍼 | 공정 작업 | 순간 병목과 납기 위험; 물류와 생산 간 네트워크 연결을 확장해야 함 | https://doi.org/10.1016/j.jmsy.2021.07.016 |

### 1.2 결정 단위 및 정보 계약 [제안]

기존 보고서의 시간 기록을 재사용하되, 다음 상태를 추가한다. 의사결정 시각 $t$에 사용할 수 있는 정보 집합 $\mathcal I_t$에는 그때까지의 실제 상태와 예측 생성 시각이 $t$ 이하인 예측만 포함한다.

- 차량 $v$: 위치, 적재, 다음 확정 방문, 운전자 가용/휴식 상태, 트랙터와 트레일러 분리 여부, 다음 합법적 배차 가능 시각의 예측 분포.
- 시설 $p$: 호환 문별 점유, 하역 팀·장비 캘린더, 적치 여유, 접근/야드 대기, 예정 도착과 예약 버전, 미할당 서비스 작업량.
- 운송 요청 $i$: 최초 준비시각, 출발/도착 가능한 시간 범위, 이동시간 예측 분포, 품목/수량, 다른 부품과의 결합 여부, 생산 투입 시점 및 결품 영향의 예측.
- 예약: 변경 가능한 마지막 시각, 이미 출발했는지, 확정/가예약/취소/미도착/재예약, 해당 변경이 타 방문에 주는 영향.
- 결정: 배차 유지/출발 유보, 예약 제안/확정/취소/재예약, 호환 문 선택, 하역 순서 변경. 모든 후보는 실제 하드 제약 검사 후에만 실행 가능하다.

외부 방법의 근거: 관측된 노쇼 이후 재계획 https://doi.org/10.1007/s10729-023-09643-6 ; 위치 정보 기반 조기·지연 도착 분류 https://doi.org/10.1016/j.simpat.2023.102747 ; 공유 자원·용량의 재계획 https://doi.org/10.1016/j.tre.2024.103495 . 우리 판의 완전정보 상태를 그대로 정책에게 노출하는 것은 허용하지 않는다.

### 1.3 병목이라는 말의 세 가지 의미 [제안]

- **물리 병목**: 주어진 실행 가능한 계획과 자원 수준에서 작업을 수행할 실제 능력의 제약.
- **운영 병목**: 물리 용량은 있지만 도착 시점 불일치, 예약, 문 호환성의 사용 방식, 배차 또는 자원 공유 규칙으로 발생한 제약.
- **경제 병목**: 일정한 개선 예산에서 가장 큰 네트워크 서비스 가치의 개선을 얻을 수 있는 지점. 물리 병목이 있다고 항상 증설이 경제적인 것은 아니다.

용량 추가와 정책 변경을 섞어서 진단하면 위 의미를 구별할 수 없다. 이 구분은 본 보고서의 운영적 정의이며, 차량–충전기 공동 최적화 https://doi.org/10.1016/j.ifacsc.2022.100210 및 공항의 가변 용량 배정 https://doi.org/10.1016/j.cie.2021.107480 에서 착안했다.

## 2. (b) 방법 1 — 폐쇄형 차량 대기망과 용량 대체성

### 2.1 전기차 공유망 연구

Yuntian Deng, Abhishek Gupta, Ness B. Shroff(2022), “Fleet sizing and charger allocation in electric vehicle sharing systems”, IFAC Journal of Systems and Control 22, 100210. https://doi.org/10.1016/j.ifacsc.2022.100210 ; 저자 공개본(2020) https://arxiv.org/abs/2007.06687 .

[논문] 원 연구는 차량 총량이 일정한 BCMP 폐쇄 대기망을 사용한다. 출발 노드, 제한된 서버 수의 충전 노드, 이동에 해당하는 무한 서버 노드로 구분한다. 수요와 충전 자원의 위치에 따른 차량 가용성, 차량 수, 충전기 수, 이익을 공동 분석한다. 저자 공개본의 수치실험은 60노드 도시 네트워크를 다룬다. 특정 모형에서 추가 충전기가 차량 필요량을 줄일 수 있고, 충전시간 변동성이 크면 하나의 빠른 충전기보다 두 개의 느린 충전기가 유리한 경우도 제시한다.

**전이할 것**: 도크 처리속도/문 수/팀 수를 차량 회전과 함께 고려하고, 적은 수의 고속 서비스 자원과 많은 저속 병렬 자원의 차이를 평균 서비스시간뿐 아니라 분산까지 포함해 비교한다.

**전이하지 않을 것**: 원 연구의 차량이 없을 때 고객이 다른 교통수단을 선택해 사라지는 수요 손실 가정, 정상상태 분포 및 이익의 오목성 정리를 우리 판에 그대로 적용하지 않는다. 미납품 주문의 지속, 유한기간, 복합 BOM, 휴식시간, 고정 예약, 비정상 도착, 차량 위치의 제약이 다르다. 우리 판의 이익 함수가 오목한지: not found.

### 2.2 축약된 순환망과 유한기간 차량 보존

[정립/정의에서 유도] 차량을 매 틱 상호배타적 상태로 분해하면, 고정 보유 차량 $N$에 대해 다음이 성립한다.

$$
N=N_{\mathrm{run}}(t)+N_{\mathrm{load}}(t)+N_{\mathrm{dockwait}}(t)+N_{\mathrm{unload}}(t)+N_{\mathrm{rest}}(t)+N_{\mathrm{other}}(t)+N_{\mathrm{available}}(t).
$$

$N_j(t)$는 상태 $j$의 차량 대수. 합법적 휴식과 도크 대기가 겹치면 한 상태로 중복 없이 계산하고 보조 플래그로 중첩을 기록한다. 도크 대기 해소만으로 회수되는 차량인지 판단할 때는 휴식 또는 다른 하드 제약이 독립적으로 남는지 따로 확인한다. 트레일러만 대기하면 트랙터는 포획 차량에서 제외한다.

단순 진단 모델에서 차량 한 대가 평균 $Z$틱의 도크 외 순환시간을 거치고, 순환 1회마다 동일한 문 서비스 $p$틱을 정확히 한 번 요구하며, 문 수 $m$이 일정할 때 정상적 순환 처리율의 상한은

$$
X(N,m)\le \min\left(\frac{N}{Z+p},\frac{m}{p}\right).
$$

$X$ [순환/틱], $Z$ [틱/순환], $p$ [문-틱/순환], $m$ [문], $N$ [차량]. 첫 항은 차량시간 보존, 둘째는 문시간 보존에서 나온다. 이것은 대기나 동기화 손실을 무시한 상한이지 실제 DES의 예측식이 아니다. 유한기간에 시작/종료 경계가 완전한 순환을 자르므로 단순 정상상태식 대신 개별 차량·문 시간 보존을 검산한다. 근거가 되는 폐쇄망의 모델링 관점: https://arxiv.org/abs/2007.06687 .

[제안] 여러 시설의 방문 수 $v_j$ [시설 방문/기준 순환], 평균 서비스 $p_j$ [자원-틱/방문], 유효 동질 서버 $m_j$에 대해 다른 제약을 무시한 시설별 상한 $m_j/(v_jp_j)$를 계산하되, 방문 구성이 정책에 의해 바뀌면 각각 재계산한다. 작업자/장비가 공동으로 요구되면 자원별 상한을 각각 적용한다. 각 상한 중 최소가 낮다고 그것을 확정 병목으로 표시하지 않는다.

예시(인공 입력, 문헌 실측 아님): $Z=90$, $p=30$, $m=2$, $N=12$라면 차량 상한 0.10, 문 상한 약 0.0667 순환/틱이다. 차량을 12→16대로 늘려도 문 상한은 그대로이나, 문을 2→3개로 늘리면 상한이 0.10이 된다. 반대로 $N=4$이면 차량 상한 약 0.0333이므로 문 증설은 상한을 바꾸지 않는다. 실제 결과가 상한에 가까운지는 DES로 확인한다. 인공 입력 숫자의 외부 실측 근거: not found(의도적으로 만든 검산 사례).

### 2.3 차량 대체 등고선과 비용 경계 [제안]

기존 D/U/F 완화 실험을 확장하여 자원 조합을 격자로 계산한다. $n$은 차량 수, $d$는 물리 문 수/시설별 벡터, $u$는 하역 팀 수준, $\pi$는 고정 정책, $L_s$는 시드 $s$의 서비스 손실(정지+경계보정 지각), $C_s$는 전체비용.

$$
g(n,d,u;\pi)=E_s[L_s(n,d,u;\pi)].
$$

$$
n^*(d,u)=\min\{n:\ E_s[L_s]\le L_{\max},\ E_s[OTIF_s]\ge r_{\min},\ \text{hard constraints pass}\}.
$$

$L_{\max}$ [비용단위/런], $r_{\min}$ [0–1]은 사전 봉인된 판정 기준이다. 해당 격자점이 없으면 infeasible, 불확실성이 크면 판정 보류로 기록한다. 도크 $d$를 $d'$로 바꾼 차량 대체량은

$$
\Delta n_{\mathrm{sub}}=n^*(d,u)-n^*(d',u).
$$

이는 평균 대기 차량 수와 다른 지표다. 동일 서비스 수준을 충족하는 데 필요한 최소 차량 조합의 차이이며, 정책·시드 분포·비용 계약에 조건부이다. 도크에 묶인 평균 트럭이 2대라고 2대를 매각할 수 있다는 뜻은 아니다.

추가 자원 비용 $K(n,d,u)$를 별도로 모형화하고 같은 서비스 기준에서 $E[C_s]+K$의 비지배 점을 비교한다. $K$를 이미 전체비용에 부과했다면 이중 계상하지 않는다. 시설 확장비, 팀 임금, 차량비의 실제 값: not found. 확보 전에는 기술적 대체성까지만 판정한다.

이 방법은 Deng 등 2022의 차량·충전기 공동 설계에서 전이한 제안이다. https://doi.org/10.1016/j.ifacsc.2022.100210

### 2.4 경제학의 혼잡 외부효과와 차량 증가의 비단조성

Jintao Ke, Xiqun (Michael) Chen, Hai Yang, Sen Li(2022), Transportation Research Part E 166, 102887, “Coordinating supply and demand in ride-sourcing markets with pre-assigned pooling service and traffic congestion externality”. https://doi.org/10.1016/j.tre.2022.102887 .

[논문] 승차 공유와 일반 호출을 함께 고려한 균형 모형에서 차량 수 증가가 처음에는 평균 체류시간을 줄이지만 혼잡이 심해지는 영역에서는 오히려 늘릴 수 있는 비단조 관계를 도출했다. 자동차 부품 트럭의 실제 도로 혼잡이 이와 동일하다는 실증은 not found.

[제안] 배차 후보 $a$가 유발하는 자기 운송비 $C_{\rm own}(a)$와 다른 요청의 추가 대기/결품 손실 $\Delta L_{\rm others}(a)$를 구별한다. 둘을 중복 부과하지 않는 범위에서 후보의 한계 사회적 비용을 $C_{\rm own}(a)+\Delta L_{\rm others}(a)$로 해석한다. 이 가격은 내부 배차의 기회비용이지 외부 운송사에 청구하는 요금이 아니다. 동일한 물량을 대상으로 하지 않는 가격 정책은 우리 판에서 수요를 제거하는 인위적 편법이 된다.

Yunhan Zheng, Patrick Meredith-Karam, Anson Stewart, Hui Kong, Jinhua Zhao(2023), Transportation Research Part A 170, 103639, Chicago 혼잡 요금의 차분의 차분 추정은 호출 승차/하차 건수 감소(7.1%, 7.7%)와 공간적 이질성을 보고한다. https://doi.org/10.1016/j.tra.2023.103639 . 이는 가격이 자율적인 고객 행동을 바꾼 사례로서 우리 판의 납품량 감소를 허용하는 근거가 아니다. 전이할 것은 외부효과의 계측과 이해관계자별 부담 추적뿐이다.

## 3. (b) 방법 2 — 공항 슬롯, 지상 대기 제어, 도로의 유출입 조정

### 3.1 명목 슬롯이 아니라 용량 영역

W. L. Cheung, R. Piplani, S. Alam, L. Bernard-Peyre(2021), “Dynamic capacity and variable runway configurations in airport slot allocation”, Computers & Industrial Engineering 159, 107480. https://doi.org/10.1016/j.cie.2021.107480 .

[논문] 싱가포르 Changi 자료를 이용한 전략적 시간창 배정 연구로, 활주로 운용 형태에 따라 도착/출발을 처리하는 용량 조합이 달라짐을 고려한다. 15분 슬롯, 혼합 운용과 분리 운용 비교에서 기존 시설이 20% 증가한 수요를 수용할 수 있는 모형 사례 및 원 슬롯 대비 항공편 변경 수 79.6% 감소가 보고되었다. 그 값은 해당 구성·수요·시뮬레이션 및 최적화의 결과이지 우리 도크의 기대 개선폭이 아니다.

[제안] 도크를 유형별 업무 $k$ (일반 부품, 대형·특수 하역, 빈 용기 회수 등 실제 호환성에 따른 분류)에 대해, 한 시간창 $h$에 실행 가능한 방문 수 벡터 $y_h=(y_{kh})$의 집합으로 표현한다.

$$
\mathcal C_h(S_h)=\{y_h\in\mathbb Z_+^K:\ \exists x\ \text{such that}\ Ax\le b_h(S_h),\ Bx=y_h,\ x\ge 0\}.
$$

$x$는 문/팀/작업 시간에 대한 적법한 배정 결정(정수 또는 바이너리 포함), $A$는 자원 점유·호환성·비중첩 제약, $b_h$는 실제 가용 자원-틱과 잔여 저장공간, $B$는 배정에서 완료/수용 방문 수를 집계하는 행렬이다. 시간 경계를 넘는 작업은 이월 점유를 차감한다. $S_h$는 관측된 상태. 이 식은 우리 판용 표현이며 공항 논문의 식을 그대로 옮긴 것이 아니다.

모든 종류를 합쳐 한 시간에 트럭 10대라는 단일 예약 상한은, 10건 모두 특수 문을 요구하는 상황에 안전한 상한이 아닐 수 있다. 예약 허용량을 $\mathcal C_h$ 내부에 두는 것이 핵심이다. 문 유연성은 물리적 호환성이 확인된 경우만 변경한다. IATA의 공식 슬롯 설명도 기존 용량을 시간적으로 배분하는 것과 용량 자체의 개선을 구별한다. https://www.iata.org/en/programs/ops-infra/slots/

### 3.2 ATD-2 — 기다리는 장소와 서비스의 총손실을 구별

NASA, Airspace Technology Demonstration 2(ATD-2) 현장 시연. 2021년 기술 이전 발표, 2022년 결과 개요. https://www.nasa.gov/news-release/nasa-transfers-air-traffic-management-tool-updates-to-faa/ ; https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/ ; https://www.nasa.gov/centers-and-facilities/ames/what-is-the-airspace-technology-demonstration-2/

[현장] Charlotte Douglas 공항에서 지상 교통 흐름, 출발 타이밍 및 관제 정보 공유를 결합했다. 2021년 9월까지 NASA는 누적 100만 갤런 이상 연료 절감과 약 933시간 항공편 지연 절감을 보고했다. 2022년 개요는 Dallas/Fort Worth·Dallas Love Field의 더 작은 시험에서 효과 산정 조건을 충족한 84개 항공편에 대해 7,000갤런 이상 및 지연 24시간 절감을 보고한다. 기관이 산정한 누적 효과이며 무작위 시험의 상대 절감률이 아니다. 모든 참여 항공편의 분모 및 동일 반사실 조건의 비율: not found.

[제안] 우리 판의 운송 요청 $i$에 대해 대기 위치별 시간과 비용을 다음처럼 계산한다.

$$
W_i^{\rm total}=W_i^{\rm origin}+W_i^{\rm roadhold}+W_i^{\rm yard}+W_i^{\rm door}+W_i^{\rm crew},
$$

$$
C_i^{\rm wait}=\sum_{\ell}c_{\ell}W_{i\ell}.
$$

$W_{i\ell}$ [틱]은 요청의 최초 준비 이후 실제로 발생한 서로 중복되지 않는 위치/이유별 대기; $c_\ell$ [비용단위/틱]은 해당 대기가 발생시키는 물리적 차량·작업자 기회비용/연료비 등의 한계 비용이다. 고정 차량 비용은 기존 장부에 한 번만 반영한다. 한 차량의 여러 화물에 동일 임금을 중복 귀속하지 않도록 차량 기준 비용과 요청 기준 지연을 분리한다.

기대할 수 있는 결과는 (1) 차량을 배차하기 전에 출발을 유보하여 아직 다른 작업에 차량을 활용하거나 (2) 이미 배차한 차량의 불필요한 현장 대기·공회전을 줄이는 것이다. 후자는 차량의 다른 업무 투입이 불가능하면 차량 대체량을 창출하지 않을 수도 있다. 공항 게이트 대기도 다른 항공편의 게이트 사용을 제약할 수 있듯, 우리 판에서 출발지 적치·도크·차량을 붙잡아 두는 비용도 남는다.

### 3.3 피드백 제어와 spillback 방지

Hao Liu, Vikash V. Gayah(2022), “A novel Max Pressure algorithm based on traffic delay”, Transportation Research Part C 143, 103803. https://doi.org/10.1016/j.trc.2022.103803 .

Yu Han, Zhe Han, Fan Ding, Fuliang Li, Hao Wang, Xingmin Wang(2024), “Field-tested signal controller to mitigate spillover using trajectory data”, Computer-Aided Civil and Infrastructure Engineering 39(9), 1354–1369. https://doi.org/10.1111/mice.13144 .

[논문/현장] Liu와 Gayah는 링크의 차량 수 대신 지연을 사용하는 Max Pressure 변형을 분석하고, 원 알고리즘의 최대 안정성 성질을 해당 모형에서 보존한다고 보고한다. Han 등은 상·하류 대기열 추정으로 spillover 위험을 구성하고, 과도한 대기열의 유입을 낮추고 유출을 늘리기 위해 선형 이차 최적화 제어를 사용했다. 시뮬레이션에서 연결 차량 비율 5%까지의 조건을 다루었으며, 베이징 공항 주변 13개 교차로의 실제 시험에서 두 spillover 지표의 개선을 보고했다. 지표의 정확한 개선률 및 우리 물류에 대응하는 효과크기: not found.

[제안] 아래는 교통 압력 제어의 직관을 가져온 우리 시설 진입 제어식이지 해당 논문의 원식이 아니다. 시설 $p$의 작업군 $k$별 미처리 서비스 작업량 $Q_{pk}(t)$ [예상 서비스-틱], 이번 창에 도착할 작업량 $A_{pk}(t)$ [서비스-틱], 실제 완료 작업량 $S_{pk}(t)$ [서비스-틱]을 정의한다.

$$
Q_{pk}(t+1)=[Q_{pk}(t)+A_{pk}(t)-S_{pk}(t)]_+ .
$$

부분작업의 잔량은 다음 창으로 이월하며, 이동 중인 차량을 현재 큐와 중복 계산하지 않는다. 유입을 제어하는 점수의 예:

$$
\mathrm{score}_i(t)=\widehat V_i(t)
 -\lambda_p(t)\widehat p_i(t)
 -\eta\,\widehat B_i(t)
 -\kappa\,\widehat C_i^{\rm change}(t).
$$

$\widehat V_i$ [비용단위]는 해당 방문의 결품 방지 예상가치, $\lambda_p$ [비용단위/서비스-틱]는 혼잡 기회비용, $\widehat p_i$ [서비스-틱]는 예상 점유량, $\widehat B_i$ [비용단위]는 하류 저장/다음 운송 막힘에 따른 예상 손실, $\widehat C_i^{\rm change}$ [비용단위]는 이미 예약된 일정 변경의 실제 비용 또는 사전 정한 페널티, $\eta,\kappa$는 무차원 가중치. 가장 단순한 제어기는

$$
\lambda_p(t+1)=[\lambda_p(t)+\gamma(\widehat Q_p(t)-Q_p^{\rm target})]_+ .
$$

$\gamma$ [비용단위/서비스-틱²]는 조정률, $Q_p^{\rm target}$ [서비스-틱]은 안전한 목표 잔량. 두 값은 훈련 실험에서 선택하며 실공장 검증치: not found. 가격을 무한히 올려 모든 주문을 지연시키는 정책을 방지하고, 실질적인 납기 위험과 기아 방지(aging), 이미 확정된 차량의 안전한 동작, 하드 제약에 우선권을 둔다.

예약을 너무 자주 변경하는 chattering을 막기 위해 변경 가능 창, 최소 유지 기간, 동일 예약의 변경 횟수를 제한한다. 제어가 동적으로 진입량을 조절해도 트럭을 삭제하거나 납품 요구를 숨길 수 없다. Max Pressure의 안정성 정리를 이 판의 비용 또는 8.6일 유한기간 납기 보장으로 사용할 수 없다. 생산 배치의 AND 관계(모든 필수품목), 시간창, 차량 휴식과 비선형 결품 비용이 원 모형과 다르기 때문이다.

## 4. (b) 방법 3 — 의료 예약 및 항만의 불확실성 하 재예약

### 4.1 의료의 당일 동적 예약

Aditya Shetty, Harry Groenevelt, Vera Tilson(2023), “Intraday dynamic rescheduling under patient no-shows”, Health Care Management Science 26(3), 583–598. https://doi.org/10.1007/s10729-023-09643-6 ; 미국 NLM 서지 및 초록 https://pubmed.ncbi.nlm.nih.gov/37428303/ .

[논문] 노쇼를 관측한 뒤 뒤따르는 예약을 조정하는 MDP와 원자적 행동을 이용한 대체 계산법을 제안한다. 문헌 기반 매개변수의 수치연구에서 정적 일정 대비 기대비용 15% 감소를 보고했다. 환자 대기, 서비스 제공자의 유휴와 초과근무가 고려된 비용이며 실제 자동차 작업지시 비용이나 물리 도크 증설 효과는 아니다.

[제안] 우리 재예약 문제를 유한기간 의사결정 시점 $\tau=0,\ldots,T$의 상태 $s_\tau$와 실행 가능 행동 $a$에 대해 표현한다.

$$
V_\tau(s)=\min_{a\in A(s,\mathcal I_\tau)}
 E[g_\tau(s,a,\xi_\tau)+V_{\tau+1}(S_{\tau+1})\mid s,a],
\qquad V_T(s)=g_T(s).
$$

$\tau$는 실제 틱과 구분되는 사건/재계획 번호, $\xi_\tau$는 관측 전 불확실한 도착·서비스·고장·수요, $g_\tau$는 해당 구간의 증가비용, $g_T$는 종료 시 미처리 상태의 일관된 평가, $A$는 합법 운행, 호환성, 용량 및 확정 예약 제약을 만족하는 집합이다. 전체 상태공간 MDP가 계산 가능하다는 보장은 없다. 실제 구현은 도착예측 변화나 문 종료처럼 가치 있는 사건에만 제한된 후보를 만들고, 직전 실행 가능 계획으로 복귀할 수 있는 작은 국소 재계획부터 시작한다.

예약창을 놓친 차량은 노쇼로 삭제하지 않고 대기/재예약 작업으로 남긴다. 노쇼 분포, 지연 허용 정책과 예외 처리의 실제 우리 판 분포: not found. 의료의 overbooking을 가져오기 전에 모든 예약이 도착하는 경우에도 하드 용량을 넘지 않는 실행 가능 대기·재예약·출발 유보 경로를 마련해야 한다. 동일 분의 환자 여러 명에게 시간 약속을 주는 과예약은 물리적으로 동시 하역할 수 있다는 뜻이 아니다.

### 4.2 항만의 2단계 강건 최적화

Shuqin Li, Shuai Jia, Yi Tao, Xudong Lin(2024), “Gate appointment design in a container terminal: A robust optimization approach”, Transportation Research Part E 184의 article 103495. https://doi.org/10.1016/j.tre.2024.103495 (권수의 독립 확인은 not found; 논문 식별은 DOI 및 article 번호를 사용).

[논문] 첫 단계에서 예약창 용량을 정하고, 두 번째 단계에서 야드 블록의 서비스 능력을 관측한 뒤 차량 서비스 계획을 정하는 2단계 강건 모형이다. 실제 터미널 운영 자료를 기반으로 생성한 인스턴스로 알고리즘을 검정했다. 출판사 초록에서 모형의 정량 절감률 및 원자료 라이선스 확인: not found.

[제안] 다음은 같은 구조의 축약 수학식이다. $q$는 시간창·작업군별 예약 quota, $u$는 재예약·문 배정 등 실행 결정, $\omega$는 서비스시간·고장·교대 가용성·ETA 편차 시나리오다.

$$
\min_{q\in Q}\{c(q)+\max_{\omega\in\Omega}\min_{u\in U(q,\omega)}L(q,u;\omega)\}.
$$

$Q$와 $U$는 각각 사전 실행 가능 예약과 관측 후 실행 가능한 조정의 집합, $c$는 예약 변경·일정 이탈 등 계획 비용, $L$은 네트워크 서비스 손실 [비용단위], $\Omega$는 훈련 데이터에서 정한 불확실성 시나리오 집합이다. 모든 시나리오의 내부 최적화가 미래를 통째로 안다는 가정으로 실행되면 oracle이다. 다단계 정보 구조의 실제 구현에서는 동일 관측 이력을 공유하는 시나리오에서 같은 행동을 선택하는 비선견성(nonanticipativity)을 지킨다.

최악값이 지나치게 보수적이면 시나리오 평균이나 꼬리 손실과 비교한다. 예를 들어 다음은 일반 CVaR 정의를 이용한 본 보고서의 위험 목적식이다.

$$
\mathrm{CVaR}_{\alpha}(L)=\min_{\zeta}
 \left\{\zeta+\frac{E[(L-\zeta)_+]}{1-\alpha}\right\}.
$$

$\alpha\in(0,1)$는 신뢰수준, $\zeta$와 $L$은 비용단위이다. 정의의 고전적 원전: R. T. Rockafellar, S. Uryasev(2000), Journal of Risk, “Optimization of conditional value-at-risk”, https://doi.org/10.21314/JOR.2000.038 (이번 조사에서는 원문 직접 열기 미수행; 정식 서지는 고전적 배경으로만 제시). 기존 Q118의 정적 여유율보다 시나리오별 용량 상실을 반영한다. 시나리오 밖 고장에 대한 안전 보증은 없다.

### 4.3 예측 기반 동적 항만 예약의 큰 개선을 어떻게 읽을 것인가

Maurício Randolfo Flores da Silva, Icaro Romolo Sousa Agostino, Enzo Morosini Frazzon(2023), “Integration of machine learning and simulation for dynamic rescheduling in truck appointment systems”, Simulation Modelling Practice and Theory 125, 102747. https://doi.org/10.1016/j.simpat.2023.102747 ; 출판사 본문 일부 https://www.sciencedirect.com/science/article/pii/S1569190X23000254 .

[논문] 브라질 터미널의 20개월 운영 데이터를 수집하고 약 316,000건의 연간 차량 서비스를 시뮬레이션했다. GPS 등 위치 정보와 예상 이동시간을 이용한 decision tree로 조기/정시/지연 등의 도착 상태를 분류하고 예약을 동적으로 수정했다. 보고된 분류 정확도 95.37%, 게이트 쪽 평균 대기 개선 90.4%이다. 이는 실제 현장 A/B 시험에서 트럭을 90.4% 적게 구입해도 된다는 뜻이 아니다. 현장 대기 큐 및 예약 준수 중심 KPI이며 상류 공장 대기·자동차 조립 정지·유한기간 전체 비용의 개선 폭: not found.

[제안] 우리 판에는 먼저 분류기 없는 ETA 기반 규칙을 만들고, 해당 규칙과 같은 정보·같은 계산 예산에서 ML 분류기를 비교한다. 현재 ETA만으로 충분하다면 별도 모델을 채택하지 않는다. 조기 도착에 빈 문을 사용할 수 있는지, 급한 부품을 위해 예약을 앞당길 수 있는지, 다른 차량의 예약이 밀리는지 모두 기록한다.

### 4.4 행동 준수 및 외부 운송사

Ali Nadi, Alex Nugteren, Maaike Snelder, J. W. C. Van Lint, Jafar Rezaei(2022), “Advisory-Based Time Slot Management System to Mitigate Waiting Time at Container Terminal Gates”, Transportation Research Record 2676(10), 656–669. https://doi.org/10.1177/03611981221090940 .

[논문] Rotterdam 사례에서 운송업체의 행동을 고려한 권고형 시간창 관리의 모형을 연구했다. 강제 할당과 권고 후 수락이 다르다는 점이 중요하다. 정확한 준수율별 감소 곡선 및 원자료의 공개 조건: not found.

[제안] 우리 판이 중앙 운영 차량만 모형화한다면 기본 실행 준수는 결정론적이되 도로/고장/휴식으로 인한 불일치를 따로 둔다. 외부 운송사가 개입할 때만 예약 수락·거절 및 정보 전달 지연을 확률 또는 행동 규칙으로 추가한다. 준수율 100%, 80%, 50%는 민감도 실험용 가상 수준이며 실측치가 아니다. 거절된 납품 요청을 없애지 않고 기존 예약 또는 재협상 가능 상태로 남긴다.

## 5. (b) 방법 4 — 생산 데이터의 인과 진단, 통계적 보정, 의사결정 중심 학습

### 5.1 생산 라인의 동적 병목 및 로그 인과 추론

Xingjian Lai, Huanyi Shui, Daoxia Ding, Jun Ni(2021), “Data-driven dynamic bottleneck detection in complex manufacturing systems”, Journal of Manufacturing Systems 60, 662–675. https://doi.org/10.1016/j.jmsy.2021.07.016 .

[논문] 직렬 라인에서 복잡한 라인 구조로 데이터 기반 병목 탐지의 적용 범위를 넓히고 동력계 조립 라인에 클라우드 기반 시험 적용을 수행했다. 이것은 자동차 공장에 직접 닿는 인접 제조 분야지만 트럭–도크 네트워크의 병목 정답까지 제공하지는 않는다.

Christopher Hagedorn, Johannes Huegle, Rainer Schlosser(2022), “Understanding unforeseen production downtimes in manufacturing processes using log data-driven causal reasoning”, Journal of Intelligent Manufacturing 33, 2027–2043. https://doi.org/10.1007/s10845-022-01952-x ; 공개 원문 https://link.springer.com/article/10.1007/s10845-022-01952-x .

[논문] 정밀기계 기업의 단일 기계 로그 4,000만 건 이상을 활용해 전처리·변수 선별·혼합자료 처리·도메인 지식에 기반한 인과 구조 학습 및 효과 추론을 연구했다. 사건 기록의 대량 확보만으로 인과 관계가 식별되는 것은 아니며 독립 관측 구성과 도메인 지식이 중요하다.

Ahmad Rezaee, Abdourahim Sylla, Irène Gannaz, Pierre David, Frederic Guerre-Chaley(2025), “Data Driven Production Bottleneck Detection in a Bearing Manufacturing Line”, IFAC-PapersOnLine 59(10), 1844–1849. https://doi.org/10.1016/j.ifacol.2025.09.310 .

[논문] 실제 베어링 제조의 오류가 포함된 출발 간격(inter-departure time) 데이터에서 더 견고한 간격을 복원하는 문제를 다루며 합성·실제 사례로 병목 탐지를 논의한다. 정확도 수치: not found. 실제 공장 데이터에 누락·타임스탬프 오차가 존재할 때 고려할 방법이다.

[제안] 우리 시뮬레이터는 실제 공장 로그보다 강한 개입 능력이 있다. 이벤트에서 원인을 추정하는 모형과 원인을 직접 완화하는 개입 실험을 구분한다.

$$
\Delta_j(s_t)=E[L^{\rm base}_{t:H}-L^{\rm relax(j)}_{t:H}\mid S_t=s_t].
$$

$j$는 차량/문/팀/적치 등 사전에 정의한 실행 가능한 완화, $L$은 앞으로의 서비스 비용, 두 팔의 과거 상태와 외생 난수는 동일하게 유지한다. 이 값은 지정된 정책·개입 크기·남은 기간에 대한 상태별 효과이며 실제 모든 가능한 최적 정책의 병목이 아니다. 데이터로부터 얻는 설명값이 아니라 엔진 내부에서 상태를 복제한 반사실 결과가 학습용 목표가 된다. 특정 차량/방문의 관측 행을 독립 표본으로 취급하지 않는다. 상태 복원 및 난수 분리가 실제로 정확한지 검증 전에는 효과를 확정하지 않는다.

상관을 인과로 잘못 읽는 예: 도크 대기와 생산 정지가 양의 상관을 보이더라도 수요 피크가 둘 모두를 일으켰거나, 재고 부족으로 긴급 배차가 증가해 도크가 혼잡해진 역방향 효과일 수 있다. 시뮬레이터에서 원인 자원만 바꾸고 후속 네트워크 반응을 허용하는 개입으로 검증한다. 근거의 범위: 로그 기반 인과 분석 https://doi.org/10.1007/s10845-022-01952-x ; 우리 개입식은 자체 제안.

### 5.2 확률 예측의 보정 — 평균 ETA 하나로 슬롯을 약속하지 않음

Isaac Gibbs, Emmanuel Candès(2021), “Adaptive Conformal Inference Under Distribution Shift”, Advances in Neural Information Processing Systems 34. https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html .

Cheng Yu, Zhoufan Zhu, Ke Zhu(2026), “Conditional Quantile Adjusted Conformal Prediction for Time Series”, Proceedings of the 43rd International Conference on Machine Learning, PMLR 306, 151798–151817. https://proceedings.mlr.press/v306/yu26by.html .

[정립/논문] 일반 conformal 예측의 교환가능성 기반 주변 coverage와 온라인 분포 변화 하 장기 coverage는 서로 다른 보장이다. Gibbs와 Candès는 분포 이동에 적응하는 온라인 예측구간을 연구했다. Yu 등은 시계열 의존 상황에서 조건부 분위수 추정 및 순차 보정을 안정화하는 방법을 연구하고, 조건에 따른 점근적 조건부 타당성과 실험 결과를 보고했다. 2026 연구는 학회 공개 초록 범위로 확인했고 세부 수치와 공장 적용 결과: not found.

[제안] ETA나 하역 점유시간 $Y_i$ [틱]의 모델 $\hat y_i$에 대해 학습과 분리한 보정 표본에서 $e_i=|Y_i-\hat y_i|$를 구한다. 보정 표본 수 $n_c$, 목표 오차확률 $\alpha$, 정렬된 잔차 $e_{(k)}$에 대해 단순 split-conformal 구간은

$$
k=\lceil(n_c+1)(1-\alpha)\rceil,\quad
\widehat C_i=[\hat y_i-e_{(k)},\hat y_i+e_{(k)}].
$$

$k>n_c$면 보수적으로 무한 구간을 사용하거나 표본을 확보한다. 교환가능한 표본, 학습에서 분리한 보정 자료 등의 가정 하에서 주변 coverage를 제어하는 기본 구조다. 순차 의존이 있는 경우 그대로 보장되지 않는다. 온라인 보정의 간단한 아이디어:

$$
\alpha_{t+1}=\alpha_t+\gamma(\alpha-\mathrm{err}_t),\quad
\mathrm{err}_t=1[Y_t\notin\widehat C_t].
$$

$\alpha_t$는 현재 보정 수준, $\gamma$는 업데이트 크기. 오차가 발생하면 다음 구간이 더 넓어지도록 조정한다. 실제 구현에서는 원 연구의 경계 정의 및 늦게 도착하는 라벨 처리 등을 검토해야 한다. 출판된 알고리즘의 장기 빈도 보장은 모든 교대·모든 시설·모든 긴급 품목의 조건부 안전을 보장하지 않는다. 원문: https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html .

예약의 자원 용량은 단일 도착 예측구간과 별도로 검증한다. 예를 들어 창 $h$의 랜덤 필요 문-틱 $D_h(\omega)$, 랜덤 실제 가용 문-틱 $K_h(\omega)$에 대해

$$
P(D_h(\omega)\le K_h(\omega))\ge 1-\epsilon_h
$$

를 계획 수준의 목표로 삼을 수 있다. $\epsilon_h$는 허용 과부하 확률; 실제 확률 제약은 각 방문의 동시 도착 상관, 호환 문군, 하역 팀 및 점유 겹침을 포함한 시나리오로 평가해야 한다. 기대 서비스량의 합이나 개별 ETA 90% coverage만으로 이 조건을 달성했다고 주장하지 않는다. $\epsilon_h$의 업계 표준값: not found. 하드 물리 용량은 확률 제약을 만족해도 항상 준수해야 한다. 근거: 2단계 불확실 용량 연구 https://doi.org/10.1016/j.tre.2024.103495 및 순차 보정 연구 위 URL.

### 5.3 Smart Predict-then-Optimize(SPO) — 정확한 ETA보다 선택 손실이 중요한 경우

Adam N. Elmachtoub, Paul Grigas(온라인 2021, 권호 2022), “Smart ‘Predict, then Optimize’”, Management Science 68(1), 9–26. https://doi.org/10.1287/mnsc.2020.3922 .

Heyuan Liu, Paul Grigas(2021), “Risk Bounds and Calibration for a Smart Predict-then-Optimize Method”, NeurIPS 34. https://papers.nips.cc/paper/2021/hash/b943325cc7b7422d2871b345bf9b067f-Abstract.html .

Bo Tang, Elias B. Khalil(2024), “PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming”, Mathematical Programming Computation. https://doi.org/10.1007/s12532-024-00255-x ; 공식 구현 https://github.com/khalil-research/PyEPO .

[정립/논문] 선형 목적함수와 고정 실행 가능 영역 $\mathcal W$를 갖는 최소화 문제에서 $w^*(c)\in\arg\min_{w\in\mathcal W}c^\top w$라고 할 때 SPO 손실은

$$
\ell_{\rm SPO}(\hat c,c)=c^\top w^*(\hat c)-c^\top w^*(c).
$$

$c$는 실제 목적함수 계수, $\hat c$는 예측된 계수, $w$는 결정 벡터. 예를 들어 후보 $i$의 실행 여부이면 바이너리 변수이고 비용계수는 비용단위이다. SPO+는 원 손실의 최적화가 어려운 문제를 완화하기 위해 도출된 대리 손실이다. Liu와 Grigas는 관련 위험·보정 경계에 대한 이론을 확장했고, PyEPO는 이 계열의 알고리즘을 제공한다. 고정 실행 가능 영역에 대한 이 정리를 우리 전체 DES의 불확실 서비스시간·시변 하드 제약에 그대로 적용할 수 없다.

[제안] 우리 판의 후보 행동(출발 유보, 문 변경, 예약 교환, 기존 유지)을 안전한 행동 집합 안에서 비교한다. 같은 상태의 후보별 실제 후속 손실 $L(s,a,\omega)$를 상태 복원 시뮬레이션으로 구하되, 평가 정책에는 미래 난수를 공개하지 않는다. 비교 기준은 단순 예측오차뿐 아니라

$$
R(s,\omega)=L(s,\hat a,\omega)-\min_{a\in A(s)}L(s,a,\omega)
$$

이다. $\hat a$는 당시 정보만으로 선택한 행동, 두 번째 항은 사후 동일 후보 집합의 최선 행동(oracle). 후보와 평가 시간이 같을 때 $R\ge0$이고 [비용단위]이다. 미래 완전정보 oracle이므로 실제 운영 가능 정책이 아니다. 단일 후속 시드로 후보를 선택하면 과적합하므로 학습 시 기대 손실 라벨을 별도 다중 시드로 만들고 홀드아웃은 다른 시드를 쓴다. 선형화 가능한 작은 배정 문제에서만 PyEPO를 먼저 검토한다. 현재 비선형 DES에 그대로 미분 가능 최적화 모듈을 삽입하자는 권고는 아니다.

예측 평가의 단계:
1. ETA MAE [틱], 예측구간 coverage [비율] 및 폭 [틱], 긴급/시설/시간대별 오차.
2. 실행 가능한 행동 후보를 생성할 확률 및 실제 선택 손실 $R$.
3. 유한기간 네트워크 비용과 OTIF, 법적 제약, 예약 변경 횟수, 미완료 요구량.

같은 MAE여도 결품 직전 차량의 오차가 더 비쌀 수 있다. 반대로 SPO 스타일 후보 순위가 정확해져도 후보군의 누락 또는 서비스 정책 오류가 있으면 총비용이 좋아지지 않을 수 있다. 이 비교는 원문의 의사결정 중심 목표를 우리 판에 맞게 확장한 제안이며 우리 판 실증치: not found.

## 6. (c) 2021–2026의 정량 근거와 전이 한계

서로 다른 업계/분모를 하나의 개선 범위로 합치지 않는다. 다음은 각각의 연구가 실제로 보고한 값이다.

| 연구(연도, venue) | 수치 및 비교 조건 | 근거 수준 | 전이할 것 / 전이하지 않을 것 | 원문 |
|---|---|---|---|---|
| Cheung 등(2021), C&IE | 15분 슬롯; 혼합 활주로 운용 모형에서 수요 20% 증가 수용 및 원 슬롯 변경 79.6% 감소(분리 운용 비교) | 실제 자료 기반 최적화/시뮬레이션 | 유연한 자원 용량 영역 / 도크 20% 처리 증가를 가정하지 않음 | https://doi.org/10.1016/j.cie.2021.107480 |
| NASA ATD-2(2021–2022 발표) | Charlotte 누적 연료 100만 갤런 이상, 지연 약 933시간 감소; Dallas 지역 조건 충족 84편에서 연료 7,000갤런 이상, 지연 24시간 절감 | 기관 현장 시연 효과 산정 | 출발 전 대기 제어와 비용 분해 / 항공 연료 및 지연의 비율 전이 불가 | https://www.nasa.gov/centers-and-facilities/ames/what-is-the-airspace-technology-demonstration-2/ ; https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/ |
| Deng 등(2022), IFAC JSC | 60노드 도시망 수치연구; 충전기 증가와 필요 차량 감소의 관계. 범용 대체비율 not found | 폐쇄망 모형 및 수치검정 | 차량–도크 공동 등고선 / 수요 포기·오목성 가정 전이 금지 | https://arxiv.org/abs/2007.06687 ; https://doi.org/10.1016/j.ifacsc.2022.100210 |
| Hagedorn 등(2022), JIM | 단일 기계 로그 4,000만 건 이상; 개입 효과 분석. 자동차 비용 감소 수치 not found | 실데이터 사례/인과 추론 | 상태·사건 연결 및 인과 제약 / 로그 수가 인과 증거라는 해석 금지 | https://doi.org/10.1007/s10845-022-01952-x |
| Shetty 등(2023), HCMS | 정적 예약 대비 기대비용 15% 감소(문헌 매개변수의 수치연구) | 모형 결과 | 재예약/국소 행동 / 환자 노쇼율 및 비용 감소율 전이 금지 | https://doi.org/10.1007/s10729-023-09643-6 |
| da Silva 등(2023), SMPT | 20개월 데이터, 연간 약 316,000 서비스 DES, 분류 정확도 95.37%, 평균 게이트 대기 개선 90.4% | 사례 기반 DES | 예측-재예약 결합 및 기준선 비교 / 조립 OTIF·총비용·증차 대체율로 해석 금지 | https://doi.org/10.1016/j.simpat.2023.102747 |
| Zheng 등(2023), TR-A | 호출 승차 7.1%, 하차 7.7% 감소(Chicago 요금 정책의 차분의 차분) | 준실험 추정 | 혼잡 비용/행동 반응 / 납품 수요 축소 금지 | https://doi.org/10.1016/j.tra.2023.103639 |
| Li 등(2024), TR-E | 실제 자료 생성 인스턴스로 강건 예약 모형 검정; 효과크기 not found | 수리 모형과 계산실험 | 용량 불확실성에 대한 2단계 정책 / 보편 성능 수치 없음 | https://doi.org/10.1016/j.tre.2024.103495 |
| Han 등(2024), CACAIE | 5% 연결차량 조건의 시뮬레이션, 13개 교차로 현장 적용, spillover 지표 개선률 not found | 시뮬레이션+현장 전후 | 상·하류 진입/유출 제어 / 자동차 물류 안정성 보장 없음 | https://doi.org/10.1111/mice.13144 |
| Rezaee 등(2025), IFAC-PapersOnLine | 오류 포함 출발 간격의 복원 및 합성·실제 사례, 정확도 범위 not found | 제조 사례 | 누락·오염 계측 민감도 / 우리의 엔진 계측 오류 수치로 전이 금지 | https://doi.org/10.1016/j.ifacol.2025.09.310 |
| Yu 등(2026), ICML/PMLR | 시계열의 조건부 분위수 보정; 정확한 개선량 not found | 이론+데이터 실험, 초록 확인 | ETA 구간 보정 및 시간 순서 평가 / 공장별 1회 납기 보장 불가 | https://proceedings.mlr.press/v306/yu26by.html |

### 6.1 최근 동향의 해석

2021–2022년에는 복합 네트워크의 병목 탐지, 시간대별 자원 구성 및 공동 차량·서비스 용량, 의사결정 중심 학습의 연결이 보인다. 2023–2024년에는 동적 예약·실시간 정보와 강건 용량·현장 유입제어가 구체화되는 연구가 있다. 2025–2026년에는 오류가 있는 생산 로그와 시계열 예측구간의 보정을 다루는 연구가 확인된다. 이는 선정된 문헌의 시간순 해석이며 분야 전체의 서지 계량적 추세는 아니다. 근거: https://doi.org/10.1016/j.jmsy.2021.07.016 ; https://doi.org/10.1016/j.ifacsc.2022.100210 ; https://doi.org/10.1016/j.simpat.2023.102747 ; https://doi.org/10.1016/j.tre.2024.103495 ; https://doi.org/10.1016/j.ifacol.2025.09.310 ; https://proceedings.mlr.press/v306/yu26by.html .

정립된 것: 자원시간 보존, 명시 가정 하의 폐쇄망/최적화 모형과 손실 정의. 특정 연구로 확인된 것: 위 표의 해당 실험 결과. 여전히 불확실한 것: 우리 판에서의 개선 폭, 차량 대체 대수, 문별 하역시간 분포, 비용 최적 예약 길이, 과예약 허용치, 2026년 현재 대상 실공장별 운영 정책 및 직접 비교 가능한 현장 효과. 모두 not found. 논문 수치의 최소~최대(예: 15%~90.4%)를 우리 프로젝트 성능 목표로 만드는 것은 타당하지 않다.

## 7. (d) 공개 데이터, 벤치마크 및 구현 — 일반 보고서에 없는 추가 자원

| 자원 | 실제로 활용할 수 있는 데이터/기능 | 접근 조건·라이선스 및 한계 | 원문 |
|---|---|---|---|
| ACN-Data (Lee, Li, Low, ACM e-Energy 2019; 현재 제공되는 데이터) | 실제 EV 충전 세션의 접속·분리·충전 완료 시각, stationID, 사용자가 요청한 출발, 에너지, 일부 시계열 | 웹 JSON 및 API/Python 제공; API 등록과 토큰 요구; 논문 인용 요청; 명시적 재배포 라이선스 not found. 충전 전 큐나 전체 차량 네트워크는 없음 | https://ev.caltech.edu/dataset ; https://authors.library.caltech.edu/records/yvh76-f6d35 |
| ACN-Data-Static (2018–2020 자료, 2024년 README 변경 기록) | 3개 사이트의 정적 세션/시계열, 재현용 고정 스냅샷 후보 | 공개 저장소, 별도 라이선스 파일 없음이라고 README 명시; 공식 이용조건 확인 및 인용; 자동 재배포 금지 가정 | https://github.com/tongxin-li/ACN-Data-Static |
| 미국 BTS Reporting Carrier On-Time Performance | 예정/실제 출발·도착, TaxiOut/In, WheelsOff/On, 취소·회항, 지연 사유; 월별 개별 국내 항공편 | 정부 공식 무료 공개 다운로드 인터페이스; 필드별 재배포 라이선스의 정확한 문구 not found. 활주로 큐·ATD-2 개입 라벨·도크 원자료가 아님 | https://transtats.bts.gov/TableInfo.asp?QO_fu146_anzr=b0-gvzr&V0s1_b0yB=D&gnoyr_VQ=FGJ ; https://www.transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ |
| PyEPO (Tang & Khalil, 2024, MPC) | 고정 feasible region에서 목적계수 예측→최적화, 다양한 surrogate loss, 노트북/벤치마크, 원 논문 재현용 MPC 브랜치 | MIT; Python; 상용 Gurobi/COPT는 별도 라이선스, 공개 솔버 조합 사용 가능. 우리 엔진 직접 연동 검증 not found | https://github.com/khalil-research/PyEPO ; https://khalil-research.github.io/PyEPO/content/install.html ; https://doi.org/10.1007/s12532-024-00255-x |
| Queueing-tool (Daniel Jordon, 코드 문서) | 이벤트 기반 대기망, 확률 라우팅, 유한 큐 및 blocking 프로토콜 | MIT. README가 명시한 Python 버전/의존성 및 실제 런타임 호환 확인 필요. 운전자 휴식·BOM은 자체 구현 | https://github.com/djordon/queueing-tool ; https://queueing-tool.readthedocs.org/ |
| Ciw | 다중 클래스, 제한 큐의 Type I blocking 등을 포함한 DES | MIT; 공식적으로 open queueing network 라이브러리이므로 폐쇄 차량망 직접 표현은 별도 검증 필요 | https://github.com/CiwPython/Ciw ; https://ciw.readthedocs.io/ |
| 브라질 항만 사례, Li 등 항만 예약, 의료 재예약 | 각 논문의 공개 초록·모형 서지 | 개별 트럭/환자 원시데이터, 재현 인스턴스 다운로드 주소 및 재사용 허가: not found | https://doi.org/10.1016/j.simpat.2023.102747 ; https://doi.org/10.1016/j.tre.2024.103495 ; https://doi.org/10.1007/s10729-023-09643-6 |

### 7.1 데이터의 정확한 용도

[제안] ACN-Data의 connectionTime, doneChargingTime, disconnectTime을 사용하여 다음을 비교한다.

$$
T_{\rm occupied}=\mathrm{disconnectTime}-\mathrm{connectionTime},
\quad
T_{\rm tail}=\mathrm{disconnectTime}-\mathrm{doneChargingTime}.
$$

시간 단위는 초 또는 분으로 통일한다. $T_{\rm occupied}$는 충전 커넥터를 점유한 시간, $T_{\rm tail}$은 마지막 비영 전류 관측 이후 남은 점유시간이다. 이 값은 도크 점유와 실제 하역의 분리 계측을 검증하는 구조적 참고이지 실제 충전 전 대기시간, 유효 충전 서비스시간 또는 자동차 하역시간이 아니다. 충전 완료 시각 누락은 결측 처리하고 음의 구간은 오류 후보로 둔다. 시계열의 전류를 사용한다면 관측 시각·단위·중간 충전 중지 구간을 함께 본다. 공식 필드 정의: https://ev.caltech.edu/dataset .

BTS 자료로는 실제 출발 지연과 지상 이동시간을 분리해 지연 이동을 관찰하는 분석 코드를 시험할 수 있다. NASA 도입 효과를 이 자료에서 별도 식별하려면 실제 적용 대상, 도입 시점, 비교 가능 운항 및 교란요인을 추가 확보해야 한다. BTS만으로 인과 효과를 복제할 수 있다고 주장하지 않는다. https://transtats.bts.gov/TableInfo.asp?QO_fu146_anzr=b0-gvzr&V0s1_b0yB=D&gnoyr_VQ=FGJ .

공개 자료를 우리 판의 분포 보정에 직접 쓰는 것은 권하지 않는다. 사이트 간 분할, 원본 체크섬, 이용 조건을 저장하고 계측 로직의 검산이나 변동성 스트레스 패턴으로만 사용한다. BMW Leipzig/Regensburg, Škoda Mlada Boleslav, Mikawa, Hyundai Asan, BMW Spartanburg의 도크별 호환 작업·시간창·차량 연계 원시 로그 공개 자료: not found.

## 8. (e) 재현 가능한 우리 판의 신규 실험 — 등고선, 폐루프 제어 및 후속 손실

이 절의 실험은 일반 보고서의 독립 D/U/F 실험을 대체하지 않고 보완한다. 다음 수치와 시드는 별도 실험 설계값으로 제안하며 기존 제품 설정 또는 외부 연구에서 얻은 최적값이 아니다. 실제 저장소의 엔진 API·실행 시간·현재 도크/팀 수: not found.

### 8.1 평가 계약 및 기준판

내부 브리프에 따른 Leipzig의 $H=24780$틱, 1틱=30초를 사용한다. 이 길이는 약 8.6일이다. 모든 팔에서 초기 재고·작지·운행시간·법정 휴식·화물 준비·고장 및 교대를 봉인한다. 당시 enable된 배차/도크 정책을 B0로 삼으며 실험을 위해 현행 기능을 몰래 끄지 않는다. 빈 복귀 제거 정책은 B1로 비교한다(실제 enable 여부는 manifest에서 확인). 기존 보고서의 계측 해시 일치, 외생 난수 스트림 분리, 시드 짝 원칙을 재사용한다.

기존 종료부과 장부와 다음의 관측기간 누적 지각 장부를 함께 기록한다.

$$
L_H=C_{\rm stop}+\sum_{i:d_i\le H}q_i r_i[\min(C_i,H)-d_i]_+,\qquad C_i=+\infty\ \text{if open at }H.
$$

$d_i,C_i$는 납기 및 완료틱, $q_i$는 원래 정의의 작업지시 수량, $r_i$는 비용단위/(수량·틱). 종료 시 여전히 열린 주문은 실제 미래 완료시간을 예측해 비용으로 부과하지 않고 지금까지 발생한 지각만 계산한다. 시작 전 납기의 이월 주문이 있으면 시작 전 누적분을 모든 팔에서 동일하게 처리하거나 $[H-d_i]_+$의 관측 전 지각을 차감하여 비교한다. 수량의 일부가 먼저 공급될 때는 기존 주문 완료 기준과 섞지 않고 미완료 수량을 별도 보고한다. OTIF의 분모는 판 시작 이후 납기가 도래하는 고정 주문 모집단이며 미완료 주문은 분자에서 제외한다. 이것은 프로젝트 장부에서 유도한 비교 정의로 외부 동일 장부 실증: not found.

### 8.2 A: 소형 폐쇄망의 정확한 반증 테스트

[제안] 엔진 또는 별도 경량 검산 코드에서 모든 차량이 동일 순환을 반복하고, 문 외 시간 $Z$와 서비스 $p$가 고정된 네트워크를 구성한다. 주문·차량이 삭제되지 않도록 충분한 고정 작업량을 준다. 차량 수 $N\in\{4,8,12,16\}$, 문 수 $m\in\{1,2,3,4\}$, $Z=90$틱, $p=30$틱은 인공 설계값이다. 문·팀 호환성 충분, 적치·생산 제약 없음. 초기 상태와 이벤트 순서를 기록하며, 유한기간 시작과 끝의 불완전 순환을 따로 집계한다.

- 차량시간 보존 및 문시간 보존을 정확히 만족하는가?
- 완료된 순환의 차량·문 사용 시간이 물리적으로 가능한 상한을 넘지 않는가?
- 충분한 워밍업/관측 구간을 별도 둔 단순 모형에서 $N$이 큰 영역의 추가 차량 효과가 문 증설 효과로 이동하는가?
- 서비스시간 평균은 같되 고정/랜덤 서비스의 변동성을 바꿨을 때, 한 빠른 서버와 두 느린 서버가 항상 동등하다고 잘못 판정하지 않는가?
- 차량이 도크 대기 중에 휴식하는 중첩 상태, 드롭 트레일러의 트랙터 분리, 이미 창을 지나고 있는 점유를 잘못 해제하지 않는가?

상한 위반, 보존식 불일치, 법정 휴식 또는 트랙터 재사용의 이중계상은 즉시 실패다. 근거 및 전이 원형: https://arxiv.org/abs/2007.06687 . 실제 워밍업은 소형 정상상태 검산용으로만 사용하고 본 Leipzig 유한기간 평가의 초기 과도상태를 버리지 않는다.

### 8.3 B: 서비스 등고선과 혼잡 외부효과

[제안] 훈련 Leipzig에서 차량 수 기준값 $N_0$의 $0.8,1.0,1.2,1.4$배를 반올림한 값, 각 후보 시설의 현행 문수와 호환 가능한 +1, +2, 하역팀 현행과 +1 수준을 격자로 구성한다. 차량 수의 중복 반올림 수준은 제거하고 실제 증가량을 기록한다. 팀 +1이 필요한 직무/장비의 실제 조합을 명시하며, 비용 확보 전에는 경제성 결론을 내지 않는다. 시설 후보는 기존 계측으로 결정하고 그 선택 규칙을 훈련 전에 선언한다. 전수 격자가 너무 크면 현행 주변의 축약 격자를 먼저 정하고 훈련에서 추가 수준을 선택한 뒤 검정 격자를 봉인한다.

B0/B1 각각에 대해 정책을 고정하고, $g(n,d,u;\pi)$, OTIF, 생산완료 수량, 실제 요청–배차대기, 도크 포획 차량-틱, 미처리 요청, 문/팀의 동시 포화 및 방문 수를 구한다. 같은 조건에서 비교 가능한 평균비용 차와 차량 대체 등고선을 만든다.

핵심 비교:
- 동일 서비스에서 도크/팀 개선이 필요한 차량 대수를 실제로 줄이는가?
- 도크 완화로 회수된 차량이 법적/위치 조건을 만족하는 다음 배차를 수행하는가?
- 새 차량이 도착 파동 및 대기를 확대하는 구간이 존재하는가?
- 동일한 총 작업량/수요에서 어떤 용량 조합에서도 생산에 영향이 없으면 하류 및 배차 문제를 다시 조사한다.

이 검정의 근거는 전기차 공동 설계 https://doi.org/10.1016/j.ifacsc.2022.100210 및 차량 증가의 내생 혼잡 https://doi.org/10.1016/j.tre.2022.102887 이다.

### 8.4 C: 고정 용량의 예약/배정 정책 실험

| 팔 | 추가하는 정책 | 분리하려는 효과 |
|---|---|---|
| P0 | 현재 enable 상태 | 실제 비교 기준 |
| P1 | 물리 자원·우선순위 고정, 도착 시간 분산/예약만 변경 | 정적인 예약의 시간 재배분 |
| P2 | 예약 고정, 호환 문군의 유연 배정/재배정만 사용 | 예약과 배정의 효과 분리 |
| P3 | 시설 상태별 용량 영역을 사용한 진입 제어(ML 없음) | 상류 유보와 차량 재회수, 하류 포화 방지 |
| P4 | P3 + ETA/서비스 시나리오 및 실행 가능 국소 재예약 | 불확실성 하 재계획 효과 |
| P5 | P4 + 보정된 예측구간(다른 조건 동일) | 평균 ETA와 불확실성의 추가 가치 |
| P6 | P5와 같은 후보·예산, 후속 손실로 학습한 후보 순위 | ML 의사결정 중심 학습의 추가 가치 |
| Oracle | 동일 후보 집합에서 사후 최선 선택 | 진단 상한; 실제 운용 정책과 별도 |

P1과 P2는 개별 효과, P3 이상은 순차적 추가 가치의 비교이다. P0가 어떤 기능을 이미 사용한다면 해당 팔을 중복으로 만들지 않고 차이를 명시한다. P3에서 새로 생기는 대기를 출발지/다른 작업/야드/문/팀으로 분해한다. 출발 유보로 차량이 회수되지 않은 경우도 기록한다. P2에서 가짜 호환 문을 만드는 것은 금지한다. P4 이후에는 재예약 변경 가능 시각을 명시하고 실제 이동/휴식/서비스 중에는 불가능한 변경을 하지 않는다.

후속 손실의 후보수 및 계산 예산을 같은 수준으로 설정한다. 예: 4개 후보와 30/60/120틱의 의사결정 창은 파일럿 후보값으로만 제안한다. 실제 엔진의 가능한 분기 재시뮬레이션 수와 시간 예산: not found. 계산 한도를 넘으면 동일한 실행 가능 fallback을 사용하고 발생 횟수를 별도 비교한다. ML 모델만 더 많은 시뮬레이션 호출을 허용하지 않는다.

외부 원형: https://doi.org/10.1016/j.cie.2021.107480 ; https://www.nasa.gov/news-release/nasa-transfers-air-traffic-management-tool-updates-to-faa/ ; https://doi.org/10.1111/mice.13144 ; https://doi.org/10.1007/s10729-023-09643-6 ; https://doi.org/10.1016/j.tre.2024.103495 ; https://doi.org/10.1287/mnsc.2020.3922 .

### 8.5 D: 분포 이동 및 잘못된 데이터의 스트레스 실험

동일한 훈련 시드에서 한 요인씩 그리고 조합을 사전 설정하여 다음을 시험한다. 표의 변화량은 인공 스트레스 수준이고 외부 측정 범위가 아니다.

| 스트레스 | 예시 수준 | 기대하는 검사 |
|---|---|---|
| ETA 오차의 평균 이동 | 0/+10/+30틱 | 고정 예측 대비 보정과 재예약 |
| 하역시간 변동 | 동일 평균, 변동계수 0/0.5/1의 인공 양의 분포 | 평균 용량만으로 과예약하지 않는지 |
| 동시 도착 상관 | 독립/일부 공통 지연/강한 공통 지연 | 개별 coverage와 창 전체 과부하 확률의 차이 |
| 하역팀 일시 가용성 하락 | 1팀·120틱의 인공 중단(가능한 시설) | 강건 quota 및 대체 계획 |
| 정보 누락/지연 | 도착 업데이트 0/10/30틱 지연, 일부 스캔 누락 | 당시 정보 경계, 안전한 fallback |
| 선택적 예약 준수 | 100/80/50%의 인공 수락 수준(외부 운송 모형에 한함) | 권고와 실행의 차이, 수요 삭제 금지 |

원형: https://doi.org/10.1016/j.simpat.2023.102747 ; https://doi.org/10.1016/j.tre.2024.103495 ; https://doi.org/10.1177/03611981221090940 ; https://doi.org/10.1016/j.ifacol.2025.09.310 ; https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html .

### 8.6 학습, 검정 및 홀드아웃

예시 분할: Leipzig 탐색 41001–41020, 보정 42001–42020, 봉인 검정 43001–43040, 홀드아웃 44001–44040. 시드 수는 예비 설계값이며 실제 독립 시드 단위 분산과 목표 검정력에 맞추어 성과를 보기 전에 동결한다. 모든 방문과 상태는 시드/판 단위로 한쪽에만 넣어 누출을 방지한다. 실제 PRNG 키의 외생 이벤트 대응을 확인한다. 학습용 분기 시드와 홀드아웃 평가 시드는 분리한다.

홀드아웃은 예시로 Toyota-area Mikawa 판 전체를 선정한다. 기존 연구에서 이미 알고리즘 튜닝에 사용했는지 확인할 수 없으므로 정말 미사용 상태가 아니라면 새로 봉인한 구성/수요 패턴을 사전에 대체 선정한다. Asan을 이미 일반 보고서의 예시 홀드아웃으로 사용했기 때문에 이 추가 시각에서는 Mikawa를 우선 제안한 것이며 실제 미사용 여부에 대한 주장은 아니다. 시설 고유 입력과 호환성은 해당 판의 것을 사용하되, 혼잡 제어 계수, quota 방식, 예측/보정 절차, 후보군, 제약, 판단 기준은 검정 결과를 보고 수정하지 않는다. 외부 공개 데이터 홀드아웃은 자동차 판 홀드아웃과 구분한다.

### 8.7 평가 및 통계

시드 $s$의 정책 손실 $L_s$와 기준 손실 $L_{0s}$의 짝 차이를 $z_s=L_{0s}-L_s$로 정의한다. $n$ 독립 시드 짝에 대한 평균 $\bar z$, 표본표준편차 $s_z$와 기존 보고서의 짝 신뢰구간을 적용한다.

$$
CI_{95}=\bar z\pm t_{.975,n-1}\frac{s_z}{\sqrt n}.
$$

독립성은 시드 짝 기준이며 방문/틱 단위 독립성으로 바꾸지 않는다. 표본 수가 작거나 분포가 비대칭일 경우 사전 지정된 시드 블록 재표본 방법을 보조로 쓴다. 격자의 다수 조합과 단계별 팔 중 최대 개선만 사후 선택하지 않고 주요 대비(P3−P0, P4−P3, P5−P4, P6−P5 및 사전 지정 자원 대체 대비)를 등록한다. 승인된 기존 계약의 비용 상한 및 OTIF 비열등 마진을 우선한다(수치 not found). 설계상 실질효과를 별도로 정하고, 무효를 입증할 구간과 불확실로 보류할 구간을 구분한다. 수학식은 일반 보고서와 동일한 검정 기반이며 새 정책의 효능은 별도 입증 필요.

예측구간 coverage:

$$
\widehat{\mathrm{cov}}=\frac{\sum_i1[Y_i\in \widehat C_i]}{\#\{i:\ Y_i\ \text{observed under evaluation contract}\}}.
$$

분모에 완료/미완료/검열 건수를 명시한다. 미완료가 많은 정책의 coverage가 좋게 보이는 선택편향을 피하도록 종료 전 예측을 평가할 후속 관측 또는 동일 검열 조건을 사전에 정한다. 관측할 수 없으면 not found/검열 표시한다. 창별 실제 과부하 빈도와 크기, 긴급 품목군의 coverage도 기록한다.

추가로 예약 변경 횟수, 출발지 대기, 물리 자원의 실제 회수량, 서비스 등고선의 불확실성, 후속 손실 $R$, 서비스 비용과 기존 총비용/경계보정 총비용을 보고한다. 평균뿐 아니라 꼬리(시드별 p90 또는 사전 정한 CVaR)도 비교한다. 기준의 짝 비교와 상태별 개입 정답은 이 실험의 핵심이며, 소규모 파일럿의 성과를 전체 운영의 정답으로 발표하지 않는다.

### 8.8 반증 조건 — 무엇이 이 접근을 무효화하는가

| 접근 | 사전 지정할 무효화 조건 |
|---|---|
| 폐쇄망 진단 | 소형 검산에서 차량·문시간 보존 실패; 홀드아웃에서 등고선의 병목 방향이 독립 개입 결과와 반복적으로 반대 |
| 차량 대체 주장 | 같은 서비스 계약에서 문/팀 변경 후 필요한 차량 수가 실제로 줄지 않음이 검정 구간으로 드러남; 또는 회수됐다고 센 차량이 타 업무를 수행할 자격이 없음 |
| 진입 제어 | 현장 대기 감소가 출발지·외부 대기 증가로 상쇄되고 경계보정 비용/정시율 계약을 위반 |
| 동적 quota/재예약 | 피크/고장 조건에서 하드 물리 용량 위반, 반복 재예약에 의한 납기 실패 또는 빈번한 fallback으로 운용 계약 미충족 |
| 확률 예측 | 봉인 구간에서 목표 coverage를 반복적으로 충족하지 못하거나 과도한 구간으로 예약 용량을 잃어 P4보다 서비스가 악화; 조건부 보장 주장 반증 |
| SPO/후속 손실 | 같은 후보/시간 예산의 단순 규칙보다 regret 또는 네트워크 비용이 개선되지 않음이 실질효과 구간으로 확인; 훈련에만 유리 |
| 모든 정책 | 법정 운행/휴식 위반, 불가능한 문/팀 동시 점유, 고정 수요 삭제, 시간 역전, 정보 누출, 새로 생긴 차단 작지 등의 하드 실패 |

넓은 구간은 무효를 확정하는 것이 아니라 보류 사유다. 실제 테스트는 실행하지 않았으므로 어느 행도 현재 성공 또는 실패로 보고하지 않는다.

### 8.9 재현용 최소 산출물 및 의사 코드

기존 manifest와 이벤트 기록 위에 다음 필드를 추가한다.

    capacity_frontier.csv
      board, seed, policy, fleet_count, door_vector, team_vector
      service_cost, corrected_total, otif, captured_vehicle_ticks
      eligible_redispatch_ticks, completed_qty, end_backlog
    booking_trace.jsonl
      request_id, release_tick, booking_version, decision_tick
      information_cutoff_tick, eta_interval, service_interval
      planned_slot, chosen_door, feasible_candidate_ids
      hold_location, change_reason, locked, executed, fallback
    decision_regret.csv
      board, state_hash, seed, candidate_set_hash, candidate_id
      predictor_version, selected, rollout_cost, evaluation_seed
      elapsed_ms, oracle_cost, regret, censored
    calibration.csv
      group, forecast_origin, target_tick, observed_tick
      lower, upper, coverage_flag, censored, interval_width
    constraint_audit.jsonl
      tick, reason, resource_id, request_id, before, after

    for board in [leipzig_train, sealed_holdout]:
        for seed in frozen_seeds[board]:
            scenario = make_frozen_exogenous_events(board, seed)
            for config in predeclared_capacity_grid[board]:
                for base_policy in frozen_baselines:
                    result = run_from_same_initial_state(scenario, config, base_policy)
                    audit_conservation_and_legality(result)
                    collect_service_frontier(result)
            for policy in frozen_policy_arms:
                state = restore_same_initial_state(scenario)
                while not at_horizon(state):
                    obs = observable_state_only(state)
                    if decision_event(obs):
                        candidates = audit_feasible_actions(obs)
                        selected = policy.choose(obs, candidates, frozen_budget)
                        log_prediction_and_choice(obs, selected)
                        apply(selected)
                    advance_using_exogenous_events(state)
                score_both_ledgers_and_fixed_due_cohort(state)
        if board is training:
            freeze_thresholds_models_and_policy_parameters()
    evaluate_paired_contrasts_and_holdout_without_refitting()

의사코드는 설계안이며 실제 함수명 또는 저장소 변경으로 해석하지 않는다. 후보별 반사실 학습/사후 평가의 별도 난수 분기 기록과 실행 시 정보 cutoff가 반드시 필요하다. 전체 실험 실행 결과: not found.

## 9. 결론 및 실행 순서

첫째, 차량 보유 수와 서비스 자원을 공동 조정하는 등고선을 기존 Q118의 요인실험 뒤에 붙인다. 차량 포획을 줄이는 것과 증차를 대체하는 것을 다른 지표로 취급한다. 둘째, 물리 자원 고정 상태에서 예약과 도크 배정을 분리 비교한 다음, 공항 지상 관제 및 교통 유입 제어처럼 기다리는 위치·재회수 가능성·하류 포화를 함께 평가한다. 셋째, 도착/하역 불확실성에 대한 시나리오 및 보정구간을 붙이고, 실제 실행 가능 행동을 대상으로만 재예약한다. 넷째, 단순한 규칙보다 유의미한 의사결정 가치가 확인된 경우에만 ML 순위나 end-to-end 학습을 도입한다. 다섯째, 유한기간 지각 장부의 착시 및 고정 수요 삭제를 차단하고, 미사용 판에서 다시 평가한다.

2021–2026년 선정 자료에서 배울 수 있는 것은 **예측→예약→서비스→차량 재가용의 폐루프**와 **동일 서비스 수준에 대한 자원 대체성의 검정**이다. 자료의 수치 개선율을 그대로 전이하거나 의료의 노쇼/승차공유의 수요 이탈을 부품 납품의 취소로 모델링하는 것은 부적절하다. 구체적 자동차 대상 실측, 비용, 데이터 라이선스의 미확인 부분 및 엔진 실행의 부재는 남아 있다.

## 10. 이 시각이 우리 판에서 바꾸는 것 → 근거 원문

| 이웃 분야 관점으로 달라지는 권고 | 지지하는 원문 URL |
|---|---|
| 차량–도크–하역팀 공동 등고선과 동일 서비스 차량 대체량; 도크 포획 회수의 실제 배차 검증 | https://doi.org/10.1016/j.ifacsc.2022.100210 ; https://arxiv.org/abs/2007.06687 |
| 증차 효과의 비단조성과 다른 요청에 전가되는 혼잡 비용을 검증 | https://doi.org/10.1016/j.tre.2022.102887 ; https://doi.org/10.1016/j.tra.2023.103639 |
| 고정 예약 수보다 시간대·호환 작업군의 가변 서비스 용량 영역 사용 | https://doi.org/10.1016/j.cie.2021.107480 ; https://doi.org/10.1016/j.tre.2024.103495 |
| 현장 큐를 줄이는 것과 총지연·차량 회수·연료 절감을 구별, 하류 포화 시 진입 제어 | https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/ ; https://doi.org/10.1111/mice.13144 |
| 사건 기반 안전 재예약, 준수/거절 반영, 미도착 납품 삭제 금지 | https://doi.org/10.1007/s10729-023-09643-6 ; https://doi.org/10.1016/j.simpat.2023.102747 ; https://doi.org/10.1177/03611981221090940 |
| 개입으로 병목 정답 생성, 오류 로그 검증 및 인과 가설 분리 | https://doi.org/10.1016/j.jmsy.2021.07.016 ; https://doi.org/10.1007/s10845-022-01952-x ; https://doi.org/10.1016/j.ifacol.2025.09.310 |
| ETA 점추정 외 예측구간과 실제 창 과부하, 시간 순서 홀드아웃 검증 | https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://proceedings.mlr.press/v306/yu26by.html |
| 예측 정확도 대신 실행 선택의 후속 손실, 같은 계산 예산 및 oracle 대비 | https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1007/s12532-024-00255-x ; https://github.com/khalil-research/PyEPO |
| 외부 충전/항공 자료는 계측 및 검산에 한정, 실공장 하역 입력값으로 사용하지 않음 | https://ev.caltech.edu/dataset ; https://transtats.bts.gov/TableInfo.asp?QO_fu146_anzr=b0-gvzr&V0s1_b0yB=D&gnoyr_VQ=FGJ ; https://github.com/djordon/queueing-tool |
