---
id: M127-webgpt
question_id: M127
domain: manufacturing-processes
source: webgpt
title: 부품 제전의 전위 감쇠와 이온 균형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_IONIZE 행의 공정 모델·실측 연결 한계
---
# M127 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M127 연구보고서 — 도장 전 이온화 처리 후 잔류 정전하의 축약 물리 모델

- 조사일: 2026-11-28
- 대상: 이산시간 제조 시뮬레이터의 도장 전 제전(air ionization / static charge neutralization) 단위 공정. 배터리, 금속 가공, 플라스틱·코팅, 조립 및 취급 라인의 공통 물리 어댑터로 설계한다.
- 조사 방식: 일반 웹 검색으로 국제표준 발행처, 저자 공개 논문 전문, 대학 학위논문 원문, 계측기 제조사 자료, 공공기관 자료를 확인. 딥리서치 미사용.
- 판정 용어: **확립** = 표준 시험 정의, 보존 법칙 또는 해당 조건에서 실험적으로 확인된 결과; **관행** = 장비 평가·현장 측정 관행(보편적 법적 기준 아님); **제안/유도** = 본 보고서의 모델 구현, 역산 및 검증 계약; **조건부/논쟁** = 특정 조건에서만 성립하거나 이론·측정의 해석이 일치하지 않는 주장; **not found** = 이번 조사에서 확인하지 못한 증거. 문헌의 수치를 서로 다른 물질·장비·형상에 무조건 이식하지 않는다.

## 0. 결론 및 채택 판정

**1순위: 위치별 오프셋을 갖는 1차 RC 감쇠 모델, 2순위: 포화전류를 포함한 비선형 등가회로, 3순위: 차폐가 큰 부품을 위한 표면 구역별 모델과 필요시 이온 수송 모델.**

기본 모델의 상태는 부호 있는 전위 V 또는 자유전하 q이며, 조작변수는 이온화기 종류·운전상태·거리·국소 풍속·분사 방향·노출시간이다. 잔류량을 무조건 0으로 수렴시키지 않고 위치별 평형 전위 B(ion balance/offset)를 남긴다. 실제 장치에서는 이온 공급에 한계가 있어 높은 전위에서 전류가 포화될 수 있다. Crowley, Leri, Dahlhoff, Levit(2004), *Journal of Electrostatics* 61(2), 71–83은 전압을 인가한 판에서 측정한 전류로 R, B, 포화전류를 추정하고 CPM 감쇠시간과 비교했다. https://doi.org/10.1016/j.elstat.2003.11.006 ; 저자 공개 전문 https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control

| 모델 등급 | 적용 대상 | 상태·계수 | 현재 권고 |
|---|---|---|---|
| M0 | 접지된 금속, 이온화기 OFF 대조 | q, C, 접지/누설 저항 | 접지와 자연 감쇠를 먼저 분리 |
| M1 | 고정 형상, 안정된 양극성 이온 환경 | V, B, k | 조건부 채택, 최소 구현 |
| M2 | 고전압 또는 이온 공급 제한 | V, R, B, I_sat | 독립 I–V 실측이 있을 때 채택 |
| M3 | 절연체, 복잡한 후면·홈·지그 차폐 | q_j, C_ij, 국소 R/B/I_sat | 구역별 실측 후 적용 |
| M4 | 공간전하·펄스·유동과 전기장의 강한 결합 | n_+, n_-, 전위장, 유속장 | 외부 해석 또는 별도 고충실도 모듈 |

근거: IEC 61340-4-7:2025 https://webstore.iec.ch/en/publication/68397 ; Crowley 등(2004) 위 DOI 및 저자 공개 전문; Ohsawa(2005), *Journal of Electrostatics* 63, 767–773 https://doi.org/10.1016/j.elstat.2005.03.043 ; 공개 본문 https://www.academia.edu/81531325/Modeling_of_charge_neutralization_by_ionizer

**중요한 제한:** 공개 자료에서 표준 도전판의 감쇠시간과 오프셋은 확보했지만, 실제 도장 대상의 3차원 형상·재료·습도·국소 풍속·양극성 전류·도장 직전 잔류전하를 동일 실험에서 모두 제공한 원시 데이터는 **not found**. 따라서 현 단계의 판정은 '구현 가능한 문헌 근거 모델'이지 '실제 도장품 독립 정확도 검증 완료'가 아니다.

## 1. (a) 공정 경계 및 계측량

### 1.1 공정 경계와 가정

입력: 앞 공정의 마찰·박리·취급 후 이온화 전 부품의 전하/표면전위 분포, 부품 재료와 형상, 지그 접지 상태, 이온화기와 공기의 운전 이력. 시작 시점은 부품이 유효 이온화 영역에 들어오는 순간, 종료 시점은 영역을 벗어나는 순간이다. 도장 바로 직전의 최종 측정은 이동 구간의 재대전과 자연 누설까지 별도로 반영한다. 전하 제거와 먼지 제거, 도료 액적의 의도된 전기적 대전, 도막 경화, 도막 두께·부착성은 별도 공정으로 분리한다. 이 경계 및 데이터 인터페이스는 본 보고서의 설계 제안이다.

접지된 도체는 접지를 통한 전하 이동이 기본이고, 접지가 곤란한 절연체나 고립 도체에는 공기 이온화가 사용된다. IEC 61340-4-7의 도전판은 반복 가능한 시험용 대리물로서, 실제 절연체에서 측정되는 국소 전위 및 자유전하와 일대일 동일하지 않다. IEC 61340-2-1 역시 표면 코로나 대전법과 금속판 방전법의 측정 결과가 동등하지 않을 수 있음을 명시한다. https://webstore.iec.ch/en/publication/68397 ; https://webstore.iec.ch/en/publication/76893 ; https://www.iteh.us/catalog/standards/iec/d4ff0b27-0b88-4e0b-97a3-6c5ff820fce0/iec-61340-4-7-2010

가정: 양극성 공기 이온화 장치, 시험 동안 대기압 근방, 고정되거나 알려진 부품 자세, 도장 분사 전 분리된 구간을 대상으로 한다. 폭발성·인화성 분위기, 고전압 도장 설비 자체의 안전 판정은 모델 범위 밖이다. IEC 시험은 인화성 물질 등의 적용을 제외한다. 미국 OSHA 29 CFR 1910.107(c)(9), (d), (h), (i)는 해당 도장 설비에서 접지·환기·승인 장비 등을 요구한다. 이 규정은 미국 관할 예시이며 국내 법령 및 방폭 적합성의 대체가 아니다. 특정 실제 공장의 방폭 구분·허용 잔류전위·국내 적용 규정 판정은 **not found**(공장 정보 없음). https://webstore.iec.ch/en/publication/68397 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107

### 1.2 표준 CPM 시험 정의

IEC TC101, IEC 61340-4-7:2025(3판, 2025-08-19) 및 EOS/ESD Association ANSI/ESD STM3.1-2024가 기준이다. ESDA는 두 시험 체계의 기술적 동등성을 설명한다. IEC 공개 미리보기 §4, §5, 표 1에서 다음 시험 조건을 확인했다. 세부 Annex 전체 유료 원문을 열람한 것으로 간주하지 않는다. https://webstore.iec.ch/en/publication/68397 ; https://www.esda.org/store/standards/product/264/ansiesd-stm3-1-2024/ ; https://standards.iteh.ai/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025

| 항목 | 측정 정의와 기록 |
|---|---|
| 표준판 | 15.0 ± 0.1 cm × 15.0 ± 0.1 cm, 시험회로 포함 정전용량 20 ± 2 pF |
| 양극 감쇠 | +1000 V에서 +100 V에 도달하는 시간 D_+ [s] |
| 음극 감쇠 | −1000 V에서 −100 V에 도달하는 시간 D_- [s] |
| 오프셋 B | 판을 순간 접지·영점 확인하고 고립시킨 후 이온화 환경에서 기록한 전압 [V] |
| 시간창 | 표 1의 실내·작업대·층류장치 1–5 min, 압축가스 건/노즐 10 s–1 min. 펄스 장치는 피크 오프셋도 기록 |
| 시험 조건 | 감쇠 및 오프셋을 장비 조정 없이 동일 조건에서 측정. 온도, 습도, 풍속 등과 위치를 기록 |
| 위치 | 장치 유형별 지정된 측정점. 예: 실내 장치 권고 거리 1.5 m; 작업대 장치는 규정된 12 측정점 |

출처: 위 IEC 2025 미리보기 §4, §5.1–5.5, 표 1, 그림 5–17. https://standards.iteh.ai/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025 ; https://standards.theiteh.com/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025

