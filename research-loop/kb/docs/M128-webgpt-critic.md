---
id: M128-webgpt-critic
question_id: M128
domain: manufacturing-processes
source: webgpt-critic
title: 도장 층간 플래시오프·세팅의 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_FLASH_A,SENSOR_PAINT_FLASH_B,SENSOR_PAINT_SETTING 행의 공정 모델·실측 연결 한계
---
# M128 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M128 반대 증거 보고서 — 플래시 오프 잔류 용제 모델이 틀리는 조건과 반증 시험

- 조사일: 2026-11-29
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md (master, 읽기 완료, blob 17884448560d6747f7c71ee4c480359a1440d33a).
- 범위: 다음 도포 또는 본소성 직전까지 치밀 고분자 도막, 자동차 다층 도료 및 일부 전극의 용제 잔류 예측. 반례를 찾기 위해 trapping skinning, non-Fickian drying, solvent retention conflicting neutron reflectometry, wet-on-wet migration, overcoating interval adhesion, gravimetric drying kinetics 등을 검색했다. 기존 보고서의 일반 지배식·계수 목록·H1~H3 검증안은 재작성하지 않고 신규 원문에 집중한다.
- 증거 표기: **확립** = 보존식 또는 명시 조건의 직접 관측, **관행** = 표준/제조사 시험 권고, **논쟁** = 경쟁 가설·상충 관측·모델 결과, **제안** = 시뮬레이터 설계/시험 계약. 논문 초록만 확인된 경우 구분한다. not found는 이번 공개 자료 탐색에서 확보하지 못했다는 뜻이며 부존재의 증명이 아니다.
- 가정: 일정 면적의 불투과 기판을 기본 사례로 삼는다. 그러나 반응성, 다공성, 다층 재용해, 흡습 및 계면 포획이 확인되면 그 가정에서 벗어나도록 설계한다. 현장 배합, 설비 풍량 지도, 품질 허용치는 제공되지 않았으므로 가정치와 제품 기준을 구분한다. 외부 공개 자료 수치로 TAKT의 제품 성능을 보증하지 않는다.

## 0. 요약 — 모델을 선택하기 전에 제거할 잘못된 단조성

**가장 치명적인 반례는 건조를 더 강하게 했는데, 동일한 긴 체류시간에서 잔류량이 더 많아지는 경우다.** Vinjamur와 Cairncross는 PMMA–아세톤 도막에서 유속을 올릴 때 trapping skinning을 관측했다. 후속 비-Fick 모델은 수축으로 유발되는 응력 구배를 포함했다. Ogieglo 학위논문 Fig.11.2에 재수록된 두 유속의 잔류 곡선은 초기에 빠른 건조 조건과 후기의 우열이 뒤집힌다. 이 결과는 단순한 기막 증발 모델, 그리고 현재 총질량과 현재 풍속만으로 다음 질량을 결정하는 단조 축약식에 대한 실제 반례다. 반례의 일반성 또는 재료별 전환 풍속은 입증되지 않았다. 출처: Vinjamur & Cairncross (2002), Journal of Applied Polymer Science 83, 2269–2273, https://doi.org/10.1002/app.10141 ; (2002), AIChE Journal 48, 2444–2458, https://doi.org/10.1002/aic.690481104 ; Ogieglo (2014), University of Twente 박사학위논문, p.312, https://ris.utwente.nl/ws/files/6057993/thesis_W_Ogieglo.pdf

두 번째로 중요한 반례는 PS–톨루엔 잔류량에 관하여 GC 실험과 중성자 반사율(NR) 실험이 서로 다른 결론에 도달했다는 사실이다. 검출한계 및 모델 가정과 시료 준비가 다르다. 고정된 최종 잔류율을 모든 고분자에 부여하거나, 두께만으로 잔류량을 판단할 근거가 없다. García-Turiel & Jérôme (2007), Colloid and Polymer Science 285, 1617–1623, https://doi.org/10.1007/s00396-007-1733-6 ; Perlich et al. (2009), Macromolecules 42, 337–344, https://doi.org/10.1021/ma801878j ; Zhang et al. (2010), Macromolecules 43, 1117–1123, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903220

세 번째는 다음 도포의 품질이 잔류량 하나의 함수가 아니라는 것이다. 실제 자동차 수성 도료의 2회 도장에서는 플래시 중간 조건에서 금속편 배향 지표가 최대가 되고, 더 강하게 건조했을 때 그 값이 낮아졌다. 해양 다층 도료에서는 덧칠 시간을 바꿔도 초기 인장 접착강도 차이가 뚜렷하지 않았으나, 침수 후 취약 계면이 달라졌다. Tachi (2007), Journal of the Japan Society of Colour Material 80, 149–156, https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf ; Heller et al. (2026, 온라인 2025), Journal of Coatings Technology and Research 23, 391–401, https://doi.org/10.1007/s11998-025-01140-5

**판정(제안)**: M128의 질량보존 구조는 유지. 초기 기막 모델은 제한적으로 채택. 표층/내층 2구획에 농도·온도·이력에 따른 저항 상태를 추가하는 후보를 검증하고, 교차 반례를 재현하지 못하면 유리화가 가능한 배합에서 해당 축약식을 비활성화한다. 다층 이동과 품질 판정은 별도 모델로 두며, 단순 잔류량 임계치 하나로 도장 성공률을 생성하지 않는다. 보편 풍속, 잔류 용제 허용치, 스킨 두께와 이력계수의 보편 범위, 동일 패널의 완전한 성분별 잔류량-층간 결함 원시 데이터: not found.

## 1. (a) 공정 경계와 계측 — 평균값이 정확해도 물리적 입력이 틀릴 수 있다

### 1.1 관측 가능한 상태의 계약

부품 면별 노출면적 A [m²], 초기 실제 습도막 h₀ [m], 고형분 질량 m_p [kg], 용제별 질량 m_i [kg], 표면과 내부 온도 T [K], 기상 용제 분압 p_g,i [Pa]를 분리한다. 제안 경계는 도포 완료와 측정 시각을 함께 기록한 t=0, 다음 도포 직전 또는 본소성 직전 t_f [s]이다. 다음 도포가 시작되는 순간에도 기존 층의 용제와 스킨을 삭제하지 않는다. 이는 Tachi (2007) §2.3 및 Fig.2의 층별 분리 계량과 이동 사례로 뒷받침된다. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf

다음 식은 계측 질량수지의 자체 유도이며, 건조만 존재할 때의 제한을 드러내기 위한 것이다.

$$
m_{\rm coupon}(t)-m_{\rm bare}(0)
=m_p(t)+\sum_i m_i(t)+\Delta m_{\rm substrate}(t).
$$

m_coupon은 시편 총질량, m_bare(0)은 도포 전 기판 질량, Δm_substrate는 흡수·방출 등 기판 질량변화이다(모두 kg). 반응 또는 기판 질량변화가 있으면 단순 질량감소에서 용제 제거량을 유일하게 얻지 못한다. Tachi의 소성 후 질량 기준과 Zhang 등의 막밀도 변화, Heller 등의 반응 경화 관측은 이 구분의 근거다. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903220 ; https://doi.org/10.1007/s11998-025-01140-5

| 계측 대상 | 흔한 오용/실패 | 반증용 추가 관측 및 출처 |
|---|---|---|
| 습도막 h₀ | 코터 간극·건조막 두께·분무량을 초기 실제 두께로 취급 | 젖은 쿠폰 질량, 면적, 초기 밀도로 독립 교차 확인. Tachi는 각 층 목표 건조막 7.5 µm와 실측 7.0–7.3 µm를 구별했다. 습도막 측정 표준 ASTM D4414의 범위를 확인하되 측정 시각·공간 분산 별도 기록. https://store.astm.org/standards/d4414 ; https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf |
| 공기 속도 u [m/s] | 분무 건의 공기 유량 L/min 또는 송풍기 RPM을 도막 경계 유속으로 사용 | 도막 바로 위 유동의 위치별 평균·변동, 체류 중 방향·차폐 기록. Tachi Table 1의 650 L/min은 분무 장치 공기량이지 건조기 표면 유속이 아니다. Ogieglo Fig.11.2의 건조 기체 속도와도 구별. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf ; https://ris.utwente.nl/ws/files/6057993/thesis_W_Ogieglo.pdf |
| 용제 휘발성 | 순수 용제 증기압/끓는점 순위를 고분자 내부의 제거 속도 순위로 사용 | 온도별 순수 증기압뿐 아니라 혼합물 활성도와 실제 잔류 성분을 GC/FTIR로 측정. PMMA–아세톤 trapping skinning은 기체 구동력 하나로 후기 잔류를 순위화할 수 없음을 보여준다. https://doi.org/10.1002/app.10141 ; https://doi.org/10.1007/s00396-007-1733-6 |
| 체류시간 t_f | 컨베이어 시간만 사용하거나 측정 이송 중 이미 진행된 건조를 무시 | 도포, 이송, 저울/오븐 진입, 가열, 재도포 시각을 각각 기록. Velaga 등의 오븐 시험은 이송 지연으로 초기 실측점이 없었다. https://doi.org/10.1208/s12249-017-0836-8 |
| 건조막 질량 m_p | 시험용 소성 후 질량을 진짜 비휘발 성분 불변량으로 자동 간주 | 배합·경화·흡습 여부에 따라 독립 기준 시편과 분석법 교차검증. 비휘발 시험 ASTM D2369와 개별 VOC 시험 D6886은 다른 시험 정의. https://store.astm.org/d2369-24.html ; https://store.astm.org/d6886-24.html |
| 전기·열 유틸리티 | kW, 팬 RPM, 공급 공기 온도로 실제 도막 온도/풍속을 대체 | 전력 적산과 물질전달 계측을 분리하고 부품 온도와 배기 농도를 측정. 비등·기포 제약을 갖는 열전달 최적화 연구: Price & Cairncross (1999), Drying Technology 17, 1303–1311, https://doi.org/10.1080/07373939908917616 |

