---
id: Q135-webgpt-adjacent
question_id: Q135
domain: logistics
source: webgpt-adjacent
title: 확률적 재고 경로 문제 — 보완 품목과 차량 대수 한도
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q135 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q135 심화 연구 — 다른 산업의 희소 자원 배분, 조립 재고 제어, 동적 배차에서 가져올 것 (2021–2026)

조사 기준일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이션. 관점: 이웃 분야 및 최근 동향에 한정한다.

## 0. 조사 범위, 기존 보고서와의 차이, 결론

선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q135/webgpt.md (master, 읽은 blob SHA 9d8fcfeb673572e2974481a1ecfce56022e4ccba). GitHub 플러그인으로 실제 파일을 조회하여 구성과 출처를 비교했다. 이미 수록된 Coelho의 SIRP/MMIRP, Chitsaz의 ARP, Renault LNS, DIMACS IRP, 표준 BOM 모형, 반사실 정지·지각 장부, 투어 제한 마스터와 ALNS, 기존 B0–B5 실험 설계의 일반론을 재조사하지 않는다. 본문의 외부 논문 및 공개 벤치마크는 해당 보고서의 출처 목록에 없던 자료를 중심으로 선정했다.

**핵심 결론: 기존의 투어 실행/보류 비교에 세 가지를 추가하는 것이 가장 유망한 연구 순서다. (1) 주문별 자재 조립 제약을 유지한 채 리드타임에 따라 달라지는 재고 목표를 추적한다. (2) 투어가 끝나는 위치·시각·남은 운전시간에 따라 차량의 미래 기회비용을 다르게 평가한다. (3) 학습을 쓰더라도 물리적으로 실행 가능한 후보와 조합 최적화 층을 남겨 두고 학습은 미래 비용의 추정 또는 후보 탐색에 집중한다.**

이 결론은 ATO의 확률적 목표 추적, 온라인 광고의 자원 가격, 구호 수송의 사후 상태 가치, 당일 배송의 조합 최적화 결합 학습을 연결한 연구 가설이지 TAKT에서 검증된 효과가 아니다. 각 근거는 다음 원전이다.

- Reiman, Wan, Wang (2023, 온라인 2022), *Stochastic Systems* 13(1), 128–180. https://doi.org/10.1287/stsy.2022.0099
- Balseiro, Lu, Mirrokni (2023, 온라인 2022), *Operations Research* 71(1), 101–119. https://doi.org/10.1287/opre.2021.2242
- de Jong, Aslan, Bakir (2024), *Transportation Research Part C* 163, 104625. https://doi.org/10.1016/j.trc.2024.104625
- Baty, Jungel, Klein, Parmentier, Schiffer (2024), *Transportation Science* 58(4), 708–725. https://doi.org/10.1287/trsc.2023.0107

가장 가까운 데이터는 조립 또는 다품목이라는 이유만으로 선택하지 않고, 검증하고자 하는 요소별로 선정한다. 동적 주문 공개와 실행시간은 EURO–NeurIPS 2022, 이동시간의 확률적 분포 변화는 SVRPBench(2025), 실제 방문 순서와 시간창은 Amazon Last Mile(2021 경진대회, 2024 권호 논문), 재고 정책의 동일 환경 비교는 gym-invmgmt(2026 프리프린트)가 유용하다. 출처: https://proceedings.mlr.press/v220/kool23a.html ; https://arxiv.org/abs/2505.21887 ; https://doi.org/10.1287/trsc.2022.1173 ; https://arxiv.org/abs/2605.11355 .

**근거 판정 규칙**

- [정리] 원전이 증명한 결과. 반드시 원전 가정을 유지한다.
- [보고] 원전 저자의 수치 실험·경진대회·데이터 명세. 독립 재현 아님.
- [실무 후보] 여러 분야에서 쓰이는 구성 방식 또는 도구. TAKT 성능 보장 아님.
- [제안] 연구자가 TAKT의 제약에 맞추어 새로 구성한 식·실험·예시. 외부 수치로 표시하지 않는다.
- [not found] 필요한 수치, 상세 알고리즘, 허가, 검증 데이터를 이번 검색에서 확인하지 못함. 존재하지 않는다는 단정이 아니다.

조사 방식: 일반 웹 검색으로 출판사 HTML, 학술대회 공식 페이지, 대학 연구 포털, 저자 저장소·데이터 카드를 열어 교차 확인했다. Reiman 등의 원전 본문 2·8·9절과 Geevers 등의 본문 5절, 공개 데이터 및 평가 도구 README를 직접 확인했다. 일부 출판사 본문은 403/429, 일부 공식 페이지는 502/cache miss였으므로 공개 초록·기관 메타데이터만 읽은 연구는 명시한다. PDF 검색 결과가 발견되었으나 원문 표의 페이지 이미지까지 판독·확인하지 못한 수치는 인용하지 않았다. Deep Research 도구는 사용하지 않았다. 실제 TAKT 코드 및 시뮬레이터 실행, 논문 코드 설치, 실데이터 다운로드 검증은 하지 않았다.

## 1. (a) 다른 분야에서 공통으로 발견되는 결정 문제

### 1.1 대응 관계: 모든 분야가 같은 IRP인 것은 아니다

| 이웃 분야 | 공통 결정 / 그 시점에 보이는 정보 | 가져올 아이디어 | 그대로 가져오면 안 되는 가정 | 원전 |
|---|---|---|---|---|
| 조립 주문형 재고제어(ATO) | 현재 부품 재고, 백로그, 운송 중 물량, 서로 다른 리드타임; 보충량과 공유 부품 배분 | 고정 재고목표 대신 확률적 상태 목표 추적 | 생산시간 무시, 무제한 공급, 확정 리드타임, 장기 평균 | https://doi.org/10.1287/stsy.2022.0099 |
| 전자상거래 당일 배송 | 현재 공개 주문, 시간창, 이후 수요 분포; 지금 발송할 주문과 보류할 주문 | 파동별 출발, 시나리오 투표, 학습 가격 + 정확한 제약 | 각 배송은 독립 수요이며 공통 부품 결합이 없음 | https://doi.org/10.1287/trsc.2023.0107 ; https://proceedings.mlr.press/v220/kool23a.html |
| 택배 수거 | 진행 경로, 잔여 용량, 취소·새 요청의 공개 이력 | 향후 요청에 용량을 남기는 사후 상태 압축 | 물량 예산을 BOM 완결성과 동일시 | https://doi.org/10.1007/s10696-024-09551-z |
| 승차공유 | 시간대·지역별 수급, 차량 위치, 교통시간 | 도착 위치/시간의 미래 가치, 빈 차 재배치 | 승객 서비스 수익 = 공장 정지 절감이라는 가정 | https://doi.org/10.1016/j.trc.2025.105217 |
| 구호·의료 이동 서비스 | 현재 발생한 긴급 수요, 위치, 미래 발생 가능성 | 대기시간 비용, 선제 대기 위치의 ADP | 환자 긴급도/차량 모델과 자동차 원가의 직접 치환 | https://doi.org/10.1016/j.trc.2024.104625 |
| 혈액 공급망 | 기증 공급, 병원 수요, 유효기간, 이동시간 불확실성 | 불확실성의 공동 충격, 서비스와 생산·배송 분해 | 혈액형 대체 가능성, 폐기, 수요 거절이 부품 BOM과 동일하다는 가정 | https://doi.org/10.1016/j.ejor.2025.05.036 |
| 온라인 광고·수익관리 | 순차 도착 요청의 보상/자원소비, 남은 예산 | 자원 희소성에 따른 동적 가격 | 한 번 쓰면 사라지는 예산과 돌아오는 차량의 동일시 | https://doi.org/10.1287/opre.2021.2242 |
| 제어공학 | 관측 상태, 모델, 제약, 예측 오차 | 종단 상태 비용, 재계획, 안전한 실행 가능한 첫 행동 | 연속 선형 계의 안정성 정리를 불연속 DES에 직접 적용 | https://sites.engineering.ucsb.edu/~jbraw/mpc/index.html ; https://doi.org/10.1002/oca.3162 |
| 통계·예측 | 예측 당시 공개 데이터, 뒤늦게 관측된 실현치 | 온라인 예측구간 보정, 분포 이동 감시 | 주변 예측구간 coverage = 공동 키트 서비스 확률 | https://www.jmlr.org/papers/v25/22-1218.html |
| 다단계 재고 학습 | 재고, 파이프라인, 수요 상태, 생산·출고 상한 | 저차원 정책 + 실행 가능성 보정, 잔차 학습 | 독립 재고 위치 보충만으로 공장·차량·도크 문제 해결 | https://doi.org/10.1007/s10100-023-00872-2 ; https://arxiv.org/abs/2605.11355 |

### 1.2 TAKT에서 이 연구가 바꾸는 결정량

[사용자/프로젝트 자료] Leipzig 판의 1회 실행은 24,780틱, 1틱=30초(약 8.6일). 다른 판은 BMW Regensburg/Leipzig, Škoda Mlada Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 등을 참고한다. 공장 배치는 수요, 가용 라인, 모든 BOM 부품을 필요로 한다. 프로젝트 내부 브리프 00-PROJECT-BRIEF.md(2026-11-28)는 정지 약 54%, 지각 약 32%의 비용 구성, 빈 복귀 제거 실험, 종료 시 열린 작지의 미청구 지각, 부분 재실행의 가능성과 전역 결합 시 빠른 분기를 보고한다. 모두 잠정 내부 측정이지 공개 실측이 아니다. 외부 검증 출처는 not found. 사용자 제공 원장 정의를 그대로 유지한다.

[제안] 판단 시점 t의 공개 정보집합을 F_t, 현재 상태를 S_t라 한다. 본 보고서의 추가 상태는 다음과 같다.

| 추가 상태 | 단위 | 생성 방법 | 이용 금지 데이터 |
|---|---|---|---|
| 부품별 목표 위치 T_{ip}(t) | 개 | 공개된 생산 계획, 리드타임 분포, WIP, 공통 충격을 이용한 계획 계산 | 실제 미래 생산 완료·미공개 작지 |
| 차량별 예상 해제 상태 v' | 위치, 틱, 운전/휴식 잔여틱, 잔여 적재 | 현재 확정 행동 및 계획 시나리오 | 평가용 시드가 미리 정한 실현 이동시간 |
| 도크별 자원 예약 | 틱·도크 수 | 현재 가용 및 확정 예약 | 타 정책의 미래 예약 |
| 부품 키트 부족의 공동 상태 | 배치 수, 예상 부족 지속틱 | BOM, 현재 실재고, 확인된 예약·도착 전망 | 원본 엔진의 비공개 미래 |
| 예측 잔차와 보정 상태 | 틱, 개, coverage | t 이전에 결과까지 공개된 예측–실현 짝 | 아직 완료되지 않은 이동의 최종 지연 |
| 시간예산/정책 확신 | ms, 비용단위 | 실행 프로파일, 후보 비교, 오차 추정 | 시험 결과를 보고 변경한 기준 |

