---
id: X049-webgpt-data
question_id: X049
domain: quality-metrology-maintenance
source: webgpt-data
title: 측정기·작업자 간 반복재현성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #26 — 측정기의 차이를 공정 이상으로 잘못 진단하면 AMS가 불필요한 정비와 조정을 추천할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X049 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X049 — 계측 오차와 제품 변동을 분리하는 재사용 가능한 검증 자산

작성일: 2026-11-28. 조사 범위: 공개 원자료, 공식 수치 검산표, 오픈소스 패키지, 반복측정·참조계측·파괴시험 데이터, 공개 블라인드 벤치마크. Deep Research 미사용.

기존 일반 조사 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X049/webgpt.md (읽은 blob e468e892ea8c59d05f5d61a5572bc104c94b6319). 기존 문서가 이미 NIST 웨이퍼 저항률의 시간 중첩 연구, AIAG 90행 교차 예제, ANOVA 유도 및 합성 Monte Carlo를 상세히 다뤘으므로 이 문서는 그것들을 중복 조사하지 않고 **재현할 수 있는 독립적인 입력·정답·코드와 데이터의 한계**를 중심으로 보완한다. 질문에 필요한 식은 벤치마크의 출력 계약으로만 다시 명시한다.

표시 규칙: [확립]은 공식 자료 또는 명시된 통계 가정하의 결과, [관행]은 산업계·도구의 판정 관행, [조건/논쟁]은 가정이 깨질 때 해석이 달라지는 사항, [제안]은 이 보고서에서 새로 설계한 TAKT용 검증 계약이다. [직접 검산]은 이번 채팅의 독립적인 수치 계산, [문서 확인]은 공식 페이지/패키지 문서의 값이며 프로그램을 실제 실행했다는 뜻이 아니다. not found는 이번 검색 범위에서 확인되지 않았다는 뜻이지 존재하지 않는다는 증명이 아니다.

가정: 우선 연속형 측정량을 대상으로 하고, 비파괴 반복에서는 같은 부품의 물리량이 변하지 않는 경우를 기본으로 삼는다. 검사 자체가 파괴적이거나 공정 상태가 변하면 별도 계층으로 다룬다. 공개 원자료의 참값이 알려지지 않는다는 점을 엄격히 지킨다. 제조 시뮬레이터 내부에만 존재하는 참값은 블라인드 합성 시험에서 정답으로 이용하되 운영 중에는 노출하지 않는다. 실제 TAKT 코드나 공장 계측기를 실행하여 검증한 것은 아니다.

## 0. 결론: 검증 자산을 다섯 등급으로 분리할 것

[제안] 공개 데이터의 행 수가 많다고 검증 강도가 높은 것이 아니다. 참값이 있는지, 독립적인 참조 장치가 있는지, 측정설계가 식별 가능한지, 결과 정답이 미리 공개되어 있는지를 구분해야 한다.

| 등급 | 바로 쓸 자산 | 확인 가능한 것 | 확인할 수 없는 것 |
|---|---|---|---|
| A: 정확한 계산 정답 | NIST StRD SiRstv, SmLs07, 본 보고서 직교 합성 fixture | SS/MS/F/분산성분/수치 안정성 | 실제 생산의 참값·장비 오차 |
| B: 실제 반복계측 | industRial tablet_thickness, NIST MPC61/MPC62, VCA ReproData1 | 부품·작업자·시간·위치별 산포, 데이터 파싱과 적합 | 절대편향, 독립 참값 없는 모집단 분산의 참값 |
| C: 독립 방법 비교·참조 | industRial juice_drymatter, BIPM KCDB, NIST AM-Bench 다중 계측 | 방법 간 차이, 교정/합의값의 불확도, 공간 대응 | 참조도 오차가 있을 때 절대진실; 모든 차이를 계측기 탓으로 돌리는 것 |
| D: 파괴 및 개입 | Cheng 등 암석 압축 RRT, 강우량 교정 비교, AM-Bench 열처리 조건 | 파괴 시편 내포, 절차·조건의 개입 기록, 실제 재료 차이 | 같은 물체의 순수 반복오차, 공장 정비로 인한 처리량 효과 |
| E: 코드 교차검증 | GageRnR, VCA, lme4, metRology, NIST Uncertainty Machine | 독립 구현 간 결과 비교, 불확도, 모형·버전 결함 | 소프트웨어끼리 일치하는 것만으로 실측 정확도 증명 |

출처: https://www.itl.nist.gov/div898/strd/anova/anova.html ; https://search.r-project.org/CRAN/refmans/industRial/html/tablet_thickness.html ; https://search.r-project.org/CRAN/refmans/industRial/html/juice_drymatter.html ; https://cran.r-project.org/web/packages/VCA/refman/VCA.html ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm ; https://www.bipm.org/en/cipm-mra/kcdb ; https://doi.org/10.18434/mds2-2767 ; https://doi.org/10.1007/s12665-023-11173-x ; https://doi.org/10.17632/czzzth6z26.5 ; https://pypi.org/project/GageRnR/ ; https://cran.r-project.org/package=metRology ; https://uncertainty.nist.gov/ .

우선순위: A를 자동 회귀시험으로, B를 실제 데이터 재현 시험으로, C를 참조·편향 보정 시험으로 등록한다. D는 설계가 무너지는 반례로 삼는다. E는 고정 버전의 비교 계산기로 활용한다. B의 추정치를 A의 참값처럼 다루거나 C의 합의값을 완벽한 참값으로 취급하지 않는다.

## 1. 공개 자산 조사표 — 획득, 라이선스, 규모, 사용 금지 범위

### 1.1 산업계 실제 반복측정과 참조계측: industRial

João Ramalho (2021), 온라인 책 industRial data science와 동반 R 패키지 industRial 0.1.0(2021-06-11 CRAN 공개). 원문: https://j-ramalho.github.io/industRial/ ; MSA 장: https://j-ramalho.github.io/industRial/MSA.html ; 배포: https://cran.r-project.org/package=industRial .

| 자산 | 규모 및 관측 구조 | 획득 | 라이선스/권리 | 검증 범위와 결함·제약 |
|---|---|---|---|---|
| tablet_thickness | 675행×11열, 2020년 실제 고처리량 계측기의 GR&R에 기반. 3명 작업자, L/M/S 크기, tablet·위치·반복·날짜·두께·환경 | https://search.r-project.org/CRAN/refmans/industRial/html/tablet_thickness.html ; CRAN 패키지에서 data(tablet_thickness) | 패키지 GPL ≥3: https://cran.r-project.org/package=industRial ; 원 현장 데이터에 대한 독립 재배포 권리·허가문 not found | 작업자 이름은 가명; 크기·날짜·위치·환경이 섞인 반복의 분해 시험에 적합. 장치 일련번호, 교정 성적서, 독립 참값, 무작위 실제 측정 순서, 정비 이벤트 not found |
| juice_drymatter | 108행×7열, 2021년 실제 편향·선형성 연구에 기반. 3수준 요인 3개, 2수준 요인 2개인 완전요인 설계(3³×2²=108); DRX와 REF 대응 측정 | https://search.r-project.org/CRAN/refmans/industRial/html/juice_drymatter.html ; data(juice_drymatter) | 동일 GPL ≥3 패키지; 원자료 별도 권리 not found | 방법 차이, 조건별 편향 검증; 참조계의 독립 교정·불확도, 반복·작업자 ID, 정비 시간 not found. 문서 단위 모순 주의 |

두 데이터 모두 패키지에서 CSV로 내보낼 수 있다. 예시(이번 세션에서 R을 실행하여 파일을 변환하지는 못했다):

    install.packages("industRial", repos="https://cloud.r-project.org")
    data("tablet_thickness", package="industRial")
    data("juice_drymatter", package="industRial")
    stopifnot(nrow(tablet_thickness)==675, ncol(tablet_thickness)==11)
    stopifnot(nrow(juice_drymatter)==108, ncol(juice_drymatter)==7)
    write.csv(tablet_thickness,"tablet_thickness.csv",row.names=FALSE)
    write.csv(juice_drymatter,"juice_drymatter.csv",row.names=FALSE)
    sessionInfo()

[문서 확인] tablet_thickness의 기록 단위: 두께 µm, 온도 °C, 상대습도 %, 조도 lux. 측정 위치가 다른 값은 동일 물체를 측정하더라도 동일 측정량(같은 위치의 두께)의 반복으로 단정할 수 없다. 제품의 공간적 두께 편차를 계측 반복오차에 넣을 위험이 있다. 책의 L 크기 분석은 225행(총 자유도 224), 5개 부품×3명×15개의 결합 반복 관측이다. 15개가 모두 동일 위치·일자에서 수행된 순수 반복이라고 단정하지 않는다. 출처: https://search.r-project.org/CRAN/refmans/industRial/html/tablet_thickness.html ; https://j-ramalho.github.io/industRial/MSA.html .

[문서 확인] 책의 L 크기 축약 모형 결과, 규격 1775–1825 µm:

| 성분/지표 | 공개 계산 결과 | 단위·분모 |
|---|---:|---|
| 반복성 분산 | 1.565919 | µm² |
| 작업자 재현성 분산 | 0.066685 | µm² |
| 부품 분산 | 9.448857 | µm² |
| GR&R 분산 | 1.632605 | µm² |
| 총분산 | 11.081462 | µm² |
| GR&R 기여율 | 14.73% | 총분산 |
| GR&R Study Variation | 38.38% | 총표준편차 |
| GR&R Tolerance | 15.33% | 규격 폭 50 µm, 6σ |
| ndc | 3 | 구별 범주 수 |
| 완전 모형 GR&R Study Variation | 38.46% | 총표준편차 |

모든 수치는 책의 표시값: https://j-ramalho.github.io/industRial/MSA.html . 반올림 때문에 성분 합과 마지막 자리가 다를 수 있다. 해당 예제는 상호작용의 p≈0.524에 따라 축약 모형을 보여준다. 코드의 errorTerm="repeatability" 설정과 랜덤 주효과의 완전 모형 F 검정(상호작용 MS를 분모로 사용)은 구별한다. 축약 규칙과 음수 성분 처리 차이를 기록하지 않으면 같은 데이터도 다른 답을 얻는다. 출처: https://j-ramalho.github.io/industRial/MSA.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ .

[제안] 이 자산은 단순 AIAG 숫자 예제를 넘어서는 첫 실데이터 회귀시험이다. size별로 먼저 나누고, part ID가 각 size에서 재사용되는지 확인한 뒤 size×part를 키로 만든다. 동일 part×position×day 내 반복과 날짜·위치 변화에 따른 관측을 분리한다. 셀별 결측 및 연결성, 일자·작업자 고정 배정 여부를 검사한다. 책의 출력은 호환성 모드에서 맞추고, 이후 day/position을 추가한 모형은 별도의 연구 결과로 보관한다. 무리하게 책과 일치하도록 위치 효과를 버리지 않는다. 재현용 코드(제안, 실행하지 않음): 열 이름을 원본에서 확인한 뒤 다음처럼 정규화된 열에 적용한다.

    # d = L 크기 데이터, part/operator/position/day/reading은 명시적 매핑
    xtabs(~part+operator, d)
    xtabs(~operator+day, d)
    xtabs(~part+position, d)
    lme4::lmer(reading ~ 1 + (1|part) + (1|operator) +
               (1|part:operator), data=d, REML=TRUE)

위 모형은 일자·위치가 잔차에 포함되는 기준 비교용이다. 일자·위치를 별도로 모델링할 때 고정·랜덤 선택을 데이터 배정과 연구 목적에 맞추고 식별성을 검토한다. lme4 구현: Bates, Mächler, Bolker, Walker (2015), Journal of Statistical Software 67(1), 1–48, https://doi.org/10.18637/jss.v067.i01 .

[문서 확인/제약] juice_drymatter의 DRX-REF는 책에 표시된 평균 -0.30, SD 0.14, 최소 -0.63, 최대 -0.07이다. 책은 dry matter를 %로 설명하는 반면 패키지 변수 설명의 target 단위 표기에 g가 나타난다. 이 차이의 원인 및 원 계측 성적서 not found. 숫자를 임의 환산하지 않고 source_unit 및 unit_status=unresolved를 남긴다. 동일 제품과 조건에서 두 측정법의 차이를 검증하되 REF를 무오차 절대 참값으로 간주하지 않는다. 출처: https://j-ramalho.github.io/industRial/MSA.html ; https://search.r-project.org/CRAN/refmans/industRial/html/juice_drymatter.html .

### 1.2 NIST Statistical Reference Datasets: ANOVA 산술의 공식 정답

NIST StRD는 통계 소프트웨어 수치 정확도 검산용 자료다. 전체 58개, 일원 ANOVA 목록 11개(SiRstv, AtmWtAg와 SmLs01–09). 데이터와 고정밀 certified values를 별도 제공한다. 출처: https://www.nist.gov/itl/sed/products-services/statistical-reference-data-sets-strd ; https://www.itl.nist.gov/div898/strd/anova/anova.html ; https://itl.nist.gov/div898/strd/general/howto.html .

| 자산 | 규모/내용 | 획득 및 정답 | 검증/한계 |
|---|---|---|---|
| SiRstv | 5개 장치×5 관측=25행, 실제 실리콘 저항 측정, Ehrstein 및 Croarkin의 NIST 미출판 자료(연도 not found) | https://www.itl.nist.gov/div898/strd/anova/SiRstv.dat ; https://www.itl.nist.gov/div898/strd/anova/SiRstv.html ; https://www.itl.nist.gov/div898/strd/anova/SiRstv_cv.html | 장치 간/내 SS, F, 잔차 계산 검산. 동일 시편·작업자·교정·순서·참조값 및 명시적 단위 not found. within-device SD를 순수 계측오차라 단정 금지 |
| SmLs07 | 9집단×21=189개 생성 수치, 13개 선행 자릿수가 공통 | https://www.itl.nist.gov/div898/strd/anova/SmLs07.html ; https://www.itl.nist.gov/div898/strd/anova/SmLs07_cv.html | 큰 오프셋에 작은 편차가 얹힐 때 SS 계산의 안정성. 물리측정 아님. certified between SS 1.68, within SS 1.8, df 8/180, MS .21/.01, F=21 |
| 나머지 StRD ANOVA | 위 카탈로그의 균형 일원 ANOVA 문제 | https://www.itl.nist.gov/div898/strd/anova/anova.html | 난이도별 회귀시험, 교차형 GR&R 자체의 정답은 아님 |

SmLs 계열의 문헌: Simon, Stephen D. 및 Lesage, James P. (1989), Computational Statistics & Data Analysis 8, 325–332; NIST의 데이터 출처: https://www.itl.nist.gov/div898/strd/anova/SmLs07.html .

라이선스: NIST 일반 정책은 미국 정부 저작물과 Standard Reference Data 및 제3자 자료를 구분한다. 각 StRD 데이터의 독립적인 재배포 라이선스 문구와 파일 바이트 크기는 not found. 연구용 다운로드와 재배포 허가를 동일시하지 않는다. 정책: https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications .

[직접 검산] SiRstv 공개 페이지의 25개 수치를 전사하여 Python/NumPy로 독립 일원 ANOVA를 계산했다. 다운로드 파서 자체는 이번 시험에서 실행하지 않았다. 정답 비교:

| 값 | 이번 계산 | NIST certified |
|---|---:|---:|
| 장치 간 SS | 0.0511462616000 | 0.0511462616000 |
| 장치 내 SS | 0.2166365600000 | 0.2166365600000 |
| 장치 간 df | 4 | 4 |
| 장치 내 df | 20 | 20 |
| 장치 간 MS | 0.0127865654 | 0.0127865654 |
| 장치 내 MS | 0.0108318280 | 0.0108318280 |
| F | 1.18046237440245 | 1.18046237440255 |
| 잔차 SD | 0.104076068334660 | 0.104076068334656 |

원자료와 비교 정답: https://www.itl.nist.gov/div898/strd/anova/SiRstv.dat ; https://www.itl.nist.gov/div898/strd/anova/SiRstv_cv.html .

만약 장치가 동일 모집단에서 무작위 추출되고 잔차가 독립인 일원 랜덤 효과 모형을 별도로 가정하면, 장치 간 분산 모멘트 추정치는 (0.0127865654−0.0108318280)/5=0.00039094748 U²가 된다. 이것은 이번 계산으로 추가한 조건부 값이지 NIST가 인증한 계측기 재현성 분산이 아니다. U는 해당 원자료 측정량의 단위(명시값 not found).

재현용 참조 함수:

    import numpy as np
    def one_way(y):
        y=np.asarray(y,dtype=float)
        m,n=y.shape
        grand=y.mean()
        means=y.mean(axis=1)
        ssb=n*np.sum((means-grand)**2)
        sse=np.sum((y-means[:,None])**2)
        mb,me=ssb/(m-1),sse/(m*(n-1))
        return ssb,sse,mb,me,mb/me,np.sqrt(me),(mb-me)/n
    # SiRstv.dat에서 헤더 뒤 두 수치 열(group, value)을 읽고,
    # group마다 5개인지 검증하여 5×5로 정렬한 뒤 one_way(y).
    # SS/MS/SD/F를 위 certified values와 비교한다.

출처 및 데이터 형식: https://itl.nist.gov/div898/strd/general/howto.html ; https://www.itl.nist.gov/div898/strd/anova/SiRstv_cv.html . [제안] JS/TS와 Python의 double 결과 비교 시 차분 후 제곱을 사용한다. sum(y²)−sum(y)²/n의 상쇄 위험을 SmLs07 같은 입력으로 검증한다. 이 시험에서 SmLs07을 실제로 실행하지는 않았다.

### 1.3 기존 조사와 연결되는 필수 NIST/ASQ 자산 (중복을 피하기 위한 등록 요약)

NIST/SEMATECH Engineering Statistics Handbook, Carroll M. Croarkin (2003), Measurement Process Characterization: https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process . 시드 원문 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm 및 ASQ https://asq.org/quality-resources/gage-repeatability 를 이번 조사에서 다시 확인했다.

| 자산 | 규모·획득 | 활용 / 권리 및 결함 |
|---|---|---|
| MPC61 | 300행, 5 wafer×5 probe×6 occasion×2 run, 각 행 6회 원측정의 평균/SD; 1,800 원측정값 자체가 아님. https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT | probe·시간 성분, wafer·작업자 코드·온도. 원측정 순서/절대 참값 not found. NIST 일반 권리 정책 적용 여부 자산별 명시 not found |
| MPC62 | 장기 체크표준 연구 ASCII. https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT | 시간 안정성; 원 반복값/참조의 독립 인증 not found. 이번 보고서에서 행수와 파일 크기 재검산하지 않음 |
| Dataplot 명령 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc617.htm | 공개 매크로, 데이터 열 대응 검증. 매크로의 hum 표기와 데이터의 Temperature 차이는 원자료 헤더 보존. 프로그램 전체 버전/정확한 라이선스 별도 조사 not found |
| ASQ 정의 | https://asq.org/quality-resources/gage-repeatability | 반복성/재현성, crossed/nested/expanded 선택의 정의 확인. 독립 원자료 다운로드·코드·정답 파일·별도 데이터 라이선스 not found |
| AIAG 90행 예제 | Minitab GageData.MWX https://support.minitab.com/en-us/datasets/measurement-systems-analysis-data-sets/gage-data/ ; 90개 값 공개표 https://www.unistat.com/guide/quality-control-gauge-r-and-r-analysis/ | 10 part×3 operator×3 replicate, 계산 예제. 상업 제품의 예제 접근 가능과 오픈소스·원데이터 재배포 권리 다름. 실험 출처·교정·참값·개입 라벨 not found |

NIST 일반 권리 정책: https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications ; NIST 공식 연구 설계: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm .

이미 기존 보고서에서 MPC61 probe 2362의 60개 평균/SD를 독립 계산했다. s1=0.072867 Ω·cm, NIST 페이지 사이의 0.0710과 0.0729 불일치, 그리고 day 성분 표기의 차이(공식 입력으로 직접 계산하면 약 0.0206, 문서에는 0.0217)가 기록되어 있다. 기존 계산을 이번에 재실행한 것이 아니며, 재사용 시 두 출처와 경고를 함께 고정한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X049/webgpt.md ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm .

## 2. 오픈소스 비교 계산기와 재현 패키지

### 2.1 설치 가능한 후보와 라이선스

| 도구·저자/버전 | 획득·라이선스·규모 | 채택 범위 | 알려진 결함·확인 한계 |
|---|---|---|---|
| GageRnR, Alexander Poole, 0.8.0(2020-10-23) | pip install GageRnR==0.8.0; MIT; sdist 36.1 kB, wheel 42.5 kB. https://pypi.org/project/GageRnR/ ; https://github.com/owodunni/GageRnR | 균형 교차형 독립 구현, CLI와 예제 데이터. README의 operator, part, repeat 배열 순서를 준수 | README 예제의 음수 상호작용 성분 clipping과 pooling 구분(아래 검산). 구버전 Python classifier 3.5–3.8; 현 환경 호환성 not found. 코드 설치 실행은 이번 조사에서 하지 않음 |
| VCA, André Schuetzenmeister 및 Franz Dufey, 1.5.2 (2025-09-06) | install.packages("VCA"); GPL ≥3; https://cran.r-project.org/web/packages/VCA/index.html ; https://cran.r-project.org/web/packages/VCA/refman/VCA.html ; 패키지 바이트 not found | ANOVA 및 REML 분산성분, 실제 검사실 반복정밀도, 다수 사이트/일자/로트 | 임상검사 precision은 공장 부품×작업자 GR&R과 동일 설계가 아님. Glucose 반올림 차이가 문서화됨. 기타 확인된 코드 결함 not found |
| lme4, Bates, Mächler, Bolker, Walker(2015), JSS 67(1) | GPL ≥2, https://cran.r-project.org/package=lme4 ; https://doi.org/10.18637/jss.v067.i01 ; 크기 not found | 불균형, 교차/내포, REML 비교. 고정·랜덤 효과 모델 계약 검증 | 경계/특이 적합 가능, 수렴한다고 식별성·인과성이 증명되지는 않음. 현 사용 버전의 미해결 버그 목록 not found |
| metRology, Stephen L. R. Ellison, 0.9-29-2(2025-01-20) | GPL ≥2; https://cran.r-project.org/web/packages/metRology/index.html ; https://cran.r-project.org/web/packages/metRology/refman/metRology.html ; 크기 not found | GUM형 불확도 전파와 Monte Carlo, 실험실 간 차이·참조 비교 | 공식 변경기록의 과거 음의 공분산 처리 문제 및 변수 점검 수정(아래). GR&R 자동 식별기는 아님 |
| NIST Uncertainty Machine, Lafarge/Possolo | 웹 v1.6.4, https://uncertainty.nist.gov/ ; 2013 사용자 매뉴얼 https://www.nist.gov/publications/uncertainty-machine-users-manual ; 구성·R 검증 스크립트 제공. 예제 7개 | 선형 및 비선형 불확도 전파 독립 검산 | 웹과 다운로드 로컬 스크립트의 표시 버전이 같다고 가정 금지. 특정 배포 파일 라이선스/바이트 및 확인된 계산 결함 not found. NIST 일반 권리 정책은 위와 같음 |
| gageRR, Jonah Warren, 0.1.0 | GPL ≥3, https://cran.r-project.org/web/packages/gageRR/refman/gageRR.html ; https://cloud.r-project.org/web/packages/gageRR/vignettes/gageRR_vignette.html | 기존 보고서가 언급한 R 균형 예제의 추가 비교 구현 | vignette의 range 재현성 식 표기에서 차원의 불일치 가능성(제곱 누락처럼 보임). 문서상의 문제이며 실제 함수 오류는 실행하지 않아 not found |

라이선스는 해당 패키지/코드에 대한 것이며 제3자 예제 원자료의 별도 권리를 보증하지 않는다. 실행 환경을 freeze하려면 저장소 tag 또는 CRAN 버전, Python/R runtime, 의존성 lock과 받은 파일 SHA-256을 함께 저장한다. 이 보고서에서는 코드를 복제·재배포하지 않고 원본 위치를 기록한다.

GageRnR 0.8.0의 PyPI 고정 배포물 해시: sdist SHA-256 5dec91e2cfb7b495f9270d19ee33eb26ae76574661a067d3f665a5caf4e22a4d, wheel SHA-256 45bfa3d105a90d64235087f7cb74b1acc2aeeb9ef650ac2218cd19077ce36cfd. 출처: https://pypi.org/project/GageRnR/ . [제안] 패키지를 실제 다운로드하면 위 값으로 검증하고 실행 버전을 적는다. 본 세션에서 해시를 직접 검증한 것은 아니다.

### 2.2 GageRnR 예제의 독립 숫자 검산

README에 data_mXop.csv(3×5×11=165개 관측), data_opXm.csv(5×7×11=385개), 3×10×3 예제(90개), 3×5×3의 45개 수치 예제가 제시된다. 축 표기를 명시적으로 확인하여 입력을 배열화해야 한다. 예제의 출처가 실제 실험인지, 참조 측정의 인증/불확도가 있는지 not found. 출처: https://github.com/owodunni/GageRnR .

[직접 검산] 45개 공개 숫자를 전사하고, 부품 5×작업자 3×반복 3으로 배치하여 이번 채팅에서 완전 교차형 모멘트 계산을 실행했다. 패키지 함수 자체를 설치하여 실행한 것은 아니다. 계산식은 4절에 둔다.

| 항 | SS | df | MS | 원시 분산성분 |
|---|---:|---:|---:|---:|
| 부품 | 28.90936889 | 4 | 7.22734222 | 0.80213519 |
| 작업자 | 1.63035111 | 2 | 0.81517556 | 0.05380333 |
| 상호작용 | 0.06500444 | 8 | 0.00812556 | -0.01631519 |
| 반복 | 1.71213333 | 30 | 0.05707111 | 0.05707111 |

F 통계량: 부품 889.458225, 작업자 100.322439, 상호작용 0.14237598. README 표시 F와 일치한다. 입력/공개 비교치: https://github.com/owodunni/GageRnR ; 식: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ .

이 예제는 상호작용 추정값이 음수인 경계 테스트로 중요하다. 단순 clipping은 해당 성분만 0으로 두고 반복분산 0.05707111을 그대로 쓸 수 있다. 반면 상호작용을 제거한 축약 ANOVA는 잔차 MS=(1.71213333+0.06500444)/(30+8)=0.04676678로 달라지고 주효과 성분도 재계산한다. README의 결과는 clipping 쪽의 반복분산을 보여준다. 이는 선택한 추정법의 차이일 수 있으며, 패키지 결함이라고 단정하지 않는다. [제안] full_raw, full_clipped, reduced_pooled, REML을 출력 필드로 분리한다. 음수 추정은 원시 추정치이며 실제 물리적 분산이 음수라는 뜻이 아니다.

README에 나오는 정규성 검사와 선형성의 p값 설명도 분석 모형의 검정 귀무가설 및 잔차/원자료 구별 없이 그대로 운영 판정에 옮기지 않는다. 전체 혼합 관측의 분포와 조건부 잔차 분포는 별개이다. 구현 함수가 정확히 어느 귀무가설을 검정하는지 추가 코드 실행 검증 not found. 출처: https://github.com/owodunni/GageRnR ; https://www.statsmodels.org/stable/mixed_linear.html .

### 2.3 VCA: 공장 외 산업에서 재사용할 수 있는 실제 반복 데이터

[문서 확인] CRAN 매뉴얼 원자료와 예제: https://cran.r-project.org/web/packages/VCA/refman/VCA.html .

| 데이터 | 규모와 원 연구 조건 | 적합한 검증 | 불가/제약 |
|---|---|---|---|
| Glucose | 80×3; CLSI EP05-A3(2014) 예제. 날짜·run·반복 잔차의 중첩 | 날짜/실행/반복 분산 분해. 원자료 정밀도와 인쇄된 반올림 표의 차이 확인 | 부품×작업자 분해 및 절대 참값 not found |
| ReproData1 | 120×4; 실제 다중 사이트 재현성 자료, 일 2 run, run당 3회 | 현장 간 분산과 중첩 구조 | 개별 작업자와 측정장치 독립 배정·교정·참값 not found |
| Multi-Lot Reproducibility Data | 754개 관측, 3실험실·3로트, 실험실-로트당 21일, 하루 2 run으로 설명된 자료 | 불균형 포함 복수 로트·사이트의 분산 분석 | 데이터셋 객체명/관측 바이트는 이번 조사에서 확정하지 못함. 교차 작업자 및 완전 원시 시간/교정 not found |
| HugeData | 8,070행, 3변수 | 구현의 입력 처리와 성능·수렴 비교 | 모집단 진짜 분산과 실험 출처 not found |

동일 출처에서 패키지 설치 후 data(package="VCA")로 실제 객체 목록과 이름을 확인하고 해당 객체를 export한다. 라이선스 GPL ≥3이며, CLSI 표준 본문이나 제3자 자료의 재배포 권리는 따로 검토한다. https://cran.r-project.org/web/packages/VCA/index.html . 예제에서 출력을 읽는 것과 독립적으로 데이터를 적합하는 것을 구분한다. 이번에는 R 런타임 부재로 VCA 적합을 실행하지 못했다.

[제안] VCA의 anovaVCA/remlVCA를 일자 중첩 문제의 두 번째 구현으로, lme4를 작업자×부품의 복잡한 배정 문제의 두 번째 구현으로 쓴다. 각 모델의 REML/ML, 분산 모수화, 결측 제거, 고정효과, 경계 처리 옵션을 manifest에 기록한다. 두 함수의 결과가 일치할 것이라는 가정은 금지한다.

### 2.4 metRology와 NIST Uncertainty Machine: 참조와 공분산

[문서 확인] metRology 매뉴얼에는 GUM.H.1(길이 게이지 교정, 10개 입력 성분), GUM.validate(Monte Carlo 비교, 기본 시뮬레이션 1,000회), chromium(28×2의 실험실 평균 비교) 등 자료가 있다. chromium에서는 실험실이 후보 물질 및 기존 QC 물질을 비교하며 원 반복 측정 전체 대신 평균을 제공한다. 일부 실험실의 물질 바뀜 가능성이 문서에 언급되지만 확인된 사건으로 단정하지 않는다. 원 반복 측정과 독립적인 QC 성적서 원본 not found. https://cran.r-project.org/web/packages/metRology/refman/metRology.html .

공식 패키지 변경 이력에는 0.9-28-4에서 uncertMC가 부분 공분산 구성 시 음의 공분산을 드물게 누락하던 문제를 수정했고, 0.9-29-2에서는 변수 점검을 수정한 기록이 있다. 이전 reml.loc의 표준불확도 관련 수정도 문서에 나타난다. 출처: https://cran.r-project.org/web/packages/metRology/index.html (변경 기록 연결). [제안] 0.9-29-2를 버전 고정 후보로 두고 음의 상관을 가진 2변량 선형 모형을 회귀시험에 반드시 넣는다. 오래된 버전을 최신 버전과 혼용 금지. 이번에 해당 버그를 재현한 것은 아니다.

NIST Uncertainty Machine의 Gauge 예제는 6개 입력으로 게이지 길이 보정을 계산한다. 예제: https://uncertainty.nist.gov/?example=Gauge ; 도구: https://uncertainty.nist.gov/ . 모델:

$$
L=l_S+d-l_S(\Delta\alpha\,\theta+\alpha_S\Delta\theta).
$$

$l_S$는 표준 길이, $d$는 측정 길이 차이, $\Delta\alpha$와 $\alpha_S$는 선팽창계수 차이와 표준의 계수(K⁻¹), $\theta$와 $\Delta\theta$는 온도 편차와 차이(K), 출력 $L$은 입력 길이와 동일한 단위 U. 선형화 및 Monte Carlo 결과를 비교할 수 있다. 이 예제는 관측된 실제 장치의 GR&R 분산 추정이 아니라 주어진 입력 불확도의 전파 시험이다. 문헌: Lafarge, Thomas 및 Possolo, Antonio(2015), NCSLI Measure 10(3), 20–27; 사용자 매뉴얼 https://www.nist.gov/publications/uncertainty-machine-users-manual . 별도 라이선스가 명시된 배포 스크립트 파일과 원 반복 관측 not found.

## 3. 독립 참조·파괴시험·개입 공개 데이터: 직접 GR&R 이외의 검증 자산

### 3.1 BIPM KCDB: 참조값도 불확도를 갖는다는 시험

BIPM KCDB는 국가측정표준기관 간 비교 결과 접근점이다. https://www.bipm.org/en/cipm-mra/kcdb . 웹 보고서 표를 다운로드하고 비교 ID와 버전을 기록한다. BIPM 웹 기본 권리는 별도 표시가 없는 자료에 CC BY 4.0이며 제3자 자료를 예외로 한다. https://www.bipm.org/en/copyright . KCDB API는 CMC 접근을 위한 인터페이스로, 각 비교 연구의 모든 원시 반복값을 제공한다는 근거 not found. https://www.bipm.org/en/cipm-mra/kcdb-api .

| 비교 자산 | 규모/획득 | 검증할 수 있는 것 | 제약·결함 |
|---|---|---|---|
| APMP.L-K2 길이 게이지 | 200, 250, 500 mm의 3개 블록; https://www.bipm.org/kcdb/comparison?id=1365 | 비교 참조값, 시간 변화 적합, 기관별 차이와 포함불확도 | 합의 참조값 산출에 해당 기관이 포함되면 독립이 아님. raw 반복/작업자/장치 serial/원자료 바이트 not found |
| APMP.L-K1.N01 | Kang 등, CIPM MRA reports (2026), 04004; 짧은 블록 18개, 긴 블록 400 및 500 mm 2개, 긴 블록 10개 실험실 결과 비교; https://www.bipm.org/en/d/-apmp-l-k1-n01 | 시간에 따라 달라지는 표준, 기관 비교·이상치 처리, 불확도를 포함한 평가 | 긴 블록에서 10기관 중 4개가 절대 En>1로 보고되고 2개 결과 제외, 짧은 블록은 절대 En<1로 보고. 참조값 변경 및 제외 기준을 데이터 버전으로 보존. 개별 원시 반복 및 시설별 생산 손실 not found |

위 수치는 공개 보고서 설명·메타데이터에서 확인한 값이며, 모든 PDF 표를 재추출하여 독립 계산한 결과는 아니다. 라이선스는 BIPM 일반 정책과 비교별 표시를 함께 확인한다.

참조와 차이의 평가 예(해당 비교의 참조 산출 조건을 따를 것):

$$
D_i=x_i-x_R,\quad
u_D^2=u_i^2+u_R^2-2\operatorname{cov}(x_i,x_R),\quad
E_n=D_i/U_D .
$$

$x_i,x_R,D_i$는 길이 단위 U, $u_i,u_R,u_D$는 표준불확도 U, $U_D=k u_D$는 확장불확도 U, $E_n$은 무차원. APMP.L-K2의 적합형 참조에서 제시되는 $U_D=2\sqrt{u_i^2-u_R^2+u_A^2}$와 같은 형태는 참조값과의 상관 및 추가 성분 $u_A$를 고려한 해당 연구의 식이지 모든 참조 비교의 범용식이 아니다. 출처: https://www.bipm.org/kcdb/comparison?id=1365 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

[제안] 생산품을 참조기로 재검사할 때 참조기 결과의 표준불확도, 교정계보 및 시험장치와의 공통 입력/공분산을 보존한다. 같은 기기의 자기교정값이나 같은 측정들로 만든 합의평균을 독립 ground truth로 등록하지 않는다.

### 3.2 공개 교정 방법 비교 — 강우량 측정

Bokjin Jang(2026), Mendeley Data v5, https://doi.org/10.17632/czzzth6z26.5 ; https://data.mendeley.com/datasets/czzzth6z26/5 . 데이터 카탈로그상 CC BY 4.0. 388 KB XLSX와 828 KB ZIP. 공개 설명에 따르면 수동 뷰렛 방식과 PRC-20AP 교정 장치를 5개 강우강도 10, 20, 30, 50, 100 mm/h에서 비교하고 각 조건 15회, 명목 물량 20 mm 조건을 사용한다. 설계대로라면 2×5×15=150회이다. 파일 원시 행 수가 정확히 150인지, 결측 여부, serial/operator/실제 측정순서, 독립 추적가능 참조의 성적서, 정비 시간은 not found. 카탈로그 정보를 확인했으나 원 XLSX를 열어 모든 값을 재계산하지는 못했다.

[제안] 저·고 강도별 잔차 및 반복 산포를 따로 비교하는 이분산 테스트의 사례로만 사용한다. 강우계의 오차 수치를 반도체 계측기의 분산 기본값에 이식하지 않는다. 두 교정 절차가 같은 물리량에 접근한다는 실험설계와 조건 ID를 활용하고, 교정 방법 비교가 생산설비 정비 개입과 동등하다는 주장은 하지 않는다.

### 3.3 파괴시험에서 진짜 재료 변동과 시험 오차가 섞이는 공개 사례

Cheng 등(2023), Environmental Earth Sciences 82:509, 국제 암석 압축 round-robin 연구. https://doi.org/10.1007/s12665-023-11173-x ; https://link.springer.com/article/10.1007/s12665-023-11173-x . 중앙에서 배포한 5종 암석 블록으로 각 실험실이 현지에서 시편을 준비한 구조다. 같은 물체를 여러 번 파괴시험할 수 없다. 장치의 하중·변위 측정 방법, 시스템 compliance 보정, 실제 변형률 속도의 차이가 보고되어 있다. 예를 들어 USGS의 강성이 큰 Carrara marble 조건에서 변위 보정이 최대 약 70%, 실제 strain-rate 조건 차이가 약 2배로 나타날 수 있다는 논의가 있다. 해당 사례의 수치이지 모든 시험의 오차율이 아니다.

| 원자료/보조 자료 | 획득/권리/규모 | 확인할 수 있는 것 / 한계 |
|---|---|---|
| USGS Lockner(2023) rock compression 자료 | https://doi.org/10.5066/P9WUM58E ; https://data.usgs.gov/datacatalog/data/USGS%3A649c90aed34ef77fcb03a9db ; 미국 public-domain 표시 http://www.usa.gov/publicdomain/label/1.0/ ; 파일별 크기 및 원행 수 not found | 실측 변위·하중 등 파괴 실험의 물리곡선과 장치 영향을 비교하는 후보. 원자료 전체 다운로드/피팅은 미실행 |
| RUB 실험실 공개 자료 | 연구가 연결하는 https://doi.org/10.5281/zenodo.8134941 ; 해당 DOI 데이터의 독립 접근 및 파일 크기/라이선스 not found | 연결되는 데이터가 실제 존재하는지 재확인 필요. 참조 완성 전 자동 채택 금지 |
| Pérez-Rey 등(2024), Rock Mechanics and Rock Engineering 57, 3617–3634 | https://doi.org/10.1007/s00603-023-03751-z ; 4개 실험실, 2개 암석, 51회 시험. 논문 접근 가능, 원자료 요청 방식; 공개 다운로드 및 데이터 라이선스 not found | 반복 시편의 편차와 실험실 차이 검토. 자동 회귀용 원자료로는 부적합 |
| Joesbury 등(2025), Composites Part A 188:108561 | https://doi.org/10.1016/j.compositesa.2024.108561 ; https://www.sciencedirect.com/science/article/pii/S1359835X24005591 ; 12개 참가자, 2개 재료, 3개 온도/속도 조건, 5개 참가자 확장시험. 원 ASTM 보고서 접근 요청; 원자료 공개 다운로드·라이선스 not found | 문서상의 repeatability CV 6.06–15.08%, reproducibility CV 12.37–32.37%; CV 분모는 평균으로 GR&R study variation과 다름. 66개 결과 중 12개 잠재적 불일치 결과 제외 및 반복 5회 미만 사례 제외가 보고됨. 원자료 없이는 제외의 효과 독립 검산 불가 |

[조건/논쟁] 파괴시험에서 서로 다른 시편을 동일 부품의 반복으로 처리하면 실제 시편 간 차이가 오차에 포함될 수 있다. De Mast, J. 및 Trip, A.(2005), Journal of Quality Technology 37(1), 40–49, https://doi.org/10.1080/00224065.2005.11980299 ; https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf . 위 공개 실험은 바로 이 한계를 시험하기 위한 자료로 쓰되 순수 gauge 분산의 참값을 제공한다고 말하지 않는다. 실제 원암석 블록과 시편 방향·위치·실험실별 준비 조건이 필요한 이유다.

### 3.4 블라인드 챌린지와 멀티모달 참조: AM-Bench

[문서 확인] NIST AM-Bench는 적층 제조에 관한 측정과 계산의 비교 벤치마크로, 문제·데이터·결과를 분리하여 공개한다. 2018, 2022, 2025 프로그램이 있다. https://www.nist.gov/ambench ; https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance ; https://www.nist.gov/ambench/am-bench-data-management-systems .

| 자산 | 규모/획득/라이선스 | 이 질문과의 연결 및 한계 |
|---|---|---|
| AMB2025-01 answer key, Zuback, Habib, Iams, Levine (2025 연구, 카탈로그 2026-02-10 게시) | DOI https://doi.org/10.18434/mds2-4026 ; https://www.nist.gov/data-publications/answer-key-am-bench-amb2025-01-challenge-problems-laser-powder-bed-fusion-3d ; 직접 XLSX 12.2 kB https://data.nist.gov/od/ds/mds2-4026/AMB2025-01_AnswerKey.xlsx ; README 3.19 kB, PDF 699 kB. 카탈로그 라이선스 https://www.nist.gov/open/license | 동일 제출 양식의 답안 공개, 열처리 1150°C/1 h 등 알려진 공정조건과 결과. 문제-답안 분리 운영 참고. 이미 답안 공개이므로 실제로 미지의 검증이 아님; 작업자 GR&R 및 검사기 정비 용량효과는 not found |
| AM-Bench 2022 IN718 serial section EBSD + XRCT, 공개 데이터(2024) | https://doi.org/10.18434/mds2-2767 ; https://catalog.data.gov/dataset/am-bench-2022-in718-serial-sectioning-and-x-ray-computed-tomography-measurement-data ; NIST 데이터 라이선스, 바이트 규모 not found | 약 2.5 mm leg부터 baseplate의 관심 구역 공간 정합된 서로 다른 방법 측정. 방법 차이/참조 공간 대응 검증. 측정 분해능과 등록오차를 별도로 검증해야 함. 독립 operator×part 반복 설계는 아님 |

대규모 AM-Bench 자산은 일부 1 TB를 넘을 수 있고 접근 방식이 서로 다르다. NIST 데이터 목록과 연결 상태를 확인: https://www.nist.gov/ambench/benchmark-test-data . 이 두 개별 파일에 1 TB라는 값을 부여하지 않는다. 이 보고서는 답안과 메타데이터를 확인했으나 3D 원시 볼륨을 모두 내려받아 비교하지는 않았다.

직접적인 제조 GR&R 전용 공개 경쟁/리더보드 중 작업자·부품·장치·정비 개입과 독립 참조값을 동시에 갖추고 숨겨진 분산성분을 평가하는 것은 not found. AM-Bench는 운영 방식과 독립 데이터 참조의 유사 사례이지 GR&R competition이 아니다. [제안] 이미 공개된 답안은 계산 재현용으로 쓰고, 실제 블라인드 검증은 새 합성 seed, 별도 물리 측정, 답안 저장소 접근 제한으로 수행한다.

### 3.5 논문 재현 패키지와 구간 추정

Celano(2022), Quality and Reliability Engineering International 38, 3404–3421, https://doi.org/10.1002/qre.3137 ; https://onlinelibrary.wiley.com/doi/full/10.1002/qre.3137 ; 대학 공개 원고 https://www.iris.unict.it/handle/20.500.11769/530940 (386.11 kB). GR&R 지표의 generalized/부트스트랩 신뢰구간 비교를 위한 논문. 데이터 가용성 표에는 기존 AIAG 90개 관측이 포함되므로 새로운 독립 실험 데이터로 세지 않는다. 논문 라이선스 공개 저장소의 표시와 원 AIAG 자료의 재배포 권리는 구분한다. 독립 실행 가능한 전체 스크립트·난수 seed·실험 원자료 파일 not found. 출판사 페이지 직접 열기는 제한되었고 공개 원고 텍스트/색인에서 확인한 범위이며, PDF 페이지 이미지 확인은 실패했다. 따라서 표 전체의 구간 수치를 재현했다고 주장하지 않는다.

[제안] CI 알고리즘은 기존 90개 입력을 고정하되 bootstrap resampling 단위가 단순 행인지 계층인지, 원 모형과 재표집 모형이 같은지를 검사한다. 논문의 보고 수치와 맞는 것만으로 모든 분산 조합에서 신뢰수준을 보장하지 않는다.

## 4. 데이터와 계산기의 공통 입출력 계약

### 4.1 검사 전에 주어진 것과 검사 후 숨겨야 할 것을 구분

ASQ 반복성은 같은 부품·같은 작업자·같은 장치에서 반복한 산포, 작업자 변경에 따른 재현성은 제조 GR&R의 관점이다. NIST는 측정 조건 변화와 시간 효과를 별도로 특성화한다. https://asq.org/quality-resources/gage-repeatability ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc42.htm . [제안] 다음 입력 스키마를 최소 계약으로 한다.

| 필드 | 정책이 검사 전에 접근 가능한 정보 | 관측 후/검증 전용 정보 | 공개 자료에서 확보한 것 |
|---|---|---|---|
| part_id, lot_id, site_id, location_id | 선정 부품/시편과 예정 위치 | 독립 참조의 실제 대응 ID, 잠재 물리값 | tablet의 tablet/size/position; MPC61 wafer; 암석 종류/시편 준비 |
| operator_id, instrument_id | 예정 인력·장치·작업지시·사용 자격 | 실제 사용 장치·작업자·이탈 기록 | tablet 작업자, MPC61 probe 및 작업자 코드, SiRstv 장치 |
| replicate_id, planned_order, block | 예정 반복, 랜덤화표, block, 동일 물체 여부 | actual_order, 타임스탬프, 반복 실패·파괴·재장착 | tablet replicate/day, MPC61 일자 및 occasion 요약. 완전 실제 순서 not found |
| calibration_id, correction_version | 검사 시점에 이미 유효한 성적서, 기준값/불확도, 범위·분해능 | as-found/as-left, 조정 후 새 성적서, 참조기 측정과 불확도 | juice의 REF 및 DRX, KCDB 비교 참조/불확도. 공장 장치별 전체 교정 원장 not found |
| reading, unit, environment | 예정 측정량·단위·환경 범위 | raw_reading, corrected_reading, 환경 실측 | tablet의 온도·습도·조도·두께, juice 단위 주의, MPC61 온도 |
| intervention_id, actual_time, duration | 예정 정책/정비 및 예약 자원 | 실제 개입, 정비 조치, 자원점유·회복, 독립 결과 | AM-Bench 공정조건·강우 교정방법 비교; 완전 생산·정비 로그 not found |

데이터 필드 출처: https://search.r-project.org/CRAN/refmans/industRial/html/tablet_thickness.html ; https://search.r-project.org/CRAN/refmans/industRial/html/juice_drymatter.html ; https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/strd/anova/SiRstv.html ; https://www.bipm.org/en/cipm-mra/kcdb ; https://doi.org/10.1007/s12665-023-11173-x ; https://doi.org/10.18434/mds2-4026 ; https://doi.org/10.17632/czzzth6z26.5 .

각 필드에는 available_at을 둔다. 출처에 없는 열을 합성으로 채울 때 imputed/synthetic/not_recorded를 명시하고 실측처럼 보이지 않게 한다. 검사 전 물리 상태 X와 계측기가 반환하는 Y, 독립 참조 R을 별도로 유지하며, 반복 시 X를 새로 뽑는 오류를 막는다. 제품의 실제 물리 상태가 변하는 검사라면 명시적인 상태전이를 둔다.

### 4.2 교차형 랜덤효과 ANOVA: 출력 정답 정의

[확립, 가정 조건부] 안정된 부품 i=1…a, 작업자 j=1…b, 반복 k=1…r의 균형 완전 교차 데이터:

$$
X_i=\mu+P_i,\qquad Y_{ijk}=X_i+O_j+I_{ij}+e_{ijk}.
$$

독립 평균 0 효과 P,O,I,e의 분산은 $\sigma_P^2,\sigma_O^2,\sigma_{PO}^2,\sigma_e^2$이다. P는 물리적 부품 간 차이, O는 작업자 간 차이, I는 부품×작업자 효과, e는 셀 내부 반복 잔차. 측정값·효과·SD 단위 U, 분산 및 SS/MS 단위 U². 한 장치 고정일 때의 기준 모형이며 장치가 바뀌면 장치·교호작용을 별도 모델링해야 한다. 정규성과 독립성 등 가정은 CI/F 검정에서 명시한다. 출처: https://www.ibisuva.nl/uploads/2005-demast-gauge.pdf ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ .

| 효과 | df | 기대 평균제곱 E(MS) | 원시 모멘트 추정치 |
|---|---:|---|---|
| P | a−1 | σe²+rσPO²+brσP² | (MSP−MSPO)/(br) |
| O | b−1 | σe²+rσPO²+arσO² | (MSO−MSPO)/(ar) |
| PO | (a−1)(b−1) | σe²+rσPO² | (MSPO−MSe)/r |
| e | ab(r−1) | σe² | MSe |

$MS=SS/df$; $N=abr$. 점으로 표시한 첨자는 그 축에 대한 평균이다.

$$
SS_P=br\sum_i(\bar y_{i..}-\bar y_{...})^2,\quad
SS_O=ar\sum_j(\bar y_{.j.}-\bar y_{...})^2,
$$
$$
SS_{PO}=r\sum_{ij}(\bar y_{ij.}-\bar y_{i..}-\bar y_{.j.}+\bar y_{...})^2,\quad
SS_e=\sum_{ijk}(y_{ijk}-\bar y_{ij.})^2 .
$$

완전 랜덤효과 F 분모는 주효과 P/O에 MSPO, 상호작용에 MSe이다. 완전 균형과 a,b,r≥2를 전제로 한다. 출처는 위 교차형 Minitab 공식 및 De Mast & Trip(2005).

### 4.3 내포형/파괴형: 구조적 한계 자체를 정답으로 삼기

[확립, 가정 조건부] 작업자 j에게 다른 a개 부품이 무작위 배정되고 각각 같은 물체를 r번 측정할 수 있다면:

$$
Y_{jik}=\mu+O_j+P_{i(j)}+e_{jik}.
$$

| 효과 | df | 기대 MS | 분산 추정 |
|---|---:|---|---|
| O | b−1 | σe²+rσP(O)²+arσO² | (MSO−MSP(O))/(ar) |
| P(O) | b(a−1) | σe²+rσP(O)² | (MSP(O)−MSe)/r |
| e | ab(r−1) | σe² | MSe |

N=bar. O가 다른 모집단 부품을 전담할 경우 작업자 차이를 인과적으로 확정할 수 없다. 부품×작업자의 상호작용은 별도 식별 불가. 출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/methods-and-formulas/gage-r-r-table/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/before-you-start/data-considerations/ .

[조건/논쟁] 파괴 측정에서 로트 l의 서로 다른 시편을 작업자가 한 번씩만 시험하면

$$
Y_{ljk}=\mu+B_l+O_j+W_{ljk}+e_{ljk}
$$

$B_l$은 로트의 물리 변동, $W_{ljk}$는 개별 시편의 물리 변동, $e_{ljk}$는 시험 오차. 시편이 한 번만 관측되면 두 항의 공분산 구조가 모두 항등행렬이 되어 $\sigma_W^2+\sigma_e^2$만 식별할 수 있다. 같은 로트라는 이유로 $\sigma_W^2=0$이라 가정하지 않는다. 독립 비파괴 참조, 균질성 실험 또는 추가 설계가 필요하다. https://doi.org/10.1080/00224065.2005.11980299 ; 실제 반례 https://doi.org/10.1007/s12665-023-11173-x .

### 4.4 퍼센트와 수락 기준: 분모가 다른 결과를 하나의 숫자로 합치지 않는다

$V_G=\sigma_e^2+\sigma_O^2+\sigma_{PO}^2$, $V_T=V_G+\sigma_P^2$, $\sigma_G=\sqrt{V_G}$, $\sigma_T=\sqrt{V_T}$. 공차 폭 $T=USL-LSL$ (U), 독립 공정 표준편차 $\sigma_{\rm process}$ (U), study multiplier $k_s$ (무차원, 흔히 6).

$$
\%\mathrm{Contribution}=100 V_G/V_T,\qquad
\%\mathrm{StudyVar}=100\sigma_G/\sigma_T,
$$
$$
\%\mathrm{Tolerance}=100 k_s\sigma_G/T,\qquad
\%\mathrm{Process}=100\sigma_G/\sigma_{\rm process},
$$
$$
ndc=\left\lfloor1.41\,\sigma_P/\sigma_G\right\rfloor .
$$

분모가 0 또는 공차 미정이면 NA/정의 불가를 출력한다. ndc의 하한 표시 정책과 무한대 처리 등은 도구별로 별도 기록한다. GR&R 10/30% 관행은 SD 기반 지표에서 10% 미만 양호, 10–30%는 용도/비용에 따라 조건부, 30% 초과 개선 필요라는 판정이고, 분산 기여율 기준으로는 1%, 9%가 대응한다. ndc≥5 역시 산업 관행이다. 보편적인 합격 규격이나 법적 요구가 아니다. 출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/using-the-number-of-distinct-categories-in-a-gage-r-r-study/ ; https://www.aiag.org/training-and-resources/manuals/details/MSA-4 .

AIAG 유료 본문 직접 열람은 not found. ASQ 정의는 모델 선택에 사용하고 산업 수락선의 출처는 구별한다. https://asq.org/quality-resources/gage-repeatability . tablet의 38.38% StudyVar와 15.33% Tolerance가 서로 다른 판정을 낼 수 있는 이유는 바로 분모 차이이다. https://j-ramalho.github.io/industRial/MSA.html . 제품 크기나 선별 표본의 범위를 바꿔 GR&R 비율이 좋아져도 계측기 자체가 개선되었다고 해석하지 않는다.

### 4.5 비일정 오차, 독립 참조 및 불확도

[확립/조건부] 관측값에서 참조를 뺀 차이 $d_i=Y_i-R_i$는 Y와 R의 합성 오차를 포함한다.

$$
\bar d=\frac1n\sum_i d_i,\quad
s_d^2=\frac{\sum_i(d_i-\bar d)^2}{n-1},\quad
\operatorname{var}(d)=\operatorname{var}(Y)+\operatorname{var}(R)-2\operatorname{cov}(Y,R)
$$

마지막 식은 동일 대응 단위 또는 그 오차의 변동을 대상으로 한다. $n$은 대응 쌍 수, $\bar d,s_d$는 U, $s_d^2$는 U². 참조의 오차가 무시 가능하거나 독립이고 알려진 경우에만 Y의 분산을 따로 추정할 수 있다. juice 데이터에서는 참조 자체의 불확도 not found이므로 차이만 검증한다. https://search.r-project.org/CRAN/refmans/industRial/html/juice_drymatter.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

측정 결과 $z=f(q_1,\ldots,q_m)$에 대해 GUM 선형 근사:

$$
u_c^2(z)=\mathbf g^\mathsf T\Sigma\mathbf g,\qquad
g_h=\partial f/\partial q_h,\quad U_z=k u_c(z).
$$

$q_h$는 각기 단위를 가진 입력, $\Sigma_{hl}$은 입력 공분산(단위 q_h×q_l), $g_h$는 출력 단위/입력 단위, $u_c,U_z$는 출력 단위 U, k는 무차원 포함인자. 불확도 전파 식과 GR&R 분산은 서로 다른 질문을 다룬다. 동일 오차 성분을 GR&R 추정값과 별도 calibration uncertainty로 중복 계산하지 않는다. 출처: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://uncertainty.nist.gov/ .

[제안] 비등분산 대안은 $e|x,g,t \sim N(0,s(x,g,t)^2)$, x는 측정량 수준(U), g 장치 ID, t 시간/상태, s는 U인 조건부 SD. 계측 범위별 반복 잔차의 SD·표준화 잔차와 참조 차이를 검증하고, 온도와 위치를 혼동하지 않는다. 이 함수의 보편적인 계수 범위는 not found. tablet 크기별·juice 조건별·강우량 강도별로 적용 가능하되 서로 다른 데이터의 숫자를 한 장치로 외삽하지 않는다. 근거: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://j-ramalho.github.io/industRial/MSA.html ; https://doi.org/10.17632/czzzth6z26.5 .

## 5. 블라인드 합성, 실측 반복, 교락 거부를 위한 최소 정답 세트

### 5.1 정확히 알려진 분산성분을 되찾는 직교 fixture

[직접 검산/제안] 이번 채팅에서 4부품×3작업자×2회 반복의 24행 직교 합성 입력을 구성하여 별도 계산 함수로 검산했다. 통계적 무작위 표본이 아니라 ANOVA 기대 MS의 목표값을 정확히 실현하도록 만든 수학적 fixture이다. 운영상의 블라인드 연구를 이번에 실제 진행한 것은 아니다. 목표: 부품 4, 작업자 1, 상호작용 .25, 반복 .5 (모두 U²). 기대 MS: 25,9,1,.5. 다음은 입력과 독립 계산 함수(배열의 축 part, operator, replicate):

    import numpy as np
    def fit_cross(y):
        a,b,r=y.shape
        grand=y.mean()
        p=y.mean(axis=(1,2))
        o=y.mean(axis=(0,2))
        c=y.mean(axis=2)
        ss=np.array([
            b*r*np.sum((p-grand)**2),
            a*r*np.sum((o-grand)**2),
            r*np.sum((c-p[:,None]-o[None,:]+grand)**2),
            np.sum((y-c[:,:,None])**2)])
        ms=ss/np.array([a-1,b-1,(a-1)*(b-1),a*b*(r-1)])
        P,O,I,E=ms
        return ss,ms,np.array([(P-I)/(b*r),(O-I)/(a*r),(I-E)/r,E])

    a,b,r=4,3,2
    p=np.array([-3,-1,1,3],float); p/=np.linalg.norm(p)
    o=np.array([-1,0,1],float); o/=np.linalg.norm(o)
    y=(100
       +np.sqrt(25*(a-1)/(b*r))*p[:,None,None]
       +np.sqrt(9*(b-1)/(a*r))*o[None,:,None]
       +np.sqrt((a-1)*(b-1)/r)*p[:,None,None]*o[None,:,None]
       +np.array([-.5,.5])[None,None,:])
    ss,ms,v=fit_cross(y)
    np.testing.assert_allclose(ss,[75,18,6,6])
    np.testing.assert_allclose(ms,[25,9,1,.5])
    np.testing.assert_allclose(v,[4,1,.25,.5])

[직접 검산] 이 입력으로 복원된 값:

| 항 | 결과 |
|---|---:|
| SS P,O,PO,e | 75,18,6,6 |
| df P,O,PO,e | 3,2,6,12 |
| MS P,O,PO,e | 25,9,1,.5 |
| 분산 P,O,PO,e | 4,1,.25,.5 U² |
| V_G / V_T | 1.75 / 5.75 U² |
| %Contribution | 30.4347826% |
| %StudyVar | 55.167728% |
| %Tolerance (자체 시험 규격폭 T=20 U, 6σ) | 39.68627% |
| ndc | 2 |

이 값들은 본 보고서의 합성 입력과 수학식에 따른 계산값으로 산업 실측 또는 표준의 권고 분산이 아니다. 참조 식: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ .

[직접 검산] 정상적인 내포형 3작업자×각각 4개 고유 부품×2반복, 24행 입력도 구성했다. 배열 축은 operator, part-within-operator, replicate.

    z=(100
       +np.sqrt(16.5*(b-1)/(a*r))*o[:,None,None]
       +np.sqrt(8.5*(a-1)/r)*p[None,:,None]
       +np.array([-.5,.5])[None,None,:])
    grand=z.mean()
    m=z.mean(axis=(1,2))
    c=z.mean(axis=2)
    MSO=a*r*np.sum((m-grand)**2)/(b-1)
    MSP=r*np.sum((c-m[:,None])**2)/(b*(a-1))
    MSE=np.sum((z-c[:,:,None])**2)/(b*a*(r-1))
    np.testing.assert_allclose([MSO,MSP,MSE],[16.5,8.5,.5])
    np.testing.assert_allclose([(MSP-MSE)/r,(MSO-MSP)/(a*r),MSE],
                               [4,1,.5])

이 역시 정확한 EMS fixture일 뿐, 정당한 랜덤 배정이 현실에서 실제로 시행됐다는 증거는 아니다. 내포형 공식을 따름: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/nested-gage-r-r-study/methods-and-formulas/gage-r-r-table/ .

### 5.2 진짜 랜덤 블라인드 시험은 별도로 수행

[제안] 정답 생성부와 추정부를 분리한다. 생성부는 (1) part/operator/instrument/interaction별 고유 난수 효과를 먼저 생성하고 같은 ID에서 유지, (2) replicate마다 새로운 잔차, (3) 무작위 planned_order 및 actual_order, (4) 교정 상태와 조건을 저장한다. 숨겨진 truth.json에는 모집단 분산, 생성된 효과, seed, 실제 물리값 X, 참조 모델의 불확도를 기록한다. 분석부에는 study.csv와 공개 schema만 제공한다. 실제 랜덤 표본에서는 추정값이 모집단 참값에 정확히 일치할 필요가 없으므로 반복 실험의 평균·오차·포함률을 평가한다.

$$
bias(\hat v)=M^{-1}\sum_{s=1}^M(\hat v_s-v),\quad
RMSE(\hat v)=\sqrt{M^{-1}\sum_{s=1}^M(\hat v_s-v)^2},
$$
$$
\widehat c=M^{-1}\sum_{s=1}^M1\{L_s\leq v\leq U_s\},\quad
SE(\widehat c)\simeq\sqrt{\widehat c(1-\widehat c)/M}.
$$

M은 독립 모의 연구 수, v는 분산 U², bias와 RMSE도 U², c와 SE는 무차원 비율. 95% 구간의 목표 포함률과 Monte Carlo 표준오차를 함께 보고, v=0이면 상대오차 대신 절대오차와 경계 처리 정책을 쓴다. 이러한 구간 추론의 필요성은 Celano(2022) https://doi.org/10.1002/qre.3137 및 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X049/webgpt.md 의 합성 실험을 참고한다. 기존 연구의 1,000회 Monte Carlo를 이번에 반복하지 않았다. 새 블라인드 대규모 실험도 이번에는 미실행이다.

[제안] 최초 수락 시험의 예는 M=1,000으로 두고, 계산된 bias와 CI를 함께 보며 사전에 확정한 허용범위(예: 양의 성분에 대한 평균 편향 10% 이내, 극소/0 성분은 절대 기준)를 적용한다. M 및 10%는 이 보고서의 운영 제안이지 AIAG의 합격 기준이 아니다. 위 기준이 작은 작업자 표본에서 적절한지는 별도 power/정밀도 연구가 필요하다.

### 5.3 교락과 불완전한 설계를 데이터 적재 단계에서 거부

[확립/제안] 랜덤효과의 공분산 행렬이 서로 동일하면 두 분산성분의 합만 식별된다. 측정 n,m에 대한 $K_P[n,m]=1\{p_n=p_m\}$, $K_O[n,m]=1\{o_n=o_m\}$, $K_{PO}=K_P\circ K_O$ (요소별 곱), $K_e=I_N$. $V=\sum_h v_h K_h$에서 서로 다른 v를 추정하려면 해당 kernel이 구별 가능해야 한다. REML에서는 고정효과 X의 열공간을 제거한 $Q^TK_hQ$를 검사할 수 있다(Q의 열은 X에 직교하는 공간의 기저). 각 대칭 kernel의 상삼각을 벡터로 만들어 열로 쌓은 행렬의 rank와 singular values를 검사한다. 단위는 kernel 무차원, V와 v는 U². 순위가 충분해도 유한 표본 정밀도 또는 무작위 배정의 인과성이 보장되지는 않는다. 배경: https://www.statsmodels.org/stable/mixed_linear.html ; https://doi.org/10.18637/jss.v067.i01 ; 파괴검사 https://doi.org/10.1080/00224065.2005.11980299 .

| 설계 반례 | 기대 판정(수학적으로 유도한 계약) |
|---|---|
| 4×3×2 완전 교차 | P,O,PO,e 네 kernel 구별, 정확 fixture 복원 |
| 한 부품에 정확히 한 작업자, 작업자마다 그 한 부품만 담당 | KP=KO=KPO, e를 포함해 rank≤2. 부품·작업자·상호작용 별도 분산 거부 |
| 완전 교차이나 셀마다 1회 | KPO=I, 상호작용/반복 별도 추정 거부 |
| 여러 부품의 정상 내포형, 각 부품 반복 | KPO=KP, P(O),O,e의 3항 모형만 평가; 교차 상호작용 추가 금지 |
| 작업자마다 전담 계측기 | KO=KG, 둘의 효과 별도 추정 거부 |
| 서로 다른 로트에 작업자 고정 | 명목 랜덤 모형 rank가 충분해도 실제 배정 교락 가능; 독립 작업자 효과의 인과 해석 거부 |
| 파괴 시편마다 측정 한 번 | Kcoupon=I, coupon 변동과 순수 반복오차의 합만 허용 |
| 측정 순서가 곧 작업자/일자 | drift와 작업자 혼동 가능; 원 시간/랜덤화표 없으면 별도 인과 주장 금지 |

실행 가능한 최소 구조 진단(이번 문서의 제안 코드; 기존 보고서가 rank 시험을 실행한 바 있지만 이 확장 버전은 실제 실행하지 않음):

    def kernel_rank(part,operator,instrument=None,X=None,interaction=True):
        p=np.asarray(part); o=np.asarray(operator); n=len(p)
        kp=(p[:,None]==p[None,:]).astype(float)
        ko=(o[:,None]==o[None,:]).astype(float)
        ks=[kp,ko]+([kp*ko] if interaction else [])
        if instrument is not None:
            g=np.asarray(instrument)
            ks.append((g[:,None]==g[None,:]).astype(float))
        ks.append(np.eye(n))
        if X is not None:
            u,s,_=np.linalg.svd(np.asarray(X,float),full_matrices=True)
            rk=np.linalg.matrix_rank(X)
            Q=u[:,rk:]
            ks=[Q.T@K@Q for K in ks]
        tri=np.triu_indices(ks[0].shape[0])
        A=np.stack([K[tri] for K in ks],axis=1)
        return np.linalg.matrix_rank(A),np.linalg.svd(A,compute_uv=False)

큰 N에서는 N² 메모리의 직접 kernel 계산 대신 동일 그룹 교차표나 희소 설계/분산성분 정보를 활용한다(구현 제안). 파일 입수 시 중복 ID, 반복 부족, 결측, 부품 선택 방식, 실제 랜덤화 여부까지 검증한다. 숫자가 계산된다는 이유만으로 연구를 통과시키지 않는다.

### 5.4 실제 반복 연구의 검증에서 무엇을 합격이라고 할 것인가

[제안] 세 단계로 구별한다.

- 산술 재현: SiRstv의 인증 SS/F/SD, GageRnR 예제의 MS/F, 기존 MPC61의 공식 자료 재현. 이것은 동일 입력에 대한 계산 일치이며 실제 모집단 분산의 정확도는 아니다.
- 실측 모델 재현: tablet 675행과 VCA 반복 자료에서 원 저자 계산 및 별도 mixed model 비교. 원 저자와의 차이는 데이터 정제·모형·제약·추정법을 각각 확인한다.
- 독립 결과 검증: reference uncertainty와 독립 장치/방법을 기록한 juice·KCDB·AM-Bench 등에서 holdout lot의 참조 차이·예측구간을 평가한다. 실제 원 데이터에 참값이 없는 경우 진짜 작업자 모집단 분산을 복원했다는 주장은 금지한다.

출처: https://www.itl.nist.gov/div898/strd/anova/SiRstv_cv.html ; https://github.com/owodunni/GageRnR ; https://j-ramalho.github.io/industRial/MSA.html ; https://cran.r-project.org/web/packages/VCA/refman/VCA.html ; https://www.bipm.org/en/cipm-mra/kcdb ; https://doi.org/10.18434/mds2-2767 .

## 6. 검사·정비 개입의 별도 원장 — 공개 자료로 검증할 수 없는 부분

[제안] 검사기와 공정 설비를 서로 다른 자원 및 상태로 관리한다. 계측기 교정/조정은 다음 관측의 편향·분산에, 공정 설비 정비는 이후 생산품의 분포에 영향을 줄 수 있다는 서로 다른 가설을 둔다. 이미 생산된 부품의 물리값을 검사 교정으로 덮어쓰지 않는다. 실제 유지보수 손실 시간, 검사시간, 참조 결과를 모두 포함한 공개 제조 GR&R 개입 데이터셋 및 처리량 개선효과의 실측 계수는 not found. 위에 확보한 AM-Bench 열처리 및 강우 교정 비교는 서로 다른 개입의 예이지 공장 정비의 생산능력 효과 측정이 아니다. https://doi.org/10.18434/mds2-4026 ; https://doi.org/10.17632/czzzth6z26.5 ; ASQ의 GR&R 활용 범위 https://asq.org/quality-resources/gage-repeatability .

자원 j의 계획 생산 가능 시간 H_j(초), 그 기간 내 실제 정비·검사로 자원이 점유된 구간 집합 $\mathcal D_{m,j},\mathcal D_{i,j}$로 다음 원장 항목을 별도 계산한다.

$$
A_j=1-\frac{|\mathcal D_{m,j}\cup\mathcal D_{i,j}|}{H_j},\quad
q_{\rm true}=\frac{N_{\rm independently\ good}}{H/3600}.
$$

구간 길이(초), A는 비율, $q_{\rm true}$는 독립 양품수/시간(h). $N$은 고유 생산품을 세고 검사 읽기 반복 수를 세지 않는다. 정비와 검사 시간 중복은 합집합으로 한 번만 센다. 계측기 독립 자원에서 진행되어 생산설비를 막지 않는 검사를 생산설비 직접 정지로 세지 않는다. H=0 또는 참조 표본 분모가 정의되지 않으면 NA.

독립 판정의 혼동행렬에서

$$
FAR=\frac{N(\text{accepted and reference-bad})}{N(\text{reference-bad})},\quad
FRR=\frac{N(\text{rejected and reference-good})}{N(\text{reference-good})}.
$$

여기서는 실제 reference-bad 중 오수락 비율, 실제 reference-good 중 오거부 비율로 분모를 명시했다. 참조 불확도 때문에 판정이 불분명한 부품은 uncertain으로 분리하고 그 수/비율도 보고한다. 검사 계획 변경의 효과를 비교할 때 정책이 선택한 검사품만 참조하면 선택 편향이 생길 수 있으므로 동일 사전 선정 참조 표본이나 사전 명시 가중치를 쓴다. 비용·가용시간·독립 양품률·관측 합격률을 별개 출력하고 paired seed 비교는 외생 사건을 맞춰 진행한다. 이 원장 식과 비용 우선순위는 자체 설계이며 공개 표준의 OEE 공식이나 실측 결과를 인용한 것이 아니다.

최소 labeled intervention 스키마:

| 변수 | 필수 기록 |
|---|---|
| intervention_id / arm / target_asset | 무개입, sham, 검사 반복/표본계획 변경, 교정(조정 없음), 장치 조정·수리, 공정 정비의 구분 |
| planned_start/end, actual_start/end, resource_ids | 실제 시간, 작업자·설비·치구 점유, 대기 및 중첩 |
| as_found / as_left / calibration_id | 장치 상태/편향·분산의 보정 전후, 측정조건과 방법 |
| part_id / reference_id / reference_uncertainty | 검사와 독립 참조의 동일 대상 매핑, 불확도, 참조 결과 가용 시각 |
| true_fault / true_value / observed_value | 합성에서만 숨겨진 참값, 실험실에서는 독립 기준 결과와 불확도로 대체 |
| holdout_lot / external_seed / policy_version | 공통 외생 조건, 독립 holdout 및 정책 버전 |
| capacity_loss / actual_output / cost | 직접 정지와 대기·후속 손실 구분, 동일 비용 중복 방지 |

이 필드를 모두 충족하는 원시 공개 실험은 not found. 따라서 데이터 등급 A–D를 활용한 단위검증을 먼저 시행하고, 실제 정비/검사 정책의 효과는 별도 공장 실험이 완료될 때까지 미검증으로 둔다.

## 7. 다운로드·버전·재현 계획 및 알려진 공백

[제안] 연구 라이브러리의 asset manifest에는 source_url, doi, acquired_at, bytes, sha256, license_code, license_data, license_evidence_url, redistributable, version, row_count, column_schema, unit_status, sampling_design, reference_kind, reference_uncertainty, labels_available_at, known_defects, expected_metrics, verification_level, runner_version, last_verified_at을 둔다.

저장소에는 허용되지 않은 원자료 복제 대신 링크/획득 스크립트/해시 및 파생 수치 계약을 기록한다. 공개 접근과 명시적 라이선스를 구별하고, 라이선스가 불명확하면 자동 재배포를 중단한다. NIST와 BIPM의 공식 권리 안내: https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications ; https://www.bipm.org/en/copyright . CRAN 패키지 라이선스: https://cran.r-project.org/package=industRial ; https://cran.r-project.org/package=VCA ; https://cran.r-project.org/package=metRology . 각 기관과 원저자의 제3자 자료 표시가 우선이다.

| 시험 순서 | 자산/입력 | 사전 고정 통과 조건(자체 제안) |
|---|---|---|
| D01 | SiRstv | SS/MS/F/SD 인증값과 수치 허용오차 내 일치, 원자료 단위 미확정 플래그 유지 |
| D02 | SmLs07 | 큰 오프셋에서 인증 SS/F 일치, 단순 차감으로 인한 상쇄 검출 |
| D03 | 24행 crossed와 24행 nested fixture | 정확 성분 복원, 축 순열과 ID 재명명 후 불변 |
| D04 | GageRnR 45개 값 | raw/clipped/pooled 구분, 음수 성분 보존, F 분모 일치 |
| D05 | tablet_thickness | 책의 L-size 225행 계산 재현 및 추가 day/position 모델의 별도 결과, 단위와 ID 추적 |
| D06 | VCA/기존 NIST | 다층 시간 성분, 문헌/반올림 차이 경고, raw vs summary 구별 |
| D07 | juice_drymatter/KCDB | 참조차의 분모/단위/공분산 검사, 단위 미확정 시 판정 유보 |
| D08 | metRology/Uncertainty Machine | 음의 공분산, 선형 vs 비선형 전파 검산 |
| D09 | destructive RRT | 동일 시편이 아닌 반복의 순수 계측 분산 추정 거부, 실험실/시편 교락 진단 |
| D10 | AM-Bench 방식의 신규 숨은 답안 | 공개 답안으로 학습한 시험과 신규 holdout 구분, 정비·검사 개입 평가 시 별도 자원 기록 |

D01 및 D03과 D04의 독립 계산은 이번 채팅에서 일부 직접 실행했다. D02, D05–D10은 후속 구현·검증 계약이며 이번에 통과했다는 의미가 아니다. 예제 수치를 계산한 Python은 TAKT 자체의 TS 모듈도, 독립된 물리 측정 실험도 아니다. R 실행 환경이 없어 R 패키지의 실제 데이터 내보내기와 적합을 수행하지 않았다. 일부 공개 PDF 페이지·DOI·XLSX의 원문 다운로드가 제한되어 메타데이터/공개 원문 텍스트를 활용했고, 원파일 전체 해시·파일 크기·별도 데이터 라이선스를 얻지 못한 경우 not found로 기록했다. 확인하지 않은 프로그램의 오류를 단정하지 않았다.

공백 요약:

| 필요한 증거 | 현재 상태 |
|---|---|
| 공장 내 동일 부품·복수 작업자·복수 장치·반복의 실제 측정 전체 및 교정 원장 | 부분 실측만 확보; 완전 통합 데이터 not found |
| 실제 측정 순서·블라인드 배정·누락 원인 | 대부분 not found |
| 독립 기준계측 성적서 및 참조 불확도 | KCDB 일부 불확도/참조, juice 비교값; 모든 GR&R 데이터에 대한 참조 성적서 not found |
| 실제 모집단의 참 분산성분 | 합성 fixture 및 모의 생성에서만 정확히 설정 가능; 실제 연구의 참 분산 not found |
| 공개 GR&R 전용 숨은 정답 경쟁/리더보드 | not found |
| 공개 검사·계측기 정비·공정설비 정비 개입의 독립 품질 및 생산능력 통합 로그 | not found |
| 보편적 비등분산 계수 및 반도체 계측기 정비 효과 크기 | not found |

자체 결정: 라이브러리의 등급 A–E, 시험 순서, 합성 fixture 분산과 규격폭, Monte Carlo 평가 기준 및 원장 스키마는 연구 목적에 맞추어 새로 정한 권고다. 사용자가 이를 확정했다는 의미는 아니다. 이 자료의 핵심 추가 가치는 기존 일반 보고서의 정답 계산과 별개로 **실측 tablet/juice, NIST의 인증 산술, 다른 구현체의 경계 사례, 불확도와 파괴검사의 공개 반례를 같은 라이브러리의 서로 다른 증거 등급으로 등록할 수 있게 한 것**이다.

## 8. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것

| 우리 사례에서 바뀌는 것 | 근거 URL |
|---|---|
| 숫자 계산 정답과 물리 계측 정답을 분리하고 StRD 인증 ANOVA를 자동 회귀에 추가 | https://www.itl.nist.gov/div898/strd/anova/SiRstv_cv.html ; https://www.itl.nist.gov/div898/strd/anova/SmLs07_cv.html |
| 기존 AIAG 예제에 실제 675행 tablet을 추가, 위치·일자·환경을 제품 변동과 구분 | https://search.r-project.org/CRAN/refmans/industRial/html/tablet_thickness.html ; https://j-ramalho.github.io/industRial/MSA.html |
| juice·KCDB 참조 차이 및 불확도를 검증하고 참조의 독립성/단위 미확정을 명시 | https://search.r-project.org/CRAN/refmans/industRial/html/juice_drymatter.html ; https://www.bipm.org/kcdb/comparison?id=1365 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| full_raw/clipped/pooled/REML을 분리하고 서로 다른 계산기와 비교 | https://github.com/owodunni/GageRnR ; https://cran.r-project.org/web/packages/VCA/refman/VCA.html ; https://doi.org/10.18637/jss.v067.i01 |
| GR&R 비율의 분모, 공차, ndc를 고정하고 수락 관행과 실험 계약을 구별 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ ; https://asq.org/quality-resources/gage-repeatability |
| 공분산·음의 상관과 비선형 불확도를 독립 회귀시험으로 등록 | https://cran.r-project.org/web/packages/metRology/index.html ; https://uncertainty.nist.gov/?example=Gauge |
| 설계 kernel이 동일한 작업자/부품/장치 및 파괴 시편의 순수 분산 추정 거부 | https://doi.org/10.1080/00224065.2005.11980299 ; https://doi.org/10.1007/s12665-023-11173-x ; https://doi.org/10.18637/jss.v067.i01 |
| 공개 답안 재현과 신규 블라인드 holdout 분리, 참조 장치·개입 라벨과 실제 결과를 독립 저장 | https://doi.org/10.18434/mds2-4026 ; https://doi.org/10.18434/mds2-2767 ; https://doi.org/10.17632/czzzth6z26.5 |
| 기존 NIST 데이터 수치 불일치를 지우지 않고 출처와 함께 보존 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm |
| 정비의 생산 용량 소비와 검사기의 관측 오차 감소를 별도 원장으로 관리; 실제 공장 통합 검증은 not found로 유지 | https://asq.org/quality-resources/gage-repeatability ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.18434/mds2-4026 (개입 기록의 유사 사례; 용량식은 자체 제안) |
