---
id: X006-webgpt-critic
question_id: X006
domain: dispatch-loading
source: webgpt-critic
title: 재사용 자원의 온라인 매칭 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #6 — 트럭을 일회성 자원으로 보는 점수 대신 재사용 가능성이 실제 선택 순위를 바꿀 근거가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X006 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X006 반증 연구 보고서 — 재사용 자원 매칭은 희소 트럭 배차에 언제 실패하는가

조사일: 2026-11-28. 본 보고서는 일반 채팅에서 직접 웹 검색과 Python 계산으로 작성하였다. Deep Research는 사용하지 않았다. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md (master, 읽은 blob SHA 121da7c037218961cbc10cee6f46f7c9f4af5423)를 먼저 읽었다. 기존 문서의 16,640개 소형 열거, 45개 29대 가산 보상 재생, 알고리즘 설명과 데이터 목록을 반복하는 대신 **선견 정답지의 정보 격차, 독립성 붕괴, 비용 목적 역전, 적재 가능성의 비단조성, 강한 탐욕에 대한 비교 실패**를 추가 검증하였다.

## 0. 반대 측 결론

**논문에서 0.589 또는 0.632를 얻었다고 해서 TAKT에서 그 정도의 비용 절감, OTIF 또는 최적 배차 성능을 얻는다는 결론은 기각한다.** 반증은 원 논문 정리의 오류가 아니라 모형 전이의 오류에 대한 것이다. 운영 배차 알고리즘의 채택 근거로는 불충분하지만, 정보 계약과 독립적인 정답지 생성, 자원 점유 및 정차 검증이라는 연구 도구로서의 가치는 인정한다.

| 반증 관찰 | 판정과 근거 |
|---|---|
| 실제 점유시간을 미리 아는 오프라인과 비교하면 독립 점유시간에서도 상수 경쟁보장이 없을 수 있다 | 확립. Goyal·Iyengar·Udwani, Operations Research 2025, 공개 원문 Appendix H.1 https://arxiv.org/pdf/2002.02430 ; 아래 2절 유한시간 독립 유도 |
| 요청별 점유시간의 허용만으로 일반 비자명 보장이 무너진다 | 확립. Gong 등, Management Science 2022 https://doi.org/10.1287/mnsc.2021.4134 ; Goyal 등 Appendix H.5 |
| 3D 적재의 불가능 판정은 모든 상위 집합으로 단조 전파할 수 없다 | 확립. Tamke 등, EJOR 2026 https://doi.org/10.1016/j.ejor.2025.10.010 |
| 발표된 최선 적재경로의 별도 검증 실패·수치 불일치 사례가 존재한다 | 확립된 문헌 보고. Krebs·Ehmke, Annals of Operations Research 2023, §5 https://doi.org/10.1007/s10479-023-05238-0 |
| 본 연구에서 1~2대, 2노드, 2,560개 실현 입력 전수 검사: 순위 갱신과 단순 회전의 기대 가산 보상이 G와 동일, 미래 시간을 아는 정답지가 14/320개 OD-초기상태 그룹에서 더 큼 | 독립 합성 실행. 아래 6절, 재현 정의와 원시 합계. 논문 반증 아님 |
| 본 연구에서 29대, 15시드×2조건, 비용최소와 건수최대의 정확한 정수해 비교: 건수최대 중 비용을 최소화해도 비용 최적보다 모든 30짝에서 비쌈 | 독립 합성 실행. 아래 7절. 실제 TAKT 장부 재현 아님 |
| PR-inspired 및 회전 규칙은 약한 ID 탐욕 대비 유리하나 특수차량 보존 탐욕보다 평균 비용이 높음 | 독립 합성 실행. 아래 7절. OCR/OPD 원형의 독립 재현 실패라고 해석 금지 |
| 실제 29대 Leipzig 판의 동일 시드 비교, 엔진의 법정 운전시간과 적재 제약을 포함한 완전 정답지 | not found. 기존 일반 조사도 실행 가능한 엔진과 봉인 시드 미확보로 기록. 실측 결과를 합성 수치로 대체하지 않음 |

### 0.1 증거 등급과 검색 범위

- **확립**: 출판 논문 정리 또는 공개 원문에서 명시된 결과. 정리의 가정 안에서만 유효.
- **문헌 실험**: 저자가 보고한 특정 데이터·시뮬레이터 결과. 독립 검증은 별도.
- **실무 참고**: 공개 소프트웨어·데이터·검증 방법. 사용 조건 및 라이선스와 실험 목적을 별도 확인.
- **독립 합성 반증/제안**: 여기서 직접 구성·계산한 값이며, 문헌이나 공장 측정치가 아니다. 생성 변수·수식·시드·분모를 공개한다.
- **논쟁/미검증**: 일반화 또는 경험적 우월성이 입증되지 않은 주장. not found는 이번 조회 범위에서 증거를 확보하지 못했다는 뜻이지 부재의 증명은 아니다.

검색: seed DOI 및 NJIT 서지, 저자 arXiv 공개 원문, INFORMS, Springer, Elsevier, Dagstuhl, 공식 GitHub 공개 코드 및 데이터, TLC 자료, 기존 master 보고서. 출판사 일부 페이지는 403, PMC는 재인증 페이지, Goyal PDF 스크린샷은 cache miss였으나 arXiv 본문 텍스트의 관련 Appendix를 확인했다. Delong PDF §3 p.7은 스크린샷으로 확인했다. 신규 자료 중 초록만 접근 가능한 논문은 초록 범위를 넘어 정리나 실험 수치를 추정하지 않았다. 실제 게임 엔진을 외부 자료로 대체하지 않았다.

## 1. 반증할 정보 계약: 트럭의 개체와 투어의 시작/끝을 혼동하지 않는다

프로젝트 전제(내부 잠정 자료): Leipzig는 24,780틱, 틱=30초, 외부 주문 및 BOM 생산을 포함한다. 기존 장부는 정지·지각·운송·재고 등이며, 29대 빈 복귀 제거 실험은 정시율 +3.06%p [2.07,4.11], 총비용 +3.27% [-2.31,8.82]로 비용 개선 방향이 확정되지 않았다고 기록한다. 구간의 산출법은 내부 요약에서 확인되지 않았다. 유휴 0대인 틱 비율 90.35%→90.16%, 도크 대기 약 1.7배 역시 잠정 값이다. 이는 새 순위 알고리즘의 결과가 아니다. 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

비판의 출발점은 resource라는 용어가 실제 물리적인 한 대의 트럭을 항상 의미하지 않는다는 것이다. 다음의 설계는 프로젝트용 정보 계약(제안)이며 원문 정리의 확장이라는 주장이 아니다.

| 상태 | 식별자 및 단위 | 실패할 때의 증상 |
|---|---|---|
| 트랙터 i | tractor ID, 위치 z_i, 가용 여부, 운전자와 잔여 운전·휴식 틱 | 트레일러와 같은 ID로 합치면 drop 후 다른 업무 가능성을 잃거나 중복 사용 |
| 트레일러 h | trailer ID, 위치, 결합 상태, 질량 kg, 치수 m, 축군/킹핀 상태, 화물 집합 | 같은 트레일러를 트랙터 두 대에 동시 배정 |
| 화물 f | freight ID, pickup·delivery 위치 및 시간, 수량·질량·형상 | 수량 보존과 물리적 적재를 혼동, 미픽업 배송 |
| 정차 k | stop ID, 도착/작업/출발 틱, 적재 변경 및 다음 구간의 적합성 | 처음 출발 검증만 통과하고 중간에 축하중·지지·하역 순서 위반 |
| 요청 j | release a_j, due d_j, 수량, 출발/도착, 공개된 필수 자원 | 미공개 발주를 정책 점수에 미리 사용 |
| 순회 P | 순서화된 정차와 확정 구간, 실제 반환 A_i, A_h | 예정 ETA를 실제 반환으로 오인, 휴식 중 자원 재배정 |

트랙터와 트레일러 각각의 점유 구간을 [b_i,e_i), [b_h,e_h)로 기록한다. 시간 단위는 게임 틱. 예: 트랙터의 e_i는 하역·해제·법정 휴식 등 다음 배차에 필요한 조건을 충족한 사건; 트레일러의 e_h는 도크와 적재물 제약을 해소한 사건. 두 시각이 같아야 한다는 가정을 하지 않는다. 이와 같은 독립적인 적재·차량 제약의 필요성을 지지하는 외부 연구는 Krebs·Ehmke(2021), EURO Journal on Transportation and Logistics 10:100043, https://doi.org/10.1016/j.ejtl.2021.100043 이다. 정확한 TAKT 차종별 축·킹핀 제원과 실제 결합/해제 이벤트: not found.

정의: 정보 집합 $\mathcal F_t$는 t까지 공개된 외부 수요, 실제 반환/관측된 위치·재고·법규 상태, 과거 데이터로 미리 학습한 모델 및 정책 자신의 난수만 포함한다. 후보 집합과 행동은 다음과 같다.

$$
J_t=\{j:a_j\le t,\ j\text{ 미완료·미예약}\},\quad
\mathcal A_t(S_t)=\{(i,h,P):P\subseteq J_t,\ \mathrm{Legal}(i,h,P;S_t)=1\}.
$$

$$a_t^\pi=\pi_t(\mathcal F_t)\in\mathcal A_t(S_t)\cup\{\mathrm{hold}\}.$$

여기서 Legal은 실제 엔진의 차량 결합, 중량·정차별 적재, 수집 선행, 시간 및 운전·휴식 검증을 포함한다. 원 엔진에서 허용하지 않는 이동을 offline에도 금지한다. 확정 순회는 중간 정차에서 법적으로 허용된 재계획 범위 외에는 취소/교환하지 않는다. 유휴 차량이 아니라 현재 위치에서 해당 후보를 **실제로 수행할 수 있는** 차량만 후보로 삼는다. 요청 즉시 수락/거절 모형과 작업을 대기열에 남기는 공장 모형은 다른 모형이다.

점유는 배차부터 다음 적법한 배차 가능 사건까지의 틱이다. $\tau_i(P)=e_i(P)-b_i(P)$, 추정치 $\widehat\tau_i(P)$와 구별한다. 이동 후 위치가 바뀌므로 호환성은 외생 고정 간선 $E$가 아니라 $E(S_t)$이다. 대기·보급·도크 공유의 결과는 정책 내생 상태로 다시 계산한다. 원 이분 매칭 정리의 전제는 Delong 등 https://doi.org/10.1287/moor.2022.0242 및 Goyal 등 https://doi.org/10.1287/opre.2021.0695 참조.

## 2. 가장 치명적인 분모 오류: 선견의 수준이 다르다

### 2.1 정의 및 비교 방향

이론에서 $I$는 알고리즘 난수와 독립적으로 정해진 요청열, $\omega$는 외생 확률 실현, $\xi$는 알고리즘 난수, $R$은 비음수 누적 가산 보상이다. 일반 경쟁비율은

$$
\rho(A)=\inf_{I:\mathbb E[R_O(I)]>0}
\frac{\mathbb E_{\omega,\xi}R_A(I,\omega,\xi)}{\mathbb E_\omega R_O(I,\omega)}.
$$

같은 요청 순서에 대한 기대 보상의 비, 여러 실현에서의 개별 비율 평균과 다르다. zero denominator는 별도 처리한다. 이하 비용의 비교는 이 비율을 사용하지 않는다.

| 분모 | 미공개 요청 | 사용 전 실제 점유시간 | 용도 |
|---|---|---|---|
| ONLINE | 모름 | 모름 | 운영 규칙 |
| OPT-SEQ | 전체 요청열 앎 | 모름, 원문에 정해진 시점에 반환 관측 | Goyal 등, Baek·Wang, Bei 등과 비교할 때의 정의 |
| OPT-PATH | 전체 요청열 앎 | 모든 정의된 잠재 외생 실현 앎 | 동일 실현 입력의 hindsight 물리 최적; 연구 상한 |
| LP-UB | 원 논문별 다름 | 평균 점유 제약 등 완화 | 정수 실행가능성을 보장하지 않는 수학적 상한 |

최대화에서 $\mathbb E R_{\rm PATH}\ge R_{\rm SEQ}$이며, 최소화에서 $C_{\rm PATH}\le C_{\rm SEQ}$이다. OPT-SEQ는 미래 요청을 알아도 미공개 화물을 미리 상차할 수 없다. OPT-PATH가 모든 미래를 알아도 법규·시간·물리적 자원 제약을 지켜야 한다. 자료: Goyal 등 (2025), Operations Research 73(4):1897–1915, §1 및 Appendix H.1, H.2, https://doi.org/10.1287/opre.2021.0695 ; https://arxiv.org/pdf/2002.02430 . 이 논문의 LP 점근적 밀착도 무한대에 가까운 유형별 재고 조건에서만 성립한다(Appendix H.3).

### 2.2 출판된 불가능성: 강한 oracle이 틀린 것이 아니라 보장 대상이 다르다

Goyal 등 Appendix H.1은 n개의 동일 자원, 점유시간 0 또는 무한대가 각각 1/2 확률, 모든 자원에 호환되는 $n^2$개의 도착을 구성한다. 온라인 기대 보상은 최대 2n이지만, 실제 점유시간을 미리 읽는 benchmark는 높은 확률로 거의 모든 요청을 할당할 수 있다. 따라서 이 oracle에 대한 양의 상수 경쟁보장은 없다. 출처 https://arxiv.org/pdf/2002.02430 (Appendix H.1, PDF p.82). 무한 시간이나 0틱 때문에만 생기는 문제라는 반론을 아래 자체 유도로 시험한다.

**자체 유도: 유한 양의 점유시간만으로도 정보 격차.** 자원 1대, 한 위치, t=0,…,n−1에 동일 보상 1의 요청 한 개씩. $D_t=1$ (확률 $p=n^{-1/2}$), $D_t=n$ (확률 $1-p$), 사용 전에 미관측, 요청별 잠재 표본 독립. 즉시 수락 또는 거절, 끝날 때까지 자원 점유. 보상은 문헌처럼 수락 시 지급하는 가상 가산 보상이다. 온라인은 수락한 첫 장기 작업 이후 더 이상 일을 할 수 없다. 수락 여부는 현재 잠재 점유시간에 독립이므로 어떤 비선견 정책도

$$
\mathbb E[R_A]\le\sum_{k=0}^{n-1}p^k=\frac{1-p^n}{1-p}\le\frac1{1-p}.
$$

PATH는 짧은 작업을 전부 선택할 수 있어 $\mathbb E[R_{\rm PATH}]\ge np=\sqrt n$이다. 따라서

$$
\frac{\mathbb E[R_A]}{\mathbb E[R_{\rm PATH}]}\le\frac{1}{(1-n^{-1/2})\sqrt n}\longrightarrow0.
$$

n은 요청 수 및 시간 창의 크기, D는 틱, p와 비율은 무차원. 서로 다른 요청에 대한 실현은 사전에 추출하되 oracle만 읽는다. 이 예는 종료 전에 완료만 보상하는 모형의 증명이 아니다. 보상 정의를 바꾸는 것은 별도 문제다. 출처: 본 보고서 직접 유도, 관련 문헌 H.1 https://arxiv.org/pdf/2002.02430 .

이 결과는 TAKT에서 PATH를 버리자는 주장이 아니다. PATH는 작은 판에서 최적 여지를 평가하는 데 적합하되 낮은 PATH 비율은 **온라인 정보 부족과 정책 품질을 함께 측정**한다. 같은 작은 판에서 OPT-SEQ 또는 현재 관측 정보에서의 최적 정책도 계산하여 차이를 분리한다.

### 2.3 더 강한 반대 결과: 요청 의존 점유시간

Gong, Goyal, Iyengar, Simchi-Levi, Udwani, Wang (2022), Management Science 68(7):4772–4785, https://doi.org/10.1287/mnsc.2021.4134 에서 제품별 iid 사용시간의 myopic 1/2 결과와 함께 고객 유형에 따라 사용시간이 달라지는 일반화에서는 비자명 경쟁보장이 존재하지 않음을 제시한다. Goyal 등의 공개 원문 Appendix H.5(Lemma H24)는 도착별 확정 점유시간이 요청 공개와 동시에 알려지는 경우에도 일반 상수 경쟁비율이 없다고 한다. https://arxiv.org/pdf/2002.02430 . 즉 ETA를 정확히 추정해도 미래 주문을 모르는 문제가 해결되지는 않는다.

도크, 교통, 경로 길이, 적재 품목과 남은 법정 시간이 순회 길이에 영향을 주는 TAKT에서는 다음과 같은 조건부 분포를 별도 검증해야 한다(제안).

$$
S_i(u\mid x)=\Pr(D_i>u\mid X=x),\quad
X=(\text{origin},\text{destination},\text{stops},\text{driver},\text{dock state},\text{time}).
$$

원 모형의 조건은 $F(D_{ij}\mid\mathcal F_{a_j},i,j)=F_i(D)$ 및 사용 간 독립성이다. 경험적 검정의 귀무가설을 두고 과거 자료에서 공장·노선·시간대별 CDF와 생존시간을 비교한다. 귀무가설 기각 실패는 독립성 증명이 아니다. 실제 순회 이벤트 표본 및 검정값: not found.

공통 혼잡의 간단한 반례: 같은 시각 투어의 $D=2+3Z$, $Z\sim\mathrm{Bernoulli}(1/2)$. 각각 D는 2/5틱 동일 주변분포이나 같은 시각 두 투어의 공분산은 $9/4$ ticks²이며 상관계수 1이다. 독립 모형은 동시에 늦는 확률 1/4로 계산하지만 실제 공통충격은 1/2이다. 이는 가상 수치이며 아래 29대 실험의 한 생성 조건이다. 독립인 경우와 같은 평균·주변분포를 유지하여 의존성만 스트레스한다.

## 3. 표준 정책의 실패 형태와 잘못된 복제 방지

다음 표는 일반 보고서의 이론 설명을 최소한으로 참조하고, 실패 조건 및 잘못 쓰기 쉬운 결과를 우선 정리한 것이다.

| 출판 결과와 모형 | 보고 비율 | 깨지는 조건/반대 증거 | 출처 |
|---|---|---|---|
| Karp·Vazirani·Vazirani, STOC 1990, 비재사용 비가중 | Ranking $1-1/e$ | 재사용, 위치 전이, 보완성까지의 정리가 아니다 | https://doi.org/10.1145/100216.100262 |
| Delong·Farhadi·Niazadeh·Sivan·Udwani, MOR 49(3):1825–1854, 2024(온라인 2023), 공통 확정 d, 정점 보상, 단위 재고 | G=0.5 타이트, PR≥0.589, OPD≥0.505 | 매 도착 재추첨은 비가중의 경우 Random이 되고 최악 0.5로 되돌아감; §3, 공통 d 아님에 주의 | https://doi.org/10.1287/moor.2022.0242 ; https://arxiv.org/pdf/2110.07084 |
| Goyal·Iyengar·Udwani, OR 2025, 유형별 대량재고, 독립 점유 | G-ALG 표본화 $1-1/e-O(\sqrt{\log c_{\min}/c_{\min}})$, 극한 0.6321 | Balance의 특정 함수는 0.626 미만, 단순 RBA 일반 분포 보장 아님; 강한 PATH에 대한 불가능성 | https://doi.org/10.1287/opre.2021.0695 ; https://arxiv.org/pdf/2002.02430 |
| Gong 등, MS 2022, 제품별 iid 사용시간 | myopic≥0.5 | 고객별 시간 일반화에서 비자명 보장 없음 | https://doi.org/10.1287/mnsc.2021.4134 |
| Dickerson·Sankararaman·Srinivasan·Xu, ACM TEAC 9(3), 2021 | OM-RR-KAD, LP 대비 $1/2-\epsilon$; adaptive도 동일 LP 기준 $1/2+o(1)$ 상한 | 도착 분포 사전 지식, 서로 다른 LP 분모, 실제 경로 정수 feasibility 아님 | https://doi.org/10.1145/3456756 ; https://digitalcommons.njit.edu/fac_pubs/3835/ |
| Baek·Wang, OR Letters 2026, 107480 | G≥$1/(2-p)$, 기하분포 $(1+p)/2$ | $p=\min_i\Pr(D_i=1)$은 한 틱 반환 확률; 차량 유휴율 아님. 요청 의존 시간에 일반화 금지 | https://doi.org/10.1016/j.orl.2026.107480 |
| Bei·Tang·Wu, 2026 arXiv 프리프린트 | 단위 재고 iid의 Ranking $(5-2\sqrt3)/3$≈0.511966; 가중 0.500034 | 원문 독립 분포 및 가산 보상, 가중 환원 독립 표본 접근. 동료심사 판본 확인 not found | https://arxiv.org/abs/2610.01993 |

### 3.1 Greedy와 보존 탐욕: 강한 기준을 빼면 생기는 거짓 양성

정점 보상 $r_i$가 고정인 모형에서는 $i^*=\arg\max_{i\in S_j} r_i$, $S_j$는 현재 호환·유휴 자원 집합이다. 원래의 공통 d 충전 증명에서는 한 G 매칭에 오프라인의 현재 요청과 동일 자원 점유구간 내 최대 한 요청을 충전한다. 따라서 $OPT\le2G$. 요청별 d 또는 다음 위치가 달라지면 하나의 점유구간에 여러 기회가 사라져 같은 증명을 쓸 수 없다. 근거 Delong 등 §2–3 https://arxiv.org/pdf/2110.07084 .

자체 예: 특수차량 X는 일반·특수 모두 가능, 일반차량 Y는 일반만 가능. 첫 요청 일반, 두 번째 특수이고 반환 전에 도착. X 우선 G는 1, Y 우선 G는 2, 랜덤 순위 평균 1.5. 모든 보상 동일, 위치 변화 없음. 이때 랜덤이 G보다 50% 좋다는 표현은 비교군을 바꾸면 25% 나쁘다는 표현으로 뒤집힌다. 직접 계산이며 논문 정리 자체에 대한 반박 아님.

