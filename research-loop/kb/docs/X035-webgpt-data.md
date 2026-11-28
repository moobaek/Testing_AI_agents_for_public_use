---
id: X035-webgpt-data
question_id: X035
domain: factory-sim
source: webgpt-data
title: 교대근무 피로와 작업 오류
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #12 — 잔업으로 늘어난 가용 인력이 품질과 안전에 미치는 역효과까지 반영할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X035 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X035 보완 연구 — 공장 작업자 피로 모델을 실제로 검증할 수 있는 공개 자료와 재현 가능한 시험

조사일: 2026-11-28  
대상: TAKT 공장 시뮬레이터 및 AMS  
관점: 공개 데이터, 신청형 연구자료, 검증 인스턴스, 공개 코드, 재현 패키지, 대회. Deep Research 미사용.

## 0. 결론: 하나의 데이터셋이나 피로 점수로는 검증할 수 없다

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X035/webgpt.md 를 master에서 직접 읽었다(읽은 blob SHA 29667e82c0c28b7c6bac4beba5c6a33b0a31e0e3). 기존 보고서의 수면 항상성/일주기, 피로 누적·회복 상태식, 작업별 오류 모형, AMS 연결 및 짝 비교에 관한 일반 설명은 반복하지 않는다. 기존 자료(OSHA ITA, NLSY79, FD-CSR, FIPS, UMP, HSE FRI, NASA PVT+)는 위치를 명시하되 새로운 실제 활용 경로와 검증 가능한 출력에 집중한다.

**이번 조사에서 새로 확보한 핵심 증거 자산은 다섯 갈래다.**

- 실제 가전 조립공장 수동/협동 작업 소요시간 데이터(AI-PRISM): 서비스시간 분포 및 사람-로봇 동기화 검증. https://zenodo.org/records/15340717
- 산업 유사 조립 작업의 수행 오류·절차 누락 주석과 평가 코드(IndustReal, ASML Research 참여): 오류 종류와 관측기/검출기 벤치마크. https://timschoonbeek.github.io/industreal.html
- 동일 참가자의 정상 수면/수면박탈 PVT(OpenNeuro ds004902)와 신청형 ROSTERS 병원 교대시험: 각성 수행 지표 및 배치 정책·업무량의 상호작용 검증. https://doi.org/10.18112/openneuro.ds004902.v1.0.4 ; https://biolincc.nhlbi.nih.gov/studies/rosters/
- 한국 근로환경조사(KWCS): 교대·불규칙 근무·직무 노출의 집단적 분포 및 상해 연구 재현. https://www.data.go.kr/data/15119761/fileData.do
- INRC-II, SchedulingBenchmarks, OR-Tools: 일정 제약, 커버리지, 배치 최적화의 기계적 정확성 및 속도 검증. https://mobiz.vives.be/inrc2/?page_id=20 ; https://www.schedulingbenchmarks.org/nrp/index.html ; https://developers.google.com/optimization/scheduling/employee_scheduling

추가로 biorbd의 Xia 근육 피로 구현과 circadian의 일주기 모형을 코드 대조 대상으로 찾았다. 두 코드의 계산 결과를 공장 인적 오류에 연결하는 검증은 not found. https://github.com/pyomeca/biorbd ; https://github.com/Arcascope/circadian

이 자료는 서로 다른 결과변수에 대한 검증 자산이다. 데이터 간 사람이 같다고 가정하거나 외부 개인 자료를 결합해서 가상의 공장 작업자 프로필을 만들면 안 된다. 모든 작업자·시간에 동일한 생산성 배수를 주는 모형은 물론, 외부 데이터에 있는 피로 점수를 공장 오류율로 곧장 치환하는 모형도 검증 대상이지 정답이 아니다.

**not found:** TAKT의 12개 반도체 공정에 대해 실제 교대 시작·종료, 보호휴게, 직무별 작업 기회 전체, 작업량, 개입/차단, 실제 오류와 불량, 상해 노출 인시, 비용을 함께 제공하고 상업적 재사용도 허용하는 공개 자료. 그 데이터로 검증된 범용 실행 코드 또는 공모전도 not found. 공개 검증자료의 빈칸을 사업장 자료 또는 합성 시험으로 메우되, 합성 시험은 현실 검증으로 승격하지 않는다.

## 1. 자료 채택 기준 및 검증 계층

### 1.1 증거와 다운로드 가능성은 별도다

본 조사에서 사용하는 내부 분류(제안):

| 분류 | 확인 대상 | 통과가 뜻하는 것 | 통과가 뜻하지 않는 것 |
|---|---|---|---|
| V0 수학/단위 | 닫힌형 상태 갱신, 질량/상태 보존, 시간 단위 | 코드가 선언된 방정식과 일치 | 계수가 현실에 맞음 |
| V1 부품/알고리즘 | 공개 코드 출력, 정답 일정, 솔버 validator | 구현 및 재현성 | 공장 작업자의 실제 위험 |
| V2 외부 측정 | 공개 실험 PVT, 힘 저하, 실제 작업 소요시간 | 해당 측정·실험 조건의 예측 일치 | 다른 작업·공정으로의 전이 |
| V3 외부 정책 | 교대시험, 작업량과 배치 결과 | 해당 산업 정책 효과 재현 후보 | 반도체 인과계수 |
| V4 자체 현장 | 정상 기회를 포함한 미사용 교대의 작업별 관측 | 선언한 적용범위에서의 적합성 | 모든 작업자 및 미래 조건에 대한 보증 |

접근 A = 직접 다운로드, B = 계정/연구심사/계약, C = 논문 집계 또는 제공자 문의, D = 미확인/미발견. 개방 여부와 V0–V4는 별개다. 공개 파일이라고 상업 사용이 허용되는 것도 아니고, 코드의 소프트웨어 논문 심사를 통과했다고 모델의 반도체 현장 타당성이 증명되는 것도 아니다.

### 1.2 자산 선정 목록

| ID | 자산 | 접근 | 규모(출처가 명시한 단위) | 라이선스/조건 | 목표 |
|---|---|---|---|---|---|
| D01 | AI-PRISM operation durations | A | 작업자 4명, 8 CSV, 79.0 kB | CC BY 4.0(데이터 설명문 명시) | V2 작업 소요시간 |
| D02 | IndustReal | A(공개 저장소) | 84 녹화, 27명, 5.8 h, CVF 카탈로그 77 GB | 데이터 대학 포털 Apache-2.0; 개별 코드/가중치 확인 별도 | V1/V2 오류 검출 |
| D03 | OpenNeuro ds004902 | A | 71명, 2 조건; NEMAR 미러 8.29 GB, ZIP 4.5 GB | 미러 CC0 | V2 각성 수행 |
| D04 | ROSTERS BioLINCC | B | 336 의사, 413 rotations, 6 PICU, 38,821 환자일 | 신청·이용계약, 상업사용 제한 항목 No | V3 교대 정책 |
| D05 | KWCS | A | 2017 조사 50,205명, 연구 표본 18,330명 | 공공데이터포털 이용허락범위 제한 없음 | 집단 조건 및 상해 |
| D06 | ATUS 2024 | A | Activity ZIP 2.2 MB, Respondent 0.5 MB | BLS 공공영역 정책 | 하루 시간 사용 |
| D07 | OEWS 2025 | A | 약 830 직종, 산업/지역별 표 | BLS 공공영역 정책 | 임금 시나리오 |
| B01 | INRC-II | A | 공개 late 28, hidden 60 | 데이터/validator 명시 라이선스 not found | V1 교대 계획 |
| B02 | SchedulingBenchmarks 1–24 | A | 24건, 8–150명, 2–52주 | 명시 라이선스 not found | V1 정적 비교 |
| B03 | OR-Tools | A | 기본 예제 4명×3일×3교대 | Apache-2.0(예제 소스) | V1 솔버 |
| C01 | biorbd | A | 논문 보존 릴리스 1.4.1, 1.7 MB | 저장소 MIT | V0/V1 근육 모델 |
| C02 | circadian | A | PyPI 1.0.3, 다수 일주기 모형 | main LICENSE MIT, PyPI Apache-2.0 표기 불일치 | V0/V1 일주기 |
| C03 | NRPwF 논문 | C | 30명, 6주 규모 연구 | 논문 CC BY 4.0; 독립 실행 패키지 not found | V1 설계·근사 참고 |

표의 각 행에 대한 원문 URL 및 알려진 한계는 다음 절에 있다. 규모는 서로 다른 단위이며, 기록 수를 독립 사람 수로 취급하지 않는다. 공개 페이지와 일부 원문/자료사전을 읽은 단계이며 대용량 파일을 내려받아 전체 행을 검수하거나 코드 실행·재학습을 수행한 것은 아니다.

## 2. 실제 제조업 작업시간 및 오류 데이터

### D01. AI-PRISM 실제 조립 작업 소요시간: 가장 먼저 도입할 소형 자료

**출처:** Angela Lago Alvarez (2025), Dataset of Workers Operation Durations in Assembly Tasks, Zenodo v1, https://doi.org/10.5281/zenodo.15340717 ; Lago Alvarez, Canbul, Gun, Talas, Martinez Lastra (2025), Open Research Europe, data note, https://doi.org/10.12688/openreseurope.20530.1 ; 열람한 설명 https://ore.eu/article/view/962?tab=metrics ; 대학 저장소 https://researchportal.tuni.fi/en/datasets/dataset-of-workers-operation-durations-in-assembly-tasks/ .

- 확보: https://zenodo.org/records/15340717 에서 Download all 또는 CW1–4.csv, MW1–4.csv를 내려받는다. 파일별 MD5가 게시되어 있다. 기록의 고정 버전 DOI를 사용한다. 8개 합계 79.0 kB(저장소 표시). 데이터 설명문이 CC BY 4.0을 명시한다. 논문 상태는 검색 당시 Awaiting peer review로 표시되므로 심사 완료 연구와 구분한다.
- 대상: Silverline 가전 후드 생산라인의 기능시험 및 세척/라벨링을 대상으로 2024년 10월 실제 작업을 수행한 4명의 자원 참가자. 수동 및 협동 작업장에 걸쳐 참가자당 180건 초과의 task-level 기록을 보고한다. 정확한 총 유효행 수는 CSV 실측 전 not found. 동영상 수동 주석에서 작업 시각을 추출했다.
- 필드: MW는 누적 처리수량, Start, End. CW는 누적수량, Grab, R1 start/stop, Pick, R2 start/stop, End. hh:mm:ss는 벽시계가 아니라 세션 시작부터의 경과시각이다. 출처: https://ore.eu/article/view/962?tab=metrics .

**재현 시험(본 보고서 제안):**

$$
T^{MW}_{ik}=t^{End}_{ik}-t^{Start}_{ik},\qquad
T^{CW}_{ik}=t^{End}_{ik}-t^{Grab}_{ik}
$$

$$
T^{robot}_{ik}=(t^{R1stop}_{ik}-t^{R1start}_{ik})+
(t^{R2stop}_{ik}-t^{R2start}_{ik})
$$

i: 실험 참가자/파일, k: 처리 단위, t/T: 초. 로봇 두 구간이 겹치지 않고 전체 작업 안에 포함되는지 검증한다. 겹치는 경우 두 구간 합계가 아닌 합집합 길이를 사용한다. 작업 전체시간에서 로봇시간을 뺀 값을 사람이 실제로 일한 시간으로 단정하지 않는다(대기·병렬 작업의 정의 필요).

$$
G_{ik}=t^{Start}_{i,k+1}-t^{End}_{ik}
$$

MW의 인접 작업 간 gap [s]은 비작업 구간 후보일 뿐이다. 보호휴게, 장애대기, 세션 경계가 라벨로 확인되지 않으면 회복 구간으로 넣지 않는다. 시간 역전, 단위수량 중복/리셋, 세션 경계, 로봇 단계 순서, 누락, 0 duration을 확인하고 사전에 정한 규칙으로 제외 사유를 저장한다.

1. MW와 CW를 별도 작업 유형으로 보관하고 같은 자료를 훈련·최종 시험에 섞지 않는다.
2. 참가자 단위 leave-one-out은 서비스시간 예측의 제한적 검증 후보이며 참가자 4명으로 일반화 결론을 내리지 않는다. 연속 작업의 앞/뒤 구간 분할과 세션 분할은 실제 경계가 식별될 때만 사용한다.
3. 측정 작업시간의 중앙값·분산·상위 분위수·연속 작업 자기상관, 누적 처리량을 비교한다. 외부 데이터의 작업시간을 TAKT 와이어 본딩·노광의 실제 시간으로 사용하지 않는다.

**알려진 전처리 및 결함:** 설명문은 불완전/불일치 행 제거 및 IQR 이상치 필터링을 명시한다. 따라서 원시 미제거 지연/긴 꼬리가 사라졌을 수 있다. 수동 업무는 경험이 있고 협동 업무는 초기 노출이라는 차이가 보고되어 있다. 작업자 4명, 업무 유형 및 경험의 혼재 때문에 시간 추세를 순수 피로 효과로 식별할 수 없다. 보호휴게, 야간/교대 시작, 오류 분자, 양품/폐기, 전체 교대 기회에 대한 라벨은 설명문에서 not found. 원본 영상/제거 전 자료의 재사용 라이선스와 접근 링크도 not found. https://ore.eu/article/view/962?tab=metrics

**판정:** P0 다운로드 후보. 사람/자동 장비의 작업시간 분리와 배치 모델의 데이터 인터페이스 테스트에는 매우 유용하지만, 피로 누적률과 회복률 검증에는 부적합하다.

### D02. IndustReal: ASML 연구 참여, 절차 오류 검출의 독립 벤치마크

Schoonbeek, Houben, Onvlee, de With, van der Sommen (2024), IEEE/CVF Winter Conference on Applications of Computer Vision (WACV), DOI https://doi.org/10.1109/WACV57701.2024.00431 ; 기관 https://research.tue.nl/en/publications/industreal-a-dataset-for-procedure-step-recognition-handling-exec/ ; 저자 페이지 https://timschoonbeek.github.io/industreal.html .

자료는 오류가 있는 산업 유사 조립 절차와 정상 절차를 다루며, 수행 동작을 인식하는 것(AR)과 성공적으로 완료된 단계(PSR), 조립 상태(ASD)를 구별하는 문제를 제시한다. ASML Research가 참여한 연구이지만 실제 반도체 생산 로그가 아니다.

| 항목 | 확인 내용 |
|---|---|
| 확보 | 저자 페이지의 Data/Code, https://github.com/TimSchoonbeek/IndustReal , 4TU 자료 DOI https://doi.org/10.4121/b008dd74-020d-4ea4-a8ba-7bb60769d224.v2 |
| 규모 | 원논문의 Table 1: 84 시퀀스, 5.8 h, 27명, 부품 36개. CVF COVE 카탈로그 파일 크기 77 GB: https://cove.thecvf.com/datasets/990 |
| 라이선스 | 대학 데이터 포털은 Apache-2.0 링크 표기: https://research.tue.nl/p/en/datasets/industreal-dataset-of-egocentric-videos-for-procedure-understandi . 실제 파일·코드·가중치 각각의 LICENSE/제3자 조건은 사용 전 재확인. 이번에 4TU DOI 재열기는 실패했고 GitHub 커넥터 README 접근도 404였으므로 코드를 다운로드/실행하거나 개별 라이선스 검증을 끝내지 않았다. |
| 제공 | 공개 부품 3D 모델, 주석, AR/ASD/PSR 평가, 코드 및 가중치가 논문/저자 페이지에서 안내됨. |
| 알려진 제약 | 일부 실수 유형을 검증/시험 분할에만 배치한다. 미지 오류에 대한 검출 일반화 시험을 의도한다. 표본이 특정 산업 유사 절차와 실험 참가자에 한정되므로 오류 빈도가 일반 산업의 발생률이 아님. 파일 결함 현황 not found. |

규모 및 범위 근거: https://openaccess.thecvf.com/content/WACV2024/papers/Schoonbeek_IndustReal_A_Dataset_for_Procedure_Step_Recognition_Handling_Execution_Errors_WACV_2024_paper.pdf (검색 결과 표와 서지/저자 HTML에서 확인; PDF 전체 분석은 하지 않음); https://cove.thecvf.com/datasets/990 ; https://ieeexplore.ieee.org/abstract/document/10484389 .

**TAKT에 가져올 것:** 오류 발생기와 오류 검출기를 분리하는 테스트 형식. 예를 들어 작업 단계 k의 정답 완료 상태 z_k, 센서/관측기의 추정 상태 zhat_k, 실제 업무 순서, 누락 및 잘못된 수행을 분리한다. 오라클은 알고리즘에 입력하지 않는다.

$$
Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN},\quad
F_1=\frac{2TP}{2TP+FP+FN}
$$

위 식은 제안하는 이진 오류 검출 보조 지표로, IndustReal 원논문의 모든 PSR 평가 지표를 대신하는 것이 아니다. 원래 벤치마크는 저자의 공식 평가 절차를 먼저 그대로 재현한다. 분모 0일 때 NA. 공장에서는 지연·오류의 사건 시각, 검출 시각, 정상 기회까지 함께 기록한다. 동일 영상의 프레임이 서로 다른 분할로 누출되지 않게 원 저자 분할을 보존한다.

**불가능한 것:** 77 GB 영상은 실제 교대 피로, 보호휴게, 직무별 자격, 상해 인시 또는 실험적으로 바꾼 교대 길이의 오류 원시 데이터가 아니다. 피로-오류 기울기, 작업자 생산성 배수, 레시피 오류율은 not found. 사람 얼굴/시선/생체 측정 데이터를 인력배치 개인 프로파일에 이용하지 않는다. 게임에 영상·모델을 번들하기보다 오프라인 검증용으로 분리한다.

### D02b. sustAGE — 확인만 하고 운영 피로 모형에는 제외할 자료

Papoutsakis, Papadopoulos, Maniadakis, Papadopoulos, Lourakis, Pateraki, Varlamis (2022), sustAGE User Postures & Actions Monitoring dataset, Zenodo, https://zenodo.org/records/7043787 ; EU 카탈로그 https://data.europa.eu/data/datasets/oai-zenodo-org-7043787 . 차량 도어 조립 환경에서 촬영한 동작·부담 자세 주석·심박 데이터로 작업 노출 분류나 인체공학 연구에 관계된다. 원문 레코드 접근 경로는 확인했으나 정확한 파일 크기/참가자 수 및 개별 파일 라이선스 not found(본 조사에서 확인되지 않음). 원본 파일 결함 not found. 개인 심박 또는 영상에서 직원 건강/피로를 추정하는 모델은 본 문제의 스케줄러 정보 범위를 벗어난다. 자세 위험 등급과 시간 구간을 익명 직무 단위로 외부 검증하는 별도 연구라면 이용 조건과 동의 범위 확인 후 검토할 수 있다. 오류 기회, 교대별 오류 결과, 회복 계수는 이 자료로 검증할 수 있다고 확인하지 못했다.

## 3. 수면/각성 실험 및 실제 교대 정책 데이터

### D03. OpenNeuro ds004902: 정상 수면 대 수면박탈의 PVT 분포 비교

Xiang, Fan, Bai, Lv, Lei (2024), Scientific Data 11:427, https://doi.org/10.1038/s41597-024-03268-2 ; 본문 https://www.nature.com/articles/s41597-024-03268-2 ; 논문 고정 데이터 버전 https://doi.org/10.18112/openneuro.ds004902.v1.0.4 .

확보: https://openneuro.org/datasets/ds004902 또는 NEMAR 미러 https://nemar.org/dataset/on004902 . NEMAR 미러는 CC0와 71명, 전체 8.29 GB, ZIP 4.5 GB를 표시했다. 미러 판본과 논문 판본은 다를 수 있다(NEMAR 표기 OpenNeuro v1.0.8, 논문 v1.0.4). 행태 파일(PVT)만 우선 내려받고 논문 판본과 동일한 파일인지 버전·해시를 기록한다. 데이터와 분석 코드가 OpenNeuro에 함께 공개되었다고 논문 Code availability가 명시한다. 코드의 별도 LICENSE 확인은 not found.

실험은 동일 참가자 정상 수면(NS)과 24–30시간 각성 조건(SD)을 순서 균형화해 비교한다. 참가자 연령은 17–23세, 정상 수면과 수면박탈 측정 시각 차이가 1.5시간 미만인 경우는 58명이다. 표본 71명 전체가 모든 모달리티의 완전 자료를 보유했다고 가정하지 않는다. 논문은 PVT 비교에 t(29)를 보고한다. 출처: 위 Scientific Data 본문 Methods, Technical Validation.

**이 자료로 검증할 정확한 측정량:**

$$
L_s=\sum_{k\in\mathcal V_s}\mathbf1(RT_{sk}>500~ms),\qquad
\ell_s=\frac{L_s}{|\mathcal V_s|}
$$

s: PVT 세션, k: 유효 자극 반응, RT [ms], L: 세션당 lapse 수, ell: 유효 자극당 lapse 비율(본 연구의 보조 정의). 유효 반응 집합 및 누락/false start 처리 규칙은 논문/데이터 문서대로 정한다. 원논문은 median RT, SD of RT, RT>500ms lapse 수를 비교했다. 비율과 개수를 구별하고 세션 길이가 다르면 단순 합산하지 않는다.

$$
\Delta_i = L_{i,SD}-L_{i,NS},\qquad
\bar\Delta=\frac{1}{n}\sum_i\Delta_i
$$

n: 두 조건 모두 유효한 참가자 수. 논문 t 통계는 RT 표준편차 t(29)=-7.31, lapse t(29)=-4.72, 두 p<0.001을 보고하나 median RT t(29)=0.04, p=0.97로 보고한다. 차이의 부호는 저자 조건 순서에 따른다. 저자 검정을 재현할 때 71명 전체를 억지로 분모에 사용하지 않는다. PVT의 일부 결과가 달라졌다고 모든 작업 소요시간이 일정 배율로 늦어진다고 해석하면 이 검증 사례와 충돌한다. 출처: https://www.nature.com/articles/s41597-024-03268-2 .

**알려진 파일 품질 이슈:** NEMAR 페이지 https://ww2.nemar.org/dataset/on004902 는 해당 미러에서 218 EEG 녹화 중 213개 viewable, 5개 file_read_error와 헤더가 요구하는 샘플 수보다 실제 데이터가 부족한 문제를 열거한다. 이 기록은 EEG 뷰어 문제이며 PVT 원시 파일도 같은 문제가 있다고 단정할 수 없다. 미러 버전에 따라 수정될 수 있으므로 확인 시점 및 실패 파일 목록을 남긴다. NS/SD 세션명은 조건이며 시간 순서가 아님. PVT 완전 사례 수, 결측 사유와 세션 측정시간 차이를 검증한다.

**사용 제한:** 극단적 수면박탈 실험은 정상적인 8/12시간 교대, 작업 중 몇 분 휴게, 반도체 오류·상해 발생률을 재현하지 않는다. 현장 직원의 실제 수면, EEG, 성격, 기분, 연령을 추정하기 위한 운영 자료로 사용하지 않는다. V2 수준은 각성 대리지표에만 해당한다. 회복 곡선 및 만성 누적 효과의 식별은 D03 두 조건만으로 불가능하다.

### D04. ROSTERS: 공개 다운로드가 아닌 연구 신청형 교대 오류 원자료

기존 보고서가 인용한 Landrigan, Rahman, Sullivan et al. (2020), NEJM 382:2514–2523, https://doi.org/10.1056/NEJMoa1900669 에 새로 연결되는 실제 연구 저장소를 찾았다. NIH/NHLBI BioLINCC accession HLB02452121a, https://biolincc.nhlbi.nih.gov/studies/rosters/ .

| 항목 | 근거가 확인된 내용 |
|---|---|
| 확보 | Request Data → 계정 등록/로그인 → 자료 신청. 페이지 하단에 공개 Data Dictionary(587.3 KB), Annotated Forms(3.0 MB), Final protocol(1002.5 KB), MOPS(22.2 MB) 표시. 원자료의 ZIP 크기 및 실제 배포 형식 not found. |
| 연구 기간/설계 | 2013–2017, 미국 6개 소아 ICU의 cluster-randomized crossover, 일정별 wash-in 4개월 후 자료수집 8개월. |
| 규모 | 환자 6,577명, 환자일 38,821일, 전공의 336명, 413 rotations. 환자일 EDWR 18,749, RCWR 20,072. 중복/교차 참여가 있으므로 팔별 사람 수 단순 합산 금지. |
| 일정 조작 | EDWR의 24시간 이상 연장 교대와 RCWR 최대 연속 16시간 일정. |
| 결과 | 심각한 의학적 오류는 예방 가능 유해 사건 또는 near miss. 관찰자·차트 검토·보고 및 일정/기관을 모르는 의사의 분류. |
| 라이선스 | 페이지 Consent의 Commercial Use Data Restrictions 및 Area of Research 항목 No. 이는 자유 재배포 CC0나 즉시 다운받는 오픈 데이터라는 뜻이 아니다. 신청 승인 및 해당 이용계약·기관 심의 조건 확인 전 다운로드·번들·2차 공개 금지. 정확한 최종 계약 조건 not found(신청하지 않음). |

위 표의 출처: https://biolincc.nhlbi.nih.gov/studies/rosters/ . 연구 등록 링크 https://clinicaltrials.gov/study/NCT02134847 . 공개 자료사전의 다운로드 링크 존재를 확인했으나 PDF 내부 모든 변수명·원시 연결키는 읽거나 검증하지 않았다.

이 자료의 독특한 가치: 일정 단축으로 각성 측면이 개선될 가능성과, 인계·업무량·인력비 등 운영 경로를 동시에 다룰 수 있는 연구 설계다. 저장소는 RCWR에서 오류가 더 많았으며 환자/전공의 부담도 더 높았고 기관별 효과가 달랐다고 요약한다. 이를 일정 길이 하나의 단조 위험 배수로 설명하지 않는다. 이미 기존 보고서가 연구의 정량 결과를 다루었으므로 수치 반복보다 자료 신청과 재현 계약을 중점으로 한다.

**제안 재현 지표:**

$$
IR_a=1000\frac{\sum_{u\in a}E_u}{\sum_{u\in a}D_u},\qquad
IRR=\frac{IR_{RCWR}}{IR_{EDWR}}
$$

E_u: 해당 분석 단위의 심각 오류 건수, D_u: 환자일, a: 배치 팔. IR 단위는 1,000 환자일당 오류. 단순 집계 IRR은 원 논문의 군집/교차/업무량 보정 모형과 같지 않다. 원 논문 분석 계획 및 자료사전이 허용하는 관찰 단위대로 재현해야 한다. 단축 일정의 총 정책 효과 분석에서는 정책에 따라 바뀐 업무량을 결과 경로로 포함하고, 별도의 기전 분석에서는 동일 업무량 조건을 명시한다. 기관 단위 홀드아웃과 군집 단위 불확실성을 계획한다.

**확립/한계:** 무작위 교차 연구 설계와 관찰된 방향은 해당 ICU에 한정된다. 실제 공장의 교대별 기회당 레시피 오류, 보호휴게 효과, 피로 회복 시정수, 인력비 단가에 대한 직접 검증이 아니다. 개인의 임상/건강 변수는 TAKT 스케줄러에 가져오지 않는다. 자료에 실제 원하는 개별 오류 타임스탬프 및 근무시간 매칭이 전부 있는지는 신청 전 not found. 미공개 원자료의 결측·코딩 오류 목록 not found.

### D03b. 기존 FD-CSR / FIPS와의 결합은 입력 시나리오 수준만

기존 보고서의 FD-CSR https://sleepdata.org/datasets/fdcsr 및 설명 https://sleepdata.org/datasets/fdcsr/pages/README.md 는 수면 제한과 일주기 불일치 하의 PVT/DSST/KSS 등을 설명한다. 비상업적 이용 전용이 명시돼 있으므로 상용 게임 제품에 내장하지 않는다. 원자료 파일 수와 크기는 미신청 상태에서 not found. 자체 코드 FIPS 비교 기준은 https://humanfactors.github.io/FIPS/ 및 Wilson, Strickland & Ballard (2020), JOSS 5(51):2340, https://doi.org/10.21105/joss.02340 에 있다. FIPS는 수면-각성 이력을 받으며 R 기반, 기존 보고서에서 확인한 AGPL-3 조건 및 HRI 구현의 pre-alpha 표시를 재확인 대상으로 둔다. 코드 바이트/고정 릴리스 규모 및 현 설치 성공은 not found. 이번 연구에서는 이미 조사한 모델을 새 발견으로 세지 않는다.

D03의 극단적 두 조건과 FD-CSR의 여러 일정 조건을 외부 연구 비교의 서로 다른 시험으로 둔다. 실제 교대 시작/종료만으로 개인 실제 수면을 복원하지 않는다. 가상 수면 시나리오를 코드에 넣었으면 결과를 시나리오로 명시하며 제조 오류값으로 내보내지 않는다.

## 4. 실제 근무표·노출·상해·인시의 공개 통계

### D05. 한국 근로환경조사(KWCS): 한국 사업장 시나리오의 외부 기준

Cho (2023), Annals of Occupational and Environmental Medicine 35:e49, https://doi.org/10.35371/aoem.2023.35.e49 , https://aoemj.org/journal/view.php?doi=10.35371%2Faoem.2023.35.e49 .

- 확보: 산업안전보건공단 공공데이터포털 https://www.data.go.kr/data/15119761/fileData.do (CSV, 다운로드, 문항목록/자료이용 설명서), 메타데이터 https://www.data.go.kr/catalog/15119761/fileData.json ; OSHRI 영문 https://www.kosha.or.kr/eoshri/resources/KWCSDownload.do . 조사별 SPSS/SAS/STATA 및 영문 자료는 Cho의 자료 프로필에 안내. 다운로드한 회차와 질문 버전을 기록.
- 이용 조건: 공공데이터포털 레코드에는 무료, 이용허락범위 제한 없음. 회차별 다운로드·설명서의 별도 이용 규칙을 확인한다. 파일별 바이트와 실제 행 수는 미검수 상태에서 not found.
- 범위: 국가 승인 횡단면 표본조사, 2006년 이후 조사, 약 5만 취업자 대상, 130개 넘는 문항. 주간 근무일/시간, 야간 근무·10시간 초과 근무일, 교대 유형, 작업 속도와 반복작업, 물리·환경 노출, 피로/상해 등의 자기보고 항목. 정확한 열명과 조사 회차별 동일성은 자료사전으로 확정해야 한다.

**기존 일반 보고서에 없던 재현 목표:** Lee, Lim, Kim, Yun, Yoon, Won (2020), International Journal of Environmental Research and Public Health 17(20):7617, https://doi.org/10.3390/ijerph17207617 ; 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC7589804/ . 2017 제5차 KWCS의 50,205 응답에서 18,330 수작업 근로자 분석 표본을 구성했고, 직업관련 상해는 지난 12개월의 자기보고 업무 관련 상해로 정의했다. 근무시간·근무일·교대·시작종료 일정의 규칙성 질문으로 규칙적/불규칙을 나눴다. 불규칙 근무의 상해 조정 OR 1.66 (95% CI 1.32–2.09), 수작업 근로자 상해 보고 비율 2.1%. 근무일수 불규칙 조정 OR 1.52 (1.21–1.90). 논문 원자료 재추출·재분석은 이번에 하지 않았다.

$$
\log\frac{p_i}{1-p_i}=\alpha+\beta I_i+\gamma^\top X_i,\qquad OR=\exp(\beta)
$$

I_i: 논문이 정의한 불규칙 근무 여부, X_i: 조사 분석의 교란 보정 벡터, p_i: 지난 12개월 상해 보고 확률. 이는 논문 로지스틱 분석의 일반 표기다. 표본 가중치·결측 규칙·질문 코드·정확한 공변량은 원논문과 자료 이용 설명서에 맞춰야 한다. 연구 재현을 위한 교란 보정 변수 사용과 운영에서 개인의 건강/인구 특성 기반 차등 배치는 별개다. 시뮬레이터의 운영 레버는 근무표와 직무 조건만 대상으로 한다.

OR을 작업 기회당 오류 배수로 쓰지 않는다. 기초 위험 p0가 알려진 동일 결과·동일 집단에 한해 다음 관계가 성립한다.

$$
p_1=\frac{OR\,p_0}{1-p_0+OR\,p_0}
$$

12개월 개인 수준 상해 p를 시간당 상해 hazard 또는 로트당 오류 확률로 환산하려면 실제 노출과 시간 모형이 추가로 필요하며, KWCS 논문만으로는 not found.

**전이 제한을 보여주는 외부 재현 연구:** Park & Ahn (2026), Journal of Occupational and Environmental Medicine 68(5):e331–e336, https://doi.org/10.1097/JOM.0000000000003627 은 2017 KWCS와 2015 EWCS의 생산직 임금근로자 분석에서 예측 불가능한 근무표 변경과 사고의 조정 OR을 한국 2.733 (1.859–4.018), 유럽 1.142 (0.811–1.610)로 보고한다. 이는 서로 다른 지역·측정 맥락에서 동일 효과를 가정하면 안 된다는 검증 문제를 제공한다. EWCS 원시 자료의 접근 계약/파일 규모는 이 조사에서 not found이므로 독립 재현 완료라고 주장하지 않는다.

**알려진 결함/한계:** Cho의 자료 프로필은 응답의 주관성, 과거 기억 오류, 전문 진단이 아닌 자기판단, 회차별 새로운 횡단면 표본이어서 인과 추론이 불가능하다는 한계를 명시한다. https://aoemj.org/journal/view.php?doi=10.35371%2Faoem.2023.35.e49 . 직무별 실제 연속 작업 세션, 보호휴게 시작종료, 정상 작업기회 분모, 원인 확정된 불량이 없어 f/d 시정수나 공정별 hazard를 학습할 수 없다.

### D06. 미국 ATUS: 운영시간의 합성 시나리오 입력 검증만

BLS American Time Use Survey, 2024 Microdata Files https://www.bls.gov/tus/data/datafiles-2024.htm . ZIP은 CSV와 SAS/SPSS/Stata 입력 프로그램을 제공한다. 2024 Activity ZIP 2.2 MB(활동 코드·시작종료·장소), Respondent 0.5 MB(고용 상태/소득), ATUS-CPS 5.3 MB, replicate weights 9.1 MB. 여러 회차 통합 자료도 제공(2003–2025 Activity ZIP 81.5 MB) https://www.bls.gov/tus/data/datafiles-0325.htm .

라이선스: BLS 공공영역 정책(제3자 저작물 예외, BLS 출처 표기 요청) https://www.bls.gov/opub/copyright-information.htm . 정확한 2024 노동자 활동 행 수 및 원시 결함 기록 not found.

**검증 가능:** 하루 활동 간 시간 일관성, 집단 수준 업무 시간·회복 기회 시나리오 및 근무 외 시간 불확실성의 입력 생성. 하나의 일지에서 전체 시간을 분할하고 중복/자정 횡단/누락 및 가중치를 확인한다. 직장 내부 보호휴게·교대 사이 실제 회복의 종단 측정, 업무별 오류·제조 비용은 not found. 개인의 가정생활·실제 수면을 회사가 추정해도 된다는 근거가 아니다. 가상의 인력배치 실험의 집단 분포에만 사용하며, 개인 식별/점수화에는 사용하지 않는다. 공장판에는 KWCS와 실제 교대표가 우선이다.

### D07. 임금/인력비의 공개 외부 기준: BLS OEWS 및 한국 공개 집계

BLS May 2025 OEWS Table 1 (2026-05-15 발표) https://www.bls.gov/news.release/ocwage.htm ; 표 https://www.bls.gov/news.release/ocwage.t01.htm ; 산업별 XLSX 접근 https://www.bls.gov/oes/currenT/oessrci.htm ; 직종코드 https://www.bls.gov/oes/2025/may/oes_stru.htm . 대략 830 직종, 산업 및 지역별 임금 추정치를 제공한다. 파일 바이트 not found. 라이선스는 위 BLS 공공영역 정책.

2025년 5월 미국 Semiconductor Processing Technicians(SOC 51-9141) 표의 시간당 중앙값 USD 24.73, 평균 USD 28.93, 연간 평균 USD 60,180. 이는 기본적 임금 시나리오 참조값이지 TAKT 사업장이나 특정 반도체 공정의 고용주 총원가가 아니다. 실제 야간/초과근무수당, 복리비, 세금, 휴게 유급 여부, 지역·숙련별 실제 지급값 not found. 직종별 중앙값과 산업 전체 평균을 혼용하지 않는다. 한국 고용노동부 고용형태별근로실태조사의 임금·근로시간 공개 표는 https://www.data.go.kr/en/data/3069915/fileData.do 에 접근 경로(OLAP Excel/CSV/TXT, 무료·이용범위 제한 없음) 안내. 세부 다운로드 행 수, 반도체 직무별 피로 연계 계수 not found.

**비용 입력 계약(설계 제안):**

$$
C_{\rm labor}=\sum_{g,s}
\left[w_g H^{paid}_{gs}+
v^{OT}_{gs}H^{OT}_{gs}+v^{night}_{gs}H^{night}_{gs}\right]
+C_{\rm relief}+C_{\rm training}
$$

g: 자격/직무군, s: 교대, w: 기준임금 [통화/h], Hpaid: 모든 유급시간 [h], vOT/vnight: 기본임금 위에 가산하는 추가 단가 [통화/h], HOT/Hnight: 실제 가산 해당 시간 [h]. 이미 유급시간에 포함된 대체 인력을 Crelief로 다시 합산하지 않는다. 각 관할의 중첩 가산 규칙과 임금 정의를 확인한다. 외부 임금 중앙값만 바꿔도 노동비 산술의 회귀 시험은 할 수 있지만 실제 비용정확도는 별도 급여/회계 자료 필요. 출처: 임금 통계 위 링크; 식은 본 보고서 제안.

### 4.1 기존 OSHA ITA와 공적 지침은 검증 분모가 아니다

요청한 세 기관 페이지를 직접 열었다. OSHA https://www.osha.gov/worker-fatigue 는 장시간·불규칙 교대와 위험, 교육/예방을 다루며, NIOSH https://www.cdc.gov/niosh/fatigue/about/ 는 여러 작업 요구와 반응·주의·판단 등 서로 다른 수행 결과를 설명한다. https://www.cdc.gov/niosh/learning/safetyculturehc/module-2/9.html 는 주간 교대 대비 야간 28%, 저녁 15% 증가를 교육 예로 제시한다. 같은 교육체계의 https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod3/12.html 는 8시간 대비 10시간 13%, 12시간 28% 증가를 제시한다. 이는 인과가 확정된 반도체 작업별 기본확률 또는 보편 multiplier가 아니며, 각 범주의 오류/사고 혼합 교육 집계다. 기존 보고서가 지침·연구를 검토했으므로 새 모형 계수로 가져오지 않는다.

기존 OSHA ITA https://www.osha.gov/itadata 와 case detail 사전 https://www.osha.gov/sites/default/files/case_detail_data_dictionary.pdf 는 기록된 상해의 근무시작·사건시각을 분석하는 후보이고, 연간 인시를 교대 경과시간별 위험 분모로 사용할 수 없다. 원시자료 파일 크기는 연도/범위별로 다르며 이번 별도 다운로드는 하지 않았다. 라이선스 상세/원시 결함 수는 not found. 원시 사례 건수 N_h와 사고 없는 근무까지 포함한 실제 노출 인시 E_h가 모두 있어야 다음 값을 계산할 수 있다.

$$
\widehat\lambda_h=N_h/E_h,\qquad E_h=\sum_i\int_{\mathcal T_i}\mathbf1(\text{교대 경과시간}\in h)\,dt
$$

lambda [사건/h], h: 교대 경과시간 구간, T_i: 실제 위험 노출 구간. 사업장-연도 인시를 각 사고 행에서 중복 합산하지 않는다. NLSY79의 신청/공개 경로는 기존 보고서 https://www.bls.gov/nls/getting-started/accessing-data.htm 에서 확인했으므로 중복 상세 조사하지 않았다.

## 5. 교대·인력 배치 최적화 대회 및 정답 인스턴스

### B01. INRC-II — 미래 수요 누수 없이 교대 상태를 이월하는 시험

Ceschia, Dang, De Causmaecker, Haspeslagh, Schaerf (2019), Annals of Operations Research 274, https://doi.org/10.1007/s10479-018-2816-0 ; 저자 기관 https://air.uniud.it/handle/11390/1129123 . 2015년 대회 공식 데이터 https://mobiz.vives.be/inrc2/?page_id=20 , tools https://mobiz.vives.be/inrc2/?page_id=245 .

- 확보: JSON/XML/TXT 형식의 테스트/대회/hidden/extended 데이터, 28 late instances, 60 hidden instances, simulator, validator, XML schema. 테스트 세트에는 일부 해가 제공된다. 4주/8주 인스턴스의 단계적 문제 구조는 https://pmc.ncbi.nlm.nih.gov/articles/PMC6394597/ 에서도 확인. 각 ZIP 용량과 정확한 총 고유 파일 수는 not found. 공개 자료 페이지에서 데이터 및 Java 실행 도구의 명시적인 재배포 라이선스는 not found. 내부 연구 비교용 사용 조건을 확인하고 제품 배포물에 무단 포함하지 않는다.
- 입력: 전역 scenario, 이전 배치/누적 계수 history, 현재 주의 수요 및 요청. 다음 주의 실제 커버리지 수요는 현재 주 해를 제출하기 전에는 알 수 없다는 대회의 단계적 정보 제약을 지킨다.
- 결함/제약: 공식 feasibility checker 웹서비스는 2015년 6월 15일 이후 종료되었다고 안내하며 오프라인 버전은 요청할 수 있다. 데이터 조합에 따라 infeasible 인스턴스가 가능하다. https://mobiz.vives.be/inrc2/?page_id=245 . 배포된 과거 OS/Java 도구가 현재 환경에서 실제 작동하는지는 not found. 모든 공개 hidden 인스턴스는 현재 누구나 볼 수 있으므로 진짜 비공개 미래 검증자료라고 할 수 없다.

**우리 테스트 설계:**

$$
x_{ids}\in\{0,1\},\quad \sum_s x_{ids}\le1,\quad
\sum_i q_{ik}x_{idsk}\ge m_{dsk}
$$

표기상 x_{ids}는 작업자 i·일자 d·교대 s 배정, x_{idsk}는 해당 교대 내 자격 업무 k 배정, q_{ik}∈{0,1}는 해당 자격, m은 최소 인력 [명]. 실제 구현에서는 x_{idsk}≤x_{ids}와 동일 시간대 중복 배정 금지, 자격 검증 및 휴게 커버리지도 강제한다. INRC의 공식 제약/목적함수를 그대로 가져온 식이 아니라 TAKT용 기본 형태다. 대회 원점수와 TAKT 안전제약·임금·품질비는 분리한다.

각 주 제출 시점에 당시 history만 넘기고 피로 대리 상태를 스냅샷으로 보존한다. future WeekData가 노출된 oracle 계획과 online 계획을 구분한다. 초기 이전 교대 이력을 임의 0으로 리셋했을 때 결과 차이를 별도 확인한다. 공식 validator가 불합격한 해는 낮은 위험비라도 채택하지 않는다.

**검증할 수 없는 것:** 간호 배치 계획 및 soft penalties는 사람별 실제 수면이나 실제 상해/오류 관측을 제공하지 않는다. 표준 대회에서 fatigue model coefficient나 안전한 근무표라는 인증은 not found. 그 점수를 공장 손익으로 환산하지 않는다.

### B02. SchedulingBenchmarks 1–24 — 정적 해 비교 및 이전 이력의 결함 노출

https://www.schedulingbenchmarks.org/nrp/index.html ; 명세 https://www.schedulingbenchmarks.org/nrp/instances1_24.html . 웹 표는 TXT/XML과 전체 ZIP, 해 검증 방법 및 최적화 참고 해를 제공한다. 인력 8–150명, 기간 2–52주, 교대 유형 1–32개(24개 정적 인스턴스). 파일 바이트 및 명시 재배포 라이선스 not found. 참고 알고리즘: Strandmark, Qu, Curtois (2020), Computers & Operations Research 120:104945(링크는 벤치마크 사이트 참조) https://www.schedulingbenchmarks.org/nrp/index.html .

작은 인스턴스 1은 8명/2주/1교대의 보고 해 607, 하한 607; 인스턴스 8은 30명/4주/4교대의 보고 해 1300, 하한 1300. 사이트는 해 검증과 하한 검증이 다름을 명시하며 큰 인스턴스 24의 best known solution/bound는 검색 캐시 사이에서 달라졌다. 최신성을 단정하지 않고 내려받은 스냅샷과 날짜를 고정하여 비교한다. https://www.schedulingbenchmarks.org/nrp/index.html .

문서가 지적하는 중요한 제한: 이전 계획기간의 구체 일정이 없고 회전/최대 연속 근무에 대해 경계일이 휴무라고 가정하는 등 특수한 경계 처리 규칙이 있다. 이는 장기간 누적 피로 검증에서는 부적절할 수 있다. https://www.schedulingbenchmarks.org/nrp/instances1_24.html .

벤치마크의 커버 부족/초과 비용은 다음 형태다(정적 명세의 cover penalty를 정리).

$$
C_{\rm cover}=\sum_{d,s}
[w^-_{ds}(m_{ds}-n_{ds})_+
+w^+_{ds}(n_{ds}-m_{ds})_+],\quad (x)_+=\max(x,0)
$$

m: 희망 인력, n: 실제 인력 [명], w: 벤치마크 점수/인원. 단위는 정해진 벌점이지 통화가 아니다. 공장 안전에 필수인 최소 인력 m^{safe}는 별도 하드 제약이고 희망 커버리지 목표만 soft로 둔다. 해당 인스턴스 자체의 원래 점수를 바꾸지 않고 TAKT 적응 시험을 분리한다.

### B03. Google OR-Tools CP-SAT: 재현 가능한 배치 솔버 기본형

공식 예제 https://developers.google.com/optimization/scheduling/employee_scheduling ; 소스 https://github.com/google/or-tools/blob/stable/ortools/sat/samples/nurses_sat.py (Apache-2.0 헤더 확인). 기본 예제는 4명, 3일, 일 3개 8시간 교대, 총 36개 이진 배정변수(계산상 4×3×3). 코드/의존성 설치 바이트 및 여기서의 실행시간 not found. 설치/언어 환경은 OR-Tools 공식 문서 기준으로 고정한다. 본 조사에서는 실행하지 않았다.

작은 예제의 목적은 누가 무엇을 수행할 수 있는지, 한 교대에 중복 배치하는지, 요구 인원이 충분한지 및 기본 목적함수를 검사하는 것이다. CP-SAT로 풀 수 있다고 해서 피로 모델의 생리·오류 정확성이 보장되지 않는다. Python 서비스의 후보 생성기로 먼저 시험하고, AMS가 사용하는 실제 제한시간 내 가능한 후보 수를 실측한다. 코드 버전·스레드·시간 제한·해 상태(OPTIMAL, FEASIBLE, INFEASIBLE, UNKNOWN)를 기록한다. 해당 예제의 알려진 코드 결함 not found. 피로 상태·휴게/교대비용과 자격 제약의 상세 연계는 TAKT의 신규 검증 대상이다.

## 6. 공개 모델 코드와 재현 패키지: 실제 계산할 수 있는 것의 경계

### C01. biorbd의 FatigueDynamicStateXia — 기존 일반 보고서의 3CC를 코드까지 연결

Michaud & Begon (2021), Journal of Open Source Software 6(57):2562, https://doi.org/10.21105/joss.02562 ; 보존 소프트웨어 릴리스 https://zenodo.org/records/4450303 (1.4.1, 1.7 MB tar.gz, MD5 명시) ; 현재 저장소 https://github.com/pyomeca/biorbd . 라이선스 파일은 GitHub 커넥터로 직접 확인: MIT, blob ced7a14d59c546efb8015e235ed2a3efd74d3b94, https://github.com/pyomeca/biorbd/blob/master/LICENSE . C++ 기반 Python/MATLAB 인터페이스, 패키지 또는 직접 빌드 경로는 https://pypi.org/project/biorbd/ 및 저장소 안내. 현재 문서와 2021 보존판의 동일 구현 여부는 실행 전 확인 필요.

직접 확인한 클래스 문서:
https://pyomeca.github.io/Documentation/biorbd/classBIORBD__NAMESPACE_1_1internal__forces_1_1muscles_1_1FatigueDynamicStateXia.html ; https://pyomeca.github.io/Documentation/biorbd/classBIORBD__NAMESPACE_1_1internal__forces_1_1muscles_1_1FatigueState.html .

문서에서 Xia의 동적 피로 모델 구현 및 active/fatigued/resting fiber 비율과 미분 출력, 합이 1인 상태 설정을 확인했다. 원 모델 Xia & Frey Law (2008), Journal of Biomechanics 41:3046–3052, https://doi.org/10.1016/j.jbiomech.2008.07.013 (기존 보고서 출처와 연결).

$$
M_A+M_F+M_R=1,\qquad
\dot M_A+\dot M_F+\dot M_R=0
$$

M_A, M_F, M_R: 활성/피로/휴지 근섬유 비율 [무차원]. 두 번째 식은 합 보존의 미분 조건이다. 같은 정규화 부하, 피로율/회복율, 초기값, 시간 단위를 사용한 후 다음을 비교한다. 기존 보고서의 3CC 식을 다시 구현했더라도 활성화 제어기와 시간 단위가 동일하지 않으면 동일 모델 재현이 아니다.

- 지속 부하 및 무부하 회복에서 수치 일치.
- 여러 구간으로 분할하고 중간 스냅샷을 저장/복원했을 때 상태·힘 예측 일치.
- 음수 및 총합 오차, dt 수렴, 요청 부하 포화의 경계.
- 노출 부하와 관절별 실제 최대 힘·토크 측정의 일치. 해당 작업의 부하 자료가 없으면 V2 불합격/미검증.

**알려진 결함 및 환경:** 저장소 troubleshooting은 debug 빌드가 느릴 수 있음을 안내한다. https://github.com/pyomeca/biorbd/blob/master/README.md . 구체적인 Xia 클래스의 수치 버그 및 실제 TAKT 실행 속도 not found. 정적 힘 모델을 전신 또는 인지 피로에 연결하면 안 된다. 개인의 신체 상태/질병 추정이나 인사 평가가 아닌 합성 부하 및 직무 단위 물리 검증만 사용한다.

**추가 물리 검증 문헌의 접근:** Yang, Rakshit, Barman, Xiang (2025), Frontiers in Physiology 16:1518847, https://doi.org/10.3389/fphys.2025.1518847 ; https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1518847/full 는 32명 참가자의 일부 자료로 4CCr 모형 파라미터를 추정하고 나머지 자료로 검증했다고 보고한다. 원자료는 저자가 제공할 수 있다고 명시하나 즉시 다운로드 가능한 전체 데이터·실행 코드 패키지·별도 데이터 라이선스·크기 not found. 정적 검증이 동적 작업 검증을 대체할 수 없다는 추가 검증 요구를 보여준다. 보조자료와 요청형 데이터를 실제 확보하기 전까지 정답지로 승격하지 않는다.

### C02. Arcascope circadian — 일주기 신호의 계산 비교, 라이선스 불일치

Tavella, Hannay, Walch (2023), Zenodo software v1.0.2, https://doi.org/10.5281/zenodo.8206871 ; 패키지 https://pypi.org/project/circadian/ (1.0.3 표시), 문서 https://arcascope.github.io/circadian/ ; 원 코드 https://github.com/Arcascope/circadian . pip install circadian==1.0.3 을 독립 연구 환경에서 사용하는 후보. 소스 파일 실제 바이트 및 설치 검증 not found.

문서는 Forger99, Hannay19, Hannay19TP, Jewett99 등 일주기 모형과 빛 입력 시간표를 제공한다. Forger99 구현 설명 https://arcascope.github.io/circadian/api/models.html 은 원 1999 파라미터가 아닌 Serkh & Forger 2014 파라미터를 사용한다고 명시한다. 따라서 논문 이름이 같다고 원 논문 수치와 정확히 같다고 기대하면 안 된다. 해당 문서가 제공하는 상태·입력 예:

$$
\dot n=60[\alpha(I)(1-n)-\beta n],\qquad
\alpha(I)=\alpha_0(I/I_0)^p
$$

n: 광수용기 활성 상태(무차원), I: 모델의 빛 강도 입력, I0: 동일 강도 단위 기준, t: 구현 시간 단위 h, alpha/beta는 위 식의 60과 결합한 모델 시간 단위로 확인, p: 무차원 지수. 이것은 일주기 모델의 한 상태 식이며 전체 모델의 x, x_c 방정식 및 빛 효과 B 없이 일주기 예측을 구현한 것이 아니다. 직무별 생산성이 아니다. 모델의 광강도 단위 및 모델별 출력 시점은 패키지 문서/코드 기준으로 확인한다.

**라이선스 실제 검사:** https://github.com/Arcascope/circadian/blob/main/LICENSE 를 커넥터로 읽어 MIT(2023 Kevin Hannay, blob c1fd568036a288fee5394f617c8172410f97d7ec)를 확인했다. 하지만 PyPI https://pypi.org/project/circadian/ 및 https://github.com/Arcascope/circadian/blob/main/settings.ini 는 Apache-2.0을 표시한다. 이를 하나로 정리해 단정할 수 없다. 선택한 릴리스의 배포물 내 LICENSE, 권리자 및 의존성 조건을 확인하고 불일치 해소 전 상용 제품 통합 보류. 패키지 분류 Beta. 명시적인 계산 버그와 작업자/제조 현장 독립 검증 결과 not found.

**시험:** 합성 주간/야간 빛 스케줄을 입력한 고정 버전의 위상 궤적과 우리 비교 모듈을 대조한다. 일정 변동으로 인한 집단 시나리오를 검사할 수 있으나 작업자의 실제 크로노타입·개인 빛 노출/건강 정보를 추정하거나 제조 오류를 직접 예측하지 않는다. 기존 HCRSimPY는 저장소에서 deprecated라고 표시되어 있다. https://github.com/Arcascope/HCRSimPY .

### C03. 피로 포함 인력 배치 최적화 NRPwF — lookup table 방식의 재현 후보

Klyve, Senthooran, Wallace (2023; 온라인 2022), Health Care Management Science 26:21–45, https://doi.org/10.1007/s10729-022-09613-4 ; 본문 https://link.springer.com/article/10.1007/s10729-022-09613-4 . 논문 CC BY 4.0 https://pmc.ncbi.nlm.nih.gov/articles/PMC10011308/ .

실제 간호 배치 문제를 토대로 수면 모형 결과를 lookup table로 근사하고 MIP/CP/LNS를 결합했다. 주간 07–15, 저녁 14:30–22:30, 야간 22–다음날 07:30 및 휴무의 사례를 사용하며 통근 전후 각각 45분 강제 각성을 가정한다. 30명/6주 규모의 실험을 보고한다. 이 가정은 해당 논문의 시나리오이며 TAKT에서 실제 개인 통근 또는 수면을 추론하는 근거가 아니다.

- 확보: 원문 수식·표·실험 설명은 공개. 코드/lookup table/전체 실험 인스턴스를 한 번에 얻을 수 있는 독립 실행형 재현 패키지 URL 및 크기, 별도 소프트웨어/데이터 라이선스는 not found. 논문의 CC BY를 미발견 코드에 적용하지 않는다.
- 검증 가능: 과거 일정 이력별 위험 요약을 빠르게 조회하는 후보 평가의 설계 참고, 근사로 누락되는 위험과 후처리 검사의 필요성.
- 검증 불가: 생체 정보 없는 실제 작업자의 개별 피로, 현장 반도체 오류율, 실제 배치 계획의 생산량, AMS 120초 예산 내 실제 속도. 논문 자체가 최대 피로 최소화 접근과 근사 후처리를 제시하지만 환자 또는 제조 실제 오류 감소를 이 최적화 실험으로 입증한 것은 아니다.

우리의 선택: 실제 사람의 개인 생물학을 모델링한 논문의 기능은 운영 배치에 가져오지 않는다. 직무군·일정 이력·보호휴게 기회 및 사전 정의한 공통 회복 시나리오만으로 계산하는 자체 lookup table을 비교 대상으로 둔다.

$$
\epsilon_{\rm LUT}=\max_{z\in Z_{\rm holdout}}|\widehat F(z)-F(z)|
$$

z: 가상 일정/노출 입력, F: 동결한 상세 모델 출력, Fhat: 근사 출력(동일 단위). 평균오차만 보지 않고 장시간/야간/불규칙 교대의 최대 오차를 검사한다. 근사로 실제 안전제약을 만족한다고 판정하기 전에 상세 모델/제약 검사로 재확인. 허용오차는 현 모델 정의와 의사결정 영향에 맞춰 사전 고정하며 수치 not found. 79초 what-if 비용을 줄일 실제 성능 수치 또한 not found.

## 7. TAKT 내부 데이터 계약: 외부 자산의 서로 다른 분모를 보존

### 7.1 근무표에만 기반한 상태와 비용/작업 관측

스케줄러의 입력은 작업자 역할 슬롯, 자격, 실제 근무/휴게, 직전 교대 종료부터의 회복 기회, 업무 종류·작업량·설비 상태·실제 커버리지다. 실제 수면/생체리듬/건강상태를 알아내거나 개인별 임금/업무배치를 불리하게 변경하기 위한 점수로 사용하지 않는다. 이 제한은 문제에서 주어진 범위 및 본 보고서의 설계 판단이다. NIOSH의 다요인 피로 설명 https://www.cdc.gov/niosh/fatigue/about/ 및 외부 데이터의 상이한 관측 구조(D01–D07)가 근거다.

기존 X035의 상태식을 테스트할 최소 인터페이스:

$$
f(t+\Delta t)=f_\infty+(f(t)-f_\infty)e^{-(a+b)\Delta t},
\qquad f_\infty=a/(a+b)
$$

a,b≥0 [h^-1]은 선언한 작업 노출/회복 상태별 계수, f∈[0,1]은 무차원 일정/작업부담 대리 상태, Δt는 h. a+b=0이면 상태 유지. 실제 측정 없이 f를 의학적 피로량으로 부르지 않는다. 공장판의 tick 길이는 알려지지 않았으므로 물류판의 30초를 적용하지 않는다. 위 식은 기존 보고서의 제안과 일치하는 수학적 단위시험 기준이며 외부 실험에서 검증된 반도체 계수가 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X035/webgpt.md .

서로 다른 외부 데이터가 제공하는 필드는 다음과 같이 연결하고 공통 스키마에서 빈 값을 명시한다.

| 엔터티 | 필수 필드 | 대응 자료 / 허용 범위 |
|---|---|---|
| Schedule | shift_id, start/end, actual/planned, prior_shift_end, coverage | INRC-II: 계획 제약/이전 일정, KWCS: 집단 문항 |
| Exposure | opportunity_id, task_type, start/end, workload, qualified_role, relief_flag | AI-PRISM: 소요시간 및 단계시각만; 보호휴게 not found |
| Outcome | opportunity_id, y, error_type, intercepted, inspection_complete, detection_time | IndustReal: 오류 주석/검출, 실제 피로 기회 not found |
| VigilanceBenchmark | scenario_id, subject/group(연구 전용), condition, RT, valid_trials | OpenNeuro/FD-CSR: 연구 비교만 |
| Injury | shift/task risk window, event count, observed person-hour | ITA는 사건 및 연간 시간만; KWCS는 12개월 보고 |
| PolicyTrial | arm, unit, phase, workload, outcome, exposure_unit | ROSTERS: 환자일/기관/일정; 제조로 치환 금지 |
| LaborLedger | role, paid_h, OT_h, night_h, wage rate, relief and training cost | OEWS/한국 집계는 외부 임금 기준, 실제 사업장 단가 필요 |

작업기회 ID는 업무가 실제 시작/완료/검출되었는지와 구별한다. 종료 미관측·검출 불가를 무오류로 코딩하지 않는다. 외부 데이터는 가상 시뮬레이터 사원과 직접 매핑하지 않는다.

### 7.2 모델 보정의 식별 문제를 테스트로 명시

제안한 작업별 기회 오류 모델의 예:

$$
\log\frac{p_{jk}}{1-p_{jk}}=\alpha_j+\beta_j f_k+\gamma_j^\top z_k
$$

j: 직무/작업종류, k: 기회, p: 해당 기회에서 정의한 오류 확률, f: 일정/작업부담 대리 상태, z: 작업량·시간대·자격/커버리지 같은 관측 가능한 업무 조건. alpha/beta/gamma는 무차원 회귀계수(공변량 스케일 정의 필요). 연속 위험 노출을 별도 모델링하는 경우:

$$
p_j(t,t+\Delta t)=1-\exp\left(-\int_t^{t+\Delta t}\lambda_j(u)\,du\right)
$$

lambda [h^-1]는 해당 위험 결과의 조건부 hazard, 사건/기회 모델과 동시에 중복 부과하지 않는다. 노출별 lambda의 숫자는 not found. 외부 PVT lapse, KWCS 연간 상해 OR, IndustReal 오류 주석, 임금 데이터는 서로 다른 alpha/beta를 가진 공장 작업별 로짓 학습용 단일 데이터셋이 아니다.

예를 들어 f가 직접 관측되지 않고 희귀 오류만 관측되면 누적계수와 beta가 동시에 변해 유사한 p를 낼 수 있다. 따라서 노출·휴게가 다양한 조건의 독립 측정 또는 모형 단순화가 필요하다. D01에서 보호휴게 구간이 관측되지 않고 D03에 일반 제조업 작업오류가 없다는 것이 실제 빈칸이다. 공정별 숫자를 임의로 보간하지 않는다.

### 7.3 보편 배수의 명시적인 반증 조건

외부 교육자료의 위험 배수(예: 1.28)를 곧바로 작업 기회당 확률에 곱하는 후보 M1과, 작업별 기초율 M0, 업무 조건 회귀 M2, 동적 대리부담 M3를 같은 홀드아웃에서 경쟁시킨다. M1도 확률인지 rate인지 명확하게 정의한 후 검증한다. rate ratio r을 일정 hazard 가정에서 사용할 경우 p'=1-(1-p)^r 이지 일반적으로 p'=r p가 아니다.

$$
\mathrm{Brier}_j=\frac1{N_j}\sum_{k\in j}(p_{jk}-y_{jk})^2,\qquad
\mathrm{O/E}_j=\frac{\sum_{k\in j}y_{jk}}{\sum_{k\in j}p_{jk}}
$$

y: 관측 완전한 기회의 실제 오류 0/1, N_j: 그 기회 수, O/E 분모 0은 NA. 업무별/교대별/휴게 후 경과시간별 calibration 및 신뢰구간을 평가한다. PVT lapse와 제조 오류를 합친 Brier score는 계산하지 않는다. D03에서 median RT는 차이가 유의하지 않으면서 lapse·변동성이 달랐다는 결과를 반증 fixture 설계의 근거로 삼되, 이를 제조 현장의 확정된 검증 결과로 바꾸지 않는다. https://www.nature.com/articles/s41597-024-03268-2 . 의료 일정시험의 업무량 경로도 M1의 단순성 검증에 사용한다. https://biolincc.nhlbi.nih.gov/studies/rosters/ .

실제 작업별 보정 오차 한계 ε_j, 비교 모델 손실 차이 한계, 최소 관측수는 사전 현업 합의가 필요하며 not found. 보편 multiplier가 핵심 작업에서 사전 합의한 보정/손실 기준에 실패하면 reject. 자료 부족은 inconclusive이지 승인 아님. 모형이 비교군보다 잘 일반화하지 못하면 더 단순한 모형을 채택한다.

## 8. 공개 증거 자산으로 구성하는 재현 시험 계획

아래 시험은 구현 제안이며 아직 수행 결과가 없다. 연구 자산 다운로드/실행 및 데이터 계약 단계를 따로 통과해야 한다.

| 시험 ID | 입력 | 출력/정답 | 실패 조건 | 수준 |
|---|---|---|---|---|
| T01 | 정규화 부담, 여러 work/break 구간 | 기존 X035 닫힌형 해 | 경계/단위/스냅샷 불일치 | V0 |
| T02 | biorbd 동적 상태·부하 | 보존합과 동등 구현의 궤적 | 수치·상태 불일치; 입력 정의 다르면 NA | V0/V1 |
| T03 | circadian 합성 빛 일정 | 고정 라이브러리 위상 출력 | 라이선스 불명확 또는 버전/파라미터 불일치 | V1 |
| T04 | INRC-II scenario/history/WeekData | 공식 validator, 점수 | 미래 수요 사용, 제약 위반, 이력 누락 | V1 |
| T05 | SchedulingBenchmarks 1/8, 후 큰 판 | 기준 해 비용 및 제약 | 목적함수 불일치/허위 최적성 | V1 |
| T06 | AI-PRISM MW/CW 8 CSV | 단계별 소요시간/처리량 | 시간 리셋, 중복 로봇시간, 필터링 무시 | V2(시간) |
| T07 | IndustReal 원본 분할 | 절차 오류 주석·공식 평가 | 분할 누수, 성공/실행 혼동 | V2(검출) |
| T08 | OpenNeuro PVT NS/SD | 짝 반응시간/ lapse 분포 | 참가자/세션 누수, 결측 0 처리, 단위 혼동 | V2(PVT) |
| T09 | 제5차 KWCS | Lee et al. 연구 집계 OR | 분모/회차/코딩 불일치 | 집단 연구 재현 |
| T10 | BioLINCC ROSTERS 승인 데이터 | 팔별 환자일·오류율, 업무량과 군집 | 환자/의사/교대 단위 혼동 | V3 |
| T11 | OEWS/KOSHA 임금 시나리오 | 비용 장부 단위·가산 | 통화/기간/기본수당 중복 | V1(비용) |
| T12 | 실제 공장 미사용 교대 | 직무별 기회·오류·처리량·안전 | 보정/동등성/현장 판정계약 실패 | V4 |

출처 대응: T01 기존 X035 URL, T02 https://github.com/pyomeca/biorbd , T03 https://arcascope.github.io/circadian/ , T04 https://mobiz.vives.be/inrc2/?page_id=245 , T05 https://www.schedulingbenchmarks.org/nrp/index.html , T06 https://zenodo.org/records/15340717 , T07 https://timschoonbeek.github.io/industreal.html , T08 https://doi.org/10.18112/openneuro.ds004902.v1.0.4 , T09 https://doi.org/10.3390/ijerph17207617 , T10 https://biolincc.nhlbi.nih.gov/studies/rosters/ , T11 https://www.bls.gov/news.release/ocwage.t01.htm ; T12는 내부 실측 계획(외부 자료 not found).

### 8.1 보관할 재현 manifest

다음 필드는 코드 구현을 시작하기 전의 제안이다. 이번 커밋은 보고서 파일 하나만 추가하고 별도 코드/데이터 파일을 만들지 않는다.

    dataset_id, title, origin_url, doi, version, retrieved_utc
    access_class, license_text_url, license_hash, redistribution_allowed
    file_path, byte_size, sha256, source_checksum, row_count
    schema_version, units, outcome_definition, exposure_denominator
    excluded_rows_by_reason, missing_by_field, split_manifest_hash
    code_repo, commit_sha, dependencies_lock, platform, seed
    metric_name, expected_output, tolerance, actual_output, verdict
    allowed_use, disallowed_use, evidence_level, reviewer

데이터 버전은 논문 DOI와 별개다. 라이선스 확인 없이 다운로드 가능한 자료를 자동 배포하지 않는다. 신청형 데이터는 승인된 환경에만 저장하고 공개 저장소에는 개인 행을 올리지 않는다. 익명 실험 참가자 식별자를 실무 작업자 식별과 연결하지 않는다. 합성·실측·논문집계·실행 코드의 원장을 분리한다. 각 자료의 원래 단위를 고정하고 파생 데이터의 변환식과 제외 로그를 남긴다.

### 8.2 최소한의 다운로드/실행 순서

1. 79.0 kB AI-PRISM 파일을 먼저 가져와 세션 시간 해석, 체크섬, 누락 및 IQR 필터링 문제를 문서화한다. 작은 일정 인스턴스 및 공식 해로 일정 validator를 검증한다.
2. biorbd 보존판/현재판 및 circadian의 정확한 버전/라이선스를 고정하고 별도 연구 환경에서 부품 검증. FIPS는 AGPL 조건을 고려해 별도 연구 비교 도구로만 둔다.
3. OpenNeuro의 행태 파일만 확보하여 짝 비교와 데이터 품질을 확인한다. 77 GB IndustReal 전부를 일단 받기보다 주석/정의/공식 평가 코드를 먼저 확보한다.
4. KWCS 회차 및 자료사전과 실제 코드북을 검토하여 집단 수준 통계 재현. ROSTERS 연구 신청은 별도 승인 및 사용조건 검토. 승인 전 raw 결과를 채우지 않는다.
5. 자체 공장에서 업무 기회와 실제 보호휴게 관측을 추가하고 기존 판 동작을 변경하지 않는 계측 단계부터 시작한다. 외부 자료에서 누락된 피로 누적/회복 및 오류 연결을 이때만 보정한다.

## 9. 동일 작업량 인력배치 및 미사용 교대 검증

### 9.1 배치 시험에서 수요와 실제 노출의 구분

ROSTERS가 제공하는 교대/업무량 설계 교훈, INRC-II의 기간별 입력 공개, AI-PRISM 시간 데이터의 업무별 단계 구분을 조합한 우리 시험 계획이다. 원자료를 서로 이어 붙여 한 공장으로 간주하지 않는다.

| 시험 팔 | 일정 조작 | 고정 및 관측 |
|---|---|---|
| A | 현재 기준판 | 외생 로트 도착, 제품 믹스, 설비/소모품 시드, 실제 적용 자격 |
| B | 동일 작업 기회·업무량에서 길이/휴게만 변화 | 기전 비교; 동일 검사 방식, 인계 차이는 기록 |
| C | 총 수요 동일, 보호휴게 및 대체 인력 배치 | 정책 총효과; 유급인시, 실제 업무량, 인계와 처리량을 결과로 |
| D | 연장근무 대신 추가 자격 인력 | 커버리지, 비용, 완료율, 노출당 오류, 미완료 모두 |
| E | 일정 기반 후보 근사 vs 전체 재실행 | 동일 초기 상태, 시드, 제한 시간, 상세 판정 계약 |

위는 가상 시뮬레이션 팔이며 실제 사람에게 위험한 근무를 강요하는 실험을 제안하지 않는다. 기전 실험과 총 정책효과 실험을 명확히 구별한다. 실제 비교는 사업장 안전 규칙을 먼저 적용한다.

$$
\Delta_r=Y_{r,B}-Y_{r,A},\qquad
CI=\bar\Delta\pm t_{R-1,0.975}\frac{s_\Delta}{\sqrt R}
$$

r: 독립 시드 쌍, Y: 비용, 양품, 오류, 미완료, 휴게 불이행 등의 사전 정의된 단일 지표, R: 시드 쌍 수. 독립 쌍 및 근사 조건을 확인한다. 결과가 희귀하고 비대칭일 경우 사전에 별도 구간 추정 방법을 정한다. 공통 외생 난수는 안정된 사건키로 공유하고 신규 정책이 생성한 사건을 강제 동일화하지 않는다. 동일 수요를 유지했더라도 미완료량이 늘어서 오류 관측 기회가 줄었으면 성과로 보지 않는다.

### 9.2 홀드아웃 분리

- 공개 벤치마크: 제작자 공식 분할 및 알려진 정답을 그대로 재현한 다음, 자체 신규 인스턴스는 정답을 동결해 테스트한다. 대회의 과거 hidden set을 이미 공개된 상황에서 완전한 비공개 시험으로 주장하지 않는다.
- 실제 PVT: 참가자 단위 분할, 조건 쌍과 시간/순서 정보 유지. 한 사람의 인접 세션을 학습과 시험에 섞지 않는다.
- 공장: 업무 기회 행을 무작위 분할하지 말고 교대 전체 및 시간순, 필요시 업무/설비/팀 단위로 묶는다. 훈련·튜닝·최종 시험 분리. 불규칙/연속 야간 등 학습에 없던 조건은 별도 OOD.
- 안전 제약은 모형 성능의 대용물이 아니다. 솔버의 해가 합법이라고 오류확률이 검증된 것은 아니며, 반대도 마찬가지.

정량 통과 기준(ε_j, 근사 오차, 시드 수, 최소 교대 수, 미완료 한도)은 이번 조사에서 not found. 모형 선택 및 검정력은 실제 변동성/기초 오류 기회의 수에 맞춰 사전 등록한다. 표본이 부족한 직무는 검증 불가로 남긴다.

## 10. AMS에서 달라지는 것 — 검출기와 레버를 분리

사용자 제공 내부 잠정 수치: 62 pinned moments, 81 scorable events, 감지 59/65, 올바른 설비 14/71(복수 42/71), 원인 8/71, 연결 레버 7/71, 해결 0/81. what-if 약 79초, 120초 예산. 정답 설비 직접 정비 5/5, top suspect 16/92. 이 수치는 외부 통계가 아닌 프로젝트 전제다. 이 보고서는 개선량을 측정한 것이 아니다.

새 공개 벤치마크는 세 가지 서로 다른 문제를 구별하도록 요구한다.

| AMS 문제 | 어떤 외부 증거로 시험할지 | 무엇을 성공으로 보지 않을지 |
|---|---|---|
| 오류/정상 행위의 구분 및 시점 | IndustReal의 수행/성공 구분과 오류 주석 | 단순 동작 인식, 사람의 건강 추정 |
| 작업 소요시간의 이질성 | AI-PRISM MW/CW | 모든 설비 물리시간을 동일한 피로 배수로 조절 |
| 인력·교대 레버 후보 탐색 | INRC-II / OR-Tools / NRPwF | soft 비용점수 개선만으로 안전/실제 해결 입증 |
| 위험 상태 변화 | OpenNeuro 및 FIPS의 연구용 비교, 현장 별도 보정 | PVT lapse를 레시피 불량으로 직접 치환 |
| 정책의 총효과 | ROSTERS의 업무량/배치 경로, 내부 짝 비교 | 교대 단축만으로 모든 결과 개선 가정 |

자료 URL: https://timschoonbeek.github.io/industreal.html ; https://zenodo.org/records/15340717 ; https://mobiz.vives.be/inrc2/?page_id=20 ; https://developers.google.com/optimization/scheduling/employee_scheduling ; https://doi.org/10.1007/s10729-022-09613-4 ; https://doi.org/10.18112/openneuro.ds004902.v1.0.4 ; https://biolincc.nhlbi.nih.gov/studies/rosters/ .

기존 사람 이동·유출·차량 등의 짧은 자연 종료 이벤트와 지속 업무 노출로 인한 미래 오류 위험은 다른 타입이다. 운영상 위험을 낮춘 레버를 이미 종료된 사건의 해결로 세지 않는다. 도입 이후 후보 수/정확도/해결률/경제 통과율 개선이 얼마나 될지는 not found. 먼저 사후 검증용 오라클과 당시의 관측 가능한 스케줄러 상태를 분리한 뒤 AMS의 후보 선별 및 상세 검산을 시험한다.

## 11. 미발견 증거 및 조사 한계

| 요청된 항목 | 판정 |
|---|---|
| 전후공정별 기회당 작업자 오류 및 교대/보호휴게 동시 관측 | not found |
| 제조업에서 오류 분자와 해당 작업의 전체 노출·정상 기회 분모가 함께 있는 공개 종단 자료 | 본 범위에서는 not found |
| 실제 반도체 교대별 단위시간 상해 hazard | not found |
| 반도체 공정별 피로 축적/회복 계수 및 정확도 계약 | not found |
| NASA/상업 모델과 동일 출력이 검증된 오픈소스, TAKT 자체 실행 비교 | not found(기존 FIPS 모델 연구용 후보와 다름) |
| 제조 피로/품질·비용·배치가 모두 포함된 공개 최적화 대회 | not found |
| 실제 노동원가·야간/초과근무 규칙·수당 및 작업분담 | not found |
| FIPS/biorbd/circadian/NRPwF로 실제 AMS funnel을 개선했다는 결과 | not found |
| BioLINCC 원시 데이터 및 INRC 전체 ZIP의 직접 실행/재현 결과 | 미실행; not found |
| circadian PyPI와 LICENSE 불일치의 권리자 확인 | not found |

자료 검색 및 원문 열람은 일반 웹 도구로 수행했다. 일부 출판사/PMC/4TU/NEMAR는 재열기 cache miss 또는 CAPTCHA가 있었으며 그 경우 검색에서 확인된 저자 원문·기관 메타데이터·DOI·공식 자료 안내로 근거를 제한했다. PDF 원문 자체에 대한 정밀 분석은 수행하지 않았다. 데이터 설명과 라이선스 원문 일부를 검토했지만 CSV/영상/생체 데이터 전량 다운로드, 원자료 통계 재현, 프로그램 빌드와 실행, 법률 검토, 연구자료 신청은 하지 않았다. 구체적 known bug를 발견하지 못한 것을 무결함으로 판정하지 않는다. 새 자료의 우선순위, V0–V4 등급, 상태/원장 인터페이스, 수학적 시험, 홀드아웃 및 배치 비교 계획은 본 보고서에서 선택한 설계 가설이다. 실제 모델 계수와 사업장 비용을 임의 확정하지 않았다.

## 12. 최종 권고 — 공개 재사용 증거 관점이 우리 사례를 바꾸는 것

| 우리 사례에 대한 변경 | 뒷받침하는 출처 URL |
|---|---|
| 첫 다운로드 자료를 실제 조립 작업시간 8 CSV로 선정하고 작업자/자동 장비 시간 분리를 시험 | https://zenodo.org/records/15340717 ; https://doi.org/10.12688/openreseurope.20530.1 |
| 오류 발생/검출/절차 성공을 다른 변수로 구현, 공개 절차 오류 벤치마크로 먼저 검증 | https://doi.org/10.1109/WACV57701.2024.00431 ; https://timschoonbeek.github.io/industreal.html |
| 피로의 반응시간·lapse 등 결과를 분리하고 보편적 생산성 배수를 독립 검증에서 탈락시킬 수 있게 함 | https://doi.org/10.1038/s41597-024-03268-2 ; https://doi.org/10.18112/openneuro.ds004902.v1.0.4 |
| 교대 정책의 실제 업무량·인계·오류 분모를 함께 검증, 연구 승인 후 원자료 재현 | https://biolincc.nhlbi.nih.gov/studies/rosters/ |
| 국내 근무조건/상해 관계를 집단적 sanity check로 재현하고 국가·직무 간 고정 배수 전이를 금지 | https://www.data.go.kr/data/15119761/fileData.do ; https://doi.org/10.3390/ijerph17207617 ; https://doi.org/10.1097/JOM.0000000000003627 |
| 교대·자격·커버리지·이력의 기계 검증을 오류모형보다 앞세움 | https://mobiz.vives.be/inrc2/?page_id=20 ; https://mobiz.vives.be/inrc2/?page_id=245 ; https://www.schedulingbenchmarks.org/nrp/instances1_24.html |
| 근육/일주기 코드는 오프라인 부품 비교기로 한정, 라이선스 확인 및 현장 오류 연결 별도 | https://doi.org/10.21105/joss.02562 ; https://github.com/pyomeca/biorbd ; https://github.com/Arcascope/circadian ; https://pypi.org/project/circadian/ |
| 후보 탐색에 lookup table 및 CP-SAT을 시험하되 상세 판정으로 다시 검산 | https://doi.org/10.1007/s10729-022-09613-4 ; https://developers.google.com/optimization/scheduling/employee_scheduling |
| 노동비는 외부 직무별 임금 시나리오와 내부 지급시간 장부로 검산 | https://www.bls.gov/news.release/ocwage.t01.htm ; https://www.data.go.kr/en/data/3069915/fileData.do |
| 공개 데이터가 빠뜨린 정상 기회·보호휴게·공정별 오류를 실제 현장에서 기록할 때만 현실 예측으로 승격 | https://www.osha.gov/worker-fatigue ; https://www.cdc.gov/niosh/fatigue/about/ ; https://ore.eu/article/view/962?tab=metrics ; https://biolincc.nhlbi.nih.gov/studies/rosters/ |
