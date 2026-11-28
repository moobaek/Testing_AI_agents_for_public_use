---
id: M120-webgpt-critic
question_id: M120
domain: manufacturing-processes
source: webgpt-critic
title: 픽앤플레이스의 흡착 유지와 이송 성공률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_PICK_PLACE 행의 공정 모델·실측 연결 한계
---
# M120 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M120 반대 증거 연구 — 가속 진공 이송에서 유지력 여유가 양수인데도 실패하는 조건

조사일: 2026-11-29. Deep Research 미사용. 일반 웹 검색, 논문·기관 원문/저장소·사고 조사·제조사 문서 비교.

## 0. 요약 및 연구의 경계

**판정: 기존 압력차×유효면적 및 가속·마찰 여유 모델을 유지하되, 이것을 낙하를 확정적으로 예측하는 물리 모델로 채택하지 않는다.** 적용영역 안의 준정적 타당성 선별기이며, 양의 여유는 충분조건이 아니다. 압력의 시간·공간 분포, 부품의 회전과 편심, 컵의 탄성 및 점탄성, 다중 컵의 하중 재배분, 씰의 국부 개방, 공압 공급 장애를 분리하지 않으면 반대 방향의 판정도 가능하다. 이는 다음 증거를 바탕으로 한 프로젝트 설계 제안이다.

- B. Cleijpool (2021), TU Delft 석사학위논문: 강성이 다른 두 컵에서 서로 다른 동적 분리 경로가 관측되었다. https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239
- A. A. Oliva, M. J. Jongeneel, A. Saccon (2025), IEEE Transactions on Robotics 41, 2285–2300: 6자유도 탄성 모델에서도 남는 자세 예측 오차와 식별 난점. https://doi.org/10.1109/TRO.2025.3551197
- Z. Wang 등 (2023), Advanced Intelligent Systems: 진공을 강화해도 컵 소재에 따라 밀봉 실패 또는 구조 파단이 나타난다. https://doi.org/10.1002/aisy.202300135
- A. Aly, M. T. A. Saif (2026), Science Advances 12(6), eaeb4013: 습식 연성 흡착의 연속 누설 모델이 설명하지 못한 두 단계 분리. https://doi.org/10.1126/sciadv.aeb4013
- 미국 OSHA 사고 조사 201798139, 2004년: 명목 정격 합계가 하중보다 큰 장비에서도 실제 전원·누설·정비 장애로 낙하. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201798139

기존 일반 조사 파일 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M120/webgpt.md 를 GitHub에서 읽었다(파일 존재, blob SHA 63c0aca528969053573774ffe1c6d65bc3da3550). 기존 조사에는 Schmalz, Gabriel, Tiwari/Persson, Pham/Pham, Avigal, Huh, Lee, Rocca, Leybold 및 HSE 등이 이미 있으므로 본 문서는 새 반례를 중심으로 한다. 기존 수식을 반복하는 부분은 실패 가정을 특정하거나 수정식을 유도할 때만 포함한다.

### 0.1 근거 표기와 가정

- [확립/유도] 보존법칙 또는 명시한 가정하에서의 수학적 결과. 식의 물리적 적용성은 별도 검증한다.
- [관행] 제조사 선정표나 안전 지침. 개별 부품의 실측 물성 혹은 법적 인증과 다르다.
- [실험] 해당 연구에서 관측한 결과. 본 모델을 그대로 독립 재현했다는 뜻이 아니다.
- [반례/제한] 특정 단순화가 성립하지 않는 상황 또는 비교 결과. 모든 조건에서 해당 모델이 틀렸다는 뜻이 아니다.
- [제안] TAKT 구현 또는 시험 계약. 숫자가 포함되어도 문헌 관측치와 구분한다.
- not found: 이번 검색으로 접근하거나 확인하지 못했다는 뜻. 자료의 부존재나 논문의 오류를 단정하지 않는다.

공장 시뮬레이터는 배터리·금속·코팅·조립·취급 단계에서 부품의 위치/자세와 흡착 유지 상태를 추적한다고 가정한다. 컵의 능동 진공 이송을 주 대상으로 하되, 수동·습식·벽면 부착 연구는 실패 기전의 반례로만 사용한다. 이 연구는 인명 안전 장치의 설계 승인, 크레인 규격 적합성 확인이나 실제 허용하중 산정의 대체물이 아니다. 실제 파괴시험은 격리된 시험장치와 안전 검토가 선행되어야 한다. HSE 지침: https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm

검색 축: dynamic suction cup detachment / impulse loading / vacuum gripper pressure drop / tangential slip / sim-to-real gap / wet adhesion percolation / suction cup stiffness identification / vacuum lifting accident. 체계적 문헌고찰이나 전수검색은 아니며, 접근 불가능한 본문·파일을 확인한 것으로 기록하지 않았다. 기존 조사와 같은 장비·모델에 대한 독립 반복실험에서 통계적으로 유의한 실패를 직접 입증한 재현 실패 논문: not found. 아래에는 대신 실제 반례, 무효과 관측, 모델 불일치, 측정 및 검증의 한계를 명시한다.

## 1. (a) 공정 경계: 무엇을 재지 않으면 원인이 뒤바뀌는가

### 1.1 압력 형성과 유지, 변위와 분리, 전원 장애의 구별

공정 경계를 접촉 시작–예압–씰 형성–진공 도달–가속 유지–정착–의도적 해제로 둔다. 단순 유지력 모델은 이 가운데 밀봉된 상태의 이송에만 대응한다. 아래의 추가 사건을 별도로 기록하는 것이 본 보고서의 제안이다.

| 혼동하기 쉬운 현상 | 실제로 구별해야 할 출력 | 반례·근거 |
|---|---|---|
| 압력이 설정값을 만족하지 않음 | 초기 밀봉 실패와 이송 중 씰 개방 | Ge 등 (2015), Vacuum 116, 13–20: 예압에 따라 완전 부착 여부 변화. https://doi.org/10.1016/j.vacuum.2015.02.013 |
| 압력이 충분한데 부품 자세가 달라짐 | 컵의 탄성 변위, 실제 컵-부품 미끄럼, 분리 | Oliva 등 (2025), IEEE T-RO. https://doi.org/10.1109/TRO.2025.3551197 |
| 낮은 압력만 보고 유지 성공 판정 | 소재별 구조적 한계 및 국부 씰 상태 | Wang 등 (2023), Fig. 4. https://doi.org/10.1002/aisy.202300135 |
| 펌프 꺼짐=즉시 낙하 또는 항상 안전 | 펌프/전원/밸브/체크밸브/회로 구성, 남은 유지시간 | OSHA 2004, HSE. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201798139 ; https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm |
| 한 컵의 실패=부품 전체 낙하 | 컵별 밀봉, 하중 재분배, 전체 부품 유지 여부 | Calabrese 등 (2022), 포장기 Dataset 3. https://doi.org/10.3390/app12189212 |

### 1.2 반대 증거에 필요한 측정 계약

다음은 실험을 가능하게 하기 위한 제안이다. 실제 공장 교정성적서, 센서 설치 위치, 제품별 허용치는 not found.

| 측정 대상 | 기호·단위 | 보완 계측과 실패할 수 있는 방법 | 관련 출처 |
|---|---|---|---|
| 전체 부품 질량, 질량중심 및 관성 | $m$ [kg], $\mathbf r_G$ [m], $\mathbf I_G$ [kg m²] | 실측 저울과 질량분포/편심 확인. CAD의 명목 질량만으로 편심·관성을 대신하지 않는다. 서로 다른 관성의 동일 장비 시험을 권장 | Oliva 등의 Variable Inertia Object 데이터 https://doi.org/10.4121/4567b5a9-f869-4cc5-af08-39f02feb5bed |
| 압력 유효면적 | $A_p$ [m²], $A_{\rm nom}=\pi d^2/4$ [m²], $d$ [m] | 일정 압력에서 저속 힘·접촉면 영상·변형을 함께 측정. 카탈로그 파단력을 압력으로 나눈 겉보기 면적 $A_{\rm break}=F_{\rm break}/\Delta p$와 실제 공동 투영면적 $A_p$는 구별 | Festo, p.46, https://media.festo.com/media/114150_documentation.pdf ; Ge 등, https://doi.org/10.1016/j.vacuum.2015.02.013 |
| 공동과 대기 절대압 | $p_{c,i},p_a$ [Pa abs], $\Delta p_i=p_a-p_{c,i}$ [Pa] | 컵별 국부 센서·매니폴드 센서 동시 계측, 센서 위치/시간 지연·보정 기록. 조절기 명령 또는 공통 압력으로 국부 압력 대체 금지 | Aly/Saif, Methods, https://pmc.ncbi.nlm.nih.gov/articles/PMC12871455/ ; Calabrese 등, https://doi.org/10.3390/app12189212 |
| 실제 가속·각운동 | $\mathbf a_G$ [m/s²], $\boldsymbol\omega$ [rad/s], $\boldsymbol\alpha$ [rad/s²] | TCP의 명령값뿐 아니라 실측 궤적, 물체의 자세/상대운동, 계측 필터 및 시각 오프셋 저장. 가속도계 출력의 중력·좌표계 정의 확인 | Cleijpool, https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 ; Oliva 등 https://doi.org/10.1109/TRO.2025.3551197 |
| 힘·모멘트 | $\mathbf F$ [N], $\boldsymbol\tau$ [N m] | 6축 센서 설치 후 호스 장력, 공구 관성, 영점 및 교차축 오차를 따로 보정. 호스의 기생 하중 자체가 시험 결과를 왜곡할 수 있음 | Cleijpool, 위 학위논문 |
| 실제 부품-컵 상대위치/자세 | $\mathbf x_{\rm rel}$ [m], $\boldsymbol\theta$ [rad] | 컵 몸체의 변형과 립 접촉 위치의 이동을 별도 마커로 계측. 고속영상/모션캡처 및 독립적인 분리 라벨 | I.AM. database https://impact-aware-robotics-database.tue.nl/ ; Oliva 등 https://doi.org/10.1109/TRO.2025.3551197 |
| 표면 및 컵 상태 | 거칠기 $R_q$ [m], 오염 상태, 경도, 재질, 예압 [N], 온도 [K] | 소재명만으로 마찰·누설 설정 금지. 실제 표면 세척/유막/수분/마모, 접촉 위치를 기록 | Festo p.39 https://media.festo.com/media/114150_documentation.pdf ; Miyake 등 (2007) https://doi.org/10.1109/IROS.2007.4399417 |
| 유틸리티와 연결 상태 | 유량 $q_N$ [m³/s, 기준 온도·압력 명시], 전력 $P_e$ [W], 밸브/전원 상태 | 진공 설정과 압축공기 사용량을 구별; 펌프 차단, 연결된 미사용 컵, 부분 누설, 회로 변경을 사건으로 저장 | Wang 등 https://doi.org/10.1002/aisy.202300135 ; OSHA https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201798139 |

