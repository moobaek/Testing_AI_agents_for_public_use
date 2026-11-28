---
id: T108-webgpt
question_id: T108
domain: quality-metrology-maintenance
source: webgpt
title: 정비 주문이 줄어도 생산량이 감소하는 원인
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 생산 감소가 관찰된 16/62핀의 후속
---
# T108 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T108 연구 보고서 — 고장 정지시간을 줄이는 정비가 생산능력에 미치는 손실과 순효과

조사 기준일: 2026-11-28. 조사 방식: 일반 웹 검색, 표준 발행기관·논문 원문 및 저자 공개본·공개 데이터 저장소 확인. 딥리서치 미사용.

## 0. 결론과 증거 수준

**설비의 비계획 고장 정지시간이 줄었다는 사실만으로 정비가 생산능력을 개선했다고 판정하면 안 된다.** 계획정비가 점유한 시간, 작업자 공유에 따른 대기, 버퍼의 완충, 동시 정지의 중복, 생산 재개 후 회복 및 최종 양품을 함께 계측해야 한다. 직렬 생산시스템의 정지 손실 연구와 정비 기회창 연구는 동일한 정지시간이라도 최종 생산량 손실이 달라질 수 있음을 모델 및 사례로 뒷받침한다. 근거: Liu 등(2012), ASME Journal of Manufacturing Science and Engineering, https://doi.org/10.1115/1.4005789 ; Gu 등(2017), Journal of Manufacturing Systems, https://doi.org/10.1016/j.jmsy.2017.08.005 ; Geurtsen 등(2024), Journal of Manufacturing Systems, https://doi.org/10.1016/j.jmsy.2024.06.003 .

| 판정 | 내용 | 근거 |
|---|---|---|
| 확립: 정의·수학 | 설비 상태시간과 라인 출구 산출량은 서로 다른 관측량이다. 서로 겹치는 정지구간의 단순합은 동일한 시간축을 중복 계산한다. | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://doi.org/10.1115/1.4005789 |
| 확립: 제한된 모델에서의 결과 | 유한 버퍼가 있고 정지구간이 다른 설비의 유휴구간과 겹치면 정비로 인한 추가 출구 손실이 감소하거나 0일 수 있다. | https://doi.org/10.1115/1.2716713 ; https://doi.org/10.1016/j.jmsy.2017.08.005 |
| 일반 관행 | 계획·비계획 정지를 분리하고 OEE, 가동률, 정비 자원, WIP, 최종 산출량을 함께 관리한다. | https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen ; https://doi.org/10.1016/j.jmsy.2024.06.003 |
| 조건부·논쟁적 | 항상 병목 설비에 먼저 정비 인력을 할당하면 최적인지, 예측정비가 모든 공장에서 경제적으로 우월한지: 보편적으로 성립하지 않는다. 우선순위와 효과는 버퍼·고장분포·정비자원·비용 조건에 의존한다. | https://doi.org/10.1016/j.jmsy.2013.11.001 ; https://doi.org/10.36001/ijphm.2021.v12i1.2883 |
| 미확인 | 실제 공장에서 정비 시작·종료, 정비 인력, 공정별 큐, 독립 판정된 최종 양품을 동일 시간축에서 모두 공개하고 비교 정책의 개입까지 식별할 수 있는 데이터: not found. 산업 공통의 양품 손실/정비시간 계수: not found. | 아래 제5절 공개자료별 조사 결과 |

본 연구의 채택 권고는 설비별 정지분에 상수 단가를 곱하는 방식이 아니라, **동일 초기상태의 정책별 반사실 비교에서 최종 양품 차이를 계측하고 정비시간을 별도 분모로 표시**하는 것이다. 이는 본 보고서의 설계 권고이며 국제표준에 그대로 수록된 지표라고 주장하지 않는다.

### 0.1 조사 범위와 가정

- 제조라인은 여러 공정·병렬 설비·유한 버퍼·공유 정비 인력이 있는 이산시간 또는 이산사건 모형을 가정한다. 반도체 공정의 특수한 재진입, 배치, 제품별 레시피·품질검사를 허용하되 수치 예제는 검증 가능한 2설비 직렬 모형으로 축소한다.
- 비교의 기본 단위는 설비가 아니라 동일 제품·부하·기간·초기 WIP를 갖는 라인이다. 실험 전에 종료시간과 양품 판정 기준을 고정한다.
- 유지보수(maintenance)는 예방정비 PM, 상태기반 정비 CBM, 고장수리 CM 및 필요한 재가동·재검증을 구분한다. 안전 필수 정비를 실제 현장에서 생략하라는 권고는 아니다. 정비 없음은 시뮬레이터 안에서의 반사실 진단용이다.
- 외부 연구에서 관측된 결과, 실제 운전자료로 보정한 시뮬레이션 결과, 본 보고서의 합성 예제 및 구현 권고를 구분한다. 서로 다른 증거를 하나의 실측 효과로 합치지 않는다.
- 검색 범위: SEMI/ISO, NIST, ASME, CIRP, IEEE, INFORMS, Elsevier 및 대학 리포지터리, Zenodo, SMDH, GitHub. 공개 원문 또는 초록·데이터 설명을 확인했다. 표준 전문은 유료 또는 접근 제한이 있어 해당 공개 초록·목차·공개된 정의에 한정한다. 일부 PDF는 텍스트를 열어 확인했으나 페이지 이미지 조회가 실패했다. 일부 데이터 페이지는 오류 또는 접근 제한으로 검색 색인·데이터 설명까지 확인했으며 원본 전체 다운로드와 재분석은 하지 않았다. 해당 범위를 넘는 수치·접근권한은 not found로 표시한다.

## 1. (a) 결정과 측정량의 운영 정의

### 1.1 정비 결정과 관측 단위

본 보고서 제안의 결정 단위는 (시각 t, 설비 i, 고장모드 m, 정비작업 k, 정책 a)이다. 정책은 지금 시작, 조건이 맞을 때까지 연기, 다른 설비의 정비 먼저 수행, 인력 재배치 중 안전·품질 제약을 만족하는 하나를 선택한다. 정비 기회창 및 정비자원 우선순위 연구가 이러한 상태기반 결정을 지원한다. 근거: Chang 등(2007), ASME JMSE, https://doi.org/10.1115/1.2716713 ; Ni·Gu·Jin(2015), CIRP Annals, https://doi.org/10.1016/j.cirp.2015.04.127 ; Perlman·Elalouf·Bodinger(2014), Journal of Manufacturing Systems, https://doi.org/10.1016/j.jmsy.2013.11.001 .

| 단위 | 제안할 관측값 | 시간·수량 단위 |
|---|---|---|
| 설비-상태 구간 | 상태 시작·끝, 원인, 설비 ID, 모드, 현재 처리 중 lot | UTC 시각, 경과 h |
| 정비 작업 | 요청·승인·대기·배정·작업 시작·종료·재가동·적격성 확인, 작업별 숙련 인력, 교체품 | h, person-h, machine-h |
| 버퍼/큐 | 도착·대기 시작·처리 시작·이송·탈락, 제품군별 재고와 용량 | 개 또는 lot, h |
| 생산 | 투입, 공정 완료, 재작업, 폐기, 출구 완료, 출하 | wafer, die, package 등 정의된 단위 |
| 독립 품질 | 제품 ID, 검사법·계측기 ID, 교정, 기준시험 결과, 판정시각 | 연속 측정값의 물리 단위, 양품 개수 |
| 실험 | 기준 정책 버전, 개입 정책 버전, 초기상태, 외생입력, 기간, 시드 | 라인×기간×시드 짝 |

표는 구현 스키마 제안이다. 설비 상태 구분의 근거는 SEMI E10 https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization , 생산성 측정 근거는 SEMI E79 https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity , 정비·버퍼·인력의 공동 모델 근거는 https://doi.org/10.1016/j.jmsy.2024.06.003 , 계측오차 분리 근거는 NIST https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm 이다.

### 1.2 결정 시점 정보 제한

정보집합을 다음과 같이 정의한다.

$$
\mathcal I_t=\sigma\{X_{\mathrm{obs}}(u),Q(u),J(u),C(u),A_{\mathrm{announced}}(u):u\le t;\ \mathcal P_t\}.
$$

- $X_{\mathrm{obs}}$: 관측된 설비 건강·상태·센서·정비 이력.
- $Q$: 버퍼별 현재 수량·제품군.
- $J$: 작업지시, 제품 경로, 잔여 공정시간 추정치.
- $C$: 정비 인력의 숙련·위치·진행 작업.
- $A_{\mathrm{announced}}$: 시각 t까지 공표된 계획정지·교대·예약.
- $\mathcal P_t$: 시각 t 이전에 학습·확정된 파라미터 및 예측 분포.

