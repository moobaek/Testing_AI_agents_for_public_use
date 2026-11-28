---
id: C101-webgpt-critic
question_id: C101
domain: environment-energy
source: webgpt-critic
title: 압축기 부하·무부하 사이클의 비에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AIR_COMPRESSOR 행의 공정 모델·실측 연결 한계
---
# C101 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C101 — 압축공기 공급 단위당 전기에너지: 반례, 실패 조건 및 검증 거부 기준

조사일: 2026-11-29. Deep Research 미사용. 일반 채팅의 웹 검색으로 규제기관 원문, 표준 발행기관, 독립 에너지사업 평가, 현장 감사 보고, 학술논문, 제조사 성능표를 비교했다.

선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C101/webgpt.md (master, blob 096d9b3a91c973c00f26f5c5e4f139ce21640d35). GitHub 플러그인으로 본문과 출처 목록을 확인했다. 선행 보고서의 공급 경계·질량수지·맵·상태기계·검증 단계 전체를 재설명하지 않는다. 이번 보고서는 그 모델을 언제 믿으면 안 되는지, 어떤 결과가 기존 결론을 뒤집는지에 한정한다.

## 0. 핵심 판정

**압축공기 단위당 평균 전기에너지(SEC)는 장부상의 결과이지 공정의 수요를 줄였을 때 절약되는 에너지의 단가가 아니다.** 동일한 FAD(Free Air Delivery)와 평균 부하율에서도 압축기 제어, 저장량, 건조기 퍼지, 기기 간 제어 경쟁, 전이 횟수, 서비스 압력이 달라지면 결과가 달라진다. 이 점은 단순한 가능성이 아니라 산업체 감사 및 독립 사업 평가에서 반복적으로 발견된 문제다. 근거: Schmidt & Kissock (2005), https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf ; Opinion Dynamics 등(2017), https://www.ilsag.info/wp-content/uploads/SAG_files/Evaluation_Documents/Ameren/AIU_Eval_Reports_PY8/AIC_PY8_CI_RCx_Report_FINAL_2017-02-08.pdf .

기존의 M0(평균 부하-무부하), M1(상태기계+저장조), M2(VSD 맵) 구조를 폐기할 이유는 없다. 다만 M0을 정책 평가기의 기본 모델로 무조건 사용하는 것과 M1/M2에 정격표만 넣고 검증 완료라고 선언하는 것은 기각한다. 신규 권고는 CER(cycle energy requirement)와 실제 서비스 부족의 계측, 이중 제어 및 고장 상태, 실측과 추정의 구분, 독립 반증 시험이다. CER에 대한 새 국제표준은 ISO 4376:2024다. 출처: https://www.iso.org/standard/85352.html .

| 증거/주장 | 비판적 판정 |
|---|---|
| 질량·에너지 보존 및 지정 경계의 SEC | 확립. 다만 경계 선택은 보존법칙이 결정해주지 않는다. |
| 평균 SEC × 수요 절감량 = 전력 절감량 | 일반식으로 기각. 독립 평가에서 이 오용 확인. |
| 무부하 전력비를 공통 상수로 사용 | 통상적 임시 추정은 가능; 장비 간 전이는 미검증. |
| CAGI/ISO 1217 정적 정격표가 실제 동적 소비를 인증 | 기각. 시험 범위가 다르다. |
| VSD는 항상 정속보다 효율적 | 기각. 전부하 손실과 병렬 제어 간극에서 역전 가능. |
| 동적 축약 모델이 충분히 정확함 | 조건부; 독립 시간 이력과 사전 허용오차 필요. |
| 특정 축약 모델의 다기관 독립 반복실험에 의한 실패율 | not found. |

근거: https://www.govinfo.gov/content/pkg/FR-2025-01-17/pdf/2025-01002.pdf ; https://www.iso.org/standard/85352.html ; https://natural-resources.canada.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air ; https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues ; 위 독립 평가 자료. 판정은 이 문헌에 근거한 본 보고서의 설계 판단이다.

가정: TAKT 공정 시뮬레이터가 공정별 요청을 발생시키고 공유 압축공기 공급 모듈이 응답한다. 기존 보고서의 건조공기 100 kPa(abs), 293.15 K 기준체적을 계산 예에서 유지하되 원자료의 acfm/scfm은 명시적으로 구분한다. 실제 공장의 장비, 유효 저장용량, 압력/노점 사양 및 샘플링 주기 미제공. 이 자료 없이 특정 반도체 공장의 SEC나 허용오차가 검증되었다고 주장하지 않는다. 이하의 반례 수치와 합성 실험 설정을 분리한다.

## 1. (a) 경계·측정량에 숨어 있는 가정

### 1.1 요청, 생산, 전달, 유효 서비스가 서로 같지 않은 문제

ISO 11011:2013의 supply/transmission/demand 구분은 필요하지만 충분하지 않다. 공정의 요청량을 실제 전달량으로 간주하는 순간 압력 부족이나 공압 품질 부족을 설명할 수 없다. 공정 포트의 품질을 분류하는 ISO 8573-1:2010의 기준도 전력계가 설치된 압축기 패키지와는 다른 경계다. 출처: https://www.iso.org/standard/46580.html?browse=tc ; https://www.iso.org/standard/46418.html .

프로젝트 장부 정의(모두 동일한 건조공기 기준체적, 창 W):

$$
V_g=\int_W q_g\,dt,\quad V_d=\sum_i\int_W q_{d,i}\,dt,\quad
V_{\mathrm{ok}}=\sum_i\int_W q_{d,i}\,I_i\,dt
$$

$$
I_i(t)=\mathbf1[p_i(t)\ge p_{i,\min}\;\land\;\text{quality}_i(t)\text{ meets contract}]
$$

$$
V_{\mathrm{req}}=\sum_i\int_W q_{\mathrm{req},i}\,dt,\quad
V_{\mathrm{unmet}}=\sum_i\int_W\max(0,q_{\mathrm{req},i}-q_{d,i} I_i)\,dt
$$

여기서 q는 m³(ref)/s, t는 s, V는 m³(ref), p는 Pa(abs), I는 0/1, i는 공정 포트. q_g는 공급 경계에서 생성된 공기, q_d는 실제 전달, q_req는 요청. 품질 계약에 측정값이 없으면 I를 무조건 1 또는 0으로 넣지 않고 unknown 상태를 둔다. 공정 요청보다 많은 공기를 공급해도 미충족량을 음수로 보상하지 않는다.

$$
V_g-V_d-V_{\mathrm{leak}}-V_{\mathrm{purge}}=\Delta S
$$

S는 계측 경계 내부에 저장된 건조공기 질량을 기준 밀도로 나눈 m³(ref)이며, 퍼지/누설은 계측점 위치상 중복되지 않을 때만 빼야 한다. 전기 에너지 E[kWh]는 압축기+경계 내 처리장치+보조장치의 실전력 P[kW]를 적분한 값이다.

$$
E_W=\int_W P(t)\,dt/3600,\quad
SEC_g=E_W/V_g,\quad SEC_d=E_W/V_d,\quad SEC_{\mathrm{ok}}=E_W/V_{\mathrm{ok}}
$$

위 세 SEC의 분자 경계도 명시적으로 동일하게 선택하거나 별도 라벨을 부여한다. 분모가 0이면 비율은 undefined이며 에너지는 삭제하지 않는다. 이 식들은 보존식과 지표 정의에서 유도한 제안으로 ISO 규정 문구가 아니다. 근거: https://www.iso.org/standard/46580.html?browse=tc ; https://www.iso.org/standard/66998.html ; https://doi.org/10.1177/0957650911423173 .

**반례 1 (합성 계산, 실측 아님).** 한 창에서 정책 A: 100 kWh, 요청 1000 m³, 유효 전달 1000 m³ → 0.100 kWh/m³. 정책 B: 90 kWh, 요청 1000 m³, 유효 전달 700 m³ → 0.129 kWh/m³. 요청량을 분모에 쓰면 B가 0.090으로 좋아 보이지만 서비스 조건은 실패한다. 에너지 장부가 더 낮다는 이유로 자동 레버 추천하지 말아야 한다. 이 값은 정의를 반증하는 가상 사례다.

**반례 2 (실제 현장 사례).** Altfather (2011), ACEEE Summer Study on Energy Efficiency in Industry, pp. 6-5 부근 Customer A/D: 하나의 EDM 설비를 위해 주말에 전체 중앙 계통을 가압한 사례와 100 hp 압축기가 링크 고장으로 공기를 생산하지 않으면서 계속 공회전한 사례를 기술한다. 전자는 설비 요청량과 시설 고정 에너지의 비례관계를, 후자는 회전/전력 상태와 생성 공기량의 일대일 대응을 부정한다. 출처: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2011/0085-000094.pdf . 각각의 원시 전력·유량 시계열과 계기 불확실성: not found.

### 1.2 유량 환산의 오류: FAD는 압축기 기하학적 용량이 아니다

공개 제조사 표에서 ACFM의 의미는 패키지 토출 경계에서 측정하여 흡입 조건으로 표시한 체적유량이다(Atlas Copco GA26VSD, 주석 a). 이를 고압측 배관 체적유량 또는 임의 정의의 Nm³/min으로 읽는 것은 오류다. 출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsd/GA26VSD%20-%20102psi%20Air%20Cooled.pdf .

이상기체의 건조공기 분압 근사에서 실제 유량계 측정단면의 상태를 (p,T,φ), 기준 상태를 (p_r,T_r, 건조)라 하면

$$
q_r=q_{\rm act}\frac{p-\phi p_{\rm sat}(T)}{p_r}\frac{T_r}{T},\qquad
p_2=p_{2,g}+p_a
$$

p,p_r,p_a,p_2,p_2g는 Pa(게이지압에는 g 표기), T,T_r는 K, φ는 상대습도 0~1, p_sat는 포화수증기압(Pa), q는 m³/s. 이 식은 건조공기 질량 기준의 프로젝트 환산식으로, ISO 1217의 상세 응축 및 시험 보정 절을 대체하지 않는다. 출처: https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://www.govinfo.gov/content/pkg/FR-2025-01-17/pdf/2025-01002.pdf .

예: 건조공기, 등온, 대기압 100 kPa, 토출 700 kPa(g). 실제 고압 체적을 기준체적으로 환산하면 8배다. 이미 FAD로 보정된 계기에 이를 다시 적용하면 분모가 8배 커지는 단위 버그가 된다. 이는 식에 넣은 가정적 계산이지 특정 현장 수치가 아니다.

계측 계약에 다음 구분을 추가한다.

| 흔한 계측 실패 | 필요한 독립 채널/처리 | 이유·근거 URL |
|---|---|---|
| 표기된 hp/kW를 실제 입력전력으로 간주 | 패키지 전원 입력 실전력, kW·kWh, 보조전력 경계 | https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf |
| 공장 클린룸 온도만으로 흡입 상태 보정 | 실제 압축기 흡입부 p_abs,T,RH; 대기압 및 흡입 손실 따로 | https://www.govinfo.gov/content/pkg/FR-2025-01-17/pdf/2025-01002.pdf |
| 제어 압력과 공정 포트 압력 동일시 | 압축기 출구, 처리 후 헤더, 공정 포트의 동기 압력 | https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues |
| 부하율을 속도/전력/유량 하나로 저장 | x_Q=q_r/Q_L, x_P=P/P_L, f_L=t_L/t_W, 속도비 별개 | https://www.govinfo.gov/content/pkg/FR-2025-01-17/pdf/2025-01002.pdf |
| 전력을 유량곡선으로 역산한 뒤 그 유량으로 전력을 검증 | 실제 독립 유량계, 표준상태·교정·측정범위 기록 | https://downloads.regulations.gov/EERE-2022-BT-TP-0019-0027/attachment_1.pdf |
| 0 유량이 계기 하한인지 진짜 0인지 미구분 | 저유량 교정 및 검출한계, 상태 신호; 미확정 데이터는 결측 | https://www.iso.org/standard/85352.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |

Q_L은 동일 기준 전부하 유량(m³/s), P_L은 전부하 패키지 실전력(kW), t_L은 실제 부하 시간(s), t_W는 평가창 길이(s). 표의 필드 설계는 권고다. 실제 공장의 계기별 검출한계, 설치 직관 길이, 시간동기 오차, 교정성적서: not found.

### 1.3 에너지 배부와 반사실의 구분

공유 유틸리티를 한 공정에 배부하는 평균 비용은 물리적 절감량이 아니다. 동일한 외생 수요·초기상태에서 공정 i의 조치 전/후를 비교하는 권고식은 다음과 같다.

$$
\Delta E_i=E_W(\mathbf q_{\rm req},z_0)-E_W(\mathbf q_{\rm req}^{(-i)},z_0)
$$

z_0은 저장상태, 압축기 모드 및 타이머 등 초기상태. 벡터의 (-i)는 i번째 공정 요청을 수정한 반사실이며 다른 공정 조건을 유지한다. 단, 조치가 생산량·품질·공압 서비스에 영향을 주면 이를 별도 평가해야 한다. ΔE는 kWh. 두 비교의 종료 저장량이 다르면 그 차이를 표시하고 일치하는 회복 구간까지 비교하거나 저장차를 별도 장부에 기록한다. 한계 절감량들이 서로 비가산일 수 있으므로 합계를 시설 E의 배부값으로 쓰지 않는다. 근거: https://www.ilsag.info/wp-content/uploads/SAG_files/Evaluation_Documents/Ameren/AIU_Eval_Reports_PY8/AIC_PY8_CI_RCx_Report_FINAL_2017-02-08.pdf ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf . 이는 TAKT용 정책 검증 제안이다.

## 2. (b) 지배식이 틀리는 조건과 표준의 사각지대

### 2.1 평균 SEC와 한계 전력의 차이를 수식으로 드러내기

부하/무부하 압축기가 계속 회전하며 압력·온도·저장량·제어가 동일하다는 이상화 하에서

$$
x=q/Q_L,\quad a=P_U/P_L,\quad
P(q)=P_L[a+(1-a)x],\quad 0<x\le1
$$

P_U는 안정된 무부하 전력(kW), a와 x는 무차원, q,Q_L은 m³(ref)/s.

$$
SEC_{\rm avg}(q)=\frac{P(q)}{3600q},\qquad
SEC_{\rm marginal}=\frac1{3600}\frac{dP}{dq}
=\frac{P_L(1-a)}{3600Q_L}
$$

같은 경계와 기간에서 감소 유량 δq>0을 평균 SEC로 평가했을 때와 실제 선형 모델 평가의 비는

$$
\frac{\Delta E_{\rm naive}}{\Delta E_{\rm linear}}
=1+\frac{a}{(1-a)x}.
$$

위 식들은 Schmidt & Kissock의 부하별 전력 관계(2005, 식 1–4)를 이용한 본 보고서 유도다. 분모가 양수일 때만 정의된다. 근거: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf .

| a(가상 입력) | x(가상 입력) | 평균 SEC 방식 절감량 / 한계 방식 절감량(계산) |
|---:|---:|---:|
| 0.0 | 0.5 | 1.00 |
| 0.25 | 0.5 | 1.67 |
| 0.5 | 0.5 | 3.00 |
| 0.5 | 0.1 | 11.00 |

따라서 무부하 전력비를 정확히 알고 있어도 평균단가 방식은 저부하에서 크게 틀린다. 반대로 a=0이고 P∝q, 저장 및 제어가 동일할 때는 평균단가와 한계단가가 같아진다. 이 결과는 수학적 반례이며 현장 오차 분포로 해석하지 않는다. 실제 장치의 정지·시퀀싱 경계를 넘으면 미분식 자체를 쓰지 말고 전후 시뮬레이션으로 비교한다.

### 2.2 주기 전이 손실: ISO 4376:2024가 선행 보고서에 추가하는 내용

신규 핵심 표준은 ISO 4376:2024, Cycle energy requirement — Test method, 2024년 11월 발행이다. 전동 변위식 및 동압축기에서 사이클 에너지를 평가한다. 공개 미리보기 §3.15와 §6, Figure 1은 실제 부하-유휴 전환과 이상적 순간전환 사이의 추가 에너지, 벤팅과 재가압 단계를 정의한다. 출처: https://www.iso.org/standard/85352.html ; 공개 미리보기 https://cdn.standards.iteh.ai/samples/85352/c5b9b99e80e6469ba423d2b7fda646af/ISO-4376-2024.pdf .

우리 모델에서 CER의 취지를 반영하는, **표준 전문의 인증 계산식이 아닌** 축약 모델은

