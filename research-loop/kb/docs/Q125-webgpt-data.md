---
id: Q125-webgpt-data
question_id: Q125
domain: logistics
source: webgpt-data
title: 순서 납입(JIS) 호출에서 세트 중 한 부품이 늦을 때 — 통째로 잠그나 쪼개나
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q125 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q125. JIS 결품·순서 단절·재순서화: 재사용 가능한 공개 증거와 독립 검증 체계

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터. 조사 방식: 일반 채팅에서 직접 웹 검색, 발행기관·학술 출판사·저자 데이터 저장소·코드 저장소·이슈 트래커 대조. Deep Research 미사용.

## 0. 결론: 공개 데이터가 해결하는 문제와 해결하지 못하는 문제

기존 일반 조사 원문을 GitHub에서 읽었다. 대상: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q125/webgpt.md (읽은 blob SHA f8a3ab813d1c591becabe54972b5a6d0f2125d1d). 이 보고서는 기존 원문의 OEM 운영 사례, 메시지 개념 설명, 일반 수치와 정책 분류를 반복하지 않고, 실제 재사용 가능성이 있는 입력·정답·검증 코드·재현성 자료의 관점만 보강한다.

**핵심 결론: OEM이 하나의 부품 결품 때문에 차량 전체의 공급 슬롯을 항상 잠그는지, 품목만 분리 복구하는지에 대한 공장별 실측 정답 데이터는 not found. 그러나 이 문제를 구성하는 BOM·정적 서열·온라인 버퍼·메시지 구문·이벤트 모형을 각각 독립 시험할 공개 자원은 있다. 특히 실제 교대조 수요까지 공개한 Max-CSP와 명시적 CC BY 4.0 생산망 데이터는 기존 조사에 없는 증거다.**

본 조사에서 추천하는 검증의 층위:

| 등급 | 자원 | 가능한 판정 | 불가능한 판정 |
|---|---|---|---|
| E1 데이터 의미·구문 | VDA/UN DELJIT, 독립 EDIFACT 파서 | 순번과 품목 행, 파싱 및 오류 처리 | OEM의 실물 결품 처리 승인 |
| E2 실제 산업 입력의 일부 | Quetschlich 등 자동차 생산망, Pontes 등의 165개 실제 수요, ROADEF | 실제 규모의 BOM·수요·서열 제약에서 모델이 깨지는지 | 차량별 실제 부품 도착과 재순서화 결정의 일치 |
| E3 합성/가공 실험 | Sun 등의 247개, Brammer 등의 2,160개, Adenipekun 등의 36개, Lübben 등의 1,050개 | 알고리즘의 견고성, 크기 확장, 교란 스트레스 | 대상 공장 결품 분포·금액 추정 |
| E4 수학적 정답·독립 엔진 | FIFO 열의 LDS 정리, SimPy, 독립 정수계획/열거 | 불가능한 취출, 중복 장착, 최적값 위반, 이벤트 오류 | 현장 정책의 채택률 |
| E5 외적 타당성 | 실제 호출→품목→차량→버퍼→장착→OEM 조치가 조인된 로그 | 현실의 잠금/분리 정책과 빈도 검증 | 이번 공개 조사에서는 해당 자료 not found |

근거: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2024.02.024 ; https://doi.org/10.1007/s10479-022-04860-8 ; https://data.mendeley.com/datasets/zkn62szg9k/1 ; https://data.mendeley.com/datasets/tjfdttxvd5/1 ; https://doi.org/10.1016/j.cie.2022.108857 ; https://doi.org/10.1007/s10878-026-01419-2 ; https://simpy.readthedocs.io/en/4.1.1/ . 등급 이름과 판정 범위는 본 보고서의 제안이지 산업 표준 등급은 아니다.

조사 범위 및 한계: 출판사 및 저자 저장소의 웹 설명·파일 목록·논문 본문 또는 공개 발췌를 조사했다. 바이너리 ZIP/XLSB를 실제로 모두 내려받아 해시 계산, 압축 해제, 코드 빌드, 원 결과 재실행을 한 것은 아니다. 데이터 등록 페이지에 다운로드가 표시되는 것과 실제 아카이브를 검증하는 것은 다르다. 원본 아카이브 내부·바이트 수·데이터 개별 이용권을 확인하지 못한 경우 not found로 표시한다. 일부 직접 열기에서 cache miss 또는 403이 발생했다. ROADEF 2008 공개 PDF의 본문은 읽었으나 페이지 이미지 호출은 실패했다. 실제 대상 OEM 사내 로그·계약에는 접근하지 않았다.

## 1. (a) 검증 대상과 관측 가능성: 무엇이 공개 데이터의 정답인가?

### 1.1 운영 가설은 서로 다른 세 가지 모형이다

기존 보고서에서 권고한 차량 AND 조건과 공급의 독립성을 바로 현장 정답이라고 전제하지 않는다. 아래 세 정책을 동일 입력으로 비교하는 것이 검증 과제다.

| 정책 ID | 잠금 대상 | 실제 제약 | 공개 자료에서 직접 정답 제공 여부 |
|---|---|---|---|
| L-all | 한 차량에 필요한 모든 공급사의 해당 품목 출하를 함께 보류 | 호출·출하 권한, 여러 공급사 통신, 자원 점유 | not found |
| L-part | 결품인 품목만 복구; 정상 준비된 품목은 별도 운송 가능 | 개별 부품 예약과 수량 보존, 랙 접근성 | 표준 메시지 표현은 확인 가능; 실제 정책 정답 not found |
| R-approved | L-part에 OEM 승인된 차량 보류/재삽입 및 물리적 순서 복구 추가 | 후보 차량의 모든 필수품 준비, 버퍼 접근성, 승인과 시간 비용 | 별도 서열 및 버퍼 시험 가능; 실제 OEM 조치 빈도 not found |

