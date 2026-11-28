---
id: X010-webgpt-data
question_id: X010
domain: simulation-evaluation
source: webgpt-data
title: 공통 운송 충격과 양방향 파급
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #10 — 평상시 배차 개선이 공용 트럭·공장에 동시에 충격이 올 때 새로운 취약성을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X010 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X010 연구 보고서 — 공유 차량에 의한 결합 용량 장애의 재현 가능한 스트레스 시험: 공개 증거와 벤치마크 설계

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이션. Deep Research 미사용.

## 0. 결론: 하나의 공개 정답지가 아니라 서로 다른 검증 층을 구축한다

**권고: 기존 TAKT 엔진을 교체하지 말고 독립 참조 구현, 실제 외생 사건 기록, 공급망 구조 데이터, 온라인 배차 대회, 봉인한 자체 충격 답지를 서로 분리해 연결한다.** 공개 데이터로 직접 검증할 수 있는 것은 특정 구조·상태전이·정보 가용성·시간 집계·실험 재현성이다. 실제 자동차 공급망에 대한 29대 트럭의 정책 우월성, 공동 장애 발생률, 용량 감소 계수 및 단시간 서비스 회복을 모두 검증하는 공개 데이터는 이번 조사에서 **not found**다.

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md 를 GitHub 플러그인으로 읽었다(읽은 blob SHA c2a28ef9e6d8f325340ef3fff5d6e4fa02a2295f). 기존 §6은 ProductionNetworkSimulator, DisruptSC, Figshare, OSM 및 NOAA Storm Events를 이미 소개하고, §7~10에서 장애 실험과 통계 계약을 다뤘다. 본편은 그 결론을 반복하는 문헌조사가 아니다. 특히 기존 보고서에서 미완료로 명시한 데이터·코드 재사용 권한과 직접 재현 가능성을 보완하며, 추가 공개 자산을 중심으로 시험 가능한 반증 답지를 만든다.

| 우선순위 | 새로 찾거나 구체화한 자산 | 이 자산이 제공하는 독립 시험 |
|---|---|---|
| A | Stockpyl | 주문·출하·운송·입고 장애 구별, 재고·BOM·적체의 소형 참조 시험. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| A | EURO Meets NeurIPS 2022 VRP | 온라인 정책의 정보 차단, 평가 컨트롤러와 동일 예산, 공개 개발/비공개 검증 분리. https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| A | USDOT WZDx/CWZ 아카이브 | 도로 용량 제한의 시간·공간·통지 입력 형식. https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui |
| A | USGS ShakeMap Atlas | 단일 외생 사건의 공간적 영향 범위로 여러 자원을 함께 선택하는 입력. https://www.usgs.gov/data/shakemap-atlas-v4-and-atlascat |
| B | 일본 지진 QJE 재현 패키지 | 실제 양방향 파급 연구의 분석 코드/데이터 공개 범위 확인. https://doi.org/10.7910/DVN/9ACLSO |
| B | AnonNet, SupplyGraph | 서로 다른 그래프 의미에 대한 구조·시계열 시험. https://github.com/lx249/anon-network ; https://arxiv.org/html/2401.15299v2 |
| B | DisruptSC Testkistan, pgmpy | 운송-생산망 결합과 DBN 확률 검산. https://github.com/ccolon/disrupt-sc ; https://pgmpy.org/examples/Dynamic_BN.html |
| C | TNTP, PortWatch | 경로·서비스 회복 지표의 독립 검산, 단 산업/해상 자료와 자동차 배차를 혼동하지 않음. https://github.com/bstabler/TransportationNetworks ; https://portwatch.imf.org/ |

표의 우선순위는 연구자의 제안이며 사용자 확정 결정이 아니다. 자료 제공자와 원 연구가 주장하는 결과, 자료에서 읽은 메타데이터, 본 보고서의 수학적 유도 및 계획을 분리한다.

## 1. 증거 등급 및 고정 시험 경계

- [확립] 명시된 가정의 수학적 결과, 실제 공개 자산의 확인된 내용, 원 연구에서 관찰한 현상(해당 대상에 한함).
- [통상] 공개 라이브러리·대회가 실제 채택한 검증 방식. 최선 또는 보편 유효성을 의미하지 않는다.
- [조건부] 특정 네트워크·정책·자료·시나리오에서만 보고된 결과.
- [미검증/논쟁] 다른 공급망으로의 전이, 공동 장애의 초가산성, 실제 발생률 또는 공개 데이터가 없는 효과.
- [제안/유도] TAKT 시험을 위해 정한 설계·식·인공 입력과 기대 출력. 실측값이 아니다.
- not found: 이번 조사에서 확인하지 못한 증거. 부재가 증명된 것은 아니다.

내부 자료는 사용자 과제, 00-PROJECT-BRIEF.md(2026-11-28, 프로젝트 AI 작성, 잠정 수치, 외부 공개 URL not found), 위 기존 X010 원문이다. 판은 EU-LEIPZIG 우선, 다른 지역 판은 실제 판 ID 확인 후 별도 모집단으로 확장한다. 24,780틱 × 30초 = 206.5시간 = 약 8.604일. 29대 트럭, 초기상태, 외부 작지 release/due/quantity, BOM, 기존 경로·도크·차량·운전자 법적 제약, 장부·판정 계약을 모두 고정한다. 법은 판의 현행 규칙을 유지하고 이 연구가 법률 모형 전체의 완전성을 인증하지 않는다. EU 원 규정: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

공개 벤치마크에서 차량을 더 쓰거나 품목을 무한 대체할 수 있다 해도 TAKT 비교에는 이 가정을 몰래 도입하지 않는다. 증차, 외생 수요 변화, 새 공급처, 법적 면제, 장부 변경은 별도 대안 실험이다. 원 장부의 미완료 지각 미계상 문제는 진단 열로 노출하되 원 장부는 고치지 않는다.

본편의 조사는 공개 사이트 및 저장소 README, 문서·논문 HTML, 자료 등록 메타데이터에 대한 웹 조사다. 바이너리/원시 데이터 전체 다운로드, 실제 설치, 재현 패키지 실행, 내부 29대 시뮬레이션의 충격 주입 및 결과 산출은 수행하지 않았다. 따라서 below의 실행 명령은 입수·재현 지침이며 성공 실행 로그가 아니다. 알려진 결함은 공개 문서에서 확인한 제약·불일치를 먼저 쓰며 소프트웨어 버그 전수 조사 결과는 not found. 코드의 라이선스와 입력 데이터의 라이선스는 별개다. 파일별 사용권이 명시되지 않은 데이터는 공개 열람 가능과 재배포 가능을 구별한다.

## 2. 공개 자산 카탈로그 I — 실제 사건, 구조, 경험적 연구 재현 자료

### D01. 일본 동일본대지진의 양방향 공급망 파급 재현 패키지 (신규: 기존 논문의 공개 자료 DOI)

Carvalho, Vasco M.; Nirei, Makoto; Saito, Yukiko U.; Tahbaz-Salehi, Alireza (2021), Quarterly Journal of Economics 136(2), 1255–1321, “Supply Chain Disruptions: Evidence from the Great East Japan Earthquake”, https://doi.org/10.1093/qje/qjaa044 . 저자들의 2020년 재현 자료 등록: Harvard Dataverse, https://doi.org/10.7910/DVN/9ACLSO .

- 입수: Dataverse에서 Download ZIP 또는 개별 파일. 검색에 노출된 등록 원문에는 Codes and Data.zip 2.8 MB, Readme_Masterfile.rtf 50.9 KB, 전체 ZIP 약 2.9 MB, 파일 2개가 나타난다. 자료 등록의 표시 라이선스 CC0 1.0. 직접 재접속 시 오류가 발생하여 ZIP 및 README 실제 내부 내용, 정확한 원자료 행 수와 제한 접근 자료의 목록은 not found. 출처: https://doi.org/10.7910/DVN/9ACLSO .
- 검증 가능: 논문은 직접 피해 업체와 거래하는 공급자·고객뿐 아니라 간접 거래 관계에도 충격이 전파됨을 보고하며, 후속 1년간 GDP 성장률 감소를 0.47%p로 추정했다. 원 논문 https://doi.org/10.1093/qje/qjaa044 ; 저자 수락본 메타데이터 https://www.repository.cam.ac.uk/handle/1810/314786 . 패키지에서 재실행 가능한 표와 제한 데이터가 필요한 표를 README 확인 후 구별할 수 있다.
- 불가능: ZIP이 일본 전체 기업간 거래망·공장별 트럭 운행·30초 장애 복구 원자료를 포함한다고 가정하지 않는다. 실제 기업별 통지·복구·도크·재고 자료 not found. 연간 GDP 추정은 작업지시 정시율이나 정지시간이 아니다. 논문과 자료 패키지 각각의 권리를 별도로 확인한다.
- 적용: 양방향 추정 부호 및 직접/간접 이웃 구분의 외부 참조; 코드가 독립 재현되는 부분만 “재현 확인”으로 승격하고, 실행할 수 없는 원자료 부분은 문헌 근거로 남긴다. 기업·거래 관계를 시간별 독립 장애 표본으로 세지 않는다.

### D02. AnonNet: 제조 공급망 익명화 관계 그래프, MIM 2025 데이터 챌린지

Xu, Liming; Long, Yunbo; Brintrup, Alexandra (2025), “AnonNet: An Anonymised Real-World Network for Supply Network Analysis”, 저자 저장소 및 데이터 챌린지 자료. 동료심사 논문 DOI·정확한 출판 venue: not found. 원 배포: https://supplychaindatahub.org/datasets/anonnet/ ; https://github.com/lx249/anon-network .

- 입수: 저장소 clone 또는 ZIP, mim2025_network_challenge 디렉터리. 데이터 허브는 7,000개 초과 기업 노드와 40,000개 초과 공급 관계, 익명화된 기업명·지리 및 제품 속성을 설명한다.
- 라이선스: 공개 접근 가능. 확인한 저장소 루트에는 README와 데이터 디렉터리가 있으며 명시적 라이선스 파일 또는 상업적 재배포 조건 not found. 데이터 허브는 무보증임을 밝힌다. 라이선스 확인 전 제품에 포함하지 않는다.
- 결함/주의: 허브 페이지의 인용문 저자명 반복 및 BibTeX 키가 SynDelay와 혼재하므로 저자명은 실제 GitHub README 기준으로 기록. 정확한 파일 크기, 간선 중복·방향 규약의 원본 검산, 거래량·시계열·장애 라벨은 not found. 출처 https://supplychaindatahub.org/datasets/anonnet/ ; https://github.com/lx249/anon-network .
- 적용: 방향이 데이터 명세에서 확인되면 공급망의 in/out degree, 강연결 요소, 절단·대체경로·다중 표적의 구조적 스트레스 시험을 만든다. 익명 노드의 중심성이 실제 outage 손실의 답지가 아니다. 29대 공유차량과 용량·BOM·수요는 별도 합성 레이어로만 부착한다. 여기서 얻은 취약성 순위는 구조 추정치이며 실제 손실 순위는 not found.

### D03. SupplyGraph: 실제 FMCG 생산계획의 시간 그래프

Wasi, Azmine Toushik; Islam, MD Shafikul; Akib, Adipto Raihan (2024), arXiv:2401.15299, “SupplyGraph: A Benchmark Dataset for Supply Chain Planning using Graph Neural Networks”. 본문 https://arxiv.org/html/2401.15299v2 ; 원 저장소 https://github.com/ciol-researchlab/SupplyGraph (이전 CIOL-SUST 링크 리다이렉트).

- 입수: GitHub Raw Dataset/Homogenoeus 및 Code 폴더, README의 coding directions. 저장소에 LGPL-2.1 표시. 별도 데이터 이용권·상업적 재배포 동의는 not found. 파일 바이트 수 not found.
- 규모: 원문 Table 1에서 제품 노드 41, 간선 유형 62, 고유 간선 684, 제품군 5, 하위군 19, 공장 25, 저장 위치 13. 시간 범위 2023-01-01~2023-08-09. 생산·판매주문·유통업자 배송·공장 출고의 수량과 톤 단위 특징. 정확한 누락 일자 및 패널 행 수는 실제 파일 검산 전 not found. 출처 https://arxiv.org/html/2401.15299v2 .
- 핵심 결함이 아니라 의미상 한계: 노드는 제품이며 간선은 동일 제품군·공장·보관 위치 등의 관계를 표시한다. 물리적 운송 방향이나 독립적 공급처→소비처 재료흐름이라고 해석할 수 없다. 저자들은 기업명·제품 식별을 공개하지 않는다고 밝혔다. https://arxiv.org/html/2401.15299v2 .
- 적용: 시간 순서 유지, 다중 품목·공장 공유 관계, 미래 데이터 누출 없는 수요/생산 예측 및 이상 감지 전처리. 제품 노드에 출고 그래프 방향을 임의로 붙여 상하류 인과 효과를 실증하면 안 된다. 같은 공장에서 생산되는 여러 품목의 교차 상관은 공통원인 후보일 뿐이며 실제 고장 시작/종료 라벨, 공통 차량 점유, 대응 정책은 not found.

### D04. US DOT WZDx/CWZ: 실제 도로 공사·차로 제한 기록과 통지 갱신 이력

USDOT ITS Joint Program Office/FHWA, Work Zone Data Feed Registry 및 Work Zone Data Archive, 기관 공개 데이터. https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; https://data.transportation.gov/stories/s/Work-Zone-Data-Initiative-Partnership/jixs-h7uw/ .

- 입수: Registry Data/Export CSV 및 API 링크. 일부 주 feed는 API 키가 필요하다. Archive는 신청 양식으로 접근하며 raw JSON/GeoJSON과 공사별 갱신 이력을 모은 processed 자료로 구분. 기관 설명의 범위는 23개 주, 2019-10~2024-08 중 주별 운영 기간. Registry 자체 13열, Public Domain U.S. Government 표시. 전체 아카이브의 바이트·사건 수 및 제3자 feed별 권리 not found. 기관 공개 표본은 Texas https://data.transportation.gov/Roadways-and-Bridges/Texas-4-2-Work-Zone-Data-Feed-Example/ge9b-nbt9 ; Iowa https://data.transportation.gov/Roadways-and-Bridges/Iowa-4-0-Work-Zone-Data-Exchange-Feed-Example/b55b-fde7 .
- 활용: Iowa 표본 스키마에는 start_date, end_date, 해당 정확도, lanes, restrictions, 위치 관련 필드가 있다. 실제로 구할 수 있는 갱신 자료로 사고 전 예정 시각과 통지 후 수정된 실제 상태를 별도 테이블에 쌓는다. 지리 좌표를 기존 경로망에 map-match 하되 양방향 도로에서 진행방향을 보존한다. 동일 공사의 업데이트를 독립 사고로 세지 않는다. https://data.transportation.gov/Roadways-and-Bridges/Iowa-4-0-Work-Zone-Data-Exchange-Feed-Example/b55b-fde7 .
- 한계: 도로 공사·제한 feed는 우발 공동 장애의 확률 표본이 아니다. 예상 종료, 실제 종료, 자료가 사라진 시점은 구별한다. 실제 트럭 속도·병목 처리율·공장 정지시간·자동차 업체의 복구시간은 not found. 정확도 표지, 누락, 서로 다른 버전/갱신주기, coverage 및 변경 이력을 보존. South Carolina의 해당 과거 아카이브 접근 및 Spartanburg 구체적 노선 매칭 not found.
- 적용: 사건 지속시간을 검산하는 입력 형식과 온라인 통지 테스트는 가능. 차로 폐쇄 수가 곧 처리율 감소율인 것으로 해석하지 않는다. 실제 주행 중 차로/경로 용량 영향 함수는 별도 보정이 필요하다.

[제안/유도] 자료의 UTC 시간으로 알려진 사건 시간 간격을 틱으로 바꾼다. $t_0$는 판 기준 epoch, $a_g,b_g$는 발생 및 종료 초, $n_g$는 최초 실제 feed 수신 초. 30초 틱 경계에 겹치는 구간을 활성화하는 보수적 규약이라면

$$s_g=\lfloor(a_g-t_0)/30\rfloor,\quad e_g=\lceil(b_g-t_0)/30\rceil,\quad v_g=\lceil(n_g-t_0)/30\rceil.$$

물리 이벤트는 $[s_g,e_g)$, 관측은 $t\ge v_g$에서만 공개한다. 예정 공사의 경우 $v_g<s_g$ 가능. 시각을 모르는 사건은 not found 또는 NA로 남기고 실제 측정값을 생성하지 않는다. UTC 변환과 동일 event revision 보존 테스트를 먼저 수행한다. 기록 시간이 여러 번 변한 사건은 가장 마지막 자료를 과거에 알았다고 가정하지 않는다.

### D05. USGS ShakeMap Atlas V4 / AtlasCat: 공통 외생 사건의 공간적 영향 자료

Marano, Kristin; Hearne, Mike; Jaiswal, Kishor; Thompson, Eric M.; Worden, Bruce; Wald, David J. (2026), USGS data release, “ShakeMap Atlas V4 and AtlasCat”, https://doi.org/10.5066/P98ATOGZ ; https://www.usgs.gov/data/shakemap-atlas-v4-and-atlascat .

- 입수: Earthquake Catalog 검색(필터링, CSV), libcomcat/getproducts로 사건별 grid 및 uncertainty 제품. 공개 목록 화면의 최대 표시 2,000 사건은 전체 자료의 크기가 아니다. 총 이벤트 수 및 디스크 크기 not found. 데이터 release는 CC0 1.0 표시. 확인된 제품 문서 https://usgs.github.io/pdl/userguide/products/shakemap.html ; https://earthquake.usgs.gov/data/shakemap/atlas/ .
- 내용: 사건별 지진동 그리드와 불확실도, 공간 형상 및 revision/time 메타데이터. PGA는 %g, PGV는 cm/s, MMI는 진도 단위로 구별. 제품별 필드와 단위는 https://earthquake.usgs.gov/product/shakemap/us1000g4v6/us/1539198663930/about_formats.html .
- 활용: 하나의 지리 hazard footprint가 허브·도로·부품 공장에 동시에 영향을 주는 구조를 결정론적으로 생성할 수 있다. 동일 지진 사건을 재표본하는 경우 독립 단위는 grid cell이 아니라 사건/독립 노출 블록이다.
- 한계: 지진동이 곧 도크·도로·생산의 기능 저하가 아니다. 대상 공장의 취약도 곡선, 내진 수준, 전력 의존성, 복구시간·트럭 배차 응답·판별 발생률 not found. 최종 재분석 ShakeMap은 실시간 정책에 당시 알려졌다고 가정할 수 없으며 사후 oracle에 한정. footprint 기반 공동 장애 실험의 목표는 공동 공간 노출에 대한 강건성이지 지진 피해 예측이 아니다.

[제안] 원본 hazard 강도 $H_g(x)$, 자원 위치/도로 형상 $\Gamma_r$에서 $h_{gr}=\max_{x\in\Gamma_r}H_g(x)$ (동일 강도 단위) 또는 사전 정한 평균을 구한다. 민감도 실험의 함수 $f_r(h)$는 $[0,1]$ 값의 용량 잔존율을 반환한다. $f_r$ 및 복구기간은 검증된 취약도 곡선이 없으면 합성 값이라고 표시한다. 이 데이터로 피해 가능 공간을 그릴 수는 있지만 손실 계수를 정답으로 가져올 수는 없다.

### D06. IMF PortWatch: 실제 허브·회랑 활동의 회복 지표용 외부 자료

IMF/UN Global Platform, PortWatch(공개 모니터링 플랫폼), https://portwatch.imf.org/ ; World Bank의 공개 분석 설명 및 데이터 입수 예 https://worldbank.github.io/alternative-data-for-crisis/notebooks/disruptions-business-trade/maritime-port-activity.html ; https://worldbank.github.io/alternative-data-for-crisis/notebooks/disruptions-business-trade/port-calls-trends-monitor.html .

- 입수: PortWatch의 Access Data 및 해당 ArcGIS layer/API. 예시 코드는 World Bank 자료에 있다. 플랫폼 확인 화면에는 ports & chokepoints 2,093, 추적 선박 약 95,000, 일별 자료 2019년 이후라고 표시되었다. 이는 동적 메타데이터의 스냅샷이며 정확한 현재 행 수·다운로드 파일 크기 not found.
- 라이선스: IMF 이용조건 https://www.imf.org/en/about/copyright-and-terms . 상업적 데이터 재사용은 권한 문의 대상으로 취급하며 별도 CC0/MIT 데이터 라이선스 not found. 자료 제공자 출처 표시, 대량 수집·제품 내 재배포 전 권리 확인.
- 활용: 동일 항만/회랑의 일별 선박 활동량과 추정 무역량을 이용해 기준 대비 서비스 하락 및 정상화 지표의 집계 코드를 시험. 원시 자료와 실제 재실행 출력 not found.
- 한계: 해상 일별 AIS 기반 활동은 육상 도크·트럭·작지의 30초 자료가 아니다. 출발지 재배치, 기상, 선박 구성, 계절성 등 변화가 함께 섞인다. 미집계/누락 날짜를 영업 정지로 처리하면 안 된다. 활동 감소와 물리 용량 감소의 직접 인과 추정도 불가. 사례별 회복 일수의 이번 재계산 not found. 8.6일에 맞춰 잘라낸 기간에서 회복이 확인되지 않으면 우측 검열로 남긴다.

### D07. 헝가리 기업별 경제 시스템 위험: 구조 검증에 대한 반례 연구, 비공개 원자료

Diem, Christian; Borsos, András; Reisch, Tobias; Kertész, János; Thurner, Stefan (2022), Scientific Reports 12, 7719, https://doi.org/10.1038/s41598-022-11522-z ; 공개 본문 https://www.nature.com/articles/s41598-022-11522-z .

[조건부] VAT에 기반한 생산망 연구의 초록은 개별 파산의 모형상 위험에서 극소수(0.035%) 기업이 각각 국가 생산의 약 23%에 영향을 줄 수 있으며 기업 규모만으로 설명되지 않는다고 보고한다. 이는 실제 23% 손실이 관측되었다는 뜻이 아니다. 저자들이 밝힌 한계는 정적 생산망, 추상적 시간 단계, 실제 전파시간 환산 곤란, 국제 거래 생략, 산업 분류를 이용한 생산함수 대응의 오류 가능성이다. 출처 https://www.nature.com/articles/s41598-022-11522-z .

- 입수: 논문 HTML/보충자료, 논문 자체 open access. 원본 VAT 거래망의 재배포 가능한 공개 전체 파일과 실행 재현 코드, 데이터 라이선스/바이트 수 not found. 구조적 반례·집계 결과의 출처로만 이용한다.
- 보완: Bacilieri, Andrea; Borsos, András; Astudillo-Estevez, Pablo; Hoefer, Mads; Lafond, François, “Firm-level production networks: what do we (really) know?” 재현 저장소 https://github.com/andreabacilieri/what_do_we_really_know_replication . README는 원자료가 기밀이고 합성자료로 실행은 가능하지만 실제 결과와 달라진다고 밝힌다. Python/R 파이프라인, 합성자료 입수는 해당 repo. 정확한 논문 연도/venue, 자료 라이선스, 합성 네트워크 크기는 not found(이번 확인 범위). 실제 데이터와 합성 데이터의 결과 차이를 재현 실패로 오판하지 말 것.
- 적용: 같은 노드 수, 같은 총량이라도 네트워크 재배선과 병목이 취약도 순서를 바꿀 수 있다는 가설 시험. 데이터가 아니라 모형 산출값을 교사 라벨로 쓸 때는 model-generated라고 표시.

## 3. 공개 자산 카탈로그 II — 모형, 도구, 벤치마크와 대회

### T01. Stockpyl: 기간별 재고와 장애 상태 전이의 독립 참조 구현 (신규, 우선 도입)

Snyder, Lawrence V. (2023), “Stockpyl: A Python Package for Inventory Optimization and Simulation”, INFORMS TutORials in Operations Research, pp. 156–197. https://doi.org/10.1287/educ.2023.0256 ; https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ .

- 입수: pip install stockpyl 또는 저장소 clone, datasets/notebooks/tests 디렉터리. MIT. 전체 인스턴스 수 및 저장소 고정 버전의 바이트 크기 not found. 명명된 교재 예제 및 라이브러리 API https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/instances.html .
- 공식 시뮬레이션 문서 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html 는 BOM, 재고정책, 수요, 장애, 비용 및 기간별 CSV 출력과 다음 장애 유형을 제공한다. 코드는 https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/disruption_process.html .

| 코드 | 의미 | TAKT 검산 대응(동일 모델이라는 뜻 아님) |
|---|---|---|
| OP | 주문 발행 정지 | 보충 요청 시스템 통제, 별도 정보 장애 팔 |
| SP | 공급자의 출하 정지 | 허브 적재 또는 부품 공장 출하 제한 |
| TP | 운송 중 물량 진행 정지 | 운송 간선 제한 또는 주행 중 정지 |
| RP | 입고 정지, 수취 전 물량 대기 | 하류 공장의 도크 수취 중단 |

- 문서상 예제의 2상태 Markov 과정: 기간당 고장 전이확률 0.04, 복구 전이확률 0.25, 고정 수요 2,000개/기간, 10,000기간, 시드 42. 비용 예제는 TAKT의 장부가 아니므로 직접 비교 금지. 출처 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html .
- 문서상 한계: periodic review이고 수요를 확인한 후 발주하는 이벤트 순서를 사용한다. 하류→상류 주문 처리, 상류→하류 출하 처리의 순서를 맞춰야 한다. 주문/운송 리드타임 해석이 달라 같은 숫자라도 다른 결과가 나올 수 있다. 외부 공급자 무제한 공급 가정은 현실 자동차 공급망과 다르다. 개별 트럭 29대, 법정 운전·휴식·도크의 결합된 자원, 폐쇄 작지 단가 장부는 제공하지 않는다. 문서의 예제 설명에서 출고 OS를 IS:EXT라고 표기한 부분도 보이므로 표 정의/코드를 우선 확인한다. 해당 문서 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html .
- 검증 범위: 동일 단순화·같은 이벤트 순서·같은 수요와 리드타임의 시험에서 재고/운송 중/적체가 같은지. 개별 기간별 trace와 정책별 비용을 검증하되, TAKT 전체 모델을 Stockpyl로 바꾸지 않는다.

[유도] 정상 상태 U, 중단 D, 전이 행렬

$$P=\begin{pmatrix}1-p&p\\q&1-q\end{pmatrix},\quad
\Pr(D)=p/(p+q),\quad
\Pr(L=\ell)=(1-q)^{\ell-1}q,\quad E[L]=1/q.$$

단위: p와 q는 1기간당 전이 확률, L은 양의 정수 중단 기간. $p+q>0$, 기하분포 식은 $0<q\le1$인 Markov 중단 지속시간. 문서 예제의 p=0.04, q=0.25를 그대로 쓰면 정상상태 중단 비율은 0.04/0.29≈13.79%, 평균 중단 길이는 4기간이라는 수학적 결과가 나온다. 이것을 30초 틱으로 바로 옮기면 평균 2분이 되어 원 모형의 기간 의미를 바꾸므로 금지한다. 실제 장시간 고장이 기억없음이라는 가정도 미검증이다. 기간당 복구 확률을 시간 단위 변환할 때는 일정 연속 위험률이라는 별도 가정 하에 $q_\Delta=1-\exp(-\lambda\Delta)$, $\lambda$[1/hour], $\Delta$[hour]를 사용하며 실제 분포가 다르면 empirical 또는 duration-conditioned 상태로 바꾼다.

### T02. pgmpy: 공통원인 및 DBN의 확률 검산 (신규)

pgmpy 프로젝트, 원 코드 https://github.com/pgmpy/pgmpy ; DBN 공식 예제 https://pgmpy.org/examples/Dynamic_BN.html ; 구현 https://pgmpy.org/_modules/pgmpy/inference/dbn_inference.html . 이 보고서에서는 소프트웨어 저장소를 근거로 삼으며 별도 출판 논문의 정확한 서지·버전별 데이터셋 수 not found.

- 입수: pip install pgmpy; MIT. DBN 예제는 두 연속 시간 slice의 구조와 CPD를 지정하고 이후에도 반복되는 2-TBN을 가정한다. 예제 weather graph는 자동차 장애 데이터가 아니다. 패키지 크기 및 실행 벤치마크 수 not found.
- 활용: 임의의 사전 지정 CPT, 관측 누락·지연, 공통원인 변수, 회복 상태, 직접·간접 장애의 확률을 소형 그래프에서 독립 검산. 정확 추론 구현과 비교한 후 큰 그래프에 필요한 근사는 별도 검증한다.
- 한계: 2-slice의 반복 구조와 확률표를 지정하는 라이브러리는 실제 공통원인 CPT를 제공하지 않는다. 많은 부모 변수를 단순 TabularCPD로 표현하면 조합 수가 부모 상태 수의 곱으로 커진다(수학적 계산). 시간 내 순환을 그대로 같은 slice DAG에 넣지 말고 다음 slice로 지연 또는 사건 순서를 정의한다. 라이브러리의 확률 예측이 물리적으로 차량을 이동시키거나 BOM을 소모하는 정답 모형은 아니다.

### T03. EURO Meets NeurIPS 2022 Vehicle Routing Competition (신규, 배차 온라인 시험에 가장 직접적)

Kool, Wouter; Bliek, Laurens; Numeroso, Danilo; Zhang, Yingqian; Catshoek, Tom; Tierney, Kevin; Vidal, Thibaut; Gromicho, Joaquim, “The EURO Meets NeurIPS 2022 Vehicle Routing Competition”, NeurIPS 2022 Competitions Track, PMLR 220:35–49(웹 서지 2022, proceedings 권 표기 2023). https://proceedings.mlr.press/v220/kool23a.html ; 주최 측 https://euro-neurips-vrp-2022.challenges.ortec.com/ ; https://ortec.github.io/euro-neurips-vrp-2022/ .

- 입수: https://github.com/ortec/euro-neurips-vrp-2022-quickstart 에 공개 인스턴스, controller.py, environment.py, solver.py, HGS-VRPTW baseline, 결과 및 발표 자료. README 기준 코드 MIT, 인스턴스 CC BY-NC 4.0(비상업). 파일별 하위 baseline 라이선스 확인. 대회의 데이터 자체를 유료 제품에 번들하지 말 것.
- 규모: 공개 저장소 인스턴스 총수와 전체 바이트 수는 이번에 파일 전수 열거하지 않아 not found. README에서 예제 파일 ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt 확인. 대회 논문은 50팀 초과가 참여했다고 보고(참가 팀 수는 독립 물류 장애 표본 수가 아님). 최종 상위 10팀은 새로운 hidden instance로 평가했다. https://proceedings.mlr.press/v220/kool23a.html ; https://ortec.github.io/euro-neurips-vrp-2022/ .
- 실행 예(README 명령, 이 조사 미실행):

    git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
    cd euro-neurips-vrp-2022-quickstart
    ./install.sh
    python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh

- 검증 가능: 시간창·용량·동적 신규 주문의 공개 시점, epoch당 시간 예산, controller 입출력 프로토콜, greedy/lazy/random 같은 명시적 baseline과 holdout 평가를 참조. 대회 README는 controller를 바꾸지 않고 환경이 공개한 정보만 사용하는 규칙을 명시. https://github.com/ortec/euro-neurips-vrp-2022-quickstart .
- 결함/한계: 동적 VRPTW의 주문 공개와 노선 선택을 평가할 뿐, 29대 고정 차량의 운전자 연속 운전·휴식 제약, BOM 동시성, 직접 공장 고장, 공동 원인 위험, 물류 전파와 공식 TAKT 비용은 동일하지 않다. 전체 hidden test instance 및 원래 평가 서버 재가동 접근성 not found. 대회 점수를 그대로 TAKT에 이전하지 않는다.
- 추가 재현 후보: OptiML 팀 구현 https://github.com/N-Wouda/Euro-NeurIPS-2022 (동적 샘플 미래 요청을 이용하는 휴리스틱 및 benchmark 스크립트, 라이선스·정확한 데이터 크기 not found); 공개 소스 Tsinghua 팀 https://github.com/tsinghua-fib-lab/learn-to-select (README GPLv3, HGS+RL 주문선택). 두 후보는 정책 아이디어/프로토콜 참조이며 우리의 결합 장애 해소 증거가 아니다.

### T04. Transportation Networks for Research(TNTP): 정적 운송망 검산 (신규)

Transportation Networks for Research 프로젝트, https://github.com/bstabler/TransportationNetworks .

- 입수: clone 또는 개별 raw 데이터 저장. Sioux Falls, Anaheim 등 네트워크 파일 및 수요 자료를 이용한다. 전체 인스턴스 수·바이트 크기 not found. README에 기증 데이터로서 학술 연구 목적에만 사용하도록 명시되어 있으며 원 출처 표기가 필요하다. 범용 상업용 오픈 라이선스로 취급하지 않는다.
- 검증: 방향성, 도로 폐쇄·우회·접근 불가, 비대칭 연결, 단절 또는 대체경로 입력 형식, 경로 비용 함수의 계산. 실제 차량별 운행·30초 도크·주문 시간창·생산망 없음. 자료 제공자가 정확성/결과에 대한 보증을 하지 않는다(README).
- 활용: 단일/다중 운송 간선 제거에 대한 도달 가능성·정적 유량의 참조. 정적 traffic assignment 결과를 DES 내 실제 트럭 가용성과 혼동하지 않는다. 필요하면 작은 직접 제작 그래프를 MIT/CC0로 별도 배포하는 것이 더 적절할 수 있다.

### T05. DisruptSC Testkistan (기존 소개 자산, 라이선스와 실행성 보완)

Colon, Charles; Hallegatte, Stéphane; Rozenberg, Julie (2021), Nature Sustainability, “Criticality analysis of a country's transport network via an agent-based supply chain model”, https://www.nature.com/articles/s41893-020-00649-4 . 현 코드 https://github.com/ccolon/disrupt-sc ; 문서 https://disrupt-sc.io/user-guide/input-data/ ; 기존 논문의 그림 자료 https://figshare.com/projects/Criticality_analysis_of_a_country_s_transport_network_via_an_agent-based_supply-chain_model/91367 .

- 확인한 v2 README는 GPL-3.0, examples/data/Testkistan에 데모 내장, v1과 v2 사이 CLI·config 구조 변경, 별도 지역 자료 저장소 필요를 명시한다. 정확한 데모 노드/간선 수, 자료 별도 라이선스, ZIP 크기 not found. 전 논문의 실제 탄자니아 기업 입력 및 GTAP 등 제한 자료의 공개 완전 재현 여부 not found. 그림 자료는 원자료의 대체가 아니다.
- 입수/재현 예(현 README, 미실행):

    git clone https://github.com/ccolon/disrupt-sc.git
    cd disrupt-sc
    conda env create -f dsc-environment.yml
    conda activate dsc
    pip install -e .
    validate-inputs Testkistan
    disruptsc Testkistan
    disruptsc Testkistan --simulation_type disruption

- 검증: 운송망 경로 제한·대체경로, 기업간 입력/산출 구조를 동시에 가진 독립 모형으로 중단 시나리오 전후의 방향성을 살핀다. README가 v2의 capacity-aware routing과 데이터 구조 변화 등을 설명하므로 기존 v1 연구 결과를 v2에서 자동 재현한다고 주장하지 않는다. GPL-3.0 코드 통합/배포 전 별도 라이선스 검토, 입력 데이터 별도 권리 확인.
- 한계: 규모·시간 단위·행동·비용 정의가 다른 경제망 모형이다. 29대 운전자 시계와 도크의 물리적 재현 및 동일 장부 검증은 불가능. 초기에는 코드 복사가 아니라 외부 참조 실행 및 trace 비교만 권고한다.

### T06. ProductionNetworkSimulator (기존 소개 자산, 입수 허가 확인)

Inoue, Hiroyasu; Todo, Yasuyuki (2019), Nature Sustainability, https://www.nature.com/articles/s41893-019-0351-x ; https://github.com/HiroyasuInoue/ProductionNetworkSimulator .

- 입수: 저장소 공개 toy 입력 및 delta 시나리오 예제, README 실행 설명. 실제 거래망(TSR) 전체 공개 원자료 not found. 확인한 저장소 페이지에서 명시 라이선스 문구를 찾지 못했다. 명시 허용 라이선스·전체 바이트 및 toy 실제 규모 not found. 다운로드할 수 있다고 임의 복제·재배포를 허용하는 것은 아니다.
- 검증: toy 생산망에서 공급 충격, 입력 병목, 대체 가능성의 비교 방향을 참조. 공유 트럭·법규·30초 단위 작지 비용과 같은 기준인지 별도로 증명해야 한다. 권리 확인 전 엔진에 가져와 통합하지 않는다.

### T07. Graph-flow 합성 회복 벤치마크 (신규, 검토 후보/출판 검증 미완료)

Pohorielov, S. V.; Yanovskyi, O. V. (2026), “Supply chain resilience under stochastic disruptions”, 저장소가 표기한 예정 venue Applied Aspects of Information Technology 9(4). https://github.com/svpog/supply-chain-resilience-benchmark . README의 DOI는 아직 placeholder이므로 확정 DOI/동료심사 출판과 아카이브 실제 조회 not found. 페이지 직접 열기 재시도는 cache miss였고 검색에 노출된 원 저장소 README로 확인했다. 따라서 이 후보를 독립적으로 확립된 논문 근거로 채택하지 않는다.

- README에 따르면 MIT 코드 및 results CC BY 4.0, Python 3.10+, config/seed/trajectories/raw results/pytest가 제공된다. 재현 실행 예 python main.py --series S1 --runs 100 및 pytest -q, 추가 S1_M1000 시리즈 등. 총 결과 행 수, 정확한 SHA, 설치 성공 및 재실행 오차는 not found.
- 설명된 모형은 유향 용량망에서 정상 최대유량으로 나눈 기능, 독립 노드 고장/간선 열화/인접 군집 피해 및 순차 무작위 복구를 사용한다. 실제 수치 결론은 채택하지 않고, 독립 graph-flow oracle과 provenance 스키마의 설계 참고로만 쓴다.
- 결함/한계: 최대 유량은 동시 BOM/운전자/도크/재고 및 비용 지연을 포착하지 않는다. 고장과 수리 모델의 가정은 물류 현장 실측이 아니다. 정상 최대유량 0일 때 분모 무효로 플래그하는 방법은 그대로 독립 검증할 수 있다. 미발표/접근 불확실성 때문에 T01~T05보다 후순위.

### T08. 추가 공개 구현과 분석 라이브러리: 재현성 시험 도구

| 도구 | 입수·라이선스·크기 | 검증 용도 및 한계 |
|---|---|---|
| NumPy SeedSequence / Philox | pip install numpy; https://numpy.org/doc/stable/reference/random/parallel.html ; https://github.com/numpy/numpy . 정확한 버전 고정 크기·라이선스 원문 재검토 not found | 독립에 가까운 서브스트림, seed tree, key 기반 재현. 라이브러리가 정책 간 RNG 호출 순서의 정렬을 자동 보장하지는 않음 |
| scikit-learn GroupKFold | pip install scikit-learn; https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html . 크기 및 정확한 버전 라이선스 파일 검토 not found | 그룹 비중첩 검증. 그룹 ID를 잘못 지정하면 누출 방지 불가. 시간/판/표적/seed의 여러 축 동시 차단은 명시 split 필요 |
| SciPy bootstrap | pip install scipy; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html . 크기 및 정확한 버전 라이선스 원문 검토 not found | paired=True는 모든 배열에 같은 인덱스 사용. 행이 이미 독립 블록이어야 함. 희귀 꼬리·퇴화 분포의 정확한 CI 보장 아님 |
| SynDelay, MIM 2025/INCOM 데이터 챌린지 | https://supplychaindatahub.org/datasets/syndelay/ 에 저자 자료 및 GitHub 링크. 라이선스·행 수·생성기 원 코드·venue 확인 not found | 실제 패턴을 이용한 합성 배송 지연 예측. 저자도 noise/inconsistency 가능성을 명시. 공동 고장·인과 대응 답지가 아닌 예측 파이프라인 점검 |

## 4. 원 질문의 씨앗 논문 재확인: 이들은 무엇을 공개하고 무엇을 공개하지 않는가

지정 세 출판사 URL은 직접 열기에서 HTTP 403. 대체 공개 본문·출판사 초록·기관 등록 메타데이터를 확인했다. 원문 전문 전체와 재현 패키지 실행은 하지 못했다. 일반 보고서의 방정식·사례 문헌 검토는 위 X010 원문을 참조한다. 여기서는 수치 재현 타깃과 접근권에 국한한다.

| 연구 (저자/연도/venue) | 보고된 내용 및 재현 가능한 후보 | 데이터/실행/권리 한계 |
|---|---|---|
| Li, Yuhong; Chen, Kedong; Collignon, Stephane; Ivanov, Dmitry (2021), EJOR 291(3),1117–1131 | 공개 Table 2의 비교 가능한 자동차망/랜덤망 회귀에서 network health의 FR 계수 -0.062/-0.656, BR -0.839/-0.667, propagation period의 FR -0.930/-6.001, BR -5.427/-7.037; 각 모형 1,350 관측. 자동차망에서 후방 효과가 더 큰 특정 모형 결과, 랜덤망에서는 상대적으로 유사한 방향 효과. https://pmc.ncbi.nlm.nih.gov/articles/PMC7546950/ | 계수는 해당 모형 정의·단위의 회귀값이지 30초 확률 아님. 관측 1,350을 독립 실물 장애로 해석 금지. 정확한 원본 자동차 그래프, 모든 시드 및 공개 실행 패키지·라이선스 not found. 씨앗 https://www.sciencedirect.com/science/article/pii/S0377221720308572 ; DOI https://doi.org/10.1016/j.ejor.2020.09.053 |
| Hosseini, Seyedmohsen; Ivanov, Dmitry; Dolgui, Alexandre (2020; online 2019), IJPR 58(11),3284–3303 | 공급처 장애의 Markov/DBN 상태·전파를 재구성할 후보. https://doi.org/10.1080/00207543.2019.1661538 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2019.1661538?needAccess=true&scroll=top ; 기관 자료 https://aquila.usm.edu/fac_pubs/16900/ | 전체 CPT, 실제 결합 원인 기록, 관측 단위 및 29대용 데이터, 공개 재현 코드·데이터 라이선스 not found. T02에서 독립 toy CPT 검산부터 |
| Ghadge, Abhijeet; Er, Merve; Ivanov, Dmitry; Chaudhuri, Atanu (2022; online 2021), IJPR 60(20),6173–6186 | 장기 동시·순차 장애의 시스템다이내믹스 모형. 논문 등록/초록은 장기 동시 장애를 연구 대상으로 명시. 원 일반 보고서는 156주 모형 및 복합 시나리오 비교를 정리했다. https://doi.org/10.1080/00207543.2021.1987547 ; https://www.tandfonline.com/doi/abs/10.1080/00207543.2021.1987547 | 기관 저장소는 논문 파일 3.1 Mb, CC BY-NC-ND 4.0. 데이터는 교신 저자에게 합리적 요청 시 제공, 무조건 공개 데이터가 아님. 공개 모델 실행 파일·실험 원시 출력 및 재현 seed not found. https://durham-repository.worktribe.com/output/1250734 ; https://www.tandfonline.com/doi/abs/10.1080/00207543.2021.1987547 |

[조건부] Toyota의 2011-04-22 공식 발표는 일본 7월부터, 해외 8월부터 차종/지역별 생산 정상화가 시작되고 11~12월경 완료될 것으로 **예상**했다(연간 생산계획 기준). 이는 당시 계획·예측이지 개별 설비의 관측 복구시간이 아니다. https://global.toyota/en/detail/251215 . QJE의 연간 효과, 이 발표의 수개월 시간창, Ghadge의 주 단위 시나리오 모두 206.5시간 TAKT 창보다 길다. 8.6일 내 복구 비율의 실증값, 동시에 허브·경로·부품 공장의 정지 및 정상화가 관측된 자동차 사례의 원시 기록: not found.

특히 Li의 특정망에서 후방 영향이 강하다는 결과는 TAKT의 상류 작지·재고·공유 차량 효과 순위에 대한 가설을 제공한다. Ghadge의 동시 장기 장애 연구의 존재 자체는 단일 합보다 더 큰 손실(초가산성)을 증명하지 않는다. 공개 도표에서 해당 모든 단일/쌍/삼중 팔의 같은 외생 시드 대비 데이터를 확보하지 못했으므로 부호·정확한 복구시간은 자체 요인 설계에서 반증해야 한다.

## 5. 데이터 계약: 실제와 합성을 접합할 때 절대 잃지 말아야 할 구별

### 5.1 세 종류의 물리 간선과 정보 간선

[제안] 외부 데이터의 ID는 내부 판 ID와 분리한다. production_edge는 품목/BOM별 공급자→소비자; transport_edge는 실제 유향 경로; shared_resource_edge는 작업↔트럭/도크/운전자; information_edge는 주문 및 통지의 방향. D02는 주로 구조, D03은 제품 공통 속성, D04는 transport/event, D05는 hazard footprint, T01/T02는 전이 시험, T03은 정보 계약이다. 각자의 의미를 교환할 수 없다.

| 정규화 테이블 | 필수 키 및 값 | 어떤 자료를 쓰나 |
|---|---|---|
| network | board_hash, plant_id, role, item_id, bom_quantity, route_id, direction, truck/dock ID, nominal_capacity, units | 실제 TAKT 판(비공개). D02/D03 별도 toy 검증 |
| hazard_event | event_id, cause_id, event_version, begin_utc, end_utc_or_null, footprint, hazard_unit, source_url, known_at | D04/D05(자료가 제공하는 범위) |
| capacity_schedule | event_id, resource_id, begin_tick, end_tick_exclusive, fraction, capacity_unit, mapping_version, measured/synthetic | 실측 매핑 없으면 합성; 원문 시간과 분리 |
| observation_log | observed_tick, event_id/resource_id, quality, message, notice_revision, available_to_policy | 사전 통지, 발생 직후, 재평가 및 oracle 명시 |
| run_manifest | board_hash, engine_commit, policy_hash, fleet=29, horizon, demand_hash, master_seed, substreams, shock_hash, ledger_version, legal_version | 내부 데이터 |
| traces | tick, resource/plant/order/truck ID, qty/unit, queue, stage, cause_ids, event_status | 기존 상태·장부의 계측. 직접 장애와 전파 장애 구분 |
| outcome | run_id, n_due, n_ontime, n_open_overdue, 원 장부 각 항, recovery_event/time, service_loss, invalid_run | 블록 단위 평가 |

외생 cause_id가 같은 여러 장애는 공통원인의 직접 영향. 우연한 동시 독립 고장은 다른 cause_id. 직접 피해 이후 발생한 하류 재료 고갈, 상류 인수 지연, 측방 차량 부족은 derived impact이며 신규 독립 외생 충격을 추가하지 않는다. 통지 로그에 들어간 자료만 정책이 관측하도록 controller에서 강제한다. 이 방식의 근거는 D04의 갱신형 사건 스키마, T03의 온라인 환경, T01의 장애별 상태 구조이다: https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html .

### 5.2 공통원인 생성기와 독립 검산식

[제안/유도] $Z_g(t)=1\{s_g\le t<e_g\}$, 잔존 용량 $m_r(t)=\min_{g:r\in R_g}(1-a_{gr}Z_g(t))$ (빈 집합이면 1), $a_{gr}\in[0,1]$ 제거율. 실제 용량 $K_r(t)=m_r(t)K^0_r(t)$이며 $K^0$는 기존 자원의 단위(슬롯/틱, 처리율 또는 명목 서비스). 서로 다른 제약의 상호작용은 물리적 실행으로 발생하게 하고 같은 용량 제약을 두 번 차감하지 않는다. 부분 용량이 기존 엔진에서 정의되지 않으면 처음에는 0/1만 허용한다.

공통원인 확률적 확장에서는 $Z\sim Bernoulli(q)$와 $B_r\mid Z=z\sim Bernoulli(p_{rz})$를 정의한다. 조건부 독립일 때,

$$P(B_i=B_j=1)=q p_{i1}p_{j1}+(1-q)p_{i0}p_{j0},$$
$$Cov(B_i,B_j)=q(1-q)(p_{i1}-p_{i0})(p_{j1}-p_{j0}).$$

공동 확률 및 공분산은 무차원. q는 명시 기간/노출 모집단에서 공통원인 발생확률, p는 해당 원인 유무 조건부 직접 장애 확률. D05의 공간 footprint로 영향 자원 집합을 만들되 q와 p를 지진동 그리드 자체에서 읽어내지 않는다. 자동차용 실측값 not found.

DES 참조 상태는 $S_{t+1}=F(S_t,\pi(\mathcal F_t),D_t^{ext},Z_t,U_t)$, $\mathcal F_t$는 현재까지 공개된 관측과 정책 행동·원래 알려진 정적 계획. $U_t$는 외생 난수, $D_t^{ext}$는 외부 작지, $\pi$는 기존/후보 정책. 재료 계정은 품목별

$$I_{ik,t+1}=I_{ik,t}+R_{ik,t}+Y_{ik,t}-B_{ik,t}-L_{ik,t}-W_{ik,t}.$$

I는 창고 재고, R은 하역 수취, Y는 생산완료 반입, B는 생산 BOM 소비, L은 출하 확정, W는 기존 폐기(모두 품목별 수량). 운송 중 및 재공 별도 계정. 차량 v의 상태 indicator $z_{vj,t}$는 상호 배타적인 차량 활동 j에 대해 $\sum_j z_{vj,t}=1$이고 $\sum_{v=1}^{29}1=29$. 휴식·공차·정체·하역이 다른 운송으로 재사용 가능한 시간인 것처럼 더하지 않는다. 직접 고장과 생산 재료 부족을 장부에서 기존 규칙에 맞춰 구분한다.

[제안] DBN은 독립 관측 예측기다. 동일 틱의 공유 원인 C, 공유 차량 상태 V, 재고 B, 도크 G가 있는 경우 다음 시점의 지역별 부족 상태 $X_{i,t+1}$의 CPD를

$$P(X_{t+1}\mid X_t,C_t,V_t,B_t,G_t,\mathcal F_t)
=\prod_i P(X_{i,t+1}\mid Pa_i(t))$$

로 나타내려면 주어진 부모 상태에 대한 조건부 독립 또는 same-slice DAG 순서가 성립해야 한다. 공통원인을 누락하고 무조건부 독립으로 가정하지 않는다. Li의 H/D 모델과 T02의 DBN CPT 구현이 비교 참조다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7546950/ ; https://pgmpy.org/examples/Dynamic_BN.html . DES에 이미 반영된 고갈을 DBN 확률로 또 주입하지 않는다.

[수학적 검산, 합성 예] q=0.2, p_i0=p_j0=0.1, p_i1=p_j1=0.9인 2자원 모형에서 각 주변확률은 0.26, 공동확률은 0.17, 독립 가정의 곱은 0.0676, 공분산은 0.1024. 이 작은 CPT를 전수 열거 및 pgmpy 추론 결과와 비교한다. 입력은 제안한 인공 값이며 실측 자료가 아니다. 실제 확률 교정 없이 0.17을 자동차 공동 장애 빈도로 쓰지 않는다.

### 5.3 합성 데이터는 누구나 같은 것을 다시 만들 수 있어야 한다

기존 일반 보고서의 manifest 예를 재사용하고, 새로운 검증 패키지에서는 외생 stream 구성을 명시한다. NumPy SeedSequence 방식은 높은 확률로 서로 겹치지 않는 하위 난수 생성기 구성의 공개 참조다(https://numpy.org/doc/stable/reference/random/parallel.html). 하지만 같은 master seed만으로는 정책 분기로 호출 순서가 달라지는 문제를 해결할 수 없다. master, stream ID, resource ID, 외생 event_index가 정책에 무관하도록 사전 생성하거나 안정된 key에 결부한다. 공통 원인 Z를 공유하고 자원별 강도/복구 난수와 분리. 기존 RNG를 바꾸면 무충격 등가성 검증이 먼저다.

[제안] 아래 코드는 독립 시험용 deterministic profile 생성 예(내부 엔진 통합 미실행). 각 물리 충격의 시작·끝·강도는 단독/결합에서도 동일해야 한다. 리스트 정렬 및 hash는 실험 단위 전체 manifest의 해시를 남기되 비교하는 물리 사건 payload도 별도 해시한다.

    import hashlib, json
    from itertools import product

    def canonical_hash(obj):
        b = json.dumps(obj, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":"), allow_nan=False).encode("utf-8")
        return hashlib.sha256(b).hexdigest()

    def factorial_manifests(board, seed, targets,
                            start=5760, duration=960,
                            fraction=0.0, notice_lag=0,
                            offsets=(0, 0, 0)):
        if duration <= 0 or not (0 <= fraction <= 1):
            raise ValueError("invalid profile")
        full = {}
        for idx, kind in enumerate(("H","R","P")):
            begin = start + offsets[idx]
            full[kind] = dict(
                event_id=f"{board}:{seed}:{kind}:{targets[kind]}",
                cause_id=f"{board}:{seed}:common",
                target_id=targets[kind], target_type=kind,
                begin_tick=begin, end_tick_exclusive=begin+duration,
                notice_tick=begin+notice_lag,
                capacity_fraction=fraction)
        for mask in product((0, 1), repeat=3):
            selected = [full[k] for k, bit in zip(("H","R","P"), mask) if bit]
            record = dict(version="x010-data-proposed-1", board=board,
                          master_seed=seed, fleet=29, horizon_ticks=24780,
                          mask="".join(map(str,mask)), shocks=selected)
            record["shock_hash"] = canonical_hash(record)
            yield record

    # targets는 실제 봉인한 판의 자원 ID로 교체한다.
    # duration, start, fraction, notice_lag, offsets의 각 값은 사전 선언한 설계 값이다.

같은 manifest를 두 정책 팔에 사용한다. 데이터 row key의 root seed, profile group, hazard event, board 여부와 재현 자료의 코드 버전을 남긴다. 이 manifest를 정책 환경에 전달하지 않고 평가기만 보관한다.

## 6. 공개 도구로 교차 검증할 지표와 정확한 분모

다음 식은 프로젝트용 제안 및 대수 유도이며 외부 자료의 기존 지표를 억지로 같은 단위로 바꾸지 않는다. Stockpyl의 per-period trace, PortWatch의 일별 활동, T07의 유량 정규화, T03의 외생 입력 통제에 근거한 시험 설계다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://portwatch.imf.org/ ; https://github.com/svpog/supply-chain-resilience-benchmark ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

| 지표 | 분모 / 단위 / 검증 가능 범위 |
|---|---|
| 직접 장애 시간 | 활성 구간 합집합의 길이 × 30초; 자원-시간, 공장/경로 중복 시 단순 전역 시간으로 보고하지 않음 |
| 정시율(원 OTIF) | 판 내부 due 작지 중 납기 이내 완료 작지 수 / 판 내부 due 작지 수. 미완료 포함, 분모 0은 NA |
| 서비스 손실 | 같은 정책/seed의 무충격 참조 대비 서비스 부족 면적; 단위별 계정과 무차원 정규화 구별 |
| 회복 | 물리 용량 회복, 서비스 정상화, 적체 청산을 각각 기록. 판 종료 미회복은 우측 검열 |
| ripple | 직접 표적 밖의 공급·생산·공유 차량을 통한 서비스 감소·경로·시차 |
| bullwhip | 동일 품목과 시간 집계의 주문량 분산 / 외부 수요량 분산. 분모 0이면 NA. 원 연구 Lee et al. (1997), Management Science, https://doi.org/10.1287/mnsc.43.4.546 |

시간 구간 b에서 $y^0_b,y^z_b$는 동일 정책/seed의 무충격 및 충격 서비스량(완료한 작지 수 또는 동일 품목 물량). 이 값은 구간 내 수량이다. 전체 기간의 부족 비율과 양은

$$L^+_z=\sum_b\max(0,y^0_b-y^z_b),\quad
\ell_z=L^+_z/\sum_b y^0_b\quad(\sum_b y^0_b>0).$$

$L^+$는 수량, $\ell$은 무차원 비율. 정상화 후 과잉 생산으로 이전 부족이 지워지지 않는 양의 부족 적분이다. 순손실 $\sum_b(y^0_b-y^z_b)$도 별도 열로 기록한다. 재고/적체/정지와 같이 상태량을 적분할 때는 단위가 다르다:

$$A_B=\Delta_h\sum_{t=0}^{T-1}\max(0,B^z_t-B^0_t),\qquad \Delta_h=30/3600=1/120\ {\rm h}.$$

$B_t$가 미완료 작지 수이면 단위 order-hour; 품목별 수량이면 unit-hour. 비용은 원 장부의 단가와 조건으로 별도 계산하며 위 면적을 임의 비용에 더하지 않는다.

[제안] 기준 서비스 기준선 $b(t)>0$가 있는 적절한 집계 구간에서 $Q_t=y^z_t/b(t)$ (동일 단위의 속도 또는 구간 수량), $\Delta_h\sum(1-\min(1,Q_t))$는 normalized service-loss hour. $b=0$ 구간은 분모 및 유효 시간 처리 규약을 명시하고 NA로 둔다. 물리 복구 $r$ 이후 $m$개 연속 평가 구간에서 $Q_t\ge\theta$를 만족하고 backlog가 사전 허용 범위인 최초 시각을 service recovery로 정한다. $\theta,m$은 공개 실측값 not found, 기존 계약 및 훈련 데이터로 봉인해야 한다. $T$까지 달성하지 않으면 $c=T-r$, event=0; 도달하면 경과와 event=1. 관측 종료 후의 실제 복구시간으로 임의 대체 금지. 비교 조건에 따라 8.6일 자체 또는 발생 후 같은 길이 window를 사용하되 사전 정의한다. PortWatch는 별도 일별 집계 검산용이다.

bullwhip의 예 $BW_k=\operatorname{Var}_{b}(O_{k,b})/\operatorname{Var}_{b}(D_{k,b}^{ext})$는 같은 품목 k, 단위/시간 구간, 고정 표본 창에서 무차원. BOM 중간재는 정해진 외생 수요의 BOM 환산 기준을 공개하고 제로 분모 처리. 고정 수요에서 도로 폐쇄로 납품이 멈추어도 bullwhip 분모가 0일 수 있다. 이것은 ripple이 없다는 뜻이 아니다.

## 7. 작은 반증 답지에서 29대 결합 실험으로

### 7.1 외부 데이터가 없어도 독립적으로 계산 가능한 최소 답지

[제안] 다음 인공 toy 시험은 기존 장부를 새로 정의하는 것이 아니라 상태 기작의 검산이다. 정상 실행/충격 실행의 차이를 손으로 계산할 수 있게 만드는 합성 구조이며 실측 사례가 아니다. 같은 모델 경계의 경우에만 T01/T02/T04 등 독립 도구와 비교한다.

| 답지 | 인공 설정과 예상 출력 | 실패가 의미하는 결함 |
|---|---|---|
| B01. 구간 경계 | 2틱에 시작, 5틱에 끝나는 0 용량 장애. 2,3,4틱만 활성; 3틱=90초 | off-by-one, 직접 장애 시간 중복 |
| B02. 2상태 Markov | T01의 p=0.04, q=0.25 예; 기하 길이 평균 4기간, 정상상태 장애 약 0.13793 | 상태전이 구현 오류 또는 시간 단위 혼동. 표본 오차를 허용 |
| B03. 공통원인 | §5.2 CPT의 주변 0.26, 공동 0.17; 독립 대비 0.0676 | 숨은 원인을 누락하거나 독립 샘플링 오류 |
| B04. 직렬 경로 | A→H→B, 두 간선 1 unit/period, 수요 1, 대체 없음. 어느 한 간선 차단 시 정적 최대유량 0. 둘 차단해도 0 | 단독 손실을 합쳐 -1 유량 등 잘못된 합성; joint가 언제나 초가산이라는 잘못된 가정 |
| B05. 측방 공유차량 | 차량 1, A→B 및 C→D 배송 각 1회. 정상은 A가 [0,2), C가 [2,4). A 차량에 3틱의 허브 대기를 삽입, 차량 반납 5, C 시작 5, 종료 7. C의 물리 경로가 정상이어도 3틱 지연 | 차량을 대기 중 다른 작업에 이중 할당하거나 순간 이동. 단순화한 비선점/고정 순서 전제 |
| B06. 다품목 BOM | 1 batch에 A와 B 각 1개. 초기 A=2,B=1, 두 배치 요구, 입고 없음. 첫 배치 후 A=1,B=0, 두 번째 시작 불가 | 품목 합계만 보고 생산 시작, 음수 재고 |
| B07. 통지·미래정보 | 동일 실제 8시간 장애를 두 실행에서 각각 즉시/30분 후 공개. 공개 전 동일 관측을 강제한 경우 동일 정책 결정이 일치해야 함 | 충격 manifest의 미래 실제 종료를 정책이 조회 |
| B08. 회복 검열 | 판 종료 24,780틱, 마지막 장애 종료 24,700틱, 서비스 정상화 미관측: 물리 회복 후 80틱=40분까지 관측, event=0 | 검열 자료를 완전 복구 40분으로 집계 |
| B09. 재고 보존 | 이전 재고 10, 입고 3, 생산완료 2, BOM 소비 4, 출하 5, 폐기 0 → 종료 6 | 원자재·출하·입고/WIP 이중 차감 |
| B10. 무충격 등가성 | mask 000 및 fraction=1, 같은 외생 manifest와 기존 기준판의 상태 및 장부 동일 | 계측/난수/장애 주입 코드 자체가 baseline 변경 |

B04는 graph-flow 참조, B05는 외부 대회가 아니라 자체 자원 제약 답지, B06/B09는 T01의 재고+BOM과 별도 내부 상태 계측, B07은 T03 controller 규칙으로 교차 검증한다. 이러한 toy 답지들은 물리량 보존·조건부 가정을 검증할 뿐 정책의 실물 타당성을 보장하지 않는다. 예시 수치의 출처는 각각의 인공 입력 또는 계산이며 외부 측정값이 아니다.

### 7.2 실제 29대의 고정 8팔: 새 실험을 실제로 실행할 때 필요한 계약

H=허브 서비스, R=기존 운송 간선, P=부품 공장 생산. 표적 ID는 실제 판의 적격 자원 목록에서 결과를 보기 전 선택·봉인한다. 기존 일반 보고서의 기본 값(발생 48시간/5,760틱, 지속 8시간/960틱, 완전 중단)을 변경하지 않고 합성 기본 프로파일로 재사용한다. 추가 2/24/48시간, 50% 처리율(구현 검증 시), 다른 시작 시각, 통지 지연, 경사 회복 등은 별도의 sensitivity grid이다. 이 값들은 공개 데이터의 추정치가 아닌 실험 설계다.

| Mask | 충격 | 같은 master의 동일 개별 물리 일정 |
|---|---|---|
| 000 | 없음 | 기준 재생, 정책별 |
| 100 / 010 / 001 | H / R / P 단일 | 미리 봉인된 H,R,P schedule 중 해당 것만 |
| 110 / 101 / 011 | 두 충격 결합 | 각 단일의 schedule을 그대로 합침 |
| 111 | 세 충격 결합 | 같은 H,R,P schedule을 모두 사용 |

동시의 경우 같은 cause_id, 별도 coincident-independent 스트레스 시험은 cause_id만 분리하고 물리·정보 조건이 같으면 동일 결과가 나와야 한다. 확률적 모집단에서는 사건 의존 구조 자체가 다른 별도 실험이다. 단일·결합 공통 외생 난수와 초기 상태를 확보한다. P0는 현재 봉인 정책, P1은 훈련 후 봉인한 후보. 배차의 변경만 허용한다.

동일 15개 seed 블록을 pilot로 쓴다면 8×2×15=240 실행. 기존 P0 무충격 15개가 정확히 동등하면 신규 225 실행(대수적 계산). 독립 표본 수는 15이지 240도 29×15도 아니다. 이미 튜닝에 사용된 15개는 confirmatory holdout이 아니다. 독립 평가 n은 내부 변동과 최소 의미효과에 따라 사전 결정. 검증용 seed 목록·실제 manifest·법규·계약 수치·실제 엔진 실행 API는 not found. 실험을 이번 조사에서 수행하지 않았으며 효과 결과는 not found.

정책별 손실 $Y_{\pi,z,s}$는 기존 총비용처럼 큰 값이 나쁜 지표, seed s, 마스크 z. 다음은 블록 내부 대수적 대비다:

$$L_{\pi,z,s}=Y_{\pi,z,s}-Y_{\pi,000,s},$$
$$D_{z,s}=Y_{P0,z,s}-Y_{P1,z,s},\quad
M_{z,s}=D_{z,s}-D_{000,s},$$
$$I_{HR,s}=Y_{110,s}-Y_{100,s}-Y_{010,s}+Y_{000,s},$$
$$I_{HRP,s}=Y_{111,s}-Y_{110,s}-Y_{101,s}-Y_{011,s}+Y_{100,s}+Y_{010,s}+Y_{001,s}-Y_{000,s}.$$

쌍 대비 HP/RP도 동일한 방식으로 계산. 단위는 원 Y(비용 단위, 시간 또는 정시율을 부호 변환한 %p). $D$는 후보의 절대 개선, $M$은 평시 성능 차이를 제거한 장애 민감도 개선이다. 양의 $I$가 초가산, 음의 $I$는 중첩/포화 등 아가산. 초가산 보장은 없다(B04가 반례). 이 지표의 동기는 Ghadge의 동시 장애 연구 https://doi.org/10.1080/00207543.2021.1987547 이며 공식 자체는 본 설계의 항등식이다.

### 7.3 취약도 예측과 완화의 out-of-sample 반증

[제안] 데이터 세트를 세 층으로 분리한다. (i) train: 소형 답지, 훈련 seed의 무충격/단독 및 지정된 조합; (ii) development validation: 다른 seed 및 미리 제한한 표적에서 모델·파라미터 선택; (iii) final test: 사용자가 봉인한 새 seed와 표적, unseen joint shock, 필요하면 별도 판. 실제 외부 사건이 여러 표적·수요를 함께 설명하면 해당 사건 전체를 그룹으로 묶는다. 같은 배치 원인이나 baseline을 쓴 run이 양쪽에 섞이지 않도록 한다.

T03에서 확인한 hidden instance 방식과 GroupKFold 문서 https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html 를 참조한다. 단일 그룹 열은 모든 누출을 해결하지 않는다. 동일 seed·기준·사건을 하나의 연결된 provenance group으로 묶은 뒤 필요하면 판/표적/기간 축까지 통째로 제외한다. 시드 holdout과 새 표적/새 topology holdout은 별도 결과로 보고한다.

순위 예측기 후보는 평시 공급망 방향별 degree, 기준 수량·차량 점유·대체경로, BOM 필수성 및 stock coverage, 동적 예측 점수. 답지 $L_{z,s}$는 기준 정책의 실현된 손실. 외부 D02와 Diem 연구는 네트워크 구조 변동의 참고이지 답지가 아니다. https://github.com/lx249/anon-network ; https://www.nature.com/articles/s41598-022-11522-z .

$$MAE=(1/m)\sum_{j=1}^{m}|\widehat L_j-L_j|,\qquad
\rho_s=Corr(rank(\widehat L_j),rank(L_j)).$$

m은 사전 정한 평가 표적/조건 수(독립 seed 수와 별개); MAE는 비용 또는 서비스 손실 단위, Spearman 순위상관은 무차원, 동순위는 평균 rank; 모든 손실이 동일해 순위 분산 0이면 NA. 최악 취약 표적의 top-k recall은 $|Top_k(\widehat L)\cap Top_k(L)|/k$, k는 사전 정한 실제 적격 표적 수 이하. 동률 처리는 미리 선언한다. top-k는 분석 평가 지표이지 실제 정책이 반드시 k개 자원만 고르게 하는 하드코딩 규칙이 아니다.

반증 계약: 사전 선언한 단순 기준(예: 평시 통과량/degree) 대비 보류한 표적·seed에서 MAE를 줄이고 손실 순위를 예측해야 한다. 개선 차이의 신뢰구간 상한 ≤0 또는 상관 상한 ≤0이면 해당 개선/양의 순위 가설 반증. CI가 0을 걸치면 미결. 단일 충격에서 맞고 111에서 틀리면 joint 일반화 가설은 별도 실패. 완화 정책이 111의 실제 D 및 M에서 미리 정한 최소효과를 충족하지 못하면 채택 보류, 유의하게 반대 방향이면 반증. 원 비용·OTIF 계약 및 법/blocked 조건 위반은 효과와 무관하게 실패 처리. P0/P1에 동일한 사후 통지 및 계산 예산을 제공한다. 가드레일 정확한 기존 수치 not found.

## 8. 모집단과 불확실성: 공개 데이터를 가져와도 독립 표본 수는 늘지 않는다

[제안/유도] 세 목표 모집단을 분리한다. (a) 한 고정 판·장애 프로파일에서 독립 master seed 분포; (b) 합성 스트레스 격자의 사전 설계 가중치; (c) 실제 배포에서 사건 종류·계절·동시 확률·자원별 노출시간의 분포. D04/D05는 실제 사건 자료라도 물류판에 대한 운영 모집단 확률을 바로 주지 않는다. (c)의 공동 발생률과 노출 분모 not found.

층 h의 목표 비중 $p_h$, 표본 설계 비중 $q_h$, 같은 seed의 정책 차이 $D_{hs}$에 대해

$$\Delta_{\rm pop}=\sum_h p_hE[D\mid h],\quad
\widehat\Delta=\sum_h p_h\bar D_h,\qquad \sum_h p_h=1.$$

희귀원인 과표본 시 실제 목표 p와 스트레스 설계 q를 혼동하지 않는다. 무작위 q 표본에서 가중치를 알고 support가 겹칠 때만 $n^{-1}\sum_s(p_{h(s)}/q_{h(s)})D_s$를 사용할 수 있다. 완전 교차 seed 블록이면 $d_s=\sum_h p_hD_{hs}$를 먼저 계산. 배포 가중치가 없으면 스트레스 동일가중 평균과 각 층을 별도 공개하고 실제 연간 개선은 not found.

독립 생성한 블록 s=1,...,n에서 $\bar d=n^{-1}\sum_s d_s$, $s_d^2=\sum_s(d_s-\bar d)^2/(n-1)$, 평균 차이의 t 구간은

$$\bar d\pm t_{n-1,1-\alpha/2}s_d/\sqrt{n}.$$

가정: 독립 블록 차이 및 적절한 분포/정규 근사. 원 일반 보고서가 참조한 Law(2023), Winter Simulation Conference, https://doi.org/10.1109/WSC60868.2023.10407750 ; NIST paired inference https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 같은 기준을 여러 팔에서 공유하면 각 차이의 공분산이 생긴다. 독립으로 분산을 더하지 말고 전체 벡터를 하나의 블록으로 resample한다.

새 공개 도구 참고: SciPy paired bootstrap https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html . 같은 index로 모든 배열을 재표본하므로, 배열의 행을 seed block으로 만들어야 한다. 직접적인 예(미실행, 통계 계약에 따라 method와 반복 수 고정):

    import numpy as np
    from scipy.stats import bootstrap

    # d_by_block = shape (n_blocks,), 각 원소는 해당 블록 내부의 대비
    def mean_ci(d_by_block, seed):
        a = np.asarray(d_by_block, dtype=float)
        if len(a) < 2 or not np.isfinite(a).all():
            raise ValueError("insufficient/invalid blocks")
        return bootstrap((a,), np.mean, n_resamples=10000,
                         confidence_level=0.95, method="percentile",
                         rng=np.random.default_rng(seed)).confidence_interval

여러 팔을 동시에 재표본할 때는 block 행 전체를 같은 index로 뽑는다. 새 법 위반·blocked 작지 등은 평균으로 상쇄하지 않는다. 소표본에서 bootstrap이 자동으로 유효한 신뢰구간을 보장하는 것은 아니다. 다중 조건과 꼬리 위험은 기존 일반 보고서의 사전 비교 계약을 유지. 결합 111의 1차 지표를 봉인하고 여러 대비의 가족 단위 오류 관리를 별도로 정한다.

원 장부 및 서비스 지표의 감사:
- 비용 단위는 원 장부. 상대 개선 $100(C_0-C_1)/C_0$는 $C_0>0$에서 seed별 %, 평균 비율과 총합 비율은 다름. 분모 0은 NA. 정시율 차이는 %p.
- 미완료 지각은 추가 진단 $A_{\rm open}=\sum_{o\ {\rm open}}q_o r_o\max(0,T-due_o)$ (작지 수량 q, 원 지각 단가 r [비용/(틱·수량)], T/due 틱). 원 비용에 합산하지 않는다.
- 실패/timeout/누락 실행은 조용히 삭제하지 않는다. 시드 블록에 어느 팔이 실패했는지 기록. 재실행 규약과 무효 정의를 고정. 정책의 실패 자체를 사후 제외하면 추정 모집단이 바뀐다.
- 가장 큰 손실 및 미회복 횟수, 종결되지 않은 작지, 외생 자료 권리 및 코드 버전을 같이 기록한다.

## 9. 재사용 가능 증거의 운영 제안: 소스와 결과를 분리하여 저장

아래는 지식베이스에 권고하는 항목이며 이번 커밋에서 다른 파일을 만들거나 고치는 것은 아니다.

| 자산 분류 | 보존할 증거 | 승격 조건 |
|---|---|---|
| source_catalog | source_id, authors/year/venue, full URL, accession/DOI, retrieved_at, licence_code, licence_data, original size/units, access restrictions | 실제 다운로드·라이선스 확인 전 verified-download이라고 하지 않음 |
| immutable_input | 원 자료 hash, commit/tag, 날짜/공간 범위, schema version, revision, missing count, mapping version | 접근권이 있는 파일만 보존; 비상업/권리 미확인은 제품 번들 금지 |
| oracle_case | 공개/합성 구분, 입력·예상 출력, 단위/분모, 허용 오차, 별도 작성한 참조 계산, 실행 절차 | 독립 도구 또는 손계산과 맞아야 함 |
| experiment_manifest | master seed·split group, 정책 및 baseline commit/hash, 외생 demand/notice/shock hash, 판/차량/제약/장부 버전 | 변조·미래정보 누출 없음, 무충격 등가성 |
| run_results | 원시 trace·원 장부·검열·invalid 사유·실행시간·통계 재현 명령 | 모든 팔 결과 보존, 분석 스크립트에서 다시 산출 |
| claim_record | population, independent_unit, estimand, weights, n, CI, gate, failure scope, source IDs | 외부 실측/합성/자체 실험을 구별, held-out 반증 성공 여부 표시 |

추천 검증 순서: (1) 권한·출처·원 파일 manifest, (2) T01·T02와 손계산 B01~B10, (3) T03 controller를 차용한 외생/정책 인터페이스 및 개발/검증 분리, (4) D04/D05 형식에 맞춘 시각·공간 합성 충격, (5) 현재 29대 기준 재생 및 모든 factorial 팔 pilot, (6) 독립 seed/표적/공동 원인에서 취약도와 완화 검증, (7) 다른 판으로 일반화할 때 별도 판·노출 분포 확인. 모델과 정책 구현은 연구원의 실제 환경에서 코드 버전을 고정하여 검증해야 한다.

## 10. 공개 증거의 빈칸과 조사 한계

| 필요한 자료/사실 | 결과 |
|---|---|
| 5개 자동차 지역의 실제 허브/도로/부품 공장 공동 장애 및 동시 운행·생산·복구·법 준수 로그 | not found |
| 29대 fleet의 실제 shock manifest, 동일 seed별 원 장부·작지 trace, 현재 판정 계약 | not found |
| 실제 공동 원인 및 노출 기간의 사건 비중, rare cause 배포 가중치 | not found |
| 차량 공유에 대한 실측 전파율, 도크/도로/생산 capacity damage 함수, 통지/복구 분포 | not found |
| 씨앗 논문 3편 전체 원시 자료, 정확한 코드/모형 파일과 seed를 함께 갖는 완전 공개 재현 묶음 | not found |
| Toyota 개별 생산/운송 자원의 실제 단기 복구시간; 발표된 정상화 계획과 관측의 차이 | not found |
| 각 자산의 전 파일 해시, 설치 성공, 실제 데이터 수집·정제·실행·회귀 결과 | not found; 메타데이터 및 문서 조사에 한정 |
| 외부 자료에서 확립된 자동차 29대 배차 완화 효과, joint out-of-sample rank 성능 및 CI | not found; 실제 시험 미실행 |
| 권리 명확하지 않은 저장소의 제품 내 사용·재배포 허가 | not found; 허가 확인 전 보류 |

이번 편은 공개 자산 중심의 조사로 검색의 완전성·코드 버그 전수 확인은 보장하지 않는다. 특히 Dataverse 및 씨앗 출판사 경로 일부에 접근 오류가 있었고, 자료 내부가 아니라 공개 등록 정보로 확인한 경우를 표시했다. T07은 미확정 출판 자료이며, D03의 그래프는 물리적 공급망과 의미가 다르고, D04/D05는 물리적 사고·기상/지진 노출과 운용 영향 사이 변환 계수가 없다. 이를 근거로 시간 단위·지표 정의·라이선스·실험 분모를 변경해서는 안 된다. 외부 자산의 연구 결과와 프로젝트 효과를 구별했으며, 29대 실험과 검산 프로그램의 실행은 후속 연구 작업이다.

## 11. 최종 표: 이 관점이 TAKT의 X010에 바꾸는 것 → 출처

| 권고 / 변경 | 근거 자산 및 원 URL |
|---|---|
| X010-D-R01. 도로 사건 원본·수정·실제 통지 시간을 별도 계정으로 보존 | USDOT WZDx Registry https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; Iowa 표본 https://data.transportation.gov/Roadways-and-Bridges/Iowa-4-0-Work-Zone-Data-Exchange-Feed-Example/b55b-fde7 |
| X010-D-R02. 공통 hazard footprint로 H/R/P를 공동 선택하되 용량·복구 계수는 미측정으로 명시 | USGS ShakeMap Atlas V4 https://doi.org/10.5066/P98ATOGZ ; https://usgs.github.io/pdl/userguide/products/shakemap.html |
| X010-D-R03. 네 가지 장애 상태 및 재고·BOM을 작은 독립 답지로 검산 | Snyder 2023 https://doi.org/10.1287/educ.2023.0256 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| X010-D-R04. 공통원인 CPT 및 조건부 독립을 pgmpy로 검산, 물리 DES는 유지 | https://pgmpy.org/examples/Dynamic_BN.html ; https://pgmpy.org/_modules/pgmpy/inference/dbn_inference.html ; Hosseini et al. https://doi.org/10.1080/00207543.2019.1661538 |
| X010-D-R05. 온라인 controller와 비공개 test manifest로 미래정보 차단 | Kool et al. https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| X010-D-R06. 구조 그래프, 시간 그래프, 물리 간선의 의미 구분 및 다른 topology에서 순위 반증 | https://github.com/lx249/anon-network ; https://arxiv.org/html/2401.15299v2 ; https://www.nature.com/articles/s41598-022-11522-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7546950/ |
| X010-D-R07. 양방향 실증 재현 패키지를 별도 등록하고 제한 원자료를 합성으로 위장하지 않음 | Carvalho et al. https://doi.org/10.7910/DVN/9ACLSO ; https://doi.org/10.1093/qje/qjaa044 ; https://github.com/andreabacilieri/what_do_we_really_know_replication |
| X010-D-R08. 장기 사례를 8.6일로 강제 축소하지 않고 회복 우측 검열, 동시 충격의 비가산성 자체 검증 | https://global.toyota/en/detail/251215 ; https://doi.org/10.1080/00207543.2021.1987547 ; https://portwatch.imf.org/ |
| X010-D-R09. 운송-생산망 참조 실행은 Testkistan부터, license·버전·원 입력의 차이 기록 | https://github.com/ccolon/disrupt-sc ; https://github.com/HiroyasuInoue/ProductionNetworkSimulator ; https://github.com/bstabler/TransportationNetworks |
| X010-D-R10. seed·공통원인·기준 공유 그룹 단위 분리 및 가중·짝 신뢰구간 | https://numpy.org/doc/stable/reference/random/parallel.html ; https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm |
| X010-D-R11. 29대·수요·법·장부를 보존하며 8팔×2정책에서 독립 seed 및 새 표적으로 반증 | 기존 X010 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md ; https://doi.org/10.1080/00207543.2021.1987547 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
