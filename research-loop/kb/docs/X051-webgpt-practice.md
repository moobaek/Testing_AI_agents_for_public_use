---
id: X051-webgpt-practice
question_id: X051
domain: quality-metrology-maintenance
source: webgpt-practice
title: 자기상관이 있는 공정의 관리도
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #28 — 센서가 연속적으로 비슷한 값을 내는 공정에서 허위 경보가 늘어나는 원인을 분리하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X051 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자기상관 공장 신호의 SPC: 현장의 관리계획, 계측 신뢰성, 감지기 검증과 정비 운영

조사 기준일: 2026-11-28. 대상: TAKT 공장 시뮬레이터 및 AMS의 운전상태·정보구간·패턴 감시 단계.

## 0. 조사 범위와 결론

기존 일반 조사 원문을 master에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md ; 읽은 blob SHA 109287185f44189e7142ddbd8587b35eff31173f). 그 문서는 이미 I–MR 분산 과소추정의 유도, AR/상태공간, EWMAST, ARL 논문 비교, 자체 Monte Carlo 실험, TE 공개 데이터 및 기본 판정 계약을 다룬다. 본 보고서는 그 실험과 문헌 표를 복제하지 않고, 관리계획과 실제 벤더 기능, 개정 표준, 공개 산업 사례, 계측 표준물, 경보 운영 및 정비 시간 회계에 초점을 맞춘다. 질문의 NIST와 ISO seed는 예외적으로 다시 확인한다.

**결론: 보정 관리도 자체를 하나 더 만드는 것보다, 승인된 정상 기준과 데이터 수집 계획, 감지 통계량, 운영 경보, 독립 품질 확인, 정비 작업을 서로 다른 버전 관리 대상으로 두는 것이 현장 관점의 핵심이다.**

- [확립/표준 범위] 정상 자기상관 공정에 일반 독립 표본 관리도를 그대로 적용하지 않는다. ISO 7870-9는 시계열 예측 오차 감시와 상관을 반영한 직접 한계 조정을 모두 다룬다. 하나의 관리도가 모든 공정에서 우월하다는 규정은 확인되지 않았다. https://www.iso.org/standard/69641.html ; https://standards.theiteh.com/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020
- [실무/지침] 관리도 신호는 특수 원인 조사에 사용한다. ASTM E2587-25는 관리도 자체를 공정 입력 조절기로 쓰는 것을 권장하지 않는다. 실제 정비나 제어에는 별도의 반응 계획이 필요하다. https://store.astm.org/standards/e2587
- [실무/벤더] Minitab의 EWMA는 과거 평균과 표준편차를 명시적으로 고정할 수 있으나 미입력 시 현재 자료에서 추정한다. 따라서 화면에서 관리도가 만들어졌다는 것만으로 Phase II 기준이 봉인되었다고 볼 수 없다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/perform-the-analysis/ewma-options/enter-historical-parameters/
- [실무/산업 표준] SEMI E134는 수집 계획, E10은 장비 시간 상태 및 RAM, E79는 생산성 측정의 서로 다른 경계를 제공한다. 이 세 가지를 연결하여 감지 성능과 생산능력 손실을 함께 측정하되 통계적 경보를 정비 명령과 동일시하지 않는다. https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity
- [조건부/미확인] 실제 양산 반도체 장비에서 자기상관 강도 × 이동 크기 × 기준 추정 오차를 통제하여 관리도별 ARL·검출 지연·정비 생산손실을 동시에 공개한 비교 자료: **not found**. 벤더의 총 경보 건수, 합성 예제, 이론 ARL을 양산 오경보율로 바꾸어 읽지 않는다.

가정: 연속 수치 신호와 제품별 계측값을 대상으로 하며, 개별 신호가 정상 운전상태 안에서 일정 간격의 약정상 시계열로 근사될 수 있는 경우를 우선한다. 레시피 단계 및 가동 모드 전환은 정상 동역학의 일부일 수 있다. 실제 프로젝트의 신호별 원자료, 검사 간격, 허용 응답시간, 정비 단가, 계측기 사양은 전달되지 않았으므로 아래의 도입 수치와 스키마는 제안이지 현장 측정치가 아니다. 내부 공장 브리프의 AMS 상태별 분석과 고장 주입 평가를 적용 맥락으로만 사용한다.

근거 표기: [표준]은 발행기관의 공개 범위/조항, [실무]는 공식 제품 문서 또는 공인 지침, [사례]는 발표자가 보고한 사례(독립 재현 여부 별도), [유도]는 명시 가정하의 수학적 계산, [제안]은 우리 구현·시험 계약이다. 유료 표준의 보이지 않는 본문까지 읽었다고 주장하지 않는다.

## 1. 표준 지도: 무엇을 어느 표준으로 결정할 것인가

### 1.1 관리도, 검사계획, 계측, 정비의 역할 분담

| 발행기관 / 문서 / 발행년·판 | 확인된 범위 | TAKT에 적용할 항목(제안) | 원문 URL |
|---|---|---|---|
| ISO/TC 69/SC 4, ISO 7870-1:2019 | 관리도 일반 지침. 2026년 후속 AWI는 개발 중 | 관리도 선택 이유를 기록하되 개발 중인 판을 발행 규정으로 취급하지 않음 | https://www.iso.org/committee/49774/x/catalogue/p/0/u/1/w/0/d/0 ; https://www.iso.org/standard/94797.html |
| ISO 7870-2:2023 | Shewhart 계열 관리도 | 독립 또는 상관 처리를 검증한 입력의 기준 비교기 | https://www.iso.org/standard/78859.html |
| ISO 7870-4:2021 | CUSUM 의사결정 및 감시. 2026년 정기 검토 중 | 목표 이동량, 참조값, 판정한계, 초기화의 정의 | https://www.iso.org/standard/74101.html |
| ISO 7870-6:2024 | 평균 이동 감시를 위한 EWMA; 비용이 크거나 검사에 시간이 걸리는 상황도 범위에 포함 | 작은 이동 감지 후보, 표본 비용·지연 평가 | https://www.iso.org/standard/83852.html |
| ISO 7870-9:2020 | 정상 과정용 관리도. ISO 공식 페이지에서 2026년 재확인되어 현행 판임을 확인 | 자기상관 경로의 중심 표준 | https://www.iso.org/standard/69641.html |
| ISO 22514-7:2026, 제3판(9월) | 계측 시스템/계측 과정의 적합성 검증, CMS/CMP 및 QMS/QMP. 불확도 합성 접근 | 새 계측기, 검사방법 변경 및 기준 결과의 적격성 확인 | https://www.iso.org/standard/89276.html |
| ISO 10012:2026, 제2판(2월) | 측정 결과의 유효성과 신뢰성을 위한 관리체계. 2003판 대체 | 계측기·측정 과정·교정 버전의 승인 | https://www.iso.org/standard/10012 |
| ASTM E2587-25, Committee E11, Subcommittee E11.30 | SPC의 평가·개선·감시 단계와 특수 원인 조사 | 정상 기준 승인, OCAP(out-of-control action plan), 변경관리 | https://store.astm.org/standards/e2587 |
| AIAG & VDA SPC Manual, SPCAV-1, 2026-07-01, 제1판 | 자동차 공급망 공동 SPC 체계, 제어 계획과 실제 모니터링을 연계하고 관리도 선택 지침 확대 | 검사 계획 객체와 감지기 설정 객체의 관계 저장 | https://www.aiag.org/training-and-resources/manuals/details/spcav-1 ; https://www.aiag.org/about-aiag/newsroom/articles/2026/07/01/international-cooperation-for-higher-quality--vda-and-aiag-publish-joint-standard-for-statistical-process-control-in-the-automotive-industry |
| SEMI E134-1225 (2025-12) | 장비 event/exception/trace 수집 계획 및 수집으로 인한 성능 저하 통지 | 수집 주기 변경·결측·부하를 독립 개입으로 기록 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management |
| SEMI E10-0422 (2022-04), E79-0422 (2022-04) | 장비 RAM/utilization 및 장비 생산성·OEE | 정비 중 생산불능 시간과 품질 결과의 장부 분리 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |

[표준] 2026년에 ISO 22514-7과 ISO 10012가 개정되었고 AIAG와 VDA의 공동 SPC 매뉴얼이 출간되었다. 이전 판의 수치를 최신 판의 조항으로 옮기는 것은 금지한다. 공동 매뉴얼의 자기상관별 ARL 표, VDA 5 최신판 및 VDI/SAE의 동일 질문에 대한 독립 정량 성능 비교, ISO 22514-7:2026의 CMS/CMP 합격 한계 전문: **not found**. 이 조사에서 AIAG/VDA 및 ISO 유료 전문은 확보하지 않았다. ISO/TC 69, ASTM, AIAG/VDA, SEMI 공식 카탈로그 및 공개 범위까지 확인했다(위 URL).

### 1.2 ASTM의 단계와 데이터 개수: 숫자를 잘못 옮기지 말 것

[표준 공개 조항] ASTM E2587-25 §4.4.1–4.4.3은 과거 자료를 평가하는 A, 계산한 한계를 이용해 개선하는 B, 안정화 이후 감시하는 C를 구분한다. 과거 평가 단계의 수치 데이터는 가급적 100개 이상이며, 부분군에 한 관측뿐이면 최소 30개, 계수형은 20–25개 부분군을 제안한다. 이후에는 원인 조사와 합의된 변경에 따라 한계를 갱신한다. A+B를 Phase I으로 부르는 경우도 설명한다. https://store.astm.org/standards/e2587 (ASTM, 2025, 공개 Significance and Use).

[실무] Minitab의 Moving Range Chart 문서는 100개 관측을 권장하고, 시간순·적절한 등간격·비상관 관측을 요구하며, 자료가 부족하면 한계가 잠정적이라고 안내한다. 예시 간격은 시간당·교대당·일별이지만 실제 주기는 발견하려는 변화에 맞게 결정하도록 한다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/variables-charts-for-individuals/moving-range-chart/before-you-start/data-considerations/

[해석] 30개나 100개가 상관된 데이터에서 AR 모수의 신뢰성 또는 ARL 합격을 보장하는 것은 아니다. 예를 들어 정규 AR(1)의 큰 표본 평균 분산 근사에서 독립 정보량은 $n_{\mathrm{eff}}\simeq n(1-\phi)/(1+\phi)$다. 이 식은 평균에 대한 근사일 뿐 AR 모수 추정의 보편 자유도가 아니다. 기존 일반 보고서의 유도와 ISO 7870-9의 ACF 관련 공개 예를 참조한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md ; https://standards.theiteh.com/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020

[제안] 정상 관측수, 실제 감시시간, 독립 생산 run 수, 제품/레시피별 표본수, 보류 정상 평가량을 별도로 기록한다. 한계의 확정 조건은 개수와 독립 검증 양쪽을 요구한다.

## 2. 현장의 샘플링·데이터 수집: 경보 시점에 알 수 있는 것만

### 2.1 데이터 수집 계획과 레시피 문맥

SEMI 공식 정보·제어 표준 목록은 장비 모델/메타데이터(E120/E125/E164), 추적(E90/E157), 데이터 품질(E151/E160), APC 인터페이스(E133), 수집 관리(E134)를 별도로 열거한다. E134-1225의 공개 범위에는 명명된 collection plan, 이벤트·예외·추적 데이터, 수집 실행 상태기계, 장비 성능이 공급자 기준 미만일 때의 통지 및 즉시 요청 방식이 포함된다. https://www.semi.org/en/products-services/standards/information_and_control ; https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management

[제안] AMS 정보구간이 바꾸는 것은 물리 계산 주기가 아니라 수집·분석 계획이다. 다음 세 시계는 구분한다.

| 시계/경계 | 정의와 단위 | 실제 기록 규칙 |
|---|---|---|
| 물리 시간 | $t_{\mathrm{sim}}$, 초 | 내부 적분/이벤트 시간 |
| 샘플 시간 | $t_j$, 초; $\Delta_j=t_j-t_{j-1}$ | 유효 신규 측정에만 증가하는 관측 번호 j |
| 사용 가능 시간 | $a_j$, 초 | 통신·분석·검사 완료 뒤 결과가 감지기에 도착한 시각 |
| 경보/조치 시간 | $T_a,T_{\rm work},T_{\rm release}$, 초 | 최초 통계 신호, 조사/정비 시작, 생산 재개 분리 |

위 데이터 계약은 SEMI의 명명된 수집 계획 및 NIST 제조 시험장 수집·큐레이션 구조를 바탕으로 한 제안이다. https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://doi.org/10.6028/NIST.AMS.200-2

한 데이터 레코드의 값이 여러 계산 틱에 유지되어도 독립 표본 수를 늘리지 않는다. 불규칙 샘플은 실제 경과시간을 기록하고, 평균화·다운샘플링·결측 보간의 종류와 지연을 남긴다. 모드별 관리도는 사전에 알고 있는 레시피 단계와 운전상태만을 입력으로 삼는다. 자동 변경의 신호는 사전에 승인된 상태 전이 규칙이어야 한다. [제안; 근거: Minitab 시간순/등간격 지침, SEMI 추적 목록, Emerson의 운전 상태에 맞춘 alarm design] https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/variables-charts-for-individuals/moving-range-chart/before-you-start/data-considerations/ ; https://www.semi.org/en/products-services/standards/information_and_control ; https://www.emerson.com/en/automation-systems/deltav/deltav-operations-management-software/deltav-agileops

### 2.2 샘플 간격을 늘리는 방법의 장단점

[유도/예시] 일정 간격 $\Delta$의 정상 AR(1)에서 인접 상관 $\phi$인 신호를 m개마다 읽으면 상관은 $\phi^m$이다. 센서 간격이 1초이고 $\phi=0.85$인 가상의 신호를 5초, 10초마다 읽으면 각각 약 0.444, 0.197이다. 그러나 주기 검사의 임의 위상에서 고장이 지속시간 $\ell$초 동안만 존재하고 그 구간의 모든 표본을 완벽하게 판정한다는 단순 가정 아래, 표본을 한 번이라도 만날 확률은

$$P_{\rm sample}=\min(1,\ell/\Delta),\quad \ell>0,\ \Delta>0.$$

따라서 지속시간 2초에 5초 간격이면 40%, 10초 간격이면 20%이다. 이는 감지기의 검출률이 아니라 검사 기회에 대한 상한인 유도값이다. 모델을 사용한 조기 감지나 연속 센서, 비균등 고장 위상, 표본 처리 지연은 이 단순식의 적용 밖이다. 근거(샘플 주기와 상관의 실무적 관계): https://www.iso.org/standard/69641.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/variables-charts-for-individuals/moving-range-chart/before-you-start/data-considerations/

[제안] 원시 trace는 보존하고, 각 경보 후보가 실제로 언제 새 정보에 접근했는지 기록한다. 샘플 수 단위의 ARL이 동일해도 1초와 10초 감시 정책은 서로 다른 운영 성능이므로 시간 지표로 변환한다. 산업 전반에 적용할 최적 $\Delta$, 허용 ACF 임계값, 센서 부하 비용곡선: **not found**. E134의 성능 저하 통지 기능은 수집 부하를 무한히 작다고 가정해서는 안 된다는 설계 근거이지 부하량 수치의 근거는 아니다.

### 2.3 정상 기준과 가용 데이터의 계약

[제안] 시각 t에서 실제 사용할 수 있는 정보 집합은

$$\mathcal F_t=\sigma(\{y_j,a_j\le t\},\{\text{시각 }t\text{까지 알려진 recipe, mode, commands}\}).$$

예측은 현재 측정이 들어오기 직전의 정보로 하고, 현재 값이 도착한 후 신호를 계산한다. 기준계측 결과가 10분 뒤에 돌아오면 그 결과를 10분 전 탐지 입력에 넣지 않는다. 오프라인 fault label, 숨겨진 물리 상태, 후속 검사결과는 평가 전용. 스무딩 결과를 온라인 innovation으로 바꾸어 읽지 않는다.

기준에는 최소한 model/fit dataset ID와 종료 시각, 데이터 수집 계획 ID, 센서/계측 교정 ID, 레시피·장비·운전상태, 단위, 샘플 간격, 적격 표본, 제외 사유, 초기화, 경보 설정 및 승인자/버전/해시를 넣는다. 근거: Minitab 과거 모수 입력 방식, NIST 제조 데이터 관리 보고서, AIAG/VDA 제어계획 연계. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/perform-the-analysis/ewma-options/enter-historical-parameters/ ; https://doi.org/10.6028/NIST.AMS.200-2 ; https://www.aiag.org/training-and-resources/manuals/details/spcav-1

## 3. 실제 벤더가 구현하는 경로와 수식

아래는 구현 인터페이스의 상호 비교를 위한 최소 수식이다. 일반 보고서의 세부 유도 및 대규모 Monte Carlo 표를 반복하지 않는다. $x_t$는 관측 물리량(예: nm, °C), $\mu$는 정상 평균(같은 단위), $\sigma_x$는 주변 표준편차(같은 단위), $\phi$는 무차원 AR 계수, $\epsilon_t$는 혁신 오차, $\sigma_e$는 혁신 표준편차이다. t는 신규 관측의 순번이다.

### 3.1 SAS/QC: 원신호와 1-step 예측을 같이 표시

[실무] SAS/QC 13.2 및 14.1 User's Guide의 자기상관 예에서는 ARIMA로 모형을 적합하고 1-step forecast를 별도 결과로 저장한 뒤 SHEWHART의 trend 기능으로 예측 오차와 예측 수준을 표시한다. SAS는 자기상관을 제거한 오차에 Shewhart, EWMA, CUSUM을 적용하는 경로를 소개한다. https://support.sas.com/documentation/cdl/en/qcug/67522/HTML/default/qcug_shewhart_sect556.htm ; https://support.sas.com/documentation/cdl/en/qcug/68161/HTML/default/qcug_shewhart_sect509.htm

[구현식] 정상 AR(1):

$$x_t-\mu=\phi(x_{t-1}-\mu)+\epsilon_t,\quad |\phi|<1,$$
$$\hat x_{t|t-1}=\hat\mu+\hat\phi(x_{t-1}-\hat\mu),\qquad r_t=x_t-\hat x_{t|t-1},\qquad u_t=r_t/\hat\sigma_e.$$

여기서 hat이 붙은 값은 승인된 Phase I 추정치, $r_t$는 물리 단위, $u_t$는 무차원이다. 모수가 맞고 혁신이 정규 독립인 경우의 잔차 관리도 후보는 $|u_t|>L$. 원신호와 예측값을 같이 표시해 낮은 잔차가 안전한 절대 수준을 의미하는지 별도로 확인한다. 실제 구현은 SAS 문서와 ISO 7870-9를 참고하되 Phase II에서 재적합하지 않는다. https://standards.theiteh.com/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020

### 3.2 Minitab: 과거 모수·평활·초기화 옵션을 저장하라

[실무] Minitab은 ARIMA 분석에서 residual ACF/PACF, 분포 및 잔차-적합값·순서 그림을 제공한다. ARIMA 잔차에 시간 의존성이 남는다면 모형을 재검토하는 진단 수단이다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/time-series/how-to/arima/perform-the-analysis/select-the-graphs-to-display/

EWMA와 CUSUM의 간단한 온라인 정의(단일 표준화 관측 $u_t$):

$$z_t=(1-\lambda)z_{t-1}+\lambda u_t,\quad z_0=0,\quad 0<\lambda\le 1,$$
$$v_t=(1-\lambda)^2v_{t-1}+\lambda^2,\quad v_0=0,\quad |z_t|>L\sqrt{v_t}.$$

$v_t$는 독립 단위분산 입력에서의 통계량 분산(무차원), $\lambda$는 평활계수, L은 무차원 한계 배수. 직접 raw EWMA를 쓰려면 상관을 포함한 분산으로 바꾸고 ARL을 재보정한다. 정상 AR(1), $a=1-\lambda$의 장기 분산 예:

$$\operatorname{Var}(Z_\infty)=\sigma_x^2\frac{\lambda}{2-\lambda}\frac{1+a\phi}{1-a\phi}.$$

$Z$는 원신호 단위, 분산은 제곱 단위. 독립식보다 표준편차가 증가하거나 감소할 수 있다. 위 식은 AR(1) 무한 길이 근사로 일반적인 모든 시계열에 대한 식이 아니다. 근거: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/methods-and-formulas/ewma-chart/ ; https://www.iso.org/standard/83852.html ; https://www.iso.org/standard/69641.html

양측 tabular CUSUM의 양수 표시 방식:

$$C_t^+=\max(0,C_{t-1}^++u_t-k),\quad C_t^-=\max(0,C_{t-1}^--u_t-k),\quad C_0^\pm=0,$$
$$T=\inf\{t\ge1:\max(C_t^+,C_t^-)>h\}.$$

$h$는 판정 간격, $k$는 허용 slack, $C^\pm,h,k$는 모두 무차원. 정규 독립 혁신에서 목표 평균 이동 $\delta$를 표준편차 단위로 둘 경우 $k=\delta/2$가 출발 후보이다. 벤더별 하측 CUSUM을 음수로 표시하는 관례가 달라도 판정 방향을 일치시킨다.

| 설정 | 확인된 실제 옵션/기본값 | 프로젝트 계약 |
|---|---|---|
| Minitab CUSUM | tabular 기본, h=4, k=0.5, FIR 초기 반응 옵션 | h=5 등 다른 교재 값과 동일하다고 가정하지 않음; FIR 유무별 재시험 |
| Minitab EWMA | Test 1 한계배수 기본 3; 가중치 및 표준편차 선택 | 평활·한계·초기 분산 구현을 함께 versioning |
| Minitab EWMA Parameters | 과거 평균/σ가 없으면 데이터로 추정하며, 하나만 넣으면 다른 것은 추정 | 평균과 σ 둘 다 승인한 기준으로 전달 |
| Minitab CUSUM Parameters | 과거 표준편차 입력 가능 | 현재 스트림에서 σ를 다시 얻지 않도록 명시 |
| Minitab stages | 일반적으로 단계마다 중심과 한계 재계산 | 사후 개선 시각화와 온라인 감지기의 경계 분리 |

행별 출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/cusum-chart/methods-and-formulas/methods-and-formulas/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/methods-and-formulas/ewma-chart/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/perform-the-analysis/ewma-options/enter-historical-parameters/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/cusum-chart/perform-the-analysis/cusum-options/enter-historical-parameters/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/cusum-chart/perform-the-analysis/cusum-options/define-stages/

### 3.3 JMP: 'Residuals Chart'라는 명칭의 차이

JMP 19.2 공식 도움말(2026년 공개 버전)의 EWMA Residuals Chart는 관측과 직전 EWMA의 차 $r_t=x_t-Z_{t-1}$를 그린다. 한계는 잔차 표준편차의 ±3배이며, 이 그림을 계절성/자기상관 진단에 사용할 수 있다고 설명한다. 필요하면 시계열 모형을 적합한 뒤 그 모형 잔차를 관리하라고 안내한다. 따라서 JMP의 이 특정 residual 메뉴를 클릭하는 것과 정상 AR/칼만 innovation의 백색화는 같은 동작이 아니다. https://www.jmp.com/support/help/en/19.2/jmp/residuals-chart.shtml

[제안] 관리도 library에서 residual_type을 EWMA_previous, AR_one_step, state_innovation으로 구별한다. 동일한 원신호에서 이름만 바꾼 관리도는 별개의 검출기라고 인정하지 않는다.

### 3.4 MathWorks: 상태공간 기반 감지와 물리 파라미터 감시

MathWorks Predictive Maintenance Toolbox의 Fault Detection Using an Extended Kalman Filter는 DC 모터 마찰(감쇠) 계수 추정의 변화로 고장을 감지하는 재현 가능한 시뮬레이션 예다. 모터의 각속도 $\omega$ [rad/s], 관성 $J$ [kg·m²], 감쇠계수 $c$ [N·m·s/rad], 입력 토크 $u$ [N·m]에 대해

$$\dot\omega=(u-c\omega)/J,\quad \dot c=0.$$

정상 마찰과 시뮬레이터에서 인위적으로 변한 마찰을 대비한다(고장은 예제 시작 10초 후 주입). 실제 공장의 ARL 측정 사례가 아니라 벤더의 상태 추정 예제다. https://www.mathworks.com/help/predmaint/ug/Fault-Detection-Using-an-Extended-Kalman-Filter.html

일반적인 선형 상태공간 감지기는 다음과 같이 정리할 수 있다.

$$s_t=A s_{t-1}+B a_t+w_t,\quad y_t=H s_t+v_t,\quad
\nu_t=y_t-H\hat s_{t|t-1},\quad S_t=H P_{t|t-1}H^\top+R.$$
$$P_{t|t-1}=A P_{t-1|t-1}A^\top+Q,\quad
K_t=P_{t|t-1}H^\top S_t^{-1},\quad
\hat s_{t|t}=\hat s_{t|t-1}+K_t\nu_t.$$

$s$는 물리 상태 벡터, $a$는 당시 알려진 제어 입력, $w,v$는 과정·관측 잡음, $Q,R$은 각각 상태·관측 공분산, $A,B,H$는 단위 변환을 포함하는 계수, $P$는 상태 추정오차 공분산, $\nu$는 관측과 같은 단위, $S$는 혁신 공분산. 스칼라에서는 $u_t^{\rm chart}=\nu_t/\sqrt{S_t}$, 벡터에서는 Cholesky 표준화로 무차원화한다. 상태 갱신은 허용하되, 고장 감지용 정상 파라미터/한계와 온라인으로 추정하는 물리 고장 지표를 다른 객체로 유지한다. 이 식은 선형/가우스 근사일 때의 요약이며 비선형 예제와 동일한 정확도를 주장하지 않는다. 근거: https://www.mathworks.com/help/predmaint/ug/Fault-Detection-Using-an-Extended-Kalman-Filter.html ; https://se.mathworks.com/help/predmaint/ug/Fault-Detection-Using-Data-Based-Models.html

[실무/조건부] MathWorks의 데이터 기반 고장 감지 예제는 정상 자료로 식별한 모델을 별도의 검증 자료에서 예측 및 잔차로 검사한 다음, 고장 시스템 변형의 오차와 상관을 관찰한다. 시뮬레이션에서는 25-step=0.1초 앞 예측의 첫 검증 실험 적합도가 85%를 넘었다고 표시한다. 이 적합도는 분류 정확도나 false-alarm rate가 아니다. 온라인 적응은 별도 진단 경로로 소개된다. https://se.mathworks.com/help/predmaint/ug/Fault-Detection-Using-Data-Based-Models.html ; https://uk.mathworks.com/help/predmaint/ug/Fault-Detection-Using-Data-Based-Models.html

[제안] 적응 모델이 유용한 경우에도 정상 기준을 계속 적응시키면 고장을 정상으로 흡수할 수 있으므로, 봉인된 정상 모델과 마찰·마모 등 적응 진단 모델의 출력과 권한을 분리한다.

## 4. 정량 근거: 벤더가 보고한 숫자와 부족한 현장 비교

### 4.1 SAS의 화학 공정 예: 실제 운영 도구에 문서화된 강한 상관

SAS Institute, SAS/QC 14.1 User's Guide, The SHEWHART Procedure (2015년경 공개 문서)의 Chemical 예제는 관측 100개를 사용한다. 앞선 판의 각주는 Montgomery & Mastrangelo (1991)의 그림을 본뜬 값이라고 밝힌다. 따라서 독립된 실제 화학 공장의 원시 측정 기록으로 간주하지 않는다. https://support.sas.com/documentation/cdl/en/qcug/68161/HTML/default/qcug_shewhart_sect508.htm ; https://support.sas.com/documentation/cdl/en/qcug/63922/HTML/default/qcug_shewhart_a0000003928.htm

| 진단 항목 | 문서 예제의 결과 |
|---|---:|
| lag-1 ACF | 0.830 |
| lag-2 ACF | 0.718 |
| lag-3 ACF | 0.619 |
| 추정 AR(1) 계수 | 0.84694 |
| 해당 계수 표준오차 | 0.05221 |
| 추정 MU | 85.28375 |
| MU 표준오차 | 2.32973 |

