---
id: X011-webgpt-data
question_id: X011
domain: logistics
source: webgpt-data
title: 생산 소로트와 이송 배치 분리
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #11 — 상류 부품을 더 빨리 공급하려면 배차 점수만 바꾸지 말고 생산 완료분의 출고 단위도 검토해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X011 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X011 재사용 증거 보고서 — 생산 로트 스트리밍과 유한 운송의 독립 검증 자료

조사일: 2026-11-28 KST. 대상: TAKT 자동차 인바운드 물류, EU-LEIPZIG 29대 판을 우선. Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X011/webgpt.md 를 GitHub 플러그인으로 읽었다(조회 당시 blob SHA b9a5cb1787981ade6389773d052959dbf5137316). 기존 문헌 설명 및 기존 합성 실험을 반복하기보다, 다운로드 가능한 독립 자료, 사용권, 데이터 구조, 검사 방법 및 반증 가능성을 우선한다. 새로 만든 계산은 공개 자료 자체의 결과와 분리한다.

## 0. 핵심 판정

**가설은 유지하되 실제 판에 대한 채택은 보류한다.** 이제 필요한 것은 추가적인 일반 논문 목록보다 검증 가능한 네 종류의 자료를 연결하는 것이다.

| 우선순위 | 새로 확인한 자료 | 검증할 기능 | 검증할 수 없는 것 |
|---|---|---|---|
| 1 | Renault ROADEF/EURO 2022 공식 인스턴스·checker | 실물 포장 단위 적재, 입고 시간창, 합적/재고 비용, 공식 feasibility 검사 | 상류 생산 소로트의 완료 시각, 29대 고정 차량의 실제 회전, 조립 정지 |
| 2 | Lele Li의 CC BY 4.0 FJSP-LS 데이터 V3 | 분할 크기, 가공 선행, 셋업·전환 및 공정 중첩 | 유한 도로 트럭·다품목 조립의 통합 실험 |
| 3 | Berterottière 등의 FJSPT 데이터·결과 파일 | 실제 유한 운반수단 할당, 공차 이동, 자원 경합, 참조 makespan | 차량 적재 kg/m³, EU 기사 규칙, 생산/이송 로트 분리 |
| 4 | TU/e FAJSP 실행 환경, PyJobShop, 기존 ALSP 원자료 | 복수 선행과 조립 DAG, 독립 solver 대조, 소로트 취급비 | 완전한 자동차 인바운드 장부 |
| 5 | Goel VRTDSP 및 DIMACS SDVRP/Alkaid | 기사 시간창·용량, 분할 배송 수량 보존, 차량 경로의 독립 대조 | 생산 진행·BOM의 실시간 의존성 |

위 자료의 원천: https://roadef.org/challenge/2022/en/instances.php ; https://data.mendeley.com/datasets/mwrgpx7hhp/3 ; https://github.com/lucasberter/FJSPT ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://github.com/PyJobShop/PyJobShop ; https://github.com/DanielNeira/ALSP ; https://www.telematique.eu/research/downloads/ ; https://github.com/INFORMSJoC/2024.0606 .

핵심 발견: Renault 대회는 산업 파트너가 제공한 자동차 공급업체→공장 운송 자료이고, 2024년 FJSPT 자료는 생산과 유한 차량을 같은 스케줄에서 대조할 수 있다. 그러나 이들조차 한 세트로 요구 사항 전체를 만족하지 않는다. **공개 데이터가 있다고 곧바로 실제 29대 판의 소로트 채택을 검증한 것은 아니다.** 다섯 지역 OEM별 생산 로트, 중간 양품 승인 및 포장 최소수량, 실제 기사·트럭 이력, 조립 소요 및 납기, 정지·지각·차량·재고 비용을 한꺼번에 포함하는 공개 원시 데이터: not found.

내부 기준: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 이 자료의 수치는 프로젝트 AI의 잠정 측정치다. H=24,780틱, 1틱=30초, 차량수=29, 재고는 공장×품목 수량, 조립은 모든 BOM 자재를 요구한다. 외부 자료의 분·시간·거리·금액을 이 값과 자동 동일시하지 않는다.

### 0.1 확인 수준

- **확인 A:** 공식 페이지/원저자 저장소의 내용, 일부 텍스트 인스턴스와 결과 파일까지 직접 조회.
- **확인 B:** 공식 배포 페이지·논문 초록·공식 검색 발췌에서 메타데이터 확인. 압축 원시 파일의 내부 또는 실행 검증은 하지 않음.
- **제안 C:** 본 보고서가 설계·계산한 변환 및 시험. 외부 실측치가 아님.
- **not found:** 이번 조사에서 확인하지 못한 정보. 존재하지 않는다는 뜻이 아니다.

사용권은 코드와 데이터 각각 확인한다. 공개 열람과 재배포·상업적 결합 권한은 다르다. 라이선스를 확인하지 못한 자료는 원천 링크 및 독립적으로 작성한 검사 규칙만 보관하고, 재배포 또는 제품 내 코드 복사는 승인 전 금지한다. GitHub 공식 설명: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository . CC BY 4.0 권리·귀속 조건: https://creativecommons.org/licenses/by/4.0/ .

## 1. 지정한 세 논문의 재현 패키지 점검

세 출판사 PII를 직접 열었으나 모두 HTTP 403을 반환했다. 따라서 모든 원표를 읽거나 보충 파일이 없다고 주장하지 않는다. 기존 보고서가 검증한 문헌 설명은 반복하지 않고, 이번 검색에서 제목·DOI와 공개 데이터 연결 가능성만 점검했다.

| 논문 | 확인 범위 | 직접 재현용 공개 자산 |
|---|---|---|
| Hao Wang, Tao Peng, Xinyu Li, Junke He, Weipeng Liu, Renzhong Tang (2025), Computers & Industrial Engineering, 110790 | 기존 조사에서 Fig.1의 유한 운송으로 중첩 이득 소멸 가능성 확인; 이번 직접 원문 차단 | 원래 가구 작업장 인스턴스, 혼합 분할 결과표의 기계 판독 원자료, agent simulator, self-repair GA 코드, 정확한 Fig.1 수치, 라이선스: not found. https://www.sciencedirect.com/science/article/abs/pii/S0360835224009124 ; https://doi.org/10.1016/j.cie.2024.110790 |
| Lixin Cheng, Qiuhua Tang, Liping Zhang (2024), Engineering Applications of Artificial Intelligence 130, 107729 | 출판사 검색 초록에서 3단계 조립과 batch transfer 확인 | 논문 그대로의 MILP 실행 파일, Q-learning/공진화 코드, 주문별 데이터, 비용 원표, 라이선스: not found. https://www.sciencedirect.com/science/article/pii/S0952197623019139 ; https://doi.org/10.1016/j.engappai.2023.107729 |
| Mohammad Rohaninejad, Zdeněk Hanzálek (2023), International Journal of Production Economics 263, 108958 | 출판사 검색 초록에서 다단계 물질수지·lot streaming·MIP/CP 분해 확인 | 동일 논문 원래 인스턴스와 solver, 입력/결과 원자료, 차량 제약 포함 원시 예 및 라이선스: not found. https://www.sciencedirect.com/science/article/pii/S0925527323001901 ; https://doi.org/10.1016/j.ijpe.2023.108958 |

판정: 세 논문은 질문의 기전 및 모델을 뒷받침하지만 현 시점에 외부 재현 판의 정답 파일로 쓰기는 어렵다. 특정 논문의 수치 효과를 새 판의 교정 목표로 넣지 않는다. 대신 아래 독립 출처를 사용하여 같은 기전의 각 구성 요소를 반증한다. 기존 보고서의 ALSP, ScheduleOpt, OR-Tools, SimPy 등은 보완이 필요한 곳만 다룬다.

## 2. 새로 확인한 핵심 공개 자료의 상세 감사

### 2.1 D1 — Renault ROADEF/EURO Challenge 2022: Trucks Loading Problem

- 출처: Renault Group, ROADEF, EURO (2022 대회), 공식 문제와 인스턴스. https://roadef.org/challenge/2022/en/ ; https://roadef.org/challenge/2022/en/instances.php ; https://github.com/renault-iaa/challenge-roadef-2022 .
- 산업 범위: 공급업체에서 공장으로 들어가는 포장품을 스택 및 3D 트럭 적재로 구성한다. 입고 가능 시간창과 조기 입고 재고 부담, 예정/추가 차량 비용의 상충을 고려한다. 공식 설명서 검색 발췌상 대형 인스턴스는 최대 약 260,000개 포장품과 예정 트럭 5,000대, 7주 범위; 입고 시간창 폭 1~5일. 이 수치는 설명서의 문제 규모이지 TAKT의 수요 또는 차량 가용량이 아니다. https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; Renault 협력 대회의 산업적 설명 https://www.eur.nl/en/news/bart-van-rossum-and-rick-willemsen-best-junior-team-2022-roadefeuro-challenge .
- 입수: 공식 Instances and Checker 페이지에서 A, B, C1–C3, X1–X5의 ZIP을 다운로드한다. 같은 저장소에 checker.zip, checker.tar.gz, visualizer.zip, 가이드 및 문제/규칙 PDF가 있다. visualizer ZIP에 작은 예제와 대응해가 들어 있다고 공식 페이지가 명시한다. 압축 실제 파일 수, 전체 바이트 합, 개별 데이터의 정확한 익명화 방식: not found. 이번에 ZIP을 직접 풀거나 Java checker를 실행하지 않았다(확인 B).
- 형식: input_parameters.csv, input_items.csv, input_trucks.csv를 읽고, output_items.csv, output_stacks.csv, output_trucks.csv를 작성하는 공식 제출 인터페이스. https://roadef.org/challenge/2022/en/qualification.php . Windows checker.bat 또는 Linux checker.sh, Java 필요. visualizer는 Windows 전용이라고 README가 명시. https://github.com/renault-iaa/challenge-roadef-2022 .
- 사용권: 저장소 루트 목록에 명시 LICENSE 파일을 찾지 못했다. 대회 참가 가능과 별개로 데이터·checker·visualizer의 재배포/상업적 통합 라이선스: not found. 주최자에 확인하기 전 링크 기반 검증으로 제한.
- 알려진 제한/버전 차이: 공식 페이지가 A와 checker를 last version으로 표시한다. 주최자의 2024-02-21 post-challenge 이슈는 C/X 155개 중 90개의 best-found 결과가 갱신됐다고 기록한다. 일부는 대회 시간 제한 없이 계산했다. 따라서 경진 당시 결과와 후속 결과를 동일 기준 시간으로 해석하지 말고, checker 및 입력 버전과 결과 표 날짜를 고정한다. https://github.com/renault-iaa/challenge-roadef-2022/issues/52 ; https://roadef.org/challenge/2022/en/qualifresult.php . checker 자체의 확정 결함 목록 또는 전수 정확성 검증: not found.
- 적용: 실물 포장품 ID, 치수, 질량, stackability, 공급처·입고처 및 입고창은 차량 단위 적재 feasibility 독립 시험에 쓰기 좋다. 단일 차량 슬롯 수만 확인하는 구현에 비해 입체 적재·적층 및 기타 실제 제한을 확인하는 기준이다. 자료의 모든 제약을 먼저 공식 사양/검사기로 확인한다. 예정 출발/도착과 추가차량은 고정된 29대 순환 차량의 상태와 다르다. 추가 트럭 구매가 가능한 대회 모델을 TAKT에 적용하면 실험이 오염된다. 공개 문제의 포장품 한 개를 생산 로트 한 개로 해석하지 않는다. 생산 완료·품질 승인과 조립 재고 부족의 원시 시계열: not found.

**구체 참조 숫자:** B의 AS 최선 목적값 912146, AS2 988795가 공식 예선 표에 있다. https://roadef.org/challenge/2022/en/qualifresult.php . 서로 다른 인스턴스의 목적값이므로 분할 실험의 전후 효과가 아니다. 해당 자료를 통해 체크할 것은 공식 checker의 일치와 제약 준수이지 이 숫자를 TAKT 장부에 복사하는 것이 아니다.

### 2.2 D2 — Lele Li, variable-sublot FJSP-LS

- 연구: Lele Li (2022), Computers & Industrial Engineering 165, 107928, Research on discrete intelligent workshop lot-streaming scheduling with variable sublots under engineer to order. https://doi.org/10.1016/j.cie.2021.107928 ; https://www.sciencedirect.com/science/article/pii/S0360835221008329 .
- 공개 데이터: Lele Li (2023), Mendeley Data V3, 2023-03-06, DOI 10.17632/mwrgpx7hhp.3. https://data.mendeley.com/datasets/mwrgpx7hhp/3 . 공식 파일 목록 검색 결과에서 a dataset.xlsx, 83.3 KB 확인; 데이터 상세 페이지도 직접 열어 설명·CC BY 4.0 확인. V1(2022-01-13), V2(2022-01-17)와 구분한다.
- 내용: 저자가 Novas(2019)와 Fattahi, Jolai, Arkat(2008) 등의 문제를 기반으로 FJSP-LS 인스턴스와 셋업/전환시간을 포함한 기업 사례를 제공한다고 설명한다. 일부 결과는 Gantt chart로 제공. 이 데이터의 행·시트·전체 인스턴스 수, 각 예의 시간 단위와 기업 사례의 직접 측정 여부는 원본 xlsx를 이번에 열지 못해 not found.
- 라이선스: **CC BY 4.0**. 변환 데이터에는 원저자, 데이터 DOI, 버전, 변경 표시를 붙인다. https://creativecommons.org/licenses/by/4.0/ . 논문에 기술된 HHIGA solver 코드의 별도 라이선스 또는 공개 실행 파일: not found.
- 적용: 분할한 모든 하위 수량의 합, 기계 대체 선택, 셋업을 한 번 또는 소로트마다 계산하는 조건, 균등/가변 크기, 공정 선행을 검사한다. 기업 예제라는 말만으로 자동차 OEM에서 측정된 값으로 취급하지 않는다. 원 데이터 설명에서 차량수·운송 배정·도로 시간·기사 휴식·조립 BOM shortage 및 현 장부를 모두 지원한다는 증거: not found.
- 알려진 결함: 특정 데이터 값 오류나 공식 erratum: not found. 다만 V1–V3 버전 차이의 상세 changelog와 일부만 제공되는 정답 범위를 확인하기 전에는 모든 행이 정답이라고 가정하지 않는다. 자동화 전 시트명·필드 단위·결측·정답의 목적함수를 검증한다(제안 C).

**왜 먼저 쓰는가:** ALSP와 달리 재사용 라이선스가 명시되어 있으며, 공정 크기 분할과 추가 셋업을 독립적으로 검증하기에 직접적인 후보이다. 실제 트럭 모델을 보정하기 위한 자료는 아니다.

### 2.3 D3 — Berterottière FJSPT: 유한 차량 벤치마크

- Lucas Berterottière, Stéphane Dauzère-Pérès, Claude Yugma (2024), European Journal of Operational Research 312(3), 890–909, Flexible job-shop scheduling with transportation resources. https://doi.org/10.1016/j.ejor.2023.07.036 ; https://www.sciencedirect.com/science/article/abs/pii/S0377221723005969 .
- Lucas Berterottière, Stéphane Dauzère-Pérès, Claude Yugma, Kwei-Long Huang (2026, 온라인 2025), European Journal of Operational Research 332(1), 322–335, Minimizing total travel time in the flexible job-shop scheduling problem with transportation resources. https://doi.org/10.1016/j.ejor.2025.11.020 ; https://scholars.lib.ntu.edu.tw/entities/publication/a8d410e5-61ce-4c0b-b746-903bdfca22db . 첫 연구는 차량 배정 포함, 후속 연구는 이동 총량과 makespan을 함께 고려한다. 원문 직접 접근 일부 차단, 전체 수치표 재현: not found.
- 원저자 배포: https://github.com/lucasberter/FJSPT ; 논문 저자 원고 링크 https://hal.science/emse-04408332v1 및 https://hal.science/hal-05409040v1 . 전자 HAL 링크 직접 접속은 접근차단, 이번에는 저자 저장소 텍스트를 GitHub 플러그인으로 읽었다(확인 A).
- 규모: 조회 시 git tree SHA c9b85d82b06926d1fd9cfded4447e7013262bbd5, truncated=false. API https://api.github.com/repos/lucasberter/FJSPT/git/trees/c9b85d82b06926d1fd9cfded4447e7013262bbd5?recursive=1 . Berterottiere 54개 결과 파일(2/4/6차량별 18), BerterottiereTravelTimes 3개(5/8/10 layout, 파일명 기준), Dauzere_Data 36개, Deroussi 10개, DeroussiNorre 10개, Homayouni_Brandimarte 34개, Homayouni_brandimarte 10개, Homayouni_fattahi 10개, fattahi 20개, README 1개. 전체 188개 blob(입력·결과·README를 모두 센 값; 독립 문제 수가 아님). 두 Homayouni 디렉터리가 대소문자만 다르므로 Windows/macOS 대소문자 비구분 파일시스템에서 충돌 위험이 있다. 이름을 맹목적으로 소문자로 정규화하지 않는다. 이는 트리에서 발견한 실제 이식 위험이지 두 데이터 내용의 오류가 확인됐다는 뜻은 아니다.
- 파일 구분을 직접 확인: https://github.com/lucasberter/FJSPT/blob/main/DeroussiNorre/fjsp1.txt 는 첫 줄 7 8 2, 이어 7 작업의 연산/대체 기계/시간을 담는 입력 후보(정확한 열 의미는 원 논문 형식 확인 필요). https://github.com/lucasberter/FJSPT/blob/main/Deroussi/fjsp1.txt 는 Cmax 134 및 기계/차량 순서를 기록한 결과 파일이다. 두 경로의 파일명이 같아도 데이터와 해가 다르다. 입력과 정답을 동일 파서에 넣지 않는다.
- 이동행렬: https://github.com/lucasberter/FJSPT/tree/main/BerterottiereTravelTimes . 기계 및 운반차량 이동 제약 검증에 사용. 행렬의 인덱스, 초기 위치 및 단위는 원문 형식과 교차검증해야 한다.
- 라이선스: 트리에는 LICENSE가 없고 실행 solver 소스도 확인되지 않았다. 데이터 재배포 권한 및 참조 해의 공식 최적성 증명: not found. 따라서 직접 제품에 복제하지 않고 조회/승인 기반 평가.
- 한계: AGV가 한 번에 어떤 작업을 옮기는 모델을 다룬다. 서로 다른 부품 합적, 용기 물리 용량, 기사 휴식, 실제 공장 간 도로, 품질 승인된 소로트의 시간별 재고, 현 정지/지각 장부는 자동으로 검증되지 않는다.

**실제 결과 텍스트의 차량수별 수치** — GitHub 플러그인으로 파일 앞 세 줄을 직접 읽었다. 단위는 원 문제의 시간 단위; 틱으로 환산하지 않는다.

| 파일 | 차량수 | time_stop=600초에서 Cmax | 파일 첫 줄 Cmax |
|---|---:|---:|---:|
| dpp01a_2veh | 2 | 2752 | 2752 |
| dpp01a_4veh | 4 | 2743 | 2743 |
| dpp01a_6veh | 6 | 2741 | 2705 |

출처: https://github.com/lucasberter/FJSPT/blob/main/Berterottiere/dpp2veh/dpp01a_2veh.txt ; https://github.com/lucasberter/FJSPT/blob/main/Berterottiere/dpp4veh/dpp01a_4veh.txt ; https://github.com/lucasberter/FJSPT/blob/main/Berterottiere/dpp6veh/dpp01a_6veh.txt .

고정 600초 결과 기준 2→6대 감소는 (2752−2741)/2752=0.3997% (직접 산술). 첫 줄만 비교하면 (2752−2705)/2752=1.7078%이나 6대 파일의 첫 줄 시간은 850.8초이다. 이는 제한 시간 다른 휴리스틱 결과이며 최적성 보장 또는 로트 분할 효과가 아니다. 중요한 교훈은 **time_stop과 iterations_stop을 구별해야 한다**는 점, 실제 데이터에 유한 운반차량을 모델링한 참조 해가 존재한다는 점이다. 유한 차량으로 인해 소로트 자체의 이득이 정확히 사라지는 논문 원표의 수치는 D3에서 not found. 그 질문은 D2/D3의 결합 변환 또는 아래 독립 반례로 검사한다.

### 2.4 D4 — TU/e Job Shop Scheduling Benchmark: 실행 가능한 조립 선행 환경

- Robbert Reijnen, Igor G. Smit, Hongxiang Zhang, Yaoxin Wu, Zaharah Bukhsh, Yingqian Zhang (2026), Annals of Mathematics and Artificial Intelligence, Job shop scheduling benchmark: environments and instances for learning and non-learning methods. https://doi.org/10.1007/s10472-026-10007-3 . 출판사 Data Availability에서 코드와 생성기 배포 명시. https://link.springer.com/article/10.1007/s10472-026-10007-3 .
- 코드 및 데이터: https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances . MIT 저장소. 원천 벤치마크의 제3자 데이터 권리는 별도 확인. 설치: 저장소를 받아 requirements.txt, configs, tutorial_benchmark_environment.ipynb 및 tutorial_custom_problem_instance.ipynb 사용. MILP/CP-SAT, dispatching rule, GA, 학습법 등의 적용 가능 문제 유형은 README와 설정에서 확인한다. 이번에는 원본 실행 환경 전체를 설치하지 않았다.
- 크기: 직접 조회한 git tree SHA d088a26582f5cb79c6b4f2ad94f68ac7c50878cb, truncated=false. https://api.github.com/repos/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/git/trees/d088a26582f5cb79c6b4f2ad94f68ac7c50878cb?recursive=1 . data/fajsp 50개 파일(147,597 bytes), data/fjsp 337개 파일, data/fjsp_sdst 20개, data/fsp 480개, data/jsp 166개; blob 수로 센 것이며 중복/지원 파일을 배제한 고유 벤치마크 개수라는 보장은 아니다.
- 직접 읽은 파서: https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/blob/main/data/data_parsers/parser_fajsp.py . 헤더는 연산수, 선행 간선수, 기계수. 간선은 연산 번호 쌍. 연산 행은 모드 수와 (기계, 시간) 쌍. 파서는 인공 job_id를 생성하고 해당 FAJSP 파서에서 setup matrix를 0으로 초기화한다. **이 인공 job_id를 실제 고객 주문 ID로 쓰거나, FAJSP 데이터만으로 유효 셋업을 검증했다는 주장을 하면 안 된다.**
- 알려진 제약/오류: 실제 변환 시 위 인공 ID·0 셋업을 반드시 검토. 저장소에 확정된 전체 데이터 결함 목록: not found. 이 저장소의 모든 알고리즘이 모든 변형을 지원한다는 가정 금지. 기존의 YFJS/DAFJS 50개와 같은 계열이므로 독립 실험 표본 100개로 중복 집계하지 않는다.

#### D4.1 직접 수행한 작은 원자료 검사

https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/blob/main/data/fajsp/dafjs/DAFJS01 (조회 blob 23dad5b668ebd62c2168971147f96688b3a173e1) 을 직접 읽고, JavaScript로 파싱하여 위상 정렬과 기계 선택 수, 임계경로 하한을 검사했다. **독립적인 solver 최적해 실행은 아님**.

| 필드 | 직접 확인 |
|---|---:|
| 연산 | 26 |
| 선행 간선 | 26 |
| 기계 | 5 |
| 전체 대체 모드 | 82 |
| 위상 정렬에서 방문 | 26/26 |
| 조립 합류(0-based) | 8←3,7; 13←10,11,12; 18←15,16,17; 25←21,24 |
| 선행 임계경로 하한 | 244 |
| 최소 총 작업량/기계수 하한 | 219 |

정의: 각 연산 i에 대한 최소 가능 가공시간을 w_i=min_m p_im이라 하면

$$
D_i=w_i+\max_{j\in Pred(i)}D_j,\quad \max\varnothing=0,\qquad
LB=\max\left(\max_iD_i,\left\lceil\frac{\sum_i w_i}{M}\right\rceil\right)=244.
$$

단위는 인스턴스의 가공시간 단위, M=5. 이 하한은 기계 충돌·셋업·운송을 완화한 값으로 원자료의 최적해나 TAKT의 비용이 아니다. DAG를 AND 조건 대신 OR 조건으로 잘못 구현하거나 선행을 누락하면 하한 이하의 불법 스케줄이 나올 수 있다. 하한 통과만으로 feasibility를 보장하지 않으므로 간선별 S_j≥C_i 검사와 선택 기계별 NoOverlap을 별도로 적용한다.

재현 방법: 헤더 이후 26행 간선, 나머지 26행에서 행 첫 숫자와 시간 쌍 개수 검사. 각 행의 시간 최소값을 w로 저장. 진입차수 0 큐로 Kahn 위상 정렬, 각 방문 시 이전 선행 D의 최대와 w를 더한다. 모든 연산을 방문하지 않으면 cycle 또는 데이터 오류로 실패. 직접 검사에 쓴 원자료/파서 URL은 위와 같다.

### 2.5 D5 — 기존 ALSP의 재사용 가능성 보완

Niloy J. Mukherjee, Subhash C. Sarin, Daniel A. Neira (2023), Journal of Scheduling 26, 335–351, Lot streaming for a two-stage assembly system in the presence of handling costs. https://doi.org/10.1007/s10951-023-00777-7 . 기존 일반 보고서에 이미 소개된 자료이므로 여기서는 추가로 파일 수와 라이선스 감사만 수행했다.

https://github.com/DanielNeira/ALSP 의 git tree를 직접 조회: SHA 75422b584916997177170caea9b5b5d1720d5ad6, truncated=false. https://api.github.com/repos/DanielNeira/ALSP/git/trees/75422b584916997177170caea9b5b5d1720d5ad6?recursive=1 . Instances 아래 164 blob, 40,806,015 bytes(그 중 .DS_Store 6,148 bytes, 나머지는 데이터 후보). 루트에도 .DS_Store가 별도로 있다. 파일 예 https://github.com/DanielNeira/ALSP/blob/main/Instances/100_60_40_3.dat (263,194 bytes). README는 연구용 인스턴스임을 설명한다. 정확한 전체 논리 인스턴스 수, 모든 .dat 필드, 수치 단위, solver 실행 파일, 공식 라이선스: not found. 루트에 LICENSE 없음. .DS_Store를 데이터 인스턴스로 읽는 오류를 방지한다.

원래의 두 단계 조립 선행/취급비 모델을 검사하되 트럭 도로 경합, payload, 시간창·기사 법을 임의로 추가한 결과를 원 논문의 정답과 직접 비교하지 않는다. 원본의 목적함수와 동일한 모드와 TAKT 확장 모드를 분리한다.

### 2.6 D6 — 차량과 기사 법규의 독립 데이터: Goel VRTDSP, 자재 제한 셋업

- Asvin Goel (2009), Transportation Science 43(1), 17–26, Vehicle Routing and Scheduling with Drivers' Working Hours. https://doi.org/10.1287/trsc.1070.0226 . 저자 공식 자료 페이지 https://www.telematique.eu/research/downloads/ 에 VRTDSP_Instances.zip 배포 링크. Solomon VRPTW를 변환했으며 시간 단위는 분. 저자 설명상 이동시간은 좌표 유클리드 거리의 소수부 절삭, 이동거리는 그 이동시간/12. 원 문제 단위를 따른다.
- Asvin Goel, Stefan Irnich (2017, 온라인 2016), Transportation Science 51(2), 737–754, An Exact Method for Vehicle Routing and Truck Driver Scheduling Problems. https://doi.org/10.1287/trsc.2016.0678 . 논문은 결합 차량 경로/기사 작업 제약의 정확해 연구. 이것을 2009 ZIP과 동일 논문 원시해라고 간주하지 않는다.
- 같은 공식 페이지에 O. Herr, A. Goel (2016), European Journal of Operational Research 248, 123–135, Minimising total tardiness for a single machine scheduling problem with family setups and resource constraints, https://doi.org/10.1016/j.ejor.2015.07.001 의 Instances_FamilySchedulingWithResourceConstraints.zip도 있다. 상류의 자재 누적 공급을 초과하지 않는 일정과 family setup, 지각 최소화를 별도 검증하는 자료 후보이다.
- 알려진 결함/정정: 같은 페이지에서 Goel (2010), Transportation Science 44(4), 429–441, Truck Driver Scheduling in the European Union, https://doi.org/10.1287/trsc.1100.0330 의 **Erratum.pdf**를 제공한다. 정정 존재를 확인했다. 정정 본문의 구체 수식·버전 영향 및 최신 규정 전체에 대한 검증: not found. 원 알고리즘을 복제할 때 정정 및 현행 법규를 함께 확인한다.
- 자료 용량, ZIP 내부 인스턴스 개수, 명시 재사용 라이선스 및 이 자료의 실행 코드: not found. 이번에는 공식 다운로드 링크와 설명을 직접 열었으나 ZIP을 풀지 않았다.
- TAKT: 차량이 물건을 실을 수 있는지뿐 아니라 해당 시간에 합법적으로 움직일 수 있는지를 독립 검사한다. 시간 값이 분이면 정확한 정수 값에 2를 곱해 30초 틱으로 변환한다. 소수 단위는 원본과 반올림 규칙을 구분한다. EU 판의 기존 구현을 유지하고, 실제 규정의 전체 준수 여부는 별도 테스트한다. https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en . 미국·한국·일본 판에 EU 제약을 복사하지 않는다. 모든 OEM별 기사별 운행 로그: not found.

### 2.7 D7 — DIMACS Split Delivery VRP 및 MIT 재현 패키지 Alkaid-SDVRP

- DIMACS 12th Implementation Challenge, 2022, Split Deliveries track. 공식 문제/데이터: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/vrp-with-split-deliveries . 공식 검색 발췌에 SDVRP_R1_instances.zip, 네 원천 그룹 및 설명 PDF, n과 차량 용량 Q, 고객 수요 및 depot/고객 좌표 형식 명시. 직접 페이지 재열기는 cache miss였으므로 원 ZIP 개수/용량, 공식 대회 데이터 재배포 권한: not found. 대회 입력의 수요를 잘라 새로운 고객이나 새 주문으로 만들어서는 안 된다.
- Weibo Lin, Zhu He, Shibiao Jiang, Fuda Ma, Zhouxing Su, Zhipeng Lü (2026 권호, 2025 온라인), INFORMS Journal on Computing 38(1), 150–164, Alkaid-SDVRP: An Efficient Open-Source Solver for the Vehicle Routing Problem with Split Deliveries. https://doi.org/10.1287/ijoc.2024.0606 . 원 논문에 연결된 공식 재현 저장소 https://github.com/INFORMSJoC/2024.0606 ; 패키지 DOI https://doi.org/10.1287/ijoc.2024.0606.cd . 개발 버전 https://github.com/HUST-Smart/Alkaid-SDVRP/releases/tag/v1.1 .
- 라이선스 **MIT**. 공식 README를 직접 확인했다. C++ 코드, data/results/test, 예제 설정. Git tree 조회 SHA 73e66349d541258a68b5874c4429978981d59d97, data 아래 blob 96개(790,467 bytes), results 4개(704,077 bytes), src 29개, include 10개. blob 수와 독립 인스턴스 수는 다르다. https://api.github.com/repos/INFORMSJoC/2024.0606/git/trees/73e66349d541258a68b5874c4429978981d59d97?recursive=1 .
- 빌드 절차(README): 아래 명령으로 standalone target. 구성 시 CPM/CLI11 의존성을 내려받기 위한 인터넷 필요. 사내 폐쇄 환경이라면 의존성 고정·승인된 미러로 준비한다. 이 조사에서는 실행하지 않았다.

~~~sh
git clone https://github.com/INFORMSJoC/2024.0606.git
cd 2024.0606
cmake -S standalone -B build/standalone
cmake --build build/standalone
./build/standalone/AlkaidSD --help
./build/standalone/AlkaidSD --config example-config.ini
~~~

- 공식 README는 DIMACS SDVRP 트랙 1위와 결과표를 제공한다. 예를 들어 eil22의 보고 목적값 375, eil30 503. 이는 거리 목적의 참조 결과이지 우리 판의 트럭 비용/정시율 개선치가 아니다. https://github.com/INFORMSJoC/2024.0606 .
- 원 문제의 거리 규칙:

$$
d_{ij}=\left\lfloor\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}+0.5\right\rfloor .
$$

공식 DIMACS URL 위와 같음. n은 고객 수, Q는 차량 용량, d_i는 고객 요구 수량. 이 식의 좌표와 거리 단위는 해당 인스턴스의 단위이다. 분할 배송의 검사 조건은

$$
\sum_{v,r}x_{ivr}=d_i,\qquad \sum_i x_{ivr}\le Q_v .
$$

여기서 x는 해당 단일 depot 출발 route가 납품하는 수량, r은 실제 운행 경로. 픽업·하차 복합 투어의 경우 구간별 적재량 검사를 추가한다. 동일 차량이 여러 route를 수행할 때는 차량 시간 중복을 따로 금지한다. 분할 배송을 허용해도 새 수요를 발생시키지 않는다는 점이 X011에 직접 유용하다.
- 결함 및 한계: 확정된 코드 버그 목록/완전한 최적해 증명: not found. 개발본이 계속 변하므로 출판 snapshot과 최신 개발본을 혼합하지 않는다. 표준 SDVRP는 상류에서 물건이 언제 생산·승인되는지를 표현하지 않는다. 고객 주문의 분할 배송과 생산 로트의 분할은 다른 의사결정. 기존 29대와 법적 회전, 조립 shortage를 강제하려면 확장 필요. 이 solver의 답을 TAKT에 그대로 발차 명령으로 넣지 않는다.

### 2.8 D8 — 자동차 조립 line-feeding 및 실제 OEM 설비 자료

| 자료, 출처 | 공개 규모/라이선스 | 검증 가능 | 한계·알려진 결함 |
|---|---|---|---|
| Ebenezer Olatunde Adenipekun, Veronique Limère, Nico André Schmid (2026), Mendeley Data V1, Jointly optimizing assembly line feeding and supermarket layouts, https://data.mendeley.com/datasets/tjfdttxvd5/1 ; https://doi.org/10.17632/tjfdttxvd5.1 ; NLM 공개 메타데이터 https://datasetcatalog.nlm.nih.gov/dataset?q=0000142195 | CC BY 4.0, 36 합성 인스턴스, 7개 station, 49–74 부품, 19–35 family. 실제 파일 bytes/형식: not found | 보충 빈도, 준비/운송/사용비, line stocking·boxed supply·sequencing·kitting과 배치 경계 | 인공 생성이며 OEM 실측 아님. 데이터 상세 페이지 직접 열기는 cache miss, 메타데이터 검색 결과로 확인 B. 원시 파일 오류/정답 코드: not found. 공장 간 차량 HOS와 생산 소로트 release 없음이 아니라 포함 여부 not found. |
| Hatice Guner (2022), Mendeley Data, Machine Configurations V1, https://data.mendeley.com/datasets/d92brjg97d/1 ; https://doi.org/10.17632/d92brjg97d.1 | CC BY 4.0, AppendixLineConfigurations.docx 39 KB, 데이터 기여자 설명상 자동차 OEM 직접 제공 | 설비 평균 가공·고장·복구율과 buffer 용량, 가공은 결정론, 신뢰성은 지수분포라는 설정 | OEM 명칭, 개별 설비 시계열, 실제 셋업/품질 승인·운송·원시 비용: not found. 문서 본문 미열람, 검색 메타데이터 확인 B. 지수분포 가정의 현 판 적합성은 별도 검증. |
| Zhibin Mao (2026), Mendeley Data V1, Dataset for Integrated Operation Scheduling and Multi-AGV Routing, https://data.mendeley.com/datasets/h58n39kdfj/1 ; https://doi.org/10.17632/h58n39kdfj.1 | CC BY 4.0, 전체 인스턴스 수/bytes: not found | 작업 일정과 AGV 충돌 없는 경로를 결합 검증할 후보 | UAV 테스트 시설에 착안한 자료, 자동차 도로용 아님. 직접 페이지 cache miss, 검색 메타데이터만 확인 B. 실행 파일·확정 오류: not found. |

가장 현실성이 높은 공개 근거는 Renault의 적재와 Guner의 OEM 설비 구성이다. 둘을 단순 합쳐 같은 공장의 측정치처럼 만들 수 없다. 서로 다른 독립 자료를 각각 부분 검증에 사용한다.

## 3. 추가 오픈소스의 채택 조건과 데이터 결함 관리

| 도구 | 입수/권한/크기 | 용도 | 알려진 제약 및 검증 범위 |
|---|---|---|---|
| Leon Lan, Joost Berkhout (2025), arXiv:2502.13483, PyJobShop, https://arxiv.org/abs/2502.13483 ; https://github.com/PyJobShop/PyJobShop ; https://pypi.org/project/pyjobshop/ | MIT, pip install pyjobshop, PyPI 메타데이터 Python ≥3.10. 논문은 9,000개 이상 벤치마크로 두 solver를 비교. 패키지 bytes: not found | 대체 기계, 임의 선행, release/due, SDST, breaks, optional tasks, tardiness | 생산 소로트/차량 구간 적재/법규/조립 정지 장부를 완전히 제공하지 않음. CP-SAT 경로 우선, CP Optimizer는 별도 권한/설치 필요. 공개 이슈 중 X011에 적용되는 확정 오류: not found. https://pyjobshop.org/stable/ |
| PyJobShop Experiments, https://github.com/PyJobShop/Experiments | 논문 실행 기록 data/bks, instances, results.csv, notebook, uv.lock. README가 uv≥0.5.4 및 CP Optimizer≥22.1.1.0, PyJobShop commit 3ad1a02를 사용한다고 명시. 패키지 자체와 별도 실험 데이터 라이선스 및 bytes: not found | solver 시간 제한·best-known 대비 비교, 재현 방식 참조 | 현재 PyJobShop 버전을 설치했다고 동일 논문 결과가 나오지 않음. CP Optimizer 의존성 존재. 실행 미확인 |
| SchedulingLab/fjsp-instances, https://github.com/SchedulingLab/fjsp-instances | instances.json, Brandimarte·Hurink·Fattahi 등; 루트 LICENSE 파일 존재, 본 조사에서 내용/개별 원자료 권한·파일 수는 not found | 여러 출처의 기존 FJSP 자료 교차 확인 | README 자체가 데이터 부정확 가능성을 경고한다. 원논문 우선, 겹치는 문제 이중 집계 금지 |
| Aihong-Sun/FJSP_AGV-Machine_Instances, https://github.com/Aihong-Sun/FJSP_AGV-Machine_Instances/blob/main/README.md | README가 Deroussi 계열 10개, Kumar 계열 48개 및 Fattahi 확장, 모두 2 AGV와 생성 스크립트를 설명. 라이선스 및 전체 bytes: not found | t/p 비율 양쪽의 운송 경합 스트레스 케이스 | README는 한 계열에서 가공시간 2배, 이동시간 1/2 변환을 설명; 동일 원본에서 파생된 문제라 독립 실측이 아님. 원 데이터/결과 전수 검증 및 확정 오류: not found |

기존 보고서의 ScheduleOpt/benchmarks를 참조할 때 특히 주의: FAJSP 50개 중 YFJS 20개 open, DAFJS 3 closed/27 open이라는 저장소의 현재 분류를 확인했다. https://github.com/ScheduleOpt/benchmarks/blob/main/flexible-jobshop/README.md . closed도 독립 solver가 재현하여 proof를 확인하기 전에는 명목 참조 상태이다. 따라서 best-known을 optimal이라고 명명하지 않는다. gap 계산은 참조 목적 동일성을 확인한 후

$$
gap_{\%}=100(UB-LB)/LB,\quad LB>0
$$

로 표시할 수 있다(본 보고서의 통일 보고 정의, 원 대회의 상대오차 정의와 혼용 금지). 원 데이터 및 변환 로그를 고정하고, 원 결과와 비용 단위를 비교한다.

## 4. 공통 검증 포맷: 각 자료가 측정하는 상태를 분리

아래는 공개 인스턴스를 TAKT의 단위 시험으로 바꾸기 위한 제안 C이다. 기존 일반 보고서의 전체 수식을 다시 싣지 않고, **데이터 어댑터 계약과 검증 가능한 불변식**에 집중한다.

| 표/필드 | 정의 및 단위 | 매핑 자료 |
|---|---|---|
| parent_order: id, release_tick, due_tick, Q | 외부 작지, 수량 [개]와 공개·납기 [틱] | 프로젝트; ALSP 또는 Li를 합성 작지로 명시 변환 |
| production_lot: lot_id, parent_id, Q, setup, machine | 생산 캠페인, 최초/전환 셋업 [틱] | Li, Herr-Goel |
| sublot: lot_id, k, q, complete_tick, quality_tick, pack_tick | 독립 완료·승인·포장 [틱], 수량 [개] | Li는 공정 선행, 실제 품질/포장 시간 not found |
| shipment: vehicle, trip, source, destination, qty, load/unload | 실제 이동 배치; 적재/입고 [틱], 수량 [개] | FJSPT, SDVRP, Renault |
| vehicle: kg, m³, slots, activity, driver, legal_state | 차량 적재/시간/기사 독립 상태 | Renault, Goel |
| assembly: job, batch, BOM, stock, start, end | 모든 부품의 입고 후 착수 | TU/e FAJSP, ALSP; 수량 BOM은 별도 합성/프로젝트 |
| ledger: stop, late, wage, fuel, depreciation, holding, other | 원 장부 각 항 [G] | 프로젝트 원래 비용률; 외부 수치로 대체하지 않음 |

### 4.1 검증 수식과 교차 대조

수량 보존: 생산 로트 j의 모든 양품 소로트 합은 원래 양품 수량. 외부 수요는 고정.

$$
\sum_kq_{jk}=Q_j,\quad
R_{jk}=\max(C_{jk},G_{jk},P_{jk}),
$$

C=물리 완료, G=품질 승인, P=포장 완료, R=출고 가능, 전부 틱. 아직 확정되지 않은 미래 완료 수량은 ETA로만 사용한다. 공개량:

$$
A_j(t)=\sum_kq_{jk}\mathbf{1}[R_{jk}\le t]-X_j(t)-Z_j(t)\ge0.
$$

X=누적 적재(또는 기타 실제 출고 포함), Z=아직 적재하지 않은 활성 예약. 예약을 실제 적재와 동시에 이중 차감하지 않는다. F(전체 공개)는 R^F_jk=max_l R_jl, I(부분 공개)는 R^I_jk=R_jk. 실제 출발은 둘 모두 차량과 도크가 허용할 때만.

차량 v의 구간 e:

$$
\sum_iw_i x_{vei}\le W_v,\quad \sum_iu_i x_{vei}\le V_v,\quad \sum_ip_{vei}\le P_v,
$$

w, u는 kg/개 및 m³/개, W,V,P는 적재 한도, p는 슬롯 점유 수. 실제 포장 입수, 3D 스택, 축중 및 JIS 제약은 Renault 공식 사양이나 해당 OEM의 실제 승인 조건과 대조한다. https://roadef.org/challenge/2022/en/instances.php . 재고 단위의 BOM 충족 여부:

$$
K_a(t)=\min_{i:\beta_{ai}>0}\lfloor I_{ai}(t)/\beta_{ai}\rfloor .
$$

I는 예약을 제외한 가용 재고 [개], β는 완제품당 부품 개수, K는 생산할 수 있는 완제품 개수. b개 배치에는 K≥b 필요. TU/e DAG의 AND 선행 검사와 연결하되 실제 공장 품목 풀 재고는 원래 방식 유지. 출처 https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

가공 셋업과 이동을 모두 활성화한 경우 S_next≥C_previous+setup, S_down≥unload_accept, 차량이 다른 이동을 맡으면 다음 적재≥이전 하차+공차 재배치+필수 법정 정지시간. 셋업/이동 구간은 자원 점유에 반영한다. FJSPT의 차간 충돌과 Goel의 법적 일정은 독립 검사. https://doi.org/10.1016/j.ejor.2023.07.036 ; https://www.telematique.eu/research/downloads/ .

원 장부:

$$
J=J_{\rm stop}+J_{\rm late}+J_{\rm truck}+J_{\rm holding}+J_{\rm other},\quad
J_{\rm late}=\sum_{j:C_j\le H}c_j Q_j(C_j-d_j)^+ .
$$

원 정지 조건을 그대로 호출하고, c_j는 G/(개·틱), 원 비용의 각 항을 고정. OTIF 분모는 H 내 납기가 도래한 부모 작지 수, 분자는 그 중 납기 내 종료한 수. 원 장부의 종료 시 미종료 지각 비용 누락 가능성은 별도 진단

$$
L_{\rm open}(H)=\sum_{j:\mathrm{open\ at}\ H}c_jQ_j(H-d_j)^+
$$

으로 표시하고 원 장부에 조용히 합산하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 위 산식은 내부 계약의 재표현 및 검사 제안이며 외부 인스턴스의 목적을 변경하는 근거가 아니다.

### 4.2 공통 재현 매니페스트

제안 파일 메타데이터: source_id, source_url, DOI, publisher, downloaded_at, source_version/tree/blob, sha256, original_license, derivative_license, parser_version, raw_time_unit, conversion_to_tick, constraints_enabled, known_defects, reference_solution_status, runtime_limit, solver_version, solver_seed, demand_hash, board_hash, ledger_version, legal_version.

원본/변환본 SHA256을 별도 기록하고 원본 ID→변환 ID 대응표 유지. 파일 읽기와 단위변환부터 재현한다. 정답의 0-based/1-based, 소수 truncation, 불가용 설비, DAG cycle, 시간창, 날짜 단위, 대소문자 경로를 검증. 공개 데이터가 불완전할 때 누락 값에 임의 자동차 값을 넣지 말고 합성 확장 필드 또는 not found로 남긴다.

## 5. 추가 수치 스윕: 독립 재현 fixture (실제 29대 판 아님)

이 섹션은 외부 연구의 데이터가 아니라, 본 조사에서 별도 Python 코드로 실제 실행한 결정론적 테스트이다. 일반 보고서의 기존 합성 실험을 복사하지 않고 새로 **수신 도크 예약 충돌**, 보수적 차량 가용 달력, 생산 완료와 출고 gate 분리를 넣었다. D1의 적재/입고 제약, D3의 차량 경합, D4의 AND 선행, D6의 근무제한에서 검사할 개념을 가져왔지만 수치는 독립 가상 설정이다. 실제 자료를 읽어 만든 데이터라고 주장하지 않는다.

### 5.1 fixture 사양 및 비교

- 소형: 상류 2품목→조립 1곳, 차량 1대, H=1440틱, 주문 하나.
- 합성 29대: 공통 출발점에 20개 조립처별 두 품목의 상류 생산시설을 가정(상류 40 생산 스트림, 각 스트림 독립 설비), 조립처별 도크 1개, 공유 트럭 29대. H=24,780틱, 날짜 0,1,2,3,4,7,8의 7일에 조립처당 부모 작지 1개. 총 140개 주문·11,200개 완제품·22,400개 부품 수요. 2일 휴무로 보수적 주간 일정. 모든 팔에서 동일하다.
- Q=80개/품목·작지, BOM 각 1개, 착수 배치 10개, 조립 16틱/배치. 최초 셋업 품목별 8/12틱, 가공시간 2/1틱/개, 추가 소로트 점유 h=0,3,8틱. q=80,40,20,10개(10개 용기 단위의 약수라는 가정). L=10,30,60틱 편도, 상하차 각 4틱. 차량 한도 80개(모든 품목 동일 단위). 각 차량은 출발점으로 공차 복귀. 실제 OEM q나 포장과 관계없다.
- 하루 2880틱, 차량 540틱의 고정 근무창, 모든 투어(대기 포함)를 창 내 종료. 이 창은 연속 운전 540틱, 일일 운전 1080틱, 1320틱 정규 일일 휴식 및 56시간 주간 운전 등 기본 수치보다 보수적인 합성 제한이다. 출발점 고정, 운전자가 차량과 1:1이라는 가정. 실제 국가별 법률의 완전한 구현/모든 근로·주간 참조기간 규정 검증은 아님. 규정 근거 https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng . 기존 TAKT 엔진의 법적 게이트는 실제 판에서만 그대로 사용 가능.
- A=일괄 생산·공개(q=80,h=0); F=같은 q,h 물리 생산 결과를 전량 완료 후 공개·적재; I=각 q가 완료 즉시 후보, q마다 한 투어를 요청. I는 강제 독립 운송 팔의 부정 대조이다. F와 I 비교에는 합적 가능 여부의 차이도 포함되므로 순수 release gate 효과라고 부르지 않는다. 실제 판은 같은 배차 정책으로 F와 I를 비교하는 별도 팔이 필요하다.
- 트럭 배차: 공개 시간, 조립처, 품목, 순번으로 정렬. 가장 이른 왕복 완료를 갖는 차량/근무창 선택; 한 도크는 앞선 예약 이후 사용 가능. 예약 순서로 도크 큐를 고정하므로 실제 현장 최적 FCFS/합적과 같지 않다. 차량을 못 잡은 요청은 H까지 미배송으로 기록하고 수요를 취소하지 않는다. 양품 생산 자체는 정상 완료, 상류 입력 부족이나 고장 없음. 재고 품목 풀을 사용한다.
- 가상 요율: 정지 100 G/(공장·틱), 지각 5 G/(개·틱), 고정 차량 0.5 G/(대·틱), 양방향 주행 0.5 G/틱 및 추가 2 G/회, 공장 보유 재고 0.02 G/(개·틱). 주문 납기 r+400틱. 창 안에서만 출발/복귀하고 재고 적분은 가공 완료 및 실제 적재/입고/조립 착수 사이의 on-site 재고를 사용. 실제 세부 임금/감가/연료/통행료·숙박 단가 및 현 판 정확한 회계는 not found. 고정 차량비에 임금/감가를 합한 합성값이며 원 장부 구현을 대체하지 않는다.

### 5.2 실제 실행 결과 (h=0)

각 행은 같은 L과 같은 수요의 A 기준과 비교. 정지 [공장틱], 지각비/총비 [G], 트립 [회], 종료 및 정시 건수의 분모 소형 1, 합성 140. 소형 H와 합성 H가 다르므로 총비 비교는 같은 판 내에서만.

| 판 | L | q | 정지 | 지각비 | 트립 | 종료/정시 | 총비 | ΔJ=I−A |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 소형 | 10 | 80(A) | 186 | 0 | 2 | 1/1 | 19657.6 | 0 |
| 소형 | 10 | 40 | 122 | 0 | 4 | 1/1 | 13147.2 | -6510.4 |
| 소형 | 10 | 20 | 154 | 0 | 8 | 1/1 | 16491.2 | -3166.4 |
| 소형 | 10 | 10 | 348 | 30400 | 16 | 1/0 | 66798.4 | +47140.8 |
| 소형 | 30 | 80(A) | 206 | 0 | 2 | 1/1 | 21697.6 | 0 |
| 소형 | 30 | 40 | 230 | 0 | 4 | 1/1 | 24219.2 | +2521.6 |
| 소형 | 30 | 20 | 1344 | 0 | 7 | 0/0 | 136914.4 | +115216.8 |
| 소형 | 30 | 10 | 1408 | 0 | 7 | 0/0 | 145088.4 | +123390.8 |
| 소형 | 60 | 80(A) | 288 | 6400 | 2 | 1/0 | 36524.0 | 0 |
| 소형 | 60 | 40 | 1376 | 0 | 3 | 0/0 | 140771.6 | +104247.6 |
| 소형 | 60 | 20 | 1408 | 0 | 3 | 0/0 | 145002.0 | +108478.0 |
| 소형 | 60 | 10 | 1424 | 0 | 4 | 0/0 | 147188.0 | +110664.0 |
| 합성29 | 10 | 80(A) | 26040 | 0 | 280 | 140/140 | 3010574.0 | 0 |
| 합성29 | 10 | 40 | 17080 | 0 | 560 | 140/140 | 2099118.0 | -911456.0 |
| 합성29 | 10 | 20 | 14420 | 0 | 1120 | 140/140 | 1837642.8 | -1172931.2 |
| 합성29 | 10 | 10 | 30576 | 0 | 2240 | 140/140 | 3502657.2 | +492083.2 |
| 합성29 | 30 | 80(A) | 28840 | 0 | 280 | 140/140 | 3296174.0 | 0 |
| 합성29 | 30 | 40 | 23184 | 0 | 560 | 140/140 | 2729946.8 | -566227.2 |
| 합성29 | 30 | 20 | 42700 | 1848000 | 1120 | 140/0 | 6588481.2 | +3292307.2 |
| 합성29 | 30 | 10 | 484704 | 224182400 | 1421 | 80/0 | 275646008.8 | +272349834.8 |
| 합성29 | 60 | 80(A) | 37044 | 492800 | 280 | 140/63 | 4630586.8 | 0 |
| 합성29 | 60 | 40 | 44184 | 2441600 | 560 | 140/0 | 7322618.8 | +2692032.0 |
| 합성29 | 60 | 20 | 483344 | 197860800 | 783 | 83/0 | 248920220.8 | +244289634.0 |
| 합성29 | 60 | 10 | 489520 | 182604800 | 812 | 40/0 | 236332554.8 | +231701968.0 |

자료 출처: 본 보고서 §5.5 자체 코드의 실행 결과(외부 데이터 아님). 합성 시나리오에서는 상류 능력 하락 없이도(q=10,h=0) 정지와 총비 악화가 재현됐다. 예를 들어 L=10 합성29: 첫 조립 착수 평균은 A 186틱, I q=10 58.1틱으로 빨라졌지만 전체 정지는 26,040→30,576틱으로 늘었다. 첫 도착/첫 착수만으로 성능을 판정하면 안 된다. L=30 q=20은 140개 모두 종료했으나 정시 0; 원 장부 지각비가 1,848,000으로 증가. L=60 소형 q=40은 지각비 0으로 감소했지만 종료도 0이다. 이는 종료 시에만 부과하는 장부의 문제를 다시 드러낸다.

### 5.3 추가 셋업 스윕의 모든 ΔJ

같은 L별 A(q80,h0)와 비교한 총비 차이. h>0은 양의 추가 기계 점유시간 때문에, 이 실험의 엄격한 상류 능력 보존 기준으로 총비가 감소해도 기각한다. 단위 G. 각 세 숫자는 q=40/20/10 순.

| 판 | L | h=3: ΔJ(q40 / q20 / q10) | h=8: ΔJ(q40 / q20 / q10) |
|---|---:|---|---|
| 소형 | 10 | -6210.4 / -3180.8 / 47084.8 | -5710.4 / -3204.8 / 46995.2 |
| 소형 | 30 | 2516.8 / 115202.4 / 121368.4 | 2508.8 / 115178.4 / 121285.2 |
| 소형 | 60 | 104242.8 / 108463.6 / 110630.4 | 104234.8 / 108439.6 / 108588.0 |
| 합성29 | 10 | -869456 / -1170008 / 499996 | -799456 / -1023075.2 / 478856 |
| 합성29 | 30 | -566899.2 / 3290291.2 / 272304966 | -568019.2 / 3286931.2 / 272259979.6 |
| 합성29 | 60 | 2691360 / 244287618 / 231686609.6 | 2690240 / 244284258 / 231641918.4 |

마지막 행 h=3 q=10은 236,317,196.4−4,630,586.8=231,686,609.6 G이다. 수치는 §5.5 코드 출력의 I-A이다.

상류 최대 캠페인 시간 T_up=168+(80/q−1)h 틱, 능력 80/T_up [개/틱]. q=20,h=8 → T_up=192틱, 168/192=0.875, 즉 명목능력 12.5% 감소. q=10,h=8 →224틱, 명목능력 25% 감소. 이 값은 가상 설비에서 유도한 것으로 OEM 능력은 not found.

F와 I 대조의 예: 합성29, L=10,q=20,h=0에서 F 총비 3,030,734.0, I 총비 1,837,642.8, 차이 -1,193,091.2. L=30,q=20,h=0에서 F 3,316,334.0, I 6,588,481.2, 차이 +3,272,147.2. 두 비교 모두 물리 생산은 같되 F는 전량 합적, I는 독립 트립이라는 조건에 의존한다. 차량의 실효 시간 제약을 도입하면 결과가 뒤집히는 검증용 fixture이며, Wang et al.의 Fig.1 수치 재현은 아니다.

### 5.4 차량시간 하한과 반증 판단

조립처 수 a, 품목 수 m, 운송 주기당 q, 트럭 용량 80, 하루 가용 차량틱 29×540=15,660. 독립 출발 정책에서 필요한 하루 운송 횟수 a m Q/q, 도크 대기 제외 최소 차량틱

$$
W(q,L)=am(Q/q)(2L+8).
$$

합성29의 a=20, m=2에서 L=30, q=10이면 320회×68=21,760 트럭틱/일, 15,660보다 크다. 하한부터 수용 불가능하므로 동일 근무일 내 완료가 보장되지 않으며 여러 날 누적되면 악화한다. q=20의 10,880은 가용시간 이하인데도 실제 대기/가공 완료/시간창으로 인해 정시율이 0인 결과가 나온다. W≤가용은 충분조건이 아님. q=80/40/20/10에 대한 이 하한은 합적을 허용하는 정책에는 다른 trip 수로 다시 산정해야 한다.

비용 손익분기: 정지·지각 절감 > 트럭·재고·기타 추가비. 여기에 상류 능력 불변 및 법·수량·부모 작지의 불변 조건을 동시에 요구한다. Q=80,h=0,L=10,소형 q=10은 첫 조립 착수 68틱(기준 186)으로 앞서지만 정지 348틱(기준 186), 비용 증가이므로 기각. 합성29 h=0,L=30,q=40은 가상 조건 내 정지·비용·정시·상류 능력 기준을 만족하나 실제 정책 채택 근거는 아니다.

### 5.5 재현 코드: Python 표준 라이브러리만 사용

직접 수행한 코드. 원 입력의 외부 수요를 변경하거나 실제 엔진을 실행하는 코드가 아니다. 이를 연구용 회귀 시험으로 사용할 경우 fixture version을 고정한다. 예약된 도크 순서와 비현실적 균일 노선은 명시적 가정이다.

~~~python
from math import inf
from collections import defaultdict
Q,B,AP=80,10,16
DAY,H,SHIFT=2880,24780,540
DAYS=(0,1,2,3,4,7,8)

def run(lines,trucks,days,H,q,h,L,gate=False):
    assert Q%q==0 and q%B==0
    prod=defaultdict(list); req=[]
    deliveries=defaultdict(list); picks=defaultdict(list)
    for day in days:
        for j in range(lines):
            for i,(s,p) in enumerate(((8,2),(12,1))):
                cs=[day*DAY+s+(k+1)*p*q+k*h for k in range(Q//q)]
                prod[j,i].extend((c,q) for c in cs)
                req.extend((cs[-1] if gate else c,j,i,k,q)
                           for k,c in enumerate(cs))
    if gate:
        req=[(c,j,i,0,Q) for c,j,i,k,z in req if k==0]
    req.sort()
    free=[0]*trucks; dock=[0]*lines; trips=[]
    for r,j,i,k,z in req:
        opts=[]
        for v in range(trucks):
            for day in days:
                a=max(r,free[v],day*DAY)
                u=max(a+4+L,dock[j]); end=u+4+L
                if end<=min(H,day*DAY+SHIFT):
                    opts.append((end,a,v,u,day)); break
        if not opts: continue
        end,a,v,u,day=min(opts)
        free[v]=end; dock[j]=u+4
        assert z<=Q and a>=r and end<=day*DAY+SHIFT
        picks[j,i].append((a+4,z))
        deliveries[j,i].append((u+4,z))
        trips.append((v,a,end,z))
    idle=late=closed=ontime=hold=consumed=0
    first=[]
    for j in range(lines):
        inv=[0,0]; ptr=[0,0]; cursor=0
        used=defaultdict(list)
        ev=[sorted(deliveries[j,i]) for i in range(2)]
        for day in days:
            r=day*DAY; due=r+400; t=max(r,cursor)
            n=0; started=False
            while n<Q and t<H:
                for i in range(2):
                    while ptr[i]<len(ev[i]) and ev[i][ptr[i]][0]<=t:
                        inv[i]+=ev[i][ptr[i]][1]; ptr[i]+=1
                if min(inv)>=B and t+AP<=H:
                    if not started:
                        first.append(t-r); started=True
                    for i in range(2):
                        inv[i]-=B; used[i].append((t,B))
                    consumed+=B; n+=B; t+=AP
                elif min(inv)>=B:
                    t=H
                else:
                    nxt=min([H]+[ev[i][ptr[i]][0] for i in range(2)
                                 if ptr[i]<len(ev[i])])
                    assert nxt>t
                    idle+=nxt-t; t=nxt
            cursor=t
            if n==Q:
                closed+=1; ontime+=t<=due
                late+=max(0,t-due)*Q*5
        for i in range(2):
            area=lambda es:sum(z*(H-t) for t,z in es if t<=H)
            src=area(prod[j,i])-area(picks[j,i])
            dst=area(deliveries[j,i])-area(used[i])
            assert src>=0 and dst>=0
            assert sum(z for t,z in picks[j,i])==sum(
                z for t,z in deliveries[j,i])<=Q*len(days)
            hold+=src+dst
    busy=sum(e-a for v,a,e,z in trips)
    J=100*idle+late+trucks*H*.5+len(trips)*(L+2)+.02*hold
    return (idle,late,len(trips),busy,hold,closed,ontime,consumed,
            round(J,2),max(8+2*Q,12+Q)+(Q//q-1)*h,
            round(sum(first)/len(first),2) if first else None)

for name,n,v,days,T in [
    ('small',1,1,(0,),1440),
    ('synthetic29',20,29,DAYS,H)
]:
    print(name)
    for L in (10,30,60):
        a=run(n,v,days,T,80,0,L,True)
        print('BASE',L,a)
        for h in (0,3,8):
            for q in (40,20,10):
                f=run(n,v,days,T,q,h,L,True)
                b=run(n,v,days,T,q,h,L)
                print(L,h,q,'I',b,'F J',f[8],
                      'I-A',round(b[8]-a[8],2),
                      'I-F',round(b[8]-f[8],2))
~~~

출력 순서: 정지, 지각 비용, 트립, 차량 점유틱, 재고 면적, 종료, 정시, 소비 완제품 수, 총비, 상류 최대 캠페인 시간, 최초 조립 착수 지연 평균. 코드 검사는 적재량/가용 창/입고·출고 총수량/재고 면적 비음성/조립 가용 재고를 포함한다. 전체 시점의 source prefix 재고 검사는 직접 assertion으로 추가하지 않았지만 각 요청이 물리 완료 이후 출발하도록 구성했다. 실제 네트워크의 공급사 간 입력자재, 서로 다른 거리, 축중, 운전자 교대, 모든 법규, 품질 승인, 투어 합적, 초기 재고 및 장애는 검증하지 않는다. 고정 일정은 실제 운영 능력보다 보수적일 수 있다. 확률 난수 없음(결정론적 단일 fixture), 따라서 신뢰구간이나 seed별 성능을 주장하지 않는다.

## 6. 실제 29대 판으로 연결하는 재현 및 채택 프로토콜

저장소 master의 루트와 research-loop/context/files 목록을 읽었다. 요약/검토 문서 및 일부 다른 프로젝트 경로는 존재하지만, 이번 접근에서 실제 EU-LEIPZIG 실행 가능한 엔진+고정 board+외부 demand+paired seed 입력의 완전한 묶음을 찾지 못했다. 해당 자료의 위치, 실행 CLI, SKU 허용 분할 목록 및 정밀 단가: not found. 기존 보고서도 같은 한계를 기록했다. 실제 29대 결과, 실제 법규 위반 수, 신뢰구간: **not found**. 이를 합성29의 숫자로 대체하지 않는다.

원 프로젝트 판정 계약: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X011/webgpt.md .

| 검증 단계 | 입력과 정답 | 통과 조건 |
|---|---|---|
| V0 데이터 수입 | DAFJS01 원본 및 파서, Li XLSX | 원본/파생 hash, 26 DAG/82 선택 검사, 크기 보존 및 단위 표기; 알려진 원본 결함 분리 |
| V1 일정 모형 | Li·ALSP·TU/e, 독립 PyJobShop CP-SAT | 원문과 동일 목적·제약 모드에서 feasibility 및 참조하한; 가공/셋업 자원 중복 없음 |
| V2 차량 일정 | FJSPT 2/4/6대 결과, Goel | 공차/실차 배정과 시간창 및 법적 정지 검사. 결과 파일의 시간 제한 통일, 기존 법규 엔진과 대조 |
| V3 물리 적재·분할 배송 | Renault checker, DIMACS/Alkaid | 포장·총량·시간창·차량 적재 위반 0. 예정/추가차량 대회 규칙은 원 대회 검사 모드에서만; 실제 판 29대 고정 |
| V4 독립 합성 소형/29 | §5 코드, 별도 계산 및 예제 이벤트 | 첫 도착만 빠른 반례, 과도한 트립, h>0 능력하락, H 말 미종료를 모두 잡아야 함 |
| V5 실제 판 | 봉인된 기준판, 실제 품목별 q/셋업·승인 이벤트, 외부 수요, 같은 seed | 현 장부·법·수요·작지·정시율 분모 동일, 기존 계약 통과. 미종료/blocked 및 다른 공장의 영향 확인 |

실제 판의 실험 팔: A 현재; A2 같은 물리 완료 분할(추가 점유 포함) + 전량 release gate; B1 A2와 동일 생산 결과 + 승인된 부분 공개, **기존 배차 그대로**; B2 부분마다 독립 운송 요청(부정 대조); B3 기존 제약 내 합적/보류 가능. A2→B1은 release만의 효과, B1→B3는 추가 배차 변화, A→A2는 물리 분할 비용. A→B1의 원 장부·법적·정시 성과가 최종 평가 대상. 빈 복귀, 투어 규칙, 점수, 차량수 및 법적 게이트를 동시에 조정하지 않는다.

q 후보는 실제 승인 포장 입수의 정수배, 분할 품질 승인 가능, 트럭 적재 가능, 부모 주문 수량 보존을 충족한 값만. 허용 q 목록 not found인 SKU에는 가상 분할 금지. 계측한 실제 셋업/포장/이동/도크 시간의 범위를 사용하고, 스트레스 계수 적용 시 동일 외생 입력을 각 팔에 적용. 동일 seed뿐 아니라 외생 수요·고장·생산량 RNG가 정책 분기별 소비 순서에 따라 바뀌지 않도록 키별 스트림 또는 고정 event trace를 사용한다(제안). 입력 해시·법 위반 및 미종료 기록을 반드시 보존한다.

$$
\Delta J_s=J_{B,s}-J_{A,s},\quad
\Delta O_s=OTIF_{B,s}-OTIF_{A,s}.
$$

동일 seed 쌍별 차이, 실제 프로젝트 계약의 비용률 및 비열등 margin으로 평가한다. 표본수/유의수준/신뢰구간 방식/허용 margin의 원 계약 값은 이번에 not found이므로 임의 채택 기준으로 지정하지 않는다. 탐색용 seed와 확인용 seed를 분리하는 것은 제안이다.

반증: ① 수요/법/포장/물질수지/원 장부가 바뀌면 비교 무효; ② 조립 정지 감소가 없거나 추가 운송비/재고비 및 지각비를 보상하지 못하면 가설의 해당 후보 기각; ③ 상류 능력 하락, 신규 blocked/미완료, 신규 법 위반 시 기각; ④ 결과 불확정이면 채택 보류. 원 장부의 지각 누락을 별도 지표로 노출. 단일 참조 스케줄의 makespan 개선과 실제 유한기간 비용 개선을 혼동하지 않는다.

## 7. 미확인 사항 및 증거 수준 최종 정리

| 질문 | 확인 상태 |
|---|---|
| 출고 가능한 소로트 크기·생산·이송 로트 구분의 공개 데이터 | Li V3 및 ALSP 파일 존재 확인. 실제 OEM별 허용 크기·품질 승인 not found |
| 유한 차량의 실험 가능한 데이터 및 참조 시간 | Berterottière FJSPT 직접 파일 확인. 2/4/6대 결과는 직접 비교 가능하나 lot-streaming 개선율 아님 |
| 실제 산업 인바운드의 포장·입고 시간창·재고 상충 | Renault 공식 대회 데이터/checker 확인, 원시 ZIP 실행 not done |
| 지정 논문 자체에서 유한 운송으로 makespan 이득 사라지는 정확한 원시 수치 | not found (기존 일반 조사에서 정성 현상 확인). 공개 원표·코드의 전수 재현 not found |
| 조립 선행 공개 원자료 검사 | DAFJS01 직접 파싱 및 하한 244 확인. 최적 solver 실행 not done |
| 자동차 운전 및 법적 제한 | Goel 공식 ZIP 및 정정 링크 확인. 현 29대 실제 법규 판정 not found |
| 독립 소형망 및 29대 스윕 | 실제 실행 완료, 전부 가상 입력. 실제 판과 원 ledger 계수의 동일성 not found |
| 재사용 가능한 완전 통합 공개 OEM 시뮬레이터 및 입출력 쌍 | not found |
| 실제 라이프치히·레겐스부르크·믈라다볼레슬라프·미카와·아산·스파턴버그의 로트 크기 손익분기 및 paired 29대 결과 | not found |

확립된 사실은 해당 공개 데이터와 실행 패키지의 존재, 확인한 라이선스 및 참조 숫자, 직접 검사한 원자료 구조이다. 공개 설명의 산업 사례는 해당 출처 조건의 증거이지 우리 판의 보편적 성능 보장이 아니다. 합성 계산에서 조건부 개선과 반례를 모두 얻었으나 현장의 분할 효과는 여전히 검증되지 않았다.

## 8. 이 시각이 우리 판에서 바꾸는 것 → 출처

| 권고/바뀌는 검증 방법 | 근거 URL |
|---|---|
| 공정 소로트·추가 셋업 자체는 라이선스 확인된 Li V3 데이터로 단위 검증 | https://data.mendeley.com/datasets/mwrgpx7hhp/3 ; https://doi.org/10.1016/j.cie.2021.107928 |
| 조립 AND 선행과 기계 충돌은 실제 DAFJS01 fixture 및 독립 CP 모델로 대조; 인공 job_id를 작지로 착각 금지 | https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/blob/main/data/fajsp/dafjs/DAFJS01 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/blob/main/data/data_parsers/parser_fajsp.py ; https://pyjobshop.org/stable/ |
| 차량 2/4/6대 참조 및 이동행렬로 유한 차량을 따로 검증, 참조 결과의 time_stop 고정 | https://github.com/lucasberter/FJSPT ; https://doi.org/10.1016/j.ejor.2023.07.036 ; https://doi.org/10.1016/j.ejor.2025.11.020 |
| 자동차 포장품·입고창·트럭 합적·재고 비용은 Renault checker로 따로 시험, 추가 트럭 허용은 대회 모드에서만 | https://roadef.org/challenge/2022/en/instances.php ; https://github.com/renault-iaa/challenge-roadef-2022 ; https://github.com/renault-iaa/challenge-roadef-2022/issues/52 |
| 분할 배송의 외부 수요 보존·경로 용량 검사는 MIT Alkaid snapshot 및 DIMACS 비교 | https://github.com/INFORMSJoC/2024.0606 ; https://doi.org/10.1287/ijoc.2024.0606 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/vrp-with-split-deliveries |
| 법적 차량 가용성은 Goel 데이터·erratum과 공식 법규를 이용해 독립 검사 | https://www.telematique.eu/research/downloads/ ; https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng |
| 첫 도착이 아닌 총정지·원 장부·상류 능력·미종료를 검사하는 반례 fixture 고정 후 실제 29대 paired 실험 실시 | 본 보고서 §5의 직접 실행 코드; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X011/webgpt.md ; 실제 결과 not found |
