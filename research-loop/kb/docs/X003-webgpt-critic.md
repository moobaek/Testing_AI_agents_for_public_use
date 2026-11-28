---
id: X003-webgpt-critic
question_id: X003
domain: dispatch-loading
source: webgpt-critic
title: 예약 보장형 백필 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #3 — 상류 보충을 무조건 먼저 보내지 않고도 이미 약속한 운송 기회를 보존할 수 있는지 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X003 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X003 반대 증거 연구보고서 — 예약이 지켜져도 배차가 실패할 수 있는 이유

- 조사일: 2026-11-28 (KST)
- 연구 범위: HPC의 EASY 및 conservative backfilling을 TAKT의 지역 제조 네트워크에 전이할 때 발생하는 반례, 성능 역전, 재현 실패, 보장 조건의 누락, 평가상의 함정.
- 기준 문서: master의 기존 X003 일반 조사 원문을 GitHub 연결로 읽었다. blob SHA 9cc33b89c593ad308d11c5643d4936e74c9c21f4. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md
- 방법: 일반 채팅 + 직접 웹 검색, 원논문·공식 기술 문서·공식 장애 기록의 대조, 새로운 합성 29대 스트레스 시험 실행. Deep Research 미사용. 일반 보고서의 정의와 구현 설명을 그대로 반복하지 않고, 추가적인 반증에 집중한다.
- 판정: **조건부 연구 후보 / 무조건적인 시작 보장과 경제성 개선 주장은 반증됨 / 실제 판 채택 미판정.**
- 표기: [확립]은 명시한 가정하의 수학 성질 또는 확인한 문서의 사실, [실증]은 특정 연구의 결과, [관행]은 구현·운영 관행, [쟁점]은 해석 또는 일반화에 제한이 있는 결과, [제안]은 우리 판의 검증 방안, [합성]은 이번 연구에서 설계한 반례 및 그 계산이다. not found는 이번 조사에서 자료를 확보하지 못했다는 뜻이지 존재하지 않는다는 뜻이 아니다.

## 0. 결론: 출발 약속, 경제성, 안전은 세 개의 독립된 관문이다

HPC에서 backfill이 성공했다는 사실을 근거로 물류판에서 상류 투어를 예약하면 비용이 내려갈 것이라고 결론 내릴 수 없다. 다음 반대 증거가 추가로 확인됐다.

| 반증 대상 | 확인한 반대 증거 | 근거 수준 및 출처 |
|---|---|---|
| 백필은 언제나 처리량을 개선한다 | Maui 백필 켠 경우의 총 소요시간 66.75h, 끈 경우 66.71h. 두 경우 모두 PBS FIFO 71.1h보다 빠르지만 백필 자체의 증분 이득은 음수 | Bode 외, 2000, 4th Annual Linux Showcase & Conference, 표 1. https://www.usenix.org/publications/library/proceedings/als00/2000papers/papers/full_papers/bode/bode.pdf |
| EASY는 conservative보다 항상 빠르다 | 동일 데이터의 시간추정 방식을 변경하면 bounded slowdown 기준 상대 순위 역전; 특정 작업부하에서는 두 정책의 차이가 거의 없음 | Feitelson, 2005, IEEE TPDS 16(2), 175–182. https://www.cse.iitb.ac.in/~varsha/allpapers/softwarePerformance/expPerfEval.pdf |
| 정확도가 높은 시간 예측은 항상 더 좋다 | 실제 소요시간의 단순 배율로 오차를 생성하면 작업 길이 순서가 보존되어 SJF 유사 효과와 공정성 변화가 발생; 현실적인 모달 추정 모형에서는 결론이 달라짐 | Tsafrir & Feitelson, 2006, IISWC. https://dants.github.io/papers/BackfillDyn06IISWC.pdf |
| 실측 trace를 사용하면 결과가 안정적이다 | 18시간 작업 하나를 30초 줄인 변화가 전체 67,667 작업 평균 bounded slowdown에 약 8% 변화 | Tsafrir & Feitelson, 2006, IPDPS. https://perso.ens-lyon.fr/loris.marchal/scheduling/feitelson-flurries-backfilling.pdf |
| 예약 기능을 켜고 우선순위를 올리면 선두 작업은 보호된다 | Slurm 23.11.10에서 우선순위가 높아도 호환성 필터 때문에 예상 시작 자체가 미계산되는 문제를 공급자가 확인·수정 | SchedMD 지원 티켓 20950, 2024. https://support.schedmd.com/show_bug.cgi?id=20950 |
| 교통 시간의 독립 가정은 충분하다 | 시변 이동시간을 무시한 알고리즘은 30 설정 중 6에서 실행 불가능한 경로를 도출 | Bomboi, Buchheim & Pruente, 2022, 4OR 20, 217–239. https://link.springer.com/article/10.1007/s10288-021-00476-z |
| 95% 예측구간이면 모든 보호 투어를 안전하게 처리한다 | 분포 가정 없이 일반적으로 정확한 조건부 커버리지를 보장할 수 없으며, 개별 커버리지와 여러 약속의 공동 커버리지는 다르다 | Barber, Candès, Ramdas & Tibshirani, 2021, Information and Inference 10(2), 455–482. https://doi.org/10.1093/imaiai/iaaa017 |
| 더 적은 상류 miss는 더 좋은 물류 정책이다 | 새 29대 축소 시험에서 정확한 시간 예측으로 공통 상류 miss가 2→0건이 되어도 6건 중 정시 완료가 6→4건, 지각 합계가 0→18틱으로 악화 | [합성] 본 보고서 §7, 재현 가능한 입력과 실행 코드. 실제 판의 측정값 아님. |

첫 번째 증거는 차이가 작으므로 통계적으로 의미 있는 평균 성능 하락이라는 주장에는 사용할 수 없다. 그러나 백필을 켜면 같은 스케줄러의 실현된 완료시간이 절대로 길어지지 않는다는 전칭 명제에는 반례가 된다. 마지막 합성 시험은 실제 TAKT에 대한 반증이 아니라 **상류 보호라는 국소 제약만으로 전역 장부 개선을 논리적으로 보장할 수 없다는 반증**이다.

## 1. 기존 보고서에서 유지할 것과 의심할 것

내부 프로젝트 기준: Leipzig 29대 실험, 한 틱 30초, 지평 24,780틱(약 8.6일), 외생 수요, 기존 비용 장부(정지·지각·차량·재고 등), 작업 지시 정시율, 기존 운전·휴식 판정 및 새 막힘 제한. 프로젝트 내부 브리프는 잠정 요약이며 외부 연구의 수치가 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

기존 복귀 선택 비교에서 15짝 OTIF가 +3.06%p [2.07, 4.11]였으나 총비용 변화가 +3.27% [-2.31, 8.82]로 방향 불명이라는 사실은 백필이 아니라 별도 정책 변경의 내부 잠정 결과다. 이 결과가 보여 주는 검증상 위험은 서비스 지표 하나가 개선됐다고 비용도 개선됐다고 말하면 안 된다는 것이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md

| 보호의 대상 | 실패하기 쉬운 잘못된 정의 | 이번 비판 보고서에서 고정할 정의 |
|---|---|---|
| 원약속 | 매번 새 예상 출발시각으로 갱신 | promiseId와 최초 발행 시 최신 허용 출발 P_j^0 고정. 개정은 별도 이력 |
| 예약 달력 | 유휴 트럭 수가 1대 이상이면 통과 | 트랙터·트레일러·운전자·화물 및 도크의 시공간 상태가 공동으로 실행 가능 |
| 투어 | 허브 출발과 귀환만 체크 | 중간 픽업/배송, 연결 상태, 실제 남은 운전·휴식, 후속 약속까지 |
| 불확실 시간 | 평균 ETA 또는 임의의 +10%를 상한이라 부름 | 실제 집행 가능한 확정 상한 또는 보정된 확률 상한. 둘을 분리 |
| 예약 이행 | 공표한 뒤 더 늦춰서 성공으로 계산 | 최초 P_j^0 기준 위반과 개정 후 회복을 따로 기록 |
| 효과 | 백필 허용률, 차량 가동률만 비교 | 원약속, 실제 장부, OTIF, 새로운 막힘과 법/물리 위반의 교집합 |

이 표는 기존 보고서를 반증 가능한 계약으로 바꾸기 위한 제안이다. 외부 근거: Slurm의 expected start와 별도 advance reservation 문서 https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/reservations.html . 내부 기준 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md .

특히 최소재고 가드는 I_{p,m}(t)<s_{p,m}인 조건(품목 단위)으로 부족을 발견하는 장치일 뿐이다. 도크 약속은 도크 사용 구간에 대한 약속이다. 보호 시작 약속은 어떤 합법·물리적 차량 조합으로 요청 j의 첫 실제 운송을 최신 출발 틱 이전에 개시하겠다는 별개의 조건이다. 세 가지가 서로를 함의하지 않는다(정의에 의한 논리 결과). 재고 가드가 작동했다는 로그를 예약 성공으로 세어서는 안 된다.

