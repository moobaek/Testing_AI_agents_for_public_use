---
id: Q119-webgpt-adjacent
question_id: Q119
domain: dispatch-loading
source: webgpt-adjacent
title: 운전 시간 규정(EU 561/2006)이 배차 최적화와 실효 용량에 주는 영향
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q119 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q119 연구 보고서 — 운전자 근로·운행시간 제약의 자원 분리, 동시 일정, 동적 재배차 및 유효 수송능력: 이웃 분야와 2021–2026년 연구

- 조사일: 2026-11-29 (한국 시간).
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q119/webgpt.md (master에서 GitHub 플러그인으로 열람, blob SHA 363df94462239efb74c0a4b9bbcabe2fce950ec9).
- 관점: 선행 보고서의 EU 법령 조항별 해설, 고전 TDSP/VRTDSP, Goel–Vidal 및 Kok 벤치마크의 차량 증가율, 단일 기사 상태기계, OR-Tools 휴게 API 설명을 재작성하지 않는다. 이 보고서는 그 위에 필요한 **복수 경로의 동기화, 사람과 장비의 분리, 유휴시간의 중첩, 실시간 복구, 예측과 검증의 분리, 운행능력의 인과적 분해**만을 추가한다.
- 조사 방법: 일반 웹 검색으로 출판사 논문, 대학 연구정보 페이지, 국제기관/공공기관 자료, 대회 공식 페이지와 공개 저장소를 확인했다. 최신 연구를 우선하며 2021–2026년 범위는 출판 연도 기준이다(Scott 등은 온라인 2020, 권호 2021). 체계적 문헌고찰을 새로 수행한 것은 아니다. Nature/Springer 원문 HTML, INFORMS 초록 및 저자 정보, EASA 공식 규칙 페이지 등을 열람했다. 일부 Elsevier/Wiley/저장소는 직접 열기에서 403 또는 cache miss였으므로 검색에 노출된 출판사 본문 발췌·초록과 대학/공공기관 서지정보에 근거한 범위를 명시했다. 원문 표/부록을 못 본 수치는 초록의 보고치로만 사용하며, 데이터 다운로드·코드 실행·실제 TAKT 판 실행은 하지 않았다.
- 근거 표기: **[법정/공식]** 공식 규정·지침, **[확립]** 일반적인 방법 또는 명확한 연구 결과의 범위, **[연구·조건부]** 해당 논문의 모델/사례에서만 확인, **[관측]** 관측 또는 설문 보고값, **[논쟁/제한]** 인과 또는 외삽의 제약, **[제안/계산]** TAKT 설계·유도·합성 시험 입력, **[미확인]** not found.
- 가정: EU 일반 화물운송 단독 운전자, 기본 규칙 적용, 예외는 기본 팔에서 비활성화. 시간 단위는 분으로 수식 표기하되 엔진은 30초 정수 틱(1분=2틱), Leipzig 24,780틱=206.5시간으로 가정한다. 이는 프로젝트 내부 00-PROJECT-BRIEF.md(2026-11-28, L6–16)의 잠정 자료 및 선행 보고서에서 가져온 값이다. 내부 브리프 자체의 공개 URL은 not found. 실제 차량·기사·트레일러의 객체 분리와 교대 기능이 이미 구현되었다고 가정하지 않는다. EU 규칙 기준: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; 근로시간 기준: https://eur-lex.europa.eu/eli/dir/2002/0015/oj .

## 0. 결론 — HOS를 손실률이 아니라 서로 결합된 자원의 가용성으로 본다

**권고: 기존 운전자별 HOS 검증기를 유지하고, 그 위에 차량·기사·트레일러·화물의 별도 일정과 정차 이벤트 사이의 동기화 제약을 추가한다.** 그리고 HOS 자체의 제한, 휴게의 위치·시각 선택, 기사 교대, 도크 대기와의 적격 중첩을 각각 독립 실험 요인으로 둔다. 모델의 새로운 단위는 개별 트럭 경로가 아니라 동일한 물류 과업을 수행하는 자원들의 결합 일정이다. 이 결론은 아래의 서로 다른 분야에서 도출한 설계 제안이다.

| 이웃 분야 | 2021–2026년 확인한 핵심 증거 | TAKT로 옮길 것 | 옮기지 않을 것 |
|---|---|---|---|
| 대중교통의 차량·승무원 일정 | Perumal 등(2021), 통합 일정의 순차 해 대비 개선 1.17–4.37%; Wang 등(2026), 전기버스-기사 고정 대비 자유 조합 비용 4.42% 절감 | 차량과 인력의 일정 분리, 동시 선택, 인계 및 공차 이동 비용 | 개선율을 EU 화물 HOS 용량 감산율로 치환 | 
| 철도/항공 장애 복구 | Yin 등(2022)의 예비 철도차량·시간표 재계획, Wang 등(2025)의 항공편·항공기·승무원 통합 복구 | 실제 도착·고장·휴게소 사건마다 잔여 계획 변경, 예비 기사/차량의 가치 | 항공기 피로 제한, 고정 여객 시간표, 취소 정책의 직접 이식 |
| 릴레이/환적 수송 | Sartori 등(2022), 상호 의존 경로; Ziaeifar·Üster(2023), 직송+복수 릴레이; Wen 등(2026), 일본 사례 | 중간 정차에서 교대, 연결, 환적의 동시 실행 가능성 | 장거리 릴레이의 경제 효과를 지역 밀크런의 실측으로 취급 |
| 전동화 | Brockmann·Guajardo(2025), 충전-휴게 동기화; Sistig 등(2025), 차량 수와 유급 기사시간이 다르게 반응 | 두 자원의 비가동이 겹칠 때 순증 지연만 계산, 적격성 명시 | 충전시간 전부를 자동 휴게로 인정 |
| 동적 배차·ML | Baty 등(2024), 조합 최적화 포함 학습; Lan 등(2024), 시나리오 기반 동적 배차 | 후보 생성/우선순위와 최종 합법성 증명의 분리 | 학습 모델의 점수를 법적 허가로 간주 |
| 근무표·피로·경제학 | Klyve 등(2023), 개인별 피로 모형; Scott 등(2021), 전자 기록 강화의 의도치 않은 효과; ATRI(2024), 도크 체류 | 장기 기사 상태, 제약 준수와 안전/생산성의 분리, 대기의 원인별 계측 | 간호사/항공 피로계수 또는 미국 장거리 운송 대기율의 직접 적용 |

위 표 행별 출처: https://doi.org/10.1016/j.cor.2021.105268 ; https://doi.org/10.1016/j.trb.2026.103430 ; https://doi.org/10.1287/ijoc.2022.1233 ; https://doi.org/10.1016/j.tranpol.2024.11.011 ; https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1007/s10479-023-05399-y ; https://doi.org/10.1016/j.tranpol.2026.104033 ; https://doi.org/10.1016/j.samod.2025.100047 ; https://doi.org/10.1038/s44333-025-00030-y ; https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1287/trsc.2023.0111 ; https://doi.org/10.1007/s10729-022-09613-4 ; https://doi.org/10.1002/joom.1110 ; https://truckingresearch.org/2024/09/costs-and-consequences-of-truck-driver-detention-a-comprehensive-analysis/ .

[미확인] **EU 자동차 부품 지역 수송에서 HOS만 ON/OFF한 실측 차량 용량 감소율은 not found.** 2021–2026년의 인접 분야 수치도 이 값의 추정치가 아니다. 이 보고서의 성과는 그 값을 직접 추정할 방법, 전이 가능한 제약 구조, 보류 사례 및 반증 조건이다. 기존 보고서에서 조사한 오래된 VRP 수치와 법정 시간 비율을 반복해서 새로운 증거처럼 제시하지 않는다.

## 1. (a) 결정 시점에서 무엇을 관측하고 무엇을 결정하는가

### 1.1 사람과 장비의 독립적인 시계

[제안] 시각 t에서 결정 상태를 다음과 같이 표현한다. 각 객체의 상태는 ID로 귀속시킨다.

$$
X_t=(S^D_t,S^K_t,S^H_t,S^F_t,S^N_t,S^P_t)
$$

| 상태 | 의미 | 단위와 관측 시점 |
|---|---|---|
| $S^D_t$ | 기사별 위치, HOS 잔여량, 실제 활동 기록, 근무표, 다음 가능한 휴식 종료, 교대 가능 시각 | 분/틱, ID. 실제 과거 활동과 확인된 예약만 입력 |
| $S^K_t$ | 트랙터별 위치, 가용 시각, 정비·고장, 연결된 트레일러 | 분/틱, ID |
| $S^H_t$ | 트레일러별 위치, 연결 여부, 화물·공간·축하중 검증 상태 | kg, m³, ID 및 적재 검증 결과 |
| $S^F_t$ | 화물별 수거 가능 시각, 납품 마감, 운송 중인 객체, 인계/하역 이력 | 개/팔레트/kg, 분/틱, ID |
| $S^N_t$ | 정차지·도크·릴레이 장소·휴게시설의 예약/점유/접근 가능 정보 | 슬롯 수, 분/틱 |
| $S^P_t$ | 공개된 주문 및 공장 수요·재고, 확정 생산계획, 통행 예상시간 | 수량, 분/틱, 예측 분포 |

결정 $a_t$는 다음 운행구간의 기사와 트랙터, 트레일러, 화물 조합, 출발 시각, 휴게·휴식 위치, 교대/인계, 기다림 또는 다른 경로 선택이다. $a_t$는 현재까지 공개된 정보 $\mathcal I_t$만으로 생성한다. 미래 도크 대기와 교통 실현값은 예측과 구분하며, 의사결정 시점 뒤 실제로 드러난 데이터는 그 시점 이전 계획에 역주입하지 않는다. 이 제안의 직접적 구조 근거는 차량·승무원 분리 연구 https://doi.org/10.1016/j.trb.2026.103430 , 경로 동기화 https://doi.org/10.1016/j.ejor.2021.06.019 , 동적 요청 공개와 배차 https://doi.org/10.1287/trsc.2023.0111 이다. 기사 활동의 법정 분류는 https://eur-lex.europa.eu/eli/reg/2014/165/oj/eng ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj 를 참조한다.

### 1.2 어떤 문제를 서로 구분해야 하는가

[제안] 계획 시점에는 세 질문을 분리한다.

1. **물리적 가능성:** 지금 이 트레일러에 지금의 순서로 화물을 담아 다음 구간을 갈 수 있는가?
2. **인적·시간 가능성:** 실제 기사 기록과 예정 도크 근로, 적격 휴게, 시간창을 만족하는 잔여 일정이 있는가?
3. **정책적 바람직함:** 여러 합법 일정 중 어떤 것이 공장 결품·지각·인건비·장비비를 덜 발생시키는가?

두 번째 질문은 개별 경로가 모두 합법이어도 전체 인계 일정이 없으면 실패한다. 반대로 기사가 휴식 중이어도 다른 적법한 기사와 실물 자원 인계가 가능하면 트랙터가 반드시 쉬는 것은 아니다. 이는 Sartori 등과 Wang 등의 연구 구조에서 도출한 제안이며 자동 교대가 실제 지역판에서 가능하다는 관측값은 아니다. https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.trb.2026.103430 .

## 2. (b) 이웃 분야의 표준 방법과 최신 확장

### 2.1 대중교통: 통합 차량·승무원 일정(E-VCSP)의 이식

[확립/연구] Shyam S. G. Perumal, Twan Dollevoet, Dennis Huisman, Richard M. Lusby, Jesper Larsen, Morten Riis (2021), *Computers & Operations Research* 132, 105268, 「Solution approaches for integrated vehicle and crew scheduling with electric buses」. 순차적인 차량 일정→기사 일정과 달리 전기버스 운행·충전과 기사 일정을 함께 최적화하며 column generation 및 ALNS 계열 접근을 사용했다. 출판사 공개 초록에 보고된 순차 접근 대비 개선 범위는 1.17–4.37%이다. 원문의 개별 인스턴스별 분모 및 재현 파일은 이번 조사에서 직접 재실행하지 않았다. https://doi.org/10.1016/j.cor.2021.105268 ; https://www.sciencedirect.com/science/article/pii/S0305054821000605 .

[연구·조건부] Yaoyao Wang, Jian Gang Jin, Omar J. Ibarra-Rojas, Min Xu, Zhichao Cao (2026), *Transportation Research Part B: Methodological* 206, 103430. 전기버스와 기사가 계속 결합하는 방식과 필요에 따라 재조합하는 방식의 MINLP를 구축하고 branch-and-price를 설계했다. 사례 결과 자유 조합은 고정 결합보다 비용 4.42%를 줄였으며, 네트워크 통합 최적화의 민감도 분석에서 운영비 절감 2.83–11.94%를 보고한다. 이는 충전·공차·근로 규칙이 결합된 버스 사례의 비용 수치이지 운전자 휴게만의 차량 용량 수치가 아니다. https://doi.org/10.1016/j.trb.2026.103430 ; https://research.polyu.edu.hk/en/publications/a-branch-and-price-algorithm-for-integrated-optimization-on-vehic/ .

[제안/수식] 버스 분야의 trip covering/crew duty 구조를 다음처럼 단순화해 옮긴다. 원 논문의 식 번호를 인용하는 것이 아니라 유사 문제의 구현을 위한 자체 수식이다. 운송 과업을 실행 가능한 원자 구간 집합 $J$로 만들고, 자원 종류 $r\in\{D,K,H\}$는 기사(D), 트랙터(K), 트레일러(H)이다. 각 종류의 가능한 일정 집합을 $\mathcal P_r$라 한다. 일정 p가 구간 j를 덮으면 $a^r_{jp}=1$, 아니면 0이다. 선택 $x^r_p\in\{0,1\}$, 과업 실행 $y_j\in\{0,1\}$이다.

$$
\min \sum_{r}\sum_{p\in\mathcal P_r} c^r_p x^r_p+
\sum_{j\in J} P_j(1-y_j)+C_{\mathrm{handoff}}
$$

$$
\sum_{p\in\mathcal P_r}a^r_{jp}x^r_p=y_j
\quad \forall j,\ r\in\{D,K,H\}
$$

$$
\sum_{p\in\mathcal P_r(i)}x^r_p\le1
\quad\forall r,\ i\in I_r
$$

$c_p^r$는 해당 일정의 비용(통화), $P_j$는 누락 비용(통화), $C_{\mathrm{handoff}}$는 실제 인계·재배치 등 비용, $I_r$는 개별 자원 ID 집합이다. 의무 과업은 $y_j=1$로 고정한다. 공차 트랙터만 이동하는 등 자원 종류의 요구가 다른 구간은 해당 자원에만 covering 등식 적용. 기사 후보 일정 집합은 기존 Q119 오라클이 검증한 것만 포함한다. 단, covering만으로는 동일 화물의 선후 관계, 서로 다른 자원 조합의 호환성과 같은 사건의 시간·장소가 일치함을 보장하지 않는다. 아래 §2.2의 연결 제약을 더한다.

최소화 문제의 LP 완화에서 과업 커버 등식의 쌍대값을 $\pi^r_j$, 개별 자원 한도의 쌍대값을 $\lambda^r_i$라 하면 다른 연결 제약이 없는 단순 모델의 열 p의 reduced cost는

$$
\bar c^r_p=c^r_p-\sum_{j}a^r_{jp}\pi^r_j-\lambda^r_i
$$

이다. 실제 제약을 추가하면 그 쌍대 항도 추가한다. $\pi$와 $\lambda$는 해당 LP 완화의 통화 단위 한계가치이며, 정수해에서 트랙터를 한 대 늘렸을 때 실현 비용 절감과 같다는 보장은 없다. 기존 dispatch score와 달리 임시 순위로만 사용할 수 있다. 정확한 계측 없이 이 값을 프로젝트 공통 레버 상수로 설정하지 않는다. 방법 출처: https://doi.org/10.1016/j.cor.2021.105268 ; https://doi.org/10.1016/j.trb.2026.103430 .

[전이 판정] 처음에는 전 구간 열 생성을 구현하기보다 현재 정차에서 짧은 후보 집합을 생성하고 소형 MILP/CP 혹은 완전탐색으로 기사·트랙터·트레일러를 동시 선택하는 편이 검증 가능하다. 이후 복잡한 네트워크에서만 열 생성/ALNS를 비교한다. 대중교통의 고정 노선과 자동차 조립 라인의 재고 수요는 다르므로 시간표를 수송 주문과 동일시하지 않는다.

### 2.2 릴레이, 크로스도크, 차량 간 인계: 단일 경로 검증의 한계

[연구] Carlo S. Sartori, Pieter Smet, Greet Vanden Berghe (2022), *European Journal of Operational Research* 298(1), 76–88, 「Scheduling truck drivers with interdependent routes under European Union regulations」. 고정된 복수 경로의 환적·교차 제약에 대해 MILP 및 경로 사이의 라벨 전달을 제안한다. 출판사에 공개된 서론은 **기사별 1일, 연속 운전 4.5시간, 일일 운전 9시간, 연속 근로 6시간, 두 카운터를 동시에 종료하는 45분 휴게**를 사용하고 분할 휴게와 일간 휴식은 다루지 않는다고 명시한다. 이는 매우 중요한 전이 제한이다. §6에 공개된 생성 인스턴스 범위는 원문 기호 n=4–300, m=1–22, $|A_P|$=0–34이다. 해당 기호의 세부 정의/분포 및 원본 파일을 검증하지 못했으므로 이를 우리 판의 화물 수·차량 수라고 단정하지 않는다. https://doi.org/10.1016/j.ejor.2021.06.019 ; https://www.sciencedirect.com/science/article/pii/S0377221721005348 .

[연구] 같은 저자들 (2022), *EURO Journal on Transportation and Logistics* 11, 100092, 「Truck driver scheduling with interdependent routes and working time constraints」. 단일 일자의 복수 경로 상호의존성 다섯 유형을 다루는 두 단계 알고리즘, 전체 일정의 최종 완료시각 최소화를 보고한다. 공식 초록은 기존 방법 및 수리계획 접근에 대한 계산 비교를 보고하지만 정확한 속도배율/대형 사례의 최적성 갭은 이번 확인 범위에서 not found. https://doi.org/10.1016/j.ejtl.2022.100092 ; https://trid.trb.org/View/2024348 .

[연구] Amin Ziaeifar, Halit Üster (2023), *Annals of Operations Research* 328(2), 1585–1614. 릴레이 지점 투자비, 직접운송과 복수 릴레이 경로, 우회거리 제약이 포함된 네트워크 설계를 MILP 및 Benders 분해로 모델링한다. 릴레이에서 기사와/또는 트랙터가 교환될 수 있는 구조가 중요하다. 논문별 실제 HOS 감소율이나 상세 공개 인스턴스 사용조건은 not found. https://doi.org/10.1007/s10479-023-05399-y ; https://ideas.repec.org/a/spr/annopr/v328y2023i2d10.1007_s10479-023-05399-y.html .

[연구·조건부] Zeying Wen, Xin Dou, Xiaowen Fu, Tao Feng (2026), *Transport Policy* 180, 104033. 정부의 릴레이 지점 배치·용량과 운송사의 경로 선택을 이층 최적화로 연결했다. 일본 사례에서 22개 릴레이 지점을 선정한 최적화 결과 직접운송 대비 초과근로 53.21%, 숙박 체류 70.38%, 운영비 20.07%, 총 화물 수송시간 5.13%, 탄소배출 40.48% 감소를 보고한다. 원문 접근 기록: 대학 저장소에서 CC BY-NC-ND 공개 논문 표시, 데이터는 요청 시 제공한다고 출판사에 표시되어 있다. 수치는 모델 결과이며 실제 운송망에 설치 후 측정한 HOS 단독 처리효과가 아니다. https://doi.org/10.1016/j.tranpol.2026.104033 ; https://ira.lib.polyu.edu.hk/handle/10397/120865 ; https://www.sciencedirect.com/science/article/pii/S0967070X26000430 .

[제안/수식] 최소한의 시간-공간 네트워크를 만든다. 각 노드 v=(location,t)는 장소 ID와 정수 시각 t(분 또는 틱), arc a=(u,v)는 이동/대기/인계 중 하나이며 양의 지속시간을 갖는다. $x^r_{ia}\in\{0,1\}$는 자원 종류 r의 개별 ID i가 arc a에 있는지 표시한다. $b^r_{iv}$는 시작점에서 +1, 종료점에서 -1, 그 외 0이다.

$$
\sum_{a\in\delta^+(v)}x^r_{ia}-\sum_{a\in\delta^-(v)}x^r_{ia}=b^r_{iv}
$$

모든 운행 arc a에 대해 필요한 기사·트랙터·트레일러의 존재 및 동일 시간/장소를 묶는다. 단일 적재 트레일러 운행을 뜻하는 $z_{dkha}\in\{0,1\}$에 대해:

$$
\sum_{k,h}z_{dkha}=x^D_{da},\quad
\sum_{d,h}z_{dkha}=x^K_{ka},\quad
\sum_{d,k}z_{dkha}=x^H_{ha}
$$

등식은 동일하게 유형이 정해진 연결 운행 arc에 한정하며, 기사 승차 이동과 공차 트랙터 등은 별도 arc 유형을 둔다. $z$는 기종·연결·적재 검증이 실패하면 0으로 고정한다. 실제 차량이 위치를 바꾸는데 같은 기사·트랙터가 두 arc에 나타나는 일을 자원 유량과 시각 중복 검사로 금지한다.

화물 f의 수량 흐름 $g_{fha}$ (개/팔레트/kg 중 사전에 하나로 고정)는 해당 트레일러를 따라 보존되어야 한다. 단일 중량 검사 예:

$$
0\le\sum_f m_f g_{fha}\le M_h x^H_{ha}
$$

$m_f$는 단위 화물 kg, $M_h$는 트레일러 적재 가능 kg. 부피, 물리적인 배치·축하중·고정·정차 작업 순서 등은 별도 검사이며 위 식만으로 충분하지 않다. 환적은 같은 장소에서 트레일러 간 이동 arc를 갖고 각 화물 보존식에 연결한다. 연결된 상태의 트레일러를 교환하는 사건과 실물 화물을 내리고 다시 싣는 사건을 구별한다. 도크 i에서 선행 이벤트 p와 후행 q의 시작시각 $s_p,s_q$ (분), 작업시간 $h_p$ (분) 및 이동/인계 지연 $\delta_{pq}$ (분)에 대해:

$$
s_q\ge s_p+h_p+\delta_{pq}
$$

두 기사가 모두 있어야 하는 인계 H가 있으면

$$
s_H\ge\max(A_{D1},A_{D2},A_K,A_H)
,\qquad s_{\mathrm{out}}\ge s_H+h_H
$$

$A_{D1},A_{D2},A_K,A_H$는 해당 기사 2명, 트랙터, 트레일러의 실제 준비시각(분), $h_H$는 인계에 걸린 분이다. $A_H$는 인계 대상 트레일러 준비시각이다. 사전 스케줄에는 예측값을, 실적 검사에는 관측값을 사용한다. 도크/주차장 p의 동시 점유 가능 수 $B_p$ (슬롯)와 작업 j의 점유 지시자 $u_{jp}(t)$를 두면:

$$
\sum_j u_{jp}(t)\le B_p
$$

HOS가 합법인 두 경로가 각각 존재한다는 것과 이 동기화 제약을 함께 만족하는 경로 쌍이 존재한다는 것은 논리적으로 다르다. 경로 사이의 정보를 전파하는 최근 연구의 직접 적용점이다. 방법 근거: https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 ; https://doi.org/10.1007/s10479-023-05399-y . 위 수식은 논문을 그대로 옮긴 것이 아니라 자원 분리/연결을 위한 제안이다.

[전이 불가] 장거리 릴레이의 효과가 지역 밀크런에 그대로 발생한다는 근거는 not found. 인계작업, 짧은 구간에서의 추가 우회, 도크 슬롯, 비어 있는 예비 기사 비용, 적재·고정 검사, 기사 귀환 근로를 포함해야 한다. 특히 교대 이후에도 이전 기사 상태는 유지되며 단순 트랙터 교체로 HOS가 리셋되지 않는다. 법적 기준 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

### 2.3 충전과 휴게의 동기화: 유휴시간은 가산하지 않고 교집합으로 처리한다

[연구] Fabian Brockmann, Mario Guajardo (2025), *Sustainability Analytics and Modeling* 5, 100047, 「Break-and-charge: Leveraging EU regulations to enhance electric truck competitiveness」. 독일 북서부의 충전 인프라와 실제 트럭 사양을 이용해 충전과 기사 의무휴게를 동시에 계획한다. 평균적인 조건에서 전기 트럭의 경로 소요시간이 내연기관과 유사하다고 보고하며, 배터리 가용용량·충전속도가 나빠질 때 동기화의 중요성을 지적한다. 평균 조건의 구체적 km, kWh, 시간 차이 및 원자료 라이선스는 이번에 초록과 대학 출판목록만 확인되어 not found. https://doi.org/10.1016/j.samod.2025.100047 ; https://www.nhh.no/en/research-centres/shipping-and-logistics/research/publications/ .

[연구·조건부] Hubert Maximilian Sistig, Philipp Sinhuber, Matthias Rogge, Dirk Uwe Sauer (2025), *npj Sustainable Mobility and Transport* 2, 15. 독일 20개 교통망, 7개 전기버스 개념과 디젤 기준, 차고지만 휴게가 가능한 경우/터미널 휴게도 가능한 경우를 비교한 320개 일정 사례를 분석했다. 연구에서 차량은 평균 13% 더 필요한 반면 기사 유급시간은 2%, duty 수는 6% 증가했다. 총소유비용(TCO)은 평균 12% 증가했다. 이 사례는 휴게/충전 등 제약의 효과가 자원마다 다르다는 증거이며 HOS 단독 효과는 아니다. 논문 Methods, Results, Data availability 열람. https://doi.org/10.1038/s44333-025-00030-y ; https://www.nature.com/articles/s44333-025-00030-y .

[제안/수식] 동일 정차지의 실제 구간에서 차량 비가동 시간집합 $V$와 기사 적격 휴게 시간집합 $B$를 정의한다. $\mu(\cdot)$는 집합에 포함된 시간 길이(분/틱), $V$는 기준 정책에서도 존재했을 정차/충전/차량정비의 시간집합, $B$는 법적으로 인정되는 기사 휴게/휴식 시간집합이다. 동일 트랙터와 기사 조합을 유지하고 다른 변화가 없을 때:

$$
T_{\mathrm{joint}}=\mu(V\cup B)=\mu(V)+\mu(B)-\mu(V\cap B)
$$

$$
\Delta T_{\mathrm{local}}=\mu(B\setminus V)
=\mu(B)-\mu(V\cap B)
$$

이 식은 해당 정차의 시간 중첩 계산이며 전체 경로 또는 fleet capacity의 손실 추정식은 아니다. 교대가 가능한 경우 기사 B 중에도 트랙터가 다른 운행을 할 수 있으므로 이 단순 결합식만으로 트랙터 가동률을 계산하지 않고 실제 이벤트 로그로 측정한다. 동기화 연구 근거 https://doi.org/10.1016/j.samod.2025.100047 ; https://doi.org/10.1038/s44333-025-00030-y .

| 동일한 45분 휴게가 필요한 합성 정차 | 별도 차량 정차 V | 적격 중첩 | 정차 전체 | HOS 순증 |
|---|---:|---:|---:|---:|
| 원래 정차 없음 | 0분 | 0분 | 45분 | 45분 |
| 40분 정차 중 기사가 자유롭게 쓸 수 있고 5분 연장해 연속 휴게 완성 | 40분 | 40분 | 45분 | 5분 |
| 40분 하역을 기사가 직접 수행 | 40분 | 0분 | 85분 | 45분 |
| 60분 정차 중 45분 연속 적격 휴게 | 60분 | 45분 | 60분 | 0분 |

[제안/계산] 표는 대기시간 40/60분을 가정한 산술 예이며 관측값이 아니다. 적격 휴게는 업무에서 완전히 해제되었는지와 실제 중단 여부로 판단한다. 충전 연결·이동·하역 감시 등 기사의 업무와 휴게를 겹쳐 계산하지 않는다. 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4,7 ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj Art.3 .

전이할 핵심은 기사 휴게를 줄이거나 우회하는 것이 아니라, 이미 다른 자원 때문에 기다려야 하는 시간에 적법한 휴게를 계획해 추가 점유를 줄이는 것이다.

### 2.4 항공·철도: 장애 사건 후 복구하고 예비 인력의 값을 비교한다

[공식] EASA, *Easy Access Rules for Air Operations*, Revision 24 (2026-03), ORO.FTL.110 및 관련 AMC는 운항사에게 전후 업무를 포함한 허용 duty 계획, 충분한 회복 휴식, 업무량 배분 및 실제 운항 성과에 근거한 일정 조정 책임을 부여한다. 항공의 비행/근무 상한을 화물차에 옮기는 것이 아니라 **운영 중 편차를 계측하고 근무표를 재평가**하는 관리 구조를 참조한다. https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-11941 .

[연구] Jiateng Yin, Lixing Yang, Andrea D'Ariano, Tao Tang, Ziyou Gao (2022), *INFORMS Journal on Computing* 34(6), 3234–3258. 시간에 따라 변하는 불확실 여객 수요와 장애를 고려한 예비 철도차량 배분·시간표 재조정 연구이며 2단계 확률 최적화 및 Benders 분해를 사용한다. HOS 논문은 아니며 차량·예비자원의 복구가 시간표와 결합한다는 점만 이전한다. https://doi.org/10.1287/ijoc.2022.1233 .

[연구] Qi Wang, Jianing Mao, Xin Wen, Stein W. Wallace, Muhammet Deveci (2025), *Transport Policy* 160, 245–258. 항공편·항공기·승무원 복구를 MDP로 표현하고 attention 기반 강화학습 정책을 연구했다. 복구 행동에 지연·취소·경로 변경·승무원 위치 이동 등이 포함된다. 공장 물류에서 필요한 것은 교대, 잔여 구간 재순서화, 적법 대기, 예비차 투입, 납기 미충족을 명시한 복구이지 여객 항공편 취소 행동 자체가 아니다. 계산 비교의 상세 수치 및 공개 학습 코드/인스턴스 라이선스는 not found. https://doi.org/10.1016/j.tranpol.2024.11.011 ; https://research.polyu.edu.hk/en/publications/flight-aircraft-and-crew-integrated-recovery-policies-for-airline/ .

[제안/수식] 실시간 재계획은 지금까지의 확정 prefix를 고정하고 잔여 suffix만 최적화한다.

$$
\min_{a\in\mathcal F_t}
  \mathbf E_{\omega\mid\mathcal I_t}
   [C_{\mathrm{factory}}(a,\omega)+C_{\mathrm{transport}}(a,\omega)]
  +\kappa N_{\mathrm{change}}(a,a^{old})
$$

$\mathcal F_t$는 실제 법적/물리적 상태와 관측 정보에 대해 실행 가능하다고 확인된 후보 집합, $\omega$는 미래 수요/도크/교통 시나리오, 두 C는 통화 단위의 공장 및 운송 장부, $N_{\mathrm{change}}$는 변경된 확정 전 배차 항목의 수(건), $\kappa$는 변경 1건당 비용(통화/건)이다. 이미 출발한 구간이나 적재된 실물 화물의 이력을 소급 변경하지 않는다. $\kappa$의 실제 지역 운송 보정값은 not found; 처음에는 변경 건수를 별도 지표로 보고하고 프로젝트 판정 계약이 허용할 경우만 가중치 도입.

이전 계획의 유지가 위법해지면 변경 페널티가 아무리 높아도 그 계획은 $\mathcal F_t$에서 제외한다. 종료 후 안전하게 쉴 곳이 없는 상태로 다음 정차까지 밀어 넣는 것 역시 금지한다. 근거: https://doi.org/10.1016/j.tranpol.2024.11.011 ; https://doi.org/10.1287/ijoc.2022.1233 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

### 2.5 제어/ML: 모델예측형 안전 필터와 후보 학습을 분리한다

[연구] Kim P. Wabersich, Melanie N. Zeilinger (2021), *Automatica* 129, 109597, 「A predictive safety filter for learning-based control of constrained nonlinear dynamical systems」. 학습 제어기가 제안한 입력을 그대로 적용하지 않고, 미래 제약 충족을 예측하여 허용 또는 대체 입력을 결정하는 방법이다. 논문은 연속 상태/입력 비선형 시스템의 안전 조건을 연구하므로 그 수학적 보장을 불연속 물류 배차에 자동 이전할 수 없다. https://doi.org/10.1016/j.automatica.2021.109597 . 관련 연구 Wabersich·Zeilinger (2021 preprint) https://arxiv.org/abs/2105.10241 은 안전 보장의 모델 가정 의존성을 보여준다.

[연구] Léo Baty, Kai Jungel, Patrick S. Klein, Axel Parmentier, Maximilian Schiffer (2024), *Transportation Science* 58(4), 708–725. 조합최적화 계층을 포함한 구조화 학습을 동적 VRPTW에 적용하고 EURO Meets NeurIPS 2022의 동적 문제에서 1위를 기록했다. 공개 대회는 당일 공개되는 배송 요청과 시각별 dispatch를 다룬다. https://doi.org/10.1287/trsc.2023.0107 ; https://euro-neurips-vrp-2022.challenges.ortec.com/ ; https://github.com/tumBAIS/euro-meets-neurips-2022 .

[연구] Leon Lan, Jasper M. H. van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai (2024), *Transportation Science* 58(4), 726–740. 여러 미래 요청 시나리오에서 지금 발차할 주문과 나중에 묶을 주문을 반복 선택하는 방법으로 대회 우승 ML과 비슷한 수준의 결과를 보고한다. 이는 우수한 동적 배차에 반드시 강화학습이 필요하지 않음을 보여주는 해당 벤치마크의 연구 결과이지 모든 물류 환경의 우열을 증명한 것은 아니다. https://doi.org/10.1287/trsc.2023.0111 .

[제안/수식] TAKT의 3층 구조:

- 후보 생성기: 현재 공장 재고, 부품 보완관계, HOS 여유, 도크/릴레이 후보로 계획을 생성하고 가치/시간 또는 추정 공장 비용 감소량으로 순위를 매긴다.
- 안전 필터: 기존 운전자 오라클 + 적재 오라클 + 동기화 검사를 통해 계획 및 합법적인 다음 안전상태로의 도달을 검증한다.
- 실행 감사기: 실제 발생한 활동만 재생하며 예측/계획과 실제를 구분한다.

$$
a^{*}_t=\arg\min_{a\in\mathcal A_t}d(a,a^{ML}_t)
\quad \text{s.t.}\quad
\exists (a_{t+1},\ldots,a_{t+L-1})\ \text{with}\ 
X_{j+1}=F(X_j,a_j,\omega_j),\
X_j\in\mathcal X_{\rm legal},\
X_{t+L}\in\mathcal X_{\rm recover}
$$

$a_t^{ML}$은 학습기 또는 휴리스틱이 제안한 행동, d는 행동 변경 크기(예: 변경 건수), L은 미래 검증의 단계 수(사건 개수), F는 전이, $\mathcal X_{\rm legal}$은 자원·HOS 법적 제약이 충족된 상태 집합, $\mathcal X_{\rm recover}$는 알려진 조건에서 다음 합법적 휴식·교대 등의 지속 가능성을 입증한 상태 집합이다. 불확실한 미래를 단일 예측으로만 검사하면 강건한 합법성 보장이 아니다. 보수적 방식은 정의된 시나리오마다 실제 공개 시점의 정보만 이용하는 후속 대응이 존재하도록 검증한다. 미확인 휴게시설을 사용 가능한 것으로 가정해서 TRUE를 반환하지 않는다. 제한시간 내 증거 없음은 UNKNOWN이며 출발 승인으로 처리하지 않는다.

시나리오 평가 예:

$$
\widehat V(a)=\frac{1}{M}\sum_{m=1}^M
[C(\mathrm{hold},\omega_m)-C(a,\omega_m)]
$$

M은 후보당 미래 샘플 수(개), C는 동일 기간의 평가 비용(통화), $\omega_m$은 의사결정 당시의 조건부 예측 시나리오다. 최종 발차는 legal 상태에서만 허용한다. 계산시간 한도가 있으면 작은 M/짧은 기간의 대리 예측으로 후보를 선별하고 전체 실행 비용 비교는 오프라인 짝 실험으로 분리한다. 원 연구의 정책 코드가 TAKT의 HOS·적재·다단계 조립 비용을 해결한다는 증거는 not found. 방법 출처: https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1287/trsc.2023.0111 .

### 2.6 장기 근무표/피로: 법적 시간과 실제 사람의 회복은 서로 다른 지표다

[연구] Kjartan Kastet Klyve, Ilankaikone Senthooran, Mark Wallace (2023; 온라인 2022), *Health Care Management Science* 26, 21–45. 간호사 근무표에 검증된 수면 모형의 근사를 lookup table로 통합하고 MIP, CP, LNS를 결합했다. 인원 소폭 증가와 개인별 생리 특성에 따른 피로 개선 가능성을 분석했다. https://doi.org/10.1007/s10729-022-09613-4 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10011308/ .

[관측/제한] Lauren A. Booker, Jane Mills, Melanie Bish, Jo Spong, Melissa Deacon-Crouch, Timothy C. Skinner (2024), *BMC Nursing* 23, 295. 실제 교대 근무표 작성 과정과 피로 위험을 조사했다. 의료기관의 피로/인력 대체 조건은 화물 운전과 다르다. https://doi.org/10.1186/s12912-024-01949-2 .

[제안] 장기 상태를 판 시작 전 warm history와 판 종료 후 carry-over로 다루는 구조는 전이할 수 있다. INRC-II 근무표 대회(2014–2015, 최근 연구는 아니지만 선행 구조 참고)의 주별 인스턴스와 초기 history 파일 개념은 주 경계에서 누적 상태를 보존하는 좋은 시험 패턴이다. 원 대회 페이지 http://mobiz.vives.be/inrc2/ ; 공개 구현 https://github.com/jiaodaxiaozi/DynamicNurseScheduler . 그러나 간호사의 수면/피로 모델 계수를 도로 기사에게 이전하지 않는다.

별도의 생리적 위험 점수 $F_d(t)$를 도입하려면 독립 데이터로 검증한 함수가 있어야 한다. 법정 가능성을 $L_d(t)\in\{0,1\}$라 할 때 $L_d(t)=1$이 곧 $F_d(t)=0$이라는 등식은 설정하지 않는다. 본 보고서에서는 기사 피로 위험 모델의 독일/체코 자동차 지역운송용 보정 계수, 실제 수면 기록, 위험 임계치 모두 not found. 생리 모형을 의무 HOS 검증의 대체물로 채택하지 않는다. 연구 근거 https://doi.org/10.1007/s10729-022-09613-4 ; 관리 원칙 https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-11941 .

## 3. (c) 최근 정량 근거, 분모 및 전이 제한

### 3.1 측정치와 모델 결과의 구별

| 출처(저자/연도/학술지 또는 기관) | 수치와 원 비교 대상 | 근거 종류 및 외삽 제한 |
|---|---|---|
| Perumal 등(2021), Computers & Operations Research 132,105268 | 통합 차량-기사 일정이 순차 방식 대비 1.17–4.37% 개선 | 모델 해의 운영비 개선 비교. 휴게만 제거한 차량 수가 아님. https://doi.org/10.1016/j.cor.2021.105268 |
| Sartori·Smet·Vanden Berghe(2022), EJOR 298(1),76–88 | 생성 인스턴스 원문 기호 n 4–300, m 1–22, 상호의존 arc 수 표기 $|A_P|$ 0–34 | 단일일자·분할휴게/일간휴식 제외. 연산속도 수치 및 기호 정의 전체 not found. https://www.sciencedirect.com/science/article/pii/S0377221721005348 |
| Baty 등(2024), Transportation Science 58(4),708–725 | EURO/NeurIPS 동적 점수 348831.56, 차순위 359270.1; 동일 대회의 비용 점수 차이 산술 약 2.91% | 숨겨진 대회 테스트의 합산 점수, HOS 제거 비교가 아님. 실제 공장 비용 단위 아님. https://euro-neurips-vrp-2022.challenges.ortec.com/ ; https://doi.org/10.1287/trsc.2023.0107 |
| Leslie·Murray(2024), ATRI 보고서 | 2023년 미국 조사 정차의 39.3%가 2시간 초과 detention; 업종별 연간 117–209시간/기사, 직접비 36억 달러, 생산성 손실 115억 달러 추정 | 산업 보고/추정값. 대기 정의·업종 표본 의존. EU 휴게·휴식 효과가 아님. https://trid.trb.org/View/2427471 ; https://truckingresearch.org/2024/09/costs-and-consequences-of-truck-driver-detention-a-comprehensive-analysis/ |
| Cheng·Han·Tomasi(2025), International Journal of Physical Distribution & Logistics Management 55(2),154–175 | 미국 신선 농산물 공급자 3개월 16,227개 운송 기록 | 대기시간 회귀에서 사유 차량/용차 차이는 고객시설 처리속도·24시간 운영 여부에 따라 달랐다. 회귀 계수 원표 not found. https://doi.org/10.1108/IJPDLM-05-2024-0188 |
| Sistig 등(2025), npj Sustainable Mobility and Transport 2,15 | 독일 20개 버스망, 7개 전기버스 개념; 디젤 대비 차량 +13%, 유급 기사시간 +2%, duty 수 +6%, 총소유비용 +12% 평균 | 320개 계획 사례. 에너지 제약 포함. 차량·기사의 비용/시간 효과를 구분해야 함. https://doi.org/10.1038/s44333-025-00030-y |
| European Commission DG MOVE (2025), 주차시설 연구 | EU 인증된 안전·보안 주차시설 수요를 충족하는 기준의 추정 부족 390,057면, 2040년 전망 483,000면 | 전체 EU 공급/수요 추정이며 실제 개별 휴게소 만차 확률 또는 법정 휴게 불가능률이 아님. https://transport.ec.europa.eu/news-events/news/more-safe-and-secure-parking-professional-drivers-needed-eu-study-reveals-2025-04-11_en ; https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52025DC0703 |
| Wang·Jin·Ibarra-Rojas·Xu·Cao(2026), Transportation Research B 206,103430 | 버스-기사 자유 조합 대비 고정 결합 비용 4.42% 차이(자유 조합이 절감); 네트워크 통합 운영비 절감 2.83–11.94% | 연구 내 수치; 에너지·충전·공차 포함. 휴게 감소율 아님. https://doi.org/10.1016/j.trb.2026.103430 |
| Wen·Dou·Fu·Feng(2026), Transport Policy 180,104033 | 일본 최적화 사례 직송 대비 기사 초과근로 −53.21%, 숙박 −70.38%, 운영비 −20.07%, 화물 수송시간 −5.13% | 장거리 릴레이 설계의 모델 결과. 지역 HOS, 실제 인계비의 독립 효과 아님. https://doi.org/10.1016/j.tranpol.2026.104033 |

위 수치는 모두 원 논문/공식 발표의 비교 결과 또는 명시된 산술이며, 서로 다른 분모를 가진다. 예를 들어 차량 수 13% 증가가 동일 과업을 공급하는 차량 수의 변화이고 평균값이라고 할 때 역수 환산은 $1-1/1.13\approx 11.50\%$의 대당 산출능력 차이를 뜻하는 단순 예시다. 하지만 인스턴스별 역수의 평균은 평균 증가율의 역수와 일치할 필요가 없고, 전기버스 자료의 원래 실험은 HOS만 바꾸지 않았다. 따라서 11.50%를 TAKT에 넣지 않는다. 원 비교 출처 https://doi.org/10.1038/s44333-025-00030-y .

[최근 연구 검토] André Felipe Zanella, Rafael Henrique Palma Lima, Mauro Henrique Mulati, Edwin Vladimir Cardoza Galdamez, Gislaine Camila Lapasini Leal (2025), *Transportation Research Part A: Policy and Practice* 201, 104665. 2000–2024년 HOS 관련 논문 41편과 서로 다른 국가의 규제 5종을 검토한다. 저자들은 고정 시간표 기반 버스기사 일정 연구를 범위 밖으로 뒀다고 명시한다. 따라서 본 보고서는 해당 리뷰가 포함하지 않는 버스 등 인접 분야를 보완하고 2026년 사례를 추가하는 것이다. 리뷰 수치가 2026년까지의 총 문헌 수라는 뜻은 아니다. https://doi.org/10.1016/j.tra.2025.104665 ; https://www.sciencedirect.com/science/article/pii/S0965856425002939 .

### 3.2 경제학·통계학: 관측된 대기와 규제의 인과 효과를 혼동하지 않는다

[관측] Alex Leslie, Dan Murray (2024), American Transportation Research Institute, *Costs and Consequences of Truck Driver Detention: A Comprehensive Analysis*. 정차 2시간 초과를 detention으로 집계한 미국 업계 자료다. 운전자마다, 운송 부문마다 대기 노출이 다르며 생산성 비용을 추산했다. 원자료의 행별 공개 다운로드 및 EU 공장 데이터와의 매칭은 not found. https://trid.trb.org/View/2427471 ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ .

[관측] Feng Cheng, Chaodong Han, Stella Tomasi (2025), *International Journal of Physical Distribution & Logistics Management* 55(2), 154–175. 시설의 운영시간·처리속도에 따라 private fleet과 for-hire carrier의 detention 차이가 달라진다는 관측 회귀 결과다. 이는 운영 맥락에 따른 이질성을 분석해야 한다는 근거이며 특정 도크의 HOS 인과 효과로 해석하지 않는다. https://doi.org/10.1108/IJPDLM-05-2024-0188 .

[논쟁/제한] Alex Scott, Andrew Balthrop, Jason W. Miller (온라인 2020, 2021 권호), *Journal of Operations Management* 67(2), 152–181. 미국 전자운행기록장치(ELD) 의무화의 전후 차분의 차분으로 단속 기록·충돌 건수를 분석했다. 기록되는 근무시간 위반은 줄었지만 영향을 크게 받는 소규모 운송사의 다른 위험 운행 증가 및 상대적 사고 감소 부재 가능성을 보고한다. 이는 HOS 규칙 자체의 안전성 또는 생산성 인과효과와 ELD 준수 강화 효과를 구분해야 한다는 근거다. 실제 TAKT 기사 행동/사고 빈도 계수로 옮기지 않는다. https://doi.org/10.1002/joom.1110 .

차분의 차분의 단순 정의(연구 설계 설명용):

$$
\widehat\tau_{\rm DID}
=(\bar Y_{T,post}-\bar Y_{T,pre})
-(\bar Y_{C,post}-\bar Y_{C,pre})
$$

Y는 위반 건수/운행건수, 생산성 kg/기사 유급시간 또는 미충족 납품 수 등의 일관된 지표, T는 영향을 받은 집단, C는 비교집단, pre/post는 정책 전후다. 관측 자료에서는 비교집단의 반사실적 추세 가정 및 동시 변화 통제가 필요하며 이 공식만으로 인과성이 입증되지 않는다. 연구의 전이점: 시뮬레이터는 같은 초기 상태와 외생 시나리오에서 규제 플래그만 달리할 수 있으므로 우선 모델 내 무작위 짝 비교를 수행하고, 실세계 보정에서만 준실험 설계를 별도 검토한다. https://doi.org/10.1002/joom.1110 .

[공식/연구] DG MOVE의 2025년 안전·보안 주차시설 연구는 휴게 장소 제약이 실재하는 공급 문제라는 보조 근거다. 그러나 인증 주차시설 부족 숫자를 특정 공장 내 휴게 가능 여부로 변환할 수 없다. 정차지별 기사 업무 해제 및 실시간 예약/점유 로그, Leipzig/Regensburg 주간 기사 HOS 실제 기록, 휴게·휴식만의 효과, 공장별 교대 인계시간 분포: 모두 not found. https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 .

### 3.3 TAKT 유효 수송능력의 조작적 지표: 서로 다른 분모를 사용한다

[제안/수식] 시간 구간 $[0,H)$에서 H는 총 틱(Leipzig 가정 24,780), $n_D,n_K,n_H$는 등록 기사·트랙터·트레일러 수(개). $I_{r,i}^{\mathrm{drive}}(t)$는 자원 r의 개별 ID i가 실제 운행 중이면 1, 그 외 0이다.

$$
U_r^{\mathrm{drive}}=\frac{\sum_i\sum_{t=0}^{H-1}I_{r,i}^{\mathrm{drive}}(t)}{n_r H}
$$

이는 등록 자원의 달력시간 대비 운행시간 비율이다. 기사 유급시간을 분모로 하는 생산성은 별도로 계산한다.

$$
P_D=Q/\bigl(\sum_d T_d^{\mathrm{paid}}\bigr),\quad
P_K=Q/(n_K H/120),\quad P_H=Q/(n_H H/120)
$$

Q는 계획 기간 내 실제 납품 완료량(kg 또는 팔레트; 한 지표의 분자는 한 단위만 사용), $T_d^{paid}$는 계약/계측에 따른 실제 유급시간(시간), H/120은 시간. 단위는 각각 kg/기사 유급시간, kg/등록 트랙터 달력시간, kg/등록 트레일러 달력시간. 휴게가 반드시 무급이라는 가정을 하지 않는다. 기사 근무표·급여 데이터가 없으면 $P_D$는 not found로 두고 duty시간 기준 대리지표를 명시한다. 차량 운행률과 유급시간이 서로 다른 지표인 근거: https://doi.org/10.1038/s44333-025-00030-y .

수요 구성과 마감이 다르면 단순 kg 납품이 생산에 중요한 납품을 과대/과소 평가할 수 있으므로 품목별 물량과 기간 내 마감 작업지시 기준 정시율을 함께 기록한다. 해당 공장 재고·조립·지각 장부는 내부 프로젝트 브리프 및 선행 Q119 보고서에 근거하며 공개 실측 URL은 not found. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q119/webgpt.md .

동일 등록 자원과 외생 수요에서 규제의 가용성 효과:

$$
L_Q=1-\frac{\sum_s Q^{\rm ON}_s}{\sum_s Q^{\rm OFF}_s}
$$

s는 쌍대 시드, Q는 동일 수량 단위. 분모가 0이면 not defined(not found). 이 비율은 시드별 비율의 평균과 다를 수 있으므로 둘을 혼용하지 않는다. OFF는 **게임 안의 반사실**로만 사용하고 실제 배차 정책 후보가 아니다. 목표 수송량 $Q^*$와 정시율 목표 $O^*$를 만족하는 최소 자원 조합을 따로 탐색한다.

$$
\mathcal C=\{(n_D,n_K,n_H):Q\ge Q^*,\ O\ge O^*,\
\mathrm{violations}=0\}
$$

$O$는 기간 안에 납기가 도래한 작업지시 중 기한 내 완료 비율. $\mathcal C$의 파레토 경계를 보고하면 기사만 늘릴 때, 트랙터만 늘릴 때, 트레일러만 늘릴 때의 병목이 드러난다. 서비스 목표 및 비용 수용한계는 프로젝트 소유자의 판정 계약을 사용한다. 용량 목표를 충족한 최소 트랙터 수를 고정 기사/트레일러 조건에서 비교할 때만 $n_K^{ON}/n_K^{OFF}-1$를 차량 요구량 증가율로 부른다. OFF가 법적 준수 조건에서 제외되는 것은 당연하므로 OFF의 $\mathcal C$는 비교용으로 HOS 조건을 끄되 다른 물리/서비스 제약은 유지한다고 명시한다. 연구 구조 근거: https://doi.org/10.1016/j.trb.2026.103430 ; https://doi.org/10.1038/s44333-025-00030-y . 모든 수식은 TAKT 측정용 제안이다.

### 3.4 가동률과 법적 휴게의 기여를 분해하는 요인 실험

[제안] HOS 플래그 h, 기사/차량 재조합 허용 r, 적격 대기와 휴게의 적극적 동기화 계획 o를 각각 0/1로 놓는다. h=0이면 HOS에 의해 의무화된 휴게/휴식만 해제하며, 근로 계약·도크·정비·수요 등은 유지한다. 실제 휴게와 실제 근무표에서 별도 계약상 필요한 활동은 그대로 유지한다. h=1은 기존 법정 프로필 전체. o=0도 실제로 법에 맞는 적격 휴게가 존재하면 실적 기록을 누락하지 않으며 차이는 최적화가 일부러 겹치게 계획하는지다. r=0은 기사-차량 고정 배정, r=1은 기존 인력 풀에서 합법적 인계를 허용(추가 인원을 무상 투입하지 않음). 별도 근로시간 규칙 유지 여부를 명세에 기록하고 HOS와 근로 규칙을 동시에 껐다면 결과는 결합 효과라고 표시한다.

$$
\Delta_{\rm HOS}(r,o)=Q(1,r,o)-Q(0,r,o)
$$
$$
\Delta_{\rm relay}(h,o)=Q(h,1,o)-Q(h,0,o)
$$
$$
I_{hr}(o)=\bigl[Q(1,1,o)-Q(1,0,o)\bigr]
-\bigl[Q(0,1,o)-Q(0,0,o)\bigr]
$$

$Q(h,r,o)$는 동일 외생 시드·자원 수·판에서 실제 납품량(kg 등). 마지막 식의 양수는 교대의 가치가 HOS가 있을 때 더 컸다는 해당 실험 내 상호작용을 의미한다. 시간 중첩에 대해서도 동일한 대비를 계산한다. 비교마다 기사 추가비와 인계시간, 트레일러 대기, 화물 지각을 기록한다. 각 요인 효과는 다른 요인의 수준에 따라 달라지므로 합해서 손실률 100%로 분해할 수 없다. 비용/정시율에도 동일한 짝 대비를 사용하되 단위와 부호를 별도 기록한다. 동시 일정 및 휴게 중첩의 근거: https://doi.org/10.1016/j.trb.2026.103430 ; https://doi.org/10.1016/j.samod.2025.100047 ; https://doi.org/10.1016/j.ejor.2021.06.019 . 요인설계는 이 자료들을 연결한 자체 시험안이다.

## 4. (d) 데이터·벤치마크·공개 구현 — 기존 Q119 출처와 중복하지 않는 후보

| 자원 | 확인한 내용 / 이용 조건 | 전이 용도와 부족한 내용 |
|---|---|---|
| 독일 버스 차량·승무원 일정 데이터, Sistig 등(2025) | 논문 Data availability가 GTFS 처리 통계, 노선/운행/정차/공차 이동, 차량·승무원 일정 및 충전, 비용/에너지 등 ZIP을 명시. https://doi.org/10.6084/m9.figshare.26088190 ; https://www.nature.com/articles/s44333-025-00030-y . Figshare 직접 열기 실패, 개별 ZIP의 라이선스·다운로드 무결성 not found | 20개 망의 차량/기사/운행 분리 통계 및 중첩 지표 재현 후보. 화물 적재와 EU 화물 HOS 레코드는 없음/공개 확인 not found |
| EURO Meets NeurIPS 2022 quickstart | 공식 저장소 README에 코드 MIT, 인스턴스 데이터 CC BY-NC 4.0. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://euro-neurips-vrp-2022.challenges.ortec.com/ | 동적 공개·시점별 의사결정·평가 컨트롤러 및 숨겨진 테스트 구조. 비상업적 데이터 사용 제한 준수, 게임 재배포/상용 사용 전 권리 확인. EU HOS 완성 구현 아님 |
| Baty 등 학습 코드 | https://github.com/tumBAIS/euro-meets-neurips-2022 ; README가 재현용 코드/데이터를 안내. 독립 코드 라이선스 및 모든 데이터별 권리 확인 not found | 후보 학습 및 조합최적화 계층 실험. 바로 배포하지 않고 라이선스 확인 후 활용 |
| OptiML 대회 코드 | https://github.com/N-Wouda/Euro-NeurIPS-2022 ; 미래 요청 시나리오 샘플링 및 dispatch 선택 설명. 별도 라이선스 확정 not found | 신경망 없이 후보 점수/재계획 비교. HOS를 별도 추가해야 함 |
| EU 주차시설 연구 | DG MOVE 2025, DOI 10.2832/7101639, 공개 서지/보고서 페이지 https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 ; 공개 위원회 보고 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52025DC0703 . 개별 실시간 점유 로그·지역 공장 연결 데이터 not found | 휴게장소 접근성 제약의 정성 검증. 수요 추정으로 개별 만차 확률 생성 금지 |
| Sartori 등 2022 상호의존 TDSP | https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 . 출판사에 생성 인스턴스 방법 설명; 후자는 오픈액세스 표시. 원본 실행 인스턴스 파일 및 재사용 라이선스 not found | 경로간 라벨 전달 검증 후보. 원 논문의 한정된 일자 규칙을 따르는 별도 프로필 필요 |
| 일본 릴레이 연구 데이터(2026) | https://doi.org/10.1016/j.tranpol.2026.104033 ; https://ira.lib.polyu.edu.hk/handle/10397/120865 . 논문 CC BY-NC-ND 4.0, 데이터는 요청 시 제공. 공개 다운로드 가능한 원시 데이터/코드 not found | 릴레이 후보 장소/수송거리 민감도 설계. 무료 열람과 수정·재배포 권한 구분 |
| INRC-II 근무표 | 원 대회 http://mobiz.vives.be/inrc2/ ; 공개 구현 https://github.com/jiaodaxiaozi/DynamicNurseScheduler 에 주별 history/demand 데이터 및 시뮬레이터 안내. 코드·원본 데이터 각각의 라이선스 not found | 초기 이력/주 경계/다단계 봉인 사례 구조. 의료근무 규칙을 화물 기사 규칙으로 사용 금지 |
| ATRI detention 및 Cheng 등의 공급자 기록 | https://trid.trb.org/View/2427471 ; https://doi.org/10.1108/IJPDLM-05-2024-0188 . 보고값/초록 확인; 원자료 행별 공개 및 재사용 조건 not found | 시설별 대기 분류 설계, 외부 범위의 맥락 참고. TAKT 도크 분포의 직접 보정 근거 아님 |

[제안] 다운로드 가능한 자원은 실제 수집 시 원본 URL, 조회일, commit/tag/DOI, 파일 SHA-256, 규칙 버전, 데이터와 코드 각각의 라이선스, 단위 및 분모를 등록한다. 파일이 공개되지 않거나 권리가 불명확하면 구현·배포에 포함하지 않고 메타데이터만 참조한다. 실제 외부 ZIP, 논문 부록 데이터 및 저장소 코드를 다운로드/실행한 결과는 not found. 특히 공개 소스와 공개 데이터가 별도 이용 조건을 가진 대회 자료는 상용 가능성이 있는 게임에 무조건 넣으면 안 된다.

## 5. (e) 재현 가능한 TAKT 시험 계약 — 이전 보고서의 단일기사 경계 시험을 보완

### 5.1 가장 작은 독립 정답: HOS 교대/인계/화물 보존

[제안] 다음은 논문 수치가 아닌 독립 수작업 정답을 갖는 합성 테스트다. 시간 단위 분, 시작 t=0, 모든 시간은 엔진에서 2배하여 틱으로 변환. 기존 Q119에서 설명한 45분 휴게/4.5시간 연속운전 규칙만 활성화하여 다른 한계의 여유를 명시한다(일일·주간 운전 및 근로 시간, 휴식 기한, 기사 근무표, 법적 주 경계 모두 충분; 모든 합성 예에서 초기 이력 일관 유지). 기사 A는 이전 적격 휴게 후 240분을 실제로 운전, 기타근로 없음, 현재 위치 U. 기사 B는 X에서 합법적으로 근무 가능하며 운전 카운터 0, 현재 근로량 0. 트랙터 K, 트레일러 H, 화물 F는 U에서 시작. H에 F 4팔레트 탑재, 적재한도 5팔레트이고 나머지 물리 조건은 만족한다고 fixture에서 정한다. 도크 작업은 A가 15분 수행, 인계는 A와 B 각각 10분 WORK. 릴레이 교대 장소 X에 적격 휴게시설과 기사 인계 슬롯 존재. 화물 F 4팔레트의 납기는 120분, 목적지 Y에서 즉시 하역 완료한다고 단순화(하역 소요시간 0은 시험 입력, 실측값 아님). U→X 운전 30분, X→Y 60분, 중간 다른 정차 가능 장소 없음, 둘 다 X→Y 운행 가능. 합성 입력에는 다른 운송·공장 변화가 없다.

| 시각/구간 | 고정 기사 + HOS OFF | 고정 기사 + HOS ON | 교대 허용 + HOS ON |
|---|---|---|---|
| 0–30 U→X | A 운전, c=270 | 동일 | 동일 |
| 30–45 X 도크 | A 업무 15분 | 동일 | 동일 |
| 45–55 | A X→Y 운전의 일부 | A 적격 휴게 | A/B 함께 인계 작업 |
| 이후 | A 계속 운전, t=105 도착 | 휴게 45–90, A 운전 90–150 | B 운전 55–115, A는 별도로 휴게 가능 |
| t=120까지 정시 수량 | 4팔레트 | 0팔레트, 납품 t=150 | 4팔레트 |
| 위반 판정 | OFF 반사실에서만 허용, 실제 HOS 감사에서는 위반 | 법적 위반 없음; 납기 미충족 | 법적 위반 없음; 트랙터/트레일러/화물 ID 유지 |

시험은 두 가지 계약으로 구별한다. 시간창이 hard인 경로 검증에서는 고정 기사 ON은 해당 정시 과업 infeasible, soft인 실행에서는 t=150의 합법적 지연 납품으로 남긴다. ON에서 정시 납품이 불가능하다는 이유로 HOS 위반 출발을 허용하지 않는다. 차량 K의 운행시간은 모든 실제 완료 팔에서 90분이지만 기한까지 실현된 Q가 달라진다. 운전자 A가 인계 후 휴게하더라도 K와 H는 다른 기사에 의해 이동한다. OFF/ON 정시 비교에 대한 정답은 4→0→4이며 보편적인 용량 감소·회복률이 아니다. 법정 근거 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 동기화 및 인력 재조합 근거 https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.trb.2026.103430 .

### 5.2 보류 사례: 교대 실패, 실제 휴게 중단, 주차장 만차

개발/튜닝용 fixture는 §5.1과 §2.3의 네 가지 중첩 산술만 사용한다. 아래는 그 정책을 봉인한 후에만 실행하는 독립 보류 사례다. 모두 자체 설계로 실제 TAKT 실행은 not found.

| ID | 보류 입력(다른 제약 여유는 고정) | 독립 기대값/반증 |
|---|---|---|
| HA1 | §5.1의 B가 X에 t=70에 도착, 인계 10분 | B 출발 t=80, Y t=140으로 납기 미충족. A 단독 t=150. A가 t=0에서 먼저 45분 쉬어도 완료는 t=150. t≤120 합법 완료를 주장하면 틀림. 다른 지점/기사는 없음 |
| HA2 | §5.1의 B는 없고 새 트랙터 K2만 X에 투입 | A의 c=270 유지. 트랙터 바뀌어도 휴게 없이 출발 금지. K2로 교체한 것만으로 정시 완료 허가하면 실패 |
| HA3 | §5.1과 동일 B, 인계 중 H의 픽업 요청 +2팔레트를 먼저 하고 1팔레트 하역 | 초기 4→6→5로 순간 과적. 중간 물리 검증 실패. 하역 먼저라면 4→3→5로 가능할 수 있으나 실제 작업순서와 시간 반영. 단순 최종 5만 검사하면 실패 |
| HA4 | §2.3의 40분 적격 대기, 첫 20분 휴게 후 기사가 1분 하역 감시, 나머지 19분 휴게, 초기 c=270이고 분할휴게 시작 상태 없음 | 총 39분의 휴게로 완전한 연속 45분이나 15+30 요건이 충족되지 않는다. 마지막 19분에 11분의 연속 적격 휴게를 이어 총 30분을 만들면 앞 20분과 분할 충족 가능. 40분 정차 종료 즉시 운전 허용하면 실패. 실제 작업 1분은 WORK |
| HA5 | 다음 휴게 위치까지 운전 30분; 현재 c=245분; 25분 이내의 유일 후보 휴게소는 만차이고 다른 정차 불가, 이미 현재 합법 휴게 위치에서 출발 가능 | 지금 휴게를 시작하거나 다른 합법 계획 선택. 30분 운전하여 c=275가 되기 전 출발 계획 거부. 휴게소의 미래 만차 정보를 미리 알고 있다고 가정하지 않음: 만차가 관측된 후와 관측 전 예측 실패를 별도 비교 |
| HA6 | X의 릴레이 슬롯 1개, 동시에 두 팀이 10분 인계, 각각 다음 출발 deadline이 인계 시작 후 10분 | 개별 경로 두 개 모두는 가능하지만 한 슬롯에서 동시에 두 인계는 불가능. 둘 다 같은 시각에 인계를 시작할 수 있다고 하면 전체 결합 검증 실패 |
| HA7 | §5.1의 B가 이전 2주 운전 한도까지 30분밖에 남지 않은 합법 상태, X→Y 60분, 중간 다른 기사 없음 | 연속/일일 카운터가 낮아도 전체 운행 불가. B 교대로 무조건 가능 처리하면 실패. 정확한 week history와 법정 주 경계를 fixture에 포함 |
| HA8 | §5.1 실행에서 X 도착 직후 상태 save/restore, 추가 2번째 독립 화물의 예약 도크 변경 사건 주입 | 원래 화물 F의 실제 위치/적재/운전자 기록은 보존, 잔여 계획만 재생성. 동일 로그 재생에서 다르면 실패; 이미 지난 prefix를 수정하면 실패 |

HA4의 세부 합법 판정 근거 EU 561/2006 Art.7 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 근로 분류 https://eur-lex.europa.eu/eli/dir/2002/0015/oj . HA5의 휴게 장소 용량을 무한히 놓지 않는 근거 https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 . HA1–HA3 및 HA6의 상호의존 일정 구조 https://doi.org/10.1016/j.ejor.2021.06.019 ; 동적 복구 HA8 https://doi.org/10.1016/j.tranpol.2024.11.011 . 수치 및 초기 상태는 시험 설계자가 정한 것임.

### 5.3 정책 비교: 기존 기능에 무엇이 더해지는지 독립적으로 확인

[제안] 네트워크 실험은 §3.4의 h,r,o 전요인(최대 8팔; 의미 없는 중복 팔은 그 사실과 함께 기록)과 동적 후보 탐색 방법을 구분한다. 기존 고정기사 HOS ON 팔을 기준판으로 봉인. 동일 등록 기사·트랙터·트레일러 수, 동일 근무표, 동일 외생 수요/생산/교통/도크 난수를 유지한다. 새 자원 또는 새 시설 투자는 별도 팔에서 비용까지 포함해 비교한다.

추가 정책 비교의 순서는 다음과 같다.

| 팔 | 변경 | 목적 |
|---|---|---|
| P0 | 현재 구현, 변경 없이 사건 계측만 추가 | 기존 상태·시간 분해 및 결과 봉인 |
| P1 | 현재 후보에 상호의존 및 실제 인계 검증 추가 | 오라클 건전성/실패 원인 검증 |
| P2 | 기사 교대·적격 중첩을 고려한 소형 동시 할당 | 물량·자원 점유 변화, 비용/정시율 |
| P3 | 동일 후보 예산에서 도크/교통 시나리오 예측 | 동적 복구의 효과. 최종 검증 동일 |
| P4 | P3와 동일 후보 예산에 학습 우선순위 추가 | 학습의 증분 효과. ML 없이 P3와 비교 |

P1–P4의 실제 코드를 구현한 것은 아니다. P0의 현재 구현이 이미 어떤 기능을 갖는지는 이 보고서에서 코드까지 점검하지 않아 not found. P0/P1 차이에는 기존에 있던 위법 허용을 막는 효과가 섞일 수 있으므로 이전 위반 건수를 표시한다. HOS ON/OFF 요인 실험은 P2처럼 동일 기능을 가진 구현에서 규칙 플래그만 변경하는 방식으로 별도 실시한다. 구체적 제안: Leipzig 판을 개발용, 다른 정차 밀도/교통/도크 분포를 갖는 Skoda 또는 Regensburg 중 실제 사용 가능한 한 판을 보류용으로 봉인. 판 ID, 정책 hash, rule profile, 초기 기사 history, seed 목록, 외생 난수 키 정의는 실행 전에 고정한다. 시험군을 보고 설정을 바꾸지 않는다. 프로젝트 브리프의 실제 판 지원 여부 외 데이터는 not found.

불확실성 시험에는 별도 scenario family를 둔다. 예: 상류 납품 준비 지연과 조립 도크 혼잡의 동시 발생, 릴레이 슬롯의 용량 감소, 기사 B 도착의 변동. 강도는 실제 데이터에서 검증하지 못했으므로 초기에는 합성 입력이라고 명시한다. 예측값과 실현값을 로그에서 분리하고 같은 실현값에 대해 후보 방법만 바꾼다. 배차기에게 미래 난수를 미리 읽을 권한을 주지 않는다. 구조 근거 https://doi.org/10.1287/trsc.2023.0111 ; https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1016/j.tranpol.2024.11.011 .

### 5.4 계측 및 판정 지표 — 사람 시간, 장비 시간, 화물 시간을 분리

[제안] 사건 레코드 스키마:

    event_id, start_tick, end_tick, event_kind, location_id,
    driver_id, tractor_id, trailer_id, freight_ids, quantity_delta,
    driver_mode, break_eligible, break_verified, work_required,
    planned_start, planned_end, predicted_available_at, observed_available_at,
    resource_booking_id, handoff_id, rule_version, known_at_tick,
    hos_before, hos_after, legal_verdict, load_verdict,
    invalid_reason, policy_id, seed, snapshot_id

- driver_mode는 DRIVE/WORK/AVAILABILITY/BREAK/REST 등 상호배타적 모드. 하나의 기사 시간은 중복 합산 금지. 트랙터·트레일러의 운행/연결/대기/정비 상태는 기사와 독립 기록.
- 적격 휴게 중첩은 기사-차량의 실제 시간 교집합뿐 아니라 원래 계획에 존재했을 차량 대기와의 겹침도 별도 정의한다. 후자는 반사실 짝 팔과 비교해야 하므로 단순 이벤트 중첩률과 구별한다.
- 로그의 물량 시간 계산은 납품 건수 외에 화물별 kg·시간(운송 중 묶인 재고), 실제 화물 출발부터 목적지 하역까지 체류시간을 기록한다.
- 사건의 법률 적격성은 해당 규칙 버전과 독립 실적 감사기 결과를 기록한다. 비용이 낮더라도 위법은 채택 실패.

정차에서 교대의 추가 자원시간은 $T^{handoff}_D=\sum_{d}\mu(H_d)$, $T^{handoff}_K=\sum_{k}\mu(H_k)$, $T^{handoff}_H=\sum_{h}\mu(H_h)$로 별도 계산한다. $H_i$는 각 개별 자원이 인계에 참여하는 시간집합, 단위는 기사분/트랙터분/트레일러분. 두 기사 10분 인계는 20기사분이고 같은 사건의 트랙터가 10분 점유되면 10트랙터분이다. 서로 다른 분모이므로 합산해 30분의 경로 지연이라 부르면 안 된다. 화물 f의 체류 $W_f=C_f-P_f$는 완료시각 C와 수거시각 P의 차(분); 미완료 화물은 $\min(C_f,H)-P_f$의 관측 체류와 미완료 플래그를 별도 보고한다(이때 H는 같은 시간 단위의 종료시각). 

대기 기여는 원인별로 막힌 사건 수와 점유시간을 계측하되, 여러 제약이 동시에 막는 경우는 복수 원인 플래그로 저장한다. 단일 원인 분류에서 중복을 제거하고 싶으면 우선순위를 사전 명시하고, 원본 복수 원인 로그를 남긴다. 분리 회계의 실무/연구 근거 https://doi.org/10.1038/s44333-025-00030-y ; https://doi.org/10.1016/j.trb.2026.103430 ; 시설 대기 관측 https://doi.org/10.1108/IJPDLM-05-2024-0188 .

[제안] 기존 장부는 프로젝트 잠정 보고에서 종료된 작지에만 지각 비용이 발생한다고 하므로 운송량/정시율/미완료/결품 정지 비용을 별도로 기록한다. 종료된 작지에만 발생하는 지각비는 HOS 팔이 더 적은 납품을 완료했을 때 역전된 정책 순위를 만들 수 있다는 선행 보고서의 문제의식에 따름. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q119/webgpt.md . 실제 코드 및 효과 크기는 not found. 기존 공식 장부를 자동 변경하지 않고 동일 정의의 보조 장부 및 공장 측정량을 함께 제출한다.

각 비교의 시드별 차이 $d_s=Y_{A,s}-Y_{B,s}$를 저장하고 $\bar d$ 및 짝 표준오차 $SD(d_s)/\sqrt{n}$, 사전 지정된 95% 구간 또는 짝 부트스트랩으로 보고한다. n은 독립 시드 짝 수; SD는 짝 차이의 표본 표준편차. 경제/정시율 수용한계는 기존 판정 계약을 참조하고 본 보고서에서 임의 확정하지 않는다. 같은 시드 내 여러 트럭/정차를 독립 시드처럼 세면 안 된다. 통계 및 요인 비교는 프로젝트 실험 제안이며 보정된 지역판 추정량은 not found.

### 5.5 실험을 무효로 만들 결과와 채택 조건

| 검증 대상 | 기각 또는 무효 조건 |
|---|---|
| 상태 귀속 | 기사를 교체하지 않고 트랙터나 트레일러 ID만 변경했는데 HOS가 초기화됨 |
| 동시 실행 가능성 | 개별 합법인 두 경로의 공통 도크 슬롯/인계 시각 충돌을 허용하거나 HA1/HA6의 불가능 정시 계획을 승인 |
| 물리성 | 화물 위치 보존 실패, 실제 연결 없이 트레일러 이동, HA3의 순간 과적 승인 |
| 시간 중첩 | 기사 감시근로/환적 작업을 적격 휴게와 중복 인정, HA4의 잘못된 카운터 리셋 |
| 자원 시간 회계 | 2명 기사 10분을 트랙터 20분으로 집계하는 등 자원별 단위가 혼합되거나 기사별 동시 운전 |
| 미래 안전 여유 | 예측이 빗나간 실제 만차 사건에서 합법적 대기/재경로를 찾지 못했다고 위법 출발, 또는 UNKNOWN을 TRUE로 간주 |
| 비용 비교 | HOS OFF에서만 공장 수요·교통·등록 자원·서비스 기준을 바꾸거나 예비 기사를 무료로 추가하면 인과 비교 무효 |
| 동적 ML 채택 | 고정 후보 예산과 같은 보류판에서 비학습 P3보다 개선 근거가 없거나, 법적 감사 실패, 초기 이력 누락, 미래 정보 유출 |
| 일반화 | 한 판의 용량 감소율을 다른 판에 고정 입력했을 때 사전 지정한 보류 오차 한도를 벗어나면 고정 감산 모형 폐기 |
| 실세계 타당성 | 외부 벤치마크와 합성 시험을 통과해도 공장별 실제 기사·도크·교대 이력과 독립 비교하지 않았다면 실측 HOS 감소율이라고 주장 금지 |

법적 건전성 및 실물 보존은 허용 오차 0건의 결정적 제약으로 제안한다. 최적성은 제한시간에 따른 갭/UNKNOWN율로 별도 표시한다. 운영 성과의 수치적 합격 마진은 소유자가 승인한 계약에 맡긴다. 연구 근거: https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1016/j.trb.2026.103430 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

## 6. 이 시각의 종합 판정과 남아 있는 증거

**확립된 기반:** 기사 근로와 차량 가용성은 별개의 제한으로 다룰 수 있으며, 환적·교대처럼 다른 경로와 접하는 작업은 상호 동기화 제약을 필요로 한다. 이는 버스 통합 일정과 TDSP-IR 연구에서 다루어진 문제 구조다. https://doi.org/10.1016/j.cor.2021.105268 ; https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.trb.2026.103430 .

**조건부 방법:** 충전/휴게의 중첩, 릴레이와 자유 조합의 효율성, 동적 요청 시나리오/학습의 성과는 각 연구에서 관측 또는 계산된 조건의 결과다. 공장 도크 업무 해제, 기사 인계 장소, 공차, 적재·화물의 실제 연결을 명시한 경우에만 구조를 전이한다. https://doi.org/10.1016/j.samod.2025.100047 ; https://doi.org/10.1016/j.tranpol.2026.104033 ; https://doi.org/10.1287/trsc.2023.0111 .

**논쟁과 한계:** 준수, 피로, 안전사고, 생산성 사이를 하나의 일률적 시간 감산 계수로 묶지 않는다. ELD 모니터링의 행동 대체 가능성과 다른 산업의 피로 연구는 이러한 구분을 지지한다. https://doi.org/10.1002/joom.1110 ; https://doi.org/10.1007/s10729-022-09613-4 .

**not found:** (i) 동일 독일/체코 자동차 공장 지역 노선에 대한 기사별 운전·업무·휴게·주간휴식 원시 이력, (ii) 동일 도크의 실제 적격 대기 및 휴게 중첩 분포, (iii) 기사와 트랙터의 현장 교대/인계·복귀 시간 및 비용, (iv) HOS만 바꾼 실측 유효 fleet capacity, (v) 현재 TAKT의 복수기사/릴레이·장기 근무 이력 구현 상태, (vi) 최근 논문 원본 파일의 일부 세부 실험표·라이선스, (vii) 이 방법을 실제 TAKT에서 실행한 검증 결과. 이 보고서는 모델과 판정 계약 제안이며 어떠한 코드나 계수를 채택 완료로 선언하지 않는다.

## 7. 최종 대응표 — 이웃 분야 시각이 TAKT에서 바꾸는 것 → 근거

| ID | 이 시각에서 새로 바꾸는 점 | 직접 근거 URL 및 조건 |
|---|---|---|
| Q119-A01 | 개별 기사 경로의 가능성뿐 아니라 다른 기사/트레일러/도크와 공통 인계 시각 검증 | https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 — 원 논문의 단일일자 한계 주의 |
| Q119-A02 | 기사·트랙터·트레일러의 별도 일정과 선택 비용, 자유 교대 여부를 독립 레버로 | https://doi.org/10.1016/j.cor.2021.105268 ; https://doi.org/10.1016/j.trb.2026.103430 — 버스 수치 직접 이식 금지 |
| Q119-A03 | 직송과 릴레이 혼용, 실제 인계·공차·복귀 비용 및 장소 용량 | https://doi.org/10.1007/s10479-023-05399-y ; https://doi.org/10.1016/j.tranpol.2026.104033 — 장거리 연구, 지역 인계값 not found |
| Q119-A04 | 적격 휴게와 도크/충전 대기를 중첩하여 순증 지연 계산, 기사 시간과 장비시간 분리 | https://doi.org/10.1016/j.samod.2025.100047 ; https://doi.org/10.1038/s44333-025-00030-y ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj — 자동 휴게 인정 금지 |
| Q119-A05 | 사건마다 확정 prefix 유지 + 잔여 suffix 재최적화, 예비자원 가격 부여 | https://doi.org/10.1287/ijoc.2022.1233 ; https://doi.org/10.1016/j.tranpol.2024.11.011 ; https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-11941 |
| Q119-A06 | 후보 학습은 옵션, 조합 최적화/예측 안전 필터가 최종 출발 판정 | https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1287/trsc.2023.0111 — 불연속 HOS에 원 이론 보장 자동 이전 금지 |
| Q119-A07 | HOS 합법성과 피로 안전성, 모니터링과 실제 행동 분리 | https://doi.org/10.1007/s10729-022-09613-4 ; https://doi.org/10.1002/joom.1110 — 실제 기사 피로 계수 not found |
| Q119-A08 | 도크 대기와 휴게시설을 별도 제한 자원으로, 시설별 이질성 계측 | https://doi.org/10.1108/IJPDLM-05-2024-0188 ; https://trid.trb.org/View/2427471 ; https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 |
| Q119-A09 | HOS × 교대 × 중첩 요인 실험; 등록 차량·유급 기사시간·화물시간·정시율을 다른 분모로 비교 | https://doi.org/10.1038/s44333-025-00030-y ; https://doi.org/10.1016/j.trb.2026.103430 ; https://doi.org/10.1016/j.samod.2025.100047 — 자체 요인 실험, 결과 not found |
| Q119-A10 | 공개 데이터는 동적 컨트롤러/자원분리 검증용으로만, 이용조건별 격리 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.6084/m9.figshare.26088190 ; https://github.com/tumBAIS/euro-meets-neurips-2022 — 데이터와 코드 권리 구분 |
| Q119-A11 | 교대 지연/인계 충돌/적격 휴게 중단/이력 주 경계/실물 과적의 보류 시험을 추가 | https://doi.org/10.1016/j.ejor.2021.06.019 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://doi.org/10.1016/j.tranpol.2024.11.011 — 합성 기대값, 실제 실행 전 채택 보류 |
