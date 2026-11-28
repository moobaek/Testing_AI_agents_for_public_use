---
id: M121-webgpt
question_id: M121
domain: manufacturing-processes
source: webgpt
title: 로봇 아크 용접의 입열과 비드 단면
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_WELDING 행의 공정 모델·실측 연결 한계
---
# M121 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M121 연구 보고서 — 단위 용접 길이당 전기에너지·용가재 공급량으로 비드 형상을 계산하는 축약 모델

- 조사일: 2026-11-28
- 대상: 공장 시뮬레이터의 금속 가공·아크 용접·와이어 아크 적층(WAAM) 공정 어댑터.
- 방법: 일반 웹 검색으로 표준기관, 학술지 원문, 공개 저장소, 계측기 제조사 자료를 찾아 열람했다. Deep Research는 사용하지 않았다.
- 근거 구분: **확립** = 보존법칙·정의·명시된 실험 결과(실험 결과의 일반화까지 확립된 것은 아님). **관행** = 표준화 계산 계수·산업 가이드·경험적 근사. **조건부/논쟁적** = 실험 간 경계와 정의가 다르거나 일반화할 수 없는 주장. **제안** = 본 조사에서 설계한 식·소프트웨어 계약·검증 기준이며 발표된 실험 결과가 아니다. **not found** = 이번 조사에서 요청한 수준의 근거를 찾거나 열람하지 못함.
- 가정: 초기 구현은 단일 패스, 평판 위 직선 비드(bead-on-plate), 고체 원형 저탄소강 와이어, 일정한 보호가스·극성·자세·모재와 일정한 이동 속도의 준정상 구간을 대상으로 한다. 실제 제품의 재료, 이음 형상 및 합격 공차는 주어지지 않았으므로 임의로 확정하지 않는다. 다른 금속·배터리 집전체의 레이저 용접·저항 점용접 등에 동일 계수를 이식하지 않는다.

## 0. 결론: 에너지 장부와 금속 장부를 분리하고, 형상은 별도 폐쇄식으로 결정한다

**채택 권고: 선형 입열 + 선형 와이어 공급량 + 독립 용착효율 + 보존형 비드 단면 모델.** 질량수지는 단면적을 직접 제한한다. 입열은 용융·모재 침투·젖음과 형상비의 조건을 제한한다. 두 장부만으로 폭, 높이, 용입 깊이를 유일하게 결정할 수 없으므로 형상 폐쇄식은 재료·장비·이음별로 별도 검증한다.

$$
q_a=\frac{\int U(t)I(t)\,dt}{L},\qquad
q_n=\frac{\int \eta_a(t)U(t)I(t)\,dt}{L}
$$

$$
A_w=\frac{\pi d_w^2}{4},\qquad
A_{\rm add}=\frac{\rho_w}{\rho_s}\frac{A_w\int \eta_d(t) f(t)\,dt}{L}
$$

$$
A_r=c_rwh,\qquad
r=h/w,\qquad
w=\sqrt{\frac{A_r}{c_r r}},\qquad h=rw
$$

첫 두 식은 전기적 에너지와 금속 수지의 정의 및 보존식이다. 세 번째는 본 보고서가 권고하는 형상 폐쇄식이다. 평판, 모재 손실 없음 등의 가정에서만 순첨가 단면적과 덧살 단면적이 일치한다. 모재 용융 단면적은 순첨가 금속이 아니다. 단일 비드 실험의 체적 수지 식과 열량계 기반 아크·용융효율 분리가 이 선택을 뒷받침한다. 원문: Yanala, Andreucci & Lambiase (2026), International Journal of Advanced Manufacturing Technology, https://link.springer.com/article/10.1007/s00170-026-18642-0 ; DuPont & Marder (1995), Welding Journal, 74(12), 406s–416s, https://canteach.candu.org/Content%20Library/20053408.pdf .

| 채택 단계 | 실제 제공하는 예측량 | 판정 |
|---|---|---|
| M0 에너지·금속 보존 | J, J/mm, kg, mm³, 순첨가 mm² | 우선 구현. 보존식 검증 가능 |
| M1 단면 형상 폐쇄 | 폭 mm, 높이 mm, 단면 프로파일 | 독립 교정 데이터 필요 |
| M2 모재 용융 | 용융 모재 면적 mm², 면적 희석률, 조건부 용입 깊이 mm | 열량계·용융 단면 근거 필요 |
| M3 품질·동특성 | 결함 위험 플래그, 과도구간, 다층 열 이력 | 별도 모델 없으면 미검증으로 표시 |

위 단계는 구현 제안이다. 특히 M0 통과를 M1~M3 통과로 간주하지 않는다. 단일 비드의 외형과 접합 건전성의 차이는 2026년 실험의 불완전 접합·과용입 사례에서 확인할 수 있다(https://link.springer.com/article/10.1007/s00170-026-18642-0).

## 1. (a) 공정 경계와 측정량

### 1.1 공정 경계

권고하는 공정 단위는 '지정된 모재 위에 하나의 비드를 형성하여 냉각된 형상과 순첨가 금속량을 반환하는 공정'이다. 공장 단계의 입력·출력을 다음 세 경계로 구분한다.

| 경계 | 입력과 출력 | 왜 구분하는가 / 근거 |
|---|---|---|
| 설비 유틸리티 경계 | 벽전원 유효전력, 송급기·냉각기·로봇 등 보조기기 전력, 가스 사용량, 대기 시간 → 설비 소비 에너지·비용 | 아크 회로와 설비 전체 전력은 다른 계측 경계. 아크 입열 정의: https://www.iso.org/standard/88807.html |
| 용접 회로 경계 | 동시 측정한 전류·전압과 전압 취득 위치 → 회로 전기에너지 | 전기 입열과 모재로 전달된 열 구분: https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-heat-input-and-arc-energy |
| 가공물 경계 | 모재 CAD, 와이어 실제 공급 질량, 아크 전달 열, 클램프·초기 온도 → 첨가 금속·재용융·냉각 후 단면 | 열량계·단면 실험: https://canteach.candu.org/Content%20Library/20053408.pdf ; https://link.springer.com/article/10.1007/s00170-026-18642-0 |

설비 소비 장부는 별도로 다음과 같이 적분하도록 제안한다.

$$
E_{\rm wall}=\int P_{\rm wall}(t)\,dt,\quad
E_{\rm wall,kWh}=E_{\rm wall}/(3.6\times10^6)
$$

여기서 \(P_{\rm wall}\)은 벽전원에서 계측한 유효전력(W), \(E_{\rm wall}\)은 J이다. 회로 전력에서 추정할 때는 해당 전원의 효율과 보조전력을 별도로 알아야 한다. 그 계수의 범용 실측 범위: **not found**. 회로에서 측정한 에너지에 이미 포함된 돌출 와이어 저항 발열·용적 열을 별도 항으로 다시 더하지 않도록 계측 경계를 기록한다. DuPont & Marder의 아크효율 경계 참조: https://canteach.candu.org/Content%20Library/20053408.pdf .

### 1.2 센서·단위·분모

| 기호/필드 | 단위 | 계측·정의 |
|---|---|---|
| \(t,\Delta t\) | s | 공통 시간축의 시각·실제 샘플 또는 집계 구간 길이 |
| \(x,L,v\) | mm, mm, mm/s | 토치 TCP의 모재 대비 접합선 방향 위치, 진행 거리, 속도 \(dx/dt\). CNC/로봇 위치 로그 또는 인코더; 명령값과 실측값을 구분 |
| \(I(t)\) | A | 동시 샘플링한 용접 회로 전류. 교정된 션트 또는 전류 변환기 |
| \(U(t)\) | V | 전압 취득 지점이 지정된 회로의 순간 전압. 접촉 팁/공작물 등 감지 지점 기록 |
| \(f(t)\) | mm/s | 실제 와이어 송급속도(WFS). 송급 롤 인코더·타코미터 또는 공급 길이/시간. 단위 m/min이면 \(1000/60\)을 곱함 |
| \(d_w,A_w\) | mm, mm² | 실제 와이어 직경과 원형 단면적. 여러 위치 측정, 또는 단위길이 질량 실측 |
| \(\rho_w,\rho_s\) | kg/mm³ | 공급 와이어와 냉각된 용착금속 밀도. 서로 다르면 부피 보정. kg/m³를 입력할 경우 \(10^{-9}\) 배 |
| CTWD, SOD | mm | 접촉 팁-작업물 거리, 문헌별 스탠드오프 거리. 동일한 정의라고 가정하지 말고 기준점 명시 |
| \(T_0\), gas, polarity, mode | °C 또는 K, L/min, 범주 | 초기/층간 온도, 실제 보호가스 조성·유량, 극성, 금속 이행 방식 |
| \(A_r,A_b,w,h,p,w_f\) | mm², mm², mm, mm, mm, mm | 원래 모재 표면 위 덧살 단면적, 표면 아래 재용융 모재 면적, 폭, 높이, 용입 깊이, 재용융 영역의 폭 |

계측 표의 정의와 설계 절차는 본 보고서의 제안이다. 전류·전압·속도·WFS 동시 계측 사례: Pépe et al. (2011), https://dspace.lib.cranfield.ac.uk/bitstream/handle/1826/5730/Controlled_Gas_Metal_Arc-2011.pdf ; Yanala et al. (2026), https://link.springer.com/article/10.1007/s00170-026-18642-0 ; de Souza et al. (2025), https://doi.org/10.1016/j.dib.2025.111883 . 제조계측기의 확인·교정은 ISO 17662:2025, https://www.iso.org/standard/83737.html .

실무 계측 제안:

1. 모든 파형, 위치, WFS는 동일 시계에 정렬한다. 아크 시작/종료 및 실제 이동·송급 상태를 별도 플래그로 보존한다. 단락 이행 중의 단락을 임의로 아크 꺼짐으로 제거하지 않는다. 재점호·공회전·시작부 와이어 절단 및 종료부 잔류 와이어는 별도로 집계한다.
2. 직선 준정상 구간의 \(L=x_2-x_1\)이다. 위빙 경로 길이와 접합선 방향 완성 길이를 함께 기록하되, 분모는 예측한 단면을 쌓는 방향의 길이를 일관되게 쓴다. 두 길이를 혼용하면 체적 장부가 달라진다.
3. 전기 파형의 유효 대역폭, ADC 분해능, 시간 동기 오차, 센서 위치 및 교정 성적서를 기록한다. 공장 이벤트 틱과 파형 취득 간격을 분리한다. 틱이 비드 완료보다 길어도 에너지·와이어 길이·이동 거리를 미리 적분한 집계 레코드를 사용할 수 있다.
4. 실제 공급 질량은 릴 전후 계량 또는 단위 길이 질량 \(\lambda_w\,[kg/mm]\)와 실제 공급 길이로 구한다. 코어드 와이어에는 단순 고체 원형 단면과 금속 밀도만 적용하지 않는다. 슬래그·비산·트리밍·산화 및 모재 손실을 분리 기록한다.

관련 원문 및 표준: https://www.iso.org/standard/88807.html ; https://www.iso.org/standard/83737.html ; Soeiro Junior, Luz & Brandi (2015), https://doi.org/10.1590/0104-9224/SI2001.02 .

### 1.3 출력 계측: 외형과 용융 단면을 구분

비드 중간과 필요한 길이 위치에서 접합선에 수직인 횡단면을 절단·연마·에칭한 뒤, 축척이 교정된 영상에서 원래 모재 표면을 기준선으로 재구성하는 방식을 권고한다. 단면 시편 준비의 표준은 ISO 17639:2022 (https://www.iso.org/standard/81124.html), 실제 적용 사례는 Yanala et al. §2.3–2.4 및 Fig. 2, 4, 5 (https://link.springer.com/article/10.1007/s00170-026-18642-0)이다.

- \(A_r\): 기준면 위 금속의 면적(mm²). 순증착 금속 면적과 일치하려면 언더컷·기공·모재의 재배치·침식 등이 무시되어야 한다.
- \(A_b\): 에칭에서 구분된 기준면 아래 용융 모재 영역의 면적(mm²). 이 영역 자체는 추가 금속량이 아니다.
- \(A_{\rm FZ}=A_r+A_b\): 위 가정에서의 전체 용융 단면적(mm²). 영역 정의를 유지해야 한다.
- \(w\): 비드의 최대 횡단 폭(mm), \(h\): 기준면에서 가장 높은 점까지 거리(mm), \(p\): 기준면 아래 최대 용입 깊이(mm), \(w_c\): 기준면에서 접합된 폭(mm). 최대 폭과 접촉 길이를 동일시하지 않는다.
- 평균 단면적 \(\bar A=\Delta V/L\)와 특정 절단 위치에서의 면적 \(A(x)\)는 서로 다른 관측량이다. 시작·종료부를 제외한 균일 조건에서만 근사적으로 비교한다.

측정 정의는 제안이며 용융 면적 측정의 원문 사례는 DuPont & Marder (1995), https://canteach.candu.org/Content%20Library/20053408.pdf ; 단면 위치·치수 정의 사례는 Yanala et al. (2026), https://link.springer.com/article/10.1007/s00170-026-18642-0 .

## 2. (b) 표준 및 지배 방정식

### 2.1 표준 및 기술문헌의 적용 범위

| 문서 | 적용과 한계 | 출처 |
|---|---|---|
| ISO 18491:2026, Welding — Measurement of welding energies | 2026년 6월 발행. 용접 에너지 측정에 대한 최신 정식 표준. 공개 서지/범위 확인, 전문 세부 조항: not found | https://www.iso.org/standard/88807.html |
| ISO/TR 18491:2015 | 철회된 전임 기술보고서. 역사적 정의와 방법의 확인에만 이용. 공개 미리보기에서 평균 에너지 및 순간 에너지 방법 참조 | https://www.iso.org/standard/62612.html ; https://standards.iteh.ai/catalog/standards/iso/4aa11716-7418-4ae4-bf55-faef9aa21bfb/iso-tr-18491-2015 |
| ISO 17662:2025 | 용접에 사용되는 생산 설비의 교정·검증·유효성 확인. 제품 최종검사 장비의 전체 불확도를 이 규격만으로 결정할 수 없음 | https://www.iso.org/standard/83737.html |
| ISO 17639:2022 | 금속 용접부 매크로/미크로 시험의 기준. 개별 단면 측정 불확도를 대신하지 않음 | https://www.iso.org/standard/81124.html |
| ISO 5817:2023 | 적용 범위 내 용융 용접 이음의 결함 품질 수준. 시뮬레이터 예측 오차 허용치와 동일하지 않음 | https://www.iso.org/standard/80209.html |
| ISO 2401:2018 | 피복 아크 용접봉의 효율·용착률 등에 관한 문서. 고체 GMAW 와이어 효율 표준으로 직접 적용하지 않음 | https://committee.iso.org/standard/72414.html?browse=tc |
| TWI 기술 FAQ | arc energy와 heat input의 관행적 계산 및 공정별 상대 효율 | https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-heat-input-and-arc-energy |

ISO 18491:2026의 유료 전문을 보지 못한 상태에서 조항 번호나 규범적 의무를 창작하지 않았다. 본 보고서의 적분 구현은 물리적 정의와 공개 실험 방법을 근거로 한 제안이며 표준 적합 인증을 뜻하지 않는다.

### 2.2 전기에너지와 순입열

확립된 전기 에너지의 정의를 구간별 이산화한다.

$$
P_i=U_iI_i,\quad E_{a,j}=\sum_{i\in j}U_iI_i\delta t_i,\quad
L_j=\sum_{i\in j}v_i\delta t_i
$$

$$
E_{n,j}=\sum_{i\in j}\eta_{a,i}U_iI_i\delta t_i,\quad
q_{a,j}=E_{a,j}/L_j,\quad q_{n,j}=E_{n,j}/L_j
$$

\(P_i\)는 W=J/s, \(E_{a,j}\) 및 \(E_{n,j}\)는 J, \(L_j\)는 mm, \(q\)는 J/mm이며 \(j\)는 공정 집계 구간, \(i\)는 그 안의 동시 전류·전압 샘플이다. 적분법의 시간·대역폭 수렴은 별도 확인한다. 일정한 값으로 표시할 수 있는 조건에서만,

$$
q_a[{\rm kJ/mm}]=\frac{60UI}{1000v_{\rm min}},\quad
q_n[{\rm kJ/mm}]=\eta_a q_a
$$

여기서 \(v_{\rm min}\)은 mm/min이다. \(v\)를 mm/s로 두면 \(q_a=UI/v\)는 J/mm이다. 구간 속도가 0이면 J/mm를 반환하지 않고 에너지 및 공급 질량만 저장한다.

펄스 또는 단락 이행에서는 다음 관계를 주의한다.

$$
\overline{UI}=\bar U\bar I+\operatorname{Cov}(U,I)
$$

평균 전압×평균 전류, RMS 전압×RMS 전류를 일반적으로 실제 평균 유효 회로 전력과 동일시하지 않는다. Joseph, Harwig, Farson & Richardson (2003), Science and Technology of Welding and Joining, 8(6), 400–406의 펄스 GMAW 열량계 결과가 이 차이를 실증했다. https://doi.org/10.1179/136217103225005642 . Yanala et al. (2026) Eq. 1도 동시 전압·전류 적분을 사용한다. https://link.springer.com/article/10.1007/s00170-026-18642-0 . 입열·아크에너지 용어 비교: https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-heat-input-and-arc-energy .

### 2.3 열효율 \(\eta_a\)와 용융효율 \(\eta_m\)

**확립(정의)**: 동일 계측 경계 및 시간 구간을 전제로,

$$
\eta_a=\frac{Q_{\rm work}}{E_a},\quad
\eta_m=\frac{Q_{\rm melt}}{Q_{\rm work}},\quad
Q_{\rm melt}=H_fV_f+H_bV_b
$$

- \(Q_{\rm work}\): 회로에서 작업물로 전달된 열(J), 열량계에서 잔류열과 실험 경계의 손실을 고려해 추정.
- \(Q_{\rm melt}\): 금속을 기준 초기온도에서 용융시키는 데 필요한 엔탈피 증가량(J).
- \(H_f,H_b\): 용가재와 모재의 기준온도 대비 용융 체적 엔탈피(J/mm³), \(V_f,V_b\): 용착된 용가재 및 녹은 모재의 체적(mm³).
- \(\eta_a,\eta_m\): 각각 무차원. 분모는 서로 다르다.

재료 물성 모델로는 다음 정의를 제안한다.

$$
H(T_0)=\rho\left[\int_{T_0}^{T_m}c_p(T)\,dT+\ell_m\right]
$$

여기서 \(\rho\)는 kg/mm³, \(c_p\)는 J/(kg·K), \(\ell_m\)은 J/kg, \(T_m\)은 단순화한 용융 온도(K)다. 용융 구간이 넓은 합금은 고상선~액상선 엔탈피 표로 바꾼다. 과열·기화·다른 열원의 에너지를 같은 효율에 암묵적으로 섞지 않는다. DuPont & Marder (1995), Eqs. 2–6, https://canteach.candu.org/Content%20Library/20053408.pdf .

### 2.4 금속 용착 수지

$$
m_{\rm feed}=\int \lambda_w(t)f(t)\,dt,\quad
\lambda_w=\rho_w A_w,\quad A_w=\pi d_w^2/4
$$

$$
\eta_d=\frac{m_{\rm retained,filler}}{m_{\rm feed}},\quad
m_{\rm retained,filler}=\int \eta_d(t)\lambda_w(t)f(t)\,dt
$$

$$
V_{\rm add}=\frac{m_{\rm retained,filler}}{\rho_s},\quad
A_{\rm add}=\frac{V_{\rm add}}{L}
$$

\(m\)은 kg, \(\lambda_w\)는 kg/mm, \(f\)는 mm/s, \(\eta_d\)는 무차원, \(V_{\rm add}\)는 mm³, \(A_{\rm add}\)는 mm²이다. 모재의 질량 손실과 화학반응에 의한 외부 질량 유입이 무시되는 조건에서는 작업물 순질량 증가를 용착질량으로 측정할 수 있다. 그렇지 않으면 각각 별도 장부를 둔다. 고체 와이어·동일 밀도·준정상·손실 없음 가정에서는 다음 단순식으로 환원된다.

$$
A_{\rm ideal}=A_w f/v,\qquad
A_{\rm add}=\eta_d(\rho_w/\rho_s)A_{\rm ideal}
$$

기준 단면의 부피 일정 식은 Yanala et al. (2026) Eqs. 4–5, https://link.springer.com/article/10.1007/s00170-026-18642-0 ; 실측 용착 효율의 계량 방법은 Soeiro Junior et al. (2015), https://www.scielo.br/j/si/a/BswkPYRgGMJFyb5Cfg7JqWs/?format=pdf&lang=pt .

용착률은 \(\dot m_{\rm dep}=m_{\rm dep}/t_{\rm arc}\) (kg/s 또는 kg/h)이다. kg/h로 나타낼 때 kg/s의 3600배이다. 용착효율(kg/kg), 용착률(kg/h), 아크 열효율(J/J), 용융효율(J/J)은 교환 가능한 계수가 아니다.

입열 부족과 금속 과잉을 진단할 별도 특성:

$$
s_{\rm feed}=\frac{q_n}{A_{\rm ideal}}
=\frac{\eta_a P}{A_w f}\quad[{\rm J/mm^3}]
$$

이 값의 분모는 공급 와이어의 부피이다. 실제 용착 부피당 열을 원하면 \(q_n/A_{\rm add}\)로 별도 필드를 둔다. 두 지표를 혼용하지 않는다. Yanala et al. (2026) Eq. 3, https://link.springer.com/article/10.1007/s00170-026-18642-0 .

### 2.5 폭·높이 폐쇄식과 용입의 분리

**제안**: 평판 위 포물선 단면을 1차 후보로 놓는다.

$$
z(y)=h\left(1-\frac{4y^2}{w^2}\right),\quad -w/2\le y\le w/2
$$

$$
A_r=\int_{-w/2}^{w/2}z(y)\,dy=\frac23wh
$$

같은 최대 폭·높이의 반타원에서는 \(c_r=\pi/4\), 코사인 \(z=h\cos(\pi y/w)\)에서는 \(c_r=2/\pi\)이다. 이 숫자들은 실험에서 추정된 물성 범위가 아니라 각 기하식의 정확한 적분이다. 포물선으로 고정할 때 측정 형상계수 \(c_r=A_r/(wh)\) 및 잔차를 확인한다. 용접 비드에 형상함수를 이용하는 최근 원문: Qvale, Andersen & Tariverdi (2026), Welding in the World, https://link.springer.com/article/10.1007/s40194-026-02461-8 ; Yanala et al. (2026) §1의 선행 연구 및 단면 실험, https://link.springer.com/article/10.1007/s00170-026-18642-0 .

면적 하나로 폭·높이가 정해지지 않으므로, 예를 들어 다음의 무차원 로그 형상비를 교정하는 방법을 권고한다.

$$
\log r=b_0+b_1\log(s_{\rm feed}/s_0)+b_2\log(v/v_0)
+b_3(T_0-T_{\rm ref})/T_{\rm scale}
+b_4(D-D_{\rm ref})/D_{\rm scale}
$$

\(r=h/w>0\), \(s_0,v_0,T_{\rm ref},T_{\rm scale},D_{\rm ref},D_{\rm scale}\)은 선언된 참조값, \(D\)는 같은 정의의 스탠드오프 또는 CTWD(mm), \(b_i\)는 무차원 경험계수이다. 과적합을 방지하기 위해 먼저 일정한 \(r\), 다음에 독립적으로 변화시킨 변수만 추가한다. 단일 자료에서 추정한 \(b_i\)의 범용 숫자: **not found**. 위 회귀식은 발표 논문의 식을 전재한 것이 아니며, 본 보고서의 구현 제안이다. 전력·속도·열 경계·거리의 서로 다른 영향이 나타나는 실험에 근거한 변수 선택이다. https://link.springer.com/article/10.1007/s00170-026-18642-0 ; Li, Chen, Shi, Zhao & Tian (2018), Applied Sciences, 8(2), 207, https://doi.org/10.3390/app8020207 .

모재가 용융된 면적은 에너지수지와 독립 용융효율로 닫을 수 있다. 동일 재료 근사 및 정상부를 대상으로,

$$
\eta_m q_n=H_f A_{\rm add}+H_b A_b,\qquad
A_b=\frac{\eta_m q_n-H_f A_{\rm add}}{H_b}
$$

모재 재용융량이 음수로 계산되면 원인 조사(계수 경계, 열량, 와이어 용융 가정 오류)가 필요하다. 이를 임의로 0으로 잘라 정상 비드라고 판단하지 않는다. 에너지수지로 계산한 \(A_b\)를 용입 깊이로 변환하려면 재용융 영역의 폭 \(w_f\)와 형상계수 \(c_b=A_b/(w_f p)\)를 독립적으로 교정한 뒤 \(p=A_b/(c_b w_f)\)를 사용해야 한다. \(w_f=w\)는 추가 가정이다. DuPont & Marder (1995) 용융효율 정의를 단위 길이에 적용한 유도식: https://canteach.candu.org/Content%20Library/20053408.pdf .

희석률을 정의할 때는 분모와 지표를 명시한다.

$$
D_A=\frac{A_b}{A_b+A_r},\quad
D_p=\frac{p}{p+h}
$$

각각 면적 분율과 깊이 분율이며 퍼센트는 100을 곱한다. 본 보고서는 \(D_A\)를 면적 희석률로 채택하고 \(D_p\)는 깊이 대리 지표로만 저장할 것을 권고한다. 두 값의 관계를 일정하다고 간주하지 않는다. Yanala et al. Eq. 2는 깊이 지표를 사용한다(https://link.springer.com/article/10.1007/s00170-026-18642-0). DuPont & Marder (1996), Metallurgical and Materials Transactions B, 27, 481–489, 단일 패스 희석 연구: https://doi.org/10.1007/BF02914913 (초록 확인, 전문 검토: not found).

## 3. (c) 독립 실측 계수, 관행값, 조건과 유효 범위

### 3.1 아크 열효율 — 실험과 관행을 구분

| 출처 | 계수 | 독립 측정·조건 | 라이브러리에서의 취급 |
|---|---:|---|---|
| DuPont & Marder, 1995, Welding Journal 74(12), 406s–416s | GMAW/SAW 0.84 ± 0.04; GTAW 0.67 ± 0.05; PAW 0.47 ± 0.03 | 열량계 연구. GMAW의 Table 1은 230–375 A, 27–35 V, 15 mm/s, 308 스테인리스 와이어 1.14 mm, DCEP, Ar, 돌출 길이 12 mm, A36 모재. 논문의 ±값을 보편적 95% 구간으로 간주할 근거: not found | 해당 시험 구성의 참고값. https://canteach.candu.org/Content%20Library/20053408.pdf |
| Pépe, Egerland, Colegrove, Yapp, Leonhartsberger & Scotti, 2011, Science and Technology of Welding and Joining 16(5), 412–417 | 제어 단락 이행 약 0.85 | 액체질소 열량계 비교. CMT, STT, FastROOT 등; RapidArc·펄스는 상대적으로 낮고 홈 조건에서 차이가 있었음. WFS 3–9.4 m/min, CTWD 13.5 mm, 이동 0.2–0.8 m/min, 동시 전기 계측 5 kHz. 방법 및 Fig.의 전체 개별 불확도 재구성: not found | 이행 방식·실험 경계별로 구분. https://doi.org/10.1179/1362171810Y.0000000029 ; https://dspace.lib.cranfield.ac.uk/bitstream/handle/1826/5730/Controlled_Gas_Metal_Arc-2011.pdf |
| Joseph, Harwig, Farson & Richardson, 2003, Science and Technology of Welding and Joining 8(6), 400–406 | 펄스 GMAW 0.68–0.72, 평균 0.70 | 액체질소 열량계와 순간전력. 단순 평균값 곱으로 계산하면 평균 0.82, RMS 곱이면 0.61. 세부 실험표 및 원시 파형: not found (초록 수준 확인) | 파형 평균의 오류가 효율을 오염시킨다는 사례. https://doi.org/10.1179/136217103225005642 |
| TWI 기술 FAQ | GMAW/FCAW/SMAW 0.8, GTAW 0.6, SAW 1.0 | SAW를 기준으로 한 관행적 상대 계수. 독립적인 열량계 불확도 범위가 아님 | 기본 설계용 provisional; 1.0을 물리적 무손실이라고 단정하지 않음. https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-heat-input-and-arc-energy |

Pépe et al.의 액체질소 방식은 용접된 시편과 기준 시편의 증발 질량 차이를 질소 기화잠열(논문에서 199.5 J/g)로 환산한다. DuPont & Marder의 Seebeck 열량계 보정값은 276 W/V이며 제조사 보정 1% 수준이라고 보고한다. 이 보정값의 정밀도만으로 시편 이동 손실·신호·반복성까지 포함한 전체 열효율 불확도를 계산할 수는 없다. 근거: https://dspace.lib.cranfield.ac.uk/bitstream/handle/1826/5730/Controlled_Gas_Metal_Arc-2011.pdf ; https://canteach.candu.org/Content%20Library/20053408.pdf .

**조건부/논쟁적**: 위 결과는 하나의 공정 평균값을 모든 이행 방식에 적용해도 된다는 근거가 아니다. 효율의 정의, 전압 취득 위치, 열량계 방식 및 손실 보정, 보호가스, 와이어, 판의 열 경계, 홈 형상이 다르다. 결과 차이를 단순히 평균 내어 공통 물성으로 등록하지 않는다. TWI 관행값과 독립 측정값을 별도 자료형으로 둔다.

### 3.2 용착효율 및 용착 금속 수지

| 출처 | 값 | 측정 조건 / 유효성 | 출처 URL |
|---|---:|---|---|
| Soeiro Junior, Luz & Brandi, 2015, Soldagem & Inspeção 20(1), 2–15 | 고체 ER70S-6 평균 약 0.93, E71T-1C 플럭스 코어 평균 약 0.81 | 와이어와 용접 시편의 전후 질량 계량, 비산물·슬래그 등의 분리. 전류 명목 200/250 A, 거리 12/20 mm, CO₂ 또는 Ar75/CO₂25. Table 6의 고체 와이어 실측은 대략 200–270 A, 28–30 V, 6.8–9.3 m/min. Fig. 6 및 결론의 효율 평균. 개별 케이스의 전체 계량 불확도와 원시 질량: not found | https://doi.org/10.1590/0104-9224/SI2001.02 ; https://www.scielo.br/j/si/a/BswkPYRgGMJFyb5Cfg7JqWs/?format=pdf&lang=pt |
| Lincoln Electric, GMAW Product and Procedure Selection, 산업 가이드(발행연도 not found) | 단락 이행 Ar 혼합가스 ≥0.93, CO₂ 0.90–0.93; 글로뷸러 CO₂ 0.85–0.88, Ar 혼합 0.88–0.90; 스프레이/펄스 및 STT 대표 약 0.98 | 제조사 공정 선택 가이드의 전형적 값. 독립 계량 실험의 통계 구간이 아님 | https://ch-delivery.lincolnelectric.com/api/public/content/3966f03d7d874608a20d73baf0795626 |
| Qvale, Andersen & Tariverdi, 2026, Welding in the World | 0.94(모델에서 설정한 체적 효율) | 홈 내 비드 형상 모델의 가정값. 독립 용착 실측값과 구별 | https://link.springer.com/article/10.1007/s40194-026-02461-8 |

Soeiro 등의 실험에서 절단 와이어·슬래그 등의 계량에 사용한 디지털 저울 사양(용량 2 kg, 정밀도 0.01 g)을 확인했다. 이를 전체 플레이트 계량 또는 용착효율의 확장불확도로 확대 해석하지 않았다. 원문 실험방법 및 Table 6, Fig. 6: https://www.scielo.br/j/si/a/BswkPYRgGMJFyb5Cfg7JqWs/?format=pdf&lang=pt .

**권고**: 초기 ER70S-6 프로필에서 0.93은 외부 실험으로부터 가져온 조건부 사전값으로 저장할 수 있다. 단, 2026년 비드 실험과 동일한 WFS/가스/장비 조건의 계량값은 아니다. 실제 장비에서 표준화한 사전/사후 질량 측정으로 대체해야 한다. 임의의 손실률을 후행 형상 잔차에 맞춰 역산해 독립 측정 계수라고 부르지 않는다. 완전히 동일 조건에서의 와이어 순용착 질량, 열효율, 횡단면을 동시에 제시한 독립 원시 자료: **not found**.

### 3.3 용융효율의 조건부 축약식

DuPont & Marder (1995)의 GMAW/다른 아크 공정 실험은 이동 열원의 입열 조건에 따른 용융효율을 분석한다. 해당 논문의 경험적 Eq. 18은 다음과 같다.

$$
\eta_m=0.50\exp(-175/X),\qquad
X=\frac{\eta_a U I v}{H_{\rm avg}\alpha\nu}
$$

\(H_{\rm avg}\)는 평균 체적 용융엔탈피(J/mm³), \(\alpha\)는 열확산율(mm²/s), \(\nu\)는 동점성계수(mm²/s), \(v\)는 mm/s, \(X\)는 무차원이며 175는 논문 적합식의 무차원 상수이다. 그 실험의 재료 참조값은 \(H_f=8.7\), \(H_b=10.5\), \(H_{\rm avg}=9.6\) J/mm³, \(\alpha=9.1\), \(\nu=0.84\) mm²/s였다. 308 용가재·A36 모재 조합이며 일부 물성은 유사 강종 참조값이다. 용융 시험 Table 2의 GMAW는 약 230–400 A, 27–36 V, 이동 6–26 mm/s, 공급 부피율 120–245 mm³/s, 6.4 mm 모재 조건이다. 모델·실험에서 약 0.48 부근으로 접근하는 용융효율이 논의된다. 출처: https://canteach.candu.org/Content%20Library/20053408.pdf (Table 2, Eqs. 6, 18 및 관련 도표).

이 식을 M2의 후보로만 등록한다. \(\eta_m\)는 \(\eta_a\)와 달리 공급된 열 중 용융에 사용된 비율이며, 실제 금속의 전체 용착률을 의미하지 않는다. Eq. 18의 계수를 저탄소강·알루미늄·박판 배터리 케이스 등 다른 재료계에 적용한 검증: **not found**. 재료 물성과 형상 경계가 일치하지 않으면 적용 보류.

### 3.4 왜 J/mm와 mm³/mm만으로 전체 형상이 결정되지 않는가

DuPont & Marder (1995)의 Figs. 12–13은 유사한 선형 순입열에 대해 서로 다른 속도와 순전력의 조합을 비교한다. 예를 들면 순전력 3825 W/10 mm/s와 10170 W/26 mm/s는 각각 약 382.5 및 391.2 J/mm(본 보고서 계산)이지만 용융부가 동일하지 않다. 입열 단독의 보편적 폐쇄식을 채택하지 않는 직접적인 이유이다. https://canteach.candu.org/Content%20Library/20053408.pdf .

Li et al. (2018), Applied Sciences 8(2), 207은 알루미늄 아크 적층에서 와이어/이동 속도비를 유지하는 경우에도 형상과 열 방출 경계에 따른 차이를 조사했다. Table 2의 폭·높이 실험 및 반복 측정 참조: https://doi.org/10.3390/app8020207 . 이 자료를 저탄소강 형상비 숫자로 전용하지 않는다.

Lambiase, Yanala, Pace, Andreucci & Paoletti (2025), International Journal of Advanced Manufacturing Technology 139, 4125–4139의 다층 저탄소강 적층 실험은 1 mm 와이어, WFS 3900/5800 mm/min, 이동 250/500/750/1000 mm/min 조건에서 체적수지와 층 형상을 비교했다. Fig. 6–7의 실측과 이상 단면적 비교를 참조할 수 있다. 층 평균 높이/유효 폭 비율은 약 0.23–0.31 수준이지만, 폭의 정의가 단면적/평균 층높이이므로 이를 단일 비드 최대 폭에 대한 형상비로 사용할 수 없다. https://link.springer.com/article/10.1007/s00170-025-16116-3 .

**판정**: 단위 길이의 전기적·재료적 투입은 확립된 보존량이다. 형상계수와 형상비의 보편성은 확립되지 않았다. 실험 물성·경계가 변경되면 새로운 프로필로 취급한다.

### 3.5 작동 영역과 실패 영역

| 사례 | 확인된 조건/한계 | 모델 조치 | 근거 |
|---|---|---|---|
| 저탄소강 평판 단일 비드 | Yanala et al.의 안정 영역은 명목 2.9–3.5 kW, 450–750 mm/min, SOD 8/12 mm, ER70S-6 1 mm, WFS 171.4 mm/s, 3.3 mm 모재. 300 mm/min에서 저전력 불완전 접합, 더 높은 전력 과용입 | 이 범위는 해당 실험의 프로필만 허용. 단면적 계산만으로 합격 판정 금지 | https://link.springer.com/article/10.1007/s00170-026-18642-0 |
| 부족/과잉 용융 | 같은 연구의 예비시험 2.2–3.8 kW, 300–900 mm/min, WFS 171–255 mm/s. 공급 증가에서 불안정, 고입력 조건에서 모재 손상 | 재료 공급과 에너지 공급을 독립 경보로 사용 | https://link.springer.com/article/10.1007/s00170-026-18642-0 |
| 시작·종료·정지 | 단일 비드 연구는 중간 절단으로 과도구간 제외 | 시작부/종료부에 정상 단면 자동 복제 금지. 별도 검증 전 unknown | https://link.springer.com/article/10.1007/s00170-026-18642-0 |
| 다층/중첩 | 층간 냉각과 변화하는 열경계. 2025년 다층 연구는 층별 형상을 평가 | 초기온도·층별 형상·재용융 및 중첩 상태를 유지 | https://link.springer.com/article/10.1007/s00170-025-16116-3 |
| 홈/다른 자세 | 2026년 Qvale 등의 홈 형상 모델은 포물선과 홈의 기하학적 교차를 사용 | 원래 CAD의 빈 홈 및 모재 경계를 적용. 평판 덧살 식을 그대로 쓰지 않음 | https://link.springer.com/article/10.1007/s40194-026-02461-8 |
| 다른 금속이행·보호가스·전압 측정 | 열량계 실험 간 차이 | 효율 프로필 재선택·재교정 | https://doi.org/10.1179/136217103225005642 ; https://doi.org/10.1179/1362171810Y.0000000029 |

주의할 문헌 내부 불일치: Yanala et al.은 Eq. 3에 \(\eta=0.8\)을 놓고 2.9 kW 조건의 특정 에너지를 18.3 J/mm³로 서술한다. 그런데 표시된 명목값 2900 W와 \(d=1\) mm, \(f=171.4\) mm/s를 대입하면 \(0.8\times2900/(\pi/4\times171.4)\approx17.23\) J/mm³이다. 실측 전력과 명목 전력의 차이, 표기 반올림 등으로 발생했을 가능성은 있으나, 해당 개별 전기 입력 원자료를 확보하지 못했다. 원인 확인: **not found**. 그러므로 18.3을 범용 최소 에너지로 등록하지 않는다. 또한 해당 논문은 안정 영역 밖인 느린 조건에서 같은 수준의 특정 에너지에도 접합 결함을 보고한다. 근거: https://link.springer.com/article/10.1007/s00170-026-18642-0 (Eq. 3, Table 3, §4).

모든 재료·설비의 기공 발생 경계, 언더컷 경계, 최소 용입 임계값, 최소 접합강도, 형상 폐쇄식의 보편적 적용 한계: **not found**. 이들은 공정별 품질 데이터와 검증 계약 없이는 수치화하지 않는다.

## 4. (d) 공개 단면·전기 입력·계측 불확도 자료 조사

### 4.1 1순위: 2026년 저탄소강 단일 비드 횡단면 실험

**Yanala, Phanidra Babu; Andreucci, Elena; Lambiase, Francesco (2026).** Influence of the process parameters involved in WAAM on the quality of single-bead deposited layers of low-carbon steel. The International Journal of Advanced Manufacturing Technology, 2026-07-02 공개. DOI https://doi.org/10.1007/s00170-026-18642-0 ; HTML https://link.springer.com/article/10.1007/s00170-026-18642-0 ; PDF https://link.springer.com/content/pdf/10.1007/s00170-026-18642-0.pdf .

원문 위치 안내:

| 항목 | 원문 위치 | 확인 상태 |
|---|---|---|
| 공정·재료 | §2 및 Table 1, Fig. 1 | 저탄소강 모재 150×30×3.3 mm, ER70S-6, 120 mm 비드, Ar+18% CO₂ 15 L/min |
| 입력 조건 | §2.1, Table 2, Eq. 1 | 3×4×2=24 조건. 동시 I/V를 1 kHz로 취득. 전력 수준과 실제 파형의 개별값을 구분 |
| 횡단면 계측 | §2.3–2.4, Fig. 2 | 중앙 단면, 금속현미경 Leica DM5000 |
| 예비시험 | §3.1, Fig. 3, Table 3 | 명목 입력별 불량 영역과 특정 에너지 비교 |
| 측정 매크로그래프 | §3.2, Fig. 4 | 24 조건 중앙 횡단면. 그림 위치 확인. 해당 그림 단독 페이지·PDF 이미지 접근 실패 |
| 정량 측정값 | Fig. 5(a)–(e) | 높이, 폭, 단면적, 접촉길이, 깊이 희석률. 본 조사에서 개별 그림 데이터 수치 판독: not found |
| 조건별 총괄표 | Table 4, PDF 16번째 페이지 | 24 조건 요약 위치 확인. 표의 개별 셀 판독: not found |
| 반복성·원시 데이터 | §3.2, Data availability | 개별 조건 중앙 단면 하나. 반복 측정·단면 위치 분산·원시 CSV·전체 불확도: not found |

모든 행의 출처는 위 DOI/HTML/PDF이다. Fig. 4 직접 경로 https://link.springer.com/article/10.1007/s00170-026-18642-0/figures/4 ; Fig. 5 직접 경로 https://link.springer.com/article/10.1007/s00170-026-18642-0/figures/5 . 이번 환경에서 해당 직접 그림과 PDF 스크린샷은 캐시 오류로 열리지 않았다. HTML 본문과 PDF 텍스트는 열람했다. Table 2에는 본문이 평균 I/V와 실측 전력도 수록했다고 설명하나 추출한 표 텍스트에서 조건별 I/V를 확인하지 못했다. 따라서 존재를 단정하거나 임의 전압·전류를 만들어 내지 않았다.

전기 계측은 LEM LV 25-P, LF 306-S, NI USB-6009를 사용했다. 개별 보정 성적서·저항값·ADC 오차·채널 시간차·전체 전력 계측 불확도: **not found**. 논문 §2.1 및 아래 제조사 사양을 교차 참조한다. https://link.springer.com/article/10.1007/s00170-026-18642-0 .

| 부품 | 제조사 명시 사양의 예 | 해석 및 원문 |
|---|---|---|
| LEM LF 306-S | 기준 온도 25 °C 및 정격 조건에서 전체 정확도 ±0.4% 수준(정격 300 A) | 실제 실험의 상대오차로 그대로 사용하지 않는다. https://www.lem.com/en/product-list/lf-306s ; https://www.lem.com/sites/default/files/products_datasheets/lf_306-s.pdf |
| LEM LV 25-P | 25 °C의 정격 1차 전류 조건에서 전체 정확도 ±0.9% 수준(외부 저항 및 사용 조건 의존) | 전체 회로 정확도·저전압 용접 조건의 실측 불확도와 다르다. https://www.lem.com/en/product-list/lv-25p ; https://www.lem.com/sites/default/files/products_datasheets/lv_25-p_v21.pdf |
| 현미경/ImageJ | 해당 실험의 축척 교정, 경계 분할 반복성, 면적 불확도: not found | 원문의 기기명·시편 위치만 확인. https://link.springer.com/article/10.1007/s00170-026-18642-0 |

사양의 정격 분모를 임의로 바꾸거나 서로 다른 센서 오차를 그냥 더하지 않는다. 제조사 사양은 실험 자체의 불확도 성적서가 아니다.

### 4.2 열량계와 횡단면 결합: DuPont & Marder (1995)

**DuPont, J. N.; Marder, A. R. (1995). Thermal Efficiency of Arc Welding Processes. Welding Journal, 74(12), 406s–416s.** 공개 PDF: https://canteach.candu.org/Content%20Library/20053408.pdf .

- Table 1: 아크 열효율 측정 조건, Table 2: 용융효율 시험 조건, Eqs. 2–6: 열·용융효율 정의와 계산. 308 와이어 및 A36 모재.
- Figs. 12–13: 입열 조건과 횡단면 형상 비교. 논문은 2% Nital 에칭 및 이미지 분석으로 용융 면적을 평가했다.
- 열량계 제조사 보정 조건과 관련 실험 오차 요인을 본문에서 확인했다. 조건별 I/V의 실제 고속 파형 파일, 모든 단면별 반복 측정과 면적 불확도의 원시 표: **not found**.

표와 그림의 원문은 위 PDF를 통해 확인 가능하며, 일부 페이지는 직접 렌더링해서 확인했다. 이 자료는 에너지 분할 및 용융 면적 근거에는 강하지만, 2026년 저탄소강 비드 프로필을 그대로 교정하는 자료는 아니다.

### 4.3 금속량 및 전기 입력 교차 비교: 2015년 실험

**Soeiro Junior, J. C.; Luz, M. A.; Brandi, S. D. (2015), Soldagem & Inspeção 20(1), 2–15.** https://doi.org/10.1590/0104-9224/SI2001.02 ; 공개 PDF https://www.scielo.br/j/si/a/BswkPYRgGMJFyb5Cfg7JqWs/?format=pdf&lang=pt .

Table 6의 실측 전류·전압·송급·용착률과 Fig. 6의 효율 비교는 금속 장부의 별도 교정에 유용하다. 이 연구의 전후 계량 방법이 단면 형상에 맞춰 열효율과 금속효율을 동시에 추정하는 것보다 독립적이다. Fig. 6 원시 셀별 값·동일 시험의 디지털 횡단면 사진과 전체 불확도 연계: **not found**.

### 4.4 다층 형상과 전력 계측: 2025년 저탄소강 연구

**Lambiase, F.; Yanala, P. B.; Pace, C.; Andreucci, E.; Paoletti, A. (2025), International Journal of Advanced Manufacturing Technology 139, 4125–4139.** https://link.springer.com/article/10.1007/s00170-025-16116-3 .

- §실험 방법: CV 설정 26 V, 저탄소강 와이어 1 mm, 10층, 교대 이동 및 150 s 강제 냉각, 층간 50 °C 미만 조건.
- Fig. 2: 전류·전압·전력 이력의 예; Fig. 3: 층별 평균 전력; Fig. 4(b): 중앙 횡단면; Figs. 5–7: 층 형상과 단면적 비교.
- 예로 이동 500 mm/min, WFS 3900 mm/min의 첫 층 전력이 2.53 kW, 세 번째가 2.40 kW라고 보고된다. 이것은 동일 설정에서도 층별 실측 입력을 구분해야 함을 보여 준다.
- 공개 원문에서 개별 숫자 배열과 전체 계측 불확도의 다운로드 파일: **not found**.

이 자료는 M0 금속 장부를 층별로 연장하는 검증 후보이며 단일 비드 최대 폭 모델의 정확도 보증은 아니다.

### 4.5 시간 이력 공개 데이터: 2025년 Data in Brief

**de Souza; Bestard; Alfaro (2025), Data in Brief 61, 111883.** 논문 https://doi.org/10.1016/j.dib.2025.111883 ; 공개 원문 위치 https://pmc.ncbi.nlm.nih.gov/articles/PMC12301811/ ; 데이터 저장소 https://doi.org/10.6084/m9.figshare.28062602.v3 .

데이터 설명에서 확인한 기록 구조:

| 파일 | 주요 기록 및 검증 용도 |
|---|---|
| data.csv | 시간, 아크 플래그, 위치(mm), 이동속도(mm/s), 전압(V), 전류(A), WFS(m/min) — 입력 이력 재생 |
| scan.csv | 비드 폭·덧살 프로파일 — 형상 비교 |
| met-data.dat | 용입 측정 — 용입 모델 비교 |
| processed_features.csv | 처리된 특성 및 Pen, BH, BW — 시각/위치 정렬 확인 후 활용 |
| data.cnf, data.stm | 설정 및 데이터 처리 관련 정보 — 원본과 파생값의 출처 확인 |

파일 이름 및 필드의 근거는 위 논문·데이터 DOI이다. 네 실험 I–IV의 공개 기록이 기술되어 있으나, 이번 조사에서 figshare 다운로드를 열지 못했다. 실제 CSV 샘플, 원시 파형 취득 대역폭, 위치 매핑의 상세 단위, 개별 센서의 총 불확도, 횡단면 원본 사진 제공 여부: **not found**. 따라서 이 자료는 동적 검증 후보로 남기고 실제 재생에 성공했다고 주장하지 않는다. 길이 방향 측정과 수직 횡단면의 면적 검증을 혼동하지 않는다.

### 4.6 온라인 형상 계측의 추가 참고

**Bestard, Sampaio, Vargas & Alfaro (2018), Sensors 18(4), 962.** https://doi.org/10.3390/s18040962 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5948544/ .

이 연구는 비드 폭·높이 및 용입을 계측·추정하는 참고 사례다. Fig. 6의 매크로그래프는 길이 방향이며 단위 길이당 재료량을 직접 검증할 수 있는 횡단면과 같지 않다. 스캐너 폭 분해능 0.035 mm, 높이 분해능 0.05 mm 및 정확도 사양이 소개되어 있으나 이는 개별 용접 횡단면의 실제 전체 불확도와 다르다. 별도 모델의 오차 결과를 M121 모델의 오차로 인용하지 않는다.

추가 계측 예: Quinn 등(2005), Science and Technology of Welding and Joining 10(1), NIST 공개 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=851278 . 전류·전압 및 와이어 이송속도 센서 정확도 평가의 참고 자료이며 Yanala 실험에 동일 불확도를 부여할 수 없다.

### 4.7 데이터 채택 판정

| 요구 항목 | 이번 조사 결과 |
|---|---|
| 공개 논문에 조건별 횡단면 매크로그래프와 전력 계측 방법 | 찾음: Yanala 2026, DuPont & Marder 1995 |
| 독립 열효율·독립 용착효율 | 서로 다른 실험에서 찾음 |
| 동일 조건·동일 시편의 고속 I/V/속도/WFS 원시 이력 + 보정 성적서 + 횡단면 원본 + 반복 불확도 + 독립 열량계·계량 | not found |
| 단일 비드 Fig. 5(c)/Table 4의 본 조사 선정 검증행 실측 단면적 | not found (표·그림 위치는 확인했으나 개별 수치 접근 실패) |
| 자료를 받아 실제 재생한 독립 검증 성적 | not found / 미실행 |

출처 연결은 §4.1–4.6에 제시했다. 문헌이 공개되어 있다는 사실과 이번 조사에서 다운로드·숫자 판독·재현에 성공했다는 사실은 구분한다.

## 5. (e) 홀드아웃 검증 계약

### 5.1 재현 가능한 준정상 홀드아웃 사례 — H1

출처: Yanala et al. (2026), §2.1 Table 2, §3.2 Fig. 4 및 Fig. 5(c), Table 4. https://link.springer.com/article/10.1007/s00170-026-18642-0 .

**검증 선정 방법**: 명목 3.3 kW, 600 mm/min, SOD 8 mm 조건을 선택한다. 해당 행의 정량 출력값을 가져오기 전에 본 채팅에 예측 면적과 허용오차를 고정해 기록했다. 형상 데이터 전체를 읽어 적합한 뒤 이 행을 선택한 것이 아니다. 다만 이미 논문의 집계 결과와 정상 영역을 파악한 공개 문헌에서 고른 사후 홀드아웃 후보이므로 완전한 사전등록 블라인드 실험은 아니다. 전체 원자료를 보유한 검증 담당자가 독립적으로 실행해야 한다.

| 입력 | 고정값/정의 | 출처·상태 |
|---|---|---|
| 명목 전력 \(P\) | 3300 W | 논문 설계 수준. 개별 동시 I/V 실측 배열: not found |
| 속도 \(v\) | 600 mm/min = 10 mm/s | 논문 설계 수준 |
| SOD | 8 mm | 논문 설계 수준 |
| 재료 | ER70S-6, \(d_w=1.0\) mm | 논문 조건 |
| WFS \(f\) | 171.4 mm/s | 논문 조건 |
| 보호가스·모재 | Ar+18% CO₂, 15 L/min; 150×30×3.3 mm 저탄소강 평판 | 논문 조건 |
| 비드 길이 | 120 mm | 논문 조건 |
| 이상화 입력 이력 | \(0\le t\le12\) s 동안 \(x(t)=10t\) mm, \(f(t)=171.4\) mm/s, \(P(t)=3300\) W | 본 보고서의 명목 수준 재구성. 아크 켜짐·가속·송급·전력 원시 이력은 아님 |
| \(\eta_d\) | 0.93 | 독립 문헌의 ER70S-6 평균을 임시 사용. Soeiro et al. 2015: https://doi.org/10.1590/0104-9224/SI2001.02 |
| \(\eta_a\) | 0.8 | TWI 관행값, 열효율 독립 측정 아님. https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-heat-input-and-arc-energy |
| 밀도비 | \(\rho_w/\rho_s=1\) | 본 보고서의 가정. 실제 재료별 밀도: not found |
| 관측 위치 | 비드 중앙 \(x=60\) mm | 논문 중앙 단면 정의와 길이로 유도 |

별도로 URL이 없는 논문 입력 행은 모두 Yanala et al. DOI의 Table 2 및 §2를 근거로 한다. 실제 \(I(t),U(t)\)를 각각 임의 상수로 채우는 것은 금지한다. 이 예시는 M0의 명목 입력 모델 검증 후보로만 사용한다.

고정 계산:

$$
A_w=\frac{\pi}{4}(1.0)^2=0.785398\ {\rm mm^2}
$$
$$
A_{\rm ideal}=0.785398\times171.4/10=13.4617\ {\rm mm^2}
$$
$$
A_{\rm add,pred}=0.93\times13.4617=12.52\ {\rm mm^2}
$$
$$
q_a=3300/10=330\ {\rm J/mm},\qquad
q_n=0.8\times330=264\ {\rm J/mm}
$$
$$
E_a=3300\times12=39600\ {\rm J},\quad
V_{\rm add}=12.5194\times120\simeq1502.3\ {\rm mm^3}
$$

숫자들은 위의 명목 입력과 가정으로부터 계산한 예측치이다. 실제 아크 에너지 또는 실측 단면적이라고 표기하지 않는다.

**예측 관측량**: 냉각된 비드 중앙에서 원래 평판 기준면 위 금속 단면적 \(A_{r,\rm obs}\) (mm²). 논문의 Fig. 5(c)의 영역 정의를 먼저 확인한다. 만약 측정값이 용입 면적 포함 또는 다른 정의이면 해당 자료는 이 검증에 부적합하다. 그 경우 원본 이미지에서 같은 영역을 다시 분할해야 한다. 홀드아웃 출처: https://link.springer.com/article/10.1007/s00170-026-18642-0 .

**허용오차 선정 — 결과를 읽기 전 고정**: 본 조사에서 사용자에게 제품의 CAD 가공 여유가 주어지지 않았다. 예시로 비드 길이 100 mm마다 순첨가 체적 오차 150 mm³를 허용한다는 용도상의 가정을 두면, \(\Delta_A=150/100=1.50\ {\rm mm^2}\)이다. 이는 본 보고서가 택한 데모용 요구사항이며 ISO 또는 특정 제조사의 공차가 아니다. 실제 제품의 생산 승인에는 설계 공차·가공 여유·후속 공정 용량 및 측정 가능성을 근거로 다시 사전 합의해야 한다. 관련 검증 원칙: ASME V&V 20, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; NIST TN 1297, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

$$
e_A=A_{\rm add,pred}-A_{r,\rm obs}\quad[{\rm mm^2}]
$$
$$
e_{A,\%}=100 e_A/A_{r,\rm obs}\quad[A_{r,\rm obs}>0]
$$

주 판정량은 절대 면적오차(mm²)이다. 상대오차는 관측값이 0이 아닐 때만 보조로 보고한다. 비교 불확도 \(U_{\rm val,A}\)를 같은 단위의 확장불확도로 제공하고 적용한 포함계수와 산출법을 명시한다. 본 보고서가 제안하는 보수적인 판정식:

- 합격: \(|e_A|+U_{\rm val,A}\le1.50\ {\rm mm^2}\).
- 불합격: \(|e_A|-U_{\rm val,A}>1.50\ {\rm mm^2}\).
- 그 외: 판정 유보. 불확도 또는 관측값이 없으면 합격으로 처리하지 않는다.

실측 영역·오차·불확도 결과는 다음과 같다.

| 항목 | H1 상태 |
|---|---|
| 사전 고정한 예측값 | 12.52 mm² |
| 허용오차 | ±1.50 mm² (데모 요구사항 가정) |
| 실측 면적 | not found |
| 절대 및 상대 오차 | not found |
| 확장 비교불확도 | not found |
| 실제 홀드아웃 실행 및 합격 판정 | 미실행 / 판정 유보 |

따라서 이 보고서는 홀드아웃 **검증 사례와 수치 예측 및 판정 계약**을 제공하지만 완료된 독립 검증 성적을 제공하지 않는다. PDF 스크린샷과 개별 Fig. 4, 5 접근 시도가 실패했기 때문에 결과를 추측하지 않았다.

### 5.2 동적 입력 이력 홀드아웃 — H2

de Souza, Bestard & Alfaro (2025)의 네 실험 데이터 후보를 이용한다. https://doi.org/10.1016/j.dib.2025.111883 ; https://doi.org/10.6084/m9.figshare.28062602.v3 .

제안하는 분리 계약:

- 실험 I–III만 형상비·필요한 지연 상태 및 계수 교정에 쓴다. 실험 IV 전체를 홀드아웃으로 보존하고 IV의 실측 폭·높이·용입을 보지 않은 상태에서 프로그램, 전처리, 입력값, 계수 및 공차를 해시와 함께 동결한다.
- data.csv의 timestamp, arc flag, position, actual speed, voltage, current, WFS를 시간 순서대로 입력한다. WFS 단위 변환과 센서 위치 정합을 검증한다. 파형 표본이 너무 성기면 별도의 측정된 평균 전력으로 대체하고 그 사실을 기록한다.
- scan.csv와 met-data.dat의 공간 좌표를 일치시켜 폭(mm), 높이(mm), 용입(mm)을 예측·비교한다. 면적 원본이 없다면 \(cwh\)라는 동일한 형상 가정으로 생성한 면적을 독립 실측이라고 하지 않는다.
- 불연속 구간의 과도 현상을 정상 폐쇄식으로 처리하지 않는다. 동적 모델이 없는 구간은 별도 지표를 보고하고, 예측 실패 표본을 임의로 제거하지 않는다.
- 현재 실제 입력 배열, 시각 범위, 결과 배열, 센서 불확도: **not found**. 따라서 IV의 입력을 숫자로 재구성하거나 오차를 계산하지 못했다. 이 항목은 실행 절차이고 H1과 별개이다.

### 5.3 불확도 전파와 사전 합격 계약

준정상 조건의 금속량 예측 \(A=\eta_d(\rho_w/\rho_s)(\pi d_w^2/4)(f/v)\)에 대해, 상관을 무시할 수 있을 때의 1차 상대 표준불확도 유도식:

$$
\frac{u_A^2}{A^2}\simeq
\left(\frac{u_{\eta_d}}{\eta_d}\right)^2+
\left(\frac{u_{\rho_w}}{\rho_w}\right)^2+
\left(\frac{u_{\rho_s}}{\rho_s}\right)^2+
\left(\frac{2u_d}{d_w}\right)^2+
\left(\frac{u_f}{f}\right)^2+
\left(\frac{u_v}{v}\right)^2
$$

여기서 \(u\)는 해당 물리량 단위의 표준불확도이다. 동일 밀도의 가정을 사용하는 경우 두 밀도 항은 독립이라 단정하지 않고 밀도비의 불확도로 바꾼다. 시간변화 및 상관이 있는 경우 입력 공분산 행렬 \(\Sigma\)와 감도 행렬 \(J\)를 이용한다.

$$
\Sigma_y\simeq J\Sigma_xJ^\top
$$

검증 편차의 표준불확도는 서로 독립인 경우 \(u_{\rm val}=\sqrt{u_{\rm obs}^2+u_{\rm input}^2+u_{\rm param}^2+u_{\rm num}^2}\)로 구성할 수 있다. 중복 산정이나 상관이 있으면 공분산을 반영한다. 확장불확도는 선언된 포함계수 \(k\)와 함께 \(U_{\rm val}=k u_{\rm val}\)로 표시한다. 관측 불확도, 입력 오차, 계수 추정 오차, 수치 오차를 별도 기록하며 모델 형식 잔차 자체를 불확도에 넣어 합격을 정당화하지 않는다. 근거: NIST TN 1297 불확도 전파법 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

복수 검증점의 평가지표는 각각의 단위로 계산한다.

$$
{\rm Bias}_y=\frac1N\sum_{j=1}^N(\hat y_j-y_j),\quad
{\rm RMSE}_y=\sqrt{\frac1N\sum_{j=1}^N(\hat y_j-y_j)^2}
$$

$$
{\rm MaxAE}_y=\max_j|\hat y_j-y_j|
$$

\(N\)은 사전에 정의된 유효한 관측 위치/독립 실험 수이며 결측·부적합 제외 사유와 총 수를 함께 공개한다. 길이 방향 간격이 서로 다르면 길이 가중 RMSE(가중치 \(\Delta x_j/\sum\Delta x_j\))를 추가할 수 있다. 이웃 측정점은 독립 실험이 아니므로 실험 단위로 결과를 묶어서 보고한다. 예측 대상 폭/높이/용입의 단위는 mm, 단면적은 mm², 체적은 mm³로 유지한다.

실제 사용처의 허용오차를 정하는 절차(본 보고서의 제안):

1. 제품 도면의 실제 허용 형상, 후처리 가공 여유, 구조적 접합에 필요한 최소 용입 및 결함 기준을 확정한다.
2. 측정의 불확도와 모델 오차에 각각 얼마의 허용 예산을 할당할지 정한다. 모형 오차의 허용값은 ISO 5817의 결함 기준을 그대로 복사하지 않는다.
3. 교정·검증 시험을 조건 단위로 분리하고 각 응답의 공차 및 집계 규칙을 동결한다.
4. 실측값을 공개한 후 규칙을 바꾸지 않는다. 변경이 필요하면 새 검증 세트를 마련하고 변경 사유를 기록한다.
5. 입열 또는 질량이 맞더라도 용입이나 결함 위험이 요구 수준에 이르지 못하면 전체 공정의 합격은 별도로 유보한다.

관련 검증 프레임: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.iso.org/standard/80209.html .

## 6. 구현 설계 — 공통 물리 엔진과의 연결

이 절은 외부에서 발표된 소프트웨어가 아니라 본 시뮬레이터에 대한 구현 제안이다. 범용 공정 코어가 물리 시간, 입력 단위, 공간 좌표, 장부와 상태 저장을 관리하고 용접 어댑터만 해당 공정의 특성식을 소유하도록 한다.

### 6.1 최소 상태와 입력·출력

| 계층 | 저장 필드 |
|---|---|
| 작업물 | part_id, 재료 프로필, 초기/층간 온도, CAD 단면, 이전 비드/층 상태 |
| 설비 입력 | 시간구간, arc_on, actual travel, wire feed, voltage/current 또는 실측 적분 전력, mode, polarity, gas, CTWD/SOD |
| 에너지 장부 | E_wall_J, E_arc_J, E_net_J, energy_per_mm, 측정 경계 ID |
| 금속 장부 | wire_feed_mm, mass_feed_kg, mass_retained_kg, mass_loss_kg, net_added_volume_mm3 |
| 단면 | location_mm, A_add_mm2, A_reinf_mm2, width_mm, height_mm, A_base_fused_mm2, penetration_mm, dilution_area_fraction, dilution_depth_fraction |
| 검증 상태 | in_domain, unknown_coefficients, provenance_id, uncertainty_id, output_validity, defect_flags |
| 재생 | 상태 저장 시각, 다음 샘플/이벤트 인덱스, 적분 누계, 계수·공차·레시피 버전 |

원문 근거를 연결할 수 있는 상태 설계의 토대는 전력 적분 및 체적수지(https://link.springer.com/article/10.1007/s00170-026-18642-0), 열효율 및 용융효율(https://canteach.candu.org/Content%20Library/20053408.pdf), 입력 이력 공개 데이터(https://doi.org/10.1016/j.dib.2025.111883)이다.

### 6.2 틱 갱신의 수식 계약

1. 입력 이벤트 경계에서 구간을 분할하고 실제 위치 증가 및 송급 길이, 전기에너지 적분을 구한다.
2. \(E_{a,j}, E_{n,j}, m_{{\rm feed},j}, m_{{\rm dep},j}, L_j\)을 각자 합산한다. 손실 질량은 동일 금속 경계에서 \(m_{\rm loss}=m_{\rm feed}-m_{\rm dep}\)로 집계하되 미용융 잔류 와이어 또는 모재 손실은 별도 항으로 분리한다.
3. 정상 구간이고 \(L_j>0\)일 때만 선형 투입과 단면을 계산한다.
4. M0 결과는 계수가 미확인일 경우 이상 공급량과 불확실성만 제공한다. \(\eta_d=1\)을 손실 없는 상한 모델로 별도 표시할 수 있으나 실측값으로 표시하지 않는다.
5. M1은 형상 폐쇄식과 계수 프로필이 검증 영역에 있을 때만 계산한다. M2는 엔탈피, 용융효율, 재용융 형상 계수가 모두 적절할 때만 계산한다.
6. 시작·정지·경로 전환·열 누적 등은 정상 구간과 구분한다. 온도 모델이 있으면 해당 모재 열경계와 순입열을 연결하며 동일 에너지를 이중 계상하지 않는다.
7. 모든 틱의 적분을 누적하고 다음 식을 자동 검사한다.

$$
\sum_j E_{a,j}=E_{a,\rm total},\qquad
\sum_j A_{{\rm add},j}L_j=V_{\rm add,total}
$$

두 번째 식은 이동 정상부의 첨가량에 대한 검사이다. 정지부 금속은 별도 상태량으로 보관해 전체 금속 장부와 맞춘다. 단위길이량 자체를 틱 길이 없이 단순 합산하지 않는다.

### 6.3 모델 검증 체크리스트

| 검증 | 입력 및 기대 결과 |
|---|---|
| 단위 테스트 | 같은 이동·송급을 mm/s와 mm/min으로 넣으면 동일한 \(q,A\) |
| 시간분할 불변성 | 일정 입력의 동일 구간을 여러 작은 틱으로 나눠도 누적 에너지·금속량 동일 |
| 보존 | \(0\le\eta_d\le1\) 가정이 성립하는 경계에서 공급 금속량보다 보유 금속량이 크지 않음 |
| 독립 입력 | 일정 WFS/속도에서 P 변화는 이상 공급 면적을 바꾸지 않음. 형상비/용입은 별도 변경 가능 |
| 영속도 | \(L=0\)에서 J/mm, mm²는 정의하지 않음. 유한 에너지·금속 누계는 유지 |
| 꺼진 아크·잔류 송급 | 전기·와이어 장부를 독립 기록. 송급만 된 금속을 자동으로 부품에 용착하지 않음 |
| 형상 적분 | 계산 폭·높이·프로파일을 적분한 면적이 보존식 면적과 일치 |
| 외삽 | 실험 영역 밖에서는 경고와 근거 부족 플래그. 성공률/품질을 조작해 정상으로 표시하지 않음 |
| 상태 저장/복원 | 중간 적분 상태를 복구하여 동일 입력의 계속 실행 결과가 일치 |
| 독립 실험 | H1과 H2의 판정 계약으로 비교. 미검증 계수와 미실행 시험은 명시 |

위 검사는 코드 검증이며 실물 실험과 대체할 수 없다. 참고: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 6.4 계수 등록 방안

예시 프로필에는 process=GMAW, material=ER70S-6/low-carbon-steel, wire_type=solid, d_w_mm, shielding_gas, transfer_mode, voltage_pickup, polarity, CTWD_definition, position, thickness_mm, initial_temperature_range와 함께 eta_arc, eta_dep, eta_melt_model, shape_model을 둔다. 각 계수는 값·단위·분모·출처 URL·측정법·실험 조건·원자료 위치·불확도·증거 종류·적용 제한을 포함한다.

사용자가 구체 장비·품질 규격을 정하지 않았으므로 이 보고서는 모든 레시피의 안전한 생산 창을 자동 추천하지 않는다. 데모 기본값 및 경험식의 교정 우선순위는 다음과 같다.

- 우선: M0의 적분/보존식, 독립 계량에 의한 \(\eta_d\), 표준 정의와 독립 열량계에 의한 \(\eta_a\).
- 다음: 단면 축척·영역 마스크·원시 치수를 확보한 뒤 \(c_r,r\) 교정.
- 후속: 모재 재용융 면적, 실제 초기온도, 열경계, \(\eta_m,H_b,H_f\) 및 용입형상 검증.
- 제외: 형상 단독으로 내부 결함·접합강도·잔류응력·피로수명까지 보증하는 것. 해당 범용 모델 및 공차 근거: **not found**.

## 7. 종합 판정과 조사 한계

| 명제 | 판정 | 근거 |
|---|---|---|
| 동시 전압·전류 곱 적분으로 회로 에너지 계산 | 확립 | https://www.iso.org/standard/88807.html ; https://doi.org/10.1179/136217103225005642 |
| 단위 길이당 보유 금속 부피가 순첨가 면적을 제한 | 확립(보존 및 경계 가정) | https://link.springer.com/article/10.1007/s00170-026-18642-0 ; https://doi.org/10.1590/0104-9224/SI2001.02 |
| GMAW 0.8 열효율 | 관행. 실측 물성 아님 | https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-heat-input-and-arc-energy |
| 모든 GMAW의 효율이 한 숫자로 표현 가능 | 근거 불충분·조건부 | https://doi.org/10.1179/136217103225005642 ; https://doi.org/10.1179/1362171810Y.0000000029 |
| 순첨가 단면적에서 포물선 폭/높이 계산 | 조건부 형상 근사. 형상비 별도 필요 | https://link.springer.com/article/10.1007/s40194-026-02461-8 |
| 입열 하나로 모든 용입 및 형상 예측 | 채택하지 않음 | https://canteach.candu.org/Content%20Library/20053408.pdf ; https://doi.org/10.3390/app8020207 |
| M121 모델의 독립 실물 검증 통과 | not found / 본 연구에서 미실행 | §5의 홀드아웃 계약 및 원자료 접근 한계 |

본 조사는 최신 표준기관 서지·공개 원문과 PDF를 대상으로 조사했다. 일부 표준 전문, 출판사의 개별 그림/표 이미지, figshare 원자료, 센서 교정성적서에 대한 접근이 불완전했다. 해당 결측은 보고서에 명시했다. 일부 원문 PDF는 스크린샷을 시도했지만 캐시 오류로 표시할 수 없었다. 공개적으로 재현 가능한 자료가 있다는 것과 이번 조사에서 직접 원시 데이터를 다운로드하고 검증했다는 것을 구분한다.

별도의 지침 없이 본 보고서에서 결정한 사항은 단일 평판 직선 비드로 시작하는 범위, 보존형 포물선 후보, M0~M3 단계 구분, H1의 효율 사전값 및 밀도 동일 가정, 1.50 mm²의 데모 공차, H2의 실험 단위 분리이다. 모두 변경 가능한 제안이지 사용자 승인·산업 합격 규격이 아니다.

## 8. 최종 권고–출처 URL 매핑

| 권고 ID | 권고 내용 | 적용 근거 및 출처 URL | 채택 제한 |
|---|---|---|---|
| R01 | 최신 입열 표준 및 계측 경계 등록 | ISO 18491:2026 https://www.iso.org/standard/88807.html ; 철회 전임 TR https://www.iso.org/standard/62612.html | 2026 전문 조항 not found |
| R02 | 순간 I/V와 실제 거리·WFS 적분, 평균값 곱과 분리 | Joseph et al. 2003 https://doi.org/10.1179/136217103225005642 ; Yanala et al. 2026 https://link.springer.com/article/10.1007/s00170-026-18642-0 | 대역폭·동기화·센서 위치 확인 |
| R03 | 전력·거리·송급기 교정과 센서 사양 별도 보존 | ISO 17662:2025 https://www.iso.org/standard/83737.html ; LEM https://www.lem.com/en/product-list/lf-306s ; https://www.lem.com/en/product-list/lv-25p | 실험 전체 불확도로 사양을 대체하지 않음 |
| R04 | 열효율과 설비 전력 분리, 0.8은 관행으로만 표시 | TWI https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-heat-input-and-arc-energy ; DuPont & Marder 1995 https://canteach.candu.org/Content%20Library/20053408.pdf | 조건별 열량계 재교정 |
| R05 | 이행 방식별 열효율 후보 등록 | Pépe et al. 2011 https://doi.org/10.1179/1362171810Y.0000000029 ; Joseph et al. 2003 https://doi.org/10.1179/136217103225005642 | 다른 전력 정의·열량계의 값 통합 금지 |
| R06 | 금속 수지를 별도 유지하고 용착효율 독립 계량 | Soeiro Junior et al. 2015 https://doi.org/10.1590/0104-9224/SI2001.02 ; https://www.scielo.br/j/si/a/BswkPYRgGMJFyb5Cfg7JqWs/?format=pdf&lang=pt | 0.93은 조건부 사전값 |
| R07 | 공급 부피/거리로 순첨가 면적 계산 | Yanala et al. 2026 Eqs. 4–5 https://link.springer.com/article/10.1007/s00170-026-18642-0 ; Lambiase et al. 2025 https://link.springer.com/article/10.1007/s00170-025-16116-3 | 밀도·손실·원래 표면 정의 |
| R08 | 형상계수와 형상비를 분리하는 보존형 폐쇄식 | Qvale et al. 2026 https://link.springer.com/article/10.1007/s40194-026-02461-8 ; Li et al. 2018 https://doi.org/10.3390/app8020207 | 회귀계수·범용 형상비 not found |
| R09 | 별도 용융효율과 모재 면적 수지; 용입 깊이는 추가 형상계수 | DuPont & Marder 1995 Eqs. 2–6, 18 https://canteach.candu.org/Content%20Library/20053408.pdf ; 1996 https://doi.org/10.1007/BF02914913 | 다른 재료계 외삽 금지 |
| R10 | 희석 면적 분율과 깊이 분율 분리 | Yanala et al. Eq. 2 https://link.springer.com/article/10.1007/s00170-026-18642-0 ; DuPont & Marder https://doi.org/10.1007/BF02914913 | 분모 및 영역 명시 |
| R11 | 실험별 운영 영역·시작/종료·열경계·다층 상태 | Yanala et al. https://link.springer.com/article/10.1007/s00170-026-18642-0 ; Lambiase et al. https://link.springer.com/article/10.1007/s00170-025-16116-3 ; Qvale et al. https://link.springer.com/article/10.1007/s40194-026-02461-8 | 정상부 밖의 자동 형상/품질 승인 금지 |
| R12 | 단면 영상·스케일·접촉면·용융부 계측 및 원본 보존 | ISO 17639:2022 https://www.iso.org/standard/81124.html ; Yanala et al. Fig. 4–5 https://link.springer.com/article/10.1007/s00170-026-18642-0 ; DuPont & Marder https://canteach.candu.org/Content%20Library/20053408.pdf | 개별 그림 수치 및 전체 불확도 not found |
| R13 | H1 명목 조건 예측 12.52 mm²를 동결하고 실제 면적과 비교 | Yanala et al. Table 2, Fig. 5(c), Table 4 https://link.springer.com/article/10.1007/s00170-026-18642-0 ; Soeiro et al. https://doi.org/10.1590/0104-9224/SI2001.02 | 실제 관측값 not found, 합격 유보 |
| R14 | H2 실험 IV 전체를 홀드아웃으로 입력 이력 재생 | de Souza et al. 2025 https://doi.org/10.1016/j.dib.2025.111883 ; 데이터 https://doi.org/10.6084/m9.figshare.28062602.v3 | 원시 파일 본 조사 다운로드 실패 |
| R15 | 실측오차·불확도·공차의 독립 계약 | ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty | 데모 공차를 생산 공차로 전용하지 않음 |
| R16 | 용접 품질 승인과 모델 정확도 검증을 분리 | ISO 5817:2023 https://www.iso.org/standard/80209.html ; Yanala et al. https://link.springer.com/article/10.1007/s00170-026-18642-0 | 기공·강도 등 별도 시험 없으면 미검증 |