가장 중요한 교란의 사례: Cleijpool(2021)은 호스를 센서 외부로 우회시키면 기생 하중이 발생할 수 있다는 문제를 제기하고, 공기 통로가 있는 6축 센서를 제작했다. 해당 센서의 검증에서 z축 최대 측정오차가 8%였다. 이는 그 센서의 최대 오차 보고치이며, 표준불확도나 다른 F/T 센서의 오차가 아니다. 원문 위치는 학위논문 저장소 초록이며, 세부 교정 표 및 동기화된 압력 원시 파일은 이번 조사에서 not found. https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239

## 2. (b) 표준식이 실패하는 방식과 필요한 최소 수정

### 2.1 압력차×면적은 압력 힘의 식이지 파단력의 법칙이 아니다

[확립/유도] 균일한 압력과 평면 씰에서 압력에 의한 힘은 $H=\Delta p A_p$ [N]이다. 보다 일반적인 압력 하중은 부품 표면에서 벡터 면적 적분으로 구한다.

$$
\mathbf H=\int_{\mathcal A} (p_a-p(\mathbf x,t))\mathbf n(\mathbf x,t)\,dA.
$$

여기서 $\mathcal A$는 실제 압력에 노출된 면적 [m²], $\mathbf n$은 국부 방향 단위벡터다. 압력차의 정의와 제조사 선정식은 Festo의 vacuum technology pp.1,39,45–46에 확인된다. https://media.festo.com/media/114150_documentation.pdf

[반례] 파단력에는 립의 변형, 반력, 접촉 면적 변화, 박리, 소재 파괴가 개입한다. 따라서 실험에서 얻은 $F_{\rm break}/\Delta p$를 독립적으로 측정한 $A_p$로 취급하는 것은 순환 식별이다. Ge 등(2015)의 면적 및 내부 탄성력 계측과 Wang 등(2023)의 Fig. 4가 구분의 근거다. https://doi.org/10.1016/j.vacuum.2015.02.013 ; https://doi.org/10.1002/aisy.202300135

[제안] $F_{\rm limit}=\min(F_{\rm seal},F_{\rm structural},F_{\rm part})$ [N]처럼 여러 실패 모드를 구분한다. $F_{\rm seal}$은 씰 유지 한계, $F_{\rm structural}$은 컵 자체 파단 한계, $F_{\rm part}$는 부품 손상 한계다. 세 값이 상수이고 독립이라는 주장도 하지 않는다. 모두 압력, 예압, 시간, 자세 등의 함수일 수 있다. 검증되지 않은 모드는 값을 임의 입력하지 말고 UNKNOWN 처리한다.

### 2.2 마찰 원뿔의 분모와 미끄럼 후의 상태

기존 조사에서 제안한 정상 압축 반력을 이용한 식을 필요한 부분만 재사용한다. 부품에서 컵을 향하는 법선 $\mathbf n$, 중력 $\mathbf g$ [m/s²], 기타 외력 $\mathbf F_{\rm ext}$ [N]를 둔다.

$$
\mathbf F_r=m(\mathbf a_G-\mathbf g)-\mathbf F_{\rm ext},\quad h=\mathbf n\cdot\mathbf F_r,\quad T=\|\mathbf F_r-h\mathbf n\|.
$$

$$
C=H-h,\qquad C\ge0,\qquad T\le\mu_s C.
$$

$h$는 인장 방향의 signed 요구력 [N], $T$는 접선 요구력 [N], $C$는 씰/접촉부의 압축 반력 [N], $\mu_s$는 무차원 정지마찰계수. 외력 및 관성 항은 붙어 있는 강체에 대한 운동 방정식의 재정리다. 이때 물리 여유는 $M=H-h-T/\mu_s$ [N] ($\mu_s>0$)로 쓸 수 있다. 마찰 분모는 측정 정의가 정확히 일치해야 한다. 제조사 표의 측방 파단력/흡착력 비는 특정 시험조건의 겉보기 비일 수 있어 $T/C$와 자동 동치가 아니다. 관련 원문: https://www.schmalz.com/en-de/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://media.festo.com/media/114150_documentation.pdf

[반례] 액체가 씰을 개선하여 법선 흡착력을 높이면서 접선 마찰을 낮출 수 있다. 따라서 진공 개선 또는 법선 파단력 증가가 반드시 고속 이송 성공의 증가를 뜻하지 않는다. T. Miyake, H. Ishihara, M. Yoshimura (2007), IEEE/RSJ IROS, pp.1920–1925, 건식·습식 유리/콘크리트 비교. https://doi.org/10.1109/IROS.2007.4399417 ; https://cir.nii.ac.jp/crid/1870865118258673664

[제안] 운동마찰이 필요할 때만 $m\dot v_{\rm rel}=T_{\rm signed}-\mu_k C\,\mathrm{sgn}(v_{\rm rel})$ 같은 1차원 축약식을 실험으로 제한 채택한다. $v_{\rm rel}$ [m/s], $\mu_k$ 무차원. 실제로는 슬립이 씰을 변형하고 $C$도 변할 수 있어 계수 고정과 항상 밀봉 가정을 별도로 검증해야 한다. 접선 정지 경계 위반은 미끄럼 위험이지 분리 시간이나 낙하의 충분조건이 아니다. 편심·충격에서의 실제 분리 근거: Cleijpool https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239

### 2.3 큰 정격의 합이 충분하다는 오용: 두 컵의 반례

Festo pp.39,46의 다중 컵 선정 예에서는 총 요구력의 컵 수 균등 배분을 사용한다. 이것은 설계 예의 단순화이며, 모든 동적 배치에서 균등하중을 보장하지 않는다. https://media.festo.com/media/114150_documentation.pdf

[확립/유도] 컵 위치를 기준점 $O$로부터 $\mathbf r_i$ [m], 컵 힘 $\mathbf f_i$ [N], 접촉 모멘트 $\boldsymbol\tau_i$ [N m]라 하면 힘·모멘트 평형은

$$
\sum_i\mathbf f_i=\mathbf F_r,\qquad
\sum_i(\mathbf r_i\times\mathbf f_i+\boldsymbol\tau_i)=\boldsymbol\tau_r.
$$

모멘트 요구량에는 질량중심 편심과 강체 회전의 $\mathbf I_G\boldsymbol\alpha+\boldsymbol\omega\times(\mathbf I_G\boldsymbol\omega)$ [N m]를 동일 좌표계에서 포함한다. 다중 컵의 하중 분배가 모델링 난점이라는 직접 근거는 Lee 등(기존 조사), IEEE TASE, https://doi.org/10.1109/TASE.2025.3629037 ; 새로운 동적 변형 식별 근거 Oliva 등 https://doi.org/10.1109/TRO.2025.3551197 .

예시: 평면 두 컵, 간격 $d$ [m], 순수 법선 인장 요구 $h$ [N], 질량중심 편심 $e$ [m], 개별 컵 모멘트 무시. 양쪽 인장력은

$$
h_1=h(1/2+e/d),\qquad h_2=h(1/2-e/d).
$$

본 보고서의 합성 값으로 $h=20$ N, $d=0.10$ m, $e=0.04$ m, 각 컵 한계 $H_i=15$ N이면 $h_1=18$ N, $h_2=2$ N. 전체 $30-20=10$ N 여유가 있지만 첫 컵은 3 N 초과다. 이 수치는 논문 실험값이 아니라 보존식에서 만든 반례다. 편심이 반대 방향이면 실패 컵이 바뀐다. 개별 접촉 모멘트가 충분한 경우 이 단순 반례의 전제가 달라진다.

