---
id: Q122-webgpt
question_id: Q122
domain: simulation-evaluation
source: webgpt
title: 정책 채택 판정의 보호 지표 — 비열등 한계와 「새 막힘」 규칙
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q122 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q122 연구 보고서 — 비용 우월성, 가드레일 비열등성, 안전성 무관용을 결합하는 정책 판정 계약

- 조사 기준일: 2026-11-28
- 대상: TAKT 물류·공장 시뮬레이션의 정책 변경, 배차·재고·설비 제어·AMS 조치 후보의 채택 판정
- 조사 방법: 일반 웹 검색 → Spotify 원저·재현 저장소, FDA/ICH 원문, CONSORT, 시뮬레이션 통계 문헌, 안전성 0건 논문, 공개 구현과 데이터의 이용 조건 검토. 딥리서치 미사용.
- 구분: **[확립]** 수학적 결과 또는 명시된 가정에서 성립하는 방법, **[관행]** 규제 가이드 또는 실제 제품의 사용 사례, **[논쟁]** 보편적 합의가 없거나 목적·가정에 의존하는 선택, **[제안]** 본 프로젝트 적용 설계, **[내부]** 프로젝트 제공 자료의 잠정 수치, **not found** 이번 조사에서 근거를 확인하지 못한 항목.
- 범위: 시뮬레이터 내부 효과에 대한 판정이며, 실제 공장에 대한 외적 타당성 또는 규제 준수 자체를 증명하는 연구가 아니다. 정책의 정확한 소스 구현, 사내 원시 로그, 배포 모집단 비중, 실제 경제·서비스 허용폭은 제공되지 않았다. 내부 문서 00-PROJECT-BRIEF.md 및 01-FACTORY-SIM-BRIEF.md는 대화에 첨부된 비공개 자료로, 공개 원문 URL은 not found. 이를 외부 논문의 검증 결과처럼 취급하지 않는다.

## 0. 결론 — 하나의 점수가 아니라 계약의 논리곱

**권고: 사전 고정한 하나의 비용 우월성(또는 최소 가치 기준 초과) + 모든 필수 서비스 지표의 비열등성 + 신규 안전 위반 0건 + 데이터 무결성 + 독립 확인 시험을 동시에 요구한다.**

Spotify의 제품 판정 연구는 성공 지표 중 적어도 하나의 우월성과 모든 가드레일의 비열등성을 함께 요구한다. FDA의 복수 평가변수 지침도 모든 공동 일차 평가변수에 성공을 요구할 때의 제1종 오류와 검정력 문제를 구별한다. 따라서 비용 절감액이 크더라도 신규 차단 작지, 법규 위반 또는 허용폭을 넘는 정시율 악화와 상쇄하지 않는 구조가 자연스럽다. 단, 비용 절감이 항상 임상적 유효성과 동일한 의미라는 주장은 아니다. [확립/관행] Schultzberg, Ankargren, Frånberg (2024), arXiv:2402.11609, §3–4, https://arxiv.org/abs/2402.11609 ; FDA (2022), Multiple Endpoints, §III–IV, https://www.fda.gov/media/162416/download .

| 판정 층 | 요구 조건 | 실패의 의미 |
|---|---|---|
| G0. 실험 유효성 | 정책·판·장부·시드·기회집합·계측 사전 고정 및 모든 짝 무결성 | 판정 자체 무효(INVALID) |
| G1. 안전 불변식 | 각 짝에서 신규 차단 작지 및 신규 법규 위반 0건, 절대 금지행위 없음 | 한 건이라도 확인되면 거부(REJECT) |
| G2. 주 지표 | 배포 모집단의 비용 차이에 대한 단측 상한이 사전 설정 경계 미만 | 비용 이득 입증 실패 |
| G3. 서비스 가드레일 | 모든 필수 정시율·미완료·생산성·품질 지표의 악화 상한이 각 허용폭 미만 | 비열등성 입증 실패 |
| G4. 일반화·위험 | 독립 확인 집합에서 모든 사전 선언 조건 충족, 필요한 경우 희귀 안전 사건 위험 상한 및 스트레스판 통과 | 배포 범위 보류/축소 |
| G5. 기록 | 원자료, 효과량·구간, 분모, 모집단 비중, 버전, 결정 근거를 저장 | 근거 미완료 |

[제안] 상태는 ACCEPT / REJECT / INCONCLUSIVE / INVALID로 분리한다. 통계적으로 유의하지 않음은 안전하다는 뜻이 아니고, 불확실성 때문에 채택하지 못한 것을 해롭다고 확정한 것과도 구별한다. 비열등성의 검정 방향 및 구간 해석은 FDA (2016)와 Piaggio 등 (2012)의 CONSORT 확장에 근거한다. https://www.fda.gov/media/78504/download ; https://jamanetwork.com/journals/jama/fullarticle/1487502 .

## 1. (a) 조작적 정의 — 무엇을 언제 판단하는가

### 1.1 서로 다른 두 의사결정

[제안] 시뮬레이션 안에서의 행동 선택과 시뮬레이션 밖에서의 정책 채택을 분리한다.

| 층위 | 결정 | 결정 시점에 사용 가능한 정보 | 사용 금지 |
|---|---|---|---|
| 온라인 정책 | 시점 t에서 배차/설비 조치/유지 여부 선택 | 관측된 재고, 차량 상태, 이미 공개된 작지·납기·센서, 현재까지의 관측 이력, 사전 배포 모델 | 미래 수요의 실제 실현값, 아직 발생하지 않은 고장의 정답, 평가자가만 아는 수명·원인, 보류판의 정답 |
| 오프라인 정책 채택 | 봉인한 후보 정책을 현재 기준 정책 대신 배포할지 | 사전 정의 계약, 독립 확인 표본의 완료된 로그, 버전 및 표본 추출 규칙 | 확인 결과를 본 후 허용폭·모집단·종료시점·후보를 바꾸기 |
| 오프라인 진단 | 왜 결과가 변했는지, 어떤 원인이 해결됐는지 분석 | 전체 로그, 주입 고장 정답, 반사실 실행 | 이 진단을 온라인에서 알 수 있는 입력인 것처럼 사용 |

수학적 표기:

$$a_t=\pi(I_t),\qquad I_t=\sigma(O_0,\ldots,O_t,a_0,\ldots,a_{t-1},X_{\rm pre})$$

여기서 \(a_t\)는 행동, \(\pi\)는 고정 정책, \(O_t\)는 시점 t에 관측 가능한 상태, \(X_{\rm pre}\)는 사전에 주어진 계획·설정, \(I_t\)는 정보집합이다. 실제 구현에서는 정보집합을 필드 허용목록과 timestamp 검사로 정의한다. 정책 내부에 예측 모델이나 what-if 실행을 넣을 수 있으나 예측 분포와 실제 미래 난수 스트림은 별개여야 한다. 이 수식은 프로젝트의 계약 정의이며, 임상 estimand에서 비교 처치와 사건 처리방식을 명시하는 접근을 적용한 것이다. https://www.fda.gov/media/148473/download .

### 1.2 배포 모집단과 추정대상(estimand)

[관행] ICH E9(R1) (2019 채택, FDA 2021 지침)는 효과를 정의할 때 비교 조건, 대상 모집단, 변수, 중간 사건 처리, 모집단 수준 요약을 명시하도록 한다. 의약 규제 지침이 TAKT에 법적 적용되는 것은 아니지만 비교 효과를 정의하는 좋은 틀이다. https://www.fda.gov/media/148473/download (§III.C).

| 속성 | TAKT 계약에 기록할 사항 |
|---|---|
| 비교 조건 | 기준판 정책 \(\pi_0\)와 후보 \(\pi_1\), 커밋/빌드 해시, 레버·시뮬레이터 버전, 동일 초기화 및 외생 입력 |
| 모집단 | 배포할 판·노선·공장·수요 부하·고장 유형 및 심각도·운전 상태·초기 재고·운영 기간의 결합 분포 \(P_*\) |
| 평가변수 | 통화 또는 동일 비용 단위의 총비용, 작지 정시율, 차단 건수, 고장 해결률, 법규 위반 등; 각각 분모와 방향 |
| 중간 사건 | 정책 실행 실패, 폴백, 자연 회복, 작업 미완료, 정지, 중도 오류 및 종료 시 잔존 물량 처리 규칙 |
| 요약 | 배포 분포에서 평균 비용 차이, 정시율 차이(pp), 희귀 사건 확률, 필수 층별 성능 및 위험 |

\(h\)는 사전에 정한 서로 배타적인 층(예: 판 × 고장/부하 유형), \(W_h=P_*(H=h)\ge0\), \(\sum_h W_h=1\)이다. \(i\)는 층 내 독립 실험 단위, \(Y_{ahi}\)는 팔 \(a\in\{0,1\}\)의 결과이다.

$$\Delta_Y = E_{P_*}[Y_1-Y_0]=\sum_h W_h E[Y_{1hi}-Y_{0hi}\mid h].$$

[제안] 여기서 판별 동일 가중치는 '판을 균등 선택하는 모집단'에 대해서만 맞는다. 실제 배포 주문량 가중, 운영시간 가중, 판 균등 가중은 서로 다른 estimand이다. 희귀 고장을 과대표집했다면 시뮬레이션의 표본 비중 \(n_h/\sum n_h\)을 배포 비중으로 쓰지 않는다. \(W_h\)는 운영기록 또는 사용자 지정 배포 시나리오로 봉인한다. 실제 TAKT \(W_h\): not found. 모르면 층별 결과 및 명시된 가상 혼합분포별 민감도만 보고하고 배포 평균을 확정하지 않는다. 층화 추정의 근거: Penn State STAT 506, Stratified Sampling, https://online.stat.psu.edu/stat506/Lesson06 .

### 1.3 독립 표본 단위

[확립] 한 실행의 틱, 차량, 주문, 센서 측정, 고장 사건들은 동일 네트워크 상태를 공유하므로 독립 표본이라고 자동 가정할 수 없다. 유한 종료 시뮬레이션에서는 초기화 규칙이 같고 독립 난수로 생성한 복제 실행의 요약값을 분석하는 것이 표준적이다. Averill M. Law (2015), Proceedings of the Winter Simulation Conference, pp. 1810–1819, https://informs-sim.org/wsc15papers/188.pdf .