최적화 단위는 물리 틱과 같을 필요가 없다. 차량 해제, 신규 작지 공개, 공급 완료, ETA 변동, 도크 예약 실패 등의 사건에서 호출할 수 있다. 단, 상태·후속 비용을 같은 30초 엔진으로 계산해야 한다. 이는 당일 배송의 파동형 결정과 MPC의 첫 행동 실행을 TAKT로 옮긴 설계이며, 사건 간격 및 실제 개선 수치는 not found. 근거: https://doi.org/10.1287/trsc.2023.0107 ; https://sites.engineering.ucsb.edu/~jbraw/mpc/index.html .

## 2. (b) 조립 재고에서 빌리는 것 — 확률적 목표 추적과 공유 부품의 배분

### 2.1 Reiman–Wan–Wang (2023): 목표를 추적하고, 경로 최적화는 따로 풀기

원전: Martin I. Reiman, Haohua Wan, Qiong Wang, “Asymptotically Optimal Inventory Control for Assemble-to-Order Systems,” *Stochastic Systems* 13(1), 128–180, 2023(온라인 2022). https://doi.org/10.1287/stsy.2022.0099 .

[정리] 일반 BOM, 제품 수요의 백로그, 서로 다른 결정적 리드타임을 가진 ATO에서 다단계 확률계획의 비용 하한과 이를 추적하는 정책을 제안했다. 리드타임을 증가시키는 특정 확산 척도에서 정책의 장기 평균 비용과 하한 사이 상대 격차가 0으로 수렴한다. 부품 공급용량 제한은 없고, 최종 조립 시간은 무시할 수 있으며, 확률적 리드타임·소실 판매·부패에 대한 정리로 확장되지 않는다(원전 1·2·5–9절). https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 .

[제안] 원전의 추적 개념을 유한 차량 시스템의 상위층에만 적용한다. t의 제품별 예상 미충족 배치벡터 B_t^*, 부품별 계획재고 위치 T_t^*를 얻기 위한 작은 확률계획을 구성한다. 구체 구현의 한 형태는

$$
\min_{q,u,z}\ \sum_{\omega=1}^{M}p_\omega
\left(\sum_{\tau=t}^{t+L-1}
[h^\top I^\omega_\tau+b^\top B^\omega_\tau]
+\Phi(S^\omega_{t+L})\right),
$$

$$
A u^\omega_\tau\le I^{\omega,\mathrm{avail}}_\tau,\quad
I^\omega_{\tau+1}=I^\omega_\tau+q^\omega_{\mathrm{arrive},\tau}-Au^\omega_\tau+\text{생산 완료/기타 보존 항}.
$$

A는 BOM 행렬[개/배치], u는 배치 수, I는 가용 재고[개], B는 미충족 배치 수[배치], q_arrive는 입고량[개], h와 b는 각각 비용단위/(개·틱), 비용단위/(배치·틱), p_omega는 합이 1인 시나리오 가중치, L은 계획틱, Phi는 종단 비용[비용단위]이다. z는 아직 도착하지 않은 WIP/예약 또는 배분 결정의 보조 변수로, 실제 사용 시 보존 제약을 포함한다. 위 식은 원전의 수식을 전재한 것이 아니라 TAKT용 상위 재고계획의 스케치다. 여기서 b는 정지비와 동일하지 않으므로 원장에 더하면 안 된다. 배차 후보 생성용 대리 목적에 한한다.

계획에서 필요한 부품 목표를 다음과 같이 정의할 수 있다.

$$
IP_{ip}(t)=I^{\mathrm{avail}}_{ip}(t)+Q^{\mathrm{confirmed,in}}_{ip}(t)-Q^{\mathrm{committed,out}}_{ip}(t),\qquad
d_{ip}(t)=[T^*_{ip}(t)-IP_{ip}(t)]_+.
$$

IP는 재고 위치[개], Q는 미래 확정 수송 수량[개], d는 목표 부족량[개]. 예약이 I_avail에서 이미 공제된 경우 Q_committed,out에 다시 넣지 않는다. 목표가 단일 숫자라 해도 도착 가능시간을 별도 보존한다. 차량 후보 생성 시 d>0만을 강제하지 않고 긴급 BOM 결합, 미확정 ETA, 상류 완료 조건을 확인한다. 목표는 명령이 아니라 기준 신호이며 하위의 제한 차량·도크·운전시간 문제에서 충족 불가능할 수 있다.

원전 8절의 비교 척도는 다음과 같다.

$$
g=(C_{\rm sim}-\underline C_{\rm SP})/\underline C_{\rm SP}.
$$

C_sim은 장기 평균 재고비용, SP 하한은 같은 조건의 장기 평균비용 하한(양수). [보고] 논문은 케이스별 30회, 실행 길이 150,000–600,000 시간단위, 더 긴 리드타임의 최소 1,250배, 처음 10%를 워밍업으로 제외한 비교를 실시했다. W 시스템은 공용 부품과 전용 부품을 포함하며 리드타임과 비용조건을 변동시켰다. 이 설정은 8.6일 유한 장부와 목적·시간척도가 다르다. 논문 표의 세부 격차 범위를 독립 확인하지 못했으므로 not found로 둔다. https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 .

**전이 판정:** 재고 목표를 리드타임별로 변화시키고 추적 오차를 관측하는 아이디어는 높음. 원전 최적성 정리의 TAKT 전이는 불가. 동일 확률계획을 30초마다 풀 필요도 없다. 부품의 리드타임 계층 수가 많을 때 원전도 계산 복잡성을 남은 문제로 지적한다. 따라서 목표 갱신 주기와 실제 배차 갱신 주기를 분리하고 목표 오래됨(age)을 로그에 남긴다.

### 2.2 2025년 공유 부품 W 시스템: 가격 또는 납기만으로 줄을 세우는 조건

Man Yu, Shaohui Zheng, Jiguang Chen (2025), “Joint Order Fulfillment and Inventory Management in Assemble-to-Order Generalized W Systems,” *Operations Research* 73(4), 1805–1824. https://doi.org/10.1287/opre.2021.0281 ; https://ideas.repec.org/a/inm/oropre/v73y2025i4p1805-1824.html .

[정리, 초록 확인] k개의 제품이 한 공용 부품과 각 제품 전용 부품을 사용하고, 주기적으로 재고·충족을 결정하는 generalized W 시스템에서 이익 마진 내림차순의 nested fulfillment를 분석한다. 두 제품 W 시스템의 최적 충족은 nested이다. 제품이 두 개를 넘으면 일반적으로 최적이라고 할 수 없고, 논문은 충분조건 및 고수요 점근 영역을 제시한다. 상세 충분조건의 수식과 표는 원문 접근이 막혀 not found.

TAKT에서 비교할 단순 예시(연구자 생성, 실제 현장 수치 아님): 세 종류 작지가 공통 A와 서로 다른 B,C,D를 필요로 하며 A가 1배치분만 남아 있다. 두 작지에 A를 동시에 할당할 수 없다. 단순 긴급 순위가 아니라 가능한 배분 u를 아래처럼 함께 풀어 볼 수 있다.

$$
\max_{u}\sum_g w_g(t)u_g,\quad
\sum_g A_{pg}u_g\le I_p^{\rm avail},\quad
0\le u_g\le D_g,\quad u_g\in\mathbb Z.
$$

w_g는 예상 정지·지각 감소[비용단위/배치], D_g는 공개된 시작 가능 수요[배치]. w_g를 단순 이익 마진으로 대체하지 않는다. 실제 생산 순서가 고정되어 있다면 u는 제어 행동이 아니라 예측에서 허용된 기존 생산의 결과여야 한다. 세 제품 이상에 nested 정리가 일반화되지 않는다는 사실이 이 제한의 중요한 동기다. 원전에는 TAKT의 복수 생산단계·차량·가동시간이 포함되어 있지 않다.

## 3. (b) 경제학·승차공유·수거에서 빌리는 것 — 차량 시간 가격은 상태 의존적이어야 한다

### 3.1 온라인 자원 할당의 동적 가격

Balseiro, Lu, Mirrokni (2023), “The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems,” *Operations Research* 71(1), 101–119 (온라인 2022). https://doi.org/10.1287/opre.2021.2242 ; 대학 연구 설명 https://business.columbia.edu/faculty/research/best-many-worlds-dual-mirror-descent-online-allocation-problems ; 앞선 공개 학회 논문 https://proceedings.mlr.press/v119/balseiro20a.html .

[정리, 공개 초록·학회 자료] 순차 도착하는 요청의 자원 소비와 보상을 관찰하고, 유한 예산을 고려하여 선택한다. 자원별 쌍대 가격을 온라인 갱신하는 방법은 특정 독립·동일분포 및 비정상 확률 입력에서 점근적 성능 결과를, 적대적 입력 모형에서는 경쟁비 결과를 가진다. 예산과 지평선의 스케일 및 원전의 입력모형 가정이 필요하다. 차량은 사용 후 돌아오는 순환자원이므로 이 결과는 TAKT에서 성립한다고 주장할 수 없다.

온라인 자원 할당의 전형적 표현(원전 아이디어의 재구성):

$$
\max\sum_{t=1}^{N}r_t(a_t),\qquad
\sum_{t=1}^{N}g_t(a_t)\le B.
$$

r_t는 보상[비용단위], g_t는 자원소비 벡터[자원별 단위], B는 기간 총예산. 쌍대가격 lambda_j는 비용단위/자원단위이다. 유클리드형 갱신 예시:

$$
a_t\in\arg\max_{a\in{\cal A}_t}\{r_t(a)-\lambda_t^\top g_t(a)\},\qquad
\lambda_{t+1}=[\lambda_t+\eta_t(g_t(a_t)-B/N)]_+.
$$

eta의 차원은 가격/자원단위로 잡거나 자원 소비를 정규화한다. 이 갱신은 예산 소모 방식의 개념 설명이다. 원전의 모든 정리·알고리즘을 복제한 것은 아니다. 종료까지 남은 예산을 위반하지 않는 행동 선택이 필요하다.

TAKT 전이: 단일 평균 truck-tick 가격 대신 지역 z, 향후 시간 구간 k의 차량 희소 가격 lambda_{zk}, 도크 희소 가격 mu_{ik}를 예측한다. 차량의 미래 해제 시각 및 위치를 반영한다.

$$
\lambda_{zk}^{(n+1)}=
\left[\lambda_{zk}^{(n)}+
\eta_k(D_{zk}^{(n)}-K_{zk}^{(n)})\right]_+.
$$