## 2. 보장이 깨지는 정확한 지점: 공동 상태와 비선점 불확실성

### 2.1 개별 earliest start의 합은 공동 실행 가능성이 아니다

[확립/제안] t 현재 틱, z_t는 트랙터 위치·연결·정비, 트레일러 위치·형상·적재, 운전자 연속/일/기타 기존 법정 이력, 화물 release·소유·수량, 도크 대기 등 실제 상태의 벡터다. R은 보호 요청 집합, K는 실행 중인 투어 및 확정 점유, W는 미래 일정과 자원·상태 전이의 증명서(witness)이다. 후보 b를 지금 투입한 상태에서:

$$
E_j^{(b)}(t)=\inf\{s\in\mathbb Z_{\ge t}: s\ge r_j,\ \exists W\text{ with }S_j(W)=s,\ \mathcal F(z_t,K,b,j,W)=1\}.
$$

r_j는 최초 허용 시작, S_j는 실제 개시 정의와 같은 시작, E_j는 가장 이른 가능 시작(틱); 공집합이면 무한대. F는 물리·법·화물·시간·상태 제약을 모두 검사하는 지시함수. 다른 보호 요청을 제외한 E_j만 비교하면 틀린다. 안전 수락조건은 다음 하나의 공통 W에 대한 존재 조건이다.

$$
G(b,R)=\mathbf1\{\exists W:\ \mathcal F(z_t,K,b,R,W)=1\ \land\
r_j\le S_j(W)\le P_j^0\quad \forall j\in R\}.
$$

모든 자원 a와 틱 u에 대해 점유량 x_{ja}(u) [자원 단위]의 합은 C_a(u) [같은 단위] 이하여야 한다.

$$
\sum_{j\in K\cup\{b\}\cup R} x_{ja}(u)\le C_a(u).
$$

차량처럼 식별자가 있는 자원은 1 또는 0의 배타 점유로 두고, 화물 수량과 도크 동시 용량은 각각의 단위를 사용한다. 이 부등식은 위치 전이·화물 선행·운전자 연속 이력까지 성립할 때 충분한 공동 witness의 일부가 된다. 단독 E_j<=P_j^0라는 명제들의 논리곱은 동일 W의 존재를 함의하지 않는다.

[합성 반례] t=0, 보호 투어 2건은 각각 P=10, 길이 4틱, 유일하게 적합한 트레일러 X는 t=10부터 가용하다. 두 투어를 개별 검사하면 모두 E=10이지만 동시에 하나뿐인 X를 사용한다. 공동 배정에서 최소 하나는 14 이후 시작 또는 미발행 실패이다. 트랙터가 29대여도 이 충돌은 남는다. 두 투어 모두 발행해 놓고 나중에 대체 자원이 나타나기를 기대하는 것은 보장이 아니다.

이 수식은 기존 보고서의 예약 모델을 반증 목적으로 재정의한 것이며 HPC 원문에서 물류의 F를 증명한 것은 아니다. 유사한 자원 예약 실패의 실제 구현 사례는 §5. https://support.schedmd.com/show_bug.cgi?id=20950 ; https://slurm.schedmd.com/reservations.html .

### 2.2 정차마다 재검사하지 않으면 틱 달력은 거짓 안전을 만든다

[제안/유도] 정차 k의 시작·종료 및 적재 벡터에 대해 다음 조건을 실제 관측이 들어올 때 재검사한다.

$$
a_k=b_{k-1}+\tau_k+\rho_k,\quad s_k=\max(a_k,e_k,d_k),\quad
b_k=s_k+h_k,\quad q_k=q_{k-1}+p_k-v_k.
$$

시간 a_k(도착), b_k(서비스 완료), τ_k(주행), ρ_k(필수 휴식 등), e_k(시간창 시작), d_k(도크 이용 가능), s_k(서비스 시작), h_k(서비스 길이)는 틱. q,p,v는 각각 적재·픽업·배송 품목별 수량. 각 정차 후 q>=0, 실제 화물 식별자와 픽업 전 배송 금지, 배치 및 축 하중, 연결 적합, 서비스 시간창, 법정 상태, 다음 예약을 검사한다. 단순히 적재 총량만 지키는 것은 필요조건에 불과하다.

내부 판의 연속 운전 한계 C=540틱, 일 운전 A=1080틱을 변경하지 않고, 현재 누적 c,a에 대해 휴식 전 남은 운전은 R_drive=max(0,min(C-c,A-a))틱으로 비교한다. 기존 엔진의 주/일 휴식 상태가 더 엄격하면 그것을 우선한다. 실제 법규와 내부 단순화 모델을 동일시하지 않는다. 법령 및 내부 정의: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 시간창 위험 관련 외부 검증: Bomboi 외, 2022, 4OR, https://link.springer.com/article/10.1007/s10288-021-00476-z .

| 회귀시험 입력(합성) | 허위 성공 판정 | 올바른 반증·기록 |
|---|---|---|
| 트랙터 복귀는 P보다 이르나 필요한 트레일러는 여전히 하역 중 | truckFree=true | 적합 트레일러 자원 재계산, 아직 시작 불가능 |
| 다음 픽업지까지 20틱, 직전 백필 후 남은 연속 운전 10틱 | 차량 복귀 시각만 비교 | 필요한 휴식 또는 기존 규칙상 합법적인 대체 운전자 없으면 거절 |
| 첫 배송 후 적재 총중량 감소, 하중분포 악화 | 무게가 줄었으므로 안전 | 각 정차 후 기존 축/적재 검사 실행. 실차 제원과 축 허용치 데이터 not found |
| 픽업 전에 해당 화물 배송 순서 | 품목별 수량 총합이 맞음 | 실제 운송 화물 ID의 pickup-before-delivery 검사 |
| 두 예약에 동일 화물을 배정 | 각 경로에 화물 존재 | 원자적 수량/소유권 검사, 하나를 발행할 수 없는 상태로 기록 |
| 노상 정체나 도크 대기 중 시간 예측 초과 | ETA만 뒤로 수정 | 실제 남은 투어·운전자 상태 재계산, 원약속 위반 위험 및 위반을 별도 기록 |

표는 새 물류 사례를 만드는 제안이며 실제 엔진에서 위 문제가 관측되었다는 주장이 아니다. 기존 판에 독립 트레일러 풀·화물 식별·축 검사·도크 시간표를 적용할 수 있는 정확한 인터페이스와 자료: not found. 없는 기능은 복합 truck 상태로 유지하고 분리 효과를 검증했다고 주장하지 말 것.

### 2.3 보장의 증명과 그 반례

[확립/유도] 초기 달력에 공동 witness W_0가 있고, 모든 후속 배차·예약 발행·상태 갱신이 기존 원약속 P^0를 유지하는 공동 witness W_{k+1}로 원자적으로 전이하며, 실제 점유시간과 종결 상태가 witness에서 허용한 집합에 들어가고, 예약 도래시 실행이 우선된다고 가정한다. 그러면 사건 번호 k에 대한 귀납으로 G=1이 유지된다. 이는 확정적 모델 내 계획 불변식이다.

반대로 다음 중 하나만 빠져도 귀납이 성립하지 않는다.

- 예측 시간이 실제 집행 상한이 아니고 비선점 투어가 끝나지 않는다.
- 한 예약의 예상 시작을 뒤로 미루며 원약속을 지운다.
- 운전자나 트레일러의 후속 상태가 예측과 달라진다.
- 동일한 달력 버전을 읽은 두 배차가 각각 승인된 뒤 함께 커밋된다.
- 후보 검색 시간 제한으로 예약을 누락했지만 안전하다고 표시한다.

[합성 반례] 단일 적합 트랙터가 0틱에 백필을 시작한다. 예상 종료 8, 보호 최신 시작 10, 실제 종료 12이면 예정표 검사는 통과해도 P=10을 어긴다. 가능한 해법은 대체 트럭을 포함하는 안전한 공동 witness, 별도 보험 자원, 또는 백필 거절이다. 이동 중단이나 법적 운전시간 위반을 통해 약속을 맞추는 것은 허용하지 않는다.

[외부 근거] Tsafrir & Feitelson (2006), IPDPS, §2.1은 HPC에서 walltime 초과 작업 종료가 시간 보장을 지탱하는 가정임을 명시한다. https://perso.ens-lyon.fr/loris.marchal/scheduling/feitelson-flurries-backfilling.pdf . Slurm 공식 advance reservation 문서는 종료시간 예측이 어려운 gang scheduler와 예약이 호환되지 않는다고 밝힌다. https://slurm.schedmd.com/reservations.html . 트럭의 안전한 종료시간 확정 상한에 대한 실측 분포나 보편적 상한: not found.