$$
C_j=\int_{t_{1,j}}^{t_{4,j}}[P(t)-P_{\mathrm{ideal}}(t)]\,dt,\qquad [C_j]=\mathrm{kJ}
$$

여기서 P[kW=kJ/s], t[s]. t1은 idle 전환, t2는 제로유량 정상상태 도달, t3는 load 전환, t4는 체크밸브 하류에 실제 유량 전달 시작이다. 동일한 시험 압력 및 최소유량 조건의 이상적 전이 전력과 비교한다. 전이 도중 일정량의 공기가 이미 경계에 공급되는 실제 구성에는 동일 서비스로 맞춘 기준 이력을 별도로 정의해야 한다.

$$
E_W=\frac{P_L t_L+P_Ut_U+P_0t_0+\sum_{j=1}^{N} C_j}{3600}.
$$

t_L,t_U,t_0는 각각 이상 기준 모드의 지속시간(s), P_0는 정지/대기 전력(kW), N은 완성된 사이클 수. 경계에 걸친 미완성 사이클의 부분 적분은 저장한다. P_L,P_U가 가변이면 그 시간적분으로 바꾼다. 상세 전이 전력 모델을 사용하면 C_j를 다시 더하지 않는다. 출처와 개념 근거: https://www.iso.org/standard/85352.html ; https://cdn.standards.iteh.ai/samples/85352/c5b9b99e80e6469ba423d2b7fda646af/ISO-4376-2024.pdf .

합성 산술 반례: 안정상태 기준 에너지가 두 창 모두 10 kWh이고 C=120 kJ/사이클을 가정한다면 N=1에서 10.0333 kWh, N=10에서 10.3333 kWh다. 같은 기준 공급량을 전제로 0.3 kWh 차이가 발생한다. 이 C 값은 출판 측정값이 아닌 테스트 변수다. 실제 기기 CER 분포나 다기기 공통 범위: not found.

단순 모델이 역으로 적절한 조건은 전이 합이 허용 에너지 오차보다 충분히 작을 때다. 사전 에너지 오차예산 T_E[kWh]에 대해

$$
\sum_j |C_j|/3600 \le T_{E,\rm cycle}
$$

임을 실측으로 확인해야 한다. 이 예산을 나머지 압력·맵·계측 오차에도 할당한다. 틱 내부 천이를 평균으로 지울 수 있는지에 관한 수치적 기준은 프로젝트 제안이다.

### 2.3 규제기관도 정적 시험의 대표성을 둘러싸고 논쟁 중이다

U.S. DOE, 2025-01-17, Energy Conservation Program: Test Procedure for Compressors, 90 FR 5538–5560, §§III.D.2–4, III.E.1–2. 이 원문을 새로 확인했다.

- VSD 지표의 시험점은 전부하 유량 기준 40/70/100%. 정속 효율 지표는 전부하만 평가하며 무부하 성능을 포함하지 않는다.
- ASAP·ACEEE·NRDC와 NEEA·NPCC 측은 무부하 또는 정속 가변유량의 부분부하 정보가 필요하다고 의견을 제출했다. DOE는 산업계가 수용한 대표 사이클 합성 시험법의 부족을 이유로 정속 지표에 반영하지 않았다.
- 원문은 당시 ISO 4376을 개발 중이라고 서술한다. 그러나 ISO 발행기관의 공식 페이지에는 2024-11 발행 완료가 명시된다. 따라서 규제 문서의 그 상태 서술을 오늘날 표준이 없다는 주장으로 반복하지 않는다. 표준 발행과 시장 적용/규제 채택은 별개다. 시장 전반의 채택률 및 독립 라운드로빈 재현성: not found.
- DOE는 기존 시험의 K5만 사용한 전력 보정에 K6를 추가하고, 압력비 관련 식의 게이지/절대압 오류를 정정했다. 이는 오래된 보정 코드도 독립 검토해야 한다는 직접 사례다. 모든 이전 제조사 표가 잘못되었다는 의미는 아니다.

출처: https://www.govinfo.gov/content/pkg/FR-2025-01-17/pdf/2025-01002.pdf ; https://www.iso.org/standard/85352.html . 법적 적용일의 후속 연기 공지는 https://www.govinfo.gov/content/pkg/FR-2025-03-07/pdf/2025-03464.pdf 이며, 본 연구는 현행 법률 준수 판정 대신 시험법의 구조적 한계를 사용한다.

$$
P_{\rm corr}=K_5K_6P_{\rm PR}
$$

DOE 시험법의 보정된 패키지 입력전력(W), P_PR은 측정된 입력전력(W), K5,K6는 무차원 시험 보정계수다. K6 적용은 실제 장비의 전체 압력-유량-온도 맵을 만들어주는 방법이 아니다. 부속서 B.9/B.10의 전 계산과 수치 사례는 유료 본문 미확보: not found. 출처: 위 2025 규칙 §3.5 및 https://www.iso.org/standard/44769.html .

### 2.4 평균 수요가 같아도 다중 압축기 조합이 실패할 수 있다

정속 기저기 용량 Q_F, VSD의 안정 전달 범위 [Q_min,Q_max], n대 정속기 가동 시의 연속 서비스 범위는 단순화하면

$$
\mathcal D_n=[nQ_F+Q_{\min},nQ_F+Q_{\max}]
$$

$$
\mathcal D_{n+1}\cap\mathcal D_n=\varnothing
\quad\text{if}\quad Q_{\max}-Q_{\min}<Q_F .
$$

Q의 단위는 m³(ref)/s 또는 일관된 cfm. VSD가 계속 안정가동한다는 조건의 구간이며 정지/부하무부하/다른 정속 조합이 가능하면 그 분기들을 별도로 추가한다. 이 간극의 수식은 현장 제어 문제를 나타내는 우리 유도다. 근거: Ron Marshall (2018), Compressed Air Best Practices, Figure 3, https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues ; NRCan, https://natural-resources.canada.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air .

Marshall의 식품 공장은 75 hp 기기 3대(1대 VSD), VSD 가변범위 80% 조건에서 경쟁적 부하 전환을 발견했다. 해당 hp 기반 설명은 그 감사자의 근사로, 용량 차원의 일반 계산에는 실제 FAD 맵을 사용해야 한다. 제어 간극에서 안정적인 선형 맵을 단순히 합하면 존재하지 않는 조합을 예측한다.

반대로 VSD가 충분한 가변범위를 갖고 고정속 기저기가 안정적으로 전부하/정지 상태에 머무르며 가동 전환이 실제 허용될 경우에는 부분부하 VSD가 유리할 수 있다. NRCan 가이드 Figure 11은 전부하에서는 인버터 손실 때문에 정속의 예시 비용이 오히려 낮다고 설명한다. 일반 우열이 아니라 제어와 수요분포의 문제다. 출처: https://natural-resources.canada.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air .

### 2.5 압력 저감이 항상 절감이라는 잘못된 해석

이상 단열압축 일의 압력 의존성을 이용한 보정은 생성 중인 공기에는 적용할 수 있지만, 무부하 고정손실, 퍼지, 교대 기동에 똑같이 곱할 이유가 없다. Schmidt & Kissock (2005), Eq. 9 이후 문단에서 압력에 따른 절감식을 공기를 실제 생성하는 상태에 적용해야 한다고 명시한다. 출처: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf .

Eret 등(2012), §3.1–3.2는 레귤레이터가 있는 수요, 초크 유동, 저압 유출을 구분한다. 초크 오리피스의 건조 이상기체 질량유량 식을 예로 쓰면

$$
\dot m=C_d A p_u\sqrt{\frac{\gamma}{RT_u}}
\left(\frac2{\gamma+1}\right)^{\frac{\gamma+1}{2(\gamma-1)}},
\quad \frac{p_d}{p_u}\le
\left(\frac2{\gamma+1}\right)^{\frac{\gamma}{\gamma-1}} .
$$

p_u,p_d: 상하류 절대압 Pa, T_u: 상류 K, R: 기체상수 J/(kg·K), γ: 비열비, A: 오리피스 면적 m², C_d: 무차원 유출계수, 질량유량 kg/s. γ=1.4이면 임계비 약 0.528(이상기체 계산). 임계비 밖에서는 다른 유량식을 사용한다. Eret 등의 §3.1은 일부 개구에 C_d=0.65를 가정했으나 실제 값에 따라 오차가 발생함을 명시한다. 독립 장비별 C_d 실측 분포: not found. 출처: https://doi.org/10.1177/0957650911423173 .

수요가 모두 압력과 무관한 것으로 고정되어 있으면 누설 및 개방 분사량의 압력 의존성을 놓친다. 반대로 모든 수요를 이 오리피스 식으로 처리하면 레귤레이터가 정상 작동하는 공정을 틀리게 모델링한다. 공정에서 최소 압력을 위반하면 에너지 절감처럼 보이더라도 서비스를 실패한 것이다. 공정별 실제 압력-요청/전달 곡선: not found.

## 3. (c) 정격 및 부분부하 계수의 새 반증 자료

### 3.1 보고된 무부하 비율은 하나가 아니다

| 문헌 및 조건 | 값 | 적용 한계 |
|---|---|---|
| Schmidt, C. & Kissock, K. (2005), ACEEE Summer Study on Energy Efficiency in Industry, Load/Unload Control | 무부하 20–60% of full-load power. 전부하 105–115% of rated power라는 별도 분모 | 산업 감사에 기반한 설명 범위; 신뢰구간이나 모든 장비의 범위 아님. https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf |
| 같은 논문, 실제 30 hp lag screw compressor, 85–92 psig, Figure 3 | 무부하 약 50% of loaded power, 자동정지 지연 2.5 min, 평균 17 kW | 4대 중 lag 한 대; 시간 이력의 일부. 50%는 안정 무부하의 보편값이 아니다. https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf |
| Atlas Copco G 250 Pro W-10, 2024-05-16, 145 psig, 단일단 수랭·오일분사 스크루, 항목 10–11 | 72.9/293.2=0.2486; 정격 1447.9 acfm | 제조사 선언, 고정 조건; 독립 시험 원시 기록 미확보. https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-fixed-g-series/G250%20Pro%20W%20-%2010%20bar%20-%20145%20psi.pdf |
| Atlas Copco GA26VSD-175 C80, 2022-03-17, 102 psig, 공랭 스크루 | 제로유량 표기 0.0 kW, 최소 안정유량에서 7.0 kW | 표의 주석 c는 1% 미만을 0으로 표기 가능하다고 설명. 정지 대기 에너지나 전이 손실이 정확히 0이라는 뜻 아님. https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsd/GA26VSD%20-%20102psi%20Air%20Cooled.pdf |

기존 보고서에 있는 일반 가이드의 15–35% 범위로 모든 무부하/과도전력을 제한하면 50% 사례를 설명할 수 없다. 그러나 위 자료로 안정 무부하 자체가 언제나 50%라고 결론 낼 수도 없다. 장비별 블로다운 시간, P_U의 경과시간 의존성, 회전 여부를 분리한다.

특히 제품 시트의 tolerance는 계기 측정 불확실성과 다르다. G 250 시트 하단 공차(1447.9 acfm이 해당하는 유량 구간): 유량 ±4%, specific energy consumption ±5%, zero-flow power ±10%. 이는 제품 시험 허용치이며 통계적 분포가 아니다. 이 한 장의 PDF는 페이지 이미지도 확인했다. 계측기 교정자료·독립 반복시험 표준편차: not found. 출처: 위 G 250 제품 시트 하단.

### 3.2 저부하 맵의 비선형성과 원점 강제 보간 실패

Atlas Copco, GA26VSD-175 C80, 항목 8(제조사 선언, 102 psig): 아래는 공개 표의 수치이다. 유량은 흡입조건 acfm이며 공장 공통 기준의 m³(ref)/s로 몰래 바꾸지 않는다.

| 유량 acfm | 입력 kW | 공개 specific power kW/100 acfm |
|---:|---:|---:|
| 27.7 (Min) | 7.0 | 25.1 |
| 78.8 | 14.4 | 18.3 |
| 93.9 | 16.8 | 17.9 |
| 124.0 | 21.9 | 17.7 |
| 138.4 | 24.5 | 17.7 |
| 164.3 (Max) | 29.4 | 17.9 |

출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsd/GA26VSD%20-%20102psi%20Air%20Cooled.pdf .

출판 표의 반올림 때문에 P/q에서 다시 계산한 값이 마지막 열과 조금 다를 수 있다. 전부하점과 원점만 잇는 가상 모델은 최소점에서 29.4×27.7/164.3=4.96 kW를 예측한다. 선언된 최소점은 7.0 kW이므로 편차 -2.04 kW, 선언치 대비 약 -29.2%. 반면 최소점의 공개 specific power는 전부하보다 약 40% 높다. 선형 가정의 실패를 데이터시트 자체로 발견하는 예이지 공장 계측 검증은 아니다.

이 모델은 27.7 acfm 미만의 유량을 정상 속도 범위로 간주하면 안 된다. 정지·언로딩·재가압의 제어가 필요하며 실제 전이 에너지와 그 시간 이력은 제품표에 없다. 제조사 CAGI 양식 하단에 개별 보고값의 독립 검증에 관한 제한 문구가 있다. 개별 모델의 독립 검증 성적서, 흡입 상태 실측 원로그: not found. 출처: 같은 시트.

### 3.3 모델 유형과 압력·흡입 조건 전이

California Investor-Owned Utilities(PG&E, SDG&E, SCE), 2023-04-14, DOE docket EERE-2022-BT-TP-0019 의견서. Figure 2는 9개 제조사의 CAGI 시트 161개를 비교하여 같은 hp 범위 내에서도 효율이 크게 다름을 보여준다. Figure 3은 현장 M&V 자료의 전부하 유사점에서도 차이를 보인다. 예를 들어 의견서는 300–400 hp 부근의 현장 효율 차이를 약 15 percentage points로 설명한다. 그러나 Figure 3은 직접 측정하지 않은 유량을 NREL 계수로 추정한 사례를 포함한다. 그러므로 데이터는 장비 구분 필요성의 증거이지 독립 유량-전력 검증값으로 전부 사용할 수 있는 자료가 아니다. 출처: https://downloads.regulations.gov/EERE-2022-BT-TP-0019-0027/attachment_1.pdf (pp. 4–7, Appendices C/D).

동압축기에는 동일 문서 §3.2의 흡입 온·습도 및 제어 문제를 고려해야 한다. 정속 변위식 모델을 원심 압축기에 그대로 대입할 수 없다. 압축기별 최소 유량·서지 경계, 블로오프 운전점, 속도/IGV 위치를 포함한 현장 측정 맵: not found. 장비 유형을 확인하기 전에는 미검증 표식으로 남긴다. 출처: 같은 의견서 pp. 7–9.

### 3.4 운영 범위를 판정하는 규칙(권고)

| 검사 | 범위 밖인 경우 | 출처 |
|---|---|---|
| q, p_2, p_1, T_1, RH 및 냉각 조건이 원시험과 비교 가능한가 | 외삽 플래그, 별도 맵/시험 요구 | https://www.govinfo.gov/content/pkg/FR-2025-01-17/pdf/2025-01002.pdf |
| VSD 안정 범위 및 운전 모드가 식별되었는가 | 최소유량 밖에서는 별도 상태전환; 과부하를 잘라 정상 전달로 기록하지 않음 | https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsd/GA26VSD%20-%20102psi%20Air%20Cooled.pdf |
| 저장량과 압력밴드·사이클 길이가 독립 측정되었는가 | 평균 M0 절감 추정의 채택 금지 | https://www.iso.org/standard/85352.html ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf |
| 공정 또는 건조기의 조치가 기저기 대수를 바꾸는가 | 정상 기울기 대신 전후 시스템 시뮬레이션 | https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues |
| 시스템 상태가 건강하다는 전제인가 | idle 고착, 밸브 이상, 누설/제어 이상을 별도 고장 상태로 분리 | https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2011/0085-000094.pdf |

실측 맵의 공통 압력·습도·온도 허용 범위를 수치로 제시할 만큼 일반화된 독립 연구: not found. 운전 경계를 장비마다 근거와 함께 등록할 것을 권고한다.

## 4. 실제 실패 사례, 과대추정, 반대 조건

### 4.1 같은 문제가 독립 평가에서 여러 해 반복됨

Roger Hill, Zach Ross 등, Opinion Dynamics/Navigant/Cadmus/Michaels Energy(2017-02-08), Impact and Process Evaluation of 2015 (PY8) Ameren Illinois Company Commercial & Industrial Retro-Commissioning Program, pp. 16–17, 19–20. 압축공기 프로젝트에서 실제보다 높은 100 PSI를 누설량 계산에 가정한 사례, 부분부하 한계효율 대신 평균효율을 사용한 사례, 실제 다운타임을 무시한 연간 운전 가정을 지적했다. 평가 보고서는 이런 문제 유형이 이전 평가 주기에도 지적되었음을 밝힌다. 출처: https://www.ilsag.info/wp-content/uploads/SAG_files/Evaluation_Documents/Ameren/AIU_Eval_Reports_PY8/AIC_PY8_CI_RCx_Report_FINAL_2017-02-08.pdf .

Table 10의 전체 프로그램 전기 에너지 절감 사전 12,139 MWh, 사후 10,714 MWh, realization rate 0.88은 HVAC 등도 포함한다. **이를 압축공기 모델의 평균 오차 12% 또는 검증 합격 기준이라고 해석해서는 안 된다.** 이 보고서의 사례별 압축공기 모델 오차 분포: not found. 사업 평가의 주요 발견을 자체 제품 검증 체크리스트로 전환하는 것이 이 문헌의 적절한 사용이다.

$$
R_{\rm realization}=\frac{\text{사후 검증된 절감 에너지}}{\text{사전 주장한 절감 에너지}}
$$

둘 다 같은 기간·경계의 kWh 또는 MWh, 분모 양수. R은 절감량 추정의 비율이며 정상상태 전력 예측 RMSE와 같은 지표가 아니다.

### 4.2 공기 감소를 전력 감소로 바꾸는 방식의 계산 반례

Schmidt & Kissock (2005), Demand Side Reduction 절에서 60 hp 모듈레이션 사례의 예상 절감량을 서로 다른 방식으로 비교한다. 다음 수치는 저자들의 계산 예시이며 후속 실측 절감량이 아니다.

| 비교 방식 | 저자 보고 연간 예상 절감량 kWh/year |
|---|---:|
| 모듈레이션, 제어 반영 | 28,000 |
| load/unload, 제어 반영 | 42,000 |
| 생성 공기를 줄인 만큼 전력도 준다고 간주 | 55,555 |

출처: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf .

재계산: 55,555/28,000=1.984, 즉 98.4% 초과; 55,555/42,000=1.323, 즉 32.3% 초과. 원문 표현 200%/130%를 초과율로 복사하면 분모 정의를 혼동하게 된다. 논문 초반의 더 큰 과대추정 경고도 데이터 전체의 오차율로 인용하지 않는다. 이 예시의 실제 사후 유량·전력 측정 및 허용오차: not found.

저자의 AirSim 사례는 기존 조건에 맞게 보정한 뒤 저장 용량을 500 gal 늘린 시나리오에서 17.0→16.1 kW를 예상했다. 압력밴드 조정도 함께 하면 14.5 kW를 예상했다(Figs. 5–7). 이것은 모델의 예상이며 저장조 추가의 독립 사후 실측 절감률이 아니다. 따라서 저장조 증설 레버의 정량 효과는 미검증으로 분류한다. 같은 출처의 Conclusions에서 건조기·마찰 압력강하 미포함과 매우 낮은 VSD 부하의 비선형성을 저자들이 직접 한계로 명시한다.

### 4.3 VSD·자동제어·효율적 건조기라는 장비 이름만으로 보장되지 않는다

Ron Marshall (2018-11-15), Compressed Air Best Practices, 현장 감사 기사, Figs. 3, 5–8. 다음 세 가지 실패를 보고했다.

| 실패 | 관측/보고된 조건 | TAKT에 필요한 반증 |
|---|---|---|
| 압축기 사이 제어 간극 | 3대 75 hp 중 VSD 1대의 가변범위 부족, Figs. 3–4 | 단일 기기 효율이 좋아도 시스템이 계속 경쟁하는지 |
| 건조기 밸브 오류 | 공장 측 평균 유량 200–600 cfm인데 때로 320 cfm급 3대 필요; 건조·필터 차압 약 12 psi | 처리장치 퍼지를 별도 수요, 이상 상태로 계측 |
| 효율 개선의 중간 성과 vs 예상 | 기사 말미에서 specific power 22→19 kW/100 cfm; 45% 절감은 추가 조치의 잠재량 | 측정된 개선과 장래 예상치를 별도 필드로 저장 |

출처: https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues . 기사 저자가 수행한 감사이고 다기관 무작위 시험은 아니다. 수치의 정확한 SCFM/ACFM 환산 상태, 동기 CSV 및 계기 확장불확실성: not found.

### 4.4 독립 평가에서 확인된 성과도 존재한다: 비판의 범위 제한

Ridge & Associates, The Draw Group, Equipoise Consulting (2005-01-07), California Public Utilities Commission, Evaluation, Measurement and Verification Report for SBW Consulting Inc.'s 2002–03 Compressed Air Management Program, study ID SBW0001.01. Executive Summary 및 Appendix E, CAMP05.

평가자는 설치 고객 16개 사이트에 대해 사업자의 검증 보고에서 주장된 절감량을 확인했고 realization rate 1.0으로 보고했다. 한편 최종 달성한 gross energy impact 5.28 GWh는 해당 고객들의 최초 assessment 절감 잠재량의 56.3%였다. 이는 실제 조치 채택·검증이 분리되었음을 보여준다. 1.0을 최초 잠재량의 정확도 또는 개별 동적 물리 모형의 독립 재현성이라고 읽을 수 없다. 평가 샘플은 먼저 이용 가능한 11개 사이트를 중심으로 수행되었고 나머지에도 적용되었다(§3.2.3). CAMP05에서는 VSD 적용 이후에도 압력 설정의 중첩으로 기저기와 다른 기기가 경쟁하는 문제가 남았다고 평가했다. 출처: https://www.calmac.org/publications/Final_CAMP_Evaluation_Report.pdf .

이 사례는 정밀한 감사가 언제나 실패한다는 주장을 반박한다. 반대 증거의 관점에서도 검증된 성과를 부정하지 않는다. 다만 공정용 시뮬레이터의 틱별 정확도와 프로그램 실적은 다른 평가 대상이다. 정속/VSD 제어의 완전한 동기 원시 이력: not found.

### 4.5 공정별 수요 추정의 실제 잔차를 재배부하는 문제

P. Eret, C. Harris, G. O'Donnell, C. Meskell (2012, online 2011), Proceedings of the Institution of Mechanical Engineers, Part A: Journal of Power and Energy, 226(1), pp. 28–36, DOI 10.1177/0957650911423173, Table 2.

| 항목 | 원문 공기량 Nm³/day |
|---|---:|
| 공정 end-use 모델 합계 | 27,478.23 |
| 누설 추정 | 7,787.92 |
| 모델 총합 | 35,266.15 |
| 실제 생성량 | 37,800.00 |
| 미설명 차이 | 2,533.85 (약 6.7%) |

원문 기준 상태는 293 K 및 1 bar(a) (§3.1). Table 2와 Figure 2에서 잔차를 각 항목에 비례 배분하여 에너지 흐름을 표시한다. 그러나 모델은 일평균이며 누설 압력감소 관측점도 두 점뿐이었다. 배부로 합계를 맞췄다고 공정별 추정의 정확도가 독립 확인된 것은 아니다. 출처: https://doi.org/10.1177/0957650911423173 .

TAKT는 다음의 잔차를 없애지 말고 따로 저장한다.

$$
r_V=V_{\rm measured}-\left(\sum_i\hat V_i+\hat V_{\rm leak}+\hat V_{\rm purge}+\Delta\hat S\right)
$$

모두 m³(ref), residual은 원인 미확정이다. 누설과 미계측 소비를 하나의 누설 계수로 역산하는 것은 식별 불가능할 수 있다. Eret 자료의 공정별 독립 유량 계측값, 잔차의 원인별 분해 및 고주파 입력/출력: not found.

## 5. (d) 공개 데이터의 증거 분류 — 원표·계측 불확실성의 위치

선행 보고서에 쓰인 Kaeser 맵, Arda 24시간 자료, Del Monte 표는 반복하지 않는다. 아래는 추가 원문에서 확인한 자료다. 공개 그래프와 공개 원시 데이터는 서로 다르다.

| ID | 자료(저자/연도/매체) | 실제 데이터 위치/조건 | 독립 검증 가능성과 불확실성 |
|---|---|---|---|
| K1 | Atlas Copco(2022), GA26VSD-175 C80 CAGI-style datasheet | p.1 item 8: 6점, item 9 제로유량, 102 psig | 선언값. 하단 Annex E 공차표; 독립 원시 시험값/온습도/계기 교정 not found. https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsd/GA26VSD%20-%20102psi%20Air%20Cooled.pdf |
| K2 | Atlas Copco(2024), G 250 Pro W-10 | p.1 items 3,4,10–12, 하단 공차 | 선언된 full/zero flow; 실제 short cycling 맵 부재, 제품 공차만. PDF 이미지 확인. https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-fixed-g-series/G250%20Pro%20W%20-%2010%20bar%20-%20145%20psi.pdf |
| K3 | Schmidt & Kissock(2005), ACEEE | Fig.3 실제 lag 기기 전류 이력, Figs.5–7 시뮬레이션 | 실제 전류와 예측 그래프 구분. 동기 유량 실측 및 원시 CSV/계기 불확실성 not found. https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf |
| K4 | CA IOUs(2023), DOE 공개 의견서 | p.2의 150대 CPUC field-evaluated 자료 설명, Figs.2/3, App.C/D | 부하 bin별 계측 kW 및 시간, 일부 실제 유량. 없는 유량은 모델 추정. 시계열 순서/실측 여부 행별 플래그/불확실성 공개 원자료 not found. https://downloads.regulations.gov/EERE-2022-BT-TP-0019-0027/attachment_1.pdf |
| K5 | Marshall(2018), Compressed Air Best Practices | Figs.3–8, 현장 데이터 로거 및 유량계; 건조기 교정 전후 및 제어간극 | 공개 그래프/설명. 원시 동기 수요·전력·압력과 계기 정확도 not found. https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues |
| K6 | Eret 등(2012), Journal of Power and Energy | Tables 1–2, Fig.2, §3.2 압력감소 | 시설 일평균 관측량과 end-use 모델량. 부하 시계열과 독립 공정별 유량계 데이터 not found. https://doi.org/10.1177/0957650911423173 |
| K7 | Ridge & Associates 등(2005), CPUC CAMP 평가 | Table 4-6, App. E CAMP04/05, §I.G에 공급측 3초 로깅 확인 | 공장 배관과 평가 조건, 절감량 검토. 3초 원시 로그와 계기 상세 uncertainty not found. https://www.calmac.org/publications/Final_CAMP_Evaluation_Report.pdf |
| K8 | Picard, Schiffmann, Ahmed(2023), Zenodo, DATED | dated_real_map.parquet 등 파일 목록 | 약 2200만 개 설계의 1D mean-line 계산 결과. 이름에 real이 있어도 시뮬레이션이며 실험 에너지 검증용으로 부적합. https://zenodo.org/records/8200792 |

K8은 공개 데이터라는 이유만으로 실측으로 승격하는 오류의 부정 대조다. 데이터 설명을 열람했지만 파일을 다운로드하여 재계산하지 않았다.

### 5.1 계측과 데이터 처리의 불확실성을 정량 분리

ISO 4376:2024 공개 미리보기 §5.2/5.4/5.5의 전이 측정 요구사항: 압력 측정 ±1% of measured value, 온도 ±1 K, 패키지 전력 ±1% of measured value, 압력 및 전력 로깅 10 Hz 이상. 이것은 해당 시험의 요구 정확도이지 현장 모든 기기가 달성한다는 관측결과가 아니다. 출처: https://www.iso.org/standard/85352.html ; https://cdn.standards.iteh.ai/samples/85352/c5b9b99e80e6469ba423d2b7fda646af/ISO-4376-2024.pdf (§5, 공개 부분). 전문 §6.3 이후 시험 계산 상세 및 실제 제품별 CER 성적서: not found.

예를 들어 SEC=E/V의 상대 표준불확실성은 선형 근사에서

$$
\left(\frac{u(SEC)}{SEC}\right)^2
\simeq
\left(\frac{u_E}{E}\right)^2+
\left(\frac{u_V}{V}\right)^2-
2\frac{\operatorname{cov}(E,V)}{EV}.
$$

u_E[kWh], u_V[m³(ref)]는 각각 표준불확실성, cov의 단위는 kWh·m³(ref); u(SEC)는 kWh/m³(ref). 근거: JCGM 100:2008, Guide to the Expression of Uncertainty in Measurement, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 제조사 ±5% 허용공차를 그대로 1σ로 바꾸지 않는다. 유량이 전력을 이용해 추정된 경우 공분산을 0으로 놓는 것뿐 아니라 입력 자체가 평가 대상 전력과 종속됨을 표시해야 한다.

구별할 오차: (i) 장비 선언 허용공차, (ii) 계측 표준/확장불확실성, (iii) 유량 보정/분모 오차, (iv) 시간동기·aliasing, (v) 그림 읽기 오차, (vi) 모델 구조 및 계수 추정 오차. 실제 현장 계기 u와 공분산: not found. 임의 ±10%로 이를 합성하여 검증을 통과시키지 않는다.

### 5.2 역산 유량의 순환 검증

CA IOUs 의견서 Appendix C/D는 일부 유량이 계측되지 않았을 때 상대 전력으로부터 NREL 곡선의 다항식을 이용해 유량을 추정한다. 출처: https://downloads.regulations.gov/EERE-2022-BT-TP-0019-0027/attachment_1.pdf .

일반화하여 q_hat=f(P)이고 평가 모델이 P_hat=f^{-1}(q_hat)라면 P_hat=P가 되는 것은 역함수의 성질이다. 독립 실험이 아니다. 이 반례는 분석상의 유도이며 해당 기관이 그러한 검증을 수행했다는 비난이 아니다.

추천 메타데이터: q_origin=direct_meter / controller_estimate / inferred_from_power / manufacturer_nominal / simulated / unknown, P_origin과 함께 저장. 같은 모델에서 유도한 목표값을 held-out으로 채택하지 않는다. 데이터가 부하별 bin으로 집계되어 있다면 시간 순서를 복원했다고 주장하지 않는다.

## 6. (e) 독립 검증을 위한 반증 시험 설계

### 6.1 공개 자료로 바로 반증 가능한 제한된 정적 시험

K1 GA26VSD의 공개 맵을 이용한 재현 가능한 진단(독립 blind 실험 아님).

- 가설 H0: 전부하 전력에 유량비를 곱하는 원점 비례 모델이면 충분하다.
- 학습 입력: 164.3 acfm, 29.4 kW, 102 psig. H0를 이 점으로 고정한다.
- 분리 평가 입력: 27.7 acfm, 102 psig; 비교 관측은 시트 항목 8의 7.0 kW.
- 예측: 4.96 kW, 편차 -2.04 kW, 선언값 대비 -29.2%. 실제 흡입 조건이 동일한 정상점이라는 범위에서만 판정한다.
- 대조 H1: 93.9 및 138.4 acfm의 16.8 및 24.5 kW를 사용하여 중간 124.0 acfm을 선형 보간하면 약 22.01 kW; 선언값 21.9 kW와 편차 약 +0.11 kW. 이는 내삽이 해당 한 점에서 나쁘지 않다는 근거이지 동적 정확도를 증명하지 않는다.

출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsd/GA26VSD%20-%20102psi%20Air%20Cooled.pdf .

값을 이미 열람하였으므로 holdout이라는 용어는 학습점 분리의 의미로만 사용한다. 사전에 정한 허용한계가 실제로 있었던 시험으로 소급해 통과/실패를 판정하지 않는다. 서로 다른 자료 출처의 시험값을 무작정 같은 장비의 검증값으로 합치지 않는다.

### 6.2 실제 현장 held-out 후보: 건조기/시퀀서 제어간극 (K5)

Marshall (2018) Figure 5–7의 계측 사례를 독립 재현 후보로 선정한다. 자료: https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues .

**필요 입력 이력:** 감사 전 별도 기기 맵, 고장 여부·공급 경계·정속/VSD 시퀀서 설정·저장 유효체적, 흡입 p,T,RH, 초기 저장 질량 및 모드. 입력 파일은 시간순 (t_s, q_req_process, q_dryer_purge, p_set_low, p_set_high, production_state, dryer_state, controller_config)로 정의한다. 세 압축기의 개별 전력은 입력 금지. 제어 변경과 건조기 밸브 수리의 실제 시각도 별도 사건으로 고정한다. 같은 압력 밴드를 가정하여 이후 관측을 보정하지 않는다.

**평가 이력:** Figure 6의 교정 후 조건 중 새로 확보한 연속 24시간을 미열람 시험창으로 고정하는 설계다(논문 그림에 이미 나타난 총괄 결과를 blind 목표로 삼지 않는다). 공정 실제 요청량은 별도 계측하고, 전체 유량 중 퍼지 유량을 분리한다. 시계열 및 시각·교정기록 원자료: not found. 따라서 지금 재현 실행은 불가능하며, 그래프에서 수요만 디지타이즈하더라도 독립 전달량 및 초기조건이 부족할 수 있다.

**예측 관측량:** 각 압축기 패키지 kW, 공급 합계 kWh, 공정 헤더 공급 m³(ref), 각 포트 압력 bar(abs), 서비스 미달 m³(ref)/min, 상태별 dwell time(s), 시간창의 cycle count. 공정 포트 유량이 공급 부족에 의해 제한되는 경우 측정 전달량을 요청량이라고 입력하지 않는다.

**경쟁 가설:** H0=평균 SEC, H1=정적 기기 맵만, H2=맵+실제 제어기+저장상태+건조기 수요, H3=H2+전이 에너지/전달 지연. 같은 외생 입력과 초기조건을 사용하고 복잡한 모델이 실제로 개선하지 못하면 채택하지 않는다. 어느 수준을 검증했는지 별도 기록한다. K5의 원시값과 불확실성 부족으로 이 비교의 실측 결과: not found.

### 6.3 새 독립 측정으로 즉시 시행 가능한 사전 시험 계약

실측 시계열이 공개되지 않았다는 사실을 숨기지 않고, 작은 실험으로 H0/H1/H2/H3의 취약점을 분리한다. 아래 수치 전부는 **제안한 합성 입력과 시험 설계**이며 실제 장비의 안전 허용조건이 아니다. 운전 전에 해당 장비의 허용범위·최소압력·최소 정지시간을 시설 담당자가 확인해야 한다. 물리 및 계측 설계 근거: https://www.iso.org/standard/85352.html ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf .

Q_L은 해당 시험기에서 같은 압력과 흡입상태로 독립 측정한 최대 정상유량. 유량 명령은 제어 가능한 시험용 수요기에서 발생시키며 소비 공정을 위험하게 조정하지 않는다. 안전상 일정 압력 유지가 불가하면 종료하고 미충족량을 기록한다. 시간 t는 s, W=1200 s, 두 이력 모두 이상적 요청 체적 600 Q_L·s(=m³(ref))이다.

| 창 | t의 정확한 입력 함수 | 총 요청량 | 목적 |
|---|---|---|---|
| T-A | 0≤t<600: q_req=0.8 Q_L; 600≤t<1200: 0.2 Q_L | 600 Q_L·s | 긴 부하/저부하 구간 |
| T-B | 매 120 s마다 첫 60 s는 0.8 Q_L, 다음 60 s는 0.2 Q_L; 10회 | 600 Q_L·s | 같은 총량·평균, 다른 주기 |
| T-C | 매 120 s의 앞 60 s에 0.2 Q_L, 뒤 60 s에 0.8 Q_L; 10회 | 600 Q_L·s | 순서 및 초기 모드 민감도 |

실제 부하 전환 횟수는 요청 프로파일 횟수와 같다고 가정하지 않는다. 실제 제어에 맡기고 계측한다. 모든 프로파일은 장비 안전 범위 내에서만 수행하며, VSD 최소 안정점과 하위 제어범위가 의도적으로 다른 장비는 별도 분리한다. 반복 횟수(예: 3회 이상)는 자원에 따라 사전 지정하는 제안이며 통계 검정력을 보장하는 보편값이 아니다. 초기 압력·온도·가동 상태를 맞추고 끝 저장량 차이를 기록한다. 무작위 순서 또는 독립 날짜로 교란을 통제한다. 독립된 정상점 시험 및 CER 시험으로 계수 식별을 끝내고 T-A/B/C 결과를 본 뒤 보정하지 않는다.

10 Hz 이상 압력·전력을 기록하는 CER 시험의 조건을 별도 시험에 참고하되 실제 공장에서는 유량계 응답·PLC 동기·기기 운전조건에 맞추어 기록한다. 외부 틱이 30초라 하더라도 각 틱에 압력 경계/전이 시각, 에너지 및 유량 적분을 반영한다. 이 30초는 가상 시간 이산화 시험의 예이고 이 공정의 고정 시간 단위라는 주장이 아니다.

### 6.4 결과를 보기 전에 허용오차 결정

$$
e_{E}=\hat E-E,\quad e_V=\hat V_d-V_d,\quad
e_{SEC}=\frac{\hat E}{\hat V_d}-\frac{E}{V_d}
$$

단위 각각 kWh, m³(ref), kWh/m³(ref). V_d와 V_hat_d가 양수인 창에 한정한다.

$$
RMSE_p=\sqrt{\frac{\sum_k w_k(\hat p_k-p_k)^2}{\sum_k w_k}},
\quad
MAE_P=\frac{\sum_k w_k|\hat P_k-P_k|}{\sum_k w_k}.
$$

w_k는 구간 지속시간(s), 압력은 bar(abs), 전력은 kW. 압력 최소값과 저압 지속시간(s) 및 미충족량도 별도 평가한다. 측정과 모델이 다른 시간 격자이면 구간 적분을 일치시키고 고주파 최솟값을 평균으로 덮지 않는다.

핵심 비교는 같은 요청 총량에서 서로 다른 실제 에너지가 나타나는지다.

$$
\Delta E_{BA}=E_B-E_A,\qquad
e_\Delta=(\hat E_B-\hat E_A)-(E_B-E_A)
$$

kWh. |e_Δ|뿐 아니라 측정 차이의 방향 및 불확실성을 평가한다. 관측 |ΔE_BA|가 측정차 불확실성보다 작으면 차이가 없다고 입증한 것이 아니라 구별 불가능이다. 표준불확실성의 전파 근거: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

사전 허용오차를 결정하는 절차(본 보고서의 제안):

1. 응용에서 구별해야 하는 최소 에너지 차이 δ_app[kWh], 최소 압력 p_min, 최대 미충족량 V_unmet,max를 공정 계약에서 정한다. 실제 계약값: not found.
2. 예를 들어 δ_app=1.0 kWh인 의사결정을 위해 차이 오차한계 T_Δ=0.5 kWh를 사전에 선택할 수 있다. 이 숫자는 설명용 정책값으로 출판된 표준이 아니다.
3. 계기 및 동기 오차를 반영한 확장불확실성 U_Δ[kWh]를 추정한다. 실제 계측의 U_Δ를 모르면 통과 판정을 금지한다.
4. 보수적 판정 예: |e_Δ|+U_Δ≤T_Δ이면 pass, |e_Δ|-U_Δ>T_Δ이면 fail, 그 사이 inconclusive. 총에너지, 전달량, 서비스 압력 및 시간에도 해당 단위의 별도 허용한계를 적용한다. U는 허용오차가 아니며 합격한계의 출처도 아니다.
5. 입력·출력 채널 경계, 고장/결측 제외 정책, 시간분할, 장비 맵, 초기/말 상태, 코드/계수/데이터 해시를 고정한다. 검증자는 출력 이력을 별도로 보관한다. 예측 오류를 본 뒤 맵을 재학습하면 새 held-out 창을 요구한다.
6. 모델 단순성 검정: M0가 H2/H3와 동등하게 응용 계약을 만족하고 미충족량 예측이 필요 없는 사용처면 M0 유지. 더 복잡한 모델이 반복 데이터에서도 오차를 줄이지 못하거나 불확실성이 크면 복잡성 추가를 보류한다.

JCGM 100은 불확실성 평가의 근거이고 위 계약은 프로젝트가 선택한 판정 설계다. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 이번 조사에서 실제 독립 계측을 수행하지 않았으므로 T-A/B/C의 검증 통과율 및 오차: not found.

## 7. 공통 물리 엔진 변경 제안: 추가할 것과 추가하지 말아야 할 것

기존 보고서의 상태기계와 장부 위에 다음 필드를 얹는다. 이는 구현 완료 주장이나 표준 강제 스키마가 아니다.

| 추가 레코드 | 필드 / 실패 처리 |
|---|---|
| RatingEvidence | testStandardRevision, boundary, referenceState, directMeasuredChannels, toleranceType, independentlyVerified, validPressure/FlowRange, rawFile/locator |
| TransitionEvidence | CER_kJ, vent/reload timing, atOffloadPressure, minFlow, mode, partialCycleEnergy, measurementRate, sourceURL |
| ControllerFaultState | stuckIdle, overlappingPressureBands, controlGap, disabledSequencer, dryerValveFault, sensorFault, unknown |
| ServiceLedger | requested, generated, delivered, qualified, unmet, leakage, purge, storageDelta, residual, pressureMin, qualityUnknown |
| CounterfactualLedger | base/run IDs, same initial condition, E_total, ΔE_total, start/end storage, service change, accountingAllocation separately |
| ValidationEvidence | splitByEquipment/day, frozen modelHash, inputHash, metricTolerance, instrumentUncertainty, leakageOfLabels, pass/fail/inconclusive, independentObserver |

설계 근거: https://www.iso.org/standard/85352.html ; https://www.govinfo.gov/content/pkg/FR-2025-01-17/pdf/2025-01002.pdf ; https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2011/0085-000094.pdf ; https://downloads.regulations.gov/EERE-2022-BT-TP-0019-0027/attachment_1.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

틱 단위 업데이트에서 상태 소유권을 잃지 않도록 한다. 저장질량·압력·온도, 운전모드, 경과 시간, 전이 중 에너지, 제어기 상태와 누적 체적을 저장/복원한다. 완전 사이클만 계산한 뒤 틱 경계에서 전이 에너지를 버리는 구현을 금지한다. 두 다른 내부 적분 주기로 같은 입력을 재생하여 에너지/체적/최소압력이 사전 수치 오차예산 내인지 시험한다. 이는 ISO 4376의 전이 에너지 개념을 엔진에 적용한 설계 제안이다. 출처: https://www.iso.org/standard/85352.html .

구현 순서는 (1) 평균과 한계 비용의 분리, 서비스 미충족 장부; (2) 전이 에너지·제어 간극의 최소 상태; (3) 장비 및 처리장치 맵의 독립 계측; (4) 홀드아웃 성과에 따른 세부 모델 추가 순서를 권고한다. 실측되지 않은 CER이나 누설을 다른 계수에서 마술처럼 추론하는 기능은 추가하지 않는다.

## 8. 연구의 한계, 증거 판정 및 반대 관점 자체에 대한 비판

- 직접적인 독립 에너지사업 평가에서 평균효율 오용이 반복됨: 확인. 다만 모든 현장/방법의 오차율로 일반화 불가. https://www.ilsag.info/wp-content/uploads/SAG_files/Evaluation_Documents/Ameren/AIU_Eval_Reports_PY8/AIC_PY8_CI_RCx_Report_FINAL_2017-02-08.pdf
- 새 ISO 사이클 에너지 시험법 발행: 확인. 표준의 원문 전체, 해당 제품별 CER 실측 분포, 국제 라운드로빈 시험 재현성 및 산업 채택률: not found. https://www.iso.org/standard/85352.html
- 정속보다 VSD가 항상 유리하다는 가설의 실패 조건: 가이드 및 현장 감사에서 확인. 제어/퍼지/사이클의 효과를 개별적으로 무작위 할당한 실험: not found. https://natural-resources.canada.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air ; https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues
- 특정 압축기 모델의 실제 장기 무부하와 CER 계수, 다양한 흡입조건/압력에서의 독립 성능 맵: not found. 공개 선언점은 확보했으나 실험 원로그와 다르다.
- 실제 공정 및 공급 시스템의 동기 고주파 FAD/실전력/압력/노점 원시 데이터와 초기 제어상태까지 포함한 새 독립 완전 데이터셋: not found. 현장 그래프·일평균 수치·부하별 집계는 확보했다. https://downloads.regulations.gov/EERE-2022-BT-TP-0019-0027/attachment_1.pdf ; https://doi.org/10.1177/0957650911423173
- 정확히 동일한 M0/M1/M2 모델과 데이터에 대한 제3자의 출판된 실패 복제, 통계적 영효과(null result), 실패 빈도의 모집단 추정: not found. 실패를 찾는 관점의 목적상 사례 선택 편향이 있다. 실제 절감이 검증된 반대 사례도 §4.4에 명시했다.
- 일부 공개 PDF 페이지의 스크린샷을 시도했지만 접근 오류가 있었다. G 250 Pro W-10 시트는 페이지 이미지 확인에 성공했고 나머지는 공개 텍스트/표 및 출처 위치를 확인했다. 그림의 좌표를 임의로 수치화하지 않았다.
- 본 보고서는 실제 엔진 코드나 압축기 실험을 실행하지 않았다. 정적 시트의 산술 반례와 새 실험 설계를 검증 완료로 승격하지 않는다. 사용자가 지정하지 않은 공통 기준 상태 유지, 합성 1200초 시험, 예시 오차예산은 연구자의 설계 선택이다.

## 9. 이번 시각이 우리 사례에 바꾸는 것 — 권고/출처 최종표

| C101-critic ID | 우리 경우에 바뀌는 판정·구현 | 근거 URL |
|---|---|---|
| C101-C01 | 공정의 배부 SEC를 절감단가로 사용 금지. 동일 서비스 조건의 시설 전체 ΔE를 계산 | https://www.ilsag.info/wp-content/uploads/SAG_files/Evaluation_Documents/Ameren/AIU_Eval_Reports_PY8/AIC_PY8_CI_RCx_Report_FINAL_2017-02-08.pdf ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf |
| C101-C02 | FAD 기준·흡입 절대압·시험판본·K5/K6·유량 출처를 별도 저장; 과거 보정 코드 검토 | https://www.govinfo.gov/content/pkg/FR-2025-01-17/pdf/2025-01002.pdf |
| C101-C03 | ISO 4376:2024 CER 및 전이 지연을 검증 항목으로 추가. 정적 성능표로 사이클 검증 선언 금지 | https://www.iso.org/standard/85352.html ; https://cdn.standards.iteh.ai/samples/85352/c5b9b99e80e6469ba423d2b7fda646af/ISO-4376-2024.pdf |
| C101-C04 | 무부하 전력비 범용 상수 고정 금지; 제품별 상태와 블로다운 계측. 0 표기를 정확한 0으로 해석 금지 | https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2005/SS05_Panel01_Paper13.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsd/GA26VSD%20-%20102psi%20Air%20Cooled.pdf |
| C101-C05 | VSD 안정 운전 범위와 기저기 제어 간극, 퍼지 고장, 경쟁 상태를 반증 시험에 포함 | https://www.airbestpractices.com/system-assessments/compressor-controls/assessment-reveals-air-compressor-control-gap-issues ; https://natural-resources.canada.ca/energy-efficiency/energy-star/energy-efficiency-reference-guide-compressed-air |
| C101-C06 | 요청량·생성량·실제 전달량·유효 서비스·잔차·저장차를 분리. 공정 서비스 미달을 절감으로 인정하지 않음 | https://doi.org/10.1177/0957650911423173 ; https://www.iso.org/standard/46580.html?browse=tc |
| C101-C07 | 역산 유량, 시뮬레이션 자료, 제품 선언치, 직접 실측을 분리. 파생량으로 순환 검증 금지 | https://downloads.regulations.gov/EERE-2022-BT-TP-0019-0027/attachment_1.pdf ; https://zenodo.org/records/8200792 |
| C101-C08 | 제품 공차와 계기 uncertainty를 분리; 동기 계측·독립 날짜·사전 오차한계로 평균 및 동적 정확도 반증 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.iso.org/standard/85352.html |
| C101-C09 | 실패만 골라 모든 축약 모델을 폐기하지 말고 실제 목적별 합격 조건과 독립 평가로 승격 | https://www.calmac.org/publications/Final_CAMP_Evaluation_Report.pdf ; https://www.ilsag.info/wp-content/uploads/SAG_files/Evaluation_Documents/Ameren/AIU_Eval_Reports_PY8/AIC_PY8_CI_RCx_Report_FINAL_2017-02-08.pdf |
