---
id: M129-webgpt
question_id: M129
domain: manufacturing-processes
source: webgpt
title: 임시 건조와 본 건조의 경화도 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_DRY_A,SENSOR_PAINT_DRY_B,SENSOR_PAINT_MAIN_DRY 행의 공정 모델·실측 연결 한계
---
# M129 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M129 연구 보고서 — 다구간 오븐 노출 후 경화 진전의 축약 물리 모델

- 조사일: 2026-11-28
- 조사 방식: 일반 웹 검색, 표준 발행기관·논문 출판사·대학 원문·데이터 저장소·특허 원문 대조. Deep Research 미사용.
- 대상: 금속 표면 열경화 도료, 분체 도료, 접착제 및 열경화성 수지의 flash-off → 예비 가열 → 본 경화 → 후경화 → 냉각. 배터리 전극의 단순 건조, 열가소성 막의 물리적 막 형성 및 UV 경화는 동일 화학경화 모델의 적용 대상이 아니다.
- 판정: **구조 채택 권고 / 재료별 계수 및 제품 합격 판정은 별도 검증 필요.** 공정 전용 계수와 독립 검증 없이 범용 경화 정확도를 주장할 수 없다.
- 구분법: [확립] 물질수지, 열수지, 정의 또는 표준의 적용 범위; [문헌 실증] 특정 조성·장치에서 실험된 결과; [관행] 시험·공정관리 방법; [논쟁/한계] 모델·조건 의존성 또는 자료 불일치; [제안] 본 시뮬레이터용 설계 및 사전 등록 규칙. 제안값은 문헌 실측값이 아니다. “not found”는 이번 조사에서 확인하지 못했다는 뜻이지 자료가 존재하지 않는다는 뜻이 아니다. 수식의 축약·차분은 명시된 원리를 이용한 본 보고서의 유도다.

## 0. 요약: 채택할 최소 상태와 근거 수준

**하나의 경화율을 건조율로 겸용하지 말고, 제품 온도 T, 잔류 용매량 s, 화학 반응 진척도 α를 개별 상태로 둔다.** 필요하면 휘발성 성분별 s_i, 온도 노드, 유리전이온도 Tg, 열손상 상태를 확장한다. 액상 도료는 증발과 가교가 중첩될 수 있고, 경화로 인한 이동성 저하는 잔류 용매와 후기 반응 양쪽에 영향을 준다. 무용제 열경화 수지는 s 방정식을 비활성화할 수 있으나, 실제 휘발 성분·반응 부산물 존재 여부를 먼저 확인한다. 근거: Kiil (2010), Journal of Coatings Technology and Research, 7, 569–586, https://doi.org/10.1007/s11998-010-9246-5 ; Kiil (2011), Progress in Organic Coatings, 70, 192–198, https://doi.org/10.1016/j.porgcoat.2010.08.013 .

| 물리량 | 기본 모델 | 독립 관측량 | 판정 |
|---|---|---|---|
| 제품 열이력 | 집중 열용량 및 열수지, 또는 실측 T(t) 입력 | 제품 부착 열전대의 시간-온도 이력 | [제안] 우선 직접 입력, 이후 열모델 검증. 실제 코일 도장 근거 https://doi.org/10.1016/j.porgcoat.2013.03.031 |
| 잔류 용매 | 유효 1차 질량전달; 필요 시 농도 의존 1D 확산 | 중량, 성분별 용매량, 배기 농도 | [제안] 조건별 동정; https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1016/S0257-8972(97)00565-3 |
| 화학 경화 | Arrhenius + n차 또는 자기촉매 반응; 필요 시 유리화 억제 | DSC 잔류 반응열 및 변환율, Tg, 별도 FTIR | [문헌 실증/제안] https://doi.org/10.1002/pen.760130110 ; https://doi.org/10.1088/1757-899X/1293/1/012015 ; https://www.iso.org/standard/88107.html |
| 품질 판정 | 제품 사양에 따른 관측량별 한계 | MEK 이중 문지름, 경도, 접착, 잔류 용매 등 | [관행] 용매 저항성만으로 완전경화 판정 금지. https://store.astm.org/standards/d5402 |

가장 강한 공개 다단 경화 검증 사례는 Jørgensen, Mikkelsen, Andersen(2023)의 풍력 블레이드용 에폭시 연구다. 실제 수지판의 열전대 이력 및 동일 오븐에 놓은 DSC 시편의 경화율/Tg를 비교한다. 다만 이는 유기용제 함유 금속 도료의 검증이 아니며, 제품판과 DSC 시편도 동일 물체가 아니다. 원문 표 5·6, 그림 9 및 §4.2: https://doi.org/10.1088/1757-899X/1293/1/012015 . 직접적인 금속 도료 근거는 Mabbett 등의 NIR 코일 도장 연구와 US6897265B2의 PMT–체류–MEK 시험표이며, 이들 역시 화학 변환율을 직접 측정한 완전한 검증 데이터는 아니다. https://doi.org/10.1016/j.porgcoat.2013.03.031 ; https://patents.google.com/patent/US6897265B2/en .

## 1. (a) 공정 경계 및 계측

### 1.1 경계와 가정

[제안] 한 제품의 코팅 직후 또는 혼합 직후부터 최종 냉각·검사 직전까지가 재료 변화의 경계다. 이전 공정의 flash-off, 혼합 대기, 운송 중 상온 반응, 오븐 중 정지, 두 번째 통과, 후경화도 실제 경과 시간에 포함한다. 각 구간 입출구에서 상태를 복사해 다음 구간으로 전달하고 초기 상태로 리셋하지 않는다. 경계 안에 추가 도포나 혼합이 있으면 별도 물질 유입 사건으로 처리한다. 이 설계의 물리적 근거는 동시 증발·경화 모델과 다단 열이력 사례다. https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1088/1757-899X/1293/1/012015 .

[제안] 초기 모델은 평탄한 얇은 막, 한 면은 기재에 접하고 다른 면은 기체에 노출, 고형분의 유실 없음, 산화·분해·반응 부산물에 의한 질량 변화가 무시 가능한 조건이다. 그 조건이 틀리면 반응 부산물/흡습/분해의 별도 질량항을 켠다. 화학과 계수는 제품/배합별로 고정하고 다른 제품의 값으로 자동 대체하지 않는다. 복수 용매는 성분별 수지를 기본으로 하고 단일 유효 용매는 혼합계 교정 결과가 있는 경우만 허용한다. 근거: https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1016/j.porgcoat.2010.08.013 .

| 입력/계측 | 기록 방법과 단위 | 주의·출처 |
|---|---|---|
| 제품 온도 이력 T_p(t) | 제품 자체의 대표 냉점·열점·두꺼운 부분·얇은 부분에 열전대 부착, 시간 s, 온도 °C(해석은 K), 위치·부착·기록기·교정 이력 저장 | 공기 설정 온도와 제품 온도를 구분한다. 코일 논문은 강판 뒷면 중앙에 K형 열전대를 점용접. https://doi.org/10.1016/j.porgcoat.2013.03.031 ; 공급자 안내 https://powdercoatings.ppg.com/pages/faq |
| 오븐 조건 | 구간 ID, 입·출구 타임스탬프, 공기·복사원·지그 온도, 풍속 m/s, 배기·재순환, 용매 분압 또는 농도, 제품 위치·적재율 | [제안] 모델의 경계값으로 저장; 공기 중 용매와 풍속이 증발 경계에 관여. https://doi.org/10.1007/s11998-010-9246-5 |
| 체류 시간 | 진입/이탈 센서, 컨베이어 엔코더; 정지·재시작 포함 | 정속이면 t=L/v, L[m], v[m/s], t[s]; 일반적으로 x(t)=x_0+∫v(t)dt. 이는 기구학적 유도. 실험의 속도/PMT 연결: https://doi.org/10.1016/j.porgcoat.2013.03.031 |
| 막 화학 | 제품/배합 ID, 공급사 TDS/SDS, 수지·경화제·촉매·혼합비·혼합 시각·고형분·각 용매, 안료/필러 및 반응 당량 기록; DSC 샘플 배합 일치 확인 | 배합 효과 실증: https://link.springer.com/article/10.1007/s10973-011-2074-8 ; https://doi.org/10.1088/1757-899X/1293/1/012015 |
| 두께 | 습막 h_w, 건조막 h_d, 위치별 두께 μm, 기재 두께/면적/재질; 기법 및 보정판 명기 | ISO 2808:2019, 도막 두께 시험법(습막/건조막/미경화 분체 포함). https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html |
| 질량·고형분 | 도포 전/후·시간별 질량, 기재 tare, 건조 고형분 기준 질량 m_d, 용매별 잔류량(가능하면 분리 분석) | ASTM D2369 휘발분 시험은 정해진 시험조건의 휘발분이며, 특정 오븐의 잔류 용매 종별 농도는 아니다. https://store.astm.org/standards/d2369 |
| 경화/품질 | 미경화 참조 시료 및 각 단계 후 시료의 DSC, 필요 시 Tg 및 분광, 제품 사양별 문지름·경도·접착 | ISO 11357-5:2025, ASTM E2160-23, ASTM D5402-19(2024). https://www.iso.org/standard/88107.html ; https://store.astm.org/e2160-23.html ; https://store.astm.org/standards/d5402 |
| 유틸리티 | 오븐 전력 W 및 누적 kWh, 가스 유량과 발열량, 순환·배기 팬 전력과 운전 시간, 제품 투입수 및 적재량 | [제안] 설비 소비량과 제품 흡수열을 따로 저장. 열수지에 따른 설계이며 제품 부착 온도 측정의 필요성은 https://doi.org/10.1016/j.porgcoat.2013.03.031 |

PMT(peak metal temperature)는 금속 기재 온도 이력의 최댓값 max_t T_p(t)다. 최고 온도 하나는 동일해도 가열·유지·냉각 이력이 다른 두 공정의 화학 반응량이 같다는 보장은 없다. 아래 Arrhenius 적분에서 직접 도출되는 결론이다. 예: 코일 도장 NIR 연구에서 PMT와 공정 속도, 흡광/색상 효과를 별도로 다룸. https://doi.org/10.1016/j.porgcoat.2013.03.031 .

[제안] 기록 시간 간격은 짧은 구간 체류와 온도 상승을 분해할 수 있게 정하고, 리샘플링 및 시간 적분 해상도를 낮췄을 때 출력이 사전 수치오차 예산 안에 머무는지 검사한다. 장시간 작업 이벤트 틱과 물리 시간 간격을 동일하게 고정하지 않는다. 코일 연구에서는 수십 초 이하 공정의 예가 있으므로 큰 틱 하나로 PMT 또는 화학 반응을 대표하는 것은 특히 부적절할 수 있다. https://doi.org/10.1016/j.porgcoat.2013.03.031 .

## 2. (b) 표준, governing equations 및 단위

### 2.1 표준의 정확한 역할

| 표준/지침 | 공개 확인한 적용 범위 | 해석상의 제한 |
|---|---|---|
| ISO 11357-5:2025, Plastics — DSC — Part 5 | 반응 온도·시간, 반응 엔탈피, 변환율 측정. https://www.iso.org/standard/88107.html | 개별 도료에 맞는 A, E, n이나 품질 합격점을 주는 표준이 아니다. 전체 유료 시험 절차는 이번 조사에서 확인하지 못함(not found). |
| ASTM E2160-23 | DSC로 발열성 재료의 반응열 및 이전 반응 진행의 정도 평가. 공식 공개 범위: 25–600°C. https://store.astm.org/e2160-23.html | 이 범위는 표준 시험법의 범위이지 어떤 도료든 허용된 오븐 온도 범위라는 뜻이 아니다. |
| ASTM D5402-19(2024) | 화학 반응 경화형 유기 도료의 용매 문지름 저항 평가. https://store.astm.org/standards/d5402 | 지정 용매/문지름 횟수/결과 판정은 제품 사양에 맡기며, 용매 저항성이 반드시 충분한 경화를 뜻하지 않는다. |
| ASTM D2369 | 도료 휘발분 시험. 공개 요약의 가열 조건 110±5°C, 60 min. https://store.astm.org/standards/d2369 | 열에 의해 다른 반응/분해가 일어나거나 용매가 포획되는 실제 경화 공정의 질량 변화와 동일시하지 않는다. |
| ISO 2808:2019 | 도막 두께의 측정 방법. https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html | 적용 측정법에 따라 기재와 막 특성을 확인해야 함. |
| ICTAC 열분석 동역학 권고 | 다단 반응의 동역학/열경화 연구에서 실험 설계·모델 적합 및 예측 평가. Vyazovkin 등(2022), Thermochimica Acta, 714, 179243. https://doi.org/10.1016/j.tca.2022.179243 ; 실험 데이터 수집 권고(2014) https://doi.org/10.1016/j.tca.2014.05.036 | 단일 승온 곡선에 맞춘 속도상수를 모든 열이력에 적용하지 않는다. |
| JCGM 100:2008(GUM) | 측정모델에 따른 표준불확도, 결합 및 확대불확도. https://doi.org/10.59161/JCGM100-2008E | 제조사 정확도 사양만으로 실제 부착 상태의 열이력 또는 DSC 결과 불확도를 모두 알 수 없다. |

[확립] 건조(용매의 물질 이동)와 가교(반응 진행)는 측정량과 보존식이 다르다. 건조와 경화를 동시에 수식으로 처리한 2액형 도료의 모델 근거: Kiil (2010), Journal of Coatings Technology and Research, https://doi.org/10.1007/s11998-010-9246-5 ; Kiil (2011), Progress in Organic Coatings, https://doi.org/10.1016/j.porgcoat.2010.08.013 .

### 2.2 열모델: 온도 실측 재생을 우선, 예측 모드와 분리

[제안/열수지 유도] 한 개의 균일 온도 노드에 대해

$$
C_{\rm th}\frac{dT_p}{dt}
= h_c A_c(T_a-T_p)+\epsilon\sigma A_r(T_r^4-T_p^4)
+P_{\rm abs}+G_c(T_f-T_p)
-A_f\sum_i L_i J_i+m_d H_{\rm tot}\frac{d\alpha}{dt}.
$$

| 기호 | 의미와 SI 단위 |
|---|---|
| T_p, T_a, T_r, T_f | 제품·공기·유효 복사원·지그 절대온도, K |
| C_th | 기재와 막의 총 유효 열용량, J/K; 단순 모델에서 ∑m_j c_p,j |
| h_c, A_c | 대류 열전달계수 W/(m² K), 대류 면적 m² |
| ε, σ, A_r | 유효 방사율(무차원), Stefan–Boltzmann 상수 W/(m² K⁴), 복사 유효 면적 m² |
| P_abs, G_c | 별도 직접 흡수 전력 W, 접촉 열컨덕턴스 W/K. 복사 항과 중복 계산 금지 |
| A_f, L_i, J_i | 젖은 막 노출 면적 m², 증발잠열 J/kg, 용매 외향 플럭스 kg/(m² s) |
| m_d, H_tot, α | 건조 반응성 배합 기준 질량 kg(엔탈피 질량 기준과 일치), 완전 반응의 발열량 양의 크기 J/kg, 화학 진행도 무차원 |
| t | 물리 시간 s |

이 식은 물질·에너지 보존을 적용한 축약 제안이다. 잠열·화학반응·이동성의 동시 처리 근거 https://doi.org/10.1007/s11998-010-9246-5 ; 제품 열이력과 실측 교정의 사례 https://doi.org/10.1016/j.porgcoat.2013.03.031 ; 반응열의 정의 https://store.astm.org/e2160-23.html .

직접 재생 모드에서는 T_p(t)를 계측 자료에서 입력하고 위 열모델로 다시 덮어쓰지 않는다. 열모델 자체를 검증하려면 별도의 hold-out 제품 열이력 예측이 필요하다. 단순 대류/선형화 복사 등으로 한 구간을 일정한 T_eq와 열컨덕턴스 G로 근사하고 반응열·증발잠열을 무시할 수 있으면 다음과 같이 정확한 상수 구간 갱신이 가능하다.

$$
\tau_T=C_{\rm th}/G,\qquad
T_{p,j+1}=T_{\rm eq}+(T_{p,j}-T_{\rm eq})e^{-\Delta t/\tau_T}.
$$

G: W/K; τ_T: s. 이는 위 1차 열수지의 해이며 재료별 실측 τ_T 범위는 not found(보편값 없음). 내부 온도구배가 무시되지 않으면 집중 모델을 포기하거나 표면/기재/심부 노드를 분리한다. 열전달 특성길이 L_c, 기재 열전도율 k_s, 유효 열전달계수 h_eff로 Bi=h_eff L_c/k_s를 구성해 작은 Bi 조건 및 다점 열전대 차이를 검사한다. [제안] 숫자 하나의 Bi 기준만으로 합격시키지 말고 온도구배가 반응 예측오차에 미치는 영향을 확인한다. NIR의 막/금속 온도차 문제는 https://doi.org/10.1016/j.porgcoat.2013.03.031 에서 논의된다.

설비 유틸리티는 제품 흡수열과 별도 장부로 관리한다. [제안] 전기 에너지 E_el=∫P_el dt [J], 가스 에너지 E_g=∫q_g H_g dt [J], q_g[m³/s]와 H_g[J/m³]는 동일 기준 온도·압력 및 발열량 기준을 사용한다. kWh 환산은 J/3.6×10⁶, 즉 J/(3.6×10⁶). 에너지/제품은 해당 구간 실제 통과한 양품/전체 제품 중 어떤 분모인지 명기한다. 설비의 벽체·배기·공기·지그 손실을 누락한 P_abs=설비 전력의 등식은 사용하지 않는다. 특정 오븐의 흡수효율·열손실 배분계수는 not found; 별도 현장 열수지 교정 대상.

### 2.3 용매 제거: 질량보존 및 기체–막 경계

[확립/유도] 단위 제품의 비휘발 고형분 질량 m_d[kg]가 일정하고, 용매 i 질량 m_i[kg]라면,

$$
s_i=m_i/m_d,\quad
s=\sum_i s_i,\quad w_v=s/(1+s),\quad
\frac{ds_i}{dt}=-\frac{A_f}{m_d}J_i.
$$

s_i, s: kg solvent/kg dry solid, w_v: kg solvent/kg wet film, J_i: kg/(m² s). 잔존 비율 r_i=s_i/s_i(0)이며 초기 용매량이 0이면 r_i는 정의하지 않는다. 감소량은 m_d(s_i(0)-s_i(t)) [kg]. 질량 변화에 반응 부산물, 기재 수분, 분해, 외부 용매 유입이 있으면 그 원천항을 명시한다. 중량감소만으로 특정 용매의 질량 및 화학 가교도는 알 수 없다. 모델의 근거: https://doi.org/10.1007/s11998-010-9246-5 ; 휘발분 시험 한계의 근거 https://store.astm.org/standards/d2369 .

막 내 용매 농도 c_i[kg/m³ film]에 대한 1D 확산식(고정 두께 h, 수축 및 대류를 무시한 기본식):

$$
\partial_t c_i=\partial_z(D_i\partial_z c_i),\quad
-D_i\partial_z c_i|_{z=0}=0,\quad
-D_i\partial_z c_i|_{z=h}=J_i=k_{g,i}(c_{g,i}^*-c_{g,i,\infty}).
$$

z[m]는 기재부터 막 표면까지의 좌표; D_i[m²/s] 유효 확산계수; k_g,i[m/s] 기체측 물질전달계수; c_g,i^*, c_g,i,∞[kg/m³ gas]는 각각 계면 평형 기체농도 및 벌크 기체농도. 이상기체 평형을 가정할 때

$$
c_{g,i}^*=M_i a_i p_{{\rm sat},i}(T)/(RT)
$$

M_i[kg/mol], a_i 용매 활동도(무차원), p_sat,i[Pa], R=8.314462618… J/(mol K), T[K]. 활동도, 증기압, 다성분 상호작용의 실제 값은 용매/수지별 데이터가 필요하다. 큰 수축이나 표면 이동이 있으면 위 고정 영역 PDE 대신 이동경계 및 좌표변환/질량보존을 사용한다. 출처: Saure, Wagner, Schlünder (1998), Surface and Coatings Technology, 99, 253–256 및 257–265, https://doi.org/10.1016/S0257-8972(97)00564-1 ; https://doi.org/10.1016/S0257-8972(97)00565-3 ; Punati, Tirumkudulu (2022), Soft Matter, 18, 214–227, https://pubs.rsc.org/en/content/articlehtml/2022/sm/d1sm01343b ; Kiil (2010), https://doi.org/10.1007/s11998-010-9246-5 . R의 SI 정의: https://physics.nist.gov/cgi-bin/cuu/Value?r .

### 2.4 이산 공정용 용매 1상태 축약

[제안] 가스 경계가 일정하거나 구간별로 변화하는 경우

$$
\frac{ds_i}{dt}=-k_{{\rm eff},i}(s_i-s_{i,\rm eq}),\quad
s_{i,j+1}=s_{i,\rm eq}+(s_{i,j}-s_{i,\rm eq})e^{-k_{{\rm eff},i}\Delta t}.
$$

k_eff,i[s⁻¹], s_eq,i[kg/kg dry]. 평형 농도보다 낮으면 위 식은 재흡수까지 표현하므로, 단방향 증발 전용 모델은 그런 영역을 적용 범위 밖으로 판정한다. 농도와 표면 상태에 따라 계수가 크게 달라지면 시간 내 소구간에서 재계산한다. 실제로 급격한 표면 스킨 형성, 막 수축, 유리화가 일어나면 1상태 모델은 충분하지 않을 수 있다. https://doi.org/10.1007/s11998-010-9246-5 ; https://pubs.rsc.org/en/content/articlehtml/2022/sm/d1sm01343b .

[제안/확산식에서 유도] 선형 분배 K_i=c_g,i^*/c_i(h) (무차원)가 성립하고 한쪽 표면만 열린 평판을 가정하면, 기체측 지배 시 k_eff≈k_g K/h. 일정 D·표면 완전 흡수(sink) 조건에서 확산 지배의 가장 느린 고유모드 감쇠상수는 π²D/(4h²). 이때 균일 초기 분포에서 평균 잔존비의 전체 해와 후기 근사:

$$
r(t)=\frac{8}{\pi^2}\sum_{n=0}^{\infty}\frac{\exp[-(2n+1)^2\pi^2Dt/(4h^2)]}{(2n+1)^2}
\simeq \frac{8}{\pi^2}e^{-\pi^2Dt/(4h^2)}.
$$

후기 근사를 t=0부터 그대로 적용하면 초기값이 1이 아니므로, 공정 초기에는 전체 해 또는 경계조건에 맞춘 상태모델을 사용한다. 문헌의 막 두께에 따른 확산 지배 및 막 건조 모델: https://doi.org/10.1016/S0257-8972(97)00565-3 ; https://pubs.rsc.org/en/content/articlehtml/2022/sm/d1sm01343b .

[제안] 다음 저항형 보간은 정확한 PDE 해가 아니라 식별 가능한 모델 후보이다.

$$
\tau_s\approx \frac{h}{k_g K}+\frac{4h^2}{\pi^2D},\qquad
k_{\rm eff}=1/\tau_s,\qquad Bi_m=k_gKh/D.
$$

Bi_m은 무차원. 기체측 지배/확산 지배를 구분하고 h, 풍속, 배기농도를 각각 변경한 시험으로 후보식이 맞는지 확인한다. 농도와 경화에 따라 D가 달라지는 현상은 다음 형태의 재료별 보정 후보로 표현 가능하다.

$$
D=D_{\rm ref}\exp[-E_D/R(1/T-1/T_{\rm ref})]\,g(s,\alpha).
$$

D_ref[m²/s], E_D[J/mol], g(무차원, 양수). 재료별 g와 E_D는 독립 확산시험 또는 다조건 건조 실험이 필요하며 범용값은 not found. 실제 열경화 도료 동시 증발·화학 반응의 근거: https://doi.org/10.1007/s11998-010-9246-5 ; 농도 의존 확산과 막 구조 근거: https://pubs.rsc.org/en/content/articlehtml/2022/sm/d1sm01343b .

### 2.5 가교의 관측 정의: DSC 반응열 기준

[확립/정의] 같은 배합·기준 질량·같은 반응 경로에서 완전 반응 엔탈피의 양의 크기 H_tot[J/g]와 아직 반응할 수 있는 잔류 엔탈피 H_res[J/g]를 사용하면 다음과 같이 DSC 기반 진행도를 정의할 수 있다.

$$
\alpha_{\rm DSC}=1-\frac{H_{\rm res}}{H_{\rm tot}},\qquad
H_{\rm reacted}(t)=\int_0^t \dot q_{\rm rxn}(u)\,du,\qquad
\frac{d\alpha}{dt}=\frac{\dot q_{\rm rxn}}{H_{\rm tot}}.
$$

q̇_rxn은 질량당 발열률 W/g(양의 발열 기준), 시간은 s, α는 무차원(0~1이 목표 범위). %로 표시할 때 100α; 예측 오차는 100(α_pred−α_obs) percentage points(pp). 동일한 기준 질량으로 환산하지 않은 wet sample 엔탈피와 dry resin 엔탈피를 직접 나누면 안 된다. 분해/증발 흡열/상변화가 반응열과 겹치면 기준선 및 분리 방법을 검증해야 한다. 이는 화학적 작용기 전환의 열량 기반 대리량이지 모든 작용기의 절대 변환율, 겔 분율 또는 강도를 자동으로 의미하지 않는다. 근거: ISO 11357-5:2025 https://www.iso.org/standard/88107.html ; ASTM E2160-23 https://store.astm.org/e2160-23.html ; Jørgensen 등(2023) https://doi.org/10.1088/1757-899X/1293/1/012015 .

[제안] FTIR을 병행할 때 검증된 반응기 피크 A_r 및 변하지 않는 참조 피크 A_ref의 흡광면적을 써서 α_FTIR=1−(A_r/A_ref)_t/(A_r/A_ref)_0를 정의할 수 있다. 분광 기반 변환과 DSC 기반 변환 사이 제품별 관계를 확인한다. 정확한 피크 파수·보정식·해당 금속 도료의 짝지어진 FTIR와 DSC 자료는 not found. 이 식은 반응기 상대량에 관한 설계 정의이고, 일반적인 경화 평가 근거는 https://www.iso.org/standard/88107.html ; https://doi.org/10.1016/j.porgcoat.2013.03.031 .

### 2.6 최소 화학반응 모델: Arrhenius + 반응차수

[문헌 실증/제안] 단일 유효반응의 온도 의존 반응속도

$$
\frac{d\alpha}{dt}=k(T)f(\alpha),\quad
k(T)=A\exp[-E/(RT)],\quad f(\alpha)=(1-\alpha)^n.
$$

A[s⁻¹], E[J/mol], R[J/(mol K)], T[K], n 무차원, α 무차원. 농도 단위를 가진 진짜 반응차수식의 A와는 구분한다. 여기서는 α 기반 반경험식이므로 A의 단위가 s⁻¹다. 같은 재료가 이 형태에 적합할 때만 적용한다. Liu, Shan, Pan(2012), CIESC Journal, 63, 1315–1320의 폴리에스터/TGIC 사례: https://hgxb.cip.com.cn/EN/10.3969/j.issn.0438-1157.2012.04.044 .

n=1의 누적 노출량 Θ와 정확한 구간 갱신:

$$
\Delta\Theta_j=\int_{t_j}^{t_{j+1}}A\exp[-E/(RT_p(t))]\,dt,\qquad
\alpha_{j+1}=1-(1-\alpha_j)e^{-\Delta\Theta_j}.
$$

Θ는 무차원이고 초기 상태가 α_0이면 전 구간의 결과는 1−(1−α_0)exp(−ΣΔΘ_j). 다단 노출은 구간별 반응분율의 단순 합이 아니다. n≠1일 때 u=1−α에 대한 적분해는

$$
u_{j+1}=\left[u_j^{1-n}+(n-1)\Delta\Theta_j\right]^{1/(1-n)}.
$$

n<1이면 대괄호가 0 이하에 도달한 시점에 반응 완결 u=0으로 처리한다. u=0은 별도 종단 상태로 계산하여 음수 및 무한대 연산을 방지한다. n>1이면 u>0에서 위 양의 해를 그대로 사용한다. 두 식은 문헌의 Arrhenius/반응차수 미분식으로부터 본 보고서가 적분한 해이다. 근거: https://hgxb.cip.com.cn/EN/10.3969/j.issn.0438-1157.2012.04.044 .

참조온도 T_ref에서의 등가 시간

$$
t_{\rm eq}(T_{\rm ref})=\int \exp[-E/R(1/T_p(t)-1/T_{\rm ref})]\,dt.
$$

t_eq[s]. 공급사 기준 시간이 t_spec[s]라면 t_eq/t_spec은 단순 공정 지수(무차원)로 쓸 수 있다. 이는 α가 아니며, 단일 분리형 속도식과 같은 E 및 상태 의존 f를 갖는 경우에만 같은 노출량의 의미가 유지된다. 자기촉매 두 경로·유리화·용매 결합·부반응이 있으면 단일 등가 시간으로 환원하지 않는다. 문헌 근거: https://doi.org/10.1002/pen.760130110 ; https://doi.org/10.1088/1757-899X/1293/1/012015 . 공급사별 경화 스케줄 관행: https://powdercoatings.ppg.com/pages/faq .

### 2.7 자기촉매 모델과 후기 이동성 제한

[문헌 실증] Kamal–Sourour 계열:

$$
\frac{d\alpha}{dt}=(k_1+k_2\alpha^m)(1-\alpha)^n,\qquad
k_l=A_l\exp[-E_l/(RT)],\ l=1,2.
$$

k_l 및 A_l[s⁻¹], E_l[J/mol], m,n 무차원. 첫 항은 비자기촉매 성분, 두 번째는 진행도 의존 성분. Kamal, Sourour(1973), Polymer Engineering & Science, 13, 59–64, https://doi.org/10.1002/pen.760130110 . 특정 에폭시의 순수 자기촉매 모델은 k_1=0인 형태다. Jørgensen 등(2023) https://doi.org/10.1088/1757-899X/1293/1/012015 .

[논쟁/한계] 순수 자기촉매식에서 α_0=0을 수치적 초기값으로 놓으면 표준 시간적분에서 반응이 시작되지 않을 수 있다. 특히 0<m<1에서는 원점 근방의 비-Lipschitz 거동도 주의한다. DSC 투입 전 진행도를 측정하거나, 실험으로 식별한 개시항/유도시간을 명시한다. 문헌 계수를 사용한다고 임의의 작은 α_0를 보편값으로 삽입해서는 안 된다. 본 보고서의 수학적 판단이며 해당 형태의 실증식 출처는 https://doi.org/10.1088/1757-899X/1293/1/012015 .

고전 자기촉매 모델이 유리화 및 확산 제한에 의해 후기 반응을 과대평가할 수 있어 다음과 같은 보정이 사용된다.

$$
\frac{d\alpha}{dt}=\frac{(k_1+k_2\alpha^m)(1-\alpha)^n}{1+\exp[C(\alpha-\alpha_c(T))]}.
$$

C 무차원, α_c(T) 무차원(급격한 속도 제한의 경험적 중심). 이것은 화학 반응의 이동성 제한 계수이지 용매의 물리적 D[m²/s]와 다르다. Jørgensen 등(2023)의 실증식은 k_1=0이며 α_c(T)=aT+b를 사용했다. 원문 식 2, 5, 표 4. https://doi.org/10.1088/1757-899X/1293/1/012015 . Bernath, Kärger, Henning(2016), Polymers, 8, 390의 연구도 에폭시 경화에서 유리화의 영향을 포함한 동역학 모델을 비교했다. https://doi.org/10.3390/polym8110390 .

Tg를 독립 관측량으로 보정하기 위한 DiBenedetto 형태:

$$
T_g(\alpha)=T_{g0}+(T_{g\infty}-T_{g0})
\frac{\xi\alpha}{1-(1-\xi)\alpha}.
$$

T_g0, T_g∞는 미경화·완전경화의 Tg, ξ 무차원. 온도 차와 동일한 온도 기준을 사용하면 °C로도 이 식을 평가할 수 있으나 Arrhenius에는 K만 사용한다. Tg 변화는 별도 실측으로 교정하며, 잔류 용매의 가소화가 있는 도료에 무용제 에폭시의 Tg 관계를 그대로 이식하지 않는다. 출처: Jørgensen 등(2023), 원문 식 4, https://doi.org/10.1088/1757-899X/1293/1/012015 ; Kiil(2010) https://doi.org/10.1007/s11998-010-9246-5 .

## 3. (c) 문헌 계수, 실험조건, 사용 범위

### 3.1 반응 동역학: 조성이 명시된 값만 사용

아래 수치는 논문에 나온 해당 재료의 회귀계수 또는 실험 요약이다. 공통 엔진에 재료 종류만 보고 대입할 보편 계수 범위가 아니다. 특히 A와 E는 서로 보상하여 유사한 곡선을 만들 수 있으므로 개별 최소/최대값을 임의 조합하지 않는다. 문헌 비교와 동역학 실험 설계의 근거: https://doi.org/10.1016/j.tca.2022.179243 .

| 자료 및 재료 | 측정조건 | 계수·관측 범위 | 실제 적용 한계/누락 |
|---|---|---|---|
| Jørgensen, Mikkelsen, Andersen(2023), IOP Conf. Ser.: Materials Science and Engineering 1293 012015, DGEBA + 개질 아민계 에폭시 | 혼합비 base:hardener 100:31(질량), DSC 18–20 mg, N₂ 40 mL/min, 승온 2·5·10·15·20 K/min, 등온 40–100°C(10°C 간격), 약 3.5–20 h | Kissinger E=56.23±0.36 kJ/mol; 순수 자기촉매 A=2.5×10⁵ s⁻¹, E=56.24 kJ/mol, m=0.41, n=1.83; 총 반응열 약 470±3 J/g | 이 배합 전용. ± 값의 불확도 종류/포함인자 및 전체 공분산 not found. https://doi.org/10.1088/1757-899X/1293/1/012015 |
| 같은 연구, 후기 확산 보정 | 표 4 및 그림 6의 α_c 보정 범위 20–80°C; 등온 데이터 및 Tg 관계 | C=43.7, α_c=0.00527 T(K)−0.885; Tg0=−42°C, Tg∞=89°C, ξ=0.487 | 고온에서 α_c>1이 나올 수 있는데 이는 이 보정식의 중심값이며 실제 변환율 >1을 뜻하지 않는다. 다른 온도·배합으로 외삽 금지. https://doi.org/10.1088/1757-899X/1293/1/012015 |
| Saad, Serag Eldin(2012; 온라인 2011), Journal of Thermal Analysis and Calorimetry 110, 1425–1430, epoxy/polyester hybrid powder, DGEBA/카복실 말단 폴리에스터 | 등온 DSC 160–200°C, 촉매 유무 비교 | E₁/E₂ 무촉매 51.7/42.3, 촉매 40.6/35.0 kJ/mol; 전체 반응차수 m+n 각각 2.45, 2.72 | 후기 반응에서 확산 보정 필요. A₁,A₂·개별 m,n·두께·계수 불확도와 전체 원시 실험표는 not found(공개 접근 범위). https://link.springer.com/article/10.1007/s10973-011-2074-8 |
| Liu Hong, Shan Guorong, Pan Pengju(2012), CIESC Journal 63, 1315–1320, polyester/TGIC 분체 | 비등온 DSC/TG; 영 승온속도로 외삽한 특징온도 제시 | E=65.71 kJ/mol, A=8.50×10⁶ min⁻¹=1.4167×10⁵ s⁻¹(본 보고서 단위변환), n=0.95; 외삽 특징온도 113, 146, 195°C(겔/경화/후처리 관련) | 특징온도는 장치 허용온도나 완전경화 보증범위가 아님. 실제 각 승온속도와 오차/원시표는 not found(접근 가능한 초록 범위). https://hgxb.cip.com.cn/EN/10.3969/j.issn.0438-1157.2012.04.044 |
| Xu, Fang, Zhou, Jiang, Shu, Chen, Wang, Wei(2019), Materials Science (Medžiagotyra) 25(4), 478–484, E44/T31 절연도료 | DSC 20–50 mg, Ar 20 mL/min 및 20 bar, 40·50·60·70°C, T31 경화제 수지 대비 20% 조건 | 표/본문 E₂=90.5832, E₃=68.3733 kJ/mol; m=0.38533, n=1.41047; 보고 A₂=6.521×10¹⁵, A₃=6.3807×10⁹ s⁻¹. 표 2 경화시간 250·117·82·30 min(반응률이 거의 0에 접근하는 기준) | A₂와 로그 절편의 불일치 및 시간 단위 문제로 바로 구현하지 말 것. 정확한 불확도/수정 계수 not found. https://doi.org/10.5755/j01.ms.25.4.22095 ; https://matsc.ktu.lt/index.php/MatSc/article/view/22095/12749 |

[문헌 실증] 위 표의 사례를 단순히 나열하면 보고된 반응 활성화에너지의 최솟값과 최댓값은 각각 35.0, 90.5832 kJ/mol이다. 이는 서로 다른 수지·촉매·반응항의 예시 집합이며, 모든 열경화 도막의 통계적 범위나 신뢰구간이 아니다. 출처: Saad/Serag Eldin https://link.springer.com/article/10.1007/s10973-011-2074-8 ; Xu 등 https://doi.org/10.5755/j01.ms.25.4.22095 .

[논쟁/자료 검산] Xu 등의 ln(k₂)=29.51−10890/T 절편을 역변환하면 exp(29.51)≈6.55×10¹²로, 보고된 A₂=6.521×10¹⁵와 약 세 자릿수 규모 차이가 난다. ln(k₃)=22.58−8220/T에서 exp(22.58)≈6.40×10⁹는 보고 A₃와 근사 일치한다. 그림의 반응률 시간 단위와 A의 s⁻¹ 표기도 재검토 필요하다. 단순 s↔min 보정만으로 A₂ 불일치가 설명된다고 단정할 수 없다. 실제 원시 데이터 및 정오표는 not found. 출처: https://matsc.ktu.lt/index.php/MatSc/article/view/22095/12749 . [제안] 논문 값을 조용히 고쳐 넣지 말고 candidate/quarantined로 저장하여 원문 오류 정정 또는 직접 재적합 후 승격한다.

### 3.2 용매 확산·증발 계수: 무엇이 측정됐는가

| 자료 | 측정 대상·조건 및 관찰 | 시뮬레이터에서의 지위 |
|---|---|---|
| Kiil(2010), Journal of Coatings Technology and Research 7, 569–586; Kiil(2011), Progress in Organic Coatings 70, 192–198 | 폴리이소시아네이트/폴리올, methyl amyl ketone, 유기주석 촉매 등 특정 액상 도료의 동시 증발·가교·겔화·유리화 모델. 초기 용매량, 막 두께, 풍속 및 벌크 용매농도 영향 | 직접적인 구조적 근거. 이번에 접근 가능한 원문 범위에서 독립 D(T,s,α), k_g, E_D의 전체 수치표와 불확도는 not found. https://doi.org/10.1007/s11998-010-9246-5 ; https://orbit.dtu.dk/en/publications/quantification-of-simultaneous-solvent-evaporation-and-chemical-c/ ; https://doi.org/10.1016/j.porgcoat.2010.08.013 |
| Saure, Wagner, Schlünder(1998), Surface and Coatings Technology 99, 253–256 / 257–265 | PVAc-유기용매계, 알루미늄 기재, 25/40°C, 평행 공기 흐름 5–70 cm/s; 해당 조건에서 막 내부 확산 및 두께 영향 관찰 | 일정 유효 증발상수의 두께 외삽을 금지하는 근거. 수치 D 함수 전체·오차는 not found. 해당 용매를 실제 공정에 사용하라는 권고가 아님. https://doi.org/10.1016/S0257-8972(97)00564-1 ; https://doi.org/10.1016/S0257-8972(97)00565-3 |
| Punati, Tirumkudulu(2022), Soft Matter 18, 214–227 | 고분자 코팅 건조의 축약 및 분포 모델. §4.1/그림 6 비교에서 초기 고분자 체적분율 0.43, 초기 막 80 μm 및 최종 막 약 40 μm; 농도 의존 D=D₀(1−φ)φ^m 형태와 예시 m=5, φ는 고분자 체적분율 | 해당 논문의 함수/지수는 스킨과 이동성 변화 모델의 한 사례. 일반 열경화 도료에 m=5를 대입하지 말 것. 해당 그래프의 D₀와 공분산은 not found(이번에 확인한 텍스트 기준). https://pubs.rsc.org/en/content/articlehtml/2022/sm/d1sm01343b |
| Imke Ludwig(2008), Karlsruhe 학위논문, 수계 고분자 분산막 | Raman 농도분포와 건조 모델, 물 확산의 예시: §7.2.1 IV pp.87–88의 약 1.95×10⁻¹⁰ m²/s; 친수성 네트워크 사례 약 4.2×10⁻¹¹ m²/s; 결론 pp.138–139의 약 2×10⁻¹¹ 및 네트워크 붕괴 후 약 4×10⁻¹³ m²/s | 서로 다른 상태의 수계 사례이고 일부 값은 모델 적합값이다. 독립 측정된 유기용제 경화막 범용 범위가 아니다. 측정 조건 전체/확대불확도 not found. https://doi.org/10.5445/KSP/1000009284 ; https://publikationen.bibliothek.kit.edu/1000009284/497422 |
| Siebel, Scharfer, Schabel, Macromolecules, 2015 온라인/2016 출판 | PVAc 용매계 Raman 분석으로 매우 낮은 확산계수의 측정 방법 제시(약 10⁻¹⁴ m²/s 수준까지의 접근 가능성) | 계측 가능 범위에 관한 값이지 모든 막의 최소 실제 D가 아니다. https://doi.org/10.1021/acs.macromol.5b02144 |
| Park, Kim(2000), Polymer Journal 32, 415–421 | 막 두께 변화와 온도·농도 의존 확산, 기체측 물질전달을 이용한 건조 분석 | 동정 방법 근거. 수치 범위 및 대상 열경화 도료의 직접 계수로 사용하기에 충분한 공개 표는 not found. https://doi.org/10.1295/polymj.32.415 |

**결론:** 독립 계측으로 확인된 범용 유기 열경화 도막 D, k_g, k_eff, E_D의 숫자 범위: not found. 공개된 수계/비반응성 고분자의 D 사례를 문헌 비교 및 실험 설계에만 쓰고, 실제 수지·용매·온도·막 두께·가교도에 맞는 별도 데이터를 요구해야 한다. 서로 다른 수계 조건에서 나온 4×10⁻¹³~1.95×10⁻¹⁰ m²/s는 단순 사례 최솟값~최댓값이지 설계 허용 범위가 아니다. 출처: https://doi.org/10.5445/KSP/1000009284 .

