---
id: Q106-webgpt-critic
question_id: Q106
domain: logistics
source: webgpt-critic
title: JIS 순서 변경에 대비한 라인사이드 버퍼
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 고정 버퍼 분과 교란 레버의 현실화
---
# Q106 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# JIS 순서 변경 대비 라인사이드 버퍼 산정 — 반대 증거, 실패 조건과 기각 실험

조사일: 2026-11-29. 관점: 회의적 검토(반증 우선).

## 0. 결론과 조사 범위

기존 Q106 일반 조사(webgpt.md, master, blob 3832126ad2b820992721a10e5769869011d8ecfd; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md )를 먼저 읽었다. 그 보고서에서 다룬 Inman의 임의접근 차체 버퍼 공식, EDI 표준, Mercedes-Benz 설정 예시, Renault 정적 시퀀싱 벤치마크를 다시 해설하는 대신, **그 방법이 잘못된 결론을 내리는 조건**을 검토한다. Deep Research는 사용하지 않았다.

**판정: 조건부 연구 후보. 실공장 적용을 위한 검증된 JIS 부품 버퍼 크기라고 부르기에는 근거가 부족하다.** 특히 다음 가설을 분리해야 한다.

- H1: 공급사 최종 변경 가능 시점 이후의 순서 변동 때문에 부품은 있지만 적시 접근할 수 없어 라인이 멈춘다.
- H2: 용량만 늘리면 H1의 문제가 해결된다.
- H3: 동일한 공간·인력·정보·차량 조건에서 다른 대안(최종 신호 개선, 접근 개선, 공급사 측 재시퀀싱)보다 용량 증설이 낫다.
- H4: 관찰된 시퀀스 안정성 개선이 실제 라인 정지 분수 및 총비용 개선으로 이어진다.

H1이 성립해도 H2~H4는 자동으로 성립하지 않는다. Müller, Lehmann & Kuhn(2021)은 안정성 지표마다 재시퀀싱 용량과 물류 작업량의 중요도 순위가 달라진다는 것을 명시적으로 비교했다. Ford의 ILVS 공급사 지침(2017)은 예측 순번과 장착용 실제 순번이 별개의 신호라는 운영상 반례를 제공한다. Urnauer, Bosch & Metternich(2019)는 공유 AS/RS의 한정된 공간을 각 공정에 독립적으로 배정할 수 없다는 문제를 제기했다. Kang, Kim & Lee(2018)는 GM Korea 후차축 공급에서 수량이 아니라 적재·식별 순서 오류를 검출하는 대안을 구현했다. 출처:
https://doi.org/10.1080/00207543.2020.1790685
https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf
https://www.informs-sim.org/wsc19papers/161.pdf
https://doi.org/10.3390/app8010109

증거 수준은 다음처럼 구분한다. **확립**: 수학적 항등식, 명시적 가정에서 유도되는 반례, 실제 문서에 확인된 프로토콜. **조건부 실증**: 특정 사업장에 대한 논문·사례 연구이며 다른 공장까지 일반화되지 않음. **모형 결과**: 시뮬레이션·통제된 수치 실험의 결과이며 현장 개입의 인과 효과가 아님. **제안**: TAKT에 맞춰 이 보고서가 만든 정의·판정·실험. **not found**: 이번 검색에서 필요한 직접 자료를 발견하지 못했거나 접근하지 못함; 그 자료가 존재하지 않는다는 뜻은 아니다.

독립 연구팀이 동일 실공장 JIS 라인사이드 부품 버퍼를 증설하여 원래 연구의 효과를 재현하지 못했다는 정식 replication failure, 다사업장 무작위 대조 실험, 실제 OOS 부품 수 및 disruption당 손실 분수의 공개 전후 비교 데이터: **not found**. 따라서 이 보고서는 이를 존재하는 것처럼 서술하지 않고, 문헌에 실제 나타난 작은 효과·한계·충돌과 직접 구성한 수학적 반례를 구별한다.

프로젝트의 전제는 사용자 질문 및 2026-11-28 프로젝트 브리프의 잠정 정보이다. Leipzig 판 24,780틱, 30초/틱, 작업지시별 마감, 재고는 현재 (plant,item) 수량, 부족 시 batch 미착수, 종료된 작지만 지각 비용 부과. 여기서 24,780×0.5=12,390분=206.5시간=8.60417일이다. 이 값들은 공개 OEM의 검증값이 아니다. 원 자료 참조: 위 기존 보고서 및 프로젝트 내부 브리프(00-PROJECT-BRIEF.md, 제공본). 코드나 실공장 측정값을 새로 검사한 것은 아니다.

## 1. (a) 무엇을 관찰해야 하는가 — 결정량과 정보 시점부터 틀릴 수 있다

### 1.1 동결된 사양과 동결된 순서는 다르다: Ford의 직접 운영 증거

Ford Motor Company, *Production Material Deliveries in Actual Sequence — ILVS Supplier Brochure*, version 4.5, 2017-10-01, pp.4–6, 9–10, 13–17. 공급사 문서:
https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf

문서에서 주간 계획 release, 일일 수량 call-in, 예측 ILVS, 실제 PVS 호출을 분리한다. 예측 정보는 생산일 5일 정도를 포괄하고, 해당 lock-in은 주문 사양 변경의 제한이다. 실제 공급 순번은 차량이 사전에 정한 읽기 지점에 들어갈 때 보내는 VIN 기반 PVS 호출에서 결정된다. 파일 오류, 과거 파일로의 복귀, 누락 신호의 대체 연락 및 VIN 취소/재발급 처리도 규정한다.

여기서 다음 주장은 기각된다. “5일 동결이므로 공급사가 5일 뒤 실제 장착 순서를 그대로 알고 있다.” 문서가 말하는 두 정보 시점이 다르기 때문이다. 이 절차는 Ford 산업단지 공급사 대상이며 다른 OEM의 규칙을 증명하지 않는다.

**제안:** 주문 사양 변경 경계 \(t^{spec}_{ik}\), 공급사 마지막 무손실 수정 시점 \(t^{commit}_{ik}\), 마지막 실제 신호 수신 시각 \(t^{recv}_{ik}\), 실제 장착 예정 요구 시각 \(t^{need}_{ik}\)를 별도로 남긴다. \(i\)는 차량 또는 작지의 불변 내부 ID, \(k\)는 부품군이다. 모두 같은 clock(틱, UTC와 대응 가능)에서 기록한다.

\[
 F^{spec}_{ik}=t^{need}_{ik}-t^{spec}_{ik},\quad
 F^{phys}_{ik}=t^{need}_{ik}-t^{commit}_{ik},\quad
 L^{msg}_{ik}=t^{recv}_{ik}-t^{sent}_{ik}.
\]

단위: 틱 또는 분(틱×0.5). \(F^{phys}\)는 공급사 생산·적재·출고·운송·하역·재배열 중 실제로 되돌릴 수 없는 최초의 경계를 반영한다. 신호 수신이 가능하더라도 물리적인 취소나 재배열이 불가능할 수 있다. 반대로 사양 동결 이후에도 정확한 VIN 호출에 맞춰 부품을 재구성할 수 있다. 모든 경우를 동일한 고정 freeze 값으로 처리하지 않는다.

관찰단위는 차량 한 대가 아니라 **(라인, 장착 지점, 차량/작지, 부품군, 필요 수량, 버전, 공급사 수신 이력)**이다. VIN이 재발급되면 내부 주문의 연결 키와 취소 상태를 기록한다. VIN만으로 단순 inner join을 하면 취소 주문이나 아직 미완료인 차량이 사라질 수 있다는 것은 본 보고서의 데이터 처리상 반례이며 Ford 문서의 취소 처리에서 착안했다(같은 URL, pp.13, 16).

### 1.2 과거 순서와 정책이 앞으로 만든 순서를 혼동하는 오류

정책 \(\pi\)가 결정 시각 \(t\)에 이용할 수 있는 정보는 \(\mathcal I_t\)로 제한한다.

\[
 \mathcal I_t=\{\text{수신시각}\le t\text{인 release, 확인된 차량/부품 상태, 현재 위치·용량, 당시 예측}\},
 \quad u_t=\pi(\mathcal I_t).
\]

기준 순번을 \(r_i(t)\), 같은 관찰 집합 내 실제 순번을 \(a_i\)라 하면 \(d_i=a_i-r_i(t)\) (차량 위치)이다. 다음은 제안된 부호 규약이며 기존 보고서와 동일한 방향이다. 부품이 특정 차량에 귀속되지 않고 호환 가능한 경우, \(d_i\)는 부품 단위 오차와 같지 않다. 취소·신규 삽입·미완료가 있는 경우 일대일 순열이 아니므로 취소, 새 요구, 미도착, 미완료를 별도 집계하고, 유효한 공통 모집단을 명시한 뒤 순번을 재정렬한다. 이때 제외 건수도 반드시 보고한다.

예정 차량의 순서를 바꿔 라인을 계속 가동하는 정책이라면, 그 정책이 만드는 실제 차량열을 그대로 목표로 삼아 사후 비교하는 것은 목표가 움직이는 평가가 된다. 따라서 고정 수요 재생(replay; 접근성의 기계적 효과)과 폐루프 DES(실제 정책 효과)를 별도 실험으로 실행한다. 이 구분의 근거는 부품 차단으로 차량 순서·제품 구성 자체가 변한다는 Krueger & Koberstein(2026), *Journal of Business Economics*, §2.4 및 §4의 모델이다. https://doi.org/10.1007/s11573-026-01264-z

### 1.3 부품이 없는 것, 있는 데 못 꺼내는 것, 잘못 온 것을 분해해야 한다

본 보고서의 측정 정의:

| 상태 | 판정 조건 | 단순 버퍼 증설 가설 |
|---|---|---|
| 진짜 수량 부족 | 호환·품질·귀속 조건을 만족하는 물리 재고가 필요 수량보다 작음 | 해당 variant의 추가 공급 또는 안전재고가 필요; 빈 공간만 늘리면 효과 없음 |
| 접근 불가 | 전체 물리 재고는 충분하지만 기한 내 꺼낼 수 있는 수량이 부족 | rack·취출·재배열·공간을 바꾸면 개선 가능; 용량 단독 효과 미정 |
| 신호/식별 오류 | 올바른 부품의 요구나 위치를 당시에 식별할 수 없음 | 신호 복구·오류검출과 비교해야 함 |
| 실제 오장착 | 금지된 variant 또는 VIN 귀속의 부품을 실제 장착 | 생산 품질 위반; 단순 출고 오류와 분리 |
| 비-JIS 정지 | 수요 없음, 계획 정지, 고장, 다른 필수 부품 부족 | JIS 손실로 배정하지 않거나 공동원인으로 별도 보고 |

Kang, Kim & Lee(2018), *Applied Sciences* 8(1), 109, §3은 실물 식별·순서 오류가 별도 문제임을 보여 준다. https://doi.org/10.3390/app8010109 . 표의 판정은 이 논문에서 그대로 가져온 것이 아니라 TAKT용 제안이다.

현재 (plant,item) 단일 숫자만으로는 두 번째~네 번째 상태를 식별할 수 없다. 예를 들어 A,B 두 부품이 각각 한 개 있다는 장부 상태는 같지만 [A,B]와 [B,A]인 FIFO 랙의 다음 출고 가능 품목은 다르다. 이는 관찰 불가능성의 구성적 반례이다. 단순 수량 attribution으로 물리적 identity를 대체할 수 없다.

## 2. (b) 표준 산정·최적화 방법이 실패하는 조건

### 2.1 순서 안정성 지표 자체가 서로 충돌한다 — 실제 문헌의 부정적 결과

Mareike Müller, Marcel Lehmann, Heinrich Kuhn(2021, online 2020), *Measuring sequence stability in automotive production lines*, International Journal of Production Research 59(24), 7336–7356, https://doi.org/10.1080/00207543.2020.1790685 . 공개된 저자 학위논문(2021)에 포함된 원고 §4.2–4.3, Tables 3–4:
https://edoc.ku.de/id/eprint/29489/1/index/docId/677/file/Dissertation_MMueller.pdf

동일 관찰집합 \(N\)에서 다음 지표는 다른 질문에 답한다(논문의 alpha/gamma 개념을 여기서는 간단히 표기).

\[
 SA_0=N^{-1}\sum_i{\bf1}(d_i=0),\quad
 SA_{\le z}=N^{-1}\sum_i{\bf1}(d_i\le z),\quad
 G=N^{-1}\sum_i{\bf1}(\text{직전 차량이 기준 선행 차량}).
\]

\(N\): 관찰 차량 수, \(z\): 허용 지연 위치 수, \(d_i\): 위치 변위. \(G\)의 첫 차량 처리 규약은 구현에서 고정한다. 지표는 무차원, ×100으로 %. 연구의 통제된 20대 예제에서 서로 인접한 쌍을 교환한 순서와, 10대씩 앞뒤를 교환한 순서는 엄밀한 위치 일치율이 둘 다 0%이다. 하지만 재시퀀싱 공간과 개별 취급 노력은 다르다. 저자는 beta 지표도 체류시간이 긴 소수와 짧은 다수를 구별하지 못한다는 한계를 지적한다.

| 논문의 예제(모든 예제 n=20, 실공장 실험이 아님) | 변위 최솟값/최댓값(위치) | 정확한 위치 일치율 | 해석 |
|---|---:|---:|---|
| S1: 인접 쌍 교환 | −1/+1 | 0% | 최대 변위 작음; 개별 취급 반복 |
| S2: 앞 10대·뒤 10대 교환 | −10/+10 | 0% | 대규모 체류 공간; 블록 취급 가능 |

출처: 위 DOI 및 저자 학위논문의 Table 3과 \(R_B\) 평가표. 이 반례는 안정성 지표를 하나만 최적화하는 방법을 부정한다. 단, 연구가 TAKT의 라인 정지 시간을 측정한 것은 아니다.

동일하게, \(SA_{\le z}\)에서 \(z\)를 정책마다 다르게 선택하면 실제 오차가 같아도 지표가 변한다. 이 항등적인 문제를 피하려면 허용값은 평가 전 고정해야 한다.

### 2.2 차체의 임의접근 상한을 부품의 FIFO 용량으로 옮길 수 없다

기존 보고서의 Inman(2003), *International Journal of Production Research* 41(5), 847–863 (https://doi.org/10.1080/0020754031000069599) 및 Meissner(2010), *Logistics Research* 2, 45–53 (https://doi.org/10.1007/s12159-010-0026-5)의 순번 상한은 그 모델의 순열·접근 규칙 안에서 의미가 있다. 여기서는 그 공식을 재유도하지 않고 두 전제의 실패를 보인다.

**구성한 반례 A:** 공급된 열 (A,B), 요구열 (B,A), FIFO 랙. 최대 양의 순번 변위 1, 버퍼 두 칸 이상. 선두 A를 비우지 않고 B를 꺼낼 수 없다. 용량을 100칸까지 늘려도 순서를 바꾸는 수단이 없으면 실패한다. 임의접근 또는 안전한 외부 임시 위치가 있어야 한다.

**구성한 반례 B:** 차량 1과 2가 동일하며 상호 교환이 허용된 variant X를 사용한다. 차량 순서는 (2,1)로 바뀌고 공급열은 (1,2)이나 물리적으로 필요한 부품열은 (X,X)이다. 품질 및 추적 조건을 지키는 범위 내 OOS가 0일 수 있다. 차량별 귀속이 필수인 모듈이라면 같은 예제도 OOS가 된다. 같은 차량 변위로 서로 다른 부품 버퍼 결론이 나오는 이유다.

Taube & Minner(2018), *Omega* 78, 99–111, 공급사 출고 전 복구 연구는 FIFO mix-bank에서도 원래 고객 순서가 이미 알려져 있는 경우 공급사의 생산 순서를 적극 바꿀 수 있음을 보여 준다. 그 결과는 역으로 미래 OEM 순서가 다시 바뀌는 문제가 같은 모델로 해결되었다는 의미가 아니다. https://doi.org/10.1016/j.omega.2017.11.006 ; 저자 소속기관 초록 https://portal.fis.tum.de/en/publications/resequencing-mixed-model-assembly-lines-with-restoration-to-custo/ ; 문제 설정·자료 생성 설명 https://www.sciencedirect.com/science/article/pii/S0305048316309124

**제안:** 실제 접근 허용 관계를 \(E_{iut}(\mathcal I_t,R)\in\{0,1\}\)로 정의한다. \(E=1\)은 시각 \(t\)에 필요한 부품 단위 \(i\)와 저장된 단위 \(u\)가 호환되고, 유효한 release를 이용해 식별되며, 정책 \(R\)의 모든 규칙과 장착 기한을 만족하며 취출할 수 있다는 뜻이다. \(x_{iu}\in\{0,1\}\)를 할당 결정으로 두면

\[
 x_{iu}\le E_{iut},\quad \sum_u x_{iu}\le1,\quad \sum_i x_{iu}\le1.
\]

최대 매칭 \(\max\sum_{iu}x_{iu}\)는 주어진 순간의 상한일 수 있다. 그러나 하나의 지게차·작업자·랙 이동 경로를 공유하면 동시에 이 매칭을 실행할 수 없으므로 실제 feasible scheduling이 필요하다. 호환성만으로 낙관적 상한을 계산한 뒤 실제 DES와 차이를 기록한다. 필요 수량이 다수이면 수요를 단위 토큰으로 확장한다. \(E\)와 매칭식은 이 보고서가 제안하는 모델이다.

### 2.3 평균이나 분위수의 안전성 오용: 군집·최댓값·희귀 사건

기존 보고서의 변위 분포를 이용한 크기 후보 생성은 가능하나, 단일 차량별 상위 분위수가 기간당 무정지를 보장하지 않는다. 이를 반박하는 수학적 계산:

\(p=P(d_i>B-1)\)가 같은 독립 \(N\)개의 주문을 가정하면,
\[
 P(\exists i:d_i>B-1)=1-(1-p)^N.
\]
예시로 \(p=0.01,N=100\)이면 약 0.634이다. 수치 자체는 임의의 교육용 가정으로 계산한 것이며 산업 측정값이 아니다. 실제 변위들은 하나의 차량 보류로 뒤 차량들이 당겨지므로 독립이라고 가정할 근거가 없다. 따라서 이 수치를 실제 위험 추정에 사용하지 않는다. 일반적으로는 독립을 가정하지 않는 union bound
\[
 P(\cup_i A_i)\le\min(1,\sum_i P(A_i))
\]
만 성립한다(확률 공리에서 유도). 변위 자체가 실제 접근 불가 사건과 일치하지 않으므로 그마저도 라인 정지 확률의 직접 상한으로 바꿀 수 없다.

군집이 특히 중요한 이유는 다음의 합성 비교에서 명백하다. 동일한 일별 지연 건수 10개가 서로 떨어져 발생하면 한 칸을 순차로 이용할 수 있지만, 같은 시간에 10개가 체류하면 10칸이 필요할 수 있다. 또한 부품 종류가 다른 두 군집은 같은 공간 요구도 아니다. 평균 체류 부품 수는 피크 용량을 식별하지 않는다. Müller 등의 beta 지표 한계(https://doi.org/10.1080/00207543.2020.1790685)와 같은 방향이다.

제안: 개별 주문 bootstrap 대신, 교대조·disruption 군집·전체 판의 연속 시간 순서를 유지한 표본에서 동시에 필요한 공간과 손실 분수를 평가한다. 독립적 무정지 검증 run \(n\)개에서 실패가 0번이라면 이항모형의 단측 95% 상한은 \(p_U=1-0.05^{1/n}\)이다(직접 유도: \((1-p_U)^n=0.05\)). 예를 들어 독립 15판에서 0실패라도 상한은 약 18.1%/판이다. 사건별 확률이나 실제 사업장별 위험으로 읽으면 안 된다. 상관된 판 또는 동일 사건의 복제에는 이 공식 적용 불가.

### 2.4 공유 공간·variant·취출 자원의 병목: 더 큰 버퍼가 오히려 나쁜 경우

Urnauer, C., Bosch, E., Metternich, J. (2019), *Simulation-based Optimization of Sequencing Buffer Allocation in Automated Storage and Retrieval Systems for Automobile Production*, Proceedings of the Winter Simulation Conference, pp.1602ff., §3.4, §4, §5:
https://www.informs-sim.org/wsc19papers/161.pdf

이 논문은 공유 AS/RS 전체 용량을 여러 차체 재시퀀싱 지점이 경쟁하는 점을 고려하지 않은 독립 산정의 한계를 문제로 삼았다. 연구의 탐색에서 상대적인 용량 배분 효과가 작아질 수 있었으며, 실제 공유 공간의 동적 배분까지는 후속 과제로 남겼다. 수치는 §4 참조. 시퀀싱 대상은 차체이며 랙형 부품 버퍼의 실험이 아니다.

Müller(2021) 박사학위논문의 Müller & Kuhn(2020) *Shared buffer in stabilized automotive production systems* 작업논문은 독일 OEM 사례에서 도장 전 차체의 재시퀀싱 공간을 늘리는 추가 효과가 미미한 조건을 보고한다. 도장 중 순서 교란이 앞 공정의 보정 효과를 상쇄했기 때문이다. 같은 문헌은 추가 시퀀싱 용량의 한계효과 감소도 지적한다. 출판 상태는 학위논문에 수록된 working paper로 구분한다.
https://edoc.ku.de/id/eprint/29489/1/index/docId/677/file/Dissertation_MMueller.pdf
https://edoc.ku.de/view/person/M%3DFCller%3D3AMareike%3D3A%3D3A.html

TAKT에서는 공간을 단순한 \(\sum_v a_v q_v\le A\) 조건 하나로만 검사하는 것도 부족할 수 있다. 다음은 확장 제안.

\[
 \sum_{k,v}f_{kv} n_{kv}(t)+A_{\rm stage}(t)+A_{\rm quarantine}(t)\le A_{\rm usable},
\quad q_{kv}(t)\le m_{kv}n_{kv}(t).
\]

\(f_{kv}\): 해당 부품군·variant를 담은 랙/용기의 실제 바닥 면적 [m²/용기], \(n\): 용기 수, \(m\): 용기당 허용 부품 수, \(q\): 물리 수량 [개], \(A_{\rm stage}\): 반입·취출 작업장, \(A_{\rm quarantine}\): 격리·빈 용기 공간, \(A_{\rm usable}\): 통행 및 안전을 확보한 가용 면적 [m²]. 추가로 랙별 허용 하중·치수, 적층 및 동선 가능성을 검사해야 한다. 면적 합 조건은 필요조건일 뿐 배치가 존재한다는 충분조건이 아니다.

취출 자원 \(j\)마다 시간창 \(W\)에서
\[
 \sum_{h\in W}\tau_{jh}\le H_j(W)
\]
를 둔다. \(\tau\): 각 작업의 자원 점유 분수, \(H\): 그 기간 실제 가용 분수. 작업은 전후 순서 및 동시 실행 가능 조건을 함께 만족해야 한다.

예를 들어 공간 4 m²에 1 m² 용기 네 개는 들어갈 수 있지만 3 m² 용기 두 개는 들어갈 수 없다(설명용 산술; 현장 수치 아님). 작은 부품의 버퍼를 키우기 위해 큰 부품의 장착 가능한 예비품 또는 작업 통로를 잃는 경우, 해당 부품군의 OOS는 감소해도 라인 전체 손실은 증가할 수 있다. 공유 공간을 고정하고 가족별 용량을 최적화하는 대신, 실제 취출 작업과 대기까지 전역적으로 검사해야 한다.

### 2.5 물량 차단·수송 중단·재배열 불능을 순서 변경으로 오인하면 실패한다

Krueger, T. & Koberstein, A. (2026), *Plant-wide master production scheduling in the automotive industry under component blockings: an MILP-approach and a simulation study*, Journal of Business Economics, published 2026-03-30:
https://doi.org/10.1007/s11573-026-01264-z

이 연구는 부품 차단에 따라 덜 복잡한 차량을 먼저 생산할 때 차단된 variant가 공정재고에 누적되어, 후속 조립 순서를 구성하기 어려워지는 현상을 모형화한다. 실제 협력 OEM의 계획 절차를 참조하지만 가상 공장 DES이다. 여기서 도출되는 경계는, 부품이 공급망에 없어서 차단되는 사건의 순서를 단순 복구하려고 할수록 오히려 납기·생산계획이 악화될 수 있다는 점이다. 원래 시퀀스 보존과 생산 지속을 서로 다른 목적함수로 보아야 한다. 출처: 위 논문 §1, §2.4, §4, Appendix 2.

실제 장기 공급부족의 외부 스트레스 사례로 Daihatsu Motor Co., Ltd. 공식 공지(2025-07-03)는 공급사 부품 부족에 따른 Shiga(Ryuo) 2nd District의 2025-07-08~18, 총 9일/17교대 정지 계획을 발표했다. 이는 실제 정지 분수 실측이 아니라 공표된 조업 정지 일정이며 JIS 순서 변경 때문이라는 정보는 없다. https://www.daihatsu.com/news/2025/20250703-2.html

**조건부 불가능성:** 필요 variant의 가용 물리 수량이 0이고 다음 공급이 \(\ell\)분 후이며 다른 호환 재고·대체 장착·차량 우회가 모두 불가능하다면 빈 저장 용량만 추가하여 \(\ell\) 이전에 수요를 충족하는 것은 불가능하다. 이는 재고 보존에서 직접 나오는 논리이다. 재고를 사전에 늘리면 완충할 수 있으나 그 비용, 입고 가능성, 운송 용량, 부품 유효성까지 달라진 다른 정책이다. 이를 버퍼 공간만의 효과라고 세지 않는다.

### 2.6 정보 오류 검출은 버퍼 증설보다 직접적인 대안일 수 있다

Kang, Y.-S., Kim, H., Lee, Y.-H. (2018), *Implementation of an RFID-Based Sequencing-Error-Proofing System for Automotive Manufacturing Logistics*, Applied Sciences 8(1), 109, §§3–4, Tables 2–3:
https://doi.org/10.3390/app8010109
https://www.mdpi.com/2076-3417/8/1/109

GM Korea 후차축 공급 사례에서 부품에 식별 태그를 붙이고 공급사, 집하센터, OEM의 순서·물량을 추적했다. 순서 판정 자체도 단순 RFID 읽기 순서를 실제 부품 순서로 볼 수 없어서 읽기 시간·횟수에 따른 알고리즘이 필요했다. 실제 설치 연구지만 경제성 수치는 관리자 인터뷰 기반의 추정 시나리오다. 원시 전후 정지 로그는 확인되지 않았다. 따라서 식별 정확도 개선을 동일 비용의 버퍼 증설과 비교하지 않고 버퍼가 최우선이라고 단정하면 안 된다.

Cedillo-Campos, M.G., Morones Ruelas, D., Lizarraga-Lizarraga, G., Gonzalez-Feliu, J., Garza-Reyes, J.A. (2017), *Decision policy scenarios for just-in-sequence (JIS) deliveries*, Journal of Industrial Engineering and Management 10(4):
https://doi.org/10.3926/jiem.2090
https://www.jiem.org/index.php/jiem/article/view/2090

이 JIS 재고정책 연구의 유전 알고리즘은 정기 검토, 안정적인 수요 및 짧은 반응시간 등을 전제로 한다. 이 가정이 깨지는 동시 수정, 공급 중단, 긴 리드타임 꼬리 또는 비가용 작업자가 있는 경우 성능은 따로 검증해야 한다. 불안정한 TAKT 판에서도 동일한 안전재고 최적화 성과가 나온다고 볼 직접 근거는 not found.

## 3. (c) 수치 범위 — 부정적 결과 및 전이 금지 표

다음 표의 숫자는 서로 다른 공정 층, 목표, 자료 설계를 갖는다. 실공장 JIS 라인사이드의 권장 슬롯 수로 결합하지 않는다. 직접적인 부품 버퍼 증설 효과의 평균·분산·교란별 손실 분수 범위: not found.

| 연구(연도·venue) | 확인된 수치 및 분모/단위 | 반대 관점: 무엇을 뜻하지 않는가 | 원문 URL |
|---|---|---|---|
| Müller, Lehmann & Kuhn(2021), IJPR 59(24) | n=20 합성 차량열; 인접 교환과 10대 블록 교환의 위치 일치율 0%로 동일 | 단일 SA가 재시퀀싱 공간이나 물류비용의 대리변수가 아님. 실제 생산라인 정지 실험 아님 | https://doi.org/10.1080/00207543.2020.1790685 ; https://edoc.ku.de/id/eprint/29489/1/index/docId/677/file/Dissertation_MMueller.pdf |
| Urnauer et al.(2019), WSC | 4개 버퍼에 각 226 차체 위치를 배정한 예제에서 222/240/181/261 배정, SA 95.93%, 보고 개선 0.21%(SA 비율 차이 문맥, 약 0.21%p). 전체 22 시나리오 | 같은 총 904 위치에서의 배분 탐색으로 증설이 아님. 개별 평가 정밀도 설정(95% 신뢰, ±0.5% 문맥)을 차이의 유의성으로 해석 불가. 독립 현장 반복 아님 | https://www.informs-sim.org/wsc19papers/161.pdf |
| Müller & Kuhn(2020), 학위논문 내 working paper(2021) | 해당 사례의 권장 안정성 98%는 도장된 차체를 일 생산량의 약 2/3 저장한 조건; 공유형의 용량 절감 최대 11% | 차체 WIP, 현장 모사에 관한 값. 도장 전 증설의 낮은 추가효과도 보고. 부품 rack 수나 m²에 직접 전이 불가 | https://edoc.ku.de/id/eprint/29489/1/index/docId/677/file/Dissertation_MMueller.pdf |
| Ford(2017), ILVS 공급사 안내 v4.5 | 예측 자료 통상 생산일 5일, 일일 수량 호출 최대 10일, 별도 실제 VIN 호출 | 5일 실제 순번 고정 또는 5일치 라인사이드 재고 권고가 아님. 산업단지 공급 방식에서의 규격 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| Kang et al.(2018), Applied Sciences 8(1), 109 | 후차축 공급사 7개/랙, 집하센터 5개/dolly, OEM 순서 제공 약 1시간 전; 경제 시나리오 연 5 또는 7회×30분 정지 및 안전재고 10 또는 20% 감소 가정 | 랙 7개 또는 dolly 5개는 운반 단위이지 요구 버퍼 크기 아님. 정지 회수·분수·재고 감소는 경제성 가정, 실제 관찰된 전후 위험률 아님 | https://doi.org/10.3390/app8010109 |
| Taube & Minner(2018), Omega 78 | 알려진 고객순서 복구 조건의 통제 testbed에서 생산 목적함수 평균 50% 초과 개선 보고 | 공급사 작업부하/자재평준화/색상 배치 등 목적값이며 OEM 라인 정지·OOS 감소율이 아님. 입력은 알려진 결정적 순서 | https://doi.org/10.1016/j.omega.2017.11.006 ; https://portal.fis.tum.de/en/publications/resequencing-mixed-model-assembly-lines-with-restoration-to-custo/ |
| Daihatsu(2025), 기업 공식 공지 | Shiga 9일, 17교대의 공급부족 관련 정지 일정 | JIS 순서 교란 여부, 실제 정지 분수, 차단 부품 재고, 공급 release 이력 not found | https://www.daihatsu.com/news/2025/20250703-2.html |

특히 Ford 사례와 GM Korea 사례에서 다른 정보층(사양 예측과 실제 작업지시) 및 다른 반응시간이 혼재한다. 이를 묶어 “1시간~5일이 JIS freeze의 산업 표준”이라고 계산하는 것은 오용이다.

연구에서 보고한 수치가 TAKT로 전이되려면 최소한 (1) 동일한 공급사 정보 도달 경계, (2) 동일한 물리 접근 방식, (3) 유사한 variant 호환/귀속, 부피, 용기·인력, (4) 비교 가능한 교란 형태와 기간, (5) 동일 지표의 분모를 확인해야 한다. 위 조건을 직접 비교할 공개 현장 데이터는 not found. 따라서 해당 값들은 설계의 스트레스 조건을 정하는 참고로만 사용하고 calibration 값으로 고정하지 않는다.

## 4. (d) 공개 검증 자료 — 공개된 문서와 공개 원시자료를 엄격히 구분

기존 보고서의 VW DELJIT 사양, Mercedes-Benz 예시, ROADEF 정적 시퀀싱 자료를 제외하고 새로운 자료를 우선 찾았다. 검색은 영어 JIS/ILVS, sequence stability, supplier release, timestamped automotive event log, Mendeley Data 및 Zenodo 등을 조합했다. 아래의 URL에서 문서/자료 설명을 확인했으나 실데이터 전체를 다운로드하거나 원시 파일의 행을 독립 재분석한 것은 아니다.

| 자료 | 공개 범위와 사용 조건 | 검증 가능한 범위 | 결정적 결손 |
|---|---|---|---|
| Ford ILVS Supplier Brochure v4.5(2017) | 공개 URL에서 읽을 수 있는 공급사 문서. p.3은 공급사 사용을 위한 저작권 제한 및 별도 게시 동의를 명시. 실제 공급사 mailbox는 접속 설정 필요 | 예측/실제 호출을 분리하는 데이터 모델, 오류 처리 | 운영기간 날짜별 조립 순서 및 해당 supplier releases 원장 not found. 문서 원본을 재배포할 자유 라이선스도 확인되지 않음. https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| Moetz, A., Quetschlich, M., Otto, B.(2020), Mendeley Data v1, DOI 10.17632/pr3sdy5vp3.1 | CC BY 4.0, 데이터 설명 공개 및 다운로드 제공 | 자동차 네트워크의 12노드, 11 arcs, 28,049 제품 구조, 14일 수요, BOM·운송/생산 용량. 다단계 물류 수량 모형 검증 후보 | 날짜별 차량 조립 순번과 수정된 JIS supplier release의 연결을 자료 설명에서 확인하지 못함; 개별 파일 미검사. https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| Uysal et al.(2020), Industry Forum of BPM 2020, *Process Mining for Production Processes in the Automotive Industry* | 논문 공개. e.GO와의 기밀 정책에 따라 일부 속성 익명화·비공개 | 논문이 설명한 116대, 12,062 사건의 생산 이벤트 로그; 공정 순서·시간 계측 구조의 참고 | 원시 날짜별 로그의 자유 다운로드 및 supplier JIS revision 데이터 not found. 차량 release는 자동차 구성 버전을 의미할 수도 있으므로 supplier release와 혼동 금지. https://publications.rwth-aachen.de/record/807235/ ; https://sebastiaanvanzelst.com/wp-content/uploads/2020/07/Process_Mining_for_Production_Processes_in_the__Automotive_Industry.pdf |
| Kang et al.(2018), GM Korea RFID | CC BY 4.0 공개 논문 | 식별 이벤트, 랙 단위, 순서검증 프로세스 | 원시 JIS 호출·조립열·정지 전후 로그 not found. https://doi.org/10.3390/app8010109 |
| Müller(2021), 학위논문; Müller et al.(2021), IJPR | 학위논문은 대학 공개 저장소, 논문 정식 출판본 접근 제한 가능; 원자료 라이선스 별도 확인 필요 | 통제 20대 순열과 지표 계산, 사례 연구의 서술 | 실제 공급사 release와 날짜별 조립열의 결합 데이터 not found. https://edoc.ku.de/id/eprint/29489/1/index/docId/677/file/Dissertation_MMueller.pdf ; https://doi.org/10.1080/00207543.2020.1790685 |
| Daihatsu(2025), 7월 3일 조업 공지 | 공개 공식 공지; 데이터셋 라이선스 not found | 실제 날짜를 기준으로 공급부족 장기 스트레스 사건 유형 설정 | 조립열·release·실제 분단위 정지 기록 not found. https://www.daihatsu.com/news/2025/20250703-2.html |

Uysal 등의 전체 저자: Merih Seran Uysal, Sebastiaan J. van Zelst, Tobias Brockhoff, Anahita Farhang Ghahfarokhi, Mahsa Pourbafrani, Ruben Schumacher, Sebastian Junglas, Günther Schuh, Wil M. P. van der Aalst(2020), Industry Forum of 18th International Conference on Business Process Management. 위 RWTH 서지 참조.

**검증자료 판정:** 실제 시계열 조립 순번과 공급사에게 전송되고 수신된 동일 차량의 JIS release 변경 이력 및 접근 제한, 정지 원인, 재고를 한꺼번에 포함한 공개 자료 not found. 이는 모델의 현장 적합성을 확인하는 외부 검증이 완료되지 않았다는 뜻이지 방법이 틀렸다는 직접 실증은 아니다.

합성 로그는 이 결손을 숨기기 위한 자료가 아니라 내부 소프트웨어 검증(verification)으로만 사용한다. 실증 validation을 주장하려면 실제 업체의 허락을 받아 다음 필드를 비식별화하고, 보존·반출·재사용 범위를 확인해야 한다.

- 주문 불변 내부 키, 부품군 및 variant·호환 집합, VIN 변경 연결 및 취소/삽입 상태.
- release 버전별 생성/발송/수신/확인 시각, 당시 예상 장착 위치 및 시간, 공급사 commitment 및 변경 허용 정책.
- 물리 단위 ID, rack/container, 위치, 적재/출고/입고/취출/장착 시각, 불량/격리/오류 확인.
- 라인 takt, 교대, 계획정지 및 실제 정지 시작·끝, 공동원인, 기존 재배열 조치·인력·작업시간, 시각 동기화 오차.
- 원래 계획 집단과 종료 시 미완료 주문까지 포함한 분모; 취소 및 신규 추가의 별도 표.

이 스키마는 제안이다. Ford 문서가 정보 경계와 VIN 연결을 뒷받침하며 Kang et al.이 추적 단계의 필요성을 뒷받침한다. 실제 외부 검증에서 sample coverage, 누락률, 수정된 로그의 시간상 정보누출을 점검한다.

## 5. (e) TAKT에서 재현 가능한 반증 실험

### 5.1 평가 지표부터 수정한다

기존 OOS 식을 접근 실패 일반으로만 정의하면 실제 수량 부족, 순서 오류, 합법적인 대체품을 구분하기 어렵다. 아래 식은 이 보고서의 제안이며 실공장 표준 정의가 아니다.

동결된 의도 수요열의 요구 단위 \(i=(\ell,\text{장착점},\text{order},k,j)\)마다 첫 요구시각 \(t_i\)를 고정한다(\(j\): 그 부품군 내 단위 인덱스). \(q_i^{all}\)은 해당 시점 호환·품질·귀속 조건의 전체 도착 재고, \(q_i^{acc}\)는 당시 알려진 정보와 물리적 자원으로 기한까지 접근할 수 있는 수량, \(q_i^{req}\)는 필요한 수량이다. 한 주문의 여러 부품이 같은 재고를 이중 사용하지 않도록 할당한다.

\[
 O_i^{unavailable}=[q_i^{req}-q_i^{all}]_+,\qquad
 O_i^{sequence}=[\min(q_i^{req},q_i^{all})-q_i^{acc}]_+ .
\]
여기서 \(0\le q_i^{acc}\le\min(q_i^{req},q_i^{all})\), \([x]_+=\max(x,0)\). 모든 항의 단위는 부품 개수. 요구 수량을 이미 접근 가능한 단위로 한 번만 할당했음을 가정한다.

\(O^{sequence}\)는 접근·정보 때문에 사용할 수 없는 부품 수이고, 더 좁은 물리적 순서 실패와 정보 실패를 reason code로 분리한다. actual wrong installation은 별도 안전·품질 KPI이고 허용하지 않는다. 계획된 장착 순서와 랙 인도 순서의 불일치 자체는 raw mismatch로 따로 계측한다. 같은 요구를 매 틱 반복 집계하지 않는다. 수요 시점이 시뮬레이션 종료 뒤로 이동하거나 아예 삭제되는 경우는 미처리로 남겨 분모에서 제거하지 않는다.

disruption \(d\)는 정책 외부에서 주입된 ID(시작·종료·종류·영향 범위)를 기준으로 사전 등록한다. \(D\): 외생 사건 수. \(Q\): 해당 관찰창 예정 요구 부품 수. \(O\)는 첫 요구에서 측정한 OOS 부품 수.

\[
 OOS_{\rm seq/disruption}=\frac{\sum_i O_i^{sequence}}{D},\quad
 OOS_{\rm all/100parts}=100\frac{\sum_i(O_i^{sequence}+O_i^{unavailable})}{Q}.
\]
무교란 판(\(D=0\))에서는 disruption당 지표는 NA이며 0으로 대입하지 않는다. 대신 전체 부품당 및 정상 생산분당 지표를 함께 산출한다. 정책별 발생 OOS 사건 수를 공통 분모로 사용하지 않는다.

라인 손실은 실제 생산 예정이면서 해당 필수 구성품 부족 때문에 착수 불가인 틱을 분리해 계산한다.

\[
 LM_{d}=0.5\sum_{\ell}\sum_{t\in W_d}b_{\ell t},\qquad
 LM_{\rm per\ disruption}=\frac{\sum_d LM_d}{D}.
\]
\(b_{\ell t}=1\): 해당 라인이 생산 예정이며 demand·설비 가용 조건이 충족되지만 JIS로 착수 불가, 0: 그 외. 단위는 line-minutes(여러 라인 분수의 합, wall-clock minutes와 구분). \(W_d\)는 사건 및 사전 정한 회복 관찰창이다. 여러 사건 창이 겹치면 라인×틱의 합집합으로 총시간을 한 번만 세고, 공동원인 bucket 또는 사전 선언된 배분으로 각 사건 합이 총값을 초과하지 않게 한다. 장착 순서가 바뀌더라도 동일 외생 사건 집합을 분모로 사용한다.

다른 부품 부족과 JIS 부족이 동시에 발생하면 JIS만 해결해도 착수가 불가할 수 있다. 다음 두 수치를 혼용하지 않는다.

- 직접 단독 원인 시간: 모든 다른 착수 조건은 충족하고 JIS 요구만 미충족.
- 공동 제약 시간: JIS 요구와 다른 제약이 동시에 미충족인 라인×틱.

단독 원인 시간만으로 전체 정책의 인과 효과를 선언하지 않는다. 정책 변경이 차량 순서와 운송을 바꾸면 폐루프 paired-run의 전체 \(LM\) 차이로 효과를 측정한다. 그때 동일한 사건의 원인 표식이 가능한지를 검토한다.

### 5.2 손으로 확인할 수 있는 최소 반례 — 버퍼 증설이 0효과인 합성 사례

다음 수치는 연구에서 측정된 값이 아니라 소프트웨어 테스트를 위해 정의한 **합성 입력 및 분석적 기대값**이다. 연구 원문과 혼동하지 않는다. 생산 takt 1틱, 각 차량당 부품 1개, 시작 시각 t=0, 필요한 모든 다른 부품 가용, 첫 요구 B, 다음 요구 A. 초기 물리 도착 순서는 A,B이다. 두 부품은 호환되지 않으며 각 1칸. FIFO에서 필요한 B가 뒤에 있어 첫 요구 불충족이면 emergency swap(별도 공인 작업자·임시위치, 두 틱 완료)을 즉시 요청한다. t=0,1은 생산 불가, t=2 시작 시 교환 완료. 임의접근 정책은 같은 공간 두 칸에서 직접 필요한 부품을 취출할 수 있으며 작업시간이 takt 안에 들어오는 것으로 가정한다. 수요 미충족 중 뒤 차량을 먼저 조립하는 것은 이 테스트에서는 금지한다. 물리 증설 팔은 추가 공간만 있으며 다른 자원은 동일하다. 사건 하나는 계획열 A,B가 commitment 이후 B,A로 바뀐 외생 변경이다.

| 합성 팔 | 물리 저장 용량(칸) | 취출 규칙 | OOS(첫 요구, 개/사건) | 잃은 line-min(사건당) | 첫 B 착수 틱 |
|---|---:|---|---:|---:|---:|
| B0 | 2 | FIFO + emergency swap | 1 | 1.0 | 2 |
| B+ | 4 | 동일 FIFO + 동일 swap | 1 | 1.0 | 2 |
| R | 2 | 직접 접근, takt 내 취출 | 0 | 0 | 0 |

출력은 선언한 규칙에서 직접 계산된다. 용량 증가의 단독 효과는 OOS 0개, 손실 0분 변화. 접근 개선이 1개와 1분을 줄이는 반례다. 이는 특정 접근 제약을 가진 시스템에서 용량 증가의 보편적 효과 주장이 거짓임을 보여 주지만, 실제 OEM 평균 효과를 추정하지는 않는다.

**합성 held-out 실패 사건:** calibration 및 B 선택에 사용하지 않은 별도 시간창에서 첫 요구 C, 물리적으로 다른 variant A,B만 도착. C의 공급은 t=4 시작에 도착하고 안전하게 취출 가능하다고 모든 팔에 가정한다(이 예제는 공급 부족의 효과만 분리하기 위해 C를 독립 입고 위치에 둔다). t=0~3 네 틱 정지, 필요 C의 first-demand 미도착 1개. B0, B+, R 모두 \(O^{unavailable}=1\), \(O^{sequence}=0\), \(LM=2.0\)분이다. 빈 용량이나 접근성만 바꿔서는 공급 부족을 해결할 수 없음을 확인한다. 예측을 이용해 미리 C를 보유하도록 하는 정책은 별개 팔이어야 한다.

추가 고정 입력으로 (1) no disruption, (2) 동일 variant 차량 교환(호환 확인), (3) 실제 차량별 비호환, (4) 장착 취소로 초기 부품이 남음, (5) 대형 용기 때문에 저장·취출 충돌, (6) 서로 다른 두 disruption 창이 겹침, (7) horizon 마지막 틱 미완료를 각각 검증한다. 기대값의 방향 및 reason code를 test fixture에 미리 봉인한다.

재현 절차: 위 입력과 전이 순서를 JSON 또는 CSV fixture로 변환한다. 각 틱에서 같은 순서로 (i) release/arrival 반영, (ii) swap 완료, (iii) 수요 및 가용 접근 계산, (iv) 배정/착수 또는 reason 기록, (v) 비용 적산. 첫 요구의 동일 ID가 OOS로 중복 계산되지 않는지 검사한다. 예상값이 다르면 통합 판 실험 전에 구현을 수정한다. 본 보고서는 이 합성 계산을 제시할 뿐 TAKT 코드를 실행하지 않았으므로 실제 테스트 통과 여부는 not found.

### 5.3 기준팔·비교팔·held-out 설계

비교에서 가장 위험한 조작은 단순 수량 재고 기준팔을 JIS 제약이 있는 개선팔과 직접 비교하거나, 개선팔에만 완벽한 실제 sequence를 제공하는 것이다. 다음 팔은 모두 같은 물리 모형 및 같은 정보 경계를 사용하는 것으로 제안한다.

| 팔 | 바뀌는 레버 | 목적 |
|---|---|---|
| S0 | 기존 수량 모델, 기록만 추가 | 회귀 검증; 새 identity 모델이 물리 제약을 활성화하지 않은 상태에서 기존 장부와 일치하는지 |
| B0 | 기존 공간·재배열 절차, 동일 identity/제약 모델 | JIS 비교의 주 기준; S0와 혼용 금지 |
| B+ | B0에서 실제 허용 가능한 추가 용량만 변경 | 용량 단독의 효과 |
| BR | B0와 같은 공간, 취출/재배열 개선 | 접근 방법의 효과 |
| BI | B0와 같은 공간, 수신·검증·오류 대응 개선 | 정보의 효과; 미래 신호 금지 |
| BS | 동일 제약의 공급사 측 재배열 또는 선택적 supermarket/예비품 | 공간 위치와 variant 재고 대안 |
| BJ | 선택된 용량+접근/정보 조합 | 상호작용, 비용 포함 |
| Oracle | 미래 순서를 미리 알고 완전 접근 | 진단용 상한; 채택 후보 아님 |

초기 재고량 및 도착을 같게 두는 용량 단독 실험과, 실제 증설로 더 많이 비축하는 정책 실험을 구분한다. 빈 공간만 증가시키면 당장 초기 공급량은 증가하지 않는다. 반대로 추가 비축을 허용한다면 그 준비·운송·보관 비용을 포함한다.

1. calibration: Leipzig 판의 기존 JIS 정보와 실현 가능한 랙 제약을 모델화한 뒤 사전 공개된 시드 집합에서만 후보 \(B,A,R\)를 sweep한다. 실제 용량 입력이 없다면 합성 단위로 구분하고 외삽하지 않는다. 평가 기준 및 재배열 시간에 대한 민감도도 이 집합에서 결정한다.
2. 봉인: 후보 정책, source revision, 엔진 commit, 입력 스냅숏, 난수 이벤트 정의, 교란 일정, 기준팔, 채택 한계 \(\epsilon\) 및 판정 계약을 manifest에 기록한다.
3. within-board held-out: calibration과 겹치지 않는 Leipzig의 전체 시드·사건군·입력 이력을 이용한다. 표본 수는 목표 효과와 판별력을 사전 계획해야 하며, 이 연구에서 요구되는 숫자는 not found. 별도 held-out 조합은 군집 교란·긴 공급 차단·큰 variant 집중·신호 오류 등으로 구성한다.
4. cross-board: Škoda, Mikawa, Asan, Spartanburg 등에서 구조를 바꾸고 다시 평가한다. board label은 OEM 실측 데이터라는 의미가 아니다.
5. 사건마다 같은 관찰창, 같은 외생 주문, 같은 교란 발생 및 복구 난수·환경을 공급한다. 동일 사건이 여러 팔에서 다른 의사결정으로 나타나면 정책에 의한 결과 차이를 별도로 남긴다.
6. 각 팔의 종료 처리와 비용을 비교하고 모든 설정 및 paired seed 결과를 저장한다. 평가 결과를 보고 후보를 다시 고르면 새로운 hold-out이 필요하다.

정적 replay는 물리 접근성만 확인하는 제한 실험이다. 공급사 재배열과 수송·차량 변경을 허용한 폐루프 정책은 replay에서 고정했던 실제 열 자체가 바뀔 수 있으므로 별도의 DES를 실행한다.

### 5.4 같은 시드가 같은 외생 사건을 보장하지 않는다

Glasserman, P. & Yao, D.D. (1992), *Some Guidelines and Guarantees for Common Random Numbers*, Management Science 38(6), 884–908:
https://doi.org/10.1287/mnsc.38.6.884
https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers

동일 난수를 사용하는 비교에서 차이의 분산은
\[
 \operatorname{Var}(X-Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)-2\operatorname{Cov}(X,Y).
\]
양의 공분산이면 분산 감소, 음수이면 반대이다. 이 논문은 공통난수 이점의 보장 조건을 다루며 모든 비교에서 유리한 것이 아님을 지적한다. 단일 PRNG에서 사건별 draw 순서가 달라지면 동일 seed라도 동일 주문별 교란이 할당되지 않을 수 있다는 것은 여기서 제시하는 구현상 반례이다.

예: 기준팔이 트럭 A에 첫 draw를, 개선팔이 새로운 작업에 첫 draw를 사용하면 이후 truck A의 draw가 다른 사건에 할당될 수 있다. 외생 사건을 (seed, event type, stable entity ID, occurrence ID)로 미리 생성하거나 독립 스트림을 쓰고 실제 매칭을 audit한다. 정책에 의해 생기는 사건을 강제로 같은 시간에 일어나게 하지 않는다.

비교 결과 \(D_s^M=M_{s,\pi}-M_{s,B0}\) (같은 seed \(s\)의 정책-기준 차이; 작을수록 좋음), \(\bar D^M=n^{-1}\sum_sD_s^M\). \(s_D^2=(n-1)^{-1}\sum_s(D_s^M-\bar D^M)^2\). 독립 seed pair, 적절한 평균 분포 가정 하에서
\[
 CI_{95\%}=\bar D^M\pm t_{n-1,0.975}\frac{s_D}{\sqrt n}.
\]
단위는 개/사건, line-min/사건 등 원 지표와 동일. 매우 치우친 희귀 사건은 판 또는 독립 사건군 단위 bootstrap/사전 결정된 검정 등을 추가한다. 동일 판의 각 틱을 독립 표본으로 간주하지 않는다. 다수 후보를 동시에 검정할 때 보정하거나 calibration에서 후보를 고른 다음 hold-out의 소수 확정 비교만 시행한다.

### 5.5 finite horizon 장부에 의해 순서 정책이 잘못 채택되는 사례

Urnauer et al.(2019)의 DES는 순서 10,000대 중 중앙 8,000 위치만 평가하는 방식으로 경계효과를 완화했다(§3.4, https://www.informs-sim.org/wsc19papers/161.pdf). 그러나 TAKT는 8.6일 유한 판의 총비용·정시율 평가이므로 같은 처리를 임의로 적용하면 평가 대상을 바꾸게 된다.

초기 prefill 및 horizon 말에 남은 차량·부품을 기록하고 본래 기간의 장부는 유지한다. 작지 \(i\)의 due tick \(d_i\), 완료 tick \(c_i\), 수량 \(q_i\), 지각 단가 \(r_i\), 종료 tick \(T\)라고 하자. 사용자가 설명한 기존 지각비용과 이미 발생한 지각의 최소 누적분(진단용 제안)은 다음과 같다.

\[
 C_{\rm close}(T)=\sum_{i:c_i\le T} q_i r_i[c_i-d_i]_+,
\]
\[
 C_{\rm accrued}(T)=C_{\rm close}(T)+
 \sum_{i:\mathrm{open\ at}\ T}q_i r_i[T-d_i]_+ .
\]
단위: 비용 단위; \(r_i\)는 비용/(틱·개). 미완료작지가 완결 전 추가로 지각할 비용은 아직 포함하지 않았으며 두 식의 비교는 terminal penalty 검증과 분리한 진단이다.

합성 예시: 동일 due 10, 종료 T=20, 수량 1, 단가 1인 두 정책에서 A가 tick 19에 완료하면 지각 9, B가 미완료면 close-only 0이다. accrued는 A=9, B=10이다. 따라서 close-only 비용에서 B가 더 좋게 보이는 역전이 가능하다. 이는 사용자 장부 정의에서 나온 산술 반례이며 실제 측정값이 아니다.

기존 OTIF는 기간 내 due인 모든 작지 중 제때 닫힌 비율이다. 정책이 앞당겨 정상 주문만 완료하거나 불리한 주문을 종료 뒤로 미루는 효과를 확인하기 위해 고정 due 모집단, 미완료 수량, open-overdue age, 처리량을 병기한다. 기존 장부에서 개선이 사라지는 경우 지표 변경으로 정책 개선을 가장하지 않는다. 장부 수정의 채택은 별도 연구에서 판정한다.

### 5.6 실패 판정 계약

\(M_L=LM_{\rm per\ disruption}\), \(M_O=OOS_{\rm seq/disruption}\). 기준 대비 실질적 감소 한계 \(\epsilon_L,\epsilon_O\ge0\)는 산업 기준으로 알려진 숫자가 아니며 사전 선택해야 한다(not found). \(\epsilon\)은 사용자 판정 계약·경제성에서 설정한다. 감소가 목적이므로 \(\Delta=M_{\pi}-M_{B0}<0\)이 좋은 방향이다.

| 관찰 결과(held-out) | 판정 |
|---|---|
| OOS 및 LM의 paired CI 상단이 각각 \(-\epsilon_O,-\epsilon_L\)보다 낮고 공간·취출·품질·비용·기존 OTIF 및 법규/blocked order 계약을 모두 통과 | 그 평가범위 내에서 채택 후보 |
| OOS 개선은 있지만 LM 개선의 충분한 근거 없음 | 생산 손실 개선 미확인, 채택 보류. 작업 부담만 줄였을 가능성은 별도 평가 |
| LM 차이의 CI 하단이 \(-\epsilon_L\) 이상 | 사전 정한 최소 의미 효과를 배제, 해당 정책/범위에서 sizing 가설 기각 |
| CI가 넓어 의미 효과와 손해를 둘 다 포함 | 불확실; 통계적 비유의성을 0효과로 선언하지 않음 |
| 더 많은 공간이지만 동일 접근·정보·도착 상태에서 손실 불변 또는 악화(결정적 fixture) | 해당 가정 아래 용량 단독의 보편 가설 반증 |
| 정보/접근 개선이 같은 예산으로 용량 증설보다 우월 | 증설 최우선 가설 기각; 전역 정책으로 재비교 |
| future sequence 유출, 면적 초과, 불법 이동, 신규 품질 오류, 추가 blocked order, 종료 분모 누락 | 모델·실험 자체 무효 또는 기존 계약 위반 |
| hold-out 한정 성공, 새 board 실패 | 전이 가설 기각; 원래 판의 국소 성과만 인정 |

여기서 유효성 기각과 통계적 미확정은 다르다. 실제 검증 결과는 not found(이 채팅에서 TAKT 통합 실험을 수행하지 않음). OOS 감소만을 성공으로 읽지 않는 것은 Müller 등의 지표 불일치 결과(https://doi.org/10.1080/00207543.2020.1790685)와 일치한다. CRN의 보장 한계는 Glasserman & Yao(1992, https://doi.org/10.1287/mnsc.38.6.884)로 뒷받침한다.

## 6. 결론: 무엇이 현재 근거로 반박되었고 무엇이 남았는가

확립된 것은 순서 지표와 실제 접근 가능성이 다를 수 있다는 사실, 용량·호환·정보 조건이 달라지면 같은 순번 변위라도 결과가 달라진다는 수학적 반례, 그리고 예측 순서와 실제 호출의 구분이 존재하는 운영 문서이다. 특정 사례에서는 버퍼 배분의 한계효과 감소, 앞 공정의 낮은 추가효과, 공급사 생산·정보 개선의 대안이 관찰되거나 모형화되었다. 그러나 연구의 목적함수(차체 안정성, 공급사 제조비, 작업부하)를 TAKT의 JIS 라인 정지 분수와 동일시할 수 없다.

독립된 실제 현장 replication failure, 실공장 라인사이드 variant별 최적 면적 또는 적절한 freeze-after-commitment OOS 위험 범위, 실제 공장별 dated assembly sequence와 대응 supplier release revision 로그, 실측 OOS parts/disruption과 lost line minutes/disruption의 전후 데이터: **not found**. 다섯 지역 판의 실측 보정·실행 결과도 not found.

조사 한계: Ford·WSC·학위논문 PDF는 웹에서 추출된 원문과 표를 읽었으나 PDF 페이지 스크린샷 요청은 캐시 오류로 성공하지 않았다. GM Korea 논문의 출판사 직접 열기는 429 오류가 있어 검색에서 확보된 출판사 본문 및 DOI 서지를 사용했다. Taube & Minner는 출판사에 노출된 문제 설정 및 저자 소속 대학의 초록을 확인했으나 전체 부록/원시 testbed의 공개 여부는 확인하지 못했다. Mendeley 데이터는 등록 설명과 라이선스를 확인했고 실제 xlsb 행은 검증하지 않았다. 따라서 일부 수치의 원본 표 대조, 논문 코드 재실행, 원시 데이터 재분석은 완료되지 않았다. 합성 입력, 후보 팔 및 기각 기준은 이 조사에서 선택한 설계 제안이지 외부의 표준 권고나 시행된 검증으로 취급하지 않는다.

## 7. 이 관점이 TAKT에 바꾸는 것 → 근거

| 우리 경우의 변경 권고 | 근거 URL |
|---|---|
| 사양 동결, 예측 호출, 실제 호출, 물리 commitment를 구분; VIN/주문 변경과 오류 계측 | Ford ILVS 2017: https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| 단일 SA·최대변위에 의한 채택 금지; 실제 접근·작업량·부품별 OOS·라인 분수를 각각 확인 | Müller et al. 2021: https://doi.org/10.1080/00207543.2020.1790685 ; 저자 공개 원고 https://edoc.ku.de/id/eprint/29489/1/index/docId/677/file/Dissertation_MMueller.pdf |
| 동일 면적에서 용량 단독, 재배열, 정보 개선을 분리하고 공유 공간을 경쟁 자원으로 모델링 | Urnauer et al. 2019: https://www.informs-sim.org/wsc19papers/161.pdf ; Taube & Minner 2018: https://doi.org/10.1016/j.omega.2017.11.006 ; Kang et al. 2018: https://doi.org/10.3390/app8010109 |
| 수량 차단·장기 공급 중단은 별도 held-out 실패 사건으로 평가; 원래 순서 복구와 생산 지속을 구별 | Krueger & Koberstein 2026: https://doi.org/10.1007/s11573-026-01264-z ; Daihatsu 2025: https://www.daihatsu.com/news/2025/20250703-2.html |
| 공개 원자료 결손을 인정하고 스키마·정적 fixture·합성 DES 검증과 OEM 외부 validation을 구분 | Ford https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; Mendeley CC BY 데이터 설명 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; Uysal et al. 2020 https://publications.rwth-aachen.de/record/807235/ |
| 동일 시드의 사건 매칭을 점검하고 paired held-out에서 사전 효과 한계와 종료 장부 감사를 사용 | Glasserman & Yao 1992: https://doi.org/10.1287/mnsc.38.6.884 ; Urnauer et al. 2019: https://www.informs-sim.org/wsc19papers/161.pdf ; TAKT 내부 장부 정의에 따른 위 산술 반례 |
