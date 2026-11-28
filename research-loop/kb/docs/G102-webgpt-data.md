---
id: G102-webgpt-data
question_id: G102
domain: game-design
source: webgpt-data
title: 경제 제재가 플레이를 막는 임계점
origin: platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md — 계약 실패 처벌 세기와 평판 단계 제안값
---
# G102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G102 연구보고서 — 실패 후 위험과 회복 가능성의 검증에 재사용할 수 있는 공개 자료

조사일: 2026-11-29. 대상: TAKT의 편집 가능한 공장/물류 맵, 계약, 성장, NPC 관계를 결합한 게임. 관점: 공개 데이터·벤치마크·오픈소스·재현 패키지·대회. 기존 일반 보고서는 GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md 에서 실제로 읽었다(읽은 blob SHA b1d3dd4eff28932fd2fc3e7d79c8168bdf29c007). 기존 보고서의 일반 이론, OpenTTD/ETS2, PowerWash, Cuerdo, PXI, eBay 연구 및 기존 합성 사례를 재서술하지 않고, 신규 공개 자료와 재현 절차에 집중한다. Deep Research 미사용.

## 0. 결론: 데이터의 존재와 검증 가능성을 구분하자

**1순위는 SCML(Standard) 공급망 협상 시뮬레이터와 대회 에이전트, 2순위는 TAC-SCM의 실제 대회 리플레이, 3순위는 Radkani 등의 다회차 인간 경제 게임 및 Endless Sky의 미션/평판/채무 구현과 결함 사례이다.** SCML은 공장별 현금, 계약과 위반, 파산 보고서를 생성할 수 있고 외생 계약을 직접 고정할 수 있다. TAC-SCM Prediction Challenge는 동일 로그를 재생하여 결정 시점 정보만 전달하는 독립 시험을 제공한다. Radkani 등의 연구는 자원 임계선과 행동, 신뢰를 함께 관찰하며 데이터/분석 코드의 공개 위치를 명시한다. Endless Sky는 편집 가능한 조건에 따라 미션 접근, 현금, 부채, 평판을 연결하는 게임 구현이다. 각각의 출처: https://scml.readthedocs.io/en/stable/tutorials/05.experiments.html ; https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html ; https://www.cs.utexas.edu/~TacTex/PredictionChallenge/ ; https://doi.org/10.1098/rsos.221385 ; https://github.com/endless-sky/endless-sky/wiki/CreatingMissions

그러나 이 자료를 이용해 TAKT의 벌금률이나 NPC 평판 감점치를 바로 확정할 수는 없다. **사람이 직접 플레이한 공장·물류 계약 게임에서 동일한 실패 직전 상태, 동일한 실패 충격, 여러 페널티 정책의 비교, 현금·평판·모든 제안 및 실제 이행 가능한 계약, 회복/포기 시각을 함께 갖춘 공개 데이터는 이번 조사에서 not found.** 공개 코드로 얻을 수 있는 시뮬레이션 궤적과 실제 사람의 관찰 궤적은 별개이다. 공개 패키지로 확인할 수 있는 것은 먼저 구현과 계측의 정확성, 다음은 모델 내부의 정책 효과, 마지막은 사람 행동의 대리 가설이다. 최종 플레이 값은 자체 무작위 비교를 통해 선정한다.

기존 보고서의 약점을 보완하기 위해 본문 §6에서 미수금과 일감 공급 공백을 추가한 새 합성 벤치마크를 실제 계산했다. 가상의 개발 사례 D1에서 기준 팔은 계약 전멸을 한 번 이상 경험한 확률이 100%인데도 8일 내 회복 확률은 72.4992%이다. 따라서 순간적인 계약 전멸을 영구 잠김으로 처리하면 잘못된다. 별도 스트레스 사례 H에서는 유예와 복구 계약을 합친 후보 팔도 8일 내 회복 20.58%, 연속 두 번 이상의 계약 공백 47.2%에 그쳤다. 아래 코드의 계산 결과이며 실측값이 아니다. **권고 상태는 벤치마크 도입 및 자체 계측 승인 후보, 페널티 기본값 채택 보류.**

### 0.1. 근거 등급과 감사 규칙

| 등급 | 뜻 | 이 보고서의 자료 |
|---|---|---|
| E0 직접 인과 | 목표 장르의 동일 실패 무작위 페널티 비교 및 전체 원자료 | not found |
| E1 행동 대리 | 실제 인간의 반복된 실패/손실, 선택 및 회복 관련 관측 | Radkani et al.; PED |
| E2 기계적 재현 | 코드로 상태와 충격을 고정해 정책만 변경할 수 있는 시험 | SCML, Endless Sky, TAC-SCM 서버 |
| E3 관측 대리 | 실제 거래·운영 결과이나 페널티 정책 배정이 없음 | Olist |
| E4 검증 도구 | 모델의 도달확률 및 수치 구현을 다른 구현과 비교 | PRISM/QVBS |
| E5 합성 | 저자가 만든 테스트 입력 및 정답; 실제 사람의 효과가 아님 | §6 |
| not found | 명시한 범위에서 검증할 근거를 확인하지 못함 | 존재하지 않는다는 단정 아님 |

확립은 원문에 문서화된 데이터의 구조, 해당 연구 조건에서의 관찰, 수학적 항등식에 한정한다. 관행/사례는 구현 또는 연구 대회의 규칙이다. 논쟁/미확정은 다른 장르의 사람 행동을 TAKT에 외삽하거나 대리 지표로 해석하는 주장이다. 신규 추천·수식·실험 기준은 제안이다. 자료의 공개 여부, 실제 접근 여부, 재배포 허가, 연구 결론의 재현 여부를 각각 기록한다. 홈페이지 확인과 데이터 내려받아 재분석한 것은 다른 수준이다.

검색 묶음: SCML/ANAC supply-chain negotiation bankruptcy breach financial reports; TAC SCM competition game logs prediction challenge; economic game desperation threshold trust penalty open data; platformer experience dataset death retry; open-source mission reputation debt softlock; quantitative verification benchmark suite; Olist delivery reviews. 영어 원문 및 공식 저장소 중심의 목적 표본 검색으로 체계적 문헌고찰은 아니다. 실제 제품의 계약 코드·플레이 로그·경제 설정은 이번 요청에서 조사하지 않았다. 현행 벌금, 실패당 현금 손실 분포, 유저 숙련 분포, 현재 NPC의 자금·평판 문턱: not found. 데이터 및 외부 프로그램을 직접 설치해 돌린 결과는 not found; 이 보고서에서 실행한 것은 §6의 독립 JS 열거 코드뿐이다.

## 1. 재사용 자료 카탈로그: 획득 위치·권리·크기·검증 범위

자료 ID는 본 보고서에서 새로 부여한 식별자이다. 용량이 아니라 관측 규모만 확인된 경우에는 그 사실을 표시했다. 라이선스는 해당 버전의 표시이며, 논문 라이선스를 원자료에 자동 전용하지 않는다.

| ID | 자료, 저자/연도/발표처 | 어떻게 얻는가 | 크기·관측 단위 | 라이선스/접근 | 검증할 수 있는 것 / 결정적 결손 |
|---|---|---|---|---|---|
| G102-D01 | SCML, Yasser Mohammad 및 기여자, ANAC(2019~), PRIMA 2020 튜토리얼 | https://github.com/yasserfarouk/scml ; https://pypi.org/project/scml/0.7.7/ ; 문서 https://scml.readthedocs.io/en/latest/tutorials/01.run_scml2020.html ; https://www.yasserm.com/tutorials/prima2020.html | 0.7.7 소스 배포 413.1 kB, wheel 390.6 kB; world×agent×day×contract | GPL-2.0-or-later, 공개 소스 및 PyPI | 외생 계약, 파산, 비용/수입, 위반/보상, 거래 기회. 사람의 재미/복구 인내, TAKT 물리 장비/교통은 직접 검증 불가 |
| G102-D02 | SCML Agents / ANAC IJCAI 2022 등, Mohammad 및 각 팀 | https://github.com/yasserfarouk/scml-agents ; https://pypi.org/project/scml-agents/ ; https://anac.cs.brown.edu/scml2022 | PyPI 0.5.2 wheel 45.6 MB, sdist 44.1 MB. 2022 공식 페이지의 온라인 대회 집계: Standard 1129, OneShot 643, Collusion 265회 | 배포 표기 GPL-2.0-or-later; 개별 기여물/의존성 별도 점검 | 이질적 협상 정책, 다양한 상대 및 불리한 상태에서의 선택. 대회 횟수는 공개 원시 로그 개수나 독립 표본 수가 아님; 모든 대회 원자료의 다운로드/라이선스 not found |
| G102-D03 | TAC-SCM Prediction Challenge, David Pardoe·Peter Stone, AAAI 2008 TADA Workshop, 2010 Springer LNBIP 44, 175–189 | https://www.cs.utexas.edu/~TacTex/PredictionChallenge/ ; https://www.cs.utexas.edu/~pstone/Papers/bib2html/b2hd-TADA08-pardoe.html | 샘플 로그 5게임 28 MB, 추가 16게임 92 MB; 2008 결승 3×16게임 253 MB | 대회 사이트의 공개 다운로드 링크; 로그 및 Prediction Challenge 도구의 명시적 라이선스 not found; 실제 압축 파일 다운로드 미실행 | 시계열 리플레이와 시점별 정보/가격 예측. 반사실 정책 변경 후 궤적, NPC 평판 문턱, 사람 행동은 검증 불가 |
| G102-D04 | TAC SCM Java 서버/에이전트 라이브러리, TAC 프로젝트, SourceForge | https://sourceforge.net/projects/tacscm/ 에서 Browse Code | 공개 배포 페이지의 정확한 파일 용량·인스턴스 수 not found; 상태 Beta, 마지막 갱신 표시 2013-04-24 | BSD License(프로젝트 페이지 표기); 실제 소스 파일별 notice 확인 필요 | 옛 경제 대회 재실행 또는 포맷 파서 검증 후보; 오래된 런타임 호환성과 서버-로그 버전 대응 not found |
| G102-D05 | Radkani, Holton, De Courson, Saxe, Nettle (2023), Royal Society Open Science 10(7), 221385 | https://osf.io/kf87e/ ; https://doi.org/10.6084/m9.figshare.c.6742201 ; https://eprints.ncl.ac.uk/293004 ; 원문 https://doi.org/10.1098/rsos.221385 | 영국/미국 성인 1000명, 네 실험; 사람×라운드와 8명 집합 단위 | 논문 CC BY 4.0; 데이터/코드 제공을 저자가 명시. OSF 페이지 파일 목록 및 Figshare DOI 응답 미확인, 개별 파일 라이선스·용량 not found | 자원 부족, 처벌, 위험한 선택, 신뢰의 시간 변화. 공장 계약·현금 상환·계약 전멸 필드는 없음 |
| G102-D06 | Platformer Experience Dataset (PED), Karpouzis, Yannakakis, Shaker, Asteriadis (2015), IEEE ACII, Xi'an | https://ped.institutedigitalgames.com/ ; https://ped.institutedigitalgames.com/dataset-description/ ; 안내 다운로드 https://institutedigitalgames.com/PED/index.php/10-2/ | 58명, 321 게임, 6시간 이상 기록; 참가자×레벨×타임스탬프 사건 | 공개 접근 및 연구 인용 요구가 명시됨; 안내 다운로드 링크 열기 실패. 현재 파일 접근성, 정식 재배포 라이선스·바이트 크기 not found | 실패/사망·레벨 완료·움직임과 도전/좌절/몰입 측정 도구 검증. 동일 경제 충격 후 벌금 비교 아님 |
| G102-D07 | Endless Sky, Michael Zahniser와 기여자, 공개 게임/미션 편집 위키 | https://github.com/endless-sky/endless-sky ; https://github.com/endless-sky/endless-sky/wiki/CreatingMissions ; https://github.com/endless-sky/endless-sky/wiki/Player-Conditions | 저장소 버전별 파일/미션 수 및 압축 용량 not found; 테스트 단위는 저장 상태×미션 설정×이벤트 | 소스 GPL v3, 자산은 다양한 CC/PD 라이선스; https://github.com/endless-sky/endless-sky/blob/master/copyright | 조건부 일감 개방, 미션 실패, 현금/부채/평판의 연결 및 잠김 회귀 테스트. 실제 플레이 실험 로그 및 평균 회복 시간 not found |
| G102-D08 | Olist Brazilian E-Commerce Public Dataset, Olist, Kaggle 데이터 공개 | https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce (또는 https://www.kaggle.com/olistbr/brazilian-ecommerce) | 2016–2018 브라질 시장의 약 100,000 주문; 주문/주문품목/판매자/결제/리뷰 등 | 원 제공자 카드 CC BY-NC-SA 4.0; 공개 다운로드 메뉴, 이용 약관/로그인 확인 필요. 원본 ZIP 크기 not found | 납기/배송/고객 평가의 연관성 및 주문 데이터 조인. 실제 판매자 가용 현금, 신규 제안의 모집단 및 탈락·벌금·회복정책의 무작위 자료 아님 |
| G102-D09 | PRISM 4.0, Marta Kwiatkowska, Gethin Norman, David Parker (2011), CAV; PRISM Benchmark Suite (동 저자, 2012), QEST | https://www.prismmodelchecker.org/download/ ; https://www.prismmodelchecker.org/benchmarks/ ; https://github.com/prismmodelchecker/prism-benchmarks/ | DTMC/MDP/CTMC/PTA/SMG의 모델·속성; 현재 전체 파일 수·용량 not found | PRISM GPL v2, 벤치마크 CC BY 4.0; https://www.prismmodelchecker.org/download/ ; https://www.prismmodelchecker.org/benchmarks/ | 첫 회복 도달확률, 위험 상태 도달확률, 누적 미회복 비용의 구현 확인. 사람이 선택할 행동의 전이확률은 보정하지 못함 |
| G102-D10 | QVBS/QComp, Hartmanns, Klauck, Parker, Quatmann, Ruijters (2019), TACAS, LNCS 11427, 344–350 | https://qcomp.org/benchmarks/ ; https://qcomp.org/benchmarks/about.html ; https://link.springer.com/chapter/10.1007/978-3-030-17462-0_20 | 발표 당시 72 모델(현재 수치 아님); 모델·파라미터·질의·도구 결과, 수백~수십억 상태로 확장 가능한 사례 포함; 현재 압축 용량 not found | 모델/데이터 CC BY 4.0 | 독립 검증기 결과 비교, 경계·희귀 사건·상태공간 확장. 게임 경제의 실측 전이 또는 플레이테스트가 아님 |

위 표의 크기 및 라이선스에 대한 사실은 각 행의 원본 배포 페이지에서 확인하거나, 원본 링크가 응답하지 않은 때 검색 엔진의 제공자 페이지 발췌에서 확인했다. PED 및 OSF/Figshare의 원자료 링크 실패를 숨기지 않는다. 특히 D03 로그와 D04 BSD 코드를 같은 라이선스로 취급하지 않는다. GPL 도구는 독립 시험 환경으로 실행하는 것을 우선하며, 제품 소스에 코드 또는 자산을 복사하는 경우 권리 검토가 필요하다. 상업 제품에 쓰는 Olist 파생 데이터는 NC 조건과 충돌할 수 있으므로 별도 허가를 확인한다. 라이선스 원문: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html ; https://www.gnu.org/licenses/gpl-3.0.html ; https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc-sa/4.0/ . 이것은 법률 자문이나 통합 허가가 아니다.

## 2. (a) 관측 단위와 정보 시점을 공개 자료의 스키마로 검증

기존 보고서에서 정의한 계약 실패와 복구를 데이터 계약으로 구체화한다. 목적은 정산된 과거 성공 계약만 보고 모든 계약의 가능 여부를 추정하는 오류를 막는 것이다.

| 단위 | 고정할 키와 시간 | 관측 정보 및 검증 방법 |
|---|---|---|
| world | engine_commit, map_hash, config_hash, scenario_id, seed/외생 tape ID | SCML의 params/info, TAC 경기 ID를 참고하여 맵/규칙/상대의 버전 구별 |
| 실패 에피소드 | world_id, player_id 또는 agent_id, failure_id, snapshot_hash, t0, arm | 실패 직전 상태, 실패 유형/손실, 의도적 실패/외부 충격 구분; 사람 실험의 최초 배정 사건을 분모로 |
| 결정 기회 | episode_id, decision_id, t_dec, I(t_dec), npc_id, offer_id | 공표 시각, 제안 만료, 자금·기술·평판 문턱, 보상/납기, 알려진 미수금과 실제 현금의 구별 |
| 계약 사건 | offer_id, contract_id, actor, signed_at, delivery_due, executed_at, breach_type, breach_severity, nullified_at | SCML의 contracts/breaches처럼 계약 체결, 취소, 미이행, 파산의 경로를 분리 |
| 현금·평판 사건 | ledger_id, t_post, debit/credit, cash, penalty_due, debt, rep_before/after, npc_group, report_visible_at | 선수금/미수금/정산 및 평판 증거가 언제 관측됐는지 기록 |
| 사람 사건 | session_id, participant_id, t_wall, actions, retry, exit/reload, end_reason, survey | PED의 시각이 있는 실패/완료/행동/설문을 참고. 무행동·종료·실패를 같은 사건으로 세지 않음 |

스키마의 근거(표 자체는 제안): https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html ; https://scml.readthedocs.io/en/stable/tutorials/05.experiments.html ; https://www.cs.utexas.edu/~TacTex/PredictionChallenge/ ; https://ped.institutedigitalgames.com/dataset-description/

**정보 누출 시험**: 계약 배송 시점 t_due와 알려진 시점 t_reveal을 별도 저장한다. 실제 현금 정산·후속 평판·향후 NPC 제안의 실현값은 당시 정보 I_t에 넣지 않는다. 계약 후보가 미래에 제시될지 알 수 없는 경우, 정책은 알려진 확률/규칙만 사용한다. SCML 외생 계약에는 revelation_time이 명시되고 TAC 리플레이 대회는 날별 메시지를 순서대로 제공한다. 출처: https://scml.readthedocs.io/en/stable/tutorials/05.experiments.html ; https://www.cs.utexas.edu/~TacTex/PredictionChallenge/predictionChallenge.pdf

제안하는 단위 테스트는 다음과 같다. 동일 시점까지의 정보가 완전히 같고 미래 tape만 다를 때 정책 결정도 같아야 한다(같은 정책 난수까지 고정). 오라클의 결정만 달라지는 것은 허용한다. 미래 공개 예정 계약을 미리 계산한 회복 가능성은 오라클 진단 값으로 표시한다. 플레이어가 실제로 선택할 수 있다는 주장과 구분한다.

### 2.1. 분모를 명시한 지표

SCML의 FinancialReport에 문서화된 위반 지표는 다음과 같다. 출처: https://scml.readthedocs.io/en/latest/autoapi/scml/scml2020/index.html ; https://scml.readthedocs.io/en/stable/autoapi/scml/oneshot/common/index.html

$$
b_t = \frac{N^{breached}_t}{N^{signed}_t},\qquad
\ell_t = \frac{\sum_{h\le t} \ell_h}{N^{signed}_t}
$$

여기서 N_signed는 지금까지 서명한 계약 수 [건], N_breached는 문서상 위반 횟수 [건], ell_h는 계약 위반 심각도 [무차원, 로그 정의 0~1], b와 평균 심각도는 무차원이다. 실제 구현이 계약당 복수 위반 사건을 어떻게 세는지 버전별 확인하며 N_signed=0에서는 정의되지 않음으로 표시한다. 이 지표의 값은 NPC의 믿음 그 자체가 아니며, 신규 업체의 평판·최신성·관련성은 별도 정책으로 정해야 한다. SCML 계약 위반 로그의 level 범위는 https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html 에서 확인하였다.

한 계약을 수락하기 위한 현금 필요량은 계약 기간 내 최악 누적 부족액으로 정의할 수 있다(본 보고서의 제안, 원장 항등식):

$$
K_j(t)=\max_{0\le h\le H_j}\left[ \sum_{u=0}^h(O_{j,t+u}-R_{j,t+u}) \right]_+
$$

O,R은 시점별 현금 지출/수령 [CU], H_j는 계획된 실행 및 정산 창 [일 또는 틱], [x]_+는 max(x,0), K_j는 필요한 선행 유동성 [CU]. 지급일/지출일이 불확실하면 당시 정보로 조건부 분포를 구하고 보수적 분위수 K_j를 사용한다(분위수 수준은 play-design, 실측 최적 수준 not found). 계약 외 고정비·다른 진행 계약의 현금 의무도 포함한 전체 포트폴리오 계산을 별도로 수행한다. 원문 데이터에서 수입/지출 시점과 계약을 연결하는 근거는 SCML 문서 https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html 및 TAC 리플레이 https://www.cs.utexas.edu/~TacTex/PredictionChallenge/ 이며 이 식은 두 도구의 원래 목적함수를 인용한 것이 아니다.

제안 J_t는 당시 플레이어에게 실제 제시된 계약 집합, X_j(s_t)=1은 안전·물리·설비·시간상 가능, C_t는 가용 현금 [CU], R_n(t)는 NPC 또는 계약군별 관측 평판, theta_j는 진입 문턱, m_j는 당시 정보에서 추정한 순기여 [CU]라고 하자. 재정·물리적 제약을 통과하면서 지속가능한 계약의 예시 정의는

$$
A_t=\{j\in J_t: X_j(s_t)=1,\ C_t\ge K_j(t),\ R_{n(j)}(t)\ge\theta_j,\ m_j(t)>0\},\quad
a_t=|A_t|.
$$

a_t는 계약 수 [건]. m_j>0은 가상의 수익성 필터이며 적격 계약의 법적/기술적 의미와 다르므로 실험에서는 수익성 필터 전후를 모두 기록한다. 반드시 손해를 감수하는 시정 계약이 존재할 수도 있다. 제안이 없어서 J_t=∅인지, 제안이 있으나 각 필터에서 사라진 것인지, 이미 진행 중이라 새로운 제안을 받을 필요가 없는지 따로 기록한다. J_t와 A_t의 실제 모집단을 기록하지 않은 공개 자료에서 체결 건수=0을 A_t=0으로 간주할 수 없다. 참고되는 관찰 구조: https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html ; https://github.com/endless-sky/endless-sky/wiki/CreatingMissions .

## 3. (b) 자원별 재현 절차와 실제 알려진 결함

### 3.1. SCML: 가장 가까운 거래 경제 스트레스 시험

Mohammad, PRIMA 2020 Automated Negotiation in Supply Chain Management 튜토리얼 및 공식 SCML 문서에 따르면 공장 에이전트가 공급/판매를 협상한다. Standard는 장기 계약과 생산 스케줄까지 고려하는 실험에 적합하다. OneShot은 장기 계획의 단순화가 있으므로 지속적인 회복 평가의 기본 환경으로 부적합하다. 출처: https://www.yasserm.com/tutorials/prima2020.html ; https://scml.readthedocs.io/en/latest/tutorials/01.run_scml2020.html

**획득 및 버전 고정 예시(실행하지 않은 외부 도구 명령, 공식 문서/PyPI 기반):**

~~~sh
python3.11 -m venv .venv-scml
. .venv-scml/bin/activate
python -m pip install 'scml==0.7.7'
python -m pip freeze > requirements-lock.txt
python -m pip download --no-deps 'scml==0.7.7' -d artifacts
sha256sum artifacts/*
~~~

원 출처 https://pypi.org/project/scml/0.7.7/ 는 wheel의 SHA256을 77ec54958bcb12360cdc44276e3e0c830b06d66f412a5438969b7045629bf84a 로 표시한다. 소스 배포 SHA256은 24da1e601dd1e20b1a089d70de5e33ccca04448a6e79dcafb2bd0cd44b785b47 이다. 의존성 버전도 고정한다. SCML Agents 0.5.2의 wheel은 37c8a89af2e11c6be0d262c269fa8193cf75ce51cc36ada8ab12dad2d5eb127b 로 표시되지만 SCML 0.7.7과의 호환성은 미시험이다. 함께 설치하기 전에 지원되는 버전 조합을 확인하며 자동 업그레이드로 세계 규칙이 바뀌면 실험을 중단한다. 출처 https://pypi.org/project/scml-agents/ .

공식 로그 문서의 SCML2023World 예시는 다음 흐름을 제공한다: generate에서 agent_types, n_steps, n_processes를 선택 → world.run() → negmas.save_stats(world, world.log_folder). 더 정밀하게는 생성기를 거치지 않고 profiles와 exogenous_contracts를 world 생성자에 직접 주입할 수 있다. 생성기의 난수 시드만 동일하게 설정하는 것보다 두 팔의 외생 계약을 명시적으로 같게 하는 것이 이 연구에는 적합하다. 해당 문서는 SCML2023World와 2024 world를 함께 다루므로 클래스별 API를 확인해야 한다. https://scml.readthedocs.io/en/stable/tutorials/05.experiments.html ; https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html

| 파일/기능 | 관측 및 재현 요구 |
|---|---|
| params.json / info.json | 생성 설정, 계약 공개 정책, 생산비·프로필·상대 배치. 직접 생성 시 입력 사본과 해시도 보관 |
| stats.csv / stats.json | world·product·agent의 일별 통계; 개별 업체 현금/재고/파산 상태를 점검 |
| negotiations.csv | 협상 시작·종료·실패 여부와 상대 및 제안; 전체 제안 이벤트는 별도 로그를 켜야 함 |
| contracts.csv / breaches.csv | 계약·위반 키로 조인하고 원인(재고/자금), 심각도, nullification 시각 추출 |
| events.json | 세부 사건을 이용해 동일 틱 순서와 원장 대사를 수행 |
| FinancialReport, on_agent_bankrupt | 공개된 보고 시점, 자금 부족·위반 정보, 파산으로 취소되는 후속 계약과 보상 확인 |

출처: https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html ; https://scml.readthedocs.io/en/latest/autoapi/scml/index.html ; https://scml.readthedocs.io/en/latest/autoapi/scml/scml2020/index.html

검증 설계(제안): (i) 동일 공장 구성, 동일 외생 납품/조달, 같은 상대 알고리즘, 동일 실패 사건을 사전에 고정한다. (ii) 실패한 에이전트의 추가 징수 시점과 복구 계약의 접근조건만 바꾸는 독립 어댑터를 작성한다. (iii) 원 엔진의 파산·위반·보상 규칙을 바꿔야 한다면 코드 차이와 새 규칙을 공개하고 SCML 원래 순위와 혼동하지 않는다. (iv) 대회 에이전트는 초보 플레이어의 대체물이 아니라, 불리한 상대/공급 조건을 다양화하기 위한 정책 집합으로 사용한다. 예를 들어 기존 경쟁 연도와 새 연도를 분리하고 프로필과 에이전트 유형까지 별도 holdout으로 지정한다. 2022 대회 원본 로그 전체는 not found이며 공개 코드로 생성한 신규 로그가 과거 대회의 실측 복원이라고 주장하지 않는다. https://github.com/yasserfarouk/scml-agents ; https://anac.cs.brown.edu/scml2022

**확인된 결함과 계측 위험**

| 사례 | 공식 근거 | TAKT에서 얻는 시험 |
|---|---|---|
| SCML 0.3.0 (2020-07-02) 변경 기록 | 생산 비용 차감 문제로 이전 시뮬레이션에서 공장 생산비가 모두 0으로 계산되었다고 명시. https://pypi.org/project/scml/0.3.0/ | 정상·실패·부분 납품에서 실제 비용이 한 번만 부과되는지 원장 단위 시험. 과거 결과를 무검증 재사용하지 않음 |
| 2022-05-18 공식 대회 공지 | scml 0.5.5 등으로 점수 계산 버그를 수정했다고 공지. https://anac.cs.brown.edu/scml2022 | 외부 승자 점수가 정답은 아님. 원시 비용·성공 수부터 독립 재계산 |
| compact/log_negotiations | 공식 로그 문서에서 대회 compact 기본값은 True, 전체 협상 사건 기록은 기본 꺼짐; 상세 로그는 속도/메모리에 영향. OneShot의 breaches.csv는 항상 빈 파일로 설명 | 협상 로그가 비어도 위반 0 또는 제안 0으로 코딩 금지. 계측 누락 플래그; 로그 온/오프 결과 동일성 시험 |
| events.json | 문서에 JSON 배열로 정규화해야 하는 출력 형식이 설명됨. https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html | 파서가 마지막 사건을 조용히 버리지 않는지 확인. 버전별 fixture 작성 |
| 대회 에이전트 README | 2025 결과 설명 안의 예시 호출 일부가 2024년을 넘기는 문서 불일치. https://github.com/yasserfarouk/scml-agents | 연도와 실제 로딩 클래스명 및 버전 확인; 코드와 설명의 일치 여부를 검사 |

마지막 항목은 문서 불일치이지 경기 결과 자체가 잘못됐다는 증거는 아니다. 현재 버전의 미해결 생산비/점수 오류 재현은 not found. 중요한 점은 과거 버그를 근거로 코드에 대한 독립 검사 체계를 만드는 것이다.

### 3.2. TAC-SCM: 같은 정보에서 예측을 평가하는 리플레이 벤치마크

David Pardoe & Peter Stone, The 2007 TAC SCM Prediction Challenge, AAAI Workshop on Trading Agent Design and Analysis 2008; 확장판 Springer LNBIP 2010, 44, 175–189. https://www.cs.utexas.edu/~pstone/Papers/bib2html/b2hd-TADA08-pardoe.html ; https://www.cs.utexas.edu/~TacTex/PredictionChallenge/

대회는 완제품 및 부품의 현재·미래 가격 예측을 분리한다. 게임 서버에서 재생한 기존 경기의 메시지로 SCMPredictionAgent가 당시 알 수 있던 정보를 제공한다. 공식 TacTex 설명의 경기 스케일은 경쟁 제조업체 6개, 220 시뮬레이션 일, 각 일당 실제 15초이다. 따라서 물류 엔진의 30초 틱이나 TAKT에서 한 시간의 실제 플레이와 직접 환산할 수 없다. https://www.cs.utexas.edu/~TacTex/tacscm.html ; https://www.cs.utexas.edu/~TacTex/PredictionChallenge/predictionChallenge.pdf

획득: 공식 페이지의 Sample game logs 링크에서 5개 세트와 추가 16개 세트를 받고, 2008 Final Round 섹션에서 별도 48게임을 받는 방식이다. 같은 페이지의 standalone parser, JavaDocs 및 SCMPredictionAgent 소스/바이너리 링크를 같이 기록한다. 이번 조사에서 압축 파일 자체의 접근 성공, 파일 SHA, 상세 라이선스, 전체 현금/위반 필드의 실제 존재 여부: not found. 따라서 '다운로드 링크 확인' 상태로 등록하고 실제 파일을 얻으면 판/일/에이전트/메시지 방향/계약 ID 필드를 확인한다. 공개된 서버 소스 BSD 표기는 로그의 재배포 허가와 별도이다. https://sourceforge.net/projects/tacscm/

대회의 예측 평가를 재사용할 때는 기준 가격 B_j>0 [게임 화폐/개]로 정규화한 오차를 쓰는 것이 가능하다.

$$
\operatorname{NRMSE}
=\sqrt{\frac{1}{N}\sum_{i=1}^{N}\left(\frac{\hat p_i-p_i}{B_i}\right)^2}.
$$

p_i, hat p_i는 실현/예측 가격 [화폐/개], N은 실제 평가된 질의 수, B_i는 기준 가격, 결과는 무차원. 공식 규격이 정한 base price 대비 RMS 오차의 일반 표현이며 항목별 가중·결측 처리까지 원 대회 구현과 맞췄다는 뜻은 아니다. https://www.cs.utexas.edu/~TacTex/PredictionChallenge/predictionChallenge.pdf

2008 공개 결승 결과 중 현재 완제품 가격 RMS 오차는 TacTex 0.04779, DeepMaize 0.05130, Botticelli 0.05310으로 표기돼 있다. 분모/스케일은 위 대회 규격의 기준 가격이며 플레이어 회복률이 아니다. 미래 완제품 가격의 세 수치는 각각 0.08726, 0.09750, 0.09934. 출처 https://www.cs.utexas.edu/~TacTex/PredictionChallenge/ . 이 결과는 가격 예측을 별도 검증하는 사례로만 쓴다. 게임 수익·승자 순위를 예측 정확도나 게임성의 대체로 사용하지 않는다.

TAKT에서는 snapshot→관측된 정보→예측→다음 사건 공개 순서를 리플레이 방식으로 구현한다. 같은 테이프에서 추정한 현금 부족·계약 수락 확률을 채점하고, 행동을 바꾸었을 때 상대나 수요가 바뀌는 반사실 실험에는 원래 로그를 강제로 따라가지 말고 살아 있는 시뮬레이터를 사용한다. 실제 시장이 내 행동과 독립이라는 가정을 할 때만 외생 스트림이 그대로 고정될 수 있다. 대회 로그의 알려진 결함으로 문서화된 데이터 누락/파서 오류는 not found; 오래된 서버/라이브러리의 실행 환경과 로그 일치 여부는 미검증이다.

### 3.3. Endless Sky: 미션 접근과 평판에 의한 잠김의 공개 구현

공식 위키의 미션 action에는 수락 시 지급 또는 실패 시 차감되는 payment, fine 및 debt가 있다. v0.10.7부터 debt는 시작 현금 지급 없이 부채를 만들 수 있고, 기간 기본값은 365일이라고 문서화된다. fine에 대해서는 고이율 60일 대출로 처리하는 구현 설명이 있다. NPC 정부별 reputation 조건 및 미션 offered/active/done/failed/declined 상태가 조건으로 노출된다. 이는 구현 설정이지 추천하는 산업·게임 상수는 아니다. https://github.com/endless-sky/endless-sky/wiki/CreatingMissions ; https://github.com/endless-sky/endless-sky/wiki/Player-Conditions

확인한 설계 결함 보고서: 저장소 Issue #9592, Rework Reputation System, https://github.com/endless-sky/endless-sky/issues/9592 . 이 이슈 작성자는 평판 개선 수단이 부족하고 일부 세력은 평판을 잃은 뒤 복원 경로가 없으며, 여러 미션 문자열에 평판 검사 조건이 흩어져 있어 예상하지 못한 퀘스트 접근 차단이 생길 수 있다고 지적한다. 이는 원 개발 저장소의 결함/설계 논의이며, 사용자 모집단의 발생률 또는 현재 버전의 재현 성공을 보고한 통제 실험은 아니다. 릴리스 노트에도 장비 조건으로 인한 잠재 soft-lock의 수정 사례가 있다. https://github.com/endless-sky/endless-sky/releases . 해당 문제가 벌금 때문에 발생했다는 뜻은 아니다.

제안하는 회귀 fixture:
- 실패한 미션은 한 번만 벌금을 부과해야 한다(저장/불러오기/동일 이벤트 재전송 포함).
- 자금이 부족해도 벌금 채무가 생성되며 부채 상환과 일감 수락이 상호 교착하지 않는지 검사한다.
- 각 NPC/팩션의 부정 평판 임계치 바로 아래/같음/위에서 전체 미션 조건을 검사한다.
- 평판 악화가 개선 미션을 잠가서 회복 경로의 순환 의존성이 생기는지 의존 그래프를 검사한다.
- 맵 편집으로 유일한 복구 계약 출발점이나 필수 자산이 삭제되면 실제 적격 계약 수를 재계산한다.

획득은 저장소 clone/릴리스로 가능하며 라이선스 정보는 https://github.com/endless-sky/endless-sky/blob/master/license.txt ; https://github.com/endless-sky/endless-sky/blob/master/copyright 에 있다. 특정 세이브와 미션 모드의 재현 패키지, 해당 결함의 확정 발생률, 실측 회복 시간 및 전체 로그는 not found. 따라서 우리 제품에 위키의 수치/코드를 그대로 가져오는 대신 실패 조건 회귀 테스트를 독립 구현하는 편을 제안한다.

## 4. (c, d) 사람과 실제 시장의 공개 데이터: 얼마나 직접적인가?

### 4.1. 가장 유용한 신규 인간 경제 게임: Radkani 등

S. Radkani, E. Holton, B. De Courson, R. Saxe, D. Nettle (2023), “Desperation and inequality increase stealing: evidence from experimental microsocieties,” Royal Society Open Science 10(7), 221385. 원문 https://doi.org/10.1098/rsos.221385 ; 저자 기관 저장소 https://eprints.ncl.ac.uk/293004 ; 본문 검색 제공 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10354492/ . 데이터와 분석 코드 https://osf.io/kf87e/ 및 보충자료 https://doi.org/10.6084/m9.figshare.c.6742201 .

핵심은 자원 문턱 아래에서의 반복 손실이 안전한 행동을 유리하게만 만드는 것이 아니라 위험한 행동의 유인을 바꿀 수 있다는 검증 가능한 행동 가설이다. 4개 실험, 1000명, 8명 단위 집합에서 4명 상호작용 그룹을 구성한다. 참가자는 자기 자원은 알지만 타인의 자원량을 알지 못하고 행동 후 결과를 받는다. 연구 1~3의 실제 라운드는 8–16회, 연구 4는 12회. 참가자 행동과 타인에 대한 신뢰(10점 척도)를 관측한다. 출처: 위 논문 실험 방법 및 표 2.

| 조건 | 원 연구의 처리 수치(게임 점수와 실제 화폐 구분) | TAKT 전용 가능성 |
|---|---|---|
| 연구 1–2 | 임계 자원 100점, 기준 초기 100점; 환산 2 pence/점, 문턱 미달 라운드당 50 pence 감액 | 문턱의 존재 유무를 바꾸는 처리 설계 참고. CU 환산 불가 |
| 연구 3 | 문턱 200점, 초기 자원 180/190/200점; 처벌 −15점 또는 −30점; 1 cent/점, 문턱 미달 라운드당 20 cents 감액 | 동일 자원층에서 제재 강도와 임계 여부를 분리하는 설계 참고 |
| 연구 4 | 초기 동일 분포 205점 vs 불균등 180/190/220/230점, 임계 200점(임계 없음 조건도 있음) | 맵별 초기 자산 격차 및 회복 시점의 시간 변화를 시험하는 설계 참고 |
| 연구 3 결과 | 문턱 조건×200점 미만 상호작용 OR 3.05, 95% credible interval 1.38–6.75 | 해당 과제에서 위험 행동이 문턱에 반응했다는 근거. 게임 계약 포기/파산 확률이 아님 |
| 연구 3 반대 결과 | 처벌 강도×문턱 조건 상호작용 OR 0.58, 95% credible interval 0.17–1.97, BF 0.93 | 처벌에 둔감하다는 예측을 지지하지 않음. 가혹한 벌금이 무효라고 일반화 금지 |

수치 출처: https://doi.org/10.1098/rsos.221385 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10354492/ . 여기서 OR은 승산비이며 비율의 분모는 1−p, 즉 OR=[p1/(1−p1)]/[p0/(1−p0)]이다. Bayesian credible interval을 빈도주의 신뢰구간으로 잘못 읽지 않는다. 연구의 행동은 협력·혼자 일하기·위험한 탈취 선택이며, 계약을 수행하는 게임과 동일하지 않다.

**알려진 한계:** 연구 4의 초기 불균등 조작은 진행 중 회복과 자원 감소로 약해졌다. 전체 라운드 사전등록 분석의 여러 예측이 지지되지 않았고 앞 네 라운드를 따로 살핀 분석은 사후 분석이다. 비활동 참가자는 자동으로 혼자 일하기로 처리되었으며 실제 라운드 4회 미만 완료자는 분석에서 제외되었다. 따라서 복구 도중 중단자를 제외하거나 비활동을 자발적 행동으로 간주하면 편향될 수 있다. 출처: 위 원문의 methods, study 4 results/discussion. 원문 검색 발췌 및 기관 저장소의 데이터 제공 문구를 확인했으나, OSF 파일 목록은 텍스트를 얻지 못했고 Figshare DOI는 cache miss였다. 실제 파일 라이선스와 변수명, 파일 크기 및 원자료 재분석은 not found. 논문 자체의 CC BY 4.0 표시는 https://eprints.ncl.ac.uk/293004 에서 확인했다.

획득 후 분석 계획: player×round별 자원과 다음 선택·신뢰를 시점순으로 복원한다. 자원 문턱 아래로 처음 진입한 라운드 t0에서 기준/처리군별 최초 회복 t_r(다시 문턱 이상)에 대한 제한 평균, 회복 전 이탈 및 반복 위험행동 비율을 계산한다. 원 연구의 여러 처리군을 그대로 유지하고 원 연구와 동일하게 집합 단위 상관을 반영한다. 최초 문턱 미달 진입이 처치 이후에 결정될 경우 그 부분집합의 직접 인과 해석은 제한한다. 전체 배정 단위의 ITT 효과와 사건 후 조건부 연관성을 별도로 보고한다. 같은 실패 상태에서의 계약 기회와 NPC별 자격 변화는 기록 대상이 아니므로 우리 문제의 직접 검증은 not found.

### 4.2. PED: 실패 후 행동 코딩 및 UX 계측의 테스트 데이터 후보

Karpouzis et al. (2015), IEEE ACII, Platformer Experience Dataset. 저자 데이터 설명 https://ped.institutedigitalgames.com/dataset-description/ ; 홈페이지 https://ped.institutedigitalgames.com/ . 58명(22–48세, 남성 28명)이 참여하여 321 게임을 기록했다. 두 레벨 A/B를 순차 수행하고 레벨당 세 번의 완료 기회를 주었다. 각 레벨 후 몰입·좌절·도전 항목을 0–4로 답하고 두 레벨에 대한 비교 응답도 받았다. 사건 데이터에는 사망 원인과 레벨 완료, 이동 사건이 포함된다.

재사용은 참가자별 A/B와 사건 시각을 복원해 실패→다음 행동→완료 또는 중단을 코딩하는 파서를 검증하는 데 한정한다. 다음 식은 본 보고서의 제안이며 원 자료에서 그대로 공개된 효과 크기가 아니다.

$$
p_{\mathrm{retry}}(\tau)=\frac{\#\{\text{실패 뒤 }\tau\text{ 이내 새 시도가 확인된 에피소드}\}}{\#\{\text{추적 대상 실패 에피소드}\}}.
$$

tau는 사전에 정한 관측 창 [초/분], 분자는 실패 직후 새 시도, 분모에는 회복하지 못한 에피소드 및 검열 상태도 표시한다. 강제로 세 번 기회를 부여하는 프로토콜에서 자연스럽게 다시 시도할 확률을 구했다고 해석할 수 없다. 참가자와 레벨을 독립 사건으로 과대 계수하지 않는다. 두 레벨의 설계 차이와 숙련 순서도 교란 요인이다. 로그 파일 자체를 확보하지 못했으므로 스키마의 개별 이벤트 ID, 재시도 추출의 실측 정확성, 명시적 데이터 라이선스·재배포 허가 및 TAKT와 매칭된 실패 이후 궤적은 not found. 영상의 얼굴 등 개인정보 관련 항목을 TAKT 계측의 필수 항목으로 옮기지 않는다.

### 4.3. Olist: 실패(납기)와 피드백의 현실 대리 검증

공급자 원 데이터 카드에 따르면 약 10만 주문, 2016~2018, 익명화된 브라질 전자상거래 기록이다. 고객 주문, 상품/판매자, 가격·결제·운송, 평가 정보가 있다. 한 주문에 여러 판매자가 있을 수 있고, 리뷰는 상품 판매자 단위와 반드시 일치하지 않는다. 카드에는 이전의 분류 데이터가 Version 6에서 제거되었으며 구버전 자료를 참조하라는 공지가 있다. https://www.kaggle.com/olistbr/brazilian-ecommerce . 원 제공자의 카드에서 라이선스를 CC BY-NC-SA 4.0으로 확인했다. 제3자 미러의 다른 라이선스 표기를 신뢰하지 않는다. 카드 본문 검색 발췌는 있었지만 상세 다운로드 페이지는 읽을 수 있는 줄을 제공하지 않아 실제 원본 파일은 이번에 재분석하지 않았다.

재현 절차(제안): Kaggle에서 제공자 원본 다운로드 및 버전·해시 고정 → 주문 ID 단위 중복 제거 규칙 → 배송 완료/취소/미배송 분리 → 주문 단위 리뷰와 단일 판매자 주문을 연결 → 구매시점이 아닌 결과/리뷰 공개 시점에 평가를 갱신 → 이후 기간의 관측 체결 주문 수와 비교. 다중 판매자 주문은 별도 표에서 보고하며 제외 비율을 공개한다. 미완료 배송이나 리뷰 무응답은 납기 준수로 코딩하지 않는다.

$$
d_i=t_i^{actual}-t_i^{promised},\qquad
\hat p_{\mathrm{late}}=
\frac{\sum_{i\in D} 1(d_i>0)}{|D|}.
$$

d_i는 납기 지연 [일], D는 실제/예정 배송 시각을 모두 관측한 주문 집합, p_late는 그 집합의 비율이다. 전체 due-order 지연/실패율과는 다르므로 취소·미배송 수와 분모 전체도 별도 기록한다.

$$
\overline{q}_{g,h}=\frac{\sum_{i\in V_{g,h}}q_i}{|V_{g,h}|}.
$$

q_i는 리뷰의 원 척도 점수, V_g,h는 판매자 g, 사전 정의된 기간 h 내 유효 리뷰를 받은 단일 판매자 주문 집합, h는 일/주, 분모는 유효 리뷰 수. 해당 실제 스키마의 필드명·점수 범위·행 수는 원본 취득 후 점검한다. 리뷰가 없을 때 q_i=0으로 가정 금지. d와 q의 관계 또는 이후 주문 변화는 관찰 연관성이다. 지급금이 실제 판매자 지갑에 입금된 시각, 재고/부채, 제안받았지만 거절된 주문, 후보 계약 모집단, NPC의 진입 문턱, 동일 실패 후 비교 팔, 타 고객에게 알려지는 평판 경로: not found. 관측 결제액을 판매자 현금이나 순이익으로 쓰지 않는다. 게임의 기본 벌금액/상환율로 전용하지 않는다. 근거: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce .

## 5. (b, e) 확률 검증 도구로 '계약 공백=게임 오버' 오류를 찾는다

PRISM 및 QVBS는 실제 사람 데이터가 아니다. Kwiatkowska, Norman, Parker (2011), PRISM 4.0, CAV; 동 저자 (2012), PRISM Benchmark Suite, QEST. Hartmanns et al. (2019), The Quantitative Verification Benchmark Set, TACAS. 출처 https://www.prismmodelchecker.org/about/ ; https://www.prismmodelchecker.org/benchmarks/ ; https://qcomp.org/benchmarks/about.html ; https://www.prismmodelchecker.org/bibitem/HKPQR19/ .

상태 s에는 현금, 채무, 평판, 남은 자원/시간, 공개된 제안, 미수금 일정, 진행 계약을 넣는다. 미회복 상태를 종료 시간 H까지만 관찰하며, 계약 공백 동안에도 대기, 자산 매각, 예정 입금, 다른 합법적 수입을 허용한다. 안전 제약은 해제하지 않는다. 정해진 정책 pi에서 전이확률 P_pi(s'|s)는 합이 1인 무차원 확률이다. 상태별 비용 또는 하루 단위 time reward를 부여한다.

회복 상태 집합 R에 처음 도달할 확률의 유한 시간 동적계획식(수학 정의, 이산시간의 전확률 법칙):

$$
v_0^\pi(s)=1\{s\in R\},\quad
v_{h+1}^\pi(s)=
\begin{cases}
1,&s\in R\\
\sum_{s'}P_\pi(s'|s)v_h^\pi(s'),&s\notin R.
\end{cases}
$$

h는 남은 일/결정 단계 수. MDP에서는 허용 행동 a에 대한 최대 또는 최소를 별도로 구할 수 있다. PRISM의 확률 질의 Pmax/Pmin 및 보상 질의의 참고: https://www.prismmodelchecker.org/benchmarks/props-mdp.php ; https://www.prismmodelchecker.org/manual/PropertySpecification/Reward-basedProperties . 유한 시간을 넘겨 회복하지 못한 사례의 기대 회복시간을 무한시간 도달 보상과 혼동하지 않는다. PRISM 문서에서 도달 확률이 1보다 작은 경우 일반적인 reachability reward 기대값이 무한대가 될 수 있다. 본 연구의 제한 시간 평균은 시간 H를 넘지 않는 지표로 구현한다.

$$
T_R=\inf\{t\ge t_0:s_t\in R\}-t_0,\qquad
\mu_H=E[\min(T_R,H)]=\sum_{k=0}^{H-1} P(T_R>k)
$$

시간 단위는 1 단계=1일인 경우 일, 30초 틱일 경우 틱(환산 별도). 미회복 또는 회복 경로 부재에서 T_R=∞로 놓되 min으로 제한한다. 사용자 중단을 회복 없음으로 다루는 복합 결과와 아직 관찰되지 않은 검열을 통계적으로 구분한다. 본문 §6의 합성 테스트에는 사람 중단과 검열이 없고 모든 가지를 H까지 계산한다.

계약 전멸 사건을 서로 다른 세 종류로 나눌 것을 권고한다.

$$
L_1=1\{\exists t<t_R,\ t<H:\ a_t=0\},
$$

$$
L_K=1\{\text{회복 전, H 내 K개 연속 결정 기회에서 }a_t=0\},\quad
L_* =1\{\sup_\pi P_\pi(\Diamond R\mid s)=0\}.
$$

L1, LK는 사건의 0/1 지표, t는 실패 직후를 0으로 맞춘 상대 결정 시점, a_t는 그 시점 적격 계약 수, t_R는 회복 상대 시점(미회복이면 ∞), K는 사전 지정한 연속 기회 수. L*는 모든 모델 내 허용 정책에서도 회복 확률 0인 구조적 상태에 관한 정의이며 특정 정책에서 회복하지 못한다는 것과 다르다. 시간 한정 모델이라면 명확히 horizon-specific 구조적 불가라고 표기한다. 계약 공백이더라도 현재 진행 계약이 있으면 별도 flag를 기록한다. 관찰되지 않은 미래를 참조한 L*는 플레이어 정보로 계산한 지표가 아니다.

PRISM/QVBS의 재사용 계획:
1. 공개 MDP의 알려진 정량 도달속성으로 자체 열거/Monte Carlo 코드의 단위 시험.
2. 모델에서 initial/recovered/empty/empty2/stuck 및 종료 시계 라벨을 만들어 fixed policy의 DTMC로도 내보낸다.
3. 회복 및 empty 최초 사건을 흡수시키거나 ever_empty flag를 상태에 추가해 P=? [ F<=H "recovered" ], P=? [ F<=H "ever_empty" ] 같은 질의를 구현한다. 여기서 H는 구체 정수 상수이며 실제 PRISM 문법·단계 경계를 테스트한다. 미회복 상태에 day reward 1을 주고 누적 reward로 mu_H를 대조한다.
4. 독립 구현의 값 차이·상태수·수치 허용오차·모델/쿼리/엔진 버전을 저장한다. QVBS 모델 및 도구 결과는 CC BY 4.0, 결과 조건과 모델 변환 메타데이터도 제공된다. https://qcomp.org/benchmarks/about.html
5. 정책의 모든 선택을 합리적 최적화로 간주하지 말고 fixed policy, worst-case 허용 정책, oracle을 분리한다. 최대 회복확률이 높아도 실제 플레이어가 회복하지 못할 수 있다.

PRISM 버전 4.11 공식 다운로드 페이지는 2026-10-09 릴리스와 GPL v2를 명시하며, 변경 기록에 시뮬레이터의 init/deadlock 처리 및 reward/model checking 수정이 있다. https://www.prismmodelchecker.org/download/ ; https://github.com/prismmodelchecker/prism/blob/master/CHANGELOG.txt . 최신 버전에서 해당 버그를 직접 재현하거나 QVBS 케이스를 돌린 것은 아니다. 모델에서 deadlock이 자동 수정되는 동작 등은 의미론이 바뀔 수 있으므로 검사해야 한다. 외부 도구 설치 및 수치 비교 실행 결과: not found. 상태공간을 작게 줄이는 과정에서 예정 입금·평판 경로를 누락하면 검증기는 정확하게 틀린 모델을 분석한다.

## 6. (e) 실행한 독립 합성 벤치마크: 지연 정산과 희소한 복구 계약

목표는 기존 G102의 즉시 정산·계약 공급 상시 존재 가정을 스트레스 시험하는 것이다. 외부 공개 자료에서 얻은 계수로 계산한 것이 아니며 모든 값은 작성자가 선택한 합성 테스트 수준이다. SCML의 외생 계약 제어, TAC의 동일 로그, Endless Sky의 미션 조건, PRISM의 도달질의가 구조적 참고이다. https://scml.readthedocs.io/en/stable/tutorials/05.experiments.html ; https://www.cs.utexas.edu/~TacTex/PredictionChallenge/ ; https://github.com/endless-sky/endless-sky/wiki/CreatingMissions ; https://www.prismmodelchecker.org/benchmarks/props-mdp.php

### 6.1. 입력과 기준판

단위: 1일 = 1 결정 단계, H=8일. CU는 임의의 게임 화폐, 평판 r=0,1,2,3의 가상 점수. 최초 실패 직전 현금 C0, 실비 L, 평판 r0에서 실패를 동일하게 주입한다. 모든 팔에서 L을 전액 차감하고 평판을 1 감소시키며 추가 벌금 G=45 CU를 평가한다. 네 팔은 해당 사건만 처리하는 규칙이다.

| 팔 | 즉시 징수 | 추가 복구 계약 접근 |
|---|---|---|
| B0 | G 전액 | 없음 |
| B1 | 보호액 M=40 CU 초과분에서 G 한도 징수, 잔액 채무 | 없음 |
| B2 | G 전액 | 낮은 필요 현금의 복구 계약 |
| B3 | B1과 동일한 유예 및 채무 | B2와 동일 |

이는 현재 제품 기준판이 아니라 합성 기준이다. 제품의 실제 baseline은 실행 설정을 봉인해 별도 실험해야 한다. 모든 팔의 최초 순현금과 페널티 채무에 대해 다음 보존식으로 원장을 시험한다.

$$
C_{0^+}-D_{0^+}=C_0-L-G,\quad
P=\min(G,[C_0-L-M]_+),\quad D_{0^+}=G-P
$$

P는 후보 팔의 즉시 지급액 [CU]. 순현금과 미수금의 별도 장부를 유지한다. 기존 미수금의 지급일과 금액은 팔과 무관하게 고정된 외생 사건이다. 모든 시점의 정산 순서도 고정한다.

| 합성 입력 | D1 개발: 현금 공백 | D2 개발: 평판 공백 | H 별도 보류 스트레스: 희소 시장 |
|---|---:|---:|---:|
| C0 실패 직전 CU | 90 | 85 | 90 |
| L 실제 손실 CU | 20 | 25 | 30 |
| r0 실패 직전 점수 | 3 | 2 | 2 |
| 기존 미수금 입금일(실패 직후=0) | 2 | 2 | 3 |
| 기존 미수금 CU | 15 | 15 | 15 |
| 정상 제안이 있는 날 | 0~7 전부 | 0~7 전부 | 0,2,4,6,7 |
| 복구 제안이 있는 날(복구 팔만) | 0~7 전부 | 0~7 전부 | 1,4,7 |
| 정상 성공 확률 p_n | 0.8 | 0.8 | 0.7 |
| 복구 성공 확률 p_r | 0.75 | 0.75 | 0.6 |

공통: 정상 계약은 당일 제안 존재, 현금 35 CU 이상 및 r≥2일 때 가능. 성공하면 순현금 +25 CU, 실패하면 −15 CU. 복구 계약은 후보 팔에만 존재, 그날 제안이 있고 현금 12 CU 이상이면 가능; 성공 +12 CU, 실패 −8 CU. 매일 고정비 2 CU 지출, 대기해도 동일. 당일 계약 성공/실패는 즉시 마감, 순현금값에 당일 계약 관련 실비 포함. 성공 시 r→min(3,r+1), 실패 시 r→max(0,r−1). 성공한 날에만 채무 상환 z=min(D,[C−40]_+). 실패한 날에는 별도의 추가 벌금이 반복되지 않는다(최초 처리만 분리 검증하기 위한 가정). 현금이 음수가 될 수 있는데 이는 고정비 지급이 미수로 누적되는 상태를 간략히 표현한 서명 있는 순현금 수치이다. 이 모델에는 신용대출/자산 매각이 없으며 제품에서는 별도 원장으로 구현해야 한다. 같은 순현금 항등식을 만족해도 불가능한 현금 인출을 허용하면 실제 실비를 가리는 문제가 있으므로 이 toy model을 제품 원장으로 이식하지 않는다.

계약은 최대 1개/일, 정상 우선 정책, 없으면 복구, 모두 없으면 대기한다. 회복은 일 시작 시 예정 입금 처리 직후 C≥C0, 채무=0, r≥2를 동시에 충족하는 첫날. 그날 신규 정상 제안이 없는 경우에도 재정·평판 자격 복귀로 정의한다. 실제 정상 계약 수락/납품까지의 시간은 별도 지표가 되어야 한다. 첫 회복 이후 위험은 이 시험 범위 밖이다. 따라서 회복의 정의 및 실패의 손실은 모든 팔에서 같으나 무실패 경로와 비교한 지속적 위험 보존 여부는 별도 검사 필요.

### 6.2. 실행 결과

아래 JS 코드의 모든 성공/실패 가지를 가중 합산했다. 난수 표본이 아니라 지정된 가상 확률에 대한 유한 열거 결과이며 double precision 반올림이 있다. 표의 확률은 전체 가지의 총 확률 질량으로 나눈 값(합 1 검사)이다. 각 경우의 D1/D2/H는 독립 실측 자료가 아니며 H는 구조적 외삽 사례로 미리 정의하여 같은 정책으로 평가한 것으로, 연구 책임자가 별도로 봉인한 독립 held-out은 아니다.

| 사례/팔 | 8일 내 회복 % | 회복 전 한 번 이상 적격 계약 0 % | 회복 전 연속 두 기회 이상 적격 계약 0 % | 계약 0 경험 후 8일 내 회복(전체 경로 대비) % | 제한 평균 미회복 일 |
|---|---:|---:|---:|---:|---:|
| D1 B0 | 72.4992 | 100 | 100 | 72.4992 | 6.300160 |
| D1 B1 | 73.5805 | 26.3539 | 26.2720 | 0 | 4.588032 |
| D1 B2 | 85.6618 | 2.8989 | 2.4648 | 0 | 4.824752 |
| D1 B3 | 90.8481 | 1.0483 | 0.8172 | 0 | 4.282560 |
| D2 B0 | 0 | 100 | 100 | 0 | 8 |
| D2 B1 | 0 | 100 | 100 | 0 | 8 |
| D2 B2 | 74.2725 | 26.8486 | 9.8682 | 10.0800 | 5.952005 |
| D2 B3 | 82.5948 | 1.1134 | 0.8717 | 0 | 4.888277 |
| H B0 | 0 | 100 | 100 | 0 | 8 |
| H B1 | 0 | 100 | 100 | 0 | 8 |
| H B2 | 0 | 100 | 100 | 0 | 8 |
| H B3 | 20.5800 | 100 | 47.2000 | 20.5800 | 7.794200 |

소수점 표시는 계산 결과의 반올림(실측 정밀도가 아님). D1 B0에서 최초 현금은 25 CU이다. 일 0,1에 일감 없음으로 2 CU씩 지출하여 21 CU, 일 2에 예정 입금 15 CU를 받으면 36 CU가 되므로 다시 정상 계약을 선택할 수 있다. 즉, 첫날 모든 계약을 잃는다고 회복할 수 없는 것은 아니다. D2는 현금 유예만으로 r<2를 해결하지 못한다. H의 B3는 복구 일감 공급 희소성 때문에 첫 공백 확률이 100%이며 시간·확률 기준에서 개발 사례의 좋은 결과가 유지되지 않는다. H에서 즉시 징수만 하는 B2는 15 CU로 시작하고 첫날 2 CU 지출 후 가능한 날의 복구 계약을 시도할 수 있으나, 이후 현금/평판 조건과 짧은 회복 창의 조합에서 8일 내 회복하지 못하는 것으로 계산된다. 0%의 유한시간 회복확률이 무한시간에도 구조적으로 회복 불가라는 증거는 아니다.

### 6.3. 완전한 재현 코드

아래 코드는 본 조사 중 JavaScript 실행 환경에서 실제 실행한 함수와 동일하다. Node.js에서 독립 재현할 수 있으며 외부 패키지 불필요. 각 케이스/팔의 출력은 순서대로 회복 확률, 첫 공백 확률, 연속 공백 확률, 공백 경험 후 회복의 결합 확률, 제한 평균 미회복 일이다. 모든 입력은 이 문서가 작성한 가상 값이다.

~~~js
const cases = {
 D1:[90,20,3,2,15,[0,1,2,3,4,5,6,7],[0,1,2,3,4,5,6,7],.8,.75],
 D2:[85,25,2,2,15,[0,1,2,3,4,5,6,7],[0,1,2,3,4,5,6,7],.8,.75],
 H:[90,30,2,3,15,[0,2,4,6,7],[1,4,7],.7,.6]
};
function run(case_,arm) {
 const [c0,loss,r0,due,amt,nd,rd,pn,pr]=case_;
 const H=8,fee=45,reserve=40;
 const c=c0-loss,pay=(arm&1)?Math.min(fee,Math.max(0,c-reserve)):fee;
 let result=[0,0,0,0,0],mass=0;
 function walk(t,c,d,r,e,k,b,w) {
  if(t===due)c+=amt;
  const rec=c>=c0&&d===0&&r>=2;
  if(rec||t===H){
   mass+=w;
   result[0]+=w*Number(rec);
   result[1]+=w*Number(e);
   result[2]+=w*Number(b);
   result[3]+=w*Number(rec&&e);
   result[4]+=w*t;
   return;
  }
  const n=nd.includes(t)&&c>=35&&r>=2,a=!!(arm&2)&&rd.includes(t)&&c>=12;
  if(!n&&!a) {
    const kk=Math.min(k+1,2);
    walk(t+1,c-2,d,r,true,kk,b||kk===2,w);
    return;
  }
  const [p,gain,damage]=n?[pn,25,15]:[pr,12,8];
  const cc=c+gain-2,z=Math.min(d,Math.max(0,cc-reserve));
  walk(t+1,cc-z,d-z,Math.min(3,r+1),e,0,b,w*p);
  walk(t+1,c-damage-2,d,Math.max(0,r-1),e,0,b,w*(1-p));
 }
 walk(0,c-pay,fee-pay,Math.max(0,r0-1),false,0,false,1);
 if(Math.abs(mass-1)>1e-9)throw Error("mass");
 return result;
}
for(const [k,v] of Object.entries(cases))
 for(let a=0;a<4;a++)
  console.log(k,a,run(v,a).map(x=>+x.toFixed(6)));
~~~

기존 연구의 6일 모형을 반복 실행한 것이 아니라 지연 입금과 일감 가용일을 추가했다. 엔진/게임과의 연동, 공개 SCML/Endless Sky 데이터에 대한 실제 모델 적합, PRISM의 독립 대조 실행, 사람 표본의 검증은 미실행이다.

### 6.4. 제품 실험의 판정 계약 및 반증

진짜 held-out은 맵, 자원 규모, 성장 단계, NPC 연결망, 계약 수요 기간, 현금 정산 지연, 외생 사건 ID까지 사전에 분리한다. 소유자가 명시적으로 지정하기 전까지 본 보고서의 사례 H는 가상 보류 스트레스일 뿐이다. 맵 편집으로 복구 기회를 제거한 경우, 단일 NPC 독점, 동시 실패, 반복 페널티, 긴 수리 및 연체 지급 등을 held-out에서 평가한다. 후보 선정 후 held-out 결과로 재튜닝하지 않는다. 변경 시 새로운 보류 세트를 만든다.

동일 사전 실패 스냅숏과 exogenous tape를 모든 팔에 적용한다. 예를 들어 사건 키를 (world_id, source_id, scheduled_time, event_id)로 고정하고 정책이 난수 호출을 하나 더 사용해도 다른 외생 사건이 이동하지 않게 한다. 상대 NPC가 정책에 반응하는 경우 정책 반응까지 강제로 고정하지 말고 동일 상대 규칙과 난수 원천만 공유한다. SCML의 외생 계약 제어 문서 및 TAC의 재생 정보 구분 참조: https://scml.readthedocs.io/en/stable/tutorials/05.experiments.html ; https://www.cs.utexas.edu/~TacTex/PredictionChallenge/ .

$$
\widehat{\Delta p_L}=\frac{1}{N}\sum_{i=1}^N(L_{i,B3}-L_{i,B0}),\quad
\widehat{\Delta\mu_H}=\frac{1}{N}\sum_{i=1}^N[\min(T_{i,B3},H)-\min(T_{i,B0},H)].
$$

N은 동일 초기 실패와 외생 조건으로 생성한 짝의 수, L은 L1/LK 중 사전 선택한 지표(0/1), Delta p의 단위는 확률차(×100 시 %p), Delta mu의 단위는 시뮬레이션 일 또는 실제 분이다. 맵/플레이어/동일 외생 tape 반복은 해당 군집으로 불확실성을 계산한다. 회복하지 못한 플레이어의 T를 분모에서 빼지 않는다. 0건 사건을 안전성 입증으로 간주하지 않는다. 독립 사건 N개 중 0건 관측 시 단측 95% 이항 상한은 1−0.05^(1/N)이다(이항확률 (1−p)^N=0.05에서 직접 유도). 같은 맵에서 강하게 상관된 반복을 독립 N으로 쓰지 않는다.

사람 실험은 스크립트된 같은 실패 직후 무작위 팔 배정을 우선하고, 자유 플레이 자연 실패 코호트로 외적 타당성을 확인한다. 회복 및 포기·재시작·AFK를 구별한다. 초기 실패 이전의 숙련, 보유 자산, NPC 접근 정도를 고정하거나 층화한다. 사람 행동 대리 연구의 처치/중단 한계: https://doi.org/10.1098/rsos.221385 ; https://ped.institutedigitalgames.com/dataset-description/ .

판정 계약을 구성할 때 평균 회복 개선뿐 아니라 아래를 요구한다. 기준은 제안이며 TAKT의 합의된 수치·최소 중요 차이·적정 허용 위험은 not found. 실제 산업·게임 수치를 임의로 정하지 않는다.

| 판정 항목 | 무효화 또는 보류 조건 |
|---|---|
| 적격 계약 전멸 | 일시적 공백 감소만 나타나고 지속 공백/구조적 잠김이 악화되거나, held-out에서 후보의 사전 합의 상한을 넘음 |
| 회복시간 | 평균이 줄어도 저자본·저숙련·희소 맵의 제한 평균 시간이 악화되거나, 종료 직후 부채로 재잠김 |
| 위험 보존 | 동일 초기 상태·외생 충격에서 의도적 실패가 성실 이행보다 더 높은 기대 순자산·성장·계약 가치의 지배 전략이 됨 |
| 장부 정확성 | 실비 누락/중복, 채무 삭제, 불가능한 현금 인출, 파산/종료 처리로 원장이 인위적으로 좋아짐 |
| 접근성 | 화면에 구제 계약은 보이나 생산 능력/선금/거리/납기/법적 조건에서 실제 이행할 수 없음 |
| 사람 행동 | 모델상 회복 가능한데 실제 사람이 경로를 알지 못하거나 중단; 도전감·숙련 보상과 선택 다양성이 사전 합의 마진을 넘어 악화 |
| 자료 검증 | 원시 로그 누락, 처치와 시드 혼합, 라이선스 불명확 또는 독립 holdout 미실시. 정량 결론 보류 |

H 결과는 개발 D1/D2만 보고 B3가 보편적으로 안전하다고 하는 주장을 무효화하는 합성 반례이다. 실제 사람의 실패 위험을 측정했다는 주장은 무효다.

## 7. 수치의 전용 기준 및 자체 공개 패키지

| 변수군 | 도메인 보정/플레이 설계 구분 | 이번 자료로 얻을 수 있는 검증과 한계 |
|---|---|---|
| 실제 물류·생산·수리·폐기·납기 원가 [CU, 원/개 등] | domain-calibrated 또는 contractual | SCML/TAC은 원장 구조의 시험. 실제 TAKT 공장 비용 수치 not found |
| 납기와 거래 평가의 연결 [일, 평가점수/리뷰, 거래 건수] | 현실 관측 대리 | Olist의 관측 연관성을 재분석할 수 있으나 공장 NPC의 정책 계수는 not found |
| 페널티 지급·유예·부채 [CU, CU/일] | play-design | SCML/Endless Sky의 소스에서 회귀 테스트 구조. 최적 금액/상환속도 not found |
| 평판 및 계약 문턱 [무차원, 적격 계약 건수] | play-design | Radkani의 행동 임계선 대리 및 Endless Sky의 조건 구성/잠김 이슈. 적정 문턱·NPC 파급 계수 not found |
| 회복 가능성·전멸률 [확률, %] | synthetic-test 이후 사람 실측 | PRISM/QVBS로 계산기 검증, 실제 플레이어의 실패 후 확률은 not found |
| 회복시간 [시뮬레이션 일/틱 및 실제 분] | synthetic-test 이후 사람 실측 | PED 로그 구조와 합성 테스트로 사건 추출 검증. 도메인 공통 권장 회복시간 not found |

산업 보정값과 플레이 설계값을 같은 튜닝 테이블의 확정 계수로 등록하지 않는다. 관측 기간, 조건, 단위와 분모, 해당 출처·버전을 같이 저장한다. 공장 비용이 정상적으로 유지되더라도 추가 페널티가 플레이어를 구제 불가로 만들 수 있으므로 평가 원장과 게임 진행 원장을 별도로 검증한다.

자체 reproducibility package를 만들 때의 제안(이 보고서의 일부이며 새 파일을 저장소에 추가하지 않음): manifest.json에는 엔진/맵/정책/라이선스/seed/실패 사건 hash, config.json에는 고정한 판정 계약, snapshots에는 사전 실패 상태, events에는 시점별 가용 정보와 모든 제안, ledger에는 복식 대사 가능한 손실/정산/부채, result에는 회복시간·공백·회복/중단 플래그, 분석 코드는 독립 계산기를 포함한다. 인간 데이터의 공개는 연구 동의 범위에서 익명화·접근 제한 및 재배포 조건을 정하고, 세부 신원/영상/불필요한 식별 정보를 공개하지 않는 것을 기본으로 삼는다. 데이터와 코드의 권리를 각각 표시한다.

도입 순서 제안: (1) SCML 예제 세계와 고정 외생 계약 시험, (2) TAC의 시점별 정보 재생 검증, (3) Endless Sky 사례에서 도출한 그래프 잠김 fixture, (4) PRISM/QVBS의 교차 검증 및 이 보고서 합성 정답 재현, (5) 허가와 원자료 접근을 확인한 후 Radkani/PED를 행동 계측 검증에 활용, (6) 실제 자체 사람 시험. 비교 실험의 코드 버전·해시·자료 취득 시각과 로그 파서 버전을 봉인한다.

## 8. 미발견 및 조사 한계

- 정확히 매칭된 공장/물류 계약 실패의 인간 플레이 후 현금·평판·모든 제안·계약 적격성·회복/포기 원자료: not found.
- 현행 TAKT의 게임 설정, 실제 페널티율 및 NPC별 회복 계약 공급 분포, 현행 기준판의 실측 회복/전멸률: not found.
- 공개 연구가 제시한 범용 적정 보호 현금, 복구 할인, 상환기간, 평판 감점, 목표 회복시간, 허용 잠김 확률: not found.
- SCML의 과거 전체 대회 raw logs의 포괄 공개/라이선스 및 현재 버전 실험 결과: not found. 다만 로그 생성 코드 및 공식 대회 통계는 확인.
- TAC-SCM의 원본 압축 파일 실제 다운로드와 파일별 재배포 조건: not found. 링크/파일 크기 제공은 확인.
- Radkani OSF/보충자료 실제 파일 목록·데이터 및 코드의 개별 라이선스/크기, PED 다운로드 링크의 현재 동작 및 원자료 라이선스: not found. 원문 및 제공자 설명 확인.
- Endless Sky 미션의 실제 잠김률, 이슈 재현 및 확정 수정 상태: not found. 결함 보고/릴리스 설명을 확인.
- PRISM/QVBS의 독립 실행 결과 및 자체 코드 수치 교차 검증: not found. 도구/벤치마크와 형식 정의를 확인.
- 제품의 독립적인 인간 held-out 검증: not found. 본 보고서의 H는 작성자가 정한 합성 스트레스 사례이며 확률표는 모델 내 계산만이다. 정밀한 추정량의 형태가 실측 근거를 대신하지 않는다.

일반 채팅과 웹 검색을 사용했고 기존 파일은 변경하지 않았다. 원문 설명 페이지를 직접 연 경우와 검색 엔진의 제공자 발췌만 확인한 경우를 구분했다. 압축 데이터나 외부 시뮬레이터를 설치해 재분석하지 못한 제약이 있다. 편집 가능한 맵에서의 게임 경제 규칙, 일별 처리 순서, 합성 실비/현금/평판, 복구 기준 및 제안 순위는 연구자의 가정이며 제품 의사결정권자의 승인값이 아니다. 자동 에이전트 성과를 사람의 게임 경험으로 일반화하지 않는다.

## 9. 최종 매핑 — 이 관점에서 우리 연구에 무엇이 바뀌는가

| ID | 바뀌는 사항 | 근거/출처 URL |
|---|---|---|
| G102-D-R01 | 공급망 게임 SCML Standard를 우선 외부 기계 검증으로 채택 후보; 외생 계약·공장 배치·프로필 고정 | https://github.com/yasserfarouk/scml ; https://scml.readthedocs.io/en/stable/tutorials/05.experiments.html |
| G102-D-R02 | 원장과 점수의 독립 검증 및 계측 누락 시험을 통과하지 않은 대회·엔진 결과는 정답으로 사용 금지 | https://pypi.org/project/scml/0.3.0/ ; https://anac.cs.brown.edu/scml2022 ; https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html |
| G102-D-R03 | 결정 시점 정보와 미래를 분리하고, 동일 로그 재생과 실제 반사실 실행을 별도 벤치마크로 구성 | https://www.cs.utexas.edu/~TacTex/PredictionChallenge/ ; https://www.cs.utexas.edu/~TacTex/PredictionChallenge/predictionChallenge.pdf |
| G102-D-R04 | 평판 회복 미션이 동일 평판 조건으로 차단되는 순환·편집 후 잠김을 회귀 테스트에 추가 | https://github.com/endless-sky/endless-sky/wiki/CreatingMissions ; https://github.com/endless-sky/endless-sky/issues/9592 |
| G102-D-R05 | 위험 행동·신뢰의 임계선 효과를 행동 대리 가설로 채택; 벌금 최적값으로 외삽 금지. 전체 실패 코호트에서 중단까지 추적 | https://doi.org/10.1098/rsos.221385 ; https://osf.io/kf87e/ ; https://ped.institutedigitalgames.com/dataset-description/ |
| G102-D-R06 | 현실 주문·납기·리뷰의 연관성은 별도 보정 데이터, 관측 거래량을 적격 계약 모집단으로 사용하지 않음 | https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce |
| G102-D-R07 | 계약 전멸을 일시적/지속적/구조적 상태로 분리하고, 유한 시간 회복 및 도달확률을 독립 검증기로 대조 | https://www.prismmodelchecker.org/manual/PropertySpecification/Reward-basedProperties ; https://www.prismmodelchecker.org/benchmarks/ ; https://qcomp.org/benchmarks/about.html ; 본문 §6 실행 코드 |
| G102-D-R08 | 지연 입금·희소 공급·저평판의 조합을 별도 보류 사례에 추가; 현재 후보 채택 보류 | https://scml.readthedocs.io/en/stable/tutorials/05.experiments.html ; https://github.com/endless-sky/endless-sky/issues/9592 ; 본문 §6 가상 반례(실측 아님) |
| G102-D-R09 | 라이선스 및 실제 접근 확인, 코드/데이터/자산 구분, 원자료 해시와 추적 상태 보관 | https://pypi.org/project/scml/0.7.7/ ; https://github.com/endless-sky/endless-sky/blob/master/copyright ; https://qcomp.org/benchmarks/contributing.html ; https://creativecommons.org/licenses/by-nc-sa/4.0/ |
| G102-D-R10 | 직접적인 matched-failure 인간 궤적 자체 수집 전에는 게임 페널티의 수치 승인 금지 | https://eprints.ncl.ac.uk/293004 ; https://ped.institutedigitalgames.com/dataset-description/ ; https://scml.readthedocs.io/en/latest/tutorials/06.logs_and_stats.html ; 직접 자료 not found |
