---
id: F01-webgpt-practice
question_id: F01
domain: factory-sim
source: webgpt-practice
title: 설비 겨냥 — 진짜 문제 설비를 상위 몇 위 안에 넣기 · 후보를 빨리 거르기
origin: AMS 깔때기 근본 원인(11-10) — 위치 14/71 · 후보 평가 1개에 79초
---
# F01 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 다단 공정의 원인 설비 후보 검색과 120초 이내 조치 후보 평가: 현장 실무 · 표준 · 벤더 관점

조사 기준일: 2026-11-29.

## 0. 조사 범위와 결론

기존 일반 조사 원문을 GitHub master에서 읽었다. 기존 보고서가 다룬 SoV, PCA/RBC, Granger/TE/PCMCI, RRF, Hyperband, OCBA 및 의사결정 이론을 다시 문헌사 순서로 정리하지 않고, 이번에는 실제 제조업이 어떤 데이터와 업무 절차를 갖추고 후보를 선별하는지, 상용 도구가 어떤 계산 단축 기능을 구현하는지, 공개 수치가 무엇을 측정한 것인지에 집중한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md

근거를 네 가지로 구별한다.

- [표준] 표준 발행기관의 공개 범위·초록·공개 안내. 유료 규격의 미열람 조항은 추정하지 않는다.
- [현장] 제조사/운영기업 소속 저자의 사례 보고, 실제 운전 데이터 또는 실제 장비를 활용한 시험. 보편적 성능 보증은 아니다.
- [벤더] 제품 공식 문서와 고객 사례. 기능의 존재와 사례의 주장만 인정하며 독립 검증과 구별한다.
- [제안] TAKT/AMS에 적용할 설계·산식·실험 조건. 출처가 해당 설계를 의무화하거나 효과를 보증한다는 의미가 아니다.

**핵심 결론:** AMS는 검출기의 교체부터 할 필요가 없다. 장비·챔버·레시피·제품 계보·실행 시각·정비 이력을 연결하는 사건 중심 데이터 구조를 먼저 갖추고, 현재 센서 랭킹에 공정 경로를 반영한 잔차와 장비 공통성 분석을 더한다. 그 다음 조치 가능성 및 위험을 확인하고, 저비용 모델로 후보를 비교하며, 동일 상태에서 분기된 정밀 시뮬레이션을 남은 시간에 실행한다. SEMI E133은 FD, FC, FP, SPC, R2R의 인터페이스를 다루고, EDA/GEM300은 분석에 필요한 데이터 수집과 공정 맥락을 제공한다. 실제 팹 TCA 연구는 이상품의 장비 이력과 비교군을 이용한 원인 추적의 중요성을 보여준다. Simio와 AnyLogic은 여러 시나리오·반복실험을 다루며, MathWorks와 Ansys는 고비용 계산용 대리모델 및 실행 재사용 기능을 제공한다. 그러나 이 중 어느 자료도 TAKT에서 특정 top-k 정확도나 120초 내 후보 수를 보장하지 않는다.

근거: https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; https://www.semi.org/en/products-services/standards/information_and_control ; https://doi.org/10.1109/ASMC.2002.1001604 ; https://www.simio.com/events/how-to-find-the-best-model-configuration-using-simios-optimization-and-statistical-analysis-tools/ ; https://www.anylogic.com/features/online-simulation/ ; https://www.mathworks.com/help/gads/surrogateopt.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/opti_api/opti_api_external_metamodel.html

## 1. 먼저 현재 제품의 병목을 현장 지표로 재정의한다

내부 자료: 질문 및 프로젝트 첨부 01-FACTORY-SIM-BRIEF.md(2026-11-28, 내부 잠정 계측치), 기존 F01 보고서(위 GitHub URL). 이하 내부 수치는 외부 업계 수치가 아니다. 외부 공개 URL이 없는 내부 원자료는 파일명으로 명시한다.

| 단계/별도 계측 | 관측 | 비율(소수 첫째 자리 반올림) | 해석 |
|---|---:|---:|---|
| 검출 | 59/65 | 90.8% | 검출 가능한 사례 기준 |
| 정답 장비 | 14/71 | 19.7% | 검출 분모와 다름 |
| 여러 장비 허용 시 정답 장비 | 42/71 | 59.2% | 후보 수 규약 불명; Hit@3라고 부를 수 없음 |
| 정답 원인 | 8/71 | 11.3% | 장비 적중과 별개 |
| 레버 연결 | 7/71 | 9.9% | 조치 유효성과 별개 |
| 실제 해결 | 0/81 | 0% | 물리 제거와 경제 조항을 모두 요구 |
| 별도 1위 계측 | 16/92 | 17.4% | 정답 장비 순위 평가 |
| 실행 후보가 진짜 장비를 대상으로 함 | 10/62 | 16.1% | 의사결정 시점 기준 |
| 정답 장비 직접 정비 | 5/5 | 100% | 선택된 소규모 실험; 모집단 확률 아님 |

추가 내부 시험(20건, 물리 평가 60건): 장비 6건 중 물리 제거 5건, 경제 조항 통과 1건; 소모품 5건 중 실행 가능 후보 존재 1건, 물리 제거 0건; 사람 4건 중 물리 제거 1건, 경제 통과 0건; 사고 3건 및 차량 2건 물리 제거 0건. 총 물리 제거 6건 중 5건은 경제 조항 불통과였다. 이 수치 때문에 0/81을 알고리즘의 물리적 실패만으로 해석하거나 5/5를 모든 장비 고장에 일반화하면 안 된다.

[제안] 분모가 다른 단계의 비율을 곱하지 않는다. 동일한 사건 ID에 대해 검출 → 장비 후보 검색 → 원인 확인 → 실행 가능한 레버 → 실제 평가 → 물리 개선 → 경제·안전 통과의 연결표를 새로 만든다. 소모품 정비 주문 승인으로 추가 레버가 사라진 경우와 짧은 자연종료 사건을 별도 코드로 기록한다. '조치 없음'과 '진단 실패'를 구분하되 전체 사건 분모에서 제거하여 성능을 부풀리지 않는다.

이 구분은 제조 장비의 RAM과 이용 상태를 구분하는 SEMI E10, 사후 RCA와 FMEA를 분리하는 IEC 62740/60812의 역할 구분과 양립한다. 표준이 위 AMS 퍼널 자체를 정의하는 것은 아니다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://webstore.iec.ch/en/publication/21810 ; https://webstore.iec.ch/en/publication/26359

## 2. 표준이 실제로 요구/지원하는 것과 요구하지 않는 것

| 발행기관·문서 | 공개 확인 범위 | AMS 적용 제안 | 주의 |
|---|---|---|---|
| SEMI E133-0524, APC Systems Interface | FD, FC, FP, SPC, R2R 등 PCS와 연관 공장 시스템의 기능·인터페이스 | 검출, 원인분류, 조치 평가 및 제어 요청 계약 분리 | 특정 RCA 모델이나 정확도 기준 아님. https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface |
| SEMI E30, E40, E87, E90, E94 | GEM 및 레시피·공정 실행, 캐리어, 기판(웨이퍼) 추적, control job | 설비가 아니라 실제 처리된 웨이퍼·작업 단위로 이력 조인 | 물리적 원인 확정은 별도. https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards |
| SEMI E120, E125, E134, E164 | 장비 모델, 자기기술, 수집 관리, 공통 메타데이터 | sensor → subsystem → chamber → tool ID 및 수집 계획과 단위의 표준화 | 내부 스키마가 곧 규격 준수라는 의미는 아님. https://www.semi.org/en/products-services/standards/information_and_control ; https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata |
| SEMI E148, E157, E151, E160, E116 | 시간 동기화, 모듈 공정 추적, 데이터 품질 이해·통신, 장비 성능 추적 | 실제 이벤트 시각과 기록 수신 시각 구별, 품질 플래그, 모듈별 상태 전환 | 세부 허용 지연·수집 주기는 not found(공개 범위). https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata ; https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI E10-0422 | RAM 및 이용률, 상호 배타적인 6개 기본 장비 상태, MTBF·MTTR 등 지표 | 예정정비/고장정지/정상 운전의 장부를 분리 | AMS off/idle/full power/ramp-up 모델의 상태와 1:1 대응시키지 말 것. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| ISO 17359:2018 | 모든 기계의 상태감시 프로그램 수립 일반 지침 | 측정 계획, 감시 목적, 판정·검증 기록 | 공개 초록 범위. https://www.iso.org/standard/71194.html |
| ISO 13374-1:2003/-2:2007/-3:2012/-4:2015 | 상태감시 데이터 처리·통신·표현의 계열 | 데이터 취득/분석/진단/표현 인터페이스 설계 참조 | 개별 블록 구현 의무나 AMS 단계 동등성은 미검증. https://www.iso.org/committee/51538/x/catalogue/p/1/u/0/w/0/d/0 |
| ISO 13379-1:2025, -2:2015 | 진단 접근법 선택·개발 지침, 데이터 기반 응용 | 현장 지식과 데이터 기반 모델의 병행, 진단 근거 표시 | 2025년판 1부가 2012년판을 대체. https://www.iso.org/standard/88027.html ; https://www.iso.org/committee/51538/x/catalogue/p/1/u/0/w/0/d/0 |
| IEC 62740:2015 | 발생 사건에 대한 RCA 절차 및 기술 선택의 장단점 | 가설 생성, 증거 검토, 원인 판정과 사후 학습 | 온라인 자동제어 알고리즘 규격이 아님. https://webstore.iec.ch/en/publication/21810 |
| IEC 60812:2018 | FMEA/FMECA, 국소·전역 영향, 위험 저감 조치 | 원인-실패모드-영향-검사-조치의 지식 베이스 | 위험순위는 사건별 원인 확률과 다름. https://webstore.iec.ch/en/publication/26359 |
| IEC 60300-3-11:2009 | 신뢰성 중심 정비(RCM) 정책 개발 | 정비/관찰/현 상태 유지 정책의 검토 | 특정 수리 비용 임계치 없음. https://webstore.iec.ch/en/publication/1296 |
| AIAG & VDA FMEA Handbook, 2019 | 7단계 접근, 모니터링·시스템 응답, Action Priority로 RPN 대체 | 안전·심각도 기반 조치 우선순위와 추정 원인 순위를 별도 보관 | 자동차 공급망 방법의 차용이지 반도체 규격 준수는 아님. https://blog.aiag.org/new-aiag-vda-fmea-handbook-and-trainings-available |
| ISO 23247-4:2021, -5:2026, -6:2026 | 디지털 트윈 정보 교환, 디지털 스레드, 트윈 합성 | 정밀 시뮬레이션과 축약 모델의 상태·입출력·버전 연결 | 자동 조치 정확도/속도 보증 아님. https://www.iso.org/standard/78745.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/74/87425.html ; https://www.iso.org/standard/87426.html |
| ISO/TR 23247-100:2025 | 반도체 잉곳 성장 공정의 모니터링/제어 트윈 설계 사례 | 반도체 단위 공정별 트윈 계약을 설계하는 참고 사례 | 웨이퍼 12단계 RCA 벤치마크는 아님. https://www.iso.org/standard/90387.html |

[표준 검토 결론] 표준은 데이터와 업무의 공통 언어 및 추적 가능성을 주는 것이지, 상위 3개 안에 정답 설비가 들어가야 한다거나 PCA 순위를 쓰라거나 120초 내 정비 후보를 몇 개 평가하라고 정하는 것이 아니다. 이와 같은 수치 요구 또는 공식 표준의 RBC·TE·RRF·OCBA 의무 채택 조항: not found. 표준 원문의 유료 본문을 구매·열람하지 않았으므로 위 표는 공개 범위에 한정한다.

## 3. (a) 현장의 다단 공정 원인 설비 추적

### 3.1 장비 공통성 분석(Tool Commonality Analysis, TCA): 센서 랭킹에 없는 관측축

[현장] G. Kong, 2002, "Tool commonality analysis for yield enhancement", 13th IEEE/SEMI Advanced Semiconductor Manufacturing Conference (ASMC), DOI https://doi.org/10.1109/ASMC.2002.1001604 ; 출판사 초록 https://ieeexplore.ieee.org/document/1001604/ . 불량 lot들이 거친 장비의 공통성을 전자 lot 추적 시스템으로 조사한다. 비교 표본 선택, 데이터 분류, 시간에 따른 분석 및 재진입 장비를 다루며 양산 팹 수율 개선에 적용한 사례다. 공개 초록에서는 장비 Hit@k, 평균 진단 시간, 수율 개선의 정확한 수치: not found.

[제안] AMS에서 공통성 분석을 기존 순위와 병렬로 실행한다. lot 또는 wafer q의 단계 s에서 장비 i를 사용한 여부를 X(q,s,i)∈{0,1}, 이상 판정 Y(q)∈{0,1}로 둔다. 비교는 동일 제품·레시피·단계 및 적절한 시간 창 안에서 한다.

| | Y=1 (불량) | Y=0 (양품) |
|---|---:|---:|
| 장비 i를 거침 | a | b |
| 비교 장비를 거침 | c | d |

$$p_i=a/(a+b),\quad p_{\neg i}=c/(c+d),\quad RD_i=p_i-p_{\neg i},\quad RR_i=p_i/p_{\neg i},\quad OR_i=ad/(bc).$$

a,b,c,d는 중복 제거된 제품/lot 수(선택한 단위를 명시), RD는 불량률 차이, RR은 위험비, OR은 오즈비이다. 분모가 0이면 임의의 0으로 대체하지 말고 계산 불가 표시 후 정확검정/사전에 정한 보정을 사용한다. p-value만으로 정렬하지 않고 표본 수, 효과크기, 불확실성, 공정 맥락을 함께 출력한다. 이 산식은 TCA 아이디어를 구현하기 위한 기본 비교량이며 Kong의 특정 알고리즘을 그대로 재현한 것은 아니다. 근거: https://doi.org/10.1109/ASMC.2002.1001604 ; https://www.itl.nist.gov/div898/handbook/

중요한 제한: 12단계에서 매번 한 장비만 통과한다면 X가 항상 1이 되어 동일 단계 내 비교가 불가능하다. 이때에는 다른 시간대 정상 run, 동일 상태의 기준 모델, 정비 전후 비교 또는 통제된 가상 개입을 사용한다. 다이싱 이후에는 wafer→die→package의 자식 관계 및 조립 시 여러 입력품의 합류를 보존한다. 단순히 downstream 최종검사 장비를 불량 발생 장비로 기록하는 것은 제품 계보를 잃는 설계다. [제안; SEMI 기판 추적과 ISO 디지털 스레드에 근거] https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/74/87425.html

### 3.2 실제 fab 데이터: 단일 설비 순위의 한계와 조합 후보

[현장 데이터+모의 변형] Yu-Chin Hsu, Rong-Huei Chen, Chih-Min Fan, 2012, "Identifying Ill Tool Combinations via Gibbs Sampler for Semiconductor Manufacturing Yield Diagnosis", Winter Simulation Conference, pp. 2230ff. 원문 https://www.informs-sim.org/wsc12papers/includes/files/inv222.pdf

이 연구는 회로 프로브(CP) 수율과 장비 사용 이력을 결합했다. 원 자료는 61 lot, 252개의 이진 사용 변수라는 설명이 있고, 표 7의 비교 대상 장비 수는 248이다(두 숫자를 혼동하지 않는다). 평균 CP 수율은 68.50%, 범위는 23.59~89.48%였다. 실제 데이터 및 추가 표본을 넣어 교란한 두 사례를 비교했다.

| 사례(논문 표 7~8) | 표본 수 | 비교 대상 장비 수 | 정상/이상 그룹 수율 차(퍼센트포인트) | 단일/greedy 계열 대비 Gibbs 조합 결과 |
|---|---:|---:|---:|---|
| 0 실제 데이터 | 61 | 248 | 27.11 | greedy, SERT, Gibbs가 X197·X127 조합 선택 |
| 1 인위 변형 | 83 | 248 | 12.55 | greedy/SERT는 다른 조합, Gibbs는 X197·X127 |
| 2 인위 변형 | 103 | 248 | 14.77 | greedy/SERT는 다른 조합, Gibbs는 X197·X127 |

CART는 세 사례 모두 연구자가 정의한 조합을 찾지 못했다. 논문 표 8의 성공은 이 세 사례의 조합 식별 결과이지 3회 독립 양산에서의 보편적 Hit@k 성능이 아니다. 표의 complexity는 검정 수와 pattern 수가 섞여 있어 753 대 43 등을 CPU 시간의 배율로 인용하지 않는다. 원시 lot 데이터의 공개 다운로드와 장비별 Hit@k: not found. 출처: https://www.informs-sim.org/wsc12papers/includes/files/inv222.pdf

[제안] 현재 AMS fishbone의 그룹 내 레버가 서로 대체 가능하더라도, 설비 간 원인 조합까지 대체 가능하다고 간주하지 않는다. 공정 지식에 있는 상호작용(예: 소재 특성 × 후공정 온도, 상류 치수 × 조립 조건)은 소수 조합 가설로 남긴다. 전체 장비의 모든 조합을 시도하지 말고, 동일 이상품의 통과 경로에서 공통성이 높거나 물리 연결이 있는 조합만 생성한다. 단일 원인 사건과 다중 원인 사건 평가를 분리한다. 근거: 동일 WSC 논문 및 IEC 60812의 국소·전역 영향 범위 https://webstore.iec.ch/en/publication/26359

### 3.3 실제 전공정/후공정 사례: 원인 변수의 의미와 확인

| 사례 및 출처 | 수행한 작업 | 공개된 결과 및 한계 |
|---|---|---|
| Soitec, Guillaume Bugnon·Stéphane Astié 등, JMP Discovery Summit Europe 2020 | 장비 데이터와 수율을 연결하여 Yield Guard 자동 통계검정을 수행. 응답 유형(정규, 비정규, 이진)에 따라 검정 선택 | JMP 사용 2007년부터, 원인 조사 방법 2010년 개발이라는 발표. 장비 top-k/시간 절감률 not found. https://community.jmp.com/t5/Abstracts/Production-Line-Control-in-Semiconductor-High-Volume/ev-p/758153 |
| NXP, Corinne Bergès·Martin Knotter·Maresa Labellarte, JMP Discovery Summit Europe 2022, RFFE yield loss | 최종검사 수율 이슈에서 패키징·laminate·두 die 차이를 FTA로 분기. 271,460 dies, laminate 5종, 최종검사 15항목을 이용, 상관 90% 기준으로 7항목 제거. 8개 모델 비교 | nominal logistic 평균 오분류 4.80%라는 포스터 보고. 이는 laminate 분류 성능이지 원인 장비 top-1이 아니다. 높은 모델 성능에도 신경망의 설명성을 문제로 삼았다. 포스터의 분할 비율 표기는 합계가 맞지 않아 수치를 채택하지 않음. https://community.jmp.com/kvoqx44227/attachments/kvoqx44227/discovery-eu-2022-content/25/1/JMPDisc2022_PosterRef-EU-PO-960_C-BERGES.pdf |
| Sang Jeen Hong·Woo Yup Lim·Taesu Cheong·Gary S. May, 2012, IEEE Transactions on Semiconductor Manufacturing 25(1), 83–93 | 플라즈마 식각 장비의 RF source, RF bias, gas delivery, chamber 등 하위 시스템별 센서 그룹화 및 Dempster–Shafer 증거 결합 | 하위 시스템 검출에서 missed alarms 0이라는 실험 보고, 챔버 누설 모의시험에서 원인 분류 시연. 전체 양산 고장에 대한 Hit@k나 절대 오경보 건수는 공개 초록에서 not found. https://doi.org/10.1109/TSM.2011.2175394 ; https://pure.korea.ac.kr/en/publications/fault-detection-and-classification-in-plasma-etch-equipment-for-s/ |
| James Moyne·Jimmy Iskandar(Applied Materials), 2017, Processes 5(3),39 | 산업 APC의 trace partitioning, 특징 추출, 전문가 선택, 모델·한계 관리 및 PdM 사례 | 단일 장비 univariate FD 설정에 최대 2주라는 실무 보고. 에피택시 램프 고장 예측은 단변량 방식 4–5시간 전에서 다변량 방식 약 5일 전·약 85% 정확도로 개선되었다는 사례. 잠재 경제 효과는 chamber당 연간 108,000달러 추정; 진단 top-k나 실현 절감액이 아님. https://doi.org/10.3390/pr5030039 |
| PDF Solutions, Exensio Process Control 공식 소개 | 전후공정 데이터 통합 및 signature 분석·장비 FDC | 벤더는 전 세계 6/8/12인치 팹에서 40,000개 이상 장비를 관리한다고 주장. 설치 규모와 성능은 구분. 독립 top-k not found. https://www.pdf.com/products/exensio-analytics-platform/modules/process-control/ |
| Applied Materials, Fujitsu Microelectronics 서비스 계약 발표(2009) | E3 FDC, 장비/wafer/lot 피드백 및 R2R 조정의 통합 | 평균 15% 정비 비용 감소는 서비스 프로그램 설명상의 벤더 수치이지 특정 현장의 RCA 정확도/실현값 아님. https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-awarded-key-service-contract-fujitsu |

결론: 실제 사례에서 장비 내부 서브시스템, 센서의 실행 구간, 제품의 사용 이력, 물리적 가설과 사람이 선택할 수 있는 조치가 중요하다. 학술 지표와 현장 수치의 단위가 다르므로 분류 정확도·경보 검출률·예지 시간·원인 적중률을 한 표에서 동일 순위로 비교하지 않는다.

### 3.4 SoV, 다단계 감시, 기여도 및 인과 모델을 현장 데이터 계약으로 번역

기존 보고서의 원리 중 현장에 적용할 최소 공식만 사용한다. Ding, Ceglarek & Shi(2002), Journal of Manufacturing Science and Engineering, 124(2),313–322, https://doi.org/10.1115/1.1445155 는 fixture 및 센서 배치와 공정 간 전파의 관계를 모델링한다. 해당 물리계에서의 설계는 반도체에서 그대로 적용 가능한 보편 계수는 아니다. 일반적인 상태식과 장비 조건부 잔차의 AMS 제안:

$$x_s=A_{s-1}x_{s-1}+B_s u_s+w_s,\quad y_s=C_s x_s+v_s,\quad e_s=y_s-\widehat{E}[y_s\mid x_{s-1},c_s].$$

x_s는 단계 s의 제품 상태 벡터(성분별 nm, 온도, 결함수 등 선언된 단위), u_s는 단계 내 교란, y_s는 관측값, c_s는 레시피·모듈·운전 상태 등 컨텍스트, w_s,v_s는 오차다. A,B,C는 매핑 행렬이며 단위가 서로 다르면 표준화하거나 변환 계수를 선언한다. 표준화 잔차를 사용하여 upstream 영향이 설명되지 않는 국소적 이상을 검사한다. 공정별 고정 전파 계수나 시간창 범용 수치: not found.

PCA 통계량 J=xᵀMx (표준화 센서 x, 무차원)는 감시용이다. Alcala & Qin(2009), Automatica 45(7),1593–1600, https://doi.org/10.1016/j.automatica.2009.02.027 의 단일 방향 ξ에 대한 RBC는

$$RBC(\xi)=\frac{(\xi^T M x)^2}{\xi^T M\xi}$$

이다(분모 양수인 경우). AMS 제안은 센서 하나 대신 장비에 귀속된 여러 방향의 행렬 D_i를 두어 J 감소량을 계산하되, M과 D_i의 랭크 및 그룹 크기의 차이를 정상 검증자료로 점검하는 것이다.

$$R_i=J(x)-\min_f J(x-D_i f).$$

AWS Lookout for Equipment의 공식 문서는 이벤트 검출에 기여한 센서 상위 15개 및 기여 가중치를 보여주는 기능을 설명한다. 이는 센서가 예측에 기여한 정도이지 고장 장비일 확률이 아니다. 해당 문서는 5분 초과 이벤트만 기록한다고 명시하므로 AMS의 몇 틱짜리 사건과 관측 범위가 다르다. 이 사례는 제품 기능의 예이며 서비스 구매 또는 현재 신규 가입 가능성에 대한 판단은 하지 않는다. https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/view-model.html ; https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-results-console.html

[제안] 대표 센서 PCA를 없애지 않되, 랭킹을 출력할 때 원본 태그의 장비/챔버 연결과 탈락 이유를 보존한다. 동일 물리 신호의 복제 태그 여러 개로 인해 한 장비 점수가 과도하게 높아지지 않도록 정상 상태에서의 장비 블록 점수 분포를 비교한다. 상류 제품 상태·설비 상태·환경·제어기 입력을 조건으로 잔차를 구하는 모델을 추가한다. 기여도, 잔차, 실제 조치 효과는 서로 다른 증거로 기록한다. 근거: 위 RBC 원문, SEMI EDA 메타데이터, Hong et al.의 모듈 증거 결합 https://doi.org/10.1109/TSM.2011.2175394 ; https://www.semi.org/en/products-services/standards/information_and_control

## 4. (b) 최대 편차 우선의 실패와 시간 지연 교정

### 4.1 운영 그래프를 먼저 만들고 센서 인과를 그 위에서 해석

[제안] 예를 들어 DUV 노광에서 국소적 작은 편차가 시작되어 현상·식각을 거친 후 계측에서 크게 나타났다고 가정하자. 수치 예시는 설명용이며 실제 공정 측정값이 아니다. 식각 후 계측이 가장 크게 변했다고 해서 계측 장비가 원인이라는 결론은 부적절하다. 반대로 노광·식각 후 센서가 정상이고 계측기의 교정 기록에만 이상이 있으면 계측 장비 자체의 고장도 가능하다. 단순 상류 우선 또한 위험하다. 이 구조적 구분의 근거는 다단 전파 모델과 NXP의 후공정 원인 탐색 사례다. https://doi.org/10.1115/1.1445155 ; https://community.jmp.com/kvoqx44227/attachments/kvoqx44227/discovery-eu-2022-content/25/1/JMPDisc2022_PosterRef-EU-PO-960_C-BERGES.pdf

최소 이벤트 레코드(AMS 설계안):

| 구분 | 필드 | 필요한 이유 |
|---|---|---|
| 식별 | event_id, wafer_id, die_id, package_id, parent_ids, route_step, tool_id, chamber_id | 실제 재료 경로와 분석 대상 연결 |
| 실행 | process_job_id, recipe/version, recipe_step, run_start/end, arrival/departure | 레시피 변경 및 전파 시간 |
| 시간 | source_timestamp, receive_timestamp, simulation_tick, sample_interval, clock_quality | 수집 지연과 실제 발생 시점 분리 |
| 장비 상태 | operating_state, RAM_state, maintenance_state, PM_order, consumable_state_observed | 정상 기준 및 가능 조치의 결정 |
| 센서 | tag, unit, value, quality_flag, sample/trace feature, model_version | 비교 가능성 및 데이터 품질 |
| 검증 | observed_symptom, cause_hypothesis, test_result, executed_remedy, cleared, economic_verdict | 사후 지식 축적 |
| 분리 저장 | injected_truth, injection_time, oracle_remedy | 평가 전용; 온라인 점수·후보 생성에서 접근 금지 |

SEMI GEM300/E164/E148 및 ISO 23247 디지털 스레드, Maximo의 problem/cause/remedy 기록 방식이 설계 근거이며 정확한 필드 이름은 AMS 제안이다. https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards ; https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/74/87425.html ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=codes-navigating-failure-hierarchies

웨이퍼 q의 실제 단계 종료 및 다음 단계 진입 시각으로 이동/대기 지연을 구하고, 전후 공정 신호를 동일 제품 이력 안에서 정렬한다.

$$\tau_{q,i\to j}=t^{entry}_{q,j}-t^{exit}_{q,i}$$