[제안] 균등 배분을 기본 물리로 저장하지 말고, 대칭·동일 강성·동일 예압 등 확인된 경우에만 허용한다. 힘 분배가 정정되지 않을 경우 강성 모델을 이용해 가능한 배분을 계산하고, 실제 하중이 그 배분에 따르는지 따로 검증한다. 가능한 배분의 존재만 검사한 것은 그 배분의 실제 실현을 보장하지 않는다.

### 2.4 진공 누설: 압력 변화가 곧 누설이라는 오용

[확립/유도] 이상기체, 공간 균일 압력 및 온도 근사에서 $pV=nRT$를 미분한다.

$$
\dot p=\frac{RT}{V}(\dot n_{\rm in}-\dot n_{\rm out})-\frac{p}{V}\dot V+\frac{p}{T}\dot T.
$$

$p$ [Pa abs], $V$ [m³], $T$ [K], $n$ [mol], $R$ [J/(mol K)], $\dot n$ [mol/s]. 변형으로 $V$가 증가하면 유입·유출 없이도 $p$가 내려간다. 따라서 압력 이력만으로 누설률과 체적 변화를 동시에 유일하게 추정할 수 없다. 실제 연구에서는 C. Huang, Y. Liu, B. Bai, K. Wang (2022), Aerospace 9(5), 228, Eq.16에서 체적 변화항을 포함한다. https://doi.org/10.3390/aerospace9050228

등온·고정 체적·선형 컨덕턴스 및 펌프 근사에서

$$
V\dot p=C_l(p_a-p)-S_p(p-p_u).
$$

$C_l,S_p$ [m³/s], $p_u$ [Pa abs]. 펌프가 꺼진 고립 공간이면 $\Delta p(t)=\Delta p(0)\exp(-C_lt/V)$이다. 따라서 $C_l/V$ [s⁻¹]는 특정 구간의 압력차 감쇠율이며, 체적을 모르면 $C_l$ 자체의 식별은 불가능하다. 근거: 기존 조사에 포함된 Leybold https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size ; 체적변화 반례 Huang 등 위 Eq.16.

[반례] Huang 등은 60 mm 컵으로 도장 벽의 누설을 측정할 때 변형을 제한한 조건에서 펌프를 끄고 압력을 기록했다. Fig. 9 및 Eq.25의 해당 벽 경험식은 $Q=1.372(\Delta p)^{1.105}$ (저자 표기)이다. 지수가 정확히 1이 아니므로 이 곡선을 일정 컨덕턴스로 취급하면 구간에 따라 오차가 발생한다. 해당 숫자의 압력 입력 및 throughput 단위 스케일을 완전하게 확인하지 못했으므로 SI 계수로 복사하지 않는다. 다른 소재의 독립 계수 범위: not found. https://www.mdpi.com/2226-4310/9/5/228

[제안] 일반형 $Q_{\rm leak}=K_l(\Delta p)^b$를 선택할 경우 $Q_{\rm leak}$를 Pa·m³/s로 정의하고 $\Delta p$를 Pa로 정의했을 때 $K_l$의 단위는 Pa^(1-b)·m³/s이다. $b$는 무차원. 원문의 $Q$ 단위가 확인되기 전에는 숫자 1.372를 넣지 않는다. 유량 종류(실제 체적유량, 표준 체적유량, 질량유량, throughput)를 분리하고 입력의 단위 메타데이터가 없으면 실행을 거부한다.

### 2.5 누설-변형의 이력 의존: 단일 지수감쇠에 대한 새로운 반대 증거

Aly & Saif(2026), Science Advances, 실제 습식 연성 접촉 실험에서는 연속 얇은 막의 유동으로 예상한 단일 지수형 복원과 달리 느린 단계 뒤 급격한 분리가 나타났다. 30 mm PVC 컵을 거칠기가 다른 PDMS에 23 N으로 10 s 예압한 조건이며, Fig.1D–F는 두 단계의 변위와 유지시간을 제시한다. $R_q=33.2,21.3,9.3$ µm, 실험당 최소 9회. 거칠기를 33.2에서 9.3 µm로 낮출 때 첫 단계 시간은 거의 10³배 늘었으나 연속 유로 모델의 예상은 약 50–160배였다. 후반 단계의 시간은 $R_q^{-3.43}$에 비례하는 관측을 보고했다. https://doi.org/10.1126/sciadv.aeb4013 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12871455/

논문의 연속 유로 비교식은 다음과 같은 점성유동 근사이다.

$$
\dot V_l=\frac{L_y u_c^3\Delta p}{12\eta L_x}.
$$

$\dot V_l$ [m³/s]는 액체 유량, $L_x,L_y$ [m]는 유로 길이와 둘레 방향 폭, $u_c$ [m]는 유효 틈 높이, $\eta$ [Pa·s]는 점도. 틈 높이의 세제곱 때문에 작은 형상 변화가 유량을 크게 변화시킨다(식에서 유도). 첫 단계에서 유로의 연결성 자체가 변한다는 것이 반례의 핵심이다. 이것은 물을 사용하는 연성 부착 실험이므로 건식 능동 공압 컵의 수치 계수나 전이 변위를 직접 이전할 수 없다. 건식 공장 픽에서 같은 지수 또는 동일 임계치의 독립 재현: not found.

[제안] 습식 프로파일에 한해 두 개의 상태별 누설 계수 또는 연결성 상태 $z$를 시험 후보로 둔다. $Q_l=Q_l(p,z,\text{surface},\text{deformation})$로 하되, 전이 규칙을 임의로 정하지 않는다. 건식은 일단 단순 모델을 유지하고 압력-변위 잔차 및 밀봉 이벤트의 불일치가 지속될 때만 복잡성을 추가한다.

### 2.6 충격·공진·회전이 지배할 때

Cleijpool(2021)은 단단한 컵의 분리를 충격성 하중 피크와, 유연한 컵의 분리를 편심 부품의 아래 방향 가속과 연결했다. 따라서 질량과 최대 가속도 하나만 같은 두 궤적을 동등하다고 판정할 수 없다. 출처: TU Delft 학위논문 저장소 초록 https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239

Oliva, Jongeneel, Saccon(2025), IEEE T-RO는 6차원 탄성 모델을 제시하고 대칭으로 21개 독립 강성 요소의 식별을 5개로 축소했다. 약 1.75 kg 물체를 60° 기울인 정적 상태에서도 자세 예측 오차 규모가 5 mm, 3°였다고 보고한다. https://doi.org/10.1109/TRO.2025.3551197 ; https://research.tue.nl/en/publications/a-compact-6d-suction-cup-model-for-robotic-manipulation-via-symme/

[제안] 작은 변형·한 축에서만 다음 동적 보조모델을 먼저 시험한다(위 논문의 SE(3) 원식과 동일하다고 주장하지 않는다).

$$
m_{\rm eff}\ddot x+c\dot x+kx=F_{\rm drive}(t),\qquad
\omega_n=\sqrt{k/m_{\rm eff}},\quad
\zeta=c/(2\sqrt{k m_{\rm eff}}).
$$

$x$ [m], $m_{\rm eff}$ [kg], $c$ [N·s/m], $k$ [N/m], $F_{\rm drive}$ [N], $\omega_n$ [rad/s], $\zeta$ 무차원. 조화 입력 $F_0\sin\omega t$에 대한 정적 변위 $F_0/k$ 대비 정상 진폭비는 이 선형식에서

$$
G(r)=\big[(1-r^2)^2+(2\zeta r)^2\big]^{-1/2},\qquad r=\omega/\omega_n.
$$

따라서 낮은 감쇠, $r\simeq1$에서 준정적 계산보다 큰 변위가 가능하다. 이는 일반 선형 모델에서의 수학적 반례이지 컵별 공진 주파수의 측정치가 아니다. 해당 산업 컵의 독립 $k,c$ 수치 및 변위–박리 연계 한계: not found. 이 경우에도 $x$만으로 씰 파괴를 선언하지 않는다.

### 2.7 표준·제조사 자료의 권한과 오용

Festo 기술 개요 p.39는 마찰 가이드와 설계 여유를 제공하면서 적용 물체의 실험이 필요하다고 명시한다. Schmalz 또한 유효 면적과 마찰을 실제 조건으로 검토하도록 한다. 두 회사의 선정표는 물리적 파단의 확률 분포도 아니고 적용 관할의 규격 전문도 아니다. https://media.festo.com/media/114150_documentation.pdf ; https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup

HSE는 특정 하중/환경용 장치의 오용, 다공성 물체, 얇은 판의 박리, 오염 및 기울어진 물체의 미끄러짐을 경고한다. 크레인 등 진공 인양 장치 지침을 공장 로봇 셀 전체의 규격 인증으로 확대하지 않는다. EN 13155 최신 전문 및 우리 로봇 셀 적용 조항: not found. https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm

## 3. (c) 계수와 작동 범위: 실제 관측과 제조사 숫자를 분리

### 3.1 숫자 증거 대장

