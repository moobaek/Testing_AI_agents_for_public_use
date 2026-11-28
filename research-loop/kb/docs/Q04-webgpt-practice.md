---
id: Q04-webgpt-practice
question_id: Q04
domain: logistics
source: webgpt-practice
title: 짝 비교를 몇 번 돌려야 하나 — 순차 중단 · 공통 난수 · 분산 줄이기
origin: 복귀 선택 실험(v1305) — 15짝으로는 총비용 +3.27% [−2.31, +8.82] 의 방향을 못 가림. 방향을 가리려면 50 – 70짝으로 추정
---
# Q04 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 물류의 짝지은 시뮬레이션 실험: 산업 실무에서 반복수와 종료를 어떻게 관리하는가

조사 기준일: 2026-11-29. 일반 웹 검색 및 공개 원문·제품 문서 확인. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md 를 먼저 읽었다. 이 보고서는 같은 통계 이론을 재서술하기보다 표준의 적용 범위, 상용 제품의 설정값과 보장 범위, 실제 자동차·물류 산업 공동 연구, 운영 가능한 실험 계약에 집중한다. 필요한 수식만 구현 인터페이스와 연결하기 위해 포함했다.

## 0. 결론: 반복 횟수는 실험 도구의 설정값이 아니라 판정 계약의 결과다

**권고: 현재 15쌍은 탐색·분산계측 자료로 봉인하고, 독립 신규 시드에서 판정 계약을 충족하는지 확인하는 순차 실험기를 도입한다.** 처음 구현은 사전 등록한 제한된 횟수의 관측과 오류예산 배분으로 하고, 이후 검증된 confidence sequence(CS)를 선택적으로 추가한다. 단일 정책의 평균 추정 정밀도와 두 정책의 차이에 대한 판정 정밀도는 구분한다. 실제 제품들도 반복수, 오차, 신뢰수준, 계산 상한을 별도로 설정한다(AnyLogic: https://anylogic.help/anylogic/experiments/parameter-variation.html ; Minitab: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/perform-the-analysis/enter-your-data/).

이번 시각에서 가장 중요한 추가 발견은 다음과 같다.

| 발견 | 근거의 종류 및 URL |
|---|---|
| 물류·생산 시뮬레이션에 직접 해당하는 VDI 3633 Blatt 3은 실험 준비와 평가를 연결한다. 개정 프로젝트도 목표 도출·실험 문서화·통계방법을 명시적으로 다룬다. | VDI, 1997 지침 및 개정 프로젝트: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung |
| 자동차 공급망의 서비스 판정에는 Odette/AIAG LK03가 유력하다. 납품 수량·시간·이전 기간의 미납/과납까지 고려하므로 현재 작지 정시율과 별개 지표가 필요하다. | Odette/AIAG, 2020, LK03 v2.01 §2.1, §2.4: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Simio는 KN을 실제 add-in으로 제공한다. Ford 참여 연구는 OCBA를 기존 5단계 실험 관행에 맞춰 변형했다. | 제품 실습서: https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html ; Ford 공동 연구: https://doi.org/10.36819/SW21.014 |
| 한국 물류센터에서도 Simio·MySQL 기반의 제약형 OCBA 사례가 있다. 비용·서비스를 분리하여 제약조건과 목적함수로 운영할 직접적인 선례다. | 한양대·CJ Logistics 공동 연구, 2024: https://doi.org/10.2507/IJSIMM23-2-666 ; https://www.ijsimm.com/Full_Papers/Fulltext2024/text23-2_666.pdf |
| 대규모 온라인 실험 플랫폼에서는 mSPRT와 CUPED를 실제 제품 기능으로 제공한다. 다만 독립 사용자 표본용 공식을 CRN 짝에 그대로 옮기면 틀린다. | Statsig: https://docs.statsig.com/experiments/advanced-setup/sequential-testing ; https://docs.statsig.com/experiments/statistical-methods/methodologies/cuped ; Microsoft ExP: https://www.microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction/ |

**증거의 구분:** 표준·협회 지침의 범위는 확인된 규범적 또는 권고적 사실, 벤더 매뉴얼은 기능 존재의 직접 근거, 벤더 실습 수치는 교육 사례, 기업 공동 논문은 특정 대상의 실험 결과, 벤더 성공 사례는 자기 보고이며 독립 검증된 보편적 효과가 아니다. 이하의 TAKT 수치는 사용자 제공 값 또는 그 값에 대한 계산·설계 제안이다. 실제 BMW/Škoda/Toyota/Hyundai 내부 실험계획서에 적용되는 짝 수, 오류율, 비열등성 마진은 공개 근거에서 **not found**. 따라서 15, 30, 100, 200쌍 중 어느 것도 업계 의무값으로 지정하지 않는다.

## 1. 표준·협회 지침: 무엇을 고정하고 무엇을 현장이 결정하는가

| 문서 / 발행기관 / 연도 | 확인된 적용 범위 | 이번 문제에 대한 판단 | URL |
|---|---|---|---|
| VDI 3633 Blatt 3, VDI, 1997-12, Simulation of systems in materials handling, logistics and production — Planning and evaluation of experiments | 물류·물류흐름·생산시스템 시뮬레이션의 실험 계획과 평가. 입력 데이터 품질도 중요하다고 설명 | 가장 직접 관련. 공개 초록에서 특정 반복수, KN/mSPRT 의무, 수식은 not found. 본문은 유료이므로 조항 내용을 추측하지 않음 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 |
| VDI 3633 Blatt 3 개정 프로젝트 | 프로젝트 목표로부터 필요한 결과를 도출하는 법, 높은 계산 능력 시대의 실험 수행·기록·평가, 적절한 통계방법을 다루도록 개정 계획 | 공식 페이지상 가능한 발행 2027-02. 조사일 기준 프로젝트이며 발행 완료된 새 지침으로 취급하지 않는다 | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung |
| ASTM E122-17(2022 재승인), ASTM E11.10 | lot/process 평균 또는 부적합 비율을 정해진 정밀도로 추정하기 위한 표본 크기. 단일 주 변동원에 대한 방법 | 목표 정밀도부터 정한다는 실무 근거. 짝차를 하나의 관측량으로 설계하는 참고이지 순차 실험 보장의 직접 표준은 아니다 | https://store.astm.org/e0122-17r22.html ; https://doi.org/10.1520/E0122-17R22 |
| ISO 16269-6:2014, ISO/TC 69 | 정해진 신뢰수준으로 모집단 일정 비율 이상을 포함하는 통계적 허용구간 | 평균 차이의 CI와 개별 시드의 위험을 구별. 허용구간은 평균의 CI가 아님 | https://www.iso.org/standard/57191.html |
| ISO 22400-2:2014, ISO/TC 184/SC 5; 2017 amendment | 제조운영 KPI의 공식·구성요소·시간적 특성·단위 등 | KPI 정의서 작성에 유용하나 자동차 운송 비용 최적화의 반복수를 지정하지 않음. 제조 KPI와 공급망 KPI를 구분 | https://www.iso.org/standard/54497.html |
| ISO/PRF 22400-2, 개정 프로젝트 | 새 판의 승인 단계. 공개 ISO 페이지상 2026-11-24 단계 50.00 | 발행된 판으로 혼동하지 않음 | https://www.iso.org/standard/87563.html |
| AIAG/Odette Global MMOG/LE v6 | 자동차 공급망 관리 역량 자체평가 및 개선 도구 | 실험 결과를 공급망 평가 지표와 연결. 표본수나 순차검정 규정이 공개 페이지에 없음 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette/AIAG LK03, v2.01, 2020-05 | 자동차 공급망 성과 지표 권고: 납품 정확도, ASN, 자재취급, 생산차질, 협조 등 | 고객·공급자 계약에 기반한 KPI 정의 및 운영. 비용 허용 증가율이나 반복수는 해당 문서에서 not found | https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

이 표의 표준 초록과 공개 지침 이상의 상세 요구사항은 미확인이다. IEC·SEMI·SAE·VDA에서 자동차 인바운드 DES의 CRN 짝 표본수 및 optional-stopping 경계를 직접 규정하는 공개 조항은 **not found**. 이는 해당 기관이 그러한 문서를 결코 발행하지 않았다는 단정이 아니다. ISO 22400이 언급하는 IEC 62264는 제조운영의 업무 단위와 연결되는 표준으로, 그것을 통계 중단 표준으로 오인하지 않는다(https://www.iso.org/standard/54497.html).

### 1.1 실제 납품 정확도와 현재 작지 정시율을 별도 보관해야 한다

Odette/AIAG LK03 §2.1.3~2.1.5 및 Appendix A(공개 PDF p.11 확인)는 계약에 정해진 납품 측정 지점과 일정의 시간구간을 사용한다. 품번별 측정기간에서 수량과 시간의 적합, 기간 시작 시 미납·과납 없음이라는 요건을 모두 충족해야 정확한 납품으로 판정한다. 주문·납품이 모두 없는 기간은 해당 품번 평가에서 제외한다. 이전 부족을 따라잡은 기간을 정확한 납품으로 간주하지 않는다. §2.4는 생산계획 변경, 미완성 제품, 자재 부족에 따른 생산정지를 구분한다. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

이를 구현하기 위한 표현(보고서의 재구성):

$$A_{p,t}=\mathbf 1\{\text{수량 적합, 시간 적합, 기초 미납/과납 없음}\},\quad DA=100\frac{\sum_{(p,t)\in E}A_{p,t}}{|E|}.$$

$p$: 품번, $t$: 계약의 납품 시간창, $E$: 평가 대상 품번-기간 집합, $DA$: %. 예외 처리, VMI, 순서 납품 등은 계약 정의에 따른다. 위 식은 LK03의 기본 사례를 표현한 것이지 모든 공급 방식의 규격 공식이 아니다.

TAKT의 현행 작지 정시율은 다음과 같다(내부 정의).

$$S_{ai}=100\frac{\#\{j:0\le d_j\le H,\;j\text{가 }d_j\text{까지 완료}\}}{\#\{j:0\le d_j\le H\}}.$$

$a$: 정책 팔, $i$: 독립 시드, $d_j$: 작지 납기 틱, $H$: 종료 틱. 작지의 완료가 전량 완료라면 내부 OTIF의 의미를 유지할 수 있으나, 고객 납품 수량·시간창을 평가하는 DA와 동일하다고 표시하지 않는다. 분모 0인 시드의 처리도 미리 정의한다. 8.6일 종료 시 미납인 작지는 분모에 남아 실패로 계산한다. 고객이 요구한 정시율과 생산계획 변경 비용·정지시간을 각각 계약에 연결하자는 것이 이 관점의 권고다. 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

### 1.2 평균 개선과 공급 보장은 다르다

ISO 16269-6에서 다루는 통계적 허용구간의 개념을 이용하면, 평균뿐 아니라 미래 시드의 비용/서비스 위험을 별도로 평가할 수 있다. 예를 들어 평균비용의 95% CI가 좁아졌다고 해서 개별 시드의 95%가 비용 상한을 지킨다는 뜻은 아니다. 표준의 적용범위: https://www.iso.org/standard/57191.html .

법규 위반과 새로운 막힌 작지 금지에 대해서도 표본에서 위반이 없었다는 사실과 구조적으로 위반이 불가능하다는 보장을 분리한다. 독립 시드에서 위반 발생 여부를 베르누이 변수로 두고 관찰된 위반이 0회라면, 고정 표본 단측 정확 상한은 $p_U=1-\alpha^{1/n}$ (왜냐하면 $P_p(X=0)=(1-p)^n$). 이는 수학적 계산이며 95%에서 15쌍이면 약 18.1%, 100쌍이면 약 2.95%이다. 모든 시드에서 법규 위반이 없어야 한다는 요구는 불변식·법규 제약 검증 및 실패 시드 기록으로 다루고, 통계적 빈도는 별도로 표시한다. 허용구간 개념의 근거: https://www.iso.org/standard/57191.html ; 표본수와 신뢰성 합격규칙의 산업적 사례: Kevin J. Wilson, Malcolm Farrow (2021), Technometrics 63(4), 523–535, https://asq.org/quality-resources/articles/assurance-for-sample-size-determination-in-reliability-demonstration-testing?id=9f45b0fd16ca4ca7b25472664a49f9c0 .

## 2. 상용 DES와 품질 통계 도구는 어떤 반복 설정을 실제로 제공하는가

| 제품 / 문서 | 실제 기능 | 주의점 및 TAKT로 옮길 부분 |
|---|---|---|
| AnyLogic, Parameter Variation, Optimization | 고정 반복과 가변 반복; min/max replications, confidence level, error percent. 목적함수 CI의 폭·비수렴·최대 반복에서 종료; 병렬 평가. 최적화에서 95% 통상, 90%/85%도 언급 | 한 시나리오 목적함수에 관한 정밀도 제어다. 짝차의 계약 충족이나 임의 중단시점 전체의 오류율을 보장한다는 명시적 공식은 not found. 평균이 0에 가까운 짝차에 상대오차를 그대로 적용하지 않는다. https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://www.anylogic.help/anylogic/experiments/optimization.html |
| AnyLogic Java API | setVariableReplicationsNumber(min,max,confidenceLevel,errorPercent), 고정 반복 API도 별도 제공; 80/90/95/98/99/99.9% 수준 | 실험기 설정 인터페이스의 좋은 선례. API를 쓴다고 엄밀한 anytime-valid 방법이 되는 것은 아니다. https://anylogic.help/api/com/anylogic/engine/ExperimentMultipleRuns.html |
| FlexSim Experimenter (19.2, 21.2, 22.0 문서) | 같은 반복 인덱스의 난수열을 여러 시나리오에 공유; 19.2 도움말의 예시는 5개 시나리오마다 30회. 22.0 Optimizer의 fixed, objective confidence met, best outside confidence; 반복 가능한 검색과 코어 제한 및 반복별 출력 저장 | 30은 예시이지 산업 표준이 아니다. 검색 시나리오 순서와 난수열의 재현성 기록, 차이의 분산을 계측하는 구조가 유용. 22.0 본문 재열람은 legacy 안내로 연결되어 검색 색인에 남아 있는 기능을 인용; 최신 버전 동일 기능은 확인하지 못함. https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html ; https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html |
| Simio, Select Best Scenario using KN, Subset Selection, OptQuest | 선택한 하나의 response에서 IZ·신뢰수준·반복 상한을 받아 순차적으로 생존 시나리오를 추가 평가. 예산이 다하면 미결 후보 집합이 남을 수 있다 | 후보 탈락은 정해진 알고리즘으로만 수행. 목적 지표를 하나만 받는 선택 기능에 OTIF·법규 제약을 숨겨서는 안 됨. https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html ; https://www.simio.com/events/how-to-find-the-best-model-configuration-using-simios-optimization-and-statistical-analysis-tools/ |
| Minitab, Power and Sample Size for Paired t | effect, pairs, power 중 두 개 입력, 짝차 SD 입력. 비중심 t로 계산. 일반적인 power 0.8/0.9와 실질적으로 중요한 최소 차이를 입력하라고 안내 | 품질 엔지니어의 계획 계산 방식 그대로 적용 가능. 반복 관측 보정은 별도. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/perform-the-analysis/enter-your-data/ |

AnyLogic/FlexSim의 문서에서 가변 반복 기능은 확인되나, 그 내부 신뢰구간이 time-uniform인지, 미리 지정하지 않은 반복 관측의 전체 제1종 오류를 정확히 제어하는지에 대한 공개 증명·테스트는 **not found**. 기능 설명으로 보장을 추측하지 않는 것이 핵심이다. 탐색용 optimizer와 채택 판정용 실험 분석기를 분리하는 것이 이 보고서의 설계 결정이다.

### 2.1 Minitab 방식으로 계산하는 짝 수: 실제 소요 시간까지

비용 원단위 $C_{ai}$, 외부에서 미리 고정한 기준비용 $B>0$를 두고 $D_i=(C_{1i}-C_{0i})/B$라 한다. 1%는 0.01 단위다. 기존 11% SD가 정확히 이 정의의 SD인지 원시 데이터로 재확인해야 한다. 현재는 근사 계획 가정이다. $s_D^2=\sum_i(D_i-\bar D)^2/(n-1)$, $\mathrm{SE}=s_D/\sqrt n$.

Minitab의 양측 검정 계산을 적용하면

$$\lambda=\frac{\delta\sqrt n}{\sigma_D},\quad \nu=n-1,$$
$$\pi(n,\delta)=F_{\nu,\lambda}(-t_{1-\alpha/2,\nu})+1-F_{\nu,\lambda}(t_{1-\alpha/2,\nu}).$$

$F_{\nu,\lambda}$: 비중심 t CDF, $\delta$: 검출할 평균차, $\alpha$: 오류율, $\pi$: power. 정규근사로는 $n\simeq [(z_{1-\alpha/2}+z_{1-\beta})s_D/\delta]^2$. 최소 정수 $n$을 탐색하는 공식은 제품 문서에 따른다: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/ .

계획 결과(사용자 입력 $s_D=0.11$, 양측 $\alpha=0.05$, 비중심 t 계산; 실험 효과나 OEM 기준이 아님):

| 최소 검출차(예시) | 80% power, 짝 | 90% power, 짝 | 80% 계획의 직렬 시간(두 팔 신규 실행) | 90% 계획의 직렬 시간 |
|---:|---:|---:|---:|---:|
| 5% | 40 | 53 | 1.20 h | 1.59 h |
| 3% | 108 | 144 | 3.24 h | 4.32 h |
| 2% | 240 | 320 | 7.20 h | 9.60 h |

한 팔 54초, 짝 108초, 직렬 시간 $108n/3600=0.03n$ 시간이라는 내부 가정으로 계산했다. 캐시가 완전히 유효하거나 팔 병렬 실행이 이상적으로 가능하면 벽시계 시간은 약 절반일 수 있으나 실제 CPU 시간과 스케줄러 오버헤드는 계측해야 한다. 정책·장부 버전이 바뀌면 기존 캐시는 무효다. 위 표는 독립 신규 확인 실험 전체를 계획하는 값이다. 이미 살펴본 15쌍을 자동 차감하여 검정하지 않는다.

평균차의 고정 표본 95% CI 반폭을 계획하는 경우 $t_{0.975,n-1}s_D/\sqrt n\le h$를 풀면(동일한 근사 SD):

| 목표 반폭 $h$ | 짝 수 | 직렬 시간 |
|---:|---:|---:|
| 5% | 22 | 0.66 h |
| 3% | 55 | 1.65 h |
| 2% | 119 | 3.57 h |
| 1% | 468 | 14.04 h |

이 표는 검정력 표와 목적이 다르며 매 관측 때 같은 95% CI로 폭을 확인해 자동 종료해도 된다는 뜻이 아니다. 정밀도 기반 표본설계의 산업 근거: ASTM https://store.astm.org/e0122-17r22.html ; Minitab의 목적과 공식: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/interpret-the-results/all-statistics-and-graphs/ .

15쌍의 SD는 정규 가정하에 $\sigma_D\in[s_D\sqrt{14/\chi^2_{0.975,14}},s_D\sqrt{14/\chi^2_{0.025,14}}]\simeq[0.0805,0.1735]$라는 95% 구간을 가진다(제공 수치에서 계산). 상단 SD로 대략 2.49배의 표본이 필요할 가능성도 있는 만큼 pilot 수치에 대한 민감도 분석을 함께 내보낸다. Minitab 역시 pilot, 과거 실험, 전문가 정보로 계획 SD를 입력하도록 안내한다: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/supporting-topics/what-value-do-i-use-for-standard-deviation/ .

### 2.2 비열등성 검정으로 전환하면 필요한 것은 0과의 차이가 아니라 마진까지의 거리다

비용 증가 허용 한계를 $m_C$, 계획 효과를 $\theta_C^*$라 하고 $g=m_C-\theta_C^*>0$로 둔다. 비용이 낮을수록 좋으므로 귀무가설 $H_0:\theta_C\ge m_C$와 대립가설 $H_1:\theta_C<m_C$. 단측 95% 상한 $U_C=\bar D+t_{0.95,n-1}s_D/\sqrt n$가 $m_C$보다 낮아야 합격이다. 정규 근사 계획은 $n\simeq [(z_{1-\alpha}+z_{1-\beta})s_D/g]^2$. 비중심 t의 단측 공식은 Minitab 문서 https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/ 참조. 품질 실무에서 동등성 마진을 입력하고 마진에 가까워질수록 검정력이 감소하는 제품 예시는 https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/equivalence-tests/power-and-sample-size-for-equivalence-test-with-paired-data/before-you-start/example/ . 동등성(양쪽 한계)과 비열등성(한쪽 한계)은 다른 목표다.

| 마진까지의 거리 $g$ (예시) | 단측 5%, power 80%의 짝 수 | 두 팔 직렬 시간 |
|---:|---:|---:|
| 5%p | 32 | 0.96 h |
| 3%p | 85 | 2.55 h |
| 2%p | 189 | 5.67 h |
| 1%p | 750 | 22.50 h |

위는 비중심 t 계산으로 한 지표의 고정 표본 계획이다. 순차관측·다중 보고·서비스 지표의 표본수는 별도다. 예컨대 어떤 부서가 5% 비용 증가를 허용한다고 가정하고 참 증가가 3%이면 $g=2$%p이다. 5%가 실제 계약상 한계라는 근거는 **not found**. 3.3% 추정치를 보고 마진을 사후 선택하면 확인 실험의 독립성이 중요하다. 현재 서비스의 짝차 SD와 비용·서비스 공동 분포의 원시값은 제공되지 않아 공동 power와 최적 짝 수는 **not found**.

비용 상한이 모집단 평균비용 비율에 대한 것이라면 고정 $B$를 억지로 쓰지 않아도 된다. $E[C_0]>0$일 때 $E[C_1]/E[C_0]-1\le m_C$와 $E[C_1-(1+m_C)C_0]\le0$는 동치다(대수적 변환). 후자의 짝차를 직접 검정할 수 있다. 이때 분산은 기존 $s_D$와 달라지므로 파일럿에서 다시 계산한다. 상대효과를 보고할 때 평균비용 비율과 시드별 상대차의 평균을 섞지 않는다. 기존 일반 조사 및 비율 추정 참고: https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm .

## 3. 순차검정의 산업 구현: 검사 빈도를 높이는 것과 오류예산을 높이는 것은 다르다

### 3.1 SAS/STAT의 그룹 순차 설계

SAS/STAT 14.1 사용자 가이드의 PROC SEQDESIGN에는 Pocock, O’Brien–Fleming, Haybittle–Peto, 다양한 중단 조건, error spending, nonbinding futility의 예제가 있다. 통계설계를 도구로 생성하고 관측 단계에서 적용한다. 출처: SAS Institute, 사용자 가이드, https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_seqdesign_examples.htm .

표준적 정보시간 $t_k=I_k/I_{\max}$, 누적 오류지출 $A(t)$를 두면 $\Pr_{H_0}(\text{어느 look까지 기각})\le A(t_k)$, $A(1)=\alpha$. 단측 O’Brien–Fleming형 지출의 한 예는 $A(t)=1-\Phi(z_{1-\alpha}/\sqrt{t})$. 정규 점수의 공동분포에 맞춰 단계별 경계를 산출해야 하며 이 식의 지출량을 단순히 각 p-value 경계로 쓰지 않는다. 일반 이론의 원전은 Lan & DeMets (1983), Biometrika 70(3):659–663, https://doi.org/10.1093/biomet/70.3.659 (기존 일반 조사와 중복되지만 SAS 기능 해석상 필요).

**첫 구현에 대한 제안:** 검증이 용이한 보수적 대안으로 사전 등록한 $K$개의 관측시점에서 $\sum_{k=1}^K\alpha_k\le\alpha$인 Bonferroni 오류예산을 배분한다. 매 look의 짝차 t 구간이 모델 가정하에 정해진 비포함확률을 만족한다면 합집합 부등식으로 전체 look의 오류를 제어한다. 두 지표와 양방향 구간을 함께 보고하려면 예산을 지표·look에 나눈다. 예를 들어 $K=5$, 지표 2개에 균등 배분하여 각 양측 구간의 $\alpha_{jk}=0.005$로 두면 전체 구간 비포함 위험이 최대 0.05다. 이는 검증하기 쉬운 설계 예시이지 5회나 균등 지출이 최적이라는 주장 아니다. $K$는 실행기 배치·예산·검토비용에서 결정하고, 판정 경계는 업무에서 가져온다. OBF·Pocock 정교한 설계는 SAS/STAT 구현을 참조해 독립 시뮬레이션으로 교차 검증한다. 15개라는 작은 표본에서 정확 t 구간 자체도 짝차 정규성에 의존한다. heavy tail에서 정규근사만으로 오류 보장을 선언하지 않는다.

### 3.2 상용 A/B 실험 플랫폼: mSPRT·anytime-valid

Optimizely의 Stats Engine은 순차 likelihood ratio와 다수 지표/변형에 대한 FDR을 결합한다. 제품 설명은 2015년부터 고정 표본 대비 연속 관측을 지원한다고 설명하며, 2026년 벤더 설명도 mSPRT를 명시한다. 출처: Optimizely, https://www.optimizely.com/field-notes/articles/statistics-for-the-internet-age-the-story-behind-optimizelys-new-stats-engine ; https://www.optimizely.com/field-notes/articles/how-to-choose-the-right-stats-engine .

Statsig 문서의 frequentist sequential testing은 mSPRT 기반 보정 CI와 실제 분산·mixing parameter를 제시한다. 제품의 독립 팔 공식은 $V=s_T^2/N_T+s_C^2/N_C$이다. CRN에서는 공분산 항이 빠져 있으므로 그대로 사용하면 안 된다. 출처: Statsig, https://docs.statsig.com/experiments/advanced-setup/sequential-testing .

짝차 $D_i$가 독립 $N(\mu,\sigma^2)$이고 $\sigma$를 안다는 단순한 검증 모형에서, $Y_n=\bar D-m$, $V_n=\sigma^2/n$, 대립 평균차의 prior(혼합분포) 분산 $\tau>0$를 고정한 양측 normal-mixture likelihood ratio는

$$M_n(m)=\sqrt{\frac{V_n}{V_n+\tau}}\exp\left(\frac{\tau Y_n^2}{2V_n(V_n+\tau)}\right).$$

이는 정규 likelihood ratio를 $N(0,\tau)$에 대해 적분한 결과다. $M_n(m)\ge1/\alpha$에서 점귀무가설을 기각하거나, 이를 역전하여 CS를 만들 수 있다. 예시 반폭은

$$w_n=\sqrt{\frac{V_n(V_n+\tau)}{\tau}\left[2\log(1/\alpha)+\log\left(\frac{V_n+\tau}{V_n}\right)\right]}.$$

정확한 알려진 분산·정규 독립 모형이라는 제한 아래 도출한 식이며 Statsig 제품의 양쪽 tail 보정식/추정분산 식과 동일 구현이라고 주장하지 않는다. $\tau$의 선택은 기대 검출 효과 범위·검정력에 영향을 준다. 15쌍의 $s_D^2$를 참 분산으로 대입하거나 look마다 분산·혼합분포를 임의 재적합하는 경우 같은 유효성이 자동 보장되지 않는다. 산업 구현의 근거는 위 Statsig 문서, 일반 이론 원전은 Johari, Koomen, Pekelis, Walsh, Always Valid Inference, Operations Research 70(3), 2022(온라인 출판 2021), https://doi.org/10.1287/opre.2021.2135 이다.

CS의 목표는 $\Pr(\forall n:\mu\in[L_n,U_n])\ge1-\alpha$이다. 비용 장부에서 정책 차이의 유효 범위를 엔진 불변식으로 증명하면 bounded CS를 고려한다. OTIF의 짝차는 분율로 표현할 때 [-1,1]로 유계이나 분모 0 처리 및 독립성을 고정해야 한다. 정규성을 확인하지 못한 비용의 경우 추정 SD를 단순 대입한 mSPRT보다는 유계형이나 검증된 다른 절차를 채택한다. 근거(일반 조사에서 확인한 이론을 산업 구현에 연결): Howard, Ramdas, McAuliffe, Sekhon (2021), Annals of Statistics 49(2):1055–1080, https://doi.org/10.1214/20-AOS1991 ; Waudby-Smith & Ramdas (2024), JRSS B 86(1):1–27, https://doi.org/10.1093/jrsssb/qkad009 .

Optimizely FDR은 발견된 여러 가설 중 거짓 발견의 기대 비율에 관한 목표이지 단 하나의 위험한 정책을 잘못 채택할 확률 또는 동시 CI 보장과 동일하지 않다. TAKT에서는 배포 계약을 만족한다고 거짓 판정하는 위험을 직접 제어하고, 연구용 후보 다수 검색과 별도 관리한다. 제품도 주지표·보조지표·모니터링 목표를 구분한다: https://docs.optimizely.com/experimentation-strategy/docs/primary-metrics-secondary-metrics-and-monitoring-goals .

자동차 인바운드 DES에서 mSPRT/CS를 실제 상용 운영하여 총비용 및 OTIF를 판정한 공개 고객 사례, 구간 커버리지 시험 결과, 도입 전후 실행수 변화는 **not found**. 온라인 실험의 성공을 자동차 물류에서 검증된 것으로 과장하지 않는다.

## 4. 여러 정책의 순위·선택: KN은 벤더 기능, OCBA는 실제 산업 공동 연구가 있다

### 4.1 Simio KN: 중요한 차이를 좁히면 반복수가 실제로 늘어난다

Simio 공식 교육 워크북 제6판 §10.6은 KN/GSP 기능을 비교하고 재고·공급망 예제를 통해 KN을 실습한다. 예시에서 기본 반복 10회, IZ 5와 IZ 1을 비교하며, IZ 1에서는 가까운 두 시나리오를 86회까지 평가한다. 다른 Simio 교재 §9의 예시는 반복 상한 100에 도달해 후보가 여럿 남는 경우를 제시한다. 이는 교육 모델 수치이지 실제 자동차 적정 반복수가 아니다. 출처: Simio 출판 워크북 https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html . Jeff Smith의 Simio 공식 웨비나(2024-11-13)에서도 Subset Selection, OptQuest, Select Best Scenario를 실제 모델에서 시연하는 내용을 확인했다: https://www.simio.com/events/how-to-find-the-best-model-configuration-using-simios-optimization-and-statistical-analysis-tools/ .

고전적인 KN(최소화 방향으로 표현)은 $k$개 고정 후보, initial $n_0$, IZ $\delta>0$, PCS 목표 $1-\alpha$를 받는다. 짝차 분산 $S_{ij}^2=\mathrm{Var}_{sample}(Y_{i\ell}-Y_{j\ell})$를 파일럿에서 구하고,

$$\eta=\tfrac12\left[(2\alpha/(k-1))^{-2/(n_0-1)}-1\right],\quad h^2=2\eta(n_0-1),$$
$$W_{ij}(r)=\max\{0,\frac{\delta}{2r}(h^2 S_{ij}^2/\delta^2-r)\}.$$

공통 $r$회까지 실행한 생존 정책 가운데 어떤 $j$에 대해 $\bar Y_i(r)>\bar Y_j(r)+W_{ij}(r)$이면 $i$를 제거한다(정확한 KN 변형의 초기화·종료·동률 규칙은 원전을 따른다). 이는 정규 출력, 독립 반복 등의 가정 및 IZ 설정에 따른 PCS 보장 절차다. 원전: Seong-Hee Kim, Barry L. Nelson (2001), A Fully Sequential Procedure for Indifference-Zone Selection in Simulation, ACM TOMACS 11(3):251–273, https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf . 상용 구현의 근거는 위 Simio 문서다. PCS는 정해진 IZ 조건에서 최선의 정책을 선택하는 확률이며 단순히 95% CI가 겹치지 않는지를 반복 검사하는 절차가 아니다.

TAKT의 정책이 2개인 동안에는 계약 직접 검정이 먼저다. 여러 고정 정책을 만들 때는 미리 등록한 후보들에 공통 시드를 실행하고, 법규 등 구조적으로 확인 가능한 제약을 먼저 검증한다. 생존 후보에 KN을 적용하거나 충분한 예산이 없다면 후보 집합을 남긴다. 통계적 서비스 제약까지 있는 경우에는 별도 feasible selection 절차가 필요하다. 불확실한 OTIF를 점추정치만으로 필터링하고 KN의 보장을 주장하면 안 된다.

### 4.2 Ford의 5단계 실험에 맞춘 OCBA

Joseph Calverley, Christine Currie, Thomas Monks, Bhakti Stephan Onggo, Michael Higgins(Ford PowerTrain Manufacturing Engineering), 2021, Simulation Optimisation for Improving the Efficiency of a Production Line, Operational Research Society Simulation Workshop, pp.137 ff., https://doi.org/10.36819/SW21.014 ; 공식 학회 proceedings 원문 https://www.theorsociety.com/common/Uploaded%20files/Simulation-Workshop/SW21/doiorg1036819sw21006.pdf .

이 연구는 Ford의 고정된 5단계 실험 방식에 맞춰 OCBA를 적용하여 각 단계에서 구성별 시뮬레이션 길이를 재배분한다. 일반 순차 OCBA를 기준으로 한 데이터 재표집 평가에서는 예산 11,000 데이터 포인트, 100,000번의 방법 시험에서 정답 선택률 95.37%를 보고했다(§5.2). 연구자들은 출력 정규성이 충족되지 않았음을 보고하며 5단계 변형의 결과는 예비 결과라고 명시한다. 따라서 95.37%를 5회 자동차 물류 반복으로 보장한다고 해석해서는 안 된다. 또한 이 방법에서 한 replication의 길이를 조정한 부분은 TAKT의 고정 8.6일 horizon에 직접 이전하면 추정 대상이 달라질 수 있다. **옮길 부분은 단계별 계산량 재배분이지 horizon 변경이 아니다.**

표준 OCBA의 독립 정규 근사에서 $b$가 현재 최소 평균 비용인 후보, $\Delta_i=\mu_i-\mu_b>0$, $\sigma_i$가 각 후보 SD일 때 비최선 후보 사이의 배분 비율은

$$\frac{N_i}{N_j}\simeq\frac{(\sigma_i/\Delta_i)^2}{(\sigma_j/\Delta_j)^2},\quad i,j\ne b,$$
$$N_b\simeq\sigma_b\sqrt{\sum_{i\ne b}N_i^2/\sigma_i^2},\qquad \sum_i N_i=T.$$

$N_i$는 배정 반복수, $T$는 계산 예산(동일 반복비용인 경우). 이 근사는 고정 예산 하 PCS 향상 목적이며 KN과 같은 고정 신뢰 보장이 아니다. 참고: Chen, Lin, Yücesan, Chick (2000), Simulation Budget Allocation for Further Enhancing the Efficiency of Ordinal Optimization, Discrete Event Dynamic Systems 10:251–270, https://seor.vse.gmu.edu/~cchen9/ocba.html ; Ford 연구 원문 상기 URL. CRN으로 상관된 팔의 경우 독립 팔 OCBA를 그대로 써서 최적성이나 PCS를 주장할 수 없다. 상관을 반영하는 절차 또는 동일 시드 블록에서 공분산을 활용하는 검증이 필요하다. 사용자 사례에서 정확한 상관형 OCBA의 실행수 절감률은 **not found**.

### 4.3 CJ Logistics 공동 연구: 확률적 제약을 가진 OCBA의 구체적인 선례

S. Kim, H. Kim, C. Park, J. Jeong, H. Yang, S. Kong (한양대·CJ Logistics), 2024, Optimal Computing Budget Allocation for Operations of a Zone-Picking System, International Journal of Simulation Modelling 23(2):203–214. https://doi.org/10.2507/IJSIMM23-2-666 ; 원문 https://www.ijsimm.com/Full_Papers/Fulltext2024/text23-2_666.pdf .

국내 물류센터의 여섯 구역 피킹 시스템을 Simio·MySQL로 모델링한 산업 공동 연구다. 목표는 기대 처리량 최대화, 제약은 최대 가동률·메인 컨베이어 평균 박스 수·흐름시간의 기대치다. 초기 10회씩 평가한 뒤 가까운 후보에 집중하며 Table IV에서 용량 후보 27에 61회, 28에 5회 추가 배정한 결과를 보고한다. Table V의 해당 사례에서 균등 배분이 골랐던 27 대신 제약형 OCBA가 26을 선택한다. 출처: 위 원문 §4, Tables III–V. 이 사례는 적은 표본에서 제약 충족의 점추정치가 바뀔 수 있다는 구체적인 산업 선례이지 우리 모델의 절감률 예측은 아니다.

TAKT의 적용 문제는 $\min_a E[C_a]$ subject to $E[S_a]\ge S_{\min}$ 및 법규·blocked constraints로 정의할 수 있다. 현재처럼 비용과 서비스가 반대 방향으로 움직이는 정책들에서 단일 비용 순위만 비교하지 않는다. 현장에 의사결정 가치가 있는 후보를 고르고 독립 시드로 채택 판정을 확인한다. CJ 사례는 같은 목적을 검증하는 데 필요한 컴퓨팅을 후보별로 다르게 쓰는 구조의 근거이지 우리 프로젝트의 동일 반복수 요구의 근거는 아니다.

## 5. CRN 이후의 분산감소: 벤더가 실제로 보여주는 효과 측정 방법

### 5.1 CRN 감사가 먼저다

FlexSim Experimenter는 여러 시나리오에서 동일 인덱스의 난수열을 재사용하는 예시를 명시한다(https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html). Oracle Crystal Ball도 seed 지정 및 동일 난수열 재생 옵션을 문서화한다(https://docs.oracle.com/cd/E52437_01/en/crystal_ball_users_guide/rp_sampling_tab.htm).

TAKT에서는 seed 번호가 같다는 사실만 기록하지 않고 주문 도착·품목·공급 교란·교통 외생 충격을 별도 named stream 또는 사전 생성한 event tape로 만들 것을 제안한다. 정책 변경으로 난수 소비 순서가 바뀌더라도 동일 외생 사건에는 동일 난수가 매핑되는지 hash로 확인한다. 고장·교통 등 실제 정책에 따라 발생하는 이벤트는 모델 의미에 맞춰 결합하고 무조건 같은 값으로 고정하지 않는다.

$$s_D^2=s_1^2+s_0^2-2s_{10},\quad VR_{\rm CRN}=1-\frac{s_D^2}{s_1^2+s_0^2}.$$

$s_{10}$은 시드 내 비용 공분산, 분모는 같은 주변 분포의 독립 팔 비교에서의 차이 분산 추정값이다. 음의 공분산이면 오히려 악화할 수 있다. 위 값은 현재 15쌍의 양팔 원시 비용이 없으므로 **not found**. 제품의 재현성 기능을 참고한 계측 제안이다.

### 5.2 Microsoft ExP: 평균적인 50%가 아니라 실제 metric별 유효 계산량 배수를 기록한다

Microsoft Experimentation Platform, 2022-11-15, Deep Dive Into Variance Reduction, https://www.microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction/ .

이 운영 플랫폼은 CUPED의 효과를 effective traffic multiplier로 노출한다. $R^2$를 설명분산 비율이라 할 때 $M=1/(1-R^2)$로, $R^2=0.4$ 모의 예제의 중앙 배수는 1.66이다. 더 중요한 실제 결과는 12주간의 1주짜리 실험 표본에서 동일 제품의 서로 다른 표면별 성능 차이다. 한 표면에서는 분산감소 적용 지표 중 68% 초과가 배수 1.05 이하였고, 다른 표면에서는 55% 초과가 1.2를 넘었다. 이를 분산비로 변환하면 1.05배는 약 4.76% 이하 감소, 1.2배 초과는 약 16.67% 초과 감소에 해당한다. 이것은 온라인 제품 지표의 결과이며 자동차 DES에 대한 값은 **not found**. 단일 산업 평균 효과를 차용하지 말고 각각의 KPI에서 효과를 기록하는 것이 새 시각의 핵심이다.

짝 단위에서 적합한 control variate는 다음과 같다.

$$D_i^{cv}=D_i-b(X_i-\mu_X),\quad b^*=\mathrm{Cov}(D,X)/\mathrm{Var}(X),$$
$$\mathrm{Var}(D^{cv})=\mathrm{Var}(D)(1-\rho_{DX}^2),\quad E[D^{cv}]=E[D]$$

(고정 계수, 알려진 $\mu_X$, 유한 분산 조건). $X_i$: 외생 수요량·외생 공급교란량 등, $\mu_X$: 외생 입력 발생기의 알려진 평균. 여러 변수의 선형투영도 가능하다. 온라인 CUPED가 양팔의 covariate 불균형을 보정하는 것과 달리, 동일 시드에서 두 팔의 수요가 이미 같으면 동일한 계수로 두 팔을 빼는 전통 CUPED는 정확히 상쇄된다. 반드시 짝차 $D_i$와 $X_i$의 관계를 모델링해야 한다. 이는 Microsoft의 회귀 조정 개념(위 URL)을 짝 실험에 적용한 대수적 결과다.

$X_i$의 참 평균을 입력 생성기로 계산하거나 별도 독립 대량의 입력 전용 샘플에서 추정할 수 있다. 후자의 경우 추정 오차를 반영한다. 같은 확인 표본의 $\bar X$를 $\mu_X$로 넣으면 조정된 짝차 평균은 원래 평균과 같아진다는 점에 주의한다. 15쌍을 계수 학습에 사용한 경우 독립 확인 데이터에 계수를 고정하고, 조정된 결과와 비조정 결과의 분산비·편향 검증을 수행한다. $X$가 정책에 의해 달라지는 완료 작지 수, 실현 소비량, 정지시간이면 사용하지 않는다. 근거: 위 Microsoft 문서 및 Statsig https://docs.statsig.com/experiments/statistical-methods/methodologies/cuped .

Statsig Cloud는 사용자 노출 전 7일의 정보를 활용하며, 데이터 없는 계층을 별도 처리하고, 조정에 필요한 데이터가 있는 단위가 100개 초과 및 전체 5% 초과라는 제품 조건을 제시한다. 문서상의 시뮬레이션에서는 지표 중 98.3%에서 CUPED 분산감소가 있었다고 보고한다(감소율의 크기와는 다른 비율). 이는 서비스 특화 구현 조건이므로 우리의 15쌍에 100이라는 문턱을 이식하지 않는다. 출처: https://docs.statsig.com/experiments/statistical-methods/methodologies/cuped .

### 5.3 층화와 post-stratification

Oracle Crystal Ball은 Latin Hypercube Sampling을 실제 기능으로 제공하며 입력 분포를 등확률 구간으로 나누어 고르게 표집한다. 정확도가 개선될 수 있으나 메모리가 더 필요하다고 설명한다. 출처: https://docs.oracle.com/cd/E36352_01/epm.1112/cb_statistical/ch02s03s02.html . Statsig는 사전 층화·노출 전 정보 유무에 따른 계층별 CUPED를 문서화한다: https://docs.statsig.com/experiments/statistical-methods/variance-reduction ; https://docs.statsig.com/experiments/statistical-methods/methodologies/cuped .

TAKT에서는 먼저 외생 수요 난이도 $X$의 구간을 정의하고, 목표 모집단에서 각 구간 비중 $w_h$를 계산한다. 층별 독립 짝 수 $n_h$, 짝차 평균 $\bar D_h$, 분산 $\sigma_h^2$이면 사전 층화 추정량과 조건부 분산은

$$\hat\mu_{\rm str}=\sum_h w_h\bar D_h,\quad \mathrm{Var}(\hat\mu_{\rm str}\mid n_h)=\sum_h w_h^2\sigma_h^2/n_h.$$

$\sum_h w_h=1$. 독립 층화와 동일 짝당 비용에서 Neyman 배분은 $n_h\propto w_h\sigma_h$ (위 분산의 고정 총표본 최소화로 도출). post-stratification은 사후에 분류하되 $w_h$는 외부에서 알거나 별도 추정해야 하고 랜덤 층 수·빈 층 문제를 고려한다. 임의의 극단 시드 삭제나 쉬운 시드 과대표집은 추정 모집단을 바꾼다. 또한 LHS 블록 안에서는 관측치가 의존할 수 있으므로 LHS 표본 각각을 독립 짝인 것처럼 CS에 넣지 않는다. 블록 독립 분석 또는 층화에 맞는 추론을 사용한다. 자동차 물류의 실측 분산감소율은 **not found**.

### 5.4 Antithetic은 실제로 구현되어 있으나 시뮬레이터마다 효과가 다르다

MathWorks Financial Instruments Toolbox에는 Antithetic 옵션과 예제가 있다(https://www.mathworks.com/help/fininst/pricing-asian-options.html). 금융 Monte Carlo의 오픈소스 QuantLib은 경로 및 반대 경로의 결과를 평균하여 accumulator에 하나의 관측으로 넣고, control variate도 동시에 적용할 수 있다(프로젝트 원코드 https://github.com/lballabio/QuantLib/blob/master/ql/methods/montecarlo/montecarlomodel.hpp ). 이들은 적용 가능성의 구현 근거이지 자동차 운송 실증 수치가 아니다.

TAKT에서는 $U$와 $1-U$로 두 외생 세계를 생성하고, 각 세계에서 기준·신규 두 팔을 실행한 짝차 $D(U),D(1-U)$의 평균을 하나의 독립 블록으로 사용한다.

$$Z=\tfrac12[D(U)+D(1-U)],\quad \mathrm{Var}(Z)=\frac{\sigma_D^2}{2}(1+\rho_{\rm anti}).$$

여기서 $\rho_{\rm anti}$는 두 짝차의 상관. 같은 계산량의 두 독립 짝 평균 대비 분산비 $1+\rho_{\rm anti}$다. 비용·서비스의 복잡한 비단조성에 의해 음의 상관이 보장되지 않으므로 별도 소규모 파일럿에서 효과와 CPU 시간을 계측한 뒤만 적용한다. 1블록은 4팔 실행이므로 약 216초(사용자 제공 시간에서 계산). 자동차 인바운드의 정량적 절감률은 **not found**.

### 5.5 같은 계산량 기준의 실용적인 성능표

$R=s_{\rm adjusted}^2/s_{\rm raw}^2$, 유효 반복 배수 $M=1/R$를 추정하고 실행시간이 다르면 $Q=(s^2_{\rm adjusted}c_{\rm adjusted})/(s^2_{\rm raw}c_{\rm raw})$를 비교한다. $c$: 독립 관측 또는 블록당 계산시간. 동일 정밀도에서 $Q<1$이 이득이다. Microsoft ExP의 효과 표시를 시뮬레이션 계산량에 맞게 재구성했다(https://www.microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction/).

| 방법 | 보고된 결과 또는 확인 범위 | 우리 판 적용 |
|---|---|---|
| CRN | FlexSim의 같은 시드열 사용; 효과율 not found | 먼저 동기화와 공분산을 확인 |
| CUPED/control variate | Microsoft 실제 제품 표면별 배수 분포는 §5.2; Statsig 시뮬레이션에서 감소한 지표 비율 98.3%; 자동차 효과율 not found | 짝차 외생 회귀를 검증; 효과율을 기대치로 넣지 않음 |
| 층화 | Oracle/Statsig 실제 제품 기능; 공개 자동차 DES의 감소율 not found | 입력 세계의 모집단 비중을 유지 |
| antithetic | MathWorks·QuantLib 구현; 자동차 DES의 감소율 not found | 4팔 블록의 비용 대비 분산 확인 |

3% 검출 80%의 기존 계획 108쌍에 대해 20% 분산 감소를 가정하면 정규근사상 약 86쌍 상당, 40%면 약 65쌍 상당의 반복이 필요한 셈이다. 이는 계획 민감도를 보여주기 위한 가정일 뿐 실측된 TAKT 성과가 아니다. 정확한 비중심 t 계획과 순차검정 경계는 조정 후 SD로 다시 산출한다.

## 6. 실제 자동차 물류의 KPI와 실행 규모: 공개 사례가 알려주는 것과 알려주지 않는 것

| 산업 사례 / 저자·연도·발표처 | 공개된 규모와 결과 | 우리 문제에서 해석할 점 / 한계 |
|---|---|---|
| Hwang, Gyusun; Han, Jun-hee; Kim, Haejoong (2024), A Digital Twin Architecture for Automotive Logistics – An Industry Case Study, KSII Transactions on Internet and Information Systems 18(8):2399–2416 | 국내 자동차 1차 부품공급사 ICE/EV 혼류, Siemens Plant Simulation 및 Spotfire, 240개 what-if 시나리오 | 현실적 수요 구성 변화 및 운송차량 혼잡을 여러 조건에서 실험. 240개 시나리오는 240개의 독립 짝이 아니다. CRN/순차적 판정 경계 not found. https://doi.org/10.3837/tiis.2024.08.019 ; https://koreascience.kr/article/JAKO202427443337359.do |
| Baller, Reinhard; Fontaine, Pirmin; Minner, Stefan; Lai, Zhen (2022), Transportation Research Part E 163:102734 | 실제 독일 공장 570 공급자, 3,927 SKU, MILP/Gurobi 사례에서 기준 대비 계산상 총비용 33.86%, CO₂ 74.66% 감소 | 제약(입고·보관·수요·차량 등)이 중요하고 cyclic inventory가 초기/종료 재고 영향에 대응하는 모델링 사례. DES의 CRN 비교나 순차검정 결과는 아니다. https://doi.org/10.1016/j.tre.2022.102734 ; https://www.sciencedirect.com/science/article/pii/S1366554522001259 |
| AnyLogic, Transportation Optimization with AnyLogic Software for International Truck Manufacturer (공식 고객사례, 날짜 not found) | 부품 공급 시내운송 70트럭·하루 최대 200회 운행. 교환차체 시뮬레이션에서 16 tractors 등으로 대체 가능, 도시간 모델 월 운송비 37% 감소 보고 | 운송비·차량수·소요시간·대기시간을 함께 보고. 익명 기업의 벤더 자기 보고이며 반복수, 구간, 검정력, 검정 방식 not found. https://www.anylogic.com/resources/case-studies/transportation-optimization-with-anylogic-software-for-international-truck-manufacturer/ |
| AnyLogic, Automotive Production Process Optimization (공식 고객사례, 날짜 not found) | 독일 상용차 조립 인트라물류, 인력 70명 이상에 관한 단계에서 효율 5% 개선 보고 | 장비 이용·비생산시간·이동거리·인력 등 다지표 공개. 짝 반복수와 신뢰구간 not found. https://prd.anylogic.fr/resources/case-studies/automotive-production-process-optimization/ |
| Calverley et al. (2021), Ford 공동 연구, OR Society SW21 | 5단계 실행 방식에 OCBA 맞춤 | 목적값·예산에 맞는 실험 설계라는 직접 선례. 위 §4.2 참조. https://doi.org/10.36819/SW21.014 |
| Kim et al. (2024), CJ Logistics 공동 연구, IJSIMM 23(2) | 초기 10회·가까운 후보 집중, 확률적 제약을 가진 선택 | 비용·서비스 제한을 가진 후보선택의 직접 선례. 위 §4.3 참조. https://doi.org/10.2507/IJSIMM23-2-666 |

공개 산업 자료에서 대규모 시나리오 수 또는 큰 비용 절감 결과를 발견하는 것과 통계적 채택 기준을 확인하는 것은 다르다. OEM별 최종 의사결정의 $\alpha$, $\beta$, IZ, 순차지출 함수, 반복수 상한, 비용 마진, 시드별 원본 장부, 비용/서비스 공동분포는 **not found**. 특정 OEM 이름을 근거 없는 숫자에 붙이지 않는다. 실제 사례의 공통 흐름(여러 KPI를 먼저 정의하고 시나리오를 생성해 제약에 맞춰 선택하는 방식)을 취하되, 확인 실험의 오류제어 수준은 TAKT에서 명시적으로 보완할 필요가 있다.

## 7. 비용과 서비스가 반대로 갈 때: guardrail과 다목적 판단

Microsoft ExP의 운영 가이드에서는 OEC(전체 목표), diagnostic, guardrail, data quality의 구분을 사용한다. 실험 후에는 OEC 개선과 guardrail 악화가 함께 나타나면 어떤 교환관계를 허용할지 결정해야 한다고 설명하며 Bing의 사전 합의 가중치 사용 사례를 제시한다. 출처: Microsoft, Patterns of Trustworthy Experimentation: During-Experiment Stage, https://www.microsoft.com/en-us/research/?p=720145 ; Post-Experiment Stage, https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/ . Statsig도 특정 방향의 guardrail 악화만 관심 있는 경우 단측 검정 옵션을 제공한다: https://docs.statsig.com/experiments/statistical-methods/methodologies/one-sided-test .

TAKT에서는 프로젝트가 이미 사용하는 판정 계약에 아래 분류를 제안한다.

| 역할 | 측정량 및 단위 | 채택과 관계 |
|---|---|---|
| 목적 | 총비용 변화율, 또는 비용 단위/8.6일 | 비용 개선 목표 또는 계약상 최대 증가 $m_C$ |
| 서비스 목적/guardrail | 작지 정시율 차이(percentage point), 고객 납품 정확도 별도 | 정시율 개선 또는 허용 감소 $m_S$; 절대 SLA도 필요하면 명시 |
| 생산 영향 | 자재 부족 정지시간(틱 또는 분), 생산계획 변경, 미완성·이월 작지 | KPI 원인 및 추가 계약 제약 |
| 안전·법규 | 신규 위반 건수, 막힌 작지 | 구조적 검증 또는 명시된 위험 허용 조건 |
| 계측 품질 | 동일 외생 시드 hash, 누락/실패, horizon 미인식 비용 | 실험 무결성; 실패 시 통계 판정 보류 |
| 진단 | 트럭 시간, 빈 복귀, 도크 대기, 가동률, 연료, 재고 등 | 비용/서비스 변화의 설명; 별도 유의성 낚시 금지 |

이 분류는 LK03과 Microsoft 운영 가이드를 기반으로 한 TAKT 적용 제안이다. 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.microsoft.com/en-us/research/?p=720145 .

비용 증가가 양수, 정시율 증가가 양수인 방향으로 $\theta_C,\theta_S$를 고정한다. 계약에 비용 상한 $m_C$와 허용 서비스 손실 $m_S$가 있으면

$$\theta_C<m_C,\qquad \theta_S>-m_S$$

를 모두 입증해야 한다. 순차적으로 유효한 동시 구간을 $[L_C,U_C]$, $[L_S,U_S]$라 하면, $U_C<m_C$ 및 $L_S>-m_S$이고 hard constraints를 통과하면 채택, $L_C>m_C$ 또는 $U_S<-m_S$이면 불합격 근거, 나머지는 미결이다. 서비스 우월을 계약으로 요구할 경우 $L_S>0$을 추가한다. 모든 조건을 함께 통과해야만 하는 intersection–union 검정은 채택 오류만을 대상으로 하면 각 성분을 수준 $\alpha$로 검정할 수 있지만, 여러 개별 주장·정책·시각의 동시 보장까지 의미하지는 않는다. 이번 구현은 설명하기 쉬운 동시 구간 오류예산을 기본으로 권고한다. 이 수식은 계약을 검정 영역으로 옮긴 설계이며 Statsig/Microsoft가 제시한 물류 공식은 아니다.

현재 내부 잠정결과는 빈 복귀 제거 후 비용 +3.27% [-2.31,+8.82], 정시율 +3.06%p [+2.07,+4.11]이다(프로젝트 브리프 00-PROJECT-BRIEF, 사용자 제공). 이 구간은 기존 고정 분석의 잠정 보고이며 새 순차설계의 동시 구간이 아니다. 따라서 비용 악화 확정, 비용 동등, 또는 동시 계약 통과라고 선언하지 않는다. 서비스 개선 신호를 보존하되 비용의 확신을 추가로 구한다. 상한이 사전 합의되지 않았다면 승패가 아니라 2차원 trade-off를 보고한다.

서비스 개선의 화폐 가치가 독립적으로 정해져 있다면, $B$를 기준비용, $v$를 정시율 1%p 개선의 가치(비용단위/%p)로 두고 $\Delta J=B\theta_C-v\theta_S$를 비교할 수 있다. 여기서 $\theta_C$는 분율, $\theta_S$는 %p로 정의한다. 이 식은 사전 합의 가중치의 예시이며 $v$의 업계 공통값은 **not found**. 장부에 이미 정지·지각 손실이 들어가므로 서비스 가치를 덧붙일 때 이중 계산을 검토한다. 가중치는 결과를 보기 전에 구매·생산·물류 부서가 합의해야 한다. 근거: Microsoft의 사전 가중치 관행 https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/ 및 자동차 계약 기반 KPI https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

### 7.1 시뮬레이션 종점의 장부 문제는 표본수보다 선행한다

현행 지각비용은 작지가 완료될 때에만 $(c_j-d_j)_+ q_j r_j$를 기록한다(내부 정의; $c_j$ 완료 틱, $d_j$ 납기 틱, $q_j$ 수량, $r_j$ 비용/수량/틱). 종료 때 미완료인 작지는 이미 늦었더라도 이 항목이 0이 된다. 같은 8.6일의 성과를 비교하는 민감도 장부로 다음을 별도 산출할 수 있다.

$$C^{\rm accrued}_{late}(H)=\sum_{j:\,d_j\le H}q_j r_j[\min(c_j,H)-d_j]_+,\quad c_j=\infty\text{ for open jobs}.$$

시작 이전 발생분은 동일 기준으로 차감한다. 부분 수량 완료 시 수량 정의도 계약과 일치시켜야 한다. 이는 종료까지 발생한 지각의 대안 장부이지 종료 후 추가 지각의 완전한 비용 예측이 아니다. 기존 장부와 비교하여 차이 원인을 보고하며 장부 변경은 별도 판정 전 기존 파일을 수정하지 않는다. 이 식은 내부 의심에 대한 설계안이며 LK03이 이 금액 수식을 지정한 것은 아니다. LK03은 이전 기간 미납 및 생산차질을 구분한다(https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf). 실제 OEM의 이월 지각 단가·금액 계산 계약은 **not found**. 수백 번 반복해도 장부의 정의 오류는 저절로 해결되지 않는다.

## 8. TAKT 실험기 설계: 최소 구현에서 고도화까지

다음은 구현 권고이며 어떤 제품의 설정 기본값을 무조건 따르는 지침이 아니다. VDI의 실험 계획·평가, AnyLogic 및 FlexSim의 실험 설정, Minitab의 표본설계, SAS의 순차설계와 Simio의 선택 기능을 통합한 것이다. 근거: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung ; https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_seqdesign_examples.htm ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html .

| 순서 | 모듈/기록 | 종료·실패 조건 |
|---|---|---|
| 0 | ledger-audit: 작지 미인식 지각, tick·비용 단위·분모, horizon 및 초기 상태 | 비용 정의가 다르면 비교 실험 보류 |
| 1 | freeze: 판 ID, 엔진/정책/장부 hash, 15쌍 원시 결과, 시드 목록 및 외생 tape | pilot는 탐색용 봉인. 새 판정과 구별 |
| 2 | judging-contract: 비용 마진, 서비스 마진·SLA, 법규, blocked 조건, $\alpha,\beta$, 예산, 추정대상 | 빈 항목은 not found/미정. 임의 수치 대입 금지 |
| 3 | variance-pilot: $s_D$, $s_S$, 공분산, 꼬리, 극단값, CRN 동기화, 외생 설명변수 | 분산감소 모델의 학습은 확인 표본과 분리 |
| 4 | plan: 고정 표본 power 및 정밀도 표, 선택적 순차 지출 계획, 최대 짝 수 | 비용/서비스 공동 power는 가능한 분포 가정별 모의시험으로 평가 |
| 5 | runner: 각 시드 양팔 완료 후 paired record를 원자적으로 확정, 재시도 동일 설정 유지 | 실패 팔만 골라 삭제 금지. 오류가 해결되지 않으면 전체 짝을 사전 정의 규칙에 따라 기록·판정 보류 |
| 6 | decision: 각 look의 구간과 오류지출 기록, contract pass/fail/continue | 명시된 영역에 도달하거나 예산 소진이면 종료. 예산 소진 후 미결을 승패로 치환하지 않음 |
| 7 | 다정책 search: KN/OCBA 등으로 후보 탐색, 단일 response와 확률적 제약 분리 | 후보 집합·사용 시드 및 탐색 예산을 기록하고 독립 확인 |
| 8 | report: 비용 항목·정시율·납품 정확도·동시 구간·계산시간·효과율·위험 지표 | 분석 코드/환경/판정 계약 버전과 함께 재현 가능하도록 보존 |

짝당 108초 직렬 실행이면 $N_{\max}=\lfloor T_{\rm wall}/108\rfloor$ (초 단위의 순수 실행 예산). 예를 들어 벽시계 3시간의 계산 가정에서는 최대 100쌍이고, 두 팔 이상적 병렬 또는 적법한 기준 캐시의 경우 최대 200쌍이라는 계산이 된다. 이 예시 예산은 실제 프로젝트 승인값이 아니다. $N_{\max}$와 종료 판정은 분리한다. 부서 마진과 예산이 충돌하면 '계약 판정 불가능'이라고 명시하고 위험 수준 또는 예산을 담당자가 결정하게 한다.

판이 여러 개인 경우 시드 수만 늘려 특정 판의 평균을 정밀화하는 것과 공장 간 일반화를 구별한다. Leipzig/Regensburg·Mladá Boleslav·Mikawa·Asan·Spartanburg는 모델링 대상 판이지 독립 시드의 동질 모집단이라고 자동 간주하지 않는다. 각 판에서 동일 정책과 지표 정의로 평가하고, 종합 성과가 필요하면 실험 전에 판 가중치와 판별 최소 서비스 조건을 선언한다. 모든 판을 포함한 공동 power의 원시 데이터는 **not found**. 이 역시 LK03의 고객·공급자 위치별 계약성과 측정과 실험계획의 관점을 적용한 제안이다: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; VDI https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 .

### 8.1 확인 시험의 품질 점검 항목

실험기 자체의 검증도 필요하다. 제안: 효과가 0인 A/A paired replay, 계약 경계에 정확히 놓인 합성 데이터, Gaussian·skew·희귀 손실의 독립 시드 스트림, 비용·서비스의 상관이 양/음인 경우를 테스트한다. 각각에서 알려진 참값, 어느 look에서든 잘못 채택한 비율, 최대 실행수, 평균 실행수, 미결 비율, 실제 coverage를 저장한다. A/A에서 동일 팔을 동일 난수로 돌려 차이가 0인 것은 재현성 테스트이고, 순차 알고리즘의 거짓 기각률을 검증하는 데에는 변동이 있는 합성 귀무분포도 별도로 필요하다. 제안의 근거는 VDI의 실험 평가, SAS의 순차 설계, Statsig의 제품 검정 방식이다: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_seqdesign_examples.htm ; https://docs.statsig.com/experiments/advanced-setup/sequential-testing .

**제한과 미확인 사항:** 본 보고서는 공개 표준 초록·공개 원문·제품 문서와 사례의 접근 가능한 부분을 확인했다. VDI 및 일부 표준의 유료 전문, FlexSim 최신 내부 검정 알고리즘, 여러 산업 사례의 원시 로그와 일부 PDF 페이지 이미지(웹 열람 캐시 오류), 자동차 OEM 내부 계약은 확인할 수 없었다. 해당 범위는 not found로 유지했다. 15쌍 원시 행과 현재 실제 비용/서비스 마진·예산을 받지 않았으므로 정규성, CRN 상관, 조정 후 SD, 공동 power, 실제 순차 경계 수치, 최적 표본수를 확정하지 않았다. 표에 든 검정력/반폭 수치는 명시된 가정의 계산, 나머지 제안값은 예시다. 기존 일반 조사와 중복을 줄이되 KN과 mSPRT의 구현에 필요한 공식과 원전은 유지했다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| 변경 권고 | 근거 URL |
|---|---|
| 15쌍은 pilot로 봉인하고, 고정 신규 확인 표본 또는 사전 계획 순차 판정을 채택한다. 30회/100회는 자동 기준이 아니다. | https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/perform-the-analysis/enter-your-data/ ; https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung |
| 벤더식 min/max/error 설정과 오류제어 검정을 분리한다. SAS 방식 또는 검증된 paired CS/mSPRT로 확인한다. | https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_seqdesign_examples.htm ; https://docs.statsig.com/experiments/advanced-setup/sequential-testing |
| 비용·서비스의 마진과 미납/이월·정지 지표를 계약에 명시하고, 현재 비용 방향은 미결로 둔다. | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/ |
| 여러 정책이면 KN의 생존 후보 또는 OCBA의 단계별 계산 배분을 쓰되, 확률적 서비스 제약과 독립 확인을 보존한다. | https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html ; https://doi.org/10.36819/SW21.014 ; https://doi.org/10.2507/IJSIMM23-2-666 |
| CRN 외생 동기화 및 짝차 control variate를 먼저 실험하며, KPI별 유효 반복배수와 실제 CPU 절감률을 기록한다. | https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html ; https://www.microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction/ ; https://docs.statsig.com/experiments/statistical-methods/methodologies/cuped |
| 8.6일 horizon의 미완료 작지 장부를 먼저 점검하고 원본·대안 장부를 구분한다. 외부 공통 단가는 not found. | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://doi.org/10.1016/j.tre.2022.102734 |
