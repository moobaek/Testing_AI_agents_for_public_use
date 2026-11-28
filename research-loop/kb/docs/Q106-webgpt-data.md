---
id: Q106-webgpt-data
question_id: Q106
domain: logistics
source: webgpt-data
title: JIS 순서 변경에 대비한 라인사이드 버퍼
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 고정 버퍼 분과 교란 레버의 현실화
---
# Q106 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# JIS 순서 변경에 대비한 라인사이드 버퍼 산정: 재사용 가능한 증거와 재현 시험

조사 기준일: 2026-11-29 (KST). 대상: TAKT 자동차 인바운드 물류 DES. 이 문서는 일반적인 JIS 이론의 재정리가 아니라 공개 데이터, 인스턴스, 코드, 검증기, 재현 패키지가 실제로 무엇을 입증할 수 있는지에 대한 조사다.

선행 보고서 확인: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md 를 GitHub 플러그인으로 읽었다. 해당 문서의 Inman/Meissner 변위식, VW·VDA·UNECE 메시지 표준, Mercedes 예시, Renault 대회, 기존 실증 문헌은 반복 설명하지 않는다. 아래는 특히 선행 문서에 없던 Hamburg 재현자료, Sun 등의 인스턴스 공간 연구, ALFP 공개 데이터, Ford의 공급사 파일 계약, OCEL 재현자료, 구현 도구에 초점을 둔다. 일부 연결 확인에 필요한 기존 출처만 제한적으로 재사용한다.

## 1. 결론 및 증거 등급

**직접적인 현장 검증 자료는 아직 확보되지 않았다.** 날짜가 있는 실제 조립 차량 순서, 공급사가 그 시점에 수신한 JIS release의 모든 개정본, 실제 출하/입고/장착, 부품별 랙 점유면적, 순서 변경에 귀속된 정지 시간을 동일 키로 연결한 공개 원자료는 이번 검색 범위에서 **not found**다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 각각에서도 같은 형태의 공개 패키지는 not found다. 이는 데이터가 존재하지 않는다는 증명이 아니라 공개 재사용 가능성을 확인하지 못했다는 결과다.

대신 서로 대체할 수 없는 네 종류의 검증 자산이 있다.

| 등급 | 재사용 자산 | 입증 가능한 것 | 입증할 수 없는 것 |
|---|---|---|---|
| E0 목표 증거 | 시각이 붙은 OEM–supplier 연결 원장 | 실제 freeze 이후 변경 분포, 실제 OOS 및 정지 시간, 공간과 완화 효과 | 이번 조사에서는 not found |
| E1 실제 공정 유래 부분 자료·공식 계약 | Ford ILVS 공급사 문서, OEM 기반 설비 구성·작업 선후관계 자료, Renault 인스턴스 | 데이터 키·상태 전이, 일부 공정 및 주문 조합의 구조 | 실제 쌍을 이룬 release와 조립 시각, JIS 라인사이드 버퍼의 최적 크기 |
| E2 실험 재현 인스턴스 | Hamburg 버퍼 연구, Sun 등의 CSP, ALFP 공간 모델 데이터, CSPLib·MiniZinc | 알고리즘의 제약 준수, 민감도, 비교 기준과 스트레스 조건 | 현장 장애율, 버퍼의 현장 서비스 수준 |
| E3 합성 이벤트·도구 | OCEL CPN 모델, SimPy, CP-SAT, pydifact, 본 문서의 소형 시험 | 이벤트 조인, 접근 제약, 회계 및 replay 구현의 검증 | 외부 자동차 공장에 대한 통계적 타당성 |

근거: Hamburg https://www.bwl.uni-hamburg.de/or/forschung/online-sequencing.html ; Sun 등 https://doi.org/10.1007/s10479-022-04860-8 ; ALFP https://doi.org/10.17632/tjfdttxvd5.1 ; Ford https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; OCEL https://www.ocel-standard.org/event-logs/simulations/logistics/ . E0~E3는 본 보고서의 분류이지 공인 표준이 아니다.

공개 패키지의 카탈로그·README·논문 본문/초록을 확인했다. ZIP·바이너리의 실제 다운로드 후 전체 파일 열람, 외부 솔버 재실행, 체크섬 계산은 하지 못했다. Hamburg ZIP은 웹 열람에서 cache miss, ALFP Mendeley 상세 페이지는 한 차례 cache miss였으나 Ghent University 기관 저장소와 Mendeley 검색 결과에서 메타데이터가 일치했다. Ford PDF의 텍스트는 읽었지만 페이지 이미지 확인 요청은 cache miss였다. 따라서 파일 크기나 필드가 확인되지 않은 경우 not found라고 명기한다. 아래 제안식, 가상 입력, 자체 실행 결과는 출판된 실측치와 별도 표시한다.

## 2. 가장 우선할 재현 데이터: 순서 및 공간

### 2.1 Hamburg: 온라인 버퍼 재시퀀싱 재현자료

University of Hamburg, Institute for Operations Research, 'Online sequencing of buffers for automotive assembly lines', 프로젝트 페이지(발행연도 not found). 출처 및 내려받기:
- https://www.bwl.uni-hamburg.de/or/forschung/online-sequencing.html
- https://www.bwl.uni-hamburg.de/en/or/forschung/online-sequencing/supplementary-material.zip

연구 페이지는 Scholl의 라인 밸런싱 자료를 바탕으로 만든 45개 인스턴스와 실험 결과를 제공한다고 설명한다. 한 생산 cycle마다 무작위 제품이 들어오고 버퍼에서 하나를 골라 내보내는 온라인 결정 문제이며, 현재 상태의 작업시간·납기·작업자 위치 등을 활용하는 휴리스틱, 지역 탐색, lookahead를 비교한다. Scholl 원자료 경로는 https://assembly-line-balancing.de/ 이다.

별도로 Malte Lübben, Sven Pries, Celso Gustavo Stall Sikora (2023), 'Online resequencing of buffers for automotive assembly lines', Computers & Industrial Engineering 175, 108857, https://doi.org/10.1016/j.cie.2022.108857 , https://www.sciencedirect.com/science/article/pii/S0360835222008452 의 출판사 페이지는 1,050개 생성 인스턴스를 사용하고 생성법과 시뮬레이션 매개변수를 제시한다고 명시한다. 이 1,050개와 위 45개는 동일 자료라고 단정할 수 없다. 1,050개 전부를 실제로 내려받을 수 있는 별도 공개 저장소, 원시 난수 seed, 공식 코드 라이선스는 not found. 출판사 전체 본문 재열람은 HTTP 429였으므로 제공 조건을 확대 해석하지 않았다.

| 항목 | 평가 |
|---|---|
| 자료 규모 | 프로젝트 45 instances; 관련 논문 1,050 generated instances. ZIP 바이트 크기 not found |
| 라이선스 | 프로젝트 다운로드 링크 공개, ZIP 내부 라이선스 not found. 재배포·상업적 사용 허용 추정 금지 |
| 직접 사용 | 고정 길이 버퍼·온라인 선택의 회귀검증, 접근 제약과 lookahead 비교 |
| 불가 | 실제 JIS 부품 크기, 실제 supplier call-off, line-side 품절로 인한 정지 시간의 보정 |
| 알려진 한계 | 합성 입력, 대상이 최종 조립 직전 차체/제품 재배열이며 부품 랙과 다른 시스템. ZIP 내부 결함은 not found |

TAKT 적용 제안: 논문에서 말하는 utility work(작업 부하 관련 지표)를 TAKT의 line-stoppage 비용으로 변환하지 않는다. 입력/선택 문제만 참조하고 부품의 접근성 및 점유량은 별도로 모델링한다. Scholl 자료의 작업시간과 선후관계도 supplier sequence가 아니다.

### 2.2 Sun 등의 인스턴스 공간 분석: 247개와 난이도 편향

Yuan Sun, Samuel Esler, Dhananjay Thiruvady, Andreas T. Ernst, Xiaodong Li, Kerri Morgan (온라인 2022, 권호 2024), 'Instance space analysis for the car sequencing problem', Annals of Operations Research 341, 41–69. 논문 https://doi.org/10.1007/s10479-022-04860-8 ; 저자 저장소 https://github.com/yuansuny/CSP .

논문 5.2절 기준 247개 = 기존 121개(선택된 CSPLib 9, Perron–Shaw 82, Gravel 등 30) + 새로 생성된 126개. 생성 인스턴스는 14가지 특성군, 군마다 100/300/500대 각 3개다. 옵션 사용률과 옵션 비율, 차종 구성 비대칭 등을 변화시킨다. 옵션 사용률 90~100%, 70~80%, 50~60% 등은 특정 생성군의 조건이며 실제 공장의 가동률이나 JIS 서비스 수준이 아니다. 기존에 어렵다고 여겨진 Perron–Shaw 인스턴스가 비교된 솔버들에서 상대적으로 쉬워졌다는 결과는 과거 벤치마크 하나만 사용하면 난이도 평가가 편향될 수 있음을 보여 준다. 출처: 위 논문 5.2, 6절.

저장소는 testset, GUROBI_LNS, README를 공개하고 있다. README는 인스턴스와 adaptive LNS, Gurobi+MIP 코드를 명시한다. 논문은 GCC 5.2.0, Gurobi 6.5.1, Python scikit-learn을 사용했다고 기술한다. 다만 저장소 최상위 표시에서 명시적 LICENSE를 찾지 못했다. 따라서 **공개 소스/재현 후보이지 무조건 재사용 가능한 오픈소스라고 부를 수 없다.** 실제 파일 목록별 개수·바이트, 모든 실험 코드를 포함하는지, 현재 환경에서 컴파일 가능한지, 데이터 재라이선스는 not found/미검증이다. Gurobi 이용은 별도 사용권 조건에 따른다: https://www.gurobi.com/academia/academic-program-and-licenses/ .

TAKT에 필요한 변환은 아래와 같다. 원 CSP 인스턴스가 알려주는 것은 옵션별 수요와 순서 제약이다. 여기서 새 vehicle ID를 만들고 solver가 생성한 한 개의 기준열을 release revision 0으로 고정한 뒤, 공개 입력과 별도의 seed로 교란한다. 옵션을 seat/bumper 등의 실제 부품 family로 임의 대응시키는 것은 가정일 뿐이다. 동일 차량에 여러 옵션이 붙는 경우는 상관 수요의 알고리즘 시험에 쓸 수 있지만, 실제 BOM과 면적은 독립 측정 없이는 검증하지 못한다.

### 2.3 CSPLib Problem 001: 작은 회귀시험과 실제 알려진 결함

Barbara Smith 제안, CSPLib Problem 001: Car Sequencing. 사양 https://www.csplib.org/Problems/prob001/ ; 데이터 https://www.csplib.org/Problems/prob001/data/ ; 소스 https://github.com/csplib/csplib .

data.txt, Essence 변환 ZIP, 200~400대의 어려운 문제 30개 ZIP 및 best-known results를 링크한다. 공식 예제는 차량 10대, 옵션 5개, 차종 class 6개와 유효한 순서를 제공한다. 페이지는 CC BY 4.0 표시가 있다. 별도 출처에서 편입한 파일의 권리는 해당 원출처 조건도 확인해야 한다. 파일 전체 바이트 not found.

정확한 기본 제약(위 사양):

$$
\sum_{i=j}^{j+q_o-1} a_{c_i,o}\le p_o,\quad
1\le j\le N-q_o+1
$$

$$
\sum_{i=1}^{N}{\mathbf 1}[c_i=c]=n_c,\qquad\sum_c n_c=N.
$$

N은 차량 수, c_i는 위치 i의 class, n_c는 class별 주문량(대), a_{c,o}는 옵션 o의 필요 여부(0/1), p_o는 허용 최대 옵션 차량 수(대), q_o는 연속 창 길이(대). p/q 제약은 작업 부하의 연속성이지 라인사이드 버퍼 용량식이 아니다. 불가능한 인스턴스에서는 feasible sequence를 억지로 생성하지 말고 violation을 목적함수로 사용하는 연구의 별도 정의를 적용해야 한다.

**공개 결함:** 2022-12-08 등록된 issue #220은 data.txt 일부 인스턴스에 capacity/block 변수(p,q)가 빠져 있다고 보고하고 있다. 조회된 이슈는 open이다. 이는 사용자 신고이며 전 인스턴스 결함 확정은 아니다. 직접 링크 https://github.com/csplib/csplib/issues/220 . 저장소 README는 웹사이트 빌드가 Python 3.9 이상에서 동작하지 않는다는 제한과 Docker 대안을 설명한다(데이터 파일을 직접 읽는 것과 별개). https://github.com/csplib/csplib/blob/main/Readme.md .

채택 전 파서 규칙: 행 수/옵션 벡터 길이, p/q 누락, 0<p≤q, class 수요합, 옵션 0/1을 검사한다. 누락 p/q를 관행으로 채우지 않는다. 수정본은 원본 SHA와 출처를 함께 기록하고, 수정 불명 인스턴스는 제외한다. 정상 10대 예제를 먼저 통과시키고 후속 대규모 인스턴스를 선택한다.

### 2.4 MiniZinc 및 ROADEF: 정적 독립 검증기

MiniZinc 팀, MiniZinc Benchmark Suite는 2008–2012 challenge 자료를 포함한다. 저장소 https://github.com/MiniZinc/minizinc-benchmarks ; carseq 모델(2007, Nina Narodytska) https://github.com/MiniZinc/minizinc-benchmarks/blob/master/carseq/carseq.mzn ; 라이선스 https://github.com/MiniZinc/minizinc-benchmarks/blob/master/LICENSE . MIT 라이선스 표시. 차종 수요와 옵션비율 검증용 모델을 내려받아 MiniZinc 환경에서 독립 실행할 수 있다. carseq 전용 인스턴스 총수와 용량 not found, 이번 조사에서 실행 not done. 알려진 특정 코드 결함 not found. 중요한 제약: 정적 feasibility를 검사할 뿐 시간이 붙은 release/revision이나 FIFO 랙 동작은 표현하지 않는다. 같은 CSPLib 기반 자료는 독립적인 산업 표본으로 중복 집계하지 않는다.

ROADEF 2005 Renault car sequencing 대회는 기존 일반 보고서가 이미 다뤘으므로 재현에 필요한 추가 확인만 한다. 공식 입력 A/B/X ZIP 및 Linux/Windows checker와 결과 포맷은 https://roadef.org/challenge/2005/en/sujet.php 에서 제공된다. 제공 범위는 대회 및 연구 목적이며 일반 상업 라이선스가 아니다. 원본 총 바이트 not found. A/B/X를 파싱할 때 고전 CSP와 형식/추가 목적이 다르다는 CSPLib 경고도 참고한다(https://www.csplib.org/Problems/prob001/data/). 기존 공개 checker의 합격은 Renault 정적 목적/포맷에 대한 검증이지 JIS 변경을 흡수하는 동적 용량 검증은 아니다. 실제 날짜로 연결되는 supplier release와 부품별 랙 footprint는 not found. 상용 게임 배포 자료로 무단 편입하지 않는다.

### 2.5 ALFP: 공간 제약의 공개 입력/출력 쌍

Ebenezer Olatunde Adenipekun, Veronique Limère, Nico André Schmid (2026), 'Jointly optimizing assembly line feeding and supermarket layouts', Mendeley Data v1, 2026-03-27, https://doi.org/10.17632/tjfdttxvd5.1 ; 기관 레코드 https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY ; 자료 https://data.mendeley.com/datasets/tjfdttxvd5/1 .

| 항목 | 확인 사항 |
|---|---|
| 규모 | 문헌 기반 합성 36개 인스턴스, 각 7개 station, 49~74 parts, 19~35 part families |
| 데이터 | 보급 빈도, 작업 요구, 이동 거리, 여러 비용 요소, feeding policy와 cell 위치·크기 최적화 결과 |
| 내려받기 | Mendeley Data의 Input/Output 폴더; 기관 레코드 형식 text/csv |
| 라이선스 | CC BY 4.0; 출처 및 수정 내용 명기 |
| 제공 결과 | Output-Gurobi, Output-VISBC, Output-Heuristic, Output-Case1~5 (메타데이터 기준) |
| 검증 가능 | 공간 제약과 feeding mode 선택, 정적 공간 비용 trade-off 및 공개 출력과의 비교 |
| 한계 | 합성 자료. 실제 vehicle-by-vehicle release/arrival 이력, 순서 교란 이후 OOS, 현장 라인 정지에 대한 원자료 아님. 개별 면적 필드 단위·바이트 수·입력 결함 not found(파일 미검사). |

출처: 위 Mendeley 및 Ghent 기관 메타데이터. 가장 중요한 이점은 입력과 출력 양쪽이 있고 권리조건이 명시되어 있어 제약 구현을 비교할 수 있다는 점이다. 정확한 필드명/치수는 다운로드 후 data dictionary에 따라 확인한다. 36개 사례의 수치를 곧바로 특정 BMW 공장 랙 면적으로 사용하지 않는다.

공간 공식(본 보고서의 구현 제안):

$$
X_k(t)=\sum_{v}x_{kv}(t),\quad
S_k(t)=\sum_v a_{kv}x_{kv}(t),\quad
X_k(t)\le B_k,\;S_k(t)\le A_k.
$$

x는 variant별 실물 단위 수(개), B는 수량 슬롯 한도(개), a는 단위당 유효 footprint(m²/개), A는 허용 유효 공간(m²). 단위가 용기라면 먼저 parts/container 환산하고 container 단위의 계단형 용량을 써야 한다. 적층, lane 폭, 전면 접근 통로가 있을 때는 합산 면적만으로 실제 배치가 보장되지 않으므로 랙별 slot/호환성 제약을 추가한다. 지원하는 외부 증거는 ALFP 입력/출력 및 cell sizing 자료이지 이 단순식의 모든 현장 조건에서의 정확성 증명은 아니다.

### 2.6 실제 자동차 공정 유래 보조 자료: 작업 구조 및 설비 교란

(1) Nico André Schmid (2024), 'Generated assembly line balancing precedence graphs from automotive OEM', Mendeley Data v1, https://data.mendeley.com/datasets/tsp5gfd559/1 ; DOI https://doi.org/10.17632/tsp5gfd559.1 . 미국 자동차 기업의 세 조립라인에서 관찰된 station 배치에 기초해 20/40/60/80 네 가지 order strength로 총 12개 선후관계 그래프를 생성했다. CSV와 그래프 시각화 PDF, CC BY 4.0. 바이트 수 not found. 실제 OEM 관찰을 바탕으로 하지만 그래프는 재구성한 값이다. 실제 차량 조립 순번을 기록한 자료가 아니므로 graph의 order strength를 순서 변경률로 해석하면 안 된다. 연결된 연구 'Modeling and solving integrated assembly line balancing, assembly line feeding, and facility sizing problems' (International Journal of Production Economics, 2024), https://www.sciencedirect.com/science/article/pii/S0925527324002111 은 전체 실험자료의 접근을 요청 방식으로 표시한다. 전체 원본·코드 라이선스 not found. 이 자료는 station task precedence 및 작업 묶음 테스트에 적합하다.

(2) Hatice Guner (2022), 'Machine Configurations', Mendeley Data v1, https://data.mendeley.com/datasets/d92brjg97d/1 ; https://doi.org/10.17632/d92brjg97d.1 . AppendixLineConfigurations.docx(39 KB라는 파일 표시), CC BY 4.0, 자동차 OEM으로부터 얻었다고 등록자가 설명한다. 평균 가공률, 고장률, 수리율, buffer capacity를 포함하며 가공은 결정적, 신뢰성 모수는 지수분포 가정이다. 모수의 세부 값, 시간단위, 표의 행 수, 측정기간, 현장명, 오류 not found(파일 내용 미검사). 설비 고장으로 차량 흐름이 교란되는 민감도 입력 후보지만 JIS 부품 buffer의 실제 운전 데이터로는 쓸 수 없다. 고장률과 순서 변화 발생률을 같다고 놓지 않는다.

## 3. 실제 날짜 및 supplier release 이력: Ford 계약을 활용하고 없는 자료는 만들지 않는다

### 3.1 Ford의 공식 ILVS 문서 — 스키마 적합성 테스트

Ford Motor Company Limited, 'Production Material Deliveries in Actual Sequence', ILVS Supplier Brochure v4.5, 2017년 10월, 46쪽. https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf (특히 pp.3–6, 9–10, 16 및 메시지 부록). 공급사 전용 목적 및 출판에 대한 권리 제한이 명시된다. 공개 URL에서 읽을 수 있다는 것과 원본 EDI 메시지/도식을 자유롭게 복제할 수 있다는 것은 다르다. 원문/샘플을 재배포하지 않고 스키마를 독자적으로 구성할 것을 권한다.

Ford 문서의 정보 단계:
- 주간 부품 수량 전망은 6개월, 일별 DCI는 최대 10일, ILVS 예측열은 보통 생산일 5일 범위다.
- ILVS predicted sequence는 VIN, 예정 생산일, 예정 순서, BOM 부품/수량을 제공한다.
- 실제 조립 투입 단계에서는 PVS actual sequence 호출과 VIN의 연결이 필요하다. 예측 파일의 sequence number를 장착 시 실제 순서와 같게 취급하면 안 된다.
- 공급사는 파일 전체를 갱신하고 최소 5일간 이전 파일을 보존하도록 안내받는다. 5일 lock-in은 차량 사양 변경 금지 조건이지 실제 순서가 완전히 고정된다는 관측 결과가 아니다.

위의 6개월/10일/5일은 해당 계약의 전망 및 정보 구간이지 line-side reserve 시간이나 모든 OEM의 freeze horizon이 아니다. 측정된 잔여 교란의 분포·실제 변경률·정지시간은 not found. 개정/중복/rollback/누락은 원천 시스템에서 구분해야 할 상태이며, 이것이 현장 데이터의 알려진 오류 발생률을 의미하는 것은 아니다. 출처: 같은 Ford 문서 pp.4–6, 9–10, 16.

### 3.2 공개 산업 자료와 진짜 원장 사이의 빈칸

선행 보고서가 확인했던 ILVS 연구 'AI for in-line vehicle sequence controlling...', Flexible Services and Manufacturing Journal (온라인 2021), https://doi.org/10.1007/s10696-021-09430-x 의 사례 기술에는 2018-01~2020-03 사이 20만 대 초과의 차량 및 차대 식별자, 공정 지연/순서 정보가 등장한다. 실제로 이용한 산업 데이터와 공표된 집계의 구분이 중요하다. 공개 원시 레코드, supplier release의 각 시각별 버전, 데이터 이용권, 재배포 라이선스는 not found. 20만 대를 공개 다운로드 규모로 세면 안 된다. 논문은 자료 존재의 증거이지 공개 패키지의 증거가 아니다.

| 요구된 컬럼/자료 | Ford/공개 계약 | 정적 벤치마크 | 실제 연결 운영 원장 확보 |
|---|---|---|---|
| vehicle_id, part variant | 메시지 정의/개념 존재 | class/option, 합성 ID 부여 가능 | not found |
| planned date / actual sequence | 구별된 정보 흐름 | 합성 시각만 부여 가능 | not found |
| release revision 및 receipt timestamp | 파일 갱신·실제 call-off의 구별 | 없음 | not found |
| rack, 실제 입고 및 소비 시각 | 라벨·장착 요구 개념 | 없음 | not found |
| variant별 유효 footprint | 없음 | ALFP 공간 계산용 부분 자료 | 대상 공장 not found |
| disruption ID와 line-stop start/end | 문서상 영향 설명, 운영 사건 없음 | 합성만 가능 | not found |

근거: Ford 공식 문서 https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; CSPLib https://www.csplib.org/Problems/prob001/ ; ALFP https://doi.org/10.17632/tjfdttxvd5.1 ; ILVS 산업 연구 https://doi.org/10.1007/s10696-021-09430-x .

실제 현장에 요청할 자료(제안): OEM MES의 release 당시 순서 snapshot, supplier가 실제 수신한 raw EDI archive(전송/수신 시각과 원본 해시), ASN/rack label/도착 scan, 장착 지점의 actual build와 라인 정지 cause, variant 물리 제원. 익명화된 고정 ID로 연결하고 시각은 동일 offset을 적용해 기밀 생산일을 보호하더라도 전후 시간차를 유지한다. 접근은 협력 OEM의 계약 및 보안 조건에 따른다. 데이터 제공 합의 전에는 실제 공장 보정을 완료했다고 표현하지 않는다.

## 4. 이벤트 연결 자체를 검증할 공개 데이터와 재현 도구

### 4.1 OCEL 2.0 — 트럭·용기·작지 연결 구조

Benedikt Knopp, Nina Graves, 'Container Logistics Object-centric Event Log', Zenodo v3(2026-01-26), https://zenodo.org/records/18373888 ; 설명 https://www.ocel-standard.org/event-logs/simulations/logistics/ . CPN 기반 합성 물류 로그, 35,761 events, 14,013 objects, 14 event types, 7 object types(프로젝트 설명 수치). 객체에 주문, 운송문서, 트럭, 용기, 운반 단위 등의 관계를 부여하며 선적 차질에 따른 재예약을 표현한다. 데이터와 모델의 다운로드 경로가 공개되어 있다. v3 전체 바이트와 개별 라이선스 문구는 이번 확인에서 not found; 해당 레코드 Rights 확인 후 사용하고 재배포하지 않는다. 실제 항만 운영 기록이나 자동차 조립 순서가 아니다. 데이터 자체의 특정 오류는 not found. 이종 객체간 join/replay 및 rescheduling event의 비중복 계측에만 쓰는 것이 타당하다.

Marco Heinisch, Nina Graves, Wil M. P. van der Aalst (2024), 'sOCEL 2.0: A Sustainability-Enriched OCEL of a Hinge Production Process', Zenodo v1, https://zenodo.org/records/13638681 ; https://www.ocel-standard.org/event-logs/simulations/hinge/ ; 코드 https://github.com/rwth-pads/sOCEL . 데이터 1.6 MB ZIP, 약 3,850 events, 약 23,700 objects, event type 11, object type 12. 데이터 레코드는 CC BY-SA 4.0, 코드 저장소는 MIT 표시(서로 다른 권리). 저장소에서 CPN 모델, 분석 notebook을 얻을 수 있다. README는 60,000 simulation cycles의 실행, API 키가 없는 offline/dummy mode, CPN code-generation 오류 때 ID 재매핑 스크립트를 안내한다. 환경영향 일부 값은 미확정 표시가 있으며, 소스가 이상화된 합성 공정임을 명시한다. 실제 JIS 데이터로 사용 불가. 부품 단위 ID, 다중 부품 조립 이벤트와 부품 소비 수량 보존 검증의 테스트 재료로 쓸 수 있다.

OCEL 스펙 자체는 시간과 객체의 변화, event-to-object/object-to-object 관계를 표현한다: https://www.ocel-standard.org/ . 단일 case ID를 여러 부품과 여러 트럭에 복제하여 정지시간을 중복 합산하는 오류를 피하기 위한 데이터 구조로 유용하다. 이 사용 제안은 OCEL의 표준적 표현 능력에 근거한다.

### 4.2 도구별 역할, 권리, 함정

| 도구·입수처·권리 | 규모/검증 역할 | 제한·알려진 결함 |
|---|---|---|
| SimPy, https://pypi.org/project/simpy/ , MIT. API https://simpy.readthedocs.io/en/latest/api_reference/simpy.resources.html | pip install simpy; 작은 별도 DES 구현. FIFO Store, FilterStore로 실물 객체의 접근 제약 회귀시험. 패키지 바이트/전용 JIS 예제 수 not found | FilterStore는 조건에 맞는 객체를 찾아 요청 순서가 바뀔 수 있으므로 FIFO 랙을 FilterStore로 모델링하면 허용되지 않는 접근을 만들 수 있음. Container는 동질량이므로 variant ID를 잃음. 물리적 부피·이동 시간·정지 정의 직접 추가 |
| Google OR-Tools CP-SAT, https://developers.google.com/optimization/cp/cp_solver , https://github.com/google/or-tools/blob/stable/LICENSE , Apache-2.0 | pip install ortools; 작은 문제의 정수 제약 정확해 및 불가능성 확인, solver status 비교. 전용 JIS 데이터 수/배포 바이트 not found | 정수 스케일로 면적 변환 시 반올림 처리 명기. FEASIBLE은 최적임을 보장하지 않고 UNKNOWN은 불가능 판정 아님. 미래 전체를 알려준 오프라인 oracle은 온라인 정책의 운영 가능성과 다름 |
| pydifact, https://pypi.org/project/pydifact/ , https://github.com/nerdocs/pydifact , MIT | pip install pydifact; UN/EDIFACT 파싱·직렬화; synthetic DELJIT fixture의 escape/segment 및 송수신 archive 파싱 확인. JIS release 실데이터 제공량 not found | README에 API 불안정·선택적 UNG→UNE functional group 미지원. CHANGELOG에는 0.2.0에서 Python <3.10 지원 종료 등 breaking changes 및 0.2.2에서 특정 schema 누락 regression 수정 기록: https://github.com/nerdocs/pydifact/blob/master/CHANGELOG.md . OEM별 상태 의미, 멱등성, 개정본 supersession 검증은 별도 |
| MiniZinc carseq, https://github.com/MiniZinc/minizinc-benchmarks/blob/master/carseq/carseq.mzn , MIT 표시(2.4 참조) | 소형 CSP 해의 독립 검사 | 동적 JIS 시각/랙은 미지원, 실제 정지 기준 없음 |

위 도구는 범용 코드이므로 논문과 별도 라이선스를 고정한다. 코드 버전·hash, 운영체제, 정수 스케일, solver 설정 및 seed를 기록한다. 이번 조사에서 범용 패키지를 설치·실행하지 않았고, 특정 버전의 JIS 적합성을 인증하지 않는다. 재현 코드는 작은 Python 표준 라이브러리 예제로 별도 실행했다(6절).

## 5. 공개 인스턴스를 TAKT 입력으로 변환하는 검증 계약

### 5.1 관찰 단위와 의사결정 정보

프로젝트 내부 brief: Leipzig run 24,780틱, 1틱=30초, 재고는 (plant,item) 단일 수량이며 물리 lot identity가 사라진다(내부 00-PROJECT-BRIEF.md, 2026-11-28; 잠정 측정). 이 구조는 수량이 충분해도 올바른 variant/순번 부품이 접근 불가능한 경우를 직접 관찰할 수 없다. 다음은 공개 Ford 스키마와 OCEL 구조를 참고한 구현 제안이다: https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; https://www.ocel-standard.org/ .

| 기록 | 최소 컬럼 | 단위/키 |
|---|---|---|
| release_revision | supplier, family, order, revision, issue_tick, receive_tick, sequence_index, variant, quantity, operation, commit_tick | event ID + revision; 수량 개 |
| actual_sequence | line, station, order, actual_index, actual_start_tick, required_variant, units | point-of-use |
| unit_move | unit_id, rack_id, variant, event_tick, from/to, slot, vehicle/order binding, state | 실물 부품 또는 명시된 교환 가능 단위 |
| physical_layout | rack, lane, slot, access_rule, usable_area, unit_area, container_qty | m², 개/용기 |
| disruption | immutable event_id, exogenous occurrence_tick, affected orders, kind | 동일 seed에서 동일 외생 ID |
| line_state | tick, line, demand_present, line_free, missing_family, other_blockers, disruption_id | line × tick |

두 시간(발신과 수신)과 두 순번(예측과 실제)을 분리한다. 공급사 정책의 정보 집합은

$$
\mathcal I_k(t)=\{m:receive\_tick(m)\le t\}\cup physical\_state_k(t)\cup known\_constraints_k(t).
$$

정책은 t 이후의 actual_sequence나 늦게 수신된 개정본을 읽지 않는다. 자료를 시간순으로 정렬하되 동일 tick 순서는 원래 타임스탬프 또는 명시한 우선순위로 결정한다. 공급사 확정 시각의 잔여 변경폭을 아래처럼 기록한다.

$$
h_{ik}=t^{planned,use}_{ik}(t_c)-t_c,\qquad
d_{ik}=pos_i^{actual}-pos_i^{release}(t_c).
$$

t_c=마지막 정상 수정 가능한 commit tick, h=의사결정 당시 예정 소비시각까지의 틱 수, d=차량 순서 위치 차(대). 사후 실제 소비시각으로 h를 재계산한 값은 별도 hindsight 필드다. 취소·삽입은 permutation이 아니므로 displacement 분포에서 억지로 동일 순번 매칭하지 않고 별도 사건 유형으로 기록한다. 계획과 실제의 공통 ID 집합, 취소/추가 분모도 보존한다.

### 5.2 데이터 분할 및 버퍼 후보의 선택

고전 CSP에서 기준열을 만들고 다음처럼 출처 계보를 붙인다. 정적 인스턴스 -> 기준열과 seed -> synthetic release log -> commit 이후의 변경 사건 -> 필요 부품열 -> 물리 buffer replay. 원 CSP는 공개 자료, timestamp·freeze·교란·BOM·면적은 명시적 합성 가정이다. 실제 배포 자료에 그러한 숫자를 붙여 공개 현장 원자료라고 표시하지 않는다.

calibration: CSPLib 완전한 소형 예제, Sun 등 자료의 서로 다른 class 구성 인스턴스. validation: calibration에 사용하지 않은 인스턴스 ID와 전체 disruption seed를 잠근다. stress: 큰 변위, 여러 차량이 연속 밀림, 삭제/삽입, 장시간 부족, 같은 개수라도 큰 variant 연속, 메시지 지연 및 중복. Sun 논문이 보여준 난이도 이질성(https://doi.org/10.1007/s10479-022-04860-8)을 참고하되 스트레스 분포 자체를 실측으로 간주하지 않는다.

물리적으로 사용할 수 있는 slot 집합을 E_k(t;R), normal 접근 규칙 R(예: FIFO lane head, 허가된 r-depth)로 두고, 후보 정책을 (B,A,R,H)로 식별한다. H는 normal resequence에 허용할 handling 시간/횟수 예산. 고정 A와 H에서 후보 B를 탐색하고, calibration만으로 다음 예를 선택한다.

$$
B_k^*=\arg\min_{B\in\mathcal B} B
\quad\text{s.t.}\quad
\widehat P_{cal}(OOS_d>0)\le\epsilon,\;
\widehat E_{cal}[LM_d]\le \ell,\;
S_k(t)\le A_k\;\forall t.
$$

epsilon은 허용 사건 실패확률, ell은 허용 라인 분/사건. 둘은 사전 판정 계약의 값이며 보편값은 not found. 해가 없다면 공간/동작 제약 아래 infeasible이라고 한다. 실제 동작으로 접근가능 집합을 구하는 것이 필요하며 미래를 아는 solver는 optimistic bound다. 참고: Hamburg https://www.bwl.uni-hamburg.de/or/forschung/online-sequencing.html ; ALFP https://doi.org/10.17632/tjfdttxvd5.1 ; CP-SAT https://developers.google.com/optimization/cp/cp_solver .

### 5.3 OOS와 정지 시간의 분모를 확정

본 연구에서 제안하는 OOS는 최초 소비 요청 시 정상 공급 규칙으로 해당 부품 단위를 내줄 수 없는 경우다. 물리 미도착과 이미 도착했지만 접근 불가는 원인별로 나누고, 잘못된 순서의 배송 자체를 나타내는 arrival OOS 지표는 별도다. 수량이 복수라면 수량 단위로 부족분을 센다.

$$
OOS_d=\sum_{j\in J_d}\max(0,q_j-m_j),\qquad
\overline{OOS}=\frac{\sum_{d\in D}OOS_d}{|D|}.
$$

J_d=외생 사건 d에 귀속된 고유 최초 소비 요구들, q_j=요구량(개), m_j=그때 정상 접근 가능한 호환 부품의 매칭 수(개). 동일 unit을 두 요구에 중복 매칭하지 않고 재시도는 새로운 OOS로 세지 않는다. 분모 D는 외생 순서 변경 사건 전체로, 정책이 흡수하여 손실이 0인 사건도 포함한다. |D|=0이면 per-disruption rate는 NA이고 무교란 결과는 별도 표기한다. 별도 정규화: 100×OOS/전체 최초 요구량(개).

$$
LM_d=0.5\sum_{(l,t)\in W_d}{\bf1}
[\text{otherwise-ready line l blocked by inaccessible JIS part at t}].
$$

단위 line-minutes/disruption. W_d는 귀속된 라인×틱 집합. 0.5는 TAKT 30초 tick의 분 환산이다. 복수 사건의 시간 구간이 겹치면 라인×틱당 1개 책임 사건을 사전 규칙으로 선택하거나 분담 가중치의 합을 1로 제한한다. 동시에 다른 부품도 모자라면 원인이 중복되므로 JIS 단독 제거로 즉시 생산가능해지는 시간과 공동차단 시간을 별도 집계한다. 전체 정지시간과 JIS 단독 차단시간을 따로 보고한다. 이 정의는 본 시스템에 맞춘 새 검증 계약이지 외부 문헌의 공인 OOS KPI가 아니다.

고정 horizon T에서 보조 지표: due≤T인 작지의 프로젝트 정의 OTIF, 기존 장부, 말미 미종료 지각작지 수/수량, 미해결 disruption, 랙 공간 초과 tick, 수송·재작업 비용. 미종료 작지의 지각비를 현재 장부가 누락할 수 있으므로 별도로

$$
L_{open}(T)=\sum_{i:\,open\ at\ T}q_i\max(0,T-due_i)r_i
$$

를 terminal shadow ledger에 표시한다. q_i=작지 수량(개), r_i=비용/(개·틱), due_i와 T=틱. 기존 장부를 몰래 바꾸지 않는다. terminal 값은 이미 누적된 최소 지각량이며 이후 완결 비용까지 예측한 값은 아니다. 동일 run 길이, 정책별 종료 후 미결 건을 보고하고 처리 종료까지 추가 추적한 별도 sensitivity run도 가능하다.

## 6. 직접 실행한 재현 예제: 최소 합성 데이터와 반례

이 절의 입력 및 결과는 조사 중 직접 작성하여 Python으로 실행한 결정적 소형 예제다. 외부 데이터나 자동차 공장의 측정 결과가 아니다. 외부 지원은 공개 인스턴스가 기준열/옵션 제약을 제공하고 Hamburg 연구가 온라인 접근의 비교를 가능하게 한다는 점이다(https://www.csplib.org/Problems/prob001/ ; https://www.bwl.uni-hamburg.de/or/forschung/online-sequencing.html ). 숫자는 아래 코드와 선언된 가정에서만 나온다.

### 6.1 입력과 baseline

가상 시작시각 2026-01-05T08:00:00Z를 tick 0으로 둔다. -6 tick(07:57:00Z)에 공급사에 release r0=ABCD가 수신되고, -4 tick(07:58:00Z)에 commit하며, -1 tick(07:59:30Z)에 변경된 소비열이 조립 지점에만 알려진다고 정의한다. 공급사는 r0 그대로 부품을 공급한다. 이 시각들은 **합성 timestamp**다. 실제 시작 예정 h=4틱(2분)은 예제의 임의 설정이다. 순번 변경이 있는 경우 1개의 외생 disruption으로 정의한다. 순서 변경 후 전체 target은 evaluator의 입력일 뿐, policy는 현재 필요 unit만 읽는다.

A/B/C/D는 서로 다른 정확한 부품 ID이자 각각 하나의 variant; footprint 2/1/1/2 m², A_limit=3 m², 4개 전량은 tick 0에 별도의 upstream staging에 준비되어 있다. normal staging->rack 적재/일반 pick은 시간 무시, rack은 front부터 FIFO 적재. 허용 접근 깊이 r: 앞 r개까지만 즉시 선택할 수 있다. 정상 접근이 불가능하면 양쪽 정책에서 동일한 비상 인출 규칙(해당 부품을 rack 또는 staging에서 직접 장착 위치에 전달; 2틱 소요)으로 해결한다. 비상 인출은 정상 rack 용량 밖의 별도 기능이며 실제 작업 가능성과 시간은 미확인이다. 모든 부품은 원천 staging/rack 중 한 곳에서만 제거된다. 생산 cycle은 2틱=1분. 라인에 다른 장애는 없다.

- B0: B=1, r=1(기본 FIFO).
- B1: B=2, r=1(용량만 확대).
- P: B=2, r=2(접근 허용도 확대).
- C: B=3, r=2(더 큰 nominal slot 용량이 실제 면적에서 이득이 있는지 검사).

calibration에 정상 ABCD와 변경 BACD만 사용한다. 두 경우 OOS=0, LM=0을 요구하는 최소 slot 수를 선택하면 P가 선택된다. BCAD는 선택에 넣지 않는 별도 held-out 사례, DABC는 사후 조정 금지 stress 반례다. 실제 독립 랜덤 표본이 아니라 선언된 서로 다른 교란 유형이라는 의미의 held-out이다.

### 6.2 실행 코드

아래 코드를 Python 3로 그대로 실행하면 별도 패키지 없이 표의 OOS와 분이 나온다. 코드에는 tick과 rack trace도 포함된다. 이 예제는 전체 실제 시각 원장을 읽는 구현이 아니며, 위 timestamp 계약에서 이미 commit된 release=ABCD와 현재 요구 순서만 추출한 최소 상태 시험이다.

```python
area = {'A': 2, 'B': 1, 'C': 1, 'D': 2}

def replay(target, B, r, A=3):
    upstream = list('ABCD')
    rack = []
    lost = oos = 0
    tick = 0
    trace = []
    for need in target:
        while (upstream and len(rack) < B and
               sum(area[x] for x in rack) + area[upstream[0]] <= A):
            rack.append(upstream.pop(0))
        pre = ''.join(rack)
        missed = need not in rack[:r]
        if missed:
            oos += 1
            lost += 2
            tick += 2
            (rack if need in rack else upstream).remove(need)
        else:
            rack.remove(need)
        trace.append((need, pre, int(missed), tick))
        tick += 2
        assert sum(area[x] for x in rack) <= A
        assert len(rack) <= B
    assert not upstream and not rack
    return oos, lost / 2, trace

cases = [('normal', 'ABCD'), ('train', 'BACD'),
         ('holdout', 'BCAD'), ('stress', 'DABC')]
for name, target in cases:
    for B, r in [(1, 1), (2, 1), (2, 2), (3, 2)]:
        oos, minutes, trace = replay(target, B, r)
        print(name, B, r, oos, minutes, trace)
```

### 6.3 실제 실행 결과

표 셀은 (OOS 부품 개수, 잃은 라인 분). 변경 사례는 각 1건의 disruption이므로 그대로 per-disruption 값이다. 정상 사례 분모는 0이므로 아래 0은 raw count와 raw lost minutes이지 0/0 비율이 아니다.

| case / 실제 소비열 | B0: 1/1 | B1: 2/1 | P: 2/2 | C: 3/2 |
|---|---:|---:|---:|---:|
| normal ABCD | 0, 0.0 | 0, 0.0 | 0, 0.0 | 0, 0.0 |
| train BACD | 1, 1.0 | 1, 1.0 | 0, 0.0 | 0, 0.0 |
| holdout BCAD | 2, 2.0 | 2, 2.0 | 0, 0.0 | 0, 0.0 |
| stress DABC | 1, 1.0 | 1, 1.0 | 1, 1.0 | 1, 1.0 |

해석: 같은 3 m²에서 nominal slot을 늘려도 FIFO만 허용하면 효과가 없었다. r=2를 허용했을 때 held-out에서 2분이 줄었지만, D가 맨 앞으로 당겨지면 D가 정상 접근 범위 및 공간에 들어오지 않아 P도 개선하지 못했다. 즉 **크기 자체보다 접근 규칙과 부품 면적이 결합된 제약**임을 작은 반례로 확인했다. 이 결과는 내부 모델 검증용이며 실물 재배열의 비용이나 노동 안전성을 보장하지 않는다. P의 장점을 만들어내는 2틱 비상 인출 및 무료 normal pick 가정은 반드시 실제 작업시간 측정과 교체해야 한다. 대규모 실제 교란 분포, 외부 공개 패키지에 대한 성능 검증, 통계적 신뢰구간은 not found/미실행.

### 6.4 실제 TAKT 실험으로 확장

1. 기존 기준판의 물리 수량·비용·정시율을 바꾸지 않는 계측 버전을 먼저 확인한다. 이후 JIS mode만 명시적으로 활성화해 unit ID와 소비 접근 규칙을 적용한다. 기존 (plant,item) 총량과 상세 unit 수량 합계는 일치해야 한다.
2. 같은 baseline seed, board, release 및 외생 disruption trace를 가진 팔을 구성한다. 정책별 RNG 호출 순서가 바뀌어도 외생 사건 trace가 달라지지 않도록 stream을 분리하거나 사전 생성한다. endogenous 생산순서/차단은 각 정책 결과이지 강제로 동일하게 고정할 대상이 아니다.
3. 팔 B0(현재 가능한 기준), B1(용량만), B2(같은 물리공간에서 접근 규칙만), P(공동 최적화), 그리고 offline oracle(별도 상한)로 원인을 분리한다. 실제 현재 rack 설정이 아직 없다면 B0는 가상 reference임을 표기한다.
4. 시드 집합 전체를 분리해 B를 calibration에서만 정한다. Leipzig held-out 전체 run을 1차 평가하고 다른 board 전체를 별도 site-transfer 시험으로 사용한다. 모든 board가 합성이므로 외부 현장 검증을 주장하지 않는다.
5. paired 지표 차이를 run 단위로 계산한다. 예:

$$
\Delta_s=M_{P,s}-M_{B0,s},\quad
\bar\Delta=\frac{1}{n}\sum_s\Delta_s,\quad
SE=\frac{\sqrt{\sum_s(\Delta_s-\bar\Delta)^2/(n-1)}}{\sqrt n}.
$$

M은 OOS/사건 또는 LM/사건, n은 독립 seed pair 수(n>1). 음수가 개선. 분모 0 run은 사전 처리 규칙을 두고 무교란 결과와 함께 공개한다. 사건별 합산과 run별 평균을 함께 표시하되 시드 내부 상관 때문에 개별 차량을 독립 표본으로 간주하지 않는다. 구간 추정은 pair 단위 bootstrap 또는 사전 정한 paired CI를 사용한다. 비용·OTIF의 허용 마진은 프로젝트의 기존 판정 계약을 따른다.

6. 반증: 실제 허용 A/R/H에서 held-out LM 개선을 입증하지 못하면 채택을 보류하고, 개선이 없거나 악화되는 결과가 재현되면 해당 sizing 방법을 기각한다. OOS만 감소하고 line-minutes가 개선되지 않는 경우도 경제/생산 목표 실패다. 공간 위반, 추가 blocked order, 법규 위반, 미종료 지각 비용 은폐가 있는 경우 채택하지 않는다. 통계적으로 불확실하다는 것과 효과 없음이 입증되었다는 것을 구별한다. stress DABC처럼 가정 범위 밖에서 실패할 수 있다는 반례를 결과에 남긴다.

## 7. 재현 패키지 인수 및 증거 승격 규칙

이 보고서는 저장소에 파일 하나만 추가하므로 별도의 원자료나 코드를 커밋하지 않는다. 실제 구현 시 다음 manifest를 권한다(설계 제안).

| manifest 키 | 의미 |
|---|---|
| source_url, doi, release, retrieved_at, sha256 | 원본 식별 및 변경 감지 |
| rights, rights_scope, redistribution_allowed | 데이터/코드 권리 별도; 불명확하면 승인 대기 |
| observed_or_synthetic, transformation_version | 원천 실측/가공/합성 구별 |
| instance_id, source_split, disruption_seed, stream_id | calibration/holdout/stress 누출 방지 |
| tick_seconds, time_zone, timestamp_resolution | 시간 단위 및 rounding |
| variant_unit, footprint_unit, rack_access, emergency_rule | 물리 제약과 비교 가능한 상태 |
| ledger_version, metric_version, horizon, censored_counts | 결과 판정 가능성 |
| solver_name, solver_version, status, runtime, bound | 정확해/휴리스틱/미해결 구별 |

우선순위: (i) CSPLib 10대 및 본 문서의 toy를 회귀시험으로, (ii) Hamburg/Sun으로 알고리즘 스트레스, (iii) ALFP의 공간 제약 및 출력으로 정적 비교, (iv) OCEL로 식별자와 이벤트 연결, (v) 정식 권한을 받은 OEM 원자료로 외부 현장 보정. 라이선스가 명확한 원본과 생성 변환은 별도 디렉터리에 보존하고, Ford 및 Renault처럼 권리가 제한된 자료는 링크와 자체 작성 fixture만 관리한다. 파일 hash가 달라지면 기존 검증 판정을 자동 승계하지 않는다. 공개 benchmark를 통과했다고 E0 수준으로 승격하지 않는다.

이번 검색에서 not found인 것: 대상 공장별 dated sequence/release 원장, 양자 연결 데이터를 공개한 JIS 대회, 실측 순서 교란별 lost line minutes 및 out-of-sequence parts가 함께 있는 dataset, 공개 variant footprint·실제 rack 접근·수정 한계가 연결된 dataset, 보편적 buffer slot 수/라인 분/교란 범위, Hamburg ZIP 및 Sun 코드의 명시적 재배포 조건. 검색 대상은 car sequencing/resequencing, assembly line feeding, public automotive OEM datasets, supplier broadcast/ILVS, event logs 및 구현 도구였다. 웹 응답의 접근 한계가 있었으므로 부재 증명으로 해석하지 않는다.

## 8. 이 시각이 우리 경우에 바꾸는 것 → 근거

| 변경 권고 | 지원 출처 |
|---|---|
| 실제 release와 실제 조립 순서의 시간 이력을 별도 수집; forecast/lock-in/actual call-off를 하나로 합치지 않음 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| 차량 옵션 제약의 공개 회귀시험을 도입하되 누락 p/q 사례는 격리 | https://www.csplib.org/Problems/prob001/data/ ; https://github.com/csplib/csplib/issues/220 ; https://github.com/MiniZinc/minizinc-benchmarks/blob/master/carseq/carseq.mzn |
| 단일 교란 유형이 아니라 온라인 접근·인스턴스 난이도·held-out 교란을 분리 검증 | https://www.bwl.uni-hamburg.de/or/forschung/online-sequencing.html ; https://doi.org/10.1007/s10479-022-04860-8 |
| nominal slot 수와 실제 부품 공간을 독립적으로 검증하고 입력/출력 공개 ALFP로 확인 | https://doi.org/10.17632/tjfdttxvd5.1 ; https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY |
| 재고 수량 단일값에서 객체 identity·rack·조립 이벤트 연결로 확장; 단독 차단시간의 중복 합산 방지 | https://www.ocel-standard.org/ ; https://zenodo.org/records/18373888 ; https://zenodo.org/records/13638681 |
| 독립적인 제약 검증기와 DES의 접근 규칙을 따로 시험; 오프라인 oracle과 실시간 정책을 구분 | https://developers.google.com/optimization/cp/cp_solver ; https://simpy.readthedocs.io/en/latest/api_reference/simpy.resources.html |
| 공개 소스·공개 데이터·허가된 재배포를 구별; 실측 원장 확보 전 실제 OEM 버퍼 크기 주장은 보류 | https://github.com/yuansuny/CSP ; https://roadef.org/challenge/2005/en/sujet.php ; https://doi.org/10.1007/s10696-021-09430-x |