정책은 $a_t=\pi(\mathcal I_t)$로 구현한다. 미래에 실제 발생할 고장시각, 숨겨진 잔여수명, 정비 후 실제 결과, 나중에 수정된 품질판정은 정책 입력에서 제외한다. 시뮬레이터 내부의 참 상태는 채점에만 이용한다. 미래 계획의 사전 공표 여부를 기록한다. 이 제한은 본 보고서의 평가 설계이며, 상태 기반 기회창·정비 의사결정의 연구 근거는 https://doi.org/10.1016/j.cirp.2015.04.127 및 Hoffman 등(2018), Annual Conference of the PHM Society, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=926343 이다.

### 1.3 설비 정지시간과 생산손실

SEMI E10-0422는 설비시간을 상호배타적인 상태로 구분하고 RAM 및 활용도 지표를 정의한다. 공개 초록에는 MTBF, MTTR 및 예방정비 관련 지표가 포함된다. SEMI E79-0422는 설비 생산성 측정 체계를 다룬다. 원문 전문의 개별 상태코드와 공장별 해석 일치 여부: not found. 공식: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity .

고정된 평가구간 $[0,T)$ (h)에서 제안하는 시간 지표:

$$
D_{i,F}=\int_0^T 1\{s_i(t)=F\}\,dt,\quad
D_{i,PM}=\int_0^T 1\{s_i(t)=PM\}\,dt .
$$

$s_i$는 상호배타적인 주 상태, F는 비계획 고장 정지, PM은 계획정비 정지. 자원대기·재가동·교정·적격성 확인은 별도 부상태 또는 주 상태로 명시하고 한 설비의 상태합이 T가 되게 한다. 주 상태와 원인 태그를 구분하여 복수 원인 기록을 허용한다. 단순 관측 고장 정지율은 $D_{i,F}/T$이고 설비별·정책별 T의 포함시간이 같다.

정비 시간에는 세 가지 분모가 있다.

$$
H_{PM}^{mach}=\sum_i \int_0^T1_{PM,i}(t)\,dt,\quad
H_{PM}^{wall}=\int_0^T1\{\exists i:PM_i(t)\}\,dt,\quad
H_{PM}^{lab}=\int_0^T\sum_c1\{c\text{ is doing PM}\}\,dt.
$$

각각 machine-h, wall-clock h, person-h이다. PM 실제 작업시간과 정비 때문에 설비를 잠근 전 기간은 일치하지 않을 수 있으므로 별도 저장한다. 인력이 둘인 1시간 작업은 1 machine-h일 수 있지만 2 person-h일 수 있다(정의에서 도출). CM도 동일 방식으로 정의한다. 총 정비 분모는 PM+CM의 합이되 인력/설비/벽시계 기준을 혼용하지 않는다. 근거 및 응용: SEMI E10 위 공식 링크; 공유 인력의 제약을 실제 모형화한 https://doi.org/10.1016/j.jmsy.2024.06.003 .

### 1.4 OEE의 쓰임과 한계

ISO 22400-2:2014, Automation systems and integration — Key performance indicators (KPIs) for manufacturing operations management — Part 2. 공식 열람 안내: https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen ; 정의 공개 미리보기: https://standards.iteh.ai/catalog/standards/iso/8a9efc01-6c74-42a2-ad8f-ec19e84b48f0/iso-22400-2-2014 .

단일 제품으로 단순화한 ISO 계열 OEE 표현:

$$
A=\frac{APT}{PBT},\qquad P=\frac{PRI\cdot PQ}{APT},\qquad Q=\frac{GQ}{PQ},\qquad OEE=A P Q.
$$

APT=실제 생산시간(h), PBT=계획된 busy time(h), PRI=계획 단위당 실행시간(h/개), PQ=생산량(개), GQ=양품량(개). 비율은 무차원, %로 보고 시 100을 곱한다. 분모가 0이면 정의하지 않는다. 제품 혼합 시 제품별 시간을 가중해야 한다. ISO의 PBT는 계획된 정지시간을 제외할 수 있으므로 정책 변경으로 PM을 계획정지에 재분류하면 분모가 바뀔 수 있다. 따라서 OEE를 정책의 유일한 목적함수로 쓰지 말고 동일한 외부 부하와 달력시간을 기준으로 최종 양품을 계산한다. SEMI와 ISO의 상세 지표를 서로 동일하다고 가정하지 않는다. 근거: 위 ISO 공개 미리보기 및 SEMI E79 공식 링크.

단순한 교대 갱신 모형에서는 평균 정상시간 U 및 고장수리시간 R의 장기 평균 가동률이 $A_F=E[U]/(E[U]+E[R])$이다. U,R을 MTBF(정상 운전시간 기준), MTTR로 놓을 수 있지만 PM·대기·유휴·생산 차단까지 이 수식 하나에 넣으면 상태 분리가 사라진다. 이것은 갱신모형의 제한된 경우의 유도식이며 E10 전체 상태체계를 대체하지 않는다. 근거: SEMI E10 공식 링크; https://doi.org/10.1016/j.jmsy.2013.11.001 .

### 1.5 검사 개선과 실제 양품 증가를 구분

정비 전후 검사계획이 다르면 동일 물리제품의 판정도 달라질 수 있으므로 독립 기준을 유지한다. NIST/SEMATECH Engineering Statistics Handbook의 measurement process characterization 및 gauge R&R: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; Croarkin(2003), NIST, https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process .

제안 측정모형:

$$
Y_{\ell g o r}=X_\ell+b_g+b_o+\epsilon_{\ell g o r}.
$$

$X_\ell$: 제품 $\ell$의 참 특성(물리량), $Y$: 측정값(동일 단위), $b_g,b_o$: 계측기 및 작업자 편향(동일 단위), $\epsilon$: 반복오차. 독립적이고 평균 0인 오차항이라는 추가 가정 아래 분산성분을 합으로 분리할 수 있다. 이 가정이 없으면 공분산을 포함한다. 독립 기준측정의 불확도도 기록한다.

최종 출구의 고유 제품 ID마다 기준검사 합격 $z_\ell^*\in\{0,1\}$, 통상 검사 합격 $\hat z_\ell$, 완료시각 $c_\ell$를 저장한다.

$$
G_a(T)=\sum_\ell1\{0\le c_{\ell,a}<T\}z_{\ell,a}^* .
$$

G는 최종 양품 개수이며 재작업은 같은 제품을 중복 계산하지 않는다. 출하량, 생산 완료 양품, 검사 대기 수량은 구분한다. 기준검사가 표본일 경우 포함확률 $p_\ell>0$가 알려진 확률표본에 한하여 $\widehat G=\sum_{\ell\in S}z_\ell^*/p_\ell$을 추정량으로 사용할 수 있다(기대값의 선형성으로 도출; 추정불확도도 보고). 검사오류율은 false reject = 기준 양품 중 통상 불합격 비율, false accept = 기준 불량 중 통상 합격 비율이다. 정비 정책별 독립 참값이 없으면 실제 양품 증가 검증은 not found로 판정한다. 반도체에서는 wafer/die/package 단위 변환 및 분할 계보를 보존한다.

## 2. (b) 정비 기회·공유 인력·동시 병목 정지의 모델

### 2.1 기본: 유한 버퍼를 갖는 이산시간 생산라인

단일 제품 직렬 라인의 간략화된 보존식(본 보고서 제안):

$$
Q_i(t+\Delta t)=Q_i(t)+x_i(t)-x_{i+1}(t),\qquad 0\le Q_i(t)\le B_i .
$$

$Q_i$: 공정 i와 i+1 사이 큐(개), $B_i$: 용량(개), $x_i$: 해당 틱 완료/이송량(개), $\Delta t$: 틱(h), $r_i$: 설비 정상 생산률(개/h). 가용한 설비에 한하여

$$
0\le x_i(t)\le r_i(t)\Delta t .
$$

추가로 투입 가능한 재료, downstream 공간, 제품·레시피·배치·운반 제약을 적용한다. 공정이 PM/CM으로 잠기면 그 설비의 처리량은 0이다. 동일 틱에서 먼저 소비 후 공급인지, 연속 유체 근사인지, 이벤트 우선순위를 명시한다. reentrant·병렬·다품종이면 이 식을 제품별 흐름 보존과 자원별 생산제약으로 확장한다. 정비기회와 유한버퍼 모델 근거: https://doi.org/10.1115/1.2716713 ; https://doi.org/10.1016/j.jmsy.2017.08.005 ; https://doi.org/10.1109/TASE.2015.2443111 .

### 2.2 기회정비: 기존 유휴시간과 겹쳐 시행

Chang, Ni, Bandyopadhyay, Biller, Xiao(2007), Maintenance Opportunity Planning System, ASME Journal of Manufacturing Science and Engineering 129(3), 661–668, https://doi.org/10.1115/1.2716713 (저자 공개본: https://www.researchgate.net/publication/239402689_Maintenance_Opportunity_Planning_System ).