| 근거·분류 | 공개 값·측정 조건 | 반대 증거 및 전용 한계 |
|---|---|---|
| Festo, Basic principles of vacuum technology, p.39 [관행] | 오일 표면 0.1, 젖은 표면 0.2–0.3, 거친 표면 0.6, 목재·금속·유리·석재 0.5; 무차원 마찰 가이드 | 정규분포, 하한 보증, 독립 측정 범위가 아니다. 표면과 컵의 실제 조합을 시험해야 한다. https://media.festo.com/media/114150_documentation.pdf |
| Festo, p.46 [카탈로그] | 원형 지름 30 mm, 게이지압 −0.7 bar(−70 kPa)에서 표준형 40.8 N, 3.5 주름 벨로즈형 20.8 N | 동일 지름·진공인데 약 두 배 차이. 아래 계산 참고. 측정 속도·표면·교정 불확도는 해당 표에서 not found. https://media.festo.com/media/114150_documentation.pdf |
| Ge, Matsuno, Sun, Ren, Tang, Ma (2015), Vacuum 116, 13–20 [실험] | 상용 수동 PVC 컵 림 반경 20 mm, 높이 6 mm. Fig.7의 해당 실험은 예압 20 N 이상에서 분리력 약 75 N으로 포화 | 예압을 더 높여도 파단력 증가를 관측하지 못한 제한적 무효과 사례. 다른 재질, 능동 펌프 및 고속 이송으로 전용 금지. https://doi.org/10.1016/j.vacuum.2015.02.013 |
| Wang 등 (2023), Advanced Intelligent Systems [실험] | 진공 게이지 −10~−80 kPa, 평면 및 곡률 반경 30 mm의 볼록/오목면. Fig.4A–D | 단단한 컵은 약한 진공 구간에서 변형 부족으로 밀봉 실패, 부드러운 단일 소재 컵은 더 강한 진공에서 목 부분 파손. 논문은 각각 −20 kPa 및 −30 kPa 경계 표현을 사용하므로 부호 해석과 장치별 조건에 유의. 범용 압력 한계가 아니다. https://doi.org/10.1002/aisy.202300135 |
| Huang 등 (2022), Aerospace 9, 228 [실험 및 회귀] | 60 mm NBR 이중층 컵 압축의 선형 맞춤 Eq.24(기울기 크기 8.528 N/mm, 저자 식에서 pos는 m로 입력되어 1000배). 특정 도장 벽 누설의 지수 1.105, Eq.25 | 기울기는 그 컵·측정 구간의 회귀값이지 6D 강성 및 동적 감쇠가 아니다. 누설 계수의 SI 단위 확인 및 반복 분포 not found. https://doi.org/10.3390/aerospace9050228 |
| Miyake, Ishihara, Yoshimura (2007), IEEE/RSJ IROS [실험] | 동점도 5000 cSt 실리콘 오일로 거친 콘크리트에서 부착을 달성, 건조 유리와 비슷한 법선 흡착력 보고 | 액체의 씰 효과와 윤활 효과가 상반될 수 있다. 독립 마찰 수치 원문표 및 오차 not found. https://doi.org/10.1109/IROS.2007.4399417 |
| S. Tokuomi, K. Mori (2016), Journal of Robotics and Mechatronics 28(2), 194–197 [실험] | 콘크리트의 청결·분진·젖음, 감압 조건 대기압의 17%로 기술, 조건당 10회. 갈고리 포함 컵의 접선 파단력이 비포함 컵보다 2–4배. Fig.8–9 | 씰 연성도 동시에 달라짐. 긁힘시험의 기계식 갈고리 마찰 비는 고무 컵의 Coulomb 마찰계수가 아니다. 압력 표현의 절대/차압 구별 원자료 확인 필요. https://doi.org/10.20965/jrm.2016.p0194 ; https://www.jstage.jst.go.jp/article/jrobomech/28/2/28_194/_pdf |
| Dontu, Kanhere, Stalin 등 (2024), Frontiers in Robotics and AI 11 [실험] | −80 kPa에서 Smooth-Sil 940/960 수직·수평 파단 비교(Fig.6), 곡률 시험(Fig.7) | 비슷한 파단력에서도 유지시간이 다르고, 작은 반경 25/30 mm에서 더 유연한 쪽이 유리. 법선 최대 힘 하나로 전 공정 유지시간을 대신할 수 없다. https://doi.org/10.3389/frobt.2024.1356692 |

Festo 30 mm 카탈로그 값의 직접 계산: $A_{\rm nom}=\pi(0.03)^2/4=7.0686\times10^{-4}$ m², $\Delta p A_{\rm nom}\simeq49.48$ N. 표준형의 겉보기 비 $40.8/49.48\simeq0.825$, 벨로즈형 $20.8/49.48\simeq0.420$. 동일 명목 지름과 압력에 대한 이탈력 비이며, 면적만의 독립적 측정값은 아니다. 출처는 위 p.46 표를 이용한 본 보고서 계산. 같은 제조사의 다른 지름, 형상, 압력에 이 비율을 상수로 적용하지 않는다.

### 3.2 독립 계수와 식별 실패

아래는 반례에 대응하는 식별 절차 제안이다.

| 계수 | 독립 입력–출력 실험 | 무엇이 식별을 막는가 |
|---|---|---|
| $A_p$ [m²] 및 $F_{\rm break}$ [N] | 압력 단계별 실제 접촉 영역·변위·힘을 동시 계측 | 파단점만 쓰면 형상과 재질의 효과가 한 계수에 혼합됨 |
| $\mu_s,\mu_k$ | 동일 컵/표면, 알려진 압축반력에서 접선력 및 첫 상대운동·지속 슬립을 계측 | 마찰비의 분모를 압력 힘/실제 압축 반력 중 무엇으로 삼았는지 모호하면 전용 불가 |
| $C_l$ [m³/s] | 체적을 고정/계측한 펌프 차단 후 압력 이력, 온도 변화 기록 | 체적 변화, 공급 및 누설이 동시에 바뀌면 단일 압력으로 분리 식별 불가 |
| $k,c$ | 하중의 진폭·주파수와 질량/관성 조합을 독립적으로 바꾸고 힘·상대변위를 측정 | 단일 정적 인장 시험으로 감쇠 식별 불가; 여러 축 강성의 동시 추정이 악조건화될 수 있음 |
| 박리 한계 [N m]와 구조 한계 [N] | 편심, 인장, 접선, 회전의 통제된 조합으로 측정 | 법선 파단력 하나로 복합 하중 한계 추정 불가 |

근거: Ge https://doi.org/10.1016/j.vacuum.2015.02.013 ; Festo https://media.festo.com/media/114150_documentation.pdf ; Huang https://doi.org/10.3390/aerospace9050228 ; Oliva https://doi.org/10.1109/TRO.2025.3551197 ; Cleijpool https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 . 공장별 실측 계수, 온도·마모 및 반복 변동을 포함한 보편 수치 범위: not found.

### 3.3 운영 영역과 정반대 결론의 조건

| 일반 결론 | 반대 결론이 가능한 조건 | 제한 또는 대응 |
|---|---|---|
| 진공을 키우면 유지 성공률 증가 | 연한 컵의 형상 수축/구조 파괴, 연성 부품 변형 | 소재·형상별 파단과 제품 손상 제한. Wang Fig.4 https://doi.org/10.1002/aisy.202300135 |
| 예압을 더 키우면 강해짐 | 이미 완전 밀봉되어 예압 증가의 효과가 포화 | 초기 밀봉과 이후 강도를 따로 식별. Ge Fig.7 https://doi.org/10.1016/j.vacuum.2015.02.013 |
| 윤활이나 물은 언제나 흡착에 해로움 | 액체가 미세 유로를 씰링하지만 접선 마찰을 감소시킴 | 누설 모델과 마찰 모델을 분리. Miyake https://doi.org/10.1109/IROS.2007.4399417 |
| 강성이 큰 컵이 항상 유리 | 형상에 순응하지 못해 씰 형성 실패하거나 충격을 전달 | 낮은 예압/진공, 곡면 및 급격한 하중은 독립 검증. Wang, Cleijpool https://doi.org/10.1002/aisy.202300135 ; https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 |
| 유연한 컵이 항상 유리 | 자세 오차, 편심, 립 변형 및 파단이 지배 | 정확도와 파괴를 별도로 판정. Oliva, Wang https://doi.org/10.1109/TRO.2025.3551197 ; https://doi.org/10.1002/aisy.202300135 |
| 최대 가속만 같으면 같은 하중 | 충격, 회전, 편심 및 시간 이력 다름 | 궤적·모멘트와 실제 상대변위를 기록. Cleijpool https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 |
| 컵 수를 늘리면 항상 안전 | 한 컵 씰 파괴가 공통 회로 압력 또는 다른 컵 하중에 영향을 미침 | 회로 및 컵별 하중의 재계산. Wang https://doi.org/10.1002/aisy.202300135 ; Calabrese https://doi.org/10.3390/app12189212 |
| 부품을 끝까지 붙잡으면 공정 성공 | 부품의 상대 자세 오차 또는 제품 손상 허용치 초과 | 유지, 자세 품질, 제품 품질 분리. Oliva https://doi.org/10.1109/TRO.2025.3551197 ; 제품별 자국·코팅 전사·배터리 파우치 손상 수치 not found |

## 4. (d) 실제 실패 및 공개 계측 이력의 증거 수준

### 4.1 급가속 분리 시험 — Cleijpool (2021)

Bram Cleijpool, Experimental quantification of gripper limits determined by product detachment in a practical set up: Applied on high-speed case packing of packaged food, TU Delft 석사학위논문(2021). https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 ; https://repository.tudelft.nl/record/uuid%3A32ef3d3e-974c-42c8-9137-33ca69d06239