위의 ±100 V는 감쇠 측정을 위한 종료 전압이지 실제 도장 합격 전압이 아니다. ±35 V 등의 전자산업 ESD 관리값도 자동 도장 기준으로 사용하지 않는다. 설치 목적에 맞는 시험 변경을 IEC가 허용한다. 에어 어시스트 바 등 일반 STM3.1에 명시되지 않은 형식은 ANSI/ESD SP3.5-2020을 추가 검토한다. https://webstore.iec.ch/en/publication/68397 ; https://www.esda.org/store/standards/product/304/ansiesd-sp3-5-2020/

### 1.3 실제 부품과 유틸리티의 측정 계약(제안)

| 계측 필드 | 기호·SI 단위 | 방법/기록 기준 |
|---|---|---|
| 부품 입구·출구 전위 | V_in,j, V_out,j [V] | 비접촉 정전전압계/교정된 전계계, 동일 자세·거리·기준전극에서 부호와 표면 구역 ID 기록. 이온화 중 유도 영향을 구별하기 위해 이온화 영역 밖에서도 측정 |
| 표면 전계 | E_j [V/m] | 전계계 원시값을 별도 보존. 실제 형상에서 E×거리로 단순 V 환산 금지; 해당 계측기/형상 교정이 있는 경우만 |
| 자유전하 | q [C], 표면 자유전하 밀도 σ_f [C/m²] | 적합한 고립 도체의 C 실측과 V 사용, 또는 전하량 계측 별도 시험. 절연체에서는 국소 전위 분포와 구역 모델 사용 |
| 거리 | d_j [m] | 유효 방출면 또는 노즐 기준점에서 해당 표면 구역까지 거리 및 방향. 계측기-부품 거리와 이온화기-부품 거리 구별 |
| 입사 방향·차폐 | θ_j [rad], 형상/지그 ID | CAD 면 법선과 노즐/기류 방향, 차폐물 및 접지 상태, 앞·뒤·홈·모서리 위치 기록 |
| 풍속 | u_j [m/s] | 부품 또는 CPM 설치 위치의 국소 풍속과 방향을 교정된 풍속계로 측정. 팬의 명목 유량과 구별 |
| 가스 유량·압력 | Q [m³/s], p [Pa] | 유량계·압력계로 실측, 표준상태 유량이면 기준 압력·온도 및 절대/게이지 구별 |
| 전력·에너지 | P [W], E_el [J] | 장치 실입력 계측, 노즐 압축공기 유틸리티는 별도 원장 |
| 온습도 | T [K 또는 °C], RH [%] | 위치·시간별 기록; 센서 모델 및 불확도 포함 |
| 시간·라인 속도 | t [s], v_line [m/s] | 트리거·PLC·엔코더 등 시각 동기, 이동 경로, 실제 장치 ON 구간과 다음 공정까지 이동시간 |
| 파형 및 관리 | f [Hz], duty [%], 상태 | AC/DC/펄스 구분, 모드, 방출기 청소·노후·필터·지그 ID, 고장 이력 |

근거: IEC 61340-4-7:2025 §5의 설치 위치·환경 기록 https://standards.iteh.ai/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025 ; IEC 61340-2-1 재료 측정 https://webstore.iec.ch/en/publication/76893 ; Crowley 등의 실제 유량계·위치별 I–V 실험 https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control ; Noras와 Pritchard의 인접 전하/용량 결합 시험 https://doi.org/10.1016/j.elstat.2005.07.004 ; 동일기연 현장 전계계 사양 https://www.dongiltech.co.kr/application/detail.php?acat_no=1&cat_no=35&scroll=true . 구체적인 전계계 설치·동기화·ID 스키마는 공학 설계 제안이다.

가령 일정 노출 구간 길이 L [m]과 속도 v_line > 0에서 t_exp = L/v_line [s]이다. 변속이나 차폐 상태 변경 시 각 시간 구간에서 실제 노출을 누적한다. 유틸리티 소비는 E_el = Σ P_i Δt_i [J], W_air = Σ Q_i Δt_i [m³, 기록한 유량 기준 상태], 각각을 처리 수량 N_parts로 나누어 J/part, m³/part를 구한다. 공유 장치는 실제 가동 원장과 부품별 배분 원장을 구분한다. 이는 단위·정의로부터 유도한 제안이며, 전력이나 공기 사용량으로 이온 전류를 계산하는 장비 독립적인 효율 계수는 **not found**.

## 2. (b) 지배방정식과 차폐

### 2.1 확립된 물리: 전하 보존 및 이온 전도

고정 형상의 고립 도체를 정전용량 C [F]로 나타낸다. 전위 기준은 접지이고 외부 인가 전기장이 무시되거나 보정되었다고 가정한다.

$$q=CV,\qquad {dq\over dt}=I_{in},\qquad C{dV\over dt}=I_{in}.$$

q [C], V [V], I_in [A]는 부호 있는 순 유입 전류이다. 이는 전하 보존 및 용량 정의이다. 이동·차폐로 C가 변하면 d(CV)/dt = I_in, 따라서 C dV/dt + V dC/dt = I_in이며, 외부 전계가 유도하는 전위는 따로 고려한다. 관련 실험 회로 근거: Crowley 등(2004) 식 (4)–(6) https://doi.org/10.1016/j.elstat.2003.11.006 ; https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control

IEC 61340-4-7:2010 공개 Annex A.2–A.5의 이론 설명에서, 이온 이동도 μ [m²/(V·s)], 전하 기본량 e [C], 이온 수밀도 n_± [m⁻³]에 대해 다음 관계를 확인했다.

$$\mathbf w_\pm=\pm\mu_\pm\mathbf E,\qquad \lambda_\pm=e n_\pm\mu_\pm,\qquad \mathbf J_\pm=\lambda_\pm\mathbf E.$$

w는 전기장에 의한 드리프트 속도 [m/s], E는 전계 [V/m], λ는 극성별 전도도 [S/m], J는 관습적 전류밀도 [A/m²]다. 물체가 한 극성의 반대 이온을 받아 중화되고, 전기장이 모두 일정 전도도의 이온화 공기 중에 존재하는 이상적 한계에서

$$\tau_\pm={\epsilon_0\over\lambda_{\mathrm{opposite}}},\qquad q(t)=q(0)e^{-t/\tau_\pm}.$$

ε_0는 진공 유전율 [F/m], 여기서는 공기의 유전율 근사이다. IEC 구판 Annex는 이 전제가 실제로 거의 충족되지 않는다는 점과 이온 고갈 및 전기장 억제 효과를 함께 설명한다. 따라서 λ_total = λ_+ + λ_- 를 모든 물체의 중화율에 기계적으로 사용하면 안 된다. 이온 수밀도만으로 전도도도 결정되지 않는다. 최신판 Annex A에는 중화율, 이온 고갈, 차폐/공기 장애 및 CPM과 실제 물체의 관계가 포함되어 있으나 전체 본문 확인은 **not found**. https://www.iteh.us/catalog/standards/iec/d4ff0b27-0b88-4e0b-97a3-6c5ff820fce0/iec-61340-4-7-2010 ; https://standards.iteh.ai/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025

### 2.2 M1: 오프셋을 갖는 선형 등가회로

유효 저항 R_i [Ω], 유효 전도 G_i=1/R_i [S], 이온화 OFF 상태의 접지/누설 전도 G_g [S], 이온화 자체의 평형 전압 B_i [V], 마찰 등의 순 전하 주입 I_gen [A]를 둔다. 아래 부호 정의는 본 보고서에서 정했다.

$$C{dV\over dt}=-G_i(V-B_i)-G_gV+I_{gen}.$$

$$k={G_i+G_g\over C}\ [s^{-1}],\qquad B={G_iB_i+I_{gen}\over G_i+G_g}\ [V].$$

$$V_{n+1}=B_n+(V_n-B_n)\exp(-k_n\Delta t_n).$$

각 시간 구간에서 C, G_i, G_g, B_i, I_gen가 일정하다는 가정 아래 위 갱신식은 해석적 정확해이다. k=0이면 V_{n+1}=V_n+I_gen Δt/C. 이온화가 꺼졌다고 해서 전위 또는 자유전하를 0으로 만들지 않는다. 기하 변경 시 전하 보존을 먼저 적용하고 새로운 C로 V를 계산한다. 이온화 후 운반 단계에서 접촉·박리로 발생한 전하는 별도 입력 이벤트로 반영한다. Crowley 등(2004)의 저항·전압원 등가회로에서 확장한 제안이며 장치별 검증이 필요하다. https://doi.org/10.1016/j.elstat.2003.11.006

초기 V_i에서 같은 쪽의 목표 V_f로 가는 시간:

$$D(V_i,V_f;B,k)={1\over k}\ln{|V_i-B|\over|V_f-B|}.$$

단, V_f가 V_i와 B 사이에 있어야 하며 B=V_f이면 점근적으로만 접근하고 B가 목표 바깥에 있으면 해당 목표에 도달하지 않는다. 측정시간 내 미도달은 우측 검열로 기록한다(임의 큰 시간이나 0으로 대체 금지). B=0, |V_f|=0.1|V_i|이면 D_90=ln(10)/k. 여기서 90%는 초기 전압 크기 대비 감소량을 뜻하며, 실제 전하 감소량은 C가 고정되고 외부 전계가 없을 때만 동일하다.

극성별 CPM 데이터에서 k를 역산하는 식:

$$k_+={\ln(|1000-B|/|100-B|)\over D_+},\qquad k_-={\ln(|-1000-B|/|-100-B|)\over D_-}.$$

B가 해당 임계 전압을 통과할 수 있는 경우에만 계산한다. 서로 다른 k_+, k_-는 V-B의 부호에 따라 선택하며 양극 초기 전하는 주로 음이온 공급으로, 음극 초기 전하는 주로 양이온 공급으로 중화된다. B는 평균 유입 이온 수의 단순 차이가 아니라 전류가 0이 되는 관측 전위이다. 이온화 후 오프셋을 0으로 강제하는 모델은 작은 전위 영역에서 과대 중화 또는 재대전을 설명할 수 없다. 식의 근거: Crowley 등 식 (1), (4)–(8), IEC 시험 정의. https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control ; https://www.esda.org/store/standards/product/264/ansiesd-stm3-1-2024/

### 2.3 M2: 포화전류를 포함한 비선형 회로

Crowley 등(2004)은 양극성 이온화기에서 측정한 I–V를 저항 R, 오프셋 B 및 포화전류 I_s의 함수로 적합했다(식 2–3). 본 모델에서는 음극·양극을 대칭으로 확장할 수 있도록 포화전류의 크기를 양수로 정의하고 부호는 전위차에 부여한다. 원 논문의 한 극성 가지 표현에서 유도한 확장식이다.

$$x=V-B,\qquad I_{out}(V)={x/R_s\over 1+|x|/(R_s I_{sat,s})},\qquad C\dot V=-I_{out}(V).$$

s = sign(x); R_s [Ω]는 극성별 유효저항, I_sat,s [A]는 해당 극성의 포화전류 크기, I_out [A]는 부호 있는 순 유출전류이다. B, R_s, I_sat,s가 일정하고 누설/재대전이 없을 때 x의 부호는 유지된다. y=|x| [V]로 두면:

$$D=R_sC\ln(y_i/y_f)+{C(y_i-y_f)\over I_{sat,s}}.$$

$$R_sC\ln(y_n/y_{n+1})+{C(y_n-y_{n+1})\over I_{sat,s}}=\Delta t.$$

단조 방정식의 양의 해를 이분법 등으로 계산하면 오프셋을 넘어서는 수치 오버슈트를 피할 수 있다. y=0은 평형으로 유지한다. 접지/재대전 동시 입력 시 일반 전하 보존식을 수치 적분하되, 독립된 OFF 시험으로 G_g를 식별한다.

포화 무시의 정량적 스크리닝(제안): η=|V-B|/(R_s I_sat,s). 선형식 대비 비선형 전류 비율은 1/(1+η), 선형 전류의 상대 감소는 η/(1+η). 예를 들어 허용 감소 10%를 사전에 정한다면 η≤1/9인 전압 범위에서만 선형 모델을 후보로 둔다. 이는 모델 내부 수학 기준이지 검증된 실제 장비 허용치가 아니다. 포화 또는 고전계 전류 증가에 대한 원 근거는 Crowley 등(2004), 그림 2–5와 식 2–8. https://doi.org/10.1016/j.elstat.2003.11.006 ; https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control

**식별성:** 단일 D와 B로는 R과 I_sat를 동시에 고유하게 식별할 수 없다. 전압 구간이 서로 다른 감쇠시간 또는 독립적인 BPM(biased-plate monitor) 전압–전류 곡선이 필요하다. BPM에서 판을 여러 전압으로 유지하고 전류를 측정하여 B 부근 기울기에서 G=∂I_out/∂V, I_out=0인 전압에서 B, 고전위 포화 구간에서 I_sat를 추정한다. 원 논문은 같은 판·배치에서 BPM과 CPM을 비교했다. https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control

### 2.4 M3: 기하 차폐·복잡한 표면

전하가 표면 여러 곳에 갇혀 있거나 상·하부/앞·뒤에 다른 이온 환경이 있으면 단일 V를 전체 부품에 적용하지 않는다. CAD 면을 유사한 거리·유동·차폐·재료·접지 조건으로 묶은 구역 j별로 q_j를 소유한다. 부호 있는 유효 평형 B_j와 전도 G_j, 필요한 경우 포화전류 I_sat,j를 가진다.

$$G_j=S_{G,j} G_{ref}(d_j,u_j,\theta_j,T,RH,\mathrm{mode}),$$

$$I_{sat,j}=S_{I,j} I_{sat,ref}(d_j,u_j,\theta_j,T,RH,\mathrm{mode}).$$

$$\dot q_j=-I_{out,j}(V_j-B_j)-G_{g,j}V_j+I_{gen,j}+\sum_{l\ne j}G_{jl}(V_l-V_j).$$

여기서 I_out,j는 2.3절과 같은 함수에 전위차를 인자로 주거나 선형이면 G_j(V_j−B_j)로 사용한다. G_jl [S]는 표면/체적 전도 결합이다. 고립된 독립 구역의 근사에서 q_j=C_j V_j, 상호 용량이나 외부 유도장이 중요하면 q_j=Σ_l C_jl(V_l−V_ext,l)와 같은 일관된 정전계 용량 관계(또는 전위계수 행렬)를 사용한다. C_jl는 선택한 기준전극과 부호 규약에 맞춰 계산한다. 개별 q_j 합으로 전체 자유전하를 산출하되 구역 내부의 양·음 전하 상쇄가 관측되지 않을 수 있어 max |V_j|도 별도로 남긴다.

S_G, S_I는 **측정된 차폐 비율**로 정의한다. 예: S_G=G_shielded/G_open(같은 이온화기, 기준 거리, 풍속, 온습도, 극성), S_I=I_sat,shielded/I_sat,open. 일반적인 감쇠 차폐를 가정한 0–1 범위는 설계 초기 가정일 뿐이며 형상에 의한 유동 집중 또는 전기장 변화로 비율이 1을 넘을 수 있어 실측을 우선한다. B_j를 S_G만 곱해 계산하지 않는다. 양·음 이온 전달이 다르게 차폐될 수 있기 때문이다. 차폐 비율의 기계 독립적인 문헌 수치, 홈 종횡비/개방률만의 보편 함수 및 특정 도장품의 국소 C_j 데이터는 **not found**.

구현 계층: CAD에서 전면/후면/홈/지그 접촉면/측면을 구분하고, 광선 가시성은 측정 위치를 정하는 특징량으로만 사용한다. 이온은 전계와 대류·확산에 의해 이동하므로 광선 차단=이온 전류 0으로 해석하지 않는다. 실제 국소 CPM/BPM 결과 또는 대표 쿠폰 결과에 따라 모델 계수를 추정한다. 여러 노즐의 독립 전류 합은 상호 전기장과 이온 재결합이 약하다는 가정 아래만 허용한다. 근거: IEC 구판 Annex A.5의 field suppression 및 ion depletion https://www.iteh.us/catalog/standards/iec/d4ff0b27-0b88-4e0b-97a3-6c5ff820fce0/iec-61340-4-7-2010 ; IEC 최신판 Annex A 목차의 airflow obstruction 및 실제 물체 항목 https://standards.iteh.ai/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025 ; Noras와 Pritchard(2006) https://doi.org/10.1016/j.elstat.2005.07.004 ; Ohsawa(2005) https://doi.org/10.1016/j.elstat.2005.03.043 . 위 구역식과 S 정의는 본 보고서의 축약 설계안이며 해당 논문에서 이 형태로 검증했다는 뜻이 아니다.

### 2.5 M4: 이온 수송으로 승격하는 경우

Atsushi Ohsawa(2005), *Journal of Electrostatics* 63(6–10), 767–773의 1차원 유체 모델 식 6–10은 이온 연속방정식, Poisson 방정식 및 물체의 회로 방정식을 연결한다. 일반화된 3차원 수송식은 다음과 같다(여기서 생성·벽면 손실 항은 공정 확장 항).

$$\boldsymbol\Gamma_\pm=n_\pm(\mathbf u\pm\mu_\pm\mathbf E)-D_\pm\nabla n_\pm,$$

$$\partial_t n_\pm+\nabla\cdot\boldsymbol\Gamma_\pm=S_\pm-\alpha n_+n_--L_\pm,$$

$$-\nabla\cdot(\epsilon\nabla\phi)=e(n_+-n_-),\qquad \mathbf E=-\nabla\phi.$$

$$I_{ion,j}=e\int_{A_j}(\boldsymbol\Gamma_+-\boldsymbol\Gamma_-)\cdot\mathbf n_{into\,part}\ dA.$$

Γ [m⁻² s⁻¹]는 이온 개수 플럭스, u [m/s]는 공기 속도, D_± [m²/s]는 이온 확산계수, S_±와 L_± [m⁻³ s⁻¹]는 생성 및 별도 손실, α [m³/s]는 양·음 이온 재결합계수, φ [V], ε [F/m], A_j [m²], n_into part는 공기에서 부품으로 향하는 단위 법선이다. 고정 도체의 표면은 전위 경계, 절연체의 표면은 자유전하 및 유전 경계, 지그·접지체는 해당 전기적 경계로 처리한다. 실제 표면 흡착/반사·벽 손실 경계계수의 도장 환경 실측 범위는 **not found**. 인가 전계가 있는 장치에서는 측정 전류 중 변위전류와 실제 수집 전하의 구별이 필요하다. https://doi.org/10.1016/j.elstat.2005.03.043 ; https://www.academia.edu/81531325/Modeling_of_charge_neutralization_by_ionizer

공기 이동에 따른 손실을 축약하려면, 잘 혼합된 일정 속도 유동 요소에서 양·음 밀도가 같고 다른 손실이 없다는 가정 아래 dn/dt=−αn², 따라서 n(d)=n_0/(1+αn_0 d/u)이다. u>0, d [m], n_0 [m⁻³]. 이는 재결합식의 해석적 유도이며 실제 분사기 성능식으로 검증된 것은 아니다. 확산·벽 손실·비대칭 농도·유동 재순환·펄스가 중요하면 별도 수송 모델이 필요하다. 재결합의 근거: Franchin 등(2015), *Atmospheric Chemistry and Physics* 15, 7203–7216 https://doi.org/10.5194/acp-15-7203-2015 ; Zauner-Wieczorek, Curtius, Kürten(2022), *Atmospheric Chemistry and Physics* 22, 12443–12459 https://doi.org/10.5194/acp-22-12443-2022

## 3. (c) 공개 계수와 실험 조건, 유효 범위

### 3.1 독립 I–V 측정에서 얻은 계수 (핵심 근거)

Crowley, Leri, Dahlhoff, Levit(2004), *Journal of Electrostatics* 61(2), 71–83. 저자 공개 전문(표 1, p.76; 식 2–8, pp.75–79)을 확인했다. 장치 종류는 팬, 압축공기, 주변 기류/대상 전기장에 의존하는 이온화기 등이고, CPM을 BPM으로 전환해 동일 판·형상·위치를 유지했다. 대상 장치들은 양·음 이온을 동시에 생성하는 유형이었다. https://doi.org/10.1016/j.elstat.2003.11.006 ; https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control

| 계수 | 원문 표 1에 있는 값의 범위 또는 예 | 단위/해석 |
|---|---|---|
| R | 표 1 최소 1.28, 최대 72.8; 저자 본문 대략 1–100 | GΩ. 실제 I–V 적합값 |
| I_sat | 8.1–343(결측 제외) | nA. 표 1 포화 전류 매개변수 |
| B_fit | −84.5–+301 | V. I–V 외삽 오프셋이며 실제 안정 CPM 오프셋 범위가 아님 |
| 대표 행 afgun | R=4.7, B=−9.4, I_sat=111 | GΩ, V, nA |
| 대표 행 inline6in | R=15.3, B=16.3, I_sat=8.1 | 같은 단위 |
| 대표 행 ovhdnewpts | R=1.73, B=−13.7, I_sat=343 | 같은 단위 |

출처: https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control (Table 1, p.76). 행 코드는 논문 원문 식별자이다. 1–10 kV의 높은 전압에서 얻은 적합 오프셋은 저전압 직접 측정과 달라질 수 있다고 저자들이 지적했으며, 일부 장치에서 I_sat 결측은 고전위에서 포화 대신 전류가 더 급증했기 때문이다. 장치별 온습도·정확한 거리 및 교정 불확도를 모든 행에 연결한 원시 메타데이터는 **not found**.

변환값(본 보고서 유도): C=20 pF에서 R=1.28–72.8 GΩ이면 RC=0.0256–1.456 s, k=0.687–39.06 s⁻¹. 이것은 저전위 선형 저항의 시정수 범위이지 포화를 포함한 실제 ±1000→±100 V 감쇠시간 범위가 아니다. 실제 장비 전체를 포괄하는 안전한 사전분포도 아니다.

예제: afgun의 논문 계수를 사용해 +1000→+100 V를 예측하면 선형 항은 0.02×4.7×ln(1009.4/109.4) ≈0.209 s, 포화 항은 18/111≈0.162 s, 합계 약 0.371 s이다. 이는 논문 매개변수로 계산한 모델 예측이며 해당 행의 독립 CPM 관측값이 아니다. 포화가 무시될 수 없는 구체적 예다.

### 3.2 공기유량에 대한 실험적 관계

동일 논문 §5, Fig.7–8, 식 (10)–(11): 호스 끝 이온화기에서 공기압을 0에서 최대 약 400 kPa까지 바꾸고 실제 체적유량을 로터미터로 측정했다. 350 V 바이어스에서 관측된 전류의 적합식은

$$i_{350}[\mathrm{nA}]=9.0\, (Q[\mathrm{cfm}])^{1.64},\quad D[\mathrm{s}]\approx23.9/i_{350}[\mathrm{nA}].$$

차원 혼동을 막기 위해 Q/(1 cfm)처럼 무차원 비율을 제곱하며, 1 cfm=0.4719 L/s라는 논문 변환을 사용한다. Fig.7의 표시 범위는 대략 0–3 cfm(0–1.42 L/s). 계수 9.0과 1.64는 이 특정 장치 실험에서 나온 적합값이고 23.9의 단위는 nA·s이다. Fig.8의 감쇠시간은 BPM 전류와 별도 CPM 운전에서 측정되었다. 계수 신뢰구간, 개별 점의 원시 CSV, 다른 압축 노즐로의 외삽 허용범위는 **not found**. 무풍일 때 이 호스 장치는 전류 0이었지만, 모든 이온화기가 무풍에서 효과가 없는 것은 아니다(아래 Bae 시험). https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control

이온화기 전력 P를 k에 선형 비례시키지 않는다. Bae(2023)의 장치 실험 §2.3.3.1 Fig.2-16(b),(c)는 10/20/40 W 및 10/20/30 cm 조건에서 단일 슬롯 공급 전력 증가와 슬롯 개수 증가가 서로 다른 효과를 냈음을 보고한다. 이 관찰은 해당 마이크로파 장치에 한정된다. 실제 전력·송풍→R,B,I_sat의 보편적인 공동 함수는 **not found**. https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf

### 3.3 이온 이동도 및 재결합계수

| 계수 | 공개 값 및 측정/적용 조건 | 증거 등급 |
|---|---|---|
| μ | 보통 공기 이온 약 1–2×10⁻⁴ m²/(V·s), IEC 61340-4-7:2010 Annex A.2 | 표준 구판의 이론적 대표 범위, 도장 공기 실측 아님 |
| α | 1.5 ± 0.6×10⁻¹² m³/s, 5°C, RH 40% | Franchin 등 CERN CLOUD 실험 |
| α | 2.3 ± 0.7×10⁻¹² m³/s, 20°C, RH 40% | 같은 실험 |
| α | 관행값 1.6×10⁻¹² m³/s, 2022 리뷰 권고 표준조건 값 1.7×10⁻¹² m³/s | 조건부 문헌 대표값 |
| 실제 도장 부스의 μ, α, n_± 및 벽면 수집계수 | not found | 현장 검증 필요 |

출처: IEC 구판 Annex A.2 https://www.iteh.us/catalog/standards/iec/d4ff0b27-0b88-4e0b-97a3-6c5ff820fce0/iec-61340-4-7-2010 ; A. Franchin 등(2015), *Atmospheric Chemistry and Physics* 15, 7203–7216, https://acp.copernicus.org/articles/15/7203/2015/ ; M. Zauner-Wieczorek, J. Curtius, A. Kürten(2022), *Atmospheric Chemistry and Physics* 22, 12443–12459, https://acp.copernicus.org/articles/22/12443/2022/

CLOUD 실험은 −55~20°C, 0~70% RH 및 2~100 cm⁻³ s⁻¹의 이온 생성률을 다뤘다. 0°C 아래 모델 불일치 및 습도 의존성도 관찰했다. 해당 값은 대기 소이온 재결합의 독립 측정 근거이지만 고농도 코로나 근접장, 용제 미스트나 분진이 있는 도장 장치의 실측치가 아니다. 이 값으로 유효 k를 직접 확정할 수 없다. https://doi.org/10.5194/acp-15-7203-2015

### 3.4 모델 실패 영역 및 승격 규칙

| 상황 | 문헌이 확인한 내용 | 시뮬레이터 처리 |
|---|---|---|
| 높은 전위/이온 부족 | I–V 포화로 RC 예측보다 느려질 수 있음 | M2, 실제 전류 적합 |
| 노출된 코로나 전극 | 일부 고전위에서 전류가 초선형적으로 증가(그림 5) | 포화식도 부적합; 측정 곡선 또는 M4 |
| 거리·차폐·이온 고갈 | 균일 전도도 가정이 무너짐 | 위치별 R/B/포화 및 구역 실측 |
| 인접 대전 부품·유도 | Noras 실험에서 위치별 오프셋 변동과 오버슈트 | q/V 관측 분리, 상호 영향 고려 |
| AC 펄스 및 빠른 풍속 | Ohsawa의 수치해석에서 주파수와 풍속의 관계에 따라 높은 풍속에서 중화 실패 가능 | 시간 평균만으로 적합성 판단 금지; 피크·파형 측정 |
| 절연 표면 및 양면 | 실제 표면 자유전하와 CPM 전위는 서로 다를 수 있음 | 면별 검증; 관측연산자 |
| 제전기 OFF/이동 | 자연 누설·새로운 접촉 대전이 별도 존재 가능 | OFF 및 이동 구간 계수 별도 추정 |
| 인화성 분위기 | IEC 이온화 시험의 적용 범위 밖 | 안전 자격 판정 금지 |

근거: Crowley 등(2004) https://doi.org/10.1016/j.elstat.2003.11.006 ; Noras와 Pritchard(2006) https://doi.org/10.1016/j.elstat.2005.07.004 ; Ohsawa(2005) https://doi.org/10.1016/j.elstat.2005.03.043 ; IEC 2025 https://webstore.iec.ch/en/publication/68397 ; IEC 2010 Annex A https://www.iteh.us/catalog/standards/iec/d4ff0b27-0b88-4e0b-97a3-6c5ff820fce0/iec-61340-4-7-2010 ; IEC 61340-2-1 https://webstore.iec.ch/en/publication/76893

Ohsawa의 2005년 모델은 L=0.1 m, A=0.01 m², 초기 1 kV, C=20 pF 및 0.885 pF 등 특정 계산 사례를 비교한다. 이 값은 실험 검증된 보편적 실패 임계값이 아니다. AC/펄스 풍속·주파수의 보편 실패 경계, 임의 CAD 홈의 차폐 계수, 장치 열화에 따른 계수 변화율, 실제 분진/용제 농도의 한계, 도장 품질과 잔류전하의 정량 임계값은 **not found**. https://www.academia.edu/81531325/Modeling_of_charge_neutralization_by_ionizer

운영 규칙(제안): 장치 ID·형상군·극성·거리·풍속·온습도·전압 범위가 교정 범위를 벗어나면 out_of_domain=true로 남기며, 결과는 외삽 추정으로 표시한다. 기계학습/보간에서 입력 축을 누락한 행을 임의 수치로 보충하지 않는다. 차폐가 단일 전압으로 설명되지 않는 경우 M3, 제어기의 주파수와 유동이 결합하면 M4로 승격한다. 범위 안이라도 검증 오차 계약을 만족해야만 실측 기반 모델로 승격한다.

## 4. (d) 공개 CPM 감쇠·오프셋 원시 표/그림

### 4.1 데이터 A — Byungjin Bae(2023), UNIST 박사학위논문

*Component-Level Mitigation Solution and System-Level Analysis Method of High-Voltage Transient ESD Event*, UNIST Department of Electrical Engineering, 2023. 공개 전문: https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf

원시 결과 위치: §2.2.3, 본문 인쇄 p.9–12; 실험 배치 Fig.2-3; Table 2-1(무풍) 및 Table 2-2(송풍), 본문 인쇄 p.11; §2.2.4 Table 2-3(별도 전류 시험); §2.3.3.1 Fig.2-15, Fig.2-16(a–d), p.26–30의 자세/전력/거리/슬롯 수 비교. 원문 PDF에서 텍스트로 표를 확인했으나 페이지 이미지 스크린샷 요청은 서버 오류로 실패했다. 그림의 개별 점을 이미지로 판독한 것으로 주장하지 않는다.

장치: 제안된 저전압 마이크로파 플라즈마 이온화기와 상용 ASF-PD 코로나 이온화기(약 3 kV, 29 kHz, 8개 방전 핀). CPM은 ARC-P102ZA. ±1000→±100 V, B 실측. 무풍과 송풍 상태의 정확한 국소 풍속 수치, 해당 표의 반복별 원시값 및 계측 교정성적서 **not found**. §2.3의 별도 시험은 조건당 10회 평균이며, 이를 §2.2 표의 반복수로 소급하지 않는다. https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf

다음은 표 2-1/2-2의 수치 관측값을 하나의 비교 구조로 정리한 것이다. B [V], D_+,D_- [s], d [cm]. 원시 파일 및 표가 우선 근거다.

| 송풍 | d | 플라즈마 B | 플라즈마 D_+ | 플라즈마 D_- | 코로나 B | 코로나 D_+ | 코로나 D_- |
|---|---:|---:|---:|---:|---:|---:|---:|
| 없음 | 3 | −10 | 0.8 | 0.9 | 88 | 37.3 | 21.7 |
| 없음 | 5 | 9 | 2.1 | 1.8 | 87 | 48.6 | 26.3 |
| 없음 | 10 | 4 | 16 | 10 | 62 | 68.3 | 36.7 |
| 있음 | 3 | 10 | 0.7 | 0.6 | −26 | 2.7 | 4.2 |
| 있음 | 5 | 9 | 1.2 | 1.0 | −27 | 2.2 | 5.6 |
| 있음 | 10 | 13 | 2.2 | 2.0 | −23 | 0.9 | 2.0 |
| 있음 | 15 | 10 | 3.5 | 2.9 | −9 | 0.9 | 1.0 |
| 있음 | 20 | 15 | 7.2 | 4.8 | −4 | 0.9 | 1.0 |

모든 표 수치 출처: https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf (Table 2-1, 2-2). 저자는 송풍 시 3–30 cm 시험 범위를 설명하지만 해당 표는 20 cm까지 수치를 제시한다. 30 cm 해당 표 수치는 **not found**.

유도한 유효 k 예(단일 지수 가정, 표로부터 역산, 독립 I–V 계수 아님):

| 조건 | k_+ [s⁻¹] | k_- [s⁻¹] |
|---|---:|---:|
| 플라즈마 송풍 10 cm | 1.104 | 1.097 |
| 플라즈마 송풍 20 cm | 0.340 | 0.454 |
| 코로나 무풍 10 cm | 0.047 | 0.051 |

전체 표 두 장치·양극성 조건의 D는 0.6–68.3 s, B는 −27~88 V이다. 오프셋 보정 지수식으로 역산한 k는 대략 0.047–3.7 s⁻¹, 20 pF 가정의 등가 R_app=1/(Ck)는 약 13.5–1065 GΩ. 이는 오프셋 보정한 **구간 평균 유효계수**로서 Crowley의 독립 BPM 저전압 저항과 직접 비교하거나 혼합하지 않는다. 원자료 출처는 동일 표 2-1/2-2 URL, 수치는 본 보고서 식에 따른 계산값이다.

또한 Table 2-3에서는 5×5 cm 구리판, 거리 1 cm, +500 V 인가 조건에서 네 저항값의 전압 강하로 DC 이온 전류 380 nA를 계산했다. 이 판의 형상·거리가 CPM과 달라 위 표의 I_sat로 곧바로 넣을 수 없다. https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf (§2.2.4)

### 4.2 데이터 B — M.A. Noras, D. Pritchard(2006), Journal of Electrostatics 64(5), 310–315

*Ion imbalances on an ionizer-controlled work surface*. DOI https://doi.org/10.1016/j.elstat.2005.07.004 ; 공개 전문 재게시 https://www.academia.edu/34184348/Ion_imbalances_on_an_ionizer_controlled_work_surface

시험 환경: 20°C, 60% RH, 작업면 위 약 60 cm의 3팬 DC 이온화기. 15×15 cm, 20 pF 고립판 및 인접 CPM을 사용했다. 팬당 체적유량 32 또는 49.6 L/s. 논문은 오프셋 모니터 정확도 0.2%를 ±0.2 V로 기술한다. 이는 해당 설정에서의 오프셋 센서 사양이며 전체 실험의 불확도나 감쇠 타이머 정확도는 아니다. https://www.academia.edu/34184348/Ion_imbalances_on_an_ionizer_controlled_work_surface (§2)

Table 1–3, p.312–313: 일정 DC 전압을 인가한 별도 판과 CPM 센서의 간격을 바꾼 관측. 예를 들어 인가판 +500 V에서 다음 센서 전압 [V]을 얻었다.

| 두 판 간격 [mm] | 이온화기 없음 | 32 L/s/팬 | 49.6 L/s/팬 |
|---:|---:|---:|---:|
| 25 | 3.6 | 79.7 | 해당 거리에서 범위 초과(100 V에 해당하는 거리는 125 mm) |
| 250 | 0.8 | 3.1 | 5.6 |
| 500 | 0.5 | 1.0 | 0.8 |

이는 단순 차폐율 S의 측정이 아니라 인접 전하와 이온 분포/용량 결합 효과의 관측이다. 센서 자체 측정범위 제한 100 V 때문에 범위 초과 행은 거리 변경 측정이며 25 mm의 실제 값을 100 V라고 처리하면 안 된다. 원문 §3.1, Tables 1–3. https://www.academia.edu/34184348/Ion_imbalances_on_an_ionizer_controlled_work_surface

별도 고립판 감쇠 시험, Tables 4–5, pp.314–315:

| 초기→최종 전압 [V], 원문 행 라벨 | 32 L/s/팬 [s] | 49.6 L/s/팬 [s] |
|---|---:|---:|
| +1000→+10 | 11.0 | 6.5 |
| +1000→+1 | 14.3 | 7.6 |
| −1000→−10 | 12.8 | 7.7 |
| −1000→−1 | 14.7 | 9.1 |

주의: Table 4 설명의 백분율(10%/1%)과 웹 전문에 표시되는 행 전압(+1000→+10/+1 등) 사이에 불일치가 있다. 위 수치는 행 라벨 기준으로 기록했으나 PDF 원표 대조 전에는 해당 데이터를 정량 검증 계약의 확정 데이터로 채택하지 않는다. Fig.5–10은 별도로 ±200 V 초기전압의 시간 이력이다. 이온화기 없는 경우 +200→+100 V에 약 90분이 걸렸다는 본문 결과가 있다. 인접 센서 전압의 과도 현상과 이온 분포가 달라지는 효과를 함께 확인할 수 있다. 원문 https://www.academia.edu/34184348/Ion_imbalances_on_an_ionizer_controlled_work_surface (§3.2, Figs.5–10, Tables 4–5). 개별 시계열 CSV, 타이머 정확도 및 교정성적서는 **not found**.

### 4.3 데이터 C — Crowley 등(2004), 독립 BPM과 CPM

공개 위치: Table 1 및 Figs.2–5(I–V), Fig.7(350 V의 유량별 전류), Fig.8(별도 CPM 감쇠시간과 전류), Eq.10–11. https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control ; https://doi.org/10.1016/j.elstat.2003.11.006

장점: 자유 감쇠로부터 얻은 R이 아니라 인가 전압과 전류의 독립 데이터로 계수를 만들 수 있는 구조를 제시한다. Fig.8의 점과 Fig.7의 점을 연결할 때 장치/시험 조건의 일치 여부를 확인한다. 원시 CSV, 개별 점의 불확도, 각 행의 정확한 CPM 오프셋 대응표는 **not found**. 이 자료는 독립 관측 검증의 설계 근거이며 본 보고서에서 그래프 값을 디지타이즈하거나 논문 적합선 자체를 실측값으로 사용하지 않았다.

### 4.4 계측기 오차 및 불확도

| 계측 자료 | 공개 사양 및 의미 | URL |
|---|---|---|
| 동일기연 ARC-P102ZA/B, Bae 사용 장비 계열 | 감쇠 시작/종료 전압 설정값 ±1 V, 시간 표시 분해능 0.1 s(0.1–999.9 s) | https://www.dongiltech.co.kr/application/detail.php?acat_no=1&cat_no=35&scroll=true |
| 동일기연 ARC-P102ZA 제품 카탈로그 사본 | 20±2 pF, 150×150 mm 판, Float 범위 ±1100 V; 사양 표의 안정도 조건은 25°C, 40% RH | https://baoanjsc.com.vn/TaiLieu/DIT-Ionizer-DongIL-ASG-P-series-Catalog%2027092016034733.pdf |
| Noras 실험 오프셋 센서 | 본문 ±0.2 V; 실제 총 측정불확도와 타이머 사양은 not found | https://www.academia.edu/34184348/Ion_imbalances_on_an_ionizer_controlled_work_surface |
| Advanced Energy Trek 156A(비교 계측기, Bae 장비 아님) | 시작/종료 ±1 V; 시간 분해능 0.1 s(0.1–999.9 s), 이후 1 s; 무이온 상태 영점 드리프트 <6 V/min, 판 자가 방전 <12 V/min. 제조사 기술자료 p.2 | https://www.advancedenergy.com/getmedia/e6fb8752-4239-4291-b322-53e263d40943/en-esd-trek-156a-data-sheet.pdf |

계측기 카탈로그 PDF는 공개 검색 결과의 사양 텍스트를 이용했고, 전체 페이지를 판독했다고 주장하지 않는다. Bae CPM의 **안정 오프셋에 대한 절대 전압 정확도**, **시계 정확도**(표시 분해능과 다름), **교정일/소급성/반복 표준편차**, **국소 풍속 및 거리 계측 불확도**, **실제 장비별 전하량 불확도**는 **not found**.

불확도 설계: NIST TN1297(1994년판), §5–6의 표준불확도 결합과 확대불확도를 따른다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty

$$u_c^2(y)=\sum_i(\partial y/\partial x_i)^2u_i^2+2\sum_{i<j}(\partial y/\partial x_i)(\partial y/\partial x_j)\operatorname{cov}(x_i,x_j),\qquad U=K_{cov}u_c.$$

u_i는 입력 표준불확도, u_c는 결합 표준불확도, K_cov는 사전에 선정한 포함인자(감쇠 k와 다른 기호), U는 확대불확도이다. 분해능 0.1 s를 정확도 ±0.1 s로 쓰지 않는다. 반올림이 균등하고 독립이라고 가정한 경우만 표시 양자화 성분 u_res=0.1/√12 s≈0.029 s로 산정할 수 있으며 이는 전체 오차가 아니다. 시작/정지 전압 오차가 감쇠시간에 전달되는 민감도는 M1에서 |∂D/∂V_f|=1/(k|V_f−B|) [s/V] 등이다. B가 정지 임계에 가까우면 오차가 증폭되므로 오프셋 불확도까지 포함한다. C를 실제로 계측하지 않고 명목 20 pF를 쓰면 R, q에는 용량 허용차가 전달된다. 이들은 불확도 전파식에 기반한 본 보고서의 유도이다.

## 5. (e) 독립 검증 계약(held-out validation)

### 5.1 공개 표를 이용한 재현·보간 시험: 사후 예시, 독립 블라인드 아님

Bae Table 2-2의 플라즈마 송풍 조건에서 10 cm와 20 cm 행만 계수 입력으로 사용한다고 가정하고, 15 cm 행은 보간 결과를 평가하는 역할로 둔다. 원문을 읽는 과정에서 평가 행을 이미 확인했으므로 엄밀한 사전등록/블라인드 검증으로 주장하지 않는다. 목표는 구현의 산술·데이터 분할 방식을 명확히 하는 것이다. 원문 https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf

훈련 입력: 10 cm의 B=13 V, D_+=2.2 s, D_−=2.0 s; 20 cm의 B=15 V, D_+=7.2 s, D_−=4.8 s. 2.2절로 k를 구하고, 거리 기준 선형 보간(제안)을 사용한다. 15 cm에서 B_hat=14 V, k_+,hat≈0.722 s⁻¹, k_−,hat≈0.775 s⁻¹. 거리/송풍 외 실제 국소 유속 이력이 공개되지 않았으므로 고정 송풍 범주, 같은 기기·배치라는 조건부 입력이다.

입력 이력: t=0에서 각각 +1000, −1000 V; 이온화기 송풍 상태 고정; d=0.15 m 고정; 첫 도달 시각까지 해석해 계산. 별도 offset 시험은 V(0)=0에서 시작해 같은 장비 설정의 안정 평형을 예측한다.

| 관측량 | 모델 예측 | 논문 15 cm 관측값 | 예측−관측 |
|---|---:|---:|---:|
| 양극 감쇠 D_+ [s] | 약 3.38 | 3.5 | −0.12 s |
| 음극 감쇠 D_− [s] | 약 2.82 | 2.9 | −0.08 s |
| 오프셋 B [V] | 14 | 10 | +4 V |

이는 거리 보간을 선택한 뒤 계산한 **사후 예시**이다. 시험 오차 허용치가 사전에 없었고 실제 풍속·불확도 자료도 미비하여 합격 판정은 하지 않는다. 보간 이외의 실제 부품 성능도 보장하지 않는다.

### 5.2 앞으로 수행할 진정한 held-out 시험 — 독립 계수 측정 → 미공개 시간 이력

검증 계약 ID 제안: M127-H1. 시험장치와 형상은 일반적인 양극성 이온화기 및 CPM을 먼저 사용하고 다음 단계에서 실제 도장 대표품을 사용한다. 모델 구축자와 측정 담당을 분리하여 결과 파일을 봉인한다. **현재 실험 미수행이며 공개 원문에서 이 조건의 관측 데이터는 not found.** 아래 숫자는 독립 실험을 구체화하기 위해 정한 사전등록용 예시 설정이지 문헌 권장 수치가 아니다.

| 구분 | 사전등록 내용 |
|---|---|
| 교정 세트 | 동일 기기의 노출 CPM, 양극성 I–V, B 직접 측정, C 실측. d=0.10,0.20 m 및 예시 국소 풍속 u=0.5,1.0 m/s의 조합. 양·음 초기전위, OFF 누설 시험. 실제 장치 운전영역에 맞지 않으면 검증 결과를 보기 전에 시험 계약부터 수정 |
| 별도 차폐 교정 | 같은 노즐 및 교정 위치에서 개방면과 지정된 지그/차폐 상태를 비교하여 S_G, S_I, B를 측정. 새로운 차폐 구조를 시험할 경우 독립적인 형상군 검증으로 분류 |
| 봉인 시험 입력 | 동일 CPM/교정에 속한 지그를 사용한 별도 설치에서 d=0.15 m, 교정과 같은 환경. 각 극성 V(0)=±1000 V. 이온화기 사전 안정화. t=0–2 s: u=0.5 m/s, ON; 2–5 s: u=1.0 m/s, ON; 5–7 s: OFF; 7–10 s: u=0.5 m/s, ON. 측정된 실제 u(t), d(t), 스위칭 이력을 입력하고 실제 전압 출력은 봉인 |
| 관측 | V(t) [V]의 두 극성 시간 이력, V(2), V(5), V(7), V(10) [V], 각 극성 첫 ±100 V 도달 시각 D [s] 또는 우측 검열; 별도의 고립 0 V 판에서 각 송풍 상태의 안정 B 및 필요시 피크 [V] |
| 시간표 | 최소 예시 0.1 s 간격, 그러나 사용 CPM의 응답시간/샘플 속도가 충분한지 독립 시험을 통해 확인. 전압 로거를 사용할 때 교정 및 대역폭 포함 |
| 반복 | 예시 각 극성/지그 상태 10회의 독립 재배치 반복(총 횟수는 사전 정함). 반복 간 순서 무작위화 및 평균·표준편차 기록 |
| 모델 봉인 | 코드 버전, 계수 테이블, 보간 규칙, 장비 ID, 계측 보정, 차폐 상태, 관측 시점, 수치해 허용오차, 평가 기준을 해시와 함께 고정. 실측 공개 뒤 재적합하면 새 검증 세트를 요구 |

근거가 되는 시험 구조: IEC 2025 장치별 동일 조건의 감쇠 및 오프셋 측정 https://webstore.iec.ch/en/publication/68397 ; 독립 I–V→CPM 예측 원리 Crowley 등 https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control ; 공간 오프셋의 중요성 Noras 등 https://doi.org/10.1016/j.elstat.2005.07.004 ; 불확도 NIST https://www.nist.gov/pml/nist-technical-note-1297 . 구체적 입력 스케줄·반복수는 연구 설계 예시이다.

### 5.3 오차 정의와 사전에 정할 허용오차

$$e_i=\hat V(t_i)-V_{obs}(t_i)\ [V],\quad RMSE_V=\sqrt{N^{-1}\sum_{i=1}^N e_i^2},\quad MAE_V=N^{-1}\sum_{i=1}^N|e_i|.$$

$$E_{end}=|\hat V(t_{end})-V_{obs}(t_{end})|\ [V],\quad E_D=|\hat D-D_{obs}|\ [s],\quad E_B=|\hat B-B_{obs}|\ [V].$$

N은 사전 지정한 유효 비교 시각 수(결측 수와 전체 예정 수 별도 기록). 측정 시각 불일치 시 미리 고정한 보간법 사용. D를 시간 내에 관측하지 못한 경우 미도달 여부 및 검열 시점을 평가하며 0초로 치환하지 않는다. 실제 전하량을 측정한 경우 E_q=|q_hat−q_obs| [C 또는 nC]를 별도 사용한다. 면별 불확도 및 전압 절대값 최대치도 비교한다. 백분율 오차는 기준이 0에 가까워지는 전압·오프셋에서 불안정하므로 주 지표로 삼지 않는다. 필요시 초기전압 대비 잔류 비 r_V=|V_out|/|V_in|를 V_in≠0일 때만 출력한다. 이는 본 보고서의 명시적 지표 정의이다.

허용오차는 공정 목적에서 시작한다. 예를 들어 실제 도장품의 허용전위/잔류전하와 해당 분류 경계에서 허용 가능한 모델 오판, 부품 처리시간 설정 해상도, 계측불확도를 측정 담당과 합의한 후 Δ_V, Δ_D, Δ_B를 지정한다. 현장 품질 기준은 **not found**이므로 아래는 CPM 개발 시험용 가상의 엔지니어링 계약이다.

- 예시 모델 오차 예산: RMSE_V≤30 V, E_end≤20 V, E_D≤max(0.2 s, 0.1×D_ref), E_B≤10 V. D_ref는 검증 관측값을 공개하기 전 고정한 설계 기준시간(예: 계획된 5 s 처리시간을 기준으로 하면 0.5 s 허용).
- 실제 채택에서는 해당 예산의 근거를 공정 요구 및 계측 성능과 연결한다. 예산이 계측불확도보다 작으면 측정계를 개선하거나 판정 보류. 사후에 관측된 오차를 보고 예산을 확대하지 않는다.
- 비교 불확도 U_diff는 입력·계수 예측 불확도 및 관측 불확도와 공분산을 포함해 계산한다. 보수적인 사전 판정 규칙의 예: |e|+U_diff≤Δ이면 합격, |e|−U_diff>Δ이면 불합격, 그 외에는 불확정. 여러 극성/구역 중 하나라도 합격하지 못하면 모두 검증되었다고 하지 않는다. 반복성 오차, 시간해상도, 모델 구조 오차를 구별한다.

근거: NIST TN1297 §5–6 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty . 허용오차 수치 및 판정 규칙은 본 보고서의 제안이지 IEC/ESDA의 도장 합격기준이 아니다.

### 5.4 실제 도장품으로 승격하는 두 번째 검증

M127-H2(제안): 대표 플라스틱/절연 코팅품·고립 도체·접지 금속을 구분하고, 교정에 쓰지 않은 동일 제품군의 부품 및 재배치한 지그를 시험한다. 부품의 입구 및 출구에서 동일 자세의 국소 V 또는 E를 여러 구역에서 측정하고, 전하량이 필요하면 별도의 적합한 측정법과 유도장 보정을 포함한다. 입력은 실제 V_in,j와 유량/풍속/거리/노출/이동 시간 이력, 출력은 도장 직전 V_out,j와 필요한 경우 q_j. 도장 품질 지표를 연결할 때는 도료·부착력·먼지·표면 오염·도막 분포에 대한 독립 데이터로 별도 모델을 검증한다. 재료와 형상에 대한 독립 데이터는 **not found**. IEC 61340-2-1:2015+AMD1:2022의 표면/판 시험 구분 https://webstore.iec.ch/en/publication/76893 ; IEC 61340-4-7의 사용처별 시험 변경 https://webstore.iec.ch/en/publication/68397

## 6. 제조 시뮬레이터 도입 설계

### 6.1 모델 상태, 저장·복원 및 계산 비용(제안)

| 분류 | 필수 필드 |
|---|---|
| process | static_neutralization, model_version, calibration_id, validity_domain |
| workpiece | id, material_id, geometry_revision, fixture_grounding, surface_region_ids |
| state | q_C 또는 V_V, B_V, C_F 또는 capacitance_model_id, ionizer_on, physical_time_s, pending_charge_event |
| boundary | distance_m, local_air_speed_m_s, air_direction, airflow_m3_s 및 reference_state, pressure_Pa, temperature_K, RH_percent |
| equipment | ionizer_id, mode, frequency_Hz, power_W, calibration_status |
| coefficients | G_pos/neg_S, B_V, I_sat_pos/neg_A(선택), G_ground_S, shielding_coefficients, uncertainties, source_url, data_location |
| output | V_out,j, q_out,j(계측모델 있을 때), max_abs_V, D_+, D_-, B, energy_J, air_volume_m3, out_of_domain, uncertainty, observation_type |

M1은 각 구역·시간구간당 지수함수 1회 정도의 갱신 구조를 갖는다(연산 구조의 설명, 실행시간 실측은 **not found**). M2는 구역별 단조근 계산, M3는 작은 용량/전도 행렬을 처리한다. 공정 시뮬레이터의 큰 tick과 장치 ON/OFF, 방향 전환, 차폐 이벤트가 겹치면 이벤트 경계에서 구간을 분할한다. 단일 고정 입력의 M1은 임의 Δt에서도 정확한 갱신이지만, Δt 동안 입력이 변하는 경우에는 동일하지 않다. 명시적 Euler를 기본으로 쓰지 않는다. 재현성을 위해 물리 시각, 계수 버전, 구역 상태, 장치 이벤트, 사용한 입력 이력까지 저장한다.

의사코드(제안):

    for interval in split_at_events(input_history):
        validate_domain(interval, calibration)
        for region in workpiece.regions:
            preserve_charge_if_geometry_changed(region)
            params = interpolate_calibration(interval, region)
            if model == "M1":
                V = exact_exponential_update(V, params, dt)
            elif model == "M2":
                V = solve_monotone_charge_balance(V, params, dt)
            else:
                q_vector = integrate_coupled_regions(q_vector, params, dt)
            record_observable_and_uncertainty()
        accumulate_utility_meter_values()
    return final_state_and_domain_flags

원리 근거: Crowley 등(2004) https://doi.org/10.1016/j.elstat.2003.11.006 ; Ohsawa(2005) https://doi.org/10.1016/j.elstat.2005.03.043 ; IEC 시험 절차 https://webstore.iec.ch/en/publication/68397 . 데이터 구조·알고리즘은 프로젝트용 제안이다.

### 6.2 계측·모델 판정에 필요한 추가 증거

| 부족 증거 | 조사 결과 | 우선 조치 |
|---|---|---|
| 도장 직전 실제 부품의 전위·전하·풍속·거리·노출을 함께 기록한 원시 데이터 | not found | M127-H2 실측 |
| 임의 CAD 차폐에 대응하는 정량 보편 계수 | not found | 동일 조건의 개방/차폐 CPM·BPM 및 부품 쿠폰 |
| Bae 표의 국소 풍속 수치, 반복별 값, 실제 오프셋 교정 불확도 | not found | 원저자 자료 또는 신규 시험 |
| Crowley 표의 각 조건별 원시 I–V, 교정 불확도 및 CPM 매칭 CSV | not found | 저자 자료 또는 동일 실험 재현 |
| 도장 공정별 합격 잔류전압/전하 및 불량률 관계 | not found | 품질 요구 기반 독립 실험 |
| 전력·압축공기 유틸리티에서 이온 전류를 예측하는 보편 효율 | not found | 장치별 전력/유량과 I–V 동시 계측 |
| 독립 사전등록 결과 | not found | 계수/검증 데이터 분리, H1/H2 실행 |

**권고 판정:** M1 및 M2 계산 구조는 문헌 기반 채택 후보. M1에 도장품 실측 검증 완료 표지를 부여하지 않는다. M2는 BPM 등 독립 I–V가 없으면 파라미터 미식별 상태로 유지한다. 차폐 계수는 결측을 허용하며 근거 없이 0.5 또는 1/d² 등의 기본값을 적용하지 않는다. 시뮬레이션 품질 점수와 실제 안전 적합성은 별도 관리한다.

## 7. 근거 상태와 조사 제약

- 확립: CPM 시험은 양·음 초기전압의 감쇠시간과 안정 오프셋을 분리한다. 전하 보존과 조건부 이온 전도 관계, 측정된 I–V의 등가회로는 해당 조건에서 근거가 있다. https://webstore.iec.ch/en/publication/68397 ; https://doi.org/10.1016/j.elstat.2003.11.006
- 관행: CPM을 장치 비교·유지관리 지표로 사용하는 것은 표준 관행이나, 실제 절연체의 국소 잔류전하 측정과 같은 의미는 아니다. https://www.esda.org/store/standards/product/264/ansiesd-stm3-1-2024/ ; https://webstore.iec.ch/en/publication/76893
- 조건부/논쟁: 전위 0과 자유전하 0의 동등성은 외부 전기장/유도/분극 상황에서 성립하지 않을 수 있다. 인접 전하의 실험적 영향과 AC 주파수-유동 관계의 계산 결과는 해당 조건에서만 해석한다. https://doi.org/10.1016/j.elstat.2005.07.004 ; https://doi.org/10.1016/j.elstat.2005.03.043
- 연구 제안: 구역별 차폐계수, 선형 보간 방식, 시간 이력 검증, 수치 스크리닝 기준 및 합격 예산은 이 보고서에서 선택했다. 실제 장치 데이터 없이는 보편 적용하지 않는다.
- 접근 한계: IEC/ANSI의 전체 유료 원문은 확보하지 못했고 공개 발행처와 미리보기 및 구판 Annex를 사용했다. Elsevier 출판사 본문 직접 열기에서 403이 발생한 Crowley 및 Ohsawa 관련 자료는 저자 공개/공개 재게시 전문에서 확인했다. UNIST PDF 표 텍스트는 열람했지만 스크린샷 확인에 실패했다. 제조사 계측 사양은 실제 시험의 교정 성적서가 아니다. 따라서 미확인 수치와 독립 검증 결과를 not found로 유지한다. Noras 표의 전압/백분율 불일치 또한 원 PDF 대조 전까지 확정 데이터로 채택하지 않는다.

## 8. 추천 사항별 근거 URL 매핑(최종 표)

| ID | 추천 사항 | 판정 및 근거 URL |
|---|---|---|
| R1 | 표준 CPM에서 양·음 감쇠 및 오프셋을 함께 측정 | 확립. IEC 61340-4-7:2025 https://webstore.iec.ch/en/publication/68397 ; 공개 조건/표 https://standards.iteh.ai/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025 ; ANSI/ESD STM3.1-2024 https://www.esda.org/store/standards/product/264/ansiesd-stm3-1-2024/ |
| R2 | 에어 어시스트 바/별도 장치별 시험 선택 | 관행/표준. https://www.esda.org/store/standards/product/304/ansiesd-sp3-5-2020/ |
| R3 | 오프셋 B와 양극성 k가 있는 M1, 사건별 지수 갱신 | 문헌 기반 유도. Crowley 등(2004) https://doi.org/10.1016/j.elstat.2003.11.006 ; 공개 전문 https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control |
| R4 | 포화전류가 중요한 영역에서 M2, I–V 독립 교정 | 실험 근거. 동일 논문 표 1, Fig.2–5, Eq.2–8 https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control |
| R5 | 국소 풍속/거리/차폐/접지 기록, 거리 및 풍량의 보편 비례식 금지 | 조건별 실험. https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control ; https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf |
| R6 | 구역별 G,B,I_sat 및 개방/차폐 실측, 인접 전하 반영 | 제안, 기전 근거. IEC 2010 Annex A https://www.iteh.us/catalog/standards/iec/d4ff0b27-0b88-4e0b-97a3-6c5ff820fce0/iec-61340-4-7-2010 ; Noras·Pritchard(2006) https://doi.org/10.1016/j.elstat.2005.07.004 ; 전문 https://www.academia.edu/34184348/Ion_imbalances_on_an_ionizer_controlled_work_surface |
| R7 | AC/펄스·공간전하·빠른 유동에서 수송 모델로 승격 | 조건부 계산 근거. Ohsawa(2005) https://doi.org/10.1016/j.elstat.2005.03.043 ; https://www.academia.edu/81531325/Modeling_of_charge_neutralization_by_ionizer |
| R8 | 이온 재결합계수는 온습도별 독립 측정에 근거하되 대기 실험과 도장 조건 분리 | Franchin 등(2015) https://doi.org/10.5194/acp-15-7203-2015 ; Zauner-Wieczorek 등(2022) https://doi.org/10.5194/acp-22-12443-2022 |
| R9 | 공개 Bae 표 2-1/2-2를 CPM 재현 및 조건부 보간 시험에 이용 | 공개 실측, 사후 예시. https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf |
| R10 | 계측 정확도·표시 분해능·불확도 구분 | 제조사 및 NIST. https://www.dongiltech.co.kr/application/detail.php?acat_no=1&cat_no=35&scroll=true ; https://www.advancedenergy.com/getmedia/e6fb8752-4239-4291-b322-53e263d40943/en-esd-trek-156a-data-sheet.pdf ; https://www.nist.gov/pml/nist-technical-note-1297 |
| R11 | 실제 제품 표면전위/전하와 CPM 대리 측정을 별도로 검증 | IEC 61340-2-1:2015+AMD1:2022 https://webstore.iec.ch/en/publication/76893 ; IEC 61340-4-7 https://webstore.iec.ch/en/publication/68397 |
| R12 | H1/H2 독립 검증 계약: 입력 이력, V/s 오차 단위, 사전 허용오차, 계수 봉인 | 설계 제안. 독립 관측 구조 https://www.researchgate.net/publication/232392663_Equivalent_circuits_for_air_ionizers_used_in_static_control ; 불확도 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| R13 | 도장 방폭/접지/환기 안전 판정을 잔류전압 모델과 분리 | 적용 범위 및 미국 규정 예시. https://webstore.iec.ch/en/publication/68397 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107 |