Gu, Lee, Liang, Garcellano, Diederichs, Ni(2013), Expert Systems with Applications 40, 4353–4361, https://doi.org/10.1016/j.eswa.2013.01.016 .

Ni, Gu, Jin(2015), CIRP Annals 64, 447–450, https://doi.org/10.1016/j.cirp.2015.04.127 .

Gu, Jin, Guo, Ni(2017), Journal of Manufacturing Systems 45, 109–120, https://doi.org/10.1016/j.jmsy.2017.08.005 .

이 계열 연구는 시스템 내부의 자재부족·차단·기타 정지와 버퍼상태를 이용하는 정비 기회, 정비로 인한 생산 손실 및 기회창 이후 회복을 모델링한다. 수동적 기회는 이미 존재하는 유휴를 사용하는 것이고, 능동적 기회는 생산계획·버퍼 등을 조정해 정비 가능한 시간을 형성하는 것으로 구분할 수 있다. Gu 등(2017)의 연구는 정비 중과 정비 후의 생산 손실을 고려한다. 공장에 관계없는 고정된 기회창 길이 또는 공통 버퍼 비율: not found.

두 설비가 있고 하류가 일정한 $r_2>0$로 소비하며 상류가 정비로 정지하면 하류 버퍼의 가용시간에 대한 이상적 근사는 다음과 같다.

$$
W_{\rm starve}=\frac{Q}{r_2}\quad [h].
$$

하류 설비를 정비할 경우 상류가 가득 찬 버퍼 때문에 차단될 때까지의 시간은

$$
W_{\rm block}=\frac{B-Q}{r_1}\quad [h].
$$

Q,B는 개수, r은 개/h. 앞 식은 하류의 고갈까지, 뒤 식은 상류의 차단까지의 시간으로서 두 값이 모두 라인 출구 무손실 창을 뜻하는 것은 아니다. 하류 자체가 최종 병목이라면 그 정비시간에 즉시 출구 손실이 발생할 수 있다. 실제 기회창은 다른 설비의 정지·병목 변화·제품 혼합·회복 여력을 포함해 시뮬레이션으로 계산한다. 위 식은 보존식에서 도출한 설명용 특수 경우이며 논문의 일반식을 그대로 인용한 것이 아니다.

제안하는 확률적 기회창:

$$
W_i(t;\epsilon,\alpha)=\sup\{d\ge0:\Pr[L_i(t,d)\le\epsilon\mid\mathcal I_t]\ge1-\alpha\}.
$$

$d$는 정비로 점유할 시간(h), $L_i$는 정비 시행 대 연기의 추가 최종 양품 손실(개), $\epsilon$은 허용 양품 손실(개), $\alpha$는 초과 위험 한계(무차원). 후보 기간이 길수록 손실이 단조증가한다는 보장이 없으면 0부터 연속적으로 허용되는 창만 선택하거나 후보별 허용 여부를 직접 검사한다. 정비시간 불확실성, 재검증, 정비 지연에 따른 고장위험, 안전기한을 넣는다. $\epsilon,\alpha$의 산업 공통 최적값: not found. 본 식은 위 연구의 기회창 개념을 제약식으로 재정의한 권고이다.

### 2.3 고장위험과 정비 효과는 물리모형으로 연결

NIST Weibull 분포 정의: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm .

$$
S(v)=\exp[-(v/\eta)^\beta],\quad
h(v)=\frac{\beta}{\eta}(v/\eta)^{\beta-1}.
$$

$v$=유효연령(h 또는 cycle), $\eta$=척도(동일 단위), $\beta$=형상(무차원), $h(v)$=위험률(1/h 또는 1/cycle). 유효연령 증가량 $\delta$ 동안의 조건부 고장확률은

$$
p_F=1-\exp[-((v+\delta)/\eta)^\beta+(v/\eta)^\beta].
$$

정비 완료 후 $v^+=\rho_k v^-$, $0\le\rho_k\le1$로 놓는 것은 본 보고서의 단순화된 가상연령 모형 선택이다. 완전정비는 0, 불완전정비는 중간, 노화상태를 바꾸지 않는 점검은 1. 설비·모드·정비종류별 $\rho_k,\eta,\beta$는 검열된 수명과 라벨된 개입으로 추정한다. 다른 모드로의 위험 이전, 정비 유발 고장, 환경·부하 효과가 있다면 별도 항을 추가한다. 공통 계수: not found. 지수분포($\beta=1$)에서 위험률이 연령과 독립이면 연령만 초기화하는 PM으로 조건부 고장위험을 낮출 수 없다는 사실은 위 식에서 직접 도출된다. 정비가 위험률 자체를 바꾸는 경우와 구분해야 한다.

고장으로 잃은 시간은 실제 수리, 인력 대기, 부품 대기, 재가동을 분리한다. $\eta,\beta$를 MTBF에 임의로 맞추거나 정비가 성공할 때 항상 일정한 downtime 감소율을 강제하지 않는다. 이는 독립 보정이 필요한 모델 제안이다.

### 2.4 공유 정비 인력: 설비 수가 아니라 자원 제약

Perlman, Elalouf, Bodinger(2014), Journal of Manufacturing Systems 33, 16–26, https://doi.org/10.1016/j.jmsy.2013.11.001 ; 저자 공개 전문 https://management.biu.ac.il/sites/management/files/shared/1-s2.0-s0278612513001179-main.pdf .

Langer, Li, Chang, Biller, Huang, Xiao(2010), International Journal of Production Research 48(6), 1745–1763, https://doi.org/10.1080/00207540802555769 .

Geurtsen, Adan, Atan(2024), Journal of Manufacturing Systems 75, 174–193, https://doi.org/10.1016/j.jmsy.2024.06.003 ; 공개 전문 https://research.tue.nl/files/333060664/1-s2.0-S0278612524001286-main.pdf .

Perlman 등은 유한 버퍼를 가진 두 설비, 하나의 공유 정비 기술자 및 지수분포의 처리·고장·수리시간 등 제한된 모형에서 정책을 분석한다. 일부 조건에서는 병목이 아닌 설비의 수리를 우선하는 것이 더 유리할 수 있음을 보여준다. Langer 등은 시뮬레이션 기반 정비 우선순위와 동적 병목 활용을 연구한다. Geurtsen 등은 다수의 직렬 라인에 한정된 정비 자원을 배정하는 문제를 실제 운전자료로 보정한 모델로 비교한다. 결론: 항상 병목 우선, 항상 FCFS라는 보편적 최적 규칙은 채택하지 않는다.

유한한 정비 인력 C명의 시간별 제약(제안):

$$
\sum_k a_{kc}(t)\le1\quad(\forall c),\qquad
\sum_c a_{kc}(t)=m_k y_k(t).
$$

$a_{kc}$=인력 c가 작업 k에 배정된 경우 1, $m_k$=필요 인원(명), $y_k$=진행 여부. 숙련 일치 $a_{kc}\le s_{kc}$, 근무시간 가용성 $a_{kc}\le b_c(t)$, 비선점 작업의 시작·종료 연속성, 이동 및 준비시간, 부품 재고, 안전 제약을 추가한다. $s_{kc},b_c$는 0/1. 긴급 선점이 안전하게 가능하고 모델에 명시된 경우에만 선점을 허용한다. 대기시간은 $W_k^{crew}=t_k^{start}-t_k^{ready}$ (h)이며 고장발생→수리준비 완료와 구분한다.

소규모 지수분포 기반 CTMC 비교의 표준적 표현:

$$
\boldsymbol\pi K=0,\quad \sum_s\pi_s=1,\qquad
TH=\sum_s\pi_s r_{\rm out}(s).
$$

K는 상태 전이율 행렬(1/h), $\pi_s$는 정상상태 확률, $r_{\rm out}(s)$는 상태 s에서의 최종 생산률(개/h). 상태는 버퍼 수량, 각 설비 정상/고장 및 수리 인력 배정을 포함한다. 정상상태가 존재하며 시간동질적이고 관측 상태가 Markov라는 가정에서 적용한다. 실제 교대·비지수 작업·정비 예약·재진입에서는 DES 쪽이 직접 구현하기 편하다. 이 수식은 Perlman 등의 CTMC류 방법을 일반적으로 표현한 것으로 그 논문의 개별 전이행렬을 그대로 복사하지 않았다.

### 2.5 동시 병목 정지: 손실을 합치되 중복하지 않음

Liu, Chang, Xiao, Biller(2012), The Costs of Downtime Incidents in Serial Multi-Stage Manufacturing Systems, ASME JMSE 134(2), 021016, https://doi.org/10.1115/1.4005789 ; 공개 저자본 https://www.researchgate.net/publication/259891216_The_Costs_of_Downtime_Incidents_in_Serial_Multi-Stage_Manufacturing_Systems .

Li, Chang, Xiao, Arinez(2015), IEEE Transactions on Automation Science and Engineering 12(4), 1541–1547, https://doi.org/10.1109/TASE.2015.2443111 .

Roser, Nakano, Tanaka(2002), Shifting Bottleneck Detection, Winter Simulation Conference, 1079–1086, https://keio.elsevierpure.com/en/publications/shifting-bottleneck-detection/ ; 동 저자(2003), JSME International Journal Series C 46(1), 73–80, https://doi.org/10.1299/jsmec.46.73 .

직렬라인 정지손실 연구는 개별 정지와 겹친 정지, 병목 및 정지 후의 과도응답을 구분한다. Roser 등의 동적 병목 방법은 평균 활용도 하나만으로 모든 시각의 병목을 고정하는 대신 설비의 연속적인 활성구간을 이용한다. 병렬 설비나 재진입에서는 가동 중 병목이 변할 수 있으므로 동일 시점의 설비상태와 큐를 같이 보아야 한다. 수치 범위의 직접 전이 가능성은 각 연구의 모형 조건에 제한된다.

무버퍼·동일 생산률 r·두 설비 모두 필수·즉시 정지/재시작인 직렬라인이라는 특수 경우, 두 정지구간 U,V의 생산손실:

$$
L=r|U\cup V|=r(|U|+|V|-|U\cap V|).
$$

r=개/h, 구간 길이=h, L=개. 유한 버퍼, 병렬 라우팅, 재가동 및 품질손실이 있으면 이 합집합 공식만으로 출구 양품손실을 구할 수 없다. Liu 등에서 다루는 기회창 이후의 영구 생산량 손실 형태를 단순화하면 고정 병목·정상률·단일 정지에서 $L_{\infty}\approx r_b[d-W]_+$이다($r_b$=병목 생산률, d=정지시간, W=흡수 가능한 기회시간). 동시 정지·동적 병목·부하제약에서 그대로 쓸 수 있는 보편식은 not found.

정확한 구현은 같은 시각·상태에서 여러 정지를 조합한 정책 실행으로 출구량을 재계산한다. 정비별 손실 귀속이 필요하면 조합별 한계손실을 평균하는 Shapley식 배분을 선택할 수 있다(본 보고서 제안).

$$
v(S)=G(\varnothing)-G(S),\quad
\phi_i=\sum_{S\subseteq N\setminus\{i\}}\frac{|S|!(n-|S|-1)!}{n!}[v(S\cup\{i\})-v(S)] .
$$

N은 정지 사건 집합, n=개수, S는 부분집합, $\phi_i$=귀속 손실(개). 이 식은 $\sum_i\phi_i=v(N)$이 되도록 하는 배분이고 각 사건의 실측 인과효과를 식별한다는 뜻은 아니다. 모든 사건 조합의 실행이 비싸면 표본 순열과 오차범위를 기록하거나 배분을 생략하고 라인 합계만 채택한다. 동시 사건 효과의 실증 근거는 위 Liu 및 Li 논문; Shapley 분해는 별도의 계산 설계이다.

### 2.6 정비의 순효과: 네 갈래 반사실과 목적함수

Hoffman, Song, Brundage, Kumara(2018), Annual Conference of the PHM Society, 정비전략과 생산손실 평가 연구, 공개 전문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=926343 . 이 연구의 생산손실 및 비용식은 정비·고장 관련 정지뿐 아니라 생산 결과를 고려하며 단일 정지의 기회창 계산에 가정을 둔다. 본 보고서의 아래 네 갈래 식은 그 연구와 정지손실 문헌에 착안한 별도 평가 설계이며 표준식으로 주장하지 않는다.

정비 PM의 직접 정지비용과 고장 감소의 간접 편익을 분리하기 위해 초기상태·동일 외생 수요·기타 고장을 공유하는 4개의 비교 실행을 둔다. $G_{ij}$에서 i=평가 대상 PM 정책의 적용(0/1), j=대상 고장모드의 활성화(0/1). 다른 고장은 그대로 유지하고 안전 제약 및 생산정책을 고정한다. j=0은 대상 고장만 꺼서 진단하는 비현실적 참조이지 실제 공장운전이 아니다.

$$
C_{PM}=G_{00}-G_{10},\qquad B_F=(G_{00}-G_{01})-(G_{10}-G_{11}),
$$
$$
L_{\rm net}=G_{01}-G_{11}=C_{PM}-B_F .
$$

각 항은 양품 개수, 부호가 양수면 손실이다. $C_{PM}$은 고장이 꺼진 참조 세계에서의 PM에 따른 추가 손실, $B_F$는 PM으로 줄어든 대상 고장 관련 양품 손실(상호작용 포함). 실제 반사실 PM 일정이 고장상태 때문에 달라질 수 있으므로 이 분해는 개입 정의에 의존한다. 단일 사건의 물리적인 인과계수를 추정하는 것으로 해석하지 않는다. 동일한 정비가 품질을 회복하는 경우에는 $C_{PM}$도 음수가 될 수 있다.

주 지표(정비의 직접 손실과 순손실을 별도 보고):

$$
R_{\rm gross}=\frac{C_{PM}}{H_{PM}},\quad
R_{\rm net}=\frac{L_{\rm net}}{H_{PM}}\quad [\mathrm{good\ units/machine\!-\!h}].
$$

$H_{PM}$은 실제 고장 활성화 정책 실행의 PM machine-h로 사전 고정하며 보조로 person-h, wall-h 및 총 PM+CM 분모를 보고한다. 분모가 0이면 NA(not found: 정의 불가)이다. 정책별 비율만 보고하지 않고 G, H, 고장 정지 h와 계획 정지 h 자체를 제시한다. 복수 실험에서 합계비율 $\sum_s L_s/\sum_s H_s$와 시드별 비율 평균은 다르므로 구분한다.

두 실제 정책 A(현재 승인된 기준)와 B(후보)의 비교는 다음이 우선이다.

$$
\Delta G=G_B-G_A,\quad\Delta D_F=D_{F,B}-D_{F,A},\quad\Delta H=H_B-H_A.
$$

$\Delta H=0$이면 증분 시간당 효과를 계산하지 않는다. H가 동일한 경우 공통 H로 나눈 생산량 차이는 노출당 비교 지표로 표시할 수 있다. 비용도 필요하면 제안 목적함수

$$
J_a=c_g[G_{\rm ref}-G_a]+c_lH_a^{lab}+c_p N_a^{parts}+c_e E_a+c_w W_a .
$$

$c_g$=양품 한 개 부족의 가치(통화/개), $c_l$=인력비(통화/person-h), $c_p$=소모품 단가(통화/개), $N^{parts}$=사용량(개), $c_e$=전력비(통화/kWh), $E$=에너지(kWh), $W$=추가 재고체류량(개·h), $c_w$=재고비(통화/(개·h)). 실제 현장에는 제품별 단가·매출 상실 여부·재작업·서비스 수준을 추가한다. 이미 $c_g$에 생산중단 비용이 반영되었다면 동일 출구 부족을 또 청구하지 않는다. 유지보수 정책 비용항의 근거: Hoffman 등 위 링크 및 Thomas·Weiss(2021) https://doi.org/10.36001/ijphm.2021.v12i1.2883 . 구체 단가는 지역·설비별 측정 없이는 not found이다.

## 3. (c) 공개 수치, 단위, 전이 조건

### 3.1 미국 제조업 조사: 비계획 정지 감소와 비용 증가는 함께 가능

Douglas S. Thomas, Brian A. Weiss(2021), Maintenance Costs and Advanced Maintenance Techniques in Manufacturing Machinery: Survey and Analysis, International Journal of Prognostics and Health Management 12(1), https://doi.org/10.36001/ijphm.2021.v12i1.2883 ; NIST 공식 연구 페이지 https://www.nist.gov/publications/maintenance-costs-and-advanced-maintenance-techniques-manufacturing-machinery-survey ; 저자 공개본 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931612 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9890517/ .

| 비교 | 보고된 상대차 | 분모와 해석 | 전이 제약 |
|---|---:|---|---|
| 반응형 정비 비용 비중 상위 절반 대비 하위 절반 | 비계획 정지 52.7% 감소 | 두 집단의 비계획 정지 지표의 상대 감소; %p 아님 | 집단간 조사 비교, 인과효과 아님 |
| 같은 비교 | 결함 78.5% 감소 | 결함 지표 상대 감소 | 품질검사와 제품군 혼합에 유의 |
| 같은 비교 | 직접 정비비 지표 81.7% 증가 | 출하액 대비 정비 비용 상대차 | 추가비용이 있을 수 있음; 양품/h와 동일하지 않음 |
| 비교적 덜 반응형인 집단 중 예측정비 대 예방정비 우세 집단 비교 | 비계획 정지 18.5% 감소, 결함 87.3% 감소 | 집단 상대차 | 무작위 개입이 아니므로 현장별 효과를 보장하지 않음 |

모든 수치의 출처: 위 Thomas·Weiss(2021) 원문과 NIST 페이지. 표의 상대차를 제품 양품 수 또는 PM 시간당 손실로 변환할 수 있는 개별 대응 데이터: not found.

Thomas, Weiss의 별도 NIST 보고서(2020), NIST AMS 100-34, https://doi.org/10.6028/NIST.AMS.100-34 는 미국의 2016년 이산 제조업 범위에 대한 비계획 정지 관련 노동·자본·에너지 비용을 약 181억 달러(90% 구간 104억~278억 달러)로 추정한다. 이는 산업 총량의 화폐 비용 추정이고 라인당 개수/h, 정비에 의한 직접 기회손실 또는 PM의 인과효과가 아니다. 조사 범위는 NAICS 321–339에서 324–325를 제외한 이산 제조업이며 이 보고서의 집단 구분을 2021 논문 표에 혼용하지 않는다.

판정: 유지보수의 경제적 비용과 고장감소 사이에 실제 관측된 연관성은 있다. 동일한 정비가 TAKT의 특정 반도체 공정에서 얼마나 많은 양품을 잃거나 되찾는지의 직접 계수는 not found.

### 3.2 Nexperia 보정 모델: 공유 자원이 포화될 때 정책 효과 변화

M. Geurtsen, I. Adan, Z. Atan(2024), Journal of Manufacturing Systems 75, 174–193, https://doi.org/10.1016/j.jmsy.2024.06.003 ; 공개 논문 전문 https://research.tue.nl/files/333060664/1-s2.0-S0278612524001286-main.pdf . 아래는 논문의 Table 4·5에서 확인한 수치이며 실제 운전 이력으로 보정한 모델 및 모의실험이지 무작위 실제 공장 PM 정책 실험이 아니다.

| 항목 | 수치 | 조건·단위 |
|---|---:|---|
| 보정에 이용한 라인 수 / 라인당 설비 수 | 11 / 7 | Nexperia 생산환경 |
| 설비별 평균 생산속도 범위 | 25.57–26.66 | products/s, 해당 설비 평균들 |
| 설비별 평균 up time 범위 | 944.68–2001.08 | s, Table 4 |
| 설비별 평균 down time 범위 | 68.45–105.14 | s, Table 4; 모두 동일 고장모드의 순수 수리시간으로 간주 금지 |
| PM 시간 평균 / 표준편차 | 3544.72 / 601.43 | s; 약 0.985 / 0.167 h(3600으로 나눈 계산값) |
| 버퍼 용량 범위 | 9000–120000 | products |
| 시간기반 PM 간격 / 생산수 기반 기준 | 12 h / 1,150,000 products | 사례의 설정값 |
| 시뮬레이션 기간 / 반복 | 10년 / 50회 | 연구 모의실험 설정 |
| 휴리스틱 평가 간격 | 100 s | 정책 설정 |

출처: 위 논문 Table 4 및 실험설정. 해당 연구가 제공하는 평균치는 모형화된 특정 설비와 라인 조건에 해당한다. 마지막 설비 정비에 관한 사례의 데이터·설정을 다른 공정에 복제할 수 없다.

Table 5의 같은 한 개 정비 자원 제약에서 시간기반 정책 대비 제안 휴리스틱의 생산량 상대 변화:

| 라인 수 | 개선율 |
|---:|---:|
| 1–10 | +1.29%~+1.67% |
| 12 | +3.31% |
| 14 | +14.67% |
| 16 | +27.39% |
| 18 | +31.27% |
| 20 | +31.42% |

출처: 동일 논문 Table 5, https://research.tue.nl/files/333060664/1-s2.0-S0278612524001286-main.pdf . 분모는 같은 라인 수와 한 개 자원 조건의 시간기반 기준 생산량. 자원이 무제한인 시간기반 정책을 비교 분모로 바꾸면 한 개 자원 휴리스틱의 상대 변화는 14라인 +0.83%, 16라인 −1.39%, 18라인 −9.37%, 20라인 −18.14%이다. 따라서 기준정책과 인력 부하가 결과의 의미를 크게 바꾼다. 본문 표현과 Table 5의 16라인 결과가 일치하지 않는 부분은 표에 기재된 값을 우선했다.

이 수치로부터 31% 개선을 일반 공장 목표치로 설정하거나 양품 손실/PMh를 역산할 수 없다. 이유: 공유 자원 포화, 정비 일정 및 횟수의 변화, 특정 속도·버퍼 조건, 독립 양품검사 및 정책별 실제 PMh 대응자료 미확인. 수치의 전이 조건: 동일 제품 단위, 흐름구조, 버퍼 및 대기, 정비시간 분포, 교대·인력 제약, 고장 발생 모형을 독립적으로 보정해야 한다. 대응된 원자료의 직접 양품/h 계수: not found.

### 3.3 반도체 모델 입력 범위: SMT2020은 실측 계수가 아니다

Kopp, Hassoun, Kalir, Mönch(2020), Semiconductor Manufacturing Testbed 2020, IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531, https://doi.org/10.1109/TSM.2020.3001933 ; Hassoun, Kopp, Kalir, Mönch(2019), Winter Simulation Conference, https://www.informs-sim.org/wsc19papers/232.pdf .

WSC 원문은 설비군별 목표 정지 구성과 계획정비를 정의한 테스트베드의 모델 입력을 제시한다. 예시로 전체 정지시간 중 비계획 정지 비중은 lithography 50%, metrology 10% 수준, 고장간 시간의 지수분포 평균 1주 및 주간·월간·분기별 시간/카운터 기반 PM 설정을 사용한다. 출처: https://www.informs-sim.org/wsc19papers/232.pdf . 분모는 총 정지시간이지 달력시간이나 OEE가 아니며 실측 제조업 분포의 상·하한이 아니다. 이 값은 합성 시나리오 구축·감도분석에는 사용할 수 있지만 검증 기준 또는 범용 공정 계수로 쓸 수 없다.

### 3.4 무엇을 전이할 수 있는가

구조적 관계(흐름 보존, 상태시간 비중복, 자원 보존, 버퍼 완충, 동일 초기상태 비교)는 전이한다. 개수/h, 수명·수리 계수, 정비 영향도, 병목 순위, 경제 임계값은 현장별로 추정한다. 구체적으로 고장모드별 운전노출 h 또는 cycle, 우측검열 수명, 정비 전후 건강상태, 실제 작업과 대기 분포, PM/CM별 정비 성공 및 재고용량을 측정한다. 이 권고는 SEMI E10, NIST Weibull 정의, Liu 등, Geurtsen 등의 모델 가정에 근거한다. 출처: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://doi.org/10.1115/1.4005789 ; https://doi.org/10.1016/j.jmsy.2024.06.003 .

## 4. 재현 가능한 데이터 계약: 실제 관측과 개입을 분리

아래는 라이브러리에 제안하는 최소 기록 계약이다. 필드 이름은 설계 선택이며 표준 필드명을 그대로 사용한다는 뜻은 아니다.

| 레코드 | 필수 필드 | 목적 |
|---|---|---|
| equipment_state | line_id, tool_id, ts_start, ts_end, state, reason_codes, health_obs, available_at | 상태시간 재구성, 중복 검출 |
| maintenance_event | event_id, tool_id, fault_mode, PM_or_CM, request_ts, ready_ts, start_ts, finish_ts, qualified_ts, crew_ids, work_type, action_version, assigned_at | 라벨된 개입·설비 정지·인력시간 |
| crew_calendar | crew_id, skills, shift_start/end, reservation_ts, task_id | 공유 인력, 의사결정시 알려진 예약 |
| queue_event | buffer_id, ts, lot_id, product_type, qty_in/out, capacity, queue_after | 버퍼 보존과 대기시간 |
| production_event | unit_or_lot_id, route_step, tool_id, arrival/start/end/exit_ts, qty_in/out, scrap, rework | 최종 생산량과 공정 추적 |
| reference_quality | unit_id, method_id, reference_value, uncertainty, true_grade, measured_at, available_at, blind_group | 계측·검사 변경과 제품 참값 분리 |
| decision_event | ts, policy_version, snapshot_id, feasible_actions, chosen_action, known_features_hash, reason | 미래 데이터 누출 방지 |
| experiment | case_id, seed, initial_snapshot_hash, exogenous_stream_hash, horizon, denominator, calibration_split, holdout_split | 기준·후보의 재현 가능 비교 |

설계 근거: 상태·생산성 SEMI E10/E79 https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; 버퍼·정비자원 https://doi.org/10.1016/j.jmsy.2024.06.003 ; 독립 기준계측 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm .

제품 계보에는 lot 분할/병합을 기록하고 시간대·단위를 통일한다. 관측 발생시각과 데이터가 의사결정 시스템에 도착한 시각을 별도 보존한다. 검증식: 각 설비 주상태 시간합 T; 각 인력의 동시 활성 작업 수 ≤1; 각 버퍼의 전후 보존 오차 0(폐기·이송·단위변환을 명시한 뒤); 최종 제품 고유 ID 중복 0. 이는 위 제안 정의로부터 도출되는 구현 불변식이다.

## 5. (d) 공개 검증자료 조사

요구한 완전한 자료의 기준은 ① PM/CM의 라벨과 시간, ② 정책 또는 정비 개입의 시점, ③ 동일 라인의 시간별 산출량 및 독립 양품, ④ 공정 사이 WIP/큐 이벤트, ⑤ 가능하면 인력 점유 이력, ⑥ 재이용 조건이다. 자료별 확인 범위를 나누었다. 공개 다운로드 가능이라는 사실과 상업적 재배포 가능성을 동일시하지 않는다.

| 자료 / 공개 URL | 타임스탬프 정비 | 생산량/양품 | 큐/WIP | 접근 조건 및 활용 판정 |
|---|---|---|---|---|
| Ulster University / SMDH Data Science Team, Manufacturing Operations Dataset(2026-02-20), https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset ; 데이터 설명 https://mdep.smdh.uk/ko_KR/dataset/ulster-university--manufacturing-operations-dataset?activity_id=8858c407-df8c-4772-aea8-98f0c35d8f3f | 정지 시작·종료·설명 있음; PM/CM 명시 라벨 not found | product_cycle 및 주문 데이터 있음; 독립 기준 양품 not found | 공정 대기 직접 이력 not found | Other (Non-Commercial)으로 표시. 데이터 설명 기반, 원본 다운로드 미실행, 접속 오류 발생. 정지/생산 이벤트 결합 가능성 탐색용 |
| David, Monson, Soares Junior(2026), Industrial Production Time-Series Dataset from a Beverage Bottling Line, Zenodo https://zenodo.org/records/18146866 ; https://doi.org/10.5281/zenodo.18146866 | downtime 시작/종료 및 기간; PM/CM 개입 라벨과 인력 not found | 음료 충전 설비 시간/일별 생산량; 기준 양품 개수 not found | not found | CC BY 4.0로 표시. 공개 설명 및 색인 확인, 원본 미다운로드. 정지-생산량 정합 검증 후보 |
| Atzeni, Ramjattan, Figliè, Baldi, Mazzei(2023), Sensors 23(13), 6078, https://doi.org/10.3390/s23136078 ; https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset | Dataset B의 구간별 maintenance_time, support_time 있음; 정확 개입 이벤트와 PM/CM 구분 not found | Dataset A의 생산 개수 및 분 단위 시각; B에 대응된 개수 not found | not found | 연구·교육 목적 무료 이용 안내. 명시적 상업 재사용 권한 not found. 서로 다른 공장 A/B를 조인하면 안 됨 |
| SMT2020 테스트베드, Kopp 등(2020), https://doi.org/10.1109/TSM.2020.3001933 ; https://www.informs-sim.org/wsc19papers/232.pdf ; https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation ; 구현 후보 https://github.com/prosysscience/PySCFabSim-release | 합성 모델에서 기록 생성 가능 | 합성 생산/큐 생성 가능; 독립 실측 양품 아님 | 합성 | 공개 테스트베드라는 논문 설명 확인. 다운로드 페이지 이번 접근 실패, 해당 데이터 파일의 재배포 라이선스 전문 not found. 모델 검증용으로 분리 |
| St. Gallen 프로세스 로그, Seiger(2022), https://zenodo.org/records/7440490 ; Seiger, Franceschetti, Weber(2023), Future Internet 15(2), 77, https://doi.org/10.3390/fi15020077 | CPS 및 워크플로 시각; 라벨된 PM/CM not found | 생산 프로세스 이벤트; 독립 양품과 정책 개입 not found | 전 공정 큐 실측 not found | 저장소와 논문 접근 안내 확인. 파일별 재이용 조건 전문 not found. 이벤트 의미·시간 정합 검증에만 후보 |

### 5.1 SMDH 데이터의 세부 한계

데이터 사전 설명 기준 stoppage_all 10,891행, product_cycle 952,730행. stoppage_all에는 eventStartDate, eventEndDate, eventDurationMinutes 및 itemRoutingOperationId 등의 정보가 있어 생산 관련 테이블과 정지기록의 결합을 검토할 수 있다. product_cycle의 Date는 모든 제품의 정확한 공정 시작/종료 및 큐 상태를 보장하지 않는다. 사전에는 주문의 상당 부분(약 81%)이 open이고 정지 관련 결측(약 96%, 문서에서 0 취급 안내) 및 음수 기간의 문제가 나타난다. 결측을 곧 실제 정지 없음으로 가정하지 말고 민감도 분석을 한다. 출처: 위 SMDH 데이터 설명 URL. 수치들은 설명문 확인값이며 원본을 재계수하지 않았다. 실제 정비작업/양품/큐 조인 결과 및 인과 추정값은 not found.

### 5.2 음료 및 SME 자료의 세부 한계

Zenodo 18146866의 자료 설명에 따르면 생산기간은 2022년 7월~2023년 2월이며 충전 관련 생산량 및 정지시간을 시간·일 등 집계로 제공한다. 생산량이 갤런 또는 갤런/h로 표시되는 관측을 양품 개수로 바꾸려면 용기 규격·양품률이 추가로 필요하다. 정비별 양품/h나 전 공정 큐는 not found. 20초 원천 데이터의 완전한 공개 제공도 확인하지 못했다. 출처: https://zenodo.org/records/18146866 .

Atzeni 등의 SME 자료는 A의 9설비 약 7개월 생산기록과 B의 18설비 약 1년 기록 등 서로 다른 실측환경을 포함한다. B에는 구간별 정비시간과 지원시간 항목이 있고 A에는 생산 개수 관련 데이터가 있으나 동일 제품·설비의 정비-양품-큐 결합 이력은 아니다. 시간대/누락/초과시간 등 데이터 오류를 원문 설명에 따라 확인해야 한다. 출처: https://doi.org/10.3390/s23136078 ; https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset .

### 5.3 데이터 선택과 증거 판정

공개 자료는 부분 검증에 이용한다. (1) 정지기록의 시간합과 출구 산출량 정합에는 음료/SMDH; (2) 정비시간 계측과 구간별 집계에는 SME B; (3) 큐 보존·정책 비교·재현성에는 SMT2020 또는 자체 합성 데이터; (4) 진정한 정비 인과효과에는 같은 현장의 독립 계측과 정책 개입 기록이 필요하다. 서로 다른 공장의 자료를 합성한 데이터는 참값으로 사용하지 않는다. 세부 접근·다운로드 및 라이선스는 저장소에서 재확인해야 한다. 완전한 실측 결합 데이터 not found, 공장 정책의 독립 전향적 검증 not found.

## 6. (e) 재현 실험: 정비시간당 잃은 양품

### 6.1 사전 가설과 평가계약

가설 H1: 고장 정지시간이 줄어도 PM의 추가 양품 손실이 더 크면 최종 양품은 줄어든다. H2: 동일한 PM 작업을 다른 설비 정지 및 버퍼 기회에 맞추면 직접 손실을 줄일 수 있다. H3: 인력예약과 부하가 다르면 후보 우월성은 유지되지 않을 수 있다.

기준 정책 A는 현행 시간기반 PM, 준비된 공유 인력 조건에서 첫 가용시점에 시작. 후보 B는 관측된 하류 정지 또는 사전 정한 최종 착수기한에 시작. 대조군 no-PM은 시뮬레이션 내부 진단용. 현실에서 안전필수 PM을 하지 않는 실험을 실행하지 않는다.

이 비교방식은 기회정비 연구 https://doi.org/10.1115/1.2716713 ; https://doi.org/10.1016/j.jmsy.2017.08.005 ; 공유 자원 연구 https://doi.org/10.1016/j.jmsy.2024.06.003 에 근거한 본 보고서의 예제이다. 이하 숫자는 문헌 실측값이 아닌 **전부 명시된 합성 입력 또는 아래 코드 실행 결과**이다.

### 6.2 합성 실험의 모형·입력

두 직렬 설비 A(상류), B(하류 최종 출구). 틱 1 h, 구간 t=0,…,11, 총 12 h. 둘 다 정상 생산률 10개/h, 중간 버퍼 초기 10개, 용량 30개, 수요 무한, 상류 원료 무한. 모든 완료 제품이 참 양품이라는 합성 가정(실제 품질 검증은 아님). 틱 순서는 B가 직전 버퍼에서 소비하고 A가 남은 공간을 채우는 방식이다.