[제안] 기본 단위는 같은 시나리오·외생 난수 실현값으로 실행한 기준/후보 한 **짝**이다. 같은 세계에서 발생한 고장 10건을 평가했다고 독립 n=10으로 세지 않는다. 여러 판이 같은 외생 충격을 공유하면 충격/시드 블록을 최상위 군집으로 둔다. 고정 스냅샷의 여러 조치 분기는 해당 스냅샷의 반복 관측이다. 시드 정수의 차이만으로 난수 독립성을 증명하지 않으며 스트림 분리·실현값 해시를 확인한다.

### 1.4 공장·물류에 대한 구체적 목표

[내부] 프로젝트 브리프에 따르면 Leipzig 판은 24,780틱(틱당 30초, 약 8.6일), 작지에는 release·quantity·due가 있으며 총비용에 정지/지각/트럭/재고 등이 포함된다. AMS는 주입 고장의 실제 해결과 경제성을 함께 평가한다. 이 수치의 외부 원문은 not found(첨부 00-PROJECT-BRIEF.md 및 01-FACTORY-SIM-BRIEF.md). 다음 계약은 이 구조를 사용하지만 내부 측정값이 확정되었다고 가정하지 않는다.

## 2. (b) 지표의 수학적 정의 및 표준 검정

### 2.1 주 비용: 전체 기간에 대한 완결 장부

[제안] 동일 시점 \([0,T]\) 및 동일 초기 상태와 외생 수요에서 다음 비용을 계산한다.

$$C_{ahi}=C_{\rm idle}+C_{\rm late,accrued}+C_{\rm truck}+C_{\rm holding}+C_{\rm other}.$$

$$C_{\rm idle}=\sum_{t=0}^{T-1}\sum_p r_p\,I_{p,t}.$$

\(I_{p,t}\in\{0,1\}\)는 공장 p가 계약에서 정한 수요 및 재료 결핍 조건으로 배치를 시작하지 못한 틱의 표시, \(r_p\)는 비용 단위/틱이다. 단가가 시간당이면 30초를 시간 단위로 환산한다. 중복 정지 원인 귀속은 사전에 고정한다.

$$C_{\rm late,accrued}=\sum_{j:r_j\le T}q_j v_j[\min(c_j,T)-d_j]_+,\qquad [x]_+=\max(x,0).$$

\(j\): 작지의 외생 고유 ID, \(r_j\): release tick, \(d_j\): due tick, \(q_j\): 계약상 작지 수량, \(v_j\): 비용 단위/(수량·틱), \(c_j\): 실제 완료 tick(미완료면 \(+\infty\)), \(T\): 종료 tick. 기존 장부가 완료 시점에 한 번 전량을 청구하는 방식이고 run 시작 전 지각분이 없다면, 위 값은 완료분 장부에 종료시점 미완료분의 누적 지각을 더한 값이다. 기초 미지급 비용이 있다면 종료 누적분에서 시작 잔액을 빼 해당 기간 증가분만 평가한다. 부분완료별 청구가 실제 계약이라면 작지 전량이 아니라 미완료 수량을 시간 적분해야 하며 두 정의는 다르다.

예: 수량 10, 단가 1 비용/(개·틱), 납기 90, 종료 100, 미완료 작지는 종료까지 100 비용을 발생시킨다. 동일 작지를 95에 완료하면 50이다. 완료 시 청구만 하는 장부는 첫 사례를 0으로 기록하므로 순서를 뒤집을 수 있다. 이는 산식에서 나온 반례이며 실측값이 아니다. 미래 미완료 부채 전체를 추정하려면 별도 종료가치나 동일 수요 코호트의 drain 시험을 사전 정의한다. 종료 후 추가 비용을 본 지표와 중복 합산하지 않는다. 이 설계의 근거는 관측 기간과 중간 사건 처리를 명시하는 ICH E9(R1), https://www.fda.gov/media/148473/download , 유한 기간 평가 Law (2015), https://informs-sim.org/wsc15papers/188.pdf ; 자동차 inbound에 맞춘 정확한 종료가치 계수의 공개 검증: not found.

절대 비용 차이 \(D^C_{hi}=C_{1hi}-C_{0hi}\), \(\Delta_C=E_{P_*}D^C\) (비용 단위/동일 기간). 작은 값이 좋다. \(\eta_C\ge0\)는 최소 가치 있는 절감액. 우월성 가설:

$$H_{0C}:\Delta_C\ge-\eta_C,\qquad H_{1C}:\Delta_C<-\eta_C.$$

$$U_C=\widehat{\Delta}_C+t_{1-\alpha,\nu}SE_C;\qquad {\rm PASS}_C\iff U_C<-\eta_C.$$

\(t\)는 Student t 분위수, \(\nu\)는 자유도, \(SE_C\)는 효과량 추정의 표준오차, \(\alpha\)는 단측 제1종 오류 한도. \(\eta_C=0\)이면 비용 우월성, 양수면 실무적으로 의미 있는 절감 요구이다.

비율로 보고할 때:

$$R_C=\frac{E_{P_*}C_1-E_{P_*}C_0}{E_{P_*}C_0},\quad E_{P_*}C_0>0.$$

이는 개별 짝 상대차이 \(E[(C_1-C_0)/C_0]\)와 일반적으로 다르다. 기준 비용의 작은 값 또는 0을 임의 제거하지 않는다. 사전에 최소 절감비율 \(r>0\)을 정하면 \(E[C_1-(1-r)C_0]<0\)을 검정하는 선형 대비를 사용해 비율 분모 변동과 짝의 공분산을 보존할 수 있다. 상대효과 CI는 짝/층 단위 bootstrap 또는 적절한 비율 추론을 별도 사용한다. [제안 및 유도] 검정 근거: FDA NI (2016), https://www.fda.gov/media/78504/download ; 짝 평균 검정 SciPy, https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html .

[주의] 후보가 비용을 더 써도 물리적 고장 해결이 개선되면 채택하려는 별도 과제라면, 원래 계약을 '해결률 우월성 + 비용 비열등성'으로 사전 등록한다. 비용 주 지표인 Q122의 결과가 마음에 들지 않는다는 이유로 사후 변경하면 안 된다.

### 2.2 서비스 가드레일: 비열등성 검정

[확립] '악화가 발견되지 않았다'는 가설 \(H_0:\Delta=0\)을 기각하지 않은 것일 뿐, 지정 허용폭 이내라는 증거가 아니다. 비열등성은 악화를 귀무가설에 두고 그 경계를 배제한다. 출처: FDA, Non-Inferiority Clinical Trials to Establish Effectiveness (2016), https://www.fda.gov/media/78504/download ; Gilda Piaggio, Diana R. Elbourne, Stuart J. Pocock, Stephen J. W. Evans, Douglas G. Altman, CONSORT Group (2012), JAMA 308(24):2594–2604, https://doi.org/10.1001/jama.2012.87802 .

정시율의 고정 분모:

$$J_{hi}=\{j:0\le d_j\le T,\ j\text{는 사전 정의한 동일 외생 수요 코호트}\},\quad N_{hi}=|J_{hi}|.$$

$$O_{ahi}=\frac{\sum_{j\in J_{hi}}\mathbf1(c_{aj}\le d_j)}{N_{hi}}.$$

미완료·차단·취소는 분모에서 지우지 않고 정시 성공 0으로 처리한다(정상적인 외생 취소는 양 팔 동일 규칙). \(N_{hi}=0\)인 판은 해당 지표에 대해 정의 불가능: 사전 설계상 기회가 없다고 표시하고 임의로 100%를 부여하지 않는다. 이 프로젝트의 정시율은 작지 기준이며 실제 수량 충족 또는 전체 고객 OTIF와 혼동하지 않는다. 수량 기준을 원하면 분자·분모 모두 수량으로 정의한 별도 지표이다.

[제안] 악화가 양수가 되도록 모든 지표 방향을 맞춘다.

$$D^{O}_{hi}=O_{0hi}-O_{1hi},\quad \Delta_O=E_{P_*}D^O.$$

\(O\)와 \(\Delta_O\)는 비율, \(100\Delta_O\)는 percentage point(pp). 허용폭 \(m_O>0\)에 대해:

$$H_{0O}:\Delta_O\ge m_O,\quad H_{1O}:\Delta_O<m_O,$$

$$U_O=\widehat{\Delta}_O+t_{1-\alpha,\nu}SE_O,\quad {\rm PASS}_O\iff U_O<m_O.$$

예: \(m_O=0.01\)은 정시율이 1pp보다 더 하락하지 않는다는 비열등성 경계이다. 상대 1% 하락과 다르다. 기준 90%, 후보 89%는 -1pp, 상대 -1.11%이다(산술 예시).

판당 평균 정시율(판/시드 균등)과 작지당 정시율(작지 가중)은 다르다. 후자를 주 estimand로 정할 때:

$$O_a^{\rm order}=\frac{\sum_hW_hE[K_{ahi}\mid h]}{\sum_hW_h E[N_{hi}\mid h]},\qquad K_{ahi}=\sum_{j\in J_{hi}}\mathbf1(c_{aj}\le d_j).$$

분모가 공통이고 정책과 무관한 경우 \(m_O\) 경계를 검정하기 위한 짝 대비는 \(K_0-K_1-m_ON\) (건/실행)이다. 이 대비의 배포 평균 단측 상한이 0 미만이면 주문가중 정시율의 비열등성을 입증한다. 프로젝트 계약에서 어떤 분모를 쓰는지 반드시 선택한다. ICH E9(R1)의 효과 요약 정의: https://www.fda.gov/media/148473/download . 위 식은 그 원칙을 바탕으로 직접 유도한 프로젝트 정의다.

