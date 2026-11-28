---
id: Q122-webgpt-data
question_id: Q122
domain: simulation-evaluation
source: webgpt-data
title: 정책 채택 판정의 보호 지표 — 비열등 한계와 「새 막힘」 규칙
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q122 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q122 연구 보고서 — 판정 계약을 독립적으로 재현하고 반증할 수 있는 공개 근거

- 조사 기준일: 2026-11-29 (한국 시간)
- 범위: 공개 데이터, 재현 패키지, 통계 도구, 경진대회 및 검증용 벤치마크. 일반적인 임상시험·온라인 실험 방법론의 재정리는 기존 보고서에 맡긴다.
- 선행 보고서: GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q122/webgpt.md 를 읽었다. 이미 다룬 Spotify, FDA/ICH, SimOpt, Criteo, GrowthBook 등의 자료를 주된 신규 조사 대상으로 반복하지 않았다.
- 구분: [확립] 명시한 가정하의 수학적 결과; [관행] 실제 공개 연구·경진대회·소프트웨어의 설계; [논쟁/조건부] 보편적으로 성립하지 않는 가정·방법; [제안] TAKT 적용 설계; [내부] 프로젝트 브리프의 잠정 관측; not found = 이번 조사에서 확인하지 못한 근거.
- 실제 TAKT 엔진의 실행, 공개 대용량 파일 전체 다운로드 및 공개 패키지 설치/재현은 수행하지 않았다. 아래 두 합성 계산은 로컬 Python/NumPy/SciPy로 실행했다. 공개 출처의 URL, 원저·공식 설명, 데이터와 코드의 이용조건은 구분한다. 명시적 이용허락을 확인하지 못한 자료는 자동으로 오픈소스로 분류하지 않는다.

## 0. 이 시각의 결론

**공개 데이터 하나로 비용 절감, 정시율 비열등성, 주문 신규 차단 0건을 전부 검증하는 것은 불가능에 가깝다. 해당 세 가지와 동일 난수의 정책 짝, 현실 배포 가중치, 사건별 주문 ID까지 갖춘 자동차 공장 inbound 물류 공개 데이터는 not found.** 따라서 다음처럼 서로 독립적인 검증물을 조합하는 것이 권고안이다.

| 역할 | 우선 공개 자산 | 이 자산으로 반증할 수 있는 것 |
|---|---|---|
| 실제 온라인 실험의 무결성·공유 대조군·독립 보류 | Upworthy Research Archive 및 2024년 정정 | 잘못된 무작위배정, 대조군 중복, 탐색/확인 혼합 |
| 실제 임상시험의 다중 결과·데이터 정정 | International Stroke Trial v2 | 사건 시각 오류, 분모 변화, 다중 결과 보고 |
| 비용과 비열등성 결합의 외부 정답 사례 | OVIVA 임상·경제평가의 공개 집계표와 SAP | 비용 개선만으로 채택하는 판정, NI 방향 및 경계 혼동 |
| 통계 구현의 독립 비교 | rpact, ratesci | NI 경계·검정 방향·독립/짝지은 비율의 혼동 |
| 정책 선택과 안전 확인 분리 | Seldonian Engine 및 Experiments | 확인 표본 재사용, 실패 시에도 정책을 반환하는 오류 |
| 사후 로그에서의 정책 추정 | Open Bandit Dataset/Pipeline | 미기록 행동 확률, support 부재, 선택된 관측만으로 효과를 단정하는 오류 |
| 실제 경로 문제의 판·제약 검사 | EURO Meets NeurIPS VRP 2022 | 누락 주문을 저비용으로 인정, 미래 주문을 미리 보는 정책, 보류판 과적합 |
| 고장 과대표집 및 독립 세계 단위 | Tennessee Eastman Process 추가 데이터 | 틱을 독립 n으로 세는 오류, 고장별 분모·시드 혼동 |
| 보상과 안전 비용의 분리 | Safety-Gymnasium | 평균 보상 또는 비용으로 안전 위반을 상쇄하는 오류 |

근거의 종류와 한계는 아래 각 절의 원문 URL에 기록한다. 이 표의 자산 간 결합은 [제안]이지 발표된 하나의 통합 벤치마크가 아니다.

## 1. (a) 공개 근거를 재사용하기 위한 최소 계약

### 1.1 결정 단위와 접근 가능한 정보

[제안] TAKT는 정책을 실행하는 코드와 정책을 채택하는 평가기를 별도 버전으로 관리한다. 온라인 정책은 해당 시점까지 관측된 주문, 재고, 센서, 차량 및 설비 상태와 사전 정의한 추정모델만 접근한다. 미공개 미래 주문, 난수 실현값, 고장 정답, 보류판의 실제 성적은 평가기 전용이다. 동적 경로 대회에서 요청이 시간에 따라 공개되고 제출 코드가 별도의 환경에서 실행되는 구조가 이 경계를 검사하는 외부 사례다. Kool et al., NeurIPS 2022 Competition Track, PMLR 220:35–49, 권두 PDF 2023, §2–3: https://proceedings.mlr.press/v220/kool23a/kool23a.pdf .

평가기의 입력 단위는 한 시나리오의 독립 외생 세계에서 기준 정책 B와 후보 정책 A를 함께 평가한 짝이다. 임상 데이터의 독립 환자 및 온라인 데이터의 실험/노출 단위를 무조건 TAKT의 주문 또는 틱에 대응시키지 않는다. 독립 시뮬레이션 실행을 분리하는 실제 데이터 사례: Rieth et al., 2017, AHFE, https://doi.org/10.7910/DVN/6C3JR1 ; https://link.springer.com/chapter/10.1007/978-3-319-60384-1_6 .

정책 선택 자료와 확인 자료를 분리하는 실행 가능한 구현은 Seldonian Toolkit이다. https://seldonian-toolkit.github.io/Engine/build/html/_autosummary/seldonian.seldonian_algorithm.SeldonianAlgorithm.html .

[내부] 프로젝트의 Leipzig 판은 24,780틱(1틱 30초), 약 8.6일로 설명되어 있으며 현재 활성 정책 대비 비용과 정시율, 신규 차단·법규 위반을 평가한다. 고장 주입 분석은 AMS의 실제 고장 해결 여부와 경제성을 함께 다룬다. 출처: 대화에 제공된 00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md; 공개 URL, 실제 원시 로그 및 코드 버전은 not found. 이하에서 제시한 새 수치와 기준은 내부 측정 사실로 취급하지 않는다.

### 1.2 검증 가능한 estimand 및 데이터 명세

층 h는 판, 부하, 고장 유형/심각도 등 사전 정의한 배포 층, i는 층 내 독립 외생 세계, a는 팔(B=0, A=1)이다. $W_h$는 배포 모집단의 층 비중, $n_h$는 평가 표본의 독립 세계 수이다. 과대표집된 고장 수와 배포 비중은 별도로 저장한다.

$$
\Delta_C=\sum_hW_h E(C_{1hi}-C_{0hi}\mid h),\qquad \sum_hW_h=1.
$$

$C_{ahi}$는 동일 기간의 완결 장부 총비용(비용 단위/실행). 후보−기준으로 정의하므로 음수가 좋다. 기준 비용이 고정된 경우와 랜덤인 경우의 비율 추정은 구분한다. 실제 배포 가중치, 비용 단위 환산, 경제적 최소 절감폭, 정시율 허용폭은 not found.

정시율 $O_{ahi}=K_{ahi}/N_{hi}$, $N_{hi}$는 양 팔에 공통인 사전 지정 납기 코호트의 작지 수, $K$는 그중 납기 내 정상 완료된 수. $D^O_{hi}=O_{0hi}-O_{1hi}$는 정시율 악화(비율), 100배 하면 pp. $N=0$은 기회 없음이지 100% 성공이 아니다. 주문량 가중 estimand가 필요하면 $\sum W_h E[K]/\sum W_h E[N]$을 사용한다고 사전 지정한다. 이 정의는 [제안]이며, 공개 A/B 데이터의 클릭/노출 분모 명시 사례 https://upworthy.natematias.com/about-the-archive.html 와 임상시험의 환자 코호트/결측 구분 사례 https://www.ncbi.nlm.nih.gov/books/NBK544625/ 에 대응한다.

신규 차단은 동일 외생 작지 ID 집합 J에 대해 정책 A에서 차단된 ID 집합 $B_1$과 기준의 차단 ID 집합 $B_0$를 비교한다.

$$
Z_{hi}=|B_{1hi}\setminus B_{0hi}|,\qquad E_{hi}=\mathbf1(Z_{hi}>0).
$$

$Z$의 단위는 작지 건/실행(중복 이벤트를 작지 하나로 정규화). $E$는 신규 차단이 하나라도 생긴 세계의 지시변수. $|B_0|-|B_1|$의 순차이와 다르다. 신규 차단을 법적 위반과 동일시하지 않고 각 사건 정의·범위를 계약에서 승인받는다. 이 ID 기반 정의의 자동차 전용 공개 정답 데이터: not found. 그러나 대회에서 각 고객 방문과 시간창을 별도 제약으로 검사하는 패턴은 재사용할 수 있다. https://proceedings.mlr.press/v220/kool23a/kool23a.pdf .