제안: 평균 h 대신 위치별 면적과 두께를 보존한다. 일정 확산계수 D, 일정 표면 조건의 단순 슬래브에서 특성시간이 h²에 비례하므로, 공간 평균 두께에서 계산한 시간과 국소 시간의 평균은 다르다.

$$
\langle \tau_D\rangle_A=\frac{\langle h^2\rangle_A}{D}
=\frac{\langle h\rangle_A^2+\operatorname{Var}_A(h)}{D},\qquad
\langle f\rangle_A=\frac{\int_A f\,dA}{A}.
$$

τ_D [s], D [m²/s], Var_A(h) [m²]. 위 식은 수학적 항등식이지 실제 결함확률의 식이 아니다. 두께 구배에 의한 느린 부위가 무시되기 쉬움을 보여준다. 해당 두께 법칙의 제한된 실험 근거: Saure, Wagner & Schlünder (1998), Surface and Coatings Technology 99, 257–265, https://doi.org/10.1016/S0257-8972(97)00565-3 (기존 조사와 중복, 비교 기준으로만).

### 1.2 검출한계와 시험법의 정의를 먼저 고정한다

**관행의 한계.** ASTM D6886-24는 저 VOC 자연건조 도료의 개별 유기 휘발성분 분석을 위한 공개 범위를 제공한다. 기기 조건에서 분석 가능한 농도는 0.005 wt%(50 ppm) 이상으로 설명되지만, 정밀도 통계는 유기 휘발성분 5 wt% 미만 수성 도료에 관한 것이며 화학반응 경화 도료는 적용 대상이 아니다. 뜨거운 주입구에서 생긴 분해물, 추출용매와의 반응 및 실제 건조 조건에서 증발하지 않는 성분이 결과 차이를 낼 수 있다. 따라서 이 표준의 검출 수준을 본소성 전 모든 도막의 실제 GC 불확도나 제품 한계로 전용하지 않는다. 출처: ASTM D6886-24 공개 Scope/Significance and Use, https://store.astm.org/d6886-24.html

보고할 관측량의 분모를 분리한다(자체 정의).

$$
q_i=1000m_i/A\ [\mathrm{g/m^2}],\qquad
R_i=100m_i(t)/m_i(0)\ [\%],\qquad
w_i=m_i/(m_p+\sum_jm_j)\ [\mathrm{kg/kg}],
$$
$$
X_i=m_i/m_p\ [\mathrm{kg/kg\ dry\ solids}].
$$

예컨대 비휘발 농도 NV=100 m_p/(m_p+m_s) [%]인 경우(고형분 보존, 기판 제외 가정) X_s=(100−NV)/NV. NV=55%에서 X_s=0.818 kg/kg, NV=90.6%에서 X_s=0.104 kg/kg이다. 이는 Tachi Fig.4의 해당 관측 NV로부터 계산한 값이지 성분별 물·유기용제 분석값이 아니다. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf

검출하지 못한 값은 0 kg으로 기록하지 않는다. 분석법의 정량한계 LOQ와 검출한계 LOD, 기준 질량, 검출 상태를 저장하고, LOD 미만의 경우 검증에서 검열(censored) 관측으로 취급한다. Zhang (2010)의 PS 비검출 결과와 García-Turiel & Jérôme (2007)의 GC 검출한계 사례 참조. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903220 ; https://doi.org/10.1007/s00396-007-1733-6

## 2. (b) 모델 반례 — 왜 단순 지수와 정적 직렬저항이 실패하는가

### 2.1 단조 모델의 수학적 한계

기존 보고서의 기막식과 직렬저항식을 스칼라 축약으로 다시 해석하되 목적은 반증이다.

$$
J_g=k_g(u,T)\left[c^*(C_s,T)-c_g\right],\quad
c^*=M a(C_s,T)p_{\rm sat}(T)/(R_gT),
$$
$$
J=\frac{C_b-C_{\rm eq}}{L_s/D_s+1/(H k_g)},\qquad
\dot q=-J.
$$

J [kg/(m²·s)], q=m_s/A [kg/m²] (여기서는 SI), C_s,C_b,C_eq [kg/m³]는 표면·벌크·평형 도막 농도, c*,c_g [kg/m³]는 기상 평형·벌크 농도, M [kg/mol], a [1], p_sat [Pa], R_g [J/(mol·K)], k_g [m/s], H [1]은 기상/액상 농도 분배계수, L_s [m], D_s [m²/s]. 기막 모델의 기반: Domnick et al. (2011), Chemical Engineering and Processing 50, 495–502, https://doi.org/10.1016/j.cep.2010.08.021 (기존 자료, 비교 기준).

**반증(자체 수학적 유도):** 초기조건 q(0)이 같고 T,c_g 및 L_s/D_s가 같으며 다른 입력과 재료 상태가 고정되어 있을 때, k_g(u_H)>k_g(u_L)>0이면 건조 방향 C_b>C_eq에서 J_H(q)≥J_L(q)이다. 유일한 해를 가지는 스칼라 ODE에서 높은 속도 조건의 q_H(t)는 낮은 속도 조건 q_L(t)보다 커질 수 없다. 일정 k의 지수 모델 q=q_eq+(q₀−q_eq) exp(−kt)도 마찬가지다. 따라서 관측 결과 q_H(t_early)<q_L(t_early)이고 q_H(t_late)>q_L(t_late)라면 이 단조 가정을 가진 모델 계열 전체가 실패한 것이다. 더 작은 시간 간격이나 단일 상수의 재적합만으로 해결할 수 없다. 단, 실제 T, 기체 농도, 재료 내부 상태가 달라지는 일반적인 다상태 모델에는 이 증명이 그대로 적용되지 않는다.

직렬저항의 기막 민감도도 계산한다. R_s=L_s/D_s, R_gas=1/(H k_g) [s/m]이면

$$
\frac{\partial\ln J}{\partial\ln k_g}=\frac{R_{\rm gas}}{R_s+R_{\rm gas}}
$$

(구동력과 내부저항 고정, J>0). 내부저항이 큰 때 풍속을 늘려도 효과는 거의 없다. 음의 민감도는 이 정적 모델로 설명할 수 없다. Saure et al. (1998)의 내부장벽 관측 및 Vinjamur & Cairncross (2002)의 역전 관측이 비교 근거다. https://doi.org/10.1016/S0257-8972(97)00565-3 ; https://doi.org/10.1002/app.10141

### 2.2 강한 송풍이 잔류 용제를 더 남기는 직접 반례

**확립(특정 재료의 관측).** Vinjamur & Cairncross (2002), “Experimental Investigations of Trapping Skinning”, Journal of Applied Polymer Science 83(10), 2269–2273. PMMA–아세톤에서 높은 유속 조건의 trapping skinning을 보고했다. 원 출판사 원문 접근 실패로 초록을 확인했고, 이후 연구 및 재수록 곡선을 교차 확인했다. https://doi.org/10.1002/app.10141 ; https://www.researchgate.net/publication/230436635_Experimental_Investigations_of_Trapping_Skinning

공개 학위논문 W. Ogieglo (2014), In-Situ Spectroscopic Ellipsometry for Studies of Thin Films and Membranes, University of Twente, Ch.11 p.312 Fig.11.2에는 저속 0.0072 m/s와 고속 0.50 m/s의 잔류 아세톤 곡선이 실려 있다. 저자는 처음 약 100–200 s 동안 고속에서 더 빠른 질량 감소를 서술하고 후기에는 순위가 바뀐다고 설명한다. 도표의 후기 확대부는 5800–7000 s, 잔류 아세톤 6–10% 축으로 두 곡선의 교차를 보여준다. 원 연구의 정확한 습도막 두께·초기 배합·가스 온도·반복수·검출한계·원시 계측표와 해당 % 분모의 완전한 정의: not found. 이 도표로 정량 계수의 독립 적합을 진행하지 않았다. PDF 텍스트/그림 설명은 접근했으나 페이지 이미지 호출은 실패했다. https://ris.utwente.nl/ws/files/6057993/thesis_W_Ogieglo.pdf