τ의 단위는 시뮬레이션 시간 또는 tick이다. 실시간 벽시계 79초와 혼용하지 않는다. 공정 간 품질 변화에는 제품 이동 지연을, 동일 장비 및 공용 유틸리티의 변화에는 별도의 물리 응답 지연을 쓴다. 시간 일치 오차가 허용 가능한 전파 시각 차이보다 큰 경우 선후 판정을 보류한다. 단일 상수 지연 대신 상태별 지연 분포와 관측 구간을 저장한다.

### 4.2 Granger/TE/인과 발견: 상용 기능과 한계

MathWorks Econometrics Toolbox의 gctest 문서는 VAR 기반 block-wise Granger 검정, 별도 조건 변수, lag 설정을 제공한다. https://www.mathworks.com/help/econ/gctest.html . Granger(1969), Econometrica 37(3),424–438, https://doi.org/10.2307/1912791 ; Schreiber(2000), Physical Review Letters 85,461–464, https://doi.org/10.1103/PhysRevLett.85.461 은 기존 보고서에서 이미 다룬 원전이다.

$$G_{i\to j\mid C}=\log\frac{\mathrm{Var}(\epsilon_{j,\mathrm{restricted}})}{\mathrm{Var}(\epsilon_{j,\mathrm{full}})},\qquad TE_{i\to j\mid C}=I(Y_{j,t};Y_{i,t-1:t-l}\mid Y_{j,t-1:t-k},C_{past}).$$

G는 로그 예측 오차 분산비, TE는 로그 밑에 따라 nats/bits, C는 관련 교란·제어·운전 맥락이다. G·TE가 유의해도 개입 인과가 자동 확정되지는 않는다. 공정 흐름/피드백/공용 환경 간선은 우선 물리 지식으로 만들고, 통계 검정은 가능한 간선의 신뢰 근거를 추가하는 방식으로 쓴다. 짧은 사건에서 lag를 새로 학습하는 대신 오프라인 기준 데이터에서 학습한 모델을 온라인으로 평가한다. causRCA의 실제 장비 모델과 전문가 그래프가 이 평가 방식에 특히 적합하다. https://doi.org/10.5281/zenodo.15876410

[현장 유사] Dewei Liu, Chuan He, Xin Peng, Fan Lin, Chenxi Zhang, Shengfang Gong, Ziang Li, Jiayu Ou, Zheshun Wu(2021), MicroHECL, ICSE Software Engineering in Practice, pp.338–347, https://doi.org/10.1109/ICSE-SEIP52600.2021.00043 ; 저자 원문 https://netman.aiops.org/~peidan/ANM2023/11.CausalInference/ICSE-2021-MicroHECL.pdf . Alibaba 서비스 호출 그래프에서 전파 경로의 불필요한 분기를 줄이는 방식이다. 75개 문제/28개 하위 시스템 분석에서 상관 임계 0에서 0.7로 올릴 때 HR@3 0.67 유지, 분석 시간 75→46초(38.7% 감소)라고 보고했다. 0.7을 넘으면 정확도와 시간도 감소하는 경향이 관찰되었다. 생산 배치에서 600건 이상, top-3 적중 68%, 추천 평균 76초, 사람 확인 포함 수리 시작까지 약 5분(종래 통상 30분 이상)이라는 수치도 별도 보고했다. 제조업 실측치가 아니라 전파 그래프 분석의 운영 유사 사례이다. AMS에 상관 임계 0.7 또는 고정 top-3를 이식하지 말고 오프라인 누락률·시간 곡선을 측정한다.

## 5. 공개 벤치마크와 수치: 어떤 정답인지가 우선이다

| 자료 / 저자·연도·발표처 | 공개 범위 | 실제 root-cause 성능 및 활용 |
|---|---|---|
| TEP, Rieth·Amsel·Tran·Cook, 2017, Harvard Dataverse | 20종 고장 유형 및 정상, 시뮬레이션 run/샘플 번호와 공정 변수. https://doi.org/10.7910/DVN/6C3JR1 | 고장 유형 분류·발생시점 검출 가능. 설비 ID 단위 Hit@1/3/5 공통 규약: not found. 별도 고장→물리 원인 위치 매핑 필요 |
| SECOM, Michael McCann·Adrian Johnston, 2008, UCI | 1,567건, 591개 측정 특징, 합/불 라벨. https://archive.ics.uci.edu/dataset/179/secom ; https://doi.org/10.24432/C54305 | 실제 원인 장비/챔버 정답 매핑 및 장비 Hit@k: not found. 수율 분류나 센서 선별 시험만 가능 |
| Bosch Production Line Performance, Bosch/Kaggle, 2016 | 실제 제조라인 이진 실패 예측 대회, MCC 사용. https://www.kaggle.com/c/bosch-production-line-performance ; https://www.kaggle.com/competitions/bosch-production-line-performance/overview/getting-started-in-ai-studio | 이진 response 예측이며 실제 최초 고장 장비 top-k 정답 및 평가: not found |
| Hsu·Chen·Fan, WSC 2012, fab TCA | 위 61 lot 실데이터 및 두 변형 사례. https://www.informs-sim.org/wsc12papers/includes/files/inv222.pdf | 조합 3개 사례 결과는 공개; 원시 데이터 다운로드 및 표준 top-k: not found |
| Xiaorui Tong·Hossein D. Ardakani·David Siegel·Ellen Gamel·Jay Lee, International Journal of Prognostics and Health Management 8(1), DOI 연도 2017(플랫폼 게시일 2020-11-16) | 제품 품질 측정과 제조 기록, 같은 단계 내 peer 장비 비교를 실제 다단 제조 사례에 적용. https://doi.org/10.36001/ijphm.2017.v8i1.2534 ; https://papers.phmsociety.org/index.php/ijphm/article/view/2534 | 추가 센서 없이도 품질 및 이력 기반 진단을 제안. 공개 초록에서 동일 Hit@k 및 공개 원자료: not found |
| causRCA, C. W. Mehling·S. Pieper·T. Lüke, 2025, Fraunhofer IWU / Zenodo; Mehling·Pieper·Lüke·Döbelt·Ihlenfeldt, 2026, Procedia CIRP 139,114–120 | 실제 CNC 수직선반 정상 170개 기록, HIL 주입 고장 100개 기록, 전문가 그래프 92개 변수/알람. https://doi.org/10.5281/zenodo.15876410 ; https://doi.org/10.1016/j.procir.2025.09.010 ; https://github.com/causalgraph/causRCA | 실제 정상 운전과 모의 고장을 분리하고 원인 변수·진단 라벨과 그래프를 제공. 공개 초록에서 Hit@k 수치 not found(원문 전체 접근 실패). 12단계 반도체 라인은 아니지만 AMS 검증 구조 참고에 강한 자료 |
| MicroHECL, Liu et al., ICSE-SEIP 2021 | Alibaba 운영 사례 및 실험 결과. https://doi.org/10.1109/ICSE-SEIP52600.2021.00043 ; https://netman.aiops.org/~peidan/ANM2023/11.CausalInference/ICSE-2021-MicroHECL.pdf | 논문 표 V의 성능/신뢰성/트래픽 이상 HR@1 = 0.51/0.30/0.46, HR@3 = 0.65/0.56/0.55, HR@5 = 0.70/0.70/0.59. 위 운영 전체 HR@3 0.68과는 다른 표본/분류 기준. 제조업 성능 기대값이 아님 |
| RCAEval, Pham et al., WWW Companion 2025 | 공개 microservice RCA 벤치마크, AC@k 평가 방식. https://doi.org/10.1145/3701716.3715290 ; https://zenodo.org/records/14590730 | 기존 일반 보고서에서 조사한 자료. 후보 수·서비스/지표 단위를 맞춰 평가 코드만 참고 |
| Husnain Ali·Limin Wang·Zhixing Cao, 2026-11-12 online, Process Safety and Environmental Protection | TEP 및 2단 에스터화 공정에서 가상 복원·동적 전파 모델의 학술 검증. https://doi.org/10.1016/j.psep.2026.109888 | 초록의 TEP 원인 메커니즘 지정 사례 process-area localization 87.50%, 정상 예측 RMSE 기준 모델 대비 12.6%/13.8% 감소(TEP 내부 holdout/외부 정상 데이터). 설비 Hit@k, 양산 도입 또는 wall-clock 절감 수치 아님. 원문 전체 미확인으로 추가 수치 not found |

마지막 두 학술 자료는 업계 성능으로 인용하지 않고 실무에서 필요한 검증 규약을 보여주는 보조 근거로 제한했다. 동일한 실제 제조 12단계·원인 장비 단위·동일 시점 정보 제한·동일 시간 예산의 공개 top-k 벤치마크는 이번 조사에서 not found.

정확한 내부 평가 정의(제안): 사건 e에서 실제 원인 장비 집합 G_e, 순위 리스트 R_e의 상위 k개를 R_e[:k]라 한다. N은 동일 적격 규약을 적용한 사건 수이다.

$$Hit@k=\frac1N\sum_e {\bf 1}\{G_e\cap R_e[:k]\ne\varnothing\},\qquad Recall@k=\frac1N\sum_e \frac{|G_e\cap R_e[:k]|}{|G_e|}.$$

$$MRR=\frac1N\sum_e 1/r_e,\quad r_e=\min\{r:\ R_e[r]\in G_e\}.$$

미검색의 역순위는 0, 장비 원인 없는 환경/사람 사건은 별도 family에서 평가한다. 다중 원인 사건의 '하나 맞음'과 '모두 맞음'도 분리한다. 후보 수 평균·상위 분위수·누락률을 함께 공개한다. 장비 후보 100개로 Hit@100을 올리는 것은 개선이 아니다. 근거: 위 microservice 벤치마크 및 내부 프로젝트의 비고정 후보 생성 원칙.

## 6. (c) 여러 랭커를 조합하는 현장형 방법: 점수부터 합치지 말고 증거를 통합

실무 적용 논리는 Hong et al.의 하위 시스템별 증거 결합, Soitec의 응답형별 통계 방법, NXP의 다중 모델 비교와 전문가 확인, Moyne & Iskandar의 SME 결합 사례에 기반한다. https://doi.org/10.1109/TSM.2011.2175394 ; https://community.jmp.com/t5/Abstracts/Production-Line-Control-in-Semiconductor-High-Volume/ev-p/758153 ; https://community.jmp.com/kvoqx44227/attachments/kvoqx44227/discovery-eu-2022-content/25/1/JMPDisc2022_PosterRef-EU-PO-960_C-BERGES.pdf ; https://doi.org/10.3390/pr5030039

| 랭커(제안) | 입력 | 담당하는 증거 | 대표 실패 상황 |
|---|---|---|---|
| R0 현재 AMS | 현재 센서 순위·fishbone | 비교 기준, 관측 이상 | 하류의 큰 반응 |
| R1 조건부 잔차/SoV | 상류 제품 상태, 공정 맥락 | 국소 새 교란 | 상류 센서 결측, 모델 오차 |
| R2 장비 블록 RBC | PCA 모델과 귀속 센서 | 이상 지수 설명 | 상관·센서 수 편향 |
| R3 TCA | 제품 계보·양품/불량·장비 이력 | 공통 장비 노출 | 장비 대체군 부재, 제품 혼입 |
| R4 시각·경로 일치 | onset 구간·지연·의존 그래프 | 원인 가능 경로 | 시간동기 오류·공통 원인 |
| R5 정비/실패모드 증거 | 과거 검사·정비 결과, 승인 상태 | 원인 가설, 현 상태 | 미기록 또는 과거 편향 |

초기에는 순위 기반 결합을 사용한다. 원전은 기존 보고서에 이미 있는 Cormack, Clarke & Büttcher, 2009, ACM SIGIR, https://doi.org/10.1145/1571941.1572114 이다.

$$S_i=\sum_{m\in A_i}w_m/(\kappa+r_m(i))$$

A_i는 후보 i에 대해 유효한 랭커 집합, r_m은 1부터 시작하는 순위, w_m은 가중치, κ는 완화 상수다. [제안] 랭커가 적용 불가(예: peer 없음)인 경우와 해당 후보를 평가했으나 낮은 순위인 경우를 구분한다. RRF의 원 논문 파라미터를 우리 라인 최적값으로 선언하지 않는다. 가중치 동등 또는 소수의 사전 고정 정책을 비교하고, 가중치 최적화는 훈련 사건에서만 수행한다. 동일 사건·동일 seed·동일 원인 주입을 공유하는 여러 창을 랜덤 분리하지 않는다. 분할의 근거는 Varma & Simon, 2006, BMC Bioinformatics 7:91, https://doi.org/10.1186/1471-2105-7-91 및 기존 보고서의 검증 제안이다.

학습 순위 모델을 도입한다면 단순한 pairwise 선형 모델부터 시험한다. 후보 i,j에 대한 증거 벡터 z_i,z_j, 참 순서 t_ij∈{-1,+1}, 계수 β를 사용한다.

$$\min_\beta\ \sum_{(e,i,j)}\log(1+\exp[-t_{ij}\beta^T(z_i-z_j)])+\lambda\|\beta\|_2^2.$$

이는 실무용 소형 비교 모델을 위한 [제안] 산식으로 특정 현장 인증 알고리즘은 아니다. 62개 시점에서 만들어진 수천 개 후보 쌍을 독립 사건 수로 세지 않는다. 가중치/λ/후보 중단 규칙은 내부 교차검증, 최종 판정은 외부 그룹 holdout에서 한다. 적은 표본에서 복잡한 학습 순위 모델이 더 낫다는 반도체 현장 독립 검증 수치: not found.

후보 수 자체는 고정하지 않는다. 점수 분리도, 진단 증거 가용성, 누락 위험과 저비용 평가 비용을 기준으로 후보를 확장한다. 보정 확률이 검증되지 않으면 점수를 확률이라고 표시하지 않는다. 확률 보정 후에만 후보 집합의 확률합 기준을 사용한다. 반면 Hit@1/3/5는 비교를 위한 평가 지표로만 고정한다. 이는 내부 운영자의 'top 5 station 하드코딩 금지'와 양립한다.

## 7. (d) 후보 평가: 상용 시뮬레이션 도구는 무엇을 실제로 구현하는가

| 제품/공식 자료 | 확인된 기능 | 우리 적용 및 한계 |
|---|---|---|
| Siemens Tecnomatix Plant Simulation / ASML 고객 사례 | 제약(선후 관계·시간·동시 작업 불가)을 반영한 GA 최적화 및 Experiment Manager로 대안 시나리오 비교 | 제약 우선 및 공통 시나리오 비교 방식 참고. 장비 고장 조치 120초 내 계산이나 절감 수치 not found. https://resources.sw.siemens.com/hr-HR/case-study-asml/ |
| Siemens 교육 과정 | Profiler, 순차 샘플링, 분산 실행, 분산 감소, 신뢰구간, 실험관리 등 | 실제 제품의 기능 교육 범위. https://training.plm.automation.siemens.com/ilt/iltdescription.cfm?pID=TR46300_______TEC__14.0___B1019 |
| AnyLogic Cloud / Gregory Monakhov, 2023-11-23 제품 글 | 후보 파라미터 배치, 이미 평가된 조건의 결과 캐시, 반복 시뮬레이션을 이용한 최적화. 분산 실행의 경로 재현성 보장 불가 경고 | 캐시 키와 seed 고정, 결과 재사용, worker pool. 동일 사건 고장 조치 절감률 not found. https://www.anylogic.com/blog/anylogic-cloud-2-4-0-optimization-experiment-at-scale/ ; https://www.anylogic.com/features/online-simulation/ |
| Simio, Jeff Smith, 2024-11-13 벤더 세미나 / 교재 6판 9장 | OptQuest 탐색, subset selection, Kim–Nelson 순차 ranking-and-selection. 신뢰수준, indifference zone, replication limit 설정 | 구별 불가능한 후보를 함께 남기는 UI/판정. https://www.simio.com/events/how-to-find-the-best-model-configuration-using-simios-optimization-and-statistical-analysis-tools/ ; https://textbook.simio.com/SASMAA6/ch-advanced-modeling.html |
| MathWorks surrogateopt / R2026b | 고비용 목적함수, 유한 bounds, 정수·비선형 제약, 평가 횟수·시간 제한·최적화 checkpoint/병렬 옵션 | 후보 탐색과 정밀 평가 분리. 최적화 checkpoint와 공장 상태 snapshot은 별개. https://www.mathworks.com/help/gads/surrogateopt.html ; https://www.mathworks.com/help/gads/surrogate-optimization-options.html |
| MathWorks Simulink Fast Restart, parsim | 동일 구조 모델의 재컴파일 제거, tunable 값 및 초기상태 변경, worker별 재사용 | 시뮬레이터 초기화/컴파일 시간이 큰 경우 유용. 전체 계산 시간이 줄어든다고 단정 불가. https://www.mathworks.com/help/simulink/ug/how-fast-restart-improves-iterative-simulations.html ; https://www.mathworks.com/help/simulink/ug/write-matlab-scripts-to-run-fast-restart-simulations.html |
| Ansys optiSLang MOP/외부 메타모델 솔버 | 적은 수 정밀 시뮬레이션으로 대리 모델 구축, Coefficient of Prognosis(CoP) 기반 모델 선택 및 standalone 평가 | 검증된 범위 안에서 레버 효과 모델로 활용. 정상 예측 정확도만으로 조치 예측 신뢰를 보장하지 않음. https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/opti_api/opti_api_external_metamodel.html |
| Optuna SuccessiveHalvingPruner | 중간 리소스/값에 따라 상위 1/η 비율 승급 | 중간 성능이 의미 있고 실행 자원을 나눌 수 있을 때만. https://optuna.readthedocs.io/en/stable/reference/generated/optuna.pruners.SuccessiveHalvingPruner.html |
| Ray Tune ASHA / TuneConfig | 비동기 조기 종료, 동시 trial 수·전체 time budget 설정 | scheduler 인터페이스 참고. 중단 가능한 AMS 작업이어야 함. https://docs.ray.io/en/latest/tune/api/schedulers.html ; https://docs.ray.io/en/latest/tune/api/doc/ray.tune.TuneConfig.html |

### 7.1 공개 절감 수치와 범위

| 출처 | 보고된 절감/비교 | 적용 해석 |
|---|---|---|
| MathWorks, 2018-09-25, Surrogate Optimization for Expensive Computations, 기술 블로그 | 6코어 환경 병렬 surrogateopt 예제 약 20.13초, 벤더 설명상 직렬 대비 거의 6배 빠름 | 예제 함수의 하드웨어 병렬화 사례이지 반도체 고장 시뮬레이터의 성능이 아님. https://blogs.mathworks.com/loren/2018/09/25/surrogate-optimization-for-expensive-computations/ |
| Simio 교재 6판 9.1.2 | 초기 10반복 결과의 평균 순위를 확정하지 않고 KN 추가 실행. 반복 상한 100에서 3개 시나리오가 후보로 남음 | 단일 최적 후보를 강제하지 않는 실무 설계. 이 예제의 정확한 wall-clock 절감률 not found. https://textbook.simio.com/SASMAA6/ch-advanced-modeling.html |
| Zhu·Pedrielli·Lee, 2019, IISE Transactions 51(3),219–231, TD-OCBA | job-shop 및 반도체 원격 진단 응용에서 time dilation과 OCBA 결합을 비교했다는 초록 | 한 실행 내 자원 배분을 다룬 제조 특화 참고. 원문 전체 접근 제한으로 절감 수치 not found. https://doi.org/10.1080/24725854.2018.1488305 |
| Li et al., 2018, JMLR 18(185), Hyperband | 기존 일반 보고서가 인용한 ML 실험 약 6~70배 속도 개선 사례 | 실제 공장 조치 시뮬레이터가 아닌 학습 리소스 비교. https://jmlr.org/papers/v18/16-558.html |
| Chen·Lin·Yücesan·Chick, 2000, Discrete Event Dynamic Systems 10,251–270, OCBA | 기존 일반 보고서가 인용한 10-design 예제 PCS 99%에서 약 75% simulation cost 감소 | 독립 복제 예산상의 특정 결과, 실제 공장 실시간 wall-clock 보장 아님. https://doi.org/10.1023/A:1008349927281 ; https://citeseerx.ist.psu.edu/document?doi=89d5670c7fc763402f65cb6f8aac77486785cccd&repid=rep1&type=pdf |

공장 운영에서 79초짜리 단일 조치 평가가 정확히 몇 초로 줄어드는지, 같은 판에서 전수 정확평가 대비 얼마나 성능이 보존되는지: not found. 외부 절감 수치를 계획서의 성능 약속으로 사용하지 않는다.

### 7.2 120초 산술과 실제 실행 방법

[제안, 내부 79초 잠정 계측에 따른 산술] T=120 s는 wall-clock, C=79 s는 보고된 1회 평가 시간이다. 비용 항목을 분리한다.

$$T=T_{input}+T_{rank}+T_{feas}+T_{cheap}+T_{snapshot}+
T_{run}+T_{result}+T_{reserve}.$$

오버헤드 h를 제외한 직렬 정밀 평가 수는 floor((120−h)/79)이다. 2회 정확평가에는 각 60초 이하(오버헤드 0) 또는 h=20초라는 설계 예시에서 각 50초 이하가 필요하다. 3회는 각각 40초 또는 약 33.33초 이하. h=20초는 현장 측정값이 아니라 엔지니어링 예산 예시다.

| 실행 구조(가정) | 120초 내 완료 가능성 | 검증 포인트 |
|---|---|---|
| 정밀 직렬 79초×2 | 158초로 불가능 | 오버헤드 0이어도 불가 |
| 저비용 후보 탐색 후 정밀 1회 | 나머지 41초 이내 탐색·저장·결과 작업이면 가능 | 정확평가는 1개라는 사실 표시 |
| 2 worker 정밀 병렬 | 독립 상태에서 두 실행이 각 79초이고 준비·수거가 41초 이내라면 가능 | RAM/CPU 경합, 결과 차이·타임아웃 측정; 실제 시간 not found |
| 3 worker 정밀 병렬 | 3개 동시 실행도 조건 충족 시 가능 | 237 worker-seconds 이상의 실행 비용 가정, wall-clock은 별개 |
| 1 worker 재사용/단축 | h=20초일 때 2회 각각 ≤50초면 가능 | 정확한 상태 복원, 초기화/실행/집계 분해 |
| 1 worker low-fidelity + full | 후보 몇 개를 비교할 수 있는지는 저비용 실행시간과 후보 수에 의존 | full 정답 후보 보존율, delayed effect 누락 |

[제안] 우선 79초를 준비, 모델 생성, 과거 재생, 미래 실행, 센서/렌더링, 경제 집계, 직렬화로 계측한다. UI 시각화·파일 저장이 후보 판단에 불필요한 경우 실행과 분리한다. 가능한 경우 동일 시점 상태를 복제하여 worker마다 같은 초기 상태와 독립 출력 버퍼를 사용한다. RNG는 시드뿐 아니라 스트림/상태 및 미래 난수 소비 순서의 대응을 기록한다. 공통 엔진 첨부 02-COMMON-ENGINE-BRIEF.md의 30초→복원→60초 동일 이력 예시는 다른 공장 전체 workload에서의 가속을 입증하지 않는다. 실제 공장 snapshot에는 WIP, 대기 이벤트 큐, 고장·정비 상태, 센서 적분 상태, 작업자·운송 상태와 경제 장부가 필요하다. 캐시는 모델 버전/입력 상태 hash/레버/seed/실행 horizon/fidelity로 키를 만든다. 근거: MathWorks Fast Restart와 AnyLogic Cloud 캐시 문서(위 URL). 동일 상태 복원 및 워커 성능은 내부에서 새로 계측한다.

### 7.3 저비용 평가: 무엇을 학습하고 무엇은 규칙으로 처리하는가

[제안] 먼저 레버 가능성 검사는 정확한 룰/제약으로 수행한다. 이미 승인된 같은 정비, 현재 불가능한 레시피 변경, 재료나 부품이 없는 조치, 안전·품질 한계를 위반하는 변경은 평가 대상에서 제외하고 이유를 남긴다. 원인 순위에서는 제외하지 않는다. 레버가 없음은 진단 실패가 아니다.

다음 세 fidelity를 구성한다.

| 층 | 내용 | 산출물 |
|---|---|---|
| L0 규칙·조회 | CMMS/정비 상태, 안전 제약, FMEA 매핑, 과거 동일 상태 조치 사례 | 실행 가능 여부 및 이유 |
| L1 대리모델 | 잔차, 제품 흐름, 정상 기준, fault signature, 상태, 레버 유형/크기, 실제 쌍평가 로그 | 물리 제거 가능성, Δ비용, 불확실성, 예상 계산시간 |
| L2 정밀 what-if | 동일 상태 snapshot에서 기준/조치 branch | 물리 결과, 경제 장부 차, 품질·안전, 판정 증거 |

L1은 정답 고장 라벨을 입력으로 받지 않고 결과 라벨 또는 평가 전용 검증에만 사용한다. 모델 범위 밖이면 unvalidated 표시 및 full/인간 검토 후보로 남긴다. 필요하면 별도의 L1.5 짧은 horizon 또는 축약 모델을 검증한 후 추가한다. Ansys metamodel, MathWorks surrogateopt, IEC FMEA/RCM의 사용 범위가 설계 근거다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/opti_api/opti_api_external_metamodel.html ; https://www.mathworks.com/help/gads/surrogateopt.html ; https://webstore.iec.ch/en/publication/26359 ; https://webstore.iec.ch/en/publication/1296

레버 a, 관측 상태 x, paired seed s, 비용 장부 L(동일 단위)로 정의한다.

$$D_{a,s}=L_{0,s}-L_{a,s},\quad \widehat D_a(x)=\widehat E[D_{a,s}\mid x,a],\quad \widehat q_a(x)=\widehat P(\mathrm{physical\ clear}\mid x,a).$$

비용은 정비/에너지/정지 및 불량 비용을 실제 장부에 이미 넣었으면 중복 차감하지 않는다. 대리모델 성능은 다음과 같이 평가한다.

$$RMSE=\sqrt{\frac1n\sum_{j=1}^n(D_j-\widehat D_j)^2},\quad
Retention@B=\frac{\#\{\text{정밀 기준 최선/허용 후보가 L1 통과}\}}{\#\{\text{정밀 기준 허용 후보가 존재하는 사건}\}}.$$

B는 사전 등록된 평가 예산/통과 규약. RMSE는 비용 단위이고 retention은 무차원이다. 단지 정상 시계열을 잘 예측한다고 레버 효과를 잘 예측한다고 인정하지 않는다. 물리 제거 확률의 보정과 경제 오차, 최선 또는 허용 후보 보존율, OOD 사건 누락률을 별도 기록한다.

### 7.4 Successive Halving, racing, OCBA를 도입할 조건

Optuna 공식 문서에서 reduction factor η와 최소 리소스를 지정하고 순위가 낮은 trial을 pruning한다. Ray Tune은 비동기 ASHA를 제공한다. https://optuna.readthedocs.io/en/stable/reference/generated/optuna.pruners.SuccessiveHalvingPruner.html ; https://docs.ray.io/en/latest/tune/api/schedulers.html

$$r_\ell=r_0\eta^\ell,\quad n_{\ell+1}\approx n_\ell/\eta.$$

r은 horizon/seed 수/해상도 등 실제 나눌 수 있는 리소스이다. 단일 정밀 호출이 나눌 수 없으면 조기 종료도 racing도 이 호출 두 개를 120초 안에 만드는 방법이 아니다. 중간 결과가 최종 경제 평가와 충분히 일치하는지 먼저 시험한다. 정비의 효과가 늦게 나타나는 경우 짧은 horizon이 오히려 정답을 탈락시킬 수 있으므로 물리 반응·비용 회수 지연을 반영한 공통 관측 종료점을 둔다. 점수가 비슷하면 중단하기보다 후보를 보류한다.

Simio의 KN add-in에서 적용하는 원전은 Seong-Hee Kim & Barry L. Nelson, 2001, ACM Transactions on Modeling and Computer Simulation, "A Fully Sequential Procedure for Indifference-Zone Selection in Simulation", https://doi.org/10.1145/502109.502111 . 공식 교재는 반복 수를 순차 증가시키고, 중요한 차이(indifference zone)와 신뢰수준, 반복 상한으로 선택하며 상한에서 여러 후보를 남길 수 있다고 설명한다. https://textbook.simio.com/SASMAA6/ch-advanced-modeling.html

고전 OCBA(Chen et al., 2000, 위 DOI)는 평균차가 작거나 분산이 큰 후보에 복제 예산을 배분한다. 독립 정규 근사 및 동일 복제 비용의 기본식(최대화 기준)은

$$\frac{N_i}{N_j}\simeq\frac{(\sigma_i/|\mu_b-\mu_i|)^2}{(\sigma_j/|\mu_b-\mu_j|)^2},\quad
N_b=\sigma_b\sqrt{\sum_{i\ne b}N_i^2/\sigma_i^2}.$$

여기서 b는 추정 최선, N은 평가 반복 수, σ는 단일 반복 결과 표준편차(목적값 단위), μ는 기대 목적값이다. 후보가 하나뿐이거나 분산 추정이 없거나 평균차 0인 경우 그대로 적용하지 않는다. AMS의 paired seed 때문에 결과가 상관될 수 있어 독립 OCBA 공식을 보장식으로 사용하지 않는다. 차이 분산을 직접 계측하고 KN/paired 비교와 검증한다. 비용이 이질적인 fidelity는 초 단위 예산을 따로 관리한다. 근거: https://doi.org/10.1023/A:1008349927281 ; https://textbook.simio.com/SASMAA6/ch-advanced-modeling.html ; https://doi.org/10.1080/24725854.2018.1488305

## 8. (e) 순차 진단·시험·수리를 섞는 실제 업무 흐름

IEC 62740은 이미 발생한 사건의 RCA, IEC 60812는 실패 모드와 영향 및 조치 선정, IEC 60300-3-11은 신뢰성 중심 정비 정책을 다룬다. IBM Maximo의 공식 업무 문서에는 failure class 아래 problem/cause/remedy 계층을 두며 calibration work order에서 품질 영향, 즉시조치, 발생시각, 원인과 조치 등을 기록하는 기능이 설명되어 있다. https://webstore.iec.ch/en/publication/21810 ; https://webstore.iec.ch/en/publication/26359 ; https://webstore.iec.ch/en/publication/1296 ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=codes-navigating-failure-hierarchies ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=orders-entering-failure-reporting-data

[제안] AMS fishbone을 원인 가설의 분류 수단으로 두고, 아래 구조를 유지한다.

- symptom: 어느 제품/센서/설비에서 무엇이 관측되었나.
- hypotheses: 원인 후보와 각 근거·반증.
- tests: 상태 조회, 독립 계측/비교, 센서 교정 확인, 이력 검사, 가상 시험.
- remedies: 수리, 교체, 레시피 조정, 격리, 대기 등 승인 가능한 조치.
- validation: 물리 개선 및 경제·품질·안전 확인; 다음 사건의 학습에 필요한 관찰 결과.

순차 진단의 비용 기준은 기존 보고서에서 확인한 Heckerman, Breese & Rommelse, 1995, Communications of the ACM 38(3),49–57, https://doi.org/10.1145/203330.203341 ; Breese & Heckerman, 1996, UAI, https://www.microsoft.com/en-us/research/wp-content/uploads/1996/03/Decision-Theoretic-Troubleshooting-A-Framework-for-Repair-and-Experiment.pdf 에 근거한다. 여기서는 현장의 test/remedy/hold 단위를 가진 간단한 결정 계약을 제안한다.

가설 f의 사전/현재 확률 p(f|I), 허용 조치 a의 손실 L(a,f), 추가 검사 t의 가능한 결과 o, 검사 비용 c_t(같은 경제 단위)를 둔다.

$$R(I)=\min_{a\in A(I)}\sum_f p(f\mid I)L(a,f)$$

$$EVSI(t\mid I)=R(I)-\sum_o p(o\mid I,t)R(I,o),\quad NetVOI=EVSI-c_t.$$

검사 비용에는 필요한 시간으로 인한 손실도 포함할 수 있지만 손실 장부와 중복 계산하면 안 된다. 안전·품질 제약을 통과한 검사만 선택하며 NetVOI가 양수이고 남은 wall-clock 안에 실행될 때 우선 시험한다. 실제 검사/수리의 경제비용과 시간은 내부 장부에서 계측한다. 확률이 미보정이면 구간/시나리오 기반으로 비교하고 정확한 VOI 값인 것처럼 표시하지 않는다.

설명용 단순 사례: 정답 장비를 정비했을 때 비용 절감 B, 무관 장비 정비 비용 C_w, 정비 비용 C_r(공통), 추정 원인 확률 p라고 가정하면 조치의 순기대편익은

$$U=pB-(1-p)C_w-C_r.$$

U>0의 조건은 p>(C_w+C_r)/(B+C_w) (B+C_w>0일 때)이다. B,C는 동일 단위이며 실제 예측치가 아니라 구조 설명용 변수다. 여러 고장, 불확실한 수리 효과, 실패 시 추가 피해는 일반 손실식으로 모델링한다. 안전이나 공정 품질 금지 조항은 기대값으로 상쇄하지 않는다.

정답 장비 직접 정비 5/5를 실제 팹에서 위험 없이 시도해도 된다는 의미로 해석하면 안 된다. 시뮬레이터 안의 분기 시험과 현실 장비의 정비 승인/격리 절차를 분리한다. 실제 작업 허용 및 안전 요건은 현장별 문서에 따르며 이번 공개 자료로 대상 장비의 구체적 허용 절차는 not found.

[제안] 소모품 5건 중 승인 완료로 레버가 없던 4건은 중복 정비가 아니라 '승인됨/대기 중'으로 분류한다. 사람·사고·차량 단기 사건에는 대기 기준 branch를 두고 동일 종료시간의 물리적 효과를 차감한다. 자연 회복을 조치 성공으로 오인하지 않도록 wait 및 조치 branch를 같은 조건에서 비교한다. 위험한 사고나 품질 영향이 있는 lot를 현실에서 방치하라는 의미는 아니다. 관찰·격리·경보 등 현재 제품이 표현할 수 있는 조치 종류를 별도 검토한다. 근거: 프로젝트 01-FACTORY-SIM-BRIEF.md, IEC RCM 및 RCA 공개 범위.

## 9. TAKT/AMS에 적용할 실행 계획과 판정 계약

### 9.1 실제 코드 변경 순서(제안)

| 단계 | 변경 내용 | 검증 산출물 |
|---|---|---|
| P0 계측만 | 기존 AMS의 모든 후보 순위와 시각·근거 저장, 장비 귀속과 wafer/die/package 이력, wall-clock 분해 | 현재 기준판과 동작 동일, 사건 단위 재채점 |
| P1 오프라인 진단 | TCA/peer, 국소 잔차, 블록 RBC, 지연·경로 점수 계산. 동일 사건에서 R0 대비 단독 및 결합 성능 | Hit@1/3/5, adaptive recall, 후보 수, family별 비교, 근거 누락 |
| P2 레버 가능성 분리 | 장비·원인 후보는 보존하고 action feasibility만 별도 평가 | 기존 7/71 연결, 소모품 승인/자연 종료 사유 재현 |
| P3 오프라인 조치 진실표 | 기존 20건/60평가의 로그를 정리하고 새로운 독립 사건·상태에서 가능한 조치 및 대기 branch를 정밀 실행 | physical_clear, 경제 차, 제한조건, 전체/부분 horizon 값 |
| P4 L1 학습 | 단순 규칙/회귀/대리모델, 불확실성, 후보 보존율 및 실행시간 확인 | held-out recall, regret, 비용 오차 및 OOD |
| P5 실행 경로 | snapshot 재사용/2 worker 시험, 후보 스케줄러, 기한 종료 처리 | 직렬-병렬 결과 일치, wall-clock 분위수·최대, worker-seconds |
| P6 온라인 의사결정 | test/repair/wait 선택, 정밀 평가 결과가 없으면 미검증 표시, 사후 재평가 | 원인 적중+실제로 평가한 후보 수+물리/경제 동시 판정 |
| P7 채택 여부 | 같은 판/시드/이벤트의 현재 ON 버전과 비교 | 사전 등록한 paired 기준으로 판정, 새 모델을 자동 채택하지 않음 |

근거 연결: SEMI E133/GEM300/EDA, TCA 실증, causRCA 검증 구조, Simio 순차 선택, MathWorks/AnyLogic 실행 기능(각 앞 절 URL).

### 9.2 120초 실행 시간표의 예

현재 실측이 없는 부분을 설계 목표와 분리한다. 79초는 보고된 대표값이며 p95나 최악 상한이 아니다. 다음은 실험할 예산표이지 속도 달성 보고가 아니다.

| 경과 시각 | 작업 | 예산 예시 |
|---|---|---:|
| 0~10초 | 현재 AMS 출력 수집, 원인 후보와 증거 생성 | 10 s |
| 10~20초 | 가능 레버·대기 후보·L1 비교, snapshot 복제 및 worker 준비 | 10 s |
| 20~110초 | 병렬 L2 최대 두 worker 실험 또는 기존 1개 fallback | 90 s |
| 110~120초 | 결과 판정·증거 카드·타임아웃·저장 | 10 s |

이 예시에서 후보 생성/저비용 비교 20초, 결과 10초로 합계 오버헤드 30초다. 병렬 full 평가 wall time이 90초를 넘으면 결과 보장이 없다. 직렬 2개를 원하면 각각 ≤45초가 필요하다. 후보 개수는 분석 증거에서 결정하고 시간 여유로 실제 실행 수를 제한한다. 모든 후보가 낮은 증거 품질이면 조치 없음/추가 진단으로 반환한다. 스케줄러가 기한 직전 새 79초 작업을 시작하지 않도록 예상 실행 상한과 중단 조건을 둔다. 타임아웃된 후보를 성공/실패로 임의 대체하지 않는다. 근거: 내부 예산 산술, Ray Tune time_budget, MathWorks surrogateopt 및 parsim https://docs.ray.io/en/latest/tune/api/doc/ray.tune.TuneConfig.html ; https://www.mathworks.com/help/gads/surrogate-optimization-options.html ; https://www.mathworks.com/help/simulink/ug/write-matlab-scripts-to-run-fast-restart-simulations.html

### 9.3 최소 평가표와 성공 기준

| 지표(제안) | 정확한 정의/판정 방식 |
|---|---|
| 검색 적중 | 동일 사건의 Hit@1/3/5 및 adaptive pool hit, 실제 평균 후보 수; 기한 시점 이전 정보만 |
| 실제 평가 장비 적중 | 정답 장비를 대상으로 하는 적어도 하나의 후보가 L2에서 완료된 사건/적격 사건 |
| 검색→실행 손실 | pool에 정답이 있지만 완료된 L2에 없는 사건 수; 가능 레버 없음/스크리닝 탈락/시간초과 별도 |
| 조치 가능성 | 적어도 1개 허용 action이 있는 사건 수/전체 적격 사건 수 |
| 정밀 평가 수 | 완료 L2 후보 수 및 L1만 완료 수를 각각 기록; 동일 후보 seed 반복 수는 별도 |
| 실행 시간 | 이벤트 결정부터 결과 저장까지 p50/p95/p99/max, deadline miss/N, CPU worker-seconds/메모리 |
| 물리 개선 | 사전에 정의한 관측 window 안에서 실제 개선 판정 수; 자연 회복 baseline과 비교 |
| 경제 통과 | 기존 seed별 경제 조항을 그대로 적용한 통과 수. 새로운 완화안은 별도 변경 심사 |
| surrogate regret | L2 최선 허용 후보의 D와 선택 후보 D의 차. 허용 후보가 없는 경우 별도 코드 |
| 비용/안전 | 위험 제약 위반, 재정비/중복 조치, 품질 영향, 경제 장부 차이 |

정량 판정은 현재 켜진 AMS와 같은 사건을 비교하여 내린다. 내부의 16/92나 42/71 숫자는 동일 정의로 재현하기 전까지 새로운 Hit@k 결과와 직접 비교하지 않는다. 비교용으로 사건별 개선 지표 d_e=I_new(e)−I_old(e)를 계산하고 ΔHit=Σd_e/N 및 사건 그룹 단위 불확실성 구간을 보고한다. 더 많은 후보를 만들어 Hit가 높아져도 비용·시간이 악화되거나 실제 완료 평가의 정답 장비 적중이 개선되지 않으면 채택하지 않는다. 몇 퍼센트포인트 개선을 필수로 할지, 허용 regret/안전/latency margin의 값은 내부 판정 계약 필요 사항이며 업계 보편 수치 not found.

MathWorks Simulink Fault Analyzer 공식 문서에서 fault behavior/trigger를 별도 구성하고 시뮬레이션 결과의 신호 및 고장 활동을 기록하며 여러 시뮬레이션을 구성하는 절차를 확인했다. AMS도 관측 데이터·실제 조치 결과와 주입 정답의 접근 경로를 분리하는 실험 관리가 필요하다. https://www.mathworks.com/help/fault-analyzer/gs/fault-injection-fault-analyzer.html ; https://www.mathworks.com/products/simulink-fault-analyzer.html

## 10. 무엇이 확립되었고 무엇이 아직 미검증인가

| 구분 | 판정 |
|---|---|
| 확립(표준 공개 범위) | 장비/공정 데이터 수집·메타데이터·기판/작업 추적 및 FD/FC/R2R 인터페이스, RAM 지표, RCA/FMEA/RCM 업무 구분 |
| 현장 사례로 확인 | 장비 공통성 및 동종 장비 비교, 전문가 지식·물리 하위시스템의 조합, 레시피/제품별 특징과 모델 관리, 여러 시나리오 비교 |
| 벤더 기능 확인 | 대리모델, parallel experiments, fast restart, cache, 순차 반복, pruning 및 전체 시간 제한 |
| 논쟁·조건부 | 큰 센서 기여도를 최초 원인으로 해석, 수동 FTA와 ML 중 하나의 우월성, 통계 인과와 개입 인과의 동일시, 조합 고장에 단일 순위를 적용, 저정밀 결과의 정밀 성능 보존 |
| not found | 동일 반도체 전후공정 라인 공개 top-k 장비 적중·120초 정밀 조치 비교 벤치마크, 보편적 표준 목표치, fab별 모델 설정값·조치비용·안전 허용치, 동일 AMS workload의 실제 가속률, 유료 표준 미공개 조항 |
| 조사 한계 | 일부 원문 페이지가 403/429/캐시 오류로 열리지 않아 출판사 또는 기관 공개 초록에 한정했다. WSC TCA 및 NXP 포스터는 PDF 본문 텍스트/표를 읽었으나 스크린샷 요청은 캐시 오류로 실패했다. MicroHECL 원문과 표 V는 스크린샷도 확인했다. 모든 수치를 독립 재현한 것은 아니다. |

본 보고서는 표준 적합성 인증 또는 상용 솔루션 구매 결정이 아니다. 사용자 지시 없이 정한 것은 초기 비교 랭커 구조, 120초 예산 예시, 스키마 필드 및 검증 순서이다. 모두 제안이며 내부 승인/실험 전제다. ASTM, SAE, VDI 등에서 이 문제에 직접 대응하는 장비 top-k 및 정밀 조치 후보 수 규정은 이번 범위에서 not found이며, 직접 관련성이 높은 SEMI/ISO/IEC 및 AIAG·VDA 근거에 집중했다.

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 근거

| 우리 사례에서 바꾸는 것 | 근거 URL |
|---|---|
| 센서 이상 랭킹만으로 원인 장비 결정하지 않고 실제 제품 경로·모듈·시간·레시피를 진단 입력으로 편입 | https://www.semi.org/en/products-services/standards/information_and_control ; https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards ; https://doi.org/10.1109/ASMC.2002.1001604 |
| 최대 편차 장비 외에 상류 조건부 잔차, 장비 블록 RBC, 공통성 및 지연 경로 증거를 독립 후보로 추가 | https://doi.org/10.1115/1.1445155 ; https://doi.org/10.1016/j.automatica.2009.02.027 ; https://doi.org/10.1109/TSM.2011.2175394 |
| 단일 장비 순위가 놓치는 조합 및 교란 후보를 남기고 근거가 부족하면 모호함을 표시 | https://www.informs-sim.org/wsc12papers/includes/files/inv222.pdf ; https://webstore.iec.ch/en/publication/26359 |
| 여러 랭커의 고정 저복잡도 결합부터 시작, 별도 holdout에서 검증 | https://doi.org/10.1145/1571941.1572114 ; https://doi.org/10.1186/1471-2105-7-91 ; https://doi.org/10.3390/pr5030039 |
| 실제 정상+HIL 고장+전문가 그래프의 causRCA처럼 주입 정답과 분석 데이터 분리, Hit@k와 조치 결과를 별도 평가 | https://doi.org/10.5281/zenodo.15876410 ; https://doi.org/10.1016/j.procir.2025.09.010 ; https://doi.org/10.1109/ICSE-SEIP52600.2021.00043 |
| 정비 승인 여부, 조치 가능 여부, 원인, 증상과 remedy의 데이터 분리 | https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=codes-navigating-failure-hierarchies ; https://webstore.iec.ch/en/publication/1296 |
| 모든 가능 후보의 L0/L1 저비용 비교 후 L2 정밀 실행. 상태·모델·시드별 캐시와 병렬 worker부터 검증 | https://www.mathworks.com/help/gads/surrogateopt.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/opti_api/opti_api_external_metamodel.html ; https://www.anylogic.com/blog/anylogic-cloud-2-4-0-optimization-experiment-at-scale/ ; https://www.mathworks.com/help/simulink/ug/write-matlab-scripts-to-run-fast-restart-simulations.html |
| seed/horizon을 나눌 수 있을 때만 racing/OCBA 도입, 비슷한 후보를 남길 수 있는 판정 | https://textbook.simio.com/SASMAA6/ch-advanced-modeling.html ; https://doi.org/10.1080/24725854.2018.1488305 ; https://optuna.readthedocs.io/en/stable/reference/generated/optuna.pruners.SuccessiveHalvingPruner.html |
| 검사·수리·대기를 경쟁하는 행동으로 만들고 실제 경제·안전 검증 후 원인 확인 | https://webstore.iec.ch/en/publication/21810 ; https://webstore.iec.ch/en/publication/1296 ; https://doi.org/10.1145/203330.203341 |