수치 출처: https://support.sas.com/documentation/cdl/en/qcug/68161/HTML/default/qcug_shewhart_sect509.htm ; https://support.sas.com/documentation/cdl/en/qcug/66857/HTML/default/qcug_shewhart_sect556.htm

[유도, 발표 성능 아님] 위 예제 수준의 $\phi=0.84694$를 진짜 정상 Gaussian AR(1) 계수라고 가정하면, MR을 사용한 정상 한계는 주변 σ 기준 $3\sqrt{1-\phi}\simeq1.174$에 불과하다. 한 점의 양측 초과 확률은 $2[1-\Phi(1.174)]\simeq0.241$이다. 즉 동일한 주변 σ에 대한 독립 정상 3σ 점 확률 약 0.0027과 크게 다르다. 이 값은 SAS 원시자료의 실측 경보율이나 최초 경보 ARL이 아니다. 일반 보고서의 MR 유도와 SAS의 계수를 합성한 계산이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md ; https://support.sas.com/documentation/cdl/en/qcug/68161/HTML/default/qcug_shewhart_sect509.htm

추정 불확실성의 의미: 예제 계수의 대략적 Wald 구간 $\hat\phi\pm1.96 SE$는 [0.745, 0.949]이다(모수의 근사 정규성 가정). 실제 Phase II 성능의 신뢰구간이 아니다. 참 계수와 $\hat\phi$가 다를 경우, 정상 평균을 알고 있다는 단순 가정에서

$$r_t=\epsilon_t+(\phi-\hat\phi)(x_{t-1}-\mu),\quad
\operatorname{Var}(r_t)=\sigma_e^2+(\phi-\hat\phi)^2\sigma_x^2.$$

정상 평균까지 틀리면 평균 편향은 $(1-\hat\phi)(\mu-\hat\mu)$가 된다. 표준오차가 작아 보이더라도 정상 잔차 상관과 실제 오경보를 확인해야 한다는 유도이다. 실제 화학 공정에서 기준 추정 오류별 false-alarm 및 detection-delay 결과: **not found**.

### 4.2 벤더의 ARL 테이블: 독립 조건의 기준값과 사용 경계

SAS Institute, SAS/QC User's Guide, Designing a Cusum Scheme, Table 6.4(구판 HTML)에서 제공하는 양측 V-mask CUSUM ARL 예를 일부 발췌해 비교한다. 대상은 표준화 평균 이동 $\delta$이며, 상관된 원시 관측에 대한 실측 표가 아니다. 아래 숫자의 단위는 표본 수이다. https://support.sas.com/documentation/cdl/en/qcug/63922/HTML/default/qcug_cusum_a0000000303.htm

| h | k | δ=0 (ARL0) | δ=.25 | δ=.5 | δ=1 | δ=2 |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | .25 | 38.54 | 24.71 | 13.20 | 6.06 | 2.93 |
| 8 | .25 | 368.39 | 83.63 | 28.76 | 11.39 | 5.21 |
| 10 | .25 | 1035.75 | 124.55 | 36.71 | 14.06 | 6.36 |

이 표는 h를 높여 정상 오경보 위험을 낮추는 대가로 작은 이상을 늦게 감지한다는 수치적 기준을 제공한다. 단, Minitab tabular의 다른 k 또는 FIR 조건과 바로 같다고 가정하지 않는다. 같은 하이퍼파라미터 이름이라도 chart type, 초기화, 양측/단측을 고정하고 실제 구현을 검증해야 한다.

[정의/유도] 최초 신호 시점 $T=\inf\{t\ge1:S_t\notin A_0\}$에서 $S_t$는 관리 통계량, $A_0$는 승인된 비경보 영역이다.

$$\mathrm{ARL}_0=E_0[T]=\sum_{n=0}^\infty P_0(T>n),\qquad
\mathrm{ARL}_\delta=E_\delta[T].$$

두 번째 값은 시작 시점부터 이동이 있다는 zero-state 조건의 정의이다. 운전 중 이동이 $\tau$에서 일어났다면 선행 오경보가 없다는 조건에서 $D=T-\tau+1$ 또는 그 제한 평균·검출률을 별도 계산한다. 점별 독립 확률 p인 단순 Shewhart에 한해 $T$는 기하분포로 ARL=1/p이다. EWMA, CUSUM, 자기상관 raw chart에 이를 무조건 적용하지 않는다. 근거: SAS ARL 설계표와 NIST 비교 연구의 ARL 기준. https://support.sas.com/documentation/cdl/en/qcug/63922/HTML/default/qcug_cusum_a0000000303.htm ; https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data

[제안/단위 예] 위 h=8, k=.25의 독립 조건 ARL0 368.39는 1초 간격이면 약 6.14분, 60초 간격이면 약 6.14시간에 해당한다. δ=.5의 ARL1 28.76은 각각 28.76초 및 28.76분이다. 고정 간격·즉시 결과·처음부터 이동이라는 조건의 단순 환산이다. 실제 반도체 설비의 허용 정비 빈도가 이 정도라는 뜻은 아니다.

### 4.3 NIST 비교 연구 및 ISO 수치의 확인 범위

| 자료 | 확인된 정보 | 확보 못한 정보 |
|---|---|---|
| Nien F. Zhang (1999), Comparisons of Control Charts for Autocorrelated Data, NIST 서지상 Journal of the American Statistical Association | 원신호 EWMAST/X와 잔차 CUSUM/EWMA의 ARL 비교를 명시. 잔차 X의 검출력이 낮을 수 있고 모델링 노력이 필요하다고 초록에 밝힘 | 해당 논문의 정확한 상관별·이동별 ARL 원표, 권/호/페이지, DOI: **not found**. https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data |
| Nien F. Zhang (2003), A Study on the Variance Estimation for a Stationary Process in SPC, Proceedings of the American Statistical Association (NIST 서지) | 정상 과정의 분산 추정 방법을 MSE 기준으로 비교한다는 목적 | 추정기별 수치와 관리도 ARL 변환 표: **not found**. https://www.nist.gov/publications/study-variance-estimation-stationary-process-spc |
| ISO/TC 69/SC 4 (2020), ISO 7870-9 | 공개 미리보기 목차에서 §4.2 잔차, §4.3.1 수정 EWMA, §4.3.2 수정 CUSUM, §4.4 비교, §5 변동 감시, 정보 부속서 B의 전통 관리도 성능을 확인 | Annex B 전체 정량 표: **not found**. https://www.iso.org/standard/69641.html ; https://cdn.standards.iteh.ai/samples/69641/6a0cf9ea075e4a13b0f7a443f0857627/ISO-7870-9-2020.pdf |
| ISO 7870-9 공개 색인 | 수정 EWMA의 초기 선택값 λ=.2, L=2 또는 3 및 ACF 산정의 대략적인 경험칙 N≥50, k≤N/4 확인 | 이 값이 특정 공장 ARL을 만족한다는 실측 보증: **not found**. https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 |

NIST 지정 seed는 실제 페이지를 다시 열어 서지를 확인했다. iTeh 지정 URL은 검색 색인에서 관련 내용을 얻었으나 직접 열기 실패; ISO 공식 등록 페이지와 미리보기 PDF의 추출 텍스트를 함께 확인했다. PDF 화면 캡처도 시도했으나 cache miss였다. 기존 보고서에 있는 논문 수치와 자체 실험을 이 NIST 논문이나 ISO 표의 수치로 재표기하지 않는다.

### 4.4 반도체 양산 FDC 사례: 현장 알람 수와 ARL의 차이

[사례/벤더 발표] Tom Ho(BISTel America)와 Stewart Chalmers, 2018, “Dynamic Fault Detection: Utilizing AI and IoT to revolutionize manufacturing,” Solid State Technology 61(7), pp. 27–29, Table 1 및 etcher 사례. https://www.semiconductor-digest.com/wp-content/uploads/2020/02/Oct-2018.pdf

| 발표자의 비교 항목 | 기존 FDC | DFD full-trace 방식 |
|---|---:|---:|
| 모델 생성, recipe/tool당 | 1–2주 | 1일 미만 |
| 모델 검증·미세조정, recipe/tool당 | 2–3주 | 1주 미만 |
| 대표 총 경보 수, chamber-day당 | 100–500 | 50 미만 |
| 센서 커버리지 | 50–60% | 기본 100% |
| trace 구간 커버리지 | 20–40% | 100% |

같은 발표의 etcher Match_LoadCap 사례에서는 요약통계 선택에 따라 과다 경보 또는 무경보가 나타났고, 제안 방식은 recipe step 3의 한 웨이퍼 문제를 한 경보로 표시했다고 보고한다. 이는 공급자의 산업지 발표이며 무작위 대조 검증이나 자기상관별 ARL 시험이 아니다. 독립 참값의 종류·정상 chamber-day의 정확한 분모, 오류율, 이동량, 추정오차, 표본 간격, 신뢰구간 및 원시 데이터: **not found**. 보고된 경보 건수 감소를 오경보율 감소, 수율 증가 또는 동일 위험의 검출 지연 개선으로 환산하지 않는다. PDF 추출 문장과 표는 확보했지만 스크린샷은 접근 실패했다.

[제안] AMS에서 비교할 대상은 trace 수준의 모델과 제품별 요약 관리도의 서로 다른 역할이다. 레시피 단계의 짧은 이상을 놓치지 않는지, 장비/제품/센서 커버리지가 동일한지, 모델 관리에 사람이 얼마나 투입되는지를 평가한다. 이 사례의 범위는 장비·공정·기간을 넘어 일반화하지 않는다.

### 4.5 근거의 정량 공백을 명시

| 요구 항목 | 현장/표준/벤더에서 확보한 결과 | 엄밀한 동일 조건 비교 |
|---|---|---|
| 자기상관 강도 | SAS 예제 ACF와 AR 계수 | 여러 실제 공장의 상관 강도별 ARL0 및 FAR: **not found** |
| 이동 크기 | SAS CUSUM의 독립 조건 ARL 표 | 실제 공장 상관과 물리 이동량을 함께 통제한 지연 표: **not found** |
| 기준 추정 오차 | SAS 예제 SE, 벤더 잔차 진단과 기준값 옵션 | 실제 공장 추정 오차별 ARL0/ARL1, 참값·정비 라벨 동시 자료: **not found** |
| 벤더 운영 성과 | BISTel 경보량·커버리지·구성 기간 | 독립 평가자가 동일 오경보 예산으로 비교한 원자료: **not found** |

따라서 일반 조사에서 확보한 학술 결과와 합성시험은 알고리즘 설계 근거로 유지한다. 이 관점에서는 그것을 현장 합격 수치로 승격시키지 않는다. 빈 칸을 제조사 마케팅 수치로 채우지 않는다.

## 5. 계측 시스템·제품 품질을 구별하는 현장 지표

### 5.1 Gauge R&R와 불확도: 숫자의 분모가 중요하다

Minitab의 공식 계측 안내는 AIAG Measurement Systems Analysis Reference Manual, 4판(2010; Chrysler, Ford, General Motors Supplier Quality Requirements Task Force) 기반 Gage R&R 기준을 다음과 같이 설명한다. ISO 22514-7:2026의 최신 조항과 동일한 기준이라고 간주하지 않는다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/

독립 분산 성분을 사용하는 단순 교차 R&R 설계에서

$$\sigma^2_{\rm obs}=\sigma^2_{\rm part}+\sigma^2_{\rm GRR},\quad
\sigma^2_{\rm GRR}=\sigma^2_{\rm repeat}+\sigma^2_{\rm reproducibility}.$$

재현성 항은 적절한 설계에서 작업자, 장비 또는 교호작용 등을 포함하도록 확장한다. 모든 σ는 측정 물리 단위(예: μm), 분산은 제곱 단위. Minitab의 기본 Study Var는 $6\sigma$이며, 계측기 변동 비교의 서로 다른 분모는 다음과 같다.

$$\%SV=100\frac{\sigma_{\rm GRR}}{\sigma_{\rm obs}},\quad
\%Contribution=100\frac{\sigma_{\rm GRR}^2}{\sigma_{\rm obs}^2},$$
$$\%Tolerance=100\frac{6\sigma_{\rm GRR}}{USL-LSL},\quad
\%Process=100\frac{\sigma_{\rm GRR}}{\sigma_{\rm historical}}.$$

USL, LSL은 제품 규격 한계, $\sigma_{\rm historical}$은 해당 목적의 승인된 과거 공정 표준편차. $6$은 이 예의 Study Var 배수이다. 출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/variance-components/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/interpret-the-results/key-results/

| AIAG 기반 벤더 지침 | %Study Var 등 표준편차 비율 | 대응되는 분산 기여율(동일 분모의 %Contribution에 한함) |
|---|---:|---:|
| 통상 적격 | 10% 미만 | 1% 미만 |
| 용도·비용에 따른 조건부 | 10–30% | 1–9% |
| 개선 필요 | 30% 초과 | 9% 초과 |

위 Minitab 문서는 distinct categories 5 이상도 소개한다. 이는 측정 시스템 능력에 대한 실무 지침이지 관리도 false-alarm 기준이 아니다. %Tolerance의 분모는 제품 공차이므로 %Contribution과 단순 제곱 변환하지 않는다.

[조건부/다른 관행] 같은 벤더는 Wheeler (2006), EMP III, SPC Press의 다른 분류도 제공한다. Minitab 문서에 따르면 ICC 0.80–1.00의 첫 등급은 3σ 수준 이동을 10개 부분군 내 Test 1으로 감지할 확률이 0.99–1.00인 분류 예다. AIAG는 정밀한 공차 준수를, EMP는 공정 이동 감시를 중시하므로 같은 측정 시스템에서 판정이 달라질 수 있다. 이는 자기상관 신호 또는 실제 TAKT 센서에서 검증된 감지 성능이 아니다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/

[제안] 제품별 변동, 계측 반복오차, 재현성 및 시간 드리프트를 별도로 보관한다. 장기 드리프트를 단기 R&R로 덮지 않고 정상 기준물의 시계열에서 따로 상관을 추정한다. 단일 요약 %GRR만으로 Q/R 분리, 시계열 백색화 및 제품 불량 판정을 보증하지 않는다. ISO 10012와 ISO 22514-7의 현재 목적에 맞는 계측 관리체계를 적용한다. https://www.iso.org/standard/10012 ; https://www.iso.org/standard/89276.html

### 5.2 반도체에서 실제로 사용할 수 있는 기준물 사례

Vladar, Postek, Zhang, Larrabee, Jones, Hajdaj (2001), Proceedings of SPIE, Metrology, Inspection, and Process Control for Microlithography XV, vol. 4344, Reference Material 8091: New Scanning Electron Microscope Sharpness Standard. NIST RM 8091은 약 2×2 mm 크기의 반도체 칩으로 SEM 영상 선명도 점검에 사용하도록 제작된 역사적 사례이다. https://www.nist.gov/publications/reference-material-8091-new-scanning-electron-microscope-sharpness-standard-0

Postek, Vladar, Zhang, Larrabee (2000), Proceedings of SPIE, Metrology, Inspection, and Process Control for Microlithography XIV, vol. 3998, Potentials of On-Line Scanning Electron Microscope Performance Analysis Using NIST Reference Material 8091. 정기적 성능 점검과 선명도 변화에 의한 계측기 정비 필요성 판단을 다룬다. https://www.nist.gov/publications/potentials-line-scanning-electron-microscope-performance-analysis-using-nist-reference

[제안] TAKT의 post-etch metrology에는 제품 측정 스트림과 별도의 SEM 기준물/검사기 성능 스트림을 두어 장비 상태를 확인한다. 이 기준물은 이미지 선명도 점검용이지 모든 CD 치수의 독립 참값 자체는 아니다. 독립 치수/두께 결과의 교정 방법, 불확도, traceability 및 실제 현재 공급 여부는 장비별 확인이 필요하다. RM 8091의 양산 시간별 원자료 및 정비 전후 ARL: **not found**. 위 사례는 물리 제품 상태와 계측 장비 상태를 별도 관측할 수 있다는 구체적 실무 근거이다.

### 5.3 검사 계획 변경을 실제 품질 개선으로 오인하지 않는 방법

[제안] 동일 제품/위치/시각에 대해 생산 계측 $y_i$, 독립 기준 $y_i^{\rm ref}$, 기준 불확도 $u_i^{\rm ref}$를 보관한다. 기준과의 차 $e_i=y_i-y_i^{\rm ref}$는 두 측정 결과의 물리 단위이다. 기준의 불확도와 공분산을 고려하지 않고 생산 계측 오차의 참값이라고 단정하지 않는다. 생산 계측기의 상태 변화와 제품의 실제 변화는 아래의 독립 실험으로 분리한다.

| 라벨/개입 | 제품 독립검사 | 계측 기준물 | 비교할 결과 |
|---|---|---|---|
| 무고장 정상 | 동일 확률 계획으로 검사 | 정상 기준 유지 확인 | FAR, 검사 소요시간 |
| 생산 설비 물리 고장 | 실제 품질 변화 확인 | 정상인지 별도 점검 | 감지율·지연·불량품 |
| 계측기 편향/잡음 증가 | 실제 제품은 정상 여부 확인 | 편향·안정성 악화 확인 | 계측 고장 감지 및 잘못된 폐기 |
| 검사 주기/기기 변경 | 독립 검사 계획 유지 | 변경 전후 교차 계측 | 관측 커버리지·누락·오검출 |
| 생산설비 수리/계측기 교정 | 독립 사후 검사 | 교정·재점검 구분 | 참 회복·비용·용량 손실 |

이 매트릭스는 ISO 22514-7의 측정 적격성, ISO 10012의 관리체계, NIST 기준물 사례에서 도출한 프로젝트 시험 설계이며, 표준의 공식 실험 행렬이 아니다. https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/10012 ; https://www.nist.gov/publications/potentials-line-scanning-electron-microscope-performance-analysis-using-nist-reference

## 6. 경보가 사람과 정비 작업으로 넘어가는 경계

### 6.1 통계 신호와 운영 경보는 서로 다른 단위

ISA-18 시리즈 및 Emerson의 alarm management 문서는 경보 설계·합리화·운영·유지보수·변경관리·성능검토를 다룬다. Emerson은 운영자의 대응이 필요 없는 정보와 시의적절한 대응을 요구하는 경보를 구분하고 운전상태에 따라 경보를 다루는 기능을 제공한다. https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards ; https://www.emerson.com/en/automation-systems/distributed-control-systems-dcs/deltav-distributed-control-system/deltav-alarm-management

