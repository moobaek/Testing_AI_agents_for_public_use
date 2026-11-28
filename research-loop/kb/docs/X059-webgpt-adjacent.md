---
id: X059-webgpt-adjacent
question_id: X059
domain: game-design
source: webgpt-adjacent
title: 색상에 의존하지 않는 상태판
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #36 — 상태판 색상만으로 설비 정상·주의·위험을 전달할 때 발생하는 접근성 문제를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X059 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X059 연구보고서 — 관제·지도학·인간공학·통계적 위험 제어에서 가져오는 고밀도 공장 맵 접근성 설계

- 조사 기준일: 2026-11-29
- 관점: 이웃 분야 · 최근 동향(2021~2026). 일반 기준 조사보다는 이종 산업의 실제 과제, 실패 사례, 검증 기술과 전이 한계에 집중한다.
- 선행 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X059/webgpt.md (master, 조회한 blob SHA 9a9acb3c4b9a58e400459b687cbd9384edb184e1). GitHub 플러그인으로 본문 및 출처 목록을 확인했다. 기존 보고서의 상태 사전 전체, 고전적인 CVD 지도·조종석 실험, 기존 A/B 시험 절차 및 색각 모사 설명은 재서술하지 않는다. 규범 수치와 평가 정의는 독립적으로 읽을 수 있게 필요한 최소한만 남기고, 새로운 증거와 변경안에 집중한다.
- 방법: 일반 웹 검색. 출판사·연구자·공공기관 원문 페이지, 공개 초록, 공개 데이터 저장소의 설명을 교차 확인했다. Deep Research 미사용. 체계적 문헌고찰이나 메타분석은 아니다.

## 0. 결론 — 색에 의존하지 않는다는 원칙 다음의 문제

이전 보고서는 색 전용 상태 표시를 기각하고 색+도형+문자를 제안했다. 이번 조사에서 추가되는 핵심은 **중복 부호를 많이 넣는 것이 아니라, 가장 중요한 정보를 발견하고 정확한 설비를 지정하여 올바른 조치까지 완료할 수 있게 만드는 것**이다.

1. [관측] 2026년 전력 관제망 연구에서는 글리프 중심 설계가 경보 종류의 식별을 개선했으나 대상 위치 식별을 저하시킨 조건도 있었다. 따라서 빨리 발견하는지, 무엇인지, 정확히 어디인지, 무엇을 했는지를 별도 측정해야 한다. 숙련자의 기존 지도에 대한 친숙성도 효과에 영향을 주었다. https://doi.org/10.1111/cgf.70458
2. [관측] 2022년 에틸렌 공정 모사, 2024년 포름알데히드 공정 모사는 단순 화면 인식 이상의 작업부하·상황 인식·복구 과제를 평가했다. 화면에서 경보를 찾았다고 실제 복구를 성공한 것으로 세지 않는다. https://doi.org/10.1016/j.apergo.2021.103670 ; https://doi.org/10.1016/j.dib.2024.110170
3. [관측] 2025년 지도학 연구는 기존 팔레트를 유지하면서 색각 이상(CVD) 사용자의 식별과 비교를 개선하는 최적화 사례를 제시했다. 다만 색 최적화만으로 모든 핵심 상태를 알 수 있다는 뜻은 아니다. https://doi.org/10.1080/15230406.2024.2433462
4. [관행/규범] 2026년 NASA의 인간-시스템 표준은 중요한 과제에 필요한 정보의 동시 표시 및 색 이외의 단서를 명시한다. 우리 맵에서도 긴급 대상, 원인으로 알려진 사실, 필요한 조치와 시한을 여러 창에 흩어 놓지 않는다. https://standards.nasa.gov/standard/NASA/NASA-STD-3001_VOL_2 ; https://www.nasa.gov/reference/10-0-crew-interfaces-vol-2/
5. [전이 제안] 통계·ML의 위험 제어 방식처럼 디자인 후보를 탐색한 자료와 합격 판정 자료를 분리한다. 평균 플레이 점수가 높더라도 핵심 상태의 위험 혼동이 남으면 기각한다. 2025년 Learn then Test 연구는 다수 후보의 위험을 명시적 통계 검정 문제로 바꾸는 방법의 근거이지 게임에 대한 직접 성능 근거가 아니다. https://doi.org/10.1214/24-aoas1998

판정: 중복 부호 방식은 **구현 우선 후보**이다. TAKT에 대한 실제 CVD 사용자 무작위 비교 효과, 최대 허용 지도 밀도, 보편적인 아이콘 크기, 경제적 비용 개선폭은 not found. 이웃 분야의 수치로 채우지 않는다.

## 1. 연구 경계와 가정

[프로젝트 전제] 편집 가능한 공장 및 물류 판에는 설비 운전, 자재·버퍼, 경보와 작업지시, 계약, 진행도, NPC, 차량이 동시에 존재한다. 시뮬레이션의 시간 진행과 사용자 화면 시간은 별개다. 내부 브리프(2026-11-28)는 물류판에서 배치 시작에 수요·가동 가능성·모든 필수 부품 충족이 필요하다고 설명하며 공장판은 실제와 유사한 여러 고장을 주입한다고 설명한다. 이는 사용자 프로젝트 설명이지 외부 검증값이 아니다. 기존 보고서에서 이미 다룬 물리 원장과 UI 분리를 전제로 한다. 원문 맥락: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X059/webgpt.md

현재 상태 enum, 렌더링 엔진, 지도별 실제 픽셀 크기, 알람 발생빈도, 접근성 사용자 구성은 확인되지 않았다(not found). 따라서 다음 기호 및 정책은 새 UI의 설계 후보이며 기존 구현 사실이 아니다. 색각 이상 외에 저시력, 디스플레이 제한, 색을 보기 어려운 환경에도 유리할 수 있지만 별도 검증해야 한다. 전맹 접근성 전체, 의학적 진단, 실제 산업 안전 인증은 범위 밖이다. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

근거 구분:

| 표지 | 의미 |
|---|---|
| 규범 | 해당 표준·지침에서 직접 확인한 내용. 웹, 게임, 우주비행 등 적용 범위는 다름 |
| 관측 | 명시된 조건에서 연구자가 보고한 결과. TAKT로 외삽하지 않음 |
| 관행 | 기관의 권고 또는 이용 가능한 개발 도구 |
| 조건부 | 연구 조건에서 효과가 있거나 상충함. 실제 CVD·동적 게임으로 전이 불확실 |
| 제안 | 본 연구에서 만든 측정·구현·판정 방법. 수치는 제품 책임자의 사전 합의 대상 |

검색: power system control room visual alert encoding, process control human-in-the-loop dataset, color vision deficiency qualitative map optimization, black-and-white texture visualization, auditory icon clinical alarm, FAA standard palette, NASA crew interfaces, risk control learn then test, contrast accessibility. 직접 열기가 실패한 출판사 페이지는 검색 결과에 수록된 출판사 원문 발췌/초록 및 저자 기관 페이지를 이용했다. 유료 전문·보충자료 파일에 접근하지 못한 경우 명시한다. 논문 데이터의 독립 재분석 및 사용성 시험은 수행하지 않았다.

## 2. 최근 6개 연도에 새로 주목할 연구

| 연도 | 연구 및 분야 | 새로 가져올 것 | 원문 URL |
|---|---|---|---|
| 2021 온라인 / 2022 권호 | Simonson, Keebler, Blickensderfer, Besuijen, Applied Ergonomics 100, 103670. 공정 관제 | 실제 운전 작업부하와 물질 손실을 따로 계측 | https://doi.org/10.1016/j.apergo.2021.103670 |
| 2021 온라인 / 2022 권호 | Edworthy, Parker, Martin, Applied Ergonomics 99, 103609. 의료 경보 | 동시에 울리는 경보의 의미와 우선순위 식별 | https://doi.org/10.1016/j.apergo.2021.103609 |
| 2022 | Color and Shape efficiency for outlier detection from automated to user evaluation, Visual Informatics 6(2), 25–40. 시각 탐색·ML | 같은 의미를 여러 속성으로 표현하는 것과 다른 의미를 여러 속성에 조합하는 것의 구분 | https://doi.org/10.1016/j.visinf.2022.03.001 |
| 2023 온라인 / 2024 권호 | He, Zhong, P. Isenberg, T. Isenberg, IEEE TVCG 30(1), 1019–1029. IEEE VIS 2023 | 비색상 텍스처 설계 공간, 공개 시험 자산 | https://doi.org/10.1109/TVCG.2023.3326941 |
| 2024 | Amazu, Mietkiewicz, Abbas 등, Data in Brief 53, 110170. 공정 관제 | 시나리오별 인지·개입·작업부하 자료와 공개 원장 | https://doi.org/10.1016/j.dib.2024.110170 |
| 2024 온라인 / 2025 권호 | Chen Taisheng, Hu Kun, Chen Menglin 등, Cartography and Geographic Information Science 52(6) | 기존 색 체계의 유사성 보존과 CVD 판별력 최적화 | https://doi.org/10.1080/15230406.2024.2433462 |
| 2025 | Angelopoulos, Bates, Candès, Jordan, Lei, Annals of Applied Statistics 19(2), 1641–1662. ML·통계 | 여러 후보를 시험할 때 위험 통제, 별도 교정 표본 | https://doi.org/10.1214/24-aoas1998 |
| 2025 | Zhang, Yan, Wu, Ge, Sensors 25(24), 7589. 센서 경보 | 부호의 위치와 방향, 여러 색 단서의 효과 및 제한 | https://doi.org/10.3390/s25247589 |
| 2025 온라인 / 2026 권호 | Post, Racine, Color Research & Application 51(1), e70011. 항공관제 | 밝은 환경에서 화면 휘도와 팔레트 판별 시험 | https://doi.org/10.1002/col.70011 |
| 2026 | Baudains, Meso, Todeschini, Borgo, Computer Graphics Forum e70458 / EuroVis 2026. 전력망 | 종류 정확도와 위치 정확도의 상충, 숙련자 편향 | https://doi.org/10.1111/cgf.70458 |
| 2026 | NASA-STD-3001 Vol. 2 Rev. F, 2026-07-14. 우주비행 | 중요 정보의 동시 표시와 인간 오류 중심 검증 | https://standards.nasa.gov/standard/NASA/NASA-STD-3001_VOL_2 |