| 가드레일 | 악화 방향/정의 | 후보 허용폭 단위 |
|---|---|---|
| 정시율 | \(O_0-O_1\) | pp |
| 미완료율 | 종료 미완료 작지 수/동일 release·due 코호트 분모, 후보−기준 | pp |
| 처리량 | 기준 정상 완료수−후보 정상 완료수, 동일 기간/분모 | 개/시간 또는 개/실행 |
| 품질 | 고정 검사 코호트의 불량률 후보−기준 | pp |
| 고장 해결 | 기준 실제 해결률−후보 실제 해결률, 사전 정의 고장 집합 분모 | pp |
| 자원 | 에너지/비용 등 후보−기준, 동일 경계 | kWh/기간 또는 통화/기간 |

[제안] 위에서 실제로 채택에 필수인 것만 사전 선언한다. 모든 숫자를 가드레일로 지정하는 대신 탐색·진단 지표와 구분한다. 각 지표의 허용폭은 §4의 방법으로 승인한다. TAKT 전 업종 공통의 검증된 허용폭: not found.

### 2.3 짝지은 신뢰구간: 공통난수(CRN)

[확립] Glasserman & Yao (1992), Management Science 38(6):884–908, 공통난수 연구는 두 결과의 공분산이 양수이면 차이의 분산이 작아짐을 설명하며, 모든 시스템에서 분산 감소가 보장되는 것은 아니다. https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

$$D_i=Y_{1i}-Y_{0i},\quad \bar D=\frac1n\sum_iD_i,\quad s_D^2=\frac1{n-1}\sum_i(D_i-\bar D)^2.$$

$$\operatorname{Var}(D_i)=\sigma_1^2+\sigma_0^2-2\operatorname{Cov}(Y_{1i},Y_{0i}),\quad SE(\bar D)=s_D/\sqrt n.$$

$$U=\bar D+t_{1-\alpha,n-1}\frac{s_D}{\sqrt n}.$$

짝 차이가 독립 정규이면 t 구간은 정확하고, 충분히 큰 독립 표본의 유한분산 조건에서는 근사적으로 사용할 수 있다. 심한 왜도·극단값·작은 n·희귀사건의 0분산이면 검정의 실제 크기와 구간 포함률을 별도 확인한다. Law (2015), https://informs-sim.org/wsc15papers/188.pdf ; SciPy paired t, https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html .

[제안] 동일한 seed 숫자뿐 아니라 같은 외생 사건에 같은 난수를 배정한다. 예를 들어 수요/고장/이동 변동은 서로 독립 스트림을 만들고 외생 사건 ID·시간 인덱스로 키를 부여한다. 후보의 다른 행동 횟수가 모든 난수 호출을 밀어버리지 않도록 한다. 정책 자체의 탐색 난수는 별도 분리한다. 두 팔 실행 순서를 섞고 상태 캐시 격리, 동일 정책 재생(A/A) 검사를 한다. CRN 상관계수와 짝 차이 분포를 기록하며, 상관이 음수라고 사후에 독립 검정으로 바꾸지 않는다.

### 2.4 층화 및 희귀 원인 과대표집

독립 층별 복제를 사용하고 \(W_h\)가 고정되어 있으면:

$$\hat\Delta=\sum_{h=1}^{H} W_h\bar D_h,\qquad \widehat{\mathrm{Var}}(\hat\Delta)=\sum_{h=1}^{H} W_h^2\frac{s_h^2}{n_h}.$$

\(n_h\)는 해당 층에서 독립인 짝 수, \(s_h^2\)는 차이의 표본분산. 이는 층별 독립 생성이라는 전제의 초모집단 형태이다(유한 모집단 비복원 추출에서는 별도 유한모집단 보정). \(v_h=W_h^2s_h^2/n_h\)로 두면 Welch–Satterthwaite 근사 자유도 \(\nu=(\sum_hv_h)^2/\sum_h[v_h^2/(n_h-1)]\)를 사용 가능하다. 정규 근사/층간 독립이 의심되면 최상위 시드 군집 단위 재표집 또는 사전 검증한 구간 방법을 적용한다. 층화 평균/분산의 공식 근거: Penn State STAT 506, https://online.stat.psu.edu/stat506/Lesson06 ; 시뮬레이션 독립 복제 근거: Law, https://informs-sim.org/wsc15papers/188.pdf . 자유도는 위 분산성분으로부터 구성하는 표준 t 근사이며 실제 오류율을 검증할 대상이다.

예시(가상): 정상 고장 없음/일상 부하 층 A의 실제 비중 0.9, 희귀 고장 층 B 비중 0.1, 비용차 \(-10,+30\) 비용 단위/실행. 시험에서 두 층을 같은 수로 뽑으면 단순 평균은 +10, 배포 가중 평균은 -6이다. 그렇다고 B의 큰 손해를 숨겨도 된다는 뜻은 아니다. B를 필수 보호 층으로 사전에 지정하면 해당 층 가드레일도 통과해야 한다. \(W_h\)가 추정값이라면 이를 고정으로 간주한 구간은 조건부 구간일 뿐이며, 운영 모집단 표본의 불확실성도 공동 bootstrap 또는 가중치 민감도로 전파한다. 배포 지지집합에 있는 층에서 표본이 0이면 배포 전체 주장 불가.

[제안] AMS의 원인별 주입 사례 수는 실험 설계상의 빈도이며 실제 고장 발생률이 아니다. 원인 유형이 중첩되면 계층적 우선순위 또는 결합 strata로 중복 집계를 막는다. 자연 회복되는 사건도 원래 지정 고장 코호트에 남기고, 후보가 조치를 추천한 사건만 골라 분모를 만드는 것을 금지한다. 실제 배포 발생률: not found. 위험군은 표본 가중치로 희석하지 않고 별도 안전 합격 조건으로 처리한다.

## 3. 다중 지표 결합: 제1종 오류, 검정력, 공유 기준판

### 3.1 교집합-합집합 검정(Intersection–Union Test, IUT)

[확립] 비용과 모든 필수 가드레일이 함께 통과해야 한다면 합격 대립가설은 각 대립가설의 교집합이고 불합격 귀무가설은 적어도 하나의 실패 조건의 합집합이다.

$$H_0=H_{0C}\cup\bigcup_{g=1}^{G}H_{0g},\quad H_1=H_{1C}\cap\bigcap_{g=1}^{G}H_{1g}.$$

$$A_{\rm stat}=\mathbf1(U_C<-\eta_C)\prod_{g=1}^G\mathbf1(U_g<m_g).$$

귀무가설이 참이면 최소 하나의 \(H_{0k}\)가 참이다. 모든 조건을 통과하는 사건은 그 참인 귀무가설을 기각하는 사건의 부분집합이다. 따라서 각 검정이 수준 \(\alpha\)를 지키는 한:

$$P_{H_0}(A_{\rm stat}=1)\le P_{H_{0k}}(\text{reject }H_{0k})\le\alpha.$$

구성 검정의 상관구조를 몰라도 성립한다. 이는 하나의 사전 정의된 후보/하나의 논리곱 채택 결정에 대한 보장이다. 모든 개별 구간이 동시에 \(1-\alpha\)의 포함률을 갖는다는 뜻도 아니고, 별도 다중 개선 주장을 마음대로 발표할 수 있다는 뜻도 아니다. Schultzberg, Ankargren, Frånberg (2024), §3.2 Lemma 3.2, https://arxiv.org/pdf/2402.11609 ; FDA (2022), co-primary endpoints, https://www.fda.gov/media/162416/download .

### 3.2 성공 지표 중 하나만 골라 통과하거나 여러 후보 중 하나를 채택할 때

[확립] '비용·처리량·해결률 중 아무거나 좋아도 된다'와 '비용을 반드시 개선하고 모든 가드레일을 통과해야 한다'는 오류 구조가 다르다. 첫 번째는 하나 이상의 성공을 고르는 union-intersection 문제이며, 예를 들어 M개 성공 검정에 Bonferroni \(\alpha/M\)를 적용할 수 있다. 두 번째는 IUT이다. https://arxiv.org/pdf/2402.11609 (§3.2).

[제안] K개 후보 정책의 사전등록 계약을 동일 자료에서 각각 시험한 뒤 통과 후보 중 하나를 고른다면, 개별 후보 계약 p값 \(p_k=\max(p_{C,k},p_{1,k},\ldots,p_{G,k})\)를 만든다. 안전 및 품질 실패는 p=1 또는 별도 veto로 처리한다. 전 후보에 대한 거짓 채택을 통제하려면 후보당 \(\alpha/K\)로 비교하거나 Holm 보정을 쓴다. Holm: 정렬된 p값 \(p_{(j)}\le\alpha/(K-j+1)\) 순서로 기각하며 처음 실패 시 중단. Sture Holm (1979), Scandinavian Journal of Statistics 6:65–70, https://www.jstor.org/stable/4615733 ; 서지 및 초록 https://bibbase.org/network/publication/holm-asimplesequentiallyrejectivemultipletestprocedure-1979 . 실제 대규모 탐색에서 후보가 자료에 의존해 새로 만들어지면 단순히 최종 개수 K를 세는 것만으로 해결되지 않는다.

### 3.3 기준판 재사용

동일 독립 대조군 \(B\)를 여러 후보 \(A_k\)에 공유하면 \(D_k=A_k-B\)들의 공분산은 일반적으로 0이 아니다.

$$\operatorname{Cov}(D_k,D_l)=\operatorname{Cov}(A_k,A_l)-\operatorname{Cov}(A_k,B)-\operatorname{Cov}(B,A_l)+\operatorname{Var}(B).$$

세 팔이 모두 독립인 단순 공유 대조군에서는 마지막 항만 남는다. CRN이 더해지면 앞의 항도 존재한다. 이는 공분산 선형성으로 직접 유도한 식이다. Dunnett (1955), JASA 50:1096–1121은 여러 처치와 공통 대조군의 비교를 다룬 고전적 방법이다. https://doi.org/10.1080/01621459.1955.10501294 . SciPy Dunnett 구현은 독립 표본 모형이므로 시드별로 완전 짝지은 본 프로젝트에 그대로 넣는 것은 부적절하다. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html .