Emerson (2024), Alarm Management for DeltaV, white paper, ISA-18.2-2016 지표 소개 부분의 운영자 콘솔 기준 권고 예:

| 지표 | 문서의 권고 예 |
|---|---|
| 평균 운영자 경보 부하 | 약 6건/시간(허용 가능), 약 12건/시간(관리 가능한 최대) |
| 10분 창에서 10건 초과 비율 | 약 1% 미만 |
| 분석 자료 기간 | 적어도 30일 |

출처: https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/alarm-management-for-deltav.pdf

위 수치는 모든 경보를 포함하는 운영자 부하의 권고 예이지 SPC 통계 오경보의 목표 또는 현재 개정 IEC 조항의 확정 수치가 아니다. 해당 백서도 특정 수치가 강제되는 것은 아니라고 설명한다. ISA 사이트에는 IEC 62682:2025와 동일 채택을 위한 ISA-18.2 프로젝트가 2026년 10월 시작된 것으로 등재되어 있다. 최신 IEC 전문과 세부 수치 변경 여부는 **not found**. https://www.isa.org/standards-and-publications/isa-standards/news/ansi-project-initiation

[제안] 감지기 출력에서 정비로 이어지는 변환기를 다음과 같이 구성한다.

통계 신호 → 장비/레시피/상태별 incident episode → 운영 경보(원인 후보, 위험, 가능한 조치, 허용 대응시간) → OCAP 조사 → 독립 확인 → 정비 승인 → 작업 → 복구 검사 → 생산 재개.

신호가 연속 발생하는 동안 이미 활성화된 경보를 중복 정비로 만들지 않는다. deadband, on/off-delay, 상태별 승인 규칙, 경보 중지 및 재개를 적용할 수 있지만 억제한 신호와 무감시 시간을 기록한다. 장비 안전 인터록/규격 초과의 강제 조치를 통계 감지기로 대체하지 않는다. 근거: ASTM E2587-25의 OCAP 및 공정 입력 직접 조절에 대한 범위, ISA 경보관리 수명주기. https://store.astm.org/standards/e2587 ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards

[유도/예] 독립 표준정규 3σ 단점 신호가 1초마다 100개 센서에서 평가된다면 정상 신호의 시간당 기대 건수는 $100\times3600\times0.0027=972$건이다. 기대 건수의 합은 센서 독립을 요구하지 않지만 각 센서의 정상 한 점 확률이 그 값이라는 가정이 필요하다. 중복 episode 통합 후 사람에게 제시되는 경보 건수는 이 수와 다르며, 실제 100개 센서 공장 데이터가 아니다. 이는 운영 경보 부하와 통계 점 초과 확률을 서로 다른 장부에 넣어야 하는 이유다. 근거: ISO Shewhart 범위, ISA/Emerson 운영경보 지표. https://www.iso.org/standard/78859.html ; https://www.emerson.com/en/automation-systems/deltav/deltav-operations-management-software/deltav-agileops

### 6.2 SEMI E10/E79 기준으로 정비 용량을 계측

SEMI E10-0422 공개 범위는 장비의 상호배타적인 6개 기본 시간 상태, 비계획 다운타임과 사용량을 기준으로 한 고장, MTBF/MTTR/MTTPM/uptime/utilization 등의 구분을 제시한다. E79-0422는 OEE를 포함한 장비 생산성 지표에 관한 사양이다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity

SEMI E168 Product Time Measurement는 공장 이벤트와 문맥을 바탕으로 제품/lot의 시간 구간을 분할하고 active/wait를 분류한다. 이 관점을 적용하면 정비 중 해당 장비가 멈춘 시간뿐 아니라 해당 제품이 정비 때문에 기다린 시간도 별도로 기록할 수 있다. https://store-us.semi.org/products/e16800-semi-e168-specification-for-product-time-measurement

[제안] 아래 식은 시뮬레이터 장부에 사용할 자체 지표 정의이며 E10/E79의 정확한 공식 산식이라고 주장하지 않는다. 각 표준의 공식 상태 분류 및 분모는 유료 본문에서 구현 전 확인해야 한다.

$$f_{\rm PM}=\frac{\sum_j d_j^{\rm PM}}{H_{\rm sched}},\quad
f_{\rm CM}=\frac{\sum_j d_j^{\rm CM}}{H_{\rm sched}},\quad
\bar d_{\rm repair}=\frac{\sum_{j\in {\rm completed}}d_j^{\rm CM}}{N_{\rm completed,CM}}.$$

$H_{\rm sched}$는 장비의 예정 관측시간[h], $d_j$는 해당 창에서 중복되지 않게 집계된 예방정비(PM) 또는 고장수리(CM) 시간[h], $N$은 종료된 작업수, $f$는 무차원. 종료되지 않은 작업은 진행중/검열 처리하고 이미 창 안에서 소비한 시간은 손실 시간에서 누락하지 않는다. 실제 생산능력이 여러 모듈로 분리되는 경우 장비 전체 정지로 무조건 바꾸지 않는다.

$$R_{\rm good}=\frac{N_{\rm good,ref}}{H_{\rm run}},\qquad
Q_{\rm bad}=\frac{N_{\rm bad,ref}}{N_{\rm inspected,ref}}.$$

$R_{\rm good}$는 독립 판정된 양품 생산량/시간, $Q_{\rm bad}$는 독립 검사 분모의 불량 비율이다. 전수 기준판정이 불가능한 경우에는 고정된 확률 검사 계획에서 추정한 양품량임을 명시한다.

$$C_{\rm lost}=\int_0^{H_{\rm run}}c_{\rm opportunity}(t)\,b_{\rm maintenance}(t)\,dt.$$

$c_{\rm opportunity}$ [통화/h]는 병목과 주문 상태를 반영한 실제 생산능력 기회비용, $b$는 정비로 소실된 생산능력 분율(0–1), 시간 t는 h. 검사 노동·정비 자재·불량 및 재작업 비용은 별도 계산하며 실제 양품 손실을 이미 금액으로 반영했다면 중복 계산하지 않는다. 정비 비용 계수, 설비별 MTTR/MTTPM 목표값 및 가동률 기준은 실제 설비 사양 또는 현장 로그 없이는 **not found**. E10/E79의 지표 영역을 참고한 자체 평가 계약이다.

## 7. 기존 보고서에 없던 공개 데이터와 재현 도구

| 자료 및 소유기관/저자·연도·발행처 | 데이터/사용 목적 | 제한 | URL |
|---|---|---|---|
| SAS/QC Chemical 예제, SAS Institute, 13.2/14.1 User's Guide | 100점 사례와 ACF/AR(1) 적합, 예측+잔차 chart의 구현 검증 | 원시 100값 다운로드 파일과 실제 물리 고장 라벨: **not found**. 그림을 본뜬 예제 | https://support.sas.com/documentation/cdl/en/qcug/68161/HTML/default/qcug_shewhart_sect509.htm ; https://support.sas.com/documentation/cdl/en/qcug/67522/HTML/default/qcug_shewhart_sect556.htm |
| Helu & Hedberg (2020), NIST Advanced Manufacturing Series 200-2, Connecting, Deploying, and Using the Smart Manufacturing Systems Test Bed | CNC 가공 및 검사 장비, MTConnect 수집·재사용 및 실환경 기록 구조 | 지정 원시 시계열에서 참 고장·정비·검사 변경까지 연결 가능한지는 아직 미확인 | https://doi.org/10.6028/NIST.AMS.200-2 ; https://www.nist.gov/laboratories/tools-instruments/smart-manufacturing-systems-sms-test-bed |
| Hedberg, Helu, Barnard Feeney (2016), NIST SMS Test Bed Technical Data Packages | 제조·검사 디지털 thread 및 데이터 패키지 공개 창구 | 링크의 데이터 원본 다운로드/검증은 하지 않음 | https://www.nist.gov/publications/technical-data-packages-tdps-smart-manufacturing-systems-sms-test-bed ; https://smstestbed.nist.gov/tdp |
| SECOM, UCI Machine Learning Repository (2008) | 반도체 공정 1,567행·591특징·104 fail 및 각 행의 분류/시간표시. 순서 보존한 제품 단위 감시와 결측 시험 | 공정 단계별 센서 trace, 고장 시작/수리 시각, 독립 계측 표준물 없음(공개 설명에서 확인되지 않음); 정상/고장 라벨은 물리 고장 라벨이 아님 | https://archive.ics.uci.edu/dataset/179/secom |
| Milling Wear, UC Berkeley BEST Lab 제공, NASA PCoE Open Data | 속도·이송·절삭깊이가 다른 밀링 실험, 인서트 마모 VB 측정. 공정변동과 독립 물리 마모 지표 연결 후보 | 파일 내용의 시간축/계측 불확도/정비 개입은 미검증. 반도체 검출 성능은 대리하지 않음 | https://data.nasa.gov/dataset/milling-wear |
| MathWorks, Fault Detection Using an Extended Kalman Filter, 제품 예제 | 정상 및 10초 후 인위 마찰 변화, 온라인 물리계수 추정 | 합성; 상용 툴박스 실행 환경 필요 | https://www.mathworks.com/help/predmaint/ug/Fault-Detection-Using-an-Extended-Kalman-Filter.html |
| MathWorks, ARIMA simulate, Econometrics Toolbox 공식 문서 | ARIMA/ARIMAX의 독립 Monte Carlo 경로와 사전표본 초기화 지원 | 합성; 실제 공장 검증 아님 | https://www.mathworks.com/help/econ/arima.simulate.html |

NIST SMS는 실시간 스트림, 질의 저장소, 패키지의 접근 경로를 공식 페이지에 명시한다. 예: https://smstestbed.nist.gov/vds/current ; https://smstestbed.nist.gov/vds/sample ; https://smstestbed.nist.gov/qdr . 이 페이지에서 해당 제조/검사 시설과 공개 주소의 존재를 확인했으며 현재 스트림의 운영 상태나 완전한 다운로드를 확인했다고 주장하지 않는다.

### 7.1 벤더 간 동일 경로 재현

[제안] MathWorks의 ARIMA generator 기능을 참고한 아래 의사코드는 실제 공장 데이터 대신 고정 난수로 독립 경로를 만들기 위한 최소 계약이다. 기존 일반 보고서의 완전한 Python 성능실험 코드는 재사용하되 이번 관점에서 아래 운영 조건을 추가한다.

    RNG seed = 5101 (훈련), 5102 (보정), 5103 (최종 보류)
    각 φ, σx, 운전모드에 대해:
        X0 ~ Normal(0, σx^2)
        X[t] = φ * X[t-1] + σx * sqrt(1-φ^2) * Normal(0,1)
        원신호는 독립 기준 값으로 보관
        생산 관측 = 원신호 + 계측 편향 + 계측 잡음
        새 측정과 전달 시각은 승인한 검사 계획으로 생성
        제품/계측 고장 라벨은 별도 기록, 감지기에서 숨김
        정상 기준 fit과 limits calibration을 서로 다른 경로에서 수행
        정상 보류 경로와 동일 외생 난수의 고장 경로로 평가
        Shewhart, residual EWMA/CUSUM, adjusted raw EWMA 비교
        통계 신호 → episode → 운영 경보 → OCAP → 정비 → 생산능력 장부
        기준 버전과 평가 로그 저장

$X$는 σx와 같은 물리 단위. Gaussian AR(1)에서 초기값을 정상 분포로 추출하므로 이 단순 생성기의 첫 상태는 정상이다. 시드 번호, 상관·이동 격자 및 검사 지연은 연구자가 선택할 값이며 산업 표준 수치가 아니다. MathWorks API의 NumPaths와 Y0 옵션이 다중 경로 및 초기화의 구현 참조가 된다. https://www.mathworks.com/help/econ/arima.simulate.html

본 보고서에서는 이 의사코드를 실행하거나 외부 데이터셋 전체를 다운로드하지 않았다. 일반 보고서의 실행된 실험과 구분한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md

## 8. TAKT/AMS의 현장형 합격 판정 계약

### 8.1 기준 등록·봉인과 운영 단계

[제안] AMS 내부 상태 판별 및 정보구간 결정은 다음의 인터페이스를 사용한다. 프로젝트 내부 브리프상 상태별 분석과 물리 고장 주입을 수행하는 AMS이므로, 감지기 선정은 원인/레버 선정보다 먼저 평가할 수 있다. 기존 감지기/기준판을 비교 팔로 유지하며 새 알고리즘만의 절대 점수로 승격하지 않는다.

| 객체 | 저장할 핵심 정보 | 운영 중 변경 |
|---|---|---|
| DataCollectionPlan | 설비, 센서, 레시피, trace/제품, 시간 단위, sampling, delay, missing, quality flag | 승인된 새 계획만 변경 |
| MeasurementQualification | gauge ID, reference ID, 교정, R&R와 분모, 불확도, 반복 측정 시각 | 검사 변경 및 교정 기록 |
| BaselineModel | 모형 종류, 모수, scale, residual diagnostics, 학습 기간/seed, 버전 | 파라미터 봉인, 필터 상태만 인과 갱신 |
| DetectorPlan | chart type, k/h/λ/L, 초기화·재시작·결측 규칙, 승인 위험 예산 | 검증 뒤 새 버전 |
| AlarmPlan | 사건 통합, priority, debounce, suppression, OCAP, 대응 시간 | 모드별 승인 규칙만 |
| Intervention | 대상, 물리 수리/계측 교정/검사 변경, 명령·실제 시작/종료, 정비 자원 | 이벤트 원장 append |
| IndependentOutcome | 제품 기준 측정, 계측 기준 결과, 숨겨진 물리 fault label, 가동·양품·비용, 불확도 | 평가자 전용 |

이 객체 모델은 ASTM의 평가·개선·감시 및 OCAP, Minitab의 historical parameter, SEMI 데이터·RAM 체계를 결합한 자체 설계안이다. https://store.astm.org/standards/e2587 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/perform-the-analysis/ewma-options/enter-historical-parameters/ ; https://www.semi.org/en/products-services/standards/information_and_control

### 8.2 보류 정상 위험에서 먼저 탈락시키기

[제안] 파라미터 추정과 모형 차수 선택을 Phase I에 제한한다. 별도의 calibration run에서 한계를 고르고, 모델 및 한계와 다중 신호 통합 규칙을 최종 봉인한다. 최종 정상/고장 스트림은 통째로 분리한다. ASTM이 요구하는 재평가/갱신 과정과 충돌하지 않도록, 운영 중 변경은 다음 버전의 독립 재검증으로 처리한다.

| 평가 지표 | 수식과 분모 | 판정 |
|---|---|---|
| 정상 점 초과율 | $p_0=N_{\rm normal,exceed}/N_{\rm eligible,normal,samples}$ | 신규 유효 정상 샘플만 분모 |
| 정상 episode FAR | $FAR_0=N_{\rm false,episodes}/H_{\rm healthy,eligible}$, 건/h | 동일 장비시간·동일 episode 규칙 |
| 감시 커버리지 | $Cov=H_{\rm eligible}/H_{\rm scheduled}$ | 경보 억제/결측 때문에 감시를 포기한 후보 구분 |
| 유한창 경보위험 | $F_0(H)=P_0(T\le H)$, 보류 정상 run에서 최초 경보 발생 비율 | H는 표본 수 또는 명시된 물리시간 |
| 제한 평균 최초 신호시간 | $E_0[\min(T,H)]$ | 종료 전 무신호를 제외하지 않음 |
| 적기 검출률 | $P_D=N_{\rm detected\ within\ deadline}/N_{\rm eligible\ injected\ faults}$ | 고장 라벨·대응 deadline 고정, 검출 실패도 분모 |
| 시간 지연 | $D_s=t_{\rm alarm,available}-t_{\rm onset}$, 초 | 선행 오경보와 미검출/우측 검열 별도 보고 |
| 운영 경보 부하 | $N_{\rm annunciated}/H_{\rm operator}$, 건/콘솔-hour | 통계 신호와 운영 경보를 구분 |
| 정비 후 실제 효과 | 양품/h, 참 고장 해소율, 정비시간, 총비용 | 품질 기준과 생산능력 평가 고정 |

근거: NIST의 ARL 비교 목적, ASTM 단계/OCAP, ISA/Emerson 운영 경보 성능, SEMI E10/E79의 장비 시간·생산성 범위. https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data ; https://store.astm.org/standards/e2587 ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity

기준이 틀린 상태로 생성한 과다 경보는 검출력이 아니다. 정해진 정상 위험을 초과한 명목 3σ, h, λ 후보는 탈락시킨다. 정상 위험 상한만 지정하면 보수적 후보도 합격할 수 있으므로 동일 또는 더 낮은 위험에서 검출 지연/검출률 비열등 조건을 함께 사전 지정한다. 허용 FAR은 장비별 정비 응답과 품질 위험을 고려하여 승인해야 하며, 표준의 보편 숫자는 **not found**.

검열된 run은 $T>H$로 표시한다. 제한 평균은 무한 horizon ARL 그 자체가 아니다. 정상 run별 독립 복제와 동일 seed 짝 비교를 사용하며, 연속 표본을 독립 반복으로 세지 않는다. 예를 들어 정상 보류 run M개에서 첫 경보가 하나도 없었다면 동일 길이의 독립 run이라는 가정에서 신뢰수준 95%의 단측 이항 상한은 $1-0.05^{1/M}$이다. M=300이면 약 0.00994, 즉 약 1%의 창 위험도 겨우 배제하는 정도다(수학적 유도값). 드문 오경보를 확인할 충분한 노출량을 사전에 정한다.

### 8.3 추정 오차·물리 변화·검사 변경·경보 운영을 한 판에서 분리

다음 시험의 숫자는 비교 설계 제안이며 공장 측정 범위가 아니다.

| 시험 축 | 최소 후보/시험 조건 | 반드시 기록할 실패 |
|---|---|---|
| 상관 | φ=-.5, 0, .5, .85, .95 및 실제 모드별 추정치 | MR 한계 축소, 잔차 상관, 높은 상관에서 지속 이동 약화 |
| 이동 크기/형태 | 0, .25, .5, 1, 2 주변 σ; 짧은 펄스, 계단, 램프 | 혁신 σ와 주변 σ 혼동, 지연 및 누락 |
| Phase I | 30/100/500 이상, 기준 오염, 독립 seed, 계수·scale 오차 | 잠정 한계 확정, 새 스트림으로 기준 재적합 |
| 수집 계획 | 원시 간격, 5배 간격, 결측, 전달 지연 | 짧은 펄스 누락, held value 중복 |
| 장비 상태 | 정상 ramp/idle/steady, 전환, 재시작 | 정상 전환을 고장으로 보고 |
| 계측 | 기준 표준물·제품 교차검사, 센서 편향, 잡음 변화 | 제품 고장과 계측 고장 혼동 |
| 반응 계획 | 원시 알람, episode 통합, OCAP 확인, 정비 여부 | 경보 감소를 위해 무감시, 반복 정비, 실제 생산량 악화 |