2022 Visual Informatics 논문의 저자명은 이번에 접근 가능한 출판사 발췌에서 확인하지 못했다(not found); DOI와 권호·쪽수·초록의 결과만 사용한다. 지도학 논문의 전체 저자열 역시 접근 제한으로 확인하지 못해 확인된 저자와 등으로 표시했다. 2026년 Jiang 등 Hue-Man Factor는 이전 보고서에서 상세히 다루었으므로 이번 연구의 신규 발견으로 계산하지 않았다.

## 3. 전력 관제: 경보를 찾는 것과 정확한 대상을 기억하는 것은 다르다

### 3.1 2026년 연구의 설계 및 결과

Baudains, P., Meso, A. I., Todeschini, G., Borgo, R. (2026), Visualization Guidelines for the Control Room: An Evaluation of Visual Alert Encoding with Domain Experts, Computer Graphics Forum, e70458. 2026-06-17 출판. 연구자 기관: https://kclpure.kcl.ac.uk/portal/en/publications/visualization-guidelines-for-the-control-room-an-evaluation-of-vi/ ; 원문: https://doi.org/10.1111/cgf.70458

[관측] 전력망의 단선도는 공장 연결망과 유사하게 위치가 중요한 노드-링크 도식이다. 연구는 기존 방식 VE1, 전선의 수용량을 색 대신 두께로 표현한 VE2, 노드의 글리프를 새로 만든 VE3을 비교했다. 실험 대상은 합성 전력망의 29개 변전소였으며, 58명 중 22명은 NESO의 관제 경험자 또는 관련 전문가, 36명은 온라인 모집 참가자였다. 한 참가자에게 부호별 10개 시행을 블록으로 제시하고 순서를 균형화했다. 새 경보 등장 후 검출 키, 이어서 위치·종류·심각도 질문을 분리했다. 약 12초에 해당하는 장시간 응답 24개를 분석에서 제외했다. 출처: 위 DOI의 §§5–7, 연구자 기관 페이지.

[관측] VE3에서 경보 종류 정확도는 작게 증가(p<0.05)했으나 위치 식별 정확도는 감소(p<0.01)했다. 저자들은 위치 식별 저하와 관련해 노드 이름의 표시와 경보 글리프 배치 차이를 검토했다. 전문가의 정확도는 높았지만 새 방식에 따른 속도 이득은 기존 방식에 대한 친숙성 때문에 줄어드는 경향을 보고했다. 직접 부호화된 정보와 그렇지 않은 정보를 구분해야 한다. 출처: https://doi.org/10.1111/cgf.70458

주의: 이 연구는 색상 팔레트만 바꾼 실험이 아니며 글리프, 색 사용, 위치·문자 표시 등의 설계가 함께 바뀌었다. 핵심 경보 심각도를 여전히 적/황으로 구분하는 조건이 있고 모든 방식에 점멸이 있었다. CVD 참가자만의 성능, 실제 조치 성능, TAKT용 효과크기는 not found. 장시간 응답 제외 방식을 그대로 가져오지 않는다. 단선도의 고정 위치와 편집 가능한 우리 지도는 다르다. 출처: https://doi.org/10.1111/cgf.70458

### 3.2 TAKT에서 무엇이 달라지는가

[제안] 색 자원을 설비·제품·NPC 소속에 무제한 배정하지 말고, 경보 계층의 주의 포착에 우선 배정한다. 정상 지도는 낮은 채도 또는 중립 배경이되 통행 가능 여부, 설비 종류, 연결성은 형태나 표식으로 남긴다. 경보가 다른 의미를 덮어써서는 안 된다. 후보 방식은 논문의 VE2/VE3 복제품이 아니라 원칙의 전이이다. 근거: https://doi.org/10.1111/cgf.70458 ; https://www.w3.org/WAI/WCAG22/Understanding/use-of-color

| 전력망에서의 문제 | TAKT 구현 후보 | 반드시 따로 검증할 실패 |
|---|---|---|
| 선로 색과 경보 색 경쟁 | 일반 배관/경로의 형태·선종과 경보 표식을 분리 | 물류 경로가 긴급 경보로 오인되는지 |
| 글리프는 종류 인식을 돕지만 이름 인식이 약해짐 | 설비 ID와 상태 글리프를 하나의 고정된 표식 묶음으로 유지 | 옆 설비를 정비하거나 잘못된 트럭을 호출 |
| 기존 배치에 대한 숙련자 친숙성 | 기존 사용자와 신규 사용자를 층화; 글자·기호의 의미와 위치 유지 | 업그레이드 직후 숙련자의 역전 |
| 단선도 위치가 고정됨 | 지도가 바뀌어도 의미 코드는 유지하고 지도 편집 후에도 ID에 연결 | 배치 변경으로 경보가 다른 설비에 붙음 |
| 점멸 의존 | 정적 형태와 문자로 의미 완결; 모션 감소 상태에서 검증 | 경보 애니메이션의 꺼진 프레임에서 놓침 |

위 표는 프로젝트 제안이며 성능 근거는 위 DOI와 XAG의 다중 채널 원칙 https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 에서 온다. 설비 이름과 글리프를 얼마나 떨어뜨리면 오류가 증가하는지, 실제 게임 최적 거리(px 또는 시각도)는 not found.

## 4. 공정 제어·산업 인간공학: 알람 숫자보다 조치 가능성

### 4.1 2022년 운전 작업부하 및 성과 연구

Richard J. Simonson, Joseph R. Keebler, Elizabeth L. Blickensderfer, Ron Besuijen (2022), Impact of alarm management and automation on abnormal operations: A human-in-the-loop simulation study, Applied Ergonomics 100, 103670. 온라인 2021-12-21. https://doi.org/10.1016/j.apergo.2021.103670 ; https://pubmed.ncbi.nlm.nih.gov/34952490/

[관측] 에틸렌 제조 공정의 고충실도 교육 모사에서 운전 자격을 갖춘 콘솔 작업자 11명이 참여했다. 경보 합리화 없음/합리화/운전 상태 기반 스마트 경보와 자동화 유무를 여섯 시나리오에서 비교했다. NASA-TLX 작업부하 및 플레어로 손실되는 물질을 성과 변수로 삼았다. 반복측정 MANOVA에서 경보·자동화 조건의 효과가 보고되었다. 공개 초록에서 TAKT에 바로 쓸 물질 손실 감소율·CVD 효과크기: not found. https://pubmed.ncbi.nlm.nih.gov/34952490/

[제안] 여기서 가져올 것은 색의 효과가 아니라 **실제 대응의 결과와 인지 부담의 분리**이다. 설비 표시를 개선했을 때 시뮬레이션의 생산량, 정지 비용, 부족 복구, 잘못된 정비를 추가로 계측한다. 단순 경보 억제는 상태 표시 접근성 개선과 다른 처치다. UI 비교에서 엔진의 고장 발생, 작업 시작, 소진 시각은 동일해야 한다. 경보 감지 로직을 바꿀 경우 별도의 실험으로 분리한다.

### 4.2 2024년 공개 인간-루프 실험 데이터

C. W. Amazu, J. Mietkiewicz, A. N. Abbas, H. Briwa, A. A. Perez, G. Baldissone 등 (2024), Experiment data: Human-in-the-loop decision support in process control rooms, Data in Brief 53, 110170. https://doi.org/10.1016/j.dib.2024.110170 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10909620/

[관측] 모의 포름알데히드 공정에서 92명이 네 집단으로 나뉘어 각각 세 가지 15–18분 시나리오를 수행했다. 감시, 알람 처리, 복구 계획 및 개입 과정을 기록하고, 경보 우선순위 적용 여부와 종이/화면/AI 절차 지원 구성을 비교했다. 시선, EEG, NASA-TLX, SART 등을 포함하는 데이터 설계다. 실험 질문 시점이 AI 지원 집단에서 달랐고 일부 측정 자료에는 누락이 존재한다. 데이터 설명: https://zenodo.org/records/13983582 ; 논문: https://doi.org/10.1016/j.dib.2024.110170

공개 코드·데이터 아카이브: https://zenodo.org/records/10695810 ; https://github.com/CISC-LIVE-LAB-3/dataset/tree/v1.1.0 ; https://zenodo.org/records/13984198 ; https://github.com/CISC-LIVE-LAB-3/dataset/tree/v1.1.2 . 기록 페이지의 파일 존재와 형식(CSV, MAT, XLSX 등)을 확인했으나 다운로드하여 변수별 분포를 재현하지는 않았다. 전체 자료가 동일 버전에서 완전히 포함되는지, 실제 CVD 참가자 수, 색 전용 대 중복 부호의 무작위 효과는 not found.

[제안] 이 자료의 작업 흐름을 다음과 같이 대응시킨다.

| 단계 | 공정 관제의 유사 과제 | TAKT에서 관측할 것 |
|---|---|---|
| 감시 | 정상 공정 유지 | 정상 설비 및 재고 읽기, 계약·NPC 주의 분산 |
| 탐지 | 새 경보 발견 | 렌더링 첫 표시부터 발견까지 실제 경과초 |
| 이해 | 상태·원인 파악 | 설비 ID, 자재 종류/수량, 경보 종류/우선순위의 동시 정답 |
| 계획 | 복구 절차 선택 | 허용 가능한 조치 중 적합한 조치 선택 |
| 개입 | 제어 및 평가 | 정확한 대상 조작, 실제 복구 및 비용 변화 |

산업의 개입 지원은 훈련된 작업자의 공정 절차를 목표로 한다. 게임에서는 사용자에게 최적 행동을 자동으로 알려주는 것이 접근성인지 전략을 제거하는 것인지 별도 판단해야 한다. 정보는 동등하게 제공하고, 결정 자체는 게임 설계상 플레이어에게 남기는 것이 기본 후보이다. 근거와 전이 제한: https://doi.org/10.1016/j.dib.2024.110170 ; https://doi.org/10.1111/cgf.70458

### 4.3 경보 폭주를 별도 시험한다

[제안/운영연구 비유] 경보 처리 대기열을 다음과 같이 측정한다.

$$B_{t+1}=\max(0,B_t+A_t-S_t)$$

B_t는 시작 시 미처리 경보 건수, A_t는 관측 구간에 추가된 건수, S_t는 해당 구간에서 실제 처리가 완료된 건수(기존·신규를 포함); 단위는 건, t는 고정된 실시간 구간 인덱스. 경보가 스스로 해제된 경우에는 별도 종료 항목을 두고 플레이어 처리 S와 혼합하지 않는다. 단순 회계 모형으로 서비스시간 분포가 지수라는 등의 가정은 하지 않는다.

$$\lambda=\frac{\sum_t A_t}{T},\qquad \mu=\frac{\sum_t S_t}{T}$$

T는 측정된 실시간 길이(분), 두 비율의 단위는 건/분이다. 정상 장면과 집중 경보 장면을 분리하고, 심각도별 미처리량·가장 오래된 중요 경보의 경과초·기한 내 처리율을 별도 비교한다. 중복 표시가 성공해도 알람이 한꺼번에 증가하여 놓치는 현상이 남을 수 있다. 외부 산업의 경보 빈도 기준을 게임의 합격 숫자로 이식하지 않는다. 대기열 정의는 프로젝트 제안; 공정 시나리오에서 경보 폭주를 포함할 근거: https://doi.org/10.1016/j.dib.2024.110170 ; https://www.tandfonline.com/doi/full/10.1080/10447318.2024.2376354

게임의 긴급 경보 적정 건/분, 지도 단위 면적당 임계 경보 밀도: not found. 플레이어 응답과 실패에 의해 튜닝할 게임 설정이다.

## 5. 지도학·시각화: 중복은 동일 의미의 복제이지 정보량의 무한 증가가 아니다

### 5.1 팔레트의 자동 최적화 — 2024~2025 지도학

Taisheng Chen, Kun Hu, Menglin Chen 등, Toward barrier-free cartography: a similarity- and discrimination-based approach to automatically enhance qualitative color schemes for color vision deficiency, Cartography and Geographic Information Science 52(6), 2025(2024 온라인). https://doi.org/10.1080/15230406.2024.2433462

[관측] 기존 팔레트와의 유사성, CVD 사용자의 색 판별력을 함께 고려한 최적화가 제안되었다. 텐진 지하철 지도 및 랴오닝 토지피복 지도에서 CVD 32명과 일반 색각 47명을 대상으로 식별·비교 과제를 수행했으며, CVD 집단에서는 수정 팔레트로 정확도가 높아지고 응답시간이 짧아졌다고 보고했다. 구체적 효과크기, 유형별 분산, 동적 지도 조치 결과는 접근 가능한 초록에서 not found. 논문 데이터 DOI: https://doi.org/10.6084/m9.figshare.25951633 (출판사에서 공개 주소를 확인했으나 이번 조회에서 링크 직접 열기에 실패해 내부 파일은 미확인).

[조건부] 경로 색은 네트워크 지도와 직접 유사하다. 기존 사용자 학습을 덜 깨뜨리는 팔레트 개선은 고려할 만하다. 그러나 공장 아이콘의 색 변화는 서로 겹치는 상태와 시간 흐름을 다루므로 팔레트 연구만으로 색 전용 설계를 승인하지 않는다.

### 5.2 시각 탐색과 기계학습 — 2022년

Color and Shape efficiency for outlier detection from automated to user evaluation, Visual Informatics 6(2), 25–40 (2022), https://doi.org/10.1016/j.visinf.2022.03.001

[관측] 무작위 격자 속 예외 항목을 찾는 과제를 사용하고 ML로 실험 매개변수 공간을 축소한 후 사용자 시험을 실시했다. 초록에서는 한 속성을 사용하는 경우 색 7종·형태 5종의 해당 과제 용량 한계, 동일 의미를 중복 부호화할 때의 이점, 두 속성의 조합을 알아내야 하는 경우의 성능 저하를 보고한다. 이는 그 실험의 관측이지 인간에게 허용되는 보편적 색·기호 개수가 아니다. 전체 저자명, CVD 하위집단, 상세 실험 효과 수치: not found(접근 가능한 원문 발췌에서 미확인).

[제안] 중복과 독립 축을 구분한다. 예를 들어 색과 삼각형과 '긴급' 문자가 모두 동일한 우선순위를 의미하면 중복이다. 반면 삼각형=설비 종류, 색=재고, 테두리=경보 확인 여부, 깜박임=계약 상태를 합쳐야 특정 조치를 알 수 있다면 복합 해독이다. 물리적으로 독립적인 축을 삭제하지 말고 독립된 읽기 영역을 제공한다. 우선순위·설비 ID·부족 품목의 조합을 외워야만 조치할 수 있는 구조는 후보에서 제외한다. 출처: 위 DOI ; https://doi.org/10.1111/cgf.70458

### 5.3 흑백 텍스처의 실용화 — IEEE VIS 2023 / TVCG 2024

Tingying He, Yuanyang Zhong, Petra Isenberg, Tobias Isenberg (2024), Design Characterization for Black-and-White Textures in Visualization, IEEE Transactions on Visualization and Computer Graphics 30(1), 1019–1029. https://doi.org/10.1109/TVCG.2023.3326941 ; https://content.ieeevis.org/year/2023/paper_v-full-1229.html

[관측] 기하학적 반복 무늬 및 의미 있는 아이콘 반복 무늬를 매개변수화하고 디자인 도구를 제공했다. 30명의 시각화 전문가가 66개의 막대·원·지도 표현을 만들었으며, 미적 평가와 지각 성능 평가는 각각 150명의 참가자를 대상으로 진행되었다. 선택된 텍스처 표현은 비텍스처 표현과 대체로 비슷한 지각 성능이었지만 표현 유형에 따른 차이가 있었다. https://pubmed.ncbi.nlm.nih.gov/37883265/ ; https://tobias.isenberg.cc/p/He2024DCB

[제안] 패턴은 넓은 저장 구역, 운송 경로, 선택 영역에 적합한 후보이고, 작은 설비 배지에서는 단순 윤곽·글자가 우선 후보이다. 패턴의 선 간격, 방향, 밀도는 축소·회전·움직임에서 모아레나 의미 소실이 발생하는지 시험한다. 위 논문의 정적 막대/원/지도 결과는 애니메이션 중인 3D 설비에 텍스처가 더 좋다는 직접 증거가 아니다. 작은 글리프의 적정 패턴 간격, 모바일·TV 환경의 성능: not found.

공개 자료: 연구자 사이트 https://tobias.isenberg.cc/p/He2024DCB ; 데이터·재현 자료 https://osf.io/n5zut/ ; 사전등록 https://osf.io/r4z2p/ ; https://osf.io/nyru7/ ; https://osf.io/8cy62/ ; 소스와 디자인 도구 https://github.com/tingying-he/design-characterization-for-black-and-white-textures-in-visualization . 연구자 페이지와 저장소 설명을 확인했으나 OSF 내부 데이터를 독립 분석하지 않았다.

### 5.4 센서 경보의 동적 막대 — 2025년

Jing Zhang, Qi Yan, Jinchun Wu, Weijia Ge (2025), Designing Dynamic Stacked Bar Charts for Alarm Semantic Levels: Hierarchical Color Cues and Orientation on Perceptual Order and Search Efficiency, Sensors 25(24), 7589. https://doi.org/10.3390/s25247589 ; https://pubmed.ncbi.nlm.nih.gov/41471581/

[관측] 32명의 경보 단계 인식 과제에서 전경·문자에 적용된 색 단서는 속도와 정확도를 개선했고 배경·눈금의 색은 효과가 작았으며, 가로 배치가 반응시간에 유리한 결과를 보고했다. 단서 수 증가도 해당 실험에서 유리했다. CVD 실제 참가자의 별도 효과는 확인되지 않았다(not found). 여러 곳에 같은 색을 반복하는 것을 비색상 중복과 혼동해서는 안 된다.

[조건부] 이 연구는 부호의 위치와 과제에 따라 효과가 다름을 보여준다. 따라서 상태 카드에서 채움 막대 자체, 수치, 경보 위치를 각각 비교할 가치가 있다. 그러나 가로 방향을 모든 공장 노드에 강제하거나 색 단서를 늘리는 것은 본 연구로 입증되지 않는다. https://doi.org/10.3390/s25247589

## 6. 항공·우주·의료: 중요한 것은 동시 접근, 혼동 방지, 실제 환경

### 6.1 항공관제 팔레트의 최신 검증

David L. Post, Nicole S. Racine (2026; 2025-07-28 온라인), Testing a Standard Palette for Color Coding Displays, Color Research & Application 51(1), e70011. https://doi.org/10.1002/col.70011

[관측] FAA-HF-STD-010A 팔레트의 밝은 관제탑 환경 적합성을 연구했다. 연구자는 충분한 화면 휘도 증가가 가능한 경우 일반 색각 및 여러 CVD 사용자에서 색 인식이 매우 양호하며 문자도 읽을 수 있었다고 보고했다. 연구의 선행 기술보고서는 DOT/FAA/TC-23/56(2024)이라고 명시된다. 원자료는 교신저자에게 합리적 요청 시 제공된다고 되어 있으므로 공개 즉시 다운로드 원자료는 not found. 정확한 환경별 cd/m² 수치, 표본별 오류 분포는 접근한 초록만으로 확인되지 않았다(not found). https://doi.org/10.1002/col.70011

[전이] 낮/밤 테마, 모니터/TV, 창 크기, 화면 밝기에서 실제 렌더 프레임을 확인한다. 물리 휘도(cd/m²)와 WCAG의 상대휘도(무차원)는 다른 측정이다. FAA에서 양호한 팔레트라고 해서 모든 CVD 또는 게임 HDR·조명 환경에 적합하다고 주장하지 않는다.

### 6.2 NASA 2026년 표준

[규범: 우주비행] NASA-STD-3001 Vol. 2 Rev. F, 문서 날짜 2026-07-14, 공식 공개 표준 https://standards.nasa.gov/standard/NASA/NASA-STD-3001_VOL_2 . 10장 Crew Interfaces에서 V2 10037은 중요 과제 정보를 시야 범위 내에 함께 제시하는 요구이고 V2 10045는 중요 정보·과제에서 색 이외 단서를 요구한다. https://www.nasa.gov/reference/10-0-crew-interfaces-vol-2/

공개 Appendix F Display Standard는 문자/배경 대비를 6:1 이상, 10:1 선호로 제시한다. 이는 해당 우주비행 표시 기준이며 WCAG 4.5:1 또는 Xbox 게임 가이드와 동일한 법적 적용이나 시각 성능 보장을 뜻하지 않는다. https://www.nasa.gov/reference/appendix-f-vol-2/

[제안] 우리 게임에서도 긴급 상태를 선택하면 같은 시야 영역에 (1) 대상의 정확한 ID와 현재 상태, (2) 판단에 필요한 품목·량·시한, (3) 실행 가능한 조치, (4) 조치 후 실제 상태를 배치한다. 모든 정상 설비에 상세창을 펼치라는 의미는 아니다. 게임 플레이용 UI와 실제 운용 도구 모드에서 정보 노출 규칙을 구분하되 핵심 의미가 어느 모드에서도 색에만 묶이지 않게 한다.

### 6.3 의료 경보의 다중 감각 — 2022

Judy Reed Edworthy, Cassie J. Parker, Emily V. Martin (2022), Discriminating between simultaneous audible alarms is easier with auditory icons, Applied Ergonomics 99, 103609. https://doi.org/10.1016/j.apergo.2021.103609 ; https://pubmed.ncbi.nlm.nih.gov/34700191/

[관측] 66명에게 네 종류의 임상 경보 의미와 우선순위를 식별시키고, 단독 및 거의 동시에 울리는 조건에서 IEC 60601-1-8의 기존 음조 멜로디와 2020년 개정판에서 권고된 청각 아이콘 유형을 비교했다. 청각 아이콘이 한 측정 항목을 제외한 나머지 전반·부분 정확도에서 우수했다고 보고되었다. 실제 공장/게임의 효과 및 적정 소리 종류 수는 not found.

[전이] 소리를 추가한다면 위급 수준만이 아니라 의미 있는 범주를 전달하는 짧은 소리 후보를 만들 수 있다. 여러 경보가 동시에 발생하는 경우도 평가한다. 무음, 청각 장애, 소음, NPC 대화 중에도 시각 단서로 동일 행동이 가능해야 한다. 의료 경보 음색을 그대로 복제할 이유는 없으며 청각 실험을 시각적 도형 성능의 증거로 사용하지 않는다. https://doi.org/10.1016/j.apergo.2021.103609 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

[관행] FDA의 인간공학 안내는 사용 오류에 의한 위험을 줄이고 실제 사용자·환경을 반영한 설계 확인을 강조한다. FDA 공식 인간공학 개요: https://www.fda.gov/medical-devices/device-advice-comprehensive-regulatory-assistance/human-factors-and-medical-devices ; 가이드 문서 페이지: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices . 게임에서 이를 비유하면 중요한 조작은 일반 만족도나 클릭 수와 별도의 위험 검증 대상이다. 의료기기의 승인 기준이나 실제 환자 위해 위험 수치를 게임에 적용하지 않는다.

## 7. 규범 최소선과 움직이는 맵의 추가 검증

시드 출처는 W3C와 Section 508 페이지를 직접 열어 확인했다. Microsoft 원래 주소 https://learn.microsoft.com/gaming/accessibility/guidelines 는 조회 실패로 공식 Xbox 주소 https://learn.microsoft.com/en-us/xbox/accessibility/guidelines 로 대체 확인했다. XAG V3.2는 2023-06-08판으로 소개되며 법적 적합성 인증용이 아닌 게임 접근성 모범 사례이다.

| 항목 | 공개 기준 | 이동 맵에서의 추가 조건 |
|---|---|---|
| WCAG 2.2 SC 1.4.1 (A) | 색 단독으로 의미 전달하지 않음; 명도 차이가 3:1 이상이면 추가 시각 구별로 인정될 수 있으나 특정 색의 정체를 알아야 할 때는 별도 표시 필요 | 모든 시점에서 위험 상태의 형태·문자 또는 동등한 비색상 표현을 유지 |
| WCAG SC 1.4.3 (AA) | 일반 문자 4.5:1, 큰 문자 3:1(예외 조건 별도) | 실제 줌에서 읽는 문자의 최종 합성 배경 |
| WCAG SC 1.4.11 (AA) | 의미 있는 비문자 UI와 그래픽에 인접색 3:1(규정 예외 있음) | 아이콘 외곽·내부 의미 획 및 겹침 상태 확인 |
| XAG 102 | 중요한 일반 크기 요소 4.5:1, 큰 요소 3:1, 고대비 모드 7:1 이상 권고 | 동적 배경, 지도 전체 및 실제 조작 화면에서 적용 |
| XAG 103 | 필수 정보의 복수 감각·비색상 단서 | 소리나 햅틱을 꺼도 중요한 정보 유지 |
| Section 508 | 색 지각을 요구하지 않는 시각 모드와 적용 범위에 해당하는 WCAG 요구 | 정부 ICT 적용 조건과 우리 게임의 자발적 기준 구분 |

출처: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html ; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://www.section508.gov/create/making-color-usage-accessible/ . Section508.gov는 현행 Section 508의 WCAG 2.0 AA 인용 범위와 후속 1.4.11 모범 사례를 구분한다. 전체 WCAG 적합성 및 제품 인증을 이 항목들만으로 선언하지 않는다.

### 7.1 상대휘도와 대비비

표준 sRGB 입력 채널 c_8∈[0,255]를 c=c_8/255로 정규화한다.

$$g(c)=\begin{cases}c/12.92 & c\le 0.04045\\((c+0.055)/1.055)^{2.4} & c>0.04045\end{cases}$$

$$Y=0.2126g(R)+0.7152g(G)+0.0722g(B)$$

$$CR=\frac{\max(Y_f,Y_b)+0.05}{\min(Y_f,Y_b)+0.05}$$

R,G,B는 정규화한 sRGB 채널, Y_f,Y_b는 전경·배경의 상대휘도, CR은 무차원 대비비. 모두 물리 휘도 단위 cd/m²가 아니다. 기준은 sRGB로 정의된다. 공식 수식: https://www.w3.org/TR/WCAG22/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio

[제안] 이전 보고서의 대비 검사에서 한 단계 더 나아가 다음의 장면 단위 최악값과 노출 실패율을 남긴다.

$$CR^{min}_e=\min_{(f,b)\in \mathcal V_e} CR_{e,f,b}$$

e는 중요 요소 ID, f는 미리 정한 실제 장면의 렌더 프레임, b는 해당 의미 획의 인접 배경 샘플, V_e는 가시성이 검사된 프레임-배경 쌍의 집합. 단순 안티앨리어싱 경계 픽셀 하나를 의미 획의 전경으로 해석하지 않고 의도한 전경과 실제 합성 배경을 검사한다. HDR은 사전에 정한 톤 매핑·출력 sRGB 시험과 별도 실제 디스플레이 확인으로 분리한다.

$$r^{bad}_e=\frac{\sum_{f\in F_e} \Delta t_f\,1[\text{가림 또는 의미 소실 또는 대비 미달}]}{\sum_{f\in F_e}\Delta t_f}$$

F_e는 중요 요소가 사용자에게 제시되어야 하는 프레임의 집합, Δt_f는 각 프레임의 실제 노출시간(초), r은 무차원 시간 비율. 화면 바깥의 중요 경보는 대체 경보 목록/고정 표식이 제공되는지 따로 검사하며 시야 밖이라는 이유로 분모에서 지우지 않는다. 집합이 비어 있으면 미검증으로 기록한다. 위 식은 게임용 추가 측정안이며 규격에 명시된 시간 허용률이 아니다. 근거: 동적 배경에 대한 XAG https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; 중요 정보의 동시 표시 https://www.nasa.gov/reference/10-0-crew-interfaces-vol-2/

### 7.2 상태 색의 최적화: 보조 채널용 목적함수

[제안/지도학+운영연구] 색각 모사 유형·강도 및 화면 조건으로 이루어진 사전 정의한 집합 G, 위험 혼동 쌍 집합 K를 둔다. x_i는 상태 i의 후보 sRGB 색, x_i^0는 기존 색, S_g는 색각 모사, D는 정해 둔 지각 거리(예: 문서화된 CIEDE2000 구현)라 한다. D의 값은 사용한 색차 정의에 따른 지각 거리 수치이지 오류 확률이 아니다.

$$\max_x\ \min_{g\in G,(i,j)\in K} D(S_g(x_i),S_g(x_j))-\lambda\sum_i w_iD(x_i,x_i^0)$$

제약:
- 모든 중요 표식의 배경 대비는 해당 검수 기준 이상.
- 의미 전달은 색을 제거해도 성립.
- 중요 경보의 기존 의미 및 위치 일관성은 유지.
- 디스플레이 색역 내 후보만 허용.

λ≥0과 w_i≥0은 거리 점수 간의 절충·중요도를 정하는 설계 가중치(무차원)이다. 기존 사용자에게 색 체계의 변화 비용이 있다면 그 가중치를 높일 수 있으나 실제 사용 결과로 검증해야 한다. 이 식은 Chen 등의 유사성·판별력 아이디어와 항공 팔레트 평가를 참고한 **우리의 목적함수 예시**이지 논문 원식을 옮긴 것이 아니다. 출처: https://doi.org/10.1080/15230406.2024.2433462 ; https://doi.org/10.1002/col.70011 ; https://glasbey.readthedocs.io/en/latest/color_vision_deficiency.html

D가 크다는 것은 색상 표식 선택에 도움을 줄 수 있으나 사용자에게 그것이 재고 부족인지 고장인지 알려 주지는 않는다. 게임 내 아이콘과 텍스트의 최적 조합, 최적 λ, 위험 색차 하한은 not found.

## 8. 공학 계측값과 플레이어 선택값을 분리한다

[제안] 상태 표시를 바꾸는 변경과 물리 엔진의 상태 정의를 바꾸는 변경은 같은 실험 팔에서 처리하지 않는다. 단위와 출처를 반드시 데이터로 남긴다. 이 전이의 근거는 공정 관제의 개입-성과 분리, NASA의 중요 과제 정보, 지도학의 부호 최적화이다. https://doi.org/10.1016/j.apergo.2021.103670 ; https://www.nasa.gov/reference/10-0-crew-interfaces-vol-2/ ; https://doi.org/10.1080/15230406.2024.2433462

| 변수 | 구분 | 값의 출처 및 검증 |
|---|---|---|
| 설비 운전 상태, 고장 발생, 품목별 수량·단위 | 도메인 모델 | 시뮬레이터 원장과 물리/운영 보정 근거 |
| 배치 필요량 B, 가용 재고 Q, 부족량 max(0,B-Q) | 도메인 / 유도 | 동일 품목 동일 단위(ea, kg 등), 시뮬레이션 정답 |
| 계약·작업 마감과 남은 시간 | 도메인 또는 게임 규칙 | 실제 계약이면 원자료; 가상 계약이면 게임 설정 |
| 긴급 경보의 정의 및 시한 | 혼합 | 실제 운전 위험 기준과 게임상의 실패 조건 분리 |
| 경보 글리프·위치·글자·패턴·팔레트 | 플레이/UI | 정확도, 혼동, 시한 내 조치 |
| 지도상 자세한 정보의 노출 범위 | 플레이/UI | 정보의 동등성과 전략·발견 요소 유지 여부 |
| 최대 동시 경보, 튜토리얼, 시간 일시정지 | 플레이/과제 | 사용자 수행·난이도·게임성 비교 |
| 치명 오류 허용 위험과 신뢰수준 | 판정 정책 | 책임자가 시험 전에 고정; 외부 인증 수치 아님 |

예를 들어 공장에 작업 수요가 있으며 필수 재료가 부족한 상태와 단순 유휴는 물리적으로 구분하고, 두 부호의 색이 같아져도 행동 차이를 이해하게 한다. 재고가 부족하다는 사실을 숨겨 난이도를 높이는 경우와 부품의 실제 원인을 조사하는 퍼즐은 별개다. 접근성 팔에만 실제 내부 정답을 더 제공하면 인식 개선의 인과효과를 측정할 수 없다. 현재 실제 도메인 임계치와 게임 설정값: not found.

## 9. 통계·ML·경제학: 판정 규칙의 변경

### 9.1 평균 정확도 외의 위험 방향 혼동행렬

이전 보고서의 혼동행렬을 종류뿐 아니라 정확한 대상·조치까지 확장한다. 정의 자체는 프로젝트 측정안이며 과제 분리의 실증 근거는 https://doi.org/10.1111/cgf.70458 ; https://doi.org/10.1016/j.dib.2024.110170 이다.

$$C_{ij}^{(a,g,z)}=\sum_{k=1}^{N_{agz}}1[y_k=i,\hat y_k=j]$$

a는 UI 팔, g는 참가자 집단, z는 장면 조건, N은 해당 팔·집단·조건의 예정된 평가 시행 수(건), i는 실제 상태, j는 응답 상태(무응답/시간초과를 포함). y_k는 엔진 또는 사전에 기록된 표시 정답이고 응답으로부터 역산하지 않는다. 정답이 플레이어에게 알려질 수 없는 내부 원인일 때에는 표시 상태를 정답으로 삼는 과제와 원인 진단 과제를 구분한다.

$$P_{ij}=\frac{C_{ij}}{\sum_j C_{ij}},\qquad Acc=\frac{\sum_i C_{ii}}{\sum_{i,j}C_{ij}}$$

행의 분모는 실제 상태 i를 갖는 모든 예정 시험(무응답 포함), 행 분모 0은 not found/NA. 전체 정확도는 시행 가중값이며 참가자 평균 정확도도 별도로 보고한다.

$$E_{crit}=\frac{\sum_{k\in K_{crit}}1[\hat y_k\ne y_k\text{ 중 사전 정의된 위험 혼동}]}{|K_{crit}|}$$

K_crit은 특정 위험 판단이 발생하는 모든 평가 기회의 집합. 분모는 치명 혼동이 가능한 기회 수이지 모든 클릭 수가 아니다. 반드시 방향을 구별한다(고장→정상과 정상→고장은 둘 다 오류이나 결과가 다름). 혼동쌍별 빈도, 다른 설비 ID 선택, 잘못된 조치, 시간초과를 개별 열로 보존한다.

| 실제 상태 | 위험한 응답 예 | 결과 기록 |
|---|---|---|
| 긴급 고장 | 정상 / 정보 / 확인 완료로 잘못 해석 | 미탐지 또는 의미 오류 |
| 자재 대기 | 고장이라고 판단하여 정비 | 대상 상태-조치 연결 오류 |
| 출구 막힘 | 추가 원자재 투입 | 조치 선택 오류 |
| 설비 A의 경보 | 인접 설비 B를 조치 | 대상 귀속 오류 |
| 확인된 활성 경보 | 해제 완료라고 응답 | 확인-해제 혼동 |
| 아직 발생하지 않은 경보 | 긴급으로 선택 | 오경보 응답 |

### 9.2 시한 내의 완전한 대응과 시간 분해

$$J_k=1[\hat e_k=e_k,\ \hat s_k=s_k,\ \hat h_k=h_k,\ \hat a_k\in A_k^*,\ T_k\le D_k]$$

e는 대상 ID, s는 상태, h는 요구되는 심각도/확인 상태, a는 선택 조치, A*는 사전에 정의한 허용 조치 집합, D_k는 과제의 실시간 대응 기한(초), T_k는 화면 첫 표시부터 조치 완료까지 실제 시간(초). 특정 항목이 해당 과제에 필요 없으면 미리 그 판정 항목을 제외한다. J_k는 과제 성공의 0/1 변수이며, T_k의 시뮬레이션 틱과 실제 초를 혼용하지 않는다.

$$R_{joint}=\frac{\sum_{k=1}^{N}J_k}{N}$$

N은 시작한 모든 유효 과제 수. 시간초과와 잘못된 대상은 실패로 남긴다. 아래의 분해 지표는 무엇이 개선되었는지 설명한다.

$$T_{find}=t_{detect}-t_{visible},\quad T_{interpret}=t_{identify}-t_{detect},\quad T_{act}=t_{end}-t_{identify}$$

각 t는 단조 증가 실시간 초; 발견/식별/조치 시간은 모두 초. 응답 없는 시험에서는 해당 구간을 관측 불가 또는 기한에서 우측 검열된 시간으로 명시하고, 성공한 사람만의 응답시간 평균과 전체 기한 내 성공률을 혼용하지 않는다. 실제 첫 표시 프레임이 아니라 내부 이벤트 생성 시각을 사용하면 렌더 지연과 인지 지연이 섞일 수 있으므로 별도 기록한다.

근거 및 한계: 전력망 연구에서 위치와 종류의 결과가 달랐음 https://doi.org/10.1111/cgf.70458 ; 공정 연구의 복구 과제 https://doi.org/10.1016/j.dib.2024.110170 ; 브라우저·환경에 따른 실제 시간 계측 차이는 Bridges 등(2020), PeerJ, The timing mega-study, https://pubmed.ncbi.nlm.nih.gov/33005482/ ; https://osf.io/3kx7g/ (2021년 이전의 계측 참고자료). 이 시간 연구는 TAKT 렌더러의 계측 오차를 측정한 것이 아니다.

### 9.3 운영연구·경제학적 목적: 평균 비용과 금지 오류의 구별

[제안] 동일한 시뮬레이션 초기 조건에서 UI 설계 a에 따른 추가 손실을 정리한다.

$$L_a=\sum_{i,j} w_{ij}\pi_i P^{(a)}_{ij}+w_T\,E[\min(T,D)]+w_B\,E[B_{end}]$$

π_i는 운영 상황에서 실제 상태 i가 발생하는 비율(합 1), P는 행별 혼동 확률, w_ij는 i→j 혼동의 비용(게임 비용 단위/사건), w_T는 단위 실시간 초의 설계 비용, w_B는 미처리 경보 건당 비용, T,D는 초, B_end는 미처리 건수. 이 식은 비용-민감 평가의 설계 예시이다. 각 항이 같은 평가 단위를 갖도록 가중치의 단위를 기록한다. 이미 장부에 반영된 정지 손실을 가중 혼동 비용으로 중복 가산하지 않는다. 실게임에서는 사건의 실제 빈도를 별도로 추정하고 균등하게 배치한 실험의 π_i와 혼동하지 않는다.

권장 최적화는 평균 비용만 최소화하는 것이 아니라, 먼저 핵심 오류 제약을 만족하는 후보 집합을 만든 뒤 그 안에서 비용·부담·선호를 비교하는 사전식 선택이다.

$$\mathcal A_{safe}=\{a:E_{crit}(a)\text{의 상한}\le\epsilon,\ R_{joint}(a)\text{의 하한}\ge r_{\min},\ \text{규범·의미 게이트 통과}\}$$

$$a^*=\arg\min_{a\in\mathcal A_{safe}} L_a$$

ε와 r_min은 사전 합의한 비율, 외부 산업 안전 기준이 아니다. 집합이 비면 미채택, 임의의 비용 절감으로 위험 혼동을 상쇄하지 않는다. 실게임 가중치·정확한 운영 빈도·비용 단위: not found. 근거는 공정 인간-루프 연구에서 작업부하와 물질 손실을 별개 평가한 방식 및 통계 위험 제어 연구의 전이이다. https://doi.org/10.1016/j.apergo.2021.103670 ; https://doi.org/10.1214/24-aoas1998

### 9.4 Learn then Test — 최적화 표본으로 승인을 하지 않는다

Anastasios N. Angelopoulos, Stephen Bates, Emmanuel J. Candès, Michael I. Jordan, Lihua Lei (2025), Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control, Annals of Applied Statistics 19(2), 1641–1662. https://doi.org/10.1214/24-aoas1998 ; https://gsbpreserve.stanford.edu/view/32366/learn-then-test-calibrating-predictive-algorithms-to-achieve-risk-control ; 재현 코드 https://github.com/aangelopoulos/ltt/tree/revision

[확립 — 해당 방법의 통계적 결과] 이 논문은 여러 모델 교정 후보의 위험 통제를 다중 가설검정 문제로 정의하고, 유한 표본에서 정해진 위험 목표를 만족하는 후보를 찾는 틀을 제시한다. 적용은 표본/위험/검정의 전제를 만족할 때에 한한다. 이 논문이 UI 후보를 검증했다는 의미는 아니다.

[프로젝트 전이] 아이콘, 텍스트 길이, 색, 밀도, 애니메이션 설정 수십 후보를 탐색한 참가자의 자료로 바로 최종 판정을 내리면 후보 선택과 검정이 섞인다. 따라서 아래의 단순한 검정안을 제안한다. 독립 참가자 u의 지정된 위험 과제 블록에서 위험 오류가 한 건이라도 발생하면 Z_u=1, 아니면 0으로 한다. 후보 a, 집단 g의 블록 위험은

$$R_{ag}=\Pr(Z_u=1\mid a,g),\quad X_{ag}=\sum_{u=1}^{n_g}Z_u.$$

검정하고 싶은 귀무가설은 H_0:R_ag≥ε_g (위험이 허용값 이상)이고 대립가설은 R_ag<ε_g이다. 독립이며 동일한 블록 위험을 가진 Bernoulli 참가자 표본이라는 조건에서 보수적 단측 정확 검정은

$$p_{ag}=\sum_{k=0}^{X_{ag}}{n_g\choose k}\epsilon_g^k(1-\epsilon_g)^{n_g-k}$$

이다. p_ag가 작으면 해당 위험이 낮다는 증거가 된다. 후보/집단 조합 M개를 동시에 선언하는 간단하고 보수적인 방식으로 각 검정을 α/M 이하에서 통과시키는 Bonferroni 방식을 예시로 둔다. α는 전체 오류 수준, ε_g는 허용 블록 위험, n_g는 독립 참가자 수. 예시는 위 연구의 위험-검정 구조를 빌린 것이며 원 논문의 알고리즘을 그대로 구현한 것은 아니다.

오류 0건이어도 상한은 1-(α/M)^(1/n_g)이다. 독립 참가자 블록에서의 상한이며 클릭당 확률이 아니다. 예시로 M=6, α=0.05, ε=0.05이면 오류가 하나도 없을 때 n≥94(로그 부등식 계산, 설계 예시일 뿐 외부 요구가 아님)가 필요하다. 하나의 미리 고정된 후보와 집단만 평가하는 경우 n≥59라는 기존 보고서 예시와 구분된다. 설계 초기에는 참가자 모집 현실을 고려해 후보를 줄이고 최종 시험을 별도로 수행하는 것이 합리적이다.

특정 경보의 위험 오류가 한 번이라도 남으면 본 제품의 사전 합의된 거부 규칙에 따라 수정 후 다시 독립 확인한다. 같은 참가자의 시행을 독립 n으로 부풀리지 않는다. 참가자가 여러 후보를 경험하는 경우 후보 간 의존성이 존재할 수 있으나 Bonferroni 자체는 검정 간 독립을 요구하지 않는다; 각 후보 내 참가자 표본의 독립성과 유효한 검정은 여전히 요구한다. 학습·탈락·모집 편향과 지도 배포 분포의 이동은 이 수식으로 해결되지 않는다. 사전에 정하지 않은 집단/지도에서의 보장은 not found.

## 10. 실제 사용자 실험 — 기존 A/B 계획에 더할 변경점

기존 X059에서 A 색 전용 대 B 중복 부호 및 모사 검사를 제안했다. 이번에는 공정 관제와 전력망 증거에 따라 단서의 효과를 분해하고 마지막 위험 판정을 강화한다. 실제 참가자 결과가 아니라 프로토콜 제안이다. 출처: https://doi.org/10.1111/cgf.70458 ; https://doi.org/10.1016/j.dib.2024.110170 ; https://doi.org/10.1080/15230406.2024.2433462 ; https://doi.org/10.1214/24-aoas1998

### 10.1 탐색 시험과 확인 시험을 분리

| 팔 | 표시 | 연구 질문 |
|---|---|---|
| A | 현재 색 전용 가상 대조(격리된 시험에 한정) | 기준 오류와 시간 |
| B | A와 동일한 색+고정 형태/아이콘+짧은 상태 문자, 대상 ID | 비색상 중복 자체의 효과 |
| C | B의 상태별 색 차이를 제거한 명도/형태/문자 조건 | 색이 없을 때 의미와 조치 보존 |
| D | B와 같은 의미·부호, 일반 배경의 색 절제와 보조 팔레트 최적화 | 주의 경쟁 감소 및 추가 효과 |

A와 B의 엔진 상태, 사건 일정, 정보의 의미, 가능한 조치와 글자의 언어를 동일하게 한다. 공통된 대비/크기 목표를 가능한 범위에서 맞추고 차이를 기록한다. D는 배경과 팔레트 변경이 함께 들어가므로 각 효과를 식별하려면 탐색에서 추가 요인을 교차하거나 별도 팔로 나눈다. C는 실제 색각 이상자를 대체하는 모사 팔이 아니라 정보의 비색상 독립성을 확인하는 자극이다. A는 연구에 한정하며 제품 기본 제공 방식으로 합격시킬 목적이 아니다.

### 10.2 무작위화와 환경

- 실제 색 구별에 어려움이 있는 참가자를 우선 모집하고 색각 특성에 따른 하위 집단, 저시력 동반 여부, 신규/기존 게임 사용자, 사용 환경을 사전에 층화한다. 의학적 진단을 요구하는 범위와 자가 보고 집단은 분리하고 동의를 얻는다.
- 동일 참가자 내 무작위 교차, 순서 균형화, 시나리오 위치의 무작위화, 재현 가능한 시드를 사용한다. 같은 장면을 그대로 반복하여 정답을 기억하지 않도록 난이도를 맞춘 대체 장면을 준비한다.
- 정적 판(기초 식별), 실제 이동판(발견과 대상 선택), 지도 편집/줌 전환, 경보 집중 장면, 계약/NPC를 동시에 보는 이중과제 장면을 나눈다.
- 충분한 연습 후 본시험을 수행하며, 모드 변경 직후 및 숙련 후를 분리한다. 전문가의 친숙성 효과를 실제 게임의 신규·기존 플레이어 차이로 직접 환산하지 않는다.
- 실제 확인 시험에서는 탐색 참가자와 독립된 사람 및 봉인된 장면을 사용한다. 필요 시 사용자별 블록 위험과 시나리오별 결과를 모두 보고한다. 게임의 현재 효과크기와 표본 산정에 필요한 분산은 not found.

근거: 전력망의 위치·종류·순서 균형과 전문가 경험 https://doi.org/10.1111/cgf.70458 ; 실제 CVD 지도 식별 https://doi.org/10.1080/15230406.2024.2433462 ; 데이터 선정과 별도 위험검정 https://doi.org/10.1214/24-aoas1998

### 10.3 과제와 판정 단위

| 과제 | 정답 | 우선 지표 |
|---|---|---|
| 처음 보는 경보 발견 | 경보 이벤트 ID | 발견율 및 미응답, 실제 초 |
| 상태와 우선순위 식별 | 엔진 상태·표시 상태의 정해진 항목 | 행별 혼동행렬 |
| 경보 설비 지정 | 고유 설비 ID | 이웃 설비 오선택율 |
| 재고 부족 판단 | 부족 품목과 수량, 작업 수요 여부 | 품목 및 상태 조합 정확도 |
| 여러 경보 우선 처리 | 허용 우선순위/조치 집합 | 기한 내 완전한 대응률 |
| 지도 편집 도중 조치 | 편집 전후 동일 ID 및 해당 조치 | 경보 소실·대상 연결 오류 |
| 계약·NPC 이중과제 | 올바른 대응 및 게임 목표 | 위험 오류와 전략 성과 별도 |
| 확인 후 상태 점검 | 확인됨/활성/해제의 구분 | 위험 방향 혼동 |

작업부하 보조 지표로 NASA-TLX를 추가한다. NASA 공식 설명은 정신적·신체적·시간적 요구, 수행, 노력, 좌절의 여섯 하위 척도와 가중 평균을 명시한다. https://www.nasa.gov/human-systems-integration-division/nasa-task-load-index-tlx/ . 예를 들어 정해진 동일 척도 점수 s_l과 비음수 가중치 w_l에 대해 TLX=Σ_l w_l s_l/Σ_l w_l로 계산하고, 원판 가중 방식과 단순 평균을 혼용하지 않는다. 점수 단위는 해당 척도의 점수이며 오류 발생 확률이 아니다. 한국어 문항 및 가중 방식은 시험 전에 고정한다. 이 값을 핵심 혼동률의 대체 지표로 사용하지 않는다.

### 10.4 속도와 오류의 상충을 처리하는 판정

[제안] A/B의 차이는 참가자 내 대응 차이, CVD 집단 및 장면 조건별로 나타낸다. 속도만 개선되면 합격이 아니다. 과제 난이도, 장면 복잡도, 팔 순서, 참가자별 반복을 고려한 분석을 사전 지정하고, 평균·중앙값·상위 지연 분위수의 분모 및 실패를 명시한다. 구체적 수치 기준은 not found.

| 최종 판정 | 조건 |
|---|---|
| 거부 | 중요 정보의 색 의존, 위험 방향 혼동/잘못된 대상 조치가 한 건이라도 확인, 중요한 의미가 움직임/편집/축소에서 사라짐 |
| 미검증 | 위험 상한 또는 시한 내 완료율 하한의 증거 부족, 필수 CVD 집단/장면 미포함, 표본 누락으로 효과 판단 불가 |
| 후보 채택 | 필수 규범 및 상태 의미 검사 통과, 독립 확인 시험의 치명 오류 0건 및 사전 허용 위험 상한 충족, 기한 내 완전 대응률 목표/기준 팔 대비 조건 충족 |
| 장기 검증 | 신규와 숙련 사용자, 실제 장기 미션, 비용·만족·게임성의 회귀 검사 |

구체적인 ε, 완료율 하한, 최소 의미 있는 개선폭, 기한 D는 제품 책임자가 합의해야 하는 평가값이다. 문헌의 항공/의료 합격 기준을 그대로 가져오지 않았다. 이 판정 방법은 프로젝트 제안이며 실측을 보고한 것이 아니다. https://doi.org/10.1214/24-aoas1998 ; https://doi.org/10.1111/cgf.70458 ; https://www.w3.org/WAI/WCAG22/Understanding/use-of-color

## 11. 추가 공개 도구 및 시험 자산

기존 보고서에 포함된 Color Oracle, Edge/Chrome, WCAG ACT 시험은 보존하되 여기에서는 추가 자산을 우선한다.

| 자산 | 무엇을 활용할 수 있는가 | 제한·확인 수준 | URL |
|---|---|---|---|
| Glasbey 팔레트 생성 문서 | 색각 유형/강도를 지정하는 색 후보 생성·기존 팔레트 확장 | 도구 문서 자체가 완전한 CVD 판별 보장을 부정함; 실제 제품에서 미실행 | https://glasbey.readthedocs.io/en/latest/color_vision_deficiency.html |
| DaltonLens CVD simulator | 브라우저 기반 모사, 종류/강도 비교 | 지각·행동을 대신하지 못함 | https://daltonlens.org/colorblindness-simulator |
| libDaltonLens | C 소스·헤더, CVD 모사 알고리즘, SVG 포트 | README에서 퍼블릭 도메인 구현 및 시험을 설명; 빌드·정확도 독립 확인하지 않음 | https://github.com/DaltonLens/libDaltonLens |
| 흑백 텍스처 연구 자산 | 텍스처 설계 도구, 디자인 및 시험 스크립트 | 정적 표현 연구; 동적 게임 자료 아님 | https://github.com/tingying-he/design-characterization-for-black-and-white-textures-in-visualization ; https://osf.io/n5zut/ |
| 공정 관제 인간-루프 자료 | 참가자별 시나리오·상황 인식·행동 계측의 참조 | 데이터 저장소 및 파일 목록 확인, 내부 변수 재분석하지 않음 | https://zenodo.org/records/10695810 ; https://zenodo.org/records/13984198 |
| 지도 색 최적화 공개 DOI | 실험 지도와 응답 자료의 재현 가능성 조사 | 논문 데이터 주소 확인, 링크 열기 실패; 내용 not found | https://doi.org/10.6084/m9.figshare.25951633 |
| 전력망 연구 | 논문의 실험 자극·글리프 및 평가 절차 | 보충자료의 존재는 원문 발췌에서 확인, 파일별 실제 접근 및 원시 응답 not found | https://doi.org/10.1111/cgf.70458 ; https://kclpure.kcl.ac.uk/portal/en/publications/visualization-guidelines-for-the-control-room-an-evaluation-of-vi/ |
| NASA-TLX | 작업부하 측정 도구와 설명서 | 주관 지표, 핵심 혼동과 분리 | https://www.nasa.gov/human-systems-integration-division/nasa-task-load-index-tlx/ |
| Learn then Test | 후보 선택 및 위험 제어의 재현 연구 코드 | UI 검정용 그대로 사용 불가, 독립 표본 및 위험 정의 필요 | https://github.com/aangelopoulos/ltt/tree/revision |
| WCAG/XAG/Section 508 | 공개 규정 및 가이드 예제 | 실제 최종 프레임과 사용자 과제 필요 | https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/guidelines ; https://www.section508.gov/create/making-color-usage-accessible/ |

[제안] 우리 시험 자산에 추가할 파일 형식(이번 커밋에서는 실제 파일 생성·코드 변경 없음):

- 장면·이벤트 기록: scene_id, seed, layout_version, alarm_id, entity_id, visible_time_ms, sim_tick, z, background_id.
- 부호 기록: encoding_id, icon_id, label_text, alarm_priority, palette_id, contrast_min, occluded, alternative_visible.
- 행동 기록: participant_id(가명), group, familiarity, trial_id, arm, order, detect_time_ms, identify_time_ms, predicted_entity_id, predicted_state, predicted_priority, action_target_id, action_code, completion_time_ms, timeout, critical_error.
- 판정 기록: endpoint_id, numerator, denominator, scenario_group, prespecified_threshold, confidence_bound, design_version, verdict.

개인 직접 식별정보는 불필요하다. 로그의 정답은 이벤트 ID 및 엔진 정답과 독립적으로 생성된 표시 상태에서 가져온다. 실험용 색 전용 팔과 모사 자료는 제품에 배포되는 UI와 분리한다.

## 12. 확립·관행·논쟁 또는 미확립의 최종 정리

| 명제 | 상태 | 근거 |
|---|---|---|
| 특정 색을 식별하지 않아도 핵심 의미에 접근 가능해야 한다 | 확립된 웹 기준 및 게임 지침 | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| 글리프를 개선하면 모든 종류의 정확도가 동시에 향상된다 | 성립하지 않음; 전력망의 위치/종류 상충 관측 | https://doi.org/10.1111/cgf.70458 |
| 동일 의미의 중복 단서와 서로 다른 의미의 속성 조합은 구분해야 한다 | 실험 근거 있음; 게임 밀도에서의 수치 미확립 | https://doi.org/10.1016/j.visinf.2022.03.001 |
| 최적화된 색은 불필요하고 흑백만 쓰면 항상 더 좋다 | 조건부; 지도 최적화 및 텍스처 실험은 여러 방식이 유용함을 보여줌 | https://doi.org/10.1080/15230406.2024.2433462 ; https://doi.org/10.1109/TVCG.2023.3326941 |
| 경보 인지 성공만으로 복구 완료를 판정할 수 있다 | 부적합한 평가 정의; 공정 관제는 개입 및 실제 결과 별도 | https://doi.org/10.1016/j.dib.2024.110170 ; https://doi.org/10.1016/j.apergo.2021.103670 |
| 기존 사용자에게 익숙한 부호를 바꿔도 문제없다 | 조건부; 관제 경험이 속도 효과에 영향을 줌 | https://doi.org/10.1111/cgf.70458 |
| 모사·색차·대비 검사가 실제 CVD 사용자 행동을 보증한다 | 미확립; 대체 불가 | https://glasbey.readthedocs.io/en/latest/color_vision_deficiency.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| 데이터에서 가장 좋아 보인 UI의 위험이 낮다는 검정을 같은 표본으로 반복하면 된다 | 통계적 위험 통제가 필요 | https://doi.org/10.1214/24-aoas1998 |

not found: TAKT 실제 CVD 무작위 시험, 정확한 효과크기/최적 픽셀 수/최대 경보 밀도, 모든 장면의 명도·가림, 게임별 경보 비용과 판정 임계값, 의료·항공의 수치적 결과를 우리 게임에 전이하는 검증 계수, 전력망의 CVD 전용 원시 자료. 일부 출판사 전문 직접 조회 실패, 데이터 파일 재분석 미실시, 지도학 데이터 링크 직접 열기 실패, 두 논문의 저자열 확인 제한을 명시한다. 2021~2026년에 대한 선택적 조사이며 모든 관련 출판물을 찾았다고 주장하지 않는다. 이 보고서가 제안한 최적화 식, 위험 기준, 후보 팔, 대기열 지표는 설계 선택이고 외부 실험의 직접 측정값이 아니다.

## 13. 이 관점이 우리 사례에 바꾸는 것 → 근거

| 적용 순서 | 변경 권고 | 근거 URL |
|---|---|---|
| P0 | 종류·심각도 정확도에 더해 설비 ID 귀속 정확도를 독립 게이트로 추가; 기존 지도 위치·명칭 유지 | https://doi.org/10.1111/cgf.70458 |
| P0 | 핵심 정보 동시 표시: 대상, 상태, 부족량/시한, 실행 가능한 조치; 색을 제거해도 의미 유지 | https://www.nasa.gov/reference/10-0-crew-interfaces-vol-2/ ; https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| P0 | 실제 프레임 대비·가림·노출시간을 검수하고 무음/모션 감소 조건에서도 대응 가능하게 함 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://doi.org/10.1002/col.70011 |
| P0 | 경보 발견→정확한 대상/의미→조치→실제 복구를 분리 계측; 알람 폭주 과제 추가 | https://doi.org/10.1016/j.dib.2024.110170 ; https://doi.org/10.1016/j.apergo.2021.103670 |
| P1 | 기존 팔레트와의 유사성 및 CVD 판별력을 함께 최적화하되 색 전용 팔의 승인 금지 | https://doi.org/10.1080/15230406.2024.2433462 ; https://glasbey.readthedocs.io/en/latest/color_vision_deficiency.html |
| P1 | 큰 구역/경로에 텍스처 후보, 작은 아이콘에는 단순 형태와 문자; 복합 해독 및 시각 혼잡 검증 | https://doi.org/10.1109/TVCG.2023.3326941 ; https://doi.org/10.1016/j.visinf.2022.03.001 |
| P1 | A/B에 C 무채색·D 주의 경쟁 감소를 탐색 팔로 추가, 실제 CVD·숙련도별 무작위 비교; 소리는 선택적 보조 | https://doi.org/10.1111/cgf.70458 ; https://doi.org/10.1080/15230406.2024.2433462 ; https://doi.org/10.1016/j.apergo.2021.103609 |
| P0 | 탐색과 독립 확인을 분리하고 위험 혼동 기각 및 집단별 상한을 적용; 평균 비용으로 치명 오류를 상쇄하지 않음 | https://doi.org/10.1214/24-aoas1998 ; https://www.fda.gov/medical-devices/device-advice-comprehensive-regulatory-assistance/human-factors-and-medical-devices |
| P2 | 공정 공개 원장·텍스처 자산·NASA-TLX로 시험 자산과 작업부하 지표 확장 | https://zenodo.org/records/10695810 ; https://github.com/tingying-he/design-characterization-for-black-and-white-textures-in-visualization ; https://www.nasa.gov/human-systems-integration-division/nasa-task-load-index-tlx/ |