D는 계획상 차량점유[차량·틱], K는 현재의 확정 계획과 예측으로 얻은 공급 가능량[차량·틱], n은 계획 반복 번호이다. 실제 트럭 임금·감가는 별도 원가이며 lambda는 대리 목적의 희소성 신호이지 장부에 추가하는 비용이 아니다. 높은 lambda를 피하려고 위험한 미배송을 유도하지 않도록 BOM 핵심 작지의 최소 제약과 전체 엔진 비교를 남긴다. 원전 가정을 벗어난 이 갱신의 효과, 안정성, 최적 step size, 적용 가능한 30초 구간 크기는 not found.

### 3.2 도착 이후의 가치: 승차공유, 택배 수거, 긴급 환자 수송

(1) Yunping Huang, Nan Zheng, Zheng Huang, Enming Liang, Shu-Chien Hsu, Renxin Zhong (2025), “Data-driven optimization for ride-sourcing vehicle dispatching and relocation under demand and travel time uncertainty,” *Transportation Research Part C* 178, 105217. https://doi.org/10.1016/j.trc.2025.105217 . [보고, 출판사 초록] NYC 택시 데이터와 Manhattan 도로망으로 지역별 시간가변 교통과 수요를 고려한 배차·재배치 ADP를 검증했다. 평균 과거 이동시간을 쓰는 방법보다 시스템 수익 개선을 보고한다. 정확한 개선율, 원 코드·사용조건 및 차량 규모는 본문 미확인으로 not found.

(2) Yu Wu, Bo Zeng, Ming Jian (2025), “ADP- and rollout-based dynamic vehicle routing for pick-up service via budgeting capacity,” *Flexible Services and Manufacturing Journal* 37(2), https://doi.org/10.1007/s10696-024-09551-z ; 저자 초록 메타데이터 https://ideas.repec.org/a/spr/flsman/v37y2025i2d10.1007_s10696-024-09551-z.html . [보고, 초록 범위] 취소와 신규 수거 요청이 생기는 제한 용량 차량의 사후 상태를 미래 수요 용량 예산에 기반한 2차원 수치벡터로 압축한다. 모든 상태를 보존하지 않고 미래 사용 가능 자원을 압축하는 구조를 가져올 수 있다. 수치 격차, 원 코드·라이선스는 not found.

(3) Niels de Jong, Ayse Aslan, Ilke Bakir (2024), “Dynamic service of geographically dispersed time-sensitive demands,” *Transportation Research Part C* 163, 104625. https://doi.org/10.1016/j.trc.2024.104625 ; 저자 기관 연구 포털 https://napier-repository.worktribe.com/output/3644876/dynamic-service-of-geographically-dispersed-time-sensitive-demands . [보고, 출판사·기관 초록] 재난 이후 긴급 수요의 이동/대기 비용을 고려한 ADP-NN은 120개의 대규모 대표 인스턴스에서 계산량이 큰 직접 lookahead 대조와 비교하고 평균 12.77% 총비용 개선을 보고한다. 신규 수요에 대비해 특정 위치에서 대기하는 행동도 나타났다. 이 비율은 논문의 비교계약에만 해당한다. 정확한 비교 팔별 분모 및 시간분포, 재현용 코드와 인스턴스 라이선스는 본문 접근 제한으로 not found. 응급환자의 대기비용은 자동차 작지 비용으로 환산할 수 없다.

[제안] 사후 상태를 계산 가능한 값으로 만든다. 결정 시각 t, 실행 가능한 차량 투어 집합 a를 선택하고 실제 외생 충격을 보기 전 사후 상태 S_t^+=f^+(S_t,a)를 정의한다. 다음 결정 시점은 T(t,a,xi)일 수 있으므로 이산 사건의 시간 길이를 직접 반영한다.

$$
a^*(S_t)=\arg\min_{a\in{\cal A}(S_t)}
\left\{\widehat c(S_t,a)+\widehat V(S_t^+)\right\}.
$$

c_hat은 다음 평가 경계까지의 기대 증분 비용[비용단위], V_hat은 그 뒤 예상 비용[비용단위]. 같은 비용 구간을 중복 계상하지 않도록 c와 V의 시간 경계를 고정한다. 차량 해제 ETA, 지역별 여유 차량틱, 부족 키트 지속시간, 도크 대기, 남은 시간 H-t, 이미 지각한 미완료 작지 등을 특징으로 두고 V_hat=theta^T phi(S^+)의 작은 회귀부터 시작한다. 비용 예측값은 장부에 넣지 않는다.

예를 들어 a_1과 a_2는 모두 현 주문을 해제하며 직접비용이 같지만, a_1은 향후 두 조립공장과 가까운 도크에서 차량을 해제하고 a_2는 그 반대일 수 있다. 두 행동의 차이

$$
\Delta_V(a_1,a_2)=\widehat V(S^+_1)-\widehat V(S^+_2)
$$

를 저장하면 어느 도착 위치가 유용한지 직접 판단할 수 있다. 실제 엔진의 잠정 빈 복귀 제거 결과에서 비용 우열이 불명확하고 도크 대기가 늘었다는 사실(내부 브리프)은 이 항을 검증할 동기를 제공한다. 다만 위 세 외부 연구 중 어느 것도 그 내부 결과를 독립적으로 검증하지 않는다.

구현상 우선순위: (i) 지역별 가용 차량 시간 특징, (ii) 도착 이후 도크/휴식 제약, (iii) 키트 부족과 지역 차량 특징의 상호작용. 데이터가 적은 지역은 전체 평균으로 수축시킨다. 단순 truck-tick 가격과 ADP 둘을 처음부터 합치지 말고 독립 팔로 비교한다. 예측 차량가치가 이미 향후 배차 제약을 충분히 반영한다면 쌍대가격을 더하는 것은 동일 희소 비용의 이중 계산이 될 수 있다.

## 4. (b) 제어공학에서 빌리는 것 — 짧은 계획의 종단 상태와 실행 안정성

권위 있는 교과서: James B. Rawlings, David Q. Mayne, Moritz M. Diehl, *Model Predictive Control: Theory, Computation, and Design*, 2판, Nob Hill Publishing, 저자 배포 페이지(2026 표시) https://sites.engineering.ucsb.edu/~jbraw/mpc/index.html ; https://nobhillpublishing.com/mpc/index-mpc.html . 공급망 최근 응용: B. Jetto, V. Orsini (2024), *Optimal Control Applications and Methods* 45(5), 2383–2414, https://doi.org/10.1002/oca.3162 .

[실무 후보] MPC의 핵심은 유한 예측 구간을 최적화한 뒤 첫 행동만 실행하고, 새 정보로 다시 계산하는 구조다. Jetto–Orsini 연구는 부패율과 예측 오차가 있는 다단계 공급망의 분산형 MPC를 다루고, 수요 충족·과잉재고·채찍효과를 함께 다룬다(출판사 초록과 연구 서지). 실제 식별된 수치 범위 및 원 논문의 코드 사용조건은 not found. 연속 상태 공간의 제어안정성과 TAKT의 조합적 차량·도크 제약은 다르다.

### 4.1 계획 경계와 실제 종료 경계를 분리

[제안] 시각 t의 lookahead 길이 L, 실제 종료 H를 두고 L_t=min(L,H−t)로 한다. 현재 결정의 계획 비용을 다음처럼 쓴다.

$$
J_{t,L}(a_{t:t+L_t-1})=
{\mathbb E}_t\left[\sum_{\tau=t}^{t+L_t-1}\ell(S_\tau,a_\tau)
+\Phi_{t+L_t}(S_{t+L_t})\right].
$$

ell은 틱별·사건별 실제 평가 장부에 맞춘 증분비용, Phi는 계획창 이후의 추정 잔여비용이다. H 이전의 계획창에서는 다음 수요를 대비한 재고 위치, 가용 차량 및 WIP의 가치가 남아 있다. H에서 끝나는 유한 문제의 원장에 임의 종단 재고가치를 더하면 목적 자체를 바꾸는 것이므로 원 장부와 구분한다.

닫힌 작지만 지각비를 부과하는 사용자 원장은 열린 작지를 다르게 취급한다. 내부 브리프가 지적한 이 경계 문제를 진단하기 위해 발생주의 지각을 아래처럼 별도 기록한다(기존 보고서의 장부 정의를 변경하지 않음).

$$
C_{\rm overdue}(H)=\sum_{o:r_o\le H}\rho_o Q_o[\min(C_o,H)-d_o]_+.
$$

C_o는 완료틱(미완료시 무한대), d_o는 납기틱, Q_o는 주문수량[개], rho_o는 비용단위/(개·틱), r_o는 공개/릴리스틱. 기존 raw의 닫힌 작지 지각비 대신 C_overdue를 사용한 보정 장부를 별도로 기록한다. 이 식은 사용자 정의의 직접 귀결로 외부 계량 효과는 not found. 이후 Phi를 검증할 때 기존 부과분과 이미 발생한 미청구 지각을 V의 학습 타깃에서 중복시키지 않는다.

종단 기능의 비교:

| 변형 | 계획창 끝에서 보는 것 | 판정 |
|---|---|---|
| F0 | Phi=0; 다음 lookahead로만 대응 | 기존 짧은 계획 대조 |
| F1 | 공개 작지의 예상 추가 지각/부품 목표 오차 및 빈 차량 위치별 단순 잔여비용 | 계산 가능한 제어 근사 |
| F2 | 동일 시점의 실제 후속 엔진 궤적으로 학습한 Phi | 미래가치 예측, held-out 필요 |
| F3 | 모든 외생 미래를 알고 푼 참고 oracle | 실제 정책 금지, 별도 참고 |
| F4 | 고정된 공통 후속 규칙으로 추가 평가 구간 실행 | 원 종료 지표의 비용 전가 점검, 원장 변경 아님 |

F1~F4는 제안. F4는 각 정책에 다른 유리한 후속 규칙을 허용하지 않고, 기존 계약으로 비교한다. H 이후 외생 사건 테이프가 존재하면 같은 시드별 시나리오를 사용한다. 실제 확장 가능한 시간 길이와 종단 오차 범위는 not found.

### 4.2 과도한 재배차를 막는 동결 구간

새 ETA가 조금 움직일 때마다 전체 미래 경로를 바꾸면 이미 확정된 작업과의 일관성이 깨질 수 있다는 것은 모형 제약에서 직접 도출된다. [제안] 확정된 차량 이동과 상하차 예약을 실행 잠금(prefix)으로 유지하고, 미확정 suffix만 최적화한다. 재계획 이유와 수정 비용을 기록한다.

$$
J'(a)=J(a)+\kappa_1 N_{\rm reassign}(a)+\kappa_2 N_{\rm resequence}(a).
$$

