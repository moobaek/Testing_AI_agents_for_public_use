---
id: G102-webgpt
question_id: G102
domain: game-design
source: webgpt
title: 경제 제재가 플레이를 막는 임계점
origin: platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md — 계약 실패 처벌 세기와 평판 단계 제안값
---
# G102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G102 연구보고서 — 실패의 위험은 남기되 플레이어를 계약·현금·평판의 악순환에 가두지 않는 페널티

조사일: 2026-11-28. 대상: 편집 가능한 맵, 생산·물류 계약, 성장 및 NPC 거래 관계를 결합하는 공장 시뮬레이션 게임. 일반 웹 검색으로 학술 원문, 공식 제도, 게임 매뉴얼/구현, 공개 데이터 설명서를 조사했다. 딥리서치 미사용.

## 0. 요약 및 판정

**추천: 실제 실패로 발생한 손실은 원래의 물리·경제 장부에 남기고, 추가 게임 페널티의 즉시 현금 인출만 회복가능성에 따라 제한한다. 미수 페널티는 채무로 유지하며, 정상적인 수익보다 불리하지만 기술적으로 수행할 수 있는 복구 계약과 재평가 경로를 제공한다.** 이것은 최종 채택안이 아니라 검증 후보이다. 게임 실패 연구는 실패가 빼앗는 시간 및 진행 상태가 중요하고, 동일 게임에서 리셋 방식에 따라 플레이 경험이 달라질 수 있음을 보여준다(Juul, 2010, FDG; Cuerdo, Mahajan, Melcer, 2021, IEEE CoG). 그러나 공장·물류 계약 게임에서 현금 페널티와 평판 페널티의 최적 조합을 직접 검증한 공개 연구는 **not found**. https://jesperjuul.net/text/losttime/ ; https://ieee-cog.org/2021/assets/papers/paper_70.pdf

실제 시장에서는 평판에 따른 경제적 차이와 부정적 평가 후 판매 감소가 관찰되지만, 부정적 평가가 언제나 같은 효과를 내는 것은 아니다(Resnick et al., 2006; Cabral & Hortaçsu, 2010). 따라서 실패 한 번을 이유로 모든 NPC 계약을 동시에 차단하는 규칙, 영구적 평판 손실, 일정 비율의 현금 벌금은 산업에서 측정된 상수가 아니라 플레이 설계값이다. https://doi.org/10.1007/s10683-006-4309-2 ; https://doi.org/10.1111/j.1467-6451.2010.00405.x

본 보고서의 축약 모형을 직접 열거 계산한 결과, 개발 사례의 복합안은 기계적 잠김 확률을 낮추었다. 그러나 가혹한 별도 사례에서는 복합안도 잠김 확률 66.304%, 6일 내 회복 확률 10.584%에 그쳤다. 이는 아래 명시한 가상의 입력으로 계산한 결과이지 실측 데이터가 아니다. 모든 수치와 코드가 §6에 있으므로 재현할 수 있다. 결론은 **조건부 실험 승인, 제품 기본값 채택 보류**이다.

### 0.1. 근거의 지위

| 표기 | 의미 |
|---|---|
| 확립 | 회계 표준, 명시된 제도·수학적 정의 또는 해당 연구의 관찰 조건 안에서 확인된 결과. 모든 게임에 보편적인 인과관계를 뜻하지 않는다. |
| 관행/사례 | 실제 게임이나 산업 제도의 구현 사례. 널리 보급되었다거나 최적이라는 뜻은 아니다. |
| 논쟁/미확정 | 외삽, 상반된 결과 또는 인과적 식별의 한계가 있는 주장. |
| 제안/합성 | 본 연구의 모델·실험·설계 후보. 외부 검증 전에는 실측값 또는 표준으로 등록 금지. |
| not found | 이번 검색에서 해당 조건의 직접적인 근거 또는 접근 가능한 자료를 확인하지 못함. 존재하지 않는다는 단정이 아님. |

### 0.2. 조사 범위와 가정

- 검색어 묶음: game failure penalty progress loss respawn retry player experience; gameplay telemetry failure recovery dataset; contract reputation bankruptcy transport simulator; cash conversion cycle, stochastic viability, past performance, liquidated damages; paired simulation common random numbers, competing risks, PXI.
- 원문 확인: Juul 저자 웹 원고, IEEE CoG 논문, Jøsang–Ismail 원고, Resnick 등 저자 보관 논문, IAS 7 공식 설명, 미국 FAR, OpenTTD 공개 소스, ETS2 개발사 매뉴얼, Scientific Data와 npj Science of Learning의 데이터 설명 및 PXI 공식 지침을 열었다. 일부 출판사 페이지와 OSF 파일 목록은 접근 차단/캐시 실패였으며, 해당 자료의 실제 파일 다운로드·재분석을 했다고 주장하지 않는다.
- 가정: 게임 내 화폐는 현금 CU(currency unit), 시간은 내부 틱과 시뮬레이션 일 및 실제 플레이 시간으로 분리한다. 계약 보상·납기·선급금은 의사결정 직전 UI에 표시될 수 있다고 가정한다. 실제 현금 장부, 계약 규칙, 플레이 로그를 전달받지 않았으므로 현재 제품 기본값 및 유저 분포는 **not found**. 실험의 baseline은 현행 코드에서 추출할 때까지 가상의 비교 기준이다.
- 물리 엔진/운영 연구의 품질, 수율, 납기, 안전·운송 규제는 이 게임 경제 연구와 별개다. 아래 계약 회복 장치는 물리적 불가능을 가능으로 바꾸거나 안전 위반을 허용하지 않는다. 실제 산업 모드에서는 계약서·관할법 및 실측 비용을 적용한다.

## 1. (a) 조작적 정의: 실패, 위험, 회복, 계약 잠김

Juul, Jesper (2010), “In Search of Lost Time: On Game Goals and Failure Costs,” Foundations of Digital Games, 연구의 핵심은 실패 자체의 횟수와 이미 투자한 플레이 시간이 얼마나 손실되는가를 구별하는 것이다. 복구 가능 장기 목표와 해당 시도에서만 달성 가능한 목표도 구분한다. 저자의 게임 설계 논증이며 현금 손실의 정량 표준은 아니다. https://jesperjuul.net/text/losttime/

### 1.1. 관측 단위와 결정 시점

| 항목 | 본 보고서의 조작적 정의/단위 | 출처 및 지위 |
|---|---|---|
| 계약 실패 F | 계약 ID 하나에 대해 미납, 납기 위반, 품질 불합격 또는 취소의 사전 명시 조건을 충족한 사건. 계약 실패 여부 0/1 및 원인·심각도를 기록; 지연과 최종 불이행을 별도 구분 | 제안; 계약 성과를 구분하는 공식 사례 https://www.acquisition.gov/far/15.305 |
| 페널티 | 실패 전후의 추가 게임 규칙상 손실. 현금 납부 CU, 유예 채무 CU, 평판 무차원 변화, 계약 기회 수, 시간 등으로 구성한 벡터 | 제안; 시간 손실 개념 https://jesperjuul.net/text/losttime/ |
| 위험 | 결정 시점에서 실패 발생 확률과 조건부 손실의 분포. 기대손실과 최악부/하위 현금분포를 모두 표시 | 제안; 확률적 제약의 수학적 근거 https://doi.org/10.1016/j.sysconle.2010.07.008 |
| 관측 단위(시뮬레이션) | 실패 직전 상태 스냅숏 × 외생 사건 시드 × 맵/계약 시나리오 × 실험 팔; 실패 후 사건열 전체 | 제안; CRN 근거 https://doi.org/10.1287/mnsc.38.6.884 |
| 관측 단위(플레이테스트) | 플레이어 × 최초 배정된 실패 에피소드. 동일 플레이어의 반복 에피소드는 군집 처리 | 제안; 리스폰 조건 비교의 직접 사례 https://ieee-cog.org/2021/assets/papers/paper_70.pdf |
| 경제적 회복 | 미리 정한 현금/순유동성 기준, 연체 채무 해소, 정상 계약 재접근, 생산 정상화 조건을 모두 다시 만족함 | 제안; 현금 분류 https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html/ |
| 계약 잠김 | 실제 제안 중 현재 합법적이고 기술·현금·시간·평판 조건을 만족하며 지속 가능성이 있는 계약의 개수가 0인 상태. 일시적인 무제안과 구조적 회복 불가를 구분 | 제안; 자금·역량·납기 고려의 제도 사례 https://origin-www.acquisition.gov/far/9.104-1 |

실패 발생 시각 t0을 기준으로 페널티 적용 직전 공통 상태 s(t0−)와 적용 직후 상태 s(t0+)를 모두 저장한다. 플레이어가 수락 전에 볼 수 있는 정보 I(t): 잔액과 예정 현금 지급, 현재 보유 자산/재고/수리 상태, NPC별 평판 및 이력, 제안 계약의 가격·선급금·납기·필요 물량·선결 조건·벌금 산식, 공개된 수요·예상 수리시간, 정책의 유예·상환 조건이다. 미래 실제 고장, 숨겨진 NPC 난수, 미래 계약의 실현값은 I(t)에 포함하지 않는다. 사후에 알게 된 정보를 입력으로 사용한 전략은 플레이어 정책이 아닌 오라클 상한으로 따로 집계한다. 이 정보 집합은 본 설계의 정의이며 외부 실측은 **not found**. 의사결정 능력·계약 조건의 참조 사례: https://www.acquisition.gov/far/15.305 ; https://origin-www.acquisition.gov/far/9.104-1

맵 편집·성장으로 계약이 달라지므로 맵 버전, 계정 성장 단계, 계약 공급량 및 NPC 구성, 난이도와 보상 설정을 실험층으로 고정/기록한다. 실제 플레이 시간이 줄어든 것을 시뮬레이션 시간의 감소로 대체하지 않는다.

### 1.2. 실비와 게임 페널티의 분리

| 파라미터군 | 데이터/보정 원칙 | 사례 근거 |
|---|---|---|
| 물리·운영 실비 | 실제 수량, 연료, 임금, 수리, 폐기·재작업·운송·재고·납기 손실을 실측 및 계약 조건으로 보정. 단위/기간 명시 | IAS 7 현금 흐름 분류 https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html/ |
| 계약상 손해 | 계약서의 손해액·상한·면책·정산 조건을 사용. 관련 관할 법규 따름 | 미국 정부조달 FAR 11.501은 지체상금이 응징 목적이 아닌 예상 손해 보상이어야 한다고 규정. 이는 미국 연방 조달의 사례이지 민간 자동차 계약 전체의 법규가 아니다. https://www.acquisition.gov/far/11.501 |
| 게임 페널티 | 추가 벌금, 복구 계약 보상 할인, NPC 평판 반영 속도, 보호 유동성, 유예 상환비율, 성장 재접근 조건은 플레이 결과로 선택 | Juul 2010; Cuerdo et al. 2021: https://jesperjuul.net/text/losttime/ ; https://ieee-cog.org/2021/assets/papers/paper_70.pdf |
| 혼합 값 | 원본 실비와 게임 배율을 따로 저장. 실비 근거와 플레이테스트 근거를 각각 연결 | 위 회계·게임 연구에 근거한 설계 제안. TAKT의 검증된 게임 배율: not found |

실제 자산 가치 하락, 납품 지연의 경제적 비용, 계약상 지급 손해배상 및 추가 벌금을 동일한 현금 출금으로 중복 계상하지 않는다. 경제적 손실 장부, 계약 채권·채무, 현금 장부, 플레이어용 점수 장부를 각각 유지하고 거래 ID로 연결하는 것이 제안이다. 현금과 이익의 구분 참조: IAS 7 https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html/

## 2. (b) 표준 참고문헌과 근거의 비교

### 2.1. 게임 실패 및 행동: 직접 근거

| 연구 | 확인 결과 | 한계 및 해석 |
|---|---|---|
| Juul, 2010, FDG, In Search of Lost Time | 실패 비용을 상실한 플레이 시간과 심리적 경험의 관점에서 분석 | 이론·설계 논증. 보편적인 벌금 최적값을 제시하지 않음. https://jesperjuul.net/text/losttime/ |
| Cuerdo, Marjorie Ann M.; Mahajan, Anika; Melcer, Edward F., 2021, IEEE Conference on Games, Die-r Consequences | 2D 플랫폼 게임, 72명, 게임 처음/레벨 처음/체크포인트/수동 저장 지점 네 집단. 체크포인트 집단의 자율성·호기심 점수가 게임 처음 및 수동 저장 지점 집단보다 낮게 나타났으며 사망 횟수와 여러 경험 지표가 음의 관계를 보임 | 직접 비교 실험이지만 플랫폼 게임, 규모 제한. 사망 횟수 상관관계는 사망 자체의 인과 효과로 간주 불가. 최소 손실이 항상 최고 경험이라는 명제는 성립하지 않음. https://ieee-cog.org/2021/assets/papers/paper_70.pdf ; https://doi.org/10.1109/CoG52621.2021.9618894 |
| Cuerdo, 2022, UC Santa Cruz 박사학위논문, Fail and Retry | 플랫폼 게임 62개를 분류해 장애물, 실패 조건, 표현, 진행 변화, 재시작 위치라는 분석 틀을 만들고 후속 연구를 서술 | 분류 표본은 장르 전체의 확률 표본이 아님. 학위논문과 위 논문의 72명 연구를 독립된 반복 검증으로 합산하지 않음. 저장소 본문 열기는 브라우저 검증 차단, 검색 제공 초록·본문 발췌 확인. https://escholarship.org/uc/item/58z477g6 |
| Anderson, Craig G., 2020, IEEE CoG, Hits, Quits, and Retries | Cuphead 영상 행동 코딩과 회고 면담; 설계상의 사망뿐 아니라 진행 정체와 자발적 포기 등도 실패 경험으로 나타남 | 도전 행동의 관찰 사례로 활용. 금전·평판·계약 잠김 직접 추정치 not found. https://experts.umn.edu/en/publications/hits-quits-and-retries-player-response-to-failure-in-a-challengin/ ; https://escholarship.org/uc/item/99k2x2d0 |
| Zhang, Yajing; Dyson, Benjamin James, 2026, npj Science of Learning 11, 41 | 컴퓨터 상대 숫자 선택 게임에서 보상 피드백을 조작한 3개 실험(n=218). 부정적 결과는 이전 규칙 재학습과 새 규칙 학습에 다른 영향을 미쳤고 후자의 학습이 저하되는 결과 | 임의의 승률 조작을 공장 계약 벌금으로 치환할 수 없다. 직접적인 복구 기간이나 계약 전멸 확률은 not found. https://www.nature.com/articles/s41539-026-00414-w |
| Sukhov, Nikolay; Dubey, Rachit; Duke, Annie; Griffiths, Thomas L., 2025, Journal of Experimental Psychology: General 154(9), 2599–2618 | 사전 등록 실험 N=3,632. 제한된 시행 횟수에서 보상이 확률적으로 발생하는 선택지를 계속할지 영구 포기할지 결정. 참가자는 대체로 최적 전략과 비슷했지만 남은 시행 수에 덜 민감하고 열등한 옵션을 더 지속하는 경향 | 합리적 계약 접근 경로가 있다고 플레이어가 실제로 그 경로를 고른다는 보장은 없음을 시사하는 간접 근거. https://pubmed.ncbi.nlm.nih.gov/40522821/ ; https://doi.org/10.1037/xge0001790 |

판정: 실패 비용이 플레이 경험에 영향을 줄 수 있다는 것은 해당 실험 조건에서 확인된 결과이다. 가혹한 페널티는 언제나 나쁘다, 부드러운 페널티는 언제나 좋다, 고정 승률이 특정 수준이면 최적이라는 주장은 미확정이다. 플레이어가 자신의 행동을 바꿔 결과를 개선할 수 있는 구조를 먼저 실험한다. 위 연구들의 대상·실패 유형·측정 결과가 서로 달라 수치 통합 메타분석을 하지 않았다.

### 2.2. 시장에서의 평판 피드백: 간접 근거

1. Paul Resnick, Richard Zeckhauser, John Swanson, Kate Lockwood (2006), Experimental Economics 9, 79–101, The value of reputation on eBay: A controlled experiment. 동일한 판매자가 빈티지 엽서 묶음을 짝지어 기존 고평판 계정과 신규 계정으로 판매한 무작위 현장 실험에서 지불의사 차이가 판매가격의 8.1%였다. 별도 실험에서 신규 판매자의 부정 평가 1~2개는 지불의사에 영향을 준다는 증거가 나타나지 않았다. https://doi.org/10.1007/s10683-006-4309-2 ; https://scholar.harvard.edu/sites/scholar.harvard.edu/files/rzeckhauser/files/reputation_ebay.pdf
2. Luís Cabral, Ali Hortaçsu (2010), Journal of Industrial Economics 58(1), 54–78, The Dynamics of Seller Reputation: Evidence from eBay. 판매자 이력 패널에서 첫 부정 평가 뒤 주간 판매 증가율이 +5%에서 −8%로 떨어졌고 후속 부정 평가가 첫 평가보다 25% 빠르게 나타났다. 평판이 낮은 판매자의 이탈 가능성이 더 컸다. 패널 기반 분석과 모형 결과로, 게임 NPC의 임계치나 순수 인과 효과 추정치가 아니다. https://doi.org/10.1111/j.1467-6451.2010.00405.x ; https://www.nber.org/papers/w10363

두 연구는 평판 정보의 가치에 대한 근거이지만 서로 다른 비교 대상·처치·결과를 사용한다. 첫 연구의 부정 평가 실험과 두 번째의 판매자 동학을 함께 보면 평판 1점당 고정 계약 상실률을 정당화할 수 없다. NPC가 실제 피해 당사자가 아닌데도 동일 비율로 평판을 내리는지, 평판을 통해 모든 시장에서 동시에 접근이 끊기는지에 대한 직접 게임 검증: **not found**. 권고는 NPC/계약군별 평판과 정정·재평가 절차를 두는 것이며 실제 효과는 별도 측정한다.

### 2.3. 산업 제도 및 구현 사례: 실제 규칙이지 효과 검증은 아님

| 출처 | 확인한 구조 | 모사할 부분과 제한 |
|---|---|---|
| IFRS Foundation, IAS 7 Statement of Cash Flows | 영업·투자·재무 활동 현금흐름 구분 | 실제 현금과 이익/비용/채무 분리. 게임 페널티 수치 규정 없음. https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html/ |
| 미국 FAR 15.305(a)(2) | 과거 성과를 평가할 때 최신성·관련성·맥락·추세 및 시정조치를 고려. 관련 이력 부재 자체는 긍정/부정 평가하지 않음 | 시정조치·관련 계약군 평가 참고. 실제 저평판을 무조건 무시하거나 모든 신규 계약을 보장하라는 규정은 아님. https://www.acquisition.gov/far/15.305 |
| 미국 FAR 9.104-1 | 수행 자금, 일정, 성과 기록, 기술적 역량 및 필요한 설비 등을 적격성에 고려 | 단일 평판 숫자가 아니라 기술·현금·납기 적격성 분리. https://origin-www.acquisition.gov/far/9.104-1 |
| 미국 FAR 11.501 | 예상 피해를 보상할 합리적 지체상금, 조건에 맞으면 금액·기간 상한, 피해 완화 | 실계약 장부와 게임 응징을 분리. 게임 설계 수치나 타 관할 일반 규정으로 전용 금지. https://www.acquisition.gov/far/11.501 |
| SCS Software (2012), Euro Truck Simulator 2 공식 매뉴얼 | 고용주 차량 등을 제공받는 낮은 보상의 Quick Job과 자체 차량 소유 후 높은 보상·높은 비용 책임을 지는 운송 일감을 구분 | 자본 장벽이 낮은 수익 경로의 좋은 설계 유추. 실패 후 모든 상태에서 Quick Job이 반드시 가능하다는 실증이나 최적 할인율은 not found. https://cdn.akamai.steamstatic.com/steam/apps/227300/manuals/ETS2_manual_en.pdf |
| OpenTTD, 공개 구현 economy.cpp | 현금−현재 대출이 −최대 대출 한도 이상이면 파산 누적 상태 초기화, 그렇지 않으면 누적 후 경고/처리. 무한 화폐 모드는 예외 | 즉각 퇴출과 회복 유예의 분리 사례. 버전에 따라 구현이 바뀔 수 있으므로 소스 스냅숏 기준; 사용자 행동 효과 not found. https://docs.openttd.org/source/d9/ddd/economy_8cpp_source ; https://github.com/OpenTTD/OpenTTD/blob/master/src/economy.cpp |

실패 뒤 정상보다 낮은 수익의 일감 제공, 상환 기간 유예, 평판의 점진적 회복을 각각 구현한 사례와 이론은 있으나, 이 세 장치를 한 공장·물류 게임에서 합성했을 때의 직접 플레이테스트 효과는 **not found**.

## 3. (b) 모형: 현금흐름 × 평판 × 계약 접근 × 동적 회복 가능성

아래 수식은 문헌의 회계·통계·도달가능성 원리를 차용하여 이 과제를 위해 정의한 축약 모형이다. 해당 수식 전체가 특정 논문에서 실증되었다는 뜻이 아니다. 화폐 단위 CU, 시간 단위 시뮬레이션 일 또는 틱을 일관되게 사용한다.

### 3.1. 현금흐름과 유예 장부

시간 t에서 현금 C_t, 추가 페널티 채무 D_t, 금융기관 채무 B_t를 분리한다. 운영비에는 별도로 이미 기록한 동일 손실을 다시 포함하지 않는다.

$$
C_{t+1}=C_t+R_t-O_t-I_t+A_t+L_t-S_t-P_t
$$

| 기호 | 뜻/단위 |
|---|---|
| C_t | 결정 직전 가용 현금 [CU] |
| R_t | 실제 수령한 운영 수입(선급금 포함 시 A_t와 중복 금지) [CU/구간] |
| O_t | 실제 지급한 운영비·손실/수리·임금 등 [CU/구간] |
| I_t | 순투자 현금 지급(자산 매각은 음수 가능) [CU/구간] |
| A_t | 별도 분류한 계약 선급금 [CU/구간] |
| L_t, S_t | 금융기관 순대출 수령 및 원리금 지급 [CU/구간], 서로 별도 기록 |
| P_t | 추가 게임 페널티 중 실제 징수액 [CU/구간] |

금융기관 원금은 신규 원금만 증가, 원금 상환만 감소시킨다. 이자는 현금·비용으로 처리하며 원금에 합산되는 조건은 별도 명시한다. 현금의 증감이 발생주의 수익과 같지 않다는 회계 근거: IAS 7 https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html/

실패 시 실제 손실까지 반영한 현금을 C*라 하고, 게임 규칙상 추가 페널티 채권을 G [CU], 다음 수행 가능한 계약에 필요한 보호 유동성을 M_t [CU]로 놓는다.

$$
P_0=\min(G,\max(0,C^*-M_t)),\qquad D_{t+}=D_{t-}+G-P_0.
$$

이후 상환 후보:

$$
P^{debt}_t=\min\{D_t,\ \eta\max(0,C^*_{t+1}-M_{t+1}),\ \max(0,C^*_{t+1}-M_{t+1})\}
$$
$$
D_{t+1}=D_t+G_t-P^{debt}_t-P^{new}_t,\qquad 0\le\eta\le1.
$$

여기서 G_t는 새로 부과된 게임 채권 [CU/구간], P^{new}_t는 새 채권의 즉시 징수 [CU], P^{debt}_t는 기존 채무 상환 [CU], C*_{t+1}는 새 페널티 즉시 징수 및 기존 채무 상환 전 현금이다. 실제 구현에서는 두 징수액 합계가 잔여 유동성을 초과하지 않도록 순서를 강제한다(예: 신규 즉시 징수 후 잔여 현금으로 기존 채무 상환); 위 식은 기존 채무만 상환하는 경우의 상한을 표현한다. 연체 이자·만기·탕감은 별도 정책으로 선언한다. G는 단순히 사라지지 않는다. 실제 손실이 C* 자체를 M 미만으로 만들면 추가 징수 유예만으로는 회복을 보장할 수 없다.

이 방법의 발상은 실제 비용을 보존하고 징수 시점만 조절하는 것. IAS 7은 본 유예 정책을 권고하는 규정이 아니며, FAR의 손해 상한도 예상 실제 피해의 범위에 관한 것임을 유의. https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html/ ; https://www.acquisition.gov/far/11.501

**M을 고정 잔액으로 정하지 말 것.** 계약 후보 j의 현금흐름 경로에서 선급금을 포함한 유입과 운영 지급의 누적 순현금흐름 N_j(u)를 정의하면, 필요 초기 현금은 아래 최대 누적 부족으로 추정한다.

$$
K_j=\max_{0\le u\le h_j}[-N_j(u)]_+,\quad
N_j(u)=\sum_{v\le u}(R_{j,v}+A_{j,v}-O_{j,v}).
$$

h_j는 계약 수행 기간 [일/틱], K_j는 CU, [x]_+=max(0,x)이다. 임금, 기존 지급 의무, 대기 시간은 공통 현금 경로로 함께 계산한다. 위험 시나리오를 사용할 경우 K_j의 분위수 또는 최악값으로 스트레스 테스트한다. 이미 확보된 대출 한도는 실제 인출 일정·제약을 함께 고려한다. K_j에 합리적인 변동성 완충 m_j를 더한 값을 M 후보로 두고, 복구 가능한 계약 경로 중 하나를 보존한다. 계획 시점에 아직 발생하지 않은 실제 미래 수익을 사용하지 않는다.

참조: Richards, Verlyn D.; Laughlin, Eugene J. (1980), Financial Management 9(1), 32–38, A Cash Conversion Cycle Approach to Liquidity Analysis. 현금 회수의 시간 요소를 다룬다. https://doi.org/10.2307/3665310 ; 회계 전문지의 해설 https://www.journalofaccountancy.com/issues/2013/may/20126764/ . CCC의 요약 지표는 재고 보유일 + 매출채권 회수일 − 매입채무 지급 유예일이며, 게임 내에서는 개별 현금 사건열을 우선 사용한다. CCC 개별 일수의 기준은 각각 일평균 매출원가/매출/구매액 등 정의를 고정한다. 게임 보호 유동성의 보편적 권장 일수: **not found**.

### 3.2. 평판: 할인된 성공/실패 증거

Audun Jøsang, Roslan Ismail (2002), The Beta Reputation System, 15th Bled Electronic Commerce Conference. 성공/실패의 증거를 누적하는 베타 분포 방식과 오래된 관측의 할인(망각 계수)을 제시했다. https://aisel.aisnet.org/bled2002/41 ; https://sites.cc.gatech.edu/fac/Charles.Isbell/classes/reading/papers/josang/JI2002-Bled.pdf

NPC i 또는 관련 계약군에 대해 k번째 확정 성과 y_{ik} (성공=1, 실패=0) 및 검증된 성과 가중치 w_{ik}≥0을 기록한다.

$$
r_{i,k+1}=\lambda_i r_{ik}+w_{ik}y_{ik},\qquad
s_{i,k+1}=\lambda_i s_{ik}+w_{ik}(1-y_{ik})
$$
$$
\alpha_i=\alpha_0+r_i,\quad\beta_i=\beta_0+s_i,\quad
\hat q_i=\frac{\alpha_i}{\alpha_i+\beta_i}
$$
$$
\mathrm{Var}(q_i)=\frac{\alpha_i\beta_i}{(\alpha_i+\beta_i)^2(\alpha_i+\beta_i+1)}.
$$

r, s는 양·음의 가중 증거량 [건 상당, 무차원]; λ∈[0,1]은 평가 사건당 할인; α0,β0>0은 사전분포의 무차원 형태모수; q̂_i는 예상 성공률 [0~1]. 원 논문은 기본 Beta(1,1) 기반을 설명한다. 할인된 가중 증거는 독립 베르누이 표본의 정확한 사후분포로 자동 인정할 수 없으며, 불확실성은 검증/보정한다. 사건별 할인만 구현하면 거래가 없는 동안 값이 바뀌지 않는다. 시뮬레이션 시간 할인으로 바꿀 경우 별도 설계로 λ(Δt)=2^(−Δt/h_R)를 사용한다. h_R [일]은 증거량 반감기; 원 연구가 권장하는 게임 반감기가 아니라 정의상의 수학적 관계다.

추천: 해당 고객의 실제 피해, 해당 계약군 관련성, 확정 납품 결과 및 검증된 시정조치만 업데이트한다. 다른 NPC로의 전파는 관계 모델과 근거를 명시하고 상한을 둔다. 싸구려 계약 무한 반복으로 모든 계약군의 평판을 복원하거나 시간을 흘려보내기만 해서 모든 평판이 리셋되는 것을 별도 악용 테스트한다. FAR 15.305는 맥락·추세·시정조치를 참고할 근거이며 게임 수치 표준은 아니다. https://www.acquisition.gov/far/15.305 ; https://aisel.aisnet.org/bled2002/41

### 3.3. 계약 접근 및 실행 가능 집합

제안 목록 J_t, 현재 상태 x_t, 정보 I_t로 다음을 정의한다.

$$
\mathcal F_t=\{j\in J_t: e_j(x_t,I_t)=1,\ C_t+L^{avail}_t\ge K_j,\ \hat q_{i(j)}\ge\theta_j,\ \Pr(\mathrm{onTime}_j\cap\mathrm{qualityOK}_j\mid I_t,\pi)\ge\rho_j,\ \mathbb E[\Delta C_j\mid I_t,\pi]>0\}.
$$

e_j는 장비, 자격, 위치, 이미 맡은 계약, 규제 등의 hard constraint [0/1]; L^{avail}_t는 계약 수행 중 필요한 시점에 확보 가능한 금융 한도 [CU]; θ_j는 평판 요구값 [0~1]; ρ_j는 설정한 성공 가능성 기준 [0~1]; π는 실행 정책, ΔC_j는 계약 기간 순현금 기여 [CU]이다. 확률은 관측 가능한 상태 및 예측 모델을 사용하고 참 미래를 보지 않는다. 확률의 교정 데이터가 없으면 보수적 시나리오 검사로 대체하고 불확실성을 표시한다. 비수익 계약도 다른 전략적 이유로 가능할 수 있으므로 모든 적격 계약의 집합과 양의 기대 기여를 가진 지속 가능한 집합을 각각 기록한다. 공식 적격성 구조의 참고: https://origin-www.acquisition.gov/far/9.104-1 .

NPC 선정은 제안: 경성 적격성은 안전/역량에 사용하고 평판은 일반 계약에서는 선정 가중치 또는 확률에 적용한다. 예시:

$$
\Pr(\mathrm{award}_j\mid e_j=1,I_t)=\sigma(b_j+\gamma_j\hat q_i+\mathbf z_j^\top\mathbf\delta_j),\quad \sigma(v)=1/(1+e^{-v}).
$$

b는 절편, γ는 평판 민감도, z는 가격·관계·역량 등의 표준화 입력, δ는 무차원 계수. 경쟁 입찰 한 건을 여러 플레이어가 동시에 수주하는 오류를 막기 위해 실제 계약 배정 모델을 사용한다. 독립 로지스틱은 개별 조건부 추정용일 뿐 상호 배타적 배정 전체를 표현하지 못한다. 실측 γ, θ, ρ 및 보상 할인율: **not found**. 본 식은 제안이며 실제 평판 연구를 근거로 계수를 정하지 않는다. https://doi.org/10.1007/s10683-006-4309-2 ; https://doi.org/10.1111/j.1467-6451.2010.00405.x

복구 계약은 단순 메뉴의 존재가 아니라 K_j, 기술적 적격성, 마감, 실제 보상 수령까지 실행 가능한 경로여야 한다. 저자본 일감(고용주 장비/재료, 선급금, 단계 납품)을 제공할 수 있지만 정상 계약보다 순수익률·성장 보상을 불리하게 설계할 수 있다. 안전·품질 요구는 예외 처리하지 않는다. 정상 계약이 모두 잠겨도 해당 고객 또는 다른 저위험 고객의 재검증 절차를 통한 복귀가 가능하도록 가설을 세운다. 구현 유추: SCS 2012 https://cdn.akamai.steamstatic.com/steam/apps/227300/manuals/ETS2_manual_en.pdf ; FAR https://www.acquisition.gov/far/15.305 .

### 3.4. 확률적 도달 가능성으로 진짜 함정 검사

Luc Doyen, Michel De Lara (2010), Stochastic viability and dynamic programming, Systems & Control Letters 59(10), 629–634. 불확실한 이산시간 동역학의 상태·제어 제약에 대한 확률적 생존가능성 및 동적계획법을 제시한다. https://doi.org/10.1016/j.sysconle.2010.07.008 ; https://arxiv.org/abs/1002.1140 . Niklas Schmid, John Lygeros (2023), IFAC-PapersOnLine 56(2), 11229–11234, Probabilistic Reachability and Invariance Computation of Stochastic Systems using Linear Programming. 유한 기간 확률 도달/불변/도달-회피 문제의 계산법을 다룬다. https://doi.org/10.1016/j.ifacol.2023.10.853 ; https://doi.org/10.3929/ethz-b-000616709 .

게임에 적용하는 제안(수식 자체는 본 문제의 Bellman 형태):

$$
x_{t+1}=f(x_t,a_t,\xi_t),\quad x=(C,D,B,\mathbf r,\mathbf s,\text{자산·재고·계약·시각}),
$$
$$
V_0(x)=\mathbf1[x\in\mathcal R],
$$
$$
V_{h+1}(x)=
\begin{cases}
1 & x\in\mathcal R\\
0 & x\in\mathcal Z\\
\max_{a\in A(x)}\mathbb E[V_h(f(x,a,\xi))] & \text{otherwise}.
\end{cases}
$$

R은 회복 목표 집합, Z는 회복 전 도달하면 종료되는 구조적 잠김 집합, A(x)는 관측 정보로 선택 가능한 합법 행동(대기, 복구, 자산 매각, 계약 수행 등 포함), ξ는 외생 난수(고장, 수요, 제안 등), h는 남은 결정 단계 [회], V는 회복 전 잠김을 피하면서 h단계 이내 회복할 최대 확률 [0~1]. 이 식은 충분한 상태를 갖는 MDP에 대한 정의이며 부분 관측에서는 정보 상태/신념 상태에 대해 계산하거나 실현 가능한 고정 정책으로 평가한다. R과 Z는 겹치지 않도록 설계한다. V=0 또는 아주 작을 때 상태가 사실상 막혔는지 판단하는 후보로 사용하되 근사 탐색 실패와 실제 수학적 불가능을 구별한다. 최적 정책의 높은 V는 실제 사용자 회복의 증거가 아니다. 사용자 정책의 회복 확률을 따로 측정한다.

## 4. (c) 보고된 수치, 전용 가능성 및 미발견 항목

| 관측/설정 | 보고된 수치, 단위/분모 | 조건 및 전용 범위 | 출처 |
|---|---|---|---|
| 리스폰 비교 | n=72명, 네 실험 조건 | 동일 2D 플랫폼 게임. 페널티 현금 비율로 환산 불가 | Cuerdo et al., IEEE CoG 2021 https://ieee-cog.org/2021/assets/papers/paper_70.pdf |
| 실패 유형 분류 | 62개 플랫폼 게임 | 사례 분류, 장르 횡단 빈도 분포 아님 | Cuerdo 2022 UC Santa Cruz https://escholarship.org/uc/item/58z477g6 |
| 확률 피드백 실험 | n=218명, 3개 실험. 중간 구간의 고정 저승률은 실험별 50%, 25%, 44%; 분모는 해당 구간 시행 수 | 숫자 선택 실험에서 사용한 처치값. 벌금·계약 성공률의 권장값 아님 | Zhang & Dyson 2026 https://www.nature.com/articles/s41539-026-00414-w |
| 끈기와 포기 | N=3,632명 | 확률 보상 선택지를 영구 포기할 수 있는 제한 시행 과제 | Sukhov et al. 2025 https://pubmed.ncbi.nlm.nih.gov/40522821/ |
| 높은 평판 vs 신규 계정 | 지불의사 차이 판매가격 대비 8.1% | 빈티지 엽서 matched lots, 동일 판매자, 계정 조건. 게임 할인율로 직접 사용 금지 | Resnick et al. 2006 https://doi.org/10.1007/s10683-006-4309-2 |
| 부정 평가 이후 시장 동학 | 주간 판매 증가율 +5%→−8%; 후속 부정 평가 도착 속도 25% 빠름 | eBay 판매자 이력; 주문·업종·플랫폼·이탈 선택 효과 고려 | Cabral & Hortaçsu 2010 https://doi.org/10.1111/j.1467-6451.2010.00405.x |
| 베타 평판 | λ∈[0,1] 무차원/평가 사건 | 수학적으로 가능한 범위. 경험적으로 최적인 게임 λ는 not found | Jøsang & Ismail 2002 https://sites.cc.gatech.edu/fac/Charles.Isbell/classes/reading/papers/josang/JI2002-Bled.pdf |
| OpenTTD 금융 위험 | 회복 조건 C−B≥−B_max, 파산 검사 소스에서 월별 호출 | 게임 설정 및 구현 버전 의존. 절대 현금액/기간을 공장 게임에 옮기지 않음 | OpenTTD 소스 https://docs.openttd.org/source/d9/ddd/economy_8cpp_source |
| PXI 플레이 경험 척도 | 개발에 전문가 64명, 검증 참여자 529명; 핵심 구성개념 10개×3문항, 문항 −3~+3의 7점 척도 | 원 척도·채점 방식 유지. 번역/문항 변경 시 별도 검증 | Vanden Abeele et al., 2020, International Journal of Human-Computer Studies 135, 102370 https://doi.org/10.1016/j.ijhcs.2019.102370 ; https://playerexperienceinventory.org/docs |
| 실제 계약 실패당 벌금/가용 현금 비율 | not found | 계약 종류·손실 추정·관할·현금 정산일에 의존. FAR은 특정 고정 비율을 제시하지 않음 | https://www.acquisition.gov/far/11.501 |
| 게임에서 최적 유예 상환률/보호 현금 일수/복구 계약 보상 할인 | not found | 게임별 직접 플레이테스트 필요 | 간접 참고 https://jesperjuul.net/text/losttime/ ; https://cdn.akamai.steamstatic.com/steam/apps/227300/manuals/ETS2_manual_en.pdf |
| 동일 실패 뒤 정상 계약 전멸 확률 및 복구 시간의 공장 게임 실측 범위 | not found | 이번 조사에 직접 해당하는 공개 연구 미확인 | 검색한 게임 실패 연구 https://ieee-cog.org/2021/assets/papers/paper_70.pdf ; 데이터 설명 https://www.nature.com/articles/s41597-023-02530-3 |

숫자가 없다고 산업 물리 수치의 정밀도를 흉내 내어 임의 계수를 등록하면 안 된다. 탐색용 무차원 축은 G/실패 전 가용 현금(분모 양수일 때), G/대표 계약 순현금 기여, M/K_j, η, λ, θ, ρ 및 회복 계약/정상 계약의 기대 순현금률 비율이다. 분모 0 이하이면 비율을 결측으로 기록하고 절대 차를 사용한다. 초기 탐색 격자는 예컨대 G/C_pre={0,0.1,0.3,0.5,0.8}, η={0.25,0.5,1}, λ={0.8,0.9,1}로 설정 가능하다. 이 값은 본 보고서가 선택한 **합성 실험 수준**이며, 문헌이 제공한 권장 범위는 **not found**. λ의 허용 수학 범위의 출처는 위 Jøsang–Ismail이다. 실측 분포가 나오면 실제 분위수에 맞추어 탐색 범위를 다시 고정한다.

## 5. (d) 공개 검증 자료 — 실패 이후 궤적의 접근 조건 및 결손

엄격한 적합성 기준: (i) 동일 초기 맵·자산/현금·평판·계약 및 동일 실패 사건, (ii) 페널티 정책만 다르게 배정, (iii) 실패 이후 사건 순서/시각·수입/지출·평판·제안 및 적격 계약·선택·실제 회복/이탈, (iv) 데이터 이용 조건 명시. 이 네 항목을 동시에 충족하는 공개 공장·물류 게임 플레이테스트 데이터: **not found**. 검색은 종료된 것이 아니라 현재 자료 범위에서의 판정이다.

| 공개 자료 | 단위 및 접근 조건 | 활용 가능 범위 | 결정적 결손 |
|---|---|---|---|
| Zhang & Dyson (2026), npj Science of Learning 11, 41 | 참가자별 시행 단위 비식별 원자료, 구간 요약 및 README를 저자가 OSF에 공개했다고 명시. 논문상 접근 제한 없음. https://osf.io/k864p/ ; https://www.nature.com/articles/s41539-026-00414-w | 부정적 결과 이후 기존/새 전략 선택, 연속 결과와 정책 변화 분석 | 공장 게임이 아니며 동일 실제 실패에 대한 현금/평판/계약 궤적 없음. OSF 파일 목록 직접 열기 실패; 파일 라이선스·다운로드·재분석은 not found/미실행 |
| Vuorre, Matti; Magnusson, Kristoffer; Johannes, Niklas; Butlin, James; Przybylski, Andrew K. (2023), Scientific Data 10, 622, PowerWash Simulator | 자원자 11,080명, 39개국, 222일, 15,772,514 게임 사건; 데이터와 코드북 CC0, 사건별 CSV 압축본. https://doi.org/10.17605/OSF.IO/WPEH6 ; https://doi.org/10.1038/s41597-023-02530-3 | 세션/사건 로그 설계와 진행·동기 측정 사례 | 자발적 관찰 자료; 페널티 무작위 배정과 매칭된 계약 실패·채무·평판이 없음. 이번에는 논문 데이터 설명만 확인, CSV 재분석 미실행 |
| Cuerdo et al. (2021), IEEE CoG; Cuerdo (2022) 박사학위논문 | 공개 논문·학위논문 설명, 72명 4조건 | 실패 시 진행 손실과 경험 측정의 실험 설계 참고 | 참가자별 전체 실패→재시도 원자료, 재사용 라이선스 not found. 4조건을 같은 개인의 쌍으로 오인 금지. https://ieee-cog.org/2021/assets/papers/paper_70.pdf ; https://escholarship.org/uc/item/58z477g6 |
| Anderson (2020), Cuphead 행동 코딩 | 공개 연구 설명 및 학위 저장소 발췌 | 실패 후 재시도·전략 적응·포기의 행동 분류 | 공개 원본 영상/사건별 데이터/라이선스 not found; 매칭된 금융 실패 없음. https://experts.umn.edu/en/publications/hits-quits-and-retries-player-response-to-failure-in-a-challengin/ ; https://escholarship.org/uc/item/99k2x2d0 |
| OpenTTD | 공개 소스; 저장소 LICENSE 참조 https://github.com/OpenTTD/OpenTTD/blob/master/COPYING.md ; 소스 https://docs.openttd.org/source/d9/ddd/economy_8cpp_source | 동일 상태 저장 및 구현 차이를 검증하는 기계적 테스트 후보 | 사람의 매칭된 실패 이후 플레이 궤적 아님. 라이선스 파일 본문 별도 검증 not found; 공개 코드라고 해서 사용자 로그가 제공되는 것은 아님 |

대체 공개 자료는 측정법·모델 구조·행동 코딩을 검증하는 보조 자료에 한정한다. 추후 자체 플레이테스트 공개용 데이터에는 동의·익명화·재식별 방지·이용 조건·코드북·맵 및 시드 해시를 함께 명시한다. 공개 가능 여부를 참여자 동의 없이 가정하지 않는다.

## 6. (e) 재현 가능한 비교 실험

### 6.1. 가설, 비교 팔 및 지표

- B0: 가상 기준판. 추가 벌금 전액 즉시 납부, 일반 계약 평판/유동성 경성 임계치, 별도 복구 계약 없음. 실제 제품 기준판은 현행 설정을 읽고 봉인해야 한다.
- B1: 현금 징수 상한+채무 유예만 변경.
- B2: 자본·평판 장벽이 낮은 복구 계약만 추가.
- B3: B1+B2. 같은 계약 실패의 손실과 총 추가 벌금 채권은 모두 동일.
- 추가 제품 실험 B4: B3에 평판 할인·시정조치·일반 계약 연속형 배정 적용. B3 효과와 혼합하지 않는다.
- 진단용 Bfree: 추가 게임 페널티를 제거하지만 실비는 남긴다. 과도한 지원이 위험·의미를 없앴는지 비교하는 상한/대조이지 기본 추천은 아니다.

모든 팔은 같은 실패 전 상태와 동일 외생 사건에서 분기한다. Glasserman, Paul; Yao, David D. (1992), Management Science 38(6), 884–908, Some Guidelines and Guarantees for Common Random Numbers: 차이의 분산을 줄이는 공통 난수 방법과 효과 성립 조건을 분석한다. https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers . 단순 동일 seed만 사용하면 행동 차이로 난수 소비 순서가 바뀔 수 있으므로 사건 종류·계약 ID·시각·반복 ID로 외생 스트림을 고정한다. 분기 후 계약 선택 차이는 결과의 일부다. 모든 팔에 같은 의미의 사건을 매칭하고 동일하지 않은 사건에 억지로 같은 결과를 부여하지 않는다.

**주 지표 1 — 회복시간.** 고정한 회복 목표 R의 최초 충족:

$$
T_R=\inf\{t\ge0:x_{t_0+t}\in\mathcal R\},\qquad
\mu_H=\frac1N\sum_{n=1}^N\min(T_{R,n},H).
$$

H는 추적 한도 [시뮬레이션 일 또는 실제 플레이 분], N은 실패 직후 팔에 배정된 에피소드 전체, T_R=∞이면 H로 제한한다. μ_H는 제한된 평균 미회복 시간 [일/분], 낮을수록 유리하다. H 내 회복률 p_R(H)=회복 에피소드 수/N도 보고한다. 회복 성공자만의 평균은 선택편향을 유발할 수 있으므로 보조 지표로만 사용한다. 완전 추적 데이터에서의 제한 시간 정의이다. 중도 추적 손실이 있을 때는 추적 손실 처리와 민감도 분석을 별도로 한다.

**주 지표 2 — 실행 가능 계약 전멸 확률.**

$$
L_n(H)=\mathbf1[\exists t\in[0,\min(H,T_{R,n})]:|\mathcal F_{n,t}|=0\ \text{at a decision opportunity}],\quad
\hat p_L(H)=\frac{\sum_n L_n(H)}N.
$$

분모는 전체 실패 에피소드이지 전체 계약 수나 전체 틱 수가 아니다. 현재 실행 계약이 진행 중인 경우, 단순히 새로 받을 필요가 없는 경우, 제안 생성 주기가 아직 오지 않은 경우를 구분해 보조 지표로 분리한다. 명목 제안 전멸, 기술적 적격성 전멸, 자금상 전멸, 평판상 전멸, 양의 기대 기여 계약 전멸, 정상 계약만 전멸, 복구 계약 포함 전멸을 각각 기록한다. 잠김이 일시적이면 새 제안까지 대기/기존 계약 정산 등 가능한 행동을 포함해 §3.4를 다시 계산한다. 영구적으로 흡수되는 구조적 실패 Z, 회복 전 최초 계약 전멸, 전멸 지속 시간, 회복 후 다시 전멸을 별도 보고한다. 계약이 하나도 없는 시각의 비율 [틱/전체 추적 틱]도 계산 가능하지만 에피소드 전멸 확률과 동일하지 않다.

**인간 실험의 이탈.** 자발적 종료·재시작은 플레이 결과이지 통상적 누락으로 삭제하지 않는다. 회복을 영구히 관측할 수 없는 종료는 경쟁 사건으로 정의할 수 있다. 완전 추적일 때 각 사건의 최초 발생 누적 비율, 경쟁 위험이 있는 불완전 추적일 때 Aalen–Johansen 누적발생률을 사용한다.

$$
\widehat{F}_R(t)=\sum_{u\le t}\widehat S(u-)\frac{d_R(u)}{Y(u)},\quad
\widehat S(t)=\prod_{u\le t}\left(1-\frac{d_{all}(u)}{Y(u)}\right).
$$

Y(u)는 직전 위험 집합의 에피소드 수, d_R은 해당 시각 회복 건수, d_all은 정의된 모든 경쟁 사건 포함 최초 사건 수. 경쟁 사건을 단순 검열하여 1−KM으로 회복률을 구하면 과대추정할 수 있다는 방법론: Peter C. Austin, Douglas S. Lee, Jason P. Fine (2016), Circulation 133(6), 601–609, Introduction to the Analysis of Survival Data in the Presence of Competing Risks. https://doi.org/10.1161/CIRCULATIONAHA.115.017719 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4741409/ . 재시작/재접속 이후도 같은 목표로 추적할지 사전 명시한다.

**위험이 살아 있는지 측정할 보조 지표.** 실패 조건부 순자산 손실 CU, 미수 채무 CU, 정상 계약 상실 시간, 최초 수락까지의 실제 시간(분), 재시도율(실패 후 사전 정의 창 안에 다시 실행한 에피소드/N), 전략 변경률(재시도 중 수정 행동이 확인된 에피소드/재시도 에피소드; 전체 실패 기준값도 병기), 정상 계약 비중, 고의 실패 후 기대 순자산 차이, 전체 플레이 세션 중 이탈률, 설문 PXI의 challenge·mastery·autonomy·progress feedback. PXI는 정식 전체 척도를 적용하고 결과를 해당 구성개념별로 평균한다(예: 구성개념 3문항 점수 합/3, 점수 범위 −3~+3). 정식 측정법: Vanden Abeele, Vero; Spiel, Katta; Nacke, Lennart; Johnson, Daniel; Gerling, Kathrin, 2020, IJHCS 135, 102370 https://doi.org/10.1016/j.ijhcs.2019.102370 ; https://playerexperienceinventory.org/docs . 이탈 감소만으로 게임성이 개선되었다고 판정하지 않는다.

### 6.2. 실행한 작은 합성 사례 — 단위 테스트 및 반례

목적: 제안 모형이 단순한 현금만의 정책보다 나을 수 있는지, 그리고 복구 계약의 존재가 회복을 보장하지 않는지 확인. 데이터는 모두 본 보고서가 만든 가상값이며, 출처는 아래 코드와 입력 표이다(외부 경험적 계수: **not found**). 1단계=1일, 6일 H, 매일 일감 하나 선택, 정상 우선 정책. 모든 팔 동일 초기 실패에서 손실 및 추가 벌금 50 CU, 부정 피드백 1건. 반복 실패의 순손실은 계약별 정액에 이미 포함되며 별도 추가 벌금을 매일 반복 부과하지 않는다. 이것은 최초 페널티 구조만 격리한 단순 모형으로 제품에서의 연속 추가 벌금 스트레스는 별도 검사한다.

| 입력 | 개발 A(저현금) | 개발 B(여유 현금) | 별도 사례 C(가혹) |
|---|---:|---:|---:|
| 실패 직전 현금 CU | 100 | 140 | 90 |
| 최초 실패 실비 CU | 20 | 20 | 30 |
| 추가 벌금 CU | 50 | 50 | 50 |
| 실패 전 성공/실패 증거 r,s [건] | 4,1 | 4,1 | 2,1 |
| 정상 계약 필요 현금 CU | 35 | 35 | 45 |
| 정상 계약 성공 확률 | 0.8 | 0.8 | 0.7 |
| 복구 계약 성공 확률 | 0.7 | 0.7 | 0.6 |

공통: 정상 평판 기준 0.6(베타 평균), 정상 계약 성공 시 +25 CU/일, 실패 시 −15 CU/일, 복구 계약은 최소 현금 15 CU이고 평판 요구를 두지 않으며 성공 +12 CU/일, 실패 −8 CU/일. 양·음 성과 모두 증거 1건, λ=1, Beta(1,1). 보호액은 정상 계약의 평판 조건 충족 시 그 필요 현금+5 CU, 그렇지 않으면 복구 계약 필요 현금+5 CU. 유예 채무는 성공한 날에 보호액 초과분에서 100%까지 상환. B1 단독에서 정상 평판 미달 시 복구 기준의 보호액을 쓰는 것은 B3에서 해당 기능을 제거한 의도적 절제 실험이며, 보호액 자체가 실제 복구 경로를 만들어 주지는 않는다. 회복은 현금이 실패 전 금액 이상, 채무=0, 정상 계약 접근 가능의 동시 충족. 정상과 복구의 공급은 항상 있다고 가정, 실행 가능 계약이 0이면 흡수 상태. 실제 맵에서는 대기·매각·금융·기존 정산 등이 있으므로 이 단순 가정을 적용하지 않는다.

아래는 확률 가지를 모두 열거한 실제 계산 결과(부동소수점 반올림, 표의 확률은 전체 가상 시행 경로의 확률 질량). 계약 선택이 달라지면 성공률도 달라지므로 각 상태의 조건부 확률을 적용했다. 무작위 표본 오차가 아니라 모형 가정의 오류가 주된 위험이다.

| 사례/팔 | 최초 현금 CU | 최초 유예 채무 CU | 6일 내 회복 % | 회복 전 계약 전멸 % | 제한 평균 미회복 시간 일 |
|---|---:|---:|---:|---:|---:|
| A B0 | 30 | 0 | 0 | 100 | 6.00000 |
| A B1 | 40 | 10 | 70.8608 | 29.1392 | 4.30016 |
| A B2 | 30 | 0 | 62.7200 | 11.0034 | 5.13984 |
| A B3 | 40 | 10 | 78.0288 | 4.3644 | 4.22848 |
| B B0 | 70 | 0 | 70.8608 | 29.1392 | 4.30016 |
| B B1 | 70 | 0 | 70.8608 | 29.1392 | 4.30016 |
| B B2 | 70 | 0 | 78.0288 | 0 | 4.22848 |
| B B3 | 70 | 0 | 78.0288 | 0 | 4.22848 |
| C B0 | 10 | 0 | 0 | 100 | 6.00000 |
| C B1 | 20 | 10 | 0 | 100 | 6.00000 |
| C B2 | 10 | 0 | 0 | 100 | 6.00000 |
| C B3 | 20 | 10 | 10.5840 | 66.3040 | 5.89416 |

A에서 B3는 B0보다 계약 전멸 확률을 95.6356%p 낮춘다. B에서는 현금 상한만으로 차이가 없지만 복구 접근이 유용한 결과를 낸다. C에서 B3는 상대 개선에도 불구하고 전멸이 매우 크다. C의 낮은 복구 계약 수익성과 평판·현금 장벽 때문에 실패 재발 시 회복이 어렵다. 따라서 “유예+복구 계약이면 항상 안전하다”는 가설은 이 합성 반례에서도 기각된다. C는 설계 비교에 넣은 별도 스트레스 사례이지 독립적으로 봉인된 외부 held-out 인간 데이터는 아니다. 외부 독립 held-out: **not found**. 다음 절의 제품 보류 검증을 실제 held-out로 수행해야 한다.

재현 코드(Python 3 표준 라이브러리만 사용; 이 보고서 작성 중 실행함):

```python
from functools import lru_cache

def run(case, arm):
    c0, loss, r, s, k, pn, pf = case
    H, fee, kf = 6, 50, 15
    def rep_ok(r, s):
        return 5*(r+1) >= 3*(r+s+2)
    def reserve(r, s):
        return (k if rep_ok(r,s) else kf) + 5
    s += 1
    c = c0 - loss
    d = 0
    if arm in ('cap','both'):
        pay = min(fee, max(0, c-reserve(r,s)))
        d = fee-pay
        c -= pay
    else:
        c -= fee

    @lru_cache(None)
    def go(t,c,d,r,s):
        normal = c >= k and rep_ok(r,s)
        rescue = arm in ('access','both') and c >= kf
        if c >= c0 and d == 0 and normal:
            return (1., 0., float(t))
        if not (normal or rescue):
            return (0., 1., float(H))
        if t == H:
            return (0., 0., float(H))
        p = pn if normal else pf
        win = 25 if normal else 12
        loss = 15 if normal else 8
        def step(ok):
            cc = c + (win if ok else -loss)
            rr, ss, dd = r+ok, s+(not ok), d
            if ok and dd:
                z = min(dd,max(0,cc-reserve(rr,ss)))
                cc -= z
                dd -= z
            return go(t+1,cc,dd,rr,ss)
        a,b = step(True),step(False)
        return tuple(p*x+(1-p)*y for x,y in zip(a,b))
    return (c,d,*go(0,c,d,r,s))

cases = {
    'A': (100,20,4,1,35,.8,.7),
    'B': (140,20,4,1,35,.8,.7),
    'C': (90,30,2,1,45,.7,.6),
}
for name,case in cases.items():
    for arm in ('base','cap','access','both'):
        print(name,arm,run(case,arm))
# Output: (initial cash, initial debt, P(recover),
#          P(lock before recovery), restricted mean days)
```

코드의 base/cap/access/both는 B0/B1/B2/B3. 상태별 성공/실패의 정확한 확률을 합산하는 방식이라 표본 seed는 없다. 공통 U∼Uniform(0,1)을 단계별로 미리 고정하고 성공 조건 U<p를 사용해 각 팔을 재실행하면 동일 주변 확률을 추정하는 쌍 실험을 만들 수 있다. 이 모형은 일정 고정 제안, 즉시 정산, 단일 행동, 단일 평판, 반복 벌금 단순화 때문에 제품 성능 예측이 아니다.

### 6.3. 실제 제품에서 봉인한 기준판과 held-out

1. 설정·소스 버전 및 failure snapshot hash를 봉인. 현재 제품의 baseline 벌금/평판/접근 정책을 그대로 B0로 저장(현재 코드/기본값 미확인). 비용 원장과 게임 페널티 원장을 분리하는 계측만 추가한 팔이 B0와 동일 결과인지 먼저 검증.
2. 학습용 맵/실패 종류: 재고 부족, 장비 고장, 물류 지연, 품질 재작업, NPC 계약 해지; 현금과 평판을 각각 낮음/중간/높음의 실제 관측 분위수로 층화한다. 계약 만기와 보상 지급 지연도 층화한다.
3. 진짜 held-out: 개발에 사용하지 않은 다른 맵 전체와 미사용 외생 시드, 서로 다른 NPC 그래프 및 계약 공급 빈도, 결합 실패(예: 수리비+품질 위반), 현금 낮음+부정 평판+대금 회수 지연 상태. 연구 책임자가 튜닝 전에 ID/해시를 고정. 파라미터 선택 뒤 단 한 번 판정하고 재튜닝 시 새 held-out를 지정한다.
4. 같은 사전 실패 상태를 복제해서 B0~B3 정책만 변경한 시뮬레이션. 플레이어 정책은 합리적 대안 탐색, 초보 단순 선택, 이익 우선, 위험 회피, 고의 실패 악용 등을 명시. 오라클과 실제 정책은 별도 표로 보고.
5. 사람 테스트: 동일 실패 사건(스크립트)까지의 학습/설명을 동일하게 하고 실패 처리 직전 무작위 배정. 실패 경험 후 경제/평판/UI 차이만 제공. 1차는 사람 간 비교로 기억 효과 방지; 별도 교차설계면 시나리오 순서·학습효과 균형. 자유 플레이의 자연 실패 코호트도 별도 모집하여 스크립트 실패의 외적 타당성을 검증.
6. 추적 H는 예를 들어 정상 계약 현금회전 기간의 배수와 실제 플레이 시간 창을 사전 등록. 예시 창 7 시뮬레이션 일, 30 실제 플레이 분은 합성 설계 후보일 뿐 공개 산업/게임 표준 **not found**. 종료·재시작·AFK·기술 장애의 처리 규칙을 봉인한다.
7. 필수 로그: participant/session/episode/scenario/map_version/policy_version/seed, sim_tick/wall_elapsed, failure_id/cause/severity, cash_before/cash_after/real_loss/penalty_assessed/paid/deferred/debt, npc_id/r/s/reputation_before_after, offer_id, up-front funding need, due time, physical_eligible/financial_eligible/reputation_eligible/positive_margin/decision_opportunity, options_visible/selected_action/action_latency, receipts/outlays, quit/restart/recovered/censored, terminal reason. ID는 익명 식별자로 처리. 관측 불가 변수에는 not found/unknown 구분.

### 6.4. 판정 계약(제안), 통계 및 무효화 조건

짝 i의 차이 D_i=Y_{i,B3}−Y_{i,B0}, Y는 제한 시간이나 전멸 0/1 지표. 표본 평균 차이는 (ΣD_i)/N. Var(Y_B3−Y_B0)=Var(Y_B3)+Var(Y_B0)−2Cov(Y_B3,Y_B0). CRN이 분산을 줄이는지 실제 짝 상관을 확인한다. 출처: Glasserman & Yao 1992 https://doi.org/10.1287/mnsc.38.6.884 . 신뢰구간은 쌍 단위 bootstrap 또는 사전 지정한 대응 분석으로 계산. 여러 에피소드가 같은 플레이어/맵에서 반복되면 해당 군집 단위로 재표집. 이분형의 불일치 쌍 수를 따로 보고하며 기준판 분모와 후보 분모를 일치시킨다. 0건 관측을 위험 0으로 단정하지 않는다. 독립 베르누이 N회에서 사건 0건이면 단측 95% 정확 상한은 (1−p)^N=0.05를 풀어 p_U=1−0.05^(1/N)으로 얻는다. 예를 들어 독립 100회에서 약 2.95%, 300회에서 약 0.994%이다(이항식으로 직접 계산). 반복이 군집이면 이 단순 N을 적용하지 않는다.

사전 등록할 예시 승인 규칙(아래 수치는 저자가 선택한 가상 판단 계약이며 실제 합의/실측 기준 not found): held-out에서 B3가 B0 대비 회복 전 계약 전멸 확률의 95% 신뢰 상한 기준 개선을 보이고, 제한 평균 미회복 시간도 감소하며, 절대 전멸 확률의 단측 95% 상한이 5% 이하. 초보/저현금/낮은 평판 층에서도 별도 상한을 충족하고 실제 비용 또는 안전·품질 위반이 늘지 않아야 한다. 재시도율, 정상 계약으로 복귀율, PXI challenge·mastery·autonomy에 대해 사전 합의한 비열등성 마진을 설정(실제 마진 not found). 여러 기준 중 무엇을 1차/안전/탐색 지표로 삼을지 사전 등록하고 다중 검정/추정 오차를 명시한다. 5%는 게임의 실증된 최적값이 아니다. 위 합성 C에서 B3의 66.304%는 이 후보 승인 기준에 명백히 미달한다.

무효화할 결과:
- 후보가 실패 직후 실비를 누락하거나 페널티 채무를 회계상 없애서만 회복한다.
- 적격 복구 계약이 화면상 존재하지만 선수금/부품/설비/시간 제약상 실제 이행 불가하다.
- 전멸이 줄었지만 상환 때문에 이후 실패의 위험이 커지거나 H 직후 대규모 잠김으로 밀려난다. H 연장·지연정산 스트레스 필요.
- 평균 회복만 개선되고 저숙련·저자본·희소 맵의 전멸/이탈이 악화된다.
- 계획적으로 실패하는 것이 정직한 수행보다 기대 순현금·성장·계약 접근에 유리해진다. 실패 경로와 무실패 경로를 동일 초기 상태·외생 충격에서 비교하고 실비, 채무, 순자산, 미래 계약 가치를 모두 포함한다.
- 위험 인지/도전감/숙련 보상이 저하되고 정상 계약보다 구제 경로를 반복 이용하는 것이 지배 전략이 된다.
- 실제 플레이어가 정보 부족으로 복구 경로를 발견하지 못해 행동 결과가 모델의 최적 정책 결과와 불일치한다.
- 위 예시 절대 위험 기준을 held-out에서 넘거나 표본이 부족하여 상한을 확정할 수 없다. 실제 독립 검증을 하지 않은 상태는 채택이 아니라 보류.

## 7. 구현·연구 라이브러리 적용 및 한계

권장 구현: failure event → 실제 손실/계약 원장 → 게임 추가 채권 평가 → 다음 계약의 유동성 필요 계산 → 즉시 징수 및 미수 채무 → NPC별 증거 업데이트 → 제안 및 적격성 계산 → 회복가능성 확인 → 플레이어에게 이유와 복구 선택을 표시. 회복 UI는 남은 채무, 필요한 최소 현금, 예상 지급일, 계약 접근 제한의 원인 및 개선 행동을 보여주는 제안이다. 실제 손실을 숨기지 않고 플레이어가 선택할 수 있는 다른 경로를 표시한다. 학술 근거는 §§2–3의 시간 비용, 회계, 적격성, 확률 도달 가능성 및 구현 사례이며, 이 전체 순서를 검증한 게임 원문은 not found.

라이브러리에는 domain-calibrated / contractual / play-design / synthetic-test / unverified를 별도 태그로 관리한다. 값마다 단위, 분모, 관측 창, 원문 URL, 조건, 원문 직접 확인 여부, 보정 데이터/버전, 적용 맵, 검증 상태를 저장한다. 합성 숫자는 실측 DB의 기본값으로 승격하지 않는다. 복구 정책의 부작용과 심리 결과를 분리한 실험이 필요하다.

연구자가 명시적으로 선택한 가정은 단일 플레이어 게임 모드, 유예 채무가 게임 페널티에만 적용되는 방식, 기대 양의 수익을 가진 계약 집합의 구분, 여섯 단계 합성 시험, 5%의 예시 승인 상한이다. 이러한 선택들은 프로젝트 소유자의 결정이나 산업 기준이 아니다. 이번 조사에서는 실제 제품 코드 및 플레이테스트 원자료를 읽지 않았고, 공개 OSF 원자료 파일 직접 접근을 완료하지 못했으며, 일부 원문 페이지는 접근 제한으로 출판사 초록/저자 보관본/검색 발췌를 활용했다. 직접적인 매칭 계약 실패 플레이테스트와 독립 검증: not found. 따라서 효과를 일반화하지 않는다.

## 8. 최종 권고 ↔ 원문 URL 매핑

| ID | 권고 | 근거 수준 / 아직 확인할 사항 | 출처 URL |
|---|---|---|---|
| G102-R01 | 실제 실패 손실, 계약상 채무, 현금흐름, 추가 게임 페널티를 분리 | 회계 표준·계약 제도 확립; 게임 적용 제안 | https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html/ ; https://www.acquisition.gov/far/11.501 |
| G102-R02 | 실패 횟수만이 아니라 회복·재작업의 실제 플레이 시간 측정 | 직접 게임 연구/이론; 공장 게임 수치 not found | https://jesperjuul.net/text/losttime/ ; https://ieee-cog.org/2021/assets/papers/paper_70.pdf |
| G102-R03 | 보호 유동성을 필요 자금 경로로 계산하고 추가 벌금의 즉시 징수를 제한, 잔액 채무 유지 | 회계·유동성 이론+게임 설계 가설; 최적 상한 not found | https://doi.org/10.2307/3665310 ; https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html/ ; https://docs.openttd.org/source/d9/ddd/economy_8cpp_source |
| G102-R04 | 실제 이행 가능한 저자본·저보상 복구 계약 및 재검증 경로 제공 | 개발사 구현 사례+제안; 최적 보상비 not found | https://cdn.akamai.steamstatic.com/steam/apps/227300/manuals/ETS2_manual_en.pdf ; https://origin-www.acquisition.gov/far/9.104-1 ; https://www.acquisition.gov/far/15.305 |
| G102-R05 | NPC/계약군별 할인 베타 평판 및 관련 시정조치 기록, 전체 시장 일괄 차단 금지 후보 | 평판 통계 모형 및 제도; 할인·전파 계수 not found | https://aisel.aisnet.org/bled2002/41 ; https://sites.cc.gatech.edu/fac/Charles.Isbell/classes/reading/papers/josang/JI2002-Bled.pdf ; https://www.acquisition.gov/far/15.305 |
| G102-R06 | 평판 효과의 비선형성과 조건 의존성 확인; 시장 실측값을 게임에 직접 대입하지 않기 | 시장 연구 두 종류, 게임으로 외삽 미확정 | https://doi.org/10.1007/s10683-006-4309-2 ; https://doi.org/10.1111/j.1467-6451.2010.00405.x |
| G102-R07 | 자금·품질·납기·설비의 제약을 포함한 계약 집합과 확률적 회복 가능성을 계산 | 확률 도달 가능성 이론 확립, 게임 모형 제안 | https://doi.org/10.1016/j.sysconle.2010.07.008 ; https://arxiv.org/abs/1002.1140 ; https://doi.org/10.1016/j.ifacol.2023.10.853 ; https://origin-www.acquisition.gov/far/9.104-1 |
| G102-R08 | 동일 실패 스냅숏·외생 스트림으로 기준판 및 단일 기능 제거 팔 비교, held-out 분리 | 통계 방법 근거; 본 보고서의 합성 검증만 실행 | https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers |
| G102-R09 | 전체 실패 에피소드 기준 회복시간·계약 전멸률, 경쟁 사건·검열 구별 | 생존분석 방법 확립; 게임별 승인 상한 not found | https://doi.org/10.1161/CIRCULATIONAHA.115.017719 ; https://jesperjuul.net/text/losttime/ |
| G102-R10 | 페널티가 도전감과 전략 선택을 지우지 않는지 실제 행동/PXI로 확인 | 검증된 척도와 직접·간접 행동 실험; 게임별 비열등성 마진 not found | https://doi.org/10.1016/j.ijhcs.2019.102370 ; https://playerexperienceinventory.org/docs ; https://ieee-cog.org/2021/assets/papers/paper_70.pdf ; https://doi.org/10.1037/xge0001790 |
| G102-R11 | 공개 보조 자료와 직접 검증 자료를 구별하고 동일 실패 이후 사건열 자체 수집 | 공개 데이터 설명 확인, 직접 매칭된 금융/평판/계약 데이터 not found | https://doi.org/10.1038/s41597-023-02530-3 ; https://doi.org/10.17605/OSF.IO/WPEH6 ; https://www.nature.com/articles/s41539-026-00414-w ; https://osf.io/k864p/ |
| G102-R12 | 복구 정책은 독립 held-out와 악용 시험을 통과할 때까지 기본값 채택 보류 | 본 보고서의 가상 C 반례; 제품 실험 미실행, 보편 최적 페널티 not found | https://doi.org/10.1016/j.sysconle.2010.07.008 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://www.nature.com/articles/s41539-026-00414-w ; 본문 §6.2 재현 코드 |
