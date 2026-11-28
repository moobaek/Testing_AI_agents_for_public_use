---
id: F106-webgpt-critic
question_id: F106
domain: factory-sim
source: webgpt-critic
title: 간접 정비 레버가 영향을 주기까지의 시차
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 인력 상한·주기 조정이 시험 구간에서 효과 0
---
# F106 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F106 비판적 연구보고서 — 정비 인력·주기 변경은 언제 효과가 없거나 역효과를 내는가

조사일: 2026-11-29. TAKT / AMS 반도체 12공정 및 공장 공통 정비 레버. 조사 방식: 일반 채팅과 직접 웹 검색, Deep Research 미사용. 기존 일반 조사본을 GitHub에서 읽고 그 문헌 목록과 비교했다. 기존 보고서가 제안한 상태 초기화 DES, 표준 RAM 정의, 생존분석, AMPS, 양팔 실험의 장점을 다시 설명하는 대신, 그 접근을 채택하더라도 틀릴 수 있는 조건을 검토한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md

## 0. 반대편의 결론

**정비 레버가 먼저 적용되는 시각을 잘 맞혔다고 해서 정지시간이 줄어드는 것도, 고장이 해결되는 것도 아니다. 인력이 늘어도 적격 작업이 없으면 효과가 0이며, 인력 재배치나 정비 주기 단축은 다른 설비의 정지나 정비 직후 불량을 늘릴 수 있다. 따라서 효과 발현 지연을 반드시 음성·역효과·미식별 상태까지 포함하는 분포로 취급해야 한다.**

이번 조사의 가장 중요한 추가 증거는 다음과 같다.

| 비판 대상 | 확인한 반대 증거 | 증거 수준과 적용 한계 |
|---|---|---|
| 정비를 끝내면 반드시 정상 복구 | Tokiwa, Sugamoto, Morimoto (2015), Toshiba Yokkaichi, 건식 식각 하부 전극 조립 불량 및 오염이 정비 후 문제를 유발하는 실제 사례 | 직접 반도체 사례, 회의 발표; 효과량/분모 없음. https://www.semiconportal.com/AECAPC/2015/abstract/MT-P-36.pdf |
| 주기를 줄이면 고장이 감소 | Nowlan & Heap (1978), 항공기 분석 대상 품목 89%에서 뚜렷한 마모 구간 없음. NASA (2008)는 분해정비가 초기고장을 다시 도입할 수 있다고 경고 | 역사적 다산업 근거; 팹 고장률로 전이 금지. https://omdec.com/wikifiles/nowlanHeap.pdf ; https://www.nasa.gov/wp-content/uploads/2023/02/nasa_rcmguide.pdf |
| 정비 자원을 통합하면 항상 빨라짐 | Song, Tucker, Murrell (2015), 응급실 현장 비교에서 전담 대기열의 대기 및 체류시간이 통합 대기열보다 짧았음 | 타 산업 관측 연구, 자원 책임/행동이 변할 때의 반례; 반도체 인력 증원의 효과 추정 아님. https://doi.org/10.1287/mnsc.2014.2118 |
| CMMS 마감 timestamp = 실제 작업 완료 | Conte 등 (2021), HVAC 작업지시 21,107건 중 19,597건의 마감일이 금요일에 집중 | 직접 산업 유지보수 데이터 품질 사례; 실제 복구일은 별도 검증 필요. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932288 |
| 취소·자연회복을 검열한 1-KM = 개입 효과 발현 확률 | Lacny 등 (2018)의 55개 연구 메타분석에서 경쟁위험을 무시한 추정치가 CIF보다 높았음 | 통계방법 오용의 실증; 의료의 효과량을 AMS에 이식할 수 없음. https://doi.org/10.1016/j.jclinepi.2017.10.006 |
| 예측 후보 중 최고 효과 = 실제 최고 효과 | Smith & Winkler (2006), 무편향 개별 추정도 선택 후에는 낙관 편향 가능 | 결정이론 결과; AMS에서의 규모는 미측정. https://doi.org/10.1287/mnsc.1050.0451 |

이 보고서는 정비 인력·주기 변경이 항상 실패한다고 주장하지 않는다. 실패 모드, 작업창, 위험도 및 실제 배정이 맞는 경우에는 유용할 수 있다. 반대 증거를 판정 계약에 넣어 기존 긍정적 결과가 성립하는 범위를 좁히는 것이 목적이다. 동일 팹에서 인력이나 PM 주기 변경의 첫 영향 작업 지연을 직접 측정하고 독립 재현까지 한 공개 실패 연구: **not found**. 그런 논문이 없다는 증명은 아니다.

### 0.1 내부 수치가 말하는 것과 말하지 않는 것

사용자 제공 잠정 계측: 62개 pinned moments, 평가 가능한 사건 81개. 검출 59/65, 정확 설비 14/71(복수 답 42/71), 원인 8/71, 연결 레버 7/71, 실제 해결 0/81. 고장 설비 직접 정비 5/5 물리 해소, 최상위 의심 설비 적중 16/92. 후보 평가 약 79초, 계산 예산 약 120초. 소모품 5건 중 4건은 이미 정비 승인, 사람/사고/차량 사건은 짧고 자연 종료 가능. 내부 프로젝트 브리프 01-FACTORY-SIM-BRIEF.md 및 사용자 질의(외부 공개 실측 출처: not found). 분모가 서로 다르므로 단계별 비율을 곱하지 않는다.

직접 정비의 성공은 특정 설비의 물리적 조치를 검증한 것이지 교대 증원 또는 주기 조정의 성공률을 증명하지 않는다. 0/81은 기존 종합 판정 계약의 결과이며, 정책 효과가 물리적으로 항상 0이라는 뜻도 아니다. F106에서 추정해야 할 것은 실제 변경 가능한 정책의 실행 지연과 그 이후의 차이이다. 계산 79초는 벽시계 CPU 시간, 정비 응답 지연은 시뮬레이션 내 물리/운영 시간이다. 공장판 tick 길이는 질문에 없으므로 물류판의 30초를 이식하지 않는다.

## 1. (a) 운영적 정의에서 생기는 식별 실패

### 1.1 결정, 활성화, 작업 차이, 정상 복귀, 효과를 분리한다

아래는 기존 F106 정의를 반증 가능하게 확장한 본 연구의 계측 제안이다. 표준에서 그대로 인용한 규정이 아니다.

| 기호/단위 | 정의 | 실패 시 해석 |
|---|---|---|
| $t_d$ [h 또는 min] | 정책 승인/실행 결정 시각, 추적의 공통 원점 | 추천 생성 시각·승인 시각을 혼용하지 않음 |
| $t_e^a$ [h] | 팔 $a$의 변경 규칙이 실제 집행되는 시각 | 교대·교육·권한·안전 승인으로 미활성 가능 |
| $T_J$ [h] | 동일 상태에서 두 정책의 최초 실제 작업 실행 차이까지 시간 | 파라미터 수정 자체나 단순 예약은 실행 차이가 아님 |
| $T_R$ [h] | 대상 설비의 기능 복구 상태가 기준과 최초로 달라지는 시점 | 변화가 좋은 방향인지 별도 표시 |
| $T_G$ [h] | 정비 후 품질검증 통과 및 생산 허용 차이의 최초 시점 | 기술 작업 종료와 정상 생산 가능은 다름 |
| $D^a(H)$ [equipment-h] | 결정 이후 동일 추적기간 $H$에 걸친 정지 설비시간 적분 | PM, CM, 재정비, 품질검증 정지를 포함하되 중복 없음 |
| $\Delta D(H)$ [equipment-h] | $D^0(H)-D^1(H)$, 양수만 정지 절감 | 최초 영향이 빠르더라도 음수 가능 |

출처/동기: Toshiba 정비 후 조립·오염 사례 https://www.semiconportal.com/AECAPC/2015/abstract/MT-P-36.pdf ; NIST 작업지시 시각 오류 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932288 ; 기존 정의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md

작업 $j$의 시작, 기술작업 종료, 생산 허용을 각각 $s_j,b_j,u_j$라 하면 $s_j\le b_j\le u_j$인 연속 정상 사례조차 $u_j=b_j$라고 둘 이유는 없다. 정비 품질검증 실패 시 $u_j$ 자체가 관측되지 않거나 재정비 후의 시점이 된다. 부분 복구, 재발, 여러 작업의 중복 정지는 작업지시별 기간 합으로 계산하지 말고 설비 상태 구간의 합집합으로 집계한다.

$$
D^a(H)=\sum_{m\in\mathcal M}\int_{t_d}^{t_d+H} I_m^a(t)\,dt
$$

$m$은 설비 ID, $I_m^a(t)$는 해당 정책에서 사전에 선언한 정지 상태의 지시변수(0/1), $H$는 동일 기간 [h]. 달력 정지와 실제 생산 요구 구간의 정지를 각각 기록한다. 생산량·품질 손실과 정지시간은 별개의 결과이다. 이 수식은 제안 평가 정의이다.

작업의 양팔 대응은 자산 ID, 작업 생성 원인/회차 ID, 정비 유형 및 정책에 불변인 발생 식별자로 연결한다. 순차 발급 번호만으로 조인하면 한쪽에서 생성/취소된 PM 이후 모든 작업이 잘못 대응할 수 있다. 첫 실행 차이의 정의는 작업이 양팔에서 다르거나 한 팔에만 존재하는 경우를 포함한다. 취소·계획상 변경은 별도 이벤트로 기록한다. 최초 영향은 인과적 순편익이 아니라 동작 차이이다.

### 1.2 관측 단위와 결정 당시 가용 정보

- 1차 의사결정 단위: 정책 버전 × 결정 스냅샷 × 독립 시드(또는 독립 현장 팀/기간). 하나의 공유 큐 안에서 발생한 여러 작업을 독립 정책 표본으로 계산하지 않는다.
- 관측 단위: 작업지시 상태 전이, 인력-교대-자격 구간, 자재와 안전 잠금, 설비 상태 및 생산 허용 구간.
- 결정 정보 집합 $\mathcal F_{t_d}$는 등록 당시 알려진 backlog, 예정 작업의 당시 버전, 교대표, 자격/이동/휴게, 승인/재계획 규칙, 관측 사용연령 및 추정 잔여 작업량으로 제한한다. 미래의 실제 서비스시간, 실제 수명, 결품 해소와 미래 고장 정답은 평가에만 사용한다.
- 이벤트 발생 시간과 시스템에 기록된 시간을 이원화한다. 예컨대 보고가 늦었다면 실제 과거 사건이라도 결정 시점에 읽을 수 없던 내용이다.

마지막 사항의 동기: Conte 등(2021), NIST 사례 https://www.nist.gov/publications/impact-data-quality-maintenance-work-order-analysis-case-study-historical-hvac 및 Hodkiewicz & Ho (2016), Journal of Quality in Maintenance Engineering 22(2), 146–163, https://doi.org/10.1108/JQME-04-2015-0013. 이는 TAKT 계측 계약 제안이지 두 논문의 규범 문구가 아니다.

### 1.3 관측 자료로는 정책 인과효과가 식별되지 않는 예

정비 증원을 backlog가 폭증한 날에만 한다고 하자. 관측 결과는 증원일의 평균 대기가 더 길 수 있다. 반대로 최고 고장률 시점 직후 평균으로 회귀하면 정책에 실효가 없어도 전후 평균이 좋아질 수 있다. 이는 인과의 비식별에 대한 구성 반례이며 실제 TAKT의 계측 결과가 아니다.

목표는 $\mathbb E[D^0(H)-D^1(H)\mid X_d=x]$이며, 단순히 $\mathbb E[D\mid a=0,X=x]-\mathbb E[D\mid a=1,X=x]$를 계산하려면 조건부 교환가능성, 일관성, 양의 배정확률 및 간섭에 대한 적절한 단위 정의가 필요하다. 공유 정비팀은 한 설비의 정책이 다른 설비의 결과에 영향을 미치므로 개별 설비 독립 효과로 환원하기 어렵다. 이미 승인된 소모품 정비는 대안이 존재하지 않는 구조적 비적격 사례일 수 있다. 새 정책이 실제 시행된 결정만 골라 평가하는 것은 시행 전 지연과 취소를 제외하는 선택이다. 기준 원점을 승인 시각으로 맞추고, 원래 계획된 정책 기준 평가와 실제 시행자만의 조건부 평가를 분리한다. 방법의 기존 공통 근거: Hernán 등(2016), Journal of Clinical Epidemiology, https://doi.org/10.1016/j.jclinepi.2016.04.014 (일반 보고서와 중복되는 방법론 출처). 이 보고서는 반례에 집중한다.

## 2. (b) 대기열 방법의 실패 조건: 정상성보다 더 어려운 구조 문제

### 2.1 추가 인력의 수와 실제 가용 자격을 혼동

정비 인력이 $c$명이라 하더라도 특정 작업 $j$에 할당할 수 있는 인원은 시간별 자격·출근·다른 업무·예약·부품·설비 격리 조건에 좌우된다. 단순 큐에서 서비스율을 $c\mu$로 바꾸는 모델은 신규 인력이 즉시 동질 서버가 된다는 강한 가정을 포함한다.

제안한 최소 제약(작업 $j$, 인력 $k$, 시간 $t$):

$$
x_{jk}(t)\in\{0,1\},\quad \sum_j x_{jk}(t)\le A_k(t),\quad
x_{jk}(t)\le S_{jk}(t)E_j(t)
$$

$A_k(t)$는 실제 가용 여부, $S_{jk}(t)$는 자격/접근 허용, $E_j(t)$는 작업의 모든 선행조건 충족 여부. 최소 동시 인원 $m_j$가 필요하면 작업 활성 $z_j(t)$에 대해 $\sum_k x_{jk}(t)\ge m_jz_j(t)$ 및 $x_{jk}(t)\le z_j(t)$. 이미 잠긴 작업 및 이동 중 인력은 해당 시간 가용 용량에서 제외하고 노동량 장부와 중복 계산하지 않는다. 단일 기술자에게 서로 다른 작업의 기술 집합을 동시에 요구하는 경우에는 역할별 매칭 제약이 추가된다. 단위는 0/1과 인원 [명]. 실제 서비스 속도 $v_j(\{k:x_{jk}=1\},t)$ [작업량/h]는 사람 수에 선형 비례한다고 가정하지 않는다. 다중 자격·안전 업무의 공장별 계수: not found.

Hopp, Tekin, Van Oyen 등의 유연성 논의와 별개로, 제조업 유지보수의 직접 연구인 Hopp 계열의 “Chained cross-training of workers for robust performance” (IIE Transactions, DOI https://doi.org/10.1080/07408170490487713)는 제한적 교차교육의 장점을 모형으로 보이면서도 교육 비용과 시간, 책임 모호성, 독립 작업·병렬 큐 가정을 명시한다. 이번 검색은 출판사 초록 확인까지만 가능했다. 정확한 서지 저자/권호는 아래 별도 확인 없이 수치 인용하지 않으며, 이 연구의 특정 증원 지연 수치: not found.

### 2.2 통합 큐의 반례: 행동과 라우팅이 변하면 효과 방향도 달라진다

Hummy Song, Anita L. Tucker, Karen L. Murrell (2015), The Diseconomies of Queue Pooling: An Empirical Investigation of Emergency Department Length of Stay, Management Science 61(12), 3032–3053. https://doi.org/10.1287/mnsc.2014.2118 ; 출판사 https://pubsonline.informs.org/doi/10.1287/mnsc.2014.2118

2007–2010년 응급실 자료의 차이의 차이 분석에서 전담 큐는 공통 공정성 제약을 가진 통합 큐보다 평균 체류와 대기가 짧게 나타났다. 저자는 자원 및 환자 책임의 차이를 가능한 메커니즘으로 제시했다. 정비팀 통합에도 그 효과가 그대로 발생한다는 뜻은 아니다. 다만 DES에서 인력 수만 바꾸면서 작업 인수인계, 재진단, 우선순위 책임과 정보 공유 비용을 불변으로 두면 이러한 방향 전환을 표현할 수 없다.

Nur Sunar, Yichen Tu, Serhan Ziya (2021), Pooled vs. Dedicated Queues when Customers Are Delay-Sensitive, Management Science 67(6), 3785–3802, https://doi.org/10.1287/mnsc.2020.3663. 도착자가 큐를 보고 참여 여부를 정하는 수학적 모형에서는 통합이 사회적 후생과 체류시간을 악화시키는 조건이 존재한다. 이는 정비 요청이 지연되거나 취소되는 내생적 상황을 검토할 동기일 뿐, 작업자가 환자/고객처럼 행동한다고 가정하거나 후생 감소량을 공장으로 옮길 근거는 아니다.

Mor Armony, Guillaume Roels, Hummy Song (2021, 온라인 2020), Pooling Queues with Strategic Servers: The Effects of Customer Ownership, Operations Research 69(1), 13–29, https://doi.org/10.1287/opre.2020.2004. 서비스 담당자의 노력 선택이 내생적이면 통합의 효과가 사라지거나 전담이 유리할 수 있다는 이론적 반례다.

**TAKT의 반증 조건:** 순수 증원과 팀 간 이동을 별도 레버로 분리. 기존 인력을 재배치하는 경우 공장 전체의 대상 외 손실도 포함한다. 추정기가 인원 증가 또는 풀 통합에 일률적인 양의 효과를 부여한다면 반례 시험을 통과할 수 없다. 완전 추가 인력, 동일 서비스시간, 동일 고장 및 자원 제약, 기존 일정을 그대로 유지하는 선택이 가능하다면 최적 스케줄의 달성 가능한 목적값은 악화될 이유가 없다(기존 해가 새 가능집합에 포함됨). 그러나 실제 디스패치 규칙이 최적이지 않거나 상태 전이가 변하면 이 수학적 포함관계는 정책 실행의 성과 보장이 아니다.

### 2.3 확정 일정과 정책 활성: 대기열 소진과 정책 효과를 동일시하지 않는다

잠긴 PM의 변경 금지, 부품 미도착, 작업 시작 전에 필요한 검사, 훈련/인증, 우선순위 변경 및 취소는 모두 $t_e$와 $T_J$의 관계를 바꾼다. 제안하는 활성 조건:

$$
G(t)=I_{\mathrm{approved}}(t)I_{\mathrm{roster}}(t)I_{\mathrm{qualified}}(t)I_{\mathrm{version}}(t),\quad
t_e=\inf\{t\ge t_d:G(t)=1\}.
$$

각 항은 승인, 교대표 효력, 자격, 배정기의 정책 버전 확인 여부다. 특정 주기 변경에서는 roster 및 qualified를 실제 정책의 해당 조건으로 대체한다. 유한 추적기간 동안 집합이 비면 미활성이다. $G$가 다시 0으로 바뀔 수 있는 정책은 활성 지속 상태까지 저장한다. 이미 확정된 작업을 신규 정책으로 다시 계산할 수 있는지는 별도 버전 규칙이다. $T_J$는 승인 직후에도, 교대 시작 직후에도 반드시 발생하지 않는다. 활성 이후 실제로 작업 차이가 난 경우에만 관측한다.

현장 반례: City of Richmond Auditor (2018), Citywide Facilities Maintenance audit, https://www.rva.gov/sites/default/files/Auditor/documents/2018/2018-06_FacilitiesMaintenance.pdf. 공공시설 PM의 계획된 완료기한과 실제 작업완료가 어긋난 사례가 보고됐고, 업무 기록 누락도 발견됐다. 이 자료는 팹 인력 증원의 지연분포가 아니며 감사 대상의 조건이 필요하다. 다만 예정일을 작업착수일로 읽는 관행의 위험을 보여준다.

### 2.4 주기 단축의 무효·역효과를 표현할 수 있는 모형

F. Stanley Nowlan & Howard F. Heap (1978), Reliability-Centered Maintenance, U.S. Department of Defense, AD-A066579, §2.8. https://omdec.com/wikifiles/nowlanHeap.pdf. 저자는 항공기 품목들의 조건부 고장확률 형태를 비교하여 명확한 마모 구간이 없는 품목에서 고정 연령 폐기의 한계를 지적했다. NASA, Reliability-Centered Maintenance Guide for Facilities and Collateral Equipment (2008), §4.1.5, Fig. 4-5, https://www.nasa.gov/wp-content/uploads/2023/02/nasa_rcmguide.pdf. 후속 역사적 비교에서도 연령에 따른 교체가 모든 고장모드에 타당하지 않으며, 정비가 안정된 계통에 초기고장을 다시 도입할 수 있다고 설명한다. 두 자료의 적용 대상은 우리 반도체 장비가 아니다.

이를 수학적으로 반증할 수 있는 간단한 경우를 구성한다. 완전갱신, 가동시간 연령 $X\sim\mathrm{Exp}(\lambda)$ [h], 고장 시 교정정비 $d_c$ [h], 연령 $\tau$ [h]에 예방정비 $d_p>0$ [h], 서비스 인력과 부품은 항상 가용, 정비시간에는 고장이 진행되지 않는 단일 설비를 가정한다. $\lambda$는 가동시간당 고장률 [1/h]. 메모리리스 고장모드에서 주기를 줄여도 가동시간당 고장률은 바뀌지 않는다.

$$
U(\tau)=\mathbb E[\min(X,\tau)]=\frac{1-e^{-\lambda\tau}}{\lambda}
$$

$$
B(\tau)=d_c(1-e^{-\lambda\tau})+d_p e^{-\lambda\tau},\quad
\frac{B(\tau)}{U(\tau)}=\lambda d_c+\frac{\lambda d_p}{e^{\lambda\tau}-1}.
$$

$U$는 갱신 주기의 평균 가동시간, $B$는 평균 정지시간, 둘 다 [h/cycle]. 장기 정지 비율은 $B/(U+B)$로 무차원이다. $\tau$를 줄이면 두 번째 항이 커져 정지 비율이 증가한다. $\tau\to\infty$이면 PM 항이 사라진다. 이는 위 가정에서 직접 적분하여 얻은 구성 반례이며 실측치가 아니다. 안전 검사, 숨은 고장 발견, 연령 의존 고장, 복합 유지보수 및 품질 회복에서는 결론이 바뀔 수 있다. 정비 주기가 안전 제약이라면 경제적 반례만으로 주기 연장을 권고하지 않는다.

미국 NRC는 원자력 발전소 Maintenance Rule(10 CFR 50.65)의 점검에서 고장 예방과 예방정비로 인한 비가용성의 균형을 요구한다. 공식 규정·지침 https://www.nrc.gov/facilities-safety/operating-reactors/reactor-safety-information-topics/operating-reactor-maintenance-effectiveness/regulations-and-guidance ; 점검 지침 IP 71111.12(2002) https://www.nrc.gov/reading-rm/doc-collections/insp-manual/inspection-procedure/ip7111112.pdf (검색 추출문에서 확인). 이는 원자력 규칙이지 팹에 적용되는 법령이 아니다. 그러나 정비에 따른 정지도 성과의 분자에 포함해야 하는 이유의 권위 있는 예이다.

### 2.5 반도체에 직접 해당하는 역효과: 정비가 신규 이상을 유발

Daisuke Tokiwa, Junji Sugamoto, Jun Morimoto (2015), Detection of incorrect assembly in equipment maintenance using EES data, AEC/APC Symposium Asia 2015, Toshiba Yokkaichi Operations, pp. 1–2. https://www.semiconportal.com/AECAPC/2015/abstract/MT-P-36.pdf. 공개 발표 원문에서 식각 장비 하부 전극 조립과 청정 상태가 정비 결과에 영향을 미치는 사례를 확인했다. 조립 불량에서는 heater power 수렴이 느려지고, 오염은 helium pressure 변화로 나타났다. 정비 후 문제가 생산 중 발견되면 wafer 폐기와 재세정으로 이어질 수 있다. 저자들은 평균·최대·최소만으로 작은 변화의 탐지가 어려워 EES 신호를 활용했다. 공개 자료에는 전체 정비 작업 수 대비 오류 발생 확률, 작업 후 검증시간의 분포, staffing 변경 효과량은 제시되지 않음(not found).

제안 상태 전이: down → assigned → repair → qualification → available, qualification 실패 시 rework/hold → 재검증. 예시 지표:

$$
q=\frac{\#\{\text{검증 실패한 첫 정비 회차}\}}{\#\{\text{첫 검증 결과가 관측된 적격 정비 회차}\}},
\qquad
L_{\rm lost}=\#\{\text{정비 유발 불량으로 폐기된 wafers}\}.
$$

$q$는 작업당 확률 추정치이며 추적이 충분하지 않은 회차를 분모와 함께 별도로 표시한다. $L_{\rm lost}$의 단위는 wafers. 무검증 가정은 q=0을 뜻한다. TAKT의 12공정별 q 및 재검증 기간: not found. 정비작업이 끝나면 무조건 고장 상태가 지워지는 코드는 이 사례의 메커니즘을 표현하지 못한다. 다만 Toshiba 보고서에서 AMS의 fishbone이나 PCA 전체 파이프라인의 실패율을 추정할 수는 없다.

### 2.6 경쟁위험과 검열의 실패: 효과가 없는 경우를 잃어버리지 않는다

최초 효과 사건의 종류를 J(해당 정책의 첫 영향 작업), N(대상 이상 자연회복으로 해당 조치 목적 소멸), C(정책 취소/대체), L(다른 조치로 기존 목적 소멸), A(행정적 추적 종료)로 나누자는 제안이다. 자연회복 뒤에도 장기 인력 정책이 미래 다른 작업에 영향을 줄 수 있으므로 N은 '해당 고장 해소'라는 사건 정의에서만 경쟁 사건이다. 공장 전체 첫 영향 작업 J에서는 단순 자연회복이 항상 경쟁 사건인 것은 아니다. 재승인/재활성화 가능한 것은 다상태 모형으로 표시하고, 실제 불가능하게 만드는 사건만 흡수 경쟁 사건으로 둔다.

시간 $t_l$의 risk set $Y_l$ [결정 건수], 모든 경쟁 사건 수 $d_l$, 목표 사건 수 $d_{Jl}$라고 하면 Aalen–Johansen 형태의 누적발생함수:

$$
\widehat S(t)=\prod_{t_l\le t}\left(1-\frac{d_l}{Y_l}\right),\qquad
\widehat F_J(t)=\sum_{t_l\le t}\widehat S(t_l-)\frac{d_{Jl}}{Y_l}.
$$

$S$는 어떤 흡수 사건도 아직 발생하지 않은 확률. $F_J$는 최초 사건이 J이고 t까지 발생할 확률. 행정 검열은 해당 추정의 독립 검열 조건을 점검한다. N/C/L을 단순 우측 검열한 $1-\widehat S_{KM,J}$는 경쟁 사건이 있는 현실의 $F_J$와 다르다.

Austin, Lee & Fine (2016), Introduction to the Analysis of Survival Data in the Presence of Competing Risks, Circulation 133(6), 601–609, https://doi.org/10.1161/CIRCULATIONAHA.115.017719 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4741409/ (검색 추출문, 직접 페이지 CAPTCHA). Lacny, Wilson, Clement, Roberts, Faris, Ghali, Marshall (2018), Kaplan–Meier survival analysis overestimates cumulative incidence of health-related events in competing risk settings: a meta-analysis, Journal of Clinical Epidemiology 93, 25–35, https://doi.org/10.1016/j.jclinepi.2017.10.006 ; https://pubmed.ncbi.nlm.nih.gov/29045808/ (초록).

구성 반례: 10개 독립 결정이 완전 추적되고, 5개는 1h에 해당 고장 자연회복, 2개는 2h에 정비로 첫 영향, 나머지 3개는 3h 추적 종료라고 하자. 3h 내 실제 목표 발생률은 2/10=0.2. 자연회복을 단순 검열하고 KM을 사용하면 2/5=0.4이다. CIF는 $0.5\times 2/5=0.2$. 이는 합성 산식이지 AMS 비율이 아니다. '효과 있는 작업의 중앙값 2h'를 전 결정의 중앙 응답시간이라고 보고하면 잘못이다. 목표 CIF가 0.5에 도달하지 않으면 중앙값은 해당 범위에서 미도달.

고정 H의 모든 결정에서 미발현/취소를 누락하지 않고 $\Pr(T_J\le H)$를 보고한다. 정비 자체의 효과가 없는 것, 추적 종료 전에 발현되지 않은 것, 구조적으로 시행 불가능한 것을 구별한다. 영향 시각 예측과 정지시간 예측의 평가 표본을 독립시켜 분모를 보존한다.

### 2.7 CMMS 시각이 틀리면 정교한 DES도 잘못 보정된다

Anna Conte, Coline Bolland, Lynn Phan, Michael Brundage, Thurston Sexton (2021), The Impact of Data Quality on Maintenance Work Order Analysis: A Case Study in HVAC Work Durations, 6th European Conference of the PHM Society, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932288 ; 공식 서지 https://www.nist.gov/publications/impact-data-quality-maintenance-work-order-analysis-case-study-historical-hvac. §3.2 및 Table 3에서 마감일이 한 요일에 몰린 현상을 확인했다. §4–5의 MCAR/MNAR 제거 실험에서는 작업 유형에 의존하는 누락이 평균 KPI 자체를 바꿀 수 있었다. 보정 기준도 실측 완전 정답이 아니라 합성 기준이라는 한계가 있다.

정비 실제 완료시간 $b_j$와 행정 마감시간 $\tilde b_j=b_j+e_j$를 구별한다. 관측 경과 $\tilde b_j-r_j$를 서비스시간으로 사용하면 대기 및 기록 지연 $e_j$가 함께 혼입된다. 평균 편향은 같은 완전 관측 표본에서 $\mathbb E[\tilde b-b]=\mathbb E[e]$이다. 누락이 작업 길이와 연결되어 있으면 완전 사례 평균 $\mathbb E[b-r\mid R=1]$도 모집단 평균과 달라진다($R$은 해당 관측값 존재 지시변수). 데이터량 증가만으로 이 구조적 편향이 사라지지 않는다.

실제 완료가 마지막 정리일과 현재 정리일 사이에 있었다는 가설을 검증할 수 있다면 구간 검열 $(l_j,u_j]$로 다룬다. 우도 기여는 분포함수 $F$에 대해 $F(u_j)-F(l_j)$. 단, 기록 누락이 비무작위인 경우 구간 검열 우도만으로 비식별 문제가 해결되지 않는다. 작업 유형/긴급도별 결측률·요일별 생성/착수/마감·센서상 실제 재가동과의 차이를 먼저 조사한다. 이는 NIST 사례로부터 유도한 데이터 계약이다.

Melinda Hodkiewicz, Mark Tien-Wei Ho (2016), Cleaning historical maintenance work order data for reliability analysis, Journal of Quality in Maintenance Engineering 22(2), 146–163, https://doi.org/10.1108/JQME-04-2015-0013 ; https://research-repository.uwa.edu.au/en/publications/cleaning-historical-maintenance-work-order-data-for-reliability-a/. 중장비 CMMS에서 위치, 고장모드, 정비조치, 상태 코드의 누락·오류가 관찰되었다. 기술자 자유문 및 현장 관행을 이용한 규칙적 정제는 도움이 되지만, 정제한 결과가 곧 실제 시각의 독립 검증은 아니다. 원문 전문은 구매 접근, 공개 초록 확인.

## 3. (c) 보고된 반대 수치와 전이의 한계

숫자들은 서로 다른 결과 변수와 분모를 가진다. 절대로 팹 정비 지연 계수로 합치지 않는다.

| 연구 / 조건 | 보고 수치, 단위 및 분모 | 이 수치로 할 수 없는 것 |
|---|---|---|
| Nowlan & Heap, 1978, 항공기 분석 품목 | 89%: 분석 품목 중 뚜렷한 wear-out zone이 없는 품목. 품목 전체 표본수는 이번 조사에서 not found. | 반도체 고장 사건의 89%가 무작위라는 주장. https://omdec.com/wikifiles/nowlanHeap.pdf |
| NASA RCM Guide, 2008, 역사적 UAL 1968·Bromberg 1973·미 해군 1982 연구 종합 | 자료의 표현상 비연령 특성 77–92%, 연령 관련 8–23%. 도표의 분모는 연구별 분석된 품목/장비 형태; 각 표본수 not found. | Fig. 4-5의 A–F 명명은 고전 자료와 다르므로 글자별 수치를 무비판적으로 합치지 않는다. 팹의 분포·현대 고장률 아님. https://www.nasa.gov/wp-content/uploads/2023/02/nasa_rcmguide.pdf |
| Song, Tucker, Murrell, 2015, ED 관측 비교, 2007–2010 | 전담 방식: 비교군 대비 평균 체류 17% 감소, 평균 대기 9% 감소; 중간 중증도 환자 예시는 각각 39min, 4min 감소. 분모는 기존 평균 지표. | 작업당 정비시간 감소율, 인력 1명 증가의 효과, 팹의 보편 계수로 전이 불가. https://doi.org/10.1287/mnsc.2014.2118 |
| Sunar, Tu, Ziya, 2021, 자발적 참여/이탈 큐 모형 | 일부 수치실험에서 사회적 후생 95% 초과 감소; 분모는 전담 큐의 후생. | 생산 정지 또는 작업 대기 감소율로 오독 금지. https://doi.org/10.1287/mnsc.2020.3663 |
| Conte 등, 2021, HVAC 기록 | 금요일에 마감된 19,597/21,107건(약 93%), 마감 기록 기준. 누락 실험 0–90%, 10% 간격으로 제거. | 93%의 실제 작업이 금요일 완료되었다는 해석 및 팹 보정계수. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932288 |
| Joseph H. K. Lai (2015), Maintenance performance: examination of the computer-aided maintenance data of a large commercial building, Journal of Performance of Constructed Facilities 29(4) | 17,364 작업지시 중 시각 순서 오류 632건, 시각 등 누락 388건; 제외 후 16,344건 분석. 단위 작업지시. | 전체 팹의 CMMS 오류율로 일반화 불가. https://doi.org/10.1061/(ASCE)CF.1943-5509.0000619 ; 저자 공개본 https://ira.lib.polyu.edu.hk/bitstream/10397/36084/1/a0751-n06_35-ExamCAMS%28JoPCF%29_10Mar2014.pdf |
| Richmond City Auditor (2018), DPU 시설 유지보수 감사, p.21 | 완료된 PM 48건의 기한 대비 평균 완료 지연 177일. 감사한 완료 작업지시 81건 중 노동 비용 기록 68건, 작업내용 79건, 재료 비용 기록 0건. | 인력 증원 뒤 작업 응답이 177일이라는 뜻이 아님. 마감 오류 및 계획 이행 문제를 구분해야 함. https://www.rva.gov/sites/default/files/Auditor/documents/2018/2018-06_FacilitiesMaintenance.pdf |
| Lacny 등, 2018, 의료 메타분석 | 77개 문헌 중 55개 메타분석, KM/CIF pooled ratio 1.41 (95% CI 1.36–1.47); 경쟁 사건 비율이 높은 연구군 2.36 (1.79–3.12). 분모 CIF 확률 추정치. | 공장의 경쟁 사건 보정 상수를 1.41로 고정해서는 안 됨. https://doi.org/10.1016/j.jclinepi.2017.10.006 |
| Tokiwa 등, 2015, 식각 챔버 | 조립 불량/오염 사례의 방향성 확인; 표준화 오류율, 정비 후 검증 분포 not found. | 기계별 정비 유발 실패 확률을 임의 부여하지 않음. https://www.semiconportal.com/AECAPC/2015/abstract/MT-P-36.pdf |

추가로, 기존 일반 보고서가 이미 확인한 Yao 등(2004), IEEE Transactions on Semiconductor Manufacturing 17(3), 345–356의 1주 팹 시뮬레이션에서는 11대 중 10대의 처리량 차이가 통계적으로 유의하지 않았다. 이는 무효를 증명한 것이 아니라 표본과 결과에 따라 전역 개선이 개별 장비의 개선을 보장하지 않는 사례이다. 이번 보고서의 신규 출처는 아니며 중복을 밝힌다. 원문 https://terpconnect.umd.edu/~marcus/docs/ieee-sm.pdf ; 기존 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md

**명시적 미발견:** 반도체 공정별 증원 승인→자격 획득→활성→첫 영향 작업 p50/p90; 주기 변경 승인→첫 영향 작업 실측 분포; 유지보수 직후 유발 오류의 12공정별 확률과 수율 손실 계수; 전후 정책 변화의 무효/역효과에 대한 독립 재현 연구; 사람·사고·차량 사건을 정비 레버로 단축하는 검증된 계수: 모두 not found. 수치가 없는 곳에 문헌의 일반값을 삽입하지 않는다. 전이는 동일 고장모드, 작업유형, 자격 매칭, 확정 일정, 결품, 초기 큐, 현장의 기록 방식 및 평가 기간을 확인한 뒤 해당 계수를 재측정할 때에만 허용한다.

## 4. (d) 공개 검증 자료에 대한 회의적 감사

기존 F106은 NYC AMPS, SMT2020 등을 검토했다. 이번에는 정비 기록의 정보 손실을 드러내는 새 후보를 우선한다. 공개 링크의 존재와 원자료를 직접 다운로드하여 유효성을 확인한 상태를 구별한다.

| 자료 / 실제성 | 접근 및 원문 | 실제로 시험할 수 있는 것 | 결손 및 전이 한계 |
|---|---|---|---|
| NIST Nestor excavators, Hodkiewicz & Ho의 중장비 작업지시 관련 예제 | 공개 API 문서, load_excavators(cleaned=False/True). https://pages.nist.gov/nestor/nestor/datasets/ ; 도구 공개 도메인 안내 https://pages.nist.gov/nestor/ ; 개별 데이터 재배포 조건의 독립 확인 not found | BscStartDate, 자산(A–E), 작업지시 자유문, repair/replacement 구분, 비용 AUD의 원본·정제 비교 | 착수/종료/실제 복구, 가용 인력·교대·정책 버전 없음. 원자료 다운로드 미실행. 도구의 공개 도메인과 원자료 라이선스 동일시 금지 |
| BPI Challenge 2013, Volvo IT Belgium의 VINST 사건/문제 관리 이력 | 대회 주최자 페이지에서 XES, 원 CSV, 설명 및 매뉴얼 다운로드 제공. https://ais.win.tue.nl/bpi/2013/challenge.html ; incidents DOI https://doi.org/10.4121/500573e6-accc-4b0c-9576-aa5468b10cee ; 개별 데이터 재배포 라이선스 not found | timestamp와 case ID 기반 상태 전이, 팀 간 왕복/대기 상태, open vs closed 사건 분리, 로그 감사 | IT 서비스 이력이지 반도체 설비 정비 아님. 전체 교대 근무자, 유휴 용량, 공장 정지, 인력 정책 로그 없음. DOI 직접 열기 실패, 대회 원 페이지 확인; 파일 미다운로드 |
| NYC Parks AMPS Work Orders / Labor (기존 보고서) | 정부 공개 자료, NYC 조건. https://data.cityofnewyork.us/Environment/Asset-Management-Parks-System-AMPS-Work-Orders/8sdw-8vja ; https://data.cityofnewyork.us/City-Government/Asset-Management-Parks-System-AMPS-Labor/xzj8-i3jk ; https://data.cityofnewyork.us/stories/s/Terms-of-Use/k9k7-3cje/ | 작업지시와 기록된 노동 투입의 키 연결, 예정일과 마감일 분포 비교 | 노동 투입 이력은 전체 staffing roster가 아님. 행정 종료=정비 종료 가정 금지. 원자료 다운로드/결측률 계산 미실행; 이번에는 기존 보고서의 확인을 참조 |
| Conte 등 2021 HVAC 기록 분석 | NIST 무료 공개 논문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932288 | 요일 마감 편향 및 태그 기반 누락 실험을 재설계하는 방법론 | 해당 개별 원자료 다운로드·라이선스 not found. 합성 수정값을 실측 기준으로 오인 금지 |
| Richmond 감사 및 Lai 상업건물 연구 | 감사 보고서 https://www.rva.gov/sites/default/files/Auditor/documents/2018/2018-06_FacilitiesMaintenance.pdf ; Lai 저자본은 개인 사용 허용, 기타 사용은 출판사 허락 필요 https://doi.org/10.1061/(ASCE)CF.1943-5509.0000619 | 현장 기록 오류·계획 불이행의 현실성 확인 | 개별 work order/roster 원자료 제공은 not found. 집계치만으로 작업 스케줄 재현 불가 |
| Aircraft maintenance work orders and parts, DatabaseSample (2026) | 공개 데이터 설명, CC0 1.0 표기. https://databasesample.com/datasets/aircraft-maintenance-work-orders-and-parts ; https://databasesample.com/datasets/aircraft-maintenance-work-orders-and-parts/t/work_orders | 합성 외래키·작업지시와 정비사 연결, 미완료 처리 테스트 | 제작자 스스로 가상 항공기/생성 규칙을 명시. 실제 정책 또는 작업 응답의 경험적 증거가 아님. CC0의 공개성은 현실성 보증이 아님 |

BPI 2013 문제 제공자가 제시한 wait-user 상태의 부적절한 사용 여부, 조직 간 사건 전가 및 팀 간 반복 이관은 정비 로그에서도 검토할 좋은 질문이다. 단, 주최자의 질문은 확인된 위반 결과가 아니다(https://ais.win.tue.nl/bpi/2013/challenge.html).

### 4.1 공개 이력의 근본적 식별 한계

기록된 기술자 작업 인시 합 $L(t)$는 가용 인력 $A(t)$와 다르다. 기간 동안 1명이 8h 일하고 나머지 모두 비가용인 경우와, 8명이 가용이지만 총 8 인시만 일한 경우는 동일한 작업 인시를 만들 수 있다. 따라서 인시만 관측한 데이터에서 전체 가용 용량, 잔여 용량, 추가 인력의 응답시간을 추론할 수 없다. 이 예는 구성한 비식별 사례이다. 활동별 합계와 전일 인원 수를 역산하는 임의 방법은 사용하지 않는다.

완전한 공개 검증 자료의 필요 필드: 정책 승인/활성 timestamp와 버전, 작업 요청/준비/착수/검증/복구 timestamp의 발생 및 기록 시각, 전체 교대표(유휴 인력·자격·휴게 포함), 예약/취소/재계획 이력, 설비 상태·생산요구·품질·부품 공급. 이 모든 것이 동일 공장, 시간축, 식별자로 연결되고 정책 전후를 보존한 공개 반도체 실측 원자료는 **not found**. 공개 부분자료의 테스트 통과를 실제 정책 효과 검증으로 승격하지 않는다.

### 4.2 재현 가능한 공개 데이터 감사 절차(제안)

1. 다운로드 가능한 파일을 날짜·스키마·SHA-256과 함께 동결; 원문 라이선스를 보존. 데이터 없음/접근 실패도 기록.
2. 상태별 행 수와 결측률, 중복·역순 timestamp, 요일/시간대별 생성·착수·마감 분포를 비교. 시간 정밀도가 일 단위면 임의로 00:00 착수로 치환하지 않는다.
3. 작업지시–노동 이력은 ID 조인하되 노동 행을 작업 수로 세지 않는다. 노동기록 존재 여부, 자격/기술 구분, 완료 상태·종료 시각 차이 및 변경 로그를 별도 표.
4. 원래 보고된 상태와 정제 버전을 함께 평가. 희귀 태그·긴급 작업·장시간 작업에서 누락이 많을 수 있다는 NIST 실험에 따라 MCAR와 MNAR 삭제 민감도를 각각 시험.
5. 시간 순서 보존 holdout. 로그에 없는 근무 인원과 정책 변경은 합성 값으로 명시하되 현장 정책효과의 정답으로 사용하지 않는다.

이 절차의 직접 동기: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932288 ; https://doi.org/10.1108/JQME-04-2015-0013 ; https://ais.win.tue.nl/bpi/2013/challenge.html. 실제 원자료 처리, 실측 보정 및 재현의 완료를 주장하지 않는다.

## 5. (e) 재현 가능한 적대적 비교: 반례를 먼저 통과해야 한다

기존 보고서의 A/B는 대기열을 포함한 증원의 양의 효과 예시였다. 이번 보고서는 세 종류의 실패와 방향 전환을 테스트한다. 아래 시간은 직접 구성한 합성 입력이며 논문의 실측치가 아니다. 실제 공장판 tick으로 환산하지 않는다.

### 5.1 사전 선언할 지표와 팔

각 결정 $i$에서 현재 활성 정책(기준)과 변경 정책을 비교한다. 각 팔의 스냅샷·난수 스트림·외생 사건은 일치시키되, 정책에 따라 달라지는 정비/고장/품질 상태 전이는 내생적으로 진행한다. 고장 난수의 순차 소비 순서가 달라질 수 있으므로 안정적인 설비·원인·발생 회차 키로 스트림을 분리하고, 정확히 동일한 정책 두 팔에서 경로가 일치하는지 먼저 시험한다. 서로 다른 갱신 결과에서 고장 발생 시각 자체를 무조건 동일하게 강제하지 않는다.

비교 모형: B0(즉시 효과, 모든 인력 동질, 정비 완료=복구라는 낙관 기준), B1(기존 F106의 상태 초기화 큐), B2(자격·예약·실제 활성·정비 검증/재정비·경쟁 사건·미발현을 포함한 큐). B0의 즉시효과 가정은 구성한 적대적 기준이지 업계의 표준 정책이라는 주장이 아니다.

$$
\Delta D_i(H)=D_i^0(H)-D_i^1(H),\quad
e_i(H)=\widehat{\Delta D}_i(H)-\Delta D_i^{\rm reference}(H)
$$

$$
BS(H)=\frac1n\sum_i [\hat p_i(H)-I(T_{J,i}\le H)]^2,\quad
MAE_D(H)=\frac1n\sum_i|e_i(H)|.
$$

$n$은 완전 H 추적을 갖는 독립 결정/시드 묶음 수, $\hat p_i(H)$는 사전 예측한 최초 작업 차이 발생 확률; BS는 무차원, MAE는 equipment-min 또는 equipment-h. 행정 검열이 H보다 이른 사례는 완전 추적과 구분하며 적절한 검열 조정을 검증한다. 방향 오류는 $\Delta D^{ref}<0$인데 예측이 사전에 정한 무시 가능 범위 밖 양수인 경우로 따로 집계한다. 용인 오차 $\epsilon_D,\epsilon_T$와 개선 기준은 개발 데이터 결과를 보기 전에 사용자가 승인한 판정 계약에 고정한다. 현재 산업 표준 수치 not found.

### 5.2 개발 사례 A: 증원했는데 아무 변화 없음

분 단위, H=16. 기존 기술 A 담당자가 한 명 있으며 여유 상태. X 고장은 t=0, 부품 t=10 도착 후 작업 가능, 작업 3분, 완료 즉시 복구. 변경 팔의 추가 A 인력은 t=2 활성. 예약 없음, 한 작업에 한 명, 작업시간 불변. 두 팔 모두 X는 [10,13) 실행, 정지 13 equipment-min. 첫 영향 없음(H까지 우측 검열), $\Delta D=0$. 추가 인력의 급여는 별도 비용 장부에서 오히려 불리할 수 있다. 부품이 없는 구간을 인력 증가로 제거하는 예측은 물리적으로 불가능하다.

### 5.3 독립 holdout 반례 B: 재배치로 대상은 좋아지나 전체는 나빠짐

H=10 및 16분을 사전 고정한다. A/B 작업 자격은 서로 다르고, B 인력은 A 자격도 있다. 기준은 A 인력 1명과 B 인력 1명. A 인력은 t=0–5에 이미 진행 중인 PM P로 잠김. X(A) 고장은 t=2, 즉시 준비, 작업 1분. Y(B) 고장은 t=3, 즉시 준비, 작업 1분. 변경 팔은 B 인력을 t=2부터 t=12까지 A 전담으로 재배치하여 B 작업 수행을 금지한다. 기존 A 인력은 B 자격 없음. 이동시간 0, 작업은 비선점, PM P와 두 CM은 서로 다른 설비, 종료 즉시 복구. 모든 시간은 분.

| 작업 | 기준 시작–종료 | 변경 시작–종료 | H=10 기준/변경 정지 [equipment-min] | H=16 기준/변경 |
|---|---|---|---|---|
| P | [0,5) | [0,5) | 5 / 5 | 5 / 5 |
| X | [5,6) | [2,3) | 4 / 1 | 4 / 1 |
| Y | [3,4) | [12,13) | 1 / 7 | 1 / 10 |
| 합 | | | 10 / 13 | 10 / 16 |

첫 영향 작업 X, $T_J=2$min. 대상 X의 정지 3min 절감, 전체 $\Delta D(10)=-3$ equipment-min, $\Delta D(16)=-6$ equipment-min. H=10에서 미완료 Y의 7분 정지를 누락하면 효과가 양수인 것처럼 뒤집힌다. 이는 '추가 채용'이 아니라 공유 자원의 재배치 반례이다. 제품 UI에서 둘을 하나의 인력 +1로 표현하면 오판 가능하다. holdout 명칭은 설계상 역할이며 작성자가 기대값을 알고 있으므로 아직 실제 블라인드 평가를 수행한 것은 아니다.

### 5.4 주기 단축 holdout C: 효과는 빠르지만 예방할 고장이 없음

h 단위, 설비 1대, t=0에 정상, 다음 계획 기준 달력 주기 10h, 변경 주기 5h, 정책 활성 t=1h, 달력 고정 주기라 기준 t=10, 변경 t=5 및 t=10에 PM 시작. 모든 PM 소요 1h, 자격·부품·안전조건 만족, 이 실현 경로에는 H=12h까지 CM 없음. $T_J=5$h. H=4h에는 양팔 정지 0, H=6h에서 기준 0 / 변경 1 equipment-h, H=12h에서 기준 1 / 변경 2 equipment-h, 두 후자의 절감은 -1. 이는 고장이 없는 실현 경로이며 PM이 미래 고장을 막지 못한다는 일반 명제가 아니다. H를 주기 중간에서 자르면 향후 효과를 놓칠 수 있으므로 추적기간을 사전에 여러 개 고정한다. 검증 실패 민감도 C': 첫 변경 PM 후 검증 실패로 [6,8) 재정비/검증 정지가 추가된다면 H=6은 여전히 1, H=12 변경 정지 4 equipment-h, 절감 -3. 실패확률은 임의 보정하지 않고 입력 시나리오로만 시험한다.

### 5.5 최소 재현 코드

Python 3 표준 문법, 외부 패키지 없음. B는 명시적 시간별 자격으로 디스패치하고, A는 실제 부품 가용을 강제한다. C의 달력 주기는 구성한 스케줄로 생성한다. 이 코드는 구현/계산 기대값이며 기존 TAKT 엔진의 실행 결과를 주장하지 않는다.

~~~python
def staffing(case, changed, H):
    if case == "A":
        jobs = {"X": (0, 10, 3, "A")}
        busy = {"a": 0, "b": 2 if changed else 999}
        fixed = {}
    elif case == "B":
        jobs = {"X": (2, 2, 1, "A"), "Y": (3, 3, 1, "B")}
        busy = {"a": 5, "b": 0}
        fixed = {"P": (0, 5)}
    else:
        raise ValueError(case)
    todo = set(jobs)
    schedule = dict(fixed)

    def skill(worker, t):
        if worker == "a" or case == "A":
            return "A"
        return "A" if changed and 2 <= t < 12 else "B"

    for t in range(32):
        for worker in ("a", "b"):
            if busy[worker] > t:
                continue
            ready = [j for j in todo
                     if jobs[j][1] <= t
                     and jobs[j][3] == skill(worker, t)]
            if ready:
                j = min(ready, key=lambda j: (jobs[j][0], j))
                end = t + jobs[j][2]
                schedule[j] = (t, end)
                busy[worker] = end
                todo.remove(j)
    assert not todo
    D = sum(max(0, min(H, end) -
                max(0, jobs[j][0] if j in jobs else start))
            for j, (start, end) in schedule.items())
    return schedule, D

def first_change(a, b, H):
    first = min((min(a[j][0], b[j][0])
                 for j in a.keys() & b.keys() if a[j] != b[j]),
                default=float("inf"))
    # This fixture uses same job IDs. General DES handles added/cancelled jobs.
    return first if first < H else None

def cmp(case, H):
    a, d0 = staffing(case, False, H)
    b, d1 = staffing(case, True, H)
    return first_change(a, b, H), d0, d1, d0 - d1

assert cmp("A", 16) == (None, 13, 13, 0)
assert cmp("B", 10) == (2, 10, 13, -3)
assert cmp("B", 16) == (2, 10, 16, -6)

def pm(H, changed, rework=False):
    period = 5 if changed else 10
    intervals = [(s, s+1) for s in range(period, H, period)]
    if changed and rework and H > 6:
        intervals.append((6, 8))
    # Count union, even if intervals overlap.
    return sum(any(s <= t < e for s, e in intervals)
               for t in range(H))

assert (pm(4, False), pm(4, True)) == (0, 0)
assert (pm(6, False), pm(6, True)) == (0, 1)
assert (pm(12, False), pm(12, True)) == (1, 2)
assert (pm(12, False), pm(12, True, True)) == (1, 4)

def competing_example():
    # Five competing events at 1h; two desired events at 2h.
    # All other decisions are still observed to 3h.
    return (1 - (1 - 2/5), (1 - 5/10) * (2/5))
assert all(abs(a-b) < 1e-12 for a,b in
           zip(competing_example(), (0.4, 0.2)))
~~~

정수 격자, 무이동, 한 인력/작업, 같은 작업 집합이라는 합성 fixture의 제한이 있다. 실제 여러 작업의 추가/삭제, 작업 중 선점, 시간 연속 검증, 다중 인력 및 재발은 별도 테스트가 필요하다. 코드는 보고서용 재현 입력으로 제시하며 실제 실행 여부: 이번 조사에서 미실행, 결과는 손계산과 구조 검토.

### 5.6 무엇이 제안 방법을 무효화하는가

| 관찰된 결과 | 판정 |
|---|---|
| 동일 정책 두 팔의 실행 경로와 장부가 다름 | 비교 인프라 결함. 물리적 추정 결과 판정 중지 |
| 미활성·자격 미충족·부품 결품 상태에서 작업 시작, 잠긴 PM 침범 | 하드 실패 |
| A에서 첫 영향 발생 또는 정지 절감 양수 | 큐/부품 제약 또는 작업 ID 차이 검출 결함 |
| B의 대상 X만 개선되었다고 전체 성공 판정, H=10의 Y 미완료 정지 누락 | 효과량/추적 분모 오류 |
| C에서 실제 존재하는 PM 정지 무시 또는 정비 직후 검증 실패를 자동 성공 처리 | 설비 물리 모델/성과 장부 결함 |
| 경쟁 사건 구성 사례에서 목표 CIF 0.2 대신 0.4 출력 | 추정량의 정의 오류 |
| 독립 시드·설비군·교대 holdout에서 B2가 B0/B1보다 응답 보정 및 정지 예측을 사전 계약상 개선하지 못함 | 추가 복잡성 채택 근거 없음; 불확실하면 유보 |
| 실제 양팔 정지 차이의 방향이 충분히 정밀하게 예측 반대이고 계측 정상 | 해당 조건의 효과 모형 반증; 재보정/미지원 처리 |
| 평균 정지는 줄지만 비용·수율·안전 판정 실패 | 운영 정책 채택 불가; 시간 예측 정확도와 별도 판정 |

제안된 반증 계약에서 허용오차·추적 기간·경제 손실의 최종 기준은 사용자 승인 필요하다. 유의하지 않은 결과를 효과가 없다는 증거로 주장하지 않는다. 무효를 적극적으로 주장하려면 의미 있는 효과의 범위를 사전에 정해 충분한 정밀도로 배제해야 한다. 동일 시드/판/정비팀 내 상관을 고려하고, 사건별 독립 표본으로 과장하지 않는다. 새로운 실측 원자료와 실제 TAKT 코드에 대한 독립 검증은 미실행.

## 6. AMS에서 특히 위험한 후보 선택의 낙관 편향

James E. Smith, Robert L. Winkler (2006), The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis, Management Science 52(3), 311–322. https://doi.org/10.1287/mnsc.1050.0451 ; 대학 서지 https://scholars.duke.edu/publication/798952. 여러 값 추정치 중 가장 큰 것을 선택하면 개별 추정이 무편향이어도 선택 결과의 추정값이 낙관적일 수 있음을 분석했다.

구성 수식: 후보 k의 실제 정지 절감 $v_k$, 추정치 $\hat v_k=v_k+\epsilon_k$, $\mathbb E[\epsilon_k]=0$이고 $\hat k=\arg\max_k\hat v_k$. 모든 $v_k=v$라면 선택 낙관 편향은 $\mathbb E[\hat v_{\hat k}-v]=\mathbb E[\max_k\epsilon_k]\ge0$이다. 두 후보의 오차가 독립이고 각각 -1 또는 +1을 같은 확률로 취한다면 기대 최대 오차는 0.5 [equipment-h, 오차 단위를 이렇게 정의한 예시]. 실제 후보 수, 오차 분포, 상관에 따라 달라지며 TAKT 값이 아니다.

79초의 계산 제한 때문에 전체 평가 후보가 하나라고 해서 이 문제가 사라지는 것은 아니다. 앞단 PCA/순위·축약 큐에서 이미 여러 후보를 보고 선택했다면, 평가 예산과 사전 선택 오류를 함께 계측해야 한다. 반대로 유일 후보가 사전에 확정되어 있다면 최대화 선택 편향의 이 논증을 그대로 적용할 수 없다. 독립 holdout 또는 사전에 정한 재평가 시드로 선택 후보의 효과를 재검증하되, 탐색에서 사용한 시드를 독립 검증으로 재사용하지 않는다. 고정 top-N을 권고하지 않는다. 후보가 전혀 없거나 효과가 미식별인 상황에서는 추천 없음의 판정과 원인을 남긴다.

## 7. 채택 전에 변경할 구체적 계측·판정 계약

F106의 기존 큐를 폐기할 이유는 없다. 그러나 다음 실패 상태를 명시하지 않으면 축약 모형이 물리 모형을 더 빠르게 잘못 예측할 뿐이다.

- 정책 사건: decision_id, policy_before/after, announced_at, approved_at, activated_at, eligibility, reject_reason, actual_policy_version, commitment_override_allowed. 증원과 재배치를 구분.
- 작업 사건: immutable job_key, release_at, ready_at, assigned_at, started_at, repair_done_at, qualification_result, production_release_at, event_recorded_at, linked_part, skill_set, crew_ids, cancellation_reason. 실제 이벤트와 기록 이벤트 분리.
- 자원 상태: roster_version, technician_id, skill_valid_interval, availability, current_assignment, reserved_windows, transfer/qualification time. 실제 인력표가 없는 데이터는 staffing 효과 검증에 사용 금지.
- 결과: observed/censored/competing reason, $T_J,T_R,T_G$, 예정작업 이동·미완료 수 및 남은 노동, $D^0,D^1,\Delta D$, 대상 외 설비정지, 수율 손실, 정비 유발 신규 fault, 경제 장부 및 독립 평가 참조.
- 결과 표에서 '변경 불가/미활성/활성·무영향/영향 관측·무효/역효과/유효·경제 실패/유효·채택'을 분리한다. 원인 장부는 복수 가능; 경쟁위험에서 최초 사건의 종류만 상호배타적으로 정의한다.

우선순위 제안: 현재의 잘못된 목표 선정과 승인 완료된 소모품 문제를 무시한 채 지연 추정기부터 최적화하지 않는다. 먼저 no-op/lock/부품 게이트를 검증하고, 이어서 대상을 알고 있는 oracle과 실제 AMS 선정 정책을 분리한다. 정확 설비 직접정비 5/5의 사실은 오라클의 물리 해소를 확인하는 근거이며 새 staffing 정책의 효능 근거는 아니다. 이후 B1/B2 차이와 독립 전체 모형 결과를 비교한다.

## 8. 증거의 등급, 범위, 조사 한계

- 확립된 조건부 수학: 경쟁위험에서 누적발생함수의 의미, 평균 선택 편향의 조건부 반례, 메모리리스 고장모드에서 양의 PM 비용을 가진 갱신 모형의 반례. 위 산식의 전제조건 밖 결과는 별도 검증.
- 직접 반도체 실패 증거: Toshiba 식각 정비 후 조립 오류/오염(공개 회의 자료; 표본 수와 효과량 없음). 반도체 전체의 인력 변화 연구가 아니다.
- 타 산업 관측/감사: 응급실 통합 큐 역효과, 항공기 RCM, HVAC 및 시설 CMMS. 위험 메커니즘을 테스트할 근거이지 보정용 공통 계수가 아님.
- 수학적 큐 모형: 행동, 자원 소유권, 참여 여부에 의존하는 역효과. 실제 TAKT 현장 재현 not found.
- 기존 일반 보고서와 중복된 표준·방법은 비판 대상에 필요한 범위에서만 참조했다. 새로운 수치의 실제 팹 재현 및 완전한 공개 staffing 데이터는 not found.
- 직접 원문: Toshiba PDF 본문과 첫 페이지 화면 확인; NIST, Nowlan & Heap, NASA, Lai 및 Richmond PDF 텍스트 열람. 이들 중 Toshiba 외 페이지 화면 요청은 캐시 오류로 실패해 숫자·본문을 텍스트 추출에 의존했다. Song 출판사 페이지, Nestor 문서, BPI 대회 페이지 등 확인. Lacny/Austin 및 일부 출판사 자료는 CAPTCHA/403 또는 원문 접근 제한으로 공개 검색 추출/초록만 확인. 신규 공개 원자료 다운로드 및 실제 TAKT 코드는 실행하지 않았다. 수치가 일반 보고서의 원문에서 인용된 경우 표시했다.
- 설계 결정: 비선점 및 정수 시간 합성 테스트, H, 반례 입력 수치는 본 보고서의 선택이다. 실제 제품 설정/실험 표본 크기 및 허용오차로 채택한 것이 아니다. 문헌에 없는 계수는 not found. 공개 문헌의 부재를 실제 부재로 단정하지 않는다.

## 9. 최종 표 — 이 반대 관점이 우리 사례에 바꾸는 것 → 지원 출처

| TAKT/AMS의 수정 권고 | 지원 근거 URL |
|---|---|
| 정비 완료와 품질검증·생산 재개를 분리, 재정비와 정비 유발 이상 경로 추가 | https://www.semiconportal.com/AECAPC/2015/abstract/MT-P-36.pdf |
| 고장모드별 연령 효과를 보정하지 않았으면 주기 단축을 자동 이득으로 보지 않음 | https://omdec.com/wikifiles/nowlanHeap.pdf ; https://www.nasa.gov/wp-content/uploads/2023/02/nasa_rcmguide.pdf ; https://www.nrc.gov/facilities-safety/operating-reactors/reactor-safety-information-topics/operating-reactor-maintenance-effectiveness/regulations-and-guidance |
| 자격·예약·부품 게이트, 순수 증원과 재배치, 전담/공유 정책을 분리; 공장 전체 손실 포함 | https://doi.org/10.1287/mnsc.2014.2118 ; https://doi.org/10.1287/mnsc.2020.2004 ; https://doi.org/10.1080/07408170490487713 |
| 작업지시 마감 timestamp를 물리적 복구 시각으로 보정 없이 사용 금지; MNAR 민감도 검사 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932288 ; https://doi.org/10.1108/JQME-04-2015-0013 ; https://doi.org/10.1061/(ASCE)CF.1943-5509.0000619 |
| 정책 취소·목적 소멸 등 경쟁 사건을 단순 검열하지 않고 CIF 및 전체 결정 분모 유지 | https://doi.org/10.1161/CIRCULATIONAHA.115.017719 ; https://doi.org/10.1016/j.jclinepi.2017.10.006 |
| 계획일과 실제 시행을 분리하고 완료되지 않은 작업의 추적 종료까지 정지를 포함 | https://www.rva.gov/sites/default/files/Auditor/documents/2018/2018-06_FacilitiesMaintenance.pdf ; https://www.nasa.gov/wp-content/uploads/2023/02/nasa_rcmguide.pdf |
| 공개 부분자료는 로그/정제/검열 검증에만 사용, 교대표 및 정책 버전은 직접 계측 | https://pages.nist.gov/nestor/nestor/datasets/ ; https://ais.win.tue.nl/bpi/2013/challenge.html ; https://data.cityofnewyork.us/City-Government/Asset-Management-Parks-System-AMPS-Labor/xzj8-i3jk |
| 독립 holdout에서 무효·역효과·정비 후 오류 반례를 평가하고 선택 후보 낙관 편향을 점검 | https://doi.org/10.1287/mnsc.1050.0451 ; https://www.semiconportal.com/AECAPC/2015/abstract/MT-P-36.pdf ; https://doi.org/10.1287/mnsc.2014.2118 |