N은 기존의 미확정 계획에서 차량 재배정/순서 수정 횟수, kappa는 비용단위/회. 실제 계약상 부과 비용이 아니라면 J'에만 쓰고 원장에는 쓰지 않는다. kappa는 고정 또는 별도 데이터로 추정, 실제 현장 보정값은 not found. 확정 prefix가 물리적으로 불가능해진 경우 예외 이유 및 복구 절차를 기록한다. 2026 프리프린트 Ardali, Knapp, “Dynamic Multi-Depot Vehicle Routing with Online Requests: Event-Driven Transformer–DRL and Rolling-Horizon Benchmarking,” https://arxiv.org/abs/2608.13799 는 고정 prefix/가변 suffix 및 재배정과 재순서의 분리 평가를 명시한다. 심사 상태는 not found. 저자 초록은 20 시나리오, 5개 독립 학습 실행에서 가장 가까운 실행 가능한 선택이 강한 대조였고 학습 정책의 우위를 보장하지 않았다고 보고한다. 이를 실제 공장 효과로 간주하지 않는다.

## 5. (b) 머신러닝·통계에서 빌리는 것 — 좋은 예측이 아니라 좋은 결정을 학습·검증

### 5.1 당일 배송 경진대회: 학습이 경로의 물리 제약을 대신하지 않도록 설계

Kool, Bliek, Numeroso, Zhang, Catshoek, Tierney, Vidal, Gromicho (2022), “The EURO Meets NeurIPS 2022 Vehicle Routing Competition,” *Proceedings of the NeurIPS 2022 Competitions Track*, PMLR 220, 35–49. https://proceedings.mlr.press/v220/kool23a.html . 공식 대회 및 순위: https://ortec.github.io/euro-neurips-vrp-2022/ ; https://euro-neurips-vrp-2022.challenges.ortec.com/ ; 공식 quickstart https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

[보고] 이 대회는 정적 VRPTW와 시각별로 주문이 공개되는 동적 VRPTW를 구분했다. 13주 동안 50개 이상 팀이 제출했다. 상위 참가 방법 중 OR와 ML을 결합한 방식이 있었다. 우승 팀 Kléopatra의 후속 학술지 논문 Baty 등 (2024), *Transportation Science* 58(4), 708–725는 조합 최적화 층을 학습 구조에 넣어 지금 보낼 주문을 결정하는 동적 VRPTW에 적용했다. 원전 저자 보고로 동적 부문 1위였으며 미사용 인스턴스·시나리오를 추가 평가했다. https://doi.org/10.1287/trsc.2023.0107 ; https://arxiv.org/abs/2304.00789 .

동적 부문 3위, 전체 2위 OptiML의 저장소 https://github.com/N-Wouda/Euro-NeurIPS-2022 는 미래 epoch 요청을 여러 번 모의 생성하고, 정적 솔버를 빠르게 실행한 결과를 모아 현재 공개 주문의 보류 여부를 정한다. 반드시 배송해야 할 요청과 자주 묶이는 요청을 우선 발송하며, 그렇지 않은 경우 보류하는 방법이다. README는 정적 솔버를 수백 ms에 실행했다고 서술한다. 실제 하드웨어와 전체 동적 p99, TAKT 한 호출 비용은 not found.

[제안] TAKT의 결합 투어 집합을 R, 조합 선택을 x_r∈{0,1}로 정의한다. 점수 계수 c_r를 거리나 고정 단품목 점수 대신 아래처럼 근사한다.

$$
\widehat c_r=w^\top f_r(S_t),\qquad
x^*(S_t)\in\arg\min_{x\in{\cal X}(S_t)}\sum_{r\in R}\widehat c_r x_r .
$$

f_r는 투어별 도착시각, 필요 키트, 예상 해제 차량 위치, 시간 여유 등의 특징; X는 차량·도크·공급 예약·법규·부품 호환성·생산 순서 등 하드 제약을 만족하는 투어 묶음. c_hat은 비용단위이며, 제약 만족은 학습에 맡기지 않는다. 각 r에 대한 선형 점수만으로 A/B 배송 결합 이득을 표현할 수 없다면 하나의 결합 투어 또는 상호작용 변수 y_rs=x_rx_s를 사용한다. 예컨대 r,s 동시 사용의 이익을 b_rs라 두고 목적에서 −b_rs y_rs를 반영하고 y_rs≤x_r, y_rs≤x_s, y_rs≥x_r+x_s−1을 추가한다. 공유 차량이면 X에서 제외된다. b_rs는 원 엔진의 동시 실행으로 추정하며 일괄 후보의 실제 비용으로 재순위화한다.

OptiML의 투표 방식에서 가져올 수 있는 단순 비교 정책은 다음과 같다.

$$
v_r=M^{-1}\sum_{m=1}^{M}{\bf1}\{\text{시나리오 }m\text{에서 }r\text{을 즉시 발송}\}.
$$

v_r는 무차원 빈도, M은 계획 시나리오 수. v_r가 임계값보다 크면 후보 마스터에 우선 포함하되, 반드시 납기/BOM을 위반하는 보류는 별도 제외하고, 시나리오마다 투어 ID를 같은 요청 묶음으로 정규화한다. 이 투표 자체는 최적 정책도 서비스 확률도 아니다. 빈도가 높더라도 동시에 여러 차량이 같은 재고를 가져갈 수 없다. 최종 제약 검사와 원 엔진 평가를 유지한다. M, 임계값, 실제 시간–품질 trade-off는 not found.

### 5.2 경제 예측의 decision-focused loss

Adam N. Elmachtoub, Paul Grigas (2022, 온라인 2021), “Smart ‘Predict, then Optimize’,” *Management Science* 68(1), 9–26. https://doi.org/10.1287/mnsc.2020.3922 .

[정리/보고] 비용계수 예측 자체의 오차보다 그 예측이 유발하는 최적화 결정의 손실을 학습하는 SPO와 볼록 대리손실 SPO+를 제시한다. 일정한 조건에서 통계 일치성을 분석했으며 최단경로 및 포트폴리오 문제에서 비교했다. TAKT의 비선형 미래 비용에 정리가 그대로 성립하지 않는다.

최소화 문제의 하나의 고정 tie-breaking 버전:

$$
w^*(c)\in\arg\min_{w\in W}c^\top w,\quad
L_{\rm SPO}(\hat c,c)=c^\top w^*(\hat c)-c^\top w^*(c).
$$

c는 실현 비용계수, c_hat은 공개 정보로 예측한 비용계수, w는 실행 가능한 결정벡터, W는 고정된 실행 가능집합. 동률 해가 여러 개라면 고정된 tie-break를 공개하거나 최악해를 사용하는 원전의 모호성 처리에 맞춘다. SPO의 비용은 [비용단위]. 이 식은 선형 비용·공통 W의 경우 정확하다. 실제 엔진의 비용이 비선형, 상태 의존, 상호작용을 가지므로 다음과 같이 직접 regret를 측정하는 별도 제안을 사용한다.

$$
R(S,a)=\frac1M\sum_m C(S,a;\xi_m)
-\min_{b\in{\cal A}_{\rm frozen}(S)}\frac1M\sum_m C(S,b;\xi_m).
$$

모든 후보는 같은 후속 정책, 같은 계획 시나리오 집합, 같은 시간 구간으로 평가한다. \({\cal A}_{\rm frozen}\)는 학습 방법과 무관하게 동결한 합법 후보의 집합. 이 값은 해당 후보집합에 대한 비음수 후회값[비용단위]이지 전체 정책의 전역 최적성 격차가 아니다. 실제 미래 실현치만을 사용해 만든 후보 정답표는 오프라인 진단과 학습 자료로만 사용하고 온라인 정보와 분리한다.

예측 비교: MAE/RMSE가 더 낮은 ETA 모델과, 높은 비용 위험의 후보 순서 및 실제 regret를 낮추는 ETA/가치 모델을 비교한다. 위험을 낮게 추정하는 오차와 높게 추정하는 오차가 같은 절대값이어도 비용의 결과가 다를 수 있다. [제안] 예측 정확도와 결정 품질을 함께 보고한다. SPO+의 직접 적용 가능성, 학습 데이터 양, 최적 모델 구조는 not found.

### 5.3 통계: 온라인 이동시간/공급완료 예측구간의 보정

Isaac Gibbs, Emmanuel J. Candès (2021), “Adaptive Conformal Inference Under Distribution Shift,” *NeurIPS 34*, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://arxiv.org/abs/2106.00170 . 후속 (2024), “Conformal Inference for Online Prediction with Arbitrary Distribution Shifts,” *JMLR* 25(162), 1–36. https://www.jmlr.org/beta/papers/v25/22-1218.html .

[정리/보고] 2021 ACI는 시간에 따라 달라지는 데이터 생성과정에서 장기 포함 빈도를 제어하는 온라인 예측구간 프레임워크다. 2024 방법은 변화 속도에 맞춰 갱신 크기를 적응시키며 일정 길이의 국소 구간 regret를 분석한다. 저자 실험 대상은 주식시장 변동성과 코로나 사례 수 등이며 자동차 ETA나 부품 공동 서비스 확률은 아니다.

예측구간 \({\cal P}_t\)와 결과 Y_t[틱]가 관측된 시점에서 오류표시 e_t=1{Y_t∉P_t}를 정의한다. ACI의 기본 갱신 형태를 설명하면

$$
\alpha_{t+1}=\alpha_t+\gamma(\alpha-e_t).
$$

alpha는 목표 미포함 빈도, alpha_t는 가변적 분위수 모수, gamma는 양의 갱신 크기. 누락 시 alpha_t가 감소해 예측구간을 넓히는 방향이다. 실제 구현은 원전의 극단 분위수 처리 등 규칙을 확인하고, 단순 clipping을 추가했을 때 같은 이론이 성립한다고 주장하지 않는다. 위 식은 수식의 구조 설명이다.

[제안] 이동 ETA/공급 완료/도크 서비스별로 예측 시점, 노선·시간대, 예측값, 구간, 실제 완료 관측 시점을 기록한다. 지연된 정답이 관측되기 전에 업데이트하지 않는다. 여러 운송이 동시에 겪는 교통·공급 충격은 함께 시뮬레이션한다. 미완료 이동을 누락시켜 coverage를 높이지 않도록 평가 모집단 및 지연 관측 처리규칙을 사전 고정한다.

$$
\widehat{\rm cov}(G)=|G|^{-1}\sum_{j\in G}{\bf1}\{Y_j\in{\cal P}_j\},
\qquad
\widehat{\rm width}(G)=|G|^{-1}\sum_{j\in G}(U_j-L_j).
$$

