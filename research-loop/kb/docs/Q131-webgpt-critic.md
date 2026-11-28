---
id: Q131-webgpt-critic
question_id: Q131
domain: logistics
source: webgpt-critic
title: MMOG/LE 의 용량 계획 · 위기 관리 문항과 보고된 효과의 근거 수준
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q131 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# MMOG/LE의 용량·위기관리 요구와 절감 효과에 대한 반증 검토 — TAKT에서 무엇을 실패로 간주할 것인가

조사일: 2026-11-29. 대상: AIAG/Odette MMOG/LE V6, 자동차 인바운드 물류 및 관련 용량·회복력 모델. 일반 채팅과 웹 검색만 사용. 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q131/webgpt.md (읽은 blob SHA be2ab7f3ffc82c54e819ee43fe37188faccd8a0a)를 먼저 열람했다. 그 보고서의 조항 목록, LG11 산식, KPI 정의, 긍정적 사례, 2×2 실험은 반복하지 않고 필요한 부분만 전제로 사용한다. 이번 보고서는 새 반대 사례, 무효 결과, 경계조건과 반증 방법을 추가한다.

## 0. 결론: 절차 적합성과 경제적 효능을 분리하라

**MMOG/LE의 용량 확인과 위기관리 절차는 유지하되, 평가 A등급이 실제 위기에 대한 면역을 뜻하거나 85% 긴급운송비 감소와 60% 재고 감소를 보장한다는 해석은 기각한다.** 직접적인 반대 사례가 있다. 2026년 Zarbakhshnia, Karimi & Govindan 연구에서 팬데믹 전에 A등급이던 자동차 부품업체가 팬데믹 중 C등급이 되었다. 이는 적합성의 시간·환경 의존성을 보여주지만, MMOG/LE를 도입하지 않았더라면 그 업체의 성과가 더 좋았으리라는 인과적 증거는 아니다. https://doi.org/10.1007/s13132-026-03457-x

| 반증 대상 | 판정 | 직접 근거 |
|---|---|---|
| A등급이면 실제 위기에도 공급능력이 보장된다 | 반례 존재. 위기 전 A→위기 중 C | Zarbakhshnia et al., 2026, Journal of the Knowledge Economy, https://link.springer.com/article/10.1007/s13132-026-03457-x |
| 재고를 줄이면 어느 산업에서도 경제 성과가 향상된다 | 보편 명제는 성립하지 않음. 54개 산업 중 18개에서 유의한 관계 미검출, 일부 비선형 관계 | Eroglu & Hofer, 2011, Journal of Operations Management, https://doi.org/10.1016/j.jom.2010.05.002 |
| 수요 일정이 짧은 기간일수록 안정적이다 | 자동차 실거래 일정에서 반대 패턴 관측 | Gruchmann & Neukirchen, 2019, IFAC-PapersOnLine, https://doi.org/10.1016/j.ifacol.2019.11.372 |
| 위기에서 재고 감축과 민첩성 향상은 항상 양립한다 | 조건부. 장기 원자재 버퍼 증가와 단기 유연성 증가가 관측됨. | Durach et al., 2023, Production and Operations Management, https://doi.org/10.1111/poms.13935 |
| 긴급운송비 85%, 재고 60%를 시뮬레이터 목표로 정할 수 있다 | 불가. 해당 숫자를 입증하는 독립 대조군·원장·재현 연구 not found | AIAG의 원 주장 https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| 일반 보고서의 권고 정책이 TAKT에서 반드시 이긴다 | 미검증. 정보 오차, 실행 지연, 공통원인 중단, 말기 원장 절단에 의해 역전 가능 | 아래 수학적 반례와 사전 등록 실험; 프로젝트 제공 장부 정의 |

표기: [규범]은 공식 요구, [직접 관찰]은 MMOG를 직접 측정한 자료, [간접 관찰]은 연관된 실증, [정리/모형]은 가정이 있는 수학적 결과, [도출/제안]은 이 보고서의 반례 및 실험 설계, [미확인]은 not found. 부정적 관찰과 효과 부재의 증명은 다르며, 통계적 비유의는 무효과 증명이 아니다.

## 1. (a) 무엇을 평가하는가 — 규범의 숨은 전제

### 1.1 요구사항의 실패 조건

[규범] AIAG/Odette V6(2023.03) 공식 V5/V6 대조표의 3.2.2.1 및 3.2.2.2는 수요 일정 수신 시 자원 적정성 검토 및 고객과의 용량 제한 공유, 제품 생애주기의 용량 관리 등을 요구하는 F3 항목이다. 2.5.1.1~3과 2.5.2.1~2는 위기 대응 책임·연속성·고객/공급자 통보·복구 확인·사후 학습과 관련된 F2 항목이다. 1.7의 별도 비상계획·시험 요구도 함께 읽어야 한다. 출처: AIAG/Odette, Compare V5/V6, pp. 3, 5–6, https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf . 공식 소개 및 점수 구조: https://www.odette.org/mmognp/mmog_introduction_v6.pdf

[도출/제안] 각 요구의 충족 기록이 아래의 현실 전제를 자동 입증하지는 않는다. 따라서 요건별로 반례를 주입한다.

| 요구의 적용 | 숨은 전제 | 반증 시험 |
|---|---|---|
| 3.2: 예상 수요 대비 용량 확인 | 일정 버전이 실제 수요에 근접한다 | 공급사가 관측한 예측은 정상이나 실제 콜오프가 막판에 변경 |
| 3.2: 자원 부족 통보 | 공급자가 부족을 숨기지 않으며 통보가 제시간에 도달한다 | 무응답, 오래된 능력표, 승인 지연, 과거 정보 재전송 |
| 2.5: 대체 대응 | 대체품 공급/도크/차량이 서로 독립이고 실제 예약·품질 승인이 가능하다 | 서로 다른 두 공급자가 하나의 하위 부품, 도로 또는 도크를 공유 |
| 2.5: 복구 확인 | 첫 재가동이 정상 생산능력을 의미한다 | 일부 공정만 재개, 재작업률 증가, 단계적 램프업 및 밀린 주문 |
| 1.7: 비상계획의 유효성 시험 | 사전에 시험한 사고가 실전의 결합 사고를 대표한다 | 훈련에 없던 복합 사건, 복구 ETA 재변경 |
| 전체 등급 | 높은 체크리스트 점수가 경제 성과의 충분통계량이다 | 문서·점수는 개선되지만 실제 배차·공급은 불변 |

이는 규범 자체의 잘못을 증명하는 것이 아니라 해당 규범을 자동 정책 또는 성능 증명으로 오인할 때 생기는 실패를 명시한 것이다. 참고로 ZF는 실제 공급자 평가에 V6 Basic과 자체평가 제출을 지정한다. 고객별 프로파일 요구는 다를 수 있으므로 Basic, Full, 내부 OEM 시험 점수를 임의로 같은 척도로 비교하지 않는다. ZF 공급자 지침: https://www.zf.com/site/supplierboard/en/shipping_requirements/mmog__le/mmog_le.html

### 1.2 정보 집합을 명시하지 않으면 용량 계획 효과가 부풀려진다

[제안] 시각 t(틱)의 정책 입력을 다음으로 제한한다.

$$
\mathcal F_t=\sigma\{x_j:\operatorname{observedAt}(x_j)\le t,\ \operatorname{validFrom}(x_j)\le t\}
$$

x_j는 발주 버전, 계약용량, 설비·재고 보고, 차량 상태, 장애 통보, 예상 복구시각 등 사건 또는 문서이다. 이미 수신한 미래 수요 일정은 데이터 자체의 유효 버전이 현재라면 예측 정보로 허용한다. 실제 미래 수요·장애·회복과 구분한다. 결정 a_t = π( F_t )는 출발·보류·예약·재고 보충·대체 자원 요청·경보 등이다. 외생 사건 발생 t_e, 수신 t_o, 결정 t_d, 승인 t_a, 물리 도착/효과 t_f는 각각 다른 틱이다. 모든 시각의 차이는 30초/틱으로 환산한다.