**논쟁(설명 모델).** Vinjamur & Cairncross (2002), AIChE Journal 48(11), 2444–2458은 농도 구배뿐 아니라 수축 응력 구배로 인한 수송을 포함하는 비-Fick 모델을 제시한다. 고속 건조에서 비-Fick 플럭스의 영향으로 내층의 높은 용제 농도가 유지되는 것으로 예측했다. https://doi.org/10.1002/aic.690481104 . 같은 저자들의 후속 Journal of Applied Polymer Science 87, 477–486 (2003) 논문은 단일 존 건조기에서 중간 유량에 잔류량 최솟값이 나타나며, 도막·기판이 두꺼울수록 해당 효과가 덜 두드러진다고 모델로 예측했다. 이는 모든 두께·재료에서 실험 확인한 정량 운전곡선이 아니다. https://doi.org/10.1002/app.11414

이론적 독립 계열: Edwards (1998), Chemical Engineering Communications 166, 201–216, “Trapping Skinning in Polymers: Theoretical Predictions”는 강한 탈착 구동력이 순간 플럭스는 늘리지만 누적 제거량을 줄일 수 있는 해를 제시한다. 실험 반복이 아니라 이론적 가능한 기작이다. https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/4/3174/files/2021/11/pubj10.pdf

### 2.3 기존 2구획의 최소 보강 — 상태 이력을 보존하되 검증 전에는 계수를 기본값으로 넣지 않는다

일반 Fick식 J_l=−D∂C/∂z에 대한 응력-농도 결합을 표현하는 개념적 식을 다음과 같이 둘 수 있다(문헌 식의 직접 전재가 아니라 차원 일치하는 자체 축약 후보).

$$
J_l=-D(C,T)\frac{\partial C}{\partial z}
       -B_\sigma(C,T)\frac{\partial \sigma}{\partial z},\qquad
\tau_\sigma\dot{\sigma}+\sigma=K_\sigma\varepsilon_{\rm sh}.
$$

z [m], C [kg/m³], σ [Pa]는 선택한 응력 성분, B_σ [kg/(m·Pa·s)]는 유효 응력 수송 계수, τ_σ [s]는 완화시간, K_σ [Pa]는 유효 모듈러스, ε_sh [1]은 수축에 따른 변형. 응력의 부호·텐서 성분·계수의 농도 의존성은 재료 모델에 맞춰 확인해야 한다. 비-Fick 이론 참고: Vinjamur & Cairncross (2002), https://doi.org/10.1002/aic.690481104 ; Cairncross의 점탄성 건조 모델, AIChE Journal (1996), https://doi.org/10.1002/aic.690420903 . 독립 측정한 B_σ와 τ_σ의 범용 수치: not found. 이 식을 그대로 생산 승인 모델로 사용하지 않는다.

엔진의 저비용 대안(제안)은 표층 질량 q_l와 내층 질량 q_b [kg/m²]에 스킨 이력 s∈[0,1]을 추가한다.

$$
\dot q_b=-J_{bl},\quad\dot q_l=J_{bl}-J_g,\quad
J_{bl}=\frac{C_b-C_l}{R_l(s,T,C_l)},
$$
$$
R_l=R_0(T,C_l)+sR_{\rm skin}(T,C_l),\quad
\dot s=k_f(T,C_l,\dot q_l)(1-s)-k_r(T,C_l)s.
$$

R_l,R_0,R_skin [s/m], C_l,C_b [kg/m³], k_f,k_r [s⁻¹]. 실제 재료에서는 유리화, 겔화, 결정화, 경화, 완화 또는 재흡수 상태가 서로 다를 수 있으므로 s는 물리량이라고 단정하지 말고 적합한 유효 상태 또는 직접 관측한 상태로 명시한다. 유리화 후보에서는 표면 T와 조성 의존 T_g의 차이를 기록한다. s 고정 또는 R_skin=0이면 기막-내부저항 기본 모델로 돌아간다. 이력에 따라 R_l이 크게 달라지면 높은 초기 J_g가 후기 내부저항을 증가시킬 수 있다. 단 이 추가 상태가 반드시 교차 현상을 재현한다는 보장은 없다. 해당 역전을 데이터로 통과하지 못하면 상위 비-Fick 해석기로 승격하거나 적용을 보류한다. 물리적 동기: https://doi.org/10.1002/aic.690481104 ; https://doi.org/10.1002/app.11414 ; https://ris.utwente.nl/ws/files/6057993/thesis_W_Ogieglo.pdf

**구조적 식별 문제(유도).** 한 개의 총질량 곡선은 q_b+q_l만 관측한다. 따라서 내부 교환 J_bl은 총량 미분에서 사라진다. R_l과 k_g, 활성도, 스킨 형성 속도를 모두 동일 곡선에 자유 적합하는 것은 고유한 물성 측정이 아니다. 별도 유속 계측, 초기/후기 성분·깊이 분포 또는 반복 두께/단계변경 시험이 필요하다. Ogieglo Ch.11의 타원계측 two-layer optical model은 표층 20%, 내층 80% 분할을 임의로 선택했다고 설명한다. 이 광학적 적합 분할을 실제 스킨의 보편 두께 비율로 채택하면 안 된다. https://ris.utwente.nl/ws/files/6057993/thesis_W_Ogieglo.pdf

### 2.4 반대 방향의 증거: 더 복잡한 비-Fick 모델이 항상 필요한 것은 아니다

Romdhane, Price, Miller, Benson & Wang (2001), “Drying of Glassy Polymer Films”, Industrial & Engineering Chemistry Research, DOI https://doi.org/10.1021/ie001110h 의 초록은 PMMA–톨루엔의 중량/열 이력을 비교하여 비이상적 부피 변화와 상호/자기확산 관계를 반영하는 Vrentas 계열 모델이 정량적으로 유효한 대안이라고 보고한다. 본 조사에서 원문 그림·적합 오차 전체 및 독립적인 다른 배합 검증: not found. 따라서 유리화 존재만으로 항상 별도의 응력항이 필요하다고 결론 내리지 않는다. 이는 경쟁 모델의 존재를 보여주는 사례이지 trapping skinning이 부정되었다는 뜻이 아니다. https://pubs.acs.org/doi/10.1021/ie001110h

## 3. (c) 계수 범위와 재현 실패 — 두께 법칙, 잔류 바닥값, 검출 결과의 충돌

### 3.1 초박막 PS–톨루엔의 상충 관측

| 원문 | 재료/측정 조건 | 직접 결과와 제한 |
|---|---|---|
| García-Turiel & Jérôme (2007), Colloid and Polymer Science 285, 1617–1623 | PS Mw=178 kDa, 석영, 톨루엔, 2500 rpm 30 s 스핀, 막 15–500 nm; 건조 N₂, 115°C, 10 min–6 h; 25°C 일부. 추출 GC-FID. | Fig.1의 6 h 후 얇은 막 상대 잔류량 최대 약 35%, 200 nm 초과에서는 수% 이하. Fig.3의 후기 감소 적합 α는 115°C에서 1–5×10⁻⁵ s⁻¹, 두께 의존 뚜렷하지 않음. 25°C 2–5×10⁻⁶ s⁻¹은 검출 가능한 변화 한계 부근, 상한으로 봐야 함. https://doi.org/10.1007/s00396-007-1733-6 |
| Perlich, Körstgens, Metwalli, Schulz, Georgii & Müller-Buschbaum (2009), Macromolecules 42, 337–344 | Si, PS, protonated/deuterated toluene, NR, 열처리 및 최대 2년 보관 조사. 출판사 초록·기관 서지 확인, 전체 원문 접근 실패. | 잔류 톨루엔 및 Si/고분자 계면 농축을 보고. 측정한 열처리·보관으로 완전히 제거되지 않았다고 보고했으며 분자량·막두께 효과도 제시. 상세 원시값/불확도: not found. https://doi.org/10.1021/ma801878j ; https://portal.fis.tum.de/en/publications/solvent-content-in-thin-spin-coated-polystyrene-homopolymer-films/ |
| Zhang, Yager, Kang, Fredin, Akgun, Satija, Douglas, Karim & Jones (2010), Macromolecules 43, 1117–1123 | Si, PS Mn=51 kg/mol에서 41/91/147/208 nm; 150 nm 근방에서 Mn 24/51/97/818 kg/mol. 60 s, 105–262 rad/s 스핀, 중수소 표지 톨루엔 및 대조 조합, NR/FTIR. | Fig.3–8의 PS에서는 검출 가능한 잔류 용제 없음. PMMA는 별도 결과이며 Fig.1의 부피분율 소량 잔류, Fig.2의 열처리에 따른 감소. 저자들은 앞선 상충 연구를 명시적으로 논의. https://doi.org/10.1021/ma902168w ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903220 |

**판정(논쟁).** 이것은 동일 시료를 동일 프로토콜로 반복한 엄밀한 재현성 실험이 아니다. GC는 파괴적 추출, NR은 산란밀도 모형으로부터 추정하고 표지 용제와 기판 및 스핀 이력이 다르다. 따라서 한쪽이 틀렸다고 단정할 수 없지만, 'PS–톨루엔은 반드시 일정량이 남는다' 또는 '반드시 전부 사라진다'는 일반 규칙을 동시에 반박한다. 원 논문들의 직접 비교에 필요한 공통 기준 시편의 교차계측·실험실간 재현성 연구: not found. 출처: https://doi.org/10.1007/s00396-007-1733-6 ; https://doi.org/10.1021/ma801878j ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903220

García-Turiel & Jérôme의 후기 적합식은 M_T(t)=M₀ exp(−αt), M_T [kg], α [s⁻¹]. 단위 환산에 의한 시간상수 1/α는 115°C에서 약 20,000–100,000 s(5.6–27.8 h). 이는 해당 실험에서의 후기 적합 시간이지 전체 건조시간 또는 다른 배합의 D가 아니다. 고정 두께·일정 D의 한쪽 노출 슬래브 후기 시간상수 τ_F=4h²/(π²D)와 비교하면, 막두께 h가 10배 늘면 τ_F는 100배가 되어야 한다. α가 두께에 거의 무관한 관측을 이 모델에 억지로 맞추면 겉보기 D_app=4αh²/π²가 두께에 따라 달라진다. 그것이 실제 물성 변화인지 계면 탈착 지배인지 잔류량 검출한계인지 곡선만으로 결정 불가다. (식은 확산 고유모드의 자체 유도 및 위 적합의 비교.) https://doi.org/10.1007/s00396-007-1733-6

제안: 초박막/흡착 가능 기판에서 별도 계면 질량 Γ [kg/m²]를 허용한다.

$$
q_{\rm total}=q_{\rm bulk}+\Gamma,\qquad
\dot{\Gamma}=k_a C_b(\Gamma_{\max}-\Gamma)-k_d\Gamma.
$$

k_a [m³/(kg·s)], k_d [s⁻¹], Γ_max [kg/m²]; 벌크 방정식에 −dΓ/dt를 넣어 질량을 보존한다. Γ는 포획 또는 계면 흡착의 가설적 모델이며, PS에 대한 보편 Γ_max·k_a·k_d: not found. 해당 재료에서 계면 존재와 분리 측정이 확인될 때만 추가한다. 기판별 교차 검증의 동기: https://doi.org/10.1007/s00396-007-1733-6 ; https://doi.org/10.1021/ma801878j ; https://doi.org/10.1021/ma902168w

NR에서 혼합물의 산란길이밀도 SLD를 단순 선형 혼합으로 쓸 경우

$$
\phi_s=\frac{SLD_{\rm film}-SLD_p}{SLD_s-SLD_p}
$$

(φ_s 용제 부피분율 [1], SLD [Å⁻²]; 출처 Zhang et al. Eq.1). 고분자 자체 밀도가 변하면 SLD_p를 고정하는 가정도 위험하다. Zhang 등의 PMMA 열처리 결과에서 두께 감소가 용제 제거만으로 설명되지 않아 고분자 양 보존과 열처리 후 벌크 밀도 근접 가정 등을 함께 사용했다. 두께 센서만으로 용제 질량을 환산하면 구조 완화와 혼동할 수 있음을 보여준다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903220

### 3.2 상수 건조계수와 지수 적합의 숨은 가정 — 수용성 복합 고분자

Velaga, Nikjoo & Vuddanda (2018; 온라인 2017), AAPS PharmSciTech 19, 425–435, “Experimental Studies and Modeling of the Drying Kinetics of Multicomponent Polymer Films”는 HPMC 및 PVA 복합막의 TGA와 오븐 실험을 공개한다. 초기·후기의 거동이 달랐고, 저자들은 구조 변화와 비-Fick 확산을 해석에 사용했다. 약제용 막이므로 자동차 도료 물성의 대체 자료는 아니다. https://doi.org/10.1208/s12249-017-0836-8

Hill 경험식(논문 Eq.3, 시간·질량 손실 표시 단위 그대로):

$$
W_{\rm loss}(t)=W_{\max}\frac{t^n}{\tau^n+t^n},\qquad
K_d=\frac{dW_{\rm loss}}{dt}=
\frac{W_{\max}n\tau^n t^{n-1}}{(\tau^n+t^n)^2}.
$$

W_loss=100(m₀−m(t))/m₀ [% 초기 습윤 질량], W_max [%], τ [min]은 절반 손실에 도달하는 시간, n [1], K_d [% point/min]. τ는 D [m²/s]가 아니며 모델의 절반 손실 시간이지 직접 측정한 유리화 시간이라고 단정할 수 없다. n>1이면 이 경험식은 t=0의 기울기가 0이다. 실제 초기 도막의 증발 플럭스가 유한하게 큰 상황에 전용하면 실패할 수 있다. https://doi.org/10.1208/s12249-017-0836-8

Table II의 오븐 적합 예(공개 PDF https://link.springer.com/content/pdf/10.1208/s12249-017-0836-8.pdf ; Fig.4가 실측점과 모델선, Table II는 원시계측이 아니라 적합 파라미터):

| 막 | 오븐 T °C | W_max % | τ min | n | R²(논문 표 머리글) |
|---|---:|---:|---:|---:|---:|
| HPMC | 40 | 74.80 | 6.39 | 2.01 | 0.9969 |
| HPMC | 60 | 75.83 | 4.65 | 2.02 | 0.9853 |
| HPMC | 80 | 75.76 | 3.62 | 1.97 | 0.9973 |
| PVA | 40 | 71.61 | 6.98 | 2.16 | 0.9972 |
| PVA | 60 | 72.72 | 4.18 | 2.01 | 0.9946 |
| PVA | 80 | 74.16 | 3.03 | 2.46 | 0.9988 |

동일 조건: 습도막 약 650 µm, 오븐 4×10 cm² 시편, 공기 0.5±0.02 m/s, 온도 설정 ±0.5°C, 습도 <5%(논문 표기). Table II의 N=10은 데이터점 수이지 독립 배치 10개가 아니다. 논문 본문에 τ의 일부 소수 분 값과 병기한 분:초가 산술적으로 일치하지 않는 부분이 있으므로 소수 분 표를 우선 전사했고 시간 해석을 저자에게 확인하기 전 엄밀한 재현 판정에 사용하지 않는다. Table II의 R² 표기와 각주 설명도 별도 확인이 필요하다. 원문은 이송 지연으로 오븐 초기 실측이 없었음을 밝히고 있다. 좋은 적합도는 초기 플럭스, 다른 두께, 풍속 이력, 배합 이동 예측을 입증하지 않는다. https://doi.org/10.1208/s12249-017-0836-8

HPMC와 PVA의 적합 τ·n 범위는 각각 3.62–6.39 min 및 1.97–2.02, 3.03–6.98 min 및 2.01–2.46이다(Table II의 해당 조건만). 실측 D, 스킨 투과계수, 독립 유리화 시간 또는 계수 공분산과 독립 전이 풍속의 범위: not found. 이 값들을 엔진 재료 기본값으로 이식하지 않는다.

### 3.3 운전영역을 반증 가능한 계약으로 만든다

| 조건/징후 | 실패할 가정 | 운영 결정(제안) 및 근거 |
|---|---|---|
| 용액이 고무상에서 유리상으로 변하며 강한 건조로 초기/후기 순위가 뒤집힘 | 고정 D, 고정 R_skin, 단조 풍속 이득 | 두 유속의 전체 곡선 교차 시험. https://doi.org/10.1002/app.10141 ; https://doi.org/10.1002/aic.690481104 |
| 초박막에서 후기 α가 두께와 무관하거나 GC/NR 불일치 | h² 법칙의 무조건 적용, 고정 잔류바닥, 두께→질량 단일 환산 | 기판·분자량·방법별 데이터와 검출한계 유지. https://doi.org/10.1007/s00396-007-1733-6 ; https://doi.org/10.1021/ma902168w |
| 혼합물, 농축, 구조 변화 | 하나의 k, Hill τ 등을 물성으로 사용 | 조성별 독립 계수; 곡선 적합은 동일 범위 경험모델로만. https://doi.org/10.1208/s12249-017-0836-8 |
| 높은 유속에서 J는 늘지만 내부저항이 지배 | 팬 최적화가 언제나 경제적 또는 물리적으로 유리 | 동일 T와 기상 농도에서 풍속만 비교, 내부저항 민감도 확인. https://doi.org/10.1016/S0257-8972(97)00565-3 |
| 반응 경화·수분 유입·기판/기공 이동 | 비휘발량 불변, 건조 이력만으로 품질 예측 | 반응도/층간 이동/기공 상태 분기. https://doi.org/10.1007/s11998-025-01140-5 ; https://doi.org/10.1016/j.jpowsour.2018.04.097 |
| 기상 강제대류가 약하고 부력·수평 확산이 지배 | 평판 강제대류 상관식 무조건 적용 | 자연대류 및 국소 용제 농도 별도 검증. Cairncross (1997), IS&T 50th Annual Conference, 모델·타원계측 비교, https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/148.pdf |

계수를 기록할 때 material_id, 농도 기준, 온도, 측정 대상(용제/바인더/기체), 막두께, 기판, 건조 이력, 산출법(독립 측정/역적합), 오차, 원문 위치를 필수로 요구한다. 유리화 전환의 보편 T−T_g 경계 허용폭, Deborah 수의 보편 임계값, 기상 물질전달계수의 산업 공통 범위, 스킨 D와 두께의 독립 실측 범위: not found.

## 4. (d) 공개 관측 — 결함과 잔류량의 관계가 뒤집히거나 유의하지 않은 사례

### 4.1 자동차 수성 메탈릭 도료의 직접 층간 이동 사례 (기존 보고서에 없던 원문)

Kazuyuki Tachi (2007), “Mechanism of Aluminum Flake Orientation in Metallic Waterborne Basecoat Applied in Two-Coat Process”, Journal of the Japan Society of Colour Material 80(4), 149–156. Toyota Central Research and Development Laboratories. 일본어 원문: https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf . p.151–152 Fig.3–7의 PDF 페이지 이미지를 확인했다.

1층은 알루미늄편 없는 수성 바니시, 2층은 자동차 은색 메탈릭 수성 도료. Table 1과 §2.2–2.4의 조건: 도장 부스 19.0±0.2°C, RH 47±3%, 도료 공급 1층 360 mL/min, 2층 320 mL/min, 분무시 비휘발분 19.0%, 19.3%, 컨베이어 4.05 m/min. 습윤 상태의 실제 도막과 분무액 조성은 같다고 단정하지 않는다. 각 층 소성 후 두께 7.0–7.3 µm(목표 7.5 µm). 첫 플래시는 1.5, 3, 5, 7, 10, 15 min 또는 80°C 10 min, 2층 후 setting 10 min, 본소성 140°C 30 min. Fig.2의 질량용 스테인리스 박판 도포면적 52 cm², 소성 후 밀도 각각 1.11, 1.18 g/cm³. 해당 실험의 도막 국소 건조 공기 유속, 열처리 상승 이력, 저울 교정 불확도, 개별 패널 반복수 및 CSV: not found. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf

측정량(논문 Eq.1, Eq.4, Fig.1):

$$
NV_{1F}=100 W_{1B}/W_{1F},\quad
NV_D(t)=100W_{DB}/W_D(t),\quad
R=L[30,-60]/L[30,+60].
$$

W_1B, W_1F는 각각 첫 층의 소성 후 및 재도포 직전 도막 질량[g], W_DB와 W_D는 두 층 합계의 소성 후와 2층 도포 후 시점별 질량[g]. NV[%]는 해당 시점의 전체 도막 질량 기준. R은 색차계의 두 기하 조건에서 얻은 밝기 L의 비[1]이며 알루미늄편 평행 배향의 지표이지 핀홀 수·박리 강도가 아니다. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf

| 조건 | 재도포 직전 NV₁F % | 해석: 소성 후 R₂B |
|---|---:|---|
| 1.5 min | 28.5 | 직접 기판 도포보다 높음 |
| 5 min | 약 55 | 조건군에서 최대 |
| 15 min | 약 84.7 | 5 min보다 낮음 |
| 80°C 10 min | 90.6 | 직접 기판 도포와 거의 같음 |

출처: 본문 §3.1, Fig.3–4, p.151. 15 min의 NV는 도표 및 범위 끝점에 근거한 근사이며 원시 숫자표가 아니다. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf

Fig.5는 도포 후 1분 간격으로 R₂를, Fig.6은 두 층의 NV_D를, Fig.7은 t=0으로 외삽한 R₂₀을 보여준다. Fig.12–13은 비휘발분과 전단속도별 점도 자료이며 배향 기작이 바뀌는 약 2 Pa·s의 값은 저자 추정이다. 해당 값은 보편적인 층간 확산/접착 임계점이 아니다. 저자 해석에 따르면 플래시 증가로 2층에서 1층으로 물 등 휘발성분 이동이 증가하지만, 80°C/10 min의 강한 처리에서는 층간 이동이 거의 없는 상태를 추정했다. 그 원인이 높은 NV 자체인지 높은 온도인지 분리되지 않았다. 이 후자의 구분은 공개 본문 p.152에도 명시된다. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf

**시뮬레이터에 미치는 영향(제안).** 다음 층을 도포하면 이전 층의 잔류량이 순간적으로 증가하는 경우를 허용해야 한다. 단층 스킨이 다음 층과 닿은 후에도 공기 경계였다고 가정하면 실패한다. 두 층의 용제 i 질량 m₁ᵢ, m₂ᵢ [kg]에 대해,

$$
\dot m_{1i}=A_{12}J_{21,i},\qquad
\dot m_{2i}=-A_{12}J_{21,i}-A_2J_{g,i}.
$$

A_12는 층간 접촉면적, A_2는 노출면적[m²], J_21은 양수일 때 2층→1층의 순 플럭스, J_g는 공기 방출 플럭스[kg/(m²·s)]. 희석 근사에서는 J_21=k_12(C₂−K₁₂ C₁) [kg/(m²·s)], k_12 [m/s], K_12 [1]; 비이상계에서는 조성·온도별 화학퍼텐셜 차이가 적합한 구동력이 되도록 모델을 교체한다. k_12,K_12의 독립 공개 측정범위: not found. 위 식은 층간 보존을 구현하기 위한 제안이며 Tachi의 광학 결과가 계수를 제공하는 것은 아니다.

추가 연구 Yomo & Tachi (2019), Progress in Organic Coatings 137, 105318, “Improving appearance of 3-coat-1-bake multilayer films on automotive bodies through solvent composition design”는 다층 동시 경화 시 고비점 잔류 용제 및 수축과 평탄화의 관계를 외관 열화와 연결한다. 출판사 초록 확인; 공개 수치 원문, 층별 GC-외관 완전 대응 표 및 측정 불확도: not found. https://doi.org/10.1016/j.porgcoat.2019.105318

### 4.2 층간 접착의 영 결과와 지연된 실패 — 초기 MPa가 비슷하다고 동등하지 않다

Heller, Guth, Schackmann, Kiil & Dam-Johansen (2026; 온라인 2025-09-16), Journal of Coatings Technology and Research 23, 391–401, “Accurate adhesion measurements of silicone-based marine coatings: an optimized pull-off method procedure”. 공개 원문 https://link.springer.com/article/10.1007/s11998-025-01140-5

이 연구는 해양 오염방지 실리콘 계열의 다층 도료로, 자동차의 수분 단독 플래시와 동일하지 않다. 반대 관점의 가치: 덧칠 시간, 접착 파괴 위치, 시험 절차, 후속 환경을 독립적으로 변화시켜 단일 접착력 숫자 또는 단조 시간 법칙이 충분하지 않음을 보였다.

- Fig.3: 시험 절차 개선 전의 산포가 약 25%에서 개선 후 4–8%로 줄었다. 각 시험은 2개 시편에 대한 7–10개 pull-off 관측(시편 내 반복을 독립 패널 반복과 혼동 금지). 상용 3층 시스템은 약 1.40–1.70 MPa 범위.
- Fig.4: primer/tiecoat는 2.08±0.06 MPa 및 tiecoat 내부 응집 파괴, primer/topcoat는 1.32±0.06 MPa 및 주로 계면 접착 파괴. 서로 다른 시스템의 비교다. 소수점 ±는 논문 평균·산포 보고값이지 보편 허용오차가 아니다.
- Fig.4의 동일 계열 3층 시스템에서 tiecoat 덧칠 시간 3 h와 24 h의 접착강도에 유의한 차이를 검출하지 못했지만 24 h 쪽의 topcoat 파괴 양상이 상대적으로 더 응집적이었다.
- Fig.5, Table 3–4: 지정 시간을 넘긴 여러 조합의 초기 접착강도는 대체로 같은 범위. 가장 긴 tiecoat 지연 조건은 초기에도 계면 파괴 우세. 인공 해수 36 g/L, 5일 및 12일 노출 후 일부 지연 조합의 파괴 위치가 primer/tiecoat로 이동했으며 박리 관측이 있었다. 지정 시간 내 시편은 다른 경향을 보였다. 화학반응 전환 및 침수 효과는 저자의 해석이며 잔류 용제 단독으로 원인이 입증된 것은 아니다.
- 계측: Elcometer 510 Model T, dolly 직경 20 mm, 제조사 표시 정확도 ±1%; 개선 시험 인장 응력 상승률 0.1 MPa/s. 시험장치와 전체 방법의 불확도는 다르다. 접착제와 시험 준비에 따라 산포가 달라졌다.

모든 수치와 비교 출처: https://link.springer.com/article/10.1007/s11998-025-01140-5 (Methods, Fig.3–5, Table 3–4). 개별 pull-off 원자료 CSV, 성분별 잔류 용제 paired GC, 차이에 대한 동등성 검정의 사전 마진 및 전체 불확도 예산: not found. 따라서 차이가 유의하지 않았다는 관측을 두 시간의 동등성이 증명되었다고 바꾸어 쓰지 않는다.

정의(제안): σ_pull=F_max/A_d [Pa], F_max [N], A_d=πd²/4 [m²]. d=0.020 m이면 A_d≈3.142×10⁻⁴ m²(기하 계산). 계면 j의 파괴 면적률 f_j=100 A_fail,j/A_d [%]. 접착 강도와 파괴 위치는 별도로 보고한다. 표준 ASTM D4541-22의 공개 설명은 시험 접착제·장치·pull rate·기판·경화시간 등 조건에 따라 결과가 달라지고 가장 약한 면을 파괴한다고 명시한다. 측정값이 바로 특정 계면의 고유 결합력은 아니다. https://store.astm.org/d4541-22.html ; https://link.springer.com/article/10.1007/s11998-025-01140-5

### 4.3 스킨 아래 기포는 잔류 용제만으로 결정되지 않는다

Arai & Doi (2012), European Physical Journal E 35, 57, “Skin formation and bubble growth during drying process of polymer solution”, https://doi.org/10.1140/epje/i2012-12057-2 ; https://pubmed.ncbi.nlm.nih.gov/22772595 . 저자는 스킨 두께, 기포 크기, 용액 압력의 시간 변화를 측정했다. 초록에 따르면 기포는 용제 증기뿐 아니라 용존 공기도 포함하며 핵생성은 스킨 아래 압력 감소의 도움을 받고, 관측한 성장 제한은 주로 용존 공기의 확산이었다. 공개 확인은 초록 수준; 상세 원문 그림 번호, 압력·스킨 두께 원시 계측표 및 불확도: not found.

고정된 잔류 용제량이라도 용존 공기와 기포핵의 조건이 다르면 결과가 다를 가능성을 반증 시험에 포함해야 한다. BASF의 자동차 도장 결함 안내도 갇힌 공기, 다층 두께 및 소성 초기 조건 등을 별개 원인으로 설명한다(제조사 관행 자료, 정량 검증 데이터 아님). https://www.basf.com/eg/en/products/segments/surface_technologies/coatings_solutions/automotive-coatings-defects/craters3

기존 Domnick et al. (2011)의 잔류량 단독 핀홀 가설에 대한 부정적 결과는 위 새 증거와 일치하는 방향이나, 서로 다른 도료와 관측이므로 독립 반복 입증은 아니다. 기존 원문 https://doi.org/10.1016/j.cep.2010.08.021

### 4.4 배터리 전극: 총 잔류량과 기능성 고형분 분포는 다른 상태

Font, Protas, Richardson & Foster (2018), Journal of Power Sources 393, 177–185, “Binder migration during drying of lithium-ion battery electrodes: Modelling and comparison to experiment”. 공개 저자 원고 https://eprints.soton.ac.uk/420266/ ; DOI https://doi.org/10.1016/j.jpowsour.2018.04.097 . 원 논문은 입자 자체의 침강·농축 가설을 다른 실험들이 반박했다는 선행문헌 논의를 제시하고, 입자 안정 슬러리 가정 아래 바인더가 높은 건조율에서 표면에 농축되는 모델을 실험과 정성적으로 비교했다. 정성 일치는 개별 용제 질량과 접착성의 정량 독립 검증이 아니다. 이 연구의 다른 고형분 배합별 계수 전이 검증 및 동일 잔류량에서 기능 수명 정량 비교 원자료: not found.

제안: 다공질 전극에서 용제 q_s와 바인더 분포 지표를 분리하고, 건조용 Pe와 바인더 이동용 Pe의 D를 혼동하지 않는다. Pe_b=v_rec h/D_b, v_rec [m/s]는 표면 후퇴속도, h [m], D_b [m²/s]는 바인더의 유효 확산계수. 이는 축약용 무차원 정의이며 계수의 보편 범위나 임계 Pe는 not found. 근거 https://doi.org/10.1016/j.jpowsour.2018.04.097

### 4.5 공개 데이터 인벤토리 (새로운 증거 중심)

| ID / 저자·연도·출판물 | 원자료 또는 그림 위치 | 계측 불확도 및 자료 한계 |
|---|---|---|
| C1 Vinjamur & Cairncross 2002, J Appl Polym Sci; Ogieglo 2014, 학위논문 | p.312 Fig.11.2 두 유속 잔류 아세톤 곡선(재수록), 원 연구 초록 | 원시 무게값, 정확한 t=0 질량과 % 분모, 기기 오차 not found; 스크린샷 실패로 정량 추출 안 함. https://doi.org/10.1002/app.10141 ; https://ris.utwente.nl/ws/files/6057993/thesis_W_Ogieglo.pdf |
| C2 García-Turiel & Jérôme 2007, Colloid Polym Sci | Fig.1 절대·상대 잔류량 대 막두께, Fig.3 50/200 nm GC 잔류량 대 시간 및 적합선 | GC 6000 Vega, FID. 검출한계 0.01 µg/µL, 시편 총량 0.5 µg 상당. 약 4개 시편/조건, 용액당 3회 GC; 오차막대 SD. 저울 질량감소곡선이 아니라 파괴적 성분 정량. 전체 교정 불확도/CSV not found. https://link.springer.com/article/10.1007/s00396-007-1733-6 |
| C3 Zhang et al. 2010, Macromolecules | Fig.1–2 PMMA 잔류 부피분율/열처리, Fig.3–8 PS 대조, Fig.9 FTIR | NR 상대 q 해상도 0.04, 적합 파라미터 표준불확도 그림에 표시. FTIR 8 cm⁻¹ 해상도, 128회 스캔 평균. as-cast PMMA FTIR 잔류 질량분율 1.2±0.2%. PS 비검출. 공통 LOQ/CSV not found. PDF 화면 호출 실패, 텍스트·그림 설명 사용. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903220 |
| C4 Velaga et al. 2018, AAPS PharmSciTech | Fig.2 TGA 실측 중량감소%, Fig.4 오븐 중량감소%, Table I/II 적합계수; Fig.3/5 건조속도 모델 | Q5000 TGA 시료 25±0.01 mg, 질량·온도 교정 언급, N₂ 50 mL/min. 오븐 AT261 저울, ±0.5°C/±0.02 m/s 조건 제시. 초기 이송 지연, 개별 저울 표준/확대불확도 및 원시 CSV not found. https://doi.org/10.1208/s12249-017-0836-8 ; https://link.springer.com/content/pdf/10.1208/s12249-017-0836-8.pdf |
| C5 Tachi 2007, J Jpn Soc Colour Mater | Table 1, Fig.3–4 재도포 NV 대 배향, Fig.5–6 시간별 두 층 NV 및 배향, Fig.12–13 점도. p.151–152 PDF 이미지 확인 | 부스 및 점도 측정 온도 조건 있음. 저울/색차계 오차와 시편별 원시 표 not found. 실제 NV는 질량 기준 간접 휘발량이며 배향은 외관 지표. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf |
| C6 Heller et al. 2026, J Coat Technol Res | Fig.3 절차 차이·산포, Fig.4 MPa 및 파괴 위치, Fig.5 및 Table 3–4 덧칠 시간/침수/사진 | 제조사 정확도 ±1%, 방법 산포 개선 후 4–8%. 전체 교정 불확도 및 시편별 잔류량 동시 계측 not found. https://link.springer.com/article/10.1007/s11998-025-01140-5 |

공개 데이터의 분모·방법을 구별한다. C1은 잔류율, C2/C3는 성분 잔류량/분율, C4는 습윤 시작질량 기준 감소율, C5는 소성 후 질량 기준 비휘발분, C6는 강도/파괴율이다. 동일 패널의 개별 성분별 질량감소 시계열, 다음 코팅 후 접착강도, 계면별 박리·핀홀 및 전체 계측 불확도를 한 번에 담은 원시 데이터: not found. C1과 C6을 합쳐 가상의 paired 데이터라고 주장하지 않는다.

## 5. (e) 반증 우선 held-out 검증 설계 — 결과를 보기 전에 판정을 잠근다

### 5.1 공개 검증 후보 C4-H: 온도 전이와 초기 관측 누락 시험

선택 근거는 기존 조사 H1(PVA 단순계)와 달리 복합막이며 같은 방법에서 복수 온도의 실측 곡선이 존재하기 때문이다. 공개 보고서: Velaga et al. (2018), https://doi.org/10.1208/s12249-017-0836-8 , Fig.4, Table II. 이 조사에서 이미 공개 결과 요약과 적합 표를 읽었으므로 아래 시험은 개발자가 별도 평가자에게 곡선을 숨기는 재현 검증 후보이지 본 조사자의 진정한 블라인드 검증은 아니다.

| 항목 | 사전 고정할 입력/판정 |
|---|---|
| 재료 및 제작 | HPMC 14 wt%, 물 78 wt%, propylene glycol 1.5%, plasticizers 1.5%, surfactant 2%, sweetener 2%, flavor/color 약 1%(원문 배합의 반올림으로 합계가 정확히 100%라고 강제하지 않음). 교반 500 rpm 2 h, 22–24°C; 습도막 약 650 µm, backing layer Scotchpak, casting 5 mm/s. 원문 Materials and Methods. |
| 보정 자료 | HPMC 오븐 40 및 80°C의 Fig.4 실측점만. 배합과 독립 물성 확보 후 스킨/기막 후보 보정. HPMC 60°C의 Table II 값으로 모델 보정하지 않음. 모든 PVA 데이터는 별도 외삽 시험으로 격리. |
| held-out 입력 이력 | HPMC, 4×10 cm² (0.004 m²), 오븐 공기 60±0.5°C, 0.5±0.02 m/s, 습도 <5%. t=0은 도포 완료, 오븐 진입 이벤트를 별도 기록하고 진입 이후 설정 유지. 공기 압력, 실제 표면 T(t), 개별 시편 m₀와 이송 지연 정확한 기록은 not found; 결과로 역추정하지 않음. 가정한 압력 등은 입력 불확도에 반영. |
| 예측 관측량 | W_loss(t)=100(m₀−m(t))/m₀ [%]. 원문 Fig.4 실측점의 시각만 채점, 모델 적합선이 정답이 아님. 질량 원자료 확보 시 g/m²로 변환. 초기 실측 부재 시간대는 점수 계산에서 제외하되 최초 플럭스의 정확성을 주장하지 않음. |
| 기준 모델 | 지수, 고정 저항, 이력 상태 모형을 같은 보정 자료에서 비교. Hill 식은 동등한 경험 기준으로만 사용. 입력·계수·코드를 고정하고 60°C 전 구간을 동시에 예측. |
| 오류 단위 | e_j=W_pred(t_j)−W_obs(t_j) [percentage point]; MAE/RMSE/최대 절대오차 같은 단위. 중간 체류 t=5 min, 종료 t=10 min는 제안 채점 시점이며 원 그림에 실측점이 있을 때만 사용(없으면 사전 지정한 가장 가까운 실측점). |
| 사전 tolerance | 실제 제품 한계 미제공. 연구용 예시: 종료 2 percentage point, 전 구간 RMSE 3 percentage point, 최대 5 percentage point. 이 숫자는 예비 계약안이지 문헌 규격이 아니다. 사용자 또는 평가자가 결과 열람 전에 승인하고, 관측 불확도를 산출할 수 없으면 inconclusive. |

조건 출처 https://doi.org/10.1208/s12249-017-0836-8 ; 위 평가 방법 및 tolerance는 자체 제안이다. 실제 곡선을 디지타이즈하여 계산하지 않았다.

### 5.2 반드시 추가할 시험 C1-H — 순위 교차를 잃어버리는 모델의 반증

Vinjamur & Cairncross 원문 및 Ogieglo Fig.11.2의 공개 비교를 정성적 challenge set으로 등록한다. https://doi.org/10.1002/app.10141 ; https://ris.utwente.nl/ws/files/6057993/thesis_W_Ogieglo.pdf

- 입력: PMMA–아세톤, 동일 초기 질량과 습도막·기판·온도 조건의 두 시편군, 일정 저속 0.0072 m/s 및 고속 0.50 m/s를 비교. 수치는 재수록 그림 조건이다. 원 논문의 전체 입력이 확보되기 전에는 수치 재현이 불가능하므로 아래 신규 시험에서 온도와 조성을 독립적으로 정한다.
- 출력: 시점별 q_H(t), q_L(t) [g/m²] 및 공통 초기 용제 질량 기준 R_H,R_L [%]. 초기 100–200 s, 후기 5800–7000 s는 재수록 그림의 관측 구간에 근거한 비교 위치. 새로운 실험은 시간영역·표준오차·공기/표면 온도 차이를 사전 기록한다.
- 공개 사례에 기대하는 방향: 초기 Δ=q_H−q_L<0, 후기 Δ>0. 정성적 반례에 실패하는 경우 해당 물질의 운전 최적화에는 단조 모델을 쓰지 않는다. 원 그림만으로는 정확한 Δ, 교차시각, 불확도, 면적당 질량을 채점할 수 없다(not found). 초기 배합/두께/실험 오차를 결과에 맞추어 역추정하지 않는다.

### 5.3 완전한 held-out을 만들기 위한 신규 시험 계약 (미실행)

**목적:** 기존 자료를 이미 읽었기 때문에 진정한 독립 검증은 새 시편과 입력 이력에서 수행한다. 다음 숫자는 장치 안전·재료 승인 후 사용할 연구 설계 예시이며 실제 공정 권고가 아니다. 용제 취급과 환기는 해당 설비 안전절차를 따른다. 가연성 안전 판정에 이 모델을 사용하지 않는다.

| 설계 항목 | 사전 정의 |
|---|---|
| 재료·형상 | 고정된 승인 도료 배치, 비흡수성 평판 한쪽 노출 A=0.0100 m², 보정 두께 50 및 100 µm, 검증 두께 75 µm(예시). 실제 각 시편 질량과 h₀를 측정하여 입력. 미세한 막두께 편차를 숨기지 않음. |
| 보정군 | 낮음/높음 일정 유속 조건에서 별도 시편 사용. 기상 k_g는 순수 용제 또는 알려진 활성도 기준 계측, D/활성도 및 필요시 T_g는 별도 물성 자료. 동일 질량곡선에 전부 자유 적합 금지. |
| 검증군 A/B | 같은 실제 초기 조건, 목표 기체 온도 25°C, 실제 T_f(t) 독립 측정. 예시 유속 0.10 및 0.50 m/s; 0–120 s에는 A 저속/B 고속, 120–240 s에는 A 고속/B 저속, 240–600 s는 양쪽 저속. 총 600 s 및 모든 구간의 온도·기상 용제 농도·실제 유속을 입력. 이력 순서가 다르되 초기 240 s의 풍속 노출 구간 길이는 같음. |
| 추가 검증군 | 같은 75 µm에서 저속 일정 및 고속 일정(각각 600 s)도 결과 봉인. 추가 조건의 풍속은 재료별 안전/적용영역 확인 뒤 고정. 순위 역전이 반드시 나타난다고 가정하지 않음. |
| 예측 출력 | 각 시편 t=0,30,60,120,180,240,300,600 s에서 q_total 및 q_i [g/m²], T_f [°C]. GC는 파괴 시험이므로 종료 시점 및 지정 중간 시각에 별도 matched coupon을 사용. 측정 전 모델 출력 해시 보존. |
| 층간 품질 별도 | 같은 조건으로 다음 도포 후 사전 정의한 본소성 이력. 결함 개수/실제 검사면적 [개/m²], 접착 MPa, 계면별 파괴 면적%. 품질 평가는 잔류량 모델과 분리. 가능한 경우 장기/환경 노출 후 같은 평가. |
| 반복 | 예비 5개 독립 시편/조건을 제안(검정력 보장 아님). 블라인드 평가자가 사전 pilot 산포로 필요한 시편수 산정. 시편 안의 여러 점은 독립 배치가 아니다. |
| 결정 | 동일 입력 history를 스냅샷 후 복원해 동일 결과가 나오는지, 시간간격 Δt/2·Δt/4에서 결과 수렴하는지 확인. 물리량·에너지 수지와 모델 정확도는 별개 시험. |

시험의 동기와 자료: 이력 역전 https://doi.org/10.1002/aic.690481104 ; 층간 이동 https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf ; 접착력과 파괴 위치 https://doi.org/10.1007/s11998-025-01140-5 . 모든 계획값은 자체 제안이다. 실측 결과, 승인된 제품 허용치 및 해당 실험의 정확한 물성: not found.

### 5.4 허용오차와 부정적 결과의 판정

허용치는 모델의 결과를 보기 전 사용 목적과 계측 능력으로부터 정한다. ASME V&V 20 공개 설명 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer 및 JCGM GUM/NIST 불확도 안내 https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty 를 일반 근거로 사용하는 자체 계약이다.

q=1000(m−m_bare−m_p)/A [g/m²]의 관측값에서 모든 질량 단위 kg, A [m²]일 때, 독립 입력 오차의 근사:

$$
u_q^2=(1000/A)^2(u_m^2+u_{\rm bare}^2+u_p^2)
 +(q/A)^2u_A^2+(dq/dt)^2u_t^2.
$$

상관이 있으면 공분산 항을 포함한다. GC 추출 회수율, 검출한계, 환경 흡습, 도막 채취 면적과 반복간 산포를 별도 확인한다. PDF 그림 판독 오차 u_dig 및 입력/수치 오차를 포함하여 동일 단위의 검증 확대불확도 U를 구성한다(중복 합산 금지).

$$
e_j=q_{{\rm pred},j}-q_{{\rm obs},j},\qquad
RMSE=\sqrt{N^{-1}\sum_{j=1}^N e_j^2},
\quad U_j=k\sqrt{u_{{\rm obs},j}^2+u_{{\rm input},j}^2+u_{{\rm num},j}^2+u_{{\rm dig},j}^2}.
$$

e_j, RMSE, U [g/m²]; N은 채점 시점수이며 통계적 독립 반복수가 아니다. k는 포함인자. 허용 한계 ε_end, ε_curve는 다음 공정 의사결정에 영향을 주지 않을 최대 허용 모델 오차에서 산정한다. 예를 들어 제품 기준과 의사결정 여유가 10 g/m²이고 그 중 20%를 모델에 배정하기로 사전 승인했으면 ε_end=2 g/m²(예시). 실제 제품 기준은 not found. 예시값은 문헌에서 가져온 허용치가 아니다.

종료 판정: |e_end|+U_end≤ε_end이면 pass, |e_end|−U_end>ε_end이면 fail, 나머지 또는 U 미확인이면 inconclusive. 곡선은 사전 고정한 RMSE 및 최대오차와 함께 평가한다. 순위 검증에서는 짝의 Δ=q_H−q_L와 그 불확도 U_Δ를 같은 g/m² 단위로 평가한다. Δ_obs−U_Δ>0이면 양의 방향을, Δ_obs+U_Δ<0이면 음의 방향을 확인한다. 그 외에는 방향 미확인이다. 모델이 확정 관측의 반대 방향을 예측하면 rank reversal fail을 기록한다. 실제 양쪽 차이가 동등한지를 주장하려면 별도의 사전 동등성 마진 ε_Δ와 불확도/표본수가 있어야 한다. 불유의 또는 검출한계 미만은 성공이 아니다.

접착강도의 종료 판정도 별도 ε_MPa를 정하고 파괴 면적률의 오차[percentage point]와 결함 밀도 오차[개/m²]를 각각 채점한다. Heller 등의 연구에서 인장강도 평균만으로 취약 계면을 분별하지 못한 사례에 근거한다. https://doi.org/10.1007/s11998-025-01140-5

모든 검증에는 material version, solver/code hash, split ID, 관측 시각, 단위·분모, 사전 ε와 uncertainty budget, 최초 출력 및 실패 로그를 고정한다. 평가를 본 뒤 모델을 개선했으면 새 버전과 새 검증군을 지정한다. 실험 전 모델이 언제 틀릴지 선언하는 것이 보고서의 목적이다. 독립적으로 봉인한 새 데이터의 실제 예측오차, 반복 실험의 재현 성공 여부 및 합격 결과: not found.

## 6. 이산시간 엔진의 실패 방지 계약

다음은 제안이며 기존 코드의 구현 완료를 뜻하지 않는다.

| 실패 | 검사 | 조치 |
|---|---|---|
| 한 스텝에서 잔류가 음수, 클리핑으로 증발/잠열 수지 불일치 | Δm_i를 도막, 기체, 배기/회수 수지에 같은 부호 반대로 기록; 총량 잔차 kg 및 상대잔차 계산 | 보존형 적분과 구간 분할; 값 삭제 금지 |
| 스킨 모델이 송풍 역전을 절대 못 만듦 | C1의 정성 순위, 신규 C1-H 정량 짝, u 변경 순서 시험 | history state 또는 별도 비-Fick 모델; 불합격 재료는 사용 제한 |
| 같은 총량인데 내부 분포가 다른 경우 재도포 상태가 소실됨 | q_l/q_b, 스킨 상태, 기존 층과 새 층 질량을 비교 | 다음 단계에서 새 층을 추가하고 양방향 층간 전달; 총량만 저장하지 않음 |
| 지나친 플래시 시간에 항상 품질 향상 | Tachi Fig.3–4의 중간 최대 및 Heller Fig.4–5의 비단조/지연 파괴 시험 | 잔류량과 외관·접착 제약 분리; 단조 품질 규칙 금지 |
| 검출 미만이 정확한 0으로 학습됨 | 데이터의 LOD/LOQ, 기준질량과 censored flag 검사 | 검열 자료로 기록, 정량오차 미확인시 판정 보류 |
| 같은 조건에서 재현하지 못함 | 모델/계측/시료/시간 이력 분리 확인 | 물성 부족·범위 밖·수치 오류·측정 불충분 상태를 따로 반환 |
| 팬/히터 설정의 순위를 잘못 최적화함 | 잔류오차와 순위오차, 품질 및 에너지를 분리하여 후보간 비교 | 검증영역 밖에서는 자동 제어 최적화 결론을 내리지 않음 |

물리적 동기: https://doi.org/10.1002/app.10141 ; https://doi.org/10.1002/aic.690481104 ; https://doi.org/10.1007/s00396-007-1733-6 ; https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf ; https://doi.org/10.1007/s11998-025-01140-5

제안하는 저장 상태: part_id, face/patch/layer_id, m_i, m_p, q_skin/q_bulk, skin_memory, cure_conversion(반응성이 있을 때), T, h, local gas concentration, 노출/접촉 면적, 기상·물성 버전, 적분 시간과 다음 이벤트, 계측 근거와 유효범위. 질량보존의 스텝 합계는 면적 기준으로 바꾸기 전 kg을 기준으로 한다.

$$
r_i=m_i(t+\Delta t)-m_i(t)+
\int_t^{t+\Delta t}(A J_{g,i}-\dot m_{{\rm source},i})\,dt
$$

r_i [kg]은 단일 도막 질량수지 잔차, Δt [s], source [kg/s]은 재도포 및 다른 층/기판에서 유입되는 질량. 다층 전체 합에서는 내부 전달 항이 서로 상쇄되어야 한다. 모델에 없는 경화 부산물은 source를 0으로 넣어 덮지 말고 미지원 경계를 표시한다. 질량수지 잔차가 0인 것은 정확도 충분조건이 아니다(수학적 정의). 근거가 되는 관측: https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf ; https://doi.org/10.1007/s11998-025-01140-5

## 7. 근거의 결손 및 반대 관점의 한계

- 원 연구 Vinjamur의 개별 시편 초기두께, 완전한 공기 온도 이력, 절대 잔류량과 계측 오차 및 원시 데이터: not found. 초록 및 재수록 그림을 사용했다. 직접 유속 역전의 존재는 중요한 반례지만 임계 풍속 계산은 보류한다.
- 동일 배합의 여러 실험실에서 trapping skinning을 정량 재현한 공개 라운드로빈: not found. PS–톨루엔 연구들은 서로 상충하나 실험 조건을 엄격히 일치시킨 재현 실패는 아니다.
- 모든 도막의 독립 응력수송 계수, 스킨 형성/완화 계수, 층간 이동계수의 보편 범위: not found.
- Perlich, Vinjamur의 비-Fick 연구, Yomo–Tachi, Arai–Doi 등의 일부 출판사 원문은 접근 제한; 확인한 초록 수준보다 강한 주장을 하지 않았다.
- Tachi 논문의 PDF 페이지 이미지는 확인했다. NIST Zhang, Ogieglo 및 Velaga PDF는 화면 조회를 시도했으나 실패했다. 이들 문헌의 접근 가능한 텍스트/표/그림 설명만 사용했으며 그림 수치 전체를 디지타이즈하지 않았다.
- 동일 도막의 성분별 중량 감소 이력, 층간 결함/접착력, 장기 결과, 교정 불확도를 완전히 짝지은 공개 파일: not found.
- 모델의 실제 held-out 계산, 신규 실험, 허용오차 승인, 소프트웨어 구현 및 현장 적용은 미실행. 반례를 보고 후보 및 판정 계약을 설계한 단계이다.
- 반대 증거만 집중하도록 요청받았으므로 효과가 없는 조건이나 부정 결과를 중심으로 선정했다. 이 보고서로 모든 건조 모델의 성공률 또는 실패율을 추정할 수 없다.

## 8. 최종 — 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 변경 결정 | 근거 수준과 출처 URL |
|---|---|
| 고풍속일수록 잔류량 감소라는 단조 최적화를 폐기하고 저속/고속 곡선 교차를 반증 시험으로 등록 | 특정 계 실험 및 모델: https://doi.org/10.1002/app.10141 ; https://doi.org/10.1002/aic.690481104 ; https://ris.utwente.nl/ws/files/6057993/thesis_W_Ogieglo.pdf |
| 표층/내층의 농도 이력 또는 완화 상태를 보존하되 범용 스킨 계수 채택 보류 | 비-Fick 모델, 이론: https://doi.org/10.1002/aic.690481104 ; https://doi.org/10.1002/app.11414 ; https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/4/3174/files/2021/11/pubj10.pdf |
| 초박막 두께 제곱 법칙과 고정 잔류바닥을 보편화하지 않고, GC/NR/FTIR 결과·분모·검출한계를 별도 관리 | 상충 관측: https://doi.org/10.1007/s00396-007-1733-6 ; https://doi.org/10.1021/ma801878j ; https://doi.org/10.1021/ma902168w |
| Hill/지수 적합 R²를 물성 및 운전영역 전이 검증으로 인정하지 않고 초기 이송 지연을 계측 | 실험과 적합의 한계: https://doi.org/10.1208/s12249-017-0836-8 |
| 층간 도포 이벤트에서 기존 층의 재흡수와 새로운 층의 용제 이동을 허용 | 자동차 직접 실험: https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf |
| 잔류량 최소화만으로 외관·핀홀·접착을 최적화하지 않고 품질별 별도 목적함수와 제약 부여 | 외관 비단조, 기포 대체 기작, 다층 외관: https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf ; https://doi.org/10.1140/epje/i2012-12057-2 ; https://doi.org/10.1016/j.porgcoat.2019.105318 |
| 접착강도, 파괴 위치, 장기 노출 결과를 구분; 초기 영 결과를 동등성으로 오해하지 않음 | 다층 실험 및 시험 표준: https://doi.org/10.1007/s11998-025-01140-5 ; https://store.astm.org/d4541-22.html |
| GC 검출한계와 반응 경화 적용 제외 조건을 명시하고 비검출을 0으로 학습하지 않음 | 표준 및 계측 반례: https://store.astm.org/d6886-24.html ; https://doi.org/10.1007/s00396-007-1733-6 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903220 |
| 전극에서는 잔류 용제와 바인더 공간 분포를 별도 검증 | 정성 비교 모델: https://doi.org/10.1016/j.jpowsour.2018.04.097 |
| 진정한 held-out은 새 조건과 새 시편에서 수행, 합격·실패·판정불가 및 순위 실패를 따로 보고 | 공개 검증 후보/반례 및 V&V·계측: https://doi.org/10.1208/s12249-017-0836-8 ; https://doi.org/10.1002/app.10141 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty |
