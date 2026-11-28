---
id: M129-webgpt-adjacent
question_id: M129
domain: manufacturing-processes
source: webgpt-adjacent
title: 임시 건조와 본 건조의 경화도 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_DRY_A,SENSOR_PAINT_DRY_B,SENSOR_PAINT_MAIN_DRY 행의 공정 모델·실측 연결 한계
---
# M129 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M129 연구 보고서 — 이웃 분야에서 가져오는 다단 오븐 경화 모델의 확장과 검증법 (2021–2026)

- 조사 기준일: 2026-11-29.
- 방법: 일반 웹 검색, 출판사·학술기관·표준 발행기관 공개 자료 대조. Deep Research 미사용.
- 선행 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M129/webgpt.md (master, 조회한 blob SHA 4cecfb2cf8027b50f4a8da43721d10c4798f1486). 원 보고서의 최소 T–s–α 모델, Kiil의 도료 건조/가교, 기본 DSC/MEK 규격, 풍력 에폭시 및 코일 도장 사례를 읽었다. 이 보고서는 그 목록을 반복하는 대신 배터리 전극, 적층재, 복합재 성형, 고무, 데이터 기반 공정 제어, 연속제조의 새로운 근거를 중심으로 작성한다. 2026년 연구가 기존 공개 DSC 데이터를 재사용한 경우는 중복 자료가 아니라 새로운 검증 방법으로만 인용한다.
- 범위: 열에 의해 재료 상태가 변하는 한 제품 또는 추적 가능한 제품 구간. 공정별 배합, 두께, 제품 사양, 센서 교정 파일은 제공되지 않았다. 아래 수치 중 실제 공정과 다른 재료의 계수는 그 재료에만 유효한 문헌 예시이며, 우리 제품의 기본값이 아니다.
- 판정 표시: [확립] 보존식, 수학적 정의, 표준 공개 범위; [문헌 실증] 해당 논문의 특정 조건에서 확인된 결과; [관행/가이드] 시험·운영 절차; [한계] 재현성·외삽·식별·자료 부족; [제안] 우리 시뮬레이터를 위한 수식 유도 및 설계. “not found”는 이번 조사에서 검증할 자료를 확보하지 못했다는 뜻이며 자료의 부재를 입증하는 말이 아니다.

## 0. 결론 — 공통화할 것은 반응계수가 아니라 상태·관측·유효범위의 계약이다

**기본 모델은 기존 M129의 제품온도 T, 잔류용매 s, 화학 진행도 α를 유지하되, 건조 체제 전환, 반응 부산물, 기능적 물성의 별도 상태, 공간적 불균일성, 관측모델과 적용 범위 플래그를 추가할 수 있는 계층형 모델로 설계한다.**

2021–2026년 이웃 분야에서 특히 전이 가치가 큰 결과는 다음과 같다.

| 분야 / 사례 | 최근 근거의 핵심 | 우리 경우의 전이 판정 |
|---|---|---|
| 배터리 전극 건조 (2021–2025) | 막 두께가 달라지면 동일한 선형 건조모델이 깨지고, 건조전선·모세관 이동·바인더 재배치가 중요해짐 | 건조 체제 및 질량/두께 계측은 채택. 전극의 공극/전기화학 계수는 도료에 이식하지 않음. https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.3390/batteries9020096 |
| 페놀수지 종이 적층재 (2025) | 용매 증발과 축합반응, 반응 생성수 및 후반 건조를 복수 센서로 구분; 산업라인 NIR 감시 | 휘발물 생성항, TGA/DSC/EGA 병행 및 별도 품질 관측 채택. https://doi.org/10.1007/s00216-025-05983-0 |
| 섬유복합재 RTM (2024) | DSC 기준값과 NIR의 대응, 성형 시료 단위로 학습/검증 분리 | 온라인 가교율 관측 모델을 재료별로 교정. https://doi.org/10.1007/s00170-024-13671-z |
| 고무 가황 (2023–2025) | 가교의 생성·역전·재형성, 표면 과가황과 내부 미가황 | 누적 반응도가 증가해도 기능 물성이 감소할 수 있음. 단조 α로 모든 품질을 보증하지 않음. https://doi.org/10.1016/j.polymer.2023.126443 ; https://doi.org/10.1007/s00289-024-05292-z |
| 복합재 경화 제어 (2023–2026) | 실시간 열이력에 따른 유지구간 변경, 저비용 대리모델, 실험 기반의 불확도 연구 | 열모델과 반응모델의 검증을 분리하고 나서 제약 최적화. https://doi.org/10.1016/j.jmapro.2023.01.027 ; https://doi.org/10.1016/j.compositesa.2025.108843 |
| 통계/ML (2025–2026) | 물리+신경망 잔차, 온도별 곡선을 통째로 제외한 보간 검증 | 제품·온도 프로그램 단위 hold-out. 외삽 시 대리모델 신뢰 금지. https://doi.org/10.1007/s42979-025-04070-6 ; https://doi.org/10.3390/polym18212643 |
| 제약산업 연속제조 (2022–2023) | 모델과 실제 품질 관리, 이탈품 구분, 운전 변화에 대한 수명주기 관리 | 측정 이력과 제품 추적·검증 범위를 함께 저장. 의약품 규정 자체를 공장게임의 규제로 적용하지 않음. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products |

[제안] 상태 차원은 필요에 따라 증가시킨다. 실제 제품이 얇고 거의 등온이며, 잔류용매가 없고, 단일 비가역 반응만 지배한다면 기존의 낮은 차원 ODE가 우선이다. 복잡한 PDE나 AI를 무조건 탑재하는 것보다 **추가 상태가 필요한 관측 증거**를 먼저 요구한다.

## 1. (a) 공정 경계와 계측: 다른 산업에서 무엇을 배우는가

### 1.1 공정 경계는 오븐 장치의 입출구가 아니라 물질의 이력

[제안] 한 제품의 코팅/수지 혼합 직후부터 flash-off, 이송·대기, 예열, 본 가열, 후경화, 냉각 및 다음 작업의 검사를 포함한다. 각 단계의 상태가 다음 단계의 초기값이다. 필름이 연속 웹이라면 웹의 추적 구간을 workpiece로 정의하고, 위치 x(t)=x(0)+∫v(t)dt [m], 라인 속도 v [m/s]를 사용한다. 컨베이어 정지 시 위치는 멈추지만 물리시간과 반응은 멈추지 않는다. 열원이나 제품이 변경되는 이벤트에 경계를 나눈다. 근거가 되는 실제 산업 공정 및 추적 관측 사례: https://doi.org/10.1007/s00216-025-05983-0 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products .

Salzmann, Märzinger, Teuchtmann, Ravindran, Kirschnick, Fauster (2024), International Journal of Advanced Manufacturing Technology 132, 5557–5565의 RTM 실험은 혼합·탈기·주입 이후에 경화를 세기 시작하면 초기 진행도가 공간에 따라 다르다는 점을 보여 준다. 예컨대 60°C 금형으로 수지가 들어가는 시간 자체가 수지의 초기 열이력이 된다. 원문 §2.3, §3.1. https://doi.org/10.1007/s00170-024-13671-z .

### 1.2 제품에 필요한 계측 레코드

| 항목 | 입력과 측정법, 분모 | 이웃 분야의 근거와 제한 |
|---|---|---|
| 실제 제품 온도 T_p(t,z) | 제품 부착 열전대, 필요한 경우 막 근접 위치, 심부/표면·가장자리/중앙, IR은 방사율·반사 교정. 시간 s, 온도 K, 위치 m; 오븐 설정 T_air와 별도. 부착 방법, 교정, 샘플링 간격 및 접촉 오차 저장 | 전극 건조의 동시 막온도·중량 관측 및 막 표면 열전대 침투 가능성: https://doi.org/10.1002/ente.202200671 ; 고무의 공간적 과/미가황: https://doi.org/10.1016/j.polymer.2023.126443 |
| 막의 화학 | 재료/배합/로트, 수지·경화제·촉매·용매별 질량분율, 혼합 시간, 반응형/비반응형 성분, 휘발 부산물, DSC 참조 시료의 조성. 질량분율의 분모(전체 습막 또는 초기 고형분)를 명시 | 페놀수지 축합에서 물 생성, 증발과 반응이 중첩됨. https://doi.org/10.1007/s00216-025-05983-0 |
| 시간과 속도 | 라인 입출구 센서·엔코더, t_start/t_end [s], 정지/재가동, 구간별 공기/기재/지그 경계; 금형 충전·이송 및 냉각도 기록 | RTM 주입 중 초기 경화 변화: https://doi.org/10.1007/s00170-024-13671-z ; 생산라인 설정 변화와 후단 관측: https://doi.org/10.1007/s00216-025-05983-0 |
| 습막/건조막 두께 및 면적 | wet h_w, dry h_d [m], 기재·막별 면적 [m²], 코팅 중량 [kg/m²], 필요 시 시간별 레이저 변위. 공간별 편차와 센서 분해능 분리 | 네 가지 두께의 중량·온도 동시 실험: https://doi.org/10.1002/ente.202100013 ; 레이저 기반 두께 측정: https://doi.org/10.1002/ente.202200671 |
| 용매/휘발물 | 질량, dry basis의 잔류량, 가능하면 배기 가스 성분 분석; TGA 질량감소, FTIR-EGA 성분 식별을 조합. 반응 생성수 및 원래 용매를 구분 | PF 적층재의 결합 측정: https://doi.org/10.1007/s00216-025-05983-0 |
| 반응·물성 | DSC 열량 [J/g 참조 배합], 분광 반응기 변화, Tg [K], 고무 토크 [N·m], 가교밀도 [mol/m³], 제품별 잔류용매·rub·접착력·경도 | DSC/분광: https://doi.org/10.1007/s00170-024-13671-z ; 고무 독립 팽윤시험: https://doi.org/10.1007/s00289-024-05292-z |
| 유틸리티와 설정 | 전력 W, 가스 열량 W, 풍량 m³/s, 배기 용매농도 kg/m³, 라인 속도, 구간 설정 및 제품 투입수. 전력·열량 시간적분과 제품 열흡수량을 다른 계정으로 관리 | 배터리 직접 전기전도 가열 사례: https://doi.org/10.1002/ente.202402221 ; 열전달 경계 불확도: https://doi.org/10.1016/j.compositesa.2025.108843 |

[제안] 시간축 join은 제품 ID/웹 구간 좌표, 센서 위치, 지연시간으로 한다. 예컨대 후단 NIR이 중앙을 읽는데 절단 시료의 폭 전체 평균 수지를 비교하면 관측 위치가 불일치한다. 실제 PF 적층재 사례는 이러한 공간 표본 차이를 보고했다. https://doi.org/10.1007/s00216-025-05983-0 (Fig. 8–9).

### 1.3 열이력 자체의 불확도

[확립/유도] 한 구간의 반응속도가 Arrhenius 형태 k=A exp(-E/RT)이면 작은 온도 편차 δT에 대하여

$$
\delta\ln k\simeq \frac{E}{RT^2}\delta T.
$$

E [J/mol], R [J/(mol K)], T와 δT [K], k [s⁻¹], A [s⁻¹]. 예를 들어 아래 §3의 AS4/8552 문헌 E=66.5 kJ/mol, T=383.15 K를 사용할 때 d ln k/dT≈0.0545 K⁻¹(계산 예시). 온도 오차 1 K는 국소 속도에 대략 5.5% 수준의 상대 변화라는 1차 근사이며 최종 경화율의 오차와 동일하지 않다. 이 예에서 사용한 계수: https://doi.org/10.1016/j.compositesb.2024.111597 (Table 1). 고정된 오븐 온도를 제품 온도로 잘못 사용하면 모델 계수를 다시 적합해도 다른 적재량에서 보정이 사라질 수 있으므로 열전달과 화학반응의 오차를 구분한다(설계 제안).

## 2. (b) governing equations — 최근 인접 분야의 축약 방법

### 2.1 공통 열수지와 유틸리티: 입력과 관측의 구별

[확립/유도] 기존 M129를 확장한 1개 제품 노드의 최소 식:

$$
C_p^\ast\dot T_p=G_a(T_a-T_p)+G_f(T_f-T_p)+P_{\rm abs}-A_f\sum_i L_iJ_i+m_r H_{\rm tot}\dot\alpha .
$$

C_p* [J/K]는 기재 포함 제품 유효 열용량, G_a/G_f [W/K]는 공기/지그 유효 열전달 컨덕턴스(필요시 별도 복사 모델), T_a/T_f/T_p [K], P_abs [W]는 제품이 직접 흡수한 순전력, A_f [m²]는 노출 막 면적, L_i [J/kg] 증발잠열, J_i [kg/(m² s)] 외향 증발 플럭스, m_r [kg]는 반응열 기준 배합질량, H_tot [J/kg]은 반응열 양의 크기, α [1]는 DSC 등으로 정의한 화학 변환율. 직접전도 가열이면 전기회로에서 P=VI=I²R_el [W], 전압 V[V], 전류 I[A], 전기저항 R_el[Ω]을 쓰되 이것이 모두 막에 흡수된다는 가정은 하지 않는다. 전력 계측/공정 에너지는 E_util=∫P_meter dt [J], 제품당 kWh=E_util/(3.6×10⁶ N_piece)로 따로 출력한다. N_piece는 실제 처리 제품 수(양품 수라면 다른 분모로 명시).

최근 전극의 전기전도 건조 연구는 열화상·중량측정으로 건조를 평가했다(2025, Energy Technology 13, 2402221, https://doi.org/10.1002/ente.202402221). 복합재 오븐의 열전달계수 분포 추정 및 불확도 분석 사례(2025, Composites Part A 193, 108843): https://doi.org/10.1016/j.compositesa.2025.108843 . [제안] 우선 계측 T_p를 사용해 물질변화 모델만 검증하고, 별도 검증 후 열수지와 결합한다.

공간 해상도: 온도 노드 i마다 C_i dT_i/dt=Σ_j G_ij(T_j−T_i)+Q_i를 쓴다(C_i [J/K], G_ij [W/K], Q_i [W]). 각 노드의 α_i와 s_i를 독립 적분한다. 냉점 α_min 및 열점 T_max, 평균값 Σ_i m_iα_i/Σ_i m_i를 함께 기록한다. 평균 질량 가중치는 반응성 질량 기준을 일치시킨다. thick-composite 및 고무 실증의 전이: https://doi.org/10.1016/j.jmapro.2023.01.027 ; https://doi.org/10.1016/j.polymer.2023.126443 .

### 2.2 배터리 전극의 핵심: 건조율은 반드시 단일 지수감쇠일 필요가 없다

Bryntesen, Kahrom, Lamb, Tolstorebrov, Burheim (2023), Batteries 9(2), 96은 NMP 양을 건조 고형분 기준으로 기록하고 일정속도 구간과 후기 감속 구간을 구분했다. Kumberg 등(2021), Energy Technology 9, 2100013은 두꺼운 전극에서 이동 건조전선을 도입했다. https://doi.org/10.3390/batteries9020096 ; https://doi.org/10.1002/ente.202100013 .

[제안/유도] 재료마다 초기 불변 기준질량 m_ref [kg]을 저장하고 용매종 i의 s_i=m_i/m_ref [kg/kg_ref]를 사용한다. 고형분이 일정한 전극이면 m_ref=m_dry. 축합반응 등으로 고형분이 변할 때는 별도 고형분 상태 m_s를 사용하고 분모를 매 시점 바꾸지 않는다. 반응 부산물의 생성이 없고 단일 용매라면 최소 구간별 모델은

$$
J(s,T,u)=
\begin{cases}
J_c(T,u),&s>s_c,\\
J_c(T,u)\left[\frac{s-s_{\rm eq}}{s_c-s_{\rm eq}}\right]^p,&s_{\rm eq}<s\le s_c,\\
0,&s\le s_{\rm eq},
\end{cases}\qquad
\dot s=-\frac{A_f}{m_{\rm ref}}J.
$$

J_c [kg/(m² s)]는 일정속도 구간의 건조 플럭스, u는 풍속·습도 등의 경계 입력, s_c/s_eq [kg/kg_ref]는 임계/평형 잔류량, p>0 무차원. s_c>s_eq 조건 및 단방향 증발 가정. 이 식은 최근 전극의 관찰된 체제 구분을 옮긴 축약 후보이지 그 논문의 보편 회귀식이 아니다. J_c는 기체측 전달 k_g(c_g^*−c_∞) [kg/(m² s)]에서 추정 가능하며 k_g [m/s], 농도 [kg/m³]. s_eq보다 아래에서 흡습이 가능하면 별도 역방향 질량전달을 모델링한다.

p=1의 정확 시간 갱신: b=A_f J_c/m_ref [s⁻¹로 표현되는 kg/kg_ref/s], 초기 s_0>s_c이면 임계 도달 t_cross=(s_0−s_c)/b [s]. Δt≤t_cross인 경우 s_1=s_0−bΔt. 나머지 시간 Δt'의 후기식은

$$
s_1=s_{\rm eq}+(s_c-s_{\rm eq})\exp[-b\Delta t'/(s_c-s_{\rm eq})].
$$

처음부터 후기 구간이면 s_c−s_eq 대신 초기 잔량 s_0−s_eq를 지수 앞에 쓴다. b=0이면 순증발 없음. 경계 변동 시 구간을 다시 나누어 계산한다. 질량을 음수로 잘라 오류를 숨기지 않는다. 근거 및 적용 조건: https://doi.org/10.3390/batteries9020096 ; https://doi.org/10.1002/ente.202100013 .

[한계] 고온 빠른 증발, 내부 공극의 빈 영역, 막 수축, 스킨, 농도 의존 확산이 발생하면 s_c 하나 또는 고정 p는 충분하지 않다. 전극에서 쓰는 이동전선 모델을 도료에 그대로 적용하기보다는 실제 단면 및 질량 곡선이 이를 지지할 때 2노드/1D 확산으로 전환한다. 예를 들어 바인더 이동 위험의 무차원 스크리닝 지표는 Pe=v_f h/D_b, v_f [m/s]는 특성 후퇴 속도, h [m]는 특성 길이, D_b [m²/s]는 바인더 확산계수이다. 이 Pe 정의는 시간척도 비율의 유도이며 각 논문의 Pe 길이·속도 정의와 맞춰야 한다. Pe 임계값 및 실제 도막에서 동일한 현상의 보편 계수: not found. 배터리의 자료: https://doi.org/10.3390/batteries9020096 ; https://doi.org/10.1002/ente.202200671 .

### 2.3 페놀수지 적층재의 핵심: 증발 질량은 원래 용매만이 아니다

Zimmerleiter, Kovacevic, Leitner, Wimberger, Lager, Friedl, Pleschutznig, Barz, Brandstetter (2025), Analytical and Bioanalytical Chemistry 417, 5715–5729는 resol phenol–formaldehyde 수지의 축합 과정과 휘발 성분을 TGA, DSC, FTIR-EGA 및 NIR로 관찰하였다. 축합이 물을 생성하므로 전체 질량 변화와 α를 단순 일대일 대응시킬 수 없다. https://doi.org/10.1007/s00216-025-05983-0 .

[확립/수지식 유도] 닫힌 고체/막 반응에서 휘발성 반응생성물이 생기는 경우:

$$
\dot m_i = m_r y_i\dot\alpha-A_fJ_i,\qquad
\dot m_s=-m_r\sum_i y_i\dot\alpha,\qquad
\frac{d}{dt}(m_s+\sum_i m_i)=-A_f\sum_i J_i.
$$

m_i [kg]는 막 안의 휘발성 성분 i, m_s [kg]는 나머지 고체/비휘발 반응상, m_r [kg]은 고정 참조 반응 배합질량, y_i [kg 생성물/kg 참조 배합/단위 α]는 유효 생성수율. J_i [kg/(m² s)], A_f [m²]. y_i≥0이면 생성물 유입이며, 기체상으로 바로 발생하는 경우에는 경계 플럭스와 발생원 정의를 별도로 맞춘다. 위 식은 질량보존 유도이고 화학양론이 복잡하면 y_i(α,T,chemistry) 또는 개별 반응속도 벡터로 대체한다. 산소 흡수·열분해·외부 유입 등이 있으면 별도 항을 추가한다. 실제 PF 및 우리 도막의 독립 y_i 값/공분산: not found.

[제안] TGA-only 동정에서 s_i, α 및 y_i를 동시에 자유 적합하지 않는다. TGA 질량+DSC 열량+가스종 분석, 또는 수분/용매 종별 화학분석을 조합한다. 이로써 단순 건조형 제품에서는 반응 항을 끄고, 가교만 하는 무용제 배합에서는 휘발물 확인 후 질량전달 항을 끈다. 근거: https://doi.org/10.1007/s00216-025-05983-0 .

### 2.4 화학 경화 ODE와 재료별 고도화

[확립/관행] DSC의 잔류반응열 H_res, 미반응 동일 배합의 총반응열 H_tot(모두 동일 질량 기준 J/g)로 α_DSC=1−H_res/H_tot를 정의할 수 있다. 표준 공개 범위: ISO 11357-5:2025 https://www.iso.org/standard/88107.html ; ASTM E2160-23 https://store.astm.org/e2160-23.html . 반응열과 용매증발 흡열이 중첩되는 재료는 별도 기준선 및 반응열 분리를 검증해야 한다. PF 실험: https://doi.org/10.1007/s00216-025-05983-0 .

기본 화학 반응 후보는 기존 보고서의 Arrhenius+반응차수 모델이다. 다만 2024년 복합재 대리모델의 검증 대상인 AS4/8552에는 확산 억제형 반응식이 사용된다.

$$
\dot\alpha=\frac{A\exp(-E/RT)\alpha^m(1-\alpha)^n}{1+\exp[C(\alpha-\alpha_{c0}-\alpha_{cT}T)]}.
$$

α [1], t [s], A [s⁻¹], E [J/mol], R [J/(mol K)], T [K], m,n,C,α_c0 [1], α_cT [K⁻¹]. m>0이고 α=0이면 속도 0이 되는 식이므로 초기 α의 정의/실측 또는 적절한 개시항을 반드시 결정해야 한다. 임의의 작은 초기값을 제품 실측값처럼 기록하지 않는다. Ramezankhani, Milani (2024), Composites Part B: Engineering 283, 111597, Eq. 14, Table 1: https://doi.org/10.1016/j.compositesb.2024.111597 . 원 논문에서 재인용한 기존 실험 계수로, 이 논문 자체의 신규 DSC 독립측정이 아니다.

[제안] 적응적 시간적분은 0≤α≤1의 물리 범위를 지키면서 온도/상태 변화에 따라 내부 step을 세분화하고, 구간별 온도/풍속/정지를 정확히 반영한다. 하나의 총 열량만으로 대체하려면 분리형 kinetics가 확인되어야 한다. 위 식처럼 억제항이 α와 T의 결합함수라면 보편적 시간-온도 환산은 성립하지 않는다(식에서 유도). 반례로 냉각 시 확산 억제가 강해질 수 있으며, 실제 영향량은 재료별 실험으로 판정한다.

### 2.5 고무에서 가져올 역전/손상 상태 — α를 품질과 동일시하지 말 것

Pianese, G. Milani, F. Milani (2024), Polymer Testing 131, 108339는 NR/EPDM의 가황에서 유도 및 역전을 모형화하였다. Chen 등(2023), Polymer 287, 126443은 두꺼운 구형 고무의 비등온 검증을 보고했다. Pöschl, Sathi, Stoček (2024), Polymer Bulletin 81, 12521–12541은 팽윤으로 추정한 가교밀도와 토크가 후기 재상승할 수 있음을 보였다. https://doi.org/10.1016/j.polymertesting.2024.108339 ; https://doi.org/10.1016/j.polymer.2023.126443 ; https://doi.org/10.1007/s00289-024-05292-z .

[제안] 화학 반응진행 α와 기능적 네트워크 지표 x를 구분한다. 유도기와 후기 역전이 검증된 배합에만 아래와 같은 축약 후보를 켠다.

$$
\dot z=k_{\rm ind}(T)(1-z),\quad
\dot x=k_f(T)g(z)(1-x)-k_r(T)x .
$$

z [1]는 활성화/유도 상태, g(z) [1]는 검증된 활성화 함수(예 g=z), x [1]는 지정 참조 네트워크 대비 유효 연결성으로 α_DSC와 다른 변수, k_ind,k_f,k_r [s⁻¹]는 각 Arrhenius형 또는 검증된 속도계수. 상수 T와 g에서 a=k_f g, b=k_r이면

$$
x_{\rm eq}=\frac{a}{a+b},\qquad
x(t+\Delta t)=x_{\rm eq}+[x(t)-x_{\rm eq}]\exp[-(a+b)\Delta t].
$$

a+b=0이면 x 불변. 냉각이나 재가열 후에도 z,x를 유지한다. 일정 계수에서 단조로운 평형 접근만 표현하므로 같은 온도에서 상승→하락→재상승하는 데이터는 이 두 상태만으로 충분하다고 보장되지 않는다. 반응망/교환 가능한 가교종 등 추가 상태가 필요할 수 있다. 이 ODE는 독자적 설계 제안이지 위 논문 계수식의 복제가 아니다. 해당 도료/접착제의 k_r 및 g 측정계수 not found; 확인 전에는 손상 모델을 비활성화 또는 위험 플래그로만 사용.

관측 예: 등온 curemeter 시험의 토크 M(t)[N·m]로 x_M=(M(t)−M_min)/(M_max−M_min)를 정의할 수 있다(두 기준값이 같으면 정의 불가). 이는 기기·배합·주파수·온도 의존 대리지표이며 직접 가교밀도가 아니다. 역전 후 x_M가 감소하는 것을 잘라서 없애지 않는다. ASTM D5289-19a(2026)의 공개 범위에는 서로 다른 curemeter 설계 간의 상관관계를 배합 및 시험조건별로 확인해야 한다는 주의가 있다. https://store.astm.org/d5289-19ar26.html . 독립 네트워크 관측은 팽윤시험에서 추정한 mol/m³의 가교밀도 등이다. https://doi.org/10.1007/s00289-024-05292-z .

### 2.6 표준/지침의 역할 (기존 도료 표준에 대한 추가분)

| 분야 | 출처 | 전이할 요구/제한 |
|---|---|---|
| 열경화 DSC | ISO 11357-5:2025, ASTM E2160-23, https://www.iso.org/standard/88107.html ; https://store.astm.org/e2160-23.html | 공통 관측량의 정의에 사용. 재료의 허용온도나 필름 합격기준을 정해 주지 않음 |
| 용매 문지름 | ASTM D5402, https://store.astm.org/standards/d5402 | 실제 제품별 용매·횟수·종점과 검열 상태를 기록. α의 직접 측정 아님 |
| 고무 curemeter | ASTM D5289-19a(2026), https://store.astm.org/d5289-19ar26.html | 온도·토크 곡선의 시험법과 기기 간 상관관리. 도료 MEK와 동등하지 않음 |
| 제약 연속제조 | ICH Q13, FDA 최종 가이드 2023년 3월, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products | 이탈품 분리·공정모델의 수명주기 관리라는 구조만 차용. 이 공장의 법적 의무 아님 |
| 계측불확도 | JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E | 실측·예측 비교의 불확도 결합 원리. 개별 센서 교정 성적서와 원시 오차는 별도 확보 |

## 3. (c) 최근 문헌의 수치·계수, 실험 조건 및 운영 창

### 3.1 전극 건조: 조건별 질량전달 계수를 먼저 검증

Bryntesen 등(2023)의 공개 Table 5 중 아래 수치는 NMC111/CB/PVDF 고형분 질량비 85:10:5, NMP 슬러리, 알루미늄 집전체 15 μm, 도포 갭 200 μm의 실험실 장비에 해당한다. 기준 질량은 건조 전극 고형분, 면적은 상부 평면. 표의 ±는 논문의 변동 표시이지 장비의 교정 불확도나 모든 제품의 신뢰구간이 아니다. https://doi.org/10.3390/batteries9020096 (Materials and Methods, Fig. 4, Table 5).

| 공기온도 [°C] | 속도 [m/s] | J_c [10⁻⁴ kg_NMP/(m² s)] | s_c [kg_NMP/kg_dry] |
|---:|---:|---:|---:|
| 50 | 0.5 | 0.39 ± 0.07 | 0.27 ± 0.02 |
| 100 | 0.5 | 1.55 ± 0.18 | 0.37 ± 0.02 |
| 50 | 1.0 | 0.70 ± 0.27 | 0.27 ± 0.02 |
| 100 | 1.0 | 2.93 ± 0.76 | 0.51 ± 0.04 |

출처(전체 표): https://www.mdpi.com/2313-0105/9/2/96 . [문헌 실증] J_c와 임계 잔량은 같은 재료에서도 운전조건에 의존한다. 이 실험의 높은 건조속도 조건에서 균열·바인더 이동이 증가했다. 최종 잔류용매 하나만 목표로 삼아 속도를 최대화하는 것은 품질 변화가 생기는 공정에 부적합하다. [한계] 논문은 낮은 풍속 및 비교적 얇은 전극에서 수행되었고, 실제 도장 오븐의 k_g 및 D는 not found.

Kumberg, Baunach, Eser, Altvater, Scharfer, Schabel(2021) Table 3에는 네 건조막 두께 83±5, 176±13, 220±1, 299±16 μm 및 건조 면적질량 72±5, 160±12, 201±1, 278±10 g/m²가 제시된다. 같은 논문의 Table 2에서 중량 실험 건조기 80°C, 가열판 50°C, 현미경 실험 86°C와 열전달계수 36 W/(m² K)가 제시된다. latter 값은 별도 유리 기재 현미경 구성의 값이고 중량실험에 복사하지 않는다. Fig. 4는 막온도와 잔류용매 곡선이다. 주의: 2021년 Fig. 7/10 정오표가 있으므로 수정 버전을 사용한다. https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1002/ente.202100549 ; https://publikationen.bibliothek.kit.edu/1000131339 .

Zihrul, Wolf, Kwade (2023), Energy Technology 11, 2200671: 수계 흑연 음극의 설정 40–80°C에서 초기 두께감소율은 0.16→2.5 μm/s로 보고되었다(§2.2 Fig. 4). 70°C 가열 사례에서 막온도는 초기 증발냉각으로 약 65°C에 머물다가 후기 약 68°C로 올라갔다(Fig. 2). 즉 설정 온도가 아니라 막온도와 증발률을 같이 읽는 것이 유용하다. 저용매 영역(w<0.1)에서는 시료 긁어내기 채취 방법의 한계도 보고된다. https://doi.org/10.1002/ente.202200671 . w는 습막 기준 질량분율이며 건조 기준 s로 변환하면 s=w/(1−w). 우리 도막에서 같은 감소율/온도 경계: not found.

### 3.2 복합재 반응계수의 사용 예와 한계

| 항목 | 값 | 단위 |
|---|---:|---|
| AS4/8552 활성화에너지 E | 66.5 | kJ/mol |
| A | 1.53×10⁵ | s⁻¹ |
| m / n | 0.813 / 2.74 | 1 |
| C / α_c0 | 43.1 / −1.684 | 1 |
| α_cT | 5.475×10⁻³ | K⁻¹ |
| 두께방향 k / 비열 c_p / 밀도 ρ | 0.63 / 1080.2252 / 1581.26 | W/(m K) / J/(kg K) / kg/m³ |

출처: Ramezankhani & Milani (2024), Composites Part B 283, 111597, Table 1, https://doi.org/10.1016/j.compositesb.2024.111597 . 문헌 모델의 입력 파라미터이며 원 시험의 교정공분산/독립 반복수는 이번 조사에서 not found. 연구 계산 조건은 AS4/8552 두께 3 cm, 가열램프 2°C/min, 110°C 및 180°C 두 유지구간(§4, Table 2). 이는 수치 대리모델 시험조건이고 일반 도막의 검증 운영창이 아니다.

다른 수지의 비교: Anagwu & Skordos (2023), Polymer 288, 126427, DGEBA/4-APDS vitrimer. 등온 DSC 140–200°C, 여러 승온 프로그램의 반응을 분석하였다. 문헌 Fig. 2의 등온 최대 반응속도는 140°C에서 5.7×10⁻⁴ s⁻¹, 190°C에서 2.9×10⁻³ s⁻¹ 수준으로 보고됨. 이는 순간 최대 관측률이지 Arrhenius k 그 자체가 아니다. 보고된 평균 반응속도 상대오차 5.2%, 경화율 상대오차 3%는 그 연구에서 사용한 자료 및 지표의 결과이지 독립 신규 재료 검증이 아니다. https://doi.org/10.1016/j.polymer.2023.126427 ; 데이터 DOI https://doi.org/10.17862/cranfield.rd.22890563 . 데이터 파일 다운로드 직접 검증 실패, 공개 레코드 링크의 존재와 실제 바이트 확보를 구별한다.

[한계] 두 수지 계수의 min/max를 하나의 범용 범위로 합치지 않는다. 각 계수는 같은 온도 단위와 한 모델 구조·한 화학계에 묶여 있다. m,n,E,A를 서로 다른 문헌에서 조합하는 것은 금지할 것을 권고한다. 실제 배터리 바인더/금속 도료/접착제별 계수 범위는 not found.

### 3.3 반응계수를 넘어서는 물성 상태: 고무의 실제 역전 수치

Pöschl 등 (2024)의 Fig. 7b에서는 NR-S 가교밀도가 150°C·21 min에서 8.59×10⁻⁵ mol/cm³(85.9 mol/m³), 160°C·10 min에서 7.87×10⁻⁵ mol/cm³(78.7 mol/m³)로 보고되었다. 190°C에서 1.5 min의 5.84×10⁻⁵ mol/cm³(58.4 mol/m³)가 14 min에 1.89×10⁻⁵ mol/cm³(18.9 mol/m³)로 줄었다. 더 오래 가열한 시료에서 일부 재형성도 나타났다. 변환은 1 mol/cm³=10⁶ mol/m³. 시료는 별도 압축 성형 후 팽윤을 이용하여 가교밀도를 계산한 것이다. 실제 제품의 내부 열전대 이력과 동일한 것이 아니다. 연구자들은 후기 네트워크 재형성에 대한 가능한 메커니즘을 제시했지만 이를 모든 고무나 도료에 적용할 수는 없다. https://doi.org/10.1007/s00289-024-05292-z .

[제안] 일정 α 임계값을 통과하면 품질이 영구히 좋아진다는 규칙을 일반 제조 라인에 사용하지 않는다. 이 사례는 같은 배합에서도 유지시간 증가가 가교망의 유효 물성을 감소시킬 수 있다는 구체적 반례다. 고무의 특정 가황 온도를 일반 액상 도료의 과경화 경계로 사용하는 것은 부적절하다.

### 3.4 적층재에서 실제로 관측한 반응 경계

PF 연구의 Fig. 3: N₂ 50 mL/min, 5 K/min 승온, 대략 30–250°C 실험에서 두 질량곡선 기울기의 전이로 얻은 온도가 95±1°C, 147±1°C였다. 이는 해당 실험에서 정의한 경계(표본 간 표준편차에 기반한 오차 표시)이지 온도센서 교정 불확도도, 모든 시간-온도 프로그램의 고정 gate도 아니다. 동일 공정의 산업 건조기에서 최대 설정 250°C가 언급되지만 제품 온도 전체 이력은 아니다. https://doi.org/10.1007/s00216-025-05983-0 .

### 3.5 운영 창을 무효화하는 조건과 모델 전환

| 조건 | 판정할 관측 | 대응 | 출처 |
|---|---|---|---|
| 일정속도→감속의 구조적 전환 | 중량곡선 기울기, 온도 상승, 두께/공극 | piecewise 또는 이동전선/다노드 | https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1002/ente.202200671 |
| 생성수/용매의 중첩 | TGA+DSC+EGA | 생성수율/별도 반응식 필요 | https://doi.org/10.1007/s00216-025-05983-0 |
| 자기촉매/확산 억제 | 등온 및 승온 DSC, 후기 plateau | α-T 연성 kinetics; 표준 α=0 초기조건 점검 | https://doi.org/10.1016/j.compositesb.2024.111597 ; https://doi.org/10.3390/polym18212643 |
| 온도/경화의 공간편차 | 표면-중심 측정, 제품별 다점 온도 | 냉점·열점 개별 제약, 열노드 추가 | https://doi.org/10.1016/j.polymer.2023.126443 |
| 과경화 또는 역전 | 토크/팽윤 및 물성의 감소 | 네트워크/손상 별도 상태; 제품별 실험 | https://doi.org/10.1007/s00289-024-05292-z |
| 센서 응답 포화/환경 민감성 | DEA·NIR vs 기준 DSC | 센서 관측 유효범위 지정, 보조 측정 | https://doi.org/10.1002/pen.25691 ; https://doi.org/10.1007/s00170-024-13671-z |
| 배합·설비·범위 변경 | 새로운 로트, 외삽 위치, held-out 오차 | unqualified/out_of_domain, 재교정 | https://doi.org/10.1007/s42979-025-04070-6 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products |

특정 재료의 실험조건을 벗어나도 사용 가능한 최대 온도, 최대 막두께, 허용 풍속, 개별 계수의 신뢰구간을 일괄 제시할 공개 근거: not found. 위 표는 전환 후보를 만드는 근거이며 경계의 수치는 신규 대상에 맞추어 확인해야 한다.

## 4. (d) 공개 자료와 원시 데이터 위치, 실제 계측/불확도

아래는 기존 보고서에 포함되지 않은 연구를 중심으로 선별했다. 그림으로 읽을 수 있는 데이터, 보충표, 다운로드 가능한 것으로 선언된 저장소, 비공개 원자료를 구분한다. 이번 조사는 웹으로 확인한 표·본문을 정리했으며 그림의 픽셀을 숫자로 읽거나 파일 전체를 내려받아 검산하지 않았다.

| 연구(저자/연도/저널) | 공개 관측 및 위치 | 온도의 성격 / 불확도 및 원시자료 상태 |
|---|---|---|
| Kumberg et al. (2021), Energy Technology 9, 2100013 | Table 2–3, Fig. 4: 4개 두께의 막온도 시계열 및 용매량 곡선, 반복 실험. Fig. 7/10 정오표 별도 | 실험 막/기재 온도 기록. 두께 변동 공개. 열전대 교정 및 전체 시계열 CSV not found. https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1002/ente.202100549 |
| Zihrul, Wolf, Kwade (2023), Energy Technology 11, 2200671 | Fig. 2: 70°C 조건에서 film temperature와 수분/용매함량, Fig. 4: 수축률·시간 | 직접 막 근접 열전대, 접촉/침투 가능성 명시. 상세 계측 불확도 not found; 데이터 요청 가능, 즉시 공개 CSV not found. https://doi.org/10.1002/ente.202200671 |
| Bryntesen et al. (2023), Batteries 9, 96 | Fig. 4, Table 5: 질량, J_c, s_c 및 균열 통계; Table 6 성분 분포 | 제어 공기온도/풍속과 질량감소. 실제 제품 온도 전체 짝 데이터 not found; 중량계 모델 Mettler PM1200 및 T형 열전대 표기, 교정불확도 not found. https://doi.org/10.3390/batteries9020096 |
| Anagwu & Skordos (2023), Polymer 288, 126427 | Fig. 2, 데이터 DOI 10.17862/cranfield.rd.22890563: 경화·Tg·점도·응력완화 | DSC 소시편 온도/시간이지 실제 오븐 완성품 온도가 아님. 저장소 DOI 확인, 원시 파일 바이트/교정 성적서 not found. https://doi.org/10.1016/j.polymer.2023.126427 ; https://doi.org/10.17862/cranfield.rd.22890563 |
| Salzmann et al. (2024), IJAMT 132, 5557–5565 | Fig. 2의 DSC 경화도, §2.5–2.7 NIR 기준 및 PLS, 결과 절 | 60°C 금형, DSC1 장비, 시편 10±1 mg. 금형 기준온도와 DSC 기준 곡선이 연결되나 같은 제품의 독립 온도-DSC 전체 시계열 아님. 온도계 교정·원시파일 not found. https://doi.org/10.1007/s00170-024-13671-z |
| Pöschl et al. (2024), Polymer Bulletin 81, 12521–12541 | Fig. 2–3 curemeter curves, Fig. 7 토크 및 팽윤 가교밀도 | 명목 등온 성형/시험온도, 가교밀도 독립 분석. 원시 온도센서·토크 CSV와 장비 불확도 not found. https://doi.org/10.1007/s00289-024-05292-z |
| Zimmerleiter et al. (2025), Anal. Bioanal. Chem. 417, 5715–5729 | Fig. 3 TGA/DSC–sample temperature, Fig. 8–9 산업라인 NIR 및 실험실 기준, 보충 Table S1의 11개 레퍼런스 측정 | Fig. 3은 실험실 시편 온도. NIR 후단 시료 온도 32±2°C, 제품 전체 오븐 이력 not found. 공개 보충표 위치 확인; 전체 18,500 스펙트럼은 요청 자료. https://doi.org/10.1007/s00216-025-05983-0 |
| Yang et al. (2026), Polymers 18(21), 2643 | Fig. 1–5 FBG와 E-51 DSC 및 모델, 공개 별도 풍력 DSC 데이터(기존 M129와 중복 데이터, 새 검증은 독립) | E-51 데이터 요청 방식, 완전한 70°C 시험곡선 제외 검증. 원시 제품 온도 시계열 및 교정 불확도 직접 확인 not found. https://doi.org/10.3390/polym18212643 ; https://doi.org/10.5281/zenodo.8113838 |

추가 독립 DSC 후보: 2025년 말 온라인 발표된 epoxy/anhydride vitrimer 연구(Journal of Applied Polymer Science 143, e70027, https://doi.org/10.1002/app.70027)는 DGEBA/MHHPA/TEOA 배합의 경화 및 유변을 연구했다. 대응 데이터 레코드 후보는 https://figshare.com/articles/dataset/Dataset_supporting_Cure_kinetics_and_chemorheological_modelling_of_a_transesterification-based_epoxy_anhydride_vitrimer/29053802/1 이며 데이터 검색 인덱스에는 Cure-kinetics-dataset.xlsx 및 온도/경화도/반응률 시트가 안내된다. 이번 조사에서는 저장소 직접 접근이 실패하여 파일의 실제 열 이름, raw data 여부, 저자·해시 및 개별 계측불확도는 not found; 검증 완료 자료로 승격하지 않는다.

**요청된 직접적인 짝 데이터의 한계:** 2021–2026년 새 근거 중 용제형 금속 도료 한 제품의 전체 다단 제품온도 곡선 + 잔류 용매 + DSC + MEK double rub + 센서 교정불확도를 동일 ID로 제공하는 공개 원시 자료는 not found. 기존 M129의 PMT/rub 특허·코일 연구는 별도 직접 근거이나 여기서는 반복하지 않는다. 이번 새 자료는 부분 검증과 구조 개선을 지원하며 도료 정확도 인정의 대체물이 아니다.

## 5. 최근 2021–2026년 동향: 관측모델, 통계, ML 및 운영연구

### 5.1 센서로 물리 상태를 관측할 때

[문헌 실증] 2021년 Polymer Engineering & Science, DOI 10.1002/pen.25691의 유리섬유 강화 에폭시 몰딩 연구는 DEA 응답이 온도 및 측정주파수에 의존하고 해당 배합에서 약 80% 미만 가교 영역에 주로 민감하다고 보고했다. 후기 가교를 판정하는 단독 센서로 일반화하면 안 된다. https://doi.org/10.1002/pen.25691 .

[문헌 실증] Salzmann 등(2024)의 RTM NIR 연구는 12회 성형시험 학습, 2회 시험 검증 및 trial 단위 교차검증을 적용했다. 최선 모델의 R²_prediction=0.980, RMSEP=4.4%로 보고되었다. 관측 목표는 DSC 참조에 대응한 α이며, 성형 시험 간 스펙트럼 차이 및 초기 경화차를 다뤘다. https://doi.org/10.1007/s00170-024-13671-z . 4.4%를 우리 제품의 허용오차로 자동 채택하지 않는다.

[문헌 실증] Zimmerleiter 등(2025)은 PF 라인 NIR 자료 18,500개에 대하여 11개의 기준시료를 사용하고 기준시료에 대응한 스펙트럼 블록을 단위로 제외하여 교차검증했다. RMSECV는 휘발분 약 0.44 wt%와 resin flow 약 0.19 wt%였다. Fig. 8의 오차 막대는 연속 50개 스펙트럼 예측의 표준편차이며 독립 제품 50개의 불확도와 다르다. Fig. 9의 제품별 관리범위는 휘발분 6.2–6.8 wt%, resin flow 0.6–1.0 wt%; 해당 공장의 사양 사례다. https://doi.org/10.1007/s00216-025-05983-0 .

[제안] 모델에 관측식을 명시한다.

$$
x_{j+1}=F_{\theta}(x_j,u_j,\Delta t),\quad
y_j=H_{\phi}(x_j,u_j,\ell_j)+\epsilon_j .
$$

x는 T,s,α 등 물리상태, u는 설정 및 환경, ℓ은 계측 위치·센서 종류·주파수 등의 메타데이터, y는 DSC/중량/NIR/토크/품질 관측 벡터(각 성분의 단위 별도), ε는 관측 오차, θ는 물리 계수, φ는 관측 보정 계수. φ를 θ와 분리하고 관측모델의 적용 범위도 별도 등록한다. PLS 예측 ŷ=b₀+Bᵀz_spec에서 전처리된 스펙트럼 특징 z_spec는 측정법 의존, B는 관측량 단위에 맞는 회귀계수, b₀는 절편이다. 실제 코드에서 위 수식은 모델 계약 예시이며 PLS의 전체 잠재변수 학습 알고리즘을 생략한 표현이다.

### 5.2 2025년 하이브리드 ML — 평균 개선과 후기 실패를 함께 봐야 함

Sells & Zhang (2025), SN Computer Science 6, 517은 물리 기반 경화 모델과 신경망 잔차 모델을 병렬 또는 직·병렬 결합했다. 보고된 SAE 기준으로 결합 모델은 신경망 단독 대비 7.7%, 물리 모델 대비 17.1% 개선되었다. 하지만 검증 배치 A12와 A14(학습 경계 및 범위 밖)에서는 세 모델 모두 큰 오차가 발생했고 A2의 후기 경화는 하이브리드 우위가 없었다. Fig. 9–15, Tables 2–3. https://doi.org/10.1007/s42979-025-04070-6 .

[제안] 전이 방법은 y_hat=H(x_phys)+r_φ(x_phys,u) 또는 제한된 속도 잔차다. 관측 잔차 보정은 물질 보존이나 반응식 자체를 변경하지 않는다는 장점이 있다. 물리상태에 잔차를 넣으려면 α 범위, 질량/열수지 및 허용된 단조성(역전 가능한 물성은 제외)을 검사해야 한다. 비물리적 출력 clipping만으로 검증하지 않는다. 신경망 학습 데이터가 작거나 완전한 프로그램을 제외했을 때 오류가 큰 경우 물리 ODE 우선.

### 5.3 2026년 새 통계 방법 — 온도 곡선 hold-out과 저차원 속도표

Chao Yang, Jinxin Huang, Xiaolong Xing, Yueming Zhou, Bin Yang 등 (2026-10-25), Polymers 18(21), 2643, DOI 10.3390/polym18212643. Dual Kriging으로 등온 DSC 기록 7,200개를 187개 지점으로 압축하였고, 별도 수지 자료의 70°C 곡선을 모두 제외한 보간시험에서 peak-normalized 반응률 RMSE 1.11%, 겉보기 α RMSE 0.00271을 보고하였다. 5개 내부 온도를 번갈아 제외한 오류는 1.11–5.58%였다. 한편 E-51 다단 경화 열·변형 계산에서 물리식과 데이터식 모두 관측 온도 정점과 후기 수축을 과소예측했다. 저온 일부는 보조 Kamal–Sourour 데이터였고 E-51 실험 원시자료는 요청 방식이다. https://doi.org/10.3390/polym18212643 ; https://pubmed.ncbi.nlm.nih.gov/43029931/ . 기존 M129의 Zenodo 풍력 수지 자료를 다시 쓰는 부분은 독립 실험의 추가가 아니라 새 보간 검증의 증거이다.

[제안] 표 기반 대리모델 r(T,α) [s⁻¹]를 공통 엔진에 등록할 수 있다. 단순 bilinear 형태 예:

$$
\hat r(T,\alpha)=\sum_{a=0}^1\sum_{b=0}^1 w_{ab}r(T_{i+a},\alpha_{j+b}),\quad
w_{ab}\ge0,\ \sum w_{ab}=1.
$$

가중치는 T와 α의 양끝 격자 사이의 선형 비율이다. T[K], α[1], 표의 r≥0은 비가역 가교에만 적용. 등온 데이터의 α 표준화, plateau에서 비단조/중복 값 처리 및 기준열 정의를 잠근 후 보간한다. 이 방법은 Dual Kriging 자체가 아니라 저차원 구현 후보이다. 곡선에서 무작위 시간점만 숨기면 이웃 시점이 너무 유사할 수 있으므로 전 온도곡선·전 프로그램 제외 검증을 우선한다. 온도 노드를 늘릴지 시간 샘플을 늘릴지 결정할 때 이 사례를 참고하되 다른 배합에서도 같은 결과를 보장하지 않는다.

### 5.4 2023–2026년 제어/OR: 제약을 명시한 재계획

Tifkitsis, Winistoerfer, Skordos (2023), Journal of Manufacturing Processes 87, 221–230은 두꺼운 복합재의 열이력 실측을 이용해 유지구간을 조절하는 온라인 제어를 연구하였고 FE 온도 검증에서 평균 절대오차 약 1.8°C를 보고했다. https://doi.org/10.1016/j.jmapro.2023.01.027 . 전체 논문 열람 제한으로 모든 시험 파라미터/실측 반응률 불확도 not found.

Tang, He, Hui, Xu, Yang, Liu, Zhang (2025), Journal of Manufacturing Processes 138, 90–99는 LSTM 기반 복합재 autoclave 경화 최적화를 연구하고 T-stiffened panel을 통한 열화학 모델 검증을 설명한다. https://doi.org/10.1016/j.jmapro.2025.01.072 . 이는 도료 데이터가 아니며 접근 가능한 초록 이외의 세부 정확도는 not found.

Liang, Hu, Yao (2026-10-20), Composites Science and Technology, 111821은 scarf repair에서 센서–대리모델–최적화–설정 재전송을 결합한 개념실증을 보고했다. 기준 1회와 최적화 4회라는 소규모 실험이다. https://doi.org/10.1016/j.compscitech.2026.111821 . 일반 생산량·에너지 개선율로 확대 해석하지 않는다.

[제안] 엔진의 경화 setpoint 탐색은 MPC 구조를 차용한다. u=(T_air, fan, conveyor speed, dwell ...)를 제어변수로 두고,

$$
\min_{u_{0:H-1}}\sum_{j=0}^{H-1}
\big[c_E P_j\Delta t_j+c_t\Delta t_j+c_{\rm move}\|u_j-u_{j-1}\|_W^2\big]
$$

subject to

$$
x_{j+1}=F_\theta(x_j,u_j,\Delta t_j),\quad
\alpha_{\min,H}\ge\alpha_{\rm req},\quad
s_{\max,H}\le s_{\rm req},\quad
\max_{j,i}T_{p,i,j}\le T_{\rm lim},\quad u_j\in\mathcal U_{\rm qualified}.
$$

H는 계획 스텝수, P_j [W], c_E [비용/J], c_t [비용/s], c_move [비용] 및 W는 설정값을 무차원화하는 가중치, Δt_j [s]. α_req, s_req, T_lim은 배합별 제품/설비 요구조건. 필요 시 x_network,min≥x_req 또는 품질위험 한계를 추가한다. 아직 제공되지 않은 이 수치들은 not found이며 절대로 문헌의 다른 재료 값으로 채우지 않는다. 측정 입력이 도착할 때마다 상태를 다시 추정해 남은 일정을 계획하되 오프라인 경로 계산으로 먼저 검증한다. 설비 및 안전 제약은 모델의 최적화 범위보다 우선이다.

### 5.5 PINN과 베이지안 불확도의 우선순위

Ramezankhani & Milani (2024), Composites Part B 283, 111597는 긴 시간구간 PINN의 난점을 작은 시간구간과 전이학습으로 처리하고 계산비용 개선을 사례로 보고했다. https://doi.org/10.1016/j.compositesb.2024.111597 . FE/기존 속도 모델에 의존한 대리모델 시험은 실제 화학반응 정확도와 별개이다. 공통 엔진의 3상태 ODE부터 PINN으로 바꿀 근거는 not found.

2025년 Composites Part A 193, 108843의 Bayesian framework 연구는 열전달계수의 불확도를 합성 FE 자료로 추정하고 가열된 지그의 냉각 실험을 이용한 사례를 제시했다. 해당 자료는 비공개로 표기되었다. https://doi.org/10.1016/j.compositesa.2025.108843 . 저자명·상세 사후분포 값은 이번 공개 열람 범위에서 not found. [제안] 먼저 θ=(G,C,A,E,...)의 불확도를 θ의 공분산/추정분포로 저장하고 α_H의 분포를 전파한다. 베이지안 구조를 쓰면 p(θ|D)∝p(D|θ)p(θ), D는 관측 자료. 독립 검증자료를 사후분포 동정에 넣으면 hold-out이 아니므로 이후 새 검증이 필요하다.

### 5.6 규제 산업에서 배우는 모델의 수명주기

FDA ICH Q13 final guidance (2023)는 의약품 연속제조 개발·운영·수명주기 관리에 관한 과학적/규제적 고려를 다룬다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products . [제안] 공장 시뮬레이터의 제품/연속 웹 모델도 사용목적, 물질 추적 및 시간동기화, 검증 범위, 이탈 후의 보류/검사 조건, 변경 이력을 갖춘다. 새로운 배합/열원/막두께가 들어오면 과거 품질 예측을 그대로 유지하지 않는다. 규제 문서를 게임 또는 금속 도료 라인의 직접 인증 요건으로 해석하지 않는다.

## 6. (e) hold-out 검증 계약: 재료 변화, 센서, 최적화가 서로를 가리지 않게

### 6.1 검증계층과 공개 재현 case

| ID | 학습/동정 데이터 | 독립 시험 입력 | 예측 관측량 및 단위 | 결과/근거 |
|---|---|---|---|---|
| A1: 배터리 건조 체제 | Kumberg Table 3의 작은/중간 두께 곡선 중 학습용을 사전 고정. 열전달 계수는 학습 또는 별도 열측정으로 결정 | 큰 두께 299±16 μm의 해당 곡선 전체를 제외; 공기 80°C, 가열판 50°C, 초기 s 및 실측 막온도 입력은 원자료로 확인 후 고정 | s(t) [kg/kg_dry], 건조 종점 시간 [s], 별도 열예측 T [K] | Fig. 4 기반 재현 제안. 원시곡선 미확보로 실행/오차 not found. https://doi.org/10.1002/ente.202100013 |
| A2: 화학 kinetics 보간 | 2023 공개 풍력 DSC 중 70°C를 제외한 저온·고온 등온 자료, H_tot 기준과 초기값 고정 | 70°C 완전 등온곡선의 time-temperature 입력; 다른 6개 온도로만 모델 구성 | apparent α(t) [1], r [s⁻¹], α RMSE [1/pp], peak-normalized r RMSE [%] | Yang 등(2026)의 문헌 결과 α RMSE 0.00271(0.271 pp), rate RMSE 1.11%; 이미 공개한 결과라 우리 팀의 새 blind 성공이 아님. https://doi.org/10.3390/polym18212643 ; https://doi.org/10.5281/zenodo.8113838 |
| A3: 고무 과경화 검증 | 150–180°C 일부 등온 토크·팽윤 자료와 개별 가교밀도 | 190°C에서 1.5, 14, 30, 60 min의 전체 프로그램 제외; 실제 시료 온도 불명인 경우 명목시험온도 조건으로 표기 | 토크 변화 [N·m], 가교밀도 [mol/m³], 감소/재상승 방향 및 시간 [s] | 공개 Fig. 7을 기준으로 추후 재현; 전체 원시자료 불확도 및 독립 신규 결과 not found. https://doi.org/10.1007/s00289-024-05292-z |
| A4: 적층재 관측 검증 | Table S1 기준시료 중 사전 지정한 위치·시간 블록만 학습, 동일 reference의 스펙트럼은 함께 처리 | 한 번의 운전변경 블록 전체 또는 신규 날짜의 웹 구간 | LOD 및 resin flow [wt percentage points], false pass 및 false reject | 2025 Fig. 8–9에 공개 교차검증 사례. 전체 raw 스펙트럼·독립 날짜 결과 not found. https://doi.org/10.1007/s00216-025-05983-0 |

A1–A4는 서로 다른 화학/설비/측정 정의의 benchmark다. 하나의 점수로 합산하거나 다른 산업 자료의 성공을 도료의 검증으로 기록하지 않는다. 논문 결과는 이미 보았으므로 우리가 검증 tolerances를 그 결과보다 조금 크게 정해 합격시키면 사후 적합이다.

### 6.2 실제 제품용 신규 blind case (A5)

[제안] 목표는 코팅의 건조·화학 경화·센서 판정을 분리하고, 동일 재료의 새로운 다단 열이력을 견딜 수 있는지 확인하는 것이다. 실제 제품 사양이 아직 주어지지 않아 아래는 **비출하용 합성 시험계획**이다. 예시 온도/시간/두께가 어떤 수지의 허용 범위라는 주장 아님. 실제 수행 전 공급사 승인 공정 창 안에서 값들을 교체하고 잠근다.

| 입력 | 예시 사전등록 조건 |
|---|---|
| 제품 | 고정 배합 R, 동일 기재 및 면적, 습막 두께 h_w=100 μm, 별도 독립 건조막 측정, 초기 질량/용매종/α₀ 실측. 훈련에서 제외할 새로운 로트와 중간 두께를 지정 |
| 제품 온도 T_p(t) | 0–300 s: 25→80°C 선형; 300–600 s: 80°C 유지; 600–900 s: 80→130°C 선형; 900–1500 s: 130°C 유지; 1500–1800 s: 130→25°C 선형. 이는 설계한 목표 제품 열이력이며 실제 시험에서는 열전대 실측 CSV를 input으로 동결 |
| 부가 경계 | 설정 T_air(t), 풍속, 배기농도 및 실제 속도/정지 기록. 학습자료의 적합 범위 내 새로운 조합인지 기록. 실제 열이력 우선 |
| 별도 도전 사례 | 유지구간 순서를 바꾸거나 중간 냉각·정지를 추가한 두 번째 프로그램; 재료·안전 창 안에서 선정 |
| 검증 출력 | 단계별 m_i(t)/m_ref [mg/g_ref], T_p [K], 최종 α_DSC [1], H_res [J/g], 품질시험 결과(제품 계약 MEK double rub 횟수 또는 pass/fail), 독립 Tg/접착·경도 중 관련 항목 |
| 실험 분리 | 계측 온도 입력 검증과 오븐 설정으로 온도를 예측하는 검증을 별개로 수행. 샘플링 파괴검사는 동일 코팅 로트의 동반 시험편을 쓰고 제품과 시편의 열이력 대응 확인. 반복 개수는 측정 분산 및 필요한 검출력을 토대로 사전 결정 |
| 결과 공개 | 계수, 학습 ID, 입력/센서 교정, 허용오차, 해석기 버전, 예상값 파일 SHA를 관측 공개 전 동결. 별도 담당자가 정답을 보관. 신규 실제 데이터 및 성패: not found |

설계 근거: 실제 제품 변동을 포함한 독립 시험 단위 분리 https://doi.org/10.1007/s00170-024-13671-z ; 온도곡선 hold-out https://doi.org/10.3390/polym18212643 ; 반응+증발 측정 분리 https://doi.org/10.1007/s00216-025-05983-0 ; 불확도 https://doi.org/10.59161/JCGM100-2008E .

### 6.3 오차, 단위, 분모와 불확도

[확립/정의] y_i와 예측값 ŷ_i를 같은 단위로 비교한다. e_i=ŷ_i−y_i; MAE=Σ|e_i|/N; RMSE=(Σe_i²/N)^(1/2); bias=Σe_i/N. N은 독립 제품/시편의 유효 대응 수(종점) 또는 명시된 시간 샘플 수(곡선)이다. 시간간격 불균등 시 RMSE_t=(ΣΔt_i e_i²/ΣΔt_i)^(1/2)로 보고한다. α RMSE에 100을 곱하면 percentage points; 잔류량 [kg/kg]에 1000을 곱하면 [mg/g]; 열량 [J/g]; 온도오차 [K]. 반응률의 peak-normalized RMSE를 새로 쓰면 분모를 사전 고정한 관측 r_peak [s⁻¹]로 지정하여 100 RMSE_r/r_peak [%]로 정의하고 r_peak=0이면 not applicable. 실제 논문의 정규화 정의가 다르면 동일 지표라고 쓰지 않는다. 참고: https://doi.org/10.3390/polym18212643 ; https://www.iso.org/standard/88107.html .

[제안] 제품 단위 통계와 센서 시간 샘플 통계를 분리한다. 제품별 RMSE가 필요하면 각 제품의 오차를 구한 후 동일 제품 가중치로 집계한다. 수천 시점이 있어도 제품 독립 반복 n은 그대로다. 참고: RTM의 trial 블록 검증과 PF 기준시료 블록 검증 https://doi.org/10.1007/s00170-024-13671-z ; https://doi.org/10.1007/s00216-025-05983-0 .

불확도 예: α=1−H_res/H_tot이므로 선형 전파식

$$
u_\alpha^2\simeq
\frac{u_{Hres}^2}{H_{tot}^2}
+\frac{H_{res}^2u_{Htot}^2}{H_{tot}^4}
-\frac{2H_{res}\operatorname{cov}(H_{res},H_{tot})}{H_{tot}^3}.
$$

u는 표준불확도, 열량 단위는 모두 J/g, cov [ (J/g)² ]. 시간 동기, 온도오차의 속도 민감도, 부착 위치, 질량/기준선/반복 시편 차이도 별도 전파. 독립이면 cov=0, 그렇지 않으면 추정한다. 종합 예측오차 e의 확대불확도 U_e=k_cov u_e(포함인자 k_cov는 목표 포함수준·분포에 따라 선택). 근거: GUM https://doi.org/10.59161/JCGM100-2008E . 개별 실험의 실제 교정성적서·U_e not found; 문헌의 회귀 RMSE나 표본 표준편차를 U_e로 바꾸지 않는다.

### 6.4 허용오차의 사전 결정

[제안] 제품 계약이 요구하는 품질 한계의 여유, 계측 가능한 최소 차이, 모델 활용 목적(화면/공정계획/제어/출하), false-pass 비용과 false-reject 비용으로 δ_use를 정한다. 품질 한계 L≤y≤U라면 내부 목표 y*의 margin=min(y*−L,U−y*); 모델 오차 예산 δ_use=β margin, 0<β<1은 이해관계자가 사전 합의하는 몫이다. 허용오차 및 불확도의 단위를 동일하게 유지한다. 양측 예시 보수 판정 |e|+U_e≤δ_use. 규격 경계에 가까운 경우 보류(undetermined) 영역을 인정하고 범위를 벗어난 예측을 무조건 fail-safe 정책으로 보내는 제안이다. 이 판정식은 GUM의 직접 명령이 아니라 사용목적에 맞춘 제안이다. https://doi.org/10.59161/JCGM100-2008E .

| 지표 | 비출하 예시 사전 계약(실측값이 아님) |
|---|---|
| 최종 α | δ_use=0.02(2 pp) 예시. 현장 요구 및 제품 품질 변화량을 받기 전에 임시로 설정 |
| 잔류열 | δ_use,H=H_tot δ_use, [J/g]. α와 같은 자료의 변환이므로 독립 성공 두 건으로 집계하지 않음 |
| 잔류 용매/LOD | δ_use 실제 수치 not found. 공급사 잔류량 규격/분석 불확도 확보 후 잠금 |
| 제품 온도 | δ_use,T는 §1.3의 민감도 및 실제 반응오차 예산으로 역산, 예시 1 K를 무조건 통과 기준으로 두지 않음 |
| 후기 역전/손상 | 별도 네트워크 물성 및 허용 손실, 해당 제품이 역전하는지 실험 전 확인. 보편 허용 손실 not found |
| 수치오차 | step 반감 시 최종 α 차 ≤0.001(0.1 pp), 예시. 실제 시험 전에 선택. 물리 정확도와 별도 |
| MEK | ASTM D5402를 바탕으로 제품별 사전 규정, 검열된 >N 값은 검열 유지. 보편 통과 횟수 not found. https://store.astm.org/standards/d5402 |

실패한 제품을 예측이 통과시키는 비율 FP/(실제 불합격 제품 수), 정상 제품의 불합격 예측 비율 FN_good/(실제 합격 제품 수)를 별도로 보고한다. 분모가 0이면 not applicable. 통과율 예측의 불확도를 줄일 반복 수 및 품질 비용은 공정 소유자와 정한다. 관측 수치를 이미 읽은 공개 benchmark에서는 이 예시 수치로 독립 합격을 주장하지 않는다.

## 7. 구현 순서 및 결정 — 무엇이 전이되지 않는가

[제안] 새로운 공정 어댑터는 다음 필드를 최소로 둔다.

| 묶음 | 모델 계약 |
|---|---|
| 상태 | workpiece_or_web_segment_id, reference_mass_kg, material_recipe_id, lot_id, physical_time_s, position_m, thermal_nodes_K, volatile_mass_kg_by_species, alpha, optional induction/network state, optional porosity/drying_front, coating_thickness_m |
| 모델 선택 | dry_only / cure_only / simultaneous / byproduct_generating / reversion_capable; reaction_form, drying_form, heat_boundary_form, optional observation model |
| 근거 | 모델식 및 계수 세트 버전, 원문 URL, 재료명, 온도·두께·풍속·조성 범위, 계수 단위 및 fit/independent measurement 표기, covariance/uncertainty, source dataset hash, qualification level |
| 관측 | measurement_type, reference mass basis, sensor_id, spatial_position, raw timestamp, calibration record, detection/censoring limit, predicted_vs_measured, independent_sample_id |
| 판정 | valid / unqualified / out_of_domain / insufficient_measurement, 제품 사양 버전, 수치오차, validation_id, 다음 공정 이동/보류/별도 검사 |

[제안] 매 이벤트에서 실제 물리시간을 적분하고, s/α/네트워크를 리셋하지 않는다. 건조 체제 임계 통과, 구간 진입/이탈, 정지, 온도 샘플, 계측 도착 등의 경계에서 세분화한다. 저차원 모델에서 재현된 후 열네트워크를 결합한다. 설비 모델·재료 모델·관측 모델은 동일한 데이터를 이중 적합하여 오류를 숨기지 않는다. 모델이 적용범위 밖이면 가장 가까운 정상 배합을 자동 선택하지 않는다. 근거: https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1007/s00216-025-05983-0 ; https://doi.org/10.1007/s42979-025-04070-6 .

채택 우선순위:

1. 기존 M129 T–s–α에 invariant mass basis와 byproduct source를 추가하고, drying-only/reaction-only를 명시적으로 끌 수 있게 한다.
2. s_c 기반 두 체제 모델을 단위테스트한다. 예: m_ref=0.01 kg, A_f=0.02 m², J_c=0.0001 kg/(m² s), s_0=0.6, s_c=0.3, s_eq=0.05의 합성 테스트에서 b=0.0002 s⁻¹, t_cross=1500 s, 1600 s 후 s=0.05+0.25 exp(−0.08)≈0.280779. 위 값은 검증용 산술 입력이며 실측 계수가 아니다.
3. PF 생성수/DSC의 질량수지를 단위테스트하고 TGA만 적합하는 경로를 별도 표시한다.
4. 제품 단위 hold-out으로 실제 온도 재생 및 열 예측을 독립 평가한다. 새 2026년 보간 방식은 속도표 후보로 비교하되 기존 ODE를 baseline으로 보존한다.
5. 실제 네트워크 물성이 역전하는 재료에만 z/x를 활성화한다. 고무 이외의 제품 손상 계수는 직접 동정 전 not found.
6. NIR/DEA는 상태 관측 보정(soft sensor)으로 등록하고 late-stage sensitivity 및 센서 교정의 유효범위를 저장한다.
7. 목적에 따라 최소 차원의 검증된 모델로 MPC/OR 설정 탐색을 수행하고, 불확도·out-of-domain 상태에서의 합격 보증을 제한한다. PINN/LSTM은 계산비용이 병목임이 계측된 경우에만 검증 비교한다.

[한계/조사 결정] 사용자 제품의 화학·공정창·센서 파일 및 품질계약이 없으므로 신규 시험 프로그램 및 일부 오차 예산은 내가 설정한 비출하용 예시다. 공개 논문 본문과 초록을 검색해 직접 확인했으나 일부 출판사 접근은 403/429/cache miss였고, 해당 항목은 공개 검색 내용과 초록에 한정해 사용했다. 원시 DSC, 제품 온도, TGA, NIR 파일을 직접 내려받아 모델을 실행하거나 독립 정확도를 계산하지 못했다. 일부 표준 전문은 유료이므로 공개 적용 범위만 인용한다. 최근 연구를 폭넓게 찾았지만 체계적 문헌고찰의 완전성은 보장하지 않는다. 이 보고서의 판단은 **구조 채택/계측 및 검증 방법 채택**, 계수/제품 성능에 대해서는 미검증이다.

## 8. 최종 권고–근거 대응표: 이웃 분야 시각이 우리 경우에 바꾸는 것

| ID | 우리 시스템에서 바뀌는 것 | 출처 URL(전체) |
|---|---|---|
| M129-A01 | 단일 지수 건조 대신 검증된 일정속도/감속 체제 및 전환 이벤트를 지원 | https://doi.org/10.3390/batteries9020096 ; https://doi.org/10.1002/ente.202100013 |
| M129-A02 | film temperature·실시간 질량·두께의 동시 계측; 설정 온도와 제품온도 분리 | https://doi.org/10.1002/ente.202200671 ; https://doi.org/10.1002/ente.202100013 |
| M129-A03 | 반응 부산물 생성항과 고정 참조 질량을 추가; DSC/TGA/EGA 결합 | https://doi.org/10.1007/s00216-025-05983-0 |
| M129-A04 | α 외 네트워크/물성 상태, 후기 역전 및 열점/냉점 판정 | https://doi.org/10.1016/j.polymertesting.2024.108339 ; https://doi.org/10.1007/s00289-024-05292-z ; https://doi.org/10.1016/j.polymer.2023.126443 |
| M129-A05 | 제품 계수 패키지를 통째로 저장, AS4/8552 등 타재료 수치는 테스트 전용 | https://doi.org/10.1016/j.compositesb.2024.111597 ; https://doi.org/10.1016/j.polymer.2023.126427 |
| M129-A06 | DSC와 별도 NIR/DEA 관측모델, 후기 민감도 및 제품 단위 블록 검증 | https://doi.org/10.1007/s00170-024-13671-z ; https://doi.org/10.1002/pen.25691 |
| M129-A07 | 산업라인의 센서 위치·기준시료 대응, 휘발분/유동성 별도 사양 | https://doi.org/10.1007/s00216-025-05983-0 |
| M129-A08 | 2026년 곡선 전체 hold-out 및 속도표 보간을 대안으로 시험, 외삽 금지 | https://doi.org/10.3390/polym18212643 ; https://doi.org/10.5281/zenodo.8113838 |
| M129-A09 | ML은 잔차 보정부터; 후기 및 경계 밖 검증 없으면 채택 보류 | https://doi.org/10.1007/s42979-025-04070-6 |
| M129-A10 | 온도, 최저 경화율, 최대 잔류용매, 손상 및 비용 제약으로 재계획 | https://doi.org/10.1016/j.jmapro.2023.01.027 ; https://doi.org/10.1016/j.jmapro.2025.01.072 ; https://doi.org/10.1016/j.compscitech.2026.111821 |
| M129-A11 | 실제 열전달 불확도와 반응 오차 분리 및 사전 등록된 acceptance tolerance | https://doi.org/10.1016/j.compositesa.2025.108843 ; https://doi.org/10.59161/JCGM100-2008E |
| M129-A12 | 로트·설비·범위·관측 방법 변경 시 재검증; 규제산업의 추적/보류 구조만 차용 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products ; https://store.astm.org/d5289-19ar26.html |
