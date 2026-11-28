---
id: Q119-webgpt
question_id: Q119
domain: dispatch-loading
source: webgpt
title: 운전 시간 규정(EU 561/2006)이 배차 최적화와 실효 용량에 주는 영향
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q119 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q119 연구 보고서 — 운전자 운행시간 규제(HOS)를 반영한 배차·경로 최적화와 유효 수송능력

- 조사일: 2026-11-28
- 대상: 자동차 부품 공급망의 지역 수송, 수거·납품 혼합 경로, 트랙터·트레일러·화물·운전자 분리 모델.
- 근거 등급: **[법정]** 법령에 명시된 요건, **[연구]** 논문에서 특정 가정 아래 증명하거나 계산한 결과, **[관측]** 조사·운행자료로 측정 또는 보고한 값, **[관행/방법]** 문헌이나 공식 구현에서 사용된 방법, **[제안/계산]** 본 보고서의 설계 또는 명시된 가정 아래 산출한 값, **[미확인]** not found.
- 범위: EU 일반 화물 도로운송, 단독 운전자, 특별 면제 없는 사업자부터 시작한다. 승객 운송 특례, 선박·철도, 긴급 예외, 복수 운전자, 국내법·단체협약 차이는 별도 프로필로 관리한다. 이 보고서는 EU 공통규칙 모형을 다루며 개별 사업의 법률 적합성 인증이 아니다.
- 내부 자료: 프로젝트의 00-PROJECT-BRIEF.md(2026-11-28, L6–16, L19–24)에 따르면 Leipzig 판의 한 틱은 30초, 기간은 24,780틱(206.5시간, 약 8.604일)이며 기존 HOS 상수는 연속운전 540틱, 일일운전 1,080틱, 휴게 90틱, 일일휴식 1,320틱이다. 내부 브리프는 잠정 자료이며 공개 URL은 not found. 현행 소스 코드의 실제 상태 전이까지 이번 조사에서 확인한 것은 아니다.
- 방법: EUR-Lex 법령, 유럽위원회 공식 안내, 논문 출판사 및 저자·대학 공개 원고, 공공기관 보고서, 공개 구현 문서와 벤치마크 배포 페이지를 일반 웹 검색으로 조사했다. 일부 출판사 원문은 403 또는 로그인 페이지, EUR-Lex 직접 열기는 로봇 확인, PDF 스크린샷은 cache miss였다. 해당 자료의 검색에 노출된 원문·초록 및 열람 가능한 저자 원고를 구별해 사용했다. Goel–Vidal 수치는 2012년 CIRRELT 공개 원고의 표 번호와 값을 명시했으며 2014년 최종 출판본의 표와 일치하는지 직접 대조한 결과는 not found. 실제 TAKT 실행 및 외부 ZIP 재실행은 하지 않았으므로 아래 시험 결과는 기대값이다.

## 0. 결론 및 채택 판정

**권고: 트럭 속도에 일률적인 HOS 감산 계수를 곱하지 말고, 운전자별 법정 자원 상태를 전이시키는 feasibility oracle을 배차기와 별개로 구현한다.** 각 정차점의 도착·하역·적재·출발과 교대에서 새 상태를 사용하여 남은 경로의 실행 가능성을 재검사한다. HOS는 운전자에 귀속시키고 트랙터·트레일러·화물의 제약과 교차 검사한다. 계획 제약과 실적 감사기를 분리한다. 근거: https://doi.org/10.1287/trsc.1100.0330 ; https://doi.org/10.1016/j.ejor.2019.10.038 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/

용량에 대한 정량 결론은 분모에 따라 다음처럼 달라진다.

| 구분 | 결과 | 해석과 출처 |
|---|---:|---|
| 연속운전과 휴게만 반복 | 4.5시간 운전 + 0.75시간 휴게 → 운전 시간 비율 85.71%, 감소 14.29% | 법정값에 따른 산술 예시. 일일·주간 휴식과 작업은 제외. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 24시간 상시 운행 가능 트랙터에 기사 1명 | 일반 9시간/24시간 = 37.5%; 24시간 대비 운전 상한 감소 62.5% | 하루를 기준으로 한 극단적 가정의 비교이지 지역 수송 실제 감산율이 아니다. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| HOS 없는 경로 대비 EU HOS | 선택 규칙 사용 수준에 따라 차량 합계 411→440/447/452, 약 7.1–10.0% 증가 | 2012 공개 원고 Table 4의 해 기반 결과. 동일 수요의 역수 환산 용량 감소 6.6–9.1%; 최적 최소 차량 수를 보장하지 않음. https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf |
| 기존 운전 제약에 근로시간 제약 추가 | 경로 수 +0–15%, 6개 군 평균 +3.89% | Kok 외(2010), Table 3. HOS 전부를 추가한 효과가 아님. https://www.utwente.nl/en/bms/iebis/oldfiles/ex-colleagues/kok/vrptw_with_driving_regulations.pdf |
| 독일 지역 운송 기사 | 주당 평균 운전 30.0시간(150 km 미만 분류) | 2014년 기사 설문을 인용한 EU 2016 평가. 인과적 HOS 손실량 아님. https://transport.ec.europa.eu/system/files/2016-09/2016-ex-post-eval-road-transport-social-legislation-final-report.pdf |
| Leipzig 실제 부품 수송에서 HOS만 제거할 때 필요한 차량 수 변화 | not found | 공개된 쌍대 실측 및 인과 추정 근거 미확인. 별도 실험 필요. |

**판정:** 법정 시간과 상태 전이 방식은 채택 권고. 문헌의 차량 수 증가율은 외부 비교 기준으로만 사용. TAKT의 HOS 용량 손실률은 계측 후 판단한다. 물리 적재 제약과 운전 규제는 어느 하나가 다른 하나를 대신할 수 없다.

## 1. (a) 조작적 정의: 무엇을 결정하며 무엇을 알고 있는가

### 1.1 결정 문제의 구분

[연구] 일반 VRPTW에 운전자의 근무와 휴게·휴식 제약을 붙인 VRTDSP(vehicle routing and truck driver scheduling problem)는 방문 순서와 실행 가능한 일정의 결합 문제다. 정해진 순서가 주어졌을 때 휴게와 휴식을 배치하는 것은 그 하위 문제인 TDSP(truck driver scheduling problem)다. 근거: Asvin Goel (2010), Transportation Science 44(4), 429–441, https://doi.org/10.1287/trsc.1100.0330 ; Goel & Irnich (2017), Transportation Science 51(2), 737–754, https://doi.org/10.1287/trsc.2016.0678 .

[제안] TAKT 배차 결정은 시각 t에 다음 튜플을 선택하는 것으로 정의한다.

$$
a_t=(d,k,h,R,B,G)
$$

- d: 운전자 ID, k: 트랙터 ID, h: 트레일러 ID.
- R: 수거·납품·공차 이동·휴게시설 방문 순서.
- B: 계획된 휴게, 휴식, 교대의 위치와 시작·종료 시각.
- G: 화물 ID와 정차별 수거량·납품량, 적재 위치.
- 시각 t 이후의 고객 시간창·안전한 휴게소·차량 호환성·운전자 자원 상태를 만족하는 일정이 존재해야 한다.
- 현장 출고가 계획대로 되지 않으면 사건 발생 시 재평가한다. 이미 탑재한 화물은 임의로 다른 차량에 귀속시킬 수 없으며 실제 환적 또는 트레일러 교환 이벤트를 요구한다.

근거: 위 TDSP/VRTDSP 연구, Goel (2012), EURO Journal on Transportation and Logistics 1(4), 285–306, https://doi.org/10.1007/s13676-012-0014-9 ; Google Shipment 모델의 수거·납품 선후 관계 https://developers.google.com/maps/documentation/route-optimization/concepts/base-structure . 자원 분리와 이벤트 명세 자체는 TAKT 제안이다.

### 1.2 의사결정 시점의 입력과 관측

| 객체 | 알고 있어야 할 정보 | 단위 및 출처 |
|---|---|---|
| 운전자 | 마지막 적격 휴게·일일휴식·주간휴식, 분할휴게 단계, 일·주·직전 주 운전량, 근무량, 남은 연장·축소 권한, 휴식 보상채무 | 분 또는 틱, 횟수. 활동 기록 근거: https://eur-lex.europa.eu/eli/reg/2014/165/oj/eng ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 트랙터 | 위치, 가동·고장·정비 여부, 기사 배정, 연결 가능 트레일러, 회차 예상시간 | ID, 분. 제안; 경로 자원 모델: https://developers.google.com/optimization/routing/dimensions |
| 트레일러 | 위치, 적재 가능한 중량·부피·형상, 연결/하역 상태, 연결된 트랙터 | kg, m³, ID. 제안; 용량 차원: https://developers.google.com/optimization/routing/dimensions |
| 화물 | 출고 확정 여부, 수거지·납품지, 시간창, 수량, 현재 적재 객체, 적재 가능성 | 개, kg, m³, 틱. 선후관계: https://developers.google.com/maps/documentation/route-optimization/concepts/base-structure |
| 정차 및 이동 | 도크 개방, 서비스시간, 현재 대기, 경로의 예상 운전시간, 적법한 휴게 위치 및 사용 가능성 | 분, 틱, 위치. https://doi.org/10.1007/s13676-012-0014-9 |
| 미확정 미래 | 실제 교통 지연, 도크 지연, 출고 변동, 휴게소 만차 | 의사결정 시점 이후 실현값은 알 수 없다는 제안. 시나리오 및 재계획으로 처리. https://doi.org/10.1007/978-3-540-76861-3_8 |

[법정] 타코그래프에서 운전, 기타 근로, 대기 가능 상태(availability), 휴게/휴식 활동을 구별한다. 자동 운전 기록만으로는 작업 전후의 다른 활동이나 타 사업주를 위한 근로를 모두 알 수 없다. 근거: Regulation (EU) 165/2014 Art. 34, https://eur-lex.europa.eu/eli/reg/2014/165/oj/eng ; Directive 2002/15/EC Art. 3–4, https://eur-lex.europa.eu/eli/dir/2002/0015/oj .

[제안] 상태 조회 함수는 관측 시각, 실제 발생 시각, 출처, 확정 여부를 저장한다. 도크 예상 대기 45분과 실제 45분 휴게를 구분한다. 미래의 실현 난수를 사전에 읽는 배차 방법은 비교 대상에서 금지한다.

### 1.3 적재 및 방문 제약과의 결합

[제안] 정차 i에서 하역을 먼저 할 경우, 트레일러의 품목별 잔량을 다음처럼 갱신한다.

$$
L_{h,f,i}^{-}=L_{h,f,i-1}^{+},\quad
L_{h,f,i}^{mid}=L_{h,f,i}^{-}-q^{drop}_{f,i},\quad
L_{h,f,i}^{+}=L_{h,f,i}^{mid}+q^{pick}_{f,i}
$$

$$
L_{h,f,i}^{mid}\ge0,\quad
\sum_f m_f L_{h,f,i}^{\alpha}\le M_h,\quad
\sum_f v_f L_{h,f,i}^{\alpha}\le V_h,\quad \alpha\in\{-,mid,+\}
$$

여기서 L은 품목 f의 개수, q는 수거·납품 개수, m은 단위 kg, v는 단위 m³, M_h와 V_h는 트레일러의 허용 화물 질량과 부피다. 수거 후 하역이라면 그 실제 순서로 중간 상태를 계산한다. 이 두 합계만으로 축하중·무게중심·형상·고정·하역 접근성을 인증할 수 없으므로 별도의 physicalLoadOK를 호출한다. 본 보고서에서는 구체적 축하중 법규·형상 모델 검증 자료는 not found(조사 범위 외). 일반 용량·수거/납품 차원 근거: https://developers.google.com/optimization/routing/dimensions ; https://developers.google.com/maps/documentation/route-optimization/concepts/base-structure .

$$
F(R\mid S_t)=F_{driver}\land F_{tractor}\land F_{trailer}\land F_{freight}\land F_{timewindow}
$$

각 F는 해당 제약의 논리 참/거짓이다. 오라클에 계산시간 제한이 있으면 UNKNOWN을 세 번째 결과로 두고 TRUE와 혼동하지 않는다. HOS 위반을 단순 비용 벌점으로 허용하지 않는다. 실제 운행 시 법정 예외를 기록하는 기능과 일반 배차에서 예외를 선제적으로 사용하는 것은 별개다. 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en .

## 2. (b) EU 규칙과 수식

### 2.1 법령 버전과 적용 범위

[법정] Regulation (EC) No 561/2006, 2024-12-31 통합본 Art. 2–9에 따르면 일반 화물 운송에서 트레일러를 포함한 허용 최대질량이 3.5 t 초과인 차량이 대상이며, 2026-07-01부터 국제운송·카보타주에서는 2.5 t 초과 차량에도 확대된다(예외 별도). 2020/1054 개정, 2024/1258 개정이 통합되어 있다. 승객용 분할 특례를 화물에 적용하면 안 된다. 국내 예외와 일시적 면제, 해당 회원국 근로법을 별도로 확인한다. 출처: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en .

### 2.2 30초 틱 규칙표

모든 틱은 1분=2틱, 1시간=120틱으로 변환한 값이다. 두 법령에 명시된 값과 그 단순 단위 변환이며, 예외 미적용 기본 프로필이다.

| 규칙 | 시간/횟수 | 틱 | 리셋·조건 | 원문 |
|---|---:|---:|---|---|
| 누적 연속운전 상한 | 4.5 h | 540 | 적격 휴게 또는 휴식으로 리셋 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.7 |
| 일반 휴게 | 45 min | 90 | 연속 45분 또는 정해진 분할 | 같은 법령 URL Art.7 |
| 분할 휴게 | 15 min 이상 → 30 min 이상 | 30 → 60 | 순서가 중요. 첫 휴게로 운전카운터를 리셋하지 않음 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.7 |
| 일일 운전 | 9 h, 주 2회 10 h | 1080/1200 | 일일·주간휴식 사이 운전량, 단순 자정 기준 아님 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4,6 |
| 일일휴식 | 11 h 이상 | 1320 | 이전 일일/주간휴식 종료 후 24시간 안에 새 휴식 확보 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4,8 |
| 분할 정규 일일휴식 | 3 h 이상 + 9 h 이상 | 360+1080 | 순서 및 각각 연속성 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4 |
| 단축 일일휴식 | 9 h 이상, 11 h 미만 | 1080–1319 | 두 주간휴식 사이 최대 3회 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.8 |
| 주간 운전 | 56 h 이하 | 6720 | 월요일 00:00~일요일 24:00의 법정 주 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4,6 |
| 연속 두 법정 주 운전 | 90 h 이하 | 10800 | 현재 주 + 직전 주 합계 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.6 |
| 주간휴식 시작 기한 | 이전 주간휴식 종료 후 6×24 h | 17280 | 기한까지 휴식 시작 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.8 |
| 정규/단축 주간휴식 | ≥45 h / ≥24 h | 5400/2880 | 통상 두 연속 주에 정규 2회 또는 정규+단축; 단축 보상 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.8 |
| 근로 연속 한도 | 6 h | 720 | 운전+기타 근로, 휴게 필요 | https://eur-lex.europa.eu/eli/dir/2002/0015/oj Art.5 |
| 근로 휴게량 | 6–9 h 근로 시 ≥30 min; 9 h 초과 시 ≥45 min | 60/90 | 각 분할 ≥15 min; 운전 휴게와 동시에 충족 가능하면 중복 삽입 금지 | https://eur-lex.europa.eu/eli/dir/2002/0015/oj Art.5 |
| 근로 주간 상한/평균 | 최대 60 h, 4개월 평균 48 h | 7200/5760 | 60 h를 항상 허용하는 것이 아님. 국가법/허용 예외 확인 | https://eur-lex.europa.eu/eli/dir/2002/0015/oj Art.4,8 |
| 야간 근로 | 해당 24 h에서 10 h 이하 | 1200 | 야간 정의·국가법·허용 예외 설정 | https://eur-lex.europa.eu/eli/dir/2002/0015/oj Art.3,7,8 |

참고: 휴게는 운전·기타 근로를 하지 않고 회복을 위해 쓰는 기간이다. 휴식은 자유롭게 시간을 처분하는 기간이다. 운전하지 않는 모든 시간이 휴게는 아니다. 운전자가 직접 하역하거나 감시하는 시간 및 종료 시각을 모르는 대기 중 근로 의무가 있는 경우는 기타 근로에 해당할 수 있다. 사전에 지속시간이 알려지고 근로의무가 없는 availability와도 구분해야 한다. 출처: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4 ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj Art.3 ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/working-time_en .

주간휴식 단축은 원칙적으로 부족분을 해당 주 이후 세 번째 주 종료 전까지 일괄 보상하고, 9시간 이상 다른 휴식에 붙인다. 정규 주간휴식 및 보상을 포함한 45시간 초과 주간휴식은 차량 안에서 실시하지 않는다. 주에 걸친 휴식은 한 주에만 귀속한다. 국제화물에서 조건부 연속 단축 주간휴식 특례가 있으나 이번 일반 국내 화물 시험에서는 제외한다. 출처: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.8 ; https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en .

### 2.3 운전자 상태기계(본 보고서의 구현용 수식)

[제안] 분 단위로 정의하고 런타임에서는 모든 상수를 2배 하여 정수 틱으로 처리한다.

$$
S_d=(t,\ell,c,D,W,D_w,D_{w-1},W_w,r_d,r_w,b,z,e,u,\mathcal{C},\mathcal{H})
$$

| 기호 | 정의 |
|---|---|
| t, ell | 절대 시각(분), 위치 ID |
| c | 마지막 적격 운전 휴게/휴식 이후 운전 누적분 |
| D | 마지막 적격 일일/주간휴식 이후 운전 누적분 |
| W | 마지막 적격 근로 휴게 이후의 근로 누적분(별도로 일 근로량, 해당 휴게 누적량 기록) |
| D_w, D_(w-1) | 현재/직전 법정 주의 운전 누적분 |
| W_w | 현재 주 근로 누적분 |
| r_d, r_w | 마지막 적격 일일/주간휴식 종료 절대시각 |
| b,z | 운전 분할휴게 선행 부분 완료 여부, 분할 일일휴식 선행 부분 상태 |
| e,u | 해당 주 10시간 운전 사용 횟수, 두 주간휴식 사이 단축 일일휴식 횟수 |
| C,H | 주간휴식 보상채무 목록(분, 기한, 귀속 주), 기간별 근로·운전 및 활동 이력 |

상태 기호는 Goel(2010) 논문의 기호를 그대로 인용한 것이 아니라 TAKT용 제안이다. 근거: https://doi.org/10.1287/trsc.1100.0330 ; https://www.telematique.eu/wp-content/uploads/2013/10/Erratum.pdf ; https://doi.org/10.1016/j.ejor.2019.10.038 .

운전 DRIVE(δ)에서는 다음과 같이 증가한다. δ는 구간 운전 시간(분), 모든 시간 값은 분이다.

$$
t'=t+\delta,\ c'=c+\delta,\ D'=D+\delta,\ W'=W+\delta
$$
$$
D_w'=D_w+\delta,\ W_w'=W_w+\delta
$$

법정 주 경계를 넘는 활동은 그 경계에서 분할하여 해당 주에 가산한다. 가드:

$$
c'\le270,\quad D'\le540+60I_{extend},\quad D_w'\le3360,\quad D_w'+D_{w-1}\le5400,\quad W_w'\le3600
$$

I_extend는 그 일일운전 기간에 적법하게 배정한 연장 선택(0/1), 사용 횟수 ≤2/주. 9시간을 실제 초과할 때 확정 사용 기록을 하고, 동일 일일운전 기간에서 중복 차감하지 않는다. 일일기간이 주 경계를 걸치는 경우의 정확한 연장 귀속·국가별 해석은 별도 법률 프로필의 시험 대상이며 이번 단순 구현안에서 상세 판정 근거는 not found. 자정/트랙터 교체/새 배차는 일일 카운터 리셋 조건이 아니다. 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4,6–8 .

기타 근로 WORK(δ)는 t,W,W_w, 일별 근로량을 증가시키되 c,D는 유지한다. AVAILABILITY(δ)는 실제 조건이 확인된 경우 근로·운전량에 포함하지 않지만 자동으로 적격 휴게로 인정하지 않는다. 분류가 불확실하면 UNKNOWN 또는 근로로 보수 분류하며, 이는 구현 정책이지 새로운 법적 정의가 아니다. 근로 휴게는 자체 카운터와 누적 휴게 요건을 만족시키며, 동시에 적격 운전 휴게라면 한 번의 활동으로 두 규칙을 충족한다. 근거: https://eur-lex.europa.eu/eli/dir/2002/0015/oj ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

운전 휴게 BREAK(β), β는 중단 없는 적격 휴게 분:

$$
(c',b')=\begin{cases}
(0,0)& \beta\ge45\\
(0,0)& b=1,\ \beta\ge30\\
(c,1)& \beta\ge15\\
(c,b)& \beta<15
\end{cases}
$$

단, 법정 한도를 이미 위반한 과거 기록은 휴게를 끝냈다고 사라지지 않는다. 위 수식은 휴게 종료 시점의 운전 카운터 전이만 나타낸다. 순서 30+15는 그 두 구간만으로는 적격 분할 완료가 아니다. 연속된 휴게는 실제 중단 여부를 기준으로 병합한다. 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.7 .

일일휴식 일정 [s,s+R]의 단순 정규/단축 경우:

$$
s+R\le r_d+1440,\quad R\ge660\ \text{(regular)}\quad\text{or}\quad R\ge540\ \text{(reduced, }u<3\text{)}
$$

위 식은 최소 필요 휴식 R을 마감 내 확보하는 조건이다. 실제 휴식이 더 오래 계속될 수 있으므로 그 경우에도 적격 부분을 24시간 안에 확보했는지 검사하고 새 기준 r_d는 실제 휴식 종료로 기록한다. 분할 정규휴식은 앞서 연속 180분 이상을 적격 휴식으로 취하고 뒤에 연속 540분 이상을 확보했는지 검사한다. 일일휴식 완료 시 c,D,W 및 분할 상태를 갱신하되 주간 카운터와 보상채무는 유지한다. 주간휴식 시작은 s_w≤r_w+8640분, 정규/단축 주간휴식과 보상 여부는 별도 판정한다. 주간휴식 완료가 법정 주의 운전 합계를 리셋하지 않으며, 법정 주가 바뀌어도 일일 운전·연속운전이 리셋되지 않는다. 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4,6,8 .

[제안] 4개월 평균은 일 단위 이력과 사전에 설정한 법정 참조기간으로 검사한다. 단기 판이 4개월을 커버하지 못하면 그 적합성은 UNKNOWN으로 보고, 임의 0시간 이력으로 보충하지 않는다. 시간대 및 DST 변환은 법정 주/야간 창에만 명시 적용하고 경과시간은 절대시간으로 측정한다. 휴게 가능한 장소에 도달하기 전에 한도를 초과하는 이동은 금지하고, 도로를 임의 지점에서 정지할 수 있다고 가정하지 않는다. 근거: https://doi.org/10.1007/s13676-012-0014-9 ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj .

### 2.4 경로·일정 최적화 방법 비교

[제안/정식화] 시간창과 수거·납품 제약을 다음과 같이 표현할 수 있다.

$$
T_{j}^{start}\ge T_i^{start}+s_i+\tau_{ij}(T_i^{end})+B_{ij}+A_{ij},\quad a_i\le T_i^{start}\le b_i
$$

T는 서비스 시작/종료 절대분, s_i는 서비스 근로분, τ는 예상 순수 운전분, B는 순 추가 휴게·휴식분, A는 그와 중복되지 않는 대기·기타 지연분이다. 같은 시간에 두 활동을 이중 합산하지 않는다. 실제 이벤트에서는 도착 후 고객 개방까지 대기할 수 있다. 수거와 납품 서비스 시작 순서 T_pick≤T_drop 및 실제 화물 귀속을 검사한다. 참고: https://developers.google.com/optimization/routing/dimensions ; https://developers.google.com/maps/documentation/route-optimization/concepts/base-structure ; https://doi.org/10.1287/trsc.1070.0226 .

| 방법·문헌(저자/연도/학술지) | 원리와 적합성 | 한계 |
|---|---|---|
| Goel, 2009, Transportation Science 43(1):17–26, Vehicle Scheduling and Routing with Drivers’ Working Hours. https://doi.org/10.1287/trsc.1070.0226 | 대규모 이웃 탐색(LNS)과 운전·휴게·서비스 일정 생성 | 초기 EU 규정 중심. 2026년 현행 전체 제약 구현 증거 아님 |
| Goel, 2010, Transportation Science 44(4):429–441. https://doi.org/10.1287/trsc.1100.0330 | 고정 방문 순서에 대한 일정 존재 여부 탐색; 논문 범위에서 가능해가 존재하면 찾는 완전성 주장 | 현행 규칙·모든 국가 근로법의 완전성을 자동 보증하지 않음. 저자 정오표 https://www.telematique.eu/wp-content/uploads/2013/10/Erratum.pdf 적용 필요 |
| Kok, Meyer, Kopfer, Schutten, 2010, Transportation Science 44(4):442–454. https://doi.org/10.1287/trsc.1100.0331 ; https://www.utwente.nl/en/bms/iebis/oldfiles/ex-colleagues/kok/vrptw_with_driving_regulations.pdf | 제한된 동적계획법 및 휴게 일정 휴리스틱, 롤링 호라이즌 확장 | 휴리스틱은 존재하는 해를 놓칠 수 있음; 논문의 full legislation 표현은 당시 범위의 주장 |
| Goel, 2012, EURO Journal on Transportation and Logistics 1(4):285–306. https://doi.org/10.1007/s13676-012-0014-9 | 고정 방문 경로의 최소 소요시간 MIP와 DP; 고객·적정 휴게소에서 휴식 | 지역별 실제 휴게시설 자료 필요; 공개 초록 확인 |
| Goel & Vidal, 2014, Transportation Science 48(3):391–412. https://doi.org/10.1287/trsc.2013.0477 ; 공개 2012 원고 https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf | 인구 기반 메타휴리스틱, 국소 탐색 및 라벨링으로 경로 평가 | 비교 결과는 모의 벤치마크, 실제 사업의 인과 추정 아님 |
| Goel & Irnich, 2017, Transportation Science 51(2):737–754. https://doi.org/10.1287/trsc.2016.0678 | branch-and-price로 VRTDSP의 최적해 증명 | 논문/공개 초록의 실험 범위와 다른 규정은 별도 검증 |
| Goel, 2018, Transportation Research Part E 114:144–162. https://doi.org/10.1016/j.tre.2018.02.011 | 유럽 도로운송의 법적 요건, 선행 방법의 간극 분석 | 2020·2024 개정 전; 초록을 확인했으며 원문 수치 not found |
| Tilk & Goel, 2020, European Journal of Operational Research 283(1):108–124. https://doi.org/10.1016/j.ejor.2019.10.038 ; https://logistik.bwl.uni-mainz.de/files/2019/11/TilkGoel_BidirectionalVRTDSP.pdf | 양방향 라벨링 + branch-price-cut, 순방향 전용보다 빠른 계산 결과 | 규칙·대상 사례에 종속, 온라인 시스템의 지연 보증 아님 |
| Goel, 2008, Dynamics in Logistics, pp.95–102. https://doi.org/10.1007/978-3-540-76861-3_8 | 운송 요청이 동적으로 도착하는 경로 배차에 HOS 반영 | 공개 초록 확인. 지역 공장 연결망 실적 검증 아님 |

[연구/논쟁] 2010 논문에서 포괄적인 규정을 다뤘다는 설명이 있더라도, Goel의 2018 연구는 도로운송 최적화의 남은 법적 공백을 지적한다. 따라서 논문 제목의 full/all이라는 표현을 현대 법규 전부라고 해석하지 않는다. https://doi.org/10.1287/trsc.1100.0331 ; https://doi.org/10.1016/j.tre.2018.02.011 .

### 2.5 TAKT에 적합한 라벨링과 탐색 알고리즘

[제안] 위치 i에 도달한 부분 경로의 라벨은 L=(i,S_d,S_h,S_k,T,cost,parents)로 둔다. 각 후보 활동 a에 대해 resource extension function:

$$
L'=F_a(L),\quad L'\in\mathcal{L}_{i'}\ \text{iff all relevant guards are true}
$$

L은 라벨, F_a는 자원 상태 전이, i'는 다음 위치 또는 같은 위치의 활동 이후 상태, cost는 계획 비용(통화 또는 게임 비용 단위)이다. 운전, 정차 서비스, 휴게, 일일·주간휴식 및 인계 활동을 열거한다. 라벨 지배 제거는 위치·화물·자원 연결·법정 주·분할 단계·휴식 채무가 호환되고, 한 라벨에서 가능한 미래 행동을 다른 라벨도 합법적으로 실행할 수 있음이 증명될 때만 허용한다. 단순히 도착시각과 운전 누적이 작다고 지배시켜서는 안 된다. 근거: Tilk & Goel 공개 원고의 REF와 순·역방향 라벨링 https://logistik.bwl.uni-mainz.de/files/2019/11/TilkGoel_BidirectionalVRTDSP.pdf ; Goel 정오표 https://www.telematique.eu/wp-content/uploads/2013/10/Erratum.pdf .

경로 생성과 선택을 분리할 경우 표준적인 집합분할 정식화의 예:

$$
\min\sum_{r\in\mathcal{R}}c_r x_r,\qquad
\sum_{r\in\mathcal{R}}a_{ir}x_r=1\quad(\forall i),\qquad x_r\in\{0,1\}
$$

R은 시간창·HOS·적재가 가능한 후보 경로 집합, a_ir은 경로 r이 서비스 i를 수행하는지(0/1), x_r은 경로 선택, c_r은 비용이다. 여기에 운전자·트랙터·트레일러별 겹침 금지, 화물 분할 허용 여부, 순서 및 각 자원의 인계 제약을 추가한다. 단순히 차량 수 제한만으로 동일 기사 중복 배정이 방지되지 않는다. 이 식은 본 보고서의 간략 정식화이며 논문의 모든 절단식·가격화 식을 옮긴 것은 아니다. 근거: https://doi.org/10.1287/trsc.2016.0678 ; https://doi.org/10.1016/j.ejor.2019.10.038 .

온라인 배차의 권장 절차:
1. 후보 경로를 생성하고 각 정차에서 물리 용량과 화물 선후관계를 갱신한다.
2. 현재 기사 상태에서 다음 적격 휴게·휴식 장소까지의 도달 가능성을 검사한다.
3. 빠른 결정에는 제한 라벨링/삽입 탐색을 사용하고, 짧은 경로에서는 완전탐색 오라클로 결과를 검증한다.
4. 해를 찾지 못한 제한 탐색은 UNKNOWN으로 분류하고, 확인된 안전한 기존 계획을 유지하거나 다른 기사/트랙터를 배정한다.
5. 실제 도착·하역·수거·교대마다 확정 상태로 다시 계획하고, 이미 지나간 위반은 감사기에서 지우지 않는다.
6. 모든 후보가 법적·물리적 하드 제약을 통과한 뒤 공장 정지비용, 지각비용, 운송비용에 따라 순위를 매긴다.

근거: https://doi.org/10.1287/trsc.1100.0330 ; https://doi.org/10.1287/trsc.1100.0331 ; https://doi.org/10.1007/s13676-012-0014-9 ; https://doi.org/10.1016/j.ejor.2019.10.038 . 배차 절차 및 제안한 UNKNOWN 정책은 본 보고서의 설계다.

## 3. (c) 유효 수송능력의 정량적 감소

### 3.1 지표와 분모

[제안] 차량의 개수, 운전자 시간, 운송량은 상호 대체 가능한 단위가 아니다. 실험 팔 a에 대해:

$$
U_{drive}^{tractor}=\frac{\sum_k T_{k,drive}}{\sum_k T_{k,available\ calendar}},\qquad
U_{drive}^{driver}=\frac{\sum_d T_{d,drive}}{\sum_d T_{d,rostered}}
$$
$$
Q_a=\sum_{i:C_i\le H}q_i,\quad
Q_a^{on}=\sum_{i:C_i\le \min(H,b_i)}q_i
$$
$$
L_Q=1-\frac{Q_{HOS}}{Q_0},\qquad
I_N=\frac{N_{HOS}-N_0}{N_0},\qquad
L_N=1-\frac{N_0}{N_{HOS}}=\frac{I_N}{1+I_N}
$$

T는 시간(시간/틱 중 하나로 통일), k는 트랙터, d는 기사. available calendar는 실험에 등록된 트랙터의 동일 관측기간(정비·휴식 포함 여부 사전 고정), rostered는 기사에게 배정된 관측 근무창(휴게 포함 여부 명시). H는 관측 종료, C_i는 실제 납품 완료시각, b_i는 납기, q_i는 완료된 납품량(개 또는 kg), N은 동일 서비스 목표를 만족하는 트랙터 수. Q0 또는 N0가 0이면 상대 지표는 NA로 기록한다. L_N은 동일 수요에서 단위 차량당 생산성의 역수 환산이며 실제 고정 차량 수에서의 Q 감소와 동일하지 않다. 시간 기준 연구 지표의 근거: https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf Table 4–5 . Q와 L의 정의는 본 보고서의 평가용 제안이다.

화물 단위 kg·팔레트·부품 개수 및 적재 톤-km를 각각 보고한다. 화물 f의 운송량 m_f [t]와 실제 적재 이동 구간 거리 l_e [km]로 적재 톤-km=Σ_eΣ_(f on e)m_f l_e. 화물 대기시간과 트랙터 대기는 별도 로그다. 정시율은 내부 브리프의 작업지시 기준 정의와 납품 기준을 별도 기록한다(프로젝트 내부 자료 00-PROJECT-BRIEF.md, 공개 URL not found).

### 3.2 법정 한도에서 계산한 조건부 감소

[계산] 다음은 규칙만으로 얻은 수학적 예시이며 실측·일반화된 효과가 아니다. 출처: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.6–8 .

| 조건(나머지 제약·수요는 동일하다고 가정) | 계산식 | 수치 |
|---|---|---:|
| 반복 가능한 연속운전/휴게만의 국소 비율 | 4.5/(4.5+0.75) | 운전 85.71%, 손실 14.29% |
| 8시간 창에서 수요가 항상 있고 모두 운전 가능, 휴게 45분을 창 내 삽입 | (8−0.75)/8 | 운전 90.625%, 손실 9.375% |
| 9시간 순운전을 끝내고 바로 적격 일일휴식에 들어갈 수 있는 경우, 중간 휴게 1회 | 9/(9+0.75) | 운전 92.31%, 휴게 포함 구간 기준 손실 7.69% |
| 10시간 연장 일일운전, 각각 4.5 h 후 45 min 휴게 2회 | 10/(10+1.5) | 운전 86.96%, 휴게 포함 구간 기준 손실 13.04% |
| 24시간 달력, 단일 기사, 일반 일일운전 상한 | 9/24 | 운전 ≤37.5%, 24시간 대비 감소 ≥62.5% |
| 두 법정 주 달력 전체, 기사 1명, 90 h 상한 | 90/(14×24) | 운전 ≤26.79%, 상시운전 비교 감소 ≥73.21% |
| 운전 휴게 45분이 이미 예정된 실제 적격 무근로 대기와 전부 겹침 | max(0,45−45) min | 순 추가 대기 0분 |

주: 위 24시간 산술은 하나의 일일운전/휴식 주기와 24시간 기준을 맞춘 경우의 설명이며, 임의의 이동 24시간 창에 9시간 상한이 성립한다는 뜻이 아니다. 한 주의 56시간, 두 주의 90시간, 평균 근로시간 및 서비스시간을 동시에 고려하면 단순 9×일수는 과대 추정할 수 있다. 주간 56/168=33.33%는 단일 법정 주 상한 비교일 뿐이고 장기간 유지할 수 없다. 위 비율들을 서로 더하거나 곱해 하나의 감산율로 쓰면 안 된다. 휴게와 휴식, 근로시간 제약이 겹치기 때문이다. 참고: https://eur-lex.europa.eu/eli/dir/2002/0015/oj ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

### 3.3 가장 직접적인 비교: Goel–Vidal 국제 HOS 연구

[연구] Asvin Goel, Thibaut Vidal (2014), *Hours of Service Regulations in Road Freight Transport: An Optimization-Based International Assessment*, Transportation Science 48(3):391–412, https://doi.org/10.1287/trsc.2013.0477 . 수치의 직접 원문은 동일 저자 2012년 CIRRELT-2012-08 공개 작업논문 §5.2 Table 4–5: https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf .

실험 조건: Goel(2009)의 변형 Solomon 사례에 긴 시간창의 야간 부분을 제외한 변형을 더 사용했다. 개별 사례별 차량 상한을 두고 거리를 주목적으로 최적화했고, 알고리즘 5회 중 우수 해를 비교했다. 따라서 아래 차량 합계는 거리 최적화에서 얻은 해의 차량 수 합계이지 동일 수요에 대한 최소 차량 필요량의 증명은 아니다. EU No split, Split, All은 해당 논문에서 당시 모델링한 유연 규칙 범위이며 2026년 모든 법령을 뜻하지 않는다. 원문 §5.2: https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf .

| 규칙 | 사례 전체 차량 수 합계 CNV | 누적 거리 CTD(벤치마크 거리단위) | 무규제 대비 거리 증가 | 무규제 대비 차량 증가(본 보고서 계산) | 역수 환산 손실 L_N(계산) |
|---|---:|---:|---:|---:|---:|
| None | 411 | 50,946.68 | 0% | 0% | 0% |
| EU No split | 452 | 53,450.26 | 4.9% | 9.98% | 9.07% |
| EU Split | 447 | 53,059.78 | 4.2% | 8.76% | 8.05% |
| EU All | 440 | 52,517.07 | 3.1% | 7.06% | 6.59% |

출처: Table 4, https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf . 차량 증가 계산 예: (440−411)/411=7.06%; 역수 환산: 1−411/440=6.59%. 동일 차량 수로 6.59%의 물량이 반드시 감소한다는 뜻이 아니다.

| 규칙 | Table 5의 All 행 CSD(hh:mm) | CSD 기준 증가(계산) | OD(일정시간 대비 평균 on-duty 비율) |
|---|---:|---:|---:|
| None | 5461:15 | 0% | 49.75% |
| EU No split | 6726:37 | 약 23.17% | 40.44% |
| EU Split | 6583:28 | 약 20.55% | 41.08% |
| EU All | 6252:09 | 약 14.48% | 43.19% |

출처: Table 5, https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf . CSD는 원고에 기재된 일정 소요시간 집계의 All 행을 그대로 사용하며 시간:분 형식이다. OD는 순수 운전비율이 아니라 on-duty 비율이므로 100−OD를 전부 HOS 비용이라고 할 수 없다. 고객 시간창, 대기 및 경로 변화가 섞여 있다. EU All 대 None의 OD 차이는 −6.56%p이고, 역수 시간 기준 예시 1−5461.25/6252.15≈12.65%는 다른 지표다. 고정 운송량을 같은 자원으로 운송한다는 단순 역수 해석만 가능하다.

전이 조건: 긴 운행 및 복수일 시간창, 동일 차량·기사 배정 방식, 적재 서비스시간, 허용 휴게 위치가 유사해야 한다. 지역 자동차 부품 운송은 도크 근무비중, 긴급 수요, 공장 재고 동기화, 교대 인력 등에 따라 효과가 달라질 수 있으므로 위 수치를 TAKT 입력으로 고정하지 않는다. 관련 모형 근거: https://doi.org/10.1287/trsc.2013.0477 ; https://doi.org/10.1007/s13676-012-0014-9 .

### 3.4 근로시간 제약 추가 효과: Kok 외

[연구] A. L. Kok, C. M. Meyer, H. Kopfer, J. M. J. Schutten (2010), Transportation Science 44(4):442–454, https://doi.org/10.1287/trsc.1100.0331 . 대학 공개 원고 §4, Table 3–4: https://www.utwente.nl/en/bms/iebis/oldfiles/ex-colleagues/kok/vrptw_with_driving_regulations.pdf .

실험은 변형 Solomon의 6개 군을 비교한다. 계획 기간 144시간, 서비스시간 1시간, 운전속도 5 벤치마크 거리단위/h. 시간창도 도달 가능하도록 변형한다. 연구는 기존 기본 운전 규칙에 근로 규칙 추가, 이후 합법적 유연 규칙 추가를 차례로 비교했다.

| 사례군 | 근로 규칙 추가: 차량 경로 변화 | 거리 변화 | 이후 유연 규칙 추가: 차량 변화 | 거리 변화 |
|---|---:|---:|---:|---:|
| c1 | 0% | −1.67% | −2.15% | −1.29% |
| c2 | +15.00% | +8.31% | −8.70% | −7.27% |
| r1 | 0% | +0.30% | −3.45% | −1.15% |
| r2 | +4.82% | −0.32% | −6.90% | −1.15% |
| rc1 | 0% | −0.04% | −2.44% | +1.71% |
| rc2 | +4.62% | −0.17% | −4.41% | −1.36% |

출처: Table 3,4 https://www.utwente.nl/en/bms/iebis/oldfiles/ex-colleagues/kok/vrptw_with_driving_regulations.pdf . 논문이 보고한 평균은 근로 규칙 추가 시 차량 경로 +3.89%, 거리 +0.96%; 유연 규칙 추가 시 차량 −4.28%, 거리 −1.54%. 분모는 각각 그 직전 방법이다. 유연 규칙으로 차량 수가 감소한 것은 합법적 일정 선택이 개선된 것이며 휴식을 불법적으로 줄였다는 뜻이 아니다. 최적화 방법과 탐색 오차가 포함되어 단일 사례에서 거리 감소가 나타날 수도 있다. TAKT에 전이하려면 도크 작업량과 대기 분류를 독립적으로 확인한다.

### 3.5 실제 운송에 가까운 관측 및 상충 증거

[관측] European Commission DG MOVE, Windisch, Gibson, Loehr, Rass-Masson, Meura, Morel, Markowska, Pastori, Sitran (2016), *Ex-post evaluation of social legislation in road transport and its enforcement*, 최종보고서, Table 6-12. https://transport.ec.europa.eu/system/files/2016-09/2016-ex-post-eval-road-transport-social-legislation-final-report.pdf .

2014년 독일 기사 2,916명 인터뷰(ZF Friedrichshafen 자료를 평가보고서가 인용):

| 운송 유형(원문 분류) | 응답 기사 비율 | 주당 평균 운전시간 |
|---|---:|---:|
| Local (<50 km) | 9.9% | 22.6 h |
| Regional (<150 km) | 30.3% | 30.0 h |
| 국내 장거리 | 32.6% | 38.6 h |
| 국제 장거리 | 27.2% | 41.5 h |
| 전체 | 100% | 35.5 h |

출처: 위 EU 보고서 Table 6-12. 이 조사에서 운전시간은 명목 주간 운전 상한 56시간보다 낮다. 그러나 차이는 곧 HOS로 잃은 용량이 아니다. 근로시간, 수요, 정차와 휴무의 기여도를 분리할 비교군이 없으며 평가보고서 자체도 이전 조사와 직접 시계열 비교가 어렵다고 지적한다. 보고서는 기존 3820/85에서 561/2006으로 바뀐 효과를 평가한 것으로, HOS가 전혀 없는 경우와의 비교가 아니다.

[논쟁/외적 타당성] 미국 GAO의 HOS 평가에서도 관측된 행동 변화의 인과적 귀속과 대표성에 제한이 있다고 지적했다. 미국 ATRI는 2013년 규제 변경 후 조사 참여 운송업체의 80% 초과가 생산성 저하를 보고했다고 발표했다. 이는 저하를 보고한 업체의 비율이지 수송능력 80% 감소가 아니다. 서로 다른 규칙과 조사방식이며 EU 지역 물류에 전이할 수 없다. 출처: U.S. GAO (2015), GAO-15-641, https://www.gao.gov/assets/gao-15-641.pdf ; ATRI (2013), https://truckingresearch.org/2013/11/atri-study-identifies-significant-operational-and-economic-impacts-from-new-hours-of-service-rules/ . GAO 자료는 웹에서 확인된 표 요약, ATRI는 기관의 공식 발표를 사용했다.

[미확인] 동일 공장망에서 HOS만 ON/OFF로 분리한 공개 EU 타코그래프+차량·트레일러·화물·도크 로그, 제조업 밀크런 전용 기사당 용량 손실의 신뢰구간, BMW Leipzig/Regensburg 등 개별 사업장 실측 HOS 감산율: not found. 따라서 추정해야 하는 값은 지역 운송 모형의 결과이지 문헌에서 고정해 옮길 계수가 아니다.

## 4. 트랙터·트레일러·화물·기사의 기여 분리

[법정] HOS는 기사 활동 기록에 귀속되며 같은 차량 안의 복수 기사도 각각 기록한다. 복수 운전자 운송에는 다른 일일휴식 기한 및 적격 휴게 조건이 적용된다. 단순 교대가 법정 휴식에 해당하는 것은 아니다. 근거: https://eur-lex.europa.eu/eli/reg/2014/165/oj/eng Art.34 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.7,8 .

[제안] 다음 이벤트를 독립 기록한다.

| 자원 | 상태 및 용량 손실의 계측 |
|---|---|
| 기사 | DRIVE/WORK/AVAILABILITY/BREAK/REST; 적격 휴게 종료, 주간휴식 채무, 법정상 추가 운전 불가 시간 |
| 트랙터 | 실제 이동, 서비스 지원, 휴게로 정지, 기사 부재, 트레일러 부재, 정비, 유휴 |
| 트레일러 | 연결, 이동, 도크 주차, 적재대기, 하역대기, 연결할 트랙터 부재; 화물 유지 |
| 화물 | 출고 대기, 트레일러 탑재, 적재 운송, 휴게 중 지연, 실제 하역·인수 완료 |

각 이벤트에는 start/end tick, driverId, tractorId, trailerId, freightIds, locationId, activity, eligibility, reason, planVersion, ruleVersion, stateBefore/stateAfter를 저장한다. 근거: 위 타코그래프 법령과 수거·납품 모델 https://developers.google.com/maps/documentation/route-optimization/concepts/base-structure ; 제안한 자원별 레코드 형식은 자체 설계다.

단일 기사 고정배정에서는 기사의 휴게가 트랙터 정지를 유발할 수 있지만 교대 가능하면 트랙터 이동과 그 기사 휴식이 동시에 일어날 수 있다. 트레일러 교환 시 화물의 위치와 트레일러 ID는 유지되고 연결 트랙터만 바뀔 수 있다. 이러한 경우를 별도 상태로 모델링하며, 기사 2명을 같은 차량에 탑승시키는 multi-manning과 릴레이 교대는 서로 다른 운영 방식으로 둔다. 멀티매닝 법정 조건의 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 자원 교환은 본 보고서의 시뮬레이션 제안이다.

자원 결합 병목을 알아보기 위한 실험 지표(제안):

$$
\Delta_d Q=Q(n_d+1,n_k,n_h)-Q(n_d,n_k,n_h)
$$
$$
\Delta_k Q=Q(n_d,n_k+1,n_h)-Q(n_d,n_k,n_h),\quad
\Delta_h Q=Q(n_d,n_k,n_h+1)-Q(n_d,n_k,n_h)
$$

n_d, n_k, n_h는 각각 기사·트랙터·트레일러 수이며 Q는 동일 기간 완료 물량이다. 각 차이는 추가 1자원당 한계 완료량이다. 교호작용은 예를 들어 기사와 트랙터 동시 증설 효과에서 두 개별 증설 효과를 뺀 값으로 본다. 모든 자원이 동시에 제한인 틱을 독립 합산하면 전체 손실이 이중계상될 수 있다. 원인 중복 틱을 bitset으로 저장하고 배타적 분류 또는 명시적 반사실 실험으로 비교한다. 근거가 되는 별도 경로·자원 제약 및 스케줄링 연구: https://doi.org/10.1287/trsc.2016.0678 ; https://doi.org/10.1016/j.ejor.2019.10.038 . 정확한 지역 공장망 기여 분해 계수의 공개 실측은 not found.

## 5. (d) 공개 데이터·벤치마크·오픈소스

| 자원 | 실제 확인한 제공물 | 접근·이용조건 / 제약 |
|---|---|---|
| Asvin Goel의 VRTDSP instances | Solomon 변형 테스트, VRTDSP_Instances.zip, 시간은 분, 좌표 유클리드 거리의 정수부가 운전분, 거리단위는 운전분/12. https://www.telematique.eu/research/downloads/ | 공개 다운로드 링크 확인. 명시적 재배포/상업사용 라이선스 not found. ZIP 바이트·해시는 이번에 미검증. 원본 라이선스를 확인 전 재배포하지 않음 |
| Goel의 2010년 논문 정오표 | 일정 생성 수정 도식. https://www.telematique.eu/wp-content/uploads/2013/10/Erratum.pdf | 공개 PDF. 별도 재사용 라이선스 not found. 코드 구현 시 논리 독립 구현 |
| Kok 외 공개 원고 | 입력 생성·수치표·제약 및 알고리즘. https://www.utwente.nl/en/bms/iebis/oldfiles/ex-colleagues/kok/vrptw_with_driving_regulations.pdf | 공개 열람. 소스코드 및 소프트웨어 라이선스 not found |
| Goel–Vidal CIRRELT 작업논문 | 규칙별 경로/거리 및 일정 표, Appendix 상세 사례. https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf | 공개 열람, 출판본 DOI https://doi.org/10.1287/trsc.2013.0477 . 저자 전체 구현 공개 저장소 및 코드 라이선스 not found |
| Tilk–Goel 공개 저자 원고 | 라벨링/정확 최적화 방법 및 사례. https://logistik.bwl.uni-mainz.de/files/2019/11/TilkGoel_BidirectionalVRTDSP.pdf | 공개 열람; 재사용 가능한 소스코드 및 라이선스 not found |
| Google OR-Tools | RoutingDimension, SetBreakIntervalsOfVehicle, SetBreakDistanceDurationOfVehicle. https://or-tools.github.io/docs/cpp/classoperations__research_1_1RoutingDimension.html | 소프트웨어 Apache-2.0: https://github.com/google/or-tools . 일반 경로/휴게 API이며 EU Art.6–8 및 Directive 전체 구현은 아님 |
| EU Commission 평가 | 운송업 설문·활동 관련 집계표. https://transport.ec.europa.eu/system/files/2016-09/2016-ex-post-eval-road-transport-social-legislation-final-report.pdf | 공개 보고서. 익명화된 응답 원시 행, 개별 기사·트레일러 연결 로그와 재배포 조건 not found |
| FMCSA Commercial Motor Vehicle Driver Restart Study | 미국 운행·근로 일정, ELD 등을 수집한 자연주의 연구, 공개사용 데이터셋 제공 안내. https://www.fmcsa.dot.gov/safety/research-and-analysis/commercial-motor-vehicle-driver-restart-study ; https://doi.org/10.21949/1502650 | 공개 자료. 235명 자료, 181명 5개월 완료(최종보고서). 미국 구규칙 비교이므로 EU 법적 판정용 아님. 데이터 세부 라이선스·필드·원시 접근 조건은 not found, 다운로드·검증 미실시 |
| EU 개별 활동 로그 API | Samsara tachograph 활동 및 파일 조회 문서. https://developers.samsara.com/docs/tachograph-guide | EU 고객용 API. 공개 실측 자료 아님. 해당 고객의 권한 필요 |

[관행/방법] OR-Tools의 break interval은 서비스와 겹치지 않도록 제약할 수 있고 시간 차원의 slack을 증가시킬 수 있다. 반면 해당 break-distance 메서드의 route 시작·종료 경계 가정 및 누적 차원의 의미가 실제 운전자 이력과 일치하는지 확인해야 한다. 단일 시간 차원에 운전·서비스·대기를 모두 넣은 후 270분 규칙을 설정하면 순수 운전 한도와 동일하지 않다. 휴게가 도로 구간 중간에 위치할 수 있는 일반 API 역시 실제 휴게 장소를 자동 보장하지 않는다. 출처: https://or-tools.github.io/docs/cpp/classoperations__research_1_1RoutingDimension.html ; https://developers.google.com/optimization/routing/dimensions .

채택 제안: OR-Tools는 외부 독립 경로·일정 비교기 또는 소규모 MIP/CP 구성요소로 사용하고, TAKT의 운전자 상태기계와 활동 로그 감사기는 자체 구현한다. 2020·2024 개정 및 국가별 근로 규칙까지 전부 구현하고 검증된 범용 오픈소스 HOS 엔진의 코드와 라이선스는 not found. 공개 데이터 다운로드 가능성과 코드의 법적 재사용 허용은 서로 다른 문제다.

## 6. (e) 재현 가능한 TAKT 검증 계약

### 6.1 기본 판 및 검증 데이터 설계

[제안] 기존 내부 브리프의 4개 상수만을 사용한 모델을 B1으로 취급하고, 실제 코드를 읽기 전 B1에 없는 규칙을 단정하지 않는다. 독립 실험 팔:

| 팔 | 모델 | 목적 |
|---|---|---|
| B0 | HOS 없음(나머지 수요·운송·적재·시간창 동일) | 비현실적 반사실 상한; 실제 운행 후보 아님 |
| B1 | 현재 활성 기본 HOS 코드 | 현행 기준판. 실구현 해시와 설정을 사전 봉인 |
| B2 | 정규 휴게/휴식 + 주/2주/근로시간, 실제 장소·기한 | 확장된 제한 프로필 |
| B3 | B2 + 적법한 분할·연장·단축 및 보상 규칙 | 일반 단독기사 프로필의 유연성 |
| B4 | B3 + 허용된 교대 인계 및 별도 기사 배정 | 기사와 물리차량의 병목 분리 |

원문 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj ; https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf . 팔 정의는 제안이다. B3는 미구현 국가 규칙을 포함하지 않는 한 완전한 법적 준수라고 표시하지 않는다.

### 6.2 고정 사건 추적 시험(정답을 수작업으로 사전 작성)

단위는 경과 분; 틱=분×2. 시작 시 단독기사 D=0,c=0, 최근 적격 일일·주간휴식 종료가 t=0, 이전 주 운전 0, 기타 근로 이력 적법, 정상 낮 시간/야간근로 제한 비활성인 합성 사례. 하루를 넘는 검사는 별도 시작 시각을 사용한다. 트레일러 용량 5 팔레트, 모든 팔레트의 질량·형상이 허용 범위라고 가정하며 실제 도로 중간 정차는 금지한다. 수치는 외부 실측이 아니라 법령 기반 자체 fixture이다.

기본 경로 depot→A(240분)→B(30분)→C(60분). A 서비스 30분(4개 수거), B 서비스 30분(2개 하역 뒤 3개 수거), C 서비스 15분(5개 하역). A/B/C는 허용 휴게 장소이고 그 사이에는 추가 장소가 없다고 가정. 모든 시간창은 별도 명시한 완료 납기 외 넓다. C에서 즉시 일일휴식을 취할 수 있는 장소가 있다고 가정한다.

| 사건 | B0 HOS off 시각(분) | B2 HOS on 시각(분) | 출발 시 적재량 |
|---|---|---|---:|
| A 도착 | 240 | 240 | - |
| A 수거 종료 | 270 | 270 | 4 |
| B 도착(누적 순수운전 270분) | 300 | 300 | - |
| B 적격 휴게 | 없음 | 300–345 | - |
| B 하역·수거 종료 | 330 | 375 | 5 |
| C 도착 | 390 | 435 | - |
| C 완료 | 405 | 450 | 0 |

위 HOS on 일정은 c가 270에서 45분 휴게로 0이 되고, 최종 D=330분, 실제 근로=330+75=405분이며 일일 근로 휴게 30분 이상도 충족한다. 납기가 C 완료 435분이면 B0은 성공, B2는 실패(15분 지각); C 완료 납기가 450분이면 B2도 성공한다. 실제 도크 타이밍에 따라 다른 합법 일정이 있는 경우 탐색 결과는 더 이르거나 같을 수 있으므로 이 표는 고정 활동 순서의 재생값이다. 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.7 ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj Art.5 .

| ID | 입력 및 검사 | 기대 결과(사전 정답) |
|---|---|---|
| T01 | c=539틱, 1틱 운전 | c=540, 적법; 다음 추가 1틱 운전은 적격 휴게 없으면 금지 |
| T02 | c=540, 휴게 89틱 vs 90틱 | 89는 단독 완전 휴게 아님, 90이면 리셋 |
| T03 | A 작업 후 적격 15분, B 도착 후 30분 적격 휴게 | c 유지→리셋; C 완료 450분 |
| T04 | T03의 시간 합을 30분+15분으로 반전 | 두 구간만으로 운전카운터 리셋 금지, 같은 이후 운전은 불가 |
| T05 | B의 45분을 도크 하역 감시 근로로 변경 | BREAK로 인정 금지 |
| T06 | B 작업을 수거 먼저/하역 나중으로 변경 | 중간 적재 7>5라서 불가. 최종 5만 검사하면 오류 |
| T07 | B에서 새 트랙터로 교체, 같은 기사 c=270 | 기사 카운터 유지; 적격 휴게 없이 C로 출발 불가 |
| T08 | B에서 적법한 다른 기사(모든 카운터 0, 인계 근로 별도) 투입 | 새 기사 기준 검사, 이전 기사 카운터 유지, 트레일러와 화물 ID 유지 |
| T09 | 직전 주 45 h, 현재 주 44 h, 해당 주에 90분 추가 운전 요청; 일일 한도는 충분 | 90 h 두 주 한도 위반, 추가 60분까지만 가능. 중간에 주가 바뀌는 경우에는 주별 분할로 재계산 |
| T10 | 마지막 일일휴식 종료 후 720분, 안전한 다음 정차까지 90분, 정상 11 h 휴식만 허용 | 810+660>1440이므로 그곳에서 새 휴식 시작 불가; 다른 계획 필요 |
| T11 | T10에서 9 h 단축 휴식 권한 남음, 다른 제약 만족 | 810+540=1350≤1440이므로 그 휴식은 가능 |
| T12 | c=120분인 상태에서 운전 60분+기타 근로 300분이 연속되어 총 근로 360분 도달(초기 근로 이력 0으로 별도 지정하면 운전 누적 이력은 정합해야 함) | 적격 근로 휴게 없이는 추가 근로 불가. 실제 fixture는 c와 W의 초기 이력을 함께 설정하여 360분 경계 검사 |
| T13 | 주간휴식 종료 이후 144 h에 도달하나 그 전에 다음 합법 휴식지에 도달할 수 없음 | 경로를 그 전에 거부 또는 변경 |
| T14 | 일요일 자정 경계에서 c,D가 남아 있음 | 법정 주 카운터만 이동/갱신, c,D 유지 |
| T15 | 유효한 3 h+9 h 분할 일일휴식 vs 9 h+3 h | 전자는 정규 분할 가능; 후자는 두 구간만으로 정규 분할 아님. 9 h 단축 휴식 여부는 별도 |
| T16 | 단축 주간휴식 24 h 후 보상 21 h 누락, 기한 도래 | 보상 규칙 위반; 상태 저장/복원 후에도 누락 감지 |

T12를 구현할 때는 구체적으로 c=0,W=0에서 60분 DRIVE+300분 WORK 후 추가 1틱 WORK를 시도하는 정합된 초기 상태 fixture를 사용한다. 다른 항목의 모든 일일·주간·야간 제약은 해당 하나의 조건을 분리하도록 통제한다. 법령 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj . T06–08의 적재/자원 부분은 자체 회귀 검증 설계: https://developers.google.com/optimization/routing/dimensions ; https://developers.google.com/maps/documentation/route-optimization/concepts/base-structure .

### 6.3 독립 보류(held-out) 사례 및 반증

개발 시 T01–08과 기본 경로로 구현을 확정한다. T09–16과 다음 보류 사례는 규칙·기대값을 봉인한 후에만 시험한다. 시간 기준을 미리 정한 것이며 실제 실험을 한 것은 아니다.

H1: 동일 고정 경로에서 B가 적격 휴게 장소가 아니며 A에서 가능한 45분 휴게가 있음. A 도착 240, 서비스 종료 270, 휴게 270–315, B 도착 345, 서비스 종료 375, C 도착 435, 완료 450. 합법. A에서의 선행 45분 휴게를 고려하지 않고 B 도착까지 무조건 운전 후 휴게 장소를 찾는 탐욕 규칙은 가능 경로를 놓칠 수 있다. H1에서 고정 경로의 합법 일정이 있음에도 완전 오라클이 infeasible을 반환하면 실패. 반대로 A도 휴게 불가이고 B도 불가이며 중간에 가능한 정차지가 없으면 c=270을 넘기 전에 C에 도달 불가능하므로 고정 경로는 불가(다른 기사 또는 경로 없음). 근거: https://doi.org/10.1007/s13676-012-0014-9 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

H2: 이전 주 운전 45 h, 현재 주 44 h, 토요일 12:00, 기사 일일/연속 운전량은 0, 주간근로 및 휴식 기한 여유 충분. 다음 90분 무정차 운전이 필요하면 두 주 상한으로 불가. 교대·새 차량·새 납품 수락으로 카운터를 지워서는 안 된다. T09 변형을 일정 생성 오라클과 실제 이벤트 감사기에 독립 제공한다.

H3: 물량이 이미 적재된 트레일러가 B에 도착하고 기사 A의 c=270분이다. 기사 B는 합법적으로 즉시 운행할 수 있고 인계 근로 15분은 실제 기록한다. A는 45분 휴게, B는 15분 인계 후 60분 운전이 가능한 상황. 고정 1인 배정과 교대 허용 시에 대해 차량과 기사 자원의 분리 로그가 일치해야 한다. A의 휴게 중 트랙터가 B에게 배정되어 움직일 수 있으나 같은 운전자가 동시에 운전하는 이벤트는 절대 허용하지 않는다. 실제 지역 릴레이의 인계시간 계측 근거는 not found; 15분은 시험 입력이다.

### 6.4 독립 검증기 의사코드

다음은 자체 설계이며 완전한 현행 법령 라이브러리의 구현은 아니다. 기준: https://doi.org/10.1287/trsc.1100.0330 ; https://doi.org/10.1016/j.ejor.2019.10.038 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

    checkRoute(snapshot, remainingStops, ruleProfile):
        start = clone(snapshot)
        labels = {start}
        for stop in remainingStops:
            nextLabels = {}
            for label in labels:
                for segment in legalActivitySchedules(label, stop, ruleProfile):
                    state = replayWithDriverGuards(label, segment)
                    if state.valid and checkLoadAtEverySubEvent(state):
                        if withinTimeWindow(state, stop):
                            nextLabels.add(state)
            labels = safeDominancePrune(nextLabels)
            if labels.empty:
                return UNKNOWN if searchWasCutOff else INFEASIBLE
        for label in labels:
            if hasLegalContinuation(label, ruleProfile):
                return FEASIBLE, reconstruct(label)
        return UNKNOWN if searchWasCutOff else INFEASIBLE

    auditActualEvents(snapshot, events):
        independently replay chronological intervals
        partition at calendar week boundaries
        validate actual break eligibility and duration
        validate overlaps, counters, rest deadlines, compensation
        validate pickups, deliveries and load after each operation
        output violations, rule articles, event IDs and before/after states

작은 fixture에서는 도로 구간과 휴게 가능 정차점이 유한하고 모든 시간이 정수 틱이므로 무지배 제거 또는 검증된 지배 제거를 사용한 완전탐색을 오라클로 쓴다. 운영 탐색의 제한폭, 탐색시간을 별도 기록한다. 실제 일정 종료 시 다음 적법 휴식에 도달 가능한지도 검사하되 사용자가 요구하지 않은 허브 강제 복귀를 넣지 않는다. 즉시 계획 구간이 끝나더라도 기사 상태 및 장래 채무는 유지한다. 근거: https://doi.org/10.1007/s13676-012-0014-9 ; https://doi.org/10.1016/j.ejor.2019.10.038 .

### 6.5 외부 벤치마크 재현

[제안] Goel 배포 원본 ZIP을 받아 날짜·SHA-256·이용조건을 기록하고, 파일명과 형식을 확인한다. 학습용 군은 R1/C1, 보류용은 RC2 등 군 단위로 분리하고 보류 파일을 열어 튜닝하지 않는다. 선택 예: R101과 C101을 개발용, RC2 군을 검증용으로 사전 등록(실제 ZIP 내 파일명은 확인 후 확정). 다운로드 페이지: https://www.telematique.eu/research/downloads/ .

저자 원본의 운전시간 계산:

$$
\tau_{ij}^{min}=\left\lfloor\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}\right\rfloor,\quad
\tau_{ij}^{tick}=2\tau_{ij}^{min},\quad dist_{ij}=\tau_{ij}^{min}/12
$$

x,y는 원본의 좌표 단위, dist는 원본 벤치마크 거리단위이며 임의로 km라고 재명명하지 않는다. Goel–Vidal §5.2의 Table 4 재현에는 원본 외 야간 제거 시간창 변형과 차량 상한, 목표함수, 5회 탐색 조건을 재현해야 한다. 동일한 변형 없이 해당 표의 수치를 정답으로 사용하면 안 된다. 출처: https://www.telematique.eu/research/downloads/ ; https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf .

검증의 우선순위는 (i) 동일 입력의 독립 판정 일치, (ii) 출처에 기재한 실험조건으로 경로 수/거리/일정시간 비교, (iii) 공개 실험에서의 상대 변화 방향 비교이다. 벤치마크에는 공장 조립 수요와 트레일러 인계 등 TAKT 특징이 없는 경우가 있으므로 합성 테스트를 대체하지 않는다. 역사적 논문 규칙과 2026년 규칙을 서로 다른 ruleVersion으로 실행한다.

### 6.6 프로젝트 실제 판 실험과 합격 기준

[제안] 내부 30초 틱 Leipzig 24,780틱 판을 기본으로, Regensburg/Skoda 등 다른 설정 판 하나를 보류한다. 판 선정 가능 여부 및 구체적 코드 경로는 내부 브리프 외 미확인. 15개 탐색 시드와 30개 보류 시드를 사전 고정(각각 1001–1015, 2001–2030이라는 제안값). 공장 생산·주문·교통 등 외생 난수 스트림을 분리하고, 모든 팔에서 같은 시드로 공통 난수 사용. 내생 이벤트 호출 순서가 바뀌어도 외생 실현값이 달라지지 않도록 키 기반 난수를 검토한다. 이는 내부 프로젝트의 쌍대 비교 방침을 따른 자체 실험 설계이며 외부 사례별 시드 수에 대한 검증은 not found.

계측: 총/정시 납품, kg·팔레트·톤-km, 정시 작지 비율, 공장 정지틱, 법적 위반 건수·초과틱, 각 자원 상태시간, 도크 대기, 휴게와 원래 대기의 중첩, 운전자별 주간/두 주 시간, 미완료 주문 및 운송량, 총비용/비용 항목을 저장한다. 자원 수는 동일한 상태에서 먼저 비교하고, 별도 서비스 목표를 만족하는 최소 등록 기사·트랙터·트레일러 조합을 탐색한다.

쌍대 지표 예:

$$
d_s=Q_{B3,s}-Q_{B0,s},\quad
\bar d=\frac1n\sum_{s=1}^{n}d_s,\quad
CI_{95}=\bar d\ \pm t_{0.975,n-1}\frac{SD(d_s)}{\sqrt n}
$$

s는 시드, n은 짝 수, SD는 표본표준편차, t는 Student t 분위수. 분포가 비대칭이면 짝 단위 bootstrap도 사전 지정한다. 비율은 시드별 Q0=0인 경우 제외 규칙을 미리 고정하고 제외 개수와 절대 차이를 함께 보고한다. 통계적 비교 지표는 연구 설계 제안이고, 벤치마크 비교의 참고 문헌은 https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf .

내부 지각 비용은 작지 종료 시에만 발생해 끝까지 미완료인 작지가 비용을 회피할 가능성이 있다고 알려져 있다(내부 브리프 L22; 공개 URL not found). 그러므로 HOS로 인한 운송량 감소를 총비용 하나만으로 판정하지 않는다. 만기 H 이내의 작지는 완료 여부와 상관없이 별도 평가량으로 집계하며, 미완료 작지의 경과 지각을 별도 장부에 다음처럼 표시한다(제안, 기존 장부 덮어쓰기 금지).

$$
C_{late,accrued}=\sum_{i:r_i\le H}q_i p_i\max(0,\min(C_i,H)-b_i),\quad C_i=\infty\text{ if open}
$$

r_i는 작지 발행틱, b_i는 납기틱, C_i는 완료틱, q_i는 수량, p_i는 수량×틱당 비용률. 이는 기존 완료 시 청구 비용에 더하는 항목이 아니라 대체 비교 장부다. 정책의 경제성 판정 계약(상대 비용 한계/정시율 마진)은 프로젝트 소유자가 승인해야 하며 수치 임의 변경 금지. 이번 보고서는 그 마진을 새로 결정하지 않는다.

### 6.7 반증 기준과 중단 조건

| 판정 종류 | 사전 반증 기준 |
|---|---|
| 법적 건전성 | 합성/보류 케이스에서 단 한 건이라도 위반 경로를 FEASIBLE로 승인 → 채택 기각 |
| 완전성 | 완전 탐색을 표방한 오라클이 독립적으로 존재가 증명된 H1 등 해를 INFEASIBLE로 판정 → 그 완전성 주장 기각. 제한 탐색 UNKNOWN은 별도 실패율 |
| 상태 연속성 | 정차·트랙터 교체·스냅샷 저장/복원·주 경계에서 불법 리셋 또는 이력 누락 → 기각 |
| 물리 feasibility | B의 최종 적재가 맞아도 중간 과적을 허용하거나 화물/트레일러가 실제 인계 없이 위치 이동 → 기각 |
| 계측 | 동일 활동을 휴게·근로로 중복 합산하거나 기사·차량·화물의 시간 합계가 관측 시간과 불일치 → 용량 추정 무효 |
| 모델 비교 | HOS 팔만 미래 정보를 사용하거나 다른 외생 난수를 쓰면 인과 비교 무효 |
| 상수 감산 근사 | 개발 사례로 맞춘 감산율이 보류판의 고정 차량 완료 물량 변화 오차를 사전 합의한 허용범위 내 재현하지 못하면 근사 폐기. 예시 허용오차 ±5%p는 제안일 뿐 검증된 표준 아님 |
| 운영 수용 | 법적 위반 0과 프로젝트 소유자 승인 비용/정시율 마진을 동시에 충족하지 못하면 자동 배차 적용 보류. 위반 없는 비용 절감 여부는 실험 전 not found |

근거: 법적 하드 가드 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 스케줄 존재성 https://doi.org/10.1287/trsc.1100.0330 ; 휴게 위치 https://doi.org/10.1007/s13676-012-0014-9 ; 적재 차원 https://developers.google.com/optimization/routing/dimensions . 반증 임계값·통계·테스트 케이스는 TAKT용 설계 결정이며 산업 표준으로 주장하지 않는다.

## 7. 확정·조건부·미확인 사항

- [확정] EU 공통 운전/휴게/휴식 규칙에는 서로 다른 카운터와 시계가 필요하다. 기타 근로 규칙은 별도 제약이다. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj .
- [확정된 연구 결과의 범위] 고정 순서의 일정 탐색, VRTDSP의 라벨링/branch-price-cut, 휴게 장소 고려 MIP/DP는 문헌에 제시돼 있다. https://doi.org/10.1287/trsc.1100.0330 ; https://doi.org/10.1016/j.ejor.2019.10.038 ; https://doi.org/10.1007/s13676-012-0014-9 .
- [조건부] 차량 합계 증가 약 7.1–10.0%, 거리 증가 3.1–4.9%, 일정시간 집계 증가 약 14.5–23.2%는 CIRRELT 공개 원고의 변형 벤치마크에만 직접 해당한다. https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf .
- [관행/방법] 경로의 순방향 활동 라벨링 및 휴게 간격 모델 사용 가능, 다만 범용 솔버 API만으로 현대 EU 모든 규칙이 완성되는 것은 아니다. https://logistik.bwl.uni-mainz.de/files/2019/11/TilkGoel_BidirectionalVRTDSP.pdf ; https://or-tools.github.io/docs/cpp/classoperations__research_1_1RoutingDimension.html .
- [논쟁/불확실] 과거 규정 평가에서 운전시간이나 생산성 변화의 인과적 추정에는 한계가 있다. https://transport.ec.europa.eu/system/files/2016-09/2016-ex-post-eval-road-transport-social-legislation-final-report.pdf ; https://www.gao.gov/assets/gao-15-641.pdf .
- [미확인] 개별 EU 자동차 공장 지역 운송에서 휴게/휴식에 기인한 실측 용량 감소, HOS만 변경한 독립 쌍대 운송 로그, 현행 TAKT 코드의 주간/두 주/근로시간 판정 유무, 실제 휴게소·교대 인력 자료, 공개 벤치마크 재배포 라이선스 및 완전한 현대 EU HOS 오픈소스 엔진: not found.
- [미실행] 외부 ZIP 다운로드 및 실행, TAKT 코드 수정/실행, 실제 데이터 검증은 수행하지 않았다. 이번 결과는 근거 정리, 수식 및 재현용 시험 계약이다. 법령의 국가별 세부 이행 규정, 주간휴식 국제운송 특례, 야간 근로의 지역별 구현은 추가 검토해야 한다.

## 8. 최종 권고-출처 대응표

| ID | 권고 | 직접 근거 URL | 판정 및 남은 검증 |
|---|---|---|---|
| Q119-R01 | 운전자 ID별 연속/일일/주간/두 주 운전 상태를 저장 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/eli/reg/2014/165/oj/eng | 채택 권고; 상태 저장·복원 및 주 경계 회귀 |
| Q119-R02 | 적격 45분 휴게와 15+30 분할을 실제 활동으로 판정 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://www.telematique.eu/wp-content/uploads/2013/10/Erratum.pdf | T01–05 필수 |
| Q119-R03 | 근로·대기·휴게 분리 및 국가별 프로필 | https://eur-lex.europa.eu/eli/dir/2002/0015/oj ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/working-time_en ; https://doi.org/10.1016/j.tre.2018.02.011 | 독일/체코 세부 적용과 장기 이력 검증 전 완전 준수 표시 금지 |
| Q119-R04 | 정차마다 적재·HOS·시간창 및 남은 경로 재검사 | https://doi.org/10.1287/trsc.1100.0330 ; https://developers.google.com/optimization/routing/dimensions ; https://developers.google.com/maps/documentation/route-optimization/concepts/base-structure | T06–08 및 H1–H3 |
| Q119-R05 | 안전한 휴게 장소를 경로에 포함 | https://doi.org/10.1007/s13676-012-0014-9 ; https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en | 실제 접근 가능한 휴게시설 데이터 not found |
| Q119-R06 | 빠른 순방향 라벨링 + 작은 완전 탐색 및 감사기 분리 | https://doi.org/10.1287/trsc.1100.0331 ; https://doi.org/10.1287/trsc.2016.0678 ; https://doi.org/10.1016/j.ejor.2019.10.038 ; https://logistik.bwl.uni-mainz.de/files/2019/11/TilkGoel_BidirectionalVRTDSP.pdf | 정확성/UNKNOWN율/계산시간 별도 평가 |
| Q119-R07 | HOS 감산율을 고정 상수로 적용하지 않고 ON/OFF 비교 | https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf ; https://www.utwente.nl/en/bms/iebis/oldfiles/ex-colleagues/kok/vrptw_with_driving_regulations.pdf ; https://transport.ec.europa.eu/system/files/2016-09/2016-ex-post-eval-road-transport-social-legislation-final-report.pdf | 문헌 범위는 비교 기준; 지역판 인과값 not found |
| Q119-R08 | 기사/트랙터/트레일러/화물 상태 및 병목의 별도 계측 | https://eur-lex.europa.eu/eli/reg/2014/165/oj/eng ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://doi.org/10.1287/trsc.2016.0678 | 제안한 분리 모델의 독립 실측 not found |
| Q119-R09 | 외부 VRTDSP 벤치마크와 법령 경계 합성 테스트 동시 사용 | https://www.telematique.eu/research/downloads/ ; https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ | 파일 해시·사용권 확인 후 실행 |
| Q119-R10 | OR-Tools의 휴게 기능을 검증 보조로 활용 | https://github.com/google/or-tools ; https://or-tools.github.io/docs/cpp/classoperations__research_1_1RoutingDimension.html | Apache-2.0; 전체 법령 구현 아님 |
| Q119-R11 | 보류 사례·쌍대 시드·비용과 물량을 별도 판정 | https://doi.org/10.1287/trsc.2013.0477 ; https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf ; https://www.gao.gov/assets/gao-15-641.pdf | 실험 설계 제안; 실제 결과 not found, 마진은 소유자 판정 |
| Q119-R12 | 현행 법령 버전·국내 예외·국제운송 특례와 미확인 상태 명시 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en | 일반 화물부터 검증; 예외를 정상 배차 용량으로 사용 금지 |
