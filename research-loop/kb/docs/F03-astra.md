---
id: F03-astra
question_id: F03
domain: factory-sim
source: astra
title: 소모품 — 진짜 수명은 숨어 있고 증상만 보일 때 교체 정책
origin: AMS 소모품 사건 — 5건 중 4건은 이미 승인된 정비 주문이 있어 걸 조치가 없음 · 수명 Weibull β≈3 으로 현실화
---
# F03 · 소모품 — 진짜 수명은 숨어 있고 증상만 보일 때 교체 정책
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:34 KST
- 질문 문서: queue/F03-consumable-hidden-life.md

## 요약
- [확립] 사용 카운터는 수명분포의 생존 조건을 주며, 공정 증상은 살아 있는 개별 부품의 잔여수명분포를 갱신할 증거가 된다. 둘을 결합한 뒤 다음 정비 기회까지 기다릴 비용과 지금 교체할 비용을 비교한다. [1–5]
- [확립] 공개 원자료에서 확인되는 수치는 패드의 컨디셔닝 시간, 블레이드 마모 깊이, 캐필러리 본딩 횟수, 소켓 삽입 사양처럼 분모와 종점이 다르다. 이들을 한 수명표의 평균고장시간으로 넣으면 안 된다. [7–13]
- [관행·제안] 시뮬레이터의 와이블 형상 약 3은 내부 가정으로 표시한다. AMS에는 카운터·증상·작업주문만 주고, 개별 부품의 숨은 수명은 평가기에만 둔다. [질문,1,3,5]

## (a) 불완전 관측에서의 교체 정책
[확립] 사용량 t에서 수명 T의 생존함수 S(t)=P(T>t)라 하면 2모수 와이블(Weibull)은 S(t)=exp[−(t/η)^β]이다. η는 카운터와 같은 단위, β는 무차원이다. 현재까지 생존했다는 정보만 있을 때 다음 d단위 안 고장 날 확률은 1−S(t+d)/S(t)이다. β>1이면 순간고장률 β(t/η)^(β−1)/η가 증가한다. η는 평균이나 필수 교체시각이 아니다. [1]

[확립] 연령교체(age replacement)는 고장 또는 사전 사용한도 a 중 먼저 도달할 때 신품으로 교체한다. 독립·동일 수명, 교체 후 신품 상태, 정지시간을 무시하는 갱신모형에서 장기 단위사용량당 비용은 g(a)={C_f[1−S(a)]+C_p S(a)}/∫₀ᵃS(u)du이다. C_f는 고장교체의 총비용, C_p는 예방교체의 총비용이다. 이 곡선의 최솟값과 고장까지 사용하는 극한을 함께 비교하면 센서 없이도 재현할 기준선이 생긴다. [1,2]

[확립] 지연시간(delay time) 모형은 검출 가능한 결함이 처음 생긴 시점 U와 기능고장 U+D를 구별한다. 검사 기회가 [U,U+D)에 있고 검사가 결함을 잡으며 부품·정비 인력이 제때 도착해야 예방 효과가 난다. 잔여유효수명(remaining useful life, RUL)은 P(T−t>u | T>t, 관측 이력)로 표현한다. Gebraeel은 베어링 집단의 열화 특성과 개별 진동 신호를 결합해 새 관측마다 분포를 갱신했다. 반도체별 신호모형은 독립 검증이 필요하다. [3,4]

[확립·모형] 부분관측 마르코프 의사결정과정(POMDP)의 상태를 ‘정상·마모·불량’으로 이산화하면 전이 K, 관측 우도 L, 행동 a에 대해 b′(j)∝L(y|j,a)Σ_i K(j|i,a)b(i)이다. b는 각 상태의 사후확률이며 합이 1이 되게 정규화한다. 점검은 주로 관측을, 교체는 상태를 바꾼다. [논쟁·적용 한계] 신호가 연령을 알고도 추가 정보를 주고 실제 행동을 바꿀 때만 관측 비용을 회수할 여지가 있다. 레시피가 달라질 때마다 신호가 움직이거나 다음 작업 기회가 이미 지난 경우에는 고정 한도를 이긴다는 보장이 없다. [2–5]

## (b) 공개된 수치의 단위와 종점
| 소모품 | 열람한 논문·제조사 자료에서 확인한 결과 | 배포용 수명모형에 부족한 정보 |
|---|---|---|
| 식각 포커스·에지 링 | [확립] 플라스마 경계의 전기장과 이온 입사각, 링 침식 및 웨이퍼 가장자리 균일도 사이의 기전을 모의했다. 장비가 규격을 벗어나면 교체한다는 설명이 있다. [6] | 동일 레시피의 개별 링별 고장 RF 가동시간과 와이블 모수는 찾지 못함. [6] |
| 화학기계연마(CMP) 패드 | [확립] SiO₂ 실험에서 일반 컨디셔너의 제거율은 16시간 동안 401.3→221.0 nm/min, 접촉면적 가변 방식은 20시간 동안 387.7→359.0 nm/min이었다. 일반 방식의 급감은 약 12시간 뒤 나타났다. [7] | 실험 경과시간을 개별 패드 모집단의 수명 분위수로 해석할 근거는 찾지 못함. [7] |
| CMP 컨디셔너 | [확립·제조사 시험] 3M 가속시험에서 6시간 뒤 비교 디스크는 초기 패드 절삭률의 약 15%, 자사 샤프 다이아몬드 디스크는 55–65%를 유지했다. 저자가 택한 최소 절삭률 기준에서 후자의 수명이 약 2배였다. [8] | 실제 팹에서의 웨이퍼 수 기준 개체 간 분포는 찾지 못함. [8] |
| 다이싱 블레이드 | [확립·제조사 시험] DISCO는 두께 400 µm, 지름 12인치 Si 웨이퍼 13장 후 냉각수 비저항 0.5와 0.1 MΩ·cm에서 각각 43, 67 µm의 마모를 측정했다. [9] | 13장은 관측 종료점이다. 파손까지의 절단 거리 분포는 찾지 못함. [9,10] |
| 와이어 본딩 캐필러리 | [관행·제조사] 금선 본딩에서 품질을 보장하는 최대 본딩 횟수를 유효수명으로 삼는다. SPT는 기판·본딩 조건에 따라 수십만 회에서 100만 회 초과까지 제시한다. 표면 부착 및 마모 사진도 있다. [11] | 범위의 표본수·백분위·개별 교체 이력을 찾지 못함. [11] |
| 프로브 카드·테스트 소켓 | [확립·사양] 프로브 카드는 접촉저항과 세정 조건을 함께 측정한다. Ironwood 스탬프 스프링핀 소켓의 사양은 접촉저항 15 mΩ 미만, 삽입·탈거 수명 50만 사이클 초과다. 소켓과 웨이퍼용 프로브 카드는 별개 품목이다. [12,13] | 개별 프로브 카드의 터치다운 수명분포와 해당 소켓의 현장 고장분포는 찾지 못함. [12,13] |
| 레지스트 필터 | [확립·제조사] Pall은 차압, 겔 포획, 기포와 코팅 결함의 관계를 설명한다. [14] | 액종·유량이 지정된 필터의 고장 처리량 분포는 찾지 못함. [14] |

## (c) 가상 계측과 마모 진단
[관행·제안] 품질 증상은 교체 판단의 관측 우도로 쓴다. 동일 레시피·기판·공정 단계에서 정상 신품 대비 잔차를 만들고, 의심 부품을 바꾼 뒤 신호가 같은 조건에서 회복됐는지 본다. 증상 한 개가 곧 원인 하나라는 규칙은 아래 실험들로 정당화되지 않는다. [6–15]

| 신호 | 무엇을 구분하는가 |
|---|---|
| 에지·중앙의 식각 깊이 차, 측벽 기울기, 식각률 | [관행·제안] 단면 표본과 플라스마 신호를 연결한다. 가상 계측(virtual metrology)은 센서로 품질을 추정한다. Kwon 등은 식각 깊이·보잉 치수·면적을 표적으로 삼았다. 이 출력만으로 링의 남은 RF 시간을 알 수는 없다. [6,15] |
| 연마 제거율과 면내 비균일도 | [관행·제안] 패드 연마율과 컨디셔너의 패드 절삭률을 따로 기록한다. 전자가 저하됐을 때 후자와 슬러리 조건을 확인하면 패드와 컨디셔너를 구별할 실마리가 생긴다. [7,8] |
| 절단력, 블레이드 마모, 칩 깨짐 폭 | [확립·제안] 절단력이 클 때 치핑과 마모율이 증가한 실험이 있다. 절단 길이·재료·수질과 함께 저장하고 광학 검사값을 주기적인 정답으로 둔다. [9,10] |
| 볼 전단강도, 본드 자국, 접촉저항, 필터 차압 | [관행·제안] 전단강도에는 본딩 계면도 관여한다. 프로브 저항은 세정 전후를 비교하며, 필터 차압은 같은 유량·액종에서 비교한다. 카운터가 같은 부품끼리 신호가 미래 품질 편차를 구별하는지 검증한다. [11–14] |

## (d) 예정 작업에 동승하고 진단 기여를 채점한다
[확립] 기회교체(opportunity-based replacement)는 사용량이 기준을 지난 뒤 첫 적격 정비 기회 또는 고장 중 먼저 오는 때에 교체한다. 예방교체한 시점은 고장이 관측되기 전 자료가 끝난 우측 중도절단(right censoring)이다. 이 시점을 고장수명으로 등록하면 데이터가 기존 정책의 교체시각을 반복 학습한다. 증상이 나쁜 개체만 골라 바꾸면 중도절단 과정도 증상에 의존하므로 해당 관측과 교체 사유를 함께 보존한다. [2,3]

[관행·제안] AMS는 진단 결과를 기존 주문의 부품·설비·예정 시각에 연결한다. 이미 같은 부품의 교체가 예약돼 있다면 정확한 원인 진단에 점수를 주되, 시각·범위가 같으면 추가 정비 효익은 0이다. 앞당김이나 다른 작업과의 병합은 기존 일정을 유지한 경로와 비교한 추가 정지시간·폐기량·부품비 차이로 평가한다. [2,3]

## (e) 경제적 결정과 현장 자료 수집
[관행·제안] 다음 기회까지 d만큼 남았을 때 대기 비용을 ‘그 사이의 예상 품질손실 + 고장 시 추가 정지·교정비의 기대값 + 다음 기회 시점의 잔존 비용’으로 계산한다. 즉시 교체에는 부품, 추가 작업, 검증 생산과 이후 비용을 넣는다. 둘의 평가기간을 맞추고 교체비와 잔여가치 상실을 중복 청구하지 않는다. 차이가 작으면 점검 후 결정을 바꿀 기대가치와 점검비를 비교한다. [2–5]

[관행·제안] 교체부품별로 설치·제거 카운터, 단위, 제거 사유, 레시피, 로트, 직전 증상, 교체 후 품질, 다음 예약을 묶는다. 고장 시 우도 기여 f(t), 독립 중도절단 시 S(t)로 모수를 추정하고, 부품 단위로 분리한 시험 집합에서 다음 정비 전 고장 확률의 보정과 양품당 비용을 평가한다. 모의의 숨은 수명을 입력한 정책은 비교 상한으로만 둔다. [1–5]

## 우리 경우의 권고
| 권고 | 근거 |
|---|---|
| 현재 카운터 한도, 비용 최적 연령교체, 증상 반영 교체, 기회교체를 같은 부품 개체·레시피 순서로 비교한다. 고장·예방교체·남은 수명을 각각 기록한다. | [1–5] |
| 첫 실험은 블레이드의 절단량·치핑, 링의 에지 품질처럼 모의에 실제 관측과 교체 행동이 모두 있는 부품에서 시작한다. CMP는 질문의 기본 12단계에 없으므로 확장 사례로 보관한다. | [질문,6–10,15] |
| 부품별 실측 수명분포가 쌓일 때까지 β≈3은 시뮬레이션 가정으로 표시하고 공급사 내구사양과 가속시험 수치에는 원래 단위·시험 조건을 붙인다. | [질문,1,7–14] |

## 출처
[1] NIST/SEMATECH · e-Handbook, Weibull · 웹판 연도 확인 못 함 · https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm
[2] P. Coolen-Schrijner 등 · Nonparametric adaptive opportunity-based age replacement strategies · Journal of the Operational Research Society, 열람 원고 2005 · https://maths.dur.ac.uk/stats/people/fc/npi/jors06-pre.pdf
[3] N. Gebraeel · Real-time degradation modeling and residual life prediction for component maintenance and replacement · Purdue 박사학위논문, 열람본 연도 확인 못 함 · https://docs.lib.purdue.edu/dissertations/AAI3190785/
[4] W. Wang · Delay Time Modelling · 저자 기탁본, 발행연도 확인 못 함 · https://salford-repository.worktribe.com/preview/1501872/chapter-14-Final.pdf
[5] A. Salehiyan 등 · A Scalable POMDP-based Framework for Real-Time Maintenance Planning using Multiple Sensor Signals · TechRxiv 사전공개본, 2024 · https://d197for5662m48.cloudfront.net/documents/publicationstatus/235003/preprint_pdf/0c02368c1a9f9408f86fb1390f3306bf.pdf
[6] X. Wang 등 · Erosion of focus rings in capacitively coupled plasma etching reactors · JVST A, 2021 · https://cpseg.eecs.umich.edu/pub/articles/JVSTA_39_063002_2021.pdf
[7] J. Son, H. Lee 등 · Contact-Area-Changeable CMP Conditioning for Enhancing Pad Lifetime · Applied Sciences, 2021 · https://www.mdpi.com/2076-3417/11/8/3521
[8] 3M · Design Characteristics and Performance of Diamond Pad Conditioners · 제조사 기술자료, 발행연도 확인 못 함 · https://multimedia.3m.com/mws/media/667824O/design-characteristics-performance-of-diamond-pad-conditioners.pdf?fn=DesignCharDiaPadCond.pdf
[9] DISCO · Resistivity Control of Cutting Water with CO₂ Injector and Hub Blade Wear · Technical Review, 2021 · https://disco.co.jp/eg/solution/technical_review/doc/TR21-01_Resistivity%20Control%20of%20Cutting%20Water%20with%20CO2%20Injector%20and%20Hub%20Blade%20Wear_20210906.pdf
[10] T. Miwa, I. Inasaki, I. Yukawa · Blade Wear and Wafer Chipping in Dicing Processes · Transactions of the JSME Series C, 1999 · https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_article/-char/en
[11] Small Precision Tools · Bonding Capillaries, Bonding Evolution · 제품 카탈로그, 발행연도 확인 못 함 · https://www.smallprecisiontools.com/file/bonding/allcatalogues/Bonding%20Capillaries%20Bonding%20Evolution%20-%20Catalogue%20-%20English.pdf
[12] J. Kister, S. Hopkins · Electrical Contact Resistance – The Key Parameter in Probe Card Performance · IEEE Semiconductor Wafer Test Workshop, 2007 · https://www.formfactor.com/wp-content/uploads/S01_03_Kister_SWTW20072.pdf
[13] Ironwood Electronics · Stamped Spring Pin Sockets · 제품 사양, 발행연도 확인 못 함 · https://www.ironwoodelectronics.com/products/stamped-spring-pin-sockets/
[14] Pall · Lithography – Semiconductor · 제조사 문서, 발행연도 확인 못 함 · https://www.pall.com/en/microelectronics/semiconductor/photolithography.html
[15] J.-W. Kwon 등 · Development of Virtual Metrology Using Plasma Information Variables to Predict Si Etch Profile Processed by SF6/O2/Ar Capacitively Coupled Plasma · Materials, 2021 · https://pmc.ncbi.nlm.nih.gov/articles/PMC8199536/