G는 사전 정의된 평가 이벤트 집합(노선/시간대/공급자 등); U,L은 구간 상하한[틱]. coverage의 분모는 해당 구간에 대한 정답이 확정된 평가대상 수. 아직 미확정인 수는 별도 보고한다. 주변 구간 coverage 90%가 두 부품의 공동 도착확률 90%를 의미하지 않는다. 예를 들어 실패 사건 F_1,F_2의 확률이 각각 0.1이라면 합집합 상계로 공동 성공확률은 최소 0.8이며, 독립일 때 0.81이다(예시·확률 항등식, 문헌 실측 아님). 모델과 함께 직접 확인할 값은 키트 완성 시각 오차 및 공동 실패 빈도다. 보정구간이 단지 넓어지기만 한다면 더 우수한 결정이 아닐 수 있다.

## 6. (b) 다단계 재고의 RL/수리계획 혼합 및 다른 산업의 최신 사례

### 6.1 재고 제어: 2022–2024년의 실제 비교

Gijsbrechts, Boute, Van Mieghem, Zhang (2022), “Can Deep Reinforcement Learning Improve Inventory Management? Performance on Lost Sales, Dual-Sourcing, and Multi-Echelon Problems,” *Manufacturing & Service Operations Management* 24(3), 1349–1368. https://doi.org/10.1287/msom.2021.1064 . [보고, 출판사 초록] A3C는 연구 대상 정상상태 재고 문제에서 강한 휴리스틱·ADP와 비슷한 성능을 낼 수 있었지만 초기 튜닝은 상당한 계산 및 시간이 필요했다. 학습이 언제나 강한 구조적 휴리스틱보다 우월하다는 주장은 원전으로 지지되지 않는다. 원전별 전체 시간·격차 표는 not found.

Geevers, van Hezewijk, Mes (2024, 온라인 2023), “Multi-echelon inventory optimization using deep reinforcement learning,” *Central European Journal of Operations Research* 32, 653–683. https://doi.org/10.1007/s10100-023-00872-2 ; 본문 5절 https://link.springer.com/article/10.1007/s10100-023-00872-2 .

[보고, 원전 5.1–5.4절 확인] 선형/분기형/일반 재고망을 각각 다뤘다. 일반망은 제지·골판지 생산 공장 사례를 바탕으로 했고 결정적 리드타임을 사용한다. 보유비와 미충족 비용 목적이며, 차량 경로·도크를 직접 최적화하지 않는다.

| 사례 | 비교 기준 | 보고된 평균 비용 절감 | 학습 조건 |
|---|---|---:|---|
| 선형, 재고점 4개 | 기존 RLOM | 16.4% | 10,000 학습 반복, 약 1시간/복제 |
| 분기형, 재고점 4개 | 분해-집계 휴리스틱 | 11.3% | 10,000 학습 반복, 약 1시간/복제; 6,300 반복 시 평균 3,600 대 4,059 |
| 제지 일반망, 재고점 9개 | 98% fill rate를 맞추도록 조정한 재고기준 | 6.6% | 전이 한계 적용 실험, 50,000 반복, 약 5.8시간/복제 |

출처: https://link.springer.com/article/10.1007/s10100-023-00872-2 (원전 5절 및 표 7). 절감율은 논문의 benchmark 비용을 분모로 하는 비교다. 원전은 각각 10개 학습 시드, 중간 평가마다 100회 시뮬레이션을 사용했다. 일반망의 일부 설정은 평균적으로 일관되게 수렴하지 않았고, 전이 한계 적용 설정에서 모든 실행이 수렴했다. 일반망에서는 연결성이 큰 창고 한 곳으로 재고를 집중하는 정책이 학습되었지만 저자도 거리 등 실제 상황에서 그대로 타당하지 않을 수 있다고 지적했다. 이것은 특히 TAKT에서 재고만 최적화한 정책이 교통 제약을 무시할 위험을 보여 주는 모형 내 사례다. 6.6–16.4%는 세 서로 다른 실험의 저자 보고 범위이며 TAKT의 절감 예상 범위가 아니다.

Stranieri, Fadda, Stella (2024), “Combining deep reinforcement learning and multi-stage stochastic programming to address the supply chain inventory management problem,” *International Journal of Production Economics* 268, 109099. https://doi.org/10.1016/j.ijpe.2023.109099 ; https://www.sciencedirect.com/science/article/pii/S0925527323003316 . [보고, 초록 범위] 분기형 2단계 공급망에서 DRL은 생산 배치 수를, 다단계 확률계획은 배송 결정을 맡는다. 순수 DRL보다 일관된 비용 개선을 보고하며 공개 환경을 제공한다고 명시한다. 원 코드 저장소의 정확한 URL과 라이선스, 효과 크기는 확인하지 못했으므로 not found. 본문 열기는 403.

[제안] 반대로 TAKT에서 생산량 제어가 허용되지 않는 초기 실험은 배차량을 강제 변경하는 RL 대신 기존 생산 및 원장을 유지하고, RL이 보충 목표의 잔차나 차량의 미래 비용만 추정하도록 한다. 예를 들면

$$
a_t={\rm Repair}_{\cal A}\big(a_{\rm base}(S_t)+\delta_\theta(S_t)\big).
$$

a_base는 기본 계획(수량 벡터/후보 점수), delta_theta는 같은 단위의 제한된 학습 잔차, Repair는 물리적 실행 가능한 행동 집합으로 사상하는 결정적 규칙이다. 투어 순서처럼 덧셈이 정의되지 않는 행동은 점수·연속 수량에서만 잔차를 쓰고 하위 조합 최적화로 실현한다. Repair 자체가 새로운 정책 효과를 내므로 기본 방법에도 같은 Repair를 적용하는 비교 팔을 만든다. 학습 제약, 재현성 및 도메인 변경에 대한 정확한 TAKT 효과는 not found.

### 6.2 혈액 공급·유지보수 부품: 공동 불확실성은 전이, 대체성은 비전이

Ling Qing, Yunqiang Yin, Joshua Ignatius, Dujuan Wang (2026, 온라인 2025), “Robust multi-period blood inventory routing under multiple uncertainties,” *European Journal of Operational Research* 328(1), 137–161. https://doi.org/10.1016/j.ejor.2025.05.036 ; https://research.aston.ac.uk/en/publications/robust-multi-period-blood-inventory-routing-under-multiple-uncert/ .

[보고, 출판사 및 기관 초록] 생산·재고·병원 배송을 통합하며 수요, 기증 공급, 이동시간의 불확실성을 동시에 다룬다. 혈액형 호환, 유효기간, 미서비스 고비용, 도착시각 불효용이 포함된다. 마스터와 기간별 하위 문제를 나누고, 제약계획의 실행 가능성 확인과 branch-price-and-cut을 결합한 Benders 방식으로 정확해를 구한다. Chongqing 혈액센터 사례도 보고했다. 정량 표, 인스턴스 크기, 코드, 원 데이터 공개 접근은 not found. 기관 포털의 accepted manuscript는 2027-07-05까지 embargo로 표시되므로 2026-11-29 현재 원고 이용이 확인된 것으로 간주하지 않는다(CC BY-NC-ND 4.0으로 표기되나 공개 접근 전).

이웃 분야 교훈은 불확실성을 따로 평균화하지 않고 함께 평가하며, 하위 문제의 실행 가능성 검사와 비용 평가를 분리하는 것이다. 아래는 동일 원전의 정확한 식이 아닌 TAKT의 스트레스 시험 구조:

$$
\min_{\pi\in\Pi_{\rm feasible}}\max_{\xi\in{\cal U}}C(\pi,\xi),
$$

U는 공개적으로 정의한 수요·공급·이동시간 충격 집합, C는 비용단위. 이 강건 목표는 확률평균 최소화와 별개의 목적이다. U가 과하게 넓으면 모든 차량을 대기시키는 등 지나친 방어 정책이 될 수 있고, 너무 좁으면 관측된 공동 충격을 놓친다(목적식에서 도출되는 가능성). 따라서 기본 평균비용 정책과 비교할 스트레스 팔로만 쓰고 U의 범위는 공개된 생성분포나 개발판 예측잔차에서 고정한다. 혈액형 호환을 사용한 대체 배송과 자동차 BOM 보완재(양쪽 모두 필요)는 반대 성격이므로 대체 그래프를 임의로 만들면 안 된다.

Yifan Zhou, Kai Guo, Cheng Yu, Zhisheng Zhang (2024), “Optimization of multi-echelon spare parts inventory systems using multi-agent deep reinforcement learning,” *Applied Mathematical Modelling*, 827–844, https://doi.org/10.1016/j.apm.2023.10.039 . [보고, 출판사 초록] 예비부품의 다단계 재고문제에 Dec-POMDP, 가치분해 기반 다중 에이전트, 이질 하위 시스템을 처리하는 공유 actor, 도메인 지식을 이용한 경험 버퍼 조정을 제안했다. 원 논문의 정량 비교, 공개 소스, 실제 항공기/기계 유지보수 키트 동시 가용성 데이터는 not found. 이 방법을 직접 이식하기보다 노드 간 공통 정책 파라미터와 공장별 특성을 분리하는 비교 가설만 둔다. 중앙 관리자가 이미 모든 공장과 차량 상태를 가진 TAKT에서 관측을 인위적으로 분산시킬 필요는 없다.

## 7. (c) 2021–2026년 수치 및 최근 연구의 전이 범위

아래 수치는 서로 다른 목적, 분모, 장비 및 지평선의 보고값이다. 순위나 숫자를 TAKT 기대값으로 합산하지 않는다. 날짜는 논문 권호를 우선하고 온라인 선출판과 프리프린트는 표시한다.

| 시기 / 원전 | 확인된 수치·결과 | 원전의 조건 / 분모 | TAKT의 전이 판정 |
|---|---|---|---|
| 2021 Gibbs–Candès, NeurIPS | 장기 coverage 빈도 제어 분석; ETA 적용 수치 not found | 온라인 분포 변화, 예측구간 | 보정 절차만 이전; 키트 공동 확률 보장 아님. https://arxiv.org/abs/2106.00170 |
| 2022 Elmachtoub–Grigas, MS | SPO·SPO+; TAKT 효과 not found | 선형 목적 최적화, 최단경로·포트폴리오 | 후보 regret 학습에 중간~높음. https://doi.org/10.1287/mnsc.2020.3922 |
| 2022 EURO–NeurIPS | 50개 초과 팀, 13주, 최종 동적 1위 348831.6 / 3위 359270.1(공식 leaderboard) | 동일 hidden instance 평가의 대회 cost; 주행시간 기반, 정확한 단위 환산 not found | 동적 공개·시간예산 프로토콜만. https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 2023 Reiman 등, Stochastic Systems | 케이스별 30회, 150,000–600,000 시간단위, 워밍업 10%, 긴 리드타임의 최소 1,250배 | 무제한 공급, 결정적 리드타임, 장기 평균 비용 하한 | 목표 추적만; 유한 차량·8.6일 장부의 최적성 불가. https://doi.org/10.1287/stsy.2022.0099 |
| 2023 Balseiro 등, OR | 특정 입력에서 점근 성능; 구체 TAKT 가격 not found | 총량 예산, 시간과 자원의 스케일 가정 | 지역·시간별 희소 가격의 휴리스틱만. https://doi.org/10.1287/opre.2021.2242 |
| 2024 Geevers 등, CEJOR | 6.6–16.4% 비용 절감(세 사례), 4–9 재고점, 약 1–5.8h/학습복제 | 저자별 비교 baseline, 재고 비용, 다른 학습 설정 | 용량·차량을 외생으로 둔 재고 제어만. https://doi.org/10.1007/s10100-023-00872-2 |
| 2024 de Jong 등, TR-C | 120 대표 인스턴스, 평균 12.77% 개선 보고 | 긴급 이동·대기비용, 직접 lookahead 대조; 정확한 팔별 분모 not found | 가용 위치·시간 가치만. https://doi.org/10.1016/j.trc.2024.104625 |
| 2024 Baty 등, TS | 동적 대회 1위 | 전자상거래 파동형 동적 VRPTW | 조합 제약층, 학습 점수 구조. https://doi.org/10.1287/trsc.2023.0107 |
| 2024 Jetto–Orsini, OCAM | 상세 수치 not found | 다단계 부패품, 수요가 compact set 안에 있음 | 안전한 재계획, 종단 상태 및 예측오차 비교. https://doi.org/10.1002/oca.3162 |
| 2025 Yu 등, OR | 2제품 W에서 nested 최적, 더 큰 k는 일반적으로 아님 | 공용 1품목과 제품별 전용품, 마진 순위, 주기 검토 | 공유부품 정책의 조건부 검증. https://doi.org/10.1287/opre.2021.0281 |
| 2025 Huang 등, TR-C | 동적 이동시간·ADP의 수익 개선, 수치 not found | NYC 승차공유, 지역 모형 | 투어 이후 위치/시간 특징. https://doi.org/10.1016/j.trc.2025.105217 |
| 2025 Heakl 등, NeurIPS | 500개 초과 인스턴스, 최대 1,000 고객, POMO/AM의 분포 이동 성능 저하 20% 초과 보고 | SVRPBench 도시 경로 분포; 구체 metric/조건별 수치표 not found | 분포 이동 스트레스 테스트, 일반 개선 수치 아님. https://proceedings.neurips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html |
| 2026 Qing 등, EJOR | Chongqing 사례, 정량 격차 not found | 혈액 생산/재고/수송, 여러 불확실성, 부패·호환 | 강건 스트레스 및 분해 구조만. https://doi.org/10.1016/j.ejor.2025.05.036 |
| 2026 Chen, Imdahl, Lai, Van Woensel, TR-C 182, 105387 | 일반화 개선 보고; 수치 not found | 확률적 요청 공개·시변 확률 이동, 지각/미서비스 포함 | 상태·행동 마스킹과 ETA 모델의 비교 가설. https://doi.org/10.1016/j.trc.2025.105387 |
| 2026 Barati–Hu, arXiv | core 22 시나리오 + MARL 4개 보충행 | 동일 CoreEnv 전이·보상·행동·KPI; informed SP가 강한 비oracle 대조라는 저자 결과 | 실험계약 설계 높음. 심사·독립 재현 not found. https://arxiv.org/abs/2605.11355 |
| 2026 Ardali–Knapp, arXiv | 20 시나리오, 5개 학습 실행, 최대 80 요청 전이 보고 | 동적 다중 depot 경로, 제약 마스킹과 확정 경로 안정성 | 강한 탐욕 baseline과 재계획 변경량 시험. 동료심사 not found. https://arxiv.org/abs/2608.13799 |

경진대회 cost 348831.6과 359270.1은 주최 측 표의 표시 정밀도에 맞춘 값이며 실제 비용단위가 아니다. 대회는 정적·동적 순위의 평균을 종합순위에 사용한다. 대회에서는 각 참가자가 같은 숨은 시험을 받았지만 TAKT에서 제한된 차량의 BOM 충족·작지 정지비를 비교한 것은 아니다. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://euro-neurips-vrp-2022.challenges.ortec.com/ .

**not found:** 2021–2026 이웃 분야 논문에서 30초 틱, 자동차 다단계 BOM, 제한 차량·EU 휴식·도크, 실제 원장과 동일한 8.6일 종료 처리까지 포함하고 실측 성능을 공개한 동일 계약 연구. 학술지 수치로 TAKT의 예상 절감률, 최적 lookahead, 시나리오 수, 가격 갱신률, 최적 지역 구획, GPU 필요량을 추정하지 않는다.

## 8. (d) 공개 데이터·오픈소스: 기존 IRP 데이터 외의 검증 세트

| 자산 | 제공 범위 및 접근 | 이용 조건 / 확인 범위 | TAKT에서의 쓰임 / 한계 |
|---|---|---|---|
| EURO Meets NeurIPS 2022 quickstart | 공식 controller, baseline, instances, 동적/정적 모드. https://github.com/ortec/euro-neurips-vrp-2022-quickstart | README: 코드 MIT, 인스턴스 CC BY-NC 4.0. 데이터 상업 이용 자동 허가 아님. | 주문 공개 시점·보류·실행시간·route feasibility 시험. BOM·공장 장부 없음. |
| OptiML 동적/정적 솔버 | https://github.com/N-Wouda/Euro-NeurIPS-2022 ; README의 scenario simulation 및 실행 예시 | 공개 코드. 해당 저장소 자체 라이선스 별도 확인 not found; quickstart의 MIT를 자동 적용하지 않는다. | 단순 시나리오 투표 대조의 알고리즘 참조. |
| SVRPBench (NeurIPS 2025) | 저자 코드 https://github.com/yehias21/svrp-benchmarks (현 페이지 https://github.com/yehias21/svrpbench), 데이터 https://huggingface.co/datasets/MBZUAI/svrp-bench ; 500+ / 10–1,000 고객, 다중 depot/차량, 이동시간 생성·평가 | 코드 README 및 데이터 카드 MIT 표시. 개별 모델 가중치·외부 의존성 이용조건 추가 확인 필요. | 시변 교통·상관/지연 스트레스의 인터페이스 참조. 자동차 실제 이동실측·BOM·도크 아님. |
| Amazon Last Mile Research Challenge | 9,184개 2018년 미국 5개 대도시 경로, 6,112 학습·3,072 평가, route/stop/package 특징. https://registry.opendata.aws/amazon-last-mile-challenges/ | CC BY-NC 4.0; 공개 S3, 계정 없는 목록 접근 방법 제공. https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt | 비상업 연구에서 이동·시간창·방문 순서의 데이터 형식 검증. 동적 보충/유한 공유 차량/부품 결합 정답은 없음. |
| gym-invmgmt 2026 | https://github.com/r2barati/gym-invmgmt ; 연구 코드 https://github.com/r2barati/gym-invmgmt-paper ; 체크포인트 https://huggingface.co/rezabarati/gym-invmgmt-weights | 환경 저장소 MIT 확인. 동반 연구 저장소·가중치 각각의 라이선스는 not found. | 동일 평가환경 계약, 비정상 수요·토폴로지·학습 제약 비교. 경로/BOM 없는 경우 별도 검사. |
| Reiman 등 ATO | 원전 8절과 표의 설정으로 독립 toy 재현 가능. https://doi.org/10.1287/stsy.2022.0099 | 원전 Open Access; 기계 판독용 데이터/공식 실행코드 not found. | 공급 무제한·고정 리드타임 모드에서 목표 추적 검증; 실제 차량제약 전이 X. |
| Gibbs–Candès 2024 | 논문 페이지에서 code 링크 제공. https://www.jmlr.org/beta/papers/v25/22-1218.html | 연결된 코드 라이선스 및 환경 재현 not found. | ETA 온라인 coverage 검사 도입 시 논문 알고리즘 참조. |
| Qing 등 혈액센터 | 기관 메타데이터 https://research.aston.ac.uk/en/publications/robust-multi-period-blood-inventory-routing-under-multiple-uncert/ | 2027-07-05 embargo로 표시, 공개 원고·산업 데이터/코드 not found. | 모델 아이디어만 참고, 데이터 사용 금지 상태로 보류. |

Amazon 원전: Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2024 권호, 온라인 2022), “2021 Amazon Last Mile Routing Research Challenge: Data Set,” *Transportation Science* 58(1), 8–11. https://doi.org/10.1287/trsc.2022.1173 . 실제 경로 ID와 좌표는 익명화·난독화되어 있다. 공개 데이터는 실제 순서를 학습하기 위한 자료이지 실제 경로가 비용최적임을 입증하지 않는다. 코드와 데이터의 이용조건을 별도로 봐야 한다.

### 8.1 재현 출발 명령 및 실험 manifest

아래는 제공자 문서 기반의 접근 시작점으로 본 조사에서 실행하지 않았다. 패키지를 설치하거나 사내 코드를 변경하기 전 검증 대상의 라이선스와 의존성을 확인한다.

- EURO 공식 quickstart의 README에 따라 controller와 instances를 사용. 원격: https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 연구용 비상업 인스턴스의 사용 범위를 별도로 기록.
- OptiML README의 예시: python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- python solver.py . 출처: https://github.com/N-Wouda/Euro-NeurIPS-2022 . 5초는 예제 호출 제한이지 TAKT 권장 제한이 아니다.
- SVRPBench: Python datasets 라이브러리에서 load_dataset("MBZUAI/svrp-bench", split="test")로 시작. 출처: https://huggingface.co/datasets/MBZUAI/svrp-bench/blob/main/README.md .
- Amazon: aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/ . 출처: https://registry.opendata.aws/amazon-last-mile-challenges/ .
- gym-invmgmt 환경: pip install gym-invmgmt . 출처: https://github.com/r2barati/gym-invmgmt . 환경만 설치되는 것이므로 논문 대조 전체를 재현한 것으로 보지 않는다.

각 외부 자산에 대한 버전/커밋 ID, 다운로드 날짜, 라이선스 파일과 원본 체크섬, 데이터 분할, 솔버 버전, 실행 CPU/GPU와 시간제한을 실험 manifest에 고정한다. 공개 벤치마크의 기존 평가 분할을 그대로 보고한 다음 TAKT 변환 자료의 성능을 별도로 기록한다. 변환할 때 BOM, 차량 제약, 공장 배치와 원가를 합성했다면 '공개 자료를 이용한 합성 인스턴스'라고 명시한다. 실제 산업 데이터로 교정했다는 주장은 금지. 공개 자산의 최신 커밋 해시와 실제 설치 성공은 not found.

## 9. (e) TAKT 재현 실험 — 기존 일반 보고서의 실험을 늘리지 않고, 인접 분야 가설만 분리

### 9.1 공통 계약 및 새 실험 팔

기존 보고서의 B0–B5를 반복하는 것이 아니라, 가장 강한 합법적 비학습 정책을 먼저 봉인한 뒤 각 인접 아이디어를 한 개씩 추가해 효과를 분리한다. 다음 팔 이름과 수치, 판 선택은 모두 본 보고서의 제안이며 사용자 승인된 사내 규칙이 아니다.

| 팔 | 하나의 주요 차이 | 확인하려는 인접 분야 가설 |
|---|---|---|
| A0 | 현재 활성 배차와 재고 규칙, 원장 그대로 | 기존 기준판 재현 |
| A1 | 기존 일반 보고서에서 채택할 가장 강한 비학습 후보 묶음/제약 선택(아직 없다면 A0에 동일 후보 엔진만 추가) | 강한 대조; 확정 적용 전이면 가설로 표시 |
| A2 | A1 + 리드타임별 재고 위치 목표, 다른 가격·후속 정책 불변 | ATO 확률적 목표 추적 |
| A3 | A1 + 지역·시간·도크 희소 가격(간단한 결정적 갱신) | 수익관리 동적 가격 |
| A4 | A1 + 차량 사후 상태 가치, 학습 또는 고정 선형 근사 | 수거·승차공유의 위치·가용시간 |
| A5 | A1 + ETA/공급 예측구간의 온라인 보정, 동일 후보 및 계획 시나리오 수 | 통계적 보정의 실제 결정 효과 |
| A6 | A1 + 종단 가치 및 확정 prefix, 장부 불변. 종단가치만/잠금만 하위 ablation | MPC의 비용 전가와 경로 변경량 |
| A7 | A1 + 구조적 학습 점수 또는 제한된 잔차, 동일 feasibility repair | ML+OR 혼합의 시간–품질 |
| A8 | 개발판에서 사전 지정한 A2–A7 중 조합 하나 | 상호작용 확인, held-out 후 선택 금지 |

A1의 실제 이름·현재 배포 여부·성능은 not found. A1을 실험 도중 계속 고쳐서는 안 된다. A0보다 불리한 A1이면 그 결과도 숨기지 않는다. 학습 팔이 수천 개 평가 시나리오를 사용하는 경우 학습 생성 비용과 온라인 계산시간을 분리하고, 평가 시에는 다른 팔과 동일한 공개 예측 입력을 사용한다. 근거: https://proceedings.mlr.press/v220/kool23a.html ; https://arxiv.org/abs/2605.11355 .

### 9.2 단위시험 1: 같은 직접비용, 다른 종료 위치

[합성 제안, 실제 수치 아님] 상태 S에는 트럭 1대가 있고, 현재 조립에 필요한 A/B가 이미 충분하다. 지금 가능한 투어 r_near, r_far는 각각 10틱 걸리고 직접 운송 비용 10으로 동일하다. 두 투어가 끝난 직후 t=10에 공통으로 신규 긴급 작지가 공개되며, r_near의 해제 위치에서는 부품 도착까지 2틱, r_far에서는 8틱이 필요하다. 실제 시험에서는 이 신규 작지의 발생 분포는 결정 시 알려질 수 있지만 실현은 보이지 않게 하고, 독립 사건 테이프로 양쪽에 동일 적용한다.

부족 발생 후 부품 도착 전까지 정지비가 5/틱이고 다른 비용이 동일한 단순화에서 신규 작지가 발생한 시험의 추가 정지비는 r_near=10, r_far=40, 차이 30 비용단위다. 신규 작지가 발생하지 않는 대조에서는 두 투어의 차이는 0이다. 발생확률 p가 알려져 있고 나머지 가정이 동일하면 조건부 기대 차이는 30p. 이것은 사후 상태 가치의 참조값이지 실제 공장 절감 수치가 아니다. 해제 위치 효과가 없는 문제에서 A4가 개선을 주장한다면 원장의 시간 경계 또는 정보 누출을 조사한다. 관련 아이디어: https://doi.org/10.1016/j.trc.2024.104625 ; https://doi.org/10.1016/j.trc.2025.105217 .

### 9.3 단위시험 2: 지역 차량 가격의 역전

[합성 제안] 지역 X에는 현재 가용 차량 1대와 상충하는 후보 2개, 지역 Y에는 가용 2대와 후보 1개가 있다. 각 후보의 직접 정지·지각 절감과 실제 운송비가 같다고 놓는다. 가격 갱신에서 D_X>K_X, D_Y≤K_Y라면 다음 계산에서 lambda_X가 상승하거나 유지되고 lambda_Y가 하락하거나 유지되어야 한다(eta>0). 이후 지역 X의 예정 차량 도착으로 K_X가 증가하고 가격이 내려갈 수 있는지도 검사한다. 단순 가격이 재고 키트 가치의 결합을 제거하면 안 된다. 가용차량 수가 증가할 때 어떤 상황에서도 가격이 반드시 하락한다고 가정하지 않는다(예약·도크·BOM 수요도 동시에 바뀔 수 있음). 근거 아이디어: https://doi.org/10.1287/opre.2021.2242 .

### 9.4 단위시험 3: 보정 구간과 공동 실패

[합성 제안] 사전에 고정한 사건 집합의 100개 중 90개에서 각 부품의 ETA 예측구간이 실현을 포함한다고 하자. 두 부품의 실패 10개가 같은 사건이면 공동 포함은 90/100, 서로 완전히 다른 사건이면 80/100이다. 주변 지표가 동일해도 공동 결과가 달라야 한다. 원 엔진의 공동 키트 완성시간을 실제 하차 완료 시점에서 계산하며, 계획 RNG가 평가 RNG를 미리 읽지 않았는지 확인한다. 지원 아이디어: https://www.jmlr.org/beta/papers/v25/22-1218.html .

### 9.5 학습/검증/held-out 및 불확실성 시험

[제안] 기존 연구가 이미 Mikawa를 held-out으로 제안했으므로 동일 계열 실험의 판정 분할과 충돌하지 않도록 실제 미사용 판을 먼저 확인한다. 이번 인접 실험에서는 개발판 EU-LEIPZIG, 설정 검증에 Mlada Boleslav(미사용이면), 주 외부 검증에 **Hyundai Asan 판의 미사용 네트워크·수요 변형**을 지정하는 방안을 제안한다. 해당 판들이 이미 반복 튜닝에 쓰였다면 지리 이름만으로 held-out이라 칭하지 말고 판 hash·새 변형·전용 시드로 봉인한다. 기존 연구 결과의 실제 사용 시드, 판 hash 및 현재 구현은 not found. Spartanburg, Mikawa는 독립 추가 검증 후보이며 결과를 보고 유리한 판을 선택하지 않는다.

개발, 검증, 시험의 seed namespace를 독립적으로 선언한다. 예시로 각각 adj-train-0001…, adj-val-0001…, adj-test-0001…를 물리 RNG 정수로 매핑하고 충돌 여부를 검사한다. 학습 시드는 별도 train-run ID로 고정한다. 파일럿 후 사전 등록한 표본 수, 필요하면 기존 판정 계약의 수를 유지한다. 예비 30 seed pairs 및 5개 독립 학습 초기화는 계획 제안이지 검정력 보장 수치가 아니다.

시드의 외생 수요, 공급, 이동, 도크 충격은 객체/시점별 안정 ID로 맞춘다. 대안이 방문하지 않는 구간의 실현값을 읽는 것과 같은 난수 소비 순서 맞추기를 구분한다. 계획에 필요한 것은 조건부 분포이고, 실제 외생 난수 테이프는 미래가 공개될 때까지 읽지 않는다. 대회 평가 및 새로운 재고 벤치마크의 동일 계약 취지: https://proceedings.mlr.press/v220/kool23a.html ; https://arxiv.org/abs/2605.11355 .

스트레스는 적어도 다음 다섯 축을 미리 선언한다.

| 축 | 개발판 범위 | held-out에서 별도 확인할 것 |
|---|---|---|
| 수요 변화 | 원 분포, 일시 급증, 시차가 있는 제품군 수요 | 본 적 없는 발생 위치·제품 혼합, 합성임을 표시 |
| 공급·이동 공동 충격 | 원 분포, 같은 상류/도로를 공유하는 충격 | 학습 중 없던 공통 지연 |
| 차량 부족 | 기존 차량 수, 한 단계 감소한 파생판 | 새로운 지역별 불균형, 법규 위반 0 |
| 종료 구간 | 원 H 및 공통 후속 평가 | 작지 미완료를 유도하는 비용 전가 여부 |
| 네트워크/BOM | 기존 제품 구성, 공용 부품 조합 | 미사용 상류–하류 연결 및 공용품 집중 |

충격 크기 및 빈도는 외부 논문의 수치를 가져와 덧씌우지 않고 현 프로젝트의 생성 설정/개발판 잔차로 고정한다. SVRPBench는 이러한 분포 이동 평가의 방법론을 뒷받침하지만 해당 데이터의 확률을 자동차 교통 확률이라고 보장하지 않는다. https://arxiv.org/abs/2505.21887 .

### 9.6 비용·OTIF·계산시간·regret의 판정

[제안] 기존 사용자의 원 장부는 변경하지 않는다. 다음은 동시 기록한다.

$$
D_s=C^{A_j}_s-C^{A_1}_s,\qquad
r_s=100\frac{D_s}{C^{A_1}_s},\quad
\Delta_s^{OTIF}=100(OTIF_s^{A_j}-OTIF_s^{A_1}).
$$

s는 동일 외생 난수의 짝, C는 원 총비용 또는 별도로 고정한 발생 보정 총비용. r은 기준 양수일 때만 %, OTIF 차이는 pp. 미완료 작지는 정시 분자에서 제외하고, 사용자 정의의 기한 내 주문 모집단에는 포함한다. 분모가 0이면 NA. 생산 순서·수요·가동조건을 임의로 바꾸지 않는다.

짝 평균 및 독립 시드 짝 t 구간의 수식은

$$
\bar D=\frac{1}{n}\sum_sD_s,\quad
s_D^2=\frac{\sum_s(D_s-\bar D)^2}{n-1},\quad
CI_{95}=\bar D\pm t_{0.975,n-1}\frac{s_D}{\sqrt n}.
$$

이는 표본 짝의 평균 차이 추정과 t 근사를 사용한 연구 설계. 30초 틱 또는 작지를 독립 표본인 것처럼 쓰지 않는다. 학습 정책은 5개 초기화 등의 학습 불확실성을 추가로 보고하며 같은 평가 시드를 반복했다고 독립 표본 수를 부풀리지 않는다. 비정규/상관 및 비용의 극단치가 있으면 시드 단위 재표집과 최악 시드 지표를 사전등록한 민감도 분석으로 사용한다. 기존 보고서의 짝 비교 출처를 존중하되 이번 보고서의 주요 새 통계 아이디어는 Gibbs–Candès의 온라인 보정과 Elmachtoub–Grigas의 결정 손실이다. https://doi.org/10.1287/mnsc.2020.3922 ; https://www.jmlr.org/beta/papers/v25/22-1218.html .