## 3. 부정적·영(零)·역전 결과의 정량 재검토

### 3.1 Bode 등: 백필을 껐을 때 더 빨랐다

Brett Bode, David M. Halstead, Ricky Kendall, Zhou Lei, David Jackson (2000), The Portable Batch Scheduler and the Maui Scheduler on Linux Clusters, 4th Annual Linux Showcase & Conference, USENIX. 원문 §5–6 표 1: https://www.usenix.org/publications/library/proceedings/als00/2000papers/papers/full_papers/bode/bode.pdf .

| 동일한 76개 시험 작업의 스케줄러 | 총 소요시간 h(논문 표 1) | PBS FIFO 대비 감소율(본 보고서 계산) |
|---|---:|---:|
| PBS FIFO | 71.10 | 기준 |
| Maui, backfill 켬 | 66.75 | 6.12% |
| Maui, backfill 끔 | 66.71 | 6.17% |
| 이론적 최소(자원시간/64, packing 무시) | 53.60 | 성능 실측치 아님 |
| 순차 최대 | 90.20 | 비교 경계 |

감소율=(T_FIFO−T_policy)/T_FIFO. 백필 자체의 증분 비교는 (66.75−66.71)/66.71=+0.060%의 소요시간 증가(0.04h, 2.4분). 논문 실험은 합성 작업 묶음이며, 76건 중 5건을 제외한 작업의 실제/요청 시간 효율이 50%를 넘었고 23건은 90%를 넘었다. 연속적인 실제 작업 도착과 사용자의 동적 반응을 충실히 재현하지 못했다는 한계를 원문에서 밝힌다. 백필 증분 효과의 통계 검정·반복 신뢰구간: not found. 이 작은 차이를 보편적 성능 하락이나 통계적 유의차로 주장하지 않는다.

핵심은 약속 시각을 지키더라도 원래 예약보다 먼저 시작할 수 있었던 기회를 놓칠 수 있다는 점이다. 우리 판은 기존 무예약 배차가 이미 유연하게 트럭을 골라 보내는 구조이므로, 엄격 FIFO의 인위적인 손실을 복구한 효과를 신규 예약 기능의 효과로 귀속시키면 안 된다.

[합성 수식] 고정한 최신 허용 출발 P, 백필 전 실현 가능 시작 E^0, 백필 후 E^b에 대해 P>=E^b>E^0일 수 있다. 약속 위반은 0이지만 조기 공급 기회 손실 E^b−E^0>0틱이다. 예: 원약속 10, 자원 조기 해제 후 원래 4에 시작 가능, 8까지 백필을 실시하면 4틱 늦지만 약속상 성공이다. 조립 배치가 그 시간에 막혔는지는 기존 장부가 별도 측정해야 한다.

### 3.2 Feitelson: 정책의 승패가 workload와 지표에 따라 뒤집힌다

Dror G. Feitelson (2005), Experimental Analysis of the Root Causes of Performance Evaluation Results: A Backfilling Case Study, IEEE Transactions on Parallel and Distributed Systems 16(2), 175–182. https://www.cse.iitb.ac.in/~varsha/allpapers/softwarePerformance/expPerfEval.pdf .

| 작업부하 | 평균 응답시간 기준 | bounded slowdown 기준 |
|---|---|---|
| CTC 및 SDSC | EASY 우세 | 대부분 비슷, 높은 부하에서 EASY 우세 |
| Jann 모델 | EASY 우세 | conservative 우세 |
| Feitelson 모델 | 유사 | 유사 |
| CTC 실제 runtime을 예측값으로 교체 | Fig. 3 참조 | conservative 쪽으로 역전 |

원논문 Fig. 1–3의 정성 비교이며 막대그래프를 수치로 억지 판독하지 않았다. 구간별 정확한 원시 데이터·신뢰구간: not found. 응답시간 RT=W+D [초], bounded slowdown B=max(1,(W+D)/max(10s,D)) [무차원]에서 W는 대기, D는 실제 실행시간이다. 평균은 완료된 해당 작업의 산술평균이다. 짧은 작업 지연과 긴 작업 지연에 대한 지표 민감도가 다르다.

재현 실패의 원인을 찾아 CTC 기록의 실제 사용자 추정을 oracle로 바꾸자 결과가 바뀌었다. Jann은 현실 추정치를 모델링하지 않았다는 차이가 있다. 긴 단일 노드 작업 비중, 기계 크기 128 대 139 등도 민감했다. 이것은 서로 다른 논문이 모두 잘못되었다는 뜻이 아니라, 전이 가능한 인과 조건을 확인하기 전에는 비교 결과의 우열이 고정되지 않는다는 뜻이다.

[제안] 우리 판에서도 상류/조립, 단일차량/트레일러 결합/도크 경쟁, 긴 투어/짧은 투어를 구분하고 각 군의 대기·정시율·장부를 보고한다. 평균만 개선되고 특정 공장 주문이 새로 막히면 실패다. 정책 수락 범위를 넓힐수록 최적 목적함수는 악화하지 않는다는 최적화 명제와, 특정 탐욕 휴리스틱의 실제 실행 결과가 좋아진다는 명제는 다르다.

### 3.3 시간오차 연구에서 oracle 누설과 인위적 오차의 함정

Dan Tsafrir & Dror G. Feitelson (2006), The Dynamics of Backfilling: Solving the Mystery of Why Increased Inaccuracy May Help, IEEE International Symposium on Workload Characterization (IISWC). 저자 원문: https://dants.github.io/papers/BackfillDyn06IISWC.pdf ; IBM 서지: https://research.ibm.com/publications/the-dynamics-of-backfilling-solving-the-mystery-of-why-increased-inaccuracy-may-help .

논문의 f-model은 실제 시간 D에 대해 추정값을 [D,(1+f)D]에서 균일하게 뽑거나 고정 배율을 곱한다(f>=0, 무차원). Fig. 4의 100회 반복에서 대기·slowdown의 반응은 trace와 부하에 따라 V형/L형이다. 원문의 중앙 90% 범위(5~95 분위)는 시뮬레이션 결과의 분포 범위이며 평균에 대한 90% 신뢰구간과 동일하게 해석하지 말아야 한다. 특히 이 모형은 추정치가 실제 시간 이상으로만 나오므로 nonpreemptive 물류에서 문제가 되는 과소추정 위반을 시험하지 않는다. 또한 실제 시간을 기반으로 하기에 실운영 예측기가 아니다. 실제 사용자 추정은 소수의 둥근 값에 집중된다는 분석 결과가 있다(20개 값에 약 90%). 모달성을 높이는 대안 모형에서는 부정확성 증가가 성능을 나쁘게 만든다.

[제안] 다음 네 가지 오차 팔을 구분한다. 수치는 효과 범위가 아니라 검증자가 제안하는 합성 스트레스 값이다.

| 팔 | 추정 모델 | 무엇을 반증하는가 |
|---|---|---|
| oracle | Dhat=D; 미래를 알고 있음 | 구현 논리 검증만. 경제성 채택 증거에서 배제 |
| 고정 편향 | Dhat=ceil(βDhat_0), β=0.75, 1, 1.25, 2 | 지나친 수락과 과도한 유휴의 양쪽 |
| 둥근값 편향 | Dhat=ceil(Dhat_0/g)g, g=10, 30, 120틱 | 도크·경로 추정치 집중, 틱 양자화 |
| 군집 충격 | 실제 이동/대기시간을 동일 도크·시간 블록에서 함께 증가시키고 세 팔의 같은 외생 사건으로 고정 | 독립 잔차 가정과 다수 약속 동시 실패 |

Dhat_0는 결정 당시 관측 가능한 공통 예측기, β는 배율, g는 틱 단위 반올림 간격. 실제 D를 사용한 oracle을 제외하면 미래 랜덤 수를 스케줄러에 제공하지 않는다. 오차를 발생시킨 팔은 모두 같은 실제 사건 테이프를 사용하며 법적/물리 판정기를 바꾸지 않는다.

### 3.4 실 trace도 단일 burst에 의해 성능이 뒤집힐 수 있다

Dan Tsafrir & Dror G. Feitelson (2006), Instability in Parallel Job Scheduling Simulation: The Role of Workload Flurries, IPDPS, DOI 10.1109/IPDPS.2006.1639311. 공개 원문: https://perso.ens-lyon.fr/loris.marchal/scheduling/feitelson-flurries-backfilling.pdf ; 서지 https://cris.technion.ac.il/en/publications/instability-in-parallel-job-scheduling-simulation-the-role-of-wor/ .