이 세 팔은 연구자 정의다. 시작점 SEEBURGER의 4916 설명(https://www.seeburger.com/resources/good-to-know/edi-vda-4916-message), VDA 4986 v3.0 발행 페이지(https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03), UN DELJIT D.13A(https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm)는 호출의 의미와 구조의 근거이지 L-all/L-part 채택률의 근거가 아니다.

### 1.2 정보 집합과 판정 기준

제안: $v$는 고정 생산 주문 식별자, $p$는 부품 변형, $s$는 공정, $t$는 30초 tick, $r_{vps}$는 필요 수량[개], $a_{vps}(t)$는 현재 물리적으로 도달 가능하고 품질 승인된 예약/호환 부품 수량[개]. $F_t$는 t까지 기록·수신된 정보. $E_t$는 해당 시각 실제 취출 가능한 차량 집합, $A_t$는 유효한 승인 집합이다.

$$
G_{vs}(t)=\prod_{p:r_{vps}>0}\mathbf 1[a_{vps}(t)\ge r_{vps}],\quad
v\text{ 투입 가능}\Rightarrow v\in E_t,\ G_{vs}(t)=1,\ \text{순서 변경 시 승인}\in A_t.
$$

정책은 $F_t$만 사용하고 채점기는 실행 뒤 실제 도착과 완료를 사용한다. 원래 순번 $o_v$와 승인된 변경 순번 $u_v(t)$, 실제 순번 $z_v$는 별도 필드다. 계획 정보가 아닌 최종 입력을 먼저 본 오프라인 solver는 oracle(상한/하한)으로만 보고한다. 온라인 결정을 다루는 공개 근거: Lübben, Pries, Sikora (2023), Computers & Industrial Engineering 175, 108857, https://doi.org/10.1016/j.cie.2022.108857 ; Hamburg 프로젝트 https://www.bwl.uni-hamburg.de/en/or/forschung/online-sequencing.html . 수식은 TAKT용 제안이다.

### 1.3 기존 엔진의 검증 공백

프로젝트 제공 브리프(00-PROJECT-BRIEF.md, 2026-11-28; 내부 제공, 외부 공개 URL 없음)에는 공장-품목 단위 합산 재고와 입고 이후 로트 식별 소실이 명시되어 있다. 따라서 공개 CSP의 옵션 비율 점수가 맞더라도 현재 모델의 부품-차량 할당이 맞다는 뜻이 아니다. 품목이 맞아도 예약된 다른 차량의 물품을 사용하는 오류, 동일 물품을 두 차량이 예약하는 오류를 CSP benchmark만으로 검출할 수 없다.

권고: 기존 일반품 회귀 입력을 보존하면서 차량별 예약/부품 위치/품질 승인/호출 버전 계층을 추가하고, 실제 공장 정책을 선택하는 레버와 이 계층의 기술적 정확성을 분리 검증한다.

## 2. (d) 신규 우선 조사 자원: 데이터와 재현 패키지

### 2.1 D01 — 실제 자동차 다단계 생산망 BOM/재고/수요 (최우선)

- 데이터: André Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data v1, DOI 10.17632/pr3sdy5vp3.1. 다운로드 등록: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; 영구 DOI: https://doi.org/10.17632/pr3sdy5vp3.1 .
- 논문: Mathias Quetschlich, André Moetz, Boris Otto (2021), “Optimisation model for multi-item multi-echelon supply chains with nested multi-level products,” European Journal of Operational Research 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005 ; https://www.sciencedirect.com/science/article/pii/S0377221720306950 .
- 입수: 등록 페이지 Download All 또는 2020_dataset_OfAutomotiveProductionNetwork.xlsb. 검색 인덱스의 파일 목록에 1.01 MB로 표시; 원본 아카이브 내부 미검증. 라이선스 CC BY 4.0(등록 페이지). 원 저자·DOI·변환 명시: https://creativecommons.org/licenses/by/4.0/ .
- 규모: OEM 1곳, 1차 공급사 4곳, 2차 공급사 2곳을 포함하는 네트워크. 자료 설명에는 12 노드, 11 연결, 제품 구조 28,049개, 14일 자동차별 고객 수요, 초기·최대 재고, 연결별 기간 용량과 초기 흐름, BOM이 기재된다. 기업 수와 생산/물류 노드 수는 같은 지표가 아니다.
- 검증 가능: 공장간 BOM 전개, 다단계 부품 부족 전파, 생산과 운송의 연결, 초기 재고 및 용량 제약, 네트워크 단위 재고 보존, 기간별 수요를 이용한 8.6일 실험 입력 변환.
- 검증 불가: 데이터 설명에서 JIS 호출 발행/수신, 차량별 예약 부품의 실제 위치, 차량 순번 변경 승인, 실물 버퍼 취출 기록, 트럭 운전자별 운행/휴식 시계, 차량-부품 결품 조인 로그는 확인하지 못했다. 프로젝트의 라인 정지 단가나 30초 도착 과정도 제공한다고 볼 수 없다.
- 알려진 결함: 파일 내용·단위·결측·중복·원본 정답 검증은 아직 미수행; 공개 결함 보고 not found. 전술 계획의 집계 데이터를 30초 이벤트로 바꾸는 과정은 합성 가정이다. 14일의 모든 수요를 8.6일로 균등 압축하지 않는다. 실제 기간 키에 따라 자르고 이전 구간 초기 상태와 이후 미완료분을 명시한다.

독립 시험: 각 노드 i 및 품목 p의 원장에 대해

$$
I_{ip}(t+1)=I_{ip}(t)+A_{ip}(t)+P_{ip}(t)-S_{ip}(t)-C_{ip}(t),
$$

여기서 $A$ 입고, $P$ 생산, $S$ 출고, $C$ 생산 소비, 모두 해당 틱의 수량[개]. 수송 중 재고를 별도 계정으로 두고 네트워크 보존을 검사한다. BOM 계수 $b_{pq}$[부품 p 개/제품 q 개]로 $C_{ip}(t)=\sum_q b_{pq}x_{iq}(t)$, $x$는 해당 틱 시작에 소비되는 생산 수량이다. 원 데이터의 공정 시점 정의와 다를 수 있으므로 이는 변환 시험용 식이다. 수량 단위가 서로 다른 행은 원 단위와 변환계수를 저장한다. 합산 BOM 테스트 통과는 JIS 예약 테스트 통과가 아니다.

### 2.2 D02 — Max-CSP: 실제 4개월 165개 교대조 인스턴스와 코드

- 논문: Lara Pontes, Carlos Neves, Anand Subramanian, Maria Battarra (2024), “The maximum length car sequencing problem,” European Journal of Operational Research 316(2), 707–717. https://doi.org/10.1016/j.ejor.2024.02.024 ; https://www.sciencedirect.com/science/article/pii/S0377221724001322 .
- 저자 저장소: https://github.com/laradicp/max-csp ; 인스턴스 https://github.com/laradicp/max-csp/tree/main/instances ; 결과 https://github.com/laradicp/max-csp/tree/main/results .
- 접근: 공개 저장소에서 git clone 또는 Download ZIP. 루트에는 instances, monthly-demands, results, src, instance-generator, unscheduled, instance-format.txt, makefile이 표시된다. README의 Linux 실행법은 make all 후 ./max-csp.exe 에 인스턴스 경로와 flags를 주는 방식이다. 데이터 경로 링크는 확인했지만 전체 아카이브 파일별 크기 및 해시 not found.
- 규모: Set 1은 Sun 등의 247개 문헌 인스턴스(신규 독립 자료 247개로 중복 산입 금지). Set 2는 익명 협력 회사의 4개월 교대조별 실제 수요 165개. Set 2 옵션의 $p_j/q_j$ 형태는 $p_j=1$ 또는 $p_j=q_j-1$로 제한된다. 논문은 극단적으로 차량 수 D=1인 교대도 배제하지 않았다.
- 논문 실험 환경: C++·CPLEX 22.1, Ubuntu 16.04, Xeon E5-2650, 128 GB RAM, 인스턴스당 제한 600초. 실제 수요 인스턴스는 1초 미만 최적해를 얻었다고 보고한다. TAKT에서 트럭을 포함한 전체 정책 실행이 1초 미만이라는 의미가 아니다.
- 재사용 권한: 조사에서 확인한 저장소 루트 파일 목록에는 LICENSE가 보이지 않았다. 코드·개별 인스턴스에 대한 명시 라이선스 not found. 논문의 공개 접근/Creative Commons 표시가 저장소 전체의 라이선스를 자동으로 결정하지 않는다. 코드 이식/재배포 전 저자에게 명시 권한을 확인해야 한다. CPLEX도 별도 이용조건에 따른다. 공개 저장소와 오픈소스의 차이: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository .
- 검증 가능: 가능한 최대 생산 순서 길이, 일부 차량이 남는 경우의 후속 교대 이월, 옵션 비율 제약과 생산량의 trade-off, 짧은 교대와 이전 주문의 누적. Set 2는 실제 수요 형태를 사용한 외부 입력 스트레스에 특히 가치 있다.
- 검증 불가: 실제 JIS 부품의 결품 발생 또는 해당 차량 보류 승인 시점은 데이터 설명에서 not found. 미배정 차량은 옵션 제약 때문에 해당 교대에서 제외된 차량이지 실측 부품 결품 차량이 아니다. 익명 회사가 우리의 다섯 공장 중 하나라고 추론할 수 없다.
- 알려진 문제/제한: 논문 §8에서 일부 인스턴스의 수요 규모가 비정상적으로 작고, 구성이 특수하다고 설명한다. 문헌 Set 1에서 특정 조합론적 상한이 총 차량 수라는 자명한 값이 되어 약하다. 휴리스틱 초기화 유무에 따라 품질이 달라진다. 별도 저장소 오류 신고/실행 재현 결과 not found.

제안: Set 1의 개발 인스턴스와 Set 2의 시간 순서 유지 holdout을 분리한다. Set 2의 마지막 달을 입력 선택 단계에서 먼저 봉인하고, 전월에서 남은 주문을 carry-in 처리한다. 데이터 파일에서 월/교대/수요를 추출하는 어댑터가 실제로 존재하는지는 다운로드 후 검증한다. 실제 교대 수요에 임의 부품 결품을 주입하는 경우 생성 로그를 별도 이름으로 분리하여 실제 사건인 것처럼 주장하지 않는다.

### 2.3 D03 — Sun 등의 난이도 다양화 benchmark 247개

- Yuan Sun, Samuel Esler, Dhananjay Thiruvady, Andreas T. Ernst, Xiaodong Li, Kerri Morgan (2024, online 2022), “Instance space analysis for the car sequencing problem,” Annals of Operations Research 341, 41–69. https://doi.org/10.1007/s10479-022-04860-8 ; 본문 https://link.springer.com/article/10.1007/s10479-022-04860-8 .
- 데이터 및 소스: https://github.com/yuansuny/CSP ; https://github.com/yuansuny/CSP/tree/main/testset . README 검색 결과에 GUROBI_LNS, testset과 ALNS/Gurobi+MIP 구현이 표시된다. 직접 웹 재열기 cache miss가 발생했으므로 논문 §6과 검색 결과로 접근 경로를 확인했다. 저장소 LICENSE, 파일 크기, 커밋 고정값, 전체 결과 파일 not found. 논문은 CC BY 4.0; 코드/데이터는 별도 허가 확인 필요.
- 규모: 총 247개 = 기존 121개(CSPLib 9, Perron & Shaw 82, Gravel et al. 30) + 신규 생성 126개. 신규는 14개 유형별 9개, 차량 100/300/500대 각각 3개. 논문은 14개 특징을 사용하고 6개 알고리즘을 비교한다. 기존 121개와 별도로 CSPLib/Gravel 자원을 독립 표본처럼 합산하지 않는다.
- 계산 조건: GCC 5.2.0 C++, Python/scikit-learn, Gurobi 6.5.1, 4 cores/10 GB, 인스턴스당 1시간. 분석에서 옵션 이용률이 높고 차량 클래스당 옵션 수가 많은 일부 사례가 어려웠으며, 하나의 알고리즘이 모든 사례에서 지배하지 못한다.
- 검증 가능: 옵션 제약 구현·해 품질·고난도 스트레스, 제약 밀도 변화에 대한 휴리스틱 취약점. 해와 lower bound가 있다면 각 값의 계산 의미 확인.
- 검증 불가: 교대 시간 순서, 실제 차량 ID, 공급사, 품목 위치, 도착 지연 및 OEM 잠금 정책. 옵션 이용률은 결품 확률이 아니다.
- 알려진 한계: 신규 사례의 클래스 할당은 연구자가 생성한 확률분포이므로 OEM 주문 패턴과 동일하지 않다. 연구의 비교 기준은 최적값을 모르는 경우 best known lower bound이다. 현대 solver와 당시 실행 시간을 직접 순위 비교하지 않는다.

옵션 $j$의 수요 차량 수 $n_j$[대], 전체 차량 $N$[대], 윈도 제약 $(p_j,q_j)$[대/대]에 대해 단순 이용률 특징을 다음처럼 구성할 수 있다.

$$
\rho_j=\frac{n_j/N}{p_j/q_j}, \quad p_j>0.
$$

이는 CSP 난이도 요인의 직관적 정규화(본 보고서의 구현 제안)이며 JIS 부품 안전재고나 실패 확률이 아니다. 논문의 §5–6은 실제 사용 특징과 생성 방식을 확인할 근거다. 논문에 사용된 최소화 gap은

$$
g=\frac{y_b-y_{lb}}{y_b},\quad y_b>0
$$

($y_b$ 해의 목적값, $y_{lb}$ 해당 문제의 best known lower bound)이다. $y_b=0$이면 원 목적이 음이 아닌 경우 완전해 여부를 별도 처리하고, 0으로 나누지 않는다. 이 정의를 TAKT 총비용 상대 차이와 혼합하지 않는다. 출처: https://link.springer.com/article/10.1007/s10479-022-04860-8 .

### 2.4 D04 — Brammer 등의 혼류 조립 수요 교란 세트(CC BY 4.0)

- Janis Brammer, Bernhard Lutz, Dirk Neumann (2020), Mendeley Data v1. https://data.mendeley.com/datasets/zkn62szg9k/1 ; https://doi.org/10.17632/zkn62szg9k.1 .
- 동료평가 논문: Brammer, Lutz, Neumann (2021), “Solving the mixed model sequencing problem with reinforcement learning and metaheuristics,” Computers & Industrial Engineering 162, 107704. https://doi.org/10.1016/j.cie.2021.107704 ; https://ucrisportal.univie.ac.at/en/publications/solving-the-mixed-model-sequencing-problem-with-reinforcement-lea/ .
- 접근: 등록 페이지 Download All. 세 폴더 data, Robustness Check: Short-term disturbances, Robustness Check: Added machines. 라이선스 CC BY 4.0. 폴더별 바이트 수 및 개별 파일 총수 not found(웹 파일 목록 미표시).
- 규모: main 2,160개, Boysen(2011) 데이터 기반 10개 변형으로 처리 시간, cycle time, station length, 수요 계획을 포함한다. 수요는 다항 분포로 생성. short-term disturbance는 한 모델 유형의 수량을 0으로 만들고 나머지 모델 유형들에 제거분을 재분배한다. added machines는 원 사례마다 기계 1–5개를 추가하는 변형. 논문은 60초와 300초 제한 비교를 수행한다.
- 검증 가능: 부품 지연으로 일부 모델의 조립 가능 집합이 감소하는 상황을 가공하여 후속 차량 선택기가 다른 수요 구성·공정 구성에도 견디는지, 작업 과부하 목적과 총비용이 충돌하는지 확인할 수 있다.
- 검증 불가: 원래 데이터의 수요 교란은 물류 실측 지연이 아니다. 유형 전체를 제거하여 다른 유형으로 수요를 옮기는 방식은 특정 차량의 한 부품이 늦는 상황과 다르다. 실제 부품 배송·OEM 승인 로그와 공개 RL 학습 코드/가중치 not found.
- 알려진 한계: 논문은 학습된 수요 분포와 실제 시험 수요의 일치 조건에서 방법이 유리하다고 밝힌다. 동일 원본에서 만들어진 10개 변형을 무작위로 훈련/시험 분리하면 누출 가능성이 있으므로 원본 구조 단위 group split을 권고한다. 원본 데이터 출처가 다른 교란 폴더도 같은 그룹에 배치한다. 공개 오류 신고 not found; 실행 미검증.

실험에서 수요 제거 사례를 차량 물리적 제거 사건으로 바로 번역하지 않는다. 제거분을 동일 차량 ID로 다시 삽입하는 시험은 새로 명시한 합성 JIS 실험이고 원 논문의 재현은 아니다.

### 2.5 D05 — 조립 라인 피딩/키팅/서열/슈퍼마켓 데이터 36개(CC BY 4.0)

- Ebenezer Olatunde Adenipekun, Veronique Limère, Nico André Schmid (2026), Mendeley Data v1. https://doi.org/10.17632/tjfdttxvd5.1 ; https://data.mendeley.com/datasets/tjfdttxvd5/1 . 대학 등록 https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY .
- 논문: Adenipekun, Limère, Schmid (2026), “Jointly optimising assembly line feeding and supermarket layouts,” International Journal of Production Research 64(21), 9539–9561. https://doi.org/10.1080/00207543.2026.2677823 ; https://www.tandfonline.com/doi/abs/10.1080/00207543.2026.2677823 .
- 접근 및 권리: 데이터 v1 페이지에서 다운로드, 대학 등록에 CC BY 4.0 및 CSV 형식 명시. Mendeley 페이지 직접 open은 cache miss였으므로 대학 등록과 출판사의 data availability로 교차 확인했다. 개별 파일 다운로드 및 크기 not found.
- 규모: 문헌 기반 합성 36 인스턴스, 7 스테이션, 49–74 품목, 19–35 품목군. 보충 빈도, 처리 요구, 거리, 준비/보충/운송/사용 관련 비용 입력. line stocking, boxed supply, sequencing, kitting 비교용.
- 출력: 대학 등록 설명에 Input, Output-Gurobi, Output-VISBC, Output-Heuristic, Output-Case1~5가 기재됨. 따라서 휴리스틱과 수리모형 결과의 검산 후보로 쓰기 좋다. 다만 해당 파일의 실제 출력 수치와 코드/solver 프로젝트 파일 공개는 not found.
- 검증 가능: 품목별로 서열 공급과 키팅을 구별하는 자원 및 원가 모듈, 준비·운반·사용 비용 항목 분리, 슈퍼마켓/작업셀 용량, 동일 비용 정의 아래 입력-출력 비교.
- 검증 불가: 공급사간 트럭 운전시간·라인 정지 실측·차량별 JIS 순번 승인·차체 버퍼 수. 합성 자료이며 기재된 비용을 프로젝트의 비용 통화 및 30초 단가로 바로 사용할 수 없다.
- 알려진 결함: 등록된 공식 결함 not found. 결과 파일은 해당 모형 목적함수와 조건에 종속된다. TAKT의 비용 원장으로 무리하게 환산하면 검증이 아니라 모형 변경이다.

왜 이 데이터가 핵심인가? 다른 car sequencing 데이터는 차량/옵션에 집중하는 반면, 이 자료는 품목 단위 피딩 방법과 비용 비교 입력을 제공한다. JIS 재정렬 자체를 풀지는 못하지만, 품목별 분리 처리가 무비용이라고 가정하는 오류를 발견할 수 있는 독립 모듈 시험 후보라는 뜻이다.

## 3. (b)(c)(d) 기존 조사에 나온 benchmark의 재사용 감사

단순 출처 목록을 늘리지 않고 기존 자료에서 실제 입력/출력/수정 이력을 추가로 확인한다.

### 3.1 D06 — ROADEF 2005 Renault 경쟁 자료: 과거 실제 생산 순서 입력과 checker

- 발행자: ROADEF/Renault 2005. 공식 https://roadef.org/challenge/2005/en/sujet.php .
- 정리 논문: Christine Solnon, Van Dat Cung, Alain Nguyen, Christian Artigues (2008), “The car sequencing problem: Overview of state-of-the-art methods and industrial case-study of the ROADEF’2005 challenge problem,” EJOR 191(3), 912–927. https://doi.org/10.1016/j.ejor.2007.04.033 ; 주최자 공개 전문 https://roadef.org/challenge/2005/files/review.pdf (특히 §6.1, Table 1).
- 입수: 공식 페이지에서 문제 정의 문서, 3개의 예시 ZIP, A/B/X ZIP 또는 tar.gz, checkers.zip/tar.gz, Linux/Windows checker를 제공한다. 아카이브별 바이트 수, 해시, checker 소스의 별도 오픈소스 라이선스 not found.
- 이용조건: Renault가 해당 challenge 및 연구 목적을 명시한 자료다. 상업적 게임 데이터 재배포를 허용하는 일반 라이선스 not found. 연구 입력으로 제한하고 게임 배포 자원에 그대로 넣지 않는다.
- 규모: 논문 §6.1: A 16개(6개 공장 데이터), B 45개(10개 공장 데이터), X 19개(최종 평가, 유럽과 Mercosur Renault/Dacia 19개 조립 라인의 일별 사례). 합계 80개. B는 3개 목적 우선순위로 풀도록 구성. 일부 옵션 비율은 새 구성 시험을 위해 강화되었고 일부 목적 우선순위도 변경되었다. X Table 1에는 차량 65대인 028_2와 1,319대인 024가 있다.
- 알려진 수정: 주최자 페이지에서 문제 정의 2003-10-12 수정, B 및 신규 checker 2004-07-15, X 2005-03-16 갱신을 명시한다. 신규 checker의 계수 1,000,000 / 1,000 / 1. 이전 checker/이전 파일을 섞으면 목표값 비교가 잘못될 수 있다. 이는 확인된 버전 변경이지 최신 checker가 무결함이라는 보증은 아니다.
- 검증 가능: 산업형 옵션 비율, 도장 배치 길이, 전일 마지막 차량들과 연결되는 윈도 계산, 복수 목적 우선순위, 외부 checker와 TAKT의 순서 점수 비교.
- 검증 불가: 품목별 납품, 차량별 입고 지연, 재순서화 버퍼의 물리적 서비스 시간, 실제 JIS 예외 조치. 2005년도 산업 자료는 현재 BMW/Hyundai 등의 SOP가 아니다. 공개된 X도 현재는 누구나 알 수 있으므로 역사적 holdout이지 자동으로 새로운 비공개 테스트가 되는 것은 아니다.

원 논문의 목적함수:

$$
C(\sigma)=w_{CC}N_{CC}(\sigma)+w_{PRC}N_{PRC}(\sigma)+w_{NPRC}N_{NPRC}(\sigma).
$$

$\sigma$는 자동차 순열, $N_{CC}$는 색 변경 횟수, $N_{PRC}$와 $N_{NPRC}$는 각각 우선 및 비우선 비율 제약 위반 횟수, 가중치는 $\{1,10^3,10^6\}$의 순열이고 $w_{PRC}>w_{NPRC}$다. 마지막 전일 차량 색 및 앞선 $k=\max_j(q_j)-1$ 차량 정보가 위반 계산에 들어가며 최대 도장 배치 길이 조건은 따로 만족해야 한다. 출처: Solnon 등 §5–6 https://roadef.org/challenge/2005/files/review.pdf . 이 점수는 비용 통화가 아니라 챌린지 목적이다.

경계 검증 제안: 전일 마지막 옵션 차량을 지운 어댑터가 0 위반으로 판정하지만 외부 checker가 1 이상을 판정하면 실패. 동일 입력을 일반 CSPLib로 변환할 때 색·우선순위·전일 상태를 떨어뜨린다면 원 문제와 동일한 해라고 주장할 수 없다.

### 3.2 D07 — CSPLib prob001: 데이터가 완전하다는 가정 자체가 위험

- 공개 페이지 https://www.csplib.org/Problems/prob001/data/ ; 정의 https://www.csplib.org/Problems/prob001/ ; 모델 https://www.csplib.org/Problems/prob001/models/ ; 저장소 https://github.com/csplib/csplib .
- 발행자/학술 배경: Ian P. Gent와 Toby Walsh의 CSPLib; Jean-Charles Régin과 Jean-François Puget (1997), “A Filtering Algorithm for Global Sequencing Constraints,” CP’97, LNCS 1330, 32–46. 해당 문헌 인용 및 MiniZinc 모델: https://github.com/MiniZinc/minizinc-benchmarks/blob/master/carseq/carseq.mzn .
- 입수: data.txt, CarSequencing-essence.zip, ProblemDataSet200to400.zip; 마지막은 Caroline Gagne의 30개 난도 높은 문제. data.txt의 best known results 링크 제공. 사이트 CC BY 4.0 표시. 외부 도구 라이선스는 별도. 개별 압축 파일 크기·전체 인스턴스 총수 not found(서로 중복될 수 있음).
- **확인한 결함 신고**: CSPLib 저장소 issue #220(2022-12-08), https://github.com/csplib/csplib/issues/220 . 신고자가 일부 data.txt 사례의 capacity와 block 변수 누락을 지적했다. Régin/Puget 유래 사례에 대한 후보 비율은 제시했으나 다른 사례의 출처를 알 수 없다고 밝혔다. 열람 당시 issue open. 신고 내용은 유지보수자의 독립 검증이나 모든 누락이 동일한 값이라는 의미가 아니다.
- 추가 알려진 도구 결함: CPMpy changelog의 v0.9.24 항목에 car sequencing indexing 수정(#565)이 기록된다. https://github.com/CPMpy/cpmpy/blob/master/changelog.md . 이슈/패치 본문 재열기 실패, 따라서 영향 버전 전체·정확한 오류 조건·해결 범위 not found.
- 저장소 웹사이트 빌드 README는 Python 3.9 이상에서 CSPLib 자체 사이트 빌드가 동작하지 않는다고 적고 Docker 빌드를 안내한다(https://github.com/csplib/csplib). 인스턴스 텍스트 파싱 자체의 Python 호환 문제와 혼동하지 않는다.
- 검증 가능: 순서 옵션 윈도 체크, 배열 인덱스와 클래스 수량, 일부 참조 결과 비교. 검증 불가: 옵션=실물 부품이라는 해석, 차량-부품 추적, 교란/버퍼/운송.

제안한 import gate:

1. 옵션 수와 capacity, block 배열 길이가 정확히 일치하는지.
2. 모든 $q_j\ge1$, $0\le p_j\le q_j$, 클래스 수요 합계=차량 수, 옵션 플래그는 0 또는 1인지.
3. 누락이 있으면 원본 instance ID를 quarantine, 원문 출처로 확인한 뒤 파생본으로만 복구. 누락을 0 또는 과거 사례의 값으로 조용히 채우지 않음.
4. 기존 사이트에 있는 결과가 최적성 증명인지 best known인지 구분하고, 최적값이라고 표시할 때만 등식 검사.
5. 동일 입력에서 서로 다른 구현으로 위반 수를 재계산.

검증 수식(일반적 정적 CSP 정의): $x_{iv}$는 슬롯 i에 차량 v를 배치하면 1, $r_{vj}$는 차량 v의 옵션 j 요구 여부, $a_{ij}=\sum_v x_{iv}r_{vj}$, $N$은 슬롯 수.

$$
\sum_v x_{iv}=1,\quad\sum_i x_{iv}=1,\quad
\sum_{i=k}^{k+q_j-1}a_{ij}\le p_j,\quad 1\le k\le N-q_j+1.
$$

완화 모형의 위반 창 수 $W=\sum_{j,k}\mathbf 1[\sum_{i=k}^{k+q_j-1}a_{ij}>p_j]$와 초과량 $V=\sum_{j,k}[\sum_{i=k}^{k+q_j-1}a_{ij}-p_j]^+$는 다르다. 어떤 목적을 쓰는지 명시하고 기존 benchmark의 정확한 정의대로 채점한다. 출처: https://www.csplib.org/Problems/prob001/ ; Sun 등 §3 https://doi.org/10.1007/s10479-022-04860-8 ; ROADEF 별도 채점 https://roadef.org/challenge/2005/files/review.pdf .

### 3.3 D08 — 직접 온라인 재순서화에 가까운 저자 자료

| 자원 | 접근·규모 | 권리/결함/한계 |
|---|---|---|
| Lübben, Pries, Sikora (2023), C&IE 175, 108857 | 1,050 생성 인스턴스; 저자 목록 https://sikora.one/publications/ 에 Dataset 링크; https://sikora.one/SI_L%C3%BCbben_2023_Online%20resequencing%20of%20buffers%20for%20automotive%20assembly%20lines.zip ; 논문 https://doi.org/10.1016/j.cie.2022.108857 | 공개 링크 확인. 기존 보고서에서는 다운로드 실패; 이번에도 아카이브 전체 실행 검증 없음. 라이선스/파일 크기/완전한 소스·고정 난수표 not found. 온라인 lookahead/우선순위 및 물리·가상 복구 비교의 유력한 자원. 실제 품목 결품과 승인 로그 아님. |
| Hamburg 온라인 버퍼 연구 | 대학 프로젝트 https://www.bwl.uni-hamburg.de/en/or/forschung/online-sequencing.html 에 Scholl 기반 45개 사례와 결과 링크, processing time, due date, worker position, utility work, idle time을 활용하는 휴리스틱/탐색 설명 | 원본 파일 크기와 명시 이용허가 not found. 1,050개와 다른 연구 묶음이며 중복 관계 not found. 실제 미래 도착을 사용하지 않는 온라인 시험 후보. |
| Sikora, Tiacci (2025, online 2024), IJPR, “Incorporating car-sequencing rules in the planning of mixed-model assembly lines” | 논문 https://doi.org/10.1080/00207543.2024.2396021 ; 저자 https://sikora.one/publications/ 에 Dataset 링크. 45개 benchmark, 바탕이 된 5개 작업 선행관계 사례의 작업 수 25–297개; 두 알고리즘 각 20회 시행 | 실제 아카이브 및 라이선스 not found. 조립라인 설계/옵션 제약 비교이지 긴급 보충/차량 호출 운영 데이터 아님. 결함 신고 not found. |

접근성 등급: 현재 URL과 논문/등록 설명을 확인한 상태이지 아카이브 해시를 검증한 상태가 아니다. 우선 실제 다운로드가 가능한 연구 환경에서 파일별 목록·README·LICENSE·generator·정답 표·난수 시드·입력 형식을 검사한다. 저자 링크를 논문 코드의 라이선스로 오해하지 않는다.

## 4. (b) 재순서화의 독립 정답과 오픈소스 검증 도구

### 4.1 T01 — FIFO 열의 수학적 불가능 정리: 2026년 추가 문헌

Andreas Karrenbauer, Kurt Mehlhorn, Pranabendu Misra, Paolo Luigi Rinaldi, Anna Twelsiek, Alireza Haqi, Siavash Rahimi Shateranloo (2026), “Improving order with queues,” Journal of Combinatorial Optimization 51, article 39. https://doi.org/10.1007/s10878-026-01419-2 ; https://link.springer.com/article/10.1007/s10878-026-01419-2 .

입력은 서로 다른 순번의 유한 순열 $\pi=(\pi_1,\ldots,\pi_N)$, 병렬 FIFO 열 수 $k$. $L(\pi)$는 가장 긴 엄격 감소 부분수열(longest decreasing subsequence, LDS)의 길이다.

$$
L(\pi)=\max\{m:\exists i_1<\cdots<i_m,\ \pi_{i_1}>\cdots>\pi_{i_m}\}.
$$

모든 입력을 먼저 병렬 FIFO 열에 넣고 각 열의 맨 앞에서만 꺼내며 다른 열 사이 이동/추월이 없는 정렬 모형에서는 완전한 정렬의 최소 열 수가 $L(\pi)$이다. 논문 정리 1은 제한된 열 수에서 refined patience sorting으로 출력 LDS를 최대 $\max(L-k+1,1)$로 줄이는 보장을 제시하고, 정리 2는 worst-case 한계가 타이트함을 보인다. 이 정리의 적용 조건은 물리적으로 유한한 열 길이, 연속 도착·반출, OEM 승인, 장착 가능 시점까지 고려한 실제 공정과 동일하지 않다. 논문 자체도 제한된 queue 용량을 후속 문제로 명시한다.

- 입수: 위 논문 공개 전문 및 알고리즘 설명. 논문 open access. 새로운 데이터가 생성/분석되지 않아 공유할 데이터가 없다고 명시한다. 별도 코드·인스턴스 archive 및 소프트웨어 라이선스 not found.
- 규모: 고정 데이터 파일이 아닌 임의 N, k에 대한 정리. 논문은 시간복잡도 $O(N\log k)$인 알고리즘을 제시한다.
- 검증 가능: 재순서화 큐를 random access 배열처럼 잘못 구현했는지, 순열 정렬 가능성 판정을 위반했는지. 검증 불가: 적정 차체·부품 버퍼 수, 실제 결품률·지연분포·정지 비용.
- 알려진 한계: 열 용량의 제한을 따로 연구해야 한다. 우리 유한 버퍼에는 필요조건/특수 시험으로만 적용한다. 정리의 입력을 몰래 완전 관측한 결과를 온라인 정책의 성과로 쓰지 않는다.

**재현 시험 제안 Q-FIFO:** 입력 순번 [4,3,2,1] 전부를 취출 전 미리 열에 적재, 열 길이 4 이상, 우회/열 이동 금지. LDS=4. k=3에서 정렬 [1,2,3,4]는 불가능; k=4에서는 가능. 두 경우의 최소 역전 수를 소형 완전열거로 대조한다. 입력 [2,1,4,3]은 LDS=2이므로 k=1 실패, k=2 가능. 이를 실제 부품 랙의 물리 접근 모델을 테스트하는 순수 수학 시험으로 사용한다. 열 길이가 1이면 입력 전체 적재 조건이 불가능할 수 있으므로 동일 정리의 충분조건이라고 판정하지 않는다.

### 4.2 T02 — pydifact: 독립 EDIFACT 파싱 도구

- 프로젝트: Christian González 등, pydifact. https://github.com/nerdocs/pydifact ; https://pypi.org/project/pydifact/ .
- 입수: pip install pydifact==0.2.3 (이 보고서의 고정 시험 버전) 또는 저장소 clone. PyPI 2026-04-10 배포 0.2.3: 소스 43.3 kB, wheel 42.5 kB. MIT, Python >=3.10, Alpha 표시. 소스 SHA256 fb68b9aa4c95f3ee360849d762ae662f3355b88a7781229d875976d1509bcda3, wheel SHA256 6a4f00dbeba9906808ee29fe54473cc2acc891ecab18d7e3abfbbe7c8f6231fc (PyPI 게시값; 이번 다운로드 후 계산한 값은 아님).
- 검증 가능: EDIFACT interchange에서 메시지/세그먼트/요소 분리, 구분자 변경, 이스케이프, 부정합 입력에 대한 파서 거동, TAKT 어댑터의 토큰화 결과와 독립 비교.
- 검증 불가: VDA 4986 v3.0 전체 메시지 구현 지침, OEM 파트너별 세그먼트 의미, 4916 flatfile, 실제 JIS 상태 전이·권한·납기. 파싱 성공은 거래 유효성이나 차량 전체 잠금에 대한 증거가 아니다.
- 알려진 제한: UNG/UNE 기능 그룹 미지원이라고 README/PyPI 명시. API 안정화 전이고 공개 버전과 git 문서가 다를 수 있으며 일부 비표준 구문을 경고로 허용할 수 있다. 해당 릴리스의 JIS 실제 샘플 통합 시험 및 처리량 not found.

VDA 원문 발행 페이지가 표시하는 ZIP 크기는 2.08 MB. https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 . 원문 ZIP 내부 파일·예시·라이선스 직접 검증 not found. Magna의 공개 구현 가이드(https://supplyweb.magna.com/guidelines/files/04_vda/V1.2%20MSF%20-%20VDA4986%20Guideline.pdf)와 UN DELJIT(https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm)는 기존 보고서에 있는 참조 문서다. 이번 보고서에서는 파서 fixture의 의미 매핑 확인에만 사용하며 원문 예제 전체를 저장소에 재배포하지 않는다.

권고: 테스트용 문장은 합성하고 expected canonical event를 독립 작성한다. 동일 호출의 retransmission, 취소와 대체 순서, 여러 LIN과 같은 SEQ, 제조 참조가 같은 다른 품목, 부품 수량 차이, 구분자·이스케이프, 알 수 없는 코드, 불완전 세그먼트의 reject/quarantine을 검사한다. 구문 비교와 업무상 멱등성 비교를 각각 수행하고, VDA 4986 적합성 인증이라고 부르지 않는다.

### 4.3 T03 — SimPy: TypeScript TAKT와 독립된 유한 자원 이벤트 검산기

- Ontje Lünsdorf, Stefan Scherfke 등, SimPy 4.1.1. https://simpy.readthedocs.io/en/4.1.1/ ; https://pypi.org/project/simpy/4.1.1/ ; MIT https://simpy.readthedocs.io/en/latest/about/license.html .
- 입수: pip install simpy==4.1.1. Python >=3.8. PyPI 배포 파일별 크기 이번 조사에서 not found. 기존 프로젝트와 다른 언어/실행 환경에서 작은 참조 엔진만 작성할 때 적합하다. 공장별 데이터는 없음.
- 문서: https://simpy.readthedocs.io/en/latest/api_reference/simpy.resources.html . Store FIFO, FilterStore 조건부 객체 취출, Resource 자원 용량, Container 균질 물량을 각각 제공한다.
- 검증 가능: FIFO 큐/차량별 물품 객체/재정렬 작업자·도크 점유/대기/자원 해제/중복 이벤트에 대한 독립 작은 모형, 동일 합성 도착표로 이벤트 단위 비교.
- 검증 불가: JIS 전용 모델이나 OEM별 SOP가 자동 구현되지 않는다. FilterStore는 요청 순서보다 다른 객체가 먼저 취출될 수 있는 의미가 있으므로 mix-bank의 개별 열 head를 별도 제약으로 구현해야 한다. Store 기본 용량은 무제한인 경우가 있으므로 모든 물리 버퍼에 명시 유한 capacity를 둔다.
- 알려진 제한: 범용 DES 도구이며 동시간 이벤트의 처리 순서·종료 시각 경계가 TAKT와 자동으로 같지 않다. 정렬/장부에 대한 프로젝트별 공개 재현 결과 not found.

제안: SimPy의 Environment clock을 초 또는 tick으로 통일하고, 동일 timestamp에서 완료→입고/품질→승인/버퍼 상태→새 시작의 명시 규칙을 준다. H 시점 완료를 포함하는지 양 엔진에 동일하게 구현한다. 예: 끝 시점 이벤트 포함 테스트를 별도 loop로 처리하고 H에 새 작업 시작 금지. FilterStore를 차량/부품 전역 배열로 쓰는 경우 잘못된 FIFO 취출이 가능한지를 T01 정리로 검증한다.

### 4.4 T04 — 독립 정수계획/열거 solver의 지위

Google OR-Tools CP-SAT은 기존 보고서가 언급한 자원이다. https://developers.google.com/optimization/cp/cp_solver/ . 추가 권고는 대규모 정책으로 바로 통합하지 않고, 소형 인스턴스의 독립 oracle만 작성하는 것이다. 정수 변수의 시간/수량 사용, feasible/optimal/unknown을 구분. 코드 라이선스 Apache-2.0은 저장소 https://github.com/google/or-tools 에서 도입 시 고정 버전의 LICENSE를 대조한다. 본 조사에서 최신 패키지 크기·고정 버전·코드 빌드 여부 not found. CP-SAT만으로 JIS 적격성을 입증할 수 없다.

최소 oracle은 별도 외부 solver 의존성 없이도 전수 열거할 수 있다. Max-CSP의 아이디어를 차용한 다음 식은 **TAKT용 확장 제안**이다.

$$
\max \sum_v y_v,\qquad \sum_i x_{iv}=y_v,\quad \sum_v x_{iv}\le1.
$$

$y_v\in\{0,1\}$는 차량이 평가 구간 안에 정상 완료되는지, $x_{iv}$는 실제 시간 슬롯 i에 v를 투입하는지. $t_i$는 슬롯 시작[틱], $a_{vp}$는 독립 도착표의 최종 사용 가능 시각[틱], $h_v$는 조립 소요[틱], $H$는 평가 종료.

$$
x_{iv}=1\Rightarrow t_i\ge\max_p a_{vp},\quad t_i+h_v\le H.
$$

이 단순식은 서로 경쟁하지 않는 예약품, 미리 고정된 소요, 출입고 제약을 별도로 충족하는 후보에만 적용한다. 일반 공유 재고와 버퍼는 시간별 상태 및 수량 제약이 필요하다. 옵션 제약과 순서 승인, 차량 물리 접근성까지 모두 검산하는 것은 확장 oracle이다. 원 Max-CSP는 옵션 제약 위반 없이 배치하는 최대 길이를 구하지 물류 실물 도착을 모델링하지 않는다. 출처: https://doi.org/10.1016/j.ejor.2024.02.024 .

## 5. (c) 실제 현장과 가까운 논문 중 재사용할 수 없는 자료도 기록

데이터 공개 여부를 부정확하게 낙관하면 실험 독립성이 사라진다. 아래 연구는 운영 현실에 가까운 문헌이지만 공개 원시 데이터로 채택할 수 있는지는 별개다.

| 연구 | 실제 자료·방법 | 공개/접근 권리 및 규모, 한계 |
|---|---|---|
| Karrenbauer, Kuhn, Mehlhorn, Rinaldi (2025), “Optimizing Car Resequencing on Mixed-Model Assembly Lines: Algorithm Development and Deployment,” arXiv:2507.17422 | Ford Saarlouis 4주간 생산 이벤트로 배치 크기 약 30% 증가, 색 변경 23% 감소, 특정 일자 생산차의 분산 범위 10% 감소를 보고 | https://arxiv.org/abs/2507.17422 §8에서 저자에게 데이터 공유 허가가 없다고 명시. 제약 위반 영향은 해당 데이터에 접근할 수 없어 평가하지 못했다고 §5 결론에서 밝힘. 원시 로그·재현 코드·파일 크기 not found. 수치는 도장/서열 운영 결과이지 JIS 결품/정지/OTIF 개선율이 아니다. 현재 확인한 서지는 preprint. |
| Huang, Fu, Sheng, Lu, Yu, Yin (2025, online 2024), IJPR 63(7), 2363–2384, “Deep reinforcement learning for solving car resequencing with selectivity banks in automotive assembly shops” | 입고를 휴리스틱, 차량 반출을 PPO로 결정, 순서 위반 감소와 동적 사건 비교 | https://doi.org/10.1080/00207543.2024.2403112 ; 발행사 data availability에 저자 요청 시 데이터 제공이라고 명시. 공개 다운로드·라이선스·파일 크기·가중치 not found. 직접 실행 재현 불가. |
| Stauder, Kühl (2022, online 2021), Flexible Services and Manufacturing Journal 34, 709–747 | 익명 OEM, 2018-01~2020-03, 20만 대 이상, 일 565–612대; 차량 고유 ID, 사양, 지연/순서 위치 정보 | https://link.springer.com/article/10.1007/s10696-021-09430-x ; 논문에 데이터 설명은 있으나 이번 조사에서 차량별 원시 파일 공개 다운로드·라이선스·크기 not found. 차량-부품별 JIS 호출 조인 여부도 not found. |
| Hottenrott, Waidner, Grunow (2021), EJOR 291(3), 983–994 | 실패 차량을 고려하는 robust car sequencing, 익명 산업 입력 | https://doi.org/10.1016/j.ejor.2020.10.004 ; https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/ . 원시 실패/부품 로그와 공개 이용허가·크기 not found. 기존 보고서의 결과 수치를 재사용 데이터로 격상하지 않음. |

직접적인 공장별 자료 공백:

| 대상 공장 | 공개된 차량별 JIS 호출-실물-조치 join 자료 | 결품 시 전체/부분 보류의 실측 비율·버퍼 서비스시간·단가 |
|---|---|---|
| BMW Leipzig/Regensburg | not found | not found |
| Škoda Mladá Boleslav | not found | not found |
| Toyota Mikawa 지역 | not found | not found |
| Hyundai Asan | not found | not found |
| BMW Spartanburg | not found | not found |

기존 일반 보고서의 OEM 공식 물류 설명은 해당 시스템의 존재 증거이지 데이터 파일의 공개 증거가 아니다. 검색어: "automotive JIS call-off dataset", "just in sequence parts shortages", "car resequencing selectivity banks dataset", "automotive mixed model assembly benchmark", "vehicle sequence deviations", "VDA 4986 DELJIT sample code", 저자/DOI/기관 저장소 및 GitHub. 검색 결과에서 발견하지 못한 것이 전 세계 어디에도 존재하지 않는다는 증명은 아니다.

## 6. (c) 숫자를 옮기는 조건과 지표 호환성

| 자원 | 확인된 규모/범위 | 어떤 비교에만 옮길 것 | 출처 |
|---|---|---|---|
| D01 | 28,049 제품, 12노드, 11 연결, 14일 | 네트워크 구조/기간별 수요; 30초 실물 사건은 합성 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| D02 | 165 실제 교대 수요 + 247 문헌 | 실제 수요 크기/옵션형/이월 | https://doi.org/10.1016/j.ejor.2024.02.024 |
| D03 | 247개, 신규 크기 100/300/500 | 옵션 밀도와 정적 solver 확장 | https://doi.org/10.1007/s10479-022-04860-8 |
| D04 | 2,160 main, 1–5 추가 기계 | 수요 교란과 조립 공정 구성 | https://data.mendeley.com/datasets/zkn62szg9k/1 |
| D05 | 36개, 7 station, 49–74품목, 19–35 가족 | 피딩 비용 및 공간 선택의 단위 검증 | https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY |
| D06 | 80 산업형, A16/B45/X19 | 목적 순위/전일 순서 경계/스케일 | https://roadef.org/challenge/2005/files/review.pdf |
| D08 | 1,050 및 별도 45 | 온라인 선택 계산과 교란 시험 | https://doi.org/10.1016/j.cie.2022.108857 ; https://www.bwl.uni-hamburg.de/en/or/forschung/online-sequencing.html |

위 규모를 합쳐 하나의 표본 수로 보고하면 안 된다. D02 Set 1과 D03 중복, D03과 CSPLib/Gravel 중복, D04의 같은 원본 변형 등 독립성 문제를 따로 표시한다.

실험 단위 구별: 품목 수, 옵션 수, 차량 수, 작업 지시 수, 교대 수, 열 수, 버퍼 위치 수는 서로 다른 단위다. 본 프로젝트 tick=30초이므로 시간[초]를 tick으로 바꿀 때 $t_{tick}=t_{sec}/30$; 14일을 동일한 24시간 기준으로 모두 연속 가동한다고 가정한 시간축은 40,320 tick이나 실제 교대와 소비 계획이 그렇게 연속 가동한다는 근거는 없다. Leipzig의 24,780 tick 기준은 내부 브리프 수치다. 소수 tick은 반올림 규칙·누적 오차를 기록한다. 자료마다 원 단위를 보존한다.

실측 JIS 지연 발생률, 시간별 조건부 분포, OEM 승인 소요시간, 전용 차량 보류용량과 실제 재정렬 횟수당 시간, 부품 재작업 및 운송 단가의 공통 수치 범위: not found. 공개 데이터 수치의 빈자리를 다른 문제의 옵션 위반율로 메우지 않는다.

## 7. (e) 공개 증거 기반 재현 시험: 입력 어댑터부터 판정 계약까지

### 7.1 실행 이전 등록 명세

본 섹션은 아직 실행하지 않은 연구 설계이며, 모든 새 수치·파일 이름·정책/시드는 합성 또는 제안이다. 기존 보고서의 G1~G8 및 P0~P5를 대체하지 않고 별도의 독립 증거 suite를 제공한다. 사용자가 지정한 이 보고서 한 파일만 커밋하므로 실제 fixture 파일은 아래 명세에 포함하고 추가 파일을 생성하지 않는다.

각 원천마다 다음 manifest를 작성한다.

    source_id, canonical_url, doi_or_git_commit, version,
    retrieved_utc, original_filename, original_sha256, byte_count,
    license_text_url, license_scope, distribution_allowed,
    dataset_kind(real / synthetic / modified / theory / code),
    instance_id, parent_instance_id, units, original_horizon,
    input_adapter_version, derived_data_sha256, event_table_sha256,
    expected_output_source, checker_version, checker_sha256,
    board, policy_id, engine_version, seed, event_order_contract,
    train_holdout_group, limitations

이번 조사에서 미확인 hash, 파일 길이, 저자 권한은 null + "not found"로 등록한다. 재현성을 높이기 위해 공개 페이지의 mutable URL만 보존하지 않고 다운로드 시점의 실제 hash를 넣는다. 라이선스가 불명확한 Max-CSP/Sun/Lübben/ROADEF의 파일을 제품 또는 공개 연구 저장소에 재배포하지 않는다. CC BY 4.0 데이터는 출처, 라이선스, 수정 내역을 보존한다. 권리 참고 https://creativecommons.org/licenses/by/4.0/ ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository .

### 7.2 독립 검증 레이어와 통과/실패 조건

| 단계 | 입력 | 기준 및 비교 | 무효화 조건 |
|---|---|---|---|
| T-parser | 합성 DELJIT 메시지 + UN/Magna 의미 참고 | pydifact와 내부 파서 토큰 일치, 고정 expected event | 순번 아래 여러 품목 소실, 중복/취소에 의한 물량 증식, 에러 무시 |
| T-bom | D01 원본의 소형 부분망과 전체 | 독립 보존 검사 및 BOM 참조 계산 | 음수·미승인 초과 재고, 누락된 부품 의존성, 단위 오류 |
| T-csp | D03의 개발 사례, D07 정제 사례 | 독립 슬라이딩 창 checker, 공개 bound/해가 있는 경우 일치 | 차량 수 불보존, 인덱스/창 오류, 최적성 허위 표시 |
| T-industrial | D06 A/B 개발, X 독립 회귀 | 동일 파일 버전 공식 checker, 전일 순서 포함 | 색/우선순위/전일 상태를 빠뜨리고 같은 목적이라고 표시 |
| T-queue | T01 열거 순열, 유한 FIFO/rack fixture | LDS 특수 경우와 brute force, SimPy trace | 중간 차량 취출, 열 용량 초과, 이동 없는 추월 |
| T-mms | D04 group split, D08 온라인 입력 확보 시 | 공개 지표 또는 독립 규칙, 미래 입력을 숨김 | 미래 입력 누출, 파생 동일 원본의 학습/홀드아웃 중복 |
| T-feeding | D05 Input/Output 확보 시 | 원 목적별 출력을 원 단위로 비교 | kitting/sequence 피딩 비용을 0 처리, 제약 단위 불일치 |
| T-backlog | D02 실제 교대 수요, 이전 교대 잔여 | 월별 carry-in/out 수량 및 원래 목표일 | 미배정 차량 소실, 납기 재정의에 의한 OTIF 상승 |
| T-coupled | 신규 합성 JIS 사건과 동일 TAKT 외생 입력 | L-all/L-part/R-approved 비교, 두 장부, 독립 trace | 차종/부품 잘못 매칭, 허가 없는 순번 변경, 완료 전 close, 실제 지연 은폐 |

공개 자원 연결: D01 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; D02 https://github.com/laradicp/max-csp ; D03 https://doi.org/10.1007/s10479-022-04860-8 ; D04 https://data.mendeley.com/datasets/zkn62szg9k/1 ; D05 https://data.mendeley.com/datasets/tjfdttxvd5/1 ; D06 https://roadef.org/challenge/2005/en/sujet.php ; D07 https://github.com/csplib/csplib/issues/220 ; D08 https://sikora.one/publications/ ; T01 https://doi.org/10.1007/s10878-026-01419-2 ; T02 https://pypi.org/project/pydifact/ ; T03 https://simpy.readthedocs.io/en/4.1.1/ .

### 7.3 완전 재현 가능한 소형 FIFO oracle (제안 코드)

아래 코드는 이 보고서에서 작성한 독립 파이썬 참조 알고리즘이다. 공개 논문 코드 복제가 아니다. 입력 순열의 모든 원소를 먼저 적재하고 그 뒤 각 FIFO의 head만 꺼낸다는 제약의 전수 열거다. 최대 버퍼 총량이 아니라 열당 cap을 지정한다. 작은 N의 시험 전용이며 실제 코드 실행은 이번 조사에서 미수행.

    from functools import lru_cache
    from itertools import product

    def lds(xs):
        n = len(xs)
        a = [1] * n
        for i in range(n):
            for j in range(i):
                if xs[j] > xs[i]:
                    a[i] = max(a[i], a[j] + 1)
        return max(a, default=0)

    def sorted_possible(xs, k, cap):
        if k < 1 or cap < 1 or len(set(xs)) != len(xs):
            raise ValueError("distinct ranks, positive k/cap required")
        target = tuple(sorted(xs))
        @lru_cache(None)
        def pop_heads(queues, pos):
            if pos == len(target):
                return True
            for j, q in enumerate(queues):
                if q and q[0] == target[pos]:
                    nxt = queues[:j] + (q[1:],) + queues[j+1:]
                    if pop_heads(nxt, pos + 1):
                        return True
            return False
        for assignment in product(range(k), repeat=len(xs)):
            q = tuple(tuple(x for x, j in zip(xs, assignment) if j == lane)
                      for lane in range(k))
            if any(len(lane) > cap for lane in q):
                continue
            if pop_heads(q, 0):
                return True
        return False

    assert lds([4,3,2,1]) == 4
    assert not sorted_possible([4,3,2,1], 3, 4)
    assert sorted_possible([4,3,2,1], 4, 4)
    assert not sorted_possible([2,1,4,3], 1, 4)
    assert sorted_possible([2,1,4,3], 2, 4)
    assert not sorted_possible([1,2,3], 2, 1)

마지막 예시는 전체 적재 조건에서 총 용량이 부족하므로 정렬된 입력이라도 불가능하다는 경계 시험이다. 이 결과는 연속 도착과 동시에 반출할 수 있는 경우에 그대로 적용되지 않는다. 확장: N=1~7의 모든 순열을 대상으로 충분한 열당 cap=N일 때 sorted_possible(xs,k,N)와 (k>=lds(xs))가 일치하는지 비교. 실제 실행 시간을 줄이려면 N/k 범위를 작은 값부터 단계적으로 키우고 실패한 순열을 회귀 fixture로 저장한다. 이론 근거 https://doi.org/10.1007/s10878-026-01419-2 . 이 oracle은 feasible 여부만 판정하고 실제 지연·비용 최적성을 판정하지 않는다.

### 7.4 공급 전체 잠금과 품목별 분리를 구별하는 최소 합성 반례

이전 일반 보고서의 차량 재순서화 골든 테스트와 달리 **차량 순서를 고정하고 부품 배송 행위만 다르게** 만들어 L-all과 L-part의 차이를 분리한다.

설정: 차량 A 한 대, x와 y 각 1개(호환 불가 차량전용), 서로 다른 공급사 X/Y, 각각 전용 트럭과 도크 슬롯, 운송시간 2틱, x 출하 가능 t=0, y 출하 가능 t=3, 차량 A는 t=2부터 수요 존재. 조립 소요 1틱, 목표 완료 d=6, 평가 H=8. 모든 출하는 정수 틱; 정상 출하/수신은 중복 없음. L-all에서는 X와 Y 모두 출하 준비될 때까지 X 출하도 기다린다. L-part에서는 두 공급사가 독립 출하한다. 차량은 두 부품 모두 도착할 때만 시작. 추가 트럭 경쟁·도크 처리·품질·비용은 이 단위시험에서 0 또는 동일로 고정.

| 기대 이벤트 | L-all | L-part |
|---|---:|---:|
| x 출하/도착 | 3/5 | 0/2 |
| y 출하/도착 | 3/5 | 3/5 |
| 차량 시작/완료 | 5/6 | 5/6 |
| 자재 정지(t=2,3,4) | 3틱 | 3틱 |
| 원래 납기 OTIF | 1/1 | 1/1 |
| 완료 지각비 | 0 | 0 |
| x 도착 후 장착 시작까지 재고 대기 | 0틱 | 3틱 |

예상 결론: L-part는 배송 유연성을 제공하지만 이 예에서 더 빠른 차량 완료는 보장하지 않으며 x 보유 비용이 추가될 수 있다. 그러므로 독립 배송=항상 더 낮은 총비용이라는 가설은 이 최소 사례에서 이미 성립하지 않는다. 반대로 실제 운영에서 다른 트럭·부품에 대한 용량 기회 비용이 포함되면 결과가 달라질 수 있으므로 그 효과는 통합 판에서 검증한다.

추가 상호작용 시험: X 트럭에 t=2 이후 다른 독립 공급 요청을 주고 두 팔에서 동일하게 대기하게 하되, t=3 X 출발 가능 여부와 해당 주문의 지연 차이를 실제 트럭 점유 로그에서 검산한다. 추정 단가를 넣지 않고 수량/시각 trace부터 대조한다. L-all에 부품 공급 승인 외 OEM 승인 자동 생성 금지. 이 시험의 숫자는 전부 합성이다. 근거 의미: VDA/UN 메시지의 순번·품목 구분 https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm ; 실제 네트워크·피딩 입력의 독립 자원 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://data.mendeley.com/datasets/tjfdttxvd5/1 .

### 7.5 홀드아웃: 외부 문제와 내부 판을 혼합해 학습하지 않는다

| 분할 | 사전 지정안 |
|---|---|
| 정적 개발 | ROADEF A/B(연구용 권리 확인), Sun의 기존 사례 일부; CSPLib 결함 사례 제외/격리 |
| 정적 외부 회귀 | ROADEF X(역사적 최종 평가 세트, 공개되어 있으므로 새 blind test라 주장하지 않음), Sun 신규 난도 유형 중 개발에 쓰지 않은 유형 |
| 혼류 조립 개발/보류 | D04 main과 robustness의 동일 원본 인스턴스 파생 전체를 한 group으로 묶은 뒤 원본 group 단위 split; 개발 80%, holdout 20%는 제안값이며 파일 확인 후 고정 |
| 실제 수요 holdout | D02 Set 2의 마지막 달. 앞 달 결과만 정책 튜닝에 사용; 개발 단계에서 마지막 달 성과 열람 금지; 월별 이월 상태 정의 |
| 내부 통합 개발 | EU-LEIPZIG에서 15쌍, seed 5101–5115(새로운 제안값; 기존 사용 이력 있으면 봉인된 미사용 ID로 교체 후 실행) |
| 내부 통합 holdout | BMW Spartanburg 모사판 30쌍, seed 6201–6230. 별도 도전 판 Škoda/Mikawa/Asan은 같은 정책 고정 상태로 추가 수행 |
| 통합 외부 타당성 | 원시 공장별 JIS 사건 자료를 얻기 전 not found |

내부 브리프 기준 실행길이 24,780 tick; 프로젝트가 해당 판에 정의한 실제 길이가 다르면 먼저 사전등록한다. 외부 자료를 이용해 시나리오를 생성할 때 임의 차량 키와 원본 클래스 키의 대응표를 고정한다. 차량 순서 및 부품 필요량은 원본/파생을 분리한다. 지연은 처음에는 합성 $0,2,10,60,360$ tick, 정상/독립 결품/같은 공급사 상관 결품/한 차량 다품목 결품, 버퍼 열 수 및 열당 cap을 따로 교차한다. 숫자는 현장 추정이 아니라 설계 격자다. 비용 단가 및 판정 마진은 현재 봉인 계약을 따르고 정확한 기존 한계값은 제공되지 않아 not found.

외생 무작위 사건을 미리 생성하여 policy-independent stable ID로 연결한다. 동일 seed를 쓰더라도 호출/배송 순서가 바뀌면서 난수 소비 순서가 달라지면 공통 입력이 아니다. 차량 ID와 part ID, supplier, occurrence index 등으로 이벤트 키를 고정한다. 개발/홀드아웃의 입력 해시와 초기 상태 해시를 저장한다. 코드 경로가 다르더라도 동일 외생 사건 표를 공급한다. 기존 보고서의 CRN 근거는 https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://doi.org/10.1287/mnsc.34.1.65 . 이 보고서는 재현 manifest와 공개 원천의 group split을 추가한다.

### 7.6 총비용·OTIF·정렬 지표: 비교에 필요한 정확한 분모

원래 프로젝트 비용 정의를 유지하고 보조 장부를 동시에 기록한다. 아래는 사용자 및 내부 브리프 정의를 수식으로 표현한 것으로 외부 OEM 비용 기준은 아니다. $H$는 종료 tick, $D$는 원래 납기가 평가 기간 안에 들어오는 작업지시 집합, $d_i$는 원래 납기 tick, $C_i$는 실제 완료 tick(열린 주문은 무한대), $q_i$ 수량, $c_i$ [비용단위/(개·틱)], $b_m(t)$는 공장 m의 재료 부족 정지 상태(0/1), $\ell_m$ 정지 단가[비용단위/틱].

$$
J_{stop}=\sum_m\sum_{t=0}^{H-1}\ell_m b_m(t),
\quad J_{close}=\sum_{i:C_i\le H}q_i c_i[C_i-d_i]^+.
$$

$$
J_{elapsed}=\sum_{i\in D}q_i c_i[\min(C_i,H)-d_i]^+,
\quad OTIF=\frac{\sum_{i\in D}\mathbf1[C_i\le d_i]}{|D|}.
$$

$D$가 비면 OTIF=NA. $J_{elapsed}$는 평가 기간 내 원 납기 코호트 보조 지표이므로 $J_{close}$가 포함하는 carry-in 등 다른 코호트와 직접 차감하지 않는다. 동일 코호트로 맞추면 열려 있는 납기 도래 주문의 누적 지각량을 확인할 수 있다. 열린 주문의 미래 최종 지각은 알 수 없어 $J_{elapsed}$는 해당 구간까지의 지각 경과량이지 미래 비용 예측이 아니다.

$$
J_{total}=J_{stop}+J_{close}+J_{truck}+J_{hold}+J_{other}.
$$

재정렬·재작업 비용을 새로 포함할 경우 모든 팔에서 같은 비용 원장 정의를 적용한다. 비용 구조를 달리하면서 정책 효과를 비교하지 않는다. 정지와 옵션 작업 과부하, 도장 변경 비용, reorder 이벤트 수를 같은 값으로 치환하지 않는다. 수학적 순서 비교에서는 고정된 완료 코호트 $V^*$에 대해

$$
ASD=\frac{1}{|V^*|}\sum_{v\in V^*}|z_v-o_v|,
\quad EPR=\frac{1}{|V^*|}\sum_{v\in V^*}\mathbf1[z_v=o_v].
$$

$z_v$는 해당 비교 코호트의 실제 순번, $o_v$는 원 순번. 순번이 서로 다른 전체 코호트 기반이면 미완료 차량 때문에 생긴 변위 해석이 불안정하므로 완료율, 미투입 목록, 원 코호트 크기를 동시에 보고한다. 순번 EPR과 OTIF는 별개의 지표. 참조 https://doi.org/10.1007/s12159-010-0026-5 (기존 조사; 지표 적용 근거), https://doi.org/10.1007/s10878-026-01419-2 (정렬 불가능성).

paired 비교는 현재 프로젝트의 봉인 계약과 기존 일반 보고서의 식을 그대로 따른다. 상대비용 $D_s^J=(J_{1s}-J_{0s})/J_{0s}$, 정시율 차이 $D_s^O=100(OTIF_{1s}-OTIF_{0s})$[percentage points]. 같은 외생 사건의 짝 차이로 평균 및 신뢰구간을 계산하며 기준 비용 0이면 상대비는 NA. 하드 제약과 비용/정시율 허용 한계를 모두 통과해야 채택한다.

무효화와 반증 구분:
- 구조 모형 무효: 공개 참조 정답과 독립 checker 불일치, FIFO 불가능 순서가 실제로 나온다고 기록, 재고/예약 수량 위반, 품목 결품임에도 정상 조립, 승인 없는 차량 보류/재삽입, 이벤트 시각 미래 정보 누출, 원래 납기를 바꾸어 점수를 개선.
- 특정 정책 가설 반증: 고정 holdout에서 비용·OTIF의 사전등록 계약 위반이 통계적으로 뚜렷하거나, 물리적 비용과 열린 주문을 포함한 평가에서 기대 방향이 사라짐. 모든 효과가 불확실하면 채택 보류이지 반증 확정이 아니다.
- OEM 현실성 가설: 위 공개 시험을 모두 통과해도 actual JIS 부분 결품 처리 로그와 일치한다는 결론은 도출할 수 없음. 독립 현장 관측 없이 실제 운용 정책이라고 채택하는 것은 검증 범위 초과.

## 8. 향후 실제 데이터 입수 명세와 공개 연구 라이브러리 권고

실제 OEM 정책을 검증하기 위한 최소 익명화 데이터(제안):

| 테이블 | 최소 키/변수 | 판정할 사실 |
|---|---|---|
| vehicle_plan | plant, line, pseudonymous_vehicle, original_seq, original_due, call_revision, freeze_time | 원래 순번과 계획 변경 |
| part_call | vehicle, call_id, revision, supplier, part_variant, qty, call_received, requested_at | 차량별 다품목 호출과 시점 |
| material_trace | physical_item/rack, part, reserved_vehicle, pickup, actual_arrival, quality_release, location | 물리적 준비·입고 및 접근성 |
| exception | shortage_detected, missing_part, vehicle, scope(part/vehicle/rack), action, approval, reason | 전체 잠금/품목 분리/대체/후장착 조치 |
| buffer_trace | vehicle/rack, lane, enter, exit, handling, capacity, bypass | 재정렬 물리 제약과 서비스시간 |
| assembly_trace | vehicle, station, planned_start, actual_start, installed_parts, completion, quality_status | 실제 gate와 최종 정상 완료 |
| cost_trace | event_id, cost_kind, elapsed_ticks, qty, rate, charged_at | 정지·지각·재정렬 비용의 중복/누락 |

개별 차량 ID를 난수로 대체하더라도 동일 차량과 동일 호출 계보가 조인되어야 한다. 부품군·라인·시간 범위·분모 정의가 있어야 빈도를 계산할 수 있다. 예를 들어 전체 보류율은 결품 사건을 분모로 정의한다.

$$
\widehat P(\text{all lock}\mid\text{shortage},g)=
\frac{\#\{\text{관측기간의 분류 g 결품 사건 중 전체 공급 잠금}\}}
{\#\{\text{관측기간의 분류 g, 결과 관측 가능한 결품 사건}\}}.
$$

g는 OEM/공장/품목군/승인정책 등의 층. 미관측 조치를 분모에서 제외한 경우 그 수와 관측 가능률을 따로 표시한다. 동일 결품 사건의 재전송 메시지를 사건 수로 중복 집계하지 않는다. 현재 해당 확률 추정에 필요한 원시 로그는 not found.

재사용 자원 도입 순서(설계 판단):
1. 권리가 명확한 D01/D04/D05는 변환·독립 검증 우선 후보로 등록.
2. D02/D03/D08은 강한 기술적 참고 자원이나 재사용 허가 확인 전 코드 복제·상품 배포 보류. 데이터/코드 버전과 의존 solver 권리를 별도 확인.
3. D06은 연구용 checker 및 역사적 홀드아웃으로 활용. D07은 결함이 있는 사례를 격리하고 재현된 파생본만 승인.
4. T01/T02/T03을 통해 서열 구조, 메시지, 이벤트 의미를 서로 독립 검산.
5. 공개 원천과 합성 JIS 지연을 구분하고, 실제 OEM JIS 결품 처리 정책은 데이터 입수 이전까지 가설 상태로 유지.

조사 시각의 공개 데이터 관련 결론은 기술적 사용 가능성과 권리/현장 적합성을 구별한 것이다. 실제 아카이브 다운로드, 데이터 검수, source hash 확인, solver 실행, TAKT paired runs 및 OEM 현장 데이터 대조의 완료 상태는 **not found / 미실행**. 본 보고서에는 외부 코드나 데이터 파일을 포함하지 않았다.

## 9. 최종 권고 — 이 시각이 우리 사례를 어떻게 바꾸는가

| 우리 사례 변경 | 지지 출처 URL |
|---|---|
| 실제 생산망의 BOM·재고·기간 수요로 현재 합산 재고/다단계 공급망부터 검증하고 JIS 식별 검증과 분리 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 실산업 교대 수요 165개와 옵션 난도 benchmark로 미완료 차량 이월·정적 서열 모듈을 독립 검사; 실제 결품 로그로 해석하지 않음 | https://doi.org/10.1016/j.ejor.2024.02.024 ; https://github.com/laradicp/max-csp ; https://doi.org/10.1007/s10479-022-04860-8 |
| 실제 지연 데이터가 없으므로 수요 교란 benchmark와 합성 결품을 분리하고 원본 그룹별 홀드아웃 | https://data.mendeley.com/datasets/zkn62szg9k/1 ; https://doi.org/10.1016/j.cie.2021.107704 ; https://doi.org/10.1016/j.cie.2022.108857 |
| 품목별 독립 배송이 반드시 총비용을 절약한다고 가정하지 말고 라인 피딩·키팅·보유·준비 비용을 별도 계측 | https://data.mendeley.com/datasets/tjfdttxvd5/1 ; https://doi.org/10.1080/00207543.2026.2677823 |
| 물리적 FIFO 열의 불가능성을 정리와 열거로 검산하고 독립 DES로 이벤트 일치 확인 | https://doi.org/10.1007/s10878-026-01419-2 ; https://simpy.readthedocs.io/en/latest/api_reference/simpy.resources.html |
| 공개 benchmark라도 누락/버전 변경을 검사, checker 버전·원본 hash·라이선스 봉인 | https://github.com/csplib/csplib/issues/220 ; https://roadef.org/challenge/2005/en/sujet.php ; https://roadef.org/challenge/2005/files/review.pdf |
| EDI 구문과 업무 승인 분리, 공개 파서로 토큰화만 독립 검산, VDA 전문 및 파트너별 예외 규정 추가 확보 | https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm ; https://pypi.org/project/pydifact/ |
| 실차 결품의 전체 잠금/품목 분리 빈도 및 비용은 not found로 유지하고 OEM 이벤트 로그를 별도 수집 | https://arxiv.org/abs/2507.17422 ; https://doi.org/10.1080/00207543.2024.2403112 ; https://link.springer.com/article/10.1007/s10696-021-09430-x |
