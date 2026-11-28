---
id: X009-webgpt-data
question_id: X009
domain: dispatch-loading
source: webgpt-data
title: 응급 대응용 마지막 차량 보호
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #9 — 모든 차를 즉시 쓰는 정책보다 일부 가용성을 미래 긴급 보충에 남기는 편이 나은 조건이 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X009 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X009 — 마지막 가용 트럭 예약 정책을 검증하는 공개 데이터·재현 패키지·벤치마크

- 조사일: 2026-11-28
- 대상: TAKT 지역 제조 물류, 우선 EU-LEIPZIG, 차량 29대.
- 기존 일반 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md (master의 원문을 GitHub 플러그인으로 조회, blob eee54574b3baa0a63ec6901118c3f5233b68b73d).
- 범위: 공개 자료의 입수 방법, 권리, 관측 단위, 검증 가능한 것과 불가능한 것, 알려진 결함/제약, 재현 실험과 반증 계약. 일반 이론을 재서술하지 않고 기존 보고서의 미확인 항목을 우선 보완했다.
- 방법: 일반 웹 검색, 원 저자의 arXiv HTML·출판사 공개 원문/초록·기관 연구기록·공식 데이터 카탈로그·코드 README/목록 조회. Deep Research 미사용. 바이너리 데이터 전체 다운로드, 실행 환경 설치, 외부 모델 실행, TAKT 실판 재실행은 수행하지 않았다.
- 표기: [확립] = 정의·수학적으로 확인되는 결과 또는 해당 조건에서 원 저자가 보고한 결과; [관행] = 특정 도구/기관의 구현·운영 방식; [제안] = 신규 시험/변환/판정 규칙; [미검증] = 제조 분야 이전 및 본 조사에서 실행하지 않은 주장. 'not found'는 이번에 확인한 범위에서 자료나 값의 존재·접근·내용을 검증하지 못했다는 표시다. 공개 열람, 오픈소스, 재배포 허용, 실측 재현 성공은 서로 다르다.

## 0. 결론: 공개 근거를 한 가지 시험으로 합치지 말 것

**조건부 예약을 연구할 수 있다. 다만 29대 실판에 기본 적용할 근거는 아직 없다.** 정책의 논리적 가능성, EMS 대기열의 경험적 효과, 제조 운송의 물리적 적합성, 공장 네트워크 전체 비용의 개선은 별도의 검증 명제다. 서버 예약 연구는 기존 보고서의 Iannoni·Chiyoshi·Morabito(2015, Transportation Research Part E), Yoon·Albert(2018, Health Care Management Science), DuBois·Albert(2022, Journal of the Operational Research Society) 참조. https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1007/s10729-017-9409-3 ; https://doi.org/10.1080/01605682.2021.1999181

이번 관점에서 추가 확보한 주요 증거:

| 우선도 | 증거 | 앞선 보고서에서 달라지는 점 |
|---|---|---|
| 1 | San Francisco CAD 출동 자료 | 호출 ID뿐 아니라 차량 ID별 배정부터 다시 가용 상태까지의 관측을 이용할 수 있다. 다중 출동에 의한 호출 중복을 명시적으로 제거해야 한다. https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3 |
| 1 | Rio 2026 후속 논문의 저자 제공 재현 지침 | 기존 보고서의 Zenodo DOI 미확인을 해소했다. 10개 정책 출력 형식과 명령 확인; 단 실제 아카이브 자체는 열리지 않았다. https://arxiv.org/html/2605.05421v1 ; https://doi.org/10.5281/zenodo.18487224 |
| 1 | EURO Meets NeurIPS 2022 | 미래 요청을 시간별 공개하고, 보류 가능한 주문과 반드시 보내야 할 주문을 나누는 공개 경진대회 컨트롤러. 데이터의 비상업 라이선스 주의. https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 1 | Li & Lim + Drexl | 수거/배송 쌍, 방문별 시간창, 분리형 트레일러 가용성 시험. 차량 예약 정책 자체의 효과는 검증할 수 없다. https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.1007/s10100-020-00690-w |
| 2 | all-states 3L-PDP 재현 저장소 | 각 적재 상태를 다시 검증하는 독립 오라클 후보. 라이선스 미확인과 논문 심사상태 불명을 구분한다. https://github.com/celiomesquita/3L_PDP_public |
| 2 | ambusim, EasyNet, EMSTrack | 다른 구현에서 재배치·우선순위·서비스 단계 검산. 라이선스/원자료/실행 성공을 따로 판정한다. https://github.com/niklasdbs/ambusim ; https://github.com/iolab-uniud/easynet ; https://github.com/EMSTrack/EMS-Simulator |

29대 실판 A/P/R에서 실제 보호 효과, 생산 정지 절감, 보류 비용의 수치와 신뢰구간: **not found**. 아래 소형 수치 예시는 공개 코드나 TAKT를 실행한 결과가 아니라 독립적으로 계산한 명세 검증 예시다.

## 1. 자료의 등급과 취득·사용 계약

[제안] 자료 라이브러리의 레코드를 다음 5단계로 나눈다.

- E1 실제 관측: 외부 호출 도착, 출동, 서비스, 가용 복귀 등이 기록된 행. 동일 사건의 여러 행과 최종 상태 누출을 별도로 검사.
- E2 도시/지역 재현: 실제 도시를 바탕으로 보정하거나 합성한 입력과 모델. 실측과 시뮬레이션을 구분.
- E3 표준 인스턴스/경진대회: 공개 제약과 정해진 입력·정답 또는 점수. 해당 제약의 구현만 검증.
- E4 공개 알고리즘/재현 환경: 소스와 설치 절차. 데이터 라이선스 및 외부 의존성은 별도.
- E5 프로젝트 고유 합성 fixture/실판: 기존 물리·장부의 검사와 실제 29대 정책 차이. 공개 EMS 호출로 제조 수요를 교체하지 않는다.

각 자료마다 source_id, landing_url, download_url, paper_doi, retrieved_at, snapshot_sha256, version_or_commit, data_license, code_license, size_value, size_unit, row_semantics, known_defect, transformation_hash, allowed_use, validation_scope, access_status, execution_status를 등록한다. 용량(MB)·행 수·사건 수·차량 수는 다른 단위다. 실제 파일을 받지 않았으므로 해시·압축 크기·파일별 권리에서 확인되지 않은 값은 not found다.

[확립/권리] 공개 GitHub 저장소 자체는 소스 이용·수정·배포의 일반적인 허락을 뜻하지 않는다. 라이선스 없는 저장소는 코드 이식 대상으로 승인하지 않는다. GitHub 공식 설명: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository . 논문 CC BY와 해당 코드/입력 데이터 권리는 따로 확인한다. 비상업 자료는 게임의 상업적 배포 또는 영리 검증에 자동 포함하지 않는다.

## 2. 원자료: 실제 응급 호출·차량 순환 기록

### 2.1 D01 — San Francisco Fire Department and EMS Dispatched Calls for Service

[확립/공식 메타데이터] 발행기관 San Francisco Fire Department / Department of Emergency Management. DataSF의 nuek-vuh3. 2026-11-27 표시 스냅샷 약 751만 행, 36열, 한 행은 차량 등 대응 자원의 response이고 하나의 call에는 여러 response가 있을 수 있다. 위치는 정확한 개인 주소가 아니라 교차로/호출박스 등 집계된 위치. 매일 갱신되는 자료이므로 이후 행 수는 달라진다.
- 메타데이터/열: https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3
- 연방 카탈로그, CSV/JSON 등 배포 링크 및 라이선스: https://catalog.data.gov/dataset/fire-department-and-emergency-medical-services-dispatched-calls-for-service
- 공식 CSV 배포: https://data.sf.gov/api/v3/views/nuek-vuh3/export.csv?accessType=DOWNLOAD
- 권리: Open Data Commons PDDL 1.0 (카탈로그 명시) http://opendatacommons.org/licenses/pddl/1.0/
- 압축/비압축 실제 바이트, EMS 필터 뒤의 사건 수, 취소·결측 비율: not found (원시 파일 미집계).

관측된 필드: call number, incident number, unit identifier, call type, unit type, entry_dttm, dispatch_dttm, response_dttm, on_scene_dttm, transport_dttm, hospital_dttm, available_dttm, disposition. 정확한 각 값의 시계 일치나 분류 품질은 내려받은 후 검사한다. 메타데이터는 CAD 추출에 소방 관련 추가 정보가 덧붙었다고 명시한다. 출처는 위 DataSF/카탈로그 URL.

[제안] 역할을 분리한 두 테이블을 만든다. 사건 테이블은 call key와 공개시각, 초기 분류, 지역; 차량 서비스 테이블은 call key·unit ID·각 상태전이 시각을 가진다. 동일 호출에 차량 3대가 오면 사건은 1개이고 자원 점유는 3개다. Call number와 incident number의 관계가 일대일이라는 가정은 하지 않는다. 최초 신고시각과 entry 시각의 차이가 있으면 기준을 명시한다. 아래의 a는 선정한 관측 도착시각, d는 배정, r은 출발/응답, o는 현장 도착, f는 다시 가용 시각이다.

$$
W=d-a,\quad T=r-d,\quad R=o-a,\quad B=f-d.
$$

각각 배정 대기, 출발 준비, 호출→현장 응답, 배정→가용 복귀까지의 관측 소요시간 [초]. f 누락은 0으로 치환하지 않는다. 의료 현장 출동 사건 전체의 대기시간과 첫 차량 응답시간은 차량별 응답 행의 단순 평균과 다르다. 첫 적합 차량의 on_scene을 사용하려면 적합 차량 정의를 사전 봉인한다.

가용 복귀는 동일 차량의 관측 점유구간을 합집합으로 모아 계산:

$$
b_v=\frac{|\bigcup_{i:v_i=v}[d_i,f_i)\cap[T_0,T_1)|}{T_1-T_0}.
$$

b_v는 관측된 서비스 점유 시간의 비율(무차원). 실제 근무·고장·정비·다른 출동/근무정보가 없는 경우 전체 기간을 분모로 한 이 값은 호출 가능한 차량의 busy probability와 동일하지 않다. 동시 배정의 겹침, 순서 역전, 환자 미이송, 취소, 위치 결측, 날짜 경계, 시간대(DST)를 별도 품질표에 기록한다. 실제 가용 차량 roster를 모르는 동안 1-b_v를 즉시 출동 가능 확률로 사용하지 않는다.

검증 가능: 도착의 burst, 시간대별 수요, 출동·이송·복귀의 경험적 분포, 점유 종료 기록의 처리, 차량별 사건 중복 제거. 검증 불가: 배정되지 않았을 대체 차량의 반사실 도착시간, 실제 차량의 모든 휴게/정비 상태, 환자 결과와 피해함수, 제조용 BOM·축하중·입고 시각. 관측 CAD의 역사적 대응 자체가 새로운 guard의 인과 효과가 아니다.

### 2.2 D02 — Seattle Real Time Fire 911 Calls

[확립/공식 메타데이터] Seattle Fire Department, kzjm-xkqj. 2026-11-23 메타데이터 약 223만 행, 7열, 행의 단위는 911 call; incident number, call datetime, response type, 위치 관련 열. 갱신 주기 표기는 5분, 권리 Public Domain. 다운로드는 포털 Export/API. 실제 바이트와 분류별 건수 not found.
- https://data.seattle.gov/Public-Safety/Seattle-Real-Time-Fire-911-Calls/kzjm-xkqj

[제안] San Francisco 자료에서 행을 호출 단위로 환원한 결과와 별개로, 시계열의 도착 군집·burst 모형이 도시를 바꿔도 적절한지 확인할 수 있다. 차량 배정/복귀/운전자 ID·위험의 임상 기준·미출동 호출 완전성은 not found. 따라서 EMS preparedness 재현의 직접 입력이라기보다 **도착 스트레스용**이다. 시애틀 경찰 Call Data는 다른 모집단이므로 혼합하지 않는다. 주소를 개인 식별에 사용하지 않고 집계된 구역만 사용한다.

### 2.3 D03 — 이전 보고서의 NYC CAD·NEMSIS 보존, 추가 검증의 경계

기존 보고서가 이미 다룬 자료이므로 새 연구의 주 근거로 중복 계상하지 않는다.
- FDNY, EMS Incident Dispatch Data: https://data.cityofnewyork.us/Public-Safety/EMS-Incident-Dispatch-Data/76xm-jjuj ; https://catalog.data.gov/dataset/ems-incident-dispatch-data . 초기·최종 severity 및 집계 지리의 관측 구조를 앞선 보고서에서 확인했다. 초기 분류만 온라인 입력, 최종 분류는 사후 평가지표로 제한. 이번 추가 원시 행 수, 파일별 라이선스 및 다운로드 실측은 not found.
- NEMSIS Public-Release Research Dataset: https://nemsis.org/using-ems-data/request-research-data/ . 신청 경로가 있는 연구용 활성화 자료. 지역 전체의 순간 가용 차량 상태, 호출 대기열 및 미처리 사건을 완전히 복원하는 공개 원자료는 not found. 이번에는 신청·다운로드하지 않았고 별도 사용약정/크기를 확인하지 못했다.

D01·D02에 없는 임상 결과나 호출 당시 위험 등급을 추정해서 만들어 넣지 않는다. 지역/기관별 분류와 호출 모집단의 차이 때문에 이들을 바로 연결해 하나의 호출·차량 표로 합치지 않는다.

## 3. EMS 재현 코드 및 독립 시뮬레이터

### 3.1 S01 — Guigues·Kleywegt·Nascimento 후속 공개 패키지: 기존 미확인 DOI를 보완

[확립/저자 원문] Vincent Guigues, Anton J. Kleywegt, Victor Hugo Nascimento(2026), *Policies for the operation of an ambulance fleet under uncertainty based on a new preparedness metric*, Journal of the Operational Research Society, 온라인 2026-08-14. 정식 논문 DOI https://doi.org/10.1080/01605682.2026.2716403 . 저자 공개판 2026-05-06 §5–6: https://arxiv.org/html/2605.05421v1 .

**확인된 새 정보**: §6에 Zenodo DOI https://doi.org/10.5281/zenodo.18487224 와 GitHub의 esma2 디렉터리 https://github.com/vguigues/Heuristics_Dynamic_Ambulance_Management 가 명시된다. 이 DOI는 기존 일반 보고서가 not found로 남긴 후속 재현 아카이브의 식별자다. 단, 이번 웹 도구에서 Zenodo 레코드 https://zenodo.org/records/18487224 와 DOI 해석 링크가 열리지 않았다. 아카이브 파일 목록, 바이트 크기, 버전, 체크섬, 자료별 라이선스는 not found. GitHub 최상단에는 확인된 LICENSE 표시가 없었으므로 오픈소스 배포 허용이라고 판정하지 않는다. 이전 연구의 소스는 같은 저장소에 있으며 calls.csv, bases.csv, ambulances.txt, daily_scenarios.zip 등이 공개 목록에 있다. 파일별 원본/합성 구분, 접근권 및 실제 사건 행 수 not found.
- 선행 연구: 같은 저자(2026), *New heuristics for the operation of an ambulance fleet under uncertainty*, Computers & Operations Research 191, 107459, https://doi.org/10.1016/j.cor.2026.107459 ; 저자판 https://arxiv.org/html/2409.09158 . CA, BM, NM, GHP1, GHP2, 변형과 rollout의 참고 구현.
- 후속 연구: 10개 정책(제안 MP + 9개 비교 정책). 원문에서 직교 10×10 구역 및 육각 구역, 30분 시간대, 유형별 비정상 Poisson 보정, 최대 16대에 대해 Markov 방정식 계산을 설명한다. 출처: https://arxiv.org/html/2605.05421v1 .

[관행/재현 지침] Ubuntu, Boost, xtl/xtensor, fmt, Gurobi, OSRM 필요. 저자의 예시 컴파일 명령(아래는 §6을 따른 실행 계획이며 본 조사에서 실행하지 않음):

    cd esma2
    mkdir build
    cd build
    cmake -DESMA_ENABLE_TRAJECTORIES=OFF -DCMAKE_BUILD_TYPE=Release -DESMA_STREET_TRAVEL=ON ..
    make
    ./esma -f test.cfg --amb_setup=rj --n_scenarios=25 --nb_ambulances=6 --nb_bases=6

실제 빌드 후 test.cfg 상대경로를 패키지 구조에 맞게 확인한다. Gurobi 라이선스는 별도 필요하며 OSRM 대신 대권 거리 모드도 제공된다고 저자 원문이 설명한다. 예시 25 반복·6차량·6기지는 데이터 행 수나 29대 실증이 아니다. 결과 파일 이름은 setup_policy_n_ambulances_n_scenarios.txt 규약, 각 시나리오 사건 수 N과 사건별 차량 index·응답시간·배정비용·서비스 종료시각을 기록한다고 명시. 정책 출력명 dummy_queue, markov_preparedness, preparedness, prep2, district, ordered, coverage, centrality, dist_centrality, tipat. https://arxiv.org/html/2605.05421v1#S6

[미검증/저자 보고 결함] 역량이 수요에 비해 작은 경우 MP가 일관되게 좋은 정책이 아니었다. 독립 기지를 가정한 Markov 근사와 실제 기지 간 상호 지원의 차이를 저자들이 원인으로 설명한다. 기지 간 지원이 많은 물류 네트워크에서 특히 중요한 반증 후보. 논문이 제시하는 비용은 EMS 배정비용이며 TAKT 장부 비용이 아니다. 저자 원문 §5–7 https://arxiv.org/html/2605.05421v1 . 논문 최종판과 preprint의 개별 그림 수치 일치, 실행 후 정책별 결과 검산, 코드/데이터 권리 승인: not found.

활용: 먼저 6대 25시나리오 저자 설정을 재현하고 정책별 산출 파일이 같은 외부 사건열인지 검사한다. 그다음 자체 cutoff/priority-only 시험을 작은 공통 모형으로 추가한다. 29대를 지원하는지, 16대까지의 준비도 계산을 확장해도 되는지는 not found이므로 그대로 강제하지 않는다. 대권 거리와 실제 도로 거리는 별도 감도 축이다.

### 3.2 S02 — JEMSS.jl (기존 자원의 라이선스·실행 장애 보완)

Samuel Ridler, Andrew J. Mason, Andrea Raith(2022), *A simulation and optimisation package for emergency medical services*, European Journal of Operational Research 298(3), 1101–1113. https://doi.org/10.1016/j.ejor.2021.07.038 ; https://ideas.repec.org/a/eee/ejores/v298y2022i3p1101-1113.html .
- 입수: https://github.com/uoa-ems-research/JEMSS.jl . Julia Pkg REPL에서 add https://github.com/uoa-ems-research/JEMSS.jl 후 build JEMSS. using JEMSS; include(joinpath(JEMSS.jemssDir, "example/example.jl")).
- 권리: 프로젝트 Apache-2.0. 도시별 외부 원자료에는 별도 출처/라이선스 확인이 필요하다. README는 zip을 빌드에서 풀고 도시별 raw data와 출처·권리를 보관하라고 설명한다.
- 규모: Auckland·Edmonton·Manhattan·Utrecht 4개 도시형 모델. 실제 파일 행 수/압축 바이트 not found. 예시 설정은 sim_config.xml, 차량·호출·기지·도로망 등 파일. 저자 논문은 BartSim과 시뮬레이션 trace/출력 비교로 검증했으며, 특정 현실적 도시 모형에서 100일 시뮬레이션 1초 미만을 보고했다. 이 속도는 다른 모델/TAKT 보장이 아니다.
- 알려진 제한/신고: 도시 모델은 정확한 복제가 아니라 city-like 모델. 첫 실행의 최단경로 전처리, Mapbox 토큰(애니메이션), 최적화 CBC/GLPK 또는 선택적 Gurobi. 이슈 #76 OSM 변환 get_vertices 미정의, #66 예시 실행 실패, #75 차량 인덱스 출력 관련 문의가 공개 이슈 목록에 나타난다. 해당 신고가 현재 모든 환경에서 재현되는지는 not found. https://github.com/uoa-ems-research/JEMSS.jl/issues ; https://github.com/uoa-ems-research/JEMSS.jl/issues/76 ; https://github.com/uoa-ems-research/JEMSS.jl/issues/66 ; https://github.com/uoa-ems-research/JEMSS.jl/issues/75 .
- 검증: 동일 사건열·고정 위치에서 배차·재배치의 이벤트 순서, 저우선 대기, 커버리지, 정책 교체. 검증 불가: 물리 적재 및 BOM, 공장 장부, 법정 운전시간. 논문 검증은 도메인별 시뮬레이터 일관성이지 현실 전체의 인과적 실증이 아니다.

### 3.3 S03 — ambusim: San Francisco 실자료 기반 재배치 벤치마크

Niklas Strauß, Max Berrendorf, Tom Haider, Matthias Schubert(2022), *A Comparison of Ambulance Redeployment Systems on Real-World Data*, IEEE ICDM Workshops, pp. 1–8. https://doi.org/10.1109/ICDMW58026.2022.00010 ; 기관 기록 https://epub.ub.uni-muenchen.de/110129/ ; https://mcml.ai/publications/sbh%2B22/ .
- 입수: https://github.com/niklasdbs/ambusim . README에 데이터는 D01에서 내려받고 data_exploration_sf notebook으로 전처리/도로망 다운로드, pip install . 로 C++·Python 모듈 빌드, python -m EmRL +experiment=experiment_name environment_config=sf 실행.
- 권리: 저장소 루트 공개 목록에서 라이선스 파일/명시적 오픈소스 권리는 not found. D01 원자료 PDDL은 코드에 자동 적용되지 않는다. 원 저자 기관의 공개 초록은 코드가 공개돼 있다고 설명하지만 이용·수정·배포 권리를 대신하지 않는다.
- 규모: SF 단일 실데이터 기반 벤치마크, config/data/src/tests 디렉터리. 원 논문 실제 추출 사건 수·차량 수·실행 반복 수 및 패키지 바이트 not found. 기관 페이지의 전문이 도구에서 차단되었으므로 수치표를 추정하지 않았다.
- 알려진 제한: 공개 저장소 화면에 정식 release가 없었고 빌드/도로망 재생성 및 외부 데이터 스냅샷 고정 필요. 특정 공개 버그는 not found. 저자는 단순 baseline도 상당히 좋은 성능을 낼 수 있다고 보고한다. https://mcml.ai/publications/sbh%2B22/ ; https://github.com/niklasdbs/ambusim
- 검증: 실제 호출 시계열에서 유휴 자원 위치 재배치와 시간 분포 비교, 단순 기준 대비 알고리즘. 검증 불가: 논문 주 문제가 재배치이므로 의도적으로 마지막 자원을 대기시키는 동일 용량 cutoff의 직접 효과, 비선점 트럭 적재/하역, 제조 자재 보호.

### 3.4 S04 — EasyNet: 우선순위 선점 여부와 지역별 보호

Francesca Da Ros, Luca Di Gaspero, Kevin Roitero, David La Barbera, Stefano Mizzaro, Vincenzo Della Mea, Francesca Valent, Laura Deroma(2024), *Supporting Fair and Efficient Emergency Medical Services in a Large Heterogeneous Region*, Journal of Healthcare Informatics Research 8, 400–437. https://doi.org/10.1007/s41666-023-00154-1 ; https://link.springer.com/article/10.1007/s41666-023-00154-1 .
- 입수: 저자 명시 https://github.com/iolab-uniud/easynet . 실제 원자료는 기밀·개인정보로 공개 불가, 익명화 인스턴스 컬렉션을 제공한다고 §6.1 명시. 소스 공개 위치는 확인했으나 이번에 저장소 화면에서 정상 파일 목록/릴리즈를 열지 못했다. 라이선스·압축 바이트·실제 제공 인스턴스 수·설치 명령 not found.
- 규모(논문 실험이지 공개 패키지 크기 아님): §6.1의 실험 입력 기간은 2018-01~2021-12, 시간 지평 7~365일을 11개 설정, 5개 시드 반복, 2 배차 방식으로 110회 시험. 연구가 보고한 계산 시간과 실측 적합도는 현재 엔진에서 재확인하지 않았다. https://link.springer.com/article/10.1007/s41666-023-00154-1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11052746/
- 알려진 제한: 실원자료가 아닌 익명화 인스턴스는 별도로 대표성 검토. 논문은 비긴급 호출 선점 허용·불허의 응답 CDF를 실제 자료와 비교; 녹색 등급에서 차이가 있었다고 보고한다. 호출을 선점하는 것과 이미 출발한 적재 트럭을 전용하는 것은 다른 제약이다.
- 검증: 동일 자원 조건에서 class별 CDF·지역별 서비스 취약성을 따로 평가하는 설계의 참고. TAKT에서 상류 공장과 조립 공장의 피해를 분리하는 근거 구조로 사용. 선점을 기존 팔에 몰래 추가하지 않는다.

### 3.5 S05 — EMSTrack EMS-Simulator: 작은 파이썬 독립 구현 후보

- 프로젝트 EMSTrack, 학술 저자/연도/venue not found. https://github.com/EMSTrack/EMS-Simulator .
- 입수: python3 -m pip install ems-simulator 또는 공개 GitHub 소스. 샘플 연결: https://github.com/EMSTrack/EMS-Simulator-Demos . Python 라이브러리 NumPy, SciPy, Geopy, Pandas, PyYAML, Shapely 필요.
- 권리: 본체 MIT (루트 LICENSE.txt). 샘플 데이터의 파일별 라이선스, 실제 데이터 행 수, 실행 가능한 demo 수 및 패키지 바이트 not found.
- 알려진 제한: README 자체가 문서화 진행 중이라고 표시; 공개 이슈 목록이 이번 열기에서 실패했으며 특정 재현 버그 not found. https://github.com/EMSTrack/EMS-Simulator/issues .
- 검증: 소형 큐·거리·자원 상태 fixture를 TAKT와 별개 코드로 작성할 수 있는 후보. 실제 호출 정확도·cutoff 정책 내장 여부·29대 공장 효과는 not found.

### 3.6 S06 — 기존 NHS 계열 DES와 신규 자료 후보의 한계

NHSX ambulance-DES(일반 보고서) 및 NHS England AmbModelOpen은 구급차의 job cycle과 인계 대기 단계 참고다. 후자는 R simmer 기반, src, example_output, process mining 시각화, nreps 반복과 시나리오 그리드를 명시한다. CAD 및 응급 진료 자료를 연결해 인계에 반영한다는 README 설명. 입수/문서 https://github.com/nhsengland/AmbModelOpen ; https://nhsengland.github.io/AmbModelOpen/ ; 기존 https://github.com/nhsx/ambulance-DES . 코드/데이터 권리, 설치 성공, 실측 데이터 배포 여부·크기, 개별 결함, 학술 venue not found. 독립적인 정량 벤치마크로 확정하지 않고 서비스 단계 명세 참고용으로만 분류한다. EMS의 병원 인계 시간을 공장 도크 시간과 수치적으로 등치하지 않는다.

## 4. EMS 실험 결과 및 재현 가능한 baseline

### 4.1 세 시드 검증 및 추가 offline benchmark

| 논문·원문 | 확인된 결과/기준 | 재현 자료와 결함 |
|---|---|---|
| C.J. Jagtenberg, S. Bhulai, R.D. van der Mei (2017; 온라인 2016), Health Care Management Science 20, 517–531. https://pubmed.ncbi.nlm.nih.gov/27206518/ ; https://doi.org/10.1007/s10729-016-9368-0 | 기존 일반 보고서가 저자판에서 추출한 지각 비율 상대 18% 감소와 평균 390초→535초 악화 사례. 같은 연구의 지표 상충을 보존. | PMID와 DOI/저자 확인; 직접 PubMed 열기는 CAPTCHA. 원저자 PDF https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf 는 이전 보고서에서 사용한 원문. 공개 원시 호출·정확한 실행 패키지와 라이선스/크기 not found. 이번에 숫자를 독립 재계산하지 않았다. |
| A.S. Carvalho, M.E. Captivo, I. Marques (2020), European Journal of Operational Research 283, 1064–1080. https://www.sciencedirect.com/science/article/pii/S0377221719309683 ; https://doi.org/10.1016/j.ejor.2019.11.056 | Lisbon, 통합 배차·재배치, 최근접/원기지 복귀 비교. 출판사 highlights는 차량당 평균 초과시간 2.3분 감소를 보고한다. | 출판사 직접 열기 403, 검색에 표시된 출판사 본문과 대학 연구기록 https://researchportal.ulisboa.pt/en/publications/integrating-the-ambulance-dispatching-and-relocation-problems-to-/ 확인. 관련 박사학위 기록(27.49 MB PDF 표기) https://repositorio.ulisboa.pt/entities/publication/d319cd13-719d-4b91-9b9e-2d74564590de . 호출·차량 원본, 실행 코드, 인스턴스 라이선스 및 크기 not found. 재배치와 예약 효과를 구분. |
| V. Guigues, A.J. Kleywegt, V.H. Nascimento (2026), Computers & Operations Research 191, 107459. https://www.sciencedirect.com/science/article/pii/S0305054826000778 ; https://doi.org/10.1016/j.cor.2026.107459 | CA/BM/NM/GHP 및 rollout, 비예지적 미래 시나리오. | 저자 공개 HTML https://arxiv.org/html/2409.09158 , 공개 코드 https://github.com/vguigues/Heuristics_Dynamic_Ambulance_Management . 원출판사 직접 열기 403. 재현 환경과 후속 Zenodo는 §3.1 참조. |
| C.J. Jagtenberg, P.L. van den Berg, R.D. van der Mei (2017), European Journal of Operational Research 258(2), 715–725. https://doi.org/10.1016/j.ejor.2016.08.061 ; https://repository.tudelft.nl/record/uuid%3A34b8bf49-809e-47fe-8a84-92496b929b7e | [추가] Utrecht 기반 benchmark, online closest idle·DMEXCLP와 모든 미래 호출을 아는 offline optimum 비교. | 원시 인스턴스, 실행 코드, 데이터 크기/권리 not found. 논문과 문제 명세는 접근 가능. Offline은 운영 정책이 아니라 하한. https://www.sciencedirect.com/science/article/pii/S0377221716307007 |

추가 EJOR 논문은 출판사 공개 설명에 late 비율 약 3.5%(closest), 2.6%(DMEXCLP), 1.5%(offline)와 각각 offline 대비 약 2.7배, 1.9배를 별도로 보고한다. 단순히 세 반올림 수치를 나눈 결과와 보고 배율이 다르므로 평균/집계 방식을 모르는 상태에서 재계산해 일치한다고 주장하지 않는다. 이 논문의 최악 경우 경쟁비는 무한대이다(해당 문제의 수학적 결과). 이 수치는 새 29대 제조 정책의 효과나 보편적인 상한/하한이 아니다. https://www.sciencedirect.com/science/article/pii/S0377221716307007

[제안] 공개 EMS 검산에서 다음 baseline을 구분한다.

| 코드 | 행동 | 용도 |
|---|---|---|
| CA | 현재 요청에 가장 빠른 적합 유휴 차량. 없으면 대기 | 문헌과 비교할 간단한 기준 |
| P | 공개된 요청을 위험 등급/aging 순으로 처리, feasible 저위험도 dispatch | 예약 없는 동수의 우선순위 guard |
| R | P에 마지막 실제 호출 가능 조합의 유한 hold만 추가 | 예약의 순효과 |
| MP/DMEXCLP | 공개 정책의 원래 대비도 차량 선택/재배치 | 외부 비교, 처음 A/P/R에 섞지 않음 |
| OFF | 미래 사건열을 아는 최적화 | 사후 오라클/낙관적 하한. 실시간 성능으로 보고 금지 |

관련 원문: https://doi.org/10.1016/j.ejor.2016.08.061 ; https://arxiv.org/html/2605.05421v1 ; 직접 cutoff https://doi.org/10.1016/j.tre.2014.12.012 . 외부 모델의 P/R은 실제로 해당 기능이 내장되어 있다는 주장이 아니라 동일한 계약으로 추가할 시험이다.

## 5. 물류 쪽 독립 벤치마크: 실제 last-callable의 의미

### 5.1 L01 — EURO Meets NeurIPS 2022 Vehicle Routing Competition

[확립/주최 측] Wouter Kool, Laurens Bliek, Danilo Numeroso, Robbert Reijnen, Reza Refaei Afshar, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Eduardo Uchoa, Thibaut Vidal, Joaquim Gromicho(2022), 대회 규칙·경진대회 자료. https://euro-neurips-vrp-2022.challenges.ortec.com/ ; https://ortec.github.io/euro-neurips-vrp-2022/ ; quickstart https://github.com/ortec/euro-neurips-vrp-2022-quickstart .
- 입수: 주최 측 repository clone 또는 archive 다운로드. controller, baseline HGS-VRPTW, static instances, 동적 환경. 대회 종료 후 leaderboard 공개. 독립 참가 구현(OptiML) https://github.com/N-Wouda/Euro-NeurIPS-2022 에도 benchmark_dynamic.py, controller.py 예시. 참가 코드의 별도 라이선스/실행성 not found.
- 라이선스: quickstart 명시 code MIT, instances CC BY-NC 4.0. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://creativecommons.org/licenses/by-nc/4.0/ . 상업용 TAKT에 그대로 동봉·훈련·배포하지 않고 권리 승인 또는 자체 합성 자료로 대체.
- 규모: 고객 200–1000, 도로 기반 비유클리드 duration matrix, 1시간 epoch마다 신규 주문, 실제 요청 특징은 정적 customer base에서 균일 샘플. 10팀 최종 leaderboard가 quickstart에 공개된다. 실제 파일 수·바이트 not found.
- [확립/제약] 목적은 순수 주행시간 합, 시간창은 hard, 차 용량 존재. 차량 수는 실질 제약/목적이 아니라고 주최 측 설명. 보류는 통합 배송 기회를 고려하며, 이번 epoch에 보내지 않으면 시간창을 지키지 못하는 must-go는 보내야 하고 마지막 epoch에는 모두 must-go. 공개 컨트롤러를 통해 epoch별 답을 받는다. 출처 위 주최 측 URL.
- 검증 가능: 미래 요청 공개 시각 차단, 보류 및 강제 해제, 시간창/정책 실행 시간, 같은 인스턴스 재생. 검증 불가: 29대 용량 경쟁, 트레일러/트랙터, 응급 피해, 생산 BOM·라인 정지, EMS 호출의 실측 확률.
- 알려진 구조적 결함(우리 목적 대비): 차량 수 비제약이며 동적 생성이 실제 응급 호출 상관구조를 뜻하지 않는다. 그래서 공식 점수에 last-truck 정책이 유리하다고 해석하면 잘못이다. 29대로 제한한 변형은 공식 대회 결과와 분리하고, 원문 규칙을 변경했다고 manifest에 명시.

[제안] must-go의 교훈은 미래 요청을 모른다는 정보 조건과 유한 보류 종료를 테스트하는 것이다. 원래 물류의 모든 시간창·기존 비용이 자동 보존된다는 뜻은 아니다.

### 5.2 L02 — Li & Lim PDPTW: 수거/배송 쌍과 시간창

Haibing Li, Andrew Lim(2003), *A Metaheuristic for the Pickup and Delivery Problem with Time Windows*, International Journal on Artificial Intelligence Tools 12(2), 173–186. https://doi.org/10.1142/S0218213003001186 . 공식 연구 벤치마크 배포 SINTEF TOP: https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ .
- 입수: 위 사이트의 규모별 zip, documentation, best-known solution.
- 권리: 별도의 데이터 라이선스 문구/상업적 재배포 조건 not found. 벤치마크 열람 및 독립 구현 검사와 게임 번들링은 별개다.
- 크기: 약 100/200/400/600/800/1000 task 규모별 각각 56/60/60/60/60/58 인스턴스, 합 354개(위 수의 합). 하나의 request는 pickup과 delivery 두 task를 갖는다; 고객/요청 수와 행 수를 혼동하지 않는다. 실제 압축 크기는 not found.
- [공식 결함] 원 자료에서 LRC2_10_8, LRC2_10_9 두 인스턴스가 누락되었다고 SINTEF가 명시. 보유 58개를 60개로 보고하지 않는다. 또한 계층적 목적 차량 수 최소→거리 최소, 거리/시간은 Euclidean double precision, 결과 표는 소수 둘째 자리 반올림. 거리만 최적화하거나 정수로 잘라 계산한 결과는 직접 비교할 수 없다고 사이트가 경고한다.
- 검증 가능: 픽업 선행, 동일 요청의 운송 연결, 누적 하중, 하드 시간창, 단일 차량 투어의 feasibility 검사.
- 검증 불가: 3D 배치/축하중/트레일러 분리, 현실 교통시간, 실제 동적 요청, 마지막 차량 대기 및 제조 장부. 거리 최적과 TAKT 비용 최적은 다른 목적.

### 5.3 L03 — Drexl PDPTWT: 트레일러와 견인/적재 상태 분리

Michael Drexl(2021; 온라인 2020), *On the one-to-one pickup-and-delivery problem with time windows and trailers*, Central European Journal of Operations Research 29, 1115–1162. https://doi.org/10.1007/s10100-020-00690-w ; 전문 https://link.springer.com/article/10.1007/s10100-020-00690-w .
- 입수: 원문 §5.1에서 Li & Lim 인스턴스 변환 방법과 Table 1, 결과표/부록 제공. 별도 다운로드 가능한 완전한 C++ 소스 및 변환 인스턴스 아카이브의 정확한 위치 not found. 따라서 직접 변환 구현/해시를 별도로 공개해야 한다.
- 권리: 논문 CC BY 4.0, 제3자 자료 예외 조항. 원문 라이선스는 기반 Li & Lim 데이터 및 C++ 구현의 재배포 허용을 뜻하지 않는다. https://link.springer.com/article/10.1007/s10100-020-00690-w ; https://creativecommons.org/licenses/by/4.0/ .
- 규모: 원문은 6개 규모의 기반 task 인스턴스를 사용한다(약 100~1000 task); 규모별 실제 변환 성공 파일 수, 아카이브 바이트 not found. 소형·중형에서 선형/상수시간 검사를 비교하며, 큰 경우 선형 실행이 길어 상수시간만 사용.
- [원문 변환 규칙] 짝수 번호 방문은 트레일러 접근, 0·4·8… 위치에 분리/환적 지점(PTL) 생성; 시간창 확장; 트레일러 용량 = lorry 용량의 150%; lorry와 lorry–trailer combination 수는 무제한, 단독 lorry 고정비 1000, 결합차 고정비 0(논문 인공 비용 단위).
- [명시된 알려진 함정] 원 Li & Lim 시간창/용량 그대로면 트레일러를 사용할 이유가 없어질 수 있다. 연구가 이를 피하고자 시간창과 비용 등을 변환했다. 결과의 상수시간 검사 속도 향상은 보고 범위 9~142배, 평균 38배(원문 §5.2). 전처리 비용과 단일 스레드 실험 조건 포함, TAKT 실행시간 보장 아님. https://link.springer.com/article/10.1007/s10100-020-00690-w .
- 검증 가능: 결합 상태의 방문 접근성, 트레일러 주차·다시 결합, 분리 후 하중, 적재/하역 시점마다 용량과 시간창, 느린 독립 검사와 빠른 검사 일치.
- 검증 불가: 자유롭게 바꿔 끼우는 tractor–semi-trailer 매칭(논문은 고정 lorry–trailer 짝), 3D 공간과 축하중, 실제 도크 정체, 차량수 예약(무제한), 시간의존 교통. 원문은 PTL의 무한 주차 및 시간 독립 서비스/이동을 가정한다. 이런 가정을 실제 판 제약보다 우선하지 않는다.

[제안] 기존 엔진의 tractor/trailer/load ID와 논문의 lorry/LTC를 억지로 등치하지 않는다. 데이터 변환에는 자원 소유자와 화물 위치를 따로 기록하고, 방문 종료마다 전방 O(m) 검사와 최적화된 검사 결과를 비교한다.

### 5.4 L04 — 3L-PDP와 all-states 순차 적재 재현 패키지

Dirk Männel, Andreas Bortfeldt(2016), *A hybrid algorithm for the vehicle routing problem with pickup and delivery and three-dimensional loading constraints*, European Journal of Operational Research 254(3), 840–858. https://doi.org/10.1016/j.ejor.2016.04.016 ; https://www.sciencedirect.com/science/article/pii/S0377221716302351 . 저자의 reloading ban 후속 working paper 기록 https://journals.ub.ovgu.de/FEMM-WPS/de/article/view/150 ; https://doi.org/10.24352/UB.OVGU-2018-545 .
- 규모: 논문 54개 벤치마크, 5 문제 변형. 원 논문 출판사 공개 설명에서 확인. 후속 working paper는 적재 후 배송 전까지 같은 상자를 옮기지 않는 제약을 다룬다.
- 추가 입수 경로: https://github.com/celiomesquita/3L_PDP_public . 2026 표기 공개 repository, 3L_PDP_instances에 M&B 54개, 3L_PDP_instances_hetero_olist_54에 Hetero-Olist 54개, 균일/순열 ECT control panel 두 디렉터리, Julia 환경, solver/oracle/분석기, scripts, docs/reproduction.md. 저장소 설명은 all-states sequential packing verification 원고용 패키지라고 명시. 신규 원고 학술 저자 전체·심사 통과/venue·파일별 라이선스 및 ECT 원자료 출처, 실제 압축 바이트 not found. 공개 목록에서 라이선스 표시가 없어 코드/데이터 이식 보류.
- 실행 계획(README): julia --project=. -e "using Pkg; Pkg.instantiate()" ; julia --project=. src/validate_hetero_olist.jl ; julia --project=. src/main.jl mip 050_CLUS_2_1.txt 1 4 . Julia 1.12 이상 및 PowerShell launchers, 고정 seeds·기본 300초 탐색 예산. 생성된 raw results는 포함되지 않고 스크립트 재실행으로 만든다고 명시. https://github.com/celiomesquita/3L_PDP_public .
- 알려진 제한: 실행한 결과와 저자표가 일치하는지, 기존 54개의 출처/권리 연쇄가 적절한지 not found. 실제 semi-trailer 축하중·화물 결박·정격·도크의 재현 여부 not found. 패키지를 아직 검증 완료된 oracle로 등록하지 않는다.
- 검증 가능: 중간 방문에서 물건을 빼거나 더 넣는 모든 상태의 적재 feasibility, reloading 금지 모델의 양성/음성 사례. 3D 검사만으로 차량 예약의 경제적 유효성은 판단 불가.

## 6. 자료 연결을 위한 계측식과 데이터 변환

아래 수식은 [제안/유도]이며 외부 논문의 숫자를 제조 데이터에 이식하는 방식이 아니다. EMS 도착·시간창·자원 분리의 출처는 §2–5와 https://arxiv.org/html/2605.05421v1 ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://doi.org/10.1007/s10100-020-00690-w ; 내부 조건 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 6.1 온라인 관측 가능한 긴급 요청과 피해 시한

시각 t [틱], 공개 정보 집합 F_t, 공장 p, 품목 k, 자재 재고 I_pk [품목 단위], 관측된 확정 입고 A_pk 및 배치 계획에서 요구되는 소비 D_pk [같은 단위]. 미래 시나리오 ω에서

$$
I^*_{pk}(u\mid t,\omega)=I_{pk}(t)+A_{pk}(t,u,\omega)-D_{pk}(t,u,\omega).
$$

h_j는 목표 배치/필수 품목세트 j가 처음 부족해지는 절대 틱. 실제 사용 가능한 입고와 BOM 세트 동시 충족 기준으로 계산한다. 현재 공개 정보에서 계산한 하위 분위수 h_j^β(t)와 현재 적합 경로의 예상 사용가능 입고 u_j(t)로 slack s_j=h_j^β(t)-u_j(t) [틱]을 계산한다. 등급 E0 현재 실제 결품정지, E1 임박 손실(사전 기준 피해 이상, slack 부족), E2 시간 민감 일반, E3 보류 시한까지 안전하다고 판단된 낮은 결과, U 불명/불가. 각 등급은 기존 보고서의 설계를 따른다. 정확한 β·공장별 피해 임계·호출률 보정값은 not found. 미래 난수 실현, 공개되지 않은 주문, 사후 final severity는 정책에 제공하지 않는다.

D01·D02는 위험 확률의 측정 방법을 검증하는 외부 자료다. 임상 등급을 원자재 등급으로 그대로 치환하지 않는다. 실제 제조 입력은 동일 공개시각의 작지, 재고, 입고 예약, 설비 진행, 운전자/자산/화물 상태, ETA로 별도 구축.

### 6.2 지리적 대비도와 재료 커버리지의 독립 검증

외부 호출 샘플의 가중치 w_j≥0(무차원 또는 요구량 가중), Σw_j>0, 대응 시한 d_j [틱]. 현재 상태 s에서 지리만 고려한 ETA e_geo,j 및 실제 적합 물류의 최조기 사용가능 시각 e_mat,j [절대 틱]으로:

$$
G(s)=\frac{\sum_j w_j\,1(e_{\rm geo,j}\le d_j)}{\sum_j w_j},\qquad
M(s)=\frac{\sum_j w_j\,1(e_{\rm mat,j}\le d_j\ \land\ {\rm BOMready}_j)}{\sum_j w_j}.
$$

둘은 무차원. 동일 표본/분모에서 재료 ETA는 지리 ETA에 자재 준비·공급처 수거·적재·운행·도크·검수·BOM 결합을 추가해 산출하되, 서로 다른 자원의 경로를 비교할 경우 항상 M≤G라고 단정하지 말고 같은 기준의 지리 하한을 구성한다. M의 각 j를 따로 해결 가능한 것으로 계산하면 동시 요청끼리 자원을 공유할 수 있으므로 이는 개별 커버리지이며, 실제 동시 대응은 조합 자원 배타성을 갖춘 독립 배정 검사에서 재검증한다.

호출 가능 C_j(s)는 현재 운전자·트랙터·호환 트레일러·화물 위치·시간 제약의 적합 조합들에 대한 자원 중복 없는 최대 매칭/집합 패킹의 크기 [조합 수]. 차량 ID 숫자나 트레일러 주차 상태의 수가 아니다. EMS 공개 데이터는 G와 일부 차량 점유를 시험하고, L02–L04는 C_j의 개별 물리 부분을 시험한다. M의 실제 BOM 효과는 내부 판만 검증한다.

각 방문 i에서 화물 k의 위치별 수량 q_{k,a,i} [품목 단위]를 화물 이동 벡터 Δ로 갱신:

$$
q_{k,a,i+1}=q_{k,a,i}+\Delta_{k,a,i},\quad
\sum_a\Delta_{k,a,i}=0
$$

여기서 a는 공급처, 운반체, 목적지 등 닫힌 운송계 안의 위치. 생산/소비 이벤트는 별도 출입 항으로 기록하여 보존식에 반영한다. 모든 운반체 a에 대해 q≥0, Σ_k m_kq≤W_a, Σ_k v_kq≤V_a (m_k [kg/단위], v_k [m³/단위], W [kg], V [m³]). 실제 3D, 적재 접근, 축하중, 차량 호환성은 기존 검사 사용. 수거 전 배송 및 분리 트레일러의 화물 이동 금지. 방문 시간창의 시작/서비스 완료/다음 도착 관계도 검사한다. 예약 guard는 feasibility 검사 결과를 바꾸지 않는다.

### 6.3 조건부 대비도 손실과 hold/release

F_t로 조건화한 미래 호출 시나리오 ω의 확률 π_ω, 미래 평가창 H [틱]. 현재 low 투어 발차 D와 h틱 제한 보류 B를 비교하되 같은 ω를 사용한다. L_E(s,a,ω)는 창 안의 고위험 사건에 기인한 기존 정지·지각 손실 [장부 비용단위 G], 동일 사건 피해를 두 번 배분하지 않는다.

$$
\Delta_{\rm prep}(t,h)=\sum_\omega\pi_\omega[L_E(s,D,\omega)-L_E(s,B,\omega)],\quad\sum_\omega\pi_\omega=1.
$$

$$
\Delta_{\rm hold}(t,h)=\sum_\omega\pi_\omega[J_{\rm other}(s,B,\omega)-J_{\rm other}(s,D,\omega)].
$$

J_other는 기존 장부에서 L_E에 배분하지 않은 나머지 항. 장부가 동일하고 분해가 배타적일 때 Δ_prep−Δ_hold는 기대 J_D−J_B와 같다. 피해 분해가 불가능하면 공식 total J의 짝차와 상류/조립 진단만 쓴다. 예측용 rollout 난수와 실제 판 외부 수요 난수를 분리한다. C_j=1인 의미 있는 고위험 후보가 있고, Δ_prep>Δ_hold, 보류 종료 전 저위험 안전선 충족일 때만 R이 보류한다. 확률이 낮아지거나 차량 추가 가용, 공개 E 도착, 저위험 aging, 만료, 법적 불가 발생 시 다시 검사하고 해제. 보류 시작시각은 재계산으로 계속 초기화하지 않는다.

특수 1호출 근사: 보류로 피할 피해 D_E>0 [G/사건], 확률 q, 보류의 기대 기회손실 C_H [G]이면 qD_E>C_H, 즉 q>C_H/D_E. 조건부 도착률 λ(u) [호출/틱]을 외생 Poisson으로 가정하고 해당 호출이 1개만 의미 있다면 q=1-exp(-∫_t^{t+h}λ(u)du). 여러 요청의 경합, 확률 의존성, 정책이 유발한 결품에는 이 근사가 성립하지 않는다. 실제 제조 q 및 최적 h not found. q=0, h=0, 대체 가용차가 동일한 보호를 제공하는 경우를 음성 대조로 둔다.

### 6.4 burst 입력의 재현과 예측 교정

[제안] D01과 D02의 관측 도착 데이터를 시간대·공간·초기 유형별로 집계. 훈련 날짜와 검증 날짜를 분리한다. 30초 틱을 사용할 경우 실제 초를 그대로 보존한 뒤 tick=ceil((a-T0)/30s) 등 하나의 고정 규칙으로 변환한다. ceil 규칙은 아직 도래하지 않은 사건을 이전 틱에 공개하지 않는 선택이다. 동일 틱 이벤트 순서도 일관되게 고정.

$$
\widehat\lambda_{c,b}=\frac{\sum_{d=1}^{D}n_{c,b,d}}{D\,\Delta_b}.
$$

c 초기 클래스, b 시간대, n 사건 수, D 훈련 일수, Δ_b [분/일]이면 λ는 호출/분. 분산/평균 Fano F=Var(n)/E(n), E(n)>0; 연속 과부하 길이, lag autocorrelation, 시간대별 상위 분위수, 공동 지역 burst를 관측 vs 생성 표본에서 비교. 두 도시의 원시 도착률은 아직 not found(미집계). 독립 Poisson(기준), 실제 과거 블록 replay(상관 보존), 합성 burst(스트레스)를 서로 다른 데이터 원천으로 저장한다. 겹치는 창은 독립 표본으로 세지 않는다.

$$
{\rm Brier}=\frac1N\sum_{i=1}^N(q_i-y_i)^2.
$$

N은 사전 정의한 예측 창 수, q_i는 그 창 안 해당 긴급 사건의 조건부 확률, y_i=1은 실제 해당 사건의 발생. 사건 정의와 시계가 동일해야 한다. 실제 제조 데이터를 사용하지 못했으므로 q 보정과 Brier는 not found. 출처/착안: 저자 Rio 모형의 시간대·공간·유형별 Poisson 보정 https://arxiv.org/html/2605.05421v1 ; 관측 도착 입력 https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3 ; https://data.seattle.gov/Public-Safety/Seattle-Real-Time-Fire-911-Calls/kzjm-xkqj .

## 7. 작은 독립 반례를 먼저 봉인한다 — 29대 burst 분석용 fixture

[제안/자체 계산] 외부 공개 자료에는 29대 TAKT의 원래 네트워크·장부·수요를 그대로 갖춘 인스턴스가 없다(not found). 아래는 29개 물리 자원이 있다는 조건만 가진 수학적 fixture이고, 실제 Leipzig 판 결과도, 공개 EMS 코드 실행 결과도 아니다. 두 미래의 관측 신호가 t=0까지 동일하도록 하며 정책은 어느 미래가 실현될지 모른다.

- 자원 29개, 28개는 최소 t=40까지 다른 기존 작업으로 점유. 29번째만 t=0에 운전자·차량·트레일러·화물 적합 및 법적으로 가용. 비선점. t 단위 틱(30초), 다른 자원 작업은 모든 팔 동일.
- L 요청 t=0에 공개. 서비스 시작부터 usable/완료까지 20틱. 안전 최종 완료 t=36. 낮은 결과.
- E는 확률 q로 t=4에 공개. 시작 후 usable까지 6틱, 완전한 서비스 종료까지 8틱. 피해 시작 t=10. E 미발생인 나머지 미래 확률 1-q.
- A=fixture에서 먼저 공개된 feasible 작업에 work-conserving 배차(실제 TAKT 점수의 복제품 아님); P=현재 E 우선, 저위험 feasible 작업도 즉시 배차; R=P+마지막 조합 최대 6틱 보류. 미래 E가 t=4인지 정책이 아는 것이 아니라, 조건부 위험이 보류 기준을 넘는다고 t=0에 가정한다.
- 창은 t=40까지이며 모든 요청이 종료된다. L/E 경로는 위 서비스 정의 내 적법하다고 가정. 법규 위반·화물 불가능을 해결하는 실판 증거가 아니다.

| 동일 외부 미래 | 팔 | L 시작/완료 [틱] | E 시작/사용가능/종료 [틱] | E 피해 이후 지연 [틱] | 예약 유휴 [truck-tick] |
|---|---|---|---|---|---|
| E 발생 | A | 0/20 | 20/26/28 | 16 | 0 |
| E 발생 | P | 0/20 | 20/26/28 | 16 | 0 |
| E 발생 | R | 12/32 | 4/10/12 | 0 | 4 |
| E 미발생 | A | 0/20 | — | — | 0 |
| E 미발생 | P | 0/20 | — | — | 0 |
| E 미발생 | R | 6/26 | — | — | 6 |

위 수치의 출처는 본 fixture의 정의와 산술(외부 측정 아님). E의 지연은 max(0, usable−10). L은 모든 팔에서 36 이내. R은 E 발생 미래에서 저위험 작업 대기 12틱을 추가하지만 16틱의 긴급 피해 지연을 회피하고, E 미발생 미래에서는 6틱 대기만 만든다. P는 아직 오지 않은 E에 순위를 매겨 자원을 확보할 수 없으므로 이 fixture에서 A=P이다.

기존 정지 비용률이 c_E [G/틱]이고 E 피해 기간 전체에 실제 수요 배치가 정지했다는 제한 가정 아래, E 발생의 정지비 차는 J_R−J_P=−16c_E+δ_J,E (δ는 나머지 장부 항 차이 [G]). 미발생에서는 δ_J,0. 기대 비용차는

$$
E[J_R-J_P]=-16qc_E+q\delta_{J,E}+(1-q)\delta_{J,0}.
$$

실제 임금·감가·연료·재고·작지 지각·BOM 조건의 δ는 not found. 새 유휴세를 공식 장부에 임의로 추가하지 않는다. 예상 예약 유휴는 4q+6(1−q)=6−2q truck-tick; 전체 29×40 truck-tick 대비 (6−2q)/1160. 보류가 E를 늦춤 없이 보호한 비율과 비용 개선은 다른 명제다.

별도 반례: L의 안전 완료를 22로 바꾸면 E가 오는 미래에서 R의 L 완료 32가 L 피해를 유발하고, E가 오지 않는 미래도 L 완료 26으로 4틱 지연된다. 안전선이 이를 사전에 알 수 있다면 R은 보류를 거부해야 한다. 예측이 틀렸다면 손실이 공식 장부에 드러나야 한다. 29대 중 마지막 1대를 남기는 규칙이 무조건 유리하다는 명제의 반례다.

[제안/지표 단위검사] 평균 응답과 지각 비율은 같은 방향일 필요가 없다. 동일 3사건의 가상 응답시간 A=(1,1,11), B=(9,9,9)분, 동일 시한 10분이라면 late fraction A=1/3, B=0, 평균 A=13/3≈4.33분, B=9분. 이 계산은 지표 회귀 테스트용이며 문헌 실측치가 아니다. 실제 문헌의 상충 사례는 §4.1 참조. 관련 직접 예약 연구: https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1007/s10729-017-9409-3 .

## 8. 실제 TAKT 29대 실판: 재현 실험 절차와 비교 계약

내부 프로젝트 개요에는 Leipzig 24,780틱(30초/틱, 약 8.604일), 정지/지각/차량 및 재고 비용 장부, 동일 시드 짝비교가 명시돼 있다. 29대 복귀 선택 시험에서 가용 0대가 90% 안팎이었지만 그것은 X009 예약 실험이 아니다. 기존 데이터와 결과 재사용 범위: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

[제안] 단계별로 독립적인 실패 판정을 남긴다.

| 단계 | 입력/정답 | 비교 | 실패 시 |
|---|---|---|---|
| V0 | §7의 2미래 수학 fixture 및 추가 반례 | A/P/R의 예상 방문·대기·비용차 명세 | guard 논리/이벤트 공개 버그 |
| V1 | D01/D02의 동결된 훈련/시험 스냅샷 | 실제 burst vs 생성 burst의 통계·교정 | 도착/점유 모형 수정 |
| V2 | JEMSS와 권리 승인된 별도 EMS 코드, Rio 재현 명령 | CA/P/R 및 원래 baseline; 동일 사건열 | 외부 모형 내 효과 부재 또는 실행 문제 분리 |
| V3 | L02/L03/L04 표준 사례와 합성 오류 사례 | 방문별 독립 느린 오라클 vs 엔진 빠른 판정 | 호출 가능 조합/물리 검사 수정 |
| V4 | L01 원래 controller 또는 권리 승인된 자체 controller | 공개시각, must-go, 보류 종료 및 고정 결정시간 | 미래 누출/시간창 위반 |
| V5 | TAKT 29대 실제 burst 판 | 동수 A/P/R, 동일 외부 수요/법/장부/복귀 | 정책 경제성 및 보호 검증 |
| V6 | 훈련과 독립한 새 확인 시드 | 사전 고정 계약 및 CI | 불확실 또는 반증, 기본 off 유지 |

A=현재 운영/기준판의 no-reserve 배차(원래 점수 포함). P=A와 동수·법·물리·복귀를 유지하고 공개된 높은 위험 요청의 우선순위만 더한다(저위험 feasible이면 출발). R=P+유한 last-callable reserve. R−P가 예약 순효과, P−A가 우선순위 효과, R−A가 전체 효과. 이동·도크·법적 휴식·차량 선택/tie-break·기존 반환 정책은 P와 R에서 일치. 우선순위 변경 외에 R/P 차이는 예약 행동 하나만 허용한다. 시험 시작 전에 기준판 및 설정·코드·시드·이벤트 hash를 봉인한다.

실판 수요는 외부 demand ID/release/quantity/due를 그대로 재생한다. D01/D02의 EMS 발생률로 덮어쓰지 않는다. 내부 결품 사건은 정책에 따라 다르게 발생할 수 있으므로, 외부 작지/고정 노출 코호트(분모 고정)와 정책별 내생 응급 사건(별도 분모)을 동시에 기록한다. 내생 사건 감소와 발생한 사건에 대한 응답 개선을 구별한다.

권장 스트레스 패널(제안이며 승인된 실제 입력 아님):
- 기존 정상 수요 및 사전에 선정한 높은 부하 seed 그대로.
- 같은 외부 burst를 사용하는 A/P/R; 실제 burst 정의는 baseline의 사전 고정 외부 release 집계로 선정.
- burst가 없는 대조 및 예측 오경보 창.
- 동시 E, 재고는 있으나 차량 없음, 차량은 있으나 재고 없음, 상류 부족이 조립으로 전이되는 판.
- 법적 휴게·트레일러 호환·물리적 접근 제한으로 유휴 자원 아이콘은 있어도 호출 불가.
- 별도 대안 실험으로만 외부 주문의 상관구조/시간대 또는 차량 수를 변경. 공식 29대 비교에 섞지 않음.

EU 도로 법규는 기존 엔진 제약 유지. Regulation (EC) No 561/2006 원문 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 응급 구급차 운행 특례를 제조 차량에 적용하지 않는다. 기존 구현이 갖지 않는 새 제약은 별도의 물리 개선 실험으로만 명시한다.

## 9. 측정·분모와 반증 기준

### 9.1 사건별 및 판별 지표

아래는 [제안] 집계식이며 모든 판에서 정의를 동일하게 봉인한다. N_E는 관측창 안에 공개된 비교 가능 고위험 코호트 사건 수(같은 코호트 ID/동일 공개된 외부 기준), a_j 공개틱, d_j 피해 시한 또는 목표 usable틱, u_j 실제 사용할 수 있게 된 절대틱. 미완료 u_j=+∞로 놓는다. 종료 H 이후 due인 사건은 늦음의 확정 분모에서 제외하거나 별도 추적 창을 사전 등록한다.

$$
f_{\rm late,E}=\frac{\sum_{j:d_j\le H}1(u_j>d_j)}{\#\{j:d_j\le H\}},\qquad
\bar R_E^{(\tau)}=\frac1{N_E}\sum_{j=1}^{N_E}\min(u_j-a_j,\tau).
$$

첫 항은 피해 시한이 관측 가능한 고위험 코호트의 지각 비율, 둘째는 고정 τ틱 제한 응답 평균. 제한 평균은 모든 사건에 동일 관측창 τ를 확보한 경우에만 사용하고 마지막 τ틱 신규 사건을 제외하는 등 사전 선정 또는 보존된 별도 추적창을 적용한다. 지각 비율, p50/p90/p95, 미완료 건수, 저위험 최대/분위 대기, 유효 관측 수를 함께 적는다. 응답은 도착이 아니라 사용가능 입고; 실제 BOM 미충족이면 복구 효과가 아니다. N=0인 비율은 NA. 기존 OTIF 정의(작지 due가 판 내에 있는 것 중 정시 close 비율)는 변경하지 않는다. 관련 문헌 https://doi.org/10.1007/s10729-016-9368-0 ; 내부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

$$
I_R=\sum_t\sum_v1(v\ {\rm callable},\ {\rm low\ feasible},\ {\rm held\ by\ guard}),\quad
\rho_R=\frac{I_R}{29H},\quad \eta_R=\frac{N_{\rm causal\ saved}}{I_R/120}.
$$

I_R truck-tick, ρ_R 무차원, η_R 실제 추가 적시 대응 사건/truck-hour(30초=1/120시간). H는 전체 판 틱 수, 같은 tractor를 중복계수하지 않는다. 분모 I_R=0이면 η_R=NA. P에서도 적시에 갈 수 있었던 사건이나 법적 휴게/정비, 실제 가능한 low 요청이 없는 대기를 예약 이득/비용으로 계산하지 않는다. 보호 사건의 인과적 분자는 같은 시드 P와 또는 검증된 국소 분기 비교로 사건 연결을 확인. 한 사건을 여러 예약 에피소드에 중복계수하지 않는다.

기존 공식 장부 J=J_stop+J_late_closed+J_vehicle+J_inventory+기타 기존 항. 단위 G. 닫힌 지각 비용에만 청구되는 문제는 이 시험 중 장부를 바꾸지 않고, 아래 진단 병기:

$$
J_{\rm open,accrued}=\sum_{i:\mathrm{open\ at}\ H}q_i c_i\max(0,H-d_i).
$$

q_i 작지 수량 [품목 단위], c_i [G/(단위·틱)], d_i due틱. 종료 때 이미 누적된 미결 지각 진단이다. 아직 알 수 없는 추가 지각을 사전 부과하지 않으며 공식 J의 대체가 아니다. 상류와 조립의 J_stop, 정지틱, 새 막힌 작지, 실제 BOM 충족 배치, 수량 보존, 법적 위반을 그룹별로 기록한다. 내부 장부 및 잠정 지각 문제 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 9.2 독립 paired 비교

시드 s별 같은 외부 입력을 가진 Y_R,s−Y_P,s, Y_P,s−Y_A,s 및 Y_R,s−Y_A,s를 계산한다. 판 수 n이 통계적 반복 단위; 사건 행을 독립 반복으로 세지 않는다.

$$
\bar d=\frac{\sum_s d_s}{n},\quad
S_d^2=\frac{\sum_s(d_s-\bar d)^2}{n-1},\quad
CI_{95\%}=\bar d\pm t_{0.975,n-1}S_d/\sqrt n.
$$

d_s와 S_d는 해당 지표 단위. 독립 시드, 짝차 평균의 정규근사 가정. n>1일 때 정의. 분포가 비대칭이면 시드 블록을 단위로 bootstrap; 예비 반복으로 분산 추정 후 확인 반복 수를 사전 봉인. 원래 15짝 복귀 실험의 CI를 예약 실험에 복제하지 않는다. 프로젝트의 기존 짝비교 절차 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md . 실제 예약에 대한 필요 시드 수, 비열등 여유와 원래 계약의 확정 수치 not found. 정책마다 난수 호출 순서가 달라질 수 있으므로 외부 사건열의 동일성은 seed 숫자뿐 아니라 event ID/hash로 검사한다.

### 9.3 하드 반증과 실패 유형

| 검사 | 사전 고정할 판단 | 해석 |
|---|---|---|
| 정책 차이 | R−P에서 고위험 적시 대응 개선/지각률 감소가 최소 목표에 미달 | 우선순위 이상의 예약 효과 없음 또는 검정력 부족 |
| 유휴 | I_R>0이나 원인 연결된 추가 보호 0, 보류 후 만료/오경보 및 낮은 위험 손실이 허용치 초과 | 예약 낭비; 모든 보험형 대기가 매번 성공해야 한다는 뜻은 아님 |
| 경제 | 기존 총비용 계약 악화 또는 상한 미달 | 신규 장부로 성공을 덮지 말 것 |
| 상류/조립 | 각 그룹 정지비·정지틱·막힘·재료 충족이 안전선보다 악화 | 한 그룹을 희생해 다른 그룹만 개선해도 실패 |
| 위험 등급의 이동 | 정책에 의해 생긴 고위험 이벤트가 증가하거나 고정 코호트에서 응답 개선 없음 | 분모 바꿈에 의한 착시 |
| 물리·법·무결성 | stop 후 검사 불일치, 자원 중복 사용, 음수 적재, 새 법 위반, 외부 수요/설정 hash 불일치 | 하드 실패/비교 무효 |
| 평균 vs 꼬리 | late 감소와 평균/p95/최대 대기 악화 상충 | 별도 계약 위반이면 불채택, 한 지표로 승리 금지 |
| 예지성 | 공개되지 않은 데이터·미래 event queue 읽기 | 전 결과 무효; OFF 오라클만 예외 |
| CI | 개선과 악화를 모두 허용, 또는 희소 사건 | 미확정; 운영 도입 보류 |

근거 유형: 외부 문헌이 보여주는 trade-off/심한 부족에서의 한계 https://doi.org/10.1007/s10729-016-9368-0 ; https://arxiv.org/html/2605.05421v1 ; 실제 제조 판단은 내부 장부와 법 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 정확한 임계값은 사전 합의할 신규 설계 값이며 본 조사에서 승인하지 않는다.

## 10. 최소 재현 패키지 계약 — 저장소에 앞으로 보관할 것(제안)

이번 커밋에서는 보고서 1개 외 아무 파일도 생성하지 않는다. 아래는 향후 별도 승인 후 만들 연구 라이브러리 구조다.

| 객체 | 필수 내용 |
|---|---|
| manifest | 데이터/코드 출처 전체 URL, SPDX 또는 원문 권리, 다운 날짜, 원시 파일 SHA256, 행/바이트/사건 단위, parser 버전, train/test 기간, OS/패키지 잠금 |
| calls.csv | scenario_id, external_event_id, observed_tick, region, initial_class, harm_deadline 또는 NA, 원천 real/synthetic/internal, source_row_id |
| assets.csv | tractor_id, trailer_id, driver_id, capability, capacity, coupling, shift/remaining_driving, status 및 공개시각 |
| freight.csv | load_id, request_id, item_id, qty, dimensions/mass, origin/destination, ready_tick; 실제 재고 입고 후 로트 ID 불능은 별도 표시 |
| stops.csv | tour_id, stop_index, before/after state, pickup/delivery IDs, arrival/service/usable tick, feasible/infeasible 원인 |
| decisions.csv | policy, seed, event hash, observation_cutoff, known request IDs, callable set 및 공유 자원, q, Δprep, Δhold, hold start/deadline/release reason |
| metrics.csv | 동일 고정 cohort 수, policy-specific E 건수, 응답/지각/미완료, 유휴/정지/장부/법 위반, 분모 및 단위 |
| checks | 외부 수요 hash, 기준판 hash, 자원/화물 보존, 오라클 접근 금지, P=R(h=0) 동일성, visit oracle mismatch count |
| reproduction.md | 실행 커맨드, 원 환경, 공개 데이터 획득 및 권리 확인, 숫자 재생성 단계, 실패 로그, known limitations |

소형 feasibility 음성 사례: (i) 분리 주차 중인 트레일러에 필요한 화물이 남아 있고 단독 견인차만 이동; (ii) 트레일러 결합 상태 때문에 출입 불가; (iii) 방문 후 무게 합은 맞지만 배송할 화물이 다른 운반체에 있음; (iv) 시간창/휴게 위반; (v) 다음 stop 수거로 용량 초과; (vi) 수거보다 배송 앞섬; (vii) 여러 후보가 동일 트레일러를 공유하여 가용 수를 중복 계산. 양성 사례에는 실제 하차 후 빈 공간, 재결합 및 올바른 화물 이전을 포함. 적재·시간 창의 independent checker에서 오류가 0이어야 정책 검증을 진행한다. 근거 https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.1007/s10100-020-00690-w ; https://github.com/celiomesquita/3L_PDP_public .

[제안] 권리와 재현 상태에 따라 다음 우선 순서를 추천한다. 우선 PDDL/Public Domain 도착자료와 Apache-2.0 JEMSS, MIT EMSTrack/대회 컨트롤러의 코드 부분부터 독립 검산. 그 뒤 Rio/esma2·ambusim·EasyNet·3L-PDP는 데이터/코드별 권리와 파일·환경 접근을 해결한 뒤 도입. Li & Lim/Drexl의 출판 수식과 공개 사례는 별도 출처 보존. 경진대회 비상업 데이터 및 권리 불명 인스턴스는 배포물과 분리.

## 11. 현재 증거 현황과 미확인 항목

| 요구 | 확인 수준 | 현재 결과 |
|---|---|---|
| 공개 EMS 호출/차량 순환 데이터 | 공식 D01 메타데이터 | 행 수, 필드, PDDL 확인. 원시 집계/결측/실측 λ not found |
| 독립 호출 스트레스 | 공식 D02 메타데이터 | Public Domain, 호출 단위 확인. 위험·차량 상태 not found |
| 원저자 재현 코드 | JEMSS/S01/S03/S04 등 원문/README | 일부 명령·권리 확인. 실제 재현 성공 not found |
| 후속 Zenodo 식별자 | S01 저자 원문 §6 | DOI 확인; 실제 archive/license/size not found |
| 온라인 dispatch trade-off | 기존 seed 및 추가 EJOR benchmark | 논문 보고값 확인, 원시 인스턴스와 독립 수치 재생성 not found |
| 동적 보류 경진대회 | L01 | controller와 분리 라이선스 확인; last-vehicle 실증 not found |
| 방문 후 자원/물리 검증 | L02/L03/L04 | 부분 벤치마크와 알려진 구조적 한계 확인; 통합 29대 물리 검증 not found |
| 29대 A/P/R 산술 fixture | 본 보고서 §7 | 두 미래의 기대 판정 유도, 실판 성능 아님 |
| 29대 실제 Leipzig demand burst A/P/R | 실행 기록 not found | OTIF/비용/응급 response/상류/조립/CI 모두 not found |
| 산업 실제 emergency time-to-harm 계수와 관측 신호 검증 | 공개 제조 원자료 not found | 프로젝트 자체 데이터로 보정 필요 |
| 공개 대회 중 제조 BOM·트랙터·트레일러·예약·법·장부 모두를 포함 | not found | 다층 benchmark 조합으로 대체, 실판 검증 생략 불가 |

조사 제한 및 독립 결정: 세 시드의 직접 페이지 열기 일부는 CAPTCHA/403, 저자 공개 HTML 및 검색에서 노출된 출판사·기관 기록으로 확인했다. ambusim LMU 원문 열기 차단, EasyNet 저장소 목록 접근 제한, Zenodo 레코드 열기 실패. 미확인 수치나 권리는 not found 처리했다. 보고서에 있는 모든 새 공식/fixture/평가 단계/29대 합성 스케줄은 연구 설계이며 승인된 구현이나 실측이 아니다. 실제 코드를 실행해 얻은 결과, 외부 dataset의 체크섬/파일 용량, TAKT 비교 장부는 확보하지 못했다. 기본 정책 변경을 권고하지 않으며, 기존 데이터/장부/법규/외부 수요를 바꾸지 않았다.

## 12. 최종 권고 대응표 — 이 관점에서 우리 경우에 달라지는 것

| 변경할 연구 작업/권고 | 직접 근거 URL |
|---|---|
| 호출/차량 대응을 분리하고 arrival→dispatch→usable→available 계측을 먼저 고정 | https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3 ; https://catalog.data.gov/dataset/fire-department-and-emergency-medical-services-dispatched-calls-for-service |
| 다른 도시의 도착 burst로 검증, EMS 발생률을 제조 수요와 혼동하지 않기 | https://data.seattle.gov/Public-Safety/Seattle-Real-Time-Fire-911-Calls/kzjm-xkqj ; https://arxiv.org/html/2605.05421v1 |
| 외부 EMS 기준을 실제로 재현하고 마지막 차량 cutoff를 별도 추가; 자원 부족 때 MP 실패 여부 확인 | https://github.com/uoa-ems-research/JEMSS.jl ; https://doi.org/10.1016/j.ejor.2021.07.038 ; https://arxiv.org/html/2605.05421v1 ; https://doi.org/10.5281/zenodo.18487224 ; https://doi.org/10.1016/j.tre.2014.12.012 |
| 사후 offline oracle과 온라인 정책 분리, 평균·지각률 동시 측정 | https://doi.org/10.1016/j.ejor.2016.08.061 ; https://pubmed.ncbi.nlm.nih.gov/27206518/ |
| 관측 시각 제한과 유한 보류/강제 해제의 컨트롤러 시험 | https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 수거/배송 및 방문 후 가용 트랙터·트레일러·화물의 독립 feasibility 검사 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.1007/s10100-020-00690-w ; https://doi.org/10.1016/j.ejor.2016.04.016 ; https://github.com/celiomesquita/3L_PDP_public |
| 상류·조립 보호를 별도 측정하고 선점 허용은 독립 실험으로만 취급 | https://doi.org/10.1007/s41666-023-00154-1 ; https://github.com/iolab-uniud/easynet ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 코드/데이터 라이선스 분리, 재현 증거와 접근 실패를 등록 | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository ; https://github.com/EMSTrack/EMS-Simulator ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 29대 동수 A/P/R에서 R−P로 예약 효과, R−A로 전체 효과, 기존 장부/법·수요 고정 | https://doi.org/10.1007/s10729-017-9409-3 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 유휴 낭비, 응급 개선 부재, 총비용 또는 상류/조립 안전선 악화 시 반증; 실판 확인 전 기본 off | https://doi.org/10.1080/01605682.2021.1999181 ; https://arxiv.org/html/2605.05421v1 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
