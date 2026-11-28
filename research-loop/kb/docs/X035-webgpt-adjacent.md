---
id: X035-webgpt-adjacent
question_id: X035
domain: factory-sim
source: webgpt-adjacent
title: 교대근무 피로와 작업 오류
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #12 — 잔업으로 늘어난 가용 인력이 품질과 안전에 미치는 역효과까지 반영할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X035 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X035 — 작업자 피로를 반영하는 공장 시뮬레이터: 이웃 분야 · 최근 동향 (2021–2026)

- 조사 기준일: 2026-11-28
- 대상: TAKT 반도체 12단계 공장 시뮬레이터, AMS 운영 레버 선택 및 비교 검증
- 비교 기준 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X035/webgpt.md (master, 읽은 blob SHA: 29667e82c0c28b7c6bac4beba5c6a33b0a31e0e3)
- 조사 범위: 의료 교대 개입, 노동경제학·운영관리, 운송 안전관리, 원자력 인간 신뢰성 분석, 인간-로봇 협업, 통계 및 ML 검증. 2021–2026년 출판물을 우선하고, 새로운 방법의 배경 또는 공개 데이터의 사용 사례에 한해 이전 문헌을 포함했다.
- 판정 용어: **확립** = 해당 범위에서 확인된 구조/실험 결과; **제한적** = 관찰·소표본·모형 안에서의 결과; **관행/지침** = 규범적 예방 절차이며 효과크기의 증명은 아님; **제안** = TAKT용 신규 설계 가설; **not found** = 이번 검색에서 확인되지 않음.

## 0. 결론: 피로 관리에서 위험 관리로

기존 일반 조사본은 일정 기반 빠른/느린 부담 상태, 작업기회별 오류 모형, 노동 장부, FIPS 및 수면/근육 피로 모형, 동일 시드 비교와 홀드아웃을 이미 제시했다. 여기서는 이를 반복하지 않고, **스케줄 자체를 최적화하는 운영연구**, **사고로 이어지는 인간 행동을 단계별로 해석하는 원자력**, **예방 절차를 지속 평가하는 항공**, **결근과 비용까지 측정한 무작위시험**, **작업자 감시 없이 이식할 수 있는 통계·ML 검증 기법**을 추가한다.

새 결론은 다음과 같다.

1. 피로는 최적화의 유일한 목표가 아니다. 교대 변경은 커버리지, 인수인계, 작업부하, 오류, 결근 및 대체 인력 비용을 함께 변경한다. 한 개의 피로 점수가 감소해도 생산이나 안전이 개선되었다고 선언할 수 없다. 근거: Rahman et al. (2021), Pediatrics, https://pubmed.ncbi.nlm.nih.gov/33619044/ ; Djupedal et al. (2024), Sleep, https://doi.org/10.1093/sleep/zsae086 ; Djupedal et al. (2025), JAMA Network Open, https://doi.org/10.1001/jamanetworkopen.2025.31568 .
2. 일정 기반 저차원 모형을 전체 DES에 결합하기 전에, 최근 이력의 위험 추정치를 캐싱해 후보 교대표를 평가할 수 있다. Klyve, Senthooran & Wallace (2023), Health Care Management Science, https://doi.org/10.1007/s10729-022-09613-4 는 수면 모델 근사표와 혼합정수계획·제약계획·대규모 이웃탐색을 결합한 사례다. 개인 생물학은 이식하지 않고 근사·최적화 구조만 이식한다.
3. 오류는 작업자라는 단일 원인 노드보다, 탐지→이해→결정→실행→협업의 실패 기회와 차단 장치가 있는 업무 경로로 표현한다. Xing, Chang & DeJesus Segarra (2022), NRC NUREG-2256, https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/sr2256 . 원자력 HEP 수치를 반도체에 복사하지 않는다.
4. 예방 레버는 개인에게 더 잘 견디라고 요구하는 대신, 위험한 교대 패턴 제거, 작업 설계 변경, 자격 있는 교대 지원을 우선한다. Dawson, Pandalai, Sprajcer & Wong (2025), American Journal of Industrial Medicine, https://stacks.cdc.gov/view/cdc/208668 ; ICAO https://www.icao.int/operational-safety/fatigue-management/fatigue-management-approaches .
5. 야간/장시간 고정 배수의 부적절성이 더 분명해졌다. Moen et al. (2025), BMJ Open, https://doi.org/10.1136/bmjopen-2025-100931 의 종합 근거 확실성은 낮거나 매우 낮고, Nabe-Nielsen et al. (2026), Scandinavian Journal of Work, Environment & Health, https://doi.org/10.5271/sjweh.4291 은 고정 야간과 회전 야간의 결과가 서로 다를 수 있음을 보였다. 작업별·일정별 검증을 하지 않은 배수는 금지한다.

**새로 추가할 개발 목표:** 운영 이력 전이표 + 업무 행동 실패 그래프 + 교대 정책의 여러 결과에 대한 검증 + 비용과 안전을 분리한 후보 탐색. 수치 확정이나 AMS의 기존 0/81 해결률 개선을 주장하지 않는다.

## 1. 분야별 유추의 경계

| 이웃 분야 | 그 분야에서 실제 해결하려는 문제 | TAKT로 옮길 수 있는 것 | 옮기면 안 되는 것 | 출처 |
|---|---|---|---|---|
| 의료 인력 운영 | 일정 제약, 수면 기회, 업무량, 환자 안전, 결근 | 교대 간격/커버리지 동시 최적화, 군집 무작위시험 | 환자일당 오류를 wafer/lot 결함률로 전환 | https://doi.org/10.1007/s10729-022-09613-4 ; https://pubmed.ncbi.nlm.nih.gov/33619044/ ; https://doi.org/10.1001/jamanetworkopen.2025.31568 |
| 항공 | 근무 제한과 운영상 잔여 위험의 관리 | 사전 일정 검토, 현장 보고, 시정조치, 재평가 | 항공 근무 제한을 모든 공장 법정 기준으로 사용 | https://www.icao.int/operational-safety/fatigue-management/fatigue-management-approaches |
| 원자력 | 특정 인간 행동의 실패 확률과 사고 시퀀스 | 업무 행동 단위·조건부 실패·방어층 | 원전 비상상황의 인간 오류 수치 | https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/sr2256 |
| 운송·광업 | 운전/작업 노출과 사건시점, 상해 기록 | 노출 시간 분모, 사건 기록의 시각·분류 | 사고만 모은 데이터에서 시간당 hazard 직접 산출 | https://www.fmcsa.dot.gov/research-and-analysis/research/crash-risks-commercial-motor-vehicle-cmv-driver-schedules ; https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp |
| 노동경제·소매 운영 | 근무표 안정성과 생산량·매출·노동비 | 계획-실제 인력 차이, 추가 인력의 기회비용, 정책 총효과 | 소매 매출 또는 콜 처리시간 효과를 fab 수율에 대입 | https://doi.org/10.1287/mnsc.2021.4291 ; https://doi.org/10.1016/j.labeco.2017.03.006 |
| 제조 인간-로봇 협업 | 작업 배분과 국소 근육 부담, 사이클타임 | 작업별 부하 벡터, 작업 전환 및 다목적 후보 생성 | 카메라·생체정보·근력으로 개인 생산성 점수 추론 | https://doi.org/10.1016/j.cie.2023.109855 ; https://doi.org/10.1016/j.cie.2024.110774 |
| ML/임상 통계 | 다른 사람·기관·시기의 예측 성능, 개입의 인과효과 | 그룹 홀드아웃, 교정, 개입 목표시험 명세 | 생체신호 예측정확도를 운영 레버의 인과효과로 오인 | https://doi.org/10.1111/jsr.14138 ; https://doi.org/10.1136/bmj-2023-078378 ; https://doi.org/10.1136/bmj-2025-087179 |

프로젝트 내부 수치(사용자가 제시한 잠정 측정): 62개 판단 시점, 81개 평가 이벤트, 감지 59/65, 올바른 설비 14/71(복수 42/71), 올바른 원인 8/71, 연결 레버 7/71, 해결 0/81, 정답 설비 직접 정비 5/5, 최상위 의심 설비 16/92, what-if 약 79초/120초 예산. 기존 일반 조사본과 프로젝트 내부 브리프에 기재된 것으로, 외부 발표 수치가 아니다. 각각 분모가 달라 곱셈할 수 없다. 기존 짧은 사람 이동·차량·사고 이벤트를 곧바로 피로 사건으로 재분류하지 않는다.

## 2. 2021–2026년 정량 근거: 무엇이 달라졌는가

### 2.1 최근 의료·다산업 연구

다음은 일반 보고서의 과거 교대위험 메타분석·Landrigan 2004/2020 연구에 대한 **추가 근거**다. 원문/저자 초록의 보고 단위로 제시한다. CI는 95% 신뢰구간; OR은 odds ratio, RR은 risk 또는 문헌의 명시적 rate ratio, IRR은 incidence rate ratio. d는 표준화 평균 차이이며 백분율이 아니다.

| 연구, 연도, 학술지 | 설계·분모·조건 | 보고값 | 근거 평가와 전이 한계 | 출처 |
|---|---|---|---|---|
| Rahman et al. 2021, Pediatrics 147(3), e2020009936 | 미국 소아중환자실 6개 기관 전공의 294명; 4주 동안 24h 이상 포함 교대와 대부분 16h 이하 교대; 10분 PVT | 주의 실패 평균±SE 6.8±1.0 vs 2.9±0.7; 업무량 보정 후 짧은 교대의 심각한 의료오류 rate ratio 0.48 (0.30–0.77) | 다기관 임상시험 데이터. 원래 짧은 교대에서 심각 오류가 더 많았다는 결과와 양립; workload 보정이 정책 총효과와 같지 않다. PVT 실패는 제조 불량 아님 | https://pubmed.ncbi.nlm.nih.gov/33619044/ ; https://publications.aap.org/pediatrics/article/147/3/e2020009936/33376/Extended-Work-Shifts-and-Neurobehavioral |
| Barger, Weaver, Sullivan, Qadri, Landrigan & Czeisler 2023, BMJ Medicine 2:e000320 | 미국 PGY2+ 전공의 4,826명, 38,702개 월별 보고; 2002–07/2014–17 | 60–70h/주 vs 48h 이하 기준, 의료오류 OR 2.36 (2.01–2.78), 예방가능 유해사건 OR 2.93 (2.04–4.23). 주평균 80h 이하에서 월 1회 이상 24h 이상 교대 vs 해당 교대 없음, 오류 OR 1.84 (1.66–2.03) | 전향 코호트지만 자기보고·비무작위. 숙련자도 위험할 수 있다는 근거; 8h/12h fab 교대에 수치 직접 전이 금지 | https://doi.org/10.1136/bmjmed-2022-000320 ; https://pubmed.ncbi.nlm.nih.gov/37303489/ |
| Albulescu, Macsinga, Rusu, Sulea, Bodnaru & Tulbure 2022, PLOS ONE 17:e0272460 | 미세 휴게 관련 실험·준실험 22개 독립표본, 총 2,335명 | 활력 개선 d=0.36, 피로 완화 d=0.35 (각 p<0.001), 전체 수행 d=0.16 (p=0.116). 저인지요구 업무 하위군에서 유의한 수행효과 | 종합 근거; 피로감 감소가 전체 생산성 개선을 보증하지 않는다. 10분 이하 휴게를 모든 고인지 작업에 충분하다고 할 수 없음 | https://doi.org/10.1371/journal.pone.0272460 |
| Hulsegge et al. 2023, Cochrane Database of Systematic Reviews CD010639 | 교대표 변경 11개 연구/2,125명; 80h/주 의사 대상 16h 한도 vs 무제한의 2 RCT | 교대 외 수면 +0.73h/일 (0.30–1.13), 760명, 낮은 확실성; 교대 중 KSS 졸림 −0.37점 (−0.55, −0.17), 716명, 중간 확실성. 8–10h vs 2–3h 더 긴 교대 결과는 매우 불확실 | 교대 방향·속도·압축 일정의 확실한 우열 미확립. 직접 오류율이 아닌 수면·졸림 지표 | https://doi.org/10.1002/14651858.CD010639.pub2 ; https://www.cochrane.org/evidence/CD010639_changing-shift-workers-schedules-improve-sleep-quality-and-duration-and-reduce-sleepiness |
| Djupedal, Harris, Svensen et al. 2024, Sleep 47:zsae086 | 노르웨이 대학병원 66개 단위 군집 RCT, 6개월; 기초 설문 1,314명, 후속 552명; 짧은 교대 간 휴식 감소 | 짧은 간격 평균 13.2→6.7 vs 대조 13.2→12.0; 불면 증상 d=−0.13, 주간 졸림 d=−0.14; 업무 관련 피로 유의효과 관측되지 않음 | 개입 근거이나 설문 응답 탈락, 업무 피로·생산성·오류의 별도 평가 필요 | https://doi.org/10.1093/sleep/zsae086 |
| Djupedal, Harris, Svensen et al. 2025, JAMA Network Open 8:e2531568 | 같은 HeWoS 시험의 별도 결과; 66개 단위, 80% 이상 고용 811명; 6개월 개입 중 마지막 5개월 비교, 행정기록 | 짧은 휴식 18.0→9.1 vs 18.3→17.5; 결근일 증가의 상대 IRR 0.56 (0.41–0.79), 결근 episode 증가 IRR 0.73 (0.61–0.86); 추정 순경제효과 NOK 2,174,620/5개월 | 군집 무작위 및 실제 결근기록은 강점. 변화의 비율이지 모든 결근이 44% 줄었다는 뜻은 아님. 비용은 추정, 병원 특수성·기초 차이 존재. 2024 연구와 독립 재현으로 세지 않음 | https://doi.org/10.1001/jamanetworkopen.2025.31568 ; https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2838879 |
| Moen, Lie, Sterud et al. 2025, BMJ Open 15:e100931 | 비표준 근무와 사고에 관한 24개 연구, 2024-02까지 검색, 횡단 연구 제외, 이질성으로 pooled effect 미계산 | 교대근무자 대비 비교대근무자 위험 추정치 1.11–5.33 범위(서로 다른 연구/정의); 야간 중/후 위험 증가 연구 다수; 이전 7일 저녁·야간 누적 노출 관련 | 전체 근거 낮음~매우 낮음. 범위는 CI도 반도체 사전분포도 아님. 사고를 시간당 발생률로 보고하라는 저자 권고 | https://doi.org/10.1136/bmjopen-2025-100931 |
| Nabe-Nielsen, Aagaard, Larsen et al. 2026, Scand J Work Environ Health 52:415–424 | 덴마크 병원 급여기록 2007–18; 192,711명, 2억 9,850만 관찰일, 병원 치료 상해 87,185건. 이전 365일 교대 조합, Poisson GEE | 고정 야간 대비 저녁/야간 IRR 1.37 (1.23–1.53), 주간/저녁/야간 1.37 (1.28–1.47); 고정 야간과 고정 주간 위험 유사 | 관찰 코호트; 작업 차이, 적응, 선발 가능성. 상해 전체 관찰일의 분석이지 공장 작업시간당 인과적 야간 배수 아님 | https://doi.org/10.5271/sjweh.4291 ; https://www.sjweh.fi/article/4291 |
| Ropponen, Hirvonen, Poutanen, Säynäjäkangas & Haukka 2026, Safety and Health at Work 17:64–69 (온라인 2025) | 소매업 470명, 2021–23 실제 근무시간/첫 사고, 7일 이력 case-crossover | 전일제 근무자에서 연속 교대 관련 OR 1.55 (1.04–2.30); 주간 총 근무시간·저녁교대와도 연관 | 동일인 비교 설계, 시간가변 작업환경은 통제되지 않을 수 있음. 연속 교대 OR의 세부 대비는 원표 확인 전 우리 연속 교대당 계수로 사용하지 않음 | https://doi.org/10.1016/j.shaw.2025.11.002 ; https://pubmed.ncbi.nlm.nih.gov/41907662/ |

### 2.2 결과가 서로 충돌하는 것처럼 보일 때

2021년 전공의 후속 연구에서 주의 실패가 낮아지고 업무량 보정 후 오류율도 낮았지만, 보정 전 짧은 교대에서 오류가 많았다. 이를 두 가지 평가 질문으로 분리한다.

- 동일한 작업부하·직무·검출조건을 놓고 교대 구성이 업무 수행과 어떤 관련이 있는가?
- 실제 동일 수요를 처리할 때 새로운 배치 정책이 작업부하와 인수인계까지 바꾸어 만들어 내는 총 결과는 어떤가?

첫 번째는 기전 및 오류 모델 보정에 필요하고 두 번째는 인력배치 선택에 필요하다. 부하가 교대표의 결과인 경우 총효과 추정에서 사후 workload를 무조건 조건화하지 않는다. 두 질문의 결과가 다르다고 해서 어느 한 연구가 자동으로 틀린 것은 아니다. 근거: https://pubmed.ncbi.nlm.nih.gov/33619044/ ; 일반 보고서가 검토한 https://doi.org/10.1056/NEJMoa1900669 ; 목표시험 방법론 https://doi.org/10.1136/bmj-2025-087179 .

2024년/2025년 HeWoS 결과도 중요한 반례다. 업무 피로 척도가 개선되지 않았더라도 결근 관련 결과는 개선될 수 있다. 이때 결근일, 결근 회차, 주관 피로, 졸림, 작업시간, 오류의 분모가 모두 다르다. 별도의 출력으로 두고, 가상의 fatigue=0.7을 모든 결과에 동일하게 곱하지 않는다. 근거: https://doi.org/10.1093/sleep/zsae086 ; https://doi.org/10.1001/jamanetworkopen.2025.31568 .

2026년 덴마크 관찰연구는 고정 야간의 안전성을 입증하거나 모든 근로자를 고정 야간으로 옮기라고 요구하는 연구가 아니다. 그러나 시간대 하나만 표시하는 night=true보다 고정/회전, 전환 방향과 전날 근무 종료, 연속 교대, 작업 배정의 정보를 따로 보존해야 한다는 모형 설계 근거다. 적응과 선발은 서로 경쟁하는 설명이며, 실제 개인의 일주기 위상은 추정하지 않는다. 근거: https://doi.org/10.5271/sjweh.4291 .

### 2.3 보고치의 올바른 수학적 해석

다음은 확률·발생률의 정의 및 직접 유도다. 연구의 숫자와 모델의 절대확률을 연결하기 위한 조건을 명확히 한다.

$$
RR=\frac{p_1}{p_0},\qquad OR=\frac{p_1/(1-p_1)}{p_0/(1-p_0)},\qquad
p_1=\frac{OR\cdot p_0}{1-p_0+OR\cdot p_0}.
$$

p_a는 같은 결과 정의 및 같은 관찰구간의 집단 a 절대확률 [무차원]. OR과 기준 p_0를 같은 공변량 조건에서 알고 있을 때만 마지막 등식으로 바꿀 수 있다. 서로 다른 산업의 조정 OR과 우리 현장 주변 확률을 섞으면 그 조건을 충족하지 않는다.

$$
IRR=\frac{N_1/E_1}{N_0/E_0}.
$$

N_a는 사건 수, E_a는 연구가 정의한 노출 [사람시간, 사람일 등]. 사건이 여러 번 발생할 수 있는 IRR은 작업당 이항 오류 RR과 다르다. 일정한 사건강도 λ [h^-1]에서 구간 d [h]의 1회 이상 사건 확률은 1−exp(−λd)이지만, IRR을 이 식에 사용하려면 노출 정의와 기준강도, 관찰과정의 동일성이 필요하다. 정량 예시를 만들 기준 절대위험은 **not found**. 문헌에서 서로 다른 OR/IRR 사용 사례: https://doi.org/10.1136/bmjmed-2022-000320 ; https://doi.org/10.5271/sjweh.4291 ; https://doi.org/10.1136/bmjopen-2025-100931 .

## 3. 운영연구·제어: 피로를 스케줄 후보 평가의 상태로 만들기

### 3.1 수면모형 전체를 매 후보마다 돌리지 않는 간호 스케줄링

Klyve, Senthooran & Wallace (2023; 온라인 2022), Health Care Management Science 26:21–45, Nurse rostering with fatigue modelling, https://link.springer.com/article/10.1007/s10729-022-09613-4 .

핵심은 자세한 동적 모델과 배치 최적화기를 분리한 것이다. 유한한 최근 이력을 입력으로 근사 테이블을 만들고, 전체 모델 결과와 비교하며, MIP/CP/LNS로 스케줄을 찾은 뒤 근사 오차를 후처리한다. 논문에서는 실제 42일 근무표 30개, 초기 7일 제외 후 35일, 9개 생물학 프로필로 9,450개 점을 비교하고 근사 이력 3–7일을 시험했다. 0.10mV는 그 수면 구동 모델의 비교 기준이지 산업 안전 임계치가 아니다. 이것은 모형 간 근사 검증과 근무표 문제의 proof-of-concept이며 제조 오류 또는 실제 간호사 사고 감소 검증이 아니다.

**전이 판정:** LNS, lookup table, 전체 모델로 최종 재검증, 최대 부담 완화는 채택 후보. 개인별 생물학 프로필 매핑 및 이를 통한 직무 차등 배정은 제외. 이력 길이 3–7일과 근사 오차 허용치도 그대로 쓰지 않는다.

### 3.2 TAKT의 새 후보 상태: 일정 이력과 누적 노출

기존 보고서의 연속 f/d 방정식은 유지할 수 있다. 본 절은 스케줄러의 상태를 계산하기 위한 별도 표현이다. 실제 수면시간이나 건강을 추정하는 모델이 아니다.

교대 s의 시작 b_s, 종료 e_s는 물리적 경과시간 [h]. 계산 가능한 양:

$$
L_s=e_s-b_s,\quad G_s=b_s-e_{s-1},\quad
Q_s(g_*)=\mathbb 1\{G_s<g_*\},\quad
H_{s,W}=\sum_{r<s} |[b_r,e_r)\cap[b_s-W,b_s)|.
$$

L은 근무길이, G는 두 교대 사이 업무 외 시간, g_*는 정책/시험 비교 기준 [h], Q는 짧은 회복기회 표지, H는 직전 W시간의 실제 업무시간 합 [h] (중첩 근무기록은 합집합으로 중복 제거). Q=1이 의학적 피로를 뜻하지 않는다. 11h는 HeWoS 시험의 대비 정의이며 우리 공장의 적법성은 해당 관할 및 협약 확인에 따른다. 근거: https://doi.org/10.1093/sleep/zsae086 ; https://doi.org/10.5271/sjweh.4291 .

작업군 j의 최근 연속 노출 및 실제 해제시간을 포함한 벡터 z_s를 만들고, 근무표 패턴의 전이로 다음 구간을 계산한다.

$$
z_s=(L_s,G_s,Q_s,H_{s,W},c_s,n_{s,W},D_{s,j},B_{s,j},w_{s,j},v_{s,j}).
$$

c는 현지 시각 범주, n은 지정 창의 연속/야간 교대 수 [회], D는 해당 작업군 연속 노출 [h], B는 보호된 휴게/다른 부하로의 전환 [h], w는 동시 업무량(예: 담당 설비 수, 분당 경보 수; 지표마다 단위 명시), v는 인수인계 및 확인 경로. 실제 근무와 계획 근무를 구분하고, 비상 호출 중 대기는 B에 넣지 않는다. 이전 교대 종료는 알 수 있지만 그 이후 실제 수면/생활 상태는 알 수 없다. 근거: https://www.osha.gov/worker-fatigue/prevention ; https://www.cdc.gov/niosh/fatigue/about/ ; https://doi.org/10.1136/bmjopen-2025-100931 .

기존 지수 상태의 대안 또는 비교모형으로 **분포 지연(distributed lag)** 이력 점수를 제안한다.

$$
F_{k,t}=\sum_{\ell=0}^{K}\omega_{k,\ell} E_{k,t-\ell},\qquad
\omega_{k,\ell}\ge 0,\quad \sum_\ell\omega_{k,\ell}=1.
$$

E는 정규화한 직무 k의 일정/노출 대리 입력 [0,1], ℓ은 선언한 시간창의 지연 인덱스, ω는 학습할 무차원 가중치. 데이터가 적으면 장기 이력의 자유계수를 줄이고, 연속 f/d 상태와 경쟁시킨다. 가중치가 회복을 의미하려면 입력에 휴게/업무 외 기회를 표현하거나, 사건 구간별 상태전이를 사용해야 한다. 이 식은 연구의 직접 추정치가 아니라 구현 제안이다.

캐싱 가능한 축약 상태식은 다음과 같다.

$$
x_{k,m+1}=A_{k,a_m}(\Delta_m)x_{k,m}+b_{k,a_m}(\Delta_m).
$$

x는 기존 f/d 또는 그 저차원 벡터, a는 업무/보호휴게/근무 외 구간 종류, Δ는 h, A와 b는 상태전이(무차원)이다. 기존 보고서의 한 차원 선형 누적·회복 모형에서 누적률 a≥0, 회복률 b≥0 [h^-1]가 일정하면

$$
A=e^{-(a+b)\Delta},\qquad B=\frac{a}{a+b}(1-A),\quad a+b>0,
$$

그리고 a+b=0이면 A=1,B=0. 여기서 대문자 B는 affine offset이며 위 휴게 B_{s,j}와 다르다. 업무/휴게의 전이를 합성하면 두 구간의 (A_2 A_1, A_2 B_1+B_2)를 얻으므로 스케줄 조각의 반복 계산을 줄일 수 있다. 일정 단위 회복 계수나 시간대 효과는 여전히 별도 교정해야 한다. 근사·후처리 발상 출처: https://doi.org/10.1007/s10729-022-09613-4 . 수학은 기존 상태식의 직접 유도이다.

### 3.3 상태 캐시의 정확도와 오차 예산

캐시 키는 모델/계수 버전, 작업군, 자격/커버리지 조건, 초기 이력 구간, 시간대, 실제 보호휴게, workload 범주, 외부 수요 시나리오를 포함해야 한다. 개인의 이름·수면·진단·성별 등은 입력으로 쓰지 않는다. 적응의 불확실성은 모든 일정에 같은 익명 시나리오 집합을 적용하는 방식으로만 나타낸다.

전체 모델 P_j와 축약 모델 \hat P_j를 동일한 홀드아웃 일정에서 비교한다.

$$
e_{s,j}=\widehat P_{s,j}-P_{s,j},\quad
MAE_j=N_j^{-1}\sum_s |e_{s,j}|,\quad
U_j=\max_s(P_{s,j}-\widehat P_{s,j})_+ .
$$

P는 비교 대상의 작업기회 오류 확률 또는 선언한 위험 지표(단위 혼합 금지); N_j는 해당 검증 구간 수. U는 표본에서 관측한 과소평가의 최대값이지 미래 오차의 수학적 상한이 아니다. 실제 관측 오류 y와 비교하는 현장 검증과 full-versus-surrogate 검증을 분리한다. 정확한 참값이 없는 full simulator 자체의 오류를 숨기지 않는다. Klyve 등도 근사오차를 별도 확인했다: https://link.springer.com/article/10.1007/s10729-022-09613-4 .

AMS의 120초 예산에 적용하는 운영안:

    freeze(state, external demand, model version)
    generate legal roster/task/break alternatives
    fast_screen: exact coverage + cached exposure + task hazard
    reject infeasible or clearly dominated candidates
    if approximation uncertain: retain as uncertain, not safe
    select candidates using predicted regret and risk uncertainty
    run full what-if for affordable candidates; otherwise abstain
    after execution: record actual shift/task outcomes and revalidate

내부 79초 측정만으로 새로운 모형의 평가 속도를 산출하지 않는다. 후보 생성·캐시 히트율·근사 오차·정답 레버 포함률·full DES 검증 건수를 별도 계측한다. 실제 처리량 개선 **not found**.

### 3.4 안전한 교대표 최적화

다음은 제약계획과 위험관리에서 착안한 TAKT 제안이며 문헌의 목적함수 그대로가 아니다. 시간 블록 b의 작업군 j에 역할 슬롯 i를 할당하면 x_{ijb}=1, 보호휴게이면 r_{ib}=1. a_{ib}는 가용성, q_{ij}는 공정 자격, D_{jb}는 필요한 동시 자격 인력수(명).

$$
\sum_j x_{ijb}+r_{ib}\le a_{ib},\quad
x_{ijb}\le q_{ij},\quad \sum_i x_{ijb}\ge D_{jb}.
$$

실제 복수 설비 동시감시 허용은 직무 프로파일이 검증한 집합으로 표현하고 이 단일 자원 가정을 수정한다. 업무가 없으면 휴게가 아니라 다른 작업/대기 상태일 수 있다. 휴게 중에도 최소 안전 커버리지를 유지하고 별도 교대 간 휴식, 최대 근무, 자격 조건을 강제한다.

스케줄 π의 합법성·안전 제약을 충족하는 집합을 \Pi_{safe}라 한다. 비용 C, 예상 품질 오류 R_j, 최악 업무군 노출 M 등은 독립 출력이다. 여러 익명 모델·수요 시나리오 θ에 대해 제안하는 평가:

$$
\min_{\pi\in\Pi_{safe}} \sum_{\theta} w_\theta C(\pi,\theta)
\quad\text{s.t.}\quad
R_j(\pi,\theta)\le \bar R_j,\quad M(\pi,\theta)\le \bar M
\quad\forall j,\theta\in\Theta_{test}.
$$

w_\theta는 합이 1인 시나리오 가중치, C는 통화/비교기간, R_j의 분모는 작업 기회 또는 위험 노출시간으로 미리 확정, M은 선언한 일정부담 또는 고위험 업무 노출. \bar R_j,\bar M은 현업과 안전 담당자가 정하는 허용 한계, 실측 근거 **not found**. 위험의 기준판 대비 비악화 조건도 함께 검토하되 기준판 자체가 안전하다고 가정하지 않는다. 시나리오 집합 밖의 안전을 보증하는 식이 아니다.

평균만 최소화하면 부담을 한 팀 또는 일부 교대에 집중시키는 해가 생길 수 있으므로 최대 연속 고위험 노출, 팀별 고위험 기회 비중, 야간/짧은 교대 간격의 배분, 휴게 누락을 별도 확인한다. 작업자 선택이 아니라 역할/팀 수준의 업무 배치 정책을 비교하고 개인정보 기반 맞춤 스케줄링은 제외한다. 근거: 근무표 최적화의 최악점·공정성 논의 https://doi.org/10.1007/s10729-022-09613-4 ; 위험 기반 운영관리 https://www.icao.int/operational-safety/fatigue-management/fatigue-management-approaches .

## 4. 인간 신뢰성 분석: 작업자의 위험을 '행동 경로'에 연결

### 4.1 원자력의 IDHEAS-ECA

Xing, Chang & DeJesus Segarra (2022), U.S. NRC, NUREG-2256, Integrated Human Event Analysis System for Event and Condition Assessment (IDHEAS-ECA). https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/sr2256 .

NRC 보고서의 공식 초록은 인간 행동을 다섯 거시 인지 기능(탐지, 이해, 결정, 실행, 팀 간 협조)으로 표현하고 실패모드와 수행 영향요인으로 HEP(human error probability)를 산정하는 절차 및 지원 소프트웨어를 명시한다. 기존 원자력 PRA에 더 넓은 운영 조건을 포함시키기 위한 방법이다. 부록의 인간 오류 자료와 예제는 HRA용 참조 자료이지 fab 현장 오류 데이터가 아니다. 이번 조사에서는 공개 기관의 설명을 확인했으나 전체 코드의 공개 배포·실행 및 반도체 교대별 독립 검증은 **not found**.

TAKT에 옮길 것은 작업을 시각별로 잘게 쪼개는 것이 아니라, 실제로 오류가 발생할 수 있는 의사결정 기회의 의미다.

| 행동 기능 | 예시(시뮬레이터 설계 가설) | 관측 가능한 분모 | 오류 후 차단/레버 |
|---|---|---|---|
| 탐지 | 식각 경보, 검사 이상 신호 인지 | 유효 경보·검사 기회 | 중복 경보 제거, 알림 전달, 커버리지 |
| 이해 | 장비 drift와 recipe 문제 구별 | 진단 요청 | 화면 개선, 정보 제공, 표준 절차 |
| 결정 | 레시피 변경 승인, 재시험 여부 | 승인·판정 기회 | 독립 검증, 권한·자격 |
| 실행 | 설정 입력, 로트/마스크 매칭, 취급 | 입력·로딩·수동 취급 | 입력 제약, 바코드, 인터록, 자동화 |
| 협업 | 교대 시 미해결 경보·품질상태 인계 | 인수인계 기회 | 중첩 교대, 체크리스트, 백업 담당 |

이는 TAKT 역할 가정이다. 실제 12개 공정에서 사람이 언제 개입하는지 업무표준을 확인하기 전 활성화하지 않는다. 작업별 HEP와 피로 민감도는 **not found**.

### 4.2 조건부 실패와 차단을 분리하는 수식

업무 j에서 필요한 행동 단계를 m=1,…,M_j라 한다. a_m은 이전 단계가 모두 성공했을 때 m단계가 실패할 조건부 확률이다. 각 단계가 순차적이고 모든 단계 성공을 요구하는 경로에서는 확률의 연쇄법칙으로

$$
p_{\text{any failure},j}(z)=1-\prod_{m=1}^{M_j}(1-a_{jm}(z)).
$$

이 식은 a가 조건부 확률로 정의되었으므로 독립성 가정을 요구하지 않는다. 병렬 업무, 재시도, 피드백, 오류 회복이 있는 경우 별도 사건 그래프를 사용해야 한다.

오류가 발생했을 때 차단장치에 의해 발견/복구될 조건부 확률 q_{jm}(z,barrier)를 도입한다. 최초 실패 m에서만 결과를 발생시키는 단순 경로라면:

$$
p_{\text{escape},j}=\sum_{m=1}^{M_j}
\left[\prod_{r<m}(1-a_{jr})\right] a_{jm}(1-q_{jm}).
$$

모든 변수가 [0,1], 분모는 업무 j 한 기회. q는 자동 검증과 사람의 추가 확인을 구별하고, 검출되었어도 품질 문제가 이미 생긴 경우 재작업 및 폐기로 전이한다. 독립 확인자가 같은 피로·잘못된 화면·경보 누락을 공유한다면 독립성 곱을 사용할 수 없다.

예를 들어 두 단계에서 확인과 입력 오류 위험이 높아지더라도 자동 lot 매칭이 이를 차단하면 최종 불량률과 오류 발생률은 달라질 수 있다. 장부는 차단된 오류의 검토시간, 회피한 품질비용, 차단 실패의 결과를 구분한다. 원자력 HRA 구조 참조: https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/sr2256 ; 지표 구분의 근거 https://www.cdc.gov/niosh/fatigue/about/ . 식은 TAKT 제안이며 IDHEAS의 공식 HEP 공식이라고 주장하지 않는다.

### 4.3 작업별 노출-오류 회귀와 시간 위험

경보 판단, 입력, 취급, 검사 누락 등 기회 단위 오류는 조건부 로짓 비교모형을 사용한다. 기존 모델에 추가할 중요한 항은 짧은 교대 간격×연속 노출, 작업 종류×업무량 등 상호작용이다.

$$
\operatorname{logit}(a_{jm})=\alpha_{jm}+
g_{jm}(c)+\beta_{jm}F+\gamma_{jm}^{\mathsf T}w+
\eta_{jm}(F\cdot w_\star)+\xi_{jm}(Q\cdot D).
$$

F는 일정·업무 부담 대리지표(무차원), w는 선언한 단위의 업무량 벡터, w_\star는 그중 한 지표, Q는 짧은 교대 간격 여부, D는 연속 노출[h]. α와 g는 무차원, β와 γ 등은 각 입력단위의 역수, ξ는 h^-1. 필요시 g는 고정/회전 교대와 현지 시간 범주를 구별한다. 계수는 모든 직무에 공유하지 않으며 데이터 희소성이 크면 작업군 수준 부분 풀링을 사용한다. 상호작용의 존재와 부호는 실증 가설이며 2021/2026 연구가 이 식의 계수를 제공한 것이 아니다.

작업시간에 따라 연속적으로 노출되는 위험은 별도 비음수 hazard로 표현할 수 있다.

$$
\lambda_j(t)=\lambda_{0j}(t)\exp(\theta_j^{\mathsf T}z(t)),\quad
P_j(\text{at least one event during }[s,e))=1-\exp\left(-\int_s^e\lambda_j(u)du\right).
$$

λ의 단위는 h^-1, θ는 입력 단위의 역수. 이 식은 최초 사건을 대상으로 조건부 생존위험을 명시한 경우다. 구간 일정 강도이면 적분을 λΔt로 계산한다. 실제 사건이 여러 번 가능한 모델은 별도 강도과정으로 설정한다. 검사 승인 오류에 tick당 Bernoulli를 매번 주입하거나 연속 상해 hazard를 승인 횟수마다 다시 부과하지 않는다. 제조 작업별 기준강도/회귀계수 **not found**. 관련 근거: https://doi.org/10.1136/bmjopen-2025-100931 ; https://doi.org/10.5271/sjweh.4291 .

### 4.4 원인 그래프와 AMS 레버

피로→장비 고장이라는 직결 간선 대신, 교대 이력/커버리지→업무노출→행동 실패 모드→설정/응답/취급 이벤트→물리적 결과→품질/비용 장부로 연결한다. 동시에 장비 wear, consumable, 환경, 제품 난이도는 경쟁 원인으로 남긴다. 관측되는 업무정보만 AMS에 제공하고, 합성 데이터의 숨은 피로/오류 원인 라벨은 오라클에만 제공한다.

사전 예방(미래 오류 감소), 즉시 복구(설정 복구/재검), 자연 종료, 조정 불가를 다른 사건 유형으로 표시한다. 수명 종료 장치나 이미 발생한 불량에 휴게를 권고한다고 고장이 제거되는 것은 아니다. 현재 지표의 원인·레버·물리적 성공·경제조건 실패를 서로 바꾸지 않는다. 이 부분은 내부 AMS 상황에 대한 설계 제안이다. 관련 외부 구조 근거: https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/sr2256 ; https://www.icao.int/operational-safety/fatigue-management/fatigue-management-approaches .

## 5. 다른 산업의 제어 원칙: FRMS, 규정, 예방 레버

ICAO의 공식 fatigue management 접근은 국가가 설정한 근무시간 제한과 안전관리 절차를 적용하는 prescriptive 방식, 승인된 FRMS를 적용하는 performance-based 방식으로 구분한다. 즉, 제한 준수 자체와 운영 위험의 지속 평가를 구분한다. 출처: https://www.icao.int/operational-safety/fatigue-management ; https://www.icao.int/operational-safety/fatigue-management/fatigue-management-approaches .

미국 항공 14 CFR §117.7은 예외를 승인받는 FRMS에 동등 이상 안전 수준 및 정책·교육·피로 보고·감시·사건보고·성과평가 체계를 요구한다. 확인한 2024 CFR 본문: https://www.govinfo.gov/content/pkg/CFR-2024-title14-vol3/xhtml/CFR-2024-title14-vol3-chapI-subchapG.html . 이 규정은 항공의 예이며 우리 제조업의 노동법이 아니다. IATA는 2025 FRMS 백서 및 생물수학 모델의 활용과 한계 자료를 제공한다. https://www.iata.org/en/programs/safety/operational-safety/fatigue-risk/ . Sprajcer, Vincent & Dawson (2025), Current Sleep Medicine Reports 11:25, https://doi.org/10.1007/s40675-025-00338-8 은 단순 근무시간 제한에서 위험 기반 관리로 확장하는 관점을 검토했다. 모형 점수 하나를 안전 인증서처럼 사용하지 않는다.

Dawson, Pandalai, Sprajcer & Wong (2025), American Journal of Industrial Medicine 68(3), What Control Measures Should I Use? https://stacks.cdc.gov/view/cdc/208668 는 Total Worker Health 위험 제어의 위계를 피로 관리에 적용한 논평이다. 효과 우선순위 개념을 제공하지만 개별 레버의 공장 효과크기를 직접 측정한 시험은 아니다.

| 제어 계층(본 연구의 업무 설계 적용) | TAKT 레버 | 확인할 지표 |
|---|---|---|
| 제거 | 불필요한 초과근무·급격한 교대 전환·중복 확인 요구를 줄임 | 제거된 노출시간, 업무 미완료, 새로운 업무량 |
| 대체 | 자격 있는 대체 인력, 검증된 자동 판독·오류 방지 기능 | 커버리지, 승인/오류 기회, 재검 부담 |
| 재설계 | 휴게 보호, 낮은 부하 업무로 교대, 인수인계 중첩, 업무량/경보 조정 | 실제 휴게, 인계 누락, 동시업무, 처리량 |
| 교육 | 표준 절차·이상 경보 대응 훈련 | 자격, 판단기회당 실패·복구 |
| 참여/지원 | 비처벌 위험보고, 중단·지원 요청, 안전 담당자 검토 | 보고 시스템의 이용, 미해결 위험, 후속 조치 |

근거: https://stacks.cdc.gov/view/cdc/208668 ; https://www.osha.gov/worker-fatigue/prevention ; https://www.nsc.org/workplace/resources/fatigue-at-work-employer-toolkit . 위 표는 업무 설계 제안이며 실제 안전효과 우열의 수치 자료는 **not found**. 교육·개인 노력으로 법규나 필요한 커버리지를 대체하는 정책은 불허한다.

### 5.1 요청된 OSHA·NIOSH 시드 확인

| 공식 자료 | 직접 확인한 내용 | 이번 시각에서의 해석 |
|---|---|---|
| OSHA Overview https://www.osha.gov/worker-fatigue | 연장·비표준 근무의 피로/안전 위험 및 관리 교육 | 회사 차원의 위험관리 입력. 보편 생산성 공식 없음 |
| OSHA Prevention https://www.osha.gov/worker-fatigue/prevention | 인력수·부하·결근, 휴게와 야간 수면 기회, 작업환경 개선 | 위험 레버를 근무표·인력·업무설계로 설정 |
| NIOSH Fatigue and Work https://www.cdc.gov/niosh/fatigue/about/ | 확인된 페이지 날짜 2026-07-14; 물리/인지 요구·열·비표준 일정 및 반응·주의·기억·판단의 영향 | 결과변수 분리, 작업자 건강 추론 없이 집단 일정 위험을 관리 |
| NIOSH 교육 https://www.cdc.gov/niosh/learning/safetyculturehc/module-2/9.html | 2022-04-28 검토 표시; 주간 대비 야간 +28%, 저녁 +15%의 사고/오류 위험 요약 | 교육용 일반 통계이며 반도체 기회당 오류의 독립 검증값 아님 |
| OSHA Hazards https://www.osha.gov/worker-fatigue/hazards | 저녁 +18%, 야간 +30%, 하루 12h 근무 관련 상해 위험 +37% 요약 | 다른 자료의 수치를 하나로 합쳐 모델 계수로 삼지 않음. 최근 고찰은 이질성과 낮은 확실성 지적: https://doi.org/10.1136/bmjopen-2025-100931 |

지침, 개별 업종 규제, 회사 정책, 실증 계수를 서로 다른 versioned record로 관리한다. 관할별 현행 적용 법률 및 회사 협약은 이번 조사에서 확정하지 않았다(**not found** for actual TAKT workplace). 유럽의 공식 노동시간 지침과 2023년 해석 안내에 대한 일반 설명은 https://osha.europa.eu/en/legislation/directives/directive-2003-88-ec 이며 개별 사업장의 적용 법률 검토를 대신하지 않는다.

## 6. 제조·로봇 협업: 피로를 낮추되 작업을 다른 곳에 몰아주지 않기

### 6.1 2024/2025년의 작업 재배분 및 디지털 트윈

- Yao, Li, Ji, Xiao & Xu (2024), Computers & Industrial Engineering 189:109855, https://doi.org/10.1016/j.cie.2023.109855 . 동적 피로모형과 강화학습 기반 개선 유전 알고리즘을 인간-로봇 협업 작업 재배분에 사용하고 실험/사례로 평가했다. 확인 범위는 출판사 초록. 전 공장 및 장기간 현장 검증은 **not found**.
- You, Cai, Pham, Liu & Ji (2025), Computers & Industrial Engineering 200:110774, https://doi.org/10.1016/j.cie.2024.110774 . 역기구학·BiLSTM·attention 근사모형으로 근육 힘 추정 후 근육 피로모형에 연결하며, And-Or graph로 작업 할당을 계획했다. 12명 평가를 포함한 조립 proof-of-concept와 비교기준 대비 최소 8% 높은 근육 힘 추정 정확도를 보고했다. 여기서 정확도 개선은 논문 자체의 추정 기준이며 생산수율 향상, 오분류율 감소, 반도체 오류율이 아니다. 데이터는 요청 시 제공한다고 명시되어 있어 공개 원시 학습데이터로 분류하지 않는다. 출판사: https://www.sciencedirect.com/science/article/pii/S0360835224008969 .
- Zeng, Fan, Shirafuji, Wang, Nishio & Ota (2025), Journal of Manufacturing Systems 80:309–323, https://doi.org/10.1016/j.jmsy.2025.03.006 . 다중 인간·로봇 할당에서 효율과 피로를 함께 고려하고 적용 및 확장 사례를 검토했다. 실제 반도체 오류 기회 검증 및 공개 실행 코드 **not found**.

이 연구들에서 공통으로 취할 것은 **업무가 먼저**라는 관점이다. 근육 요구가 다른 업무는 별도 노출 프로파일이고, 대체 가능 업무를 찾고, 커버리지와 자격 조건을 확인한다. 반도체 공장의 수동 취급·조립 작업에 작업 프로파일을 만들 수 있으나, 자동 식각 반응시간이나 노광 시간 전체를 줄이거나 늘리는 것은 금지한다. 작업자 센서·카메라·근전도·신체특성의 개인 단위 상시 추정은 TAKT v1 범위에서 제외한다.

### 6.2 시간과 오류 및 비용의 별도 결과식

노동 서비스시간의 예측모형은 오류 hazard와 독립적으로 비교한다. 수동 작업 j의 서비스시간 S>0 [h]에 대해:

$$
\log(S_j/S_{ref,j})=\mu_j+\zeta_j^{\mathsf T}z+\varepsilon_j.
$$

S_ref,j는 선언한 기준시간 [h], \mu와 ε는 무차원. ζ는 입력단위의 역수. 기준과 분산을 실제 작업 데이터로 검증한다. 기계 자동 처리시간은 물리모델이 소유한다. 사전에 모든 ζ를 양수라고 정하지 않는다. 콜센터의 시간-품질 결과가 서로 다를 수 있고 미세휴게의 수행효과는 불확실하다는 근거: https://doi.org/10.1016/j.labeco.2017.03.006 ; https://doi.org/10.1371/journal.pone.0272460 .

동일한 작업의 피로 상태가 낮아도 동시에 요청된 일이 늘어나면 실제 대기시간이 늘 수 있다. 이를 노동자 생산성 저하로 환산하는 대신 DES의 queue/capacity로 설명한다. 기회당 오류, 처리시간, 대기, 검출된 불량, 차단 실패, 정상 완성량을 각각 기록한다.

## 7. 노동경제·운영관리: 비용과 피로 효과가 같은 숫자가 아닌 이유

### 7.1 다른 산업의 실제 배치 변경 실험

Kesavan, Lambert, Williams & Pendem (2022), Management Science 68:7818–7836, https://doi.org/10.1287/mnsc.2021.4291 . 미국 Gap 매장 28곳의 2015–16 현장 무작위시험에서 일정의 일관성·예측가능성·충분성·근로자 통제 개선을 결합한 개입을 평가했다. ITT 결과로 매장 생산성 5.1% 증가, 매출 3.3% 증가, 노동 1.8% 감소를 보고했다. **다요인 개입**이므로 이를 피로 하나의 효과로 볼 수 없다. 매장 이행·계획 준수의 변화가 결과를 설명하는 데 중요하다는 점을 취한다. 연구의 데이터/온라인 부록은 논문 DOI 페이지에 안내되어 있다. 원시 파일을 열어 분석하지는 않았다.

비교를 위해 이전 노동경제 논문 Collewet & Sauermann (2017), Labour Economics 47:96–106, https://doi.org/10.1016/j.labeco.2017.03.006 은 중앙 배치에 따른 동일 상담원의 근무시간 변이를 활용해 콜 처리시간 증가를 분석했다. 서비스 품질은 약간 개선되는 방향을 보고했다. 개별 시간·산출·품질을 분리한다는 방법은 이식하되, 서비스업 수치를 제조 서비스시간 계수로 사용하지 않는다.

HeWoS의 2025년 연구는 결근 감소 관련 경제적 환산을 제공한다. 저자들은 인적자본 접근을 사용했고 결근자의 대체에 필요한 기간을 중심으로 보는 friction cost 관점도 논의했다. 개입 추가 비용이 보고되지 않아 순비용 증가를 계산에 넣지 않았다. 우리 공장은 대체 인력, 추가 휴게 커버리지, 인계비용이 실제로 존재하는지 확인하여 비용에 포함해야 한다. 근거: https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2838879 .

### 7.2 자원시간의 기회비용과 중복 방지

제안 장부: i는 역할 슬롯, b는 시각구간, Δ_b [h], h_{ib}^{paid}는 유급 근무 또는 유급휴게 시간 [h], w_i는 기본 시급 [통화/h], o_{ib},n_{ib}는 기본급에 추가되는 초과/야간 수당 [통화/h]. 해당 수당의 적용 시간 h^{OT},h^{night}를 별도로 기록한다.

$$
C_{labor}=\sum_{i,b}(w_i h_{ib}^{paid}+o_{ib}h_{ib}^{OT}+n_{ib}h_{ib}^{night})
+C_{training}+C_{replacement}+C_{handoff}^{extra}.
$$

여기서 C_{replacement}는 첫 합계에 포함되지 않은 외부 대체 인력 비용, C_{handoff}^{extra}는 이미 기록한 유급 인계시간과 중복되지 않는 증분비용. 무급휴게와 유급휴게의 법적 구분은 사업장 정책을 따른다. 임금 계수는 **not found**.

별도 결과 비용:

$$
C_{quality}=\sum_j(c_j^{check}N_j^{intercept}
+c_j^{rw}N_j^{rework}+c_j^{scrap}N_j^{scrap}
+c_j^{escape}N_j^{escape}),
$$

c [통화/사건 또는 로트]와 N [일치하는 단위]를 맞춘다. 각 항은 실제 증분 비용만 산정하고 재검시간 임금이 이미 노동 장부에 있으면 이를 다시 더하지 않는다. 이미 불량이 발생한 lot의 재작업 여부, 미완료 lot, 품질손실 및 납기 지연을 추적한다.

안전 조건을 먼저 통과한 대안의 추가 인력 가치:

$$
V_{\text{relief}}=E[C_{\text{baseline,all}}-C_{\text{relief,all}}],\quad
v_{\text{relief}}=\frac{V_{\text{relief}}}{\Delta H_{\text{paid}}},\quad \Delta H_{\text{paid}}>0.
$$

V [통화/비교기간], v [통화/추가 유급 인시]. 분모가 0이거나 음수인 경우 v는 적용하지 않고 V와 자원변화를 보고한다. 동일 외생 수요에서 계산한다. 빈 시간을 줄인 것만으로 절감이라 기록하지 않고, 비용 항목의 합산 전후와 생산량을 비교한다. 안전사고를 막기 위해 요구되는 배치를 가격만으로 철회하지 않는다. 이 경제 장부의 설계 근거: https://doi.org/10.1287/mnsc.2021.4291 ; https://doi.org/10.1001/jamanetworkopen.2025.31568 ; https://www.osha.gov/worker-fatigue/prevention .

장기간 결근 효과는 짧은 게임 시나리오 안에서 이미 발생한 오류의 비용으로 한꺼번에 부과하지 않는다. 별도 평가기간 또는 익명 팀 수준의 결근 시나리오에서 관측된 결근/대체 비용을 추정할 수 있다. 장기 임금·결근 위험 인과계수와 실제 비용 절감률 **not found**.

## 8. 공개 데이터 및 코드: 2021–2026년 추가 후보

기존 보고서에 포함된 OSHA ITA, NLSY79, NSRR FD-CSR, FIPS/UMP, HSE FRI 등을 제외하고 보완 후보를 찾았다. 아래에서 '공개'는 페이지/자료 접근이 확인되었다는 뜻이지 이용 허락, 완전한 분모 및 검증까지 보장하지 않는다.

| 데이터/코드 | 실제 확인 범위 | TAKT 사용 가능성 및 금지 | URL |
|---|---|---|---|
| MSHA Accident Injuries + Part 50 address/employment | 미국 광업 보고 데이터 2000년 이후; 공식 다운로드와 자료 정의 접근. 2026년 3분기 파일 2026-11-19 갱신 표시 | 사고 시각·근무경과시간·업무분류의 기술통계와 기록 파이프라인 연습. 사건 없는 개인별 교대·휴게·노출시간 전수표 확보는 not found | https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp ; https://arlweb.msha.gov/STATS/PART50/p50y2k/p50y2k.HTM ; https://arlweb.msha.gov/STATS/PART50/P50Y2K/AITABLE.HTM |
| NASA ASRS | 익명화 서술 및 분석코드, CSV 내보내기 최대 10,000건/회; fatigue report set | 오류 유형·방어층 taxonomy 학습. 자발적 보고이며 NASA가 개별 진술을 검증하지 않음; 분모 없는 사고율 계산 금지 | https://asrs.arc.nasa.gov/search/database.html ; https://asrs.arc.nasa.gov/search/reportsets.html |
| FMCSA Crash Risks by CMV Driver Schedules | ELD duty logs, 사고 및 점검 위반 연결 연구계획; 2025 정보수집 공고 | 작업·운전시간 분리 및 노출 분모 설계. 개인별 연결 원시 데이터의 무조건 공개 다운로드는 not found | https://www.fmcsa.dot.gov/research-and-analysis/research/crash-risks-cmv-driver-schedules ; https://www.fmcsa.dot.gov/regulations/federal-register-documents/2025-19975 |
| Klyve et al. NRPwF | 논문 및 근사 검증 방법 공개, 실제 근무표 사례 | 작은 스케줄러 근사 테스트를 독립 재구현. 재현 가능한 전체 스케줄러 코드/원시 실제 근무표의 공개 배포 확인 not found | https://doi.org/10.1007/s10729-022-09613-4 |
| Manners et al. AcutePerformance_ShiftWork | 공개 Python 저장소, Apache-2.0 표시, models, ppredict, example_dataset.csv, main.py, requirements.txt | PVT 예측 모형 재현 연구. 실제 수면 센서 데이터 입력 모델로 우리 스케줄러의 건강정보 없는 운영 모형에는 부적합 | https://github.com/jackmanners/AcutePerformance_ShiftWork ; https://doi.org/10.1111/jsr.14138 |
| Xiang, Fan, Bai, Lv & Lei (2024), Scientific Data 11:427 | 71명 수면박탈/정상수면 두 세션 EEG 및 인지 데이터(PVT), 공개 데이터 기술논문 | 실험적 PVT 측정과 paired 평가 연구 참고. 센서 도입 요구 아님; 실제 공정 교대·오류 원시 데이터가 아님. 이번 조사에서 데이터 파일 직접 다운로드·실행은 미실시 | https://doi.org/10.1038/s41597-024-03268-2 ; https://www.nature.com/articles/s41597-024-03268-2 |
| NRC IDHEAS-ECA | 공식 보고서에 HEP 지원 소프트웨어, 통합 인간 오류 자료, 예제 명시 | 행동 경로의 입력·출력 정의 참고. 최신 실행 코드의 공개 배포 및 라이선스와 fab 작업별 검증은 not found | https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/sr2256 |
| HeWoS 및 Gap 개입 | 공개 논문·등록정보·부록 링크, 시험 집계결과 | 군집 개입의 효과 및 비용 분석 재현 참고. 개인별 근무표-행동기회-오류-결근 연결 원자료의 자유 다운로드는 not found | https://clinicaltrials.gov/study/NCT04693182 ; https://doi.org/10.1001/jamanetworkopen.2025.31568 ; https://doi.org/10.1287/mnsc.2021.4291 |
| Moen et al. 2025 | 논문 및 근거 표의 연구별 노출/결과 대비 | 효과 방향·이질성에 대한 외부 sanity check. 범위를 생산성·오류의 상수로 쓰지 않음 | https://doi.org/10.1136/bmjopen-2025-100931 |

### 8.1 광업과 운송의 중요한 분모 문제

Friedman, Almberg & Cohen (2019), Occupational and Environmental Medicine 76:389–395, https://doi.org/10.1136/oemed-2018-105558 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6585269/ 은 미국 MSHA 데이터로 교대 시작 9시간 이상 경과 후 발생하는 상해를 분석했다. 기존 데이터가 어떤 질문에 쓰였는지 확인하기 위해 이전 연구를 포함했다. 석탄 및 비석탄 작업의 시간대별 패턴이 다르고, 작업장/업무 구성 및 경험 차이가 중요했다. 이는 사고 발생 시각과 총 노출시간을 구분해야 함을 보여주는 사례다. 해당 논문의 FTE 산식을 검증 없이 우리 시간구간 위험률로 바꾸지 않는다.

FMCSA의 과거 운전자 연구 설명은 운전시간 외 비운전 업무시간을 포함하면 교대 후반의 안전사건 위험 관계가 달라진다는 점과 휴게 후 구간의 위험을 별도 분석했다는 점을 제공한다. https://www.fmcsa.dot.gov/research-and-analysis/research/crash-risks-commercial-motor-vehicle-cmv-driver-schedules . TAKT도 설비 조작, 감시, 청소, 인계, 호출 등 비직접생산 시간의 노출을 무시하면 안 된다. 운전자의 주행·충돌 배수를 공장 노동에 전이하지 않는다.

사고 데이터만으로는 p(error | shift, task)를 계산할 수 없다. 실제 사건이 발생한 교대 목록은 분자이며, 모든 정상 교대와 해당 위험시간이 분모이다. ASRS는 사고/준사고의 유형을 분류하는 데 유용하지만 보고하지 않은 사건과 정상 수행 기회를 알 수 없다. 우리 시뮬레이터의 생성기회 기록을 사고기록과 연결하는 이유다.

### 8.2 새로 확인한 ML 코드의 검증 수준

Manners, Kemps, Guyett, Stuart, Lechat, Catcheside & Scott (2024), Journal of Sleep Research e14138, https://doi.org/10.1111/jsr.14138 . 건강한 지원자 24명의 통제 실험에서 수면 후 야간 모의근무의 10분 PVT를 예측하는 extra-trees 모형을 연구했다. 보고 RMSE는 반응시간 19.9 ms, 반응속도 0.42회/s, lapse 수 7.2회, ≥5 lapse 여부 분류 정확도 84%, MCC 0.59 및 F1 0.83이다. 500ms 이상 반응을 lapse로 정의한다. 입력에 매트리스 아래 수면 센서의 자료를 사용했다. 저자들은 참가자별 그룹 홀드아웃 평가도 실시했다고 보고했다. 출처: https://pubmed.ncbi.nlm.nih.gov/38185773/ ; https://onlinelibrary.wiley.com/doi/10.1111/jsr.14138 .

코드: https://github.com/jackmanners/AcutePerformance_ShiftWork . 저장소 README에 scikit-learn 학습 모델과 ppredict.PerformancePredictor 실행 인터페이스, 예시 데이터와 사용범위를 안내한다. Apache-2.0 표시는 확인했으나 모델 파일·학습 데이터·배포 조건을 독립 감사하거나 실행하지 않았다. 연구자가 제시한 예측정확도와 전체 작업자·산업에 대한 외부검증은 다르다. 이 연구에서 타인의 수면을 감시하면 공장 배치 성능이 좋아진다고 결론내릴 수 없다.

전이할 ML 방법은 (1) 서로 다른 참가자/교대가 학습과 평가에 섞이지 않는 그룹 검증, (2) RMSE와 사건 분류 성능을 함께 측정, (3) 복잡모델과 단순 모델을 비교, (4) 입력 허용범위 및 단위 명시다. 피로 감지 생체센서와 개인 분류는 운영 모듈의 데이터 요구로 넣지 않는다. 실제 schedule-only 반도체 공정 오류 예측 공개 코드 및 독립 검증은 **not found**.

## 9. 통계·인과추론: 같은 업무량 비교와 미사용 교대 테스트

### 9.1 2025 TARGET 지침에서 개입 정의를 가져오기

Cashin, Hansford, Hernán, Swanson et al. (2025), BMJ 390:e087179, TARGET Statement, https://doi.org/10.1136/bmj-2025-087179 ; JAMA 병행 출판 https://doi.org/10.1001/jama.2025.13350 . 관찰자료에서 개입 비교 효과를 추정하려면 가상의 목표 무작위시험을 명시하고 이를 어떻게 모사했는지 보고하도록 제안한다. 이는 보고 지침이며 인과 식별을 자동 보장하지 않는다.

우리 비교 계약(제안):

| 항목 | 명세 |
|---|---|
| 대상 | 적법한 배치가 가능한 역할·자격, 충분한 휴게 커버리지와 작업로그가 있는 교대/팀 |
| 정책 A | 실제 현재 활성인 교대/휴게/배치 정책 |
| 정책 B | 짧은 교대 간 휴식 감소 또는 보호휴게/대체 인력/업무분산 중 명시한 한 가지 정책; 복합 변경은 이름과 구성 기록 |
| 배정 시점 | 교대표를 확정하기 직전, 외생 수요·설비 및 초기 이력 동결 |
| 추적기간 | 같은 업무 수요/시작상태와 여러 완전 교대; 미완료 일 및 이후 발견 품질오류 추적 규칙 |
| 주결과 | 작업군별 기회당 오류 또는 위험 노출당 사건, 양품, 미완료 작업, 안전 커버리지, 노동 및 품질비용 |
| 기전 분석 | 작업군·부하·검출조건이 비교 가능한 관측에 한해 근무표/노출-오류 관련성 평가 |
| 정책 총효과 | 동일 외생 수요와 설비 조건에서 배치 변화가 인당 업무량, 인계, 대기를 바꾸도록 허용; 발생한 결과 전체 비교 |
| 실패/기권 | 안전/법규 위반, 미완료·오류 분모 누락, 교정 실패, 지원 범위 밖, 후보 예산 부족 |

실험에서 동일인 사례 교차(case-crossover)를 현장 원인 분석의 보조법으로 사용할 수 있다. Ropponen et al. (2026), https://doi.org/10.1016/j.shaw.2025.11.002 는 사고 전 이력과 대조 이력을 비교했다. TAKT는 익명 팀/작업군 수준 기록을 기본으로 하고, 실제 개인 연결이 필요한 별도 안전 연구는 데이터 권한 및 윤리 검토를 거치며 인사 배정에 이용하지 않는다. 기전 추정에서 시간에 따라 달라지는 작업량·제품 mix·공정상태·검사 강도의 교란이 남을 수 있다.

조건부 비교의 직접 표현:

$$
\Delta_{\text{policy}}=E[Y^{\pi_B}-Y^{\pi_A}],\qquad
\Delta_{\text{matched}}(j,w)=E[Y\mid B,j,w]-E[Y\mid A,j,w].
$$

Y는 하나의 정의된 결과; 첫 번째는 두 정책의 잠재결과 평균 차이, 두 번째는 작업 j 및 부하 w의 조건부 관측 평균 차이. 두 번째 식만으로 인과 효과를 선언하지 않는다. 부하가 정책의 결과이면 서로 다른 estimand다. 근거: https://doi.org/10.1136/bmj-2025-087179 ; https://pubmed.ncbi.nlm.nih.gov/33619044/ .

### 9.2 짝지은 시뮬레이션과 외부 검증의 차이

동일 시드로 비교하는 것은 시뮬레이터 내의 정책 비교 분산을 낮추기 위한 실험 설계다. 사용자 프로젝트에서 적용하는 기준이다. 하지만 두 정책에 같은 잘못된 피로 계수를 넣으면 paired CI가 좁아져도 실세계 정확도가 좋아지지 않는다. 다음 세 시험을 분리한다.

| 시험 | 학습/기준 | 홀드아웃 대상 | 판정 |
|---|---|---|---|
| 상태 모형 근사 검증 | 고정 f/d 또는 full fatigue model | 미사용 교대표/초기이력/업무 조합 | cache/full 차이 및 과소예측 |
| 관측 예측 검증 | 현장 교대·기회 자료 일부 | 시간순 나중 교대, 다른 팀/제품군, 미사용 교대 유형 | 실제 오류/검출/처리시간의 작업별 교정 및 구별력 |
| 운영 정책 검증 | 사전 선정·동결 후보 | 독립 시드 묶음 및 새로운 부하 시나리오; 가능하면 전향 현장 개입 | 안전 제약, 품질·처리량·비용, 유효 업무 수행, 불확실성 |

모든 정책에 같은 로트·수요·설비 고장 입력을 제공하되 정책으로 인해 업무 기회 수가 달라진 경우 사건 ID가 대응하는 부분에서만 공통 난수를 사용한다. 한 시드에 생성한 이벤트 수가 독립 교대 표본 수는 아니다. 결과는 시드 쌍 단위로 추정하고, 현장 자료는 교대/팀 군집을 고려한다. 필요한 표본수 및 실제 오차 분산 **not found**. 방법론 참고: https://doi.org/10.1007/s10729-022-09613-4 ; https://doi.org/10.1111/jsr.14138 ; https://doi.org/10.1136/bmj-2025-087179 .

### 9.3 최근 ML 보고기준 TRIPOD+AI에서 가져올 것

Collins, Moons, Dhiman, Riley et al. (2024), BMJ 385:e078378, TRIPOD+AI, https://doi.org/10.1136/bmj-2023-078378 . 임상 예측모델의 회귀·ML 결과 보고를 갱신한 지침이다. 우리 소프트웨어가 임상제품이라는 뜻은 아니며 입력, 결과 정의, 데이터 분리, 교정·성능, 적용 집단과 제한, 재현성을 공개하는 공학적 검증 카드에 활용한다.

추천하는 비교모형(제안):

| 모델 | 특징 | 탈락 또는 승격 기준 |
|---|---|---|
| A0 | 교대/피로 항 없음, 작업군별 base rate | 복잡 모델이 이를 이기지 못하면 기준 유지 |
| A1 | 모든 공정 동일 야간·교대길이 배수 | 반드시 검증할 반증 대상, 특정 작업군의 보정 실패 시 거부 |
| A2 | 작업/시간대/실제 노출/휴게/부하 회귀 | 해석 가능한 1차 실측 기준 |
| A3 | 상태 누적·회복 + 행동 경로 및 부하 상호작용 | 충분한 홀드아웃 개선 및 근사·전체모형 검사 통과 시 채택 |
| A4 | 유연한 트리/boosting 또는 시간 이력 모델, 허용된 운영 입력만 | 과적합/OOD를 통제하고 별도 검증에서 개선을 보일 때만 |
| A5 | 외부 생리 또는 근육 모형 | 연구용 비교 전용; 실제 수면·생체 정보를 요구하면 운영 배치 입력으로 불허 |

오류 발생 확률뿐 아니라 인터록/검사에 의한 차단 확률을 별도 평가한다. 모든 k의 실측 근거가 부족하면 모형이 반환해야 할 값은 'unknown/검증 부족'이다. 외부 연구의 보고치와 사내 합성 난수 예측을 현장 검증으로 위장하지 않는다.

### 9.4 기회당 오류 보정 및 보편 배수 탈락의 명시적 판정

직무 j 및 일정군 g를 홀드아웃에서 정하고 실제 오류 y_n, 예측 p_n에 대해

$$
\widehat r_{jg}=\frac{\sum_{n\in(j,g)}y_n}{N_{jg}},\quad
\bar p_{jg}=\frac{\sum_{n\in(j,g)}p_n}{N_{jg}},\quad
B_{jg}=\bar p_{jg}-\widehat r_{jg}.
$$

N_{jg}는 관측 가능한 오류 기회 수(검사되었는지, 결과가 알려져 있는지 포함). N=0인 셀은 NA, 0% 오류가 아니다. 절대 calibration gap B의 단위는 확률 또는 100을 곱한 %p. 위험 노출시간당 사건은 이 이항 기회 식과 분리한다.

업무군별 오류가 희소하면 아래 부분 풀링 회귀를 후보로 둔다.

$$
\beta_{jm}\sim \mathcal N(\mu_{\beta,m},\sigma_{\beta,m}^2).
$$

β는 업무별 노출 효과, μ와 σ는 업무군 간 분포의 모수(β와 같은 단위). 이는 데이터 희소성을 줄이는 통계 설계 가설이지 생리적으로 모두 동일하다는 의미가 아니다. 예측 불확실성을 함께 보고하며, 다른 공정·시간대 효과는 필요에 따라 분리한다. 개인별 건강 효과 random effect는 만들지 않는다.

사전 약속한 ε_{jg}>0에 대해 다음은 **운영 검증 계약 제안**이다.