128노드 SDSC-SP2 2년간 67,667개 작업의 trace를 사용한 논문 §2에서, 18시간짜리 한 작업을 30초 앞당겨 종료시킨 변경이 전체 평균 bounded slowdown을 약 8% 바꾸었다. 후속 375개 작업의 10시간 동안 발생한 burst가 변화의 전달 경로였다. 논문의 flurry 정제 제안은 HPC 평가에 관한 제안이다. 자동차 공장의 교대·일괄 수요·공정 재개·정체는 실제 서비스 의무일 수 있으므로 이러한 군집을 임의로 제거해서는 안 된다. 우리 판은 원수요를 주 결과로 고정하고, burst를 따로 층화한 결과 또는 명시적 합성 스트레스만 보조로 제시한다.

### 3.5 2026년 GPU 논문 seed 확인: 예측 효과의 null과 과장 위험

Don Harl C. Malabanan, Backfilling explains most scheduling gains, while prediction benefits are Trace-Dependent: A cluster-size sweep and cross-trace bootstrap of forecast-driven GPU scheduling in the LLM era, Array, article 101374, 2026년 12월 권호 표시. https://www.sciencedirect.com/science/article/pii/S2590005626006971 ; https://doi.org/10.1016/j.array.2026.101374 .

출판사 검색 색인에 노출된 초록은 19개 규모 비교, 300회 job-level bootstrap, Alibaba 2023 및 Helios 4개 클러스터에 대한 검토, 가장 높은 혼잡 조건 5개 중 5개에서 backfill 대 FIFO JCT 차이의 95% 구간이 0을 제외했다는 결과를 보고한다. Alibaba에서는 strict FIFO가 최대 9배 느렸다고 보고하며 예측의 증분 효과는 그 trace에서 검출되지 않았다는 취지다. 하지만 혼잡은 trace 본래 규모보다 작은 자원 풀에서 만든 조건이며 예측 개선이 없는 상황과 백필 효과가 없는 상황을 구분해야 한다.

직접 원문 open은 이번에도 cache miss였으므로 초록에 공개된 수치 이상은 인용하지 않는다. 전체 표·코드·부트스트랩 단위 타당성의 독립 확인·정확한 publication online 날짜: not found. 조사일은 11월 28일이며 표시된 12월 권호는 미래다. 이를 이미 12월에 발행된 자료라고 단정하지 않는다. 이 seed는 기존 일반 보고서와 중복되므로 새로운 핵심 증거가 아니라 비교용으로만 사용한다.

## 4. 분위수 안전 마진이 실패하는 조건

### 4.1 이동시간 상관을 무시하면 보호 계획이 실행 불가능해진다

Federica Bomboi, Christoph Buchheim, Jonas Pruente (2022; 2021 온라인), On the stochastic vehicle routing problem with time windows, correlated travel times, and time dependency, 4OR 20(2), 217–239. 공개 원문 https://link.springer.com/article/10.1007/s10288-021-00476-z .

| 원문 실험 | 비교 결과 |
|---|---|
| §4.1 표 2, 상관 포함 대 무시 | 30개 설정 중 4개에서 상관 포함 쪽이 더 적은 불가능 경로; 둘 다 불가능한 사례도 1개 |
| §4.2 표 3, 시간 의존성 | 무시하면 30개 설정 중 6개 불가능, 반영한 방법은 해당 실험의 모든 설정에서 가능 |
| 같은 시변 비교의 목적값 | 무시한 방법의 값 1–3% 더 높음 |
| 계산 시간 | 시변성을 무시한 방법은 반영한 새 알고리즘 시간의 12–14%만 사용 |

검증 샘플 수 100,000(시변 실험), 정상분포 가정과 시간대별 평균의 인위적 확대(하루 자료 기반), 분산은 그대로 유지했다는 한계가 있다. 이는 실차 현장 예약 성공률이 아니다. 실제 교통/도크 분포를 모델링하지 않은 우리 판에서 그대로 적용할 계수: not found.

[확립/유도] 경로 시간 D=Σ_i X_i. X_i는 구간 주행·처리·대기 등 확률 시간 [틱]. 유한 분산일 때

$$
\operatorname{Var}(D)=\sum_i\sigma_i^2+2\sum_{i<k}\operatorname{Cov}(X_i,X_k).
$$

공동 정규이고 단순 합일 때만 q_{1−α}(D)=μ_D+z_{1−α}σ_D (틱). 대기·max·법정 휴식의 상태 전이는 단순 정규합을 깨므로 식을 그대로 적용할 수 없다.

[합성 예] 두 구간 평균 각 10틱, 표준편차 각 4틱, 상관계수 ρ=0.8, 정규합 가정. 독립으로 계산하면 σ=sqrt(32)=5.657틱, 실제 σ=sqrt(57.6)=7.589틱. z_0.95≈1.645를 쓰면 독립 마진 9.31틱 대 실제 12.48틱이다. 독립 마진으로 내린 총 29.31틱 상한의 실제 커버리지는 Φ(9.31/7.589)≈0.89, 목표 0.95에 못 미친다. 이 수치는 가상 입력의 산술 결과이지 논문의 교통시간 추정치가 아니다.

### 4.2 전체 95%와 특정 보호 투어 95%는 다르다

Rina Foygel Barber, Emmanuel J. Candès, Aaditya Ramdas, Ryan J. Tibshirani (2021), The limits of distribution-free conditional predictive inference, Information and Inference: A Journal of the IMA 10(2), 455–482. https://doi.org/10.1093/imaiai/iaaa017 ; 공개 저자본 https://arxiv.org/abs/1903.04684 . 출판사 초록에서 무분포의 정확한 조건부 커버리지에 대한 일반적 불가능성을 확인했다.

[유도/제안] 결정 시점 정보 X_t를 조건으로 잔여시간 D_rem의 분위수를 이용한다.

$$
U_b(t)=\lceil\hat q_{1-\alpha_b}(D_{\rm rem}\mid X_t)\rceil.
$$

다음 투어 준비시간이 τ_ready라면 후보 b의 보호 자원 사용 종료 예정은 t+U_b+τ_ready이다. τ_ready도 불확실하면 공동 확률변수로 포함해야 하며, 동일 휴식을 중복 계산하지 않는다. 예약마다 필요한 모든 상한 사건을 E_i, 실패 확률 한도를 α_i라고 두면, P(E_i^c)<=α_i라는 유효한 보정 가정 아래:

$$
\Pr(\bigcup_i E_i^c)\le \sum_i \alpha_i.
$$

이는 union bound이고 독립성이 필요 없다. 반대로 각 사건이 독립이며 95% 성공이라고 가정한 20개 사건의 모두 성공할 확률은 0.95^20≈35.85%뿐이다. 이것은 예시 계산이다. 실제 29대 판에 적절한 α 및 기간별 위험 예산: not found. 적어도 예약별, 하루별, 판 전체별 분모를 구분해야 한다.

교환 가능하다고 가정한 n개 calibration 잔차 e_i=D_i−Dhat_i(틱)의 split conformal 한쪽 상한은 k=ceil((n+1)(1−α)), U=ceil(Dhat+e_(k))로 제안할 수 있다. e_(k)는 오름차순 k번째 잔차, k>n이면 유한 상한이 정당화되지 않는다. 이 방법의 주변 커버리지 보장을 수락한 특정 경로/운전자/혼잡 조건의 보장으로 바꾸면 안 된다. 보정 데이터에 없는 고장·새 도크·새 정책은 교환가능성 위반 후보이며, 미래 상태가 알려지지 않은 것을 안전하다고 간주하지 않는다.

[합성 검증 분모] 검증용 독립 반복 N에서 0회 실패라 하더라도 실패 확률 p의 정확한 단측 95% 이항 상한은 1−0.05^(1/N). N=15이면 약 18.1%, N=59이면 약 4.95%. 사건별 독립이 아니라 시드별 공동 실패 사건으로 적용하는 것이 안전하다. 따라서 15짝 무위반을 '모든 미래 약속 95% 보장'으로 부르는 것은 잘못이다. 위 수치는 P(X=0)=(1−p)^N의 해이며 채택의 표본수 권고를 새로 결정한 것이 아니다.

### 4.3 missed reservation 회복 정책의 실패 은폐 방지

[제안] 위험 감지 → 영향 받는 보호 약속 ID 지정 → 합법적 대체 자원 조합 탐색 → 관련된 추가 백필 보류 → 원약속 도래 시 실제 미시작을 miss로 확정 → 원 P^0를 보존한 복구 계획 수립. 실제 화물 준비 지연, 도크 폐쇄, 기존 작업 초과, 신규 백필로 인한 점유, 차량 고장, 법정 휴식, 계산 시간 초과를 구분한다. 위반 원인이 외부라도 원약속 위반이라는 사실은 그대로 남기고, 귀책 여부는 별도 필드로 한다.

정확 상한 내에서 miss가 발생하면 일정 모델 또는 구현의 반증이다. 확률 모드에서 실제 상한 초과를 관측했다면 안전성 로그에는 남기되 그것 하나만으로 예측기의 목표 확률을 통계적으로 기각했다고 주장하지 않는다. 두 모드를 서로 섞어 '무조건 보호'라고 홍보해서는 안 된다. 관행의 한계 근거 https://slurm.schedmd.com/reservations.html ; 통계 근거 https://doi.org/10.1093/imaiai/iaaa017 .

## 5. Slurm의 실제 실패 기록: 설정이나 우선순위가 보장 증명이 아니다

### 5.1 공급자가 수정한 예약 누락 문제

SchedMD 지원 티켓 20950, 2024-09-18 최초 신고, 2024-10-31 마지막 변경, 보고 버전 23.11.10, 해결 FIXED 24.11.0rc1. https://support.schedmd.com/show_bug.cgi?id=20950 .

DTU Physics의 사용자 신고에서 68노드 partition의 16노드 작업이 우선순위 536324(bf_min_prio_reserve=400000)인데도 실행되지 않았다. 예상 StartTime은 Unknown이었다. 운영자는 명시적인 advance reservation으로 작업을 실행했다. 공급자 조사에서 현재 다른 사용자가 점유한 노드를 --exclusive=user 및 --exclusive=mcs 관련 조건으로 미래 검색 후보에서 영구 제외하는 잘못이 확인되었다. 수정은 점유 종료와 후보 시작시간을 비교하고, 자원이 모자라면 더 늦은 시작 후보를 다시 검사하도록 바꾸었다. 티켓의 공급자 수정 설명과 버전 정보에 근거하며 해당 커밋을 실제 빌드하여 재현한 결과는 아니다.

수정 커밋 식별자(티켓에 명시): 8f7b80d6eb, 27dcce0daa, f3b128a3f2, 3765321361, a599854496. 코드 위치: https://github.com/SchedMD/slurm/blob/master/src/plugins/sched/backfill/backfill.c . 변경의 근거 및 식별자 확인 URL: https://support.schedmd.com/show_bug.cgi?id=20950 . 개별 커밋 본문 및 현재 버전 동일 조건 재현: not found.

[TAKT 회귀시험] 트레일러 T가 다른 차량에 연결되어 있지만 P 이전에 반드시 풀리는 상태라면 지금은 가용하지 않아도 미래 조합 검색에 포함해야 한다. '미래 가용시간 미계산'은 '미래에도 불가능'과 다르다. 반대로 현재 free라는 이유만으로 미래의 도크·운전·연결 상태까지 가용이라고 가정해서도 안 된다. 이 버그가 TAKT에 존재한다는 주장은 아니다.

### 5.2 공식 문서에 명시된 구현상 보장 한계

| 공식 설정·기능 | 실패 조건 | 우리 판에서 추가할 회귀시험 |
|---|---|---|
| bf_max_job_test | 고려되지 않은 작업은 expected start가 아직 없음 | 보호 약속이 검색 깊이 밖에 있을 때 UNKNOWN, 안전 수락 금지 |
| bf_window_linear | 기본 종료시간 계산 정밀도 감소로 일부 pending 시작이 점차 밀릴 수 있음 | 30초 단위로 경계 P−1,P,P+1 검증 |
| bf_window | 긴 미래 창은 더 많은 상태와 계산시간 필요 | 동일한 예약에 대한 scan timeout 원인·발생률 및 실측 의사결정 시간 |
| 노드 전체 예약 | 작업의 실제 요구보다 거친 잠금으로 공백 활용 감소 | 트레일러만 필요한 하역에 트랙터까지 동시에 잠그는지 |
| 다중 partition 예약 | 중복 자원 예약이 다른 작업 계획을 방해할 수 있음 | 호환 자원 후보 여러 개를 실제로 중복 잠그지 않음 |
| gang scheduler와 advance reservation | 정확한 종료 예상 불가 시 호환되지 않음 | 강제 중단 불가·지연 상한 미확보 시 확정적 보장 거부 |

공식 문서(관행): https://slurm.schedmd.com/slurm.conf.html ; https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/reservations.html ; https://slurm.schedmd.com/faq.html . 설정값 자체를 그대로 물류판에 이식하라는 권고가 아니다. 보호 대상이 누락되는 경우는 예상치가 없다는 상태까지 검증해야 하며, 시작 예상 시각이 이미 계산된 경우에만 비교한다는 방어는 충분하지 않다.

## 6. 공개 자료와 재현 도구: 무엇을 증명하지 못하는가

| 추가 자료 | 내용/재현에 쓰는 이유 | 제한 |
|---|---|---|
| Simakov, Innus, Jones, DeLeon, White, Gallo, Patra, Furlani, 2017 PMBS17, A Slurm Simulator: Implementation and Parametric Analysis. https://www.dcs.warwick.ac.uk/pmbs/pmbs17/PMBS17/papers/paper12.pdf | 실제 Slurm 기반 시뮬레이터 논문; 8000코어 이질 클러스터에서 node sharing을 끄면 동일 workload의 완료 소요시간 +45% 보고. 코드와 유틸: https://github.com/nsimakov/slurm_simulator ; https://github.com/nsimakov/slurm_sim_tools | +45%는 노드 공유 설정 효과이지 백필 단독 효과가 아님. 이번 실행·라이선스·해시 확인 not found |
| Simakov, Deleon, Lin, Hoffmann, Mathias, 2022 PEARC, Developing Accurate Slurm Simulator. https://doi.org/10.1145/3491418.3535178 ; https://researchconnect.suny.edu/en/publications/developing-accurate-slurm-simulator/ | 동일 Slurm 코드 기반 시뮬레이터도 하드웨어와 스케줄링에 따라 realization이 확률적이라는 개발자 초록 | 논문 전 표·정확한 오차 분포 not found. 실제 차량 상태 검증 아님 |
| SDSC-SP2/CTC trace, Parallel Workloads Archive | 실제 요청 walltime과 실제 runtime이 별도 있는 자료를 사용. https://www.cs.huji.ac.il/labs/parallel/workload/ ; 공개 목록 https://hpc-job-scheduling-repo.github.io/workloads/ | SWF 형식 18필드; 시작·실행·자원 개수 등을 기록하지만 실제 물류 좌표·운전·도크 상태 없음. 원 trace bytes/해시/재배포 약관 not found |
| DR_EVT 공개 기술문서(추가 후보) https://dr-evt.readthedocs.io/en/latest/user-guide/OPENPBS_VALIDATION.html | 검색 색인에서 2,000개 Lassen 작업의 grouped FCFS는 native OpenPBS와 일치, 기본 FCFS는 1,433개 차이 보고. 이벤트 순서/틱 반올림 차이의 잠재 재현 시험 | 공급자 자체 검증, 직접 open cache miss; 소스 버전·원자료·독립 재현 not found. 확정 증거로 채택하지 않음 |
| DR_EVT Flux 및 Slurm 비교 문서 https://dr-evt.readthedocs.io/en/latest/user-guide/FLUX_VALIDATION.html ; https://dr-evt.readthedocs.io/en/latest/user-guide/SLURM_LICENSE_OFF_DIAGNOSTICS.html | 특정 노드 예약과 교환 가능한 자원 수 예약, main/backfill 사건 순서 차이를 다루는 검증 후보 | 직접 open 실패. 색인만 확인; 라이선스/정확한 수치/재현 not found |

기존 일반 보고서의 Batsim과 PWA 목록을 재작성하지 않았다. 위 추가 후보의 실제 파일 다운로드나 실행, 보안 및 라이선스 검토는 수행하지 않았다. 공개 접근은 자동으로 재배포 허용을 뜻하지 않는다.

[제안] HPC 재현 테스트를 통과하더라도 실제 차량의 location, trailer binding, duty, freight ownership, dock을 생략한 capacity-count 모형은 실제 물류의 공동 witness를 인증하지 못한다. 최소한 세 가지 독립 확인을 수행할 것: (i) 작은 수학 반례, (ii) 별도 구현 간 사건 단위 비교, (iii) 실제 엔진의 봉인된 기준판 대비 동일 시드 전체 실험. 두 코드가 같은 오류를 구현할 수 있으므로 (ii)를 물리적 정답이라고 부르지 않는다.

## 7. 신규 합성 29대 비교: miss를 없애도 정시율과 비용이 나빠질 수 있다

이 절은 기존 일반 보고서의 축소 시간표 테스트를 복사하지 않고, **경제성과 서비스 관문에서 보호 정책이 탈락하는 새로운 반례**를 구성한다. 일반 판의 실제 엔진이나 장부를 실행한 것이 아니다. 입력과 평가를 명시적으로 단순화한 별도 모형이다.

### 7.1 입력(합성)과 실행 규칙

29개 차량 ID 중 27개는 관측 구간 내내 외생적으로 사용 중인 고정 배경; 나머지 2개 T1, T2는 서로 다른 고정 호환성 조합이다. H=30틱(15분), 단위는 30초. 모든 표의 값은 이 반례를 만들기 위해 선택한 가상 값이다. 배경 차량은 결과의 6개 주문 분모에 포함하지 않는다. 실제 29대 네트워크의 생산, 교통, 도크, 트레일러 교환, 운전자 법규, 원가를 실물 수준으로 재현하지 않는다. 두 가용 차량은 모든 시험 투어의 물리·법적 제약을 만족한다고 가정하며, 실제 제약 검증과 별도로 취급한다.

| 주문=투어 | 적합 차량 | release tick | 상류 원약속 P^0 | 예상 길이 | 실제 정상 길이 | 정상 주문 due |
|---|---|---:|---:|---:|---:|---:|
| U1(상류, 우선 보호 선두) | T1 | 8 | 8 | 2 | 2 | 12 |
| U2(상류) | T2 | 6 | 6 | 2 | 2 | 10 |
| B1(일반) | T1 | 0 | — | 10 | 10 | 10 |
| B2(일반) | T2 | 0 | — | 8 | 8 | 8 |
| B3(일반, 짧은 후보) | T1 | 0 | — | 4 | 4 | 30 |
| B4(일반, 짧은 후보) | T2 | 0 | — | 4 | 4 | 30 |

상류 U1이 U2보다 우선하는 것은 이번 합성 입력의 순서다. 두 요청은 t=0에 이미 알려져 있다. 배차 순서는 위 표 순서(해당 차량의 release 및 가능 조건 충족 시 첫 주문을 선택), 각 틱에서 완료된 자원을 재사용할 수 있으며 투어는 비선점이다. A는 기존 유연 배차를 모사한 무예약, B는 U1만 보호, C는 U1/U2 보호. B/C는 일반 후보가 남은 보호 마감까지 끝난다는 예상 증명서가 있을 때만 시작한다. A도 release 도래한 상류 투어가 우선이나, 실행 중인 차량을 빼앗지 못한다.

정상 S0: 위 입력 그대로. S1: 짧은 B3/B4의 실제 길이를 10틱으로 늘리고 예상 4를 그대로 사용(−6틱 과소추정; 실제 대비 60% 과소). S2: S1의 동일한 실제 길이에서 예상에 +6틱 마진(고의로 실제 상한을 알고 설정한 예시이므로 실운영 보정 증거 아님). S3: 정상 길이에서 상류 주문 due만 U1=10, U2=8로 바꾼 별도 수요 조건, 세 팔 내부에서 동일하다. 모든 팔의 동일 시나리오 안에서는 동일한 외부 수요·duration을 사용한다.

$$
M=\sum_{j\in\{U1,U2\}}\mathbf1(S_j>P_j^0\ \text{or not started}),\quad
OTIF_{\rm toy}=\frac{\sum_{j=1}^{6}\mathbf1(C_j\le d_j)}{6},
$$

$$
L_{\rm toy}=\sum_{j=1}^{6}\max(0,C_j-d_j).
$$

S_j는 시작, C_j는 완료, d_j는 주문 due tick. 각 주문 수량=1, 지각 단가=1 가상 비용 단위 G/(단위수량·틱)으로 두면 L_toy는 기존 닫힌 주문 지각식의 부분 예시(모두 닫힘)이며 총비용이 아니다. 정지·차량·재고 등 실제 장부는 여기서 모형화하지 않았다. 합성 신규 tardy 주문은 실제 blocked work order가 아니다.

### 7.2 실제로 실행한 결과(이번 채팅에서 JS 틱 루프 12조합)

| 시나리오 | 팔 | U1/U2 시작 틱 | 공통 miss/2 | toy OTIF(정시/6) | L_toy(틱 또는 위 가상 G) | 늦은 주문 ID |
|---|---|---|---:|---:|---:|---|
| S0 정확 | A | 10/8 | 2 | 6/6 | 0 | 없음 |
| S0 | B | 8/8 | 1 | 5/6 | 10 | B1 |
| S0 | C | 8/6 | 0 | 4/6 | 18 | B1,B2 |
| S1 과소 | A | 10/8 | 2 | 6/6 | 0 | 없음 |
| S1 | B | 10/8 | 2 | 5/6 | 12 | B1 |
| S1 | C | 10/10 | 2 | 3/6 | 26 | U2,B1,B2 |
| S2 마진 | A | 10/8 | 2 | 6/6 | 0 | 없음 |
| S2 | B | 8/8 | 1 | 5/6 | 10 | B1 |
| S2 | C | 8/6 | 0 | 4/6 | 18 | B1,B2 |
| S3 상류 due 강화 | A | 10/8 | 2 | 4/6 | 4 | U1,U2 |
| S3 | B | 8/8 | 1 | 4/6 | 12 | U2,B1 |
| S3 | C | 8/6 | 0 | 4/6 | 18 | B1,B2 |

S0에서는 시간 예측이 정확하고 모든 C의 상류 시작 약속이 지켜진다. 하지만 A는 원약속을 넘겨도 U1/U2 주문 due까지 배송하며, 일반 B1/B2도 정시이다. C는 상류 보호로 일반 주문을 지연시킨다. S1에서는 C가 두 약속 모두 놓쳐 보호 효과 자체도 사라진다. S2에서는 마진이 약속을 복구하지만 이미 발생하던 경제성 반례는 그대로다.

S3에서는 보호 덕분에 U1/U2의 지각을 없앤 대신 다른 주문을 늦게 만들어 전체 정시율이 같다. [명시적 추가 민감도, 산술] S3의 상류 단위 지각 단가를 일반의 5배로 별도 설정하면 A의 가상 지각비는 4×5=20, C는 18이 되어 비용 순위가 역전된다. 이 경우에도 일반 주문의 새 지각이 생긴다는 사실은 사라지지 않는다. 실제 판의 지각 단가를 변경하거나 이러한 5배 계수를 추천하지 않는다. 반대로 상류 공급이 실제 조립 정지에 미치는 인과 효과가 충분히 크다면 C가 기존 정지 장부를 개선할 가능성이 있으며, 그것이 채택을 위한 검증 대상이다. 실제 비용 효과의 크기: not found.

### 7.3 재현 코드(독립적인 작은 모델, 위 표 출력)

~~~javascript
function sim(arm, short, margin, upDue = "relaxed") {
  const jobs = [
    {id:"U1",v:1,r:8,p:8,d:upDue==="tight"?10:12,hat:2,dur:2},
    {id:"U2",v:2,r:6,p:6,d:upDue==="tight"?8:10,hat:2,dur:2},
    {id:"B1",v:1,r:0,d:10,hat:10,dur:10},
    {id:"B2",v:2,r:0,d:8,hat:8,dur:8},
    {id:"B3",v:1,r:0,d:30,hat:4+margin,dur:short},
    {id:"B4",v:2,r:0,d:30,hat:4+margin,dur:short}
  ];
  const P = arm==="A" ? [] : arm==="B" ? ["U1"] : ["U1","U2"];
  const free = Array(29).fill(30);
  free[0] = free[1] = 0;
  for (let t=0; t<30; t++) for (let v=1; v<=2; v++) {
    if (free[v-1]>t) continue;
    const j = jobs.find(j=>j.v===v && j.r<=t &&
      j.s===undefined && (j.p!==undefined ||
        !jobs.some(u=>u.v===v && P.includes(u.id) &&
          u.s===undefined && t+j.hat>u.p)));
    if (j) { j.s=t; j.c=t+j.dur; free[v-1]=j.c; }
  }
  // 이 12개 고정 사례에서는 모두 H 이내 시작 및 완료.
  return {
    arm,short,margin,upDue,
    starts:jobs.map(j=>j.s),
    miss:jobs.filter(j=>j.p!==undefined &&
      (j.s===undefined || j.s>j.p)).length,
    otif:jobs.filter(j=>j.c<=j.d).length,
    late:jobs.reduce((s,j)=>s+Math.max(0,j.c-j.d),0),
    tardy:jobs.filter(j=>j.c>j.d).map(j=>j.id)
  };
}
for (const [s,m,d] of [[4,0,"relaxed"],[10,0,"relaxed"],
                       [10,6,"relaxed"],[4,0,"tight"]])
  for (const a of ["A","B","C"]) console.log(sim(a,s,m,d));
~~~

이 코드는 실행된 JS의 변수명·출력 필드 표현을 읽기 쉽게 정리한 것이다. 실제 엔진 구현이 아니며 일반화된 미완료 장부 처리는 제공하지 않는다. 합성 27대가 움직이지 않는 것을 실제 네트워크 전체를 29대에서 검증했다고 해석하면 안 된다. 정확한 시뮬레이션 비교는 §8에서 별도로 요구한다.

## 8. 실제 29대 판에서 반증할 사전등록 실험

### 8.1 비교 팔의 공정성

| 팔 | 변경 | 반드시 고정할 요소 |
|---|---|---|
| A | 기존 배차 그대로(무예약), 공통 보호 요청은 관측만 | 기준 엔진, 외생 수요, 29대, 기존 재고 및 도크·운전·적재 모델, 장부, 지평 |
| B | 이미 발행한 상류 중 우선 선두 1개 보호(EASY 유추) | A의 후보 생성기/점수/법적·물리 검사, 같은 예측기 및 요청 분모 |
| C | 이미 발행한 상류 전체에 공동 달력(conservative 유추) | B와 같은 후보/오차 정보·예산, 다만 보호 집합만 다름 |

엄격 FIFO는 별도 D 진단 팔로만 비교할 수 있으며 A 대신 사용하지 않는다. A가 미래 약속을 실제로 발행하지 않으므로 공통 적격 요청의 exogenous shadow 마감 P^0를 생성·동결하여 전체 비교에 사용한다. B와 C의 발행률, 초기 실현 불능, 미시작, 취소, 공통 목표 위반, 실제 발행 약속 위반을 각각 측정한다. C의 약속 발행을 거부했거나 horizon 밖으로 보냈다면 그 요청을 분모에서 빼면 안 된다. 이 설계는 기존 X003 비교를 유지하되, 원약속만 맞추고 경제성을 악화시키는 반례를 평가에 추가한 것이다. 내부 기준 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

실험의 결정 시점에 관측 가능한 정보만 사용한다. 같은 난수 시드를 줘도 이벤트 순서가 바뀌면 난수 호출 순서가 달라질 수 있으므로 가능한 한 외생 난수는 시드, 요청 ID, 사건 종류, 구간/정차 ID 등에 대응시킨 공통 테이프로 봉인한다. 정책으로 인해 발생하는 내생적 대기시간은 동일 실측값으로 강제로 덮어쓰지 않고 실제 모델대로 발생시킨다. 내부 과제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md .

### 8.2 필수 스트레스 격자(제안 수치, 경험적 범위 아님)

| 스트레스 | 의도 | 지켜야 할 비교 조건 |
|---|---|---|
| 시간 oracle | 정확 상한 내 불변식 검증 | 실제 정책 성능 근거와 분리 |
| 실제 기존 예측 | 채택용 주 효과 | 결정 시점 관측만 제공 |
| 예측 배율 0.75,1.25,2 | 과소/과대추정의 비대칭 | 외부 실제 duration은 같은 세 팔에서 동일 |
| 특정 도크 서비스 지연 +30,+120틱 | 조건부 군집 충격 및 휴식 경계 | 시드별 같은 외생 충격을 부여하는 명시적 대안 판 |
| 희소 호환 트레일러 / 운전자 | 전체 차량수와 실질 풀의 차이 | 기존 제약 변경 금지; 해당 입력을 가진 별도 판으로 정의 |
| 조기 완료와 예상상 여유 | E^0→E^b 조기 공급 기회 손실 | 예정된 P^0 이행과 별도 지표 |
| 예약 연속 발행·후보수 budget | 누락/시간초과/유휴 | 기존 budget을 기록, 새 hard-coded 보호 수를 채택하지 않음 |
| 동일 tick 종료·배차·휴식 | 이벤트 순서가 정책 차이로 오인되는지 | 기존 이벤트 순서를 동결한 주 실험, 순서 변경은 별도 시험 |

스트레스 크기는 연구자가 시험을 위해 결정한 값이며 외부 산업 측정 범위가 아니다. 사용자가 지정하지 않은 가정으로 표시한다. 실제 편향 분포, 도크별 지연 상관, 독립 트레일러 데이터, 기존 판정의 정확한 비용/정시율 한계 수치: not found.

### 8.3 원래 장부와 지표

기존의 총비용 C는 정지·지각·차량 임금/연료/감가·기타 기존 비용·재고 등의 기존 합계를 그대로 사용한다. 비용 단위 G, 시간 단위 틱. o는 작지 ID, d_o는 due, c_o는 닫힌 시각, Q_o는 기존 주문 수량, λ_o는 기존 지각 단가 G/(수량·틱), H는 원래 실행 지평.

$$
C_{\rm late}=\sum_{o\ {\rm closed\ by}\ H}\lambda_o Q_o\max(0,c_o-d_o),\qquad
C_{\rm stop}=\sum_{p,t}k_{p,t}I^{\rm stop}_{p,t}.
$$

k_{p,t}는 기존 정지 단가 G/틱, I는 실제 기존 정지 판정의 지시자. 기존 OTIF 정의의 due 포함 경계(코드의 원정의를 따름)를 T_H={o: due inside run}으로 놓으면

$$
OTIF=\frac{\sum_{o\in T_H}\mathbf1(o\ {\rm closed\ by\ }d_o)}{|T_H|}.
$$

미완료 작지 비용 0이라는 내부 장부 문제를 숨겨 정책을 유리하게 평가하지 않는다. 보조 진단 L_H=Σ_{o open,d_o<=H}λ_oQ_o(H−d_o)와 미완료·지각 작지 수를 공개한다. 이 값은 원래 C에 합산하지 않는다. 기존 장부와 별도로 C+L_H를 탐색한다면 명시적인 대안 장부라고 표시한다. 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

| 비판 관점에서 추가할 계측(제안) | 정의 |
|---|---|
| 원약속 위반률 | M/N, N=지평 안에 도래한 공통 적격 원요청 수; 미시작 포함, N=0은 N/A |
| 발행률 및 초기 실패 | 실제 발행/공통 적격 수, initial infeasible count를 별도 기록 |
| 예약 위반 원인 | 기존 점유 초과, 신규 백필, 화물/도크 준비, 법정휴식, 검색 누락, 동시성 등 원인별 수 |
| 보호된 실제/조기 기회 | 원약속 대비 지연, 동일 snapshot에서 검증한 무후보 조기 시작 E^0 대비 후보 삽입 후 E^b의 양의 차; 후자는 계획 진단이지 실제 반사실 결과 아님 |
| 차량 생산적 이용 | 실제 화물을 운반한 주행 truck-tick/(29×H), 빈 운행/도크 대기/휴식/유휴를 분리 |
| 과보호 | 예약 검사로만 거부된, 다른 모든 기존 조건을 만족했던 후보 수/그러한 전체 즉시 가능 후보 수 |
| 자원 분리 | 각 유형별 점유 틱/유형별 관측 가능 자원시간; 트랙터, 트레일러, 운전자, 도크를 동일 대수 분모로 계산 금지 |
| 신규 막힘 | 기존 blocked 정의로 기준 A의 집합 B_A(s)와 대안 B_P(s)의 차집합 B_P(s)∖B_A(s) |
| 신규 법/물리 위반 | 동일 기존 검사기의 위반 사건 집합 차이; UNKNOWN 분리 |
| 지연 분포 | 공통 요청 및 주문 단위 평균/중앙/상위분위와 시설별 결과; 지평 미완료는 별도 하한 보고 |
| 시간 예측 보정 | 상한 초과 건수/해당 상한을 실제 사용한 건수; 수락된 후보·혼잡군·시드별 보고 |

### 8.4 짝 비교와 실패 선언

시드 i의 동일 29대 A 대비 P∈{B,C}에 대해

$$
d_i^C=(C_{P,i}-C_{A,i})/C_{A,i},\quad
d_i^O=100(OTIF_{P,i}-OTIF_{A,i}),\quad
d_i^M=M_{P,i}-M_{A,i}.
$$

비용은 무차원 상대차(×100%로 표시), OTIF는 %p, miss는 건수. C_A=0이면 기존 계약의 대체 정의를 사용하거나 비율 N/A. 시드 단위 paired interval을 사전등록하고, 주문 단위 IID로 표본을 부풀리지 않는다. 원계약의 δ_C,δ_O 정확한 임계값 not found. Q122 연구 요청을 읽었으나 수치 판정 계약 자체는 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md . 실제 계약이 수치 및 신뢰구간·시드별 조건을 정하면 그것이 우선이다.

다음은 반증 및 채택 보류 조건이다.

1. 정확 상한 모드에서 이미 발행한 보호 약속을 한 건이라도 백필로 밀거나, 원약속 보존 공동 witness가 없는데 수락하면 구현 실패. 발행·검색 누락도 기록.
2. 실제 오차 및 사전 정의한 스트레스에서 공통 upstream miss가 줄지 않거나 위험 목표를 충족하지 못하면 보호의 실효성 가설 미충족.
3. miss는 감소해도 기존 비용/OTIF 판정 계약에 위배되면 채택 실패. 예를 들어 기존 계약이 단측 경계 평가를 허용한다면 UCB(d^C)<=δ_C 및 LCB(d^O)>=−δ_O를 모두 만족해야 한다. 단순히 유의한 악화가 검출되지 않았다는 결과는 비열등성의 증명이 아니다.
4. 새로운 막힘 작지 ID, 새로운 법적/물리 위반은 기존 제로 허용 관문으로 평가한다. 총량 개선으로 상쇄하지 않는다.
5. 미완료 주문 제외, 원약속 시간 덮어쓰기, 새 발행 거부로 miss 분모 축소, 유리한 시드 제거, 실제 시간을 예측값으로 누설, 기준판 변경은 비교 무효.
6. 전체 탐색이 계산 budget을 넘거나 상태 스냅샷이 불일치하면 안전성 UNKNOWN으로 처리하고 실패 원인을 기록. 이 경우 더 제한적인 예약 정책이 경제적으로 불리해질 수 있음을 별도 계측한다.

| 실제 판 확인 표 | 무예약 A | 선두 하나 B | 전체 보호 C |
|---|---|---|---|
| 29대 동일 시드 전체 실행 수 | not found | not found | not found |
| 원약속 위반/공통 분모 | not found | not found | not found |
| 총비용 및 상대차 CI | not found | not found | not found |
| OTIF 및 %p CI | not found | not found | not found |
| 새 막힘·법/물리 위반 | not found | not found | not found |
| 채택 | 기준 재현 필요 | 미판정 | 미판정 |

이 표에 §7 toy 지각비·toy OTIF 수치를 채워 넣어서는 안 된다. 일반 보고서의 내부 15짝 복귀 선택 결과 또한 여기의 실측값이 아니다.

## 9. 조건에 따른 채택 반대와 예외

[유도/쟁점] 무예약 배차가 이미 유연한 work-conserving 방식이며, 대부분 투어가 각자 다른 차량/트레일러를 사용할 수 있고 상류 출발 시각의 여유가 많다면, 보호 달력의 추가 제약은 현재의 좋은 작업을 막는 방향으로 작용할 수 있다. 이는 최적화의 feasible-set 관점에서 이해된다. 반대로 상류 요청이 특정 희소 조합을 공유하고 후속 생산의 정지 비용이 높으며, 낮은 위험으로 미래 자원을 확보할 수 있을 때 무예약 배차의 장기 손실이 발생할 수 있다. 해당 조건의 실제 존재와 경제 효과 크기는 별도 계측 없이는 알 수 없다.

EASY의 선택 조건은 아직 보호 요청이 한 건뿐이거나 보호하지 않은 요청의 지연이 수용 가능하다는 계약이 명시될 때이다. 이미 여러 상류 약속이 있다면 선두 하나만 보호하는 방식은 계약상 정의 자체를 충족하지 않는다. 전체 보호는 모든 약속의 공동 가능성이 실제로 있으며 예측 위험과 경제성 관문을 통과할 때만 가능하다. 이 결론은 다음 비교 연구의 조건 의존성과 공식 구현 한계를 물류판으로 옮긴 가설이다. https://www.cse.iitb.ac.in/~varsha/allpapers/softwarePerformance/expPerfEval.pdf ; https://www.usenix.org/publications/library/proceedings/als00/2000papers/papers/full_papers/bode/bode.pdf ; https://support.schedmd.com/show_bug.cgi?id=20950 .

## 10. 미확인 사항과 조사자 선택

| 요청 사항 | 이번 결과 / 한계 |
|---|---|
| 기존 일반 보고서 | GitHub로 실제 파일 읽음; source 목록 대조하여 다른 연구 중심 |
| 백필 vs FIFO 및 동일 스케줄러 무백필 | Bode 표 1 직접 본문 확인. 분산·p-value not found |
| 문헌의 부정·null·역전 | Feitelson 2005 원문, Tsafrir & Feitelson 2006 두 원문 확인; 모든 원시 trace 재실행 not found |
| Slurm seed 문서 2건 | 직접 열람. 티켓 20950의 공급자 수정 설명 확인; 소스 빌드/회귀시험은 not found |
| Array 2026 seed | 출판사 검색 노출 초록 확인, 원문 직접 열람 cache miss; 전체 표·코드 not found |
| 확률·교통 | 4OR 공개 HTML 원문, 조건부 커버리지 저널 초록 확인 |
| PDF 시각 검사 | Simakov 2017 첫 페이지 screenshot 성공. Bode, Feitelson, Tsafrir 두 PDF는 screenshot cache miss여서 텍스트 근거만 사용 |
| 기타 도구 | DR_EVT 직접 페이지 열람 실패, 검색 색인 후보로만 표시; 실제 실행·라이선스 not found |
| 실제 29대 TAKT 실험 | not found. 엔진과 예약 패치, 실제 원시 판, 물리·법 상태 데이터에 실행 접근이 확인되지 않음. 가상의 29대 틱 루프 12조합만 별도 실행 |
| 합성 시험 가정 | 두 활성 차량, 27대 배경, 6개 주문, 30틱, 선택한 due/시간·단가, 선두 U1을 조사자가 설정; 사용자 지정 실제 값이 아님 |
| 표준 산업 자료 | 자동차 상류 투어에 EASY를 적용한 독립적인 현장 비교, 공장별 보정 계수, 실측 정지/정시율/비용 이득: not found |
| 비열등 판정 계약 수치 | 기존 정확한 비용 허용상한/OTIF 마진 및 새 막힘 판정 구현: not found. Q122는 질문 문서. 임의 수치 채택 금지 |

## 11. 권고–출처 대응표 (최종)

| 이 시각이 우리 판에 바꾸는 것 | 지지하는 근거 URL(전체) |
|---|---|
| 엄격 FIFO 효과와 기존 배차 대비 예약의 증분 효과를 분리하고, 원약속 보존뿐 아니라 조기 공급 기회 손실도 검사 | https://www.usenix.org/publications/library/proceedings/als00/2000papers/papers/full_papers/bode/bode.pdf |
| 평균 하나가 아닌 길이·자원형·공장별 효과를 내고 정확 예측만으로 채택하지 않음 | https://www.cse.iitb.ac.in/~varsha/allpapers/softwarePerformance/expPerfEval.pdf |
| 배율 오차 외에 실제 관측 기반 편향·둥근값·과소추정·군집 충격을 검증 | https://dants.github.io/papers/BackfillDyn06IISWC.pdf ; https://link.springer.com/article/10.1007/s10288-021-00476-z |
| 실제 수요 burst 제거 금지, 별도 층화·공통 시드로 민감도 검증 | https://perso.ens-lyon.fr/loris.marchal/scheduling/feitelson-flurries-backfilling.pdf |
| 개별 분위수 성공과 공동 약속 성공을 분리, 확정 상한 없으면 확률 보장으로 표시 | https://doi.org/10.1093/imaiai/iaaa017 ; https://slurm.schedmd.com/reservations.html |
| 미래 호환성 재검사, 검색 누락·UNKNOWN·동일 틱 동시성 검증; 우선순위를 보장으로 착각 금지 | https://support.schedmd.com/show_bug.cgi?id=20950 ; https://slurm.schedmd.com/slurm.conf.html |
| 정차 후 화물·트레일러·운전자와 공동 witness를 재검사; 물리·법 위반으로 예약 회복 금지 | https://link.springer.com/article/10.1007/s10288-021-00476-z ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 공개 scheduler 시뮬레이터는 단위시험 보조로만 활용, 실제 판 검증을 대체하지 않음 | https://www.dcs.warwick.ac.uk/pmbs/pmbs17/PMBS17/papers/paper12.pdf ; https://doi.org/10.1145/3491418.3535178 ; https://github.com/nsimakov/slurm_simulator |
| 공통 원약속 miss 감소와 기존 비용·OTIF·신규 막힘을 동시에 평가, 기존 장부 수정 금지 | 본 보고서 §7 실행 반례 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md |

**최종 판정:** EASY 또는 conservative 달력은 조건부 실현가능성 검사 도구로서 검토할 가치가 있으나, 트럭의 시간 초과를 HPC처럼 집행할 수 없고 여러 자원이 상태를 공유하므로 무조건적 보호는 성립하지 않는다. 특히 기존 약속을 지켜도 조기 공급 기회를 잃거나 다른 작지를 막아 기존 장부와 OTIF가 악화할 수 있다. 실제 29대 동일 시드 실험에서 이러한 반대 증거를 통과하기 전에는 채택하지 않는다.