공개 저장소 초록에서 확인한 실제 동적 실패 기전은 §2.6과 같다. 압력과 중량 합만으로 정상 여유를 계산하는 모형이 어떤 실패 모드를 누락할 수 있는지 보여준다. F/T 센서의 z축 최대 측정오차 8%가 보고된 점이 특히 유용하다. 학위논문 PDF는 저장소에 표시되지만 이번 검색에서 전문 직접 열람에 실패했다. 따라서 정확한 하중/가속 파형 그림 번호, 실측 진공 이력의 그림·표, raw 파일, 압력센서 불확도, 시험당 표본수: not found. 이 학위논문은 동적 반례의 근거이지 완전한 압력-실패 보류 데이터로 채택하지 않는다.

### 4.2 실제 포장기 컵 분리 — Calabrese 등 (2022), Applied Sciences

F. Calabrese, A. Regattieri, M. Bortolini, F. G. Galizia (2022), Applied Sciences 12, 9212, Data-Driven Fault Detection and Diagnosis: Challenges and Opportunities in Real-World Scenarios. https://doi.org/10.3390/app12189212 ; 공개 대학 PDF https://cris.unibo.it/retrieve/28f6b8c4-e67d-4320-88c2-27f648f20511/Data-Driven%20Fault%20Detection%20and%20Diagnosis%20Challenges%20and%20Opportunities%20in%20Real-World%20Scenarios.pdf

§4.3, p.8의 Dataset 3은 4개 흡착컵으로 회전하며 포장재를 보내는 설비다. 주기 0.134 s, 압력 취득 10 kHz. 정상·1개 분리·2개 분리라는 세 조건의 압력 파형이 Fig.3(a)에 있다. 2개 분리 시 기능 유지가 불가능하다고 서술한다. Fig.3(b)는 별도의 조건을 이어 붙인 모의 순서이며 단일 연속적인 실제 연쇄 파괴와 동일시하면 안 된다. Table 1(p.7)은 각 조건의 취득시간 15.99, 11.65, 3.52 s를 제시한다.

§5.3, Table 6(p.14) 및 Fig.10(p.15): 첫 고장 검출 지연 0.67 s(5주기), 두 번째는 0 s(논문 알고리즘 평가). 센서 데이터 10 kHz와 고장 판정의 신속성은 같은 개념이 아니다. 특히 인과적 검출과 예측 성능을 혼동하면 안 된다. 한 조건의 정상/고장 압력 파형만 보고 부품 분리 전에 예측할 수 있었다고 해석하지 않는다.

Data Availability Statement(p.19)에 산업 데이터는 제3자 허락이 필요하다고 명시한다. 공개 파형은 있으나 다운로드 가능한 개별 원시 파일, 센서 모델·압력 단위의 그림 직접 확인, 교정 불확도, 실제 운동 이력: not found. 본문/캡션과 표는 읽었으나 p.8,14,15의 PDF screenshot 요청은 실패했다. 따라서 그래프의 수치 디지타이즈는 하지 않았다.

### 4.3 습식 접촉 분리의 실측 압력 — Aly & Saif (2026)

A. Aly, M. T. A. Saif, Self-modifying percolation governs detachment in soft suction wet adhesion, Science Advances 12(6), eaeb4013, 2026. https://doi.org/10.1126/sciadv.aeb4013 ; https://pubmed.ncbi.nlm.nih.gov/41637506/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12871455/

§Materials and Methods의 interfacial spatiotemporal pressure mapping: 분리 변위의 Fig.1 실험과 공간 압력 계측의 컵 크기가 다름에 유의한다. 후자는 50 mm PVC 컵, 립 반경 13 mm, 중심과 립 내 두 위치의 절대압 센서 Honeywell ABP2LNNT400KA2A3XX(0–400 kPa)로 구성되었다. 센서 간 대기압 기준 보정 및 간헐적인 2 kPa 오프셋 제거가 보고되어 있다. 압력 샘플 간격 234 ms(4.3 Hz), 별도의 변위 영상 30 fps. 해당 센서 범위와 수정한 오프셋은 전체 측정 불확도가 아니다. 잔류 교정 불확도, 시각 동기 및 신뢰구간의 완전한 평가: not found.

원자료 위치: 논문 Data and materials availability에서 Illinois Data Bank DOI를 명시한다. https://doi.org/10.13012/B2IDB-5929348_V1 . 논문의 Fig.1D–F 및 압력 전선의 본문/그림, 보충자료 및 원데이터·분석 스크립트가 공개되었다고 저자들이 밝힌다. 이번 조사에서 DOI 리디렉션과 데이터 레코드 직접 열람이 막혀 개별 파일명 및 압력 표의 실제 행, 열, 단위를 확인하지 못했다. 원시 데이터 보류 검증은 실행하지 않았다. 본 자료는 **습식 박리 모델 반례**이지 가속 로봇 픽의 낙하 벤치마크가 아니다.

### 4.4 체적변형 및 초기 부착 실패 — Huang 등 (2022)

C. Huang, Y. Liu, B. Bai, K. Wang, The Flying and Adhesion Robot Based on Approach and Vacuum, Aerospace 9(5), 228. https://doi.org/10.3390/aerospace9050228 ; https://www.mdpi.com/2226-4310/9/5/228

Fig.21/22에는 흡착과 누설에서의 압력 시간 곡선 및 압력 변화율 비교가 제시된다. Fig.26의 도장 벽 비교에서는 체크밸브 유무의 압력 곡선이 거의 중첩된다는 무효과 관측을 보고한다. 그러나 Fig.27의 접근 충돌 시험에서는 체크밸브 사용 시 접근속도 상한을 600에서 850 mm/s로 늘릴 수 있었다고 기술하면서도 성공률을 보장하지 못한다고 명시한다. 정적 압력 파형의 유사성이 동적 초기 부착의 동일성을 보장하지 않는 또 하나의 사례다. Fig.17의 시험장비에서 거리 취득 250 Hz, IMU 400 Hz로 보고된다. 압력센서 교정 불확도, 개별 실패와 동기화된 원시 압력/가속 파일: not found. 원문 Data Availability Statement는 not applicable. 이 사례는 초기 충돌 부착의 증거이며 유지 중 낙하로 분류하지 않는다. 해당 MDPI 페이지의 직접 열람은 제한되었으나 출판사 검색 인덱스의 본문·캡션에서 확인한 내용만 썼다.

### 4.5 흡착 유지 중 상대 자세 — I.AM. 공개 데이터

A. A. Oliva, M. J. Jongeneel, A. Saccon (2024), I.AM. Archive containing experiments of a UR10 with suction gripper holding a Variable Inertia Object for suction cup stiffness identification, 4TU.ResearchData. https://doi.org/10.4121/4567b5a9-f869-4cc5-af08-39f02feb5bed ; https://research.tue.nl/en/datasets/iam-archive-containing-experiments-of-a-ur10-with-suction-gripper-2/ . 관련 논문(2025): https://doi.org/10.1109/TRO.2025.3551197 .

저장소는 서로 다른 관성 물체의 유지 중 계수 식별 및 검증용 실험 기록을 안내하며 CC BY-NC-SA 4.0을 표시한다. 따라서 실제 상용 활용 시 별도 라이선스 확인 필요. 본 데이터는 상대 자세/탄성 검증의 후보이다. 낙하 라벨, 압력 센서 채널, 개별 파일명, 센서 교정 불확도 및 시간 벡터는 이번 조사에서 원시 파일에 접근하지 못했으므로 not found. 자세 오류의 논문 보고치 5 mm/3°를 새 제품의 합격 허용오차로 사용하지 않는다.

관련 M. J. Jongeneel, A. A. Oliva, F. Nordfeldth, R. Duarte, S. Eisinger, H. Sandee, C. Lacoursière, A. Saccon (2024), Evaluating the Sim-to-Real Gap for Contact-Rich Robotic Manipulation Tasks using Suction Cups, 공개 preprint HAL. https://hal.science/hal-04673156/ ; 프로젝트 데이터 안내 https://impact-aware-robotics-database.tue.nl/ . 저자 측 설명은 6D 모델 및 시뮬레이션을 모션캡처와 힘/토크로 비교했음을 보여준다. 본문 접근 차단으로 세부 오차와 실패율을 독립적으로 확인하지 못해 수치 벤치마크로 채택하지 않는다.

### 4.6 실제 사고: 정격 합계·압력 경보·전원 가정의 실패

| 사례 | 보고된 실패 경로 | 모델이 반영해야 할 것 | 검증 한계 |
|---|---|---|---|
| OSHA Accident Summary 201798139, 2004-01-23, 미국 | 710 lb 알루미늄 판을 취급할 때 1,000 lb 정격 컵 3개가 장착되어 있었으나 장비 전원과 진공장치 연결, 손상된 컵과 호스 및 누설 피팅, 정비·시험 결함이 조사됨 | 명목 정격 합계로 정상 작동 추정 금지. 전원 및 공압 연결 상태를 별도 모델링 | 당시 압력, 가속, 하중 분포 및 독립 교정 not found. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201798139 |
| H. Cierpich, R. Harrison, L. Styles (2005), NIOSH CA/FACE 04CA002 | 위와 동일한 사고에 대한 별도 조사 보고서. 진공장치 전원 분리·점검·위험구역 접근 제한 권고 | 동일 사건의 두 출처를 별개 사고 표본으로 세지 않음 | 보고서 레코드 요약 확인, 전문 직접 접근 실패. https://doi.org/10.26616/NIOSHSFACE04CA002 ; https://stacks.cdc.gov/view/cdc/168921 |
| IMCA Safety Flash SF 02/19 (2019-02-13) | 약 1.8 t 파이프 진공 이송 중 씰 마모·부분 교체 및 정렬 부품 결손이 지적된 낙하 아차사고; 사전 경보가 울리지 않았다고 보고 | 씰의 나이·정비 이력, 설치 위치와 경보가 실제 실패에 선행하지 않는 가능성 | 산업계 사례 보고로 인과 기여도 확정 불가; 압력 이력/가속/센서 오차 not found. https://www.imca-int.com/resources/safety/safety-flashes/0219-high-potential-near-miss-dropped-line-pipe-after-vacuum-lifter-failed/ |