- 각 핵심 작업군에 대해 교정 오차의 사전 정의 신뢰구간이 [−ε_{jg},+ε_{jg}] 안에 들고, 비교 모델 대비 손실(기존 보고서의 Brier/log-loss) 및 처리시간 검증 기준을 통과할 때만 승인한다.
- A1이 작업군별 오차를 체계적으로 만들거나 사전에 지정한 허용범위/비열등 한계를 충족하지 못하면 reject. 표본 부족으로 확인 불가능하면 inconclusive이며 승인하지 않는다.
- 같은 총 오류 건수라도 기회 수·양품 수 감소 또는 검사 감소로 설명되면 개선으로 세지 않는다.
- 로그손실의 비교를 위해 시험 전 p의 경계 처리 규칙을 고정하며, 같은 데이터로 A2/A3/A4를 고르고 다시 그 데이터에서 승격 판정하지 않는다.
- 허용범위 ε와 최소 독립 교대수, 사이트별 외삽 기준은 현장과 협의해 등록해야 한다. 실제 값 **not found**.
- 다수 작업군 중 평균의 개선으로 특정 중요 작업군의 나쁜 보정을 상쇄하지 않는다. 작업군별 CI 및 여러 비교를 고려한 사전 판정 계약을 둔다.

근거: 최근 예측 보고지침 https://doi.org/10.1136/bmj-2023-078378 ; 일반 보고서의 교정 참고 https://doi.org/10.1186/s12916-019-1466-7 ; 사고 문헌의 이질성 https://doi.org/10.1136/bmjopen-2025-100931 . 구체 허용식은 TAKT 설계안이다.

## 10. 구현 우선순위 및 산출물: 무엇을 추가할 것인가

기존 보고서의 WorkerScheduleState/TaskErrorModel과 중복 개발하지 않고 다음 확장을 권고한다. 코드 저장소 내부 구현은 이번 조사 대상이 아니며 실제 파일명/함수명으로 확정하지 않는다.

| 우선 | 확장 | 입력/산출물 | 최소 수용시험 |
|---|---|---|---|
| P0 | 일정이력·노출 관측 | 교대 시작/끝, 직전 간격, 실제 휴게, 수요·자격·업무량·인계 | 교대경계·타임존·중복기록 테스트; 업무 외 시간을 실제 수면으로 표시하지 않음 |
| P0 | 행동 경로와 검사/차단 계측 | action opportunity ID, task type, 실패모드, 결과 관측 여부, 보호장치 | 정상 기회 포함, 오류 차단과 최종 불량 구별, 자동화 장비 상태와 분리 |
| P0 | 제약/안전 게이트 | 법규/사업장 규칙, 자격, 휴게 대체, 연속 업무/회복기회 | 위반 일정은 비용 계산 이전 후보 탈락 |
| P1 | 근무표 전이 캐시 | 저차원 상태, 근사 버전, 실제 부하 범주, 이전 일정창 | 미사용 일정에서 full 대비 과소예측, 정확한 상태 복원 및 입력 동일성 |
| P1 | 경제 장부/배치 팔 | 추가 인시, 유급휴게, 교대 인계, 대체, 품질/정지/미완료 | 중복 비용 없음, 동일 수요에서 다른 실제 완료량이 표시됨 |
| P1 | 홀드아웃 판정 카드 | A0–A4, 작업별 기준율, 예측/관측, CI, OOD/unknown | 사전 계약 기준으로 A1 거부/보류 여부 결정 |
| P2 | AMS 경로·후보 탐색 | 작업 설계 위험 원인, 합법 레버, 축약 예측, full DES 결과 | 자연종료/예방/실제복구 구분, 오라클 유출 금지, 기존 120초 제약에서 평가 가능 후보수 측정 |

개발팀이 보아야 할 레버별 출력은 '피로 점수 0.42→0.37' 한 줄이 아니라 다음의 계약이다: 기준 대비 어떤 근무시간/보호휴게/인계/커버리지가 바뀌었고, 어떤 업무 행동 기회의 오류 예측이 변화했고, 그 예측이 어떤 실측 홀드아웃에서 검증됐으며, 비용과 생산량은 어떤 범위로 변하는가. 위험 제어의 아이디어 출처: https://stacks.cdc.gov/view/cdc/208668 ; https://doi.org/10.1007/s10729-022-09613-4 ; https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/sr2256 ; https://doi.org/10.1136/bmj-2023-078378 .

## 11. 남은 증거의 빈칸 및 조사 한계

| 증거 요구 | 조사 판정 |
|---|---|
| 반도체 공장 12개 공정별 작업자 정상·오류 기회와 교대/실제 휴게/업무량/검출·품질 결과를 동시에 갖춘 공개 원자료 | not found |
| 반도체 일정 기반 오류 모형의 독립 현장 검증 코드 및 배포 허가 | not found |
| 기회/시간 단위 오류 hazard의 작업별 계수, 휴게와 여러 교대 간 회복시정수 | not found |
| 개인 정보 없는 스케줄 모델이 8h/12h 반도체 교대의 수율과 사고를 외부 검증했다는 직접 근거 | not found |
| 2026년 고정/회전 야간 차이에서 선택·작업 내용·적응의 독립 인과 크기 | not found |
| HeWoS 결근 개선의 실제 제조 현장 경제효과 및 비용 | not found |
| NRC HEP 및 Manners PVT 코드의 TAKT 오류 확률 교정·설치 및 실행 속도 | not found |
| 캐싱/LNS가 AMS의 79초 후보시간 및 현재 funnel을 실제 얼마나 개선할지 | not found |
| 실제 공장의 교대 법규·협약·수당·작업 배분·임계 위험 허용치 | not found |

검색은 일반 웹 검색으로 수행한 서술적 보완 조사이며 체계적 고찰이나 논문 원자료 재분석이 아니다. 기존 일반 조사본의 문헌 목록과 구조를 확인하고 주요 신규 문헌을 선택했다. Springer의 스케줄링 원문, Oxford Sleep 시험, JAMA Network Open 논문, PLOS ONE 고찰, Cochrane 공식 요약, SJWEH의 2026 논문 초록 페이지, NASA·MSHA·ICAO 및 OSHA/NIOSH 공식 자료, 코드 저장소 README 등을 열어 확인했다. 일부 출판사 및 PMC/NRC 원문 열기는 403, CAPTCHA 또는 cache miss였으므로 해당 연구의 출판사·기관 검색 노출 초록, PubMed 저자 초록 및 대체 공개 페이지로 범위를 제한했다. HRC 논문 일부는 초록 확인 수준이다. 전체 부록/개별 원자료와 코드 설치·실행은 수행하지 않았다. 'not found'는 검색에서 확인하지 못했다는 뜻이며 자료의 존재 자체를 부정하지 않는다.

임의 결정은 (a) 최근 연구를 우선하여 의료와 OR·운송·원자력·HRC·경제 및 통계로 범위를 한정, (b) 생체·건강·가정 정보 없는 역할/팀 수준 모델, (c) 안전·법규 하드 제약 및 업무군별 교정 기준, (d) 기존 f/d 모형을 유지하되 일정 캐시·조건부 행동 그래프를 별도 후보로 둔 것이다. 이들은 채택 확정이 아니라 검증을 요구하는 설계 제안이다. 보고서에서 외부 수치와 내부 잠정 수치, 연구 모형과 TAKT용 신규 수식을 분리했다.

## 12. 최종 표 — 이웃 분야 시각이 우리 사례에서 바꾸는 것

| 우리 사례에 추가하거나 변경할 권고 | 근거 URL |
|---|---|
| 근무표 위험은 최근 이력의 전이표로 빠르게 계산하고 full DES로 재검증; 생물학적 개인 맞춤은 제외 | https://doi.org/10.1007/s10729-022-09613-4 |
| 8h/12h·야간 단일 배수 대신 짧은 교대 간격, 회전 패턴, 연속 노출, workload 상호작용 검증 | https://doi.org/10.1002/14651858.CD010639.pub2 ; https://doi.org/10.1136/bmjopen-2025-100931 ; https://doi.org/10.5271/sjweh.4291 |
| 휴게/교대 개선의 졸림·업무 피로·오류·결근·비용을 각각 검증 | https://doi.org/10.1371/journal.pone.0272460 ; https://doi.org/10.1093/sleep/zsae086 ; https://doi.org/10.1001/jamanetworkopen.2025.31568 |
| 오류를 탐지·이해·결정·실행·협업과 검출/차단 기회로 연결 | https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/sr2256 |
| 교대 규정 준수 외 잔여 위험·후속 평가; 위험 제거/재설계 우선 | https://www.icao.int/operational-safety/fatigue-management/fatigue-management-approaches ; https://stacks.cdc.gov/view/cdc/208668 ; https://www.osha.gov/worker-fatigue/prevention |
| 업무 배분과 사이클타임·물리부하를 다목적으로 비교; 자동공정은 불변 | https://doi.org/10.1016/j.cie.2023.109855 ; https://doi.org/10.1016/j.cie.2024.110774 |
| 동일 수요의 정책 총효과와 동일 작업부하 기전 비교를 분리하고 인계·대체·결근비용 포함 | https://pubmed.ncbi.nlm.nih.gov/33619044/ ; https://doi.org/10.1287/mnsc.2021.4291 ; https://doi.org/10.1136/bmj-2025-087179 |
| 사고 분자만 있는 데이터에서 발생률 추정 금지, 오류 없는 업무기회 기록 | https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp ; https://asrs.arc.nasa.gov/search/database.html ; https://doi.org/10.1136/bmjopen-2025-100931 |
| 공개 코드에서 그룹 홀드아웃·검증 절차만 이식, 개인 수면 입력 제외 | https://github.com/jackmanners/AcutePerformance_ShiftWork ; https://doi.org/10.1111/jsr.14138 ; https://doi.org/10.1136/bmj-2023-078378 |
| 작업별 미사용 교대의 calibration을 통과하지 못한 universal multiplier 거부; 안전 제약 먼저 | https://doi.org/10.1136/bmj-2023-078378 ; https://doi.org/10.1136/bmjopen-2025-100931 ; https://www.cdc.gov/niosh/fatigue/about/ |
