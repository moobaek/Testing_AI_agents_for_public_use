---
id: M102-webgpt
question_id: M102
domain: manufacturing-processes
source: webgpt
title: 최종 조립의 체결 작업량과 재작업
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_FINAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M102 연구 보고서 — 최종 조립에서 불완전 체결로 발생하는 재작업 시간의 축약 모델

조사 기준일: 2026-11-28. 범위: 배터리·금속 가공품·코팅품·일반 기계/전기 조립품의 최종 조립 중 나사·볼트·너트 체결. 일반 채팅에서 직접 웹 검색을 수행했으며 Deep Research는 사용하지 않았다.

## 0. 결론 및 근거 수준

**권고: 조인트별 상태를 가진 이산시간 준마르코프(semi-Markov) 재작업 루프 + 조건부 베르누이 성공 모형 + 실측 작업시간 분포**를 채택한다. 정상 조립에서 필수 조인트의 합격 상태를 누적하고, 미체결·불충분 체결·체결 오류가 발생하면 검사, 진단, 해체/재체결, 재검사, 격리/폐기로 분기한다. 동일 조인트의 재시도가 성공한다는 보장은 두지 않는다. 체결 토크·각도는 품질 관측값이며, 실제 재작업 시간은 작업 이벤트와 자원 점유시간으로 결정한다. 모델 형태는 본 보고서의 설계 제안이며 특정 표준의 지정 공식은 아니다. 재작업 루프의 생산시스템 모델링 근거: Cheng Zhu, Qing Chang, Jorge Arinez (2020), *Data-Enabled Modeling and Analysis of Multistage Manufacturing Systems with Quality Rework Loops*, Journal of Manufacturing Systems, https://doi.org/10.1016/j.jmsy.2020.07.019 ; Yongxin Cao, V. Subramaniam, Ruifeng Chen (2012), *Performance evaluation and enhancement of multistage manufacturing systems with rework loops*, Computers & Industrial Engineering, https://doi.org/10.1016/j.cie.2011.09.004 .

| 구분 | 판정 |
|---|---|
| 공구 토크 재현성 시험, 토크-축력 시험 및 생산품 최초 합격률 | 확립된 표준/정의: https://www.iso.org/standard/63133.html ; https://www.iso.org/standard/27788.html ; https://www.iso.org/standard/71283.html |
| 조인트 식별, 토크·각도 추적, 결과 코드, 시간 기록 | 산업 표준 인터페이스와 실험으로 뒷받침: https://reference.opcfoundation.org/specs/OPC-40450-1/11.1 ; https://reference.opcfoundation.org/specs/OPC-40001-101/10 |
| 조인트별 확률 및 재작업 시간 합산 | 수학적으로 유도 가능한 축약식. 독립성/정상성은 검정해야 할 가정이지 실증된 보편 법칙이 아님 |
| 공개 실험에서 토크·각도 파형과 조인트 체결 완료 OK/NOK의 결합 | 있음: https://arxiv.org/html/2505.11925v1 ; https://zenodo.org/records/16031381 |
| 양산품 전체의 스테이션 완료 기록과 각 조인트 파형, 재작업 시작·종료, 공구 교정 불확도가 모두 짝지어진 공개 원자료 | not found |
| 다른 공장에도 적용 가능한 재체결 성공확률, 재작업 초/개 범위, 속도나 전력에서 성공률로 가는 보편 계수 | not found |
| 보류 데이터에 대한 종단 간 수치 검증 결과 | not found. 아래에 검증 가능한 부분과 신규 계측을 요구하는 부분을 분리해 명시 |

**채택 수준:** 모형 구조는 채택 후보, 현장 계수와 종단 간 정확도는 미검증. 공구 OK를 제품의 물리적 축력 보증과 동일시하지 않는다. 실제 자동차 부품 사례에서도 측정 기록의 허용범위 내 결과와 불량 발생 사이에 괴리가 보고되었다(Teixeira et al., 2026, 아래 §4). https://doi.org/10.3390/eng7100541

### 0.1 조사 범위와 제한

검색어를 screw driving dataset, torque-angle fastening anomaly, station result, missing screw, screw-fastening rework time, manufacturing rework loop, ISO first pass yield, tightening tool repeatability, conformity assessment, simulation model validation 등으로 바꿔 검색했다. ISO 공식 범위, OPC Foundation 규격, arXiv 논문 전문, PyScrew 시나리오 설명, Zenodo 기록, 학술지의 검색 색인 본문/초록을 대조했다. 일부 MDPI·ScienceDirect 페이지는 직접 열기가 차단되었으며 검색 결과에 반환된 원문 발췌/초록만 확인했다. Zenodo 최신 PyScrew 기록의 직접 열기는 429였고 파일 목록과 저자 문서는 확인했으나 ZIP/HDF5 내부 원시 레코드를 내려받아 재분석하지 않았다. 따라서 원시 행 번호, 센서 교정성적서 및 독립 검증 수치를 만들어 넣지 않는다. not found는 조사 범위 내 미확인이지 존재하지 않는다는 증명은 아니다.

가정: 단일 제품 식별자, 제품별 필수 체결 위치 목록, 공구별 레시피·센서 기록 및 재작업 분기 이력을 저장할 수 있는 제조 시뮬레이터를 상정한다. 체결부의 탄성/마찰 등 물리 계산이 필요하면 별도 서브모델에 위임한다. 공장 시뮬레이터의 실제 시간 스텝은 미제공이므로 초 단위 내부 시간과 사용자 설정 Δt를 사용한다. 제안식·예시 수치는 실측값이나 인증 규격이 아니다.

## 1. (a) 공정 경계와 계측

### 1.1 공정의 입출력

권고 공정 경계는 부품이 체결 스테이션의 작업 대상으로 인수된 시점부터 모든 필수 체결과 검사 완료 후 합격 출구 또는 격리/폐기 출구에 도달한 시점까지다. 외부 수리셀로 보내면 제품 이력은 유지하되 해당 자원의 작업 및 대기시간을 별도로 기록한다. 공구 작업 종료는 제품 출구와 다르다. 이 구분은 결과 및 작업시간을 기록하는 산업 인터페이스와 재작업 루프 연구에 기반한 본 보고서의 설계이다. https://reference.opcfoundation.org/specs/OPC-40001-101/10 ; https://doi.org/10.1016/j.jmsy.2020.07.019

- 입력: 제품 ID i, 제품 변형/레시피, 필수 조인트 집합 J_i, 조인트별 나사/모재/코팅/윤활 상태, 구동 모드, 설정 토크·속도·각도 및 제한, 공구 ID, 작업자/지그/스테이션 상태, 재시도 정책, 공급 전력/공압, 실제 작업 시작시간.
- 변환: 조인트의 미체결 상태에서 체결 시도, 관측 및 판정, 필요시 해체/교체/재체결.
- 출력: 합격 조인트 수, 미완료 수, 품질 판정, 최초 합격 여부, 각 조인트 시도 횟수, 재작업 초/제품, 공구·인력 점유 초, 에너지 J/제품, 제품 출구 시각, 격리/폐기 및 미완료 상태.
- 제외: 장기 피로/운송 중 풀림, 사후 고장 보증 비용, 모든 종류의 리벳·접착·클립 결합. 이런 것은 별도 모델로 분류한다. ISO 16047의 적용 범위 역시 일반적인 인장 하중 나사 체결에 한정된다. https://www.iso.org/standard/27788.html

### 1.2 관측 계약(권고 스키마)

OPC Foundation, *OPC UA for Joining Systems – Part 1: Base*, §11.1은 제품/부품/조인트 등의 연계 식별자, 판정, 측정값과 단계별 파형의 표현을 제공한다. *OPC UA for Machinery – Part 101: Result Transfer*, §10.4 Table 25는 처리 시작/종료 시각을 구분한다. 실제 생산 데이터를 이 규격으로 반드시 제공한다는 주장은 아니며, 다음 필드는 그 구조를 바탕으로 제안하는 최소 로그이다. https://reference.opcfoundation.org/specs/OPC-40450-1/11.1 ; https://reference.opcfoundation.org/specs/OPC-40450-1/10 ; https://reference.opcfoundation.org/specs/OPC-40001-101/10

| 레코드 | 필수 키/필드 | 단위와 계측 정의 |
|---|---|---|
| 제품/BOM | unit_id, variant, recipe_rev, expected_joint_ids | J_i = 위치 ID 집합; n_i = cardinality(J_i) [조인트/제품]. 체결 시도 개수로 대체 금지 |
| 조인트 시도 | unit_id, joint_id, attempt_id, tool_id, result_id, recipe_rev, start, end, reason, OK/NOK/abort | τ_ija = end-start [s/시도]; 실제 공구 트리거/종료 이벤트 |
| 원시 파형 | result_id, sample_index, timestamp 또는 offset, torque, angle, step, gradient | T [N·m], θ [rad 또는 ° 명시], dT/dθ [N·m/rad 또는 N·m/°], t [s] |
| 독립 검사 | unit_id, joint_id, inspection_id, inspected_at, method, measurement, limits, uncertainty, judgement | 축력 F [N], 위치/너트 높이 [mm] 등 제품 설계에 해당하는 검사 |
| 재작업 이벤트 | unit_id, rework_id, joint_ids, attempt_ids, reason, action, queue_in, work_start, work_end, recheck_end, disposition | 실제 수리 시작/종료 [s], 자원 ID, 교체 부품 수 [개]; 수리 대기와 능동 작업을 분리 |
| 스테이션 방문 | unit_id, station_id, visit_id, arrival, seize, first_eval, release, exit, status | 작업시간과 방문 체류시간 [s]; 최초 방문과 재방문 구분 |
| 자원/유틸리티 | timestamp, resource_id, power, air_flow, pressure, state, calibration_id | 전력 P_el [W], 공기 유량 [m³/s, 기준 조건 표시], 압력 [Pa], 에너지 [J] |

연결 키는 최소 (unit_id, joint_id, attempt_id), 원시 파형은 result_id로 연결한다. 시간은 동일 시계 기준 및 단조 증가 오프셋을 함께 저장한다. 불합격/중단/누락 이벤트도 보존하고 중복 전송을 새로운 체결로 집계하지 않는다. 이 설계의 실제 필드 대응 사례: West & Deuse의 PyScrew s03 설명에 있는 run_id, workpiece_id, workpiece_location, workpiece_date, workpiece_result. https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s03_assembly-conditions-1.md

### 1.3 시간과 품질 지표 정의

아래는 시뮬레이터에서 일관되게 사용할 조작적 정의다. ISO 22400-2 및 ISO/TR 22400-10의 생산 KPI 및 최초 검사 중심 계수 방식과 정합시키되, 현장 시스템의 정의가 다르면 매핑표를 남긴다. https://www.iso.org/standard/54497.html ; https://www.iso.org/standard/71283.html ; https://standards.iteh.ai/catalog/standards/iso/de204d64-3740-48c9-88f7-4518bbb436dd/iso-tr-22400-10-2018

$$
C_i=t_{i,exit}-t_{i,arrival},\quad
C_{i,service}=\sum_{k\in \mathcal{B}_i}(t_{k,end}-t_{k,start})
$$

C_i는 제품 체류시간 [s/제품], B_i는 해당 자원의 겹치지 않는 능동 작업 구간이다. 병렬 작업의 제품 서비스 경과시간은 시간구간 합집합 또는 임계경로로 계산하며, 자원 합산시간과 다르다. 연속 생산품 출구 간격 D_i=t_{i,exit}-t_{i-1,exit} [s/출구품] 역시 C_i와 다르다. 목표 택트는 가용 생산시간/요구수량 [s/제품]으로 별도 저장한다.

$$
R_i^{active}=\sum_{k\in\mathcal{R}_i}d_k,\qquad
R_i^{wait}=\sum_{k\in\mathcal{W}_i}d_k
$$

R_i^active는 지정한 재작업 활동(실패 후 추가 진단/해체/교체/재체결/재검사) 능동 자원시간 [s/제품], R_i^wait는 재작업 관련 대기 [s/제품]이다. 하나의 자원 또는 중첩이 없는 경우 합산을 사용한다. 다중 자원에서는 자원별 합계와 제품 경과시간을 분리한다. 최초 시도 자체는 정상 경로 소요시간이며 실패했더라도 다시 재작업 시간에 넣지 않는다. 조립 실패의 경제적 추가 시간에는 실패의 조기 중단으로 절약된 정상 작업시간도 영향을 줄 수 있으므로 C_i와 R_i를 별개로 관측한다. 실제로 수리가 없으면 R_i^active=0, 아직 진행 중이면 누적시간과 미완료 표지를 저장한다.

최초 평가를 끝낸 제품의 집합 A, 그 수 N=|A|, 필수 조인트 모두 최초 경로에서 합격하고 재작업/재검사 재통과가 없었던 제품의 지표 Y_i^1∈{0,1}, 재작업 진입 지표 B_i^R, 최종 합격 Y_i^final을 정의한다.

$$
FPY_{unit}={\sum_{i\in A}Y_i^1\over N},\quad
r_{unit}={\sum_{i\in A}B_i^R\over N},\quad
Y_{final}={\sum_{i\in A}Y_i^{final}\over N}
$$

모두 무차원(×100하면 %). 최종 합격률은 동일 최초 평가 코호트의 모든 처분이 완료된 경우 확정한다. 미완료가 있으면 별도 건수를 보고한다. 최초 불합격 중 일부는 폐기 또는 대기일 수 있으므로 r_unit=1−FPY_unit는 일반적으로 성립하지 않는다. 분모가 0이면 NA.

$$
FPY_{joint}={\#\{\text{최초 평가에서 합격한 필수 조인트}\}\over\#\{\text{최초 평가 대상 필수 조인트}\}},\qquad
\bar R_{all}={\sum_i R_i^{active}\over N},\quad
\bar R_{rw}={\sum_{i:B_i^R=1}R_i^{active}\over\sum_i B_i^R}
$$

평가 대상인데 미체결이 확인되면 최초 실패, 검사 전에는 미확정으로 표시한다. 평균 재작업 초/전체 제품과 초/재작업 진입품은 다른 지표다. 예컨대 미체결을 무시하면 시도 단위 합격률이 높아 보여도 제품 합격률은 과대평가된다. 이는 정의에서 도출된다. ISO/TR 22400-10 §4.3은 최초 검사만 반영하는 제품 식별의 중요성을 설명한다. https://standards.iteh.ai/catalog/standards/iso/de204d64-3740-48c9-88f7-4518bbb436dd/iso-tr-22400-10-2018

## 2. (b) 표준, 물리 및 확률 지배식

### 2.1 표준 및 문헌

| 출처 | 적용 내용 | 한계 |
|---|---|---|
| ISO 5393:2017, Rotary tools for threaded fasteners — Performance test method, https://www.iso.org/standard/63133.html | 연속 토크 동력공구의 반복성 및 내장 토크 측정 정밀도 시험. 시험 범위 0.5–2,000 N·m | 충격/임펄스 등 불연속 공구 제외. 이 숫자는 공구 시험 적용 범위이지 재작업 모형 검증 범위가 아님 |
| ISO 17104:2026, Rotary tools for threaded fasteners — Impulse and impulsing tools — Performance test method, https://www.iso.org/standard/82325.html | 임펄스 공구의 실험실 성능 시험 | 다른 공구 유형의 계수 전용 금지 |
| ISO 16047:2005, Fasteners — Torque/clamp force testing, https://www.iso.org/standard/27788.html | 토크와 축력 시험. 기본 적용은 탄소강·합금강 ISO 미터 나사 M3–M39 | 인장되지 않는 세트스크루, 자체 나사 형성, 추가 자체 잠금 특징 등은 범위 밖 |
| VDI/VDE 2862 Blatt 1:2026-09, https://www.dinmedia.de/en/technical-rule/vdi-vde-2862-blatt-1/403537205 | 차량·부품 산업 체결 시스템 및 공구 사용 최소 요구사항 | 유료 본문 상세 분류/조항 not found; 공개 서지 범위만 확인 |
| ISO 22400-2:2014 및 ISO/TR 22400-10:2018, https://www.iso.org/standard/54497.html ; https://www.iso.org/standard/71283.html | 제조 KPI 정의와 이벤트 취득 | 체결 실패 확률, 시간 기본값을 지정하는 표준 아님 |
| OPC Foundation, OPC-40450-1 §10, §11.1, https://reference.opcfoundation.org/specs/OPC-40450-1/10 ; https://reference.opcfoundation.org/specs/OPC-40450-1/11.1 | 단계별 추적곡선과 결과/식별자 | 추적 데이터 자체의 정확도나 독립 축력 보증 아님 |
| JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012, https://doi.org/10.59161/JCGM106-2012 | 측정불확도와 적합성 결정 | 합격 보호대역은 제품 위험과 측정계에 따라 설정 |
| Zhu, Chang & Arinez (2020), Journal of Manufacturing Systems, https://doi.org/10.1016/j.jmsy.2020.07.019 ; Cao, Subramaniam & Chen (2012), Computers & Industrial Engineering, https://doi.org/10.1016/j.cie.2011.09.004 | 재작업 루프와 생산 성능의 사건/마르코프 모델 | 본 보고서의 체결 확률/시간 계수 제공 논문은 아님 |

### 2.2 물리적 연결: 조인트의 체결 정도

일반적인 나사산 체결의 1차 근사로 토크와 초기 축력의 관계를 쓸 수 있다.

$$
T_{eff}=KFd,\qquad F={T_{eff}\over Kd}
$$

T_eff는 체결에 유효한 토크 [N·m], K는 나사산 및 접촉면의 마찰·형상을 반영하는 무차원 토크 계수, F는 축력 [N], d는 공칭 직경 [m]. 잠금/러닝 토크가 있으면 이를 구분하고 실제 공법에 맞게 유효 토크를 정의한다. 이는 Barrett, Richard T. (1990), *Fastener Design Manual*, NASA RP-1228, “Fastener Torque”의 근사식에 따른다. https://ntrs.nasa.gov/citations/19900009424 ; 공개 열람용 해당 장 https://engineeringlibrary.org/reference/fastener-torque-nasa-design-manual ; 시험 범위 https://www.iso.org/standard/27788.html

중요: F를 실제로 독립 측정하지 않은 경우 이 식으로 산출한 추정 축력은 검증된 품질 참값이 아니다. 미삽입·나사산 손상·이물·비스듬한 삽입·소성 변형이 발생하면 동일한 최종 토크가 동일한 조립 상태를 뜻하지 않는다. 플라스틱 자체 나사 형성에 ISO 16047 계수를 그대로 적용하지 않는다. https://www.iso.org/standard/27788.html ; https://arxiv.org/html/2505.11925v1 ; https://doi.org/10.3390/eng7100541

### 2.3 공구 궤적, 운영조건, 유틸리티

기계적 항의 계산식(일의 정의에 따른 유도):

$$
\omega(t)={d\theta(t)\over dt},\quad
P_m(t)=T(t)\omega(t),\quad
W_m=\int_{t_s}^{t_e}T(t)\omega(t)dt=\int T\,d\theta.
$$

T [N·m], θ [rad], ω [rad/s], P_m [W], W_m [J]; 도 단위 각도는 π/180을 곱해 변환한다. 방향 전환이 있는 경우 부호 및 구동/회생 에너지를 분리한다. 정상 구동의 비교 지표로 양의 기계적 일만 따로 계산할 수 있다. 전기 입력을 계측하면 다음과 같이 합산한다.

$$
E_{el}=\int P_{el}(t)dt\approx \sum_\ell P_{el,\ell}\delta t_\ell,\qquad
V_{air}=\int Q_{air}(t)dt.
$$

E_el [J/시도 또는 J/제품], P_el [W], δt_ℓ [s], Q_air [m³/s], V_air [m³]. 공압의 기준 압력·온도 및 표준 체적 여부를 반드시 명시한다. 전력 또는 공기 유량은 조인트 품질의 직접 참값이 아니다. 전기-기계 효율 또는 압축공기 사용량에서 성공률로의 독립적 전달계수는 not found. 측정된 토크·각도와 단계 설정을 이용할 수 있는 직접 자료: https://arxiv.org/html/2505.11925v1 ; https://reference.opcfoundation.org/specs/OPC-40450-1/10

각도 제어 단계 h에서 설정 회전속도 v_h [rpm], 회전각 증분 Δθ_h [°]가 일정속도로 수행된다는 이상화 하에서는

$$
\tau_h^{ideal}={|\Delta\theta_h|\over 6|v_h|},\qquad v_h\ne0.
$$

실제 시간은 가감속·접촉·토크 제어·공구 정지·이상 중단 등에 의해 달라지므로 위 식은 기구학적 기준값이다. 토크 제어 단계의 종료 각은 사전에 고정되지 않을 수 있으며 실제 파형/실측 분포를 사용한다. 이 구분의 실험적 적용 예: West & Deuse (2025), §3.2, https://arxiv.org/html/2505.11925v1

### 2.4 최초 합격 확률: 베르누이 모형

제품 i의 필수 조인트 j에 대해 시도 a의 실제 합격 Y_ija∈{0,1}, 공구 판정 D_ija∈{OK,NOK,ABORT,UNKNOWN}를 따로 둔다. x_ija는 시도 시작 전에 알 수 있는 레시피, 공구, 체결 이력, 재료, 공급 상태 등이다. 조인트 결과 확률을 다음과 같이 정의한다.

$$
p_{ija}=\Pr(Y_{ija}=1\mid x_{ija},H_{ija}),\qquad q_{ija}=1-p_{ija}
$$

H_ija는 그때까지의 이력. 진짜 Y를 계측하지 않았으면 별도 명칭 p^tool=Pr(D=OK)로 교정하고 물리적 적합성 p와 혼동하지 않는다. 예측용 x에 현재 시도의 종료 판정, 실제 최종 토크 등 미래 정보를 섞지 않는다. 결과가 이미 주어진 replay 모드는 확률 샘플링 없이 D를 관측 결과로 쓴다.

**독립성 가정** 및 최초 경로에서 각 필수 위치를 한 번씩 시도/평가한다는 가정이 충족될 때:

$$
P_{FP,i}=\prod_{j\in J_i}p_{ij1},\qquad
E[M_i]=\sum_{j\in J_i}(1-p_{ij1})
$$

M_i는 최초 평가 후 불합격/누락 조인트 수 [개/제품]. 공통 조건에서 p가 동일하면 P_FP=p^{n_i}, M_i~Binomial(n_i,1−p), E[M_i]=n_i(1−p). 기대값 합은 독립성 없이도 성립하지만 곱 공식은 독립성이 필요하다. 조건부 확률로 쓰면 독립성 없이 P_FP=∏_j Pr(Y_j=1 | 이전 조인트 모두 합격,x)이다. 단순 평균 조인트 합격률을 제품 FPY에 그대로 대입하지 않는다.

공통 고장(공급/지그/레시피/작업자) z가 영향을 미친다면 조건부 확률 p_j(z) 및 공유 상태를 사용하여 P_FP=E_z[∏_j p_j(z)]를 모델링한다(조건부 독립을 별도로 가정). 데이터가 적을 때는 제품 단위 관측 FPY를 직접 사용한다.

계수 추정 제안:

$$
\hat p_g={s_g\over n_g},\qquad
\operatorname{logit}(p_{ija})=\beta_0+\sum_m\beta_m z_{m,ija}+b_{tool}+b_{unit}
$$

g는 조인트/레시피/시도 차수 등 사전 정의 층, s_g는 합격 횟수, n_g는 결과가 확인된 해당 층의 시도 횟수. z_m은 훈련 자료의 평균/스케일로 무차원 표준화한 입력, β와 랜덤효과 b는 무차원. 로지스틱식은 데이터가 있을 때의 후보이며 공개된 보편 β는 not found. 독립 관측을 가정한 비율 구간은 Wilson 방법으로 계산한다(반복품/공구/교대 의존성이 있으면 제품/배치 블록으로 불확도를 계산). NIST/SEMATECH e-Handbook §7.2.4.1: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

### 2.5 재작업 루프의 시간 지배식

최소 모형(동질 조인트, 초기 실패 시 확실히 검출되고 하나의 추가 수리 시도로 복구, 충분한 자원, 폐기 없음): d_0 [s/제품] 정상 작업시간, h [s/재작업 제품] 공통 진단·준비, r [s/불합격 조인트] 추가 처리. 그러면

$$
R_i=h\,\mathbf 1(M_i>0)+rM_i,\qquad
E[R_i]=h(1-p^{n_i})+rn_i(1-p)
$$

이 식은 독립·동질 성공 가정하에서 도출된다. 각 조인트가 달라지면 첫 항의 P_FP를 곱 또는 실제 관측 제품 확률로 바꾼다. 스테이션 전체를 통째로 반복하는 경우에는 위의 조인트별 r을 쓰지 말고 재방문 서비스 분포로 분리한다. 공정 재작업을 반복 경로로 표현하는 문헌 기반: https://doi.org/10.1016/j.jmsy.2020.07.019 ; https://doi.org/10.1016/j.cie.2011.09.004

다회 재시도(본 보고서 유도): 최초 실패 이후 한 조인트의 재작업 회당 성공확률 p_r∈(0,1], 조건부 일정하고 독립, 각 재작업 시간의 조건부 평균 μ_r [s/회], 최대 재시도 L회(최초 시도 제외).

$$
\Pr(A=a\mid Y_1=0)=(1-p_r)^{a-1}p_r\quad(a\ge 1,\ L=\infty)
$$

A는 첫 성공까지 필요한 추가 시도 횟수 [회]. 유한 L에서는 실패 종결 확률 및 실제 추가 시도수 A_L=min(A,L):

$$
E[A_L\mid Y_1=0]=\sum_{a=1}^{L}(1-p_r)^{a-1}
={1-(1-p_r)^L\over p_r},
$$

$$
\Pr(\text{L회 후 미복구}\mid Y_1=0)=(1-p_r)^L.
$$

p_r=0이면 E[A_L]=L이며, 무한 재시도에서는 흡수되지 않는다. 각 실패 조인트를 독립적으로 수리하는 정책에서 h가 제품당 한 번 부과되고 시간 평균이 시도마다 같다면:

$$
E[R_i]=h(1-P_{FP,i})+
\sum_{j\in J_i}q_{ij1}\mu_{r,j}{1-(1-p_{r,j})^{L_j}\over p_{r,j}}.
$$

μ_r에 진단·교체·재검사가 이미 포함되었다면 h에 중복 계상하지 않는다. 모든 실패 조인트가 최종 복구되면 제품 합격이라고 가정한 독립 모형에서는 최종 합격 확률 ∏_j[1−q_{ij1}(1−p_{r,j})^{L_j}]이다. 상위 안전검사 및 폐기 분기가 있으면 이 식을 직접 사용하지 않는다. 무한 재시도의 q μ_r/p_r는 단순 기하분포 평균이지 공장 운영의 일반 법칙이 아니다.

재시도별 변화가 크면 p_{r,a}를 이력 조건부 값으로 두고

$$
E[R_{j}\mid\text{initial fail}]=\sum_{a=1}^L
\left(\prod_{b=1}^{a-1}(1-p_{r,b})\right)\mu_{r,a}.
$$

μ_{r,a}는 a번째 수리에 진입했다는 조건하의 평균 시간이며 p_{r,a}는 이전 실패까지 조건화한 성공률이다. 교체·폐기·이탈이 추가되면 수리 단계 도달확률을 별도 추정한다. 반복 사용에 따른 실제 실패율 변화가 관측되는 실험 근거: https://arxiv.org/html/2505.11925v1 (§4.1–4.2).

### 2.6 이산시간 구현과 상태 보존

상태 S_i=(joint_state[J_i], attempt_count[J_i], first_pass_flag, station_state, remaining_time, resource_locks, rework_history, rng_state). 조인트 상태는 UNATTEMPTED, IN_PROGRESS, ACCEPTED, REJECTED, UNKNOWN, DAMAGED 등; 제품은 RUNNING, REWORK_WAIT, REWORK_ACTIVE, RECHECK, GOOD_EXIT, QUARANTINE, SCRAP. 상태 명칭 및 전이는 본 보고서의 설계안이다.

일반화하면 일시 상태들의 전이행렬 Q와 1회 상태 방문당 예상 재작업 보상 벡터 r [s]로

$$
\mathbf v=\mathbf r+Q\mathbf v,\qquad
\mathbf v=(I-Q)^{-1}\mathbf r
$$

흡수 조건(유한 기대 방문수, ρ(Q)<1)에서 초기 상태의 v가 기대 누적 재작업 시간이다. 시간분포가 상태 체류에 의존하면 준마르코프 또는 타이머로 구현한다. 기하식은 이러한 모형의 한 특수 경우다. 모델 계열 근거: https://doi.org/10.1016/j.cie.2011.09.004 ; https://doi.org/10.1016/j.jmsy.2020.07.019

권고 구현 의사코드:

    on unit_arrival:
        instantiate required joint_ids; first_pass = true
    on resource_granted:
        start operation with sampled duration in seconds
        sample outcome using pre-attempt covariates and current state
    on operation_finished:
        record trace summary and attempt result
        if rejection or missing joint detected:
            first_pass = false
            route to approved retry/replacement/quarantine policy
        if all required joints accepted and mandatory checks pass:
            release unit
    each tick:
        integrate resource busy time, utility use and open rework time
        process ordered completion events within the tick
    on horizon_end:
        persist unfinished unit states, pending events and accrued time

Δt [s]마다 remaining_time을 줄이되 가능하면 틱 내부의 실제 이벤트 시각을 보존한다. 단계마다 올림 ceil(d/Δt)×Δt하면 각 단계의 시간오차는 [0,Δt)이고 여러 단계에서 누적되는 것은 정의에서 유도된다. 따라서 짧은 체결에 큰 시간 스텝을 그대로 쓰지 않고 사건 시각/서브스텝을 사용한다. 고정시간 단계마다 결과를 한 번만 뽑으며 같은 작업의 매 틱에서 성공 확률을 새로 뽑지 않는다. 저장·복원 시 RNG 및 진행 상태를 함께 복원한다. 외부 수리셀에서 대기하는 동안 원 스테이션의 자원 점유가 계속되는지는 실제 라우팅 정책을 적용한다. 재작업으로 발생하는 대기/병목은 공장 자원 모델에서 계산하며 초/조인트 계수에 혼합하지 않는다.

## 3. 측정불확도, 판정 및 품질 위험

ISO 5393 실험실 반복성과 실제 제품 축력 사이에는 별도 검증이 필요하다. https://www.iso.org/standard/63133.html ; https://www.iso.org/standard/27788.html

측정치 T_m=T_true+b+ε의 b는 교정 편향, ε는 반복 오차 [N·m]. 인코더 해상도 δθ, 토크 디지털 표시 간격 δT, 시간표시 간격 δt를 기록한다. 균일 양자화 오차를 가정할 경우 해당 표준불확도 u=δ/√12. 단위는 해당 측정량의 단위. 독립 불확도 성분은 제곱합의 제곱근을 사용하고 상관이 있으면 공분산 항을 포함한다. 확장불확도 U=k u_c이며 k는 포함인자. GUM 근거: https://doi.org/10.59161/JCGM100-2008E

제품 허용 토크 [T_L,T_U]에 대해 보호대역 g [N·m]를 정한 보수적 판정의 예는

$$
T_L+g\le T_m\le T_U-g.
$$

g=U는 가능한 선택 사례일 뿐 보편 의무가 아니다. 경계 부근을 UNKNOWN/재검사로 보내는 결정 규칙을 사전에 제품 위험에 맞게 승인한다. 각도, 축력 및 위치 검사도 독립 기준을 둔다. JCGM 106:2012 §8.3.2, https://doi.org/10.59161/JCGM106-2012 .

토크-축력 추정의 작은 오차 및 독립 성분 가정에서는 u_F²≈(u_T/(Kd))²+(F u_K/K)²+(F u_d/d)². K의 불확실성이 크거나 비선형성이 강하면 이 1차 전파는 부적합할 수 있어 직접 시험/분포 전파를 사용한다. 출처의 물리식 및 불확도 원리: https://engineeringlibrary.org/reference/fastener-torque-nasa-design-manual ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 .

공구 판정의 민감도 Se=Pr(D=NOK|Y=0), 특이도 Sp=Pr(D=OK|Y=1)로 정의(여기서는 NOK를 검출 양성으로 둔다. 중단/UNKNOWN은 별도 정책). 2분류라면 관측 불합격 확률은 q_detect=Se·q+(1−Sp)(1−q). 재작업 진입은 q_detect와 작업 정책에 의존하고 진짜 결함 잔존은 q 및 미검출에 의존한다. 두 계수는 독립 검사와 매칭해 추정해야 한다. 이 모형에 사용할 공개 Se/Sp 범위: not found. 실제 공구 라벨 오분류 가능성에 대한 저자 진술: Ribeiro et al. (2022), https://doi.org/10.3390/computers11040054 .

## 4. (c) 공개 계수, 측정 조건, 적용 한계

### 4.1 발표된 수치와 그 해석

다음 수치는 **각 실험 및 산업 사례에 국한**된다. 실패율의 모집단, 계측 경계, 인위 결함 및 반복사용 여부가 다르므로 한 개의 산업 표준 불량률 범위로 합치지 않는다.

| 계수 또는 관측량 | 공개 수치 | 조건·분모·위치 및 출처 |
|---|---:|---|
| 토크 계수 K 예 | 0.074–0.250 | Barrett (1990), NASA RP-1228 Table VI에서 나사산/접촉면 마찰계수를 각각 0.05–0.20으로 동일하게 놓은 계산 예. 실측 모집단 범위 아님. https://engineeringlibrary.org/reference/fastener-torque-nasa-design-manual |
| 공구 설정 토크 | 목표 1.4 N·m, 허용 1.2–1.6 N·m | West & Deuse (2025), EV 모터 제어기 열가소성 하우징 DELTA PT 40×12, 2개 체결, §3.1–3.3. https://arxiv.org/html/2505.11925v1 |
| 구동 레시피 | 나사 형성 600 rpm, 예비 체결 200 rpm, 최종 40 rpm, 전체 회전각 상한 2,000° | 동일 시험 장치 §3.2. https://arxiv.org/html/2505.11925v1 |
| 파형 취득 | 833.33 Hz; 각도 분해능 0.25°; 통상 5,000–7,000점 | 동일 장치 §3.3. 균등 샘플링을 가정한 대략적 공구 파형 지속시간은 6.0–8.4 s (=점수/Hz), 실제 시도시간 분포/스테이션 사이클/재작업 시간 아님. https://arxiv.org/html/2505.11925v1 |
| 최초/반복 혼합 조인트 불합격 | s01 18.22% | 100개 실험품, 위치 2개, 위치당 25회 반복, 5,000시도; 마모 누적을 포함. §4.1. https://arxiv.org/html/2505.11925v1 |
| 표면 조건별 조인트 불합격 | s02 전체 23.90%; 조건별 9.08–60.96% | 250개 실험품, 위치별 25회, 12,500시도. 낮은 값은 사용된 상부품, 높은 값은 오일 오염 조건. §4.2. https://arxiv.org/html/2505.11925v1 |
| 조립 오류 시험 혼합 조인트 불합격 | s04 13.86% | 5,000시도, 2,500개 실험품, 계획된 정상/이상 조건. §4.4. https://arxiv.org/html/2505.11925v1 |
| 레시피 섭동(시험점) | 속도 ±10%, 토크 목표 1.3/1.5 N·m | s04 Table 5의 조작 조건; 그 사이 전체 범위에 대한 검증은 아님. https://arxiv.org/html/2505.11925v1 |
| 양산품 체결 이상률 예 | 제품 A 약 0.2% | Ribeiro et al. (2022), Computers 11(4), 54, Table 3 주변 설명. 공구 규칙 라벨로 정의된 fastening cycle 모집단, 제품 FPY 아님. https://doi.org/10.3390/computers11040054 |
| 자동차 안전부품 체결 불량률 | OP8 0.66%, OP6의 약 21배 | Teixeira, Rocha & Chaves (2026), Eng 7(10), 541, Table 7: 2024년 특정 월(6, 7, 9월), 기계별 생산량 추정 분모, 너트 높이 불량에 해당. https://doi.org/10.3390/eng7100541 |
| 해당 자동차 사례의 레시피/기록 해상도 | 9±1 N·m 규격, 두 너트; 0.01 N·m 및 0.01 mm 기록 간격 | 동일 논문 §2.3 및 §3.3. 실제 공구 교정 불확도는 not found. https://www.mdpi.com/2673-4117/7/10/541 |
| 재작업 시간 후보 | 0.50 min=30 s/제품; 원 프로젝트 기록 1.50 min=90 s/제품과 불일치 | 동일 논문 Eq. (9) 및 주변 문장; 두 너트를 풀고 교체하여 재체결하는 고객 승인 수리. 30초는 비용 산술과 일치하는 값이지 독립 시간 실측으로 확정된 값 아님. https://doi.org/10.3390/eng7100541 |
| 정상 조립 사이클 산업 사례 | 수작업 30–60 s/5개 나사 | A3/FiRAC 사례, 2020, PSA Sochaux 전륜부 조립 작업, M6 네 개 8 N·m, M8 한 개 20 N·m. 업계 사례이며 원시 데이터·오차 not found. https://www.automate.org/robotics/case-studies/firac-case-study-automation-of-a-manual-sub-assembly-process-in-a-car-manufacturing-plant |

West, Nikolai & Deuse, Jochen (2025), *PyScrew: A Comprehensive Dataset Collection from Industrial Screw Driving Experiments*, arXiv:2505.11925(프리프린트), https://arxiv.org/abs/2505.11925 . 공개 데이터는 https://zenodo.org/records/16031381 및 논문 인용 버전 https://doi.org/10.5281/zenodo.15273503 . 위 표의 여러 관측값은 동일 논문에 근거한 것이므로 독립 재현 연구 개수로 중복 집계하지 않는다.

### 4.2 재작업 30초/90초의 충돌 검토

Eduarda Teixeira, António Rocha, Filipe Chaves (2026), *Capacity Expansion and the Capability–Defect Gap After Automating a Screw-Fastening Station: A Lean Six Sigma DMAIC Case Study in an Automotive Safety-Components Production Line*, Eng 7(10), 541, https://doi.org/10.3390/eng7100541 . 출판사 본문 검색 발췌의 Eq. (9)에서 두 개의 너트 재료비 €0.0298/쌍, 노무비 €9.99/h를 사용해 단위 재작업 비용 €0.113/제품으로 제시한다. 본 보고서의 산술 재검산:

$$
c_R=(9.99/3600)t_R+0.0298\quad[\mathrm{EUR/제품}]
$$

t_R=30 s이면 €0.11305, t_R=90 s이면 €0.27955. 따라서 제시 비용은 30초와 부합하나 저자도 원 프로젝트 기록이 1.50 min이라고 지적하고 확인을 요구한다. 2024년 6–11월 OP8 기원 불완전 체결 재작업품 626개의 비용 계산(논문 Eq. 10)을 이용해도 개별 시간의 분산 또는 재시도 성공률을 식별할 수 없다. **30–90 s를 검증된 시간 범위라고 부르지 말고 두 민감도 시나리오로만 사용**한다. 원 작업 시작/종료 시각과 스톱워치 정확도, 재작업 횟수별 성공률은 not found. 직접 페이지 열기는 실패하였으나 출판사 원문 검색 색인에서 해당 부분을 확인했다.

이 논문의 또 다른 중요한 한계는 기계 기록에 불합격품이 누락됐을 가능성이다(§3.3 및 결론). 허용범위 내 기록만으로 전체 제품 불량률을 추정하는 것은 선정 편향을 유발한다. 따라서 생산 로그의 전수 기록과 독립 검사 연결을 우선 확보할 것을 권고한다. https://www.mdpi.com/2673-4117/7/10/541

### 4.3 계수의 식별 및 비식별

| 필수 계수 | 독립적 식별 방법(제안) | 공개 근거 상태 |
|---|---|---|
| p_1(x), p_r(x,a) | 동일 제품/위치별 최초 시도와 수리 시도를 구분, 각각 분모 집계 | p_tool의 실험 혼합 불합격률 존재. 실제 현장 최초·수리 조건별 성공확률 not found. https://arxiv.org/html/2505.11925v1 |
| h [s/재작업품] | 최초 진단·준비 구간을 타임스탬프로 직접 계측 | 일반화 가능한 공개 분포 not found |
| μ_r 및 분산 [s/회], [s²/회] | 동일 재작업 유형 내 시작~끝, 재검사 구간 분리 | 자동차 30/90초 불일치 사례만 확인. https://doi.org/10.3390/eng7100541 |
| K, F [N] | 실제 접합부와 동일 조건에서 독립 축력/토크 시험 | 표준과 계산 예 있음. 실제 대상품 K의 실측은 not found. https://www.iso.org/standard/27788.html |
| Se, Sp | 공구 판정과 독립 품질 검사 교차표 | not found. https://doi.org/10.3390/computers11040054 |
| 공급전력/공압→p 또는 μ_r | 설정 변경을 교차 실험하고 품질·시간을 동시 계측 | 보편 전달계수 not found |
| 공유 상태 상관, 수리 후 악화 | 제품/공구/배치별 반복 실험 및 이력 모델 | 마모에 따른 변화 증거 있음, 대상공장 상관계수 not found. https://arxiv.org/html/2505.11925v1 |

식별성 예(수학적 유도): 모든 제품의 평균 R만 알고 p와 μ_r를 모르면 E[R] 식의 여러 조합이 동일한 평균을 만든다. 제품 재작업 여부, 실패 조인트 수 및 실제 수리 횟수·시간을 따로 측정해야 계수를 분리할 수 있다.

### 4.4 운전 적용 영역과 실패 조건

| 적용 가능 조건(권고) | 근사 실패/확장 조건 | 대응 |
|---|---|---|
| 같은 조인트 유형, 공구, 레시피, 윤활/재료 및 온도 범위 내 교정 | 다른 볼트, 플라스틱 나사 형성, 표면 코팅, 변경 토크·속도 | 별도 profile, 독립 토크-축력 시험. https://www.iso.org/standard/27788.html ; https://arxiv.org/html/2505.11925v1 |
| 같은 위험 집단에서 관측 가능한 최초·재시도 성공확률 | 공유 공구 오류, 누락 체결, 조인트 간 하중 상호작용 | 조건부/제품 수준 모형, 전체 상태 기록 |
| 승인된 비파괴 재체결 정책 | 손상된 나사산, 소성 체결, 재사용 금지, 복구 불가 | 교체/격리/폐기, 승인 없이는 재시도 금지 |
| 재작업 시간과 대기가 구분됨 | 공정 재방문, 수리셀 병목, 복수 인력 동시 작업 | 자원 및 큐 모형으로 확장. https://doi.org/10.1016/j.jmsy.2020.07.019 |
| 독립 검사가 공구 판정과 연계됨 | 편향된 controller OK 로그, 검사 누락, 불확도 초과 | UNKNOWN, 독립 측정 및 보호대역. https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.3390/eng7100541 |
| 시간 스텝에서 작업 종료를 정확히 처리 | 짧은 체결을 거친 틱으로 올림, 동시 완료의 순서 왜곡 | 틱 내부 이벤트 및 수렴 검증 |

적용영역의 정량 경계: 표의 해당 실험 레시피 및 표준의 시험범위를 제외한 보편적인 온도·속도·토크·조인트 개수·공구 마모 한계는 not found. 안전 중요 체결부의 실제 출하 승인에 이 모델을 사용하지 않는다. 모델 목적은 품질 상태와 재작업 자원부하의 시뮬레이션이다.

## 5. (d) 공개 파형과 스테이션 완료 기록 후보 및 원자료 위치

### 5.1 가장 강한 후보: PyScrew

West & Deuse (2025), arXiv:2505.11925, https://arxiv.org/html/2505.11925v1 ; 데이터 DOI https://doi.org/10.5281/zenodo.15273503 ; 후속 버전 기록 https://zenodo.org/records/16031381 ; 저자 코드 https://github.com/nikolaiwest/pyscrew .

논문의 §3.1과 Figure 1은 자동 체결 장치, §3.2 Figure 2는 공정 단계, §3.3은 데이터 수집·종료 판정, §4 Table 1은 시나리오 목록, §4.3–4.4 Tables 4–5는 실험 조건을 설명한다. 장치는 Bosch Rexroth CS351S-D, 토크/각도 측정 트랜스듀서 2DMC006, BS350 데이터 수집 컨트롤러이다. 위 §4.1에 제시한 해상도·샘플링 수치는 교정 불확도가 아니라 계측 사양이다. 이 장치의 해당 시험에 대한 토크 확장불확도 [N·m], 각도 확장불확도 [°], 시간 기준 정확도 [s], 교정성적서 ID는 not found.

원자료 접근 위치:

| 시나리오 및 자료 | 자료 위치 | 연결 가능한 기록 |
|---|---|---|
| s03 | https://zenodo.org/records/16031381 의 s03_variations-in-assembly-conditions-1.zip 안 /json 및 labels.csv; 스키마 https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s03_assembly-conditions-1.md | 1,700개 체결 기록. run_id/file_name, workpiece_id, 위치, 시각, workpiece_result, 실험 조건 |
| s04 | 같은 기록의 s04_variations-in-assembly-conditions-2.zip 안 /json 및 labels.csv; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s04_assembly-conditions-2.md | 5,000개 체결 기록. 정상·이상 실험 조건이 섞여 있으므로 class와 컨트롤러 판정을 구분 |
| s01 | 같은 기록의 s01_variations-in-thread-degradation.zip 및 논문 §4.1 Table 2 https://arxiv.org/html/2505.11925v1 | 반복 체결 이력, 마모에 따른 공구 판정 변화 |

공개 자료의 결합 절차(제안): labels.csv의 file_name으로 원시 JSON을 읽고 workpiece_id와 workpiece_location, run_id, workpiece_date 순서로 정렬한다. 실제 타임스탬프를 우선 사용하고 시계 의미와 단위를 문서에서 확인한다. workpiece_result는 해당 체결 운전의 스테이션 판단이다. 두 위치 모두 존재하는 제품이라면 각 위치 판정을 결합하여 **공구 기준** 제품 단위 최초 합격의 대리지표를 계산할 수 있다. 실제 물류 출구/완제품 승인 기록은 not found. workpiece_usage의 반복은 계획된 시험 반복일 수 있어 실패 후 승인된 수리라고 자동 해석하지 않는다. 실험 조건(정상/결함)과 공구 결과 OK/NOK는 서로 다른 레이블이다. ZIP 원시 행은 직접 열지 못하여 행 ID와 실측 결과를 보고하지 않는다.

### 5.2 대체 공개 자료

| 자료/저자·연도·발표처 | 원시 자료 또는 그림 위치 | 충족/누락 |
|---|---|---|
| Leporowski, Tola, Hansen, Iosifidis (2021), *AURSAD: Universal Robot Screwdriving Anomaly Detection Dataset*, arXiv technical report, https://arxiv.org/abs/2102.01409 ; Zenodo v1.1 https://zenodo.org/records/4559556 | AURSAD.h5, AURSAD.pkl; Zenodo Description의 레이블 표 | UR3e 및 OnRobot 데이터, 100 Hz, 2,045개 체결 표본(그중 missing screw 218개) 및 별도 loosening/picking 2,049개. 인위 이상 샘플이며 실제 불량률 아님. 독립 완료/수리 기록과 교정불확도 not found. 논문 초록의 총수 2,042와 버전 레코드 2,045가 다르므로 버전 고정 |
| Pérez-Olguín, Fernández-Gaxiola, Méndez-González, Rodríguez-Picón (2024), *M2/M3 Screw Torque-Angle Curve Dataset*, Zenodo, https://zenodo.org/records/13878636 | Datasets.zip, M2 Screw Gaussian Fitting Images.zip, M3 Screw Gaussian Fitting Images.zip | 83개 나사 토크-각도 원자료 및 적합 결과. 스테이션 제품 완료/재작업 duration 및 불확도 not found. 기록 메타데이터 확인, ZIP 미열람 |
| YANG Zhenye (2026), UCAS 석사 연구 데이터, DOI 10.27611/d.cnki.gzkyy.2026.000001; https://github.com/zhenyedl/Threaded-Fastener-Tightening-Anomaly-Dataset/blob/main/README.md | README의 D1–D8 및 A1–A7 표, 공개 저장소 | 현장 토크·각도 데이터라고 저자가 설명. 일부 전문가 다중 레이블만 존재, 전체 모집단 불합격률/완제품 출구/수리 기간/교정불확도 not found. 원시 파일 행 직접 미검사 |
| Diogo Ribeiro, Luís Miguel Matos, Guilherme Moreira, André Pilastri, Paulo Cortez (2022), Computers 11(4), 54, https://doi.org/10.3390/computers11040054 | 본문 Table 3 및 파형 예시, Data Availability Statement | 2021년 2–3월, 23,790개 고유 serial, 67,337개 체결 사이클. 전수 파형과 출구 로그 다운로드 not found. 공구 판정 라벨로 실제 품질을 대체하는 문제를 명시 |
| Teixeira, Rocha & Chaves (2026), Eng 7(10), 541, https://doi.org/10.3390/eng7100541 | §2.3 및 §3.3, Table 7, Eq. (9)–(10), Figures 12–14 | 실제 재작업 비용, 집계 불량, 최종 토크·높이 사례. 제품별 원시 파형/완료/수리 시각의 연결표 및 교정성적서 not found |

**판정:** (d)의 약한 요건(개별 조인트 파형과 그 체결 시도의 완료 결과)은 PyScrew로 충족 가능하다. 강한 요건(제품 수준 완료와 실제 재작업 이벤트 및 독립 불확도)은 not found. 서로 다른 연구의 집계 수치와 원시 파형을 같은 제품의 자료인 것처럼 결합할 수 없다.

## 6. (e) 보류(held-out) 검증 계약

검증 원칙: R. G. Sargent (2013), *Verification and validation of simulation models*, Journal of Simulation 7, 12–24, https://doi.org/10.1057/jos.2012.20 ; R. G. Sargent (2015), *An interval statistical procedure for use in validation of simulation models*, Journal of Simulation 9, 232–237, https://doi.org/10.1057/jos.2014.30 . 용도에 맞는 허용오차를 결과를 보기 전에 정한다. 다음 계약은 본 보고서의 제안으로, 수행 완료된 실험이라고 주장하지 않는다.

### 6.1 V1 — 공개 자료로 조인트 판정 및 공구 시간 검증

| 항목 | 사전 등록할 내용 |
|---|---|
| 고정 자료 | PyScrew Zenodo 16031381의 s04 ZIP, MD5 7f580205863743c2b083cbeebfa61117; https://zenodo.org/records/16031381 |
| 조건 | DELTA PT 40×12, 열가소성 부품, 기본 토크 1.4 N·m, 정상 설정 속도 및 변경 조건, 문헌 §3.2와 Table 5. https://arxiv.org/html/2505.11925v1 |
| 분할 | workpiece_id 그룹으로 분리. 날짜/실험 블록을 유지하고 마지막 시간 블록 또는 사전 고정 해시 기준 20% 그룹을 holdout으로 지정(20%는 설계 예시). 그룹 간 중복 및 다른 시나리오에서 재사용된 기록 제거. 평가 파일의 결과 컬럼을 가리고 split manifest/hash 기록 |
| 입력 이력 | 각 제품 위치, 과거 시도 결과 및 이전 사용 횟수, 시작 전 레시피·조건, 공구 ID, 과거에만 알려진 상태. 토크 파형·최종 토크는 예측 대상 시도에 대해 모델 입력에서 제외 |
| 모델 A(예측) | 학습 조인트별 p_tool 및 지속시간 분포, 동일 조인트군·레시피 층. 새로운 조건이면 OOD로 표시. 제품별 두 위치의 결합 공구 합격률도 예측 |
| 모델 B(리플레이) | 동일 holdout의 원시 토크/각도/단계 입력을 허용하고 문서화된 제한·중단 규칙과 비교. 실제 결과 라벨을 입력하지 않음. 독립 물리 품질 검증이 아니라 controller 판정 재현성 확인 |
| 관측값 | workpiece_result [0/1], 파형 timestamp의 end−start [s/시도], n_i=2로 정의한 공구 기준 제품 최초 판정(두 위치 모두 존재하는 초기 시험품에 한함) |
| 오류 | 예측 공구 합격률−관측 합격률 [percentage points, pp], Brier score [무차원], 시간 평균 편향 [s/시도], MAE [s/시도] 및 90백분위 오차 [s/시도] |
| 제한 | 제품 실제 출구, 현장 재작업 기간, 독립 축력 및 실제 교정불확도 not found. 파형 끝의 시간을 그대로 예측값으로 써서 정확도를 주장하지 않음 |

원시 자료 및 스키마: https://zenodo.org/records/16031381 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s04_assembly-conditions-2.md . 공개 논문에 전체 시나리오 집계율이 이미 노출되어 있으므로 엄격한 블라인드 검증은 본 보고서 작성자가 아닌 별도 실행자가 holdout 행의 레이블을 숨기고 실시한다. 실제 holdout 행 및 예측 결과 not found.

오차 정의:

$$
e_{FP}=100\left({1\over N}\sum_i\hat p_i-{1\over N}\sum_i y_i\right)\ [pp],\quad
BS={1\over N}\sum_i(\hat p_i-y_i)^2
$$

$$
e_t={1\over N}\sum_i(\hat t_i-t_i),\quad
MAE_t={1\over N}\sum_i|\hat t_i-t_i|.
$$

N은 평가 대상 관측수, y_i는 관측 0/1, \hat p_i는 사전 예측 확률, t_i 및 \hat t_i는 관측/예측시간 [s]. 확률 예측에 대해 단일 랜덤 표본의 성공여부를 맞히는 것만으로 평가하지 않는다. stochastic 모델은 충분한 반복으로 몬테카를로 표준오차를 별도 보고한다.

### 6.2 V2 — 최종 조립 재작업 시간 종단 간 검증(현장 신규 자료 필요)

V1만으로 제품 재작업 시간은 검증할 수 없다. 다음은 현장 검증용 사전 계약이며 공개 실측 데이터와 측정된 결과는 not found.

| 항목 | 고정 규칙 |
|---|---|
| 대상 | 제품 변형 하나, 승인된 필수 조인트 목록, 동일 공구와 레시피 범위, 실제 정상 생산 및 승인 수리 |
| 교정 세트 | 초기 연속 생산 기간과 승인된 반복 수리 실험. p_1, p_r, h, μ_r, 분산, 검사 Se/Sp를 별도 계측 |
| 보류 세트 | 교정 종료 후 별도 교대/배치에서 시간순 수집. 제품 전체를 그룹 단위 분리. 실패만 골라 넣지 않고 모든 투입품 기록 |
| 입력 | 제품 도착 시각, n_i와 위치별 BOM, 작업 배정/공구/설정/공급 이력, 정책 및 자원 가용성. 재작업 실제 시작·종료, 출구, 최종 결과는 블라인드 |
| 출력 | 제품 최초 합격률, 재작업 진입률, 재작업 초/전체 투입품, 초/수리품, 재시도 수, 완료품/폐기/미완료, 제품 체류시간, 자원 점유 초 |
| 에러 | FPY 및 재작업률 [pp]; 재작업 능동시간 bias/MAE [s/제품], 수리품 조건부 MAE [s/수리품], 총 자원시간 [s 또는 h/교대], 체류시간 오차 [s/제품] |
| 시간 동기 | 공구 시계와 PLC/MES 시계의 오프셋 및 드리프트 측정, 독립 교정 및 시간 불확도 U_t [s]; 누락 기록 확인 |
| 종료 규칙 | 고정 코호트 추적 완료 또는 고정 종료시간과 미완료의 부분누적시간을 별도 보고. 정상/실패/폐기 모두 분모에 남김 |
| 모델 고정 | 코드 commit SHA, 계수 버전, 시드, 입력 manifest, 분할, tolerance, 결측 처리, 평가 스크립트 고정 후 라벨 공개 |

### 6.3 허용오차를 사전에 정하는 방법

허용오차는 문헌의 30초/90초 또는 보류 결과의 RMSE를 본 뒤 결정하지 않는다. 공장 사용자와 모델 사용 목적을 먼저 고정한다. 예: 교대당 재작업 인력 부하가 B_max [s/교대] 이하의 예측 오류여야 계획상 의미가 있고, 해당 교대의 예측 제품 수가 N_shift [제품/교대]라면 평균 시간 오차 한계 δ_R=B_max/N_shift [s/제품]로 정할 수 있다. 교대 내 평균 재작업 진입률 오차의 허용 개수 K_max [제품]로부터 δ_p=100 K_max/N_shift [pp]를 정한다. 허용치를 사용 목적과 독립 계측 불확도에 연결한다. Sargent (2013, 2015)와 JCGM 106의 원리에 따른 설계 제안: https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1057/jos.2014.30 ; https://doi.org/10.59161/JCGM106-2012 .

예시(가상 계획값, 공장 권고 표준 아님): 교대 1,000개 생산, 재작업 인력 부하 오차 예산 600 s/교대, 재작업 대상 수 허용 오차 10개이면 δ_R=0.6 s/제품, δ_p=1 pp. 단일 제품 수리시간의 허용 MAE는 수리셀 운영자가 별도 예산으로 정해야 한다. 예를 들어 5 s/수리품을 예산으로 정할 수 있으나 실제 승인된 값은 not found. 예산과 독립 계측 불확도를 대조하여 불확도가 예산보다 크면 계측 개선 또는 미판정으로 처리한다.

실행 판정 제안: 사전 지정한 95% 신뢰구간 전체가 [−δ_R,+δ_R] 및 [−δ_p,+δ_p] 안에 들고, 시간 MAE의 일측 상한이 승인된 한계 이내일 때 통과. 여러 핵심 출력의 동시 판정을 원하면 사전에 구간 수준/다중성 처리도 고정한다. 부호 있는 평균 오류만으로 과대·과소가 상쇄되지 않게 MAE 및 꼬리도 점검한다. 반복 관측은 제품/배치별 블록 재표집 또는 적합한 계층 모형을 사용한다. 계측 불확도와 통계적 불확도를 이중 합산하지 않는다.

독립 베르누이 근사에서 예상 불량률 p_* 및 허용 표본비율 반폭 ε를 바탕으로 n≈z² p_*(1−p_*)/ε²로 표본 크기를 계획할 수 있지만 희귀 불량·군집 시 정확 이항/Wilson 구간과 설계효과를 고려한다. 구간 근거: NIST/SEMATECH https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm . 실제 필요 표본수는 목표 위험 및 대상 불량률 미제공으로 not found.

### 6.4 V0 — 해석식 및 이벤트 타이머 자체검증(합성, 실측 아님)

구현 전 손계산 기준을 고정한다. 가상 입력 n=4, 최초 조인트 성공 p=0.98, 실패 조인트에 재작업 1회가 항상 성공, 공통 준비 h=12 s/수리품, 조인트당 수리 r=15 s/불합격 조인트. 독립 가정. 예상값:

$$
FPY=0.98^4=0.92236816,\quad E[M]=4(0.02)=0.08,
$$

$$
E[R]=12(1-0.92236816)+15(0.08)=2.13158208\ \mathrm{s/제품}.
$$

별도의 고정 이벤트 재생 입력: A 제품 네 위치 모두 최초 OK → R=0 s; B 제품 한 위치 최초 NOK, 나머지 OK, 준비 12 s, 승인 수리 15 s 및 합격 → R=27 s; C 제품 두 위치 최초 NOK, 공통 준비 12 s, 각각 15 s 및 합격 → R=42 s. 이 경우 합성 제품 FPY=1/3, 재작업 진입률=2/3, R_all=23 s/제품, R_rw=34.5 s/수리품. 이 수치는 외부 출처의 관측값이 아니라 위 정의와 지정한 인공 입력의 산술이다. 검증 조건은 결정론적 정수초 이벤트 결과의 일치, 시뮬레이터 틱 변경 및 상태 복원 후 동일 결과이다. 실제 구현을 실행한 결과는 not found. V0 통과는 현장 정확도의 증거가 아니다.

## 7. 라이브러리 등록 및 후속 수집안

권고 프로파일 이름: final_assembly.threaded_fastening_rework.v0. 기본 구현은 조인트별 상태/이력 및 유한 재시도를 우선하며, 단순 기대값은 분석 모드로 제공한다. 독립 품질 검사 또는 교정된 실측 계수가 없으면 physical_quality_validation=false로 표시하고 default 계수를 임의로 실측처럼 설정하지 않는다.

| 항목 | 권고 |
|---|---|
| 모델 종류 | conditional Bernoulli + semi-Markov reward/event model |
| 입력 단위 | N·m, rad, s, W, J, N, m, m³/s; 제품 및 위치 ID |
| 출력 단위 | 최초 합격률 %, 완료/실패 개수, s/제품, s/수리품, 자원 s, J/제품 |
| 필수 파라미터 | p_1, p_r 또는 전이행렬, 작업 및 수리시간 분포, 최대 시도수, 검사/수리 정책 |
| 검증 수준 | analytic_candidate; public_joint_trace_available; end_to_end_validation_pending |
| 결측 정책 | 누락 토크/조인트 식별/미완료를 OK로 바꾸지 않음. unknown 또는 승인된 검사 경로 |
| 범위 밖 정책 | 모델 불확실/재교정 상태로 표시, 안전 중요 체결은 실제 승인 절차 적용 |
| 재현성 | 데이터 DOI/버전/해시, 교정 ID, split manifest, seed, 모델 commit, 판정 계약 저장 |

위 표는 구현 제안이다. 실행 순서는 V0 수학/로그 자체검증 → V1 공개 조인트 데이터 보류 검증 → V2 현장 연결 데이터로 독립 검증. V2가 끝나기 전에는 연구 라이브러리에 구조 후보로만 등록하는 것이 타당하다. 검증 근거: https://doi.org/10.1057/jos.2012.20 .

### 7.1 확립·관행·논쟁의 구분

- 확립: 측정 토크-축력 시험 및 공구 반복성의 시험 절차, 최초 평가와 재작업 후 합격률의 구분, 조건부 확률 및 시간 보상식의 수학적 유도. https://www.iso.org/standard/27788.html ; https://www.iso.org/standard/63133.html ; https://www.iso.org/standard/71283.html
- 일반 실무/표준화된 표현: 공구 결과·토크/각도·식별자 기록, 제품별 체결 레시피 및 오류 분기. 실제 보급률은 not found. https://reference.opcfoundation.org/specs/OPC-40450-1/11.1 ; https://arxiv.org/html/2505.11925v1
- 조건부·논쟁/미확정: 최종 토크 합격이 실제 축력/결합 품질을 충분히 대변하는지, 정상성/독립성이 유지되는지, 수리 30초와 90초 중 무엇이 실제값인지. 사례에서 문제점이 제기되었으나 모든 공장의 결론으로 일반화할 수 없다. https://doi.org/10.3390/computers11040054 ; https://doi.org/10.3390/eng7100541 ; https://arxiv.org/html/2505.11925v1
- 미확인: 직접 공개된 완제품 완료·재작업 시간·교정불확도 전체 매칭 원자료, 독립 현장 계수와 수치 검증. not found.

## 8. 최종 권고–출처 대응표

| ID | 최종 권고 | 직접 근거 URL | 근거 및 잔여 한계 |
|---|---|---|---|
| M102-R01 | 조인트별 상태와 재작업 루프, 폐기/격리 흡수 상태를 구현 | https://doi.org/10.1016/j.jmsy.2020.07.019 ; https://doi.org/10.1016/j.cie.2011.09.004 | 확립된 생산 모델링 접근에서 유도. 구체적인 전이확률은 자체 계측 |
| M102-R02 | 제품 최초 합격과 재작업 후 합격 및 조인트 시도 합격률을 분리 | https://www.iso.org/standard/54497.html ; https://www.iso.org/standard/71283.html ; https://standards.iteh.ai/catalog/standards/iso/de204d64-3740-48c9-88f7-4518bbb436dd/iso-tr-22400-10-2018 | 표준 기반 분모 정의. 독립성은 검증 필요 |
| M102-R03 | 공구 파형과 제품·조인트·시도 ID, 완료/중단 시간을 연결 | https://reference.opcfoundation.org/specs/OPC-40450-1/10 ; https://reference.opcfoundation.org/specs/OPC-40450-1/11.1 ; https://reference.opcfoundation.org/specs/OPC-40001-101/10 | 산업 정보 모델. 실제 연결 로그는 구축 필요 |
| M102-R04 | 토크-축력 K는 실물 조건 시험으로 추정하고 자체 나사 형성 등에 전용하지 않음 | https://www.iso.org/standard/27788.html ; https://ntrs.nasa.gov/citations/19900009424 ; https://engineeringlibrary.org/reference/fastener-torque-nasa-design-manual | 물리 근사 및 범위. 대상품 K not found |
| M102-R05 | 공구 타입별 반복성, 독립 교정 및 불확도 기반 검사 | https://www.iso.org/standard/63133.html ; https://www.iso.org/standard/82325.html ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 | 표준 시험 및 판정 원리. 실제 교정값 not found |
| M102-R06 | 동일 확률·무한 재시도를 기본값으로 쓰지 않고 마모 및 제한 횟수를 반영 | https://arxiv.org/html/2505.11925v1 ; https://doi.org/10.1016/j.cie.2011.09.004 | 반복 열화 관측, 유한 루프 설계. 수리 p_r not found |
| M102-R07 | 재작업 30/90초를 분리된 민감도 조건으로만 사용하고 실측 재작업 시간을 확보 | https://doi.org/10.3390/eng7100541 | 실제 사례 내부 불일치; 검증된 범위 아님 |
| M102-R08 | PyScrew에서 파형과 체결 결과 대리지표 검증, 제품 출구 및 수리 로그는 별도 취득 | https://zenodo.org/records/16031381 ; https://arxiv.org/html/2505.11925v1 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s04_assembly-conditions-2.md | 부분 데이터 공개. 종단 간 매칭은 not found |
| M102-R09 | 누락 체결 및 이상 파형의 스트레스 검증을 보조 자료로 실시 | https://zenodo.org/records/4559556 ; https://arxiv.org/abs/2102.01409 ; https://zenodo.org/records/13878636 ; https://github.com/zhenyedl/Threaded-Fastener-Tightening-Anomaly-Dataset | 이상 시험 및 산업 파형 사례. 실측 재작업 시간이나 대표 불량률 아님 |
| M102-R10 | 불합격 기록도 전수 보존하고 독립 검사를 공구 라벨과 비교 | https://doi.org/10.3390/computers11040054 ; https://doi.org/10.3390/eng7100541 | 라벨 오분류·선택 편향 사례. 독립 참값 필요 |
| M102-R11 | 학습/보류 그룹을 제품·시간으로 분리하고 예측 오차 허용치를 용도에 맞게 미리 고정 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1057/jos.2014.30 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm | 검증 및 구간 추정 원리. 제안 계약은 아직 미실행 |
| M102-R12 | 체결/재작업 초와 유틸리티를 자원 모형에 연결하되 전력→품질의 보편 계수는 두지 않음 | https://arxiv.org/html/2505.11925v1 ; https://reference.opcfoundation.org/specs/OPC-40001-101/10 ; https://doi.org/10.1016/j.jmsy.2020.07.019 | 시간 및 측정 구조. 전달계수 not found |
