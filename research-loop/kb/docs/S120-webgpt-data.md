---
id: S120-webgpt-data
question_id: S120
domain: semiconductor-processes
source: webgpt-data
title: 최종 전기검사의 온도·접촉 오차와 오분류
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_FINAL_TEST 행의 공정 모델·실측 연결 한계
---
# S120 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S120 보완 연구 보고서 — 패키지 최종 전기시험 빈 배정의 공개 검증 자산

- 조사일: 2026-11-29 (한국 시간).
- 시각: 공개 데이터·벤치마크·오픈소스만. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S120/webgpt.md (master, 읽은 blob SHA 42f9cde41ebb3806c9b2b75809c1ee25818a9718). 선행본의 Healy 논문, JCGM, ILAC, NI, LM35A, BIPM 표준기 비교, Lee & Lee의 GaN 사례와 기본 구현 구조를 다시 조사하지 않고, 그 모델을 검증할 새로운 자료와 독립 실행 도구에 집중한다. 표준의 공식과 정의는 벤치마크 계약에 필요한 만큼만 인용한다.
- 전제: 시험대상 DUT의 조립 상태와 전기적 특성이 이미 존재하고, 정상적인 final test(FT)는 그 특성을 관측하여 출하·재시험·보류·폐기를 결정한다. 시험 중 열화가 생기는 경우에만 물리 상태전이가 추가된다. 실제 제품, 시험 프로그램, 계측기, 온도 범위와 고객 위험 한계는 주어지지 않았다.
- 표시: **확립** = 해당 자료에서 확인된 사실 또는 가정 아래의 수학적 귀결; **관행/사례** = 특정 도구/실험/벤치마크의 방법; **권고** = 우리 엔진을 위한 제안; **쟁점** = 적용 타당성·전이 가능성이 검증되지 않음; **not found** = 이번 검색·접근 범위에서 확인하지 못함(부재 증명 아님). 파일의 내려받기 안내와 메타데이터 확인은 실제 ZIP 다운로드 및 재실행과 구별한다.

## 0. 결론 — 한 개의 완전한 공개 FT 정답지 대신 독립 증거의 사다리

실제 양산 패키지 DUT마다 참조 전기값, 추적 가능한 불확도, 시험 온도 이력, 반복 판독, 당시 규격과 ATE guard band, soft/hard bin, 최종 처분까지 연결한 공개 원자료는 **not found**. 공개 데이터의 수량이 크다고 이 빈칸을 메울 수는 없다.

새로운 증거 중 가장 직접적인 것은 NIST가 공개한 실리콘 웨이퍼 비저항의 반복 계측표, 프랑스 GeePs의 동일 상용 다이오드에 대한 293 K/77 K 측정곡선, Stuttgart의 Advantest V93000 실제 ATE 전기특성 자료다. 각각 계측 변동, 온도 응답, ATE 관측을 독립적으로 검증하는 용도다. Sandia Suncal은 판정 위험을 비교하는 별도 계산기다. 실제 패키지 FT의 합격 위험을 직접 측정한 것은 어느 것도 아니다.

| 증거 등급(본 보고서 정의) | 자산 | 채택 범위 | 직접적인 한계 | 출처 |
|---|---|---|---|---|
| E0 계산 검증 | Sandia Suncal, 해석식·합성 사례 | CDF, guard band, 위험 적분, 분모 | 입력 분포가 실제 FT인지 증명 못 함 | https://github.com/sandialabs/suncal |
| E1 포맷 검증 | Semi-ATE/STDF, MIT 샘플 | 시험 기록·bin·유효 플래그 파싱, 이력 보존 | 실제 계측 오차 없음 | https://github.com/Semi-ATE/STDF ; https://github.com/tofupilot/hardware-test-report-format |
| E2 계측 대리 검증 | NIST MPC61.DAT | 반복·일간·프로브 편향 분리 | wafer, 평균과 SD만, 인증 참값/FT bin 없음 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT |
| E2 온도 응답 대리 검증 | GeePs 전력 다이오드 | 동일 소자의 두 온도 I-V 및 PWL 근사 | 극저온, 후처리된 곡선, 공개된 복귀 재측정 없음 | https://doi.org/10.57745/2AHLA6 ; https://doi.org/10.1049/elp2.70178 |
| E2 ATE 대리 검증 | Stuttgart FDSOI ring oscillator | 실제 테스터와 DUT 간 차이, 전압/바이어스 조건 | 참값·온도 층화·bin 정답 not found | https://doi.org/10.18419/DARUS-5866 |
| E2 모델 범위 외 사례 | NASA MOSFET thermal overstress | 비가역 열화·시간 이력 모델 | 정상 FT 반복 잡음과 다름 | https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ |
| E1/E2 분류·대량처리 | SECOM 및 합성 wafer test | 불균형 평가, 누락, 데이터 분리, 공간 패턴 | 실제 적합성 오판의 정답 아님 | https://archive.ics.uci.edu/dataset/179/secom ; https://zenodo.org/records/2542504 |
| E3 목표 제품 독립검증 | 동일 DUT의 기준계+ATE+온도별 retest+bin | end-to-end 모델의 정확도 | 공개 완전 자료 not found, 별도 실험 필요 | 아래 §6의 설계; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |

결론: 모델 구조는 유지하되 verification(수학·소프트웨어), surrogate validation(대리 계측), target validation(목표 생산 셀의 독립 측정)을 각각 다른 판정으로 기록한다. 이 조사로 목표 FT 정확도가 검증 완료되지는 않는다.

## 1. 공정 경계 (a) — 공개 자료로 채울 수 있는 입력 계약

출하 가능한 패키지가 시험 셀에 들어와 실제 온도 및 전기 자극 조건이 정해지고, 측정 레코드 및 최종 분류가 생성되는 구간만 대상이다. STDF 예제와 실제 계측 자료를 직접 매핑하되 누락 필드를 합성해 실측으로 표기하지 않는다.

| 필드 | 단위·취득 방법(권고) | 공개 자료에서 확인할 곳 및 결손 |
|---|---|---|
| part_id, lot, site, attempt, program_revision | 문자열/정수, 재시험 동일 ID 및 당시 프로그램 | NI STDF 로깅 설명과 포맷 샘플: https://www.ni.com/docs/sq-AL/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html ; https://github.com/tofupilot/hardware-test-report-format |
| L,H: 제품 규격; aL,aH: ATE 허용 경계 | V, A, Ω, s, Hz 등 같은 단위, 실제 제품 문서 및 프로그램의 개정 번호 | STDF 기록이 시험 한계를 제공하더라도 그것이 제품 계약 규격이라는 보장은 없다. 실제 목표 셀 한계 not found. 구분의 기준 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| y, test_id, validity, range | 원 단위의 원시 표시값, 측정 범위와 유효 여부 | 실제 ATE 예제 https://doi.org/10.18419/DARUS-5866 ; STDF read/write https://github.com/Semi-ATE/STDF |
| T_set,T_case,T_j,T_inst,u_T | °C 또는 K, 차이 K; 온도 센서 위치·교정 및 시간·자기발열 포함 | NIST 표 Temp 및 일자 https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; GeePs의 두 온도 조건 https://doi.org/10.1049/elp2.70178 ; 실제 FT 온도 센서 불확도 not found |
| x_ref,u_ref,k_ref | 독립 기준계, 표준불확도/확장불확도 및 포함인자, y와 같은 단위 | 기준값 없는 반복 자료만으로 절대 bias 식별 불가. GUM https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 선행 S120의 BIPM 비교 외 목표 DUT 참조계 not found |
| s_rep, b_site, s_day, s_run | 같은 전기 단위, 동일 DUT 반복 및 교차 측정 | NIST 자료 및 분석표 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm |
| final_bin, first_bin, retest policy | 범주, 원래와 최종 이력을 각각 보관 | NI의 로그 설명: 재시험 개별 레코드와 최종 요약, 시험 집계 범위가 다름. https://www.ni.com/docs/sq-AL/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html |
| t_start,t_stop,dwell, thermal history | s 또는 ms; 측정 사건과 시뮬레이션 tick 별개 | GeePs 실험 절차의 구간별 시간 https://doi.org/10.1049/elp2.70178 ; 양산 handler/ATE cycle time not found |

## 2. 핵심 모델 (b) — 벤치마크의 계산 계약

**권고**: 선행본의 온도 조건부 잠재 특성과 공유 편향, 독립 반복 잡음을 갖는 관측 모형을 그대로 사용한다. 실제 장비와 제품의 교정값은 별도 입력으로 요구한다. 다음 식은 코드 대조를 위한 축약 표현이다.

$$
x_i(T,c)=f_i(T,c),\qquad y_{isr}=x_i(T,c)+b_s+b_h+\epsilon_{isr}
$$

i는 DUT, s는 site, r은 시험 시도, h는 교정 epoch, c는 전원·전류·부하 등 조건. x,y,b,epsilon은 항목의 원 단위. 작은 온도 구간에서는 f_i(T,c)=x_{i0}+\beta_i(T-T_0), beta는 원 단위/K. 반복 잡음 epsilon의 조건부 평균은 0으로 두고 표준편차 sigma를 독립 반복으로 추정한다. b_s와 b_h는 같은 site/epoch 동안 공통이며 매 재시험 다시 샘플링하지 않는다. 이는 설계 가정이며 NIST의 프로브·일자·run 변동 대리 사례로 검증할 수 있다. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm

**확립/가정 아래 유도**: 규격 C=[L,H], 합격영역 A=[a_L,a_H], 내부 guard band w_L=a_L-L, w_H=H-a_H. 모든 경계와 w의 단위는 해당 전기량. y|x,b ~ N(x+b,sigma²)이고 양자화·무효 측정을 제외하면

$$
p_A(x,b)=\Phi((a_H-x-b)/\sigma)-\Phi((a_L-x-b)/\sigma).
$$

Phi는 표준정규 누적분포(무차원). sigma=0일 때 CDF 나눗셈 대신 결정적 비교. L 또는 H를 무한대로 놓는 편측 조건 및 경계 동점 규칙을 별도로 시험한다.

$$
P_{FA}=\int_{x\notin C}p_A(x)f_X(x)dx,\qquad
P_{FR}=\int_{x\in C}[1-p_A(x)]f_X(x)dx.
$$

f_X는 투입 제품의 실제 특성 확률밀도(원 단위의 역수). 공유 bias는 조건부 또는 joint 분포로 적분한다. 위 값은 투입 전체를 분모로 한 결합 위험이며, 불량 중 오합격 P_FA/P(X∉C), 양품 중 오불합격 P_FR/P(X∈C), 출하품 오합격 DPPM=10^6 P_FA/P(Y∈A)는 각각 다른 지표다. 0인 분모는 undefined로 기록. 표준: JCGM 106:2012, §8–9, https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; 독립 소프트웨어: https://sandialabs.github.io/suncal/suncal/ .

**확립/가정 아래 유도**: 고정된 x,b에서 매회 동일한 p이고 epsilon만 독립이며 최대 m회 중 한 번 합격 시 통과시키는 규칙은 1-(1-p)^m이다. 다만 b나 잠재 x에 따른 의존성이 있다면 E[1-(1-p(x,b))^m]를 계산하며 1-(1-E[p])^m으로 바꾸지 않는다. 실제 조건부 재시험 규칙은 프로그램 입력으로 지정한다. 이는 수학적 유도이며 실제 공장 정책의 보편적 서술이 아니다. 재시험 기록의 실제 예: https://www.ni.com/docs/sq-AL/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html .

기준계에도 오차가 있으므로 참값 레이블을 만들 때 구간 [x_ref-U_ref,x_ref+U_ref]가 C에 완전히 들어오거나 완전히 벗어난 경우만 명확한 참조 분류로 사용하고, 그 외는 indeterminate로 남긴다. U_ref=k_ref u_ref. 불확도 결합은 독립 성분이면 u_c²=Σa_j²u_j², 상관 성분이면 공분산 항을 추가한다(a_j: 출력/입력 단위, u_j: 입력 단위). 참조 판정은 프로젝트의 보수적 규칙이며 그 자체가 절대 진실은 아니다. 근거 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

## 3. 실제 계측 자료 (c,d) — 확보 방법, 라이선스, 계수, 결손

### 3.1 D01 NIST/SEMATECH 비저항 gauge study: 계층 측정오차의 가장 좋은 소형 재현 사례

- 저자/발행: NIST/SEMATECH e-Handbook, §2.6.1; 데이터 제공 Carroll Croakin(원 파일 헤더 표기), 실험 연도 not found. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm
- 취득: 텍스트 원자료 https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; HTML 전체 표 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; 분석 정답표 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm ; 전체 자료 색인 https://www.itl.nist.gov/div898/handbook/datasets.htm .
- 라이선스: NIST 일반 정책은 저작권 표시 자료 외의 사이트 정보를 재배포할 수 있도록 한다(적절한 출처 표기 요청). 이 파일의 별도 SPDX 라이선스 not found; 원 제공자 권리 표시도 배포 전 확인. https://www.nist.gov/copyrights-disclaimers
- 규모(확립): 동일 결정에서 나온 명목 100 Ω·cm의 웨이퍼 5장(138–142), 프로브 5개, run 2회, 각 run에서 6일, 각 측정 묶음 6회. 계획상 5×5×2×6=300 묶음, 1,800개 단일 판독에 대응(설계에서 계산); 공개 표의 행은 평균과 SD이고 1,800개의 원시 판독을 제공하는 것이 아니다. 실제 바이트 크기 not found. 원문: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm
- 원시 위치: MPC61.DAT 헤더 이후 Run, Wafer, Probe, Month, Day, Op, Temp, Average, Std Dev. Temp 및 계측 날짜가 포함되지만 온도를 독립 조작한 냉/상온/고온 실험이 아니다. run 사이 간격은 약 한 달. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm

공개된 분석 정답(모두 Ω·cm, probe 2362):

| 계수/통계 | run 1 | run 2 | pooled | 자유도(통합) |
|---|---:|---:|---:|---:|
| level-1 단기 반복 SD | 0.0658 | 0.0758 | 0.0710 | 300 |
| level-2 일 평균 SD | 0.0333 | 0.0388 | 0.0362 | 50 |
| level-3 run 평균 SD | — | — | 0.0197 | 5 |

출처(위 세 행 전부): https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm , 각각 Pooled level-1, Level-2, Level-3 표. 개별 값의 간접 확인 예: 첫 묶음 wafer 138/probe 1/3월 15일 T=22.98, 평균 95.1772, SD 0.1191. 이 행은 데이터 표의 단기 산포 예이며 절대 교정 불확도가 아니다. https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT

**계수 추출법(유도·권고)**: 독립적인 균형 중첩설계에서 J=6, K=6일로 놓으면 묶음 g의 표본 SD s_g와 자유도 ν_g=J-1에 대해

$$s_1^2=\frac{\sum_g\nu_g s_g^2}{\sum_g\nu_g},\quad
s_{day}^2=s_2^2-\frac{s_1^2}{J},\quad
s_{run}^2=s_3^2-\frac{s_2^2}{K}.$$

s_2는 day mean의 run 내 SD, s_3는 run mean의 SD; 모두 Ω·cm. NIST 표의 pooled 값을 대입하면 s_day≈0.0216 Ω·cm, s_run≈0.0130 Ω·cm(반올림된 표에서 계산한 예). 이는 독립 랜덤효과 가정에 따른 분산성분 역산값으로 NIST가 직접 제시한 별도 계수라고 부르지 않는다. 세 level의 SD를 단순 제곱합하면 평균화 효과를 중복 계산한다. 음의 분산성분은 식별 실패 또는 별도 제약 추정 대상으로 남긴다. 실제 목표 ATE에 이 수치를 이식하지 않는다. 산출 근거 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm .

**알려진 한계/결함**: 동일 페이지에서 NIST는 probe 2362가 다른 프로브보다 정밀하지만 상대적으로 낮게 측정되는 편향이 있음을 확인하고, 반복 probing이 wafer 표면에 경미한 열화를 줄 수 있다고 설명한다. wafer 138의 probe 2362 상대 편향은 run 1 −0.0372, run 2 −0.0507 Ω·cm(wafer 평균 대비)다. 참값에 대한 절대 bias가 아니다. 해당 분석은 선택된 gauge의 사례이며 일반 제품의 온도계수, socket 재장착, package bin은 not found. 또한 배경 페이지는 ASTM F84라고 쓰고 데이터 HTML은 F4라고 표시하는 불일치가 있다. 파일 헤더의 F84를 근거로 기록하되 실제 시험 규격 판본은 별도 확인 전 보류한다. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm

**재사용 판정**: E2. 계층 잡음과 편향 모형 및 grouped-data adapter 검증에는 최우선. package FT의 전기 단위, 절대 참조계 및 온도 계수 검증에는 사용하지 않는다. NIST §2.6.1.6에서 Dataplot 재현 경로도 제공한다: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm .

### 3.2 D02 프랑스 GeePs — 상용 패키지 다이오드 온도별 I–V 및 복귀 시험

Yasmine Baazizi, Ana Luiza Haas Bezerra, Alma Lemansour, Lauro Ferreira, Simon Meunier, Tanguy Phulpin, Loïc Quéval (2026), *An Open Access Database of Power Diode Characteristics at Cryogenic Temperature*, IET Electric Power Applications, 20, e70178. 논문 https://doi.org/10.1049/elp2.70178 ; 출판사 본문 https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/elp2.70178 ; 데이터 GeePs, CentraleSupélec, Université Paris-Saclay (2026), Recherche Data Gouv V1 https://doi.org/10.57745/2AHLA6 .

| 항목 | 확인된 내용과 원문 |
|---|---|
| 취득 | 저장소의 Download ZIP, README.txt, Diode 폴더의 CSV/그림. 예: Diode_ FFSH3065B.csv, Diode_1N11877R.csv. https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi%3A10.57745%2F2AHLA6 |
| 라이선스/규모 | Etalab Open License 2.0(CC-BY 2.0 호환이라고 저장소 표시), V1 141 파일, ZIP 4.4 MB; 논문 §2는 70종 이상 다이오드의 I-V를 기술. 파일 수는 독립 DUT 수가 아님. https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi%3A10.57745%2F2AHLA6 ; https://doi.org/10.1049/elp2.70178 |
| 원자료 위치 | 논문 Fig.1 CSV의 형식, 293 K와 77 K 각각 V와 I의 네 열; §3.4 Fig.8–9는 A117M의 원파형/선택 구간을 비교, Fig.10–11은 후처리 I–V 및 PWL 예. https://doi.org/10.1049/elp2.70178 |
| 온도 이력 | 293 K→77 K→293 K의 실제 확인 절차. 기체 질소에서 20분 예냉, 액체질소에서 10분 침지 후 저온 측정, 24시간 자연 복귀/건조 후 상온 재시험. §3.1. https://doi.org/10.1049/elp2.70178 |
| 측정기·조건 | §3.1–3.4, 정방향 전류 펄스, 4선식 전압 접속, A622 전류 프로브 및 PicoScope 4444로 순간 전류/전압 관측. https://doi.org/10.1049/elp2.70178 |
| 반복 원시 데이터 | 복귀 상온 곡선은 배포 데이터에서 생략되었으며 원파형도 제공하지 않음(저자에게 요청 가능). 반복 횟수별 raw 값, 교정성적서 u_ref 및 u_T, 제품별 ATE guard band, bin: not found. https://doi.org/10.1049/elp2.70178 |

**계수 모델과 적용창**: [관행/사례] 논문 §3.5가 사용하는 PWL 근사에 맞춰 고정 온도에서

$$V_F(I,T)=V_0(T)+r_d(T)I,\quad
r_d=\frac{V_2-V_1}{I_2-I_1},\quad
V_0=V_1-r_dI_1.$$

I[A], V_F,V_0[V], r_d[Ω]. 양의 전류의 서로 다른 두 지점 또는 사전에 정한 회귀 구간을 사용. 고정 전류 I*에서 두 온도 간 secant beta_V=(V_F(I*,293)-V_F(I*,77))/216 [V/K]. 이 계수는 두 끝점의 평균 기울기이지 국소 온도계수가 아니다. CSV를 직접 내려받아 계산하기 전 수치 범위 **not found**. 각 온도에서 전류 공통 범위 내에서만 interpolation; 역방향, self-heating, intermediate T, 다른 package 및 생산 hot test로 전이하지 않는다. 논문은 소자별 저온 거동의 방향과 정도가 달라질 수 있음을 보여 준다. https://doi.org/10.1049/elp2.70178

**계측기 사양과 불확도 분리**: 제조사 PicoScope 4444 사양은 기본 입력 DC~10 kHz에서 full-scale의 ±1%와 ±500 μV를 명시하며, 다른 프로브(PicoConnect 442) 결합 조건에서는 ±3%와 ±12.5 mV를 명시한다. 기본 입력 범위 예는 ±10 mV~±50 V이다. 이는 데이터 시트의 한계이지 해당 실험의 확장불확도나 정규분포 sigma가 아니다. 실제 설정 range, probe 구성, 교정 결과, 상관, 장비 온도 등 not found. https://www.picotech.com/oscilloscope/4444/picoscope-4444-specifications . A622는 제조사 명시 50 mA~100 A peak, DC~100 kHz, 출력 10 또는 100 mV/A이다. 논문에는 더 큰 전류의 시험장치도 등장하므로, 각 데이터 파일의 실제 전류 센서·범위 전환·스케일링을 확인할 때까지 A622 단일 사양이 모든 데이터에 적용된다고 가정하지 않는다. https://www.tek.com/en/datasheet/current-probes ; https://doi.org/10.1049/elp2.70178 .

**알려진 한계/쟁점**: 저온에서 원상 복귀를 확인한 측정만 데이터베이스에 포함시키는 실험 절차는 온도 시험의 비가역 열화 검출에는 유용하나, 탈락한 DUT를 포함하는 양산 위험 추정과는 다른 표집 설계다. 공개 데이터는 noise 제거 및 표본 추출된 곡선이므로 그 잔차를 장비 반복 잡음으로 추정하면 안 된다. 저온 곡선의 특이 비선형은 모델의 적용 범위를 제한하며 원인 규명은 미완료라고 논문이 설명한다. https://doi.org/10.1049/elp2.70178

**판정**: E2. 실제 온도 조건별 전기곡선 모델의 제한적 실증에 가장 직접적이다. 출하 bin 오판율이나 실제 온도계 u_T 검증에는 불충분. 복귀 시험 원시 자료 및 교정 예산을 저자에게 추가 요청하는 것은 별도 작업이다.

### 3.3 D03 Stuttgart — 실제 ATE 측정값과 DUT 간 이질성

Tim Strobel (2026), *Ring Oscillator Characterization under Supply Voltage and Body Bias Variation in 22nm FDSOI Technology*, DaRUS V1, https://doi.org/10.18419/DARUS-5866 ; 원 저장소 https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-5866 .

- 취득: Download ZIP(702.4 MB), 또는 개별 텍스트 파일을 선택(예: dut-5-01 71.6 MB, MD5 b715de5ef4f16e5da38c4df0dfe962dc). 라이선스 CC BY 4.0. 출처: 위 저장소 메타데이터.
- 규모/조건: 실제 22 nm FDSOI에서 10 DUT, Advantest V93000 ATE, 공급 전압 및 body bias를 변화시키며 발진주파수, jitter, 공급 전류를 취득. 출처: 위 메타데이터.
- 입력 V_DD[V], V_body[V], 관측 frequency[Hz], jitter[원 파일의 정의에 따른 s 또는 다른 단위], I_supply[A]. 원시 단위와 파일 스키마는 다운로드 후 README/파일 헤더 검증 전 임의 고정하지 않는다.
- **권고 모델**: 주어진 전압/바이어스 조건 c에서 f_i(c)=f_0(c)+d_i(c). 같은 조건에 반복 레코드가 있다면 개별 DUT 내 변동과 DUT 간 변동을 분리. 서로 다른 조건 사이의 변동을 sigma_rep로 사용하지 않는다.
- 공개 메타데이터에서 DUT의 패키지 형태, 고정 온도의 정확한 수치, 온도별 retest, 독립 기준 주파수계/전류계의 불확도, 원시 레코드 수, ATE program limits와 bin 레이블: **not found**. 압축파일은 미열람이므로 실제로 없는 것으로 단정하지 않는다. 알려진 파일 자체 결함 not found.
- **판정**: E2. 실제 ATE 입력·출력의 조건부 응답 및 leave-one-DUT-out에 가장 적합한 후보. 목표 FT 오합격/오불합격에는 사용 불가. 제품별 규격과 측정 오차를 따로 계측해야 함.

### 3.4 D04 NASA — 열화 이력이 있는 패키지에서 단순 재시험 모형이 실패하는 경계

J. R. Celaya, A. Saxena, S. Saha, K. Goebel (2011), *Prognostics of Power MOSFETs under Thermal Stress Accelerated Aging using Data-Driven and Model-Based Methodologies*, Annual Conference of the Prognostics and Health Management Society, Montreal; 데이터 NASA Ames PCoE. https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ ; 논문 레코드 https://data.nasa.gov/dataset/prognostics-of-power-mosfets-under-thermal-stress-accelerated-aging-using-data-driven-and- .

- 취득: NASA PCoE 목록 13번, ZIP https://phm-datasets.s3.amazonaws.com/NASA/13.+MOSFET+Thermal+Overstress+Aging.zip . Reference Document는 현재 offline으로 연락처 문의 안내가 있다. 파일 크기와 단위별 원시 레코드 수 not found; 이번 조사에서 ZIP은 다운로드하지 않았다.
- 라이선스: 관련 NASA 포털 논문 레코드에 License not specified. ZIP 개별 라이선스 not found; 공공 접근을 재배포 허락으로 해석하지 않는다.
- 자료 의미: 열 과응력으로 노화하는 power MOSFET의 run-to-failure. 관련 연구의 on-resistance 변화는 die-attach degradation과 연결된다. 별도의 TO-220 IRF520Npbf 연구 사례 https://data.nasa.gov/dataset/prognostics-approach-for-power-mosfet-under-thermal-stress-aging 는 모델 경계의 참고이며 ZIP이 반드시 그 동일 소자를 포함한다고 주장하지 않는다.
- 권고: on-resistance R_on=V_DS/I_D[Ω], I_D≠0인 지정 조건에서 평가. 정규화 변화 ΔR_on/R_on,0는 무차원. 열화 상태 d(t)를 가진 모델과 d=0 모델을 같은 스트레스 이력에서 비교; 전체 궤적을 분리하여 hold-out한다. 스트레스 상태의 drift를 정상 FT sigma_rep로 변환하지 않는다.
- 실제 열 이력/채널과 장비 불확도, 온도별 정상 재시험·bin 정답: not found(원 ZIP 미검사). 출처 https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ ; https://data.nasa.gov/dataset/prognostics-of-power-mosfets-under-thermal-stress-accelerated-aging-using-data-driven-and- .
- 판정 E2/OOD 후보. 정상 최종시험 모델의 적용 범위 밖을 탐지하는 부정 검증에 쓴다.

### 3.5 보조 자료 D05 — 선행 보고서의 GaN 데이터 후속 재현 패키지

Doğan, Hülya; Torun, Yunis (2026), Zenodo v1.2.0, https://zenodo.org/records/22998181 . 선행본의 https://zenodo.org/records/22968314 (v1.0.0: 5,189 I–V 점, 40–400 K의 19개 온도, ZIP 107.6 kB)는 새로운 독립 실험으로 다시 세지 않는다. 후속 v1.2.0은 고정된 부분집합, 분석 프로토콜, leave-one-temperature-out 및 sparse schedule 비교 결과를 추가했다고 기록한다. 별도 graphene/p-Ge 자료와 SiC workbook을 재배포하지 않는다고 명시한다. v1.2.0의 파일 크기·라이선스·독립 기준계 불확도는 not found; 직접 열기 실패로 메타데이터와 검색 본문만 확인했다. 코드 위치 https://github.com/torunyunus/GaN-SchottkyIV-Measurement . 이 패키지로 온도 보간/외삽의 재현 가능한 평가 방식을 빌릴 수 있지만 packaged FT bin 및 retest 위험은 검증 불가. 위 두 Zenodo 기록과 코드는 같은 데이터 계열로 lineage를 연결한다.

## 4. 공개 오픈소스/재현 도구 — 계산과 기록 검증

| ID, 제작자/연도·매체 | 획득·라이선스·규모 | 검증 가능 범위 | 알려진 결함/제한 및 URL |
|---|---|---|---|
| T01 Sandia National Laboratories Primary Standards Lab / Suncal (저작권 표기 2019–2025, 공개 소프트웨어) | pip install suncal, repo의 doc 및 test, GUI/CLI; GPL-3.0으로 표시. 코드/설치 용량과 테스트 수 not found | GUM, Monte Carlo 불확도, specific/global risk, guard band 비교, 분포 설정 | 독립 위험 계산기로만 사용. 1.6.5에서 편측 PFR와 Risk Curves guardband 오류를 수정했고, 1.6.4에 위험 API 변화, 1.7.1에 trapz 관련 안내가 있음. 웹 앱은 beta. 버전을 고정하고 경계 사례 회귀 검증 필수. https://github.com/sandialabs/suncal ; https://github.com/sandialabs/suncal/releases ; https://sandialabs.github.io/suncal/suncal/ |
| T02 Semi-ATE/STDF (Semi-ATE project, repo, 연도 not found) | pip install Semi-ATE-STDF, MIT; 코드/배포 크기·검증 레코드 수 not found | STDF V4 및 V4-2007/ATDF 읽기·쓰기, 압축, endian, fixture 생성 | V3 폐기, Memory:2010.1 계획만 언급. README의 UTF-8/NaN 확장 사용 시 표준 호환성 검사. 파일 손상/누락 시 자동 보정과 원시 레코드 보존을 구별. https://github.com/Semi-ATE/STDF |
| T03 PySTDF (PyPI 공개 프로젝트, 최초 연도 not found) | pip install pystdf, GPL 표기(정확한 버전 조항은 해당 릴리스 LICENSE 확인); 크기 not found | event-based V4 parsing 및 요약 복구, 독립 parser 비교 | V3 지원이 완성됐다는 뜻 아님; 요약 레코드 생성이 원본의 재시험 이력을 대체하지 못 함. https://pypi.org/project/pystdf/ |
| T04 TofuPilot hardware-test-report-format (공개 repo, 연도 not found) | clone 또는 stdf/sample.stdf 및 stdf/sample.atdf 다운로드, MIT; 1 보드, 2개 합격 측정, 전체 바이트 not found | 동일 사례의 STDF/ATDF 파싱 결과, 원시 결과/ID 전환과 cross-format check | 사람이 작성한 포맷 예시이며 실측 표본 아님. 실패·온도 재시험·교정 오류 fixture 별도 제작 필요. https://github.com/tofupilot/hardware-test-report-format |
| T05 NIST e-Handbook Dataplot case (NIST/SEMATECH, 연도 not found) | §2.6.1.6의 실행 지침과 §2.6.1.7 macro; 원 데이터 MPC61.DAT; 개별 macro 배포 라이선스 not found, NIST 일반 정책 참고 | 동일 공개 표로 반복·재현·run SD 재계산 | 같은 자료의 분석 재현은 독립 실험 검증이 아님. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm ; https://www.nist.gov/copyrights-disclaimers |

**라이선스 결정(권고)**: MIT parser 및 예시는 출처와 라이선스 고지 유지 조건으로 후보. GPL Suncal/PySTDF는 소스 직접 결합을 기본값으로 하지 않고 독립적인 외부 검증 프로그램으로 우선 검토한다. 실행 환경 또는 배포 형태에 따른 라이선스 의무는 별도 검토; 외부 프로세스가 언제나 모든 의무를 없애는 것은 아니다. 버전·commit·라이선스 원문·입력/출력 해시·종속성 잠금 기록을 먼저 만든다. repo 라이선스 근거는 위 각 URL.

**중요한 실제 로깅 차이**: NI TestStand Semiconductor Module의 STDF 설명에서 재시험 시 시도별 PIR/PRR/PTR/FTR이 남지만 WRR/PCR/HBR/SBR는 최종 재시험 결과 중심이고 TSR은 재시험을 포함한 모든 시행 집계라고 한다. 또 비 ASCII 문자열은 ?로 바뀔 수 있다고 한다. 우리 parser가 요약 레코드와 시도 레코드를 동일 분모로 계산하면 수율과 retry 비용이 어긋날 수 있다. 해당 구현에 대한 사실이며 모든 ATE writer가 동일하다는 뜻은 아니다. https://www.ni.com/docs/sq-AL/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html

## 5. 벤치마크와 경쟁 과제 — 분류와 대량 데이터는 보조 증거

### 5.1 B01 SECOM / Causality Challenge

Michael McCann, Adrian Johnston (2008), SECOM, UCI Machine Learning Repository, https://doi.org/10.24432/C54305 ; https://archive.ics.uci.edu/dataset/179/secom . 논문 Michael McCann, Yuhua Li, Liam Maguire, Adrian Johnston (2010), *Causality Challenge: Benchmarking relevant signal components for effective monitoring and process control*, NIPS 2008 Workshop on Causality: Objectives and Assessment, PMLR 6:277–288, https://proceedings.mlr.press/v6/mccann10a.html .

- 내려받기: UCI Download 또는 ucimlrepo.fetch_ucirepo(id=179). secom.data 5.1 MB, secom_labels.data 39.7 KB, secom.names 4.1 KB, 압축 1.9 MB. 1,567행/591 features, 실패 104행, NaN 존재. CC BY 4.0. https://archive.ics.uci.edu/dataset/179/secom
- 확립: UCI가 제시한 baseline은 feature selection과 kernel ridge classifier의 10-fold CV 기반 BER. 예를 들어 F-test 행은 BER 33.5%±2.2%(저장소 표). 동일한 재현 절차를 구현하기 전 이 값과 직접 비교하지 않는다. https://archive.ics.uci.edu/dataset/179/secom
- 지표: 실제 라벨 불량을 positive로 정의했을 때 BER=(FN/(TP+FN)+FP/(TN+FP))/2. TP,TN,FP,FN은 각각 모델 분류와 제공 라벨 비교의 개수. BER의 단위는 비율 또는 %. 이 라벨은 생산 테스트 결과이며 독립 기준계가 판별한 진정한 적합성이 아니다. 따라서 classifier false-positive를 FT false-reject 또는 false-accept와 동일시하지 않는다.
- 알려진 결손: 결측, 클래스 불균형, 물리적 feature 의미/규격/측정 uncertainty/온도별 동일 DUT retest/참값이 검증에 필요한 수준으로 제공되는지 not found. 분류에는 입력–출력 상관, 시간 분할, train-only 결측 처리, baseline 비교를 평가하는 데 유용하다. E1/E2 분류 보조 자료이며 계수 추정은 금지.
- 경쟁 과제의 범위: NIPS workshop Causality Challenge는 유사한 데이터 기반 신호 선택의 공개 연구 사례다. 양산 package FT의 guard band 위험 또는 온도 재시험을 직접 겨룬 공개 competition, leaderboards, scoring package는 **not found**. 위 논문을 그 목적의 경쟁으로 오인하지 않는다.

### 5.2 B02 KAI/Infineon 유사 합성 analog wafer test

Martin Pleschberger, Michael Scheiber, Stefan Schrunner (2019), *Simulated Analog Wafer Test Data for Pattern Recognition*, Zenodo V1, Andre Kaestner 기여. https://doi.org/10.5281/zenodo.2542504 ; https://zenodo.org/records/2542504 .

- 취득: Wafer.zip, 1.4 GB, MD5 8ca6471bef9ad5a0b45cc54afcdd1a9d. 네 훈련 lot과 한 시험 lot, 각 200 wafers, 각 wafer 약 17,000 devices, device당 10개 시험. 설계상 약 1,700만 device 위치 및 1.7억 시험 항목에 해당(대략적 곱; 실제 행 수는 미검사). 다섯 공간 패턴과 잡음 추가/비추가 대응 열을 제공한다고 데이터 설명에 명시. 별도 라이선스 값은 **not found**(Rights 표시는 있었으나 구체 조건 확인 실패). 원문 https://zenodo.org/records/2542504 .
- 검증 가능: 1) 대량 테스트 결과 적재, 누락·ID·lot 처리; 2) 순수 열을 조건부 잠재값의 합성 참조로 사용해 gaussian noise 및 모의 limit에서 산출한 bin의 대조; 3) 한 lot 전체를 hold-out하여 공간 및 lot 누수 방지.
- 한계: 의도된 Gaussian white noise가 실제 ATE의 상관된 noise 또는 온도 편향과 같지 않다. 실제 온도·불확도·물리 규격·FT bin 없음. 합성 패턴의 classifier 학습은 물리 측정 정확도를 보장하지 않는다. 소스와 파일 내려받기 링크는 확인했으나 429 응답으로 직접 열기 실패, ZIP 미실행. E1 synthetic stress test, 배포 권리는 확인 후 채택.

## 6. 사전 봉인 held-out 검증 (e) — 재실행 계약

아래 수치 기준은 사용자 지정이 아닌 제안 또는 합성 입력이며 산업 표준 합격값이 아니다. 데이터 읽기 전에 코드/계수/분할/허용오차를 봉인하는 절차를 먼저 실행한다. 본 연구에서는 메타데이터 및 이미 공개된 NIST 표를 읽었으므로 그 표 전체에 대해 완전한 사전 블라인드를 주장하지 않는다. 이후 별도 실행자가 hold-out 출력을 숨긴 상태로 진행하는 테스트 계약이다.

### H0 — Suncal 및 해석식 대조(합성, 즉시 설계 가능)

합성 항목 V, 규격 [-1,+1] V, 판정 경계 [-0.9,+0.9] V, sigma=0.1 V, b=0, 온도 일정. 참조 입력 x=0.9, 1.0, 1.1 V 및 반대편 대칭 입력. 실제 FT의 mV 사양이 아님.

| x[V] | p_A의 해석식 기대값(반올림) | 기준 |
|---:|---:|---|
| 0.9 | 0.5 | Phi(0)-Phi(-18) |
| 1.0 | 0.1586552539 | Phi(-1)-Phi(-19) |
| 1.1 | 0.0227501319 | Phi(-2)-Phi(-20) |

직접 수학 유도, 정의의 근거 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 . 산출값은 고정밀 normal CDF의 표준 수학값이며 장비 실험이 아니다. Suncal https://github.com/sandialabs/suncal 에서 global risk 계산 시 별도의 f_X를 지정하여 양쪽 적분을 동일 조건으로 맞춘다. 관측값에서 참값을 추론하는 specific risk와 위 forward p_A를 직접 동일시하지 않는다.

사전 기준 예: analytic 구현 절대확률 차 ≤1e-8(무차원), 경계/무한한계/무효 레코드와 retest state는 결정적 fixture에서 정확히 일치. Monte Carlo N=1,000,000 독립 시행이면 비교 오차 한계를 4√[p(1-p)/N]+1/N으로 설정(정규근사 기반 예; 희귀 꼬리에는 exact binomial 구간 사용). 입력 분포를 같은 방향으로 정의하고, Suncal 버전 및 함수 설정을 기록한다. 실제 코드 실행 및 수치 대조는 not run.

### H1 — NIST probe/날짜 계층 오차의 미래 run 검증

| 항목 | 봉인할 내용 |
|---|---|
| 입력 history | MPC61.DAT의 run 1(3월)만 훈련, wafer·probe ID, 날짜·온도·6회 집계 구조. run 2의 날짜/온도/ID만 공개하고 Average/Std Dev는 별도 사람이 봉인. 같은 wafer 5개와 probe 5개가 유지됨. |
| 모델 | run 1에서 wafer별 평균, 상대 probe bias와 pooled 단기 반복 s_1, 일간 효과를 적합. run 2의 추가 drift는 훈련 중 추정 불가하므로 0 중심 예측 또는 외부 사전값을 별도 기록. 결과를 보고 run 2 drift를 적합하지 않음. |
| 예측 관측 | 각 그룹의 6회 평균[Ω·cm], 반복 SD[Ω·cm] 및 run 2의 변동. 점예측은 고정 효과 평균, 확률예측은 s_1²/6+s_day²+사전에 얻은 run 효과 분산. |
| 오차 및 기준 | RMSE=√(Σ_g(ybar_g−mu_hat_g)²/G), bias=Σ_g residual/G[Ω·cm]. SD 오차도 Ω·cm. 자유도 가중 pooled SD 대조. 예시 기준은 run 1만으로 s_train,mean을 구하고 δ_RMSE=2 s_train,mean으로 봉인; 이는 사용 목적 기준이 아니라 알고리즘 대리 테스트용 가정. 목표 사용자의 절대 오차 한계가 주어지면 그 한계로 대체. |
| 검증 한계 | wafer 평균이 인증 참값이 아님; reference conformance나 온도 민감도, 실제 FT bin 평가 불가. 완전한 독립 시험은 새로운 데이터로 진행해야 함. |

출처: https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm . 상태: not run.

### H2 — GeePs I–V 전류구간 보간 / 온도별 대리 검증

사전 정의 예: D02 V1에서 파일명 정렬 후 첫 20개 유효 CSV의 293 K와 77 K 각각에서 공통 유효 전류 범위의 낮은 60% 및 높은 20%를 적합, 중간 20%를 hold-out(파일 개수·구간 비율은 본 보고서가 정한 검증 설계). 두 온도별로 독립적인 PWL 또는 구간 선형 모델을 적합하고, 중간 전류의 V_F[mV]를 예측한다. 단위와 단조 구간은 원 파일 및 §3 확인 후 동결. 온도 77 K 전체를 가리고 293 K만으로 77 K를 예측하는 것은 이 두 온도 자료만으로 beta를 식별할 수 없으므로 별도 외부 prior가 없다면 금지한다.

- 입력 history: 원문 293 K→77 K→293 K의 조건을 메타데이터로 기록하되 실제 공개 관측은 앞 두 곡선뿐이다.
- metric: MAE/RMSE[mV] 및 max|e|[mV]; 온도별·소자별 각각. 정규화 오차 E_rel=RMSE/(훈련 전압 최대−최소), 분모가 0이면 undefined.
- 사전 허용오차 예: 각 층별 훈련 전압 span의 1%를 근사 모델 검증 기준으로 선택; 실제 계측 uncertainty를 보장하는 기준이 아니며 FT guard band보다 더 큰 오차면 목표 모델 사용을 금지. instrument uncertainty를 포함한 물리 검증 합격 판정은 actual range·교정 기록이 없으면 보류.
- 원파형과 마지막 293 K 재시험 곡선이 추가 공개될 경우에만 동일 DUT의 복귀 오차 및 전류별 sigma를 검증한다. 공개 CSV의 평활 잔차는 sigma가 아니다.
- 출처: https://doi.org/10.57745/2AHLA6 ; https://doi.org/10.1049/elp2.70178 . 상태 not run.

### H3 — 실제 ATE DUT 일반화(조건부)

D03에서 DUT 단위로 leave-one-DUT-out, 전압 및 body-bias의 동일 조건만 비교한다. 목표는 평균 발진주파수[Hz], jitter[파일 정의 단위], 공급전류[A]와 각 조건의 예측 구간. 검증 DUT의 전체 출력은 봉인. 임의로 합격 한계를 붙이면 synthetic bin 시험이며 실제 출하 bin이 아니다. 예측 허용오차는 전기 특성별 필요한 의사결정 해상도(예: 최소 시험한계 이동량의 1/4)와 훈련 데이터의 변동을 기준으로 사전 확정; 실제 목표 한계·불확도 not found이면 합격 판정은 보류. 출처 https://doi.org/10.18419/DARUS-5866 . 상태 not run.

### H4 — 실제 패키지 FT 목표: 공개 자료가 채우지 못한 최종 시험

사용자가 제품을 정하지 않았으므로 후보 시험 계획만 제시한다. 시험 대상 생산 lot에서 별도 훈련 lot와 hold-out lot를 확보하고, 각 DUT의 추적 가능한 기준 측정과 생산 ATE 원시 데이터를 동일 조건에 연결한다. 온도 순서는 T_room→T_low→T_room→T_high→T_room을 예로 제안하되 제품 정격 범위 안에서 수치 선택. 온도 센서와 전기 기준계의 교정 불확도, 실제 T(t), range, 전원/부하, 접촉·재장착, 교정 epoch를 입력으로 제공. 열화 가능성은 별도 플래그. 각 온도에서 pass 및 fail 모두 사전에 지정한 횟수로 반복하고, 별도로 양산의 조건부 retest 정책을 replay. 규격 L,H 및 guard band, bin 조합 규칙을 시험 전에 고정한다.

| 관측/metric | 단위와 분모 | 기준 선택(사전 등록) |
|---|---|---|
| y−mu_hat, RMSE, bias | V/A/Ω/Hz 등 원 단위; N은 유효 판독 또는 사전 정의 DUT | smallest meaningful decision-margin 변화와 독립 기준계 불확도를 바탕으로 δ_y 결정; 검증용 계측 능력 부족이면 미판정 |
| bin 확률 | Brier=Σ_i(p_i−a_i)^2/N, a_i=0,1; 무차원 | 온도 무시 baseline과 비열등/개선 margin 동결 |
| 실제 bin yield | 합격 unique DUT 수/유효 unique DUT 수, % | 층별 허용 편차 δ_Y(pp), 실제 수율 목적과 표본오차에 따라 설정 |
| FA/FR/출하 DPPM | §2의 결합위험 및 조건부 위험 각각; reference 불확도 미결정 분모 별도 | 고객 품질 요구 및 비용을 근거로 사전 계약; 목표 숫자 not found |
| retest transition | N_{b→b'}/N_b, 최초 bin b에 속하는 DUT가 분모; pp | 온도·site별 전이의 허용 절대 편차 사전 등록 |
| 측정 불능/미결정 | invalid 또는 indeterminate DUT/전체 투입 DUT | 사전 허용치 미정: not found |

독립 Bernoulli 가정에서 오류 0건일 때 95% 단측 상한은 1-0.05^(1/N)≈3/N(직접 유도). N=10 DUT의 D03이나 수십 개 다이오드로 DPPM 단위의 현장 위험을 입증할 수 없다. N은 판정 위험마다 다른 관련 분모이며 반복 읽기 수로 대체하지 않는다. 참조 구간 판정 및 위험 정의 근거: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 실제 반복/공통 계측 효과의 사례 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm . 상태 not found / not run.

## 7. 연구 라이브러리 등록과 실패 방지 규칙

**권고**: 파일과 계수의 provenance를 서로 분리하여 기록한다. 예시 계약(형식·값은 설계 제안):

~~~yaml
id: S120-D01
source: https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT
data_origin: measured_wafer
version: retrieved_snapshot_pending
checksum: pending_download
license: NIST_general_policy_check_item_rights
observation: grouped_resistivity_mean_sd
unit: ohm.cm
group_keys: [run, wafer, probe, month, day, operator]
repeats_per_group: 6
temperature_role: observed_covariate_not_controlled_sweep
reference_truth: unknown
acceptance_limits: not_found
bin_history: not_found
validation_scope: measurement_variance_surrogate
coefficient_transfer_to_FT: forbidden
split: run1_fit_run2_holdout
status: public_table_read_not_executed
~~~

원자료와 조건의 출처 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.nist.gov/copyrights-disclaimers . 실제 파일을 가져온 후 원본 해시·버전·다운로드 시각·라이선스 확인 상태·원시 위치·변환 코드·모델 입력 단위·추정 불확도·허용창·held-out 분할·실행 로그를 기록한다. source가 같으면 다른 논문/미러/새 버전을 독립 증거로 중복 집계하지 않는다.

공통 물리 엔진과 TAKT FT 어댑터에 적용할 결정:
1. 시험 결과는 품질 상태의 관측이며 측정 오류가 제품의 진짜 결함을 재생성하지 않는다.
2. 참조기 없는 데이터는 장비 절대 정확도를 판정할 수 없으므로 relative-only 태그.
3. grouped mean/SD로부터 개별 raw 판독을 임의 복원하지 않는다.
4. temperature metadata(예: 설정/분류 코드)와 실제 온도 계측을 분리하고, 범위 밖 예측을 unknown 처리.
5. STDF 요약만으로 고유 DUT와 시험 시도 분모를 혼합하지 않는다.
6. Suncal 비교 결과는 코드 검증으로만 기록하고, NIST 등 대리 계측 검증은 별도 성적표. E3 달성 전 실제 FT 검증 완료로 승격하지 않는다.

근거: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm ; https://doi.org/10.1049/elp2.70178 ; https://www.ni.com/docs/sq-AL/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html ; https://github.com/sandialabs/suncal .

## 8. 남은 결손·검색 및 접근 한계

- 실제 양산 FT의 완전한 공개 paired reference/ATE/temperature/retest/bin/uncertainty 데이터: **not found**.
- 실제 목표 package의 sigma_rep, site/socket covariance, 온도 beta와 안정화 시간, 절대 u_ref/u_T, false accept/reject 측정값 및 출하 DPPM: **not found**. D01의 Ω·cm 통계는 해당 wafer 실험에만 적용.
- GeePs 최종 복귀 상온 측정치 및 원파형: 공개 파일에 미포함이라고 논문에 명시. 계측기 교정 예산·실제 range/스케일의 파일별 대응은 not found. D03의 실제 온도/불확도와 반복 이력은 원자료 열람 전 not found.
- 직접적인 FT guard-band/temperature-retest competition 및 독립 benchmark leaderboard: **not found**. SECOM Causality Challenge와 합성 wafer benchmark는 별도 목적.
- 접근 상태: NIST HTML, 실제 MPC61.DAT 텍스트와 분석표, GitHub README 및 Suncal release notes, PMLR 논문 초록 페이지, NASA 목록, UCI 원 저장소 정보를 확인했다. GeePs 출판사와 저장소, DaRUS 및 Zenodo 일부 직접 열기는 cache miss/429로 실패해 검색 결과에 포함된 원문 본문과 저장소 메타데이터를 활용했다. 원 ZIP을 내려받거나 실제 Suncal/Dataplot/파서를 실행하지 않았다. 크기·라이선스·원시 필드가 확인되지 않은 경우 not found로 기록했으며 실측계수로 위장하지 않았다. 공개 페이지의 내용과 다운로드 아카이브 내부를 확인한 상태는 다르다.
- 검색 범위: semiconductor package final test open dataset/retest/STDF, ATE characterization, packaged power device temperature I–V, NIST measurement process case, reference electrical measurement uncertainty, Suncal guardband risk, semiconductor test benchmark/competition. 체계적 전수조사나 유료 데이터 접근은 하지 않음.
- 선택한 증거 사다리(E0–E3), 실험 분할 및 예시 허용오차는 본 보고서의 설계 선택이다. 실제 결과는 모두 not run이며 사용자 의사결정 기준으로 자동 확정하지 않는다.

## 9. 최종 매핑 — 이 시각이 우리 사례를 바꾸는 점

| 권고 ID | 변경할 내용 | 직접 근거 URL |
|---|---|---|
| S120-D-R01 | 반복 잡음·day·run·site 상대 bias를 분리하고 실제 grouped-data 회귀 검증 추가 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc612.htm |
| S120-D-R02 | 온도별 특성 곡선과 복귀 시험의 공개 여부를 분리, 77/293 K 대리 검증을 실제 FT 온도 창으로 전이하지 않음 | https://doi.org/10.57745/2AHLA6 ; https://doi.org/10.1049/elp2.70178 |
| S120-D-R03 | 장비 사양·교정 불확도·조건부 측정잡음을 분리하고 range mismatch를 보류 | https://www.picotech.com/oscilloscope/4444/picoscope-4444-specifications ; https://www.tek.com/en/datasheet/current-probes |
| S120-D-R04 | 실제 ATE 자료를 DUT 단위 held-out으로 평가, 참값/실제 bin 결손 명시 | https://doi.org/10.18419/DARUS-5866 |
| S120-D-R05 | 스트레스 열화 상태를 분리하고 정상 FT 모델 적용창 밖의 테스트를 추가 | https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ |
| S120-D-R06 | 독립 risk oracle과 편측/비대칭 guard band 회귀 fixture를 별도 버전으로 유지 | https://github.com/sandialabs/suncal ; https://github.com/sandialabs/suncal/releases ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| S120-D-R07 | STDF 수집·정규화·재시험 분모를 MIT fixture와 독립 parser로 검증 | https://github.com/Semi-ATE/STDF ; https://github.com/tofupilot/hardware-test-report-format ; https://pypi.org/project/pystdf/ ; https://www.ni.com/docs/sq-AL/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html |
| S120-D-R08 | SECOM 분류와 합성 wafer stress test를 계측 검증과 분리 | https://archive.ics.uci.edu/dataset/179/secom ; https://proceedings.mlr.press/v6/mccann10a.html ; https://zenodo.org/records/2542504 |
| S120-D-R09 | 공개 curve·계수 재현 후에도 목표 FT는 기준계와 독립 lot의 봉인 검증 통과 전 pending | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm |
