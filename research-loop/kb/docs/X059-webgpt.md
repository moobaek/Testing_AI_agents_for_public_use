---
id: X059-webgpt
question_id: X059
domain: game-design
source: webgpt
title: 색상에 의존하지 않는 상태판
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #36 — 상태판 색상만으로 설비 정상·주의·위험을 전달할 때 발생하는 접근성 문제를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X059 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X059 연구보고서 — 색으로 상태를 구분하기 어려운 플레이어를 위한 고밀도 공장·물류 맵의 상태 부호화

- 조사일: 2026-11-28
- 대상: TAKT 유형의 편집 가능한 공장·물류 지도, 설비·재고·경보·계약·진행도·NPC 표시
- 방법: 일반 채팅에서 공개 웹 검색, 표준 및 공식 지침 원문, 논문 저자 공개본과 출판사·공공기관의 연구 초록을 교차 확인. Deep Research 사용하지 않음.
- 결과의 성격: 설계 및 검증 계획. 실제 TAKT 플레이어 실험의 결과 보고서가 아님.

## 0. 요약과 판정

**채택 후보는 색 전용 표시가 아니라 상태의 의미를 독립적인 도형·아이콘·짧은 글자로 표현하고, 색을 보조 채널로 쓰는 기본 표시 방식이다.** 명도 대비는 별개의 필수 조건이다. 충분히 대비되는 적색과 녹색이라 해도 어느 쪽이 정상인지 색 이름을 알아야 한다면 문제는 해결되지 않는다. WCAG 2.2의 1.4.1과 Xbox XAG 103이 이를 지지한다. 출처: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

- 공장 운전 상태, 자재 수급 상태, 경보 심각도, 경보 확인 상태를 서로 독립된 축으로 저장하고 표현한다. 설비가 가동 중이면서 재고가 부족하고 고심각도 경보가 있을 수 있도록 한다.
- 정상 상태는 눈에 덜 띄게 하되 의미를 잃지 않게 하고, 조치가 필요한 상태는 고정된 형태의 부호와 명시적 문구로 구별한다. 경보는 필요한 조치와 그 시한을 알려야 한다는 산업 HMI 원칙에 근거한 적용안이다. https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm
- 작은 상태 표식 및 글자에는 Xbox의 중요한 일반 크기 요소 기준인 4.5:1을 프로젝트 기본 목표로 삼고, 고대비 모드는 7:1 이상을 목표로 삼는다. 큰 요소의 3:1과 WCAG 비문자 그래픽의 3:1은 각각 별도 적용 범위다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- 정지 이미지 및 모의 필터 검사는 초기 검수일 뿐이다. 실제 색각 이상(CVD) 참가자의 무작위화된 식별·탐색·조치 과제로 검증한다. 경보 누락, 잘못된 설비 조치 등 핵심 혼동이 잔존하면 평균 속도가 개선되어도 채택하지 않는다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://www.w3.org/WAI/test-evaluate/involving-users/ ; https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf

**현재 판정: 근거 있는 설계 후보 / 실제 제품 성능 미검증.** 고밀도 이동 공장 지도에서 색 전용과 아이콘·문자 중복 표현을 실제 CVD 사용자에게 무작위로 비교한 TAKT 전용 논문 또는 공개 데이터: not found. 따라서 정확도 개선 폭이나 최적 아이콘 크기를 실측값처럼 제시하지 않는다.

## 1. 범위·가정·근거 등급

### 1.1 가정

대상 게임은 시간에 따라 설비·물류 상태가 변하는 지도, 사용자가 배치와 경로를 바꾸는 지도 편집기, 계약·진행·NPC 이벤트를 가진다고 가정한다. 특정 현재 렌더러, 실제 상태 enum, 픽셀 크기, 대상 해상도 및 보유 플레이어 표본은 제공되지 않았다. 프로젝트의 배치 시작 가능 여부, 부족 부품, 작업지시 등의 내부 상태가 조회 가능하다는 가정으로 설계한다. 현재 구현이 이 구조를 이미 갖췄다고 주장하지 않는다.

색각 이상에는 적녹 구별이 어려운 유형뿐 아니라 청황 구별의 어려움, 색을 거의 또는 전혀 이용할 수 없는 경우가 포함된다. 색각 특성 및 심각도는 사람마다 다르므로 단일 적녹 필터로 모든 참가자를 대표시키지 않는다. 출처: Microsoft XAG 103 https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; Edge 개발자 문서 https://learn.microsoft.com/en-us/microsoft-edge/devtools/accessibility/emulate-vision-deficiencies

이번 범위는 색에 의존하지 않는 시각적 과제 수행이다. 전맹 사용자용 내레이션·스크린리더·완전한 비시각 조작은 별도의 접근성 범위이며 본 연구 통과만으로 전체 접근성을 주장하지 않는다. WCAG 1.4.1 해설도 색 지각 문제와 보조기술 접근을 구별한다. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color

### 1.2 근거 등급과 전이

| 등급 | 뜻 | 예 |
|---|---|---|
| 확립 — 규범 | 공개 규격의 명시적 요구 또는 수식. 대상 범위 안에서만 적용 | WCAG 1.4.1, 1.4.3, 1.4.11, 상대휘도 |
| 확립 — 관측 | 연구자가 정의한 특정 실험 조건에서 보고한 결과 | Olson·Brewer 지도 읽기, Gaska 등의 조종석 실험 |
| 권고 / 관행 | 공신력 있는 개발·산업 지침의 모범 사례. 보편적 성능 보장은 아님 | XAG 102/103, HSE 경보 설계 |
| 불확실 / 조건부 | 실험 효과의 전이, 상충하는 결과, 개인차 및 환경차 | 색을 추가했을 때 탐색이 항상 빨라지는지 |
| 프로젝트 제안 | 이번 연구에서 설계한 UI, 임계값, 판정 계약, 데이터 스키마 | 상태 문구, 시험 팔, 통과 조건 |

WCAG는 웹 콘텐츠 규격이고 XAG는 게임 제작을 위한 모범 사례다. 미국 Section 508 적용 여부와 일반 게임 제품의 법적 적합성은 이 보고서가 판정하지 않는다. 출처: https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/guidelines ; https://www.section508.gov/create/making-color-usage-accessible/

### 1.3 검색 범위 및 접근 제약

W3C WCAG 2.2 및 Understanding, Microsoft XAG/게임 접근성 메타데이터, Section508.gov, 산업 경보 HSE·IEC, 시각 탐색·지도·조종석·항공관제·게임 연구, CVD 모사 모델 및 사용성 계측 자료를 검색했다. 주 검색어는 color vision deficiency redundant coding visual search, color blind map reading accuracy, color vision cockpit display, game color blindness performance, WCAG non-text contrast, Xbox additional channels였다.

시드 URL 중 Microsoft의 지역 코드 없는 https://learn.microsoft.com/gaming/accessibility/guidelines 는 직접 열기 실패하여 동일 공식 문서의 접근 가능한 https://learn.microsoft.com/en-us/xbox/accessibility/guidelines 로 대체했다. 일부 학술 출판사와 PubMed는 직접 접근 제한이 있어 확인 가능한 저자 초록만 이용했으며 전문을 모두 읽었다고 주장하지 않는다. 2026 Jiang 등의 논문은 저자 공개 PDF 텍스트를 확인했지만 PDF 페이지 스크린샷 호출은 실패했다. OSF 보충자료의 위치는 논문에서 확인했고 해당 OSF 페이지를 열었으나 파일별 내용을 열람하지 못했다. 해당 한계는 각 항목에 명시한다.

## 2. 상태 의미와 부호 체계: 색상표보다 먼저 상태 사전을 정의한다

### 2.1 실제 상태와 표시 상태 분리

[프로젝트 제안] 엔진의 상태 S와 시각 표현 V를 분리한다.

$$S_e(t)=(m_e(t),q_e(t),a_e(t),h_e(t),u_e(t))$$

- e: 설비/창고/운송 노드 식별자, 무차원 ID.
- t: 시뮬레이션 시간(틱 또는 초, 명시); 화면 반응 측정에는 별도 단조 증가 실시간 초를 쓴다.
- m: 운전 상태(가동·유휴·자재 대기·출구 막힘·설정·정비·고장·미확인).
- q: 재고 상태 또는 품목별 가용량의 벡터.
- a: 활성 경보의 종류·심각도 집합.
- h: 경보별 확인 여부, 미확인/확인/해제 등을 구분하는 기록.
- u: 관측 시각, 신뢰·가용 여부.

$$V_e(t)=f(S_e(t),z,p,b,\ell)$$

z는 확대 수준, p는 색/고대비 사용자 설정, b는 화면 배경 조건, ℓ은 언어·표시 모드다. V에는 아이콘, 외곽선, 글자, 수치, 패턴, 색, 위치, 필요시 소리와 햅틱을 포함한다. f는 표시 함수이지 물리 상태를 바꾸는 함수가 아니다. 사용자 팔을 바꿔도 동일 S 입력에서 의미와 조치 가능한 정보는 보존해야 한다.

설계의 근거: 색 외의 시각적 정보 제공 https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; 다중 단서 https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; 조치 가능한 경보 https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

### 2.2 상태 사전 초안

아래 표의 상태, 우선순위, 아이콘은 실제 TAKT enum을 확인한 값이 아니라 후보 설계다. 도형만으로 의미가 자동 이해된다고 가정하지 않고, 범례·글자 및 사용자 시험을 함께 둔다. 실제 벡터 아이콘으로 구현하고 이 문서의 기호는 설명용이다.

| 영역 | 의미 / 엔진 판정 예 | 색을 사용하지 않는 구별 | 보조 색 후보 | 결정 시 제공할 정보 |
|---|---|---|---|---|
| 설비 가동 | 생산 진행 중 | 재생 삼각형 + 가동 | 낮은 채도 청/녹 계열 | 작업지시, 공정, 진행량 |
| 설비 유휴 | 실행 가능하지만 작업 없음 | 빈 원 + 유휴 | 회색 | 수요 없음, 다음 예약 |
| 자재 대기 | 수요는 있으나 필요한 부품 부족 | 열린 상자/입구 기호 + 자재 대기 | 황색 계열 | 부족 품목, 부족량, 예상 공급 |
| 출구 막힘 | 다음 버퍼 또는 반출 조건 때문에 진행 불가 | 출구 바/막힘 기호 + 출구 막힘 | 별도 보조색 또는 중립 | 하류 버퍼·연결, 해제 조건 |
| 설정 / 교체 | 변경 작업 중 | 공구/전환 기호 + 설정 | 청색 계열 | 다음 레시피, 완료 예정 |
| 정비 | 계획 정비 또는 수리 중 | 렌치 + 정비 | 중립색 | 잔여시간, 재개 조건 |
| 고장 | 고장으로 운전 불가 | 사각 정지 또는 X 배지 + 고장 | 적색 계열 | 증상, 조치 가능 여부 |
| 미확인 | 상태 정보 없음 또는 오래됨 | 물음표 + 미확인/갱신 지연 | 중립색 | 마지막 관측 시각 |
| 재고 정상 | 요구량 충족 | 수량·단위, 채움 막대, 정상 | 낮은 채도 | 가용량, 필요량 |
| 재고 주의 | 목표/재주문점 미달이나 당장 작업 가능 | 하향 화살표 + 부족 예상 | 황색 | 재주문점, 예상 고갈 |
| 재고 부족 | 다음 생산 필요량을 충족 못 함 | 빈 상자 + 부족, 부족량 | 황색/적색은 의미별 설정 | 품목, 부족 수량, 공급 대안 |
| 재고 초과 | 용량 또는 상한 초과 | 상향 화살표 + 초과 | 보조색 | 점유율, 남은 공간, 반출 경로 |
| 긴급 경보 | 정의된 시한 내 필수 조치 | 팔각형 느낌표 + 긴급 | 적색 | 대상, 결과, 시한, 실행 가능한 조치 |
| 주의 경보 | 평가/조치가 필요한 이상 | 삼각 느낌표 + 주의 | 황색 | 상태, 예상 결과, 조치 |
| 정보 이벤트 | 확인할 정보, 즉시 조치 필수 아님 | 원형 i + 정보 | 중립/청색 | 발생·변경 내용 |
| 경보 확인 | 읽었으나 물리적 원인이 남아 있을 수 있음 | 확인 체크 보조 배지 + 확인됨 | 색 변화는 보조 | 확인 시각, 활성/해제 상태 |
| 경보 해제 | 해당 경보 원인이 해소됨 | 해제 문구 + 이력 | 중립색 | 해제 시각·근거 |
| 계약 지연 | 계약 마감 기준 미달 위험/실제 지연 | 달력·시계 + 지연/지연 예상 | 보조색 | 납기, 잔여량, 예측과 실측 구분 |
| NPC/진행 | 캐릭터·퀘스트·성장 정보 | 인물/계약/목표 고유 기호와 이름 | 장식적 | 플레이어가 선택 가능한 행동 |

**핵심 규칙:** 재고 부족과 설비 고장, 자재 대기와 출구 막힘, 유휴와 고장, 긴급 미확인과 긴급 확인됨, 계약 지연과 경보의 의미를 합치지 않는다. 선택 상태·NPC 소속·진행도에도 같은 긴급 경보 외곽선이나 기호를 재사용하지 않는다. 경보 종류와 심각도는 별도 값으로 표시한다. 경보 확인 클릭은 고장 해소나 재고 회복을 의미하지 않는다.

근거 및 한계: HSE는 실제 산업에서 경보가 작업자의 평가 및 조치를 유도하고, 각 경보에 정의된 응답을 부여하는 원칙을 제시한다(https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm). IEC 60073:2002, Basic and safety principles for man-machine interface, marking and identification — Coding principles for indicators and actuators 는 시각·청각·촉각 표시의 의미 부여 일반 규칙을 다루는 표준이다(https://webstore.iec.ch/en/publication/587). 유료 규격 전문의 색·상태 세부 매핑과 해당 공장 장비의 제조사 규격: not found(공개 원문 미확인). 위 표는 IEC 적합성 선언이 아니라 게임 후보 사전이다. XAG 103 및 게임 접근성 지침은 색상 보조로 패턴·모양·문자를 권장한다(https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/).

### 2.3 도메인 계측값과 플레이 설계값의 구별

[프로젝트 제안] 다음 구분을 구성 파일에 남긴다. 계측·단위가 불명확한 것은 실제 모델의 물리적 설정으로 인정하지 않는다.

| 구분 | 예시 | 검증 |
|---|---|---|
| 도메인 보정값 | 배치 필요량, 품목별 실제/가용 재고, 용량, 납기, 고장 진단 조건 | 공장 데이터/시뮬레이션 원장/검증된 모델 |
| 도메인 유도값 | 부족량, 재고 점유율, 납기까지 남은 시간 | 아래 정의와 엔진 상태의 일치 |
| 혼합값 | 재주문점, 경보 심각도, 조치 가능 시간, 재고 소진 예측 | 실제 운용값이 있으면 출처·단위·불확실성 기록; 가상 값이면 게임 설정으로 명시 |
| 플레이/UI 값 | 상태 아이콘, 글자, 화면 우선순위, 색상 토큰, 표시 크기, 축소 단계, 소리·햅틱 | 실제 플레이어의 정확도·반응·성공률·선호 |
| 평가용 값 | 허용 혼동률, 반응 마감, 실험 밀도, 통계적 검정 계획 | 시험 전 판정 계약에서 고정 |

품목 k별 예시:

$$d_{ek}(t)=\max(0,B_{ek}(t)-Q_{ek}^{avail}(t))$$

B는 다음 배치의 품목 k 필요량, Q^{avail}은 예약·품질 격리 등을 반영한 사용 가능 재고, d는 부족량. 세 값의 단위는 품목별 동일 단위(ea, kg 등)다. 단위가 다른 품목을 단순 합산하지 않는다.

$$I^{short}_e(t)=\mathbf{1}[\exists k:d_{ek}(t)>0]$$

I는 자재 부족 여부(0/1). 실제 자재 대기 상태의 표시에는 수요 여부와 다른 차단 조건을 함께 고려한다. 부족량 자체와 현재 운전 중단을 동일시하지 않는다.

$$r_e=Q_e^{occupied}/K_e,\quad \tau_{due}=t_{due}-t$$

r은 같은 단위의 점유 용량 Q^{occupied} 및 총 용량 K의 비율(0 이상, K>0); 표시 시 100r은 %. τ는 남은 시뮬레이션 시간(초 또는 틱), 음수는 지났음을 뜻한다. r의 분모가 없으면 미확인으로 표시한다. 예상 고갈 시각은 확정된 사건이 아니라 예측이므로 시각·가정과 함께 제시한다. 수식은 프로젝트의 제안 정의로 외부 보정계수가 아니다.

실제 공장/물류 보정 파라미터 및 TAKT 상태 표시의 현재 팔레트: not found(이번 질문에 원장/실제 화면이 제공되지 않음). 경보 기준은 정의된 행동과 결과를 고려해야 한다는 근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

## 3. 시각 과제와 결정 시점 정보

### 3.1 무엇을 보아야 하는가

FAA Xing & Schroeder(2006), DOT/FAA/AM-06/6은 관제 표시의 색 사용 목적을 주의 포착, 대상 식별, 정보 분할로 구분하고 과제에 따라 비색상 단서의 유효성을 평가한다. 출처: https://www.faa.gov/data_research/research/med_humanfacs/oamtechreports/2000s/2006/200606

이를 공장 맵에 전이하면 다음 세 단계에 더해 실제 조치까지 검증해야 한다. 아래 내용은 프로젝트 과제 정의다.

| 과제 | 질문 | 필수 정보 | 실패 사례 |
|---|---|---|---|
| 탐지 | 이상이 있는가, 어디인가? | 설비 위치, 이상 표식, 우선순위 | 정상으로 오인, 화면 밖 경보 놓침 |
| 식별 | 무슨 상태인가? | 운전·재고·경보 분리, 설비 ID와 문구 | 자재 대기를 고장으로 오인 |
| 분류·우선화 | 무엇을 먼저 해결해야 하는가? | 심각도, 납기/조치 시한, 영향을 받는 작업 | 정상·저우선 이벤트가 긴급 경보보다 눈에 띔 |
| 조치 | 어떤 레버를 어느 대상에 적용하는가? | 부족 품목·량, 조치 가능성, 다음 조작, 결과 예측 | 고장이 아닌 설비 정비, 다른 품목 운송 |
| 확인 | 조치가 실제 성공했는가? | 상태 전이, 남은 경보, 실제/예측 구분 | 단순 확인을 물리적 해제로 오인 |

### 3.2 확대 수준별 정보 제공과 혼잡 제어

[프로젝트 제안] 고밀도에서 모든 설비의 긴 이름과 상세 설명을 항상 표시하지 않는다. 대신 어떤 확대 수준에서도 중요한 상태의 위치·종류·긴급성에 접근할 수 있게 한다.

| 뷰 | 상시 제공 | 펼치거나 선택하면 제공 |
|---|---|---|
| 전체 공장/물류 판 | 구역별 활성 긴급 건수 + 고정된 경보 아이콘 + 목록 접근, 화면 밖 긴급 알림 | 구역별 설비·품목 목록, 해당 위치로 이동 |
| 설비 그룹 | 설비별 상태 아이콘, 중요한 경보의 심각도/문구, 부족 표시 | 설비 ID, 작업/재고 상세, 시한 |
| 상세/선택 | 운전·재고·경보의 명시적 값, 필요량·가용량, 실제 시각, 다음 조치 | 원인 후보, 영향 경로, 계약·원장·이력 |
| 경보 목록 | 심각도 순과 시간 순 전환, 미확인/확인/활성 구분, 대상 및 짧은 문제 문구 | 원인/조치/확인 이력, 지도 위치 강조 |
| 지도 편집 중 | 선택 윤곽을 상태 윤곽과 구별, 가려지지 않는 중요 경보 | 편집 확정/취소, 대상 상태 |

축소 단계에서 경보가 겹치면 합치되 심각도별 개수와 가장 긴급한 항목을 유지한다. 클릭·키보드 포커스 등으로 접근할 수 있게 하며 호버 전용이나 범례에서 색 이름을 암기해야 하는 방식으로 만들지 않는다. 상태 글자가 이동하는 차량·NPC·파이프 위로 지나갈 때 불투명 바탕이나 검정/흰색 대비 윤곽을 적용하고, 실제 중요한 아이콘이 작아지거나 다른 요소에 가려지지 않도록 한다. 스크린 고정 경보 패널은 지도에서 대상을 찾기 힘든 사용자에게 별도 탐색 경로가 된다.

경보 목록과 실제 지도는 동일 이벤트 ID를 공유한다. 위치와 심각도를 표시하는 고정 표식은 경보 인지가 필요한 시간 동안 존재해야 한다. 소리와 햅틱은 선택적인 추가 경로로 제공하며 어느 하나에만 의존하지 않는다. 반복 점멸을 기본으로 쓰지 않고 모션 감소/일시정지 옵션에서도 의미가 남도록 한다.

근거: XAG 102는 동적 배경에서 낮은 대비 위치를 고려한다(https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102). XAG 103은 다중 감각 경로와 색 비의존을 설명한다(https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103). XAG 109는 목표와 진행의 명확성을, XAG 117은 이동·자동 갱신 등 시각적 산만함에 대한 설정을 다룬다(https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/109 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117). HSE는 높은 우선순위와 낮은 우선순위가 모두 식별 가능하고 경보가 많은 때에도 목록이 읽혀야 한다고 설명한다(https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm).

### 3.3 플레이어가 결정할 수 있는 정보만 평가

[프로젝트 제안] 훈련 및 평가에서 다음 세 값을 분리한다.

- Engine truth: 실제 고장 및 실제 재고·납기 등 정답 상태.
- Observable truth: 해당 시간에 센서/엔진이 플레이어에게 공개한 근거. 오염이나 숨은 고장 원인은 알려진 정보가 아닌 경우 정답으로 직접 묻지 않는다.
- UI encoding: 동일 observable truth를 색 또는 문자·기호로 표현하는 방식.

A/B 팔에서 의사결정에 이용할 수 있는 의미 정보와 조치 선택지는 동일하게 유지한다. B 팔에만 숨은 원인, 정확한 미래 경로 또는 예측 수치를 추가하면 색 비의존 효과가 아니라 추가 정보 효과가 섞인다. 필요한 경우 정보 제공량 개선을 별도 요인으로 실험한다.

도메인 타당성을 해치는 접근성 난이도 보정은 하지 않는다. 같은 엔진 상태에서 색이 보이지 않아 실패하는 것은 본 연구의 개선 대상이고, 의도한 생산·물류 의사결정의 어려움 자체는 유지한다. 이 문단은 설계 가정이다.

## 4. WCAG·Xbox·Section 508 공식 기준

### 4.1 기준 대응표

| 출처/등급 | 내용 | TAKT 적용 | 전이의 한계 |
|---|---|---|---|
| W3C WCAG 2.2 SC 1.4.1 Level A | 의미·조치·응답·구분을 색 하나에 맡기지 않음 | 모든 작업 관련 상태에 보이는 비색상 단서 | 웹 규범; 게임 전체 인증 아님 |
| SC 1.4.1 Understanding | 명도 차이가 대비 3:1 이상이면 경우에 따라 추가 구별 수단이 될 수 있음; 특정 색의 식별 자체가 필요하면 별도 지표 필요 | 상태 이름·형태를 제공하고 명도만의 순서 추측에 의존하지 않음 | 대비 숫자가 의미 인식을 보장하지 않음 |
| SC 1.4.3 Level AA | 일반 문자 4.5:1, 큰 문자 3:1; 비활성·장식·로고 등의 예외 | 상태 글자와 배경 대비 | 픽셀 글자 크기·시청 거리 전이 별도 |
| SC 1.4.6 Level AAA | 일반 문자 7:1, 큰 문자 4.5:1; 예외 있음 | 강화 대비 선택 모드 참고 | AAA 전체 충족 주장 아님 |
| SC 1.4.11 Level AA | 의미 전달에 필요한 UI 구성요소·상태 및 그래픽 부분이 인접 색과 3:1 이상, 지정 예외 있음 | 도형·표식·경계·막대·경보 아이콘 | 모든 장식/모든 색쌍 3:1이라는 의미는 아님 |
| Xbox XAG 102 | 중요한 일반 크기 문자·시각요소 4.5:1, 큰 요소 3:1, 비활성 요소 문자 3:1, 고대비 모드 UI 7:1 이상 권고 | 일반 크기 상태 표식은 4.5:1을 프로젝트 기준으로 채택 | 게임 지침이며 실험 성공 보증 아님 |
| Xbox XAG 103 | 중요한 정보를 색 또는 하나의 감각 경로에만 의존시키지 않도록 설계; 불가피한 경우 주요 색상 사용자 지정 | 기본 중복 부호, 선택 가능한 색, 시각 경보 지속 | 시뮬레이션 필터는 실제 사용자 시험 대체 불가 |
| Xbox 접근성 메타데이터 Visual: Color options | 핵심 색 정보를 추가 부호로 제공하거나 색상 조정 가능; 전체 화면 색각 필터만으로 해당 태그를 충족하지 못함 | 별도 색상 옵션과 명시적 중복 표시 | 메타데이터 태그와 본 프로젝트 판정 계약은 별도 |
| Section508.gov | 색 지각에 의존하지 않는 시각 방식, 적용되는 ICT의 WCAG 2.0 AA 설명; 1.4.11은 추가 모범 사례로 설명 | 색 없이 작동하는 화면 검수 참고 | 미국 연방 ICT 적용 문맥, 일반 게임 법적 의무로 일반화 금지 |

각 행의 원문 URL:
- WCAG 2.2 Recommendation: https://www.w3.org/TR/WCAG22/
- 1.4.1: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color
- 1.4.3: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- 1.4.6: https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html
- 1.4.11: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- XAG 102: https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102
- XAG 103: https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103
- Microsoft 게임 메타데이터: https://learn.microsoft.com/en-us/gaming/game-publishing/concepts/metadata-accessibility
- Section 508: https://www.section508.gov/create/making-color-usage-accessible/

WCAG 2.2 Recommendation 확인 버전은 2024-12-12이다(https://www.w3.org/TR/2024/REC-WCAG22-20241212/). Understanding 문서는 규범을 이해하는 설명 문서이지 별도 적합성 요구 목록이 아니다. Xbox XAG 공개 목차의 V3.2는 2023-06-08 발행으로 설명되며, 개발 아이디어·검수 기준을 제공하고 법적 적합성 목록으로 삼지 않는다고 명시한다(https://learn.microsoft.com/en-us/xbox/accessibility/guidelines).

### 4.2 큰 문자와 큰 요소의 정의 차이

WCAG의 큰 문자 정의는 일반 18pt 이상 또는 굵은 14pt 이상 및 CJK 글꼴 등에서 이에 상당하는 크기를 포함한다. 웹 CSS의 표기 기준과 시청 거리·배율·렌더링을 구분해야 한다. https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

XAG 102의 플랫폼별 큰 문자 기준은 콘솔 1080p 52px/4K 104px, PC/VR 1080p 36px/4K 72px, 모바일/Xbox Game Streaming 100 DPI 36px, 200 DPI 72px, 400 DPI 144px이며 DPI 증가에 선형 비례한다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

작은 지도 아이콘에 큰 요소 예외를 자동 적용하지 않는다. PC용 36px 조건을 임의의 지도 줌이나 화면상 도형에 그대로 쓰지 말고 실제 보이는 크기와 과제를 검토한다. TAKT의 최소 읽기 가능한 아이콘 크기(px), 정상/고대비 모드별 최적 선폭, 맵 축소 한계: not found. 플레이어 시험으로 결정한다.

### 4.3 움직이는 화면으로 전이할 때의 제한

정적인 HTML의 CSS 전경·배경 대비는 이동 지도에서 최종 합성 색, 순간 가림, 카메라 팬·줌, 라벨 겹침, 조명/그림자, UI 스케일 등으로 달라질 수 있다. 따라서 이 요소들을 검수 시나리오로 포함한다(프로젝트 전이 해석). XAG 102는 비균일 배경에서 가장 낮은 대비 영역을 사용하도록 지침을 제공한다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

빠르게 상태가 변할 때 반응 기회가 사라지는 문제는 대비 수치가 해결하지 못하므로 경보 목록·정지/감속·이력과 지속 표식을 제공하는 방안을 시험한다. 반복 점멸은 접근성 위험을 만들 수 있다. WCAG 2.3.1은 웹 페이지의 1초당 3회 초과 점멸을 제한하거나 일반/적색 점멸 임계값 아래로 유지하도록 한다. 프로젝트는 점멸 없는 기본 표현을 제안하며 이 숫자를 게임의 모든 시각 안전성 보증으로 취급하지 않는다. https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117

## 5. 대비 수식·렌더링 시험

### 5.1 상대휘도와 대비율

[확립 — WCAG 정의] sRGB 8비트 채널값 R_8, G_8, B_8를 각각 255로 나누어 0~1의 부호화 값 c_s를 얻는다. 각 채널에 다음 선형화 식을 적용한다.

$$c_{lin}=\begin{cases}c_s/12.92 & c_s\leq 0.04045\\((c_s+0.055)/1.055)^{2.4} & c_s>0.04045.\end{cases}$$

$$L=0.2126 R_{lin}+0.7152 G_{lin}+0.0722 B_{lin}$$

$$CR(F,B)=\frac{\max(L_F,L_B)+0.05}{\min(L_F,L_B)+0.05}$$

L은 정규화된 상대휘도(무차원, 검정 0·흰색 1); F는 전경, B는 배경; CR은 1:1에서 21:1의 무차원 대비비. 이 값은 절대 휘도 cd/m²가 아니다. W3C는 2021년 5월 이전 문턱값 0.03928을 0.04045로 수정했다고 설명한다. 현재 정의를 사용하고 중간 수치를 반올림하여 기준 미달을 통과시키지 않는다. 출처: https://www.w3.org/TR/WCAG22/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio ; https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

예시(위 수식으로 계산한 값, 실제 사용자 연구값 아님):

| 전경 | 배경 | 상대휘도 | CR(근삿값) | 해석 |
|---|---|---|---:|---|
| #000000 | #FFFFFF | 0 / 1 | 21:1 | 최대 대비 |
| #777777 | #FFFFFF | 약 0.1845 / 1 | 4.478:1 | 4.5 기준 미달, 표시용 반올림 금지 |
| #FF0000 | #00FF00 | 0.2126 / 0.7152 | 2.914:1 | 3:1 미달; 적녹의 의미 구별도 별개 |
| #FFFFFF | #000000 | 1 / 0 | 21:1 | 순서를 바꿔도 동일 |

sRGB 예시 색을 특정 최적 팔레트로 제안하는 것은 아니다. 대비비 3:1 이상은 특정 hue의 정확한 명칭 식별을 필요로 하는 상태 코드를 정당화하지 않는다. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color

### 5.2 최종 합성 및 국소 대비

[프로젝트 제안] 불투명한 배경 위 단일 알파 합성을 선형 색 공간에서 수행한다고 가정하면 다음 식으로 전경의 합성 RGB를 구할 수 있다.

$$\mathbf{c}_{out}=\alpha\mathbf{c}_{fg}+(1-\alpha)\mathbf{c}_{bg},\quad 0\leq\alpha\leq1.$$

α는 불투명도(무차원), c는 선형 채널 벡터. 실제 엔진의 합성·톤매핑 순서가 이 가정과 다르면 최종 출력 화면을 검사한다. 합성식에 대한 공개 참조: https://www.w3.org/TR/compositing-1/#simplealphacompositing (수식의 적용 가정은 본 연구 제안).

검수 배경을 x, 시각을 t, 확대 수준을 z, 테마를 p로 두고 의미 전달에 필요한 전경과 바로 접하는 배경의 조합 집합을 Ω_e라 정의한다.

$$CR^{min}_e=\min_{(x,t,z,p)\in\Omega_e} CR(F_e(x,t,z,p),B_e(x,t,z,p)).$$

$$P_{contrast}=\frac{\#\{v\in\mathcal{V}:CR_v\geq T_v\}}{|\mathcal{V}|}.$$

v는 검수 대상 요소·프레임·배경 조건의 조합, V는 사전에 기록한 유효 검사 집합, T는 해당 유형의 대비 목표. P는 대비 통과율(0~1 또는 %). 평균 대비가 높아도 긴급 요소 하나가 기준 아래면 실패로 처리한다. 모든 배경 픽셀이나 안티앨리어싱 가장자리를 전경 글자 본체로 취급하는 단순 픽셀 최소값은 피한다. 글자·아이콘 본체의 색과 의미 전달에 필요한 인접 경계, 실제 가독성을 함께 검사한다. W3C는 스타일의 색과 실제 글자 가독성 차이를 설명하고, XAG는 배경이 복잡할 때 낮은 대비 영역을 검사하도록 한다. https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html ; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

검사 대상: 기본 배경, 밝은/어두운 테마, 지도 편집 선택 상태, 하이라이트, 반투명 오버레이, 차량·NPC 가림, 줌 최소/최대, 경보 중첩, 확대 UI와 고대비 모드. HDR 또는 다른 출력 색 공간의 sRGB 대비 단순 적용은 보장되지 않는다. 지원한다면 별도 색 관리·실측 계획을 수립한다. 실제 디스플레이 HDR 대비 보정값: not found. WCAG 상대휘도 정의의 색 공간 관련 주석: https://www.w3.org/TR/WCAG22/#dfn-relative-luminance

### 5.3 색각 이상 모사

Machado, Oliveira & Fernandes(2009), IEEE Transactions on Visualization and Computer Graphics 15(6):1291–1298, DOI 10.1109/TVCG.2009.113은 색각 이상을 생리학적으로 모델링하고 정상 색각 및 색각 이상 집단에 대한 실험적 검증을 제시했다. https://pubmed.ncbi.nlm.nih.gov/19834201/ ; https://doi.org/10.1109/TVCG.2009.113 (공개 초록 확인).

[프로젝트 제안] 모사 구현에서 특정 모델의 변환 행렬을 M_{g,s}라고 하면, 모델의 명시된 입력 색공간·선형화 조건을 만족하는 RGB 벡터에 대해 c' = M_{g,s} c 형태의 변환을 사용할 수 있다. g는 모사 유형, s는 그 모델의 심각도 파라미터다. 실제 사용 라이브러리의 공식 모델과 버전을 기록해야 하며 임의의 행렬을 발명하지 않는다. 검증 가능한 모델 출처: https://doi.org/10.1109/TVCG.2009.113

원본, 적색 계열 구별 어려움(protan 계열), 녹색 계열(deutan 계열), 청황 계열(tritan 계열), 무채색 화면을 검사한다. 모사 화면의 CR'을 별도로 계산하여 취약 쌍을 발견할 수 있지만 CR'은 WCAG 규범의 새로운 합격 수치가 아니며 실제 CVD 개인의 명도 경험을 정확히 예언하지 않는다. 모사 필터가 실제 사용자 시험을 대체하면 안 된다는 공식 근거: https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://learn.microsoft.com/en-us/microsoft-edge/devtools/accessibility/emulate-vision-deficiencies ; https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf

## 6. 연구 증거: 무엇이 실제로 관찰되었나

### 6.1 지도·밀집 탐색·조종석·관제

표에서 결과는 각 연구의 조건에만 귀속된다. 원문을 열 수 없는 경우 해당 논문의 공개 초록 또는 기관 발행 요약에 한정했다. 숫자는 실제 연구에 보고된 표본·실험 조건이며 TAKT에 그대로 사용하는 권고값이 아니다.

| 연구(저자·연도·게재처) | 시험 및 관측값 | 결과 / 방향 | 적용 한계 및 출처 |
|---|---|---|---|
| Judy M. Olson, Cynthia A. Brewer (1997), Annals of the Association of American Geographers 87(1):103–134, An Evaluation of Color Selections to Accommodate Map Users with Color-Vision Impairments | 7쌍 지도와 7가지 색 구성; 혼동 가능 팔레트 vs 적녹 색각 이상을 고려한 팔레트 | 혼동 팔레트에서 CVD 집단은 정확도가 낮고 반응이 느렸다. 고려 팔레트에서는 정상 색각 집단 수준의 정확도를 보였지만 반응시간은 여전히 길었다. | 정적 지도, 팔레트 비교이며 중복 아이콘 실험 아님. 출판사 초록; 원문 및 절대 시간·오류 수치 not found. https://doi.org/10.1111/0004-5608.00043 ; https://pure.psu.edu/en/publications/an-evaluation-of-color-selections-to-accommodate-map-users-with-c/ |
| Barry L. Cole, Jennifer D. Maddocks, Ken Sharpe (2004), Clinical and Experimental Optometry 87(4–5):294–304, Visual search and the conspicuity of coloured targets for colour vision normal and colour vision deficient observers | 정상 색각 6명, 색각 이상 29명; 마름모 하나를 다른 형태 138개 중 찾음; 20초 제시의 탐색시간 및 500ms 제시의 위치 정답률 | 대상만 다른 색으로 표시할 경우 탐색에 도움. 대상색을 공유하는 방해물이 있으면 효과가 사라짐. CVD 집단의 탐색은 더 느리고 대상 현저성은 낮음. | 도형+색의 탐색 실험, 상태 의미·조치가 아님. 절대 평균/분산 not found. 출판사·PubMed 초록. https://pubmed.ncbi.nlm.nih.gov/15312032/ ; https://doi.org/10.1111/j.1444-0938.2004.tb05058.x |
| B. L. Cole, W. A. Macdonald (1988), Ophthalmic and Physiological Optics 8(2):198–210, Defective colour vision can impede information acquisition from redundantly colour-coded video displays | 전자 비행계기 표시의 중복 색 코딩 과제, 단색 표시 비교 | 일부 과제에서 CVD 사용자의 응답이 느리고 오류가 많았으며 단색 조건에서 집단 성능이 유사했다. protanopia 집단은 적색 고장 문구에 특히 불리했다. | 색을 추가한 것만으로 충분하다는 주장에 반례. 원문, 표본별 정량효과 not found; 공개 초록. https://pubmed.ncbi.nlm.nih.gov/3264900/ ; https://doi.org/10.1111/j.1475-1313.1988.tb01038.x |
| H. W. Mertens, R. I. Thackray, M. Touchstone (1992), FAA DOT/FAA/AM-92/6, Effects of Color Vision Deficiency on Detection of Color-Highlighted Targets in a Simulated Air Traffic Control Display | 심한 protan/deutan CVD 16명, 정상 색각 8명; 1시간 관제 모사; 삼각형 단독 vs 삼각형과 적색 단서, 적색의 휘도 30% 높음 | protan 집단은 적색 대상 탐지가 약간 느려졌고 정상/deutan 집단은 빨라졌다. 휘도 차이와 색이 함께 바뀌었으므로 순수한 색상 효과 분리가 제한됨. | 고부하 동적 맵과 유사하나 항공관제 과제. FAA 공식 초록 확인, 원문·효과크기 not found. https://www.faa.gov/data_research/research/med_humanfacs/oamtechreports/1990s/1992/9206 ; https://trid.trb.org/View/725508 |
| J. Xing (2006), FAA DOT/FAA/AM-06/11, Reexamination of Color Vision Standards, Part III | 기존 관제 화면 6개에 과제 기반 계산 알고리즘 적용 | 일부 핵심 색 신호는 CVD 사용자의 주의를 끌지 못할 수 있고, 많은 중복 단서가 해당 과제에 충분히 유효하지 않다고 추정 | 계산 기반 평가, 사람에게 무작위 배정한 결과와 구별. https://www.faa.gov/data_research/research/med_humanfacs/oamtechreports/2000s/2006/200611 ; https://rosap.ntl.bts.gov/view/dot/21507 |
| James P. Gaska, Steven T. Wright, Marc D. Winterbottom, Steven C. Hadley (2016), Aerospace Medicine and Human Performance 87(11):921–927, Color Vision and Performance on Color-Coded Cockpit Displays | 정상 색각 45명, CVD 49명; 색 조건 적/녹과 무채색 명도 조건에서 아군/적군 기호 위치·구별의 속도와 정확도 | 색 조건에서 색각 결핍이 심할수록 수행 저하와 연관(R² > 0.2), 무채색 조건에서는 같은 관계가 관찰되지 않음. 집단 내 개인차가 존재 | 조종석 표식에 대한 실험; 절대 오류 감소나 게임 사용자 효과는 not found. PubMed 원문 초록. https://pubmed.ncbi.nlm.nih.gov/27779950/ ; https://doi.org/10.3357/AMHP.4630.2016 |

위 연구들에서 확립된 것은 각각의 관측 결과다. 이를 종합하면 적절한 색 선택과 중복 부호가 합리적 출발점이지만, 색 신호를 추가하면 모든 사람에게 항상 이롭다는 일반 명제는 지지되지 않는다. 특히 항공관제와 비행계기 연구는 색을 더하는 과정에서 명도와 주의 포착이 달라질 수 있음을 보여 준다. https://pubmed.ncbi.nlm.nih.gov/3264900/ ; https://www.faa.gov/data_research/research/med_humanfacs/oamtechreports/1990s/1992/9206 ; https://pubmed.ncbi.nlm.nih.gov/27779950/

### 6.2 게임 및 데이터 시각화 직접 관련 증거

| 연구(저자·연도·게재처) | 관측 | 결과와 제한 |
|---|---|---|
| Daniela Napoli, Sonia Chiasson (2017), Carleton University Technical Report TR-17-03, Exploring the Impact of Colour-Blindness on Computer Game Performance | 온라인 퍼즐 게임에서 일반 표시와 색각 이상 모사 필터 표시 비교 | 정량 성능 저하는 확인되지 않았지만 주관적 난이도는 높아졌다고 보고. 모사 필터와 실제 CVD를 동일시하지 말 것; 표본·정확한 수치 not found(기관 공개 초록 확인). https://carleton.ca/scs/research/scs-technical-reports/technical-reports-2017/tr-17-03-exploring-the-impact-of-colour-blindness-on-computer-game-performance/ |
| Tohya Aoki, Yuka Fujiwara, Satoshi Nakamura (2023), Procedia Computer Science 225:2982–2991, Validation of Game Advantage Disadvantage Control Considering Color Vision Characteristics: A Basic Study on “Among Us” with Different Color Settings | Among Us의 색 구성 변경을 통한 게임 유불리 실험 | 색 구성에 따라 유불리를 조정할 수 있다고 보고. 실험군의 정확한 CVD 진단 구성, 부호 중복 효과, 오류와 시간 원자료는 not found(출판사 초록 확인). https://doi.org/10.1016/j.procs.2023.10.291 ; https://www.sciencedirect.com/science/article/pii/S1877050923014497 |
| Sandra Mazur, Jeffery K. Hovis, Shankaran Ramaswamy (2025), Journal of the Optical Society of America A 42:B365–B378, Difficulties that gamers with color vision deficiencies experience when playing digital games | CVD 게이머 241명 온라인 조사; 88.0%가 최소 약간의 어려움을 보고 | 색 맞추기, 색 배경 위 대상의 가시성, 색 기반 물체 식별이 문제. 자기보고 표본의 결과이며 전체 게이머 모집단의 실패율이나 무작위 UI 실험 효과가 아님. 출판사 초록 확인, 전문·응답별 원자료 not found. https://opg.optica.org/josaa/abstract.cfm?uri=josaa-42-5-B365 |
| Zhuojun Jiang, Anjana Arunkumar, Chris Bryan (2026), IEEE Transactions on Visualization and Computer Graphics 32(1):703–713, The Hue-Man Factor: An Empirical Evaluation of Visualization Perception and Accessibility Across Color Vision Profiles (온라인 2025-11-25) | 실세계 시각화 46개; 연구 1 정상 색각 97명에게 원본/모사 조건; 연구 2 정상 67명·실제 CVD 64명, 원본 표시; 연구 3 인터뷰 18명 | 연구 2의 색 유용성 평정 CVD 3.90±0.73, 정상 4.44±1.02, t=2.86, p=0.005, d=0.50. 연구 1 모사집단은 4.61±0.66, 정상 4.70±0.89이고 차이 비유의. 실제 CVD 참가자는 모사로 포착되지 않는 구조적·인지적 어려움을 설명. 평정값이며 식별 정확도·초 단위 반응시간 효과가 아님. 연구 2 응답 및 CVD 유형은 자기보고임을 유의. 저자 공개 PDF 확인. https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf ; https://doi.org/10.1109/TVCG.2025.3634261 ; https://pubmed.ncbi.nlm.nih.gov/41289094/ |

Jiang 등은 자료를 CC BY 4.0으로 공개한다고 논문 보충자료 절에 명시한다. 집계 Excel, 자극과 대응 원본 시각화, 주석 체계, 분석 결과, 참가자 인구통계, 부록 포함 원문을 열거한다. OSF 주소는 https://osf.io/ymucn/ 이다. 본 조사에서 OSF 파일별 직접 열람은 실패했으므로 원자료가 실제로 모든 개별 과제 응답을 제공하는지 여부는 not found. PDF 원문: https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf

### 6.3 확립 / 관행 / 논쟁 또는 미확립

| 질문 | 판정 |
|---|---|
| 색만으로 게임의 중요 상태를 전달해야 하는가? | 아니다. WCAG 및 Xbox 지침에 명시적 근거. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| 적절한 팔레트 선택이 실제 과제 정확도에 도움이 될 수 있는가? | 지도·조종석 등에서 조건부 관측 근거 있음. https://doi.org/10.1111/0004-5608.00043 ; https://pubmed.ncbi.nlm.nih.gov/27779950/ |
| 색을 추가하면 모든 사용자 탐색 속도가 항상 개선되는가? | 조건부/반례 있음. https://pubmed.ncbi.nlm.nih.gov/3264900/ ; https://www.faa.gov/data_research/research/med_humanfacs/oamtechreports/1990s/1992/9206 |
| 아이콘 또는 문자를 추가하면 실제 공장 게임에서 어느 정도 개선되는가? | not found. 정확한 효과를 측정할 필요 있음. 근접 근거: https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf |
| 모사 필터 통과는 실제 CVD 사용자 성능 보증인가? | 아니다. 지침과 실제-모사 비교 연구에 근거. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://doi.org/10.1109/TVCG.2025.3634261 |
| 특정 단일 팔레트, 도형 수, 글자 크기, 경보 노출 시간이 모든 맵과 개인에 최적인가? | not found. 프로젝트 검증값으로 남겨야 함. |
| 사용자 만족과 정확도가 항상 같은 방향으로 움직이는가? | 게임 모사 연구에서는 상이한 결과가 보고됨. https://carleton.ca/scs/research/scs-technical-reports/technical-reports-2017/tr-17-03-exploring-the-impact-of-colour-blindness-on-computer-game-performance/ |

## 7. 공용 도구·시험 자산

| 도구/자산 | 공개 URL | 사용법 및 범위 |
|---|---|---|
| WCAG 2.2 Recommendation | https://www.w3.org/TR/WCAG22/ | 기준·정의·수식의 원전 |
| WCAG Use of Color / Contrast / Non-text Contrast | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html ; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html | 사례·적용 해석. 필요한 경우 단독 상태와 인접 요소 검수 |
| W3C ACT — Text has minimum contrast | https://www.w3.org/WAI/standards-guidelines/act/rules/afw4f7/ | HTML의 통과/실패 예제와 테스트 케이스. 렌더러 대비 회귀시험에 일부 이식; 게임 전체 자동 검증 아님 |
| W3C ACT — Text has enhanced contrast | https://www.w3.org/WAI/standards-guidelines/act/rules/09o5cg/ | 강화 대비 및 배경 그라데이션 등의 예제. ACT 규칙의 통과와 전체 가독성 동일시 금지 |
| Xbox XAG 102/103 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 | 게임 예시 스크린샷과 테스트 질문. 예를 들어 XAG 103의 Forza Horizon 4 화면 모사 사례는 교육용이지 사용자 실험 자산이 아님 |
| Section508.gov | https://www.section508.gov/create/making-color-usage-accessible/ | 색각 및 저대비/고대비 예시 이미지; 교육·초기 검수 |
| Color Oracle | https://colororacle.org/ | Windows, macOS, Linux의 전체 화면 색각 모사 필터, 공식 페이지 확인. 실제 실행 검증은 하지 않음 |
| Colour Contrast Analyser(CCA) | https://www.tpgi.com/color-contrast-checker/ ; https://vispero.com/lp/color-contrast-checker/ | 전경과 배경을 선택하여 대비 검사; URL 리디렉션 확인 |
| Edge DevTools | https://learn.microsoft.com/en-us/microsoft-edge/devtools/accessibility/emulate-vision-deficiencies | 웹 화면의 protanopia/deuteranopia/tritanopia/achromatopsia 및 흐림 모사. 웹 기반 UI 시험에 활용 |
| Chrome DevTools Rendering | https://developer.chrome.com/docs/devtools/rendering/ | 웹 렌더링과 색각 이상 모사 기능 안내 |
| Machado 등의 모사 연구 | https://doi.org/10.1109/TVCG.2009.113 ; https://pubmed.ncbi.nlm.nih.gov/19834201/ | 생리학적 CVD 모사 모델의 참조. 저자 구현 페이지 직접 열기 실패, 이번 조사에서 구현·행렬 검증 not found |
| Game Accessibility Guidelines | https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/ | 게임의 모양·패턴·문자 추가 사례(Hue, Two Dots, Puzzle Retreat 등). 사례별 통제 실험 효과 not found |
| Jiang 등의 공개 연구 보충자료 | https://osf.io/ymucn/ ; https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf | 논문에 공개 집계 데이터 및 시각화 자극 명시. 파일 단위 접근 및 재사용 대상 자산별 권리는 별도 검증 |
| W3C 장애 사용자 참여 지침 | https://www.w3.org/WAI/test-evaluate/involving-users/ | 실제 사용자 평가와 규격 검수 결합 |
| NIST Usability Testing | https://www.nist.gov/programs-projects/usability-testing | 대표 사용자·과제, 성공률·시간·오류 및 정성 평가 계측 |

TAKT와 동일한 이동 지도, 설비 상태 및 경보의 표준 정답을 제공하는 공용 벤치마크: not found. 실제 공장 게임 CVD 참가자의 식별/응답 A/B 원시 로그: not found. 모사된 색상쌍으로 정답을 맞히는 것만으로 출시 승인할 수 있다는 표준: not found.

### 7.1 프로젝트 자체 시험 자산 구축안

[프로젝트 제안] 맵 화면은 다음 요소를 조합한 고정 재생 데이터로 만든다.

- 동일 시드와 동일 이벤트 시간, 객체 ID, 정답 상태를 포함하는 시나리오.
- 색 전용 팔 및 중복 팔의 원본 캡처와 각 색각 모사 캡처.
- 저/고밀도, 확대·축소, 어두운·밝은 배경, 가림, 동시 경보, 화면 밖 경보, 지도 편집, 계약 알림, NPC 이동.
- 문제와 정답, 기대되는 유효 조치의 집합, 이벤트의 현실시간 노출 조건 및 시뮬레이션 상태 시각.
- 대비 계산 결과, 픽셀 영역·표시 크기, UI 버전·색상 토큰·아이콘 해시, 캡처/실험 스크립트 버전.
- 시험 참가자별 비식별 행동 로그, 연구 동의 정보 별도 보관.

정적 자산은 회귀 테스트에, 동적 재생은 상태 변화 및 사람 실험에 쓴다. 실행 후 원장 결과가 달라지는 인터랙티브 과제는 동일 초기 스냅샷에서 시작하고, 이후의 차이는 측정 결과로 기록한다.

## 8. 관측 지표와 분모

NIST의 사용성 평가는 효과성(정확성·완결성), 효율성(시간 등 자원), 만족도를 구분하고 대표 사용자와 대표 과제를 통해 성공률·시간·오류·주관 평가를 수집한다. 출처: https://www.nist.gov/programs-projects/usability-testing ; Robert M. Schumacher, Svetlana Z. Lowry (2010), NISTIR 7741, https://doi.org/10.6028/NIST.IR.7741. 이하 식은 이 원칙과 혼동행렬의 정의를 TAKT에 맞게 운영 정의한 것이다. 혼동행렬의 표준 행/열 관례 참조: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html

### 8.1 혼동행렬

$$C_{ij}=\sum_{n=1}^{N}\mathbf{1}(y_n=i,\hat{y}_n=j)$$

- n: 참가자에게 실제 제시되어 응답 기회가 있었던 유효 과제.
- N: 그 과제 수. 응답 실패·시간 초과를 제외하지 않는다.
- y_n: 사전에 정의된 실제 식별 정답.
- ŷ_n: 첫 확정 응답. 오답 뒤 정정은 별도 기록.
- i: 실제 상태(행), j: 응답 상태(열); 응답 없음/시간 초과는 별도 열 ∅.
- C: 건수(단위: 과제), N_i=Σ_j C_ij. 응답 열의 색 이름이 아니라 실제 의미를 사용한다.
- 설비·재고·경보 심각도 등 각 축은 별도 행렬을 만들고, 복합 상태 과제는 모든 필요한 축이 맞아야 정답으로 기록한다.

$$P(j\mid i)=C_{ij}/N_i,\quad N_i>0$$

$$Acc=\frac{\sum_i C_{ii}}{N},\quad Err=1-Acc$$

$$Recall_i=\frac{C_{ii}}{N_i},\quad Precision_i=\frac{C_{ii}}{\sum_h C_{hi}}$$

$$BalancedAcc=\frac1K\sum_{i=1}^{K}Recall_i$$

K는 시험 대상 정답 상태 수이며 각 상태가 실제 제시된 경우만 해당 K에 넣는다(제시하지 않은 필수 상태는 미검증). 분모 0은 NA/not found, 0점이나 완벽한 점수로 대체하지 않는다. 각 비율은 무차원이며 %로 표기할 때 100을 곱한다.

예시 행렬(인공 숫자, 실제 연구·TAKT 결과 아님):

| 실제 \ 첫 응답 | 가동 | 자재 대기 | 출구 막힘 | 고장 | ∅ | 합 |
|---|---:|---:|---:|---:|---:|---:|
| 가동 | 18 | 1 | 0 | 0 | 1 | 20 |
| 자재 대기 | 1 | 15 | 3 | 0 | 1 | 20 |
| 출구 막힘 | 0 | 4 | 16 | 0 | 0 | 20 |
| 고장 | 2 | 0 | 0 | 17 | 1 | 20 |

정확도=(18+15+16+17)/80=66/80=82.5%; 고장을 가동으로 오인=2/20=10%; 고장 재현율=17/20=85%; 미응답=3/80=3.75%. 전체 정확도와 중요한 오류가 다른 정보를 전달한다는 설명용이다.

### 8.2 치명적 혼동과 경보 탐지

[프로젝트 제안] 사전에 치명 혼동 쌍의 집합 H를 정한다. 예: 고장→가동/유휴, 긴급→정보/정상, 즉시 생산에 필요한 재고 부족→충분, 자재 대기→고장으로 잘못 진단하여 불필요 정비, 활성 경보 확인됨→해제, 핵심 경보 무응답.

$$E_{crit}=\frac{\sum_{(i,j)\in H}C_{ij}}{\sum_{i\in I_H}N_i}.$$

I_H는 H가 정의된 실제 상태 행 집합. 분자는 위험 방향 혼동의 건수이고 분모는 그 혼동 기회가 있던 유효 제시 수다. 양방향 혼동을 따로 기록하며, 상태별 및 참가자별 행렬도 제시한다. 분모 0이면 검증 불가.

경보 존재 탐지 과제에서 사전 지정된 대상 경보의 발생 기회를 단위로 TP(실제 경보에 올바른 탐지), FN(경보 누락·시간 초과), FP(경보 없는 기회에 경보라고 응답), TN(경보 없는 기회에 정상 판단)을 정의한다. 시각적 감지와 올바른 대상 위치 지목을 구별하여 각각 계산한다.

$$Sensitivity=TP/(TP+FN),\quad FNR=FN/(TP+FN),\quad FPR=FP/(FP+TN).$$

$$PPV=TP/(TP+FP),\quad Specificity=TN/(TN+FP).$$

기회와 시간 창을 사전에 정하지 않으면 자유 플레이에서 TN의 분모가 모호해진다. 이벤트 기반 평가와 균일한 무경보 탐지 시험을 구별한다. 출처(행렬 기본 정의): https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html

### 8.3 응답·완료·실제 조치

n번 과제의 실제 플레이어 시각적 제시 시작 t0,n, 첫 응답 t1,n, 올바른 조치 완료 t2,n을 실시간 단조 시계로 초 또는 ms 단위로 기록한다. 시뮬레이션 틱을 사람의 응답 초와 혼동하지 않는다.

$$RT_n=t_{1,n}-t_{0,n},\quad T^{act}_n=t_{2,n}-t_{0,n}$$

$$S_{\leq D}=\frac{\sum_{n=1}^{N}\mathbf{1}(\text{올바른 조치 완료}_n\land T^{act}_n\leq D_n\land\text{금지 조치 없음}_n)}{N}.$$

D_n은 사전 정한 해당 과제의 실시간 마감(초). 실시간 마감은 시뮬레이션 배속에 따라 기록 및 환산하고, 실제 생산의 조치 제한 시간과 시험 운영상의 제한을 구별한다.

| 지표 | 분모 및 단위 | 용도 |
|---|---|---|
| 첫 응답 정확도 | 유효 제시된 전체 과제, % | 추측/정정으로 가려진 혼동을 검출 |
| 과제 완료율 | 유효 시작 전체 과제, % | 올바른 목표 달성, 도움 없이 완료 |
| 기한 내 정확 완료율 S | 유효 시작 전체 과제, % | 속도-정확도 함께 평가 |
| RT 중앙값·90분위수 | 응답한 과제의 시간(초), 표본 수 명시 | 평균에 묻힌 느린 꼬리 확인 |
| 정확 응답 RT | 첫 응답 정답인 과제 시간(초) | 보조 지표; 실패를 빼서 인위적으로 빨라지는 문제 유의 |
| 실패/시간 초과 | 유효 제시된 과제, % | 누락 방지 |
| 잘못된 대상 클릭률 | 전체 시도 또는 클릭 수, 둘 중 무엇인지 명시 | 대상 찾기/가림 문제 |
| 유해 조치 발생률 | 해당 조치가 가능했던 유효 과제, % | 정상 설비 정비·오배송 등 |
| 자발적 정정률 | 첫 오답 과제, % | 오류 회복 |
| 상태→대상→원인→조치 성공 퍼널 | 각 단계 진입 수와 최초 전체 과제 수를 둘 다 제시 | 인식 문제와 실행 문제 분리 |
| 만족·부담 | 참가자 수, 척도와 항목 사전 명시 | 주관적 난이도·시각 부담 |
| 선택·줌·범례 조회 | 유효 과제당 횟수 | 중복 단서가 실제 사용되는지 |

시간 초과는 RT=0으로 넣지 않는다. 마감에서 우측 검열된 관측으로 보존하고, 기한 내 완료율에서는 실패로 센다. 성공한 과제의 시간만 보고 결론 내리지 않는다. 필요시 마감까지 성공할 누적확률을 그린다. NIST 사용성 계측 원칙 및 GOV.UK의 성공·포기·잘못 완료했다고 판단한 비율 계측 참고: https://www.nist.gov/programs-projects/usability-testing ; https://www.gov.uk/service-manual/measuring-success/usability-benchmarking-a-website-or-whole-service

### 8.4 게임 성과와 인식 실패의 분리

[프로젝트 제안] 실험 시뮬레이션에서 추가로 다음을 기록한다.

$$Loss_n=C^{player}_n-C^{reference}_n$$

C는 동일 초기 상태와 시드에서 같은 시간 범위에 계산한 게임 비용(게임 비용 단위); reference는 사전에 정한 기준 행동의 비용이다. 부호는 양수면 기준보다 비용이 더 크다는 의미다. 비교 시 원장의 결함 및 미완료 주문 처리 등 별도 도메인 검증이 완료되어야 하며, 플레이어 인식 성능을 비용 하나로 환원하지 않는다.

$$OTIF=\frac{\#\{\text{판 안에 납기인 주문 중 기한 내 완료}\}}{\#\{\text{판 안에 납기인 주문}\}}.$$

이 정의는 이 연구의 프로젝트 가정에 대한 예시다. 실제 평가 장부의 분모·시간 범위와 일치하도록 확인한다. 게임 장부/계약 성공·실패는 2차 성과로 기록하며, 경보를 제대로 보지 못한 실패를 물류 전략 실패와 분리한다. 위 수식은 외부 연구의 효과크기가 아니다.

## 9. 사용자 비교 실험 — 사전 등록 가능한 계획

### 9.1 질문·가설·실험 팔

[프로젝트 제안] H1: 같은 엔진 상태와 같은 색 팔레트에서 중복 아이콘·문구를 추가한 표현은 CVD 사용자에게 치명적 혼동과 첫 응답 오류를 줄인다. H2: 기한 내 올바른 응답/조치 비율을 높이거나 적어도 사전 정의한 허용 손실 이내로 유지한다. H3: 아이콘이 많은 밀집 화면에서도 이 효과가 유지된다. H4: 색각 모사 통과 여부만으로는 실제 사용자의 성공률을 충분히 예측할 수 없다. 이 가설은 채택 전에 시험할 대상이지 이미 확인된 TAKT 결과가 아니다. 근거: https://doi.org/10.1111/0004-5608.00043 ; https://pubmed.ncbi.nlm.nih.gov/15312032/ ; https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf

| 팔 | 표현 | 비교 목적 |
|---|---|---|
| A — 색 전용 | 의미를 색으로 구분하는 기존/재현 베이스라인, 대상 위치 및 공통 보조 정보는 동일 | 기준(실험실용, 출시 권장 아님) |
| B — 중복 표현 | 동일 색 + 독립적 아이콘/형태 + 짧은 상태 문자; 비색상 채널만으로도 이해 가능 | 주요 채택 후보 |
| C — 무채색 중복 | B의 의미·형태·글자·필요 대비 유지, 색상 hue 제거 | 색이 없을 때의 의미 보존 |
| D — 팔레트만 수정(선택) | 색만 바꿈, A와 기타 정보 동일 | 색 선택의 효과를 B와 분리 |
| E — 아이콘만 추가(선택) | 동일 색+아이콘, 짧은 문구 추가 없음 | 아이콘과 문구의 추가 기여를 분해 |

최초 검정은 A와 B에 집중한다. A/B의 글자·아이콘이 차지하는 영역에 의한 혼잡 변화는 실제 디자인 묶음의 효과로 보고, 원인을 분리해야 하면 동일한 슬롯 크기 및 대비를 통제한 C/D/E 보조 팔을 사용한다. 상태 의미·목표·행동 가능 조건은 동일해야 한다. 기존 UI가 이미 중복 표현이면 A를 별도로 재현한 부정 대조로만 사용하고, 실제 출시 후보는 현재 출시 UI 대비 평가한다.

### 9.2 실제 CVD 사용자를 모집

[프로젝트 제안] 정상 색각 집단은 대조군이지 CVD 대체가 아니다. 적색/녹색 계열 색각 특성, 청황 계열, 가능한 다른 유형 및 심각도, 저시력 동반 여부, 게임 숙련도, 사용 장치 및 화면 거리 등을 모집과 분석에서 기록한다. 본인의 동의하에 자기보고와 신뢰 가능한 색각 평가 기록을 구분하고, 온라인 간이 색각 검사를 임상 진단으로 선언하지 않는다. 실제 CVD 사용자에게 정상 색각 모사 필터를 덧씌워 본래 시각 경험을 대신하지 않는다. 정상 사용자에게 모사 필터를 적용하는 것은 별도 개발 검수/비교 실험으로만 취급한다.

참가자 모집 최소 인원 또는 유형별 효과크기: not found. 임의의 보편 표본 수를 근거로 정하지 않는다. 초기에 다양한 유형의 형성 평가로 치명 오류 유형과 분산을 관측하고, 그 결과와 사전 허용 오차를 이용해 확인 시험의 표본 수를 설계한다. 동의, 중단 자유, 접근 가능한 시험 안내, 비식별화, 연구 목적 이외 색각 정보 미사용을 계획한다.

근거: 실제 사용자 시험 필요성 https://www.w3.org/WAI/test-evaluate/involving-users/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf

### 9.3 무작위화·쌍비교·과제 구성

[프로젝트 제안]

1. 참가자 내 교차 비교를 기본으로 하되 A→B와 B→A의 순서를 무작위 배정한다. 추가 팔이 있으면 균형 순서 설계를 사용한다. 참가자 집단별 배정 균형을 기록한다.
2. 지도 시나리오를 여러 동등 난이도 세트로 만들어 팔에 배정한다. 동일 사건을 반복해 정답을 기억하는 효과를 줄이기 위해 교환 가능한 변형을 쓰고, 시드 및 초기 스냅샷을 사전 고정한다.
3. 실제 대상 상태, 배경, 위치, 동시 경보, 방해물, 과제 순서를 균형 있게 무작위화한다. 긴급 상태의 실제 운영 빈도를 모사한 블록과 위험 혼동의 표본을 충분히 얻기 위한 균형 블록을 구분한다.
4. 각 팔에 같은 연습 기회와 상태 사전을 제공한다. 무훈련 이해 가능성과 훈련 후 효율은 별도 측정한다. 범례가 필요한 상태는 모든 팔에 동등한 범례 제공.
5. 시험 중 정답 피드백은 본 확인 블록 종료 전에는 제공하지 않는다(학습이 시험 목적일 경우 별도 설계). 진행자의 힌트, 도움·중단, UI 설정 변경은 기록한다.
6. 먼저 고정 화면 식별 과제, 이어서 이동/고밀도 지도 탐색 및 실제 조치 과제를 시행한다. 시간 측정은 실제 표시 시작에 동기화하고, 렌더 프레임 지연·가림을 기록한다.
7. 고대비·무채색·일시정지 기능 등 사용자가 일상적으로 필요로 하는 접근성 선택지를 확인한다. 기본 표시 효과와 선택 설정 효과는 별도 비교한다. 정상 팔에서 색만 사용하도록 강요하는 과제는 짧고 안전한 모사 환경에서만 한다.

| 시험 ID | 시나리오/질문 | 정답/종료 |
|---|---|---|
| T01 | 지도 단일 설비 상태가 무엇인가? | 실제 공개 운전 상태, 첫 확정 응답 |
| T02 | 밀집 맵에서 특정 자재 대기 설비를 찾아라 | 지정 대상 ID와 상태, 시간 |
| T03 | 자재 대기와 출구 막힘을 구분하라 | 구별된 상태 및 올바른 조치 후보 |
| T04 | 실제 고장과 단순 유휴를 구별하라 | 실제 상태, 고장인 경우 대상 지목 |
| T05 | 부족 품목 및 부족량에 맞는 운송 조치를 선택하라 | 가용량·필요량의 정답과 유효 운송 행동 |
| T06 | 경보가 있는지 찾고 긴급 대상을 먼저 지목하라 | 존재 여부·심각도·대상, 기한 내 정확성 |
| T07 | 두 개 이상 경보 및 NPC/계약 방해 요소에서 대응하라 | 사전 정의된 유효 우선순위·조치 |
| T08 | 경보 확인 후 원인이 남아 있는지 판정하라 | 확인과 해제의 분리 |
| T09 | 화면 밖 경보를 목록에서 찾아 지도 대상으로 이동하라 | 실제 대상 ID, 이동 완료 |
| T10 | 지도 편집 및 줌 변경 중 새 경보에 대응하라 | 경보 상태 및 대응 정확도 |
| T11 | 고대비 및 무채색 모드에서 전체 핵심 상태를 식별하라 | 핵심 의미 손실 없음 |
| T12 | 실제 플레이 미션을 완료하라(계약·생산·운송) | 사전 정의한 목표와 장부 결과; 위험 조치 별도 |

현재 TAKT에서 동일 초기 상태와 UI 버전으로 이 무작위 비교를 수행한 결과: not found.

### 9.4 로그의 최소 스키마

[프로젝트 제안] 실험 전에 의미·시간·팔·정답을 고정할 수 있도록 다음 필드를 기록한다.

    participant_id, vision_group, vision_evidence_type, experience_group
    arm, arm_order, trial_id, map_id, scenario_id, random_seed
    ui_build, state_dictionary_version, palette_id, icon_set_id
    display_resolution, ui_scale, zoom, theme, high_contrast, motion_option
    target_id, visible_truth_state, engine_truth_state, alarm_priority
    sim_tick, tick_unit, frame_id, event_visible_mono_ms
    first_response_mono_ms, first_response_state, first_target_id
    action_id, action_target_id, action_end_mono_ms
    deadline_ms, success, critical_confusion_type, timeout, assistance
    occlusion_flag, contrast_check_id, clicks, zoom_changes, correction
    confidence_rating, task_difficulty_rating, optional_comment

개인 의료기록과 참가자 직접 식별 정보는 분석 로그에 함께 저장하지 않는 방안을 제안한다. 시각 상태 변경과 실제 조치를 연결할 수 있어야 하며 정답을 UI 텍스트에서 역으로 읽어 생성하지 않는다. 타임아웃 행은 삭제하지 않는다.

### 9.5 통계 분석

[프로젝트 제안] 참가자 p, 팔 a, 과제 k의 성공 여부 Y_{pak}∈{0,1}을 사용한다. 참가자 내 팔별 성공률 R_{pa}와 치명 오류율 E_{pa}를 계산한다.

$$\Delta R_p=R_{pB}-R_{pA},\quad \Delta E_p=E_{pB}-E_{pA}.$$

$$\overline{\Delta R}=\frac1{P}\sum_{p=1}^{P}\Delta R_p.$$

P는 두 팔 모두 유효 관측을 가진 참가자 수. 결과는 비율 차 또는 100배 한 퍼센트포인트(pp)로 표시한다. 참가자 기준 쌍차이와 과제 빈도 가중 전체 비율을 구분하여 보고한다. 유효 관측 누락과 중도 이탈의 분모도 공개한다.

한 사람이 여러 과제를 수행했으므로 개별 클릭을 전부 독립 참가자로 가정하지 않는다. 참가자 단위로 쌍차이를 재표집하는 클러스터 부트스트랩 또는 사전에 정한 혼합효과 모형으로 신뢰구간을 산출하고, 시나리오의 공유·교차 효과도 고려한다. 이 분석법은 연구 설계 제안이며 이번 조사에서 TAKT에 최적인 모형을 비교한 근거는 not found.

예시 모형:

$$\operatorname{logit}\Pr(Y_{pak}=1)=\beta_0+\beta_B I(a=B)+\beta_G G_p+\beta_{BG}I(a=B)G_p+\beta_Z Z_k+\beta_O O_{pa}+u_p+v_k.$$

G는 사전 정의한 CVD 집단 표시(복수 유형이면 더미 벡터), Z는 밀도·움직임 조건, O는 팔 순서, u_p/v_k는 참가자·시나리오의 임의절편. β_B의 지수 exp(β_B)는 기준 집단·조건에서의 조건부 오즈비(무차원)이며 성공률의 직접적인 퍼센트포인트 차이가 아니다. 집단별 예측 성공률 차이도 보고한다. 치명 오류가 희소하거나 완전 분리가 나타날 경우 모델 적합성에 유의하고 정확 구간, 원자료 행렬 및 보수적인 판정을 병행한다.

속도와 성공률은 따로 제시한다. 다중 과제/유형에서 유의한 값만 선택하지 말고 주요 평가 변수, 분석 집단 및 보조 분석을 미리 고정한다. 최소 의미 있는 차이와 비열등 한계는 사용자 및 설계 책임자가 파일럿 전에 지정한다. 도메인 일반 원칙: NIST 사용성 계측 https://www.nist.gov/programs-projects/usability-testing ; 실제 CVD 하위 집단의 개인차 관측 https://pubmed.ncbi.nlm.nih.gov/27779950/

### 9.6 0건 오류와 신뢰성

[확립된 통계적 해석 + 프로젝트 적용] James A. Hanley, Abby Lippman-Hand (1983), JAMA 249(13):1743–1745, If Nothing Goes Wrong, Is Everything All Right? Interpreting Zero Numerators는 관측된 사건이 0건이어도 위험의 상한을 추정해야 함을 다룬다. https://jamanetwork.com/journals/jama/article-abstract/385438 ; https://doi.org/10.1001/jama.1983.03330370053031

n개의 독립적이며 동일한 사건 확률 p를 가지는 Bernoulli 기회에서 0건을 관측할 확률은 (1-p)^n이다. 일측 95% 상한을 구하면

$$P(X=0\mid p_U)=(1-p_U)^n=0.05,$$

$$p_U=1-0.05^{1/n}\approx3/n.$$

p_U는 오류 확률의 일측 상한(무차원), n은 독립 기회 수. 95%는 여기서 선택한 예시 신뢰수준이고 근사식은 위 식에서 유도된다. 설계 예시로 오류 0건에서 상한을 5% 아래로 내리려면 n≥59, 1% 아래면 n≥299의 독립 기회가 필요하다(수식 계산값, 실제 연구 표본·요구 기준 아님). 반복 관측이 참가자·시나리오에 묶이면 이 단순 이항 상한을 그대로 쓰지 않는다. 예를 들어 독립 참가자의 사전 정의된 핵심 과제 블록에서 한 번이라도 치명 오류가 있었는지를 참가자 수준 이항 결과로 분석할 수 있는데, 이는 과제당 위험이 아니라 해당 블록에서 오류를 경험할 참가자 비율의 상한이다.

0건은 출시를 고려하기 위한 필요 조건일 수 있어도 실제 오류 확률이 0임을 증명하지 않는다. 시험 표본·신뢰구간이 충분하지 않으면 PASS가 아니라 미검증이다.

## 10. 판정 계약·기각 기준

### 10.1 규격과 사용자 수행의 이중 관문

[프로젝트 제안] 아래 판정 계약은 외부 표준의 일반 사용자 성공률 규정을 인용한 것이 아니다. 대비 목표 외의 수치·판정 조건은 TAKT 후보로 사전 합의해야 한다. 현재 대조 팔 및 사용자 데이터가 없어 정량 성공률·시간 허용 한계를 확정하지 않는다.

| 관문 | 합격 조건(후보) | 기각/미검증 |
|---|---|---|
| G0 의미 보존 | 모든 핵심 상태가 색 없이도 명시적으로 식별 가능한 부호를 가짐; 상태 사전/범례 일치 | 색 이름에만 의존하거나 실제 의미/상태를 누락하면 기각 |
| G1 대비 | 일반 크기의 중요 요소 4.5:1, 큰 요소 3:1, 고대비 UI 7:1 목표. 모든 필수 검수 조건에서 적용 | 기준 미달·가림·읽을 수 없는 글자/형태는 기각 또는 수정 후 재시험 |
| G2 의미 혼동 | 실제 CVD 참가자 확인 시험에서 사전 정의한 치명 혼동이 관측되지 않고 상한이 허용 위험 이내 | 치명 혼동 1건이라도 관측되면 이 버전 기각·원인 수정. 표본 부족으로 상한 불충분하면 미검증 |
| G3 정확도 | A 대비 B의 오류 감소 또는 사전에 정의한 정확도 개선폭 충족 | 개선 불명확하면 추가 평가 또는 미검증 |
| G4 기한 내 조치 | 절대 기한 내 성공률 목표와 기준 팔 대비 비열등/개선 조건 충족 | 정상 상태 잘못 조치, 경보 누락, 시간 초과를 숨기면 기각 |
| G5 집단·환경별 | 사전 정의된 CVD 하위 집단 및 고밀도/움직임 핵심 조건의 개별 관문 통과 | 전체 평균으로 특정 유형의 실패를 가리지 않음; 하위 집단 미모집은 미검증 |
| G6 회귀 | 경보 목록, 확대/축소, 화면 밖, 고대비, 실제 지도 편집에서도 동등한 중요 정보 유지 | 기존 통과 시나리오에서 치명 오류가 새로 생기면 기각 |

대비 기준의 출처: https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html. 색 비의존 및 실제 사용자 참여 근거: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://www.w3.org/WAI/test-evaluate/involving-users/. 나머지는 프로젝트 위험 판정 정책이며 수치를 외부 표준이라고 표시하지 않는다.

### 10.2 정량 판정 식의 예

P_B와 P_A는 각 팔의 기한 내 정확 완료율, E_B와 E_A는 치명 혼동률. δ_S는 허용 성공률 저하, δ_E는 요구 오류 개선폭, ε는 허용 치명 오류 위험, S_min은 최소 성공률이다. 모두 비율 단위이고 실험 전에 지정한다. CI_L, CI_U는 사전 지정한 신뢰구간의 하·상한이다.

$$CI_L(P_B-P_A)\geq-\delta_S,\quad CI_L(P_B)\geq S_{min}$$

$$CI_U(E_B)\leq\varepsilon,\quad CI_U(E_B-E_A)\leq-\delta_E$$

치명 혼동 0건이라는 G2 관측 게이트는 별도로 적용한다. A의 치명 오류가 이미 0건이면 δ_E>0의 개선 조건을 충족할 수 없으므로 사전 등록 시 그 경우의 비열등/절대 위험 기준을 정의한다. 결과를 본 후 임계값을 조정하지 않는다. 실제 숫자 δ_S, δ_E, ε, S_min: not found(제품 책임자 판정값 미제공). 신뢰구간만 넓어서 통과 여부를 알 수 없을 때에는 FAIL과 INCONCLUSIVE를 구분하며, 둘 모두 출시 승인으로 해석하지 않는다.

### 10.3 채택 순서

- P0: 의미 사전 및 데이터-표시 분리. 정상/고장/자재 대기/출구 막힘/긴급/확인/해제의 위험 쌍을 명시한다.
- P0: 색 없는 정적 화면에서도 상태를 구별하는 기본 부호와 대비 목표를 구현한다.
- P0: 실제 사용자 형성 평가와 치명 오류 수정. 지도 확대 단계마다 경보 목록으로 우회 가능하게 만든다.
- P1: 고밀도, 지도 편집, 이동 차량, NPC, 계약 이벤트를 포함한 무작위 확인 시험과 팔별 행렬.
- P1: 고대비·색 지정·모션 설정과 최종 프레임 회귀시험.
- P2: 사용자 선호 및 실제 미션 비용, 전략·몰입에 대한 장기 비교. 핵심 혼동 판정이 개선되지 않았으면 색상 미학이나 선호로 대체하지 않는다.

구현과 검증은 제안이며 실제 코드 수정/실행은 하지 않았다.

## 11. 재현 가능한 구현 검사 예시

[프로젝트 제안] sRGB 대비 계산기의 최소 테스트를 아래 의사 코드와 공개 ACT 예제로 만든다. 수식 출처: https://www.w3.org/TR/WCAG22/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio ; https://www.w3.org/WAI/standards-guidelines/act/rules/afw4f7/

    function lin(c8):
        s = c8 / 255
        if s <= 0.04045:
            return s / 12.92
        return ((s + 0.055) / 1.055) ^ 2.4

    function luminance(rgb):
        return 0.2126 * lin(rgb.r) + 0.7152 * lin(rgb.g) + 0.0722 * lin(rgb.b)

    function contrast(fg, bg):
        a = luminance(fg)
        b = luminance(bg)
        return (max(a,b) + 0.05) / (min(a,b) + 0.05)

    assert contrast(black, white) == 21
    assert contrast(gray777, white) < 4.5

    for each required element and declared background in regression_suite:
        assert meaning_available_without_hue(element)
        assert contrast(element.effective_foreground, background) >= required_target
        assert critical_element_is_not_hidden(element, rendered_frame)
        assert alarm_action_link_matches_state_dictionary(element)

마지막 세 검사는 자동 함수만으로 의미를 완전히 판정한다는 뜻이 아니다. 의미의 실제 인식은 사용자 시험, 가시성은 화면 검사와 렌더 데이터, 행동 연결은 엔진 상태와 UI 데이터 계약으로 검증한다. ACT는 HTML 조건에서 만들어진 규칙이고 그 통과 자체가 모든 배경에서 가독성을 보장하지 않는다고 설명한다. https://www.w3.org/WAI/standards-guidelines/act/rules/afw4f7/

접근성 버전 회귀 산출물: 상태 사전 diff, 팔레트·아이콘별 원본/모사 캡처, 요소별 대비 최소값, 실패 프레임 목록, 실제 사용자 행렬(전체/집단/위험 쌍), 통계 요약, 판정 근거. 사용자에게 의미를 숨기지 않고 물리 모델과 게임 디자인을 독립적으로 바꾸도록 구성한다.

## 12. 확인되지 않은 사항 및 한계

| 항목 | 결과 |
|---|---|
| TAKT 현재 실제 화면·렌더러·상태 코드·팔레트 | not found |
| 고밀도 공장/물류 게임에서 CVD 실제 참여자 무작위 A/B 식별·조치 공개 원시 데이터 | not found |
| B의 보편적인 정확도 개선폭·반응시간 단축폭 | not found |
| 실제 공장별 상태 색의 의미, 설비 제조사별 경보 매핑, IEC 60073 세부 규정의 공개 전문 | not found |
| 이동 맵에 최적인 아이콘 크기, 글자 크기, 도형 개수, 한 화면당 허용 경보 수 | not found |
| 실제 색각 유형별·숙련도별 표본 수 산정에 쓸 TAKT 효과크기 | not found |
| 모든 색각 특성과 실제 사용 환경을 포괄하는 단일 팔레트 | not found |
| OSF 보충자료 파일별 가용성 및 개별 참가자 원시 응답 포함 여부 | not found (논문이 공개 주소와 집계 자료를 명시) |
| 제품 출시의 통계적 허용 위험 및 마감 초 | not found (판정 계약 필요) |
| 실제 게임 성능 및 WCAG/Xbox 전체 적합성 시험 결과 | not found |

일부 자료의 공개 초록만 확인한 점, 논문 PDF 스크린샷 조회 및 OSF 파일별 열람에 실패한 점을 명시한다. 이 보고서의 결론은 규범·직접 관측·도메인 전이 추론을 구분한다. 웹 접근성 기준을 충족하더라도 동적 지도 과제 수행을 보증하는 것은 아니고, 정적 지도와 항공관제 연구의 결과도 공장 게임의 직접 효과크기로 간주하지 않았다.

## 13. 최종 권고와 근거 URL 대응표

| ID | 채택 권고 / 판정 | 근거 URL(원문 전체) | 근거 유형 |
|---|---|---|---|
| R01 | 모든 핵심 상태의 색 전용 표현 금지; 기본 도형/문자 중복 부호 | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/ | 웹 규범·게임 지침 |
| R02 | 설비 운전, 재고, 경보 심각도, 확인/해제를 독립 상태로 구성; 정의된 조치와 연결 | https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm ; https://webstore.iec.ch/en/publication/587 | 산업 지침 및 프로젝트 전이 |
| R03 | 일반 크기 중요 요소 4.5:1, 큰 요소 3:1, 고대비 모드 7:1을 검수 목표로 삼음 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html ; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html ; https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html | 지침 수치 및 규범 범위 구별 |
| R04 | sRGB 선형화·상대휘도 대비 계산기를 구현하고 배경·줌·테마별 최소 대비를 검사 | https://www.w3.org/TR/WCAG22/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://www.w3.org/WAI/standards-guidelines/act/rules/afw4f7/ | 규범 수식·게임 지침·시험 자산 |
| R05 | 색을 고정 부호의 보조로 사용, 사용자 색상 선택 제공; 전체 화면 필터 단독 불충분 | https://learn.microsoft.com/en-us/gaming/game-publishing/concepts/metadata-accessibility ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://doi.org/10.1111/0004-5608.00043 | 게임 기준·실험 |
| R06 | 탐지, 식별, 분류, 조치, 확인을 과제별 분리하고 결정 시점 정보를 제공 | https://www.faa.gov/data_research/research/med_humanfacs/oamtechreports/2000s/2006/200606 ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/109 | 산업 과제·게임 지침에서 전이 |
| R07 | 우선순위 경보 목록, 지도 밖 접근, 가림 방지와 확대 단계별 의미 보존 | https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 | 산업·게임 지침에서 전이 |
| R08 | 점멸 없는 기본 상태 표현 및 모션 감소 설정에서도 의미 유지 | https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 | 웹·게임 지침 |
| R09 | CVD 모사·무채색·대비 회귀시험을 초기 검수로 사용 | https://colororacle.org/ ; https://learn.microsoft.com/en-us/microsoft-edge/devtools/accessibility/emulate-vision-deficiencies ; https://doi.org/10.1109/TVCG.2009.113 ; https://www.w3.org/WAI/standards-guidelines/act/rules/afw4f7/ | 공개 도구·모사 모델·시험 |
| R10 | 실제 CVD 사용자를 유형별 모집하고 정상 사용자 필터 결과와 분리 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://www.w3.org/WAI/test-evaluate/involving-users/ ; https://chrisbryan.github.io/assets/pdf/jiang2026hueman.pdf ; https://osf.io/ymucn/ | 게임·웹 지침과 실제/모사 비교 연구 |
| R11 | A 색 전용 vs B 색+아이콘+문자 무작위 쌍비교; C 무채색 및 D 팔레트 보조 팔 | https://pubmed.ncbi.nlm.nih.gov/15312032/ ; https://pubmed.ncbi.nlm.nih.gov/3264900/ ; https://pubmed.ncbi.nlm.nih.gov/27779950/ ; https://doi.org/10.1111/0004-5608.00043 ; https://www.nist.gov/programs-projects/usability-testing | 관련 과제 실험을 이용한 본 제품용 시험 제안 |
| R12 | 행별 혼동행렬, 치명 방향 오류율, 무응답, 기한 내 완료와 RT를 별도 보고 | https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html ; https://www.nist.gov/programs-projects/usability-testing ; https://doi.org/10.6028/NIST.IR.7741 | 지표 관례·사용성 측정 |
| R13 | 실제 CVD 확인 시험에서 치명 혼동이 남으면 기각; 0건이어도 불확실성 평가 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://doi.org/10.1001/jama.1983.03330370053031 | 프로젝트 판정 정책·통계 근거 |
| R14 | 만족·비용·계약 성공률은 별도 지표; 빠른 평균이나 선호로 핵심 오류 상쇄 금지 | https://carleton.ca/scs/research/scs-technical-reports/technical-reports-2017/tr-17-03-exploring-the-impact-of-colour-blindness-on-computer-game-performance/ ; https://www.nist.gov/programs-projects/usability-testing ; https://opg.optica.org/josaa/abstract.cfm?uri=josaa-42-5-B365 | 게임 관측·사용성 측정 및 프로젝트 판정 |
| R15 | WCAG의 웹 적용 범위, XAG의 모범 사례 및 Section 508의 적용 범위를 구분하고 게임 전체 인증을 주장하지 않음 | https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/guidelines ; https://www.section508.gov/create/making-color-usage-accessible/ | 규범의 적용 범위 |