따라서 현행 점수의 동점 내에서 현재 관측 호환성을 기준으로 덜 유연한 자원을 먼저 쓰는 S를 비교군에 포함한다. 다만 S도 일반 우월하지 않다. 예컨대 첫 일반 요청 뒤에 특정 위치에 전문차량이 있어야 하는 경우에는 범용차량을 먼저 보존하는 것이 항상 옳지 않다. 이 정책은 정리로 보장된 알고리즘이 아니라 강한 실무 기준 후보다. 신규 관련 문헌 Simchi-Levi·Zheng·Zhu(2025), Management Science 71(10):8908–8926, https://doi.org/10.1287/mnsc.2023.02588 는 재사용/네트워크 자원/시간감쇠 보상을 구조에 따라 달리 모델링하고 단순 greedy 계열을 분석한다. 해당 연구의 정확한 상수별 전제는 본 조사에서 전문을 확보하지 못해 not found로 남긴다. 이 논문이 BOM 결합비용이나 물리적 차량 결합을 자동으로 보증한다고 해석하지 않는다.

### 3.2 Periodic Reranking: 주기 길이와 실제 반환의 불일치

공통 확정 d에서 PR을 유도하면, $k=\lfloor (a_j-a_0)/d\rfloor$, 각 k마다 독립 균등 $u_{ik}$를 생성한다. $g(u)=e^{\beta(u-1)}$, $\beta=0.89$; 선택은

$$
i^*=\arg\max_{i\in S_j}r_i(1-g(u_{ik})).
$$

r은 보상단위, u와 g는 무차원, d는 시간. 비가중이면 주기 내 고정 순열이다. 공통 d 한 구간 안에 동일 자원은 최대 한 번만 매칭되며 반환 때에는 새 구간의 순위가 사용된다는 사실이 증명에 쓰인다. 출처 Delong 등 Alg.1 §3 https://arxiv.org/pdf/2110.07084 .

원문의 Example 3.1은 두 자원·두 번의 독립적인 두 요청 묶음에서 첫 묶음의 올바른 순위와 다음 묶음의 올바른 순위가 반대인 예를 준다. 고정 Ranking은 항상 한 묶음을 놓친다. 반면 매 도착 새 순열도 무작위 즉시 선택과 같아져 최악값이 greedy와 동일하다는 반대 방향의 경계가 존재한다. 출처 같은 논문 §3 p.7. 예시는 Ranking 전체 경쟁비율 상한의 증명이 아니다.

TAKT에서 $\bar d$를 사전에 정해 같은 수식으로 쓰는 후보를 PR-inspired라고 부른다. $D<\bar d$인 자원은 주기 내 여러 번 사용될 수 있고 $D>\bar d$인 자원은 반환 전에 여러 번 순위가 바뀐다. 새 순열을 실제 완료시각에 맞춰 사후 설정하면 미래 정보 누출 위험이 있다. 평균 D를 넣는 방법의 일반 보장: not found. 주기 후보 여러 개의 성능을 같은 시험 시드에서 보고 가장 좋은 값만 선택하면 비교는 탐색적일 뿐 검증이 아니다.

### 3.3 Correlated selection: 선택과 가용성 사이에 조건부 편향이 생긴다

원 OCR/OPD는 단순 차량 라운드로빈이 아니다. 두 후보를 제안한 뒤 무작위 송신/수신 및 이전 선택 기억을 사용한다. 후보 제안 Q_j는 실제 난수로 실현된 가용성에만 조건화한 목록이 아니라 이론의 기대 가용·매칭 확률을 사용한다. $p_j^i$는 자원 i 가용 확률, $\Delta\mu_j^i$는 매칭 확률 증가, $u_j^i$는 이전 제안에서 가용했으나 미매칭된 확률, $q_j^i=p_j^i-u_j^i$는 반환 부분이다. 두 후보 제안 및 이전 제안이 같은 점유 창 내인 경우 원문의 보강 조건:

$$
\Delta\mu_j^i\ge\tfrac12 p_j^i+\gamma u_j^i,\quad\gamma=1/32.
$$

기대 보상을 dual 항으로 나누는 원문의 방식은

$$
\Delta\beta_j^i=r_i\big[\beta_1q_j^i/2+\beta_2(\Delta\mu_j^i-q_j^i/2)\big],
$$

$$
\Delta\alpha_j^i=r_i\big[(1-\beta_1)q_j^i/2+(1-\beta_2)(\Delta\mu_j^i-q_j^i/2)\big].
$$

두 항의 합은 $r_i\Delta\mu_j^i$. $\beta_1=(3+4\gamma)/(6+6\gamma)=50/99$, $\beta_2=1/(2+2\gamma)$, 크기 1~2인 후보 제안을 기대 dual 증가로 고르고 선택 자원이 실제 유휴일 때만 매칭한다. 근거: Delong 등 Alg.2–3, §4 https://arxiv.org/pdf/2110.07084 . 알고리즘의 전체 설명은 일반 조사 §3.3에 이미 있다.

비판: 항상 실제로 유휴인 차량만 두 개 골라 번갈아 선택하면 제안 및 선택·가용성 사건이 다르므로 위 부등식의 적용 대상이 아니다. 현재 가용 조건부 분포와 무조건 주변확률을 혼용하는 구현에 0.505를 붙이지 않는다. C(최근 사용이 가장 오래된 가용 차량 우선)는 현장 후보로는 구현 가능하나 원 OCR이 아니다. 이 연구의 C 실패는 상관 휴리스틱의 반증이지 OCR 정리의 반증이 아니다. 공식 원형의 실행 가능한 저장소, 독립 반복 재현 보고, 원형 OCR과 TAKT C의 동등성 증명: not found.

### 3.4 대량재고 Balance의 반례

$y_i(t)$는 현재 가용 대수, $z_i(t)$는 가장 높은 가용 단위 순번, $c_i$는 초기 동질 재고, $r_i$는 정점 보상. Balance는 $r_i(1-e^{-y_i/c_i})$, RBA는 $r_i(1-e^{-z_i/c_i})$를 비교한다. Goyal 등 Theorem 1과 Appendix A.1, Example A.2는 2점 사용분포와 낮은 보상의 비재사용 대체 자원을 구성하여 특정 Balance의 경쟁비율을 0.626 미만으로 제한한다. 유체화 후에도 이 반례의 본질은 남는다. 출처 https://arxiv.org/pdf/2002.02430 .

따라서 '잔여 대수 비율만으로 충분하다', '29대이므로 대량재고 정리가 적용된다'는 두 주장은 모두 기각한다. $c_{\min}=\min_i c_i$이고 전체 29대가 아니라 서로 완전히 대체 가능한 유형의 최소 재고다. 29대의 실제 호환 유형별 재고 및 $c_{\min}$, asymptotic 오차의 유한재고 수치 상수: not found. 위치·운전자·트레일러 결합을 포함한 호환 그래프에서 유효 재고가 1 이하가 되면 대량재고 직관과 거리가 멀어진다.

## 4. 차량 물리 제약에서 실제로 발견된 오류: 새 문헌 근거

### 4.1 재검증 없이 얻는 가짜 feasible

Krebs와 Ehmke(2023), Annals of Operations Research 326:561–579, https://doi.org/10.1007/s10479-023-05238-0 §5는 공개된 3L-CVRP best-known solutions(BKS)의 검증에서 보고된 수치와 제공된 세부 결과가 서로 다른 경우를 기록한다. 일부 요약 결과는 상세 자료 부재로 검증 불가능했고 Tarantilis 등의 인스턴스 번호 34에 대해서는 해당 공개 결과에서 feasible 해를 찾지 못했다고 보고한다. 이는 문헌 내 실제 재검증 실패이며 전체 알고리즘이 틀렸다는 뜻은 아니다. 원시 해와 별도의 독립 검증기를 저장해야 한다는 직접 근거다.

Tamke, Linß, Kuttner, Buscher(2026), European Journal of Operational Research 331(3):790–808, https://doi.org/10.1016/j.ejor.2025.10.010 ; 공개 초록 https://arxiv.org/abs/2402.14868 은 지지 면적 조건이 있는 3D 적재에서는 기존 불가능 경로에 고객을 추가하여 가능 경로가 되는 incremental feasibility property를 보고한다. 불가능 경로의 모든 superset을 삭제하는 가지치기는 틀릴 수 있다. 논문의 세부 cut 증명 전체는 출판사 접근 제한으로 검증하지 못했다. 공개 소스·데이터 https://github.com/felicze/3l-cvrp 에서 여러 제약 변형별 해가 제공되며, 지지 제약을 끈 일부 변형에서 아이템이 떠 있는 배치가 가능하여 다른 검증기로 불가능 판정을 받을 수 있다는 저자 README 주의도 확인했다. 라이선스 원문 전체·자체 빌드 실행 결과: not found.

Krebs·Ehmke(2021), EURO Journal on Transportation and Logistics 10:100043, https://doi.org/10.1016/j.ejtl.2021.100043 는 트레일러가 있는/없는 트럭의 정역학 기반 축하중식을 다루며 매 배치 후 검사 필요성을 설명한다. Gimenez-Palacios·Alonso·Alvarez-Valdes·Parreño(2023), Computers & Industrial Engineering 175:108844, https://doi.org/10.1016/j.cie.2022.108844 는 여러 정차의 축하중·안정성을 포함한 정수 적재모형과 split delivery 조건을 분석한다. 실제 TAKT의 축군/차량 제원 및 현장 실험은 not found.

### 4.2 자체 수치 반례: 하역 후 총중량이 줄어도 앞 축은 과부하

가상 2지점 지지모형(트랙터/트레일러 실제 다축 제원과 다름): 앞 지지점 x=0m, 뒤 지지점 L=4m. 하중 질량 m_f(t), 중심 x_f(m). 공차 및 지지점의 기존 반력은 빼고 화물의 기여만 본다.

$$
R_{\mathrm{front}}/g=\sum_f m_f(1-x_f/L),\qquad
R_{\mathrm{rear}}/g=\sum_f m_fx_f/L.
$$

R은 N, g는 중력가속도 m/s², R/g와 m은 동일 질량단위(아래 t=톤). 전방 화물 A 4t, x=0; 오버행 화물 B 2t, x=5. 가상 허용 화물 기여 front≤3.8t, rear≤2.5t, 총량≤6t로 놓는다.

| 상태 | 화물 | 총량 t | front R/g t | rear R/g t | 결과 |
|---|---|---:|---:|---:|---|
| 출발 | A+B | 6 | 3.5 | 2.5 | 통과 |
| 정차 1, B 배송 후 | A | 4 | 4 | 0 | 앞 지지점 초과 |
| 대안 정차 1, A 배송 후 | B | 2 | −0.5 | 2.5 | 음의 화물 기여; 공차와 결합부 반력, 접촉 유지 등 추가 확인 필요 |

음의 화물 기여 자체가 전체 반력 음수를 뜻하는 것은 아니다. 이 숫자는 가상의 물리 반례이며 법정 실제 제한값이 아니다. 실제 차량에 대해서는 공차·킹핀·축군·최소 조향축 하중과 제작사 제약을 포함해야 한다. 근거 정역학의 응용: https://doi.org/10.1016/j.ejtl.2021.100043 . 위 수치는 본 보고서 자체 계산.

정차마다 $M_{k+1}=(M_k\setminus U_k)\cup P_k$로 화물 집합을 업데이트하고 $\sum_{f\in M_k}m_f$ (kg), 체적 및 실제 non-overlap·지지·하역·축하중을 다시 확인한다. 픽업은 release 이후, 하역은 픽업 이후. $s_{k+1}\ge s_k+\sigma_k+\tau_{k,k+1}$, 모두 틱, $\sigma_k$는 정차 서비스와 필요한 대기/조치, $\tau$는 주행시간이다. 적재량은 감소해도 feasible 집합이 단조 증가한다고 단정하지 않는다.

### 4.3 결합·해제와 점유 중복을 검증할 체크

정확한 차량 상태에서 $x_{ihP}=1$인 확정 배차는 각 자원에 대해 서로 겹치는 시간에 최대 하나여야 한다.

$$
\sum_{h,P}x_{ihP}\mathbf1(t\in[b_{iP},e_{iP}))\le1,\quad
\sum_{i,P}x_{ihP}\mathbf1(t\in[b_{hP},e_{hP}))\le1.
$$

화물은 동시에 둘 이상의 트레일러에 존재하지 않으며 전달 이전에 픽업 또는 합법적 이관을 거쳐야 한다. 이관 시 양쪽 적재 상태를 다시 검증한다. 트랙터가 먼저 풀리는 drop-trailer와 하나의 차량이 모든 구간에서 결합된 모형을 명시적으로 구별한다. 이는 본 연구의 구현 제안이다. 적재 재검증 도구와 범위: https://doi.org/10.1007/s10479-023-05238-0 ; 원 엔진 EU 운전 규칙 유지 및 법령 참조 https://eur-lex.europa.eu/eli/reg/2006/561/oj . 본 보고서는 실제 차량의 법적 인증을 하지 않는다.

## 5. 택시/합성 수치의 반대 해석: 상한, 배치 대기, 데이터 검열

### 5.1 기존 seed의 실험을 공장 근거로 쓰지 못하는 이유

Dickerson 등(2021), ACM TEAC 9(3), https://doi.org/10.1145/3456756 ; 저자 원문 https://jpdickerson.com/pubs/dickerson21allocation.pdf ; NJIT 서지 https://digitalcommons.njit.edu/fac_pubs/3835/ . 일반 조사에서 확인한 2013 NYC 30대, 5분 단위, 학습 12일/시험 19일, LP 기반 방법의 그래프상 약 0.5–0.7 비율은 거리 기반 가산 보상 및 논문 LP 분모를 쓰며, 도킹 위치로 복귀하는 모형이었다. 차량 수가 29와 비슷하다는 사실은 전이 근거가 아니다. 개별 시험일 원시 성능과 독립 재현 자료: not found. 확률 도착을 사전 추정하는 모델에 테스트 기간의 도착확률을 실제로 읽도록 하면 더 이상 동일 정책이 아니다.

Goyal 등 Appendix I, Table 6(n=20, κ=1, exponential, c=5)에서 RBA .96750, Balance .96650, greedy .97510, Sample G-ALG .91201; Weibull c=25에서는 .95822, .94865, .96916, .95812다. 이는 저자 합성 실험에서 기대 LP 대비 보고한 평균 비율이며 더 좋은 최악 경쟁보장을 갖는 알고리즘이 그 특정 실험에서도 우위라는 주장을 부정한다. 저자 원문 https://arxiv.org/pdf/2002.02430 (Appendix I). 원시 결과 CSV/독립 재현 not found.

### 5.2 추가 원문: 더 많은 처리와 더 짧은 대기는 동시에 개선되지 않는다

Engelhardt 등(2026), European Transport Research Review 18:52, FleetPy 논문 https://doi.org/10.1186/s12544-026-00823-3 §4.1은 Manhattan 2018-11-12 표본 21,400개 요청, 180대, 차량당 최대 4명, 60초 갱신, 최대 대기 480초, 상대 우회 상한 40%로 실험하였다.

| 정책 | 서비스된 사용자의 비율 | 평균 대기(분) |
|---|---:|---:|
| insertion heuristic (IH) | 89.0% | 4.32 |
| linear assignment (LA) | 89.6% | 4.35 |
| Alonso-Mora (AM) | 90.0% | 4.70 |

출처: 위 논문 §4.1 Fig.7, 저자 보고 숫자. 서비스율 분모 전체 실험 사용자, 대기 평균의 세부 제외 규칙은 본문 해당 절만으로 추가 확인 not found. AM이 서비스율은 높지만 평균 대기 역시 높다. 이 사례는 보상 정의의 선택이 정책 순위를 바꿀 수 있음을 보여 주며, 공장 비용 수치는 아니다. 공개 재현 스냅샷 https://github.com/TUM-VT/FleetPy/tree/1.0.1/studies/paper_2025_applications ; 입력 https://doi.org/10.5281/zenodo.15187906 ; study zip https://doi.org/10.14459/2026mp1846790 . 실제 빌드와 독립 재실행은 not found.

Bao·Gao·He·Oliehoek·Cats(2026), Transportation Research Part C 187:105644, https://doi.org/10.1016/j.trc.2026.105644 , Table 1의 ride-hailing 결과는 다음과 같다(20회 평균±표준오차, 단위 초).

| 배차 시점 | 픽업 대기 | 매칭 대기 | 총대기 |
|---|---:|---:|---:|
| 즉시 배차 | 300.7±1.9 | 1.7±0.4 | 302.4±1.6 |
| 5초 배치 | 276.8±1.8 | 6.8±0.3 | 283.6±1.6 |
| 15초 배치 | 252.0±1.6 | 16.7±0.3 | 268.7±1.3 |
| 30초 배치 | 245.6±1.6 | 31.1±0.3 | 276.7±1.2 |
| 60초 배치 | 235.4±1.4 | 62.5±0.3 | 298.0±1.2 |
| 저자 학습 정책 | 247.2±1.6 | 15.3±0.3 | 262.5±1.5 |

출처: 위 DOI Table 1, 기관 출판기록 https://repository.tudelft.nl/record/uuid%3Abe42d8b1-ccad-4fa0-81df-3ac4c9af018a . 원문 상세 데이터는 요청 시 제공으로 명시; 이번 독립 재현 자료 not found. 60초 정책은 15초보다 픽업 시간이 짧지만 총 대기는 길다. 따라서 현재 요청 후보가 더 많아질 때까지 기다리는 것이 항상 좋다는 결론도 반대된다. 배치 시간과 PR 순위 갱신 주기는 서로 다른 레버다. 시간을 바꾸면 법적 운전시간이나 BOM 정지가 바뀌는 제조업에는 효과크기를 이식하지 않는다.

Qin·Luo·Yin·Sun·Ye(2021), Transportation Research Part C 129:103239, https://doi.org/10.1016/j.trc.2021.103239 의 초록/하이라이트도 수급이 균형에 가까울 때 지연 매칭의 이점 및 대기-픽업 tradeoff를 제시한다. 정확한 수급 임계와 공장 데이터에서의 반대 조건 수치: not found.

### 5.3 완주 기록은 외부 수요의 전수가 아니다

Wang·Miwa·Morikawa(2023), Transportation Research Part B 167:171–195, https://doi.org/10.1016/j.trb.2022.11.014 는 관측 픽업과 미충족 수요를 구별하여 GPS 궤적을 이용한 수요 추정을 제안한다. 이는 픽업 기반 수요에 검열이 있을 수 있다는 직접 근거다. TLC https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page 및 2009–2018 배포 자료 https://doi.org/10.3886/ICPSR37254.v1 은 데이터 정확성/완전성에 대한 보증을 제공하지 않는다. 미충족 수요의 ground truth, 실제 공장 도크 대기분포 및 트레일러 호환, 법정 휴식·BOM 데이터: not found.

제안: 실제 발생 수요 $N^*$, 관측 수락/픽업 지시자 $Y_j$, 관측수 $N_{\rm obs}=\sum_{j=1}^{N^*}Y_j$. $Y_j$가 위치와 가용 상태에 의존하면 관측 OD 분포는 정책 의존 선택표본이다. $\widehat F(d)=\sum_{\ell=1}^{n_{\rm obs}}\mathbf1(D_\ell\le d)/n_{\rm obs}$은 관측 완료 건의 분포일 뿐 전체 투어의 분포가 아니다. 분모 n_obs=0이면 not found. 미완료 점유시간을 0으로 채우지 않는다. 관측 pickup을 release로 쓰는 경우 기다렸다가 탔을 가능성을 무시하는 가정임을 표시한다.

TAKT의 기본 검증은 외부 주문 생성기와 release를 기준판과 동일하게 유지한다. 택시 수요를 실제 부품 수요로 바꾸는 것은 별도 대안 팔이다. 참고 데이터 제공과 검열 근거는 위 URL들.

### 5.4 공간적 이동을 포함하는 이론의 다른 상수

Christman·Chung·Jaczko·Li·Westvold·Xu·Yuen(2020), IWOCA, New Bounds for Maximizing Revenue in Online Dial-a-Ride, https://pmc.ncbi.nlm.nih.gov/articles/PMC7254915/ ; 확장판(2021), SN Operations Research Forum, https://doi.org/10.1007/s43069-021-00076-x . 시간 제한·공개 요청을 처리하는 비선점 단일 서버에서 논문은 deterministic 온라인에 대한 1/2 수익 상한, 마지막 두 세그먼트 수익에 대해서는 양의 일정 분율 보장 불가를 제시한다. SBP의 비용비율식(논문의 OPT/ALG 표기)은 추가 제한 아래 비균일 수익 5, 균일 수익 4로 보고한다. PMC 원문 검색 색인에서 theorem/lemma를 확인했으나 직접 open은 reCAPTCHA 제한. 완전한 증명 독립 검증 not found. 이를 현재 TAKT의 새 비율로 이식하지 않는다.

Birx·Disser·Schewior(2019), APPROX/RANDOM, LIPIcs 145 article 21, https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2019.21 는 실수 직선상 open non-preemptive dial-a-ride의 완료시간 최소화에서 경쟁비율 하한 2.0585, 알고리즘 상한 2.6662를 보고한다. 여기서 경쟁비율은 ALG 시간/OPT 시간(작을수록 좋음)으로 재사용 매칭의 보상비와 방향부터 다르다. 이동·선행·유한 종료가 있는 상황에서 보상 매칭과 다른 문제가 된다는 반대 측 자료다.

## 6. 직접 실행 1 — 미래 시간 정보의 기여를 분해하는 소형 전수 열거

이번 실험은 일반 보고서의 특수능력/확정 실현 전수와 구별하여, **최적 정책이 D를 알고 선택하는지 여부**를 직접 비교하였다.

### 6.1 완전한 실험 정의

두 노드 0,1. t=0,1,2 각 시점 요청 하나, 모든 자원 동질, 동일 위치에서 즉시 수락/거절만 가능, 수락하면 해당 요청의 목적지에서 D틱 후 다시 가용. 빈 이동 불허. D∈{1,3} 각각 확률 1/2, 요청별 독립 잠재 실현; 동일 요청은 어느 자원이든 같은 D이며 수락 전에 숨긴다. 수락 건수만 보상(완료 시각이 2 이후여도 수락 보상 지급). 초기 위치 다섯 조건 (0,), (0,0),(0,1),(1,0),(1,1). OD열은 $(2^2)^3=64$개, 각 D열은 $2^3=8$개. 총 $5\times64\times8=2560$개. 각 OD 그룹에 대한 기대 보상을 별도 계산한다. 가상의 시간 단위이고 실제 30초 보정 아님.

G는 가능 최소 ID; P는 2틱마다 독립 순열(가능한 모든 순열 경로를 정확히 평균); C는 마지막 선택이 가장 오래된 자원 우선, 동점 ID. P/C는 실제 가용만 보며 원 논문의 보장 밖이다.

상태 s=(각 차량의 가용시각, 목적 위치). $T_i(s,j,d)$는 자원 i를 t+d까지 점유시키고 목적지로 갱신. $S_j(s)$는 현재 호환·유휴 집합. 두 정답지의 차이는 최대와 평균의 순서이다.

$$
V_{\rm PATH}(j,s;\mathbf d)=\max\{V_{\rm PATH}(j+1,s;\mathbf d),
\max_{i\in S_j(s)}[1+V_{\rm PATH}(j+1,T_i(s,j,d_j);\mathbf d)]\}.
$$

$$
V_{\rm SEQ}(j,s)=\max\{V_{\rm SEQ}(j+1,s),
\max_{i\in S_j(s)}[1+\tfrac12 V_{\rm SEQ}(j+1,T_i(s,j,1))+\tfrac12 V_{\rm SEQ}(j+1,T_i(s,j,3))]\}.
$$

두 식의 말단은 0이다. 이 실험에서는 정수시간 다음 틱이 되었을 때 이전 차량이 반환했는지 여부를 보면 D=1 또는 3을 알 수 있다. 따라서 SEQ 상태에 남은 가용시각이 있더라도 미래의 미사용 D를 읽는 일이 없다. 실제 복잡한 D에서는 완료 여부만으로 종료시각을 알 수 없으므로 경과시간/조건부 잔여분포를 상태로 갖는 별도 정보 DP가 필요하다.

### 6.2 실제 실행 결과

아래 합계는 64 OD 그룹의 기대값 합, 최악비율은 $V_{\rm PATH}$ 기대값 양수 그룹만 대상으로 한 $\min \mathbb E[R_A]/\mathbb E[R_{\rm PATH}]$. 전체 이론적 경쟁비율이 아니다.

| 초기 위치 | 실현 수 / 양의 분모 OD 수 | ΣPATH | ΣSEQ | ΣG | ΣP | ΣC | PATH>SEQ 그룹 | G/P/C 최악비율 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| (0,) | 512 / 56 | 76.5 | 75 | 74 | 74 | 74 | 6 | 2/3 |
| (0,0) | 512 / 56 | 101.5 | 101.5 | 101.5 | 101.5 | 101.5 | 0 | 1 |
| (0,1) | 512 / 64 | 138 | 137 | 135 | 135 | 135 | 4 | 2/3 |
| (1,0) | 512 / 64 | 138 | 137 | 135 | 135 | 135 | 4 | 2/3 |
| (1,1) | 512 / 56 | 101.5 | 101.5 | 101.5 | 101.5 | 101.5 | 0 | 1 |
| 합 | 2,560 / 296 | 555.5 | 552 | 547 | 547 | 547 | 14 | 2/3 |

모든 320 OD-초기상태 그룹에서 P와 G의 기대 수락 건수는 동일했고 C도 합계·최악에서 동일했다. 원인 후보: 이 짧은 동질 문제에서는 같은 위치에 있는 차량 간의 순위 선택이 정책 결과에 영향을 줄 여지가 작다. 이는 보편적인 동등성 증명이 아니다. 소스: 본 보고서 직접 실행, 6.1의 전수 생성 정의 및 아래 의사코드. 모든 replay 결과가 PATH 이하임을 assert로 확인하였다.

특히 한 차량 A, 세 요청 모두 A→A에서 $\mathbb E PATH=2$, $\mathbb E SEQ=1.75$, G/P/C=1.75. 전부 같은 미래 요청을 알아도 미실현 시간을 아는 oracle과는 차이가 난다. 이 작은 사례에서는 알고리즘 개선 여지가 아닌 정보 가치로 0.25건의 격차가 생겼다.

재현 의사코드(계산에 사용한 완전한 전수 범위와 재귀; 메모이제이션 가능):

~~~text
for init in [(0,), (0,0), (0,1), (1,0), (1,1)]:
    for od in product([(0,0),(0,1),(1,0),(1,1)], repeat=3):
        seq = SEQ_DP(0, initial_states)             # 위 수식
        for ds in product([1,3], repeat=3):
            opt = PATH_DP(0, initial_states, ds)
            G,C = replay(current_request, returned_resources, policy)
            P = mean(replay(..., ranks) for ranks in
                     product(permutations(range(len(init))), repeat=2))
            assert max(G,C,P) <= opt
            aggregate expectation with weight 1/8
        if E_PATH>0: update worst ratios
        compare E_PATH and seq, and E_P vs E_G
~~~

반증 범위: 위치 변화, 독립 사용시간, 동일 가산 보상, 3개 공개 요청으로 제한. 실물 법규·적재 없음. 실제 29대 엔진에 대한 정리나 본 실험으로 확률 Ranking 2026 프리프린트의 보장을 반박한다는 주장 금지.

## 7. 직접 실행 2 — 29대, BOM 보완성·공통충격과 목표 역전

일반 조사 §8의 건수 최대화 합성 실험을 확장한 별도의 실험이다. 실제 TAKT를 수정하거나 그 시드/장부를 바꾼 것이 아니다. 외부 수요, 초기 차량 및 물리적 호환 조건은 각 합성 시드에서 모든 팔에 동일하다. 실물 엔진 법규와 적재 기하 미구현을 명시한다.

### 7.1 합성 생성 및 정책

H=18 추상 틱, 노드 0,1,2, 29대, ID0~9 능력 1(일반/특수 가능), ID10~28 능력 0(일반만), 초기 위치 i mod 3. 능력은 고정 결합 차량을 나타내는 추상 속성이다. 트랙터/트레일러 분리 및 실제 법규는 이 합성 모델에 없다. 요청 수락 시 출발 노드에서 목적지로 이동, 배송은 반환과 같은 시각이다. 같은 위치에서만 즉시 수락 가능, 빈 이동 금지, 요청 대기·추가 삽입 금지. 이 제한은 모든 팔과 oracle에 동일.

외부 작지 48개, 각각 일반 화물 A와 특수 화물 B가 모두 필요. 작지 g의 release $a_g$는 0~11 균등, B 공개는 $a_g+0,1,2$ 중 균등, due=$a_g+5$. 모든 화물은 각 1단위, OD는 균등 독립 추출. 요청 수 96개, 최대 완료는 18틱. 시드 0~14. duration 2 또는 5틱, 두 조건은 동일 주변 분포를 가짐.

- iid: 요청별 독립 2/5틱.
- shock: 같은 공개틱의 모든 요청에 공통 2/5틱 충격. 외생 충격이고 정책별 난수는 별도.
- 시드별 외부 작지 및 OD가 두 조건에서 같고, 각 조건 안에서도 모든 정책에 동일한 실현값을 사용한다. 실제 D는 정책 선택 함수의 입력으로 사용하지 않는다.

| 정책 | 선택 |
|---|---|
| G | 가능한 최소 ID, 공개 순서대로 처리 |
| S | 가능한 차량 중 가장 낮은 충분 능력, 동점 ID |
| P | 3틱마다 균등 순열(시드 90000+s), 가장 높은 순위의 가용 차량; 가변 D라 PR 정리 비대상 |
| C | 가장 오래 전에 선택된 가용 차량, 동점 ID; OCR 원형 아님 |
| B | 같은 공개틱의 후보 중 상대 화물이 이미 예약된 작지 우선, 다음 특수 요청 우선, 동점 공개 순서; 차량 선택은 S와 동일 |

B는 BOM 유사 우선순위 후보이며 현재/과거의 예약 건수만 이용한다. 순위에 실제 D나 미래 짝 화물의 존재/OD/공개 시각을 쓰지 않는다. 매칭 수를 늘리는 것 자체가 정책 목적이라고 가정하지 않는다.

### 7.2 비용 장부: 원래와 다른 점을 공개한 제한된 합성 대안

이 합성 반증에서 다음과 같이 기존 장부의 형태만 일부 모사하였다. 실제 계수·생산 공정·재고·임금·연료 모델은 사용하지 않았다. 각 g의 두 배송이 모두 완료된 경우 $c_g=\max(t_A+D_A,t_B+D_B)$, 아니면 open. 정지 비용률 1 비용단위/작지틱, 지각 비용률 2 비용단위/(작지틱) 및 작지량 1, 차량비율 1 비용단위/점유틱. 생산은 두 화물 확보 즉시 종료한다는 단순화. 다른 항은 이 합성 모델에서만 0으로 둔다. 실제 비교에서 없애자는 의미가 아니다.

$$
C_{\rm idle}=\sum_g\begin{cases}c_g-a_g&\text{둘 다 배송}\\H-a_g&\text{open}\end{cases},
\quad C_{\rm late}=\sum_{g:\mathrm{closed}}2\max(c_g-d_g,0),
$$

