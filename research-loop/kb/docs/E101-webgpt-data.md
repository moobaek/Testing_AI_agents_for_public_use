---
id: E101-webgpt-data
question_id: E101
domain: simulation-evaluation
source: webgpt-data
title: 원인별 균등 표본을 운영 분포로 환산하기
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 62핀의 원인 비율이 전체와 다름
---
# E101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E101 보완 연구 — 원인 균등 고장 시험을 배포 성능으로 환산하는 공개 근거와 재현 자산

조사일: 2026-11-29. 연구 질문: 원인별 균등/희귀 원인 과대표집, 다중 고장, 핀과 반복 실행의 군집, 공유 기준판이 있는 제조 시뮬레이터에서 종단 간 고장 진단 성능과 개선량을 추정할 때, 실제로 재사용 가능한 자료는 무엇인가?

## 0. 결론과 조사 범위

**판정: 원인 균등 시험은 검증 범위(coverage)를 확보하는 시험이지 배포 빈도의 추정 자료가 아니다. 공개 벤치마크에서는 사건 원장, 원인·장비·시험 환경별 분모, 시나리오별 채점 기록, 독립 보류 세트, 비용 및 시간 평가 계약을 가져오고, 실제 배포 비중은 자체 모집단에서 확보해야 한다.**

GitHub의 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md (조회한 blob SHA 379c0b8005dd22e961b3346c2f8fd17b3bb8341e)를 읽었다. 이미 조사한 Tennessee Eastman Process(두 버전), RCAEval, SECOM, MetroPT-3 및 일반 표집론 설명의 반복을 피한다. 이번 보고서는 새로운 데이터·시험·소프트웨어의 취득 가능성, 평가 단위, 실제 수치, 결함과 사용 계약을 우선한다. 일반 보고서의 수학은 새 자산을 연결하기 위한 최소한의 식만 남긴다. Deep Research를 사용하지 않았다.

새로운 핵심 자산:

- NASA DXC'10: 단일·다중 고장 물리 시험대, 입력과 정답 분리, 알고리즘별 시나리오 기록, 조치의 가상 실행 비용을 포함한 경진대회. 특히 우리 AMS의 진단→레버→경제성 평가와 가까운 공개 구조이다. https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf ; https://catalog.data.gov/dataset/dxc10-results
- Petrobras 3W 2.0.0: 실사례·시뮬레이션·전문가 생성 사례를 명시적으로 구별하며, 원인별 자료 수와 유정 식별자를 제공한다. 공개 원인 분포조차 선택 편향을 가질 수 있음을 보여준다. https://www.nature.com/articles/s41597-026-07225-z ; https://doi.org/10.6084/m9.figshare.29205836.v1
- UCI Hydraulic Systems 및 AI4I: 복합 고장과 정상/고장 라벨을 분리하는 저비용 자료. 원인 발생률과 독립 실행 ID의 부재 자체가 중요한 검증 조건이다. https://doi.org/10.24432/C5CW21 ; https://doi.org/10.24432/C5HS5C
- CARE to Compare 및 DCASE 2024 Task 2: 실제 설비별 시계열, 정상 구간, 경보 시점 및 새로운 장비 유형 보류와 공개 채점기를 다루는 사례. https://doi.org/10.3390/data9120138 ; https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring
- R survey 및 clubSandwich: 복합표본 분산과 군집 회귀의 별도 참조 구현. https://cran.r-project.org/web/packages/survey/index.html ; https://cran.r-project.org/web/packages/clubSandwich/index.html

**근거 판정 구분:** 확립 — 양의 포함확률을 알고 적절한 설계를 사용한 총계 추정, 고정 모집단 비중으로 층별 성능을 합치는 항등식. 일반적 실무 — 독립 장비/시나리오 보류, 정답이 포함된 파일과 실시간 알고리즘 입력을 분리, 시나리오별 출력 보존, 고정 채점기의 공개. 조건부/논쟁 — 선택된 공개 실사례의 비중을 현장 발생률로 볼 수 있는가, 단일 원인 시험의 결과가 동시 고장으로 전이하는가, 진단 점수가 복구 행동의 효용을 대신하는가, 작은 군집에서 명목 신뢰구간이 잘 보정되는가. 근거: https://doi.org/10.1080/01621459.1952.10483446 ; https://www.nature.com/articles/s41597-026-07225-z ; https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf ; https://doi.org/10.1080/07350015.2016.1247004 .

**not found:** 실제 반도체 라인의 전수 고장 발생·정상 노출량, 원인·동시 발생·핀·시드·기준/후보 짝·의사결정 당시 정보·물리적 복구·경제성까지 모두 들어 있는 공개 독립 데이터. 외부 자료를 조합해도 누락된 실제 배포 모집단을 복원할 수 없다. 조사 범위에서 미발견이라는 뜻이며 존재하지 않는다는 증명은 아니다.

### 0.1 내부 적용 가정

첨부 내부 01-FACTORY-SIM-BRIEF.md(2026-11-28, 잠정 측정, 공개 URL: not found)에 따르면 TAKT의 AMS 평가에는 62 핀, 81 채점 가능 고장 사건이 있고 탐지 59/65, 장비 14/71(복수 허용 42/71), 원인 8/71, 레버 7/71, 실제 해결 0/81이라는 서로 다른 분모가 있다. 목표 시험 20건에서 원인별 건수는 설비 6, 소모품 5, 사람 4, 사건 3, 차량 2이고 물리 평가 60회이다. 이 비율은 현장 발생률이 아니다. 현재 독립 실행 수, 사건·핀 매핑, 다중 고장 목록, 포함확률, 경제 판정의 사건별 짝, 배포 모집단 비중은 not found. 보고서에서 구체적인 AMS 성능 개선 수치는 주장하지 않는다.

가정: 시뮬레이션은 고장 주입 진실과 상태를 기록할 수 있고, 기준·후보는 동일한 외생 사건 및 실행 예산을 공유할 수 있다. 결정 계약과 집계 분모는 사전 고정한다. 공개 자료의 고장 유형을 AMS 원인 유형으로 강제로 매핑하지 않는다.

## 1. (a) 공개 자산을 읽기 위한 평가 단위와 정보 계약

이 표는 프로젝트 채택 제안이다. 독립 반복의 실제 단위를 자료별로 검증하는 것이 전제이다.

| 수준 | 기록 단위 | 예시 ID / 분모 | 독립성 및 입력 계약 |
|---|---|---|---|
| 배포 모집단 | 정해진 기간·장비·운전 조건의 모든 적격 기회 | population_id, exposure_hours, N_events | 고장 선택 전에 고정 |
| 일차 표집 단위(PSU) | 독립 외생 시뮬레이션 실행 또는 독립 물리 실험 묶음 | run_group_id, board_id, parent_state_hash, seed_pair_id; G개 | 같은 기준판/외생 상태의 여러 팔은 함께 보존 |
| 결정 | 자동 경보/핀과 당시 가능한 조치 | pin_id, decision_tick, budget_seconds | 미래와 주입 진실을 숨김 |
| 정답 | 중복 제거한 고장 사건, 또는 한 결정의 복합 원인 집합 | event_id, true_equipment, cause_set; N건 또는 P핀 | 하나의 사건을 여러 핀에서 관측해도 사건 수 증가 없음 |
| 출력 | 알고리즘의 순위, 진단, 조치, 시간 | arm_id, rank, lever, elapsed | 같은 사건의 기준·후보 짝 |
| 평가 | 검출·진단·조치·물리 효과·경제성 | event_id × arm_id, eligibility, timeout, y | 채점기는 정답에 접근, 결정기는 접근 금지 |

이 구조의 외부 실행 예: DXC의 Scenario Data Source, Scenario Recorder, Diagnostic Algorithm, Oracle, Evaluator 역할 분리는 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf 2절; DCASE의 테스트 정답 분리 및 제출 CSV는 https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring ; CARE의 자산·학습/시험·상태 ID는 https://doi.org/10.3390/data9120138 .

사건 i, 정책 m, 최초 적격 결정 시각 t_i(초 또는 틱), 평가 마감 t_i+H_i, 당시 이용 가능한 센서·운영 기록 집합 I(t_i), 고정 계산/조치 예산 B_i를 정의한다. 정책 출력은 a_im=f_m(I(t_i), B_i)이다. 정답 주입 로그는 f_m에 제공하지 않는다. D,E,C,L,P,K를 각각 탐지, 장비 정답, 원인 정답, 실행 가능한 레버 연결, 기준/무조치 대비 물리적 회복, 경제·안전 판정(각 0/1)이라고 하면

$$Y_{im}^{diag}=D_{im}E_{im}C_{im},\qquad Y_{im}^{strict}=D_{im}E_{im}C_{im}L_{im}P_{im}K_{im},\qquad Y_{im}^{outcome}=P_{im}K_{im}.$$

분자는 해당 Y=1인 적격 사건 수, 분모는 전체 적격 사건 수이다. 정확한 진단 없이도 올바른 복구가 가능할 수 있으므로 outcome과 strict를 분리한다. 각 단계의 가용성 마스크가 다른 비율을 곱하지 않는다. 마감 이후 도착한 결과는 운영 시간 초과로 기록하며, 실제 정답을 잃어버린 결측과 구별한다. 자연 종료·이미 승인된 정비는 무조치/기준 결과 대비 추가 개선이 있을 때만 개입의 효과로 인정한다(프로젝트 제안). 진단 정확도와 행동의 비용이 다를 수 있다는 직접 근거: DXC'10 6절 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf .

정상 기회를 포함한 실운영 성능도 별도로 정의한다. 오경보율의 한 예는 거짓 경보 에피소드 수 / 정상 감시 장비시간(건/장비시간)이며, 고장 조건부 성공률의 분모와 다르다. 경보 지연은 t_alarm-t_onset(초), 미검출은 검열 또는 실패로 명시한다. CARE의 사건 및 정상 구간, 조기 탐지 점수 참고: https://doi.org/10.3390/data9120138 . 정확한 AMS의 노출량 및 미검출 허용 시간: not found.

## 2. (d) 재사용 자산 상세 조사 — 일반 보고서에 없던 데이터와 경진대회

### 2.1 Petrobras 3W Dataset 2.0.0: 희귀 원인의 데이터 출처와 발생 빈도 분리

R. E. Vaz Vargas, A. J. de Melo Junior, C. B. de Campos Lima 외 (2026), *3W Dataset 2.0.0: a realistic and public dataset with rare undesirable real events in oil wells*, Scientific Data 13, 949. 논문 https://www.nature.com/articles/s41597-026-07225-z ; 공개 전문 대체 경로 https://pmc.ncbi.nlm.nih.gov/articles/PMC13319256/ . 최초 버전: Vaz Vargas, Munaro, Ciarelli 외 (2019), Journal of Petroleum Science and Engineering 181, https://doi.org/10.1016/j.petrol.2019.106223 .

취득: 고정 데이터 DOI https://doi.org/10.6084/m9.figshare.29205836.v1 또는 프로젝트 https://github.com/petrobras/3W ; 릴리스 이력 https://github.com/petrobras/3W/blob/main/dataset/README.md . 데이터 CC BY 4.0, Python 3W Toolkit Apache 2.0(논문의 Data/Code availability). v2.0.0은 2024-07-25 공개, 릴리스 설명 기준 Parquet/Brotli 압축으로 약 1.74 GB(이전 4.89 GB). 27개 변수, 실유정 42개, 실사례의 시기는 2011년 중반~2023년 중반이다. 유정별 독립 시험에 사용할 식별자가 있으나 42개 유정이 독립 확률표본이라는 뜻은 아니다. 자료·코드 라이선스는 별도이므로 사내 배포 전 원 출처와 버전을 고정한다.

논문 표 6의 현 버전 수치(과거판 등 괄호 숫자는 제외하고 사용). 표의 각 행은 파일/instance의 수이지 시계열 행 수가 아니며, 사건의 자연 발생률이 아니다.

| 코드 및 사건 | 실사례 | 시뮬레이션 | 전문가 생성 | 전체 |
|---|---:|---:|---:|---:|
| 0 정상 | 594 | 0 | 0 | 594 |
| 1 BSW 급증 | 4 | 114 | 10 | 128 |
| 2 DHSV 이상 폐쇄 | 22 | 16 | 0 | 38 |
| 3 심한 slugging | 32 | 74 | 0 | 106 |
| 4 유동 불안정 | 343 | 0 | 0 | 343 |
| 5 급격한 생산성 저하 | 11 | 439 | 0 | 450 |
| 6 PCK 급격한 제한 | 6 | 215 | 0 | 221 |
| 7 PCK 스케일링 | 36 | 0 | 10 | 46 |
| 8 생산 라인 hydrate | 14 | 81 | 0 | 95 |
| 9 서비스 라인 hydrate | 57 | 150 | 0 | 207 |
| 합계 | 1119 | 1089 | 20 | 2228 |

원 수치: https://pmc.ncbi.nlm.nih.gov/articles/PMC13319256/ 표 6; 논문 https://www.nature.com/articles/s41597-026-07225-z . 아래는 본 보고서의 산술: 고장 유형 파일 1634=2228-594, 실고장 유형 파일 525=1119-594. 코드 4는 실고장 파일의 343/525=65.33%이나 전체 고장 파일의 343/1634=20.99%이다. 코드 5는 실고장 파일의 11/525=2.10%, 전체 고장 파일의 450/1634=27.54%이다. 정상 파일을 포함할 경우 또 다른 분모가 된다. 동일 자료에서 실사례만 쓰는가, 합성 사례를 합치는가에 따라 원인별 구성비가 크게 변한다. 논문은 사례 수가 확보 난이도와 희귀 유형의 합성 필요성에 따라 달라진다고 명시한다. 따라서 실사례 525건도 확률표집으로 얻은 자연 발생률이라고 부르지 않는다.

결함 및 주의사항: 논문 표 7에는 결측 변수 41,109/62,384(65.90%), 동결 변수 6,095/62,384(9.77%), 미라벨 관측 4,028,400/76,587,318(5.26%)가 보고되어 있다. 변수 통계의 분모와 시계열 관측의 분모가 다르다. 릴리스 기록에는 실사례 라벨 수정, 단위 변환 수정, 데이터 삭제, 새로운 변수와 상태 라벨 추가가 명시된다. 실사례 라벨 공백 제거라는 릴리스 설명과 전체 자료의 미라벨 관측은 적용 범위가 다르며 원시자료로 확인하지 않고 동일하다고 해석하지 않는다. 합성·수작업 사례에서 신규 변수가 결측인 경우 출처가 특징값을 통해 누출될 수도 있으므로 출처별 입력 가용성을 점검한다(실제로 누출이 발생한다는 주장은 아님). 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC13319256/ ; https://github.com/petrobras/3W/blob/main/dataset/README.md .

검증 가능: 출처별 성능표, 원인별 비중 민감도, 실제 유정 단위 보류, 사건 이전 구간만 사용한 탐지/분류, 라벨 수정의 재현성. 검증 불가: 전체 운영 유정시간·모든 자연 고장의 전수 발생률, 유정 내 서로 겹친 파일의 독립성 보장, 복구 개입의 인과 효과 및 제조 비용. 명시적 표집확률, 원인별 독립 실험 ID 및 동일 시드 기준/후보 조치 결과: not found. 3W Toolkit은 로딩/시각화/지표를 제공하지만 자동으로 선택 편향을 보정하지 않는다(프로젝트 적용 판단). 취득 후 유정·시간 구간 중복과 라벨 버전을 별도로 감사한다.

### 2.2 NASA ADAPT / DXC'10: 종단 판단에 가장 가까운 재현 패키지

Scott Poll, Johan de Kleer, Alexander Feldman, David Garcia, Tolga Kurtoglu, Sriram Narasimhan (2010), *Second International Diagnostic Competition – DXC'10*, 21st International Workshop on Principles of Diagnosis. 공개 원문 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf . 이전 경쟁 DXC'09의 등록 설명 https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 . ADAPT 원 시험대 자료 https://data.nasa.gov/dataset/adapt-dataset .

원 ADAPT 카탈로그는 전력계통 시험대의 한 실험당 한 파일, 약 5분, 2 Hz, 128 센서 및 하드웨어/소프트웨어 주입을 설명한다. DXC'10 논문은 별도의 대회 버전에서 약 4분, 1/2/10 Hz의 다중 샘플링을 사용한다. 버전 차이를 섞지 않는다.

| DXC'10 공개 시험 | DP-I (ADAPT-Lite) | DP-II (ADAPT) |
|---|---:|---:|
| 물리 시스템 구성품 | 25 | 96 |
| 모델 모드 수 | 102 | 306 |
| 시나리오 | 154 | 120 |
| 정상 | 20 | 20 |
| 단일 고장 | 134 | 31 |
| 이중 고장 | 0 | 35 |
| 삼중 고장 | 0 | 34 |
| 정상 중 명령에 따른 모드 변경 | 없음 | 있음 |
| 주된 조치 판단 | 임무 중단 여부 | 기능 복구 명령 또는 중단 |

출처: 논문 표 1~4 및 4절 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf . 계산: DP-II의 고장 시나리오 100개 중 69개는 복합 고장, 총 주입 고장은 31+2×35+3×34=203건이다. 120 시나리오, 100 고장 시나리오, 203 개별 고장은 다른 분모이다. DP-I의 154개 시나리오에서 중단 정답 65, 중단하지 않음 89이므로 원인 정답과 행동 정답도 다른 대상이다.

DP-II 표 3(시나리오 수, 최소 복구 명령 개수로 분류):

| 진실 고장 수 | 0명령 | 1명령 | 2명령 | 3명령 | 4명령 | 중단 | 합계 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 정상 | 20 | 0 | 0 | 0 | 0 | 0 | 20 |
| 단일 | 12 | 11 | 7 | 1 | 0 | 0 | 31 |
| 이중 | 11 | 4 | 7 | 6 | 2 | 5 | 35 |
| 삼중 | 10 | 4 | 8 | 6 | 1 | 5 | 34 |
| 전체 | 53 | 19 | 22 | 13 | 3 | 10 | 120 |

원 표 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf . 위 수치는 실제 현장 발생률이 아니라 시험 설계의 분모이다. 모든 고장에 조치가 필요하지 않고, 한 고장에 여러 조치가 필요할 수도 있다는 평가 계약의 사례이다.

의사결정 비용의 예: DP-I에서 중단이 필요한 경우를 z=1, 추천 중단을 a=1, 임무 상실 비용 c_m, 차량 상실 비용 c_v(대회 비용 단위)로 정의하면 정답 조치의 추가 손실을 0으로 놓은 논문 표 5는 다음 식으로 표현할 수 있다.

$$L(z,a)=c_m(1-z)a+(c_m+c_v)z(1-a).$$

분모는 각 시나리오 한 번이며 대회 총 비용은 시나리오별 L의 합이다. DP-II에는 복구 명령 자체 비용도 포함된다. 논문 표 8, 9에서 DP-I TARDEC 2,000, AdaptedFACT 2,250, QED 2,350, SystemicsC 2,400, ProADAPT 4,925, HyDE-A 6,950; DP-II ProADAPT 1,590, TRT4ADAPT 1,676, HyDE-A 3,471(대회 정의 비용 단위, 실제 통화 아님), DP-II 이론 최소 364를 보고한다. 이 순위는 해당 시나리오의 비용 계약에만 해당한다. 논문은 TARDEC가 일부 원인을 오분류했는데도 올바른 조치를 추천한 사례 및 DP-II에서 정확히 진단했으나 마감 때문에 복구 명령이 Recorder에 도달하지 못한 사례를 지적한다. 우리 AMS에서 원인 적중률과 실행 가능한 레버·실제 해결의 점수를 분리해야 하는 직접 사례이다. 출처 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf 5~6절.

**취득 경로 및 공개 결과물**

| 자산 | 취득 및 크기 | 권리/용도 |
|---|---|---|
| DXC'10 개발용 샘플 | https://data.nasa.gov/dataset/dxc10-industrial-track-sample-data ; DP-I/DP-II ZIP, 시스템 설명 PDF, 크기 not found | 정상/고장 입력 및 시나리오 포맷 확인; 상세 라이선스 not found |
| DXC'10 본시험 | https://catalog.data.gov/dataset/dxc10-industrial-track-competition-data ; 3개 ZIP(원래 DP-I, DP-II, 수정 DP-I), 크기 not found | public access로 등록; 상세 재배포 라이선스 not found |
| DXC'10 채점 결과 | https://catalog.data.gov/dataset/dxc10-results ; 결과 XLS 1개, EvaluatorResults ZIP 및 ScenarioResults ZIP, 크기 not found | 시나리오별 알고리즘 출력을 짝지을 후보; 공개 등록, 상세 라이선스 not found |
| 후속 수정 자료 | https://data.nasa.gov/dataset/dxc11-industrial-track-sample-data ; 정답 정보를 포함한 시나리오 설명 | license not specified; 수정 사항 확인용 |
| DXC 실행 프레임워크 | 위 논문 2절의 역할/통신 계약 | 실행 코드의 현재 유지보수 버전과 명시적 오픈소스 라이선스 not found |

본시험 직접 링크: https://c3.nasa.gov/dashlink/static/media/dataset/DXC10_DPI-CompData20101105.zip ; https://c3.nasa.gov/dashlink/static/media/dataset/DXC10_DPII-CompData20101105.zip ; https://c3.nasa.gov/dashlink/static/media/dataset/DXC10_DP1Comp20110401.zip . 채점 직접 링크: https://c3.nasa.gov/dashlink/static/media/other/DXC10_Results_20101105.xls ; https://c3.nasa.gov/dashlink/static/media/other/DXC10_EvaluatorResultsIndustrialTrack20101105.zip ; https://c3.nasa.gov/dashlink/static/media/other/DXC10_ScenarioResultsIndustrialTrack20101105.zip .

공개 메타데이터와 논문 텍스트는 확인했다. 이 조사에서 레거시 ZIP/XLS 다운로드 시도는 실패했다. PDF 페이지 이미지 재열기도 cache miss로 실패했으므로 반환된 논문 텍스트 및 표를 사용했다. 시나리오 출력 파일의 내부 필드, 정확한 정오 짝과 파일 해시, 실제 라이선스, 개별 결과를 재계산한 군집 CI: not found. public access를 상업적 재배포 허가와 동일하게 취급하지 않는다. 프로젝트에 이 자료를 적용할 때 원 ZIP을 실제로 취득한 뒤 개발/경쟁/수정 버전을 분리하고, 채점 결과가 해당 버전과 일치하는지 검사해야 한다.

**알려진 결함이 실질적인 연구 자산이다.** DXC'11 등록 설명은 과거 DP-I 데이터에서 고장 주입 전부터 정상과 다르게 동작한 실험 1311을 제거하고, 너무 짧았던 1229_015f(224초)를 제거했다고 밝힌다. 이는 주입 이전 누출을 점검할 실질적 이유다. DXC'10 논문은 일부 센서의 양자화·낮은 신호대잡음비, 유사한 고장 사이의 식별 불가능성, 시간 예산에 따른 오라클 질의 지연, 일부 평가 오류 가능성을 기술한다. 출처 https://data.nasa.gov/dataset/dxc11-industrial-track-sample-data ; https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf . 동일한 관측으로 식별 불가능한 정답의 등가 집합은 사전 정의하고, 원인 등가 정답과 행동 등가 정답을 별도 기록할 것을 제안한다. 이 대회가 실제 복구 행동을 장기간 무작위 개입으로 검증했다는 근거는 not found. 비용은 정해진 시나리오/오라클 기반 평가이며 TAKT의 실제 물리·경제 효과와 동치가 아니다.

### 2.3 UCI Condition Monitoring of Hydraulic Systems: 동시 고장과 반복 측정

Nikolai Helwig, Eliseo Pignanelli, Andreas Schütze (2015), *Condition monitoring of a complex hydraulic system using multivariate statistics*, IEEE I2MTC, pp. 210–215, https://doi.org/10.1109/I2MTC.2015.7151267 ; 데이터 https://doi.org/10.24432/C5CW21 ; 등록 상세 https://archive.ics.uci.edu/dataset/447/condition%2Bmonitoring%2Bof%2Bhyd .

취득: UCI Download(표시 73.1 MB 압축), 20개 파일 목록. CC BY 4.0. 일정한 60초 부하 주기를 반복한 유압 시험대, 총 2,205주기, 센서별 1/10/100 Hz 기록과 profile.txt의 주기별 상태 조합으로 구성된다. 각 파일의 행 번호가 부하 주기를 나타낸다. 다음 표는 등록처의 라벨 정의이다.

| 라벨 | 값/단위 | 복합 고장 분석에서 역할 |
|---|---|---|
| cooler | 3, 20, 100 (%) | 냉각 성능 등급 |
| valve | 73, 80, 90, 100 (%) | 스위칭 성능 등급 |
| internal pump leakage | 0,1,2 (순서형, 단위 없음) | 없음/약함/심함 |
| accumulator | 90,100,115,130 (bar) | 압력 상태 |
| stable flag | 0 안정, 1 안정 미도달 가능 | 상태 전환과 고장 구별 |

출처 https://archive.ics.uci.edu/dataset/447/condition%2Bmonitoring%2Bof%2Bhyd . 3×4×3×4=144개 조합은 가능한 라벨 공간의 산술적 상한일 뿐 144개가 실제로 관측되었다는 뜻은 아니다. 원시 profile에서 관측 조합별 n, 안정 상태별 n, 시점 순서를 직접 세어야 한다. 본 조사에서 실제 조합별 건수와 독립 장비/실험 배치 ID, 각 원인별 포함확률은 not found. 개별 주기 수를 독립 장비 수로 쓰지 않는다. 안정화 중인 상태도 전부 고장이라고 처리하지 않는다.

검증 가능: 하나의 결정에 여러 원인 라벨을 부여하는 채점기, 정상·복합 상태 구별, 서로 다른 센서 주기 조인, 라벨 조합별 성능과 시간 구간 보류. 한 주기 안 100 Hz×60초=6,000 측정값은 고장 6,000건이 아니다(산술). 알려진 한계: 동일 시험대 반복, 실제 현장 발생률 부재, 조치 후 성과/비용/짝난수 기록 not found. 기간 블록이 독립성까지 보장하는지 확인하지 못했으므로 이 자료로 일반적인 군집 CI의 외부 타당성을 주장하지 않는다.

### 2.4 AI4I 2020: 작은 다중 라벨·분모 감사 자료

Stefan Matzka (2020), *Explainable Artificial Intelligence for Predictive Maintenance Applications*, International Conference on Artificial Intelligence for Industries; UCI https://archive.ics.uci.edu/dataset/601/ai4i ; https://doi.org/10.24432/C5HS5C .

데이터는 합성 10,000행, ai4i2020.csv 약 509.8 KB, CC BY 4.0. 제품 등급과 공정 변수(온도 K, 회전 rpm, 토크 Nm, 공구 마모 min), Machine failure, TWF/HDF/PWF/OSF/RNF의 다섯 이진 모드 라벨을 제공한다. 등록 설명은 다섯 모드 중 하나라도 발생하면 machine failure를 1로 정의한다고 기술한다. 실제 CSV의 모드별 정답 수, 중복률, OR와 총괄 라벨의 불일치 건수는 본 조사에서 내려받아 확인하지 못했으므로 not found. 정의가 곧 원시 파일의 무결성 증명이라고 가정하지 않는다.

입력 감사의 최소 예(실행 안내이며 이 CSV로 직접 결과를 얻었다는 주장은 아님):

~~~python
import pandas as pd
d = pd.read_csv("ai4i2020.csv")
cols = ["TWF","HDF","PWF","OSF","RNF"]
z = d[cols].astype(int)
print("rows", len(d))
print("cause flags", z.sum())
print("co-occurrence by label count", z.sum(axis=1).value_counts())
print("OR mismatch", (z.any(axis=1) != d["Machine failure"].astype(bool)).sum())
print("pair counts", z.T @ z)
~~~

검증 가능: 원인 중복을 한 결정에서 처리하는 방법, any-fault 라벨과 cause 라벨의 일관성, 측정 단위/누출(정답 컬럼을 입력에서 제거) 감사. 검증 불가: 실제 산업 발생률, 독립 실행·장비 ID, 각 원인으로부터 복구 조치까지의 시간과 비용. 생성 자료이므로 직접 현장 추정에 쓰지 않는다. 합성 생성 가정과 라이선스의 근거 https://archive.ics.uci.edu/dataset/601/ai4i .

### 2.5 CARE to Compare: 실제 설비에서 사건/정상 기간의 구분

Christian Gück, Cyriana M. A. Roelofs, Stefan Faulstich (2024), *CARE to Compare: A Real-World Benchmark Dataset for Early Fault Detection in Wind Turbine Data*, Data 9(12), 138. 논문 https://doi.org/10.3390/data9120138 ; 공개 데이터 https://zenodo.org/records/14006163 .

취득: CARE_To_Compare.zip 5.5 GB, MD5 537a66be609ea5cb471d0d759048e3a2(등록처), CC BY-SA 4.0(논문). SCADA 10분 간격, 총 89년 분량의 운전 기록이라는 설명, 3 풍력단지 36 터빈, 95개 시계열 사례. 각 시계열은 약 1년 학습과 4~98일 예측 구간을 제공한다. 자산 ID와 train/test, 상태 ID가 제공된다. 원 논문 표 1:

| 풍력단지 | 터빈 | 전체 사례 | 고장 전 이상 사례 | 정상 사례 | 특징 수 |
|---|---:|---:|---:|---:|---:|
| A | 5 | 22 | 11 | 11 | 86 |
| B | 9 | 15 | 6 | 9 | 257 |
| C | 22 | 58 | 27 | 31 | 957 |
| 합계 | 36 | 95 | 44 | 51 | — |

출처 https://www.mdpi.com/2306-5729/9/12/138 . 사례 선택으로 만들어진 44/95는 연간 고장률이 아니다. 89년이라는 합산 노출도 중복 구간과 선정 규칙을 검사하기 전에는 독립 노출 분모로 쓸 수 없다. 검증 가능: 자산별 경보 성능, 고장 전 시간 구간, 정상 구간에서 경보의 부담, 새로운 터빈/단지 보류의 실험 구조. 세 단지 자체만으로 임의 단지 모집단에 대한 정밀한 군집 구간을 만들 수 있다는 보장은 없다.

알려진 데이터 결함: B/C의 결측을 0으로 채운 자료, 일부 상태값의 변경시점만 기록되어 발생하는 불일치, A의 로그는 고장 시작 기록 중심이라 실제 이상 시작이 전문가 추정과 다를 수 있다. 원래 센서 명칭이 익명화되었고 사이트 간 특징 공간이 다르다. CARE는 coverage/accuracy/reliability/earliness를 결합한 조기 탐지 평가이며 원인 분류·조치 성공의 대체물은 아니다. 상세 원인별 전수 발생률과 행동 비교군: not found. 코드 측면에서 EnergyFaultDetector 프로젝트는 CARE 관련 구현을 제공하나 FAQ는 원 논문의 정확한 실행 코드가 없고 초기화·패키지 변경으로 결과가 달라질 수 있다고 밝힌다. 관련 코드의 정확한 원 논문 버전과 라이선스/크기: not found. https://aefdi.github.io/EnergyFaultDetector/care2compare_faq.html ; https://doi.org/10.3390/data9120138 .

### 2.6 DCASE 2024 Task 2: 보류 장비와 공개 채점기의 경쟁 설계

Tomoya Nishida, Noboru Harada, Daisuke Niizumi, Davide Albertini 외 (2024), *Description and discussion on DCASE 2024 challenge task 2: first-shot unsupervised anomalous sound detection for machine condition monitoring*, arXiv:2406.07250 및 DCASE 2024 Task 2 공식 기술보고/경진대회. https://arxiv.org/abs/2406.07250 ; https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring-results .

| 세트 | 정의된 규모 | 취득 |
|---|---|---|
| 개발 | 7 장비 유형, 각 정상 학습 990 source+10 target, 정상/이상 시험 각 100; 약 2.2 GB | https://zenodo.org/records/10902294 |
| 추가 학습 | 9 새 장비 유형, 각 정상 학습 990+10, 약 2.0 GB; v2 사용 | https://zenodo.org/records/11259435 |
| 최종 시험 | 9 유형×200 clips=1,800 clips, 397.5 MB | https://zenodo.org/records/11363076 |
| 공식 채점기 | CSV 출력 및 ground truth, machine type/section/domain별 결과 | https://github.com/nttcslab/dcase2024_task2_evaluator |
| 기준 모델 | autoencoder 등 공개 소스, 연도별 스크립트 확인 | https://github.com/nttcslab/dcase2023_task2_baseline_ae |

공식 과제 페이지의 규모·제출 계약 https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring . 평가/개발 데이터는 CC BY-NC-SA 4.0(상업 사용 제한 및 동일조건; 회사의 실제 이용 허용 여부는 별도 권리 검토). 평가 ZIP의 6~10초 길이 오디오, 일부 원천 설명에서 다른 길이 범위가 나타나므로 실제 파일별 길이는 manifest로 확인한다. 코드 저장소의 현재 기준 모델은 자체 LICENSEv2.1.pdf를 참조하므로 MIT로 단정하지 않는다. 이 조사에서 정확한 2024 버전의 코드 라이선스 원문 및 채점기 명시 라이선스, 코드 바이트 크기는 not found. 데이터와 소스 권리 분리.

정상 음원만 학습하고 개발과 다른 장비 유형을 최종 시험하며, 시험 당시 정상/이상 및 도메인 라벨을 공개하지 않았고 후속으로 정답과 채점기를 공개하였다. 평가 분포를 사용해 threshold를 맞추는 것을 금지하는 제출 규칙이 있으며, 순위 지표는 장비/섹션/도메인별 AUC와 pAUC 등의 조화평균이다. 공식 채점기는 pAUC의 MAX_FPR 기본 0.1, AUC/pAUC 및 precision/recall/F1을 출력한다. 출처 위 공식 과제와 채점기 저장소.

AUC의 해석: 점수 s가 큰 것을 이상으로 정의하면 AUC=P(s_+>s_-)+0.5P(s_+=s_-)이며, +와 -는 해당 평가 층의 이상/정상 표본이다(무차원 0~1). 순위 평가가 높아도 고정 threshold에서 탐지/오경보 및 배포 빈도 가중 정확도가 높음을 보장하지 않는다. 공식 채점 자료의 일부 수치: DCASE2024_baseline_task2_MSE 공식 점수 56.5083(대회 점수 ×100 표기), 3DPrinter AUC 59.72, AirCompressor 55.38, RoboticArm 50.96, ToothBrush 72.15(공식 결과표의 AUC ×100). 분모는 해당 장비의 정상/이상 시험 clip 쌍으로서 고장 사건 수가 아니다. 공식 점수를 배포 성공률로 환산하지 않는다. https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring .

알려진 버전 결함: 2024-05-23 추가 학습 v2에서 3DPrinter 및 RoboticArm 파일이 교체되었고, 평가자는 v2 사용을 요청했다. 채점기 README는 2024-08/09의 일부 숨겨진 속성 정답 추가를 기록한다. 과거 baseline 코드의 2024 테스트 스크립트 수정 이력도 공개된다. 출처 https://zenodo.org/records/11363076 ; https://github.com/nttcslab/dcase2024_task2_evaluator ; https://github.com/nttcslab/dcase2023_task2_baseline_ae . 검증 가능: 새로운 장비 유형을 개발에서 배제하는 프로토콜, 정답 분리, 평가 기록 구조, 입력 가용성 변화, 정상 오경보. 검증 불가: 독립 제조 고장 사건별 진실 원인, 실제 고장 원인 비중, 복구 조치 성과. clip의 원본 녹음/장비 내 의존성을 확인하지 않은 clip 단위 IID CI는 채택하지 않는다.

## 3. (b) 표집 보정 및 군집 추론 — 참조 구현과 이식 경계

### 3.1 공개 소프트웨어 재사용 목록

| 도구 | 확보 방법·권리·규모 | 검증 가능 | 검증 불가 / 주의 |
|---|---|---|---|
| R survey 4.5 | CRAN https://cran.r-project.org/web/packages/survey/index.html ; install.packages("survey"), 소스 GPL-2 또는 GPL-3, R≥4.1.0, 압축 크기 not found | 다단계 층화·PSU·불균등 가중치·사후층화·반복 가중치·이중 표집틀 | 표집틀/포함확률/PSU가 틀리면 보정 못함; 설계와 맞는 인자 필요 |
| clubSandwich 0.7.0 | CRAN https://cran.r-project.org/web/packages/clubSandwich/index.html ; install.packages("clubSandwich"), GPL-3, R≥3.0.0, 압축 크기 not found | 군집 회귀의 CR2 등 분산, Satterthwaite 등 소표본 자유도·대조 | 복잡한 확률표집의 설계분산을 자동으로 대체하지 않음; 희귀층·낮은 G에 민감 |
| 3W Toolkit | https://github.com/petrobras/3W , Apache-2.0, 코드 규모 not found | 파케이 읽기, 출처·유정별 탐색 및 지표 비교 | 실제 발생률 또는 무작위 표집 보장 아님 |
| DCASE 채점기 | https://github.com/nttcslab/dcase2024_task2_evaluator ; 라이선스 및 크기 not found | 고정 정답, 장비/도메인별 CSV 채점 | 원인·레버·조치 효과 없음 |

survey 개발의 표준 참고: Thomas Lumley, *Analysis of Complex Survey Samples*, Journal of Statistical Software (2004), https://doi.org/10.18637/jss.v009.i08 ; 현재 매뉴얼 https://cran.r-project.org/web/packages/survey/refman/survey.html . clubSandwich의 방법 참고 James E. Pustejovsky & Elizabeth Tipton (2018, 온라인 2016), *Small-Sample Methods for Cluster-Robust Variance Estimation and Hypothesis Testing in Fixed Effects Models*, Journal of Business & Economic Statistics, https://doi.org/10.1080/07350015.2016.1247004 ; 매뉴얼 https://cran.r-project.org/web/packages/clubSandwich/refman/clubSandwich.html . CRAN의 버전 및 라이선스는 조사 시점 확인한 버전에 해당한다. 패키지 자체를 이 채팅에서 실행한 것은 아니다. 제품 내 통합보다는 GPL 소프트웨어를 독립 평가 오라클로 사용할지 권리 검토 후 결정한다. 알려진 특정 현재 버그의 실증 목록: not found; 각 패키지 NEWS 및 issue tracker를 버전 고정 시점에 확인해야 한다.

### 3.2 자료와 추정량의 연결

서로 배타적인 층 h(예: 원인×운전 조건, 또는 전체 복합 원인 집합)를 정의하고 목표 비중 p_h=N_h/N, 시험 비중 q_h=n_h/n, 층별 성공률 r_mh=E(Y_m|h)라 한다. N,n은 사건 수, 비중·확률은 무차원이다. 배포 지표와 원인 균등 지표는

$$A_m(p)=\sum_h p_h r_{mh},\quad A_m^{macro}=\frac1H\sum_h r_{mh},\quad
\Delta(p)=\sum_h p_h E(d_i|h),\ d_i=Y_{i1}-Y_{i0}.$$

100A는 %, 100Δ는 %p. p와 q는 원인별 발생/시험 구성비이고 사건 포함확률 π_i는 별개이다. 고정 모집단에서 알려진 양의 π_i에 대해 HT 추정

$$\widehat\Delta_{HT}=\frac1N\sum_{i\in S}\frac{d_i}{\pi_i}.$$

N이 알려지지 않으면 Hájek 비율형은 분모에 Σ(1/π_i)를 쓰며 일반적으로 정확히 불편하지는 않다. 층 내부 확률표집 또는 조건부 대표성의 가정하에 알려진 p_h로 사후층화할 수 있다. 원전 Horvitz & Thompson (1952), JASA, https://doi.org/10.1080/01621459.1952.10483446 ; 소프트웨어 구현 https://cran.r-project.org/web/packages/survey/refman/survey.html . 예컨대 3W의 real/simulated/hand-drawn을 합친 분포에 대한 점수와 실사례 파일에 대한 점수는 서로 다른 estimand이다.

동일 고장이 여러 핀 또는 원인 표집틀에서 들어오는 경우 고유 사건을 먼저 식별한다. 두 선택 경로 A,B의 포함확률은

$$\pi_i=P(A_i\cup B_i)=\pi_{iA}+\pi_{iB}-P(A_i\cap B_i).$$

독립 선택일 때만 π_i=1-(1-π_iA)(1-π_iB). 하나의 사건에 두 원인 라벨을 부여했다고 해서 독립 선택이 되는 것은 아니다. 계산 예(제안된 단위 시험): 두 독립 경로의 선택확률 0.2, 0.5이면 합집합 π=0.6, w=1/0.6≈1.667; 같은 사건을 두 번 합산하거나 0.7을 사용하면 틀린다. 여러 원인을 가진 동일 결정에 대해서는 집합 exact match 또는 |R∩G|/|G|를 별도 산출한다. R은 추천 원인 집합, G는 실제 원인 집합; 분모 |G|는 해당 결정의 실제 원인 수이며 정상 G=∅는 별도 점수. 원인 주변 비율을 중복 합산하여 결정의 확률을 만들지 않는다. 다중 표집틀 방법: https://www150.statcan.gc.ca/n1/pub/12-001-x/2021002/article/00008/03-eng.htm ; 복합표본 소프트웨어 https://cran.r-project.org/web/packages/survey/refman/survey.html ; 다중 고장 실제 시험 사례 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf ; https://doi.org/10.24432/C5CW21 .

실행 그룹 g에서 핀/사건의 짝차이를 함께 보존한다. 목표 층 비중 p_h가 고정되고 층 내부 표집이 균등한 독립 실행 모집단의 표준화 비율 추정에 대한 단순 선형화 예:

$$\widehat r_h=\frac{\sum_{i\in S_h}d_i}{n_h},\qquad
U_g=\sum_h\frac{p_h}{n_h}\sum_{i\in g\cap S_h}(d_i-\widehat r_h),$$
$$\widehat{\mathrm{SE}}^2=\frac{G}{G-1}\sum_g U_g^2,\qquad CI_{95\%}=\widehat\Delta\pm t_{G-1,0.975}\widehat{\mathrm{SE}}.$$

U_g 단위는 비율, 분산은 비율 제곱, G는 독립 실행 수이다. n_h=0이면 해당 층 성능 추정 불가. 일반 층 내 가중 표집은 n_h와 사건 합을 각각 가중 합으로 바꿔 선형화하고, 실제 다단계 표집은 PSU/층/유한모집단 보정 및 반복 가중치로 계산한다. 이 식은 고정된 p에 조건부인 간단한 군집 샌드위치 근사이지 모든 설계에서 정확한 t 구간을 보장하는 공식이 아니다. 참고 https://cran.r-project.org/web/packages/survey/refman/survey.html ; https://doi.org/10.1080/07350015.2016.1247004 . 독립 층별 모집단 크기나 배포 p를 별도로 추정했다면 그 불확실성도 반복 추정 또는 독립 분산 합으로 반영한다.

실제 실행이 표집된 다단계 조사인 경우 R에서 다음과 같은 형태로 짝차이를 대조한다(실제 ID/가중치의 의미를 확정한 뒤 사용; 이 R 코드는 실행하지 않았다).

~~~r
library(survey)
# tab has one deduplicated row per event; sampling_stratum is the
# actual PSU sampling stratum, NOT an overlapping fault label.
tab$d <- tab$y_candidate - tab$y_baseline
des <- svydesign(ids=~psu_id, strata=~sampling_stratum,
                 weights=~inverse_inclusion_prob, data=tab, nest=TRUE)
fit <- svymean(~d, des)
print(coef(fit))
print(confint(fit, df=degf(des)))
# If there are more sampled stages, supply the real design ids,
# fpc or replicate weights as required, not a fabricated stratum.
~~~

같은 기준판을 여러 정책이 공유하면 하나의 원장에 모든 팔의 d를 보존하여 공동으로 군집 재표집한다. 고정 기준판 객체에 대한 조건부 추론과 외부 기준판을 다시 생성하는 무조건 추론을 구분한다. 다중 비교는 가설 계열을 기록하고 사전에 지정된 방법으로 조정한다. 소표본 CR2는 별도 회귀 대조에 대한 참고 구현이지 위 표준화 추정에 무조건 적용하는 코드가 아니다. 기준 근거 https://cran.r-project.org/web/packages/survey/refman/survey.html ; https://cran.r-project.org/web/packages/clubSandwich/refman/clubSandwich.html .

## 4. (c) 관측 수치, 전이 조건, 알려진 부적절한 해석

| 자료 | 공개 수치와 단위 | 전이 가능 조건 | 전이 불가 |
|---|---|---|---|
| 3W | 2,228 파일, 고장 실사례 파일 525, 42 실유정 | 출처·유정·원인·상태 조건을 맞춘 후 평가 | 선택된 파일 비중을 현장 발생률로 해석 | 
| DXC'10 | DP-II 120 시나리오/203 개별 주입 고장, 69 복합 시나리오 | 동일 명령 예산, 시각, 비용 계약에서 비교 | 고장 빈도와 비용 단위의 산업간 전이 |
| Hydraulic | 2,205 주기, 60 s/주기, 여러 센서 주파수 | 실제 라벨 조합별 검증 및 독립 단위 점검 | 2,205 독립 장비 또는 자연 발생 고장으로 간주 |
| AI4I | 합성 10,000행, 5 고장 모드 플래그 | 라벨 검증 테스트만 | 실제 발생률/원인별 복구 성능 |
| CARE | 36 터빈, 44 이상+51 정상 사례 | 자산·단지·운전 조건, 사건별 보류 | 95개의 독립 터빈/실제 발생률 |
| DCASE | 최종 1,800 clip, 9 장비 유형, pAUC FPR 한도 0.1 | 동일 과제 분포·음원 정보·고정 모델 | 원인/조치 정확도 및 현장 오경보율 |

각 자료의 원 수치 URL: https://www.nature.com/articles/s41597-026-07225-z ; https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf ; https://doi.org/10.24432/C5CW21 ; https://doi.org/10.24432/C5HS5C ; https://doi.org/10.3390/data9120138 ; https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring .

필요한 전이 조건은 E_target(Y_m|h)=E_test(Y_m|h), 목표에서 p_h>0인 층의 시험 확률이 양수, 진실 라벨·결정 시한·정답 계약이 동일하다는 것이다. 이 조건은 균등 표집을 한다고 생기는 것이 아니다. 특히 실제 설비/합성 설비, 상태 전이, 동시 고장 수, 심각도, 경제 제약이 층 안에서 다르면 별도 검증/층화가 필요하다. 3W의 출처 편중과 DCASE의 도메인 이동 정의가 구체적인 데이터 사례이다. 방법 전이 참고 Lipton, Wang & Smola (2018), ICML, https://proceedings.mlr.press/v80/lipton18a.html ; 데이터 근거 https://www.nature.com/articles/s41597-026-07225-z ; https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring .

실제 AMS에서의 원인별 발생 빈도 범위, 원인별 strict 성공률, intra-cluster correlation의 대표 수치, 최소 필요 실행 수, 모든 산업에 통용되는 비용 단위, 실제 조치의 무작위 대조 효과: not found. 공개 데이터의 수치가 이러한 빈칸을 채우지는 못한다.

## 5. (e) 공개 집계표를 활용한 실행 가능한 재현 실험

### 5.1 질문, 데이터 생성, 추정 대상 및 비교 기준

Tim P. Morris, Ian R. White, Michael J. Crowther (2019), *Using simulation studies to evaluate statistical methods*, Statistics in Medicine 38(11):2074–2102, https://doi.org/10.1002/sim.8086 ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC6492164/ . 저자들이 제시한 ADEMP(aims, data-generating mechanisms, estimands, methods, performance measures) 방식에 따라 통계 절차 자체를 알려진 진실로 검증한다. 본 절은 원시 산업 로그의 모델 재실행이 아니며 공개 수치는 3W 표 6의 실고장 유형별 파일 수만 사용한다. 나머지 결과는 본 보고서가 생성·실행한 합성 실험이다. 기존 E101 일반 보고서의 2원인 12군집 예제를 반복하지 않는다.

- 목표: 선택 확률이 원인마다 다르고 핀에 여러 사건이 있는 상황에서 균등 평균, 배포 비중 표준화, IID 및 군집 CI를 비교한다.
- 공개 입력: N_h=(4,22,32,343,11,6,36,14,57), ΣN_h=525. p_h=N_h/525를 고정한 **가상 목표 모집단**. 자료 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC13319256/ 표 6. 이는 원유 현장/반도체 발생률이 아니며 525개가 독립 고장이라는 가정도 아니다.
- 생성 모형: G=60개의 독립 합성 실행, 각각 120~180 사건(정수 균등). 원인 h는 p에 따라 추출, 연속 두 사건은 같은 합성 핀의 U~Uniform(0,1)을 공유한다. 실행별 공통 난이도 a_g~U(-0.12,0.12), 정책 차이 변동 b_g~U(-0.18,0.18). 모든 임의 수치와 독립성은 이 실험 설계 선택이다.
- 기준 확률 r_0=0.60+a_g+0.12 I(h=4). 후보 r_1=r_0+δ_h+b_g+s, δ_4=-0.12, 나머지 +0.16. 동일 U에 대해 Y_m=I(U<r_m)으로 짝짓는다. s=0은 원래 조건, s=-0.08은 전이 실패를 만들기 위한 사전 명시한 별도 조건. 이 범위의 확률은 [0,1] 안이다. 이진 Y는 strict 성공을 추상화한 것이다. 실제 센서 분류기의 학습 또는 조치 물리 검증이 아니다.
- 원인 균등화: 사건별 독립 Bernoulli thinning으로 π_h=min(N_h)/N_h=4/N_h를 사용. p_hπ_h=4/525로 동일하므로 **기대상** 원인별 균등이지만 실제 n_h는 다를 수 있다. 각 사건의 양쪽 팔과 그룹은 함께 선택된다. 포함확률은 알려져 있다.
- 추정 대상: p에 대해 Δ=Σp_hδ_h=0.16-0.28×343/525=-0.0229333…(-2.2933%p). 균등 원인 대상은 (8×0.16-0.12)/9=+12.8889%p. 이는 생성 모형의 진실이며 외부 실측값이 아니다. 배포 원인 비중의 부호 전환 경계는 p_4=0.16/0.28≈57.14%로 계산된다.
- 평가 설계: D=개발용 독립 전체 합성 모집단에서 일부만 표집; H=독립적인 보류 실행 60개를 전수 평가하고 같은 p로 표준화한다. H에 대한 fitting/tuning 없음. Hshift는 독립 실행에서 s=-0.08을 적용한다. 기준과 후보는 항상 같은 사건과 U를 공유한다. 구간은 3.2절 공식으로 계산한다.
- 성능 척도: 점추정 편향(추정 Δ-참 Δ), 구간 포함률(#CI가 참값을 포함한 반복 / 유효 반복 수), Monte Carlo 표준오차, 표준오차 크기 및 조건 전이 차이. 각 구간은 목표 p가 고정된 조건부 구간이다.

### 5.2 직접 실행 결과

Python/NumPy/SciPy를 사용해 아래 코드의 D, H, Hshift 및 1,000 반복을 이번 조사에서 직접 실행했다. 외부 실측 성능이 아니라 위 공개 표의 구성비를 사용한 합성 실험이다.

| 층 코드 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 공개 실고장 파일 수 N_h | 4 | 22 | 32 | 343 | 11 | 6 | 36 | 14 | 57 |
| D 전수 사건 수 | 68 | 378 | 566 | 6022 | 205 | 92 | 650 | 227 | 1014 |
| D 표집 사건 수 | 68 | 73 | 77 | 87 | 76 | 69 | 64 | 67 | 74 |
| H 전수 사건 수 | 73 | 370 | 561 | 5935 | 217 | 112 | 608 | 244 | 957 |

원 수치의 첫 행 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC13319256/ ; 나머지 아래 코드 실행 결과. D 전수 9,222건, 표집 655건, H 전수 9,077건. 각 조건은 60개 독립 합성 군집이고 행 수를 독립 단위로 사용하지 않는다.

| 평가 | 기준 % | 후보 % | 개선량 %p | SE %p | 95% CI %p |
|---|---:|---:|---:|---:|---:|
| D 표집, 원인 균등, 군집 | 61.524 | 69.923 | +8.399 | 1.761 | [4.876,11.923] |
| D 표집, 목표 비중 가중, 군집 | 68.403 | 59.042 | -9.361 | 3.076 | [-15.515,-3.207] |
| D 표집, 목표 비중 가중, IID 가정(비교용 잘못된 가정) | 68.403 | 59.042 | -9.361 | 2.827 | [-14.903,-3.819] |
| D 전수, 목표 비중 표준화, 군집 | 67.503 | 64.043 | -3.460 | 1.390 | [-6.241,-0.680] |
| H 독립 보류 전수, 목표 비중 표준화, 군집 | 68.667 | 64.681 | -3.986 | 1.447 | [-6.881,-1.091] |
| Hshift 조건 이동, 목표 비중 표준화, 군집 | 68.217 | 56.069 | -12.148 | 1.438 | [-15.026,-9.270] |

D 표집의 HT 추정 -12.3563%p, D 전수의 실제 사건 비중 비표준화 차이 -3.4591%p. 특정 표본 HT가 진실에 가깝다는 보장은 없다. 표준화 모집단과 D의 유한 모집단 비표준화 대상 역시 엄밀히 다르다. 동일한 공개 비중을 적용한 D/H에서 표집 추정은 전수보다 변동성이 크고, 한 번의 D 표집에서는 알려진 목표 효과 -2.2933%p가 군집 CI에도 들어가지 않는다. 따라서 해당 한 번의 결과를 무조건 정확하다고 판정하지 않는다. H의 독립 보류에서는 방향이 일치하나 D와 H의 추정값이 동일함을 증명하지 않는다. Hshift의 참 효과는 -10.2933%p이다.

D 전수와 Hshift는 독립 조건이므로 두 표준화 효과 차이의 근사 SE는 sqrt(1.390²+1.438²)=2.000%p, 차이는 -8.688%p, 95% 정규근사 구간은 약 [-12.61,-4.77]%p이다(표의 반올림 값으로 계산). 예시 허용 오차 ±3%p를 벗어나므로 이 조건에서는 원인만 재가중한 전이 가정을 기각하도록 설계할 수 있다. 반면 D 표집의 불확실성이 커서 D 표집과 Hshift만 비교할 경우 이 한 번의 시험은 전이 실패를 명확하게 검출하지 못한다. 검정력 자체가 중요한 검증 항목이다.

**반복 포함률 실험:** 1,000회 독립적으로 D와 표집을 새로 생성, 모든 층이 관측된 1,000회를 사용했다.

| 지표 | 군집 근사 | IID 근사 |
|---|---:|---:|
| 평균 가중 개선량 | -2.3025%p | -2.3025%p |
| 참 개선량 | -2.2933%p | -2.2933%p |
| 평균 추정 SE | 3.0298%p | 2.7385%p |
| 명목 95% CI 포함률 | 938/1000=93.8% | 908/1000=90.8% |
| 포함률의 Monte Carlo SE | 0.763%p | 0.914%p |

포함률 C의 Monte Carlo SE는 sqrt(C(1-C)/R), R=유효 반복 횟수이다. 평균 편향은 약 -0.0092%p. 이 생성 조건에서 군집 방법의 포함률이 더 높았지만 93.8%를 보편적으로 충분하다고 판정하지 않는다. 군집 근사도 명목 95%에서 벗어날 수 있다. 예시에서 작은 군집, 원인 비중 불확실성, 실제 다단계 비복원 표집, 공유 부모 간 상관 등은 검증하지 않았다. 통계 시뮬레이션 평가의 출처 https://doi.org/10.1002/sim.8086 ; 결과 출처 아래 재현 코드.

### 5.3 실행 코드 전체

필요: Python, numpy, scipy. 다음 코드를 그대로 실행한다. 배열 h는 Python에서 0부터 시작하므로 공개 원인 코드 4는 h==3으로 표현한다. 출력 순서는 기준, 후보, 차이, 표준오차, 구간 하·상한이며 표의 단위로 100을 곱한다. R의 survey/clubSandwich와 별도 구현이며 해당 패키지를 실행한 것은 아니다.

~~~python
import numpy as np
from scipy.stats import t

N=np.array([4,22,32,343,11,6,36,14,57])
p=N/N.sum()
pi=N.min()/N
G=60
rng=np.random.default_rng(101)

def gen(rng,shift=0.):
    rows=[]
    for g in range(G):
        n=rng.integers(120,181)
        h=rng.choice(9,n,p=p)
        pin=np.arange(n)//2
        a=rng.uniform(-.12,.12)
        b=rng.uniform(-.18,.18)
        u=rng.random(pin.max()+1)[pin]
        r0=.60+a+np.where(h==3,.12,0)
        r1=r0+np.where(h==3,-.12,.16)+b+shift
        y0=(u<r0).astype(int)
        y1=(u<r1).astype(int)
        keep=rng.random(n)<pi[h]
        rows.append(np.c_[np.full(n,g),h,y0,y1,keep])
    return np.concatenate(rows).astype(int)

def estimate(z,weights,cluster=True):
    g,h,y0,y1,_=z.T
    n=np.bincount(h,minlength=9)
    if np.any(n==0):
        return None
    r0=np.bincount(h,y0,minlength=9)/n
    r1=np.bincount(h,y1,minlength=9)/n
    d=y1-y0
    r=r1-r0
    score=weights[h]*(d-r[h])/n[h]
    if cluster:
        U=np.bincount(g,score,minlength=G)
        se=np.sqrt(G/(G-1)*np.sum(U**2))
        k=t.ppf(.975,G-1)
    else:
        se=np.sqrt(np.sum(score**2))
        k=1.95996398454
    a=weights@r0
    b=weights@r1
    delta=b-a
    return np.r_[a,b,delta,se,delta-k*se,delta+k*se]

D=gen(rng)
H=gen(rng)
S=D[D[:,4]==1]
for name,z,w,c in [
    ('sample macro',S,np.ones(9)/9,True),
    ('sample weighted',S,p,True),
    ('sample IID',S,p,False),
    ('D census standardized',D,p,True),
    ('H heldout',H,p,True)
]:
    print(name,len(z),np.round(100*estimate(z,w,c),3))

print('sample counts',np.bincount(S[:,1],minlength=9),
      'D',np.bincount(D[:,1],minlength=9),
      'H',np.bincount(H[:,1],minlength=9))
print('HT D',np.sum((S[:,3]-S[:,2])/pi[S[:,1]])/len(D),
      'census raw D',np.mean(D[:,3]-D[:,2]))
truth=p@np.where(np.arange(9)==3,-.12,.16)
print('truth',truth,'macro',np.mean(np.where(np.arange(9)==3,-.12,.16)))

Hshift=gen(rng,-.08)
print('shift heldout',100*estimate(Hshift,p,True))

rng=np.random.default_rng(102)
out=[]
for i in range(1000):
    a=gen(rng)
    s=a[a[:,4]==1]
    x=estimate(s,p,True)
    y=estimate(s,p,False)
    if x is not None:
        out.append([x[2],x[4]<=truth<=x[5],
                    y[4]<=truth<=y[5],x[3],y[3]])
out=np.array(out)
cov=out[:,1:3].mean(0)
print('MC',len(out),out.mean(0),
      'coverage MCSE',np.sqrt(cov*(1-cov)/len(out)))
~~~

이 코드의 G는 60으로 고정되어 있고 빈 표집 군집도 zero contribution으로 포함한다. 층 내부에서 선택이 균등하고 독립 실행은 모두 생성된다는 설계에 맞춰 작성되었다. 군집을 무시한 IID 구간은 잘못된 비교 기준이다. 실행 버전의 정확한 numpy/scipy 버전 문자열은 이 조사에서 별도로 기록하지 않아 not found; 버전을 pin하고 결과를 재확인할 것을 권한다. 코드는 재현 가능한 입력과 시드를 포함하나 실제 공개 데이터 다운로드에 의존하지 않는다. 반복 실험의 확률 및 군집 구조는 사람이 만든 반례/검증용이지 3W의 실제 구조가 아니다.

### 5.4 외부 자료로 다음 단계에서 수행할 재현 비교 프로토콜

아래는 실행되지 않은 외부 검증 설계이며 5.2의 실행과 구별한다.

| 단계 | 데이터/방법 | 산출 및 실패 기준 |
|---|---|---|
| 1. 사건 원장 구축 | DXC'10 수정 DP-I, DP-II 및 실제 알고리즘별 ScenarioResults, 3W 고정 DOI | 원본 버전·SHA256·시나리오 ID·fault cardinality·시각·출처·장비/유정 ID를 보존; ID 충돌/누락 또는 채점 파일 버전 불일치면 분석 중단 |
| 2. 기준 및 후보 동결 | DXC DP-II에서 공개 알고리즘 2개(예: ProADAPT와 TRT4ADAPT), 같은 시나리오 기록; 채택 전에 실제 원자료 확보 필요 | 원 비용/조치 판정 재현 여부 확인; 원 논문 집계와 다르면 누락/버전 해소 전 보류 |
| 3. 층화 비교 | 100 고장 시나리오를 1/2/3개 고장 층으로 나누고 목표를 DP-II의 원래 31:35:34로 고정한 유한 벤치마크로 정의; 각 층에서 같은 수 확률표집 | 전체 100건에서 직접 계산한 값과 HT/사후층화 비교; π=표집수/층크기; 모든 사건의 짝 보존 |
| 4. 보류 | DP-I와 DP-II는 장비/조치 목적이 달라 직접 같은 strict 성능의 holdout으로 쓰지 않음. 3W 실유정 단위 보류를 별도 실시 | 동일 지표의 성능 전이 여부, 입력 가용성 및 조건부 결과 비교; 산업간 동일 효과 가정 금지 |
| 5. 군집 평가 | 동일 실험의 여러 원인 또는 복구 명령은 시나리오에 함께 기록; 실제 독립 반복 장비/시드가 확인되면 PSU에 반영 | 독립 실행 ID가 없으면 유한 벤치마크의 조건부 표집 오차만 보고; 실제 공장 군집 CI는 not found |
| 6. 통계 모의 검증 | 5.3 반복 및 다중 경로/가중치·군집 크기·p의 불확실성 변화 | 참값 편향, nominal coverage, Monte Carlo SE, 빈 층 비율, 실패 사례를 보고 |

자료/절차 근거 https://catalog.data.gov/dataset/dxc10-results ; https://catalog.data.gov/dataset/dxc10-industrial-track-competition-data ; https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf ; https://doi.org/10.6084/m9.figshare.29205836.v1 ; https://doi.org/10.1002/sim.8086 . 동일 데이터의 원 시나리오 기록을 실제로 받아 재계산한 원인 가중 정확도 및 CI는 not found.

### 5.5 방법과 정책을 반증하는 조건

판정 계약 제안(수치 한계는 프로젝트에서 승인해야 한다):

- 표집 보정의 구현 오류: 알려진 유한 모집단의 반복 확률표집에서 HT 평균이 참값과 Monte Carlo 오차를 넘어 차이 나거나, 겹치는 표집 경로의 단위시험이 π의 합집합 확률을 재현하지 못하면 구현을 기각한다.
- 구간의 오류: 참 효과가 알려진 반복 시험에서 명목 포함률과 실제 포함률 사이의 차이가 사전 허용 오차를 넘어 반복되면 군집 방법을 수정한다. 5.2의 결과는 IID 구간을 일반적으로 쓰지 말아야 할 반례이지 군집 근사의 무조건 채택 근거가 아니다.
- 전이 실패: 독립 보류 자료의 동일 목표 p 효과가 예측과 사전 동등성 한계를 넘어 다르거나 빈 층/새 복합 고장이 나오면 원인만 가중하는 모델을 기각/수정한다. 예시 ±3%p는 설명을 위한 임의 계약이고 실제 승인값 not found.
- 정책 실패: 기준 대비 목표 성능 차이의 신뢰구간 하한이 최소 개선량을 넘지 못하면 채택 보류; 상한까지 0 아래면 악화의 증거. 경제·안전 위반 및 자연 회복 오귀속은 별도 실패로 기록한다. 정확도 가중치 p_h와 경제 손실 가중치를 혼용하지 않는다.
- 평가 정보 누출: 주입 이전의 관측만으로 주입 종류를 식별할 수 있는지 음성 대조(negative control)를 시험한다. 미래 입력, 정답 ID, 파일 이름·출처별 결측 패턴이 목표 라벨을 노출하거나 마감 이후 조치를 성공으로 채점하면 해당 시험 무효. DXC의 데이터 수정 사례와 DCASE의 시험 분리에서 근거를 얻었다.

출처 https://doi.org/10.1002/sim.8086 ; https://data.nasa.gov/dataset/dxc11-industrial-track-sample-data ; https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring ; https://proceedings.mlr.press/v80/lipton18a.html ; https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf .

## 6. 프로젝트 적용 — 공개 데이터의 역할과 최소 재현 패키지

지식베이스에서 단일 성능 수치 대신 세 가지 자산을 구분해 저장하는 것을 제안한다.

| 자산 | 필수 정보 | 공개 설계 참조 |
|---|---|---|
| population_manifest | 모집단 기간/대상, 전체 사건·정상 노출 분모, 원인 집합·심각도·상태·출처, 목표 p 및 출처 | 3W의 출처별 카탈로그 https://www.nature.com/articles/s41597-026-07225-z ; CARE의 정상/이상·asset 기록 https://doi.org/10.3390/data9120138 |
| sample_manifest | run/seed_pair/parent_state/pin/event, 추출 방식·확률·경로·공통 부모, 중복제거 규칙, split_version | survey https://cran.r-project.org/web/packages/survey/refman/survey.html ; 다중 고장 DXC https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf |
| replay_and_results | 입력 시점/허용 정보, 주입 진실의 별도 접근, 정책 hash, 결과/순위/레버/시간 초과, 해결·경제성, 정상 오경보, 평가 버전, 사건별 짝 결과 | DXC 결과 https://catalog.data.gov/dataset/dxc10-results ; DCASE CSV 및 채점기 https://github.com/nttcslab/dcase2024_task2_evaluator |
| claim_record | 대상 estimand, p/π 근거, 사건 수·핀 수·독립 군집 수, 기준·후보 버전, 점추정·CI·방법·검증 범위, 누락/실패 원인 | survey, clubSandwich, ADEMP https://cran.r-project.org/web/packages/survey/index.html ; https://cran.r-project.org/web/packages/clubSandwich/index.html ; https://doi.org/10.1002/sim.8086 |

공개 자료로 시험할 우선순위(본 보고서 제안): (1) DXC의 시나리오와 결과 형식을 가져와 AMS의 채점기/결정기 분리, 정답 마감, 복합 고장과 비용 계약의 테스트를 만든다. 원 ZIP 접근이 해결되기 전에는 논문의 표를 fixture로만 사용한다. (2) 작은 AI4I와 hydraulic profile로 중복 원인 및 전체 분모의 무결성을 확인한다. (3) 3W의 출처/유정 보류 구조와 공개 표 6으로 발생 비중 변화의 민감도/가중치 추정 절차를 검증한다. (4) CARE 및 DCASE의 운영 상태·정상 구간·보류 설비 원칙을 실제 AMS 데이터 계약에 적용한다. DCASE 원자료의 상업적 사용은 별도 검토가 선행된다. (5) 통계 모의검증을 지속적 테스트에 넣되 실제 대표 실행 로그를 확보하기 전에는 AMS의 배포 개선으로 승격하지 않는다.

## 7. 확인 한계 및 판정의 범위

기존 일반 보고서 조회 성공. 위 데이터 등록처·저자 논문·공식 경진대회 결과·공식 소프트웨어 문서를 일반 웹 검색으로 조사하였다. 일부 직접 열기에서 403/429/503/cache miss가 발생하여 검색으로 반환된 원 등록처/논문 텍스트 또는 공공 카탈로그 메타데이터를 사용했다. 특히 NASA의 오래된 ZIP/XLS와 PDF 페이지 이미지 취득 실패, 3W/CARE 원시 파일 미다운로드, UCI 원시 파일 미실행, DCASE의 코드 라이선스 상세 확인 실패, 소프트웨어 패키지 미실행을 명시한다. 해당 자산의 실제 파일 해시/개별 예측/오류 재현 및 산업 배포 CI: not found. CARE의 데이터 MD5는 등록처의 값이지 직접 계산한 값이 아니다. 3W 수치는 논문의 표를 사용했다. NASA/DCASE의 공개 결과는 원 논문/대회 수치로 인용한 것이지 자체 재채점 결과가 아니다.

직접 실행한 것은 5.3의 합성 Python 통계 비교(1,000회 반복 포함)이다. 임의 선택한 생성 확률·군집 수·보류 shift·허용 오차는 검증용으로만 사용했다. 외부 자료의 모델 성능 재현, 실제 AMS 원시 원장 및 코드 감사, 실제 현장 인과 효과, 실제 배포 원인 비중 추정, 코드/데이터 상업 라이선스 법률 검토는 수행하지 않았다. 원인 균등 데이터의 재가중은 조건부 성능이 유지된다는 전제가 있어야 한다. 실제 현장 발생률이 없을 때는 가정된 목표 분포에 대한 결과 또는 민감도 결과라고 명시한다.

## 8. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 → 원 출처

| ID | 우리 사례에서 바꾸는 것 | 근거 및 원 URL |
|---|---|---|
| E101-D01 | 원인 균등 시험과 배포 추정치를 별개로 보관. 실사례·합성·수작업 출처 및 모집단 비중 분리 | 3W의 선택된 사례 분포와 문서화된 출처 https://www.nature.com/articles/s41597-026-07225-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13319256/ |
| E101-D02 | 핀 수·개별 고장 수·독립 실행 수·복구 명령 수를 각각 계측 | DXC의 120 시나리오/203 고장 및 복구 명령표 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf ; 복합 라벨 https://doi.org/10.24432/C5CW21 |
| E101-D03 | 진단기 입력과 주입 정답 분리, 시간 초과와 물리/경제성 결과를 별도 채점 | DXC 프레임워크 및 비용 평가 https://c3.ndc.nasa.gov/dashlink/static/media/publication/DXC10paper_final.pdf ; 시나리오 출력 https://catalog.data.gov/dataset/dxc10-results |
| E101-D04 | 라벨 OR 무결성·동시 원인·중복 표집 경로를 단위시험으로 추가 | https://doi.org/10.24432/C5HS5C ; https://doi.org/10.24432/C5CW21 ; https://www150.statcan.gc.ca/n1/pub/12-001-x/2021002/article/00008/03-eng.htm |
| E101-D05 | 정상 감시 시간과 자산 ID·경보 지연을 기록, 장비/판 단위 보류를 도입 | https://doi.org/10.3390/data9120138 ; https://zenodo.org/records/14006163 ; https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring |
| E101-D06 | 양의 포함확률과 실제 PSU 설계를 저장하고 가중 짝차이/군집 구간을 독립 참조 구현과 교차 확인 | https://doi.org/10.1080/01621459.1952.10483446 ; https://cran.r-project.org/web/packages/survey/refman/survey.html ; https://cran.r-project.org/web/packages/clubSandwich/refman/clubSandwich.html |
| E101-D07 | 알려진 참값 반복 실험의 편향·포함률·전이 실패를 검증 조건으로 추가. 5절 코드부터 사용 | https://doi.org/10.1002/sim.8086 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13319256/ |
| E101-D08 | 데이터·모델·채점기 버전과 권리 고정, 수정 데이터 및 주입 전 정보 누출 검사 | https://github.com/petrobras/3W/blob/main/dataset/README.md ; https://data.nasa.gov/dataset/dxc11-industrial-track-sample-data ; https://zenodo.org/records/11363076 ; https://github.com/nttcslab/dcase2024_task2_evaluator |