$$
L_{\rm action}=t_f-t_e=(t_o-t_e)+(t_d-t_o)+(t_a-t_d)+(t_f-t_a).
$$

각 항은 관측, 판단, 승인, 실행 지연이다(틱). 경보 적중률이 높아도 실제 효과가 부족 시작 이후라면 정지를 피하지 못할 수 있다. 예측 기반의 선제 조치는 사건 발생 전에도 가능하므로 별도 유형으로 기록한다. BCP 문서 자체가 승인 지연을 0으로 만드는 것은 아니다. 이 식은 본 보고서의 지연 분해이며 MMOG 공식 지표가 아니다. 설계 근거: 실제 자동차 일정의 불안정성 https://doi.org/10.1108/IJOPM-12-2022-0806 ; 실제 생산 재개 전망과 물리적 운송 시간 https://pressroom.toyota.com/toyota-timeline-restoring-normal-production-april-2011/

[반증] 같은 t까지 완전히 동일한 관측을 가진 두 외생 테이프를 만들고 이후 고장·복구만 다르게 한다. 결정 정책의 자체 난수도 고정했는데 t까지 행동이 달라지면 미래 정보 누출이다. 오라클은 상한 진단으로만 별도 실행한다. 정보 연계 효과를 실험할 때도 관측 정확도와 물리적 행동 집합을 동시에 바꾸면 효과를 분리하지 못한다.

## 2. (c) 새로운 직접 증거: MMOG/LE가 위기에서 실패하거나 효능 검증이 제한된 사례

### 2.1 팬데믹 전후 A→C: 기존 Q131에 없는 직접적인 부정 사례

Navid Zarbakhshnia, Amin Karimi, Kannan Govindan (2026), *Barrier Analysis for Supply Chain Coordination in Auto-Parts Manufacturing During Pandemic Disruption*, Journal of the Knowledge Economy, 2026-09-12 온라인 공개. 이란의 익명 자동차 부품사를 팬데믹 전과 2020년 팬데믹 상황에서 평가하고 장애 요인을 fuzzy Best-Worst Method로 우선순위화했다. 공개 출판사 검색 색인의 결과 절 및 Tables 3–5 관련 설명을 확인했다.

| 지표 | 전 | 위기 중 | 변화 |
|---|---:|---:|---:|
| 평가 총점 | 332 | 301 | −31점 |
| 전체 충족률(저자의 반올림) | 약 95% | 86% | 약 −9%p |
| 등급 | A | C | 악화 |
| 용량 및 생산계획 기준 충족률 | 전부 충족 | 80% | −20%p |

저자들은 pull 생산 수행 곤란, 고객·공급자 간 연락 장애, 교체부품 조달 지연과 공급업체 능력 감소를 보고했다. 이는 평시 점검에서 나타나지 않았던 실제 실행 문제다. 출처: https://link.springer.com/article/10.1007/s13132-026-03457-x (https://doi.org/10.1007/s13132-026-03457-x).

[제약] 익명 기업 한 곳의 관찰 사례이며, 저자도 팬데믹 단독 원인이라는 해석을 경계한다. 2020년 평가를 2023년 발행 V6의 신규 2.5 조항 시험으로 간주할 수 없다. 실제 정지 시간·premium freight 비용·재고 원장, 동일 충격을 받은 MMOG 미도입 기업과의 차이, 전체 조항별 원자료의 재분석은 not found. 출판사 본문 직접 열기에서 캐시 오류가 발생하여 검색 색인에 실린 원문 결과 및 초록까지만 확인했고 표의 원본 셀 전체는 독립 대조하지 못했다. 따라서 이 사례의 핵심 결론은 '과거 높은 점수가 미래 상황의 실행 가능성을 보장하지 않는다'이지 'MMOG 도입이 위기를 악화시켰다'가 아니다.

TAKT에서의 반증: 정상 시나리오에 대해 조항 매핑이 통과한 정책을 고정하고, 관측 단절·자원 감축·대체 부품 미승인을 동시에 발생시킨다. 그 상태에서도 과거 용량표와 문서 적합 상태가 그대로 녹색이라면 상태 재평가 실패로 판정한다.

### 2.2 독립 효과 대신 평가도구 내부 점수를 평가하는 순환

Vincent F. Yu, Meng Qiu, Jatinder N. D. Gupta (2022), *Improving supplier capability through training: Evidence from the Chinese Automobile Industry*, Computers & Industrial Engineering 163, 107825. 중국 OEM의 공급자 교육 설계에 MMOG/LE를 이용하고, 교육 후 구매부서의 역량 인식 및 시험점수·합격률 개선을 보고했다. 해당 OEM의 시험은 100점 척도에서 최소 80점을 역량 판정 기준으로 사용했다. 출처: https://doi.org/10.1016/j.cie.2021.107825 ; 출판사 초록 및 공개 절 https://www.sciencedirect.com/science/article/pii/S0360835221007294

[비판] 연구의 긍정적인 결과를 부정할 이유는 없다. 그러나 훈련에 사용한 평가 프레임으로 다시 훈련 효과를 측정하면 도구에 대한 숙련도와 실제 물류 성과를 구별해야 한다. 독립 정지·PF·재고 비용 효과량과 시험 점수 변화의 상관, 정식 V6 등급으로 변환하는 방법, 동일 조건 무교육 대조군을 통한 두 경제 지표의 인과 검증: not found. 본문 전체는 403으로 열람 제한. 80점은 이 연구 사례의 시험 기준이지 V6 A등급의 일반 기준으로 쓰지 않는다.

기존 보고서의 Peinado & Graeml (2012), REAd 18(3), 607–630, https://doi.org/10.1590/S1413-23112012000300002 에서 저자들은 자발 응답 표본의 대표성 문제뿐 아니라 연구진이 브라질 업계에 MMOG를 확산하는 역할을 맡았기 때문에 응답자가 연구진이 기대하는 대답을 할 가능성도 명시했다. 이 점은 교육·감사 점수뿐 아니라 설문 만족도까지 독립 경제 성과로 사용하지 말아야 할 이유다. 실제 편향 크기: not found.

### 2.3 85%, 60% 수치가 남기는 검증 공백

[확립] AIAG가 공식 페이지에서 해당 수치를 제시한다. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline . 기존 일반 보고서는 AIAG 발표의 Gates 및 ERP 공급사 사례를 추적했으므로 재서술하지 않는다.

[도출] 다음은 해당 수치에서 논리적으로 추론할 수 없는 내용이다.

| 추론하고 싶은 것 | 필요한 자료 | 이번 조사 |
|---|---|---|
| 평균/중앙값 85% PF 절감 | 모든 도입 업체의 표본과 가중치, 분모, 기간 | not found |
| MMOG만의 증분 효과 | ERP/EDI, 수요, 유가, 계약, 자원 변화가 통제된 반사실 | not found |
| 재고 및 PF의 동시 감소 | 동일 사업장·동일 기간의 두 KPI 쌍과 서비스 지표 | 대표적 공개 쌍 자료 not found |
| V6 3.2/2.5 고립 효과 | 조항별 도입 시점, 개입군·대조군 및 비용 원장 | not found |
| 실패한 도입까지 포함한 분포 | 미응답·탈락·실패 기업의 모집틀과 효과 | not found |
| 해당 효과의 독립 재현 또는 직접 반증 논문 | 동일 개입, 동일 KPI의 독립 재분석 | not found |
| 다섯 TAKT 판의 실제 고객사 측정치 | 공장별 원장과 감사 이력, 가격, 정책 변경 | not found |

원 주장의 수치가 틀렸다고 결론 내리는 것이 아니다. 최대 또는 선정 사례의 보고값으로는 일반화된 기대값·확률분포·하한을 결정할 수 없다. 이 표는 공개 자료로 확인된 식별 가능성의 평가다.

[방법 제안: 외부 관찰에서 필요한 인과량] Y는 동일 통화·노출 기간·범위로 측정한 PF 또는 재고 지표, M은 실제 도입 여부, Y(1), Y(0)는 잠재 결과다.

$$
ATT=E[Y(1)-Y(0)\mid M=1].
$$

같은 업체의 도입 전후 차이는 ATT 자체가 아니다. 가능한 최소 준실험은 비교군까지 같은 기간에 측정하는 차분의 차분이다.

$$
\widehat{\tau}_{DID}=(\bar Y_{1,post}-\bar Y_{1,pre})-(\bar Y_{0,post}-\bar Y_{0,pre}).
$$

1/0은 도입/비교군, pre/post는 도입 전후. 평행 추세, 측정의 일관성, 구성 변화 및 업체 간 영향에 대한 별도 가정이 필요하다. 자동차 네트워크에서 대조 공급사까지 동일 OEM 정책의 영향을 받을 수 있으므로 비교군 독립성도 조사해야 한다. 네트워크 간 충격 전파의 실증 근거: Carvalho et al., 2021, QJE, https://doi.org/10.1093/qje/qjaa044 . 직접 MMOG 원자료가 없어 DID를 산출하지 않았다.

합성 예시: 같은 기간 PF가 도입 사업장 100→15, 비교 사업장 100→10이라면 도입 사업장 전후 감소는 85%이지만 DID는 +5 비용단위이다. 전후 개선이 크다는 사실과 개입의 상대 성과가 나쁘다는 사실은 동시에 참일 수 있다. 실제 AIAG 사례를 재계산한 값은 아니다.

## 3. (b) 용량 계산과 예측이 실패하는 경계

### 3.1 총량 충분, 납기 불가능

[규범/방법] LG11의 생산능력 계산은 일정 기간 가동시간, 사이클, 효율 및 할당을 이용한다. 이는 용량 확인을 위한 자료이며 도착 가능한 시간과 전체 BOM이 충족되는 일정을 대신하지 않는다. Odette, 2014, LG11 Production Capacity Assessment Tool Guidelines: https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf .

[도출] 단일 품목·단일 병목에서 납기 t까지의 누적 필요량 D(t)(개), 납기까지 도착 가능한 누적 최대 공급량 S_max(t)(개), 초기 사용가능량 I_0(개)라 하면,

$$
I_0+S_{\max}(t)\ge D(t)\quad \forall t\in[0,T]
$$

는 예정 소비를 모두 제시간에 만족시키기 위한 필요조건이다. 기간 말 t=T 한 곳만 비교하면 중간 납기 부족을 숨긴다. 예시: T=10틱, t=3틱에 10개가 필요한데 10틱에 공급 20개가 도착하고 초기재고가 0이라면 기간 총량 20≥10에도 납기를 놓친다. 공유 자원, 경로, 시간창, BOM을 동시에 고려하면 이 부등식조차 충분조건은 아니다. 이 예는 프로젝트 조건에서 도출한 논리적 반례이다.

추가로 공장별 용량표는 각 자원 가동률을 개선하더라도 하류의 모든 부품이 도착할 수 있는지 확인해야 한다. 서로 다른 품목에 같은 도크 시간 또는 같은 차량을 동시에 예약할 수 없다. 자원별 용량 적합 플래그와 실제 실행 가능한 물류 일정은 별도 출력한다.

### 3.2 병목 가까이에서는 작은 부하 변화가 큰 대기 증가로 돌아온다

[정리/모형] 단일 도크를 정상상태 M/M/1으로 축약한다. 도착은 독립 Poisson, 서비스시간은 독립 지수분포, 무한 대기공간, 단일 서버, 일정률, ρ<1 조건이다. λ는 도착률(차량/시간), μ는 처리율(차량/시간), ρ=λ/μ는 부하율, W_q는 서비스 시작 전 평균 대기(시간)다.

$$
E[W_q]=\frac{\rho}{\mu-\lambda}=\frac{\rho}{1-\rho}\frac{1}{\mu}.
$$

출처: Universitat Politècnica de València, Queueing theory, M/M/1 절 https://allabur.webs.upv.es/en/sheet-queueing.html . 일반적인 heavy-traffic 경계의 고전적 이론: J. F. C. Kingman (1961), Mathematical Proceedings of the Cambridge Philosophical Society 57(4), 902–904, https://doi.org/10.1017/S0305004100036094 ; Kingman (1962), JRSS B 24(2), 383–392, https://doi.org/10.1111/j.2517-6161.1962.tb00465.x .

| 합성 부하율 ρ | 평균 대기/평균 서비스시간 |
|---:|---:|
| 0.50 | 1 |
| 0.80 | 4 |
| 0.90 | 9 |
| 0.95 | 19 |

[도출] 0.80에서 0.95로 가면 이 축약 모델의 평균 대기는 4.75배이다. 실제 자동차 도크의 분포가 M/M/1이라는 주장은 아니다. 도크 예약·교대·일괄 도착·유한 공간·여러 서버가 있는 TAKT에서는 직접 계측하고 모형과의 차이를 확인한다. 실제 판별 임계 부하율: not found.

프로젝트 제공 brief(00-PROJECT-BRIEF.md, 2026-11-28, 내부 잠정값)에서도 빈 복귀 제거 실험에서 15개 시드쌍의 도크 대기가 약 1.7배로 증가하고, OTIF +3.06%p에도 총비용 +3.27%, 보고된 구간 [−2.31%, +8.82%]이었다. 외부 MMOG 결과는 아니나 운송 효율 개선이 자동으로 시스템 비용 감소가 되는 것은 아님을 보여주는 내부 관측이다. 프로젝트 내부 자료이므로 공개 URL 및 원 데이터 재확인: not found. 이 보고서는 위 수치를 외부 검증값으로 사용하지 않는다.

### 3.3 예측과 정보 공유의 실측 반례

1. Tim Gruchmann, Thomas Neukirchen (2019), *Horizontal Bullwhip Effect – Empirical Insights into the System Dynamics of Automotive Supply Networks*, IFAC-PapersOnLine 52(13), 1266–1271. 유럽 OEM 여러 곳에 납품하는 Tier 1의 최대 4개월 일정 자료를 분석했다. 단기일수록 일정이 안정되어야 한다는 기대와 달리 부품 발송 직전에 예측 변동성이 커지는 패턴을 보고했다. https://doi.org/10.1016/j.ifacol.2019.11.372 ; 저자 공개본 https://www.researchgate.net/publication/335991180_Horizontal_Bullwhip_Effect_-_Empirical_Insights_into_the_System_Dynamics_of_Automotive_Supply_Networks . 원자료 라이선스·판별 오차분포 not found.
2. Hafez Shurrab & Patrik Jonsson (2023), *Untangling the complexity generating material delivery “schedule instability”: insights from automotive OEMs*, International Journal of Operations & Production Management 43(2), 235–273, https://doi.org/10.1108/IJOPM-02-2022-0105 . 후속 2024년 원저에서 이 연구의 세 OEM 평균 일정 정확도를 3주 70%, 8주 50%로 인용한다. 3주에서도 일정의 약 1/3이 90% 미만, 8주에서는 약 절반이 90% 미만이었다고 소개한다. 이는 후속 저자들의 선행 결과 재인용으로 확인한 수치이고, 원 논문의 지표 계산·표 전체를 독립 검산하지 못했다. https://doi.org/10.1108/IJOPM-12-2022-0806 . 단순히 TAKT의 8.6일 오차를 여기서 보간하지 않는다.
3. Patrik Jonsson, Johan Öhlin, Hafez Shurrab, Johan Bystedt, Azam Sheikh Muhammad, Vilhelm Verendel (2024), *What are the root causes of material delivery schedule inaccuracy in supply chains?*, IJOPM 44(13), 34–68. 한 자동차 OEM의 2017–2019년 약 1,650만 일정 레코드를 분석한 연구에서 높은 픽업 빈도와 더 큰 일정 부정확성의 관련성이 발견됐다. 주간 단위로 합쳐지는 변화는 일별 인수에서는 바로 드러날 수 있다는 설명을 제시한다. https://doi.org/10.1108/IJOPM-12-2022-0806 ; https://www.sciencedirect.com/org/science/article/pii/S0144357724000343 . 이는 빈번한 픽업이 항상 나쁘다는 인과실험은 아니다. 논문은 CC BY 4.0 공개, 거래 원자료 공개 여부는 not found.

[도출/제안] 긴 예측창의 안정성과 짧은 확정 주문의 안정성을 분리하여 평가한다. i는 품목·공장 조합, b는 납기 버킷, h는 버킷 시작까지의 예측 시차(틱), F_{i,b|h}는 당시 수신한 예정량(개), D_{i,b}는 평가 시 확정된 수요량(개)이다.

$$
E(h)=\frac{\sum_{i,b}|F_{i,b|h}-D_{i,b}|}{\sum_{i,b}D_{i,b}},\quad
Bias(h)=\frac{\sum_{i,b}(F_{i,b|h}-D_{i,b})}{\sum_{i,b}D_{i,b}}.
$$

동일 코호트/단위로 집계하며 분모 0은 NA. 모든 품목이 서로 다른 물리 단위일 경우 품목별 산출 또는 고정 평가단가 가중을 사용한다. 이 식은 TAKT용 오차 지표 정의이며 VDA FQ나 위 논문의 정확한 지표라고 주장하지 않는다. 최종 예측이 우연히 맞더라도 중간에 변경이 반복될 수 있으므로 변경량

$$
N_{i,b}=\sum_{k=2}^{m}|F_{i,b}^{(k)}-F_{i,b}^{(k-1)}|
$$

도 따로 기록한다. k는 수신 순서에 따른 일정 revision, m은 의사결정 전 수신된 버전 수, N 단위는 개. 최종 오차와 변경량은 다른 지표다. F 값이 정확해지지 않았는데 30초마다 재계산하면 경보·예약 취소·배차 변경만 늘 수 있다는 가설을 6절에서 검증한다.

## 4. 위기관리의 반례: 대체 공급의 존재와 실제 회복을 혼동하지 말라

### 4.1 Aisin과 Tohoku는 같은 속도로 회복하지 않았다

| 사건 및 출처 | 보고된 사실 | 전이 제한 |
|---|---|---|
| 1997 Aisin 화재, Nishiguchi & Beaudet (1998), Sloan Management Review, https://shop.sloanreview.mit.edu/store/the-toyota-group-and-the-aisin-fire | 제동 관련 부품 공급 중단 후 기존 협력망을 동원하여 조립공장이 이틀 정지 뒤 재개 | 대체 제조능력·숙련·협력망이 조건. 트럭만 증차한 실험이 아님 |
| 2011 Tohoku 지진 및 Renesas 차량용 MCU, Hirofumi Matsuo (2015), International Journal of Production Economics 161, 217–227, https://doi.org/10.1016/j.ijpe.2014.07.010 | Toyota의 지진 전 생산 수준 회복까지 약 3개월, 다층 공급망 조정 기능의 부족 분석 | 공정·부품·사건 범위가 다름. 1997년의 회복 기간을 적용할 수 없음 |
| 2011-04-22 Toyota 공식 발표, https://global.toyota/en/detail/251215 ; https://pressroom.toyota.com/toyota-timeline-restoring-normal-production-april-2011/ | 일본 공장 50%, 북미 30% 능력 수준으로 운영 중이라고 발표. 생산계획상 정상화는 11–12월 전망 | 당시 전망과 실제 회복 시점, 재가동과 모든 모델 정상화는 구분 |

[확립/한계] 서로 다른 회복 정의가 있다. Toyota 2011년 SEC 20-F에도 4월 18일 모든 국내 공장 재가동 후에도 일부 공장의 생산이 정상화되지 않았다고 적혀 있다. https://www.sec.gov/Archives/edgar/data/1094517/000119312511172686/d20f.htm . 따라서 3개월과 11–12월이라는 수치를 동일 시점의 동일 의미로 비교하거나 전망을 실적이라고 부르면 안 된다. Aisin·Tohoku는 MMOG/LE의 통제된 효과 연구가 아니며 사건별 MMOG 등급·긴급운송비 원자료는 not found. 실제 산업 사례의 교훈은 회복능력의 조건과 시간척도를 분리하라는 것이다.

[도출/제안] nominal TTR 외에 다음 회복 시각을 기록한다.

$$
t_{\rm stable}=\inf\{u\ge t_e:\ Q(v)\ge \alpha Q_{\rm plan}(v)\ \forall v\in[u,u+m),\ B(u+m)\le b^\star\}.
$$

Q(v)는 해당 버킷의 완료 생산량, Q_plan(v)는 비교 기준 계획량(양품 개/버킷), B는 미결 수량(개), α는 정상 생산의 최소 비율, m은 유지 기간(버킷), b*는 합의된 미결 상한(개). 계획량 0인 버킷은 생산능력 확인의 증거가 아니므로 사전 제외한다. TTR_stable=t_stable−t_e를 틱 또는 시간으로 기록하고, 관측기간 안에 성립하지 않으면 우측 검열로 표시한다. 기준 α,m,b*에 대한 보편 MMOG 숫자 not found. 실제 구현 전 판정 계약으로 고정한다. 첫 입고나 설비 재시작과 정상 생산·미결 해소를 별개로 계측한다.

### 4.2 공통원인 중단: 독립적인 대체경로라는 착각

[간접 관찰] Vasco M. Carvalho, Makoto Nirei, Yukiko U. Saito, Alireza Tahbaz-Salehi (2021), *Supply Chain Disruptions: Evidence from the Great East Japan Earthquake*, Quarterly Journal of Economics 136(2), 1255–1321. 지역적 외생 충격이 피해 기업의 직접·간접 공급사와 고객으로 전파된다는 실증 및 모형 결과를 제시했고 일본의 다음 해 실질 GDP 성장률 영향은 −0.47%p로 추정했다. 이는 거시경제 모형 추정이지 TAKT의 공장별 공급률이 아니다. https://doi.org/10.1093/qje/qjaa044 .

관련 2014년 연구진의 RIETI discussion paper 14-E-035(당시 Carvalho, Nirei, Saito)는 피해지역에 공급사를 가진 외부 기업의 매출 성장 효과는 음의 방향이나 비유의였고, 피해지역 고객과 연결된 기업은 유의한 음의 효과를 보고했다. 피해지역에서 퇴출된 기업에 초점을 맞추면 양방향 유의성이 나타났다. 같은 연구 흐름의 조건별 결과와 후속 논문이므로 독립적 반복 연구 두 편으로 세지 않는다. https://www.rieti.go.jp/en/publications/summary/14060011.html

[정리/도출] 공급사 A,B의 중단 확률이 각각 p_A,p_B이고 중단 여부 지시변수가 X_A,X_B라면,

$$
P(A\cap B)=p_Ap_B+\operatorname{Cov}(X_A,X_B).
$$

독립일 때만 공통 실패 확률이 단순 곱이다. 합성 예시로 두 공급자의 개별 중단 확률이 각각 0.1이라면 독립일 때 동시 실패 확률은 0.01, 완전 공통원인일 때는 0.1이다. 두 모형에서 주변 확률은 같지만 대체 공급의 실제 동시 실패 위험은 10배 차이다. 이 확률은 실제 자동차 공급망의 측정치가 아니다. 대체 자원의 품질·계약 승인, 공통 하위 공급원·물류로·인력·IT 의존성을 명시한다. 미모델링된 공통 원인에 대해서는 독립이라는 기본값 대신 불확실 상태와 시나리오로 관리한다.

### 4.3 비용이 크거나 지속기간이 길면 전혀 다른 전략이 최적이다

[정리/모형] Brian Tomlin (2006), *On the Value of Mitigation and Contingency Strategies for Managing Supply Chain Disruption Risks*, Management Science 52(5), 639–657, https://doi.org/10.1287/mnsc.1060.0515 . 단일 제품, 비용이 높은 신뢰 공급사와 불안정 공급사의 조달 모형에서 같은 uptime이라도 드물고 긴 중단이 자주 발생하는 짧은 중단과 다른 최적 전략을 만들 수 있음을 보였다. 신뢰 공급사의 추가 처리능력 여부에 따라 비상 전환 가치가 달라지며, 특수한 조건에서는 재고 보유·신뢰 공급사 단독조달·수동 수용 중 하나가 최적이 될 수 있다. 위험회피 또는 유한 용량에서는 혼합 전략도 가능하다. 전 산업·다단계 자동차망에 동일 최적값을 준 논문은 아니다.

[도출] 다음 단순화 반례를 설정한다. 중단 길이 L(틱), 고정 소비 d(개/틱), 사용가능 버퍼 B(개), 긴급 공급 준비시간 ℓ(틱), 기간당 중단 확률 p, 비상 공급료 K(비용단위/회), 부족비 c(비용단위/개), 정상상태 버퍼 보유비 H(B)(비용단위/기간), 대체 공급은 준비 뒤 모든 부족을 충족한다고 가정한다.

$$
C(B,0)=H(B)+pc(dL-B)_+,
$$
$$
C(B,1)=H(B)+p[K+c(d\min(L,\ell)-B)_+].
$$

긴급 호출을 항상 실행하는 두 번째 단순 정책의 이점은 다음 조건에서만 발생한다.

$$
K<c\{(dL-B)_+-(d\min(L,\ell)-B)_+\}.
$$

이는 본 보고서의 단일 사건·결정론적 길이 비용 비교이지 Tomlin 원 논문 전체 방정식이 아니다. ℓ≥L이면 대체품은 충격이 끝나기 전에 도달하지 못해 부족 회피 이점이 0이다. B≥dL이면 같은 이유로 긴급 공급의 이점이 0이다. 호출 오탐·품질 제약·예약비·다품목 정지·회복 지연을 추가하면 실제 선택은 더 복잡해진다.

TAKT에서 위험에 가장 취약한 공장부터 무조건 특송하는 규칙을 금지할 근거가 된다. 같은 중단 비율이라도 12회의 1시간과 1회의 12시간은 초기 재고를 중간에 다시 채울 수 있느냐에 따라 결과가 다르다. 12시간은 합성 시험값이지 현장 분포가 아니다.

## 5. (c) 재고 감축과 긴급운송 절감이 반대로 움직이는 실증과 회계 반례

### 5.1 재고 경량화의 실제 무효 결과와 논쟁

| 연구(새 출처) | 결과 및 표본 | 해석 한계 |
|---|---|---|
| Cuneyt Eroglu & Christian Hofer (2011), *Lean, leaner, too lean?*, Journal of Operations Management 29(4), 356–369, https://doi.org/10.1016/j.jom.2010.05.002 | 미국 제조업 54개 산업 중 18개는 유의한 관계를 검출하지 못했고 유의한 산업 다수에서 오목한 관계 | 회귀 관계이며 MMOG 개입 연구가 아님. 자동차 세부 조건의 최적 재고 감소율 not found |
| Olov H.D. Isaksson & Ralf W. Seifert (2014), *Inventory leanness and the financial performance of firms*, Production Planning & Control 25(12), 999–1014, https://doi.org/10.1080/09537287.2013.797123 | 미국 상장 제조사 4,324개, 1980–2008년, IV 고정효과 분석에서 비선형성을 보였지만 정점이 표본 끝에 위치하는 경우가 많았음 | 위 연구의 단순한 '이미 지나치게 lean하다'는 해석에도 반대. 체감수익과 실질적 최적점 구분; 산업/재고 유형에 의존 |
| Christian F. Durach, Tomas Repasky, Frank Wiengarten (2023), *Patterns in firms’ inventories and flexibility levels after a low-probability, high-impact disruption event*, Production and Operations Management 32(6), 1705–1723, https://doi.org/10.1111/poms.13935 | 2004–2017년 제조사 13,797개, 기업-연도 164,443건. 원자재 재고 장기 증가, 생산량 유연성 일시 증가, WIP/완제품 감소 지연. 일본 기업 사후 분석에서 ROS 17.5–23.1% 감소 추정 | 전체 제조업 관찰과 탐색적 사후 분석. 고립된 원인으로 확정 불가; 이는 상대 감소율이지 %p가 아님. 원자료 Datastream의 공개 거래 자료 not found |
| Kevin B. Hendricks & Vinod R. Singhal (2005), *Association Between Supply Chain Glitches and Operating Performance*, Management Science 51(5), 695–711, https://doi.org/10.1287/mnsc.1040.0353 | 885건 기업 공시 사건의 규모·산업 비교군 분석에서 상대 비용 성장 +10.66%, 재고 성장 +13.88%, 매출 성장 −6.92% 보고 | 공시된 사고의 선택편향 가능. 위 수치는 성장률 차이에 관한 저자 보고이며 MMOG 도입 효과 또는 물리 재고 증가율로 전환 불가 |

Eroglu & Hofer의 회귀형을 기호만 단순화하면 P=α+β_1 log(A)+β_2 g+β_3 l+β_4 l²+기업·연도 고정효과+오차이다. P는 ROS 또는 ROA(비율), A는 총자산, g는 매출 성장률, l은 산업별 경험적 재고 경량화 지표다. β_4<0일 때 내부 정점 l*=−β_3/(2β_4)가 존재하지만 표본 범위 안에 있는지 및 통계적 불확실성을 확인해야 한다. 원 연구의 상세 척도와 회귀식은 출판사 공개 절 https://www.sciencedirect.com/science/article/pii/S0272696310000367 . 실제 재고 60% 감소를 l의 0.6 증가로 번역할 수 없다.

[비판] 재고를 낮추면 반드시 악화된다는 주장 역시 근거가 없다. 초기 과잉재고가 크고 예측·공급능력이 안정적이라면 감축이 유리할 수 있다. 위 두 연구는 다른 표본과 추정법으로 재고 경량화 효과를 분석했으며 동일 연구의 공식 재현 실패로 부를 수 없다. 하지만 보편 최적 감축률을 정하는 데 반대되는 근거는 충분하다. Durach et al.의 원자재 증가와 수익성 하락 관찰 역시 '버퍼를 무조건 늘려라'는 근거가 아니다.

### 5.2 경제적 반례: premium freight를 줄이는 것이 최적이 아닌 경우

[도출] 동일 화물·서비스 범위에서 특송으로 인해 증가하는 실제 비용 ΔC_PF와 다른 운송·보유·정지·지각·대응비의 변화 ΔC_other를 분리하면, 정책 변경의 총비용 차이는

$$
\Delta C=\Delta C_{PF}+\Delta C_{stop}+\Delta C_{late}^{*}
+\Delta C_{hold}+\Delta C_{regular}+\Delta C_{response}.
$$

각 항의 단위는 판 전체 비용단위, 새 정책−현행 정책의 차이. 별도 항목은 중복 없이 구성한다. 특송 비용이 증가해도 ΔC<0이고 서비스가 보호되면 합리적 대응이다. 반대로 PF가 감소해도 정지/지각 증가가 그 절감보다 크면 나쁜 정책이다. 출처 방향: Tomlin의 조건부 비용 전략 https://doi.org/10.1287/mnsc.1060.0515 및 사용자 정의 원장. 실제 비용 단가는 not found.

합성 예: 기준 정상운송 원장 100, 부족으로 인한 정지비 300. 특송 정책은 총운송 160, 정지비 0, 다른 비용 동일. PF 추가액 +60, 총비용 −240. 특송을 없애는 방향을 강제하면 그 개선을 놓친다. 반대로 긴급배송을 하지 않는 것으로 PF를 0으로 만들어도 공급 누락에 따른 정지비·미결량을 포함해야 한다.

재고의 경제적 효과도 네트워크 전체를 기준으로 한다. 사용가능 재고뿐 아니라 공급사 보유량, 수송 중 물량, 미결 수량, 평가 단가, 생산량을 고정 정의로 보고한다. 합성 예: 조립 공장 재고 100→40, 공급사 재고 0→60이면 조립 재고는 60% 감축인데 총량은 그대로이다. 다른 소유권과 비용율에 따른 경제적 효과는 추가 계측이 필요하다. 위 예시들은 실측값이 아니다.

### 5.3 현재 TAKT의 종점 비용 절단은 반증을 무력화할 수 있다

[도출: 사용자 장부] 기존 일반 보고서의 문제 지적을 이번 반증 설계에서는 판정 전제조건으로 격상한다. 판 종료 T, 납기 d_j, 완결시각 c_j(미완결은 ∞), 작지 수량 q_j, 지각률 w_j(비용단위/개/틱)라고 하자. 시작 전 이미 연체된 주문은 공통 초기 누적 비용을 제외한다.

$$
C_{\rm old}(T)=\sum_{j:c_j\le T}w_jq_j(c_j-d_j)_+,
$$
$$
C_{\rm elapsed}(T)=\sum_{j\in J}w_jq_j\left[(\min(c_j,T)-d_j)_+-(t_0-d_j)_+\right].
$$

J는 동일 창 t_0~T의 고정 코호트 중 t_0에 미결 또는 창 안에 릴리스된 작지, 미완결 주문은 T까지 이미 경과한 연체량을 기록한다. 현재 계약이 전체 작지 q_j를 사용하는 조건을 유지하며 부분완료 잔여량 기준의 새 원장과 혼동하지 않는다. 음의 기간 차이가 발생하지 않도록 정상 입력에서 c_j≥t_0, d_j와 release의 관계를 검사한다. (x)_+=max(x,0). 이 보정은 회복 후 미래 연체비까지 예측하지 않는다.

[합성 반례] T=100, d=80, q=10, w=2. 특송 팔은 90에 종료되어 지각비 200, 특송 추가비 60. 방치 팔은 미완결로 구 장부 지각비 0. 정지비 및 다른 항이 같다면 구 장부는 특송 팔이 260 비싸다고 기록하지만 경과 지각 원장에서는 방치 팔이 400, 특송 팔 260으로 순위가 역전된다. 두 팔 모두 이 주문은 정시 실패다. 8.6일 경계 직전에 위기 시작 시 특히 미결 상태가 크게 달라질 수 있다. 말기 재고와 미결 작지, 동일 수요 코호트에 대한 후속 회복 비용까지 함께 보고한다.

프로젝트 설명에서 도출한 식으로 MMOG 자체 요구가 아니다. 프로젝트 내부 자료에 대한 공개 URL은 not found. 외부 배송 KPI를 비교할 경우 별도 정의: Odette LK03 v2.01 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

## 6. (e) 기존 실험에 추가할 반증 전용 시험

### 6.1 기각하고자 하는 명제와 대조팔

[제안] 일반 보고서의 A00(현행)·A10(용량/부족 예측)·A01(위기대응)·A11(통합)을 사용하되, 우선 실제 구현을 확인한 현행 설정을 기준으로 고정한다. 아래 팔은 반증의 원인을 구분하기 위한 추가 비교이며, 기존 보고서의 A11을 현행 채택된 기능이라고 가정하지 않는다.

| 팔 | 무엇을 바꾸는가 | 목적 |
|---|---|---|
| B0 | 현재 켜진 실제 배차, 고정 baseline commit | 주 대조 |
| B1 | A11 후보: 용량·경보·BCP와 재배차, 현실 정보 | 통합 효과 |
| B2 | B1의 관측·기록만 추가, 행동은 B0 | 계측 자체의 회귀 및 점수-행동 분리 |
| B3 | B1 + 재고 일률 감축(예: −20%, −60%) | 감축률 목표의 위해성; 독립 개입 |
| B4 | B1 + 품목별 보호 버퍼/대체 계약, 예약비 포함 | 역방향 전략 대조 |
| BO | B1에 실제 미래 외생 테이프 제공 | 오라클 상한 진단 전용, 채택 금지 |

B0/B1/B2에는 같은 행동 가능 자원·예산·초기 재고·법규를 제공한다. B3/B4는 재고·예약비 변화가 핵심 개입이므로 동등 자원 정책과 별개 실험으로 해석하며 준비·초기 상태 비용을 기록한다. 만약 실제 특송 가격이나 외주 운송이 구현되지 않았다면 PF 감소를 측정할 수 없으므로 NA, 가상의 요율을 쓴 시험은 합성으로 표기한다. B1에서 정책 변경 없이 경보만 기록하도록 하는 B2는 생산/물류 결과가 B0와 동일해야 한다. 기존 프로젝트 판정 계약의 정확한 허용 값은 not found; 확인 실험 전에 승인된 값을 고정한다.

### 6.2 반증 시나리오 — 정상·상관·복구 과신

아래의 모든 숫자는 합성 스트레스이며 실제 OEM의 기준이나 발생확률이 아니다.

| ID | 재현 주입 | 실패를 검출하는 관측 |
|---|---|---|
| R0 정상·과잉 경보 | 외생 중단 없음; 일정이 바뀌었다가 최종 원상 복귀 | 경보/예약 취소 횟수 증가, 이득 없이 비용 증가 |
| R1 총량 적정·시점 부족 | 같은 24시간 총수요를 전반 2시간으로 집중; 공급은 후반 | 용량표 녹색인데 납기 미충족, 예상 부족 시작 오차 |
| R2 정보 열화 | 같은 실수요에 대해 관측 지연 0/30/120분, 막판 일정 revision 유무; 알려진 정보만 사용 | 경보가 지나치게 늦거나 비용을 증가; BO에서만 개선 |
| R3 도크 집중 | 동일 일간 차량 물량을 분산/한 시각 집단도착으로 구성 | 평균 부하만으로 설명하지 못하는 대기·운행제약 |
| R4 공통원인 | 공급 경로 두 개의 중단 주변확률을 각각 같게 유지; 독립 테이프와 공통원인 테이프 비교 | 대체 경로 동시 실패, 비용 꼬리 위험 |
| R5 지속기간 | 동일 총 중단시간 12h: 1h×12회 vs 12h×1회; 짧은 경우 회복창을 확보 | 버퍼/대체 조달 전략의 우열 변경 |
| R6 재가동 착시 | 자원 복구 통보 후 처리능력 25%→50%→100% 램프업(각 2h), 미결 수량 유지 | 첫 재개 시각을 안정 회복으로 오판 |
| R7 종료 절단 | 동일 사건을 초반과 T−120틱에 각각 주입, 이후 회복창 추가 | 구/보정 원장 순위 역전, 미결/드레인 비용 |
| R8 긴급대응 오탐 | 실제로 중단 없음, 위험 통보만 생성; 승인 후 취소 시 실제 합성 취소비 계상 | 거짓 경보의 특송 및 취소비 |
| R9 불가능한 비상 대응 | 적격 대체품 없음 또는 물리 도착이 예상 고갈 이후; 트럭/도크 추가 예약 불가 | 통보 자체는 성공해도 대응효과 없음 |
| R10 복합 홀드아웃 | Mikawa 판에서 공통원인 중단 12h + 정보 지연 120분 + 램프업 25/50/100% | 개발에서 본 적 없는 결합 조건; 경제·서비스·안전 성과 악화 |

R2의 예측 오차는 실제 2023/2024년 논문의 3–8주 수치를 변환하지 않고, 동일 확정 수요에 대해 재현 가능한 수신 버전 테이프를 합성한다. R4는 같은 주변 중단률을 유지하면서 동시 중단을 늘리는 설계다. R5의 같은 총중단시간은 실제 이벤트 실행 결과가 아니라 사전 외생 테이프 기준으로 검증한다. R6/R7은 동일 부품·자원 및 시작 조건, 공통 사건 경계에서 비교한다. R10은 일반 보고서에서 선택한 Mikawa 홀드아웃을 유지하지만 사건 조합을 새로 정했다. 실제 Mikawa 운영이나 재난을 재현했다고 주장하지 않는다.

근거: 정보오차 https://doi.org/10.1108/IJOPM-12-2022-0806 ; 위기 실패 https://doi.org/10.1007/s13132-026-03457-x ; 지속시간의 영향 https://doi.org/10.1287/mnsc.1060.0515 ; 공통원인과 파급 https://doi.org/10.1093/qje/qjaa044 ; 실제 회복 전망 https://global.toyota/en/detail/251215 .

### 6.3 공개할 실험 계약과 절차

개발판 Leipzig/Regensburg, 홀드아웃 Mikawa, 추가 전이 판 Škoda, Asan, Spartanburg. 개발·확인·홀드아웃의 시드와 스트레스 조합은 서로 겹치지 않게 분리한다. 기존 일반 보고서의 시드와도 중복 여부를 기록한다. 실제 엔진 소스와 데이터 레지스트리는 이번에 확인하지 않았으므로 정확한 판 ID, 현행 커밋, 기능 가용성과 비용단가는 not found이며 실행 전에 채운다.

    experiment: Q131-critic
    development_board: EU-LEIPZIG
    heldout_board: Mikawa
    horizon_ticks: 24780  # Leipzig, 프로젝트 제공 값
    tick_seconds: 30
    pilot_seeds: 4101..4115
    confirm_seeds: 4201..4230
    heldout_seeds: 4301..4330
    primary_contrast: B1_minus_B0
    negative_control: B2_minus_B0
    stress_ids: R0..R10
    baseline_commit: RECORD
    candidate_commit: RECORD
    event_tape_hash: RECORD
    initial_state_hash: RECORD
    cost_contract_hash: RECORD
    policy_info_schema_hash: RECORD

시드 15/30은 실행계획 예시이지 충분한 표본 크기의 증명은 아니다. 검정력·최소검출 차이는 파일럿 차분 분산으로 확인 전 확정하고, 결과가 원하는 방향이 될 때까지 시드를 추가하지 않는다. 공통 난수는 고정 외생 사건과 수요 테이프에 사용하고 정책에 의한 내생 대기·경로·실제 소비를 강제로 같게 하지 않는다. 원래 프로젝트의 합법운행, 새 영구 차단 작지 금지 등 판정 계약을 유지한다.

필수 추가 로그: scenario_id, seed, observation revision/age, resource committed/available, common_cause_group, action requested/approved/executed, physical arrival, emergency cause, planned and actual costs, stable recovery flag, open backlog age, order cohort hash, censor flag, policy action count. 모든 시간은 틱과 초를 구분한다. 실제 엔진의 상태저장/복원 API와 스키마에 맞추는 작업은 미실행이다.

### 6.4 효과의 판정: 성공 한 가지로 여러 실패를 가리지 않기

[제안] 쌍 s마다 보정 총비용 차 D_s=C^*_{B1,s}−C^*_{B0,s}, OTIF 차 O_s=OTIF_{B1,s}−OTIF_{B0,s}(%p)를 산출한다. 기존의 t 구간은 일반 보고서에 있으므로 반복하지 않는다. 희귀 중단에서 평균 비용만 낮아지는 경우도 문제이므로 경험적 꼬리 비용을 추가한다. L_s는 판 비용 또는 공장 정지비(비용단위), α는 사전 선택한 확률 수준이다.

$$
\widehat{CVaR}_{\alpha}(L)=\min_z\left[z+\frac{1}{n(1-\alpha)}\sum_{s=1}^n(L_s-z)_+\right].
$$

이는 상위 꼬리 위험을 보고하기 위한 본 실험의 정의이며 MMOG 의무 KPI가 아니다. 합성 스트레스 시나리오의 발생 빈도를 실제 확률로 해석하지 않는다. 표본이 작으면 꼬리 추정은 불안정하다(예: 30쌍에서 95% 꼬리의 유효 표본은 약 1.5개 수준); 모든 최악 사례와 표본 수를 함께 표시하고 충분히 확보하지 못하면 꼬리 추정은 탐색용으로만 표시한다.

PF 절감률의 분모가 0이면 NA. 여러 시드의 비율 평균과 합계 비율은 다르므로 절대 차를 주 결과로 사용하고 비율은 정의를 표기한다. 재고는 네트워크 시간평균 평가액과 보유비를 분리한다. 동일 비용에 대한 여러 테스트의 가족오류/다중비교를 사전 규정한다. 시드 안의 여러 공장·작지를 독립 반복으로 세지 않는다. 일반 보고서의 공통 난수 방법 근거: Ehrlichman & Henderson (2008), WSC, https://informs-sim.org/wsc08papers/027.pdf .

| 판정 | 사전 등록 조건 |
|---|---|
| 효과 채택 | B1−B0의 비용 차 95% 구간 상한<0, OTIF 비열등 마진 충족, 금지된 물리·법규 위반 없음, 홀드아웃에서도 충족 |
| 경제적 반증 | 홀드아웃에서 D의 구간 하한>0이면 해당 정책이 비용을 감소시킨다는 주장 반증. 서비스 손해의 구간도 허용 마진을 넘으면 별도 반증 |
| 보류 | 구간이 0 또는 허용 마진을 가로지르면 우월/비열등 입증 실패. 무효과 증명이 아님 |
| 정보/기록 불합격 | B2 결과가 B0와 다르거나 미래 정보 누출, 동일 테이프 불일치, 예약 자원 중복, 장부 중복/누락 존재 |
| 절감 주장 불합격 | PF 감소가 미발송·미계상으로 설명되거나 재고 감소가 외부 이전/생산량 감소로 설명됨 |
| 복구 모델 불합격 | 재가동 후 실제 처리능력, 미결량 또는 동기화 조건이 미충족인데 NORMAL로 복귀 |
| 오라클 의존 | BO만 성공하고 B1은 실패하면 실사용 정보 기반의 알고리즘 효과 불입증 |
| 60% 감축 목표 반증 | B3에서 재고 감소에 성공하지만 비용 또는 OTIF 판정 계약 실패. 고정 재고 감축률 폐기 |
| 꼬리 위험 | B1 평균은 우수하지만 사전 합의한 최악 시나리오·꼬리 위험 한도 위반. 평균 개선과 위기 안전성 분리 |

구간 산출법, 서비스 마진, 꼬리 한도는 사용자 판정 계약을 우선한다. 합의된 마진이 없다면 제안 초기값은 비용 우월성 0, OTIF 하락 허용 0%p이고, 실제 실험 전에 고정한다. 단일 물리 불변식 위반은 통계적 무효과가 아니라 실행 계약 위반이다. 복합 홀드아웃 결과를 보고 재튜닝하면 새로운 홀드아웃을 마련해야 한다. 이 보고서는 실행 결과를 제공하지 않는다.

## 7. (d) 공개 데이터·벤치마크: 검증할 수 있는 것과 없는 것

기존 보고서의 Moetz/Stockpyl/OR-Tools는 반복하지 않는다. 아래는 새 반증용 자료 또는 독립 모형이다.

| 데이터/코드/자료 | 접근 조건 | 사용법과 한계 |
|---|---|---|
| Carvalho et al., 2020, Harvard Dataverse, *Replication Data for: Supply Chain Disruptions: Evidence from the Great East Japan Earthquake*, https://doi.org/10.7910/DVN/9ACLSO | 등록 페이지의 공개 ZIP 및 README, CC0 1.0 표시 | 네트워크 충격 전파 결과의 재현 절차 참고. 전체 비공개 거래 원자료 포함 여부는 README를 실제 다운로드해 확인해야 함; 이번에는 검색 색인에서 등록 정보만 확인, DOI 직접 열기는 오류. 자동차 PF 데이터 아님 |
| Carvalho et al. 2021 저자 수락본 https://www.repository.cam.ac.uk/items/abbc0ebd-b7cc-47bc-af72-b08d9b82f06c | 기관 저장소, 권리 표기 all rights reserved | 읽기·모형 가정 비교. 논문 공개 열람이 데이터/코드 상업 이용 권한을 뜻하지 않음 |
| Jonsson et al. 2024, https://doi.org/10.1108/IJOPM-12-2022-0806 | 논문 CC BY 4.0; 거래 테이프 원자료 공개 not found | 시간축·일정 불안정성 검증 변수를 정하는 근거. 오차분포 피팅 데이터는 아님 |
| Zarbakhshnia et al. 2026, https://link.springer.com/article/10.1007/s13132-026-03457-x | 공개 논문 표기, 본문 직접 열기 오류; 색인 발췌 열람 | 위기 전후 등급 악화의 직접 사례. 회사 익명, 사건별 상세 물류 원장 not found |
| SimPy, https://simpy.readthedocs.io/en/stable/index.html ; https://simpy.readthedocs.io/en/latest/about/license.html ; https://pypi.org/project/simpy/ | MIT, 공개 배포 | 독립 작은 도크·BOM·대체 공급 모형 작성. MMOG 전체를 제공하는 프로그램이 아님 |
| Universitat Politècnica de València, M/M/1 정상상태 해 https://allabur.webs.upv.es/en/sheet-queueing.html | 공개 열람, 강의자료의 재배포 권한 not found | 분석식 대조; 합성 정상상태 실험으로 도크 대기 계측 검증 |
| Toyota 공식 2011 전망 및 SEC 공시 https://global.toyota/en/detail/251215 ; https://www.sec.gov/Archives/edgar/data/1094517/000119312511172686/d20f.htm | 공개 열람, 별도의 재사용 조건은 확인 필요 | 재개와 정상화 시각 구분, 정량 생산·운송 미시 벤치마크로는 부적합 |

[제안] SimPy에서 차량 도착 λ, 서비스 μ를 고정한 소형 도크 단독 모형을 만들어 정상상태 평균 대기를 분석식과 대조한다. 연속시간 모델과 30초 틱 모델의 반올림 오차를 구분하고, 분석식 검증은 8.6일 판과 별도의 충분한 준비/관측창에서 수행한다. 실제 도크의 예약·일괄 도착·휴게 규칙을 추가한 후에는 분석식 일치를 강제하지 않는다. 별도의 두 부품 조립, 공통원인 중단, 위기 후 재고 회복 및 말기 비용 모형에 대해서도 기준값이 알려진 단위시험을 만든다. 이번 연구에서 프로그램 실행이나 수치 적합을 수행하지 않았다.

[미확인] MMOG V6 전체 공식 오픈소스 평가 구현, 3.2/2.5의 독립적인 경제 효과 원자료, 실제 premium freight 운송단가·계약·운행 기록, 정확한 공장별 crisis TTR/TTS의 표본분포, 성공·실패 사업장 대표 벤치마크 및 85%/60% 재현 실패를 직접 보고한 독립 연구: not found.

## 8. 범위·한계 및 최종 결정

이번 검토는 2026년 11월 29일 웹에서 확인한 공식 문서, 논문 출판사 공개 절·초록, 일부 전체 HTML, 기관 저장소, 기업 공시를 바탕으로 한 목적 지향 반증 검색이다. 검색어: MMOG/LE limitations, failure, pandemic disruption, supplier capability training, automotive schedule instability, inventory leanness performance, disruption duration, supply chain propagation, Toyota recovery, replication data. 기존 webgpt.md의 출처는 핵심 조항 및 비교를 위해 필요한 경우만 사용했다.

접근 한계: Odette 공식 대조표 추출문을 열었으나 p.5–6 스크린샷 조회는 캐시 실패했다. Springer의 2026년 직접 사례와 몇몇 ScienceDirect 논문은 본문 직접 열기에서 오류/403이 발생하여 검색 색인에 노출된 저자 원문 및 초록에 의존했다. Dataverse ZIP 및 실제 TAKT 코드는 다운로드·실행하지 않았다. 정식 MMOG 라이선스 및 공급사 비공개 원장은 확보하지 못했다. 문헌 전수 검색·메타분석·독립 통계 재현은 수행하지 않았으므로 not found는 부재 증명이 아니다.

결정: MMOG를 폐기하지 않는다. 요구사항과 증적은 남기되, 절감률과 등급에 독립적인 반증 관문을 추가한다. 비상 대응은 공급망 위험·실행가능성·시간·경제 조건을 함께 만족할 때만 이득이며, 일부 상황에서는 더 많은 보호 재고·예비 자원 또는 긴급운송이 바람직하다. 반대로 초기 재고가 과잉이고 정보와 공급이 안정적이면 감축이 유리할 수 있다. 어떤 경우도 85%/60%를 계수로 적용하지 않는다.

## 9. 이 시각이 TAKT에 바꾸는 것 → 직접 근거

| 추천 및 판정 변경 | 출처 URL |
|---|---|
| A등급·조항 준수와 실제 위기 대응/경제 효능을 별도 판정; 위기 시 재평가 | Zarbakhshnia et al. (2026) https://doi.org/10.1007/s13132-026-03457-x ; 공식 조항 https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
| 일정 revision·관측 지연·막판 변동에 대한 반증을 정상판에도 추가 | Gruchmann & Neukirchen (2019) https://doi.org/10.1016/j.ifacol.2019.11.372 ; Jonsson et al. (2024) https://doi.org/10.1108/IJOPM-12-2022-0806 |
| 평균 용량 통과 외에 누적 납기 가능량·도크 대기·공유자원 충돌을 검증 | LG11 https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf ; Kingman (1961) https://doi.org/10.1017/S0305004100036094 ; https://allabur.webs.upv.es/en/sheet-queueing.html |
| 공통원인 중단, 독립 대체 공급 착시, 지속기간별 전략 역전 시험 | Carvalho et al. (2021) https://doi.org/10.1093/qje/qjaa044 ; Tomlin (2006) https://doi.org/10.1287/mnsc.1060.0515 |
| 첫 복구와 정상화·미결 해소를 분리, 종료 이후 회복창으로 검열 확인 | Matsuo (2015) https://doi.org/10.1016/j.ijpe.2014.07.010 ; Toyota https://global.toyota/en/detail/251215 ; SEC https://www.sec.gov/Archives/edgar/data/1094517/000119312511172686/d20f.htm |
| 60% 재고 목표를 폐기하고 감축·보호 버퍼 양방향 비교 | Eroglu & Hofer (2011) https://doi.org/10.1016/j.jom.2010.05.002 ; Isaksson & Seifert (2014) https://doi.org/10.1080/09537287.2013.797123 ; Durach et al. (2023) https://doi.org/10.1111/poms.13935 |
| PF 감소가 미발송인지 확인하고, 보정 말기 장부에서 실제 비용·서비스 판정; PF 85%는 보장치로 쓰지 않음 | AIAG 원 주장 https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; 비용 전략 https://doi.org/10.1287/mnsc.1060.0515 ; 말기 보정은 사용자 장부에서 수학적으로 도출 |
| 독립 작은 모형·홀드아웃·음성 대조로 실패 원인을 분리 | https://doi.org/10.7910/DVN/9ACLSO ; https://simpy.readthedocs.io/en/stable/index.html ; https://informs-sim.org/wsc08papers/027.pdf |