이 사례들의 사고 빈도, 장비별 노출시간, 비교 집단: not found. 따라서 이를 가지고 공장 픽의 낙하확률, 마모 Weibull 형상모수, 압력 한계의 수치를 추정하지 않는다. 실패 모드 발견을 위한 근거로만 사용한다.

### 4.7 새 공개 데이터의 실제 사용 가능성

| 자료 | 실측 압력 | 실패/자세 관측 | 원시 접근 및 불확도 | 채택 범위 |
|---|---|---|---|---|
| Cleijpool 2021 | 위치 not found | 동적 분리 | 학위논문 링크, F/T z 최대 오차 8%; raw·압력 불확도 not found | 동적 반례 |
| Calabrese 2022 Fig.3(a) | 있음 | 컵 개수별 분리 조건 | 제3자 허락 필요, raw not found; 교정 not found | 압력 고장 파형의 공개 근거 |
| Aly/Saif 2026 | 국부 시공간 압력 | 습식 분리 | DOI 공개, 내부 미확인; 센서 범위 및 2 kPa 보정 보고 | 습식 모형 반증 |
| Huang 2022 Fig.21/22/26 | 있음 | 부착/충돌 결과 | 원시 파일 및 불확도 not found | 체적·누설 및 부착의 부분 검증 |
| Oliva 2024/2025 | 채널 not found | 유지 자세 | 공개 데이터 레코드, 파일 내부 미확인; 보정 not found | 동적 탄성 부분 검증 |

출처는 각 절의 URL. 결론적으로 **동일 급가속 낙하/슬립 시험에서 컵별 진공, 실제 운동, 독립 영상 라벨, 원시 파일 및 계측 불확도까지 모두 확인한 새로운 공개 자료: not found.** 기존 조사 Rocca(2025) 데이터는 압력·TCP·F/T 기록 후보이나 낙하/슬립의 독립 라벨 확인이 남아 있다. https://doi.org/10.5281/zenodo.17572045 . 본 보고서는 해당 ZIP을 다운로드하지 않았다.

## 5. (e) 보류 검증: 실패를 드러내는 시험 계약

### 5.1 목적과 사전등록

기존 일반 조사에서 제안한 압력·운동 검증을 보완한다. 이번 판정은 양의 여유에서도 발생하는 실패, 접촉 모형의 외삽, 동적 시간 간격, 센서의 유한 해상도를 별도 검증한다. 사전등록 시점에 고정할 모델은 M0(단일 압력·정적 힘/마찰), M1(컵별 압력 및 힘/모멘트 분배), M2(실측 강성·감쇠가 확보된 경우의 동적 변형 및 검증된 씰 실패 경계) 세 팔이다. M2가 항상 우월하다고 가정하지 않는다. 이들은 제안 이름이다. 모델 비교의 과학적 근거는 Oliva의 탄성 식별 및 실제 분리의 Cleijpool 연구 https://doi.org/10.1109/TRO.2025.3551197 ; https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 .

### 5.2 C-M120-01 — 편심 반례를 잡는 합성 회귀시험

완전히 지정한 입력(실험 문헌의 값이 아니라 유도식의 검증 사례):

| 입력 | 합성 값 |
|---|---|
| 부품 질량 | 1.5 kg |
| 중력 크기 | 9.81 m/s² |
| 컵 간격 및 질량중심 편심 | $d=0.10$ m, $e=0.04$ m |
| 컵별 유효면적 | $A_p=5.0\times10^{-4}$ m² |
| 압력 | 두 컵 모두 $p_a=100$ kPa abs, $p_c=70$ kPa abs로 일정; $\Delta p=30$ kPa |
| 가속 이력 | $a_z(t)=20t$ m/s², $0\le t\le0.2$ s; 이후 4 m/s²를 0.3 s까지 유지 |
| 모형 경계 | 회전 및 접촉 모멘트 무시, 접선하중 0, 누설/압력 변경 없음, 각 컵 정상 유지력 15 N |
| 판정 출력 | 컵별 요구력과 최초 준정적 한계 교차시각, 전체 요구력, 위험 종류 |

$h=1.5(9.81+20t)$ [N], $h_1=0.9h$, $h_2=0.1h$이다. $h_1=15$에서 $t_\star=(15/(0.9\times1.5)-9.81)/20\simeq0.06506$ s. 반면 전체 힘은 $t=0.2$ s에서 20.715 N이므로 총 한계 30 N을 넘지 않는다. M0의 총힘 판정은 전 구간 유지 여유 양수이고 M1은 첫 컵 경계 위반을 반환해야 한다. 여기서 위험 라벨은 실제 낙하가 아니다. 초기 컵의 강성·모멘트 가정을 변경하면 식도 달라져야 한다.

사전 허용오차(합성 수치 시험용 제안): 힘의 최대 절대오차 0.01 N, 최초 경계 시각 오차 0.005 s, 위험 컵 식별 오류 0건, 자동 DROPPED 선언 0건. 물리 시간 간격을 반으로 나눈 수렴시험에서도 계약을 만족해야 한다. 이 값은 실기 허용오차나 산업 안전 기준이 아니다. 실제 엔진 실행 결과: not found.

### 5.3 C-M120-02 — 공개 데이터의 진짜 보류 분할(미실행)

I.AM. Variable Inertia Object 데이터(https://doi.org/10.4121/4567b5a9-f869-4cc5-af08-39f02feb5bed)를 가져와 컵 ID와 실험 단위를 확인한 후 관성 구성을 그룹 단위로 분리한다. 입력은 전체 시간축의 실측 TCP 위치/자세, 가속 이력(센서 또는 사전 고정한 미분 방식), 물체 질량/관성 및 초기 상대 자세, 압력 이력이 존재하는 경우 해당 이력이다. 특정 파일명 및 정확한 입력 파형은 원시 미열람으로 not found. 데이터를 확인하면 관성 구성을 사전 고정한 ID 정렬로 나누고 마지막 그룹 전체를 보류한다. 학습 그룹에서만 강성·감쇠를 맞춘 후 보류 그룹의 자세 [mm, deg]와 힘 [N]·모멘트 [N m]를 예측한다. 압력이 없으면 공압 예측 검증은 제외하고 그 사실을 표시한다. 낙하 라벨이 없다면 낙하 검증도 제외한다.

Aly/Saif 데이터(https://doi.org/10.13012/B2IDB-5929348_V1)는 습식 프로파일 전용으로 거칠기·시험 ID별로 분할한다. 예압 23 N/10 s의 30 mm 변위 시험과 50 mm 압력시험을 동일 조건으로 합치지 않는다. 입력은 해당 시험의 예압, 초기 형상·압력, 표면, 시간축; 관측량은 정규화된 변위, 유지/분리시간 [s], 가능할 경우 위치별 압력 [kPa]. 첫 단계 분리시간의 큰 비선형성을 모델이 재현하는지 검사한다. 건식 로봇 가속 모델의 성능으로 집계하지 않는다. raw의 구체적 파일 및 독립 예측 결과: not found.

공개 데이터는 논문 결과를 이미 아는 상태라서 진정한 블라인드 신규 실험과 구분한다. 그룹 분할을 사용하고 출력값을 기준으로 그룹을 골라서는 안 된다. 어떤 변수/라벨이 있는지도 확인하기 전에는 보류 검증 완료라고 하지 않는다.

### 5.4 C-M120-03 — 신규 실물 반증 시험, 구체적 입력 계약

실제 시험장치 및 운영 한계가 제공되지 않았으므로 아래 수치는 시뮬레이터 입력 이력을 정의하는 **합성 시험 설계 예시**이다. 실물에 그대로 실행하라는 지시가 아니며, 실제 실행값은 자격 있는 담당자가 보호 치구에서 허용범위를 별도 결정해야 한다. HSE: https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm

| 항목 | 보류 프로토콜(설계 예) |
|---|---|
| 물체/컵 | 동일 배치의 컵과 부품, 시험 전에 질량 0.50 kg인 합성 입력을 고정. 실제 측정값이 다르면 동결 전 변경 기록 |
| 초기 상태 | 수평 컵, 접촉 예압 및 물체 온도는 독립 교정 기록으로 동결; 합성 초기 진공차 40 kPa |
| 공압 입력 | 압력 재생 팔: $p_a=100$ kPa, $p_c=60$ kPa 일정 명령, 실제 공동 이력은 보류 전 입력 채널로만 전달. 예측 팔: 동일 밸브 명령과 계측된 유량 및 초기 압력을 입력으로, 압력 이력은 관측값으로 보류 |
| 가속 이력 A | $a_x=0$에서 0.20 s 동안 4 m/s²로 선형 증가, 0.20–0.40 s 유지, 0.40–0.60 s 선형 감소 |
| 가속 이력 B | 같은 최고 4 m/s², 0–0.02 s 선형 증가, 0.02–0.40 s 유지, 0.40–0.42 s 감소; 정착은 0.60 s까지 기록 |
| 편심 | 합성 비교 기준 0 및 10 mm. 실물 시험값은 실제 제품과 보호 설비의 안전 검토 후 동결 |
| 출력 | 최초 slip 시간과 상대변위, 상대 자세, 압력 이력, 컵별 분리, 부품 낙하, 회로/장치 상태, 의도적 해제 라벨 |

가속 프로파일 A/B는 같은 최대값이지만 램프가 다르므로 최대가속만 쓰는 모델과 시간 이력 모델을 구별한다. 가속 변화율은 각각 20 및 200 m/s³(합성값 계산). 물리적으로 실제 구현 가능한 모션인지, 컵의 안전 한계가 무엇인지는 not found. 기존에 독립 계측한 $A_p,\mu_s,C_l,k,c$ 및 초기 예압만 사용하며 보류 파형의 결과에 맞추지 않는다. 미끄러짐과 컵 탄성 변위를 영상으로 구별하고, 압력 센서만으로 정답 라벨을 만들지 않는다. 양압/부품 손상 등 적용영역 밖의 조건은 승인 없는 실제 시험으로 수행하지 않는다.

### 5.5 허용오차 및 실패 판정의 선등록

다음 식과 숫자는 이 연구의 제안이며 제품별 요구사항을 대신하지 않는다. 계측 불확도는 JCGM 100:2008의 원리(기존 조사에서 사용)를 따른다. https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/committees/jc/jcgm/publications/

| 지표 | 정의·단위·분모 | 통과 계약 선택 |
|---|---|---|
| 압력 예측 | $E_p=\sqrt{\sum_{j=1}^N(\hat p_j-p_j)^2/N}$ [kPa], 유효한 같은 시간의 샘플 $N$ | 힘 오차 예산 $\epsilon_{F,p}$ [N]과 유효면적 [m²]에서 $\epsilon_p=\epsilon_{F,p}/A_p$ [Pa] 결정. 예: 합성 $A_p=5\times10^{-4}$ 및 0.5 N 배정 → 1 kPa |
| 순간 최대 압력 오차 | $\max_j|\hat p_j-p_j|$ [kPa] | RMSE와 별도. 긴 정상 구간으로 짧은 파괴 직전 오차 희석 금지 |
| 상대 자세 | $E_x=\sqrt{\sum_j\|\hat{\mathbf x}_j-\mathbf x_j\|^2/N}$ [mm], 회전 오차 $\arccos((\mathrm{tr}(\hat R_j^\top R_j)-1)/2)$ [rad, deg 환산] | 실제 부품 배치 허용오차에서 센서/로봇/컵 모델 몫을 사전 할당. 현재 제품 허용오차 not found |
| 사건 시각 | $\hat t_e-t_e$ [ms], 해당 사건을 양쪽에서 모두 관측/예측한 시험만 | 허용 상대변위 $x_{\rm tol}$ [m]와 상대속도 상한 $v_{\rm max}$ [m/s]에서 $\epsilon_t\le x_{\rm tol}/v_{\rm max}$; 합성 0.5 mm/0.05 m/s → 10 ms |
| 거짓 안전 | $\mathrm{FS}=N_{\rm predicted\ retain,\ observed\ fail}/N_{\rm observed\ fail}$ [무차원] | 실패가 없는 경우 undefined; 위험/UNKNOWN 판정을 분리하고 미검출을 시각오차 계산에서 숨기지 않음 |
| 거짓 위험 | $\mathrm{FA}=N_{\rm predicted\ fail,\ observed\ retain}/N_{\rm observed\ retain}$ [무차원] | 정확도 향상을 위해 임의로 모든 사례를 실패 처리하지 않음 |
| 판정 불가 | $N_{\rm UNKNOWN}/N_{\rm attempted}$ | 전체 시도 수로 나눔. 적용영역 밖 및 불확실 판정을 제외해 성능 부풀리기 금지 |
| 실제 유지율 | $N_{\rm retained\ until\ intended\ release}/N_{\rm attempted}$ | 초기 밀봉 실패를 포함한 전체 시도 수; 별도로 초기 밀봉 성공 조건부 유지율을 병기 |

위 수치 예시는 오류 예산의 계산을 보여줄 뿐 공장 합격치로 승인한 값이 아니다. 시간 오차 10 ms가 요구되는데 압력 센서가 Aly/Saif 실험처럼 234 ms 간격이면 해당 채널만으로 그 계약을 평가할 수 없다. https://pmc.ncbi.nlm.nih.gov/articles/PMC12871455/ . 결과를 본 뒤 합격 기준을 늘리는 대신 더 빠른 계측 또는 판정 불가를 선택한다.

압력과 면적 오차가 독립이라고 가정한 $u_H^2=A_p^2u_{\Delta p}^2+\Delta p^2u_A^2$ [N²]를 출발점으로 하되 상관이 있으면 공분산 항을 더한다. 모델 자체의 편향은 센서 불확도와 분리한다. 시험 전 정의한 허용오차 $\epsilon$과 비교 오차 $e$, 비교에 대한 확장불확도 $U$가 있으면 $|e|+U\le\epsilon$일 때만 보수적으로 합격, $|e|-U>\epsilon$일 때 불합격, 그 사이 미결정으로 분류하는 제안을 채택한다. 근거: https://doi.org/10.59161/JCGM100-2008E . 경계 주변 비선형 및 상관을 무시한 계산의 타당성은 별도로 평가한다.

희귀 실패를 시험 단위로 분석한다. 독립 Bernoulli 가정 아래 실패 0회일 때 단측 95% 상한은 $1-0.05^{1/n}$이다(확률식에서 직접 유도). 0회 실패인 시험 30개는 상한 약 9.5%로 실패 가능성을 배제하지 못한다. 연속 샘플 10만 개를 독립 픽 10만 회로 세지 않는다. 실제 허용 실패확률, 시험 비용 및 충분한 독립 시도 수: not found. 시험의 물체/컵/날짜 단위 군집과 센서 실패를 별도 기록하고 반복의 독립성 가정을 검토한다.

## 6. 공통 물리 엔진에 필요한 최소 변경

기존 프로젝트 문서에서는 물리시간·좌표·단위·상태·결합·결과 검증 및 저장/복원을 공통 엔진의 역할로 둔다. 다음은 이 원칙을 적용한 제안이며 현재 구현 검증 결과가 아니다.

1. 기존 기본 모델을 삭제하지 않고 QUASISTATIC_SCREEN으로 명명한다. 출력은 물리 여유[N] 및 설계 여유[N]와 적용영역 플래그다. FORCE_MARGIN_POSITIVE와 VERIFIED_RETENTION은 다른 상태다.
2. 컵별 공동 압력, 씰 상태, 면적과 변형, 밸브 연결, 컵·부품 표면 ID를 별개 상태로 저장한다. 실측압력 재생 모드와 예측 모드의 검증 결과를 구별한다.
3. 편심 및 복합 하중에서 힘·모멘트 분배 모델을 우선 사용한다. 동적 변형의 계수는 독립 검증된 프로파일에서만 활성화한다.
4. 초기 부착, 슬립 위험, 영상으로 검증된 슬립, 국부 씰 실패, 컵 분리, 전체 부품 분리, 낙하, 의도적 해제, UNKNOWN을 서로 다른 사건으로 정의한다. 부품 위치/자세와 손상 판정도 독립 출력한다.
5. 공장 스케줄 틱에서 단순 평균 가속으로 계산하지 않는다. 예를 들어 합성 1 ms 가속 펄스가 20 ms 샘플 경계 사이에 놓이면 시작/종료 샘플만으로는 펄스를 놓칠 수 있다(샘플링의 직접적인 반례). 구간별 최대 요구력 및 최저 여유와 밸브/하중의 이벤트 교차를 추적하고 시간 간격 절반의 수렴시험을 수행한다. 실제 허용 샘플 간격은 시험 및 센서 대역폭에 따라 결정한다. 문헌 근거: Calabrese 포장기 10 kHz 취득 및 실제 주기 https://doi.org/10.3390/app12189212 ; 동적 충격 Cleijpool https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 .
6. 재시작에 필요한 압력·탄성 변형·변형속도·씰 상태·밸브와 공압원 이력, event time, 누적 소비를 저장한다. 변형 이력을 사용하지 않는 모델에서 해당 항목은 비활성으로 명시한다. 에너지 $E=\int P_e dt$ [J/회], 공기 사용 $V_N=\int q_N dt$ [기준 m³/회]를 실제 모든 시도 수로 나누고, 실패/재시도에 의한 소비도 포함한다. 미사용 컵 및 씰 손상에 의한 에너지 손실의 근거: Wang 등 https://doi.org/10.1002/aisy.202300135 .
7. 범위 바깥에서 계수를 자동 채우거나 가장 가까운 재질의 수치를 무조건 사용하지 않는다. FAIL은 모델이 물리 한계 위반을 계산한 경우에도 실제 낙하 라벨과 분리한다.

### 6.1 공정별 반례 프로파일(새 실험의 우선순위)

| 공정 | 반드시 분리할 교란 | 수치 상태 |
|---|---|---|
| 배터리 파우치/연성 부품 | 제품 변형과 씰 형상의 결합, 압력-면적 변화 및 제품 손상 | 해당 제품별 독립 수치 not found. 연성 변형의 관련 실험 https://doi.org/10.1002/aisy.202300135 |
| 금속 판재 | 유막, 접선 마찰, 편심, 판재 오버행과 박리 | Festo의 가이드만 있음, 실제 소재 계수 not found. https://media.festo.com/media/114150_documentation.pdf ; https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm |
| 코팅·습식 공정 | 젖음이 씰과 마찰에 반대 효과, 잔사/표면 손상 | 습식 반례는 있음, 실제 코팅별 손상 수치 not found. https://doi.org/10.1109/IROS.2007.4399417 ; https://doi.org/10.1126/sciadv.aeb4013 |
| 조립 정렬 | 컵 변형에 따른 상대 자세, 유지 여부와 배치 성공을 분리 | 공개 변형 벤치마크 후보, 실제 조립품 허용오차 not found. https://doi.org/10.1109/TRO.2025.3551197 |
| 고속 포장/물류 | 피크, 편심, 컵별 실패, 실제 검출 지연 | 동적 분리 및 포장기 고장 연구 확인, 전체 원시 결합 검증 not found. https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 ; https://doi.org/10.3390/app12189212 |

### 6.2 적용영역 및 판정 규칙 제안

독립 시험으로 정의한 범위 내에서만 $M$의 범위 $[M_L,M_U]$를 산출한다. 단순한 보수 예는 $h\ge0$, $\mu_L>0$, $H\in[H_L,H_U]$, $h\in[h_L,h_U]$, $T\in[T_L,T_U]$, $\mu\in[\mu_L,\mu_U]$인 경우 다음과 같다.

$$
M_L=H_L-h_U-T_U/\mu_L,\qquad M_U=H_U-h_L-T_L/\mu_U.
$$

모든 힘 [N], 마찰 무차원. 이는 독립성이나 분포를 가정하지 않는 직사각형 구간의 최악/최선 조합에서 나온 수학적 경계이며, 실제 가능한 조합보다 넓을 수 있다. $M_U<0$이면 이 단순 모델 내에서 평형 불가, $M_L>0$이면 단순 평형 조건 통과, 그 외 미결정. 씰 안정·박리·동적 변형을 별도 검증하지 않았거나 외삽이면 양의 여유라도 UNKNOWN. 표면 조건에 따른 마찰의 불확실성 및 동적 모드의 반례 근거: https://media.festo.com/media/114150_documentation.pdf ; https://doi.org/10.1002/aisy.202300135 ; https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 .

## 7. 검토한 한계, 미해결과 채택하지 않은 주장

| 요구 사항 | 이번 판정 |
|---|---|
| 건식 급가속 픽에서 단순 모델의 실제 독립 재현 실패율 | not found. 직접 모형 비교와 특정 실패 기전의 증거를 구분 |
| 모든 컵/표면/온도/마모 조건의 보편 마찰계수, 누설계수, 동적 강성·감쇠 | not found. Festo 가이드와 개별 논문 값을 일반화하지 않음 |
| 압력·가속·슬립/낙하 라벨을 동일 시험에서 동기화한 완전한 원시 파일 및 추적 가능한 계측 불확도 | not found. Calabrese 산업 데이터는 제한, Aly 및 I.AM. 원시 파일은 미열람 |
| 동적 분리의 보편 가속·jerk 한계 및 실제 제품 손상 한계 | not found |
| 안전계수 하나로 모든 실패 모드를 포괄한다는 입증 | not found. 실제 사고와 컵 소재별 반례는 그러한 해석의 한계를 보여줌 |
| 모델 코드가 합성 또는 공개 보류 시험을 통과했는가 | not found. 시험 계약과 합성 기준값은 제시했지만 실행하지 않음 |
| 규격 최신 전문과 우리 설비에 대한 법적 적용 판정 | not found |
| 실제 공장별 합격 허용오차 | not found. 제안한 예시를 승인 기준으로 사용 금지 |

원문 접근 상태: Festo PDF p.39,46은 화면까지 확인하였다. Calabrese 대학 공개 PDF의 본문/표와 Tokuomi 논문 텍스트를 열어 읽었으나 해당 PDF 스크린샷 도구 요청은 실패했다. Cleijpool은 TU Delft 초록 및 서지까지만 확인했다. Oliva 논문은 IEEE 및 TU Eindhoven 초록/서지와 공식 데이터 안내, Wang은 Cambridge 원문 레코드와 출판사 검색 인덱스의 본문/캡션을 사용했다. 해당 전문 PDF 요청은 차단되거나 실패했다. Huang 및 Aly는 출판사/PMC 검색 인덱스의 본문·Methods·캡션과 공식 서지·데이터 공개 문구를 사용했으며 직접 열람 제한을 명시한다. HAL preprint 및 일부 DOI 데이터 원시 파일은 접근하지 못했다. 따라서 숫자를 그래프에서 임의 추정하거나 원시 파일을 다운로드/피팅했다고 주장하지 않는다. 모든 공개 자료의 실제 독립 보류 계산은 미수행이다.

본 보고서의 비지시 선택 사항은 두 컵 편심 합성 사례, 1차원 진동 보조모형, 상태별 누설 후보, 보류 그룹 분할 기준, 허용오차의 예시와 미결정 규칙이다. 이는 프로젝트 의사결정자가 아직 승인하지 않은 제안으로 기록한다. 공압·접촉 모델을 임의로 무겁게 만드는 것이 목적이 아니라 **반례를 통과한 부분만 승격시키는 것**이 목적이다.

## 8. 최종 권고 — 이 시각이 우리 사례에서 변경하는 것 → 직접 출처

| ID | 우리 사례에서 바뀌는 내용 | 근거·원문 URL |
|---|---|---|
| M120-C01 | $H=\Delta p A$를 파단력 보증이 아닌 압력힘으로 제한. 명목면적, 실제 압력면적, 파단력 환산면적 별도 저장 | Festo p.46 https://media.festo.com/media/114150_documentation.pdf ; Ge 등(2015) https://doi.org/10.1016/j.vacuum.2015.02.013 |
| M120-C02 | 진공 증대의 무조건적인 성공 개선을 가정하지 않고 컵 구조 파괴·변형·밀봉 제한을 추가 | Wang 등(2023), Fig.4 https://doi.org/10.1002/aisy.202300135 |
| M120-C03 | 마찰은 실제 분모 및 오염 조건을 갖는 계수로 유지. 습식 씰 이득과 접선 마찰 저하 분리 | Festo p.39 https://media.festo.com/media/114150_documentation.pdf ; Miyake 등(2007) https://doi.org/10.1109/IROS.2007.4399417 |
| M120-C04 | 컵별 힘/모멘트 및 동적 변형 검사. 총 여유나 최대 가속만으로 승인하지 않음 | Cleijpool(2021) https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 ; Oliva 등(2025) https://doi.org/10.1109/TRO.2025.3551197 |
| M120-C05 | 체적 변화와 누설을 분리하고 압력 회귀계수 단위를 강제 | Huang 등(2022), Eq.16/25 https://doi.org/10.3390/aerospace9050228 |
| M120-C06 | 젖은 접촉의 단일 지수감쇠를 독립적으로 검증하고 실패하면 이력/전이 모형 후보 비교 | Aly/Saif(2026) https://doi.org/10.1126/sciadv.aeb4013 ; 데이터 https://doi.org/10.13012/B2IDB-5929348_V1 |
| M120-C07 | 압력 고장 검출과 미래 실패 예측, 컵 단위와 부품 단위 실패 분리 | Calabrese 등(2022), §4.3/5.3 https://doi.org/10.3390/app12189212 |
| M120-C08 | 전원·밸브·씰 마모/손상과 경보 장애를 개별 상태로 등록, 정격 합계만으로 성공 판정 금지 | OSHA https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201798139 ; NIOSH https://doi.org/10.26616/NIOSHSFACE04CA002 ; IMCA https://www.imca-int.com/resources/safety/safety-flashes/0219-high-potential-near-miss-dropped-line-pipe-after-vacuum-lifter-failed/ |
| M120-C09 | 유지와 상대 자세를 분리하고 관성 그룹 보류로 탄성 모델 검증 | Oliva 등(2025) https://doi.org/10.1109/TRO.2025.3551197 ; 공개 데이터 https://doi.org/10.4121/4567b5a9-f869-4cc5-af08-39f02feb5bed |
| M120-C10 | 사전 허용오차·불확도·거짓 안전·UNKNOWN 분모를 명문화하고 실제 보류 검증 전 검증 완료 금지 | JCGM 100 https://doi.org/10.59161/JCGM100-2008E ; Calabrese https://doi.org/10.3390/app12189212 ; I.AM. https://impact-aware-robotics-database.tue.nl/ |
| M120-C11 | 물리 세부시간 및 이벤트 경계 수렴시험, 실제 계측 대역폭 확인 | Calabrese https://doi.org/10.3390/app12189212 ; Cleijpool https://resolver.tudelft.nl/uuid:32ef3d3e-974c-42c8-9137-33ca69d06239 |
| M120-C12 | 실제 장비 안전 승인과 시뮬레이터의 위험 선별을 분리, 실물 시험의 안전 검토 선행 | HSE https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm |
