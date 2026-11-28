---
id: X005-webgpt-data
question_id: X005
domain: dispatch-loading
source: webgpt-data
title: 배차 일괄 매칭 간격
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #5 — 혼적을 위해 출발을 미루는 문제와 달리 동시에 여러 후보를 보고 차와 배송을 짝짓는 의사결정 간격 자체의 가치를 알아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X005 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X005 후속 연구 — 합적 불변의 적응형 공동 배차를 검증할 공개 증거 라이브러리

조사일: 2026-11-28. 대상: TAKT 자동차 부품 조달 물류 판의 배차 시점 레버. Deep Research 미사용.

## 0. 결론: 무엇을 새로 검증할 수 있는가

**권고: 무지연 공동 배정부터 검증하고, 적응형 보류는 조건부 실험으로 남긴다. 공개 증거를 세 종류로 나누어 재사용한다.** (i) 승객 호출의 매칭 타이밍과 수급 불균형을 재현하는 실험 자료, (ii) 공장 수거·납품·도크 경쟁과 시간 제약을 검증하는 물류 대회 자료, (iii) 정차마다 변하는 적재·축중 및 독립 자원 제약을 검증하는 물리 벤치마크. 이 셋 중 어느 하나도 29대 자동차 부품 공급망의 장부 효과 전체를 검증하지 못한다.

가장 가치 있는 새 출처는 Huawei/ICAPS 2021 DPDP 공개 시뮬레이터와 2025년 재현성 비판, Wei 등의 420개 여객 수급 시나리오 및 MIT 구현·재현 패키지, Krebs–Ehmke의 실제 차량 제원 기반 축중 인스턴스, Çalık 등의 다정차 팔레트 인스턴스이다. 각각의 증거 역할이 다르다.

| 판정 | 우선 재사용할 자료 | 기대하는 검증 |
|---|---|---|
| 즉시 공동 배정의 정확성 | 작은 완전탐색 오라클; ICAPS DPDP의 공개 체크·입출력 구조 | 동일 후보의 목적값, 중복 예약, 시간 순서 |
| 적응형 보류의 필요 조건 | Wei et al. 2022 코드·420 시나리오; Qin et al. 2021 및 Bao et al. 2026 수치 목표 | 수급·호환성에 따른 대기/픽업 교환관계 |
| 공장 현실 제약 | ICAPS 2021 DPDP 64개 인스턴스; Horváth–Kis 2025 재실행 | 도크 병목·수거/납품·제약 완화 착시 |
| 정차별 물리 검증 | Çalık et al. 2022 데이터; Krebs–Ehmke 2021 데이터 | 하역 후 축중·형상·팔레트·차량 분해 |
| 배차 개선의 실제 경제성 | 자체 29대 짝 실험 | 기존 장부, OTIF, 상류 서비스, blocked 작지 |
| 동일 조건의 공개 자동차 물류 실증 | not found | 외부 자료에서 개선율을 가져오지 않음 |

근거 URL: https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.1016/j.commtr.2022.100058 ; https://github.com/HKU-Smart-Mobility-Lab/simulator-matching-function-validation ; https://doi.org/10.26599/ETSD.2022.9190002 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.17632/4zhjc3sj8d.1 .

### 0.1 기존 조사와의 경계

GitHub 플러그인으로 master의 기존 X005 일반 조사 전체 내용을 조회하였다. 기존 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md (조회 blob SHA 308596df7128458bde45d978db064231b084d12b). 기존 보고서는 배정 수식, 세 시드 논문, TLC, Bao 코드, AMoD2, SciPy, OR-Tools, SUMO, FleetPy, 6개 팔 실험 설계를 이미 다룬다. 이를 재서술하는 대신 원시 입력·정답·검사기·라이선스·실행 계약·알려진 결함을 중점 보강한다. 세 시드 논문은 요구에 따라 최소한으로 재검증하고 수치의 재현 목표를 남긴다.

표기: [확립] 공식 자료에 명시되거나 수학적으로 유도되는 성질; [관행] 대회/연구의 실제 설정; [조건부 실증] 특정 데이터와 모델에서 보고된 결과; [논쟁] 재현성 비판이나 적용이 아직 확정되지 않은 결과; [제안] 이 프로젝트용 설계; [미확인] not found. 논문 공개, 데이터 다운로드, 오픈소스 허가, 완전한 재현은 서로 다른 상태다. 링크·파일 목록·문서 확인은 실제 코드를 설치·실행한 것과 다르다. 이번 조사는 공개 웹 문서와 저자 자료, 프로젝트 기존 보고서를 열람했으며 외부 ZIP/Parquet 전체 다운로드, SHA 계산, 대회 코드 실행, TAKT 실제 판 실행은 하지 않았다.

프로젝트 내부 근거: 00-PROJECT-BRIEF.md(2026-11-28, 잠정 내부 자료; 공개 URL not found). 판은 1틱=30초, Leipzig 24,780틱(약 8.6일), 정지 및 종결 시 지각 장부를 사용한다. 기존 빈 복귀 실험의 29대 조건에서 유휴 차량 0대인 시간 비율이 약 90%였다는 관측은 공급이 충분하다는 가정을 금지한다. 단, 이것은 호환 간선 경쟁 또는 요청 대비 처리율을 직접 측정한 값이 아니다. 29대, 1·5·15분은 사용자 지정 실험 조건이지 외부 논문 최적값이 아니다.

## 1. 공개 증거의 선정 기준과 범위

[제안] 데이터 라이브러리에서 각 자산은 evidence_id, source_url, author_year_venue, version, licence_code, licence_data, download_method, size, input_schema, time_resolution, observable_fields, missing_fields, allowed_validation, forbidden_inference, known_defect, checksum, expected_result, checker_version을 별도로 가진다. 실제 다운로드 전 checksum과 실행 결과는 not found로 둔다. 특히 시뮬레이션 합성자료를 실차 센서 데이터처럼 기록하지 않는다.

| 등급 | 의미 | 예시 |
|---|---|---|
| E1 관측 | 실제 완료 운행의 관측 자료; 정책 반사실은 없음 | TLC, Porto |
| E2 합성/실측 기반 벤치마크 | 입력과 모델 가정이 주어진 계산 사례 | ICAPS DPDP, Li–Lim, Krebs, Çalık |
| E3 코드/결과 패키지 | 구현·실행 방법 또는 표 재현 자료 | Wei, ICAPS, ORTEC |
| E4 내부 짝 실험 | TAKT 동일 외생 조건에서 실제 장부 반사실 | 아직 실행 전 |
| E5 실차 물리 검증 | 독립 측정 축중·적재·시간 정답 | 이 조사에서 통합 자료 not found |

E1~E5는 이 보고서의 증거 분류이며 국제표준의 명칭은 아니다. 동일 자료에 여러 등급을 붙일 수 있다.

## 2. 최우선 신규 자료: ICAPS 2021 Dynamic Pickup and Delivery Problem

### 2.1 다운로드·라이선스·크기·실행 계약

Hao, Jianye; Lu, Jiawen; Li, Xijun; Tong, Xialiang; Xiang, Xiang; Yuan, Mingxuan; Zhuo, Hankz Hankui (2022), *Introduction to The Dynamic Pickup and Delivery Problem Benchmark — ICAPS 2021 Competition*, arXiv:2202.01256 (대회 설명 프리프린트; ICAPS 2021 경쟁 자체와 구분). https://arxiv.org/abs/2202.01256 . 주최자 보고에 따르면 산업 시나리오 기반으로 만들었으며 대회 152팀 참여. 실측 주문을 원본 그대로 공개했다는 의미는 아니다.

공식 시뮬레이터: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition . 저장소 하위 README에서 MIT License 명시를 확인했다. 단, 별도로 배포되는 상위 수상팀 코드와 원 데이터에 개별 권리 표시가 있다면 그것을 우선한다. 데이터 자체의 별도 라이선스 문구: not found. 수상팀 접근 페이지: https://competition.huaweicloud.com/information/1000041411/Winning (후속 논문이 링크; 현재 내려받기 성공과 개별 코드 라이선스: not found).

[관행] Python >=3.6 및 SimPy, README가 명시하는 실행 방법:

    git clone https://github.com/huawei-noah/xingtian.git
    cd xingtian/simulator/dpdp_competition
    pip install simpy
    python main.py

configs.py에서 사례를 선택하고, algorithm/data_interaction의 JSON 파일을 통해 정책과 시뮬레이터가 교환한다. 시뮬레이터는 10분 모의 시점마다 현재 관측을 보내고 알고리즘 결과를 검사한다. 문서상 알고리즘 wall-clock 제한도 10분이며 초과 시 종료한다. 두 10분은 단위의 대상이 다르다. 이 명령은 README 기반 접근 절차이며 실행 성공 보증은 아니다. 소스: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

[확립/공개 사양] Horváth, Markó & Kis, Tamás (2025), *On recent computational results for a dynamic pickup and delivery problem*, Memetic Computing 17, 27, Table 1 및 §2. https://doi.org/10.1007/s12293-025-00462-6 ; https://link.springer.com/article/10.1007/s12293-025-00462-6 . 공장 153곳, 공장 정보·이동거리/시간 정보와 아래 64개 사례가 있다.

| 집합 | 사례 수 | 차량 수 | 주문 수 | 공장당 도크 수 |
|---|---:|---:|---:|---:|
| 1 | 8 | 5 | 50 | 6 |
| 2 | 8 | 5 | 100 | 6 |
| 3 | 8 | 20 | 300 | 6 |
| 4 | 8 | 20 | 500 | 6 |
| 5 | 8 | 50 | 1000 | 6 |
| 6 | 8 | 50 | 2000 | 6 |
| 7 | 8 | 100 | 3000 | 6 |
| 8 | 8 | 100 | 4000 | 6 |

출처: 위 논문 Table 1 https://link.springer.com/article/10.1007/s12293-025-00462-6/tables/1 . 파일 압축 바이트·실험 소요 시간·정확한 다운로드 해시: not found. 29대 사례가 원래 존재한다는 근거도 not found. 20대/50대 사례를 변형해서 29대를 만들면 원본 성적표와는 별도의 파생 실험으로 기록해야 한다.

### 2.2 공개 자료 스키마와 우리 시스템에 대응하는 방법

공식 README의 JSON 필드 및 §2.1 문제 정의에 기반한 매핑(https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1007/s12293-025-00462-6 ):

| 원본 정보 | 단위/의미 | TAKT 대응 및 한계 |
|---|---|---|
| vehicle id, gps_id, cur_factory_id, destination | 차량·위치·다음 목적지 | tractor/driver/trailer 조합 ID가 따로 제공되는 것은 아님 |
| capacity | 표준 팔레트 단위 | kg·m³·축중·형상 적합성으로 바로 변환 불가 |
| operation_time | h | 법정 연속 운전·일일 휴식의 실제 상태 아님 |
| update_time, arrive_time, leave_time | Unix 시각 | 30초 틱으로 변환할 때 반올림 방식 기록 |
| carrying_items | 실린 품목 ID 목록 | 트레일러 화물 원장과 대응 가능, 물리 로트/축중은 별도 |
| item id, order_id, type, demand | 품목/주문, 팔레트 유형, 표준 팔레트 양 | 실제 질량·위치·적층 한계는 not found |
| creation_time, committed_completion_time | Unix 시각 | 발행 시각과 운송 마감; 생산 작지 due와 다름 |
| load_time, unload_time | s | 도크 서비스 소요, 운전 시간과 분리 |
| delivery_state | 0~3 초기/발생/적재/납품 상태 | 물리적 이벤트 이력 검사 |
| delivery_item_list, pickup_item_list | 하역·수거 ID 순서 | 불변 투어의 정차별 변화 및 LIFO 검사 |
| factory/route info | 공장·도크·이동 시간 및 거리 | 공장 연결망/큐, 생산 레시피·재고·조립 보완성 없음 |

ICAPS는 모든 주문 완료 시까지 진행하며, 동적 수거·납품, 동질 차량, 제한 도크 FCFS, 용량 및 LIFO 제약을 사용한다. 대회의 경로 갱신 정책은 재경로화도 허용하는 문제이므로 X005와 그대로 동일하지 않다. 실제 시뮬레이터를 수정하지 않은 원본 모드에서 체크 기능과 점수를 재현한 뒤, 합적·경로 후보를 고정한 별도 wrapper에서 배정 시점만 검증한다. 원본 규칙 중 LIFO나 분할 조건이 TAKT 현행 규칙과 다르면 TAKT 규칙을 바꾸지 말고 두 테스트 프로파일을 분리한다.

[제안] 대회 데이터의 시각 s를 프로젝트 틱으로 바꿀 때 정차 이동/서비스의 지속시간 Δs를 별도로 보존하고, 하드 제약 단위 환산 시 ceil(Δs/30)을 사용한 변형은 원본 초 단위 결과와 구별한다. 시각 반올림으로 주문 발행을 앞당겨 미래를 노출하지 않는다. 최초 원본 정답 비교는 원본 단위 그대로 수행한다.

### 2.3 가장 중요한 알려진 결함: 도크를 완화하면 비교가 무효화된다

[논쟁/재현 실증] Horváth & Kis (2025), Memetic Computing 17:27은 Zhou, Y.; Kong, L.; Yan, L.; Liu, Y.; Wang, H. (2024), *A memetic algorithm for a real-world dynamic pickup and delivery problem*, Memetic Computing 16:1–15의 비교가 대회의 도크 제한을 제거한 변형 문제였다고 지적하였다. 비판 논문은 공개 은상·동상 방법을 64개 사례에 재실행했다. 원본은 도크 6개, 변형은 100개(해당 최대 차량 수와 같아 실질 무제한)다. 비판 연구에 따르면 변형 점수가 앞선 논문 값과 일치했고, 원래 도크 제약 아래 결과에 비해 은상 약 95%, 동상 약 88% 더 좋은 점수를 얻었다. 이는 방법 개선이 아니라 제약 완화의 결과라는 재현 논증이다. 상대 논문의 후속 공식 답변/철회 상태: not found. 출처: https://link.springer.com/article/10.1007/s12293-025-00462-6 (§3–4, Table 2–3); 원 비교 논문의 서지: 같은 논문의 reference 6.

추가 기술 결함도 있다. 비판 연구의 은상 알고리즘이 Set 2의 8개 중 7개에서 시뮬레이터 기술 제약으로 실패하여 simulate_environment.py 128–130행 제거 후 평가했다고 명시한다(해당 연구가 사용한 버전의 행 번호). 금상은 의사결정마다 9분 제한에 도달하는 경우가 있어 재실행 비결정성 문제를 이유로 제외했다. Zhou 방법의 공개 코드가 없어 직접 비교하지 못했다. 출처: https://link.springer.com/article/10.1007/s12293-025-00462-6 (§2.2, §4 Remarks).

**TAKT에서 이 사례가 바꾸는 것:** 후보를 더 많이 쌓으면 도크 도착이 동시화되어 오히려 큐가 커질 수 있다. 이는 여기서는 가설이며 도크를 실제로 측정해야 한다. 도크 수·서비스 시간·FCFS 또는 기존 예약 규칙·대기/휴식 판정의 config hash를 비교 팔마다 검사한다. 도크를 무한대로 한 음성 통제는 별도로만 실행한다. 대회와 TAKT의 목적함수 및 납품 완료 이벤트(대회 도착 기준, 내부 장부는 실제 기존 종결 정의)를 서로 바꾸지 않는다. 외부 점수와 내부 cost unit(CU)을 직접 합산하지 않는다.

## 3. 신규 물리 제약·정차 검증 인스턴스

### 3.1 공개 다운로드 우선순위

| ID·출처(저자·연도·venue) | 얻는 방법, 크기, 라이선스 | 검증 가능 | 불가능/결함 |
|---|---|---|---|
| L1 Çalık, Juwet, Yaman, Vanden Berghe (2022), Mendeley Data v1, *Instances for secure container loading under multi-drop and axle weight constraints* | https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; DOI https://doi.org/10.17632/4zhjc3sj8d.1 ; Download All/TXT, CC BY 4.0. 예시 NII-P7C3M 7품목/3고객; 공개 목록에는 20·22품목 사례도 표시. 전체 파일 개수·총 크기 not found | 다정차 하역, 직사각 팔레트 치수·질량·고객 그룹, 정차별 적재 상태 | 동적 주문 발행·공장 도크·독립 트랙터 배정·실측 축중 원시 정답 not found |
| L2 Krebs & Ehmke (2021), OVGU Open Science, *Instances for the Axle Weight Constraint in Combined Vehicle Routing and 3D Loading Problems* | https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474 ; DOI https://doi.org/10.24352/UB.OVGU-2021-023 ; Semi-Truck_Trailer_2021.zip 241.33 KB, Gendreau_et_al_2006.zip 65.26 KB. 고객 30/60/90/120, 품목 200/400, 품목 유형 10/100. 데이터 라이선스 명시 not found | 차량 실제 제원 기반 추가 축중 정보, 세미트레일러/3D 적재·정차별 하중 검사 | 데이터가 실제 계측 운행 결과라는 증거 not found; 독립 트랙터/트레일러 교환 및 동적 공급 not found |
| L3 Li–Lim PDPTW, SINTEF TOP (2008 게시, 원 연구 Li & Lim 2001/2003 계열) | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; ZIP 및 best-known solutions, 100/200/400/600/800/1000 작업 규모, 각각 56/60/60/60/60/58 사례(합계 354). 명시적 데이터 라이선스 not found | 수거–납품 선행, 시간창, 정차별 용량, 같은 차량 서비스 | 정적 인스턴스. 1000 작업 중 LRC2_10_8, LRC2_10_9가 원 수신 자료에 누락. 거리/시간 정밀도와 목적함수 차이로 타 결과 직접 비교 불가 |
| L4 Drexl, Michael (2021; online 2020), Central European Journal of Operations Research 29, 1115–1162 | https://doi.org/10.1007/s10100-020-00690-w ; https://link.springer.com/article/10.1007/s10100-020-00690-w ; §5.1의 Li–Lim 파생 생성 절차. 완전한 공개 입력 ZIP·라이선스·실행 코드 not found | 트럭/탈착 트레일러의 독립 용량, 접근 제한, 주차·재결합, 정차 후 용량·시간 검사 | lorry+trailer 모델이며 모든 세미트랙터 모델과 동일하지 않음; 정적 공급, 인위적 비용·시간창 |
| L5 Chao의 TTRP 인스턴스, Villegas 연구자 다운로드 | https://juangvillegas.com/download/ ; TTRP test bed 링크. Chao (2002) 원 문제를 이용한 Villegas 등의 연구 자료. ZIP 개수·바이트·개별 라이선스 not found | 트럭만 접근할 수 있는 지점, 트레일러가 있는 경로 등 구조 | 축중 실측·동적 시점·트랙터 교환 정답 not found |

L3 출처가 정수 반올림 목적값과 SINTEF의 이중 정밀도 거리/시간 및 차량 수 우선 목적값이 비교 불가능할 수 있다고 경고하므로, 테스트에서 reference objective와 checker의 단위를 같이 보존한다. 위 표의 크기는 원 페이지 메타데이터이며 직접 압축 해제해서 검사한 값이 아니다.

### 3.2 L1: 그대로 사용할 수 있는 작은 팔레트 사례

관련 논문: Hatice Çalık, Marc Juwet, Hande Yaman, Greet Vanden Berghe (2023, online 2022), *Cargo securing under multi-drop and axle weight constraints*, European Journal of Operational Research 307(1), 157–176, https://doi.org/10.1016/j.ejor.2022.08.031 ; https://www.sciencedirect.com/science/article/pii/S0377221722006749 . 정차 순서를 사전 고정하고 후방에서 하역하며 다른 고객의 팔레트를 이동하지 않는 연구 가정이다. 2D 적재와 축중, 안전 고정 문제의 MIP를 제시한다. 경로 재최적화나 혼적 정책 변경을 요구하지 않는다는 점이 X005에 특히 적합하다. 논문의 별도 exact solver 소스와 완전 정답 좌표 파일: not found.

데이터 형식은 첫 줄 고객 수와 품목 수, 이후 품목 ID·고객 ID·가로/세로 cm·kg이다. NII-P7C3M의 공개 데이터 예시를 고객 단위로 합산하면 다음과 같다(원 데이터에서의 산술 결과, 차량 정답이 아님).

| 고객 ID | 팔레트 수 | 합계 질량 kg | 각 팔레트 평면 치수 |
|---|---:|---:|---|
| 1 | 2 | 1000 | 120×80 cm |
| 2 | 3 | 4500 | 120×80 cm |
| 3 | 2 | 4800 | 120×100 cm |
| 총계 | 7 | 10300 | — |

출처: https://data.mendeley.com/datasets/4zhjc3sj8d/1 (공개 예시). 고객 1→2→3 하역, 중간 추가 수거 없음이라는 별도 합성 가정을 두면 적재 화물 질량은 10300→9300→4800→0 kg이다. 빈 트레일러나 트랙터 질량은 이 값에 포함하지 않는다. 실제 배치 좌표·킹핀 위치·공차 축하중 없이는 각 축의 정답을 계산했다고 주장하지 않는다. 질량 감소가 항상 축중 및 안전 고정 충족을 뜻하지 않으므로 물리 오라클과 결합한다.

### 3.3 L2 및 L4: 정차별 검증과 자원 분리를 어떻게 시험하는가

Corinna Krebs & Jan Fabian Ehmke (2021), *Axle Weights in combined Vehicle Routing and Container Loading Problems*, EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 ; https://www.sciencedirect.com/science/article/pii/S2192437621000157 . 논문은 트레일러 유무의 정역학 축중 공식을 제시하며, 물품 배치 단계마다 축중을 검사해야 한다고 강조한다. L2 데이터에는 기존 3L-CVRP 인스턴스에 실제 차량 정보 기반의 축중 계산 정보를 더한 자료 및 세미트레일러 새 인스턴스가 있다. 차량 모델의 실측 검증과 알고리즘 계산 검증을 구분한다.

Drexl §5.1에서 제시한 파생 데이터의 중요 결함은 원 Li–Lim의 좁은 시간창에서는 트레일러를 굳이 쓰지 않는 경우가 많다는 것이다. 저자는 짝수 인덱스 지점 접근, 4의 배수 지점 주차/환적, 시간창 확장, 트레일러 용량을 lorry의 150%로 설정, 단독 lorry의 고정비 1000 설정 등을 이용해 트레일러가 유의미하게 등장하는 사례를 만든다(단위는 해당 모델의 단위이며 실제 제원이나 비용 아님). https://link.springer.com/article/10.1007/s10100-020-00690-w (§5.1). 이와 같은 사례 생성의 편향을 X005 실험의 기존 물류판에 가져오지 않는다. 별도 물리 모듈 테스트로만 사용한다.

[제안/유도] 고정 투어 b의 정차 j에서 화물 ID별 수량 n_{bjr}, 수거 P_{jr}, 납품 D_{jr} (수량 단위)를 기록한다.

$$
n_{bjr}=n_{b,j-1,r}+P_{jr}-D_{jr},\qquad
0\le D_{jr}\le n_{b,j-1,r}+P_{jr}.
$$

동일 정차에서 수거 후 하역이 허용되는지, 하역 후 수거인지 원 정책 순서를 적용하고 각 작업 중간 상태에서도 검사한다. m_r (kg/단위), v_r (m³/단위), M_j=Σ_r n_{bjr}m_r, V_j=Σ_r n_{bjr}v_r. 분모 및 단위가 다른 팔레트 수와 kg을 동일 값으로 사용하지 않는다.

세미트레일러의 단순 정적 검산 모델(실제 다축·동역학 대체 아님): 킹핀 위치 x=0, 트레일러 축군 x=L (m), 트레일러 공차 질량 m_T (kg)와 그 질량중심 x_T (m), 화물 위치 x_r, 중력가속도 g (m/s²). 질량 환산 반력 K_j,A_j (kg):

$$
A_j=(m_T x_T+\sum_r n_{bjr}m_rx_r)/L,\quad
K_j=m_T+M_j-A_j.
$$

트랙터 자체 질량 m_H, 전축 기준 트랙터 공차 중심 x_H, 휠베이스 l, 킹핀 전달점 x_K (모두 m), 전·후축 질량 환산값 F_j,R_j (kg):

$$
R_j=(m_H x_H+K_jx_K)/l,\quad F_j=m_H+K_j-R_j.
$$

정역학 힘은 위 질량 환산값에 g를 곱한 N이다. F_j+R_j+A_j=m_H+m_T+M_j. 각 축 상한·최소 안정 하중은 기존 제원과 적용 규정에서 가져오며 수치 not found. 위 공식은 이상화된 두 지지점 및 단일 유효 축군에서의 힘·모멘트 평형 유도다. 출처/확장 참고: Krebs–Ehmke https://doi.org/10.1016/j.ejtl.2021.100043 . 정차 전후 결과를 비교하되, 남은 화물의 좌표가 실제로 바뀌면 위치도 갱신해야 한다.

공개 데이터로 검증할 수 있는 것은 입력 제원이 주어졌을 때의 계산 일치와 위반 검출이다. 배치·축군 실제 분포·서스펜션·동적 하중·안전 고정의 실측 타당성은 별도 데이터가 필요하다. 축중 계측을 포함하는 동일 트랙터/트레일러/화물의 연속 정차 공개 원시 사례: not found.

## 4. 여객 호출 공개 기록: 관측과 생성 모델을 분리한다

기존 일반 조사의 TLC 개요를 반복하지 않고 버전, 수급 추정 가능성, 라이선스 및 시간 해상도를 보강한다.

| ID, 제공자/저자·연도 | 얻는 방법·라이선스·크기 | 검증 가능 | 결함과 검증 불가능 |
|---|---|---|---|
| D1 NYC TLC, 2022 HVFHV Trip Records(2023 공개) | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page 월별 Parquet; https://data.cityofnewyork.us/d/g6pj-fsah ; https://catalog.data.gov/dataset/2022-high-volume-fhv-trip-records API CSV/JSON. 2022 총행/월별 바이트 not found. NYC 공공 데이터 이용 조건 https://data.cityofnewyork.us/stories/s/Terms-of-Use/k9k7-3cje ; 표준 CC 라이선스 not found | Bao 재현에 필요한 동일 연도 1–3월 요청·OD·완료 시간의 분포 | 완료 운행 행; 실제 매칭 확정·미서비스 요청·전체 유휴차량 상태 not found; TLC 정확성 보증 없음 |
| D2 NYC TLC, 2025 HVFHV, 2026-10 공개 | https://data.cityofnewyork.us/d/nt46-nv3c ; 공개 메타데이터 약 244M행, 25열, license unspecified | 시간 분포의 외부 연도 검증·대규모 스키마 스트레스 | 학습 연도와 동일 모집단 아님; 재배포 라이선스 별도 확인; 2022를 대체하여 동일 재현이라고 부를 수 없음 |
| D3 Porto Taxi Service Trajectory, ECML PKDD 2015 challenge, Moreira-Matias, Ferreira, Mendes-Moreira 등(저장소 인용 2013; 공개 2015), UCI | https://archive.ics.uci.edu/dataset/339/taxi%2B ; DOI https://doi.org/10.24432/C55W25 ; Download 509.3 MB, train.csv.zip 508.9 MB, 1,710,671건, 442대, 9특성, CC BY 4.0 | 15초 좌표, 완료 운행 궤적·차량 ID, 호출 유형별 비교, 모의 이동 시간/위치 처리 | 결측값 있음; 완료 운행만, 실제 요청 생성/배정 시각과 모든 유휴 이동·포기 요청은 not found. 궤적 예측 대회 정답은 배차 정답 아님 |
| D4 CRAWDAD epfl/mobility, Michal Piorkowski, Natasa Sarafijanovic-Djukic, Matthias Grossglauser, 2008 수집, IEEE DataPort | https://doi.org/10.15783/C7J010 ; tar.gz, 약 500대/약 30일, 저장소 측정 시작 2008-05-17, 종료 2008-06-10. 아카이브 바이트/명시 재사용 라이선스 not found | 차량 위치 시간 흐름의 별도 공급 프록시 | 날짜 범위와 '30일'은 근사 설명이며 완전일수 검증 필요; 요청·배정·취소 이벤트 완전 정답 not found |
| D5 Chicago City Transportation Network Providers Trips 2018–2022 | https://data.cityofchicago.org/Transportation/Transportation-Network-Providers-Trips-2018-2022-/m6dm-c72p ; https://catalog.data.gov/dataset/transportation-network-providers-trips-2018-2022 CSV/JSON; 2018-11~2022-12, 21열, 총행·명시적 라이선스 not found | 도시·시간대별 완료 운행 수, OD, 15분 이상 집계에 대한 외부 검증 | 시각이 최근접 15분으로 반올림, 일부 census tract 숨김; 1·5분 매칭 실증 불가, 15분 창 안 사건 순서도 알 수 없음 |

D1 공식 필드 사전: https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_hvfhs.pdf (2025-03-18); TLC 자료 정확성·완전성 고지: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page . NYC 이용 조건과 과거 버전 보존 주의: https://cityofnewyork.github.io/opendatatsm/publicpolicies.html ; https://data.cityofnewyork.us/stories/s/Terms-of-Use/k9k7-3cje . AWS 자료 레지스트리는 공개 웹 다운로드와 달리 직접 S3 접근에 계정을 요구한다고 안내한다: https://registry.opendata.aws/nyc-tlc-trip-records-pds/ . 기관 공개 데이터의 이용 약관은 코드 MIT 라이선스와 같지 않다.

### 4.1 시간·분모·정보 누락 검정

[제안] 실제 기록 i의 요청시각 r_i, 픽업시각 p_i, 하차시각 d_i (s)로 다음 통계를 계산한다.

$$
Y_i=p_i-r_i,\qquad T_i=d_i-p_i.
$$

Y_i는 관측 가능한 요청→픽업 총 시간(s/trip), T_i는 탑승 이동 시간(s/trip)이다. 실제 매칭 확정시각 m_i가 없으면 Y_i를 W_i=m_i-r_i 및 P_i=p_i-m_i로 식별할 수 없다. 두 항의 합 Y_i만 관측된다. D3 TIMESTAMP는 운행 시작시각이지 배차 요청시각이 아니다(https://archive.ics.uci.edu/dataset/339/taxi%2B). 빈 시간 간격을 유휴/호출 이동/휴식의 확정 레이블로 만들지 않는다.

관측 cohort C의 평균 $\bar Y_C=\sum_{i\in C}Y_i/\# C$ (s/관측 완료 운행), 도착률 $\widehat\lambda_{z,h}=\#\{i:r_i\in h,\ origin_i=z\}/|h|$ (requests/s 또는 requests/min). 분자는 완료 기록에 나타난 요청이지 모든 실제 호출이 아니다. 추정 수급비율을 만들 때 외부에서 생성한 공급 trace는 observed=false로 표시한다. 실제 미서비스·취소 수가 없을 때 전체 호출 분모의 서비스율은 not found. 완료 건만 평균하여 정책이 거절하는 요청을 감추지 않는다.

[제안] 같은 월/지역/시간대를 선택하고 원본 timezone·DST·잘못된 timestamp·누락 존·중복 식별자·거리 이상치를 검사한다. 필터 전/후 분모, 제외 사유별 수, 날짜 범위와 원본 hash를 저장한다. 결측을 조용히 삭제하거나 생성 유휴차량을 역사적 사실처럼 적지 않는다. Chicago는 반올림으로 짧은 창의 사건 순서를 잃으므로 정책 평가보다 수요 강건성 입력에만 사용한다. 근거는 각 공식 데이터 설명 및 NYC 이용 조건이다.

## 5. 신규 공개 구현·재현 패키지·대회

### 5.1 우선 비교표

| ID/저자·연도·venue | 접근과 라이선스/크기 | 검증 역할 | 미확인/제한 |
|---|---|---|---|
| R1 Wei, Feng, Ke, Yang (2022), Communications in Transportation Research 2, 100058 | https://github.com/HKU-Smart-Mobility-Lab/simulator-matching-function-validation ; MIT, Python 3.8, 원시 입력 없이 생성 가능. 연구 420 시나리오, 7 매칭 함수. 코드 압축 크기 not found. 논문 https://doi.org/10.1016/j.commtr.2022.100058 | 수급 변화, 요청/운전자 생성, 배정·픽업·총 대기·이탈 측정 | 여객 이탈·유휴 종료는 공장 주문 규칙과 다름. 동일 최적 매칭 시점 실험은 별도 구현 필요 |
| R2 같은 저자 ETS-Data 재현 패키지(2022), DOI 10.26599/ETSD.2022.9190002 | https://ets-data.sciopen.com/ETSD.2022.9190002 ; ZIP 15.56 KB, 설명 DOCX 19.01 KB. 개별 데이터 라이선스 not found | 논문 표/그림·생성 설정 재현의 단서 | ZIP 내부 원시 로그·정확한 seed·모든 코드 포함 여부 not found; 다운로드 실행 미검증 |
| R3 ICAPS DPDP 2021/2022 | https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; README MIT, 64 인스턴스/153공장, 데이터 별도 명시 라이선스 not found | 공장 도크·발행·배차 checker 및 원본 평가기 | §2.3의 결함과 10분 강제 정책 호출 |
| R4 EURO Meets NeurIPS 2022 Vehicle Routing Competition, ORTEC/주최팀 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 코드 MIT, instances CC BY-NC 4.0. 공식 순위/발표자료 https://euro-neurips-vrp-2022.challenges.ortec.com/ . 전체 ZIP/사례 개수 not found | 분리된 controller/environment, 고정/동적 VRPTW, baseline과 hidden evaluation 구조 | 정적/동적 경로 문제이고 본 배차 문제의 적재/생산비용 정답 아님. 데이터 상용 이용은 NC 제한 |
| R5 DiDi KDD Cup 2020 Learning to Dispatch and Reposition, 공식 starter kit | https://github.com/binyao2020/DiDi-Ride-Hailing ; clone, samples, Dockerfile, environment.yml, local_test.py, run_local.sh. 코드 라이선스·데이터 크기 not found. GAIA 다운로드는 README 연결, 접근 성공 not found | 시점별 관측–행동 API, order-driver 후보, pick_up_eta, 배정과 재배치의 분리 | 완전한 시뮬레이터 서버·실제 경쟁 비공개 test 입력·현재 다운로드 가능성 not found; 경쟁 점수가 TAKT 장부와 다름 |
| R6 Bao et al. (2026), Transportation Research Part C 187, 105644 | https://github.com/baoyiman/A-Timely-Match-A-Deep-Reinforcement-Learning-Approach-for-Ride-Hailing-and-Ride-Pooling-Services ; main 브랜치 Python 파일 16개가 공개 트리에 나타남(ppo 계열 9, simulator 계열 7), 라이선스 not found. 논문 https://doi.org/10.1016/j.trc.2026.105644 | 직접적 타이밍 연구 코드의 비교·상태/행동/기준 정책 감사 | 공개 트리에 README/환경 lockfile/공개 release/전체 데이터 not found. 논문 데이터는 요청 제공. 공개 코드가 재사용 허가를 뜻하지 않음 |

R1~R5는 기존 일반 조사에서 별도 자산으로 다루지 않은 자료를 우선 선정했다. R6은 지정 시드의 재현성 감사만 보강한다. 제3자 패키지 코드 권한이 확인되지 않으면 직접 복사/통합하지 말고 논문의 알고리즘 정의에 따라 독립 구현한다. GitHub 공개 저장소 읽기와 코드 배포 권한은 구분한다.

### 5.2 가장 먼저 돌릴 수급 스트레스 테스트: Wei의 생성 기반 환경

Shuqing Wei, Siyuan Feng, Jintao Ke, Hai Yang (2022), *Calibration and validation of matching functions for ride-sourcing markets*, Communications in Transportation Research 2, 100058. 논문/기관: https://www.sciopen.com/article/10.1016/j.commtr.2022.100058 ; https://doi.org/10.1016/j.commtr.2022.100058 . 논문은 서로 다른 공급/수요 조건의 420개 시나리오와 7개 매칭 함수의 평가를 제시한다. 이는 특정 도시 관측 실차 운행의 420개 실험이 아니라 시뮬레이터의 조건별 실험이다.

공식 MIT 저장소 README에는 main.py, config.py, dispatch_alg.py, simulator_env.py, Evaluate.py, Draw_diagram.py와 생성/저장 기능, drivers.pickle 및 requests.pickle 등이 있다. 예제 config에 request_interval 2 s, 최대 유휴 60 s, 픽업 거리 1000 m, 공간 10000 m 한 변, 격자 1000 m, 운전자 1000명 등이 제시된다. 이것은 README 예제이며 420개 설정 모두가 이 값이라는 뜻이 아니다. 원본은 그대로 실행한 뒤 수급 스트레스용 파생 프로파일을 생성한다.

    git clone https://github.com/HKU-Smart-Mobility-Lab/simulator-matching-function-validation
    cd simulator-matching-function-validation
    pip install -r requirements.txt
    # path.py를 로컬 실행 경로로 설정
    python main.py

출처: https://github.com/HKU-Smart-Mobility-Lab/simulator-matching-function-validation . 재현 표·설명 패키지: https://doi.org/10.26599/ETSD.2022.9190002 ; https://ets-data.sciopen.com/ETSD.2022.9190002 .

[제안] 먼저 코드의 matching rate, mean matching/pickup/total wait의 집계 분모가 전체 발행인지 완료/매칭 cohort인지 실제 Evaluate.py에서 확인한다. 문서만으로 정확한 코드 분모와 결측 처리 결과까지 확인하지 못했으므로 not found. passenger quitting을 TAKT 작지 삭제로 전용하지 않는다. 짧은 창/긴 창, 가까운 공급/멀리 떨어진 공급, 충분한 공급/근균형/심각한 부족의 조합을 생성한다. 특정 공급률을 29대의 차량 대수로 일대일 환산하지 않는다.

### 5.3 두 번째 대회: 재현 환경을 평가기와 정책으로 분리하는 설계

EURO–NeurIPS 2022 quickstart는 controller.py, environment.py, solver.py, instances, baselines, results 및 대회 발표자료를 공개한다. Python 평가 스크립트와 C++ HGS-VRPTW, 코드 MIT 및 데이터 CC BY-NC 4.0이라고 명시한다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://euro-neurips-vrp-2022.challenges.ortec.com/ . 공식 대회의 최종 hidden test 순위와 팀별 코드는 같은 페이지에서 안내한다. 점수 크기를 TAKT 비용에 전용하지 않는다. 숨겨진 원본 test 전체 접근, 실행 시간의 동등성, 모든 팀 코드 라이선스: not found.

[제안] X005도 정책 프로세스는 관측 스냅샷만 받고, 기존 엔진이 실행/제약 검사를 소유하도록 한다. 평가 시드는 별도 유지한다. 향후 실제 게임에 데이터 자산을 넣을 경우 ORTEC의 NC 데이터를 번들로 포함하지 말고 별도 비상업 연구용 경로를 사용하거나 별도 허락을 구한다. 이는 실험 코드와 데이터 권리를 분리하는 권고이다.

DiDi KDD starter kit는 dispatch(observations)와 reposition(observations)를 분리하고, order_id, driver_id, 거리, 위치, 현재 timestamp, 예상 종료시각, reward_units, pick_up_eta(초)를 후보별로 반환하는 구조를 문서화한다. https://github.com/binyao2020/DiDi-Ride-Hailing . 이는 후보 간선 API에 적합한 참고이며 미래 종료 예측을 실제 미래 사건처럼 취급하지 않는다. X005에서는 재배치·합적 변경을 동결한다. 공식 starter kit의 samples/local_test는 API 검증용일 수 있지만 완전한 역사적 환경 재현을 보증하지 않는다.

### 5.4 기존 조사에서 소개한 솔버와 도구의 최소 재사용

기존 보고서에 있던 SciPy, OR-Tools, SUMO, AMoD2 및 FleetPy를 상세히 반복하지 않는다. 본 라이브러리의 목적은 더 큰 여객 엔진을 TAKT에 이식하는 것이 아니라 독립 오라클과 입력/출력 계약을 만드는 것이다. SciPy의 직사각 할당 및 최대화 API: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; OR-Tools assignment 및 공유 자원 제약 참고 https://developers.google.com/optimization/assignment ; https://developers.google.com/optimization/assignment/assignment_teams . 실제 TAKT Node/TS 환경의 설치 버전·성능·솔버 최적성은 not found. 외부 구현은 코드 라이선스와 의존성 라이선스를 확인 후 별도로 선택한다.

## 6. 시드 논문의 정량 재현 목표 — 값 자체보다 재현 가능 범위를 기록

### 6.1 출처 접근 확인

| ID | 저자·연도·venue | 원문 및 조사 상태 | 공개 재현 입력 |
|---|---|---|---|
| S1 | Hai Yang, Xiaoran Qin, Jintao Ke, Jieping Ye (2020), Transportation Research Part B 131, 84–105 | https://www.sciencedirect.com/science/article/pii/S0191261518311731 (직접 접근 403); https://doi.org/10.1016/j.trb.2019.11.005 ; https://hub.hku.hk/handle/10722/308802 (기관 서지·초록, 첨부 파일 없음) | 전체 수치표, 원시 입력, 정확한 최적 창/반경 및 코드·라이선스 not found |
| S2 | Guoyang Qin, Qi Luo, Yafeng Yin, Jian Sun, Jieping Ye (2021), Transportation Research Part C 129, 103239 | https://www.sciencedirect.com/science/article/pii/S0968090X21002527 (출판사 403); https://doi.org/10.1016/j.trc.2021.103239 ; https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning (저자 공개본, CC BY 4.0 표시; Table 1, Fig.10 확인) | Shanghai 기업 궤적·실제 훈련 데이터/코드·재현 seed not found. 논문 라이선스가 회사 원시 데이터의 라이선스는 아님 |
| S3 | Yiman Bao, Jie Gao, Jinke He, Frans A. Oliehoek, Oded Cats (2026), Transportation Research Part C 187, 105644 | https://www.sciencedirect.com/science/article/pii/S0968090X26001324 ; https://doi.org/10.1016/j.trc.2026.105644 (직접 접근 403이나 출판사 색인 Table 1 확인); 저자 공개본 https://www.fransoliehoek.net/docs/Bao26TRC.pdf (기존 일반 조사 확인 경로) | R6 코드 공개, 정확한 논문 생성/훈련/평가 데이터는 요청 제공, 공개 완전 재현 패키지 not found |

S1의 초록에서 반경/간격을 함께 최적화하는 문제를 확인하였으나, X005에서는 반경을 바꾸지 않는다. S2의 Shanghai 궤적을 Porto/NYC로 대체하는 것은 방법의 독립 재현이며 수치의 정확 재현은 아니다. S3도 2022 TLC 원본을 얻는 것과 논문에서 사용한 생성된 요청·공급 상태를 얻는 것은 다른 일이다.

### 6.2 손익분기 재현 목표와 실패 케이스

[조건부 실증] S2 Table 1의 단위 s/trip request, 기존 조사에서 설명한 70% 역사적 공급 표본 조건에서 평균은 즉시 (매칭 3.01, 픽업 675.71, 합 678.72), 고정 (21.20, 525.69, 546.89), ACER (26.95, 513.22, 540.17). 출처: https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning (Table 1). S2는 공급이 근균형인 70% 표본에서 U형 총 대기비용, 심한 부족 및 공급 과잉에서 즉시 선호를 보고하며 50% 이하에서 기다리다 포기하는 승객의 영향을 명시한다(Fig.10, §5.2). 70%는 원 역사적 운전자 표본 비율이지 차량 utilization이나 29대 중 20.3대를 뜻하지 않는다.

[조건부 실증] S3 Table 1은 20회 실행 평균±표준오차이며 ride-hailing을 분리한다. 즉시 (매칭 1.7, 픽업 300.7, 합 302.4), 15초 고정 (16.7, 252.0, 268.7), 60초 고정 (62.5, 235.4, 298.0), 적응 PPO (15.3, 247.2, 262.5). 단위 s/승객. https://doi.org/10.1016/j.trc.2026.105644 (출판사 색인 Table 1). 합승 결과는 합적 고정 조건의 증거로 사용하지 않는다. 15초와 60초에서 총대기는 악화되지만 픽업 시간은 감소한다. 30초 틱의 TAKT에서 15초 직접 구현은 단위 불일치이며 기존 틱을 바꾸지 않는다.

[제안/산술] 보고된 평균들로만 단순 손익분기 민감도를 계산한다. 정책 A가 B보다 매칭 대기를 ΔW>0만큼 늘리고 픽업을 S=-ΔP>0만큼 줄일 때, 시간당 비용비 λ=c_W/c_P (무차원)가 아래 조건에서만 그 두 항의 가중 합을 개선한다.

$$
\Delta J=c_W\Delta W-c_PS,\qquad
\lambda<\lambda^\star=S/\Delta W.
$$

여기서 c_W,c_P는 동일 화폐 또는 정규화 단위/s; 실제 TAKT 정지 위험은 비선형이므로 이 식을 실제 장부로 사용하지 않는다. 표는 논문의 보고 평균에서 직접 뺀 값이고 각 표본의 분모가 완전히 같은지까지 증명하지 못했으므로 저자의 시스템 전체 목적값 재현은 아니다.

| 대조 → 후보 | ΔW (s) | 픽업 절감 S (s) | λ* | λ=1일 때 총 대기 차이(s) |
|---|---:|---:|---:|---:|
| S2 즉시 → 고정 | 18.19 | 150.02 | 8.25 | -131.83 |
| S2 고정 → ACER | 5.75 | 12.47 | 2.17 | -6.72 |
| S3 즉시 → PPO | 13.6 | 53.5 | 3.93 | -39.9 |
| S3 15초 → 60초 | 45.8 | 16.6 | 0.36 | +29.2 (표 총대기 차이 29.3, 반올림) |

계산 출처: S2 Table 1 https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; S3 Table 1 https://doi.org/10.1016/j.trc.2026.105644 . λ*는 공개 시뮬레이션 평균의 사후 산술 예시이지 실제 비용 계수 추정이 아니다. 예를 들어 S2 고정 대비 ACER의 경우 λ가 4면 위 두 항만으로는 ACER의 비용 우위가 사라진다. 따라서 적응 알고리즘을 채택하는 근거로 즉시 대비 개선만 제시하면 안 된다. 최선 고정 대비 작지만 의미 있는 추가 이득이 있는지 검사해야 한다.

실패에 대한 보조 공개 재현 환경으로 R1/R2를 쓴다. 기존 S2의 실제 기업 자료 부족 때문에 정확한 수급 임계치 재현은 not found. R1의 420 시나리오에서 같은 현상이 나타나는지 확인하고, S3의 고정 60초처럼 픽업만 개선되는 음성 사례가 실험에 포함되는지 확인한다. 상류 공장 재고/라인 정지 효과가 있는 실제 29대 화물 판에서의 대응 λ*는 not found.

## 7. 공개 자료를 오라클로 전환하는 최소 수학·계측 계약

이 장은 기존 배정 모형 전체의 재서술이 아니라 각 공개 자산의 입력을 동일한 배차 판정에 연결하는 인터페이스 정의다. 일반 할당 공식 참조: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; 공개 공장 이벤트 구조: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; 동적 공급/요청 생성: https://github.com/HKU-Smart-Mobility-Lab/simulator-matching-function-validation .

[제안] 결정 시점 e는 실제 발행 또는 차량/트레일러 가용 이벤트, 정해진 창 마감, 안전 재평가가 발생한 틱이다. I_e는 e에 실제 알려져 있고 배정할 수 있는 적격 차량 조합, B_e는 이미 발행한 요청의 기존 불변 투어 후보 집합. 아직 도착하지 않은 실제 미래 주문은 제외한다. 예측 복귀는 예측 필드로만 제공한다. A_ib(e)는 합법 운전 상태, 화물/트레일러 적합, 시간·정차별 제약을 모두 통과하면 1. w_ib는 같은 점수 정의에 따른 배정 이득(CU 또는 기존 점수 단위). x_ib=1이면 선택한다.

$$
M(e)=\max_x\sum_{i,b}w_{ib}x_{ib},\quad
\sum_bx_{ib}\le1,\quad \sum_ix_{ib}\le1,\quad
x_{ib}\le A_{ib},\quad x_{ib}\in\{0,1\}.
$$

현재 후보가 서로 중첩하거나 트레일러 등 공유 자원이 있으면 각 실행 후보 c의 선택 y_c를 사용한다. U(c)는 후보가 차지하는 실제 요청, tractor, driver, trailer 등 예약 자원의 집합이다.

$$
\max_y\sum_c w_cy_c,\qquad
\sum_{c:u\in U(c)}y_c\le1\quad(\forall u),\quad y_c\in\{0,1\}.
$$

이 set packing은 기존에 생성된 후보의 선택만 한다. 새 화물 묶음이나 방문 순서를 만들지 않는다. 동일 차량에 여러 후보가 있는 경우를 중복으로 세지 않으며, 무배정은 명시적 허용, 서비스가 필수이면 그에 맞는 미배정 벌점/제약을 원 정책에서 적용한다. 하드 부적합 간선 제거와 soft 비용은 별도다. 모델이 최소화로 바뀌면 전부 미배정이 비용 0이 되는 결함이 없는지 작은 오라클로 검사한다.

정차 시각은 기존 이벤트 의미를 따른다. 도착 a_j, 서비스 시작 s_j, 완료 f_j (tick), 이동 τ_j, 서비스 u_j, 법정 휴식 등 h_j (tick), 기존 시간창 [E_j,L_j] 및 도크 사용 가능 시각 D_j (tick)라면 검산식은 다음과 같다.

$$
a_j=f_{j-1}+\tau_j+h_j,\quad
s_j=\max(a_j,E_j,D_j),\quad f_j=s_j+u_j.
$$

D_j는 실제 기존 큐 규칙으로 계산하며 독립 고정값이 아니다. 하드 마감은 기존 정의에 따라 s_j 또는 f_j≤L_j. 부드러운 지각은 기존 장부로 보낸다. ICAPS의 도크 제약과 L1/L2 적재 검사를 함께 사용하는 이유다. 출처: https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.1016/j.ejtl.2021.100043 .

### 7.1 적응형 보류의 정지 조건(제안)

δ는 현재 epoch 이후 기다릴 추가 틱 수, F_e는 e까지 실제 공개된 정보. $G_\delta$는 새 후보로 재배정하여 얻을 예상 이득, $L_\delta$는 동일 배정 계획을 늦추는 예상 손실, 둘 다 CU 또는 같은 점수 단위로 일관되게 계산한다. 대기 추정 비용 c_r(u)의 단위 CU/(request·tick). 후보가 바뀌면 부품 보완성과 도크 경쟁으로 손익 비가산적일 수 있다.

$$
W(e,\delta)=\sum_{u=e}^{e+\delta-1}\sum_{r\in R_u}c_r(u),\qquad
e^\star=\inf\{e:\widehat G_\delta-\widehat L_\delta\le\epsilon
\ \text{or safety trigger or max window}\}.
$$

$R_u$는 아직 미배정인 발행 요청, $\epsilon$은 추정 불확실성을 고려한 사전 등록 마진(CU), W는 진단용 보류 비용이며 기존 장부에 새로 더하지 않는다. 실제 다음 정보가 들어오면 재평가한다. 시간당 이득이 아니라 동일 전망 기간의 값으로 비교한다. 과도한 공급 부족에서 무조건 큐를 쌓는 정책이 아니라 공급 0이면 실제 해제 이벤트를 기다리고, 양의 feasible edge가 등장하면 긴급도와 새 공급 예측에 따라 즉시 실행할 수 있다. 예측값·정확한 마진/계수는 내부 계측 전 not found. 공개 여객 자료에서 얻을 수 있는 것은 방향성 및 시뮬레이터 스트레스 사례다.

[제안] 수급 지표는 단순 대수보다 호환 그래프를 사용한다. B_e의 서로 겹치지 않는 묶음 수를 n_e라 할 때 최대 매칭 카디널리티 ν_e/n_e를 요청 커버율로, ν_e/|I_e|를 차량 활용 가능 비율로 기록한다(분모 0이면 NA). 중첩 묶음이면 요청의 고유 ID 수 대비 최대 feasible 고유 커버 수를 별도 계산한다. 예를 들어 공급 2대/요청 2개여도 한 차량만 모두 호환되면 공급이 충분하다고 볼 수 없다. 이 값은 물류 실험용 정의이지 논문 공급률 변환식이 아니다.

### 7.2 원본 인스턴스에 연결할 검증 사례

| 사례 | 입력 자산 | 독립 검증 기대값/방법 | 상태 |
|---|---|---|---|
| B01 | L3 Li–Lim 100작업 원본+공개 best-known route | 수거와 납품 선행·정차 용량·시간창. 거리/차량 수 목적 순서 일치 | 정답 실행 not found |
| B02 | L1 NII-P7C3M | 고객 1→2→3 가정에서 10300→9300→4800→0 kg. 실제 위치 및 축중 별도 | 산술 기대값 유도, 실측 아님 |
| B03 | L2 두 ZIP | 원 제원으로 적재 배치의 축중을 독립 정역학 구현과 대조. 중간 하역 후 반력 위반 주입 | ZIP 실행/정답 수치 not found |
| B04 | L4 파생 규칙 | 트레일러 접근 불가, 주차·재결합 및 각각의 용량 점검; 단독 트럭 사례와 비교 | 생성법 확인, 직접 실행 not found |
| B05 | R3 원본 Set 3/4 | 원본 20대·6도크, 공개 체크 결과와 비교. route 변경 금지 wrapper는 별도 | 실행 not found |
| B06 | R3 6 vs 100 도크 변형 | 제약 완화 시 점수 변화를 별도 확인; 수정은 정상 정책 평가에서 금지 | 공개 재현성 비판 확인, 자체 실행 not found |
| B07 | R1/R2 수급 생성 | 근균형/심각 부족/과잉에서 ΔW·ΔP·서비스율이 어떻게 바뀌는지 | 420 설정 연구 확인, 자체 실행 not found |
| B08 | D1 2022년 1–3월 및 D3 | timestamp 순서, OD, 요청→픽업 관측값/15초 GPS 시간 변환 | 파일 다운로드·실측 분포 계산 not found |
| B09 | 자체 합성 2×2 가중치, 독립 완전탐색 | [[10,9],[8,0]]에서 순차 10, 최적 17. 무지연 이득만 분리 | 수학적 정답, 구현 실행 not found |
| B10 | 자체 합성, R5 후보 API에서 착안 | 두 트랙터가 같은 트레일러/같은 요청을 동시에 확정하지 않음; 불가능 간선 0개 | 제안, 실행 not found |

B09는 첫 번째 차량이 첫 번째 요청을 greedy로 선택하는 경우에 한한다. B10의 '불가능 간선 0개'는 선택 결과에 포함된 불가능 간선의 수가 0이라는 뜻이다. 해당 출처 URL은 §2~5 및 표의 자산 ID에 대응한다. 합성 사례를 실제 도로/장비의 검증이라고 주장하지 않는다.

## 8. 29대 실험: 공개 벤치마크를 내부 실험 계약에 가져오는 방법

이 장은 사용자 지정 비교를 실행 가능하게 만드는 제안이며 결과는 not found. 기존 판의 장부·법정 제약·외부 수요·합적 규칙은 그대로 보존한다. 프로젝트 브리프(공개 URL not found), S3의 시점별 비교 설계 https://doi.org/10.1016/j.trc.2026.105644 및 공개 대회 제약/환경 분리 https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart 에서 착안한다.

### 8.1 팔과 동결 항목

| 팔 | 29대 공통 조건에서의 차이 | 단위 |
|---|---|---|
| A0 | 현행 이벤트 기반 순차 배정 그대로 | 추가 hold 0 |
| A1 | 같은 이벤트, 동일 시점 전체 후보 공동 최적화 | 추가 hold 0 |
| A2 | 같은 공동 솔버, 고정 1분 창 | 2틱 |
| A3 | 같은 공동 솔버, 고정 5분 창 | 10틱 |
| A4 | 같은 공동 솔버, 고정 15분 창 | 30틱 |
| A5 | 동일 솔버, 적응형 트리거, 사전 제안 최대 15분·매 틱 재평가·긴급 즉시 | 0~30틱, 실제 분포 보고 |

최대 15분은 외부 데이터에서 검증된 안전 한계가 아니며 이 보고서가 지정 창을 이용해 제안한 상한이다. 고정 창은 t=0에 정렬하고 해당 틱 모든 원 엔진 이벤트를 반영 후 solve한다는 실험 정의를 사전 확정한다. 기존 규정이 요구하는 안전 중단은 모든 팔에 적용하며 예외 트리거를 기록한다. A2~A5는 동일 후보 점수, 동일 물리 조건, 동일 비호환 필터, 동점 결정 방식을 사용한다. 새 RL/새 재배치/거리 반경/합적 개선을 동시에 넣지 않는다.

두 가지 동일성 검사를 한다. (i) 작은 재생 실험에서는 동일 후보 ID·포함 요청 ID·정차 순서·발행시각을 봉인하여 순수 배정 비교를 한다. (ii) 전판에서는 기존 묶음 생성기의 버전과 입력 규칙을 고정하되 정책의 생산/재고 결과에 따른 내생 요청 변화는 실제로 발생할 수 있게 둔다. 동일 원시 외부 수요와 확정된 묶음의 불변성을 확인하며, 정책이 만든 서로 다른 내생 요청을 억지로 같게 만들어 인과를 왜곡하지 않는다. 정차 순서나 적재 구성 변경은 동일 X005 결과로 처리하지 않는다.

동결 목록: 초기 재고·플릿 29대·공장 수/위치·차량 제원·운전자·트레일러·적재 규칙·도크·이동/서비스 난수·합적 버전·외부 작지 발행 및 수량·공장 레시피·기존 법정 카운터·장부 요율/종결 정의·평가 종료 틱. seed 동일성은 외생 이벤트 trace hash로 검증한다. 확정 기준판의 정확한 seed·판정 계약의 허용 비용/OTIF 마진 수치: not found. 문서 밖에서 임의로 바꾸지 않는다. 내부 brief의 법정 모델과 실제 현지법을 구별한다; EU 규정의 공식 원문은 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 이며 다른 지역 판의 규칙을 이 숫자로 덮어쓰지 않는다.

### 8.2 장부를 바꾸지 않는 지표·분모

H=24,780 ticks; 1tick=30s. C는 기존 총 장부(CU)이며 단순 진단용 지표를 별도 추가한다. 아래는 정의/제안이지 외부 논문의 실제 단위라고 주장하지 않는다. 생산 작지와 운송 요청을 분리한다.

| 지표 | 수식/분모 및 단위 |
|---|---|
| 기존 비용 | C=C_idle+C_late+C_truck+C_inventory+C_other, CU/run. 원 장부 항목과 정확한 계상 사용 |
| 기존 지각 | Σ_{j:closed by H} q_j k_j max(0,f_j-d_j), CU/run; q_j 수량, k_j CU/(수량·tick), f_j 종결, d_j due tick |
| OTIF | # {due가 평가 기간 내이고 due 이내 종결}/# {due가 평가 기간 내인 모든 작지}. %; 미종결은 분자 제외, 분모 포함 |
| 말단 지각 노출 | Σ_{j:open at H}q_j k_j max(0,H-d_j), CU/run의 진단 하한. 기존 비용에 합치지 않음 |
| 매칭 대기 | W_r=min(m_r,H)-ρ_r, tick/request (미배정 m_r=H); r는 발행 cohort. p50/p95 및 미배정률 별도 |
| 픽업 지연 | p_r-m_r, tick/실제 픽업 요청; 미픽업률 및 절단 지표 별도 |
| 납품/상류 서비스 | 완료된 고유 요청/해당 발행 cohort, 그리고 납품량/발행량을 별도. 상류 공장 및 품목별 표시 |
| 도크 대기 | Σ_j (s_j-a_j), tick/stop 또는 truck-tick 총량, 분모 실제 정차 수. 공장별 큐 최대 및 p95 |
| blocked | 기존 작지 차단 판정의 고유 작지 수 및 차단 틱. 새 차단 ID와 원인 기록, 기존 정의 변경 금지 |
| 공차 | 무화물 이동거리 km 및 무화물 운전틱/전체 운전틱 %, 픽업 접근/복귀 분리 |
| 하드 위반 | 실제 stop-event 위반 수, 계획상 위반 수, 법적 위반 수. 분모 stop 수/여행 수 별도 기록 |
| 적응형 결정 | hold 틱/전체 배정 가능 틱, 선택 창 분포, 간선 수, solver ms/epoch, 목적값, timeout률 |
| 유휴 0 | # {ticks with eligible vehicles=0}/H, %, 전체 플릿 대수 아님 |

프로젝트 출처: 내부 00-PROJECT-BRIEF.md(공개 URL not found). 도크 위험 참고: https://doi.org/10.1007/s12293-025-00462-6 . 여객 대기 분해: https://doi.org/10.1016/j.trc.2021.103239 ; https://doi.org/10.1016/j.trc.2026.105644 . 대기 절단값은 서비스가 그때 완료되었다는 의미가 아니다. 서비스 cohort를 미완료 때문에 버리지 않는다.

### 8.3 짝 실험·기전 반증

[제안] 각 seed s에서 기존 장부 C_a,s와 기준 C_0,s를 기록한다. $\Delta C_s=C_{a,s}-C_{0,s}$ (CU), $r_s=100\Delta C_s/C_{0,s}$ (%)이며 C_0,s=0이면 NA, $o_s=100(OTIF_{a,s}-OTIF_{0,s})$ (%p, OTIF가 0~1일 때). 독립 시드 짝 n개의 평균과 표본표준편차로 95% t 구간을 계산한다.

$$
\bar\Delta=\frac1n\sum_s\Delta C_s,\quad
s_\Delta=\sqrt{\frac{\sum_s(\Delta C_s-\bar\Delta)^2}{n-1}},\quad
CI=\bar\Delta\pm t_{0.975,n-1}s_\Delta/\sqrt n .
$$

작은 n 및 비대칭에서는 원시 짝 결과와 paired bootstrap 등을 보조 제시한다. 본 조사는 n을 확정하지 않는다. 공통 난수의 근거: Glasserman, Paul & Yao, David D. (1992), *Some Guidelines and Guarantees for Common Random Numbers*, Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 같은 seed 숫자만으로 난수 소비 순서 동일성이 보장되는 것으로 간주하지 않는다. 기존 계약이 있으면 그것을 우선하고 개발/평가 시드를 분리한다.

세 분기 기전 검사: 동일 상태에서 I=지금 공동 배정, H=δ만큼 지연하되 기존 후보/계획을 유지하고 적법성 재검사, J=δ 후 관측된 풀에서 공동 배정. 동일 외부 입력 및 전망 구간의 원 장부 비용 C_I,C_H,C_J를 사용한다.

$$
L_\delta=C_H-C_I,\quad B_\delta=C_H-C_J,\quad
G_\delta=B_\delta-L_\delta=C_I-C_J.
$$

L은 실제 추가 지연 손실, B는 새 정보에서 재배정 이득, G는 순효과(CU). H가 더 이상 실행 불가능한 경우는 안전 실패로 분류하고 단순 동일 계획 손익이라고 적지 않는다. epoch별 기전 수치를 더해 전판 비용 절감으로 간주하지 않는다. A1–A0은 동시성 효과, A2~A5–A1은 순수 보류 효과, A5–개발 세트에서 미리 선정한 최선 고정은 적응형 추가 가치다. 공개 벤치마크의 점수로 이 장부를 대체하지 않는다.

| 반증/판정 조건 | 결론 |
|---|---|
| A1이 같은 후보의 가산 목적값에서 순차 기준보다 낮음 | 오라클·후보·제약·동점 처리 결함. 경제성 이전에 구현 실패 |
| 공동 이득 Bδ ≤ 지연 손실 Lδ, 전판 비교에서도 개선 없음 | 해당 조건의 의도적 보류 가설 기각; 무지연 유지 |
| A5가 A1보다 좋아도 최선 고정보다 계약상 이득 미확인 | 적응형 추가 복잡성 채택 보류 |
| 상류 서비스 악화 또는 신규 blocked 작지 발생 | 평균 비용 감소만으로 채택 금지, 사용자 요구의 반증 조건 |
| 기존 법규/물리 위반, 외생 수요·합적·도크·장부 변경 | 실패 또는 실험 무효 |
| 미종결 지각 노출·미완료/OTIF 악화로 기존 비용만 감소 | 장부 말단 착시 가능성; 채택 보류 또는 기각 |
| 원 계약 통과, 무지연 대비 순이득, 상류/blocked/법규 비악화 | 조건부 실험 채택 후보. 다른 판 재검증 필요 |

공개 95% 또는 20% 개선율을 자체 판정 마진으로 지정하지 않는다. 정확한 판정 계약·원시 데이터가 확인되기 전 실제 채택 판정은 not found.

## 9. 라이브러리에 남길 구현/재현 산출물과 알려진 빈틈

[제안] 아래는 향후 생성할 자체 산출물의 설계이지 이번 커밋에서 추가하는 파일들이 아니다. 이번에는 이 보고서 한 파일만 작성한다.

| 산출물(개념 이름) | 내용 |
|---|---|
| manifest | 원본 링크·DOI·파일명·다운로드일·hash·크기·라이선스·수정 이력 |
| adapter | 원본 시간/질량/팔레트 단위 및 필드 → 내부 스키마, 변환 버전, 미래 정보 차단 |
| golden | 원본 checker의 결과, 공개 best-known과 proven optimal의 구별, 자체 완전탐색 정답, 수치 허용오차 |
| trace | epoch 관측 snapshot hash, candidate/bundle hash, tractor/driver/trailer/request ID, 선택/보류 원인, 정차 변화 및 법규 |
| run manifest | seed·외생 trace hash·config hash·solver version·도크/합적/장부 hash·wall clock·모의 시간 |
| result | 팔별 원시 시드 짝, 기존 장부 항목, OTIF, 상류/blocked, 기전 B/L, 분모 및 실패 사유 |
| exceptions | 알려진 오류, 미재현 논문 수치, 라이선스 제한, 원본 대비 변형 사항 |

권고하는 순서: (1) MIT ICAPS 환경의 원본 checker/평가기와 6도크 재현 여부 확인; (2) CC BY L1 물리 작은 케이스와 L2 단위/권리 확인; (3) MIT R1 수급 스트레스, 필요 시 R2 패키지로 표 재현; (4) TLC/Porto로 시간·OD 입력 보정; (5) 기존 엔진 계측만 추가하여 기준판 동일성 확인; (6) A0/A1 이후 창 1·5·15분/적응 비교. 공개 코드 전체 이식은 우선순위가 아니다.

| 확인 항목 | 최종 상태 |
|---|---|
| ICAPS benchmark 및 simulator/README, 64개 사례 사양, 2025 도크 재현 논증 | 확인 |
| ICAPS 상위 팀 소스의 현재 다운로드, 개별 권리, 원본 전체 실행 해시 | not found |
| Wei 420 시나리오·MIT 코드·15.56KB 별도 재현 패키지 | 확인; ZIP 내부 및 실행 not found |
| Çalık의 팔레트 사례 CC BY, Krebs 축중 ZIP | 확인; L2 재사용 라이선스와 실제 축중 원시 정답 not found |
| Li–Lim 정적 입력/공개 best-known, 누락 두 사례 | 확인; 두 누락 원본 및 명시 라이선스 not found |
| S1 전문과 재현 패키지 | not found |
| S2 저자 공개본 Table 1·수급 반례 | 확인; Shanghai 원시 데이터와 실행 코드 not found |
| S3 코드 목록과 출판사 Table 1 | 확인; 명시적 코드 라이선스, 동일 생성 데이터 및 재현 실행 not found |
| Porto/Chicago/NYC/CRAWDAD의 전체 실제 호출·유휴·배차·취소 동시 정답 | not found |
| 실제 자동차 물류의 독립 트랙터/트레일러/화물 ID·정차별 실측 축중·생산 수요·장부를 동시에 가진 공개 통합자료 | not found |
| 29대 TAKT 1·5·15분/적응 실제 결과, 최적 임계치, 기존 판정 계약의 정확한 수치 | not found |
| 원시 파일 실제 다운로드/체크섬, 라이브러리 설치, 코드 재현 실행 | 수행하지 않음 |

## 10. 이 시각에서 바뀌는 권고 → 출처 URL (최종)

| TAKT에서 바뀌는 것 | 근거와 전체 URL |
|---|---|
| 공개 공장 물류 oracle을 먼저 확보하고 JSON 관측/행동/체크를 분리 | Hao et al. 2022: https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| 도크 제한·종결 시각·평가기 hash를 실험의 필수 동결 항목으로 승격 | Horváth & Kis 2025 재현성 비판: https://doi.org/10.1007/s12293-025-00462-6 |
| 고정 투어의 모든 정차와 상하차 단계에서 화물·축중 검사, 트랙터/트레일러/화물 분리 | https://doi.org/10.17632/4zhjc3sj8d.1 ; https://doi.org/10.1016/j.ejor.2022.08.031 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1007/s10100-020-00690-w |
| 작은 공개 정적 사례와 독립 checker로 선행·시간창·용량 확인, 누락/정밀도/목적 차이 기록 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ |
| 수급 조건을 하나가 아니라 생성 시나리오 행렬로 시험 | Wei et al. 2022: https://doi.org/10.1016/j.commtr.2022.100058 ; https://github.com/HKU-Smart-Mobility-Lab/simulator-matching-function-validation ; https://doi.org/10.26599/ETSD.2022.9190002 |
| 실제 요청→픽업과 생성된 매칭/공급을 구분하고 다른 연도·도시로 강건성 확인 | https://data.cityofnewyork.us/d/g6pj-fsah ; https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://doi.org/10.24432/C55W25 ; https://doi.org/10.15783/C7J010 ; https://data.cityofchicago.org/Transportation/Transportation-Network-Providers-Trips-2018-2022-/m6dm-c72p |
| 라이선스와 hidden 평가를 분리하고 배정과 재배치를 독립 인터페이스로 유지 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://euro-neurips-vrp-2022.challenges.ortec.com/ ; https://github.com/binyao2020/DiDi-Ride-Hailing |
| 29대 무지연 공동 배정 및 1·5·15분/적응형을 독립 비교, 대기 손실·상류 서비스·blocked 악화 시 기각 | https://doi.org/10.1016/j.trb.2019.11.005 ; https://doi.org/10.1016/j.trc.2021.103239 ; https://doi.org/10.1016/j.trc.2026.105644 ; https://doi.org/10.1287/mnsc.38.6.884 ; 내부 00-PROJECT-BRIEF.md (공개 URL not found) |