$$
C_{\rm truck}=\sum_{j:\mathrm{accepted}}D_j,\quad
C=C_{\rm idle}+C_{\rm late}+C_{\rm truck},\quad
OTIF=\frac{\#\{g:\mathrm{closed},\,c_g\le d_g\}}{48}.
$$

H,a,d,c,D는 틱, C는 추상 비용단위. 모든 48작지 due가 H 이내. 기존 프로젝트와 같이 open은 지각 비용 0이며 정지 비용은 계속 부과한다. 이는 실제 법적·경제적 비용 계산이 아니다. 원 프로젝트 장부 참고 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 7.3 정확한 동일 feasible 오프라인

시간-공간-능력 노드 (k,t,z), k∈{0,1}, t=0…18, z∈{0,1,2}. 대기 간선, 요청 j의 $(k,t_j,o_j)\to(k,t_j+D_j,b_j)$ 간선(k≥required), 마지막 sink. 각 유형의 초기 위치별 공급을 보존한다.

$$
\sum_{a\in out(v)} f_a-\sum_{a\in in(v)}f_a=b_v,\quad f_a\in\mathbb Z_{\ge0},\qquad
x_j=\sum_{k\ge k_j} f_{k,a_j}\le1.
$$

f는 차량 대수, b_v는 초기 차량 수 또는 sink 수요 −29. 각 요청 간선 용량1, 대기 용량29. 그룹 완성 $z_g\in\{0,1\}$에 대해

$$
z_g\le x_{g,A},\quad z_g\le x_{g,B},\quad z_g\ge x_{g,A}+x_{g,B}-1.
$$

$L_g=\max(t_A+D_A,t_B+D_B)$는 고정 실현 완료시각. 기준 모두 open 비용 $C_0=\sum_g(H-a_g)$이고,

$$
C=C_0+\sum_j D_jx_j+\sum_g[-(H-L_g)+2\max(L_g-d_g,0)]z_g.
$$

두 목적 각각 정확 최적화한다. $O_C=\min C$, $O_N=\max\sum_jx_j$. 추가 $O_{N\to C}=\min\{C:\sum_jx_j=O_N\}$로 건수 최대화 내에서도 비용이 가장 좋은 해를 찾는다. 따라서 건수 목적의 손해가 단순 solver 동점 처리 때문인지 배제할 수 있다. 모든 oracle은 동일 정수 간선과 제약 사용. 시간 DAG 정수 흐름은 이 합성 모형의 개별 차량 경로로 분해 가능. 실제 차종 결합, 가변 도크 대기, 생산자원 제약에는 추가 상태 필요.

SciPy milp(https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html )로 30 시드-조건의 O_C, O_N 및 O_{N→C}를 계산했다. 각각 status=0 및 mip_gap<1e−8 확인, O_C 목적과 추출 해의 장부 값 일치, 모든 온라인 비용≥O_C 및 수락 수≤O_N 확인. 실행 환경의 솔버 버전 고정 스냅샷: not found. 개별 차량 경로 역분해를 실제 TAKT 엔진으로 검사한 것은 아니다.

### 7.4 실제 결과 — iid 조건(15짝)

평균 비용·수락·완료·정시 작지 수, 15개 시드의 산술평균. 정시는 /48을 곱해 %로 표기. 비용 단위는 추상 단위, 수락/완료/정시 수는 건/시드. 출처: 본 절 자체 실행. 건수 최적 중 비용최소(O_N→C)를 보고한다.

| 정책 | C | 수락 | 완료 | OTIF % | 정지 | 지각 | 차량 |
|---|---:|---:|---:|---:|---:|---:|---:|
| O_C | 508.07 | 42.73 | 21.33 | 43.19 | 391.33 | 1.47 | 115.27 |
| O_N→C | 610.60 | 77.07 | 31.67 | 56.53 | 350.07 | 13.60 | 246.93 |
| G | 711.27 | 62.67 | 16.13 | 24.31 | 478.20 | 13.73 | 219.33 |
| S | 666.73 | 70.53 | 25.67 | 37.36 | 393.80 | 24.27 | 248.67 |
| P | 680.53 | 69.13 | 23.13 | 34.03 | 416.33 | 20.93 | 243.27 |
| C | 693.80 | 68.33 | 21.93 | 32.08 | 433.80 | 20.13 | 239.87 |
| B | 663.67 | 70.47 | 25.87 | 36.94 | 389.93 | 25.60 | 248.13 |

### 7.5 실제 결과 — shock 조건(15짝)

| 정책 | C | 수락 | 완료 | OTIF % | 정지 | 지각 | 차량 |
|---|---:|---:|---:|---:|---:|---:|---:|
| O_C | 490.40 | 44.80 | 22.33 | 44.86 | 381.80 | 1.60 | 107.00 |
| O_N→C | 587.87 | 74.67 | 30.40 | 54.72 | 347.13 | 10.80 | 229.93 |
| G | 684.93 | 62.27 | 16.87 | 26.53 | 464.93 | 11.87 | 208.13 |
| S | 634.20 | 69.47 | 25.13 | 38.89 | 383.67 | 18.80 | 231.73 |
| P | 647.80 | 67.60 | 22.80 | 35.28 | 405.20 | 16.80 | 225.80 |
| C | 666.00 | 66.80 | 21.67 | 32.92 | 425.13 | 17.07 | 223.80 |
| B | 630.47 | 68.93 | 25.53 | 38.75 | 379.87 | 20.13 | 230.47 |

대수 증가, 실제 물류 판, 비용률 추정, 통계적 모집단 추정이 아닌 사전 지정 합성 15개 시드 결과이다. 서로 다른 shock 실현의 평균이 낮아졌다고 해서 공통혼잡이 이롭다는 인과 결론을 내리지 않는다. 독립과 shock 조건의 주변분포는 이론상 같지만 유한 표본의 총점유량 실현은 다르다.

### 7.6 비율을 올바르게 나누면 보이는 실패

아래는 각 시드 비용비 $C_A/O_C$ 평균과 각 시드 수락비 $N_A/O_N$ 평균(비율의 산술평균). 비용비는 낮을수록, 수락비는 높을수록 좋다. 둘을 혼용하지 않는다.

| 조건 | G | S | P | C | B |
|---|---:|---:|---:|---:|---:|
| iid 비용비 | 1.4002 | 1.3123 | 1.3391 | 1.3657 | 1.3064 |
| iid 수락비 | .8139 | .9152 | .8972 | .8874 | .9142 |
| shock 비용비 | 1.3977 | 1.2932 | 1.3208 | 1.3568 | 1.2856 |
| shock 수락비 | .8339 | .9307 | .9057 | .8953 | .9236 |

| 조건 | P−G 비용 | P vs G 승/무/패 | P−S 비용 | P vs S 승/무/패 | C−S 비용 | C vs S 승/무/패 | B−S 비용 | B vs S 승/무/패 |
|---|---:|---|---:|---|---:|---|---:|---|
| iid | −30.73 | 14/0/1 | +13.80 | 4/0/11 | +27.07 | 0/1/14 | −3.07 | 9/4/2 |
| shock | −37.13 | 15/0/0 | +13.60 | 0/1/14 | +31.80 | 1/0/14 | −3.73 | 11/1/3 |

승은 비용이 더 낮은 시드, 무는 정확히 같음, 패는 높음. C와 B 모두 약한 G와의 비교가 아니라 S를 기준으로 판정한다. P와 C의 강한 기준 대비 우위는 반증되었다. B는 비용 평균이 소폭 낮지만 iid/shock의 OTIF는 S보다 각각 약 0.42%p/0.14%p 낮고, 비용이 나쁜 시드도 있다. 기준판의 비용·OTIF 비열등성 계약을 자동 충족한다고 판단하지 않는다. 15짝과 정책 난수 1개/시드이므로 통계적 우월성·일반화 보장을 주장하지 않는다.

**가장 강한 반증:** 건수 최적 중 가장 비용이 낮은 O_N→C조차 O_C보다 iid +102.53, shock +97.47 비용단위/시드 높았으며 각각 15/15시드에서 비용이 높다. O_N→C는 OTIF가 더 높다. 이는 가산 보상 최대화와 비용·정시율의 갈등이 동일 feasible 집합에서 발생함을 보여 준다. O_C 자체가 현행 종료 미완료 지각비용 누락을 포함한 합성 장부를 최소화하여 열린 작지를 많이 남길 수 있는 만큼, 비용 최소화 해를 운영상 최선이라고 승인하지 않는다. 실제 기존 프로젝트의 blocked/OTIF 계약을 그대로 적용하는 추가 제약이 필요하다.

### 7.7 원시 비용 자료

각 행 순서 O_C, O_N→C, G, S, P, C, B. 아래 30행은 본 연구 직접 계산 결과이며 비용 단위는 합성 비용단위.

| seed | iid | shock |
|---:|---|---|
| 0 | 504,616,672,647,665,663,638 | 496,553,660,630,646,642,613 |
| 1 | 512,643,733,678,727,708,685 | 527,630,732,675,693,721,681 |
| 2 | 513,596,730,667,684,712,667 | 502,574,682,660,661,687,647 |
| 3 | 505,585,733,678,696,688,671 | 405,455,597,531,531,537,519 |
| 4 | 541,663,739,706,697,706,702 | 484,571,666,638,644,653,631 |
| 5 | 530,616,749,678,698,724,672 | 547,642,739,662,667,731,654 |
| 6 | 513,638,712,675,678,713,666 | 460,564,658,612,617,638,607 |
| 7 | 531,644,719,701,725,725,701 | 464,508,670,568,600,646,572 |
| 8 | 489,575,707,632,660,680,631 | 446,494,612,540,566,575,552 |
| 9 | 485,594,686,628,654,681,630 | 529,692,755,701,710,746,701 |
| 10 | 485,585,668,614,620,623,611 | 512,669,743,679,691,720,677 |
| 11 | 528,611,726,673,716,708,658 | 531,677,741,690,722,741,684 |
| 12 | 513,637,733,719,711,724,719 | 455,549,618,595,599,600,590 |
| 13 | 468,552,643,621,597,633,621 | 496,643,681,675,680,662,674 |
| 14 | 504,604,719,684,680,719,683 | 502,597,720,657,690,691,655 |

### 7.8 재현 사양 및 Python 생성기

다음은 사용한 생성 및 replay의 핵심 코드이다. 완전한 정수 문제는 7.3 수식으로 구성한다. 개별 주행 이력 원본의 파일 업로드는 하지 않는다(사용자가 Markdown 한 파일만 요청). 사용한 난수 호출 순서까지 명시한다. 두 조건 모두 shock 배열을 먼저 생성하여 다른 추출 순서를 유지한다. 코드의 상태는 엔진용 종료시각/목적지를 내부 저장하며 선택은 현재 가용인지 여부와 관측 위치만 사용한다. 테스트 모형에서 의도적으로 미래 D를 정책 선택에 전달하지 않았지만 실제 운영 구현에서는 데이터 접근을 더 엄격히 분리해야 한다.

~~~python
import random
H=18
N=29
TYPES=[1]*10+[0]*19
INIT=[i%3 for i in range(N)]

def gen(seed,mode):
    rng=random.Random(seed)
    dr=random.Random(100000+seed)
    shock=[dr.choice([0,3]) for _ in range(H)]
    jobs=[]; orders=[]
    for g in range(48):
        t=rng.randrange(0,12); t2=t+rng.randrange(0,3)
        orders.append((t,t+5))
        for a,k in [(t,0),(t2,1)]:
            o=rng.randrange(3); b=rng.randrange(3)
            d0=dr.choice([0,3])
            d=2+(d0 if mode=='iid' else shock[a])
            jobs.append((a,o,b,k,d,g))
    jobs.sort(key=lambda q:q[0]) # stable
    return jobs,orders

def metrics(jobs,orders,accepted):
    close=[[] for _ in orders]
    for j in accepted:
        t,o,b,k,d,g=jobs[j];close[g].append(t+d)
    idle=late=ot=closed=0
    for g,(a,due) in enumerate(orders):
        c=max(close[g]) if len(close[g])==2 else H
        idle+=H-a if len(close[g])<2 else c-a
        if len(close[g])==2:
            late+=2*max(c-due,0);ot+=c<=due;closed+=1
    truck=sum(jobs[j][4] for j in accepted)
    return (idle+late+truck,len(accepted),closed,ot,idle,late,truck)

def replay(jobs,orders,policy,seed):
    rng=random.Random(90000+seed)
    s=[(0,z) for z in INIT]
    ranks={};last=[-1]*N;used=set();book=[0]*len(orders)
    for t in range(H):
        batch=[j for j,q in enumerate(jobs) if q[0]==t]
        if policy=='P':
            e=t//3
            if e not in ranks:ranks[e]=rng.sample(range(N),N)
        while batch:
            if policy=='B':
                j=min(batch,key=lambda j:(-book[jobs[j][5]],-jobs[j][3],j))
            else:j=batch[0]
            batch.remove(j)
            _,o,b,k,d,g=jobs[j]
            can=[i for i,(a,z) in enumerate(s)
                 if a<=t and z==o and TYPES[i]>=k]
            if not can:continue
            if policy=='G':i=min(can)
            elif policy in ('S','B'):i=min(can,key=lambda i:(TYPES[i],i))
            elif policy=='P':i=min(can,key=lambda i:ranks[t//3][i])
            elif policy=='C':i=min(can,key=lambda i:(last[i],i))
            used.add(j);book[g]+=1;last[i]=j
            s[i]=(t+d,b) # engine transition, not policy selection
    return metrics(jobs,orders,used)
~~~

정수 solver 재구성(사용한 프로그램과 같은 제약 행): 각 노드의 out−in 공급 등식; sink에 −29 공급; 각 요청의 호환 유형별 간선 합≤1; 그룹별 위 3개 AND 부등식. 대기·sink 간선은 [0,29] 정수, 요청 간선 및 그룹변수는 [0,1] 정수. 비용 목적에서 상수 C0 제외, 요청 간선 목적 계수 D_j, 그룹 계수 −(H−L_g)+2max(L_g−due_g,0); count 목적에서 요청 계수 −1, 그룹 계수0(최소화 solver). count 최고값을 얻은 뒤 요청 간선합≥count optimum 제약을 더하고 비용 목적 재최적화. SciPy Bounds, LinearConstraint 및 milp(integrality=ones, options={'time_limit':15,'mip_rel_gap':0}) 사용.

다음 반복으로 본문의 원시비용 및 비율 표를 재현한다.

~~~text
for mode in ['iid','shock']:
  for seed in range(15):
    jobs,orders=gen(seed,mode)
    O_C=solve_integer_flow(objective=cost)
    O_N=solve_integer_flow(objective=-count)
    O_N_to_C=solve_integer_flow(objective=cost,
                               count_lower_bound=O_N.accepted_count)
    rows=[O_C,O_N_to_C]+[replay(jobs,orders,p,seed) for p in 'GSPCB']
    assert optimal_status_and_gap_for_all_solves
    assert all(row.cost>=O_C.cost and row.accepted<=O_N.accepted for row in rows)
    # paired cost diff, per-seed ratios, OTIF = timely/48
~~~

전체 실행 소스의 별도 외부 저장소나 raw trajectory 파일: not found. 동일 생성 코드 및 수식으로 독립 재구현 가능하며 위 시드별 원시비용 표를 교차 검증 기준으로 제공한다. 정확한 MATLAB/Gurobi 등 이종 solver 교차검증은 수행하지 않았다. 비용 표 반올림은 표시용, 원시비용은 정수.

## 8. 기존 비용 장부의 역설과 과장된 경쟁비율을 차단

원 장부에서 정지비용, 종료된 작지의 지각비용, 트럭 비용 및 재고 비용을 모두 보존한다. 프로젝트 설명의 내부 잠정 식:

$$
C_{\rm idle}=\sum_{p,t}c_p^{idle}\mathbf1\{\text{원 엔진의 정지 조건 충족}\},
$$
$$
C_{\rm late}=\sum_{j:\mathrm{close}_j\le H}q_jc_j^{late}\max(\mathrm{close}_j-\mathrm{due}_j,0),
$$
$$
OTIF=\frac{\#\{j:\mathrm{due}_j\in[0,H],\ \mathrm{close}_j\le\mathrm{due}_j\}}{\#\{j:\mathrm{due}_j\in[0,H]\}}.
$$

q는 주문 수량, $c_p^{idle}$ 비용/틱, $c_j^{late}$ 비용/(개·틱), close·due·H는 틱, OTIF 무차원. 분모 0은 NA. 실제 정지 조건을 임의로 줄이지 않으며 지각은 기존처럼 close시만 청구한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 8.1 보완성 때문에 보상 가산성이 깨지는 더 강한 반례

가상의 한 작지에 A,B 각각 1개 필요. 둘을 확보해야 정지/지각 절감 L이 생긴다. 단일 배송당 차량비용 c>0. 절감함수 $v(S)=L\mathbf1(\{A,B\}\subseteq S)-c|S|$라면

$$
v(\{A\})=v(\{B\})=-c,\quad v(\{A,B\})=L-2c.
$$

L>2c이면 둘을 운송하는 것이 최적이나 각 배송의 독립 marginal만 판단하는 정책은 둘 다 거절할 수 있다. $v(\{B\})-v(\varnothing)=-c$인데 $v(\{A,B\})-v(\{A\})=L-c$, 증가하는 한계효용이다. 선형 가산 또는 부분모듈의 한계 감소 조건을 만족하지 않는다. 또 $R=C_{\rm ref}-C$로 만든 보상은 음수가 될 수 있고 같은 기준비용 선택에 따라 경쟁비가 변한다. 문헌 r_i로 고정할 수 없다는 증거. 이 예의 L,c는 가상 파라미터; BOM 필요성의 내부 근거는 위 프로젝트 브리프, 가산 정리의 가정은 https://doi.org/10.1287/moor.2022.0242 .

### 8.2 종료 미완료 문제의 역설은 그대로 드러내되 장부를 몰래 바꾸지 않는다

가상 비용 계산 예: 이미 3틱 늦은 작지 q=10, 지각률 2 비용/(개·틱). H에서 종료시 60이 청구되고, 똑같이 늦었으나 open 상태면 기존 지각비용 0. 그 차이만 보고 open이 낫다고 판단하면 위험하다. 내부 브리프의 의심 결함으로, 실제 코드 정확 검증은 not found.

별도 shadow 지각 장부를 제안한다.

$$
C_{\rm late,accrued}=C_{\rm late}+
\sum_{j:\mathrm{open\ at}\ H}q_jc_j^{late}\max(H-\mathrm{due}_j,0).
$$

이는 지금까지 누적된 미완료 지각의 대체 계측이고 미래의 실제 종료 지각 전액이 아니다. **기본 팔의 비용을 수정하지 말고 같은 로그의 별도 민감도 팔에서만** 산출한다. 7절 합성 비용 oracle이 열린 작지를 남기는 경우도 이와 같은 위험이다. 단순 비용최소 외에 기존 판정계약의 OTIF 및 blocked 제약을 포함한 별도의 feasible cost optimum도 구한다.

## 9. 신규 공개 도구·벤치마크와 무엇을 못 하는가

| 자원 | 공개 URL | 반증용 활용 및 제약 |
|---|---|---|
| Krebs·Ehmke validator (2023) | https://github.com/CorinnaKrebs/SolutionValidator ; https://doi.org/10.1007/s10479-023-05238-0 | C++/Java, 단계별 제약 검증. 기본 모형은 동질 차량, 단일 depot, split delivery 없음. TAKT drop-trailer/시간별 부품 생산 직접 지원 not found |
| 적재 데이터·검증 BKS | https://github.com/CorinnaKrebs/Instances ; https://github.com/CorinnaKrebs/BestKnownResults | 인스턴스와 제약·해를 분리. 실제 검증 실패 사례 및 축하중 회귀시험 |
| Tamke 등 (2026) 3L-CVRP | https://github.com/felicze/3l-cvrp ; https://doi.org/10.1016/j.ejor.2025.10.010 | 지지/fragility/LIFO 등 변형, 해와 로그. 시각화만으로 적재 검증 불가; 옵션 차이 주의. 독립 실행 not found |
| FleetPy 2026 | https://github.com/TUM-VT/FleetPy ; https://doi.org/10.1186/s12544-026-00823-3 | 이동 후 위치·재배치, 요청과 차량 상태 및 비교 설정을 공개. BOM·법정 운전시간·적재 모형으로 직접 대체 금지 |
| FleetPy 공개 데이터 | https://doi.org/10.5281/zenodo.15187906 ; https://doi.org/10.5281/zenodo.15189440 ; https://doi.org/10.5281/zenodo.15195726 | Manhattan/Chicago/Munich. Munich는 합성 OD 수요를 사용하므로 실제 택시 요청과 구별. 해당 논문 §3 |
| TLC와 ICPSR | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://doi.org/10.3886/ICPSR37254.v1 | 완료 기록 기반 검열, 데이터 품질 체크. 실제 외부 발주 전수 아님 |
| 정수 solver | https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html | 본 연구 동일 실현 DAG+AND 정확해, solver 종료상태/gap 요구 |
| seed 원형 | https://arxiv.org/pdf/2110.07084 ; https://arxiv.org/pdf/2002.02430 ; https://jpdickerson.com/pubs/dickerson21allocation.pdf | 알고리즘 및 증명/생성 사양 공개. 저자 원본 코드 독립 실행과 원시 실험 CSV not found |

위 공개 소스의 실제 프로젝트 호환성 및 상용 라이선스 검토/빌드 결과는 별도 과제다. GitHub master의 기존 조사에서 실제 게임 엔진과 봉인 시드 접근이 불가하다고 기록했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md ; 내부 자료의 위치 선언 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/sources.json . 이번 반증 보고서에서도 해당 엔진을 실행하거나 실제 29대 법규/적재 결과를 확보하지 못했다. not found.

## 10. 실제 TAKT에서 주장을 기각하기 위한 최소 시험 계약(미실행 제안)

29대 Leipzig의 기존 24,780틱 판과 외부 발주, 합법 제약, 차량·트레일러 자산, 기존 장부와 실제 운영 레버를 봉인한다. 다른 보드(Skoda, Mikawa, Asan, Spartanburg)는 전이 검증용 별도 홀드아웃으로 사용한다. 기존 내부 판정 계약은 비용/OTIF 상대 조건, 신규 법규 위반과 blocked 주문 없음이다. 허용 마진 정확값·승인 시드 목록은 not found. 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 10.1 반증용 레버 분리

| 팔 | 유일한 변경 | 해석 금지 사항 |
|---|---|---|
| B0 | 현재 실제 정책 그대로 | 최신 가동판 확인 없이 예전 G를 기준으로 하지 않음 |
| S | 현재 점수 동점 또는 사전 지정 근소차 안에서 유연 차량 보존 | 새 투어 생성 또는 차량 증차와 혼합 금지 |
| P | 같은 후보에 주기 순위 | test 시드에서 최적 주기를 골라 보고 금지 |
| C | 같은 후보에 상관 휴리스틱 | 이 팔을 논문 OCR/OPD 원형이라고 주장 금지 |
| V | 현재 정보로 do/hold BOM 장부의 기대 차이를 평가 | 실제 테스트 seed 미래를 읽는 반사실 금지 |
| W | 기존 대기 허용 범위에서 batch 타이밍만 변경 | 순위 갱신 및 투어 목적 변경을 함께 넣지 않음 |
| H-shadow | 같은 행동 이력의 accrued 지각만 별도 계산 | 기본 장부 수정 금지 |

외부 demand, initial state, 법규, 기존 forced-return 규칙 등은 동일하게 유지. forced return 변경은 별도 명시된 정책 팔이다. 실제 시드가 같아도 정책별 사건 발생 수가 다르면 순차 RNG 소비가 달라질 수 있으므로 외부 이벤트 키(판, seed, event_type, event ID) 기반으로 외생 입력을 고정하되 도크 혼잡은 다시 계산한다. 이 비교 설계는 제안이며 일반 보고서 §9의 관련 사양을 참조한다.

### 10.2 미래정보 금지 및 최적화의 테스트

- prefix mutation: 동일한 공개 prefix를 갖는 두 시나리오에서 미래 수요/잠재 D/외생 충격만 바꾸어 t까지 정책 결정이 같은지 확인. 정책 난수도 같은 prefix 키 사용. 다른 값이 나오면 데이터 누출.
- 예측 분리: duration/demand predictor 학습 기간, 모델 hash 및 모델 선택 규칙을 테스트 전에 동결. 실제 D/도착시각을 policy 후보 score에 전달하지 않는다.
- PATH만 미래 외생 실현에 접근하되 기존 엔진의 legal과 생산 상태를 모두 재생한다. 내부 혼잡은 정책에 따른 결과이므로 다른 정책의 실제 D를 무조건 복제하지 않는다.
- 소형 사건 상태 완전열거에서 적재 상태, 위치, 트랙터/트레일러 결합, 도크, 휴식, 수집/배송, BOM 및 작지 상태를 포함. DP 상태 동일화가 누락되지 않았는지 서로 다른 경로에서 같은 상태 hash가 실제 동일 미래를 갖는지 확인.
- 29대 전체 PATH 정수 최적 인증이 불가능하면 feasible incumbent와 valid lower bound를 각각 표시. 비용 최소화에서 incumbent는 상계이며 lower bound는 실행 가능 일정이 아니다. gap을 보고하고 exact OPT라는 표기는 금지.
- solver가 반환한 모든 후보는 독립 legal 검증기로 재생하고 위반 위치/정차/원인 코드를 기록. 원 최적화기에서 feasible라는 문자열을 신뢰하지 않는다.

관련 근거: Goyal 등 Appendix H https://arxiv.org/pdf/2002.02430 ; 실물 적재해 검증 실패 https://doi.org/10.1007/s10479-023-05238-0 ; 원 프로젝트 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 10.3 정차/부품/정보 누출용 회귀 사례

| 사례 ID | 소형 반례 | 판정 |
|---|---|---|
| K01 | 4절 오버행 화물부터 하역 | 첫 출발 통과, 중간 축하중 실패 반드시 검출 |
| K02 | 지지 부족으로 불가능 판정한 경로에 지지 화물 추가 | 동일 제약에서 재검증, 단조 가지치기 금지 |
| K03 | 2트랙터·1트레일러 동시 배정 | 하나만 가능한지, drop 후 release 따로 기록 |
| K04 | 아직 pickup하지 않은 요청 배송 | 즉시 불가능 |
| K05 | 같은 틱의 운행 종료 및 신규 배정 | 기존 엔진 사건 우선순서 재현, 실제 release 전 금지 |
| K06 | 1개 자원, 장기 D와 단기 D를 숨긴 2.2/6절 | PATH와 SEQ 분리, 미래 읽지 않음 |
| K07 | 1개의 특수차량과 범용 요청 | S와 약한 G 비교, 특수 수요의 미래 실현값을 읽지 않음 |
| K08 | A+B만 필요한 생산, 고정 독립 배송 점수 | 부분만 배송한 경우 실제 비용에 따라 보상 계산 |
| K09 | 동일 시각 공통 도크 충격 | 독립 모형의 반환 확률을 자동 적용하지 않음 |
| K10 | H에서 작지 open vs closed | 원 지각 장부/보조 accrued 장부와 OTIF 나란히 |
| K11 | 공개 prefix 동일, 미래 사건만 변경 | 온라인 동일 행동; oracle만 다를 수 있음 |
| K12 | 기존 비교군과 새 순위 동등 후보가 0 또는 1 | 무작위화가 선택을 개선할 수 없음을 확인하는 null control |

### 10.4 실제 판 평가 및 채택 기준

$C_{s,A}$는 시드 s와 정책 A의 기존 총비용, $o_{s,A}$는 정시율(0~1), $N_{s,A}$는 외부 작지 수. paired 변화는

$$
d_s^C=(C_{s,A}-C_{s,B0})/C_{s,B0},\quad
d_s^O=100(o_{s,A}-o_{s,B0})\ \text{percentage points}.
$$

$C_{s,B0}=0$이면 상대비용 NA 및 절대차 별도. 물리/법규 위반, 새 blocked 주문, 작지별 종료/미완료, 도크, 재고, 빈 주행, 트랙터/트레일러 점유 틱과 비용 성분 원시 로그를 각각 저장한다. 반증 기준은 미리 봉인된 마진 위반, 정보 누출, legal 위반, 외부 demand/장부 변경, 강한 기준 S/B0 대비 robust 이점 부재 등이다. 실제 마진을 임의로 정하지 않는다. 15짝은 기존 내부 실험을 참고한 최소 탐색 제안이지 충분한 검정력의 증명이 아니다. 정책 난수 반복도 별도로 두고 시드별 평균과 변동을 보고한다.

B가 이번 합성에서 평균비용 소폭 감소하였지만 정시율 약간 저하 및 일부 시드 비용 증가를 보였으므로 실제 채택 보장은 없다. P/C는 강한 기준 대비 추가 가치를 보이지 못했다. 이런 음성 결과를 숨기지 않고 라이브러리에 남긴다. 테스트 시드에서 주기를 고르거나 비교 기준을 낮추면 새 버전의 탐색 결과로 다시 기록해야 한다.

## 11. 독립 반복/부정 증거 현황 및 한계

| 요청한 증거 | 결과 |
|---|---|
| 논문 정리의 오류 또는 반례로 인해 공식 철회·정정된 증거 | not found. 확인한 것은 가정 밖 일반화의 불가능성이지 원 정리 오류 아님 |
| PR/OCR 원형의 독립 코드 재현 실패 논문 | not found |
| 적재경로 문헌 BKS의 실제 검증 불일치/feasible 실패 | 확인. Krebs·Ehmke 2023 §5 https://doi.org/10.1007/s10479-023-05238-0 |
| 대량재고 Balance의 반례 | 확인. Goyal 등 Theorem 1 https://arxiv.org/pdf/2002.02430 |
| 시간/도착 정보 oracle에 대한 불가능성 | 확인. 같은 논문 Appendix H.1/H.5 및 Gong 등 https://doi.org/10.1287/mnsc.2021.4134 |
| 29대, 실제 TAKT 법규·장부·시드의 end-to-end 실행 | not found; 이번 자체 29대는 합성 대안 |
| 택시 원본 운행 데이터 및 별도 공개 검증 도구 | 확인: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://github.com/TUM-VT/FleetPy ; https://github.com/CorinnaKrebs/SolutionValidator |
| 실제 차량 종류별 운행·적재·도크 및 미충족 수요 데이터 | not found |
| 이론 정리를 비용/OTIF/BOM 상호작용까지 보장하는 외부 연구 | not found |
| 합성 시험의 확률적 정책 전체 시드분포·이종 solver 재실행·통계적 일반화 | 소형 순열은 전수, 29대는 시드당 한 정책 난수 경로만. 별도 독립 재현 not found |

본 보고서의 선택: 29대 합성에서 실제 회사 계수 대신 비용률 (1,2,1)을 지정했고, 두 부품 완성·18틱·48작지·즉시 수락·빈 이동 금지를 적용하였다. 이는 논문 성능이나 실물 장부를 주장하기 위한 값이 아니라 목적 충돌을 검증하기 위한 명시적 대안이다. 실제 엔진이 이 모형과 다르다는 사실은 실험 결과를 기각하지 않고 **전이 근거의 범위를 제한한다**. 이번 합성 모델에는 독립 trailer ID와 여러 정차의 적재 형상이 없으므로, 4절의 물리 반례 및 별도 validator 계획으로 보완하였으며 실물 legal 검증은 완료되지 않았다.

## 12. 최종 판정 — 이 시각이 우리 사례에서 바꾸는 것

새 정책 채택이 아니라 반증 절차를 먼저 채택한다. 정리의 분모, 정보 공개, 적재 법칙, 실제 비용 목적을 모두 분리하면 문헌 수치가 공장 장부 성능의 보증서가 아니라 제한된 회귀시험의 기대치가 된다. **아래는 권고–근거 매핑(요청한 최종 표)** 이다.

| 권고 ID | 이 시각이 우리 사례에 바꾸는 것 | 근거 URL |
|---|---|---|
| X006-C01 | OPT-SEQ와 OPT-PATH를 분리, 미래 사용시간을 읽는 운영 규칙 기각 | https://arxiv.org/pdf/2002.02430 ; https://doi.org/10.1287/opre.2021.0695 ; 본문 2·6절 직접 유도/실행 |
| X006-C02 | D의 요청별·공통충격 의존성을 계측하고 iid 정리 일반화 금지 | https://doi.org/10.1287/mnsc.2021.4134 ; https://arxiv.org/pdf/2002.02430 ; 본문 2.3·7절 |
| X006-C03 | PR 주기 사전 고정, 과빈도·불확실 점유에 대한 보장 배제, OCR와 회전 구분 | https://doi.org/10.1287/moor.2022.0242 ; https://arxiv.org/pdf/2110.07084 |
| X006-C04 | 29 총대수를 대량 동질재고로 간주하지 않고 Balance/강한 greedy를 비교 | https://doi.org/10.1287/opre.2021.0695 ; https://doi.org/10.1287/mnsc.2023.02588 ; 본문 3·7절 |
| X006-C05 | 트랙터/트레일러/화물의 영속 ID, 정차 후 축하중·지지·하역 검증 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.cie.2022.108844 ; https://eur-lex.europa.eu/eli/reg/2006/561/oj |
| X006-C06 | 불가능 경로 superset 일괄 제거 금지, 공개 해의 독립 feasibility validator 채택 후보 | https://doi.org/10.1016/j.ejor.2025.10.010 ; https://doi.org/10.1007/s10479-023-05238-0 ; https://github.com/CorinnaKrebs/SolutionValidator |
| X006-C07 | taxi 서비스율/대기/수요 검열은 별도 목적과 데이터 한계로 취급 | https://doi.org/10.1186/s12544-026-00823-3 ; https://doi.org/10.1016/j.trc.2026.105644 ; https://doi.org/10.1016/j.trb.2022.11.014 ; https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page |
| X006-C08 | 건수와 비용의 목적 역전 검증. BOM 보완성과 기존 종료장부 감사를 독립 팔로 둠 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 본문 7·8절 자체 실행 및 직접 유도 |
| X006-C09 | 소형 전수에서 정보차를 분리하고 29대 동일 feasible 정수 benchmark, 강한 S와 비교 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html ; https://arxiv.org/pdf/2002.02430 ; 본문 6·7절 |
| X006-C10 | 실제 29대 봉인판의 법규/장부/외부수요를 보존한 paired 평가 전 우월성 주장 보류 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 본문 10·11절 |
