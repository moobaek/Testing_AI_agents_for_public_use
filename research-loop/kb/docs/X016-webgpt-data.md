---
id: X016-webgpt-data
question_id: X016
domain: dispatch-loading
source: webgpt-data
title: 상관된 운행시간과 키트 도착 확률
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #16 — 개별 배송의 도착 확률이 높아도 다섯 부품의 동시 도착 위험이 다를 수 있어 결합분포를 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X016 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X016 보완 연구 보고서 — 공동 도착 위험을 검증할 수 있는 공개 증거와 재현 시험 자산

- 조사 기준일: 2026-11-28
- 대상: TAKT 지역 제조 물류 시뮬레이터. 다섯 필수 투입품의 공동 도착, 도로·교대·도크의 공유 지연, 정차 후 적재 및 시간 가능성 재판정.
- 범위: 공개 관측 데이터, 합성 벤치마크, 대회 인스턴스, 재현 패키지, 독립 검증기. 일반 채팅의 웹 검색으로 조사했으며 Deep Research를 사용하지 않았다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md (master의 blob SHA 571cb58736108d271afc9ac5038a875c2aa9c7f9). GitHub 플러그인으로 읽었다. §1–3의 이론과 점수 정의, §4의 선행 논문 수치, §5의 BonnTour·DCRNN·PeMS·NGSIM·SINTEF copula generator를 재서술하지 않고, 이를 실험 자산으로 구체화하거나 다른 신규 출처로 보완한다.
- 판정 표기: **확립** = 원문에서 확인된 데이터 정의·보고 결과 또는 수학적 항등식(결과의 적용 범위는 원문에 한정); **관행/방법** = 재현 연구의 후보 방법; **제안** = TAKT에 적용할 설계로 아직 입증되지 않음; **not found** = 조사한 공개 자료에서 확인하지 못한 항목. 다운로드 링크가 있다는 사실과 해당 파일을 실제 내려받아 실행했다는 사실을 구분한다.
- 제약: 공개 열람 가능한 문서·README·데이터 카드·색인된 원문을 확인했다. 대용량 압축 파일을 다운로드하거나 외부 솔버를 설치해 논문 결과를 재현하지 않았다. 합성 정답은 아래 명시한 확률 구성에서 직접 계산한 것이며 실차 측정값이 아니다.

## 0. 핵심 결론: 단일 범용 데이터셋이 아니라 증거의 역할별 묶음이 필요하다

**추천 조합은 (A) SVRPBench의 확률 라우팅 회귀시험, (B) INFORMS의 조건부 확률 VRP 코드, (C) Traffic4cast 및 UTD19·한국도로공사의 동시간 교통 자료, (D) DT-CARGO의 대형 트럭 운행·정차 특성, (E) 축하중과 swap-body 인스턴스의 정차별 물리 검증, (F) TAKT가 직접 생성하는 다섯 품목 결합 정답지다.**

앞의 다섯 자산만으로도 교통 상관, 배차 시점 정보 제한, 운행·정차, 시간창, 적재, 연결/분리 오류를 각각 독립 검증할 수 있다. 그러나 동일 조립 배치를 향한 다섯 부품의 수량 충족 시각과 트랙터·트레일러 ID, 도로 구간별 진입·탈출, 교대 및 도크 큐를 동시에 관측한 공개 자료는 **not found**. 따라서 결합 도착확률 자체에 대한 외부 실증이나 TAKT 장부 절감률을 공개 벤치마크 점수로 대체할 수 없다.

| 우선순위(제안) | 신규 자산 | 독립적으로 검증할 대상 | 주의 |
|---|---|---|---|
| 1 | SVRPBench + Contextual SVRPTW | 점 ETA, 조건부 표본 및 확률 모형의 시간창 실패; 생성/평가 분리 | 합성 데이터, 다섯 품목 조립은 없음. https://github.com/yehias21/svrpbench ; https://github.com/INFORMSJoC/2025.1189 |
| 2 | Traffic4cast 2022 + 국내 콘존 | 동일 시간대에 공유하는 도로 지연, 보류 날짜의 예측오차 | 집계 교통이므로 개별 화물과 별도. https://github.com/iarai/NeurIPS2022-traffic4cast ; https://www.data.go.kr/data/1764/linkedData.do |
| 3 | DT-CARGO + highD + UTD19 | 대형 차량 운행 및 정차 주변분포, 국소 상호작용, 도시 간 변동 | DT-CARGO 좌표 제거, highD는 국소 영상, UTD19는 비상업 라이선스. https://doi.org/10.1016/j.dib.2023.109246 ; https://levelxdata.com/highd-dataset/ ; https://doi.org/10.3929/ethz-b-000437802 |
| 4 | 3L-VRPTW·축하중, VeRoLog swap-body, 동시 집배송 | 시간 점수와 물리 가능성 검증을 분리; 정차 후 상태 재계산 | 기존 엔진 미지원 제약을 자동 추가하지 않음. https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.24352/UB.OVGU-2020-139 ; https://benchmark.gent.cs.kuleuven.be/sbvrp/ ; https://github.com/carolinhasse/VRPSDPTW-LDC |
| 5 | 자체 X016 fixture | 다섯 품목의 주변 오차가 같을 때 결합·순위·보정 차이 | 합성 정답과 실제 엔진 운영 성과를 따로 판정. 방법 참조 https://doi.org/10.1080/03610918208812265 |

위 순위는 사용자 지정의 필수 순서가 아니라 본 조사의 도입 비용·검증 범위에 따른 제안이다. 소프트웨어 공개 여부와 데이터의 제품 재배포 권한은 서로 다르다.

### 0.1 불변 조건 및 정보 범위

사용자 제공 내부 00-PROJECT-BRIEF.md (2026-11-28, 공개 URL not found)와 선행 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md)에 근거해 1틱=30초, Leipzig 기준 실행 24,780틱을 사용한다. 프로젝트 내부 잠정 수치이지 외부 공장 관측값이 아니다. 트럭, 트레일러, 화물, 정차를 분리하며, 기존 외부 수요·초기 재고·BOM·차량 구성·법적 운전/휴식·작지 처리·장부·종료 규칙은 기본 실험에서 그대로 유지한다. 독립 예측기와 공동 예측기가 같은 후보 집합, 물리 검사, 평가 시점 정보 및 계산 예산을 받도록 한다.

본 보고서에서 외부 도로 관측은 자동차 공장 보정값이 아니라 외부 타당성 및 입력 생성의 근거다. 국내·외 데이터에 대한 도로 구간 변환, 차량 타입 매핑, 단위 변환은 어댑터의 선택이고 실측이 아니다. 도크 작업시간·교대 지연의 현장 공동자료, 검증된 최적 계수, 최적 확률 임계값, 실제 비용 절감률: **not found**.

## 1. 시드 3편: 보고된 결과를 재현할 수 있는가?

선행 보고서는 정량 결과 및 수식의 검토를 이미 수행했다. 여기서는 숫자의 재현에 필요한 입력 파일, 검증 기준, 결과 파일, 라이선스가 확보되는지 위주로 분류한다. 수치 원문 출처와 분모가 다른 지표를 섞지 않는다.

| 논문·출처 | 원문 보고 결과(재현 목표) | 자산 확보 상태·공개 범위·결손 |
|---|---|---|
| Bakach, Campbell, Ehmke, Urban (2021), EURO Journal on Transportation and Logistics 10, 100029. https://www.sciencedirect.com/science/article/pii/S2192437621000017 ; https://doi.org/10.1016/j.ejtl.2021.100029 ; 공개 본문 https://www.econstor.eu/bitstream/10419/325143/1/1758239956.pdf | 상관을 반영한 makespan 계열 목적에서 최대 13.76% 개선(최대 사례이며 평균 또는 장부 절감률 아님). 선행 보고서 §4.4의 정규·shifted gamma·shifted exponential 근사 비교와 표준편차 추정오차를 재현 목표로 삼는다. | 출판사 초록 색인은 확인했으나 직접 열기는 403. 논문 공개 본문 URL은 선행 보고서에서 확인. 독립적으로 다운로드 가능한 원래 상관행렬·인스턴스·실행 스크립트·시드·코드/데이터 라이선스·파일 크기: not found. 논문 오픈 액세스는 코드 오픈소스와 다르다. |
| Bomboi, Buchheim, Pruente (2022; 온라인 2021), 4OR 20, 217–239. https://link.springer.com/article/10.1007/s10288-021-00476-z | §4.1.2는 Duisburg 19고객+항구, 25일 15시의 OD 경로시간을 기반으로 10개 시간창 인스턴스를 생성. §4.2.2의 시간대 무시 시 불가능 경로 포함 6/30 설정, 시간대 고려 0/30; 목적 1–3% 증가. §5 결합 제약 Table 4의 상관 무시 5/30, 상관 고려+절단 1/30(선행 보고서 대조). 100,000 표본으로 가능성을 평가한 설정. | Springer HTML 본문 확인. 원래 Google Maps 시점별 OD 전체값, 경로 동일성 보장, 별도 공개 인스턴스 및 코드, 원자료 사용허락 및 크기: not found. 해당 사례의 OD는 표본 시점에 다른 최단 경로가 될 수 있다. 25일의 단일 시각과 하루의 시간별 비율로 만든 확장은 장기간 시공간 원자료가 아니다. |
| Rostami, Desaulniers, Errico, Lodi (2021), Operations Research 69(2), 436–455. https://pubsonline.informs.org/doi/10.1287/opre.2020.2037 ; https://hdl.handle.net/11585/905160 | 75고객까지 해결한 평균–분산 CVRP 사례. 선행 보고서 §4.3의 Table 5 분산 감소와 기대 이동시간 증가를 별도 목적에 대한 참고값으로 쓴다. | 공개 저자 최종 원고(대학 기록의 PDF 486.9 kB)와 출판사 supplemental 페이지 https://pubsonline.informs.org/doi/suppl/10.1287/opre.2020.2037 존재 확인. 보충 페이지를 열었으나 별도의 다운로드 가능한 원래 인스턴스·상관 파일·실행 코드·데이터 라이선스를 식별하지 못함: not found. 원고는 공개 무료 접근이지만 별도의 자유 소프트웨어 사용 허락이 아님. |

**재현의 등급(제안).** R0=문서로 수치만 확인, R1=입력·출력 예제를 독립 다운로드, R2=원 논문 코드와 데이터의 고정 버전 확보, R3=동일 환경·시드에서 수치 재생 성공. 위 3편에 대해 이번 작업은 R0이다. 원래 자료가 없더라도 다른 공개 데이터로 같은 가설을 시험할 수 있으나 논문 숫자를 재현했다고 기록하지 않는다. 특히 Bomboi의 30은 개별 투어 수가 아닌 실험 설정 수다. Bakach의 13.76%는 특정 확률 목적의 개선이다. 원문에서 TAKT 다섯 부품의 결합 calibration이나 생산 장부 결과를 검증한 자료: not found.

## 2. 신규 확률 VRP 벤치마크 및 재현 패키지

### 2.1 SVRPBench — 우선 도입할 가벼운 외부 확률 회귀시험

**확립(저자 배포 기록).** Ahmed Heakl, Yahia Salaheldin Shaaban, Martin Takáč, Salem Lahlou, Zangir Iklassov (2025), NeurIPS 2025 Datasets and Benchmarks Track, Advances in Neural Information Processing Systems 38. 논문 https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; 공개 본문 https://proceedings.neurips.cc/paper_files/paper/2025/file/ad0e5a0e026f1b0ff259140564d18680-Paper-Datasets_and_Benchmarks_Track.pdf ; 코드 https://github.com/yehias21/svrpbench ; 데이터 https://huggingface.co/datasets/MBZUAI/svrp-bench .

- 획득: 위 GitHub에서 소스 ZIP 또는 clone, Hugging Face의 Files에서 Parquet 또는 datasets.load_dataset("MBZUAI/svrp-bench"). 원 논문의 GitHub 주소 https://github.com/yehias21/vrp-benchmarks 도 병기한다. 현재 확인한 저장소는 svrpbench라는 이름으로 노출된다.
- 권리: GitHub README와 Hugging Face 데이터 카드 모두 MIT 표기. 외부 지도·학습 가중치 등의 별도 자산은 개별 조건 확인. 정확한 다운로드 바이트 수: not found.
- 규모: 공개 카드의 test split 560행, subset 56종, 각 10건. 논문 §5에서 고객 규모 10/20/50/100/200/500/1000, CVRP/TWCVRP, 단일/다중 depot, 단일/다중 vehicle의 조합(7×2×2×2×10=560). 이는 행 수와 일치하는 직접 산술이다. 데이터에는 locations, demands, vehicle capacities, appear_times 등의 구조가 보인다.
- 사용 가능: 동일한 시간창과 용량을 갖는 고정 후보를 서로 다른 지연 세계에서 평가하고, 크기가 커질 때 알고리즘의 시간과 실패를 측정하는 외부 테스트. 여러 고전/휴리스틱/학습 기반 솔버 비교를 위한 실행 틀.
- 제한: 논문의 거리 D(a,b)는 유클리드 거리이고 지연은 시간대별 함수/확률변수의 합성이다. 개별 화물 운송 순서, 트레일러 교환, 조립 BOM, 실제 교대, 자원 큐는 검증하지 못한다. 논문 §6은 병목·전파 정체·실시간 경로 변경의 한계, 도로 제약 및 온라인 다일 모델의 향후 도입을 명시한다. 공통 도로 구간의 같은 충격 ID, 다섯 품목의 실측 의존 자료는 not found. 공통 난수로 의도적인 joint 실험을 만들 수 있는지 실제 소스 검사 및 실행이 별도로 필요하다.

### 2.2 재사용할 수 있는 공식과 지표

저자 모델의 §2 식 (1)을 최소한의 기호로 쓰면

$$
T(a,b,t)=D(a,b)/V+B(a,b,t)R(t)+I(t)D_{\mathrm{acc}}.
$$

D는 거리, V는 속도, T는 시간, B는 시간대·거리에 따른 혼잡 크기, R은 로그정규 지연 요인, I는 사고 발생 횟수 확률변수, D_acc는 사고 지연시간. 동일 시간 단위로 환산해야 한다. 논문은 사고 지연 U(0.5,2.0) 시간 등을 설정하지만 이는 시뮬레이터 가정이며 독일·한국 자동차 공장 실측 분포가 아니다. 출처: https://proceedings.neurips.cc/paper_files/paper/2025/file/ad0e5a0e026f1b0ff259140564d18680-Paper-Datasets_and_Benchmarks_Track.pdf (§2.1).

공식 지표(논문 §4.1 식 15–18):

| 지표 | 수식과 분모 | TAKT에서의 위치 |
|---|---|---|
| TC | $\sum_v\sum_{(a,b)\in r_v}T(a,b,t_a)$; 차량과 방문 경로의 모든 이동시간 합. 시간 단위 | 외부 벤치마크 원래 목적; TAKT 총비용 아님 |
| CVR | $100N_{\rm violation}/N_{\rm customer}$; % | 시간창·용량 위반 건/고객. 동일 고객 중복 위반 처리 코드는 확인 필요 |
| FR | $N_{\rm feasible\ instance}/N_{\rm all\ instance}$; 0–1 | 인스턴스 전체의 가능성. 키트 정시율과 다른 분모 |
| ROB | $N^{-1}\sum_s(TC_s-\overline{TC})^2$; 시간² | 동일 인스턴스의 확률 실현 N회에 대한 비용 변동, 장부 변동 아님 |

근거 URL: https://proceedings.neurips.cc/paper_files/paper/2025/file/ad0e5a0e026f1b0ff259140564d18680-Paper-Datasets_and_Benchmarks_Track.pdf .

**보고된 비교, 재현 전용:** 같은 논문 Table 7의 deterministic 대비 stochastic 가능성은 Attention Model 96.5%→91.0%(-5.5%p), OR-Tools 100.0%→98.4%(-1.6%p)이다. Table 2는 5 확률 실행의 평균이라고 명시한다. Table 6의 HGS 98.7%, PyVRP 98.5%, 특화 SVRP Solver 94.5%는 해당 비교 설정에서의 가능성이다. 이를 서로 다른 데이터 집합의 정시율로 해석하거나 상관만 변화시켰을 때의 효과로 해석하면 안 된다. 초록의 20% 이상 비용 악화와 가능성 하락 %p도 별개다. 출처: 위 논문 §5.4–5.5. 이는 출판 결과를 확인한 것이고 재실행한 것은 아니다.

**알려진 한계 및 확인해야 할 결함:** 데이터 카드의 560개 test를 다시 튜닝에 사용하면 공개 test의 의미를 잃는다. 저자의 학습 자료와 테스트 사례가 동일 생성 규칙에서 만들어지는 점을 고려해, TAKT에서 별도 지도/시드/OOD holdout을 둔다. 논문 §6의 연쇄 혼잡 미모델링은 X016의 중요한 결손이다. 데이터에 있는 위치·시간창만으로 shared segment를 직접 복원하지 않는다. 정차 시점 물리 위반과 교대·도크 큐를 독립 검증하는 공개 공식 어댑터: not found. 원문과 현재 코드의 수치 일치 및 알려진 실행 버그 목록: not found.

### 2.3 Contextual Stochastic Vehicle Routing with Time Windows — 조건부 정보·예측·평가 분리의 가장 직접적인 패키지

Breno Serrano, Alexandre M. Florio, Stefan Minner, Maximilian Schiffer, Thibaut Vidal (2026), INFORMS Journal on Computing, Articles in Advance (2026-06-22 출판). 논문 https://doi.org/10.1287/ijoc.2025.1189 ; 공개 원고 https://arxiv.org/abs/2402.06968 ; 재현 패키지 DOI https://doi.org/10.1287/ijoc.2025.1189.cd ; 스냅샷 https://github.com/INFORMSJoC/2025.1189 ; 개발 버전 https://github.com/amflorio/data-driven-vrps ; 보충 https://pubsonline.informs.org/doi/suppl/10.1287/ijoc.2025.1189 .

**확립:** 출판 페이지에서 고객 100명까지의 사례를 비교하고, 의사결정 전에 보이는 특징을 사용한 sample-average 방법이 비교 설정의 대부분에서 우수했다고 보고한다. 공개 스냅샷은 MIT이며 data, results, src, predictive-python, instances.ids를 포함한다. README에 Solomon의 r103 25고객/100고객 매핑 예시가 있다. 전체 파일 개수·압축 크기와 5품목 결합 성공률: not found.

| 재현 모드(README) | 입력/출력 계약 | X016 사용 |
|---|---|---|
| 1 | 인스턴스 코드, 생성 모델(선형/지수/sigmoid), 시나리오 및 특징 수, train/test 디렉터리 | 관측 특징과 미래 확률값을 분리한 고정 학습 자산 생성 |
| 0 | 시나리오 파일 및 선택적인 시나리오 가중치, 솔루션 | 결정론/확률/SAA의 후보 선정 비교 |
| 3 | 시나리오, 특징, 예측 이동시간, 공분산, early/late 모델 파라미터 | 공분산 파일 입력 및 동일 주변 예측을 갖는 비교 팔의 설계 참고 |
| 2 | 고정된 솔루션과 별도 시나리오 | 예측 시점 이후의 독립 평가, 모델 선택 후 테스트 |

근거: https://github.com/INFORMSJoC/2025.1189 (README Usage). 직접 획득은 해당 저장소 clone 후 src의 make 및 predictive-python 가상환경 설치. README는 Linux 빌드, Gurobi 20.1, Armadillo 11.2.4, Boost 1.82.0, Python 3.x, Make 4.2.1을 의존성으로 나열한다. 솔버의 실제 설치 가능 버전, 라이선스 필요 조건 및 재현 빌드 여부는 별도 확인해야 한다. MIT 코드라는 이유로 상용 솔버까지 자유 배포 가능한 것은 아니다.

**문서에서 발견한 재현 위험(확립된 문서 불일치, 실행 버그 미확인):** Dependencies에는 Gurobi를 적었으나 Building에는 CPLEX 경로 조정도 언급한다. 또 mode 1 서명에는 시나리오 수와 특징 수가 있지만 Complete Workflow Example의 호출에는 두 수치가 보이지 않는다. 출판 연도와 README BibTeX의 연도 표기 역시 다르다. 출처: https://github.com/INFORMSJoC/2025.1189/blob/main/README.md ; https://doi.org/10.1287/ijoc.2025.1189 . 빌드 전에 소스의 실제 CLI 파싱 및 의존 라이브러리를 확인하고, 동작한 명령과 컨테이너/환경 lock을 기록한다. 문서 차이가 있다는 것이 패키지가 실행 불가능함을 증명하지는 않는다.

**할 수 없는 것:** 이 논문의 목적은 운송비와 지연 패널티의 조건부 기대값이지 다섯 필수 투입품이 동시에 쓸 수 있는 시각이나 트랙터 교환의 물리 검증이 아니다. 코드를 그대로 운영 점수로 가져오지 않는다. 먼저 조건부 예측→표본 선택→고정 후보의 보류 시나리오 평가 계약을 이식한다. 솔버를 TAKT에 통합하지 않아도 이 구분을 독립 재현 시험에서 이용할 수 있다. 사용 가능한 현실 도크·교대 자료와 우리 문제의 최적 비용 개선 수치: not found.

### 2.4 비교를 위한 고정 원칙

두 패키지에서 외부 문제의 목적, 해, 가능성 검사 결과를 먼저 저장하고, TAKT 어댑터를 적용한 결과는 별도 파일로 남긴다. 외부 표에 나온 비용을 TAKT 비용 단위로 변환하지 않는다. 같은 고객/seed로 연속 표본을 사용할 때 학습, 검증, 최종 판정 파일을 각각 분리한다. 외부 자산의 한계에서 비롯한 사용 제안이며 근거는 각 패키지 공식 평가 문서: https://github.com/INFORMSJoC/2025.1189 ; https://github.com/yehias21/svrpbench .

## 3. 실측 시공간 교통과 차량 데이터 — 어떤 수준의 상관을 식별할 수 있는가

### 3.1 Traffic4cast 2022 NeurIPS Competition: 구간 공통 지연의 검증용 대회

Moritz Neun, Christian Eichenberger, Henry Martin 등 (2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:251–278. https://proceedings.mlr.press/v220/neun23a.html ; 공식 대회 코드/데이터 지침 https://github.com/iarai/NeurIPS2022-traffic4cast ; 세부 스키마 https://github.com/iarai/NeurIPS2022-traffic4cast/blob/main/README_DATA_SPECIFICATION.md .

**확립:** 3개 도시(London, Madrid, Melbourne)의 도로 그래프·프로브와 검지기를 결합한다. Core의 혼잡 분류와 Extended의 구간 묶음(supersegment) ETA가 별개다. 대회 논문은 약 10^12 프로브 관측의 원천 정보를 설명하지만 이 모든 개별 위치 원시행이 공개된다는 뜻은 아니다. README의 ETA 라벨은 GPS 프로브 기반 도로 구간 속도를 시간으로 바꾸어 supersegment별 합산한 것으로, 한 트럭이 경로 전체를 완주한 직접 GPS 이동시간과 동일하지 않다.

| 자료 | 다운로드/규모(공식 README) | 라이선스와 취급 |
|---|---|---|
| London_2022.zip | 2.8 GB, HERE sample data https://developer.here.com/sample-data | HERE 데이터 조건을 별도 확인; 전체 패키지 Apache로 간주하지 않음 |
| Madrid_2022.zip | 4.0 GB, 같은 HERE 위치 | 위와 동일 |
| Melbourne_2022.zip | 0.9 GB, 같은 HERE 위치 | 위와 동일 |
| T4C_INPUTS_2022.zip | 1.0 GB, https://drive.google.com/uc?export=download&id=16MDOeCHVIjM9Sy3cvFP-XX8r7LH1gYFQ | 코드와 별개 원천 검지기 및 지도 조건 적용 |
| T4C_INPUTS_ETA_2022.zip | 1.5 MB, https://drive.google.com/uc?export=download&id=1n_0_qJqhbFZY4mm2Yj8Q7CqsvsNkobFz | 라벨/입력별 원천 조건 확인 |
| 코드 | clone https://github.com/iarai/NeurIPS2022-traffic4cast | Apache-2.0; 도로 그래프 OSM 데이터는 ODbL https://www.openstreetmap.org/copyright |

라이선스 상세: London 검지기 TfL https://tfl.gov.uk/corporate/terms-and-conditions/transport-data-service 및 Highways England https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ ; Madrid https://datos.madrid.es/egob/catalogo/aviso-legal ; Melbourne CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ ; 원본 HERE 조건의 정확한 현재 재배포/상업 가능 범위와 각 ZIP의 실제 접근 성공: not found (다운로드 미실행). 데이터 권리와 소프트웨어 권리를 별도로 기록한다.

README는 하루 movie shape (288,495,436,8), 5분 시간격자, 방향별 집계 속도·교통량, 15분 speed_classes 및 도로 그래프 매핑을 설명한다. 도시별 사용 기간은 London 2019-07-01~2020-01-31, Madrid 2021-06-01~2021-12-31, Melbourne 2020-06-01~2020-12-30이며 학습/테스트 주를 교차 배치한다. 두 기간이 섞이지 않도록 모든 같은 주의 구간 관측을 함께 묶는다. 출처: https://github.com/iarai/NeurIPS2022-traffic4cast .

**제안:** road_graph_edges와 road_graph_supersegments의 대응을 활용해 공유 구간이 있는 다섯 가상 경로와 완전히 다른 다섯 경로를 지정한다. 같은 날 같은 시간 격자에서 다섯 경로의 관측 속도를 사용한다. 관측 가능한 정보로 점 ETA를 먼저 계산하고 미래 라벨에서 실현 시간을 만든다. 이 자료로 점 ETA 평균 오차를 동일하게 유지한 공동 위험 비교를 할 수 있다. 대회 공식 Extended 점수는 L1 ETA이므로 상관 자체를 평가하지 않는다. 우리 쪽에서 공동 사건 및 Brier score를 추가해야 한다. 결측 라벨을 0 지연으로 바꾸지 않으며 공통 지지 집합과 전체 결측률을 공개한다.

**알려진 제한:** 원래 대회 목표는 집계 교통 예측이다. 같은 도로를 쓰는 두 실차의 동시 이동시간, 개별 트럭 유형, 교대 및 도크, 트레일러 상태, 조립 납기와 물량은 not found. 대회 시기의 교통 조건과 지역 차이를 분리하고, Leipzig/Asan 실측 대체값으로 사용하지 않는다. 라벨 전처리가 필요한 의존성 및 HERE 다운로드가 재현 위험이다.

### 3.2 UTD19 — 도시별 장기 동시 검지기 자료

Allister Loder, Lukas Ambühl, Monica Menendez 등 (2020), ETH Zurich Research Collection, dataset UTD19. 연구: Loder et al. (2019), Scientific Reports, https://www.nature.com/articles/s41598-019-51539-5 ; 데이터 https://doi.org/10.3929/ethz-b-000437802 ; 데이터 페이지 https://www.research-collection.ethz.ch/entities/researchdata/bfb14ee7-82c8-4357-a293-3bf18d8f93f9 ; 안내/가입 https://utd19.ethz.ch/ .

**확립:** 프로젝트 사이트는 40개 도시, 검지기 23,541개, 1억 7천만 행, 대체로 3–5분 간격, 차량 집계 49억 대, 3.8년 분량을 제시한다. 검지기와 도로 위치의 좌표가 있으며 주된 값은 flow, occupancy 또는 speed이다. ETH 레코드는 utd19_u.csv 6655.32 MB, detectors CSV 2.46 MB, links CSV 7.18 MB, manual PDF 116.23 KB 및 CC BY-NC-SA 4.0 권리를 명시한다. 무료 가입 및 조건 동의가 필요하다는 프로젝트 안내와 함께 사용한다. 권리 원문 https://creativecommons.org/licenses/by-nc-sa/4.0/ . 바이트 파일 자체는 다운로드하지 않았다.

**검증 가능:** 동일 시간대 여러 검지기의 동시 변화, 시간대별 잔차 공분산과 공간적 감소의 가설, 도시를 통째로 보류한 전이성 테스트. 실제 speed가 있는 관측만 시간으로 변환하고 flow/occupancy뿐인 검지기에 속도나 트럭 ETA를 임의로 채우지 않는다. 자료 사이트의 error flags는 제외·감도 비교에 활용한다. 동일 센서의 반복 자료를 독립 자동차로 세지 않는다.

**검증 불가:** 전 지역 동일 기간·동일 속도 필드가 보장된다고 볼 수 없다. 전체 파일의 유효 관측률, 대상 판에 필요한 정확한 도로 커버리지, 화물별 실측 ETA, 검지기 상관에서 차량별 도착 상관으로 변환하는 검증된 보편 계수: not found. 상업 게임에 raw 또는 파생 자료를 동봉할지 별도 검토해야 한다.

### 3.3 DT-CARGO — 대형 차량 운행·정차 주변분포에 적합하나 도로 공유의 정답지는 아님

Georg Balke, Lennart Adenaw (2023), Data in Brief 48, 109246. https://doi.org/10.1016/j.dib.2023.109246 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; 데이터 v1.0 https://doi.org/10.5281/zenodo.7599687 ; https://zenodo.org/records/7599687 ; 후속 레코드 https://zenodo.org/records/16411298 ; 사용 예제 https://github.com/TUMFTM/dt-cargo .

**확립:** 독일 운송사업자 4개사 N3 트럭 54대, 기록 주행거리 약 126만 km. 논문에는 7개월(2021-09-07~2022-04-11), Zenodo 설명에는 12개월로 기재되어 있으므로 실제 기록기간과 캠페인 설명을 구분한다(차이의 원인 not found). 속도 관측 10 Hz. v1.0 dt_cargo.zip 5.7 GB, MD5 6d04f09dd018e802b85f04e1b324959b; 후속 레코드 색인 9.7 GB이나 직접 열기 429, 변경 상세 not found. 버전을 섞지 않는다. GitHub에는 예제 track과 시각화 notebook, environment.yml; 전체 속도 기록은 Zenodo에서 획득한다.

| 관측 키 | 내용 및 단위 | TAKT 사용 |
|---|---|---|
| vehicle_id, fleet_test_id | 차량 및 fleet 익명 ID | 같은 차량·fleet 반복관측의 분리 |
| fleet.csv의 gross_vehicle_weight, total_mass_with_trailer, axle_class | 허용 총중량 등 차량 구성 메타 | 실제 화물 중량이 아니라 허용 등급, 차량/조합 분리 시험 |
| tracks.csv의 start_time, stop_time, distance, avg_speed, cid, rest_area, industrial_area 등 | track 시간·거리(m)·속도(m/s)·끝점 의미 분류 | 운행 세션 길이, 정차 간격, 시간대별 주변분포 추정 |
| track별 Epoch, Speed, Hdop | Unix 시간(s), m/s, 수평 정밀도 필드 | 30초 단위 재표본화, 급격한 운행 변동 검토 |

근거: 논문 §2 및 Tables 2–4 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://github.com/TUMFTM/dt-cargo . GitHub 라이선스 절은 데이터베이스 ODbL 1.0 (https://opendatacommons.org/licenses/odbl/1.0/) 및 DBCL 1.0 (https://opendatacommons.org/licenses/dbcl/1.0/)를 명시하며, 논문 자체는 CC BY 4.0. 별도 notebook 코드의 독립 허용 라이선스 및 후속 Zenodo 버전 권리 변경 여부: not found. ODbL을 일반 MIT 코드로 오인하지 않는다.

**실측 한계와 결함:** 좌표 제거는 의도적 익명화다. 동일 위치 cid가 있으나 도로 구간과 실제 경로의 매핑은 없다. 논문은 정차 및 track 시작/종료를 감지 규칙으로 판정하고 GPS 신호 손실 등을 기록한다. 멈춘 시간이 곧 법정 휴식 또는 상하차 대기라는 증거는 아니다. README의 Zenodo 링크 부분에 TODO 표기가 남아 있어 데이터는 위 실제 DOI로 받아야 한다. 센서 품질 필드와 gap을 이용해 결측으로 인한 정차 착시를 점검한다. 정확한 도크 서비스 시간, 교대 ID, 각 이동의 화물, 실제 축별 하중, 트레일러의 고유 ID 및 인수 시각: not found.

**제안:** TUM 자료는 30초 단위에서 트럭 주변 운행분포의 보정 후보로만 쓰고, 공유 도로 상관은 3.1 또는 3.4의 위치가 있는 자료나 내부 로그에서 추정한다. 두 자료를 결합해 가상 트럭을 만들더라도 공동분포는 합성이라는 태그를 부여한다.

### 3.4 highD — 같은 좁은 도로에서 차량들이 함께 지연되는 검정

Robert Krajewski, Julian Bock, Laurent Kloeker, Lutz Eckstein (2018), IEEE 21st ITSC, pp. 2118–2125. https://doi.org/10.1109/ITSC.2018.8569552 ; 배포처 및 신청 https://levelxdata.com/highd-dataset/ .

제공처 기준 독일 고속도로 6개 지점, 110,500대 차량, 누적 44,500 km 및 147 vehicle-hours; 차량 종류와 궤적·주변차량 정보 및 Python 파서 제공. 같은 기록의 차량들 사이에 시간을 맞출 수 있는 국소 테스트 후보. 무료 학술·연구 용도의 비상업 신청이며 수동 검토를 거친다. 자유 재배포·상업 사용 허용 라이선스와 정확한 다운로드 바이트 수는 not found. 신청하지 않았다.

검증 가능: 동일 recording 내 차량별 두 기준선 통과 시간차, 같은 차로/근접 차로에서의 지연 방향, 속도·정체 상태에 따른 국소 노출. 시작/끝선에 걸쳐 완전 관측한 차량만의 분모와 검열된 차량의 수를 따로 기록한다. 검증 불가: 한 자동차 물류 투어의 전체 ETA, 여러 도시 도로의 장거리 상관, 도크 및 교대, 부품 도착. 궤적 측정오차가 존재하고, 국소 영상에서 벗어난 차량을 계속 추적할 수 없다. 출처: 위 공식 배포처. 같은 구간에서 추출한 많은 차량은 서로 독립 세계가 아니므로 recording 단위 holdout이 필요하다(제안).

### 3.5 국내 아산 판에 가까운 자료와 독일 공개 자료의 품질 주의

| 자료 및 제공처 | 획득·크기·권리 | 사용할 수 있는 것 / 한계 및 결함 |
|---|---|---|
| 한국도로공사 고속도로 콘존 및 차로유형별 교통 소통 데이터(5분 단위). 공공데이터포털 https://www.data.go.kr/data/1764/linkedData.do ; 원제공 https://data.ex.co.kr/portal/docu/docuList?datasetId=769 | CSV, 포털 무료, 구간·기간 선택. 총 행수 표시 없음, 이 linkedData 항목의 정확한 이용허락 유형 not found. | 평균속도·통행시간·교통량을 콘존/차로유형/시간으로 정렬해 국내 도로 공유 가설 시험. 공장 내부도로·도크와 트럭별 실현시간은 없음. 포털 직접 열기는 cache miss이나 공식 색인 내용 확인. |
| 한국도로공사 실시간 소통 API, 2021 등록. https://www.data.go.kr/data/15076684/openapi.do ; 기계판독 메타데이터 https://www.data.go.kr/catalog/15076684/openapi.json | JSON/XML, 무료, 이용허락범위 제한 없음(공식 메타데이터); 정량 요청한도와 과거 보존기간 not found. | 미래 수집으로 조건부 도로 관측 스냅샷 구축. 현재 API 상태를 과거 역사 자료로 취급하지 않음. |
| 한국도로공사 고속도로 차로제어 시스템 API. https://www.data.go.kr/data/15076766/openapi.do ; https://www.data.go.kr/catalog/15076766/openapi.json | JSON/XML, 인증키, 무료, 이용허락범위 제한 없음(공식 메타데이터); 규모·이력 깊이 not found. | 시작/종료·통제 구간·차로의 사건 키를 구축하는 후보. 트럭별 지연 크기/인과 효과의 직접 관측은 아니다. |
| BASt Automatic continuous counting points – direction aggregated raw data. 유럽 공개데이터 포털 https://data.europa.eu/data/datasets/573280004706545664 | 시간별 방향 집계, 월별 지점 메타 CSV 및 ZIP(공식 색인). 전체 크기와 적용 라이선스 not found. | 독일 간선도로 교통량 동시변동과 교통 수요 검토. 제공자가 원자료의 미검사, 결측, 불완전 단면, 방향 오류, 시차, 차종 구분 및 포맷 오류 가능성을 명시. 직접 페이지는 도구에서 읽을 수 없었고 공식 검색 색인에 근거. 통행시간 관측이 없는 행은 교통량→ETA의 직접 보정에 쓰지 않는다. |

국내 API 이용허락이 제한 없음이라고 표기된 것은 해당 API 메타데이터에 대한 설명이다. 별도의 linkedData CSV나 지도 파생권리까지 일괄 적용하지 않는다. 아산·Leipzig·Regensburg·Mlada Boleslav·Mikawa·Spartanburg 자동차 공급망의 공장별 동시 도착 원자료는 이번 조사에서 not found. 한국 도로 데이터는 지역적 근거의 보강이지, 아산 공장 실증이 아니다.

### 3.6 통합 추출식 및 품질 판정

**제안(직접 정의).** 고정 도로 링크 e, 동일 날짜와 시간구간 h, 길이 L_e[km], 속도 v_eh[km/h]에서 속도를 구간 전체의 대표값으로 가정할 때

$$
T_{eh}^{\rm proxy}=60L_e/v_{eh}\quad[\mathrm{min}],\qquad
T_{eh}^{\rm tick}=2T_{eh}^{\rm proxy}.
$$

정수화는 기존 엔진 정책으로 한다. 구간을 지나는 동안 속도가 달라지는 경우 거리 적분 $\int_{t}^{t+T}v_e(s)ds=L_e$로 계산하되 시각 단위는 hour로 통일한다. $v=0$ 또는 결측을 임의의 빠른 통행으로 채우지 않는다. Traffic4cast의 supersegment ETA 라벨은 이미 합산된 관측 기반 대리값이므로 동일 구간의 속도로 시간을 다시 더하지 않는다. 출처: https://github.com/iarai/NeurIPS2022-traffic4cast ; https://utd19.ethz.ch/ ; https://www.data.go.kr/data/1764/linkedData.do . 이 식은 단위 변환 및 이동거리 정의에서 직접 유도한 것이며 개별 차량 이동시간의 정확도를 입증한 결과가 아니다.

예측 당시 관측 가능 특징 x에 대한 평균 $\mu_e(x)$와 잔차 $r_{ke}=T_{ke}-\mu_e(x_k)$를 학습한다. 동일한 K개 세계 k에 두 링크 관측이 모두 있을 때

$$
\hat\Sigma_{ef}=\frac{1}{K-1}\sum_{k=1}^{K}(r_{ke}-\bar r_e)(r_{kf}-\bar r_f).
$$

단위 tick², K는 동일 날짜/시간 블록의 쌍 관측 수이며 K≥2. 공분산을 추정할 때 서로 다른 날짜의 값을 임의 조합하지 않는다. 결측 때문에 항목마다 쌍 표본이 달라지면 전체 행렬이 PSD가 아닐 수 있다. 공통 완전 관측 행을 사용한 결과와 결측 보정 결과를 따로 기록하고, PSD 검사와 보정 전후의 오차를 남긴다(제안).

경로 노출 행렬 W에서 직렬 구간 시간의 공분산은 선형 근사 $\Sigma_{\rm route}=W\Sigma W^\top$; W는 횟수 또는 가중치(무차원). 공유 도로를 두 번 사용하는 경로 및 서로 다른 시간대의 같은 도로를 구분한다. 자원 대기가 비선형이면 경로 합식만으로 도착을 추정하지 않고 시나리오 이벤트에서 재계산한다. 방법의 문헌 근거: Guo, Wallace, Kaut (2019), INFORMS Journal on Computing 31(4), 654–670, https://doi.org/10.1287/ijoc.2019.0906 ; 데이터의 실제 시공간 좌표 근거는 위 3.1–3.5.

## 4. 트랙터·트레일러·화물·정차를 분리한 가능성 시험용 공개 인스턴스

확률 점수가 높아도 물리적으로 불가능한 투어는 가능해지지 않는다. 이 절의 자료는 **확률적 공동 완료의 검증 자료가 아니라 하드 제약에 대한 독립 정답지**다. 제약을 새로 도입하려는 연구가 아니라 이미 존재하는 제약의 누락 및 상태 오염을 잡는 테스트로 사용한다. 미지원 축하중·swap 기능을 발견하면 기능 미지원으로 표시하며 기본 정책 실험을 바꾸지 않는다.

### 4.1 축하중과 3차원 적재

Corinna Krebs, Jan Fabian Ehmke (2021), EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 ; 데이터 https://doi.org/10.24352/UB.OVGU-2021-023 ; 파일 페이지 https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474 .

**확립:** Semi-Truck_Trailer_2021.zip 241.33 KB 및 Gendreau_et_al_2006.zip 65.26 KB. 새 세트는 고객 30/60/90/120, 물품 200/400, 물품 유형 10/100의 규모. 저자는 기존 3L-CVRP 자료에 축하중을 계산할 정보가 없어 실제 차량 데이터를 이용해 이를 추가했다고 설명한다. 논문은 물품을 놓을 때마다 축하중 가능성을 확인해야 하는 이유와 정역학식을 제시한다. 데이터 파일 별도 이용허락 유형/실행 코드 및 solution checker: not found. 공개 ZIP과 논문 오픈액세스만으로 데이터의 상업 재배포를 허용한다고 판정하지 않는다.

보완: Krebs, Ehmke, Henriette Koch (2021), OR Spectrum 43, 835–875, https://doi.org/10.1007/s00291-021-00645-w ; 데이터(2020) https://doi.org/10.24352/UB.OVGU-2020-139 ; 파일 https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0 . Overview.zip 1.51 MB; 고객 20/60/100, 물품 200/400, 종류 3/10/100. 자료 페이지에 시간창·용량·축하중·파손성·하중 지지력 정보 명시. 논문 CC BY 4.0(https://creativecommons.org/licenses/by/4.0/); 데이터 ZIP의 독립 라이선스 not found.

**제안(검증식 직접 정의):** 예를 들어 지점 x=0, L[m]에 두 지지점이 있는 단순 정적 보에 적재 중량 $m_j$[kg], 무게중심 $x_j$[m]를 놓았을 때, 적재분의 질량 환산 반력은

$$
R_2=\sum_j m_j x_j/L,\qquad R_1=\sum_j m_j-R_2.
$$

두 값 단위 kg(실제 힘은 각각 g를 곱한 N). 장비 자체 무게와 무게중심을 별도 항으로 더하고, 실제 세미트레일러의 킹핀 반력이 트랙터 축에 전달되는 구조에는 해당 차량별 정역학식을 사용한다. 이 단순 보 식을 모든 트랙터 조합의 법정 축하중 모델로 간주하지 않는다. 정차 k마다 화물 질량 합, 슬롯/부피 및 반력을 다시 계산해 출발/이동/하역/픽업 후의 판정을 비교한다. 총질량이 줄어도 배치에 따라 특정 축의 허용하중 초과가 남을 수 있고, 축 제한뿐 아니라 비음 반력과 지지 안정성도 검토해야 한다. 근거는 정역학의 직접 계산 및 위 Krebs·Ehmke 논문. 실제 법정 축 하중 한도는 지역별 기존 엔진 정의를 유지한다.

검증 한계: 확률 도로 상관, 공유 도크 큐, 트랙터 교체 시나리오, 다섯 자재 소비 정보는 not found. 3D 적재를 지원하지 않는 엔진에 축하중 결과를 요구하는 경우 별도의 기능 시험으로 분리한다.

### 4.2 First VeRoLog Challenge Swap-Body Vehicle Routing Problem

대회/자동 벤치마크 KU Leuven CODeS Research Group, Clautiaux 등 (2014) 문제 설명 제공처. https://benchmark.gent.cs.kuleuven.be/sbvrp/ ; 다운로드 https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; 파일 포맷 https://benchmark.gent.cs.kuleuven.be/sbvrp/media/input_output.pdf .

공식 다운로드 안내: 원대회 인스턴스 ZIP 38 MB, 신규 인스턴스 53 MB(대회 포맷) 또는 0.3 MB(압축 표현), 원대회 해 70 KB, 신규 해 350 KB. 입력의 상세형/compact형을 구분하며, compact형을 상세형으로 바꾸는 도구 안내도 있다. 공식 홈페이지는 validator 및 visualizer를 제공한다고 명시한다. Resources의 직접 열기는 cache miss로 도구 파일 다운로드와 코드/데이터 라이선스·독립 코드 크기 확인은 not found. 정확한 고객 수 분포는 ZIP 미검사로 not found.

**정차별 상태 비교에 특히 유용:** 공식 output 포맷은 정차당 한 행을 가지며 tour ID, tour position, location ID/type, semi-trailer attached, truck body ID, semi-trailer body ID, PARK/PICKUP/SWAP/EXCHANGE 등의 행위, 각 body에서 소비된 물량을 구분한다. 입력은 Locations, Vehicles, SwapActions, DistanceTimeCoordinates, DistanceTimesData 등의 데이터로 구성된다. 근거 https://benchmark.gent.cs.kuleuven.be/sbvrp/media/input_output.pdf .

제안하는 어댑터는 트랙터 ID, 트레일러 ID, body/cargo ID를 분리하고 이동 전후 연결 및 보관 위치를 각각 저장한다. 예를 들어 drop 직후 트랙터가 단독 이동하더라도 남은 화물은 drop된 객체에 존재해야 한다. 각 정차에서 실제 배달량, 남은 적재량, 다음 정차 접근 가능성, 동일 자산 동시 연결 오류를 별도 검사한다. 기존 엔진이 지원하지 않는 swap-body 동작을 지원한다고 주장하지 않는다.

**한계:** swap-body는 TAKT 세미트레일러/화물의 모든 법적·기계적 제약과 동등하지 않다. 공개 대회 인스턴스에는 다섯 부품 공동 준비확률, 연쇄 정체의 동시 관측, 실제 교대 및 도크 자원 상태가 있다는 증거가 없다. 따라서 시간/결합 예측의 근거가 아니라 상태기계 대조 자산으로 사용한다.

### 4.3 동시 집배송·시간창·적재 의존 비용

Carolin Hasse, Stefan Irnich (2025), Technical Report LM-2025-03, Johannes Gutenberg Universität Mainz, Branch-price-and-cut for the vehicle routing problem with simultaneous delivery and pickup, time windows, and load-dependent cost. https://logistik.bwl.uni-mainz.de/tech-reports/ ; 데이터·차량·결과 https://github.com/carolinhasse/VRPSDPTW-LDC ; 데이터 설명 https://github.com/carolinhasse/VRPSDPTW-LDC/blob/main/data_description.pdf .

공개 저장소에 FleetFiles, instances, results, MIT 라이선스가 표시된다. README에 Solomon 100고객 기반 Wang(2012) 변형 자료(https://oz.nthu.edu.tw/~d933810/test.htm)에서 고객의 무작위 부분집합을 선택해 새 인스턴스를 만들었다고 설명한다. 정확한 현재 파일 수·바이트 크기, 전체 실행 솔버 원시 코드 및 검증기, upstream 데이터의 별도 권리: not found. 코드 구현이 함께 제공된다고 가정하지 않는다. 데이터 설명 PDF 및 zip을 실제 검사하지 않았다.

제안하는 독립 검사:

$$
q^{\rm after}_k=q^{\rm before}_k-q^{\rm deliver}_k+q^{\rm pickup}_k,\quad
0\le q_k\le Q_{\rm trailer}.
$$

모든 q는 동일 단위(개, 팔레트, kg 중 하나; 혼용하지 않음), Q는 해당 트레일러 허용량. 기존 엔진의 집배송 순서에 따라 중간 상태(하역 직후 또는 적재 직후)도 확인한다. 예컨대 용량 10, 도착 적재 8, 배달 5, 픽업 6이면 하역 후 픽업은 8→3→9(가능), 픽업을 먼저 하면 8→14→9로 중간 상태 위반이다. 수치는 직접 구성한 합성 단위시험이며 논문 결과가 아니다. 물리 접근, 화물 종류, 시간창, 픽업 선행 여부와 축하중은 별도 검사다.

Hasse–Irnich 목적의 적재 의존 비용은 TAKT의 운행비/연료 비용과 자동으로 동일하지 않다. 데이터로 하중의 상태 전이 및 비용 단위 테스트를 할 수 있지만 기존 장부 계수나 새 점수 가중치를 채택할 근거는 아니다.

### 4.4 정차 검증 인터페이스(제안)

| 독립 검사 | 저장해야 할 최소 사실 | 외부 정답지 |
|---|---|---|
| 연결 | tractor_id, trailer_id, attach/detach, 위치, 시간 | VeRoLog 정차별 연결·swap 결과 https://benchmark.gent.cs.kuleuven.be/sbvrp/media/input_output.pdf |
| 용량/물량 | freight_id, item, unit, 양, placement, pickup/deliver 순서, pre/post load | https://github.com/carolinhasse/VRPSDPTW-LDC ; https://doi.org/10.24352/UB.OVGU-2021-023 |
| 시간창 | 도착, 서비스 시작/종료, 이전 정차 출발, 시간창, 가용 여부 | https://github.com/yehias21/svrpbench ; https://github.com/INFORMSJoC/2025.1189 |
| 도로 노출 | 도로 키, entry/exit tick, 공통 충격 세계 ID | https://github.com/iarai/NeurIPS2022-traffic4cast |
| 하드 제약 통과 | 위 제약 및 원래 법정 운전/휴식 검사 결과; 실패 이유 | 기존 엔진 규칙(내부 브리프, 공개 URL not found) |
| 공동 자재 시작 | 배치 ID, 필요한 5품목 수량, 실제 배분·재고 소비·사용가능 시각 | 외부 직접 정답 not found; 자체 fixture 필요 |

물리 가능성의 외부 검증에 실패한 후보는 확률 점수가 아무리 좋아도 승인하지 않는다. 기준 정책과 신규 정책이 같은 하드 검사를 호출하게 하되 검증 자산의 추가 제약을 기본 운영 정책에 섞지 않는다.

## 5. 독립 시뮬레이션 도구: SUMO를 외부 교통 사건 생성기로 사용

Pablo Alvarez Lopez, Michael Behrisch, Laura Bieker-Walz, Jakob Erdmann, Yun-Pang Flötteröd, Robert Hilbrich, Leonhard Lücken, Johannes Rummel, Peter Wagner, Evamarie Wießner (2018), IEEE ITSC, Microscopic Traffic Simulation using SUMO, https://doi.org/10.1109/ITSC.2018.8569938 ; 공식 문서 https://eclipse.dev/sumo/docs/ ; 소스 https://github.com/eclipse-sumo/sumo .

**확립:** SUMO는 미시적 교통 시뮬레이터로 문서상 EPL 2.0, 조건에 따라 GPL 2 이상 secondary license 적용 가능. 고정 route, vehicle type, 출발 시각, stop duration/until 등이 정의되며 seed와 다수 RNG 스트림을 제공한다. https://eclipse.dev/sumo/docs/Simulation/Randomness.html ; https://eclipse.dev/sumo/docs/Definition_of_Vehicles%2C_Vehicle_Types%2C_and_Routes.html ; https://eclipse.dev/sumo/docs/Tools/Routes.html . 정확한 설치 용량 및 최신 릴리스는 이번 보고서에서 not found(버전을 고정한 실행 미수행).

**제안:** TAKT와 SUMO를 통합 제품으로 만들기 전에 고정 가상 도로망에서 여러 트럭이 공유 병목을 통과하는 사례를 만들고, 매 seed에서 모든 차량의 실제 경로 이동시간을 같은 시나리오로 내보낸다. 도로에 대한 관측 실현 벡터만 TAKT의 외생 이동시간 입력에 제공한다. 실제 대형 차량 동특성 및 병목 보정에 highD/DT-CARGO를 참고할 수 있으나 서로 다른 현장 자료라는 점을 명시한다. SUMO의 도로 시뮬레이션 결과는 독립 구현의 모의 결과이지 공장 관측 정답이 아니다.

공통 seed만으로 임의의 route 변경에도 외생 사건이 같은 값으로 유지된다는 보장은 없다. 동일 외부 차량 유입·교통 충격의 ID와 시간, 후보별 교통 반응을 별도로 보존한다. 도크의 큐, 차량 연결, 화물 수량 및 제조 배치에 대한 TAKT 전용 자동 연계기/공개 플러그인: not found. 도로 효과를 검증하기 위해 도입하는 것으로 기존 법규·비용 평가 엔진을 대체하지 않는다.

## 6. 공개 자산을 다섯 품목 정답으로 변환하는 최소 수학 계약

이 절은 일반 이론 반복이 아니라 다운로드한 자산과 내부 테스트의 공통 I/O를 명시한다. 선행 보고서 §1–3, §6의 수학 정의 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md .

### 6.1 정보와 목표의 정의

| 기호 | 정의·단위 |
|---|---|
| t, d, H | 현재 판단 틱, 자재 필요 마감 틱, 실행 종료 틱; 절대 tick(1=30초) |
| u | 기존 하드 검사를 통과한 후보 투어; ID |
| I_t | 그 시점까지 관측 가능한 차량/연결/재고/확정 수요·도로·교대/도크 정보; 상태 |
| A_i(u,ω) | 세계 ω에서 i번째 필요 품목 수량이 실제 사용 가능해진 틱, i=1…5; 미도착 시 검열 또는 +∞ |
| F_i(a|I_t,u) | 조건부 주변 CDF; 무차원 |
| Σ_A | 동일 세계의 5×5 조건부 도착 공분산; tick² |
| B | 실제 배치 시작 가능 시각; tick |
| K | 후보 평가에 사용하는 공동 시나리오 개수 |

원래 규칙에서 다섯 품목이 한 번 확보된 뒤 예약/보존되고 비자재 가용이 유지된다면

$$
M=\max_i A_i,\quad B=\max(t,r_b,R_b,M),\quad
p(u)=P(M\le d\mid I_t,u).
$$

r_b는 수요 release, R_b는 설비 등 비자재 준비 시각(둘 다 tick). 다른 배치가 먼저 소비하거나 설비 가용이 끊기면 $B$는 기존 이벤트 큐에서 다섯 재고 조건과 설비·수요 조건이 동시에 성립하는 첫 시각으로 직접 판정한다. 따라서 키트 공동 완료와 작지 마감/정시율은 다른 지표다. 위 정의는 내부 조건으로부터 직접 유도. 공개 자동차 조립 정답 자료는 not found.

### 6.2 후보 점수의 재현용 세 계산기

$$
p_{\rm point}=\mathbf1\{\max_i \widehat A_i\le d\},\quad
p_{\rm ind}=\prod_i F_i(d\mid I_t,u),\quad
\hat p_{\rm joint}=K^{-1}\sum_{k=1}^{K}\mathbf1\{\max_i A_{ki}\le d\}.
$$

첫째는 점 ETA, 둘째는 조건부 독립 근사, 셋째는 동일 세계의 표본 결합. 모두 무차원. $\hat p$ 표본들이 서로 독립이면 $SE=\sqrt{p(1-p)/K}$; 동일 세계 내 부품 5개를 K×5개의 독립 관측으로 간주하지 않는다. 가중 SAA의 경우 $\sum_k w_k=1,w_k\ge0$인 시나리오 가중치를 쓸 수 있고 분모와 유효 표본 수를 명시한다. 조건부 모형과 평가 분리의 참고 구현: https://github.com/INFORMSJoC/2025.1189 ; 확률 시간창 참고 https://doi.org/10.1007/s10288-021-00476-z .

Gaussian 대조 팔은 표준화한 $z_i=(d-\mu_i)/\sigma_i$ 및 상관행렬 R에서 $\Phi_5(z;R)$, $\sigma_i$ 단위 tick. 실제로 결합 정규인 경우에만 이 식이 정확하다. 결정론 품목은 먼저 성공/실패를 판정한다. 공분산이 같아도 꼬리 또는 고차 의존이 다를 수 있으므로 정규·t·경험적 재표본의 결과를 비교한다. 기존 논문 근거 https://doi.org/10.1111/j.1751-5823.2005.tb00254.x ; https://doi.org/10.1016/j.ejtl.2021.100029 . 정규 또는 극값 근사를 외부 센서의 평균 오차만으로 채택하지 않는다.

**기존 장부 기반 행동 가치(제안):**

$$
\widehat V(u)=\frac1K\sum_{k=1}^{K}[J(u_0,\omega_k)-J(u,\omega_k)],
\qquad J=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+C_{\rm other}.
$$

u_0는 기준 행동, J,V는 기존 비용 단위. 양의 V는 절감. 키트 확률은 진단 및 후보 계산에 사용하되 새로운 중복 비용 항으로 넣지 않는다. 기존 마감 시 지각 비용을 유지한다. 외생 세계 k를 공유해야 하며 같은 장부 안에서 공통 도로 및 자원 대기가 함께 전파되어야 한다. 법적/물리적 실패는 확률로 상쇄하지 않는다. 기존 점수/장부의 내부 공개 URL은 not found; 선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md 에 정의.

## 7. 고정 주변분포와 변경된 의존성을 가진 재현 fixture 제안

### 7.1 정확한 유한 표본(외부 파일 없이 즉시 구현 가능)

일반 보고서의 2점 분포 예시와는 별도로, 실제 저장 가능한 20행짜리 정답 fixture를 제안한다. 모든 후보 A의 각 품목이 d−10틱 또는 d+10틱이며 20행 중 정확히 18행 정시, 2행 지연이다. 모든 환경에서 각 열의 값은 동일하고 세계 가중치는 1/20. 아래 행번호는 0부터 시작한다.

| 환경 | 각 품목 i(0…4)의 지연 행 | 공동 성공 | 동시에 지연하는 최대 품목 수 |
|---|---|---:|---:|
| E-shared | 모두 행 0, 1 | 18/20 = 0.90 | 5 |
| E-mixed | 모든 품목 행 0, 각 품목 별 행 i+1 | 14/20 = 0.70 | 5 |
| E-exclusive | 각 품목 행 2i, 2i+1 | 10/20 = 0.50 | 1 |

행번호 선택, 확률, 늦는 최대 품목 수는 직접 계산한 합성 정답. 실제 교통 상관의 추정값 아님. 서로 다른 품목의 지연 비트 J_i,J_j에 대해 주변 P(J_i=1)=0.1, 분산 0.09. 두 비트 모두 늦는 확률은 shared 0.1, mixed 0.05, exclusive 0. 각각의 상관은 $(P(J_iJ_j=1)-0.01)/0.09$, 따라서 1, 4/9, −1/9. A_i=d−10+20J_i이므로 도착 공분산은 $400[P(J_iJ_j=1)-0.01]$ tick², 즉 각 비대각 36,16,−4 tick²; 대각 36 tick²로 고정된다. 상관행렬은 실제 표본으로부터 계산한 것이므로 PSD. 표의 각 열을 같은 값과 같은 단위로 보존하는 것을 실행 시 assertion으로 확인한다.

독립 이론 확률은 $0.9^5=0.59049$이며 20행에서 정확히 이 수치를 만들 수 없으므로 별도 가중 2^5=32개 비트 상태로 정확한 독립 정답을 만든다. 각 행 가중치는 $0.1^{\sum_i J_i}0.9^{5-\sum_i J_i}$이다. 가중치의 합 1, 주변 0.1을 검증한다. 표본 개수가 다른 사실을 숨기지 않는다.

후보 B는 네 품목이 확정 정시이고 한 품목만 20행 중 15행 정시라면 $p_B=0.75$이며 모든 환경에서 같다. 점 ETA가 모두 정시라고 판단할 경우 두 후보 점수 동률, 독립 점수는 A=0.59049 대 B=0.75로 B 우선, 공동 점수는 E-shared에서 A 우선, E-mixed/E-exclusive에서 B 우선. 따라서 의존성만 변경한 정확한 순위 전환을 자동 검사할 수 있다. 이 계산에서 A/B의 다른 비용·합법성·후속 배치 영향이 같다고 가정했다. 실제 총비용 순위가 같다는 증거는 아니다.

다음 코드는 본 보고서가 제안하는 자체 최소 fixture(외부 라이브러리 없이 실행 가능한 Python 예시이며 이번 조사에서 실행하지 않음).

~~~python
from fractions import Fraction
from itertools import product

def fixture(kind, d=200):
    rows = []
    for k in range(20):
        values = []
        for i in range(5):
            if kind == "shared":
                late = k in (0, 1)
            elif kind == "mixed":
                late = k in (0, i + 1)
            elif kind == "exclusive":
                late = k in (2*i, 2*i+1)
            else:
                raise ValueError(kind)
            values.append(d + 10 if late else d - 10)
        rows.append(values)
    return rows

def sorted_columns(rows):
    return tuple(tuple(sorted(c)) for c in zip(*rows))

def probability(rows, d=200):
    return Fraction(sum(max(r) <= d for r in rows), len(rows))

def independent_exact():
    rows = []
    for bits in product((0, 1), repeat=5):
        n = sum(bits)
        rows.append((bits, Fraction(1, 10)**n * Fraction(9, 10)**(5-n)))
    assert sum(w for _, w in rows) == 1
    for i in range(5):
        assert sum(w for j, w in rows if j[i]) == Fraction(1, 10)
    return sum(w for j, w in rows if not any(j))

shared, mixed, exclusive = map(fixture, ("shared", "mixed", "exclusive"))
assert sorted_columns(shared) == sorted_columns(mixed) == sorted_columns(exclusive)
assert probability(shared) == Fraction(9, 10)
assert probability(mixed) == Fraction(7, 10)
assert probability(exclusive) == Fraction(1, 2)
assert independent_exact() == Fraction(59049, 100000)
~~~

근거 유형: 자체 확률 구성, 직접 산술; 순위 재배열에 의한 주변 고정 방법의 문헌 참고 Ronald L. Iman, W. J. Conover (1982), Communications in Statistics – Simulation and Computation 11(3), 311–334, https://doi.org/10.1080/03610918208812265 . 실제 공장 데이터가 아니므로 실험 결과로 발표하지 않는다.

### 7.2 같은 공분산에서 꼬리가 달라지는 더 강한 반증 시험

다섯 비트의 32개 조합, 각 1/32의 독립 분포와 짝수 parity 16개 조합(각 1/16), 홀수 parity 16개 조합(각 1/16)을 구성한다. 모두 각 비트의 주변 확률 1/2, 쌍 공분산 0. 모두 정시(비트 전부 0) 확률은 각각 1/32, 1/16, 0. 이는 선행 보고서의 반례를 그대로 재현하는 fixture로, 외부 데이터가 없어도 정확한 산술 결과를 unit test로 저장할 수 있다. 공분산을 알면 항상 결합이 정확하다는 가설을 기각한다. 출처 및 기존 논의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md ; 꼬리 의존 관련 Demarta & McNeil (2005), International Statistical Review 73(1), 111–129, https://doi.org/10.1111/j.1751-5823.2005.tb00254.x .

### 7.3 공개 교통 관측을 사용한 주변 고정 및 공유 충격 생성

**제안:** Traffic4cast/UTD19/국내 콘존에서 같은 날짜·시간의 잔차 벡터를 먼저 보존한다. DT-CARGO에서 트럭 운행 주변분포를 따로 구할 수 있지만 두 자료가 동일 개체·날짜라는 보장은 없으므로 합성 혼합임을 기록한다. 후보별 고정 ETA $\hat a_i$와 잔차 값의 동결된 열 $E_i=(e_{1i},...,e_{Ki})$를 만든다.

- D0(독립 대조): 각 품목 열을 별도의 고정 seed로 순열.
- D1(경험적 공통): 같은 날 관측된 다섯 경로의 순위 벡터를 사용해 동결된 각 열의 값을 순위대로 재배열.
- D2(공통 요인): 같은 도로·교대·도크 외생환경·동일 트레일러의 노출 행렬 W를 설정하고 잠재 정규 상관을 만든 뒤 순위 재배열.
- D3(꼬리): 경험 블록 또는 t-copula/희귀 공통 사고 상태로 잠재 순위를 만들고 동일 열을 재배열.
- D4(반증 대조): 표 7.1의 배타/공통/혼합, 표 7.2의 동공분산-상이결합 정답.

예를 들어 공유 요인 벡터 $Z$와 개별 $\epsilon_i$를 독립 표준정규라 하고, 각 $||w_i||^2\le1$에서

$$
L_i(\lambda)=\sqrt{\lambda}\,w_i^\top Z+
\sqrt{1-\lambda||w_i||^2}\,\epsilon_i,\quad 0\le\lambda\le1.
$$

잠재 분산은 1, 서로 다른 i,j의 공분산은 $\lambda w_i^\top w_j$이다. 잠재 L_i의 순위에 동결된 E_i의 오름차순 값을 대응시킨다. $A_{ki}=\hat a_i+E_{\pi_i(k),i}$. W와 λ는 무차원; 실제 ETA Pearson 상관은 비선형 순위 변환 후 별도로 측정한다. λ=0,0.25,0.5,0.75,1은 제안된 스트레스 격자이지 실측 범위가 아니다. 한 열을 다시 생성하는 것이 아니라 순열만 변경하므로 각 열의 경험 CDF, 평균, 분산, 고정 ETA 대비 MAE/RMSE가 완전히 동일하다. 순위동점 처리를 고정하고, 원본 열의 hash와 변환 후 열 hash를 비교한다. 근거: Iman & Conover (1982) https://doi.org/10.1080/03610918208812265 ; 동일 시간 관측 자산 https://github.com/iarai/NeurIPS2022-traffic4cast ; https://doi.org/10.3929/ethz-b-000437802 .

교대/도크 서비스 지연의 측정 근거가 없으므로 해당 요인의 합성 크기는 따로 기록한다. 이미 예정된 교대 일정은 관측 정보 I_t에 포함하고 미관측 변동만 확률화한다. 도크는 한 사건 큐에서 경쟁하며, 별도로 상관된 큐 대기시간을 다시 합산하지 않는다. 같은 트레일러에 실려 동일 이동을 하는 화물의 시간을 임의 순열로 분리하지 않는다. **ETA 벡터 단위 수학 시험**에서 부품별 순열이 물리적으로 불가능한 순서를 만들 수 있다는 이유로 운영 장부 검증으로 해석하지 않는다.

### 7.4 세 층의 명확한 경계

| 층 | 동일하게 유지하는 분포 | 허용 변화 | 판정 가능한 것 |
|---|---|---|---|
| A: 고정 ETA fixture | 후보별 각 품목의 모든 실현 ETA 잔차 열 | 의존 순열만 | 결합확률, 순위, Brier/log score의 순수 의존성 효과 |
| B: 외생 이동/서비스 시나리오 | 각 링크·서비스 외생 요인의 주변분포 | 공유 충격, 실제 큐·휴식 상태 전파 | 경로 및 정차 가능성, 법적/물리적 상태, 실제 ETA 분포 변화 |
| C: 운영 paired seed | 동일 외부 수요/환경 및 상태·제약·장부; 같은 훈련 주변 예측 모델 | 정책이 선택한 투어와 내생 큐 | 전체 비용·정시율·막힌 작지 및 배차 가치 |

B에서 링크 주변을 고정하더라도 경로 합이나 대기 후 ETA 주변 자체가 달라지는 것은 자연스러운 효과다. C의 정책 변경으로 실제 방문 경로/표본 선택이 달라지는 것도 효과의 일부. 그러므로 A와 C를 같은 실험이라고 부르지 않는다. 이는 직접 설계 규칙이다. 외부 참조의 시공간 확률 모형과 조건부 평가: https://doi.org/10.1287/ijoc.2019.0906 ; https://doi.org/10.1287/ijoc.2025.1189 .

## 8. 보류 시드 시험, 분모 및 반증 기준

### 8.1 재현 매니페스트

다음은 연구 라이브러리에 추가할 최소 항목(제안). GitHub 파일은 이번 요청에 따라 이 보고서만 커밋하며 실제 코드나 데이터는 추가하지 않는다.

~~~yaml
dataset_id: source-name-and-version
origin_url: full-source-url
paper_doi: full-doi-url
retrieved_at: ISO-8601
license_code: declared-spdx-or-not-found
license_data: declared-license-or-not-found
source_sha256: computed-after-download
transform_code_sha: immutable-commit
schema_version: version
time_zone: source-zone
time_unit_original: min_or_s_or_tick
time_unit_engine: tick
observation_kind: measured_aggregate_or_trajectory_or_synthetic
shared_world_key: date_block_or_seed
missing_rows: count_and_reason
split_by: day_or_recording_or_board_seed
train_hash: hash
validation_hash: hash
test_hash: hash
marginal_hash_by_part: hash_of_sorted_five_columns
score_model_version: version
hard_constraint_version: existing_engine_version
ledger_version: existing_engine_version
~~~

공개 다운로드가 막히거나 라이선스가 모호하면 해당 자산을 unavailable/license-pending으로 두고, 링크를 보존하되 제품에 포함하지 않는다. 외부 재현 결과를 저장할 때는 원래 논문 목적값의 단위 및 평가 분모, 실행 환경, 코드 commit 및 솔버 버전을 명시한다. 방법 참조: INFORMS 공식 스냅샷 https://github.com/INFORMSJoC/2025.1189 ; SVRPBench 배포 https://huggingface.co/datasets/MBZUAI/svrp-bench .

### 8.2 테스트 순서 및 팔

1. 위 20행/32행/16행 합성 정답으로 joint 계산기를 먼저 검증한다. 모든 주변 hash와 정답 분수, 고차 의존 반례가 일치하지 않으면 다음 단계로 진행하지 않는다.
2. SVRPBench의 10~100 고객 등 작은 공개 인스턴스와 Contextual SVRPTW의 조건부 생성/평가를 각각 독립 수행한다. 시간창 위반 및 원래 외부 목적값을 먼저 비교하고, 이후에만 다섯 가상 화물을 추가한다. 외부 공식 고객 수 범위 출처: https://github.com/yehias21/svrpbench ; https://github.com/INFORMSJoC/2025.1189 .
3. 외부 관측 자료에서 시간대와 날짜를 통째로 분리해 조건부 잔차를 추정한다. 공유 노출의 종류별로 test block을 보류한다. 같은 주의 상관 데이터가 학습/테스트에 동시에 들어가지 않게 한다. source time zone을 보존하고 동일 구간 ID를 단순 위치명으로 대체하지 않는다.
4. 모든 후보를 같은 상태 snapshot에서 평가한다. 점 ETA, 독립 주변, Gaussian joint, 경험적 joint, 동일 시나리오 장부 차이의 팔을 둔다. 예측 RNG와 참값 환경 RNG는 분리한다. 정차마다 실제 관측을 받은 후 조건부 분포를 재평가하되 미래 사고/도크 완료시각을 현재 피처로 사용하지 않는다.
5. 정책 운영 비교는 기존 외부 수요/차량/법규/장부를 고정하고 paired seed를 사용한다. 적정 seed 수·가설 검정력·채택 임계값은 현행 판정 계약과 pilot 분산에서 사전 결정할 것. 적정 값은 not found. 이전의 15쌍을 충분하다고 자동 채택하지 않는다.

### 8.3 보정, 가능성, 순위 및 정책 평가

N은 독립적으로 평가할 고정 후보-배치-의사결정 기록 수. 같은 seed 안의 기록은 서로 의존하므로 최종 CI는 seed/day 단위로 계산한다. p_hat은 예측, $Y_n=\mathbf1\{M_n\le d_n\}$ 또는 실제 수량 동시 충족 조건의 이진 관측이다. $p_{\rm ref}$는 높은 표본의 독립 평가 또는 알려진 정확한 합성 정답이다.

| 지표 | 식·분모 및 단위 | 어떤 자산이 정답을 주는가 |
|---|---|---|
| MAE | $(5N)^{-1}\sum_{n,i}|A_{ni}-\hat A_{ni}|$, 5개 완전 관측일 때; tick | 층 A의 동결 열; 외부 ETA 라벨로 만든 proxy |
| RMSE | $\sqrt{(5N)^{-1}\sum_{n,i}(A_{ni}-\hat A_{ni})^2}$; tick | 같은 열의 동일성 검증. 미도착은 별도 분모 |
| Brier | $N^{-1}\sum_n(\hat p_n-Y_n)^2$; 무차원 | 합성 정답, held-out 공동 표본 |
| Log loss | $-N^{-1}\sum_n[Y_n\log\hat p_n+(1-Y_n)\log(1-\hat p_n)]$; 자연로그, 무차원 | 위와 동일; 0/1 극단 오예측 처리 사전 지정 |
| 공동 확률 오차 | $N^{-1}\sum_n|\hat p_n-p_{{\rm ref},n}|$; 0–1 | 정확히 알려진 20행/32행/16행 혹은 고정밀 Monte Carlo |
| 잘못 승인 | $\#(\hat p\ge1-\epsilon,\ p_{\rm ref}<1-\epsilon)/\#(\hat p\ge1-\epsilon)$ | 확률 임계값과 기준 계산에서의 가능성. 분모 0은 NA |
| 잘못 거절 | $\#(\hat p<1-\epsilon,\ p_{\rm ref}\ge1-\epsilon)/\#(p_{\rm ref}\ge1-\epsilon)$ | 승인과 다른 분모. p_ref CI가 임계값을 가르면 미결로 별도 집계 |
| 물리 실패 | 위반 정차 수/검사한 정차 수 및 위반 투어 수/검사 투어 수 | 축하중·swap-body·집배송 외부 해 및 내부 checker |
| 순위 일치 | 기준과 같은 순서인 후보쌍/비교 가능 후보쌍 | 독립 고정밀 리플레이; 동률 및 기준 불확실 제외 수 기록 |
| 행동 regret | $J_{\rm ref}(u)-\min_vJ_{\rm ref}(v)$; 기존 비용 단위, 같은 합법 후보 집합 | 실제 TAKT 고정밀 시나리오 장부 |
| 전체 OTIF | 실행 내 납기 작지 중 정시 마감 수/실행 내 납기 작지 전체 | 기존 엔진; 미완료는 정시 성공 아님 |

Brier/log loss의 proper scoring 근거 Tilmann Gneiting, Adrian E. Raftery (2007), Journal of the American Statistical Association 102(477), 359–378, https://doi.org/10.1198/016214506000001437 . 외부 확률 feasibility의 근거 https://doi.org/10.1007/s10288-021-00476-z ; 물리 검사 출처 https://doi.org/10.24352/UB.OVGU-2021-023 ; https://benchmark.gent.cs.kuleuven.be/sbvrp/ . 나머지는 사용자 요청 및 프로젝트 규칙에서 직접 정의한 계측 지표다.

확률 보정의 reliability bin은 테스트 전 경계를 확정하고 각 bin의 평균 예측, 성공률, 분모, 신뢰구간을 표시한다. 고정 주변분포 확인은 전체 평균만이 아니라 후보/품목/조건별 sorted hash가 같아야 통과한다. 기준 확률이 알려진 합성 E-mixed에서 독립 예측 p=0.59049, 참 p=0.70이면 정확한 공동 예측의 기대 Brier 개선은 $(0.70-0.59049)^2=0.0119924401$이다. Bernoulli 사건에서 $E[(q-Y)^2]=p(1-p)+(q-p)^2$로 직접 유도. 외부 성과가 아니라 정답지의 수치다.

### 8.4 명시적 반증 조건

- **H-1(주변 유지):** 층 A의 sorted hash가 달라지면 해당 실험은 무효. 새로운 ETA 예측기가 좋아진 결과를 의존성 개선으로 보고하지 않는다.
- **H-2(보정):** 독립 환경에서 joint가 독립과 동일한 정답을 내지 못하거나, 공동 환경의 보류 시드에서 Brier/log loss/공동 확률 오차를 개선하지 못하면 해당 공동 모형의 채택 가설을 지지하지 않는다. 표본 부족이면 미결.
- **H-3(공분산 충분성):** 동공분산 parity와 꼬리 시험에서 Gaussian의 체계적 오류가 발생하고 경험적 공동 모델이 개선하면 공분산만으로 충분하다는 가설을 반증.
- **H-4(배차 가치):** 보정 개선이 있더라도 paired 실제 운영에서 regret·전체 비용·정시율 및 기존 legal/blocked 계약이 악화되거나 사전에 정한 개선/비열등 마진에 미달하면 정책 교체를 채택하지 않는다.
- **H-5(물리):** 정차별 검사에서 용량·연결·선행관계 오류가 나타나면 그 후보의 점수에 상관없이 실패. 기존에 없던 위반 허용 금지.
- **H-6(외부 전이):** SVRPBench·SUMO에서의 성과가 다른 판과 보류 세계에서 사라지면 외부 결과를 제품 성능으로 승격하지 않는다.

같은 seed s의 비용차 $\Delta_s=J_s(\mathrm{joint})-J_s(\mathrm{ind})$, paired 평균 $\bar\Delta=N_s^{-1}\sum_s\Delta_s$, 표준오차 $s_\Delta/\sqrt{N_s}$, N_s는 독립 seed 쌍 수. 부트스트랩 또는 짝 신뢰구간은 seed 전체를 재표본화한다. 법적 위반, 미완료/막힌 작지 및 종료 시 지각 미계상은 개별 진단을 보존한다. 장부 수정 대안은 명시적으로 다른 시험에서만 평가한다. 이 판정은 제안이며 사용자 제공 기존 판정 계약이 우선한다. 외부 배포 자료로 실제 TAKT에서의 개선을 검증했다는 보고는 not found.

## 9. 취득 및 구현 순서와 조사 한계

| 단계(제안) | 취득/검사 단위 | 완료 기준 |
|---|---|---|
| A | MIT SVRPBench, Hasse–Irnich, INFORMS 스냅샷 | 원본 version·license 및 데이터 hash 고정, 일부 작은 사례의 스키마/결과 읽기 성공 |
| B | 자체 20행/32행/16행 fixture | 모든 정확 확률, 주변 hash, 순위, 하드 검사 회귀시험 통과 |
| C | VeRoLog 및 OVGU ZIP | 데이터 권리 확인 후, 정차별 적재/연결 checker 독립 비교; 미지원 제약 기록 |
| D | 국내 콘존, Traffic4cast, UTD19, DT-CARGO, highD | 적법한 다운로드 및 동시간대 데이터 준비; 원본과 파생값 구별; 지역·기간 holdout |
| E | SUMO 독립 교통 시나리오 및 TAKT shadow replay | 공통 세계의 충격 일관성, 계산 시간, 예측 누출 없음 |
| F | 봉인된 paired seed | 기존 판정 계약 하에서 보정과 행동 성과를 별도 판정, 실패도 기록 |

결손 요약: (1) 시드 3편의 원래 실행 인스턴스·코드 완전 패키지, (2) 실차 도로·교대·도크·자재의 동시 기록, (3) 대상 공장별 조건부 상관/꼬리 계수, (4) 법적 및 복합 적재·연결·BOM을 모두 포함한 공개 통합 fixture, (5) 기존 TAKT 장부의 실제 절감률과 최적 샘플 수: **not found**. 기존 자료(BonnTour, DCRNN, PeMS, NGSIM, Kaut generator)는 선행 보고서 §5에 이미 있으므로 상세 반복을 생략했다.

직접 열기 실패/한계: Bakach 출판사는 403(검색 색인의 초록 및 선행 보고서 공개 원문 경로 참조), SVRPBench 논문 및 SBVRP 포맷 PDF는 추출 본문을 확인했으나 페이지 이미지 렌더링은 cache miss, ETH 데이터 레코드 직접 열기 timeout(공식 사이트와 레코드 검색 색인에서 규모/권리 확인), DT-CARGO 후속 레코드 429, 국내 linkedData·VeRoLog resources 직접 열기 cache miss. 인스턴스 및 공개 코드의 원래 파일 해시나 재현 실행 성공은 확인하지 않았다. 라이선스 표시가 없는 항목은 명시적으로 not found로 남겼다. 모든 선택 및 숫자 예제는 연구 설계이며 운영 모델에 직접 적용한 것은 아니다.

## 10. 최종 권고 — 이 시각이 X016에서 바꾸는 것

| 권고 / 우리 사례에서 바뀌는 것 | 근거 URL |
|---|---|
| 확률 VRP 점수의 외부 회귀시험을 먼저 만들고, 논문 숫자를 원자료 없는 상태에서 재현했다고 하지 않는다. | https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://link.springer.com/article/10.1007/s10288-021-00476-z |
| 조건부 특징·시나리오·공분산·고정 솔루션 평가의 경계를 구현 계약으로 차용한다. | https://doi.org/10.1287/ijoc.2025.1189 ; https://doi.org/10.1287/ijoc.2025.1189.cd ; https://github.com/INFORMSJoC/2025.1189 |
| 같은 날짜·도로의 동시 관측을 유지하고 독립 날짜 조합으로 상관을 추정하지 않는다. | https://github.com/iarai/NeurIPS2022-traffic4cast ; https://proceedings.mlr.press/v220/neun23a.html ; https://doi.org/10.3929/ethz-b-000437802 ; https://www.data.go.kr/data/1764/linkedData.do |
| 실차 주변 운행·정차의 보정 자료와 공유 도로의 상관 자료를 구별한다. | https://doi.org/10.1016/j.dib.2023.109246 ; https://zenodo.org/records/7599687 ; https://levelxdata.com/highd-dataset/ |
| 각 정차 후 적재·축하중·연결 및 화물 수량을 다시 검사하고 확률 점수와 하드 검사 결과를 분리한다. | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.24352/UB.OVGU-2020-139 ; https://benchmark.gent.cs.kuleuven.be/sbvrp/ ; https://github.com/carolinhasse/VRPSDPTW-LDC |
| 공통 병목을 생성하는 독립 교통 도구를 검증에 쓰되 제조 장부나 법규를 교체하지 않는다. | https://eclipse.dev/sumo/docs/ ; https://eclipse.dev/sumo/docs/Simulation/Randomness.html |
| 주변 ETA 열을 정확히 동결한 자체 joint fixture와 별도의 실제 사건 운영 시험을 구축한다. | https://doi.org/10.1080/03610918208812265 ; https://doi.org/10.1111/j.1751-5823.2005.tb00254.x ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md |
| 보류 시드에서 보정·순위·장부 및 기존 법적/물리적 계약을 함께 평가하고 개선 실패를 반증으로 기록한다. | https://doi.org/10.1198/016214506000001437 ; https://doi.org/10.1287/ijoc.2025.1189 ; 기존 판정 계약 내부 브리프(공개 URL not found) |
