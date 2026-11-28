---
id: M123-webgpt-critic
question_id: M123
domain: manufacturing-processes
source: webgpt-critic
title: 스크루 압출의 토출량과 다이 압력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SCREW_EXTRUSION 행의 공정 모델·실측 연결 한계
---
# M123 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M123 — 스크루–다이 정상 운전점 축약 모델: 반례, 실패 조건, 재현성 및 반증 시험

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터의 비반도체 공정 라이브러리와 공통 물리 엔진. 일반 채팅에서 직접 웹 검색 및 공개 원문 확인을 수행하였다. Deep Research 미사용.

## 0. 핵심 판정

**단축 스크루–다이 교점 모델은 폐기할 모델이 아니라, 매우 구체적인 경계조건 아래에서만 채택할 모델이다. 특히 공급 방식에 따라 배압이 처리량을 결정한다는 전제 자체가 뒤집힌다. 처리량만 맞추어서는 압력, 동력, 온도 및 제품 품질을 검증했다고 할 수 없다.**

기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M123/webgpt.md, 읽은 blob f98108481f69827b638b5739e6b7bc7e88cdcd4d)의 기본 모델·점도 계수 표·Rathner 2022 배압곡선·Herzog 자료를 반복하지 않는다. 이번에는 다음과 같은 독립적인 반증 자료를 추가한다.

| 반증 | 실제 증거 | 모델 판정 |
|---|---|---|
| 배압 증가가 항상 처리량 감소를 유발한다 | 홈 공급부가 있는 전체 압출기에서 배압 변화에도 유량 영향이 관찰되지 않은 사례 | 공급 지배형과 용융 펌핑 지배형을 구분 |
| 회전수를 올리면 항상 비례하여 생산량이 증가한다 | 펠릿 형상과 공급부에 따라 고속에서 처리량 증가가 둔화 | 공급량, 펠릿 형상 및 호퍼 용량을 상태로 관리 |
| 유량 오차가 작으면 압력도 정확하다 | BAAM에서 1-D 뉴턴 모델의 유량 예측은 최대 약 14% 차이였으나 압력은 크게 불일치 | 압력과 유량을 독립적으로 합격 판정 |
| 별도 유변계 물성은 오차가 무시 가능한 참값이다 | NPL 기관 간 시험의 전단점도 재현성 27–35% | 물성 불확도와 적용범위를 버전 관리 |
| 설정온도 또는 단일 온도 센서로 충분하다 | 반경방향 온도 불균일, 공급 제한 시 온도 증가 실험 | 실제 용융온도 분포 또는 불확도 필요 |

첫 행 및 두 번째 행: Johann, Mehlich, Laichinger, Bonten (2022), Polymers 14(5), 898, https://doi.org/10.3390/polym14050898 ; Davis, Gramann, Noriega, Osswald (1998), Polymer Engineering & Science 38(7), 1199–1204, https://doi.org/10.1002/pen.10288 .
세 번째 행: Dvorak 등 (2019), Solid Freeform Fabrication Symposium, https://utw10945.utweb.utexas.edu/sites/default/files/2019/107%20Measurement%20and%20Analysis%20of%20Pressure%20Profile%20withi.pdf .
네 번째 행: Rides, Allen (1996), NPL CMMT(A)25, https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf .
다섯 번째 행: Abeykoon, Martin, Li, Kelly (2014), Applied Mathematical Modelling 38(4), 1224–1236, https://doi.org/10.1016/j.apm.2013.08.004 ; Rathner 등 (2021), Polymers 13(6), 944, https://doi.org/10.3390/polym13060944 .

판정 등급: **확립**은 제시한 가정 내부의 보존식과 수학적 귀결, **조건부 실험**은 해당 기계·재료의 관측, **관행**은 자주 채택되지만 별도 검증이 필요한 근사, **쟁점**은 물리적 원인 또는 외삽 가능성이 확정되지 않은 사항, **제안**은 TAKT의 구현·시험 계약이다. 일반적인 기술의 반증과 동일 실험의 독립 재현 실패는 구별한다. 본 조사에서 후자를 명확히 보고한 단축 스크루–다이 모델 재현 논문: not found. 대신 직접적인 실험 불일치, 다른 운전 영역에서의 반대 결과, 기관 간 물성 재현성 시험을 확인했다.

### 0.1 조사 범위와 제한

검색: grooved feed pressure invariance, smooth barrel characteristic curves, starve-fed output pressure, hopper limited solids conveying, BAAM pressure profile analytical deviation, PLA pressure throughput table, capillary rheometry intercomparison, viscous heating correction, melt temperature profile, transient pressure overshoot. 원문 공개 PDF 및 본문 인덱스, 학술기관 초록, 제조사 사양을 대조하였다. 일부 MDPI 본문 429, PMC reCAPTCHA, Wiley 403이 발생하여 공개 검색 인덱스에 제공되는 원문 표·본문 및 대체 공개 PDF를 사용했다. PDF 이미지 확인 요청도 cache miss가 발생하였다. 따라서 도표 좌표를 직접 수치화하지 않고 확인한 표 또는 저자가 명시한 수치만 인용한다. Davis 공개 저자 PDF의 본문과 표·그림 캡션은 확인했지만 Fig.3/5의 실제 좌표 및 압력 계측 불확도는 not found. 실제 TAKT 구현, 새 실험, 독립 검증 결과 및 허용오차 승인: not found.

범위 가정: 열가소성 수지의 연속 단축 스크루 압출로 한정한다. 이축 혼련, 왕복 사출 스크루, 금속 소성 압출, 입자 고농도 전극 슬러리 등을 동일한 모델로 판정하지 않는다. 사용자 장비와 소재가 특정되지 않아 실험 범위를 공통 기본값으로 채택하지 않는다.

## 1. (a) 공정 경계 및 계측 — 경계를 잘못 잡으면 물성식이 맞아도 틀린다

### 1.1 반례 A: 공급 지배와 펌핑 지배를 혼동

Davis 등(1998)의 공개 저자 원고는 45 mm, L/D=25의 두 시스템(매끈한 배럴과 홈 공급부)에서 동일 LDPE, 4개 회전속도 및 4개 다이 제한 조건을 비교한다. Fig.3은 매끈한 배럴의 배압 의존 특성, Fig.5는 홈 공급부의 상대적인 압력 비의존 특성을 가리킨다. 홈 시스템에서도 압력 생성 능력을 초과하면 처리량이 급격히 저하될 수 있다고 설명한다. 두 스크루 설계가 서로 달라 홈의 효과만을 분리한 단일 인과 실험으로 읽으면 안 된다. 원문: https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; 출판본: https://doi.org/10.1002/pen.10288 .

별도의 Johann 등(2022)은 전체 압출기와 공급부만의 시험을 비교했다. Fig.12b의 헬리컬 홈 공급부 및 PP에서는 50, 100, 200 bar의 다이 배압을 비교했을 때 처리량에 영향이 없었다고 보고한다. Fig.12a의 PE 및 50 bar에서는 홈 공급부 단독 결과와 전체 압출기의 처리량 차이가 약 3–5%인 반면 매끈한 배럴에서 전체 장비와 공급부 단독 결과의 차이는 28–48%였다. 이 수치는 저자가 보고한 비교 차이이지 측정 불확도나 모든 장비의 상대오차가 아니다. 출처: https://doi.org/10.3390/polym14050898 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8912641/ (§3.4 및 Fig.12).

이를 해석하는 데 중요한 것은 전역 압력 감도와 국소 압력 감도가 다르다는 점이다. 매끈한 계량부의 고전식은 입구압과 온도를 고정하고 헤드압만 바꿀 때의 감도이다. 공급부가 압력을 생성하면 계량부 입구압은 더 이상 고정 경계가 아니다. 홈 배럴에 대한 비의존성 관측을 국소 운동량 보존의 반례로 주장할 수는 없다.

### 1.2 반례 B: 부분 충전, 공급 제한

Rathner, Tranchida, Roland, Ruemer, Buchmann, Amsüss, Steinbichler (2021), Polymers 13(6), 944의 실험은 VHMWPE 성분을 포함한 PE에서 공급률을 바꾸었다. 50 및 200 rpm에서 공급 감소에 따라 토출량도 감소했다. 100% 공급 대비 25% 공급, 200 rpm에서는 용융온도가 220°C에서 291°C로 증가했다. 300 bar 배압에서 25% 공급이면 상류 센서들의 압력이 거의 사라진다. 즉, 입력을 회전수 및 다이만으로 구성하면 동일 회전수에 다른 실제 출력이 나타날 수 있다. 공급률의 변화가 냉각과 동력에도 단순한 방향의 효과만 내지 않는다. 출처: https://doi.org/10.3390/polym13060944 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8003239/ (Table 3, Figs.5–9).

별도의 Wilczyński, Nastaj, Lewandowski, Wilczyński (2014), Polymer Engineering & Science 54(10), 2362–2374는 부분 충전율과 용융/압력 분포를 포함한 모형을 실험적으로 비교했다. 공개 초록만 확인: https://doi.org/10.1002/pen.23797 . 저자의 유량·충전율 원시 수치 및 불확도: not found.

[확립: 질량 보존] 모델 경계를 호퍼부터 다이 출구까지 잡는 경우,

$$
\frac{dM}{dt}=G_f-G_o-G_{\mathrm{loss}},\qquad
M_{k+1}=M_k+\int_{t_k}^{t_{k+1}}(G_f-G_o-G_{\mathrm{loss}})\,dt.
$$

M [kg]: 경계 안의 전체 재료 질량, G_f/G_o/G_loss [kg/s]: 공급/토출/경계 밖 손실 질량유량, t [s]. 정상상태에서 손실이 없으면 G_o=G_f이다. 공급기가 G_f를 실제로 강제하는 부분 충전 시스템이라면 주어진 G_f에 맞추어 충전 길이 및 압력을 찾아야 한다. 완전 충전 모델로 G_o를 또 강제하면 방정식이 과잉 지정될 수 있다. 위 식은 보존식에서의 자체 유도이며 부분 충전의 실험 근거는 https://doi.org/10.3390/polym13060944 이다.

[제안] 공급 제한 모델은 G_o=min(G_f,G_pump) 같은 용량 상한을 계획 단계에서 쓸 수 있으나, 이 값 자체를 압력/충전율 예측으로 사용하지 않는다. 정상상태로 지속될 수 없는 입력이면 상류 축적, 미충전 또는 운전 불가능으로 처리한다. 압력 클램핑으로 숨기지 않는다.

### 1.3 반증에 필요한 입력 및 측정 계약

| 계측 항목 | 고전식이 숨기는 문제 | 추가 계측/기록 (제안) | 근거 URL |
|---|---|---|---|
| 실축 속도 N [rev/s] | 설정값만으로 공급 및 토출 상태 미확인 | 원시 rpm 및 실제 축 속도, 공급기 질량유량, 시간표 | https://doi.org/10.3390/polym13060944 |
| 호퍼/펠릿 | 같은 rpm이라도 펠릿 기하에 따라 공급 포화 시점 변화 | 펠릿 치수, 형상, 벌크밀도, 공급부 홈 형상/온도, feed mode | https://doi.org/10.3390/polym14050898 |
| 계량부 | 충전율 및 용융율이 항상 1이라는 가정 | 축방향 압력 분포, 부분 충전 여부와 그 근거, 실제 유효 길이 | https://doi.org/10.1002/pen.23797 ; https://doi.org/10.3390/polym13060944 |
| 스크루·다이 형상 | CAD 지름/길이만으로 복잡한 압손을 대표할 수 없음 | 실제 채널 깊이·폭, 플라이트 간극, 센서 위치, 어댑터·필터·다이 수축부·랜드 분리 | https://doi.org/10.1002/pen.10288 ; https://utw10945.utweb.utexas.edu/sites/default/files/2019/107%20Measurement%20and%20Analysis%20of%20Pressure%20Profile%20withi.pdf |
| 실제 용융온도 T [K] | 벽면 열전대는 금속벽 온도 영향을 받으며 반경 온도 불균일을 놓칠 수 있음 | 센서 좌표, 침투 길이, 다점 또는 대표 온도와 분포 폭, 교정·응답시간 | https://doi.org/10.1016/j.apm.2013.08.004 ; https://doi.org/10.1179/174328905X72003 |
| 점도 η [Pa·s] | 같은 소재의 유변계 결과도 기관에 따라 차이 | 여러 전단율·온도·압력, 다이 재질 및 치수, 보정 이력, 반복/재현성 | https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf ; https://doi.org/10.3390/polym13234094 |
| 압력 p [Pa] | 정적 정확도와 동적 피크 포착은 다른 문제 | 교정 성적서, FS, 데이터 수집 주기, 열 영점 이동, 센서 사이 시간 동기화 | https://utw10945.utweb.utexas.edu/sites/default/files/2019/107%20Measurement%20and%20Analysis%20of%20Pressure%20Profile%20withi.pdf |
| 처리량 G [kg/s] | 과도응답을 포함한 평균 질량유량과 정상값 혼동 | 수집 시작/끝 및 안정 구간의 질량 변화, 반복별 데이터 | https://doi.org/10.3390/polym15193878 ; 위 Dvorak 원문 |

온도계 비교의 근거: Abeykoon 등(2014)은 온도 프로파일을 모델링할 때 단일점/벌크 센서의 한계를 지적하였다. Kelly, Brown, Coates (2005), Plastics, Rubber and Composites 34(9), 410–416은 열전대 격자 등의 측정에서 스크루 설계 및 헤드압에 따라 온도장이 달라짐을 확인하였다. https://doi.org/10.1016/j.apm.2013.08.004 ; https://doi.org/10.1179/174328905X72003 . 균질화되지 않은 용융체에 스칼라 온도 하나를 부여하는 것은 관행적 근사이며 자동 인증 대상이 아니다.

## 2. (b) 지배식의 실패 조건 — 무엇을 수학적으로 보장할 수 있는가

고전식의 세부 형상 급수 및 전단박화 적분식은 기존 보고서에 있으므로 본 절은 실패를 식으로 드러내는 데 집중한다. 교재의 독립 추가 참고: S. Middleman (1977), Fundamentals of Polymer Processing, McGraw-Hill (Dvorak 2019 참고문헌 [2]); Y. Béreaux, J.-Y. Charmeau, M. Moguedet (2009), Journal of Materials Processing Technology 209(1), 611–618, https://doi.org/10.1016/j.jmatprotec.2008.02.070 . 후자의 공개 초록은 전체 스크루를 펌프로 모델링하는 접근에서 용융 구간이 상대적으로 길어지면 토출량과 압력 분포에 대한 영향이 커지는 조건을 명시한다. 유료 논문 전문: not found.

### 2.1 뉴턴 기준식과 압력 감도의 조건

[확립: 제한 가정 및 자체 유도] 완전 충전된 넓은 평판형 계량 채널의 등온·무미끄럼·층류 모델은

$$Q_s=AN-\frac{B}{\eta}(p_h-p_i),\qquad
Q_d=\frac{C}{\eta}(p_h-p_o).$$

$$A=\frac{wh\pi D\cos\theta}{2},\quad B=\frac{wh^3}{12 L_c},\quad C=\frac{\pi R^4}{8L_d}.$$

N [rev/s], w/h [m]는 실제 채널 폭/깊이, D [m]는 스크루 지름, θ는 원주방향 기준 나선각, L_c [m]는 펼친 채널 길이, R [m]는 원형 다이 반경, L_d [m]는 랜드 길이, p_i/p_h/p_o [Pa]는 계량부 입구/헤드/출구압, η [Pa·s]는 동일한 일정 점도. A [m³/rev], B,C [m³], Q [m³/s]. 단일 플라이트, 측벽·누설 생략. G=ρQ [kg/s], ρ [kg/m³]. 뉴턴 식의 가정과 문헌 근거: https://doi.org/10.3390/polym14050875 (기존 조사와 공통인 방정식 참조); https://doi.org/10.1016/j.jmatprotec.2008.02.070 .

정상 교점을 대수적으로 풀면

$$p_h=\frac{\eta AN+Bp_i+Cp_o}{B+C},\qquad Q=\frac{C}{B+C}\left[AN+\frac{B}{\eta}(p_i-p_o)\right].$$

p_i=p_o인 특수 경우, Q=ANC/(B+C)로 **점도가 약분된다**. 반면 압력 상승은 η에 비례한다. 따라서 이 모델에서 토출량을 실측과 맞추더라도 η의 정확성은 입증할 수 없다. Q로만 추정하면 A와 B/C의 조합만 식별되고, 압력 측정 없이 점도를 구할 수 없는 구조적 식별 불능이다. 이 결론은 위 식으로부터의 자체 유도이다. 유량은 비교적 맞지만 압력이 맞지 않는 실제 사례는 Dvorak 등(2019), Fig.8, https://utw10945.utweb.utexas.edu/sites/default/files/2019/107%20Measurement%20and%20Analysis%20of%20Pressure%20Profile%20withi.pdf 에서 확인된다.

국소 감도는

$$\left.\frac{\partial Q_s}{\partial p_h}\right|_{p_i,N,\eta}=-\frac{B}{\eta}.$$

그러나 배압 변화에 p_i와 η가 함께 변화할 때 총미분은

$$\frac{dQ_s}{dp_h}=-\frac{B}{\eta}\left(1-\frac{dp_i}{dp_h}\right)+\frac{B(p_h-p_i)}{\eta^2}\frac{d\eta}{dp_h}$$

이다(N과 기하 일정). 이것이 0에 가까워지는 조건이 있을 수 있으며, 부호도 국소 감도만으로는 정할 수 없다. 홈 공급부 반례를 해석하는 식이지 Johann 실험에서 dp_i/dp_h를 측정했다는 주장은 아니다. 실제 근거: https://doi.org/10.3390/polym14050898 ; https://doi.org/10.1002/pen.10288 .

다이 형상 민감도 자체 유도: 같은 압력에서 Q_d∝R^4이므로 dQ_d/Q_d≈4dR/R. 동일 단위의 반경 오차를 지름 오차로 오인하거나 반경·지름 식을 혼용하면 심각한 오차가 생긴다. 올바른 Newtonian 원형 랜드 계수는 πR^4/(8L_d)=πD_d^4/(128L_d)이다(D_d=2R). Dvorak 2019 공개 원문의 식 (4) 텍스트에는 (D/2)^4/128L 형태로 추출된다. 이것이 실제 인쇄식이라면 D를 직경으로 설명하는 문맥과 16배 불일치한다. PDF 화면 판독/저자 코드/정오표는 not found이므로 인쇄 오류인지 추출 오류인지, 또는 Fig.8에 영향을 주었는지는 단정하지 않는다. 구현에서는 독립적인 원형관 해석 시험으로 검산해야 한다. 출처: 동일 Dvorak 원문 및 위 식의 유도.

### 2.2 전단박화의 선형 중첩 오용

[확립: 일반화 뉴턴 구성식 내부] τ=K|γ̇|^(n−1)γ̇. K [Pa·s^n], n [무차원], τ [Pa], γ̇ [s⁻¹]. τ(γ̇_1+γ̇_2)≠τ(γ̇_1)+τ(γ̇_2)가 일반적으로 성립한다. 예를 들어 n=0.5, γ̇_1=γ̇_2=1 s⁻¹이면 총응력은 K√2(단위 포함), 개별 응력 합은 2K이다. 이는 설명을 위한 가상 수치이지 실험 결과가 아니다. 따라서 drag와 backflow에 각각 서로 다른 겉보기 점도를 대입해 선형으로 빼는 방식은 정확해가 아니다.

넓은 채널에서 g=(p_h−p_i)/L_c [Pa/m], U=πDNcosθ [m/s]로 두고,

$$
\tau(y)=\tau_0+gy,\quad
s(\tau)=\operatorname{sgn}(\tau)(|\tau|/K)^{1/n},
\quad \int_0^h s(\tau_0+gy)\,dy=U.
$$

$$Q_s=w\int_0^h(h-y)s(\tau_0+gy)\,dy.$$

y [m]는 벽에서의 위치, τ_0 [Pa]는 경계조건으로 결정되는 미지 응력. 위 식은 운동량 보존 및 power law의 직접 적분이다. 1차원 수치근 풀이가 가능하더라도, 측벽·곡률·횡유동·누설을 검증한 것은 아니다. 근거: https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym11020334 .

원형 다이의 무미끄럼 power law 해(직접 적분):

$$Q_d=\frac{\pi n}{3n+1}R^{3+1/n}\left(\frac{\Delta p_d}{2KL_d}\right)^{1/n},\quad \Delta p_d=p_h-p_o>0.$$

폭 W≫H인 평행판 다이(전체 간격 H):

$$Q_{d,\mathrm{slit}}=\frac{2W n}{2n+1}\left(\frac{H}{2}\right)^{2+1/n}\left(\frac{\Delta p_d}{KL_d}\right)^{1/n}.$$

W,H [m]. n=1에서 뉴턴 원형/슬릿 해를 되찾는 것이 구현 검산의 필요조건이다. 근거: 기존 조사에서 확인한 모세관 관계 https://doi.org/10.3390/polym17202782 ; 비등온 유변계 문제 https://doi.org/10.3390/polym13234094 .

위 power law 다이의 고정 유량 압력 역식은

$$\Delta p_d=2KL_d\left(\frac{(3n+1)Q}{\pi nR^{3+1/n}}\right)^n.$$

따라서 고정 n 및 Q에서 압력은 K에 비례하지만, 고정 압력에서 Q∝K^(−1/n)이다. n=0.33의 가상 예에서 K가 10% 증가하면 Q 비율은 1.1^(−1/0.33)≈0.749가 된다. 약 25% 감소라는 계산은 단순 다이와 고정 압력에 대한 민감도 예시일 뿐 전체 압출기에서의 변화가 아니다. K의 단위가 n에 따라 바뀌므로 n이 다른 물성을 K 값만으로 비교해서도 안 된다.

### 2.3 벽 미끄럼, 입구 압손, 압력 의존 점도의 상쇄

원형관에서 벽 미끄럼 속도 v_slip [m/s]를 별도 부가하면

$$Q=Q_{\mathrm{no-slip}}+\pi R^2v_{\mathrm{slip}}.$$

완전 발달 원형 단면에서 속도장 전체에 일정 미끄럼 속도를 더하는 자체 유도식이다. 벽응력 τ_w=RΔp/(2L_d)에 대한 미끄럼 법칙 및 보정의 독립 측정이 필요하다. 모세관 유변계에서는

$$\Delta p_{\mathrm{meas}}=\Delta p_{\mathrm{land}}+\Delta p_{\mathrm{entry}}+\Delta p_{\mathrm{other}}.$$

측정 총압력을 랜드 압력으로 쓰면 점도가 과대 추정될 수 있지만, 미끄럼을 무시한 겉보기 점도는 과소 추정될 수 있다. 이런 효과가 상쇄되어 우연히 적합도가 좋아질 수 있다는 것은 본 보고서의 식 기반 진단이다. 압력과 온도·전단·미끄럼 및 입구 효과의 독립 측정 필요성: Hatzikiriakos (2026), Journal of Rheology 70, 459–482, https://doi.org/10.1122/8.0001134 (공개 초록 확인; 전문 not found); NPL CMMT(A)25, https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf .

[관행/조건부] 국소 온도·압력 민감도를 다음처럼 근사할 수 있다.

$$\ln \eta=\ln \eta_{\mathrm{ref}}(\dot\gamma)-\alpha_\eta(T-T_{\mathrm{ref}})+b_p(p-p_{\mathrm{ref}}).$$

α_η=−∂lnη/∂T [K⁻¹], b_p=∂lnη/∂p [Pa⁻¹]. 양의 b_p를 가정한 국소 Barus형 모델로, 소재별 계수와 독립 고압 유변시험이 필수이다. 참고: https://doi.org/10.1080/00222348.2015.1051927 (PA6/PET/LDPE/PP의 가압 출구 모세관 시험, 공개 초록); https://doi.org/10.1155/2023/2020247 (측정법 리뷰, 공개 초록). 이 두 자료에서 TAKT 대상 소재의 정확한 b_p와 공분산: not found. 여러 압력과 온도를 동시에 바꾸어 얻은 상관계수만으로 두 민감도를 분리하지 않는다.

### 2.4 유변계 자체에서의 점성발열: 독립 계수도 오염될 수 있다

Wen, Wang, Cyue, Kuo, Hsu, Chang (2021), Polymers 13(23), 4094는 모세관 시험 중 점성발열을 고려하지 않으면 점도 측정에 큰 오차가 생길 수 있음을 실험 압력손실과 비등온 해석 비교로 검토했다. 소재 5종의 결과에서는 벽 부근 온도를 기반으로 한 등가 점도 보정 접근을 제시했다. https://doi.org/10.3390/polym13234094 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8659291/ .

[자체 유도: 영향도 척도]

$$\mathrm{Na}=\frac{\alpha_\eta\eta\dot\gamma^2h_*^2}{k_{\mathrm{th}}},\quad
\mathrm{Fo}=\frac{a_{\mathrm{th}}t_{\mathrm{res}}}{h_*^2},\quad
t_{\mathrm{res}}=\frac{M}{G_o}.$$

h_* [m]는 선택한 열 확산 거리(다이 반경 또는 채널 깊이 등, 정의 기록), k_th [W/(m·K)]는 열전도도, a_th [m²/s]는 열확산도, t_res [s]는 정상 상태 평균 재료 체류시간 근사, Na/Fo는 무차원. Na는 발열 영향, Fo는 열 확산 시간 대비 체류시간을 비교하는 척도이다. Na≈1을 보편적인 합격/불합격 단절점으로 적용하지 않는다. 실제 논문 정의와 사용 길이의 차이를 확인해야 한다. Wen의 경험적 스케일링을 공장 스크루 전체에 전용할 수 없다. 근거: https://doi.org/10.3390/polym13234094 ; https://doi.org/10.1002/pen.10288 .

예를 들어 α_η=0.015 K⁻¹로 가정한 국소 지수식에서 10 K 온도 과대 입력 시 η 비율은 exp(−0.15)≈0.861이다. 이는 온도계 불확도를 무시할 수 없는 경우의 설명용 계산이지 특정 수지의 측정값이 아니다. 실제 유사 크기의 계수는 다음 절에서 별도로 보고한다.

### 2.5 더 정확한 수치 모형도 실험 검증을 대체하지 않는다

Roland, Kommenda, Marschik, Miethlinger (2019), Polymers 11(2), 334는 특수 스크루에 적용할 수 있도록 기존 근사식을 확대했다. 기존 모델에 대해 무차원 토출량 Π_V<2.0 및 낮은 n에서 압력 기울기 Π_p,z≥−0.5의 제한을 지적하고, 제안식은 Π_p,z≥−1.0 및 피치/배럴 지름 비 t/D_b≤2.4를 다루도록 개발되었다. Π_V, Π_p,z는 원문이 정규화한 무차원 유량 및 압력 기울기이며, 일반 SI 압력·유량과 직접 비교할 수 없다. Table 1의 전체 범위 및 정규화 정의를 확인한 구현만 허용하며 이번 조사에서 해당 표 전체를 독립 전사하지 않았다(not found). §4의 회귀에는 수치 설계점 및 최종 모델 선택용 데이터가 이용되었다. 저자가 보고한 좋은 적합도는 해당 수치모형의 근사 정확도이며 실장비 압력–토출량 측정 불확도를 의미하지 않는다. 출처: https://doi.org/10.3390/polym11020334 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6419227/ .

[제안] 이 차이를 solver_verification, surrogate_verification, experimental_validation, intended_use_acceptance의 서로 다른 상태로 저장한다. 수치근 수렴, CFD 근사, 동일 시드 재생, 실측 재현을 하나의 'verified' 플래그로 합치지 않는다.

## 3. (c) 계수와 운영범위: 작은 표준편차라는 착시

### 3.1 20개 기관의 직접 재현성 비교 — 점도 참값 가정의 반증

M. Rides, C. R. G. Allen (1996), National Physical Laboratory 보고서 CMMT(A)25, Capillary extrusion rheometry intercomparison using polyethylene and glass-fibre filled polypropylene melts: measurement of shear viscosity and entrance pressure drop. 원문 https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf (§2–6, Table 1–2, Figs.1–16).

20개 기관에 동일 공급 재료를 나누어 ISO 11443:1995 기반 시험을 실시했다. HDPE 190°C, 유리섬유 충전 PP(GFPP) 230°C. 입구 압손 및 Rabinowitsch 보정이 포함되었지만 결과 산포가 남았다. 녹은 수지의 표면 파괴가 발생한 데이터는 제외했고 GFPP에서 일부 이상치도 제거했다. 따라서 정상품 범위로 한정된 결과라는 선택 조건이 있다.

| 지표 | 보고 범위 [%] | 해석 |
|---|---:|---|
| 전단점도 반복성 | 20–24 | 동일 시험실 조건에서의 정밀도 한계 |
| 전단점도 재현성 | 27–35 | 기관 간 비교의 정밀도 한계 |
| 압출 압력 반복성 | 20–38 | 압력 측정의 반복 비교 |
| 입구 압손 재현성 | 42–56 | 압력차 및 입구 보정의 산포 |
| 방법 사양으로 계산한 점도 불확도 | 2.5–19 | 사용 센서 범위 및 시험조건에 따라 달라지는 예 |

위 반복성/재현성 수치는 원문이 요약한 95% 수준의 정밀도 지표이다. 개별 측정값의 표준불확도나 현행 규격의 보편적인 허용오차로 해석하지 않는다. 상한 쪽은 GFPP, 하한 쪽은 HDPE이다. 원문 URL: https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf .

Table 1의 예에서 사용 압력이 센서 full scale의 100%일 때 점도 불확도 계산값 2.5%였던 조건이 10% 사용 시 17.8%로 증가한다(열 민감도와 열화 효과를 넣지 않은 행). 따라서 저압 점에 동일한 %reading 정밀도를 가정하거나, 동일 시험실 회귀의 작은 잔차를 다른 장비 재현성으로 간주하는 것은 위험하다. 현대 장치가 반드시 이 수치만큼 부정확하다는 뜻은 아니다. 출처: 동일 보고서 Table 1. 현행 2021판 ISO 11443 전문에 적용되는 정확한 최신 재현성 진술 및 최근 동일 소재 재현 연구: not found. 1995판 허용치와 현행 판을 동일시하지 않는다.

### 3.2 새로 확인한 계수 예시 (전용 금지)

| 계수 및 단위 | 보고값 | 재료·측정 조건/성격 | 출처 |
|---|---:|---|---|
| K [Pa·s^n], n [-] | 18620, 0.33 | Davis 1998 Table 3, LDPE, 200°C power law, 독립 원시 유변계 이력 not found | https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; https://doi.org/10.1002/pen.10288 |
| α_η [K⁻¹] | 0.0151, 0.0153, 0.0168, 0.0114, 0.0344 | Wen 2021 Table 1, 각각 HIPS 220°C, GPPS 210°C, ABS 210°C, PP 210°C, 충전 PA66 290°C; 보정 점도에서 겉보기 전단율 500 s⁻¹에 대해 산출 | https://doi.org/10.3390/polym13234094 |
| k_th [W/(m·K)] | 0.235–0.282 | Wen 2021 Table 1의 5개 소재 최소–최대. 정상 열전도도 측정. 소재별 기준온도는 위와 같음 | https://doi.org/10.3390/polym13234094 |
| η_app [Pa·s] | 358.19–1319.98 (180°C), 339.59–1254.34 (200°C) | Fabijański 2023 Tables 6–7의 계산값, PLA, 20–80 rpm; 독립 rheometer 측정값 아님 | https://doi.org/10.3390/polym15193878 |
| 미끄럼 계수와 압력 민감도 | not found | 동일 재료·동일 벽 재질·공정 온도·전단율·압력 범위에서의 독립 계수 및 오차 공분산 | https://doi.org/10.1122/8.0001134 ; https://doi.org/10.1155/2023/2020247 |

Wen의 열물성 측정에는 pvT, DSC, 열전도 장비가 사용되었고 위 α_η는 보정한 점도곡선에서 수치적으로 얻은 민감도이다. 이를 스크루의 모든 구간에 일정한 계수로 적용했다는 실험 검증은 not found. 표의 최솟값·최댓값은 해당 표본 범위이지 사전분포나 모든 재료의 경계가 아니다.

### 3.3 rpm 임계는 재료와 장비에 따라 달라진다

Johann 등(2022), Polymers 14(5), 898 (§4.1)의 공급부 실험에서 최대 시험 회전수는 1350 rpm이다. 비선형 토출량이 나타나는 임계는 작은 구형 입자에서 매끈한 배럴 약 1200 rpm, 축방향 홈 배럴 약 600 rpm이었고, 더 큰 렌즈형 및 원통형 입자에서는 약 300 rpm이었다. 약 800 rpm 이상에서 축방향 및 헬리컬 홈의 토출량 차이가 사라지는 현상도 보고했다. https://doi.org/10.3390/polym14050898 . 이는 **공급부 실험**이며 전체 압출기의 안전 회전수나 완전 용융 계량부 적용 rpm이 아니다.

[제안] 회전수 N만으로 모델의 적용범위를 표시하지 말고 상태 벡터 (N, p_i, p_h, T_m, G_f, fill, melt_fraction, h/w, h/D, slip, material_id, geometry_id)를 기록한다. 실제 수치 경계가 불명확하면 unknown으로 표시한다. 특히 고속에서 용량 상한을 추정하더라도 공급기/호퍼와 계량부 병목을 분리하며, 사용자가 별도로 검증하지 않은 보편 임계 rpm: not found.

### 3.4 반례 C: 과도 상태가 '정상'으로 표기됨

Nelson, Chan, Yang, Lee (1986), Polymer Engineering & Science 26(2), 144–151은 단축 압출기에서 스크루 속도·인취 속도·배압·재료 변경에 대한 압력과 온도 및 제품 두께 과도응답을 실험했다. https://doi.org/10.1002/pen.760260206 ; https://ohiostate.elsevierpure.com/en/publications/dynamic-behavior-of-a-single-screw-plasticating-extruder-part-i-e/ (공개 초록; 전문 not found).

Dvorak 등(2019)은 고속 BAAM의 짧은 압출 구간에서는 정상 압력 자체가 형성되지 않는다고 보고했다. 자세한 데이터 위치는 아래 §4.2. 따라서 매 틱 즉시 Q_ss와 p_ss로 바꾸는 방식은 그 틱 안의 과도응답을 해결하지 못한다.

[제안] 정상상태 게이트는 미리 정한 시간창 W_t [s]에서 관측 기울기와 변동량을 검사한다.

$$|\widehat{dG/dt}| W_t\leq T_{G,\mathrm{drift}},\quad
|\widehat{dp/dt}| W_t\leq T_{p,\mathrm{drift}},\quad
|\widehat{dT/dt}| W_t\leq T_{T,\mathrm{drift}}.$$

T_G,drift [kg/s], T_p,drift [Pa], T_T,drift [K]는 공정 요구 및 계측으로 사전에 정하는 드리프트 허용량. 또한 입력 설정이 고정되고 변동폭 기준을 충족해야 한다. 실제 시간창 및 드리프트 허용량은 장비별로 정한다. 보편 시간상수: not found. 출력 평균만 안정되어 보이는 경우 실제 공급량/온도 이력과 피크를 추가 확인한다. 근거: https://doi.org/10.1002/pen.760260206 ; Dvorak 2019 원문 https://utw10945.utweb.utexas.edu/sites/default/files/2019/107%20Measurement%20and%20Analysis%20of%20Pressure%20Profile%20withi.pdf .

## 4. (d) 새로운 공개 압력–처리량 데이터와 증거의 한계

### 4.1 반대 기울기를 직접 시험할 자료: Davis 1998, Johann 2022

| 연구 및 위치 | 조건 | 실제 관측의 성격 | 미확인 항목 |
|---|---|---|---|
| Davis 등 1998, Figs.3,5,6, Table 1–3 | 두 45 mm 장비, L/D=25, LDPE, 4개 다이 개구와 4개 속도; 저자 PDF 본문 확인 | 고정 속도별 압력–토출량 곡선. 매끈/홈 공급부 비교 | 실제 점 좌표, 속도·개구 정확한 목록, 반복 데이터, 센서 모델 및 불확도: not found |
| Johann 등 2022, Fig.12b | 헬리컬 홈 전체 압출기, 렌즈형 PP, 다이 배압 50/100/200 bar 및 여러 rpm | 배압 변화에 따른 토출량 영향 없음이라는 관측 | 모든 점의 원시 표, 완전한 센서 교정·질량 불확도: not found |
| Johann 등 2022, Figs.6–8 및 12a | 공급부 단독 시험과 전체 장비 비교, 다른 펠릿 형상 | 공급 제한 임계·고속 둔화 및 장비별 차이 | 전체 장비의 모든 조건별 실제 용융온도/계량부 압력·독립 물성: not found |

원문: https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; https://doi.org/10.1002/pen.10288 ; https://doi.org/10.3390/polym14050898 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8912641/ .

중요한 제한: 통계적 검정력 또는 등가성 허용폭을 사전에 고정한 무효과 검정 여부는 not found. 저자 관측에서 차이가 뚜렷하지 않았다는 사실을 정확히 영인 물리계수 B=0으로 바꾸지 않는다.

### 4.2 유량은 맞고 압력은 틀리는 공개 데이터: BAAM

Jake Dvorak, Christine Ajinjeru, Tyler Smith, Seokpum Kim, Christopher Hershey, John Lindahl, Vlastimil Kunc, Chad Duty (2019), Measurement and Analysis of Pressure Profile within Big Area Additive Manufacturing Single Screw Extruder, Proceedings of the 30th Annual International Solid Freeform Fabrication Symposium, pp.1242–1250. https://utw10945.utweb.utexas.edu/sites/default/files/2019/107%20Measurement%20and%20Analysis%20of%20Pressure%20Profile%20withi.pdf .

- 장비: 단축 BAAM, 탄소섬유 20% ABS, 노즐 팁 0.3 inch(7.62 mm), 배압 스크루 중간 위치. 회전수 50,100,150,200,250,300,350 rpm. 각 조건 길이 30 inch의 비드 2개, 비드 사이 60 s 정지. Table 1에 인취/프린트 속도.
- Fig.3–4 (pp.1245–1246): 압력 시계열; 350 rpm에서 약 3초의 압출 구간으로는 정상 압력에 도달하지 못함. Fig.5–6 (p.1247): 압력 및 차압–rpm. Fig.7 (p.1248): 비드 질량/압출시간에서 얻은 평균 질량유량–rpm. Fig.8 (p.1249): 뉴턴 모델과 실측 비교.
- 원문의 회귀 G[kg/h]=0.0925N_rpm+2.7043의 데이터 편차 최대 15%. Fig.8의 해석 모델은 고속 유량에서 약 14% 차이가 있었고 압력 예측은 저속을 제외하면 크게 빗나갔다. 0 rpm에서도 토출한다는 외삽 근거는 아니다. 유량 회귀와 이론 모델의 차이도 구별한다.
- 스크루 압력 기록 2 Hz, 노즐 50 Hz. 저자는 2 Hz에서 실제 피크 포착이 어려웠다고 명시했다. 따라서 평균 압력과 피크에 동일한 판정값을 부여하면 안 된다.

계측기의 명목 성능은 별도로 확인할 수 있다. 연구가 사용한 Dynisco TPT4634-5M-3/18-SIL2 및 TPT4624-5M-6/18-SIL2 계열의 제조사 데이터시트는 5M을 5000 psi 범위로 정의하고 combined error ±0.5% FSO, repeatability ±0.2% FSO를 명시한다. https://www.dynisco.com/userfiles/files/Datasheets/pt46x4_datasheet.pdf ; https://www.dynisco.com/sensors-and-measurement/sensors/Melt-Pressure-Transmitters/PT46X4-Series .

명목 ±0.5% FS를 적용하는 산술 예: 0.005×5000=25 psi ≈0.172 MPa(개별 센서). 두 센서 차압은 오차의 부호와 상관이 미확인이라면 ±50 psi≈±0.345 MPa의 단순 최악 합산 예가 된다. 1 psi≈6894.76 Pa는 단위 환산이다. 이 계산은 해당 모델 계열 제조사 사양에 따른 경계이지 2019 실험의 교정된 95% 불확도가 아니다. 장치별 열 영점 이동, 저울 정확도, 원시 시계열 및 교정 성적서: not found. 센서 응답과 DAQ 주기의 한계를 정적 정확도만으로 보완할 수 없다.

이 연구는 반증 데이터로는 좋지만 고정 속도마다 여러 배압을 독립 조절한 정상 특성곡선은 아니다. 또한 압력은 피크 이후 평균, 유량은 전체 비드 평균이어서 시간창이 일치하지 않는다. 해당 데이터를 짝지어 정밀 정상 교점 보정에 넣는 것은 보류한다. 그림 좌표의 독립 수치화: not found.

### 4.3 실측 표가 직접 공개된 추가 자료: PLA, 온도별 네 속도

Mariusz Fabijański (2023), Study of the Single-Screw Extrusion Process Using Polylactide, Polymers 15(19), 3878. https://doi.org/10.3390/polym15193878 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10575316/ . 공개 Tables 2–5에서 센서 21 압력 및 질량 처리량의 일부를 추출하였다. 수지 Ingeo 4043D, T-45 장비, D=45 mm, L/D=27, 폭 20 mm 및 두께 2 mm의 평판 프로파일 다이. PLA는 90°C에서 48 h 건조한 후, 두 온도 설정 180/200°C 및 각 네 속도로 시험했다. 각 조건 15 s마다 세 샘플 수집. 시간 순서와 정상 안정화 지속시간은 not found.

| 설정온도 [°C] | N [rpm] | 센서 21 (다이) 압력 [MPa] | 토출량 [kg/h] | 모터 유효전력 [kW] |
|---:|---:|---:|---:|---:|
| 180 | 20 | 10.5 | 9.36 | 4.0 |
| 180 | 40 | 15.0 | 17.09 | 5.5 |
| 180 | 60 | 22.0 | 25.83 | 7.3 |
| 180 | 80 | 21.0 | 34.48 | 9.0 |
| 200 | 20 | 6.0 | 9.85 | 3.8 |
| 200 | 40 | 12.0 | 18.54 | 5.0 |
| 200 | 60 | 17.0 | 27.58 | 6.8 |
| 200 | 80 | 19.0 | 36.37 | 8.8 |

표 출처: https://doi.org/10.3390/polym15193878 (Tables 2,3,4,5). Tables 2/4의 개별 센서 압력과 Tables 3/5의 평균 압력을 혼용하지 않았다. 특히 180°C에서 60→80 rpm으로 갈 때 토출량은 증가하지만 다이 센서 압력은 22→21 MPa로 감소한다. 실제 T, 미용융·막힘, 센서 오차 등 원인은 이 두 점만으로 정할 수 없다. 저자는 낮은 온도에서 유동 저해가 나타났다고 논의한다. 일정 온도·완전 발달·단조 구성식의 동일 다이라면 압력–유량 관계가 단조 증가해야 하므로 해당 표는 그 가정을 점검하는 스트레스 자료로 유용하다. 그러나 1 MPa 차이의 통계적 유의성 판단: not found(교정, 반복 압력 분산 미확인).

추가 데이터 품질 문제:
1. Tables 6–7의 점도 및 체적유량은 공정 측정량에서 계산된 파생량이다. 이를 독립 물성으로 넣고 동일 압력으로 검증하면 순환 검증이다.
2. Table 3의 평균 압력 10.25 MPa는 네 위치 압력의 평균으로 계산되는 값(예: 20 rpm, (5.5+12+13+10.5)/4=10.25)이며 실제 다이 입구압 10.5 MPa와 다른 물리량이다.
3. 원문 논의에는 고온에서 점도가 더 낮다는 설명과 온도 증가에 점도가 높아진다는 문장이 혼재한다. 원자료와 구성식을 우선하고 본문의 일반화는 그대로 코드화하지 않는다.
4. Table 1 밀도 1.24 g/cm³를 사용한 체적유량 계산이 표 수치와 일치하더라도 용융 상태 pvT를 측정했다는 근거는 되지 않는다. 독립 pvT 원시 자료: not found.
5. 센서 모델·FS·정확도, 저울 불확도, 반복별 시계열, 실제 용융온도, 모든 다이 랜드/수축부 치수와 센서 정확한 거리의 완전한 독립 측정: not found. 따라서 이 표는 경험적 교차검증 및 부호/단위 검산 후보이지 모든 물리 입력이 충족된 end-to-end 검증 자료가 아니다.

위 1–5의 원자료 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10575316/ ; https://doi.org/10.3390/polym15193878 . 일부 항목은 표를 직접 산술 대조한 자체 분석이며 논문의 오류라고 단정하는 것은 아니다.

### 4.4 에너지 장부도 독립 출력으로 취급

[확립: 정의] 정상 상태 질량 기준 에너지 소비 SEC [kWh/kg]는

$$SEC=\frac{\overline{P_{\mathrm{el}}}[\mathrm{kW}]}{G[\mathrm{kg/h}]}$$

이다. 전력 경계를 모터만 또는 전체 장비로 명확히 구분한다. 위 PLA 표 180°C, 20 rpm의 모터 기준 4/9.36≈0.427 kWh/kg, 80 rpm에서는 9/34.48≈0.261 kWh/kg이다(표 기반 자체 계산). 같은 원리로 낮은 SEC가 모든 제약에서 최적이라는 결론은 낼 수 없다. 토출량에 영향이 없는 설계 변수라도 압력·열·가동창을 바꿀 수 있다. Estrada, Ortiz, Hernández, López, Chejne, Noriega (2020), Energy 194, 116879의 비교 연구는 홈 공급부 스크루의 설계 차이가 운전창에 영향을 주었지만 처리량 함수로서의 SEC에는 큰 영향을 주지 않았다고 보고한다. https://doi.org/10.1016/j.energy.2019.116879 (공개 초록; 상세 수치·불확도 전문 not found). PLA 전력 원자료: https://doi.org/10.3390/polym15193878 .

[제안] 압력 일률 P_hyd=Δp Q [W]와 P_shaft=2πNM_s [W, N rev/s, M_s N·m]를 모터·히터·보조장치 실측 전력 P_el [W]에 대체하지 않는다. 한 시간 스텝 Δt [s] 에너지 E_el=P_elΔt/3.6×10^6 [kWh] (즉 P_elΔt를 3,600,000으로 나눔), 질량 Δm=GΔt [kg, G kg/s]. 과도구간에서는 시간 적분. 제품 질량 증가와 품질의 변화는 별개의 물리량이다. 실제 생산품 규격 및 장비 전력 분해 자료: not found.

### 4.5 데이터의 반증력 및 공백

| 자료 | 여러 rpm | 속도별 배압 변화 | 실제 측정값 위치 | 계측 불확도 |
|---|---|---|---|---|
| Davis 1998 | 예 | 예 | Figs.3,5,6 | 실제 점·불확도 not found |
| Johann 2022 | 예 | 예, PP Fig.12b | Fig.12b | 원시 반복·교정 not found |
| Fabijański 2023 | 예 | 아니오, 온도별 동일 장비 | Tables 2–5 | 교정·반복 분산 not found |
| Dvorak 2019 | 예 | 아니오, 해당 시험 배압 스크루 고정 | Figs.3–8 | 명목 센서 사양 확인, 실제 불확도 not found |
| Rathner 2021 | 두 속도 | 예, 압력 프로파일 비교 | Table 3, Figs.5–9 | 유량–배압의 완전한 짝지은 원시표/교정 not found |
| Rides & Allen 1996 | 해당 없음 | 모세관 시험 | Tables 1–2, Figs.1–16 | 직접 기관 간 정밀도 시험, 압출기 교점 검증은 아님 |

출처: 위 각 절의 DOI/원문 URL. 같은 연구에 다중 회전속도별 다중 배압 곡선, 원시 반복 시계열, 모든 센서의 교정 불확도, 실제 용융온도 및 계량부 입구압, 독립 물성 및 전체 다이 치수가 동시에 있는 새 공개 자료: not found. 서로 다른 자료를 합쳐 마치 하나의 완전한 계측 계약처럼 쓰지 않는다.

## 5. (e) 반증 중심 held-out 시험 — '맞을 수 있는 곳'보다 '틀릴 수 있는 곳'을 먼저 고른다

중요: 조사 중 공개 출력값을 열람했으므로 이 보고서 자체는 blind validation이 아니다. 아래는 별도 실행 담당자가 보류 데이터를 차단한 상태에서 시행할 사전등록 제안이다. 숫자 허용오차와 독립 합격 여부는 not found. 입력 이력이 없는 공개 데이터를 완전한 물리 모델 검증에 사용하지 않는다.

### 5.1 C1: 압력 비의존성 검증 — 가장 강한 반대 예측

원자료: Johann 2022 Fig.12b, https://doi.org/10.3390/polym14050898 .

훈련용은 해당 PP·헬리컬 홈 장비의 50,100 bar 자료; 200 bar의 모든 회전수·반복값을 그룹 단위로 보류한다. 원시 좌표 확보 및 속도 범위 확인 후 분할을 고정한다. 회전수의 일부나 동일 운전점 반복을 보류측과 훈련측에 섞지 않는다.

입력 이력(재현시험 제안): 각 사전 고정 N에서 배압 50→100→200 bar, 이후 200→100→50 bar 역순을 독립 반복한다. 각 점은 동일 재료 로트, 공급 설정, 배럴온도 및 동일한 사전 안정화 판정 조건을 사용한다. 원 논문의 실제 압력 전환 순서 및 각 점 안정화 시간은 not found이며, 위 순서를 원 연구에서 사용했다고 주장하지 않는다.

예측 관측량 G(N,p) [kg/h]; 보류한 200 bar의 G와 유량차 ΔG(N)=G(N,200 bar)−G(N,100 bar) [kg/h], 압력 감도 S_p=ΔG/10 [kg/(h·MPa)](100 bar 차이는 10 MPa). 이 기울기는 같은 rpm에서만 구한다. 용융 펌핑 지배 모형과 공급 지배 모형을 둘 다 예측하고, 파라미터는 보류값 열람 전 고정한다.

압력 비의존 모델의 검정은 p-value가 유의하지 않다는 이유만으로 통과시키지 않는다. 사전에 실제 의미 있는 유량차 허용폭 T_ΔG [kg/h]를 정하고 반복별 ΔG의 신뢰구간/불확도 구간 전체가 [−T_ΔG,+T_ΔG] 안에 드는지를 평가한다(등가성 판정 제안). 그림 평균만 확보되면 기울기 비교는 가능하나 반복 간 산포를 평가하는 독립 판정은 보류한다. 검증된 최대 배압 이상으로 외삽하지 않는다.

### 5.2 C2: 부분 충전 모형과 완전 충전 모형의 경쟁

Rathner 등 2021, https://doi.org/10.3390/polym13060944 (Table 2–3, Figs.5–9). 50/200 rpm과 공급률 25/50/75/100%의 교차 시험. 한 예로 200 rpm, 25% 공급 조건 전체를 보류하고, 나머지 조건에서 공급–충전 관계 및 열 모델을 고정한다. 외삽의 어려움을 숨기지 않기 위해 보류 조건이 경계라는 사실을 기록한다.

신규 재현 입력 이력: 동일 레시피의 200 rpm 완전 공급 상태를 안정시킨 뒤 100→75→50→25% 공급, 배압 300 bar 유지, 각 단계에서 정상조건 확인. Table 2의 설정 F0=40°C, Z1=220°C, Z2=215°C, Z3=210°C, Z4–6=200°C, tool=200°C. 원래 실험의 상세 단계 간 이력 및 길이: not found. 공급률의 분모는 각 회전속도에서의 완전 공급 기준으로 실제 G_f[kg/s]를 별도 계량한다. 정규화된 %만으로 절대 유량 입력을 만들지 않는다.

관측량: G [kg/h], T_m [K 또는 °C 차이], 각 센서 압력 [MPa], 무압 구간 길이 [m 또는 L/D]. 유량과 온도·압력의 허용오차를 각각 설정. 완전 충전 모형이 부분 충전 조건에 unsupported를 반환하면 이는 안전한 적용범위 판정이지 물리 예측 합격이 아니다. 모델이 잘못 적용되어 양의 압력 분포를 무조건 예측한다면 해당 상태에서 반증된다.

### 5.3 C3: 공개 PLA 숫자 표를 이용한 외삽 방어 시험

Fabijański 2023, https://doi.org/10.3390/polym15193878 . 공개 표의 훈련은 20/40/60 rpm의 각 온도; 보류는 80 rpm의 두 온도 조건 전체. 원문 전체를 읽은 연구자 대신 보류값을 차단한 실행자에게 실시하도록 한다. 단순 기준모형은 온도 설정별 G(N)=aN+b, p_21(N)=cN+d이다. a [kg/(h·rpm)], b [kg/h], c [MPa/rpm], d [MPa]. 실제 0 rpm에 대한 물리 외삽은 금지. 보다 복잡한 모델은 훈련점 외에 독립 물성이 확보되는 경우에만 사용한다.

입력 이력: 건조 90°C/48 h, 설정 180°C 및 200°C, 해당 수지/기하, 각 N을 고정한 후 15초 샘플 3회(원문 방법). 각 조건 도달·안정화 절차가 공개되지 않아 복원되지 않는 부분은 not found. 보류 y는 G [kg/h] 및 센서 21 p [MPa]; 모터 전력 P [kW]는 별도 모델을 실제로 구축했다면 세 번째 보류 출력. 실제 T_m과 p_i를 미리 알고 있다고 가정하지 않는다.

기존 자료만으로는 L1 자유 운전점 모델에 필수인 독립 점도와 온도, 압력 경계를 충분히 확보하지 못했으므로 경험적 외삽 실패 확인만 가능하다. 실제 물리 검증은 새로운 계측으로 이어져야 한다. 결과 및 합격값: not found.

### 5.4 C4: 신규 완전 자유 교점 반증 실험(권고 우선순위 1)

한 장비에서 다이 제한을 독립적으로 바꿀 수 있고 완전 충전과 부분 충전, 실제 용융온도를 측정할 수 있는 시험을 제안한다. 소재/다이 실제 선정은 사용자 미지정이므로 not found.

| 단계 | 입력 및 차단 | 예측 출력 |
|---|---|---|
| 독립 물성 | 별도 rheometer, T·전단율·p의 교차, 입구·벽 미끄럼 보정, pvT 및 치수 계측; 토출량 사용 금지 | 물성 곡선 및 불확도 |
| 기준 교정 | 알려진 매끈한 배럴/완전 충전, 서로 다른 다이 저항·속도, 실제 T 및 p_i | 교정 허용 계수만 |
| held-out | 최소 한 속도 전체와 한 다이 설계 전체를 별도 시험 그룹으로 보류(제안), 상승/하강 순서 반복, 설정 변경 시각 기록 | G와 p_h 동시, 가능하면 온도 및 동력 |
| 반증 스트레스 | 공급 제한, 미용융 및 고속, 배압 한계 가까운 조건. 실제 장비의 승인된 운전범위 이내에서만 수행 | 게이트의 경고 및 범위 밖 판정, 가능한 영역에서 G와 p_h |

실험 설계 참고: https://doi.org/10.1002/pen.10288 ; https://doi.org/10.3390/polym14050898 ; https://doi.org/10.3390/polym13060944 ; https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf . 제시한 분할은 본 연구의 설계 선택이며 출판 표준의 강제 조항이 아니다.

시간 스텝 Δt마다 전체 정상 교점으로 즉시 점프하는 구현과, 과도 구간을 식별하는 모델을 분리한다. 외삽점에서 결과를 반환하지 않은 횟수도 남겨 정확도를 높이기 위해 어려운 사례를 숨기는 행위를 막는다.

### 5.5 오차, 허용오차 및 보류 전 판정 계약

M개의 보류 운전점에서 e_{G,j}=G_pred−G_obs [kg/h], e_{p,j}=p_pred−p_obs [MPa]로 정의한다. 압력과 유량을 평균 내어 단일 무단위 점수로 만들지 않는다.

$$\mathrm{RMSE}_y=\sqrt{\frac{1}{M}\sum_{j=1}^M e_{y,j}^2},\quad \mathrm{Bias}_y=\frac{1}{M}\sum_{j=1}^M e_{y,j},\quad \mathrm{MaxAE}_y=\max_j|e_{y,j}|.$$

운전점별 평균과 원시 시계열 수를 혼용하지 않는다. 낮은 유량 및 압력차 0 근처의 상대오차는 불안정하므로 절대오차 및 사전 정의한 하한 이상에서의 상대오차를 함께 보고한다. 지표는 본 보고서의 정의. 수치 근사 오차 분석 사례: https://doi.org/10.3390/polym11020334 .

$$\mathrm{Coverage}=\frac{\#\{\text{지원 범위 내 예측을 반환한 보류점}\}}{\#\{\text{사전 계획 보류점 전체}\}}.$$

별도로 정상 게이트 오탐률 = 실제로 과도/미충전인 평가 구간 중 정상 모델을 허용한 구간 수 / 실제 과도/미충전 구간 수. 분모가 0이면 N/A. 시계열 상관이 있는 샘플들을 독립 시험점으로 취급하지 않는다. 이들 지표는 본 프로젝트 제안이다.

허용오차는 이미 보인 실측 오차와 독립적으로 정한다.

- 계획 주기 t_plan [s]에 허용 생산 질량 차이 δm [kg]라면 T_G=3600δm/t_plan [kg/h]로 사전에 도출한다. 압력 허용량 T_p [MPa]는 장비의 실제 운전 한계 및 품질/제어에 필요한 여유에서 도출한다. 온도 허용량 T_T [K]는 독립 소재 및 제품 요구에서 도출한다. 수치값은 사용자 승인 전 not found.
- 입력·측정·수치해의 불확도를 결합한다. e=y_pred−y_obs의 표준불확도는
$$u_e^2=u_{\mathrm{pred}}^2+u_{\mathrm{obs}}^2-2\operatorname{cov}(y_{\mathrm{pred}},y_{\mathrm{obs}}).$$
u_pred에는 독립 물성·기하·입력 불확도, u_obs에는 교정·샘플링·반복 측정 불확도를 포함한다. 동일 자료를 재사용하면 상관이 생길 수 있다. 확대불확도 U_e=k_c u_e [y와 동일 단위]에서 k_c 및 분포 가정은 사전 명시. 근거: NIST TN 1297 (1994), https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; NPL 재현성 사례 https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf .
- 보수적인 프로젝트 합격 제안: |e|+U_e≤T_y면 해당 변수/점 합격; |e|−U_e>T_y면 실패; 나머지 또는 U_e 미확보는 미결. 이는 공인 규격이 유일하게 요구하는 수식이 아니다. 유량·압력 둘 다 합격해야 공동 운전점 검증 합격이며 오차와 함께 coverage도 판정한다. 참고 원칙: ASME V&V20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .
- 동결 대상: 모델 및 데이터 버전/hash, 공급 모드, 보류 속도/압력/다이 그룹, 과도구간 제외 규칙, 물성 피팅 및 센서 보정, 허용오차와 적용범위, 시험자/검증자 역할. 보류를 열어본 뒤 모델 수정 시 그 데이터는 더 이상 독립 시험이 아니므로 새 보류 실험을 지정한다.
- 모든 예측을 반환하지 않는 모델의 coverage=0을 합격으로 판정하지 않는다. 반대로 범위 밖 무리한 수치 반환도 실패로 기록한다. 적용범위 판정과 수치 정확도를 분리한다.

## 6. 공통 물리 엔진에서 실제로 달라져야 하는 것

[제안] extrusion.single_screw.steady를 다음 모드의 명시적 합성으로 구현한다.

| 모드 | 상태 | 입력/출력 계약 | 모델이 실패하는 경우 |
|---|---|---|---|
| L0 analytical_reference | Newtonian 검산 | N, p_i, T 일정, 형상 → Q,p_h | 실제 점도를 맞춘 것으로 오인 |
| L1 coupled_melt_channel | 완전 용융 계량부 | 독립 η(γ̇,T,p) 및 p_i, 실제 다이 → Q,p_h | 미충전, 누설·열·횡유동·벽면 효과 미지원 |
| L2 feed_limited | 공급 지배 | 실측 G_f, 충전 길이, 용융 및 압력 제약 → Q,p_h | 공급기 강제유량을 모르거나 압력 한계 초과 |
| L3 machine_characteristic | 검증된 경험적 보간 | 장비/수지/기하별 N,p,T 등 측정영역 내 보간 | 기하/수지/공급 모드 바뀜, 영역 밖 외삽 |
| transient_or_unsupported | 기동·정지·경계 변경 | 시간 이력 및 별도 과도 모델 또는 미지원 | 정상 모델을 강제로 적용 |

근거: https://doi.org/10.1016/j.jmatprotec.2008.02.070 ; https://doi.org/10.3390/polym13060944 ; https://doi.org/10.3390/polym14050898 ; https://doi.org/10.1002/pen.10288 ; https://doi.org/10.1002/pen.760260206 .

모델의 상태를 저장하고 복원하는 엔진에는 적어도 공급 모드, 재료 축적 질량, 형상·물성 버전, 실제 용융온도/센서 상태, 안정화 시간창과 과도 이력을 함께 저장할 것을 제안한다. CAD를 통해 결정 가능한 채널 치수와 실험으로만 결정할 수 있는 충전율/용융·미끄럼·점도는 구별한다. 정상 근 찾기가 성공해도 해당 상태가 실험 검증되었다는 표시를 하지 않는다. 물리적 반증에 필요한 운영 조건을 확보하지 않은 경우에는 missing_evidence, 관측과 예측이 불확도 내에서 구분되지 않는 경우에는 inconclusive, 허용오차를 넘는 경우에는 failed_validation, 범위 밖은 out_of_domain 등으로 구분한다.

### 6.1 구현 전 최소 실패 시험

(1) 뉴턴 원형 다이 반경·지름 동치 및 n=1 수렴; (2) 동일 점도 스크루/다이에서 p_i=p_o이면 Q의 점도 독립성과 p의 점도 의존성; (3) 고정 p_i에서 backflow 방향과 변동 p_i에서 총 감도의 차이; (4) 공급량 고정 상태에서 질량 보존 및 축적; (5) 미충전·미용융에서 unsupported; (6) 0에 가까운 압력차에서 상대오차 계산 금지; (7) 고속 과도 시 평균과 피크를 혼동하지 않음; (8) 물성 외삽/미끄럼 계수 미확인시 경고; (9) 보류값 불변성과 출력별 합격 상태. 모두 본 프로젝트의 반증 가능성을 위한 시험이며 실제 구현 수행 여부: not found.

### 6.2 남은 쟁점과 조사 제한

- 물리 모델의 보편 재현 실패 논문: not found. 확인한 것은 기관 간 물성 재현성, 다양한 공급 영역의 상반 관측 및 개별 모델 불일치이다.
- 다중 rpm·배압·원시 반복·교정·독립 물성·전체 열/압력 경계가 모두 있는 하나의 추가 자료: not found.
- 현재 TAKT 장비의 공급 방식, 스크루·다이 상세 치수, 실제 용융온도 및 압력 의존 물성, 사전 허용오차: not found.
- Davis와 Dvorak 도표 및 NPL PDF 일부 화면 확인 요청이 실패했다. 그래프 좌표는 숫자로 새로 만들지 않았고, 공개 원문 텍스트와 명시적 실험 결과 및 표를 사용했다. 일부 논문은 공개 초록만 확인했으며 해당 전문 미열람 사항을 표시했다.
- 별도 신규 실험이나 데이터 다운로드 후 모델 실행은 수행하지 않았다. 실험 불확도와 수치 해석 오차를 함께 계산한 실제 held-out 합격: not found.
- 일반 조사와 중복되는 방정식·규격은 반증 유도를 위해 최소한만 인용했다. 새 보고서의 우선 문헌은 Davis 1998, NPL 1996, Johann 2022, Rathner 2021, Dvorak 2019, Fabijański 2023, Wen 2021, Abeykoon 2014, Roland 2019이다.

## 7. 이 시각이 우리 프로젝트에서 바꾸는 것 → 출처 대응표

| ID | 변경 권고 | 근거 URL |
|---|---|---|
| C01 | 단일 스크루–다이 교점 대신 공급 지배/펌핑 지배 모델을 분리하고 배압 무효과도 검증 | https://doi.org/10.1002/pen.10288 ; https://doi.org/10.3390/polym14050898 |
| C02 | 부분 충전율·실제 공급량·재료 축적을 상태로 추가 | https://doi.org/10.3390/polym13060944 ; https://doi.org/10.1002/pen.23797 |
| C03 | 처리량과 압력 합격을 분리. 동일 점도 약분 및 식별 불능을 단위시험 | https://utw10945.utweb.utexas.edu/sites/default/files/2019/107%20Measurement%20and%20Analysis%20of%20Pressure%20Profile%20withi.pdf ; https://doi.org/10.1016/j.jmatprotec.2008.02.070 |
| C04 | 독립 유변계 데이터에도 반복성·기관 재현성 및 계측 범위 정보 저장 | https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf |
| C05 | 점성발열 및 온도 분포 측정과 미끄럼/입구손실의 독립 보정 | https://doi.org/10.3390/polym13234094 ; https://doi.org/10.1016/j.apm.2013.08.004 ; https://doi.org/10.1122/8.0001134 |
| C06 | 공개 숫자 표로 센서 위치·압력 정의·유량 부호·외삽 검산; 파생 점도는 독립 입력 금지 | https://doi.org/10.3390/polym15193878 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10575316/ |
| C07 | 급변 조건에서 정상식 사용 차단, 동적 피크와 평균 분리, 시간창·샘플링 기록 | https://doi.org/10.1002/pen.760260206 ; https://utw10945.utweb.utexas.edu/sites/default/files/2019/107%20Measurement%20and%20Analysis%20of%20Pressure%20Profile%20withi.pdf |
| C08 | 압력센서 사양 FS와 실제 교정·열·동적 불확도 구분 | https://www.dynisco.com/userfiles/files/Datasheets/pt46x4_datasheet.pdf ; https://eprintspublications.npl.co.uk/384/1/CMMT25.pdf |
| C09 | 수치 회귀 검증과 실장비 검증 상태 분리; 연구 범위 밖 외삽 금지 | https://doi.org/10.3390/polym11020334 |
| C10 | 높은 유량만으로 에너지·품질·운전창의 개선을 주장하지 않음 | https://doi.org/10.1016/j.energy.2019.116879 ; https://doi.org/10.3390/polym13060944 |
| C11 | 다이/속도/공급 모드 단위 보류, 허용오차 사전 동결, 미결과 coverage 별도 표시 | https://doi.org/10.3390/polym14050898 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