[제안] 기준판의 재사용은 데이터 관리 최적화이지 독립 증거를 늘리는 수단이 아니다. (1) 기준 실행의 시드·판·엔진·장부 해시가 같은 경우에만 재사용, (2) 여러 후보의 차이 벡터를 최상위 시드 블록째 보존, (3) 보수적인 Holm/Bonferroni 또는 별도로 검증한 paired max-T/동시 bootstrap 사용, (4) 탐색 결과에 따라 조정한 후보는 새로운 확인 세트에서 단독으로 검사한다. 공유 기준판의 비용이 잘못됐을 경우 해당 기준을 쓰는 모든 판정에 무효 전파한다.

### 3.4 전체 검정력은 별도 설계 대상

[확립] \(M=1+G\)개의 필수 통계 조건이 있다면 계획 대립가설에서 각 조건 실패확률을 \(\beta_j\)로 두어 합집합 상계를 적용할 수 있다.

$$P(\text{all statistical gates pass})\ge1-\sum_{j=1}^M\beta_j.$$

상관을 모르는 보수적 계획으로 전체 실패 위험 \(\beta_*\)를 M개로 나누어 \(\beta_j=\beta_*/M\)을 쓴다. 예: M=4, 목표 전체 검정력 0.80이면 각 조건의 설계 검정력 0.95 이상. 독립이며 각 검정력 0.80일 경우 전체는 \(0.8^4=0.4096\)이다(수학적 예시). Spotify 연구와 FDA의 공동 일차 지표 설명은 이 검정력 문제에 부합한다. https://arxiv.org/pdf/2402.11609 ; https://www.fda.gov/media/162416/download .

정규 근사 표본 설계:

$$n_j \simeq \left[\frac{(z_{1-\alpha}+z_{1-\beta_j})\sigma_{D,j}}{b_j-\Delta_{j,\rm plan}}\right]^2,\quad b_j-\Delta_{j,\rm plan}>0.$$

\(b_j=-\eta_C\) 또는 \(m_j\) (허용 경계), \(\Delta_{j,\rm plan}\)은 사전 가정한 참 효과, \(\sigma_{D,j}\)는 독립 짝 차이의 모집단 표준편차(탐색 파일럿에서 추정), \(z\)는 표준정규 분위수. 각 n을 올림하고 최대값 및 안전 위험에 필요한 n을 충족한다. 예: \(\alpha=0.025,\beta_j=0.05,\sigma_D=0.02\) (2pp), \(b-\Delta_{\rm plan}=0.01\) (1pp)이면 정규근사 \(n\simeq52\)짝(올림). 이 수는 제안 가정으로 산출한 값이며 문헌의 자동차 실측 표본수가 아니다. 층화는 \(\sum_h W_h^2\sigma_{hj}^2/n_h\)로 표본 계획을 반복한다. 실제 파일럿 SD 및 전체 계약 검정력: not found.

안전 0건 조건도 검정력을 줄인다. 각 독립 실행에서 새 위반이 발생할 확률이 p이면 n개 전부 0일 확률은 \((1-p)^n\)이다. 통계 gate의 80% 목표가 자동으로 전체 안전 포함 판정의 80%가 되지 않는다. 의도한 무관용 조건이므로 안전 조건을 완화해 검정력을 맞추는 대신 목표 위험 수준, 비용 및 안전의 사전 대립가설을 명시한다. Hanley & Lippman-Hand (1983), https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf .

### 3.5 연속 모니터링과 보류판

[확립] 고정 표본 t 검정을 매 시드 추가 시점에 보고 유의해지는 순간 종료하면 원래 제1종 오류 보장은 일반적으로 유지되지 않는다. Johari, Koomen, Pekelis, Walsh (2021 online, 2022 issue), Operations Research 70(3):1806–1821, https://doi.org/10.1287/opre.2021.2135 은 A/B 테스트의 always-valid inference를 제안한다. Dwork, Feldman, Hardt, Pitassi, Reingold, Roth (2015), Science 349:636–638은 적응적 자료 분석과 보류 자료의 반복 사용 문제를 다룬다. https://doi.org/10.1126/science.aaa9375 ; https://pubmed.ncbi.nlm.nih.gov/26250683/ .

[제안] 가장 간단한 v1은 고정 표본 설계와 한 번의 확인 판정이다. 위험한 사건 발견 시 즉시 중지·거부할 수 있다(채택 사건을 좁히는 veto). 다만 반대로 좋은 결과 발견 시 조기 ACCEPT는 금지한다. 중간 무익성 중단이 있으면 해당 정책은 그 계약에서 승인받지 못하며 표본수와 검정력 영향을 명시한다. 성공 조기 중단이 필요한 v2는 사전 지정 group sequential/alpha-spending 또는 타당한 confidence sequence를 별도로 교정한다. 보류판 결과를 보고 레버를 바꾸면 해당 판은 이제 개발 자료이며 신규 봉인 확인 집합이 필요하다. 어떤 반복 사용 기법도 원리와 구현 없이 단순 재시험을 정당화하지 않는다.

## 4. (c) 비열등성 허용폭의 선정과 문헌 수치

### 4.1 임상에서 가져올 것: 허용폭의 근거, 가져오지 않을 것: 허용폭 자체

[관행] FDA 2016 NI 지침에서 M1은 현재 대조 처치의 효과가 유지된다는 조건 아래 과거 자료로 보수적으로 정한 비교 효과이고 M2는 실질적으로 허용 가능한 효과 손실로서 M1 이하이다. historical constancy와 assay sensitivity를 점검한다. https://www.fda.gov/media/78504/download (특히 §III, §V, 문서 p.28).

[제안] 물류에서 현재 기준 정책 \(\pi_0\)가 의미 있는 약한 대조(예: 제한된 규칙 또는 알려진 열등 정책) \(\pi_{\rm weak}\)에 비해 정시율 효과를 유지한다는 별도 근거가 있다면:

$$M_1=\max(0,L_{\rm history}(\Delta_{\rm baseline\;benefit})),\quad m_O=\min(m_{\rm SLA},(1-\rho)M_1,m_{\rm capacity}).$$

\(L_{\rm history}\): 독립 과거 실험의 보수적 효과 하한, \(\rho\in[0,1]\): 유지해야 할 효과 비율, \(m_{\rm SLA}\): SLA상 여유(pp에 대응), \(m_{\rm capacity}\): 공장 수용 가능 손실. 모든 항은 같은 단위/모집단/기간에서 비교한다. 이는 FDA 논리의 유추이지 규제 절차의 그대로 적용이 아니다. 효과 보존이 목적이 아니라 단순 현재 서비스 대비 허용손실이 목적이면 M1이 필수는 아니다. 약한 대조 효과 자료가 없거나 기준 효과 하한이 0 이하라면 그 자료로 양의 허용폭을 정당화하지 않는다. 실제 TAKT SLA, 승인된 \(\rho\), \(M_1\): not found.

허용폭은 결과를 보기 전에 선정한다. 사업 담당자가 감수 가능한 고객 손실·라인 정지·납기·품질의 실제 단위로 서명한다. 표준오차가 커서 통과가 어렵다고 m을 확대하지 않는다. 절대 SLA 하한 자체가 중요한 경우 상대 기준 대비 NI와 절대 SLA 충족을 동시에 요구한다. 근거: FDA NI, https://www.fda.gov/media/78504/download ; CONSORT NI, https://jamanetwork.com/journals/jama/fullarticle/1487502 .

### 4.2 확인된 수치, 적용 조건

| 문헌/구분 | 보고 수치 | 해당 조건 | TAKT에 전이 |
|---|---|---|---|
| FDA (2016), 공식 비구속 지침 [관행] | 심혈관 결과시험에서 M2=50% of M1이 통상적인 선택; 항생제에서 절대 위험차 10–15%p 선택 사례; fixed margin 접근의 통상 95%-95% CI | 비교약 효과와 임상적 중요성·질환에 종속 | 숫자 전이 금지. 효과보존 및 사전 판단 논리만 전이. https://www.fda.gov/media/78504/download (문서 p.28) |
| Pong, Urner, Fowler, Mitsakakis, Seto, Hutchison, Science, Daneman (2021), BMJ Open 11:e044480 [관측 연구] | 111시험, 절대 위험차 허용폭 중앙값 9%p, IQR 4.2–10%p; 기준 위험 대비 상대 허용 경계 중앙값 1.5, IQR 1.3–1.7; 절대 범위 0.4–30%p | 1989–2019의 사망 단독 또는 사망 포함 복합 결과의 약물 NI 연구; 사망만 일차인 시험은 일부 | 넓은 폭은 정당화가 아니라 문제 제기의 근거. 산업 정시율 표준 폭 아님. https://pubmed.ncbi.nlm.nih.gov/33879485/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8061825/ |
| Schultzberg, Ankargren, Frånberg (2024), arXiv [방법 원저] | S=G=5, D=Q=2, 각 설정 100,000회 Monte Carlo, \(\alpha^+=\alpha^-=0.05,\beta=0.2\); 독립/0.99 상관 등 설정 | 알려진 분산 z 검정과 조기 악화·품질 검정의 모의 실험 | 논리와 검정력 실험을 전이. 실제 시뮬레이션의 비용/정시율 SD와 허용폭은 다름. https://arxiv.org/pdf/2402.11609 (§5) |
| FDA (2022), 복수 endpoint [관행] | 공동 일차 endpoint에서 목표 \(\alpha=0.05\)일 때 각 검정 0.06/0.07로 올리는 제안은 수용하지 않음 | 모든 필수 질환 측면에 효과 입증 요구 | 검정력 부족 해결을 위해 임의 alpha 인상 금지. https://www.fda.gov/media/162416/download (문서 p.9) |
| Hanley & Lippman-Hand (1983), JAMA 249(13):1743–1745 [확립] | 0/n에 대한 95% 단측 상한 \(3/n\) 근사, n이 약 30 이상일 때 근사 사용 | 독립 동일 Bernoulli 관측 | 신규 차단/법규 위반이 0이어도 위험 0이 아님. https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf |
| 자동차 inbound 정책 채택에 쓰이는 범산업 NI 비용/OTIF/차단 기준 | not found | 공개 실측·정책 계약이 필요 | 내부 운영 책임자가 사전 승인할 것 |
| 희귀 고장 종류별 실제 배포 빈도, 시드 짝 표준편차, 비용 단위별 안전 한도 | not found | TAKT 운영 데이터 필요 | 가상 범위로 배포 합격 주장 금지 |

[논쟁] 임상 NI에서도 기준 위험이 작을 때 같은 절대 허용폭이 큰 상대 위험 증가를 허용할 수 있다. Pong 등은 넓은 허용폭을 문제로 지적했다. 따라서 '관측된 일반적 허용폭'과 '적절한 허용폭'은 다르다. https://pubmed.ncbi.nlm.nih.gov/33879485/ .

[제안] 첫 계약의 예시: 비용 최소 절감 2% (기준 기대비용 대비), 정시율 허용손실 1pp, 종료 미완료율 허용증가 0.5pp, 신규 차단·법규 위반 0건, 단측 \(\alpha=0.025\), 통계 gate 목표 검정력 0.80. 이 값들은 **설명·시험을 위한 임의 제안**이며 운영 승인값·표준값이 아니다. 현장 계약이 비용 증가 0.5% 허용과 서비스 우월성을 요구한다면 다른 주 지표 계약을 고정한다.

## 5. 안전성 무관용과 0건의 통계적 의미

### 5.1 신규 차단은 순증가가 아니라 ID 집합 차이로

[제안] \(B_{ahi}=\{j:j\text{가 사전 정의된 차단 상태에 도달한 공통 작지 ID}\}\). 차단의 기준은 예컨대 복구 불가능 상태, 지정 지속시간 초과, 종료 시 영구 진행 불능 등 로그에 명시된 상태 기계와 시간 규칙으로 봉인한다. 단순 대기, 납기 미준수, 재고 부족은 별개 지표로 기록한다. 실제 blocked 이벤트의 엔진 정의: not found.

$$N^{\rm new}_{hi}=|B_{1hi}\setminus B_{0hi}|=\sum_{j\in J_{hi}^{\rm eligible}}\mathbf1(b_{1j}=1,b_{0j}=0).$$

$$N^{\rm rescued}_{hi}=|B_{0hi}\setminus B_{1hi}|,\quad
|B_1|-|B_0|=N^{\rm new}-N^{\rm rescued}.$$

예: 기준에서 차단 5건을 후보가 해결하더라도 다른 작지 1건을 새로 차단했다면 순차단은 -4이나 신규 차단은 1건, 무관용 gate는 실패한다. 외생 ID가 대응하지 않는 경우 신규 0으로 간주하지 않고 INVALID 또는 사전 정의된 별도 코호트 처리. 반복 이벤트에 대해서는 작지 고유 건수와 이벤트 건수, 지속시간을 구분한다.

법규 위반도 유형, 차량/운전자 ID, 위반 시점과 연속구간 등 사전 정의된 매칭 또는 절대 금지 규칙을 둔다. 후보에 남은 기존 위반을 허용하는 '신규만 0' 규칙과 후보의 모든 위반을 금지하는 절대 안전 규칙을 구별한다. 법규처럼 절대 위반 금지라면 기준판에 있던 위반도 후보에서 허용하지 않는다.

$$A_{\rm hard}=\mathbf1\{\sum_{hi}N^{\rm new}_{hi}=0\}\cdot\mathbf1\{\sum_{hi}V_{1hi}^{\rm prohibited}=0\}.$$

\(V_{1hi}^{\rm prohibited}\)는 후보의 절대 금지 위반 수. 이는 정책 계약상의 정확한 논리식이며 비용과 교환되지 않는다. 관측 위험과 관련된 외부 근거: Hanley & Lippman-Hand (1983), https://doi.org/10.1001/jama.1983.03330370053031 . 자동차 inbound에서 어떤 차단을 '0 tolerance'로 해야 하는지 정한 공개 실증 연구: not found.

### 5.2 0건 관측 ≠ 모집단 위험 0

[확립] 독립 동일 분포의 n개 복제 실행에 대해 \(Z_i=\mathbf1(N_i^{\rm new}>0)\), \(Z_i\sim{\rm Bernoulli}(p)\)라 하자. n회 모두 0의 확률은 \((1-p)^n\)이다. 관측 0건에서 exact 단측 \(1-\alpha_s\) 상한은:

$$p_U=1-\alpha_s^{1/n}.$$

95%에서는 \(p_U\approx-\ln(0.05)/n\approx3/n\). 위험 상한 목표 \(p_{\max}>0\)에 대해 0건만 관측할 때 필요한 최소 표본은:

$$n\ge\left\lceil\frac{\ln(\alpha_s)}{\ln(1-p_{\max})}\right\rceil.$$

\(p\)의 단위는 **독립 실행 중 신규 차단을 1건 이상 경험할 확률**이다. 주문별 확률·운전자별 사고율·시간당 발생률이 아니다. Hanley & Lippman-Hand (1983), JAMA, https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf ; SciPy exact binomial, https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html .

| 모두 0건인 독립 실행 n | 95% 단측 위험 상한(계산) | 해석 |
|---:|---:|---|
| 15 | 18.10% | 15짝 0건은 위험이 낮다는 정밀한 증거 아님 |
| 30 | 9.50% | 희귀 사고 보장을 주장하기 어려움 |
| 100 | 2.95% | 여전히 1% 상한에는 부족 |
| 299 | 0.997% | 1% 이하 목표에 도달 |
| 2,995 | 약 0.100% | 0.1% 이하 목표에 도달 |

위 표는 문헌의 binomial 공식으로 직접 계산한 것이며 실제 TAKT 수치가 아니다. \(\alpha_s=0.025\)의 97.5% 단측 상한을 계약에 사용하면 1% 목표에는 최소 368개, 0.1% 목표에는 3,688개 독립 복제가 필요하다(공식 계산). 안전 관측 무관용과 통계적 위험 한도는 다른 요구이며 진정한 p=0을 유한 무작위 시험으로 입증할 수 없다.

[제안] 양 팔에 차단이 없는 주문이 10만 건이라 해도 하나의 네트워크 시드 안에서 관측했다면 위 식의 n을 10만으로 놓지 않는다. 독립 복제/시드 블록이 n이다. 사건에 노출된 주문이 없으면 n 또는 노출량에 대한 의미가 다르므로 stress coverage를 확인한다. 특정 고장층의 위험 상한은 그 층의 독립 n_h에서 구한다. 실제 배포 혼합 위험 \(p_*=\sum_hW_hp_h\)를 보고할 때 층별 동시 상한을 위해 \(\sum_h\alpha_h\le\alpha_s\)로 배분하고:

$$p_{*,U}=\sum_hW_h(1-\alpha_h^{1/n_h})\quad(\text{각 층 0건 관측}).$$

층별 고정 과대표집을 한 데이터를 IID 배포표본인 것처럼 pooled binomial에 사용하지 않는다. \(W_h\) 불확실하면 상한도 범위로 보고한다. 반대로 독립 IID 배포 모집단에서 직접 뽑은 안전 표본은 pooled exact bound를 사용할 수 있다. 이 가중 상한은 binomial 상한과 Bonferroni의 합집합 부등식에서 직접 도출한다. https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf ; https://online.stat.psu.edu/stat506/Lesson06 .

[제안] p가 정확히 0이어야 하는 안전 요구는 통계 판정과 별개로 정책의 행동 제약, 불변식 검사, 검증 가능한 범위의 exhaustive/model checking, 운영 중 fail-safe가 필요하다. 무한 또는 모델 밖 상태까지 검증했다고 표시하지 않는다. 자동차 실물 공장의 신규 차단을 완전히 배제하는 공개 보편 증명/운영 보증: not found.

## 6. 데이터 무결성·내적 타당성·실험 실패

[관행] Fabijan, Gupchup, Gupta, Omhover, Quin, Vermeer, Dmitriev (2019), KDD, Diagnosing Sample Ratio Mismatch in Online Controlled Experiments, 실험의 예상/실제 배정 비율 불일치를 품질 문제의 신호로 다룬다. https://www.kdd.org/kdd2019/accepted-papers/view/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonom .

[제안] TAKT는 무작위 사용자 배정이 아니라 완전 짝 비교이므로 SRM 카이제곱 검정을 그대로 쓰는 대신 정확한 짝 완전성을 검사한다. 실행 전에 manifest의 예상 key 집합과 실제 key 집합의 정확한 일치를 요구한다. 결측 시드를 조용히 제외하지 않는다.

| 검사 | 통과 조건 |
|---|---|
| A/A | 동일 정책·외생 입력·빌드·초기 상태에서 결정적 재생 가능 시 사건/비용/안전 해시 동일 |
| A/B key | (scenario_id, fault_stratum, seed_block_id, replication_id, arm) 유일, 각 짝에 정확히 2개 팔 |
| 입력/정책 시간 | 외생 trace hash와 공통 기회집합 일치; 온라인 정책에서 미래/고장 정답 접근 없음 |
| 장부 | 총비용 성분 합 일치, 종료 미완료 지각 처리, 분모 고정 및 NA 처리 |
| 처리 실패 | 후보 자체의 실패는 결과로 기록; 계측 고장/외생 시스템 실패는 INVALID 및 사전 정의된 동일 재실행 절차 |
| 민감도 | 의도적으로 악화시킨 후보에서 가드레일/안전 계측이 이를 탐지해야 함 |
| 보류판 | 학습·튜닝 이력에 없던 seed/world/고장 패턴; manifest 및 후보 해시 공개 이전 봉인 |

임상 NI의 assay sensitivity는 열등한 처치를 식별할 수 없는 시험이 쉽게 비열등성을 선언할 위험과 관련된다. 위 양성·음성 대조검사는 그 논리의 시뮬레이션 적용이다. FDA (2016), https://www.fda.gov/media/78504/download (§III.D). ICH E9(R1) 중간 사건 처리 및 민감도 분석: https://www.fda.gov/media/148473/download .

## 7. (d) 공개 자료, 벤치마크, 구현

| 자료/저자·연도·학회/출처 | 접근·이용 조건 | 활용 가능 범위와 한계 |
|---|---|---|
| Schultzberg, Ankargren, Frånberg (2024), arXiv 원저 및 저자 R 재현 자료: https://arxiv.org/pdf/2402.11609 ; https://github.com/MSchultzberg/Risk-management-paper-2024 | 공개 열람 가능. README에 Rnw 실행 코드 및 sim1/sim2 결과 파일 확인. 명시적 재사용 라이선스: not found. 복제·배포 전 별도 확인. | 다중 검정의 alpha/beta 교정 Monte Carlo와 표 재현. 실제 Spotify 사용자 데이터나 자동차 자료는 아님. 후속 저널 서지: Journal of Statistical Planning and Inference 245, 106393, 2026년 12월 권 표기(기준일 이전 공개된 서지), https://doi.org/10.1016/j.jspi.2026.106393 . 출판사 전문 접근 제한으로 2024 원문을 분석 기준으로 사용. |
| Eckman, Henderson, Shashaani (2023), INFORMS Journal on Computing 35(2):495–508, SimOpt: https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt ; 재현 저장소 https://github.com/INFORMSJoC/2022.0011 | MIT 라이선스(주 저장소), 저작권 및 허가문 유지: https://github.com/simopt-admin/simopt/blob/master/LICENSE | CRN/난수 스트림 분리, 독립 복제, bootstrap과 solver 평가 벤치마크. TAKT의 판정 계약·OTIF·blocked 정의는 별도 구현. |
| SciPy stats: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html | BSD 계열 공개 라이선스, https://projects.scipy.org/scipylib/faq.html ; 상용 및 비상용 이용은 라이선스 조건 준수 | paired t, exact binomial, 독립 팔 공유대조 Dunnett. 층화/군집/계약 전체의 검정은 직접 조립 및 검증. |
| GrowthBook: https://github.com/growthbook/growthbook | open core. 대부분 MIT Expat이지만 지정 enterprise 디렉터리는 별도 상용 라이선스: https://github.com/growthbook/growthbook/blob/main/LICENSE | 실험 설정·가드레일 UI/통계 아키텍처 참조. 본 계약과 동일한 IUT/군집 검정/안전 veto 구현 여부: not found. |
| Diemert, Betlei, Renaudin, Amini (2018), ACM AdKDD and TargetAd Workshop, KDD, Criteo Uplift Prediction Dataset: https://ailab.criteo.com/criteo-uplift-prediction-dataset/ ; https://huggingface.co/datasets/criteo/criteo-uplift | CC BY-NC-SA 4.0, 출처 표시·비상업적 이용·동일 조건; 상용 제품 데이터로 임의 편입 금지. | 무작위 광고 실험의 treatment/visit/conversion 등으로 다중 지표 연습 가능. 비균등 서브샘플링으로 원래 incrementality 회복 불가. 실제 비용·공장 차단 지표 없음. |
| Pong 등 (2021), BMJ Open, https://pmc.ncbi.nlm.nih.gov/articles/PMC8061825/ ; https://pubmed.ncbi.nlm.nih.gov/33879485/ | 공개 초록·검색 색인에서 범위 및 분석 결과 확인. 출판사/PMC 직접 재열람은 접근 제한이 있었음. 원시 개별 참가자 데이터와 라이선스: not found. | 허용폭의 다양성과 방법론적 문제를 연구. TAKT 기준값으로 사용하지 않음. |
| 실제 자동차 inbound 물류의 기준/후보 쌍별 비용·정시율·신규 차단 ID 원자료 | not found | 보류판의 외적 타당성 검증 필요 |
| TAKT와 동일한 비용+NI+무관용 계약을 포함하는 산업 표준 공개 데이터셋 | not found | 아래 합성 및 사내 시뮬레이션 시험을 수행 |

공개 코드를 열람 가능하다는 사실과 업무용 재사용 허용은 분리한다. 이 조사에서 제시한 자료의 코드를 복사해 저장소에 넣은 것은 아니다.

## 8. (e) TAKT 재현 시험 — 기준판, 보류판, 반증 조건

### 8.1 시험 목표와 봉인

[제안] 대표 문제: 현재 운영 중인 배차 정책을 기준 \(\pi_0\), 신규 배차 정책(예: 빈 복귀 완화 또는 물류 정지 비용 기반 랭킹)을 후보 \(\pi_1\)로 한다. 현재 코드 해시와 어떤 정책이 실제 on 상태인지 not found이므로 아래는 실행 명세이지 실제 구현에 대한 주장 아니다.

| 항목 | 개발/탐색 | 독립 확인(채택 근거) |
|---|---|---|
| 판 | EU-LEIPZIG 개발판 등 이미 본 판 | 같은 판의 새로운 세계 및 별도로 봉인한 다른 판(예: Mikawa 또는 Spartanburg 중 미사용 판) |
| 시드 | 사전 구분 개발 seed pool | 보류 seed pool: 개발과 중복 금지, 정책 동결 후 공개 |
| 고장/부하 | 정상, 결품, 도크 혼잡 등의 개발 사례 | 미사용 고장 조합·부하·초기재고; 발생 비중으로 가중, 필수 희귀 유형별 stress gate |
| 비교 | 후보 여러 개 탐색 가능, 효과량/SD 측정 | 동결 단일 후보(또는 사전 K개 및 보정), 항상 현재 기준과 짝 비교 |
| 종료 | 고정 기간; 계측 디버깅 | 동일 고정 기간; 종료 잔존 비용 정의 포함 |
| 예시 표본 | 파일럿 30짝/층(제안) | 통계적 표본수 계산, 단독 안전 위험 목표 1% 및 97.5% 상한이면 IID 대표 실행 ≥368짝(0건 관측 조건), 스트레스 별도 |

어떤 판이 기존 개발 자료에 이미 포함된지 확인한 후에만 보류로 지정한다. Leipzig에서 신규 시드는 동일한 지도 내 일반화, 다른 판의 신규 시드는 특정 외부 지도 일반화에 대한 증거이며, 판 하나로 모든 자동차 공장을 대표한다고 주장하지 않는다. 소스: Law (2015), https://informs-sim.org/wsc15papers/188.pdf ; Dwork 등 (2015), https://doi.org/10.1126/science.aaa9375 .

### 8.2 사전등록 계약 예시

다음 YAML은 제안값의 명세 예이며 실제 사용자가 승인한 값은 아니다. 보류판을 보고 변경하지 않는다.

~~~yaml
contract_version: Q122-v1-draft
objective: minimize_population_total_cost
baseline: currently_enabled_policy_commit_and_config_hash
candidate: frozen_candidate_commit_and_config_hash
engine: frozen_engine_and_ledger_hash
horizon:
  ticks: 24780
  seconds_per_tick: 30
  terminal_cost: accrued_tardiness_for_unclosed_orders
population:
  strata: board_x_exogenous_fault_or_load_type
  weights: externally_approved_and_frozen
  independent_unit: scenario_seed_world_pair
  split: development_vs_confirmation_worlds
  critical_strata: predeclared_no_averaging_away
statistics:
  alpha_one_sided: 0.025
  target_statistical_joint_power: 0.80
  analysis: paired_stratified_upper_confidence_bound
  primary_cost:
    effect: E_candidate_minus_0.98_times_baseline_cost
    upper_bound_lt: 0
  guardrails:
    otif_harm: {definition: baseline_minus_candidate, margin: 0.01}
    unfinished_harm: {definition: candidate_minus_baseline, margin: 0.005}
  multiple_candidates: holm_on_contract_p_values_if_predeclared
  stopping: fixed_confirmation_sample_no_early_accept
safety:
  new_blocked_orders: {max_observed: 0, match: exogenous_order_id}
  prohibited_legal_violations: {max_observed: 0}
  deployment_risk:
    unit: probability_of_any_new_block_in_an_independent_world
    upper_one_sided_alpha: 0.025
    upper_max: 0.01
    design: iid_deployment_draws_or_stratified_simultaneous_bounds
validity:
  require_exact_pairs: true
  require_no_future_leakage: true
  require_ledger_reconciliation: true
  require_AA_replay: true
  missing_required_data: INVALID
decision: ALL_STATISTICAL_GATES_AND_SAFETY_AND_VALIDITY_AND_HELDOUT
~~~

24780틱은 내부 Leipzig의 예시로 다른 판의 목적이 다르면 사전 정의한다. 2%·1pp·0.5pp·1%는 본 보고서의 시험 가정값이고 실제 채택 기준 승인: not found. 근거: FDA NI, https://www.fda.gov/media/78504/download ; Spotify, https://arxiv.org/pdf/2402.11609 ; 0건 공식, https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf .

### 8.3 결과 원장 필수 필드

[제안] 데이터 스키마에 각 실험이 무엇을 주장할 수 있는지 저장한다.

- contract_id/version, policy_arm, policy_hash, baseline_ref, simulator_hash, ledger_version, scenario/board_id, initial_state_hash, world_seed_block, rng_stream_version, exogenous_trace_hash, split, stratum_id, sampling_probability, target_weight, independent_cluster_id, run_horizon;
- 각 비용 항목/총합/통화 단위, due cohort count, on_time count, released count, unfinished count, eligible fault count, physically resolved count, fallback count, actual action log;
- order_id / fault_id, paired status, newly_blocked_ids, rescued_ids, prohibited_violation_ids, event timestamps, raw log references, missing/error flags;
- per-metric estimator, estimand, sign, margin, sample n (units), mean, SE, df, interval type/confidence level, bound, p value, gate state;
- 후보 선택 이력, 보류판 접근 기록, multiplicity family, stopping rule, decision, invalidation_reason, evidence hash.

비교 효과 정의의 원칙: ICH E9(R1), https://www.fda.gov/media/148473/download ; 보고 항목의 근거: Piaggio 등 (2012), https://jamanetwork.com/journals/jama/fullarticle/1487502 .

### 8.4 재현 가능한 산식 테스트 및 가상 결과

독립 짝 n=30을 가정한 계산 예(실제 TAKT 실험이 아님). 비용은 사전 기준 100 비용 단위/실행으로 고정한 장난감 예제, 비용 절감 목표 2 단위, 단측 \(\alpha=.025\), 자유도 29, \(t_{.975,29}\approx2.045\). OTIF 손실 폭 0.01.

| 시험 | 평균 비용차 | 차이 SD | 비용 단측 상한 | 평균 OTIF 손실 | OTIF 손실 SD | OTIF 단측 상한 | 신규 차단 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 개발판 | -4.00 | 4.00 | -2.51 | 0.002 | 0.012 | 0.00648 | 0 |
| 봉인판 가상 사례 | -4.00 | 4.00 | -2.51 | 0.008 | 0.012 | 0.01248 | 0 |
| 봉인판 다른 가상 사례 | -8.00 | 4.00 | -6.51 | -0.005 | 0.012 | -0.00052 | 1 |

해석: 첫 행 비용/OTIF는 통과하지만 안전 위험 1%의 입증에는 부족하다. 두 번째 행은 비용이 충분히 좋아도 정시율 비열등성 실패로 보류. 세 번째 행은 비용과 정시율이 좋아도 신규 차단 1건으로 거부한다. 나머지 가드레일과 품질은 예시에서 계산하지 않았다. 따라서 첫 행을 전체 ACCEPT로 부를 수 없다. 모든 수치는 아래 코드의 표준편차를 맞춘 결정적 fixture로 재현되며 출처 수식: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html ; https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf .

~~~python
import numpy as np
from scipy.stats import t, binomtest

ALPHA = .025
ETA, OTIF_MARGIN, OPEN_MARGIN = 2.0, .01, .005
P_MAX = .01

def upper(d, alpha=ALPHA):
    d = np.asarray(d, dtype=float)
    if d.ndim != 1 or len(d) < 2 or not np.isfinite(d).all():
        raise ValueError("invalid independent pair vector")
    s = d.std(ddof=1)
    # Zero variance requires a prevalidated exact deterministic/model case;
    # do not give degenerate stochastic sample a spuriously precise interval.
    if s <= 0:
        raise ValueError("unvalidated zero variance")
    return d.mean() + t.ppf(1-alpha, len(d)-1)*s/np.sqrt(len(d))

def zero_bound(n, alpha=ALPHA):
    if n <= 0:
        raise ValueError("no independent safety exposure")
    return -np.expm1(np.log(alpha)/n)

def gate(cost_d, otif_harm, unfinished_harm, new_counts,
         legal_counts, safety_iid_n, valid=True):
    # This illustrative implementation is for one homogeneous cohort.
    # Production uses validated strata/cluster estimators.
    if not valid:
        return "INVALID"
    try:
        arrays = [np.asarray(x) for x in
                  (cost_d, otif_harm, unfinished_harm, new_counts, legal_counts)]
        if len({len(a) for a in arrays}) != 1:
            return "INVALID"
        if any(a.ndim != 1 or not np.isfinite(a).all() for a in arrays):
            return "INVALID"
        for a in arrays[3:]:
            if (a < 0).any() or (a != np.floor(a)).any():
                return "INVALID"
        if arrays[3].sum() > 0 or arrays[4].sum() > 0:
            return "REJECT"
        # safety_iid_n here counts verified additional/overlapping eligible
        # zero-event IID deployment worlds without double counting.
        # It may only be populated after the complete safety ledger is checked.
        if zero_bound(safety_iid_n) > P_MAX:
            return "INCONCLUSIVE"
        if not (upper(arrays[0]) < -ETA
                and upper(arrays[1]) < OTIF_MARGIN
                and upper(arrays[2]) < OPEN_MARGIN):
            return "INCONCLUSIVE"
        return "ACCEPT"
    except (ValueError, TypeError):
        return "INVALID"

# Deterministic paired summary fixtures, not independent simulated data.
n = 30
x = np.tile([-1., 1.], n//2)
x = x / x.std(ddof=1)
cost = -4 + 4*x
otif_good = .002 + .012*x
otif_bad = .008 + .012*x
open_good = .001 + .002*x
zero = np.zeros(n, dtype=int)
new_one = zero.copy()
new_one[0] = 1

assert upper(cost) < -ETA
assert upper(otif_good) < OTIF_MARGIN
assert upper(otif_bad) > OTIF_MARGIN
assert zero_bound(15, .05) > .18
assert zero_bound(368) < .01
assert gate(cost, otif_good, open_good, zero, zero, 30) == "INCONCLUSIVE"
# 368 is a mocked input standing for independently verified zero-event
# deployment worlds. It is NOT evidence created by this fixture.
assert gate(cost, otif_good, open_good, zero, zero, 368) == "ACCEPT"
assert gate(cost, otif_bad, open_good, zero, zero, 368) == "INCONCLUSIVE"
assert gate(cost, otif_good, open_good, new_one, zero, 368) == "REJECT"
assert gate(cost, otif_good, open_good, zero, zero, 368,
            valid=False) == "INVALID"
print("bounds", upper(cost), upper(otif_good), upper(otif_bad))
print("zero upper", zero_bound(368))
~~~

实际 배포 구현에서 safety_iid_n은 독립 표본별 원시 이벤트 로그로부터 계산해야 하며 사용자 입력만 믿어서는 안 된다. 추가 안전표본 또는 스트레스판에서도 새 차단 한 건이라도 있으면 REJECT이다. 층화·공유 시드 블록·후보 다중비교를 무시하는 단순 코드를 그대로 운영에 붙이지 않는다. 위 코드는 보고서에 제시한 재현용 의사 실행 가능 Python이며 이번 조사에서 실제 엔진 또는 이 코드 실행을 수행한 것은 아니다.

### 8.5 실험 프로토콜 및 반증 기준

| ID | 시험 설계 | 통과 기대 | 결과가 이러면 판정 방법 또는 후보를 무효화 |
|---|---|---|---|
| T01 | A/A 기준 정책 복제, 동일 trace | 비용/ID/상태 동일(결정적 엔진 가정), 신규 차단 0 | 차이가 발생하거나 팔에 따라 입력이 다르면 엔진/계측 무효 |
| T02 | 기준 대비 비용만 작은 후보, 정시율 악화가 NI 경계 이상인 합성 대비 | 통계 gate 미통과 | 비용만 유의하면 ACCEPT를 내는 구현은 무효 |
| T03 | 기존 차단 5건 해결, 다른 작지 1건 신규 차단 | REJECT | 순차단 감소를 이유로 통과시키면 안전 gate 무효 |
| T04 | 동일 due cohort에서 미완료 장부와 완료 장부 반례 | 비용 누적 순서 일치 | 미완료로 남겨둔 후보가 누적 지각을 0으로 얻으면 장부 무효 |
| T05 | 가상 희귀층 10%를 50%로 과대표집 | 배포가중 평균 -6(§2.4 예시), 희귀층 별도 위험 | 비가중 평균 +10을 배포 효과로 쓰거나 희귀층 위반을 숨기면 무효 |
| T06 | 같은 기준 시드를 K 후보에 공유, 후보 효과 모두 귀무 | 가족 내 거짓 채택률이 계획 수준을 초과하지 않음 | 독립 표본 수 부풀리기, 다중 선택 무시로 오류율 초과 시 무효 |
| T07 | 독립 보류판/미사용 고장 유형에서 후보 재실행 | 계약상 전 gate 충족 | 비용 개선 없음, NI 경계 미배제, 신규 차단이면 광범위 배포 불가 |
| T08 | 정책이 미래 고장 원인이나 trace를 읽도록 의도적 오염 | leak 검사 차단 | 오염 후보가 평가 통과하면 전체 실험 타당성 무효 |
| T09 | 동일 시드의 여러 고장을 복제하여 가짜 행 수를 확대 | 독립 n과 구간은 변하지 않음(같은 자료 복제) | 행 수에 따라 SE가 감소하면 표본 단위 무효 |
| T10 | 미완료/취소/폴백/장애 사례를 주입 | 사전 규칙의 분모/비용/실패 처리 일치 | 실패 결과를 제거해 후보를 유리하게 하면 계약 무효 |

T06의 재현 방법(제안): 알려진 정규 다변량 분포에서 비용과 G개의 악화 대비를 시드 블록으로 생성한다. 하나의 귀무 경계에 정확히 위치한 지표와 충분히 좋은 나머지 지표를 결합하는 least-favourable 형태의 경우, 모두 귀무 경계인 경우, 독립/양·음 상관의 양의 준정부호 공분산, 희귀층 및 심한 왜도 상황을 모두 검사한다. 고정 RNG seed 1222026으로 예를 들어 100,000회의 독립 실험(각 실험이 n개 세계 짝) 생성, 계약의 잘못된 채택 횟수 \(K_{\rm FA}\) 및 실제 좋은 후보의 채택 횟수를 기록한다. \(\hat p_{\rm FA}=K_{\rm FA}/100000\); 그 자체의 exact 이항 구간을 제시한다. 사전 정의한 귀무 시나리오에서 거짓 채택률의 단측 하한이 계획 \(\alpha\)보다 크면 방법을 반증한다. 검정력 측면에서도 사전 대립 시나리오에서 목표 미달이면 표본 설계를 변경하고 새로운 확인 세트로 다시 검증한다. 시나리오 전체에 대한 공식 오류 주장이면 검증 시나리오 수에 대한 조정도 사전 정의한다. 원리 및 재현 코드 예: https://arxiv.org/pdf/2402.11609 (§5); https://github.com/MSchultzberg/Risk-management-paper-2024 .

T07 실패는 후보의 해당 배포 범위에 대한 주장을 반증하거나 입증하지 못하는 결과다. T01/T04/T08/T09 실패는 판정 엔진 자체를 무효화하는 결과다. 두 종류를 분리하여 지식베이스에 등록한다. 합성 실험의 성공은 수학·구현 확인이지 실제 현장 효과의 검증이 아니다. 실제 시뮬레이션 실행 로그/결과: not found.

## 9. 제공된 내부 사례에 대한 해석(잠정, 채택 판정 아님)

[내부] 00-PROJECT-BRIEF.md에 빈 복귀 제거 비교의 15 seed pairs 결과로 정시율 +3.06pp [2.07,4.11], 총비용 +3.27% [-2.31,+8.82]가 기록되어 있다. 괄호의 정확한 CI 계산 방식과 원시 짝 데이터, 가중치, 미완료 장부 재계산값, 신규 차단 사건, 법규 위반 기록은 not found. 공개 URL도 not found. 따라서 내부 자료는 문제 예시로만 사용한다.

[제안] 주 목표가 비용 절감이라면 정시율 개선만으로 자동 채택하지 않는다. 비용 구간이 0을 포함하고 비용 증가 방향도 남아 있으므로 제공된 요약만으로 우월성 입증 불가. 또한 완료 시만 지각 청구하는 장부의 결함 가능성을 먼저 감사해야 한다. 장부 수정은 결과를 유리하게 만들기 위한 후보별 처치가 아니라 **양 팔 모두 동일한 새 장부 버전으로 재평가**하는 것이다. 기준판 비용이 바뀌면 기존 판정 근거를 재판정 대상으로 표시한다. NI와 우월성 해석 근거: https://www.fda.gov/media/78504/download ; https://jamanetwork.com/journals/jama/fullarticle/1487502 .

[내부] 01-FACTORY-SIM-BRIEF.md의 AMS 사례는 실제 고장 해결 후에도 매 시드 경제적 손실이 없어야 한다는 요구 때문에 경제 조항에서 탈락한 사례를 기술한다. 전체 효과를 평균 비용으로 판단하는 것과 매 실행 모든 비용이 악화되지 않는다는 불변식은 다르다. [제안] 실제 안전 규칙과 일반 경제 목표를 분리한다. 비용이 본 계약의 주 지표이면 배포 모집단 평균 최소 개선을 입증하고, 중요 고장군에서 별도 손실 한도를 둔다. 모든 시드 비용 악화 0이라는 기존 계약을 변경하려면 운영 책임자의 명시적 승인이 필요하고, 사후에 실패한 조치에 새 계약을 적용하여 이전에 성공한 것처럼 표시해서는 안 된다. 복수 endpoint 및 estimand 근거: https://www.fda.gov/media/162416/download ; https://www.fda.gov/media/148473/download .

## 10. 확립된 결과·관행·논쟁 및 조사 한계

| 상태 | 항목 |
|---|---|
| 확립(조건부) | 사전 선언된 단일 후보에서 전 필수 검정의 IUT는 각 검정 크기가 alpha 이하일 때 전체 거짓 채택률도 alpha 이하. 동시 성공 검정력은 각 실패 확률 합으로 보수적 관리. https://arxiv.org/pdf/2402.11609 |
| 확립(조건부) | 독립 복제의 짝 차이 추정, CRN 공분산 항, 독립 동일 Bernoulli 0건의 exact 상한. https://informs-sim.org/wsc15papers/188.pdf ; https://doi.org/10.1287/mnsc.38.6.884 ; https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf |
| 관행 | FDA/ICH의 estimand·NI margin·co-primary endpoint 설계; Spotify의 다중 metric ship rule. https://www.fda.gov/media/148473/download ; https://www.fda.gov/media/78504/download ; https://www.fda.gov/media/162416/download ; https://engineering.atspotify.com/2024/03/risk-aware-product-decisions-in-a-b-tests-with-multiple-metrics |
| 논쟁/목적 의존 | NI 허용폭의 적절성, 평균 비용과 최악 조건의 상대 중요성, 절대/상대 서비스 지표 및 목표 위험값. https://pubmed.ncbi.nlm.nih.gov/33879485/ ; https://www.fda.gov/media/78504/download |
| 논쟁/목적 의존 | 작은 표본의 t 근사/부트스트랩, CRN 분산 감소, 상관 가정에 의존한 효율적 보정; 방법별 실제 오류율을 검증해야 함. https://doi.org/10.1287/mnsc.38.6.884 ; https://arxiv.org/pdf/2402.11609 |
| not found | 자동차 물류용 보편 NI margin, 실제 공장 고장별 배포 비중, 승인된 위험 한계, TAKT 실측 짝분산·보류판 결과·신규 blocked 정의 및 원시 기록 |
| not found | Spotify 실제 사용자별 안전성/비용 데이터를 공개한 이 연구의 원자료, 저자 R 재현 저장소의 명시적 재사용 라이선스 |
| not found | 현재 프로젝트의 실제 정책/장부 코드·커밋을 검증한 실행 결과. 본 보고서의 재현 코드와 시험계획은 제안이며 미실행. |

검색 접근 제한: 일부 출판사(BMJ Open, ScienceDirect) 및 PMC 직접 페이지는 403/인증 또는 캐시 문제로 전문 재열람이 실패했다. Pong 등의 수치는 검색 색인 및 PubMed 기록의 연구 결과로 확인했고, Spotify는 저자 arXiv 전문 PDF와 공식 엔지니어링 글, 재현 저장소를 열었다. FDA 3개 지침의 PDF 원문과 관련 페이지 화면을 확인했다. Law PDF는 본문 텍스트를 확인했으나 페이지 이미지 렌더링 요청은 실패했다. 제한된 문헌의 전문 검토·재현 수행 여부는 과장하지 않는다. 검토가 체계적 문헌고찰의 완전성 기준을 충족한다고 주장하지 않는다.

## 11. 권고 → 근거 URL 매핑(최종)

| ID | 권고 및 구현물 | 적용 조건/검증해야 할 사항 | 근거 원문 URL |
|---|---|---|---|
| R01 | 현재 활성 정책 대비 사전 고정 비용 우월성 + 전 필수 가드레일 NI + 별도 안전 veto | 논리곱의 하나의 정책 채택 결정, 올바른 개별 검정 | https://arxiv.org/pdf/2402.11609 ; https://www.fda.gov/media/162416/download |
| R02 | 비용/정시율/고장 해결 등 estimand 5속성 등록 | 배포 모집단, 처치, endpoint, 중간 사건, 요약을 각각 고정 | https://www.fda.gov/media/148473/download |
| R03 | 종료 시 미완료 주문 지각 누적분을 포함한 동등 장부와 분모 감사 | 종료 후 부채는 별도, 양 팔 같은 비용 버전 | https://informs-sim.org/wsc15papers/188.pdf ; https://www.fda.gov/media/148473/download (응용 설계; 물류 전용 직접 검증 not found) |
| R04 | NI는 차이 단측 상한 < 허용폭, 비유의성을 안전으로 간주 금지 | 허용폭 사전 승인, 지표 방향/단위 고정 | https://www.fda.gov/media/78504/download ; https://jamanetwork.com/journals/jama/fullarticle/1487502 |
| R05 | 실제 운영 손실/효과 보존 근거로 NI 허용폭 결정 | 임상 수치를 자동차에 복사 금지, 기준 효과 유지 확인 | https://www.fda.gov/media/78504/download ; https://pubmed.ncbi.nlm.nih.gov/33879485/ |
| R06 | 독립 세계 시드 짝과 CRN으로 정책 차이를 분석 | 사건별 공통 외생 난수, 독립 복제, 짝 차이 분포 | https://doi.org/10.1287/mnsc.38.6.884 ; https://informs-sim.org/wsc15papers/188.pdf ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html |
| R07 | 희귀 고장 과대표집을 배포 가중치로 복원 및 중요 층 별도 보호 | 알려진 가중치, 독립 층, 미지원 층 금지 | https://online.stat.psu.edu/stat506/Lesson06 ; https://www.fda.gov/media/148473/download |
| R08 | 신규 차단 작지 ID 집합차이 0건·절대 금지 위반 0건 | 고정 ID 매칭·기회집합·이벤트 의미; 순감소로 상쇄 금지 | https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf (안전 0건 해석 근거; ID 계약은 프로젝트 제안) |
| R09 | 0건 위험 exact 상한과 노출 분모 보고 | IID 실행/층별 동시 상한, 유한 표본은 p=0 증명 아님 | https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html |
| R10 | IUT 개별 alpha 유지, 전체 beta 계획 | 모든 필수 지표 통과, 공동 검정력 보수적 배분 | https://arxiv.org/pdf/2402.11609 ; https://www.fda.gov/media/162416/download |
| R11 | 여러 후보/성공 OR 선택을 별도 다중성 가족으로 관리 | 후보 동결, 공유 기준/시드 상관 유지, Holm 또는 독립 확인 | https://www.jstor.org/stable/4615733 ; https://doi.org/10.1080/01621459.1955.10501294 ; https://arxiv.org/pdf/2402.11609 |
| R12 | 고정 n, 조기 실패 가능·조기 성공 금지, 적응 선택은 새 보류표본 | sequential 방법 도입 시 실제 오류율 검증 | https://doi.org/10.1287/opre.2021.2135 ; https://doi.org/10.1126/science.aaa9375 |
| R13 | A/A 재생, 정확한 짝 ID 검사, 악화 양성 대조, 누출·결측 검증 | 평가 대상 실패와 계측 실패 구분, 무효 판정 전파 | https://www.kdd.org/kdd2019/accepted-papers/view/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonom ; https://www.fda.gov/media/78504/download |
| R14 | 공개 재현 코드·통계 라이브러리 사용 및 버전·라이선스 기록 | Spotify 코드 라이선스 not found, SimOpt MIT, SciPy BSD, Criteo 비상업 제한 | https://github.com/MSchultzberg/Risk-management-paper-2024 ; https://github.com/simopt-admin/simopt/blob/master/LICENSE ; https://projects.scipy.org/scipylib/faq.html ; https://ailab.criteo.com/criteo-uplift-prediction-dataset/ |
| R15 | 실제 보류판과 합성 반례·Monte Carlo에서 판정기 검증 | 현재 엔진 검증 결과 not found, 보류 실패 시 배포 주장 금지 | https://arxiv.org/pdf/2402.11609 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.1126/science.aaa9375 |