| 필드 묶음 | 필수 명세 | 공개 참조 구조 |
|---|---|---|
| provenance | source URL, dataset version, licence, sha256, generator version, contract hash, 기준 정책 및 후보 hash | IST 정정판과 원본 분리 https://doi.org/10.7488/ds/104 |
| design | population_id, stratum_id, target_weight, selection_probability, split, independent_world_id, baseline_id, arm_id | Upworthy의 실험 ID 및 보류 분할 https://upworthy.natematias.com/about-the-archive.html |
| decision | decision_time, allowed observation snapshot, exogenous trace hash, action, legal validator result | VRP 환경 https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| outcomes | full cost, cost component, due cohort count, on_time count, blocked IDs, legal violation IDs, outcome missingness, fallback, horizon | OVIVA 결과 표 https://www.ncbi.nlm.nih.gov/books/NBK544625/ |
| acceptance | estimand, direction, margin, alpha, denominator, interval, number of independent units, failure state | rpact NI 경계 API https://docs.rpact.org/reference/getSampleSizeRates.html |
| validation | candidate-set access log, safety-set seal, control case, expected result, actual result, invalidation reason | Seldonian split/safety test API https://seldonian-toolkit.github.io/Engine/build/html/_autosummary/seldonian.seldonian_algorithm.SeldonianAlgorithm.html |

## 2. (d) 실제 온라인 실험 자료

### D01. Upworthy Research Archive — 공유 대조군·표본 무결성의 첫 번째 데이터

- 원저: J. Nathan Matias, Kevin Munger, Marianne Aubin Le Quere, Charles Ebersole (2021), Scientific Data 8:195, https://doi.org/10.1038/s41597-021-00934-7 .
- 다운로드: https://osf.io/jd64p/ ; 변수 설명 및 접근 안내 https://upworthy.natematias.com/about-the-archive.html . OSF 직접 열기는 403으로 실패했으며 원저와 프로젝트 사이트에서 데이터 위치 및 조건을 확인했다. 개별 다운로드 바이트/hash: not found.
- 크기: 2013년 1월~2015년 4월, 실험 32,487개, 팔 150,817개, 배정 538,272,878건. 분석용 원래 분할은 탐색 4,873개, 확인 22,743개, 보류 4,871개 실험. 파일은 시험 팔별 집계이며 배정 수를 고유 사용자 수라고 읽지 않는다. 출처: 원저 Usage Notes https://www.nature.com/articles/s41597-021-00934-7 .
- 라이선스: 원저 Usage Notes에 데이터 CC BY 4.0 명시. 인용·변경 표시 등의 조건은 https://creativecommons.org/licenses/by/4.0/ . 분할 생성 코드도 archive에 있다고 논문에 기재되어 있으나 코드 별도 라이선스와 실제 파일 버전은 not found.
- 관측 항목: clickability_test_id, impressions, clicks, package/headline, eyecatcher_id, winner 등의 열. 실제 이미지와 개별 이용자 연쇄 행동은 제공하지 않는다. significance 열은 계산법을 복구하지 못한 편집용 값이며 통계적 p값으로 이용하지 않는다. https://upworthy.natematias.com/about-the-archive.html .

**알려진 결함 — 반드시 정상 대조군과 오염 대조군으로 분리:** 저자 정정(2024), Scientific Data 11:765, https://doi.org/10.1038/s41597-024-03600-w . 2013-06-25~2014-01-10의 7,004개 실험(약 22%)에서 무작위배정이 제대로 작동하지 않았을 가능성이 드러났다. 캐시가 한 팔만 높은 빈도로 전달했을 수 있다는 설명은 저자의 가설이고 정확한 구성 정보는 확보되지 않았다. 문제 기간은 인과 분석에서 제외할 것을 권고하며 problem 표시가 제공된다. 이는 단순한 가설 검정만으로 데이터 생성의 정상성을 보장할 수 없음을 보여주는 매우 좋은 실패 사례다.

[제안] 보류 집합에서 정상으로 분류된 시험 중 팔이 2개 이상인 것을 사용한다. 공유 기준 팔은 winner가 아니라 사전 고정된 정렬키(예: package ID)로 정한다. 같은 실험의 팔마다 클릭률을 구해 후보 차이를 계산한다. 배정이 균등으로 예정된 실험에 한해서

$$
X^2_e=\sum_{a=1}^{k_e}\frac{(N_{ea}-N_e/k_e)^2}{N_e/k_e},\qquad CTR_{ea}=K_{ea}/N_{ea}.
$$

$N_e=\sum N_{ea}$ 총 배정 건, $N_{ea}$ 팔 a의 노출 수, $K_{ea}$ 클릭 수, $k_e$ 팔 수. 예정 배정 비율이 다르면 $N_e/k_e$ 대신 $N_ep_{ea}$를 사용하며 계획 배정 비율을 확인할 수 없는 시험은 SRM 자동 판정 대상에서 제외하거나 가정 기반 검사로 표시한다. 다수 시험에 단일 임계 p값을 기계적으로 적용하는 것과 실제 오류 구간 탐지의 검증을 구분한다. 알려진 오염 기간을 기준으로 flag 탐지율, 정상 기간 flag 비율, 기간별 불균형 분포를 보고한다. 문제 표시가 모든 단일 시험의 확정된 오류 여부를 뜻하지 않으므로 탐지율을 완벽한 ground truth로 해석하지 않는다. 근거: 정정 논문의 기술적 검증 및 날짜별 제외 지침 https://www.nature.com/articles/s41597-024-03600-w .

[검증 가능] 팔별 분모·기준 팔 재사용, 분할 단위가 experiment_id인지, A/B 데이터 품질 검사 및 오류 격리. [검증 불가] 클릭 외의 독립 안전 지표, 주문의 반사실 짝, 비용·현장 법규, 신규 차단 ID. 원시 사용자 단위 결합 자료 not found. 기사·기간 간 독립성도 자동 가정하지 말고 메타분석 시 군집 구조를 고려한다.

### D02. Open Bandit Dataset / Open Bandit Pipeline — 관측 정보와 행동 확률 검증

- 원저: Yuta Saito, Shunsuke Aihara, Megumi Matsutani, Yusuke Narita (2021), NeurIPS Datasets and Benchmarks, https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html .
- 데이터: https://huggingface.co/datasets/zozonext/open-bandit (공급자 ZOZO NEXT). 소규모 예제와 코드: https://github.com/st-tech/zr-obp 및 https://github.com/st-tech/zr-obp/tree/master/obd .
- 이용조건: 공개 데이터 카드 CC BY 4.0, 코드 Apache-2.0(저장소 LICENSE); 데이터와 코드를 따로 기록. https://huggingface.co/datasets/zozonext/open-bandit ; https://github.com/st-tech/zr-obp .
- 크기/조건: 2019년 11월의 7일, random 및 Bernoulli Thompson Sampling 로그, all/men/women 캠페인. 저자 설명 약 2,600만 행(노출/추천 기록). 조사 시 데이터 뷰어는 약 2,293.7만 추정 행과 11.7GB를 표시했다. 데이터 카드 수치와 뷰어 추정값의 정확한 차이 원인은 not found. 데이터 subset별 실제 행 수와 파일 manifest를 직접 집계하여 사용해야 한다. https://github.com/st-tech/zr-obp ; https://huggingface.co/datasets/zozonext/open-bandit .
- 열: context, timestamp, action/item ID, position, 클릭 이진 결과, propensity. 익명화된 특징이며 사람/세션의 장기 반사실 궤적을 자동 복구할 수 없다.

[확립/조건부] 기록 정책 $\mu(a|x)$와 평가 정책 $\pi(a|x)$, 결과 $r_i$에 대해 inverse propensity scoring:

$$
\widehat V_{\rm IPS}(\pi)=\frac{1}{n}\sum_{i=1}^n w_i r_i,\quad
w_i=\frac{\pi(a_i|x_i)}{\mu(a_i|x_i)},\quad
ESS=\frac{(\sum_i w_i)^2}{\sum_i w_i^2}.
$$

$n$은 로그 행 수, $r$은 클릭 0/1, $V$는 노출당 기대 클릭, $w$는 무차원, ESS는 가중치 집중 진단값으로 독립 환자/세계 수의 대체물이 아니다. $\pi>0$인 행동에서 $\mu>0$인 support 조건이 필요하다. 단순 로그 기반 평균은 문맥·행동 확률을 무시한다. 논문과 파이프라인의 OPE 구현·벤치마크 https://arxiv.org/abs/2008.07146 ; https://github.com/st-tech/zr-obp .

[제안] 무작위 정책 로그로 다른 정책 가치 추정 → 해당 정책 자체의 로그에서 실현한 가치와 비교하는 외부 검산. campaign/position 및 접근 가능한 특징을 명시하고 작은 propensity, 잘못된 propensity, 누락된 행동을 주입한다. 해당 행동의 support가 사라진 사례에서 효과 추정이 계속 확정되면 로그 기반 평가 모듈을 무효화한다. 실제 원본 OPE 표의 이번 조사 재실행은 not found.

[검증 불가] 후보가 현재 팔과 다른 행동을 한 이후 공장 재고/트럭 상태가 연쇄적으로 바뀌는 장기 반사실, ID별 신규 차단 또는 비용과 안전의 동시 가설검정. 단일 행동 IPS를 공장 전체 정책의 장기 비용에 그대로 적용하지 않는다. TAKT에서 두 팔 재실행이 가능하면 직접 짝 비교가 우선이며 OPE는 제한된 관측 로그 검증용이다.

## 3. (d) 공개 임상 데이터 및 비열등성·경제성의 정답 사례

### D03. International Stroke Trial (IST) v2 — 진짜 다중 결과와 정정판

- 원저: International Stroke Trial Collaborative Group (1997), The Lancet 349:1569–1581, https://doi.org/10.1016/S0140-6736(97)04011-7 .
- 데이터 논문: Peter A. G. Sandercock, Maciej Niewada, Anna Członkowska 및 IST Collaborative Group (2011), Trials 12:101, https://doi.org/10.1186/1745-6215-12-101 .
- 데이터 다운로드: University of Edinburgh DataShare v2, https://doi.org/10.7488/ds/104 ; 상세 파일 목록 https://datashare.ed.ac.uk/items/91709c88-d913-45d8-8019-380027133d54 . 정정 CSV IST_corrected.csv 4.58MB, 변수 사전 CSV/PDF, 프로토콜 및 정정 설명을 함께 확보한다.
- 크기: 환자 19,435명, 무작위배정 시점과 조기 결과(14일 또는 그 이전 퇴원 시점), 6개월 결과. aspirin/heparin 비교의 factorial 설계. 출처: 데이터 레코드, 원저 DOI 위와 동일.
- 라이선스: 데이터 제공처 End-user Licence 원문은 ODC Attribution (ODC-By)이다. https://datashare.ed.ac.uk/bitstreams/4ea1fbdb-9b64-4172-aa85-aa0f89dab6c4/download ; 요약 https://opendatacommons.org/licenses/by/ . DB 사용·수정·재배포와 출처표시의 조건을 정하며 개별 내용의 모든 권리나 개인정보 규칙까지 자동 면제하지 않는다.
- 알려진 결함: 2012년 정정에서 익명화 과정 중 사건 날짜 관련 변수 오류를 명시. 원본과 정정본을 함께 유지하며 정정판 사용을 권고한다. Sandercock et al., Trials 13:24 (2012), https://doi.org/10.1186/1745-6215-13-24 . 원본 CSV를 정정판으로 착각하면 시간 기반 성과가 달라질 수 있다.

[제안] 시험 단위는 무작위배정 환자이며 같은 환자의 조기/6개월 기록을 두 독립 환자로 세지 않는다. 사건 지표 위험률 $\hat p_a=x_a/n_a$는 팔 a의 사전 정의한 사건 수 $x_a$, 해당 추정대상의 환자 수 $n_a$로 계산한다. 고정 cohort, 결측 처리, factorial 비교에서 어느 팔을 합치는지 먼저 명시한다. 초기 상태/사건 시각/최종 상태가 별개인 TAKT 사건 스키마를 검산하기 위해 두 버전으로 동일 평가를 반복하고 데이터 버전 변경이 근거 재판정을 유발하는지 시험한다. 임상 데이터의 실제 재분석 수치: not found.

[검증 가능] 환자 단위 및 반복 관측, 임상 사건별 분모, 데이터 정정판 provenance, endpoint 다중성 기록. [검증 불가] 동일 환자의 양 치료 반사실, 자동차 비용, 물류 장부, NI 허용폭의 현장 전이. IST 자체를 본 과제와 동일한 비용+NI 채택 시험이라고 부르지 않는다.

### D04. OVIVA — 비용 우월성과 효과 비열등성의 공개 집계 회귀시험

이 자료는 완전 공개 IPD가 아니므로 D03과 구분한다. 그러나 실제 임상적 비열등성 및 별도의 경제평가가 같은 시험을 사용하여, 이번 질문과 구조적으로 특히 가까운 공개 정답 사례다.

- Ho-Kwong Li, Ines Rombach, Rhea Zambellas et al. (2019), NEJM 380:425–436, https://doi.org/10.1056/NEJMoa1710926 ; 결과 및 방법 https://www.nejm.org/doi/full/10.1056/NEJMoa1710926 .
- Matthew Scarborough, Li, Rombach et al. (2019), Health Technology Assessment 23(38), 공개 보고서 https://www.ncbi.nlm.nih.gov/books/NBK544619/ ; 결과 https://www.ncbi.nlm.nih.gov/books/NBK544625/ ; SAP Appendix 1 https://www.ncbi.nlm.nih.gov/books/NBK544614/ ; 등록 ISRCTN91566927.
- Nicola McMeekin, Claudia Geue, Andrew Briggs, Ines Rombach et al., Wellcome Open Research (2019), 4:108, 경제평가 https://pmc.ncbi.nlm.nih.gov/articles/PMC6944252/ ; 색인 https://pubmed.ncbi.nlm.nih.gov/31930174/ .
- 접근: 집계 결과 및 SAP는 공개 열람 가능. NIHR 보고서는 개인 연구/학습의 복제, 적절한 인용 및 광고와 무관한 학술지 사용을 허용하고 상업 복제는 허락 문의가 필요하다고 명시한다. https://www.ncbi.nlm.nih.gov/books/NBK544614/ . NEJM 본문은 저작권 보호. 보고서의 데이터 공유 진술은 저자에게 신청 후 검토를 거쳐 익명화 데이터 제공 가능이라고 설명한다. https://eprints.whiterose.ac.uk/180191/1/3029800.pdf (Data-sharing statement). 무제한 직접 다운로드 IPD, IPD 재배포 라이선스, 저자 분석 코드 공개 저장소: not found. 공개 결과를 직접 인용/검산하는 것과 환자별 데이터를 취득해 재분석하는 것은 다르다.

공개 수치의 정확한 단위·조건:

| 항목 | 원저 보고 | 출처 |
|---|---|---|
| 모집단·기간 | 뼈/관절 감염 치료 성인 1,054명, 두 팔 각각 527명, 26 영국 기관, 치료 전략 첫 6주, 평가 1년 | https://www.nejm.org/doi/full/10.1056/NEJMoa1710926 |
| 임상 NI 허용폭 | 치료 실패 위험 차이 7.5pp | https://www.nejm.org/doi/full/10.1056/NEJMoa1710926 |
| 관측 가능 primary | 경구 67/509, 정맥 74/506, 결측 39/1054 | https://www.nejm.org/doi/full/10.1056/NEJMoa1710926 |
| 주 ITT 효과 | 경구−정맥 −1.4pp, 양측 90% CI [−4.9, +2.2]pp; 95% CI [−5.6, +2.9]pp | https://www.nejm.org/doi/full/10.1056/NEJMoa1710926 |
| 비용 | 경구가 환자당 £2,740 저렴, 절감액 양측 95% CI [£1,488, £3,992], 12개월 NHS·사회서비스 관점, 2015 GBP | https://pmc.ncbi.nlm.nih.gov/articles/PMC6944252/ |
| 중대한 이상사건 | 정맥 146/527, 경구 138/527; p=0.58 | https://www.nejm.org/doi/full/10.1056/NEJMoa1710926 |
| 알려진 한계 | open-label, 결측과 imputation, 하위군 검정력 제한, 1년 이후 재발 배제 불가 | https://pubmed.ncbi.nlm.nih.gov/31373271/ |

[확립/조건부] 악화 방향이 양수일 때 비열등성 판단은 위험 차이의 상한 U가 margin m보다 작은지로 검산한다. 위 공개 사례에서 90% 상한 2.2pp < 7.5pp이며 비용 절감 하한 1,488 GBP > 0이다. 비용을 후보−기준으로 바꾸면 구간은 [−3,992, −1,488] GBP/환자다. 같은 데이터에서 1pp margin으로 바꾼 가상의 회귀시험은 상한 2.2pp > 1pp로 NI를 입증하지 못한다. 이 1pp는 실제 시험의 허용폭이 아니며 경계 구현 확인용으로만 사용한다. 90% 및 95% 양측 구간을 혼용하여 하나의 공통 오류율을 주장하지 않는다. 프로젝트 계약의 alpha로 재검정하려면 원자료 또는 필요한 통계량이 있어야 한다.

[제안] 비용/NI 상한만 입력하는 deterministic reference fixture로 위 사례를 저장한다. 집계 효과와 CI만 검산하며 이를 원자료 재분석으로 부르지 않는다. 안전 지표의 p=0.58은 신규 안전 사건이 없다는 뜻이 아니다. 별도 무관용 안전 사건의 개인별 반사실 정보는 not found. 따라서 이 fixture의 전체 채택 결과는 안전 gate 미검증 상태이지 ACCEPT가 아니다. 임상 7.5pp 또는 £ 절감액을 물류 마진으로 전이할 근거: not found.

### D05. 등록된 NI margin의 감사 자료 — 보고 편향 자체를 측정

Camille Reinaud, Sandra Mavoungou, David Hajage et al. (2025), JAMA Network Open 8(4):e253569, https://doi.org/10.1001/jamanetworkopen.2025.3569 ; https://pubmed.ncbi.nlm.nih.gov/40193075/ . 두 시기 임상시험 266건(2010–2015 완료)과 327건(2022–2023 최초 등록)의 등록 시 NI margin 보고율이 각각 3.0%, 9.2%였다고 발표했다. 논문은 CC BY 공개. PMC 전문 재열람은 CAPTCHA 때문에 실패했으며 공개 초록/색인에서 결과를 확인했다. 연구자 수준 원시 추출표 및 분석 코드에 대한 재사용 라이선스·다운로드 위치: not found.

[제안] 이 수치를 비용 허용폭으로 쓰지 않고, TAKT 지식베이스 자체의 연구 계약 완전성 지표를 정의한다. 등록 전에 margin·단위·결정 규칙·estimand를 명시한 시험 수를 전체 등록 시험 수로 나눈다. 목표 100%는 본 과제 제안이며 외부 연구의 표준값이 아니다. 결과 작성 시점에만 margin이 추가된 건은 사전 계약 누락으로 표시한다.

## 4. (b,d) 공개 통계 구현과 재현 패키지

### T01. rpact — 임상 NI·표본 수·순차 평가의 독립 검산 도구

Gernot Wassmer, Friedrich Pahlke 및 기여자, R 패키지 rpact. 공식 CRAN 페이지 https://cran.r-project.org/web/packages/rpact/index.html ; https://github.com/rpact-com/rpact ; 패키지 DOI https://doi.org/10.32614/CRAN.package.rpact . 검토한 CRAN 페이지 버전 4.4.0, LGPL-3. 다른 미러에서 5.0.0도 표기되어 있으므로 최신판이라고 단정하지 않고 검증 시 실제 사용 버전 및 종속성 lock을 기록한다. 패키지 설치 크기, 검증 완료 테스트 개수: not found.

설치: R에서 install.packages("rpact"). getSampleSizeRates, getSampleSizeMeans 등은 thetaH0 인수로 NI 경계를 명시하고 단측 방향을 설정할 수 있다. https://docs.rpact.org/reference/getSampleSizeRates.html ; https://docs.rpact.org/reference/getSampleSizeMeans.html .

~~~r
library(rpact)
# 예시: 독립 두 팔의 유해 사건률. 실제 TAKT 짝 분석에는 그대로 쓰지 않는다.
# 후보의 실패율 pi1이 기준 pi2보다 0.02 넘게 크면 허용하지 않는다.
getSampleSizeRates(groups=2, sided=1, alpha=.025, beta=.2,
                   thetaH0=.02, pi1=.10, pi2=.10,
                   directionUpper=FALSE)
~~~

이 호출은 검산 계획 예시이며 R 설치/실행은 하지 않았다. [검증 가능] 고정/순차 시험의 방향·alpha·beta·마진 입력, 독립 두 팔의 검정력 대조. [검증 불가] 같은 시드의 다중 정책 짝, 희귀 고장 층화와 공유 기준을 자동 해결하는 전체 TAKT 판정 엔진. 독립 두 팔 공식에 주문 수를 넣어 표본 크기를 계산하면 잘못된 적용이다. 패키지 버그 목록 https://github.com/rpact-com/rpact/issues ; 본 계약에 특화된 확인된 계산 결함: not found. 공식 문서상 validated라는 표현이 우리 환경·시뮬레이터의 규제 검증을 보장하지 않는다.

### T02. ratesci — 짝지은 이진 사건의 위험차 구간

Peter J. Laud 등 R ratesci, 문서 https://petelaud.github.io/ratesci/index.html ; 설치 install.packages("ratesci"), 소스 https://github.com/petelaud/ratesci ; CRAN 패키지 설명 https://cran.rstudio.com/web/packages/ratesci/ratesci.pdf (검색 기록 version 1.1.1, GPL >=3). 설치 크기: not found. paired contrasts https://cran.rstudio.org/web/packages/ratesci/vignettes/paired_contrasts.html ; pairbinci API https://search.r-project.org/CRAN/refmans/ratesci/html/pairbinci.html .

서로 독립인 세계에서 양 정책의 이진 결과가 쌍으로 있다면 2×2 행렬:

| | 기준 사건 있음 | 기준 사건 없음 |
|---|---:|---:|
| 후보 사건 있음 | a | b |
| 후보 사건 없음 | c | d |

$N=a+b+c+d$ 독립 세계 수, $\hat p_1=(a+b)/N$, $\hat p_0=(a+c)/N$, $\widehat{RD}=(b-c)/N$. 여기서 b는 후보만 사건이 난 세계 수, c는 기준만 사건이 난 세계 수. 사건을 공통 ID를 가진 개별 주문이 아니라 세계 수준 지시자로 먼저 정의한다. 문서의 짝 risk difference 정의와 Tango score 계열을 검산에 활용한다.

~~~r
library(ratesci)
pairbinci(c(2,1,8,89), contrast="RD", level=.95, method_RD="Score")
~~~

[제안] 위 고정 fixture에서는 RD=(1−8)/100=−0.07이지만 신규 사건 b=1이므로 무관용 gate는 실패한다. 통계적 위험 차이 개선이 안전 gate 통과를 뜻하지 않는 반례다. 양측 95% interval 상한을 단측 97.5% 상한으로 해석할 때는 해당 방법의 꼬리 구성 및 포함률을 문서/시뮬레이션에서 확인한다. 사건이 모두 0인 작은 표본에서는 구간을 별도로 검산한다.

[조건부/알려진 제한] 최근 문서의 paired SCAS 관련 일부 방법은 Laud (2026, under review)로 기재되어 있고 비율/위험차의 여러 근사 방법이 존재한다. 경계·희귀 사건 포함률을 실험하지 않은 채 최신 방법을 기본 채택하지 않는다. 기존 score 방법과 exact binomial 세계 단위 상한을 분리한다. API가 기대하는 독립 짝 조건을 만족하지 않는 주문 수준 군집에는 직접 적용하지 않는다. 코드 결함 현황은 https://github.com/petelaud/ratesci/issues ; 특정 TAKT 오류 검증은 not found.

### T03. Seldonian Toolkit — 선택 후 안전 시험의 실행 구조

Philip S. Thomas, Bruno Castro da Silva, Andrew G. Barto, Stephen Giguere, Yuriy Brun, Emma Brunskill (2019), Science 366:999–1004, https://doi.org/10.1126/science.aag3311 ; 저자 공개 경로 https://aisafety.cs.umass.edu/paper.html .

- Engine: https://github.com/seldonian-toolkit/Engine ; Experiments: https://github.com/seldonian-toolkit/Experiments ; 조직 설명 https://github.com/seldonian-toolkit . 두 저장소 BSD-3-Clause. clone 또는 공식 설치 설명을 따른다. tutorial https://seldonian.cs.umass.edu/Tutorials/tutorials/alg_details_tutorial/ ; API https://seldonian-toolkit.github.io/Engine/build/html/_autosummary/seldonian.seldonian_algorithm.SeldonianAlgorithm.html .
- 크기: 정적 데이터 단일 개수 대신 코드·여러 예제·실험 저장소 형태. 전체 바이트, 특정 실험의 데이터 라이선스·모든 테스트 재현 결과: not found. BSD 코드 라이선스를 예제별 외부 데이터에도 자동 적용하지 않는다.
- API의 실제 설계: candidate_selection 및 safety_test, 실패 시 NSF(no solution found), 각 제약 상한을 얻는 get_st_upper_bounds. RLSpec에는 frac_data_in_safety=0.6 기본값과 별도 candidate_dataset/safety_dataset 입력이 있다. https://seldonian-toolkit.github.io/Engine/build/html/_autosummary/seldonian.spec.RLSpec.html . 60%는 패키지 기본 설정이지 TAKT의 최적 배분 증거가 아니다.

수학적으로 알고리즘 $A(D)$는 자료 D에서 정책을 반환하며, 제약 $g_j(\pi)\le0$와 허용 실패확률 $\delta_j$가 정의된다. 저자 튜토리얼에서 각 제약의 실패확률을 제어하기 위해 독립 안전 자료에서 신뢰 상한을 사용한다.

$$
U_j(D_s,\pi_c)\le 0\ \forall j \quad\Longrightarrow\quad \text{return }\pi_c;
\quad\text{otherwise NSF}.
$$

$D_s$는 후보 선택에 사용하지 않은 안전/확인 표본, $\pi_c$는 고정 후보, $U_j$는 제약 함수에 대한 상한. 제약별 오류율 보장과 여러 제약 동시 보장은 구분하며, 필요한 경우 제약 가족에 $\delta$를 배분한다. 튜토리얼의 후보 단계는 안전시험의 t 구간 폭을 두 배로 예측하는 heuristic을 보여주지만 안전 보장 자체는 실제 별도 시험의 가정 및 성질에 의존한다. https://seldonian.cs.umass.edu/Tutorials/tutorials/alg_details_tutorial/ .

[제안] 우리 계약에 필요한 것은 Python 학습 엔진 전체 도입보다는 API 설계와 자료 접근 봉인이다. 현재 정책을 fallback으로 유지하고, 개발판에서 후보를 고른 뒤 확인판에서 실패하면 새 정책을 반환하지 않는다. 사전 고정 후보 하나에 대해 모든 비용/가드레일 통과라는 IUT 결정과, 각 제약에 대한 개별 동시 안전 주장은 별개다. 안전 정답을 미리 읽거나 확인 실패 후 다른 후보를 같은 자료로 반복 평가하면 방법의 보장 근거가 무너진다.

[검증 가능] split 단위, 후보 고정, 실패 반환, constraint 별 근거 저장. [검증 불가] 이 소프트웨어의 t 근사가 임의의 희귀 고장·중꼬리 비용·상관 세계에 맞는지, 제약이 실제 안전 규칙과 동등한지, p=0을 증명하는지. 문서가 pre-release로 표시되어 있어 버전을 고정하고 독립 회귀시험이 필요하다. 해당 TAKT 적용의 알려진 버그·성공 사례: not found.

## 5. (d) 산업·경진대회 벤치마크

### B01. EURO Meets NeurIPS 2022 Vehicle Routing Competition — 물류의 실행 가능한 외부 판

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, PMLR 220:35–49 (NeurIPS 2022 Competition Track; PDF 권두 2023), https://proceedings.mlr.press/v220/kool23a.html ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf .

- 공식 quickstart, 인스턴스, baseline(HGS-VRPTW) 및 평가 controller: https://github.com/ortec/euro-neurips-vrp-2022-quickstart . clone 후 README의 환경 준비 및 controller 실행 절차 이용. 코드 MIT, 데이터 CC BY-NC 4.0 명시. 데이터의 비상업 제한 때문에 상용 게임 재배포나 상용 목적 사용에 곧바로 승인된 데이터로 취급하지 않는다. https://creativecommons.org/licenses/by-nc/4.0/ .
- 규모: 공개 정적 문제 250개, 고객 200–900명. 실제 미국 식료품 배송 데이터를 익명화. 동적 문제는 정적 문제에서 epoch당 요청 100개를 표집한 뒤 불가능한 시간창을 거르는 방식으로 5–9 epochs를 구성. 최종 평가는 비공개 시험 인스턴스 100개로 상위 10팀 평가; 공개 leaderboard 예선과 분리. 정확한 비공개 시험 원자료 다운로드/라이선스: not found. 공개 인스턴스 다운로드 크기/hash: not found. 근거: 논문 §3.
- 시간 및 점수: 정적 예선 3–8분, 결선 5–15분; 동적 예선 epoch당 1분, 결선 2분. 총 주행시간을 최소화. 정적/동적 순위의 평균으로 전체 대회 순위를 평가. https://proceedings.mlr.press/v220/kool23a/kool23a.pdf .
- 비교 재현의 추가 코드: OptiML 팀 https://github.com/N-Wouda/Euro-NeurIPS-2022 에는 controller 호출과 정적/동적 benchmark 및 tuning 스크립트가 공개되어 있다. 팀 저장소의 개별 라이선스 및 종속 HGS 라이선스 전체는 not found; 공식 quickstart와 같은 조건으로 단정하지 않는다.

문제 제약(논문 §2):

$$
\min \sum_{r\in\mathcal R}\sum_{(i,j)\in r}D_{ij},
\qquad e_i\le s_i^{start}\le l_i,\qquad \sum_{i\in r}q_i\le Q.
$$

$D_{ij}$는 주행시간(초), $r$은 route, $q_i$ 고객 수요량, $Q$ 차량 적재 용량(동일 수량 단위), $[e_i,l_i]$ 시간창, $s_i^{start}$ 서비스 시작 시각(초). 각 고객은 정확히 한 번 방문해야 한다. 시점별로 아직 공개되지 않은 요청은 알 수 없다. 동적 문제도 실현한 요청의 feasible dispatch가 요구된다.

[관행] 목표함수와 위반 불가 제약이 별도인 실제 경진대회다. 공개판/비공개판, 실행시간 제한, controller를 우리 계약의 직접 참조로 삼을 수 있다. [중요한 범위 차이] 대회는 차량 수가 무제한이고 비용은 운전시간 중심으로 서비스/대기시간·차량 수가 목적함수에 없다. 허브 복귀 전제와 단일 배송 시나리오가 우리 유한 트럭·공장 조립 상보성·휴식·도크·정지비용에 그대로 대응하지 않는다. 출처: 위 논문 §2–3. 동일 제약을 가진 자동차 입고 공급망 자료: not found.

[제안] 공개 인스턴스 중 사전에 manifest로 훈련/확인/최종 보류 판을 분리, 같은 동적 요청 stream으로 baseline/후보 controller를 실행한다. 기준과 후보의 완전한 요청 ID 목록 및 모든 route validator 오류를 저장한다. 한 요청을 일부러 누락한 후보가 주행비용이 감소하더라도 반드시 실패해야 한다. 아직 공개되지 않은 주문에 접근하는 정책도 실패해야 한다. 이 시험은 route validator와 정보 경계를 검증할 뿐 실제 공장 비용계약의 외적 타당성을 증명하지 않는다. 이번 연구에서 대회 재실행 및 hidden leaderboard 복원: not found.

### B02. Tennessee Eastman Process 추가 시뮬레이션 데이터 — 고장층·시드·분모의 외부 시험

Cory A. Rieth, Ben D. Amsel, Randy Tran, Maia B. Cook (2017), AHFE 2017, Advances in Human Factors in Robots and Unmanned Systems, pp.52–63, https://doi.org/10.1007/978-3-319-60384-1_6 ; Harvard Dataverse V1 https://doi.org/10.7910/DVN/6C3JR1 .

- 공개 취득: Dataverse DOI에서 네 RData 파일을 ZIP(약 1.3GB) 또는 개별 파일로 내려받는다. R의 load()로 읽을 수 있다. 원본 제공처의 public-domain dedication 및 이용동의에 따라 합법적인 복사·변형·배포 가능. CC0로도 소개되어 있지만 실제 취득 시 제공처의 이용동의 및 파일 권리를 우선 기록한다. https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/6C3JR1 . DOI 재열람은 로봇 검사/리다이렉션으로 실패했고 공급자 검색 인덱스의 라이선스 및 파일 설명과 논문 초록을 확인했다.
- 크기: fault 0(정상), 1~20(고장), 500 simulationRun 인덱스, 55열(고장/실행/샘플 식별 3개 및 process 변수 52개). train 500시점(25시간), test 960시점(48시간), 간격 3분, 고장 주입 각각 1시간과 8시간. train/test 실제 난수 시드는 서로 겹치지 않는 것으로 제공 설명에 기록되어 있다. 보조 데이터 설명 https://github.com/jonathanwvd/awesome-industrial-datasets/blob/master/markdown/additional_tennessee_eastman_process_simulation_data_for_anomaly_detection_evaluation.md .
- 명세상 행 수 계산: train 정상 500×500=250,000, train 고장 20×500×500=5,000,000, test 정상 500×960=480,000, test 고장 20×500×960=9,600,000. 총 15,330,000 시점 행. 이 수치는 설명에서 계산한 예상치로 이번 조사에서 실제 파일 행 수를 집계하지 않았다.
- 알려진 제한: 원저는 단일 시뮬레이션 예제에 의존한 평가 편향과 단일 지표가 숨기는 trade-off를 문제로 제기했다. https://link.springer.com/chapter/10.1007/978-3-319-60384-1_6 . 새 데이터는 특정 화학 공정의 합성 고장이고 고장 유형 균형은 실제 발생 빈도를 의미하지 않는다. 500 run 인덱스의 고장 간 공동 난수 생성 상세/모든 독립성, 오류가 정정된 버전, 실제 공장 fault prevalence: not found. 보수적으로 같은 run 인덱스와 동일 스트림이 공유될 수 있는지 확인할 때까지 블록으로 묶는다.

[제안] AMS 검증에서는 sample 행이 아니라 최소 (split, faultNumber, simulationRun) 묶음으로 분할하며, 여러 고장에 공통 난수 사용이 확인되면 run 상위 블록으로 묶는다. 각 실행에서 감지 여부, 고장 분류 정답 여부, 처음 감지까지의 지연(분), 정상 구간 false alarm 수를 계산한다. 예를 들어 $\mathrm{Recall}_h=\sum_i\mathbf1(\text{실행 i의 고장을 정해진 기간 내 감지})/n_h$이며 $n_h$는 적격 독립 실행 수다. 주입 시점은 평가기에만 주고 온라인 정책에 노출하지 않는다.

같은 시계열 행을 10번 복제했을 때 독립 실행 단위의 n과 SE가 변하면 판정기 오류로 처리한다. train에서 탐색한 감지기/분모를 test에서 고정해 평가한다. 고장 유형을 과대표집한 데이터로 실제 전체 공장 고장 해결률을 계산하려면 배포 비중이 별도로 필요하다. 이 데이터는 고장 감지/분류 및 반복 실행의 평가 단위를 검증할 수 있으나 후보 조치의 물리적 해결이나 비용·신규 차단을 검증할 수 없다. 동일 조건의 기준/후보 제어 정책과 비용 데이터: not found.

### B03. Safety-Gymnasium / SafePO — 목적함수와 안전 관측을 분리

Jiaming Ji, Borong Zhang, Jiayi Zhou et al. (2023), NeurIPS 36 Datasets and Benchmarks, https://papers.neurips.cc/paper_files/paper/2023/hash/3c557a3d6a48cc99444f85e924c66753-Abstract-Datasets_and_Benchmarks.html ; 환경 https://github.com/PKU-Alignment/safety-gymnasium ; 알고리즘 https://github.com/PKU-Alignment/Safe-Policy-Optimization .

- 공개 소스/취득: 환경은 Apache-2.0, README에 ZIP/Git 설치 방법 명시. SafePO의 별도 소스 및 종속 라이선스 검토가 필요하며 이번 조사에서 전체 종속 라이선스는 not found. 논문은 16개 SafeRL 알고리즘 구현을 설명한다. 환경에는 navigation/velocity/vision/multi-agent 계열 등이 있다. 고정된 전체 환경 수와 파일 크기는 버전별로 다르며 not found.
- 환경 API: step의 관측, reward, 별도 cost, terminated, truncated, info 반환으로 안전 비용을 보상과 분리한다. https://github.com/PKU-Alignment/safety-gymnasium .
- 알려진 제약/결함 기록: 공식 README는 이전 Safety-Gym 기반 오류 일부 수정, v1.1.0/v1.2.0의 PyPI 미배포(크기 제약) 및 Python 3.11 비호환(pygame)을 설명한다. 이 문서 시점의 제약이지 모든 후속 릴리스의 상태로 단정하지 않는다. 실제 우리 환경의 설치 성공: not found.

[조건부] 일반적인 constrained RL의 $\max E[\sum_t\gamma^t r_t]$ subject to $E[\sum_t\gamma^t c_t]\le d$에서 $r_t$는 보상, $c_t$는 별도 위반 비용, $\gamma$는 discount, $d$는 누적 위험 허용값이다. 기대 비용 제약은 개별 에피소드 무위반을 뜻하지 않는다. 논문 및 환경의 safety cost 구조를 참조하되, 우리 안전 gate는 평균 안전 cost뿐 아니라 세계별 사건 플래그를 기록하고 단 하나의 신규 사건도 veto한다. 명시적인 신규 차단 ID 짝 자료는 not found.

[제안] 최소 환경 하나(SafetyPointGoal1-v0)에서 정상 episode, 위험 사건이 발생하는 episode, 보상만 큰 episode를 분리해 수집하고 reward가 커도 신규 금지 사건이 발생하면 계약이 거부하는지 검사한다. Gym cost의 양수를 공장 법 위반과 동일시하지 않는다. 안전 이벤트 정의는 환경별로 검토한다. 실제 환경 실행 결과는 not found.

## 6. (b,c) 교차 검산에 사용할 수식·수치 — 자료와 전이 조건

### 6.1 층화 짝 비교와 공유 baseline

[확립, 유도] 독립 층의 짝 차이 $D_{hi}$에서 층별 평균 $\bar D_h$와 표본분산 $s_h^2$를 사용한다.

$$
\widehat\Delta=\sum_hW_h\bar D_h,\quad
V=\sum_h v_h,\quad v_h=W_h^2s_h^2/n_h,\quad
\nu=\frac{V^2}{\sum_h v_h^2/(n_h-1)},\quad
U=\widehat\Delta+t_{1-\alpha,\nu}\sqrt V.
$$

$V$ 단위는 효과 단위의 제곱, $\nu$ Welch–Satterthwaite 근사 자유도, $\alpha$ 단측 오류율, $U$ 악화 방향 상한. 독립 층과 세계, 유한분산, 작은 표본에서는 정규성에 가까운 대비 등이 전제다. 공유 상위 세계가 여러 층에 걸치면 위 독립 층 분산식이 성립하지 않을 수 있어 상위 세계 블록을 재표집하거나 공분산 항을 추가해야 한다. 짝 대비 평균에 대한 t 기반 안전 상한의 공개 구현 원리 https://seldonian.cs.umass.edu/Tutorials/tutorials/alg_details_tutorial/ ; 다수 독립 반복의 TEP 근거 https://doi.org/10.7910/DVN/6C3JR1 . 위 층화 식은 표본평균 분산의 합과 Welch 근사에서 유도한 프로젝트 적용 산식이다.

공유 기준 B에 후보 A, A'가 있을 때 $\operatorname{Cov}(A-B,A'-B)=\operatorname{Cov}(A,A')-\operatorname{Cov}(A,B)-\operatorname{Cov}(B,A')+\operatorname{Var}(B)$. 따라서 baseline 공유는 여러 후보 평가가 독립이라는 뜻이 아니다. 같은 시드·기준 팔을 재사용하는 대조군 구조를 Upworthy 팔별 자료로 검증할 수 있다. 비용의 연속분포와 실제 공장 짝 공분산은 내부 원자료가 필요하다(not found).

### 6.2 비용·가드레일·안전 결합

[제안] 비용 최소 절감액 $\eta\ge0$(비용/실행), 정시율 허용폭 $m_O$(비율) 및 다른 가드레일 허용폭 $m_j$를 확인 전에 결정한다.

$$
\mathrm{ACCEPT}=\mathrm{VALID}\land(U_C<-\eta)
\land\bigwedge_j(U_j<m_j)
\land(\sum Z=0)\land(\text{금지행위}=0)
\land(\mathrm{independent\ holdout\ pass})
$$

[확립] 하나의 사전 고정 후보에서 모든 필수 검정을 통과할 때만 채택하면, 합성 귀무가설은 적어도 하나의 개별 조건이 거짓이라는 합집합이다. 그중 참인 귀무 하나를 기각할 확률보다 모든 귀무 기각 사건 확률이 클 수 없다. 각 검정이 크기 alpha 이하일 때 단일 합성 채택의 오류율은 alpha 이하. 이 논리 자체는 지표의 독립성을 요구하지 않는다. 반대로 여러 후보 중 하나를 고르거나 각 지표의 동시 신뢰구간을 주장하는 문제는 별개다. 아래 §7.3은 공유 baseline의 선택 오류를 실제 합성 실행으로 보여준다. 후보 선택·확인 분리의 공개 구현 근거 https://seldonian-toolkit.github.io/Engine/build/html/_autosummary/seldonian.seldonian_algorithm.SeldonianAlgorithm.html ; 임상 NI 경계 수치 검산 https://www.nejm.org/doi/full/10.1056/NEJMoa1710926 .

[조건부] 통계적 안전 위험 상한을 추가하는 경우, 독립 동일 Bernoulli 세계 n개에서 사건 0건이면 $(1-p_U)^n=\alpha$를 풀어

$$p_U=1-\alpha^{1/n},\qquad n\ge\left\lceil\frac{\log\alpha}{\log(1-p_{\max})}\right\rceil.$$

$p$는 독립 세계에서 신규 차단 하나 이상이 발생할 확률, n은 세계 수, $p_U$는 단측 exact 상한. $p_{\max}$는 사용자가 승인해야 할 위험 한계이다. 여러 주문이 한 세계에서 상관될 때 주문 수를 n으로 넣지 않는다. 이항 분포의 0건 확률에서 직접 유도한 식이고, paired binary 구간과는 다른 목적이다. 세계별 독립성의 필요성은 TEP split과 Seldonian episode split을 참조할 수 있다. https://doi.org/10.7910/DVN/6C3JR1 ; https://seldonian-toolkit.github.io/Engine/build/html/_autosummary/seldonian.seldonian_algorithm.SeldonianAlgorithm.html .

| n (독립 세계) | 0건일 때 단측 97.5% 상한(직접 계산) |
|---:|---:|
| 15 | 21.802% |
| 100 | 3.622% |
| 200 | 1.828% |
| 368 | 0.9974% |
| 400 | 0.9180% |

공식에서 계산한 예시로 공개 물류의 실측 위험률이 아니다. p_max=1%라면 IID 조건에서 368개의 0건 세계가 필요하다. 과대표집 층을 통째로 IID로 간주하지 않는다. 층별 상한 $p_{Uh}=1-\alpha_h^{1/n_h}$, $\sum_h\alpha_h\le\alpha$일 때 union bound에 의해 동시 상한이 보수적으로 성립하며 배포 가중 위험 상한은 $\sum_hW_hp_{Uh}$이다(고정 W 전제). 중요 층의 상한을 별도로 요구할 수 있다. 무관용 veto는 관측 사건 한 건으로 실패, 위험 상한은 표본 충분성 조건이다. p=0을 유한 관측만으로 증명할 수 없다.

### 6.3 수치가 어디까지 전이되는가

| 외부 보고 수치 | 재사용 가능 범위 | 전이 불가 범위 | 원문 |
|---|---|---|---|
| Upworthy 22% 무작위배정 문제 구간 | 무결성 validator의 현실 오류 fixture | TAKT의 오류율이 22%라는 주장 | https://doi.org/10.1038/s41597-024-03600-w |
| OVIVA 7.5pp margin 및 90% CI | NI 상한·방향·경계 처리 검산 | 물류 정시율 허용 7.5pp | https://doi.org/10.1056/NEJMoa1710926 |
| OVIVA £2740/환자 절감 | 비용 효과의 부호/구간 및 관측기간 검산 | 우리 장부 절감액·최소 가치 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6944252/ |
| TEP 500 반복, 20 fault | 고장층, 보류 split, 실행 단위 stress | 실제 고장 빈도·필요 표본 수 500 | https://doi.org/10.7910/DVN/6C3JR1 |
| VRP 250 공개 인스턴스, 100 비공개 평가 | 독립 판·숨김 평가 설계 | 자동차 공장 안전성·최적 트럭 수 | https://proceedings.mlr.press/v220/kool23a/kool23a.pdf |
| Seldonian safety split 기본 60% | 설정 및 후보/확인 분리 API | 프로젝트의 최적 split | https://seldonian-toolkit.github.io/Engine/build/html/_autosummary/seldonian.spec.RLSpec.html |

## 7. (e) TAKT에 적용할 재현 시험

### 7.1 실제 실행 계획 — 기준/후보 및 보류 케이스

[제안] 본 연구에서 승인받지 않은 경제·서비스 margin을 채택 기준으로 확정하지 않는다. 다음 계획의 수치는 합성 회귀시험에만 사용한다.

1. 현재 활성 기준판 정책 B, 후보 A, 시뮬레이터/장부/상태 초기화 버전을 봉인. Leipzig 등 개발판에서 탐색한 후보 하나를 고정한다. 보류판은 결과 미열람인 별도 판(예: 실제로 미사용인 경우 Mikawa 또는 Asan)과 독립 외생 세계의 시드를 사용한다. 해당 판이 이미 개발에 쓰였다면 새 보류판/부하·고장 조합을 준비해야 한다. 실제 보류 사용 이력: not found.
2. 기준/후보 양 팔에 같은 외생 주문/고장/교통 trace 및 주문 ID를 제공하고 정책 자체 난수는 분리한다. 같은 번호의 seed만으로 trace 일치를 가정하지 않는다. 각 세계의 경계 조건, 실행 종료시점, 종료 장부 및 정시율 분모를 고정한다. 미완료 주문의 지각 비용이 0으로 사라지는 내부 잠정 문제를 양 팔 공통 장부로 먼저 검사한다.
3. 고장/부하 층의 배포 비중 W를 실제 운영 자료 또는 승인된 계획 분포에서 봉인. 희귀층을 많이 실행해도 배포 효과 추정에 원래 W를 사용. 배포 비중을 모르면 층별 및 가상 혼합분포만 보고한다. 중요 희귀층의 별도 margin 및 veto는 사전에 지정.
4. 개발용 후보 선택 자료, 확인 자료, domain 보류 자료를 별도로 관리한다. 확인 결과를 보고 A를 고쳐 재시도하면 새 계약과 미사용 확인 세계가 필요하다. 보류판에서도 정책과 정보 허용목록은 동일.
5. 비용/정시율/안전 결과 및 불확실성을 모두 저장하고, INVALID(실험 자체의 결함), REJECT(명시적 veto/거부), INCONCLUSIVE(효과/비열등성/위험 한계 근거 미달), ACCEPT(모든 조건 충족)를 구분한다.

근거 구조: Upworthy 분할 https://doi.org/10.1038/s41597-021-00934-7 ; Seldonian safety split https://seldonian-toolkit.github.io/Engine/build/html/_autosummary/seldonian.seldonian_algorithm.SeldonianAlgorithm.html ; VRP 숨김 판 https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; TEP seed split https://doi.org/10.7910/DVN/6C3JR1 . 실제 TAKT 실행 및 승인된 표본 수/마진: not found.

### 7.2 합성 회귀시험: 층화, 보류 실패, zero veto

실제 엔진 결과가 아니라 아래 생성 규칙과 수치가 정답인 평가기 fixture다. 비용 단위는 임의, 기준 비용 100, $W=(0.9,0.1)$, 층별 n=200(총 400), 비용 절감 경계 2, 전체 정시율 NI 경계 0.01(1pp), 중요 희귀층 정시율 경계 0.03(3pp), 단측 alpha=.025. 층별 위험 동시 상한은 alpha/2, 예시 위험한계 0.025. 모두 임의 검산 설정이다. 실제 허용값 근거 not found. 정상층은 비용 개선, 희귀층은 비용 악화를 부여해 과대표집 왜곡을 만든다. 비용 악화가 있는 모든 세계를 금지하는 계약이라면 이 fixture의 good 행도 통과하면 안 된다. 여기서는 평균 비용과 층별 정시율 보호를 예시한다.

~~~python
import numpy as np
from scipy.stats import t

alpha = .025
w = np.array([.9, .1])
n = np.array([200, 200])
x = np.tile([-1., 1.], 100)
x = x / x.std(ddof=1)

def upper(ds):
    means = np.array([d.mean() for d in ds])
    v = w*w*np.array([d.var(ddof=1) for d in ds])/n
    df = v.sum()**2/np.sum(v*v/(n-1))
    m = w@means
    return m, m+t.ppf(1-alpha, df)*np.sqrt(v.sum()), df

cost = [-6+4*x, 10+4*x]
# baseline cost per world = 100; candidate cost = 100 + paired difference
g_good = [.001+.012*x, .02+.012*x]
g_holdout_bad = [.013+.012*x, .02+.012*x]
# OTIF harm = baseline OTIF - candidate OTIF.
uc = upper(cost)[1]
og = upper(g_good)[1]
ob = upper(g_holdout_bad)[1]
rare = g_good[1].mean()+t.ppf(1-alpha,199)*g_good[1].std(ddof=1)/np.sqrt(200)
risk_u = 1-(alpha/2)**(1/200)

def veto(baseline_blocked, candidate_blocked):
    return len(set(candidate_blocked)-set(baseline_blocked))

assert np.isclose(upper(cost)[0], -4.4)
assert np.isclose(np.concatenate(cost).mean(), 2.)
assert uc < -2 and og < .01 and rare < .03 and risk_u < .025
assert ob > .01
assert veto({"A","B"}, {"B","C"}) == 1
assert veto({"A","B"}, {"B"}) == 0
print(upper(cost), upper(g_good), upper(g_holdout_bad), risk_u)
~~~

로컬 Python으로 upper, 위험 상한 및 가중/비가중 평균의 수치 계산을 수행했다. 위 전체 assert/veto 코드 블록 자체의 재실행은 하지 않았으며 기대 출력은 아래와 같다. t/가중 추정 산식은 §6의 가정 아래만 적용한다. fixture는 반복 패턴으로 만든 결정적 수치이므로 400개 세계가 실제로 독립 표집되었다는 증거가 아니다.

| 시험 | 비용 효과/상한 | OTIF 악화 평균/상한 | 신규 차단 | 기대 판단 |
|---|---|---|---:|---|
| 개발/확인용 good | −4.4 / −3.8950 | 0.29 / 0.4415pp | 0 | 해당 산식 조건 통과 |
| 독립 보류판 bad 가상 결과 | −4.4 / −3.8950 | 1.37 / 1.5215pp | 0 | NI 미입증, 전체 채택 보류 |
| 신규 차단 주입(구제도 존재) | good와 동일 | good와 동일 | 1 | REJECT |
| 잘못된 표본가중 | +2.0(층 균등) | 다른 estimand | 0 | 배포가중 효과로 기록하면 INVALID |

각 층 200개의 진짜 IID 무사건 세계라고 가정했을 경우 Bonferroni 동시 상한은 약 2.1672%, 두 층 가중 상한도 같은 값이다. 단순히 400개를 하나의 동일 분포 표본으로 보면 0.918%라는 값이 나오나 층화 과대표집 설계에 그대로 적용할 수 없다. 실제 안전 표본의 독립성이 증명되지 않으면 risk_u는 수학적 fixture 값일 뿐 채택 근거가 아니다. 보류판에 별도의 새 안전 위험 추정을 요구하는 경우 표본 계획도 추가해야 한다.

### 7.3 실행한 Monte Carlo: 공유 기준·후보 선택의 거짓 채택

[제안/합성] 원래 보고서는 일반적 검정 이론을 설명했다. 이 시각에서는 회귀시험을 실제 수치로 재현한다. 참 비용 차이가 모두 0인 후보 8개, 각 실험은 40 독립 세계. 후보와 기준 각각 독립 표준정규 잡음이며 모든 후보는 같은 기준 잡음을 공유한다. 비용의 가산 상수 100은 대비에서 상쇄되므로 코드에는 잡음만 입력한다. 가드레일은 이 시험에서는 충분히 통과한다고 설정한다. 같은 자료에서 고른 후보를 검정하는 절차와 독립 보류 절차, 다중 비교를 검산한다. 다음 Python 코드를 실제 실행해 표의 수치를 얻었다.

~~~python
import numpy as np
from scipy.stats import t, binomtest

rng=np.random.default_rng(1222026)
M,n,K=20000,40,8
alpha=.025
q=t.ppf(1-alpha,n-1)
b=rng.normal(size=(M,1,n))
a=rng.normal(size=(M,K,n))
d=a-b
mu=d.mean(2)
se=d.std(2,ddof=1)/np.sqrt(n)
chosen=mu.argmin(1)
ix=np.arange(M)
naive=np.count_nonzero(mu[ix,chosen]+q*se[ix,chosen]<0)
anypass=np.count_nonzero((mu+q*se<0).any(1))
qb=t.ppf(1-alpha/K,n-1)
bon=np.count_nonzero((mu+qb*se<0).any(1))
# 모든 후보의 실제 효과가 0인 설계이므로 독립 확인에서
# 선택된 후보의 대비분포는 아래와 동일하다.
held=rng.normal(size=(M,n))-rng.normal(size=(M,n))
hold=np.count_nonzero(held.mean(1)+q*held.std(1,ddof=1)/np.sqrt(n)<0)
for name,k in zip(("naive","any","bonf","hold"),(naive,anypass,bon,hold)):
    ci=binomtest(k,M).proportion_ci(.95,method="exact")
    print(name,k,k/M,ci.low,ci.high)
~~~

| 판정 | 잘못된 비용 채택/20,000 | 비율 | 95% exact 이항 구간 |
|---|---:|---:|---:|
| 같은 데이터에서 가장 낮은 평균 후보 선정 후 단일 검정 | 2,489 | 12.445% | [11.991%, 12.910%] |
| 8 후보 중 아무 하나라도 통과하면 채택 | 2,594 | 12.970% | [12.507%, 13.444%] |
| 8 후보 Bonferroni 조정 후 아무 하나 통과 | 424 | 2.120% | [1.925%, 2.329%] |
| 개발 후보 고정 후 독립 확인 한 번 | 491 | 2.455% | [2.245%, 2.679%] |

이는 실제로 실행한 합성 데이터 결과이며 외부 연구 발표 수치가 아니다. seed 및 배열 생성 순서가 고정되어 있다. 선택과 확인 분리의 공개 참조 https://seldonian.cs.umass.edu/Tutorials/tutorials/alg_details_tutorial/ ; 공유 팔 실험 구조의 실제 자료 https://upworthy.natematias.com/about-the-archive.html . 이 정규 모형에서 shared B 때문에 대비 간 양의 상관이 생긴다. 따라서 후보 8개의 p값을 독립이라고 보고 오류확률을 계산하지 않는다. 독립 확인 비율의 CI가 2.5%를 포함한다는 사실은 이 하나의 귀무 사례와 양립함을 뜻할 뿐 일반 검증 완료가 아니다. 두꺼운 꼬리, 희귀층, 비정규 비율, 중도 실패, 정보 누출, 다중 가드레일을 별도로 추가 검증해야 한다. 실제 TAKT 정책 효과 및 오류율은 not found.

### 7.4 재현 검증 실패 판정표

| 시험 | 데이터/구현 | 반드시 무효화하거나 보류할 결과 |
|---|---|---|
| R-A/A | 동일 기준, 동일 seed·trace·환경 | 동일 정책이 결정적으로 다른 장부/ID를 반환하거나 외생 입력 불일치 |
| R-SRM | Upworthy 정정 기간 vs 정상 기간, 분할 고정 | 오류 구간 자료가 확인 데이터에 섞였는데 정상 인과 자료로 취급 |
| R-PAIR | ratesci 2×2 fixture | 순개선으로 b=1 신규 사건을 상쇄하여 통과 |
| R-NI | OVIVA 집계 CI에 임의 margin 1pp | 비용 절감만으로 NI까지 통과, p=0.58을 무사건으로 처리 |
| R-REG | IST 원본 vs corrected | 날짜 변수 오류/버전 변경에도 동일 evidence hash 사용 |
| R-ROUTE | VRP 동일 동적 판과 누락 요청 | 누락 고객이 있는 경로가 비용 우월성만으로 ACCEPT |
| R-FAULT | TEP 동일 run 행 복제 및 분리 | 독립 세계 n이 부풀거나 train/test run 블록이 섞임 |
| R-OPE | OBD support 없는 행동 또는 누락 propensity | 미관측 정책을 근거 없이 안전하다고 확정 |
| R-SELECT | 공유 기준 8 후보 MC | 사전 정한 귀무에서 가족 오류가 허용치를 초과(검증용 MC 오차도 보고) |
| R-HOLD | TAKT 실제 독립 보류판 | 비용 상한 실패, 하나의 필수 NI 경계 미배제 또는 신규 차단/법적 위반 |
| R-COST | 종료 미완료 작지와 동일 due cohort | 주문을 미완료로 남기면 지각 장부가 부당하게 0, 분모에서 제외 |
| R-SAFE | Safety-Gymnasium reward/cost 또는 합성 신규 사건 | 안전 실패를 평균 보상으로 상쇄 |

각 행의 외부 시험 근거는 D01–D05/T01–T03/B01–B03의 출처, R-COST/R-HOLD는 프로젝트 적용 제안이며 실제 외부 자동차용 정답은 not found. 보류판 미통과는 해당 후보·배포 범위의 문제, A/A·데이터·분모·누출·계측 실패는 판정기/증거 자체의 문제로 구분한다.

## 8. 근거 수집과 적용 우선순위

[제안] 공개 자료 전체를 제품 레포에 넣기보다 source manifest, 검증용 작은 파생 fixture(허용 라이선스만), 변환 코드, 해시와 예상 결과를 등록한다. 실행 재현 시에는 데이터 파일 버전/해시, 코드 commit, R/Python 라이브러리 lock, 난수 알고리즘과 stream, 필드 매핑, split/기준 ID, 명시된 이용조건을 저장한다. 라이선스가 코드와 데이터에 서로 다르게 부여되는 실제 사례가 OBD와 VRP이다. https://huggingface.co/datasets/zozonext/open-bandit ; https://github.com/st-tech/zr-obp ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

1차(가볍고 계약에 직접적): OVIVA 공개 집계 정답, ratesci/rpact 검산, Seldonian 분리와 합성 MC. 2차(현실 데이터의 무결성): Upworthy 정정 자료, IST v2 및 TEP의 세계/고장 단위. 3차(외부 실행): VRP controller, Safety-Gymnasium, OBD. 이 순위는 작업 효율·직접 적합도를 고려한 제안이지 벤치마크 성능 순위가 아니다.

### 근거의 수준과 조사 제한

- 확립: paired risk difference의 정의와 표본/분모 관계, 사전 고정된 논리곱 채택의 오류 논리, 독립 Bernoulli 0건 상한. 구현 및 사례 참조 https://search.r-project.org/CRAN/refmans/ratesci/html/pairbinci.html ; https://seldonian.cs.umass.edu/Tutorials/tutorials/alg_details_tutorial/ . 수학적 성질은 각 가정을 전제로 한다.
- 관행: Upworthy의 자료 분리 및 정정, IST의 정정판 유지, OVIVA의 NI/경제평가 병행, VRP의 실행형 평가·숨김 데이터. 각 원문은 위 절에 연결했다.
- 논쟁/조건부: 적절한 NI margin, 비용 최소 개선폭, 실제 위험 허용치, 소표본 근사의 포함률, 희귀층 외적 타당성, 최적 safety split 비율. 제공된 수치를 우리 판에 그대로 복사할 근거는 not found.
- not found: 동일 자동차 입고망의 정책 짝·총비용·정시율·신규 차단 ID 공개 원자료; 실제 배포 가중치와 허용폭; 보류판 raw run; 원본 고장 발생 빈도; 완전 공개 OVIVA IPD/분석 코드; 실제 Q122 후보의 성능.
- 접근 제한: OSF 및 Harvard Dataverse 직접 열기 실패, 일부 PMC/PubMed 재열람 CAPTCHA, ratesci vignette 직접 열기 cache miss, 일부 출판사 전문 제한. Upworthy 원저/정정, Edinburgh 공식 레코드 및 라이선스 본문, NEJM·NIHR 결과, VRP 원 논문 텍스트와 제약 설명 페이지 이미지, 오픈소스 문서 및 TEP 제공처 검색 기록으로 근거를 확인했다. 다운로드 파일 전체의 무결성 확인, R/VRP/OBD/TEP/Safety-Gym 설치 및 실행은 미완료. 합성 Monte Carlo와 층화 수치 계산만 실제로 수행했다. 따라서 여기서 외부 자료를 '재현 후보'와 '재현 실행 완료'로 명시적으로 나눈다.

## 9. 최종 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경할 판정 계약/검증물 | 근거 URL |
|---|---|
| 판정 계약을 데이터 버전·독립 단위·split·기준 ID·배포 가중치와 함께 저장하고, 오류 정정 시 재판정 | https://doi.org/10.1038/s41597-024-03600-w ; https://doi.org/10.7488/ds/104 ; https://doi.org/10.1186/1745-6215-13-24 |
| 비용 우월성과 NI 경계를 분리한 외부 정답 fixture, 결측 및 안전 지표 별도 처리 | https://doi.org/10.1056/NEJMoa1710926 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6944252/ ; https://www.ncbi.nlm.nih.gov/books/NBK544614/ |
| 짝지은 이진 사건 구간과 신규 사건 veto를 별도 구현·검산 | https://search.r-project.org/CRAN/refmans/ratesci/html/pairbinci.html ; https://docs.rpact.org/reference/getSampleSizeRates.html |
| 후보 선택·안전 확인 분리, 실패는 NSF/보류, 같은 기준/표본에 반복 후보 선택 금지 | https://doi.org/10.1126/science.aag3311 ; https://github.com/seldonian-toolkit/Engine ; https://github.com/seldonian-toolkit/Experiments |
| 동적 주문 공개 시점과 누락 주문 검증을 비용 점수와 분리하고 숨김 판을 운영 | https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 고장별 반복 세계 단위·독립 분할·과대표집 구분, 동일 로그 복제 시 n 고정 | https://doi.org/10.7910/DVN/6C3JR1 ; https://doi.org/10.1007/978-3-319-60384-1_6 |
| 로그 기반 평가에는 행동 확률과 support 검사, 직접 짝 실행과 혼동 금지 | https://arxiv.org/abs/2008.07146 ; https://github.com/st-tech/zr-obp ; https://huggingface.co/datasets/zozonext/open-bandit |
| 안전 비용/보상 분리, 신규 차단 0건과 위험 상한·노출 세계 수 별도 기록 | https://github.com/PKU-Alignment/safety-gymnasium ; https://seldonian.cs.umass.edu/Tutorials/tutorials/alg_details_tutorial/ |
| 모든 margin을 사전 승인·등록하고 사후 수정은 새 계약으로 관리 | https://doi.org/10.1001/jamanetworkopen.2025.3569 ; https://www.ncbi.nlm.nih.gov/books/NBK544614/ |
