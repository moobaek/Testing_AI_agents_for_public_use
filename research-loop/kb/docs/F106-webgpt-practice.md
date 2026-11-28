---
id: F106-webgpt-practice
question_id: F106
domain: factory-sim
source: webgpt-practice
title: 간접 정비 레버가 영향을 주기까지의 시차
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 인력 상한·주기 조정이 시험 구간에서 효과 0
---
# F106 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 정비 인원·예방정비 주기 변경의 효과 발현시간 — 현장 실무·표준·벤더 관점

조사일: 2026-11-29. 적용 대상: TAKT 공장 시뮬레이션/AMS 반도체 12공정 및 공장 공통 정비 정책. 일반 채팅에서 공개 웹 검색으로 발행기관, 벤더 공식 문서, 전문협회 지침, 정부 연구기관 자료를 확인했다. Deep Research 미사용. 기존 F106 일반 조사를 GitHub master에서 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md . 이미 다룬 정상/비정상 대기행렬, Weibull, 생존분석, 공통난수 이론의 반복을 피하고 실무 시스템의 상태·설정·측정 단위를 보완한다. SEMI E10과 NYC AMPS는 연결에 필요한 범위만 재인용한다.

## 0. 결론 및 근거 판정

**정비 인력 변경은 실제로 배정할 수 있는 기술별 근무 용량의 변경이고, 정비주기 변경은 향후 작업지시 생성·재계획 규칙의 변경이다. 승인과 활성, 생성, 작업 시작, 생산 복귀는 서로 다른 사건이다.** IBM Maximo의 교대 가용성 및 고정/유동 PM, Microsoft Dynamics의 유한용량 예약과 자격, Oracle의 forecast/WO generation horizon 및 배치 실행, SAP의 call horizon이 이러한 구별을 지원한다.

핵심 근거 URL:
- https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=crews-crew-availability
- https://www.ibm.com/docs/en/mam/7.6.1?topic=application-preventive-maintenance-frequency-schedules
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faims/guidelines-to-set-up-maintenance-plant-parameters.html
- https://docs.oracle.com/html/F92852_02/how-you-generate-maintenance-work-orders-based-on-a-forecast.html
- https://help.sap.com/doc/saphelp_nw70/7.0.12/ja-JP/3c/abb377413911d1893d0000e8323c4f/content.htm?no_cache=true

| 질문 | 현장 관점 결론 |
|---|---|
| (a) 관측량 | 정책 결정→활성→생성/재계획→최초 실행 차이→복구를 별도 계측. |
| (b) 방법 | 기술별 잔여 인시와 근무 달력, 준비 여부, 확정 예약, 상태 전이, 생성 배치를 초기화하는 소형 스케줄러. |
| (c) 실무 수치 | backlog 목표, 계획 horizon, 생성 cadence, 벤더 현장지원 SLA는 존재. 실제 팹의 인원/PM 변경→최초 영향 작업 실측 분포: not found. |
| (d) 공개 자료 | 날짜가 붙은 WO 및 노동/정비 담당자 기록 일부 존재. 동일 공장의 전체 가용 roster+정책 변경+설비 상태 결합 원자료: not found. |
| (e) 검증 | 기준 활성 정책 대비 같은 추적기간 최초 영향과 누적 정지를 비교하고 미발현, 잠긴 작업, 종단 미완료를 기록. 독립 holdout에서 반증. |

제품 문서는 기능과 설정 의미의 일차 근거이지 실제 팹의 채택 비율 또는 실제 반응시간의 실측 증거가 아니다. 표준 요구사항, 협회 권고, 제품 예시, 실제 산업 집계, 본 보고서의 설계 제안을 구분한다.

### 0.1 내부 관측과 가정

사용자 제공 질문 및 내부 01-FACTORY-SIM-BRIEF.md의 잠정 수치: 62개 고정 관측 시점, 81개 평가 사건, 검출 59/65, 정확 설비 14/71(복수 허용 42/71), 정확 원인 8/71, 연결 레버 7/71, 실제 해결 0/81. 실제 고장 설비 직접정비 5/5 회복, 최상위 설비 적중 16/92. 물리 what-if 후보 한 건 약 79초, 계산 예산 약 120초. 소모품 5건 중 4건은 이미 정비 승인. 사람/사고/차량 사건은 짧고 자가종료하는 경우가 있다. 외부 공개 검증 URL: not found(사용자 제공 내부 결과). 분모가 서로 다르므로 같은 표본의 연속 확률이라고 가정하지 않는다.

79초는 계산시간이지 정책의 물리 응답시간이 아니다. 공장판 tick의 물리 길이: not found. 물류판 30초 tick을 공장판에 전용하지 않는다. 직접정비 성공은 인력 증원이나 PM 변경의 성공을 뜻하지 않는다. 원인 설비 선정, 레버 적격성, 실행 차이, 물리 회복, 경제조항은 각각 판정한다. 자격 인력 재배치와 채용·교육이 필요한 증원도 구별한다. 본 보고서의 합성 예시는 h 단위이며 문헌 추정치가 아니다.

## 1. (a) 운영적 정의와 표준

### 1.1 표준/지침의 범위

| 발행기관·판본/문서 | 지원하는 측정 경계 | 한계 및 URL |
|---|---|---|
| IEC 60050-192, IEV 192-07-12 | administrative delay(관리상 정비 지연) | 승인·관리 지연과 기술 수리를 분리. https://www.electropedia.org/iev/iev.nsf/display?openform&ievref=192-07-12 |
| IEC 60050-192, IEV 192-07-13 | logistic delay(정비에 필요한 자원 제공 지연) | 관리 지연과 구분. 인력·부품·공구 등의 대기를 별도 계측. https://www.electropedia.org/iev/iev.nsf/display?openform&ievref=192-07-13 |
| CEN/TC 319, EN 15341:2019+A1:2022, BSI 채택본 | 정비 성과 KPI 체계 | 공식 서지·공개 미리보기 확인. 정책 반응시간 공식은 not found. https://knowledge.bsigroup.com/products/maintenance-maintenance-key-performance-indicators-2 ; https://ecommerce.sist.si/catalog/standards/cen/fd8282fc-5fa6-4b32-b7ce-e5e3d6d735ec/en-15341-2019a1-2022 |
| ISO/TC 251, ISO 55001:2024 | 자산관리 시스템 요구사항, 자산 성과·위험·비용과 조직 목표 | 공개 서지/설명. 정책 변경 응답 지연의 수치 없음(not found). https://www.iso.org/standard/83054.html |
| SEMI E10 | 반도체 설비 신뢰성·가용성·정비성 및 이용도 측정의 틀 | 공식 초록 및 기존 조사. MTTR을 정책 변경→첫 영향 시간으로 대체할 근거 not found. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| SMRP Best Practices Committee, 5판(2009–2017 저작권 표시), 7판 공식 안내 | 계획/준비 backlog, 노동량·분모 및 관리 목표 | 전문협회 가이드이지 강제 표준 아님. 5판 공개 사본, 7판 전문 회원 제공. https://smrp.org/Learning-Resources/SMRP-Library/Best-Practices-Metrics-Guidelines/ ; https://tegnum.edu.pe/wp-content/uploads/2023/09/Standard-SMRP-Best-Practices-Metrics-5ta-Edition-1.pdf |
| EPRI, M. DeCoster(project manager), Best Practice Guideline for Maintenance Planning and Scheduling, report 1000320, 2000 | 발전소 계획·스케줄링 실무 및 지표 | 역사적 타 산업 지침, 팹 실측 응답시간 아님. https://restservice.epri.com/publicdownload/000000000001000320/0/Product |

VDI, VDA, ASTM, SAE의 직접 해당 공개 표준(반도체 staffing/PM 정책 변경 후 최초 영향 작업 시간분포): not found. 유료 표준 전문 전체를 확인하지 않았으므로 조항 번호나 공식의 확정적 인용을 피한다.

### 1.2 이벤트 계약과 의사결정 당시 정보

다음은 위 IEC 구분과 EAM 제품 문서를 참조한 TAKT 제안 정의이다.

| 기호 | 관측 단위 | 결정 당시 이용 가능 정보 | 이후 기록할 실제 결과 |
|---|---|---|---|
| t_d | timestamp, 정책 결정 | 현재 정책·변경안·요청시각 | 승인/반려 사유 |
| t_a | timestamp, 정책 버전 | 승인 여부, 시행 예정, 교대 | 실제 활성 |
| t_f | forecast 실행 | 마지막 성공 버전, 다음 배치 | forecast 갱신 |
| t_g | WO 또는 계획 회차 | 생성 규칙, 이미 존재하는 WO | 실제 생성/실패 |
| t_p | WO 상태 전이 | 승인·릴리스·예약 상태·변경 가능 속성 | 재계획/취소 |
| r_j | 작업 요청 | 현재 요청 또는 미래 요청 분포 | 실제 미래 고장/요청 |
| s_j | 작업 실착수 | 예정착수, 자격, 준비·교대 | 실착수 |
| e_j | 작업 기술 종료 | 예상 경과시간과 인시 | 기술적 완료 |
| u_j | 설비 생산 복귀 | 복구/검증 요구조건 | 실제 생산복귀 |
| H | 추적기간 [h/day] | 사전에 지정된 관측창 | 미발현·미완료·자료 중단 |

일차 분석 단위는 결정×초기 상태×자원풀×정책 버전 쌍×시드. 하위 관측 단위는 작업지시/단계, 작업자×교대, 설비×상태구간이다. 물리시간으로 정규화하고 원래 timestamp, tick, 타임존과 기록시각을 보존한다. 결정 후 실제 부품 도착, 실제 작업 종료, 미래 고장 정답은 평가용이지 예측 입력이 아니다. 근거: https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders ; https://docs.oracle.com/html/F92852_02/how-you-generate-maintenance-work-orders-based-on-a-forecast.html ; https://www.electropedia.org/iev/iev.nsf/display?openform&ievref=192-07-13

프로젝트 측정량:

$$
T_{\rm act}=t_a-t_d,\quad W_j=s_j-r_j,\quad R_j=u_j-s_j .
$$

단위 h. 정책 활성 지연, 요청 후 착수, 착수 후 생산 복귀는 서로 다르다. 기술 작업시간과 실제 설비 정지시간 및 노동 인시도 구분한다.

기준 팔 0과 변경 팔 1의 실행 이벤트 집합 $E^a(t)$를 정의한다. 안정적인 작업 회차 ID, 실제 시작/실행 여부, 물리 효과에 관련되는 자원 구성이 이벤트의 내용이다. 작업자 이름만 바뀌고 역량·실행·작업량이 같다면 assignment-only로 별도 계측한다.

$$
T_{\rm first}=\inf\{t-t_d:t\ge t_d,\ E^0(t)\ne E^1(t)\}.
$$

생성/예약 차이는 보조 지표이며 첫 실행 영향과 구별한다. 기준 팔에서만 수행되는 작업은 기준 실행 시점에 처음 차이가 발생할 수 있다. 실제 단일 공장 이력에는 반사실 팔이 없으므로 활성 후 최초 적용 작업은 대리 지표일 뿐이다. 기존 F106의 반사실 정의를 현장 이벤트 수준으로 확장한 것이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md

## 2. (b) 실무 방법 — backlog, 배정, 예약, 정책 활성

### 2.1 기술별 인시와 준비된 backlog

SMRP Best Practices 5판 5.4.8 Planned Backlog 및 5.4.9 Ready Backlog는 업무량을 주간 노동 용량으로 나눈 주수 지표를 사용한다. 계획했지만 작업창·자재 등이 준비되지 않은 업무와 즉시 실행 가능한 업무를 구분한다. SMRP Exchange에서 Michael Raible(2026-01-08)는 7판 용어 개정의 해석을 설명한다. 이는 공식 7판 전문 확인을 대신하지 않는다. https://tegnum.edu.pe/wp-content/uploads/2023/09/Standard-SMRP-Best-Practices-Metrics-5ta-Edition-1.pdf ; https://smrp.org/Learning-Resources/SMRP-Library/Best-Practices-Metrics-Guidelines/ ; https://exchange.smrp.org/discussion/planned-backlog-vs-total-backlog-terminology-in-best-practices

기호를 통일한 산식:

$$
B_{\rm planned}=(W_{\rm notready}+W_{\rm ready})/C_{\rm crew},
\qquad B_{\rm ready}=W_{\rm ready}/C_{\rm net}.
$$

$W$: 추정 정비 인시(person-hour), $C$: 해당 backlog에 배정할 수 있는 주간 노동량(person-hour/week), $B$: week. 지표별 가용시간 차감 규칙을 명시한다. 0 용량에서는 비율이 미정의이다. 이 값은 처리 부하를 나타내고 개별 작업의 착수시간 분포나 정책 응답시간이 아니다.

Dynamics 365는 forecast 노동량에서 이미 등록한 시간을 차감해 남은 작업시간을 산정한다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders

$$
w_j^{\rm remain}=w_j^{\rm forecast}-w_j^{\rm posted}.
$$

단위 person-hour 또는 제품의 시간 정의. 차이가 음수면 추정치 오류로 기록하고 실제 실행용 잔여량은 별도로 업데이트한다. 인시는 여러 작업자의 노동을 합친 것이므로 경과시간과 동일하지 않다.

IBM Maximo는 작업조 가용 비율과 일자별 가용시간 변경을 지원한다. 휴가, 질병, 초과근무 등의 달력 변경을 반영할 수 있다. https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=crews-crew-availability

TAKT 제안:

$$
C_{g,k}^{\rm residual}=\sum_w h_{w,k}x_{w,g,k},\quad
\sum_g x_{w,g,k}\le1,\quad x_{w,g,k}=0\text{ if }w\notin Q_g.
$$

$h_{w,k}$는 k구간에서 기존 확정 작업·부재·휴게 등을 차감한 작업자 w의 가용시간(h), $x$는 기술 g에 할당 가능한 비율, $Q_g$는 자격자 집합, $C$는 인시. 여러 기술의 자격을 가진 사람을 각 기술 풀에서 전량 중복 집계하지 않는다. 분수 배분은 부하 근사에만 사용하고 비선점 실제 업무는 공동 가용시간창으로 배정한다. 기존 확정 작업을 용량에서 빼고 그 노동량을 잔여 backlog에도 다시 더하는 오류를 금지한다.

### 2.2 우선순위와 적격성은 별개

Microsoft Dynamics 365 Schedule work orders(2025-01-29)는 scheduled start, criticality, service level 및 기술/인증 등에 근거한 배정을 지원한다. 문서 예시를 기호로 정리하면

$$
P_j=-a d_j+b c_j+q/l_j .
$$

$d_j$: 예정 시작일까지 일수, $a$: 일당 점수 페널티, $c_j$: criticality, $b$: 해당 가중치, $l_j$: 양의 service level 값, $q$: 해당 가중치. $P_j$는 순위 점수. 예시 $a=10,b=2,q=5$에서 (d,c,l)이 (1,2,20), (2,2,20), (2,3,5)이면 -5.75, -15.75, -13; q=100이면 -1, -11, 6. 제품이 제시한 설정 예이지 공장의 최적 가중치 실증값이 아니다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders

AMS의 원인/설비 ranking과 작업 배정 priority는 별도로 저장한다. 높은 순위는 기술 자격·부품·안전 조건을 우회할 권한이 아니다. 이미 필요한 정비가 진행 중이면 증원으로 앞당길 작업이 없을 수 있다. 다른 설비의 인력을 재배치하면 기존 작업의 지연도 전체 정지에 산입한다.

### 2.3 예정 작업과 확정 예약

Dynamics 365는 예약을 고려한 유한용량 스케줄링과 예약을 무시할 수 있는 설정을 구분한다. 예약 무시는 중복 배정 가능성을 만든다. 예정시각이 7일 이후인 작업을 다시 계획하여 가까운 5–6일 일정을 유지하는 필터 예시도 있다. 산업 공통 freeze horizon의 실측값이 아니다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders

Capacity/Reserved/Remainder를 작업자, 작업자 그룹, 공구, 설비 단위로 조회하는 제품 기능: https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/calculate-capacity-load-on-scheduled-work-orders

제안 예약 제약:

$$
I_{j,w}=[s_j,s_j+p_j),\quad I_{j,w}\subseteq K_w,\quad I_{j,w}\cap R_w=\varnothing .
$$

$p_j$는 작업 경과시간 [h], $K_w$는 근무 가능구간, $R_w$는 다른 확정 작업의 예약구간. 다중 인력·공구를 쓰는 경우 모든 요구 자원이 같은 시각에 가용해야 한다. 자격·부품·접근·안전도 확인한다. 본 합성 실험은 비선점이지만 실제 교대 중 인계와 긴급 선점은 별도 정책으로 설정한다.

모든 approved WO가 영구 동결이라는 현장 표준: not found. 작업 상태별 수정 허용 여부가 중요하다. 승인·릴리스·예약·작업 중·검증·완료·취소를 구분하며 허가된 긴급 override의 손실을 계측한다. 이미 승인된 소모품 작업을 무단 취소하거나 중복 생성해서 가짜 효과를 만들지 않는다.

### 2.4 PM 주기: 계획 기준, 생성, 실제 실행

IBM Maximo는 시간기반/사용량기반 및 fixed/floating 주기 계산을 지원한다. 고정은 이전 목표 시작일, 유동은 이전 완료일을 기준으로 한다. 유동에서는 이전 WO가 완료되지 않으면 다음 생성에 제약이 생긴다. https://www.ibm.com/docs/en/mam/7.6.1?topic=application-preventive-maintenance-frequency-schedules

$$
d_{n+1}^{\rm fixed}=d_n+\tau,\quad d_{n+1}^{\rm floating}=e_n+\tau.
$$

$d_n$: 이전 목표 시작일; $e_n$: 완료일; $\tau$: 주기 [day 또는 h]. lead time, 계절/예외, 기존 WO의 갱신 여부는 별도 규칙. 마스터 PM 전파·override도 명시한다. https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-defining-frequency-meter-based-preventive-maintenance

시간/사용량 중 먼저 도달하는 단순 복합 트리거:

$$
d_{\rm meter}=\inf\{t:M(t)-M_{\rm ref}\ge m\},
\quad d_{\rm next}=\min(d_{\rm calendar},d_{\rm meter}).
$$

$M$: 누적 사용량(wafer/cycle/operating-hour 등), $M_{\rm ref}$: 기준 누적값, $m$: 같은 단위의 임계값. 미래 사용량은 사전 예측 또는 시뮬레이션 입력이며 실제 미래 값이 아니다. https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=alerts-preventive-maintenance-next-due-dates

SAP PM call horizon은 주기 내 어느 시점에서 call object를 생성할지 정한다. 단순 시간기반 기준일 $d_0$, 주기 $\tau$, 비율 $h_c\in[0,1]$:

$$
d_{\rm due}=d_0+\tau,\quad d_{\rm call}=d_0+h_c\tau,\quad L_{\rm call}=(1-h_c)\tau.
$$

공식 예시 250일 주기에서 0/80/100%는 0/200/250일 후의 호출에 해당한다. 다중 카운터 계획에는 별도 buffer 규칙이 있으므로 동일 식을 적용하지 않는다. https://help.sap.com/doc/saphelp_nw70/7.0.12/ja-JP/3c/abb377413911d1893d0000e8323c4f/content.htm?no_cache=true

Oracle Fusion Cloud Maintenance 26B는 forecast horizon과 work order generation horizon을 구분한다. 기본값 30일 및 7일, 장기 forecast 90일과 생성범위 14/21/30일 예시를 제공한다. 사용량 기반 예측 예정일은 갱신될 수 있으나 이미 생성된 WO의 due date는 계속 자동으로 바뀌지 않아 스케줄에서 수정해야 한다고 설명한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faims/guidelines-to-set-up-maintenance-plant-parameters.html

Oracle 공식 생성 절차는 계획 검증 후 일간 또는 주간 예약 작업을 권고한다. 수동 생성 설정, draft, 자산 설정 비활성, 유효하지 않은 작업정의 등으로 자동 생성이 제한될 수 있다. https://docs.oracle.com/html/F92852_02/how-you-generate-maintenance-work-orders-based-on-a-forecast.html

제안 생성 상태기계:

$$
t_g=\min\{b\in B:b\ge t_a,\ A_{\rm gen}(b)=1,\ d_{\rm due}\le b+L_g,\ b\ge d_{\rm call}\}.
$$

$B$: 성공한 배치 시각 집합, $A_{\rm gen}$: 유효 정책·중복 방지 등 적격 조건, $L_g$: 생성 범위, $d_{\rm call}$: 호출 시각. SAP의 call과 Oracle의 horizon은 제품별 의미가 달라 실제 해당 기능만 활성화한다. 생성이 착수라는 뜻은 아니다.

고정 간격 b의 배치가 매번 성공하고 규칙 준비 시각이 배치에 대해 독립 균일할 때 잔여 대기는 $0\le R<b,\ E[R]=b/2$이다. 이는 균일 잔여구간에서 유도한 수학적 결과이지 실측값이 아니다. 일간/주간 실행 권고를 12h/84h의 실제 반응시간으로 대입하지 않는다. 실패·재시도·수동 실행·forecast 지연을 이벤트로 기록한다.

### 2.5 검열·활성·영구 미적용

| 결과 코드(프로젝트 제안) | 의미 | 평가 |
|---|---|---|
| NO_LEVER | 조절 가능한 레버 없음 | 적격성 실패, 전체 AMS 분모 유지 |
| NOT_APPROVED/CANCELLED | 승인 안 됨, 시행 철회 | 종결 또는 경쟁 사건 |
| PENDING_ACTIVATION | 활성·배치 대기 | 추적 종료 시 미관측, 사유 기록 |
| LOCKED_EXISTING_WO | 기존 WO 수정 불가 | 해당 작업에 영향 없음; 다음 회차 별도 추적 |
| NO_READY_JOB | 인력은 늘었으나 적격 작업 없음 | H 내 실행차이 없음 |
| BLOCKED_SKILL/PART/ACCESS | 기술·부품·접근 제한 | 차단 상태 및 지속시간 |
| ASSIGNMENT_ONLY | 실제 효과 없는 배정 변경 | 물리 실행 변화와 분리 |
| AFFECTED_EXECUTION | 실착수 또는 실행 구성 차이 | 최초 영향 사건 |
| RESTORED/SELF_ENDED | 자연 종료 또는 복구 | 기준과 차이 없으면 정책 공으로 계산 금지 |

구분 근거: https://www.electropedia.org/iev/iev.nsf/display?openform&ievref=192-07-12 ; https://www.electropedia.org/iev/iev.nsf/display?openform&ievref=192-07-13 ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders ; https://docs.oracle.com/html/F92852_02/how-you-generate-maintenance-work-orders-based-on-a-forecast.html

결정 i의 최초 영향을 $T_i$, 관측 종료 시간을 $H_i$라 하면 $Y_i=\min(T_i,H_i)$, 사건 여부 $\delta_i=\mathbf1(T_i<H_i)$로 저장한다. 반열린 [0,H) 창을 선택한다. 영구 취소와 관측 종료는 구별한다. H까지 완전히 추적한 n개 적격 결정에서는

$$
p_H=n^{-1}\sum_i\mathbf1(T_i<H).
$$

활성된 결정만의 조건부 비율은 전체 적격 결정 비율을 대체하지 않는다. n=0은 미정의. 중도 자료 손실을 삭제해 분모를 부풀리지 않는다. 상세 검열·경쟁위험 추정은 기존 F106 방법을 사용한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md

## 3. (c) 현장 수치·단위·전이 조건

| 자료(기관/연도) | 확인 숫자·단위·분모 | 근거 수준/조건 | URL |
|---|---|---|---|
| SMRP Best Practices 5판(2017까지 개정) | Ready backlog 목표 2–4주, 예 845인시/233.3인시·주⁻¹=3.62주 | 협회 가이드 및 계산 예시. 7판 동일 수치 not found. 개별 작업 대기 아님 | https://tegnum.edu.pe/wp-content/uploads/2023/09/Standard-SMRP-Best-Practices-Metrics-5ta-Edition-1.pdf |
| IBM Maximo Manage(온라인 문서) | 가용계수 0.80 예시 | 작업조 시간 중 배정 가능한 비율 설정 예. 실제 산업 평균 아님 | https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=crews-crew-availability |
| Microsoft Dynamics 365(2025-01-29) | 7일 이후 작업의 재계획 필터 예; 가까운 5–6일 일정 보호 | 설정 예, 실제 팹 동결기간 분포 아님 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders |
| Oracle Fusion Cloud 26B(2026) | forecast 30일, WO horizon 7일 기본; 90일 forecast, 14/21/30일 horizon 예 | 제품 설정, 생성·실착수 구별 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faims/guidelines-to-set-up-maintenance-plant-parameters.html |
| Oracle Using Maintenance | 일간/주간 WO 생성 예약 권고 | 배치 cadence, SLA 아님 | https://docs.oracle.com/html/F92852_02/how-you-generate-maintenance-work-orders-based-on-a-forecast.html |
| SAP Library PM | 250일 주기에서 call 0/80/100%=0/200/250일 | 호출 산식의 예, 작업 시작/복구와 다름 | https://help.sap.com/doc/saphelp_nw70/7.0.12/ja-JP/3c/abb377413911d1893d0000e8323c4f/content.htm?no_cache=true |
| Thermo Fisher Scientific, Semiconductor Equipment Service and Support(게시연도 not found) | Warranty 48h, Perform 4–72h, Accelerate/Advance 4–48h, Transform/Thrive 4h on-site response | 전자현미경 서비스 패키지 공시값. 계약·지역·지원시간에 의존, 실측 도착/복구 분포 아님 | https://www.thermofisher.com/us/en/home/electron-microscopy/services/semiconductor-equipment-service-support.html ; 열람 리다이렉트 https://www.thermofisher.com/my/en/home/electron-microscopy/services/semiconductor-equipment-service-support.html |
| Thermo Fisher 북미 서비스 안내(일본어 사이트 경유) | Warranty/Vital 48h, Elevate 24h, Optimize 4h; 일부 강화 패키지 uptime 보장 90%,93% | 서비스 수준 차이; uptime의 정확한 분모·예외 not found | https://www.thermofisher.com/jp/ja/home/electron-microscopy/services/semiconductor-services.html |
| EPRI 1007604(2003), appendix A | 7개 발전소 Days Overdue-Backlog 15/11/10/9/8/7/10일 | 실제 사업장 집계에서 계산된 KPI, 일부 분자 정의가 다름 | https://restservice.epri.com/publicdownload/000000000001007604/0/Product |
| EPRI 1000320(2000), table 6-1 | 온라인 backlog 14/8/4/2주 | 지침의 수준별 예시, 4개 발전소 실측 아님 | https://restservice.epri.com/publicdownload/000000000001000320/0/Product |

### 3.1 실제 산업 지표의 분모 문제

Electric Power Research Institute, W. E. Johnson(project manager), Metrics for Assessing Maintenance Effectiveness, final report 1007604, February 2003, sections 4.5 및 appendix A. 이 보고서의 Days Overdue-Backlog는 정비공 25%가 지연 작업을 처리한다는 가정 하에 다음처럼 계산한다.

$$
B_{\rm overdue,days}=\frac{N_{>30}}{0.25R_{\rm WO}}\times7.
$$

$N_{>30}$: 30일 초과 overdue 작업지시 [WO], $R_{\rm WO}$: 평균 주간 완료 [WO/week], 0.25: 해당 지표의 전담 비율 가정, 7: day/week. 문서 예시 121건/192건·주⁻¹이면 17.6일. Appendix A의 일부 발전소는 자료 부족으로 90일 초과 overdue를 대신 사용한다. 7–15일을 동질적인 실제 팹 응답시간 범위로 전이할 수 없는 이유다. https://restservice.epri.com/publicdownload/000000000001007604/0/Product

TAKT에서는 backlog age histogram, 기술별 workload(person-hour), 완료율(WO/shift)을 각각 저장하고 실제 초기 상태를 재구성한다. 단순 지표의 목표 달성을 개별 고장 복구 개선으로 해석하지 않는다.

### 3.2 벤더 서비스 시간은 외주 계약 목표

Thermo Fisher 공개 안내의 시간 수치는 계약별 현장지원의 조건 차이를 보여준다. 표본별 실제 도착·복구 시간, p50/p90, 전체 계약 시간 분모·제외조건, 실측 달성률은 not found. https://www.thermofisher.com/us/en/home/electron-microscopy/services/semiconductor-equipment-service-support.html

계약상 지원시간 단위가 확인됐을 때 사용할 제안식:

$$
C_{\rm covered}(t)=\int_{t_{\rm request}}^t\mathbf1(\text{covered at }u)\,du,\quad
t_{\rm target}=\inf\{t:C_{\rm covered}(t)\ge L\}.
$$

$L$은 계약 목표 [covered hour 또는 계약이 정의한 hour], $C$는 지원시간 누적. 실제 elapsed hour 계약이라면 indicator=1. 도착·복구·위반율은 별도 기록한다. 외주 호출 시계와 내부 staffing 정책 시계를 혼동하지 않는다. SLA 수치로 지수분포 평균이나 확정 도착을 대체할 근거: not found.

### 3.3 산업 사례와 자료 품질

Anna Conte, Coline Bolland, Lynn Phan, Michael Brundage, Thurston Sexton (2021), The Impact of Data Quality on Maintenance Work Order Analysis: A Case Study in Historical HVAC Maintenance Work Orders, 6th European Conference of the Prognostics and Health Management Society, Turin. NIST 공식 초록에서 실제 HVAC 이력의 완료 날짜 품질 문제 및 비무작위 오류가 KPI를 왜곡할 수 있음을 다루며 합성 기준을 사용한 분석을 설명한다. 논문 전체 표 수치의 직접 검증은 하지 않았다. WO 완료일이 설비 실제 복구와 일치하는지 확인해야 할 이유다. https://www.nist.gov/publications/impact-data-quality-maintenance-work-order-analysis-case-study-historical-hvac

NIST Nestor의 공개 Manufacturing Maintenance Case Study는 3,438개 익명 WO와 설비·접수 날짜·정비 담당자·작업 설명을 활용한다. 담당자 정보만으로 전체 가용 roster와 정책 변경 효과를 식별할 수 없다. 원본 파일 접근·데이터 라이선스는 not found. https://nestor.readthedocs.io/en/latest/notebooks/sme_case_study.html

Mohamed Chihaoui(2026-11-26), IBM Community, Maximo for a solar cell and module factory, one full example은 태양전지 예시 공장을 제품에서 구성하는 데모이다. 장비·정비·예비품 등의 연결을 참고할 수 있으나 실제 공장 효과를 독립 검증한 비교가 아니므로 계수 보정에 사용하지 않는다. https://community.ibm.com/community/user/blogs/mohamed-chihaoui/2026/11/26/maximo-for-a-solar-cell-and-module-factory

### 3.4 전이 계약

| 전이 대상 | 조건 | 금지할 일반화 |
|---|---|---|
| backlog weeks | 같은 ready 정의, 인시 분모, 차감 규칙 | 개별 착수시간으로 직접 변환 |
| PM 호출 | 같은 주기 단위, 기준일, meter, 기존 WO 처리 | 달력/사용량 혼용 |
| 배치 cadence | 실제 실행 달력, 실패·재시도·수동 실행 확인 | 제품 기본값을 팹 실측으로 간주 |
| 일정 동결 | 승인/예약 상태와 override 규칙 확인 | 승인 작업의 일률적인 동결/취소 |
| 서비스 시간 | 같은 장비·계약·지역·지원시간 | 외주 지원을 내부 증원 효과로 전용 |
| 물리 반응시간 | 동일 기술 풀·초기부하·장비·정비 형태, 독립검증 | 전 공정 공통 p50/p90이나 고정 계수 |

근거: 3절 자료 및 IBM/Microsoft/Oracle/SAP 공식 문서. 이 표는 적용 판정 제안이다. 개별 공정의 인원 변경→첫 영향을 받은 작업의 실측 범위, PM 변경→고장위험 감소 지연, 산업 표준 허용오차, 실제 작업시간 분포는 not found.

## 4. (d) 공개 검증 데이터 및 이용 조건

| 자료·발행자 | 확인된 범위 | 접근/이용 조건 및 제한 | 검증 용도 |
|---|---|---|---|
| NIST Nestor Manufacturing Maintenance Case Study | 3,438 익명 WO, 기계·접수일·담당자·작업 설명 및 분석 코드. https://nestor.readthedocs.io/en/latest/notebooks/sme_case_study.html | 공개 notebook, 참조 CSV인 MWOs_anon.csv의 원본 후보 경로 조회 404(https://api.github.com/repos/usnistgov/nestor/contents/data/sme_data). 전체 원자료 이용·재배포 조건 not found | 날짜와 담당자 연결, 작업량 집계 구조. 전체 교대/정책/실착수·복구 미확인 |
| NIST Nestor excavator dataset; M. Hodkiewicz, M. Ho (2016), Cleaning historical maintenance work order data for reliability analysis, Journal of Quality in Maintenance Engineering 22(2),146–163 | load_excavators: 날짜, 설비, 설명, 정비 분류, 비용 등. https://pages.nist.gov/nestor/nestor/datasets/ | 도구 카탈로그 공개 https://catalog.data.gov/dataset/nestor-a-toolkit-for-quantifying-tacit-maintenance-knowledge-for-investigatory-analysis-in ; 데이터별 재배포 조건/roster not found | 발생·분류·자료 정제 검증, staffing 효과 불충분 |
| NYC Parks AMPS Work Orders + Labor + Transactions(기존 F106) | WO·노동·거래 이력. https://catalog.data.gov/dataset/asset-management-parks-system-amps-work-orders ; https://catalog.data.gov/dataset/asset-management-parks-system-amps-labor ; https://data.cityofnewyork.us/City-Government/Asset-Management-Parks-System-AMPS-Transactions/gcys-vvnq | NYC Open Data Terms https://data.cityofnewyork.us/stories/s/Terms-of-Use/k9k7-3cje/ ; 필드 결합은 기존 보고서 참조. 투입과 전체 가용 인력 차이 | 노동량·작업 흐름 부분 검증. 정책/교대가 연결된 팹 아님 |
| U.S. FTA National Transit Database 2025 Employees, Breakdowns | 직원 인원·근무시간 및 차량 고장 집계. https://www.transit.dot.gov/ntd/data-product/2025-employees ; https://www.transit.dot.gov/ntd/data-product/2025-breakdowns ; https://www.transit.dot.gov/ntd/national-transit-database-ntd-glossary | 공개 카탈로그; 개별 파일·약관 이번에 미검증. 연간 집계, 작업별 join 불가 | 집계 구조 참고만 |
| Boudewijn F. van Dongen(2014), BPI Challenge 2014, Rabobank ICT, 4TU Research Data | 실제 익명 ITIL 변경·incident·activity logs. https://ais.win.tue.nl/bpi/2014/challenge.html ; https://doi.org/10.4121/uuid:d5ccb355-ca67-480f-8739-289b9b593aaf ; https://doi.org/10.4121/uuid:86977bac-f874-49cf-8337-80f26bf5d2ef | 과제 페이지에서 파일 참조 확인; DOI 열기 실패, 개별 라이선스 not found. IT 분야 | 변경 이력과 후속 사건의 replay 구조 참고, 물리 정비 검증 불가 |
| Jvachier(2026), industrial-maintenance-synthetic, Hugging Face | 계획/실착수/종료·노동량·상태와 합성 오류. https://huggingface.co/datasets/Jvachier/industrial-maintenance-synthetic | 검색 페이지 Apache-2.0 표기; 원본 파일·생성기 독립 검증 안 함 | ETL 테스트만; 산업 실측 아님 |

Cincinnati 차량 정비 자료 후보의 공식 API 및 메타데이터는 열기 실패했다(https://data.cincinnati-oh.gov/resource/2a8x-bxjm.json ; https://data.cincinnati-oh.gov/api/views/2a8x-bxjm). 실제 WO 필드·노동 기록·라이선스 not found. 2차 목록 설명을 검증된 데이터로 채택하지 않았다.

**공개된 실측 반도체 공장 WO+전체 가용 roster/자격+정책 변경 및 활성+부품/예약+설비 상태 결합자료: not found.** 실제 작업에 투입된 정비공의 기록이 해당 시점에 근무 가능했던 모든 작업자를 나타내지는 않는다. 완료 WO만 받으면 미완료 작업과 검열을 잃을 수 있다. 공개 원자료 다운로드·통계분석은 하지 않았고 라이선스 미확인 자료를 복제하지 않았다.

### 4.1 직접 수집할 장부

| 장부 | 최소 필드 | 기능 |
|---|---|---|
| policy_versions | policy_id, old/new value, scope, approved_at, effective_at, revision, cancel_reason | 활성/철회 |
| roster_events | worker_id, skill/cert_version, shift_start/end, planned/actual_availability, absence, overtime | 실제 미투입 인력도 포함 |
| work_order_events | stable_job_id, asset_id, plan_id, requested_at, planned_start, state, recorded_at, revision, reason | 생성, 승인, 취소, 미완료 |
| assignment_events | job_id, worker_id, assigned_at, execution_start/end, booked_hours, interruption, reservation_id | 배정/실제 노동 |
| asset_state_events | asset_id, timestamp, old/new state, planned/unplanned, restoration, production_required | 실제 정지 및 복귀 |
| constraint/scheduler_runs | part/tool/access/skill ready, window, planned/run times, input version, success/error | 생성 미적용과 자원 대기 |

근거: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=crews-crew-availability ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders ; https://docs.oracle.com/html/F92852_02/how-you-generate-maintenance-work-orders-based-on-a-forecast.html ; https://www.nist.gov/publications/impact-data-quality-maintenance-work-order-analysis-case-study-historical-hvac

스키마는 본 연구 제안이다. valid time과 transaction time을 별도 저장해 결정 당시 존재한 기록만 재구성한다. 나중에 정정한 실착수를 과거 예정착수에 덮어쓰지 않는다. 누락·시간 역전·중복·예약 중첩·불가능 인시의 수와 분모를 공개한다. 정비공은 일관된 익명 ID를 사용하고 불필요한 개인 식별 정보는 수집하지 않는다. 전체 roster가 없으면 관측되지 않은 가용시간을 0으로 가정하지 않는다.

## 5. (e) 재현 가능한 비교: 현장 실행 제약을 시험

### 5.1 기준, 추정기, 성과

A0: 현재 활성 정책. A1: 같은 스냅샷에서 staffing 또는 PM 주기 하나만 변경. 외생 작업 요청, 고장 입력, 잠긴 작업을 일치시킨다. 정비 정책에 따라 고장 위험·생산이 변하는 내생 효과는 실제 full simulation에서 계산한다.

추정기 M0: 승인 즉시 첫 영향이 발생한다는 고정 0 지연. M1: 활성된 headcount만 고려하며 자격·예약·부품 대기를 생략. M2: 실제 자원/준비/잠금/배치/활성 조건을 사용하는 소형 스케줄러. M0/M1은 비교용 단순화이지 운영 권고가 아니다.

설비 m이 정비 관련 비가동이면 $z_m^a(t)=1$, 아니면 0. 정의는 두 팔에서 동일하다.

$$
D^a(H)=\sum_m\int_{t_d}^{t_d+H}z_m^a(t)dt,\quad
\Delta D(H)=D^0(H)-D^1(H).
$$

단위 equipment-hour, 양의 차이는 절감. 같은 설비의 중첩 WO는 비가동 구간 합집합으로 한 번만 집계한다. planned/unplanned 정지 및 생산 요구 구간의 지표를 별도 기록한다. H 종료시의 미완료 WO, 남은 노동, 향후 PM due를 저장하여 단순 연기를 편익으로 오인하지 않는다. 표준의 측정틀: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://knowledge.bsigroup.com/products/maintenance-maintenance-key-performance-indicators-2

쌍 i의 예측 오차 정의:

$$
e_i=\widehat{\Delta D_i}-\Delta D_i^{\rm full},\qquad
{\rm MAE}_D=n^{-1}\sum_i|e_i|,\quad {\rm bias}_D=n^{-1}\sum_i e_i.
$$

단위 equipment-hour. 최초 영향은 H 내 발생 여부 확률의 보정, 완전 관측창의 제한시간 오차, 관측 사건 시간 오차로 평가한다. 중도 자료손실은 기존 F106의 검열 처리 사용. 실제 시드 및 설비 반복 관측의 군집을 고려한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md

### 5.2 개발 사례 A: 확정 PM과 같은 자격의 증원

가상 입력(실측 아님), 단위 h, H=12. 기존 기계 정비공 1명은 PM P를 [0,3)에 실행한다. 추가 기계 정비공은 변경 팔에서만 t=2 가용. J는 t=1 고장·즉시 준비·2h 작업, Q는 t=3 고장·즉시 준비·1h 작업. 각 작업은 다른 설비에 속하며 CM은 고장부터 복구까지 비가동, PM은 수행기간만 비가동. 한 명이 한 작업을 비선점 수행하고 종료 즉시 복구. 이동 없음, 동시 배정은 기존 작업자 우선 및 입력 순서.

| 작업 | 기준 시작–종료 h | 변경 시작–종료 h | 정지 기준/변경 equipment-h |
|---|---|---|---|
| P | 0–3 | 0–3 | 3/3 |
| J | 3–5 | 2–4 | 4/3 |
| Q | 5–6 | 3–4 | 3/1 |
| 합 | | | 10/7 |

첫 영향 2h, 정지 절감 3 equipment-h. 승인 즉시라는 M0 예측 0h는 틀린다.

### 5.3 holdout 설계 B: 전기 자격 및 부품 대기

A에서 정의한 규칙을 B에 수정 없이 적용한다. 기대값을 공개하므로 실제 블라인드 검증은 아니다. 후속 평가자는 새 사건/시드 ID를 봉인해야 한다.

기존 기계 정비공 P=[0,4), 기존 전기 정비공은 t=8부터 가용. J는 기계 고장 t=1, 준비 t=3, 2h 작업. E는 전기 고장 t=2, 부품 준비 t=5, 2h 작업. 추가 정비공은 전기 자격으로 t=2부터 가용. J에 투입할 수 없다. 그 밖의 조건은 A와 같다.

| 작업 | 기준 시작–종료 h | 변경 시작–종료 h | H=12 정지 기준/변경 equipment-h |
|---|---|---|---|
| P | 0–4 | 0–4 | 4/4 |
| J | 4–6 | 4–6 | 5/5 |
| E | 8–10 | 5–7 | 8/5 |
| 합 | | | 17/14 |

최초 영향 5h(활성 2h와 다름). H=4에서 미관측/검열, 정지 9/9. H=6에서 첫 영향이 이미 있으나 E의 변경 팔 복구는 아직이므로 정지 13/13. H=12에서는 3 equipment-h 절감. 짧은 H 내 절감 0은 영구 무효의 증거가 아니다. t=2에 영향을 기록하거나 자격/부품 조건을 무시하면 오류이다.

### 5.4 PM 사례 C: 생성 시각 동일, 실행만 변경

가상의 단순 시간기반 PM. 기준일 0, 주기 8→6h, 변경 활성 1h. call horizon 50%, 2h마다 성공하는 생성 배치, 기존 WO 미생성, 예정일 이전 착수 금지. 동일 작업자에 다른 설비의 확정 PM [5,7)h. 새 PM 1h, H=12, 고장 없음. SAP 호출과 배치를 결합한 합성 테스트이지 특정 벤더 기본 동작을 복제한 것이 아니다.

| 지표 | 기준 | 변경 |
|---|---|---|
| call | 4h | 3h |
| 실제 WO 생성 | 4h | 4h |
| due | 8h | 6h |
| 시작–종료 | 8–9h | 7–8h |
| 누적정지(기존 PM 포함) | 3 equipment-h | 3 equipment-h |

첫 영향 7h, 정지 절감 0. 주기 단축이 실제 일정은 앞당겨도 그 자체로 정지 감소를 보장하지 않는다. 고장 모형이 없어 신뢰성 편익을 판단할 수 없다. 이미 생성된 수정 불가 WO에 대해서는 변경 전과 동일 실행을 유지하는 추가 음성 시험을 둔다.

### 5.5 실제 실행한 합성 검증 코드

외부 라이브러리 없는 JavaScript 참조 모형. 정수 h, 같은 기술·준비 조건·확정 작업, 반열린 H 사용. TAKT 제품 실행이나 실제 산업 실측이 아니다. 보고서 작성 과정에서 아래 핵심 기대값을 실행 및 assert로 확인했다.

~~~javascript
function staffing(c,a,H){
 const A=c==="A",jobs=A?[["J","M",1,1,2],["Q","M",3,3,1]]:[["J","M",1,3,2],["E","E",2,5,2]],p=A?3:4;
 const workers=[["M",p]]; if(!A)workers.push(["E",8]); if(a)workers.push([A?"M":"E",2]);
 const starts={P:[0,p]},pending=new Set(jobs.map(j=>j[0]));
 for(let t=0;t<24;t++)for(const w of workers){if(w[1]>t)continue;const j=jobs.find(j=>pending.has(j[0])&&j[1]===w[0]&&j[3]<=t);if(j){starts[j[0]]=[t,t+j[4]];w[1]=t+j[4];pending.delete(j[0]);}}
 if(pending.size)throw Error("unfinished");
 const ov=(s,e)=>Math.max(0,Math.min(H,e)-Math.max(0,s));
 return {starts,D:ov(0,p)+jobs.reduce((v,j)=>v+ov(j[2],starts[j[0]][1]),0)};
}

function compare(c,H){
 const b=staffing(c,false,H),a=staffing(c,true,H);
 const times=Object.keys(b.starts).filter(j=>b.starts[j][0]!==a.starts[j][0]).map(j=>Math.min(b.starts[j][0],a.starts[j][0]));
 const t=times.length?Math.min(...times):Infinity;
 return [t<H?t:null,t<H,b.D,a.D,b.D-a.D];
}

function pm(a,H){
 const tau=a?6:8,act=a?1:0,call=.5*tau,g=2*Math.ceil(Math.max(act,call)/2),s=Math.max(tau,g,7),e=s+1;
 const ov=(x,y)=>Math.max(0,Math.min(H,y)-Math.max(0,x));
 return [g,s,e,ov(5,7)+ov(s,e)];
}

for(const [c,H] of [['A',12],['B',4],['B',6],['B',12]]) console.log(c,H,compare(c,H));
console.log('PM',pm(false,12),pm(true,12));
~~~

출력 순서: first, observed, D0, D1, saved. PM은 created, start, end, downtime.

| 사례 | H(h) | first(h) | observed | D0 | D1 | saved |
|---|---:|---:|---|---:|---:|---:|
| A | 12 | 2 | true | 10 | 7 | 3 |
| B | 4 | null | false | 9 | 9 | 0 |
| B | 6 | 5 | true | 13 | 13 | 0 |
| B | 12 | 5 | true | 17 | 14 | 3 |

PM 기준 [4,8,9,3], 변경 [4,7,8,3]. 출력은 코드 입력에서 계산한 합성값이다. 이 코드는 각 작업이 다른 설비인 가정이라 정지구간을 단순 합한다. 실제 엔진은 동일 설비 중첩을 합집합 처리해야 한다. 고장 위험·다중 자격·선점·교대 인계의 완전한 구현이 아니다.

### 5.6 독립 평가와 반증

1. 현재 상태에 실제 roster, backlog, 예정/확정 작업, 사용량, 생성 달력과 정책 버전이 있는지 검증한다. 기존 62/81 등의 분모를 바꾸지 않는다.
2. 시간 블록·설비/공정군·자원풀·시드를 보정용과 독립 holdout으로 봉인한다. 동일 사건 및 시드의 관측치가 양쪽에 유출되지 않게 한다. 실제 봉인 ID, 표본수, 판정 허용오차는 not found. 제품 계약에 따라 사전에 정한다.
3. 한 결정에서 하나의 레버만 바꾸고 상태·외생 난수 입력을 일치시킨다. 이미 승인된 작업 처리와 활성/자격/부품 제약을 먼저 검증한다.
4. M0/M1/M2의 first-effect 발생 보정, 관측시간 오차, 누적정지 MAE/편향, 종단 미완료와 비용을 같은 H에서 비교한다. 복수 H는 사전 지정한다. 실제 축약 모형의 처리시간 및 개선율은 not found.
5. 실제 현장에서는 반사실이 없으므로 먼저 현행 정책에서 실행 스케줄 replay 정확도를 검증하고, 이후 실제 활성된 변경 사례를 분석한다. 동시 정책·수요·설비 차이를 통제하지 않은 전후 비교는 인과 검증으로 승격하지 않는다.
6. 물리 회복, 누적정지, 경제조항·수율·생산량을 독립 열로 남긴다. 추정기 정확도 실패와 정책 자체의 경제적 실패를 구분한다.

하드 반증: 활성 전 영향, 무자격 배정, 부품 준비 전 착수, 승인 없는 예약 해제, 미완료 설비의 H 이전 정지 누락, 자가종료 사건을 정책 성과로 기록, 위 합성 기대값 불일치. 하나라도 있으면 해당 구현을 채택하지 않는다. 예측 반증: 독립 holdout에서 M2가 M0/M1보다 사전 지정 오차/보정 기준을 개선하지 못하거나 지속적인 편향을 보이면 수정 또는 기각. 신뢰할 만한 paired full simulation의 정지효과 방향과 반대이면 해당 레버 모형을 기각. 불확실성이 크면 보류한다. 현장 계수를 근거 없이 고정하지 않는다.

근거는 기존 F106의 실험설계와 실제 벤더 제약이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders

## 6. 현장과 학술 모형의 간극 및 AMS 구현 제안

| 단순화 | 현장에 필요한 상태 | 구현 |
|---|---|---|
| 인원 증가=즉시 응답 | 근무 달력, 자격, 기존 업무, 시행 | 기술별 시간가변 용량 |
| WO 생성=착수 | forecast, 배치, 릴리스, 예약 | 이벤트 분리 |
| PM 주기 단축=즉시 PM | fixed/floating, meter, call, 기존 WO | 정책 의미 및 변경 가능성 |
| 원인 순위=실행 가능 | skill, 인증, 부품, 도구, 접근 | eligibility와 ranking 분리 |
| WO close=생산 복귀 | 관리/자원 지연 및 설비 상태 | 인시와 정지 적분 독립 |
| 기록된 작업자=전체 가용 인력 | roster 및 부재 | 투입으로 headcount 역추정 금지 |
| SLA=평균 수리시간 | 계약 조건·지원시간 | 목표와 실측 분리 |
| H 내 효과 없음=영구 무효 | 미활성/검열/철회 | 이유코드 및 복수 사전 지정 H |

출처: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=crews-crew-availability ; https://www.ibm.com/docs/en/mam/7.6.1?topic=application-preventive-maintenance-frequency-schedules ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faims/guidelines-to-set-up-maintenance-plant-parameters.html ; https://www.electropedia.org/iev/iev.nsf/display?openform&ievref=192-07-13 ; https://www.thermofisher.com/us/en/home/electron-microscopy/services/semiconductor-equipment-service-support.html

권고 흐름(제안): AMS 기존 분석의 원인/설비→연결 레버 확인→실제 변경 가능 및 활성조건 확인→현재 정비 상태 스냅샷→기준/변경 축약 스케줄→첫 영향과 누적정지·불확실성 비교→계산예산에 맞춘 full what-if→물리·경제 판정. 고정 top-N을 도입하지 않으며 미적격 후보를 분모에서 숨기지 않는다.

권장 출력 계약:

~~~text
policy_change:
  decision_id, lever_id, before_version, after_version, snapshot_hash
  lever_kind: STAFF_ROSTER | PM_INTERVAL | DIRECT_MAINTENANCE
  scope: asset_id / skill_pool / plan_id
  approval_status, activation_condition, effective_at
  schedule_basis: FIXED | FLOATING | METER | COMPOSITE | NA
  existing_order_rule, freeze_rule, generation_calendar
  eligible, blocker_reasons, evidence_level
prediction:
  first_generation_diff, first_assignment_diff, first_execution_diff
  first_execution_observed, observation_end, censor_reason
  P_execution_by_H, predicted_downtime_saved_by_H
  terminal_remaining_labor, terminal_PM_due, uncertainty
  source_snapshot_hash, model_version, validation_case_ref
verdict:
  actual_first_execution_diff, actual_restoration, full_sim_downtime_delta
  physical_effect, economic_clause, outcome_reason
~~~

필드명은 연구자 제안이며 제품에 구현되어 있다는 주장이 아니다. 기존 79초 계산시간을 실제로 줄이는 정도, 해결률 상승, 각 공정의 정확도는 not found. 목표 설비가 틀린 문제를 이 모형으로 해결할 수 있다고 주장하지 않는다.

## 7. 조사 한계 및 증거 등급

- 확립된 정의: IEC의 관리·물류 지연 구분 및 표준 발행기관의 공개 적용범위. ISO/EN/SEMI 유료 전문 전체 조항을 확인하지 않았다.
- 확인된 벤더 기능: IBM fixed/floating/crew availability, Dynamics lifecycle/finite capacity/skill, SAP call horizon, Oracle forecast 및 WO 생성. 실제 팹의 제품 채택·설정 분포 not found.
- SMRP 5판 목표·예시, EPRI 지침, 벤더 공시 SLA는 실측 정책 효과가 아니다. SMRP 7판 전문 회원 제한. SMRP 및 EPRI PDF를 텍스트 추출로 열람했으나 페이지 스크린샷 요청은 cache miss로 실패했다. SAP Cloud 일부 페이지는 검색 추출만 가능하여 핵심 근거를 열람 가능한 SAP Library에 한정했다.
- EPRI 발전소 집계는 분모 차이, NIST HVAC 연구는 공식 초록, Nestor는 notebook 범위에서 확인했다. 벤더 데모는 실측 효과 자료가 아니다.
- 동일 팹의 전체 timestamped WO+roster+policy+asset state 공개 실측 원자료, 정책 지연 분포·전이 계수: not found. 실제 외부 데이터 다운로드 및 통계 분석, TAKT 실행, 독립 현장 검증을 하지 않았다.
- 연구자 선택: 반열린 H, 비선점, 잠긴 예약 기본 유지, 배정 이름 변화와 물리적 실행 차이 구분, 합성 시험 및 지표 계약. B는 공개 기대값 시험이며 실제 봉인 holdout이 아니다. 현행 제품의 정책 의미를 별도 확인해야 한다.
- not found는 이번 조사에서 확인하지 못했다는 뜻이지 세상에 존재하지 않음을 입증하는 말이 아니다.

## 8. 이 시각이 우리 프로젝트의 설계를 바꾸는 점 → 지원 출처

| 권고 | 출처 URL |
|---|---|
| 승인·활성·실행·생산복귀 및 관리/물류 지연 분리 | https://www.electropedia.org/iev/iev.nsf/display?openform&ievref=192-07-12 ; https://www.electropedia.org/iev/iev.nsf/display?openform&ievref=192-07-13 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| 기술별 순가용 인시·ready/미준비 backlog·예약 저장 | https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=crews-crew-availability ; https://tegnum.edu.pe/wp-content/uploads/2023/09/Standard-SMRP-Best-Practices-Metrics-5ta-Edition-1.pdf ; https://restservice.epri.com/publicdownload/000000000001007604/0/Product |
| 자격·상태·예약 적격성과 원인 ranking 분리 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-order-scheduling/schedule-work-orders |
| PM 주기/기준일/call/forecast/WO 생성/실행 및 기존 WO 수정 가능성 구분 | https://www.ibm.com/docs/en/mam/7.6.1?topic=application-preventive-maintenance-frequency-schedules ; https://help.sap.com/doc/saphelp_nw70/7.0.12/ja-JP/3c/abb377413911d1893d0000e8323c4f/content.htm?no_cache=true ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faims/guidelines-to-set-up-maintenance-plant-parameters.html ; https://docs.oracle.com/html/F92852_02/how-you-generate-maintenance-work-orders-based-on-a-forecast.html |
| 협회 목표·제품 기본값·SLA와 실제 효과 분포를 구분 | https://smrp.org/Learning-Resources/SMRP-Library/Best-Practices-Metrics-Guidelines/ ; https://www.thermofisher.com/us/en/home/electron-microscopy/services/semiconductor-equipment-service-support.html |
| 공개 WO/노동 이력은 부분 검증용으로 쓰고 roster·정책·설비 상태를 독자 계측 | https://nestor.readthedocs.io/en/latest/notebooks/sme_case_study.html ; https://catalog.data.gov/dataset/asset-management-parks-system-amps-labor ; https://www.nist.gov/publications/impact-data-quality-maintenance-work-order-analysis-case-study-historical-hvac |
| 최초 실행 차이·동일 H 누적정지·종단 backlog·경제조항을 분리하고 봉인 holdout 반증 | https://knowledge.bsigroup.com/products/maintenance-maintenance-key-performance-indicators-2 ; https://www.iso.org/standard/83054.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md |