추가 계측: (i) 계획 구간/원장 평가 구간, (ii) 차량 도착 후 위치·해제 시점·휴식, (iii) 쌍대 가격·수요/가용 예산, (iv) 실제 재고 위치와 목표 차이, (v) 예측구간 포함·폭과 공동 키트 오차, (vi) 결정당 최상 후보와 실제 regret, (vii) p50/p95/p99 의사결정 wall-clock ms, CPU/GPU, 후보 수, timeout/fallback, (viii) 차량 재배정·순서 변경 횟수, (ix) 하드 제약 위반, 원장/보정 장부·열린 작지. 모든 팔 동일한 계측. 최적화 시간 제한이 초과되면 합법적인 기존 정책으로 되돌리는 fallback을 사용하고 timeout도 결과의 일부로 계상한다. 실행 시간 및 가용 계산 예산의 실제 값은 not found.

### 9.7 어떤 결과가 방법을 무효화하는가

아래는 일반적인 성능 비교가 아니라 각 이웃 분야의 **전이 가설 반증**이다. 사용자 기존 비용·정시율 비열등·법규·새 blocked order 0의 판정 계약이 우선한다. 비용과 OTIF에 대한 우월/비열등 경계 및 시간예산은 실행 전 봉인한다. 경계를 가로지르는 CI는 미입증이지 반증으로 자동 분류하지 않는다.

| 가설 | 구체 반증 / 채택 중단 조건 |
|---|---|
| ATO 목표 추적(A2) | 목표 오차가 줄어도 실제 발생 지각·정지 비용의 held-out 결과가 유의하게 악화되거나 미충족 키트가 늘어 기존 계약 실패. 재고 목표에 도달하려고 유한 차량을 소모해 병목을 만든다면 방법을 수정 또는 폐기. |
| 동적 가격(A3) | 1대 추가/감소나 도착 ETA 변경 단위시험에서 기회비용 방향이 사전 정의된 참조와 반복 불일치하거나, 고정 가격 대비 개선 없이 가격 진동으로 배차가 바뀜. 실제 비용 우위를 보이지 않으면 보조 특징으로 제한. |
| 사후 상태 가치(A4) | 위치 역전 toy의 미래가치 차이를 재현하지 못하거나, 미사용 사건에서 hold/dispatch의 후보 순위가 A1보다 악화되고 held-out regret·장부가 나빠짐. 예측값과 직접비용의 중복 계상은 즉시 중단. |
| 온라인 예측 보정(A5) | 주변 coverage 개선만 있고 공동 키트 실패·정지/지각·후회값이 악화되거나, 구간이 지나치게 넓어 실질 예측력이 사라짐. 미완료 사건 누락·미래 관측 누출은 실험 자체 무효. |
| 종단 가치/잠금(A6) | 원 장부만 감소하고 발생 보정과 공통 후속 평가가 악화되는 비용 전가, 또는 합법적으로 수정해야 할 예약까지 고정해 blocked order 발생. |
| 구조적 학습(A7) | 동일 후보/계산예산 및 공개 정보에서 A1 대비 우월성 또는 합의된 비열등성을 입증하지 못함. 새 판에서 OOD 성능 저하, 학습 초기화 간 불안정, 불법 행동 1건, p99 초과·fallback 악화가 계약을 넘으면 채택 중지. |
| 결합(A8) | 개별 기능의 이득이 중복되고 합칠 때 손실이 증가. 사전 고정 A8이 held-out 계약에 실패하면 다른 조합을 사후 선택하지 않음. |

실행 후 보고할 결과의 예: 비용 CI 상한이 0 미만이면 비용 우월성을 주장할 수 있으나 OTIF 및 하드 제약 조건이 실패하면 채택하지 않는다. 실제 사내 비열등 마진, 충분한 표본 수, 학습 계산 예산은 not found. 사용자가 승인한 계약 없이 임의 수치로 정책을 배포하지 않는다. 실험을 이번 조사에서 돌리지 않았으므로 모든 팔의 TAKT 성능은 not found.

## 10. 확립된 사실, 관행, 미검증 전이의 분리

| 분류 | 이번 조사에서 확인한 것 | 주장하면 안 되는 것 |
|---|---|---|
| 확립(조건부 정리) | 일반 BOM 및 결정적 리드타임의 장기 ATO 목표 추적; 온라인 예산의 쌍대가격; 선형 목적의 SPO; 온라인 conformal coverage 분석 | 30초 틱의 유한 차량 생산경로에 각 정리가 바로 성립한다는 주장. https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/opre.2021.2242 ; https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/2106.00170 |
| 보고/실무 후보 | 동적 배송에서 조합 최적화 결합, 재고에서 PPO 및 DRL+SP, 구호 수송 ADP, 혈액 강건 분해 | 해당 논문의 % 개선을 TAKT 절감률로 사용. https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1007/s10100-023-00872-2 ; https://doi.org/10.1016/j.ijpe.2023.109099 ; https://doi.org/10.1016/j.trc.2024.104625 ; https://doi.org/10.1016/j.ejor.2025.05.036 |
| 최근 벤치마크 | SVRPBench와 gym-invmgmt는 분포/토폴로지·비교계약을 문제 삼고 공개 자산을 제공 | 합성 분포가 실제 BMW·Hyundai 교통 및 공장 운영과 동일하거나 benchmark 우승이 실제 배차 최적임. https://arxiv.org/abs/2505.21887 ; https://arxiv.org/abs/2605.11355 |
| 미확립 | TAKT 차량의 지역·시간별 가치, 최적 재고 목표 추적 빈도, 독립된 실제 공장 OOD 성능, 학습 필요성 | not found. 내부 데이터를 사용한 검증이 필요. |

최근 문헌에는 두 종류의 동향이 함께 관찰된다. 하나는 학습의 역할을 조합 최적화의 내부 또는 일부 결정에 제한하는 구조이고, 다른 하나는 동일 환경 및 분포 변화에 강한 휴리스틱을 함께 평가하는 구조다. 이것은 조사한 연구의 공통점에 대한 종합이지 분야 전체의 출판량이나 우위에 대한 계량 결론은 아니다. https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1016/j.ijpe.2023.109099 ; https://arxiv.org/abs/2505.21887 ; https://arxiv.org/abs/2605.11355 .

### 조사 한계 및 임의 결정 공개

기존 Q135 원문을 읽고 출처 목록과 비교하여 새 원전으로 범위를 좁혔다. 일부 Elsevier, Wiley, INFORMS, 기관 페이지는 열기 실패 또는 초록만 제공되어 본문 수치·계수·라이선스 확인을 완료하지 못했다. 수치 표를 추정하거나 출판되지 않은 결과를 정리로 표시하지 않았다. 2026 arXiv 연구는 프리프린트이며 실제 동료심사 상태와 독립 재현은 not found. 공개 데이터·코드 라이선스는 제공자 표시만 확인했으며 재배포·상업적 이용에 관한 법률 검토는 하지 않았다. 외부 데이터 다운로드·실행, TAKT 정책 구현·실제 성능 시험을 하지 않았다. 내부 브리프의 현황과 사용자가 제시한 계약을 외부 실측 자료와 구별했다. 구체 A0–A8, Asan 변형 held-out, 30쌍 예비 설계, 5개 학습 초기화, 지역 희소가격, 잔차 정책, 종단 함수는 연구 제안이다. 운영 결정권 및 공식 판정 계약은 사용자에게 있다.

## 11. 최종 권고: 이웃 분야 관점이 우리 사례에서 바꾸는 것 → 지원 원전

| 우리 사례에 추가하거나 변경할 것 | 출처 URL |
|---|---|
| BOM 및 공개 리드타임을 반영한 동적 재고목표를 별도 층으로 만들고 추적 오차를 측정. 고정 재고 기준 대조 유지 | Reiman–Wan–Wang (2023) https://doi.org/10.1287/stsy.2022.0099 ; Yu–Zheng–Chen (2025) https://doi.org/10.1287/opre.2021.0281 |
| 차량 한 틱의 평균 가격을 절대값으로 고정하지 말고 지역·시간별 희소 자원 가격을 시험. 장부의 실제 비용과 분리 | Balseiro–Lu–Mirrokni (2023) https://doi.org/10.1287/opre.2021.2242 ; Wu–Zeng–Jian (2025) https://doi.org/10.1007/s10696-024-09551-z |
| 투어 종료 위치, 가용 시각, 잔여 휴식을 포함한 사후 상태 미래비용. 단순 근사와 직접 후속 엔진 비교 | de Jong–Aslan–Bakir (2024) https://doi.org/10.1016/j.trc.2024.104625 ; Huang 등 (2025) https://doi.org/10.1016/j.trc.2025.105217 |
| 계획창 종단 가치와 실제 H 종료 비용을 분리; 확정 prefix 안정성과 계획 변경량 측정 | Rawlings–Mayne–Diehl https://sites.engineering.ucsb.edu/~jbraw/mpc/index.html ; Jetto–Orsini (2024) https://doi.org/10.1002/oca.3162 ; Ardali–Knapp (2026 프리프린트) https://arxiv.org/abs/2608.13799 |
| ML이 실행 가능성 대신 비용을 추정하도록 두고, 최적화 결정 regret 및 실제 장부로 학습/검증 | Baty 등 (2024) https://doi.org/10.1287/trsc.2023.0107 ; Elmachtoub–Grigas (2022) https://doi.org/10.1287/mnsc.2020.3922 ; Stranieri 등 (2024) https://doi.org/10.1016/j.ijpe.2023.109099 |
| 예측 ETA의 온라인 구간 포함률과 폭, 공동 키트 실패 및 분포 이동의 결정 효과를 따로 평가 | Gibbs–Candès (2021/2024) https://arxiv.org/abs/2106.00170 ; https://www.jmlr.org/beta/papers/v25/22-1218.html ; Heakl 등 (2025) https://arxiv.org/abs/2505.21887 |
| 공동 수요·공급·교통 충격에 강건 스트레스 팔을 추가하되 혈액의 대체 관계는 자동차 BOM으로 옮기지 않음 | Qing 등 (2026) https://doi.org/10.1016/j.ejor.2025.05.036 |
| 동일 환경·정보·시드·시간예산에 강한 비학습 기준을 포함. 외부 데이터는 요소별 검증에만 사용, 코드와 데이터 라이선스 분리 | Kool 등 (2022) https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; Barati–Hu (2026 프리프린트) https://arxiv.org/abs/2605.11355 ; Geevers 등 (2024) https://doi.org/10.1007/s10100-023-00872-2 |
