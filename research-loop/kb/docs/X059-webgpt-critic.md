---
id: X059-webgpt-critic
question_id: X059
domain: game-design
source: webgpt-critic
title: 색상에 의존하지 않는 상태판
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #36 — 상태판 색상만으로 설비 정상·주의·위험을 전달할 때 발생하는 접근성 문제를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X059 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X059 반증 보고서 — 색을 없애고 아이콘을 더해도 고밀도 공장 맵이 실패하는 조건

- 조사일: 2026-11-29 (한국 시간)
- 대상: TAKT 유형의 편집형 공장·물류 지도. 설비 상태, 재고, 경보, 계약, 진행도, NPC 및 이동 차량이 동시에 표시되는 상황.
- 비교 기준: 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X059/webgpt.md (읽은 원문 blob SHA: 9a9acb3c4b9a58e400459b687cbd9384edb184e1).
- 방법: Deep Research 미사용. GitHub 플러그인으로 일반 보고서 원문과 출처 목록을 확인한 다음 일반 웹 검색으로 반례, 무효 결과, 과제별 상호작용, 경보 희귀성, 시각 혼잡, 사용자 학습, 색각 모사 검증, 접근성 자동 검사의 한계를 찾았다. 기준의 정확한 적용 범위를 확인하기 위해 필수 시드 출처는 재사용했다. 그 외에는 기존 보고서에 없던 원 연구를 우선하였다.
- 가정: 실제 TAKT 화면, 상태 enum, 배포 기기, 사용자별 색각 자료, 실제 경보 빈도와 플레이 로그는 제공되지 않았다. 아래 화면 예·위험 쌍·시험 수치 예시는 설계 가정 또는 수학적 반례이며 실측값이 아니다. 사용자가 색을 안정적으로 구별하지 못하되 다른 시각 단서를 활용할 수 있는 경우를 주로 다룬다. 전맹·청각 장애까지의 게임 전체 적합성 평가는 별도다.

## 0. 결론: 접근성 요구를 낮추지 말고, 해법의 효능을 의심하라

기존 보고서의 핵심인 '중요한 상태를 색에만 의존하게 하지 말라'는 결론을 뒤집을 증거는 발견되지 않았다. 그러나 다음의 더 강한 주장은 각각 반례가 있거나 직접 증거가 부족하다.

| 낙관적 주장 | 반대 증거 / 반증 가능 조건 | 이번 판정 |
|---|---|---|
| 색과 모양을 함께 쓰면 항상 정확도와 속도가 개선된다 | 산점도 평균 비교에서 중복 부호의 유의한 이점 없음; 공정제어 식별 RT에서도 부호 방식의 효과 없음. https://doi.org/10.1109/TVCG.2013.183 ; https://doi.org/10.1177/001872089003200303 | 보편 명제 기각 |
| 대비가 높으면 경보의 의미도 분명하다 | W3C는 특정 색을 알아야 한다면 대비와 무관하게 추가 지표가 필요하다고 명시한다. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color | 대비와 의미를 별도 검사 |
| 도형의 수를 늘리면 더 많은 상태를 더 잘 구별한다 | 범주 수 및 색-형태 조합에 따라 중복 효과가 달라짐. 주변시 혼잡은 단순 크기·대비 증가로 해결되지 않을 수 있음. https://arxiv.org/html/2602.06792v1 ; https://doi.org/10.1038/nn.2187 | 과밀 화면에서 실험 필요 |
| 모든 경보를 뚜렷이 만들면 중요한 경보도 놓치지 않는다 | 희귀 표적 누락과 분할 주의의 실패, 산업 경보 폭주 사례. https://doi.org/10.1038/435439a ; https://doi.org/10.1068/p281059 ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm | 경보 발견·진단·조치를 분리해 검증 |
| 색각 필터 통과는 실제 플레이어 통과다 | 모사 모델에 따라 실제 deutan과의 일치도가 다르며 XAG는 실제 참여자 대신 필터를 쓰지 말라고 한다. https://doi.org/10.2352/J.ImagingSci.Technol.2016.60.5.050409 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 | 개발용 결함 탐지와 제품 수용 판정 분리 |
| 색 전용 대비 중복 방식의 차이가 유의하지 않으면 동등하다 | 무효 가설을 기각하지 못했다고 의미 있는 차이의 부재가 입증된 것은 아니다. https://doi.org/10.1177/1948550617697177 | 동등성/비열등성 한계와 신뢰구간 필요 |

**우리 사례의 결론:** 색+아이콘+짧은 문자를 기본 후보로 유지하되, 문자와 아이콘을 무한히 덧붙이는 설계는 기각 후보로 취급한다. 색을 제거한 상태에서의 독립적인 의미 전달, 실제 CVD 참가자의 위험 상태별 수행, 자연스러운 경보 빈도·폭주·이동·편집 중의 기한 내 조치를 따로 검증한다. 중복 방식이 평균적으로 빠르더라도 중요 경보를 정상으로 보거나 잘못된 설비를 조작하는 오류가 남으면 해당 버전을 기각한다. 직접적인 TAKT 검증 결과: not found.

## 1. 무엇을 반증할 수 있는가: 근거 층위와 검색 한계

[확립 — 규범] WCAG의 적용 범위 내 성공 기준과 정의. [확립 — 관측] 논문이 실제 시험한 조건에서 얻은 무효 또는 차이. [관행/지침] Xbox 및 산업·게임 접근성 권고. [논쟁/조건부] 결과가 서로 다른 과제로 옮겨질 때 성립하는 범위. [제안] TAKT의 검증 지표와 기각 계약. 이 등급을 구별한다. 관측된 무효 결과를 '모든 상황에서 효과가 없다'로, 관측된 긍정 결과를 '제품이 검증됐다'로 해석하지 않는다.

검색어 예: redundant encoding no benefit visual search, color shape coding process control identification, color vision deficiency simulation accuracy, rare targets visual search, icon semantic distance experience, change blindness dynamic events, alarm flooding, WCAG use of color luminance exception, equivalence tests. 기존 일반 보고서의 Olson/Brewer(1997), Cole/Macdonald(1988), Cole 등(2004), Mertens 등(1992), Gaska 등(2016), Napoli/Chiasson(2017), Aoki 등(2023), Mazur 등(2025), Jiang 등(2026)의 상세 결과는 반복하지 않는다. 해당 보고서 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X059/webgpt.md

검증 수준: W3C·Section508·Microsoft·HSE·IGDA 공식 HTML, CatPAW 저자 공개 HTML 전문, 여러 연구자 공개 PDF의 텍스트, 출판사/기관 공개 초록을 이용했다. 일부 PubMed/PMC 및 DOI의 직접 열기는 CAPTCHA·403·캐시 오류, 학술지 일부는 구독 제한이었다. Gleicher 2013, Nothelfer 2017, Simon-Liedtke/Farup 2016, Wolfe 2005의 공개 PDF는 텍스트를 열고 화면 스크린샷 조회도 시도했으나 모두 캐시 오류로 실패했다. 도표 이미지를 직접 확인했다거나 실험을 재현했다고 주장하지 않는다. CatPAW OSF 링크는 논문에서 확인했으나 403으로 파일별 확인에 실패했다. 직접적인 체계적 문헌고찰·메타분석의 완전성, 실제 공장 게임의 효과 크기, 원시 로그, 독립 재현 실험: not found. 검색 범위에서 발견되지 않았다는 의미이며 존재하지 않는다는 증명이 아니다.

## 2. 추가 원 연구: 중복 부호가 무효였거나 역효과 가능성을 보인 조건

### 2.1 가장 직접적인 무효 결과와 그 경계

| 연구(저자, 연도, 게재처) | 조건 및 보고 결과 | 반증 대상과 전이 한계 |
|---|---|---|
| Rebecca M. T. Jubis (1990), Human Factors 32(3):287–297, Coding Effects on Performance in a Process Control Task with Uniparameter and Multiparameter Displays | 두 실험: 온도 하나의 네 상태 또는 온도·유량이 아닌 **온도와 오일 레벨** 두 변수의 각각 두 상태. 색 단독과 색+형태가 검색 시간에서 형태 단독·부분 중복보다 유리했지만, 식별 과제의 RT에는 코딩 방식 효과가 없었다. 한 변수 조건이 두 변수보다 더 빠르고 정확했다. 출판사 초록 확인. | 공정제어에 가까운 직접 반례. 색을 더하거나 아이콘을 더해도 모든 수행 단계가 개선되지는 않음. 색각 집단별 결과, 표본 수, 절대 RT, 원자료: not found. https://doi.org/10.1177/001872089003200303 |
| Michael Gleicher, Michael Correll, Christine Nothelfer, Steven Franconeri (2013), IEEE Transactions on Visualization and Computer Graphics 19(12):2316–2325, Perception of Average Value in Multiclass Scatterplots | 집단별 산점도 평균 비교. 저자 원고 §7 결과: 실험 2g 중복 대비 색 단독 F(1,1917)=0.36, p=0.55; 2h 중복 대비 형태 단독 F(1,1917)=0.01, p=0.91. | 중복 부호 일반 권고의 실증적 무효 사례. 집합 평균 비교이므로 기계 1대의 위험 상태 판독은 아님. 자유도는 참가자 수가 아니다. 동등성 입증도 아님. https://doi.org/10.1109/TVCG.2013.183 ; https://visualthinking.psych.northwestern.edu/publications/GleicherCorellNothelferFranconeri_inpress.pdf |
| Russell Chun (2017), Visual Communication Quarterly 24(3):135–148, Redundant Encoding in Data Visualizations: Assessing Perceptual Accuracy and Speed | 위치, 길이, 각도, 면적으로 값을 표현하는 조건의 실험. 이미 정확한 부호에 동일 값을 추가하는 것이 판단의 속도·정확도를 개선하거나 악화시킨 증거를 보고하지 않았다. 출판사 초록 확인. | 중복 표시의 무효 범위는 수량 판단까지도 확장될 수 있다. 범주형 색각 실험은 아니다. 참가자별 수치, 신뢰구간, 재고 게임 전이 효과: not found. https://doi.org/10.1080/15551393.2017.1343153 |
| Karl F. van Orden, Joseph Divita, Matthew J. Shim (1993), Human Factors 35(2), Redundant Use of Luminance and Flashing with Shape and Color as Highlighting Codes in Symbolic Displays | 색·형태로 나뉜 기호 하위집단의 탐색. 휘도 2배 증가에서는 탐색 향상 비유의. 3 Hz 점멸에서는 평균 탐색시간 개선 48% 보고. 다른 실험에서 5배 휘도와 점멸을 별도 하위집단에 쓰면 각각 31%, 43% 개선. | 휘도를 조금 높였다고 행동 성능이 향상되지는 않음. 물리 휘도 배수는 WCAG 대비비와 다름. 이 연구는 점멸의 안전성을 평가하지 않으므로 해당 주파수를 게임에 적용할 근거 아님. 절대 RT·CVD 구성·개인별 로그 not found. https://doi.org/10.1177/001872089303500201 |

이 표의 의미는 색 단독으로 충분하다는 것이 아니다. 일반 사용자에게 색이 매우 구별되거나 기존 정보가 이미 정확하게 전달되는 경우에는 채널 추가가 증분 효과를 만들지 않을 수 있다는 것이다. 실제 CVD 사용자에게 독립적인 비색상 단서를 남겨야 하는 접근성 요구는 그대로 유지한다. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color

### 2.2 반대 방향의 결과도 존재한다: 재현 실패로 과장하지 말 것

Christine Nothelfer, Michael Gleicher, Steven Franconeri (2017), Journal of Experimental Psychology: Human Perception and Performance 43(9):1667–1676, Redundant encoding strengthens segmentation and grouping in visual displays of data는 밀집된 기호의 집합 분리(실험 1·2)와 그룹화(실험 3)에서 색+형태 조합의 긍정적 결과를 보고했다. 평균값 판단 연구의 무효 결과와는 과제가 다르다. 이는 2013년 결과가 잘못됐다는 직접 재현 실패가 아니며, 무엇을 보는지에 따라 효능이 바뀐다는 증거다. https://doi.org/10.1037/xhp0000314 ; https://pubmed.ncbi.nlm.nih.gov/28406684/

Chin Tseng, Arran Zeyu Wang, Ghulam Jilani Quadri, Danielle Albers Szafir (2026), CHI '26, article 1155, 1–18, Redundant is Not Redundant: Automating Efficient Categorical Palette Design Unifying Color & Shape Encodings with CatPAW는 네 온라인 실험을 통해 범주 조합의 효능을 평가했다. 실험 1의 분석 인원은 100명(105명 모집, 참여 확인 실패 5명 제외), 자기보고 정상 또는 교정 정상 시력이며 임상적으로 확인한 CVD 하위집단 실험은 아니다. 과제는 가장 상관관계가 강한 산점도 범주 찾기; 최대 응답 20초. 가장 큰 중복 이득은 5–8 범주에서 나타났고 2, 4, 9, 10 범주에서는 유의한 차이가 없었다(각 p=0.30, 0.32, 0.13, 0.09). 이 수치는 그 연구의 정확도 비교에만 해당한다. 흰 배경에서 제한된 도형·색을 조사했으며, 조합 상호작용도 관찰했다. https://doi.org/10.1145/3772318.3791244 ; https://arxiv.org/html/2602.06792v1 (실험 1, 논의·한계 절)

같은 연구진의 후속 Chin Tseng, Arran Zeyu Wang, Yunqi Li, Danielle Albers Szafir (2026), CatPAL: Task-Aware Learning for Categorical Palette Recommendation, IEEE VIS 2026 공개 프로그램 및 저자 원고에서는 산점도의 일곱 과제를 대상으로 과제에 따른 팔레트 성능 변화를 평가했다. 서로 다른 과제에 같은 범주 팔레트 순위를 적용하기 어렵다는 방향의 추가 증거다. 산점도 외 게임 데이터는 제공하지 않는다. https://arxiv.org/abs/2608.09108 ; https://portal.ieeevis.org/year/2026/program/content/26d75a15-8497-4741-81d8-01c525ac8953/

[논쟁/조건부] '5–8개 상태가 최적'이라는 제품 규칙은 이 근거로 도출할 수 없다. 공장 맵에는 동일 대상의 여러 독립 상태, 가림, 선택 윤곽, 언어, 이동 객체 등이 있고, 정상 시력을 주로 시험한 산점도와 단서의 기능이 다르다. 더 많은 상태를 하나의 조합 아이콘에 밀어 넣기보다 사용자 과제별 필요한 축을 분리하고, CVD 사용자에게 적합한 단서 조합을 검증할 이유로만 활용한다.

**정확히 같은 공장 맵과 실제 CVD 참가자를 이용한 색 단독/형태+문자의 독립 재현 또는 반대 방향 효과를 재현한 논문: not found.** 긍정·무효 결과의 혼재를 보고하되 동일 실험의 재현 실패로 표시하지 않는다.

## 3. 실패 메커니즘: 상태를 보았어도 뜻을 모르고, 뜻을 알아도 제때 조치하지 못한다

### 3.1 상태 의미의 충돌과 잘못된 사실 표시

[프로젝트 반례] 엔진에서 설비가 작동 가능하나 자재 부족으로 새 배치를 시작하지 못하는 상태와 설비 자체 고장은 다르다. 이를 같은 적색 정지 표지로 통합하면 색+X+정지 문구의 세 단서가 있어도 서로 다른 대응을 선택할 수 없다. 마찬가지로 경보 '확인'과 실제 원인 '해소'가 같은 체크 표시라면 중복 채널은 오해를 세 번 전달한다. HSE의 실제 산업 경보 원칙은 적절한 평가/조치를 유도하고 응답을 정의할 것을 요구한다. https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

[제안] 상태를 동일한 조치라는 의미에서만 합칠 수 있도록, 의사결정 시점에 필요한 의미의 집합을 정의한다.

$$S_e(t)=(m_e(t),q_e(t),a_e(t),h_e(t),u_e(t))$$

$$\mathcal A^*(S_e(t),c_t)\subseteq \mathcal A$$

e: 대상 ID; t: 시뮬레이션 시간(틱/초, 단위 기록); m: 운전 상태; q: 품목별 가용재고; a: 활성 경보 종류/심각도; h: 확인·해제 상태; u: 시각/데이터 가용성; c_t: 플레이어가 알 수 있고 조작할 수 있는 문맥(계약, 권한, 자원 등); A: 행동 ID의 집합; A*: 해당 상태에서 허용되는 적절한 조치의 집합.

V(S,c,z)라는 화면 표시 함수가 중요한 두 상태를 같은 결정 정보로 매핑한다면 위험하다.

$$\mathcal A^*(s_1,c)\ne\mathcal A^*(s_2,c),\quad V(s_1,c,z)=V(s_2,c,z)$$

z: 확대·필터·가림 등 렌더 조건. 두 식이 동시에 참인 사례를 찾아야 한다. 이는 **표시 정보 부족 후보**이고, 다른 유효한 정보 경로가 실제 기한 내 제공되면 지도 단독 표현을 반드시 일대일 대응으로 만들 필요는 없다. 게임 내 동등하게 적절한 복수 행동을 하나의 정답으로 강제하지 않는다.

| 위험 의미 쌍(프로젝트 예) | 중복 부호 실패 예시 | 실제 결정 시 필요한 최소 정보 |
|---|---|---|
| 가동/자재 대기 | 두 상태 모두 톱니바퀴+설비 이름 | 작업 가능 여부, 필요한 품목과 가용량 |
| 자재 대기/고장 | 공통 느낌표와 공통 '정지' | 자재 조달인지 정비인지, 대상 ID |
| 자재 대기/출구 막힘 | 화살표 방향이 너무 작거나 좌우가 반전됨 | 입구 부족인지 하류 점유인지 |
| 긴급 경보 활성/확인 후 활성 | 체크로 덮어 고장 해소처럼 보임 | 활성 여부, 확인 여부, 대응 시한 |
| 확인/해제 | 사라짐만 표현 | 현재 원인, 해제 사실과 근거 |
| 정보 없음/정상 | 데이터 없음일 때 회색 기본값 | 갱신 시각, 미확인 문구, 실제 정상 여부 |
| 계약 지연 예상/이미 지연 | 동일 시간 아이콘 | 예측/현재 구별, 남은 시간 |
| NPC 이벤트/실제 경보 | 동일 반짝임·색·배지 | 사건 종류와 행동 우선순위 |

정확한 공장마다의 경보 의미와 상태 매핑, 제품 내 실제 의미 충돌 건수: not found. 위 상태는 제품 감사용 반례이며 구현 사실이 아니다.

### 3.2 아이콘의 뜻은 자연스럽게 학습된다는 가정이 틀릴 수 있다

Sarah J. Isherwood, Siné J. P. McDougall, Martin B. Curry (2007), Human Factors 49(3):465–476, Icon Identification in Context: The Changing Role of Icon Characteristics With User Experience는 30명에게 반복 아이콘 식별을 시켰다. 초기에는 의미 거리(그림과 기능의 연관성)가, 학습 이후에는 친숙성이 중요해졌다. 아이콘의 특성이 수행 변동의 최대 69%를 설명한 조건이 있었지만 모든 아이콘이나 모든 참가자에서의 비율은 아니다. https://doi.org/10.1518/001872007X200102

Siné McDougall, Sarah Isherwood (2009), Behavior Research Methods 41(2):325–336, What's in a name? The role of graphics, functions, and their interrelationships in icon identification도 초기 학습에서 의미 거리가 수행을 최대 55%까지 설명하고 이후 기능 친숙성이 더 중요해지는 결과를 보고했다. 이 연구는 아이콘 식별 규준을 보충자료로 제공한다고 명시한다. https://doi.org/10.3758/BRM.41.2.325 ; https://pubmed.ncbi.nlm.nih.gov/19363173/

[전이] 평소 '렌치=정비'가 익숙한 플레이어도, '렌치=수리 중'과 '렌치=정비 주문 가능'이라는 게임 내 두 기능을 처음 접하면 다른 의미로 해석할 수 있다. 희귀 경보 아이콘은 평소 자주 학습할 기회가 없다는 조건을 시험한다. 범례를 외운 개발자/숙련 플레이어만 검사하면 신규 플레이어의 실패를 숨긴다. 아이콘 구체성이 높아 보인다는 전문가 평가만으로 선택하지 말고, 교육 전·후·간격을 둔 재시험 및 처음 보는 맵에서의 전이를 측정한다. 실제 TAKT 아이콘별 친숙성 규준: not found.

### 3.3 혼잡(crowding): 고대비 아이콘도 주변 아이콘 때문에 읽히지 않는다

Denis G. Pelli, Katharine A. Tillman (2008), Nature Neuroscience 11:1129–1135, The uncrowded window of object recognition는 주변 물체 특징이 섞이는 시각 혼잡 연구를 종합하였다. 특정 조건에서 식별 한계는 대상 크기뿐 아니라 주시점에서의 이심도와 인접 물체 사이 간격에 좌우된다. https://doi.org/10.1038/nn.2187 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2772078/

설명용 Bouma 관계(근사):

$$d_{crit}\approx b\theta$$

d_crit: 필요한 물체 중심 간격(시각도, degree); θ: 주시점으로부터 이심도(degree); b: 조건에 따라 달라지는 무차원 계수. 이는 주변시의 실험적 관계이지 픽셀 간격 고정 규정이 아니다. Pelli의 2008년 Current Opinion in Neurobiology 18(4):445–451 설명에서는 임계 간격이 대략 이심도의 절반 정도라는 근사를 제시한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC3624758/

[프로젝트 가설] 넓은 판을 보면서 차량을 드래그하는 중 주변 설비의 고장 아이콘을 식별하는 상황에서는 글자 수나 배지 수를 늘려도 오히려 어느 설비의 표시인지 모호해질 수 있다. 겹침이 없는 확대 화면 시험과 별도로 축소 화면, 주시점 밖, 이웃 설비 유사 아이콘, 차량/NPC가 가리는 화면에서 평가한다. 적절한 시각도·픽셀·아이콘 간격의 TAKT 측정값: not found. 주변시 결과를 게임의 고정 최소 간격으로 그대로 적용하지 않는다.

### 3.4 희귀 경보와 경보 폭주라는 두 반대 극단

Jeremy M. Wolfe, Todd S. Horowitz, Naomi M. Kenner (2005), Nature 435:439–440, Rare items often missed in visual searches에서 인공 수하물 탐색 과제의 표적 출현율이 50%, 10%, 1%일 때 놓침 비율은 각각 7%, 16%, 30%였다. 1% 조건은 12명이 각 2,000회 시험을 하고 각 20회의 표적 출현을 경험하도록 설계하였다. 이는 공장 경보의 빈도나 놓침 확률이 아니라 해당 실험의 관측값이다. https://doi.org/10.1038/435439a ; https://search.bwh.harvard.edu/new/pubs/WolfePrevalenceNature05.pdf

후속 연구 Failures of perception in the low-prevalence effect: Evidence from active and passive visual search (2015), Journal of Experimental Psychology: Human Perception and Performance의 공개 초록은 검색 종료를 참가자가 결정하지 않는 조건에서도 희귀 표적 놓침이 지속되고 직접 본 표적도 놓칠 수 있음을 보고한다. 저자명과 정확한 서지·조건별 수치는 여기서 추가 사용하지 않는다(직접 조회 전문 not found). https://pubmed.ncbi.nlm.nih.gov/25915073/ 

반대로 산업의 경보가 한꺼번에 쏟아지는 문제도 있다. HSE는 Milford Haven 정유공장 사고 전 장시간 경보가 쏟아졌다는 실패를 근거로, 모든 경보의 관련성과 정해진 응답, 충분한 조치 시간을 강조한다. 산업 사고에서의 인명·금전 효과를 게임에 옮기거나 동일 위험이라고 주장하지 않는다. https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

R. I. Thackray, R. M. Touchstone (1991), Ergonomics 34(8):1065–1081(1990 FAA 보고서 DOT/FAA/AM-90/3)은 64명의 2시간 모의 관제 모니터링에서 형태에 더한 색 단서의 효과가 화면 위치와 주과제 부하에 영향을 받았고 점멸의 탐지 이득은 더 안정적으로 관찰됐다고 보고하였다. 연구자도 점멸의 주의 방해 가능성을 고려하라고 했다. 이 결과는 1992년 색각 연구와 별개이며, 점멸을 기본값으로 권하는 근거가 아니다. https://doi.org/10.1080/00140139108964847 ; https://www.faa.gov/data_research/research/med_humanfacs/oamtechreports/1990s/1990/9003

[반례] 훈련 실험에서 매 두 번째 화면에 긴급 경보를 주면 플레이어는 긴급 경보를 찾는 일만 학습할 수 있다. 실제로 계약·경로·NPC를 조작하면서 드물게 경보가 발생할 때의 탐지율을 보장하지 않는다. 반대로 한 화면의 모든 정상 설비, 계약 이벤트, 진행 알림을 밝은 상태 표지로 만들면 우선순위 효과가 약해질 수 있다. 정확한 TAKT 자연 발생 빈도와 폭주 한계는 not found.

### 3.5 이동 맵의 시간 차원: 현재 프레임에서 보인다고 변화가 인지되지는 않는다

Daniel J. Simons, Daniel T. Levin (1997), Trends in Cognitive Sciences 1(7):261–267, Change blindness는 장면의 변화가 국소적인 변화 단서로 주의를 끌지 못하면 변화 탐지가 실패할 수 있는 연구를 종합했다. Daniel J. Simons, Christopher F. Chabris (1999), Perception 28(9):1059–1074, Gorillas in our midst: sustained inattentional blindness for dynamic events는 다른 과제를 수행하면서 동적 장면의 예상 밖 사건을 놓칠 수 있음을 보였다. https://doi.org/10.1016/S1364-6613(97)01080-2 ; https://doi.org/10.1068/p281059

[전이] 시뮬레이션 시계가 빠르게 흐를 때 정상→자재 대기→정상이 지도 한 구석에서 잠깐 바뀌고 사라지면, 각 프레임에서 대비가 통과해도 플레이어는 사건을 놓칠 수 있다. 현재 상태와 아직 확인하지 못한 과거 사건을 분리하며, 중요 상태가 사라져도 이력에서 원인·대상·현재 상태·조치 가능 여부에 접근할 수 있는 경로를 시험한다. 장기 이력에 남기는 것이 이미 해소된 사건을 활성 경보로 오인하게 해서는 안 된다. 실제 상태 표시가 유지되어야 할 시간, 실제 플레이어의 시선 분포: not found.

## 4. 규격을 잘못 읽으면 대비를 충족하고도 실패한다

### 4.1 기준의 적용 범위와 흔한 오용

| 원전 / 공개 지침 | 정확한 요구·권고 | 오용 방지 |
|---|---|---|
| W3C WCAG 2.2, 1.4.1 A | 정보를 색만으로 전달하지 않음. 상대휘도 차이가 3:1 이상이면 명도 차이가 추가 시각 단서로 인정될 수 있으나 특정 색의 정체를 알아야 하면 별도 단서 필요 | 빨강/초록이 3:1이라는 이유로 어떤 것이 고장인지 설명 없이 통과시키지 않는다. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color |
| W3C 1.4.3 AA | 일반 텍스트 4.5:1, 큰 텍스트 3:1(예외 적용 범위 있음) | 글자와 배경 대비와 상태 색 서로 간 대비는 다른 검사. CSS 문자 기준을 지도 스프라이트의 최소 크기 규칙으로 대체하지 않음. https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| W3C 1.4.11 AA | 의미에 필요한 UI 요소·그래픽의 인접색 대비 3:1, 규정상 예외 존재 | 모든 장식 픽셀에 동일 기준 적용할 필요 없음. 필수 부호의 형상이 식별되는지 별개 검사. https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html |
| Xbox XAG 102 | 중요한 일반 크기 텍스트/시각 요소 4.5:1, 큰 요소 3:1, 비활성 텍스트 3:1, 고대비 모드 UI 7:1 이상 권고; 비균일 배경에서 가장 낮은 대비 부분 고려 | WCAG와 동일 범위의 법적 의무라고 주장하지 않음. 큰 요소 정의와 실제 화면상 크기, 배경 전이를 확인. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 |
| Xbox XAG 103 | 여러 감각 채널, CVD 사용자의 중요 시각 단서 식별성 고려; 실제 플레이어 시험을 모사 필터로 대체하지 않음 | 전 화면 변환·프리셋·색각 옵션의 존재 여부로 판정 종료하지 않는다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| Section508.gov | 색 지각 없이 정보·ICT를 이용하고 충분한 대비를 제공하도록 안내 | 미국 정부 ICT 맥락의 교육 자료를 모든 게임의 법적 인증으로 일반화하지 않음. https://www.section508.gov/create/making-color-usage-accessible/ |

규범 원문: https://www.w3.org/TR/WCAG22/ (2024-12-12 Recommendation). Xbox 지침 목록 시드 https://learn.microsoft.com/gaming/accessibility/guidelines 는 직접 접근 실패하여 https://learn.microsoft.com/en-us/xbox/accessibility/guidelines 로 확인했다. W3C는 웹 콘텐츠 지침이 모든 사용자 필요를 충족하는 것은 아니라고 명시하며, 평가 도구 안내도 자동 검사에 사람 판단이 필요하고 거짓·오해의 결과가 나올 수 있음을 설명한다. https://www.w3.org/WAI/test-evaluate/tools/selecting/

특정 UI가 모든 WCAG 또는 Xbox 기준에 적합하다는 증거: not found. 아래 대비 계산은 기술 검사이지 사용자 접근성 인증이 아니다.

### 4.2 수식이 놓치는 것: 색 간 대비, 배경 대비, 물리 휘도

WCAG의 sRGB 상대휘도 산식(정규화된 코드값 R_s, G_s, B_s ∈[0,1], 8비트 채널은 255로 나눈다):

$$g(x)=\begin{cases}x/12.92 & x\le0.04045\\ ((x+0.055)/1.055)^{2.4}&x>0.04045\end{cases}$$

$$L=0.2126g(R_s)+0.7152g(G_s)+0.0722g(B_s)$$

$$CR(A,B)=\frac{\max(L_A,L_B)+0.05}{\min(L_A,L_B)+0.05}$$

L은 정규화 상대휘도(무차원), CR은 무차원 비(1:1~21:1). 물리 디스플레이 휘도(cd/m²) 자체나 CVD 개인별 색 식별률이 아니다. 식과 적용 정의: https://www.w3.org/TR/WCAG22/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio

**수학적 반례 1**: 중립 배경의 L=0.00, 상태 A 및 B의 L=0.25, 0.26이라 하자(가상의 sRGB 상대휘도). 배경 대비는 각각 6.0:1, 6.2:1로 일반 크기 요소의 XAG 목표를 넘는다. 그러나 A/B 사이 대비는 0.31/0.30≈1.033:1이다. 두 상태가 색 이름으로만 구별된다면 배경 대비 검사 통과로 상태를 구별할 수 있음을 보증하지 않는다. 동일한 두 상태 아이콘이 같은 명도와 모양으로 표현되는 경우는 더 직접적인 반례다.

**수학적 반례 2**: A와 B의 L=0.10, 0.60이라면 색 사이 대비는 0.65/0.15≈4.33:1이다. 하지만 B가 흰 배경(L=1) 위에 있으면 B/배경은 1.05/0.65≈1.62:1이다. 상태 상호 대비가 충족돼도 화면에서 한 상태가 잘 보이지 않는다.

**수학적 반례 3**: 의미 글자의 정상 전경/배경 L이 1/0이면 대비 21:1이다. 선형 공간에서 흰색 글자를 검정 배경과 불투명도 α=0.2로 단순 혼합한다고 가정하면 전경 합성 L'=0.2, 대비 5:1. α=0.1이면 3:1이다. 이는 반투명·모션·스케일 변화 후의 중요한 픽셀이 원래 색 토큰과 다를 수 있음을 설명하기 위한 가상 계산이며 실제 게임 엔진의 합성 방식은 확인하지 않았다. 소스 오버 알파 합성의 규격: https://www.w3.org/TR/compositing-1/#simplealphacompositing . 실제 색 공간, 톤매핑, HDR, 후처리, 글자 가장자리 보간은 엔진·기기에 따라 계측한다.

[제안] 필요한 표식의 대비를 선언한 배경과 렌더 상태 집합 D에서 측정한다.

$$CR_{min}(e)=\min_{d\in D_e}CR(F_{e,d},B_{e,d})$$

F, B: 해당 조건의 실효 전경과 인접 배경 색; D_e: 줌, 카메라, 테마, 효과·선택 상태, 레이어 및 실제 나타날 수 있는 배경 조합의 집합. 단, 가장자리의 모든 보간 픽셀을 독립적인 전경으로 간주해 공식 WCAG 검사와 혼동하지 않는다. 규격의 색 정의를 따른 검사와 실제 최종 화면의 가독성 스트레스 검사를 분리한다. 물체가 다른 물체에 완전히 가린 조건은 CR 값이 정의돼도 탐지 불가일 수 있으므로 별도 가시성 실패로 센다.

### 4.3 점멸을 '효과적인 중복'이라고 착각하는 위험

2.1의 van Orden 연구, 3.4의 Thackray 연구는 점멸이 탐색을 빠르게 할 수 있다는 조건부 결과를 보고하였다. 반면 WCAG 2.3.1 및 Xbox XAG 118의 광과민성 관련 요구·권고를 확인하고 적용해야 한다. 속도 개선 관측은 안전성 시험이 아니다. https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118

[제안] 본 실험의 기본 팔에는 반복 점멸을 도입하지 않는다. 움직임 없는 외곽선·경보 목록·문구로 우선 해결하고, 별도의 모션/감각 채널을 시험할 때에는 해당 안전 기준 및 끄기 기능을 독립 검수한다. 색 외 단서 제공이라는 요구가 점멸 강제를 의미하지 않는다.

## 5. 색각 모사 및 보정 필터의 무효 결과와 알려진 오용

### 5.1 모사 모델은 서로 같지 않다

Joschua Thomas Simon-Liedtke, Ivar Farup (2016), Journal of Imaging Science and Technology 60(5):050409, Using a Behavioral Match-to-Sample Method to Evaluate Color Vision Deficiency Simulation Methods는 정답색을 선택하는 match-to-sample 과제의 정확도 및 응답시간으로 여러 모사 모델을 비교했다. deutan CVD를 재현하는 데 Brettel 방식이 Kotera 방식보다 더 정확한 것으로 평가했다. 모사 모델 간 차이가 있고 일부 정도만 모사된다는 결과다. https://doi.org/10.2352/J.ImagingSci.Technol.2016.60.5.050409 ; https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/cic/24/1/art00018

Xiaojie Zhao, Boyang Fu, Zhenxing Li, Chengya Lu, Qi Dai (2025), Optics Communications 587:131961, Evaluating the accuracy of color vision deficiency simulation: Methodologies and a comparative analysis of current models는 기존 모사 모델의 정확도를 엄밀히 검증하기 어렵다는 문제를 다룬다. 출판사 검색 결과의 초록/소개를 확인했으며 직접 열기는 403이었다. 상세 모델별 순위·수치, 개별 색각 유형 검증 범위: not found. 이 논문을 특정 모델 우월성의 근거로 쓰지 않는다. https://doi.org/10.1016/j.optcom.2025.131961

### 5.2 보정과 모사는 서로 다른 개념이다

Leticia Álvaro, João M. M. Linhares, Monika A. Formankiewicz, Sarah J. Waugh (2022), Scientific Reports 12:11140, Coloured filters can simulate colour deficiency in normal vision but cannot compensate for congenital colour vision deficiency. 정상 색각 20명, CVD 16명이 포함된 연구에서 Variantor를 쓴 정상 색각 참가자는 색각 결핍과 비슷한 수행 저하를 보인 반면, EnChroma 보정 필터는 실제 CVD 참가자에서 시험한 과제들에 유의한 수행 향상을 보이지 않았다. 일부 결과는 CVD 어린이 8명, 성인 하위표본 6명에서 반복 확인되었다. 시험은 색 판별·이름·색 분류 등을 포함했다. https://doi.org/10.1038/s41598-022-13877-9 ; https://pubmed.ncbi.nlm.nih.gov/35778454/

이는 광학 노치 필터에 대한 실험이며 게임의 모든 디지털 리컬러링을 부정하는 결과가 아니다. 다만 시각 경험 변화와 객관적인 과제 성공이 동일하지 않다는 반례다. 보정 필터 광고·사용자 느낌·일부 색 분리 개선을 실제 공장 조치 성공률로 간주하지 않는다.

IGDA Game Accessibility SIG의 공개 지침은 전 화면에 보편적인 색각 보정 필터를 적용하는 방식에 반대한다. 한 색 충돌을 고치며 다른 충돌을 만들고 이미 잘 구별되던 색을 변형할 수 있다고 설명한다. 이는 전문가 단체 권고이지 정량 무작위 실험 결과는 아니다. https://igda-gasig.org/how/platform-level-accessibility-recommendations/do-not-implement-colorblind-filters/

[제안] 디자이너용 CVD 모사 필터는 결함을 찾는 검사 경로, 플레이어의 UI 색 조정은 개인별 설정 경로, 실제 CVD 참가자의 수행은 검증 경로로 분리한다. 프로탄·듀탄·트리탄 등의 서로 다른 색각 특성과 다양한 정도를 한 가지 녹색 변환으로 대표하지 않는다. Xbox 문서 자체가 모사 필터는 내부 검수이며 실제 플레이어 평가의 대체재가 아니라고 명시한다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## 6. 새로 추가할 계측: 평균 정확도에 숨는 실패를 끄집어낸다

다음은 본 프로젝트의 수학적 정의 및 가상 반례다. 실험 결과가 아니며 소프트웨어에서 검증할 때 단위·분모·분석 집단을 고정한다. 일반 보고서의 혼동행렬 및 로그 설계를 보완하되 그대로 반복하지 않는다.

### 6.1 방향성 혼동행렬 및 가중 합계의 함정

$$C_{ij}^{(a,g,d)}=\sum_{k\in K_{a,g,d}}\mathbf1[y_k=i\land \hat y_k=j]$$

a: 실험 팔; g: 색각 및 숙련 집단; d: 표시 조건/밀도; k: 해당 층의 사전 정의된 시험 기회; y: 표시 시점의 정답 상태; ŷ: 최초 응답 상태. 둘 다 범주 ID. 상태 외에 '다른 대상', '무응답/시간초과'를 별도 열로 두며 잘못 고른 대상이 나중에 수정되더라도 최초 응답 행렬을 보존한다. C의 단위는 건; 행별 분모 n_i=Σ_j C_ij; n_i=0이면 행별 비율은 not found/평가 불가로 둔다.

$$p_{ij}=C_{ij}/n_i,\qquad E_{crit}=\frac{\sum_{(i,j)\in H}C_{ij}}{\sum_{i\in I_H}n_i}$$

H: 사전에 지정한 치명 혼동 방향의 집합; I_H: H의 정답 행에 해당하는 상태 집합(중복 없는 행); E_crit: 해당 위험 상태 기회에 대한 치명 오류율. 위험 방향 i→j와 j→i를 구분한다. 특히 '긴급→정상'과 '정상→긴급'의 손해와 분모가 다르므로 각각 별도 보고한다. 한 응답은 한 행/열에 귀속시키며 여러 경보를 포함한 시험은 사건 단위의 별도 규칙을 둔다.

| 가상의 100회 결과 | 정상이라고 응답 | 긴급이라고 응답 | 행 합 |
|---|---:|---:|---:|
| 실제 정상 | 99 | 0 | 99 |
| 실제 긴급 | 1 | 0 | 1 |

정확도=99/100=99%, 긴급 누락률=1/1=100%. 경보가 한 번도 발생하지 않는 시험에서 100%를 얻는 것은 긴급 인식 성능의 증거가 아니다. 동일 가중 평균 정확도만 높이려는 튜닝은 드물고 중요한 실패를 가릴 수 있다. 희귀 탐색 결과의 근거: https://doi.org/10.1038/435439a

$$Acc_{macro}=\frac1{J}\sum_{i:n_i>0}p_{ii}$$

J: 관측 가능한 행 수. 보통의 총 정확도 Acc_micro=Σ_i C_ii/Σ_i n_i와 별개다. 관측하지 못한 필수 상태는 매크로 평균에서 조용히 삭제하지 말고 미검증을 표시한다. 치명 오류에 임의 가중치만 부여한 단일 점수로 출시를 승인하지 않는다.

### 6.2 희귀성의 표준화와 과다 반응

정답 경보 발생 여부를 Y∈{0,1}, 경보가 있다고 판단한 여부를 R∈{0,1}로 둔다.

$$H_{rate}=\frac{TP}{TP+FN},\quad F_{rate}=\frac{FP}{FP+TN},\quad PPV=\frac{TP}{TP+FP}$$

TP: 실제 경보를 발견한 기회; FN: 실제 경보 놓침(기한 초과 포함하도록 사전 규정); FP: 경보 없음에도 경보로 반응한 기회; TN: 경보 없음에 적절히 반응한 기회. 단위 건, 각 비율 무차원. 분모 0이면 not found. PPV는 양성 응답 중 실제 경보 비율로, 재현율과 다르다.

출현율 π=P(Y=1)가 알려졌을 때, 조건부 성능이 같다는 가정 아래의 표준화:

$$PPV(\pi)=\frac{\pi H_{rate}}{\pi H_{rate}+(1-\pi)F_{rate}}$$

이는 조건부 확률 정의에서 도출된다. 실제로 출현율이 H_rate와 F_rate 자체를 바꿀 수 있다는 점이 Wolfe 연구의 중요한 반증이다. 따라서 단순 가중치 변환만으로 자연 발생 조건에서의 성능을 추정하지 않는다. https://doi.org/10.1038/435439a

[수학 예시] H_rate=0.95, F_rate=0.05라는 가상의 고정 조건에서 π=0.5이면 PPV=0.95, π=0.01이면 PPV≈0.161. 같은 탐지율·오경보율이어도 실제 플레이어가 경험하는 경보의 신뢰성이 달라질 수 있다. 수치는 제안된 검증 예이지 실제 관측이나 권고 임계값이 아니다.

$$\lambda_{alarm}(w)=\frac{N_{alarm}(w)}{|w|}$$

w: 실제 시간 또는 시뮬레이션 시간 창(초/분을 명시); N_alarm: 고유 경보 사건 수(같은 사건의 UI 재렌더는 제외); λ: 사건/분 또는 사건/초. 출현율, 폭주 구간의 λ, 동시 활성 경보 수, 동일 대상 반복 경보를 별도 보고한다. 단일 전역 평균을 경보 폭주의 기준으로 오용하지 않는다. HSE 원칙: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

### 6.3 보였을 때와 실제 행동이 가능했을 때를 섞지 말 것

$$D_k=t^{wall}_{first\ correct,k}-t^{wall}_{event,k},\quad A_k=t^{wall}_{valid\ action,k}-t^{wall}_{event,k}$$

t_event: 엔진에서 사건이 조치 가능하게 발생한 단조 증가 현실시간(초), t_first correct: 최초 올바른 식별 시간, t_valid action: 사전 정의한 적절한 행동이 완료된 시간. 각각 D/A는 초. 시뮬레이션 틱과 사람 반응시간을 혼용하지 않는다. 최초 실제 화면 표시 t_visible(초)도 기록한다.

$$L_{ui,k}=t^{wall}_{visible,k}-t^{wall}_{event,k},\quad D_{visible,k}=t^{wall}_{first\ correct,k}-t^{wall}_{visible,k}$$

UI 표시 지연 L_ui와 보인 이후 식별 시간 D_visible을 분리한다. 사건이 끝까지 표시되지 않거나 식별되지 않으면 해당 시간을 유한값으로 임의 보간하지 않고 실패/우측 검열로 기록한다. 보인 사건만 분모로 한 성능을 전체 사건 성능처럼 제시하지 않는다.

기한 내 정확 식별 및 유효 조치 성공은 다음처럼 정의한다.

$$Y_{id,k}=\mathbf1[\hat y_k=y_k\land\hat e_k=e_k\land D_k\le T_{id,k}]$$

$$Y_{act,k}=\mathbf1[a_k\in\mathcal A_k^*\land\hat e_k=e_k\land A_k\le T_{act,k}]$$

$$P_{act}=\frac{\sum_{k=1}^NY_{act,k}}{N}$$

e: 대상 ID; a_k: 행동 ID; T_id/T_act: 각각 사전 규정한 실제 시간 마감(초); N: 배정된 모든 조치 기회(누락·무응답 포함). 잘못된 첫 조치 후 수정, 우연히 자가 해결된 사건, 조치 불가능한 사건은 별도 코드로 구별한다. 조치 가능 사건에 대한 분모를 사전에 정의하고 불가능한 사건에서 플레이어에게 불이익을 부과하지 않는다. 대응 시한은 실제 공정/게임 규칙을 근거로 확정해야 하며, 실제 TAKT 값: not found. 산업 경보의 응답 정의 및 충분한 조치 시간 근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

**속도 역전 가상 예시:** 팔 A의 10회에서 모두 성공하고 평균 성공 RT가 5초, 팔 B의 10회에서 5회만 성공하고 성공 RT가 2초라면, 성공 사례만 본 평균은 B가 빠르지만 전체 성공률은 100%→50%다. 실패를 빼고 RT를 평균 내지 말고, 성공과 실패를 모두 분모에 둔 '시간 t까지의 정확 응답 비율'을 함께 그린다.

$$F_a(t)=N_a^{-1}\sum_{k=1}^{N_a}\mathbf1[\text{정확한 완료 및 완료시간}\le t]$$

F_a(t): 누적 기한 내 성공률, t는 초. 실패·미응답의 기여는 0. 관찰 종료와 중도 이탈을 따로 공개한다. 지표 정의는 프로젝트 제안이다.

## 7. 반증 중심의 무작위 플레이어 실험

### 7.1 색 전용 대비 중복을 비교하되 반례를 식별할 팔을 추가

[프로젝트 제안] 개발용 정적 필터 테스트를 끝내고, 실제 CVD 또는 안정적인 색 구별에 어려움이 있는 참가자의 무작위 순서 교차 실험을 시행한다. 실제 참가자 검증 근거: https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://www.w3.org/WAI/test-evaluate/involving-users/

| 팔 | 표현 | 밝히려는 의문 |
|---|---|---|
| A | 기존 색 전용 | 비색 단서가 없을 때의 취약성. 시험용이며 출시 권고 아님 |
| B | 같은 색+독립 아이콘+짧은 상태 문자 | 핵심 후보 |
| C | B에서 색 제거, 동일 아이콘·문자·충분한 명도 대비 | 색이 없을 때 B의 의미가 독립적으로 남는지 |
| D | B에서 중요 대상만 즉시 노출하고 나머지는 단계적 제공; 고정 경보 목록 접근 유지 | 중복의 이익을 유지하면서 과밀 비용을 줄일 수 있는지 |
| E(보조) | 사용자 지정 색/팔레트만 변경, 비색 단서 B와 동일 | 색 조정 효과와 비색 단서 효과를 혼동하지 않기 위한 보조 비교 |

A와 B가 기본 확인 비교다. C와 D는 중복 해법 자체의 실패를 진단하기 위한 팔이다. A/B의 가시성·정보 내용·알림 빈도·엔진 판정·조작 가능 권한·시각적 배치 조건을 가능한 한 맞추고, 팔 B가 글자 때문에 면적이 증가하는 실제 비용은 기록한다. 문자만/아이콘만의 기여가 궁금하면 별도의 형성 평가로 분리한다. 팔 수 증가 때문에 실제 CVD 참가자의 모집·시험 시간이 부족하면 A/B를 먼저 수행하고 나머지는 미검증으로 기록한다. B가 제공하는 정보가 더 많아 보이지만 실은 정답을 직접 알려주는 경우를 방지하기 위해 모든 팔의 상태 정보 내용은 동일하도록 하고, 표현 방법만 바꾼다.

### 7.2 테스트 분포 자체를 공격한다

| 시험 층 | 실패를 드러내는 이유 | 로그·판정 |
|---|---|---|
| 정적 식별, 낮은 밀도 | 최소 의미를 읽지 못하는지 확인 | CVD 유형별 C 행렬 |
| 고밀도·줌 아웃·이웃 도형·부분 가림 | 아이콘/문자의 실제 분리 실패 | 최초 대상 오류, 거리/줌, 가시성 실패 |
| 드문 경보, 비경보 구간 포함 | 균형 시험이 놓침을 과소평가할 가능성 | π, TP/FN, FP/TN, 자연 분포 성공률 |
| 폭주·복수 설비 동시 이상 | 중요 경보가 다른 이벤트에 묻힘 | λ 및 경보 시한별 성공률 |
| 경로 편집·차량 드래그·NPC/계약 경쟁 중 | 분할 주의로 인해 잘 보이는 기호도 놓침 | 주과제와 경보 과제의 성능 모두 |
| 상태 전이·빠른 시뮬레이션·지도 밖 | 현재 프레임 평가의 누락 | 표시 지연, 미표시, 만료 전에 확인/조치 여부 |
| 교육 전후·처음 보는 아이콘·새 맵 | 학습·암기에 의한 긍정 편향 | 참가자별 경험 및 첫 사용 성능 |
| 선택/테마/사용자 색/로컬라이즈/무채색 | 설정 변경·언어 길이·선택 표시의 충돌 | 최악 조합 및 접근 가능한 대체 경로 |

희귀성: https://doi.org/10.1038/435439a ; 분할 주의: https://doi.org/10.1068/p281059 ; 학습: https://doi.org/10.1518/001872007X200102 ; 고밀도 혼잡: https://doi.org/10.1038/nn.2187 ; 경보 부하: https://doi.org/10.1080/00140139108964847 . 위 시험 조건은 이 연구를 TAKT에 전이하기 위한 제안이며 실증됐다는 뜻이 아니다.

형성 평가에서 확인된 실패를 수정하고, 새로운 참가자·새 지도·비공개 테스트 시드로 확인 평가를 실행한다. 동일 참가자에게 같은 사건 위치·시각을 그대로 반복해 기억 효과를 만들지 않도록 난도가 매칭된 다른 시나리오를 팔에 무작위 배정하고 순서를 균형화한다. 쉬운 상태와 위험 상태의 표본이 충분한 균형 블록, 실제 플레이 분포에 가까운 블록을 별도로 운용한다. 테스트 중단·힌트·연습 횟수도 동일 기준으로 기록한다.

### 7.3 유의하지 않다고 통과시키지 않는다

Daniël Lakens (2017), Social Psychological and Personality Science 8(4):355–362, Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses는 유의하지 않은 결과로 의미 있는 효과의 부재를 선언하는 오용과 TOST를 다룬다. https://doi.org/10.1177/1948550617697177

[제안] 효과량 Δ=P_B−P_A(기한 내 성공률 차, 비율 또는 pp)와 오류 차 Δ_E=E_B−E_A를 사전에 주요 지표로 정한다. 임계 δ>0을 의미 있는 효과의 최소 차이로 정하고, B가 A보다 열등하지 않다는 질문의 경우:

$$H_0:\Delta\le-\delta,\qquad H_1:\Delta>-\delta$$

한쪽 신뢰하한이 −δ를 넘는지 판정한다. 동등성 질문은 다음 두 무효가설을 모두 기각해야 한다.

$$H_{01}:\Delta\le-\delta,\qquad H_{02}:\Delta\ge\delta$$

대칭 한계와 동일한 한쪽 검정 유의수준 α라는 조건에서 TOST의 대응 100(1−2α)% 양측 신뢰구간 전체가 (−δ,δ)에 포함되어야 한다. 기준 차이와 α는 사전에 등록한다. δ가 너무 넓으면 위험하게 나쁜 버전도 통과할 수 있으며, 이 수식만으로 치명 혼동의 허용 여부를 정하지 않는다. 실제 CVD 집단별 허용 δ, 검정력 산정을 위한 분산·효과크기: not found.

반복 시험에서 참가자와 시나리오를 독립 클릭 수로 대체하지 않는다. 참가자별 B−A 차이, 시나리오·순서 효과를 분석하고 참가자/시나리오 군집을 반영한 신뢰구간을 보고한다. 미모집 색각 집단을 전체 평균 통과로 대체하지 않는다. 시간 초과·중도 이탈은 원인과 분모를 표시한다. 실제 사용자에게 공개되는 조건과 실험실 조건 차이는 그대로 기록한다.

### 7.4 기각 계약: B를 선호한다는 이유로 관문을 완화하지 말 것

| 관문 | FAIL(기각·수정) | INCONCLUSIVE(미검증) |
|---|---|---|
| G0 의미 | 위험 상태가 같은 의미로 표시됨; 색을 못 보면 의미 판독 경로 없음 | 실제 상태 사전 미확인 |
| G1 대비·가시성 | 필요한 요소에 적용한 규격 목표 미달 또는 필수 단서 가림 | 선언된 중요 기기/배경/줌 미시험 |
| G2 위험 혼동 | 실제 CVD 확인 시험에서 중요 방향 혼동 1건 이상 관측 시 해당 버전 기각 | 0건이지만 충분한 독립 표본/허용 상한 미확인 |
| G3 기한 내 행동 | 허용한 정확 성공률 기준 또는 비열등 기준 미달; 최초 치명 오조치 | 구간이 넓어 불리한 효과 배제 불가 |
| G4 빈도/부하 | 희귀·폭주·이동·편집 시험에서 핵심 혼동 재발 | 자연 빈도·최악 조건 또는 집단이 미확인 |
| G5 회귀 | 색 조정·무채색·다른 맵·로컬라이즈에서 기존 통과 핵심 상태 실패 | 새로운 렌더 모드/맵 미시험 |

G2의 '한 건 관측 시 기각'은 이 제품에 제안한 보수적 판정 정책이지 WCAG가 정한 통계 임계값이 아니다. 일반 보고서의 0건 상한 식을 그대로 이용하되 반복 클릭을 독립 기회로 잘못 세지 않는다. 독립 동일 확률 기회 n에서 오류 0건일 때 일측 신뢰 상한:

$$p_U=1-\alpha^{1/n}$$

p_U: 오류 확률 상한, α: 한쪽 오차 확률(무차원), n: 독립 기회 수. 출처: James A. Hanley, Abby Lippman-Hand (1983), JAMA 249(13):1743–1745, https://doi.org/10.1001/jama.1983.03330370053031 . 사람 하나가 반복한 시험에서는 그 사람이 전체 블록 중 한 번이라도 치명 오류를 경험했는지와 같은 다른 추정대상을 쓰거나 군집을 고려한다. 0건을 실제 위험 0으로 해석하지 않는다. 실제 허용 상한 ε와 마감·비열등 폭은 설계자와 사용자 검증 전에 정해야 한다. not found(미제공).

## 8. 도메인 보정값과 게임/UI값: 중복 표시로 시뮬레이션 자체를 바꾸지 않는다

[프로젝트 제안] 다음은 변경 금지/허용 구분이다. 예를 들어 재고 부족 임계값을 조정해 경보 자체를 덜 발생시키면, 색상 표현 성능이 향상된 것처럼 보일 수 있다. 가상의 게임 규칙 변화와 표현 변화는 다른 개입이므로 같은 시험 결과로 합치지 않는다.

| 값 | 분류 | 반증 검사 |
|---|---|---|
| 품목별 필요량·실제 가용량·설비 운전 조건 | 도메인 측정/검증 대상 | A/B 동일 상태 이벤트, 동일 초기 스냅샷 및 시드 유지 |
| 설비 고장 원인과 물리적 해소 | 도메인 판정 | UI의 확인 체크가 해소 이벤트를 만들지 않는지 검사 |
| 납기, 조치 가능 시간, 경보 발생 규칙 | 실제 운용 기반 또는 게임 설계값의 혼합 | 근거·단위·변경 이력 표시. 실험 중 발생 규칙 고정 |
| 색, 형태, 글자, 레이아웃, 줌 집계 및 표시 지속시간 | 플레이/UI 설정값 | 실제 사용자 결과로 검증. 색각 유형에 따라 다른 기본 물리 상태를 만들지 않음 |
| 판정 허용 위험·시간 마감·통계 폭 | 평가용 설계값 | 사전 등록, 효과 관측 후 값 변경 금지 |

[프로젝트 계산 정의] UI 품질 검증에는 색·아이콘을 바꿔도 상태 입력 시계열 S_e(t)가 동일한 비상호작용 재생 시험과 동일 시작 상태에서 플레이 행동으로 이후 시계열이 달라질 수 있는 실제 플레이 시험이 모두 필요하다. 후자에서 시뮬레이터 경제 점수의 차이가 나타나면 실제 상태를 잘못 파악했는지, 행동 시간이 부족했는지, 선택한 정책의 품질이 낮았는지 분리한다. 접근성의 나쁜 결과를 물리·경제 모델을 바꿔 숨기지 않는다.

예시 원장 차이:

$$\Delta K=K_B-K_A,\quad \Delta P=P_{act,B}-P_{act,A}$$

K: 사전 정의된 게임 비용/점수(게임 단위, 비용이면 낮을수록 좋음), P_act: 기한 내 정확 조치율. ΔK와 ΔP는 서로 단위가 다르며 합산하지 않는다. 동일 시드의 비상호작용 재생에서 UI 변경이 K에 영향을 미치면 실험 격리의 실패 후보로 조사한다. 실제 플레이에서는 ΔK가 좋아도 G2의 핵심 혼동 실패를 상쇄하지 못한다. 이 계산은 제품 평가 계약 제안이다.

## 9. 공개 반증 자산: 무엇을 직접 재사용할 수 있고 무엇은 안 되는가

| 자산 | 확인 내용 및 활용 | 사용 제한 |
|---|---|---|
| W3C WCAG 및 Understanding | https://www.w3.org/TR/WCAG22/ ; https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html | 정적 합격·실패 예시, 3:1 명도 단서의 조건을 확인. 게임 움직임·위험 의미 벤치마크 아님 |
| W3C 도구 선정 안내 | https://www.w3.org/WAI/test-evaluate/tools/selecting/ | 자동 검사 미검출을 사람이 검토. 자동 도구의 PASS를 제품 PASS로 사용하지 않음 |
| Xbox XAG 102/103 공개 게임 예시 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 | 실제 게임 사례와 모사 이미지의 교육용 검토. 정량 원시 데이터/재배포 권리 확인 not found |
| Section508 공개 예시 | https://www.section508.gov/create/making-color-usage-accessible/ | 색·대비 사용의 오용 점검. 산업 이동 지도 실험 아님 |
| CatPAW | https://catpaw-categorical-palette.web.app/ ; https://arxiv.org/html/2602.06792v1 | 공개 웹 도구 화면에서 색 단독/도형 단독/조합 선택 가능 확인. 후보 팔레트 생성 아이디어로만 사용. 자동 추천 정확도와 실제 게임 성능 별개. 실제 사용 실행 검증은 하지 않음 |
| CatPAW 연구 보충자료 | https://osf.io/4up7j/?view_only=43e5681b71fc4fdb92617b8cef27c6c0 | 논문이 비식별 데이터, 결과 및 과제 자극을 제공한다고 명시. 링크 직접 조회 403, 파일별 데이터·라이선스·다운로드 성공: not found |
| 아이콘 식별 규준 연구 | https://doi.org/10.3758/BRM.41.2.325 ; https://pubmed.ncbi.nlm.nih.gov/19363173/ | 논문 초록에서 공개 보충자료 안내 확인. 데이터 파일 직접 확보 및 개별 이용 허락: not found. 의미 거리·친숙성 형성평가 방법 참조 |
| 색각 모사 모델의 행동 검증 자산 | https://doi.org/10.2352/J.ImagingSci.Technol.2016.60.5.050409 | 모델에 따라 결과가 다름을 보여 주는 방법. 동적 공장 맵용 정답 세트는 not found |
| Color Oracle 및 브라우저 모사(기존 보고서에서 참조한 도구) | https://colororacle.org/ ; https://learn.microsoft.com/en-us/microsoft-edge/devtools/accessibility/emulate-vision-deficiencies | 개발용 접근성 결함 찾기. 실제 사용자 결과를 생성하는 도구가 아님. 이번 조사에서 실행 테스트는 하지 않음 |

추가로 제품 자체 반증 자산을 제안한다: 정답 엔진 이벤트 로그와 렌더링 프레임을 쌍으로 저장하고, 무채색에서 의미 동일 충돌, 2개 상태의 교차 혼동, 정상/경보의 화면 밖 이동, 가려진 배지, 의미는 다르지만 같은 색·형태의 조합, 희귀 경보와 장시간 무경보, 알림 폭주, 위험 경보의 확인과 해제를 구별하는 시나리오를 만든다. 실제 사용자 응답은 동의 아래 비식별 기록하고 최초 반응, 수정, 타임아웃, 개입을 남긴다. 이 자산은 제안이며 이번 연구에서 생성/실행하지 않았다.

## 10. 남은 불확실성 및 실패 공개

| 요구 항목 | 결론 |
|---|---|
| 실제 CVD 사용자가 고밀도 이동 공장 게임에서 색 단독 vs 아이콘+문자를 무작위로 비교한 공개 실험 원자료 | not found |
| 그러한 실험의 독립 재현 또는 정반대 효과 재현 | not found. 다른 과제에서의 무효/긍정 결과는 확인했지만 직접 재현 실패가 아님 |
| 실제 CVD 유형별 최적 아이콘·글자·명도·표시 지속 시간 | not found |
| 상태가 많은 공장 맵에서의 최적 범주 수·화면 밀도·경보 빈도 임계값 | not found. 산점도 5–8 범주 결과나 수하물 표적 출현율의 숫자를 채택값으로 사용하지 않음 |
| 사용자 경험에 따라 달라지는 의미 혼동의 TAKT 실제 수치 | not found |
| 전체 화면 색각 보정의 TAKT 실제 효과 및 부작용 | not found |
| 표시되지 않은 경보 및 경보 확인/해제 혼동의 제품 로그 | not found |
| 공개 보충자료 파일 단위 검증 및 동일 제품에 사용할 수 있는 권리 | not found. CatPAW OSF 403, 아이콘 규준 실제 파일 미확인 |
| 실제 제품 WCAG/XAG 적합성, 허용 위험 및 조치 마감 | not found |
| 공정 제어 연구의 전문·표본별 효과 및 일부 PDF 그림 직접 검증 | not found. 공개 초록 또는 텍스트만 사용; 스크린샷 조회 실패 |

표본 없는 상태에서 단일 최적값을 제시하지 않은 것은 의도적 결정이다. 이번 문서는 반증 관점에서 제품 시험 계약을 제안한 것이며 기존 일반 보고서를 대체하거나 실제 게임의 접근성 인증을 제공하지 않는다. 직접 사용자 비교를 수행하지 않은 상태에서 내릴 수 있는 판정은 '채택 후보, 검증 대기'뿐이다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 ID | 기존 접근에 추가할 변경 / 권고 | 지지 근거(전체 URL) |
|---|---|---|
| C01 | 색+아이콘+문자를 자동 정답으로 간주하지 말고 탐지·식별·조치 효과를 분리. 색 단독이 잘 작동한 조건의 증분 이득과 CVD 접근성 요구를 구별 | https://doi.org/10.1177/001872089003200303 ; https://doi.org/10.1109/TVCG.2013.183 ; https://doi.org/10.1037/xhp0000314 |
| C02 | 범주 수와 조합의 상호작용을 시험하고 5–8 범주를 제품 규칙으로 복사하지 않음. 축소/상세 정보 분리 후보를 검증 | https://arxiv.org/html/2602.06792v1 ; https://arxiv.org/abs/2608.09108 ; https://doi.org/10.1038/nn.2187 |
| C03 | 위험 상태 사전을 실제 유효 조치와 연결하고 초기/숙련/희귀 아이콘 시험. 동일 의미 중복과 다른 의미 충돌을 구별 | https://doi.org/10.1518/001872007X200102 ; https://doi.org/10.3758/BRM.41.2.325 ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| C04 | 상태 간 대비와 전경/배경 대비를 별개로 검사하고 최악 배경 및 가림 조건 추가. 3:1 예외의 의미를 정확히 적용 | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://www.w3.org/TR/WCAG22/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 |
| C05 | 희귀 경보/무경보 구간과 폭주 시험을 각각 만들고 FN·FP 및 기한 내 성공률을 사건 단위로 측정 | https://doi.org/10.1038/435439a ; https://pubmed.ncbi.nlm.nih.gov/25915073/ ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| C06 | 다른 주과제 수행, 이동/편집, 상태 전이·화면 밖 상황을 동적 재생에 추가. 단순 프레임 대비 검수로 종료 금지 | https://doi.org/10.1016/S1364-6613(97)01080-2 ; https://doi.org/10.1068/p281059 ; https://doi.org/10.1080/00140139108964847 |
| C07 | 점멸·휘도 증가는 효능과 안전을 별개 평가. 기본 비점멸 표현 유지 | https://doi.org/10.1177/001872089303500201 ; https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html |
| C08 | 모사와 보정 필터를 분리하고 여러 모사 결과와 실제 CVD 참가자를 비교. 사용자별 팔레트는 보조 후보 | https://doi.org/10.2352/J.ImagingSci.Technol.2016.60.5.050409 ; https://doi.org/10.1038/s41598-022-13877-9 ; https://igda-gasig.org/how/platform-level-accessibility-recommendations/do-not-implement-colorblind-filters/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| C09 | 전체 정확도와 성공자 평균 RT 대신 방향별 혼동, 무응답, 전체 기회 대비 기한 내 정확 조치, 실제 표시 지연을 각각 기록 | https://doi.org/10.1038/435439a ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm (실험 지표는 프로젝트 정의) |
| C10 | 비유의를 동등성으로 해석하지 말고 사전 한계·신뢰구간·참가자 군집 및 위험 상태 절대 관문 적용. 중요 혼동 잔존 시 버전 기각, 불충분 표본은 미검증 | https://doi.org/10.1177/1948550617697177 ; https://doi.org/10.1001/jama.1983.03330370053031 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| C11 | 웹 기준·게임 지침·자동 검사·실제 플레이 검증을 네 층으로 기록하고 도메인 상태/경보 발생 규칙과 UI 표현 변경을 실험에서 격리 | https://www.w3.org/TR/WCAG22/ ; https://www.w3.org/WAI/test-evaluate/tools/selecting/ ; https://learn.microsoft.com/en-us/xbox/accessibility/guidelines ; https://www.section508.gov/create/making-color-usage-accessible/ (격리와 판정은 프로젝트 제안) |