A의 2 h 비선점 PM이 완료되면 해당 합성 시나리오에서 t=7,8,9의 3 h 고장 정지를 피한다. 완료하지 않으면 고장 발생. PM은 하나의 공유 기술자를 두 틱 점유한다. 훈련 케이스에는 다른 작업 예약 없음. held-out에는 외부 예약이 있는 틱을 PM에 배정할 수 없다. 이 예약은 정책이 결정시점에 아는 캘린더다. A의 고장수리 인력은 이 축소 예제에서는 명시적으로 배정하지 않고 고장 지속시간을 고정했다. 실제 CM까지 공유 인력을 모델링하는 검증에는 부족하다는 한계가 있다.

| 설정 | 기준/개발 케이스 | held-out 케이스 |
|---|---|---|
| B의 외생 정지 | t=4,5 | t=2,3 |
| 공유 기술자 사전 예약 | 없음 | t=2,3 |
| PM 기준 정책 | t≥1이고 2 h 자원 확보 시 첫 실행 | 동일 |
| PM 후보 정책 | t≥1이고 현재 B 정지 또는 t≥4, 2 h 자원 확보 시 첫 실행 | 동일 규칙 고정, 재튜닝 안 함 |

후보는 현재 B가 정지했는지만 알며 그 정지가 앞으로 2시간 지속된다는 예언을 받지 않는다. t≥4는 합성 설계의 기한으로 정한 값이다. 이 기한을 산업 현장에 그대로 전이하지 않는다.

### 6.3 실행 코드(Python 3, 외부 패키지 없음)

다음 코드로 시간별 큐와 산출량, PM 시작 및 기간, 고장정지를 재현한다. 개발 및 held-out 모두 실행하여 아래 결과를 계산했다.

~~~python
def sim(q, bd, busy, mode):
    G = 0
    rem = 0
    done = False
    pmh = 0
    started = None
    trace = []
    for t in range(12):
        if mode in ('fixed', 'opp') and started is None and t >= 1:
            want = (t >= 1 if mode == 'fixed'
                    else (t in bd or t >= 4))
            free = all(j not in busy for j in (t, t+1))
            if want and free and t+2 <= 12:
                started, rem = t, 2
        pm = rem > 0
        fail = (mode != 'ideal' and t in range(7,10) and not done)
        x2 = min(10, q) if t not in bd else 0
        x1 = min(10, 30-(q-x2)) if not pm and not fail else 0
        q += x1-x2
        G += x2
        if pm:
            pmh += 1
            rem -= 1
            done = rem == 0
        assert 0 <= q <= 30
        trace.append((t, x1, x2, q, pm, fail))
    return G, q, pmh, started, trace

cases = {
    'development': ({4,5}, set()),
    'heldout': ({2,3}, {2,3}),
}
expected = {
    'development': {'ideal':(100,30,0,None),
                    'none':(90,10,0,None),
                    'fixed':(80,30,2,1),
                    'opp':(100,10,2,4)},
    'heldout': {'ideal':(100,30,0,None),
                'none':(90,10,0,None),
                'fixed':(100,10,2,4),
                'opp':(100,10,2,4)},
}
for case, (bd, busy) in cases.items():
    print(case)
    results = {m:sim(10,bd,busy,m)
               for m in ('ideal','none','fixed','opp')}
    g0 = results['none'][0]
    gi = results['ideal'][0]
    for m, (g,q,h,start,trace) in results.items():
        assert (g,q,h,start) == expected[case][m]
        f = sum(row[-1] for row in trace)
        gross = (gi-g)/h if h else None
        net = (g0-g)/h if h else None
        print(m,g,q,h,start,f,gross,net)
        print('t,x1,x2,q,pm,fail',trace)
~~~

코드의 ideal은 대상 A 고장과 PM을 모두 끄고 B의 정지는 보존한다. fixed/opp에서는 PM이 고장시각 이전에 완료되므로 고장을 별도로 끈 PM 실행 $G_{10}$과 $G_{11}$이 이 사례에서는 같다. 따라서 코드의 gross=(ideal−g)/h가 제2.6절의 직접 손실과 일치한다. 일반 시나리오에서 고장 예방이 불완전하면 별도 $G_{10}$ 실행이 필요하다. 코드의 trace는 틱 t, 상류 완료 x1, 최종 완료 x2, 틱 종료 큐 q, PM 플래그, A 고장 플래그이다.

### 6.4 실행 결과와 해석

| 케이스 | 정책 | 최종 양품 G (개) | A 고장 정지 (h) | PM (machine-h) | PM 시작 t | 종료 WIP (개) | 직접 손실 (개/PMh) | 순손실 (개/PMh) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 개발 | ideal | 100 | 0 | 0 | — | 30 | NA | NA |
| 개발 | no-PM | 90 | 3 | 0 | — | 10 | NA | NA |
| 개발 | 기준 fixed | 80 | 0 | 2 | 1 | 30 | 10 | +5 |
| 개발 | 후보 opp | 100 | 0 | 2 | 4 | 10 | 0 | −5 |
| held-out | ideal | 100 | 0 | 0 | — | 30 | NA | NA |
| held-out | no-PM | 90 | 3 | 0 | — | 10 | NA | NA |
| held-out | 기준 fixed | 100 | 0 | 2 | 4 | 10 | 0 | −5 |
| held-out | 후보 opp | 100 | 0 | 2 | 4 | 10 | 0 | −5 |

출처: 바로 위 명시된 합성 Python 코드와 입력. 외부 실측 결과가 아니다. NA는 PM 분모가 0으로 정의할 수 없음을 뜻한다.

개발 케이스에서 고장 때문에 잃는 양품은 이상적 참조 100−90=10개다. 기준 PM은 고장을 3 h에서 0 h로 줄였지만 직접 손실은 100−80=20개다. 순손실은 20−10=10개, 즉 5개/PMh이다. 고장감소에도 양품이 감소하는 반례다.

기회정비 후보는 동일 2 PMh와 고장 정지 0 h에서 최종 양품 100개를 낸다. 기준 대비 +20개, 공통 PM 노출당 +10개/PMh다. 증분 PM 시간이 0이라 증분 정비시간당 효과는 정의되지 않는다. held-out에서 사전 예약 때문에 기준 정책도 t=4에 시작하여 후보와 동률이다. 후보가 항상 우월하다는 주장은 이 합성 held-out 결과만으로도 지지되지 않는다.

중요한 한계: 개발 케이스의 ideal 및 fixed는 종료 WIP 30개, opp는 10개로 다르다. 따라서 후보의 단기 출구 개선은 기간 밖의 완전한 경제적 이득과 동일하지 않다. 연장 회복구간, 동일 초기·종료 WIP 조건 또는 사전에 정한 WIP 보정과 함께 판정해야 한다. 이 보고서는 12 h 출구 양품 지표를 그대로 보고하며 임의의 WIP 환산계수를 넣지 않았다. 예제에는 제품 불량, 수리 인력 대기, 여러 고장 모드의 상호작용, 확률적 고장, 비용, 표준오차가 없다. 검증된 것은 코드의 작동 및 개념적 반례뿐이다.

### 6.5 실측 및 독립 held-out 검증 계획

실제 현장/시뮬레이터 평가에서는 다음을 사전 등록한다.

1. 개발구간에서만 수명·정비·생산·품질모형을 보정. 원시 데이터의 시간적 순서와 서로 다른 라인/제품을 이용하여 완전히 분리된 held-out을 봉인한다.
2. 기준은 현재 가동 중인 정책이며 후보는 기회정비와 공유 인력 배정까지 포함. 단순 시간기반 대조도 추가할 수 있지만 실제 기준과 혼동하지 않는다.
3. 같은 초기 WIP, 공급·수요, 외생 환경 및 짝 시드를 사용하되 정비가 고장위험을 바꾸면 실제 고장시각을 강제로 일치시키지 않는다. 난수는 제품 ID/설비/고장모드/노출 구간처럼 안정된 키를 사용해 공유한다.
4. G, $H_{PM}^{mach}$, $H_{PM}^{lab}$, CM 시간, 고장 정지, 수리 대기, WIP 이력, 종료 미완료량, 서비스 수준, 참 양품률 및 검사판정 오류를 모두 저장한다. 양품 판정은 고정된 독립 기준을 사용한다.
5. 동일한 운영기한의 산출량과 회복 후 산출량을 별도 보고한다. 모델이 실제 평가 대상인 공장의 유지보수 조치를 재현하는지, 시간축·단위·설비와 품질 결과를 독립적으로 대조한다.
6. 인과적 실제 효과는 가능한 경우 안전하고 이미 승인된 PM 기회 안에서 무작위 또는 사전계획된 교차/단계적 정책 개입을 수행해 비교한다. 관찰자료만 있다면 정비를 부르는 건강 악화와 부하 차이 때문에 선택편향이 발생할 수 있다는 가정을 명시하고 인과판정을 유보한다.

공통난수의 비교 방법 근거: Glasserman, Yao(1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 검증과 타당화 구분: Sargent(2013), Verification and Validation of Simulation Models, Journal of Simulation 7, 12–24, https://doi.org/10.1057/jos.2012.20 . 정비·생산효과의 모델 근거: https://doi.org/10.1016/j.jmsy.2024.06.003 ; 기준 계측: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm .

독립인 시드 짝 s에 대해 $d_s=G_{B,s}-G_{A,s}$, n=짝 수, $\bar d=n^{-1}\sum_s d_s$, $s_d^2=(n-1)^{-1}\sum_s(d_s-\bar d)^2$. 평균 차의 t 근사 신뢰구간은 $\bar d\pm t_{n-1,1-\alpha/2}s_d/\sqrt n$ (단위 개). n은 원하는 오차폭과 사전 분산 추정으로 정하고 하나의 산업 공통 n은 not found. 정비시간당 손실을 평가할 경우 시드 짝을 단위로 재표본화하여 분자·분모를 같이 재계산한다. CRN에서 $\operatorname{Var}(G_B-G_A)=\operatorname{Var}(G_B)+\operatorname{Var}(G_A)-2\operatorname{Cov}(G_B,G_A)$; 공분산이 양수일 때 분산 감소한다. 결과를 보고 난 뒤 임계값을 고치지 않는다. 이 수식은 표준적인 짝 비교의 유도식이며 CRN의 성립 조건은 위 Glasserman·Yao 문헌 참조.

### 6.6 반증 및 채택/보류 조건

아래 판정 기준은 연구 설계 제안이지 실증된 산업 임계값이 아니다. 실측 허용오차와 비열등 한계는 해당 공장의 목적·독립 계측불확도로 실험 전에 승인받는다. 일반적인 수치 한계는 not found.

| 결과 | 판정 |
|---|---|
| 후보가 고장 정지를 줄이지만 held-out의 G 또는 종료 WIP를 보정한 출구성과가 허용한계보다 낮음 | 생산능력 개선 가설 기각; 고장 감소 효과만 별도 인정 |
| 독립 실측과 모형의 PM 추가 양품손실 차이가 사전 예측구간/허용오차를 반복적으로 벗어남 | 손실 모형 불채택, 버퍼·수리·품질·기회창 재식별 |
| 겹친 정지를 두 번 청구하거나 버퍼/인력 보존 위반 | 물리/회계 검증 실패, 통계 성과와 무관하게 실행 무효 |
| 기준검사에서는 양품 개선이 없고 통상 검사에서만 개선 | 제품 개선 가설 기각; 검사오류 변화로 분류 |
| 같은 시간 분모와 자원 제약에서 held-out 후보의 짝 차이 신뢰구간이 사전 지정 개선 한계를 넘고 품질·안전·서비스 조건 충족 | 해당 조건부 후보 채택 가능 |
| 신뢰구간이 경계를 포함, 독립 양품/큐 자료가 없음, 또는 개발 사례만 성공 | 보류; 실패와 증거 부족을 구분 |

현재 본 보고서가 실제로 수행한 것은 합성 개발 및 합성 held-out 비교이다. 공개 실측 데이터에서 재현한 독립 정비 정책의 양품 손실률: not found. 그러므로 실측 타당화 완료 판정은 하지 않는다.

## 7. 채택 수준 및 연구 라이브러리 권고

가장 작은 구현은 기존 생산 시뮬레이션에서 상태시간, 실제 정비자원 및 최종 양품을 계측하고 동일 스냅샷의 두 정책을 비교하는 것이다. 이후 기회창, 고장위험, 공유 인력, 동시 정지 상호작용을 단계적으로 넣는다. 설비의 물리적 정상복귀와 라인 출구 경제성 판정을 서로 독립된 결과로 보존하는 것이 핵심이다.

본 조사에서 직접 확인한 논문은 정비·생산능력 사이의 조건부 관계를 지지하지만, 완전한 공개 실측 결합자료, 반도체 모든 공정에 통용되는 양품 손실/정비시간 계수, 보편적인 최적 정비 우선순위는 not found. 표준 전문 접근 제한과 일부 PDF 이미지/데이터 페이지 접근 실패가 있었으므로 본 보고서의 구현식을 표준 준수 인증으로 해석하지 않는다.

### 최종 권고–근거 URL 대응표

| ID | 라이브러리 권고 | 판정/필요한 추가 검증 | 출처 URL |
|---|---|---|---|
| R01 | 설비 상태시간, PM/CM, 고장·대기·재가동을 분리 기록 | 표준 기반; 공장별 상태 매핑 검증 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| R02 | OEE와 달력기간당 최종 양품을 별도 저장, 비교 분모 고정 | 표준 기반 지표 + 평가 설계 | https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen ; https://standards.iteh.ai/catalog/standards/iso/8a9efc01-6c74-42a2-ad8f-ec19e84b48f0/iso-22400-2-2014 |
| R03 | 참 양품 및 통상 검사 결과를 분리, 기준검사 고정, R&R | 공인 계측 방법 기반; 실제 기준 품질 확보 필요 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process |
| R04 | 유한 버퍼·기회창을 이용하는 PM 후보 평가 | 제한된 모델과 사례에서 지지; 기회창 수치 현장 보정 | https://doi.org/10.1115/1.2716713 ; https://doi.org/10.1016/j.eswa.2013.01.016 ; https://doi.org/10.1016/j.cirp.2015.04.127 ; https://doi.org/10.1016/j.jmsy.2017.08.005 |
| R05 | 수명모형·PM 성공/불완전 복구를 고장모드별 독립 추정 | Weibull 식 확립; 복구계수는 제안, 공통값 not found | https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=926343 |
| R06 | 공유 정비 인력, 숙련·교대·대기·선점 제약 모델링 | 모델과 실제자료 보정 연구 지지 | https://doi.org/10.1016/j.jmsy.2013.11.001 ; https://doi.org/10.1080/00207540802555769 ; https://doi.org/10.1016/j.jmsy.2024.06.003 |
| R07 | 고정 병목 우선 규칙 대신 시각별 병목 및 출구 한계효과 | 조건부; 항상 우선이라는 보편규칙 기각 | https://doi.org/10.1016/j.jmsy.2013.11.001 ; https://keio.elsevierpure.com/en/publications/shifting-bottleneck-detection/ ; https://doi.org/10.1299/jsmec.46.73 |
| R08 | 동시 정지 합집합·버퍼 과도응답·상호작용 손실 계산 | 직렬/병렬 정지손실 연구 기반; 배분은 별도 설계 | https://doi.org/10.1115/1.4005789 ; https://doi.org/10.1109/TASE.2015.2443111 ; https://doi.org/10.1016/j.jmsy.2017.08.005 |
| R09 | 네 갈래 반사실로 직접 PM 손실과 고장 회피 편익 분리; lost good units/PMh 및 절대 G,H 보고 | 본 보고서 제안, 합성 검증 완료·실측 타당화 not found | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=926343 ; https://doi.org/10.1115/1.4005789 ; https://doi.org/10.36001/ijphm.2021.v12i1.2883 |
| R10 | 조사·보정 모델의 수치를 감도분석에만 사용하고 공통계수로 고정하지 않음 | 실제 관측 연관성과 모의실험 분리 | https://doi.org/10.36001/ijphm.2021.v12i1.2883 ; https://doi.org/10.6028/NIST.AMS.100-34 ; https://research.tue.nl/files/333060664/1-s2.0-S0278612524001286-main.pdf ; https://www.informs-sim.org/wsc19papers/232.pdf |
| R11 | 공개 실측 부분자료를 정지·생산·정비시간의 각각의 검증에 사용, 이종 공장 조인 금지 | 완전한 결합자료 not found, 라이선스 재확인 필요 | https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset ; https://mdep.smdh.uk/ko_KR/dataset/ulster-university--manufacturing-operations-dataset?activity_id=8858c407-df8c-4772-aea8-98f0c35d8f3f ; https://doi.org/10.5281/zenodo.18146866 ; https://doi.org/10.3390/s23136078 ; https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset |
| R12 | SMT2020 및 합성 trace는 구현 검증에만 사용, 실측 타당화와 구별 | 공개 모델 연구 기반; 독립 실측 효과 not found | https://doi.org/10.1109/TSM.2020.3001933 ; https://www.informs-sim.org/wsc19papers/232.pdf ; https://github.com/prosysscience/PySCFabSim-release ; https://doi.org/10.1057/jos.2012.20 |
| R13 | 봉인된 held-out, 짝 시드, 고장노출 기반 공통난수, 독립 기준 양품, 반증 기준 | 비교 실험 설계; 공장 실측 재검증 필요 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1057/jos.2012.20 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