출처 및 설계의 근거: https://store.astm.org/standards/e2587 ; https://support.sas.com/documentation/cdl/en/qcug/68161/HTML/default/qcug_shewhart_sect509.htm ; https://www.iso.org/standard/69641.html ; https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.iso.org/standard/89276.html ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards

### 8.4 단계별 채택 기준과 독립 개입 효과

1. 단위 검증: 고정한 입력에 대해 온라인 재귀식과 초기화·reset·시각 순서를 대조한다. 벤더 함수는 편의 도구일 뿐 실시간 감지에서 같은 입력과 frozen parameters를 보장한다는 증거가 필요하다.
2. 보정 검증: 정상 held-out 상관 스트림에 대해 FAR0, 유한창 위험, 커버리지, 원시/통합 경보량을 측정한다. 명목 한계가 교정되지 않으면 변경 후보 탈락.
3. 이상 검증: 동일 시드·외생 사건과 독립 품질 라벨로 감지 지연, 적기 검출, 선행 오경보를 비교한다. 동일 경보 위험 조건이 선행한다.
4. 운영 검증: 기존 반응 정책, 새 감지기만 shadow 실행하는 팔, 새 감지기+OCAP를 적용하는 팔을 구별한다. shadow에서는 생산설비를 변경하지 않으며 오경보/검출의 분모를 동일하게 유지한다.
5. 독립 개입 검증: 검사만 변경, 계측 교정만 수행, 물리 정비만 수행, 기존 정책의 가능한 팔을 비교한다. 기준계측 또는 숨겨진 물리 참값을 이용해 제품 회복과 계측 정상화를 구분한다.
6. 경제 판정: 정비시간, 검사시간, 양품 수, 폐기·재작업, 비용을 사전에 정의한 장부로 비교한다. 탐지 개선, 원인 맞힘, 독립적으로 확인된 물리적 해소, 경제 합격을 네 개의 결과 열로 유지한다.

위 단계들은 ASTM의 원인 조사/반응 계획과 Minitab의 역사적 기준, NIST 기준물, SEMI의 데이터/장비 시간 및 ISA 경보 관리에 근거한 자체 채택 프로토콜이다. 실제 생산공장 도입 시 안전·품질·공정 책임자의 승인 조건을 별도로 충족해야 한다. https://store.astm.org/standards/e2587 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/perform-the-analysis/ewma-options/enter-historical-parameters/ ; https://www.nist.gov/publications/potentials-line-scanning-electron-microscope-performance-analysis-using-nist-reference ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards

## 9. 학술 설계와 현장 실무의 간극 및 이번 조사 한계

| 일반 연구에서 잘 다루는 것 | 현장에서 추가해야 할 것 | 근거 |
|---|---|---|
| 정상 AR 계수와 이동 크기를 설정한 Monte Carlo | 제품/레시피/장비 문맥 및 데이터 수집 버전, 설정 승인 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.aiag.org/training-and-resources/manuals/details/spcav-1 |
| 이론적 ARL0/ARL1 | 물리 시간, 운영자 처리량, 장비 단위 episode와 감시 커버리지 | https://support.sas.com/documentation/cdl/en/qcug/63922/HTML/default/qcug_cusum_a0000000303.htm ; https://www.emerson.com/en/automation-systems/deltav/deltav-operations-management-software/deltav-agileops |
| Phase I/II 수학적 분리 | 실제 소프트웨어의 기본 재추정·stage 기능과 승인 변경 관리 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/perform-the-analysis/ewma-options/enter-historical-parameters/ ; https://store.astm.org/standards/e2587 |
| 공정 변수의 관측을 참값으로 간주하는 시험 | 측정 적격성과 독립 기준물/불확도 | https://www.iso.org/standard/89276.html ; https://www.nist.gov/publications/reference-material-8091-new-scanning-electron-microscope-sharpness-standard-0 |
| 검출을 최종 성과로 사용 | OCAP·정비·품질 확인·실제 생산능력 비용 | https://store.astm.org/standards/e2587 ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |

조사 한계:

- 기존 일반 보고서를 GitHub에서 직접 읽고 목차·사용 URL을 대조했다. 두 지정 seed 및 직접 연관 표준은 중복 사용하고, 나머지는 ASTM, AIAG/VDA, SEMI, Minitab, JMP, SAS, MathWorks, ISA, Emerson, NIST 기준물 및 제조 시험장 중심으로 확장했다.
- 일부 SAS 및 iTeh HTML은 검색 색인에 공식 문서 내용이 나오지만 직접 열기에서 cache miss가 발생했다. NIST 지정 비교 서지는 직접 확인했고, ISO 공식 카탈로그, ASTM 공개 조항, SEMI 공개 범위, Minitab 문서, AIAG 상품 페이지는 접근 가능한 범위를 확인했다. ISO 및 산업지·Emerson PDF의 페이지 이미지 확인을 시도했으나 cache miss였으므로 추출 텍스트만 사용했다. 유료 전문/부속서 전체, ISO 판정 인증 여부는 **not found**.
- 기업별 실공정 ARL, 이동 크기·자기상관·모수 추정 오차별 독립 비교 수치, 개입-정비-독립 계측-생산능력 손실이 시간순으로 연결된 데이터셋은 **not found**. SAS 예제와 ARL 표, MathWorks 예제, BISTel 운영 수치의 성격을 각각 분리하였다.
- 외부 벤더 소프트웨어 실행과 공개 데이터 전체 다운로드, 새로운 수치 Monte Carlo 및 TAKT 소스코드 수정은 하지 않았다. 이 보고서의 계산 예는 명시한 가정에서의 유도값이며 시험 격자, 스키마, 경제 지표는 조사자의 제안이다. 실제 공장의 데이터와 운영 예산이 확보되기 전에는 기본값을 확정할 수 없다.

## 10. 이 시각이 우리 프로젝트에서 바꾸는 것 → 근거 URL (최종)

| ID | 우리 프로젝트의 변경 권고 | 지원 출처 URL |
|---|---|---|
| P01 | ISO 7870-9 경로를 독립성 진단 후 적용; 일반 Shewhart와 수정/잔차 차트의 선택 근거 기록 | https://www.iso.org/standard/69641.html ; https://www.iso.org/standard/78859.html |
| P02 | AMS 정보구간을 이름·버전 있는 수집계획으로 관리하고 실제 샘플·수신 시간·레시피 문맥 기록 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.semi.org/en/products-services/standards/information_and_control |
| P03 | 역사적 평균/분산/모델과 stage 재계산을 분리하고 승인된 기준/한계·초기화·reset 봉인 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/ewma-chart/perform-the-analysis/ewma-options/enter-historical-parameters/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/cusum-chart/perform-the-analysis/cusum-options/define-stages/ ; https://store.astm.org/standards/e2587 |
| P04 | raw/forecast/innovation을 같이 표시하고 잔차 정의를 구분; 상태 추정과 적응 진단 모델 분리 | https://support.sas.com/documentation/cdl/en/qcug/67522/HTML/default/qcug_shewhart_sect556.htm ; https://www.jmp.com/support/help/en/19.2/jmp/residuals-chart.shtml ; https://www.mathworks.com/help/predmaint/ug/Fault-Detection-Using-an-Extended-Kalman-Filter.html |
| P05 | 벤더 기본 h/k/λ/L의 무검증 적용 금지, 정상 보류 위험 우선, ARL과 시간 지연·검열 동시 비교 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/control-charts/how-to/time-weighted-charts/cusum-chart/methods-and-formulas/methods-and-formulas/ ; https://support.sas.com/documentation/cdl/en/qcug/63922/HTML/default/qcug_cusum_a0000000303.htm ; https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data |
| P06 | 제품 변동과 측정 변동의 분모를 분리하고 독립 기준물·교정 기록·측정 불확도 추가 | https://www.iso.org/standard/10012 ; https://www.iso.org/standard/89276.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ ; https://www.nist.gov/publications/potentials-line-scanning-electron-microscope-performance-analysis-using-nist-reference |
| P07 | 실제 원시 시계열/제품별 자료를 외부 검증 후보로 추가; 자료별 라벨과 시간 해상도 한계 명시 | https://www.nist.gov/laboratories/tools-instruments/smart-manufacturing-systems-sms-test-bed ; https://archive.ics.uci.edu/dataset/179/secom ; https://data.nasa.gov/dataset/milling-wear ; https://www.mathworks.com/help/econ/arima.simulate.html |
| P08 | 통계 신호에서 사건·운영 경보·OCAP·정비로 이어지는 상태기계 및 경보 부하 측정 | https://store.astm.org/standards/e2587 ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards ; https://www.emerson.com/en/automation-systems/distributed-control-systems-dcs/deltav-distributed-control-system/deltav-alarm-management |
| P09 | 제품별 trace 커버리지, 모델 구축/관리 비용과 경보 건수의 분모를 별도 비교; 벤더 사례를 검증되지 않은 효과로 표시 | https://www.semiconductor-digest.com/wp-content/uploads/2020/02/Oct-2018.pdf |
| P10 | 정비 생산능력과 독립 품질 회복을 동시에 평가, 변경된 검사 결과 자체를 참값으로 사용 금지 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://store-us.semi.org/products/e16800-semi-e168-specification-for-product-time-measurement ; https://www.iso.org/standard/89276.html |
