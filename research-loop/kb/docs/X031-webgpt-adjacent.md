---
id: X031-webgpt-adjacent
question_id: X031
domain: dispatch-loading
source: webgpt-adjacent
title: 전기트럭 충전 대기와 잔량 제약
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #7 — 전기트럭을 도입했을 때 운송 능력과 전력 설비 병목을 함께 계산할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X031 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X031 추가 연구 — 전기 트럭 배차와 비선형 공유 충전: 전기버스·전력망 제어·통계·경제성·타 산업으로부터의 이전

조사 기준일: 2026-11-28. 기존 일반조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X031/webgpt.md (master, 확인한 blob SHA b7d3b2aacc9a4267bacb6c55e9ef3258d3a5585b)를 GitHub 플러그인으로 읽었다. 기존 보고서에 들어 있는 기본 E-VRP, FASTSim 종방향 역학, ANL 대형차 충전 실험, 2025년 독일 eActros 실측, Borlaug의 미국 차량일 자료 및 기본 단일 포트 반례를 반복하지 않는다. 사용자 지정 NLR 시드 세 곳은 다시 열었다. 추가 관점은 대중교통의 운행 연결, 전력망의 MPC, 생산 스케줄링의 셋업 시간, 배터리 모델의 축약, 항공의 회전율, 통계적 예측구간, 신뢰성 계측, 차량시간의 경제적 가치이다. Deep Research는 사용하지 않았다.

## 0. 핵심 결론: 충전 완료 예상시각이 아니라 '다음 작업을 할 수 있는 상태'를 거래하라

이번 관점에서 TAKT가 추가할 것은 단순히 SOC 곡선을 더 정교하게 그리는 기능이 아니다. **물류 작업의 요구 출발시각과 필요 에너지를 충전 자원에 대한 예약 요청으로 변환하고, 실제 전력과 실제 도착·점유를 피드백하여, 남은 경로를 인증하는 폐루프 배차 시스템**이다. 예약을 잡았다는 것, 포트에 연결했다는 것, 필요한 에너지를 받았다는 것, 트랙터가 출발 가능한 것, 약속한 화물을 운송할 수 있다는 것을 서로 다른 사건으로 정의한다. 이 결론은 본 보고서의 이전 설계이며 제품 실험 결과가 아니다. 근거가 된 서로 다른 분야: Zhou·Meng·Ong의 비선형 전기버스 배차(2022) https://doi.org/10.1016/j.trb.2022.03.002 ; Lee 등의 실시간 충전 제어(2021) https://doi.org/10.1109/TSG.2021.3074437 ; Jeffers 등의 버스·충전기 가용률 평가(2022) https://doi.org/10.2172/1887443 .

| 증거 판정 | 이웃 분야에서 확인한 것 | TAKT에 대한 판단 및 근거 |
|---|---|---|
| 확립: 수학·물리 | 제한된 에너지와 제한된 자원시간의 보존; 예상 수요를 만족할 수 없는 구간은 더 정교한 배차 알고리즘으로도 해결 불가 | 에너지·시간·포트의 독립 검산기. https://arxiv.org/abs/2012.02636 ; https://doi.org/10.1016/j.trb.2022.03.002 |
| 확립: 해당 현장 관측 | 차량 가용률과 충전기 가용률은 서로 다른 지표 | 실제 출발 가능 트랙터-시간 측정. https://doi.org/10.2172/1887443 |
| 연구로 입증된 방법, 조건부 | 버스 운행 연결과 충전의 공동 최적화, 부분충전, 충전 셋업 시간, 강건 스케줄링 | 고정 노선 버스의 결과를 가변 화물운송에 그대로 적용하지 않는다. https://doi.org/10.1016/j.trb.2022.03.002 ; https://doi.org/10.1080/00207543.2024.2424973 ; https://doi.org/10.3390/math13091380 |
| 운영사례 및 도구 | 전력 할당의 명령값과 실측값을 따로 기록하고 온라인 재계획 | ACN의 구조·검증 방법은 채택, 승용 AC 충전의 수치곡선은 제외. https://arxiv.org/abs/2012.02636 ; https://arxiv.org/abs/2012.02809 |
| 연구 중/조건부 | 통계적 예측구간, 배터리 상태별 수용전력, 충전 자원의 한계가치 | 모델 불확실성 경고에 사용. 물리 reserve를 확률적으로 완화하거나 근거 없는 최적화 성과를 보장하지 않는다. https://arxiv.org/abs/2106.00170 ; https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://doi.org/10.5334/jors.309 |
| 미발견 | 각 제조업 판의 실제 VIN-배터리-트레일러-화물-정차-충전기 고장 동기화 공개자료, 독립 실측으로 검증된 보편 SOC 예비율, 배차 개선률 | not found. 현지 차량·운행일·차고지 별로 측정하고 검증할 일이다. |

가정: 전기 트랙터에 구동 팩이 있고 트레일러는 기본적으로 비구동이며 교환할 수 있다. 전도식 차고지 충전, 유한 포트, 공유 전원, 비선형 충전을 다룬다. 전기 트레일러나 독립 냉장 팩은 별도 에너지 소유자이다. V2G·배터리 교환·이동 중 충전은 본 범위에서 제외한다. 내부 브리프상 TAKT 1틱=30초, Leipzig 판 24,780틱(약 8.6일), 같은 시드 짝 비교를 가정한다(내부 제공 정보이며 공개 원자료 URL: not found). 본문에 새로 정의한 수식·합성 숫자·검정계획은 설계 제안으로 명시하며 문헌의 실측값으로 둔갑시키지 않는다.

## 1. 운영연구: 전기버스에서 '하나의 회차'를 '화물 투어'로 바꾸면 무엇이 남는가

### 1.1 2021–2026 흐름

| 연구, 서지 및 원문 URL | 실제로 다룬 문제와 확인 수준 | 이전/비이전 |
|---|---|---|
| Yu Zhou, Qiang Meng, Ghim Ping Ong (2022), Transportation Research Part B 159, 49–75. https://doi.org/10.1016/j.trb.2022.03.002 ; https://www.sciencedirect.com/science/article/pii/S0191261522000443 | 싱가포르 171번 단일 노선을 사례로 회차 할당, 부분충전, 충전기 종류, 비선형 충전, 열화비용의 공동 최적화. 비선형·비볼록 혼합정수식을 두 MILP 근사로 풀고 유효부등식을 추가. 출판사 검색 색인의 초록 및 본문 일부 확인; 전체 직접 열람 not found. | 회차 사이 에너지 보충의 연결 구조 채택. 버스의 미리 정해진 회차와 단일 터미널 가정은 버린다. |
| Rito Brata Nath, Tarun Rambha, Maximilian Schiffer (2024), Transportation Research Part C 167, 104839. https://doi.org/10.1016/j.trc.2024.104839 ; https://www.sciencedirect.com/science/article/pii/S0968090X24003607 | 14개 실제 버스망을 대상으로 충전소 배치·차량 할당·충전시간의 순차/통합 모델 비교. 출판사 색인 결과의 운영비 14.1%, 총비용 4.1% 절감은 해당 계산 실험 비교값. 전체 본문 직접 접근 403. | 우리 판에서도 인프라 배치와 운영을 분리 실험하지 말고 상호작용 검증. 절감률 전이 금지. |
| Ziling Zeng, Tingsong Wang, Xiaobo Qu (2024), Transportation Research Part E 185, 103498. https://doi.org/10.1016/j.tre.2024.103498 ; https://www.sciencedirect.com/science/article/pii/S1366554524000899 | 도중 충전의 경쟁 수요·에너지 불확실성·시간대별 전력료를 MILP와 강건식으로 다룸(색인 초록/하이라이트, 전체 not found). | 불확실성에 대한 예약 여유의 실험. 공장 하역 대기와 차량 선택은 추가해야 함. |
| Yufan Yang, Yu Zhou, Qiang Meng, Bo Sun (2024), Journal of the Eastern Asia Society for Transportation Studies 15, 1824–1840. https://doi.org/10.11175/easts.15.1824 ; https://www.jstage.jst.go.jp/article/easts/15/0/15_1824/_article/-char/en | 중국 Taiyuan 차고지 사례, 시간대 전력료와 계통 제한 하 충전 시간 배치. 공식 초록 열람. | 계통 kW와 충전 포트 개수를 분리하고 전력료 저감과 출발 지연을 동시에 평가. |
| Zhixin Wang, Feifeng Zheng, Sadeque Hamdan, Oualid Jouini (2025; 온라인 2024), International Journal of Production Research 63(10), 3538–3563. https://doi.org/10.1080/00207543.2024.2424973 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2424973 | 충전 셋업 시간과 열화비용을 포함한 야간 충전. 체류시간을 포함하는 다중 순회판매원 모델과 그룹 유전 알고리즘. 출판사 색인에 운영비 4.48% 절감(기존 방법 대비) 보고. 실제 입력 데이터는 요청 필요, 직접 전체 본문 not found. | 트랙터 이동·포트 진입·접속·인증·분리·출차를 에너지 없는 셋업 구간으로 포함. 야간 전용 고정 스케줄 전이 금지. |
| Mingyu Kang, Bosung Lee, Younsoo Lee (2025), Mathematics 13(9), 1380. https://doi.org/10.3390/math13091380 ; https://www.mdpi.com/2227-7390/13/9/1380 | 한국 차고지 특성에 기반한 예제의 이중 포트·비상 충전·에너지 수요 불확실성을 budgeted robust MILP로 다룸. 15대, 5개 이중포트 충전기, 하루 22시간/5분 간격은 논문 실험 조건이지 우리 측 운영값이 아님. 색인 초록/일부 본문 확인; 직접 429. | 국내 사례의 구조는 유효. V2G 수익·매일 완충 가정 제외. |
| Zhouzuo Wang, Xinghua Hu, Jiahao Zhao, Fang Liu, Lanping Si (2026), Sustainable Energy, Grids and Networks 45, 102084. https://www.sciencedirect.com/science/article/pii/S2352467725004667 | 충전 불확실성에 대한 강건 계획과 구간선형 충전. 중국 단일 노선 2023-05-06~06-05 원자료 3,028회, 정제 2,887회. 초록·색인 본문 일부 확인, 직접 403; 논문의 실제 이익 향상 수치는 본 프로젝트에 적용하지 않음. | 2026년에도 시간창과 비선형 충전, 불확실성의 동시 모델링이 연구 대상임을 보여 준다. 표본의 적재·노선·고장 조건이 다르므로 효과 이식 금지. |

### 1.2 작업 연결의 그래프 — 차량의 타당성 라벨과 공유 달력의 분리

전기버스의 시간-공간 연결을 화물투어에 옮긴 본 설계안: 정차 이벤트 노드를 (location, earliest time, latest time, pickup/delivery state)로 만들고, 이동·서비스·대기·충전·트레일러 교체를 아크로 둔다. 후보 부분경로 라벨을 다음과 같이 정의한다.

$$
\ell=(v,r,L,i,t,E,\Theta,d,\mathcal R,\nu)
$$

$v$ 트랙터 ID, $r$ 결합 트레일러 ID, $L$ 실제 화물 및 미인도 집합(수량, 질량 kg, 부피 m³), $i$ 위치, $t$ 시각[h], $E$ 가용 팩 에너지[kWh], $\Theta$ 팩 온도[°C] 및 SOH(정의된 무차원 지표), $d$ 운전자 활동시간 벡터[h], $\mathcal R$ 예약 집합, $\nu$ 상태/달력 버전. $B$는 해당 팩의 가용 에너지[kWh], $s=E/B$는 그 에너지 좌표(표시 SOC가 에너지 비율이 아닐 때는 별도 $E(s)$ 보정). 예약은 미래의 계획, 실제 접속은 별도 상태이다.

부분경로의 우월성 pruning은 **같은 위치·화물 상태·미래 자원 약속·차량/트레일러 호환성·운전자 제약을 갖는** 라벨에서만 적용한다. 더 일찍 도착하고 에너지가 많은 라벨이 무조건 우월한 것은 아니다. 대기 보조부하, 팩 온도, 기존 포트 약속이 다르면 그 조건을 보존하지 않는다. 이는 본 모델의 조건부 규칙이며 보편 정리로 주장하지 않는다. 참고 연구: https://doi.org/10.1016/j.trb.2022.03.002 ; https://doi.org/10.1016/j.trc.2024.104839 .

공유 자원의 공동 판정용 축약 set-packing/assignment 식(본 보고서 구성):

$$
\min \sum_{v,p} C_{vp}y_{vp}+\sum_o c_o z_o,\qquad
\sum_p y_{vp}\le1,\qquad
\sum_{v,p} a_{ovp}y_{vp}+z_o=1
$$

$$
\sum_{v,p} b_{cvp,k}y_{vp}\le u_{c,k},\qquad
\sum_{v,p} p_{vp,k}^{AC}y_{vp}+P_{bg,k}\le P_{site,k}
$$

$y_{vp}$: 트랙터 $v$의 후보 계획 $p$ 선택 여부(0/1), $C_{vp}$ 비용[원 또는 판의 비용 단위]; $z_o$: 아직 할당하지 못한 작업 $o$ (0/1), $c_o$ 미할당 비용. $a_{ovp}=1$이면 작업을 완전히 수행하는 후보(분할 납품이면 수량 보존식으로 변경). $b_{cvp,k}=1$은 포트 $c$를 시간 셀 $k$에서 점유, $u_{c,k}=0/1$은 후보 신규 사용 가능 여부. 고장 중 차량이 물리적으로 연결되어 있는 경우 실제 달력의 고정 점유와 전력 0을 별도 처리하며 위 신규 예약식에서 이 점유를 빼야 한다. $p_{vp,k}^{AC}$는 후보의 AC 계통측 전력[kW], $P_{bg,k}$ 배경부하, $P_{site,k}$ 사이트 상한[kW]. 트레일러 및 도크에도 유사한 용량 제약을 적용하되 구간마다 소유권을 검사한다. 시간격자 선택은 계획 수준이고 최종 판정은 연속/하위 이벤트 수준으로 한다.

모든 후보는 납품·집하 선행성, 적재 물리, 시간창 및 구간 최소 SOC를 이미 통과해야 한다. 전력이 공동 최적화 중 변경되면 해당 후보의 SOC/시간을 다시 계산해야 한다. 고정된 후보 프로파일만으로 모든 전력 재배분을 설명할 수 없으므로 최적화와 독립 checker 사이 반복을 둔다. 출처 방향: https://doi.org/10.1016/j.trb.2022.03.002 ; https://doi.org/10.1016/j.trc.2024.104839 ; https://arxiv.org/abs/2012.02636 .

### 1.3 생산 스케줄링에서 가져올 셋업·비선점 제약

충전기의 일은 충전량(kWh) 하나로 표현할 수 없다. 접속·차량 이동·인증·분리도 시간과 위치를 차지한다. Wang 등(2025)의 셋업 문제를 TAKT에 옮긴 식(설계안):

$$
r_v=\max(a_v,t_{\rm compatible\ port\ free}),\quad
t_v^{plug}=r_v+\sigma_v^{in},\quad
t_v^{release}=t_v^{chargeend}+\sigma_v^{out}
$$

$a_v$ 실제 도착[h], $r_v$ 셋업 시작[h], $\sigma_v^{in/out}$ 진입 및 해제 시간[h]. 물리적으로 포트를 막는 시작점부터 release까지 점유한다. 진입에 별도 통로/베이 자원이 필요하면 따로 예약한다. 같은 포트의 A, B가 비선점 작업이면 $r_B\ge t_A^{release}$ 또는 역순이 성립한다. 전력의 일시 중지는 곧 물리적 포트 해제가 아니다. 충전 중 트레일러 교환, 운전자 교대, 하역은 실제 호환 가능한 별도 자원이 있을 때만 병행한다. 근거: https://doi.org/10.1080/00207543.2024.2424973 ; https://ev.caltech.edu/dataset .

현지 차고지의 실제 셋업/해제·트레일러 이동 시간 분포, 고장 시 자동 분리 가능성: not found. 기존 포트 충전 곡선 수치와 섞어 추정하지 않는다.

## 2. 제어공학·전력망: 지시전력, 실측전력, 예상출발, 실제출발을 폐루프로 연결

### 2.1 ACN(Adaptive Charging Network)의 실무 교훈

Zachary J. Lee, George Lee, Ted Lee, Cheng Jin, Rand Lee, Zhi Low, Daniel Chang, Christine Ortega, Steven H. Low (2021), IEEE Transactions on Smart Grid 12(5), 4339–4350. DOI https://doi.org/10.1109/TSG.2021.3074437 ; 저자 공개 전문 https://arxiv.org/abs/2012.02636 (Algorithm 1, Sections V–VI 열람). Caltech 캠퍼스에서의 시스템 경험을 바탕으로, 측정된 충전에너지와 남은 체류시간을 매 시점 갱신하고 이벤트 또는 주기마다 최적화를 다시 수행한다. 비이상적인 배터리 동작과 이산 제어값, 불평형 3상 전력 제약까지 처리한다. 논문의 운영 수익 3.4배는 해당 충전 업무/비용 모델에서 무제어 대비 결과이며 자동차 공장 납품비용의 수치 근거가 아니다.

Lee, Sunash Sharma, Daniel Johansson, Steven H. Low (2021), IEEE Transactions on Smart Grid 12(6), 5113–5123, ACN-Sim. DOI https://doi.org/10.1109/TSG.2021.3103156 ; 저자 공개 전문 https://arxiv.org/abs/2012.02809 (Section III-E 및 Figure 4 설명 열람). 시뮬레이터는 충전 세션, 예상 출차와 실제 출차, EVSE, 전력망, 배터리 반응을 모듈로 분리한다. 단순 배터리와 두 구간 충전 근사를 비교하고 실제 자료에서 두 단계 근사로 놓치는 double-tail도 제시한다. 공개 도구 https://ev.caltech.edu/simulator.html ; https://github.com/zach401/acnportal . 승용/직장 충전의 수용전류 곡선은 대형 DC 충전의 검증값이 아니다.

TAKT 전이: 경로 배차기는 '필요 에너지, 출발 마감, 예상 도착, 허용 포트, 실제 SOC, 우선순위'를 제출한다. 충전 제어기는 '예정 세션, 최대 공급 가능 에너지, 실제 공급량, 예상 해제시각, 상태 버전'을 돌려준다. 도착·적재 완료·고장·전력 저감·충전 수용전력 변화 때 기존 배차안을 다시 확인한다.

### 2.2 제안 MPC 상태와 시간 단위

$k$ 시각 셀, $\Delta h=1/120$ h(30초 시뮬레이터 틱). 계산량에 따라 상위 계획 셀은 더 크게 설정할 수 있으나 실제 물리는 30초/하위 사건으로 적분한다. $P^{cmd}_{v,k}$는 명령 DC kW, $P^{act}_{v,k}$ 실측/실현 DC kW, $A_v(s,T,SOH)$ BMS 수용전력[kW], $x_{vc,k}$ 점유(0/1), $u_{c,k}$ 사용 가능(0/1), $D_{v,k}$ 배터리에서 빠지는 주행/정차 순에너지[kWh/셀, 회생을 빼서 정의]이다. 충전 중 차량 보조부하를 $D$에 한 번만 넣는 경계를 택한다.

$$
0\le P^{act}_{vc,k}\le x_{vc,k}u_{c,k}
\min(P^{cmd}_{vc,k},P_c^{DC},A_v(s_{v,k},T_{v,k},SOH_v))
$$
$$
E_{v,k+1}=E_{v,k}+\Delta h\,\eta_{b,v,k}\sum_cP^{act}_{vc,k}-D_{v,k}
$$
$$
\sum_v x_{vc,k}\le1,\quad \sum_c x_{vc,k}\le1,\quad
P_{bg,k}+\sum_{v,c}P^{act}_{vc,k}/\eta_{EVSE,c,k}\le P_{site,k}
$$

효율 $\eta_b$ DC→저장, $\eta_{EVSE}$ AC→DC, 각각 무차원 0–1 범위의 양수. 충전기 자체 고정부하가 $P_{bg}$에 포함되지 않으면 별도 더한다. 배터리에서 나오는 부하를 충전 효율에 이미 포함시켰다면 재차 $D$로 차감하지 않는다. 공유 DC 캐비닛 별 합전력 상한도 따로 둔다. $E_{v,k}$는 가용 영역[kWh], BMS 상·하한 및 예비 $E_{res,v}$를 모든 시각에 검사한다. $E$ 수치 clipping으로 위반을 숨기지 않는다. 위 식은 ACN 구조를 DC 트럭에 맞춰 재구성한 수학적 제안이지 ACN 원문의 AC 전류식을 그대로 복제한 것이 아니다. 근거 https://arxiv.org/abs/2012.02636 ; https://arxiv.org/abs/2012.02809 .

출발 계약 $j$의 요구 에너지 $E^{req}_{v,j}$는 단순 다음 구간 끝의 SOC가 아니라 다음 **신뢰할 수 있는 충전 가능 시점까지의 최대 누적 순소비**와 예비량이다.

$$
E^{req}_{v,j}=E_{res,v}+\max_{0\le n\le J}\sum_{i=1}^{n}D_i
$$

$D_i$는 계획 접두 구간의 소비[kWh], 회생 시 음수; 서비스/대기 부하 포함. 최대값은 $n=0$의 0도 포함. 단, 회생은 팩 headroom/온도/BMS에 의존하므로 $D_i$가 상태와 독립인 경우에만 바로 쓸 수 있다. 상태 의존이면 초기 $E$ 후보마다 순방향 실행하여 가장 낮은 타당 초기 에너지를 찾는다(단조성을 확인한 경우 이분 탐색). BMS 상한보다 요구량이 크면 그 경로는 기각하거나 중간에 충전 가능한 구간을 새로 만들고 다시 검사한다. 실제 트레일러와 화물의 질량, 공력, 보조부하 입력은 각 정차 후 갱신한다. 기본 주행식의 근거는 기존 보고서의 https://doi.org/10.4271/2015-01-0973 ; 이 절의 접두 및 재계획 구조는 본 설계다.

계획시각 $t$에서 향후 $K$셀의 후보를 풀고 첫 실행 동작만 적용한다. 실제 이벤트가 들어올 때 $E$, 예상 ETA, 점유 달력, 작업별 가치를 업데이트한다. 계획에 사용한 미래 정보는 생성시각까지 알려진 데이터만 허용한다. 미래 실제 도착·고장 시간을 미리 읽은 최적화 결과는 offline oracle/상한용으로 분리한다. 최적화가 시간 내 종료하지 못했을 때 마지막 안전 인증 계획 유지/불가능 시 안전 대기·대체 트랙터/재예약을 선택한다. 무리한 reserve 위반을 허용하는 fallback은 금지한다. 참고: https://arxiv.org/abs/2012.02636 .

### 2.3 빠른 필요조건: 마감까지 공급할 수 있는 에너지의 상한

전력 최적화를 부르기 전에 시간구간 에너지 용량 검사를 한다. $W=[a,b)$ 구간[h], $\mathcal J(W)$는 도착 가능시각·최종 출발시각이 모두 $W$ 안에 있어 해당 기간에 충전해야만 하는 요청. $e_j^{min}$은 보장해야 하는 최소 저장 에너지[kWh]. $C_{DC}(t)$는 사이트·포트·공용 모듈·정상 상태에서 공급 가능한 DC 전력의 낙관적 상계[kW]. 효율 상계 $\overline\eta\le1$을 사용하면

$$
\sum_{j\in\mathcal J(W)}e_j^{min}\le\int_W \overline\eta\,C_{DC}(t)\,dt .
$$

위반하면 반드시 불가능. 만족해도 개별 수용곡선·접속 셋업·포트 호환성·비선점·실제 도착 때문에 충분하지 않다. $C_{DC}$를 과소 계산하면 기각이 잘못될 수 있으므로 증명용 상계와 보수적 계획 전력을 구분한다. 또한 포트 하나만 가능한 요청 집합은 해당 포트의 구간별 가용시간과 비교한다. 이 필터는 위 ACN의 제약 구조 및 버스 스케줄링에서 유도한 필요조건이며 최적성 주장이 아니다. https://arxiv.org/abs/2012.02636 ; https://doi.org/10.1016/j.trb.2022.03.002 .

마감 기준 가용여유(laxity)의 본 설계:

$$
L_j=d_j-t-\widehat{w}_j-\sigma_j^{in}-\widehat{\tau}_j(s,E^{req},T)-\sigma_j^{out}
$$

