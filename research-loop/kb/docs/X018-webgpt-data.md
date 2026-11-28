---
id: X018-webgpt-data
question_id: X018
domain: dispatch-loading
source: webgpt-data
title: 최악 지연 보장과 서비스 곡선
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #18 — 경험적으로 정한 최대대기 규칙이 아니라 보장 가능한 최소 운송 서비스와 불가능한 조건을 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X018 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X018 연구보고서 — 결정론적 네트워크 계산법의 운송 보증을 검증할 공개 증거와 재현 시험

작성일: 2026-11-28 (KST). 관점: 공개 데이터, 벤치마크 인스턴스, 공개 코드, 재현 패키지, 경진대회. Deep Research 미사용.

## 0. 결론 및 선행 보고서와의 차이

선행 일반 조사 [X018/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md)를 GitHub에서 실제로 읽었다(읽은 파일 blob SHA b98d04e4ed309c24c8108cf865671544b67475e3). 이 보고서는 그 문서의 이론·일반 문헌 리뷰를 되풀이하지 않고 **다른 사람이 같은 입력으로 계산 결과를 다시 얻고, 실제 운송판에서 그 입력의 타당성을 반증할 수 있는 증거 묶음**을 찾는다. 선행 보고서의 303개 FIFO 추적 및 별도 비FIFO 추적 대신, 이번에는 작은 정수 격자의 제한된 입력 공간을 전수 열거하여 사건 경계의 off-by-one 오류와 정수 계단 곡선의 이점을 검증했다.

**조건부 채택: DNC(Deterministic Network Calculus)는 최대 대기 가드의 교체품이 아니라, 가드 또는 배차 정책의 최소 서비스 보증을 독립 검산하는 층으로 먼저 채택할 만하다.** 현실 자동차 부품 운송에서 해당 보증까지 확립했다는 공개 사례는 not found. 적재, 차량-트레일러 분리, 법정 운행, 수요 및 서비스 하한의 네 검증 문제를 한꺼번에 해결하는 공개 데이터도 not found.

| 증거 묶음 | 가장 유용한 자료 | 이번 조사로 달라진 것 |
|---|---|---|
| 수학적 계산기 검산 | Saihu, Panco, NetCalBounds, NCorg DNC 실험 저장소, Nancy-Playground 평가 아티팩트 | 서로 다른 분석 방법의 입력/출력 비교; 특정 버전과 파일 확보 가능 |
| 물리적 서비스 기회 | Krebs–Ehmke 축하중 데이터, Çalık 등 다중 정차 적재물 고정 데이터, Leloup 등 집하·시간창·3D 적재 데이터 | 차량 대수에서 보증량을 추정하지 않고 경유점별 실제 적재 가능성을 검증 |
| 차량/트레일러/기사 일정 | Drexl의 분리형 트레일러 사례, Goel 운전자 일정 데이터 | 결합·분리와 휴식 중단의 서비스 기회 차감을 따로 테스트 |
| 비교 평가 | DIMACS VRPTW Controller 및 Amazon 연구 경진대회 | feasibility 검사와 실행시간 기록의 독립화; 관측 분포와 하드 보증 구분 |
| 자체 반증 | §6의 정수 이산 전수시험 10,494개 추적 | 정상 최대 8슬롯, 허용 누락 13슬롯, 중단 포함 15슬롯; 잘못된 사건 경계 곡선의 서비스 하한 반례 발견 |

마지막 행은 이번에 실행한 독립적인 합성 실험이지 자동차 공장 실측이 아니다. 출처는 §6 전체 코드 및 출력. 나머지 출처와 라이선스는 아래 항목마다 표시한다.

## 1. 연구 절차·검증 계약

### 1.1 범위와 근거 등급

- 내부 프로젝트 자료 00-PROJECT-BRIEF.md의 30초 틱, 외부 수요, 작지, 장부 및 법적 제약을 전제로 한다. 내부 자료의 독립 공개 URL은 not found. 기존 보고서와 프로젝트 내부 수치는 아직 프로젝트 판정 및 독립 검증 전이다.
- **확립:** 도착·서비스 곡선 정리, 그 정리의 명시 조건 아래 증명 가능한 상한. 참고: Jean-Yves Le Boudec, Patrick Thiran (2001), Network Calculus, Springer LNCS 2050, 저자 공식 자료 https://leboudec.github.io/netcal/ .
- **재현 가능 자료:** 공식 저장소에서 실제 파일·메타데이터·라이선스가 확인된 경우. 데이터 파일의 공개와 독립 실행 성공은 별개로 기록한다.
- **통상 방법:** 여러 방법의 계산기 교차 비교, 합성 인스턴스 검산, 경로 해의 독립 feasibility checker 등. 특정 사례의 공개 구현을 근거로 삼으며 업계 보급률을 주장하지 않는다.
- **제한/반증:** 논문이 보여 준 특정 가정의 실패, 저장소 README에 명시한 결함 또는 제한, 이번 시험의 직접 반례. 데이터의 구성 제한을 실제 소프트웨어 버그라고 부르지 않는다.
- **제안/합성:** TAKT 적용 스키마, 시험 기준 및 직접 만든 인스턴스. 외부 실측값으로 간주하지 않는다.
- **not found:** 이 조사에서 확보하지 못한 데이터, 파일 수, 라이선스, 실측 결과 또는 검증 기록. 존재하지 않는다고 단정하지 않는다.

검색 및 읽기: 사용자 지정 3개 시드, ECRTS 공식 학회/아티팩트, GitHub 원 저장소 및 출판사 코드 보존본, Mendeley Data, 대학 데이터 저장소, DIMACS 공식 규칙/Controller, 원저자 데이터 페이지, Amazon AWS Registry 및 논문 출판사. ECRTS 2026 지정 HTML 직접 열기는 cache miss였으나 동일 URL 검색 색인과 공식 학회 목록을 확인했고 GitHub 플러그인으로 논문 실험 저장소의 README, 라이선스, 실제 디렉터리를 읽었다. Mendeley의 2024·2026 Leloup 데이터 페이지 직접 열기는 cache miss였고 메타데이터 검색 색인에서 제공 항목을 확인했다. ZIP 및 실제 인스턴스 전체를 내려받아 파싱하거나 외부 계산기들을 설치·실행하지 않았다. 수치 실험은 자체 Python 코드만 실행했다. 이 제한은 재현 완료라고 주장하지 않기 위한 것이다.

시드 확인:
1. Le Boudec & Thiran 교과서/튜토리얼/소스 파일 페이지 및 비상업적 이용 라이선스 확인: https://leboudec.github.io/netcal/ .
2. Wlad Pesotsky, Eric Hermsen, Steffen Bondorf (2026), Automated and Precise Deterministic NetCal Calculations from Models to Bounds, 38th ECRTS, LIPIcs 375, 6:1–6:19: https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html ; 공식 학회 목록 https://drops.dagstuhl.de/entities/volume/LIPIcs-volume-375 .
3. Ludovic Thomas, Jean-Yves Le Boudec (2023), Network-Calculus Service Curves of the Interleaved Regulator, ITC-35, https://doi.org/10.1109/ITC-3560063.2023.10555847 ; arXiv v2 https://arxiv.org/abs/2305.18036 (초록 및 서지 확인). 확장판 Performance Evaluation (2024), https://doi.org/10.1016/j.peva.2024.102443 .

### 1.2 어떤 시험이 어떤 질문에 답하는가

| 층 | 입력 | 기대 출력 | 실패하면 |
|---|---|---|---|
| E0 수학 | 고정된 alpha, beta, 시간·수량 단위 | 정확한 convolution, 수평/수직 차이 | 계산기 오류 또는 잘못된 모델 표현 |
| E1 스케줄 | 예약 시각, 도착 상한, 중단 제약 | 모든 허용 창의 서비스 하한 | 자원 계약 성립 실패 |
| E2 물리 | 화물 규격, 적재 배치, 트랙터/트레일러 제원, 정차 | 각 정차 후 적재·축하중·접근 가능 | 해당 완료 기회를 서비스에서 제거 |
| E3 법과 일정 | 기사 운전/작업/휴식 상태, 시간창·도크 | 합법적인 일정과 최악 완료 간격 | 예약 무효 또는 재계획 |
| E4 전체 정책 | 기존 외부 수요, 초기 상태, 시드, 장부 | 정시율·비용·미결·법 위반·인증률 | 경제적 또는 운영상 채택 실패 |

이는 제안하는 검증 분해다. E0 합격이 E1–E4 합격을 의미하지 않는다. 공개 자료는 주로 E0와 E2–E3의 일부를 제공한다. 특히 E1의 미래 중단 계약과 E4의 실제 자동차 제조 부품 운송 원시 추적은 not found.

## 2. 재사용할 수학 인터페이스와 정답 정의

정의 및 정리의 출처는 Le Boudec & Thiran (2001), 위 공식 교과서 https://leboudec.github.io/netcal/latex/netCalBook.pdf 및 Pesotsky et al. (2026), ECRTS https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 . 아래의 게임 매핑과 측정 계약은 본 연구의 제안이다.

### 2.1 공통 데이터 형식

한 방향, 같은 자격, 같은 완료 단위를 갖는 흐름 f만 묶는다. U는 검증 가능한 동질 운송 단위(예: 같은 규격의 팔레트 한 개)이고, t는 틱 또는 분이며 한 계산에서는 단위를 통일한다.

| 필드/기호 | 정의 | 단위 |
|---|---|---|
| A_f(t) | t까지 외부에 공개된 운송 요청량(원래 release 기준) | U |
| D_{f,i}(t) | 단계 i에서 실제 인도 완료된 누적량 | U |
| A_{f,i} | 1단계에는 A_f, 이후에는 이전 단계 완료 D_{f,i-1} | U |
| a_j, c_j | 화물 j의 요청 공개 시점과 실제 완료 시점 | tick |
| q_j | 해당 화물 작업량 | U |
| b,r | 허용 버스트량, 지속 도착률 | U, U/tick |
| R_i,T_i | 단계별 보증 서비스율 및 지연 절편 | U/tick, tick |
| C_i(s,t) | [s,t] 안에서 검증된 완료 기회의 누적 용량 | U |
| B(t) | A(t)-D(t), 미완료 총량 | U |
| w(t) | 누적량의 가상 지연 | tick |
| d_j | c_j-a_j, 개별 화물 지연 | tick |

도착 포락선은 모든 허용 창에서

$$A_f(t)-A_f(s)\le \alpha_f(t-s),\qquad \alpha_f(u)=b+ru\;(u>0),\;\alpha_f(0)=0.$$

서비스 계약은

$$D_i(t)\ge (A_i\otimes \beta_i)(t),\quad(f\otimes g)(t)=\inf_{0\le s\le t}[f(s)+g(t-s)].$$

strict 서비스는 계속 backlog가 있는 구간에 대해 완료 증가량이 적어도 beta라는 더 강한 조건이다. 서비스 기회 C는 기사·트랙터·트레일러·적재·도크를 모두 검증한 뒤에만 만든다. GPS 이동 중량, 예약 시도 횟수, 명목 차량 용량은 완료량이 아니다.

직렬로 동일 U가 보존되고 각 단계가 해당 흐름에 대해 일반 서비스 곡선을 제공하면

$$\beta_{\rm path}=\beta_1\otimes\beta_2\otimes\cdots\otimes\beta_m.$$

$$\beta_i(u)=R_i[u-T_i]_+,\quad \beta_{\rm path}(u)=\min_i R_i\,[u-\sum_iT_i]_+.$$

$$B_{\max}=\sup_{u\ge0}[\alpha(u)-\beta_{\rm path}(u)],\qquad d_{\max}=\sup_{u\ge0}\inf\{v\ge0:\alpha(u)\le\beta_{\rm path}(u+v)\}.$$

여기서 [x]_+=max(x,0). affine 곡선에서 R=min R_i>0, r≤R이면

$$B_{\max}=b+rT,\qquad d_{\max}=T+b/R,\qquad T=\sum_iT_i.$$

가상 지연의 상한을 개별 화물 d_j에 적용할 때는 FIFO 또는 별도의 순서/공정성 증명이 필요하다. 수량별 물리 화물의 대응이 혼합 재고에서 사라지면, FIFO 추적 근거가 없는 구간으로 취급한다. 출처: https://leboudec.github.io/netcal/ ; https://arxiv.org/abs/2305.18036 .

공유 자원에서 전체 strict service beta_0와 경쟁 흐름 도착 상한 alpha_x가 확보되고 해당 blind multiplexing 잔여 서비스 정리의 조건을 충족할 때, 단조 하한으로 처리할 수 있는 대표 후보는

$$\beta_f(u)=[\beta_0(u)-\alpha_x(u)]_+.$$

특히 beta_0=R_0[u-T_0]_+, alpha_x=b_x+r_xu이면 R_0>r_x일 때

$$R_f=R_0-r_x,\qquad T_f=(R_0T_0+b_x)/(R_0-r_x).$$

이 식은 위 조건 아래의 보수적 추상화이며, 상류와 조립이 동일 트럭을 두 번 예약할 수 있는 물류 상황에 독립 자원으로 복제해서는 안 된다. 공유 여부를 예약 충돌 검사 및 시간 분할로 먼저 해결한다. 합법적인 완료 기회 간격이 무한하거나 경쟁 수요율/초과량이 제한되지 않으면 양의 하한은 not found(해당 계약에서 미인증). r>R이면 일반 affine 하한만으로는 유한 무한시간 지연 보증을 만들 수 없다. 고정된 유한 horizon의 총량 상한으로 유한한 값을 구할 수는 있으나 종료 후의 완료 서비스까지 보장되어야 한다. 이론 출처: https://leboudec.github.io/netcal/latex/netCalBook.pdf .

### 2.2 사전에 아는 중단의 처리

제안 모델: 한 완료 기회가 최소 q U를 처리하고, 언제 backlog가 생겨도 다음 완료까지의 최악 간격 g tick을 증명했으며, 기간 중 중단 총량 L tick이 미리 계약되어 있다면 계단 곡선 후보는 q floor([u-L-e]_+/g)이다. e는 사건 경계·비선점 및 첫 기회에 대한 추가 보수 여유이며, §6에서 e=1슬롯이 필요한 반례가 나온다. 이를 임의의 물류 과정에 증명 없이 그대로 쓰지 않는다. 비선점 잔여 작업, 공차 이동, 휴식, 교대, 고장, 충전, 도크 대기, 적재 불가를 각각 실제 기회 달력에서 차감한다. 이미 g에 포함한 중단을 L로 중복 차감하지 않는다. 중단 발생 횟수 또는 누적 시간에 상한이 없으면 계약 미인증으로 처리한다.

계획시 공개할 정보: 수요 발생 규칙, 출고 가용 범위, 기사·트랙터·트레일러·도크 예약, 중단 계약, 차량 교환 허용 범위. 배차 시점에는 실제 현 상태 및 지금까지 공개된 수요만 사용. 미래에 관측될 실제 이동·수리 시간의 사후 값을 증명의 근거로 쓰지 않는다.

EU 규칙을 포함한 실제 운전/휴식 검사는 기존 법 모듈 그대로 적용한다. 공식 법문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 미국 판 참고 공식 규정: https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations . 이 보고서의 합성 중단 길이는 법정 휴식의 대용 숫자가 아니다.

## 3. 계산기 및 재현 패키지 — 공개 증거 카탈로그

일반 보고서에 이미 있는 DNC와 Nancy 자체는 새 이론 항목으로 반복하지 않고, 라이선스·버전·데이터 경로·재현 산출물의 새 확인 사항을 중심으로 기록한다. Panco, Saihu, NetCalBounds 및 DNC_experiments의 독립 자료가 이번 주요 추가다.

### 3.1 카탈로그

| ID / 자료 / 서지 | 얻는 방법·라이선스·확인 규모 | 검증할 수 있는 것 | 결함 또는 한계 |
|---|---|---|---|
| N1 Saihu, Chun-Tso Tsai 외, 2024, SoftwareX 27, 101882 (DOI 아래). 원 저장소 README의 저자/지도자 표기와 논문 최종 저자 목록은 구분 | https://github.com/adfeel220/Saihu-TSN-Analysis-Tool-Integration 또는 출판사 보존본 https://github.com/ElsevierSoftwareX/SOFTX-D-23-00374 ; 원 저장소 LICENSE.txt를 플러그인으로 확인: MIT, 2023 Chun-Tso Tsai. README에 4개 실행 계열(Linear TFA, DNC, xTFA, Panco), 논문은 주요 3개 도구/6개 분석 방법으로 설명. 예제 JSON/XML 및 보고서, 3종 생성 토폴로지. 총 바이너리 크기/테스트 수 not found | 같은 네트워크 입력으로 복수 분석 결과·형식 검증. 경로/큐 의미 변환과 단위 오류 탐지 | 일부 방법은 lp_solve, Java JDK 16, CPLEX 등 의존성; README와 논문에서 도구 수의 표현 범위가 다름. 각 백엔드 라이선스는 별도. 물류 서비스 계약·실제 지연 관측 검증 불가. 문서화된 추가 버그 not found |
| N2 Panco, Anne Bouillard (2022), Trade-off between accuracy and tractability of Network Calculus in FIFO networks, Performance Evaluation 153, 102250 | https://github.com/anne-bou/panco ; BSD-3-Clause. Python/NumPy/lp_solve, 선택 CPLEX. examples 디렉터리 13개 항목(EDF 하위 폴더 포함, 공개 GitHub API 확인). networks 파일 364,216 bytes, testbed_comparison.ipynb 175,703 bytes, cplex_networks.ipynb 317,283 bytes | FIFO, EDF, static priority, LP 기반 상한 계산. 원 논문의 선형계획과 단순 RL 비교 | README에 fifoCplex는 안정 feed-forward 네트워크에만 유효하고 불안정 네트워크에서 오류가 날 수 있다고 명시. 오류를 지연 0으로 해석 금지. CPLEX 재배포 권한 별도. 실제 적재·시간창 검증 불가 |
| N3 NetCalBounds, Anne Bouillard, 공개 OCaml 참조 코드; 관련 논문 Bouillard & Stea, Exact Worst-Case Delay in FIFO-Multiplexing Feed-Forward Networks, IEEE/ACM ToN, 서지 연도 상세 not found | https://github.com/annebouillard/NetCalBounds ; GPL-3.0 표시, README의 네 프로그램 blindWCD.ml, fifoLB.ml, fifoUB.ml, fifoWCD.ml 및 네 텍스트 예제. 제공 network.txt의 예시 6서버/7흐름 | 정확·상·하 지연 LP/MILP 교차 비교, blind tandem | README의 샘플 흐름 번호에 6이 중복되어 보임(텍스트 예제 확인; 실제 파서 허용 여부 미실행). fifoUB 제약 수 지수 증가, fifoLB 다항 제약의 하한. OCaml/camlp4o 및 lp_solve 구환경 필요. 실제 빌드 not found |
| N4 NCorg DNC 실험판, Pesotsky, Hermsen & Bondorf (2026), ECRTS 375, 6:1–6:19 | https://github.com/wlad-p/ECRTS2026-NCorgDNC-v3 ; GitHub 플러그인으로 README v3.0.0 스냅샷, LICENSE LGPL-2.1, 측정 코드·결과 폴더 확인. §3.2 상세 | 동일 구·신 계산 환경 비교 및 복잡 서비스 곡선의 보수성 검산 | 논문의 통신 토폴로지·단위이며 물류 변환 전용 아님. Java 실행 및 원 논문 표 수치 재현 not found |
| N5 DNC_experiments 및 DNC 본체, NetCal 조직; 예: Bruno Cattelan & Steffen Bondorf (2017), DASC | https://github.com/NetCal/DNC_experiments ; https://github.com/NetCal/DNC ; 각각 LGPL-2.1 표시/라이선스 확인. experiments README는 논문별 실행 클래스·BibTeX·결과·서버/장치 그래프를 포함, v2.5.0 코드 재구조화 의존 명시. 공개 릴리스 v2.6.1 (2020-05-11). 인스턴스 총수 not found | 논문별 기존 그래프·결과 회귀시험, 동일 모델 그래프 변환 | 버전 의존성; 2026 v3.0.0과 무조건 호환된다고 보지 않는다. 그래프별 가정·출처 별도 확인. 실제 고장 달력 검증 불가 |
| N6 Nancy-Playground 평가 아티팩트, Raffaele Zippo & Giovanni Stea (2026), DARTS 12(2), 6:1–6:5, ECRTS 동반 논문 5:1–5:16 | https://doi.org/10.4230/DARTS.12.2.6 ; https://drops.dagstuhl.de/entities/document/10.4230/DARTS.12.2.6 ; ZIP 288 kB, MD5 4eaca52b4e28d662dbfbc390a559a4ab, playground v1.0.8, 동반 설명 PDF 0.61 MB/5쪽. 논문·아티팩트 설명 CC BY 4.0, 코드 MIT 공식 보존본 https://doi.org/10.4230/artifacts.25795 | 스크립트와 테스트/coverage, 실행시간 표 6/7 재현. 계단·UPP 및 정수 유리수 계산 독립 구현 | DNC 계산 언어이며 차량 제원/경로 의미 검증 불가. 의존성 라이선스 별도. 이번에 다운로드·실행 not found |
| N7 교과서와 강의 자료, Le Boudec & Thiran (2001), Springer LNCS 2050 | https://leboudec.github.io/netcal/ ; PDF, 소스, 다수 튜토리얼(2019 등). 사이트에 Attribution-NonCommercial-Sharealike 표시. 페이지 수/압축 크기 not found | 손계산 정답, 정의·기호·단위 리뷰 | 비상업적 이용 조건, 배포 라이선스와 정리의 독립 구현을 구분. 물류 원자료가 아니다 |

N1 출판사 DOI와 코드 문서: https://doi.org/10.1016/j.softx.2024.101882 ; https://www.sciencedirect.com/science/article/pii/S2352711024002528 ; https://github.com/adfeel220/Saihu-TSN-Analysis-Tool-Integration/blob/main/LICENSE.txt . 논문은 별도 데이터 사용 없음이라고 명시한다. N2: https://doi.org/10.1016/j.peva.2021.102250 ; https://github.com/anne-bou/panco/tree/main/examples . N3: https://github.com/annebouillard/NetCalBounds ; 저자 관련 공개본 https://www.di.ens.fr/~bouillard/Publis/TNET-14.pdf (이번 조사에서는 코드와 README를 우선). N4: https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 . N5의 해당 DASC 논문 https://ieeexplore.ieee.org/document/8102106/ ; 기능 테스트 별도 저장소 https://github.com/NetCal/DNC_func_tests (이번 조사에서 파일 총수 및 별도 라이선스 확인 not found). N6 동반 논문 https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 ; https://github.com/rzippo/nancy-playground .

**주의:** 공개 리포지터리 자체의 MIT/BSD/LGPL/GPL 라이선스가 함께 사용하는 상용 해석기 및 원본 인스턴스의 권리까지 자동 부여하지 않는다. 라이선스 원문과 데이터별 권리 검토는 채택 전 별도 작업으로 둔다.

### 3.2 실제 확인된 2026 NCorg DNC 재현 디렉터리

기존 일반 보고서에서는 직접 열기 실패로 기록된 실험 패키지를 이번에는 GitHub 플러그인으로 읽을 수 있었다. 아래는 README 및 GitHub contents 응답에서 확인한 파일 목록이다. 단순 논문이 제시한 링크를 재인용한 것이 아니다.

- 루트 README의 blob SHA 30c5a05d101480318f31a17b8e385d4587912273. v3.0.0 스냅샷이라 명시. LICENSE blob SHA 8000a6faacf471c537530805ab29523c7732e11a, LGPL 2.1 전문 시작부 확인. 출처 https://github.com/wlad-p/ECRTS2026-NCorgDNC-v3 .
- src/main/java/org/networkcalculus/dnc/measurements/ : Measurements1,2,3,32,5,6,7,9 (8개 번호별 클래스), MeasurementsAll, AbstractNetworkMeasurementTime, 하위 comparison, networks, results.
- networks/ : Network1,2,3,32,5,6,7,9 및 NetworkParser. 예를 들어 Network3.java 97,437 bytes, Network32.java 105,197 bytes.
- results/ : delay 및 time 하위 디렉터리. comparison/ : CompareDelay.java, delay/, eval.svg(31,262 bytes), table-to-graph-delay-comparison.py(1,104 bytes).
- 루트 pom.xml 19,210 bytes, target/classes와 surefire-reports 폴더도 목록에서 확인. 그 폴더가 있다는 것만으로 테스트 통과를 추론하지 않는다.

디렉터리의 원본 URL: https://api.github.com/repos/wlad-p/ECRTS2026-NCorgDNC-v3/contents/src/main/java/org/networkcalculus/dnc/measurements ; https://api.github.com/repos/wlad-p/ECRTS2026-NCorgDNC-v3/contents/src/main/java/org/networkcalculus/dnc/measurements/networks ; https://api.github.com/repos/wlad-p/ECRTS2026-NCorgDNC-v3/contents/src/main/java/org/networkcalculus/dnc/measurements/results ; https://api.github.com/repos/wlad-p/ECRTS2026-NCorgDNC-v3/contents/src/main/java/org/networkcalculus/dnc/measurements/comparison .

재현 절차 제안: 고정 commit을 체크아웃하고 Java/Maven·의존 버전과 하드웨어를 기록한다. README가 안내하는 demos 및 MeasurementsAll 등 진입점을 소스에서 검토, 원 결과 폴더를 덮어쓰지 말고 별도 실행 결과를 남긴다. 같은 네트워크, 같은 alpha/beta, 같은 분석 방법에서만 구·신 도구를 비교한다. 논문에 보고된 복잡 곡선의 상한 개선은 실제 운송 지연 감소가 아니다. 전체 시간·지연 파일의 값 파싱 및 표 재현은 not found. 원 논문이 발표한 8개 네트워크 계열과 파일명이 서로 어떻게 매핑되는지도 실행 전 확인해야 한다(번호가 연속이 아니다).

### 3.3 계산 방법 교차 검산, 실행 비용 및 음성 결과

Saihu 원 저장소 README는 예제 파일 및 보고서, interleaved tandem/ring/mesh 생성 함수를 제시한다. 예시에는 10서버 ring도 있다. 입력 XML 물리망/JSON 출력 포트망 변환이 있으므로 출력 의미 검증이 우선이다. 출처 https://github.com/ElsevierSoftwareX/SOFTX-D-23-00374 ; https://doi.org/10.1016/j.softx.2024.101882 .

| 단계 | 독립 검산 방법 | 채택 기준 |
|---|---|---|
| 단순 token bucket + RL | 프로젝트 정수/유리수 직접 계산 vs Nancy 스크립트 vs DNC | 손계산과 일치, 단위와 반올림 검사 |
| 직렬 계단형 | §6 직접 min-plus vs Nancy UPP | 정수 시점 전체 하한 및 상한의 안전 방향 검증 |
| 경쟁 흐름 FIFO/비FIFO | Panco와 NetCalBounds, NCorg DNC/Saihu | 동일 큐 규칙에 대해서만 비교; 한 방법의 안전한 더 큰 값은 오류 아님 |
| 큰 합성 그래프 | Saihu 생성 인스턴스와 NCorg DNC 실험 그래프 | 시간/메모리 증가율, 수치 오류, 실패 상태 기록 |
| 실제 운송 | 물리 검사에서 나온 기회 달력을 입력으로 재검산 | 유효 추적 하나의 위반도 허용하지 않음 |

알고리즘 비용의 독립 산출: H틱의 직접 min-plus는 정확히 (H+1)(H+2)/2개 후보항을 계산하므로 O(H²) 시간과 O(H) 결과 메모리. Leipzig 내부 가정 H=24,780이면 307,061,371개 항(한 convolution; 실제 런타임 아님). affine 직렬 R 최소·T 합은 O(m) 시간, 상수 누적 메모리. 임의 창 도착 포락선은 전수 O(H²) 대신 누적 A(t)-rt의 과거 최솟값을 유지해 O(H)에 검사할 수 있다. 온라인 후보마다 전체 O(H²)를 실행할 이유는 없다. Panco README의 불안정 FIFO CPLEX 제한, NetCalBounds README의 상한 LP 제약 수 지수 증가와 아래 정확한 최악 지연 연구는 계산 가능성의 제한이다. 출처 https://github.com/anne-bou/panco ; https://github.com/annebouillard/NetCalBounds ; https://www.di.ens.fr/~bouillard/Publis/TNET-14.pdf . 실제 TAKT 계산 비용·허용 예산은 not found.

측정 정의(제안):
- runtime_call = t_end - t_start (ms, 계산 호출별 벽시계), timeout_rate = 시간 초과 호출 수 / 전체 호출 수.
- bound_ratio = 관측 최대 지연 / 상한(둘 다 동일 범위와 시간 단위, 양의 상한만). 1 이하는 관측 위반이 없다는 뜻일 뿐 안전 증명은 아니다.
- conservatism = (상한 - 독립적으로 확인한 최악 관측값) / 상한; 독립 관측이 실제 worst-case 전체를 포괄하지 않는다면 단순 관측 여유로 표기.
- 계산기 간 서로 다른 값은 가정(큐/packetizer/arrival/strict 여부) 및 안전한 상한 알고리즘의 차이를 먼저 확인한다. 최소값을 쓰려면 각 후보가 동일한 실제 모델에 대해 유효한 상한임이 증명되어야 한다.

**최근 반증의 재현 계획:** Thomas & Le Boudec (2023 ITC-35, 2024 Performance Evaluation)은 집합 FIFO 조건을 벗어난 선행 시스템 뒤의 interleaved regulator가 무한 지연을 만들 수 있음을 보였다. 동일 계약 4개 이상 흐름에서 서비스 곡선 장기율이 흐름당 rate의 3배 이하라는 제한도 초록에 명시된다. 이는 모든 비FIFO 스케줄러가 불안정하다는 정리가 아니다. 원문 및 서지 https://arxiv.org/abs/2305.18036 ; https://doi.org/10.1016/j.peva.2024.102443 . 해당 논문의 별도 공개 실행 코드, CSV 패킷 추적, 검증 완료 아티팩트: not found. arXiv 저자 TeX 소스 링크는 존재하지만 실행 추적과 다르다. 구현 단계에서는 선행 집합 FIFO와 흐름별 FIFO만 성립하는 두 케이스를 별도 입력으로 만들고 head-of-line blocking 및 특정 화물 지연을 확인한다. 기존 보고서의 비FIFO 자체 반례가 이미 있으므로 이번에는 이를 다시 무작위로 생성하지 않고, 더 작은 이산 경계 반례를 §6에 제공한다.

## 4. 물류용 공개 데이터 — 실제 서비스 기회의 구성요소 검증

이 절 자료는 통신용 수학 계산기가 맞다고 해서 운송 서비스 계약도 맞는다는 오류를 막기 위한 것이다. 어떤 자료도 제조판의 b,r,R,T 보증값을 그대로 제공하지 않는다.

### 4.1 적재·트레일러·정차 벤치마크

| ID / 공개 자료 및 서지 | 입수·라이선스·크기 | 검증 가능 범위 | 확인된 제약 및 알려진 오류 |
|---|---|---|---|
| L1 Corinna Krebs, Jan Fabian Ehmke (2021), Instances for the Axle Weight Constraint in Combined Vehicle Routing and 3D Loading Problems, Otto-von-Guericke Universität Magdeburg 데이터 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474 . Semi-Truck_Trailer_2021.zip 241.33 KB, Gendreau_et_al_2006.zip 65.26 KB. 고객 30/60/90/120, 물품 200/400, 물품 종류 10/100. 공개 상세 페이지 확인; 명시적 데이터 라이선스 및 전체 인스턴스 수 not found | 실제 차량 제원을 이용해 보완한 3L-CVRP 축하중 검사, 세미트레일러 형상과 하중 분리 | 원 Gendreau 등 2006 인스턴스에는 축하중 정보가 없었다고 저자 데이터 페이지가 명시. 개별 정차 후 적재 검사에 활용하되 실제 기사·여행 중단·수요 계약은 제공하지 않음. 원시 ZIP 검증/데이터 오류 not found |
| L2 Hatice Çalık, Marc Juwet, Hande Yaman, Greet Vanden Berghe (2022 데이터; 2023 논문), Cargo securing under multi-drop and axle weight constraints, EJOR 307(1), 157–176 | https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.17632/4zhjc3sj8d.1 ; CC BY 4.0. Download All, 개별 txt. 예제 NII-P7C3M 7품목/3고객, 122 B. 전체 수량·압축 크기 not found | 2D 팔레트 치수(cm), 질량(kg), 고객 그룹, 하차 접근 및 고정/축하중 제약의 테스트 케이스 | 직사각형 2D, 기사 시간창·견인 연결 및 이동 시간 하드 상한 없음. 파일은 화물 데이터를 제공하고 실제 차량 허용값은 관련 논문/제원 필요. 공개 오류 목록 not found |
| L3 Emeline Leloup, Célia Paquay, Thierry Pironet, José Fernando Oliveira (2024 데이터, 2025 논문), A three-phase algorithm for the three-dimensional loading vehicle routing problem with split pickups and time windows, EJOR 323(1), 45–61 | https://data.mendeley.com/datasets/y9rf4nj7rd/1 ; https://doi.org/10.17632/y9rf4nj7rd.1 . 240개 실무 반영 합성 인스턴스, PracticalInstances 및 ResultsInstancesKrebs, ResultsPracticalInstances. 데이터 라이선스·바이트 크기 not found(페이지 직접 열기 실패) | 3D 적재, 집하 분할, 시간창, reachability, 시간대별 이동 변화, 해의 비교 | 벨기에 설문을 반영한 생성 사례이지 240개 실제 관측 운송이 아님. first-mile 소포/밴 중심. 해는 3단계 휴리스틱의 결과로, 모든 해가 최적이라고 볼 수 없음. 원시 오류 목록 not found |
| L4 Leloup, Paquay, Pironet (2026-08-28 데이터), 3L-SPVRP-TW model: codes, instances and results | https://data.mendeley.com/datasets/pt8dydr77x/1 ; https://doi.org/10.17632/pt8dydr77x.1 ; 검색 색인에서 CC BY 4.0 확인. Code, Instances, Results, Solutions. MILP/3PH/I&F별 routes, loading, schedule, with/without split, stability, reachability; 파일 수/바이트 not found | 동일 문제를 제약 on/off 및 초기 해 유무별로 검사. 정차 물리 제약을 생략한 경우의 거짓 feasible 검출 후보 | 데이터 라이선스 표시와 코드/solver의 별도 라이선스 확인 필요. 2025 인스턴스 기반이며 2026 패키지 논문 최종 서지 및 독립 빌드 not found. 별도 모델 코드 오류 목록 not found |
| L5 Michael Drexl (2021; online 2020), On the one-to-one pickup-and-delivery problem with time windows and trailers, CEJOR 29, 1115–1162 | https://link.springer.com/article/10.1007/s10100-020-00690-w ; §5 인스턴스 생성 규칙 및 결과 표. Li-Lim 원문 데이터 사이트는 논문에 명시: https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ . 100~1000 task locations, 약 50~500 tasks(6 크기 클래스). 생성 코드·완성 파일 ZIP·별도 인스턴스 라이선스 not found | 결합/분리·주차·환적·접근 제한·집하와 인도 순서, truck/trailer 별 용량. 선형 feasibility와 amortized constant-time 검산 | 트레일러는 특정 lorry에 고정 배정, 차량 무제한 생성, 주차 혼잡 없음, 이동시간/비용 고정, 전체 horizon 가용, trailer 용량은 lorry의 150% 설정. 자유로운 세미트레일러 교환이나 트랙터-트레일러 실제 축하중의 검증 자료가 아님 |
| L6 Ahmad Bassaleh (2026-06-10), Electric Truck and Trailer Routing Problem with Time Windows, Zenodo dataset | https://zenodo.org/records/20623639 ; E-TTRPTWData-main.zip 135.3 kB, MD5 933e962c50fa793f73bd89a105959bf2. 권리란 저자 copyright 표시, 명시적 재이용 라이선스 not found. 총 인스턴스 수 not found | 고객 접근 종류, 시간창, 서비스 시간, truck/trailer 별 용량 및 비용, 에너지 자원/충전 | 동종 전기 차량, 상수 속도, 유클리드 거리, 배터리 단순 모델. 별도 화물 3D/축하중·실제 운전자 휴식 증거 없음. 원시 검증 및 논문 게재지 not found |

L1 관련 논문: Krebs & Ehmke (2021), Axle Weights in combined Vehicle Routing and Container Loading Problems, EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 ; https://www.sciencedirect.com/science/article/pii/S2192437621000157 . 논문 초록은 각 물품 배치 이후 축하중 검사 필요성을 명시한다. L2: https://doi.org/10.1016/j.ejor.2022.08.031 ; https://www.sciencedirect.com/science/article/abs/pii/S0377221722006749 . L3–L4의 관련 논문 출판사 https://doi.org/10.1016/j.ejor.2024.12.005 ; 저자 사후 원고의 대학 저장소 https://orbi.uliege.be/handle/2268/325668 (721.46 kB, 사용자 라이선스 적용). L5 논문의 DOI https://doi.org/10.1007/s10100-020-00690-w . 모든 자료의 재배포는 실제 라이선스가 확인될 때까지 유보한다.

특히 L4는 공개 metadata에 안정성/도달 가능 제약을 켠 해와 끈 해가 구분되어 있어 **검증기를 잘못 단순화했을 때 어떤 사례가 거짓 합격하는가**를 설계하기에 좋은 후보이다. 실제로 어느 케이스가 실패하는지는 다운로드와 독립 재검증 후에만 확정 가능하다. 새로운 물리 검증 기준은 기존 TAKT 법/적재 모델에 추가 검산으로 붙이지, 원판 비교에서 제약을 완화하거나 요구를 삭제하지 않는다.

### 4.2 운전 및 비선점 시간

| ID / 자료 | 입수·크기·권리 | 검증 및 제한 |
|---|---|---|
| L7 Asvin Goel (2009), Vehicle Routing and Scheduling with Drivers' Working Hours, Transportation Science 43(1), 17–26 | https://www.telematique.eu/research/downloads/ 에서 VRTDSP_Instances.zip; DOI https://doi.org/10.1287/trsc.1070.0226 . 인스턴스 수, 크기, 재이용 라이선스 not found | Solomon 변형, 모든 시간은 분, 이동시간은 Euclidean 거리 소수 부분 절삭, 이동거리 환산은 운전시간/12라고 원저자 설명. 합법 경로와 기사 일정 검산의 입력. 최신 법률 개정 반영 여부 및 실제 게임의 기사 규칙과 동일 여부 not found |
| L8 Asvin Goel & Stefan Irnich (2017 권호; 2016 online), An Exact Method for Vehicle Routing and Truck Driver Scheduling Problems, Transportation Science 51(2), 737–754 | https://doi.org/10.1287/trsc.2016.0678 ; https://pubsonline.informs.org/doi/10.1287/trsc.2016.0678 . 논문 공개 서지/초록 확인; 별도 공개 코드/해 파일/라이선스/크기 not found | 최적해 증명 방법 참조, 기사 제약을 무시한 배차 모델과 구분. 실제 구현 비교를 위해서는 결과와 설정 파일 확보 필요 |

원저자 다운로드 페이지에는 Goel (2010), Truck Driver Scheduling in the European Union, Transportation Science 44(4), 429–441의 정오표도 있다. 참고 https://www.telematique.eu/research/downloads/ ; https://doi.org/10.1287/trsc.1100.0330 . 정오표의 구체 수정 내용은 본 조사에서 확인하지 않았으므로 데이터 오류의 원인이나 현행 법과의 차이를 단정하지 않는다. 오래된 인스턴스를 최신 법적 보증의 정답으로 쓰지 말고 당시 규칙과 현재 기존 법 엔진을 구분하여 검증한다.

### 4.3 경진대회 및 현실 관측 자료

| ID / 자료 | 입수·라이선스·규모 | 검증할 수 있는 것 | 제한 및 결함 |
|---|---|---|---|
| C1 DIMACS 12th Implementation Challenge, Vehicle Routing, VRPTW track (규칙 2021-12-01 확정, 결과 공개) | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/vrp-with-time-windows ; https://github.com/laser-ufpb/VRPTWController . Controller MIT(README 명시); 56 Solomon 100고객 인스턴스 + 300 Homberger–Gehring 200~1000고객 인스턴스. 플러그인으로 Instances/Solomon, Homberger, toy.txt 존재 확인. 데이터 각각의 별도 라이선스와 ZIP 크기 not found | 경로 시간창·용량 검사, 후보 해 유효성, CPU/시간 예산 및 해 개선 이력. CMake로 빌드, make test로 dummy solver 검산 가능 | 배달 전용 스칼라 용량/유클리드 절삭(한 자리), 운전/적재/트레일러/공정 AND 제약 없음. 경진대회 primal integral 순위는 게임 원 장부가 아니다. Controller 알려진 오류 목록 not found |
| C2 Amazon 2021 Last Mile Routing Research Challenge Dataset, Daniel Merchan, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022), Transportation Science | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://doi.org/10.1287/trsc.2022.1173 . AWS S3 익명 조회/다운로드, CC BY-NC 4.0. 2018년 5개 미국 도시권 9,184 routes: training 6,112, evaluation 3,072. 총 바이트 not found | route/stop/package 관계, 시간행렬·계획 서비스시간, 시간창, 소포 치수, 실제 정차 순서. 관측량/규모와 입력 파서 시험 | 좌표 난독화 및 ID 재생성, 갱신 없음, last-mile 배송 중심. 특정 구간의 하드 worst-case, 실제 트랙터·트레일러 축하중, 제조 외부 수요 규칙, 도크 및 법 상태 보증 없음. 상업 게임 재배포 불가(비상업 조건 검토). 원시 오류 목록 not found |
| C3 LTRSP-Benchmark, A. Abdellaoui, L. Benabbou, I. El Hallaoui, F. Aubé, M. Amazouz, Real-World, Large-Scale, Multi-Period Log Truck Routing and Scheduling: Application to Canadian Forestry (저자 저장소상 IJPR 심사 중, 출판 연도/권호 not found) | https://github.com/abdelabde/LTRSP-Benchmark ; 검색 색인에서 MIT, W01~W20 20주 JSON, Python loader, 거리 및 이동시간 행렬 확인. ZIP 크기/실제 코드 실행 not found | 공장형 다기간 집하·제재소 공급, 차량/계약자/제품 식별자의 스키마와 유입량 변화 검산 후보 | 수요·공급·용량 scaled, ID 익명화, GPS 비공개라고 README 명시. 최종 게재 검증 not found. 자동차 판의 계수로 전용 금지, 사후 자료를 하드 포락선으로 사용 금지 |

C1 결과: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/results ; https://github.com/laser-ufpb/VRPTWController . C2 데이터 공식 설명/저자: https://www.amazon.science/publications/2021-amazon-last-mile-routing-research-challenge-data-set ; https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 ; 필드 문서 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md . 공식 AWS 명령 예: aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/ . 실제 다운로드는 하지 않았다. Amazon 논문에서 훈련 6,112개 route의 평균 stops 148.0, packages 238.5라고 보고한다(분모는 훈련 route 수, 실제 인도된 U/시간의 하드 하한과 관계없음). 수치 원문 Table 2: https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 .

DIMACS와 같은 별도 검사기는 좋은 참조이지만, 그 목적함수나 리더보드를 TAKT 평가 장부로 바꾸지 않는다. 본 연구에서 독립 검사기는 **불가능한 해를 거부하는 역할**만 차용한다.

### 4.4 확률적 차량 규모 산정과 DNC의 데이터 구분

관측치에서 얻는 경험 포락선

$$\widehat\alpha(u)=\max_{0\le s\le H-u}\{A(s+u)-A(s)\}$$

은 해당 관측 집합에서만 상한이다. 관측 완료 간격의 최대값도 미래의 모든 가능한 간격에 대한 하드 상한이 아니다. 경험 위험은 예를 들어

$$\widehat p(d)=\frac{\#\{j:c_j-a_j>d\}}{n_{\rm observed}}$$

로 정의할 수 있지만, n_observed가 완료 화물만이면 미완료 화물은 별도 분모와 수로 표시해야 한다. 미완료를 지연 0으로 넣지 않는다. 이는 확률적/관측 데이터에 대한 제안 지표이고 결정론 보증의 위반율이 아니다. DNC의 모든 창·모든 허용 사건 계약은 교과서 정의 https://leboudec.github.io/netcal/latex/netCalBook.pdf 에 근거한다.

C2, C3처럼 공개 관측·가공 자료는 규모 산정, 추정 분포 및 시나리오를 설계하는 데 사용할 수 있지만 원래 연구의 모집단과 측정 경계를 기록해야 한다. 제조 부품 운송의 확률적 컨테이너 규모 결정 문헌(기존 보고서에서 이미 확인): Mark A. Turnquist & William C. Jordan (1986), Transportation Science 20(4), 227–236, https://doi.org/10.1287/trsc.20.4.227 . 해당 원시 데이터·재현 코드 및 TAKT의 다섯 지역 판에 대한 같은 조건의 실측 공개 자료는 not found. 확률적 fleet-sizing 실험과 확정적 서비스 하한 실험은 별도 결과로 기록한다.

## 5. 경유점별 검사에서 서비스 곡선으로 가는 데이터 변환

아래는 L1–L8에 대응하는 제안 스키마다. 관련 연구가 제시한 문제 범위를 넘어, 실제 트랙터-세미트레일러와 법적 제약을 추가하는 것은 본 연구 설계임을 명시한다.

| 원천 테이블 | 기본 키 | 검증해야 하는 내용 |
|---|---|---|
| Freight | load_id | commodity, kg, 치수, 방향/회전, 위치, 집하-인도, release/due, 불가 조합 |
| Tractor | tractor_id | 공차·전후축·위치·기사 및 연결 상태, 견인 호환성 |
| Trailer | trailer_id | 공차·킹핀/축군·적재 공간·현재 화물·위치, 연결 상태 |
| Stop | route_id, stop_seq | 도크, 도착·하역 시작·하역 종료, 집하·인도, 해당 정차의 제약 결과 |
| Driver | driver_id, event_tick | 운전/작업/휴식·교대 상태, 기존 법 모듈 상태 |
| Reservation | resource_id, start,end | 전용 또는 공유 자원, 최소 완료 가능 U, 경쟁 계약, 중단 상한 |
| Trace | case_id, event_seq | 계획시 알려진 정보 버전, 실제 사건, 사유, 시드, 출처 및 파서 버전 |

집하 p_h와 인도 d_h를 U로 측정하면

$$L_{h+1}=L_h+p_h-d_h,\quad 0\le L_{h+1}\le C_{\rm compatible}.$$

스칼라 용량은 필요조건일 뿐이다. 각 화물 i와 j의 3D 직교 적재는 적어도 하나의 축에서 분리되어야 한다(제안 검사: x_i+l_i≤x_j 또는 반대, y/z 동일). 모든 물품은 해당 트레일러 내부 경계에 있어야 하고 하차 대상에 대한 접근·고정·안정성을 따로 검사한다. 근거: L1 https://doi.org/10.24352/UB.OVGU-2021-023 ; L2 https://doi.org/10.1016/j.ejor.2022.08.031 ; L3/L4 https://doi.org/10.17632/pt8dydr77x.1 .

트랙터와 트레일러가 분리된 단순 정역학 검사(합성 테스트 제안): 트레일러 지지점인 킹핀 x=0 및 축군 x=l, 각 물체 질량 m_j kg 및 무게중심 x_j m에서 kg 상당 반력을 사용하면

$$M_{\rm axle}=\sum_j m_j x_j/l,\quad M_{\rm pin}=\sum_jm_j-M_{\rm axle}.$$

중력가속도 g0(m/s²)를 곱하면 N. 트레일러 자체 질량도 합에 포함한다. 트랙터 축력 계산은 전달된 M_pin과 트랙터 자체 질량/거리/연결 위치로 따로 한다. 실제 다축·동적 분포는 별도 모델이며 사용 국가별 허용 기준을 임의로 제시하지 않는다. 출처: 정역학을 적재 문제에 적용한 Krebs & Ehmke (2021) https://doi.org/10.1016/j.ejtl.2021.100043 ; 관련 데이터 L1. 정차 후 남은 물품으로 재계산해야 한다. L2/L4로 접근/안정성을 별도로 검사한다.

예를 들어 순서에 따라 내려야 할 팔레트가 다른 화물 뒤에 갇혀 있고 재적재가 금지되어 있다면, 트랙터가 제시간에 도착했어도 약속된 인도 기회를 성립했다고 기록하지 않는다. 이러한 조건을 바탕으로 각 정차에서 feasibility verdict와 이유를 별도로 저장한다. 트레일러를 분리하거나 교체할 때 화물은 트레일러에 남지만 이동 권한과 가용성은 트랙터·기사의 상태에 의존한다. Drexl의 고정 배정 가정(L5)은 이런 독립 객체 검사에 제한적 정답을 제공한다. 자유 교환까지 포함한 독립 공개 실측 정답은 not found.

### 5.1 데이터 수입시 반드시 기록할 계보 및 오류 상태

제안 manifest: source_url, source_version/DOI, acquired_at, archive_SHA256(실제 다운로드 후), license_text_url, file_path, size_bytes, parsed_rows, row_ids, units_before/after, scenario_type(observed/synthetic/derived), mapping_version, legal_rule_version, missing_fields, solver_version, expected_result_type(exact/upper/lower/feasible/observed), known_limitations.

특히 재현 자료에서 MILP의 feasible 해와 optimality 증명, lower bound와 실제 해의 objective, 휴리스틱의 best-known 해를 혼동하지 않는다. 경로 최적화 목적함수의 낮은 값이 DNC의 작은 지연 상한을 보증하지 않는다. infeasible, timeout, unbounded, parser_error, unknown을 각각 구분하고 무조건 0으로 치환하지 않는다.

## 6. 독립 전수 시험 — 정수 계단형 서비스와 사건 경계 반례

### 6.1 판 설계 및 가정

본 연구 합성 인스턴스, 외부 실측 URL 없음. 아래 코드가 자체 완전한 재현 근거다. 기존 30초 틱에 20틱을 한 슬롯(10분)으로 묶어 보고한다. 이 단위 선택은 작은 정답 데이터 생성용이며 실제 법적 휴식 길이를 대체하지 않는다.

- 2단계: 허브→상류 인도 기회, 상류→후단 인도 기회. 같은 U의 작업이 그대로 전달되는 추상 경로다. 생산 변환/조립 AND 조건이나 실제 두 차량의 순환 경로는 모델링하지 않는다.
- 한 번에 1U의 동질·적재 가능·합법 운송을 완료한다고 가정. 각 기회는 비선점 운송과 하역이 이미 끝난 시점; 실제 법·물리 검증은 §4 자료와 실제 판의 별도 검증기로 해야 한다.
- 처음 H=8 슬롯에서 각 슬롯 a_k∈{0,1,2}를 열거(원 후보 3^8=6,561). 모든 양의 길이의 창에서 8 sum a_k≤16+u, 즉 b=2U, r=1/8 U/slot=0.75 U/hour. 초기 큐 비어 있음. 이후 48슬롯까지 새 주문 없음, 남은 주문은 처리.
- 정상 기회: 1단계 2슬롯, 2단계 3슬롯마다 1U. 각 단계 시작 위상은 각각 1~2, 1~3 전수.
- 제한 누락: 각 단계별 처음 세 기회 중 최대 하나가 취소 또는 누락 없음. 그래서 g1=4, g2=6을 최악 간격으로 보증하는 보수 계약.
- 사전 중단: 제한 누락 조건을 유지하며 1단계 기회를 모두 6슬롯 뒤로 이동(시작 중단 L=6슬롯, 60분). 실제 고장 예측값 아님.
- 사건 순서: 슬롯 k에서 후단 완료, 전단 완료/후단 큐 등록, 새 외부 도착 순서로 처리. 따라서 같은 슬롯 내 새로 도착한 화물은 해당 슬롯의 운송 기회를 사용할 수 없다. FIFO.

### 6.2 계산 경계의 오류와 수정

첫 시도는 서비스 기회 간격 g_i에 대해 단순 floor(u/g_i)를 일반 서비스 곡선으로 가정했다. 그러나 누적 A(k)가 슬롯 종료 기준이고 그 슬롯의 기회는 도착 전에 처리되므로, 일반 서비스 convolution에서 구간 시작의 한 슬롯을 더 고려해야 한다.

실제로 정상판에서 a_6=1이고 나머지 0, 전단 기회 1,3,5,7,…, 후단 기회 1,4,7,10,…인 추적은 올바른 alpha를 만족한다. 화물은 6에 도착, 7에 전단을 끝내지만 같은 7의 후단 기회는 이미 지나갔으므로 최종 10에 끝난다. k=9에서 잘못된 두 floor 곡선 합성은 최소 D2=1을 요구하지만 실제 D2=0이다. 코드에서 출력된 반례: bad at t9 0 1.

이것은 적법한 도착·기회 달력에 대해 후보 서비스 계약이 거짓이라는 반증이지, 올바른 DNC 정리 자체의 반례가 아니다. **수정:** 이 사건 규약에서 일반 service 후보를 다음처럼 내린다.

$$f(u)=\left\lfloor [u-L-1]_+/g_1\right\rfloor,\quad h(u)=\left\lfloor [u-1]_+/g_2\right\rfloor.$$

계속 backlog였던 슬롯들에는 최악 g마다 기회가 하나 있다는 기회 달력의 가정이 있으며, 마지막 빈 큐 시점 다음에 들어오는 첫 도착 슬롯을 제외하는 보수적 일반 서비스다. 유효성은 모든 k에서 직접 convolution도 검사한다. 출처: 수학적 서비스 정의 https://leboudec.github.io/netcal/latex/netCalBook.pdf ; 경계 보정은 이 연구의 이산 규약에 따른 독립 유도·반례이다.

g2≥g1인 이번 판에서는 두 계단을 정확히 min-plus 합성할 수 있다.

$$K=L+g_1+1,\qquad (f\otimes h)(u)=\left\lfloor[u-K]_+/g_2\right\rfloor.$$

유도: 두 1슬롯 지연과 L을 제외한 잔여 v=[u-L-2]_+를 나눈다고 하자. 첫 단계 배분 s'=qg1+m(0≤m<g1). 그러면 floor(s'/g1)+floor((v-s')/g2)=floor((v+q(g2-g1)-m)/g2)≥floor((v-(g1-1))/g2). v≥g1-1일 때 s'=g1-1에서 하한을 달성하고, 그 전은 0이다. min-plus의 비음수 범위에서 위 식이 얻어진다.

연속률 보수 근사:

$$G=\max(g_1,g_2),\quad R=1/G,\quad T=L+g_1+g_2,$$

$$\beta_{\rm RL}(u)=R[u-T]_+,\quad d_{\rm RL}=T+2G,\quad B_{\rm RL}=2+T/8.$$

정수 U이므로 정수 도착 포락선 alpha_int(u)=2+floor(u/8), u≥1, alpha_int(0)=0로 더 조일 수 있다.

$$d_{\rm stair}=\max_{u\ge1}\left[K+g_2(2+\lfloor u/8\rfloor)-u\right]_+=K+2g_2-1.$$

왜냐하면 다음 8슬롯마다 도착 상한은 1 증가하나 g2≤6이므로 위 수식의 주기 최대값은 증가하지 않고, u=1과 u=8 비교에서도 u=1이 더 크다.

$$B_{\rm stair}=2+\left\lfloor(K+g_2-1)/8\right\rfloor.$$

첫 서비스 계단 바로 전이 최대 후보이고 이후 g2슬롯마다 서비스가 1 증가하는 동안 도착 상한은 최대 1 증가하므로 이후 더 커질 수 없다. 이 증명은 이번 정수 기회 규약과 g2≤6, r=1/8에만 해당한다. 분수 U 또는 다른 위상/비선점 규칙이면 다시 계산한다.

### 6.3 전수 실행 결과

이하 실제 Python 실행. H=8의 모든 유효 도착열은 53개. 정상 달력 2×3=6개, 누락과 시작 중단의 달력은 각 (2×4)×(3×4)=96개. 같은 53개 도착열을 모든 모드에 재사용했다.

| 모드 | 추적 수 | RL delay (슬롯/분) | 계단 delay (슬롯/분) | 최대 관측 delay (슬롯/분) | RL backlog (U) | 계단 backlog (U) | 최대 관측 backlog(U) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 정상 | 318 | 11 / 110 | 8 / 80 | 8 / 80 | 21/8 | 2 | 2 |
| 각 단계 한 기회 누락 | 5,088 | 22 / 220 | 16 / 160 | 13 / 130 | 13/4 | 3 | 3 |
| 누락 + 시작 중단 60분 | 5,088 | 28 / 280 | 22 / 220 | 15 / 150 | 4 | 4 | 3 |

총 10,494개 추적. 각 추적에서 A, D1, D2 전 시점을 저장했고, 단계별 2개 및 직렬 1개의 convolution inequality를 매 시점 검사했다. 모두 수정 곡선 및 상한을 만족했다. 관측된 최대가 연속률 상한보다 작거나 같은 것만으로 안전성이 증명되는 것은 아니다; 위의 기회 달력 계약과 이산 곡선 유도가 전제다. 열거한 것은 최대 하나 누락 위치를 처음 세 기회로 제한한 유한 시험 공간이지 무한시간 모든 운송판이 아니다. 도착 포락선 및 수학 상한은 더 긴 시간에도 해당 계약이 유지될 때의 조건부 주장이다.

**잘못된 정상 RL 상한 11을 중단 후 재사용하는 음성 대조군:** 누락 모드 14/5,088개 추적, 중단 모드 431/5,088개 추적에서 실제 개별 최대 지연이 11슬롯을 초과했다. 분모에는 도착이 없는 추적도 포함된다. 이 수치는 무작위 사건 발생 확률이 아니라 균등하게 열거한 사례 공간의 실패 수이다. 외부 수요를 바꾸지 않았어도 서비스 계약이 바뀌면 기존 인증을 만료시켜야 한다.

**가상의 운영 유용성 시험:** 사용자가 실제 SLA를 제공하지 않았으므로 예시 상한 12슬롯=120분을 선택했다. 정상은 두 상한 모두 이내; 누락 및 중단 모드는 두 안전 후보 모두 초과하므로 그 SLA를 보증하지 못한다. 이 3모드 예는 모든 안전한 곡선이 언제나 무용하다는 뜻이 아니다. 실제 SLA가 예컨대 18슬롯이면 계단형 누락 상한(16)이 RL(22)과 다른 인증 판정을 준다. 정상에서 11→8슬롯은 3슬롯=30분, 누락에서 22→16은 60분, 중단에서 28→22는 60분의 상한 개선(실제 지연 개선 아님). 실제 TAKT 가드 개입 기준 및 SLA: not found.

추가 음성 조건(수식상의 반증): 누락판에서 r=1/4 U/slot을 영구 허용하고 R=1/6이면 허용 지속 유입량이 서비스율을 넘는다. 최대 8슬롯의 유한 도착으로 우연히 모두 처리되더라도 무한 시간 affine 상한을 쓸 수 없다. 이 때문에 최종 시험에서는 r=1/8을 선택했다. 이는 합성 실험의 사전 조건이며 실제 외부 수요를 조절하라는 제안이 아니다.

### 6.4 재현 코드(실제 실행)

Python 3 표준 라이브러리만 사용. 파일로 저장하여 그대로 실행 가능. 외부 데이터·난수 없음.

~~~python
from itertools import product
from collections import deque
from fractions import Fraction

H, N = 8, 48
arr = [a for a in product(range(3), repeat=H)
       if all(8 * sum(a[s:t]) <= 16 + t-s
              for s in range(H) for t in range(s+1, H+1))]

def calendars(p, loss=False, pause=0):
    for phase in range(1, p+1):
        for miss in ([-1, 0, 1, 2] if loss else [-1]):
            yield {t+pause for i, t in enumerate(range(phase, N+1, p))
                   if i != miss and t+pause <= N}

def run(a, o1, o2):
    q1, q2 = deque(), deque()
    A, D1, D2, delays = [0], [0], [0], []
    for k in range(1, N+1):
        x = y = 0
        if k in o2 and q2:
            delays.append(k-q2.popleft())
            y = 1
        if k in o1 and q1:
            q2.append(q1.popleft())
            x = 1
        if k <= H:
            q1.extend([k] * a[k-1])
        A.append(A[-1] + (a[k-1] if k <= H else 0))
        D1.append(D1[-1]+x)
        D2.append(D2[-1]+y)
    assert not q1 and not q2
    return A, D1, D2, max(delays, default=0), max(x-y for x,y in zip(A,D2))

def check(a, o1, o2, g1, g2, L, f, h, be):
    A, D1, D2, d, b = run(a, o1, o2)
    for k in range(N+1):
        assert D1[k] >= min(A[s]+f[k-s] for s in range(k+1))
        assert D2[k] >= min(D1[s]+h[k-s] for s in range(k+1))
        assert D2[k] >= min(A[s]+be[k-s] for s in range(k+1))
    G, T, K = max(g1,g2), g1+g2+L, L+g1+1
    assert d <= T+2*G and 8*b <= 16+T
    assert d <= K+2*g2-1 and b <= 2+(K+g2-1)//8
    return d, b

print('arrival sequences', len(arr))
for label, loss, L in [('base',False,0), ('miss',True,0), ('pause',True,6)]:
    g1 = 4 if loss else 2
    g2 = 6 if loss else 3
    f = [max(0,u-L-1)//g1 for u in range(N+1)]
    h = [max(0,u-1)//g2 for u in range(N+1)]
    be = [min(f[s]+h[u-s] for s in range(u+1)) for u in range(N+1)]
    T, G, K = g1+g2+L, max(g1,g2), L+g1+1
    assert be == [max(0,u-K)//g2 for u in range(N+1)]
    ds = bs = cnt = oldfails = 0
    for o1,o2 in product(calendars(2,loss,L), calendars(3,loss)):
        for a in arr:
            d,b = check(a,o1,o2,g1,g2,L,f,h,be)
            cnt += 1
            ds, bs = max(ds,d), max(bs,b)
            oldfails += d > 11
    print(label,cnt,'RL',T+2*G,Fraction(16+T,8),
          'stair',K+2*g2-1,2+(K+g2-1)//8,
          'observed',ds,bs,'old_violations',oldfails)

a = (0,0,0,0,0,1,0,0)
A,D1,D2,d,b = run(a,set(range(1,N+1,2)),set(range(1,N+1,3)))
wrong = [min(s//2+(u-s)//3 for s in range(u+1)) for u in range(N+1)]
print('bad at t9',D2[9],min(A[s]+wrong[9-s] for s in range(10)))
~~~

실제 출력(가독성용 공백·변수 정의 정리 외 동일 코드):

~~~text
arrival sequences 53
base 318 RL 11 21/8 stair 8 2 observed 8 2 old_violations 0
miss 5088 RL 22 13/4 stair 16 3 observed 13 3 old_violations 14
pause 5088 RL 28 4 stair 22 4 observed 15 3 old_violations 431
bad at t9 0 1
~~~

시험 결점/한계: 유한 작은 격자, 동질 화물, 별도 예약 기회, 초기 빈 큐, 물리/법 검사 생략, 실제 차량/기사 객체 없음, 공급된 U의 생산 변환 없음, 비FIFO 전수시험 미수행. 정수 모델 외부 계산기 교차 실행 및 실측 시간 측정은 not found. 기존 일반 보고서의 별도 비FIFO 반례는 참고하되, 이 결과를 실제 판의 보증 성립으로 승격하지 않는다.

## 7. TAKT 비교 평가를 위한 재현 패키지 명세(제안)

### 7.1 기존 장부 보존

내부 프로젝트 브리프(공개 URL not found)의 평가와 기존 X018 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md 를 유지한다.

$$C_{\rm orig}=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm holding}+C_{\rm other}.$$

$$C_{\rm late}=\sum_{j:c_j^{WO}\le H}\lambda_j q_j^{WO}[c_j^{WO}-e_j^{WO}]_+.$$

$$OTIF=\frac{\#\{j:e_j^{WO}\in run,\ c_j^{WO}\le e_j^{WO}\}}{\#\{j:e_j^{WO}\in run\}}.$$

여기서 H는 평가 종료 틱, c_j^{WO}는 작지 종료 틱(운송 인도와 별도), e_j^{WO}는 납기 틱, q_j^{WO}는 작지 수량, lambda_j는 비용/(수량·틱). 원래 정지 비용 정의, 트럭 임금·연료·감가·재고 및 다른 비용을 그대로 사용. 종료 미결 작지는 기존 지각비에 포함되지 않는 알려진 의심 결함이 있지만 여기서는 별도 미결 수/량/경과지각을 계측만 하고 장부를 바꾸지 않는다. OTIF의 분모 0 처리는 사전 등록한다. 경진대회의 거리·primal integral 또는 적재 문제의 최소 트럭 수로 원 목적함수를 대체하지 않는다.

실험 팔:
- A 기존 기준판: 원래 배차/가드.
- B 계측/인증 계산만 추가: 실제 행동 및 이벤트·장부가 A와 일치하는지 확인.
- C 원 수요·법·물리 제약 및 차량 수를 그대로 두고 유효 인증을 배차에 사용; 미인증 시 기존 가드를 유지.
- D 추가 차량·기사/예비 예약이나 외부 주문 shaping을 도입한다면 명시적 대안 팔로 분리, 관련 비용·원래 release와 미결 모두 기록.

모든 짝에서 같은 외부 수요, 초기 재고, 차량·기사·트레일러 상태 및 난수 시드를 유지한다. paired cost ΔC_i=C_C,i−C_A,i, ΔOTIF_i=OTIF_C,i−OTIF_A,i. 원 판정 계약(비용 상대 상한, 정시율 여유, 새로운 법 위반/막힌 작지 없음)을 변경하지 않는다. 실제 임계 숫자는 not found.

### 7.2 후보 보증의 합격·기각 기준

| 검사 | 분자 / 분모 및 단위 | 기각 조건 |
|---|---|---|
| 도착 위반 | 허용 계약 위반 창 / 검사 창 수, 별도 추적 수 | 원래 수요에서 계약 위반이면 해당 인증 무효 |
| 서비스 위반 | 계약·사건 경계가 유효한 창에서 D<min-plus / 검사 창 수 | 유효 추적 하나라도 위반 |
| 개별 지연 위반 | 유효 FIFO 또는 개별 서비스 계약 화물의 위반 수 / 대상 화물 수 | 하나라도 위반; nonFIFO에서 총량 상한만으로 판단 금지 |
| 완결/미결 | 실제 완료 수와 미완료 수, U 및 건수 별도 | 평가 horizon의 미결을 완료로 취급하면 검증 실패 |
| 물리 거짓 합격 | 물리 검사 불가능 해를 합격시킨 수 / 검증된 불가능 해 수 | 하나라도 거짓 합격이면 해당 서비스 기회 하한 무효 |
| 인증 커버리지 | 인증된 결정 수 / 전체 대상 결정 수 | 낮은 비율이면 운영 적용 범위 제한 |
| SLA 유용성 | 안전 상한이 원 SLA 이내인 결정 수 / 전체 대상 결정 수 | 사전 등록 SLA에서 모든 안전 후보가 무용하거나 미인증이면 가드 대체 기각 |
| 경제·법 | 원 장부 ΔC, ΔOTIF, 새 위반 및 막힌 작지 | 기존 짝 비교 판정 계약으로 판정 |
| 계산 비용 | 실제 호출별 p50/p95/max ms 및 timeout 수/호출 수 | 실제 배차 예산을 초과하면 온라인 적용 기각 또는 오프라인 전환 |

SLA는 기존 가드 임계가 실제 약속으로 정의된 경우만 그대로 적용한다. 비용과 안전 사이의 단일 임계값을 이 조사에서 정하지 않는다. 실제 운송 서비스가 인증 불가해도 현재 가드는 정책 안전망으로 유지하되, 하드 보증이라는 표시는 하지 않는다.

### 7.3 추천하는 공개 자료 재현 순서

1. 직접 작성한 §6 추적을 golden test로 저장(원래 30초 틱과 슬롯 환산, 사건 경계 포함). 잘못된 곡선도 실패해야 하는 음성 테스트로 남긴다.
2. N1/N2/N4/N6 중 2개 이상의 독립 수학 구현으로 동일 곡선을 계산한다. MIT/BSD 코드는 내부 검산 후보, LGPL/GPL은 사용·배포 조건 검토 후 별도 실행; 도구가 곡선을 계산했다는 이유로 서비스 가정을 합격시키지 않는다.
3. L1/L2의 물리 검사, L3/L4의 split·reachability·시간창, L5/L7의 트레일러 및 기사 일정을 단계별로 검증한다. 표준 작은 해에서 의도적으로 중량·접근·휴식 제약을 하나씩 깨뜨린 음성 해를 만든다.
4. C1처럼 별도 controller가 해와 실행시간을 검사하게 하고, C2/C3의 관측/생성 자료는 분포·스키마 시험에 한정한다.
5. 실제 판에서만 자원 예약과 완료량을 연결한다. 물리 실패로 기회가 누락되면 보증 범위를 다시 계산한다. 비FIFO 총량/개별을 구분하고 원 정책의 최대 대기 가드를 아직 제거하지 않는다.
6. 최종적으로 E0~E4를 독립 판정한다. 증거가 하나라도 비면 not found 또는 NOT_CERTIFIED로 표시하고, 기존 장부를 통해 실제 경제적 이익이 관측되는지 짝 비교한다.

## 8. 공개 증거의 빈칸과 조사 제한

| 요청된 증거 | 상태 |
|---|---|
| 지역 자동차 공급망(BMW Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg)의 원시 주문 release, 화물 및 실제 트랙터/트레일러/기사/도크 이벤트가 모두 연결된 데이터 | not found |
| 같은 지역의 사전에 보증된 b,r,R,T 및 중단 계약과 사후 검증 로그 | not found |
| 공개 물류 데이터 하나에서 모든 정차 후 물리 제약·법 준수·완료 service lower bound·개별 worst-case delay를 동시에 검증한 연구/경진대회 | not found |
| Thomas & Le Boudec Spring의 실행 가능한 공개 CSV/코드/대회 | not found; 논문 및 저자 TeX 링크만 확인 |
| OVGU 축하중 데이터, Goel 운전자 데이터, 2024 Leloup 데이터, Drexl 완성 인스턴스의 명확한 재배포 라이선스 | not found(해당 페이지에서 확인하지 못한 범위) |
| 2026 Leloup 패키지 및 NCorg DNC·Nancy 외부 계산기 실제 실행 성공과 동일 입력의 결과 차이 | not found; 디렉터리와 공개 메타데이터 확인 수준 |
| 모든 공개 자료의 정확한 총 행 수, 압축 해제 크기, 원시 결측/중복/불가능 해 비율, 버그 이력 | not found; 알려진 구성 제한과 확인된 README 주의점을 별도 표시 |
| 실제 게임의 법/적재/배차 코드, 실측 시간 예산, 기존 maximum-wait guard의 운영 임계 및 정책 성과 | not found(이번 조사 범위); 내부 프로젝트 요약만 전제 |
| 확률적 fleet-sizing의 실측 분포와 하드 서비스 계약을 함께 얻을 독립 패키지 | not found |

판정: 공개된 계산기와 벤치마크가 풍부하다는 사실만으로 자동차 운송의 하드 보증은 입증되지 않는다. 그러나 이제 증거의 각 층을 분리해서 반증할 수 있는 구체적 파일과 실행 경로가 있다. 가장 직접적인 새 결과는 두 단계 운송판에서 사건 순서를 한 슬롯 잘못 처리한 서비스 곡선이 유효 도착열을 위반했고, 수정 계단형 모델은 10,494개 유한 전수 추적에서 통과했다는 것이다. 물리·법 적합성을 실제로 확인하지 않은 합성 기회를 현장 보증으로 확대 해석하지 않는다. 이 보고서는 데이터 및 검산 도구의 채택을 권고하며 실제 배차 정책의 교체를 승인하지 않는다.

## 9. 이 관점에서 우리 사례에 바뀌는 점 → 근거 URL(최종)

| 권고/바뀌는 점 | 근거 URL |
|---|---|
| X018-D01. 고정 버전과 해시를 가진 독립 DNC 계산기 검산 층부터 추가; 다중 분석기의 차이를 동일 입력으로 비교 | https://github.com/adfeel220/Saihu-TSN-Analysis-Tool-Integration ; https://github.com/anne-bou/panco ; https://doi.org/10.4230/DARTS.12.2.6 ; https://doi.org/10.4230/artifacts.25795 |
| X018-D02. ECRTS 2026 실험 raw 결과·네트워크·코드를 확보하고 단순 근사와 계단형 계산 비용을 재현 | https://github.com/wlad-p/ECRTS2026-NCorgDNC-v3 ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 ; https://github.com/NetCal/DNC_experiments ; https://github.com/annebouillard/NetCalBounds |
| X018-D03. 모든 정차 후 freight/tractor/trailer의 적재·축하중·하차 접근 검사를 완료 기회의 전제 조건으로 사용 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.17632/4zhjc3sj8d.1 ; https://doi.org/10.1016/j.ejor.2022.08.031 ; https://doi.org/10.17632/pt8dydr77x.1 |
| X018-D04. 트레일러 분리/환적과 기사 비선점·법정 중단을 별도 검증한 뒤 하한 차감, 자유 교환까지 검증되었다고 간주 금지 | https://doi.org/10.1007/s10100-020-00690-w ; https://www.telematique.eu/research/downloads/ ; https://doi.org/10.1287/trsc.1070.0226 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| X018-D05. 240개 집하/시간창/3D 인스턴스 및 2026 제약 on/off 해를 차기 테스트 후보로 수입, 데이터 라이선스·최적성 여부 분리 | https://doi.org/10.17632/y9rf4nj7rd.1 ; https://doi.org/10.17632/pt8dydr77x.1 ; https://doi.org/10.1016/j.ejor.2024.12.005 |
| X018-D06. 정답 검사기를 배차와 분리하고 runtime/feasible을 기록; 기존 평가 장부를 외부 경진대회 점수로 교체하지 않음 | https://github.com/laser-ufpb/VRPTWController ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/vrp-with-time-windows ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md |
| X018-D07. 관측 이동시간과 주문 분포는 fleet-sizing 시나리오 전용; 미래 전체의 결정론 상한으로 사용하지 않음 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://doi.org/10.1287/trsc.2022.1173 ; https://github.com/abdelabde/LTRSP-Benchmark ; https://doi.org/10.1287/trsc.20.4.227 ; https://leboudec.github.io/netcal/ |
| X018-D08. 30초 틱의 사건 처리 순서·포락선 경계 및 정수 계단형 검산을 필수 golden/negative test로 채택; 이 보고서 §6의 코드·출력은 자체 증거 | https://leboudec.github.io/netcal/latex/netCalBook.pdf ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 |
| X018-D09. 비FIFO에서 개별 화물 상한을 주장하지 말고 기존 가드 유지, 양의 서비스 하한 없음 또는 유효하나 SLA 초과인 경우 별도 판정 | https://arxiv.org/abs/2305.18036 ; https://doi.org/10.1016/j.peva.2024.102443 ; https://leboudec.github.io/netcal/latex/netCalBook.pdf |
| X018-D10. 실측 증거와 계약 없이는 전체 게임 채택 기각; 기존 외부 수요·법·비용·정시율을 유지한 짝 비교만 정책 평가에 사용 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://leboudec.github.io/netcal/ |