[제안] 계수 동정은 (1) 화학 반응이 억제되거나 독립적으로 분리 측정 가능한 조건에서 h와 풍속을 변경한 질량 및 성분별 잔류량 측정, (2) 소량 시료 DSC의 다온도/다승온속도, (3) 실제 동시 경화·건조에서 예측 검증 순으로 진행한다. 양쪽 동역학을 단일 종점 질량 또는 단일 MEK 결과에서 동시에 회귀하지 않는다. 직접 D 측정 또는 독립 두께/농도분포 측정 없이 k_eff만 적합했다면 D와 k_g를 독립 확인된 상수로 보고하지 않는다. 방법론 근거: https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1016/j.tca.2014.05.036 ; https://doi.org/10.1021/acs.macromol.5b02144 .

### 3.3 운영 창과 파괴 조건

| 상황 | 실패 원인/탐지 | 조치 및 근거 |
|---|---|---|
| 매우 짧은 IR/NIR 가열 | 금속 열전대가 막 내부 온도를 대표하지 못할 수 있음; 안료/색상별 흡수 차이와 급가열 | 막과 기재의 분리 열노드 및 개별 열이력 시험. https://doi.org/10.1016/j.porgcoat.2013.03.031 |
| 두껍거나 내부 농도 구배가 큰 막 | D와 h 변화, 표면 스킨, 포획 용매, 수축으로 1상태 모델의 공간 균일성 실패 | 1D 농도 의존 확산 및 이동경계. https://pubs.rsc.org/en/content/articlehtml/2022/sm/d1sm01343b ; https://doi.org/10.1016/S0257-8972(97)00565-3 |
| 겔화·유리화 | 반응과 물질 이동의 이동성 감소; 단순 화학 반응률이 후기를 과대평가할 수 있음 | DSC 후기 잔류열로 보정, Tg 검증, 확산 제한항. https://doi.org/10.1088/1757-899X/1293/1/012015 ; https://doi.org/10.3390/polym8110390 |
| 촉매, 혼합비, 조성 또는 용매 변경 | 회귀된 반응속도 및 물질전달계수의 정체성이 변경 | 새 계수 패키지 및 교정. https://link.springer.com/article/10.1007/s10973-011-2074-8 ; https://doi.org/10.1007/s11998-010-9246-5 |
| 높은 용매 분압/환기 부족/수분 변화 | 계면-벌크 구동력 변화, 재흡수 가능, 고정 sink 조건 실패 | 배기 농도 입력, 평형조건 검증. https://doi.org/10.1007/s11998-010-9246-5 |
| 과경화, 산화·열분해, 변색 | α는 목표 반응의 진행이지 열손상 척도가 아님 | 품질 관측량 또는 열손상 상태 별도; 해당 재료의 분해/과경화 계수 not found. 온도/속도/블리스터 사례 https://doi.org/10.1016/j.porgcoat.2013.03.031 |
| 다른 산업의 다른 현상 | 단순 배터리 전극 건조는 해당 가교 반응을 입증하지 않음; 광경화/습기경화 등은 다른 구동력이 필요 | 공정 분류를 먼저 확인하고 실제 chemistry adapter만 활성화. 열분석/도료 경화 범위 근거 https://www.iso.org/standard/88107.html ; https://doi.org/10.1007/s11998-010-9246-5 |

[제안] 운영 창은 범위만으로 저장하지 말고 측정된 조합(재료 ID, T(t), h, 용매 조성, 공기 상태, 가열률, α 범위, 시험법)을 유지한다. 범위를 벗어나면 out_of_domain, 조건을 알 수 없으면 unqualified, 실험적으로 통과했으면 validated_for_intended_use로 구분한다. 미확인 영역은 품질 합격을 자동 발급하지 않는다. Jørgensen의 40–100°C 등온 DSC 범위는 그 에폭시의 교정 조건일 뿐 전체 금속 도료 운영 창이 아니며, 예시 검증은 40/80°C 단계 경화이다. https://doi.org/10.1088/1757-899X/1293/1/012015 .

## 4. (d) 공개 데이터: 열이력과 경화 관측의 실제 짝

### 4.1 에폭시 다단 경화 — 가장 우선할 공개 열분석 benchmark

**Jørgensen, Mikkelsen, Andersen(2023)**, Cure characterisation and prediction of thermosetting epoxy for wind turbine blade manufacturing, IOP Conference Series: Materials Science and Engineering 1293, 012015.
- DOI: https://doi.org/10.1088/1757-899X/1293/1/012015
- 대학 저장소의 공개 원문 PDF: https://backend.orbit.dtu.dk/ws/portalfiles/portal/341099256/J_rgensen_2023_IOP_Conf._Ser._Mater._Sci._Eng._1293_012015.pdf
- 원시 DSC 데이터: Jørgensen & Mikkelsen(2023), Zenodo, https://zenodo.org/records/8113838 ; https://doi.org/10.5281/zenodo.8113838 .

동적 DSC의 원문 표 1(논문 p.6)에서 확인한 수치:

| 승온 K/min | 반응 피크 °C | 총 엔탈피 J/g | 최종 Tg °C |
|---:|---:|---:|---:|
| 2 | 96.3 | 471.8 | 89.3 |
| 5 | 113.2 | 464.2 | 88.9 |
| 10 | 129.7 | 471.0 | 88.4 |
| 15 | 136.0 | 472.3 | 89.4 |
| 20 | 144.6 | 470.3 | 89.0 |

수치 출처: 원문 표 1 https://doi.org/10.1088/1757-899X/1293/1/012015 . 논문이 보고한 요약 H_tot≈470±3 J/g, Tg∞≈89±0.4°C 및 Kissinger 활성화에너지 56.23±0.36 kJ/mol은 해당 시료·분석의 요약치다. 반복수, 포함인자 및 각 계측기의 교정 불확도와 동일시하지 않는다.

공개 검증 위치: §4.2, 표 5(p.12), 그림 9(p.13), 표 6(p.14). 논문은 약 150×200 mm, 두께 약 4 mm의 수지판 내부 온도와 위·아래 공기 온도를 열전대로 기록하며, 오븐에 함께 둔 20.0 mg DSC 시편으로 경화 결과를 평가했다. 이는 수지판 내부 열이력과 동반 시편의 결과를 짝지은 실험이며 동일 제품판에서 직접 채취한 DSC 값이나 두 시편의 완전한 열이력 동일성을 입증한 데이터로 간주하지 않는다. 출처: https://doi.org/10.1088/1757-899X/1293/1/012015 .

| 단계 | 명목 오븐 프로그램(제품 실측 대신 사용하지 말 것) |
|---|---|
| 예비 가열 | 1 K/min으로 40°C에 도달 |
| 1차 경화 | 40°C, 12 h |
| 가열 | 1 K/min으로 80°C에 도달 |
| 2차 경화 | 80°C, 10 h |
| 냉각 | 실온 근처까지 냉각; 정확한 냉각 타임스탬프 원시 자료 not found |
| 전체 | 저자 표의 경화 프로그램 약 23 h; 그림 9의 제품 실측 온도와 구분 |

원문 표 5, 그림 9: https://doi.org/10.1088/1757-899X/1293/1/012015 .

| 관측/모델 | α | Tg (°C) | α 오차 (pp) | Tg 오차 (K) |
|---|---:|---:|---:|---:|
| 측정 | 0.985 | 84.7 | — | — |
| 단순 kinetic 모델 K | 0.990 | 86.3 | +0.5 | +1.6 |
| diffusion-kinetic 모델 DK | 0.984 | 84.5 | −0.1 | −0.2 |

α 및 Tg는 저자 보고값, 오차는 본 보고서가 예측−측정으로 재계산한 값이다. 표 6 https://doi.org/10.1088/1757-899X/1293/1/012015 . 같은 H_tot=470 J/g을 적용하여 반올림된 α로부터 환산하면 잔류열 측정 상당값 7.05 J/g, K 예측 4.70 J/g(오차 −2.35), DK 예측 7.52 J/g(오차 +0.47)이다. 이는 저자가 공개한 α의 역산값이며 원시 DSC 잔류 엔탈피 실측표를 대체하지 않는다.

계측 불확도 및 원시 위치:

- DSC: Netzsch DSC 214 Polyma, N₂ 40 mL/min, 동적 시험 약 18–20 mg. 원문 §2–3의 실험조건 및 표 1. 논문에서 사용한 특정 장비의 엔탈피/온도 교정성적서, 미량 잔류 발열의 기준선 불확도, 열전대 정확도 및 수지판과 DSC 시편 간 열편차에 관한 개별 정량 불확도: **not found**. https://doi.org/10.1088/1757-899X/1293/1/012015 .
- Zenodo 레코드 8113838의 공개 파일 목록에는 비등온 DSC, 등온 DSC 및 Tg 관련 자료가 있다. 예를 들어 등온 70°C 파일 Isotherm_4_SW2519_A10_ISO70_250K_mod.csv, 등록 목록의 MD5 40e29b731a75c0816dfb3bca05b6923d. 데이터 전체와 원문 그림 9의 제품 열전대 원시 CSV가 동일 데이터셋에 들어 있다는 증거: **not found**. 이번 조사에서는 레코드/검색 색인의 공개 목록을 확인했으나 직접 접근 중 HTTP 429로 개별 CSV 헤더·내용·샘플 온도 컬럼·원본 해시를 재검증하지 못했다. https://zenodo.org/records/8113838 ; https://doi.org/10.5281/zenodo.8113838 .
- PDF 텍스트 및 표를 열어 확인했다. PDF 그림의 스크린샷 요청은 cache miss로 실패했다. 따라서 그림 9의 매 초 데이터는 추출하지 않았고, 그래프에서 눈대중으로 온도 수치를 만들어내지 않았다. 원문 URL: https://backend.orbit.dtu.dk/ws/portalfiles/portal/341099256/J_rgensen_2023_IOP_Conf._Ser._Mater._Sci._Eng._1293_012015.pdf .
- 이 사례는 논문의 별도 다단 프로그램 실험에서 저자가 보고한 예측 비교다. 본 보고서 작성 시 이미 결과를 읽었으므로 본 연구가 새로 실시한 blind hold-out은 아니다. 장점은 추후 코드의 문헌 재현 기준을 제공하는 것, 한계는 금속 도료나 유기용매 건조의 검증을 대신할 수 없다는 것이다.

### 4.2 실제 금속 코일 코팅: PMT·공정속도·막/색상·용매 저항

**Mabbett, Elvins, Gowenlock, Jones, Worsley(2013)**, Progress in Organic Coatings 76, 1184–1190.
- https://doi.org/10.1016/j.porgcoat.2013.03.031
- https://www.sciencedirect.com/science/article/pii/S0300944013000945
- 대학 서지: https://cronfa.swansea.ac.uk/Record/cronfa21091 .

논문 §2.3–2.4 및 그림/표에서 확인한 실험 설정: 200×100×0.49 mm 강판, 약 5 μm 프라이머, 습막 60 μm 상도→약 20 μm 건조막. 강판 뒷면 중앙에 K형 열전대를 점용접하고 Omega TC-08 기록기를 사용했다. 기준 시료는 종래 열경화에서 PMT 230°C 이상 및 2-butanone(MEK) 100회 이중 문지름을 견디는 조건이었다. 그림 4의 예시 PMT는 백색 218°C, 흑색 228°C; 이것을 각각 실제 100회 문지름 통과 측정치로 인용해서는 안 된다. 두 단계 조사에서 첫 통과에 용매 제거, 후속 통과에 가교를 진행시키는 설계 및 색상별 과열/블리스터 문제가 논의됐다. 표 3은 백색과 흑색/은색의 속도와 출력 운전 창이 서로 다름을 보여준다. 출처: https://doi.org/10.1016/j.porgcoat.2013.03.031 .

이 논문의 공정 설명에는 약 20 μm 도막의 종래 대류 오븐 경화 시간 30–45 s와 NIR의 10 s 미만 사례가 있다. 일반 도료의 요구 체류 시간은 아니며, 외부 이산 틱과 내부 열·반응 시간 적분을 분리해야 한다는 설계 근거다. 출처: https://www.sciencedirect.com/science/article/pii/S0300944013000945 .

**자료의 결손:** 각 NIR 제품의 원시 제품 온도-시간 CSV와 정확한 문지름 횟수/변환율을 같은 ID로 연결한 표, 반복수 및 측정 불확도: not found. 출판사 페이지는 직접 열기 중 접근 제한이 있었으며 공개 색인에서 확인된 본문 발췌 및 대학 서지를 사용했다. 따라서 전체 그래프를 읽거나 원시곡선을 추출했다고 주장하지 않는다. 출처: https://www.sciencedirect.com/science/article/pii/S0300944013000945 ; https://cronfa.swansea.ac.uk/Record/cronfa21091 .

### 4.3 PMT와 MEK의 직접 짝: 공개 특허의 표

**Algrim, Calimente, Dell, Lindow(2005)**, 미국 특허 US6897265B2, Example 3 및 Comparative A.
- 원문 및 시험 결과 표: https://patents.google.com/patent/US6897265B2/en (Example 3 부근).

| PMT (°C, 원문의 반올림값) | 오븐 체류 약 s | Example 3 MEK rub | Comparative A MEK rub | Example 3 Fischer hardness | Comparative A Fischer hardness |
|---:|---:|---:|---:|---:|---:|
| 182 | 17 | >100 | >100 | 86 | 73 |
| 193 | 20 | >100 | >100 | 193 | 87 |
| 204 | 24 | >100 | >100 | 215 | 111 |
| 216 | 30 | >100 | >100 | 243 | 156 |
| 232 | 35 | >100 | >100 | 260 | 187 |

원문 표의 반올림 PMT·약 체류 시간·MEK/경도 결과를 정리. 오븐 설정 약 288°C, 건조막 0.7–0.8 mil(약 17.8–20.3 μm, 1 mil=25.4 μm 환산). 특허 표의 Fischer hardness 수치 자체는 확인했지만 단위/시험법 상세와 교정 불확도는 not found이므로 임의 단위를 붙이지 않는다. 모든 MEK 값은 >100으로 우측 검열되어 있으므로 정확한 숫자 100이나 α=1로 변환하지 않는다. 특허는 비교 배합의 193°C 조건 내습 결과에서 충분하지 않은 경화 문제도 설명한다. 이 데이터는 공개 특허 실시예의 자기 보고 결과이며 독립 논문 검증이 아니다. 출처: https://patents.google.com/patent/US6897265B2/en .

[확립/관행] ASTM D5402의 공개 범위도 용매 저항성이 충분한 경화 그 자체를 보증하지 않음을 명시한다. 이중 문지름 횟수와 제품별 사양, 용매 종류, 판정 기준, 도막 두께, 문지름 장치/하중 및 검사자의 조건을 저장한다. 완전경화의 열량/화학적 판정과 병렬로 사용한다. https://store.astm.org/standards/d5402 .

**결손:** 해당 특허의 개별 제품 온도 시계열, 열전대 위치와 교정, 반복 횟수, MEK 반복성/재현성 불확도, DSC α와의 짝: not found. 그러므로 PMT 및 체류 시간 두 숫자만으로 화학반응 계수를 역동정하지 않는다.

### 4.4 온도 및 DSC 관측의 불확도

[관행/공급자 사양] Omega TC-08의 공개 사양은 정확도 ±(0.2% of reading+0.5°C)이다. 예시로 섭씨 230°C에서 해당 산식만 적용하면 약 ±0.96°C이며, 논문에 쓰인 실제 개별 TC-08의 교정값이라는 의미는 아니다. https://www.dwyeromega.com/ko-kr/8-channel-usb-thermocouple-data-acquisition-module/p/TC-08-TC-DAQ .

K형 열전대의 IEC 기반 공차 표를 제공하는 제작사 자료에서 Class 1은 해당 표 적용 온도에서 ±max(1.5°C, 0.004|T|), Class 2는 ±max(2.5°C, 0.0075|T|)라는 형태로 제시된다. Mabbett 연구의 실제 열전대 등급은 not found. 230°C에서 Class 1을 가정한 두 개 사양의 단순 최악 합은 ±2.46°C(본 보고서 산술 예시). 부착 오차, 열구배, 시간 응답, 보상접점 및 교정 이력을 포함한 전체 불확도와 다르다. 출처: https://ghi-gmbh.de/en/Technology/Thermocouple-types/ ; https://www.dwyeromega.com/ko-kr/8-channel-usb-thermocouple-data-acquisition-module/p/TC-08-TC-DAQ .

[제안/미분 유도] DSC α의 결합 표준불확도는 1차 전파로 다음과 같이 계산할 수 있다.

$$
u^2(\alpha)=\frac{u^2(H_{\rm res})}{H_{\rm tot}^2}
+\frac{H_{\rm res}^2 u^2(H_{\rm tot})}{H_{\rm tot}^4}
-\frac{2H_{\rm res}}{H_{\rm tot}^3}\operatorname{Cov}(H_{\rm res},H_{\rm tot}).
$$

각 H의 단위는 동일 J/g, 공분산은 (J/g)², u(α)는 무차원. 기준선, 시료 질량, 배합/취급 시간, 증발이나 반응 열의 겹침, 반복 시편 변동을 실험별 불확도 예산에 포함한다. 온도 영향의 1차 감도는 ∂ln k/∂T=E/(RT²) [K⁻¹]로 Arrhenius식에서 유도된다. 단일 제품 시점의 온도 오차가 전체 열이력에 상관되어 있을 수 있으므로 모든 시간 샘플을 독립 잡음으로 간주해 불확도를 부당하게 낮추지 않는다. 근거: JCGM GUM https://doi.org/10.59161/JCGM100-2008E ; DSC 정의 https://www.iso.org/standard/88107.html ; 반응 모델 https://doi.org/10.1088/1757-899X/1293/1/012015 .

[자료 상태] 이번 조사에서 논문/특허의 정확한 열전대 교정 불확도, 개별 DSC 잔류열 확대불확도, MEK rub 반복/재현성 및 제품판과 DSC witness 간의 실측 열차는 not found. 수치 사양과 결과 불확도를 분리해야 하며 이를 0으로 설정하지 않는다.

## 5. (e) 사전 등록된 held-out 검증 계약

### 5.1 목적별 검증의 분리

[제안] 모델 교정, 독립 검증, 제품 품질 판정을 구별한다. 물리 코드의 단위 테스트는 실제 정확도의 입증이 아니다. 이미 읽은 논문 수치를 그대로 다시 예측하는 작업은 문헌 재현이고, 한 번도 적합에 쓰지 않은 열이력의 실험값을 고정된 예측과 비교하는 것이 held-out 검증이다. 열분석 동역학의 실험 및 모델 선정 근거: ICTAC, https://doi.org/10.1016/j.tca.2022.179243 ; https://doi.org/10.1016/j.tca.2014.05.036 . 불확도 근거: https://doi.org/10.59161/JCGM100-2008E .

| 판 | 입력/학습에서 제외하는 것 | 예측 및 비교 | 상태 |
|---|---|---|---|
| R0 문헌 재현 | 논문 표 5 및 그림 9의 40°C 12 h→80°C 10 h, 두 가열 구간 1 K/min; 실제 T_p(t) 원시 파일 확보 시 이를 입력 | α, Tg, H_res를 표 6과 비교; 이미 결과가 알려져 있어 독립 블라인드 판정 아님 | 자료와 기준값 발견, 원시 제품 열이력 not found. https://doi.org/10.1088/1757-899X/1293/1/012015 |
| H1 공개 원자료 hold-out | Zenodo 등온 70°C 파일 전체를 제외. 그 외 등온 및 비등온 훈련 데이터로 A,E,m,n과 필요시 이동성 파라미터 재적합. 동일 파일의 Tg/후속 관측도 제외 | 입력으로 샘플 온도 시간열 및 초기 상태만 공개; 독립 관리자가 열류/엔탈피 진행도와 잔류열을 잠금. α(t), 최종 H_res. | 파일 목록 확인, 원시 CSV 직접 열기 실패. 실제 온도 컬럼과 시험 지속시간 not found. 공개 논문 적합계수는 70°C도 사용했을 수 있으므로 H1에서 그대로 쓰면 누설. https://zenodo.org/records/8113838 |
| H2 신규 실제 다단 프로파일 | 교정 자료에 없는 40°C 6 h→70°C 4 h→80°C 2 h, 각 가열 1 K/min, 이후 실온까지 냉각. 수지 배합·초기 진행도·측정법을 명시. 실제 내부 열전대 이력만 예측 전에 공개. | 최종 α, H_res, Tg 및 가능한 중간 단계별 동반 시편. 예측 파일 및 모델 버전 동결 후 관측 공개. | 본 보고서 제안 조건(문헌 실험의 복제가 아니라 새 실험). 실행/결과 not found. 원형 실험 근거 https://doi.org/10.1088/1757-899X/1293/1/012015 |
| H3 실제 용제 함유 도료 | 제품 배합 하나를 정하고 서로 다른 막 두께·풍속·단계 가열을 학습 자료에서 통째로 제외; 실제 제품 온도와 입구 용매량 계측 | 최종 잔류 용매 mg/g dry film, 단계별 질량, DSC 잔류열, 별도 MEK 결과; 온도 예측 시험과 온도 입력 시험을 분리 | 제안. 완전한 공개 paired 원시 데이터 not found. https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1016/j.porgcoat.2013.03.031 |

H1의 70°C는 명목 온도이며 실제 입력파일 헤더/온도열을 확인할 때까지 일정 온도라고 단정하지 않는다. 다른 파일만으로 식별하고, H1 응답은 모델 선정 및 수치적분 허용오차 결정에 사용하지 않는다. H1에서 원자료 기반 α(t)를 만들 때 미경화 참조의 H_tot를 훈련 자료로 정의하며, 초기 DSC 투입 전의 α_0, 가열 안정화 중 반응열, 기준선, DSC 후속 잔류열 처리 규칙은 예측 전에 정한다. 후속 측정이 없다면 최종 H_res 직접 검증은 not found로 남겨야 한다.

### 5.2 오차의 정의와 분모

[제안] 관측과 예측의 시간축·단위·질량 기준을 일치시킨다. 각 관측 i에 대해

$$
e_i=\hat y_i-y_i,\quad
{\rm MAE}=\frac1N\sum_{i=1}^N|e_i|,\quad
{\rm RMSE}=\sqrt{\frac1N\sum_{i=1}^N e_i^2},\quad
{\rm bias}=\frac1N\sum_{i=1}^N e_i.
$$

N은 사전 등록된, 실제 유효 측정-예측 쌍의 개수. 센서 결측 및 제외 이유는 별도로 기록한다. 시계열 RMSE의 분모는 시간 샘플 수이고 제품 종점 RMSE의 분모는 독립 제품/시편 수이다. 가변 샘플 간격이면 시간 가중 RMSE=√(ΣΔt_i e_i²/ΣΔt_i)와 샘플 기반 지표를 구분한다. α는 절대 무차원 및 pp, Tg와 온도는 K 차, 잔류열은 J/g dry formulation, 잔류 용매는 mg/g dry film(=1000s), 에너지 소비는 kWh/정의한 제품수. α의 관측값이 0에 접근할 때 상대 백분율 오차를 쓰지 않는다. 근거가 되는 관측 정의: https://www.iso.org/standard/88107.html ; https://store.astm.org/e2160-23.html ; https://doi.org/10.1007/s11998-010-9246-5 .

MEK 문지름은 사양에서 정한 통과/실패 관측으로 사용할 수 있다. >100처럼 검열된 결과는 임의 연속값으로 사용하지 않는다. 실제 불합격을 예측이 합격이라고 한 비율은 false-pass/(실제 불합격 시편 수)로 명시한다. 실제 불합격 수가 0이면 해당 비율은 not applicable이며 안전한 모델이라는 뜻이 아니다. 원문 검열 데이터 및 시험 해석 근거: https://patents.google.com/patent/US6897265B2/en ; https://store.astm.org/standards/d5402 .

### 5.3 결과를 보기 전에 허용오차를 정하는 방법

[제안] 다음 순서를 사전 등록한다. (i) 엔진의 용도가 화면 표시/공정 계획/공정 제어/출하 판정 중 무엇인지 지정, (ii) 실제 품질 사양과 가장 중요한 관측량 선택, (iii) 해당 관측량의 제품 합격 여유 중 모델 오차에 배정할 예산 δ_use 결정, (iv) 열전대·DSC·잔류용매 분석·시료 차이에서 발생하는 검증 확대불확도 U_e 산정, (v) 모델의 수치오차 예산을 별도 배정하고 독립 자료를 공개하기 전에 문서와 예측을 고정한다. 보수적 양측 판정 규칙의 예:

$$
|e|+U_e\le\delta_{\rm use}.
$$

여기서 e와 U_e 및 δ_use는 같은 단위. U_e는 오차를 구성하는 입력·관측 불확도를 적절히 결합한 확대불확도이며 포함인자 및 포함 확률/해석을 문서화한다. 실제로 U_e가 δ_use 이상이면 모델만 잘 맞추는 문제가 아니라 계측과 시험 설계를 개선해야 한다. 이 규칙은 본 연구의 제안이며 GUM 자체가 이 특정 합격 규칙을 의무화한다는 뜻은 아니다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.1016/j.tca.2022.179243 .

예시 사전 등록 계약(아래 숫자는 제품 요구사항을 제공받지 못하여 **본 보고서가 설정한 비출하용 예시**, 어떤 표준의 요구값도 아니며 R0 결과를 보고 정당화할 수 없음):

| 항목 | 예시 잠금 조건 | 의미 |
|---|---|---|
| 최종 α 절대오차 | δ_use=0.02 (2 pp) | 예측 오차+확대불확도가 허용값 이하. 실제 현장 요구를 받으면 blind 결과 보기 전에 교체 |
| 최종 H_res | δ_use=0.02×470=9.4 J/g, 해당 에폭시 기준 | H_tot=470 J/g은 문헌 값이지만 0.02는 설계 가정. α와 H_res는 같은 열량 기반 자료라 독립 두 증거로 중복 집계 금지. https://doi.org/10.1088/1757-899X/1293/1/012015 |
| Tg | δ_use=3 K | 독립 Tg 평가를 위한 예시, 사용 사양 및 측정 불확도에 의해 변경 가능 |
| 수치적분 | 단계 세분화 시 최종 α 차 ≤0.001(0.1 pp) | 수치오차 예산의 예시. 물리 정확도/계수 불확도와 별도 |
| 잔류 용매 | δ_use=not found | 실제 제품별 허용 잔류 용매량, 분석 불확도 및 품질 위험을 먼저 지정 |
| MEK | 제품 공급사 계약 횟수/용매/종료 조건 | 보편 합격 횟수 not found. ASTM D5402 자체가 모든 제품의 100회 통과를 정하지 않음. https://store.astm.org/standards/d5402 |

H2/H3는 아직 수행되지 않았으므로 예시 오차 허용값과 비교한 실제 통과/실패 결과는 **not found**다. 사전에 정한 오차의 통계적 신뢰 한계가 필요하면 반복 제품 수 및 분석방법을 시험계획서에서 지정하고, 결과 확인 후 변경하지 않는다. 독립 재현성을 확인하지 않은 단일 시편의 합격은 전체 생산물 정확도 인증이 아니다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.1016/j.tca.2014.05.036 .

## 6. 구현 권고 — discrete-time factory simulator

### 6.1 공정 어댑터와 상태 저장

[제안] 공통 엔진에는 물리 시간, 단위, 상태 스냅샷, solver 실행, 계측 입력 및 결과 검증을 맡기고, 재료 어댑터에는 조성·기하·계수·시험법·교정범위·제품 판정 규칙을 둔다. 구조를 뒷받침하는 실증은 동시 증발/경화 및 다단 열이력 모델이다. https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1088/1757-899X/1293/1/012015 .

| 필드 묶음 | 권고 스키마 |
|---|---|
| 제품 상태 | workpiece_id, material_recipe_id, lot_id, t_s, zone_id, T_K 또는 열노드 배열, s_i_kg_per_kg_dry, alpha, 초기 진행도, m_d_kg, h_m, A_f_m2 |
| 계수 패키지 | model_form, A_per_s, E_J_per_mol, m,n,C,a_per_K,b, D_ref_m2_per_s, k_g_m_per_s, H_tot_J_per_kg, Tg0_K,Tg_inf_K,xi, chemistry 및 source_url, 적용 범위, 교정 데이터 ID, 버전, uncertainty/covariance, fit/validation 구분 |
| 경계 입력 | T_air_K, T_rad_K, T_fixture_K, 실제 제품 열이력(optional), speed_m_per_s, flow_m_per_s, vapor_concentration_kg_per_m3, metered_power_W, 공정 시작/종료/정지 이벤트 |
| 관측·품질 | PMT_K, alpha_DSC, residual_heat_J_per_g, residual_solvent_mg_per_g_dry, Tg_K, rub_censoring, measured/predicted 구분, 시험법, uncertainty, validity_flag, model_status |
| 상태 소유권 | 엔진 물리 시간/단위 변환/저장·복원과 공정 이벤트 연계. 하나의 소유자만 상태를 적분하고 다음 구간은 이미 진전된 상태를 받음 |

### 6.2 갱신 알고리즘

[제안] 큰 생산 틱 안에서 실제 구간 경계 및 온도 시계열 점에 맞춰 세분화하고 반응·확산 solver를 호출한다. 열전대 입력 모드, 직접 열모델 모드 및 결합 모드를 혼동하지 않는다. 일정 k_eff와 s_eq가 성립하는 소구간은 용매의 지수 갱신을, 단일 n차 화학반응은 정확 적분을 사용한다. 자기촉매 및 연성 모델은 적응 적분으로 오차를 제어한다. 근거는 §2 수식의 수학적 유도와 문헌 모델 https://doi.org/10.1002/pen.760130110 ; https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1088/1757-899X/1293/1/012015 .

~~~text
advance(piece, boundaries, duration):
    load state and qualified material coefficients
    split at zone changes, stops, restarts, temperature sample knots
    for interval:
        if measured part temperature supplied:
            use recorded part-temperature interpolation
        else:
            solve heat balance (include latent/reaction terms if enabled)

        if volatile species present:
            solve solvent transport or compact mass balance
        if verified thermal reaction present:
            solve cure kinetics with current alpha and T
        if solvent/cure/heat coupling appreciable:
            use coupled substeps and test step refinement

        preserve all states through transfer and cooling
        update physical time, accumulated thermal dose (only if valid)
        accumulate metered utilities in separate equipment ledger
        enforce mass, energy and state bounds by solver/diagnostics
        flag out-of-domain rather than silently extrapolate

    output predicted observables and uncertainty / validity flags
    save state with coefficient version and physical input history
~~~

다음 단위 테스트는 문헌 실험값이 아닌 본 보고서의 산술 검증용 가상 입력이다. 초기 α=0, n=1, 구간 1의 k=0.001 s⁻¹, 300 s; 구간 2의 k=0.003 s⁻¹, 200 s이면 ΔΘ 합은 0.9, 최종 α=1−exp(−0.9)≈0.59343034. 한 구간을 분할해도 같은 결과가 나와야 하며, 중간 저장 후 복원에서도 같아야 한다. 추가 시험: s 초기/평형이 같으면 s 일정; 건조 분율과 가교도를 서로 바꾸지 않음; °C를 K로 바꾼 뒤 Arrhenius 계산; A[min⁻¹]을 A[s⁻¹]로 변환; 공급사 온도 범위 외에서 상태 플래그; 반응/질량의 음수 방지; 켜지지 않은 반응 어댑터에서 α 업데이트 없음. 시험 원리는 §2의 물질수지 및 Arrhenius식, https://hgxb.cip.com.cn/EN/10.3969/j.issn.0438-1157.2012.04.044 ; https://doi.org/10.1007/s11998-010-9246-5 에서 유도했다.

### 6.3 단계별 채택 순서

[제안]
1. **C0: measured-temperature replay**. T_p(t) 직접 입력, α와 s 상태 및 질량/반응열 관측 정의를 구현한다. 에폭시 공개 사례를 문헌 재현 판으로 등록하되 실제 열이력 CSV 확보를 선행한다. 원문 결과를 수식 테스트의 목표값으로 적합시키지 않는다.
2. **C1: 무용제 열경화 및 분체**. 1차/n차 vs 자기촉매 후보를 비교하고 독립 비등온/등온 프로그램 및 다단 열이력에서 검증. 유리화가 필요한 경우에만 DK 보정을 켠다. 촉매 및 소재 변경 시 별도 calibration.
3. **C2: 용제형 금속 도료**. 조건별 질량감소와 잔류용매 분석, h/풍속 변동 시험, 동시에 DSC 잔류열·MEK 병렬 평가. 표면 스킨이 나타나면 1D 확산 후보로 승격. 증발과 반응의 결합 및 latent/reaction heat를 검증.
4. **C3: 설비 열이력·에너지 모델**. 제품 부착 열전대/설비 유틸리티 기록으로 온도 예측을 별도 검증. 배기/지그/적재율 변경과 냉점·열점 조건을 독립 시험. 실제 온도와 예측 온도 입력 실험의 결과를 구분.
5. **C4: 품질·제어 최적화**. 공정 창 안에서만 setpoint 후보를 비교하고 목표 α, 잔류 용매, 온도 및 별도 제품 품질 제약을 동시에 적용한다. 불확도가 미확인되거나 out-of-domain이면 합격/최적화 보증을 발급하지 않는다.

관련 물리 근거 및 시험법: https://doi.org/10.1088/1757-899X/1293/1/012015 ; https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1016/j.porgcoat.2013.03.031 ; https://store.astm.org/standards/d5402 ; https://doi.org/10.59161/JCGM100-2008E .

## 7. 증거 등급 및 조사 한계

| 질문 | 이번 조사 결과 | 남은 검증/누락 |
|---|---|---|
| 실제 제품 온도와 경화의 관계 | 에폭시 다단 열이력의 논문 검증, 실제 코일 강판 열전대 사례 | 수지판 Fig.9 원시 열전대 CSV not found; 동반 DSC 시편과 제품판 열이력 동등성의 정량 확인 not found. https://doi.org/10.1088/1757-899X/1293/1/012015 ; https://doi.org/10.1016/j.porgcoat.2013.03.031 |
| 경화와 건조의 수식 | 질량수지/확산, 반응차수/자기촉매, 유리화 보정 모델 | 독립 측정된 실제 액상 도료의 D(T,s,α), k_g, 증발-가교 결합 전체 계수표 not found. https://doi.org/10.1007/s11998-010-9246-5 |
| 계수의 실측 범위 | 특정 조성의 회귀 계수, 온도 범위 및 실험설정 다수 | 일반 도료 범용 계수/공분산/운영범위 not found. Xu 자료의 A₂ 불일치 원인 not found. https://doi.org/10.5755/j01.ms.25.4.22095 ; https://doi.org/10.1088/1757-899X/1293/1/012015 |
| 실제 제품 온도와 용매 문지름의 짝 | 특허의 PMT/체류/MEK/경도 표; 코일 도장 논문 | 각 제품의 전체 온도 시계열/화학 진행도/정확한 rub 횟수/검사 불확도를 함께 제공하는 공개 표 not found. https://patents.google.com/patent/US6897265B2/en ; https://doi.org/10.1016/j.porgcoat.2013.03.031 |
| 원시 자료 | Zenodo 공개 DSC 레코드 및 파일명 확인 | 개별 CSV 직접 접속 429; 내용/온도 컬럼/해시의 자체 검증 not found. 일부 원문 출판사 접근 제한. PDF 스크린샷 cache miss로 그래프를 수치화하지 않음. https://zenodo.org/records/8113838 |
| 검증 계약 | 입력·출력·오차·사전 허용오차와 hold-out 계획 정의 | 신규 H1/H2/H3 실제 평가 not found. 제품별 허용오차는 요구사항 미제공으로 가정, 출하용 판정 아님. https://doi.org/10.59161/JCGM100-2008E |

[종합 판정] **최소 구현은 T_p(t), s, α의 독립적 갱신이다.** 단일 Arrhenius 노출량은 검증된 단일 분리형 반응식에서만 사용한다. 열경화 도료 전체를 1개의 경화율 및 1개의 공정 온도로 축약하는 것은 권고하지 않는다. 본 보고서는 수식 구조 및 실험 설계의 채택 권고이며 실제 공정의 정확도나 출하 품질 인증을 제공하지 않는다.

## 8. 최종 권고–근거 URL 대응표

아래는 공통 엔진 및 각 제품 어댑터의 변경 권고를 근거에 매핑한 최종 표다. 수식에서 유도된 갱신이나 사전 등록 규칙은 본 보고서의 제안이며 표준의 직접 요구사항과 구분한다.

| ID | 채택 권고 | 등급 및 검증 조건 | 근거 URL(전체) |
|---|---|---|---|
| M129-R01 | T_p(t), 잔류용매 s, 가교 α를 독립 상태로 정의하고 다음 단계에 전달 | 구조 채택; 재료별 측정 검증 | https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1016/j.porgcoat.2010.08.013 ; https://doi.org/10.1088/1757-899X/1293/1/012015 |
| M129-R02 | 제품에 부착한 열전대 이력을 사용, PMT와 공기 설정/체류를 분리 | 계측 관행; 실제 막-기재 온도차 확인 | https://doi.org/10.1016/j.porgcoat.2013.03.031 ; https://powdercoatings.ppg.com/pages/faq |
| M129-R03 | 초기/최종 막 두께, 비휘발 고형분 및 조성 기록 | 표준·물질수지; 질량 분모 통일 | https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html ; https://store.astm.org/standards/d2369 ; https://doi.org/10.1007/s11998-010-9246-5 |
| M129-R04 | 용매 1차 갱신은 조건별 k_eff 교정 후 채택, h² 의존성과 풍속·배기 검증 | 축약 제안; 독립 계수 범용값 not found | https://doi.org/10.1016/S0257-8972(97)00564-1 ; https://doi.org/10.1016/S0257-8972(97)00565-3 ; https://doi.org/10.1007/s11998-010-9246-5 |
| M129-R05 | 농도구배/스킨/수축이 나타나면 1D 농도 의존 확산으로 전환 | 실증 근거·조건별 교정 | https://pubs.rsc.org/en/content/articlehtml/2022/sm/d1sm01343b ; https://doi.org/10.5445/KSP/1000009284 ; https://doi.org/10.1021/acs.macromol.5b02144 |
| M129-R06 | DSC 기반 α=1−H_res/H_tot, 기준 엔탈피와 질량 기준 명시 | 표준 기반 관측 | https://www.iso.org/standard/88107.html ; https://store.astm.org/e2160-23.html |
| M129-R07 | Arrhenius+n차 모델, 정확한 구간 노출 적분, K 및 s 단위 일치 | 문헌+수학적 유도; 다른 배합 외삽 금지 | https://hgxb.cip.com.cn/EN/10.3969/j.issn.0438-1157.2012.04.044 ; https://doi.org/10.1016/j.tca.2022.179243 |
| M129-R08 | 자기촉매 반응 및 유리화 억제 모델을 후보로 구현 | 문헌 실증; 초기 진행도, Tg와 후기 잔류열 검증 | https://doi.org/10.1002/pen.760130110 ; https://doi.org/10.3390/polym8110390 ; https://doi.org/10.1088/1757-899X/1293/1/012015 |
| M129-R09 | A,E 등은 같은 배합과 단위의 완전한 계수 패키지로 저장, 불일치 자료 격리 | 자료 검산 필수 | https://link.springer.com/article/10.1007/s10973-011-2074-8 ; https://doi.org/10.5755/j01.ms.25.4.22095 ; https://doi.org/10.1016/j.tca.2014.05.036 |
| M129-R10 | Jørgensen 등의 40→80°C 다단 경화 재현 판 및 Zenodo 자료 수집 | 공개 benchmark; 그림 9의 원시 열이력 및 CSV 직접 검사 필요 | https://doi.org/10.1088/1757-899X/1293/1/012015 ; https://backend.orbit.dtu.dk/ws/portalfiles/portal/341099256/J_rgensen_2023_IOP_Conf._Ser._Mater._Sci._Eng._1293_012015.pdf ; https://zenodo.org/records/8113838 ; https://doi.org/10.5281/zenodo.8113838 |
| M129-R11 | MEK rub는 제품 사양별 별도 품질 관측, 검열값 유지, DSC α와 동일시 금지 | 표준·특허 사례 | https://store.astm.org/standards/d5402 ; https://patents.google.com/patent/US6897265B2/en |
| M129-R12 | IR/NIR 단시간 및 막/금속 온도차 대응, 물리 substep과 작업 이벤트 틱 분리 | 공정별 계측 및 수치 수렴 검사 | https://doi.org/10.1016/j.porgcoat.2013.03.031 ; https://doi.org/10.1088/1757-899X/1293/1/012015 |
| M129-R13 | 장비 정확도, 부착 오차, 기준선·질량·반복 시편 불확도를 따로 기록 및 전파 | 계측학 근거; 실제 확대불확도 not found | https://www.dwyeromega.com/ko-kr/8-channel-usb-thermocouple-data-acquisition-module/p/TC-08-TC-DAQ ; https://ghi-gmbh.de/en/Technology/Thermocouple-types/ ; https://doi.org/10.59161/JCGM100-2008E |
| M129-R14 | 전체 열 프로그램을 hold-out, 예측·모델·허용오차를 먼저 동결 | 검증 설계; 실제 신규 결과 not found | https://doi.org/10.1016/j.tca.2022.179243 ; https://doi.org/10.1016/j.tca.2014.05.036 ; https://doi.org/10.59161/JCGM100-2008E |
| M129-R15 | 유틸리티와 제품 흡수열 별도 장부, 실측 온도 재생과 온도 예측 검증 분리 | 열수지/구조 제안; 설비별 흡수효율 not found | https://doi.org/10.1016/j.porgcoat.2013.03.031 ; https://doi.org/10.1007/s11998-010-9246-5 |
| M129-R16 | 미확인 운영 창에서는 out_of_domain/unqualified, 신규 제품·과경화·다른 반응은 별도 검증 | 제품별 운영 창 및 품질 보증 필요 | https://doi.org/10.1088/1757-899X/1293/1/012015 ; https://doi.org/10.1016/j.porgcoat.2013.03.031 ; https://store.astm.org/standards/d5402 |