$d_j$ 목표 출발시각[h], $\widehat w_j$ 예상 큐 시간[h], $\widehat\tau_j$ 비선형 충전 필요시간[h]. 음수이면 현 계획 기준 출발 실패 위험. ACN 연구는 EDF, least-laxity-first, round robin과 제어 알고리즘을 비교한다(https://arxiv.org/abs/2012.02636 , Section VI-C). TAKT에서는 FCFS, EDF, 최소 여유, 물류 손실 기반 우선순위, MPC를 같은 외생사건으로 평가한다. 최소 SOC 차량 무조건 우선, 충전량 큰 차량 무조건 후순위 같은 정책은 입증되지 않았다.

## 3. 배터리 제어와 항공: 비선형 곡선의 안전한 축약, 시간 가치, 고장 시 회전율

### 3.1 PyBaMM를 외부 참조 계산기로 사용하는 방법

Valentin Sulzer, Scott G. Marquis, Robert Timms, Martin Robinson, S. Jon Chapman (2021), Journal of Open Research Software 9(1), 14. https://doi.org/10.5334/jors.309 ; Oxford 프로젝트 https://www.rse.ox.ac.uk/pybamm ; 소스 https://github.com/pybamm-team/PyBaMM . 공식 프로젝트 및 논문 메타데이터 확인. 물리 기반 배터리 모델과 수치해석을 비교할 수 있는 공개 라이브러리이다. Nambisan, Saha, Khanra (2021), Journal of Energy Storage 42, 102918, https://doi.org/10.1016/j.est.2021.102918 ; https://www.sciencedirect.com/science/article/pii/S2352152X21006320 는 실시간 온도·충전제약 최적제어를 셀 수준에서 다룬다(출판사 색인 초록 확인).

TAKT에 추천하는 방식은 모든 차량에 매 틱 전기화학 모델을 실행하는 것이 아니라, 차종별 실험과 외부 모델에서 구한 **보수적 수용전력 하한 및 예측 중앙값**을 버전된 테이블로 만드는 것이다. 셀 모델의 단순 등가회로 형태(본 보고서 물리 예시, 팩 실측 계수 미확정):

$$
V=U_{oc}(s,T)+I R_0(s,T)+V_p,\quad
\frac{dV_p}{dt_s}=-\frac{V_p}{R_p C_p}+\frac{I}{C_p},\quad
\frac{dq}{dt_s}=\eta_q I/3600
$$
$$
C_{th}\frac{dT}{dt_s}=I^2R_0+\dot Q_{other}-hA(T-T_a),\qquad
P_{DC}=VI/1000 .
$$

$t_s$ 초, 충전 전류 $I$[A] 양수, $V,U_{oc},V_p$[V], $R_0,R_p$[Ω], $C_p$[F], $q$[Ah], $\eta_q$ 쿨롱효율, $C_{th}$[J/K], $\dot Q_{other}$[W] 기타 발열(분극/가역열 등), $hA$[W/K], $T_a$ 외기. $q/Q$는 전하 SOC이며 에너지 SOC와 구분한다. 전압, 온도, BMS 전류, 충전기 전력 및 전압-전류 호환 조건을 만족시키는 전류만 허용. $VI$는 전기 입력이지 그대로 저장 에너지가 아니다. 위 식은 개념 모델이며 화학·열화·충전 안전성을 보장하는 BMS 대체물이 아니다. 외부 모델과 계측이 없어 팩의 $U_{oc}$, $R$, 열용량, 냉각 제어, 전류 한도, 온도별 reserve, 열화계수는 not found.

실행 곡선을 보수적으로 축약하려면, 순저장 전력 $p(s,T)$[kW]가 양수이고 같은 조건에서 단조/고정 상태인 구간에서 $s$의 에너지 함수 $E(s)$[kWh]에 대해

$$
\tau(s_0,s_1)=\int_{s_0}^{s_1}\frac{E'(s)}{p(s,T)}\,ds .
$$

SOC 셀 $[s_i,s_{i+1}]$에서 실제 조건을 포함하는 $0<p_i^-\le p(s,T)\le p_i^+$를 검증했다면

$$
\sum_i \Delta E_i/p_i^+ \le \tau \le \sum_i \Delta E_i/p_i^- .
$$

$\Delta E_i$는 실제로 지나가는 해당 셀의 에너지 증가[kWh]. 시간[h]. $p_i^-=0$이면 유한 상한을 증명할 수 없으므로 해당 조건의 보장 완료시간은 unknown/infeasible로 표시한다. 팩 온도·사이트 공유가 시간에 따라 변하면 상태별 하한을 포함하는 보수적 집합 또는 시간 단계 시뮬레이션으로 바꾼다. 정격 kW로 $\Delta E/P$만 계산하면 상한이 아니라 대개 낙관적 하한 후보에 불과하다. 근거 방향: https://arxiv.org/abs/2012.02809 ; https://doi.org/10.1016/j.trb.2022.03.002 ; https://doi.org/10.5334/jors.309 .

권고는 BMS 모델/실측에서 허용된 영역 안에서만 보간하고 외삽 금지, 독립 측정으로 보수 하한을 인증하는 것이다. 공개 셀 데이터/모델이 곧 대형 팩의 온도별 충전 승인 지도가 되는 것은 아니다. 해당 팩의 충전 시계열과 BMS 허용전류가 없는 경우 현장 캘리브레이션 not found로 유지한다.

### 3.2 항공의 회전율: 부분충전이 차량 수를 바꾸는 조건

Shangqing Cao, Xuan Jiang, Vishwanath Bulusu, Anjan Chakrabarty, Mark Hansen, Emin Onat, Raja Sengupta, Bo Zou (2024), OSF preprint, Integrating Flight and Charging Schedules in Urban Air Mobility. https://doi.org/10.31219/osf.io/3rgjw ; UC Berkeley 연구소 공식 소개 https://its.berkeley.edu/publications/integrating-flight-and-charging-schedules-urban-air-mobility (직접 열람). 두 vertiport 모델에서 피크에는 낮은 목표 SOC, 비피크에는 높은 목표 SOC가 비선형 충전 때문에 필요 차량 수 감소에 도움이 된다고 보고. 아직 인프라 제한 통합을 후속 과제로 둔 preprint이며, 공유 충전기 문제를 해결했다는 근거로 사용하지 않는다.

이전 아이디어: 목표 충전량은 고정 80%/100% 대신 다음 임무와 전력 가용성에 따라 결정한다. TAKT의 다른 차량을 대신 보내는 옵션(트랙터 교환)은 항공의 회전계획과 유사한 자원 재배정 문제이나, 적재 형상·트레일러 위치·운전자 근무·예비 SOC는 독립적으로 유지해야 한다. 항공기의 안전 reserve, 비행 에너지 및 시간 분포를 도로에 적용하지 않는다. 항공 preprint에서 전력 제한과 차량 보유의 동시 검증을 직접 확보한 근거: not found.

## 4. 관측 데이터: 실제 에너지와 실제 운행을 다른 층으로 가져온다

### 4.1 독일 DT-CARGO — 우리 유럽 공장망에 추가할 공개 정차·운행 기준

Georg Balke, Lennart Adenaw (2023), Data in Brief 48, 109246, https://doi.org/10.1016/j.dib.2023.109246 ; 공개 논문 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; 공개 v1 https://zenodo.org/records/7599687 . 논문 Tables 2–4, Sections 2.4–2.6을 확인. 독일 4개 업체 54대 N3급 트럭의 GPS 기록, 약 126만 km, 수집기간 2021-09-07~2022-04-11(논문은 약 7개월; Zenodo 설명은 12개월이라고 적어 수집기간 서술이 불일치한다. 날짜는 논문을 채택). 논문 분포의 일부 통계는 1km 이하 기록을 제외한다. 101,826개 기록 중 82,024개가 그 짧은 기록으로 대부분 구내 이동·주차 관련이다. 따라서 짧은 트랙을 무조건 버리면 구내 이동과 충전기/도크 접근의 검증 목적에는 편향이 생길 수 있다.

| 관측 항목 | 원 논문의 보고값 및 분모 | 우리 판 사용 |
|---|---|---|
| 주행시간 분포 | 1km 초과 track의 시간 모드가 대체로 1h 미만; fleet 2와 4의 중앙값 각각 0.51h, 1.31h | 일률적인 1회 운행 시간을 쓰지 않고 업체/차군별 분포 재생 |
| 거리 분포 | 1km 초과 track, fleet 2와 4 중앙값 4.4km 및 73.1km | 배송/간선 군집을 분리 |
| 휴지시간 | 위치 유형별 밀도, 주된 구간 2h 미만과 6–20h; 휴게소/서비스 구역에서 30·45분 국소 peak | 짧은 대기 vs 장시간 휴식의 혼합 분포; 충전 가능성은 별도 |
| 장시간 정차 | 여러 위치 유형에서 9·11h peak, home base에서 상대 밀도 최고가 약 14h | 차고지 우선 충전의 시간창 prior이지 모든 정차가 충전 가능하다는 뜻이 아님 |
| 차량 물리 | fleet.csv의 gross_vehicle_weight, total_mass_with_trailer는 GVWR/GCWR 정격[kg], axle_class는 축 분류 | 실제 적재 질량·축하중이 아니므로 화물 질량 입력으로 사용 금지 |

위 표 전체 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; 이 표의 peak는 최빈 밀도 위치이지 백분위수/평균이 아니다. 원시 ZIP을 본 조사에서 다운로드·재계산하지 않았으므로 새로운 P50/P90 dwell 계산은 not found. Table 1의 장거리 track 합계와 전체 트럭 모집 대수는 분석 필터가 다를 수 있어 별도 저장한다.

주행 파일은 속도[m/s]·epoch[s]·정밀도, tracks.csv는 vehicle_id, tour_id, start/stop time, distance[m], track_gap[m], signal loss, home_base 및 산업/휴게 장소 유형, 위치 군집 cid를 가진다. 익명 GPS 자료이므로 실제 개별 화물의 ID·질량, 정확한 도크와 충전 포트, BEV 에너지 측정값을 제공한다고 가정하면 안 된다. 출처: 위 논문 Tables 2–4.

추천 ETL(제안): 동일 차량의 연속 track 간 $\Delta t^{gap}_j=t^{start}_{j+1}-t^{stop}_j$ [h]를 계산하되 음수·데이터 중단·상태 미분류는 unknown, 포트 접근 가능 정차는 location label 및 공간/사업장 조건으로 별도 부여한다. 달력 밖 기록 간격을 전부 주차 또는 충전으로 간주하지 않는다. 정차 시간창에서 30초 모의실험용 값을 만들 때 고해상도 속도 원본은 에너지 계산에 유지한다. 시간대는 메타데이터 기준 일관 변환. 트레일러/화물·SOC·충전 프로파일은 독립 source의 시뮬레이션 층으로 생성하고 measured로 표시하지 않는다.

### 4.2 2026년 후속: 150대 N3 운행을 이용한 전동화 가능성 모의실험

Anna Paper, Georg Balke, Philip Rosborough, Marcel Brödel, Niclas Klein, Tom Winkler, Markus Lienkamp (2026), eTransportation 29, 100616. https://doi.org/10.1016/j.etran.2026.100616 ; https://www.sciencedirect.com/science/article/pii/S2590116826000743 . 출판사 색인상 2026년 9월 게재, 6개 독일 물류업체의 150대 N3 디젤트럭 GPS(1/10 Hz), 215만 km, 44,386h의 기반자료. tour 중앙값 80km, 전형적 fleet의 75% tour 219km 미만. 관측된 것은 주행/정차이고 SOC와 충전전력은 종방향 모형의 시뮬레이션 결과다. 출판사 직접 열기는 403, 전체 본문 not found. 저자 기관 소스 저장소는 열어 확인: https://github.com/TUMFTM/truck_fleet_electrification ; 공개 v2 자료 https://zenodo.org/records/16411298 ; https://doi.org/10.5281/zenodo.16411298 . Zenodo v2 설명에 남은 v1의 54대/126만 km 문구와 2026 논문의 150대/215만 km 범위를 혼동하지 않는다. 확대 범위를 원시 ZIP에서 재검산: not found.

코드 README에 GPS 기반 tour reconstruction, sequential_analysis.py의 SOC/충전 로직, load_profile.py, payload ±20% 및 aux ±2kW 민감도 분석이 명시된다. 이 ± 범위는 연구팀의 시나리오 설계이며, 운송 중 자연 발생 분포의 추정값이 아니다. README는 manuscript under review라는 구버전 BibTeX를 갖고 있어 학술 출판은 출판사 메타데이터를 사용한다. 소스 https://github.com/TUMFTM/truck_fleet_electrification . 구현 파일을 실행하거나 2026 연구의 모든 수치를 검산하지 않았다.

핵심 이전: 같은 속도-정차 이력을 여러 트랙터·트레일러·화물 조합에 재생할 수 있는 유럽 비교 데이터 및 외부 모델 후보다. 각 논문의 SOC 결과를 관측치로 대체하지 말고 실제 트럭의 독립 실측 검증을 따로 수행한다. 데이터가 2021년대 디젤 운행 패턴에서 나온 경우 전기화 후 운행/차량교체 전략이 달라질 수 있다. 소스: https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://doi.org/10.1016/j.etran.2026.100616 .

### 4.3 다른 차군·기후·에너지의 실측/추정 결과

| 원출처(저자, 연도, 기관/학술지) | 관측 또는 계산 결과 및 경계 | 제한과 가져올 것 |
|---|---|---|
| Matthew Jeffers, Leslie Eudy, Erik Bigelow, Greg Olberding, Amy Posner (2022), NREL/TP-5400-83038, Table ES-1 및 Table 4, 8. https://doi.org/10.2172/1887443 ; https://afdc.energy.gov/files/u/publication/duluth_transit_authority_beb_evaluation.pdf?bc23328e3d= | 미국 Duluth BEB 7대, 전기만 2.32 kWh/mi(보고서 환산 1.44 kWh/km), 보조 디젤 난방 연료 포함 등가 2.64 kWh/mi(1.64 kWh/km). 전기값은 충전기에서 공급된 전기 기준. | 추운 지역 대중교통 차량. 실차 배터리 단자 에너지율로 그대로 쓰지 말고, 난방 전원 및 계측 경계를 분리하는 대조 사례로 사용. |
| Jinhua Ji, Yiming Bie, Ziling Zeng, Linhong Wang (2022), Communications in Transportation Research 2, 100069. https://doi.org/10.1016/j.commtr.2022.100069 ; https://research.chalmers.se/publication/533552/file/533552_Fulltext.pdf | 중국 Jilin 31대 BEB, 14개월, 외기 −27~35°C. 실측 회차에 대한 모델의 전체 MAPE 12.108%, 냉방 12.284%, 난방 15.538%; Table 8 및 식 12. | 온도와 난방시간을 따로 모형화하고 조건별 오차 분포를 검증. 버스 탑승객·문 개방과 적재 화물의 차이. 수치는 트럭 오차 기준이 아님. |
| Yichao Gao, Yongxing Wang, Qiuyue Sai (2025), Digital Transportation and Safety 4(3), 207–214. https://doi.org/10.48130/dts-0025-0020 ; https://www.maxapress.com/article/doi/10.48130/dts-0025-0020 | 동일 규격 BET 10대, LFP 약 82.5kWh, 적재 0, 주로 평탄 도로. 원시 471,102행, 정제·추출 273,202점/118 방전 과정. 연구 모델에서 경제속도 52.02km/h. | 공차·작은 팩·평탄 경로에서 얻은 속도 연구값을 N3 적재 조합의 속도/에너지율에 직접 넣지 않는다. 이상 SOC·누락 보정은 원자료와 플래그 보존 필요. |
| Pei Zhao, Shaojun Zhang, Paolo Santi et al. (2024), Nature Energy 9, 1427–1437. https://doi.org/10.1038/s41560-024-01602-x ; https://www.nature.com/articles/s41560-024-01602-x | 중국 전기트럭 61,598대의 1년 운영기록 기반 분석. 연구 정의에서 디젤과 1:1 대체 가능한 전기 배송 트럭 23%, 세미트레일러 유형 30%; 운송수요 맞춤 계산은 각각 평균 3.8/3.6대. | 기술적으로 주행 가능하더라도 fleet 활용률이 다를 수 있다는 경고. 배터리·시대·운행 패턴·운송 수요 가정에 따라 달라지며 TAKT의 트럭 수 승수로 사용 금지. |

MAPE의 정의: $100n^{-1}\sum_{j=1}^n|\widehat E_j-E_j|/|E_j|$ [%], 분모가 0인 관측은 MAPE 대신 MAE와 별도 개수로 보고. $n$은 유효 회차 수, $E_j$ 실측[kWh/회차], $\hat E_j$ 예측. Ji 논문의 정의 및 결과 https://research.chalmers.se/publication/533552/file/533552_Fulltext.pdf . 모델 오차가 작다고 안전한 경로라는 결론은 성립하지 않으며, 특히 작은 에너지 구간의 백분율 오차를 단독 인증 지표로 쓰지 않는다(판정 설계).

### 4.4 트랙터·트레일러·화물의 에너지 기여 구분: 인과 추정과 회계 분해를 구별

기존 보고서의 반사실적 차분을 확장한 제안. 상세 물리 모델에서 입력 그룹 $T$=트랙터 형상/구동계, $R$=트레일러 형상/공차, $L$=화물 질량/배치, $Z$=고정한 속도·기후·정차·경사·운전자. $F(T,R,L;Z)$는 순배터리 사용량[kWh]. 동일 $Z$에서 가능한 구성만 비교한다. $F(T,R,L)-F(T,R,0)$는 해당 트랙터·트레일러 조건의 화물 추가효과이지 모든 조합에 공통인 화물 계수가 아니다.

예: 두 트레일러 A/B와 적재 0/같은 화물량 $l$이 모두 물리적으로 가능하면
$$
I_{R,L}=[F(T,R_B,l)-F(T,R_B,0)]-[F(T,R_A,l)-F(T,R_A,0)]
$$
로 상호작용[kWh]을 추정한다. $I$가 0이 아니면 독립 상수 기여도를 더한 모형은 그 운행 조건에 대해 틀릴 수 있다. 실측 쌍이 없으면 counterfactual simulated로 표시한다. N3의 GVWR/GCWR과 실제 화물 중량을 혼동하지 않으며, 주행·대기·충전 중 배터리별 보조부하 원장을 각각 기록한다. DT-CARGO의 axle_class/정격 정보와 Paper 등의 민감도 코드가 이런 설계의 출발점이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://github.com/TUMFTM/truck_fleet_electrification . 모든 구성이 동일 차량·날씨·속도·팩으로 측정된 공개 paired dataset: not found.

## 5. 공개 라이브러리의 역할과 이전 경계

세 시드 페이지는 재확인하였다. 아래 추가 데이터는 기존 보고서의 NLR 미국 차고지 CSV 이외의 독립 비교 자료이다. 파일 다운로드 가능성과 실제 전체 데이터 읽기 및 모델 실행을 구분한다.

| 자료 / 접근 URL | 무엇을 얻는가 | 무엇을 얻지 못하는가 / 사용 |
|---|---|---|
| Fleet DNA (NLR) https://www.nlr.gov/transportation/fleettest-fleet-dna | 차군/업무별 운행 요약, 예를 들어 Class 3–7 delivery truck 36대 553 운행일, Class 7–8 transit bus 19대 472 운행일 | 차군 요약이지 모두 전기차 SOC/충전 세션인 것이 아님. prior·스트레스 사이클 선정 |
| DriveCAT (NLR) https://www.nlr.gov/transportation/drive-cycle-tool | 시험 및 실제 운행 기반 고해상도 속도 사이클 다운로드; 예를 들어 Port Drayage Creep Queue 22.18분/0.26mi, Metro Highway 52.83분/26.66mi | 거리 차이만으로 부하 계산 불가; 구내 저속 대기와 고속 주행의 분리 검증 |
| Bruchon, Borlaug, Liu, Jonas, Sun, Le, Wood (2024), NLR #231 https://data.nlr.gov/submissions/231 ; https://doi.org/10.2172/2319200 | 차고지 중심 중대형차의 전국 집계 주행거리·체류시간·정규화 충전부하. 카탈로그 2026-05-22 업데이트 표기, XLSX version 2는 2024-12-18 | 실제 vehicle-day 시계열/충전기 고장 로그가 아님. 전국 분포와 지역 데이터 외삽 검사. 이번 XLSX 원자료 계산 not found |
| Balke·Adenaw DT-CARGO 2023 및 2025 v2 https://zenodo.org/records/7599687 ; https://zenodo.org/records/16411298 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ | 익명 독일 운행/트랙·정차 메타데이터 및 차량 정격. 논문 본문 열람, v1 카탈로그 열람; v2 직접 429, 색인/저자 저장소로 확인 | 에너지·실중량·충전 실패 관측은 없음. ZIP 전체 처리 not found |
| Paper et al. 2026 연구 코드 https://github.com/TUMFTM/truck_fleet_electrification | 외부 에너지 시뮬레이션 및 부하 프로파일의 비교 구현; README 열람 | 실행하지 않았으며 그 SOC는 모의값. 원본 코드를 곧바로 운영 안전 판정기로 채택하지 않음 |
| Caltech ACN-Data https://ev.caltech.edu/dataset ; ACN-Sim https://ev.caltech.edu/simulator.html | 충전 세션 connectionTime, disconnectTime, doneChargingTime(마지막 비영전류), measured chargingCurrent와 pilotSignal, kWhDelivered, 사용자 requestedDeparture, kWhRequested, modifiedAt. API/JSON 접근(등록/API key 절차 안내) | 포트 연결 전에 기다린 큐, 화물, 트럭용 DC 수용전력/실제 팩 SOC는 해당 필드에 없음. 실제 포트 유휴 접속, ETA 예측 오차, 명령-실측 차이의 형식 검증에 사용. 원시 API 레코드 다운로드 not found |
| Zhao 등 2024 source data https://www.nature.com/articles/s41560-024-01602-x ; https://doi.org/10.6084/m9.figshare.24421210 | 논문 Figure 1의 일 주행거리 percentile/연간 trip percentile 등 공개 source data, Figshare LCA/TCO 자료 | 원시 개인/차량일 전체, 코드 공개 다운로드는 not found(논문은 상세자료/코드 요청 가능). 예약 시계열로 재생 금지 |
| PyBaMM 2021 https://github.com/pybamm-team/PyBaMM ; https://doi.org/10.5334/jors.309 | 외부 배터리 모델 및 셀 실험 프로토콜 비교용 | 현지 트럭 팩 BMS map/열화/온도 파라미터 없음; 모델 코드 실행 not found |

새 라이브러리에는 독립적인 source_id, version, 데이터 경계, measured/derived/simulated/synthetic, 관측 차군/지역/온도/배터리/질량 정보와 결측률을 명시한다. 서로 다른 데이터의 차량 ID를 연결할 수 없으면 실제 동일 차량 자료처럼 조인하지 않는다. 차량별·기간별 분리로 평가 세트를 만들고 출처별 입력과 정답을 동결한다(권고). 

## 6. 통계·ML: 단일 평균 예측을 '경로 전체의 위험'으로 바꾸기

### 6.1 예측 잔차의 보수 상계

Isaac Gibbs, Emmanuel Candès (2021), NeurIPS 34, Adaptive Conformal Inference Under Distribution Shift, https://arxiv.org/abs/2106.00170 ; https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html . 2024 후속: Gibbs, Candès, Journal of Machine Learning Research 25(162), 1–36, https://www.jmlr.org/beta/papers/v25/22-1218.html . 2021 저자 전문 및 2024 저널 초록 열람. 기존 학습 분포가 이동할 때 순차 예측구간 보정, 후속은 변화 속도에 맞춰 보정 강도 조절을 제안한다. 보장의 대상은 논문 가정과 정의 하 장기 또는 국소 시간 구간의 coverage/regret이며, 특정 트럭·폭설일·개별 경로의 안전을 보장한다는 결과가 아니다.

우리 적용(제안): 양의 소비/시간 초과 잔차 $r_j=Y_j-\widehat Y_j$를 보정 자료에 만들고, 차량 클래스/기후/운행 유형별 표본이 충분할 때 분할한다. iid/교환가능한 별도 calibration sample이라는 전제 아래 단측 split-conformal 방식의 예:

$$
k_\alpha=\left\lceil(n+1)(1-\alpha)\right\rceil,\quad
U(x)=\widehat Y(x)+r_{(k_\alpha)} .
$$

$n$ calibration 운행일/구간의 독립 단위 수, $r_{(k)}$ 오름차순 잔차, $\alpha$ 허용 누락 비율(0–1), $Y$는 소비[kWh] 또는 시간[h]. $k>n$이면 유한 상계를 보장할 충분한 자료가 없으므로 $+\infty$/unknown 처리. 시계열 상관·정책 변경·기후 shift가 있으면 교환가능성을 가정하지 않으며 차량일/차고지 블록 및 별도 시기 검증으로 보고한다. ACI의 개념적 제어(원 논문의 업데이트와 동일 형태):
$$
\alpha_{t+1}=\alpha_t+\gamma(\alpha-e_t),\quad e_t=\mathbf1\{Y_t\notin C_t\}.
$$
$\gamma$ 적응 스텝, $C_t$ 예측구간, $e_t$ 오류 지표, $t$는 새로운 관측 완료 단위. 구현 시 극단 $\alpha_t$에서 구간 처리와 수치 경계를 명시. 관측이 들어오기 전에 학습에 미래 결과를 사용하지 않는다. 확률 상계를 충전 전력 안전 한도나 물리 reserve의 완화로 사용하지 않는다.

경로 내 접두 소비의 최대치 $M=\max_{j\le J}\sum_{i\le j}D_i$를 하나의 회차 관측으로 만들어 예측하면 구간별 오차 상관을 보존할 수 있다. 또는 각 구간의 위반 사건 $A_j$에 대해
$$
\Pr(\cup_j A_j)\le\sum_j\Pr(A_j)\le\sum_j\alpha_j
$$
의 union bound를 써서 route risk budget $\sum\alpha_j\le\alpha_{route}$를 맞출 수 있다. 독립성은 필요 없지만 각각의 확률 상계가 실제 해당 평가 모집단에서 성립해야 한다. 여러 구간에 95% marginal coverage를 얻었다고 경로 전체도 95%라고 할 수 없다. 이 식은 수학적 상계 유도 및 설계 제안이며 위 논문의 트럭 결과가 아니다. https://arxiv.org/abs/2106.00170 ; https://www.jmlr.org/beta/papers/v25/22-1218.html .

### 6.2 강건 최적화: 모든 구간의 최악값을 동시에 쌓지 말 것, 그러나 하드 제약은 유지

Kang·Lee·Lee (2025)와 Zeng·Wang·Qu (2024)의 불확실 에너지 스케줄 연구를 참고해 구성한 budgeted uncertainty(본 모델):

$$
D_i=\bar D_i+\widehat D_i z_i,\quad
0\le z_i\le1,\quad \sum_i z_i\le\Gamma .
$$

$\bar D_i$ 기준 순소비, $\widehat D_i\ge0$ 상방 편차[kWh], $z_i$ 무차원, $\Gamma$ 동시 불리한 변화 예산. 접두의 최대 소비를 이 불확실 집합 안에서 계산하고 reserve를 침범하는 후보를 제거한다. $z_i$를 구간별 독립 확률로 해석하지 않는다. 기상·교통·차고지 정전의 상관 구조를 시나리오로 추가할 수 있다. $\Gamma$가 작으면 낙관, 지나치게 크면 이용률 하락 가능성을 held-out으로 비교한다. 실측 없이 $\Gamma$의 '최적' 수치를 확정하지 않는다. 근거: https://doi.org/10.3390/math13091380 ; https://doi.org/10.1016/j.tre.2024.103498 .

계획 단계의 강건 조건(해당 집합에 대한 보장)과 실행 단계의 SOC 관측·하드 기각은 분리한다. 가용량·수용전력·충전기 큐 불확실성은 소비에 한 번 더 임의 margin을 곱하기보다 별도 상태로 둔다. 해당 차고지의 예측 잔차·조건부 coverage·폭설/고장 상관을 담은 공개 데이터와 최적 예산값: not found.

## 7. 경제학/운영관리: 충전기의 1분과 트랙터의 1시간은 동일 가치가 아니다

Zhao 등(2024)의 대체가능성 분석은 차량 활용률 차이 자체가 경제적 비교에 중요함을 보여 준다(https://doi.org/10.1038/s41560-024-01602-x). ACN은 비용·전력피크·에너지 전달 등의 서로 다른 목적을 갖는 충전 제어를 다룬다(https://arxiv.org/abs/2012.02636). 전기버스의 전력료 및 계통 제약 https://doi.org/10.11175/easts.15.1824 . 이를 사용한 TAKT 제안은 저렴한 충전시간만 찾는 것이 아니라 실제 작업의 미이행 비용과 트럭 가용시간의 변화까지 계산하는 것이다.

사이트의 연속 LP 완화 문제를 $V(P,N)$=최소 전체 비용[비용 단위]라 하자. $P$는 특정 기간의 사이트 전력[kW], $N$ 물리 포트 수[개]. LP 완화가 유효하고 해당 점에서 쌍대가격 $\lambda_k\ge0$[비용/kW]를 얻으면 $P_{site,k}$의 미소 증설에 대한 국소 비용 감소의 추정으로 쓸 수 있다. 물리 포트는 정수이므로 실제 한계가치는
$$
MV_N=V(P,N)-V(P,N+1)
$$
[비용/추가 포트]로 같은 시드에서 평가한다. $MV_P=(V(P,N)-V(P+\Delta P,N))/\Delta P$ [비용/kW]. 선택되는 운행·대기·배차가 바뀌면 비선형, 비매끄러운 값이므로 완화 dual을 보장된 이익으로 읽지 않는다. 전력 사용 비용은 AC 계통 에너지 기준
$$
C_e=\sum_k c_k\,P^{AC}_{site,k}\Delta h
$$
이며 $c_k$ [비용/kWh], $\Delta h$ [h]. 최대수요 요금이 실제 적용되는 경우에는 그 계약상의 시간평균 kW와 요금 기간을 따로 모형화한다. 임의의 30초 최고전력을 월 청구 수요전력으로 대체하지 않는다. 이 수식들은 본 프로젝트 비교 방법의 정의/유도이다. 현지 요금표·설비 비용·열화 비용·실제 물류 한계가치: not found.

충전 완료 목표를 비교하는 정책은 $C_{\rm line-stop}+C_{\rm tardiness}+C_{\rm vehicle}+C_e+C_{\rm other}$ 등 기존 장부의 경계에서 한다. 이미 시간 기반 임금/감가를 청구한다면 큐 시간을 두 번 비용화하지 않는다. 전력가격이 낮아도 마감 출차를 잃으면 손실이 발생할 수 있으므로 에너지 비용 최적화와 물류 비용 최적화를 대조군으로 둔다. 내부 지각 원장의 미완료 작지 누락 위험은 기존 보고서와 프로젝트 브리프의 잠정 사항이며 공개 자료 URL: not found. 안전/물리 통과 후 경제 비교를 진행하고, 유한 지평 끝의 배터리 잔량과 미완료 납품/충전 의무를 기록한다.

## 8. 신뢰성과 held-out 반증: 포트 uptime으로 트럭 가용시간을 대체하지 않는다

### 8.1 독립 실측의 교훈

Jeffers et al. (2022), NREL/TP-5400-83038, Table 4, Table ES-1, Charger Availability 절. https://doi.org/10.2172/1887443 ; https://afdc.energy.gov/files/u/publication/duluth_transit_authority_beb_evaluation.pdf?bc23328e3d= . 보고서 본문: 전기버스는 계획된 2,117 bus-days 중 아침 출차 준비 1,097일(51.8%), 디젤 2,906 중 2,570(88.4%). 비교기간은 서로 다르며 초기 실증 차량의 유지보수 문제를 포함. 충전기는 8대, 2019-05~2021-02 자료의 평균 가용률 95.3%, 일 최저 62.5%, 평가 종료 뒤에는 수주 동안 한 대만 가용해 BEB 운영에 차질이 있었다고 기록한다. 전체 버스 비가용을 충전기 탓으로 귀속하면 틀린다. 이 사례의 수치들은 버스/특정 충전 인프라의 관측값이며 현지 전기트럭 확률로 이전하지 않는다.

Tisura D. Gamage, Alan T. Jenn, Gil Tal (2024), Transportation Research Record 2678(11), https://doi.org/10.1177/03611981241244798 ; 공개 본문 https://journals.sagepub.com/doi/full/10.1177/03611981241244798 . 2019–2022년 캘리포니아 36개 corridor station/54개 DCFC의 충전 사건을 고유 방문으로 묶어 실패, 재시도, 중단을 측정한다. Brand B의 6,726 events는 5,761 visits로 묶이며 방문 성공 약 83%라는 사례를 제시한다(본문). 이벤트 성공률과 방문 성공률이 다른 지표이고, 방문 자체의 집계도 ID 가용성에 따라 불확실하다. 이 연구를 이용해 사설 트럭 차고지의 고장 확률을 고정하지 않는다.

Dustin Schell, Thanh Lopez (2026), California Energy Commission, CEC-600-2026-034, 2026-11-16 갱신. https://www.energy.ca.gov/publications/2026/results-field-tests-californias-electric-vehicle-charging-network-conducted . 검색 색인의 기관 초록에는 2024-01~2026-02 사이 플러그인 3,571회 및 추가 12,586 포트 관찰, DCFC operational rate 96.4%, successful charge attempt rate 94.0%를 보고한다. 직접 페이지는 cache miss, 본문/세부 분모 검증 not found. 장기 uptime을 계산할 연속데이터가 없다는 보고서 초록의 설명을 중요하게 취하고 수치 이전은 금지한다.

### 8.2 분모가 다른 세 계층의 지표

다음 지표는 본 연구 라이브러리의 제안(현장 기준은 위 출처). $T$ 평가시간[h], $N_c$ 포트 수, $u_c(t)$ 기술적으로 이용 가능 여부(0/1), $a_v(t)$ 실제 다음 작업 준비 여부(0/1), $N_v$ 트랙터 수. 기술적 사용 가능에 대한 제외시간을 허용할 경우 제외 사유·분모를 고정하고 별도 보고한다.

$$
A_{\rm port}=\frac{\sum_c\int_0^T u_c(t)\,dt}{N_cT},\quad
S_{\rm attempt}=\frac{\#\text{successful attempts}}{\#\text{attempts}},\quad
S_{\rm visit}=\frac{\#\text{visits reaching requested minimum before deadline}}{\#\text{visits}} .
$$

위 방문 성공은 TAKT의 엄격한 임무 충족 정의이지 Gamage 등의 successful visit와 정확히 같은 기준이라고 주장하지 않는다. 사용자 취소·재시도·미충전·마감 미달을 로그로 보존한다. 포트는 사용 가능하지만 점유 중일 수 있고 연결 상태에서도 공급전력 0이 가능하다.

$$
H_{\rm ready}=\sum_v\int_0^T a_v(t)\,dt,\quad
A_{\rm tractor}=\frac{H_{\rm ready}}{N_vT}.
$$

$H_{\rm ready}$ truck-h, $A_{\rm tractor}$ 무차원; $a_v=1$ 조건은 동일한 평가 대상 작업 집합에 대한 법규·트레일러·실제 에너지/시간/예약 타당성을 모두 충족하며 지금 출발 가능한 미할당 트랙터이다. 실제 작업 중인 시간을 'ready'에 중복 계산하지 않으며 생산적 작업 시간은 별도 $H_{\rm service}$로 표시한다. 계획 차량일/출발의 가용률도 별도:
$$
A_{\rm release}=\frac{\#\text{마감 시각까지 실제 출발 준비 완료한 예정 출발}}{\#\text{평가 기간의 전체 예정 출발}} .
$$
예정 출발을 취소해서 분모를 줄이는 정책을 허용하지 않는다. 미배정 주문/차량을 분모에서 누락하지 않음. Jeffers의 아침 출차 readiness 정의와 Gamage의 visit/attempt 구분이 설계 근거다. https://doi.org/10.2172/1887443 ; https://doi.org/10.1177/03611981241244798 .

### 8.3 독립 held-out 실행 설계

기존 X031 기본 반례보다 넓은 검증 절차(제안). 실제 replay는 이번 조사에서 실행하지 않았다.

1. **운행 자료 층**: Fleet DNA/DriveCAT, DT-CARGO의 차량/차고지/기간별 그룹을 분리. 예: 유럽 N3의 특정 차량·업체 또는 연속 운행일을 통째로 held-out. 속도·정차의 관측 기록은 보존. 공개 차량 ID로 실측 팩과 화물을 연결할 수 없으면 그 부분은 합성/모델 표기로 별도 시험한다.
2. **충전 자료 층**: Caltech ACN 기록으로 connection/done/disconnect, 명령 대비 실측전류, 사용자 ETA의 형식과 이벤트 시간 원장 검증. 대형 트럭 충전 곡선은 기존 보고서의 ANL 자료와 별도의 현지 BMS 실측으로 검증. ACN과 N3 궤적을 연결해 실제 EV 트럭 관측이라고 부르지 않음.
3. **학습·검산 분리**: 계수 추정(train), 보수 구간 설정(calibration), 최종 평가(test)를 차량·기간 블록으로 분리한다. 누락 구간, 저온, 고중량, 높은 SOC, 낮은 SOC, 포트고장을 별도 slice로 기록. 평가 자료의 미래 실제 도착/정차 길이는 replay checker만 읽고 의사결정 당시의 예측과 구별한다.
4. **장애 층**: 세션 중단, 케이블/통신 재시도, 전원 모듈 derate, 포트 점유 유지, 서비스 베이 봉쇄, 사이트 전체 정전, 연속 고장과 재기동을 이벤트로 주입한다. 공통 외생사건 ID를 동일 차량일·시간·물리 자원에 붙인다. 사건 난수는 정책의 호출 순서에 따라 바뀌지 않게 한다. 관측 고장 시간열이 없으면 합성 stress case이며 실제 발생률은 not found.
5. **비교 팔**: (A) 이전 일반 보고서의 비선형 유한포트 기준, (B) A+셋업·전력 명령/실현 피드백, (C) B+공동 배차/전력 MPC, (D) C+강건 소비/도착 구간 및 안전 재계획. 각 팔에 대해 모든 보존검사, false-feasible, reserve, truck-hours, 미출발 및 OTIF, 전체 비용을 같은 seed와 외생사건으로 비교. 시간 예산 초과의 대기/fallback도 기록.
6. **독립 checker**: 최적화기의 feasibility flag나 충전 완료 이벤트를 정답으로 재사용하지 않고 별도 구현에서 실제 SOC, 순간/누적 에너지, 모든 포트 점유, 고장 중 전력, 실제 출발과 적재 선행관계를 검사. 현재 틱에서 가능한 행동만 확정하고 다음 정차에서 다시 검사한다.

근거 방향 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://ev.caltech.edu/dataset ; https://arxiv.org/abs/2012.02636 ; https://doi.org/10.1177/03611981241244798 ; https://arxiv.org/abs/2106.00170 . 학습/평가 차량 수, 시드 수와 허용 차이는 프로젝트가 사전 등록해야 하며 표본이 없어서 이번 조사에서 최적 표본수 not found.

### 8.4 반증 판정식: 가용시간 과대예측·안전 위반

$$
m_{\rm SOC}=\min_{v,t}(E_v(t)-E_{\rm res,v}(t))\ {\rm [kWh]},\quad
F_{\rm feasible}=\frac{\#\text{계획 통과 후 실행에서 하드 위반한 후보}}{\#\text{계획 통과 후보}}
$$
하나의 결정적 재생에서 $m_{\rm SOC}<0$이면 그 실행계획 기각(사전 정한 수치 오차 제외). $F$ 분모 0이면 NA. reserve를 위반하지 않기 위해 출발을 취소한 경우 해당 요청의 미출발/수행 실패를 별도 집계.

동일 외생 사건 $r$에 대해
$$
D_r=\widehat H_{{\rm ready},r}-H_{{\rm ready},r}^{replay},\quad
\bar D=\frac1n\sum_rD_r,\quad
U_{1-\alpha}=\bar D+t_{1-\alpha,n-1}\frac{s_D}{\sqrt n}.
$$
$D_r$ truck-h, $s_D$ 독립 seed/운행일 짝 차이의 표본 표준편차, $n$ 독립 짝 수, $t$ Student-t 분위수. 정규성 또는 충분한 독립 블록 수 등 평균 구간 사용 조건을 확인하고 불충분하면 블록 bootstrap/원시 짝 값과 함께 보고. 사전 허용 과대오차 $\delta_H$[truck-h]에 대해 $U\le\delta_H$일 때만 과대예측 허용계약 통과로 본다. 하한이 $\delta_H$ 초과면 통계적으로 허용치 이상의 과대예측 지지, 중간이면 판정 보류. 시뮬레이션 틱을 독립 표본으로 세지 않는다. 실제 측정 기준에 합의한 $\delta_H$: not found. 위 식은 검정 계획이지 문헌의 특정 결과가 아니다.

추가로 $n$ 독립 운행일에서 hard failure가 0인 경우 이항 독립 동일 위험 가정 아래 실패 확률의 단측 정확 상한 $1-\alpha^{1/n}$. 예를 들어 설계 예시 $\alpha=0.05$일 때 $n=30$이면 약 9.5%, $n=300$이면 약 1.0%이다(수식 직접 계산/반올림, 실측값 아님). 이는 유한 replay로 실제 실패율 0을 입증할 수 없음을 보여 주며, 상관된 데이터에 독립 이항식을 적용하지 않는다. 데이터 shift의 별도 한계는 https://arxiv.org/abs/2106.00170 .

### 8.5 이번 관점에서 추가하는 결정적 합성 정답지

아래 수치는 **테스트 제작자가 지정한 상수**이며 실차 충전기나 차량의 권장 사양이 아니다. 독립 replay로 검증할 결과를 수식에서 유도했다. 출처 방향: ACN https://arxiv.org/abs/2012.02809 ; 버스 셋업 https://doi.org/10.1080/00207543.2024.2424973 ; 신뢰성 https://doi.org/10.2172/1887443 .

| ID | 합성 입력 | 필수 결과 |
|---|---|---|
| ADJ-T1 셋업과 taper | A/B 같은 포트, 각 요구 60kWh. 순저장 전력 앞 40kWh 120kW, 뒤 20kWh 40kW. 접속 셋업 5분, 분리 5분, 직렬, 0시 도착, 출발 마감 110분. | 차량당 실제 충전 20+30=50분, 점유 60분. 완료/해제 A=60, B=120분. 둘 다 가능이라는 결론 반증. 충전시간 50분만 합산하면 100분이라는 착시. |
| ADJ-T2 MPC 피드백 | 30분 동안 120kW를 명령, 실제 60kW 수용, 효율 1, 기타 부하 0. | 계획 +60kWh와 실제 +30kWh 구별. 미달 30kWh를 잔여 필요량에 반영; 후속 경로가 45kWh 추가 에너지 없이는 안 되는 상황이면 출발 기각. |
| ADJ-T3 기간 에너지 필요조건 | 2대가 같은 1h 창 안에 각각 저장 65kWh 필요. 사이트가 공급할 수 있는 DC 전력 상계 100kW, 효율 1, 대기 부하 없음. | 130kWh>100kWh, 포트 수가 두 개여도 불가능. 빠른 필터가 기각. |
| ADJ-T4 동일 uptime의 시간 위치 | 포트 한 개, 10h 평가, 1h 완전 중단, 한 대가 0시 도착하여 2h 연속 충전을 해야 2h에 출차 가능. 셋업 0, 중단 시 진행 일시정지. | 0.5–1.5h 고장이면 완료 3h로 마감 실패. 8–9h 고장이면 2h로 마감 통과. 두 경우 uptime 90% 동일. |
| ADJ-T5 예약의 버전 | 차고지 충전 계획 v1에서 A가 0–1h 예약. A의 도착이 0.5h로 늦어져 실제 필요 1h. B 예약 1–2h 및 마감 2h. 하나의 포트·셋업 0. | A 기존 배차안/예약은 무효; B와 함께 다시 풀거나 대체 트랙터 선택. A 먼저면 B 완료 2.5h. 그대로 두 개를 이행했다고 기록하면 반증. |
| ADJ-T6 비관측 날씨/하역 | 평가 구간 출발 에너지 90kWh, reserve 20, 계획 접두 최대 소비 60, 실제 75. | 실제 접두 최소 15kWh로 5kWh reserve 부족; 더 뒤의 회생이 있어도 기각. |
| ADJ-T7 가용시간 원장 | 3h horizon, 두 트랙터. 다음 작업 시작 없이 readiness만 측정. 예측 준비 완료 1h/1h, 실제 1h/2.5h. | 예측 4 truck-h, 실제 2.5 truck-h, 과대 1.5 truck-h. 상대 +60%. 포트 정상률과 무관한 독립 판정. |
| ADJ-T8 화물과 트랙터 교체 | 화물 적재 트레일러를 A에서 B로 교체, A는 충전 중/포트 점유, B는 접속되지 않음. 같은 트레일러의 위치와 질량은 보존. | B의 팩 에너지로 구간 재판정; A의 SOC/충전량/포트 점유는 A에 귀속. A/B 트럭 시간을 합칠 때 트레일러 시간을 더하지 않음. |

## 9. 채택 순서 및 자료 한계

1차: 비선형 충전기 원장에 셋업·command/actual·reservation_version 추가, 포트 장애 점유와 전력의 구분, 마감 에너지 필요조건, ADJ-T1~T8 checker. 2차: DT-CARGO 원시 파일 획득 및 트랙/체류 분포 재계산, ACN 형식의 실측 피드백과 독립 차량일 검증. 3차: rolling horizon 공동 배차 및 충전, 동일 시드에서 FCFS·EDF·least laxity·MPC 비교. 4차: 실제 현지 기후·적재·팩 계수 확보 및 통계 보정, 불확실성 예산, 자원 한계가치. 이는 우선순위 제안이지 기존 코드 수정 결과가 아니다.

자료 접근 한계: 기존 보고서와 프로젝트 브리프, NLR 시드 3개, DT-CARGO 공개 논문/카탈로그 v1, ACN 저자 전문/데이터 스키마, Gao 출판사 전문, Jeffers 및 Ji의 PDF 텍스트, Gamage 본문, JMLR 초록, Zhao 출판사 페이지 및 TUM 코드 README 등을 열어 확인하였다. Jeffers/Ji PDF 표 페이지 이미지 렌더는 cache miss로 실패하여 숫자는 파싱된 텍스트 표와 해당 문단을 대조했다. ScienceDirect 일부 논문과 MDPI/CEC/Zenodo v2는 직접 접속 403/429/cache miss가 있어 검색 색인의 출판사/기관 초록과 접근 가능한 저자/기관 페이지에 근거하고 본문 확인 실패를 명시했다. 추가 원시 ZIP, ACN API, #231 XLSX, PyBaMM, 외부 시뮬레이터, 실제 TAKT replay는 실행하지 않았다. 최신 문헌을 완전 망라했다거나 특정 알고리즘이 제품에서 성과를 냈다고 주장하지 않는다. 현지 팩별 곡선, 고장 시간 분포, reserve 정책, 배터리-적재-정차-충전기 동기화 공개 관측, 실제 truck-hour 개선폭은 not found.

## 10. 최종 매핑 — 이웃 분야·최근 동향이 우리 문제를 어떻게 바꾸는가

| 변경 사항 | 채택 판단 | 근거 URL |
|---|---|---|
| A01. 단일 투어 최적화에서 차량-작업-충전 공동 할당으로 | 구조 채택; 버스 고정 회차 전제 제외 | https://doi.org/10.1016/j.trb.2022.03.002 ; https://doi.org/10.1016/j.trc.2024.104839 |
| A02. 포트 셋업/해제/재시도 및 비선점 시간 추가 | 채택, 현지 분포 미측정 | https://doi.org/10.1080/00207543.2024.2424973 ; https://doi.org/10.1177/03611981241244798 |
| A03. 지시전력과 실제 수용전력, 예상 출발과 실제 출발 분리·MPC | 채택, AC 승용차 수치 전이 금지 | https://doi.org/10.1109/TSG.2021.3074437 ; https://arxiv.org/abs/2012.02809 ; https://ev.caltech.edu/dataset |
| A04. 목표 SOC를 다음 임무에 필요한 에너지로 결정, 부분충전 | 후보 정책 채택, 항공/버스 절감률 금지 | https://doi.org/10.1016/j.trb.2022.03.002 ; https://doi.org/10.31219/osf.io/3rgjw |
| A05. 외부 배터리 모델로 전력 하한 검증·온도/열화 범위 제한 | 외부 참조 후보, 팩 보정 not found | https://doi.org/10.5334/jors.309 ; https://doi.org/10.1016/j.est.2021.102918 |
| A06. 유럽 N3 정차/속도/휴지 분포로 held-out 추가 | 원자료 확보 및 재계산 필요; 실제 SOC로 해석 금지 | https://doi.org/10.1016/j.dib.2023.109246 ; https://zenodo.org/records/7599687 ; https://doi.org/10.1016/j.etran.2026.100616 ; https://github.com/TUMFTM/truck_fleet_electrification |
| A07. 기후·실중량·보조부하 분리, 공차/다른 차급 회귀 전이 금지 | 채택, 현지 계수 검증 | https://doi.org/10.1016/j.commtr.2022.100069 ; https://doi.org/10.48130/dts-0025-0020 ; https://doi.org/10.2172/1887443 |
| A08. NLR 시드 및 ACN의 서로 다른 데이터 경계 유지 | 자료 계약 채택 | https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://data.nlr.gov/submissions/231 ; https://ev.caltech.edu/dataset |
| A09. 경로 위험 구간과 강건 예산, 물리 reserve 독립 | 조건부 도입, 통계 보장 범위 확인 | https://arxiv.org/abs/2106.00170 ; https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://doi.org/10.3390/math13091380 |
| A10. 포트/전력 증설의 한계가치를 물류 원장과 truck-hours로 계산 | 설계 채택, 실제 비용·효과 미검증 | https://doi.org/10.11175/easts.15.1824 ; https://doi.org/10.1038/s41560-024-01602-x |
| A11. uptime, attempt, visit, 실제 출발/가용 truck-hours 별도 판정 | 필수 채택, 공개 사설차고지 장애율 not found | https://doi.org/10.2172/1887443 ; https://doi.org/10.1177/03611981241244798 ; https://www.energy.ca.gov/publications/2026/results-field-tests-californias-electric-vehicle-charging-network-conducted |
| A12. 독립 replay에서 ADJ-T1~T8 및 held-out 고장/기후 검증 | 시험 계약 채택; 제품 실험 결과 not found | https://arxiv.org/abs/2012.02636 ; https://arxiv.org/abs/2012.02809 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://doi.org/10.2172/1887443 |

