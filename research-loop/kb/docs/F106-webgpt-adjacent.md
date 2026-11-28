---
id: F106-webgpt-adjacent
question_id: F106
domain: factory-sim
source: webgpt-adjacent
title: 간접 정비 레버가 영향을 주기까지의 시차
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 인력 상한·주기 조정이 시험 구간에서 효과 0
---
# F106 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F106 심화 연구 — 교대·정비주기 변경의 응답 지연: 이웃 분야에서 가져올 것과 가져오지 말아야 할 것

조사 기준일: 2026-11-29. 조사 범위: 2021–2026년의 의료 운영연구, 통신 현장 서비스, 항공 정비, 풍력 발전 유지보수, 프로세스 마이닝, 통계·인과추론, 다중충실도 최적화. 일반 채팅과 직접 웹 검색을 이용했다. 기존 일반 조사 F106/webgpt.md의 내용을 GitHub에서 읽었다. 반도체 PM 최적화의 고전 논문, 정상 대기행렬, 기본 생존분석, NYC Parks AMPS, 기존 합성 A/B 사례는 그 보고서에 맡기고, 본 편은 추가 방법과 새 자료에 집중한다.

기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md

## 0. 요약: 이번 시각이 바꾸는 결론

**권고: 정비 인력 또는 주기 변경의 응답을 '교대·정책 활성 경계 → 공동 가용성 → 실제 작업 차이 → 전체 설비군의 손실 차이'라는 상태 의존적 반사실로 추정한다. 여기에 부분 유연성, 예약 동결, 작업창의 재계획, 확률적 실효 가용성, 다른 설비에 전가된 대기까지 포함한다.**

기존 보고서의 소형 DES 권고를 대체하지 않고 아래 항목을 추가한다.

| 이웃 분야 | 기존 F106에 새로 추가하는 관점 | 증거 수준과 출처 |
|---|---|---|
| 응급의료 운영 | 인원 재배치는 연속 조절이 아니라 교대 경계에서만 가능한 부분 유연성(partial flexibility). 기본 인력과 단기 증원을 구분 | 2021년 OR 모델 및 2022년 병원 파일럿. https://doi.org/10.1287/opre.2020.2050 ; https://doi.org/10.1002/nav.22073 |
| 통신 현장 기술자 | 이미 예정된 업무와 이후 들어올 업무를 같이 고려. 기술자 자격·시간창·위치·예약을 사용하여 결정 시점의 재배치 가치를 평가 | 실제 통신업 입력에 대한 계산실험, 공개 데이터. https://doi.org/10.1016/j.tre.2023.103225 ; https://doi.org/10.11583/DTU.25886707 |
| 항공·풍력 | PM 임계값과 가능한 작업창을 분리; 확정 예약과 안전 제약은 목적함수로 상쇄하지 않고 강제. 중기 계획과 단기 재계획을 연동 | 산업 데이터 기반 최적화·공개 DES. https://doi.org/10.1016/j.jairtraman.2024.102537 ; https://doi.org/10.1080/01605682.2022.2136543 ; https://doi.org/10.2172/1894867 |
| 프로세스 마이닝 | 명목 근무시간을 가용 노동으로 간주하지 말고 실효 가용성을 학습; 대기 원인을 구분하고 객체별 이력을 연계 | 로그 재현 실험, 2024–2025. https://doi.org/10.1016/j.is.2024.102471 ; https://doi.org/10.1016/j.is.2024.102434 |
| 통계·경제학 | 검열된 응답의 불확실성을 보정하며, 실제 관찰자료에서는 시행 지연·선택편향·단계적 도입을 별도 다룸 | 방법론, 조건부 정리. https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1016/j.jeconom.2020.12.001 ; https://doi.org/10.1136/bmj-2025-084909 |
| ML·공학 최적화 | 저충실도 모델은 후보를 빠르게 선별하되 설비·상태에 따라 정확도가 달라지는지 검증 | 방법론 및 계산실험. https://proceedings.mlr.press/v244/fan24a.html ; https://doi.org/10.1016/j.cma.2023.115937 |

핵심적인 공백: 2021–2026년 반도체 또는 다른 산업에서 정비 인력/PM 주기 변경 **결정 시점부터 반사실상 첫 영향 작업까지**의 범용 실측 시간 분포, 효과 지연에 대한 팹 공통 계수, 작업지시·실제 가용 교대표·정책 승인/시행 시각·설비 정지·변경 전후의 인과 비교가 모두 갖춰진 공개 실측 자료: **not found**. 이웃 분야의 보고된 평균 대기, 총 체류, 비용 절감, 작업 거리 등은 다른 추정 대상이므로 응답시간의 숫자로 바꾸지 않는다.

내부 전제는 사용자 질문 및 프로젝트 브리프 01-FACTORY-SIM-BRIEF.md의 잠정 수치다. 62개 고정 시점, 81개 평가 가능 사건, 검출 59/65, 정확 설비 14/71(복수 허용 42/71), 정확 원인 8/71, 연결 레버 7/71, 실제 해결 0/81. 실제 고장 설비의 직접 정비 5/5 해소와 최상위 의심 설비 적중 16/92는 분모와 시험이 다르다. 후보 물리 평가 약 79초/결정 예산 약 120초는 계산시간이지 정비 발현시간이 아니다. 기존 F106에 나온 내부 측정의 공개 실측 원본 URL은 not found. 외부 실증 연구와 내부 수치를 섞지 않는다.

## 1. (a) 무엇의 응답시간인가 — 이웃 분야의 관측 단위 및 정보 계약

### 1.1 의료 운영의 핵심: 정책이 허용되는 시각과 실제 서비스 시각은 다르다

Carri W. Chan, Michael Huang, Vahid Sarhangian (2021), “Dynamic Server Assignment in Multiclass Queues with Shifts, with Applications to Nurse Staffing in Emergency Departments”, Operations Research 69(6), 1936–1959. https://doi.org/10.1287/opre.2020.2050 ; 저자 소속 대학의 설명 https://business.columbia.edu/faculty/research/dynamic-server-assignment-multiclass-queues-shifts-applications-nurse-staffing

응급의료에서 교대 시작 때만 여러 구역 사이 인력을 재배치하는 유한기간 확률 제어 문제를 연구했다. 이는 계속해서 인원을 바꿀 수 있는 완전 유연한 서버와 특정 구역에 영구 고정된 서버의 중간에 해당한다. 유체 근사에서 얻은 제어를 확률 시스템으로 옮기는 구조 및 시뮬레이션을 다뤘다. 정비 인력에도 교대·작업완료·인수인계 경계가 있다면 같은 제약 구조를 쓸 수 있다. 병원의 교대 길이와 환자 처리율 자체는 반도체의 값이 아니다.

Carri W. Chan, Vahid Sarhangian, Prem Talwai, Kriti Gogia (2022), “Utilizing Partial Flexibility to Improve Emergency Department Flow: Theory and Implementation”, Naval Research Logistics. https://doi.org/10.1002/nav.22073 ; 저자 공개 설명 https://business.columbia.edu/faculty/research/utilizing-partial-flexibility-improve-emergency-department-flow-theory-and

이 후속 연구는 실제 응급실의 간호 인력 재배치 파일럿까지 진행했다. 일반적인 8–12시간 교대 시작에서만 재배치한다는 현실적 조건을 다룬다. 이를 공장에 가져오면 다음 세 레버를 분리해야 한다.

| 레버 종류 | 실제 결정 단위 | 처음 바뀔 수 있는 시각과 필요 관측 |
|---|---|---|
| 기존 자격 인력의 재배치 | 인력/팀 × 구역 × 승인된 배정 변경 | 다음 허용 교대 또는 비선점 작업 종료; 원래 구역의 서비스 손실과 신규 구역의 대기량 |
| 추가 근무·호출·외주 | 인력/팀 × 추가 근무 슬롯 × 업무 유형 | 호출 수락·도착·자격 및 휴식/안전 조건 만족; 신규 용량과 증분비용 |
| 정규 인력 증원/자격 확대 | 인력/기술 등급 × 적용 예정일 | 채용·교육·자격·근무표 갱신; 위 단기 재배치와 다른 장기 추정 대상 |
| PM 주기 변경 | 설비/부품 × 정비 유형 × 정책 버전 | 활성 경계에서 갱신한 임계값과 실제 허용 작업창; 기존 승인·예약의 유지/재계획 여부 |

표는 두 연구의 부분 유연성 구조를 AMS에 맞게 변환한 설계안이며, 채용·교육의 실제 소요시간이나 TAKT의 교대 정책은 not found. 추가 근무와 사전 편성의 구분에는 Yue Hu, Carri W. Chan, Jing Dong (2024 온라인/2025 권호), “Prediction-Driven Surge Planning with Application to Emergency Department Nurse Staffing”, Management Science, https://doi.org/10.1287/mnsc.2021.02781 도 참고한다. 이 논문은 수주 전 기본 인력 결정과 거의 실시간의 추가 인력 결정을 결합하며 더 비싼 추가 용량의 가치를 분석한다.

### 1.2 시간 원점은 동일하게, 관측 대상은 네 가지로

기존 보고서의 최초 실행 차이 정의를 유지하고, 이번 편에서 추가하는 지표는 '서비스가 늘어난 구역과 줄어든 구역의 구분' 및 '첫 유익한 영향'이다. 정의는 본 연구의 제안이다.

- $t_d$: 승인 또는 평가 기준 시각. 비교 팔의 시간 원점 [min 또는 h].
- $t_e$: 규칙이 실제 배정에 적용되기 시작한 시각. 적용 불능이면 별도 상태.
- $E^a(t)$: 정책 팔 $a=0,1$의 실제 착수 이벤트 집합. 이벤트는 (job_id, 시작시각, 팀/자격, 작업 종류)로 식별한다. 예약 시각만 변경한 것은 제외한다.
- $H$: 동일한 사전 추적기간 [min/h].
- $D_g^a(u)$: 구역 또는 설비군 $g$에 대해 $t_d$부터 $t_d+u$까지 누적된 정지량 [equipment-hour].

$$
T_{\mathrm{first}}=\inf\{u\ge0:E^0(t_d+u)\triangle E^1(t_d+u)\ne\varnothing\}.
$$

$\triangle$는 대칭차이다. 따라서 기준에서 했을 작업을 변경에서 하지 않거나 늦추는 경우에도 기준 작업이 실제 시작한 시각이 첫 영향이 될 수 있다. 시작 이벤트 외의 중간 작업 변경을 평가하려면 사전에 이벤트 종류를 확장한다. $T_{\mathrm{first}}$는 전체 시스템의 첫 실행 차이지 효과의 방향이 아니다. 최초 변화된 작업의 대상 구역·기준 또는 변경 팔의 사건 종류를 기록한다. 처음으로 대상 설비의 정지가 줄어든 시각을 별도 추정할 수 있다.

$$
T_{\mathrm{benefit},g}=\inf\{u\ge0:D_g^0(u)-D_g^1(u)>0\}.
$$

이는 최초 누적 절감 시점이며 이후에도 절감이 지속되는 보장은 없다. 또 의사결정 직후 설비의 실제 물리 상태가 바뀌기 시작한 시각과는 다르다. 주기 연장으로 계획정지가 미뤄지면 순간 절감이 나타날 수 있으므로 종단의 부채를 확인한다. $H$ 내 미발현인 경우 $T_{\mathrm{first}}>H$로 표기하고, 영구 미적용·취소·적격 작업 없음의 원인을 별도 보관한다.

시간 원점 및 정책 배정/적격성/추적 일치의 최신 방법 근거: Edouard L. Fu, Michael O. Harhay, Sebastian Schneeweiss, Rishi J. Desai, Miguel A. Hernán (2026), “Starting right: aligning eligibility and treatment assignment at time zero when emulating a target trial”, BMJ 392:e084909. https://doi.org/10.1136/bmj-2025-084909 ; https://www.bmj.com/content/392/bmj-2025-084909.full-text.print

### 1.3 의사결정 시점 정보의 분리: 무엇을 알고 무엇을 몰라야 하는가

덴마크 통신 현장 서비스의 공개 데이터(§4)는 업무가 생성된 시각과 허용 시간창, 기술자별 일별 근무창, 기술 자격을 따로 제공한다. 이 방식은 AMS의 스냅샷 구조에 특히 유용하다. https://doi.org/10.11583/DTU.25886707

| 관측 단위 | 결정 시점 입력 | 사후 평가용, 예측 입력 금지 |
|---|---|---|
| 결정 × 정책 버전 × 시드 | 승인 여부, 현행 정책, 시행 가능 경계, 적용 예정 구역, 예약 재계획 권한 | 실제 활성 시각, 시행 불가 사유 |
| 기술자 × 일/교대 | 공개된 근무표, 자격, 소속 구역, 진행중 업무, 이미 고정된 예약, 이동 가능 여부 | 실제 출근 및 휴식, 이후 발생한 다른 긴급업무 |
| 작업지시 × 작업 단계 | 등록 시각, PM/CM 유형, 예상 기간, 기술·팀·부품·승인 요건, 예정 작업창 | 실제 수행시간, 완료/재가동, 향후 고장 정답 |
| 설비 × 상태 구간 | 관측 사용량·수명 추정, 작업 중지 여부, 관측 센서 신호, 생산 예정 및 WIP | 부품의 진짜 잔여수명, 관측 이후 생산·고장 |
| 설비군 × 시간 | 현재 backlog/대기 위험, 연결 공정·공유 정비 자원 | 양 팔의 실제 누적 정지·처리량·비용 |

제안: 사건 발생시간과 데이터가 시스템에 입력되어 관측 가능해진 시간(known_at)을 모두 저장한다. 미래의 변경된 예약표를 과거 스냅샷에 소급해 덮어쓰지 않는다. 실제 작업 소요는 학습/평가용 데이터로만 사용하고 결정 시점에는 예정 기간 또는 조건부 추정분포를 사용한다. 이는 현장 routing의 작업 생성 시점 구조와 target trial의 시간 원점 일치를 결합한 설계이며 원문에 동일한 스키마가 존재하는 것은 아니다. 출처: https://doi.org/10.11583/DTU.25886707 ; https://doi.org/10.1136/bmj-2025-084909

## 2. (b) 운영연구·제어: backlog, 예정 업무, 활성 경계와 작업창을 동시에 모델링

### 2.1 교대 제약을 포함한 제어의 저충실도 층

Chan, Huang, Sarhangian(2021)의 유한기간 대기 비용과 교대 재배치 문제를 AMS의 스크리닝에 적용한다. 아래는 이 연구를 참고한 본 연구의 단순화된 유체 근사이지 논문의 전체 모델을 그대로 전재한 것은 아니다.

$k$는 일정 길이의 구간 인덱스, $\Delta$는 시간 [h], $g$는 구역, $\ell$은 기술 유형이다. $x_{g\ell,k}$는 해당 기술의 미처리 노동량 [person-hour], $a_{g\ell,k}$는 해당 구간 신규 업무량 [person-hour], $m_{g\ell,k}$는 배정된 실제 가용 노동량 [person-hour]. 확정 작업은 이미 예약된 용량으로 차감하거나 대기량에 포함하되 중복 반영하지 않는다.

$$
x_{g\ell,k+1}=[x_{g\ell,k}+a_{g\ell,k}-m_{g\ell,k}]_+,\qquad [z]_+=\max(0,z).
$$

$u_{r,g,k}\in\{0,1\}$는 사람 $r$의 구역 배정, $h_{r,k}$는 해당 구간의 근무 가능 시간 [h], $\eta_{r\ell}$는 해당 기술의 자격 indicator, $m_{g\ell,k}$는 해당 자격으로 실제 제공하는 인시다. 다기술 직원이 한 사람인 경우 기술별 노동 배분을 따로 변수 $v_{r,g,\ell,k}$로 잡는다.

$$
\sum_g u_{r,g,k}\le1,\quad
0\le v_{r,g,\ell,k}\le h_{r,k}\eta_{r\ell}u_{r,g,k},\quad
\sum_{g,\ell}v_{r,g,\ell,k}\le h_{r,k},\quad
m_{g\ell,k}=\sum_r v_{r,g,\ell,k}.
$$

$\mathcal G_r$를 허용 변경 경계 집합으로 두어 $k\notin\mathcal G_r$이면 $u_{r,g,k}=u_{r,g,k-1}$를 강제한다. 변경 가능 경계에서라도 작업이 끝나지 않았거나 안전상 이탈 불가이면 추가로 배정을 고정한다.

목적 예시:

$$
\min_{u,v}\ E\left[\sum_{k,g,\ell}w_{g\ell}x_{g\ell,k}\Delta+\sum_{k,r}c_{r,k}^{\rm extra}h_{r,k}^{\rm extra}
+\sum_{k,r,g}c_{r,g}^{\rm move}|u_{r,g,k}-u_{r,g,k-1}|\right].
$$

$w_{g\ell}$ [비용/(person-hour backlog·hour)]은 대기 노동량의 가중 비용, $c^{\rm extra}$ [비용/person-hour], $c^{\rm move}$ [비용/배정 변화]는 증분 인력·이동 비용. 동일 이동의 출발/도착을 두 번 세지 않도록 비용 정의를 맞춘다. 이 값들을 공장 손실 장부의 실측 계수로 보는 것은 오류다. 이 최적화는 후보 압축용이며 실제 평가에는 설비별 정지 적분과 생산·품질 비용을 써야 한다.

이 모형의 전이 조건: 작업이 충분히 가분적이고 기술자 간 업무량 환산이 가능해야 유체 근사가 유용하다. 단일 고장에 전문 인력 한 명과 부품 하나가 동시에 필요하고 작업창이 짧으면 정수 이벤트 모델로 넘긴다. 비선점 작업에서 잔여 노동량을 유체처럼 여러 명에게 나눠 처리하지 않는다. 원 연구의 성과는 환자 대기 비용이며 공장 수율과 동일하지 않다. 출처: https://doi.org/10.1287/opre.2020.2050 ; https://doi.org/10.1002/nav.22073

### 2.2 현장 기술자 문제: 예약과 신규 고장의 공존, 공간·기술의 부분 유연성

Clara Chini Nielsen, David Pisinger (2023), “Tactical planning for dynamic technician routing and scheduling problems”, Transportation Research Part E: Logistics and Transportation Review 177, 103225. https://doi.org/10.1016/j.tre.2023.103225

이 연구는 며칠 범위에서 사전에 알려진 업무와 동적으로 들어오는 업무를 구분하고, 미리 알려진 작업을 배치하여 새 업무에도 대응하는 두 단계 확률 최적화 접근을 다뤘다. 위치 및 시간창의 영향을 함께 본다. 정비 직원이 여러 동에 흩어진 실제 공장에는 공간 이동을 포함할 수 있다. 공장 시뮬레이터에서 이동이 생략 가능한 수준이라면 통신업의 도로 거리·차량 경로를 그대로 가져올 필요가 없다. 핵심은 예정 작업이 미래 긴급 작업에 남기는 여유 용량이다.

Mette Gamst, David Pisinger (2024 권호/2023 온라인), “Decision support for the technician routing and scheduling problem”, Networks 83(1), 169–196. https://doi.org/10.1002/net.22188 ; 공개 입력 및 결과 https://doi.org/10.5281/zenodo.7904015

이 연구는 인력 수·자격·근무 시간 등 여러 투자/운영 조건을 함께 비교하고, 하위 경로 계산을 근사해 계산비용을 낮춘 뒤 별도 상세 ALNS 계산에서 결과를 확인했다. TAKT에서는 AMS의 분석 순위가 높은 설비 하나를 바로 79초짜리 물리 실행에 넘기는 대신, 적격성과 정책 실행성을 포함한 후보를 비교하고 상세 실행을 통해 검증하는 구조에 대응한다. 다만 원 논문의 거리 근사가 유효했던 이유 중 하나는 미처리 작업의 벌점이 비용에 큰 비중을 차지했기 때문이다. 해당 가중치나 상대 성과는 TAKT에 복사하지 않는다.

두 단계 목적의 AMS용 형식(제안):

$$
\min_{x\in X}\ C_{\rm schedule}(x)+ E_\omega[Q(x,\omega)],\qquad
Q(x,\omega)=\min_{y\in Y(x,\omega)} C_{\rm operate}(x,y,\omega).
$$

$x$는 결정 시점의 교대/PM 예약 변경, $\omega$는 이후 도착·고장·부품 가용성의 시나리오, $y$는 시나리오 관측 이후 가능한 재배정/실행 결정이다. $Y$에는 비선점·잠금·안전 조건을 포함한다. 두 비용 단위는 동일한 비용 단위/추적기간. 실제 운용 시 미래 $\omega$ 전체를 미리 안 상태로 $x$를 고르지 않는다. 표준적 두 단계 표현을 응용한 설계이며 원 연구의 경로 목적함수와 일치하지 않는다. 출처: https://doi.org/10.1016/j.tre.2023.103225 ; https://doi.org/10.1002/net.22188

### 2.3 항공의 작업창: 실행 가능성을 목적함수보다 앞에 놓는다

Jean-Baptiste Sciau, Agathe Goyon, Alexandre Sarazin, Jérémy Bascans, Charles Prud'homme, Xavier Lorca (2024), “Using constraint programming to address the operational aircraft line maintenance scheduling problem”, Journal of Air Transport Management 115, 102537. https://doi.org/10.1016/j.jairtraman.2024.102537

이 논문은 운항 사이의 정비를 실제 정비사가 수행할 수 있는 활동 시작시각과 자원으로 배정한다. RCPSP(자원 제약 프로젝트 스케줄링)의 확장으로 선행, 동시성, 제한된 인적·물적 자원, 정비 마감, 1분 정밀도의 제약계획을 제안했다. 우선 작업 수행, 자원 사용, 목표일 편차를 계층적으로 평가했다. 실제 항공 입력으로 산업용 기준 해법과 비교했다. 논문에서 언급하는 5분 미만 첫 해 탐색은 알고리즘의 목표이지 정비 발현시간 실측치가 아니다.

다음은 TAKT에서 PM 작업 $j$의 활동 $i$에 적용할 최소 제약 표현(제안)이다.

$$
e_i=s_i+p_i,\quad s_i\ge r_i,\quad e_i\le d_i,\quad e_i\le s_j\quad((i,j)\in\mathcal P).
$$

$s_i,e_i,r_i,d_i,p_i$는 시작·끝·가능한 최초 시각·최종 허용 시각·기간 [min/h], $\mathcal P$는 선행관계. 자원 유형 $q$의 활동별 요구 수 $b_{iq}$와 가용 용량 $K_q(t)$에 대해

$$
\sum_i b_{iq}\mathbf1\{s_i\le t<e_i\}\le K_q(t).
$$

여기에 작업창의 합집합 중 한 구간에 전체 비선점 활동이 들어가는 조건, 실제 자격 있는 개인의 중복 배정 금지, 기존 승인 작업의 고정($s_i=\bar s_i$), PM 활성 전 규칙 변화 금지를 넣는다. 수행 여부가 선택 가능한 작업에만 optional interval을 쓰고 필수 안전 작업을 비용 절감 때문에 삭제하지 않는다.

실행창 길이가 작업에 충분하지 않으면 시작 가능성이 없다. AMS에서는 높은 원인 확률이 작업 제약을 해제하지 않으며, consumable 주문이 이미 승인되어 변경할 수 없다면 상태를 locked로 반환해야 한다. 이 규칙은 항공의 제약 구조를 차용한 것이며 TAKT의 실제 잠금 규칙을 실사한 것은 아니다. 출처: https://doi.org/10.1016/j.jairtraman.2024.102537

추가 동향: José Ignacio Sanhueza, Felipe Delgado, Mathias A. Klapp (2026), “On planning cost-efficient and flexible aircraft maintenance operations: Technician shift scheduling and task assignment over multiple bases”, Computers & Industrial Engineering 214, 111801. https://doi.org/10.1016/j.cie.2026.111801

다기술, 시간, 공간 유연성을 같이 계획하는 최신 산업 사례로서, 인력 수만 조정하는 것보다 기술 조합과 비가동 시간창을 같이 다룰 근거가 된다. 이번 검색에서는 저자·초록·하이라이트를 확인했지만 상세 실험표 전문의 직접 접근은 실패했다. 따라서 아래 §3의 수치는 저자가 보고한 비교 결과 수준이며 일반화하지 않는다.

### 2.4 풍력의 중기 PM과 일일 재계획, 기회정비

Chandra Ade Irawan, Djamila Ouelhadj, Iver Bakken Sperstad, Dylan Jones (2023 권호/2022 온라인), “A combined tactical and operational framework for maintenance scheduling and routing in offshore wind farms”, Journal of the Operational Research Society 74(10), 2241–2260. https://doi.org/10.1080/01605682.2022.2136543

중기(1개월) 예방정비 계획과 매일 갱신되는 단기(1일) 작업경로 계획을 연동하고 수행 불가한 정비는 중기 계획에 다시 반영한다. 기상예보는 변경될 수 있고 신규 고장 정보는 일 단위로 반영한다. 이는 계획상의 PM date와 실제 정비 실행 date를 독립적으로 저장하고 일정 동결 구간과 재계획 구간을 나누는 근거다. 기상창을 반도체의 설비 release·생산 중단 허용창·가용 유틸리티·안전 허용창으로 치환한다. 1개월/1일 계획범위는 풍력 사례의 설계값이며 팹 고정값이 아니다.

Jiaxuan Luo, Xiaofang Luo, Xiandong Ma, Yingfei Zan, Xu Bai (2025 권호), “An integrated condition-based opportunistic maintenance framework for offshore wind farms”, Reliability Engineering & System Safety, 110701. https://doi.org/10.1016/j.ress.2024.110701

이 연구는 P–F interval(감지 가능한 잠재 고장과 기능 고장 사이 구간)을 정비 시간창에 연결하고 여러 부품의 기회정비 조합을 비교한다. PM 주기를 바꾸거나 묶어 수행할 때 대상 부품만의 비용뿐 아니라 다른 부품의 남은 수명과 공유 정지창을 고려하는 관점이다. 다만 공개 초록/하이라이트 수준의 확인이며 상세 계수와 독립 실측 검증은 not found. P–F 구간의 실제 길이나 고장 시각은 사전 관측되지 않을 수 있다.

AMS 제안: 관측된 상태에서 PM 후보 적격성의 임계 도달 시각 $\tau_j$와 현재 정책의 허용 작업창 $\mathcal W_j$, 부품/인력/안전 가용 조건을 함께 쓴다.

$$
s_j^a=\inf\{t\ge\max(t_e^a,\tau_j^a): [t,t+p_j)\subseteq\mathcal W_j^a,\ \mathrm{eligible}_j^a(t)=1,\ \mathrm{selected}_j^a(t)=1\}.
$$

기존 정책은 새 정책 활성 조건 대신 기존 상태의 규칙으로 평가한다. 적격 함수는 예약 동결, 복수 자격 및 자원 동시가용을 포함한다. 미래 시간창이 불확실하면 분포/시나리오에서 각각 실행한다. 임계가 되었지만 H 내 창이 없으면 미발현이다. 일정표 날짜가 앞당겨졌다는 사실만으로 실제 유지보수나 손실 감소를 계상하지 않는다.

실행 후 고장위험의 변경은 별도 신뢰성 모형이다. P–F 구간을 안다는 가정은 시뮬레이터의 injected truth를 AMS 입력에 넘길 근거가 되지 않는다. 출처: https://doi.org/10.1080/01605682.2022.2136543 ; https://doi.org/10.1016/j.ress.2024.110701

### 2.5 공개 풍력 DES에서 가져올 모듈과 장부

Rob Hammond, Aubryn Cooperman (2022), “Windfarm Operations and Maintenance cost-Benefit Analysis Tool (WOMBAT)”, NREL/TP-5000-83712 기술보고서. https://doi.org/10.2172/1894867 ; 발행기관 서지 https://research-hub.nlr.gov/en/publications/windfarm-operations-and-maintenance-cost-benefit-analysis-tool-wo/

WOMBAT는 운영·정비·날씨를 프로세스 기반 시뮬레이션으로 결합한다. 발행기관은 시간 가용성과 연간 운영비 등 상위 출력이 다른 발표 모델의 결과와 일치한다고 보고한다. 이는 실측 정책 발현시간 검증과는 다르다. 공개 구현 https://github.com/NLRWindSystems/WOMBAT ; 문서 https://nlrwindsystems.github.io/WOMBAT/ (Apache-2.0).

API의 process_times(include_incompletes=True)는 요청부터 완료까지 시간 및 실제 수행 시간, 다운타임과 건수를 구분하고, request_summary는 제출·취소·미완료·완료 건수를 기록한다. https://nlrwindsystems.github.io/WOMBAT/API/simulation_api.html

변경 로그에서는 수리 자원의 dispatch와 실제 작업에 착수하기 직전의 설비 중단을 분리하도록 모델을 수정한 사실을 확인했다. 교체 후 고장/정비 시계 재표본화 옵션도 기재되어 있다. https://nlrwindsystems.github.io/WOMBAT/changelog.html

전이 포인트: (i) 작업 요청·자원 배정·이동/대기·수행·복구를 각각 이벤트로 구현, (ii) dispatch만으로 항상 장비 정지라고 두지 않기, (iii) 미완료와 취소를 포함한 로그, (iv) availability와 OPEX 동시 출력. WOMBAT의 운용 중단이 100% 미만인 시간의 정의와 TAKT의 이진 설비 정지 정의는 다를 수 있으므로 목적별로 매핑해야 한다. 풍속·파고·선박 모델, 에너지 발전 손실 및 부품 고장 모수는 전이 불가. 실제 코드 버전과 모델 입력을 고정하지 않고 수치 비교에 쓰지 않는다. 본 조사에서는 패키지를 설치·실행하지 않았다.

## 3. (b)(c) 프로세스 마이닝·통계·ML의 추가 도구

### 3.1 교대표에 있는 사람이 반드시 작업할 수 있는 것은 아니다

Orlenys López-Pintado, Marlon Dumas (2025 권호/2024 공개본), “Business process simulation: Probabilistic modeling of intermittent resource availability and multitasking behavior”, Information Systems 127, 102471. https://doi.org/10.1016/j.is.2024.102471 ; 공개 저자 원문 https://arxiv.org/abs/2410.16941 ; 재현 저장소 https://github.com/orlenyslp/probabilistic_resource_calendars

이 연구는 로그로부터 시간 슬롯별 확률적 인력 가용성과 업무 동시처리 양상을 추정하는 방법을 제안한다. 확정적 달력과 단일 업무 가정의 재현 오차를 줄일 수 있는지 평가했다. 실험은 로그 재현 능력을 확인한 것이지 해당 모델의 인력 변경 인과 효과 정확도를 보장하지 않는다.

AMS 적용을 위한 추정량 예시(제안):

$$
\widehat p_{r,b}=\frac{\sum_{d\in\mathcal D_{r,b}} A_{r,d,b}}{|\mathcal D_{r,b}|},\qquad
A_{r,d,b}\in\{0,1\}.
$$

$r$은 인력/팀 또는 통합된 역할, $b$는 반복되는 교대 내 시간 슬롯, $d$는 관측 가능한 근무일, $A$는 실제 그 슬롯에서 해당 작업에 투입 가능한 상태인지 계측한 표시. 분모는 가용 상태가 관측된 적격 슬롯 수이지 완료 건수나 전체 직원 수가 아니다. 이 산식은 실제 가용 상태를 관측할 때의 단순 빈도 추정이다. 이벤트 로그에서 실제 가용성을 발견하는 López-Pintado & Dumas의 알고리즘과 동일한 추정량이 아니다.

특히 업무 이벤트가 없었다는 것은 작업이 없었음을 뜻할 수도, 인력이 불가용했음을 뜻할 수도 있다. 배정 가능 여부와 요청 여부를 구분할 수 없다면 $\widehat p$는 not found로 두고 별도 근태/상태 기록을 요청한다. 작업 중간 휴식, 다른 공정의 긴급 호출, 공통 회의는 사람 간·시간 간 가용성 상관을 만든다고 가정하여 시나리오별 공통 충격도 별도로 시험한다.

논문 공개본 §5.1.2의 실제 utility customer service 업무 로그(WK-ORD)에서는 겹쳐 진행되는 활동 비율 0.64, 활동 동시수 평균 5.27 및 중앙값 2.0을 보고했다. 동시 비율 분모는 활동 인스턴스, 동시수는 작업 중 자원의 동시에 기록된 활동 수다. 이 로그는 직원이 업무지시를 감독하는 서비스 프로세스이지 장비에 실제 손을 대는 기술 작업의 처리능력 측정이 아니다. 64% 동시처리 또는 5.27배 수리속도라는 식의 전이는 금지한다. 물리적 정비에서는 안전·품질 규칙이 허용할 때만 동시작업을 모델링한다. 출처: https://arxiv.org/abs/2410.16941 (Table 5 및 설명).

검증 지표의 전이: 공개본은 cycle-time 및 상대 이벤트 시각 분포를 1-Wasserstein 거리로 비교한다. 동일 단위·동일 테스트 자료에서 원점 정렬된 완전관측 시간분포를 비교하는 AMS용 정의:

$$
W_1(F,G)=\int_{-\infty}^{\infty}|F(u)-G(u)|du.
$$

$F,G$는 기준 로그/예측 로그의 CDF, $u$는 시간, 결과 단위는 시간. 검열 사례에 대해 완료 표본만으로 계산하면 왜곡될 수 있으므로 완전한 H 추적의 제한시간 $\min(T,H)$ 또는 적절히 추정한 분포를 쓰고 미발현율도 별도 보고한다. 이는 위 논문의 분포 재현 관점을 적용한 지표 제안이다. 출처: https://arxiv.org/abs/2410.16941

### 3.2 대기 원인의 관측과 객체 중심 이벤트

Katsiaryna Lashkevich, Fredrik Milani, David Chapela-Campa, Ihar Suvorau, Marlon Dumas (2024), “Unveiling the causes of waiting time in business processes from event logs”, Information Systems 126, 102434. https://doi.org/10.1016/j.is.2024.102434

Kronos라는 도구로 업무 전이의 대기를 batching, prioritization, contention, unavailability, 기타 외생 요인 등으로 분해한다. 합성 로그에서 원인 발견을 평가했고 실제 업무 로그에 적용했다. 이것을 AMS fishbone의 원인 분류와 연결하되 로그의 대기 원인은 근본 물리 고장 원인과 동일하지 않다. 실제 작업지시·기술자·설비의 상태 이력이 있어야 한다.

AMS 확장 제안: 시간 구간 $[r_j,s_j)$ 내 blocking condition들의 Boolean 벡터를 저장한다. 인력 부족, 자격 없음, 잠긴 작업창, 부품 없음, 우선순위, 기존 작업 수행 중 등 동시에 켜질 수 있다. 단순 합산 시 중첩 시간이 중복되므로 한 원인만 우선하는 규칙 또는 다중 원인 비배타 장부를 명시한다. 배타 장부의 예:

$$
W_{j,b}=\int_{r_j}^{s_j}\mathbf1\{B_j(t)=b\}\,dt,\qquad \sum_b W_{j,b}=s_j-r_j.
$$

$B_j(t)$는 사전에 정한 우선순위로 부여한 배타 원인, $W_{j,b}$는 원인별 대기 [min/h]. 이것은 설명용 장부이지 다른 요인을 제거했을 때의 인과 개선량이 아니다. 인력 부족과 부품 결품이 겹치면 인력 증원만으로 작업이 빨라지지 않을 수 있다. 출처: https://doi.org/10.1016/j.is.2024.102434 (대기 원인 분해의 방법론); 배타 규칙은 본 보고서의 선택.

OCEL 2.0: RWTH Aachen University, 객체 중심 이벤트 로그 형식의 공식 문서. https://www.ocel-standard.org/

한 이벤트를 여러 객체에 연결하며 객체 관계와 시변 속성을 표현한다. AMS에서는 WorkOrder, Technician, Equipment, Shift, Consumable, PolicyVersion, Reservation 객체를 연결하고 관계의 역할을 기록하는 방법으로 활용한다. 예: maintain_start 이벤트가 작업 ID와 설비 ID와 배정 팀 ID에 동시에 연결되고, policy_activate 이벤트가 새 버전·교대·자원 풀과 연동된다. 동일 사건을 여러 작업별 로그에 복제하여 다운타임을 중복합산하지 않도록 한다. 구조적 전이에는 좋지만 OCEL 자체가 causal estimator가 되거나 원인 데이터를 자동 생성하는 것은 아니다.

### 3.3 검열된 효과의 예측 하한: conformal survival

Emmanuel Candès, Lihua Lei, Zhimei Ren (2023), “Conformalized survival analysis”, Journal of the Royal Statistical Society Series B 85(1), 24–45. https://doi.org/10.1093/jrsssb/qkac004 ; 공개 출판사 원문 https://academic.oup.com/jrsssb/article/85/1/24/7008653

이 연구는 생존시간을 예측하는 알고리즘에 conformal calibration을 결합하여 하한을 산출한다. Type I 검열(모든 단위에서 검열시간을 알 수 있음)과 검열이 결과 및 공변량으로부터 완전히 독립이고 독립 동일분포 표본인 조건에서 유한표본의 marginal coverage를 보장한다. 조건부 독립 검열의 더 일반적인 가정에서는 검열 모형 또는 생존함수 모형 중 하나를 잘 추정하는 경우 근사적 이중강건 성질을 제시한다. 이 보장을 모든 개별 설비 또는 임의 분포 변화 조건의 보장으로 해석해서는 안 된다.

정비 응답에 전이한 하한의 정의:

$$
P\{T_{\rm first,new}\ge L_\alpha(X_{\rm new})\}\ge1-\alpha.
$$

$X_{\rm new}$는 결정 시점의 관측 상태, $L_\alpha$는 시간 하한 [min/h], $\alpha$는 오차 수준. 이는 특정 조건에서 달성하고자 하는 marginal coverage의 형식이다. AMS에서 지연은 작을수록 좋기 때문에 하한이 크다면 빠른 효과를 기대하기 어려운 후보로 볼 수 있지만, 하한이 작다고 빠르게 실행됨을 보장하지 않는다. 하한은 SLA 상한이나 p90 완료보장과 다르다. 우측 검열이 성과/자원과 얽혀 있고, 동일 시드나 설비를 반복 측정한다면 논문의 보장을 그대로 적용할 수 없다.

우선 구현은 모든 결정의 고정 H 완전 추적, 사건 유형의 별도 기록, 예측 $P(T_{\rm first}\le H)$와 $D(H)$의 경험적 calibration이다. 여유 데이터가 있고 검열 조건이 적절할 때 위 방법을 검토한다. H 내 영구 미적용을 가진 분포는 유한 지연을 강제로 부여하지 않으며 단순 연속 생존시간 추정기로 바로 보내지 않는다. 팹에서 응답시간 conformal 구간이 외부 검증된 수치: not found.

### 3.4 관찰 자료의 정책 변경: 최신 target trial 및 경제학의 event study

Fu, Harhay, Schneeweiss, Desai, Hernán (2026), BMJ 392:e084909. https://doi.org/10.1136/bmj-2025-084909

동일한 적격 시점에서 즉시 변경/다음 일정 경계 안에 변경/유지처럼 전략을 비교할 때, 미래에 어떤 조치를 받았는지 기준으로 과거의 집단을 정의하면 시간 원점 편향이 생길 수 있다. 최근 임상 방법론은 grace period와 동적 전략의 clone–censor–weight 또는 순차 trial을 설명한다. 공장 적용은 아래와 같다.

1. 각 적격 결정에서 동일한 시점으로 등록한다. 정책 A는 정해진 교대까지 변경, B는 현행 유지로 명시한다. 기한 길이는 설비·업무별 계약에서 정한다(실측 표준 길이 not found).
2. 관찰 자료에서 당시 두 전략 모두 가능하면 관측 단위를 복제하고, 후속 이력이 전략과 불일치한 시점에 인위적으로 검열한다.
3. 검열로 생긴 선택편향을 당시까지 관측된 공변량 이력으로 추정한 역확률 가중치로 조정한다. 공유 인력 간섭이 있는 경우 단위는 개인 설비가 아니라 독립 자원 풀 또는 공장군으로 검토한다.

단순화한 비안정화 가중치의 형식(제안):

$$
w_i^a(k)=\prod_{m=0}^{k}\frac{1}{P(C^a_{im}=0\mid C^a_{i,m-1}=0,\overline X_{im},a)}.
$$

$C$는 전략 위반으로 인위적 검열된 상태, $\overline X$는 그때까지 관측 가능한 상태, $a$는 전략, 가중치는 무차원. 분모가 0에 가깝다면 해당 정책은 관측 이력으로 지지되지 않는 영역이며 극단 가중치 및 overlap을 진단한다. 미측정 교란이 없고 적절한 양의 확률, 일관성, 관측 모형 등 식별 조건이 필요하다. 작업지시 완료자료만으로 이 조건들을 보장할 수 없다. 동일 스냅샷의 시뮬레이터 쌍 비교에서는 인위적 검열/가중이 필요 없는 기본 경우가 있으므로 관찰 연구 방법을 기계적으로 적용하지 않는다.

Brantly Callaway, Pedro H. C. Sant'Anna (2021), “Difference-in-Differences with multiple time periods”, Journal of Econometrics 225, 200–230. https://doi.org/10.1016/j.jeconom.2020.12.001 ; 저자 구현 및 인용 https://bcallaway11.github.io/did/authors

동일 정책이 공장/자원 풀마다 다른 시점에 영구적으로 도입되는 상황에는 그룹×시간별 효과를 추정하고 명시적으로 가중 합산하는 방식이 유용하다. 표준 group-time ATT의 정의:

$$
ATT(g,t)=E[Y_t(1)-Y_t(0)\mid G=g],\qquad t\ge g.
$$

$G$는 최초 처리 도입 시점, $Y_t(a)$는 기간별 다운타임(예: equipment-hour/교대) 또는 누적값의 잠재결과. 그룹별 상대 시간 $\ell=t-g$에 대해 동일한 조건의 효과를 적절한 가중치 $\pi_g(\ell)\ge0,\sum_g\pi_g(\ell)=1$로 결합한다.

$$
\theta(\ell)=\sum_{g:g+\ell\text{ 관측 가능}}\pi_g(\ell)ATT(g,g+\ell).
$$

개별 작업의 최초 영향은 이 그룹 평균의 첫 유의 시점과 다르다. 평행추세(선택한 비교군과 조건에 따른 형태), anticipation 관리, 영구 도입 및 적절한 비교군이 필요하다. 같은 인력 풀에서 기술자를 옮겨 통제 구역이 영향을 받는 경우 간섭 때문에 단순한 설비별 DiD가 부적합하다. 반복 on/off 또는 시변 정책에는 이 영구 도입 추정량을 그대로 쓰지 않는다.

Ashesh Rambachan, Jonathan Roth (2023), “A More Credible Approach to Parallel Trends”, Review of Economic Studies 90(5), 2555–2591. https://doi.org/10.1093/restud/rdad018 ; 저자 소속 기관 https://economics.mit.edu/research/publications/more-credible-approach-parallel-trends

정확한 평행추세를 가정하기보다는 허용 가능한 추세 위반 범위에 따라 효과 결론이 얼마나 변하는지 민감도를 제시한다. AMS 실측 검증에 가져올 것은 증원 직전 backlog가 이미 증가하던 상황을 분리하고, 어떤 정도의 선행 추세 차이에서 효과 방향이 바뀌는지 표시하는 방식이다. 2023년 논문에는 정오표가 별도로 있으므로 이 보고서에서는 상세 정리/계수의 재현이 아닌 방법의 개념만 사용한다. 현장 인력 배치 이력 없이 DiD/target trial을 시행하거나 결과를 주장하지 않는다.

### 3.5 ML: 잔여시간 예측과 정책 반응 예측은 다르다

João Gabriel Santin Botelho, Eduardo Alves Portela Santos, Alexandre Checoli Choueiri, José Eduardo Pécora Junior (2025), “Remaining time prediction in manufacturing systems: an approach based on ML and process mining”, Procedia CIRP 132, 165–170. https://doi.org/10.1016/j.procir.2025.01.028

이 연구는 생산 작업지시의 잔여시간 예측에 상태 전이와 ML을 결합하고 절대오차를 줄이는 선형 결합을 사용한다. 합성 로그에서 비교했다는 점에 유의한다. AMS에서는 일반 대기시간 추정의 보조 모델로 사용할 수 있으나, 현행 정책 기록에서 학습한 완료시간 모델에 인원 변수를 바꿔 넣는 것만으로 새 인력 정책의 인과 효과를 추정했다고 볼 수 없다. 다른 정책·공정의 holdout과 실행 가능성 제약의 검증이 필요하다. 실제 팹 정책 변경 발현시간 예측 결과: not found.

### 3.6 79초 물리 평가의 후보 선택에 다중충실도 적용

Zahra Zanjani Foumani, Mehdi Shishehbor, Amin Yousefpour, Ramin Bostanabad (2023), “Multi-fidelity cost-aware Bayesian optimization”, Computer Methods in Applied Mechanics and Engineering 407, 115937. https://doi.org/10.1016/j.cma.2023.115937

Mingzhou Fan, Byung-Jun Yoon, Edward Dougherty, Nathan Urban, Francis Alexander, Raymundo Arróyave, Xiaoning Qian (2024), “Multi-fidelity Bayesian Optimization with Multiple Information Sources of Input-dependent Fidelity”, UAI 2024, PMLR 244, 1271–1293. https://proceedings.mlr.press/v244/fan24a.html

Ke Li, Fan Li (2026), “Multi-Fidelity Methods for Optimization: A Survey”, ACM Computing Surveys 58(12), Article 298. https://doi.org/10.1145/3801959 (최근 종합 방법론 검토).

핵심은 저비용 근사와 고비용 상세평가의 연계, 특히 근사의 정확도가 입력 상태에 따라 달라질 수 있다는 점이다. 예를 들어 정비 큐는 이미 열린 고장의 인력대기 지연에는 충실하지만 PM을 미리 수행했을 때 이후 공정의 WIP 및 고장위험까지 얼마나 바뀌는지는 잘못 추정할 수 있다. 이 문장은 우리 모델에 대한 검증 가설이며 외부에서 확인한 TAKT 결과가 아니다.

저충실도(LF)를 제약·큐 예측, 고충실도(HF)를 전체 TAKT 시뮬레이션으로 둔다. $x$는 후보 레버·상태, $c(x,f)$는 평가 비용 [wall-clock s], $I(x,f)$는 상세모형의 결정을 개선하는 예상 정보가치로 두고, 하나의 가능한 선택 기준은

$$
(x^\*,f^\*)=\arg\max_{x,f}\ \frac{I(x,f)}{c(x,f)}\quad
\text{s.t. 남은 계산예산 및 안전/실행 가능성 제약}.
$$

이는 개념적 설계이지 위 논문의 acquisition function을 그대로 구현한 것은 아니다. 정보가치를 계산할 데이터가 부족하면 실용적인 대안으로 적격 필터→LF 후보 순위→불확실성을 반영한 상위 상세 검증을 사용한다. 물리 효과의 보장 판정은 HF 결과와 사전 경제조항으로만 확정한다. 잘못된 LF가 좋은 후보를 탈락시킬 수 있으므로 오프라인에서 랜덤 감사 후보, 정책/설비 유형별 예측 오차, 실제 유효 후보 보존율을 검증한다. 정해진 top-N을 설비 목록에 하드코딩하지 않고 남은 계산예산과 후보 효과 및 불확실성에 따라 선별한다. TAKT LF 속도 및 120초 내 성능, 실제 해결율 개선폭: not found.

## 4. (c) 보고된 수치 — 비교 단위와 전이 한계

아래는 문헌이 실제 보고한 수치 또는 명시적으로 사용한 설계조건만 모은 것이다. 동일한 효과량이 아니므로 평균 내거나 환산하지 않는다. 논문의 전문 접근이 막힌 경우 초록/하이라이트 수치라고 명시한다.

| 연도·연구·산업 | 보고값, 단위/분모 및 조건 | AMS 전이 |
|---|---|---|
| Chan, Huang, Sarhangian, 2021, Operations Research, 의료 | 일부 파라미터 영역에서 dedicated staffing 대비 기대 시스템 비용 10–50% 절감; 교대 시작 재배치의 확률/유체 모델 비교. 분모 전담 배치 기대 비용 | 인력 부분 유연성이 가치 있을 수 있음. 작업 응답시간 감소율이 아니며 전체 조건에 보장되지 않음. https://doi.org/10.1287/opre.2020.2050 |
| Chan, Sarhangian, Talwai, Gogia, 2022, Naval Research Logistics | 일반적인 교대 8–12 h; 한 대형 응급실 파일럿에서 평균 전체 응급실 LOS 1.7 h 감소와 연관. 분모 환자 체류시간의 평균 차이 | 실제 배치 개입의 운영 적용 근거. 실험 통제의 어려움을 저자도 언급. 1.7 h를 정비 착수/복구/정책 활성 지연으로 적용 금지. https://doi.org/10.1002/nav.22073 |
| Hu, Chan, Dong, 2024 온라인/2025 권호, Management Science | 응급실 고충실도 시뮬레이션에서 연간 인력 비용 10–16% ($2–3M) 절감 가능성을 보고, 적시 의료 접근 조건 유지. 연간 staffing 비용 기준 | 기본/증원 인력을 다른 의사결정 시계로 처리. 현장 실험 성과나 다운타임 절감률이 아님. https://doi.org/10.1287/mnsc.2021.02781 |
| Nielsen, Pisinger, 2023, Transportation Research Part E | 선착순 기본 예정계획 대비 약 10% 운행 거리 감소(실제 및 합성 입력의 계산실험); 거리 증가가 유의미하지 않은 조건에서 최대 70% 기술자가 비동적 업무일을 가질 수 있다고 보고 | 계획 업무와 변동 업무의 자원 분리 후보. 70%를 팹의 최적 예약 인력 비율로 사용 금지. https://doi.org/10.1016/j.tre.2023.103225 |
| Gamst, Pisinger, 2024, Networks | TDC 실사례 입력에서 이동시간 약 16% 감소. 상세 routing 근사를 별도 ALNS로 평가. 분모 기존 비교 시나리오의 이동시간 | 저충실도 계산 검증 구조. 이동이 지배적이지 않으면 수치 비전이. https://doi.org/10.1002/net.22188 |
| Irawan 등, 2023, JORS, 풍력 | 중기 계획 1개월, 운영 경로 1일: 모형의 계획기간 | 서로 다른 재계획 시간 스케일. 풍력의 월/일 숫자는 정비 응답 실측값이 아님. https://doi.org/10.1080/01605682.2022.2136543 |
| Sciau 등, 2024, JATM, 항공 | 활동 계획 정밀도 1 min; 산업용 첫 해 도출 목표 5 min 미만. 해당 수치는 알고리즘의 계획 정밀도·wall-clock 목표 | 물리적 시간과 계산시간 분리. 팹 tick이나 작업 착수 지연의 권고값 아님. https://doi.org/10.1016/j.jairtraman.2024.102537 |
| López-Pintado & Dumas, 2025, Information Systems | utility work-order 감독 로그 WK-ORD에서 동시 진행 활동 비율 64%, 동시수 평균 5.27·중앙값 2.0. 원문 Table 5, 활동 인스턴스 및 작업 중 자원 기준 | 실효 가용성과 다중 업무 기록 필요. 물리 작업의 동시 처리 가능 인원이나 속도 수치 아님. https://arxiv.org/abs/2410.16941 |
| Sanhueza, Delgado, Klapp, 2026, CIE, 항공 | 출판사 하이라이트: 다기술 인력은 단일기술 접근 대비 외부 비용 48.5% 절감, 시간 유연성은 비용 15% 절감, MRO 휴리스틱 대비 비용 78–93% 절감. 외부 비용/비용의 기준 비교로 상세 분모 구성·표본·조건은 전문 직접 확인 실패: not found | 자격·교대·업무 배정의 결합 최적화 연구 후보. 큰 절감폭을 일반화하지 않으며 TAKT 성능 목표/계수로 쓰지 않음. https://doi.org/10.1016/j.cie.2026.111801 |

정비 인력 변경부터 최초 영향 작업까지의 직접 실측 p50/p90, PM 주기 변경의 반도체 공정별 시간상수, 정비 인력 추가 한 명당 정지시간 감소율의 보편 값, 교대별 기술 생산성, 부품 교체 후 고장위험 감소 계수: **not found**.

전이 판정(본 연구): 자원 공유 구조, 작업창 규칙, 교대 활성 조건, 동시 작업 제약, 부하와 기술 분포, 다운타임·비용의 분모가 같거나 새 자료로 보정된 경우에만 수치 모형을 전이한다. 서로 다른 분야의 수치가 비슷하다는 이유로 보정값을 결정하지 않는다. 의료 환자는 설비와 달리 중증도 및 이후 임상 과정이 있으며, 통신/풍력/항공의 현장 이동 또는 기상/비행 제약도 팹과 다르다. 위 문헌의 모형 조건에 근거한 적용 제한이다.

## 5. (d) 공개 검증 자료 — 이번 시각에서 추가 발굴한 것

### 5.1 가장 중요한 추가 자료: 덴마크 TDC-NET

Clara Chini Nielsen, David Pisinger (2024-06-12), “Technician and Task instances for a Dynamic Technician Routing and Scheduling problem”, Technical University of Denmark/Figshare. https://doi.org/10.11583/DTU.25886707

발행기관 메타데이터에 실제 덴마크 통신회사에서 얻은 익명화된 11개 인스턴스, 각 인스턴스 1주간 task 및 technician CSV, 총 다운로드 1.59 MB가 기재되어 있다. 라이선스 CC BY 4.0(https://creativecommons.org/licenses/by/4.0/). 위치는 익명화되었으며 거리 관계를 근사적으로 유지했다고 명시한다.

| 파일 | 발행기관이 명시한 필드 | 검증 가능 부분 |
|---|---|---|
| Task CSV | id, priority, skills, duration, start_tw, end_tw, created, relevant_technician_ids, latitude, longitude | 시간창, 생성 시각별 backlog 구성, 필요 자격, 계획된 기간, 자격 가능 인력 |
| Technician CSV | id, master_id, skills, start_tw, end_tw, home_latitude, home_longitude | 기술자별 일일 가용 시간창, 기술 자격, 교대별 roster 입력 |
| 결여 또는 미확인 | 실제 start/end 및 복구, 실제 개별 출근·불가용 이력, 정책 변경 승인/시행, 설비별 다운타임: not found | 실제 인력 개입의 인과 효과 및 절대 다운타임은 식별 불가 |

실제 업무 요청과 근무창이 동시에 있다는 점에서 기존 F106의 NYC AMPS 작업·노동 실적 자료를 보완한다. 단, technician CSV의 시간창을 실제 출퇴근 실측으로 간주하지 않고 계획/입력 데이터로 해석한다. duration이 실제 완료 경과인지 계획 기간인지 메타데이터로 확정 불가: not found. CSV를 직접 다운로드하여 파싱한 것은 아니다. DOI 리디렉션 직접 열기에서 캐시 오류가 있었으나 발행기관 검색 추출에서 위 데이터 설명·라이선스를 확인했다.

추가 자료: Mette Gamst, David Pisinger (2023), “Data and results for the paper Decision Support for the Technician Routing and Scheduling Problem”, Zenodo v1. https://zenodo.org/records/7904015 ; https://doi.org/10.5281/zenodo.7904015

공개 카탈로그에 mathlouthi_instances.zip, raw_results.xlsx, TDCData_instance.zip이 등재되며 각각 약 199.1 MB, 1.3 MB, 60.2 MB로 표시된다. 미국 NLM Dataset Catalog의 권리 표기는 CC BY 4.0. https://datasetcatalog.nlm.nih.gov/dataset?q=0002209930 . 논문 결과 재현용 자료로 사용할 수 있으나 현장 운용에서 실제 변경 정책을 무작위 배정했다는 근거는 아니다. 실제 파일 필드·결과 재계산 not found(미실행).

### 5.2 대기·작업 요청/응답·자원 이벤트를 검증할 이웃 분야 자료

| 자료 및 발행기관/년도 | 접근 및 수록 내용 | 한계와 추천 검증 |
|---|---|---|
| London Fire Brigade Mobilisation Records, Incident Records, London Datastore (2009년 이후, 2026-11-20 갱신 표시) | 출동한 소방차, 출발 배치 장소, 현장 도착시각 등의 이력; 자료 페이지 OGL v2 표기. https://data.london.gov.uk/dataset/london-fire-brigade-mobilisation-records-24r65 ; https://data.london.gov.uk/dataset/london-fire-brigade-incident-records-em8xy | 사건별 요청·출동·도착 구분 및 여러 자원/사건 연결의 검증 후보. 실제 사람 roster·정비 작업지시·공장 정지시간 없음 또는 not found. 2014년 10개 소방서 폐쇄가 공지되어 있으나 이 자료만으로 전후 인과 효과를 추정하지 않음 |
| Boudewijn van Dongen (2014), BPI Challenge 2014, 4TU.Centre for Research Data/Rabobank ICT | 익명 ITIL change·incident·interaction·activity CSV. https://ais.win.tue.nl/bpi/2014/challenge.html ; incident https://doi.org/10.4121/uuid:3cfa2260-f5c5-44be-afe1-b70d35288d6d ; activity https://doi.org/10.4121/uuid:86977bac-f874-49cf-8337-80f26bf5d2ef | 계획 변경과 후속 서비스 업무 연결, 담당 자원/전이 파싱 가능성. 공개 챌린지의 배포 경로는 확인했으나 개별 데이터 라이선스 원문·실제 roster·정비 다운타임은 not found. 2021년 이전 자료이며 구조용 |
| Orlenys López-Pintado, Marlon Dumas, 2024/25, 재현 패키지 | 논문은 source code, datasets, models, instructions를 아래 공개 저장소로 안내. https://github.com/orlenyslp/probabilistic_resource_calendars ; https://arxiv.org/abs/2410.16941 | 확률적 달력의 로그 재현 비교. 특정 utility log 원자료가 전부 공개인지 및 개별 데이터 재사용 약관, 정책 변경/근무표 이력은 not found. 저장소 파일 검증 미실행 |
| WOMBAT, Hammond & Cooperman (2022 이후) | 오픈소스 DES, 공식 문서 및 예제 API, Apache-2.0 코드 라이선스. https://github.com/NLRWindSystems/WOMBAT ; https://nlrwindsystems.github.io/WOMBAT/ ; https://doi.org/10.2172/1894867 | 정비·고장·시간창 및 취소/미완료 이벤트 생성과 장부의 구조 비교. 합성 시뮬레이션 결과는 현장 정비 실적이나 실제 인력 정책 이력으로 인정하지 않음. 개별 예제 입력의 라이선스 별도 확인 필요 |
| OCEL 2.0의 Order Management 합성 이벤트 로그, Benedikt Knopp, Wil van der Aalst, 2026 공개 레코드 | JSON, CSV, SQLite, XML 등 객체별 데이터, NLM 카탈로그 CC BY 4.0. https://zenodo.org/records/18376622 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0003480975 ; 설명 https://ocel-standard.org/event-logs/simulations/order-management/ | 사람·작업·다중 객체 조인 및 시간 변경 처리 확인. 합성 주문 업무이며 유지보수 인력 변경의 실측 검증에는 부적합. 파일을 실행·다운로드하지 않음 |

기존 보고서의 NYC AMPS Work Orders/Labor는 실적 노동량의 보완 자료이므로 유지한다. 이 보고서에서는 중복 조사를 하지 않았다. 기존 보고서가 제공한 공식 자료 링크는 https://catalog.data.gov/dataset/asset-management-parks-system-amps-work-orders 및 https://catalog.data.gov/dataset/asset-management-parks-system-amps-labor 이다.

**결론:** 공개 자료의 목적을 세 단계로 분류한다. (1) 자료 형식·스케줄 구조의 검증: TDC-NET, OCEL 등; (2) 운영 기록의 예측 검증: 실제 착수/종료 로그가 확보된 경우, 예컨대 LFB는 출동/도착이라는 유사 이벤트의 검증; (3) 정책의 실제 반사실/인과 효과 검증: 공장에 맞는 전향 시험 또는 충분한 관찰자료 필요. 세 번째를 완결하는 공개 팹 자료는 not found. 다른 분야에서도 모든 항목을 갖춘 공개 원자료는 not found.

## 6. (e) 재현 가능한 비교 — 새로운 합성 검증과 외부 입력 holdout

### 6.1 실험 질문: 더 빠른 첫 영향은 전체 개선인가?

기존 F106의 합성 A/B(추가 인력)와 달리 이번에는 **증원이 아닌 동일 인력의 구역 간 재배치**를 다룬다. Chan 등의 부분 유연성 모형이 보여준 운영 문제에서 착안했다. https://doi.org/10.1287/opre.2020.2050 ; https://doi.org/10.1002/nav.22073

아래 숫자는 독립적인 논리 검증용 합성 입력이며 문헌 계수나 TAKT 실측값이 아니다. 시간 단위 min. 결정 시각 0, 관측 구간 $[0,60)$, 작업은 서로 다른 설비의 CM이며 고장 발생부터 복구까지 다운. 작업자 2명, 비선점, 작업 1건당 작업자 1명, 이동·검사 시간 0, 동일 기술, 작업완료 즉시 복구. 기준 정책은 작업자 0을 구역 A, 작업자 1을 구역 B에 고정. 변경 정책은 15분 경계에서 작업자 1을 A로 재배치하고 H까지 유지. 두 팔의 작업 도착은 고정하고 동시에 가능한 작업은 (고장시간, 작업ID) 순서로 선택한다.

| 사례 | 작업 | 구역 | 고장/ready [min] | 소요 [min] |
|---|---|---|---|---|
| 개발 A와 holdout B 공통 | A0 | A | 0/0 | 30 |
| 공통 | B0 | B | 0/0 | 15 |
| A | A1 | A | 0/0 | 10 |
| B | A1 | A | 0/22 (부품 제약) | 10 |
| B | B1 | B | 16/16 | 30 |
| 음성 대조 N | A0, B0만 존재 | A,B | 위와 같음 | 위와 같음 |

비교 지표: $D^a(H)=\sum_j\max(0,\min(H,u_j^a)-\max(0,f_j))$. 서로 다른 설비 한 고장씩이라는 이 사례의 가정에서만 작업별 합산 가능. $u_j^a$는 복구 시각; H 내 미복구는 H로 절단, $f_j$는 고장시각, 단위 equipment-min. 절감은 $\Delta D=D^0-D^1$, 양수이면 개선.

| 사례/작업 | 기준 실행 [start,end) | 변경 실행 | 정지 기준/변경 [equipment-min] |
|---|---|---|---|
| A 공통 A0/B0 | [0,30), [0,15) | 동일 | 45/45 합계 |
| A A1 | [30,40) | [15,25) | 40/25 |
| A 합계 | | | 85/70 |
| B 공통 A0/B0 | [0,30), [0,15) | 동일 | 45/45 합계 |
| B A1 | [30,40) | [22,32) | 40/32 |
| B B1 | [16,46) | H 내 미착수 | 30/44 |
| B 합계 | | | 115/121 |
| N 합계 | | | 45/45 |

A의 첫 영향을 받은 작업은 변경 팔 A1(15분), 전체 절감 15 equipment-min. B의 첫 영향은 기준 팔의 B1 착수(16분; 변경에서는 안 함)이며 변경 팔의 첫 새 착수 A1은 22분. 대상 A 구역은 8 equipment-min 절감했지만 B 구역에서 14 equipment-min 추가 정지가 발생하므로 전체 효과는 −6 equipment-min. N은 활성은 되었지만 첫 영향을 받은 작업이 없고 절감 0이다. 즉, 빠른 발현과 대상 공정의 국소 개선을 전체 개선으로 승격할 수 없다.

다음 코드는 독립 Python 구현이며 패키지 없이 실행된다. 이 보고서를 작성하며 동일 코드를 실제 실행하여 A/B/N 결과를 확인했다. 실제 TAKT에서 실행한 결과는 아니다. B는 개발 A와 다른 사전에 분리한 논리 시험 사례이나 이 보고서 작성자가 B의 결과를 이미 알고 있으므로 실제 블라인드 holdout으로 주장하지 않는다.

~~~python
def run(case, moved, H=60):
    # id: (area, failure/release, ready, duration)
    jobs = {"A0": ("A", 0, 0, 30), "B0": ("B", 0, 0, 15)}
    if case == "A":
        jobs["A1"] = ("A", 0, 0, 10)
    if case == "B":
        jobs.update({"A1": ("A", 0, 22, 10),
                     "B1": ("B", 16, 16, 30)})
    busy = [0, 0]
    starts, ends = {}, {}
    for t in range(H):
        for w in range(2):
            if busy[w] > t:
                continue
            # Worker 1 may move only at the approved boundary;
            # ongoing work remains nonpreemptive.
            area = "A" if w == 0 or (moved and t >= 15) else "B"
            eligible = [
                j for j, (a, r, g, p) in jobs.items()
                if a == area and r <= t and g <= t and j not in starts
            ]
            if not eligible:
                continue
            j = min(eligible, key=lambda j: (jobs[j][1], j))
            starts[j] = (t, w)
            ends[j] = t + jobs[j][3]
            busy[w] = ends[j]
    D = sum(max(0, min(H, ends.get(j, H)) - r)
            for j, (a, r, g, p) in jobs.items())
    return starts, D

def compare(case):
    s0, d0 = run(case, False)
    s1, d1 = run(case, True)
    a = {(t, j, w) for j, (t, w) in s0.items()}
    b = {(t, j, w) for j, (t, w) in s1.items()}
    first = min((e[0] for e in a ^ b), default=float("inf"))
    return first, d0, d1, d0 - d1

assert compare("A") == (15, 85, 70, 15)
assert compare("B") == (16, 115, 121, -6)
assert compare("N") == (float("inf"), 45, 45, 0)
~~~

이 코드에서 infinity는 H 내 이벤트 없음의 표시이며 영원히 효과 없음이 확인되었다는 의미가 아니다. 업무가 H 이후에도 계속되면 우측 검열로 보고한다. 여러 작업이 동일 설비에 대해 중첩되거나 생산이 재개되면 실제 상태구간 합집합 적분으로 교체한다. 실제 교대 이동 시 이미 진행 중 업무가 끝나야 하는지, 다음 교대까지 기다려야 하는지는 TAKT 계약에 맞춘다. 이 합성 사례에서는 15분에 B0가 종료되어 모호하지 않다.

### 6.2 PM 주기와 예약 동결의 두 번째 논리 시험

Irawan 등의 중기/단기 재계획 및 Sciau 등의 활동 제약에서 착안한 별도 합성 입력이다. https://doi.org/10.1080/01605682.2022.2136543 ; https://doi.org/10.1016/j.jairtraman.2024.102537

t=0의 사용량 카운터 0, 증가율 1 단위/min. 기준 주기 40 단위, 변경 20 단위, 규칙 활성 15분, H=60분, 정비 기간 10분, 작업창 [20,60], 동일 직원·부품 가용. 평가 구간에 같은 부품의 신규 고장이 없고 PM 이후 사용량은 초기화하며 이미 예약된 다음 PM의 추가 회차는 이 단위시험에서는 발생시키지 않는다(단일 회차 검증).

| 조건 | 기준 | 변경 | $T_{\rm first}$ | $D^0,D^1$ |
|---|---|---|---|---|
| 기존 승인 예약 잠금 | 40–50 min | 40–50 min (기존 예약 유지) | H 내 미발현 | 10,10 equipment-min |
| 재계획 허용 | 40–50 min | 20–30 min | 20 min | 10,10 equipment-min |

첫 번째 조건은 주기 변수 변경이 곧 작업 변화가 아님을 검증한다. 두 번째 조건은 첫 작업이 빨라져도 누적 정지가 줄지 않을 수 있음을 검증한다. 실제 PM 정책에서는 반복 회차·부품 수명·갱신·변경된 사용량 및 후속 고장을 반영해야 한다. H를 길게 늘리면 결과가 달라질 수 있으므로 본 단위시험의 10분을 실제 유지보수 효과로 사용하지 않는다. 두 사례는 손계산한 기대값이며 실제 제품 실행은 not found(미실행).

### 6.3 TDC-NET으로 외부 입력 holdout 설계

실제 실측 정책 효과가 없으므로 다음은 **실제 입력에서의 제약 및 시뮬레이션 계산 검증** 절차이며 현장 인과 검증이 아니다. 데이터: https://doi.org/10.11583/DTU.25886707 (CC BY 4.0).

1. 원본 11개 인스턴스와 라이선스 및 파일 목록을 확보하고 해시 기록. 날짜/타임존·duration 단위·시간창 의미를 사전 확인. 불명확하면 not found로 두고 원저자 정의가 확보될 때까지 물리 단위 비교 금지.
2. 파일명(year/instance number) 정렬 규칙을 기록하고 한 인스턴스를 전체 holdout으로 사전 봉인, 나머지를 개발용으로 사용한다. 가능하면 가장 최근의 한 주를 holdout으로 선택하되 파일 날짜·표본의 겹침을 확인한 뒤 확정. 동일 technician master_id 반복에 의한 누수는 추가 분할에서 검사. 본 조사에서 실제 파일명과 봉인 ID는 확인 못 했으므로 not found.
3. 각 스냅샷의 created 시각까지 알려진 요청만 입력으로 사용한다. 나중 요청은 외생 사건으로 해당 시각에 주입한다. start_tw가 미래여도 이미 등록된 예약은 포함. technician의 기술·일별 근무창으로 적격성 판단. 위치/이동시간 근거가 없거나 불명확하면 이동 0인 구조 시험과 별도의 이동 민감도 시험을 구별하며 실제 현장 시간으로 주장하지 않는다.
4. B0: 현재 roster와 고정된 예정업무, 사전 정의된 ready/priority 정책. B1: 기존과 동일하되 자격 있는 사람의 다음 허용 교대 배정만 한 건 수정. B2: PM/예약 시간창 변경(실제 PM 유형이 없다면 별도 합성 업무 표시). 동일 작업 도착 및 작업기간 시나리오, 동일 seed. 변경 이후 신규 예약은 각각의 정책으로 재계획한다.
5. 고정 지연 기준 추정기와 소형 제약·큐 모델의 첫 영향 및 누적 대기 노동량 예측을 비교한다. 상세 비교기는 별도 구현/검증된 스케줄러로 두고 동일 제약을 적용. 다운타임이 실제로 없는 통신 자료에서 모든 미처리 작업을 설비 다운으로 간주하지 않는다. 필요하면 명시적 합성 '모든 CM은 대기 중 다운' 가정으로만 D를 계산하고 실제 D와 분리한다.
6. holdout에서 시간창 위반, 자격 불일치, 작업 중복, 승인 전 착수, 이미 잠긴 일정의 임의 이동은 하드 실패다. 작업시간 단위와 정확한 결과를 모르면 시험 미수행으로 남긴다.

### 6.4 실제 TAKT 평가: 예측 정확도·운영 효과·경제조항을 분리

현행 활성 정책을 기준으로 동일 스냅샷에서 후보별 쌍 평가. 동일 시드를 사용하되 사건별 난수 흐름의 차이로 우연한 고장 전개가 달라지지 않도록 안정된 사건 ID 기반의 난수 스트림을 설계한다. 이는 본 보고서의 재현성 권고이며 기존 F106의 공통난수 계약을 유지한다.

$$
D_g^a(H)=\sum_{i\in g}\int_0^H U_i^a(t_d+u)\,du,\quad
\Delta D_{\rm total}(H)=\sum_g[D_g^0(H)-D_g^1(H)].
$$

$U_i^a$는 설비 다운 상태 indicator, $g$는 겹치지 않는 설비군, 시간은 h, 결과는 equipment-hour. 계획/비계획 및 생산 요구 구간 지표도 구별한다. 대상 구역 외 정지의 전가를 별도 열에 보고하고 전가 포함 총효과를 최종 장부에 사용한다. 동일 생산 손실을 중복 산정하지 않는다.

H까지 완전히 관측된 결정 $i$의 $\widehat p_i(H)$는 사전 최초 영향 발생 확률, $y_i=\mathbf1(T_i\le H)$는 실제 발생. 다음 지표를 동시에 사용한다.

$$
BS(H)=\frac1n\sum_i(\widehat p_i(H)-y_i)^2,\quad
MAE_T(H)=\frac1n\sum_i|\min(\widehat T_i,H)-\min(T_i,H)|,\quad
MAE_D(H)=\frac1n\sum_i|\widehat{\Delta D_i}-\Delta D_i^{HF}|.
$$

BS는 무차원, $MAE_T$는 시간, $MAE_D$는 equipment-hour. $\widehat T_i$가 점예측일 때만 MAE_T를 계산한다. 검열이 H보다 앞서는 관측은 별도 검열 처리 없이는 식을 적용하지 않는다. H 내 미발현은 H까지의 제한시간에서만 동일하게 표기하고 장기 발현 여부를 예측했다고 주장하지 않는다. 두 기간 이상의 사전 H에서 지표를 보고한다.

다중충실도 모델에서 추가 검증할 지표(본 연구 정의):

$$
Recall_{\rm eligible+}=\frac{\#\{\text{HF에서 적격·경제조항 통과한 후보 중 LF가 보존한 후보}\}}
{\#\{\text{HF에서 적격·경제조항 통과한 후보}\}}.
$$

분모가 0이면 정의 불가. 모든 후보의 HF 결과가 없을 경우 전체 recall을 측정했다고 말하지 말고, 별도 무작위 감사 표본 또는 오프라인 충분 예산에서 평가한다. 순위 regret은 $\max_{x\in\mathcal X}V_{HF}(x)-V_{HF}(\hat x)$로 정의한다(효용 $V$, 평가한 후보 집합 $\mathcal X$, 선택 $\hat x$; 전체 후보 HF를 측정한 경우). 정확 설비가 무엇인지 AMS가 알 수 없는 문제는 oracle 팔을 별도 두어 분석하되 실제 운용 성능 분모에는 정답 정보를 누설하지 않는다. 새 방법의 실제 계산 시간은 p50/p90과 최대시간을 별도 기록하고 120초 안에 종료하는지 평가한다.

이 지표와 단위는 기존 F106과 본 보고서의 설계 계약이다. 근거는 분포 재현과 fidelity 검증에 대한 최신 연구 https://arxiv.org/abs/2410.16941 ; https://proceedings.mlr.press/v244/fan24a.html 및 인력 유연성의 전체 비용 비교 https://doi.org/10.1287/opre.2020.2050. 실제 허용오차·경제성 목표 수치·필요 시드 수: not found; 프로젝트 판정 계약에서 시험 전에 확정할 사항.

### 6.5 무엇이 이 제안을 무효화하는가

| 반증 조건 | 판정 |
|---|---|
| 음성 대조 N 또는 잠긴 PM에서 H 내 작업 차이를 보고함; 허용 경계 전 조치를 계상함 | 활성/계측 오류. 배포 불가 |
| Holdout B에서 대상 구역만의 개선을 전체 개선으로 표시; 미착수 B1의 H까지 정지를 누락 | 자원 전가·종단 장부 오류. 배포 불가 |
| 확률 달력에서 기술자 이벤트가 없다는 이유로 전부 비가용 처리; 실제 데이터에서 예측 가용성이 교대/역할별로 지속 편향 | 가용성 추정 실패. 관측 보강 또는 단순 roster로 되돌림 |
| 독립 공정/시드 holdout의 first-event calibration 및 누적 D 예측에서 고정 지연/기본 큐보다 사전 기준상 개선이 없거나 오류·시간비용이 더 큼 | 저충실도 모델 개선 주장을 기각 또는 적용 범위 제한 |
| LF가 HF에서 유용한 후보를 자주 탈락시키거나 낮은 상관 영역에서 순위 반전이 반복 | 스크리닝 근거 실패. HF 감사 확대 또는 해당 영역 LF 사용 중지 |
| 실제 시행 전후 자료에서 추세·업무 구성·인력 풀의 간섭을 조정하면 개선이 사라지거나 민감도 범위에 0/반대 방향이 포함 | 현장 인과 효과 확정 보류; 모델 정확도와 정책 우월성을 구분 |
| 발현 예측은 정확하지만 비용/수율/전체 시드 경제조항을 만족하지 못함 | 추정기는 맞을 수 있으나 정책 채택 실패 |

정책 효과 검증은 단일 레버별 비교부터 시작한다. 이후 여러 레버가 교대와 공유 자원을 동시에 변경할 때 상호작용을 평가한다. 정지시간의 단순 차이, 대상 설비 물리적 회복, 경제성, 후보 선택이 모두 다른 판정 열을 가져야 한다.

## 7. 최신 연구의 증거 등급·실행 순서 및 한계

### 7.1 2021–2026년 변화의 읽는 법

- 2021–2022: 교대 시에만 인력을 조절하는 확률 제어와 실제 운영 파일럿의 연결. 확립된 부분은 제약을 가진 제어 모델의 조건부 결과이며, 실제 파일럿의 관찰 연관은 별도 등급이다. https://doi.org/10.1287/opre.2020.2050 ; https://doi.org/10.1002/nav.22073
- 2022–2024: 풍력과 통신에서 중기/단기 재계획, 예정 작업과 동적 작업의 분리, 제약계획 및 비용 근사 검증. 산업 입력 계산실험과 실제 효과 측정은 다르다. https://doi.org/10.2172/1894867 ; https://doi.org/10.1080/01605682.2022.2136543 ; https://doi.org/10.1016/j.tre.2023.103225 ; https://doi.org/10.1002/net.22188 ; https://doi.org/10.1016/j.jairtraman.2024.102537
- 2023–2025: 확률적 가용성·대기 원인 로그·검열된 예측의 coverage·입력에 따라 달라지는 저충실도 정확성. 조건부 방법론 및 로그 재현 능력이지 인력 정책 인과 실증은 아니다. https://doi.org/10.1016/j.is.2024.102471 ; https://doi.org/10.1016/j.is.2024.102434 ; https://doi.org/10.1093/jrsssb/qkac004 ; https://proceedings.mlr.press/v244/fan24a.html
- 2026: 항공의 다기술·시간·공간 노동 유연성 통합과 target trial 시간 원점의 명확화, 다중충실도 최적화에 대한 종합 연구. 세 방법의 적용 대상은 각각 다르며 2026년 사례가 반도체 응답시간을 직접 측정한 것은 아니다. https://doi.org/10.1016/j.cie.2026.111801 ; https://doi.org/10.1136/bmj-2025-084909 ; https://doi.org/10.1145/3801959

### 7.2 AMS에 적용할 순서(제안, 아직 검증하지 않은 구현)

1. 정책 승인/활성 및 잠금 계약을 먼저 정의하고, 불가 사유와 결정 당시 가용 정보 기록.
2. 교대/자격/동시자원/확정 일정의 제약으로 빠른 실행 가능성 필터 구현. 다른 구역의 업무 지연도 포함.
3. 고정된 roster 모델과 실제 가용성 확률 모형의 검증. PM 임계값 도달과 작업창 재계획을 분리.
4. 합성 A/B/N과 PM 동결 사례에서 경계·업무 대칭차·누적 정지 검증. TDC 입력과 WOMBAT/OCEL 구조로 독립 비교를 설계.
5. 기존 AMS 원인·레버 순위와 결합해 LF로 후보를 선별하고 HF로 상세 확인. 실행 가능하다는 이유만으로 실제 고장을 해결한다고 주장하지 않음.
6. 현장 이력이 축적되면 동일 적격·추적 조건의 정책 비교, 단계적 도입의 event study 또는 관측 전략 비교를 시행. 정책 효과와 추정 정확성, 경제적 채택을 각각 판정.

### 7.3 이 보고서의 조사·실행 한계와 설계 선택

- 검색 및 원문 확인: 공개 출판사 텍스트, 저자 arXiv 원문, 저자 소속 대학/공공기관 메타데이터, 공개 데이터 카탈로그 및 프로젝트 문서를 확인했다. Elsevier, Wiley, Taylor & Francis 등의 일부 원문 열기는 HTTP 403/429로 실패하여 상세 전문/실험표 확인이 불가능했다. 2026 항공 논문의 절감 수치는 하이라이트 수준이며 상세 분모는 not found. DOI 접근이 막힌 공개 데이터는 검색 추출의 제공기관 메타데이터를 사용했으며 다운로드/파일 직접 검증을 주장하지 않는다. BMJ 출판사 검색 본문/인쇄용 추출과 PubMed 서지를 확인했다.
- 실제 외부 dataset 파일 다운로드, WOMBAT·Kronos 실행 및 실제 TAKT 코드 실행은 수행하지 않았다. 실제 독립적인 블라인드 holdout 결과 not found. §6.1의 독립 Python 논리 시험 A/B/N은 실행했으며, PM 단위 사례는 손계산이다.
- 외부 문헌의 수치는 각각 다른 단위/조건/목적의 결과다. 보고서에 범용 반응시간 수치가 없다는 사실은 문헌의 부재를 증명하지 않고 이번 범위의 not found를 뜻한다.
- 본 연구에서 결정한 설계 선택: 60분 H 및 15분 활성의 합성 입력, 비선점, 단일 작업자, 두 구역 재배치, PM 단일 회차, 비용 없는 이동은 테스트 가정이다. 실제 TAKT 시간 단위나 교대 규칙으로 채택한 것이 아니다.
- 기존 사용자 요구는 변경하지 않는다. 원인·설비·레버 연결을 진단한 후 조절 가능한 값을 비교하며 현재 활성 기준 및 경제조항을 유지한다. 본 보고서는 새로운 레버 성능 수치 또는 실제 생산 성능의 개선을 승인하지 않는다.

## 8. 최종 요약 — 이웃 분야 시각이 바꾸는 것 → 지원 출처

| 우리 사례에 대한 변경 권고 | 지원 출처 URL |
|---|---|
| 단순 인원 증가와 교대 경계 재배치, 단기 호출/증원을 별도 레버로 구성하고 원래 공정의 대기 손실을 같이 계산 | https://doi.org/10.1287/opre.2020.2050 ; https://doi.org/10.1002/nav.22073 ; https://doi.org/10.1287/mnsc.2021.02781 |
| 예약된 PM·새 고장·기술 및 시간창을 함께 평가하고, 확정 작업과 재계획 가능한 작업을 분리 | https://doi.org/10.1016/j.tre.2023.103225 ; https://doi.org/10.1016/j.jairtraman.2024.102537 ; https://doi.org/10.1080/01605682.2022.2136543 |
| 정책 활성/dispatch/실착수/복귀·취소·미완료를 독립 사건으로 남기고 다운타임을 상태로 적분 | https://doi.org/10.2172/1894867 ; https://nlrwindsystems.github.io/WOMBAT/API/simulation_api.html ; https://nlrwindsystems.github.io/WOMBAT/changelog.html |
| 명목 교대표와 실효 가용성을 구분하고 다중 blocking 원인 및 객체 중심 이벤트를 기록 | https://doi.org/10.1016/j.is.2024.102471 ; https://doi.org/10.1016/j.is.2024.102434 ; https://www.ocel-standard.org/ |
| 검열된 지연에 대해 조건부 모형과 calibration을 평가; 실제 정책 도입은 시간 원점·교란·간섭·추세 가정을 별도 확인 | https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1136/bmj-2025-084909 ; https://doi.org/10.1016/j.jeconom.2020.12.001 ; https://doi.org/10.1093/restud/rdad018 |
| 실제 기술자×일별 근무창 및 작업 생성 시간창의 공개 TDC 자료를 구조 holdout으로 사용하되 현장 인과 검증으로 승격하지 않음 | https://doi.org/10.11583/DTU.25886707 ; https://doi.org/10.5281/zenodo.7904015 |
| 계산예산 안에서 저충실도 큐/제약 모델의 후보 보존율 및 오류를 검증하고 상세 물리 평가로 최종 판정 | https://doi.org/10.1002/net.22188 ; https://doi.org/10.1016/j.cma.2023.115937 ; https://proceedings.mlr.press/v244/fan24a.html ; https://doi.org/10.1145/3801959 |
